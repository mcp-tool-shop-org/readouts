"""Shared HTML escaping, single-pass template rendering, and attribute validators.

Standard library only. Used by gen_readout.py, gen_reports.py, gen_index.py, and
gen_root_index.py so every generated static HTML page applies consistent, quote-safe
encoding and strict URL / CSS token validation.
"""

from __future__ import annotations

import html
import re
from urllib.parse import urlsplit

ALLOWED_COMM_CLASSES = frozenset({"yes", "conditional", "no"})


def esc(value) -> str:
    """HTML-escape *value* for text and quoted attribute contexts."""
    if value is None:
        return ""
    return html.escape(str(value), quote=True)


def render_template(template: str, mapping: dict[str, str]) -> str:
    """Substitute placeholder keys in a single pass so values cannot re-expand tokens."""
    if not mapping:
        return template
    keys = sorted(mapping, key=len, reverse=True)
    pattern = re.compile("|".join(re.escape(k) for k in keys))
    return pattern.sub(lambda match: mapping[match.group(0)], template)


def safe_http_url(url) -> str | None:
    """Return *url* if it is a safe http/https URL with a host, else None.

    Rejects empty values, whitespace, control characters, quotes, non-HTTP(S)
    schemes, and URLs without a valid hostname.
    """
    if url is None:
        return None
    u = str(url)
    if not u:
        return None
    for ch in u:
        code = ord(ch)
        if ch.isspace() or ch in ('"', "'") or code < 0x20 or code == 0x7F or 0x80 <= code <= 0x9F:
            return None
    try:
        parsed = urlsplit(u)
        hostname = parsed.hostname
    except ValueError:
        return None
    if parsed.scheme.lower() not in ("http", "https"):
        return None
    if not parsed.netloc or not hostname:
        return None
    return u


def safe_comm_class(value) -> str:
    """Restrict commercial_use CSS class suffixes to the explicit allowlist."""
    return value if value in ALLOWED_COMM_CLASSES else ""
