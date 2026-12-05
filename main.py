#!/usr/bin/env python3
"""Copy the entry image to /output/entry.png.

Reads entry.png from the repository root and writes it to the output
directory (MAKEFUN_OUTPUT_DIR, default /output). Rejects the file if
it is not a PNG, is bigger than the competition allows, or is larger
than 1024x1024 pixels.
"""
import os
import struct
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(src, "rb") as f:
        data = f.read()
    if len(data) > MAX_BYTES:
        sys.exit("entry.png exceeds 1 MiB")
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        sys.exit("entry.png is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        sys.exit("entry.png exceeds 1024x1024")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
