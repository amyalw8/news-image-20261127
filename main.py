#!/usr/bin/env python3
"""Entry for make.fun bounty "Sum up 27 November's world news in one image".

Writes the bundled front-page image to /output/entry.png.
Standard library only, no network access. Decoding fixed base64 text is
Deterministic, so two runs produce byte-identical output. Before writing,
the decoded bytes are checked to be a real PNG of the expected size
(1024x1024), so a damaged entry.png.b64 fails loudly instead of silently
producing a broken image.

The image is bundled as entry.png.b64 (base64 text) instead of a raw PNG
because the repository is uploaded through GitHub's text-only file API.
The decoded bytes are the exact PNG file.
"""

import base64
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png.b64")
DST = "/output/entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def main() -> int:
    with open(SRC, "r", encoding="ascii") as f:
        data = base64.b64decode(f.read())
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit("entry.png.b64 does not decode to a PNG file")
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise SystemExit("decoded PNG has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise SystemExit(
            "decoded PNG is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(DST, "wb") as f:
        f.write(data)
    print("wrote %s (%d bytes, %dx%d)" % (DST, len(data), width, height))
    return 0


if __name__ == "__main__":
    sys.exit(main())
