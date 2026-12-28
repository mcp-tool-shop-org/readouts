"""Regression tests for XSS hardening in shared HTML readout generators.

Standard library only (runs via ``python -m unittest discover -s tests``).
Verifies quote-safe HTML escaping, single-pass template substitution, strict URL
validation, CSS class allowlisting, and pre-escape description truncation across
gen_readout.py, gen_reports.py, gen_index.py, and gen_root_index.py.
"""

from __future__ import annotations

import json
import os
import re
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
SHARED_DIR = ROOT / "shared"

if str(SHARED_DIR) not in sys.path:
    sys.path.insert(0, str(SHARED_DIR))

import gen_index
import gen_readout
import gen_reports
import gen_root_index
import html_safe


MINIMAL_READOUT_TEMPLATE = """<!doctype html>
<html lang="en"><head><title>readouts — __DOMAIN_NAME__</title></head>
<body>
<img src="__LOGO_URI__" alt="readouts">
<h1>__DOMAIN_NAME__</h1>
<p class="desc">__DOMAIN_DESC__</p>
<div class="meta">__KB_NAME__ · __KB_WAVES__ · __GENERATED__</div>
<script id="readout-data" type="application/json">__READOUT_DATA__</script>
</body></html>"""


def _create_test_models_db(
    db_path: Path,
    *,
    cat_slug: str = "image",
    cat_name: str = "Image Models",
    cat_desc: str = "Safe description",
    model_name: str = "Model A",
    commercial_use: str = "yes",
    source_url: str = "https://example.com/ref",
    source_verified: int = 0,
    source_title: str = "Ref Title",
) -> None:
    con = sqlite3.connect(db_path)
    try:
        con.executescript(
            """
            CREATE TABLE categories (
                id INTEGER PRIMARY KEY,
                slug TEXT,
                name TEXT,
                description TEXT,
                sort INTEGER
            );
            CREATE TABLE waves (
                id INTEGER PRIMARY KEY,
                wave_number INTEGER,
                title TEXT,
                dispatched_date TEXT,
                domain_scope TEXT,
                agent_count INTEGER,
                status TEXT,
                verifier_note TEXT,
                notes TEXT
            );
            CREATE TABLE models (
                id INTEGER PRIMARY KEY,
                category_id INTEGER,
                wave_id INTEGER,
                name TEXT,
                slug TEXT,
                status TEXT,
                download_priority INTEGER,
                verified INTEGER,
                verify_note TEXT,
                commercial_use TEXT
            );
            CREATE TABLE purposes (
                id INTEGER PRIMARY KEY,
                name TEXT
            );
            CREATE TABLE model_purposes (
                model_id INTEGER,
                purpose_id INTEGER,
                rank INTEGER,
                fitness REAL,
                note TEXT
            );
            CREATE TABLE sources (
                id INTEGER PRIMARY KEY,
                model_id INTEGER,
                wave_id INTEGER,
                kind TEXT,
                subject TEXT,
                title TEXT,
                url TEXT,
                claim TEXT,
                verified INTEGER,
                finding_supported INTEGER
            );
            """
        )
        con.execute(
            "INSERT INTO categories (id, slug, name, description, sort) VALUES (1, ?, ?, ?, 1)",
            (cat_slug, cat_name, cat_desc),
        )
        con.execute(
            "INSERT INTO waves (id, wave_number, title, dispatched_date, domain_scope, agent_count, status, verifier_note, notes) "
            "VALUES (1, 1, 'Wave \"1\" <img src=x>', '2026-01-01', 'scope\"<tag>', 2, 'done\"', 'note <script>', 'body <b>')"
        )
        con.execute(
            "INSERT INTO models (id, category_id, wave_id, name, slug, status, download_priority, verified, verify_note, commercial_use) "
            "VALUES (1, 1, 1, ?, 'model-a', 'recommended', 1, 1, 'verdict=confirmed', ?)",
            (model_name, commercial_use),
        )
        con.execute(
            "INSERT INTO sources (id, model_id, wave_id, kind, subject, title, url, claim, verified, finding_supported) "
            "VALUES (1, 1, 1, 'doc', 'subj', ?, ?, 'claim', ?, 1)",
            (source_title, source_url, source_verified),
        )
        con.commit()
    finally:
        con.close()


