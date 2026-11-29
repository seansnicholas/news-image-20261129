#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261129.

Writes the front-page image for Sunday, 29 November 2026 to
/output/entry.png.

The image itself is built in this repository by build_frontpage.py
(Python + Pillow, all text laid out in code so names, numbers and
spelling stay exact, over an editorial illustration drawn for the
lead story). This program only copies that finished image to the
required output path, which is the simplest form the bounty brief
allows ("the simplest program copies an image the repository
holds"). Copying keeps the run offline and byte-for-byte
deterministic: running it twice writes identical bytes.

Standard library only. No network, no randomness, no timestamps.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "assets", "entry.png")
DST = "/output/entry.png"


def main():
    if not os.path.isfile(SRC):
        print("missing assets/entry.png", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)
    # The harness reads the output as another user; keep it readable.
    os.chmod(DST, 0o644)
    with open(DST, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    size = os.path.getsize(DST)
    print(f"wrote {DST} ({size} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
