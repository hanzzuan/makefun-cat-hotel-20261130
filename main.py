#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes one line, in a cat's voice, reviewing its human the way a guest
would review a hotel stay: food, bed, staff and service rated inside a
single line, with the joke carried in that line.
"""

import os

LINE = (
    "Food: superb. Bed: his lap, warm. Staff: one nervous man who moves "
    "while I sleep on him. Docked a star. Would stay forever."
)


def main():
    # The gate only accepts 1-159 characters, so refuse to write a bad line.
    if not 1 <= len(LINE) <= 159 or not LINE.strip():
        raise ValueError("review line fails the 1-159 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
