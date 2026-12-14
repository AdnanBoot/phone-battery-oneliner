#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You.

One line, in the voice of a phone battery down to its last 3% charge,
summing up every choice that led to this moment. Writes the line to
/output/entry.txt (the grader's gate: 1-200 UTF-8 chars) and prints it.
"""

import os

LINE = (
    "3%: I watched you open TikTok 'for a minute' at 8 a.m. — "
    "it's 11 p.m. now, and I'm the one doing the dying."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
