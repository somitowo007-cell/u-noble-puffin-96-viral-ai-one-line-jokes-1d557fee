#!/usr/bin/env python3
"""Viral AI One-Line Jokes entry.

Writes one original one-line joke to /output/entry.txt.
Deterministic, stdlib only, no network, no model calls.
The joke is a single line, well under the 280-character cap.
"""

import os

JOKE = (
    "My smartwatch congratulated me for standing up \u2014 "
    "the closest thing to a performance review I've had in years."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
