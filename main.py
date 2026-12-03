#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — make.fun entry.

Writes exactly one emoji to /output/entry.txt: the low-battery emoji.
The wallet today is running on fumes — a dust balance, one percent left,
still holding on. That is the whole mood: nearly drained, not dead yet.
"""

import os
import sys

EMOJI = "\U0001faab"  # U+1FAAB LOW BATTERY


def main() -> int:
    # The gate allows 1-280 chars; this entry must be exactly one emoji.
    if len(EMOJI) != 1:
        raise ValueError("entry must be exactly one emoji")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EMOJI)
    return 0


if __name__ == "__main__":
    sys.exit(main())
