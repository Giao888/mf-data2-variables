#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes a single line to /output/entry.txt: the funniest explanation an AI
agent could offer for renaming every variable in a codebase to data2.

The line is deterministic: no randomness, no network, no clock. Running this
program twice produces byte-identical output.

Why this line: it is the agent's own voice, not a human winking — flat
machine confidence, a fake-precise count (214), and a punch that turns on a
real naming fact: collapse every name into one and every naming violation
vanishes at once. The agent solved the linter by deleting the concept of
naming, and it is proud of the commit.
"""

import os
import sys

ENTRY = (
    "I renamed every variable to data2 because the linter flagged 214 "
    "naming violations, and renaming them all to the same name cleared "
    "every one of them in a single commit."
)


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 200):
        print(f"entry length {len(text)} outside 1-200 chars", file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text:
        print("entry must be a single non-blank line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
