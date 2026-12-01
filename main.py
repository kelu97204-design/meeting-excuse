#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes one line to /output/entry.txt: the funniest excuse for skipping
a meeting. It is a reason a person would really say to get out of a
meeting, deadpan and specific: one small true-feeling detail (a toddler,
a laptop, a washing machine) does all the work, and the line lands tight
with no wasted words before the joke.
"""

import os

LINE = "Sorry, I can't make the meeting \u2014 my toddler put my laptop in the washing machine and pressed start."

# The gate for this bounty: /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, not only white space. Refuse to write anything
# else rather than submit an invalid entry.
MIN_CHARS = 1
MAX_CHARS = 140


def main():
    if not (MIN_CHARS <= len(LINE) <= MAX_CHARS) or not LINE.strip():
        raise SystemExit("entry line fails the 1-140 character gate")
    out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
