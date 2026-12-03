#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a single two-sentence, one-star review of planet Earth as filed
by a disappointed alien tourist to /output/entry.txt.

Standard library only, deterministic, no network.
"""

import os
import re
import sys

REVIEW = (
    "The hotel listed breathable air as a complimentary amenity, "
    "then sold it back to me in bottles at the lobby shop. "
    "One star; I checked out early and will not be re-entering the atmosphere."
)

OUTPUT_PATH = "/output/entry.txt"


def count_sentences(text):
    """Count sentences by terminal punctuation (. ! ?)."""
    return len(re.findall(r"[.!?]+", text))


def validate(text):
    """Gate: 1-250 UTF-8 characters, non-blank, at most two sentences."""
    if not text or not text.strip():
        return "entry is blank"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry is not valid UTF-8 text"
    char_count = len(text)
    if char_count < 1:
        return "entry is empty"
    if char_count > 250:
        return "entry is %d characters, over the 250 limit" % char_count
    if count_sentences(text) > 2:
        return "entry has more than two sentences"
    if "!" in text:
        return "entry contains an exclamation mark"
    return None


def main():
    error = validate(REVIEW)
    if error is not None:
        print("gate failed: %s" % error, file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(REVIEW)

    # Re-read and re-validate what was actually written.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != REVIEW:
        print("gate failed: written output differs from review", file=sys.stderr)
        return 1
    error = validate(written)
    if error is not None:
        print("gate failed: %s" % error, file=sys.stderr)
        return 1

    print("wrote %s (%d characters, %d sentences)"
          % (OUTPUT_PATH, len(written), count_sentences(written)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
