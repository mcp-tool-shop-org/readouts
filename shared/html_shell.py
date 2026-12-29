#!/usr/bin/env python3
"""html_shell.py (shared) — common HTML5 page shell, landmarks, skip link, and table header helpers.

Centralizes the document frame shared by gen_root_index.py, gen_index.py, and gen_reports.py so
every generated readout page ships consistent WCAG 2.2 SC 2.4.1 (Bypass Blocks) and SC 1.3.1
(Info and Relationships) semantics:
  - Visually-hidden-until-focused skip link (<a class="skip-link" href="#main-content">) as the
    first element inside <body> (W3C Technique G1)
  - Native HTML5 landmarks: <header>, <nav aria-label="...">, <main id="main-content" class="wrap"
    tabindex="-1">, and <footer> (W3C Techniques H101, ARIA11, H97)
  - High-contrast focus styles for dark and light themes + .sr-only utility class
  - Table header helper applying scope="col" to every <th> with non-empty accessible text
    (W3C Technique H63)
"""
from __future__ import annotations

import functools
import os
import sys
from typing import Iterable, Mapping

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
TOKENS_PATH = os.path.join(SCRIPT_DIR, "readout_tokens.css")
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from html_safe import esc  # noqa: E402
from readout_logo import logo_data_uri  # noqa: E402

THEME_BUTTON_HTML = (
    '<button class="pill" onclick="var h=document.documentElement;'
    'h.dataset.theme=h.dataset.theme===\'dark\'?\'light\':\'dark\'">'
    '◐ theme</button>'
)

SKIP_LINK_HTML = '<a class="skip-link" href="#main-content">Skip to main content</a>'

A11Y_CSS = (
    ".skip-link{position:absolute;left:-9999px;top:auto;width:1px;height:1px;overflow:hidden}\n"
    ".skip-link:focus,.skip-link:focus-visible{position:fixed;left:16px;top:12px;width:auto;height:auto;"
    "overflow:visible;z-index:1000;padding:10px 16px;border-radius:8px;background:var(--accent);"
    "color:var(--bg);font:700 14px var(--sans);text-decoration:none;outline:2px solid var(--fg);"
    "outline-offset:2px;box-shadow:0 4px 16px rgba(0,0,0,.35)}\n"
    ".sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;"
    "clip:rect(0,0,0,0);white-space:nowrap;border:0}\n"
    "main:focus{outline:none}"
)


def esc_attr(s: object) -> str:
    """Escape a string for safe inclusion inside a quoted HTML attribute."""
    return esc(s)


@functools.lru_cache(maxsize=1)
def tokens_css() -> str:
    """Return the shared WCAG 2.2 AA CSS custom-property blocks from readout_tokens.css."""
    with open(TOKENS_PATH, encoding="utf-8") as fh:
        return fh.read().strip()


def base_css(wrap_max_width: int = 980) -> str:
    """Return the shared CSS foundation (theme tokens, skip-link, sr-only, header/footer layout)."""
    return (
        "*{margin:0;padding:0;box-sizing:border-box}\n"
        f"{tokens_css()}\n"
        "body{background:var(--bg);color:var(--fg);font-family:var(--sans);line-height:1.55}\n"
        f".wrap{{max-width:{int(wrap_max_width)}px;margin:0 auto;padding:0 24px}}"
        "a{color:var(--accent);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}"
        "a:hover,a:focus-visible{text-decoration-thickness:2px}"
        "a.brand,a.brand:hover,a.brand:focus-visible{text-decoration:none}\n"
        f"{A11Y_CSS}\n"
        "header{border-bottom:1px solid var(--border);background:linear-gradient(180deg,var(--panel),transparent)}\n"
        ".head{display:flex;align-items:center;gap:12px;padding:22px 0}.brand{display:flex;align-items:center;gap:12px}.head img{height:40px}\n"
        ".sweep{height:3px;width:60px;border-radius:2px;background:var(--grad)}.spacer{flex:1}\n"
        ".pill{font:600 12px var(--sans);padding:7px 11px;border:1px solid var(--border);border-radius:999px;color:var(--muted);background:var(--panel);cursor:pointer}\n"
        "footer{border-top:1px solid var(--border);margin-top:34px;padding:20px 0 44px;color:var(--muted);font-size:13px}.prov{display:flex;gap:9px;align-items:center;margin-bottom:8px}"
    )


def render_table_header(columns: Iterable[Mapping[str, object] | str]) -> str:
    """Render a <thead><tr>...</tr></thead> where every <th> carries scope="col" and non-empty text."""
    cells: list[str] = []
    for col in columns:
        if isinstance(col, str):
            label, align, sr_only, cls = col, "", False, ""
        else:
            label = str(col.get("label") or "")
            align = str(col.get("align") or "")
            sr_only = bool(col.get("sr_only", False))
            cls = str(col.get("cls") or "")
        if not label.strip():
            label = "Actions"
            sr_only = True
        attrs = ['scope="col"']
        if cls:
            attrs.append(f'class="{esc_attr(cls)}"')
        if align:
            attrs.append(f'style="text-align:{esc_attr(align)}"')
        inner = f'<span class="sr-only">{esc(label)}</span>' if sr_only else esc(label)
        cells.append(f"<th {' '.join(attrs)}>{inner}</th>")
    return f"<thead><tr>{''.join(cells)}</tr></thead>"


def render_page(
    *,
    title: str,
    css: str,
    logo: str,
    main_html: str,
    footer_html: str,
    brand_href: str = "index.html",
    brand_title: str = "",
    brand_current: bool = False,
    nav_label: str = "Site navigation",
    header_extra: str = "",
    head_actions: str = "",
    wrap_max_width: int = 980,
    body_suffix: str = "",
) -> str:
    """Render a complete HTML5 document with skip link, landmarks, and shared theme shell."""
    brand_attrs = ['class="brand"', f'href="{esc_attr(brand_href)}"']
    if brand_title:
        brand_attrs.append(f'title="{esc_attr(brand_title)}"')
    if brand_current:
        brand_attrs.append('aria-current="page"')
    brand_html = (
        f'<nav aria-label="{esc_attr(nav_label)}">'
        f'<a {" ".join(brand_attrs)}><img src="{esc_attr(logo)}" alt="readouts"><span class="sweep"></span></a>'
        f"</nav>"
    )
    actions = f"{head_actions}{THEME_BUTTON_HTML}"
    style_body = f"{base_css(wrap_max_width)}\n{css}" if css else base_css(wrap_max_width)
    return (
        '<!doctype html><html lang="en" data-theme="dark"><head>\n'
        '<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{esc(title)}</title>\n"
        f"<style>\n{style_body}\n</style></head><body>\n"
        f"{SKIP_LINK_HTML}\n"
        f'<header><div class="wrap"><div class="head">{brand_html}<span class="spacer"></span>{actions}</div>'
        f"{header_extra}</div></header>\n"
        f'<main id="main-content" class="wrap" tabindex="-1">\n{main_html}\n</main>\n'
        f'<footer><div class="wrap">{footer_html}</div></footer>\n'
        f"{body_suffix}"
        "</body></html>"
    )
