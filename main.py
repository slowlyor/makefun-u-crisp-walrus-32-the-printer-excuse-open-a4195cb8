"""The Printer Excuse Open — one line, one laugh.

Writes a single excuse for a printer that dies the moment a deadline
appears. Standard library only, deterministic, no network.
"""

import os

EXCUSE = (
    "The printer was fine all month \u2014 then it heard the word "
    "'deadline' and went on strike on the spot."
)

MAX_CHARS = 160


def main():
    # The gate allows 1-160 UTF-8 characters; refuse anything outside it
    # rather than shipping a line the judge will never see.
    line = EXCUSE.strip()
    if not line or len(line) > MAX_CHARS:
        raise ValueError(
            "excuse must be 1-%d characters, got %d" % (MAX_CHARS, len(line))
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
