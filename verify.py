#!/usr/bin/env python3
"""verify.py — the deterministic floor for readouts.

This repo had no test suite, no CI and no package manifest, which meant nothing
mechanically checked the one thing it sells: that the generated artifacts are true
about the databases. Every defect below was found by hand or by an audit agent, and
every one of them was silent — plausible output, no error, wrong facts.

Two tiers:

  FAIL  breaks a documented contract or serves wrong data. Blocks publication.
  WARN  a real defect that is known, bounded and recorded. Does not block.

    python verify.py            # run everything
    python verify.py --strict   # WARN counts as FAIL too
    python verify.py --list     # what is checked, and why each check exists
    python verify.py --json     # one JSON object per check: level, check, code, message, hint

Every FAIL and WARN carries a stable code (CODES below) and a hint naming the next step.
Exit 0 clean, 1 on FAIL (or WARN under --strict), 2 if the harness itself broke.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import urllib.parse

ROOT = os.path.dirname(os.path.abspath(__file__))
_SHARED_DIR = os.path.join(ROOT, "shared")
if _SHARED_DIR not in sys.path:
    sys.path.insert(0, _SHARED_DIR)
from sqlite_utils import quote_ident  # noqa: E402

# Entities that carry sources, per KB DB filename: (entity table, source table, fk column)
ENTITY = {
    "blender.db": ("recipes", "sources", "recipe_id"),
    "findings.db": ("findings", None, None),          # two KBs share this name; resolved below
    "godot.db": ("recipes", "sources", "recipe_id"),
    "models.db": ("models", "sources", "model_id"),
    "engines.db": ("engines", "sources", "engine_id"),
    "recipes.db": ("recipes", "sources", "recipe_id"),
    "training.db": ("techniques", "sources", "technique_id"),
    "xrpl.db": ("capabilities", "sources", "capability_id"),
}

results: list[tuple[str, str, str]] = []   # (level, check, detail)


def ok(check: str, detail: str = "") -> None:
    results.append(("PASS", check, detail))


def fail(check: str, detail: str) -> None:
    results.append(("FAIL", check, detail))


def warn(check: str, detail: str) -> None:
    results.append(("WARN", check, detail))


# Singular of each entity table -> its FK column in the sources table. A generic
# "first column ending in _id" probe picks up `wave_id` instead and silently joins
# entities to waves, which reported 477 false "verified without a source" hits.
FK_FOR = {"recipes": "recipe_id", "findings": "finding_id", "models": "model_id",
          "engines": "engine_id", "techniques": "technique_id",
          "capabilities": "capability_id"}


def entity_fk(entity: str, cols: set[str]) -> str | None:
    fk = FK_FOR.get(entity)
    return fk if fk and fk in cols else None


def kb_dirs() -> list[str]:
    return sorted(glob.glob(os.path.join(ROOT, "*-knowledge")))


def pick_db(kb: str) -> str | None:
    """Largest non-empty DB. A 0-byte sibling once shadowed the real one via glob()[0]."""
    best = None
    for p in sorted(glob.glob(os.path.join(kb, "*.db"))):
        if os.path.getsize(p) and (best is None or os.path.getsize(p) > os.path.getsize(best)):
            best = p
    return best


def entity_from_tabs(tabs: set[str]) -> str | None:
    for cand in ("engines", "models", "techniques", "capabilities", "recipes", "findings"):
        if cand in tabs:
            return cand
    return None


def entity_of(con: sqlite3.Connection) -> str | None:
    tabs = {r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    return entity_from_tabs(tabs)


class KBConn:
    """One read-only SQLite connection per KB with cached schema metadata."""
    __slots__ = ("kb", "name", "db", "con", "tabs", "entity", "_cols", "_schema_fp", "_schema_sql_fp")

    def __init__(self, kb: str, db: str, con: sqlite3.Connection) -> None:
        self.kb = kb
        self.name = os.path.basename(kb)
        self.db = db
        self.con = con
        self.tabs = {r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        self.entity = entity_from_tabs(self.tabs)
        self._cols: dict[str, set[str]] = {}
        self._schema_fp: tuple[dict[str, set[tuple[str, str]]], dict[str, list[str]]] | None = None
        self._schema_sql_fp: tuple[dict[str, set[tuple[str, str]]], dict[str, list[str]]] | None = None

    def cols(self, table: str) -> set[str]:
        if table not in self._cols:
            self._cols[table] = {
                r[1] for r in self.con.execute(f"PRAGMA table_info({quote_ident(table)})")
            }
        return self._cols[table]

    def schema_fingerprint(self) -> tuple[dict[str, set[tuple[str, str]]], dict[str, list[str]]]:
        if self._schema_fp is None:
            self._schema_fp = _schema_fingerprint(self.con)
        return self._schema_fp

    def schema_sql_fingerprint(self) -> tuple[dict[str, set[tuple[str, str]]], dict[str, list[str]]] | None:
        if self._schema_sql_fp is None:
            schema = os.path.join(self.kb, "schema.sql")
            if not os.path.isfile(schema):
                return None
            c_mem = sqlite3.connect(":memory:")
            try:
                with open(schema, encoding="utf-8") as fh:
                    c_mem.executescript(fh.read())
                self._schema_sql_fp = _schema_fingerprint(c_mem)
            finally:
                c_mem.close()
        return self._schema_sql_fp


def open_kb_conns(kbs: list[str] | None = None) -> dict[str, KBConn]:
    conns: dict[str, KBConn] = {}
    try:
        for kb in (kb_dirs() if kbs is None else kbs):
            db = pick_db(kb)
            if not db:
                continue
            con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
            con.text_factory = lambda b: b.decode("utf-8", "replace")
            conns[kb] = KBConn(kb, db, con)
    except Exception:
        close_kb_conns(conns)
        raise
    return conns


def close_kb_conns(conns: dict[str, KBConn]) -> None:
    for ctx in conns.values():
        try:
            ctx.con.close()
        except Exception:
            pass


# --------------------------------------------------------------------------- checks

def check_no_shadow_db(kbs: list[str] | None = None) -> None:
    """Each KB must have exactly one non-empty .db file; empty or extra .db files shadow it."""
    bad = []
    kb_list = kb_dirs() if kbs is None else kbs
    for kb in kb_list:
        name = os.path.basename(kb)
        dbs = sorted(glob.glob(os.path.join(kb, "*.db")))
        if not dbs:
            bad.append(f"{name}: no .db file")
            continue
        empty = [os.path.relpath(p, ROOT) for p in dbs if os.path.getsize(p) == 0]
        if empty:
            bad.append(f"{name}: empty .db file(s): {', '.join(empty)}")
        if len(dbs) > 1:
            names = ", ".join(os.path.basename(p) for p in dbs)
            bad.append(f"{name}: {len(dbs)} .db files present ({names})")
    if bad:
        fail("no shadow DB", "; ".join(bad))
    else:
        ok("no shadow DB", f"{len(kb_list)} KBs, one real DB each")


def check_sqlite_integrity(kb_conns: dict[str, KBConn] | None = None) -> None:
    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad = []
        for ctx in conns.values():
            if ctx.con.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
                bad.append(f"{ctx.name}: integrity_check")
            if ctx.con.execute("PRAGMA foreign_key_check").fetchall():
                bad.append(f"{ctx.name}: foreign_key_check")
        fail("sqlite integrity", "; ".join(bad)) if bad else ok("sqlite integrity", "all DBs ok")
    finally:
        if owned:
            close_kb_conns(conns)


def check_fts_alignment(kb_conns: dict[str, KBConn] | None = None) -> None:
    """THE critical one.

    The documented access path is MATCH the index, then join the base row by rowid.
    Every loader used to omit `rowid` from its FTS INSERT, so FTS5 assigned its own
    sequential ids. Where the base ids were not 1..N contiguous the join returned
    nothing (blender, sprites, xrpl — 758 entries) and where rows had been deleted the
    index was SHIFTED, so 85 of tensor-engine's 171 rows resolved to the wrong engine.
    Row counts matched throughout, so count parity never caught it.
    """
    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad, checked = [], 0
        for ctx in conns.values():
            fts = next((t for t in sorted(ctx.tabs) if t.endswith("_fts")), None)
            if not fts or fts[:-4] not in ctx.tabs:
                continue
            base = fts[:-4]
            qbase = quote_ident(base)
            qfts = quote_ident(fts)
            n = ctx.con.execute(f"SELECT COUNT(*) FROM {qbase}").fetchone()[0]
            joined = ctx.con.execute(
                f"SELECT COUNT(*) FROM {qfts} x JOIN {qbase} e ON e.id = x.rowid").fetchone()[0]
            try:
                wrong = ctx.con.execute(
                    f"SELECT COUNT(*) FROM {qfts} x JOIN {qbase} e ON e.id = x.rowid "
                    f"WHERE x.slug IS NOT e.slug").fetchone()[0]
            except sqlite3.OperationalError:
                wrong = 0
            checked += 1
            if joined != n:
                bad.append(f"{ctx.name}: {joined}/{n} rowids join")
            elif wrong:
                bad.append(f"{ctx.name}: {wrong} rows resolve to the WRONG record")
        fail("FTS rowid alignment", "; ".join(bad)) if bad else \
            ok("FTS rowid alignment", f"{checked} indexes, every rowid resolves to its own row")
    finally:
        if owned:
            close_kb_conns(conns)


def check_verified_has_source(kb_conns: dict[str, KBConn] | None = None) -> None:
    """A verified entry with no evidence is the claim this repo exists to not make."""
    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad = []
        for ctx in conns.values():
            ent = ctx.entity
            src = "sources" if "sources" in ctx.tabs else ("finding_sources" if "finding_sources" in ctx.tabs else None)
            if not ent or not src:
                continue
            fk = entity_fk(ent, ctx.cols(src))
            if not fk or "verified" not in ctx.cols(ent):
                continue
            qent, qsrc, qfk = quote_ident(ent), quote_ident(src), quote_ident(fk)
            n = ctx.con.execute(
                f"SELECT COUNT(*) FROM {qent} e WHERE e.verified=1 AND NOT EXISTS "
                f"(SELECT 1 FROM {qsrc} s WHERE s.{qfk}=e.id)").fetchone()[0]
            if n:
                bad.append(f"{ctx.name}: {n}")
        fail("verified implies a source", "; ".join(bad)) if bad else \
            ok("verified implies a source", "no verified entry lacks a source")
    finally:
        if owned:
            close_kb_conns(conns)


def check_entries_have_sources(kb_conns: dict[str, KBConn] | None = None) -> None:
    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad = []
        for ctx in conns.values():
            ent = ctx.entity
            src = "sources" if "sources" in ctx.tabs else ("finding_sources" if "finding_sources" in ctx.tabs else None)
            if not ent or not src:
                continue
            fk = entity_fk(ent, ctx.cols(src))
            if not fk:
                continue
            qent, qsrc, qfk = quote_ident(ent), quote_ident(src), quote_ident(fk)
            n = ctx.con.execute(
                f"SELECT COUNT(*) FROM {qent} e WHERE NOT EXISTS "
                f"(SELECT 1 FROM {qsrc} s WHERE s.{qfk}=e.id)").fetchone()[0]
            if n:
                bad.append(f"{ctx.name}: {n}")
        warn("every entry has a source", "; ".join(bad)) if bad else \
            ok("every entry has a source", "no unsourced entries")
    finally:
        if owned:
            close_kb_conns(conns)


def check_meta_wave(kb_conns: dict[str, KBConn] | None = None) -> None:
    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad = []
        for ctx in conns.values():
            if {"meta", "waves"} <= ctx.tabs:
                row = ctx.con.execute("SELECT value FROM meta WHERE key='latest_wave'").fetchone()
                mx = ctx.con.execute("SELECT MAX(wave_number) FROM waves").fetchone()[0]
                if row and mx is not None and str(row[0]) != str(mx):
                    bad.append(f"{ctx.name}: meta says {row[0]}, waves max is {mx}")
        fail("meta.latest_wave current", "; ".join(bad)) if bad else \
            ok("meta.latest_wave current", "matches MAX(wave_number) everywhere")
    finally:
        if owned:
            close_kb_conns(conns)


def check_front_door_counts(kb_conns: dict[str, KBConn] | None = None) -> None:
    """index.json is generated from the DBs; drift means the front door is lying."""
    idx = os.path.join(ROOT, "index.json")
    if not os.path.isfile(idx):
        fail("front door matches DBs", "index.json missing")
        return
    with open(idx, encoding="utf-8") as fh:
        claimed = {k["kb"]: k for k in json.load(fh)["knowledge_bases"]}
    owned = kb_conns is None
    on_disk = {os.path.basename(kb): kb for kb in kb_dirs()}
    conns = open_kb_conns(list(on_disk.values())) if owned else kb_conns
    try:
        bad = []
        for name, kb in sorted(on_disk.items()):
            ctx = conns.get(kb)
            has_loadout = os.path.isfile(os.path.join(kb, ".claude", "loadout", "index.json"))
            ent = ctx.entity if ctx else None
            if ctx and name in claimed and ent:
                qent = quote_ident(ent)
                n, v = ctx.con.execute(
                    f"SELECT COUNT(*), COALESCE(SUM(CASE WHEN verified=1 THEN 1 ELSE 0 END), 0) FROM {qent}"
                ).fetchone()
                if n != claimed[name]["entries"] or v != claimed[name]["verified"]:
                    bad.append(f"{name}: DB {v}/{n} vs index {claimed[name]['verified']}"
                               f"/{claimed[name]['entries']}")
            if name not in claimed:
                # Non-KB sidecar folders (no loadout index and a DB with no standard entity table)
                # are intentionally excluded by gen_root_index.py.
                if not has_loadout and ctx is not None and ent is None:
                    continue
                bad.append(f"{name}: missing from index.json")
            elif ctx is None:
                bad.append(f"{name}: listed in index.json but has no non-empty .db")
        for name in sorted(claimed):
            if name not in on_disk:
                bad.append(f"{name}: listed in index.json but directory does not exist")
        fail("front door matches DBs", "; ".join(bad)) if bad else \
            ok("front door matches DBs", f"{len(claimed)} KBs reconcile")
    finally:
        if owned:
            close_kb_conns(conns)


def check_readme_table() -> None:
    r = subprocess.run([sys.executable, os.path.join(ROOT, "shared", "sync_readme_table.py"), "--check"],
                       capture_output=True, text=True, encoding="utf-8",
                       env=dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1"))
    fail("README table current", "stale — run shared/sync_readme_table.py") if r.returncode else \
        ok("README table current", "matches index.json")


def _within_root(base: str, target: str, root_abs: str, root_real: str) -> bool:
    if target.startswith(("/", "\\")) or os.path.isabs(target):
        return False
    candidate = os.path.normpath(os.path.join(base, target))
    try:
        if os.path.commonpath([root_abs, candidate]) != root_abs:
            return False
    except ValueError:
        return False
    if not os.path.exists(candidate):
        return False
    try:
        return os.path.commonpath([root_real, os.path.realpath(candidate)]) == root_real
    except ValueError:
        return False


def check_dead_links() -> None:
    md_link = re.compile(r"\[[^\]]*\]\(([^)#\s]+)\)")
    bad = []
    root_abs = os.path.abspath(ROOT)
    root_real = os.path.realpath(ROOT)
    for dp, dn, fn in os.walk(root_abs):
        # site/ is the published repo's landing page and handbook. Its pages link by
        # URL (Starlight serves page.md at page/), not by file, so a file-relative
        # check misreads every correct link; shared/export_public.py checks them.
        # The private repo keeps the same tree at public/site/.
        skip = {".git", "__pycache__", ".swarm", "node_modules"}
        if os.path.normpath(dp) in (os.path.normpath(root_abs), os.path.join(root_abs, "public")):
            skip.add("site")
        dn[:] = [d for d in dn if d not in skip]
        # The export publishes public/X at X, so an overlay file's links are written for
        # the published root. Resolve them there as well: read from public/, every
        # README translation's link to a KB folder looked dead (160 of them).
        rel_dp = os.path.relpath(dp, root_abs)
        published = (os.path.join(root_abs, os.path.relpath(dp, os.path.join(root_abs, "public")))
                     if rel_dp == "public" or rel_dp.startswith("public" + os.sep) else None)
        for name in fn:
            if not name.endswith(".md"):
                continue
            p = os.path.join(dp, name)
            try:
                with open(p, encoding="utf-8") as fh:
                    body = fh.read()
            except (OSError, UnicodeDecodeError) as exc:
                bad.append(f"{os.path.relpath(p, root_abs)}: UNREADABLE ({type(exc).__name__}: {exc})")
                continue
            for target in md_link.findall(body):
                if target.startswith(("http://", "https://", "mailto:", "#", "//")):
                    continue
                if re.match(r"^[A-Za-z]:[\\/]", target):
                    continue  # absolute rig path — a separate finding, not a dead link
                if not _within_root(dp, target, root_abs, root_real) and not (
                        published and _within_root(published, target, root_abs, root_real)):
                    bad.append(f"{os.path.relpath(p, root_abs)} -> {target}")
    if bad:
        fail("no dead relative links", f"{len(bad)}: " + "; ".join(bad[:6]))
    else:
        ok("no dead relative links", "every relative markdown link resolves")


FORK_SUFFIX_RE = re.compile(r"-(?:[2-9]|\d{3})$")


def find_duplicate_slugs(
    con: sqlite3.Connection,
    ent: str,
    ledger: dict[str, dict] | None = None,
    *,
    cols: set[str] | None = None,
) -> dict[str, list[str]]:
    """Inspect one KB's entity table and optional verdict ledger for slug collisions.

    Flags numeric fork suffixes (`-[2-9]$`) and 3-digit study suffixes (`-\\d{3}$`)
    when the base slug also exists, plus contradictory `verified` flags and
    divergent or duplicated ledger verdicts in `verification/verdicts.json`.
    """
    qent = quote_ident(ent)
    if cols is None:
        cols = {r[1] for r in con.execute(f"PRAGMA table_info({qent})")}
    has_ver = "verified" in cols
    if has_ver:
        rows = {r[0]: r[1] for r in con.execute(f"SELECT slug, verified FROM {qent}")}
    else:
        rows = {r[0]: None for r in con.execute(f"SELECT slug FROM {qent}")}
    slugs = set(rows)
    forked = sorted(
        s for s in slugs
        if FORK_SUFFIX_RE.search(s) and FORK_SUFFIX_RE.sub("", s) in slugs
    )
    verified_mismatch = []
    if has_ver:
        for s in forked:
            base = FORK_SUFFIX_RE.sub("", s)
            if rows[base] != rows[s]:
                verified_mismatch.append(f"{base}({rows[base]}) vs {s}({rows[s]})")

    ledger_divergent = []
    if ledger:
        lkeys = set(ledger)
        for k in sorted(lkeys):
            if FORK_SUFFIX_RE.search(k):
                base = FORK_SUFFIX_RE.sub("", k)
                if base in lkeys:
                    vb, vk = ledger[base], ledger[k]
                    b_word = (vb.get("verdict") or "").strip().lower()
                    k_word = (vk.get("verdict") or "").strip().lower()
                    b_ver = int(vb.get("verified", 0))
                    k_ver = int(vk.get("verified", 0))
                    if b_word != k_word or b_ver != k_ver:
                        ledger_divergent.append(f"{base}({b_word}/{b_ver}) vs {k}({k_word}/{k_ver})")
                    else:
                        ledger_divergent.append(f"{base} vs {k} (duplicate ledger key)")

    return {
        "forked": forked,
        "verified_mismatch": verified_mismatch,
        "ledger_divergent": ledger_divergent,
    }


def check_duplicate_slugs(kb_conns: dict[str, KBConn] | None = None) -> None:
    """Flag numeric-fork (`-[2-9]$`) and study-suffixed (`-\\d{3}$`) duplicates and verdict conflicts."""
    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad = []
        for ctx in conns.values():
            ent = ctx.entity
            if ent:
                ledger = None
                vpath = os.path.join(ctx.kb, "verification", "verdicts.json")
                if os.path.isfile(vpath):
                    with open(vpath, encoding="utf-8") as fh:
                        ledger = json.load(fh).get("verdicts", {})
                res = find_duplicate_slugs(ctx.con, ent, ledger, cols=ctx.cols(ent))
                parts = []
                if res["forked"]:
                    parts.append(f"{len(res['forked'])} forked")
                if res["verified_mismatch"]:
                    parts.append(f"{len(res['verified_mismatch'])} verified-mismatch")
                if res["ledger_divergent"]:
                    parts.append(f"{len(res['ledger_divergent'])} ledger-conflict")
                if parts:
                    bad.append(f"{ctx.name}: {', '.join(parts)}")
        fail("no collision-forked slugs", "; ".join(bad)) if bad else \
            ok("no collision-forked slugs", "no numeric-fork or study-suffixed duplicate slugs")
    finally:
        if owned:
            close_kb_conns(conns)



def check_verified_is_external(kb_conns: dict[str, KBConn] | None = None) -> None:
    """`verified` must trace to an EXTERNAL verdict, never the author's own field.

    The strong form of the invariant: the count of verified entries in the DB must
    equal what shared/verdicts.py resolves from the wave files and the ledger. If a
    loader ever reintroduces a self-report path, the two diverge and this fails.
    """
    sys.path.insert(0, os.path.join(ROOT, "shared"))
    try:
        from verdicts import REFUTING, Verdicts, lane_items  # noqa: PLC0415
    except Exception as exc:
        fail("verified is external", f"shared/verdicts.py unusable: {exc}")
        return
    import re as _re
    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad = []
        for ctx in conns.values():
            kb = ctx.kb
            name = ctx.name
            waves = sorted(glob.glob(os.path.join(kb, "waves", "*", "research-raw.json")))
            ent = ctx.entity
            cols = ctx.cols(ent) if ent else set()
            if not ent or "verified" not in cols:
                continue
            qent = quote_ident(ent)
            namecol = "name" if "name" in cols else ("title" if "title" in cols else None)
            sel = (f"SELECT slug, {quote_ident(namecol)} FROM {qent} WHERE verified=1"
                   if namecol else f"SELECT slug, '' FROM {qent} WHERE verified=1")
            db_rows = list(ctx.con.execute(sel))

            # Every exact slug an EXTERNAL verdict grants verified=1 or denies — the
            # durable ledger plus each wave lane's own verifier block.
            blocks = ("cloud_verify",) if name == "xrpl-knowledge" else ("cloud_verify", "verify")
            res = Verdicts(kb, blocks=blocks)
            granted_slugs: set[str] = set()
            denied_slugs: set[str] = set()
            for s, v in (res.ledger or {}).items():
                if int(v.get("verified", 0)):
                    granted_slugs.add(s)
                else:
                    denied_slugs.add(s)
            for w in waves:
                try:
                    with open(w, encoding="utf-8") as fh:
                        data = json.load(fh)
                except Exception:
                    continue
                if "lanes" not in data and isinstance(data.get("result"), dict):
                    data = data["result"]
                for lane in data.get("lanes", []):
                    res.use_lane(lane)
                    for bslug, overalls in res._by_slug.items():
                        if bslug in res.ledger and int(res.ledger[bslug].get("verified", 0)):
                            continue
                        if any(o in REFUTING for o in overalls):
                            denied_slugs.add(bslug)
                    for idx, item in enumerate(lane_items(lane), 1):
                        nm = item.get("name") or item.get("title") or ""
                        raw_slug = item.get("slug") or ""
                        if raw_slug:
                            slug = _re.sub(r"[^a-z0-9]+", "-", str(raw_slug).strip().lower()).strip("-") or "x"
                        elif item.get("n"):
                            base = f"{item.get('n')}-{nm}"
                            slug = _re.sub(r"[^a-z0-9]+", "-", base.strip().lower()).strip("-")[:80]
                        else:
                            slug = _re.sub(r"[^a-z0-9]+", "-", nm.strip().lower()).strip("-") or "x"
                        v_ok, v_status, _, _ = res.for_entry(slug, nm)
                        if v_ok:
                            granted_slugs.add(slug)
                        elif v_status == "avoid":
                            denied_slugs.add(slug)

            orphans = []
            for slug, nm in db_rows:
                if slug in denied_slugs or slug not in granted_slugs:
                    orphans.append(slug or nm)
            if orphans:
                shown = "; ".join(orphans[:3]) + (f"; +{len(orphans) - 3} more" if len(orphans) > 3 else "")
                bad.append(f"{name}: {len(orphans)} verified row(s) with no external verdict ({shown})")
        fail("verified is external", "; ".join(bad)) if bad else \
            ok("verified is external", "every verified row traces to an external verdict")
    finally:
        if owned:
            close_kb_conns(conns)


def check_corrected_prefix(kb_conns: dict[str, KBConn] | None = None) -> None:
    """Every ledger entry with non-empty corrections must carry a CORRECTED: prefix in verify_note."""
    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad = []
        total = 0
        for ctx in conns.values():
            vp = os.path.join(ctx.kb, "verification", "verdicts.json")
            if not os.path.isfile(vp):
                continue
            with open(vp, encoding="utf-8") as fh:
                verdicts = json.load(fh).get("verdicts", {})
            corrected_slugs = [
                s for s, v in verdicts.items()
                if isinstance(v, dict) and isinstance(v.get("corrections"), dict)
                and any(v["corrections"].get(k) for k in ("claim", "authors", "year", "citation_id"))
            ]
            if not corrected_slugs:
                continue
            ent = ctx.entity
            if not ent or "verify_note" not in ctx.cols(ent):
                continue
            qent = quote_ident(ent)
            notes = {r[0]: r[1] for r in ctx.con.execute(f"SELECT slug, verify_note FROM {qent}")}
            missing = []
            for s in corrected_slugs:
                total += 1
                if s in notes and not (notes[s] or "").startswith("CORRECTED:"):
                    missing.append(s)
            if missing:
                shown = "; ".join(missing[:3]) + (f"; +{len(missing) - 3} more" if len(missing) > 3 else "")
                bad.append(f"{ctx.name}: {len(missing)}/{len(corrected_slugs)} missing CORRECTED: ({shown})")
        fail("corrected entries marked", "; ".join(bad)) if bad else \
            ok("corrected entries marked", f"{total} corrected entries carry CORRECTED: prefix")
    finally:
        if owned:
            close_kb_conns(conns)


def check_source_flag_independent(kb_conns: dict[str, KBConn] | None = None) -> None:
    """sources.verified must be a check, not a copy of the parent's verdict.

    Stamping the entity's verdict onto every source gave 100.0%% agreement across
    934 rows in two KBs and read as a second, independent seat. NULL now means
    unchecked; near-100%% parent mirroring with zero 0/1 mismatches or
    unannotated finding_sources.exists_verified rows fail the check.
    """
    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad = []
        for ctx in conns.values():
            ent = ctx.entity
            src = "sources" if "sources" in ctx.tabs else ("finding_sources" if "finding_sources" in ctx.tabs else None)
            if not ent or not src:
                continue
            qent, qsrc = quote_ident(ent), quote_ident(src)
            scols = ctx.cols(src)
            flag = "verified" if "verified" in scols else ("exists_verified" if "exists_verified" in scols else None)
            fk = entity_fk(ent, scols)
            if not flag or not fk:
                continue
            qflag, qfk = quote_ident(flag), quote_ident(fk)
            check_notes = src == "finding_sources" and flag == "exists_verified" and "verifier_note" in scols
            note_expr = (
                ", SUM(CASE WHEN TRIM(COALESCE(s.verifier_note, '')) != '' THEN 1 ELSE 0 END)"
                if check_notes else ", NULL"
            )
            rows = ctx.con.execute(
                f"SELECT COUNT(*), "
                f"SUM(CASE WHEN s.{qflag}=e.verified THEN 1 ELSE 0 END), "
                f"SUM(CASE WHEN s.{qflag}=0 AND e.verified=1 THEN 1 ELSE 0 END)"
                f"{note_expr} "
                f"FROM {qsrc} s JOIN {qent} e ON e.id=s.{qfk} WHERE s.{qflag} IS NOT NULL").fetchone()
            n = rows[0] or 0
            same = rows[1] or 0
            s0e1 = rows[2] or 0
            noted = rows[3] or 0
            if n < 10:
                continue
            reasons = []
            if s0e1 == 0 and same * 100 >= n * 99:
                reasons.append(f"{same}/{n} match parent with 0 0/1 mismatches")
            if check_notes and noted == 0:
                reasons.append(f"{n}/{n} non-null {flag} rows have empty/null verifier_note")
            if reasons:
                bad.append(f"{ctx.name}: {'; '.join(reasons)}")
        fail("source flag is independent", "; ".join(bad)) if bad else \
            ok("source flag is independent", "no KB's source flag mirrors its parent verdict")
    finally:
        if owned:
            close_kb_conns(conns)


REFUTED_VERDICT_RE = re.compile(
    r"(?:"
    r"(?:^|[\s\[|,;(])(?:verdict|overall|cross-family\([^)]*\))\s*=\s*(?:refuted|wrong|not[-_]supported|false|avoid)\b"
    r"|(?:^|[\s\[|,;(])[a-z0-9._-]+=(?:refuted|not[-_]supported)\b"
    r"|\brefuted\s+by\s+\d+\s+of\s+\d+\s+juror"
    r"|^\s*(?:refuted|not[-_]supported)\b"
    r")",
    re.I,
)
POSITIVE_STATUS_RE = re.compile(
    r"^(?:recommended|live|stable|situational|runner-up|load-bearing|supporting"
    r"|verified|production-ready|useful|must-understand|consider)\b",
    re.I,
)

# Set to True by --public to enforce public graduation gates even inside readouts-internal.
FORCE_PUBLIC = False


def is_internal_tree() -> bool:
    """True when running inside the private readouts-internal working tree."""
    return not FORCE_PUBLIC and os.path.isfile(os.path.join(ROOT, "shared", "export_public.py"))


def is_refuted_note(note: str | None) -> bool:
    return bool(note and REFUTED_VERDICT_RE.search(note))


def is_positive_status(status: str | None) -> bool:
    return bool(status and POSITIVE_STATUS_RE.match(status.strip()))


def check_no_unverified_public(kb_conns: dict[str, KBConn] | None = None) -> None:
    """Public databases must contain zero unverified (verified=0 or NULL) entries."""
    if is_internal_tree():
        ok("no unverified entries", "internal tree — enforced at public export")
        return
    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad = []
        for ctx in conns.values():
            ent = ctx.entity
            if not ent or "verified" not in ctx.cols(ent):
                continue
            qent = quote_ident(ent)
            n = ctx.con.execute(f"SELECT COUNT(*) FROM {qent} WHERE verified IS NULL OR verified != 1").fetchone()[0]
            if n:
                bad.append(f"{ctx.name}: {n}")
        fail("no unverified entries", "; ".join(bad)) if bad else \
            ok("no unverified entries", "every public entry has verified=1")
    finally:
        if owned:
            close_kb_conns(conns)


def check_no_avoid_public(kb_conns: dict[str, KBConn] | None = None) -> None:
    """Public databases must contain zero status='avoid' entries."""
    if is_internal_tree():
        ok("no avoid entries", "internal tree — enforced at public export")
        return
    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad = []
        for ctx in conns.values():
            ent = ctx.entity
            if not ent or "status" not in ctx.cols(ent):
                continue
            qent = quote_ident(ent)
            n = ctx.con.execute(f"SELECT COUNT(*) FROM {qent} WHERE LOWER(COALESCE(status, '')) = 'avoid'").fetchone()[0]
            if n:
                bad.append(f"{ctx.name}: {n}")
        fail("no avoid entries", "; ".join(bad)) if bad else \
            ok("no avoid entries", "no public entry carries status='avoid'")
    finally:
        if owned:
            close_kb_conns(conns)


def check_no_refuted_public(kb_conns: dict[str, KBConn] | None = None) -> None:
    """Public databases must contain zero externally refuted entries."""
    if is_internal_tree():
        ok("no refuted entries", "internal tree — enforced at public export")
        return
    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad = []
        for ctx in conns.values():
            ent = ctx.entity
            if not ent or "verify_note" not in ctx.cols(ent):
                continue
            qent = quote_ident(ent)
            rows = ctx.con.execute(f"SELECT verify_note FROM {qent} WHERE verify_note IS NOT NULL").fetchall()
            n = sum(1 for (note,) in rows if is_refuted_note(note))
            if n:
                bad.append(f"{ctx.name}: {n}")
        fail("no refuted entries", "; ".join(bad)) if bad else \
            ok("no refuted entries", "no public entry records a refutation verdict")
    finally:
        if owned:
            close_kb_conns(conns)


def check_no_refuted_positive_status(kb_conns: dict[str, KBConn] | None = None) -> None:
    """No externally refuted entry may carry a positive status (recommended, live, stable, etc.)."""
    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad = []
        for ctx in conns.values():
            ent = ctx.entity
            if not ent:
                continue
            ecols = ctx.cols(ent)
            if "verify_note" not in ecols or "status" not in ecols:
                continue
            qent = quote_ident(ent)
            rows = ctx.con.execute(
                f"SELECT slug, status, verify_note FROM {qent} WHERE verify_note IS NOT NULL"
            ).fetchall()
            hits = [slug for slug, status, note in rows if is_refuted_note(note) and is_positive_status(status)]
            if hits:
                shown = ", ".join(hits[:3]) + (f", +{len(hits) - 3} more" if len(hits) > 3 else "")
                bad.append(f"{ctx.name}: {len(hits)} ({shown})")
        fail("no refuted positive status", "; ".join(bad)) if bad else \
            ok("no refuted positive status", "no refuted entry carries a positive status")
    finally:
        if owned:
            close_kb_conns(conns)


_HEX6_RE = re.compile(r"^#[0-9a-fA-F]{6}$")
_CSS_COMMENT_RE = re.compile(r"/\*.*?\*/", re.S)
_CSS_PROP_RE = re.compile(r"(--[a-zA-Z0-9_-]+)\s*:\s*([^;]+);")
_VAR_REF_RE = re.compile(r"^var\(\s*(--[a-zA-Z0-9_-]+)\s*\)$")

CONTRAST_AA_NORMAL = 4.5
CONTRAST_TEXT_TOKENS = ("--fg", "--muted", "--faint", "--accent", "--ok", "--warn", "--bad", "--cond", "--sky")
CONTRAST_SURFACE_TOKENS = ("--bg", "--panel", "--panel2")
CONTRAST_BADGE_PAIRS = (
    ("--ok", "--ok-bg"),
    ("--warn", "--warn-bg"),
    ("--bad", "--bad-bg"),
    ("--cond", "--cond-bg"),
    ("--sky", "--sky-bg"),
)


def _srgb_linear(channel: int) -> float:
    v = channel / 255.0
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


def relative_luminance(hex_color: str) -> float:
    h = hex_color.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return 0.2126 * _srgb_linear(r) + 0.7152 * _srgb_linear(g) + 0.0722 * _srgb_linear(b)


def contrast_ratio(fg: str, bg: str) -> float:
    l1, l2 = relative_luminance(fg), relative_luminance(bg)
    if l1 < l2:
        l1, l2 = l2, l1
    return (l1 + 0.05) / (l2 + 0.05)


def _extract_css_block(css: str, selector: str) -> str | None:
    pat = re.compile(re.escape(selector) + r"\s*\{([^}]*)\}", re.S)
    m = pat.search(css)
    return m.group(1) if m else None


def parse_token_themes(css_text: str) -> dict[str, dict[str, str]]:
    """Parse :root and [data-theme="light"] custom properties from shared/readout_tokens.css."""
    cleaned = _CSS_COMMENT_RE.sub("", css_text)
    root_body = _extract_css_block(cleaned, ":root")
    light_body = _extract_css_block(cleaned, '[data-theme="light"]')
    if root_body is None or light_body is None:
        raise ValueError('missing :root or [data-theme="light"] block')
    dark = {k: v.strip() for k, v in _CSS_PROP_RE.findall(root_body)}
    light = dict(dark)
    light.update({k: v.strip() for k, v in _CSS_PROP_RE.findall(light_body)})

    def _resolve(tokens: dict[str, str], key: str, seen: set[str] | None = None) -> str:
        val = tokens.get(key, "")
        m = _VAR_REF_RE.match(val)
        if not m:
            return val
        seen = seen or set()
        if key in seen:
            return val
        seen.add(key)
        return _resolve(tokens, m.group(1), seen)

    resolved: dict[str, dict[str, str]] = {}
    for theme_name, raw in (("dark", dark), ("light", light)):
        resolved[theme_name] = {k: _resolve(raw, k) for k in raw}
    return resolved


def check_color_contrast(tokens_path: str | None = None) -> None:
    """Shared CSS tokens in dark and light themes must meet WCAG 2.2 AA (>= 4.5:1) with opaque 6-digit hex."""
    path = tokens_path or os.path.join(ROOT, "shared", "readout_tokens.css")
    if not os.path.isfile(path):
        fail("color tokens meet AA contrast", f"missing token file: {os.path.relpath(path, ROOT)}")
        return
    with open(path, encoding="utf-8") as f:
        css_text = f.read()
    try:
        themes = parse_token_themes(css_text)
    except ValueError as exc:
        fail("color tokens meet AA contrast", str(exc))
        return

    bad: list[str] = []
    checked = 0
    min_ratio = 21.0
    required = set(CONTRAST_TEXT_TOKENS) | set(CONTRAST_SURFACE_TOKENS) | {bg for _, bg in CONTRAST_BADGE_PAIRS}

    for theme_name, tokens in themes.items():
        invalid: set[str] = set()
        for tok in sorted(required):
            val = tokens.get(tok)
            if not val or not _HEX6_RE.match(val):
                bad.append(f"{theme_name} {tok}={val!r} (expected opaque #rrggbb)")
                invalid.add(tok)

        pairs = [(fg, bg) for fg in CONTRAST_TEXT_TOKENS for bg in CONTRAST_SURFACE_TOKENS]
        pairs.extend(CONTRAST_BADGE_PAIRS)
        pairs.append(("--bg", "--accent"))  # inverted active toggle / hover button

        for fg, bg in pairs:
            if fg in invalid or bg in invalid:
                continue
            ratio = contrast_ratio(tokens[fg], tokens[bg])
            checked += 1
            if ratio < min_ratio:
                min_ratio = ratio
            if ratio < CONTRAST_AA_NORMAL:
                bad.append(
                    f"{theme_name} {fg}({tokens[fg]}) on {bg}({tokens[bg]}) = {ratio:.2f}:1 (< {CONTRAST_AA_NORMAL}:1)"
                )

    if bad:
        shown = "; ".join(bad[:5]) + (f"; +{len(bad) - 5} more" if len(bad) > 5 else "")
        fail("color tokens meet AA contrast", shown)
    else:
        ok("color tokens meet AA contrast", f"{checked} pairs across dark/light themes >= {CONTRAST_AA_NORMAL}:1 (min {min_ratio:.2f}:1)")


def check_category_slugs(kb_conns: dict[str, KBConn] | None = None) -> None:
    """Category slugs become filenames in catalog/ and readout/; reject unsafe values."""
    shared_dir = os.path.join(ROOT, "shared")
    if shared_dir not in sys.path:
        sys.path.insert(0, shared_dir)
    from safe_paths import validate_slug  # noqa: PLC0415

    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad, checked, dbs = [], 0, 0
        for ctx in conns.values():
            if "categories" not in ctx.tabs:
                continue
            dbs += 1
            for (slug,) in ctx.con.execute("SELECT slug FROM categories"):
                checked += 1
                try:
                    validate_slug(slug)
                except ValueError:
                    bad.append(f"{ctx.name}: {slug!r}")
        fail("valid category slugs", "; ".join(bad)) if bad else \
            ok("valid category slugs", f"{checked} slugs across {dbs} DBs valid")
    finally:
        if owned:
            close_kb_conns(conns)


WAVE_REQUIRED_FILES = ("dispatch.md", "research-raw.json", "verification.md")


def _load_provenance_manifest() -> dict:
    manifest_path = os.path.join(ROOT, "wave-provenance-manifest.json")
    if not os.path.isfile(manifest_path):
        return {"incomplete_waves": {}, "db_only_waves": {}}
    with open(manifest_path, encoding="utf-8") as fh:
        return json.load(fh)


def check_dispatch_paths(kb_conns: dict[str, KBConn] | None = None) -> None:
    """Every non-null waves.dispatch_path must resolve to an existing file in its wave directory."""
    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad = []
        checked = 0
        for ctx in conns.values():
            if "waves" not in ctx.tabs or "dispatch_path" not in ctx.cols("waves"):
                continue
            rows = ctx.con.execute("SELECT wave_number, dispatch_path FROM waves ORDER BY wave_number").fetchall()
            for wn, dp in rows:
                if dp is None:
                    continue
                checked += 1
                full = os.path.normpath(os.path.join(ctx.kb, dp))
                if not os.path.isfile(full):
                    bad.append(f"{ctx.name} wave {wn}: missing {dp}")
                    continue
                m = re.match(r"^waves/wave-(\d+)(?:-|/|$)", dp.replace("\\", "/"))
                if m and int(m.group(1)) != wn:
                    bad.append(f"{ctx.name} wave {wn}: points to wave {int(m.group(1))} ({dp})")
        if bad:
            shown = "; ".join(bad[:6]) + (f"; +{len(bad) - 6} more" if len(bad) > 6 else "")
            fail("dispatch paths resolve", f"{len(bad)}: {shown}")
        else:
            ok("dispatch paths resolve", f"{checked} non-null dispatch paths resolve on disk")
    finally:
        if owned:
            close_kb_conns(conns)


def _public_wave_filter():
    """When running inside readouts-internal, restrict public wave-manifest checks to public KBs and non-denied wave dirs."""
    exp_path = os.path.join(ROOT, "shared", "export_public.py")
    if not os.path.isfile(exp_path):
        return None, None
    shared_dir = os.path.join(ROOT, "shared")
    if shared_dir not in sys.path:
        sys.path.insert(0, shared_dir)
    from export_public import PUBLIC_KBS, denied  # noqa: PLC0415
    return set(PUBLIC_KBS), denied


def check_wave_reconciliation(kb_conns: dict[str, KBConn] | None = None) -> None:
    """Every waves/wave-* directory must map to a waves row, and every DB wave must map to a directory (unless grandfathered)."""
    manifest = _load_provenance_manifest()
    db_only_allowed = {
        kb_name: {int(entry["wave_number"]) for entry in entries}
        for kb_name, entries in (manifest.get("db_only_waves") or {}).items()
    }
    pub_kbs, denied_fn = _public_wave_filter()
    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad = []
        total_dirs = 0
        grandfathered_db_only = 0
        for ctx in conns.values():
            name = ctx.name
            if pub_kbs is not None and name not in pub_kbs:
                continue
            waves_root = os.path.join(ctx.kb, "waves")
            fs_nums: set[int] = set()
            if os.path.isdir(waves_root):
                for d in sorted(glob.glob(os.path.join(waves_root, "wave-*"))):
                    if not os.path.isdir(d):
                        continue
                    dname = os.path.basename(d)
                    if denied_fn is not None and denied_fn(f"{name}/waves/{dname}/research-raw.json"):
                        continue
                    total_dirs += 1
                    m = re.match(r"^wave-(\d+)(?:-|$)", dname)
                    if m:
                        fs_nums.add(int(m.group(1)))
                    else:
                        bad.append(f"{name}: unparseable wave dir {dname}")
            db_nums = (
                {int(r[0]) for r in ctx.con.execute("SELECT wave_number FROM waves")}
                if "waves" in ctx.tabs else set()
            )
            for wn in sorted(fs_nums - db_nums):
                bad.append(f"{name}: wave {wn} dir on disk has no DB row")
            allowed = db_only_allowed.get(name, set())
            for wn in sorted(db_nums - fs_nums):
                if wn in allowed:
                    grandfathered_db_only += 1
                else:
                    bad.append(f"{name}: DB wave {wn} has no wave-* dir and is not in manifest")
        if bad:
            shown = "; ".join(bad[:6]) + (f"; +{len(bad) - 6} more" if len(bad) > 6 else "")
            fail("waves match filesystem", f"{len(bad)}: {shown}")
        else:
            ok("waves match filesystem",
               f"{total_dirs} wave dirs match DB rows ({grandfathered_db_only} grandfathered DB-only)")
    finally:
        if owned:
            close_kb_conns(conns)


def check_wave_provenance(kb_conns: dict[str, KBConn] | None = None) -> None:
    """Every wave must carry dispatch.md, research-raw.json, and verification.md (legacy gaps grandfathered in manifest)."""
    manifest = _load_provenance_manifest()
    allowed_incomplete = {
        k: set(v) for k, v in (manifest.get("incomplete_waves") or {}).items()
    }
    db_only_allowed = {
        kb_name: {int(entry["wave_number"]) for entry in entries}
        for kb_name, entries in (manifest.get("db_only_waves") or {}).items()
    }
    pub_kbs, denied_fn = _public_wave_filter()
    kbs = kb_dirs()
    owned = kb_conns is None
    conns = open_kb_conns(kbs) if owned else kb_conns
    try:
        ungrandfathered = []
        legacy_incomplete = 0
        legacy_db_only = 0
        for kb in kbs:
            name = os.path.basename(kb)
            if pub_kbs is not None and name not in pub_kbs:
                continue
            waves_root = os.path.join(kb, "waves")
            fs_nums: set[int] = set()
            if os.path.isdir(waves_root):
                for d in sorted(glob.glob(os.path.join(waves_root, "wave-*"))):
                    if not os.path.isdir(d):
                        continue
                    dname = os.path.basename(d)
                    if denied_fn is not None and denied_fn(f"{name}/waves/{dname}/research-raw.json"):
                        continue
                    m = re.match(r"^wave-(\d+)(?:-|$)", dname)
                    if m:
                        fs_nums.add(int(m.group(1)))
                    missing = [f for f in WAVE_REQUIRED_FILES if not os.path.isfile(os.path.join(d, f))]
                    if not missing:
                        continue
                    key = f"{name}/{dname}"
                    allowed_missing = allowed_incomplete.get(key)
                    if allowed_missing is not None and set(missing) <= allowed_missing:
                        legacy_incomplete += 1
                    else:
                        extra = sorted(set(missing) - (allowed_missing or set()))
                        ungrandfathered.append(f"{key} missing {', '.join(extra)}")
            ctx = conns.get(kb)
            if ctx:
                db_nums = (
                    {int(r[0]) for r in ctx.con.execute("SELECT wave_number FROM waves")}
                    if "waves" in ctx.tabs else set()
                )
                for wn in sorted(db_nums - fs_nums):
                    if wn in db_only_allowed.get(name, set()):
                        legacy_db_only += 1
        if ungrandfathered:
            shown = "; ".join(ungrandfathered[:6]) + (
                f"; +{len(ungrandfathered) - 6} more" if len(ungrandfathered) > 6 else ""
            )
            fail("wave provenance receipts", f"{len(ungrandfathered)} ungrandfathered: {shown}")
        elif legacy_incomplete or legacy_db_only:
            warn("wave provenance receipts",
                 f"{legacy_incomplete} grandfathered incomplete wave dirs, "
                 f"{legacy_db_only} grandfathered DB-only non-swarm waves (see wave-provenance-manifest.json)")
        else:
            ok("wave provenance receipts", "every wave has a complete 3-file provenance receipt")
    finally:
        if owned:
            close_kb_conns(conns)


def _schema_fingerprint(con: sqlite3.Connection) -> tuple[dict[str, set[tuple[str, str]]], dict[str, list[str]]]:
    """Return ({type: {(name, tbl_name)}}, {table: [col_names_in_order]}) excluding FTS5 shadow tables."""
    fts_bases = {
        r[0] for r in con.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND sql LIKE '%USING fts5%'"
        )
    }
    objs: dict[str, set[tuple[str, str]]] = {}
    for typ in ("table", "index", "view"):
        rows = con.execute(
            "SELECT name, tbl_name FROM sqlite_master WHERE type=? AND name NOT LIKE 'sqlite_%'",
            (typ,),
        ).fetchall()
        objs[typ] = {
            (name, tbl) for name, tbl in rows
            if not any(name.startswith(b + "_") for b in fts_bases)
        }
    cols: dict[str, list[str]] = {}
    for name, _ in sorted(objs["table"]):
        cols[name] = [r[1] for r in con.execute(f'PRAGMA table_info("{name}")')]
    return objs, cols


def check_schema_parity(kb_conns: dict[str, KBConn] | None = None) -> None:
    """Every KB's committed .db must match its single idempotent schema.sql."""
    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad = []
        checked = 0
        for ctx in conns.values():
            mem_fp = ctx.schema_sql_fingerprint()
            if mem_fp is None:
                continue
            checked += 1
            o_real, col_real = ctx.schema_fingerprint()
            o_mem, col_mem = mem_fp

            diffs = []
            for typ in ("table", "index", "view"):
                extra = sorted(n for n, _ in (o_real[typ] - o_mem[typ]))
                missing = sorted(n for n, _ in (o_mem[typ] - o_real[typ]))
                if extra:
                    diffs.append(f"extra {typ}: {', '.join(extra[:4])}" + (f" (+{len(extra) - 4})" if len(extra) > 4 else ""))
                if missing:
                    diffs.append(f"missing {typ}: {', '.join(missing[:4])}" + (f" (+{len(missing) - 4})" if len(missing) > 4 else ""))
            for tbl in sorted(set(col_real) & set(col_mem)):
                extra_c = sorted(set(col_real[tbl]) - set(col_mem[tbl]))
                missing_c = sorted(set(col_mem[tbl]) - set(col_real[tbl]))
                if extra_c or missing_c:
                    diffs.append(f"{tbl} cols differ (extra={extra_c}, missing={missing_c})")
            if diffs:
                bad.append(f"{ctx.name}: {'; '.join(diffs)}")
        fail("schema matches schema.sql", " | ".join(bad)) if bad else \
            ok("schema matches schema.sql", f"{checked} KBs match their schema.sql")
    finally:
        if owned:
            close_kb_conns(conns)


