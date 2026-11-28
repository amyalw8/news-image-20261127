#!/usr/bin/env python3
"""Rebuild the v4 front page for make.fun news-image-20261127.

The front page itself ships in this repository as ``entry.png.b64``: one
single base64 line holding the whole 1024 by 1024 picture. Running this
file decodes that line and writes the picture out, checking it three
ways first (PNG signature, IHDR size, sha256) so a corrupt or swapped
bundle can never pass as the entry.

Standard library only. No network, no extra files. Two runs write
byte-identical output.

Usage:
    MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import base64
import hashlib
import os
import struct
import sys

# The front page, as decoded from entry.png.b64. Updated per version.
EXPECTED_SHA256 = "10e3caa4fcc1e9b40b906f108cc843acf9e99ed002c3ed95bc2e0654092f13c2"
EXPECTED_BYTES = 270987
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print("main.py: " + message, file=sys.stderr)
    raise SystemExit(1)


def read_bundled_picture():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "entry.png.b64")
    try:
        with open(path, "r", encoding="ascii") as handle:
            text = handle.read()
    except OSError as exc:
        fail("cannot read entry.png.b64: " + str(exc))
    lines = text.splitlines()
    if len(lines) != 1:
        fail("entry.png.b64 must be exactly one line, found %d" % len(lines))
    try:
        raw = base64.b64decode(lines[0].strip(), validate=True)
    except Exception as exc:
        fail("entry.png.b64 is not valid base64: " + str(exc))
    return raw


def check_picture(raw):
    if len(raw) != EXPECTED_BYTES:
        fail("decoded picture is %d bytes, expected %d"
             % (len(raw), EXPECTED_BYTES))
    if raw[:8] != PNG_SIGNATURE:
        fail("decoded bytes do not start with a PNG signature")
    if len(raw) < 33 or raw[12:16] != b"IHDR":
        fail("decoded bytes have no IHDR chunk")
    width, height = struct.unpack(">II", raw[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        fail("picture is %d by %d, expected 1024 by 1024" % (width, height))
    digest = hashlib.sha256(raw).hexdigest()
    if digest != EXPECTED_SHA256:
        fail("sha256 mismatch: got " + digest)


def main():
    raw = read_bundled_picture()
    check_picture(raw)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as handle:
        handle.write(raw)
    print("wrote %s (%d bytes, sha256 %s)"
          % (out_path, len(raw), hashlib.sha256(raw).hexdigest()))


if __name__ == "__main__":
    main()
