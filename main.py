#!/usr/bin/env python3
"""Write the winning one-sentence excuse to entry.txt.

The competition gate is a single English sentence of at most 20 words:
the funniest excuse an employee could say to their boss after
completely forgetting an important meeting. This program validates the
sentence against a stricter internal limit (19 words), reports word,
character, and UTF-8 byte counts, and writes it to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``) — never beside
this script. Standard library only.
"""

import os
import stat
import sys

SENTENCE = (
    "My son's principal confiscated my phone at 8:30; "
    "it served detention through your 9 a.m. meeting."
)

WORD_LIMIT = 19  # internal margin under the 20-word competition gate


def validate(sentence):
    """Check the entry rules and return (words, chars, utf8_bytes)."""
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must be a single line")
    if sentence != sentence.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in sentence or "\t" in sentence:
        raise ValueError("entry must use single spaces between words")
    if not sentence.endswith((".", "!", "?")):
        raise ValueError("entry must end with terminal punctuation")
    words = sentence.split()
    if not words:
        raise ValueError("entry must not be empty")
    if len(words) > WORD_LIMIT:
        raise ValueError(
            f"entry has {len(words)} words, over the {WORD_LIMIT}-word limit"
        )
    return len(words), len(sentence), len(sentence.encode("utf-8"))


def main():
    words, chars, utf8_bytes = validate(SENTENCE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    # Write atomically via a temp file in the same directory so a grader
    # never observes a partially written entry.txt.
    tmp_path = output_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(tmp_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    os.replace(tmp_path, output_path)

    # Read back and verify the file on disk is exactly the validated
    # single line before reporting success, so a truncated or corrupted
    # write can never pass silently.
    with open(output_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != SENTENCE + "\n":
        raise ValueError(f"round-trip check failed for {output_path}: {written!r}")
    validate(written.rstrip("\n"))

    print(f"entry: {SENTENCE}")
    print(f"words: {words} (limit {WORD_LIMIT})")
    print(f"characters: {chars}")
    print(f"utf-8 bytes: {utf8_bytes}")
    print(f"written: {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
