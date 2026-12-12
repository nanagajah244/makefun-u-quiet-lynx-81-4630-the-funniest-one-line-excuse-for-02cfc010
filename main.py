#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one line to /output/entry.txt: the funniest excuse for being late.

Deterministic: the same line is written on every run, byte for byte.
"""

import os

OUT_PATH = "/output/entry.txt"

EXCUSE = (
    "I got stuck in the lift with a man eating a whole roast chicken, "
    "and frankly I needed to know why."
)


def main() -> None:
    line = EXCUSE.strip()
    if not line or len(line) > 120:
        raise ValueError(f"excuse must be 1-120 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be exactly one line")
    if line != EXCUSE.strip() or not line.isprintable():
        raise ValueError("excuse must be clean printable text")
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
