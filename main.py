#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line -- the review a cat would write about its human's life
choices, in the cat's own voice -- to /output/entry.txt.
"""
import os

ENTRY = (
    "One star. She cashed out her 401(k) to open a cat café, "
    "then charged me rent for my own windowsill and billed my "
    "naps as 'ambience.'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
