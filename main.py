#!/usr/bin/env python3
"""The Printer Apology — one-line printer apology (make.fun entry).

Writes the entry text to /output/entry.txt (exactly 84 characters, no
trailing newline).
"""

import os

ENTRY = "Sorry I voided my own warranty. I read the manual and the fine print. Both said run."
OUT_PATH = "/output/entry.txt"


def main():
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
