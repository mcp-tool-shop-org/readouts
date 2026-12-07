"""Fuzz harness for ``shared/verdicts.py`` and ``shared/merge_verdicts.py``.

Verifies the core provenance invariants of readouts under arbitrary inputs:

* Adversarial adjudication: any refuting juror vetoes confirmation; confirmation
  requires a strict majority; no empty juror list may verify an entry.
* Lane extraction: ``lane_items`` and ``lane_verdicts`` survive malformed JSON
  structures without raising and normalize slugs/names deterministically.
* Corrections formatting: ``note_with_corrections`` prefixes corrections cleanly.
* Email redaction: ``merge_verdicts.redact`` strips synthetic contact emails and
  is idempotent.
"""

from __future__ import annotations

import json
import re
import sys

from fuzz_common import Provider, main

import merge_verdicts
import verdicts

KNOWN_VERDICTS = (
    "confirmed",
    "confirmed-with-fixes",
    "corrected",
    "supported",
    "solid",
    "refuted",
    "wrong",
    "not-supported",
    "not_supported",
    "avoid",
    "false",
    "plausible",
    "unverified",
    "shaky",
    "stale",
    "",
)

VALID_STATUSES = {"recommended", "directional", "avoid"}


def _check_adjudicate(p: Provider) -> None:
    count = p.int_in_range(0, 7)
    overalls: list[str] = []
    for _ in range(count):
        if p.bool():
            overalls.append(p.pick(KNOWN_VERDICTS))
        else:
            overalls.append(p.text(20).strip().lower())

    verified, status, note = verdicts.adjudicate(overalls)
    again = verdicts.adjudicate(overalls)
    assert (verified, status, note) == again, "adjudicate must be deterministic"
    assert verified in (0, 1), f"unexpected verified={verified!r}"
    assert status in VALID_STATUSES, f"unexpected status={status!r}"
    assert isinstance(note, str) and note, "adjudicate note must be non-empty"

    has_refute = any(o in verdicts.REFUTING for o in overalls)
    confirms = sum(1 for o in overalls if o in verdicts.CONFIRMING)
    if not overalls:
        assert verified == 0 and status == "directional"
    elif has_refute:
        assert verified == 0 and status == "avoid", (
            f"refutation veto violated for {overalls!r}: {(verified, status, note)!r}"
        )
    elif confirms * 2 > len(overalls):
        assert verified == 1 and status == "recommended"
    else:
        assert verified == 0 and status == "directional"


def _check_lane_parsers(p: Provider) -> None:
    raw = p.rest_text()
    try:
        parsed = json.loads(raw)
    except ValueError:
        # Synthesize a structured lane from bytes when raw bytes are not JSON.
        parsed = {
            p.pick(verdicts.ITEM_LISTS): [
                {"name": p.text(16), "slug": p.text(16)},
                p.text(8),
            ],
            p.pick(("cloud_verify", "verify")): {
                "verdicts": [
                    {
                        p.pick(verdicts.NAME_KEYS): p.text(16),
                        "slug": p.text(16),
                        "overall": p.pick(KNOWN_VERDICTS),
                    },
                    "not-a-dict",
                ],
                "jurors": {
                    "seat_a": [
                        {
                            "name": p.text(16),
                            "verdict": p.pick(KNOWN_VERDICTS),
                        }
                    ],
                    "bad_seat": 123,
                },
            },
        }

    if not isinstance(parsed, dict):
        return

    items = verdicts.lane_items(parsed)
    assert isinstance(items, list)
    assert all(isinstance(i, dict) for i in items)

    by_name, by_slug = verdicts.lane_verdicts(parsed)
    assert isinstance(by_name, dict) and isinstance(by_slug, dict)
    for mapping in (by_name, by_slug):
        for key, vals in mapping.items():
            assert isinstance(key, str)
            assert isinstance(vals, list)
            for val in vals:
                assert isinstance(val, str)
                assert val == val.strip().lower()


def _check_corrections_and_redact(p: Provider) -> None:
    note = p.text(32)
    corr: dict[str, str] = {}
    for key in ("claim", "authors", "year", "citation_id"):
        if p.bool():
            corr[key] = p.text(24)

    out = verdicts.note_with_corrections(note, corr if p.bool() else None)
    assert isinstance(out, str)
    if note and not any(corr.values()):
        assert out == note

    # Normalization invariant: only lowercase alphanumerics survive.
    normalized = verdicts.norm(note)
    assert re.fullmatch(r"[a-z0-9]*", normalized) is not None

    # Redaction invariant: idempotent and strips synthetic mailbox literals.
    sample = f"{p.text(24)} contact-test@example.invalid {p.text(24)}"
    once = merge_verdicts.redact(sample)
    twice = merge_verdicts.redact(once)
    assert once == twice, "redact must be idempotent"
    assert "contact-test@example.invalid" not in once
    assert "<address on the source page>" in once


def check_verdicts(data: bytes) -> None:
    p = Provider(data)
    mode = p.int_in_range(0, 2)
    if mode == 0:
        _check_adjudicate(p)
    elif mode == 1:
        _check_lane_parsers(p)
    else:
        _check_corrections_and_redact(p)


def TestOneInput(data: bytes) -> None:
    check_verdicts(data)


if __name__ == "__main__":
    sys.exit(main(TestOneInput))
