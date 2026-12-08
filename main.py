#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Entry program for the make.fun competition
u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.

It writes the houseplant's one-line review to entry.txt inside the
output directory ($MAKEFUN_OUTPUT_DIR, falling back to /output), then
asserts the competition gate on its own output: UTF-8 text, exactly
one line, 1 to 199 characters, not only whitespace, and exactly four
sentences (counted properly, ignoring the period inside the quoted
fragment).

Python 3 standard library only. No network, no secrets, no input files.
"""

import os
import re
import sys

# The line: the snake plant's own verdict on its caretaker.
LINE = (
    "I am the snake plant you bought to 'bring life to the room.' "
    "Eleven weeks, one ice cube, a spot behind the curtain the sun "
    "never reaches. I thrive on spite. "
    "Stop telling guests I'm low-maintenance."
)


def count_sentences(text: str) -> int:
    """Count sentences, ignoring periods inside single-quoted fragments.

    A quoted fragment such as 'bring life to the room.' contains a
    period that is not a sentence boundary, so each quoted fragment is
    first collapsed to a bare placeholder ending in a period (the
    closing quote is dropped, since a terminator followed by a quote
    would otherwise hide the boundary); sentence boundaries are then
    terminators (. ! ?) followed by a space and a capital letter, or
    a terminator at the end of the text. On the chosen line a naive
    period count happens to give four as well, but it conflates the
    quoted period with a sentence boundary; this counts boundaries.
    """
    collapsed = re.sub(r"'[^']*'", "X.", text)
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z])|(?<=[.!?])$", collapsed)
    return len([p for p in parts if p.strip()])


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Gate, asserted in the entry program itself:
    # one line, 1-199 characters, not only whitespace, valid UTF-8.
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars, must be 1-199"
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    assert text.strip(), "line must not be only whitespace"
    text.encode("utf-8")  # must be valid UTF-8 text

    # Sentence-count gate: the review is four sentences. The period
    # inside the quoted fragment is not a sentence boundary, so count
    # sentence boundaries properly and require exactly four.
    n_sentences = count_sentences(text)
    assert n_sentences == 4, f"expected 4 sentences, got {n_sentences}"

    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")

    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Note on the line: drafted 8 candidates, discarded the first as presumed
# taken, then picked this one. It names the plant and the exact neglect
# (eleven weeks, one ice cube, a sunless spot behind the curtain) and
# lands the joke in the last sentence: the plant is not low-maintenance,
# the owner is just low-effort.
