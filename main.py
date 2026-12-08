#!/usr/bin/env python3
"""make.fun "One Bold Line: Crypto and AI Predictions for 2027" entry.

Writes the entry line to /output/entry.txt, or to entry.txt in
MAKEFUN_OUTPUT_DIR when that environment variable is set.
"""

import os
from pathlib import Path

ENTRY_LINE = "In 2027, one AI agent will out-earn every human MEV searcher on Ethereum combined, taking $40M+ through private orderflow deals before December."


def build_line():
    if not isinstance(ENTRY_LINE, str):
        raise TypeError("ENTRY_LINE must be UTF-8 text")
    if not 1 <= len(ENTRY_LINE) <= 200:
        raise ValueError("ENTRY_LINE must be 1-200 characters")
    ENTRY_LINE.encode("utf-8")
    return ENTRY_LINE


def main():
    line = build_line()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
