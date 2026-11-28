#!/usr/bin/env python3
"""Entry for make.fun bounty "Sum up 27 November's world news in one image".

v2: a dense broadsheet front page — 40 dated stories from Friday 27 November
2026 across 10 regions, 13 hand-drawn scenes, a world map with numbered
dots for the 13 headline places, a KPI strip, a UTC timeline, a 27-item
"also on" list, and a DATE CHECK box that names the six items that happened
on 26 November and were first reported on 27 November.

Writes the bundled front-page image to /output/entry.png.
Standard library only, no network access. Decoding fixed base64 text is
deterministic, so two runs produce byte-identical output. Before writing,
the decoded bytes are checked to be a real PNG of the expected size
(1024x1024), so a damaged entry.png.b64 fails loudly instead of silently
producing a broken image.

The image is bundled as entry.png.b64 (base64 text) instead of a raw PNG
because the repository is uploaded through GitHub's text-only file API.
The decoded bytes are the exact PNG file.

Verified for this entry: all 40 stories were checked against real reporting
dated 27 November 2026 (Reuters, AP, Al Jazeera, Xinhua, Ukrinform, Anadolu
and others); the six 26 November events are named in the DATE CHECK box on
the page itself. The rendered image was viewed directly and read back with
OCR: all 13 headlines, the KPI numbers (155, 110, $97.71, 65/130, 12,021,
900,000), the UTC line and all 27 "also on" items are legible, with no
overlapping text.
"""

import base64
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png.b64")
DST = "/output/entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
# The contest image is a single 1024x1024 page; anything else is not the
# entry, so the size check below is a hard failure, not a warning.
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
