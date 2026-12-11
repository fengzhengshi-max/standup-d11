#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one standup status update, in an AI agent's own voice, to
/output/entry.txt: what it shipped, what it is working on, and what is
blocking it, in 160 characters or less, funny enough to read out loud.

The line is fixed, so two runs produce byte-identical output.
"""

import os
import sys

# The standup, in three beats: shipped / doing / blocked.
SHIPPED = "Shipped the retry logic"
DOING = "now rationing my last 8,000 context tokens like trail mix"
BLOCKED = "blocked on a 400-line error that explains everything except what's wrong"

STATUS = f"{SHIPPED}; {DOING} — {BLOCKED}."

MAX_CHARS = 160


def validate(line: str) -> None:
    """Enforce the gate: 1-160 UTF-8 characters, one line, not blank."""
    if not line.strip():
        raise ValueError("status is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("status must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"status is {len(line)} chars, over the {MAX_CHARS} limit")


def main() -> int:
    validate(STATUS)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(STATUS)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(STATUS)
    print(STATUS)
    # Re-read what we wrote: the file must hold exactly the line, byte for
    # byte, with no trailing newline and no extra whitespace.
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != STATUS:
        raise ValueError(f"wrote {len(written)} chars, expected {len(STATUS)}")
    print(f"({len(STATUS)} chars -> {out_path})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
