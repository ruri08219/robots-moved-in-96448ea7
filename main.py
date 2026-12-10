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


def single_line(text):
    """Guarantee single-line output: reject any embedded newline."""
    line = text.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(single_line(JOKE))


if __name__ == "__main__":
    main()
