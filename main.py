#!/usr/bin/env python3
"""news-image-20261126: write the bundled 26 November 2026 news image.

The repository holds entry.png, a 1024x1024 picture summing up the
day's world news. This program copies those exact bytes to the output
directory. No network, no clock, no randomness: every run writes the
same bytes.
"""

import hashlib
import os
import sys
from dataclasses import dataclass
from pathlib import Path

IMAGE_NAME = "entry.png"
SIZE_LIMIT = 1024 * 1024
OUTPUT_ROOT = "/output"
WANTED_SIZE = (1024, 1024)

MAGIC = {
    b"\x89PNG\r\n\x1a\n": "PNG",
    b"\xff\xd8\xff": "JPEG",
}


class BundleProblem(Exception):
    """The bundled image or the output directory is unusable."""


@dataclass
class Bundle:
    data: bytes
    kind: str

    @property
    def digest(self):
        return hashlib.sha256(self.data).hexdigest()

    @property
    def size(self):
        return len(self.data)


def check_png_size(data):
    """Confirm a PNG is 1024x1024 from its IHDR chunk."""
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise BundleProblem("bundled PNG has no readable IHDR chunk")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != WANTED_SIZE:
        raise BundleProblem(
            f"bundled PNG is {width}x{height}, expected "
            f"{WANTED_SIZE[0]}x{WANTED_SIZE[1]}"
        )


def bundled_path():
    return Path(__file__).resolve().parent / IMAGE_NAME


def load_bundle():
    """Read the bundled image and check its type and size."""
    path = bundled_path()
    if not path.exists():
        raise BundleProblem(f"bundled image {IMAGE_NAME} is missing")
    data = path.read_bytes()
    if not data:
        raise BundleProblem(f"bundled image {IMAGE_NAME} is empty")
    if len(data) > SIZE_LIMIT:
        raise BundleProblem(f"bundled image {IMAGE_NAME} is over 1 MiB")
    kind = None
    for magic, label in MAGIC.items():
        if data.startswith(magic):
            kind = label
            break
    if kind is None:
        raise BundleProblem(f"bundled image {IMAGE_NAME} is not PNG or JPEG")
    if kind == "PNG":
        check_png_size(data)
    bundle = Bundle(data=data, kind=kind)
    print(f"bundled image: {kind}, {bundle.size} bytes, "
          f"sha256 {bundle.digest}")
    return bundle


def output_root():
    """Resolve the output directory, creating it when needed."""
    root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", OUTPUT_ROOT))
    try:
        root.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise BundleProblem(f"cannot make output directory {root}: {exc}")
    return root


def publish(bundle):
    """Write the bundle to the output directory and verify the copy."""
    target = output_root() / IMAGE_NAME
    try:
        target.write_bytes(bundle.data)
    except OSError as exc:
        raise BundleProblem(f"cannot write {target}: {exc}")
    copy = Bundle(data=target.read_bytes(), kind=bundle.kind)
    if copy.digest != bundle.digest:
        raise BundleProblem("output image does not match the bundled image")
    print(f"wrote {target} ({copy.size} bytes, sha256 {copy.digest})")
    return target


def main():
    try:
        publish(load_bundle())
    except BundleProblem as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
