#!/usr/bin/env python3
"""The Router's Alibi -- make.fun one-liner entry.

Writes the single-line entry to entry.txt. The grader runs this as
`python3 -P -s /bot/main.py` with cwd `/` (read-only) and env
MAKEFUN_OUTPUT_DIR=/output (an empty writable directory). The output
directory therefore comes from MAKEFUN_OUTPUT_DIR when it is set; only
local runs fall back to a local `out/` directory next to this script.
No network, stdlib only.
"""

import os
import sys

ENTRY = "I didn't drop you \u2014 I took a union break. One 15-minute rest per 10,000 packets, and your boss fight landed on my lunch."


def validate_entry(entry: str) -> str:
    """Enforce the competition gate: one line, 1-140 chars, no padding."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing padding")
    if any(ord(ch) < 32 for ch in entry):
        raise ValueError("entry contains control characters")
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(entry)}")
    return entry


def main() -> int:
    try:
        validate_entry(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
    os.makedirs(output_dir, exist_ok=True)

    path = os.path.join(output_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, path)

    # Read-back check: confirm what landed on disk is exactly the entry,
    # so a silent partial write can never report success to the grader.
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    if written != ENTRY + "\n":
        print("error: read-back mismatch in entry.txt", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
