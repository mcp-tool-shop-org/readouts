"""Regression tests for tensor-engine-knowledge schema unification and lossless rebuildability."""

from __future__ import annotations

import glob
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEK = ROOT / "tensor-engine-knowledge"

if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import verify


RECIPE_TABLES = [
    "recipes",
    "recipe_targets",
    "recipe_variants",
    "recipe_params",
    "recipe_constraints",
    "recipe_steps",
    "recipe_baselines",
    "recipe_golden",
    "recipe_compensators",
    "recipe_artifacts",
    "recipe_techniques",
]


class TestTensorEngineSchemaAndRebuild(unittest.TestCase):
    def test_schema_exact_parity_including_column_order(self) -> None:
        c_real = sqlite3.connect(f"file:{TEK / 'engines.db'}?mode=ro", uri=True)
        c_mem = sqlite3.connect(":memory:")
        try:
            with open(TEK / "schema.sql", encoding="utf-8") as fh:
                c_mem.executescript(fh.read())
            o_real, col_real = verify._schema_fingerprint(c_real)
            o_mem, col_mem = verify._schema_fingerprint(c_mem)
        finally:
            c_real.close()
            c_mem.close()

        self.assertEqual(o_real, o_mem)
        self.assertEqual(col_real, col_mem)
        self.assertEqual(col_real["recipes"].index("executable"), 15)

    def test_all_21_waves_have_research_raw_and_valid_dispatch_path(self) -> None:
        con = sqlite3.connect(f"file:{TEK / 'engines.db'}?mode=ro", uri=True)
        try:
            rows = con.execute(
                "SELECT wave_number, dispatch_path FROM waves ORDER BY wave_number"
            ).fetchall()
        finally:
            con.close()

        self.assertEqual([r[0] for r in rows], list(range(1, 22)))
        for wave_num, dispatch_path in rows:
            with self.subTest(wave=wave_num):
                self.assertTrue(dispatch_path, f"wave {wave_num} missing dispatch_path")
                self.assertTrue(
                    (TEK / dispatch_path).is_file(),
                    f"wave {wave_num} dispatch_path does not exist: {dispatch_path}",
                )
                matches = list((TEK / "waves").glob(f"wave-{wave_num:02d}-*/research-raw.json"))
                self.assertEqual(
                    len(matches), 1, f"wave {wave_num} expected 1 research-raw.json, found {matches}"
                )

    def test_clean_rebuild_zero_row_loss(self) -> None:
        env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
        with tempfile.TemporaryDirectory(prefix="test_tek_rebuild_") as td:
            kb_copy = os.path.join(td, "tensor-engine-knowledge")
            os.makedirs(kb_copy)
            shutil.copy2(TEK / "schema.sql", os.path.join(kb_copy, "schema.sql"))
            shutil.copytree(TEK / "scripts", os.path.join(kb_copy, "scripts"))
            shutil.copytree(TEK / "waves", os.path.join(kb_copy, "waves"))
            shutil.copytree(TEK / "recipes", os.path.join(kb_copy, "recipes"))
            os.symlink(str(ROOT / "shared"), os.path.join(td, "shared"))

            wave_files = sorted(glob.glob(os.path.join(kb_copy, "waves", "*", "research-raw.json")))
            self.assertEqual(len(wave_files), 21)
            for wf in wave_files:
                r = subprocess.run(
                    [sys.executable, os.path.join(kb_copy, "scripts", "load_db.py"), wf],
                    capture_output=True, text=True, encoding="utf-8", env=env,
                )
                self.assertEqual(r.returncode, 0, f"load_db failed on {wf}: {r.stderr}")

            c_real = sqlite3.connect(f"file:{TEK / 'engines.db'}?mode=ro", uri=True)
            c_new = sqlite3.connect(f"file:{os.path.join(kb_copy, 'engines.db')}?mode=ro", uri=True)
            try:
                self.assertEqual(c_new.execute("PRAGMA integrity_check").fetchone()[0], "ok")
                self.assertEqual(c_new.execute("PRAGMA foreign_key_check").fetchall(), [])

                for tbl in ["waves", "engines", "sources", "config_recipes"] + RECIPE_TABLES:
                    n_real = c_real.execute(f'SELECT COUNT(*) FROM "{tbl}"').fetchone()[0]
                    n_new = c_new.execute(f'SELECT COUNT(*) FROM "{tbl}"').fetchone()[0]
                    self.assertGreaterEqual(n_new, n_real, f"row loss in {tbl}: {n_new} < {n_real}")

                total_recipe_rows = sum(
                    c_new.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0] for t in RECIPE_TABLES
                )
                self.assertEqual(total_recipe_rows, 641)

                chatter = c_new.execute(
                    "SELECT slug, verified FROM engines WHERE slug='chatterbox-tts'"
                ).fetchone()
                self.assertEqual(chatter, ("chatterbox-tts", 1))
            finally:
                c_real.close()
                c_new.close()


if __name__ == "__main__":
    unittest.main()
