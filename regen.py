#!/usr/bin/env python3
"""regen.py (monorepo root) — rebuild the WHOLE readouts monorepo from source.

Runs every knowledge base's own scripts/regen.py (each rebuilds its catalog + readouts + index + loadout from its
DB), then regenerates the two ROOT artifacts that span all KBs:
  index.{html,md,json}          the monorepo FRONT DOOR  (shared/gen_root_index.py)  <- agent-first home, links each KB
  .claude/loadout/index.json    the root ROUTING index   (shared/gen_root_loadout.py)
and validates the routing index. Idempotent — same DBs in, same artifacts out (modulo the generated date stamp).

Per wave you normally run just the touched KB's `python scripts/regen.py` (it already refreshes the root front door
+ root loadout as its last steps). Use THIS for a full-monorepo rebuild — after editing shared/, adding a KB, or
when you just want everything reconciled:
    python regen.py

Standards compliance (.claude/rules/workflow-standards.md), 0-3:
  PIN_PER_STEP 3 — every step is `python <pinned script>`; all outputs derive from the DBs, so the same DBs
    reproduce byte-identical artifacts (modulo the date). No hidden state.
  EXTERNAL_VERIFIER 2 — wires `ai-loadout validate` (an independent CLI) on the routing index; the front-door
    HTML is verified out-of-band by the look-at-output rule (render headless + READ the PNG), not by this script.
  ANDON_AUTHORITY 3 — any failing step halts the whole rebuild with a non-zero exit and the failing command, so a
    broken KB never silently ships a stale monorepo front door.
  NAMED_COMPENSATORS N/A — read-only over the DBs; only rewrites derived files. Undo = re-run, or `git checkout`.
  DECOMPOSE_BY_SECRETS 3 — this orchestrator knows only "run each KB's regen, then the root generators"; all
    KB-specific schema lives behind each KB's own scripts + shared/readout_profiles.py.
  UNCERTAINTY_GATED_HUMANS 3 — produces only private in-repo artifacts; the outward-facing publish step is a
    separate, human-gated decision (kickoff objective 2), never triggered here.
"""
import argparse
import concurrent.futures
import os
import shutil
import subprocess
import sys
import threading

try:  # py3.14 parent console is cp1252; keep our prints UTF-8 and ordered vs subprocess output
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)
except Exception:
    pass
ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)
PY = sys.executable
ENV = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
DEFAULT_JOBS = max(1, min(int(os.environ.get("READOUTS_JOBS") or 2), 8))


def run(label, cmd):
    print(f"\n{'=' * 66}\n# {label}\n{'=' * 66}")
    r = subprocess.run(cmd, env=ENV)
    if r.returncode != 0:
        sys.exit(f"✗ FAILED at: {label}  ({' '.join(cmd)})")


def discover_kbs(root=ROOT):
    """Return every routed *-knowledge KB directory; fail if any lacks scripts/regen.py."""
    kbs = []
    missing = []
    for d in sorted(os.listdir(root)):
        kb_dir = os.path.join(root, d)
        if not (d.endswith("-knowledge") and os.path.isdir(kb_dir)):
            continue
        # Non-KB auxiliary stores (no loadout index, catalog, or scripts) are skipped,
        # matching shared/gen_root_index.py and shared/gen_root_loadout.py.
        is_kb = (
            os.path.isfile(os.path.join(kb_dir, ".claude", "loadout", "index.json"))
            or os.path.isdir(os.path.join(kb_dir, "scripts"))
            or os.path.isdir(os.path.join(kb_dir, "catalog"))
        )
        if not is_kb:
            continue
        if not os.path.isfile(os.path.join(kb_dir, "scripts", "regen.py")):
            missing.append(d)
        else:
            kbs.append(d)
    if missing:
        sys.exit(f"✗ missing scripts/regen.py in knowledge base(s): {', '.join(missing)}")
    if not kbs:
        sys.exit("no knowledge bases found (no <kb>/scripts/regen.py)")
    return kbs


def run_kb(kb, cmd, env, stop_event):
    if stop_event.is_set():
        return None
    r = subprocess.run(
        cmd,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if r.returncode != 0:
        stop_event.set()
    return r


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Rebuild all knowledge bases and root artifacts.")
    parser.add_argument(
        "-j",
        "--jobs",
        type=int,
        default=DEFAULT_JOBS,
        help=f"Maximum concurrent knowledge base rebuilds (default: {DEFAULT_JOBS}).",
    )
    args = parser.parse_args([] if argv is None else argv)
    if args.jobs < 1:
        parser.error("--jobs must be at least 1")
    return args


def main(argv=None):
    args = parse_args(argv)
    kbs = discover_kbs(ROOT)

    child_env = dict(ENV, READOUTS_SKIP_ROOT="1")
    cmds = {kb: [PY, os.path.join(ROOT, kb, "scripts", "regen.py"), "--skip-root"] for kb in kbs}
    workers = min(args.jobs, len(kbs))
    stop_event = threading.Event()
    results = {}

    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        future_to_kb = {
            pool.submit(run_kb, kb, cmds[kb], child_env, stop_event): kb
            for kb in kbs
        }
        for fut in concurrent.futures.as_completed(future_to_kb):
            kb = future_to_kb[fut]
            res = fut.result()
            if res is not None:
                results[kb] = res
                if res.returncode != 0:
                    stop_event.set()
                    for pending in future_to_kb:
                        pending.cancel()

    failed = []
    for kb in kbs:
        res = results.get(kb)
        if res is None:
            continue
        print(f"\n{'=' * 66}\n# KB: {kb}\n{'=' * 66}")
        if res.stdout:
            sys.stdout.write(res.stdout)
            if not res.stdout.endswith("\n"):
                sys.stdout.write("\n")
        if res.returncode != 0:
            failed.append((kb, cmds[kb]))

    if failed:
        err_lines = [f"✗ FAILED at: KB: {kb}  ({' '.join(cmd)})" for kb, cmd in failed]
        sys.exit("\n".join(err_lines))

    # Run root generators strictly once after all parallel KB workers succeed
    run("root front door  (-> index.{html,md,json})", [PY, "shared/gen_root_index.py"])
    run("root loadout     (-> .claude/loadout/index.json)", [PY, "shared/gen_root_loadout.py"])
    al = shutil.which("ai-loadout")
    if al:
        run("validate root loadout (ai-loadout)", [al, "validate", ".claude/loadout/index.json"])
    else:
        print("\n› validate root loadout (ai-loadout)")
        print("  (ai-loadout not on PATH — skipping validate; run it manually)")
    print(f"\n✓ monorepo regen complete — {len(kbs)} KB(s) + root front door + root loadout, all rebuilt from the DBs")


if __name__ == "__main__":
    main(sys.argv[1:])
