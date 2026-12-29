"""Unit tests for WCAG 2.2 AA color-contrast verification in verify.py."""

from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path

_BASE = Path(__file__).resolve().parent.parent
ROOT = _BASE if (_BASE / "shared").is_dir() else _BASE.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import verify


class TestColorContrast(unittest.TestCase):
    def test_contrast_ratio_known_values(self) -> None:
        self.assertAlmostEqual(verify.contrast_ratio("#ffffff", "#000000"), 21.0, places=2)
        self.assertAlmostEqual(verify.contrast_ratio("#000000", "#ffffff"), 21.0, places=2)
        self.assertAlmostEqual(verify.contrast_ratio("#123456", "#123456"), 1.0, places=4)
        self.assertGreaterEqual(verify.contrast_ratio("#7b8aa8", "#111a30"), 4.5)
        self.assertGreaterEqual(verify.contrast_ratio("#5f6b85", "#eef2f8"), 4.5)

    def test_repo_tokens_pass(self) -> None:
        prev = list(verify.results)
        verify.results.clear()
        try:
            verify.check_color_contrast()
            self.assertEqual(len(verify.results), 1)
            level, name, detail = verify.results[0]
            self.assertEqual(level, "PASS", f"unexpected failure: {detail}")
            self.assertEqual(name, "color tokens meet AA contrast")
            self.assertIn(name, verify.CODES)
            self.assertEqual(verify.CODES[name][0], "STYLE_CONTRAST_AA")
        finally:
            verify.results[:] = prev

    def test_low_contrast_token_fails(self) -> None:
        tokens_path = ROOT / "shared" / "readout_tokens.css"
        css = tokens_path.read_text(encoding="utf-8")
        broken_css = css.replace("--faint: #7b8aa8;", "--faint: #22304f;")
        self.assertNotEqual(css, broken_css)

        prev = list(verify.results)
        verify.results.clear()
        try:
            with tempfile.NamedTemporaryFile("w", suffix=".css", encoding="utf-8", delete=False) as tf:
                tf.write(broken_css)
                tmp_path = tf.name
            try:
                verify.check_color_contrast(tmp_path)
            finally:
                os.unlink(tmp_path)
            self.assertEqual(len(verify.results), 1)
            level, name, detail = verify.results[0]
            self.assertEqual(level, "FAIL")
            self.assertEqual(name, "color tokens meet AA contrast")
            self.assertIn("--faint(#22304f)", detail)
        finally:
            verify.results[:] = prev

    def test_translucent_hex_alpha_rejected(self) -> None:
        tokens_path = ROOT / "shared" / "readout_tokens.css"
        css = tokens_path.read_text(encoding="utf-8")
        broken_css = css.replace("--faint: #7b8aa8;", "--faint: #62719440;")

        prev = list(verify.results)
        verify.results.clear()
        try:
            with tempfile.NamedTemporaryFile("w", suffix=".css", encoding="utf-8", delete=False) as tf:
                tf.write(broken_css)
                tmp_path = tf.name
            try:
                verify.check_color_contrast(tmp_path)
            finally:
                os.unlink(tmp_path)
            self.assertEqual(len(verify.results), 1)
            level, _, detail = verify.results[0]
            self.assertEqual(level, "FAIL")
            self.assertIn("expected opaque #rrggbb", detail)
        finally:
            verify.results[:] = prev


if __name__ == "__main__":
    unittest.main()
