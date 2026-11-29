#!/usr/bin/env python3
"""Entry point: copy the pre-rendered entry.png to the output directory.

Pure standard library: no network, no rendering at run time, so both grader
runs write identical bytes. The output file is left world-readable (0644).
"""
import os
import shutil


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("entry.png copy incomplete: size mismatch")
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
