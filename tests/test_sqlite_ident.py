"""Unit tests for SQLite identifier quoting in shared utilities.

Standard library only (runs via ``python -m unittest discover -s tests``).
"""
from __future__ import annotations

import os
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
SHARED_DIR = ROOT / "shared"

for _p in (str(ROOT), str(SHARED_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import rebuild_fts  # noqa: E402
import verify  # noqa: E402
from sqlite_utils import quote_ident  # noqa: E402


class TestQuoteIdent(unittest.TestCase):
    def test_reserved_keywords(self) -> None:
        self.assertEqual(quote_ident("order"), '"order"')
        self.assertEqual(quote_ident("group"), '"group"')
        self.assertEqual(quote_ident("select"), '"select"')

    def test_hyphens_and_spaces(self) -> None:
        self.assertEqual(quote_ident("my-table"), '"my-table"')
        self.assertEqual(quote_ident("my col name"), '"my col name"')

    def test_embedded_double_quotes(self) -> None:
        self.assertEqual(quote_ident('a"b'), '"a""b"')
        self.assertEqual(quote_ident('"quoted"'), '"""quoted"""')

    def test_injection_payload_quoted_literally(self) -> None:
        self.assertEqual(
            quote_ident('x"; DROP TABLE users; --'),
            '"x""; DROP TABLE users; --"',
        )

    def test_rejects_empty_and_nul_and_non_str(self) -> None:
        for bad in ("", "abc\x00def", "\x00", None, 123, b"tbl"):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    quote_ident(bad)  # type: ignore[arg-type]


def _make_fts_db(db_path: str, base_name: str, *, misaligned: bool = False) -> None:
    fts_name = f"{base_name}_fts"
    qbase = quote_ident(base_name)
    qfts = quote_ident(fts_name)
    con = sqlite3.connect(db_path)
    try:
        con.execute(f"CREATE TABLE {qbase} (id INTEGER PRIMARY KEY, slug TEXT, body TEXT)")
        con.execute(f"CREATE VIRTUAL TABLE {qfts} USING fts5(slug, body)")
        con.execute(f"INSERT INTO {qbase} (id, slug, body) VALUES (10, 'alpha', 'hello')")
        con.execute(f"INSERT INTO {qbase} (id, slug, body) VALUES (20, 'beta', 'world')")
        if misaligned:
            con.execute(f"INSERT INTO {qfts} (rowid, slug, body) VALUES (10, 'beta', 'hello')")
            con.execute(f"INSERT INTO {qfts} (rowid, slug, body) VALUES (99, 'alpha', 'world')")
        else:
            con.execute(f"INSERT INTO {qfts} (rowid, slug, body) VALUES (10, 'alpha', 'hello')")
            con.execute(f"INSERT INTO {qfts} (rowid, slug, body) VALUES (20, 'beta', 'world')")
        con.commit()
    finally:
        con.close()


class TestQuotedFtsAlignment(unittest.TestCase):
    SPECIAL_TABLE_NAMES = ("order", "group", "entry-items", "entry items", 'weird"table')

    def test_rebuild_fts_alignment_with_special_identifiers(self) -> None:
        for base_name in self.SPECIAL_TABLE_NAMES:
            with self.subTest(base_name=base_name):
                with tempfile.TemporaryDirectory() as tmp:
                    db_path = os.path.join(tmp, "test.db")
                    _make_fts_db(db_path, base_name)
                    res = rebuild_fts.alignment(db_path)
                    self.assertEqual(res, (base_name, f"{base_name}_fts", 2, 2, 0))

    def test_rebuild_fts_alignment_detects_mismatch_with_special_identifiers(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            db_path = os.path.join(tmp, "test.db")
            _make_fts_db(db_path, 'order-"bad', misaligned=True)
            res = rebuild_fts.alignment(db_path)
            self.assertEqual(res, ('order-"bad', 'order-"bad_fts', 2, 1, 1))

    def test_verify_check_fts_alignment_with_special_identifiers(self) -> None:
        for base_name in self.SPECIAL_TABLE_NAMES:
            with self.subTest(base_name=base_name):
                with tempfile.TemporaryDirectory() as tmp:
                    kb_dir = os.path.join(tmp, "sample-knowledge")
                    os.makedirs(kb_dir)
                    db_path = os.path.join(kb_dir, "sample.db")
                    _make_fts_db(db_path, base_name)

                    captured: list[tuple[str, str, str]] = []
                    with mock.patch.object(verify, "kb_dirs", return_value=[kb_dir]), \
                         mock.patch.object(verify, "results", captured):
                        verify.check_fts_alignment()

                    self.assertEqual(len(captured), 1)
                    self.assertEqual(captured[0][0], "PASS")
                    self.assertEqual(captured[0][1], "FTS rowid alignment")

    def test_verify_check_fts_alignment_fails_on_misaligned_special_table(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            kb_dir = os.path.join(tmp, "sample-knowledge")
            os.makedirs(kb_dir)
            db_path = os.path.join(kb_dir, "sample.db")
            _make_fts_db(db_path, "group-entries", misaligned=True)

            captured: list[tuple[str, str, str]] = []
            with mock.patch.object(verify, "kb_dirs", return_value=[kb_dir]), \
                 mock.patch.object(verify, "results", captured):
                verify.check_fts_alignment()

            self.assertEqual(len(captured), 1)
            self.assertEqual(captured[0][0], "FAIL")
            self.assertIn("1/2 rowids join", captured[0][2])


if __name__ == "__main__":
    unittest.main()
