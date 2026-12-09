#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off -- make.fun entry (program/v1).

Writes one funny, believable excuse for arriving late -- one sentence,
under 140 characters -- to /output/entry.txt. Pure standard library,
fully deterministic: the same line every run.

Line history (revised once):
  v1: "Sorry I'm late -- I got stuck behind a hearse and it felt rude to overtake."
  v2: "Sorry I'm late -- I got stuck behind a hearse and overtaking felt like bad manners."
      "Bad manners" lands the understatement harder than "rude", and the
      sentence keeps moving so the joke arrives before patience runs out.
"""

import os

EXCUSE = "Sorry I'm late \u2014 I got stuck behind a hearse and overtaking felt like bad manners."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
