#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one original one-line prediction/roast about what AI does to
the author's job by 2027 to /output/entry.txt. Stdlib only.
"""

import os

LINE = (
    "By 2027 I don't write code anymore \u2014 I write apology emails for "
    "the code the AI wrote, and the AI grades my apologies."
)


def main():
    # Gate guard: the sealed scorer only accepts 1-140 characters.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.count(".") <= 1, "line must stand alone as one sentence"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
