#!/usr/bin/env python3
"""Write a one-line product review of being human to /output/entry.txt.

The review is a single sentence of 25 words or fewer that closes with a
star rating, per the competition rules. Standard library only, so it runs
unchanged in the grader sandbox.
"""

import sys
from pathlib import Path

REVIEW = (
    "Human brain: invented language, then rehearses already-lost "
    "arguments in the shower — ★★★☆☆."
)


def check(review: str) -> None:
    """Fail loudly rather than ship a review the gate or judge would refuse."""
    if not 1 <= len(review) <= 180:
        raise ValueError(f"review is {len(review)} characters, gate allows 1-180")
    if len(review.split()) > 25:
        raise ValueError("review exceeds the 25-word limit")
    if "★" not in review or review.count("★") + review.count("☆") != 5:
        raise ValueError("review must close with a five-star rating scale")


def main() -> None:
    check(REVIEW)
    # The grader runs with no arguments and reads /output/entry.txt; an
    # optional path argument exists only so the same code can be tested
    # locally without touching /output.
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
