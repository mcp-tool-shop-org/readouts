"""Unit tests for verify.py — all 12 corpus integrity checks and CLI contract.

Standard library only. Uses isolated temporary SQLite monorepo fixtures.
"""

from __future__ import annotations

import contextlib
import io
import json
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

TESTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = TESTS_DIR.parent
for _p in (str(REPO_ROOT), str(TESTS_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import fixtures  # noqa: E402
import verify  # noqa: E402


class _VerifyTestBase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = fixtures.create_monorepo(self._tmp.name)
        verify.results.clear()

    def tearDown(self) -> None:
        verify.results.clear()
        self._tmp.cleanup()

    def _run_check(self, fn) -> tuple[str, str, str]:
        verify.results.clear()
        with mock.patch.object(verify, "ROOT", str(self.root)):
            fn()
        self.assertEqual(len(verify.results), 1)
        return verify.results[0]

    def _run_main(self, argv: list[str], checks=None) -> tuple[int, str]:
        buf = io.StringIO()
        patches = [
            mock.patch.object(verify, "ROOT", str(self.root)),
            mock.patch.object(sys, "argv", ["verify.py", *argv]),
        ]
        if checks is not None:
            patches.append(mock.patch.object(verify, "CHECKS", checks))
        with contextlib.ExitStack() as stack:
            for p in patches:
                stack.enter_context(p)
            stack.enter_context(contextlib.redirect_stdout(buf))
            rc = verify.main()
        return rc, buf.getvalue()


class TestVerifyChecks(_VerifyTestBase):
    def test_check_no_shadow_db_pass_and_fail(self) -> None:
        level, check, _ = self._run_check(verify.check_no_shadow_db)
        self.assertEqual((level, check), ("PASS", "no shadow DB"))

        (self.root / "tensor-engine-knowledge" / "shadow.db").write_bytes(b"")
        level, check, detail = self._run_check(verify.check_no_shadow_db)
        self.assertEqual((level, check), ("FAIL", "no shadow DB"))
        self.assertIn("shadow.db", detail)

    def test_check_sqlite_integrity_pass_and_fail_fk(self) -> None:
        level, check, _ = self._run_check(verify.check_sqlite_integrity)
        self.assertEqual((level, check), ("PASS", "sqlite integrity"))

        db = self.root / "tensor-engine-knowledge" / "engines.db"
        con = sqlite3.connect(db)
        con.execute("PRAGMA foreign_keys = OFF")
        con.execute(
            "INSERT INTO sources(id, engine_id, url, wave_id) VALUES (999, 99999, 'https://example.invalid/orphan', 1)"
        )
        con.commit()
        con.close()

        level, check, detail = self._run_check(verify.check_sqlite_integrity)
        self.assertEqual((level, check), ("FAIL", "sqlite integrity"))
        self.assertIn("foreign_key_check", detail)

    def test_check_fts_alignment_pass_unjoinable_and_shifted(self) -> None:
        level, check, _ = self._run_check(verify.check_fts_alignment)
        self.assertEqual((level, check), ("PASS", "FTS rowid alignment"))

        db = self.root / "tensor-engine-knowledge" / "engines.db"
        # Case 1: unjoinable rowids (1..3 vs base ids 10..12)
        con = sqlite3.connect(db)
        con.execute("DELETE FROM engines_fts")
        con.execute("INSERT INTO engines_fts(slug, name, summary) SELECT slug, name, summary FROM engines")
        con.commit()
        con.close()
        level, check, detail = self._run_check(verify.check_fts_alignment)
        self.assertEqual((level, check), ("FAIL", "FTS rowid alignment"))
        self.assertIn("0/3 rowids join", detail)

        # Case 2: rowids join, but slugs are shifted/swapped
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
        level, check, detail = self._run_check(verify.check_fts_alignment)
        self.assertEqual((level, check), ("FAIL", "FTS rowid alignment"))
        self.assertIn("2 rows resolve to the WRONG record", detail)

    def test_check_verified_has_source_pass_and_fail(self) -> None:
        level, check, _ = self._run_check(verify.check_verified_has_source)
        self.assertEqual((level, check), ("PASS", "verified implies a source"))

        db = self.root / "tensor-engine-knowledge" / "engines.db"
        con = sqlite3.connect(db)
        con.execute("DELETE FROM sources WHERE engine_id = 12")
        con.commit()
        con.close()

        level, check, detail = self._run_check(verify.check_verified_has_source)
        self.assertEqual((level, check), ("FAIL", "verified implies a source"))
        self.assertIn("tensor-engine-knowledge: 1", detail)

    def test_check_verified_is_external_pass_and_fail(self) -> None:
        level, check, _ = self._run_check(verify.check_verified_is_external)
        self.assertEqual((level, check), ("PASS", "verified is external"))

        # Insert a verified row with no ledger or wave verdict
        db = self.root / "tensor-engine-knowledge" / "engines.db"
        con = sqlite3.connect(db)
        con.execute(
            """INSERT INTO engines(id, slug, name, category_id, verified, wave_id, summary)
               VALUES (13, 'self-reported-engine', 'Self Reported', 1, 1, 1, 'No external verdict')"""
        )
        con.commit()
        con.close()

        level, check, detail = self._run_check(verify.check_verified_is_external)
        self.assertEqual((level, check), ("FAIL", "verified is external"))
        self.assertIn("self-reported-engine", detail)

    def test_check_source_flag_independent_pass_and_warn(self) -> None:
        level, check, _ = self._run_check(verify.check_source_flag_independent)
        self.assertEqual((level, check), ("PASS", "source flag is independent"))

        # Populate >=50 non-NULL sources whose verified flag mirrors parent's verified=1
        db = self.root / "tensor-engine-knowledge" / "engines.db"
        con = sqlite3.connect(db)
        con.execute("DELETE FROM sources")
        con.executemany(
            "INSERT INTO sources(engine_id, url, verified, wave_id) VALUES (?, ?, ?, ?)",
            [(10, f"https://example.invalid/s{i}", 1, 1) for i in range(55)],
        )
        con.commit()
        con.close()

        level, check, detail = self._run_check(verify.check_source_flag_independent)
        self.assertEqual((level, check), ("WARN", "source flag is independent"))
        self.assertIn("55/55 match the parent exactly", detail)

    def test_check_meta_wave_pass_and_fail(self) -> None:
        level, check, _ = self._run_check(verify.check_meta_wave)
        self.assertEqual((level, check), ("PASS", "meta.latest_wave current"))

        db = self.root / "tensor-engine-knowledge" / "engines.db"
        con = sqlite3.connect(db)
        con.execute("UPDATE meta SET value = '1' WHERE key = 'latest_wave'")
        con.commit()
        con.close()

        level, check, detail = self._run_check(verify.check_meta_wave)
        self.assertEqual((level, check), ("FAIL", "meta.latest_wave current"))
        self.assertIn("meta says 1, waves max is 2", detail)

    def test_check_front_door_counts_pass_stale_and_missing(self) -> None:
        level, check, _ = self._run_check(verify.check_front_door_counts)
        self.assertEqual((level, check), ("PASS", "front door matches DBs"))

        idx_path = self.root / "index.json"
        data = json.loads(idx_path.read_text(encoding="utf-8"))
        data["knowledge_bases"][0]["entries"] = 99
        idx_path.write_text(json.dumps(data), encoding="utf-8")

        level, check, detail = self._run_check(verify.check_front_door_counts)
        self.assertEqual((level, check), ("FAIL", "front door matches DBs"))
        self.assertIn("vs index 3/99", detail)

        idx_path.unlink()
        level, check, detail = self._run_check(verify.check_front_door_counts)
        self.assertEqual((level, check), ("FAIL", "front door matches DBs"))
        self.assertIn("index.json missing", detail)

    def test_check_readme_table_pass_and_fail(self) -> None:
        level, check, _ = self._run_check(verify.check_readme_table)
        self.assertEqual((level, check), ("PASS", "README table current"))

        readme = self.root / "README.md"
        readme.write_text(readme.read_text(encoding="utf-8").replace("3 engines", "999 engines"), encoding="utf-8")

        level, check, detail = self._run_check(verify.check_readme_table)
        self.assertEqual((level, check), ("FAIL", "README table current"))
        self.assertIn("stale", detail)

    def test_check_dead_links_pass_and_fail(self) -> None:
        # External, anchor, Windows path, and site/ links should not fail
        (self.root / "notes.md").write_text(
            "[web](https://example.invalid) [anchor](#top) [win](C:\\rig\\file.txt) "
            "[good](README.md)\n",
            encoding="utf-8",
        )
        site_dir = self.root / "site"
        site_dir.mkdir(exist_ok=True)
        (site_dir / "page.md").write_text("[starlight-route](nonexistent-route/)\n", encoding="utf-8")

        level, check, _ = self._run_check(verify.check_dead_links)
        self.assertEqual((level, check), ("PASS", "no dead relative links"))

        (self.root / "notes.md").write_text("[broken](does-not-exist.md)\n", encoding="utf-8")
        level, check, detail = self._run_check(verify.check_dead_links)
        self.assertEqual((level, check), ("FAIL", "no dead relative links"))
        self.assertIn("does-not-exist.md", detail)

    def test_check_entries_have_sources_pass_and_warn(self) -> None:
        level, check, _ = self._run_check(verify.check_entries_have_sources)
        self.assertEqual((level, check), ("PASS", "every entry has a source"))

        db = self.root / "tensor-engine-knowledge" / "engines.db"
        con = sqlite3.connect(db)
        con.execute(
            """INSERT INTO engines(id, slug, name, category_id, verified, wave_id, summary)
               VALUES (14, 'unsourced-engine', 'Unsourced', 1, 0, 1, 'No sources yet')"""
        )
        con.commit()
        con.close()

        level, check, detail = self._run_check(verify.check_entries_have_sources)
        self.assertEqual((level, check), ("WARN", "every entry has a source"))
        self.assertIn("tensor-engine-knowledge: 1", detail)

    def test_check_duplicate_slugs_pass_and_warn(self) -> None:
        level, check, _ = self._run_check(verify.check_duplicate_slugs)
        self.assertEqual((level, check), ("PASS", "no collision-forked slugs"))

        db = self.root / "tensor-engine-knowledge" / "engines.db"
        con = sqlite3.connect(db)
        con.execute(
            """INSERT INTO engines(id, slug, name, category_id, verified, wave_id, summary)
               VALUES (15, 'alpha-engine-2', 'Alpha Engine Fork', 1, 0, 1, 'Forked slug')"""
        )
        con.commit()
        con.close()

        level, check, detail = self._run_check(verify.check_duplicate_slugs)
        self.assertEqual((level, check), ("WARN", "no collision-forked slugs"))
        self.assertIn("tensor-engine-knowledge: 1", detail)


class TestVerifyCLI(_VerifyTestBase):
    def test_codes_cover_every_check(self) -> None:
        for name, _ in verify.CHECKS:
            self.assertIn(name, verify.CODES)
            code, hint = verify.CODES[name]
            self.assertTrue(code)
            self.assertTrue(hint)

    def test_list_flag_prints_all_checks_and_exits_zero(self) -> None:
        rc, out = self._run_main(["--list"])
        self.assertEqual(rc, 0)
        for name, _ in verify.CHECKS:
            self.assertIn(name, out)

    def test_clean_run_text_and_json_and_results_reset(self) -> None:
        rc1, out1 = self._run_main([])
        self.assertEqual(rc1, 0)
        self.assertIn("12 checks — 0 failing, 0 warning", out1)
        self.assertIn("Clean.", out1)

        # Second invocation must not accumulate stale results
        rc2, out2 = self._run_main(["--json"])
        self.assertEqual(rc2, 0)
        rows = [json.loads(line) for line in out2.strip().splitlines()]
        self.assertEqual(len(rows), len(verify.CHECKS))
        for row in rows:
            self.assertEqual(row["level"], "PASS")
            self.assertIn("check", row)
            self.assertIn("message", row)
            self.assertNotIn("code", row)

    def test_warn_default_vs_strict_and_json_fields(self) -> None:
        # Introduce a WARN-only defect (collision-forked slug) and keep index.json/README synced
        db = self.root / "tensor-engine-knowledge" / "engines.db"
        con = sqlite3.connect(db)
        con.execute(
            """INSERT INTO engines(id, slug, name, category_id, verified, wave_id, summary)
               VALUES (20, 'alpha-engine-2', 'Alpha Fork', 1, 0, 1, 'Forked')"""
        )
        con.execute(
            "INSERT INTO sources(engine_id, url, verified, wave_id) VALUES (20, 'https://example.invalid/f', NULL, 1)"
        )
        con.execute(
            "INSERT INTO engines_fts(rowid, slug, name, summary) VALUES (20, 'alpha-engine-2', 'Alpha Fork', 'Forked')"
        )
        con.commit()
        con.close()

        # Sync index.json + README.md so only the WARN triggers
        idx_path = self.root / "index.json"
        data = json.loads(idx_path.read_text(encoding="utf-8"))
        data["knowledge_bases"][0]["entries"] = 4
        idx_path.write_text(json.dumps(data), encoding="utf-8")
        readme = self.root / "README.md"
        readme.write_text(
            readme.read_text(encoding="utf-8").replace("3 engines", "4 engines").replace("3/3 verified", "3/4 verified"),
            encoding="utf-8",
        )

        rc_default, out_default = self._run_main([])
        self.assertEqual(rc_default, 0)
        self.assertIn("STATE_SLUG_FORKED", out_default)
        self.assertIn("warnings are known and recorded", out_default)

        rc_strict, out_strict = self._run_main(["--strict"])
        self.assertEqual(rc_strict, 1)
        self.assertIn("--strict was given", out_strict)

        rc_json_strict, out_json_strict = self._run_main(["--json", "--strict"])
        self.assertEqual(rc_json_strict, 1)
        rows = [json.loads(line) for line in out_json_strict.strip().splitlines()]
        warn_rows = [r for r in rows if r["level"] == "WARN"]
        self.assertEqual(len(warn_rows), 1)
        self.assertEqual(warn_rows[0]["code"], "STATE_SLUG_FORKED")
        self.assertEqual(warn_rows[0]["hint"], verify.CODES["no collision-forked slugs"][1])
        self.assertIs(warn_rows[0]["retryable"], False)

    def test_fail_exit_code_one(self) -> None:
        (self.root / "tensor-engine-knowledge" / "empty.db").write_bytes(b"")
        rc, out = self._run_main([])
        self.assertEqual(rc, 1)
        self.assertIn("STATE_SHADOW_DB", out)
        self.assertIn("verification FAILED", out)

    def test_harness_exception_returns_exit_code_two(self) -> None:
        def exploding_check() -> None:
            raise RuntimeError("boom")

        rc_text, out_text = self._run_main([], checks=[("exploding", exploding_check)])
        self.assertEqual(rc_text, 2)
        self.assertIn("RUNTIME_CHECK_CRASHED", out_text)
        self.assertIn("RuntimeError: boom", out_text)

        rc_json, out_json = self._run_main(["--json"], checks=[("exploding", exploding_check)])
        self.assertEqual(rc_json, 2)
        row = json.loads(out_json.strip())
        self.assertEqual(row["level"], "ERROR")
        self.assertEqual(row["check"], "exploding_check")
        self.assertEqual(row["code"], verify.HARNESS[0])
        self.assertEqual(row["hint"], verify.HARNESS[1])
        self.assertIs(row["retryable"], False)


if __name__ == "__main__":
    unittest.main()
