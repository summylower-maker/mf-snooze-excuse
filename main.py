#!/usr/bin/env python3
"""Write this entry's one line to the output directory.

The line sits in entry.txt next to this file. This script reads it and
writes it out, unchanged, as entry.txt in the directory named by the
MAKEFUN_OUTPUT_DIR environment variable.
"""

import os
from pathlib import Path

OUTPUT_FILENAME = "entry.txt"


def main() -> int:
    here = Path(__file__).resolve().parent
    text = (here / OUTPUT_FILENAME).read_text(encoding="utf-8")
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    (out_dir / OUTPUT_FILENAME).write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
