#!/usr/bin/env python3
"""Regression tests for shared/verdicts.py, all 12 KB loaders, and tightened verify.py checks."""
from __future__ import annotations

import glob
import importlib.util
import json
import os
import shutil
import sqlite3
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "shared"))

import verdicts  # noqa: E402
import verify  # noqa: E402


def _load_module_from_path(name: str, path: str):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    scripts_dir = os.path.dirname(path)
    sys.path.insert(0, scripts_dir)
    try:
        spec.loader.exec_module(mod)
    finally:
        if sys.path and sys.path[0] == scripts_dir:
            sys.path.pop(0)
    return mod


class TestAllLoadersConform(unittest.TestCase):
    """Every public KB loader imports shared/verdicts.py and has no self-report fallback."""

    def test_all_twelve_loaders_import_verdicts_and_have_no_legacy_fallbacks(self):
        kbs = sorted(glob.glob(os.path.join(ROOT, "*-knowledge")))
        self.assertEqual(len(kbs), 12)
        for kb in kbs:
            loader = os.path.join(kb, "scripts", "load_db.py")
            self.assertTrue(os.path.isfile(loader), f"missing {loader}")
            with open(loader, encoding="utf-8") as fh:
                src = fh.read()
            self.assertIn("from verdicts import Verdicts, note_with_corrections", src, loader)
            self.assertIn("Verdicts(", src, loader)
            self.assertIn("note_with_corrections(", src, loader)
            self.assertNotIn('fnd.get("verified")', src, loader)
            self.assertNotIn("fnd.get('verified')", src, loader)
            self.assertNotIn("ACCEPT_IDS", src, loader)


class TestSharedVerdictsBlocks(unittest.TestCase):
    """Optional `blocks` parameter keeps cloud_verify authoritative without breaking defaults."""

    def test_blocks_restricts_to_cloud_verify(self):
        lane = {
            "verify": {"verdicts": [{"capability": "Foo", "overall": "confirmed"}]},
            "cloud_verify": {"verdicts": [{"capability": "Foo", "overall": "refuted"}]},
        }
        with tempfile.TemporaryDirectory() as tmp:
            v_cloud = verdicts.Verdicts(tmp, blocks=("cloud_verify",))
            v_cloud.use_lane(lane)
            self.assertEqual(v_cloud.for_entry("foo", "Foo")[:2], (0, "avoid"))

            # When cloud_verify is absent, verify alone must NOT promote to verified=1
            lane_pending = {"verify": {"verdicts": [{"capability": "Bar", "overall": "confirmed"}]}}
            v_cloud.use_lane(lane_pending)
            self.assertEqual(v_cloud.for_entry("bar", "Bar")[:2], (0, "directional"))

            # Default Verdicts(tmp) still reads both blocks
            v_default = verdicts.Verdicts(tmp)
            v_default.use_lane(lane_pending)
            self.assertEqual(v_default.for_entry("bar", "Bar")[:2], (1, "recommended"))


