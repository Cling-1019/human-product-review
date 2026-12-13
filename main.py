#!/usr/bin/env python3
"""Writes one line: a product review of being human, closing with stars."""
import os

LINE = "Stunning graphics, awful battery, back pain unlocks at level 30, and the sleep bug never got patched — ★★★☆☆"

assert 1 <= len(LINE) <= 180 and "\n" not in LINE
assert len(LINE.split()) <= 25

def publish_human_review():
    # Battery at 12%; filing this review before the next sleep patch.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as listing:
        listing.write(LINE)
    word_count = len(LINE.split())
    print(f"human review published: {word_count} words, three stars")

def main():
    publish_human_review()

if __name__ == "__main__":
    main()
