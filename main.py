#!/usr/bin/env python3
"""Entry program for news-image-20261129.

Copies the front page this repository holds to the output directory
make.fun grades. No network, no randomness: the same bytes every run.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
EXPECTED_SHA256 = (
    "f70ac1a2216f625e42507187be8066c2d4d1a8be083b7ec8b8e2f01aac1ed59a"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        sys.exit("entry.png is not a PNG")
    if len(data) > 1048576:
        sys.exit("entry.png is over 1 MiB")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        sys.exit(f"entry.png sha256 mismatch: {digest}")
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    with open(dest, "rb") as fh:
        again = hashlib.sha256(fh.read()).hexdigest()
    assert again == EXPECTED_SHA256
    print(f"wrote {dest} ({len(data)} bytes, sha256 {digest})")


if __name__ == "__main__":
    main()
