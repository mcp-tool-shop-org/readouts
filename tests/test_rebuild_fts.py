"""Unit tests for shared/rebuild_fts.py — FTS5 alignment checks and SQL repair.

Standard library only. Uses isolated temporary SQLite KB fixtures.
"""

from __future__ import annotations

import contextlib
import io
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

TESTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = TESTS_DIR.parent
SHARED_DIR = REPO_ROOT / "shared"
for _p in (str(REPO_ROOT), str(SHARED_DIR), str(TESTS_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import fixtures  # noqa: E402
import rebuild_fts  # noqa: E402


class TestRebuildFTS(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.kb_a = fixtures.create_profiled_kb(self.root, kb_name="alpha-knowledge", db_name="engines.db")
        self.kb_b = fixtures.create_profileless_kb(self.root, kb_name="beta-knowledge", db_name="findings.db")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _run_main(self, argv: list[str]) -> tuple[int, str]:
        buf = io.StringIO()
        with (
            mock.patch.object(rebuild_fts, "ROOT", str(self.root)),
            mock.patch.object(sys, "argv", ["rebuild_fts.py", *argv]),
            contextlib.redirect_stdout(buf),
        ):
            rc = rebuild_fts.main()
        return rc, buf.getvalue()

    def test_alignment_aligned_unjoinable_shifted_and_no_fts(self) -> None:
        db = self.kb_a / "engines.db"
        self.assertEqual(rebuild_fts.alignment(str(db)), ("engines", "engines_fts", 3, 3, 0))

        # Unjoinable rowids (sequential 1..3 vs ids 10..12)
        con = sqlite3.connect(db)
        con.execute("DELETE FROM engines_fts")
        con.execute("INSERT INTO engines_fts(slug, name, summary) SELECT slug, name, summary FROM engines")
        con.commit()
        con.close()
        self.assertEqual(rebuild_fts.alignment(str(db)), ("engines", "engines_fts", 3, 0, 0))

        # Shifted rowids (wrong slugs)
        con = sqlite3.connect(db)
        con.execute("DELETE FROM engines_fts")
        con.executemany(
            "INSERT INTO engines_fts(rowid, slug, name, summary) VALUES (?, ?, ?, ?)",
            [
                (10, "beta-runner", "Beta Runner", "shifted"),
                (11, "alpha-engine", "Alpha Engine", "shifted"),
                (12, "gamma-trainer", "Gamma Trainer", "ok"),
            ],
        )
        con.commit()
        con.close()
        self.assertEqual(rebuild_fts.alignment(str(db)), ("engines", "engines_fts", 3, 3, 2))

        # DB with no FTS table returns None
        no_fts_db = self.root / "no_fts.db"
        con = sqlite3.connect(no_fts_db)
        con.execute("CREATE TABLE items (id INTEGER PRIMARY KEY, slug TEXT)")
        con.commit()
        con.close()
        self.assertIsNone(rebuild_fts.alignment(str(no_fts_db)))

    def test_check_mode_aligned_returns_zero(self) -> None:
        rc, out = self._run_main(["--check"])
        self.assertEqual(rc, 0)
        self.assertIn("All indexes aligned.", out)

    def test_default_mode_aligned_nothing_to_repair(self) -> None:
        rc, out = self._run_main([])
        self.assertEqual(rc, 0)
        self.assertIn("Nothing to repair.", out)

    def test_check_mode_broken_returns_one_without_modifying_db(self) -> None:
        db_a = self.kb_a / "engines.db"
        con = sqlite3.connect(db_a)
        con.execute("DELETE FROM engines_fts")
        con.execute("INSERT INTO engines_fts(slug, name, summary) SELECT slug, name, summary FROM engines")
        con.commit()
        con.close()

        rc, out = self._run_main(["--check"])
        self.assertEqual(rc, 1)
        self.assertIn("BROKEN — join returns nothing", out)
        self.assertIn("1 KB(s) with a broken index.", out)
        # DB must remain broken because --check does not modify
        self.assertEqual(rebuild_fts.alignment(str(db_a)), ("engines", "engines_fts", 3, 0, 0))

    def test_repair_unjoinable_and_shifted_dbs_returns_zero(self) -> None:
        db_a = self.kb_a / "engines.db"
        con = sqlite3.connect(db_a)
        con.execute("DELETE FROM engines_fts")
        con.execute("INSERT INTO engines_fts(slug, name, summary) SELECT slug, name, summary FROM engines")
        con.commit()
        con.close()

        db_b = self.kb_b / "findings.db"
        con = sqlite3.connect(db_b)
        con.execute("DELETE FROM findings_fts")
        con.executemany(
            "INSERT INTO findings_fts(rowid, slug, title, summary) VALUES (?, ?, ?, ?)",
            [
                (100, "vibrato-rate", "Vibrato Rate", "shifted"),
                (101, "formant-tuning", "Formant Tuning", "shifted"),
            ],
        )
        con.commit()
        con.close()

        rc, out = self._run_main([])
        self.assertEqual(rc, 0)
        self.assertIn("BROKEN — join returns nothing", out)
        self.assertIn("2 rows resolve to the wrong record", out)
        self.assertIn("REBUILDING", out)
        self.assertIn("rebuilt", out)
        self.assertIn("All indexes aligned.", out)

        self.assertEqual(rebuild_fts.alignment(str(db_a)), ("engines", "engines_fts", 3, 3, 0))
        self.assertEqual(rebuild_fts.alignment(str(db_b)), ("findings", "findings_fts", 2, 2, 0))

    def test_force_rebuilds_aligned_index_with_updated_base_text(self) -> None:
        db_a = self.kb_a / "engines.db"
        con = sqlite3.connect(db_a)
        con.execute("UPDATE engines SET summary = 'Freshly edited summary token_xyz' WHERE id = 10")
        con.commit()
        # Before --force, FTS does not contain token_xyz
        hits_before = con.execute("SELECT COUNT(*) FROM engines_fts WHERE engines_fts MATCH 'token_xyz'").fetchone()[0]
        con.close()
        self.assertEqual(hits_before, 0)

        rc, out = self._run_main(["--force"])
        self.assertEqual(rc, 0)
        self.assertIn("REBUILDING", out)
        self.assertIn("rebuilt", out)

        con = sqlite3.connect(db_a)
        hits_after = con.execute("SELECT COUNT(*) FROM engines_fts WHERE engines_fts MATCH 'token_xyz'").fetchone()[0]
        con.close()
        self.assertEqual(hits_after, 1)

    def test_missing_sql_in_loader_returns_exit_code_two(self) -> None:
        db_a = self.kb_a / "engines.db"
        con = sqlite3.connect(db_a)
        con.execute("DELETE FROM engines_fts")
        con.execute("INSERT INTO engines_fts(slug, name, summary) SELECT slug, name, summary FROM engines")
        con.commit()
        con.close()

        # Overwrite load_db.py without the expected DELETE/INSERT statements
        (self.kb_a / "scripts" / "load_db.py").write_text("# no FTS SQL here\n", encoding="utf-8")

        rc, out = self._run_main([])
        self.assertEqual(rc, 2)
        self.assertIn("loader FTS statements not found — not rebuilt", out)
        self.assertIn("HALT — 1 KB(s) still broken after rebuild", out)


if __name__ == "__main__":
    unittest.main()
