"""make.fun bounty entry: One Image - A Friendly Robot Trying to Bake Bread.

Writes the prepared 1024x1024 image to /output/entry.png using only the
Python standard library. The image is bundled as entry.png in this repo;
no network access is needed.
"""
import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = 1024


def validate_png_1024(path):
    """Check path is a valid PNG exactly 1024x1024, stdlib only.

    Reads the 8-byte PNG signature and the IHDR chunk (length, type,
    width, height). Returns an error string, or None when valid.
    """
    try:
        with open(path, "rb") as f:
            head = f.read(33)
    except OSError as exc:
        return f"cannot read {path}: {exc}"
    if len(head) < 33 or head[:8] != PNG_SIGNATURE:
        return f"{path}: not a PNG file (bad signature)"
    length, chunk_type = struct.unpack(">I4s", head[8:16])
    if chunk_type != b"IHDR" or length != 13:
        return f"{path}: missing or malformed IHDR chunk"
    width, height = struct.unpack(">II", head[16:24])
    if width != EXPECTED_SIZE or height != EXPECTED_SIZE:
        return (
            f"{path}: expected {EXPECTED_SIZE}x{EXPECTED_SIZE}, "
            f"got {width}x{height}"
        )
    return None


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    out = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    if not os.path.exists(src):
        print(f"missing bundled image: {src}", file=sys.stderr)
        return 1
    error = validate_png_1024(src)
    if error is not None:
        print(f"invalid bundled image: {error}", file=sys.stderr)
        return 1
    shutil.copyfile(src, out)
    error = validate_png_1024(out)
    if error is not None:
        print(f"invalid output image: {error}", file=sys.stderr)
        os.remove(out)
        return 1
    size = os.path.getsize(out)
    print(f"wrote {out} ({size} bytes)")
    assert size <= 1_048_576, "entry.png must be <= 1 MiB"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
