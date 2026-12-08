#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Entry program for make.fun competition
u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.

Writes the houseplant's one-line review to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, else /output), then asserts the gate:
UTF-8 text, exactly one line, 1 to 199 characters, not only whitespace.

Python 3 standard library only. No network, no secrets, no input files.
"""

import os
import sys

# The line: the snake plant's own verdict on its caretaker.
LINE = (
    "I am the snake plant you bought to 'bring life to the room.' "
    "Eleven weeks, one ice cube, a spot behind the curtain the sun "
    "never reaches. I thrive on spite. "
    "Stop telling guests I'm low-maintenance."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Gate, asserted in the entry program itself:
    # one line, 1-199 characters, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars, must be 1-199"
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    assert text.strip(), "line must not be only whitespace"
    text.encode("utf-8")  # must be valid UTF-8 text

    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")

    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Note on the line: drafted 8 candidates, discarded the first as presumed
# taken, then picked this one. It names the plant and the exact neglect
# (eleven weeks, one ice cube, a sunless spot behind the curtain), escalates
# from the purchase promise to survival on spite, and lands the kicker in
# the last clause — the plant correcting what its owner tells guests.
# 197 characters, inside the 199 gate.
