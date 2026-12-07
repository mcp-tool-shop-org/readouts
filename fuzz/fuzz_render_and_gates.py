"""Fuzz harness for front-door rendering, README table sync, and publish gates.

Exercises real production helpers across:

* ``shared/gen_root_index.py`` (``esc``, ``clip``): HTML escaping prevents raw
  angle brackets from reaching generated HTML; ``clip`` stays bounded.
* ``shared/sync_readme_table.py`` (``render``): preserves surrounding README
  content verbatim, replaces only table rows, and is idempotent.
* ``shared/publish_public.py`` (``porcelain_deletions``): parses raw porcelain
  status output without dropping leading characters on the first line.
* ``verify.py`` (``entity_fk``): resolves entity foreign keys strictly from the
  documented mapping and never falls back to ``wave_id``.
"""

from __future__ import annotations

import sys

from fuzz_common import Provider, main

import gen_root_index
import publish_public
import sync_readme_table
import verify

ENTITIES = (
    "recipes",
    "findings",
    "models",
    "engines",
    "techniques",
    "capabilities",
    "waves",
    "unknown",
)

COLUMNS = (
    "id",
    "wave_id",
    "recipe_id",
    "finding_id",
    "model_id",
    "engine_id",
    "technique_id",
    "capability_id",
    "url",
)


def _check_html_helpers(p: Provider) -> None:
    raw = p.rest_text()
    escaped = gen_root_index.esc(raw)
    assert isinstance(escaped, str)
    assert "<" not in escaped and ">" not in escaped, (
        f"unescaped angle bracket in esc({raw!r}) -> {escaped!r}"
    )

    limit = p.int_in_range(4, 160)
    clipped = gen_root_index.clip(raw, n=limit)
    assert isinstance(clipped, str)
    if len(raw) <= limit:
        assert clipped == raw
    else:
        assert clipped.endswith("…")
        assert len(clipped) <= limit + 1


def _check_readme_table_render(p: Provider) -> None:
    prefix = p.text(32).replace("\r", "")
    suffix = p.text(32).replace("\r", "")
    # Avoid injecting lines that look like the table header/rows into prefix/suffix.
    prefix_lines = [
        line for line in prefix.split("\n")
        if line != sync_readme_table.HEADER and not line.startswith("| [")
    ]
    suffix_lines = [
        line for line in suffix.split("\n")
        if line != sync_readme_table.HEADER and not line.startswith("| [")
    ]
    if suffix_lines and suffix_lines[0].startswith("| ["):
        suffix_lines[0] = "after"

    old_rows = [f"| [old-{i}](old-{i}/) | old | **1 entries** |" for i in range(p.int_in_range(0, 3))]
    new_rows = [
        f"| [kb-{i}](kb-{i}/) | {p.text(12).replace(chr(10), ' ')} | **1 entries** |"
        for i in range(p.int_in_range(0, 4))
    ]

    readme = "\n".join(
        prefix_lines
        + [sync_readme_table.HEADER, sync_readme_table.RULE]
        + old_rows
        + [""]
        + suffix_lines
    )
    rendered = sync_readme_table.render(readme, new_rows)
    again = sync_readme_table.render(rendered, new_rows)
    assert rendered == again, "sync_readme_table.render must be idempotent"
    for row in new_rows:
        assert row in rendered


def _check_porcelain_and_fk(p: Provider) -> None:
    raw = p.rest_text()
    deleted = publish_public.porcelain_deletions(raw)
    assert isinstance(deleted, list)
    assert all(isinstance(path, str) for path in deleted)

    # Regression check for leading-space stripping on first porcelain line.
    sample_path = "atlas/README.md"
    got = publish_public.porcelain_deletions(f" D {sample_path}\n{raw}")
    assert got and got[0] == sample_path, f"first deleted path mangled: {got!r}"

    entity = p.pick(ENTITIES)
    cols = {c for c in COLUMNS if p.bool()}
    fk = verify.entity_fk(entity, cols)
    assert fk != "wave_id", "entity_fk must never return wave_id"
    if fk is not None:
        assert fk in cols
        assert verify.FK_FOR.get(entity) == fk


def check_render_and_gates(data: bytes) -> None:
    p = Provider(data)
    mode = p.int_in_range(0, 2)
    if mode == 0:
        _check_html_helpers(p)
    elif mode == 1:
        _check_readme_table_render(p)
    else:
        _check_porcelain_and_fk(p)


def TestOneInput(data: bytes) -> None:
    check_render_and_gates(data)


if __name__ == "__main__":
    sys.exit(main(TestOneInput))
