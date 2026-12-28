"""Unit tests for shared readout and root generators + profile detection.

Covers:
  - shared/readout_profiles.py
  - shared/gen_index.py
  - shared/gen_readout.py
  - shared/gen_reports.py
  - shared/gen_root_index.py
  - shared/gen_root_loadout.py

Standard library only. Writes exclusively inside temporary directories.
"""

from __future__ import annotations

import contextlib
import io
import json
import re
import sqlite3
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

import fixtures  # noqa: E402
import gen_index  # noqa: E402
import gen_readout  # noqa: E402
import gen_reports  # noqa: E402
import gen_root_index  # noqa: E402
import gen_root_loadout  # noqa: E402
import readout_profiles  # noqa: E402


class TestReadoutProfiles(unittest.TestCase):
    def test_detect_all_known_profiles(self) -> None:
        for db_name, expected in readout_profiles.PROFILES.items():
            with self.subTest(db_name=db_name), tempfile.TemporaryDirectory() as tmp:
                (Path(tmp) / db_name).write_bytes(b"placeholder")
                got_db, got_prof = readout_profiles.detect(tmp)
                self.assertEqual(got_db, db_name)
                self.assertEqual(got_prof["kb"], expected["kb"])

    def test_detect_raises_system_exit_when_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(SystemExit) as ctx:
                readout_profiles.detect(tmp)
            self.assertIn("no known KB DB", str(ctx.exception))


