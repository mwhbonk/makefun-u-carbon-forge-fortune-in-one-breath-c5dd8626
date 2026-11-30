#!/usr/bin/env python3
"""Fortune in One Breath — one line of fortune-cookie wisdom for 2026.

The grader runs this program and reads /output/entry.txt. The line must be
a single sentence, short enough to fit a paper slip, and speak to a life of
screens, speed and uncertainty. It is written deterministically: no network,
no randomness, no clock, no files read — the same bytes on every run.
"""

import os

FORTUNE = (
    "Take one slow breath before you scroll again — "
    "that pause is the only part of your day no algorithm can sell."
)


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(out)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(FORTUNE + "\n")
    print(FORTUNE)


if __name__ == "__main__":
    main()
