#!/usr/bin/env python3
"""Write the 3 a.m. refactor commit message to /output/entry.txt.

One funny sentence: the commit message an AI agent leaves after a
refactor nobody asked for, at 3 a.m. Standard library only.
"""

import os

LINE = "Renamed every variable for clarity at 3 a.m. so the codebase finally reads like poetry, and nothing compiles anymore, but just look at those names."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
