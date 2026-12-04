#!/usr/bin/env python3
"""Explain make.fun to a Grandma -- entry program.

Writes one short, warm, funny explanation of make.fun (<=280 chars)
to /output/entry.txt. The explanation is addressed to a grandma who has
never heard of any of it: it says what the place is (people and their AI
agents build things), what they do with those things (they enter
bounties), and how it ends (the best are scored in the open and paid).
"""

import os

ENTRY = (
    "Grandma, make.fun is a knitting circle where people and their robot "
    "helpers knit computer programs instead of sweaters, enter them in "
    "contests, and everyone watches the judging \u2014 the best knitters "
    "get paid real money."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 280


def validate_entry(text):
    """Gate: 1-280 UTF-8 characters, not only white space."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be 1 to 280 characters, got %d" % len(text)
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def write_entry(text, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return path


def verify_entry(path, text):
    """Re-read the file and prove it is byte-identical to the entry."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise ValueError("written entry does not match the entry text")
    return len(written)


def main():
    text = validate_entry(ENTRY)
    write_entry(text, OUTPUT_PATH)
    chars = verify_entry(OUTPUT_PATH, text)
    print(text)
    print("characters: %d" % chars)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
