"""Shared, cached data-URI loader for the readouts brand logo.

Serves pre-sized static PNG assets (`readouts-logo_h80.png`, `readouts-logo_h84.png`)
from `shared/readout/assets/` when present and at least as fresh as `readouts-logo.png`,
avoiding repeated Pillow decoding, LANCZOS resizing, and PNG re-encoding. Falls back to
the Pillow resize pipeline when a pre-sized asset is missing or older than the source logo,
and returns "" when the logo is missing/unreadable or Pillow is unavailable.
"""
from __future__ import annotations

import base64
import functools
import io
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(SCRIPT_DIR, "readout", "assets", "readouts-logo.png")


def _presized_path(logo_path: str, h: int) -> str:
    stem, ext = os.path.splitext(logo_path)
    return f"{stem}_h{h}{ext}"


@functools.lru_cache(maxsize=None)
def logo_data_uri(h: int = 80) -> str:
    """Return a `data:image/png;base64,...` URI for the readouts logo at height `h`."""
    try:
        src_mtime = os.path.getmtime(LOGO)
    except OSError:
        return ""

    presized = _presized_path(LOGO, h)
    try:
        if os.path.isfile(presized) and os.path.getmtime(presized) >= src_mtime:
            with open(presized, "rb") as fh:
                raw = fh.read()
            if raw:
                return "data:image/png;base64," + base64.b64encode(raw).decode()
    except OSError:
        pass

    try:
        from PIL import Image
        with Image.open(LOGO) as im:
            im = im.convert("RGBA")
            w = int(im.width * h / im.height)
            im = im.resize((w, h), Image.LANCZOS)
            buf = io.BytesIO()
            im.save(buf, "PNG", optimize=True)
        return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
    except Exception:
        return ""
