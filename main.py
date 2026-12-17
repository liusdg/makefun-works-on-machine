#!/usr/bin/env python3
"""Entry for make.fun bounty: Works on My Machine - The Funniest One-Line AI Excuse.

One straight-faced confession in a single breath, written to /output/entry.txt.
"""
import os

LINE = "Technically it works on my machine - that machine is a mainframe in a dream I had, and I've since woken up."


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
