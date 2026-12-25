#!/usr/bin/env python3
"""Qezta open-source logo set.

Each mark keeps the Qezta idea (a torus, fins on the left, a smooth right
side, the chrome's cool colours with a coral accent) and follows the rules of
its own genre:

  flat     geometric flat mark: regular, symmetric fins, one gradient
  contour  monoline icon: one stroke weight, round caps, even spacing
  spokes   radial bars: even spacing, lengths rising and falling smoothly
  pixel    pixel-art sprite: drawn on the grid, shaded like a lit torus

viewBox 0 0 256 256.  Usage: python3 gen/gen_svg.py .   (from this folder)
"""
import math, os, sys

CORAL = "#e65264"
CYAN, LAV, PERI, ORCHID = "#94d8f9", "#cbcce8", "#898dea", "#9272cd"
VIOLET, BLUE, INDIGO = "#652baa", "#2c0dab", "#2c054c"

FIELD = 172.0          # fins centre on the upper left, like the main logo


def n(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


class Ring:
    def __init__(self, cx, cy, r):
        self.cx, self.cy, self.r = cx, cy, r

    def xy(self, k, deg):
        a = math.radians(deg)
        return self.cx + k * self.r * math.cos(a), self.cy - k * self.r * math.sin(a)

    def p(self, k, deg):
        x, y = self.xy(k, deg)
        return f"{n(x)} {n(y)}"

    def arc(self, k, a, b, ccw=True):
        span = (b - a) if ccw else (a - b)
        rr = n(k * self.r)
        return f"A{rr} {rr} 0 {1 if span > 180 else 0} {0 if ccw else 1} {self.p(k, b)}"


def bell(i, count, low):
    """1 in the middle of the fan, `low` at its ends, cosine-smooth."""
    t = (i - (count - 1) / 2) / ((count - 1) / 2)
    return low + (1 - low) * (0.5 + 0.5 * math.cos(math.pi * t))


def svg(body, defs="", title="Qezta open source"):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" '
            f'role="img" aria-label="{title}">\n<title>{title}</title>\n'
            + (f"<defs>{defs}</defs>\n" if defs else "") + body + "\n</svg>\n")


def grad(id_, stops, x1, y1, x2, y2):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return (f'<linearGradient id="{id_}" gradientUnits="userSpaceOnUse" '
            f'x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{s}</linearGradient>')


# ---- A. Flat ---------------------------------------------------------------------
def flat(theme):
    g = Ring(136, 128, 94)
    hole, cnt, step = 0.44, 9, 15.0
    fins = [FIELD + (i - (cnt - 1) / 2) * step for i in range(cnt)]
    h = step / 2
    # outer edge, CCW: rim, then petal fins that rise straight off the rim
    first, last = fins[0] - h, fins[-1] + h
    d = [f"M{g.p(1, last - 360)}", g.arc(1, last - 360, first)]
    for i, t in enumerate(fins):
        tip = 1 + 0.26 * bell(i, cnt, 0.4)
        # convex flanks bowing out from the base, meeting in a sharp point
        c1 = g.p(1 + (tip - 1) * 0.5, t - h * 0.6)
        c2 = g.p(1 + (tip - 1) * 0.5, t + h * 0.6)
        d.append(f"Q{c1} {g.p(tip, t)}Q{c2} {g.p(1, t + h)}")
    d.append("Z")
    # hole, CW: circle with a matching tooth under each fin
    d.append(f"M{g.p(hole, last)}")
    for i in reversed(range(cnt)):
        t = fins[i]
        tip = hole - 0.11 * bell(i, cnt, 0.35)
        d.append(f"L{g.p(tip, t)}L{g.p(hole, t - h)}")
    d.append(g.arc(hole, first, last - 360, ccw=False) + "Z")
    if theme == "dark":
        stops = [(0, ORCHID), (0.45, PERI), (0.8, CYAN), (1, LAV)]
    else:
        stops = [(0, INDIGO), (0.5, VIOLET), (1, BLUE)]
    defs = grad("g", stops, 40, 40, 220, 220)
    return svg(f'<path fill="url(#g)" d="{"".join(d)}"/>', defs, "Qezta open source: Flat")