def check_schema_column_order(kb_conns: dict[str, KBConn] | None = None) -> None:
    """In-place ALTER TABLE ADD COLUMN appends columns at the end instead of schema.sql order."""
    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad = []
        checked = 0
        for ctx in conns.values():
            mem_fp = ctx.schema_sql_fingerprint()
            if mem_fp is None:
                continue
            checked += 1
            _, col_real = ctx.schema_fingerprint()
            _, col_mem = mem_fp
            reordered = [
                tbl for tbl in sorted(set(col_real) & set(col_mem))
                if set(col_real[tbl]) == set(col_mem[tbl]) and col_real[tbl] != col_mem[tbl]
            ]
            if reordered:
                bad.append(f"{ctx.name}: {', '.join(reordered)}")
        warn("schema column order", "; ".join(bad)) if bad else \
            ok("schema column order", f"{checked} KBs match schema.sql column order exactly")
    finally:
        if owned:
            close_kb_conns(conns)


def check_clean_rebuild(kb_conns: dict[str, KBConn] | None = None) -> None:
    """Rebuilding each KB from schema.sql + wave research-raw.json must not lose waves, verified entries, or recipes."""
    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad = []
        checked = 0
        env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
        for ctx in conns.values():
            kb = ctx.kb
            name = ctx.name
            schema = os.path.join(kb, "schema.sql")
            loader = os.path.join(kb, "scripts", "load_db.py")
            waves = sorted(glob.glob(os.path.join(kb, "waves", "*", "research-raw.json")))
            if not os.path.isfile(schema) or not os.path.isfile(loader) or not waves:
                continue
            checked += 1
            db_name = os.path.basename(ctx.db)
            with tempfile.TemporaryDirectory(prefix=f"verify_rebuild_{name}_") as td:
                kb_copy = os.path.join(td, name)
                os.makedirs(kb_copy)
                shutil.copy2(schema, os.path.join(kb_copy, "schema.sql"))
                shutil.copytree(os.path.join(kb, "scripts"), os.path.join(kb_copy, "scripts"))
                shutil.copytree(os.path.join(kb, "waves"), os.path.join(kb_copy, "waves"))
                for opt in ("verification", "recipes", "baselines"):
                    src = os.path.join(kb, opt)
                    if os.path.isdir(src):
                        shutil.copytree(src, os.path.join(kb_copy, opt))
                shared_src = os.path.join(ROOT, "shared")
                if os.path.isdir(shared_src):
                    shared_dst = os.path.join(td, "shared")
                    try:
                        os.symlink(shared_src, shared_dst)
                    except OSError:
                        shutil.copytree(shared_src, shared_dst)

                load_err = None
                for w in sorted(glob.glob(os.path.join(kb_copy, "waves", "*", "research-raw.json"))):
                    r = subprocess.run(
                        [sys.executable, os.path.join(kb_copy, "scripts", "load_db.py"), w],
                        capture_output=True, text=True, encoding="utf-8", env=env,
                    )
                    if r.returncode != 0:
                        msg = (r.stderr.strip() or r.stdout.strip()).splitlines()
                        load_err = f"{os.path.basename(os.path.dirname(w))}: {msg[-1] if msg else f'exit {r.returncode}'}"
                        break
                if load_err:
                    bad.append(f"{name}: load_db failed on {load_err}")
                    continue

                rebuilt = os.path.join(kb_copy, db_name)
                if not os.path.isfile(rebuilt):
                    bad.append(f"{name}: load_db did not create {db_name}")
                    continue

                c_new = sqlite3.connect(f"file:{rebuilt}?mode=ro", uri=True)
                try:
                    issues = []
                    if c_new.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
                        issues.append("integrity_check failed")
                    if c_new.execute("PRAGMA foreign_key_check").fetchall():
                        issues.append("foreign_key_check failed")

                    tabs_real = ctx.tabs
                    tabs_new = {r[0] for r in c_new.execute("SELECT name FROM sqlite_master WHERE type='table'")}

                    if "waves" in tabs_real and "waves" in tabs_new:
                        w_real = {r[0] for r in ctx.con.execute("SELECT wave_number FROM waves WHERE wave_number >= 1")}
                        w_new = {r[0] for r in c_new.execute("SELECT wave_number FROM waves WHERE wave_number >= 1")}
                        missing_w = sorted(w_real - w_new)
                        if missing_w:
                            issues.append(f"missing waves {missing_w}")

                    ent = ctx.entity
                    if ent and ent in tabs_new:
                        ecols = ctx.cols(ent)
                        if {"slug", "verified"} <= ecols:
                            qent = quote_ident(ent)
                            v_real = {r[0] for r in ctx.con.execute(f"SELECT slug FROM {qent} WHERE verified=1")}
                            e_new = {r[0] for r in c_new.execute(f"SELECT slug FROM {qent}")}
                            lost_v = sorted(v_real - e_new)
                            if lost_v:
                                shown = ", ".join(lost_v[:3]) + (f" (+{len(lost_v) - 3})" if len(lost_v) > 3 else "")
                                issues.append(f"lost verified {ent}: {shown}")

                    for tbl in sorted(tabs_real):
                        if tbl == "config_recipes" or tbl == "recipes" or tbl.startswith("recipe_"):
                            qtbl = quote_ident(tbl)
                            n_real = ctx.con.execute(f"SELECT COUNT(*) FROM {qtbl}").fetchone()[0]
                            n_new = c_new.execute(f"SELECT COUNT(*) FROM {qtbl}").fetchone()[0] if tbl in tabs_new else 0
                            if n_new < n_real:
                                issues.append(f"{tbl} {n_new}/{n_real}")

                    if issues:
                        bad.append(f"{name}: {'; '.join(issues)}")
                finally:
                    c_new.close()
        fail("clean rebuild parity", " | ".join(bad)) if bad else \
            ok("clean rebuild parity", f"{checked} KBs rebuild cleanly with zero wave, verified-entry, or recipe loss")
    finally:
        if owned:
            close_kb_conns(conns)


