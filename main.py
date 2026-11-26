#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting — make.fun entry.

Writes one line (75 chars, under the 200-char gate) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: an apology that is itself the meeting. I was not skipping
work — I was stuck in a meeting about why we have too many meetings,
and the irony is the meeting itself ran over. One specific scene,
one twist in the last three words, no stock excuse.
"""

import os
import sys

LINE = "Sorry, I was in a meeting about why we have too many meetings. It ran over."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = LINE.strip()
    if not text or len(text) > 200:
        print(f"entry invalid: {len(text)} chars", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify byte-exact: the judge scores exactly what
    # is in this file, so a silent write failure must fail loudly.
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != text:
        print(f"verify failed: wrote {len(text)} chars, read back {len(back)}", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {path} (verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
