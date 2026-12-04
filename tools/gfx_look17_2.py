"""MAP17's and MAP18's look 2, "Plant No. 2" (tools/look17.py, gfx_look17.py: the slots this fills).

The Institute's own production block of the Post Box years: a closed establishment's small factory of the
1960s and 70s, used hard. Nothing older than the Institute and nothing pretty: precast concrete panels, bare,
with their joints, form-tie holes and stains; a dado of dark machine enamel (grey-brown) to 96 under a thin
worn line; asphalt and screed floors with painted lanes and bay marks; ribbed concrete slab ceilings with strip
lights, a band of glass brick high in the big halls; black and yellow hazard edges where there is a drop, a
machine or a way for goods; stencilled inventory numbers in black; safety boards. Greys neutral or warm, never
bluish; buff; black; hazard yellow. No wall, floor or ceiling in a door's colour.

MAP17: the hall a receiving bay (a hazard kick band, bay marks on the asphalt), the store a steel-shelved stock
room; the press hall a heavy shop (steel plate lining to the dado's height, an oil-dark floor); the kiln a
furnace room (heat-stained panels, a lagged white casing banded in steel, gauges); labelling a packing room
(buff enamel, a stencil bench); the wing a shipping dock (a fender rail, pallet racking, a stencilled bay
number, a weighbridge), its way plain panels, the closets a locker room.
MAP18: the yard and the court slab paving between panel walls, the clock tower board-marked concrete with a
square dial; the regulator room a control room in grey steel cabinets; the delay hall a test track (its lanes
painted on asphalt); the stair hall concrete with a painted steel rail; the rotunda a panel hall; the ways panels
on grey lino; the upper rooms the norm-setting bureau (buff walls, grey steel filing, charts, a time clock);
the canteen a works canteen; the basement service ducts (lagged pipes, a boiler in grey casing).
"""
import math
import random

import gfx_institute  # noqa: F401  (the lettering's J, Z, K, W, X)
from gfx import Img, shade, text
from gfx_bus import blend, mix
from gfx_cinema import blot

NAME = "Plant No. 2"
TAU = 2 * math.pi

CONC = (156, 152, 142)          # precast concrete, warm grey
JOINT = (66, 63, 58)
ENAMEL = (76, 70, 62)           # the machine enamel of the dado, grey-brown
LINE = (190, 176, 136)          # the worn line over it
BUFF = (200, 186, 148)
PALE = (206, 202, 188)
BLACK = (26, 26, 24)
HAZ = (222, 184, 38)            # hazard yellow
STEEL = (112, 112, 106)
STEEL_D = (84, 84, 80)
STEEL_L = (168, 168, 160)
GREY = (126, 124, 116)          # grey steel furniture
ASPH = (72, 70, 66)
GLASS = (184, 188, 178)
LAG = (222, 218, 204)           # lagging canvas
SIGNWHITE = (226, 222, 206)
PLATE_GROUND, PLATE_INK = (206, 198, 168), (24, 24, 22)
SIGN = (PLATE_GROUND, PLATE_INK, (40, 40, 38), (112, 106, 92))


# === bands ===========================================================================================
def _h(*k):
    """A fixed number in 0..1 from the numbers k (the same every build)."""
    return random.Random(sum(v * 7919 ** i for i, v in enumerate(k))).random()


def concrete(im, y1, y2, c=CONC, seed=0, var=0.035):
    """Cast concrete: mottled, pores and aggregate (seamless left to right)."""
    rnd = random.Random(seed * 7 + 3)
    ph = _h(seed, 1) * TAU
    for y in range(max(0, y1), min(im.h, y2)):
        for x in range(im.w):
            f = 1 + 0.035 * math.sin(x * TAU / 64 * 2 + ph + y * 0.05) * math.sin(y * 0.031 + ph) + rnd.uniform(-var, var)
            r = rnd.random()
            if r < 0.04:
                f *= 0.84
            elif r < 0.07:
                f *= 1.07
            im.set(x, y, shade(c, f))


def joints(im, y1, y2, rows=(), seed=0, ties=True):
    """Precast panels 64 wide: a joint at x 0, horizontal joints at `rows`; form-tie holes, rust runs."""
    for y in range(max(0, y1), min(im.h, y2)):
        blend(im, 0, y, JOINT, 0.85)
        blend(im, 1, y, JOINT, 0.35)
        blend(im, 63, y, (232, 228, 216), 0.2)
    for r in rows:
        if max(1, y1) <= r < y2 - 1:
            for x in range(64):
                blend(im, x, r, JOINT, 0.85)
                blend(im, x, r + 1, JOINT, 0.3)
                blend(im, x, r - 1, (232, 228, 216), 0.2)
    if ties:
        for y in range(y1 + 22, y2 - 10, 48):
            for x in (16, 47):
                im.disc(x, y, 1.6, (92, 88, 80))
                im.set(x, y, (54, 52, 48))
                if _h(seed, x, y) > 0.5:                     # a rust run from it
                    ln = int(8 + 34 * _h(seed, x, y, 2))
                    for k in range(ln):
                        blend(im, x, y + 2 + k, (120, 96, 70), 0.3 * (1 - k / ln))
                        blend(im, x + 1, y + 2 + k, (120, 96, 70), 0.12 * (1 - k / ln))


def weather(im, y1, y2, seed=0, n=4, c=(92, 86, 76), f=0.22, long=90):
    """Streaks down the wall (water off a joint, a ledge)."""
    rnd = random.Random(seed + 61)
    for _ in range(n):
        x, y = rnd.randrange(64), rnd.randrange(y1, max(y1 + 1, y2 - 20))
        ln, w = rnd.randrange(20, long), rnd.randrange(2, 6)
        for k in range(ln):
            for dx in range(w):
                blend(im, (x + dx) % 64, y + k, c, f * (1 - k / ln) * (0.5 + 0.5 * math.sin((dx + 0.5) / w * math.pi)))


def stains(im, y1, y2, seed=0, n=3, c=(110, 102, 88), f=0.16):
    rnd = random.Random(seed + 71)
    for _ in range(n):
        blot(im, rnd.randrange(64), rnd.randrange(y1, max(y1 + 1, y2)), rnd.randrange(5, 12), c, f, wrap=True)


def grime(im, y2, n=16, c=(40, 37, 32), f=0.4):
    for x in range(im.w):
        for k in range(n):
            blend(im, x, y2 - 1 - k, c, f * (1 - k / n))


def soot(im, y1, y2, f0, f1, seed=0, c=(46, 43, 38)):
    rnd = random.Random(seed + 91)
    for y in range(max(0, y1), min(im.h, y2)):
        f = f0 + (f1 - f0) * (y - y1) / max(1, y2 - y1)
        for x in range(im.w):
            blend(im, x, y, c, max(0, f + rnd.uniform(-0.05, 0.05)))


def paint(im, y1, y2, c, seed=0, keep=0.8):
    """Paint over what is there (its joints and ties show through, as darker)."""
    base = sum(CONC) / 3
    for y in range(max(0, y1), min(im.h, y2)):
        for x in range(im.w):
            p = im.px[y * im.w + x]
            lum = (p[0] + p[1] + p[2]) / 3 / base
            im.set(x, y, shade(c, 1 + (lum - 1) * keep))


