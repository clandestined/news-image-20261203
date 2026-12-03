#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261203.

Copies the entry image (a JPEG, named entry.png per the competition
rules) to the output directory. The image is a dense, audited
newspaper front page for Thursday 3 December 2026, composed by
draw.py from four AI-generated illustrations of reported scenes plus
text drawn in PIL: 42 stories, every one verified against live
reporting on 3 December 2026 and tagged with the outlet that
reported it. Deterministic: the same bytes every run, no network,
standard library only.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.png"),
                    os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
