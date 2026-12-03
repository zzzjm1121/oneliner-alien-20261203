#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a single two-sentence one-star review of planet Earth,
as filed by a disappointed alien tourist, to /output/entry.txt.
The verdict itself is the entry: a complaint about the unusable
shower and the towel charge, ending with a one-star rating.
Standard library only; reads nothing from outside the repo.
"""
import os

REVIEW = (
    "The shower has two taps, H and C, and no combination of the two "
    "produces water a living creature can stand under. "
    "I checked out early, was still charged for the towel, "
    "and give the planet one star."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
