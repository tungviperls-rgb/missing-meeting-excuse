#!/usr/bin/env python3
"""Write the winning missing-meeting excuse to entry.txt and print it.

Entry for the make.fun bounty
u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65:
one English sentence, at most 20 words, that an employee could say to
their boss after completely forgetting an important meeting.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry, I was in the Zoom waiting room as 'Galaxy Tab A7' "
    "and nobody let the tablet in."
)

MAX_WORDS = 19


def check(entry: str) -> None:
    """Fail loudly if the entry breaks the brief."""
    words = entry.split()
    assert len(words) <= MAX_WORDS, f"{len(words)} words, limit is {MAX_WORDS}"
    assert entry.endswith("."), "entry must end with a full stop"
    sentences = [mark for mark in ".!?" if mark in entry]
    assert sentences == ["."] and entry.count(".") == 1, "entry must be one sentence"
    assert 80 <= len(entry) <= 110, f"{len(entry)} characters, aim is 80-110"
    assert "\n" not in entry and "  " not in entry, "entry must be one clean line"


def main() -> None:
    check(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path(__file__).parent)
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output_path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
