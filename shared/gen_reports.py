#!/usr/bin/env python3
"""gen_reports.py (shared) — the narrative readout types: wave-dispatch + verification-receipt.

Profile-driven, generic over (waves, <item>, sources) so it serves both KBs. Run from a KB dir; writes
readout/waves.{html,md} (the research-log timeline) and readout/verification.{html,md} (the trust trail).
Both carry .md companions (agent-first) and the single-logo branded header.
"""
import datetime
import os
import re
import sqlite3
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)
from html_safe import safe_http_url  # noqa: E402
from html_shell import esc, logo_data_uri, render_page  # noqa: E402
from readout_profiles import detect  # noqa: E402


def parse_vn(vn):
    if not vn:
        return None, None
    m = re.search(r"verdict=([^|]+)", vn)
    v = m.group(1).strip() if m else None
    f = re.search(r"fixe?s?:(.*)$", vn, re.I | re.S)
    fx = f.group(1).strip() if f else None
    return v, fx


def _src_ref(s):
    """Render a non-resolving source reference safely.

    Link only validated http/https URLs with a non-empty host and no quotes,
    whitespace, or control characters; render everything else as escaped code.
    """
    u = s["url"] or ""
    label = esc((s["title"] or "").strip() or (s["subject"] or "").strip() or u)
    safe = safe_http_url(u)
    if safe:
        return f'<a href="{esc(safe)}" target="_blank" rel="noopener">{label}</a>'
    return f'{label}{" — <code>" + esc(u) + "</code>" if u else ""}'


REPORT_CSS = """.head{padding:20px 0}
.eyebrow{font:700 11px var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin:18px 0 4px}
h1{font-size:28px;font-weight:750;letter-spacing:-.02em;margin:0 0 8px;background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
.stamps{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:18px}.stamp{font:600 11px var(--mono);padding:6px 9px;border-radius:7px;background:var(--panel);border:1px solid var(--border);color:var(--muted)}.stamp b{color:var(--fg)}.stamp .v{color:var(--ok)}
h2{font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin:28px 0 12px;display:flex;align-items:center;gap:10px}h2::after{content:"";flex:1;height:1px;background:var(--border)}
.wave{border:1px solid var(--border);border-left:3px solid var(--accent);background:var(--panel);border-radius:10px;padding:16px 18px;margin-bottom:14px}
.whead{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap}.wnum{font:700 11px var(--mono);color:var(--accent);text-transform:uppercase;letter-spacing:.08em}
.wave h3{font-size:17px;font-weight:700;margin:0}.wdate{font:600 11px var(--mono);color:var(--faint);margin-left:auto}
.wmeta{font:600 11px var(--mono);color:var(--muted);margin:6px 0 10px;display:flex;gap:8px;flex-wrap:wrap}
.tag{padding:2px 7px;border:1px solid var(--border);border-radius:5px}.tag.add{color:var(--sky);border-color:var(--sky-border);background:var(--sky-bg)}
.wbody{font-size:14px;color:var(--fg)}.wbody.method{color:var(--muted);font-size:13px;margin-bottom:8px}.wbody.method b{color:var(--ok)}
.vsum{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:8px}
.metric{background:var(--panel);border:1px solid var(--border);border-radius:10px;padding:12px 16px;min-width:120px}.metric .big{font:750 24px var(--sans);color:var(--fg)}.metric .lbl{font:600 11px var(--mono);color:var(--muted);text-transform:uppercase;letter-spacing:.05em}
.metric .big.ok{color:var(--ok)}.metric .big.fix{color:var(--warn)}.metric .big.bad{color:var(--bad)}
.note{border-top:1px solid var(--border);padding:10px 0;font-size:13.5px}.note:first-child{border:0}.note b{color:var(--fg)}
.vd{font:700 10px var(--mono);text-transform:uppercase;padding:2px 7px;border-radius:5px;margin-right:8px}
.vd-confirmed{color:var(--ok);background:var(--ok-bg);border:1px solid var(--ok-border)}.vd-fix{color:var(--warn);background:var(--warn-bg);border:1px solid var(--warn-border)}.vd-no{color:var(--bad);background:var(--bad-bg);border:1px solid var(--bad-border)}
.fixtext{color:var(--muted);font-size:12.5px;margin-top:3px}
ul.plain{list-style:none}ul.plain li{padding:5px 0;font-size:13.5px;border-bottom:1px solid var(--border)}
footer{margin-top:30px}.prov{margin-bottom:0}
.lead{color:var(--muted);font-size:14.5px;max-width:680px;margin-bottom:6px}"""


