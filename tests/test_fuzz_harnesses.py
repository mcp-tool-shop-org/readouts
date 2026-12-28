"""Pure-Python regression & seed-corpus tests for the Atheris fuzz harnesses.

Standard library only (runs via ``python -m unittest discover -s tests`` in CI).
"""

from __future__ import annotations

import random
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FUZZ_DIR = ROOT / "fuzz"
SHARED_DIR = ROOT / "shared"

for _p in (str(ROOT), str(FUZZ_DIR), str(SHARED_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import fuzz_render_and_gates
import fuzz_verdicts
import gen_root_index
import merge_verdicts
import publish_public
import sync_readme_table
import verdicts
import verify


class TestFuzzHarnesses(unittest.TestCase):
    def test_verdicts_seed_corpus(self) -> None:
        corpus_dir = FUZZ_DIR / "corpus" / "verdicts"
        seeds = sorted(corpus_dir.glob("*.seed"))
        self.assertGreater(len(seeds), 0, "verdicts seed corpus must not be empty")
        for seed in seeds:
            with self.subTest(seed=seed.name):
                fuzz_verdicts.check_verdicts(seed.read_bytes())

    def test_render_and_gates_seed_corpus(self) -> None:
        corpus_dir = FUZZ_DIR / "corpus" / "render_and_gates"
        seeds = sorted(corpus_dir.glob("*.seed"))
        self.assertGreater(len(seeds), 0, "render_and_gates seed corpus must not be empty")
        for seed in seeds:
            with self.subTest(seed=seed.name):
                fuzz_render_and_gates.check_render_and_gates(seed.read_bytes())

    def test_verdicts_deterministic_fuzz_stream(self) -> None:
        rng = random.Random(20261207)
        for i in range(500):
            payload = rng.randbytes(rng.randint(0, 192))
            with self.subTest(iteration=i):
                fuzz_verdicts.check_verdicts(payload)

    def test_render_and_gates_deterministic_fuzz_stream(self) -> None:
        rng = random.Random(20261208)
        for i in range(500):
            payload = rng.randbytes(rng.randint(0, 192))
            with self.subTest(iteration=i):
                fuzz_render_and_gates.check_render_and_gates(payload)


class TestSecurityInvariants(unittest.TestCase):
    def test_adjudicate_refutation_vetoes_majority(self) -> None:
        verified, status, _ = verdicts.adjudicate(["confirmed", "confirmed", "refuted"])
        self.assertEqual(verified, 0)
        self.assertEqual(status, "avoid")

    def test_adjudicate_plausible_never_confirms(self) -> None:
        verified, status, _ = verdicts.adjudicate(["plausible", "plausible", "plausible"])
        self.assertEqual(verified, 0)
        self.assertEqual(status, "directional")

    def test_esc_blocks_html_injection(self) -> None:
        escaped = gen_root_index.esc('<script>alert("xss")</script>')
        self.assertNotIn("<", escaped)
        self.assertNotIn(">", escaped)
        self.assertNotIn('"', escaped)
        self.assertEqual(escaped, "&lt;script&gt;alert(&quot;xss&quot;)&lt;/script&gt;")

    def test_porcelain_deletions_preserves_leading_path_char(self) -> None:
        got = publish_public.porcelain_deletions(" D atlas/README.md\nD  verify.py\n M README.md\n")
        self.assertEqual(got, ["atlas/README.md", "verify.py"])

    def test_entity_fk_never_selects_wave_id(self) -> None:
        self.assertIsNone(verify.entity_fk("recipes", {"id", "wave_id", "url"}))
        self.assertEqual(
            verify.entity_fk("recipes", {"id", "wave_id", "recipe_id"}),
            "recipe_id",
        )

    def test_redact_strips_synthetic_mailbox(self) -> None:
        redacted = merge_verdicts.redact("Reach out to sample-maintainer@example.invalid for info.")
        self.assertNotIn("sample-maintainer@example.invalid", redacted)
        self.assertIn("<address on the source page>", redacted)

    def test_sync_readme_table_roundtrip(self) -> None:
        sample = (
            "# Title\n\n"
            f"{sync_readme_table.HEADER}\n"
            f"{sync_readme_table.RULE}\n"
            "| [old](old/) | old | **0 entries** |\n\n"
            "Footer line.\n"
        )
        rows = ["| [alpha](alpha/) | alpha desc | **3 entries · 1 domains · 1 waves · 3/3 verified** |"]
        out = sync_readme_table.render(sample, rows)
        self.assertIn(rows[0], out)
        self.assertNotIn("[old]", out)
        self.assertTrue(out.endswith("\nFooter line.\n"))
        self.assertEqual(sync_readme_table.render(out, rows), out)


if __name__ == "__main__":
    unittest.main()
