"""Shared plumbing for the Atheris fuzz harnesses in ``fuzz/``.

Every harness is split in two so the same property checks run everywhere:

* ``check_<target>(data: bytes) -> None`` is pure Python (standard library only).
  It raises ``AssertionError`` when a contract invariant is violated and lets any
  unexpected exception escape. ``tests/test_fuzz_harnesses.py`` drives it over the
  committed seed corpus and deterministic PRNG streams on every platform without
  needing Atheris installed.
* ``TestOneInput(data)`` wraps the check for libFuzzer, and ``main()`` hands it
  to ``atheris.Fuzz()``. Atheris ships Linux wheels only, so on Windows/macOS the
  import is guarded and ``main()`` exits cleanly with an explanation.

Run one harness under Atheris on Linux::

    python fuzz/fuzz_verdicts.py -atheris_runs=100000 fuzz/corpus/verdicts
"""

from __future__ import annotations

import sys
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import TypeVar

FUZZ_DIR = Path(__file__).resolve().parent
_BASE = FUZZ_DIR.parent
ROOT = _BASE if (_BASE / "shared").is_dir() else _BASE.parent
SHARED = ROOT / "shared"

for _p in (str(ROOT), str(SHARED)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

try:  # Atheris ships Linux wheels only; stay importable on all platforms.
    import atheris
except ImportError:  # pragma: no cover - exercised on Windows / macOS
    atheris = None  # type: ignore[assignment]

T = TypeVar("T")


class Provider:
    """Minimal byte-stream consumer compatible with Atheris and pure Python."""

    def __init__(self, data: bytes) -> None:
        self._data = data
        self._pos = 0

    def remaining(self) -> int:
        return max(0, len(self._data) - self._pos)

    def byte(self) -> int:
        if self._pos >= len(self._data):
            return 0
        b = self._data[self._pos]
        self._pos += 1
        return b

    def bool(self) -> bool:
        return (self.byte() & 1) == 1

    def int_in_range(self, lo: int, hi: int) -> int:
        if hi <= lo:
            return lo
        span = hi - lo + 1
        raw = self.byte() | (self.byte() << 8)
        return lo + (raw % span)

    def pick(self, seq: Sequence[T]) -> T:
        return seq[self.int_in_range(0, len(seq) - 1)]

    def raw_bytes(self, max_len: int) -> bytes:
        n = self.int_in_range(0, min(max_len, self.remaining()))
        out = self._data[self._pos : self._pos + n]
        self._pos += n
        return out

    def text(self, max_len: int = 48) -> str:
        return self.raw_bytes(max_len).decode("utf-8", errors="replace")

    def rest_text(self) -> str:
        out = self._data[self._pos :].decode("utf-8", errors="replace")
        self._pos = len(self._data)
        return out


def main(test_one_input: Callable[[bytes], None], argv: list[str] | None = None) -> int:
    """Run ``test_one_input`` under Atheris when installed."""
    if atheris is None:
        print(
            "atheris is not installed; run `python -m unittest discover -s tests` "
            "for pure-Python corpus checks, or install atheris on Linux to fuzz.",
            file=sys.stderr,
        )
        return 0
    args = sys.argv if argv is None else argv
    atheris.Setup(args, test_one_input)
    atheris.Fuzz()
    return 0
