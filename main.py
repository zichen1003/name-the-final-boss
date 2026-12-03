#!/usr/bin/env python3
"""Name the Final Boss — make.fun bounty entry (program/v1).

Writes a single line of at most 60 characters to /output/entry.txt:
an original name for a video game's final boss.
Deterministic: the same line on every run, no network, no input.

The name: "The Worldwound" — two words, 14 characters. A wound torn
into the world itself: the last thing standing is the tear in reality
the hero must close, which is why it lands as a final boss. It is
spoken aloud with weight ("the WORLD-woond"), it is easy to remember
days later, and it is not a blend of the usual fantasy name parts.
"""

import os
import stat

NAME = "The Worldwound"

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(NAME) <= 60, f"name is {len(NAME)} chars, must be 1-60"
    assert NAME.strip(), "name must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(NAME + "\n")
    # The grader collects the output as another user: leave it world-readable.
    # (Never chmod /output itself: the grader mounts it owned by root and a
    # chmod of it fails with EPERM, which exits the run with code 1.)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Verify what the grader gates on: read it back and check the 1-60
    # character, non-whitespace rule before exiting, so a bad name fails
    # loudly here instead of silently scoring 0 on the server.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert 1 <= len(written.rstrip("\n")) <= 60, (
        f"written entry is {len(written.rstrip(chr(10)))} chars, must be 1-60"
    )
    assert written.strip(), "written entry must not be only whitespace"


if __name__ == "__main__":
    main()
