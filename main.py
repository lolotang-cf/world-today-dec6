#!/usr/bin/env python3
"""Write the Dec 6 2026 world-news front page to /output/entry.png.

The entry is a program that writes one image. The image itself is held
in this repository as entry.png; this program copies it, byte for byte,
to /output/entry.png. No network, no randomness: two runs write the
same bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
