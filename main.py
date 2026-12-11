# -*- coding: utf-8 -*-
"""make.fun entry program (bounty 8).

Bounty: Your Dog's One-Line Yelp Review of Living With You
(make.fun slug: u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

Writes the exact draft one-line entry to /output/entry.txt.
The entry text is a DRAFT presented for the owner's approval; it is NOT
yet owner-approved. Do NOT submit until the owner approves the exact text.
Verified at 197 characters (limit 199). No trailing newline is added, so
the file is byte-identical to the draft line.

Character-limit rule (from the bounty gate): /output/entry.txt must be
UTF-8 text of exactly one line, 1-199 characters. This program asserts
that bound before writing, so a miscounted draft fails loudly here
instead of at grading.
"""
import os

# The draft entry line, verbatim. Never edit this string without the
# owner's approval: it is the exact text that will be judged.
ENTRY = "4/5 stars. Human leaves at dawn, comes home smelling of other dogs, and throws like a broken vending machine. But the couch is warm, the belly rubs are elite, and I would renew this lease tomorrow."
MAX_CHARS = 199  # bounty gate: one line, 1-199 characters

def main():
    assert "\n" not in ENTRY, "entry must be exactly one line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, gate is 1-{MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    # newline="" keeps the write byte-exact: no platform newline translation,
    # and no trailing newline is appended, so the file holds exactly ENTRY.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
