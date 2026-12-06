#!/usr/bin/env python3
"""Roast Your Wi-Fi: write the entry line to /output/entry.txt."""

import os

ENTRY = (
    "My Wi-Fi streamed my wedding flawlessly for 40 minutes until 'I do,' "
    "then froze \u2014 200 guests watched a loading spinner marry my wife "
    "instead of me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
