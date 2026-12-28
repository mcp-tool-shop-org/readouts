"""Regression tests for compile_oracle.py and openrouter_lane.py sandboxing & env scrubbing.

Standard library only (runs via ``python -m unittest discover -s tests`` in CI).
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT / "rust-knowledge" / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import compile_oracle  # noqa: E402
import openrouter_lane  # noqa: E402


class TestScrubbedEnv(unittest.TestCase):
    def test_strips_secrets_and_keeps_allowlist(self) -> None:
        base = {
            "PATH": "/usr/bin:/bin",
            "RUSTUP_HOME": "/opt/rustup",
            "CARGO_HOME": "/opt/cargo",
            "OPENROUTER_API_KEY": "sk-or-secret-value",
            "AWS_SECRET_ACCESS_KEY": "aws-secret",
            "GH_TOKEN": "ghp_secret",
            "CUSTOM_SECRET": "do-not-leak",
        }
        env = compile_oracle.scrubbed_env(tmp_dir="/tmp/scratch", include_toolchain=True, base_env=base)
        self.assertEqual(env["PATH"], "/usr/bin:/bin")
        self.assertEqual(env["RUSTUP_HOME"], "/opt/rustup")
        self.assertEqual(env["CARGO_HOME"], "/opt/cargo")
        self.assertEqual(env["TMPDIR"], "/tmp/scratch")
        self.assertEqual(env["TEMP"], "/tmp/scratch")
        self.assertEqual(env["TMP"], "/tmp/scratch")
        for secret in ("OPENROUTER_API_KEY", "AWS_SECRET_ACCESS_KEY", "GH_TOKEN", "CUSTOM_SECRET"):
            self.assertNotIn(secret, env)

    def test_excludes_toolchain_vars_when_disabled(self) -> None:
        base = {
            "PATH": "/usr/bin:/bin",
            "RUSTUP_HOME": "/opt/rustup",
            "CARGO_HOME": "/opt/cargo",
            "OPENROUTER_API_KEY": "sk-or-secret-value",
        }
        env = compile_oracle.scrubbed_env(tmp_dir="/tmp/scratch", include_toolchain=False, base_env=base)
        self.assertIn("PATH", env)
        self.assertNotIn("RUSTUP_HOME", env)
        self.assertNotIn("CARGO_HOME", env)
        self.assertNotIn("OPENROUTER_API_KEY", env)


class TestFailClosedSandboxing(unittest.TestCase):
    def test_run_check_refuses_unsandboxed_runs_by_default(self) -> None:
        chk = {
            "expect": "runs",
            "edition": "2024",
            "target": "host",
            "source": 'fn main() { println!("hi"); }',
            "stdout": "hi",
        }
        with mock.patch.object(compile_oracle, "detect_sandbox", return_value=(None, None)), \
             mock.patch.object(compile_oracle.subprocess, "run") as mock_run:
            res = compile_oracle.run_check(chk, ext={})
        self.assertFalse(res["ok"])
        self.assertIn("SANDBOX REQUIRED", res["note"])
        self.assertIn("--allow-unsandboxed", res["note"])
        mock_run.assert_not_called()

    def test_run_check_require_sandbox_refuses_compiles_without_backend(self) -> None:
        chk = {
            "expect": "compiles",
            "edition": "2024",
            "target": "host",
            "source": "pub fn f() -> u32 { 1 }",
        }
        sandbox = compile_oracle.SandboxConfig(backend=None, allow_unsandboxed=False, require_sandbox=True)
        with mock.patch.object(compile_oracle.subprocess, "run") as mock_run:
            res = compile_oracle.run_check(chk, ext={}, sandbox=sandbox)
        self.assertFalse(res["ok"])
        self.assertIn("SANDBOX REQUIRED", res["note"])
        mock_run.assert_not_called()

    def test_run_check_allow_unsandboxed_scrubs_child_env(self) -> None:
        chk = {
            "expect": "runs",
            "edition": "2024",
            "target": "host",
            "source": 'fn main() { println!("42"); }',
            "stdout": "42",
        }
        sandbox = compile_oracle.SandboxConfig(backend=None, allow_unsandboxed=True, require_sandbox=False)
        calls: list[tuple[list[str], dict[str, str]]] = []

        def fake_run(cmd, **kwargs):
            calls.append((list(cmd), dict(kwargs.get("env") or {})))
            if len(calls) == 1:
                return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")
            return subprocess.CompletedProcess(cmd, 0, stdout="42\n", stderr="")

        with mock.patch.dict(os.environ, {"OPENROUTER_API_KEY": "sk-secret", "OTHER_SECRET": "nope"}), \
             mock.patch.object(compile_oracle, "tool", return_value="/usr/bin/rustc"), \
             mock.patch.object(compile_oracle.subprocess, "run", side_effect=fake_run):
            res = compile_oracle.run_check(chk, ext={}, sandbox=sandbox)

        self.assertTrue(res["ok"], res)
        self.assertEqual(len(calls), 2)
        for _cmd, env in calls:
            self.assertNotIn("OPENROUTER_API_KEY", env)
            self.assertNotIn("OTHER_SECRET", env)
            self.assertIn("TMPDIR", env)
        # Executed binary should not receive toolchain env vars.
        self.assertNotIn("RUSTUP_HOME", calls[1][1])
        self.assertNotIn("CARGO_HOME", calls[1][1])

    def test_run_check_bwrap_wraps_compile_and_run_with_network_disabled(self) -> None:
        chk = {
            "expect": "runs",
            "edition": "2024",
            "target": "host",
            "source": 'fn main() { println!("ok"); }',
            "stdout": "ok",
        }
        sandbox = compile_oracle.SandboxConfig(backend="bwrap", bwrap_bin="/usr/bin/bwrap")
        calls: list[tuple[list[str], dict[str, str]]] = []

        def fake_run(cmd, **kwargs):
            calls.append((list(cmd), dict(kwargs.get("env") or {})))
            if len(calls) == 1:
                return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")
            return subprocess.CompletedProcess(cmd, 0, stdout="ok\n", stderr="")

        with mock.patch.dict(os.environ, {"OPENROUTER_API_KEY": "sk-secret"}), \
             mock.patch.object(compile_oracle, "tool", return_value="/usr/bin/rustc"), \
             mock.patch.object(compile_oracle.subprocess, "run", side_effect=fake_run):
            res = compile_oracle.run_check(chk, ext={}, sandbox=sandbox)

        self.assertTrue(res["ok"], res)
        self.assertEqual(len(calls), 2)
        for cmd, env in calls:
            self.assertEqual(cmd[0], "/usr/bin/bwrap")
            self.assertIn("--unshare-net", cmd)
            self.assertIn("--clearenv", cmd)
            self.assertIn("--bind", cmd)
            self.assertNotIn("OPENROUTER_API_KEY", env)
            self.assertNotIn("OPENROUTER_API_KEY", cmd)

    def test_run_check_docker_wraps_compile_and_run_with_network_none(self) -> None:
        chk = {
            "expect": "runs",
            "edition": "2024",
            "target": "host",
            "source": 'fn main() { println!("ok"); }',
            "stdout": "ok",
        }
        sandbox = compile_oracle.SandboxConfig(
            backend="docker",
            image="rust:1.98.1-slim",
            docker_bin="/usr/bin/docker",
        )
        calls: list[tuple[list[str], dict[str, str]]] = []

        def fake_run(cmd, **kwargs):
            calls.append((list(cmd), dict(kwargs.get("env") or {})))
            if len(calls) == 1:
                return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")
            return subprocess.CompletedProcess(cmd, 0, stdout="ok\n", stderr="")

        with mock.patch.dict(os.environ, {"OPENROUTER_API_KEY": "sk-secret"}), \
             mock.patch.object(compile_oracle, "tool", return_value="/usr/bin/rustc"), \
             mock.patch.object(compile_oracle.subprocess, "run", side_effect=fake_run):
            res = compile_oracle.run_check(chk, ext={}, sandbox=sandbox)

        self.assertTrue(res["ok"], res)
        self.assertEqual(len(calls), 2)
        for cmd, env in calls:
            self.assertEqual(cmd[:3], ["/usr/bin/docker", "run", "--rm"])
            self.assertIn("--network=none", cmd)
            self.assertIn("--cap-drop=ALL", cmd)
            self.assertIn("--read-only", cmd)
            self.assertIn("rust:1.98.1-slim", cmd)
            self.assertNotIn("OPENROUTER_API_KEY", env)
            self.assertFalse(any("OPENROUTER_API_KEY" in a for a in cmd))
            self.assertFalse(any(a.startswith("PATH=") for a in cmd))
        # Container rustc invocation drops the host rustup +toolchain prefix.
        img_idx = calls[0][0].index("rust:1.98.1-slim")
        self.assertEqual(calls[0][0][img_idx + 1], "rustc")
        self.assertNotEqual(calls[0][0][img_idx + 2], f"+{compile_oracle.TOOLCHAIN}")

    def test_wasm_probe_scrubs_env(self) -> None:
        captured: dict[str, str] = {}

        def fake_run(cmd, **kwargs):
            captured.update(kwargs.get("env") or {})
            return subprocess.CompletedProcess(cmd, 0, stdout='{"exports":["memory"],"imports":[]}', stderr="")

        with mock.patch.dict(os.environ, {"OPENROUTER_API_KEY": "sk-secret", "EXTRA_SECRET": "hidden"}), \
             mock.patch.object(compile_oracle.shutil, "which", return_value="/usr/bin/node"), \
             mock.patch.object(compile_oracle.subprocess, "run", side_effect=fake_run):
            out = compile_oracle.wasm_probe("/tmp/fake.wasm", None)

        self.assertEqual(out["exports"], ["memory"])
        self.assertNotIn("OPENROUTER_API_KEY", captured)
        self.assertNotIn("EXTRA_SECRET", captured)


class TestOpenRouterLaneOracle(unittest.TestCase):
    def test_oracle_requires_sandbox_and_scrubs_env(self) -> None:
        with tempfile.TemporaryDirectory(prefix="rk-test-") as tmp:
            lane_path = os.path.join(tmp, "lane.json")
            out_path = lane_path + ".oracle.json"
            with open(lane_path, "w", encoding="utf-8") as fh:
                json.dump({"recipes": []}, fh)

            recorded: dict = {}

            def fake_run(cmd, **kwargs):
                recorded["cmd"] = list(cmd)
                recorded["env"] = dict(kwargs.get("env") or {})
                with open(out_path, "w", encoding="utf-8") as fh:
                    json.dump([{"ok": True, "slug": "demo", "index": 0}], fh)
                return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

            with mock.patch.dict(os.environ, {"OPENROUTER_API_KEY": "sk-secret", "PRIVATE_TOKEN": "tok"}), \
                 mock.patch.object(openrouter_lane.subprocess, "run", side_effect=fake_run):
                results = openrouter_lane.oracle(lane_path)

            self.assertEqual(len(results), 1)
            self.assertIn("--require-sandbox", recorded["cmd"])
            self.assertNotIn("--allow-unsandboxed", recorded["cmd"])
            self.assertNotIn("OPENROUTER_API_KEY", recorded["env"])
            self.assertNotIn("PRIVATE_TOKEN", recorded["env"])

    def test_oracle_halts_when_sandbox_unavailable(self) -> None:
        with tempfile.TemporaryDirectory(prefix="rk-test-") as tmp:
            lane_path = os.path.join(tmp, "lane.json")
            with open(lane_path, "w", encoding="utf-8") as fh:
                json.dump({"recipes": []}, fh)

            def fake_run(cmd, **kwargs):
                return subprocess.CompletedProcess(cmd, 2, stdout="", stderr="SANDBOX REQUIRED: no backend")

            with mock.patch.object(openrouter_lane.subprocess, "run", side_effect=fake_run):
                with self.assertRaises(SystemExit) as ctx:
                    openrouter_lane.oracle(lane_path)
            self.assertIn("SANDBOX REQUIRED", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
