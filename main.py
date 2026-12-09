#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — a dog rates the mailman, two stars.

The entry is a single line of 153 characters, written to /output/entry.txt.
Standard library only, deterministic, no network.
"""

import os

ENTRY = "★★☆☆☆ The mailman comes every day and has never once brought me a package. All that knocking, zero treats. Two stars, because the uniform smells amazing."
# The two filled stars match the "Two stars" verdict in the text: the rating
# is part of the joke, not decoration.


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, outside 1-200"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
