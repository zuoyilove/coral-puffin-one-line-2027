#!/usr/bin/env python3
"""One Line, 2027: write a single bold prediction to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "By October 2027 Bitcoin flips gold's market cap above $250,000, "
    "leaving gold bugs to denounce the bubble from inside a vault "
    "of the slower rock."
)


def main() -> None:
    text = " ".join(ENTRY.split())
    assert text and 1 <= len(text) <= 200, len(text)
    assert text.endswith(".") and text.count(".") == 1, text
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
