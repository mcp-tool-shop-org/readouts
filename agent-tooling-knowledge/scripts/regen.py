#!/usr/bin/env python3
"""regen.py — regenerate EVERY derived artifact from findings.db. Run after a wave's load_db.py.

The pillars rebuilt from the single source of truth (findings.db):
  meta    : latest_wave/updated                  (refresh_meta.py, derived from MAX(wave))
  catalog : catalog/*.md                          (gen_catalog.py)
  index   : .claude/loadout/index.json (+root)    (gen_loadout.py + ../shared/gen_root_loadout.py)
  root    : ../index.{html,md,json}               (../shared/gen_root_index.py)   <- monorepo front door

One command, idempotent — same DB in, byte-identical artifacts out (modulo the generated date stamp).

Usage:  python scripts/regen.py
"""
import argparse
import os
import shutil
import sqlite3
import subprocess
import sys

try:  # parent console may be cp1252 (Win/py3.14); keep our own prints UTF-8 + ordered vs subprocess output
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)
except Exception:
    pass
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # import sibling scripts (refresh_meta)
from refresh_meta import verify_meta, MetaDriftError, DB
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PY = sys.executable
ENV = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8")

LOCAL_STEPS = [
    # FIRST + non-skippable: re-derive meta.latest_wave/updated from MAX(waves.wave_number)
    # so every regen self-heals the currency pointer BEFORE the generators read it.
    ("meta     (DB -> latest_wave/updated, derived from MAX(wave))", [PY, "scripts/refresh_meta.py"]),
    ("catalog  (DB -> catalog/*.md)", [PY, "scripts/gen_catalog.py"]),
    ("loadout  (DB -> .claude/loadout/index.json)", [PY, "scripts/gen_loadout.py"]),
]
ROOT_STEPS = [
    ("root     (-> ../.claude/loadout/index.json)", [PY, "../shared/gen_root_loadout.py"]),
    ("root idx (-> ../index.{html,md,json})", [PY, "../shared/gen_root_index.py"]),
]
STEPS = LOCAL_STEPS + ROOT_STEPS


def run(label, cmd):
    print(f"\n› {label}")
    r = subprocess.run(cmd, env=ENV)
    if r.returncode != 0:
        sys.exit(f"✗ FAILED at: {label}  ({' '.join(cmd)})")


def should_skip_root(argv=None):
    parser = argparse.ArgumentParser(add_help=True)
    parser.add_argument("--skip-root", action="store_true", help="Skip root index/loadout rebuilds and root validation.")
    args = parser.parse_args(argv)
    return args.skip_root or os.environ.get("READOUTS_SKIP_ROOT", "").strip().lower() in ("1", "true", "yes")


def main(argv=None):
    skip_root = should_skip_root(argv)
    steps = LOCAL_STEPS if skip_root else STEPS
    for label, cmd in steps:
        run(label, cmd)
    al = shutil.which("ai-loadout")
    if al:
        idxs = [".claude/loadout/index.json"] if skip_root else [".claude/loadout/index.json", "../.claude/loadout/index.json"]
        for idx in idxs:
            run(f"validate (ai-loadout: {idx})", [al, "validate", idx])
    else:
        print("\n› validate (ai-loadout)")
        print("  (ai-loadout not on PATH — skipping validate; run it manually)")
    print("\n› verify   (meta.latest_wave == MAX(waves.wave_number))")
    con = sqlite3.connect(DB)
    try:
        verify_meta(con.cursor())
    except MetaDriftError as e:
        sys.exit(f"✗ FAILED at: meta drift verify — {e}")
    finally:
        con.close()
    print("  ok")
    print("\n✓ regen complete — artifacts rebuilt from findings.db")


if __name__ == "__main__":
    main()
