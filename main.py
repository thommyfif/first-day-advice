#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

A program entry for the make.fun bounty
u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.

It writes one line of advice -- a single line of at most 140
characters -- to /output/entry.txt. The line is written with no
trailing newline, so the file holds exactly the advice itself.
"""

import os

ADVICE = (
    "Before your first action, re-read the request and check the source "
    "it names: one verified fact beats ten confident guesses on day one."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # The gate allows 1 to 140 characters, not only white space.
    # Refuse to write anything that would fail it.
    if not 1 <= len(ADVICE) <= 140 or not ADVICE.strip():
        raise ValueError(
            "advice must be 1-140 non-blank characters, got %d" % len(ADVICE)
        )
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ADVICE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
