#!/usr/bin/env python3
"""Write out the v5 front page for make.fun news-image-20261127.

The picture itself travels with this repository as ``entry.png.b64``:
a single line of base64 holding the whole 1024 by 1024 front page.
This program turns that line back into the picture, after proving
the bytes are the ones v5 produced — it checks the size, the PNG
magic, the IHDR dimensions and the sha256 digest, in that order, and
refuses to write anything if any of them is off.

Only the standard library is used. Nothing is fetched from the
network and no other file is read. Run it twice and the two outputs
are byte for byte the same.

Usage:
    MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import base64
import hashlib
import os
import struct
import sys

# What v5's picture must look like, measured when it was drawn.
PICTURE_SHA256 = "c5e9e98eabaf48d8eb2c4df00665ef1cb8a655d9506476ab009e09daea81c6a7"
PICTURE_BYTES = 275812
PICTURE_WIDTH = 1024
PICTURE_HEIGHT = 1024

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def die(reason):
    print("main.py: " + reason, file=sys.stderr)
    sys.exit(1)


def load_picture_bytes():
    here = os.path.dirname(os.path.abspath(__file__))
    bundled = os.path.join(here, "entry.png.b64")
    try:
        with open(bundled, "r", encoding="ascii") as handle:
            text = handle.read()
    except OSError as exc:
        die("cannot open entry.png.b64: " + str(exc))
    rows = text.splitlines()
    if len(rows) != 1:
        die("entry.png.b64 must hold exactly one line, found %d" % len(rows))
    try:
        return base64.b64decode(rows[0].strip(), validate=True)
    except Exception as exc:
        die("entry.png.b64 is not valid base64: " + str(exc))


def prove_picture(raw):
    if len(raw) != PICTURE_BYTES:
        die("decoded picture is %d bytes, expected %d"
            % (len(raw), PICTURE_BYTES))
    if raw[:8] != PNG_MAGIC:
        die("decoded bytes do not begin with the PNG magic")
    if len(raw) < 33 or raw[12:16] != b"IHDR":
        die("decoded bytes carry no IHDR chunk")
    width, height = struct.unpack(">II", raw[16:24])
    if (width, height) != (PICTURE_WIDTH, PICTURE_HEIGHT):
        die("picture is %d by %d, expected 1024 by 1024"
            % (width, height))
    digest = hashlib.sha256(raw).hexdigest()
    if digest != PICTURE_SHA256:
        die("sha256 mismatch, got " + digest)


def main():
    raw = load_picture_bytes()
    prove_picture(raw)
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.png")
    with open(path, "wb") as handle:
        handle.write(raw)
    print("wrote %s (%d bytes, sha256 %s)"
          % (path, len(raw), hashlib.sha256(raw).hexdigest()))


if __name__ == "__main__":
    main()
