#!/usr/bin/env python3
"""gen_root_index.py (shared) — the MONOREPO front door for readouts, designed agent-first.

Parallel to gen_root_loadout.py: that emits the root ai-loadout index (routes a task to the right KB);
this emits the root READOUT — readouts/index.{html,md,json} — the agent-first home that links each KB's
own front door (<kb>/readout/index.html) with its stamp stats (domains / entries / verified / waves).
"""
import datetime
import glob
import json
import os
import sqlite3
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)
from html_shell import esc, logo_data_uri, render_page, render_table_header  # noqa: E402
from readout_profiles import PROFILES  # noqa: E402

ROOT = os.path.dirname(SCRIPT_DIR)  # shared/ -> readouts/
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

MONOREPO_WHAT = (
    "A monorepo of verified, ai-loadout-routed SQLite knowledge bases for the studio. Each KB grows in "
    "waves of parallel research cross-checked by an adversarial retrieval verifier — full per-wave "
    "provenance, every fact flagged verified, two-level progressive-disclosure routing so an agent reads "
    "only the slice it needs, never the whole corpus."
)


def clip(s, n=118):
    s = "" if s is None else str(s)
    if len(s) <= n:
        return s
    return s[:n].rsplit(" ", 1)[0].rstrip(" ,;:—-/") + "…"


def pick_db(kb_dir):
    """The KB's real DB — the largest file that actually holds tables."""
    best = None
    for path in sorted(glob.glob(os.path.join(kb_dir, "*.db"))):
        if os.path.getsize(path) == 0:
            continue
        try:
            con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
            try:
                n = con.execute("SELECT COUNT(*) FROM sqlite_master WHERE type='table'").fetchone()[0]
            finally:
                con.close()
        except Exception:
            continue
        if n and (best is None or os.path.getsize(path) > os.path.getsize(best)):
            best = path
    return best


def _front_door(name, kb_dir):
    """Links to the KB's readout, or to the folder when it has no readout profile."""
    have = os.path.isfile(os.path.join(kb_dir, "readout", "index.html"))
    if have:
        return dict(
            index_html=f"{name}/readout/index.html",
            index_md=f"{name}/readout/index.md",
            index_json=f"{name}/readout/index.json",
        )
    return dict(
        index_html=f"{name}/",
        index_md=f"{name}/catalog/README.md",
        index_json=f"{name}/.claude/loadout/index.json",
    )


def kb_stats(name, kb_dir):
    """One KB's front-door stats — counts FRESH from its DB, copy from its profile (fallback: readout/index.json)."""
    db_path = pick_db(kb_dir)
    if not db_path:
        return None
    db_name = os.path.basename(db_path)
    prof = PROFILES.get(db_name) or {}
    side = {}
    sidecar = os.path.join(kb_dir, "readout", "index.json")
    if os.path.exists(sidecar):
        try:
            with open(sidecar, encoding="utf-8") as fh:
                side = json.load(fh)
        except Exception:
            side = {}
    noun = prof.get("noun") or side.get("noun") or "entries"
    what = prof.get("what") or side.get("what") or ""
    axis = prof.get("axis") or side.get("decisive_axis") or ""
    kb_label = prof.get("kb") or name
    T = prof.get("table")

    waves = entries = verified = sources = domains = 0
    try:
        con = sqlite3.connect(db_path)
        try:
            cur = con.cursor()
            if not T:
                for cand in ("engines", "models", "techniques", "recipes", "findings", "capabilities"):
                    try:
                        cur.execute(f"SELECT 1 FROM {cand} LIMIT 1")
                        T = cand
                        break
                    except Exception:
                        pass
            if T:
                entries = cur.execute(f"SELECT count(*) FROM {T}").fetchone()[0]
                verified = cur.execute(f"SELECT count(*) FROM {T} WHERE verified=1").fetchone()[0]
                domains = cur.execute(f"SELECT count(DISTINCT category_id) FROM {T}").fetchone()[0]
            try:
                waves = cur.execute("SELECT count(*) FROM waves").fetchone()[0]
            except Exception:
                pass
            for tbl in ("sources", "finding_sources"):
                try:
                    sources = cur.execute(f"SELECT count(*) FROM {tbl}").fetchone()[0]
                    break
                except Exception:
                    continue
        finally:
            con.close()
    except Exception:
        tot = side.get("totals", {})
        entries = tot.get(noun) or tot.get("engines") or tot.get("models") or 0
        verified = tot.get("verified", 0)
        sources = tot.get("sources", 0)
        domains = tot.get("domains", 0)
        waves = side.get("waves", 0)

    return dict(
        name=name,
        kb=kb_label,
        noun=noun,
        what=what,
        axis=axis,
        domains=domains,
        entries=entries,
        verified=verified,
        sources=sources,
        waves=waves,
        fts=f"{T}_fts" if T else None,
        db=f"{name}/{db_name}",
        **_front_door(name, kb_dir),
    )


