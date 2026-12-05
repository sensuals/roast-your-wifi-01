#!/usr/bin/env python3
"""Roast Your Wi-Fi: write the entry line to /output/entry.txt."""

import os

ENTRY = (
    "My Wi-Fi survived every practice test, then dropped on the final "
    "submit of the real exam and got me flagged as the one cheater who wasn't."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
