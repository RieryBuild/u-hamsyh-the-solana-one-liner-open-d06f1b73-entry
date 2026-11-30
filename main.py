#!/usr/bin/env python3
"""Solana one-liner entry for make.fun's The Solana One-Liner Open.

Writes the entry line to <output-dir>/entry.txt (default /output, or the
path in argv[1] / OUTPUT_DIR). Pure standard library, deterministic: the
same line on every run, byte for byte.
"""
import os
import sys

LINE = "Fifty thousand fans buy tickets at once and nobody queues \u2014 on Solana, the whole crowd is inside before the first song starts."


def validate(line: str) -> None:
    """Mirror the sealed scorer's gate: UTF-8 text, 1-200 chars, not blank."""
    if not line.strip():
        raise SystemExit("entry line is blank")
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"entry line is {len(line)} chars, must be 1-200")
    line.encode("utf-8")


def main() -> int:
    validate(LINE)
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"{LINE} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
