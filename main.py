#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entry 2 (total reset).

"First Rain": a tiny grey kitten shelters under one huge green leaf in
gentle golden-hour rain, a single raindrop balanced on its pink nose,
huge round amber eyes looking straight at the viewer.

The picture was AI-generated during this build session and is shipped in
this repository as kitten.png. This program's job is to validate it
against the competition gate (whole PNG, at most 1 MiB, at most
1024 x 1024 pixels) and write it to /output/entry.png, the path the
judge reads. It runs with the standard library only and no network.
"""

import hashlib
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "kitten.png")
OUTPUT = "/output/entry.png"

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_png_dimensions(data):
    """Return (width, height) parsed from a PNG IHDR chunk."""
    if len(data) < 33 or data[:8] != PNG_MAGIC:
        raise ValueError("not a whole PNG file (bad magic)")
    length, chunk_type = struct.unpack(">I4s", data[8:16])
    if chunk_type != b"IHDR" or length != 13:
        raise ValueError("not a whole PNG file (missing IHDR)")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    with open(SOURCE, "rb") as handle:
        data = handle.read()

    if len(data) > MAX_BYTES:
        raise SystemExit(
            "gate fail: image is %d bytes, over the 1 MiB cap" % len(data)
        )
    width, height = read_png_dimensions(data)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise SystemExit(
            "gate fail: image is %dx%d, over the 1024x1024 cap"
            % (width, height)
        )

    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "wb") as handle:
        handle.write(data)

    # Verify the written file: re-read it and confirm it is byte-identical
    # to the validated source, so a partial or corrupted write can never
    # pass silently to the judge.
    with open(OUTPUT, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit("gate fail: written file differs from the source")
    digest = hashlib.sha256(written).hexdigest()

    print("wrote %s (%dx%d, %d bytes)" % (OUTPUT, width, height, len(data)))
    print("sha256: %s" % digest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
