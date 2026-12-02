#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — round 3 entry program.

Writes exactly one pitch line to /output/entry.txt: a single line of
1-199 characters, no line break, no trailing newline.

The pitch (chosen from three candidates, see VARIANTS.md): a penguin
in a tuxedo has never seen itself, so the cube is sold as the only
mirror on the berg — vanity as the reason to buy, no snow/cold/fish
cliche in sight.

Deterministic, stdlib only: no network, no randomness, no clock, no
environment input. The same bytes come out on every run.
"""

import os
import sys

PITCH = (
    "Every penguin wears a tuxedo and none of you owns a mirror \u2014 "
    "this cube is polished, portable, and the only way you'll ever "
    "see how good you look."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def validate_pitch(text):
    """Enforce the competition gate before writing anything."""
    if not isinstance(text, str):
        raise TypeError("pitch must be a string")
    if not text.strip():
        raise ValueError("pitch must not be empty or whitespace-only")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "pitch is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("pitch must be a single line, no line breaks")
    if text != text.strip():
        raise ValueError("pitch must not start or end with whitespace")
    if "  " in text:
        raise ValueError("pitch must not waste characters on double spaces")
    return text


def verify_written(path, expected):
    """Re-read what was written and confirm it is byte-identical."""
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != expected:
        raise ValueError("written entry does not match the pitch")
    return written


def main():
    line = validate_pitch(PITCH)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    verify_written(OUTPUT_PATH, line)
    print("wrote %d characters to %s" % (len(line), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
