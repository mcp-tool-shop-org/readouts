"""Shared slug validation and safe output-path containment helpers.

Generators and loaders derive output filenames from category/domain slugs
stored in SQLite or wave JSON. Every such path must stay strictly inside its
designated output directory (e.g. ``readout/`` or ``catalog/``) so crafted
slugs cannot write outside the checkout.
"""

from __future__ import annotations

import os
import re
from pathlib import Path

# Lowercase ASCII alphanumerics with single internal hyphens or dots (e.g.
# "gpu-placement", "rendering-2.5d"). Strictly forbids "/", "\\", "..",
# leading/trailing dots or hyphens, colons/drive prefixes, whitespace, and
# control characters including NUL and newlines.
SLUG_RE = re.compile(r"\A[a-z0-9]+(?:[.-][a-z0-9]+)*\Z")


def validate_slug(slug: object) -> str:
    """Validate a category/domain slug and return it, or raise ValueError."""
    if not isinstance(slug, str) or not SLUG_RE.fullmatch(slug):
        raise ValueError(f"invalid slug {slug!r}: must match {SLUG_RE.pattern}")
    return slug


def safe_output_path(
    base_dir: str | os.PathLike[str],
    slug: object,
    filename_template: str = "{slug}.md",
) -> Path:
    """Build and verify an output file path strictly contained in ``base_dir``.

    Validates ``slug`` via :func:`validate_slug`, formats ``filename_template``,
    rejects path separators or symlink targets, and verifies that the resolved
    output path is strictly relative to the resolved ``base_dir``.
    """
    clean_slug = validate_slug(slug)
    filename = filename_template.format(slug=clean_slug)
    if (
        not filename
        or "/" in filename
        or "\\" in filename
        or "\x00" in filename
        or ".." in filename
        or Path(filename).name != filename
    ):
        raise ValueError(f"unsafe output filename {filename!r} derived from slug {slug!r}")

    base = Path(base_dir).resolve()
    candidate = base / filename
    if candidate.is_symlink():
        raise ValueError(f"refusing to write through symlink: {candidate}")
    resolved = candidate.resolve()
    if resolved == base or not resolved.is_relative_to(base):
        raise ValueError(f"output path {resolved} escapes base directory {base}")
    return resolved