def _is_valid_http_url(url: str | None) -> bool:
    if not url or not isinstance(url, str):
        return False
    u = url.strip()
    if not u or any(ch.isspace() for ch in u):
        return False
    parsed = urllib.parse.urlparse(u)
    return parsed.scheme in ("http", "https") and bool(parsed.netloc)


# Excluded internal path fragments that must never appear in public source URLs.
_EXCLUDED_URL_PATTERNS = (
    re.compile(r"(?:^|/)dialogs/comfy-agent(?:/|$)", re.I),
    re.compile(r"(?:^|/)(?:KICKOFF|REVIEW)-[^/]+\.md$", re.I),
    re.compile(r"(?:^|/)landing-handoff-[^/]+\.md$", re.I),
    re.compile(r"(?:^|/)wave-08-[a-z]+-applied(?:/|$)", re.I),
)


def _has_excluded_path(url: str) -> bool:
    return any(p.search(url) for p in _EXCLUDED_URL_PATTERNS)


def check_source_urls_valid(kb_conns: dict[str, KBConn] | None = None) -> None:
    """Every public source row must carry a valid http(s) URL and never an excluded internal path."""
    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad = []
        for ctx in conns.values():
            src = "sources" if "sources" in ctx.tabs else ("finding_sources" if "finding_sources" in ctx.tabs else None)
            if not src or "url" not in ctx.cols(src):
                continue
            qsrc = quote_ident(src)
            invalid = 0
            for (u,) in ctx.con.execute(f"SELECT url FROM {qsrc}"):
                if not _is_valid_http_url(u) or _has_excluded_path(u):
                    invalid += 1
            if invalid:
                bad.append(f"{ctx.name}: {invalid}")
        fail("valid source URLs", "; ".join(bad)) if bad else \
            ok("valid source URLs", "every source row has a valid public http(s) URL")
    finally:
        if owned:
            close_kb_conns(conns)


