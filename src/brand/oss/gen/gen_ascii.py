#!/usr/bin/env python3
"""Qezta open-source mark as terminal ASCII (16-colour SGR, plain glyphs).

Glyphs follow areofyl/fetch's relief weights (char_weight_utf8 in fetch.c),
so the torus spins with real depth there; it also reads as plain 2D ASCII in
fastfetch, winfetch or a README code block.

Usage: python3 gen/gen_ascii.py > qezta-oss-ascii.txt
"""
import math, sys

W, H = 46, 23                    # cells; terminal cells are ~1:2, so this is square
ESC = "\x1b"

# fetch.c char_weight_utf8, ascending; the relief ramp for the tube's height
RAMP = [(" ", 0.0), ("`", 0.08), (".", 0.10), (":", 0.18), ("+", 0.22),
        ("s", 0.30), ("o", 0.38), ("y", 0.46), ("h", 0.56), ("d", 0.66),
        ("m", 0.76), ("N", 0.88), ("M", 1.00)]


def glyph(height):
    """Glyph whose fetch weight is nearest to height (0..1)."""
    return min(RAMP[1:], key=lambda g: abs(g[1] - height))[0]


def fin_glyph(deg):
    """A stroke along a radial fin at polar angle deg (logo space; cells are
    1:2, so 22-68 deg on screen is a '/').  These weigh 0.12-0.15 in fetch,
    so fins spin as thin blades rather than as part of the tube."""
    a = deg % 180
    if a < 22 or a >= 158:
        return "-"
    if a < 68:
        return "/"
    if a < 112:
        return "|"
    return "\\"


def encode(rows):
    """rows: list of lists of (char, sgr or None).  SGR only on change."""
    out = []
    for row in rows:
        while row and row[-1][0] == " ":
            row = row[:-1]
        line, cur = [], None
        for ch, code in row:
            if ch != " " and code != cur:
                line.append(f"{ESC}[{code}m")
                cur = code
            line.append(ch)
        if cur is not None:
            line.append(f"{ESC}[0m")
        out.append("".join(line))
    while out and not out[-1].strip():
        out.pop()
    while out and not out[0].strip():
        out.pop(0)
    return "\n".join(out) + "\n"


def oss_logo():
    """The open-source mark in ASCII: v3's regular nine-fin torus, lit from
    the upper right, cool palette, coral on the inner edge."""
    cx, cy, R = 24.5, 11.5, 10.0        # centre in columns/rows, radius in rows
    hole = 0.46
    rc, rt = (1 + hole) / 2, (1 - hole) / 2
    fins = [172 + (i - 4) * 15 for i in range(9)]
    L = (0.45, 0.55, 0.70)
    ln = math.sqrt(sum(v * v for v in L)); L = [v / ln for v in L]
    rows = []
    for r in range(H):
        row = []
        for c in range(W):
            x = (c + 0.5 - cx) * 0.5 / R            # a cell is half as wide as tall
            y = (cy - (r + 0.5)) / R
            rad = math.hypot(x, y)
            deg = math.degrees(math.atan2(y, x)) % 360
            s = (rad - rc) / rt
            near = min(abs((deg - f + 180) % 360 - 180) for f in fins)
            fin_w = 0.06 / max(rad, 0.3)                 # angular half-width
            on_fin = math.radians(near) < fin_w
            k = fins.index(min(fins, key=lambda f: abs((deg - f + 180) % 360 - 180)))
            bell = 0.5 + 0.5 * math.cos(math.pi * (k - 4) / 4)
            fin_out = 1 + 0.22 * (0.4 + 0.6 * bell)
            fin_in = hole - 0.10 * (0.35 + 0.65 * bell)
            if abs(s) <= 1:
                nz = math.sqrt(1 - s * s)
                nx, ny = s * x / rad, s * y / rad
                lit = nx * L[0] + ny * L[1] + nz * L[2]
                if on_fin:
                    code, hgt = 35, max(nz, 0.5)
                else:
                    code = 34 if lit < 0.35 else 94 if lit < 0.62 else 96 if lit < 0.86 else 97
                    hgt = nz
                    if s < -0.5 and -70 <= ((deg + 180) % 360 - 180) <= 40:
                        code = 91
                row.append((glyph(0.1 + 0.9 * hgt), code))
            elif on_fin and (1 < rad <= fin_out or fin_in <= rad < hole):
                row.append((fin_glyph(deg), 95))
            else:
                row.append((" ", None))
        rows.append(row)
    return encode(rows)


if __name__ == "__main__":
    sys.stdout.write(oss_logo())
