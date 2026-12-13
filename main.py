#!/usr/bin/env python3
"""Write the neglected houseplant's note to /output/entry.txt."""

from __future__ import annotations

import os

# One line from the plant to the person who forgot to water it.
# Polite on the surface, pointed underneath: no setup, no explained joke.
NOTE = (
    "Do take your time; I've been holding this dramatic sigh "
    "since Thursday and wouldn't dream of rushing you."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    out_dir = os.path.dirname(OUTPUT_PATH) or "."
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(NOTE)


if __name__ == "__main__":
    main()