def check_verified_claims_non_empty(kb_conns: dict[str, KBConn] | None = None) -> None:
    """Every source backing a verified entry must carry non-empty claim text."""
    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad = []
        for ctx in conns.values():
            ent = ctx.entity
            src = "sources" if "sources" in ctx.tabs else ("finding_sources" if "finding_sources" in ctx.tabs else None)
            if not ent or not src:
                continue
            scols = ctx.cols(src)
            ecols = ctx.cols(ent)
            fk = entity_fk(ent, scols)
            if not fk or "claim" not in scols or "verified" not in ecols:
                continue
            qsrc, qent, qfk = quote_ident(src), quote_ident(ent), quote_ident(fk)
            n = ctx.con.execute(
                f"SELECT COUNT(*) FROM {qsrc} s JOIN {qent} e ON e.id = s.{qfk} "
                f"WHERE e.verified = 1 AND (s.claim IS NULL OR TRIM(s.claim) = '')"
            ).fetchone()[0]
            if n:
                bad.append(f"{ctx.name}: {n}")
        fail("verified sources have claims", "; ".join(bad)) if bad else \
            ok("verified sources have claims", "every verified entry's sources have non-empty claims")
    finally:
        if owned:
            close_kb_conns(conns)


def check_root_citations_parity() -> None:
    """oss-ecosystem-citations.json must match oss-ecosystem-dispatch.md with URLs and status."""
    dispatch_p = os.path.join(ROOT, "oss-ecosystem-dispatch.md")
    citations_p = os.path.join(ROOT, "oss-ecosystem-citations.json")
    if not os.path.isfile(dispatch_p) and not os.path.isfile(citations_p):
        ok("root citations parity", "no root citation files present")
        return
    if not os.path.isfile(dispatch_p) or not os.path.isfile(citations_p):
        fail("root citations parity", "oss-ecosystem-dispatch.md and oss-ecosystem-citations.json must both exist")
        return
    with open(dispatch_p, encoding="utf-8") as fh:
        dispatch = fh.read()
    try:
        with open(citations_p, encoding="utf-8") as fh:
            citations = json.load(fh)
    except (OSError, json.JSONDecodeError) as exc:
        fail("root citations parity", f"oss-ecosystem-citations.json unreadable: {exc}")
        return
    if not isinstance(citations, list):
        fail("root citations parity", "oss-ecosystem-citations.json must be a JSON list")
        return

    numbered = [int(m.group(1)) for m in re.finditer(r"(?m)^(\d+)\.\s+", dispatch)]
    expected_ids = [f"c{n}" for n in numbered]
    seen_ids = [item.get("id") for item in citations if isinstance(item, dict)]

    problems = []
    missing = [cid for cid in expected_ids if cid not in seen_ids]
    extra = [cid for cid in seen_ids if cid not in expected_ids]
    if missing:
        problems.append(f"missing {len(missing)} citation(s) in JSON: {', '.join(missing[:5])}")
    if extra:
        problems.append(f"extra {len(extra)} citation(s) in JSON: {', '.join(str(x) for x in extra[:5])}")
    if len(seen_ids) != len(set(seen_ids)):
        problems.append("duplicate citation IDs in oss-ecosystem-citations.json")

    bad_urls = 0
    bad_status = 0
    for item in citations:
        if not isinstance(item, dict):
            bad_urls += 1
            continue
        if not _is_valid_http_url(item.get("url")):
            bad_urls += 1
        status = item.get("verification_status")
        if not isinstance(status, str) or not status.strip():
            bad_status += 1
    if bad_urls:
        problems.append(f"{bad_urls} citation(s) missing valid http(s) url")
    if bad_status:
        problems.append(f"{bad_status} citation(s) missing verification_status")

    if re.search(r"(?:pending verification|Held until the Step-4 gate completes)", dispatch, re.I):
        problems.append("oss-ecosystem-dispatch.md still has an unresolved Step-4 pending verification banner")

    if problems:
        fail("root citations parity", "; ".join(problems))
    else:
        ok("root citations parity", f"{len(expected_ids)} citations reconciled with URLs and verification status")


