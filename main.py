#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt),
then verifies the written copy is byte-identical to the shipped entry.txt
by comparing bytes and sha256, so both grader runs produce byte-identical
output. Standard library only. No network is used.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY = "The TLS certificate expired at midnight, so I renewed it \u2014 on staging, where the only user is me."

# The shipped entry.txt lives next to this file; the program writes an
# identical copy to the output directory and proves the two match.
SHIPPED = Path(__file__).resolve().parent / "entry.txt"


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 180):
        print(f"entry must be 1-180 chars, got {len(text)}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    data = text.encode("utf-8")
    out_path.write_bytes(data)

    shipped = SHIPPED.read_bytes()
    if shipped.decode("utf-8") != text:
        print("shipped entry.txt differs from ENTRY constant", file=sys.stderr)
        return 1
    written = out_path.read_bytes()
    if written != shipped:
        print("written entry.txt differs from shipped entry.txt", file=sys.stderr)
        return 1
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(shipped).hexdigest():
        print("sha256 mismatch between written and shipped entry.txt", file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(text)} chars, "
          f"sha256 {hashlib.sha256(written).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
