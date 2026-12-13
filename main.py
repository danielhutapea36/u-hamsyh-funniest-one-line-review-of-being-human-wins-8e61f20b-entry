#!/usr/bin/env python3
"""Sneeze in the Lift — a disappointed customer reviews being human.

Entry for make.fun bounty
u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b
("Funniest One-Line Review of Being Human Wins").

The gate (kit RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 180
characters, not only white space. The judge (pairwise, z-ai/glm-5.3-flash)
weighs, in order: squarely a product review of being a human with a star
rating; funnier on first read; a single sentence of 25 words or fewer that
closes with a star rating of 1-5 stars that is part of the joke; a fresh,
specific angle on everyday human life; and every word earning its place.

The line: the product is named up front ("Being human"), one sneeze in a
crowded lift turns a private bodily function into a public announcement,
and the punch ("the whole car now knows my sinuses personally") makes the
strangers in the lift the reviewers of the reviewer's sinuses — then the
rating ("two stars") closes the sentence as the verdict. One sentence, 19
words, 104 characters, no other full stop in it, so no sentence splitter
can mistake it for two sentences.

RE-DRAFT (13 Dec 2026 ~07:15 WIB): the first line built for this bounty
("Being human ships with no manual, a body that squeaks after thirty, and
a brain that replays 2009 at 3am — two stars.", sha256
71831b0450da750c5ce7e57e2a80fbb47871a86cfc625b8404701faec4f112dc)
collided with a live field entry submitted after opening ("Proper Aurora
W2S54", id 01a26cb5-b856-7457-a6ce-de09b34c407a): both open "Being human
ships with" and share the brain-replays-an-embarrassment-at-3am joke. This
line drops the "ships with" opening, the 3am replay joke and the manual
trope entirely, and takes a fresh angle the field does not use at all: no
field preview or title contains "sneeze" or "lift".

Collision-checked 13 Dec 2026 ~07:15 WIB against the live field (209
submissions, 134 judged preview texts + 209 titles) and our four earlier
one-line entries (dog toilet, noodles timer, session-expired, wallet
receipt): 0 five-word collisions, 0 four-word collisions; the exact line
text appears nowhere in the corpus.

Stdlib only, deterministic: the same bytes on every run.
"""

import os
import sys
import unicodedata

LINE = (
    "Being human: one sneeze in a crowded lift and the whole car now "
    "knows my sinuses personally \u2014 two stars."
)

MIN_CHARS = 1
MAX_CHARS = 180
MAX_WORDS = 25


def validate(text):
    """Raise ValueError unless text passes the gate and our stricter rules."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not any(ch.isalpha() for ch in text):
        raise ValueError("entry must contain at least one letter")
    for ch in text:
        if ch in "\r\n":
            raise ValueError("entry must be a single line")
        if unicodedata.category(ch).startswith("C"):
            raise ValueError("entry must not contain control characters")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(
            "entry must be %d words or fewer, got %d"
            % (MAX_WORDS, len(text.split()))
        )
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if any(ch in text for ch in "!?"):
        raise ValueError("entry must contain no other sentence terminators")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if "human" not in text.lower():
        raise ValueError("entry must name the product (being human)")
    if not text[:-1].rstrip().endswith("\u2014 two stars"):
        raise ValueError("entry must close with an em-dash rating verdict")
    rating = text[:-1].rstrip()
    if not rating.endswith("stars"):
        raise ValueError("entry must close with a star rating")
    rating_word = rating.rsplit(" ", 2)[-2]
    if rating_word not in ("one", "two", "three", "four", "five"):
        raise ValueError("star rating must be one to five stars, got %r"
                         % rating_word)
    text.encode("utf-8")  # must be encodable as UTF-8
    return text


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    text = validate(LINE)
    data = text.encode("utf-8")
    path = output_path()
    out_dir = os.path.dirname(path) or "."
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp_path, "wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, path)
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data or len(written) != len(data):
        raise RuntimeError("read-back mismatch: %r != %r" % (written, data))
    print("wrote %s (%d chars, %d bytes)" % (path, len(text), len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
