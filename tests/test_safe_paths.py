"""Regression tests for category slug validation and safe output-path containment.

Standard library only (runs via ``python -m unittest discover -s tests`` in CI).
"""

from __future__ import annotations

import importlib.util
import json
import os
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

import gen_readout
import safe_paths
import verify

INVALID_SLUGS = [
    "",
    "   ",
    ".",
    "..",
    "../outside",
    "../../etc/passwd",
    "a/../b",
    "a..b",
    "/tmp/outside",
    "/etc/passwd",
    "..\\outside",
    "a\\b",
    "\\tmp\\outside",
    ".hidden",
    "trailing.",
    "-leading",
    "trailing-",
    "foo\x00bar",
    "valid-slug\n",
    "Uppercase",
    "C:outside",
    "C:\\outside",
    "space in slug",
    None,
    123,
]

VALID_SLUGS = [
    "gpu-placement",
    "rendering-2.5d",
    "a",
    "mcp-2026",
    "x1-y2-z3",
]


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    # Allow sibling imports (e.g. refresh_meta in load_db.py)
    script_dir = str(path.parent)
    added = False
    if script_dir not in sys.path:
        sys.path.insert(0, script_dir)
        added = True
    try:
        spec.loader.exec_module(mod)
    finally:
        if added and script_dir in sys.path:
            sys.path.remove(script_dir)
    return mod


