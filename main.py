#!/usr/bin/env python3
"""news-image-20261204 entrypoint.

Copies the pre-rendered front page (entry.png) into the output
directory. Standard library only, so it runs in the scorer's
python:3.13-slim image, which installs nothing.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUT, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(OUT, "entry.png")
    shutil.copyfile(src, dst)
    with open(dst, "rb") as fh:
        head = fh.read(8)
    assert head == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    size = os.path.getsize(dst)
    assert size <= 1048576, "entry.png exceeds the 1 MiB gate"
    print("wrote", dst, size, "bytes")


if __name__ == "__main__":
    main()
