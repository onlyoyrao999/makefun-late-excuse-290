#!/usr/bin/env python3
"""Write a one-line funniest excuse for being late to work."""
import os
import sys
from pathlib import Path

ENTRY = "My alarm clock filed for unemployment, my coffee called in sick, and my car is in a committed relationship with the driveway."


def main() -> int:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(ENTRY)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
