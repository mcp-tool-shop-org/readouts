"""Unit tests for regen.py — monorepo rebuild orchestrator.

Standard library only. Uses stubbed KB scripts inside a temporary workspace.
"""

from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

TESTS_DIR = Path(__file__).resolve().parent
_BASE = TESTS_DIR.parent
REPO_ROOT = _BASE if (_BASE / "shared").is_dir() else _BASE.parent
for _p in (str(REPO_ROOT), str(TESTS_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import fixtures  # noqa: E402
import regen  # noqa: E402


def _write_stub(path: Path, marker: str, exit_code: int = 0) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"import pathlib, sys\n"
        f"with open('run_order.log', 'a', encoding='utf-8') as fh:\n"
        f"    fh.write({marker!r} + '\\n')\n"
        f"sys.exit({exit_code})\n",
        encoding="utf-8",
    )


class TestRegen(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _setup_workspace(self, *, fail_kb: str | None = None) -> None:
        _write_stub(self.root / "zeta-knowledge" / "scripts" / "regen.py", "kb:zeta",
                    exit_code=1 if fail_kb == "zeta" else 0)
        _write_stub(self.root / "alpha-knowledge" / "scripts" / "regen.py", "kb:alpha",
                    exit_code=1 if fail_kb == "alpha" else 0)
        _write_stub(self.root / "shared" / "gen_root_index.py", "root:index")
        _write_stub(self.root / "shared" / "gen_root_loadout.py", "root:loadout")

    def test_discovery_order_and_skip_ai_loadout_when_absent(self) -> None:
        self._setup_workspace()
        buf = io.StringIO()
        with (
            fixtures.chdir(self.root),
            mock.patch.object(regen, "ROOT", str(self.root)),
            mock.patch.object(regen.shutil, "which", return_value=None),
            contextlib.redirect_stdout(buf),
        ):
            regen.main()

        order = (self.root / "run_order.log").read_text(encoding="utf-8").splitlines()
        self.assertCountEqual(order[:2], ["kb:alpha", "kb:zeta"])
        self.assertEqual(order[2:], ["root:index", "root:loadout"])
        out = buf.getvalue()
        self.assertLess(out.index("# KB: alpha-knowledge"), out.index("# KB: zeta-knowledge"))
        self.assertIn("ai-loadout not on PATH — skipping validate", out)
        self.assertIn("2 KB(s) + root front door + root loadout", out)

    def test_runs_ai_loadout_validate_when_present(self) -> None:
        self._setup_workspace()
        real_run = regen.subprocess.run
        ai_calls: list[list[str]] = []

        def fake_run(cmd, *args, **kwargs):
            if cmd and cmd[0] == "/fake/ai-loadout":
                ai_calls.append(cmd)
                return mock.Mock(returncode=0)
            return real_run(cmd, *args, **kwargs)

        buf = io.StringIO()
        with (
            fixtures.chdir(self.root),
            mock.patch.object(regen, "ROOT", str(self.root)),
            mock.patch.object(regen.shutil, "which", return_value="/fake/ai-loadout"),
            mock.patch.object(regen.subprocess, "run", side_effect=fake_run),
            contextlib.redirect_stdout(buf),
        ):
            regen.main()

        self.assertEqual(len(ai_calls), 1)
        self.assertEqual(ai_calls[0][:2], ["/fake/ai-loadout", "validate"])
        self.assertTrue(ai_calls[0][2].replace("\\", "/").endswith(".claude/loadout/index.json"))

    def test_fail_fast_halts_on_step_failure(self) -> None:
        self._setup_workspace(fail_kb="alpha")
        buf = io.StringIO()
        with (
            fixtures.chdir(self.root),
            mock.patch.object(regen, "ROOT", str(self.root)),
            contextlib.redirect_stdout(buf),
        ):
            with self.assertRaises(SystemExit) as ctx:
                regen.main()

        self.assertIn("FAILED at: KB: alpha-knowledge", str(ctx.exception))

    def test_no_knowledge_bases_exits_with_error(self) -> None:
        buf = io.StringIO()
        with (
            fixtures.chdir(self.root),
            mock.patch.object(regen, "ROOT", str(self.root)),
            contextlib.redirect_stdout(buf),
        ):
            with self.assertRaises(SystemExit) as ctx:
                regen.main()
        self.assertIn("no knowledge bases found", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
