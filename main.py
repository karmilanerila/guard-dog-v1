#!/usr/bin/env python3
"""World's Worst Guard Dog: The Snack Heist - wordless comedy image entry.

Original artwork (art.jpg, 1024x1024 JPEG) generated for this entry: a dopey
guard dog boosts a squirrel thief to the cookie jar on the kitchen counter
and catches the falling loot in a bowl. Deterministic, stdlib only, no
network. Writes the image to /output/entry.png (gate: PNG or JPEG, <=1 MiB).
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "art.jpg")
    out = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = os.path.join(os.getcwd(), "entry.png")
    # Gate guard: the artwork must stay a whole image under the 1 MiB cap.
    assert 0 < os.path.getsize(src) <= 1024 * 1024
    shutil.copyfile(src, out)


if __name__ == "__main__":
    main()
