#!/usr/bin/env python3
"""Entry point for the grader: copy entry.png to the output directory.

Pure standard library. Reads the MAKEFUN_OUTPUT_DIR environment
variable (falls back to the current directory), copies entry.png
there, and sets the copy's permissions to 0644.
"""

import os
import shutil
import stat
import sys

SOURCE = "entry.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SOURCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, SOURCE)
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    mode = stat.S_IMODE(os.stat(dst).st_mode)
    print("copied {} -> {} (mode {:04o})".format(src, dst, mode))
    return 0


if __name__ == "__main__":
    sys.exit(main())
