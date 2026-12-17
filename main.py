"""make.fun bounty entry: One Image - A Friendly Robot Trying to Bake Bread.

Writes the prepared 1024x1024 image to /output/entry.png using only the
Python standard library. The image is bundled as entry.png in this repo;
no network access is needed.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    out = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    if not os.path.exists(src):
        print(f"missing bundled image: {src}", file=sys.stderr)
        return 1
    shutil.copyfile(src, out)
    size = os.path.getsize(out)
    print(f"wrote {out} ({size} bytes)")
    assert size <= 1_048_576, "entry.png must be <= 1 MiB"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
