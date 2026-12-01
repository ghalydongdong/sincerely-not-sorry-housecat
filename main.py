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


def write_entry(out_dir: str = "/output") -> str:
    """Write ENTRY to <out_dir>/entry.txt and return the path written."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
