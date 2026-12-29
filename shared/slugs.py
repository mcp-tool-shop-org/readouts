#!/usr/bin/env python3
"""Deterministic slug collision handling shared by knowledge-base loaders.

Replaces the legacy `uniq_slug()` helper that silently appended `-2`, `-3`, `-4`
on slug collisions. Silent forking caused duplicate records, conflicting
`verified` flags across copies, and divergent verdicts in `verification/verdicts.json`.

Contract:
  - Same-wave collision: raises `SlugCollisionError` (subclass of `ValueError`).
    Authors must deduplicate or assign explicit distinct slugs within a wave.
  - Cross-wave collision: returns the existing row's metadata so the loader merges
    updates onto the canonical slug in place instead of creating a `-2` fork.
  - Verification preservation: `merge_verification()` retains an existing
    `verified=1` status and verdict note during a cross-wave merge unless a newer
    external verdict supersedes it.
"""
from __future__ import annotations

import sqlite3


class SlugCollisionError(ValueError):
    """Raised when two items in the same wave resolve to the same canonical slug."""


class WaveSlugTracker:
    """Tracks canonical slugs seen during a single wave ingest."""

    def __init__(self, wave_no: int) -> None:
        self.wave_no = wave_no
        self._seen: dict[str, set[str]] = {}
        self._table_cols: dict[str, set[str]] = {}

    def _cols(self, cur: sqlite3.Cursor, table: str) -> set[str]:
        cols = self._table_cols.get(table)
        if cols is None:
            cols = {r[1] for r in cur.execute(f"PRAGMA table_info({table})")}
            self._table_cols[table] = cols
        return cols

    def resolve(self, cur: sqlite3.Cursor, table: str, slug: str) -> dict | None:
        """Check `slug` for `table` in the current wave.

        Raises:
            SlugCollisionError: if `slug` already appeared in this wave for `table`.

        Returns:
            None if no row with `slug` exists in `table` (caller should INSERT).
            A dict with existing row fields (`id`, and any of `verified`, `status`,
            `verify_note`, `wave_id` present on `table`) if a row from another wave
            already owns `slug` (caller should UPDATE / merge onto that row).
        """
        seen = self._seen.setdefault(table, set())
        if slug in seen:
            raise SlugCollisionError(
                f"Same-wave slug collision in {table!r} (wave {self.wave_no}): "
                f"{slug!r} appears more than once. Deduplicate or assign distinct slugs."
            )
        seen.add(slug)

        cols = self._cols(cur, table)
        wanted = ["id"] + [c for c in ("verified", "status", "verify_note", "wave_id") if c in cols]
        row = cur.execute(
            f"SELECT {', '.join(wanted)} FROM {table} WHERE slug=?",
            (slug,),
        ).fetchone()
        if row is None:
            return None
        return dict(zip(wanted, row))


def merge_verification(
    existing: dict | None,
    new_verified: int,
    new_status: str | None,
    new_note: str | None,
    has_external_verdict: bool,
) -> tuple[int, str | None, str | None]:
    """Reconcile verification state when a later wave merges onto an existing slug.

    Preserves an existing `verified=1` status and verify_note unless a newer
    external verdict supersedes it.
    """
    if existing is None:
        return new_verified, new_status, new_note
    old_verified = int(existing.get("verified") or 0)
    if old_verified == 1 and not has_external_verdict:
        return 1, existing.get("status"), existing.get("verify_note")
    return new_verified, new_status, new_note


def source_exists(cur: sqlite3.Cursor, table: str, fk_col: str, entity_id: int, url: str) -> bool:
    """Return True if `table` already has a source row for `(entity_id, url)`."""
    return cur.execute(
        f"SELECT 1 FROM {table} WHERE {fk_col}=? AND url=?",
        (entity_id, url),
    ).fetchone() is not None
