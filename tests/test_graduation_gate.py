"""Regression tests for the public graduation gate, verify.py error codes,
publish_public.py deletion guard, and xrpl-knowledge loader refutation downgrade.

Standard library only (runs via ``python -m unittest discover -s tests`` in CI).
"""

from __future__ import annotations

import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHARED_DIR = ROOT / "shared"
if not SHARED_DIR.is_dir():
    # When running directly inside readouts-internal/public/tests
    ROOT = Path(__file__).resolve().parent.parent.parent
    SHARED_DIR = ROOT / "shared"

for _p in (str(ROOT), str(SHARED_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import publish_public  # noqa: E402
import verify  # noqa: E402


def _make_public_tree(base: Path, rows: list[tuple[str, int, str, str]]) -> Path:
    """Create a minimal standalone public corpus tree containing one KB with `rows`."""
    tree = base / "public_tree"
    kb = tree / "sample-knowledge"
    kb.mkdir(parents=True)
    shutil.copy2(ROOT / "verify.py", tree / "verify.py")

    shared = tree / "shared"
    shared.mkdir()
    for name in ("verdicts.py", "sync_readme_table.py"):
        shutil.copy2(SHARED_DIR / name, shared / name)

    db_path = kb / "recipes.db"
    con = sqlite3.connect(db_path)
    try:
        con.executescript(
            """
            CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT);
            CREATE TABLE waves (id INTEGER PRIMARY KEY, wave_number INTEGER);
            CREATE TABLE categories (id INTEGER PRIMARY KEY, slug TEXT, name TEXT);
            CREATE TABLE recipes (
                id INTEGER PRIMARY KEY,
                slug TEXT UNIQUE,
                name TEXT,
                category_id INTEGER REFERENCES categories(id),
                status TEXT,
                verified INTEGER,
                verify_note TEXT,
                wave_id INTEGER REFERENCES waves(id)
            );
            CREATE TABLE sources (
                id INTEGER PRIMARY KEY,
                recipe_id INTEGER REFERENCES recipes(id) ON DELETE CASCADE,
                url TEXT,
                verified INTEGER,
                wave_id INTEGER REFERENCES waves(id)
            );
            CREATE VIRTUAL TABLE recipes_fts USING fts5(slug, name);
            INSERT INTO waves(id, wave_number) VALUES (1, 1);
            INSERT INTO meta(key, value) VALUES ('latest_wave', '1');
            INSERT INTO categories(id, slug, name) VALUES (1, 'core', 'Core');
            """
        )
        for idx, (slug, verified, status, note) in enumerate(rows, 1):
            con.execute(
                "INSERT INTO recipes(id, slug, name, category_id, status, verified, verify_note, wave_id) "
                "VALUES (?, ?, ?, 1, ?, ?, ?, 1)",
                (idx, slug, slug.replace("-", " ").title(), status, verified, note),
            )
            con.execute(
                "INSERT INTO sources(recipe_id, url, verified, wave_id) VALUES (?, ?, NULL, 1)",
                (idx, f"https://example.invalid/{slug}"),
            )
            con.execute(
                "INSERT INTO recipes_fts(rowid, slug, name) VALUES (?, ?, ?)",
                (idx, slug, slug.replace("-", " ").title()),
            )
        con.commit()
    finally:
        con.close()

    verified_count = sum(1 for _, v, _, _ in rows if v == 1)
    index_data = {
        "knowledge_bases": [
            {
                "kb": "sample-knowledge",
                "noun": "recipes",
                "what": "Sample test KB",
                "entries": len(rows),
                "verified": verified_count,
                "domains": 1,
                "waves": 1,
            }
        ]
    }
    (tree / "index.json").write_text(json.dumps(index_data), encoding="utf-8")
    readme = (
        "# Readouts\n\n"
        "| KB | What | Status |\n"
        "|----|------|--------|\n"
        f"| [sample-knowledge](sample-knowledge/) | Sample test KB | "
        f"**{len(rows)} recipes · 1 domains · 1 waves · {verified_count}/{len(rows)} verified** |\n\n"
    )
    (tree / "README.md").write_text(readme, encoding="utf-8")
    return tree


def _run_verify_json(tree: Path) -> tuple[int, list[dict]]:
    env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
    proc = subprocess.run(
        [sys.executable, str(tree / "verify.py"), "--json"],
        cwd=tree,
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
    )
    items = [json.loads(line) for line in proc.stdout.splitlines() if line.strip()]
    return proc.returncode, items


class TestGraduationVerifyChecks(unittest.TestCase):
    def test_clean_graduated_db_passes(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tree = _make_public_tree(
                Path(td),
                [
                    ("good-entry", 1, "recommended", "verdict=confirmed | all claims checked"),
                    (
                        "confirmed-with-prose-refutation",
                        1,
                        "situational",
                        "verdict=confirmed-with-fixes | No refutation or supersession found.",
                    ),
                ],
            )
            rc, items = _run_verify_json(tree)
            self.assertEqual(rc, 0, f"Expected exit 0, got {rc}: {items}")
            by_check = {i["check"]: i for i in items}
            for name in (
                "no unverified entries",
                "no avoid entries",
                "no refuted entries",
                "no refuted positive status",
            ):
                self.assertEqual(by_check[name]["level"], "PASS", by_check[name])

    def test_unverified_row_blocks_with_stable_code(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tree = _make_public_tree(
                Path(td),
                [("unverified-row", 0, "directional", "cross-family seat: pending")],
            )
            rc, items = _run_verify_json(tree)
            self.assertEqual(rc, 1)
            by_check = {i["check"]: i for i in items}
            self.assertEqual(by_check["no unverified entries"]["level"], "FAIL")
            self.assertEqual(by_check["no unverified entries"]["code"], "STATE_UNVERIFIED_IN_PUBLIC")

    def test_avoid_row_blocks_with_stable_code(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tree = _make_public_tree(
                Path(td),
                [("avoid-row", 1, "avoid", "verdict=confirmed | do not use")],
            )
            rc, items = _run_verify_json(tree)
            self.assertEqual(rc, 1)
            by_check = {i["check"]: i for i in items}
            self.assertEqual(by_check["no avoid entries"]["level"], "FAIL")
            self.assertEqual(by_check["no avoid entries"]["code"], "STATE_AVOID_IN_PUBLIC")

    def test_refuted_row_with_positive_status_blocks_with_stable_codes(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tree = _make_public_tree(
                Path(td),
                [
                    (
                        "refuted-live-cap",
                        0,
                        "recommended",
                        "cross-family(deepseek-v3.1:671b)=refuted | net-check: not mainnet-live",
                    )
                ],
            )
            rc, items = _run_verify_json(tree)
            self.assertEqual(rc, 1)
            by_check = {i["check"]: i for i in items}
            self.assertEqual(by_check["no refuted entries"]["level"], "FAIL")
            self.assertEqual(by_check["no refuted entries"]["code"], "STATE_REFUTED_IN_PUBLIC")
            self.assertEqual(by_check["no refuted positive status"]["level"], "FAIL")
            self.assertEqual(
                by_check["no refuted positive status"]["code"], "STATE_REFUTED_POSITIVE_STATUS"
            )

    def test_refuted_note_detector_precision(self) -> None:
        self.assertTrue(verify.is_refuted_note("cross-family(deepseek-v3.1:671b)=refuted | net-check: n/a"))
        self.assertTrue(verify.is_refuted_note("cross-family jury [a=confirmed b=refuted] -> unverified"))
        self.assertTrue(verify.is_refuted_note("refuted by 1 of 3 juror(s) [confirmed, refuted]"))
        self.assertFalse(verify.is_refuted_note("verdict=confirmed-with-fixes | No refutation found."))
        self.assertFalse(verify.is_refuted_note("LICENSE=MIT; archived=false; push 2026-08-04"))


class TestPublishDeletionGuard(unittest.TestCase):
    def test_allows_retired_unverified_and_empty_categories(self) -> None:
        self.assertTrue(publish_public.is_allowed_deletion("atlas/README.md"))
        self.assertTrue(publish_public.is_allowed_deletion("docs/unverified/xrpl.md"))
        self.assertTrue(publish_public.is_allowed_deletion("training-knowledge/catalog/still-current.md"))
        self.assertTrue(
            publish_public.is_allowed_deletion("training-knowledge/readout/readout-still-current.html")
        )

    def test_blocks_scripts_dbs_and_indexes(self) -> None:
        for protected in (
            "verify.py",
            "regen.py",
            "shared/verdicts.py",
            "training-knowledge/training.db",
            "training-knowledge/catalog/README.md",
            "index.json",
            "README.md",
            "docs/unverified/sub/nested.py",
        ):
            with self.subTest(path=protected):
                self.assertFalse(publish_public.is_allowed_deletion(protected))


class TestXrplLoaderRefutationDowngrade(unittest.TestCase):
    def test_refuted_capability_downgraded_to_avoid(self) -> None:
        xrpl_dir = ROOT / "xrpl-knowledge"
        with tempfile.TemporaryDirectory() as td:
            tmp_kb = Path(td) / "xrpl-knowledge"
            (tmp_kb / "scripts").mkdir(parents=True)
            shutil.copy2(xrpl_dir / "schema.sql", tmp_kb / "schema.sql")
            for name in ("load_db.py", "refresh_meta.py"):
                shutil.copy2(xrpl_dir / "scripts" / name, tmp_kb / "scripts" / name)

            wave_file = tmp_kb / "wave.json"
            wave_payload = {
                "wave": 1,
                "date": "2026-12-28",
                "lanes": [
                    {
                        "slug": "tokens",
                        "name": "Tokens",
                        "research": {
                            "capabilities": [
                                {
                                    "name": "Refuted Feature",
                                    "slug": "refuted-feature",
                                    "status": "recommended",
                                    "maturity_tier": "stable",
                                    "network_status": "mainnet-live",
                                    "sources": [{"url": "https://example.invalid/refuted", "title": "Ref"}],
                                },
                                {
                                    "name": "Confirmed Feature",
                                    "slug": "confirmed-feature",
                                    "status": "recommended",
                                    "maturity_tier": "stable",
                                    "network_status": "mainnet-live",
                                    "sources": [{"url": "https://example.invalid/confirmed", "title": "Conf"}],
                                },
                            ]
                        },
                        "cloud_verify": {
                            "model": "test-model",
                            "verdicts": [
                                {"capability": "Refuted Feature", "overall": "refuted", "note": "not live"},
                                {"capability": "Confirmed Feature", "overall": "confirmed", "note": "live"},
                            ],
                        },
                    }
                ],
            }
            wave_file.write_text(json.dumps(wave_payload), encoding="utf-8")

            env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
            proc = subprocess.run(
                [sys.executable, str(tmp_kb / "scripts" / "load_db.py"), str(wave_file)],
                cwd=tmp_kb,
                capture_output=True,
                text=True,
                encoding="utf-8",
                env=env,
                check=True,
            )
            self.assertIn("2 capabilities", proc.stdout)

            con = sqlite3.connect(tmp_kb / "xrpl.db")
            try:
                rows = dict(
                    con.execute("SELECT slug, status || ':' || verified FROM capabilities").fetchall()
                )
            finally:
                con.close()
            self.assertEqual(rows["refuted-feature"], "avoid:0")
            self.assertEqual(rows["confirmed-feature"], "recommended:1")


if __name__ == "__main__":
    unittest.main()
