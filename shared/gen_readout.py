#!/usr/bin/env python3
"""gen_readout.py (shared) — engines.db OR models.db -> standalone, brand-correct, JSON-driven catalog readouts.

Profile-driven (readout_profiles.detect picks the KB by the DB in cwd). Run FROM a KB directory; writes
to <kb>/readout/readout-<domain>.html, reading the shared template + logo from this script's dir.

Usage (from a KB dir):  python ../shared/gen_readout.py            -> all domains
                        python ../shared/gen_readout.py <domain>   -> one domain
"""
from collections import defaultdict
import datetime
import json
import os
from pathlib import Path
import sqlite3
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)
from html_safe import esc, render_template  # noqa: E402
from readout_logo import logo_data_uri  # noqa: E402
from readout_profiles import detect  # noqa: E402
from safe_paths import safe_output_path, validate_slug  # noqa: E402

TEMPLATE = os.path.join(SCRIPT_DIR, "readout", "readout_template.html")
TOKENS = os.path.join(SCRIPT_DIR, "readout_tokens.css")
STATUS_ORDER = {"recommended": 0, "runner-up": 1, "situational": 2, "legacy": 3, "avoid": 4}


def require_template():
    if not os.path.isfile(TEMPLATE):
        sys.exit(f"missing readout template: {TEMPLATE}")


def _load_tokens_css() -> str:
    with open(TOKENS, encoding="utf-8") as fh:
        return fh.read().strip()


def _fetch_globals(c, T):
    waves = c.execute("SELECT count(*) FROM waves").fetchone()[0]
    tot, totv = c.execute(
        f"SELECT count(*), COALESCE(SUM(CASE WHEN verified=1 THEN 1 ELSE 0 END), 0) FROM {T}"
    ).fetchone()
    return waves, tot, totv


