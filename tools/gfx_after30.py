"""MAP30 AFTER's own look (tools/after30.py; the switch AJAR_AFTER30): its pictures. Only a build with the switch set
draws any of it (gfx.make_all; the switch unset draws it, 0 does not). Every picture is made from the town's own (already in `out`) or composed of the IWAD's
textures by name (TEXTURES); nothing of the IWAD's is drawn here.

"Left standing", the look Vadim chose (AJ30A<code>: after30.NAMES1; the patches of the composites AJ30E<code>):
  front    a building's front eighty years abandoned (drawn 512 wide from the town's 64, eight bays each its own, laid
           by their place: after30's hook): dulled and grimed, soot down from the parapet; under every sill and under
           every cornice or string course damp streaks with a tide line at their foot; the panes (found in the town's
           picture: its glass, navy by night, lit or dark) each dark and grimed, broken (a jagged hole into the black of
           the room, shards left in the frame) or boarded (weathered planks, nailed); the brick spalled, bricks gone,
           long cracks; where the town's picture is rendered or painted the render fallen in ragged patches to the
           brick. At one or two bays an irregular break through the front into Doom's stone (the composite's STONE2
           under the picture; since map30-after-far no drawn ring: hole(), the edge broken brick by brick in the
           courses' steps, a few bricks hanging, the reveal's shadow under the top edge, the stone darker inward)
  stone, render, back   the same without panes (render: patches of render fallen to the brick)
  wall     a room's wall (256 wide): damp from the top with its tide line, soot, plaster fallen in patches, cracks
  fence    the square's fence panels and bills: grimed, damp, chipped to the aggregate
  sign     a name, a door, a shop front: faded, flaking, grimed, its glass dark (at its own size)
  trim     a small piece: dulled, grimed, rust on iron (its own size)
  masked   iron gates and grilles: rusted (the see-through kept)
  flat     floors and ceilings (256 square): dust in drifts, stains, cracks; glass roofs with panes gone
  street   the roadway, pavements and setts (256 square): cracked, weeds in the joints (the ground broken open into
           Doom's rock is no picture: sunk sectors, after30.sunk)
  wound    a long front's large wound at one place (after30.WOUNDS; AJ3W<code><k>, a composite over STONE2 like the
           front's own): a bay or a piece of an upper storey fallen in to Doom's stone behind a ragged edge, a row of
           windows burnt out with the soot fanning up the wall over them, a shop floor broken open
  rubble   (map30-after-far) the heaps under the street's wounds (after30.heaps): the top AJ3WRBF, the sides AJ3WRBW,
           lumps of the fronts' brickwork in their own courses and blocks of Doom's grey stone, dark gaps between
  the Palace   its name (AJ29CN) grimed and flaking, render fallen round the letters, a letter's paint half gone, soot
           down from the cornice, the name still read; its canopy's fascia (AJ29CQ) faded, the gilt rusted, the bulbs
           smashed or gone, rust run down from the sockets; the soffit (AJ29SM) stained
"""
import math
import random

from gfx import Img, unpng, shade
import gfx_bus
import gfx_oldhall as G
from gfx_oldhall import mix, h32, get, put, brick_at, crack, tile_x, composite
import after30 as A

DUST = (124, 114, 100)
DUST_PALE = (168, 156, 136)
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
    """Holes through the picture (alpha 0) into what lies under it (the composite's Doom), each broken as the wall
    breaks (hole(): the edge in the courses' steps, no drawn ring; task map30-after-far)."""
    for k, (cx, cy, rx, ry) in enumerate(spots):
        hole(im, [G.Patch(cx, cy, rx, ry, seed + 50 + k, period)], seed + 70 + k, brick)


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
    im = tile_x(base, W) if W != base.w else copy(base)         # (a 64, or after30.TILED, drawn W wide)
    period = W
    floor_row = A.FOOT1.get(n)
    boxes0 = pane_boxes(base) if A.KIND[n] in ("front", "sign") or n == "AJ29MF" else []
    bays = W // base.w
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
    return im, holes, boxes


def soot_fan(im, x1, x2, y0, height, seed, k=0.9, avoid=None, spread=0.55):
    """Soot fanned up a wall from a burnt opening (x1..x2 its width, y0 its head): widest and faintest at the top."""
    f = Field(im.w, im.h, seed, 14, 2, 2)
    cx, hw0 = (x1 + x2) / 2, (x2 - x1) / 2 + 2
    for y in range(max(0, int(y0 - height)), int(y0) + 2):
        t = min(1.0, max(0.0, (y0 - y) / height))
        hw = hw0 + (y0 - y) * spread
        for xx in range(int(cx - hw) - 1, int(cx + hw) + 2):
            x = xx % im.w
            p = im.px[y * im.w + x]
            if p[3] == 0 or (avoid and avoid(x, y)):
                continue
            e = 1 - min(1.0, abs(xx - cx) / hw)
            a = k * (1 - t) ** 0.8 * e ** 0.6 * (0.55 + 0.6 * f(x, y))
            if a > 0.02:
                put(im, x, y, mix((p[0], p[1], p[2]), SOOT, min(0.95, a)))


