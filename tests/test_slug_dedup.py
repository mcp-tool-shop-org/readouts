"""Regression tests for deterministic slug collision handling and verify.py enforcement.

Standard library only (runs via ``python -m unittest discover -s tests`` in CI).
"""

from __future__ import annotations

import importlib.util
import json
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHARED_DIR = ROOT / "shared"

for _p in (str(ROOT), str(SHARED_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import slugs
import verify


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    scripts_dir = str(path.parent)
    if scripts_dir not in sys.path:
        sys.path.insert(0, scripts_dir)
    spec.loader.exec_module(mod)
    return mod


class TestWaveSlugTracker(unittest.TestCase):
    def setUp(self) -> None:
        self.con = sqlite3.connect(":memory:")
        self.con.execute(
            """CREATE TABLE items (
                id INTEGER PRIMARY KEY,
                slug TEXT UNIQUE NOT NULL,
                verified INTEGER DEFAULT 0,
                status TEXT,
                verify_note TEXT,
                wave_id INTEGER
            )"""
        )
        self.cur = self.con.cursor()

    def tearDown(self) -> None:
        self.con.close()

    def test_same_wave_collision_rejected(self) -> None:
        tracker = slugs.WaveSlugTracker(wave_no=1)
        self.assertIsNone(tracker.resolve(self.cur, "items", "foo-bar"))
        with self.assertRaises(slugs.SlugCollisionError) as ctx:
            tracker.resolve(self.cur, "items", "foo-bar")
        self.assertIn("foo-bar", str(ctx.exception))
        self.assertIn("wave 1", str(ctx.exception))

    def test_cross_wave_merge_returns_existing_row(self) -> None:
        self.cur.execute(
            "INSERT INTO items(slug, verified, status, verify_note, wave_id) VALUES(?,?,?,?,?)",
            ("foo-bar", 1, "recommended", "confirmed by cloud seat", 1),
        )
        tracker = slugs.WaveSlugTracker(wave_no=2)
        existing = tracker.resolve(self.cur, "items", "foo-bar")
        self.assertIsNotNone(existing)
        self.assertEqual(existing["verified"], 1)
        self.assertEqual(existing["status"], "recommended")
        self.assertEqual(existing["verify_note"], "confirmed by cloud seat")

    def test_merge_verification_preserves_verified_without_newer_external_verdict(self) -> None:
        existing = {"id": 1, "verified": 1, "status": "recommended", "verify_note": "ledger confirmed"}
        v, st, note = slugs.merge_verification(
            existing,
            new_verified=0,
            new_status="directional",
            new_note="no external verdict — not checked",
            has_external_verdict=False,
        )
        self.assertEqual(v, 1)
        self.assertEqual(st, "recommended")
        self.assertEqual(note, "ledger confirmed")

    def test_merge_verification_allows_newer_external_verdict_to_supersede(self) -> None:
        existing = {"id": 1, "verified": 1, "status": "recommended", "verify_note": "older confirmed"}
        v, st, note = slugs.merge_verification(
            existing,
            new_verified=0,
            new_status="avoid",
            new_note="refuted by newer sweep",
            has_external_verdict=True,
        )
        self.assertEqual(v, 0)
        self.assertEqual(st, "avoid")
        self.assertEqual(note, "refuted by newer sweep")

    def test_merge_verification_upgrades_unverified_to_verified(self) -> None:
        existing = {"id": 1, "verified": 0, "status": "situational", "verify_note": "pending"}
        v, st, note = slugs.merge_verification(
            existing,
            new_verified=1,
            new_status="recommended",
            new_note="confirmed live",
            has_external_verdict=True,
        )
        self.assertEqual(v, 1)
        self.assertEqual(st, "recommended")
        self.assertEqual(note, "confirmed live")


class TestLoaderIntegration(unittest.TestCase):
    def test_xrpl_loader_rejects_same_wave_and_merges_cross_wave(self) -> None:
        xrpl_loader = _load_module("xrpl_load_db_test", ROOT / "xrpl-knowledge" / "scripts" / "load_db.py")
        orig_db = xrpl_loader.DB
        try:
            with tempfile.TemporaryDirectory() as tmp:
                tmp_path = Path(tmp)
                db_path = tmp_path / "xrpl.db"
                xrpl_loader.DB = str(db_path)

                # Wave 1 with a same-wave collision must fail loudly
                bad_wave = tmp_path / "wave1_dup.json"
                bad_wave.write_text(
                    json.dumps({
                        "wave": 1,
                        "date": "2026-06-01",
                        "lanes": [{
                            "slug": "tokens",
                            "research": {
                                "capabilities": [
                                    {"slug": "dup-cap", "name": "Dup Cap A", "summary": "first"},
                                    {"slug": "dup-cap", "name": "Dup Cap B", "summary": "second"},
                                ]
                            },
                        }],
                    }),
                    encoding="utf-8",
                )
                with self.assertRaises(slugs.SlugCollisionError):
                    xrpl_loader.main(str(bad_wave))

                # Clean wave 1 with verified=1
                w1 = tmp_path / "wave1.json"
                w1.write_text(
                    json.dumps({
                        "wave": 1,
                        "date": "2026-06-01",
                        "lanes": [{
                            "slug": "tokens",
                            "research": {
                                "capabilities": [{
                                    "slug": "cred-cap",
                                    "name": "Credentials",
                                    "status": "recommended",
                                    "maturity_tier": "stable",
                                    "summary": "wave 1 summary",
                                    "sources": [{"url": "https://example.com/1", "title": "s1"}],
                                }]
                            },
                            "cloud_verify": {
                                "model": "test-model",
                                "verdicts": [{"capability": "Credentials", "overall": "confirmed", "note": "live"}],
                            },
                        }],
                    }),
                    encoding="utf-8",
                )
                xrpl_loader.main(str(w1))

                # Wave 2 updates the same slug WITHOUT a cloud verdict -> must merge onto canonical slug
                # (no -2 fork) AND preserve verified=1 from wave 1.
                w2 = tmp_path / "wave2.json"
                w2.write_text(
                    json.dumps({
                        "wave": 2,
                        "date": "2026-06-15",
                        "lanes": [{
                            "slug": "tokens",
                            "research": {
                                "capabilities": [{
                                    "slug": "cred-cap",
                                    "name": "Credentials (updated)",
                                    "status": "situational",
                                    "maturity_tier": "stable",
                                    "summary": "wave 2 summary",
                                    "sources": [{"url": "https://example.com/2", "title": "s2"}],
                                }]
                            },
                        }],
                    }),
                    encoding="utf-8",
                )
                xrpl_loader.main(str(w2))

                con = sqlite3.connect(str(db_path))
                rows = list(con.execute("SELECT slug, name, verified, summary FROM capabilities"))
                src_count = con.execute("SELECT COUNT(*) FROM sources").fetchone()[0]
                con.close()

                self.assertEqual(len(rows), 1, "cross-wave update must not fork a -2 row")
                self.assertEqual(rows[0][0], "cred-cap")
                self.assertEqual(rows[0][1], "Credentials (updated)")
                self.assertEqual(rows[0][2], 1, "existing verified=1 must be preserved without newer verdict")
                self.assertEqual(rows[0][3], "wave 2 summary")
                self.assertEqual(src_count, 2, "sources from both waves should be retained")
        finally:
            xrpl_loader.DB = orig_db


class TestVerifyDuplicateSlugs(unittest.TestCase):
    def _make_db(self, rows: list[tuple[str, int]]) -> sqlite3.Connection:
        con = sqlite3.connect(":memory:")
        con.execute("CREATE TABLE entries (id INTEGER PRIMARY KEY, slug TEXT UNIQUE NOT NULL, verified INTEGER)")
        con.executemany("INSERT INTO entries(slug, verified) VALUES(?, ?)", rows)
        return con

    def test_detects_numeric_fork_and_study_suffix_and_verified_mismatch(self) -> None:
        con = self._make_db([
            ("credentials-xls70", 0),
            ("credentials-xls70-2", 1),
            ("godot-spriteframes", 1),
            ("godot-spriteframes-059", 0),
            ("cgroup-v2-memory-max-analog", 0),
            ("cgroup-v2-memory-max-analog-039", 0),
            ("cgroup-v2-memory-max-analog-060", 0),
        ])
        try:
            res = verify.find_duplicate_slugs(con, "entries")
        finally:
            con.close()

        self.assertEqual(
            res["forked"],
            [
                "cgroup-v2-memory-max-analog-039",
                "cgroup-v2-memory-max-analog-060",
                "credentials-xls70-2",
                "godot-spriteframes-059",
            ],
        )
        self.assertEqual(len(res["verified_mismatch"]), 2)
        self.assertTrue(any("credentials-xls70" in m for m in res["verified_mismatch"]))
        self.assertTrue(any("godot-spriteframes" in m for m in res["verified_mismatch"]))

    def test_detects_divergent_ledger_verdicts(self) -> None:
        con = self._make_db([("9-nhss-a-speech-and-singing-parallel-database", 1)])
        ledger = {
            "9-nhss-a-speech-and-singing-parallel-database": {"verdict": "confirmed", "verified": 1},
            "9-nhss-a-speech-and-singing-parallel-database-2": {"verdict": "corrected", "verified": 1},
        }
        try:
            res = verify.find_duplicate_slugs(con, "entries", ledger=ledger)
        finally:
            con.close()

        self.assertEqual(res["forked"], [])
        self.assertEqual(len(res["ledger_divergent"]), 1)
        self.assertIn("confirmed/1", res["ledger_divergent"][0])
        self.assertIn("corrected/1", res["ledger_divergent"][0])

    def test_excludes_valid_version_and_orphan_suffixed_slugs(self) -> None:
        con = self._make_db([
            ("qwen-image", 1),
            ("qwen-image-2512", 1),       # 4-digit date suffix must NOT match
            ("hunyuan3d-2", 1),
            ("hunyuan3d-2-1", 1),         # -1 minor version must NOT match
            ("wan-2-2", 1),               # base 'wan-2' absent -> must NOT match
            ("bytefit-readme-refuse-060", 0),  # base absent -> must NOT match
            ("eevee-next-engine-id", 1),
            ("eevee-next-engine-id-versions", 1),  # non-numeric descriptive suffix -> must NOT match
        ])
        try:
            res = verify.find_duplicate_slugs(con, "entries")
        finally:
            con.close()

        self.assertEqual(res["forked"], [])
        self.assertEqual(res["verified_mismatch"], [])
        self.assertEqual(res["ledger_divergent"], [])

    def test_check_duplicate_slugs_emits_fail_with_state_slug_forked(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            kb = Path(tmp) / "sample-knowledge"
            kb.mkdir()
            db_path = kb / "recipes.db"
            con = sqlite3.connect(str(db_path))
            con.execute("CREATE TABLE recipes (id INTEGER PRIMARY KEY, slug TEXT UNIQUE NOT NULL, verified INTEGER)")
            con.executemany(
                "INSERT INTO recipes(slug, verified) VALUES(?, ?)",
                [("item-a", 1), ("item-a-2", 0)],
            )
            con.commit()
            con.close()

            orig_kb_dirs = verify.kb_dirs
            orig_results = list(verify.results)
            try:
                verify.kb_dirs = lambda: [str(kb)]
                verify.results.clear()
                verify.check_duplicate_slugs()
                self.assertEqual(len(verify.results), 1)
                level, check_name, detail = verify.results[0]
                self.assertEqual(level, "FAIL")
                self.assertEqual(check_name, "no collision-forked slugs")
                self.assertEqual(verify.CODES[check_name][0], "STATE_SLUG_FORKED")
                self.assertIn("1 forked", detail)
                self.assertIn("1 verified-mismatch", detail)
            finally:
                verify.kb_dirs = orig_kb_dirs
                verify.results[:] = orig_results


if __name__ == "__main__":
    unittest.main()
