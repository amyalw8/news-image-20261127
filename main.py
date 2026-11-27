#!/usr/bin/env python3
"""Entry for make.fun bounty "Sum up 27 November's world news in one image".

Writes the bundled front-page image to /output/entry.png.
Standard library only, no network access. Decoding fixed base64 text is
deterministic, so two runs produce byte-identical output.

The image is bundled as entry.png.b64 (base64 text) instead of a raw PNG
because the repository is uploaded through GitHub's text-only file API.
The decoded bytes are the exact PNG file.
"""

import base64
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png.b64")
DST = "/output/entry.png"


def main() -> int:
    with open(SRC, "r", encoding="ascii") as f:
        data = base64.b64decode(f.read())
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(DST, "wb") as f:
        f.write(data)
    print("wrote " + DST)
    return 0


if __name__ == "__main__":
    sys.exit(main())
