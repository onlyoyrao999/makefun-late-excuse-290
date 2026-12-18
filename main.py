#!/usr/bin/env python3
"""Write a one-line funniest excuse for being late to work."""
import os
import sys
from pathlib import Path

ENTRY = "My alarm clock filed for unemployment, my coffee called in sick, and my car is in a committed relationship with the driveway."


def check(entry: str) -> str:
    """Gate mirror: single line, 1-160 characters, ends as one sentence."""
    entry = entry.strip()
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(entry)}")
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")
    return entry


def main() -> int:
    entry = check(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)
    print(f"characters: {len(entry)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
