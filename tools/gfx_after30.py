"""MAP30 AFTER's own look (tools/after30.py; the switch AJAR_AFTER30): its pictures. Only a build with the switch set
draws any of it (gfx.make_all). Every picture is made from the town's own (already in `out`) or composed of the IWAD's
textures by name (TEXTURES); nothing of the IWAD's is drawn here.

LOOK 1, "Left standing" (AJ30A<code>: after30.NAMES1; the patches of the composites AJ30E<code>):
  front    a building's front eighty years abandoned (drawn 512 wide from the town's 64, eight bays each its own, laid
           by their place: after30's hook): dulled and grimed, soot down from the parapet; under every sill and under
           every cornice or string course damp streaks with a tide line at their foot; the panes (found in the town's
           picture: its glass, navy by night, lit or dark) each dark and grimed, broken (a jagged hole into the black of
           the room, shards left in the frame) or boarded (weathered planks, nailed); the brick spalled, bricks gone,
           long cracks; where the town's picture is rendered or painted the render fallen in ragged patches to the
           brick. At one or two bays an irregular break through the front into Doom's stone (the composite's STONE2
           under the picture, the hole's edge a ring of broken brick in its shadow), as the old hall's AJ30HX
  stone, render, back   the same without panes (render: patches of render fallen to the brick)
  wall     a room's wall (256 wide): damp from the top with its tide line, soot, plaster fallen in patches, cracks
  fence    the square's fence panels and bills: grimed, damp, chipped to the aggregate
  sign     a name, a door, a shop front: faded, flaking, grimed, its glass dark (at its own size)
  trim     a small piece: dulled, grimed, rust on iron (its own size)
  masked   iron gates and grilles: rusted (the see-through kept)
  flat     floors and ceilings (256 square): dust in drifts, stains, cracks; glass roofs with panes gone
  street   the roadway, pavements and setts (256 square): cracked, weeds in the joints, and in patches broken into Doom's
           rock (RROCK09 under the picture)
LOOK 2 and LOOK 3: below (make2, make3).
"""
import math
import random

from gfx import Img, unpng, shade
import gfx_oldhall as G
from gfx_oldhall import mix, h32, get, put, brick_at, crack, tile_x, composite
import after30 as A

DUST = (124, 114, 100)
DAMP = (50, 44, 34)
GRIME = (66, 60, 50)
SOOT = (26, 24, 22)
DARK_GLASS = (20, 22, 27)
ROOM_BLACK = (7, 7, 9)
WOOD = (104, 92, 74)
RUST = (118, 58, 28)
MOSS = (58, 70, 36)


# --- small tools -----------------------------------------------------------------------------------------------------
class Field:
    """Smooth fractal noise over a w by h picture (wrapping across every w), sampled on a lattice every `step` pixels
    and read bilinearly: fast enough for every pixel of a 512 by 640 picture."""

    def __init__(self, w, h, seed, cell, oct=3, step=4, py=0):
        self.w, self.h, self.s = w, h, step
        self.nx, self.ny = w // step + 2, h // step + 2
        self.v = [[G.fbm((i * step) % w, j * step, seed, w, cell, oct, py) for i in range(self.nx)]
                  for j in range(self.ny)]

    def __call__(self, x, y):
        fx, fy = (x % self.w) / self.s, min(y, self.h - 1) / self.s
        i, j = int(fx), int(fy)
        tx, ty = fx - i, fy - j
        r0, r1 = self.v[j], self.v[j + 1]
        a = r0[i] + (r0[i + 1] - r0[i]) * tx
        b = r1[i] + (r1[i + 1] - r1[i]) * tx
        return a + (b - a) * ty


def lum(c):
    return (c[0] * 3 + c[1] * 6 + c[2]) / 10


def copy(im):
    out = Img(im.w, im.h)
    out.px = [list(p) for p in im.px]
    return out


def tile(im, w, h):
    out = Img(w, h)
    for y in range(h):
        for x in range(w):
            out.px[y * w + x] = list(im.px[(y % im.h) * im.w + x % im.w])
    return out


def is_glass(c):
    r, g, b = c[0], c[1], c[2]
    navy = b - r >= 18 and b - g >= 10 and r < 52 and r + g + b < 200
    lit = r > 215 and g > 175 and 95 < b < 160
    return navy or lit


