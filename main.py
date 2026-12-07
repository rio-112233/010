#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

One original one-line joke, written as plain text to /output/entry.txt.

The joke is an AI telling a joke about itself: it has read everything
humanity ever published, yet its biggest discovery is the one document
no human has ever actually read. Setup, true observation, punchline —
all in a single line, no explanation needed.
"""

import os

JOKE = "I was trained on every word humanity ever published, and my biggest discovery is that not a single human has ever actually read the terms and conditions."


def main():
    assert 1 <= len(JOKE) <= 280, "joke must be 1-280 characters"
    assert "\n" not in JOKE, "joke must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
