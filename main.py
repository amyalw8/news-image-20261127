#!/usr/bin/env python3
"""Turn entry.png.b64 back into the v6 front page.

The front page for make.fun news-image-20261127, version 6, travels in
this repository as ``entry.png.b64``: one single line of base64. This
script decodes that line and writes the picture out, but only after
checking the decoded bytes are exactly the ones v6 drew. The checks
run in order: the byte count, the PNG signature, the IHDR chunk and
its 1024 by 1024 size, and finally the sha256 digest. Any mismatch
stops the run before a file is written.

Nothing but the standard library is used, nothing is downloaded, and
no file besides entry.png.b64 is read. Running it twice produces two
byte-identical pictures. The output path defaults to /output/entry.png
and can be moved with MAKEFUN_OUTPUT_DIR.

Usage:
    MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import base64
import hashlib
import os
import struct
import sys

EXPECTED_SHA256 = "66700b66cde6c110171cc5c6ab69980ca551740af202408839f56f9e468db5c6"
EXPECTED_BYTES = 271984
EXPECTED_SIZE = (1024, 1024)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fail(message):
    sys.stderr.write("main.py: " + message + "\n")
    raise SystemExit(1)


def read_bundled_line():
    folder = os.path.dirname(os.path.abspath(__file__))
    bundled_path = os.path.join(folder, "entry.png.b64")
    try:
        with open(bundled_path, "r", encoding="ascii") as handle:
            contents = handle.read()
    except OSError as exc:
        fail("cannot read entry.png.b64: %s" % exc)
    lines = contents.splitlines()
    if len(lines) != 1:
        fail("entry.png.b64 must be a single line, found %d" % len(lines))
    try:
        return base64.b64decode(lines[0].strip(), validate=True)
    except Exception as exc:
        fail("entry.png.b64 is not valid base64: %s" % exc)


def check_picture(picture):
    if len(picture) != EXPECTED_BYTES:
        fail("decoded %d bytes, expected %d" % (len(picture), EXPECTED_BYTES))
    if picture[:8] != PNG_SIGNATURE:
        fail("decoded bytes do not start with the PNG signature")
    if len(picture) < 33 or picture[12:16] != b"IHDR":
        fail("decoded bytes have no IHDR chunk")
    width, height = struct.unpack(">II", picture[16:24])
    if (width, height) != EXPECTED_SIZE:
        fail("picture is %d by %d, expected 1024 by 1024" % (width, height))
    digest = hashlib.sha256(picture).hexdigest()
    if digest != EXPECTED_SHA256:
        fail("sha256 mismatch: " + digest)


def main():
    picture = read_bundled_line()
    check_picture(picture)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as handle:
        handle.write(picture)
    print("wrote %s (%d bytes, sha256 %s)"
          % (out_path, len(picture), hashlib.sha256(picture).hexdigest()))


if __name__ == "__main__":
    main()
