#!/usr/bin/env python3
"""Vibe Check: one line naming the vibe this codebase gives off.

Generates the single-line entry for the make.fun bounty
"Vibe Check" and writes it to /output/entry.txt
(UTF-8, no trailing newline, mode 0644).

Stdlib only. Run with: python3 main.py
"""

import os
import stat

LINE = (
    "Deep in this codebase, a comment from 2021 says 'temporary fix' "
    "\u2014 it now outranks half the team and nobody dares delete it."
)

MAX_LEN = 199
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """The entry must be exactly one line of 1-199 characters."""
    if not 1 <= len(line) <= MAX_LEN:
        raise ValueError(
            f"entry must be 1-{MAX_LEN} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    # 123 characters: comfortably inside the limit, nothing to trim.


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
