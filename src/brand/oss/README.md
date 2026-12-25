# Qezta open-source marks

The mark for Qezta's open-source work: the Qezta torus (fins on the left, a smooth right side) in the cool half of its chrome, with coral as the one warm accent. Five styles, each drawn to its own genre:

| Style | Files | Use |
| ------- | ---------------------------------------------- | -------------------------------------------- |
| Pixel | `qezta-oss-pixel-{dark,light}.svg` | Pixel-art sprite, 128 px and up |
| | `qezta-oss-pixel-favicon-{dark,light}.svg` | 16×16 cut, pixel-exact at 16, 32 and 64 px |
| Flat | `qezta-oss-flat-{dark,light}.svg` | Filled mark, any size |
| Spokes | `qezta-oss-spokes-{dark,light}.svg` | Radial bars, 48 px and up |
| | `qezta-oss-spokes-favicon-{dark,light}.svg` | 5-bar cut for 16 to 32 px |
| Contour | `qezta-oss-contour-{dark,light}.svg` | Monoline icon, 32 px and up |
| ASCII | `qezta-oss-ascii.txt` | Terminals: fetch, fastfetch, winfetch |

`dark` files are for dark backgrounds, `light` for light ones. All SVGs use a 256×256 viewBox.

Colours (sampled from the main logo's chrome): coral `#e65264`, cyan `#94d8f9`, lavender `#cbcce8`, periwinkle `#898dea`, orchid `#9272cd`, violet `#652baa`, blue `#2c0dab`, indigo `#2c054c`.

## Regenerate

```sh
python3 gen/gen_svg.py .
python3 gen/gen_ascii.py > qezta-oss-ascii.txt
```

Both scripts use only the Python standard library.
