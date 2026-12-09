"""Dog's Yelp review, written by the dog, about the vet.

The review is one line a dog would leave after a vet visit: it opens with
the star rating, then lists the grievances in the order a dog would rank
them (the smell, the indignity, the bribe), and the last sentence re-reads
the whole visit as an unpaid debt. Two stars because the biscuit was real,
even if it did not settle anything.

Placed into entry-repo/main.py after Doni's explicit go-ahead on
9 Dec 2026; tested grader-style twice and committed.
"""

from pathlib import Path
import os
import sys

VET_REVIEW = (
    "The vet: two stars. Smelled of fear and other dogs, took my "
    "temperature in the worst place, then paid me off with one biscuit. "
    "It does not count."
)

CHARACTER_CAP = 200


def gate_ok(review):
    """True only when the review fits the gate: 1-200 chars, one line."""
    if not 1 <= len(review) <= CHARACTER_CAP:
        return False
    if "\n" in review or review.strip() == "":
        return False
    return True


def output_path():
    """Resolve the grader's output file from the environment."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(folder) / "entry.txt"


def main():
    if not gate_ok(VET_REVIEW):
        sys.stderr.write(
            "gate failed: %d chars (cap %d)\n" % (len(VET_REVIEW), CHARACTER_CAP)
        )
        return 1
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(VET_REVIEW, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
