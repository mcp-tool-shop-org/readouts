#!/usr/bin/env python3
"""Ingest vocology-knowledge research-raw.json into findings.db.

research-raw.json shape:
{
  "wave": <int>, "date": "YYYY-MM-DD", "title": "...", "domain_scope": "...",
  "agent_count": <int>, "verifier_note": "...",
  "lanes": [{
    "laneSlug": "<categories.slug>", "title": "...",
    "findings": [{
      n, authors, year, title, id, url, finding, implication
    }]
  }]
}

Verified=1 only for identifiers listed as abstract-supported accept in
waves/wave-01-foundation/verification.md (nine accepts). Default unverified.

Idempotent per wave_number. UTF-8 required on Windows.
"""
import json
import os
import re
import sqlite3
import sys

from refresh_meta import set_meta_currency

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
_SHARED = os.path.join(os.path.dirname(ROOT), "shared")
if _SHARED not in sys.path:
    sys.path.insert(0, _SHARED)
from safe_paths import validate_slug
DB = os.path.join(ROOT, "findings.db")
SCHEMA = os.path.join(ROOT, "schema.sql")

# One definition of `verified`, shared by every KB — see shared/verdicts.py.
sys.path.insert(0, os.path.join(os.path.dirname(ROOT), "shared"))
from slugs import WaveSlugTracker, merge_verification, source_exists  # noqa: E402
from verdicts import Verdicts, note_with_corrections  # noqa: E402


def slugify(s):
    s = (s or "").strip().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s or "x"


