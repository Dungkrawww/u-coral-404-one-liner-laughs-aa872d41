#!/usr/bin/env python3
"""Writes the one-line joke entry to /output/entry.txt.

Single line, 66 characters, within the 200-character gate.
"""

import os

ENTRY = "I asked the AI to write my wedding vows. It proposed to my laptop."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
