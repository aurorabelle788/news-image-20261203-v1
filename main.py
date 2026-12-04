"""Entry program for news-image-20261203 (Python 3.13, stdlib only).

Writes the pre-rendered front page to the grader's output directory.
The image itself is built at authoring time from reporting dated
3 December 2026 and shipped beside this file as entry.png; this
program only copies bytes, so two runs always write identical bytes.

Run locally with:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
TARGET = os.path.join(OUTPUT_DIR, "entry.png")

os.makedirs(OUTPUT_DIR, exist_ok=True)

# Refuse to ship anything that is not a PNG at all: the gate tells a
# PNG from a JPEG by its first bytes, and a bad source file here would
# fail the gate instead of the judge. This runs before the copy, so a
# corrupt entry.png fails loudly at build time rather than silently.
with open(SOURCE, "rb") as handle:
    if handle.read(8) != b"\x89PNG\r\n\x1a\n":
        raise RuntimeError("entry.png is not a PNG file")

shutil.copyfile(SOURCE, TARGET)

# The gate requires the two runs to write the same bytes, so the copy
# must land byte for byte: check the size matches the shipped file.
if os.path.getsize(TARGET) != os.path.getsize(SOURCE):
    raise RuntimeError(
        "entry.png copy is %d bytes, source is %d bytes"
        % (os.path.getsize(TARGET), os.path.getsize(SOURCE))
    )
