#!/usr/bin/env python3
"""make.fun news-image-20261126 entry point.

The broadsheet for Thursday 26 November 2026 is rendered ahead of time by
draw.py (PIL) and committed beside this file as entry.png. At grade time
this program simply places those exact bytes at /output/entry.png, so the
output is identical on every run. Standard library only.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def destination():
    # The grader reads /output; MAKEFUN_OUTPUT_DIR overrides it locally.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.png")


def main():
    if not os.path.isfile(SOURCE):
        raise SystemExit("entry.png is missing next to main.py")
    target = destination()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(SOURCE, "rb") as src, open(target, "wb") as dst:
        dst.write(src.read())
    print("wrote", target, os.path.getsize(target), "bytes")


if __name__ == "__main__":
    main()