class TestLoaderBehavior(unittest.TestCase):
    """Synthetic end-to-end tests of migrated loaders."""

    def test_agent_tooling_and_docker_ignore_author_verified(self):
        for kb in ("agent-tooling-knowledge", "docker-knowledge"):
            with tempfile.TemporaryDirectory() as tmp:
                kb_dir = os.path.join(tmp, kb)
                os.makedirs(os.path.join(kb_dir, "waves", "wave-99-test"))
                shutil.copy(os.path.join(ROOT, kb, "schema.sql"), os.path.join(kb_dir, "schema.sql"))
                wave_path = os.path.join(kb_dir, "waves", "wave-99-test", "research-raw.json")
                with open(wave_path, "w", encoding="utf-8") as fh:
                    json.dump({
                        "wave": 99,
                        "date": "2026-12-28",
                        "lanes": [{
                            "slug": "test-lane",
                            "research": {
                                "findings": [{
                                    "name": "Author Self-Reported Finding",
                                    "claim": "Unverified claim",
                                    "verified": True,
                                    "status": "load-bearing",
                                }]
                            },
                        }],
                    }, fh)
                mod = _load_module_from_path(f"test_loader_{kb.replace('-', '_')}",
                                             os.path.join(ROOT, kb, "scripts", "load_db.py"))
                orig_root, orig_db, orig_schema = mod.ROOT, mod.DB, mod.SCHEMA
                try:
                    mod.ROOT = kb_dir
                    mod.DB = os.path.join(kb_dir, "findings.db")
                    mod.SCHEMA = os.path.join(kb_dir, "schema.sql")
                    mod.main(wave_path)
                finally:
                    mod.ROOT, mod.DB, mod.SCHEMA = orig_root, orig_db, orig_schema

                con = sqlite3.connect(os.path.join(kb_dir, "findings.db"))
                try:
                    row = con.execute("SELECT verified, status FROM findings").fetchone()
                finally:
                    con.close()
                self.assertEqual(row, (0, "directional"), f"{kb} must ignore author verified=True")

    def test_tensor_engine_loader_reads_verdicts_json_for_chatterbox(self):
        with tempfile.TemporaryDirectory() as tmp:
            kb_dir = os.path.join(tmp, "tensor-engine-knowledge")
            os.makedirs(os.path.join(kb_dir, "waves", "wave-05-test"))
            os.makedirs(os.path.join(kb_dir, "verification"))
            shutil.copy(os.path.join(ROOT, "tensor-engine-knowledge", "schema.sql"),
                        os.path.join(kb_dir, "schema.sql"))
            shutil.copy(os.path.join(ROOT, "tensor-engine-knowledge", "verification", "verdicts.json"),
                        os.path.join(kb_dir, "verification", "verdicts.json"))
            wave_path = os.path.join(kb_dir, "waves", "wave-05-test", "research-raw.json")
            with open(wave_path, "w", encoding="utf-8") as fh:
                json.dump({
                    "wave": 5,
                    "date": "2026-12-28",
                    "lanes": [{
                        "slug": "speech",
                        "research": {
                            "engines": [{
                                "slug": "chatterbox-tts",
                                "name": "Chatterbox TTS (Resemble AI)",
                                "status": "recommended",
                                "maturity_tier": "stable",
                            }]
                        },
                    }],
                }, fh)
            mod = _load_module_from_path("test_tensor_loader",
                                         os.path.join(ROOT, "tensor-engine-knowledge", "scripts", "load_db.py"))
            orig_root, orig_db, orig_schema = mod.ROOT, mod.DB, mod.SCHEMA
            try:
                mod.ROOT = kb_dir
                mod.DB = os.path.join(kb_dir, "engines.db")
                mod.SCHEMA = os.path.join(kb_dir, "schema.sql")
                mod.main(wave_path)
            finally:
                mod.ROOT, mod.DB, mod.SCHEMA = orig_root, orig_db, orig_schema

            con = sqlite3.connect(os.path.join(kb_dir, "engines.db"))
            try:
                row = con.execute("SELECT verified, verify_note FROM engines WHERE slug='chatterbox-tts'").fetchone()
            finally:
                con.close()
            self.assertEqual(row[0], 1)
            self.assertIn("Hands-on measurement", row[1])