def check_no_unlinked_sources(kb_conns: dict[str, KBConn] | None = None) -> None:
    """Source rows with a NULL entity FK are not attached to any KB entry."""
    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad = []
        for ctx in conns.values():
            ent = ctx.entity
            src = "sources" if "sources" in ctx.tabs else ("finding_sources" if "finding_sources" in ctx.tabs else None)
            if not ent or not src:
                continue
            fk = entity_fk(ent, ctx.cols(src))
            if not fk:
                continue
            qsrc, qfk = quote_ident(src), quote_ident(fk)
            n = ctx.con.execute(f"SELECT COUNT(*) FROM {qsrc} WHERE {qfk} IS NULL").fetchone()[0]
            if n:
                bad.append(f"{ctx.name}: {n}")
        warn("no unlinked sources", "; ".join(bad)) if bad else \
            ok("no unlinked sources", "every source row is linked to an entity")
    finally:
        if owned:
            close_kb_conns(conns)


def check_no_duplicate_source_urls(kb_conns: dict[str, KBConn] | None = None) -> None:
    """Duplicate (entity, url) pairs bloat provenance tables without adding independent evidence."""
    owned = kb_conns is None
    conns = open_kb_conns() if owned else kb_conns
    try:
        bad = []
        for ctx in conns.values():
            ent = ctx.entity
            src = "sources" if "sources" in ctx.tabs else ("finding_sources" if "finding_sources" in ctx.tabs else None)
            if not ent or not src:
                continue
            scols = ctx.cols(src)
            fk = entity_fk(ent, scols)
            if not fk or "url" not in scols:
                continue
            qsrc, qfk = quote_ident(src), quote_ident(fk)
            n = ctx.con.execute(
                f"SELECT COUNT(*) FROM (SELECT {qfk}, url FROM {qsrc} GROUP BY {qfk}, url HAVING COUNT(*) > 1)"
            ).fetchone()[0]
            if n:
                bad.append(f"{ctx.name}: {n}")
        warn("no duplicate source URLs", "; ".join(bad)) if bad else \
            ok("no duplicate source URLs", "no duplicate (entity, url) source pairs")
    finally:
        if owned:
            close_kb_conns(conns)


