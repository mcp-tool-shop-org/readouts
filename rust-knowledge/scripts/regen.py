#!/usr/bin/env python3
"""regen.py — regenerate EVERY derived artifact from rust.db.

Discovers wave files under waves/*/research-raw.json (sorted) and ingests each via load_db.py,
then rebuilds the catalog and the KB's own loadout, then refreshes the ROOT routers, then validates.

The pillars rebuilt from the single source of truth (rust.db):
  ledger  : verification/verdicts.json          (build_ledger.py: verifier files + the compile gate)
  data    : rust.db                             (load_db.py ingests each wave's research-raw.json)
  meta    : latest_wave/updated                  (refresh_meta.py, derived from MAX(wave))
  catalog : catalog/*.md                          (gen_catalog.py)
  index   : .claude/loadout/index.json (+root)    (gen_loadout.py + ../shared/gen_root_loadout.py)
  root    : ../index.{html,md,json}               (../shared/gen_root_index.py)   <- monorepo front door
  output  : readout/*.html + index.{md,json}      (shared gen_readout.py / gen_index.py) — best-effort,
            skipped: rust.db has no readout profile (a lean catalog+loadout KB, like sprites/docker).

One command, idempotent — same DB in, byte-identical artifacts out (modulo the generated date stamp).

Usage:  python scripts/regen.py
"""
import argparse
import glob
import os
import shutil
import sqlite3
import subprocess
import sys

try:  # parent console may be cp1252 (Win/py3.14); keep our own prints UTF-8 + ordered vs subprocess output
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)
except Exception:
    pass
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
KB_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)  # import sibling scripts (refresh_meta)
sys.path.insert(0, os.path.join(os.path.dirname(KB_ROOT), "shared"))
from refresh_meta import verify_meta, MetaDriftError, DB
from readout_profiles import PROFILES
os.chdir(KB_ROOT)
PY = sys.executable
ENV = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8")


def run(label, cmd, required=True):
    print(f"\n› {label}")
    r = subprocess.run(cmd, env=ENV)
    if r.returncode != 0:
        if required:
            sys.exit(f"✗ FAILED at: {label}  ({' '.join(cmd)})")
        print(f"  (non-fatal: {label} returned {r.returncode} — skipping)")


def should_skip_root(argv=None):
    parser = argparse.ArgumentParser(add_help=True)
    parser.add_argument("--skip-root", action="store_true", help="Skip root index/loadout rebuilds and root validation.")
    args = parser.parse_args(argv)
    return args.skip_root or os.environ.get("READOUTS_SKIP_ROOT", "").strip().lower() in ("1", "true", "yes")


def main(argv=None):
    skip_root = should_skip_root(argv)

    # 0. the ledger — merge the retrieval verifiers' files and apply the compile gate. The loader reads
    #    `verified` from this ledger, so it must be rebuilt before any wave is ingested.
    if glob.glob(os.path.join("verification", "sweep-*", "lanes", "*.json")):
        run("ledger   (verifier files + compile gate -> verification/verdicts.json)", [PY, "scripts/build_ledger.py"])

    # 1. ingest every wave (sorted) in one batched load_db.py call (skipped when regenerating from a pre-filtered DB)
    waves = sorted(glob.glob(os.path.join("waves", "*", "research-raw.json")))
    if waves and not os.environ.get("READOUTS_NO_LOAD"):
        run(f"load_db  ({len(waves)} wave(s))", [PY, "scripts/load_db.py", *waves])
    elif not waves:
        print("\n› load_db  (no waves/*/research-raw.json yet — DB stays schema-only, categories seeded)")

    # 2. meta FIRST (self-heal the currency pointer before generators read it) — only if a wave exists
    if waves:
        run("meta     (DB -> latest_wave/updated, derived from MAX(wave))", [PY, "scripts/refresh_meta.py"])

    # 3. catalog + KB loadout
    run("catalog  (DB -> catalog/*.md)", [PY, "scripts/gen_catalog.py"])
    run("loadout  (DB -> .claude/loadout/index.json)", [PY, "scripts/gen_loadout.py"])

    # 4. shared readout/index/reports — only invoke when this DB has a profile in shared/readout_profiles.py
    if os.path.basename(DB) in PROFILES:
        run("readouts (DB -> readout/readout-*.html)", [PY, "../shared/gen_readout.py"])
        run("index    (DB -> readout/index.{html,md,json})", [PY, "../shared/gen_index.py"])
        run("reports  (DB -> readout/waves+verification.{html,md})", [PY, "../shared/gen_reports.py"])

    # 5. root routers (skipped when orchestrated by root regen.py)
    if not skip_root:
        run("root     (-> ../.claude/loadout/index.json)", [PY, "../shared/gen_root_loadout.py"])
        run("root idx (-> ../index.{html,md,json})", [PY, "../shared/gen_root_index.py"])

    # 6. validate loadout index(es) (ai-loadout is a global CLI; best-effort)
    al = shutil.which("ai-loadout")
    print("\n› validate (ai-loadout)")
    if al:
        idxs = [".claude/loadout/index.json"] if skip_root else [".claude/loadout/index.json", "../.claude/loadout/index.json"]
        for idx in idxs:
            subprocess.run([al, "validate", idx], env=ENV)
    else:
        print("  (ai-loadout not on PATH — skipping validate; run it manually)")

    # 7. final end-state guard: meta.latest_wave MUST equal MAX(waves.wave_number) (only meaningful once loaded)
    if waves:
        print("\n› verify   (meta.latest_wave == MAX(waves.wave_number))")
        con = sqlite3.connect(DB)
        try:
            verify_meta(con.cursor())
        except MetaDriftError as e:
            con.close()
            sys.exit(f"✗ FAILED at: meta drift verify — {e}")
        finally:
            con.close()
        print("  ok")

    print("\n✓ regen complete — artifacts rebuilt from rust.db")


if __name__ == "__main__":
    main()
