#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, checkable prediction about how crypto and AI
compound over 2027 to /output/entry.txt (no trailing newline).
"""

import os
from pathlib import Path

# The prediction: specific, dated, and checkable in December 2027.
PREDICTION = (
    "By December 2027, autonomous AI agents will control over $10 billion "
    "in crypto wallets and settle more on-chain transactions than human traders."
)

OUTPUT_DIR = Path(os.environ.get("OUTPUT_DIR", "/output"))
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    # The gate: entry.txt must be UTF-8 text of 1 to 200 characters,
    # not only whitespace. Refuse to write anything that would fail it.
    line = PREDICTION.strip()
    assert 1 <= len(line) <= 200, f"prediction is {len(line)} chars"
    assert "\n" not in line, "prediction must be a single line"
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