class TestVerifySyntheticFailures(unittest.TestCase):
    """verify.py fails on wave-less verified rows, refuted collisions, -2 stripping, name-only, and unmarked corrections."""

    def _run_check(self, root_dir: str, check_fn):
        orig_root = verify.ROOT
        orig_results = list(verify.results)
        try:
            verify.ROOT = root_dir
            verify.results.clear()
            check_fn()
            return list(verify.results)
        finally:
            verify.ROOT = orig_root
            verify.results[:] = orig_results

    def _make_kb(self, root_dir: str, kb_name: str, rows: list[tuple[str, str, int, str]]):
        kb_dir = os.path.join(root_dir, kb_name)
        os.makedirs(kb_dir, exist_ok=True)
        con = sqlite3.connect(os.path.join(kb_dir, "findings.db"))
        try:
            con.execute(
                "CREATE TABLE findings (id INTEGER PRIMARY KEY, slug TEXT, name TEXT, verified INTEGER, verify_note TEXT)"
            )
            con.executemany(
                "INSERT INTO findings(slug, name, verified, verify_note) VALUES(?,?,?,?)",
                rows,
            )
            con.commit()
        finally:
            con.close()
        return kb_dir

    def test_waveless_verified_row_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            self._make_kb(tmp, "waveless-knowledge", [("orphan-slug", "Orphan", 1, "self")])
            res = self._run_check(tmp, verify.check_verified_is_external)
            self.assertEqual(res[0][0], "FAIL")
            self.assertIn("orphan-slug", res[0][2])

    def test_refuted_slug_sharing_base_with_confirmed_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            kb_dir = self._make_kb(tmp, "refute-knowledge", [
                ("shared-base", "Shared", 1, "ok"),
                ("shared-base-2", "Shared Refuted", 1, "bad"),
            ])
            os.makedirs(os.path.join(kb_dir, "verification"))
            with open(os.path.join(kb_dir, "verification", "verdicts.json"), "w", encoding="utf-8") as fh:
                json.dump({
                    "verdicts": {
                        "shared-base": {"verified": 1, "status": "recommended", "verdict": "confirmed"},
                        "shared-base-2": {"verified": 0, "status": "avoid", "verdict": "refuted"},
                    }
                }, fh)
            res = self._run_check(tmp, verify.check_verified_is_external)
            self.assertEqual(res[0][0], "FAIL")
            self.assertIn("shared-base-2", res[0][2])

    def test_trailing_digit_stripping_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            kb_dir = self._make_kb(tmp, "strip-knowledge", [("foo-2", "Foo Two", 1, "ok")])
            wdir = os.path.join(kb_dir, "waves", "wave-01")
            os.makedirs(wdir)
            with open(os.path.join(wdir, "research-raw.json"), "w", encoding="utf-8") as fh:
                json.dump({
                    "lanes": [{
                        "slug": "l1",
                        "research": {"findings": [{"slug": "foo", "name": "Foo"}]},
                        "verify": {"verdicts": [{"name": "Foo", "overall": "confirmed"}]},
                    }]
                }, fh)
            res = self._run_check(tmp, verify.check_verified_is_external)
            self.assertEqual(res[0][0], "FAIL")
            self.assertIn("foo-2", res[0][2])

    def test_name_only_match_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            kb_dir = self._make_kb(tmp, "nameonly-knowledge", [("different-slug", "Exact Name", 1, "ok")])
            wdir = os.path.join(kb_dir, "waves", "wave-01")
            os.makedirs(wdir)
            with open(os.path.join(wdir, "research-raw.json"), "w", encoding="utf-8") as fh:
                json.dump({
                    "lanes": [{
                        "slug": "l1",
                        "research": {"findings": [{"slug": "original-slug", "name": "Exact Name"}]},
                        "verify": {"verdicts": [{"name": "Exact Name", "overall": "confirmed"}]},
                    }]
                }, fh)
            res = self._run_check(tmp, verify.check_verified_is_external)
            self.assertEqual(res[0][0], "FAIL")
            self.assertIn("different-slug", res[0][2])

    def test_missing_corrected_prefix_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            kb_dir = self._make_kb(tmp, "corr-knowledge", [("c1", "C1", 1, "missing prefix")])
            os.makedirs(os.path.join(kb_dir, "verification"))
            with open(os.path.join(kb_dir, "verification", "verdicts.json"), "w", encoding="utf-8") as fh:
                json.dump({
                    "verdicts": {
                        "c1": {
                            "verified": 1,
                            "status": "load-bearing",
                            "verdict": "corrected",
                            "corrections": {"claim": "corrected claim"},
                        }
                    }
                }, fh)
            res = self._run_check(tmp, verify.check_corrected_prefix)
            self.assertEqual(res[0][0], "FAIL")
            self.assertIn("c1", res[0][2])


if __name__ == "__main__":
    unittest.main()
