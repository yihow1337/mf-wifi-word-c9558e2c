#!/usr/bin/env python3
"""Write the competition entry to the output directory.

The entry text lives in entry.txt beside this file (the source of truth).
This program reads it and writes identical bytes to <output>/entry.txt on
every run, where <output> is $MAKEFUN_OUTPUT_DIR or /output. The run is
fully deterministic: no clocks, no randomness, same bytes every time.

ENTRY (for reference; entry.txt is authoritative):
    Retired. Four bars, zero ambition, fat pension.
"""
import os

# Canonical text, mirrored here so the program still works if run from a
# bundle where entry.txt is not shipped beside it.
FALLBACK_TEXT = "Retired. Four bars, zero ambition, fat pension."


def load_entry():
    """Return the entry text, preferring the sibling entry.txt file."""
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
            text = f.read().rstrip("\n")
    except FileNotFoundError:
        text = FALLBACK_TEXT
    return text or FALLBACK_TEXT


def main():
    text = load_entry()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
