"""Shared SQLite identifier quoting helpers.

Standard library only (Python 3.10+).
"""
from __future__ import annotations


def quote_ident(name: str) -> str:
    """Quote a SQLite identifier with double quotes, doubling embedded quotes.

    Raises ValueError if ``name`` is not a non-empty string or contains a NUL byte.
    """
    if not isinstance(name, str) or not name or "\x00" in name:
        raise ValueError(f"invalid SQLite identifier: {name!r}")
    return '"' + name.replace('"', '""') + '"'
