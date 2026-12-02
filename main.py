#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza (make.fun) — short convincing pitch.

Writes a short pitch of at most 600 characters to /output/entry.txt.
Standard library only.
"""

import os
import sys

ENTRY_TEXT = (
    "One kilo of pizza, 110 grams of protein, zero compromise. The crust is "
    "Greek-yogurt dough \u2014 250g yogurt kneaded with 200g flour \u2014 rolled "
    "thin, brushed with olive oil, and baked until it blisters. Tomato sauce, "
    "150g shredded chicken breast, and 120g mozzarella that bubbles and "
    "browns at the edges, finished with chilli flakes and fresh basil. "
    "That is a full kilo of pizza you actually want to eat, and every "
    "ingredient comes from a normal supermarket. Fifteen minutes in a home "
    "oven at 220\u00b0C and dinner is done \u2014 gym food that tastes like a "
    "Friday night."
)

MAX_CHARS = 600


def main() -> int:
    text = ENTRY_TEXT.strip()
    if not text:
        print("entry text is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    # The pitch must stay one flowing paragraph: no line breaks allowed.
    if "\n" in text or "\r" in text:
        print("entry must be a single paragraph", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    # Read back and confirm the file holds exactly what was intended.
    with open("/output/entry.txt", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("verification failed: file content differs", file=sys.stderr)
        return 1
    print(f"wrote /output/entry.txt ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
