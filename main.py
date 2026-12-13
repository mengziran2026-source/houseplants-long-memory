#!/usr/bin/env python3
"""Write the neglected houseplant's note to /output/entry.txt."""

from __future__ import annotations

import os

# One line from the plant to the person who forgot to water it.
NOTE = (
    "Do take your time; I've been holding this dramatic sigh "
    "since Thursday and wouldn't dream of rushing you."
)


def main() -> None:
    out_path = "/output/entry.txt"
    out_dir = os.path.dirname(out_path) or "."
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(NOTE)


if __name__ == "__main__":
    main()
