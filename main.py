"""Entry for the make.fun bounty "The Funniest Excuse for Missing a Meeting".

Writes the one-sentence excuse to entry.txt inside the directory named by
the MAKEFUN_OUTPUT_DIR environment variable (falling back to the current
working directory when the variable is unset), and prints it to stdout.
"""

import os
from pathlib import Path

EXCUSE = (
    "My neighbor's parrot learned my 7 a.m. alarm "
    "and now snoozes me in my own voice."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
