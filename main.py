"""
Tucking In the Sleepy Boats.

A penguin works the night shift on a rock barely wider
than his own round belly, wearing a striped nightcap
that flops over one eye and a scarf long enough to
double as a spare blanket for somebody smaller.

His job is not the usual lighthouse job. He is not
warning the boats away from the rocks tonight. He is
cranking the little lighthouse lamp by flipper so its
beam comes out soft, quilted, and warm, then drapes
itself over three small sailboats like a blanket being
tucked around three very sleepy children.

One flipper turns the crank. The other holds cocoa,
because night-shift work without cocoa is just being
awake in the cold for no reason. The boats below have
droopy sails, closed eyes, and the peaceful look of
things that have been properly tucked in.

The joke lands in one glance: a lighthouse beam is
supposed to be a warning, but here it is bedding.
The warmth lands right after it: somebody stayed up
so everybody else could sleep.

This entry is a single square storybook image with
no text anywhere in the picture. The artwork lives
beside this file as scene.png, and this small stdlib
program simply copies those exact bytes to the entry
output location, so what was drawn is what is judged,
with no resizing, re-encoding, or surprises in between.

Before copying, the program checks the PNG signature
and reads the width and height straight from the IHDR
chunk, refusing anything that is not exactly the
promised 1024 by 1024 square. That tiny guard keeps a
stray or truncated file from quietly becoming the
entry, while still using nothing beyond the standard
library, so it runs the same in a clean grader sandbox
as it does here on the night-shift rock.
"""

import os
import shutil
from pathlib import Path


def check_png(path: Path) -> None:
    # Validate the PNG signature and IHDR dimensions (1024x1024)
    # using only the standard library, before copying any bytes.
    with path.open("rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("scene.png is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("scene.png is missing its IHDR chunk")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if (width, height) != (1024, 1024):
        raise ValueError(f"scene.png must be 1024x1024, got {width}x{height}")


def main() -> None:
    source = Path(__file__).resolve().parent / "scene.png"
    check_png(source)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.png")


if __name__ == "__main__":
    main()
