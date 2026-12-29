#!/usr/bin/env python3
"""gen_index.py (shared) — the readouts HOME for whichever KB is in cwd, designed agent-first.

Emits readout/index.{md,json,html} from engines.db OR models.db (profile-driven). Run after gen_readout.py.
  index.md   : clean LLM-readable text map      index.json : programmatic map
  index.html : branded landing, content in semantic markup + a JSON island (so get_page_text yields the map)
"""
import datetime
import json
import os
import sqlite3
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)
from html_safe import safe_comm_class  # noqa: E402
from html_shell import esc, logo_data_uri, render_page, render_table_header  # noqa: E402
from readout_profiles import detect  # noqa: E402


def comm_label(v):
    return {"yes": "commercial", "conditional": "conditional", "no": "non-commercial"}.get(v, "—")


def main():
    db_path, prof = detect()
    T, FK, kb, noun = prof["table"], prof["fk"], prof["kb"], prof["noun"]
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    try:
        c = db.cursor()
        waves = c.execute("SELECT count(*) FROM waves").fetchone()[0]
        tot, tot_ver = c.execute(
            f"SELECT count(*), COALESCE(SUM(CASE WHEN verified=1 THEN 1 ELSE 0 END), 0) FROM {T}"
        ).fetchone()
        tot_src = c.execute("SELECT count(*) FROM sources").fetchone()[0]
        generated = datetime.date.today().isoformat()

        cats = c.execute("SELECT * FROM categories ORDER BY sort").fetchall()
        counts = {
            r["category_id"]: (r["n"], r["ver"])
            for r in c.execute(
                f"SELECT category_id, count(*) AS n, "
                f"COALESCE(SUM(CASE WHEN verified=1 THEN 1 ELSE 0 END), 0) AS ver "
                f"FROM {T} GROUP BY category_id"
            )
        }
        top_picks = {
            r["category_id"]: dict(name=r["name"], commercial_use=r["commercial_use"])
            for r in c.execute(
                f"""SELECT category_id, name, slug, commercial_use FROM (
                    SELECT category_id, name, slug, commercial_use,
                           ROW_NUMBER() OVER (
                               PARTITION BY category_id
                               ORDER BY (status!='recommended'),(download_priority IS NULL),download_priority,LOWER(name)
                           ) AS rn
                    FROM {T}
                ) WHERE rn = 1"""
            )
        }

        domains = []
        for cat in cats:
            n, ver = counts.get(cat["id"], (0, 0))
            if not n:
                continue
            domains.append(
                dict(
                    slug=cat["slug"],
                    name=cat["name"],
                    description=cat["description"] or "",
                    count=n,
                    verified=ver,
                    top_pick=top_picks.get(cat["id"]),
                    readout=f"readout-{cat['slug']}.html",
                )
            )

        shortlist = [
            dict(name=r["name"], domain=r["cat"], commercial_use=r["commercial_use"])
            for r in c.execute(
                f"""SELECT e.name, e.commercial_use, ct.name cat FROM {T} e JOIN categories ct ON ct.id=e.category_id
                    WHERE e.status='recommended' ORDER BY (e.download_priority IS NULL), e.download_priority, LOWER(e.name) LIMIT 18"""
            )
        ]
    finally:
        db.close()

    index = dict(
        kb=kb,
        noun=noun,
        what=prof["what"],
        decisive_axis=prof["axis"],
        waves=waves,
        generated=generated,
        totals=dict(**{noun: tot}, verified=tot_ver, sources=tot_src, domains=len(domains)),
        query=dict(
            db=f"{db_path} (views v_recommended, v_best_for; FTS {T}_fts)",
            loadout=f"ai-loadout resolve --project ./{kb}",
            per_domain="readout-<slug>.html",
        ),
        reports=dict(dispatches="waves.html", receipt="verification.html"),
        domains=domains,
        install_first=shortlist,
    )
    os.makedirs("readout", exist_ok=True)
    with open("readout/index.json", "w", encoding="utf-8") as fh:
        fh.write(json.dumps(index, ensure_ascii=False, indent=2))

    # ---- index.md ----
    md = [
        f"# readouts — {kb}\n",
        f"> {index['what']}\n>\n> **{tot} {noun} · {tot_ver} verified · {tot_src} sources · {waves} waves · generated {generated}.**  ",
        f"> Decisive axis: {index['decisive_axis']}\n",
        "## Domains\n",
        f"| Domain | {noun.capitalize()} | Verified | Top pick | License | Readout |",
        "|---|--:|--:|---|---|---|",
    ]
    for d in domains:
        tp = d["top_pick"]
        md.append(
            f"| {d['name']} | {d['count']} | {d['verified']}/{d['count']} | {tp['name'] if tp else '—'} | "
            f"{comm_label(tp['commercial_use']) if tp else '—'} | [`{d['readout']}`]({d['readout']}) |"
        )
    md.append("\n## Install-first shortlist (recommended, by KB download priority)\n")
    for i, s in enumerate(shortlist, 1):
        md.append(f"{i}. **{s['name']}** ({s['domain']}) — {comm_label(s['commercial_use'])}")
    md.append("\n## Go deeper\n")
    md.append(
        f"- **Per-domain readout:** `readout-<slug>.html` — filterable table + sources + verify trail\n"
        f"- **Wave dispatches** (research log): `waves.md` / `waves.html`\n"
        f"- **Verification receipt** (trust trail): `verification.md` / `verification.html`\n"
        f"- **Query the DB:** `{index['query']['db']}`\n- **Resolve via loadout:** `{index['query']['loadout']}`\n"
        f"- **Programmatic map:** `index.json`\n"
    )
    md.append(
        f"## Provenance\n\nEvery fact carries a **wave id** and a **verified** flag; sources are retrieval-checked "
        f"by a different-family verifier. {waves} waves; {tot_ver}/{tot} {noun} verified.\n"
    )
    with open("readout/index.md", "w", encoding="utf-8") as fh:
        fh.write("\n".join(md))

    # ---- index.html ----
    rows = "".join(
        f'<tr><td><a href="{esc(d["readout"])}">{esc(d["name"])}</a><div class="d">{esc((d["description"] or "")[:90])}</div></td>'
        f'<td class="n">{esc(d["count"])}</td><td class="n"><span class="v">{esc(d["verified"])}</span>/{esc(d["count"])}</td>'
        f'<td>{esc(d["top_pick"]["name"]) if d["top_pick"] else "—"} '
        f'<span class="chip c-{safe_comm_class(d["top_pick"]["commercial_use"]) if d["top_pick"] else ""}">'
        f'{esc(comm_label(d["top_pick"]["commercial_use"])) if d["top_pick"] else ""}</span></td>'
        f'<td><a class="go" href="{esc(d["readout"])}">open <span class="sr-only">{esc(d["name"])}</span><span aria-hidden="true">↗</span></a></td></tr>'
        for d in domains
    )
    sl = "".join(
        f'<li><b>{esc(s["name"])}</b> <span class="dm">{esc(s["domain"])}</span> '
        f'<span class="chip c-{safe_comm_class(s["commercial_use"])}">{esc(comm_label(s["commercial_use"]))}</span></li>'
        for s in shortlist
    )
    payload = json.dumps(index, ensure_ascii=False).replace("</", "<\\/")
    thead = render_table_header([
        {"label": "Domain"},
        {"label": noun, "align": "right"},
        {"label": "Verified", "align": "right"},
        {"label": "Top pick"},
        {"label": "Actions", "sr_only": True},
    ])
    main_html = (
        '<div class="eyebrow">index</div>\n'
        f'<h1>{esc(kb)}</h1>\n'
        f'<p class="what">{esc(index["what"])}</p>\n'
        f'<div class="stamps"><span class="stamp">domains <b>{esc(len(domains))}</b></span>'
        f'<span class="stamp">{esc(noun)} <b>{esc(tot)}</b></span>'
        f'<span class="stamp">verified <span class="v">{esc(tot_ver)}</span></span>'
        f'<span class="stamp">sources <b>{esc(tot_src)}</b></span>'
        f'<span class="stamp">waves <b>{esc(waves)}</b></span>'
        f'<span class="stamp">generated <b>{esc(generated)}</b></span></div>\n'
        '<div class="agent">▣ <b>For agents:</b> the full map is structured data in the <code>#readouts-index</code> '
        'JSON island at the foot of this file; a plain-text version is <a href="index.md"><code>index.md</code></a>; '
        f'query the corpus at <code>{esc(f"{T}_fts")}</code> (views <code>v_recommended</code>, <code>v_best_for</code>). '
        f'Decisive axis: {esc(index["decisive_axis"])}</div>\n'
        '<h2>Domains</h2>\n'
        f'<table>{thead}<tbody>{rows}</tbody></table>\n'
        '<h2>Install-first shortlist <span style="color:var(--faint);text-transform:none;letter-spacing:0;font-weight:400">'
        '— recommended, by KB download priority</span></h2>\n'
        f'<ol class="sl">{sl}</ol>\n'
        '<h2>More readouts</h2>\n'
        '<nav aria-label="Related readouts"><p style="font-size:14px;color:var(--muted)">'
        '<a href="waves.html">Wave dispatches</a> — the research log, wave by wave · '
        '<a href="verification.html">Verification receipt</a> — the trust trail (confirmed / corrected / flagged). '
        'Agent text: <a href="waves.md">waves.md</a>, <a href="verification.md">verification.md</a>.</p></nav>'
    )
    footer_html = (
        '<div class="prov"><span class="sweep"></span><span>Every fact carries a <b>wave id</b> and a '
        '<b>verified</b> flag; sources retrieval-checked by a different-family verifier.</span></div>'
        f'<div>{esc(kb)} · {esc(waves)} waves · {esc(tot)} {esc(noun)} ({esc(tot_ver)} verified) · generated {esc(generated)} · '
        'one map, three views: index.html · index.md · index.json.</div>'
    )
    html = render_page(
        title=f"readouts — {kb}",
        css=INDEX_CSS,
        logo=logo_data_uri(h=80),
        main_html=main_html,
        footer_html=footer_html,
        brand_href="../../index.html",
        brand_title="all knowledge bases",
        nav_label="Site navigation",
        wrap_max_width=980,
        body_suffix=f'<script id="readouts-index" type="application/json">{payload}</script>\n',
    )
    with open("readout/index.html", "w", encoding="utf-8") as fh:
        fh.write(html)
    print(f"  index.{{md,json,html}}  [{kb}]  {len(domains)} domains, {tot} {noun}, install-first {len(shortlist)}")