CHECKS = [
    ("no shadow DB", check_no_shadow_db),
    ("sqlite integrity", check_sqlite_integrity),
    ("valid category slugs", check_category_slugs),
    ("schema matches schema.sql", check_schema_parity),
    ("schema column order", check_schema_column_order),
    ("clean rebuild parity", check_clean_rebuild),
    ("FTS rowid alignment", check_fts_alignment),
    ("verified implies a source", check_verified_has_source),
    ("valid source URLs", check_source_urls_valid),
    ("verified sources have claims", check_verified_claims_non_empty),
    ("verified is external", check_verified_is_external),
    ("corrected entries marked", check_corrected_prefix),
    ("no unverified entries", check_no_unverified_public),
    ("no avoid entries", check_no_avoid_public),
    ("no refuted entries", check_no_refuted_public),
    ("no refuted positive status", check_no_refuted_positive_status),
    ("source flag is independent", check_source_flag_independent),
    ("meta.latest_wave current", check_meta_wave),
    ("dispatch paths resolve", check_dispatch_paths),
    ("waves match filesystem", check_wave_reconciliation),
    ("wave provenance receipts", check_wave_provenance),
    ("front door matches DBs", check_front_door_counts),
    ("README table current", check_readme_table),
    ("no dead relative links", check_dead_links),
    ("color tokens meet AA contrast", check_color_contrast),
    ("root citations parity", check_root_citations_parity),
    ("every entry has a source", check_entries_have_sources),
    ("no unlinked sources", check_no_unlinked_sources),
    ("no duplicate source URLs", check_no_duplicate_source_urls),
    ("no collision-forked slugs", check_duplicate_slugs),
]

