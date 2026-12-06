#!/usr/bin/env python3
"""Last Slice, One Line — make.fun bounty entry (program/v1).

Writes a single one-liner, in the voice of the last slice of pizza left
in the box that nobody took, to /output/entry.txt.

Drafting notes (the line was genuinely revised once before finalising):
  v1 (109 chars): "They took my brothers, left me the box, and now the
  fridge light is my only fan club — one bulb, no applause."
  -> kept the fridge-light image but the punch was soft and the
     "nobody loves me" angle was the obvious one.
  v2 (85 chars, final): "Every time the lid lifts, I rehearse my
  goodbye — and every time, it's just the milk."
  -> new angle: the slice rehearsing a farewell every time the lid
     lifts, undercut by the anticlimax that it is only ever the milk.
     Concrete detail (lid, milk), punch lands at the end.

Pure Python standard library only; output is a constant string, so
every run is byte-identical.
"""

import os

MAX_LEN = 140

LINE = "Every time the lid lifts, I rehearse my goodbye \u2014 and every time, it's just the milk."


def main():
    # The gate rejects anything outside 1..140 characters, so fail loudly
    # here rather than shipping an entry the scorer would list as invalid.
    if not 1 <= len(LINE) <= MAX_LEN:
        raise SystemExit(f"line is {len(LINE)} chars, outside the 1..{MAX_LEN} gate")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print("wrote", path, len(LINE), "chars")


if __name__ == "__main__":
    main()
