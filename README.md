[![Competition](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![Rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/lycann666/product-photo-prompt-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![Reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/lycann666/product-photo-prompt-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

# The Product Photo Prompt Formula

One reusable fill-in AI image prompt formula that turns any small product
into a studio-quality e-commerce photo, plus one filled example. Swap only
the bracketed words; every photographic decision — lighting, background,
camera angle, lens, style — is locked as a labelled slot.

> FORMULA (swap only brackets): Studio e-commerce photo of [product, material/color] on [surface], centered, 70% of square frame. Lighting: [large softbox upper-left, gentle fill, soft shadow lower-right]. Background: [seamless matte pastel, faint horizon glow]. Angle: [45° three-quarter, slightly above]. Lens: [85mm, f/8, sharp front-to-back]. Style: [premium minimal, true color, no text/watermark/hands/extra objects]. EXAMPLE: Amber glass serum dropper bottle on pale stone disc, centered, 70% of square frame; large softbox upper-left, gentle fill, soft shadow lower-right; seamless matte blush, faint horizon glow; 45° three-quarter, slightly above; 85mm, f/8, sharp front-to-back; premium minimal, true color, no text/watermark/hands/extra objects.

95 words (limit: under 120), 755 characters (gate: UTF-8, 1–780 characters,
not only whitespace). `main.py` validates all of this — including the five
labelled slots and a fully filled example — and fails hard if any check
breaks.

## Run

```sh
python3 main.py
cat output/entry.txt
```

Writes the formula above, byte for byte with no trailing newline, to
`output/entry.txt` next to `main.py` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt`
when that environment variable is set). Deterministic, no network, no
secrets. See `BUILD-BRIEF.md` for the 20 candidates, pairwise bracket, and
scoring behind the winning formula.