def main(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if "lanes" not in data and isinstance(data.get("result"), dict):
        data = data["result"]
    wave_no = int(data.get("wave", 1))
    date = data.get("date", "")
    title = data.get("title") or f"Wave {wave_no}"
    lanes = data.get("lanes", [])

    con = sqlite3.connect(DB)
    con.execute("PRAGMA foreign_keys=ON")
    with open(SCHEMA, "r", encoding="utf-8") as f:
        con.executescript(f.read())
    cur = con.cursor()
    VERD = Verdicts(ROOT)

    wave_dir = os.path.dirname(os.path.abspath(path))
    dispatch_path = (
        f"waves/{os.path.basename(wave_dir)}/dispatch.md"
        if os.path.isfile(os.path.join(wave_dir, "dispatch.md"))
        else None
    )
    row = cur.execute("SELECT id FROM waves WHERE wave_number=?", (wave_no,)).fetchone()
    if row:
        wave_id = row[0]
        cur.execute("DELETE FROM finding_sources WHERE wave_id=?", (wave_id,))
        cur.execute("DELETE FROM findings WHERE wave_id=?", (wave_id,))
        cur.execute(
            "UPDATE waves SET title=?, dispatched_date=?, domain_scope=?, agent_count=?, "
            "verifier_note=?, status='synthesized', dispatch_path=? WHERE id=?",
            (title, date, data.get("domain_scope"), data.get("agent_count"),
             data.get("verifier_note"), dispatch_path, wave_id))
    else:
        cur.execute(
            """INSERT INTO waves(wave_number,title,dispatched_date,domain_scope,agent_count,
               verifier_note,status,dispatch_path)
               VALUES(?,?,?,?,?,?,?,?)""",
            (wave_no, title, date, data.get("domain_scope"),
             data.get("agent_count") or len(lanes), data.get("verifier_note"),
             "synthesized", dispatch_path))
        wave_id = cur.lastrowid

    cat = {s: i for s, i in cur.execute("SELECT slug,id FROM categories")}
    n_find = n_src = n_ver = 0
    slugs = WaveSlugTracker(wave_no)

    for lane in lanes:
        lslug = lane.get("laneSlug") or lane.get("slug")
        if lslug is not None:
            validate_slug(lslug)
        category_id = cat.get(lslug)
        if category_id is None and lslug:
            cur.execute(
                "INSERT OR IGNORE INTO categories(slug,name,description,sort) VALUES(?,?,?,?)",
                (lslug, lane.get("title") or lslug.replace("-", " ").title(),
                 "auto-created from wave lane", 99))
            category_id = cur.execute(
                "SELECT id FROM categories WHERE slug=?", (lslug,)).fetchone()[0]
            cat[lslug] = category_id

        VERD.use_lane(lane)
        for fnd in (lane.get("findings") or []):
            name = fnd.get("title") or f"finding-{fnd.get('n')}"
            fslug = slugify(fnd.get("slug")) if fnd.get("slug") else slugify(f"{fnd.get('n')}-{name}")[:80]
            existing = slugs.resolve(cur, "findings", fslug)
            cid = fnd.get("id") or ""
            claim = fnd.get("finding")
            authors = fnd.get("authors")
            year = str(fnd.get("year") or "")

            # The verdict ledger (verification/verdicts.json) is the source of truth
            # for `verified`, resolved through shared/verdicts.py on the canonical slug.
            verified, status, vnote, corr = VERD.for_entry(fslug, name)
            vd = VERD.ledger.get(fslug)
            verdict_word = (vd or {}).get("verdict")
            evidence_url = (vd or {}).get("evidence_url")
            if corr:
                authors = corr.get("authors", authors)
                year = str(corr.get("year", year) or "")
                cid = corr.get("citation_id", cid)
                claim = corr.get("claim", claim)
            vnote = note_with_corrections(vnote, corr)

            verified, status, vnote = merge_verification(
                existing, verified, status, vnote, has_external_verdict=bool(vd)
            )
            if existing is not None:
                finding_id = existing["id"]
                cur.execute(
                    """UPDATE findings SET name=?, category_id=?, kind=?, claim=?, detail=?,
                       design_implication=?, citation_id=?, authors=?, year=?, status=?,
                       verified=?, verify_note=?, created_date=?
                       WHERE id=?""",
                    (name, category_id, "paper", claim, None,
                     fnd.get("implication"), cid, authors,
                     year, status, verified, vnote, date, finding_id))
            else:
                cur.execute(
                    """INSERT INTO findings(slug,name,category_id,kind,claim,detail,design_implication,
                       citation_id,authors,year,status,verified,verify_note,wave_id,created_date)
                       VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (fslug, name, category_id, "paper", claim, None,
                     fnd.get("implication"), cid, authors,
                     year, status, verified, vnote, wave_id, date))
                finding_id = cur.lastrowid
            n_find += 1
            n_ver += verified

            url = fnd.get("url")
            if url and not (existing is not None and source_exists(cur, "finding_sources", "finding_id", finding_id, url)):
                src_ev = fnd.get("exists_verified")
                exists_verified = (1 if src_ev else 0) if src_ev is not None else None
                cur.execute(
                    """INSERT INTO finding_sources(finding_id,title,authors,year,identifier,url,claim,
                       exists_verified,finding_supported,verifier_note,wave_id)
                       VALUES(?,?,?,?,?,?,?,?,?,?,?)""",
                    (finding_id, fnd.get("title"), authors,
                     year, cid, url, claim,
                     # NULL unless an explicit per-source verification field is present;
                     # deriving exists_verified from the parent finding's verdict_word
                     # mirrored findings.verified instead of recording an independent check.
                     exists_verified,
                     {"confirmed": "SUPPORTED", "corrected": "SUPPORTED",
                      "refuted": "NOT_SUPPORTED",
                      "unfindable": "CANT_TELL"}.get(verdict_word),
                     f"{vnote} [evidence: {evidence_url}]" if evidence_url else vnote,
                     wave_id))
                n_src += 1

    cur.execute("DELETE FROM findings_fts")
    cur.execute(
        """INSERT INTO findings_fts(rowid,slug,name,claim,detail,design_implication,category)
           SELECT f.id, f.slug, f.name, COALESCE(f.claim,''), COALESCE(f.detail,''),
                  COALESCE(f.design_implication,''),
                  COALESCE((SELECT name FROM categories c WHERE c.id=f.category_id),'')
           FROM findings f""")

    for k, vv in {
        "kb_name": "vocology-knowledge",
        "scope": "Sung-voice craft for score-lock SVS vs song generators; not a models table.",
        "noun": "findings",
        "decisive_axis": "score-lock",
    }.items():
        cur.execute("INSERT OR REPLACE INTO meta(key,value) VALUES(?,?)", (k, vv))
    set_meta_currency(cur)

    con.commit()
    print(f"wave {wave_no}: {n_find} findings, {n_src} sources, {n_ver} verified.")
    for r in cur.execute(
        """SELECT c.name, COUNT(*), COALESCE(SUM(f.verified),0)
           FROM findings f JOIN categories c ON c.id=f.category_id
           WHERE f.wave_id=? GROUP BY c.name ORDER BY c.sort""", (wave_id,)):
        print(f"  {r[0]:40s} {r[1]:2d} findings  ({r[2]} verified)")
    con.close()


if __name__ == "__main__":
    p = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        ROOT, "waves", "wave-01-foundation", "research-raw.json")
    if not os.path.exists(p):
        sys.exit(f"missing research-raw: {p}")
    main(p)