INDEX_CSS = """.eyebrow{font:700 11px var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin:22px 0 4px}
h1{font-size:30px;font-weight:750;letter-spacing:-.02em;margin:0 0 6px;background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
.what{color:var(--muted);font-size:15px;max-width:720px;margin-bottom:14px}
.stamps{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:22px}.stamp{font:600 11px var(--mono);padding:6px 9px;border-radius:7px;background:var(--panel);border:1px solid var(--border);color:var(--muted)}.stamp b{color:var(--fg)}.stamp .v{color:var(--ok)}
.agent{border:1px solid var(--border);border-left:3px solid var(--accent);background:var(--panel2);border-radius:8px;padding:13px 15px;margin-bottom:24px;font-size:13.5px;color:var(--muted)}
.agent b{color:var(--fg)}.agent code{font:600 12px var(--mono);color:var(--sky);background:var(--sky-bg);padding:1px 6px;border-radius:5px}
h2{font-size:13px;letter-spacing:.07em;text-transform:uppercase;color:var(--muted);margin:26px 0 12px;display:flex;align-items:center;gap:10px}h2::after{content:"";flex:1;height:1px;background:var(--border)}
table{width:100%;border-collapse:collapse}th{text-align:left;font:700 11px var(--sans);letter-spacing:.05em;text-transform:uppercase;color:var(--muted);padding:9px 12px;border-bottom:1px solid var(--border)}
td{padding:13px 12px;border-bottom:1px solid var(--border);font-size:14px;vertical-align:top}td.n{font:700 13px var(--mono);text-align:right;color:var(--fg)}td .v{color:var(--ok)}td .d{color:var(--faint);font-size:12px;margin-top:3px}.go{font:700 12px var(--sans)}
.chip{display:inline-block;font:700 10px var(--mono);padding:2px 7px;border-radius:5px;border:1px solid var(--border);vertical-align:middle}
.c-yes{color:var(--ok);border-color:var(--ok-border);background:var(--ok-bg)}.c-conditional{color:var(--cond);border-color:var(--cond-border);background:var(--cond-bg)}.c-no{color:var(--bad);border-color:var(--bad-border);background:var(--bad-bg)}
ol.sl{columns:2;column-gap:30px;list-style:decimal;padding-left:22px}ol.sl li{font-size:14px;padding:4px 0;break-inside:avoid}ol.sl .dm{color:var(--faint);font-size:12px}
@media(max-width:680px){ol.sl{columns:1}}"""


if __name__ == "__main__":
    main()
