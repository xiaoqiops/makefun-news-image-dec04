"""Copy the pre-rendered Friday 4 December 2026 broadsheet to the output dir.

Stdlib only: no third-party packages, no network access. The grader runs
``python3 -P -s main.py`` in a clean interpreter with no Pillow installed,
so this program does nothing but copy the PNG that render.py produced
into ``entry.png`` next to this file and verify the copy byte-for-byte.

The image itself ("The World in One Day — Friday 4 December 2026") was
drawn locally with PIL by render.py (a work file, not part of this repo):
45 verified Dec 4 stories across 10 regions, a UTC timeline, a world map with
numbered pins, a KPI strip, and a DATE CHECK box naming stories left out
because they happened on another day.
"""

import hashlib
import os
import sys

NAME = "entry.png"  # pre-rendered 1024x1024 broadsheet, shipped in this repo


def _read(path):
    with open(path, "rb") as handle:
        return handle.read()


def _write(path, data):
    with open(path, "wb") as handle:
        handle.write(data)


def _sha256(data):
    return hashlib.sha256(data).hexdigest()


def copy_entry():
    """Copy entry.png into MAKEFUN_OUTPUT_DIR (or cwd) and verify it."""
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, NAME)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, NAME)
    data = _read(src)
    _write(dst, data)
    copied = _read(dst)
    if _sha256(copied) != _sha256(data):
        print("error: output differs from source", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (dst, len(copied)))
    return 0


if __name__ == "__main__":
    sys.exit(copy_entry())
