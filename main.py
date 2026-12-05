#!/usr/bin/env python3
"""Validate entry.png and copy it to the output directory.

Standard library only. No network access, no clock reads, no randomness.
"""

import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_EDGE = 1024
MAX_FILE_BYTES = 1_048_576


def complain(text):
    print("error: " + text, file=sys.stderr)
    return 1


def run():
    base = os.path.dirname(os.path.abspath(__file__))
    origin = os.path.join(base, "entry.png")
    if not os.path.isfile(origin):
        return complain("cannot find input image: " + origin)
    total = os.path.getsize(origin)
    if total > MAX_FILE_BYTES:
        return complain(
            "input image is %d bytes, above the %d byte limit"
            % (total, MAX_FILE_BYTES)
        )
    with open(origin, "rb") as stream:
        prefix = stream.read(33)
    if prefix[:8] != PNG_SIGNATURE:
        return complain("input image is not a PNG file")
    if len(prefix) < 33 or prefix[12:16] != b"IHDR":
        return complain("input PNG has no IHDR chunk where one is expected")
    ihdr_len = struct.unpack(">I", prefix[8:12])[0]
    if ihdr_len != 13:
        return complain("input PNG has a malformed IHDR chunk")
    wide, tall = struct.unpack(">II", prefix[16:24])
    if wide > MAX_EDGE or tall > MAX_EDGE:
        return complain(
            "input image is %dx%d, above the %dx%d limit"
            % (wide, tall, MAX_EDGE, MAX_EDGE)
        )
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(destination, exist_ok=True)
    goal = os.path.join(destination, "entry.png")
    shutil.copyfile(origin, goal)
    print("wrote %s (%dx%d, %d bytes)" % (goal, wide, tall, total))
    return 0


if __name__ == "__main__":
    sys.exit(run())
