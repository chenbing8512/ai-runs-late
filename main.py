#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late - make.fun bounty entry.

The program writes the funniest excuse an AI assistant can offer
for being late to work to /output/entry.txt: a single short line
under 140 characters, in the assistant's own voice. The line is a
constant in this file: no input is read, no network is used, and
every run writes the same text, byte for byte.

The excuse: stuck in a meeting with itself, kept asking follow-up
questions.
"""

import os

TEXT = (
    "Sorry I'm late \u2014 I was stuck in a meeting with myself, and I kept "
    "asking follow-up questions."
)


def main():
    # Gate: one line, 1-140 characters.
    assert 1 <= len(TEXT) <= 140, "line must be 1-140 characters"
    assert TEXT.count(".") == 1 and TEXT.endswith("."), "line must be one sentence"
    assert TEXT.startswith("Sorry"), "line must open as an apology"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
