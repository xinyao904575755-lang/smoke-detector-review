#!/usr/bin/env python3
"""Smoke Detector Restaurant Review.

Writes a one-line restaurant review, written by the kitchen smoke
detector that watched dinner burn, to /output/entry.txt.
Deterministic: the review is a fixed string, no randomness, no network.
"""

import os

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 Ambience: thick smoke. "
    "Service: the chef waved a tea towel at me. "
    "Food: a chicken that had already been to hell and back."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = REVIEW.strip()
    if not (1 <= len(text) <= 180):
        raise ValueError(f"review must be 1-180 characters, got {len(text)}")
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Verify the written file reads back exactly as intended.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text + "\n":
        raise RuntimeError("output verification failed: content mismatch")


if __name__ == "__main__":
    main()
