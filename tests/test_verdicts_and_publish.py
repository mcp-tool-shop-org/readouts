"""Unit tests for shared/merge_verdicts.py, shared/sync_readme_table.py, and shared/publish_public.py.

Standard library only. All tests run in isolated temporary directories with mocked
external commands where needed.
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
REPO_ROOT = TESTS_DIR.parent
SHARED_DIR = REPO_ROOT / "shared"
for _p in (str(REPO_ROOT), str(SHARED_DIR), str(TESTS_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import merge_verdicts  # noqa: E402
import publish_public  # noqa: E402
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
        # .input.json must be ignored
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

        # Re-running updates existing entries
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


class TestPublishPublic(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.clone = self.root / "public-clone"
        self.clone.mkdir()

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_atlas_pin_and_errors(self) -> None:
        with self.assertRaises(publish_public.Halt):
            publish_public.atlas_pin(str(self.clone))

        wf = self.clone / ".github" / "workflows" / "verify.yml"
        wf.parent.mkdir(parents=True)
        wf.write_text("run: npx atlas check\n", encoding="utf-8")
        with self.assertRaises(publish_public.Halt):
            publish_public.atlas_pin(str(self.clone))

        wf.write_text("run: npx --yes @dogfood-lab/atlas@1.28.0 check\n", encoding="utf-8")
        self.assertEqual(publish_public.atlas_pin(str(self.clone)), "1.28.0")

    def test_take_lock_conflict_and_cleanup(self) -> None:
        git_dir = self.clone / ".git"
        git_dir.mkdir()
        with mock.patch.object(publish_public, "git", return_value=str(git_dir)):
            lock = publish_public.take_lock(str(self.clone))
            self.assertTrue(Path(lock).is_file())
            with self.assertRaises(publish_public.Halt):
                publish_public.take_lock(str(self.clone))
            Path(lock).unlink()

    def test_preflight_gates(self) -> None:
        # Wrong remote
        with mock.patch.object(publish_public, "git", side_effect=["https://github.com/org/readouts-internal.git"]):
            with self.assertRaises(publish_public.Halt):
                publish_public.preflight(str(self.clone))

        # Non-noreply email
        with mock.patch.object(
            publish_public,
            "git",
            side_effect=["https://github.com/mcp-tool-shop-org/readouts.git", "dev@example.invalid"],
        ):
            with self.assertRaises(publish_public.Halt):
                publish_public.preflight(str(self.clone))

        # Dirty clone
        with mock.patch.object(
            publish_public,
            "git",
            side_effect=[
                "https://github.com/mcp-tool-shop-org/readouts.git",
                "123+bot@users.noreply.github.com",
                " M README.md",
            ],
        ):
            with self.assertRaises(publish_public.Halt):
                publish_public.preflight(str(self.clone))

        # Clean preflight succeeds
        with mock.patch.object(
            publish_public,
            "git",
            side_effect=[
                "https://github.com/mcp-tool-shop-org/readouts.git",
                "123+bot@users.noreply.github.com",
                "",
                "",
                "",
                "",
            ],
        ):
            publish_public.preflight(str(self.clone))

    def test_site_audit_and_identity_clean_and_npx(self) -> None:
        with mock.patch.object(publish_public, "ROOT", str(self.root)):
            self.assertEqual(publish_public.site_audit(), "no site lockfile")

            lockfile = self.root / "public" / "site" / "package-lock.json"
            lockfile.parent.mkdir(parents=True)
            lockfile.write_text("{}", encoding="utf-8")

            with mock.patch.object(publish_public.shutil, "which", return_value=None):
                self.assertIn("npm is not on PATH", publish_public.site_audit())

            ok_res = mock.Mock(stdout=json.dumps({"metadata": {"vulnerabilities": {"high": 0, "critical": 0}}}))
            with (
                mock.patch.object(publish_public.shutil, "which", return_value="/usr/bin/npm"),
                mock.patch.object(publish_public, "run", return_value=ok_res),
            ):
                self.assertEqual(publish_public.site_audit(), "ok")

            bad_res = mock.Mock(stdout=json.dumps({"metadata": {"vulnerabilities": {"high": 2, "critical": 1}}}))
            with (
                mock.patch.object(publish_public.shutil, "which", return_value="/usr/bin/npm"),
                mock.patch.object(publish_public, "run", return_value=bad_res),
            ):
                self.assertIn("3 high or critical", publish_public.site_audit())

        with mock.patch.object(publish_public.shutil, "which", return_value=None):
            with self.assertRaises(publish_public.Halt):
                publish_public.npx()

        with mock.patch.object(publish_public.os.path, "isfile", return_value=False):
            with self.assertRaises(publish_public.Halt):
                publish_public.identity_clean(str(self.clone))

        with (
            mock.patch.object(publish_public.os.path, "isfile", return_value=True),
            mock.patch.object(publish_public, "run", return_value=mock.Mock(stdout="RESULT CLEAN\n")),
        ):
            self.assertTrue(publish_public.identity_clean(str(self.clone)))

    def test_main_publish_ready_and_halt_json(self) -> None:
        buf = io.StringIO()
        fake_report = {
            "clone": "public-clone",
            "pushed": False,
            "result": "ready: committed in the clone, not pushed (run again with --push)",
            "internal": "a" * 40,
            "last_published": "b" * 40,
            "commit": "c" * 40,
            "files_changed": 3,
            "atlas": "1.28.0",
        }
        with (
            mock.patch.object(publish_public, "publish", return_value=fake_report),
            contextlib.redirect_stdout(buf),
        ):
            rc = publish_public.main(["--clone", str(self.clone)])
        self.assertEqual(rc, 0)
        self.assertIn("files_changed: 3", buf.getvalue())

        buf2 = io.StringIO()
        with (
            mock.patch.object(publish_public, "publish", side_effect=publish_public.Halt("gate failed")),
            contextlib.redirect_stdout(buf2),
        ):
            rc2 = publish_public.main(["--clone", str(self.clone), "--json"])
        self.assertEqual(rc2, 2)
        payload = json.loads(buf2.getvalue())
        self.assertEqual(payload["result"], "halted")
        self.assertEqual(payload["reason"], "gate failed")


if __name__ == "__main__":
    unittest.main()
