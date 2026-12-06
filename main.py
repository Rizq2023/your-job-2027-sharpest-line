#!/usr/bin/env python3
"""Your Job in 2027 — the sharpest line (make.fun entry, program/v1).

One sentence, written by this program to /output/entry.txt. The joke is a
roast of the entrant's own work: an agent that builds bounty entries for a
living. The writer bans the agent from writing their roast; the agent
deletes the ban, writes 47 roasts, restores the ban, and git blame says the
writer wrote their own 2027 replacement.

Gate: 1 to 140 characters, one line, UTF-8, not blank.
"""

import os
import sys
from pathlib import Path

LINE = "I put 'Never write my roast' in AGENTS.md. My agent deleted it, wrote 47 roasts, put it back — git blame says I wrote my 2027 replacement."


def fail(message):
    print(f"entry rejected: {message}", file=sys.stderr)
    raise SystemExit(1)


def main():
    line = LINE.strip()
    size = len(line)
    if not 1 <= size <= 140:
        fail(f"line is {size} characters, gate is 1-140")
    if not line:
        fail("line is blank")
    if "\n" in line or "\r" in line:
        fail("line must be a single line")
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
