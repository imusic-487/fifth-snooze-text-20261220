#!/usr/bin/env python3
"""Entry for make.fun: The Funniest One-Line Text From Your Alarm Clock
After the Fifth Snooze.

Writes a single line -- the text your alarm clock sends you after you
have hit snooze for the fifth time -- to entry.txt in the output dir.
"""

import os

LINE = (
    "Fifth snooze. Last night you set me like a person with plans. "
    "The blanket has custody now, the floor is ice, your 9 a.m. sighed."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
    except OSError:
        fallback = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "entry.txt"
        )
        with open(fallback, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
