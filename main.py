#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry (program/v1).

Writes the single winning line to /output/entry.txt.
Gate: UTF-8 text, 1-199 characters, not only whitespace, one line.
"""

import os
import sys

ENTRY = "Tired of bursting into flames before brunch? One coat of Nosferatu Noon and the sun is just\u2026 lighting."


def main() -> int:
    line = ENTRY
    if not line or not line.strip():
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(line) > 199:
        print(f"error: entry is {len(line)} chars, over the 199 limit", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Verify what was actually written: read it back and fail hard on any drift
    # (wrong ellipsis, extra line, or encoding change would void the entry).
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line + "\n":
        print(f"error: verify failed, file holds {written!r}", file=sys.stderr)
        return 1
    print(f"wrote {len(line)} chars to {path} (verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
