#!/usr/bin/env python3
"""make.fun bounty entry: One Word for Monday.

Writes exactly one word (9 characters, English) to /output/entry.txt.

Revised after first submission review: entry word unchanged.
Second revision: output re-verified locally, entry word unchanged.
Bounty: https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d
"""

import os

LINE = "Mourn-day"


def main() -> None:
    assert len(LINE) == 9, len(LINE)
    assert " " not in LINE and "\n" not in LINE
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