def dado(im, y1, y2, c=ENAMEL, seed=0, line=LINE, chips=5):
    """The machine enamel dado: a gloss edge, a thin worn line over it, chips and scuffs, grime at its foot."""
    rnd = random.Random(seed + 83)
    paint(im, y1, y2, c, seed, keep=0.7)
    for x in range(64):
        blend(im, x, y1, (255, 250, 240), 0.14)
        blend(im, x, y1 + 1, (255, 250, 240), 0.06)
        if _h(seed, x // 3, 7) > 0.14:
            for y in (y1 - 3, y1 - 2):
                blend(im, x, y, line, 0.85 if _h(seed, x, y) > 0.2 else 0.45)
    for _ in range(chips):                                        # chips: the concrete shows
        cx, cy, r = rnd.randrange(64), rnd.randrange(y1 + 3, max(y1 + 4, y2 - 3)), rnd.uniform(0.8, 2.3)
        for y in range(int(cy - r), int(cy + r) + 1):
            for x in range(int(cx - r), int(cx + r) + 1):
                if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                    blend(im, x % 64, y, (138, 134, 124), 0.85)
    for _ in range(5):                                            # scuffs low down
        x0, y, ln = rnd.randrange(64), rnd.randrange(max(y1 + 2, y2 - 34), y2 - 3), rnd.randrange(6, 20)
        for k in range(ln):
            blend(im, (x0 + k) % 64, y, (128, 120, 106), 0.35)
    grime(im, y2, 14)


def hazard(im, x1, y1, x2, y2, w=8, off=0, wear=0.0, seed=0):
    """Black and yellow stripes at 45 degrees (a period of 2w: 16 tiles 64)."""
    for y in range(max(0, y1), min(im.h, y2)):
        for x in range(x1, x2):
            k = ((x + y + off) // w) % 2
            c = HAZ if k else BLACK
            if wear and _h(seed, x // 2, y // 2) < wear:
                c = mix(c, (120, 114, 100), 0.6)
            im.set(x, y, c)


def glassband(im, y0, rows=3, seed=0, dirt=0.0):
    """A band of glass brick (16 square, lit from outside), a concrete head and sill."""
    for r in range(rows):
        for k in range(4):
            x0, yy = k * 16, y0 + r * 16
            v0 = _h(seed, r, k) * 0.08
            for y in range(yy, yy + 16):
                for x in range(x0, x0 + 16):
                    u, v = x - x0, y - yy
                    if u < 2 or v < 2:
                        c = (150, 146, 136)
                    else:
                        d = math.hypot(u - 8.5, v - 8.5) / 8
                        c = shade(GLASS, 1.16 - 0.3 * d + 0.05 * math.sin((u + v) * 1.3) - v0)
                    im.set(x, y, c)
    sill = y0 + rows * 16
    im.rect(0, sill, 64, sill + 3, (178, 174, 164))
    im.rect(0, sill + 3, 64, sill + 4, (84, 80, 74))
    im.rect(0, y0 - 2, 64, y0, (96, 92, 86))
    if dirt:
        soot(im, y0, sill, dirt, dirt * 0.5, seed=seed)


def plates(im, y1, y2, c=STEEL_D, seed=0, pw=32, ph=48):
    """Steel plate lining: plates pw by ph from the floor up, seams, bolts, an angle along its top, oil."""
    rnd = random.Random(seed + 97)
    for y in range(y1, y2):
        row = (y2 - 1 - y) // ph
        for x in range(64):
            t = shade(c, 1 + (_h(seed, row, x // pw) - 0.5) * 0.14 + rnd.uniform(-0.03, 0.03))
            if x % pw == 0 or (y2 - y) % ph == 0:
                t = shade(t, 0.55)
            elif x % pw == 1 or (y2 - y) % ph == 1:
                t = shade(t, 1.18)
            im.set(x, y, t)
    for yb in range(y2 - ph + 4, y1, -ph):
        for xb in range(4, 64, pw // 2):
            im.disc(xb, yb, 1.2, shade(c, 1.5))
            im.set(xb + 1, yb + 1, shade(c, 0.5))
    for _ in range(4):                                            # oil and scratches
        blot(im, rnd.randrange(64), rnd.randrange(y1, y2), rnd.randrange(4, 10), (34, 30, 26), 0.35, wrap=True)
    for _ in range(6):
        x, y, ln = rnd.randrange(64), rnd.randrange(y1 + 4, y2 - 4), rnd.randrange(4, 12)
        for k in range(ln):
            blend(im, (x + k) % 64, y - k // 3, (170, 168, 160), 0.4)
    im.rect(0, y1, 64, y1 + 4, shade(STEEL, 1.15))               # the angle along its top
    im.rect(0, y1, 64, y1 + 1, STEEL_L)
    im.rect(0, y1 + 4, 64, y1 + 5, (36, 34, 32))


def lagging(im, y1, y2, seed=0, band=32, bx=10):
    """A lagged pipe or casing along the wall: white canvas, steel bands, a shadow under it."""
    for y in range(y1, y2):
        t = (y - y1 + 0.5) / (y2 - y1)
        f = 0.6 + 0.48 * math.sin(math.pi * t)
        for x in range(64):
            c = shade(LAG, f * (1 + 0.03 * (((x * 3 + y * 5) % 7) - 3) / 3))
            k = (x - bx) % band
            if k < 4:
                c = shade((134, 134, 128), f * (1.15 if k == 1 else 0.8 if k == 3 else 1.0))
            im.set(x, y, c)
    for x in range(64):
        blend(im, x, y2, (30, 28, 26), 0.55)
        blend(im, x, y2 + 1, (30, 28, 26), 0.3)
    stains(im, y1, y2, seed, 2, (150, 130, 96), 0.14)


def rail(im, y, c=(86, 78, 66), t=4, brackets=True):
    """A painted steel tube along the wall, its brackets."""
    for k in range(t):
        f = 0.7 + 0.6 * math.sin(math.pi * (k + 0.5) / t)
        im.rect(0, y + k, 64, y + k + 1, shade(c, f))
    im.rect(0, y + t, 64, y + t + 2, (40, 38, 34))
    if brackets:
        im.rect(30, y + t, 34, y + t + 9, shade(c, 0.8))
        im.rect(28, y + t + 8, 36, y + t + 11, shade(c, 0.65))


def stencil(im, s, x, y, c=BLACK, sc=1, seed=0, wear=0.1):
    """Black stencil letters, a little worn (gfx.text's face)."""
    tmp = Img(len(s) * 6 * sc, 5 * sc, (0, 0, 0, 0))
    text(tmp, s, 0, 0, (255, 255, 255), sc)
    for yy in range(tmp.h):
        for xx in range(tmp.w):
            if tmp.px[yy * tmp.w + xx][0] == 255:
                blend(im, x + xx, y + yy, c, 0.45 if _h(seed, xx, yy) < wear else 0.92)


# === walls =============================================================================================
def rows_of(h):
    """The panels' horizontal joints, laid from the floor: 160 up, then every 128."""
    return [h - 160 - 128 * k for k in range(8) if h - 160 - 128 * k > 4]


def base(im, h, s, c=CONC, ties=True):
    concrete(im, 0, h, c, s)
    joints(im, 0, h, rows_of(h), s, ties)
    stains(im, 0, h, s)


def wall(style, h):
    im = Img(64, h, CONC)
    s = sum(ord(ch) for ch in style) * 3 + h
    big = h >= 256
    if style in ("bay", "hall", "dock"):                       # the receiving bay, the test track, the rotunda, the dock
        base(im, h, s)
        if big:
            glassband(im, 20, 3, s)
        weather(im, 72 if big else 0, h - 96, s, 3)
        dado(im, h - 96, h, seed=s)
        if style == "bay":                                      # a kick band: a way for goods
            hazard(im, 0, h - 14, 64, h - 2, wear=0.18, seed=s)
            im.rect(0, h - 2, 64, h, (30, 28, 26))
        if style == "dock":                                     # the dock's fender: a steel channel on brackets
            im.rect(0, h - 44, 64, h - 30, STEEL_D)
            im.rect(0, h - 44, 64, h - 43, STEEL_L)
            im.rect(0, h - 31, 64, h - 30, (30, 28, 26))
            im.rect(0, h - 30, 64, h - 28, (40, 38, 34))
            for x in (14, 46):
                im.disc(x, h - 37, 1.5, (150, 150, 144))
            hazard(im, 0, h - 10, 64, h - 2, wear=0.25, seed=s)
            im.rect(0, h - 2, 64, h, (30, 28, 26))
    elif style == "heavy":                                      # the press hall: steel lining to the dado's height
        base(im, h, s)
        if big:
            glassband(im, 20, 3, s, dirt=0.35)
        soot(im, 0, h - 96, 0.55, 0.12, seed=s)
        weather(im, 72 if big else 0, h - 96, s, 4, c=(40, 38, 34), f=0.25)
        plates(im, h - 96, h, seed=s)
        grime(im, h, 10, f=0.5)
    elif style == "furnace":                                    # the kiln: heat-stained panels, a lagged casing
        base(im, h, s)
        soot(im, 0, h - 96, 0.6, 0.08, seed=s, c=(70, 54, 40))
        weather(im, 0, h - 96, s, 5, c=(60, 46, 34), f=0.3)
        lagging(im, 36, 76, s)
        im.rect(0, 77, 64, 79, (70, 66, 60))                    # its bearers
        for x in range(14, 64, 32):
            im.rect(x - 1, 79, x + 2, 86, (78, 74, 68))
        dado(im, h - 96, h, seed=s)
        soot(im, h - 96, h, 0.15, 0.25, seed=s + 1)
    elif style == "packing":                                    # labelling: buff enamel over the panels
        base(im, h, s)
        paint(im, 0, h - 96, BUFF, s, keep=0.75)
        for x in range(64):                                     # its gloss
            for y in range(0, h - 96, 1):
                if (y + x // 16) % 37 == 0:
                    blend(im, x, y, (255, 250, 236), 0.05)
        weather(im, 0, h - 96, s, 2, c=(150, 136, 100), f=0.14)
        dado(im, h - 96, h, seed=s)
    elif style == "stock":                                      # the store: steel shelving along the wall
        base(im, h, s)
        dado(im, h - 96, h, seed=s)
        shelving(im, max(16, h - 112), h, s, "cartons", back=False)
    elif style == "panel":                                      # ways and plain rooms
        base(im, h, s)
        weather(im, 0, h - 96, s, 2)
        dado(im, h - 96, h, seed=s)
    elif style == "lockers":                                    # the locker room
        base(im, h, s)
        top = max(10, h - 150)
        for x0 in (0, 32):
            c = shade(GREY, 1 + (_h(s, x0) - 0.5) * 0.06)
            im.rect(x0, top, x0 + 32, h - 6, c)
            im.rect(x0, top, x0 + 32, top + 1, shade(c, 1.3))
            im.rect(x0, top, x0 + 1, h - 6, shade(c, 0.6))
            im.rect(x0 + 31, top, x0 + 32, h - 6, shade(c, 0.5))
            for y in range(top + 8, top + 26, 3):               # its louvres
                im.rect(x0 + 8, y, x0 + 24, y + 1, shade(c, 0.45))
                im.rect(x0 + 8, y + 1, x0 + 24, y + 2, shade(c, 1.2))
            im.rect(x0 + 12, top + 32, x0 + 20, top + 37, (200, 190, 156))   # a card holder
            im.frame(x0 + 12, top + 32, x0 + 20, top + 37, (60, 58, 54), 1)
            im.rect(x0 + 25, top + 46, x0 + 28, top + 60, (60, 60, 58))       # its handle
            im.rect(x0 + 25, top + 46, x0 + 26, top + 60, (170, 170, 164))
        im.rect(0, h - 6, 64, h, (34, 32, 30))
        dent = random.Random(s)
        for _ in range(3):
            blot(im, dent.randrange(64), dent.randrange(top + 40, h - 10), 3, (70, 68, 62), 0.3, wrap=True)
    elif style in ("yardpanel",):                               # the yard and the court
        base(im, h, s)
        im.rect(0, 0, 64, 6, (170, 166, 154))                   # a coping
        im.rect(0, 6, 64, 8, (70, 66, 60))
        weather(im, 8, h - 96, s, 7, c=(80, 76, 66), f=0.3, long=200)
        dado(im, h - 96, h, seed=s)
        grime(im, h, 30, f=0.45)
    elif style in ("ctower", "ctowerclock"):                    # the clock tower: board-marked concrete
        concrete(im, 0, h, (150, 146, 136), s)
        for y in range(0, h):                                   # the boards' marks: long, each its own tone
            r = y // 12
            if y % 12 == 0:
                for x in range(64):
                    blend(im, x, y, (70, 66, 60), 0.22)
            else:
                t = (_h(s, r) - 0.5) * 0.1
                for x in range(64):
                    im.px[y * 64 + x] = list(shade(im.px[y * 64 + x][:3], 1 + t + 0.02 * math.sin(x * TAU / 64 * 3 + r))) + [255]
        joints(im, 0, h, (), s, ties=True)
        im.rect(0, 0, 64, 8, (176, 172, 160))
        im.rect(0, 8, 64, 10, (70, 66, 60))
        im.rect(26, 30, 38, 120, (150, 146, 136))               # a slot of glass brick
        for y in range(32, 118, 12):
            for x in range(28, 36):
                for yy in range(y, y + 10):
                    d = abs(x - 31.5) / 4 + abs(yy - y - 5) / 6
                    im.set(x, yy, shade(GLASS, 1.12 - 0.25 * d))
        for y in (128, 260, h - 120):                           # cast bands
            if 0 < y < h - 8:
                im.rect(0, y, 64, y + 8, (172, 168, 156))
                im.rect(0, y + 8, 64, y + 9, (70, 66, 60))
        weather(im, 10, h - 96, s, 6, c=(76, 72, 64), f=0.3, long=220)
        if style == "ctowerclock":                              # over the doorway: a square dial, at a quarter to twelve
            cx, cy, r = 31.5, 200, 25
            im.rect(int(cx - r - 3), cy - r - 3, int(cx + r + 4), cy + r + 4, (40, 40, 38))
            im.rect(int(cx - r), cy - r, int(cx + r + 1), cy + r + 1, (232, 230, 220))
            for k in range(12):
                a = k * math.pi / 6
                ln = 6 if k % 3 == 0 else 3
                for d in range(r - 2 - ln, r - 2):
                    sx, sy = math.sin(a), -math.cos(a)
                    m = max(abs(sx), abs(sy))
                    im.rect(int(cx + d * sx / m), int(cy + d * sy / m), int(cx + d * sx / m) + 2, int(cy + d * sy / m) + 2,
                            (24, 24, 22))
            for d in range(0, 21):                              # the minute hand at 9
                im.rect(int(cx - d), cy - 1, int(cx - d) + 1, cy + 2, (20, 20, 18))
            for d in range(0, 13):                              # the hour hand, nearly at 12
                a = -0.13
                im.rect(int(cx + d * math.sin(a)) - 1, int(cy - d * math.cos(a)), int(cx + d * math.sin(a)) + 2,
                        int(cy - d * math.cos(a)) + 1, (20, 20, 18))
            im.rect(int(cx) - 1, cy - 1, int(cx) + 3, cy + 3, (20, 20, 18))
        dado(im, h - 96, h, seed=s)
        grime(im, h, 30, f=0.45)
    elif style == "control":                                    # the regulator room: grey steel cabinets
        base(im, h, s)
        top = 8
        for x0 in (0, 32):
            c = shade(GREY, 1 + (_h(s, x0) - 0.5) * 0.05)
            im.rect(x0, top, x0 + 32, h - 6, c)
            im.rect(x0, top, x0 + 32, top + 2, shade(c, 1.25))
            im.rect(x0, top, x0 + 1, h - 6, shade(c, 0.55))
            im.rect(x0 + 31, top, x0 + 32, h - 6, shade(c, 0.45))
            for y in range(top + 6, top + 18, 3):
                im.rect(x0 + 6, y, x0 + 26, y + 1, shade(c, 0.45))
            for y in range(h - 24, h - 12, 3):
                im.rect(x0 + 6, y, x0 + 26, y + 1, shade(c, 0.45))
            im.rect(x0 + 10, top + 22, x0 + 22, top + 27, (204, 194, 160))
            im.frame(x0 + 10, top + 22, x0 + 22, top + 27, (50, 48, 44), 1)
        stencil(im, "2-07", 4, top + 31, seed=s)                # (over the levers' plates)
        im.rect(0, h - 6, 64, h, (32, 30, 28))
        im.rect(0, 0, 64, top, shade(GREY, 0.8))                # the cornice over them
        im.rect(0, top - 1, 64, top, (40, 38, 36))
    elif style == "stair":                                      # the stair hall: concrete, a painted steel rail
        base(im, h, s)
        weather(im, 0, h - 96, s, 3)
        dado(im, h - 96, h, seed=s)
        rail(im, h - 112, (88, 80, 66), 4)
    elif style == "bureau":                                     # the norm-setting bureau: buff walls, a dark dado
        base(im, h, s, ties=False)
        paint(im, 0, h - 96, BUFF, s, keep=0.6)
        im.rect(0, 10, 64, 13, shade(BUFF, 0.86))               # a picture rail
        im.rect(0, 13, 64, 14, (100, 92, 74))
        dado(im, h - 96, h, seed=s, chips=3)
    elif style == "canteen":                                    # the works canteen: pale paint over a glazed tile dado
        base(im, h, s, ties=False)
        paint(im, 0, h - 96, PALE, s, keep=0.6)
        tiles(im, h - 96, h, (150, 146, 136), s)
        im.rect(0, h - 98, 64, h - 95, (110, 104, 92))
        for x in range(64):
            if _h(s, x // 3) > 0.15:
                blend(im, x, h - 99, LINE, 0.6)
        grime(im, h, 12)
    elif style == "kitchen":                                    # the kitchen: pale tiles to 160
        base(im, h, s, ties=False)
        paint(im, 0, h - 160, PALE, s, keep=0.6)
        tiles(im, h - 160, h, (210, 208, 198), s)
        im.rect(0, h - 162, 64, h - 159, (150, 146, 136))
        grime(im, h, 10)
    elif style in ("duct", "boilerhouse"):                      # the basement: service ducts
        base(im, h, s, c=(140, 136, 126))
        stains(im, 0, h, s + 3, 5, (92, 88, 76), 0.22)
        lagging(im, 10, 22, s, bx=6)
        lagging(im, 28, 40, s + 1, bx=22)
        for y in (22, 40):
            for x in (2, 34):
                im.rect(x, y, x + 3, y + 5, (60, 58, 54))
        weather(im, 42, h - 96, s, 3, c=(80, 76, 64))
        dado(im, h - 96, h, seed=s)
        if style == "boilerhouse":
            soot(im, 0, h - 96, 0.5, 0.05, seed=s)
    elif style == "car":                                        # the lift's car: steel plate, a rail, a kick band
        im.rect(0, 0, 64, h, STEEL)
        plates(im, 0, h, c=(110, 110, 104), seed=s, pw=32, ph=64)
        rail(im, h - 44, (150, 150, 144), 4, brackets=True)
        hazard(im, 0, h - 12, 64, h - 2, wear=0.2, seed=s)
        im.rect(0, h - 2, 64, h, (30, 28, 26))
    # --- step faces -------------------------------------------------------------------------------------
    elif style in ("riser", "stairriser"):                      # a concrete riser: a steel nosing, a hazard edge
        concrete(im, 0, h, (140, 136, 128), s)
        im.rect(0, 0, 64, 3, STEEL_L)
        im.rect(0, 3, 64, 4, (50, 48, 44))
        if style == "riser":
            hazard(im, 0, 4, 64, 12, w=8, wear=0.25, seed=s)
        else:
            for x in range(64):
                for y in range(4, 8):
                    blend(im, x, y, HAZ, 0.85 if _h(s, x // 2, y) > 0.2 else 0.4)
        grime(im, h, 30, f=0.35)
    # --- furniture, from the side -------------------------------------------------------------------
    elif style == "steeldesk":                                  # a grey steel desk: two pedestals
        im = Img(64, h, (28, 28, 26))
        im.rect(0, 0, 64, 3, (96, 94, 88))
        im.rect(0, 0, 64, 1, STEEL_L)
        for x0 in (2, 42):
            im.rect(x0, 3, x0 + 20, h - 2, GREY)
            im.rect(x0, 3, x0 + 1, h - 2, shade(GREY, 1.3))
            for y in range(4, h - 4, max(10, (h - 6) // 3)):
                im.frame(x0 + 2, y, x0 + 18, y + max(8, (h - 6) // 3) - 1, shade(GREY, 0.6), 1)
                im.rect(x0 + 6, y + 3, x0 + 14, y + 4, (60, 60, 58))
        im.rect(22, 3, 42, 10, shade(GREY, 0.85))
        im.rect(0, h - 2, 64, h, (20, 20, 18))
    elif style == "steelcounter":                               # a steel counter or a hatch's: panels, a steel top
        im = Img(64, h, GREY)
        plates(im, 6, h, c=GREY, seed=s, pw=32, ph=64)
        im.rect(0, 0, 64, 6, STEEL_L)
        im.rect(0, 0, 64, 1, (220, 220, 214))
        im.rect(0, 6, 64, 7, (40, 38, 36))
        im.rect(0, h - 5, 64, h, (30, 28, 26))
    elif style == "bench":                                      # a steel workbench: a thick top, angle legs, a shelf
        im = Img(64, h, (26, 26, 24))
        im.rect(0, 0, 64, 6, (92, 90, 84))
        im.rect(0, 0, 64, 1, (170, 168, 160))
        im.rect(0, 5, 64, 6, (40, 38, 36))
        for x in (2, 56):
            im.rect(x, 6, x + 6, h, ENAMEL)
            im.rect(x, 6, x + 1, h, shade(ENAMEL, 1.4))
        if h > 40:
            im.rect(8, h - 14, 56, h - 10, shade(ENAMEL, 0.9))
            im.rect(8, h - 14, 56, h - 13, shade(ENAMEL, 1.4))
        if h > 70:
            im.rect(10, 8, 30, 30, GREY)
            im.frame(10, 8, 30, 30, shade(GREY, 0.6), 1)
            im.rect(16, 18, 24, 19, (50, 50, 48))
        stencil(im, "2-3", 38, 10, (200, 190, 150), seed=s)
    elif style == "racking":                                    # pallet racking: cartons on a pallet
        im = Img(64, h, (24, 24, 22))
        rnd = random.Random(s)
        for x0 in range(0, 64, 21):
            c = shade((176, 146, 102), rnd.uniform(0.86, 1.06))
            y0 = 6 + rnd.randrange(0, 6)
            im.rect(x0 + 1, y0, x0 + 20, h - 10, c)
            im.rect(x0 + 1, y0, x0 + 20, y0 + 1, shade(c, 1.2))
            im.rect(x0 + 1, (y0 + h - 10) // 2, x0 + 20, (y0 + h - 10) // 2 + 1, shade(c, 0.6))
            im.rect(x0 + 9, y0, x0 + 12, h - 10, shade(c, 1.1))            # tape
            stencil(im, str(110 + x0 // 21), x0 + 2, y0 + 8, seed=s + x0)
        im.rect(0, h - 10, 64, h - 6, (128, 104, 70))                      # the pallet
        for x in range(0, 64, 16):
            im.rect(x + 2, h - 6, x + 8, h, (110, 88, 58))
        im.rect(0, 0, 64, 5, HAZ)                                          # the rack's beam
        im.rect(0, 4, 64, 5, (90, 74, 20))
    elif style == "canteentable":                               # a works canteen table: buff top, grey legs
        im = Img(64, h, (64, 62, 58))                           # the shade under it
        im.rect(0, 0, 64, 4, BUFF)
        im.rect(0, 0, 64, 1, shade(BUFF, 1.12))
        im.rect(0, 4, 64, 6, (150, 150, 144))                   # its aluminium edge
        im.rect(0, 6, 64, 12, (118, 116, 108))                  # its grey apron
        im.rect(0, 12, 64, 13, (44, 42, 40))
        for x in (4, 56):
            im.rect(x, 12, x + 4, h, (130, 130, 124))
            im.rect(x, 12, x + 1, h, (180, 180, 172))
        im.rect(8, h - 8, 56, h - 6, (110, 110, 104))
    elif style == "kerb":                                       # a precast kerb
        concrete(im, 0, h, (166, 162, 150), s)
        im.rect(0, 0, 64, 3, (196, 192, 180))
        im.rect(0, 0, 1, h, JOINT)
        grime(im, h, 10)
    elif style in ("filing", "steelshelf"):                     # steel shelving: box files or cartons
        im = Img(64, h, (30, 30, 28))
        shelving(im, 0, h, s, "files" if style == "filing" else "cartons", back=True)
    elif style == "planchest":                                  # a grey steel plan chest
        im = Img(64, h, GREY)
        im.rect(0, 0, 64, 3, STEEL_L)
        for y in range(4, h - 4, 8):
            im.rect(1, y, 63, y + 1, shade(GREY, 0.55))
            im.rect(26, y + 3, 38, y + 5, (64, 64, 60))
            im.rect(6, y + 2, 14, y + 6, (204, 194, 160))
        im.rect(0, h - 3, 64, h, (30, 28, 26))
    elif style == "lathe":                                      # a machine in grey enamel, a hazard plinth
        im = Img(64, h, (26, 26, 24))
        c = (98, 96, 88)
        im.rect(0, 6, 22, h - 8, c)                              # its headstock
        im.rect(0, 6, 22, 7, shade(c, 1.35))
        im.rect(22, 18, 64, 30, shade(c, 0.95))                 # its bed
        im.rect(22, 18, 64, 19, shade(c, 1.35))
        im.rect(30, 30, 56, h - 8, shade(c, 0.8))
        for cx, cy in ((11, 20), (44, 40)):                     # hand wheels
            im.disc(cx, cy, 6, (170, 170, 164))
            im.disc(cx, cy, 4, (60, 60, 58))
            im.disc(cx, cy, 1.5, (190, 190, 184))
        stencil(im, "2-114", 2, h - 20, seed=s)
        hazard(im, 0, h - 8, 64, h, w=8, wear=0.2, seed=s)
    elif style == "cooker":                                     # a steel range
        im = Img(64, h, (150, 150, 144))
        for y in range(h):
            for x in range(64):
                im.set(x, y, shade((158, 158, 152), 1 + 0.05 * math.sin(y * 1.7) + random.Random(s + y * 64 + x).uniform(-0.03, 0.03)))
        im.rect(0, 0, 64, 4, (196, 196, 190))
        for x0 in (4, 34):
            im.rect(x0, 14, x0 + 26, h - 8, (128, 128, 122))
            im.frame(x0, 14, x0 + 26, h - 8, (70, 70, 66), 1)
            im.rect(x0 + 4, 17, x0 + 22, 19, (200, 200, 194))
        for x in range(8, 64, 12):
            im.disc(x, 8, 2, (30, 30, 28))
        im.rect(0, h - 5, 64, h, (30, 28, 26))
    elif style == "drums":                                      # oil drums, stacked on pallets
        im = Img(64, h, (22, 22, 20))
        for y0 in range(0, h, 48):
            for x0 in (1, 33):
                c = shade((84, 78, 66), 1 + (_h(s, x0, y0) - 0.5) * 0.12)
                for x in range(x0, x0 + 30):
                    f = 0.6 + 0.55 * math.sin(math.pi * (x - x0 + 0.5) / 30)
                    im.rect(x, y0 + 2, x + 1, y0 + 42, shade(c, f))
                    for yy in (y0 + 14, y0 + 28):
                        im.rect(x, yy, x + 1, yy + 2, shade(c, f * 1.3))
                stencil(im, "2-" + str(40 + (x0 + y0) % 9), x0 + 5, y0 + 19, seed=s + x0 + y0)
            im.rect(0, y0 + 42, 64, y0 + 46, (120, 98, 66))
            im.rect(0, y0 + 46, 64, y0 + 48, (40, 34, 26))
    elif style == "boilercase":                                 # a boiler in grey casing
        im = Img(64, h, GREY)
        plates(im, 0, h - 12, c=shade(GREY, 0.95), seed=s, pw=64, ph=48)
        cy = h // 2
        im.disc(32, cy, 11, (60, 60, 58))                       # a gauge
        im.disc(32, cy, 9, (232, 230, 220))
        for k in range(9):
            a = -2.3 + k * 4.6 / 8
            im.set(int(32 + 7 * math.sin(a)), int(cy - 7 * math.cos(a)), (30, 28, 26))
        for d in range(7):
            im.set(int(32 + d * math.sin(0.7)), int(cy - d * math.cos(0.7)), (30, 28, 26))
        im.rect(20, cy + 16, 44, cy + 24, PLATE_GROUND)
        text(im, "NO 2", 21, cy + 18, BLACK, 1)
        soot(im, 0, h // 3, 0.3, 0.0, seed=s)
        hazard(im, 0, h - 12, 64, h, w=8, wear=0.2, seed=s)
    elif style == "stage":                                      # a loading stage: concrete, a hazard edge
        concrete(im, 0, h, (146, 142, 132), s)
        im.rect(0, 0, 64, 3, STEEL_L)
        im.rect(0, 3, 64, 4, (40, 38, 34))
        hazard(im, 0, 4, 64, 16, wear=0.25, seed=s)
        im.rect(0, 0, 1, h, JOINT)
        grime(im, h, 20)
    elif style == "pier":                                       # a concrete pier, a hazard band about its foot
        concrete(im, 0, h, CONC, s)
        weather(im, 0, h - 64, s, 3)
        hazard(im, 0, h - 64, 64, h - 16, w=8, wear=0.15, seed=s)
        im.rect(0, h - 16, 64, h, (34, 32, 30))
        im.rect(0, h - 65, 64, h - 64, (60, 58, 54))
    else:
        raise SystemExit(f"look 2 (Plant No. 2): no wall style {style!r}")
    im.noise(2, s)
    return im


def tiles(im, y1, y2, c, seed, t=16):
    """Glazed tiles t square from y1 down, a lit top to each."""
    rnd = random.Random(seed + 5)
    for y in range(y1, y2):
        for x in range(64):
            u, v = x % t, (y - y1) % t
            if u == t - 1 or v == t - 1:
                col = shade(c, 0.66)
            else:
                col = shade(c, 1 + (_h(seed, x // t, (y - y1) // t) - 0.5) * 0.06 + rnd.uniform(-0.02, 0.02))
                if v == 0:
                    col = shade(col, 1.08)
            im.set(x, y, col)


def shelving(im, y1, y2, s, what, back=True):
    """Steel shelving: grey uprights, a shelf every 32, box files or cartons on them."""
    rnd = random.Random(s)
    if back:
        im.rect(0, y1, 64, y2, (30, 30, 28))
    for y0 in range(y1, y2 - 8, 32):
        x = 3
        while x < 61:
            if what == "files":
                w = rnd.randrange(6, 10)
                c = rnd.choice(((80, 78, 72), (40, 40, 38), (150, 140, 112), (112, 108, 98), (60, 56, 50)))
                top = y0 + rnd.randrange(5, 10)
                im.rect(x, top, min(61, x + w), y0 + 29, c)
                im.rect(x + 1, top + 5, min(60, x + w - 1), top + 9, (212, 204, 176))
                im.rect(x + w // 2 - 1, top + 14, x + w // 2 + 1, top + 16, (30, 30, 28))
                x += w + 1
            else:
                w = rnd.randrange(12, 22)
                c = shade((174, 146, 104), rnd.uniform(0.82, 1.06))
                top = y0 + rnd.randrange(6, 14)
                im.rect(x, top, min(61, x + w), y0 + 29, c)
                im.frame(x, top, min(61, x + w), y0 + 29, shade(c, 0.62), 1)
                if w > 15:
                    stencil(im, str(rnd.randrange(10, 99)), x + 3, top + 4, seed=s + x)
                x += w + 2
        im.rect(0, y0 + 29, 64, y0 + 32, (138, 138, 132))
        im.rect(0, y0 + 29, 64, y0 + 30, (180, 180, 172))
    for x in (0, 61):
        im.rect(x, y1, x + 3, y2, (120, 120, 114))
        im.rect(x, y1, x + 1, y2, (170, 170, 162))
        for y in range(y1 + 4, y2, 8):
            im.set(x + 1, y, (40, 40, 38))


# === flats ===============================================================================================
def _mottle(x, y, s, a=0.04):
    p = _h(s, 3) * TAU
    return a * math.sin(x * TAU / 64 + p) * math.sin(y * TAU / 64 * 2 + p) + a * 0.6 * math.sin((x + y) * TAU / 64 * 3 + p)


def slab(im, rnd, s, c, light=True, damp=False):
    """A ribbed concrete slab: two ribs a tile, the slab's board marks between, a strip light."""
    for y in range(64):
        k = y % 32
        for x in range(64):
            if k < 10:
                f = 1.06 if 0 < k < 9 else 1.22 if k == 0 else 0.86
            elif k in (10, 11):
                f = 0.56 if k == 10 else 0.7
            else:
                f = 0.84 + (0.04 if (y // 5) % 2 else 0)
            im.set(x, y, shade(c, f + _mottle(x, y, s) + rnd.uniform(-0.03, 0.03)))
    if light:
        im.rect(12, 18, 52, 27, (182, 180, 172))
        im.rect(12, 26, 52, 27, (90, 88, 82))
        im.rect(14, 20, 50, 25, (255, 252, 232))
        im.rect(14, 20, 50, 21, (255, 255, 250))
    if damp:
        for _ in range(3):
            blot(im, rnd.randrange(64), rnd.randrange(64), rnd.randrange(8, 16), (84, 80, 70), 0.25, wrap=True)


def asphalt(im, rnd, s, c=ASPH):
    for y in range(64):
        for x in range(64):
            f = 1 + _mottle(x, y, s, 0.05) + rnd.uniform(-0.07, 0.07)
            r = rnd.random()
            if r < 0.06:
                f *= 1.32
            elif r < 0.1:
                f *= 0.8
            im.set(x, y, shade(c, f))


def screed(im, rnd, s, c=(146, 142, 134), joint=True):
    for y in range(64):
        for x in range(64):
            im.set(x, y, shade(c, 1 + _mottle(x, y, s, 0.04) + rnd.uniform(-0.03, 0.03)))
    for k in range(3):                                          # trowel arcs
        cx, cy, r = rnd.randrange(64), rnd.randrange(64), rnd.randrange(14, 30)
        for t in range(60):
            a = t / 60 * math.pi
            blend(im, int(cx + r * math.cos(a)) % 64, int(cy + r * math.sin(a) * 0.4) % 64, (255, 250, 240), 0.06)
    x, y = rnd.randrange(64), rnd.randrange(64)                 # a hairline crack
    for _ in range(40):
        blend(im, x % 64, y % 64, (60, 58, 54), 0.45)
        x += rnd.choice((0, 1, 1))
        y += rnd.choice((-1, 0, 1))
    if joint:                                                   # its saw-cut joints, 64 apart
        for k in range(64):
            blend(im, 0, k, (50, 48, 44), 0.6)
            blend(im, k, 0, (50, 48, 44), 0.6)


def flat(style):
    s = sum(ord(ch) for ch in style) * 5
    rnd = random.Random(s)
    im = Img(64, 64, CONC)
    if style == "slab":
        slab(im, rnd, s, (150, 146, 138))
    elif style == "slabsoot":
        slab(im, rnd, s, (104, 100, 94))
    elif style == "slabpaint":
        slab(im, rnd, s, (204, 200, 188))
    elif style == "slabbare":
        slab(im, rnd, s, (128, 124, 116), light=False, damp=True)
    elif style == "bulkhead":                                   # the boiler room's lamp: a caged bulkhead
        slab(im, rnd, s, (128, 124, 116), light=False, damp=True)
        im.disc(31.5, 31.5, 12, (52, 52, 50))
        im.disc(31.5, 31.5, 9, (255, 242, 206))
        im.disc(31.5, 31.5, 5, (255, 252, 236))
        for k in (-6, 0, 6):
            im.rect(31 + k, 22, 32 + k, 42, (52, 52, 50))
        im.rect(22, 31, 42, 32, (52, 52, 50))
    elif style == "strip":                                      # a line of strip lights (the lanes' lights)
        slab(im, rnd, s, (150, 146, 138), light=False)
        im.rect(0, 12, 64, 52, (176, 174, 166))
        im.rect(0, 12, 64, 13, (90, 88, 82))
        im.rect(0, 51, 64, 52, (90, 88, 82))
        for y0 in (18, 38):
            im.rect(0, y0, 64, y0 + 8, (255, 252, 232))
            im.rect(0, y0 + 2, 64, y0 + 4, (255, 255, 252))
        for x in range(0, 64, 16):
            im.rect(x, 13, x + 1, 51, (150, 148, 140))
    elif style == "asphalt":
        asphalt(im, rnd, s)
        for _ in range(3):                                      # tyre marks
            y = rnd.randrange(64)
            for x in range(64):
                blend(im, x, y, (40, 38, 36), 0.25)
                blend(im, x, (y + 1) % 64, (40, 38, 36), 0.18)
    elif style == "bayfloor":                                   # asphalt with the bays' corner marks in yellow
        asphalt(im, rnd, s)
        for x in range(-7, 8):
            for y in (0, 1):
                for px, py in ((x, y), (y, x)):
                    if _h(s, px // 2, py // 2) > 0.2:
                        blend(im, px % 64, py % 64, (196, 168, 60), 0.7)
    elif style == "lane":                                       # a lane of the test track: painted edges
        asphalt(im, rnd, s, (78, 76, 72))
        for y in (0, 1, 2, 61, 62, 63):
            for x in range(64):
                blend(im, x, y, (230, 226, 208), 0.9 if _h(s, x // 2, y) > 0.15 else 0.4)
    elif style == "screed":
        screed(im, rnd, s)
    elif style == "oilfloor":                                   # the press hall: oil-dark concrete
        screed(im, rnd, s, (108, 104, 98))
        for _ in range(6):
            blot(im, rnd.randrange(64), rnd.randrange(64), rnd.randrange(6, 16), (30, 28, 24), 0.4, wrap=True)
    elif style == "kilnfloor":                                  # the furnace room: heat and ash on concrete
        screed(im, rnd, s, (138, 132, 122))
        for _ in range(4):
            blot(im, rnd.randrange(64), rnd.randrange(64), rnd.randrange(8, 16), (112, 90, 66), 0.3, wrap=True)
        for _ in range(4):
            blot(im, rnd.randrange(64), rnd.randrange(64), rnd.randrange(5, 12), (70, 68, 64), 0.35, wrap=True)
    elif style == "concrete":                                   # the basement's bare floor, damp
        screed(im, rnd, s, (122, 118, 110))
        for _ in range(5):
            blot(im, rnd.randrange(64), rnd.randrange(64), rnd.randrange(6, 16), (80, 78, 70), 0.3, wrap=True)
    elif style == "lino":                                       # grey lino, marbled, a seam every 64
        for y in range(64):
            for x in range(64):
                im.set(x, y, shade((126, 124, 116), 1 + _mottle(x, y, s, 0.03) + rnd.uniform(-0.02, 0.02)))
        for _ in range(26):                                     # its marbling: short pale and dark streaks
            x, y, ln = rnd.randrange(64), rnd.randrange(64), rnd.randrange(4, 12)
            c = (150, 148, 140) if rnd.random() < 0.6 else (100, 98, 92)
            for k in range(ln):
                blend(im, (x + k) % 64, (y + k // 2) % 64, c, 0.35)
        for y in range(64):
            blend(im, 0, y, (60, 58, 54), 0.55)
        for _ in range(2):
            blot(im, rnd.randrange(64), rnd.randrange(64), rnd.randrange(6, 12), (90, 86, 78), 0.15, wrap=True)
    elif style == "vinyl":                                      # vinyl tiles, 32 square, grey and grey-buff
        for y in range(64):
            for x in range(64):
                q = ((x // 32) + (y // 32)) % 2
                c = (138, 134, 124) if q else (150, 142, 122)
                col = shade(c, 1 + _mottle(x, y, s + q, 0.03) + (_h(s, x // 32, y // 32) - 0.5) * 0.05
                            + rnd.uniform(-0.025, 0.025))
                if x % 32 == 31 or y % 32 == 31:
                    col = shade(c, 0.7)
                im.set(x, y, col)
    elif style == "terrazzo":                                   # the canteen: grey-buff terrazzo, divider strips
        for y in range(64):
            for x in range(64):
                im.set(x, y, shade((168, 162, 148), 1 + rnd.uniform(-0.03, 0.03)))
        for _ in range(260):
            x, y = rnd.randrange(64), rnd.randrange(64)
            c = rnd.choice(((110, 106, 98), (196, 192, 180), (140, 132, 114), (126, 122, 114), (184, 172, 140)))
            blend(im, x, y, c, 0.8)
            if rnd.random() < 0.3:
                blend(im, (x + 1) % 64, y, c, 0.7)
        for k in range(64):
            im.set(0, k, (128, 118, 90))
            im.set(k, 0, (128, 118, 90))
    elif style == "slabpave":                                   # concrete paving slabs, 32 square
        for y in range(64):
            for x in range(64):
                c = shade((150, 146, 136), 1 + (_h(s, x // 32, y // 32) - 0.5) * 0.12 + rnd.uniform(-0.05, 0.05))
                if x % 32 == 0 or y % 32 == 0:
                    c = (70, 68, 62)
                elif x % 32 == 1 or y % 32 == 1:
                    c = shade(c, 1.1)
                im.set(x, y, c)
        for _ in range(4):
            blot(im, rnd.randrange(64), rnd.randrange(64), rnd.randrange(5, 12), (96, 92, 80), 0.2, wrap=True)
    elif style == "pathslab":                                   # the court's paths: small buff slabs
        for y in range(64):
            for x in range(64):
                off = 16 if (y // 16) % 2 else 0
                c = shade((176, 166, 142), 1 + (_h(s, (x + off) // 32, y // 16) - 0.5) * 0.12 + rnd.uniform(-0.04, 0.04))
                if (x + off) % 32 == 0 or y % 16 == 0:
                    c = (92, 88, 78)
                im.set(x, y, c)
    elif style == "chequer":                                    # steel tread plate
        for y in range(64):
            for x in range(64):
                u, v = x % 8, y % 8
                lug = (u == v) if (x // 8 + y // 8) % 2 else (u + v == 7)
                shadow = (u == v + 1) if (x // 8 + y // 8) % 2 else (u + v == 8)
                f = 1 + rnd.uniform(-0.04, 0.04)
                if 2 <= u <= 5 and 1 <= v <= 6:
                    f = 1.35 if lug else 0.75 if shadow else f
                im.set(x, y, shade((106, 106, 100), f))
    # --- tops -----------------------------------------------------------------------------------------
    elif style == "desktop":                                    # a desk's grey lino top
        for y in range(64):
            for x in range(64):
                im.set(x, y, shade((104, 102, 94), 1 + _mottle(x, y, s, 0.04) + rnd.uniform(-0.03, 0.03)))
    elif style == "steeltop":                                   # brushed steel
        for y in range(64):
            for x in range(64):
                im.set(x, y, shade((166, 166, 160), 1 + 0.04 * math.sin(y * 2.3 + x * 0.05) + rnd.uniform(-0.03, 0.03)))
    elif style == "benchtop":                                   # steel plate, scratched and oily
        for y in range(64):
            for x in range(64):
                im.set(x, y, shade((90, 90, 86), 1 + rnd.uniform(-0.04, 0.04)))
        for _ in range(12):
            x, y, ln = rnd.randrange(64), rnd.randrange(64), rnd.randrange(4, 14)
            for k in range(ln):
                blend(im, (x + k) % 64, (y + k // 3) % 64, (170, 168, 160), 0.4)
        blot(im, rnd.randrange(64), rnd.randrange(64), 9, (30, 28, 24), 0.35, wrap=True)
    elif style == "formica":                                    # the canteen's tables: buff, a fine speckle
        for y in range(64):
            for x in range(64):
                im.set(x, y, shade(BUFF, 1 + rnd.uniform(-0.025, 0.025) - (0.06 if rnd.random() < 0.04 else 0)))
    elif style == "cartons":                                    # cartons from above
        for y in range(64):
            for x in range(64):
                u, v = x % 32, y % 32
                c = shade((176, 146, 102), 1 + (_h(s, x // 32, y // 32) - 0.5) * 0.12 + rnd.uniform(-0.03, 0.03))
                if u in (0, 31) or v in (0, 31):
                    c = shade(c, 0.55)
                elif v == 15:
                    c = shade(c, 0.72)
                elif 13 <= u <= 18:
                    c = shade((196, 170, 120), 1 + rnd.uniform(-0.02, 0.02))
                im.set(x, y, c)
    elif style == "soil":
        for y in range(64):
            for x in range(64):
                im.set(x, y, shade((84, 70, 54), 1 + rnd.uniform(-0.12, 0.1)))
    else:
        raise SystemExit(f"look 2 (Plant No. 2): no flat style {style!r}")
    im.noise(2, s)
    return im


# === name plates and pictures ==============================================================================
def plate(im, words, cx, y):
    """A painted steel plate: buff, a black rim, black letters, a screw at each end."""
    tw = len(words) * 6 - 1
    x0 = cx - tw // 2
    im.rect(x0 - 6, y, x0 + tw + 6, y + 13, (30, 28, 26))
    im.rect(x0 - 5, y - 1, x0 + tw + 5, y + 12, PLATE_GROUND)
    im.frame(x0 - 5, y - 1, x0 + tw + 5, y + 12, PLATE_INK, 1)
    im.set(x0 - 3, y + 5, (90, 88, 80))
    im.set(x0 + tw + 2, y + 5, (90, 88, 80))
    text(im, words, x0, y + 3, PLATE_INK, 1)


def sign(im, x1, y1, x2, y2, lines, ground=SIGNWHITE, ink=BLACK, sc=1, rim=BLACK, top=None):
    """A steel safety board: a shadow, a rim, screws, centred lines; `top` (words, ground, ink) a band over them."""
    im.rect(x1 + 1, y1 + 1, x2 + 1, y2 + 1, (30, 28, 26))
    im.rect(x1, y1, x2, y2, ground)
    im.frame(x1, y1, x2, y2, rim, 1)
    y0 = y1
    if top:
        words, tg, ti = top
        im.rect(x1 + 2, y1 + 2, x2 - 2, y1 + 13, tg)
        text(im, words, (x1 + x2) // 2 - (len(words) * 6 - 1) // 2, y1 + 5, ti, 1)
        y0 = y1 + 13
    lh = 6 * sc + 2
    y = (y0 + y2) // 2 - len(lines) * lh // 2 + 1
    for ln in lines:
        text(im, ln, (x1 + x2) // 2 - (len(ln) * 6 * sc - sc) // 2, y, ink, sc)
        y += lh
    for sx, sy in ((x1 + 2, y1 + 2), (x2 - 3, y1 + 2), (x1 + 2, y2 - 3), (x2 - 3, y2 - 3)):
        if not top or sy > y1 + 13:
            im.set(sx, sy, (100, 96, 88))


def hazsign(im, x1, y1, x2, y2, lines, sc=1, seed=0):
    """A board in a black and yellow border, black words on yellow."""
    im.rect(x1 + 1, y1 + 1, x2 + 1, y2 + 1, (30, 28, 26))
    hazard(im, x1, y1, x2, y2, w=5, seed=seed)
    im.rect(x1 + 4, y1 + 4, x2 - 4, y2 - 4, HAZ)
    lh = 6 * sc + 2
    y = (y1 + y2) // 2 - len(lines) * lh // 2 + 1
    for ln in lines:
        text(im, ln, (x1 + x2) // 2 - (len(ln) * 6 * sc - sc) // 2, y, BLACK, sc)
        y += lh


def square_clock(im, cx, cy, r):
    """A square electric clock in a steel case, at a quarter to twelve."""
    im.rect(cx - r - 3, cy - r - 3, cx + r + 4, cy + r + 4, (64, 64, 60))
    im.rect(cx - r - 3, cy - r - 3, cx + r + 4, cy - r - 2, (150, 150, 144))
    im.rect(cx - r, cy - r, cx + r + 1, cy + r + 1, (234, 232, 222))
    for k in range(12):
        a = k * math.pi / 6
        sx, sy = math.sin(a), -math.cos(a)
        m = max(abs(sx), abs(sy))
        for d in range(r - (5 if k % 3 == 0 else 3), r - 1):
            im.set(int(cx + d * sx / m), int(cy + d * sy / m), (24, 24, 22))
            if k % 3 == 0:
                im.set(int(cx + d * sx / m) + 1, int(cy + d * sy / m), (24, 24, 22))
    for d in range(r - 3):                                      # the minute hand at 9
        im.set(cx - d, cy, (20, 20, 18))
        im.set(cx - d, cy + 1, (20, 20, 18))
    for d in range(int(r * 0.6)):                               # the hour hand, nearly at 12
        im.set(int(cx - d * 0.13), cy - d, (20, 20, 18))
        im.set(int(cx - d * 0.13) + 1, cy - d, (20, 20, 18))
    im.rect(cx - 1, cy - 1, cx + 2, cy + 2, (20, 20, 18))


def gauge(im, cx, cy, r, needle=0.8):
    im.disc(cx, cy, r + 2, (58, 58, 54))
    im.disc(cx, cy, r, (232, 230, 220))
    for k in range(11):
        a = -2.3 + k * 4.6 / 10
        for d in range(r - 4, r - 1):
            im.set(int(cx + d * math.sin(a)), int(cy - d * math.cos(a)), (30, 28, 26))
    for d in range(r - 3):
        im.set(int(cx + d * math.sin(needle)), int(cy - d * math.cos(needle)), (30, 28, 26))
    im.disc(cx, cy, 1.5, (30, 28, 26))


def paper(im, x1, y1, x2, y2, c=(228, 222, 200)):
    im.rect(x1 + 1, y1 + 1, x2 + 1, y2 + 1, (40, 38, 34))
    im.rect(x1, y1, x2, y2, c)


def picture(pid, bg):
    im = bg
    h, w = im.h, im.w
    rnd = random.Random(sum(ord(c) for c in pid))
    eye = max(64, h - 72)                                       # about eye height (the walls are laid from the top)
    cx = w // 2
    # --- in Post Box's places ----------------------------------------------------------------------------
    if pid == "clearchute":                                     # by the hopper's chute
        hazsign(im, 4, eye - 40, w - 4, eye + 12, ["STAND", "CLEAR", "OF THE", "CHUTE"])
    elif pid == "gauges":                                       # the kiln's gauges on a steel panel
        im.rect(13, eye - 71, w - 11, eye + 13, (30, 28, 26))
        im.rect(12, eye - 72, w - 12, eye + 12, STEEL)
        im.frame(12, eye - 72, w - 12, eye + 12, STEEL_D, 2)
        plate(im, "FURNACE", cx, eye - 66)
        for gx, lab, nd in ((40, "TEMP", 0.9), (88, "DRAUGHT", -0.4)):
            gauge(im, gx, eye - 30, 15, nd)
            text(im, lab, gx - (len(lab) * 6 - 1) // 2, eye - 10, (230, 226, 210), 1)
            for y in range(0, eye - 72):                        # its capillary up the wall
                im.set(gx + 18, y, (60, 60, 58))
    elif pid == "cardindex":                                    # a grey steel card index cabinet
        x1, y1, x2, y2 = 14, eye - 72, w - 14, h - 4
        im.rect(x1 + 2, y1 + 2, x2 + 2, y2, (26, 26, 24))
        im.rect(x1, y1, x2, y2, GREY)
        im.rect(x1, y1, x2, y1 + 2, STEEL_L)
        dw = (x2 - x1 - 4) // 4
        for r in range(int((y2 - y1 - 8) // 16)):
            for k in range(4):
                x, y = x1 + 2 + k * dw, y1 + 4 + r * 16
                im.frame(x, y, x + dw - 2, y + 14, shade(GREY, 0.55), 1)
                im.rect(x + dw // 2 - 6, y + 3, x + dw // 2 + 4, y + 7, (214, 206, 178))
                im.rect(x + dw // 2 - 4, y + 9, x + dw // 2 + 2, y + 11, (60, 60, 58))
        stencil(im, "2-0416", x1 + 4, y1 - 9, seed=3)
    elif pid == "overalls":                                     # overalls and a helmet on pegs
        im.rect(4, eye - 80, w - 4, eye - 76, STEEL_D)
        for x0, c in ((14, (92, 84, 70)), (40, (70, 68, 62))):
            im.rect(x0 - 1, eye - 76, x0 + 2, eye - 70, (40, 40, 38))
            for y in range(eye - 70, eye + 30):
                ww = 7 + min(5, (y - (eye - 70)) // 6)
                im.rect(x0 - ww, y, x0 + ww, y + 1, shade(c, 1 + 0.06 * math.sin(y * 0.4 + x0)))
            im.rect(x0, eye - 66, x0 + 1, eye + 30, shade(c, 0.6))
            im.rect(x0 - 12, eye - 60, x0 - 8, eye + 4, shade(c, 0.85))      # a sleeve
            stencil(im, "2", x0 - 2, eye - 40, (200, 190, 150), seed=x0)
        im.disc(52, eye - 86, 6, (222, 218, 204))               # a helmet on the end peg
        im.rect(44, eye - 84, 60, eye - 82, (200, 196, 182))
    elif pid == "hatch":                                        # the canteen's serving hatch, the menu beside it
        x1, y1, x2, y2 = 52, eye - 62, w - 8, eye + 2
        im.rect(x1 - 4, y1 - 4, x2 + 4, y2 + 8, STEEL_L)
        im.rect(x1, y1, x2, y2, (40, 38, 34))
        for y in range(y1, y1 + 26, 4):                         # its shutter, half up
            im.rect(x1, y, x2, y + 3, (150, 150, 144))
            im.rect(x1, y + 3, x2, y + 4, (90, 90, 86))
        im.rect(x1 - 6, y2, x2 + 6, y2 + 6, (180, 180, 174))    # its steel ledge
        im.rect(x1 - 6, y2 + 6, x2 + 6, y2 + 7, (40, 38, 34))
        im.rect(x1 + 8, y2 - 10, x1 + 20, y2, (220, 218, 208))  # a cup and a tray in it
        im.rect(x1 + 30, y2 - 6, x1 + 54, y2, (150, 146, 136))
        paper(im, 6, eye - 62, 46, eye + 2, (36, 36, 34))
        im.frame(6, eye - 62, 46, eye + 2, (120, 120, 114), 1)
        for k, ln in enumerate(("MENU", "SOUP", "STEW", "BREAD", "TEA")):
            text(im, ln, 26 - (len(ln) * 6 - 1) // 2, eye - 56 + k * 11, (226, 222, 206), 1)
    elif pid == "worksclock":                                   # a square electric clock, the office's plate
        square_clock(im, cx, eye - 52, 20)
        im.rect(cx - 1, 0, cx + 1, eye - 75, (60, 60, 58))      # its conduit
        plate(im, "WORKS OFFICE", cx, eye - 20)
    elif pid == "shutterdoor":                                  # a steel roller shutter, hazard posts
        x1, x2, top = 14, w - 14, h - 140
        im.rect(x1 - 4, top - 12, x2 + 4, top, (100, 100, 96))  # its box
        im.rect(x1 - 4, top - 12, x2 + 4, top - 11, STEEL_L)
        for y in range(top, h - 6):
            k = (y - top) % 6
            im.rect(x1, y, x2, y + 1, shade((138, 138, 132), 1.15 if k == 0 else 0.6 if k == 5 else 1.0))
        im.rect(x1, h - 8, x2, h - 2, (60, 60, 58))
        for xa in (x1 - 8, x2):
            hazard(im, xa, top, xa + 8, h, w=6)
        stencil(im, "KEEP CLEAR", cx - 29, top + 60, seed=5)
    # --- the look's own ----------------------------------------------------------------------------------
    elif pid == "goodsin":                                      # the receiving bay's works notice
        sign(im, 8, eye - 54, w - 8, eye + 10, ["ALL DELIVERIES", "TO BE BOOKED IN", "AND CHECKED"],
             top=("GOODS INWARDS", BLACK, SIGNWHITE))
    elif pid == "forktrucks":
        hazsign(im, 4, eye - 40, w - 4, eye + 8, ["MIND", "FORK", "TRUCKS"])
    elif pid == "pressdanger":
        sign(im, 10, eye - 54, w - 10, eye + 8, ["KEEP HANDS", "CLEAR OF", "THE PRESS"], top=("DANGER", BLACK, HAZ))
    elif pid == "furnacechart":                                 # a temperature chart pinned to a board (figures invented)
        im.rect(10, eye - 76, w - 10, eye + 12, (70, 66, 58))
        paper(im, 14, eye - 72, w - 14, eye + 8)
        text(im, "FURNACE TEMP", cx - 35, eye - 68, BLACK, 1)
        gx1, gy1, gx2, gy2 = 26, eye - 58, w - 20, eye - 2
        for x in range(gx1, gx2 + 1, 8):
            im.rect(x, gy1, x + 1, gy2, (196, 190, 168))
        for y in range(gy1, gy2 + 1, 8):
            im.rect(gx1, y, gx2, y + 1, (196, 190, 168))
        im.rect(gx1, gy1, gx1 + 1, gy2 + 1, BLACK)
        im.rect(gx1, gy2, gx2 + 1, gy2 + 1, BLACK)
        prev = None
        for x in range(gx1 + 1, gx2):
            t = (x - gx1) / (gx2 - gx1)
            v = min(1, t * 2.6) * 0.8 + 0.04 * math.sin(x * 0.9) - (0.5 if t > 0.86 else 0) * (t - 0.86) * 5
            y = int(gy2 - 2 - v * (gy2 - gy1 - 6))
            im.rect(x, y, x + 1, y + 2, (40, 40, 38))
            if prev is not None and abs(prev - y) > 1:
                im.rect(x, min(prev, y), x + 1, max(prev, y), (40, 40, 38))
            prev = y
        for k, n in enumerate(("0", "4", "8")):
            text(im, n, 18, gy2 - 3 - k * 24, BLACK, 1)
    elif pid == "stencils":                                     # labelling's stencil bench: the board over it
        im.rect(10, eye - 80, w - 10, eye - 8, (96, 92, 84))    # a pegboard
        for y in range(eye - 76, eye - 10, 6):
            for x in range(14, w - 12, 6):
                im.set(x, y, (50, 48, 44))
        for k, ch in enumerate("ABC123"):                       # letter stencils (brass-coloured plates)
            x0, y0 = 16 + (k % 3) * 34, eye - 74 + (k // 3) * 30
            im.rect(x0, y0, x0 + 28, y0 + 24, (176, 156, 104))
            im.frame(x0, y0, x0 + 28, y0 + 24, (120, 104, 64), 1)
            text(im, ch, x0 + 9, y0 + 7, (40, 36, 30), 2)
        im.rect(6, eye + 8, w - 6, eye + 14, STEEL_D)           # the bench
        im.rect(6, eye + 8, w - 6, eye + 9, STEEL_L)
        for x in (10, w - 16):
            im.rect(x, eye + 14, x + 6, h, ENAMEL)
        im.rect(30, eye - 2, 44, eye + 8, (40, 40, 38))         # a tin of black and a brush
        im.rect(30, eye - 2, 44, eye - 1, (90, 90, 86))
        im.rect(56, eye + 4, 84, eye + 7, (150, 120, 76))
        im.rect(84, eye + 3, 92, eye + 8, (30, 30, 28))
    elif pid == "weighbridge":                                  # the weighbridge's dial cabinet and its plate's edge
        x1, x2 = cx - 30, cx + 30
        im.rect(x1 + 2, eye - 78, x2 + 2, h - 14, (28, 26, 24))
        im.rect(x1, eye - 80, x2, h - 16, GREY)
        im.rect(x1, eye - 80, x2, eye - 78, STEEL_L)
        im.disc(cx, eye - 46, 24, (56, 56, 52))
        im.disc(cx, eye - 46, 21, (234, 232, 222))
        for k in range(11):
            a = -2.4 + k * 4.8 / 10
            for d in range(15, 20):
                im.set(int(cx + d * math.sin(a)), int(eye - 46 - d * math.cos(a)), (30, 28, 26))
        for d in range(17):
            im.set(int(cx + d * math.sin(-1.9)), int(eye - 46 - d * math.cos(-1.9)), (30, 28, 26))
        text(im, "KG", cx - 5, eye - 38, BLACK, 1)
        plate(im, "WEIGHBRIDGE", cx, eye - 14)
        stencil(im, "MAX 5000 KG", cx - 32, eye + 6, seed=7)
        hazard(im, 0, h - 14, w, h - 4, w=8)                    # the edge of its plate, at the floor
        im.rect(0, h - 4, w, h, (40, 38, 34))
    elif pid == "bay105":                                       # the bay's number, stencilled big (the dispatcher's board's)
        stencil(im, "BAY", 15, eye - 106, sc=2, seed=1)
        stencil(im, "105", 6, eye - 86, sc=3, seed=2)
        hazard(im, 4, eye - 64, w - 4, eye - 58, w=6)
    elif pid == "plantnotice":                                  # the yard's board
        sign(im, 8, eye - 60, w - 8, eye + 8, ["NO UNAUTHORISED", "ENTRY", "", "PASSES MUST", "BE SHOWN"],
             top=("PLANT NO 2", BLACK, SIGNWHITE))
    elif pid == "timeclock":                                    # a time clock and its card racks
        for rx in (6, w - 42):                                  # the racks
            im.rect(rx, eye - 78, rx + 36, eye + 6, (96, 94, 88))
            im.frame(rx, eye - 78, rx + 36, eye + 6, (50, 48, 44), 1)
            for r in range(7):
                for k in range(3):
                    x, y = rx + 3 + k * 11, eye - 74 + r * 11
                    im.rect(x, y + 6, x + 10, y + 10, (60, 58, 54))
                    if _h(r, k, rx) > 0.25:
                        im.rect(x + 1, y, x + 9, y + 7, (222, 214, 186))
                        im.rect(x + 1, y, x + 9, y + 1, (40, 40, 38))
        x1, x2 = cx - 16, cx + 16                               # the clock
        im.rect(x1 + 2, eye - 70, x2 + 2, eye + 2, (26, 26, 24))
        im.rect(x1, eye - 72, x2, eye, (150, 140, 112))
        im.rect(x1, eye - 72, x2, eye - 71, (196, 186, 150))
        im.disc(cx, eye - 54, 12, (60, 58, 54))
        im.disc(cx, eye - 54, 10, (234, 232, 222))
        for k in range(12):                                     # its marks; the hands at a quarter to twelve
            a = k * math.pi / 6
            im.set(int(cx + 8 * math.sin(a)), int(eye - 54 - 8 * math.cos(a)), (24, 24, 22))
        for d in range(8):
            im.set(cx - d, eye - 54, (20, 20, 18))
        for d in range(6):
            im.set(int(cx - d * 0.13), eye - 54 - d, (20, 20, 18))
        im.rect(cx - 8, eye - 34, cx + 8, eye - 30, (30, 30, 28))  # the card slot
        im.rect(cx - 3, eye - 22, cx + 3, eye - 12, (60, 58, 54))  # the lever
    elif pid == "recorder":                                     # a chart recorder in a grey panel
        x1, y1, x2, y2 = 14, eye - 56, w - 14, eye + 20
        im.rect(x1 + 2, y1 + 2, x2 + 2, y2 + 2, (26, 26, 24))
        im.rect(x1, y1, x2, y2, GREY)
        im.frame(x1, y1, x2, y2, shade(GREY, 0.55), 1)
        im.rect(x1 + 8, y1 + 8, x2 - 8, y2 - 22, (226, 222, 204))
        for x in range(x1 + 12, x2 - 8, 8):
            im.rect(x, y1 + 8, x + 1, y2 - 22, (204, 196, 170))
        prev = None
        for x in range(x1 + 9, x2 - 9):
            y = int((y1 + y2 - 14) / 2 + 9 * math.sin(x * 0.21) * math.sin(x * 0.05) + 3 * math.sin(x * 1.3))
            im.rect(x, y, x + 1, y + 1, (40, 40, 38))
            if prev is not None and abs(prev - y) > 1:
                im.rect(x, min(prev, y), x + 1, max(prev, y), (40, 40, 38))
            prev = y
        plate(im, "RECORDER", cx, y2 - 17)
    elif pid == "testtrack":
        hazsign(im, 14, eye - 46, w - 14, eye + 6, ["CAUTION", "TESTS IN", "PROGRESS"])
    elif pid == "safetyfirst":
        sign(im, 10, eye - 54, w - 10, eye + 8, ["REPORT ALL", "ACCIDENTS", "AT ONCE"], top=("SAFETY FIRST", BLACK, HAZ))
    elif pid == "prodchart":                                    # an output chart against its norm (figures invented)
        im.rect(8, eye - 78, w - 8, eye + 12, (70, 66, 58))
        paper(im, 12, eye - 74, w - 12, eye + 8)
        text(im, "OUTPUT", cx - 17, eye - 70, BLACK, 1)
        gx1, gy2 = 22, eye + 2
        for k in range(12):
            v = 0.45 + 0.5 * _h(k, 17)
            x = gx1 + k * 7
            hgt = int(v * 40)
            im.rect(x, gy2 - hgt, x + 5, gy2, (60, 58, 54) if v >= 0.7 else (150, 144, 128))
        im.rect(gx1 - 2, gy2, gx1 + 86, gy2 + 1, BLACK)
        for x in range(gx1 - 2, gx1 + 86, 4):                   # the norm, dashed
            im.rect(x, gy2 - 28, x + 2, gy2 - 27, BLACK)
        text(im, "NORM", gx1, gy2 - 48, BLACK, 1)
        im.rect(gx1 + 2, gy2 - 42, gx1 + 3, gy2 - 29, BLACK)
    elif pid == "goggles":
        sign(im, 4, eye - 48, w - 4, eye + 4, ["GOGGLES", "MUST BE", "WORN"], top=("NOTICE", BLACK, SIGNWHITE))
    elif pid == "shiftrota":                                    # the canteen's shift rota (no fact of the level)
        im.rect(6, eye - 78, w - 6, eye + 10, (70, 66, 58))
        paper(im, 10, eye - 74, w - 10, eye + 6)
        text(im, "SHIFT ROTA", cx - 29, eye - 70, BLACK, 1)
        days = "MTWTFSS"
        for k, d in enumerate(days):
            text(im, d, 34 + k * 12, eye - 58, BLACK, 1)
        for r, crew in enumerate("ABC"):
            y = eye - 46 + r * 14
            text(im, crew, 18, y, BLACK, 1)
            im.rect(14, y - 3, w - 14, y - 2, (150, 144, 128))
            for k in range(7):
                v = "123-"[(k // 2 + r) % 4] if k < 6 else "-"
                text(im, v, 34 + k * 12, y, (40, 40, 38), 1)
    elif pid == "boilerhouse":
        sign(im, 10, eye - 56, w - 10, eye + 6, ["AUTHORISED", "PERSONS ONLY"], top=("BOILER HOUSE", BLACK, HAZ))
    else:
        raise SystemExit(f"look 2 (Plant No. 2): no picture {pid!r}")
    return im


# === the places ===========================================================================================
def _p(wall, floor, ceil, **more):
    return dict(wall=wall, floor=floor, ceil=ceil, **more)


DEFAULT = dict(
    sides=dict(DS="steeldesk", US="steelcounter", B4="bench", B6="bench", B9="bench", TS="canteentable", GF="steelcounter",
               SK="filing", TK="lathe", PS="stage", PI="pier", MC="lathe", SR="riser"),
    tops=dict(DT="desktop", UT="steeltop", BT="benchtop", TT="formica", PT="screed", GT="screed"),
    step="riser",
    pics=dict(WS="clearchute", GA="gauges", CI="cardindex", CT="overalls", MN="hatch", NB="worksclock",
              SD="shutterdoor", ST="shutterdoor", MO="goodsin", FD="goodsin", BB="safetyfirst", CB="cardindex",
              CP="safetyfirst"),
)
PLACES = {
    # MAP17
    "hall": _p("bay", "bayfloor", "slab"),
    "store": _p("stock", "screed", "slab"),
    "press": _p("heavy", "oilfloor", "slabsoot"),
    "kiln": _p("furnace", "kilnfloor", "slabsoot"),
    "label": _p("packing", "screed", "slab", sides=dict(B6="bench")),
    "wing": _p("dock", "asphalt", "slab", sides=dict(B6="racking"), tops=dict(BT="cartons")),
    "closet": _p("lockers", "lino", "slabpaint"),
    "way": _p("panel", "lino", "slab"),
    # MAP18: the yard
    "yard": _p("yardpanel", "slabpave", "slab", sides=dict(PS="stage"), tops=dict(PT="screed")),
    "hut": _p("bureau", "lino", "slabpaint"),
    "hutarchive": _p("bureau", "vinyl", "slabpaint", sides=dict(SK="filing")),
    "court": _p("yardpanel", "slabpave", "slab", flats=dict(FL="pathslab"), sides=dict(TS="kerb"), tops=dict(TT="soil")),
    "tower": _p("ctower", "slabpave", "slab", over="ctowerclock"),
    # the halls
    "regulator": _p("control", "lino", "slabpaint"),
    "delay": _p("hall", "asphalt", "slab", rug="lane", lite="strip"),
    "stairhall": _p("stair", "screed", "slab", step="stairriser"),
    "foot": _p("stair", "screed", "slab", step="stairriser"),
    "flight": _p("stair", "screed", "slab", step="stairriser"),
    "head": _p("stair", "screed", "slab", step="stairriser"),
    "rotunda": _p("hall", "bayfloor", "slab"),
    # the ways
    "porch": _p("panel", "slabpave", "slab"),
    "entrance": _p("hall", "lino", "slab"),
    "cloak": _p("panel", "lino", "slab"),
    "eastway": _p("panel", "lino", "slab"),
    "ncorr": _p("panel", "lino", "slab"),
    "spine": _p("panel", "lino", "slab"),
    "courtway": _p("panel", "lino", "slab"),
    "rotside": _p("panel", "lino", "slab"),
    **{f"stretch{i}": _p("panel", "lino", "slab") for i in range(5)},
    "liftway": _p("panel", "lino", "slab"),
    "rotway5792": _p("panel", "lino", "slab"),
    "rotway6144": _p("panel", "lino", "slab"),
    "gallery": _p("panel", "lino", "slab"),
    "hexwest": _p("panel", "lino", "slab"),
    "hexeast": _p("panel", "lino", "slab"),
    "car": _p("car", "chequer", "slabpaint"),
    # the upper rooms: the norm-setting bureau
    "nosize": _p("bureau", "vinyl", "slabpaint"),
    "drawing": _p("bureau", "vinyl", "slabpaint", sides=dict(B4="planchest"), tops=dict(BT="steeltop")),
    "workshop": _p("panel", "bayfloor", "slab", sides=dict(TK="lathe")),
    **{f"office{k}": _p("bureau", "vinyl", "slabpaint") for k in range(4)},
    "archive": _p("bureau", "vinyl", "slabpaint", sides=dict(SK="filing")),
    "timekeepers": _p("bureau", "vinyl", "slabpaint"),
    "hex": _p("bureau", "vinyl", "slabpaint"),
    "square": _p("bureau", "vinyl", "slabpaint"),
    "orange": _p("panel", "screed", "slab"),
    # the canteen
    "canteen": _p("canteen", "terrazzo", "slabpaint", sides=dict(DS="steelcounter"), tops=dict(DT="steeltop")),
    "kitchen": _p("kitchen", "terrazzo", "slabpaint", sides=dict(TK="cooker")),
    "steps": _p("duct", "screed", "slabbare", step="riser"),
    # the basement: service ducts
    "cellar": _p("duct", "concrete", "slabbare", sides=dict(TK=("drums", 192))),
    "stores": _p("duct", "concrete", "slabbare", sides=dict(SK=("steelshelf", 192))),
    "mid": _p("duct", "concrete", "slabbare"),
    "boiler": _p("boilerhouse", "concrete", "slabbare", flats=dict(KQ="bulkhead"), sides=dict(TK=("boilercase", 224))),
    "cache": _p("duct", "concrete", "slabbare"),
    "sstore": _p("duct", "concrete", "slabbare"),
}
HANG = {
    "MAP17": [                                                  # look 1's plain walls (tools/look17.py: places)
        ((192, 0), (320, 0), "goodsin", "hall"),                # the hall's south wall, behind the start
        ((448, 0), (512, 0), "forktrucks", "hall"),
        ((1088, 0), (1216, 0), "pressdanger", "press"),         # the press hall's south wall
        ((1152, -448), (1280, -448), "furnacechart", "kiln"),   # the kiln's south wall
        ((1152, 960), (1280, 960), "stencils", "label"),        # labelling's north wall: the stencil bench
        ((1920, -448), (2048, -448), "weighbridge", "wing"),    # the wing's south wall
        ((1728, -64), (1728, 0), "bay105", "wing"),             # beside the bay (105 on the dispatcher's board)
    ],
    "MAP18": [
        ((1024, 0), (1152, 0), "plantnotice", "yard"),          # the yard's south wall
        ((3584, 256), (3712, 256), "timeclock", "entrance"),    # the entrance hall's south wall
        ((128, 2048), (256, 2048), "recorder", "regulator"),    # the control room's north wall
        ((1024, 1280), (1152, 1280), "testtrack", "delay"),     # the test track's south wall
        ((1152, 2288), (1280, 2288), "safetyfirst", "ncorr"),   # the north corridor
        ((1024, 2688), (1152, 2688), "prodchart", "drawing"),   # the drawing office's south wall
        ((2432, 2688), (2496, 2688), "goggles", "workshop"),    # the workshop's south wall
        ((5824, 320), (5952, 320), "shiftrota", "canteen"),     # the canteen's south wall
        ((7232, 2592), (7360, 2592), "boilerhouse", "boiler"),  # the boiler room's north wall
    ],
}