class TestHtmlSafeHelpers(unittest.TestCase):
    def test_esc_escapes_all_html_and_quote_chars(self) -> None:
        self.assertEqual(html_safe.esc(None), "")
        self.assertEqual(
            html_safe.esc("""<script>alert("x" & 'y')</script>"""),
            "&lt;script&gt;alert(&quot;x&quot; &amp; &#x27;y&#x27;)&lt;/script&gt;",
        )

    def test_all_generators_share_quote_safe_esc(self) -> None:
        payload = 'a"b\'c<d>e&f'
        expected = "a&quot;b&#x27;c&lt;d&gt;e&amp;f"
        for mod in (gen_readout, gen_reports, gen_index, gen_root_index):
            with self.subTest(module=mod.__name__):
                self.assertEqual(mod.esc(payload), expected)
                self.assertEqual(mod.esc(None), "")

    def test_render_template_is_single_pass_and_preserves_backslashes(self) -> None:
        tpl = "<title>__A__</title><script>__B__</script>"
        out = html_safe.render_template(tpl, {"__A__": "__B__", "__B__": r'{"s":"<\/script>\1"}'})
        self.assertEqual(out, r'<title>__B__</title><script>{"s":"<\/script>\1"}</script>')

    def test_safe_http_url_validation(self) -> None:
        valid = [
            "https://example.com/path?a=1&b=2#frag",
            "http://example.org:8080/test",
            "HTTPS://Sub.Example.Com/OK",
        ]
        for url in valid:
            with self.subTest(valid=url):
                self.assertEqual(html_safe.safe_http_url(url), url)

        invalid = [
            None,
            "",
            "javascript:alert(1)",
            "data:text/html,<script>alert(1)</script>",
            "file:///etc/passwd",
            "https://",
            "http://:80/nohost",
            "http://user@/nohost",
            'https://example.com/" onclick="alert(1)',
            "https://example.com/' onclick='alert(1)",
            "https://example.com/a b",
            "https://example.com/\nfoo",
            "https://example.com/\x00foo",
            "https://example.com/\x7ffoo",
            "relative/path/to/record.md",
        ]
        for url in invalid:
            with self.subTest(invalid=url):
                self.assertIsNone(html_safe.safe_http_url(url))

    def test_safe_comm_class_allowlist(self) -> None:
        for ok in ("yes", "conditional", "no"):
            self.assertEqual(html_safe.safe_comm_class(ok), ok)
        for bad in (None, "", 'yes" onclick="alert(1)', "YES", "unknown"):
            self.assertEqual(html_safe.safe_comm_class(bad), "")


