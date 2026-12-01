#!/usr/bin/env python3
"""Cat entry: copy the finished kitten picture to the output folder."""
import hashlib, os, shutil, struct, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY_NAME = "entry.png"
SOURCE = os.path.join(HERE, ENTRY_NAME)
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
IHDR_TAG = b"IHDR"
HEADER_BYTES = 24
CHUNK_SIZE = 65_536
MAX_BYTES = 1_048_576
MAX_EDGE = 1024
def fail(message):
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def png_dimensions(path):
    """Read width and height from the PNG IHDR chunk, stdlib only."""
    with open(path, "rb") as handle:
        header = handle.read(HEADER_BYTES)
    if len(header) < HEADER_BYTES or header[:8] != PNG_MAGIC:
        fail("entry.png is not a PNG file")
    if header[12:16] != IHDR_TAG:
        fail("entry.png has no IHDR chunk after the PNG signature")
    width, height = struct.unpack(">II", header[16:24])
    if width <= 0 or height <= 0:
        fail("entry.png declares a non-positive dimension")
    return width, height
def digest(path):
    """SHA-256 of a file, read in fixed-size chunks."""
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(CHUNK_SIZE), b""):
            hasher.update(chunk)
    return hasher.hexdigest()
def check_dimensions(path):
    """Both edges of the picture must fit the 1024-pixel gate."""
    width, height = png_dimensions(path)
    if width > MAX_EDGE or height > MAX_EDGE:
        fail("entry.png exceeds 1024x1024 pixels")
    return width, height
def check_source():
    """The finished picture beside main.py must pass every gate."""
    if not os.path.isfile(SOURCE):
        fail("entry.png is missing beside main.py")
    if os.path.getsize(SOURCE) > MAX_BYTES:
        fail("entry.png is larger than 1 MiB")
    check_dimensions(SOURCE)
def main():
    """Copy the validated picture out and prove the copy is identical."""
    check_source()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, ENTRY_NAME)
    shutil.copyfile(SOURCE, target)
    if digest(target) != digest(SOURCE):
        fail("copied entry.png does not match the source bytes")
    check_dimensions(target)
if __name__ == "__main__":
    main()
