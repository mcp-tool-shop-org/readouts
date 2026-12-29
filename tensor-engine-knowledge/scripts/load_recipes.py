#!/usr/bin/env python3
"""Deterministically and idempotently load declarative recipe JSON files into engines.db.

Reads the 11 table JSON files from ../recipes/data/ and loads every recipe whose
wave_number currently exists in the `waves` table, along with all child rows in
the 10 companion `recipe_*` tables. Re-running is idempotent: matching recipes
are replaced cleanly (ON DELETE CASCADE refreshes child rows).

Usage:
    python load_recipes.py [path/to/recipes/data]
"""
from __future__ import annotations

import json
import os
import sqlite3
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DB = os.path.join(ROOT, "engines.db")
SCHEMA = os.path.join(ROOT, "schema.sql")
DEFAULT_DATA_DIR = os.path.join(ROOT, "recipes", "data")

CHILD_TABLES: list[tuple[str, list[str]]] = [
    ("recipe_targets", ["relation", "target_slug", "start_order", "note"]),
    ("recipe_variants", ["name", "values_csv", "default_val", "multi", "description"]),
    ("recipe_params", ["tier", "key", "value", "note"]),
    ("recipe_constraints", ["ctype", "expr", "reason"]),
    ("recipe_steps", ["phase", "seq", "selector", "cmd", "creates", "removes"]),
    ("recipe_baselines", [
        "model_name", "model_quant", "model_sha", "context_len", "axis", "bound_dir",
        "value", "unit", "vram_peak_gb", "temp_peak_c", "power_peak_w", "samples",
        "threshold_model", "compat_band", "measured_date", "measured_note", "verified",
    ]),
    ("recipe_golden", ["modality", "spec_json", "golden_ref", "note"]),
    ("recipe_compensators", ["step", "undo_cmd", "post_state", "owner", "compensatable", "note"]),
    ("recipe_artifacts", [
        "kind", "ref", "sha256", "store_expect", "abi_tuple",
        "resolvable_ok", "checked_date", "note",
    ]),
    ("recipe_techniques", ["kb", "technique_slug", "technique_name", "technique_cat", "note"]),
]


def load_into_cursor(cur: sqlite3.Cursor, data_dir: str = DEFAULT_DATA_DIR) -> tuple[int, int]:
    """Load declarative recipe JSON files into an open cursor.

    Only recipes whose `wave_number` is present in `waves` (or NULL) are loaded,
    so incremental wave-by-wave ingestion succeeds without FK violations.
    Returns (n_recipes_loaded, n_child_rows_loaded).
    """
    recipes_path = os.path.join(data_dir, "recipes.json")
    if not os.path.isfile(recipes_path):
        return 0, 0

    with open(recipes_path, "r", encoding="utf-8") as fh:
        recipes_data = json.load(fh)

    waves_by_num = {num: wid for wid, num in cur.execute("SELECT id, wave_number FROM waves")}
    cats_by_slug = {slug: cid for cid, slug in cur.execute("SELECT id, slug FROM categories")}

    loaded_slugs: dict[str, int] = {}
    for rec in recipes_data:
        wnum = rec.get("wave_number")
        if wnum is not None and wnum not in waves_by_num:
            continue
        wave_id = waves_by_num[wnum] if wnum is not None else None
        cslug = rec.get("category_slug")
        category_id = cats_by_slug.get(cslug) if cslug else None
        slug = rec["slug"]

        # Deleting by slug cascades to all 10 child recipe_* tables.
        cur.execute("DELETE FROM recipes WHERE slug=?", (slug,))
        cur.execute(
            """INSERT INTO recipes(
                 slug, name, engine_slug, category_id, recipe_kind, backend_kind,
                 measured_axis, toolchain_ref, summary, body, verified, verify_note,
                 resolvable_ok, resolvable_checked, executable, wave_id, created_date
               ) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (
                slug, rec["name"], rec.get("engine_slug"), category_id,
                rec["recipe_kind"], rec.get("backend_kind"), rec.get("measured_axis"),
                rec.get("toolchain_ref"), rec.get("summary"), rec.get("body"),
                rec.get("verified", 0), rec.get("verify_note"),
                rec.get("resolvable_ok"), rec.get("resolvable_checked"),
                rec.get("executable", 1), wave_id, rec.get("created_date"),
            ),
        )
        loaded_slugs[slug] = cur.lastrowid

    n_children = 0
    for tbl, cols in CHILD_TABLES:
        path = os.path.join(data_dir, f"{tbl}.json")
        if not os.path.isfile(path):
            continue
        with open(path, "r", encoding="utf-8") as fh:
            rows = json.load(fh)
        if not rows:
            continue
        col_list = ", ".join(["recipe_id"] + cols)
        placeholders = ", ".join(["?"] * (len(cols) + 1))
        sql = f"INSERT INTO {tbl}({col_list}) VALUES({placeholders})"
        for item in rows:
            rslug = item.get("recipe_slug")
            rid = loaded_slugs.get(rslug)
            if rid is None:
                continue
            cur.execute(sql, [rid] + [item.get(c) for c in cols])
            n_children += 1

    return len(loaded_slugs), n_children


def main(data_dir: str = DEFAULT_DATA_DIR) -> None:
    con = sqlite3.connect(DB)
    con.execute("PRAGMA foreign_keys=ON")
    with open(SCHEMA, "r", encoding="utf-8") as fh:
        con.executescript(fh.read())
    cur = con.cursor()
    n_rec, n_child = load_into_cursor(cur, data_dir)
    con.commit()
    con.close()
    print(f"recipes: loaded {n_rec} recipes + {n_child} child rows ({n_rec + n_child} total).")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else DEFAULT_DATA_DIR)
