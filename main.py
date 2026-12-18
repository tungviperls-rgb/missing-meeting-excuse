#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest Excuse for Missing a Meeting.

Writes the single winning sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt), validates the brief's limits
(one sentence, one line, at most 19 words for margin under the
20-word cap), and prints word/character/byte counts.
Standard library only.
"""

import os
import stat
import sys

ENTRY = "Sorry, a goose claimed my parking spot at 8:55 and, frankly, he outranked me."
MAX_WORDS = 19


def validate(text):
    """Raise ValueError if the entry breaks the brief's limits."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must use single spaces so word counts stay unambiguous")
    if not text.isascii():
        raise ValueError("entry must be plain ASCII so char and byte counts agree")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry has {len(words)} words, limit is {MAX_WORDS}")
    sentence_enders = sum(text.count(mark) for mark in ".!?")
    if sentence_enders != 1 or not text.endswith((".", "!", "?")):
        raise ValueError("entry must be exactly one sentence")
    return words


def main():
    words = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)
    print(f"words={len(words)} chars={len(ENTRY)} bytes={len(ENTRY.encode('utf-8'))}")
    print(f"wrote {output_path} (mode 0644)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
