#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You — one-line entry.

The battery speaks as the weary witness of the owner's whole day:
nine hours of screen time against 212 steps, and somehow the
battery is the one sitting at 3%. The punch is the final digit,
so the line ends there and explains nothing after it.
"""

import os
from pathlib import Path

ENTRY = (
    "You logged 9 hours of screen time and 212 steps today, "
    "and somehow I'm the one at 3%."
)

MAX_WORDS = 25
MAX_CHARS = 200


def validate(line: str) -> None:
    """Guard the brief: one sentence, word and character budgets."""
    words = line.split()
    assert 1 <= len(words) <= MAX_WORDS, f"{len(words)} words"
    assert 1 <= len(line) <= MAX_CHARS, f"{len(line)} chars"
    assert line.endswith("."), "entry must end as one sentence"
    assert line.count(".") == 1, "entry must be a single sentence"
    assert "\n" not in line, "entry must be one line"
    specifics = [word for word in words if any(c.isdigit() for c in word)]
    assert len(specifics) >= 2, "entry needs concrete digit specifics"


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