class TestGenReadoutXSS(unittest.TestCase):
    def test_build_one_escapes_html_and_blocks_token_reexpansion(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            db_path = tmp_path / "models.db"
            tpl_path = tmp_path / "readout_template.html"
            tpl_path.write_text(MINIMAL_READOUT_TEMPLATE, encoding="utf-8")

            cat_name = 'Images __READOUT_DATA__ "quoted" <b>bold</b>'
            cat_desc = '<img src=x onerror=alert(1)> & "desc" </script>'
            _create_test_models_db(db_path, cat_slug="image", cat_name=cat_name, cat_desc=cat_desc)

            prof = {
                "kb": 'kb-"test"<x>',
                "table": "models",
                "fk": "model_id",
                "noun": "models",
                "columns": [],
                "detail_spec": [],
            }

            prev_cwd = os.getcwd()
            try:
                os.chdir(tmp_path)
                with (
                    mock.patch.object(gen_readout, "TEMPLATE", str(tpl_path)),
                    mock.patch.object(gen_readout, "logo_data_uri", return_value="data:image/png;base64,AA=="),
                ):
                    gen_readout.build_one("image", str(db_path), prof)
            finally:
                os.chdir(prev_cwd)

            html_out = (tmp_path / "readout" / "readout-image.html").read_text(encoding="utf-8")
            markup = re.sub(
                r'<script id="readout-data" type="application/json">.*?</script>',
                "",
                html_out,
                flags=re.S,
            )
            self.assertNotIn("<img src=x onerror=alert(1)>", markup)
            self.assertNotIn("<b>bold</b>", markup)
            self.assertIn(
                "<h1>Images __READOUT_DATA__ &quot;quoted&quot; &lt;b&gt;bold&lt;/b&gt;</h1>",
                markup,
            )
            self.assertIn(
                '<p class="desc">&lt;img src=x onerror=alert(1)&gt; &amp; &quot;desc&quot; &lt;/script&gt;</p>',
                markup,
            )
            self.assertIn("kb-&quot;test&quot;&lt;x&gt;", markup)

            # JSON script island remains valid JSON and escapes </
            match = re.search(
                r'<script id="readout-data" type="application/json">(.*?)</script>',
                html_out,
                re.S,
            )
            self.assertIsNotNone(match)
            assert match is not None
            self.assertNotIn("</script>", match.group(1))
            parsed = json.loads(match.group(1))
            self.assertEqual(parsed["domain"]["name"], cat_name)
            self.assertEqual(parsed["domain"]["description"], cat_desc)


class TestGenReportsXSS(unittest.TestCase):
    def test_src_ref_rejects_unsafe_urls_and_escapes_valid_urls(self) -> None:
        bad_quote = gen_reports._src_ref(
            {"title": 'Bad "Title" <x>', "subject": "s", "url": 'https://example.com/" onmouseover="alert(1)'}
        )
        self.assertNotIn("<a ", bad_quote)
        self.assertIn("<code>", bad_quote)
        self.assertIn("&quot;", bad_quote)
        self.assertNotIn('onmouseover="alert(1)"', bad_quote)

        bad_ws = gen_reports._src_ref({"title": "WS", "subject": "s", "url": "https://example.com/a b"})
        self.assertNotIn("<a ", bad_ws)
        self.assertIn("<code>https://example.com/a b</code>", bad_ws)

        bad_scheme = gen_reports._src_ref({"title": "JS", "subject": "s", "url": "javascript:alert(1)"})
        self.assertNotIn("<a ", bad_scheme)
        self.assertIn("<code>javascript:alert(1)</code>", bad_scheme)

        good = gen_reports._src_ref({"title": "Good & Clean", "subject": "s", "url": "https://example.com/p?a=1&b=2"})
        self.assertIn('<a href="https://example.com/p?a=1&amp;b=2" target="_blank" rel="noopener">link</a>', good)
        self.assertIn("Good &amp; Clean", good)

    def test_main_renders_escaped_reports(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            db_path = tmp_path / "models.db"
            _create_test_models_db(
                db_path,
                source_url='https://example.com/" onclick="alert(1)',
                source_verified=0,
                source_title='<script>boom()</script>',
            )
            prev_cwd = os.getcwd()
            try:
                os.chdir(tmp_path)
                with mock.patch.object(gen_reports, "logo_data_uri", return_value=""):
                    gen_reports.main()
            finally:
                os.chdir(prev_cwd)

            ver_html = (tmp_path / "readout" / "verification.html").read_text(encoding="utf-8")
            self.assertNotIn("<script>boom()</script>", ver_html)
            self.assertNotIn('onclick="alert(1)"', ver_html)
            self.assertIn("<code>https://example.com/&quot; onclick=&quot;alert(1)</code>", ver_html)


class TestGenIndexXSS(unittest.TestCase):
    def test_main_escapes_attributes_allowlists_class_truncates_before_escape_and_single_pass(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            db_path = tmp_path / "models.db"
            # Place '&' right at index 89 so slicing after esc() would split '&amp;'
            desc_90 = ("x" * 89) + "&<tag>" + "tail"
            _create_test_models_db(
                db_path,
                cat_slug='bad" onclick="alert(1)',
                cat_name="Domain __DATA__ <svg>",
                cat_desc=desc_90,
                model_name='Model __ROWS__ "quoted"',
                commercial_use='yes" onclick="alert(1)',
            )
            prev_cwd = os.getcwd()
            try:
                os.chdir(tmp_path)
                with mock.patch.object(gen_index, "logo_data_uri", return_value=""):
                    gen_index.main()
            finally:
                os.chdir(prev_cwd)

            idx_html = (tmp_path / "readout" / "index.html").read_text(encoding="utf-8")
            # Attribute breakout blocked in href
            self.assertNotIn('href="readout-bad" onclick="alert(1).html"', idx_html)
            self.assertIn('href="readout-bad&quot; onclick=&quot;alert(1).html"', idx_html)
            # commercial_use restricted to allowlist -> empty suffix "c-"
            self.assertNotIn('c-yes" onclick', idx_html)
            self.assertIn('class="chip c-"', idx_html)
            # Truncated before esc(), so the 90th char '&' is intact as '&amp;' (not broken '&a')
            self.assertIn(f'<div class="d">{"x" * 89}&amp;</div>', idx_html)
            # Single-pass substitution: __DATA__ and __ROWS__ stay literal in markup
            self.assertIn("Domain __DATA__ &lt;svg&gt;", idx_html)
            self.assertIn("Model __ROWS__ &quot;quoted&quot;", idx_html)
            # JSON script island remains valid
            match = re.search(
                r'<script id="readouts-index" type="application/json">(.*?)</script>',
                idx_html,
                re.S,
            )
            self.assertIsNotNone(match)
            assert match is not None
            parsed = json.loads(match.group(1))
            self.assertEqual(parsed["domains"][0]["name"], "Domain __DATA__ <svg>")


class TestGenRootIndexXSS(unittest.TestCase):
    def test_main_escapes_title_href_and_uses_single_pass_substitution(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            kb_dir = tmp_path / 'evil" onclick="alert(1)-knowledge'
            (kb_dir / ".claude" / "loadout").mkdir(parents=True)
            (kb_dir / ".claude" / "loadout" / "index.json").write_text("{}", encoding="utf-8")
            (kb_dir / "readout").mkdir(parents=True)
            (kb_dir / "readout" / "index.html").write_text("<html></html>", encoding="utf-8")
            (kb_dir / "readout" / "index.json").write_text(
                json.dumps(
                    {
                        "noun": "items",
                        "what": 'Desc __DATA__ <img src=x onerror=alert(1)>',
                        "decisive_axis": 'axis "quoted" onclick="alert(1)" __ROWS__',
                    }
                ),
                encoding="utf-8",
            )
            # Minimal non-empty sqlite DB with a primary table
            db_path = kb_dir / "custom.db"
            con = sqlite3.connect(db_path)
            try:
                con.executescript(
                    """
                    CREATE TABLE findings (id INTEGER PRIMARY KEY, category_id INTEGER, verified INTEGER);
                    INSERT INTO findings VALUES (1, 1, 1);
                    CREATE TABLE waves (id INTEGER PRIMARY KEY);
                    INSERT INTO waves VALUES (1);
                    CREATE TABLE sources (id INTEGER PRIMARY KEY);
                    INSERT INTO sources VALUES (1);
                    """
                )
                con.commit()
            finally:
                con.close()

            with (
                mock.patch.object(gen_root_index, "ROOT", str(tmp_path)),
                mock.patch.object(gen_root_index, "logo_data_uri", return_value=""),
            ):
                gen_root_index.main()

            root_html = (tmp_path / "index.html").read_text(encoding="utf-8")
            root_markup = re.sub(
                r'<script id="readouts-root" type="application/json">.*?</script>',
                "",
                root_html,
                flags=re.S,
            )
            # Double quotes in decisive_axis escaped inside title="..."
            self.assertIn(
                'title="axis &quot;quoted&quot; onclick=&quot;alert(1)&quot; __ROWS__"',
                root_markup,
            )
            # Double quotes in index_html escaped inside href="..."
            self.assertIn(
                'href="evil&quot; onclick=&quot;alert(1)-knowledge/readout/index.html"',
                root_markup,
            )
            self.assertNotIn("<img src=x onerror=alert(1)>", root_markup)
            # Single-pass substitution preserves literal tokens in content
            self.assertIn("Desc __DATA__ &lt;img src=x onerror=alert(1)&gt;", root_markup)
            # JSON script island parses cleanly
            match = re.search(
                r'<script id="readouts-root" type="application/json">(.*?)</script>',
                root_html,
                re.S,
            )
            self.assertIsNotNone(match)
            assert match is not None
            parsed = json.loads(match.group(1))
            self.assertEqual(parsed["knowledge_bases"][0]["axis"], 'axis "quoted" onclick="alert(1)" __ROWS__')


if __name__ == "__main__":
    unittest.main()
