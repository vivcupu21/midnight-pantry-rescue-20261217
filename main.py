"""Midnight Pantry Rescue entry: emit the stored recipe card.

The card text lives beside this file as entry.txt; running the
program copies it, byte for byte, into the output directory.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    # Guard the gate caps before emitting: UTF-8 text, 1-1000 chars.
    text = source.read_text(encoding="utf-8")
    if not text.strip() or not 1 <= len(text) <= 1000:
        raise SystemExit("entry.txt outside the 1-1000 character gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    shutil.copyfile(source, target)
    # Deterministic output: the copy must match the stored card exactly.
    if target.read_bytes() != source.read_bytes():
        raise SystemExit("output entry.txt differs from the stored card")


if __name__ == "__main__":
    main()
