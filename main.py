#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint — make.fun entry.

Writes one funny line — the text a houseplant sends after a week
without water — to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Gate: UTF-8 text, 1-160 characters, not only whitespace.
"""

import os
import sys

# The joke: the neglect is not even the worst part — the owner has
# been faithfully watering the fake plant instead. Wounded dignity
# curdles into a relationship burn: replaced by someone
# lower-maintenance.
ENTRY = (
    "Day 7 without water: you watered the fake plant twice, so I'm "
    "not neglected \u2014 I'm being replaced by someone "
    "lower-maintenance."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = ENTRY.strip()

    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > 160:
        print(f"error: entry is {len(text)} chars, over the 160 limit", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    # Write atomically-ish: no trailing newline, judges count raw chars.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
