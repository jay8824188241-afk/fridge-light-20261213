#!/usr/bin/env python3
"""Fridge-light confession, emitted deterministically.

The bulb keeps a tiny incident log: one leftover, one mumbled excuse,
one innocent party framed by morning.  Before anything is written the
log is audited against the house rules for this bounty.
"""

import sys
from pathlib import Path

# The incident, as witnessed from inside the door seal.
LEFTOVER = "Dad's cold meatloaf"
EXCUSE = "just evening the slice"
SCAPEGOAT = "the dog"

LINE = (
    f"I lit your 3 a.m. raid on {LEFTOVER} — '{EXCUSE},' you mumbled — "
    f"so at breakfast {SCAPEGOAT} gets blamed for your geometry."
)

GATE_LIMIT = 160


def audit(text: str) -> str:
    """Reject anything the sealed gate would reject, plus multi-line drift."""
    if not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > GATE_LIMIT:
        raise ValueError(f"entry is {len(text)} chars, gate is {GATE_LIMIT}")
    # Sanity: the three story beats must survive any future edit.
    for beat in (LEFTOVER, EXCUSE, SCAPEGOAT):
        if beat not in text:
            raise ValueError(f"missing story beat: {beat}")
    return text


def destination(argv: list[str]) -> Path:
    return Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")


def main(argv: list[str]) -> int:
    text = audit(LINE)
    out = destination(argv)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
