"""MAP25's AFTER, look 3's own art, "The Institute, forty years dead" (tools/gfx_look25_after.py calls make(out, S)
after the base's; tools/look25_after_3.py names it). Every picture here is one of Ajar's own, the one NOW's twin shows
untaken (MAP11's Post Box: tools/gfx_institute.py look 3; the court's brick and paving: tools/gfx_opendoor.py; the
night room's: tools/gfx.py), taken from `out` and aged another forty years; nothing of the IWAD's. Fixed seeds: the
same build draws the same pictures.

  walls (64 wide, as high as their own)   AJ1LB the hall, AJ1CO the corridors, AJ1LA the wings and offices, AJ1AR
            the stores, AJ1PU the pump room's (if any), AJ1CW the court's brick, AJ1XW the night room's: the paint
            faded toward grey and off in large patches down to the plaster (and to the concrete under that), long
            water streaks down from the ceiling line, cracks, a dirt band along the floor of a room of 192, the pipe
            run under the corridor's ceiling rusted; the brick salted, its mortar washed out, a brick or two gone
  pictures  AJ1<wall>B, D, G (where a picture hangs NOW, AFTER: tools/look25_after_3.PIC_KIND): B a board faded
            blank, D a dark panel cracked (a screen, a hatch, glass), G a cabinet's ghost (it stood there: the paint
            behind it kept its colour). Bands across the whole piece (no edge of their own: the piece's ends are its
            edges, wherever the piece starts in the wall's 64)
  floors    AJ1FL, AJ1FC, AJ1FA, AJ1FR (MAP11's lino and the archive's boards), AJ1CF (the court's paving), AJ1XG,
            AJ1XR (the night room's floor and runner): under dust, plaster fallen on them in bits, the lino cracked
            and worn through to the screed, the boards greyed and split
  ceilings  AJ1K<x> (from AJIK<x>3): stained, the tube on its batten dead; AJ1K<x>G the same with a ceiling board
            fallen out (the dark void and a joist across it); AJ1XC the night room's
"""
import math
import random

from gfx import Img, unpng
from gfx_olddoor import grey, toward
from gfx_power import shade

COLD = (150, 156, 164)              # the faded paint drifts toward this
PLASTER = (176, 170, 158)           # under the paint
CONCRETE = (116, 114, 110)          # under the plaster
WATER = (82, 74, 60)                # a water streak
DIRT = (44, 40, 36)                 # the dirt along the floor
DUST = (138, 134, 126)              # the dust over a floor
CRACK = (36, 34, 32)
RUST = (118, 62, 32)
VOID = (16, 15, 15)                 # behind a fallen ceiling board
FLOOR_ROW = 192                     # where the floor is in a room of 192 (CEIL), the wall laid from the ceiling

WALLS = {"AJILB3": "AJ1LB", "AJICO3": "AJ1CO", "AJILA3": "AJ1LA", "AJIAR3": "AJ1AR", "AJIPU3": "AJ1PU"}
FLOORS = {"AJIFL3": "AJ1FL", "AJIFC3": "AJ1FC", "AJIFA3": "AJ1FA", "AJIFR3": "AJ1FR", "AJIFP3": "AJ1FP"}
CEILS = {"AJIKL3": "AJ1KL", "AJIKC3": "AJ1KC", "AJIKA3": "AJ1KA", "AJIKP3": "AJ1KP", "AJIKQ3": "AJ1KQ"}
COURT = {"AJ5CW3": "AJ1CW", "AJ5CF3": "AJ1CF"}
NIGHT = {"AJXW2": "AJ1XW", "AJXC2": "AJ1XC", "AJXG2": "AJ1XG", "AJXR2": "AJ1XR"}
PICS = "BDG"                        # a picture's place AFTER: blank board, dark panel, ghost


def names():
    """{Ajar's name NOW: look 3's} for every surface this file ages (tools/look25_after_3.AJAR)."""
    return {**WALLS, **FLOORS, **CEILS, **COURT, **NIGHT}


