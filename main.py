#!/usr/bin/env python3
"""Write the Moon's one-line review of Earth to /output/entry.txt."""

import os

LINE = (
    "For four billion years I've braked your spin, stretching "
    "six-hour days into twenty-four — and you still say there's "
    "never enough time."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
