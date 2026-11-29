#!/usr/bin/env python3
"""Entrypoint: build THE MERIDIAN front page and copy it to the output dir.

Runs draw_meridian29.py (which regenerates entry.png from hero.png and
thumb1..thumb6.png), then copies the result to $MAKEFUN_OUTPUT_DIR
(default /output).
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    subprocess.run(
        [sys.executable, str(HERE / "draw_meridian29.py")],
        cwd=HERE,
        check=True,
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(HERE / "entry.png", out_dir / "entry.png")
    print(f"Wrote {out_dir / 'entry.png'}")


if __name__ == "__main__":
    main()
