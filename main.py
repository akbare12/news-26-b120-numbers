#!/usr/bin/env python3
"""NEWS-26 b120 numbers entry (layout V116).

Standard-library only: copies the pre-rendered entry.png (built by gen.py
with Pillow at build time) into MAKEFUN_OUTPUT_DIR. The grader runs with
no network and only the standard library, so this file must not import
anything beyond os/shutil/sys. The output must be byte-identical on every
run, which a plain copy guarantees.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit("entry.png missing from repository")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dst = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