class TestPerKBGenerators(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.kb = fixtures.create_profiled_kb(
            self.root,
            kb_name="tensor-engine-knowledge",
            db_name="engines.db",
            include_unverified=True,
            include_config_recipes=True,
            with_html_specials=True,
        )

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_gen_index_outputs_html_md_json_and_escapes_html(self) -> None:
        buf = io.StringIO()
        with fixtures.chdir(self.kb), contextlib.redirect_stdout(buf):
            gen_index.main()

        idx_json = json.loads((self.kb / "readout" / "index.json").read_text(encoding="utf-8"))
        self.assertEqual(idx_json["kb"], "tensor-engine-knowledge")
        self.assertEqual(idx_json["totals"]["engines"], 3)
        self.assertEqual(idx_json["totals"]["verified"], 2)
        self.assertEqual(idx_json["totals"]["sources"], 4)
        # Empty domain (empty-domain) must be omitted
        self.assertEqual(idx_json["totals"]["domains"], 2)
        self.assertEqual([d["slug"] for d in idx_json["domains"]], ["inference", "training"])
        self.assertEqual(len(idx_json["install_first"]), 1)

        idx_md = (self.kb / "readout" / "index.md").read_text(encoding="utf-8")
        self.assertIn("# readouts — tensor-engine-knowledge", idx_md)
        self.assertIn("readout-inference.html", idx_md)
        self.assertIn("Install-first shortlist", idx_md)

        idx_html = (self.kb / "readout" / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("<script>alert(1)</script>", idx_html)
        self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", idx_html)
        self.assertIn("&lt;Engine&gt; &amp; Co", idx_html)
        # JSON island must escape "</" as "<\/"
        m = re.search(r'<script id="readouts-index" type="application/json">(.*?)</script>', idx_html, re.S)
        self.assertIsNotNone(m)
        self.assertNotIn("</script>", m.group(1))
        island = json.loads(m.group(1).replace("<\\/", "</"))
        self.assertEqual(island["kb"], "tensor-engine-knowledge")

        # comm_label helper
        self.assertEqual(gen_index.comm_label("yes"), "commercial")
        self.assertEqual(gen_index.comm_label("conditional"), "conditional")
        self.assertEqual(gen_index.comm_label("no"), "non-commercial")
        self.assertEqual(gen_index.comm_label("other"), "—")

    def test_gen_readout_all_domains_build_one_and_unknown_domain(self) -> None:
        template = self.root / "readout_template.html"
        template.write_text(
            "<!doctype html><html><head><title>__KB_NAME__ — __DOMAIN_NAME__</title></head>"
            "<body><p>__DOMAIN_DESC__</p><img src='__LOGO_URI__'>"
            "<span>__KB_WAVES__ __GENERATED__</span>"
            "<script id='readout-data' type='application/json'>__READOUT_DATA__</script>"
            "</body></html>",
            encoding="utf-8",
        )
        with fixtures.chdir(self.kb), mock.patch.object(gen_readout, "TEMPLATE", str(template)):
            db_path, prof = readout_profiles.detect()
            doms = gen_readout.all_domains(db_path, prof)
            self.assertEqual(doms, ["inference", "training"])

            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                for d in doms:
                    gen_readout.build_one(d, db_path, prof)

        inf_html = (self.kb / "readout" / "readout-inference.html").read_text(encoding="utf-8")
        self.assertIn("tensor-engine-knowledge", inf_html)
        # Extract JSON island payload and check ranking, best_for, sources, and </ escaping
        self.assertNotIn("Primary verified entry.</script>", inf_html)
        self.assertIn("Primary verified entry.<\\/script>", inf_html)
        self.assertIn('"rank": 1', inf_html)
        self.assertIn('"purpose": "Local Chat"', inf_html)
        self.assertIn('"url": "https://example.invalid/alpha"', inf_html)

        self.assertTrue((self.kb / "readout" / "readout-training.html").is_file())

        with fixtures.chdir(self.kb):
            with self.assertRaises(SystemExit) as ctx:
                gen_readout.build_one("nonexistent-domain", db_path, prof)
            self.assertIn("unknown domain 'nonexistent-domain'", str(ctx.exception))

    def test_gen_reports_outputs_and_source_bucket_guard(self) -> None:
        self.assertEqual(gen_reports.parse_vn(None), (None, None))
        self.assertEqual(
            gen_reports.parse_vn("verdict=confirmed-with-fixes | fixes: Fixed URL"),
            ("confirmed-with-fixes", "Fixed URL"),
        )

        buf = io.StringIO()
        with fixtures.chdir(self.kb), contextlib.redirect_stdout(buf):
            gen_reports.main()

        waves_html = (self.kb / "readout" / "waves.html").read_text(encoding="utf-8")
        waves_md = (self.kb / "readout" / "waves.md").read_text(encoding="utf-8")
        self.assertIn("Foundation Wave", waves_html)
        self.assertIn("+1 recipes", waves_html)
        self.assertIn("hands-on", waves_html)
        self.assertIn("## Wave 1 — Foundation Wave", waves_md)

        ver_html = (self.kb / "readout" / "verification.html").read_text(encoding="utf-8")
        ver_md = (self.kb / "readout" / "verification.md").read_text(encoding="utf-8")
        self.assertIn("2/3", ver_html)
        self.assertIn("1 resolve · 1 unchecked", ver_html)
        self.assertIn("Corrected license note", ver_html)
        self.assertIn("Gamma Trainer", ver_html)
        # HTTP unresolved source rendered as link; internal path rendered as <code>, not <a href>
        self.assertIn('href="https://example.invalid/dead-link"', ver_html)
        self.assertIn("<code>waves/wave-01/research-raw.json</code>", ver_html)
        self.assertNotIn('href="waves/wave-01/research-raw.json"', ver_html)
        self.assertIn("2/3 engines verified", ver_md)

        # Source bucket sum guard: inject an unaccounted verified value (e.g. 2)
        con = sqlite3.connect(self.kb / "engines.db")
        con.execute("INSERT INTO sources(engine_id, url, verified, wave_id) VALUES (10, 'https://example.invalid/bad', 2, 1)")
        con.commit()
        con.close()

        with fixtures.chdir(self.kb):
            with self.assertRaises(SystemExit) as ctx:
                gen_reports.main()
            self.assertIn("source buckets do not sum", str(ctx.exception))


class TestRootGenerators(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.kb_profiled = fixtures.create_profiled_kb(
            self.root,
            kb_name="tensor-engine-knowledge",
            db_name="engines.db",
            with_readout_index=True,
        )
        self.kb_profileless = fixtures.create_profileless_kb(
            self.root,
            kb_name="vocology-knowledge",
            db_name="findings.db",
            with_sidecar=True,
        )
        # Add a 0-byte sibling DB that sorts alphabetically BEFORE engines.db
        (self.kb_profiled / "aaa_empty.db").write_bytes(b"")
        # Add a non-KB folder that should be ignored
        (self.root / "docs").mkdir()
        (self.root / "README.md").write_text("# readouts\n\nMonorepo README.\n", encoding="utf-8")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_gen_root_index_handles_profiled_profileless_shadow_and_fallback(self) -> None:
        # pick_db skips 0-byte sibling
        picked = gen_root_index.pick_db(str(self.kb_profiled))
        self.assertTrue(picked.endswith("engines.db"))

        # clip truncates cleanly at word boundary
        self.assertEqual(gen_root_index.clip("short text", 20), "short text")
        self.assertEqual(gen_root_index.clip("alpha beta gamma delta", 12), "alpha beta…")

        buf = io.StringIO()
        with mock.patch.object(gen_root_index, "ROOT", str(self.root)), contextlib.redirect_stdout(buf):
            gen_root_index.main()

        idx = json.loads((self.root / "index.json").read_text(encoding="utf-8"))
        self.assertEqual(idx["totals"]["knowledge_bases"], 2)
        self.assertEqual(idx["totals"]["entries"], 5)
        self.assertEqual(idx["totals"]["verified"], 5)
        self.assertEqual(idx["totals"]["sources"], 6)  # 4 from sources + 2 from finding_sources
        self.assertEqual(idx["totals"]["domains"], 3)
        self.assertEqual(idx["totals"]["waves"], 3)

        by_kb = {k["kb"]: k for k in idx["knowledge_bases"]}
        # Profiled KB has readout/index.html
        self.assertEqual(by_kb["tensor-engine-knowledge"]["index_html"], "tensor-engine-knowledge/readout/index.html")
        # Profile-less KB lacks readout/index.html -> falls back to folder + catalog/README.md + loadout
        self.assertEqual(by_kb["vocology-knowledge"]["index_html"], "vocology-knowledge/")
        self.assertEqual(by_kb["vocology-knowledge"]["index_md"], "vocology-knowledge/catalog/README.md")
        self.assertEqual(by_kb["vocology-knowledge"]["index_json"], "vocology-knowledge/.claude/loadout/index.json")
        self.assertEqual(by_kb["vocology-knowledge"]["sources"], 2)

        root_md = (self.root / "index.md").read_text(encoding="utf-8")
        self.assertIn("2 knowledge bases · 5 entries · 5 verified", root_md)
        root_html = (self.root / "index.html").read_text(encoding="utf-8")
        self.assertIn('<script id="readouts-root" type="application/json">', root_html)

    def test_gen_root_loadout_builds_index_and_ignores_shadow_db(self) -> None:
        self.assertEqual(gen_root_loadout.est(str(self.root / "missing.md")), (0, 0))
        out_dir = self.root / ".claude" / "loadout"

        buf = io.StringIO()
        with (
            mock.patch.object(gen_root_loadout, "ROOT", str(self.root)),
            mock.patch.object(gen_root_loadout, "OUT", str(out_dir)),
            contextlib.redirect_stdout(buf),
        ):
            gen_root_loadout.main()

        loadout = json.loads((out_dir / "index.json").read_text(encoding="utf-8"))
        self.assertEqual(loadout["version"], "1.0.0")
        entries = {e["id"]: e for e in loadout["entries"]}
        self.assertEqual(set(entries), {"readouts-index", "tensor-engine-knowledge", "vocology-knowledge"})
        self.assertEqual(entries["readouts-index"]["priority"], "core")
        self.assertIn("3-entry knowledge base", entries["tensor-engine-knowledge"]["summary"])
        self.assertIn("2-entry knowledge base", entries["vocology-knowledge"]["summary"])
        self.assertIn("inference", entries["tensor-engine-knowledge"]["keywords"])
        self.assertIn("acoustics", entries["vocology-knowledge"]["keywords"])
        self.assertEqual(
            loadout["budget"]["avg_task_load_est"],
            loadout["budget"]["always_loaded_est"] + loadout["budget"]["on_demand_total_est"],
        )


if __name__ == "__main__":
    unittest.main()