def main():
    kbs = []
    for name in sorted(os.listdir(ROOT)):
        kb_dir = os.path.join(ROOT, name)
        if not os.path.isdir(kb_dir) or name.startswith(".") or name == "shared":
            continue
        if not os.path.exists(os.path.join(kb_dir, ".claude", "loadout", "index.json")):
            continue
        s = kb_stats(name, kb_dir)
        if s:
            kbs.append(s)
    generated = datetime.date.today().isoformat()
    totals = dict(
        knowledge_bases=len(kbs),
        entries=sum(k["entries"] for k in kbs),
        verified=sum(k["verified"] for k in kbs),
        sources=sum(k["sources"] for k in kbs),
        domains=sum(k["domains"] for k in kbs),
        waves=sum(k["waves"] for k in kbs),
    )
    index = dict(
        what=MONOREPO_WHAT,
        generated=generated,
        totals=totals,
        knowledge_bases=kbs,
        route=dict(
            loadout="ai-loadout resolve --project .",
            root_loadout=".claude/loadout/index.json",
            per_kb="<kb>/readout/index.{html,md,json}",
        ),
    )

    with open(os.path.join(ROOT, "index.json"), "w", encoding="utf-8") as fh:
        fh.write(json.dumps(index, ensure_ascii=False, indent=2))

    md = [
        "# readouts\n",
        f"> {MONOREPO_WHAT}\n>\n> **{totals['knowledge_bases']} knowledge bases · {totals['entries']} entries · "
        f"{totals['verified']} verified · {totals['domains']} domains · {totals['waves']} waves · "
        f"generated {generated}.**\n",
        "## Knowledge bases\n",
        "| Knowledge base | What | Domains | Entries | Verified | Waves | Front door |",
        "|---|---|--:|--:|--:|--:|---|",
    ]
    for k in kbs:
        md.append(
            f"| [{k['kb']}]({k['index_html']}) | {k['what']} | {k['domains']} | {k['entries']} {k['noun']} | "
            f"{k['verified']}/{k['entries']} | {k['waves']} | [index.md]({k['index_md']}) · "
            f"[json]({k['index_json']}) |"
        )
    md.append("\n## For agents\n")
    md.append(
        "- **Route to the right KB:** `ai-loadout resolve --project .` — the root loadout picks "
        "the KB, then the KB's own loadout picks the domain slice (two-level progressive disclosure; the corpus "
        "is never dumped whole)."
    )
    md.append(
        "- **Each KB's front door:** `<kb>/readout/index.md` (text map) · `index.json` (programmatic) · "
        "`index.html` (branded landing)."
    )
    md.append("- **Query a KB directly** — open its SQLite DB (views `v_recommended`, `v_best_for`; FTS `<table>_fts`):")
    for k in kbs:
        md.append(f"  - `{k['db']}` — FTS `{k['fts']}`")
    md.append("- **Programmatic monorepo map:** `index.json` (the data backing this page).\n")
    md.append("## How each KB decides\n")
    for k in kbs:
        md.append(f"- **{k['kb']}** — decisive axis: {k['axis']}")
    md.append("\n## Provenance\n")
    md.append(
        f"Every fact in every KB carries a **wave id** and a **verified** flag. Sources are retrieval-checked "
        f"against the live page; some waves add a cross-family seat, and each wave's own receipt says "
        f"which — see `waves.verifier_note`. Family-different verification across every wave is the "
        f"planned upgrade, not the current state. {totals['waves']} research waves "
        f"across {totals['knowledge_bases']} knowledge bases; {totals['verified']}/{totals['entries']} entries "
        f"verified.\n"
    )
    with open(os.path.join(ROOT, "index.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(md))

    rows = "".join(
        f'<tr><td><a href="{esc(k["index_html"])}" title="{esc(k["axis"])}">{esc(k["kb"])}</a>'
        f'<div class="d">{esc(clip(k["what"]))}</div></td>'
        f'<td class="n">{esc(k["domains"])}</td>'
        f'<td class="n">{esc(k["entries"])}<div class="d" style="text-align:right">{esc(k["noun"])}</div></td>'
        f'<td class="n"><span class="v">{esc(k["verified"])}</span>/{esc(k["entries"])}</td>'
        f'<td class="n">{esc(k["waves"])}</td>'
        f'<td><a class="go" href="{esc(k["index_html"])}">open <span class="sr-only">{esc(k["kb"])}</span><span aria-hidden="true">↗</span></a></td></tr>'
        for k in kbs
    )
    axes = "".join(f'<li><b>{esc(k["kb"])}</b> — {esc(k["axis"])}</li>' for k in kbs)
    payload = json.dumps(index, ensure_ascii=False).replace("</", "<\\/")
    thead = render_table_header([
        {"label": "Knowledge base"},
        {"label": "Domains", "align": "right"},
        {"label": "Entries", "align": "right"},
        {"label": "Verified", "align": "right"},
        {"label": "Waves", "align": "right"},
        {"label": "Actions", "sr_only": True},
    ])
    main_html = (
        '<div class="eyebrow">monorepo</div>\n'
        "<h1>Knowledge bases</h1>\n"
        f'<p class="what">{esc(MONOREPO_WHAT)}</p>\n'
        f'<div class="stamps"><span class="stamp">knowledge bases <b>{esc(totals["knowledge_bases"])}</b></span>'
        f'<span class="stamp">entries <b>{esc(totals["entries"])}</b></span>'
        f'<span class="stamp">verified <span class="v">{esc(totals["verified"])}</span></span>'
        f'<span class="stamp">domains <b>{esc(totals["domains"])}</b></span>'
        f'<span class="stamp">waves <b>{esc(totals["waves"])}</b></span>'
        f'<span class="stamp">generated <b>{esc(generated)}</b></span></div>\n'
        '<div class="agent">▣ <b>For agents:</b> this is the monorepo front door. The machine-readable map is the '
        "<code>#readouts-root</code> JSON island at the foot of this page; a plain-text version is "
        '<a href="index.md"><code>index.md</code></a>. Route a task with <code>ai-loadout resolve --project .</code> '
        "— the root loadout picks the KB, then each KB's own loadout picks the domain. Per-KB front doors: "
        "<code>&lt;kb&gt;/readout/index.md</code>.</div>\n"
        "<h2>Knowledge bases</h2>\n"
        f"<table>{thead}<tbody>{rows}</tbody></table>\n"
        '<h2>How each KB decides <span style="color:var(--faint);text-transform:none;letter-spacing:0;font-weight:400">'
        "— the decisive axis per knowledge base</span></h2>\n"
        f'<ul class="axes">{axes}</ul>'
    )
    footer_html = (
        '<div class="prov"><span class="sweep"></span><span>Every fact in every KB carries a <b>wave id</b> and a '
        "<b>verified</b> flag; sources retrieval-checked against the live page. Cross-family seats are per-wave — "
        "see each wave's receipt.</span></div>"
        f'<div>readouts · {esc(totals["knowledge_bases"])} knowledge bases · {esc(totals["entries"])} entries '
        f'({esc(totals["verified"])} verified) · {esc(totals["domains"])} domains · {esc(totals["waves"])} waves · '
        f"generated {esc(generated)} · one map, three views: index.html · index.md · index.json.</div>"
    )
    html = render_page(
        title="readouts — knowledge bases",
        css=ROOT_CSS,
        logo=logo_data_uri(h=80),
        main_html=main_html,
        footer_html=footer_html,
        brand_href="index.html",
        brand_current=True,
        nav_label="Site navigation",
        wrap_max_width=980,
        body_suffix=f'<script id="readouts-root" type="application/json">{payload}</script>\n',
    )
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(html)

    print(
        f"root index: {len(kbs)} KB(s), {totals['entries']} entries ({totals['verified']} verified), "
        f"{totals['domains']} domains, {totals['waves']} waves -> index.{{html,md,json}}"
    )


ROOT_CSS = """.eyebrow{font:700 11px var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin:22px 0 4px}
h1{font-size:30px;font-weight:750;letter-spacing:-.02em;margin:0 0 6px;background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
.what{color:var(--muted);font-size:15px;max-width:760px;margin-bottom:14px}
.stamps{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:22px}.stamp{font:600 11px var(--mono);padding:6px 9px;border-radius:7px;background:var(--panel);border:1px solid var(--border);color:var(--muted)}.stamp b{color:var(--fg)}.stamp .v{color:var(--ok)}
.agent{border:1px solid var(--border);border-left:3px solid var(--accent);background:var(--panel2);border-radius:8px;padding:13px 15px;margin-bottom:24px;font-size:13.5px;color:var(--muted)}
.agent b{color:var(--fg)}.agent code{font:600 12px var(--mono);color:var(--sky);background:var(--sky-bg);padding:1px 6px;border-radius:5px}
h2{font-size:13px;letter-spacing:.07em;text-transform:uppercase;color:var(--muted);margin:26px 0 12px;display:flex;align-items:center;gap:10px}h2::after{content:"";flex:1;height:1px;background:var(--border)}
table{width:100%;border-collapse:collapse}th{text-align:left;font:700 11px var(--sans);letter-spacing:.05em;text-transform:uppercase;color:var(--muted);padding:9px 12px;border-bottom:1px solid var(--border)}
td{padding:13px 12px;border-bottom:1px solid var(--border);font-size:14px;vertical-align:top}td.n{font:700 13px var(--mono);text-align:right;color:var(--fg)}td .v{color:var(--ok)}td .d{color:var(--faint);font-size:12px;margin-top:3px;font-family:var(--sans);font-weight:400}.go{font:700 12px var(--sans);white-space:nowrap}
ul.axes{list-style:none}ul.axes li{font-size:13.5px;padding:9px 0;border-bottom:1px solid var(--border);color:var(--muted)}ul.axes li:last-child{border-bottom:0}ul.axes b{color:var(--fg);font:700 12px var(--mono)}"""


if __name__ == "__main__":
    main()
