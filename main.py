#!/usr/bin/env python3
"""Entry for make.fun's "Sincerely Not Sorry: A Housecat's One-Line Apology".

Writes the one-line apology to /output/entry.txt (the program/v1 grader
contract for this bounty). The line is 162 characters, inside the
brief's 1-200 character limit.
"""

import os

ENTRY = (
    "I'm sorry your keyboard tastes like coffee now, but you set a warm cup "
    "beside a warm laptop and expected the only honest creature in this "
    "house to choose neither."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
