#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line, Anyone: Advice for a Fresh Start.

Writes one line of advice for someone starting over to /output/entry.txt.
Deterministic, no network or model calls at run time.

The line gives permission to be clumsy on purpose: the hardest part of
starting over is expecting to be good at it immediately, so the advice is
to do one small thing badly today and let being a beginner be allowed.
"""

import os

LINE = (
    "Do one small thing badly today \u2014 starting over means being a "
    "beginner again, and beginners are allowed to be clumsy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