class TestSafePathsHelper(unittest.TestCase):
    def test_valid_slugs_accepted(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "catalog"
            base.mkdir()
            for slug in VALID_SLUGS:
                with self.subTest(slug=slug):
                    self.assertEqual(safe_paths.validate_slug(slug), slug)
                    out = safe_paths.safe_output_path(base, slug, "{slug}.md")
                    self.assertEqual(out, (base / f"{slug}.md").resolve())
                    self.assertTrue(out.is_relative_to(base.resolve()))

    def test_invalid_slugs_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "catalog"
            base.mkdir()
            for slug in INVALID_SLUGS:
                with self.subTest(slug=slug):
                    with self.assertRaises(ValueError):
                        safe_paths.validate_slug(slug)
                    with self.assertRaises(ValueError):
                        safe_paths.safe_output_path(base, slug, "{slug}.md")

    def test_unsafe_template_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "catalog"
            base.mkdir()
            for tmpl in ("../{slug}.md", "/tmp/{slug}.md", "sub/{slug}.md", "{slug}..md"):
                with self.subTest(template=tmpl):
                    with self.assertRaises(ValueError):
                        safe_paths.safe_output_path(base, "gpu-placement", tmpl)

    def test_symlink_escape_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            base = root / "catalog"
            base.mkdir()
            outside = root / "outside.md"
            link = base / "gpu-placement.md"
            try:
                link.symlink_to(outside)
            except OSError:
                self.skipTest("symlinks not supported in this environment")
            with self.assertRaises(ValueError):
                safe_paths.safe_output_path(base, "gpu-placement", "{slug}.md")
            self.assertFalse(outside.exists())


class TestGenReadoutValidation(unittest.TestCase):
    def _make_db(self, db_path: Path, slug: str) -> None:
        con = sqlite3.connect(db_path)
        try:
            con.executescript(
                """
                CREATE TABLE categories (id INTEGER PRIMARY KEY, slug TEXT, name TEXT, description TEXT, sort INTEGER);
                CREATE TABLE waves (id INTEGER PRIMARY KEY, wave_number INTEGER);
                CREATE TABLE purposes (id INTEGER PRIMARY KEY, name TEXT);
                CREATE TABLE engines (
                    id INTEGER PRIMARY KEY, category_id INTEGER, name TEXT,
                    status TEXT, download_priority INTEGER, verified INTEGER
                );
                CREATE TABLE engine_purposes (
                    engine_id INTEGER, purpose_id INTEGER, rank INTEGER, fitness INTEGER, note TEXT
                );
                CREATE TABLE sources (
                    engine_id INTEGER, kind TEXT, title TEXT, url TEXT, claim TEXT,
                    verified INTEGER, finding_supported TEXT
                );
                """
            )
            con.execute("INSERT INTO waves(id, wave_number) VALUES(1, 1)")
            con.execute(
                "INSERT INTO categories(id, slug, name, description, sort) VALUES(1, ?, 'Test', 'Desc', 1)",
                (slug,),
            )
            con.execute(
                "INSERT INTO engines(id, category_id, name, status, download_priority, verified) "
                "VALUES(1, 1, 'Demo', 'recommended', 1, 1)"
            )
            con.commit()
        finally:
            con.close()

    def test_build_one_rejects_malicious_slugs_and_writes_nothing_outside(self) -> None:
        prof = {
            "kb": "test-kb",
            "noun": "engines",
            "table": "engines",
            "fk": "engine_id",
            "columns": [],
            "detail_spec": [],
        }
        for bad in ("../outside", "/tmp/outside", "..\\outside", ""):
            with self.subTest(domain=bad), tempfile.TemporaryDirectory() as tmp:
                kb_dir = Path(tmp) / "kb"
                kb_dir.mkdir()
                db_path = kb_dir / "engines.db"
                self._make_db(db_path, bad)
                old_cwd = os.getcwd()
                try:
                    os.chdir(kb_dir)
                    with self.assertRaises(ValueError):
                        gen_readout.build_one(bad, str(db_path), prof)
                finally:
                    os.chdir(old_cwd)
                self.assertFalse((Path(tmp) / "readout-outside.html").exists())
                self.assertFalse((Path(tmp) / "outside.html").exists())
                self.assertFalse(Path("/tmp/outside").exists())

    def test_build_one_writes_valid_slug_inside_readout(self) -> None:
        prof = {
            "kb": "test-kb",
            "noun": "engines",
            "table": "engines",
            "fk": "engine_id",
            "columns": [],
            "detail_spec": [],
        }
        with tempfile.TemporaryDirectory() as tmp:
            kb_dir = Path(tmp) / "kb"
            kb_dir.mkdir()
            db_path = kb_dir / "engines.db"
            self._make_db(db_path, "gpu-placement")
            tmpl_path = Path(tmp) / "readout_template.html"
            tmpl_path.write_text("<html><body>__DOMAIN_NAME__ __READOUT_DATA__</body></html>", encoding="utf-8")
            old_cwd = os.getcwd()
            orig_tmpl = gen_readout.TEMPLATE
            try:
                gen_readout.TEMPLATE = str(tmpl_path)
                os.chdir(kb_dir)
                gen_readout.build_one("gpu-placement", str(db_path), prof)
            finally:
                gen_readout.TEMPLATE = orig_tmpl
                os.chdir(old_cwd)
            expected = kb_dir / "readout" / "readout-gpu-placement.html"
            self.assertTrue(expected.is_file())


class TestCatalogGeneratorsValidation(unittest.TestCase):
    def test_agent_tooling_write_cat_rejects_traversal(self) -> None:
        mod = _load_module(
            "agent_tooling_gen_catalog",
            ROOT / "agent-tooling-knowledge" / "scripts" / "gen_catalog.py",
        )
        con = sqlite3.connect(":memory:")
        con.row_factory = sqlite3.Row
        try:
            con.executescript(
                """
                CREATE TABLE findings (
                    id INTEGER PRIMARY KEY, category_id INTEGER, kind TEXT, name TEXT,
                    claim TEXT, metric TEXT, applies_to TEXT, confidence TEXT,
                    verified INTEGER, status TEXT, detail TEXT, rig_relevance INTEGER,
                    design_implication TEXT, verify_note TEXT
                );
                CREATE TABLE finding_sources (
                    id INTEGER PRIMARY KEY, finding_id INTEGER, title TEXT, authors TEXT,
                    year TEXT, identifier TEXT, url TEXT, claim TEXT, quant TEXT,
                    finding_supported TEXT
                );
                """
            )
            c = con.cursor()
            with tempfile.TemporaryDirectory() as tmp:
                out_dir = Path(tmp) / "catalog"
                out_dir.mkdir()
                orig_out = mod.OUT
                mod.OUT = str(out_dir)
                try:
                    for bad in ("../outside", "/tmp/outside", "..\\outside", ""):
                        cat = {"id": 1, "slug": bad, "name": "Bad", "description": "Bad"}
                        with self.subTest(slug=bad):
                            with self.assertRaises(ValueError):
                                mod.write_cat(c, cat, 1, "2026-01-01")
                    self.assertFalse((Path(tmp) / "outside.md").exists())

                    good_cat = {"id": 1, "slug": "gpu-placement", "name": "GPU", "description": "Desc"}
                    mod.write_cat(c, good_cat, 1, "2026-01-01")
                    self.assertTrue((out_dir / "gpu-placement.md").is_file())
                finally:
                    mod.OUT = orig_out
        finally:
            con.close()

    def test_rust_write_lane_and_write_code_reject_traversal(self) -> None:
        mod = _load_module(
            "rust_gen_catalog",
            ROOT / "rust-knowledge" / "scripts" / "gen_catalog.py",
        )
        con = sqlite3.connect(":memory:")
        con.row_factory = sqlite3.Row
        try:
            con.executescript(
                """
                CREATE TABLE recipes (
                    id INTEGER PRIMARY KEY, category_id INTEGER, name TEXT, verified INTEGER,
                    currency TEXT, what TEXT, when_to_use TEXT, engine_note TEXT,
                    gotchas TEXT, verify_note TEXT
                );
                CREATE TABLE checks (
                    id INTEGER PRIMARY KEY, recipe_id INTEGER, idx INTEGER, source TEXT,
                    expected_stdout TEXT
                );
                CREATE TABLE sources (
                    id INTEGER PRIMARY KEY, recipe_id INTEGER, title TEXT, url TEXT,
                    year TEXT, claim TEXT, verified INTEGER
                );
                """
            )
            c = con.cursor()
            with tempfile.TemporaryDirectory() as tmp:
                out_dir = Path(tmp) / "catalog"
                out_dir.mkdir()
                orig_out = mod.OUT
                mod.OUT = str(out_dir)
                try:
                    for bad in ("../outside", "/tmp/outside", "..\\outside", ""):
                        cat = {"id": 1, "slug": bad, "name": "Bad", "description": "Bad", "tier": "essentials"}
                        with self.subTest(fn="write_lane", slug=bad):
                            with self.assertRaises(ValueError):
                                mod.write_lane(c, cat, 1, "2026-01-01")
                        with self.subTest(fn="write_code", slug=bad):
                            with self.assertRaises(ValueError):
                                mod.write_code(c, cat, 1, "2026-01-01")
                    self.assertFalse((Path(tmp) / "outside.md").exists())
                    self.assertFalse((Path(tmp) / "outside.code.md").exists())
                finally:
                    mod.OUT = orig_out
        finally:
            con.close()

    def test_xrpl_write_cat_and_write_track_reject_traversal(self) -> None:
        mod = _load_module(
            "xrpl_gen_catalog",
            ROOT / "xrpl-knowledge" / "scripts" / "gen_catalog.py",
        )
        con = sqlite3.connect(":memory:")
        con.row_factory = sqlite3.Row
        try:
            con.executescript(
                """
                CREATE TABLE categories (id INTEGER PRIMARY KEY, slug TEXT, name TEXT, description TEXT);
                CREATE TABLE purposes (id INTEGER PRIMARY KEY, track TEXT);
                CREATE TABLE capabilities (
                    id INTEGER PRIMARY KEY, category_id INTEGER, name TEXT, kind TEXT,
                    network_status TEXT, chain TEXT, xls_standard TEXT, builder_fit INTEGER,
                    status TEXT, verified INTEGER, download_priority INTEGER, wave_id INTEGER
                );
                CREATE TABLE capability_purposes (
                    capability_id INTEGER, purpose_id INTEGER, fitness INTEGER
                );
                """
            )
            c = con.cursor()
            with tempfile.TemporaryDirectory() as tmp:
                out_dir = Path(tmp) / "catalog"
                out_dir.mkdir()
                orig_out = mod.OUT
                mod.OUT = str(out_dir)
                try:
                    for bad in ("../outside", "/tmp/outside", "..\\outside", ""):
                        cat = {"id": 1, "slug": bad, "name": "Bad", "description": "Bad"}
                        with self.subTest(fn="write_cat", slug=bad):
                            with self.assertRaises(ValueError):
                                mod.write_cat(c, cat, 1, "2026-01-01")
                        with self.subTest(fn="write_track", track=bad):
                            with self.assertRaises(ValueError):
                                mod.write_track(c, bad, "Label", 1, "2026-01-01")
                    self.assertFalse((Path(tmp) / "outside.md").exists())
                    self.assertFalse((Path(tmp) / "track-outside.md").exists())
                finally:
                    mod.OUT = orig_out
        finally:
            con.close()


class TestLoaderAndVerifyValidation(unittest.TestCase):
    def test_load_db_rejects_invalid_lane_slug(self) -> None:
        mod = _load_module(
            "agent_tooling_load_db",
            ROOT / "agent-tooling-knowledge" / "scripts" / "load_db.py",
        )
        for bad in ("../outside", "/tmp/outside", "..\\outside", ""):
            with self.subTest(slug=bad), tempfile.TemporaryDirectory() as tmp:
                tmp_path = Path(tmp)
                db_path = tmp_path / "findings.db"
                wave_path = tmp_path / "research-raw.json"
                orig_db = mod.DB
                mod.DB = str(db_path)
                try:
                    payload = {
                        "wave": 1,
                        "date": "2026-01-01",
                        "lanes": [{"slug": bad, "research": {"findings": []}}],
                    }
                    wave_path.write_text(json.dumps(payload), encoding="utf-8")
                    with self.assertRaises(ValueError):
                        mod.main(str(wave_path))
                    con = sqlite3.connect(db_path)
                    try:
                        row = con.execute(
                            "SELECT slug FROM categories WHERE slug=?", (bad,)
                        ).fetchone()
                        self.assertIsNone(row)
                    finally:
                        con.close()
                finally:
                    mod.DB = orig_db

    def test_verify_check_category_slugs_flags_invalid_slug(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            kb_dir = Path(tmp) / "demo-knowledge"
            kb_dir.mkdir()
            db_path = kb_dir / "demo.db"
            con = sqlite3.connect(db_path)
            try:
                con.execute("CREATE TABLE categories (id INTEGER PRIMARY KEY, slug TEXT)")
                con.execute("INSERT INTO categories(id, slug) VALUES(1, 'gpu-placement')")
                con.execute("INSERT INTO categories(id, slug) VALUES(2, '../outside')")
                con.commit()
            finally:
                con.close()

            orig_kb_dirs = verify.kb_dirs
            orig_results = verify.results
            try:
                verify.kb_dirs = lambda: [str(kb_dir)]
                verify.results = []
                verify.check_category_slugs()
                self.assertEqual(len(verify.results), 1)
                level, check, detail = verify.results[0]
                self.assertEqual(level, "FAIL")
                self.assertEqual(check, "valid category slugs")
                self.assertIn("../outside", detail)
            finally:
                verify.kb_dirs = orig_kb_dirs
                verify.results = orig_results


if __name__ == "__main__":
    unittest.main()