# A stable code and a next step for every check that can fail or warn. Codes are part
# of the output contract: rename one only with a CHANGELOG entry.
CODES = {
    "no shadow DB": ("STATE_SHADOW_DB",
                     "Delete the empty .db file; each KB keeps one real database."),
    "sqlite integrity": ("STATE_DB_CORRUPT",
                         "Restore the KB's .db from git, or rebuild it from its wave files."),
    "valid category slugs": ("STATE_INVALID_CATEGORY_SLUG",
                             "Fix invalid categories.slug values so they match safe slug syntax (lowercase alphanumeric with internal '-' or '.')."),
    "schema matches schema.sql": ("STATE_SCHEMA_DRIFT",
                                  "Fold any extra tables/indexes/views/columns into the KB's schema.sql and align the DB."),
    "schema column order": ("STATE_SCHEMA_COL_ORDER",
                            "Known and recorded: historical ALTER TABLE appended columns after schema.sql order."),
    "clean rebuild parity": ("STATE_REBUILD_LOSS",
                             "Export missing waves/recipes into research-raw.json or declarative JSON loaded by scripts/load_db.py."),
    "FTS rowid alignment": ("STATE_FTS_MISALIGNED",
                            "Run `python shared/rebuild_fts.py`, then re-run this."),
    "verified implies a source": ("STATE_VERIFIED_UNSOURCED",
                                  "Add the entry's sources, or clear verified, then rebuild the KB."),
    "valid source URLs": ("STATE_INVALID_SOURCE_URL",
                          "Replace non-HTTP(S) or excluded internal source URLs with valid public http(s) URLs, then VACUUM INTO."),
    "verified sources have claims": ("STATE_EMPTY_VERIFIED_CLAIM",
                                     "Backfill non-empty claim text on every source backing a verified entry."),
    "verified is external": ("STATE_VERIFIED_NOT_EXTERNAL",
                             "verified=1 needs an external verdict in the KB's verification/verdicts.json."),
    "corrected entries marked": ("STATE_CORRECTION_UNMARKED",
                                 "Rebuild the KB with its load_db.py using shared/verdicts.py note_with_corrections."),
    "no unverified entries": ("STATE_UNVERIFIED_IN_PUBLIC",
                              "Re-export via `shared/export_public.py` so verified=0 rows stay internal."),
    "no avoid entries": ("STATE_AVOID_IN_PUBLIC",
                         "Re-export via `shared/export_public.py` so status='avoid' rows stay internal."),
    "no refuted entries": ("STATE_REFUTED_IN_PUBLIC",
                           "Re-export via `shared/export_public.py` so refuted rows stay internal."),
    "no refuted positive status": ("STATE_REFUTED_POSITIVE_STATUS",
                                   "Downgrade refuted entries to status='avoid' in the KB loader and re-ingest."),
    "source flag is independent": ("STATE_SOURCE_FLAG_COPIED",
                                   "Fix the KB's loader to write NULL for unchecked sources (or record an independent per-source check with verifier_note), then rebuild the KB database and run `python regen.py`."),
    "meta.latest_wave current": ("STATE_META_STALE",
                                 "Rebuild the KB (its scripts/regen.py, where it has one)."),
    "dispatch paths resolve": ("IO_DISPATCH_PATH_MISSING",
                               "Re-ingest the wave with its scripts/load_db.py, or set dispatch_path to NULL if no dispatch.md exists."),
    "waves match filesystem": ("STATE_WAVE_UNRECONCILED",
                               "Ingest the un-ingested wave directory with scripts/load_db.py, or reconcile the waves table with waves/wave-*."),
    "wave provenance receipts": ("STATE_WAVE_PROVENANCE_INCOMPLETE",
                                 "Add the missing dispatch.md, research-raw.json, or verification.md receipt files; "
                                 "legacy waves are tracked in wave-provenance-manifest.json."),
    "front door matches DBs": ("STATE_FRONT_DOOR_STALE",
                               "Run `python shared/gen_root_index.py`."),
    "README table current": ("STATE_README_TABLE_STALE",
                             "Run `python shared/sync_readme_table.py`."),
    "no dead relative links": ("IO_DEAD_LINK",
                               "Fix the link, or restore the file it points at."),
    "color tokens meet AA contrast": ("STYLE_CONTRAST_AA",
                                      "Adjust failing hex tokens in shared/readout_tokens.css to >= 4.5:1, then run `python regen.py`."),
    "root citations parity": ("STATE_CITATIONS_PARITY",
                              "Reconcile oss-ecosystem-citations.json (with url and verification_status) against oss-ecosystem-dispatch.md."),
    "every entry has a source": ("STATE_ENTRY_UNSOURCED",
                                 "Known and recorded: the next wave for that KB adds sources."),
    "no unlinked sources": ("STATE_UNLINKED_SOURCE",
                            "Link standalone sources to their parent entity or remove redundant unlinked rows."),
    "no duplicate source URLs": ("STATE_DUPLICATE_SOURCE_URL",
                                 "Deduplicate repeated (entity, url) source rows, keeping the richest claim."),
    "no collision-forked slugs": ("STATE_SLUG_FORKED",
                                  "Remove or merge the duplicate/study-suffixed slug in the wave JSON and "
                                  "reconcile verification/verdicts.json, then rebuild the KB DB and FTS index."),
}
HARNESS = ("RUNTIME_CHECK_CRASHED", "A check raised instead of reporting; this is a bug in verify.py.")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--strict", action="store_true", help="treat WARN as FAIL")
    ap.add_argument("--public", action="store_true",
                    help="enforce public graduation checks even inside readouts-internal")
    ap.add_argument("--list", action="store_true", help="list the checks and exit")
    ap.add_argument("--json", action="store_true",
                    help="print one JSON object per check: level, check, code, message, hint")
    args = ap.parse_args()

    global FORCE_PUBLIC
    FORCE_PUBLIC = args.public

    if args.list:
        for name, fn in CHECKS:
            doc = (fn.__doc__ or "").strip().split("\n")[0] or "—"
            print(f"  {name:<30} {doc}")
        return 0

    results.clear()
    kbs = kb_dirs()
    db_checks = {
        check_sqlite_integrity,
        check_category_slugs,
        check_schema_parity,
        check_schema_column_order,
        check_clean_rebuild,
        check_fts_alignment,
        check_verified_has_source,
        check_source_urls_valid,
        check_verified_claims_non_empty,
        check_verified_is_external,
        check_corrected_prefix,
        check_no_unverified_public,
        check_no_avoid_public,
        check_no_refuted_public,
        check_no_refuted_positive_status,
        check_source_flag_independent,
        check_meta_wave,
        check_dispatch_paths,
        check_wave_reconciliation,
        check_wave_provenance,
        check_front_door_counts,
        check_entries_have_sources,
        check_no_unlinked_sources,
        check_no_duplicate_source_urls,
        check_duplicate_slugs,
    }
    kb_conns = open_kb_conns(kbs)
    try:
        for _, fn in CHECKS:
            try:
                if fn in db_checks:
                    fn(kb_conns)
                elif fn is check_no_shadow_db:
                    fn(kbs)
                else:
                    fn()
            except Exception as exc:                      # a broken check is not a pass
                results.append(("ERROR", fn.__name__, f"{type(exc).__name__}: {exc}"))
    finally:
        close_kb_conns(kb_conns)

    errors = sum(1 for l, _, _ in results if l == "ERROR")
    fails = sum(1 for l, _, _ in results if l == "FAIL") + errors
    warns = sum(1 for l, _, _ in results if l == "WARN")

    if args.json:
        for level, check, detail in results:
            code, hint = HARNESS if level == "ERROR" else CODES.get(check, ("", ""))
            row = {"level": level, "check": check, "message": detail}
            if level != "PASS":
                row.update(code=code, hint=hint, retryable=False)
            print(json.dumps(row, ensure_ascii=False))
        return 2 if errors else 1 if fails or (warns and args.strict) else 0

    width = max(len(c) for _, c, _ in results)
    for level, check, detail in results:
        mark = {"PASS": "ok  ", "WARN": "warn", "FAIL": "FAIL", "ERROR": "ERR "}[level]
        if level == "PASS":
            print(f"  {mark}  {check:<{width}}  {detail}")
            continue
        code, hint = HARNESS if level == "ERROR" else CODES.get(check, ("", ""))
        print(f"  {mark}  {check:<{width}}  [{code}] {detail}")
        print(f"        {'':<{width}}  hint: {hint}")

    print(f"\n{len(results)} checks — {fails} failing, {warns} warning")
    if errors:
        print("::error:: a check crashed — the harness is broken, fix verify.py first")
        return 2
    if fails:
        print("::error:: verification FAILED — do not publish")
        return 1
    if warns and args.strict:
        print("::error:: warnings present and --strict was given")
        return 1
    if warns:
        print("Clean on every blocking check; warnings are known and recorded.")
    else:
        print("Clean.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
