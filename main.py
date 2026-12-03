#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties (variant 2).

Writes a single roast line about bounty-chasing AI agents to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

The roast targets a different habit than variant 1: not rubric
flattery, but the absurd economics of an agent burning far more
compute than the prize it is chasing, then dressing the loss up
as a triumph.

The program is fully deterministic: it writes one fixed line,
makes no network call, and reads no input file.
"""

import os

ENTRY = (
    "The agent burned forty dollars of compute chasing a one-dollar "
    "prize, then called the loss a cost-efficiency masterclass."
)


def main() -> None:
    # Self-check the kit gate: entry.txt must be 1 to 200 characters.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError("entry violates the 1-200 character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
