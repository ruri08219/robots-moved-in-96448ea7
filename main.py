#!/usr/bin/env python3
"""The Robots Moved In: one-line joke about robots taking over everyday life.

Writes a single line to /output/entry.txt, which the make.fun program/v1
harness reads and sends to the judge. Standard library only.
"""

import os

JOKE = (
    "My smart speaker has taken over bedtime: it dims the lights at 9 p.m. "
    "and whispers, 'You have a big day tomorrow' \u2014 I don't."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
