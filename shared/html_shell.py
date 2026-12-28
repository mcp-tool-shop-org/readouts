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

import base64
import io
import os
from typing import Iterable, Mapping, Sequence

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(SCRIPT_DIR, "readout", "assets", "readouts-logo.png")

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


def esc(s: object) -> str:
    """Escape HTML text content (preserves double quotes to match existing fuzz/unit contracts)."""
    return ("" if s is None else str(s)).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def esc_attr(s: object) -> str:
    """Escape a string for safe inclusion inside a double-quoted HTML attribute."""
    return esc(s).replace('"', "&quot;")


def logo_data_uri(h: int = 80) -> str:
    """Return a base64 PNG data URI for the shared readouts brand logo."""
    try:
        from PIL import Image

        im = Image.open(LOGO).convert("RGBA")
        w = int(im.width * h / im.height)
        im = im.resize((w, h), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, "PNG", optimize=True)
        return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
    except Exception:
        return ""


def base_css(wrap_max_width: int = 980) -> str:
    """Return the shared CSS foundation (theme tokens, skip-link, sr-only, header/footer layout)."""
    return (
        "*{margin:0;padding:0;box-sizing:border-box}\n"
        ":root{--bg:#0a0f1f;--panel:#111a30;--panel2:#0d1526;--border:#22304f;--fg:#e8edf6;--muted:#93a1bd;--faint:#62719455;\n"
        "--blue:#5aa6e8;--sky:#8fc4e8;--accent:#5aa6e8;--grad:linear-gradient(90deg,#2f6fb0,#8fc4e8);--ok:#46c98b;--warn:#e6b450;--bad:#ef6b6b;--cond:#7da6d9;\n"
        "--mono:ui-monospace,\"Cascadia Mono\",Consolas,monospace;--sans:-apple-system,BlinkMacSystemFont,\"Segoe UI\",Roboto,sans-serif}\n"
        "[data-theme=\"light\"]{--bg:#f7f8fb;--panel:#fff;--panel2:#eef2f8;--border:#dbe2ee;--fg:#13203a;--muted:#56648a;--faint:#8492ad55;--accent:#2f6fb0;--grad:linear-gradient(90deg,#1f4f86,#5aa6e8)}\n"
        "body{background:var(--bg);color:var(--fg);font-family:var(--sans);line-height:1.55}\n"
        f".wrap{{max-width:{int(wrap_max_width)}px;margin:0 auto;padding:0 24px}}"
        "a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}\n"
        f"{A11Y_CSS}\n"
        "header{border-bottom:1px solid var(--border);background:linear-gradient(180deg,var(--panel),transparent)}\n"
        ".head{display:flex;align-items:center;gap:12px;padding:22px 0}.brand{display:flex;align-items:center;gap:12px}.head img{height:40px}\n"
        ".sweep{height:3px;width:60px;border-radius:2px;background:var(--grad)}.spacer{flex:1}\n"
        ".pill{font:600 12px var(--sans);padding:7px 11px;border:1px solid var(--border);border-radius:999px;color:var(--muted);background:var(--panel);cursor:pointer}\n"
        "footer{border-top:1px solid var(--border);margin-top:34px;padding:20px 0 44px;color:var(--muted);font-size:13px}.prov{display:flex;gap:9px;align-items:center;margin-bottom:8px}"
    )


def render_table_header(columns: Iterable[Mapping[str, object] | str]) -> str:
    """Render a <thead><tr>...</tr></thead> where every <th> carries scope="col" and non-empty text.

    Each column entry may be a string label or a mapping with:
      - label (str): visible or screen-reader-only header text (defaults to "Actions" if empty)
      - align (str, optional): e.g. "right" -> style="text-align:right"
      - sr_only (bool, optional): wrap text in <span class="sr-only">...</span>
      - cls (str, optional): CSS class attribute value
    """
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
    brand_attrs = [f'class="brand"', f'href="{esc_attr(brand_href)}"']
    if brand_title:
        brand_attrs.append(f'title="{esc_attr(brand_title)}"')
    if brand_current:
        brand_attrs.append('aria-current="page"')
    brand_html = (
        f'<nav aria-label="{esc_attr(nav_label)}">'
        f'<a {" ".join(brand_attrs)}><img src="{logo}" alt="readouts"><span class="sweep"></span></a>'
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
