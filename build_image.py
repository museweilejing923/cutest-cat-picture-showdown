#!/usr/bin/env python3
"""Build the cat entry image: square-crop the direct-gaze Ragdoll photo.

Reads the direct-gaze Ragdoll raw PNG under raw/ (the kitten looking
straight at the camera; falling back to the Ragdoll raw, then the newest
PNG), center-crops it to a square, scales it to at most 1024x1024 and
writes entry.png beside this script. If the saved file is over the
1 MiB gate, it retries at smaller sizes until the file fits.
"""

import glob
import hashlib
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
RAW_GLOB = os.path.join(HERE, "raw", "*.png")
OUT_PATH = os.path.join(HERE, "entry.png")
TARGET_EDGE = 1024
MAX_BYTES = 1_048_576
SIZE_LADDER = (TARGET_EDGE, 896, 768, 640, 512)


def newest_raw():
    """Return the direct-gaze raw PNG (else Ragdoll, else newest), or exit."""
    candidates = glob.glob(RAW_GLOB)
    if not candidates:
        print("error: no raw PNG found under raw/", file=sys.stderr)
        raise SystemExit(1)
    for tag in ("gaze", "ragdoll"):
        tagged = [c for c in candidates if tag in os.path.basename(c)]
        if tagged:
            return max(tagged, key=os.path.getmtime)
    return max(candidates, key=os.path.getmtime)


def square_crop(image):
    """Center-crop an image to the largest centered square."""
    width, height = image.size
    side = min(width, height)
    left = (width - side) // 2
    top = (height - side) // 2
    return image.crop((left, top, left + side, top + side))


def save_at_size(square, size):
    """Resize the square to size x size, save it, return the byte count."""
    resized = square.resize((size, size), Image.LANCZOS)
    resized.save(OUT_PATH, format="PNG", optimize=True)
    return os.path.getsize(OUT_PATH)


def verify_output(expected_size):
    """Reopen entry.png and prove format, dimensions and byte budget."""
    with Image.open(OUT_PATH) as saved:
        if saved.format != "PNG":
            print("error: entry.png is not saved as PNG", file=sys.stderr)
            raise SystemExit(1)
        if saved.size != (expected_size, expected_size):
            print(f"error: entry.png is {saved.size}, expected square", file=sys.stderr)
            raise SystemExit(1)
    digest = hashlib.sha256(open(OUT_PATH, "rb").read()).hexdigest()
    print(f"verified: PNG {expected_size}x{expected_size}, sha256 {digest}")


def build():
    """Run the build: pick a size from the ladder until the file fits."""
    raw_path = newest_raw()
    with Image.open(raw_path) as opened:
        square = square_crop(opened.convert("RGB"))
    print(f"source: {os.path.basename(raw_path)} -> square {square.size[0]}px")
    for size in SIZE_LADDER:
        byte_count = save_at_size(square, size)
        print(f"tried {size}x{size}: {byte_count} bytes")
        if byte_count <= MAX_BYTES:
            verify_output(size)
            print(f"entry.png ready: {size}x{size}, {byte_count} bytes")
            return
    print("error: entry.png still over 1 MiB at smallest size", file=sys.stderr)
    raise SystemExit(1)


if __name__ == "__main__":
    build()
