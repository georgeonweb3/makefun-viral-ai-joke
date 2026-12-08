#!/usr/bin/env python3
"""Viral AI One-Line Jokes entry: emit the winning joke line.

One fixed AI joke line, whitespace-normalized and checked against
the 1-280 code-point window, is written to ``entry.txt`` in
``$MAKEFUN_OUTPUT_DIR`` (fallback ``/output``). The program uses no
network, clock, or randomness, so repeated runs produce identical
bytes.
"""

import os
from pathlib import Path

ENTRY_LINE = "I changed my password to 'incorrect' so now every time I forget it, the AI reminds me: your password is incorrect."

MAX_CODE_POINTS = 280


def normalized_entry() -> str:
    """Return the entry as one whitespace-normalized line, validated."""
    text = " ".join(ENTRY_LINE.split())
    if not text:
        raise ValueError("entry line is empty after normalization")
    if len(text) > MAX_CODE_POINTS:
        raise ValueError(
            f"entry line is {len(text)} code points; limit is {MAX_CODE_POINTS}"
        )
    return text


def resolve_output_dir() -> Path:
    """Return the judging output directory, creating it if needed."""
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def main() -> None:
    target = resolve_output_dir() / "entry.txt"
    target.write_text(normalized_entry() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
