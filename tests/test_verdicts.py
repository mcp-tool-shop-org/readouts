"""Unit tests for shared/merge_verdicts.py and shared/sync_readme_table.py.

Standard library only. All tests run in isolated temporary directories.
"""

from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

TESTS_DIR = Path(__file__).resolve().parent
_BASE = TESTS_DIR.parent
REPO_ROOT = _BASE if (_BASE / "shared").is_dir() else _BASE.parent
SHARED_DIR = REPO_ROOT / "shared"
for _p in (str(REPO_ROOT), str(SHARED_DIR), str(TESTS_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import merge_verdicts  # noqa: E402
import sync_readme_table  # noqa: E402


class TestMergeVerdicts(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.kb = self.root / "demo-knowledge"
        self.lanes_dir = self.kb / "verification" / "sweep-01" / "lanes"
        self.lanes_dir.mkdir(parents=True)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _run_main(self, argv: list[str]) -> tuple[int, str]:
        buf = io.StringIO()
        with (
            mock.patch.object(merge_verdicts, "REPO", str(self.root)),
            mock.patch.object(sys, "argv", ["merge_verdicts.py", *argv]),
            contextlib.redirect_stdout(buf),
        ):
            rc = merge_verdicts.main()
        return rc, buf.getvalue()

    def test_merge_dry_run_write_update_and_email_redaction(self) -> None:
        lane_file = self.lanes_dir / "core.json"
        lane_file.write_text(
            json.dumps(
                {
                    "bucket": "core",
                    "verifier_note": "Retrieved live docs",
                    "verdicts": [
                        {
                            "slug": "alpha",
                            "verdict": "confirmed",
                            "verify_note": "Contact owner@example.invalid for license.",
                            "evidence_url": "https://example.invalid/alpha",
                        },
                        {
                            "slug": "beta",
                            "verdict": "corrected",
                            "verify_note": "Fixed year",
                            "corrections": {"year": 2025, "claim": "Updated via dev@example.invalid"},
                        },
                        {"slug": "gamma", "verdict": "refuted", "verify_note": "Claim false"},
                        {"slug": "delta", "verdict": "unfindable", "verify_note": "404"},
                    ],
                }
            ),
            encoding="utf-8",
        )
        (self.lanes_dir / "core.input.json").write_text('{"verdicts": []}', encoding="utf-8")

        rc_dry, out_dry = self._run_main(["--kb", "demo-knowledge", "--dry-run"])
        self.assertEqual(rc_dry, 0)
        self.assertIn("dry run - nothing written", out_dry)
        self.assertFalse((self.kb / "verification" / "verdicts.json").exists())

        rc_write, out_write = self._run_main(["--kb", "demo-knowledge"])
        self.assertEqual(rc_write, 0)
        self.assertIn("verdicts added    4", out_write)
        ledger = json.loads((self.kb / "verification" / "verdicts.json").read_text(encoding="utf-8"))
        self.assertEqual(ledger["verdicts"]["alpha"]["verified"], 1)
        self.assertNotIn("owner@example.invalid", ledger["verdicts"]["alpha"]["verify_note"])
        self.assertIn("<address on the source page>", ledger["verdicts"]["alpha"]["verify_note"])
        self.assertEqual(ledger["verdicts"]["beta"]["corrections"]["year"], 2025)
        self.assertNotIn("dev@example.invalid", ledger["verdicts"]["beta"]["corrections"]["claim"])
        self.assertEqual(ledger["verdicts"]["gamma"]["status"], "avoid")
        self.assertEqual(ledger["verdicts"]["delta"]["status"], "directional")

        rc_upd, out_upd = self._run_main(["--kb", "demo-knowledge"])
        self.assertEqual(rc_upd, 0)
        self.assertIn("verdicts updated  4", out_upd)

    def test_merge_rejects_malformed_rows_and_missing_kb(self) -> None:
        with self.assertRaises(SystemExit):
            self._run_main(["--kb", "nonexistent-kb"])

        bad_lane = self.lanes_dir / "bad.json"
        bad_lane.write_text(
            json.dumps(
                {
                    "verdicts": [
                        {"slug": "a", "verdict": "bogus"},
                        {"slug": "b", "verdict": "confirmed", "corrections": {"claim": "not allowed"}},
                        {"slug": "c", "verdict": "corrected"},
                    ]
                }
            ),
            encoding="utf-8",
        )
        rc, out = self._run_main(["--kb", "demo-knowledge"])
        self.assertEqual(rc, 2)
        self.assertIn("3 malformed verdict row(s)", out)
        self.assertFalse((self.kb / "verification" / "verdicts.json").exists())


class TestSyncReadmeTable(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.index_path = self.root / "index.json"
        self.readme_path = self.root / "README.md"
        self.index_path.write_text(
            json.dumps(
                {
                    "knowledge_bases": [
                        {
                            "kb": "alpha-knowledge",
                            "noun": "engines",
                            "what": "Alpha engines",
                            "entries": 3,
                            "domains": 2,
                            "waves": 1,
                            "verified": 3,
                        }
                    ]
                }
            ),
            encoding="utf-8",
        )
        self.readme_path.write_text(
            f"# Title\n\n{sync_readme_table.HEADER}\n{sync_readme_table.RULE}\n"
            "| [stale](stale/) | old | **0 entries** |\n\nTail.\n",
            encoding="utf-8",
        )

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _run_main(self, argv: list[str]) -> tuple[int, str]:
        buf = io.StringIO()
        with (
            mock.patch.object(sync_readme_table, "INDEX", str(self.index_path)),
            mock.patch.object(sync_readme_table, "README", str(self.readme_path)),
            mock.patch.object(sys, "argv", ["sync_readme_table.py", *argv]),
            contextlib.redirect_stdout(buf),
        ):
            rc = sync_readme_table.main()
        return rc, buf.getvalue()

    def test_check_stale_then_rewrite_then_check_clean(self) -> None:
        rc1, out1 = self._run_main(["--check"])
        self.assertEqual(rc1, 1)
        self.assertIn("stale", out1)

        rc2, out2 = self._run_main([])
        self.assertEqual(rc2, 0)
        self.assertIn("re-synced", out2)
        self.assertIn("alpha-knowledge", self.readme_path.read_text(encoding="utf-8"))

        rc3, out3 = self._run_main(["--check"])
        self.assertEqual(rc3, 0)
        self.assertIn("already current", out3)

    def test_render_errors_on_missing_header_or_rule(self) -> None:
        with self.assertRaises(SystemExit):
            sync_readme_table.render("# No table here\n", [])
        with self.assertRaises(SystemExit):
            sync_readme_table.render(f"{sync_readme_table.HEADER}\nnot-a-rule\n", [])


if __name__ == "__main__":
    unittest.main()