# ---- B. Contour ------------------------------------------------------------------
def contour(theme):
    g = Ring(134, 128, 92)
    hole, cnt, step, w = 0.48, 7, 18.0, 9
    col = LAV if theme == "dark" else INDIGO
    fins = [FIELD + (i - (cnt - 1) / 2) * step for i in range(cnt)]
    # the rim stops short of the fan; the fins carry the outline round the left
    a0, a1 = fins[-1] + step * 0.55 - 360, fins[0] - step * 0.55
    rim = f"M{g.p(1, a0)}{g.arc(1, a0, a1)}"
    hole_c = f'<circle cx="{n(g.cx)}" cy="{n(g.cy)}" r="{n(hole * g.r)}"/>'
    strokes = "".join(
        f"M{g.p(hole, t)}L{g.p(1 + 0.22 * bell(i, cnt, 0.45), t)}"
        for i, t in enumerate(fins))
    body = (f'<g fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round">'
            f'<path d="{rim}{strokes}"/>{hole_c}</g>')
    return svg(body, "", "Qezta open source: Contour")


# ---- C. Spokes -------------------------------------------------------------------
def spokes(theme, favicon=False):
    g = Ring(136, 128, 94)
    if favicon:
        cnt, step, w, low, r0 = 5, 24.0, 20, 0.55, 0.62
    else:
        cnt, step, w, low, r0 = 9, 14.0, 11, 0.35, 0.58
    hole = 0.46
    fins = [FIELD + (i - (cnt - 1) / 2) * step for i in range(cnt)]
    a_first, a_last = fins[0] - step, fins[-1] + step
    band = (f"M{g.p(1, a_last - 360)}{g.arc(1, a_last - 360, a_first)}"
            f"L{g.p(hole, a_first)}{g.arc(hole, a_first, a_last - 360, ccw=False)}Z")
    if theme == "dark":
        stops, bar = [(0, PERI), (0.5, CYAN), (1, LAV)], PERI
    else:
        stops, bar = [(0, VIOLET), (0.5, BLUE), (1, INDIGO)], INDIGO
    defs = grad("a", stops, 180, 30, 200, 230)
    hi = cnt - 2                       # coral spoke low on the left
    bars, coral = [], ""
    for i, t in enumerate(fins):
        tip = 1 + 0.2 * bell(i, cnt, low) - w / 2 / g.r
        seg = f"M{g.p(r0, t)}L{g.p(tip, t)}"
        if i == hi:
            coral = seg
        else:
            bars.append(seg)
    body = "\n".join([
        f'<path fill="url(#a)" stroke="url(#a)" stroke-width="6" stroke-linejoin="round" d="{band}"/>',
        f'<path fill="none" stroke="{bar}" stroke-width="{w}" stroke-linecap="round" d="{"".join(bars)}"/>',
        f'<path fill="none" stroke="{CORAL}" stroke-width="{w}" stroke-linecap="round" d="{coral}"/>'])
    return svg(body, defs, "Qezta open source: Spokes")


