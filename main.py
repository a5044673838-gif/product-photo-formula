#!/usr/bin/env python3
"""Write a reusable product-photo prompt formula to entry.txt.

Every photographic decision is locked into a named fill-in slot --
product, background, angle, lens, lighting, style, and scale prop --
so a seller can swap any small product into the same proven shot.
The filled example mirrors the template slot for slot, including
reflection control for glass and metal, the two materials that most
often ruin an otherwise clean listing photo.
"""

import os
import stat

ENTRY = (
    "TEMPLATE: Studio e-commerce photo of [PRODUCT: material+color+size], "
    "on [BACKGROUND: seamless color/surface], [ANGLE: 45-degree hero/front/"
    "top-down], [LENS: 85mm f/8], [LIGHTING: softbox left, fill right, "
    "polarizer if glass/metal], [STYLE: premium/lifestyle], "
    "[PROP: one scale cue], label facing camera, fills 75% of square "
    "frame, true color, soft shadow, no text, hands, distortion, glare.\n"
    "EXAMPLE: Studio e-commerce photo of a 250ml amber-glass soy candle "
    "with cream label, on seamless warm-beige backdrop, 45-degree hero "
    "angle, 85mm f/8, softbox left, fill right, polarizer on glass, "
    "premium style, one matchstick for scale, label facing "
    "camera, fills 75% of square frame, true color, soft shadow, "
    "no text, hands, distortion, glare.\n"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 780, len(text)
    assert len(text.split()) < 120, len(text.split())
    assert text.isascii(), "entry must be ASCII only"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {path}: {len(text)} chars, {len(text.split())} words")


if __name__ == "__main__":
    main()