def burnt_pane(im, box, seed):
    """A window burnt out: the room black behind it, the frame charred, a glint of ember-brown here and there."""
    x1, y1, x2, y2 = box
    for y in range(max(0, y1 - 1), min(im.h, y2 + 1)):
        for xx in range(x1 - 1, x2 + 1):
            x = xx % im.w
            r = h32(x, y, seed)
            edge = xx in (x1 - 1, x2) or y in (y1 - 1, y2)
            c = (34, 22, 14) if (edge and r < 0.5) else shade(ROOM_BLACK, 1 + 2.5 * r)
            if r > 0.985 and not edge:
                c = (70, 32, 16)
            put(im, x, y, c)


def torn_hole(im, ps, seed, brick=True, drawn_ring=True):
    """(The screen's torn hole, as built in map30-after-look; the fronts' wounds: hole) A large hole through the picture (alpha 0) of the patches ps (a union), its broken edge of brick (or the
    picture's own, darkened) in its shadow. `drawn_ring` False (the screen's cloth, task map30-end: Vadim's note "the
    picture house's torn screen keeps the drawn ring"): no band round it, only the cloth's own edge frayed here and
    there (a pixel of it in its shadow), as cloth tears."""
    def sd(x, y):
        return min(p.sd(x, y) for p in ps)

    def ring(x, y):
        return 6 + 8 * min(p.ringw(x, y) for p in ps) / 5.4
    x0 = int(min(p.cx - p.rx * 1.3 for p in ps)) - 12
    x9 = int(max(p.cx + p.rx * 1.3 for p in ps)) + 13
    y0 = max(0, int(min(p.cy - p.ry * 1.3 for p in ps)) - 12)
    y9 = min(im.h, int(max(p.cy + p.ry * 1.3 for p in ps)) + 13)
    for y in range(y0, y9):
        for xx in range(x0, x9):
            x = xx % im.w
            d = sd(xx, y)
            if d < 0:
                im.px[y * im.w + x] = [0, 0, 0, 0]
                continue
            if not drawn_ring:
                if d < 1.5 and im.px[y * im.w + x][3] and h32(xx, y, seed + 13) < 0.55:     # the frayed edge
                    put(im, x, y, shade(get(im, x, y), 0.6))
                continue
            rg = ring(xx, y)
            if d < rg and im.px[y * im.w + x][3]:          # the broken edge: brick, pale with the dust of its fall
                c = brick_at(xx, y, seed + 9) if brick else get(im, x, y)
                c = mix(c, DUST_PALE, 0.35 * (1 - d / rg) + 0.15 * h32(xx, y, seed + 11))
                put(im, x, y, shade(c, 0.55 + 0.6 * (1 - d / rg) if d > 1.5 else 0.35))
            elif d < rg + 7 and im.px[y * im.w + x][3]:    # the dust and the render cracked round it
                put(im, x, y, mix(get(im, x, y), DUST_PALE, 0.4 * (1 - (d - rg) / 7)))



HOLE_SHADOW, HOLE_DEPTH = (24, 22, 20), (52, 50, 47)     # the reveal's shadow; the stone deep in shade


