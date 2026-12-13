#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. — entry program.

Writes one hand-written line, spoken by the fridge light at 3 a.m.,
to /output/entry.txt (or $OUTPUT_DIR/entry.txt). The line names the
leftover being eaten, the excuse mumbled in the moment, and who gets
blamed at breakfast, then turns on its last clause: the label never
said "eat me" — it said "Dad", in the eater's own handwriting, so
the excuse and the blame collapse together.

The text is fixed and deterministic. Before writing, it is checked
against the competition gate: UTF-8 text of 1-160 characters, a
single line, not only whitespace.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

ENTRY = (
    "At 3 a.m. I lit you eating Dad's cold meatloaf sandwich, "
    "mumbling 'label said eat me,' blaming Mia at breakfast "
    "\u2014 the label said 'Dad,' in your handwriting."
)

MIN_CHARS = 1
MAX_CHARS = 160


def gate_problems(text: str) -> list[str]:
    """Return every way `text` breaks the gate; empty means it passes."""
    problems: list[str] = []
    if not text.strip():
        problems.append("entry is blank or only whitespace")
    if text != text.strip():
        problems.append("entry must not start or end with whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            "entry is %d characters; the gate allows %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        problems.append("entry must not contain control characters")
    # Revision: guard the four beats the judges compare — the light's
    # voice, the leftover, the mumbled excuse, and the breakfast blame
    # must all stay explicit if the line is ever edited again.
    for beat in ("3 a.m.", "meatloaf sandwich", "label said eat me",
                 "blaming Mia at breakfast", "your handwriting"):
        if beat not in text:
            problems.append("entry lost a required beat: %r" % beat)
    return problems


def main() -> int:
    problems = gate_problems(ENTRY)
    if problems:
        for problem in problems:
            print("gate: %s" % problem, file=sys.stderr)
        return 1

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    saved = target.read_text(encoding="utf-8")
    if saved != ENTRY:
        print("gate: entry.txt on disk is not the entry", file=sys.stderr)
        return 1
    problems = gate_problems(saved)
    if problems:
        for problem in problems:
            print("gate on disk: %s" % problem, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (target, len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
