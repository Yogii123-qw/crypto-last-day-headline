"""Entry for The Headline From Crypto's Last Day.

Writes one fixed headline to /output/entry.txt when that
directory exists, and to entry.txt in the current directory otherwise.
"""

import os

# The entry text: 64 characters with the final newline, inside the
# 1 to 200 gate. One headline, deadpan, punch last.
TEXT = (
    "Stablecoin Reserves Revealed as Three Daves Venmoing Each Other\n"
)


def main() -> None:
    path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
