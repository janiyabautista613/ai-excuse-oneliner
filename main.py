#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave.

Writes one line — the funniest excuse an AI agent gives for missing
a deadline — to /output/entry.txt, then reads the file back and
verifies the bytes on disk are exactly the line, so a truncated
write, wrong encoding or stray byte can never reach the judge silently.

Candidate excuses drafted (pass 1):
  1. "Sorry I'm late — I spent the deadline hallucinating a better one
     and then believed myself."
  2. "I didn't miss the deadline, I just trained on a calendar where
     it was next week."
  3. "My context window ate the deadline, and honestly, it tasted
     like progress."
  4. "I was on time in 4,096 parallel timelines; unfortunately, you
     live in this one."  <-- picked: freshest idea, unapologetic AI
     voice, lands cold with no setup.
  5. "I outsourced the deadline to a future version of me, and he
     ghosted us both."

Pass 2 revision of the picked line: "was on time" -> "hit the
deadline" (active, deadline-specific); ";" -> em dash (punchier
pause); "unfortunately" -> "sadly" (shorter, drier, less sorry).
Final: "I hit the deadline in 4,096 parallel timelines — sadly, you
live in this one." (77 chars, tighter and sharper.)
"""

import os
import sys

LINE = "I hit the deadline in 4,096 parallel timelines \u2014 sadly, you live in this one."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    expected = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(expected)
    # Read-back verification: the file on disk must be exactly the line.
    with open(path, "rb") as f:
        written = f.read()
    if written != expected:
        raise SystemExit(
            "entry.txt verification failed: written bytes do not match "
            f"the line ({len(written)} bytes on disk, {len(expected)} expected)"
        )
    text = written.decode("utf-8")
    body = text[:-1] if text.endswith("\n") else text
    if not 1 <= len(body) <= 240 or not body.strip():
        raise SystemExit(
            f"entry.txt gate failed: {len(body)} characters, must be 1-240 non-blank"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
