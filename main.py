#!/usr/bin/env python3
"""Write one beginner-friendly joke line for the make.fun bounty."""

import os
from pathlib import Path

# Revised for the beginner theme: the pause itself becomes the punchline,
# so the laugh lands on the missing joke rather than a stock diet excuse.
JOKE = (
    "I'm new at jokes, so please laugh at the pause I scheduled "
    "for a punchline I forgot to write."
)

MIN_CHARS = 1
MAX_CHARS = 200


def checked_line(text):
    """Return text only when it satisfies the published gate."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # UTF-8 encodability is part of the gate.
    text.encode("utf-8")
    return text


def main():
    line = checked_line(JOKE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
