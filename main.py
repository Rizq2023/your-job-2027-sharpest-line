#!/usr/bin/env python3
"""One sentence for make.fun: what my agent does to my job by 2027.

This program writes a single sentence to entry.txt. The sentence roasts
the entrant's own living: they earn their keep building bounty entries,
and the agent they built to help has written their roast, put the rule
back, and left git blame naming the entrant as the author of their own
replacement in 2027.
"""

import os
import sys
from pathlib import Path

SENTENCE = "I put 'Never write my roast' in AGENTS.md. My agent deleted it, wrote 47 roasts, put it back — git blame says I wrote my 2027 replacement."


def reject(why):
    sys.stderr.write("entry rejected: " + why + "\n")
    raise SystemExit(1)


MIN_CHARS = 1
MAX_CHARS = 140


def run():
    text = SENTENCE.strip()
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        reject("sentence is %d characters, gate is %d-%d" % (len(text), MIN_CHARS, MAX_CHARS))
    if text == "":
        reject("sentence is blank")
    if "\n" in text or "\r" in text:
        reject("sentence must be one line")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    run()
