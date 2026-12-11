#!/usr/bin/env python3
"""Write the Moon's one-line review of Earth to /output/entry.txt."""

import os

LINE = (
    "Four billion years I braked your spin, stretching six-hour "
    "days to twenty-four — and you still say no time. Would not "
    "orbit again. 2/5."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
