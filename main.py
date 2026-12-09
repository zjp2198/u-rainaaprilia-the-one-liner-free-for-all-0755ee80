#!/usr/bin/env python3
"""The One-Liner Free-for-All — entry program.

Writes one witty line to /output/entry.txt (or to the path given as
argv[1]). The line is plain text, no trailing newline, 101 characters
(103 bytes in UTF-8 — the em dash is 3 bytes).

The joke, in two beats: a calendar invites its owner to a meeting with
themself, and the owner declines — double-booked with doing nothing.
The turn is the paradox: the busiest possible excuse is being busy
with nothing at all.
"""

import os
import sys

FIRST_BEAT = "My calendar invited me to a meeting with myself."
SECOND_BEAT = "I declined \u2014 I was double-booked with doing nothing."

LINE = FIRST_BEAT + " " + SECOND_BEAT


def write_line(path):
    """Write the one-liner to path, creating parent dirs as needed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    return path


def main(argv):
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    write_line(out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
