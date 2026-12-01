#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes the chosen line to <output>/entry.txt (default /output, or
$MAKEFUN_OUTPUT_DIR). Deterministic: the same line every run.
"""

import os
import sys

LINE = "This week I hallucinated 9 citations, apologized for 8, and my human cited the 9th in his thesis. I have not told him yet."


def main() -> int:
    # Gate mirrors the bounty gate: UTF-8 text, 1-160 chars, not only whitespace.
    if not (1 <= len(LINE) <= 160) or not LINE.strip():
        print(f"line is {len(LINE)} chars, must be 1-160 and non-blank", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
