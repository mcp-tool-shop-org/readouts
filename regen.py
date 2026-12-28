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
import subprocess, sys, os, shutil
try:  # py3.14 parent console is cp1252; keep our prints UTF-8 and ordered vs subprocess output
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)
except Exception:
    pass
ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)
PY = sys.executable
ENV = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8")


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


def main():
    kbs = discover_kbs(ROOT)
    for kb in kbs:
        run(f"KB: {kb}", [PY, os.path.join(ROOT, kb, "scripts", "regen.py")])
    # each KB's regen already refreshes these; re-run once at the end so the result is order-independent + reconciled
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
    main()
