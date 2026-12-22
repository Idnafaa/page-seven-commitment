#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The printer explains the 11:58 jam, in its own voice.

Eight excuses were drafted and scored on petty detail, machine
voice and punchline; the winner below is a sharpened hybrid: the
filename nobody believed, the deadline it could smell, and the
one page it chose to eat.
"""

import os
from pathlib import Path

# Gate: entry.txt must hold 1..160 UTF-8 characters, one line.
CHAR_BUDGET = 160

# Built from beats so the timing detail and the sting stay put:
# setup (the filename), motive (the deadline), crime (page 7),
# then the printer's petty moral in the back half.
BEATS = (
    'I read "FINAL_v9_REAL_FINAL" at 11:58,',
    "smelled your midnight deadline,",
    "and ate page 7, the signature page",
    "\u2014 one of us had to commit.",
)

EXCUSE = " ".join(BEATS)


def destination() -> Path:
    """entry.txt inside MAKEFUN_OUTPUT_DIR, else OUTPUT_DIR, else /output."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        chosen = os.environ.get(variable)
        if chosen:
            return Path(chosen) / "entry.txt"
    return Path("/output") / "entry.txt"


def assert_gate(text: str) -> str:
    """Refuse to ship anything the sealed scorer would call invalid."""
    if text != text.strip() or "\n" in text:
        raise ValueError("the excuse must be exactly one trimmed line")
    if not 1 <= len(text) <= CHAR_BUDGET:
        raise ValueError(f"{len(text)} chars is outside 1..{CHAR_BUDGET}")
    for anchor in ("11:58", "signature page", "commit"):
        if anchor not in text:
            raise ValueError(f"missing anchor: {anchor}")
    return text


def main() -> None:
    line = assert_gate(EXCUSE)
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    print(f"entry.txt written: {len(line)}/{CHAR_BUDGET} chars")


if __name__ == "__main__":
    main()
