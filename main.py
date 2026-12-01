# cutest-cat-picture-01 — "Tiny Yawn in a Too-Small Box"
# A program that writes one AI-generated picture of a cat to /output/entry.png.
# The image is a tiny fluffy ginger kitten squeezed into a cardboard box that
# is slightly too small for it, caught mid-yawn with huge amber eyes on the
# camera, in warm golden-hour light. Standard library only; no network.
# Run locally: mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
import shutil
import sys

IMAGE = "image.jpg"  # the kitten, 1024x1024 JPEG, beside this file
MAX_BYTES = 1048576  # the gate's cap on the written image


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, IMAGE)
    with open(src, "rb") as f:
        magic = f.read(3)
    if magic != b"\xff\xd8\xff":
        print(f"gate: {IMAGE} is not a JPEG (magic {magic.hex()})", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, out)
    size = os.path.getsize(out)
    print(f"wrote {out} ({size} bytes)")
    if size > MAX_BYTES:
        print(f"gate: image is {size} bytes, over the {MAX_BYTES} cap", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
