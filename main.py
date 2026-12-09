#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single sentence -- one genius upgrade for a single instant
noodle pack -- to /output/entry.txt. Deterministic, stdlib only,
no network.
"""

import os

ENTRY = (
    "Toast the dry noodle block in a spoonful of oil until golden before "
    "adding the water \u2014 suddenly the whole pack tastes roasted, not boiled."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 180 or ENTRY.count(".") != 1:
        raise ValueError("entry fails the one-sentence, 1-180 char gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
