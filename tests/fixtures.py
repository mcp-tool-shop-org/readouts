"""Reusable synthetic SQLite KB and monorepo fixture builders for unit tests.

Standard library only. All fixtures write exclusively inside caller-supplied
temporary directories and never touch committed repository artifacts.
"""

from __future__ import annotations

import contextlib
import json
import os
import shutil
import sqlite3
import sys
from pathlib import Path
from typing import Any, Iterator

_BASE = Path(__file__).resolve().parent.parent
REPO_ROOT = _BASE if (_BASE / "shared").is_dir() else _BASE.parent
SHARED_DIR = REPO_ROOT / "shared"

for _p in (str(REPO_ROOT), str(SHARED_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import readout_profiles  # noqa: E402
import sync_readme_table  # noqa: E402


@contextlib.contextmanager
def chdir(path: str | os.PathLike[str]) -> Iterator[None]:
    """Temporarily change working directory and restore it unconditionally."""
    prev = os.getcwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(prev)


def _write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=2)


def _write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def create_profiled_kb(
    root: str | os.PathLike[str],
    *,
    kb_name: str = "tensor-engine-knowledge",
    db_name: str = "engines.db",
    include_unverified: bool = False,
    include_config_recipes: bool = True,
    include_internal_source: bool = True,
    with_readout_index: bool = False,
    with_html_specials: bool = False,
) -> Path:
    """Create a synthetic profiled KB matching shared/readout_profiles.py."""
    prof = readout_profiles.PROFILES[db_name]
    table = prof["table"]
    fk = prof["fk"]
    ptable = fk.replace("_id", "_purposes")

    kb_dir = Path(root) / kb_name
    kb_dir.mkdir(parents=True, exist_ok=True)
    db_path = kb_dir / db_name

    extra_cols: list[str] = []
    base_cols = {
        "id", "slug", "name", "category_id", "commercial_use", "status",
        "download_priority", "verified", "verify_note", "wave_id", "summary",
        "rank",
    }
    for col in prof["columns"]:
        key = col["key"]
        if key not in base_cols and key not in extra_cols:
            extra_cols.append(key)
        sub = col.get("sub")
        if sub and sub not in base_cols and sub not in extra_cols:
            extra_cols.append(sub)
    for key, _ in prof["detail_spec"]:
        if key not in base_cols and key not in extra_cols:
            extra_cols.append(key)

    extra_ddl = "".join(f",\n    {col} TEXT" for col in extra_cols)

    con = sqlite3.connect(db_path)
    try:
        con.execute("PRAGMA foreign_keys = ON")
        con.executescript(f"""
            CREATE TABLE categories (
                id INTEGER PRIMARY KEY,
                slug TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                description TEXT,
                sort INTEGER DEFAULT 0
            );
            CREATE TABLE purposes (
                id INTEGER PRIMARY KEY,
                slug TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                category_id INTEGER REFERENCES categories(id)
            );
            CREATE TABLE waves (
                id INTEGER PRIMARY KEY,
                wave_number INTEGER UNIQUE NOT NULL,
                title TEXT NOT NULL,
                dispatched_date TEXT,
                domain_scope TEXT,
                agent_count INTEGER,
                verifier_note TEXT,
                notes TEXT,
                status TEXT,
                dispatch_path TEXT
            );
            CREATE TABLE meta (
                key TEXT PRIMARY KEY,
                value TEXT
            );
            CREATE TABLE {table} (
                id INTEGER PRIMARY KEY,
                slug TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                category_id INTEGER REFERENCES categories(id),
                commercial_use TEXT,
                status TEXT,
                download_priority INTEGER,
                verified INTEGER DEFAULT 0,
                verify_note TEXT,
                wave_id INTEGER REFERENCES waves(id),
                summary TEXT{extra_ddl}
            );
            CREATE TABLE {ptable} (
                {fk} INTEGER REFERENCES {table}(id),
                purpose_id INTEGER REFERENCES purposes(id),
                fitness REAL,
                rank INTEGER,
                note TEXT
            );
            CREATE TABLE sources (
                id INTEGER PRIMARY KEY,
                {fk} INTEGER REFERENCES {table}(id),
                subject TEXT,
                kind TEXT,
                title TEXT,
                url TEXT,
                claim TEXT,
                verified INTEGER,
                finding_supported TEXT,
                wave_id INTEGER REFERENCES waves(id)
            );
            CREATE VIRTUAL TABLE {table}_fts USING fts5(slug, name, summary);
        """)

        if include_config_recipes:
            con.executescript("""
                CREATE TABLE config_recipes (
                    id INTEGER PRIMARY KEY,
                    slug TEXT UNIQUE NOT NULL,
                    name TEXT NOT NULL,
                    wave_id INTEGER REFERENCES waves(id)
                );
            """)

        con.executemany(
            "INSERT INTO categories(id, slug, name, description, sort) VALUES (?, ?, ?, ?, ?)",
            [
                (1, "inference", "Inference & Serving" if not with_html_specials else "Inference <script>alert(1)</script>",
                 "Fast local runtime & serving." if not with_html_specials else "Desc with <b>tags</b> & </script>", 1),
                (2, "training", "Training Loops", "Fine-tuning and LoRA workflows.", 2),
                (3, "empty-domain", "Empty Domain", "No items here.", 3),
            ],
        )
        con.executemany(
            "INSERT INTO purposes(id, slug, name, category_id) VALUES (?, ?, ?, ?)",
            [
                (1, "local-chat", "Local Chat", 1),
                (2, "lora-train", "LoRA Training", 2),
            ],
        )
        con.executemany(
            """INSERT INTO waves(id, wave_number, title, dispatched_date, domain_scope, agent_count, verifier_note, notes, status, dispatch_path)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            [
                (1, 1, "Foundation Wave", "2026-01-10", "inference, training", 4,
                 "Cross-family verifier checked URLs.", "Initial baseline synthesis.", "synthesized",
                 "waves/wave-01/dispatch.md"),
                (2, 2, "Follow-up Wave", "2026-02-15", "inference", 0,
                 None, "Hands-on verification pass.", "synthesized",
                 "waves/wave-02/dispatch.md"),
            ],
        )
        con.executemany(
            "INSERT INTO meta(key, value) VALUES (?, ?)",
            [("kb_name", kb_name), ("latest_wave", "2")],
        )

        alpha_name = "Alpha <Engine> & Co" if with_html_specials else "Alpha Engine"
        beta_name = "Beta Runner"
        gamma_name = "Gamma Trainer"

        items = [
            (10, "alpha-engine", alpha_name, 1, "yes", "recommended", 1, 1,
             "verdict=confirmed | currency=current", 1, "Primary verified entry.</script>" if with_html_specials else "Primary verified entry."),
            (11, "beta-runner", beta_name, 1, "conditional", "runner-up", 2, 1,
             "verdict=confirmed-with-fixes | fixes: Corrected license note", 2, "Secondary runner-up entry."),
            (12, "gamma-trainer", gamma_name, 2, "no", "situational", 3, 0 if include_unverified else 1,
             None if include_unverified else "verdict=confirmed", 1, "Training entry."),
        ]
        con.executemany(
            f"""INSERT INTO {table}(id, slug, name, category_id, commercial_use, status,
                download_priority, verified, verify_note, wave_id, summary)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            items,
        )
        con.executemany(
            f"INSERT INTO {ptable}({fk}, purpose_id, fitness, rank, note) VALUES (?, ?, ?, ?, ?)",
            [
                (10, 1, 9.5, 1, "Best latency"),
                (11, 1, 8.0, 2, "Good fallback"),
                (12, 2, 7.5, 1, "Research only"),
            ],
        )
        src_rows = [
            (1, 10, "alpha", "docs", "Alpha Docs", "https://example.invalid/alpha", "Supports sm_120", 1, "yes", 1),
            (2, 11, "beta", "repo", "Beta Repo", "https://example.invalid/beta", "Apache-2.0", None, None, 2),
            (3, 12, "gamma", "note", "Gamma Unresolved", "https://example.invalid/dead-link", "Old claim", 0, "no", 1),
        ]
        if include_internal_source:
            src_rows.append(
                (4, 10, "internal", "provenance", "Internal Receipt", "waves/wave-01/research-raw.json", "Internal trace", 0, "no", 1)
            )
        con.executemany(
            f"""INSERT INTO sources(id, {fk}, subject, kind, title, url, claim, verified, finding_supported, wave_id)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            src_rows,
        )
        if include_config_recipes:
            con.execute(
                "INSERT INTO config_recipes(id, slug, name, wave_id) VALUES (?, ?, ?, ?)",
                (1, "alpha-default", "Alpha Default Recipe", 1),
            )

        con.execute(
            f"""INSERT INTO {table}_fts(rowid, slug, name, summary)
                SELECT id, slug, name, COALESCE(summary, '') FROM {table}"""
        )
        con.commit()
    finally:
        con.close()

    _write_json(
        kb_dir / ".claude" / "loadout" / "index.json",
        {
            "version": "1.0.0",
            "entries": [
                {"id": "inference", "keywords": ["inference", "local", kb_name]},
                {"id": "training", "keywords": ["training", "lora"]},
            ],
        },
    )
    _write_text(kb_dir / "catalog" / "README.md", f"# {kb_name}\n\nCatalog overview.\n")

    ledger: dict[str, dict[str, Any]] = {
        "alpha-engine": {"verified": 1, "status": "recommended"},
        "beta-runner": {"verified": 1, "status": "runner-up"},
    }
    if not include_unverified:
        ledger["gamma-trainer"] = {"verified": 1, "status": "situational"}
    _write_json(kb_dir / "verification" / "verdicts.json", {"verdicts": ledger})
    _write_text(kb_dir / "waves" / "wave-01" / "dispatch.md", "# Wave 1\n")
    _write_text(kb_dir / "waves" / "wave-01" / "verification.md", "# Wave 1 Verification\n")
    _write_json(
        kb_dir / "waves" / "wave-01" / "research-raw.json",
        {
            "wave": 1,
            "lanes": [
                {
                    "slug": "inference",
                    "research": {
                        table: [
                            {"slug": "alpha-engine", "name": alpha_name},
                            {"slug": "beta-runner", "name": beta_name},
                        ]
                    },
                    "verify": {
                        "verdicts": [
                            {"name": alpha_name, "overall": "confirmed"},
                            {"name": beta_name, "overall": "confirmed-with-fixes"},
                        ]
                    },
                }
            ],
        },
    )
    _write_text(kb_dir / "waves" / "wave-02" / "dispatch.md", "# Wave 2\n")
    _write_text(kb_dir / "waves" / "wave-02" / "verification.md", "# Wave 2 Verification\n")
    _write_json(kb_dir / "waves" / "wave-02" / "research-raw.json", {"wave": 2, "lanes": []})

    loader_src = f'''"""Synthetic loader for {kb_name}."""
def rebuild_fts(cur):
    cur.execute("DELETE FROM {table}_fts")
    cur.execute(
        """INSERT INTO {table}_fts(rowid, slug, name, summary)
           SELECT id, slug, name, COALESCE(summary, '') FROM {table}"""
    )
'''
    _write_text(kb_dir / "scripts" / "load_db.py", loader_src)

    if with_readout_index:
        _write_text(kb_dir / "readout" / "index.html", "<html><body>readout</body></html>\n")
        _write_text(kb_dir / "readout" / "index.md", f"# {kb_name}\n")
        _write_json(
            kb_dir / "readout" / "index.json",
            {
                "kb": kb_name,
                "noun": prof["noun"],
                "what": prof["what"],
                "decisive_axis": prof["axis"],
                "waves": 2,
                "totals": {
                    prof["noun"]: 3,
                    "verified": 2 if include_unverified else 3,
                    "sources": 4 if include_internal_source else 3,
                    "domains": 2,
                },
            },
        )

    return kb_dir


def create_profileless_kb(
    root: str | os.PathLike[str],
    *,
    kb_name: str = "vocology-knowledge",
    db_name: str = "findings.db",
    with_sidecar: bool = True,
) -> Path:
    """Create a synthetic profile-less KB using findings + finding_sources."""
    kb_dir = Path(root) / kb_name
    kb_dir.mkdir(parents=True, exist_ok=True)
    db_path = kb_dir / db_name

    con = sqlite3.connect(db_path)
    try:
        con.execute("PRAGMA foreign_keys = ON")
        con.executescript("""
            CREATE TABLE categories (
                id INTEGER PRIMARY KEY,
                slug TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL
            );
            CREATE TABLE waves (
                id INTEGER PRIMARY KEY,
                wave_number INTEGER UNIQUE NOT NULL,
                title TEXT NOT NULL,
                dispatch_path TEXT
            );
            CREATE TABLE meta (
                key TEXT PRIMARY KEY,
                value TEXT
            );
            CREATE TABLE findings (
                id INTEGER PRIMARY KEY,
                slug TEXT UNIQUE NOT NULL,
                title TEXT NOT NULL,
                category_id INTEGER REFERENCES categories(id),
                status TEXT,
                verified INTEGER DEFAULT 0,
                verify_note TEXT,
                wave_id INTEGER REFERENCES waves(id),
                summary TEXT
            );
            CREATE TABLE finding_sources (
                id INTEGER PRIMARY KEY,
                finding_id INTEGER REFERENCES findings(id),
                url TEXT,
                claim TEXT,
                verified INTEGER,
                wave_id INTEGER REFERENCES waves(id)
            );
            CREATE VIRTUAL TABLE findings_fts USING fts5(slug, title, summary);
        """)
        con.execute("INSERT INTO categories(id, slug, name) VALUES (1, 'acoustics', 'Acoustics')")
        con.execute("INSERT INTO waves(id, wave_number, title, dispatch_path) VALUES (1, 1, 'Wave 1', 'waves/wave-01/dispatch.md')")
        con.execute("INSERT INTO meta(key, value) VALUES ('latest_wave', '1')")
        con.executemany(
            "INSERT INTO findings(id, slug, title, category_id, status, verified, verify_note, wave_id, summary) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [
                (100, "formant-tuning", "Formant Tuning", 1, "recommended", 1, "verdict=confirmed", 1, "Acoustic resonance."),
                (101, "vibrato-rate", "Vibrato Rate", 1, "recommended", 1, "verdict=confirmed", 1, "Typical 5-7 Hz modulation."),
            ],
        )
        con.executemany(
            "INSERT INTO finding_sources(id, finding_id, url, claim, verified, wave_id) VALUES (?, ?, ?, ?, ?, ?)",
            [
                (1, 100, "https://example.invalid/formant", "Acoustic resonance claim", None, 1),
                (2, 101, "https://example.invalid/vibrato", "Vibrato rate claim", 1, 1),
            ],
        )
        con.execute(
            """INSERT INTO findings_fts(rowid, slug, title, summary)
               SELECT id, slug, title, COALESCE(summary, '') FROM findings"""
        )
        con.commit()
    finally:
        con.close()

    _write_json(
        kb_dir / ".claude" / "loadout" / "index.json",
        {
            "version": "1.0.0",
            "entries": [{"id": "acoustics", "keywords": ["voice", "acoustics"]}],
        },
    )
    _write_text(kb_dir / "catalog" / "README.md", f"# {kb_name}\n\nVoice science findings.\n")
    _write_json(
        kb_dir / "verification" / "verdicts.json",
        {
            "verdicts": {
                "formant-tuning": {"verified": 1, "status": "recommended"},
                "vibrato-rate": {"verified": 1, "status": "recommended"},
            }
        },
    )
    _write_text(kb_dir / "waves" / "wave-01" / "dispatch.md", "# Wave 1\n")
    _write_text(kb_dir / "waves" / "wave-01" / "verification.md", "# Wave 1 Verification\n")
    _write_json(
        kb_dir / "waves" / "wave-01" / "research-raw.json",
        {
            "wave": 1,
            "lanes": [
                {
                    "slug": "acoustics",
                    "findings": [
                        {"slug": "formant-tuning", "title": "Formant Tuning"},
                        {"slug": "vibrato-rate", "title": "Vibrato Rate"},
                    ],
                    "cloud_verify": {
                        "jurors": {
                            "juror-a": [
                                {"name": "Formant Tuning", "overall": "confirmed"},
                                {"name": "Vibrato Rate", "overall": "confirmed"},
                            ]
                        }
                    },
                }
            ],
        },
    )
    _write_text(
        kb_dir / "scripts" / "load_db.py",
        '''"""Synthetic loader for vocology-knowledge."""
def rebuild_fts(cur):
    cur.execute("DELETE FROM findings_fts")
    cur.execute(
        """INSERT INTO findings_fts(rowid, slug, title, summary)
           SELECT id, slug, title, COALESCE(summary, '') FROM findings"""
    )
''',
    )

    if with_sidecar:
        _write_json(
            kb_dir / "readout" / "index.json",
            {
                "kb": kb_name,
                "noun": "findings",
                "what": "Voice science and acoustics findings.",
                "decisive_axis": "peer-reviewed replication",
                "waves": 1,
                "totals": {"findings": 2, "verified": 2, "sources": 2, "domains": 1},
            },
        )

    return kb_dir


def create_monorepo(root: str | os.PathLike[str]) -> Path:
    """Create a complete synthetic monorepo that passes all verify.py checks."""
    root_path = Path(root)
    root_path.mkdir(parents=True, exist_ok=True)

    create_profiled_kb(root_path, with_readout_index=True, include_internal_source=False)
    create_profileless_kb(root_path, with_sidecar=True)

    shared_dir = root_path / "shared"
    shared_dir.mkdir(parents=True, exist_ok=True)
    for fname in ("sync_readme_table.py", "readout_tokens.css", "verdicts.py", "safe_paths.py", "sqlite_utils.py", "slugs.py"):
        shutil.copy2(SHARED_DIR / fname, shared_dir / fname)

    index_payload = {
        "generated": "2026-02-15",
        "knowledge_bases": [
            {
                "kb": "tensor-engine-knowledge",
                "noun": "engines",
                "what": "Verified engines KB.",
                "domains": 2,
                "entries": 3,
                "verified": 3,
                "waves": 2,
            },
            {
                "kb": "vocology-knowledge",
                "noun": "findings",
                "what": "Voice science and acoustics findings.",
                "domains": 1,
                "entries": 2,
                "verified": 2,
                "waves": 1,
            },
        ],
    }
    _write_json(root_path / "index.json", index_payload)

    rows = []
    for k in sorted(index_payload["knowledge_bases"], key=lambda x: x["kb"]):
        slug, noun = k["kb"], k["noun"]
        status = (
            f"**{k['entries']} {noun} · {k['domains']} domains · "
            f"{k['waves']} waves · {k['verified']}/{k['entries']} verified**"
        )
        rows.append(f"| [{slug}]({slug}/) | {k['what']} | {status} |")

    readme_template = (
        "# readouts\n\n"
        f"{sync_readme_table.HEADER}\n"
        f"{sync_readme_table.RULE}\n"
        "| [placeholder](placeholder/) | old | **0 entries** |\n\n"
        "See [tensor-engine-knowledge](tensor-engine-knowledge/catalog/README.md).\n"
    )
    _write_text(root_path / "README.md", sync_readme_table.render(readme_template, rows))
    return root_path
