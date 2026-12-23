#!/usr/bin/env python3
"""One Word for Your Wi-Fi Speed Right Now.

Writes a single-word verdict on the current Wi-Fi speed, backed by a
punchy note of seven words, to /output/entry.txt.
"""

import os

# The verdict: one word, then a seven-word note backing it up.
ENTRY = "Telepathic. It loads pages I'm only thinking about."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
