"""Unit and structural accessibility tests for shared/html_shell.py and generated HTML pages.

Standard library only (runs via ``python -m unittest discover -s tests`` in CI).
"""
from __future__ import annotations

import re
import sys
import unittest
from html.parser import HTMLParser
from pathlib import Path

_BASE = Path(__file__).resolve().parent.parent
ROOT = _BASE if (_BASE / "shared").is_dir() else _BASE.parent
SHARED_DIR = ROOT / "shared"

if str(SHARED_DIR) not in sys.path:
    sys.path.insert(0, str(SHARED_DIR))

import html_shell


class _PageStructureParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.in_body = False
        self.first_body_tag: tuple[str, dict[str, str | None]] | None = None
        self.main_tags: list[dict[str, str | None]] = []
        self.nav_tags: list[dict[str, str | None]] = []
        self.header_count = 0
        self.footer_count = 0
        self._in_th = False
        self._th_attrs: dict[str, str | None] = {}
        self._th_text: list[str] = []
        self.th_cells: list[tuple[dict[str, str | None], str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        if tag == "body":
            self.in_body = True
            return
        if self.in_body and self.first_body_tag is None:
            self.first_body_tag = (tag, attr_map)
        if tag == "main":
            self.main_tags.append(attr_map)
        elif tag == "nav":
            self.nav_tags.append(attr_map)
        elif tag == "header":
            self.header_count += 1
        elif tag == "footer":
            self.footer_count += 1
        elif tag == "th":
            self._in_th = True
            self._th_attrs = attr_map
            self._th_text = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "th" and self._in_th:
            self.th_cells.append((self._th_attrs, "".join(self._th_text).strip()))
            self._in_th = False
            self._th_attrs = {}
            self._th_text = []

    def handle_data(self, data: str) -> None:
        if self._in_th:
            self._th_text.append(data)


def _generated_html_pages() -> list[Path]:
    pages: list[Path] = []
    root_index = ROOT / "index.html"
    if root_index.is_file():
        pages.append(root_index)
    for kb_dir in sorted(ROOT.glob("*-knowledge")):
        readout_dir = kb_dir / "readout"
        if readout_dir.is_dir():
            pages.extend(sorted(readout_dir.glob("*.html")))
    return pages


class TestHtmlShellUnit(unittest.TestCase):
    def test_render_page_landmarks_and_skip_link(self) -> None:
        html = html_shell.render_page(
            title="readouts — test",
            css=".x{color:red}",
            logo="",
            main_html="<h1>Hello</h1>",
            footer_html="<p>Footer</p>",
        )
        parser = _PageStructureParser()
        parser.feed(html)
        self.assertIsNotNone(parser.first_body_tag)
        tag, attrs = parser.first_body_tag  # type: ignore[misc]
        self.assertEqual(tag, "a")
        self.assertEqual(attrs.get("class"), "skip-link")
        self.assertEqual(attrs.get("href"), "#main-content")
        self.assertEqual(parser.header_count, 1)
        self.assertEqual(parser.footer_count, 1)
        self.assertEqual(len(parser.main_tags), 1)
        self.assertEqual(parser.main_tags[0].get("id"), "main-content")
        self.assertEqual(parser.main_tags[0].get("tabindex"), "-1")
        self.assertGreaterEqual(len(parser.nav_tags), 1)
        self.assertTrue(all(n.get("aria-label") for n in parser.nav_tags))
        self.assertIn(".skip-link:focus,.skip-link:focus-visible", html)
        self.assertIn(".sr-only{", html)

    def test_render_table_header_scope_and_non_empty(self) -> None:
        thead = html_shell.render_table_header([
            {"label": "Domain"},
            {"label": "Count", "align": "right"},
            {"label": "Actions", "sr_only": True},
            {"label": ""},
        ])
        parser = _PageStructureParser()
        parser.feed(f"<table>{thead}</table>")
        self.assertEqual(len(parser.th_cells), 4)
        for attrs, text in parser.th_cells:
            self.assertEqual(attrs.get("scope"), "col")
            self.assertTrue(text, "<th> must not have empty accessible text")
        self.assertIn('<span class="sr-only">Actions</span>', thead)

    def test_esc_escapes_html_and_quotes(self) -> None:
        self.assertEqual(
            html_shell.esc('<a href="x">&</a>'),
            "&lt;a href=&quot;x&quot;&gt;&amp;&lt;/a&gt;",
        )


class TestGeneratedPagesAccessibility(unittest.TestCase):
    def test_all_generated_pages_have_skip_link_landmarks_and_table_scopes(self) -> None:
        pages = _generated_html_pages()
        self.assertGreater(len(pages), 0, "Expected generated HTML readout pages")
        for page in pages:
            rel = page.relative_to(ROOT).as_posix()
            with self.subTest(page=rel):
                content = page.read_text(encoding="utf-8")
                parser = _PageStructureParser()
                parser.feed(content)

                self.assertIsNotNone(parser.first_body_tag, f"{rel}: empty <body>")
                first_tag, first_attrs = parser.first_body_tag  # type: ignore[misc]
                self.assertEqual(first_tag, "a", f"{rel}: first element in <body> must be skip link")
                self.assertEqual(first_attrs.get("class"), "skip-link")
                self.assertEqual(first_attrs.get("href"), "#main-content")

                self.assertEqual(len(parser.main_tags), 1, f"{rel}: must have exactly one <main>")
                self.assertEqual(parser.main_tags[0].get("id"), "main-content")
                self.assertEqual(parser.main_tags[0].get("tabindex"), "-1")

                self.assertEqual(parser.header_count, 1, f"{rel}: must have one <header>")
                self.assertEqual(parser.footer_count, 1, f"{rel}: must have one <footer>")
                self.assertGreaterEqual(len(parser.nav_tags), 1, f"{rel}: must have <nav>")
                for nav in parser.nav_tags:
                    self.assertTrue(
                        (nav.get("aria-label") or "").strip(),
                        f"{rel}: every <nav> must have a non-empty aria-label",
                    )

                for th_attrs, th_text in parser.th_cells:
                    self.assertEqual(th_attrs.get("scope"), "col", f"{rel}: <th> missing scope='col'")
                    self.assertTrue(th_text, f"{rel}: <th> has empty accessible text")

                if page.name.startswith("readout-"):
                    self.assertNotIn(
                        "head.innerHTML",
                        content,
                        f"{rel}: dynamic <th> generator must use safe DOM APIs, not head.innerHTML",
                    )
                    self.assertRegex(
                        content,
                        re.compile(r'(?:<th\s+scope="col"\s+data-k=|\.setAttribute\(["\']scope["\'],\s*["\']col["\']\)|\.scope\s*=\s*["\']col["\'])'),
                        f"{rel}: dynamic <th> generator missing scope='col'",
                    )


if __name__ == "__main__":
    unittest.main()
