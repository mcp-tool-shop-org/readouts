"""Regression tests for wave loader dispatch_path resolution and verify.py provenance checks.

Standard library only (runs via ``python -m unittest discover -s tests`` in CI).
"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import verify  # noqa: E402


def _load_module(name: str, path: Path, extra_sys_path: Path | None = None):
    if extra_sys_path is not None and str(extra_sys_path) not in sys.path:
        sys.path.insert(0, str(extra_sys_path))
    spec = importlib.util.spec_from_file_location(name, str(path))
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestWaveLoaders(unittest.TestCase):
    def test_xrpl_reingest_waves_2_to_10_preserves_dispatch_paths(self) -> None:
        kb = ROOT / "xrpl-knowledge"
        mod = _load_module("xrpl_load_db", kb / "scripts" / "load_db.py", kb / "scripts")
        with tempfile.TemporaryDirectory() as tmp:
            tmp_db = Path(tmp) / "xrpl.db"
            shutil.copy2(kb / "xrpl.db", tmp_db)
            mod.DB = str(tmp_db)
            expected = {
                2: "waves/wave-02-nft-assets/dispatch.md",
                3: "waves/wave-03-game-economies/dispatch.md",
                4: "waves/wave-04-payments/dispatch.md",
                5: "waves/wave-05-identity/dispatch.md",
                6: "waves/wave-06-programmability/dispatch.md",
                7: None,
                8: "waves/wave-08-study-036-hooks-sidechain-deepen/dispatch.md",
                9: "waves/wave-09-study-056-amendment-pending/dispatch.md",
                10: "waves/wave-10-study-057-hooks-evm/dispatch.md",
            }
            for wn in range(2, 11):
                wave_dirs = sorted((kb / "waves").glob(f"wave-{wn:02d}-*"))
                self.assertEqual(len(wave_dirs), 1, f"expected 1 dir for xrpl wave {wn}")
                raw = wave_dirs[0] / "research-raw.json"
                with contextlib.redirect_stdout(io.StringIO()):
                    mod.main(str(raw))
            con = sqlite3.connect(str(tmp_db))
            try:
                rows = dict(con.execute(
                    "SELECT wave_number, dispatch_path FROM waves WHERE wave_number BETWEEN 2 AND 10"
                ).fetchall())
            finally:
                con.close()
            self.assertEqual(rows, expected)

    def test_model_reingest_waves_2_to_5_preserves_dispatch_paths(self) -> None:
        kb = ROOT / "model-knowledge"
        mod = _load_module("model_load_db", kb / "scripts" / "load_db.py", kb / "scripts")
        with tempfile.TemporaryDirectory() as tmp:
            tmp_db = Path(tmp) / "models.db"
            shutil.copy2(kb / "models.db", tmp_db)
            mod.DB = str(tmp_db)
            expected = {
                2: "waves/wave-02-deep/dispatch.md",
                3: "waves/wave-03-roundout/dispatch.md",
                4: "waves/wave-04-tail/dispatch.md",
                5: "waves/wave-05-addendum/dispatch.md",
            }
            for wn in range(2, 6):
                wave_dirs = sorted((kb / "waves").glob(f"wave-{wn:02d}-*"))
                self.assertEqual(len(wave_dirs), 1, f"expected 1 dir for model wave {wn}")
                raw = wave_dirs[0] / "research-raw.json"
                with contextlib.redirect_stdout(io.StringIO()):
                    mod.main(str(raw))
            con = sqlite3.connect(str(tmp_db))
            try:
                rows = dict(con.execute(
                    "SELECT wave_number, dispatch_path FROM waves WHERE wave_number BETWEEN 2 AND 5"
                ).fetchall())
            finally:
                con.close()
            self.assertEqual(rows, expected)

    def test_training_wave_17_present_and_reingestible(self) -> None:
        kb = ROOT / "training-knowledge"
        con = sqlite3.connect(f"file:{kb / 'training.db'}?mode=ro", uri=True)
        try:
            row = con.execute(
                "SELECT wave_number, dispatch_path, agent_count FROM waves WHERE wave_number=17"
            ).fetchone()
        finally:
            con.close()
        self.assertIsNotNone(row)
        self.assertEqual(row[0], 17)
        self.assertEqual(row[1], "waves/wave-17-study-dataset-production-doctrine/dispatch.md")
        self.assertEqual(row[2], 8)

        mod = _load_module("training_load_db", kb / "scripts" / "load_db.py", kb / "scripts")
        with tempfile.TemporaryDirectory() as tmp:
            tmp_db = Path(tmp) / "training.db"
            shutil.copy2(kb / "training.db", tmp_db)
            mod.DB = str(tmp_db)
            raw = kb / "waves" / "wave-17-study-dataset-production-doctrine" / "research-raw.json"
            with contextlib.redirect_stdout(io.StringIO()):
                mod.main(str(raw))
            con2 = sqlite3.connect(str(tmp_db))
            try:
                row2 = con2.execute(
                    "SELECT wave_number, dispatch_path, agent_count FROM waves WHERE wave_number=17"
                ).fetchone()
            finally:
                con2.close()
            self.assertEqual(row2, row)


class TestVerifyWaveProvenance(unittest.TestCase):
    def _make_kb(self, root: Path, name: str = "demo-knowledge") -> tuple[Path, Path]:
        kb = root / name
        (kb / "waves").mkdir(parents=True)
        db = kb / "demo.db"
        con = sqlite3.connect(str(db))
        try:
            con.execute(
                "CREATE TABLE waves (id INTEGER PRIMARY KEY, wave_number INTEGER UNIQUE, "
                "title TEXT, dispatch_path TEXT)"
            )
            con.commit()
        finally:
            con.close()
        return kb, db

    def _run_single_check(self, root: Path, fn) -> tuple[str, str, str]:
        orig_root = verify.ROOT
        orig_results = list(verify.results)
        try:
            verify.ROOT = str(root)
            verify.results.clear()
            fn()
            self.assertEqual(len(verify.results), 1)
            return verify.results[0]
        finally:
            verify.ROOT = orig_root
            verify.results[:] = orig_results

    def test_dispatch_path_check_catches_missing_and_mispointed(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            kb, db = self._make_kb(root)
            w1 = kb / "waves" / "wave-01-init"
            w1.mkdir()
            (w1 / "dispatch.md").write_text("# w1\n", encoding="utf-8")
            con = sqlite3.connect(str(db))
            try:
                con.execute(
                    "INSERT INTO waves(wave_number, title, dispatch_path) VALUES (1, 'W1', 'waves/wave-01-init/dispatch.md')"
                )
                con.execute(
                    "INSERT INTO waves(wave_number, title, dispatch_path) VALUES (2, 'W2', 'waves/wave-01-init/dispatch.md')"
                )
                con.execute(
                    "INSERT INTO waves(wave_number, title, dispatch_path) VALUES (3, 'W3', 'waves/wave-03-missing/dispatch.md')"
                )
                con.commit()
            finally:
                con.close()
            level, check, detail = self._run_single_check(root, verify.check_dispatch_paths)
            self.assertEqual(level, "FAIL")
            self.assertEqual(check, "dispatch paths resolve")
            self.assertIn("points to wave 1", detail)
            self.assertIn("missing waves/wave-03-missing/dispatch.md", detail)

    def test_wave_reconciliation_catches_unlisted_db_and_fs_gaps(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            kb, db = self._make_kb(root)
            (kb / "waves" / "wave-02-uningested").mkdir()
            con = sqlite3.connect(str(db))
            try:
                con.execute("INSERT INTO waves(wave_number, title, dispatch_path) VALUES (1, 'W1', NULL)")
                con.commit()
            finally:
                con.close()
            level, check, detail = self._run_single_check(root, verify.check_wave_reconciliation)
            self.assertEqual(level, "FAIL")
            self.assertEqual(check, "waves match filesystem")
            self.assertIn("wave 2 dir on disk has no DB row", detail)
            self.assertIn("DB wave 1 has no wave-* dir", detail)

    def test_new_incomplete_wave_fails_provenance_check(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            kb, db = self._make_kb(root)
            w1 = kb / "waves" / "wave-01-new"
            w1.mkdir()
            (w1 / "dispatch.md").write_text("# w1\n", encoding="utf-8")
            (w1 / "research-raw.json").write_text("{}\n", encoding="utf-8")
            # Intentionally omit verification.md
            con = sqlite3.connect(str(db))
            try:
                con.execute(
                    "INSERT INTO waves(wave_number, title, dispatch_path) VALUES (1, 'W1', 'waves/wave-01-new/dispatch.md')"
                )
                con.commit()
            finally:
                con.close()
            level, check, detail = self._run_single_check(root, verify.check_wave_provenance)
            self.assertEqual(level, "FAIL")
            self.assertEqual(check, "wave provenance receipts")
            self.assertIn("demo-knowledge/wave-01-new missing verification.md", detail)
            self.assertEqual(verify.CODES[check][0], "STATE_WAVE_PROVENANCE_INCOMPLETE")

    def test_manifest_counts_and_verify_cli_contracts(self) -> None:
        manifest_path = ROOT / "wave-provenance-manifest.json"
        with open(manifest_path, encoding="utf-8") as fh:
            manifest = json.load(fh)
        self.assertEqual(len(manifest["incomplete_waves"]), 86)
        self.assertEqual(sum(len(v) for v in manifest["db_only_waves"].values()), 3)

        env = dict(os.environ, PYTHONUTF8="1", PYTHONWARNINGS="error", PYTHONWARNDEFAULTENCODING="1")
        r_json = subprocess.run(
            [sys.executable, "-W", "error", "-X", "warn_default_encoding", str(ROOT / "verify.py"), "--json"],
            capture_output=True, text=True, encoding="utf-8", env=env,
        )
        self.assertEqual(r_json.returncode, 0, r_json.stderr)
        rows = {json.loads(line)["check"]: json.loads(line) for line in r_json.stdout.strip().splitlines()}
        self.assertEqual(rows["dispatch paths resolve"]["level"], "PASS")
        self.assertEqual(rows["waves match filesystem"]["level"], "PASS")
        self.assertEqual(rows["wave provenance receipts"]["level"], "WARN")
        self.assertEqual(rows["wave provenance receipts"]["code"], "STATE_WAVE_PROVENANCE_INCOMPLETE")

        r_strict = subprocess.run(
            [sys.executable, "-W", "error", "-X", "warn_default_encoding", str(ROOT / "verify.py"), "--strict"],
            capture_output=True, text=True, encoding="utf-8", env=env,
        )
        self.assertEqual(r_strict.returncode, 1)


if __name__ == "__main__":
    unittest.main()
