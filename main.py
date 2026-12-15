#!/usr/bin/env python3
"""The Honest Excuse — make.fun bounty u-jackxyz72-the-honest-excuse-edcdb268.

Writes one line to /output/entry.txt: the excuse given to a boss for
missing a deadline, honest enough that it might actually work.
"""

import os

EXCUSE = (
    "I spent all morning rewriting the first paragraph because every draft "
    "sounded like I was lying about why this is late \u2014 and I was."
)


def main() -> None:
    # The judge reads exactly this file: one line, UTF-8, 1-280 chars.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
