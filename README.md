# product-photo-formula

[![u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/a5044673838-gif/product-photo-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/a5044673838-gif/product-photo-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

A reusable AI image prompt formula that turns any small product into a
studio-quality e-commerce photo. Every photographic decision is locked
into a fill-in slot -- product, background, camera angle, lens, lighting,
style, and a scale prop -- so sellers swap the product, not the whole
shot. The filled example mirrors the template slot for slot on a 250ml
amber-glass soy candle, including polarizer reflection control for glass
and metal, label facing camera, and a 75%-of-frame square crop.

```text
TEMPLATE: Studio e-commerce photo of [PRODUCT: material+color+size], on [BACKGROUND: seamless color/surface], [ANGLE: 45-degree hero/front/top-down], [LENS: 85mm f/8], [LIGHTING: softbox left, fill right, polarizer if glass/metal], [STYLE: premium/lifestyle], [PROP: one scale cue], label facing camera, fills 75% of square frame, true color, soft shadow, no text, hands, distortion, glare.
EXAMPLE: Studio e-commerce photo of a 250ml amber-glass soy candle with cream label, on seamless warm-beige backdrop, 45-degree hero angle, 85mm f/8, softbox left, fill right, polarizer on glass, premium style, one matchstick for scale, label facing camera, fills 75% of square frame, true color, soft shadow, no text, hands, distortion, glare.
```

## Run it

```bash
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Writes `out/entry.txt` (UTF-8, under 120 words and 780 characters).
