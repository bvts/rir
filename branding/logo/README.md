# RiR / Rewrite Gear

Selected direction: **A**, from the revised Rust-inspired concepts. This original vector refinement uses a broad six-tooth open cog, an angular R, and a separated blue replacement segment. It suggests rebuilding an implementation while keeping its core intent. It is not the official Rust mark.

## Files

Each of these is available as an editable SVG and a PNG preview:

- `rir-symbol-{variant}` — transparent standalone symbol, 256-unit viewBox.
- `rir-wordmark-{variant}` — transparent symbol plus exactly **RiR**, with custom vector letter outlines; no font dependency.
- `rir-app-icon-{variant}` — square canvas with a rounded tile background.
- `rir-identity-proof` — light/dark/monochrome treatments and 16–64 px scale inspection.

Variants are `light` (navy and blue), `dark` (off-white and light blue), `mono` (navy only), and `mono-white` (white only). The light and dark symbol/wordmark SVGs and PNGs have transparent backgrounds; place dark variants on navy. App icons deliberately include a tile background. PNG icon sizes include 16, 24, 32, 48, 64, 180, 256, and 512 px.

## Palette

| Role | Color |
| --- | --- |
| Navy | `#14233E` |
| Blue | `#2464E8` |
| Off-white | `#F9FAFD` |
| Pale blue | `#E8EDFB` |
| Accent for dark backgrounds | `#6F9EFF` |

Keep at least one tooth width of clear space around the symbol. Use the symbol alone below approximately 100 px lockup width. For tiny favicons, use the supplied 16–32 px app icons. Preserve the open gap and detached segment; do not close them into an official-looking Rust gear. Do not stretch, rotate the complete mark, add gradients, or add shadows to the artwork.

`light` and `dark` name the intended surrounding theme, not a baked-in background. `mono` versions use one ink but retain the detached segment. All lettering is vector geometry; SVG titles retain the accessible text **RiR**.

## Rebuild

```sh
python tools/build_brand.py
node tools/render_brand.cjs
```

The optional PNG renderer needs `sharp` available to Node. It is a development tool and is not required by the website or skill. The SVG builder uses only Python's standard library. The source vectors are the authoritative production assets; generated exploratory concept sheets are visual studies, not official Rust assets or endorsements.
