"""Entry for make.fun news-image-20261204.

Copies the front-page image built for this bounty to the output
directory. Standard library only, no network, deterministic:
both runs write the same bytes.
"""
import hashlib
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
MAX_BYTES = 1048576
# PNG file signature: 89 50 4E 47 0D 0A 1A 0A
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def _validate_png_signature(path, label):
    with open(path, "rb") as f:
        header = f.read(8)
    if header != PNG_SIGNATURE:
        raise SystemExit(
            "%s is not a valid PNG file (bad signature)" % label
        )


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(OUT, "entry.png")
    if os.path.getsize(src) > MAX_BYTES:
        raise SystemExit("entry.png exceeds 1 MiB")
    _validate_png_signature(src, "entry.png")
    os.makedirs(OUT, exist_ok=True)
    shutil.copyfile(src, dst)
    _validate_png_signature(dst, "output entry.png")
    if _sha256(src) != _sha256(dst):
        raise SystemExit("entry.png copy failed integrity check")
    if os.path.getsize(dst) > MAX_BYTES:
        raise SystemExit("output entry.png exceeds 1 MiB")


if __name__ == "__main__":
    main()
