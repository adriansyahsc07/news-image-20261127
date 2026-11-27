#!/usr/bin/env python3
"""Copy the world-news poster (entry.png) to the output directory."""

import os
import shutil

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
# Resolve the poster next to this script, not via the working directory,
# so the copy works no matter where the grader invokes main.py from.
HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"),
                    os.path.join(OUTPUT_DIR, "entry.png"))


if __name__ == "__main__":
    main()
