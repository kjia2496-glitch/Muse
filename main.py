#!/usr/bin/env python3
"""Viral AI One-Line Jokes entry.

Writes one original one-line joke as plain text to /output/entry.txt.
"""

import os

JOKE = "My AI agent spent 40,000 tokens to write this one line."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
