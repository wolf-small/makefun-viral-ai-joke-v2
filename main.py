#!/usr/bin/env python3
"""Writes a single one-line AI joke to entry.txt in the output directory.

Entry for make.fun's "Viral AI One-Line Jokes" bounty. The grader runs this
program and compares the single line it writes against other entries.
"""

import os
import stat
import sys

JOKE = (
    "AI doesn't hallucinate - it just confidently cites sources from a "
    "parallel universe where it was right all along, and honestly that "
    "universe sounds nicer."
)


def main() -> int:
    # Self-check: exactly one line, 1-280 characters.
    assert "\n" not in JOKE and "\r" not in JOKE, "joke must be a single line"
    assert 1 <= len(JOKE) <= 280, f"joke must be 1-280 chars, got {len(JOKE)}"
    assert JOKE == JOKE.strip(), "joke must not have leading/trailing space"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Write fresh (truncate any previous file), UTF-8, single line.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")

    # Make the file itself readable (0644). Never touch the output directory.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
