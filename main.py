#!/usr/bin/env python3
"""Entry generator for the 'One Word for Your Wi-Fi Speed Right Now' bounty.

Running this script produces the submission text and stores it in
/output/entry.txt, creating that folder first when it is missing.
"""

from pathlib import Path

# One word for the speed, followed by the short note that sells it.
TEXT = "Telepathic. It loads pages I'm only thinking about."


def write_entry() -> Path:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(TEXT + "\n", encoding="utf-8")
    return destination


if __name__ == "__main__":
    write_entry()
