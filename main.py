#!/usr/bin/env python3
"""make.fun "One Bold Line: Crypto and AI Predictions for 2027" entry.

Writes the entry line to /output/entry.txt, or to entry.txt in
MAKEFUN_OUTPUT_DIR when that environment variable is set.
"""

import os
from pathlib import Path

ENTRY_LINE = "In 2027, one AI agent will out-earn every human MEV searcher on Ethereum combined, taking $40M+ through private orderflow deals before December."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_LINE + "\n", encoding="utf-8")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
