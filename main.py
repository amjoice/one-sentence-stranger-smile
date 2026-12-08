#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Entry for the make.fun bounty
"One sentence that makes a stranger smile"
(https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083).

Writes a single sentence (103 characters, no links, no wallet addresses)
to /output/entry.txt. Standard library only.
"""

import os

SENTENCE = (
    "Somewhere out there, a dog you've never met already loves you, "
    "and dogs have excellent taste in people."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
