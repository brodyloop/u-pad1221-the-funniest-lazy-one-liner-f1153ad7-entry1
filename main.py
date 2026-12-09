#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun bounty entry.

Writes one lazy one-liner to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR),
validating the bounty gate first: UTF-8 text, 1-200 characters, a single
line, not only whitespace.
"""

import os
import sys

LINE = "My to-do list has one item: 'do nothing.' I've been putting it off for three days and I'm starting to feel behind."


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(line)}")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Round-trip check: re-read what we wrote and confirm it is exactly
    # the validated line, so a truncated or altered write fails loudly.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError(f"round-trip mismatch in {path}")
    print(f"wrote {len(LINE)} chars to {path} (verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