def make(out, S):
    for k, (old, new) in enumerate(sorted(WALLS.items())):
        src = out.get(f"textures/{old}.png")
        if src is None:
            continue
        im = age_wall(unpng(src), 7100 + k, pipes=old == "AJICO3")
        out[f"textures/{new}.png"] = im.png()
        for v in PICS:
            out[f"textures/{new}{v}.png"] = picture(im, unpng(src), v, 7150 + k).png()
    for k, (old, new) in enumerate(sorted(FLOORS.items())):
        src = out.get(f"flats/{old}.png")
        if src is not None:
            out[f"flats/{new}.png"] = age_floor(unpng(src), 7200 + k, boards=old == "AJIFR3").png()
    for k, (old, new) in enumerate(sorted(CEILS.items())):
        src = out.get(f"flats/{old}.png")
        if src is not None:
            out[f"flats/{new}.png"] = age_ceiling(unpng(src), 7300 + k).png()
            out[f"flats/{new}G.png"] = age_ceiling(unpng(src), 7300 + k, gap=True).png()
    out["textures/AJ1CW.png"] = age_brick(unpng(out["textures/AJ5CW3.png"]), 7400).png()
    out["flats/AJ1CF.png"] = age_floor(unpng(out["flats/AJ5CF3.png"]), 7401, paving=True).png()
    out["textures/AJ1XW.png"] = age_wall(unpng(out["textures/AJXW2.png"]), 7500, night=True).png()
    out["flats/AJ1XC.png"] = age_ceiling(unpng(out["flats/AJXC2.png"]), 7501, night=True).png()
    out["flats/AJ1XG.png"] = age_floor(unpng(out["flats/AJXG2.png"]), 7502).png()
    out["flats/AJ1XR.png"] = age_floor(unpng(out["flats/AJXR2.png"]), 7503, runner=True).png()


