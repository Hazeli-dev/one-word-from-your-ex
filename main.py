#!/usr/bin/env python3
"""Print the winning one-word entry.

Entry for make.fun's 'One Word From Your Ex' bounty.
Writes exactly one word — the word an ex would use to describe
the entrant (9 characters, one word, no trailing newline in the
file) — to stdout and to /output/entry.txt for the grader.
No network, no dependencies, no randomness: deterministic,
so every run produces the identical output.
"""

import os

WORD = "Tolerable"  # Finalist Div 28: 24/25 (selection-28.md). Exactly one word.


def main() -> None:
    print(WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
