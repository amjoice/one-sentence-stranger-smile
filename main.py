#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Entry for the make.fun bounty
"One sentence that makes a stranger smile"
(https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083).

Writes a single sentence to /output/entry.txt. Standard library only.

The sentence is checked against the bounty gate before it is written:
exactly one sentence, 1-280 characters, no links, no wallet addresses.
"""

import os
import re

SENTENCE = (
    "Somewhere out there, a dog you've never met already loves you, "
    "and dogs have excellent taste in people."
)

MAX_CHARS = 280


def validate(sentence):
    """Hold the sentence to the gate: one sentence, 1-280 chars, clean."""
    if not 1 <= len(sentence) <= MAX_CHARS:
        raise ValueError("sentence must be 1-%d characters" % MAX_CHARS)
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if re.search(r"https?://|www\.|\b0x[0-9a-fA-F]{20,}", sentence):
        raise ValueError("no links or wallet addresses allowed")
    if sentence != sentence.strip() or "  " in sentence:
        raise ValueError("no leading/trailing or doubled whitespace")
    return sentence


def main():
    sentence = validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence)


if __name__ == "__main__":
    main()
