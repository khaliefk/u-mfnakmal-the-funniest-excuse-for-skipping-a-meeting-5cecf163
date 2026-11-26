#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting — entry writer.

Writes one razor-sharp excuse line (1-200 chars) to /output/entry.txt.
Stdlib only. No network, no arguments.
"""

import os
import sys

ENTRY = "My wifi is fine. My will to sit through a meeting about the meeting is not."


def validate(text: str) -> str:
    """Gate: UTF-8 text, 1-200 chars, not whitespace-only, single line.

    Returns the entry stripped of accidental leading/trailing whitespace.
    """
    text = text.strip()
    if not text:
        raise ValueError("entry is empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 200:
        raise ValueError(f"entry is {len(text)} chars, over the 200-char cap")
    text.encode("utf-8")
    return text


def main() -> int:
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"wrote {len(entry)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
