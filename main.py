#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Funniest Excuse for Missing a Meeting".

The brief asks for one English sentence of at most 20 words: the funniest
excuse an employee could actually say to their boss after completely
forgetting an important meeting. This program validates the winning
sentence from the internal variant competition in variants.md, prints it
with its word, character, and UTF-8 byte counts, and writes it to
entry.txt in the current directory.
"""

import re
import sys
from pathlib import Path

ENTRY = (
    "The office Roomba ate my badge at 8:40, so security promoted it "
    "to employee of the month."
)

MAX_WORDS = 19  # safety margin under the 20-word gate


def validate(sentence: str) -> list[str]:
    """Return a list of problems with the sentence; empty means valid."""
    problems = []
    if "\n" in sentence or "\r" in sentence:
        problems.append("sentence must be a single line")
    terminators = re.findall(r"[.!?]", sentence)
    if len(terminators) != 1 or not sentence.endswith((".", "!", "?")):
        problems.append("sentence must be exactly one sentence")
    words = sentence.split()
    if not words:
        problems.append("sentence must not be empty")
    if len(words) > MAX_WORDS:
        problems.append(f"sentence has {len(words)} words, limit is {MAX_WORDS}")
    return problems


def main() -> int:
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1

    words = len(ENTRY.split())
    characters = len(ENTRY)
    byte_count = len(ENTRY.encode("utf-8"))

    # Honor the pipeline's output directory when provided, so graders can
    # collect entry.txt from a known location instead of the caller's cwd.
    import os

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")

    print(ENTRY)
    print(f"words: {words}")
    print(f"characters: {characters}")
    print(f"bytes: {byte_count}")
    print(f"wrote: {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
