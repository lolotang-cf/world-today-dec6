#!/usr/bin/env python3
"""Copy the Dec 6 2026 front-page image into /output/entry.png.

The PNG is stored in this repository as entry.png. This script reads
those exact bytes and writes them to /output/entry.png, nothing more.
It makes no network calls and uses no randomness, so running it twice
produces identical output.
"""

from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
TARGET = Path("/output/entry.png")


def main() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_bytes(SOURCE.read_bytes())


if __name__ == "__main__":
    main()
