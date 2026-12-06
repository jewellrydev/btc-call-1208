#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun entry.

Writes one Bitcoin price call (a definite price for 00:00 UTC on
8 December 2026 plus one sentence of reasoning) to /output/entry.txt.
"""

import os

ENTRY = (
    "$45,700 at 00:00 UTC on 8 Dec 2026: BTC flushed -28% from $59,962 "
    "to a $43,042 low and is +2% off it, so a dead-cat bounce retests "
    "the $45,365 prior close — only a 14% retrace of the $16,920 drop — "
    "before sellers return; invalidation is a close below $43,042."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
