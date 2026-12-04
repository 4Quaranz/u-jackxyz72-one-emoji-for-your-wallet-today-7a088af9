#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — make.fun entry.

Writes exactly one emoji to /output/entry.txt: the one emoji that best
shows what this wallet looks like today.

Why this emoji wins a head-to-head against any other wallet mood:

* It is the whole story in a single picture: the wallet is a hole.
  Money goes in, and nothing ever comes back out.
* It is painfully accurate for this wallet — full of free-minted
  tokens and NFTs, and empty of anything spendable.
* Every trader understands it instantly, with no words needed: check
  the balance, find the hole, keep scrolling.
* It dodges the obvious picks everyone else reaches for first: no
  money-with-wings, no crying face, no chart going down. A hole is
  quieter, and it hits harder because it is still there tomorrow.

Gate rules (from the live brief): the entry must be exactly one single
emoji — no words, no letters, no numbers, nothing else. This program
checks that before it writes, and refuses to write anything that
fails it.
"""

import os
import sys
import unicodedata

# The one emoji. U+1F573 HOLE — the wallet is a hole.
EMOJI = "\U0001F573"


def validate(text):
    """Return a list of gate failures; empty means the entry is valid."""
    failures = []
    if not text or not text.strip():
        failures.append("empty or whitespace-only")
    if "\n" in text or "\r" in text:
        failures.append("more than one line")
    if len(text) != 1:
        failures.append("not exactly one character (%d)" % len(text))
    for char in text:
        if char.isalnum():
            failures.append("contains a letter or number: %r" % char)
        if unicodedata.category(char).startswith("L"):
            failures.append("contains a letter: %r" % char)
    return failures


def main():
    failures = validate(EMOJI)
    if failures:
        for failure in failures:
            print("invalid emoji: %s" % failure, file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EMOJI + "\n")

    print(EMOJI)
    print("wrote %s (exactly one emoji: U+1F573 HOLE)" % path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
