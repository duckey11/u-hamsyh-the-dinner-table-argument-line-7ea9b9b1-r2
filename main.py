#!/usr/bin/env python3
"""The Dinner Table Argument Line - round 2 entry.

Writes exactly one line to /output/entry.txt.
No external dependencies, no network, no file reads, no randomness.
"""

from pathlib import Path

ENTRY = "I eat dessert first at dinner because the roast my uncle spent five hours on is just the opening act for cake."


def main():
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
