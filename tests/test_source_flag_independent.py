"""Regression tests for verify.check_source_flag_independent.

Standard library only (runs via ``python -m unittest discover -s tests`` in CI).
"""

from __future__ import annotations

import os
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import verify


def _run_check_on_root(root_dir: Path) -> tuple[str, str, str]:
    """Run verify.check_source_flag_independent against a synthetic root directory."""
    captured: list[tuple[str, str, str]] = []
    with mock.patch.object(verify, "ROOT", str(root_dir)), mock.patch.object(verify, "results", captured):
        verify.check_source_flag_independent()
    assert len(captured) == 1, f"expected 1 result, got {captured!r}"
    return captured[0]


def _make_sources_kb(
    root_dir: Path,
    kb_name: str,
    rows: list[tuple[int, int | None]],
) -> Path:
    """Create a synthetic recipes/sources KB with (entity_verified, source_verified) pairs."""
    kb_dir = root_dir / kb_name
    kb_dir.mkdir(parents=True, exist_ok=True)
    db_path = kb_dir / "recipes.db"
    con = sqlite3.connect(db_path)
    try:
        con.executescript(
            """
            CREATE TABLE recipes (
                id INTEGER PRIMARY KEY,
                slug TEXT NOT NULL,
                verified INTEGER NOT NULL
            );
            CREATE TABLE sources (
                id INTEGER PRIMARY KEY,
                recipe_id INTEGER REFERENCES recipes(id),
                url TEXT NOT NULL,
                verified INTEGER
            );
            """
        )
        for idx, (ent_v, src_v) in enumerate(rows, 1):
            con.execute(
                "INSERT INTO recipes(id, slug, verified) VALUES (?, ?, ?)",
                (idx, f"r-{idx}", ent_v),
            )
            con.execute(
                "INSERT INTO sources(recipe_id, url, verified) VALUES (?, ?, ?)",
                (idx, f"https://example.invalid/{idx}", src_v),
            )
        con.commit()
    finally:
        con.close()
    return db_path


def _make_finding_sources_kb(
    root_dir: Path,
    kb_name: str,
    rows: list[tuple[int, int | None, str | None]],
) -> Path:
    """Create a synthetic findings/finding_sources KB with (finding_verified, exists_verified, verifier_note)."""
    kb_dir = root_dir / kb_name
    kb_dir.mkdir(parents=True, exist_ok=True)
    db_path = kb_dir / "findings.db"
    con = sqlite3.connect(db_path)
    try:
        con.executescript(
            """
            CREATE TABLE findings (
                id INTEGER PRIMARY KEY,
                slug TEXT NOT NULL,
                verified INTEGER NOT NULL
            );
            CREATE TABLE finding_sources (
                id INTEGER PRIMARY KEY,
                finding_id INTEGER REFERENCES findings(id),
                url TEXT NOT NULL,
                exists_verified INTEGER,
                verifier_note TEXT
            );
            """
        )
        for idx, (ent_v, src_v, note) in enumerate(rows, 1):
            con.execute(
                "INSERT INTO findings(id, slug, verified) VALUES (?, ?, ?)",
                (idx, f"f-{idx}", ent_v),
            )
            con.execute(
                "INSERT INTO finding_sources(finding_id, url, exists_verified, verifier_note) VALUES (?, ?, ?, ?)",
                (idx, f"https://example.invalid/{idx}", src_v, note),
            )
        con.commit()
    finally:
        con.close()
    return db_path


class TestSourceFlagIndependent(unittest.TestCase):
    def test_error_code_preserved_and_hint_actionable(self) -> None:
        code, hint = verify.CODES["source flag is independent"]
        self.assertEqual(code, "STATE_SOURCE_FLAG_COPIED")
        self.assertIn("rebuild", hint.lower())

    def test_fails_on_100_percent_agreement_with_22_rows(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            rows = [(1, 1)] * 18 + [(0, 0)] * 4
            _make_sources_kb(root, "small-knowledge", rows)
            level, check, detail = _run_check_on_root(root)
            self.assertEqual(level, "FAIL")
            self.assertEqual(check, "source flag is independent")
            self.assertIn("small-knowledge", detail)
            self.assertIn("22/22", detail)

    def test_fails_on_386_of_387_parent_derived_with_zero_0_1_mismatches(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            # Mirrors vocology-knowledge before fix: 285 (1,1), 101 (0,0), 1 refuted (0,1), 0 (1,0).
            rows = (
                [(1, 1, "confirmed")] * 285
                + [(0, 0, "unfindable")] * 101
                + [(0, 1, "refuted")]
            )
            _make_finding_sources_kb(root, "vocology-sim-knowledge", rows)
            level, check, detail = _run_check_on_root(root)
            self.assertEqual(level, "FAIL")
            self.assertEqual(check, "source flag is independent")
            self.assertIn("vocology-sim-knowledge", detail)
            self.assertIn("386/387", detail)

    def test_fails_on_22_unannotated_finding_sources_rows_even_without_mirroring(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            # Low agreement (50%, with two-way mismatches) so mirroring does NOT trigger,
            # but 100% of non-null exists_verified rows have empty/null verifier_note.
            rows = (
                [(1, 1, None)] * 6
                + [(0, 0, "")] * 5
                + [(1, 0, "   ")] * 6
                + [(0, 1, None)] * 5
            )
            _make_finding_sources_kb(root, "unannotated-knowledge", rows)
            level, check, detail = _run_check_on_root(root)
            self.assertEqual(level, "FAIL")
            self.assertEqual(check, "source flag is independent")
            self.assertIn("unannotated-knowledge", detail)
            self.assertIn("verifier_note", detail)

    def test_passes_on_rust_knowledge_like_two_way_mismatches(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            # Mirrors rust-knowledge/recipes.db: 1,399 matches + 2 (e=0, s=1) + 8 (e=1, s=0) = 1,409.
            rows = (
                [(1, 1)] * 1390
                + [(0, 0)] * 9
                + [(0, 1)] * 2
                + [(1, 0)] * 8
            )
            _make_sources_kb(root, "rust-sim-knowledge", rows)
            level, check, _detail = _run_check_on_root(root)
            self.assertEqual(level, "PASS")
            self.assertEqual(check, "source flag is independent")

    def test_passes_on_docker_knowledge_like_annotated_finding_sources(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            rows = (
                [(1, 1, "checked 2026-09-14")] * 190
                + [(0, 0, None)] * 8
                + [(0, 1, "source exists, claim unsupported")] * 19
                + [(1, 0, "dead link")] * 4
            )
            _make_finding_sources_kb(root, "docker-sim-knowledge", rows)
            level, check, _detail = _run_check_on_root(root)
            self.assertEqual(level, "PASS")
            self.assertEqual(check, "source flag is independent")

    def test_passes_on_null_flags_and_below_minimum_sample_size(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_sources_kb(root, "all-null-knowledge", [(1, None)] * 50)
            _make_sources_kb(root, "tiny-knowledge", [(1, 1)] * 9)
            level, check, _detail = _run_check_on_root(root)
            self.assertEqual(level, "PASS")
            self.assertEqual(check, "source flag is independent")

    def test_opens_database_read_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            db_path = _make_sources_kb(root, "ro-knowledge", [(1, None)] * 20)
            os.chmod(db_path, 0o444)
            try:
                level, _check, _detail = _run_check_on_root(root)
                self.assertEqual(level, "PASS")
            finally:
                os.chmod(db_path, 0o644)


if __name__ == "__main__":
    unittest.main()
