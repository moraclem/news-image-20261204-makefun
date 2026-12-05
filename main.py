#!/usr/bin/env python3
"""news-image-20261204 entry 1: copy the drawn broadsheet to the output dir.

The image is entry.png, drawn by draw.py in this same directory. The path
is resolved relative to this script file, never relative to the cwd.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copyfile(SRC, dst)
    print(f"wrote {dst} ({dst.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
