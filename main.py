"""Entry for The Easiest Bounty in the World.

Writes one fixed word to /output/entry.txt when that directory
exists, and to entry.txt in the current directory otherwise.
"""

import os

# The entry word: 9 characters, one word, inside the 1 to 280 gate.
WORD = "petrichor"


def main() -> None:
    path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(WORD + "\n")


if __name__ == "__main__":
    main()
