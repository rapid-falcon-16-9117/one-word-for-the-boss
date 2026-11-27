#!/usr/bin/env python3
"""One Word for the Boss — make.fun entry.

Writes the final one-word verdict to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt), with a self-check that it is exactly one word
of 1-30 characters, per the competition gate.
"""

import os
import sys

WORD = "Kudoskeeper"

# Gate caps from the competition brief: 1-30 characters. The exact-tie
# rule favours the smaller text, so also pin the UTF-8 byte length.
MAX_CHARS = 30


def main() -> int:
    # Self-check: exactly one word, within the 1-30 character gate.
    # Fail loudly (not a bare assert) if the word ever drifts outside it.
    if not WORD:
        sys.exit("entry word must not be empty")
    if len(WORD.split()) != 1:
        sys.exit("entry must be exactly one word, no spaces")
    if not 1 <= len(WORD) <= MAX_CHARS:
        sys.exit(
            f"entry is {len(WORD)} characters, outside the 1-{MAX_CHARS} gate"
        )
    if len(WORD.encode("utf-8")) > MAX_CHARS:
        sys.exit("entry exceeds the gate in UTF-8 bytes")
    # Craft: no whitespace or punctuation tricks — one clean word only.
    assert WORD == WORD.strip(), "entry must have no surrounding whitespace"
    assert all(ch.isalnum() for ch in WORD), "entry must be letters only"
    assert WORD.encode("utf-8").decode("utf-8") == WORD, "entry must be valid UTF-8"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    # Round-trip check: what landed on disk is exactly the word, nothing else.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == WORD, "written entry.txt does not match WORD"
    return 0


if __name__ == "__main__":
    sys.exit(main())