def pane_boxes(base):
    """The window openings of the town's picture: its glass (navy or lit), joined across glazing bars (2 pixels), each
    a box (x1, y1, x2, y2) of its glass, x2 and y2 exclusive. Boxes of less than 24 pixels of glass are not panes."""
    w, h = base.w, base.h
    g = [[is_glass(base.px[y * w + x]) for x in range(w)] for y in range(h)]
    seen = [[False] * w for _ in range(h)]
    boxes = []
    for y0 in range(h):
        for x0 in range(w):
            if not g[y0][x0] or seen[y0][x0]:
                continue
            stack, n = [(x0, y0)], 0
            seen[y0][x0] = True
            x1, y1, x2, y2 = x0, y0, x0, y0
            while stack:
                x, y = stack.pop()
                n += 1
                x1, y1, x2, y2 = min(x1, x), min(y1, y), max(x2, x), max(y2, y)
                for dy in range(-3, 4):
                    for dx in range(-3, 4):
                        u, v = x + dx, y + dy
                        if 0 <= u < w and 0 <= v < h and g[v][u] and not seen[v][u]:
                            seen[v][u] = True
                            stack.append((u, v))
            if n >= 24:
                boxes.append((x1, y1, x2 + 1, y2 + 1))
    return boxes


def light_bands(base, boxes):
    """The rows under a cornice, a sill course or a string course: where the town's picture turns from a light band to
    something darker (the row's mean), not inside a window."""
    w, h = base.w, base.h
    mean = [sum(lum(base.px[y * w + x]) for x in range(w)) / w for y in range(h)]
    rows = []
    for y in range(4, h - 6):
        if mean[y] > 120 and mean[y] - mean[y + 1] > 28 and not any(b[1] - 2 <= y <= b[3] + 2 for b in boxes):
            if not rows or y - rows[-1] > 6:
                rows.append(y + 1)
    return rows


def streak(im, x, y0, length, width, seed, alpha=None):
    """A damp streak run down from (x, y0): a tongue `width` wide at its head narrowing as it runs, darkest near its
    head, its foot a tide line (a dark line, a pale one under it)."""
    rnd = random.Random(seed)
    wob = [rnd.uniform(-0.6, 0.6) for _ in range(8)]
    for dy in range(length + 3):
        y = y0 + dy
        if not 0 <= y < im.h:
            break
        t = dy / max(1, length)
        hw = max(1.0, width * (1 - 0.55 * t) * (0.85 + 0.15 * math.sin(dy / 5.0 + seed)))
        cx = x + wob[int(t * 7.99) if t < 1 else 7] * width * 0.3
        for xx in range(int(cx - hw) - 1, int(cx + hw) + 2):
            px = xx % im.w
            if alpha is not None and not alpha(px, y):
                continue
            d = abs(xx - cx) / hw
            if d >= 1:
                continue
            c = get(im, px, y)
            if dy < length:
                k = (0.42 * (1 - t) ** 0.6 + 0.08) * (1 - d * d)
                put(im, px, y, mix(c, DAMP, k))
            elif dy < length + 1:
                put(im, px, y, shade(c, 0.74))
            else:
                put(im, px, y, shade(c, 1.05))


def weather_out(im, seed, floor_row=None, soot=0.3, dull=0.28):
    """An outside wall eighty years on: dulled, dusted, mottled, grimed in blotches, soot run down from the top, splash
    and grime along the foot (floor_row)."""
    w, h = im.w, im.h
    f1, f2, f3 = Field(w, h, seed, 48), Field(w, h, seed + 1, 14, 2, 2), Field(w, h, seed + 2, 90, 2, 8)
    top = Field(w, 1, seed + 3, 30, 2, 2)
    for y in range(h):
        for x in range(w):
            p = im.px[y * w + x]
            if p[3] == 0:
                continue
            c = (p[0], p[1], p[2])
            g = lum(c)
            c = mix(c, (g, g, g), dull)
            c = mix(c, DUST, 0.12)
            c = shade(c, 0.78 + 0.3 * f1(x, y))
            b = f3(x, y)
            if b > 0.55:
                c = mix(c, GRIME, min(0.5, (b - 0.55) * 1.6))
            k = f2(x, y)
            if k > 0.68:
                c = mix(c, (176, 166, 148), (k - 0.68) * 0.8)          # faded pale in places
            s = soot * max(0.0, 1 - y / (h * (0.25 + 0.3 * top(x, 0)))) ** 1.3
            c = shade(c, 1 - s)
            if floor_row is not None and floor_row - 40 < y <= floor_row:
                c = mix(c, (58, 52, 42), 0.35 * (1 - (floor_row - y) / 40) ** 1.5)
            p[0], p[1], p[2] = c
    return im


