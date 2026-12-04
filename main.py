#!/usr/bin/env python3
"""Copy the single-emoji wallet entry to the make.fun output directory.

The entry is exactly one emoji in entry.txt. This program copies it
unchanged to $MAKEFUN_OUTPUT_DIR/entry.txt and refuses to run if the
source is missing, too large, or the copy does not come out identical.
Standard library only; no network access.
"""

import os
import shutil
import sys

MAX_BYTES = 1 * 1024 * 1024
SOURCE_NAME = "entry.txt"
DEST_NAME = "entry.txt"


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        fail("MAKEFUN_OUTPUT_DIR is not set")

    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)

    if not os.path.isfile(source):
        fail(f"{SOURCE_NAME} not found next to main.py")

    size = os.path.getsize(source)
    if size > MAX_BYTES:
        fail(f"{SOURCE_NAME} is {size} bytes, over the 1 MiB limit")
    if size == 0:
        fail(f"{SOURCE_NAME} is empty; the entry must be exactly one emoji")

    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, DEST_NAME)
    shutil.copyfile(source, dest)

    with open(source, "rb") as f:
        original = f.read()
    with open(dest, "rb") as f:
        copied = f.read()
    if original != copied:
        fail("copied entry.txt differs from the source; refusing to continue")

    print(f"wrote {dest} ({len(copied)} bytes, byte-identical to {SOURCE_NAME})")


if __name__ == "__main__":
    main()