def doc(title, eyebrow, body, logo, kb, waves, generated):
    header_extra = (
        f'<div class="eyebrow">{esc(eyebrow)}</div><h1>{esc(title)}</h1>'
        f'<div class="stamps"><span class="stamp">KB <b>{esc(kb)}</b></span>'
        f'<span class="stamp">waves <b>{esc(waves)}</b></span>'
        f'<span class="stamp">generated <b>{esc(generated)}</b></span></div>'
    )
    footer_html = (
        '<div class="prov"><span class="sweep"></span>'
        '<span>Every fact carries a <b>wave id</b> and a <b>verified</b> flag; '
        'sources retrieval-checked by a different-family verifier.</span></div>'
    )
    return render_page(
        title=f"readouts — {kb} · {title}",
        css=REPORT_CSS,
        logo=logo,
        main_html=body,
        footer_html=footer_html,
        brand_href="index.html",
        brand_title="all readouts",
        nav_label="Site navigation",
        header_extra=header_extra,
        wrap_max_width=900,
    )


def main():
    db_path, prof = detect()
    T, FK, kb, noun = prof["table"], prof["fk"], prof["kb"], prof["noun"]
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    try:
        c = db.cursor()
        gen = datetime.date.today().isoformat()
        logo = logo_data_uri(h=80)
        waves = c.execute("SELECT * FROM waves ORDER BY wave_number").fetchall()
        nwaves = len(waves)
        items_per = {r[0]: r[1] for r in c.execute(f"SELECT wave_id, count(*) FROM {T} GROUP BY wave_id")}
        src_per = {r[0]: r[1] for r in c.execute("SELECT wave_id, count(*) FROM sources GROUP BY wave_id")}
        has_recipes = c.execute("SELECT count(*) FROM sqlite_master WHERE type='table' AND name='config_recipes'").fetchone()[0]
        rec_per = {r[0]: r[1] for r in c.execute("SELECT wave_id, count(*) FROM config_recipes GROUP BY wave_id")} if has_recipes else {}
        os.makedirs("readout", exist_ok=True)

        # ---------- DISPATCH (waves) ----------
        cards, mdw = [], [
            f"# readouts — {kb} · wave dispatches\n",
            f"> The research log: how this KB was built, wave by wave. {nwaves} waves · generated {gen}.\n",
        ]
        for w in waves:
            wid, num = w["id"], w["wave_number"]
            adds = [f"+{items_per.get(wid, 0)} {noun}", f"+{src_per.get(wid, 0)} sources"] + (
                [f"+{rec_per.get(wid, 0)} recipes"] if has_recipes else []
            )
            agents = f'{w["agent_count"]} agents' if w["agent_count"] else "hands-on"
            meta = " · ".join(filter(None, [esc(w["domain_scope"]), esc(agents), esc(w["status"])]))
            meta_md = " · ".join(filter(None, [w["domain_scope"], agents, w["status"]]))
            cards.append(
                f'<article class="wave"><div class="whead"><span class="wnum">Wave {esc(num)}</span><h3>{esc(w["title"])}</h3><span class="wdate">{esc(w["dispatched_date"])}</span></div>'
                f'<div class="wmeta">{meta} <span class="tag add">{esc(" · ".join(adds))}</span></div>'
                + (f'<div class="wbody method"><b>Verifier:</b> {esc(w["verifier_note"])}</div>' if w["verifier_note"] else "")
                + (f'<div class="wbody">{esc(w["notes"])}</div>' if w["notes"] else "")
                + "</article>"
            )
            mdw.append(f"## Wave {num} — {w['title']} ({w['dispatched_date']})\n")
            mdw.append(f"_{meta_md} · {' · '.join(adds)}_\n")
            if w["verifier_note"]:
                mdw.append(f"**Verifier:** {w['verifier_note']}\n")
            if w["notes"]:
                mdw.append(f"{w['notes']}\n")
        body = '<p class="lead">The research log — each wave\'s scope, what it added, how it was verified, and the synthesis.</p>' + "".join(cards)
        with open("readout/waves.html", "w", encoding="utf-8") as fh:
            fh.write(doc("Wave dispatches", "research log", body, logo, kb, nwaves, gen))
        with open("readout/waves.md", "w", encoding="utf-8") as fh:
            fh.write("\n".join(mdw))

        # ---------- RECEIPT (verification) ----------
        tot = c.execute(f"SELECT count(*) FROM {T}").fetchone()[0]
        ver = c.execute(f"SELECT count(*) FROM {T} WHERE verified=1").fetchone()[0]
        nsrc = c.execute("SELECT count(*) FROM sources").fetchone()[0]
        src_ok = c.execute("SELECT count(*) FROM sources WHERE verified=1").fetchone()[0]
        src_unchecked = c.execute("SELECT count(*) FROM sources WHERE verified IS NULL").fetchone()[0]
        rows = c.execute(f"SELECT name, status, verified, verify_note FROM {T} ORDER BY LOWER(name)").fetchall()
        fixed, clean, unver = [], 0, []
        for r in rows:
            v, fx = parse_vn(r["verify_note"])
            if not r["verified"]:
                unver.append(r["name"])
            if v and "fix" in v.lower() and fx:
                fixed.append((r["name"], fx))
            elif v and "confirm" in v.lower():
                clean += 1
        nonresolve = c.execute("SELECT subject, title, url FROM sources WHERE verified=0 ORDER BY (title IS NULL), title").fetchall()
        nonres_n = c.execute("SELECT count(*) FROM sources WHERE verified=0").fetchone()[0]
    finally:
        db.close()

    if src_ok + nonres_n + src_unchecked != nsrc:
        raise SystemExit(
            f"::error:: source buckets do not sum: {src_ok}+{nonres_n}+"
            f"{src_unchecked} != {nsrc} — a verdict value is unaccounted for"
        )

    metrics = (
        f'<div class="metric"><div class="big ok">{esc(ver)}/{esc(tot)}</div><div class="lbl">{esc(noun)} verified</div></div>'
        f'<div class="metric"><div class="big">{esc(nsrc)}</div><div class="lbl">sources ({esc(src_ok)} resolve · {esc(src_unchecked)} unchecked)</div></div>'
        f'<div class="metric"><div class="big ok">{esc(clean)}</div><div class="lbl">confirmed clean</div></div>'
        f'<div class="metric"><div class="big fix">{esc(len(fixed))}</div><div class="lbl">confirmed w/ fixes</div></div>'
        f'<div class="metric"><div class="big bad">{esc(len(unver))}</div><div class="lbl">unverified</div></div>'
    )
    method = "".join(
        f'<div class="note"><b>Wave {esc(w["wave_number"])}</b> · {esc(w["title"])}<div class="fixtext">{esc(w["verifier_note"])}</div></div>'
        for w in waves
        if w["verifier_note"]
    )
    corr = "".join(
        f'<div class="note"><span class="vd vd-fix">confirmed w/ fixes</span><b>{esc(n)}</b><div class="fixtext">{esc(fx)}</div></div>'
        for n, fx in fixed
    ) or '<div class="note">None.</div>'
    unv = "".join(f'<li><span class="vd vd-no">unverified</span>{esc(n)}</li>' for n in unver) or "<li>None — every item verified.</li>"
    nrz = "".join(f"<li>{_src_ref(s)}</li>" for s in nonresolve) or "<li>None.</li>"
    body = (
        '<p class="lead">The trust trail: what the different-family verifier confirmed, corrected, and flagged. '
        "Verdicts are parsed from each item's verify-note; sources are checked for resolution.</p>"
        f'<div class="vsum">{metrics}</div>'
        f"<h2>Verification method, by wave</h2>{method}"
        f"<h2>Corrections — confirmed with fixes ({len(fixed)})</h2>{corr}"
        f'<h2>Unverified ({len(unver)})</h2><ul class="plain">{unv}</ul>'
        f'<h2>Sources that don\'t resolve ({len(nonresolve)})</h2><ul class="plain">{nrz}</ul>'
    )
    with open("readout/verification.html", "w", encoding="utf-8") as fh:
        fh.write(doc("Verification receipt", "trust trail", body, logo, kb, nwaves, gen))
    mdv = [
        f"# readouts — {kb} · verification receipt\n",
        f"> **{ver}/{tot} {noun} verified · {nsrc} sources ({src_ok} resolve) · {nwaves} waves · generated {gen}.**  ",
        f"> Verdicts: {clean} confirmed clean · {len(fixed)} confirmed-with-fixes · {len(unver)} unverified.\n",
        "## Verification method, by wave\n",
    ]
    mdv += [f"- **Wave {w['wave_number']}** ({w['title']}): {w['verifier_note']}" for w in waves if w["verifier_note"]]
    mdv.append(f"\n## Corrections — confirmed with fixes ({len(fixed)})\n")
    mdv += [f"- **{n}** — {fx}" for n, fx in fixed] or ["- None."]
    mdv.append(f"\n## Unverified ({len(unver)})\n")
    mdv += [f"- {n}" for n in unver] or ["- None."]
    with open("readout/verification.md", "w", encoding="utf-8") as fh:
        fh.write("\n".join(mdv))

    print(
        f"  reports [{kb}]: waves.{{html,md}} ({nwaves} waves), verification.{{html,md}} "
        f"({ver}/{tot} verified, {len(fixed)} fixes, {len(unver)} unverified)"
    )


if __name__ == "__main__":
    main()