def spalls(im, seed, n, avoid, period):
    """Faces spalled and bricks gone: small hollows of uneven outline (noise on a rounded blob), the face behind darker
    and redder, in shadow under its upper rim, its lower rim the broken face catching the light."""
    rnd = random.Random(seed)
    for k in range(n):
        cx, cy = rnd.randrange(im.w), rnd.randrange(6, im.h - 6)
        if avoid(cx, cy):
            continue
        rx, ry = rnd.uniform(2.5, 6.5), rnd.uniform(2.2, 4.5)
        ph = [rnd.uniform(0, 6.3) for _ in range(3)]

        def inside(xx, y):
            a = math.atan2((y - cy) / ry, (xx - cx) / rx)
            r = 1 + 0.22 * math.sin(3 * a + ph[0]) + 0.14 * math.sin(5 * a + ph[1]) + 0.1 * math.sin(2 * a + ph[2])
            return ((xx - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 < r * r
        for y in range(int(cy - ry * 1.4) - 1, int(cy + ry * 1.4) + 2):
            for xx in range(int(cx - rx * 1.4) - 1, int(cx + rx * 1.4) + 2):
                x = xx % period
                if not 0 <= y < im.h or avoid(x, y):
                    continue
                if inside(xx, y):
                    c = mix(get(im, x, y), (88, 58, 44), 0.45)
                    c = shade(c, 0.62 if not inside(xx, y - 2) else 0.82 + 0.1 * h32(xx, y, seed, k))
                    put(im, x, y, c)
                elif inside(xx, y - 1) and y > cy:
                    put(im, x, y, shade(get(im, x, y), 1.2))


def dark_pane(im, box, seed, lit_only=False):
    """A pane gone dark and grimed: the room black behind dirty glass, grime thickest at the foot and the corners."""
    x1, y1, x2, y2 = box
    for y in range(y1, y2):
        for x in range(x1, x2):
            c = get(im, x % im.w, y)
            if not is_glass(c):
                continue
            t = (y - y1) / max(1, y2 - y1)
            e = min(x - x1, x2 - 1 - x, y - y1, y2 - 1 - y)
            k = 0.12 + 0.3 * t ** 2 + (0.18 if e < 2 else 0) + 0.12 * h32(x, y, seed)
            put(im, x % im.w, y, mix(DARK_GLASS, (82, 76, 64), min(0.6, k)))


def broken_pane(im, box, seed):
    """A pane broken: a jagged hole into the black of the room, shards left standing in the frame, their edges lit."""
    dark_pane(im, box, seed)
    x1, y1, x2, y2 = box
    rnd = random.Random(seed)
    cx, cy = rnd.uniform(x1 + (x2 - x1) * 0.3, x1 + (x2 - x1) * 0.7), rnd.uniform(y1 + (y2 - y1) * 0.25, y1 + (y2 - y1) * 0.7)
    n = rnd.randrange(7, 12)
    rad = [(2 * math.pi * k / n + rnd.uniform(-0.2, 0.2), rnd.uniform(0.45, 1.25)) for k in range(n)]
    hx, hy = (x2 - x1) / 2, (y2 - y1) / 2

    def inside(x, y):
        a = math.atan2((y - cy) / hy, (x - cx) / hx) % (2 * math.pi)
        for k in range(n):
            a0, r0 = rad[k]
            a1, r1 = rad[(k + 1) % n]
            a0 %= 2 * math.pi
            a1 = a1 % (2 * math.pi) + (2 * math.pi if (a1 % (2 * math.pi)) < a0 else 0)
            aa = a if a >= a0 else a + 2 * math.pi
            if a0 <= aa <= a1:
                r = r0 + (r1 - r0) * (aa - a0) / max(1e-6, a1 - a0)
                return math.hypot((x - cx) / hx, (y - cy) / hy) < r
        return False
    for y in range(y1, y2):
        for x in range(x1, x2):
            c = get(im, x % im.w, y)
            if not (is_glass(c) or lum(c) < 70 and abs(c[0] - c[2]) < 30):
                continue
            if inside(x, y):
                put(im, x % im.w, y, shade(ROOM_BLACK, 0.8 + 0.4 * h32(x, y, seed)))
            elif inside(x - 1, y) or inside(x, y - 1):
                put(im, x % im.w, y, (104, 110, 112))                      # a shard's lit edge


def boarded(im, box, seed):
    """A window boarded up: weathered planks across it, a little wider than the opening, nailed, one gone or split."""
    x1, y1, x2, y2 = box
    rnd = random.Random(seed)
    y = y1 - 1
    gone = rnd.randrange(0, 6)
    k = 0
    while y < y2 + 1:
        hgt = rnd.randrange(6, 10)
        ext = (rnd.randrange(1, 4), rnd.randrange(1, 4))
        base = shade(mix(WOOD, (120, 116, 104), rnd.uniform(0, 0.5)), rnd.uniform(0.75, 1.05))
        if k != gone:
            for yy in range(y, min(y + hgt, y2 + 2)):
                for xx in range(x1 - ext[0], x2 + ext[1]):
                    grain = 0.9 + 0.12 * math.sin(xx * 0.9 + yy * 0.3 + k) + 0.08 * h32(xx, yy, seed)
                    c = shade(base, grain)
                    if yy == y:
                        c = shade(c, 1.15)
                    elif yy == y + hgt - 1:
                        c = shade(c, 0.55)
                    if xx in (x1 - ext[0] + 1, x2 + ext[1] - 2) and yy == y + hgt // 2:
                        c = (40, 34, 30)                                    # a nail, rust under it
                    if 0 <= yy < im.h:
                        put(im, xx % im.w, yy, c)
                if xx and 0 <= y + hgt < im.h:
                    pass
            for xx in range(x1 - ext[0], x2 + ext[1]):                     # its shadow on what is under it
                if 0 <= y + hgt < im.h:
                    put(im, xx % im.w, y + hgt, shade(get(im, xx % im.w, y + hgt), 0.6))
        y += hgt + rnd.randrange(0, 3)
        k += 1


def fates(boxes, seed, ground_row=None):
    """Each pane's fate: 0 dark, 1 broken, 2 boarded (the ground storey's boarded more often)."""
    out = []
    for i, b in enumerate(boxes):
        r = h32(b[0], b[1], seed, i)
        low = ground_row is not None and b[3] > ground_row - 150
        out.append(2 if r < (0.38 if low else 0.16) else 1 if r < (0.62 if low else 0.46) else 0)
    return out


def breaks(im, spots, seed, period, brick=True):
    """Holes through the picture (alpha 0) into what lies under it (the composite's Doom), each ragged, a ring of broken
    brick round it, darkest at the hole, the picture's own edge lifted."""
    ps = [G.Patch(cx, cy, rx, ry, seed + 50 + k, period) for k, (cx, cy, rx, ry) in enumerate(spots)]
    for p in ps:
        for y in range(max(0, int(p.cy - p.ry * 1.3) - 10), min(im.h, int(p.cy + p.ry * 1.3) + 11)):
            for xx in range(int(p.cx - p.rx * 1.3) - 10, int(p.cx + p.rx * 1.3) + 11):
                x = xx % im.w
                d = p.sd(xx, y)
                ring = 3 + 5 * p.ringw(xx, y) / 5.4
                if d < 0:
                    im.px[y * im.w + x] = [0, 0, 0, 0]
                elif d < ring and im.px[y * im.w + x][3]:
                    c = brick_at(xx, y, seed + 9) if brick else get(im, x, y)
                    c = shade(c, 0.45 + 0.5 * d / ring)
                    put(im, x, y, c)
                elif d < ring + 1.3 and im.px[y * im.w + x][3]:
                    put(im, x, y, shade(get(im, x, y), 0.62))


def fade(im, seed, k=0.35):
    """Paint and lettering faded, flaking."""
    f = Field(im.w, im.h, seed, 20, 2, 2)
    for y in range(im.h):
        for x in range(im.w):
            p = im.px[y * im.w + x]
            if p[3] == 0:
                continue
            c = (p[0], p[1], p[2])
            g = lum(c)
            c = mix(c, (g, g, g), 0.35)
            c = mix(c, (150, 140, 124), k * (0.7 + 0.6 * f(x, y)))
            if h32(x // 2, y // 2, seed) < 0.035:
                c = shade(c, 0.7)                                            # a flake gone
            p[0], p[1], p[2] = c


def rusted(im, seed, k=0.5):
    f = Field(im.w, im.h, seed, 12, 2, 2)
    for y in range(im.h):
        for x in range(im.w):
            p = im.px[y * im.w + x]
            if p[3] == 0:
                continue
            c = (p[0], p[1], p[2])
            c = mix(c, (lum(c),) * 3, 0.3)
            c = mix(c, RUST, k * f(x, y))
            c = shade(c, 0.8 + 0.25 * f(x + 7, y))
            p[0], p[1], p[2] = c


# --- look 1: by kind ---------------------------------------------------------------------------------------------------
# where the breaks into Doom's stone are (per 512 of a front: (cx, cy, rx, ry), cy from the picture's top); a front not
# named gets one from BREAK_AT by its height
BREAK_AT = {640: [(150, 200, 30, 56), (420, 330, 22, 30)], 512: [(180, 170, 34, 50), (430, 300, 20, 26)],
            384: [(300, 160, 30, 40)], 368: [(200, 150, 28, 44)], 256: [(140, 120, 26, 34)]}
BREAK_SPOTS = {"AJ29MF": [(90, 110, 22, 32), (640, 330, 18, 30)]}      # (the market's: clear of its name)
RENDERED = {"AJ29CF", "AJ29LW", "AJ29CN", "AJ8Y3"}      # a front of render or paint: its render falls to the brick


def front1(base, n, seed):
    """Look 1's front, stone, render or back (and the market's wide front): (picture, holes or not)."""
    W = A.width1(n)
    im = tile_x(base, W) if base.w == 64 else copy(base)
    period = W
    floor_row = A.BAND2.get(n, (None, None))[1]
    boxes0 = pane_boxes(base) if A.KIND[n] in ("front", "sign") or n == "AJ29MF" else []
    bays = W // base.w if base.w == 64 else 1
    boxes = [(x1 + k * base.w, y1, x2 + k * base.w, y2) for k in range(bays) for x1, y1, x2, y2 in boxes0]
    bands = light_bands(base, boxes0)
    weather_out(im, seed, floor_row)
    rnd = random.Random(seed)

    def in_pane(x, y):
        return any(b[0] - 1 <= x < b[2] + 1 and b[1] - 1 <= y < b[3] + 1 for b in boxes)
    # streaks: under each sill, under each light band
    for i, (x1, y1, x2, y2) in enumerate(boxes):
        for j in range(rnd.randrange(1, 3)):
            x = rnd.uniform(x1 + 1, x2 - 1)
            streak(im, x, y2 + 2, rnd.randrange(14, 70), rnd.uniform(2.5, max(3, (x2 - x1) / 3)), seed + 100 + i * 5 + j,
                   alpha=lambda u, v: not in_pane(u, v))
    for k, y in enumerate(bands):
        x = rnd.uniform(0, 30)
        while x < W:
            streak(im, x, y, rnd.randrange(8, 46), rnd.uniform(1.5, 4.5), seed + 400 + k * 37 + int(x),
                   alpha=lambda u, v: not in_pane(u, v))
            x += rnd.uniform(30, 120)
    # the top's run-off: long streaks from the parapet
    x = rnd.uniform(0, 40)
    while x < W:
        streak(im, x, 2, rnd.randrange(40, 160), rnd.uniform(3, 9), seed + 700 + int(x), alpha=lambda u, v: not in_pane(u, v))
        x += rnd.uniform(40, 110)
    # the render fallen, or the brick spalled
    if n in RENDERED:
        ps = []
        for k in range(max(2, W // 90)):
            cx, cy = rnd.uniform(0, W), rnd.uniform(30, (floor_row or im.h) - 150)
            if not in_pane(int(cx), int(cy)):
                ps.append(G.Patch(cx, cy, rnd.uniform(12, 34), rnd.uniform(10, 40), seed + 900 + k, period))
        G.fall(im, ps, seed + 7, period)
    spalls(im, seed + 11, W * im.h // 8000, in_pane, period)
    for k in range(max(2, W // 110)):
        crack(im, rnd.randrange(W), rnd.randrange(0, im.h // 2), rnd.randrange(50, 180), seed + 1200 + k, period,
              avoid=lambda u, v: in_pane(u, v))
    # the panes
    for i, (b, f) in enumerate(zip(boxes, fates(boxes, seed, floor_row))):
        if f == 0:
            dark_pane(im, b, seed + i)
        elif f == 1:
            broken_pane(im, b, seed + 2000 + i)
        else:
            dark_pane(im, b, seed + i)
            boarded(im, b, seed + 3000 + i)
    holes = False
    if n in A.BREAK1:
        spots = BREAK_SPOTS.get(n) or BREAK_AT.get(im.h, BREAK_AT[256])
        if n not in BREAK_SPOTS:
            spots = [(cx * W / 512 if W != 512 else cx, cy, rx, ry) for cx, cy, rx, ry in spots]
        if W < 400:
            spots = spots[:1]
        breaks(im, spots, seed + 5000, period)
        holes = True
    return im, holes


def wall1(base, n, seed):
    W = A.width1(n)
    im = tile_x(base, W) if base.w == 64 and W > 64 else copy(base)
    G.weather(im, seed, im.w, damp=(10, max(20, im.h // 4)), soot=0.32)
    rnd = random.Random(seed)
    if sum(lum(p) for p in base.px) / len(base.px) > 105 and im.h >= 96:
        ps = [G.Patch(rnd.uniform(0, im.w), rnd.uniform(16, im.h - 16), rnd.uniform(8, 20), rnd.uniform(6, 18),
                      seed + 30 + k, im.w) for k in range(max(1, im.w // 120))]
        G.fall(im, ps, seed + 7, im.w)
    for k in range(max(1, im.w // 120)):
        crack(im, rnd.randrange(im.w), rnd.randrange(0, max(1, im.h // 3)), rnd.randrange(30, 120), seed + 60 + k, im.w)
    return im


def fence1(base, n, seed):
    im = tile_x(base, A.width1(n))
    weather_out(im, seed, im.h - 4, soot=0.15)
    rnd = random.Random(seed)
    x = rnd.uniform(0, 30)
    while x < im.w:
        streak(im, x, 1, rnd.randrange(20, 90), rnd.uniform(2, 6), seed + int(x))
        x += rnd.uniform(25, 70)
    spalls(im, seed + 3, im.w * im.h // 1800, lambda u, v: False, im.w)
    for k in range(3):
        crack(im, rnd.randrange(im.w), rnd.randrange(0, 40), rnd.randrange(30, 90), seed + 40 + k, im.w)
    return im


def sign1(base, n, seed):
    im = copy(base)
    boxes = pane_boxes(base)
    weather_out(im, seed, None, soot=0.2, dull=0.2)
    fade(im, seed + 1, 0.3)
    rnd = random.Random(seed)
    for i, b in enumerate(boxes):
        if h32(i, seed) < 0.4:
            broken_pane(im, b, seed + 10 + i)
        else:
            dark_pane(im, b, seed + 10 + i)
    for k in range(max(1, im.w * im.h // 9000)):
        streak(im, rnd.uniform(0, im.w), rnd.randrange(0, max(1, im.h // 3)), rnd.randrange(10, 50), rnd.uniform(2, 5),
               seed + 50 + k, alpha=lambda u, v: im.px[v * im.w + u][3] > 0)
    return im


def trim1(base, n, seed):
    im = copy(base)
    weather_out(im, seed, None, soot=0.15, dull=0.3)
    grey = sum(abs(p[0] - p[2]) for p in base.px) / len(base.px) < 18
    if grey:
        rusted(im, seed + 1, 0.3)
    return im


def masked1(base, n, seed):
    im = copy(base)
    rusted(im, seed, 0.6)
    return im


def flat1(base, n, seed, street=False):
    N = A.width1(n)
    im = tile(base, N, N) if base.w == 64 else copy(base)
    f1, f2 = Field(N, N, seed, 64, 3, 4, N), Field(N, N, seed + 1, 20, 2, 2, N)
    glass = n == "AJ29GF"
    for y in range(N):
        for x in range(N):
            p = im.px[y * N + x]
            c = (p[0], p[1], p[2])
            g = lum(c)
            c = mix(c, (g, g, g), 0.25)
            a = f1(x, y)
            c = mix(c, (96, 88, 74), 0.08 + 0.4 * max(0.0, a - 0.5))          # dust in drifts, stains
            c = shade(c, 0.78 + 0.25 * f2(x, y))
            p[0], p[1], p[2] = c
    rnd = random.Random(seed)
    if glass:                                    # a glass roof: panes gone (black), the rest filthy
        for k in range(14):
            x0, y0 = rnd.randrange(0, N, 16), rnd.randrange(0, N, 32)
            for y in range(y0 + 2, y0 + 30):
                for x in range(x0 + 2, x0 + 14):
                    put(im, x % N, y % N, shade(ROOM_BLACK, 1 + 2 * h32(x, y, seed)))
    for k in range(6 if street else 3):
        crack(im, rnd.randrange(N), rnd.randrange(N - 20), rnd.randrange(40, 140), seed + 10 + k, N, down=rnd.random() < 0.5)
    holes = False
    if street:                                   # weeds in the joints and the cracks: dark green where it is darkest
        for y in range(N):
            for x in range(N):
                c = get(im, x, y)
                if lum(c) < 48 and h32(x, y, seed, 3) < 0.55:
                    put(im, x, y, mix(c, MOSS, 0.6))
        spots = [(rnd.uniform(0, N), rnd.uniform(30, N - 30), rnd.uniform(14, 30), rnd.uniform(12, 28)) for _ in range(2)]
        breaks(im, spots, seed + 77, N, brick=False)
        holes = True
    return im, holes


# --- the package -------------------------------------------------------------------------------------------------------
def tiles(tex, tw, th, w, h):
    """Patches of the IWAD's texture `tex` (tw by th) tiling a w by h composite."""
    return [(tex, x, y) for y in range(0, h, th) for x in range(0, w, tw)]


IWAD_SIZE = {"STONE2": (128, 128), "RROCK09": (64, 64)}


def picture(out, n):
    for d in ("textures", "flats"):
        if f"{d}/{n}.png" in out:
            return unpng(out[f"{d}/{n}.png"])
    raise KeyError(f"MAP30 AFTER's look: the town's picture {n} is not drawn")


def make1(out, tex, keep=()):
    """Look 1's pictures (after30.NAMES1)."""
    made = {}
    for k, n in enumerate(sorted(A.KIND)):
        base = picture(out, n)
        assert (base.w == 64) == (n not in A.NOT64) and A.NOT64.get(n, 64) == base.w, (n, base.w)
        kind, new, seed = A.KIND[n], A.NAMES1[n], 6100 + 37 * k
        holes = False
        if kind in ("front", "stone", "render", "back") or n == "AJ29MF":
            im, holes = front1(base, n, seed)
        elif kind == "wall":
            im = wall1(base, n, seed)
        elif kind == "fence":
            im = fence1(base, n, seed)
        elif kind == "sign":
            im = sign1(base, n, seed)
        elif kind == "trim":
            im = trim1(base, n, seed)
        elif kind == "masked":
            im = masked1(base, n, seed)
        else:
            im, holes = flat1(base, n, seed, street=kind == "street")
        if n in keep:
            made[n] = im.png()                   # (as PNG: the pictures themselves would hold too much memory)
        is_flat = n in A.FLATS
        if holes:
            under = A.BREAK1[n]
            tw, th = IWAD_SIZE[under]
            patch = "AJ30E" + A.code(n)
            out[f"patches/{patch}.png"] = im.png()
            body = composite(new, im.w, im.h, tiles(under, tw, th, im.w, im.h) + [(patch, 0, 0)])
            tex.append(body.replace("WallTexture", "Flat", 1) if is_flat else body)
        else:
            out[f"{'flats' if is_flat else 'textures'}/{new}.png"] = im.png()
    return made


def make(out, look):
    tex = [f"\n// MAP30's AFTER, look {look} (tools/gfx_after30.py, AJAR_AFTER30)\n"]
    made = make1(out, tex, A.BAND2 if look == 2 else ()) if look in (1, 2) else {}
    if look == 2:
        make2(out, tex, made)
    elif look == 3:
        make3(out, tex, made)
    old = out.get("textures.txt", b"")
    old = old if isinstance(old, bytes) else old.encode()
    out["textures.txt"] = old + "".join(tex).encode()


# --- look 2: the ground Doom's -----------------------------------------------------------------------------------------
def cut_ground(src, floor_row, seed):
    """Look 1's picture cut along a ragged line over its ground storey (alpha 0 under it): the line 140 to 200 over the
    foot, wandering, now and then stepping by a course; a ragged band of broken brick 3 to 9 deep along its top edge,
    darkest at the edge, the render or paint over it lifted."""
    im = copy(src)
    f = Field(im.w, 1, seed, 60, 3, 2)
    g = Field(im.w, 1, seed + 1, 9, 2, 1)
    for x in range(im.w):
        j = floor_row - int(140 + 60 * f(x, 0) + 10 * (g(x, 0) - 0.5) + (6 if (x // 23 + seed) % 5 == 0 else 0))
        band = 3 + int(6 * g(x + 5, 0))
        for y in range(max(0, j - band - 2), im.h):
            p = im.px[y * im.w + x]
            if y >= j:
                im.px[y * im.w + x] = [0, 0, 0, 0]
            elif p[3] and y >= j - band:
                put(im, x, y, shade(brick_at(x, y, seed + 3), 0.5 + 0.45 * (j - y) / band))
            elif p[3]:
                put(im, x, y, shade(get(im, x, y), 0.65))
    return im


CROPS = {}


def crop(tex, src, w, h, ox=0, oy=0):
    """A nested texture: w by h of the IWAD's `src` from (ox, oy) (a patch may be laid only whole: a composite of its
    own size cuts it). Named AJ30W<three letters>, one for each (src, w, h, ox, oy)."""
    key = (src, w, h, ox, oy)
    if key not in CROPS:
        k = len(CROPS)
        name = "AJ30W" + "".join("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"[(k // 36 ** e) % 36] for e in (2, 1, 0))
        CROPS[key] = name
        tex.append(composite(name, w, h, [(src, -ox, -oy)]))
    return CROPS[key]


def material(mat, w, h, foot):
    """Patches of the IWAD's `mat` tiling w by h, its rows laid from the foot (row `foot`) up."""
    tw, th = A.IWAD_SIZE[mat]
    y0 = foot % th - th if foot % th else 0
    return [(mat, x, y) for y in range(y0, h, th) for x in range(0, w, tw)]


def ground_fixtures(tex, w, foot, seed):
    """Doom's ground storey along a front w wide, bay by 64 bay: a door between its stops, a light strip, a computer's
    face, plain wall, in an order of its own for each front."""
    out = []
    for k in range(w // 64):
        x = 64 * k
        r = (k + seed) % 4
        if r == 1:
            out += [("DOOR3" if seed % 2 else "DOOR1", x, foot - 72), ("DOORSTOP", x, foot - 128), ("DOORSTOP", x + 56, foot - 128)]
        elif r == 3:
            out += [(crop(tex, "LITE5", 16, 96, 0, 16), x + 24, foot - 112)]
        elif r == 0:
            out += [(crop(tex, "COMPSTA2" if seed % 3 else "COMPSTA1", 48, 56, 8, 36), x + 8, foot - 104)]
    return out


def make2(out, tex, made):
    """Look 2's composites (after30.NAMES2's AJ30B<code>): the ground storey Doom's under look 1's picture."""
    for k, n in enumerate(sorted(A.BAND2)):
        mat, foot = A.BAND2[n]
        up = cut_ground(unpng(made[n]), foot, 7100 + 13 * k)
        patch = "AJ30F" + A.code(n)
        out[f"patches/{patch}.png"] = up.png()
        w, h = up.w, up.h
        under = tiles("STONE2", 128, 128, w, h) if n in A.BREAK1 else []
        body = under + material(mat, w, h, foot) + ground_fixtures(tex, w, foot, k) + [(patch, 0, 0)]
        tex.append(composite(A.NAMES2[n], w, h, body))
    full(out, tex, A.NAMES2)


def full(out, tex, names):
    """The pieces of the ground storey all Doom's (after30.FULL2): the material, a door between its stops at the foot or
    a window in a frame."""
    for k, n in enumerate(sorted(A.FULL2)):
        mat, what = A.FULL2[n]
        base = picture(out, n)
        w, h = base.w, base.h
        body = material(mat, w, h, h)
        if what == "door":
            body += [("DOOR3" if k % 2 else "DOOR1", (w - 64) // 2, h - 72), ("DOORSTOP", (w - 64) // 2, h - 128),
                     ("DOORSTOP", (w - 64) // 2 + 56, h - 128)]
        else:
            body += [(crop(tex, "SUPPORT3", 52, 84, 0, 0), 6, h - 140), (crop(tex, "MODWALL3", 48, 80, 8, 4), 8, h - 138)]
        tex.append(composite(names[n], w, h, body))


# --- look 3: Doom's town -----------------------------------------------------------------------------------------------
WINDOW_IN = {"MODWALL3": (8, 8), "BRWINDOW": (20, 88), "COMPBLUE": (4, 4)}     # where each window texture's inside is


def make3(out, tex, made):
    """Look 3's composites (after30.NAMES3's AJ30C<code>): each building its own Doom front, the size of the town's
    picture, Doom's windows where the town's panes are (a metal frame round a dark inside), its door at its foot."""
    for k, n in enumerate(sorted(A.BUILDING3)):
        mat, win, door = A.BUILDING3[n]
        base = picture(out, n)
        w, h = base.w, base.h
        foot = A.BAND2.get(n, (None, h))[1]
        body = material(mat, w, h, foot)
        if win:
            ix, iy = WINDOW_IN[win]
            for x1, y1, x2, y2 in pane_boxes(base):
                bw, bh = min(x2 - x1, 56), min(y2 - y1, 120)
                body.append((crop(tex, "METAL", bw + 4, bh + 4, 0, 0), x1 - 2, y1 - 2))
                body.append((crop(tex, win, min(bw, 64 - ix), min(bh, 128 - iy), ix, iy), x1, y1))
        if door:
            dw = 64 if door.startswith("BIG") else 40
            dh = 96 if door.startswith("BIG") else 72
            for x in range(0, w, 64 if w <= 128 else 128):
                body.append((crop(tex, "SUPPORT3", dw + 8, dh + 4, 0, 0), x + (64 - dw) // 2 - 4, foot - dh - 4))
                body.append((crop(tex, door, dw, dh, 12 if door.startswith("BIG") else 12, 0), x + (64 - dw) // 2, foot - dh))
        tex.append(composite(A.NAMES3[n], w, h, body))
    full(out, tex, A.NAMES3)