# ---- D. Pixel --------------------------------------------------------------------
def sprite(N, cx, cy, rc, rt, fins, fin_out, fin_in, fin_w=0.55):
    """Cells of a face-on torus lit from the upper right, plus fin spikes.

    Returns {(row, col): shade} with shade 0 (darkest) .. 3 (highlight),
    'f' for fin cells and '*' for the coral rim light on the inner edge."""
    L = (0.45, 0.55, 0.70)
    ln = math.sqrt(sum(v * v for v in L))
    L = tuple(v / ln for v in L)
    cells = {}
    for r in range(N):
        for c in range(N):
            x, y = c + 0.5 - cx, cy - (r + 0.5)
            rad = math.hypot(x, y)
            deg = math.degrees(math.atan2(y, x)) % 360
            s = (rad - rc) / rt
            near = min(abs((deg - f + 180) % 360 - 180) for f in fins)
            on_fin = near * math.pi / 180 * rad < fin_w
            if abs(s) <= 1:
                if on_fin:
                    cells[(r, c)] = "f"
                    continue
                nz = math.sqrt(max(0.0, 1 - s * s))
                nx, ny = s * x / rad, s * y / rad
                i = nx * L[0] + ny * L[1] + nz * L[2]
                shade = 0 if i < 0.35 else 1 if i < 0.62 else 2 if i < 0.86 else 3
                if s < -0.55 and -70 <= ((deg + 180) % 360 - 180) <= 40:
                    shade = "*"          # coral on the inner edge, as in the main logo
                cells[(r, c)] = shade
            elif on_fin and (1 < s <= 1 + fin_out / rt or -1 - fin_in / rt <= s < -1):
                cells[(r, c)] = "f"
    return cells


def cells_svg(cells, size, cols):
    paths = []
    for key, col in cols.items():
        runs = []
        rows = sorted({r for r, _ in cells})
        for r in rows:
            cs = sorted(c for (rr, c), k in cells.items() if rr == r and k == key)
            i = 0
            while i < len(cs):
                s = cs[i]
                while i + 1 < len(cs) and cs[i + 1] == cs[i] + 1:
                    i += 1
                wdt = (cs[i] - s + 1) * size
                runs.append(f"M{s * size} {r * size}h{wdt}v{size}h-{wdt}z")
                i += 1
        if runs:
            paths.append(f'<path fill="{col}" d="{"".join(runs)}"/>')
    return "\n".join(paths)


def pixel_cols(theme):
    if theme == "dark":
        return {0: VIOLET, 1: PERI, 2: CYAN, 3: LAV, "f": ORCHID, "*": CORAL}
    return {0: INDIGO, 1: BLUE, 2: VIOLET, 3: PERI, "f": INDIGO, "*": CORAL}


# 16x16 favicon: started from sprite(16, ...) and cleaned by hand, as pixel art
# is: shading in bands lit from the upper right, a serrated fin side, coral on
# the inner edge.  0-3 = shade, f = fin, * = coral.
PIXEL_FAV = [
    "................",
    "....f.f3333.....",
    "...ffff333333...",
    "..ffffff333333..",
    "...fffff333332..",
    "..ffffff3332222.",
    "...ffff...**222.",
    "ffffff.....*222.",
    "..ffff.....*222.",
    ".ffffff...**222.",
    "..ffffff0**1122.",
    "...ffff0011111..",
    "...fff00001111..",
    "....ff0000111...",
    "......00001.....",
    "................",
]


def pixel(theme, favicon=False):
    if favicon:
        size = 16
        cells = {(r, c): (int(ch) if ch.isdigit() else ch)
                 for r, row in enumerate(PIXEL_FAV) for c, ch in enumerate(row) if ch != "."}
    else:
        N, size = 32, 8
        fins = [FIELD + (i - 4) * 15 for i in range(9)]
        cells = sprite(N, 17.0, 16.0, 9.0, 4.2, fins, 2.2, 1.0, fin_w=0.95)
    return svg(cells_svg(cells, size, pixel_cols(theme)), "", "Qezta open source: Pixel")


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    jobs = {"flat": flat, "contour": contour, "spokes": spokes, "pixel": pixel,
            "spokes-favicon": lambda t: spokes(t, True),
            "pixel-favicon": lambda t: pixel(t, True)}
    for name, fn in jobs.items():
        for theme in ("dark", "light"):
            with open(os.path.join(out, f"qezta-oss-{name}-{theme}.svg"), "w") as fh:
                fh.write(fn(theme))