def _render_domain(cat, raw_items, purposes_by_item, sources_by_item, waves, tot, totv, prof, template_html, tokens_css, logo_uri, gen):
    items = []
    for e in raw_items:
        x = dict(e)
        eid = e["id"]
        x["best_for"] = purposes_by_item.get(eid, [])
        x["sources"] = sources_by_item.get(eid, [])
        items.append(x)
    items.sort(
        key=lambda x: (
            STATUS_ORDER.get(x["status"], 9),
            x["download_priority"] if x["download_priority"] is not None else 999,
            (x["name"] or "").lower(),
        )
    )
    for i, x in enumerate(items, 1):
        x["rank"] = i
    data = dict(
        readout_type="catalog",
        kb=prof["kb"],
        noun=prof["noun"],
        waves=waves,
        generated=gen,
        domain=dict(slug=cat["slug"], name=cat["name"], description=cat["description"] or ""),
        totals=dict(items=tot, verified=totv),
        columns=prof["columns"],
        detail_spec=prof["detail_spec"],
        items=items,
    )
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    html = render_template(
        template_html,
        {
            "__TOKENS_CSS__": tokens_css,
            "__DOMAIN_NAME__": esc(cat["name"]),
            "__DOMAIN_DESC__": esc(cat["description"] or ""),
            "__KB_NAME__": esc(prof["kb"]),
            "__KB_WAVES__": esc(waves),
            "__GENERATED__": esc(gen),
            "__LOGO_URI__": esc(logo_uri),
            "__READOUT_DATA__": payload,
        },
    )
    os.makedirs("readout", exist_ok=True)
    out = safe_output_path(Path("readout"), cat["slug"], "readout-{slug}.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(html)
    print(
        f"  readout/{out.name}  ({round(len(html.encode())/1024,1)} KB, {len(items)} {prof['noun']}, "
        f"{sum(1 for x in items if x['verified'])} verified, {sum(len(x['sources']) for x in items)} sources)"
    )


def build_one(domain, db_path, prof, logo_uri=None):
    require_template()
    validate_slug(domain)
    T, FK = prof["table"], prof["fk"]
    PT = FK.replace("_id", "_purposes")
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    try:
        c = db.cursor()
        cat = c.execute("SELECT * FROM categories WHERE slug=?", (domain,)).fetchone()
        if not cat:
            sys.exit(f"unknown domain '{domain}' in {prof['kb']}")
        waves, tot, totv = _fetch_globals(c, T)
        raw_items = c.execute(f"SELECT * FROM {T} WHERE category_id=?", (cat["id"],)).fetchall()
        purposes_by_item = defaultdict(list)
        for p in c.execute(
            f"""SELECT ep.{FK} AS _fk, pu.name, ep.rank, ep.fitness, ep.note
            FROM {PT} ep
            JOIN purposes pu ON pu.id=ep.purpose_id
            JOIN {T} e ON e.id=ep.{FK}
            WHERE e.category_id=?
            ORDER BY (ep.rank IS NULL), ep.rank, ep.fitness DESC, ep.purpose_id""",
            (cat["id"],),
        ):
            purposes_by_item[p["_fk"]].append(
                dict(purpose=p["name"], rank=p["rank"], fitness=p["fitness"], note=p["note"])
            )
        sources_by_item = defaultdict(list)
        for s in c.execute(
            f"""SELECT s.{FK} AS _fk, s.kind, s.title, s.url, s.claim, s.verified, s.finding_supported
            FROM sources s
            JOIN {T} e ON e.id=s.{FK}
            WHERE e.category_id=?
            ORDER BY (s.verified IS NULL), s.verified DESC, s.rowid""",
            (cat["id"],),
        ):
            sources_by_item[s["_fk"]].append(
                dict(
                    kind=s["kind"],
                    title=s["title"],
                    url=s["url"],
                    claim=s["claim"],
                    verified=s["verified"],
                    finding_supported=s["finding_supported"],
                )
            )
    finally:
        db.close()
    with open(TEMPLATE, encoding="utf-8") as fh:
        template_html = fh.read()
    tokens_css = _load_tokens_css()
    if logo_uri is None:
        logo_uri = logo_data_uri(h=84)
    _render_domain(
        cat,
        raw_items,
        purposes_by_item,
        sources_by_item,
        waves,
        tot,
        totv,
        prof,
        template_html,
        tokens_css,
        logo_uri,
        datetime.date.today().isoformat(),
    )


def build_all(db_path, prof, logo_uri=None):
    require_template()
    T, FK = prof["table"], prof["fk"]
    PT = FK.replace("_id", "_purposes")
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    try:
        c = db.cursor()
        waves, tot, totv = _fetch_globals(c, T)
        cats = c.execute("SELECT * FROM categories ORDER BY sort").fetchall()
        items_by_cat = defaultdict(list)
        for e in c.execute(f"SELECT * FROM {T}"):
            items_by_cat[e["category_id"]].append(e)
        active_cats = [cat for cat in cats if items_by_cat.get(cat["id"])]
        purposes_by_item = defaultdict(list)
        for p in c.execute(
            f"""SELECT ep.{FK} AS _fk, pu.name, ep.rank, ep.fitness, ep.note
            FROM {PT} ep
            JOIN purposes pu ON pu.id=ep.purpose_id
            ORDER BY (ep.rank IS NULL), ep.rank, ep.fitness DESC, ep.purpose_id"""
        ):
            purposes_by_item[p["_fk"]].append(
                dict(purpose=p["name"], rank=p["rank"], fitness=p["fitness"], note=p["note"])
            )
        sources_by_item = defaultdict(list)
        for s in c.execute(
            f"""SELECT {FK} AS _fk, kind, title, url, claim, verified, finding_supported
            FROM sources
            ORDER BY (verified IS NULL), verified DESC, rowid"""
        ):
            sources_by_item[s["_fk"]].append(
                dict(
                    kind=s["kind"],
                    title=s["title"],
                    url=s["url"],
                    claim=s["claim"],
                    verified=s["verified"],
                    finding_supported=s["finding_supported"],
                )
            )
    finally:
        db.close()
    with open(TEMPLATE, encoding="utf-8") as fh:
        template_html = fh.read()
    tokens_css = _load_tokens_css()
    if logo_uri is None:
        logo_uri = logo_data_uri(h=84)
    gen = datetime.date.today().isoformat()
    print(f"[{prof['kb']}] {len(active_cats)} domain readout(s) from {db_path}:")
    for cat in active_cats:
        _render_domain(
            cat,
            items_by_cat[cat["id"]],
            purposes_by_item,
            sources_by_item,
            waves,
            tot,
            totv,
            prof,
            template_html,
            tokens_css,
            logo_uri,
            gen,
        )


def all_domains(db_path, prof):
    db = sqlite3.connect(db_path)
    try:
        doms = [
            r[0]
            for r in db.execute(
                f"SELECT c.slug FROM categories c WHERE EXISTS(SELECT 1 FROM {prof['table']} e WHERE e.category_id=c.id) ORDER BY c.sort"
            )
        ]
    finally:
        db.close()
    return doms


def main():
    require_template()
    db_path, prof = detect()
    arg = sys.argv[1] if len(sys.argv) > 1 else "all"
    if arg == "all":
        build_all(db_path, prof)
    else:
        print(f"[{prof['kb']}] 1 domain readout(s) from {db_path}:")
        build_one(arg, db_path, prof)


if __name__ == "__main__":
    main()