def hole(im, ps, seed, brick=True):
    """A large hole through the picture (alpha 0: the composite's Doom's stone behind) of the patches ps (a union),
    broken as the wall breaks (task map30-after-far: no drawn outline): the edge follows the courses, each brick (or,
    `brick` False, each block of the stone front) there or gone whole, so that the edge goes in steps; a few bricks
    hanging in the hole from the edge, their shadow under them; just inside the break the shadow of the wall's
    thickness, deepest under the top edge; further in Doom's stone darker toward the depth (dark shapes over it, more
    of them the deeper)."""
    course, length = (6, 16) if brick else (16, 32)
    x0 = int(min(p.cx - p.rx * 1.3 for p in ps)) - 16
    x9 = int(max(p.cx + p.rx * 1.3 for p in ps)) + 17
    y0 = max(0, int(min(p.cy - p.ry * 1.3 for p in ps)) - 16)
    y9 = min(im.h, int(max(p.cy + p.ry * 1.3 for p in ps)) + 17)
    W = x9 - x0
    D = [[min(p.sd(xx, y) for p in ps) for xx in range(x0, x9)] for y in range(y0, y9)]

    def sdat(xx, y):
        return D[min(max(y, y0), y9 - 1) - y0][min(max(xx, x0), x9 - 1) - x0]

    deep = max(1.0, -min(min(r) for r in D))
    rnd = random.Random(seed)
    field = Field(W + 4, y9 - y0 + 4, seed + 21, 14, 3, 2)

    def unit(xx, y):                                    # the brick (block) a pixel is of: its index and centre
        row = y // course
        off = (length // 2) * (row % 2)
        col = (xx + off) // length
        return col, row, col * length - off + length / 2, row * course + course / 2

    def gone(xx, y):
        col, row, ux, uy = unit(xx, y)
        bd = sdat(int(ux), int(uy)) + (h32(col, row, seed, 32) - 0.45) * length * 1.1    # each brick its own chance
        if bd >= 0:
            return False
        return not (bd > -2.2 * course and h32(col, row, seed, 31) < 0.09)      # a brick left hanging
    hole_px = [[False] * W for _ in range(y9 - y0)]
    for y in range(y0, y9):
        for xx in range(x0, x9):
            d = D[y - y0][xx - x0]
            hole_px[y - y0][xx - x0] = gone(xx, y) if d < 2.5 * course else False
    for y in range(y0, y9):
        for xx in range(x0, x9):
            x = xx % im.w
            if not im.px[y * im.w + x][3]:
                continue
            if not hole_px[y - y0][xx - x0]:
                # a kept brick at the break: its broken face a little darker, its underside lit
                if any(hole_px[y - y0][k - x0] for k in (xx - 1, xx + 1) if x0 <= k < x9) or \
                        (y + 1 < y9 and hole_px[y + 1 - y0][xx - x0]):
                    put(im, x, y, shade(get(im, x, y), 0.8 if (y + 1 < y9 and hole_px[y + 1 - y0][xx - x0]) else 0.7))
                continue
            # in the hole: the thickness's shadow under the wall above it (light from above, a little from the left:
            # the left reveal in shade too, one or two pixels), then the stone, darker shapes over it toward the depth
            above = 0
            while above < 12 and y - above - 1 >= y0 and hole_px[y - above - 1 - y0][xx - x0]:
                above += 1
            left = 0
            while left < 3 and xx - left - 1 >= x0 and hole_px[y - y0][xx - left - 1 - x0]:
                left += 1
            shadow_h = 3 + int(5 * h32(xx // 7, seed, 33))
            t = min(1.0, -D[y - y0][xx - x0] / deep)
            if above < shadow_h and y - above - 1 >= y0:
                f = above / shadow_h
                put(im, x, y, shade(mix(HOLE_SHADOW, HOLE_DEPTH, f * 0.7), 0.85 + 0.3 * h32(xx, y, seed, 35)))
            elif left < 1 + (h32(y // 4, seed, 34) < 0.5):
                put(im, x, y, shade(HOLE_DEPTH, 0.8 + 0.3 * h32(xx, y, seed, 37)))
            elif field(xx - x0, y - y0) < 0.2 + 0.5 * t:
                put(im, x, y, shade(HOLE_DEPTH, 0.75 + 0.5 * h32(xx // 2, y // 2, seed, 36) - 0.25 * t))
            else:
                im.px[y * im.w + x] = [0, 0, 0, 0]


class Opening:
    """(hole()'s patch) A real opening's columns c0..c1, rows r0..r1 in the picture: the edge broken round it, every
    brick within OPENING_MARGIN of it gone, the break wandering out from there."""
    def __init__(self, c0, c1, r0, r1, seed):
        self.cx, self.cy = (c0 + c1) / 2, (r0 + r1) / 2
        self.rx, self.ry = (c1 - c0) / 2 + OPENING_MARGIN, (r1 - r0) / 2 + OPENING_MARGIN
        self.seed = seed

    def sd(self, x, y):
        d = max(abs(x - self.cx) - self.rx, abs(y - self.cy) - self.ry)
        return d + 10 * (G.fbm(x, y, self.seed, 4096, 16, 2) - 0.5)


OPENING_MARGIN = 10


def wound(out, tex, aged, boxes, n, name, spec, seed):
    """A long front's large wound (after30.WOUNDS: name, [(kind, ...)]) on a copy of its aged picture, laid by place:
    a composite over STONE2 (AJ3W<code><k>, its patch AJ3P<code><k>)."""
    im = copy(aged)
    rnd = random.Random(seed)
    brick = n not in ("AJ29SF",)
    for k, (kind, c0, c1, r0, r1) in enumerate(spec):
        if kind == "burn":                      # a row of windows burnt out, the soot fanned up over them
            row = [b for b in boxes if c0 <= (b[0] + b[2]) / 2 <= c1 and r0 <= b[1] <= r1]
            assert row, (n, name, kind, c0, c1, r0, r1)
            for i, b in enumerate(row):
                burnt_pane(im, b, seed + 10 * k + i)
            for i, b in enumerate(row):
                soot_fan(im, b[0] - 3, b[2] + 3, b[1] - 1, rnd.uniform(170, 240), seed + 300 + 10 * k + i, 1.0,
                         spread=0.75)
                soot_fan(im, b[0] - 2, b[2] + 2, b[3] + 4, b[3] - b[1] + 10, seed + 350 + 10 * k + i, 0.6,
                         spread=0.1)                # the jambs and the sill blackened
        elif kind == "fall":                    # a bay or a piece of a storey fallen in: Doom's stone behind
            cx, cy, rx, ry = (c0 + c1) / 2, (r0 + r1) / 2, (c1 - c0) / 2, (r1 - r0) / 2
            ps = [G.Patch(cx, cy, rx * 0.8, ry * 0.8, seed + 50 + k, im.w)]
            for j in range(4):
                ps.append(G.Patch(cx + rnd.uniform(-0.45, 0.45) * rx, cy + rnd.uniform(-0.5, 0.5) * ry,
                                  rx * rnd.uniform(0.35, 0.55), ry * rnd.uniform(0.3, 0.5), seed + 60 + 7 * j + k, im.w))
            hole(im, ps, seed + 70 + k, brick)
            soot_fan(im, c0 + 0.2 * (c1 - c0), c1 - 0.2 * (c1 - c0), r0 + 0.25 * (r1 - r0), 60, seed + 90 + k, 0.5)
        elif kind == "opening":                 # a real opening through the front (after30.HOLE: c0..c1, r0..r1):
            hole(im, [Opening(c0, c1, r0, r1, seed + 200 + k)], seed + 210 + k, brick)  # its edge broken round it
        elif kind == "shop":                    # a shop floor broken open: its front gone into Doom's stone
            ps = []
            x = c0 + 20
            while x < c1 - 20:
                ps.append(G.Patch(x, (r0 + r1) / 2 + rnd.uniform(-8, 8), rnd.uniform(34, 52), (r1 - r0) / 2 * rnd.uniform(0.7, 0.95),
                                  seed + 120 + int(x), im.w))
                x += rnd.uniform(40, 60)
            hole(im, ps, seed + 130 + k, brick)
            soot_fan(im, c0 + 10, c1 - 10, r0 + 6, 90, seed + 140 + k, 0.7)
    patch = "AJ3P" + name[4:]
    out[f"patches/{patch}.png"] = im.png()
    tex.append(composite(name, im.w, im.h, tiles("STONE2", 128, 128, im.w, im.h) + [(patch, 0, 0)]))


def palace_sign(base, seed):
    """The Palace's name eighty years on: grimed, flaking, render fallen round the letters (not through them), one
    letter's paint half gone, soot down from the cornice; still read from across the street."""
    im = copy(base)
    weather_out(im, seed, None, soot=0.35, dull=0.3)
    fade(im, seed + 1, 0.22)
    red = lambda c: c[0] > c[1] + 40 and c[0] > 90           # the letters' paint
    letters = [[red(base.px[y * base.w + x]) for x in range(base.w)] for y in range(base.h)]

    def near_letter(x, y):
        return any(letters[yy][xx] for yy in range(max(0, y - 3), min(base.h, y + 4), 3)
                   for xx in range(max(0, x - 3), min(base.w, x + 4), 3))
    rnd = random.Random(seed)
    ps = []
    for cx, cy, rx, ry in ((30, 40, 22, 30), (226, 90, 18, 26), (40, 360, 16, 22), (200, 228, 20, 14), (128, 440, 30, 20)):
        ps.append(G.Patch(cx, cy, rx, ry, seed + 10 + cx, im.w))
    before = list(map(list, im.px))
    G.fall(im, ps, seed + 7, im.w)
    for y in range(im.h):                               # the letters stay: the render falls round them
        for x in range(im.w):
            if near_letter(x, y):
                im.px[y * im.w + x] = before[y * im.w + x]
    for y in range(im.h):                               # the A of PALACE: its paint half flaked to the render
        for x in range(im.w):
            if letters[y][x] and 120 <= x <= 160 and h32(x // 2, y // 2, seed + 3) < 0.45:
                put(im, x, y, mix(get(im, x, y), (150, 136, 112), 0.75))
    x = rnd.uniform(0, 20)
    while x < im.w:
        streak(im, x, 2, rnd.randrange(60, 200), rnd.uniform(3, 8), seed + 400 + int(x),
               alpha=lambda u, v: not letters[v][u])
        x += rnd.uniform(28, 64)
    for k in range(3):
        crack(im, rnd.randrange(im.w), rnd.randrange(0, 200), rnd.randrange(60, 160), seed + 60 + k, im.w,
              avoid=lambda u, v: letters[v][u])
    return im


def canopy_edge(base, seed):
    """The canopy's fascia (64 by 32: gilt rules, a red band, its bulbs): the red faded and stained, the gilt rusted,
    the bulbs smashed (a black socket, a shard) or gone (a rusty hole), rust run down from them."""
    im = copy(base)
    weather_out(im, seed, None, soot=0.3, dull=0.35)
    fade(im, seed + 1, 0.3)
    for y in range(im.h):
        for x in range(im.w):
            c = get(im, x, y)
            if c[0] > 120 and c[1] > 90 and c[2] < 90:                 # the gilt: rusted, dull
                put(im, x, y, mix(c, RUST, 0.45 + 0.3 * h32(x, y, seed)))
    def bulb(x, y):                                                    # the bulbs: grey dots in the red band
        p = base.px[y * base.w + x]
        return 10 <= y <= 22 and abs(p[0] - p[1]) < 40 and lum(p) > 70
    for y in range(im.h):
        for x in range(im.w):
            if bulb(x, y):
                fate = h32(x // 8, seed + 5)
                if fate < 0.55:                                        # smashed: a black socket
                    put(im, x, y, shade(ROOM_BLACK, 1.5 + 2 * h32(x, y, seed + 6)))
                elif fate < 0.8:                                       # gone: a rusty hole
                    put(im, x, y, mix(RUST, SOOT, 0.5))
    for x0 in range(0, im.w, 8):                                       # rust run down from the sockets
        if h32(x0, seed) < 0.6:
            streak(im, x0 + 3, 14, 18, 2.0, seed + x0)
    return im


TORN = {"AJYPB3", "AJYPD3", "AJ29NB", "AJ29BL"}     # the picture house's bills and notice board: torn
SCREEN = "AJYR03"                                 # the screen (the film gone): torn, holed into Doom's stone
TILES_DOWN = {"AJYFF3"}                           # the foyer's chequered floor
DEAD_LAMPS = {"AJYFL3"}                           # the foyer's lamps in the ceiling


def torn_bill(base, n, seed):
    """A bill or a notice eighty years on: faded and grimed, torn away in ragged strips to the wall behind (a dirty
    plaster), a corner peeled and hanging (its back, darker), small holes."""
    im = copy(base)
    weather_out(im, seed, None, soot=0.25, dull=0.3)
    fade(im, seed + 1, 0.35)
    rnd = random.Random(seed)
    w, h = im.w, im.h
    wallc = lambda x, y: shade((112, 104, 90), 0.7 + 0.35 * h32(x // 2, y // 2, seed + 2))
    # torn strips: from an edge, ragged, falling
    tears = []
    for k in range(rnd.randrange(2, 4)):
        side = rnd.choice(("top", "left", "right"))
        tears.append((side, rnd.uniform(0.15, 0.85), rnd.uniform(0.18, 0.4), rnd.uniform(0.25, 0.6), seed + 20 + k))
    for y in range(h):
        for x in range(w):
            u, v = x / w, y / h
            gone = False
            for side, at, width, depth, sd in tears:
                j = 0.06 * (h32(x // 2, y // 3, sd) - 0.5) + 0.05 * math.sin(y * 0.3 + sd)
                if side == "top":
                    gone |= abs(u - at) < width / 2 * (1 - v / depth) + j and v < depth
                elif side == "left":
                    gone |= u < depth * (1 - abs(v - at) / width) + j
                else:
                    gone |= 1 - u < depth * (1 - abs(v - at) / width) + j
            if gone:
                put(im, x, y, wallc(x, y))
            elif h32(x // 3, y // 3, seed + 30) < 0.02:
                put(im, x, y, wallc(x, y))
    # the peeled corner: a triangle of the bill's back, hanging over the bottom right
    c = int(min(w, h) * 0.28)
    for y in range(h - c, h):
        for x in range(w - c, w):
            d = (x - (w - c)) + (y - (h - c))
            if d > c:
                put(im, x, y, wallc(x, y))
            elif d > c - 3:
                put(im, x, y, (60, 54, 44))
    return im


def torn_screen(base, seed):
    """The screen with the film gone eighty years: its cloth grimed and stained in runs, torn in long rents that hang
    open, holed through to Doom's stone (alpha 0: the composite's STONE2), the flaps' backs dark."""
    im = copy(base)
    weather_out(im, seed, None, soot=0.3, dull=0.3)
    rnd = random.Random(seed)
    x = rnd.uniform(0, 20)
    while x < im.w:
        streak(im, x, 2, rnd.randrange(60, im.h - 10), rnd.uniform(4, 10), seed + int(x))
        x += rnd.uniform(18, 46)
    ps = [G.Patch(im.w * 0.34, im.h * 0.42, im.w * 0.16, im.h * 0.32, seed + 50, im.w),
          G.Patch(im.w * 0.42, im.h * 0.62, im.w * 0.1, im.h * 0.22, seed + 51, im.w),
          G.Patch(im.w * 0.78, im.h * 0.3, im.w * 0.07, im.h * 0.2, seed + 52, im.w)]
    torn_hole(im, ps, seed + 60, brick=False, drawn_ring=False)
    for k in range(3):                            # long rents, hanging open a little
        x0 = rnd.uniform(im.w * 0.1, im.w * 0.9)
        y = 0
        while y < im.h * rnd.uniform(0.5, 0.9):
            x0 += rnd.uniform(-1.4, 1.4)
            for dx in range(-1, 2):
                xx = int(x0) + dx
                if 0 <= xx < im.w:
                    im.px[y * im.w + xx] = [0, 0, 0, 0] if dx == 0 else im.px[y * im.w + xx]
                    if dx:
                        put(im, xx, y, shade(get(im, xx, y), 0.4))
            y += 1
    return im


INSIDE = {"AJYG3", "AJYF3", "AJYB3", "AJYW3"}      # the picture house's walls: plaster and tiles down in earnest


def wall1(base, n, seed):
    W = A.width1(n)
    im = tile_x(base, W) if base.w == 64 and W > 64 else copy(base)
    G.weather(im, seed, im.w, damp=(10, max(20, im.h // 4)), soot=0.32)
    rnd = random.Random(seed)
    if n in INSIDE:
        ps = [G.Patch(rnd.uniform(0, im.w), rnd.uniform(10, im.h - 10), rnd.uniform(14, 34), rnd.uniform(10, 30),
                      seed + 30 + k, im.w) for k in range(max(3, im.w * im.h // 7000))]
        G.fall(im, ps, seed + 7, im.w)
    elif sum(lum(p) for p in base.px) / len(base.px) > 105 and im.h >= 96:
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


def board_lamp(out, base, n, new, seed):
    """A lamp of the route board (gfx_bus: 16 by 128, its disc at (8, 54)) eighty years on: aged as a sign; lit, its lens
    a little dulled over the aged housing with its glow, and the board's own brightmap."""
    im = copy(base)
    weather_out(im, seed, None, soot=0.2, dull=0.2)
    fade(im, seed + 1, 0.08)                        # (little: its housing is dark, and dust on it hid the dark lenses)
    streak(im, 3 + 9 * h32(seed, 1), 4 + int(40 * h32(seed, 2)), 20 + int(40 * h32(seed, 3)), 3, seed + 50)
    if n.endswith("0"):                             # dark: the lens's edge caught by the light, so that it stays a lamp
        for y in range(48, 60):
            for x in range(16):
                d = math.hypot(x - 7.5, y - 53.5)
                p = im.px[y * 16 + x]
                if d <= 5.6:
                    p[0], p[1], p[2] = mix((p[0], p[1], p[2]), (96, 94, 92) if 4.4 < d and x + y < 61 else (20, 20, 24), 0.45)
    else:
        for y in range(44, 65):
            for x in range(16):
                d = math.hypot(x - 8, y - 54)
                f = 0.85 if d <= 5.1 else 0.85 * max(0.0, 1 - (d - 5) / (gfx_bus.LAMP_GLOW_R - 5))
                p, q = im.px[y * 16 + x], base.px[y * 16 + x]
                p[0], p[1], p[2] = mix((p[0], p[1], p[2]), (q[0], q[1], q[2]), f)
        out["gldefs.txt"] = out.get("gldefs.txt", b"") + (f'brightmap texture "{new}"\n{{\n\tmap '
                                                          '"brightmaps/ajrlit.png"\n}\n').encode()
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
    if n in TILES_DOWN:                          # tiles gone to the screed in drifts, rubble, the rest loose
        f3 = Field(N, N, seed + 5, 48, 3, 4, N)
        for y in range(N):
            for x in range(N):
                a = f3(x, y)
                if a > 0.56 or (a > 0.46 and h32(x // 8, y // 8, seed + 6) < 0.5):
                    g = 74 + int(30 * h32(x // 2, y // 2, seed + 7))
                    put(im, x, y, (g, g - 6, g - 14) if h32(x, y, seed + 8) > 0.06 else (40, 36, 30))
                elif h32(x // 8, y // 8, seed + 9) < 0.12:
                    put(im, x, y, shade(get(im, x, y), 0.7))            # a loose tile, its edge lifted
    if n in DEAD_LAMPS:                          # a lamp dead: its bowl dark and broken
        for y in range(N):
            for x in range(N):
                c = get(im, x, y)
                put(im, x, y, shade(mix(c, (40, 38, 34), 0.75), 0.6 + 0.3 * h32(x // 3, y // 3, seed + 11)))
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


def make1(out, tex):
    """Look 1's pictures (after30.NAMES1)."""
    for k, n in enumerate(sorted(n for n in A.KIND if n not in A.KIND_LATER and n not in A.KIND_SQUARE
                                 and n not in A.KIND_BENCH and n not in A.KIND_DEPOT and n not in A.KIND_STAIR
                                 and n not in A.KIND_POST and n not in A.KIND_RAIL and n not in A.KIND_OTHER
                                 and n not in A.KIND_TOWN and n not in A.KIND_BOARD)
                          + sorted(list(A.KIND_LATER) + list(A.KIND_LATER_GONE)) + sorted(A.KIND_SQUARE)
                          + sorted(list(A.KIND_BENCH) + list(A.KIND_BENCH_GONE)) + sorted(A.KIND_DEPOT)
                          + sorted(A.KIND_STAIR) + sorted(A.KIND_POST) + sorted(A.KIND_RAIL)
                          + sorted(A.KIND_OTHER) + sorted(A.KIND_TOWN) + sorted(A.KIND_BOARD)):
        if n in A.KIND_LATER_GONE or n in A.KIND_BENCH_GONE:
            continue                    # (its place kept: the seeds after it as they were)
        base = picture(out, n)
        assert base.w == (A.NOT64.get(n) or A.TILED.get(n, 64)), (n, base.w)
        kind, new, seed = A.KIND[n], A.NAMES1[n], 6100 + 37 * k
        holes = False
        if kind in ("front", "stone", "render", "back") or n == "AJ29MF":
            im, holes, boxes = front1(base, n, seed)
            for k2, (wname, spec) in enumerate(A.wounds_of(n)):
                wound(out, tex, im, boxes, n, wname, spec, seed + 8000 + 97 * k2)
        elif kind == "wall":
            im = wall1(base, n, seed)
            for k2, (wname, spec) in enumerate(A.wounds_of(n)):
                wound(out, tex, im, [], n, wname, spec, seed + 8000 + 97 * k2)
        elif kind == "fence":
            im = fence1(base, n, seed)
        elif n == "AJ29CN":
            im = palace_sign(base, seed)
        elif n in TORN:
            im = torn_bill(base, n, seed)
        elif n == SCREEN:
            im, holes = torn_screen(base, seed), True
        elif n == "AJ29CQ":
            im = canopy_edge(base, seed)
        elif n in A.KIND_BOARD:
            im = board_lamp(out, base, n, new, seed)
        elif kind == "sign":
            im = sign1(base, n, seed)
        elif kind == "trim":
            im = trim1(base, n, seed)
        elif kind == "masked":
            im = masked1(base, n, seed)
        else:
            im, holes = flat1(base, n, seed, street=kind == "street")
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


def edge(out, tex):
    """The broken edge of the roadway sunk into Doom's rock (after30.EDGE, the road's side over a SUNK patch): the
    asphalt's crust, 3 to 6 thick and ragged, over ROCK1 (a composite 64 by 16; a lower face hangs from its top)."""
    im = Img(64, 16)
    for x in range(64):
        t = 3 + int(3 * h32(x // 3, 41)) + (1 if h32(x, 42) < 0.3 else 0)
        for y in range(16):
            if y < t:
                g = 46 + int(22 * h32(x, y, 43))
                put(im, x, y, (g, g, g + 2) if h32(x, y, 44) > 0.08 else (90, 86, 80))
            elif y < t + 2:
                im.px[y * 64 + x] = [12, 10, 9, 150 if y == t else 70]
            else:
                im.px[y * 64 + x] = [0, 0, 0, 0]
    out["patches/AJ3PEDGE.png"] = im.png()
    tex.append(composite(A.EDGE, 64, 16, [("ROCK1", 0, 0), ("AJ3PEDGE", 0, 0)]))


STONE_GREY = (92, 90, 86)          # Doom's stone (STONE2's grey) in the fallen pieces


def chunks(N, H, seed, n, sx=1.0, sy=1.0):
    """Fallen pieces over an N by H picture (wrapping across): n seeds, each pixel its nearest's (distances scaled by
    sx, sy: wider than tall for a heap's face); returns (owner index per pixel, its distance to the border)."""
    rnd = random.Random(seed)
    pts = [(rnd.uniform(0, N), rnd.uniform(0, H)) for _ in range(n)]
    own, edge = [], []
    for y in range(H):
        for x in range(N):
            best = []
            for k, (px, py) in enumerate(pts):
                dx = min(abs(x - px), N - abs(x - px)) * sx
                dyy = min(abs(y - py), H - abs(y - py)) * sy
                best.append((dx * dx + dyy * dyy, k))
            best.sort()
            own.append(best[0][1])
            edge.append(best[1][0] ** 0.5 - best[0][0] ** 0.5)
    return pts, own, edge


def piece_colour(k, x, y, seed, kind):
    """A fallen lump's face at (x, y): a piece of brickwork in its own courses (each lump turned its own way), a block
    of Doom's grey stone with its joints, or grit."""
    ox, oy = int(97 * h32(k, seed, 2)), int(53 * h32(k, seed, 3))
    if kind < 0.62:                                  # brick, the fronts' own: a lump of courses
        if h32(k, seed, 4) < 0.35:                   # laid on its end: the courses upright
            x, y = y, x
        return brick_at(x + ox, y + oy, seed + k)
    if kind < 0.9:                                   # Doom's stone: a block, its joint lines dark
        g = 0.7 + 0.25 * h32(k, seed, 5) + 0.12 * h32(x // 2, y // 2, seed + k)
        c = shade(STONE_GREY, g)
        if (x + ox) % 24 == 0 or (y + oy) % 16 == 0:
            c = shade(c, 0.55)
        return c
    return shade(DUST, 0.75 + 0.35 * h32(x, y, seed + k))  # grit


def rubble(N, seed, n, sx, sy, light):
    pts, own, edge = chunks(N, N, seed, n, sx, sy)
    im = Img(N, N)
    for y in range(N):
        for x in range(N):
            k = own[y * N + x]
            c = piece_colour(k, x, y, seed, h32(k, seed, 1))
            px, py = pts[k]
            dx, dyy = (x - px + N / 2) % N - N / 2, (y - py + N / 2) % N - N / 2
            c = shade(c, light(dx, dyy, y) * (0.8 + 0.35 * h32(k, seed, 6)))
            e = edge[y * N + x]
            gap = 0.3 + 1.3 * h32(x // 5, y // 5, seed, 9)       # lumps close here, a deep gap there
            if e < gap:
                c = shade(c, 0.3)                           # the gap between lumps
            elif e < gap + 1.1:
                c = shade(c, 0.72)
            c = mix(c, DUST, 0.12 + 0.18 * h32(x // 3, y // 3, seed + 3))
            put(im, x, y, c)
    return im


def rubble_flat(out):
    """The top of a heap of the fallen front (after30.RUBBLE_FLAT, 64 square): lumps of brickwork, blocks of Doom's
    stone and grit, each lit from the north-west, dark between them."""
    im = rubble(64, 7300, 40, 1.0, 1.0, lambda dx, dyy, y: 1.0 - 0.016 * (dx + dyy))
    out[f"flats/{A.RUBBLE_FLAT}.png"] = im.png()


def rubble_face(out):
    """A heap's side (after30.RUBBLE_FACE, 64 square; a lower face hangs from its top, the heap's top): lumps of the
    fronts' brickwork and blocks of Doom's stone lying on one another, wider than tall, each lit on its top, dark
    gaps between, darker down."""
    im = rubble(64, 7400, 34, 0.7, 1.3, lambda dx, dyy, y: (1.1 - 0.03 * dyy) * (1.05 - 0.4 * y / 64))
    out[f"textures/{A.RUBBLE_FACE}.png"] = im.png()


def make(out):
    tex = ["\n// MAP30's AFTER, Left standing (tools/gfx_after30.py; AJAR_AFTER30=0: not drawn)\n"]
    make1(out, tex)
    edge(out, tex)
    rubble_flat(out)
    rubble_face(out)
    import gfx_asyouwere                # frame b's plate eighty years on, on AFTER's auditorium wall (task map30-then29)
    gfx_asyouwere.plate_after(out)
    old = out.get("textures.txt", b"")
    old = old if isinstance(old, bytes) else old.encode()
    out["textures.txt"] = old + "".join(tex).encode()
