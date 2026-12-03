#!/usr/bin/env python3
"""news-image-20261203 entry program.

Validates the shipped poster (entry.png, drawn by the build session) and
stages its exact bytes to the output directory as entry.png. The poster is
checked, never redrawn, so the graded output is deterministic: the same
bytes in, the same bytes out, every run.
"""

import os
import struct
import sys
import zlib

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1 << 20          # 1 MiB
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024

# bytes per pixel for the colour types we accept (bit depth 8 only)
_BYTES_PER_PIXEL = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}


def fail(message):
    print("main.py: " + message, file=sys.stderr)
    raise SystemExit(1)


def read_chunks(data):
    """Yield (type, payload) for every chunk after the signature."""
    offset = len(PNG_SIGNATURE)
    while offset < len(data):
        if offset + 8 > len(data):
            fail("truncated chunk header at offset %d" % offset)
        (length,) = struct.unpack(">I", data[offset:offset + 4])
        ctype = data[offset + 4:offset + 8]
        start = offset + 8
        end = start + length
        if end + 4 > len(data):
            fail("chunk %r overruns the file" % ctype.decode("latin-1"))
        payload = data[start:end]
        (stored_crc,) = struct.unpack(">I", data[end:end + 4])
        actual_crc = zlib.crc32(ctype + payload) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            fail("chunk %r has a bad CRC" % ctype.decode("latin-1"))
        yield ctype, payload
        offset = end + 4
        if ctype == b"IEND":
            break


def validate(data):
    if len(data) > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1 MiB cap" % len(data))
    if data[:8] != PNG_SIGNATURE:
        fail("entry.png does not start with the PNG signature")
    chunks = list(read_chunks(data))
    types = [c for c, _ in chunks]
    if not types or types[0] != b"IHDR":
        fail("first chunk is not IHDR")
    if b"IEND" not in types:
        fail("no IEND chunk")
    ihdr = chunks[0][1]
    if len(ihdr) != 13:
        fail("IHDR is %d bytes, expected 13" % len(ihdr))
    width, height, depth, colour, compression, filtering, interlace = struct.unpack(">IIBBBBB", ihdr)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        fail("image is %dx%d, expected %dx%d" % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT))
    if depth != 8:
        fail("bit depth %d, expected 8" % depth)
    if colour not in _BYTES_PER_PIXEL:
        fail("colour type %d is not one this entry accepts" % colour)
    if compression != 0 or filtering != 0:
        fail("unexpected compression/filter method in IHDR")
    if interlace not in (0, 1):
        fail("unexpected interlace method %d" % interlace)
    if b"IDAT" not in types:
        fail("no IDAT chunk")
    verify_pixel_data(chunks, width, height, colour)
    return width, height, colour


def verify_pixel_data(chunks, width, height, colour):
    """Decompress the IDAT stream and check its length matches the header.

    A PNG whose CRCs pass can still carry a truncated or corrupt pixel
    stream; inflating it and comparing the raw scanline length against what
    the IHDR geometry implies catches that before the file is staged.
    """
    raw = b"".join(payload for ctype, payload in chunks if ctype == b"IDAT")
    try:
        pixels = zlib.decompress(raw)
    except zlib.error as exc:
        fail("IDAT stream does not inflate: %s" % exc)
    expected = height * (1 + width * _BYTES_PER_PIXEL[colour])
    if len(pixels) != expected:
        fail("inflated pixel data is %d bytes, expected %d" % (len(pixels), expected))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    if not outdir and len(sys.argv) > 1:
        outdir = sys.argv[1]
    if not outdir:
        outdir = "/output"
    with open(source, "rb") as handle:
        data = handle.read()
    validate(data)
    os.makedirs(outdir, exist_ok=True)
    target = os.path.join(outdir, "entry.png")
    with open(target, "wb") as handle:
        handle.write(data)
    print("main.py: staged %d bytes to %s" % (len(data), target))


if __name__ == "__main__":
    main()