# =============================================================================================================
# NOISE that tiles (a wall repeats every 64 across, a flat every 64 both ways)
# =============================================================================================================
def pnoise(w, h, seed, cell):
    """Smooth value noise over w x h in [0, 1), periodic in both directions (w and h multiples of cell)."""
    rnd = random.Random(seed)
    gw, gh = max(1, w // cell), max(1, h // cell)
    g = [[rnd.random() for _ in range(gw)] for _ in range(gh)]

    def at(x, y):
        fx, fy = (x % w) / cell, (y % h) / cell
        ix, iy = int(fx), int(fy)
        tx, ty = fx - ix, fy - iy
        tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
        x0, x1, y0, y1 = ix % gw, (ix + 1) % gw, iy % gh, (iy + 1) % gh
        return (g[y0][x0] * (1 - tx) * (1 - ty) + g[y0][x1] * tx * (1 - ty) + g[y1][x0] * (1 - tx) * ty
                + g[y1][x1] * tx * ty)
    return at


def fbm(w, h, seed, cells=(32, 16, 8), weights=(0.55, 0.3, 0.15)):
    fs = [pnoise(w, h, seed + k, c) for k, c in enumerate(cells)]
    return lambda x, y: sum(wt * f(x, y) for wt, f in zip(weights, fs))


def get(im, x, y):
    return im.px[(y % im.h) * im.w + x % im.w]


def put(im, x, y, c):
    im.px[(y % im.h) * im.w + x % im.w] = list(c[:3]) + [255]


def blend(im, x, y, c, a):
    if a <= 0:
        return
    p = get(im, x, y)
    put(im, x, y, toward(p, c, min(1.0, a)))


def crack(im, rnd, x, y, length, down=True, col=CRACK):
    """A crack: a wandering dark line, a pale lip beside it."""
    for _ in range(length):
        blend(im, x, y, col, 0.85)
        blend(im, x + 1, y, (200, 196, 186), 0.18)
        if rnd.random() < 0.08:                                  # a branch
            bx, by = x, y
            for _ in range(rnd.randint(3, 9)):
                bx += rnd.choice((-1, 1))
                by += 1 if down else rnd.choice((-1, 1))
                blend(im, bx, by, col, 0.6)
        x += rnd.choice((-1, 0, 0, 1))
        y += 1 if down else rnd.choice((-1, 0, 1))


def fade(p, amount=0.5, cold=0.14, dark=0.9):
    q = toward(p, grey(p), amount)
    q = toward(q, COLD, cold)
    return shade(q, dark)


# =============================================================================================================
# WALLS
# =============================================================================================================
def age_wall(im, seed, pipes=False, night=False):
    """Forty more years on a painted wall: faded toward grey, the paint off in large patches (the plaster under it,
    the concrete under that), water streaks from the ceiling line, cracks, dirt along a floor of 192."""
    rnd = random.Random(seed)
    w, h = im.w, im.h
    src = [list(p) for p in im.px]
    for i, p in enumerate(im.px):
        p[:3] = fade(p, 0.42 if not night else 0.3, 0.12, 0.9 if not night else 1.15)
        if night and p[0] > 180 and p[1] > 150:                  # the stars and the brass line dulled
            p[:3] = toward(p, (128, 118, 92), 0.55)
    # the paint off in large patches: more high up (the damp from the roof) and low (knocks), the plaster under it,
    # where it is deepest the concrete
    n = fbm(w, h, seed + 1, (32, 16, 8, 4), (0.5, 0.27, 0.15, 0.08))
    m = fbm(w, h, seed + 2, (16, 8), (0.7, 0.3))
    top = 12 if pipes else 0
    off = [[False] * w for _ in range(h)]
    for y in range(top, h):
        k = y / FLOOR_ROW
        bias = 0.07 * max(0.0, 1 - k * 3) + 0.05 * max(0.0, (k - 0.75) * 4) if y < FLOOR_ROW else 0.05
        for x in range(w):
            v = n(x, y) + bias
            if v > 0.6:
                off[y][x] = True
                c = PLASTER if v < 0.73 else CONCRETE
                c = shade(c, 0.9 + 0.18 * m(x, y) + rnd.uniform(-0.03, 0.03))
                if night:
                    c = shade(c, 0.8)
                put(im, x, y, c)
    for y in range(top, h):                                      # the paint's edge: a dark lip above, a lifted flake
        for x in range(w):
            if off[y][x] and not off[y - 1][x]:
                put(im, x, y, shade(get(im, x, y), 0.55))
            elif off[y][x] and not off[y][(x - 1) % w]:
                put(im, x, y, shade(get(im, x, y), 0.72))
            elif not off[y][x] and y + 1 < h and off[y + 1][x] and rnd.random() < 0.5:
                put(im, x, y, shade(get(im, x, y), 1.15))
    # water streaks from the ceiling line, long, wandering a little, a tide mark at their edges
    for _ in range(rnd.randint(6, 9)):
        x0, wd = rnd.randrange(w), rnd.randint(2, 6)
        ln = rnd.randint(min(h, 80), min(h, 200))
        drift = 0.0
        for y in range(top, top + ln):
            t = (y - top) / ln
            a = 0.62 * (1 - t ** 1.6)
            drift += rnd.uniform(-0.25, 0.25)
            xc = x0 + int(drift)
            for dx in range(wd):
                edge = dx in (0, wd - 1)
                blend(im, xc + dx, y, shade(WATER, 0.8) if edge else WATER, a * (1.15 if edge else 1))
    # cracks in the plaster
    for _ in range(rnd.randint(2, 4)):
        crack(im, rnd, rnd.randrange(w), rnd.randrange(16, min(h, 150)), rnd.randint(30, 90))
    # the pipe run under the corridor's ceiling (rows 0..12): rust blooms
    if pipes:
        r = pnoise(w, 16, seed + 3, 8)
        for y in range(12):
            for x in range(w):
                v = r(x, y)
                if v > 0.45:
                    blend(im, x, y, RUST if v < 0.7 else shade(RUST, 0.6), min(0.85, (v - 0.45) * 3))
        for _ in range(5):                                       # rust run down from it
            x = rnd.randrange(w)
            for y in range(12, 12 + rnd.randint(20, 60)):
                blend(im, x, y, RUST, 0.5 * (1 - (y - 12) / 60))
    # dirt along the floor (a room of 192 shows rows 0..191; a taller one its own foot too)
    for fl in sorted({min(h, FLOOR_ROW), h}):
        d = pnoise(w, 32, seed + 4, 8)
        for y in range(max(0, fl - 34), fl):
            k = 1 - (fl - y) / 34
            for x in range(w):
                blend(im, x, y, DIRT, (0.65 * k ** 1.4) * (0.75 + 0.5 * d(x, y)))
    im.noise(4, seed + 5)
    return im


def age_brick(im, seed):
    """The court's brick forty years more: salt bloomed white, the mortar washed out of the joints, a brick or two
    gone, streaks down from the sills."""
    rnd = random.Random(seed)
    w, h = im.w, im.h
    n = fbm(w, h, seed + 1, (32, 16), (0.7, 0.3))
    for y in range(h):
        for x in range(w):
            p = get(im, x, y)
            q = fade(p, 0.45, 0.1, 0.92)
            if sum(p[:3]) / 3 > 88 and abs(p[0] - p[1]) < 14:        # a joint: washed out, dark
                q = shade(q, 0.62)
            v = n(x, y)
            if v > 0.55:
                q = toward(q, (196, 194, 186), min(0.6, (v - 0.55) * 2.4))
            put(im, x, y, q)
    for _ in range(3):                                               # bricks gone: a dark hole, its lower lip lit
        course, k = rnd.randrange(16), rnd.randrange(4)
        y0 = course * 8
        x0 = k * 16 - (8 if course % 2 else 0)
        for y in range(y0, y0 + 7):
            for x in range(x0, x0 + 15):
                put(im, x, y, shade(VOID, 1.6 if y < y0 + 5 else 2.4))
    for _ in range(5):
        x0, ln = rnd.randrange(w), rnd.randint(30, 100)
        y0 = rnd.randrange(h)
        for y in range(y0, y0 + ln):
            blend(im, x0, y, WATER, 0.4 * (1 - (y - y0) / ln))
            blend(im, x0 + 1, y, WATER, 0.3 * (1 - (y - y0) / ln))
    for _ in range(2):
        crack(im, rnd, rnd.randrange(w), rnd.randrange(h), rnd.randint(20, 50))
    im.noise(4, seed + 2)
    return im


def picture(wall, src, v, seed):
    """Where a picture hangs NOW: the aged wall with a band across it (rows from the ceiling, as NOW's pictures hang
    in a room of 192). B: a board faded blank in its frame; D: a dark panel, its glass cracked; G: where a cabinet
    stood from the floor, the paint behind it kept (less faded, a dust line at its top)."""
    rnd = random.Random(seed + ord(v))
    im = Img(wall.w, wall.h)
    im.px = [list(p) for p in wall.px]
    w = im.w
    if v == "B":
        y0, y1 = 44, 124
        for y in range(y0, y1):
            for x in range(w):
                c = shade((156, 152, 140), 0.92 + 0.08 * math.sin(y * 0.9) * 0.3 + rnd.uniform(-0.03, 0.03))
                put(im, x, y, c)
        for _ in range(5):                                            # what was pinned there: paler squares
            x0, yy = rnd.randrange(w), rnd.randrange(y0 + 6, y1 - 24)
            for y in range(yy, yy + rnd.randint(14, 22)):
                for x in range(x0, x0 + rnd.randint(10, 18)):
                    blend(im, x, y, (184, 180, 168), 0.5)
        frame_band(im, y0, y1, (74, 62, 50))
    elif v == "D":
        y0, y1 = 52, 116
        for y in range(y0, y1):
            for x in range(w):
                put(im, x, y, shade((34, 38, 42), 0.9 + 0.2 * (y - y0) / (y1 - y0) + rnd.uniform(-0.04, 0.04)))
        for _ in range(3):                                            # the glass cracked: pale lines from a blow
            cx, cy = rnd.randrange(w), rnd.randrange(y0 + 10, y1 - 10)
            for _ in range(5):
                a = rnd.uniform(0, math.tau)
                x, y = cx, cy
                for k in range(rnd.randint(8, 26)):
                    x += math.cos(a)
                    y += math.sin(a)
                    if y0 + 1 < y < y1 - 1:
                        blend(im, int(round(x)), int(round(y)), (150, 156, 160), 0.75)
                    a += rnd.uniform(-0.25, 0.25)
        frame_band(im, y0, y1, (70, 72, 66))
    else:
        y0 = 72
        for y in range(y0, FLOOR_ROW - 6):
            for x in range(w):
                p = get(src, x, y)                                    # the paint as it was NOW, a little dulled
                put(im, x, y, shade(toward(p, grey(p), 0.15), 0.9))
        for x in range(w):
            blend(im, x, y0, DIRT, 0.7)
            blend(im, x, y0 + 1, DIRT, 0.35)
    im.noise(2, seed + 9)
    return im


def frame_band(im, y0, y1, c):
    for x in range(im.w):
        for y in (y0 - 3, y0 - 2, y1, y1 + 1):
            put(im, x, y, shade(c, 0.9 + 0.1 * ((x * 7) % 3)))
        put(im, x, y0 - 1, shade(c, 0.6))
        put(im, x, y1 + 2, shade(c, 0.45))                           # its shadow
        blend(im, x, y1 + 3, DIRT, 0.4)


# =============================================================================================================
# FLOORS AND CEILINGS
# =============================================================================================================
def age_floor(im, seed, boards=False, paving=False, runner=False):
    """Under dust, the plaster fallen on it in bits; lino cracked and worn through to the screed; boards greyed and
    split; paving cracked, what grew in its joints dead."""
    rnd = random.Random(seed)
    w, h = im.w, im.h
    n = fbm(w, h, seed + 1, (32, 16, 8), (0.55, 0.3, 0.15))
    worn = fbm(w, h, seed + 2, (16, 8), (0.7, 0.3))
    for y in range(h):
        for x in range(w):
            p = get(im, x, y)
            q = fade(p, 0.62 if paving else 0.5 if boards else 0.3, 0.06, 0.92)
            if boards:
                q = toward(q, (140, 134, 124), 0.35)                  # the wood gone silver
            if not (boards or paving or runner) and worn(x, y) > 0.64:
                q = shade((112, 108, 102), 0.95 + rnd.uniform(-0.04, 0.04))     # worn through to the screed
            q = toward(q, DUST, 0.16 + 0.3 * n(x, y))
            put(im, x, y, q)
    if boards:                                                       # split along the grain (the boards run down)
        for _ in range(9):
            x, y0 = rnd.randrange(w), rnd.randrange(h)
            for y in range(y0, y0 + rnd.randint(10, 34)):
                blend(im, x, y, CRACK, 0.8)
    else:
        for _ in range(rnd.randint(1, 2)):
            crack(im, rnd, rnd.randrange(w), rnd.randrange(h), rnd.randint(12, 24), down=False, col=(70, 66, 60))
    for _ in range(22):                                              # debris: plaster bits, grit
        x, y = rnd.randrange(w), rnd.randrange(h)
        if rnd.random() < 0.55:
            sz = rnd.choice((1, 1, 2, 2, 3))
            for dy in range(sz):
                for dx in range(sz):
                    put(im, x + dx, y + dy, shade(PLASTER, rnd.uniform(0.92, 1.08)))
            for dx in range(sz):
                blend(im, x + dx, y + sz, DIRT, 0.35)                # its shadow
        elif rnd.random() < 0.4:
            blend(im, x, y, DIRT, 0.3)
    im.noise(4, seed + 3)
    return im


def age_ceiling(im, seed, gap=False, night=False):
    """Stained by the water through the roof, the tube on its batten dead; `gap`: a board of it fallen out, the void
    over it dark, a joist across."""
    rnd = random.Random(seed)
    w, h = im.w, im.h
    for y in range(h):
        for x in range(w):
            p = get(im, x, y)
            if not night and max(p[:3]) > 215:                       # the tube: dead
                put(im, x, y, shade((78, 76, 70), rnd.uniform(0.9, 1.08)))
            elif night and p[0] > 180:                               # the gilt stars gone dull
                put(im, x, y, toward(p, (96, 92, 80), 0.7))
            else:
                put(im, x, y, fade(p, 0.4, 0.1, 0.84 if not night else 1.2))
    if not night:
        for x in range(14, 18):                                      # the tube's ends burnt black
            for y in range(30, 34):
                put(im, x, y, (34, 32, 30))
                put(im, x + 32, y, (34, 32, 30))
    s = fbm(w, h, seed + 1, (32, 16), (0.7, 0.3))
    for y in range(h):
        for x in range(w):
            v = s(x, y)
            if v > 0.5:
                k = min(0.55, (v - 0.5) * 2.2)
                if 0.56 < v < 0.59:                                  # the tide mark of a stain
                    k = 0.7
                blend(im, x, y, (104, 88, 60), k)
    for _ in range(2):
        crack(im, rnd, rnd.randrange(w), rnd.randrange(h), rnd.randint(16, 30), down=False)
    if gap:                                                          # a board fallen: ragged, its void dark
        x0, y0, x1, y1 = 4, 40, 44, 62
        edge = pnoise(64, 64, seed + 2, 8)
        for y in range(y0 - 6, y1 + 6):
            for x in range(x0 - 6, x1 + 6):
                inside = x0 <= x < x1 and y0 <= y < y1
                ragged = (min(x - x0, x1 - 1 - x, y - y0, y1 - 1 - y) + 6 * edge(x, y)) > 3
                if inside and ragged:
                    c = VOID
                    if y % 32 in (50 % 32, 51 % 32, 52 % 32, 53 % 32):  # a joist across the void
                        c = (52, 46, 38)
                    put(im, x, y, shade(c, rnd.uniform(0.9, 1.15)))
                elif inside or (x0 - 2 <= x < x1 + 2 and y0 - 2 <= y < y1 + 2 and rnd.random() < 0.4):
                    blend(im, x, y, (60, 54, 46), 0.6)               # the broken edge
    im.noise(3, seed + 3)
    return im
