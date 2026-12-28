"""Unit tests for the extended source-data and citation-parity checks in verify.py.

Standard library only (runs via ``python -m unittest discover -s tests`` in CI).
"""

from __future__ import annotations

import json
import os
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import verify


def _make_kb_db(kb_dir: Path, db_name: str = "models.db") -> Path:
    kb_dir.mkdir(parents=True, exist_ok=True)
    db_path = kb_dir / db_name
    con = sqlite3.connect(db_path)
    try:
        con.executescript(
            """
            CREATE TABLE models (
                id INTEGER PRIMARY KEY,
                slug TEXT NOT NULL,
                name TEXT NOT NULL,
                verified INTEGER NOT NULL DEFAULT 0
            );
            CREATE TABLE sources (
                id INTEGER PRIMARY KEY,
                model_id INTEGER,
                url TEXT,
                claim TEXT
            );
            """
        )
        con.commit()
    finally:
        con.close()
    return db_path


class TestVerifySourceAndCitationChecks(unittest.TestCase):
    def _run_check(self, root: Path, fn) -> list[tuple[str, str, str]]:
        old_root = verify.ROOT
        old_results = list(verify.results)
        try:
            verify.ROOT = str(root)
            verify.results.clear()
            fn()
            return list(verify.results)
        finally:
            verify.ROOT = old_root
            verify.results[:] = old_results

    def test_valid_source_urls_pass_and_fail(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            db = _make_kb_db(root / "alpha-knowledge")
            con = sqlite3.connect(db)
            try:
                con.execute("INSERT INTO models (id, slug, name, verified) VALUES (1, 'a', 'Alpha', 1)")
                con.execute("INSERT INTO sources (id, model_id, url, claim) VALUES (1, 1, 'https://example.com/doc', 'Valid claim')")
                con.commit()
            finally:
                con.close()

            res = self._run_check(root, verify.check_source_urls_valid)
            self.assertEqual(res[0][0], "PASS")

            # Add an excluded local dialog path -> must FAIL
            con = sqlite3.connect(db)
            try:
                con.execute(
                    "INSERT INTO sources (id, model_id, url, claim) VALUES (2, 1, 'model-knowledge/dialogs/comfy-agent/01.md', 'Internal')"
                )
                con.commit()
            finally:
                con.close()

            res = self._run_check(root, verify.check_source_urls_valid)
            self.assertEqual(res[0][0], "FAIL")
            self.assertIn("alpha-knowledge: 1", res[0][2])
            self.assertEqual(verify.CODES[res[0][1]][0], "STATE_INVALID_SOURCE_URL")

    def test_verified_claims_non_empty_pass_and_fail(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            db = _make_kb_db(root / "alpha-knowledge")
            con = sqlite3.connect(db)
            try:
                con.execute("INSERT INTO models (id, slug, name, verified) VALUES (1, 'a', 'Alpha', 1)")
                con.execute("INSERT INTO sources (id, model_id, url, claim) VALUES (1, 1, 'https://example.com/a', 'Verified claim')")
                con.commit()
            finally:
                con.close()

            res = self._run_check(root, verify.check_verified_claims_non_empty)
            self.assertEqual(res[0][0], "PASS")

            # Blank claim on a verified entry -> must FAIL
            con = sqlite3.connect(db)
            try:
                con.execute("INSERT INTO sources (id, model_id, url, claim) VALUES (2, 1, 'https://example.com/b', '   ')")
                con.commit()
            finally:
                con.close()

            res = self._run_check(root, verify.check_verified_claims_non_empty)
            self.assertEqual(res[0][0], "FAIL")
            self.assertIn("alpha-knowledge: 1", res[0][2])
            self.assertEqual(verify.CODES[res[0][1]][0], "STATE_EMPTY_VERIFIED_CLAIM")

    def test_root_citations_parity_pass_and_fail(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "oss-ecosystem-dispatch.md").write_text(
                "# Dispatch\n\n1. **First finding.** (https://example.com/1)\n2. **Second finding.** (https://example.com/2)\n",
                encoding="utf-8",
            )
            (root / "oss-ecosystem-citations.json").write_text(
                json.dumps([
                    {"id": "c1", "url": "https://example.com/1", "verification_status": "verified", "claim": "First"},
                    {"id": "c2", "url": "https://example.com/2", "verification_status": "verified", "claim": "Second"},
                ]),
                encoding="utf-8",
            )
            res = self._run_check(root, verify.check_root_citations_parity)
            self.assertEqual(res[0][0], "PASS")

            # Missing c2 + unresolved banner -> must FAIL
            (root / "oss-ecosystem-dispatch.md").write_text(
                "# Dispatch\n\n1. **First.**\n2. **Second.**\n\n## Step 5 — pending verification\nHeld until the Step-4 gate completes.\n",
                encoding="utf-8",
            )
            (root / "oss-ecosystem-citations.json").write_text(
                json.dumps([{"id": "c1", "claim": "First"}]),
                encoding="utf-8",
            )
            res = self._run_check(root, verify.check_root_citations_parity)
            self.assertEqual(res[0][0], "FAIL")
            self.assertIn("missing 1 citation", res[0][2])
            self.assertIn("missing valid http(s) url", res[0][2])
            self.assertIn("pending verification", res[0][2])
            self.assertEqual(verify.CODES[res[0][1]][0], "STATE_CITATIONS_PARITY")

    def test_unlinked_and_duplicate_sources_warn(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            db = _make_kb_db(root / "alpha-knowledge")
            con = sqlite3.connect(db)
            try:
                con.execute("INSERT INTO models (id, slug, name, verified) VALUES (1, 'a', 'Alpha', 1)")
                con.execute("INSERT INTO sources (id, model_id, url, claim) VALUES (1, 1, 'https://example.com/a', 'c1')")
                con.execute("INSERT INTO sources (id, model_id, url, claim) VALUES (2, 1, 'https://example.com/a', 'c2')")
                con.execute("INSERT INTO sources (id, model_id, url, claim) VALUES (3, NULL, 'https://example.com/b', 'c3')")
                con.commit()
            finally:
                con.close()

            res_u = self._run_check(root, verify.check_no_unlinked_sources)
            self.assertEqual(res_u[0][0], "WARN")
            self.assertEqual(verify.CODES[res_u[0][1]][0], "STATE_UNLINKED_SOURCE")

            res_d = self._run_check(root, verify.check_no_duplicate_source_urls)
            self.assertEqual(res_d[0][0], "WARN")
            self.assertEqual(verify.CODES[res_d[0][1]][0], "STATE_DUPLICATE_SOURCE_URL")


if __name__ == "__main__":
    unittest.main()
