"""MAP22's look 2, "Holiday" (tools/gfx_look22.py says what a look is; tools/look22.py where it goes). Town Day, the
14th: the town freshly whitewashed, painted and hung with flags the day before, and nobody about. Whitewash white,
flag red, sunny yellow, sky blue: festive, clean, a little too bright. The same objects as NOW (gfx_square's own
drawing with its ageing off), dressed for the day:
  square  the fence's panels and blocks limewashed (brush marks, the lozenges read by their shadows) under a cord of
          bunting, red, yellow and blue, unbroken from panel to panel; hosed asphalt, a few specks of confetti; slabs
          scrubbed pale; benches' slats red and white by turns; the museum clean, small pennants under its cornice,
          its window clean with a box of red geraniums; MUSEUM gold on red.
  stop    the shelter's ribbed steel cream-yellow with a red band along its top, its soffit white, BUS STOP white on
          red between two flags; the kiosk in sky blue and white stripes, its shutter down and painted white, PRESS
          red on white.
  depot   the sand-lime brick's dado limewashed white to 48 with a red line over it; the floor swept, no oil; the
          buses' roofs clean cream.
  buses   (BUS) a cord of small pennants under the cream roof's edge, crossed red-and-white flags front and back.
  sky     a deeper blue, small fair-weather clouds, four tiny balloons, the far town with flags on its roofs.
  pictures colour lithographs, flat bold colour, an emblem each (a curtain, an ammonite, a ringed planet, a key),
          cream letters on colour panels; the notice the one sober sheet; the paper's holiday number with a red
          masthead; a red NO SMOKING plate; the bay board green, chalked, a paper garland over it.
  things  a white-painted tyre of red tulips, a silver urn of a litter bin, a loudspeaker on a pole with two flags,
          a step-ladder with a paint pot and a rolled banner.
"""
import math
import random

import gfx_square
from gfx import Img
from gfx_bus import blend
from gfx_look22 import (from_img, narrow, narrow_width, sprite_img, wide_centre)
from gfx_power import h32, mix, shade, text_width

WASH = (238, 238, 232)               # limewash: a cold white
RED = (204, 34, 36)                  # flag red
YELLOW = (246, 200, 40)              # sunny yellow
BLUE = (70, 146, 220)                # sky blue
NAVY = (28, 40, 96)
CREAMY = (240, 220, 140)             # the shelter's fresh cream-yellow
WHITE = (246, 246, 240)
CREAM = (244, 234, 206)
GOLD = (236, 190, 56)
INK = (24, 22, 24)
GREEN = (40, 120, 76)
LIME = (208, 204, 192)               # sand-lime brick, clean (look 1's)
FLAGS = (RED, YELLOW, BLUE)

_cache = {}


def cached(key, fn):
    if key not in _cache:
        _cache[key] = fn()
    return _cache[key]


def brush(x, y, seed, amt=0.05):
    """Limewash's brush marks: horizontal strokes 16 long, offset row by row (a function of x % 64: it tiles)."""
    off = int(16 * h32(y // 2, 0, seed))
    s = ((x + off) % 64) // 16
    return 1 - amt + amt * 1.4 * h32(s, y // 2, seed + 1)


def pennant(im, cx, top, wd, ln, col, shadow=True):
    """A pennant hanging from the cord at (cx, top): a triangle wd wide at the top, ln long, lit on its left; its
    shadow on the wall behind it (1 right, 1 down)."""
    pts = []
    for k in range(ln):
        half = (wd / 2) * (1 - k / ln)
        for x in range(int(math.floor(cx - half + 0.5)), int(math.floor(cx + half + 0.5))):
            pts.append((x, top + k))
    if shadow:
        for x, y in pts:
            blend(im, (x + 1) % im.w, y + 2, (40, 40, 52), 0.28)
    for x, y in pts:
        f = 1.08 if x < cx - 1 else 0.9 if x > cx + 1 else 1.0
        im.set(x % im.w, y, shade(col, f))


def bunting(im, y0, sag, n, wd, ln, colours, cord=(64, 58, 56)):
    """A cord along the top of a 64-wide tile from row y0, sagging `sag` between its fixings at the tile's edges, n
    pennants hanging from it (centres at 64 (k + 1/2) / n), colours by turns (n a multiple of their number: the
    bunting runs on unbroken from tile to tile)."""
    def yc(x):
        return y0 + int(round(sag * math.sin(math.pi * (x % 64) / 64)))
    for k in range(n):
        cx = 64 * (k + 0.5) / n
        pennant(im, cx, yc(int(cx)) + 1, wd, ln, colours[k % len(colours)])
    for x in range(im.w):
        im.set(x, yc(x), cord)


# === walls ======================================================================================================
def fence_img():
    """The fence's panel limewashed, blocks and all; the bunting along its top."""
    im = gfx_square.fence(301, aged=False, conc=WASH)
    for y in range(im.h):
        for x in range(im.w):
            p = im.px[y * 64 + x]
            p[:3] = shade(p[:3], brush(x, y, 611))
    for x in range(64):                                             # the wash thinner on the rim's edge: a bluish tint
        for y in range(118, 124):
            blend(im, x, y, (196, 204, 214), 0.18)
    bunting(im, 3, 4, 6, 8, 10, FLAGS)                              # six pennants a panel, red, yellow, blue twice
    return im


def w_fence(w):
    from_img(w, cached("fence", fence_img), 144)


def museum_dressed(seed):
    im = gfx_square.museum(seed, aged=False)
    for y in range(16, 112):                                        # the brick a shade fresher (washed down)
        for x in range(64):
            p = im.px[y * 64 + x]
            p[:3] = shade(p[:3], 1.04)
    colours = (YELLOW, BLUE, WHITE, RED)
    for x in range(64):                                             # the cord under the cornice, small pennants
        im.set(x, 17 + (1 if 2 <= x % 16 <= 13 else 0), (60, 52, 48))
    for k in range(8):
        cx = k * 8 + 4
        pennant(im, cx, 18 + (1 if 2 <= cx % 16 <= 13 else 0) + 1, 6, 7, colours[k % 4])
    return im


def w_museum(w):
    from_img(w, cached("museum", lambda: museum_dressed(311)), 144)


def museum_window():
    """The museum's side with its window: clean glass that holds the sky, a box of red geraniums on the sill."""
    im = museum_dressed(312)
    stone = gfx_square.BUFF
    im.rect(14, 30, 50, 100, shade(stone, 1.0))
    im.rect(15, 31, 49, 33, shade(stone, 1.1))
    for y in range(34, 96):                                         # the glass, clean: the sky, darker down
        f = (y - 34) / 62
        for x in range(18, 46):
            c = mix((150, 194, 236), (64, 90, 120), min(1, f * 1.2))
            if (x - 18) + (y - 34) // 2 in (8, 9, 22, 23, 24, 36):  # glints
                c = mix(c, (246, 250, 255), 0.6)
            im.set(x, y, c)
    frame = (250, 248, 242)
    im.rect(31, 34, 33, 96, frame)                                  # the frame, fresh white
    im.rect(18, 62, 46, 64, frame)
    im.frame(18, 34, 46, 96, frame, 1)
    im.rect(12, 100, 52, 104, shade(stone, 1.08))                   # the sill
    im.rect(12, 103, 52, 104, shade(stone, 0.75))
    box = (250, 250, 244)                                           # the window box, white, on the sill
    im.rect(14, 92, 50, 100, box)
    im.rect(14, 92, 50, 93, shade(box, 0.8))
    im.rect(14, 99, 50, 100, shade(box, 0.78))
    im.rect(15, 95, 49, 96, RED)
    r = random.Random(313)
    for _ in range(70):                                             # leaves
        x, y = r.uniform(15, 49), r.uniform(84, 93)
        im.disc(x, y, 1.4, shade((56, 116, 48), r.uniform(0.75, 1.1)))
    for _ in range(9):                                              # geranium heads: clusters of red
        cx, cy = r.uniform(17, 47), r.uniform(81, 88)
        for _ in range(7):
            x, y = cx + r.uniform(-2.2, 2.2), cy + r.uniform(-1.8, 1.8)
            im.set(int(x), int(y), shade(RED, r.uniform(0.85, 1.15)))
        im.set(int(cx), int(cy) - 1, (255, 120, 110))
    return im


def w_museum_window(w):
    from_img(w, cached("museumw", museum_window), 144)


def w_bench(w):
    def fn(x, z):
        if z >= 13:
            return shade(WHITE, 1.0 if z < 16 else 0.92)
        if z >= 10:
            return shade(RED, 0.96 + 0.06 * h32(x, z, 7))
        if x % 64 in (4, 5, 6, 7, 56, 57, 58, 59):
            return (40, 40, 44)
        return (46, 44, 44)
    w.fill(w.z0, w.bot, fn)


def shelter_img():
    im = gfx_square.sheet(341, paint=CREAMY, aged=False)
    for y in range(4, 13):                                          # the red band along the top, on the ribs
        for x in range(64):
            f = (1.1, 1.0, 0.88, 0.76)[x % 8 // 2]
            im.set(x, y, shade(RED, f * (0.98 if y < 12 else 0.7)))
    return im


def w_shelter(w):
    from_img(w, cached("shelter", shelter_img), 128)


def kiosk_img():
    """The kiosk's ribbed steel in sky blue and white stripes, two ribs each; the shutter down, painted white."""
    im = Img(64, 128)
    for x in range(64):
        f = (1.1, 1.0, 0.88, 0.76)[x % 8 // 2]
        paint = BLUE if (x // 16) % 2 == 0 else WHITE
        for y in range(128):
            im.set(x, y, shade(paint, f * (0.97 if paint == WHITE else 1.0)))
    im.rect(0, 0, 64, 4, shade(BLUE, 0.5))
    im.noise(3, 331)
    im.rect(0, 30, 64, 34, shade(BLUE, 0.62))                       # the counter's shelf and head
    im.rect(0, 30, 64, 31, shade(BLUE, 0.9))
    im.rect(0, 92, 64, 96, shade(BLUE, 0.62))
    for y in range(34, 92):                                         # the shutter, down: slats painted white
        f = (1.04, 1.0, 0.95, 0.8)[(y - 34) % 4]
        for x in range(64):
            im.set(x, y, shade(WHITE, f * (0.98 + 0.03 * h32(x // 6, y, 3))))
    im.rect(0, 88, 64, 92, shade(WHITE, 0.84))                      # its bottom bar, a red lock in the middle
    im.rect(30, 88, 34, 91, RED)
    return im


def w_kiosk(w):
    from_img(w, cached("kiosk", kiosk_img), 128)


def lime_img():
    """gfx_square's bricks, the brick across the tile's edge in one colour (as look 1's: no seam every 64)."""
    im = gfx_square.bricks(64, 64, LIME, 321, mortar=0.8)
    for y in range(64):
        if (y // 8) % 2 and y % 8 != 7:
            for x in range(7):
                im.px[y * 64 + x][:3] = im.px[y * 64 + x + 56][:3]
    return im


def w_brick(w, F=0):
    lime = cached("lime", lime_img)
    ref = sum(LIME)

    def fn(x, z):
        p = lime.px[(int(-z) % 64) * 64 + x]
        if F <= z < F + 48:                                         # the dado: limewash over the brick
            lum = (p[0] + p[1] + p[2]) / ref
            return shade(WASH, (0.9 + 0.1 * min(1.05, lum)) * brush(x, int(z), 621, 0.04))
        if F + 48 <= z < F + 51:                                    # a red line over it
            return shade(RED, 0.85 if z == F + 48 else 1.0)
        return (p[0], p[1], p[2])
    w.fill(w.z0, w.bot, fn)


def w_wood(w):
    wood = (176, 122, 70)                                           # freshly varnished

    def fn(x, z):
        k = int(z) // 8
        if int(z) % 8 == 0:
            return shade(wood, 0.5)
        return shade(wood, 0.92 + 0.12 * h32(k, x // 16, 5) + 0.05 * math.sin(x * 0.7 + k) +
                     (0.12 if int(z) % 8 == 7 else 0))
    w.fill(w.z0, w.bot, fn)


WALLS = {"QF": w_fence, "MS": w_museum, "MW": w_museum_window, "BE": w_bench, "SS": w_shelter, "KS": w_kiosk,
         "DB": w_brick, "BW": w_wood}


def edge_flag(im, x, sgn):
    """A small flag at an edge's end: a gilt staff at column x, a sky-blue swallow-tailed flag flying from it
    (sgn: to the right, 1, or the left, -1), so that it is not taken for a letter."""
    im.rect(x, 1, x + 1, 14, GOLD)
    im.set(x, 1, (255, 236, 150))
    for dx in range(1, 6):
        for y in range(3, 10):
            if dx >= 4 and y == 6:                                  # the swallow-tail's notch
                continue
            im.set(x + sgn * dx, y, shade(BLUE, 1.1 if y < 6 else 0.9))


def e_museum():
    return gfx_square.fascia("MUSEUM", RED, GOLD, 353, aged=False)


def e_stop():
    im = gfx_square.fascia("BUS STOP", RED, WHITE, 351, aged=False)
    edge_flag(im, 6, -1)
    edge_flag(im, 58, 1)
    return im


def e_press():
    im = gfx_square.fascia("PRESS", WHITE, RED, 352, aged=False)
    im.rect(0, 12, 64, 14, RED)
    return im


def e_depot():
    im = gfx_square.fascia("DEPOT", RED, YELLOW, 354, aged=False, w=gfx_square.DEPOT_FASCIA_W)
    im.rect(0, 1, im.w, 2, WHITE)
    return im


EDGES = {"MF": e_museum, "SF": e_stop, "KF": e_press, "DF": e_depot}


# === flats ======================================================================================================
def flat(base, seed, amount):
    im = Img(64, 64, base)
    im.noise(amount, seed)
    return im


def f_asphalt():
    """Hosed down: darker than look 1's, even, a few specks of confetti."""
    im = flat((54, 56, 62), 451, 4)
    r = random.Random(452)
    for _ in range(140):
        blend(im, r.randrange(64), r.randrange(64), (84, 86, 92) if r.random() < 0.6 else (40, 42, 48), 0.45)
    for c in (RED, YELLOW, BLUE, WHITE, RED, YELLOW):
        x, y = r.randrange(64), r.randrange(64)
        im.set(x, y, c)
        if r.random() < 0.5:
            im.set((x + 1) % 64, y, shade(c, 0.85))
    return im


def f_slabs():
    """Scrubbed pale and warm."""
    im = flat((206, 196, 176), 461, 3)
    for sx in (0, 32):
        for sy in (0, 32):
            t = 0.97 + 0.05 * h32(sx, sy, 4)
            for y in range(sy, sy + 32):
                for x in range(sx, sx + 32):
                    p = im.px[y * 64 + x]
                    p[:3] = shade(p[:3], t)
    for i in (0, 32):
        im.rect(i, 0, i + 1, 64, (172, 162, 146))
        im.rect(0, i, 64, i + 1, (172, 162, 146))
    return im


def f_bench():
    """Slats red and white by turns."""
    im = Img(64, 64, (40, 38, 38))
    for y0 in range(0, 64, 8):
        col = RED if (y0 // 8) % 2 == 0 else WHITE
        for y in range(y0, y0 + 6):
            for x in range(64):
                im.set(x, y, shade(col, (1.06 if y == y0 else 0.9 if y == y0 + 5 else 1.0) *
                                   (0.98 + 0.04 * h32(x // 4, y0, 8))))
    for x in (6, 57):
        for y0 in range(0, 64, 8):
            im.set(x, y0 + 3, (70, 70, 72))
    return im


def f_soffit():
    im = Img(64, 64)
    for x in range(64):
        f = (1.03, 1.0, 0.95, 0.9)[x % 8 // 2]
        for y in range(64):
            im.set(x, y, shade((240, 240, 236), f))
    im.noise(2, 471)
    return im


def f_depot():
    """Swept pale concrete: its joints, the broom's strokes faint, no oil."""
    im = flat((200, 196, 184), 481, 3)
    for y in range(64):
        f = 0.985 + 0.03 * h32(y // 2, 0, 482)
        for x in range(64):
            p = im.px[y * 64 + x]
            p[:3] = shade(p[:3], f)
    im.rect(0, 0, 64, 1, (164, 160, 150))
    im.rect(0, 0, 1, 64, (164, 160, 150))
    return im


def f_roof():
    im = flat((238, 228, 198), 491, 2)
    for x in (0, 32):
        im.rect(x, 0, x + 1, 64, (206, 196, 168))
    im.frame(18, 20, 46, 44, (196, 186, 160), 2)
    return im


def f_wood():
    wood = (180, 128, 74)
    im = Img(64, 64)
    for y in range(64):
        for x in range(64):
            k = y // 8
            im.set(x, y, shade(wood, 0.5) if y % 8 == 0 else
                   shade(wood, 0.92 + 0.12 * h32(k, x // 16, 6) + 0.05 * math.sin(x * 0.6 + k)))
    return im


FLATS = {"AS": f_asphalt, "PV": f_slabs, "BE": f_bench, "SC": f_soffit, "OC": f_depot, "RF": f_roof, "BW": f_wood}


# === pictures (drawn at twice the size: every height in half units) ==============================================
def say(p, s, cx, ztop, col, k, room):
    """s centred at cx, as large as it goes in `room` up to k: the wide face, else the narrow; its height."""
    for kk in range(k, 0, -1):
        if text_width(s, kk) <= room:
            wide_centre(p, s, cx, ztop, col, kk)
            return kk * 5
        if narrow_width(s, kk) <= room:
            narrow(p, s, cx - narrow_width(s, kk) // 2, ztop, col, kk)
            return kk * 5
    narrow(p, s, cx - narrow_width(s) // 2, ztop, col, 1)
    return 5


def sheet_on(p, c1, ztop, c2, zbot, ground, seed):
    """Paper pasted on the wall: its shadow, the paper with a faint grain."""
    p.rect(c1 + 2, ztop - 2, c2 + 2, zbot - 2, (0, 0, 0), 0.22)
    for z in range(ztop, zbot, -1):
        for c in range(c1, c2):
            p.at(c, z, shade(ground, 0.98 + 0.03 * h32(c, z, seed)))


def litho(p, ground, seed):
    """A lithograph poster's sheet, 104 by 160 half units, its foot 80 up: a cream margin round a field of
    `ground`. Returns the field's c1, ztop, c2, zbot."""
    cx = p.w // 2
    c1, c2, zb, zt = cx - 52, cx + 52, 80, 240
    sheet_on(p, c1, zt, c2, zb, CREAM, seed)
    p.rect(c1 + 4, zt - 4, c2 - 4, zb + 4, ground)
    return c1 + 4, zt - 4, c2 - 4, zb + 4


def p_notice(p, spec):
    """The one sober sheet on the fence: white paper, black print, a red heading, a rubber stamp."""
    w = spec["words"]                    # THE INSTITUTE / NOTICE / LINE 6 CLOSED / TOMORROW / FROM A QUARTER TO
    cx = p.w // 2
    c1, c2, zb, zt = cx - 48, cx + 48, 80, 216
    sheet_on(p, c1, zt, c2, zb, (250, 250, 248), 601)
    room = c2 - c1 - 12
    z = zt - 10
    z -= say(p, w[0], cx, z, INK, 1, room) + 6
    p.rect(c1 + 6, z, c2 - 6, z - 1, INK)
    z -= 6
    z -= say(p, w[1], cx, z, RED, 3, room) + 6
    p.rect(c1 + 6, z, c2 - 6, z - 1, INK)
    z -= 8
    z -= say(p, w[2], cx, z, INK, 1, room) + 7
    z -= say(p, w[3], cx, z, INK, 2, room) + 7
    say(p, w[4], cx, z, INK, 1, room)


def mask(p, cx, cz, col):
    """A theatre's mask, smiling: an oval face, almond eyes, a mouth turned up."""
    for z in range(cz - 15, cz + 15):
        for c in range(cx - 12, cx + 13):
            u, v = (c + 0.5 - cx) / 11.5, (z - 0.5 - cz) / (13.5 if z > cz else 14.5 - 3 * abs((c - cx) / 12))
            if u * u + v * v <= 1:
                p.at(c, z, shade(col, 1.05 if c < cx else 0.92))
    hole = (36, 22, 58)
    for sgn in (-1, 1):
        ex = cx + sgn * 5
        for c in range(ex - 3, ex + 4):
            hh = 2 if abs(c - ex) < 2 else 1
            p.rect(c, cz + 4 + hh, c + 1, cz + 3 - hh, hole)
    for c in range(cx - 6, cx + 7):
        z = cz - 7 + int(round(0.09 * (c - cx) ** 2))
        p.rect(c, z, c + 1, z - 3, hole)


def curtain(p, c1, zt, c2, zb):
    """A theatre's curtain, drawn open on a dark stage: gold drapes swagged back to their ties, a scalloped pelmet,
    a mask on the stage."""
    p.rect(c1, zt, c2, zb, (36, 22, 58))
    wdt = (c2 - c1) // 2
    tie = 0.58
    mask(p, (c1 + c2) // 2, (zt + zb) // 2 - 2, CREAM)
    for z in range(zt, zb, -1):
        f = (zt - z) / (zt - zb)
        d = wdt * (0.3 + 0.62 * (1 - f / tie) ** 2.2) if f < tie else wdt * (0.3 + 0.12 * (f - tie) / (1 - tie))
        d = int(d)
        for c in range(c1, c1 + d):
            fold = 0.8 if (c - c1) % 7 in (0, 1) else 1.0
            p.at(c, z, shade(GOLD, fold))
        for c in range(c2 - d, c2):
            fold = 0.8 if (c2 - c) % 7 in (0, 1) else 1.0
            p.at(c, z, shade(GOLD, fold))
    zt2 = zt
    for c in range(c1, c2):                                         # the pelmet
        dip = int(4 * abs(math.sin(math.pi * (c - c1) / 13)))
        p.rect(c, zt2, c + 1, zt2 - 8 - dip, shade(RED, 0.75))
        p.at(c, zt2 - 8 - dip, GOLD)
    tz = zt - int((zt - zb) * tie)                                  # the tie-backs: red cords round the drapes
    d = int(wdt * 0.3)
    p.rect(c1, tz + 2, c1 + d + 1, tz - 2, RED)
    p.rect(c2 - d - 1, tz + 2, c2, tz - 2, RED)


def p_bill(p, spec):
    the, opera = spec["words"][0].split(" ", 1)                     # THE OPERA / TONIGHT AT 7
    tonight, at = spec["words"][1].split(" ", 1)
    c1, zt, c2, zb = litho(p, (186, 30, 36), 602)
    cx = p.w // 2
    room = c2 - c1 - 8
    say(p, the, cx, zt - 6, CREAM, 2, room)
    say(p, opera, cx, zt - 20, CREAM, 3, room)
    curtain(p, c1 + 8, zt - 42, c2 - 8, zb + 50)
    p.rect(c1, zb + 44, c2, zb, NAVY)                               # the panel
    say(p, tonight, cx, zb + 38, CREAM, 2, room)
    say(p, at, cx, zb + 20, YELLOW, 3, room)


def ammonite(p, cx, cz, rad):
    """An ammonite: a coiled shell, its ribs, its spiral."""
    shell, line = (238, 222, 184), (110, 66, 34)
    p.disc(cx, cz, rad + 1, line)
    p.disc(cx, cz, rad, shell)
    for i in range(24):                                             # ribs
        a = i / 24 * 2 * math.pi
        for t in range(int(rad * 0.4), int(rad)):
            p.at(int(cx + t * math.cos(a)), int(cz + t * math.sin(a)), shade(shell, 0.78))
    n = 400
    for i in range(n):                                              # the spiral, the whorls' line
        a = i / n * 3.2 * 2 * math.pi
        r = rad * (i / n) ** 0.9
        x, z = cx + r * math.cos(a), cz + r * math.sin(a)
        p.rect(int(x), int(z) + 1, int(x) + 2, int(z) - 1, line)


def p_museum(p, spec):
    w = spec["words"]                    # MUSEUM / NATURAL HISTORY / OPEN DAILY / 10 TO 5
    c1, zt, c2, zb = litho(p, (234, 176, 46), 603)
    cx = p.w // 2
    room = c2 - c1 - 6
    brown = (104, 52, 30)
    p.rect(c1, zt, c2, zt - 36, (36, 104, 72))
    say(p, w[0], cx, zt - 6, CREAM, 3, room)
    say(p, w[1], cx, zt - 25, CREAM, 1, room)
    ammonite(p, cx, (zt - 36 + zb + 40) // 2, 24)
    p.rect(c1, zb + 40, c2, zb, brown)
    say(p, w[2], cx, zb + 32, CREAM, 2, room)
    say(p, w[3], cx, zb + 16, YELLOW, 2, room)


def p_planet(p, spec):
    w = spec["words"]                    # PLANETARIUM / THE NIGHT SKY / DAILY AT 6
    daily, at = w[2].split(" ", 1)
    c1, zt, c2, zb = litho(p, (22, 26, 70), 604)
    cx = p.w // 2
    room = c2 - c1 - 6
    say(p, w[0], cx, zt - 8, CREAM, 2, room)
    r = random.Random(605)
    for _ in range(26):                                             # stars
        x, z = r.randrange(c1 + 3, c2 - 3), r.randrange(zb + 48, zt - 26)
        p.rect(x, z, x + 2, z - 2, (250, 236, 150))
    for sx, sz in ((c1 + 14, zt - 34), (c2 - 16, zb + 60)):
        p.rect(sx - 4, sz + 1, sx + 5, sz - 1, YELLOW)
        p.rect(sx, sz + 5, sx + 1, sz - 4, YELLOW)
    pz = (zt - 22 + zb + 44) // 2
    ring = (240, 226, 186)

    def ring_at(front):
        for i in range(400):
            t = i / 400 * 2 * math.pi
            x, z = cx + 36 * math.cos(t), pz + 8 * math.sin(t) - 4 * math.cos(t)
            if (math.sin(t) < 0) == front:
                p.rect(int(x), int(z) + 2, int(x) + 2, int(z) - 1, ring)
    ring_at(False)
    for z in range(pz - 19, pz + 20):                               # the planet, banded, lit from the left
        for c in range(cx - 19, cx + 20):
            d = math.hypot(c + 0.5 - cx, z - 0.5 - pz)
            if d <= 18.5:
                band = 1.0 if ((z - pz + 40) // 6) % 2 else 0.84
                lit = 1.12 - 0.4 * max(0, (c - cx + (pz - z) * 0.3) / 19)
                p.at(c, z, shade((236, 134, 44), band * lit))
    ring_at(True)
    p.rect(c1, zb + 40, c2, zb, (210, 72, 40))
    say(p, w[1], cx, zb + 34, CREAM, 1, room)
    say(p, daily, cx, zb + 24, CREAM, 1, room)
    say(p, at, cx, zb + 14, YELLOW, 2, room)


def key(p, cx, cz, col):
    """A hotel's room key, lying across, its bow to the left; a red tassel from the bow."""
    dark = shade(col, 0.6)
    bx = cx - 26
    p.ring(bx, cz, 6, 11, dark)
    p.ring(bx, cz, 7, 10, col)
    p.rect(bx + 9, cz + 3, cx + 30, cz - 3, dark)                   # the shaft
    p.rect(bx + 10, cz + 2, cx + 29, cz - 2, col)
    for c, ln in ((cx + 14, 9), (cx + 22, 6), (cx + 26, 11)):       # its bit
        p.rect(c, cz - 2, c + 4, cz - 2 - ln, dark)
        p.rect(c + 1, cz - 2, c + 3, cz - 1 - ln, col)
    p.rect(bx - 1, cz - 10, bx + 1, cz - 18, RED)                   # the tassel
    p.rect(bx - 3, cz - 18, bx + 3, cz - 28, RED)
    p.rect(bx - 3, cz - 26, bx + 3, cz - 28, shade(RED, 0.7))


def p_hotel(p, spec):
    stay, name, line, door = spec["words"]                          # STAY AT THE / GRAND HOTEL / LINE 1 / TO THE DOOR
    grand, hotel = name.split(" ", 1)
    c1, zt, c2, zb = litho(p, (24, 104, 84), 606)
    cx = p.w // 2
    room = c2 - c1 - 6
    say(p, stay, cx, zt - 6, CREAM, 1, room)
    say(p, grand, cx, zt - 16, CREAM, 2, room)
    say(p, hotel, cx, zt - 31, GOLD, 3, room)
    key(p, cx, (zt - 50 + zb + 36) // 2 + 6, GOLD)
    p.rect(c1, zb + 34, c2, zb, RED)
    say(p, line, cx, zb + 29, WHITE, 2, room)
    say(p, door, cx, zb + 13, WHITE, 1, room)


def p_paper(p, spec):
    """The kiosk's glazed board, the holiday number in it: a red masthead, the date, flags, the headline."""
    date, head = spec["words"]           # THE 14TH / THE INSTITUTE: TOMORROW
    cx = p.w // 2
    ztop, zbot = 2 * 102, 2 * 42
    c1, c2 = cx - 56, cx + 56
    p.rect(c1 + 2, ztop - 2, c2 + 2, zbot - 2, (0, 0, 0), 0.25)
    p.rect(c1, ztop, c2, zbot, NAVY)                                # the board's frame
    p.rect(c1 + 3, ztop - 3, c2 - 3, zbot + 3, shade(NAVY, 1.5))
    n1, n2, nt, nb = c1 + 6, c2 - 6, ztop - 6, zbot + 6             # the paper
    paper = (246, 242, 230)
    p.rect(n1, nt, n2, nb, paper)
    p.rect(n1 + 2, nt - 2, n2 - 2, nt - 18, RED)                    # the masthead, red, its title as bars
    for a, b in ((n1 + 8, n1 + 26), (n1 + 30, n1 + 58), (n1 + 62, n1 + 78), (n1 + 82, n2 - 8)):
        p.rect(a, nt - 6, b, nt - 14, paper)
        p.rect(a + 2, nt - 8, b - 2, nt - 10, RED)
    z = nt - 22
    z -= say(p, date, cx, z, RED, 2, n2 - n1 - 8) + 3
    for k, col in enumerate((RED, BLUE, YELLOW, RED, BLUE)):        # a row of little flags across the page
        x = n1 + 10 + k * 20
        p.rect(x, z, x + 1, z - 10, INK)
        p.rect(x + 1, z, x + 9, z - 5, col)
    z -= 13
    p.rect(n1 + 4, z, n2 - 4, z - 1, INK)
    z -= 4
    first, second = " ".join(head.split(" ", 2)[:2]), head.split(" ", 2)[2]
    z -= say(p, first, cx, z, INK, 1, n2 - n1 - 8) + 3
    z -= say(p, second, cx, z, INK, 2, n2 - n1 - 8) + 4
    for col in range(3):                                            # the columns of small print
        a = n1 + 4 + col * ((n2 - n1 - 8) // 3)
        for zz in range(z, nb + 3, -3):
            ln = (n2 - n1 - 8) // 3 - 4 - int(6 * h32(col, zz, 11) if zz % 15 == 0 else 0)
            p.rect(a, zz, a + ln, zz - 1, (130, 128, 122))
    for k in range(-40, 120):                                       # the glass: a sheen across it
        p.rect(n1 + k, nt - k, n1 + k + 10, nt - k - 1, (255, 255, 255), 0.12)


def p_nosmoke(p, spec):
    words = spec["words"][0].split(" ")  # NO SMOKING
    cx = p.w // 2
    ztop, zbot = 2 * (48 + 96), 2 * (48 + 72)
    c1, c2 = cx - 50, cx + 50
    p.rect(c1 + 2, ztop - 2, c2 + 2, zbot - 2, (0, 0, 0), 0.25)
    p.rect(c1, ztop, c2, zbot, shade(RED, 0.55))                    # the enamel's rim
    p.rect(c1 + 1, ztop - 1, c2 - 1, zbot + 1, RED)
    p.frame(c1 + 4, ztop - 4, c2 - 4, zbot + 4, WHITE, 2)
    for cc, cz in ((c1 + 3, ztop - 3), (c2 - 4, ztop - 3), (c1 + 3, zbot + 3), (c2 - 4, zbot + 3)):
        p.rect(cc, cz + 1, cc + 2, cz - 1, (240, 240, 240))
    say(p, words[0], cx, ztop - 10, WHITE, 2, 84)
    say(p, words[1], cx, ztop - 26, WHITE, 2, 84)


def p_bays(p, spec):
    """The bay board: a green board, its rows chalked, a paper garland swagged over it."""
    w = spec["words"]                    # BAY 1, 10, BAY 2, 20
    cx = p.w // 2
    ztop, zbot = 2 * (48 + 112), 2 * (48 + 56)
    c1, c2 = cx - 112, cx + 112
    p.rect(c1 + 3, ztop - 3, c2 + 3, zbot - 3, (0, 0, 0), 0.25)
    p.rect(c1, ztop, c2, zbot, (120, 84, 50))                       # its wooden frame
    green = (34, 84, 58)
    for z in range(ztop - 4, zbot + 4, -1):                         # the board, green, wiped
        for c in range(c1 + 4, c2 - 4):
            p.at(c, z, shade(green, 0.97 + 0.06 * h32(c // 9, z // 5, 41)))
    chalk = (236, 238, 228)
    rows = [(w[0], w[1]), (w[2], w[3]), ("", ""), ("", "")]
    rh = (ztop - zbot - 8) // 4
    r = random.Random(642)
    for k, (bay, line) in enumerate(rows):
        top = ztop - 4 - k * rh - 4
        if k:
            for c in range(c1 + 10, c2 - 10):                       # a chalked line, not ruled
                if r.random() < 0.92:
                    p.at(c, top + int(1.2 * math.sin(c * 0.05 + k)), chalk, 0.85)
        for z in range(top, top - rh + 6, -1):
            if r.random() < 0.95:
                p.at(cx + 28, z, chalk, 0.85)
        if bay:
            tz = top - (rh - 10) // 2 + 1
            p.text(bay, c1 + 16, tz, chalk, 2)
            narrow(p, line, cx + 28 + (c2 - cx - 28) // 2 - narrow_width(line, 2) // 2, tz, chalk, 2)
    for c in range(c1 + 4, c2 - 4):                                 # chalk dust on its ledge
        p.at(c, zbot + 5, (150, 160, 150), 0.6)
    colours = (RED, YELLOW, BLUE, WHITE)                            # the garland: paper flags on a string, in swags
    pins = [c1 + 2 + i * (c2 - c1 - 4) // 4 for i in range(5)]
    n = 0
    zp = ztop + 18                                                  # pinned over the board, swagged down to its frame
    for a, b in zip(pins, pins[1:]):
        for c in range(a, b + 1):
            t = (c - a) / (b - a)
            p.at(c, zp - int(12 * math.sin(math.pi * t)), (60, 50, 40))
        for i in range(1, 7):
            c = a + (b - a) * i / 7
            t = i / 7
            z = zp - 1 - int(12 * math.sin(math.pi * t))
            col = colours[n % 4]
            n += 1
            for k in range(9):
                half = 4.5 * (1 - k / 9)
                p.rect(c - half + 2, z - k - 2, c + half + 3, z - k - 3, (0, 0, 0), 0.18)   # its shadow
                p.rect(int(c - half), z - k, int(c + half) + 1, z - k - 1, shade(col, 1.0 if k < 6 else 0.9))
        p.disc(a, zp, 2.2, (220, 40, 40))
    p.disc(pins[-1], zp, 2.2, (220, 40, 40))


PICTURES = {"notice": p_notice, "bill": p_bill, "museum": p_museum, "planet": p_planet, "hotel": p_hotel,
            "paper": p_paper, "nosmoke": p_nosmoke, "bays": p_bays}


# === sprites (look 1's sizes and grabs) ===========================================================================
def s_tub():
    """An old tyre painted white, its rim cut in teeth, planted with red tulips."""
    im = sprite_img(34, 30)
    cx = 16.5
    for y in range(13, 30):                                         # the tyre: its side, round
        for x in range(34):
            u, v = (x + 0.5 - cx) / 15.5, (y + 0.5 - 22) / 7.5
            if u * u + v * v <= 1:
                lit = 1.0 - 0.22 * max(0, v) - 0.1 * max(0, u) + 0.04 * (u < -0.5)
                im.set(x, y, shade(WASH, lit))
    for x in range(34):                                             # the tread's groove under the paint
        u = (x + 0.5 - cx) / 13
        if abs(u) < 1:
            y = int(22.5 + 5 * math.sqrt(1 - u * u))
            im.set(x, y, shade(WASH, 0.68))
    for x in range(34):                                             # the cut rim's teeth along the top edge
        u = (x + 0.5 - cx) / 15.5
        if abs(u) < 1:
            ytop = 22 - 7.5 * math.sqrt(1 - u * u)
            if (x // 3) % 2 == 0:
                for y in range(int(ytop) - 2, int(ytop)):
                    im.set(x, y, shade(WASH, 0.96))
    for y in range(15, 23):                                         # the soil in it
        for x in range(34):
            u, v = (x + 0.5 - cx) / 11.5, (y + 0.5 - 19) / 3.6
            if u * u + v * v <= 1:
                im.set(x, y, shade((70, 48, 34), 0.9 + 0.2 * h32(x, y, 23)))
    r = random.Random(24)
    stems = sorted((r.uniform(7, 26), r.uniform(3, 9)) for _ in range(9))
    for x, top in stems:                                            # leaves, stems, flowers
        xi = int(x)
        for y in range(int(top) + 3, 20):
            im.set(xi, y, (64, 128, 54))
        im.set(xi - 1, int(top) + 8, (78, 140, 60))
        im.set(xi - 1, int(top) + 9, (78, 140, 60))
        im.set(xi + 1, int(top) + 10, (60, 118, 50))
        for dy in range(4):                                         # a tulip: a cup, its notch
            for dx in (-1, 0, 1):
                if dy == 0 and dx == 0:
                    continue
                im.set(xi + dx, int(top) + dy, shade(RED, 1.1 if dx < 0 else 0.92 if dx > 0 else 1.0))
    return im, (17, 30)


def s_bin():
    """A litter bin like an urn, cast and painted silver."""
    im = sprite_img(18, 32)
    silver = (196, 200, 208)

    def radius(y):
        if y < 5:
            return 8.5
        if y < 20:
            return 8 - 3.5 * ((y - 5) / 15) ** 2
        if y < 25:
            return 3
        return 3 + 2.4 * (y - 25) / 7
    for y in range(2, 32):
        r = radius(y)
        for x in range(18):
            u = (x + 0.5 - 9) / r
            if abs(u) <= 1:
                lit = 1.12 - 0.42 * (u + 0.35) ** 2 if u > -0.35 else 1.12 - 0.3 * (u + 0.35) ** 2
                if y in (5, 20, 24, 25):
                    lit *= 0.75
                im.set(x, y, shade(silver, lit))
    for x in range(18):                                             # its mouth
        u = (x + 0.5 - 9) / 7
        if abs(u) <= 1:
            im.set(x, 3, (40, 40, 46))
    im.set(4, 10, (250, 252, 255))
    im.set(4, 11, (250, 252, 255))
    return im, (9, 32)


def s_stand():
    """The stop's post: a grey horn loudspeaker on top, two small red-and-white flags crossed under it."""
    im = sprite_img(26, 100)
    post = (126, 130, 136)
    im.rect(12, 10, 15, 100, post)
    im.rect(12, 10, 13, 100, shade(post, 1.25))
    im.rect(14, 10, 15, 100, shade(post, 0.78))
    im.rect(9, 96, 18, 100, shade(post, 0.8))
    grey = (150, 154, 160)
    im.rect(12, 6, 18, 12, shade(grey, 0.8))                        # the driver's can, on a bracket
    for x in range(2, 15):                                          # the horn, flaring to its mouth on the left
        half = 2 + (14 - x) * 0.42
        for y in range(int(9 - half), int(9 + half) + 1):
            im.set(x, y, shade(grey, 1.12 if y < 8 else 0.86))
    for y in range(int(9 - 7.5), int(9 + 7.5) + 1):                 # its mouth: a rim, dark in it
        im.set(1, y, shade(grey, 0.75))
        im.set(2, y, (52, 54, 58) if 2 <= y <= 16 else shade(grey, 0.75))
    for sgn in (-1, 1):                                             # two flags on short staffs crossed at the post
        for k in range(15):
            x, y = 13 - sgn * 5 + sgn * k * 12 / 14, 36 - k
            im.set(int(round(x)), int(round(y)), (226, 196, 100))
        tip = 13 + sgn * 7
        for dy in range(6):
            for dx in range(1, 6):
                yy = 22 + dy + (1 if dx in (3, 4) else 0)
                im.set(tip + sgn * dx, yy, RED if dy < 3 else WHITE)
    return im, (13, 100)


def s_kit():
    """A step-ladder, a paint pot on its step and a rolled banner at its foot."""
    im = sprite_img(32, 30)
    wood = (200, 160, 100)
    for y in range(1, 29):                                          # the rails, splayed
        f = (y - 1) / 27
        for x in (int(10 - 4 * f), int(21 + 4 * f)):
            im.set(x, y, wood)
            im.set(x + 1, y, shade(wood, 0.78))
    for y in (6, 12, 18, 24):                                       # the steps
        f = (y - 1) / 27
        im.rect(int(10 - 4 * f) + 1, y, int(21 + 4 * f) + 1, y + 2, shade(wood, 1.1))
        im.rect(int(10 - 4 * f) + 1, y + 2, int(21 + 4 * f) + 1, y + 3, shade(wood, 0.7))
    im.rect(9, 0, 23, 2, shade(wood, 0.9))                          # its top
    pot = (232, 232, 228)                                           # the paint pot on the middle step, red paint
    im.rect(12, 12, 19, 18, pot)
    im.rect(12, 12, 14, 18, shade(pot, 1.06))
    im.rect(17, 12, 19, 18, shade(pot, 0.8))
    im.rect(12, 11, 19, 12, RED)
    im.set(13, 13, RED)
    im.set(13, 14, RED)
    im.set(17, 13, RED)
    for k in range(6):                                              # the brush across it
        im.set(15 + k, 10 - k // 2, (150, 104, 60))
    for y in range(22, 29):                                         # the banner rolled up, lying across the foot
        v = (y - 25.5) / 3.5
        for x in range(2, 29):
            im.set(x, y, shade(RED, 1.12 - 0.5 * max(0, v) - 0.1 * (v < -0.6)))
    for y in range(22, 29):                                         # its end: the roll's spiral
        for x in range(27, 31):
            if (x - 28.5) ** 2 / 4 + (y - 25.5) ** 2 / 12.25 <= 1:
                im.set(x, y, shade(WHITE, 0.9))
    im.set(28, 25, RED)
    im.set(29, 24, RED)
    im.rect(10, 22, 11, 29, (230, 220, 190))                        # its string
    im.rect(21, 22, 22, 29, (230, 220, 190))
    return im, (16, 30)


SPRITES = {"tub": s_tub, "bin": s_bin, "stand": s_stand, "kit": s_kit}


# === the sky ======================================================================================================
def skyline(W, H):
    """Look 1's far town (the same draw: its seed and its order), with where its roofs are (for the flags)."""
    r = random.Random(2290)
    top = [0] * W
    kind = [0] * W
    roofs = []
    x = 0
    while x < W:
        wd = r.randrange(24, 90)
        ht = r.randrange(5, 14)
        pitched = r.random() < 0.3
        for i in range(wd):
            xx = (x + i) % W
            h = ht + (min(i, wd - 1 - i) // 3 if pitched else 0)
            top[xx] = max(top[xx], min(h, ht + 5))
        roofs.append((x, wd))
        x += wd + r.randrange(0, 30)
    for _ in range(16):                                             # poplars
        cx, ht, half = r.randrange(W), r.randrange(14, 22), r.uniform(2.2, 3.4)
        for i in range(-4, 5):
            xx = (cx + i) % W
            for h in range(ht):
                f = h / ht
                if abs(i) <= half * math.sin(math.pi * min(1, f * 1.1 + 0.08)):
                    if h >= top[xx]:
                        top[xx] = h + 1
                        kind[xx] = 1
    for i in range(-2, 2):                                          # one chimney
        top[760 + i] = 23
        kind[760 + i] = 2
    return top, kind, roofs


def SKY(base):
    """A deeper holiday blue, small fair-weather clouds, a sun, four tiny balloons high up; the far town along the
    lowest rows (look 1's), flags on its roofs."""
    W, H = 1024, 256
    im = Img(W, H)
    hi, low = (34, 96, 204), (168, 206, 240)
    for y in range(H):
        c = list(mix(hi, low, (y / (H - 1)) ** 1.5)) + [255]
        im.px[y * W:(y + 1) * W] = [list(c) for _ in range(W)]
    r = random.Random(2292)
    for _ in range(22):                                             # small fair-weather clouds: puffs, flat-bottomed
        cx, cy, size = r.randrange(W), r.randrange(70, 200), r.randrange(14, 40)
        a = r.uniform(0.7, 0.95)
        for _ in range(int(size * 0.9)):
            px, py = cx + r.gauss(0, size * 0.45), cy + r.gauss(0, size * 0.08) - r.uniform(0, size * 0.12)
            rad = r.uniform(size * 0.12, size * 0.26)
            for y in range(int(py - rad), int(min(cy + 2, py + rad)) + 1):
                if not 0 <= y < H:
                    continue
                for x in range(int(px - rad), int(px + rad) + 1):
                    d = math.hypot(x - px, (y - py) * 1.5) / rad
                    if d < 1:
                        p = im.px[y * W + x % W]
                        lit = (255, 255, 252) if y < py else (220, 228, 240)
                        p[:3] = mix(p[:3], lit, a * (1 - d) ** 0.6)
    sx, sy = 300, 150                                               # the sun where AJ22SKY has it
    for y in range(sy - 40, sy + 41):
        for x in range(sx - 40, sx + 41):
            d = math.hypot(x - sx, y - sy)
            if d < 40:
                p = im.px[y * W + x]
                p[:3] = mix(p[:3], (255, 252, 230), 1 if d < 9 else 0.45 * (1 - d / 40) ** 2)
    for bx, by, col in ((132, 96, RED), (148, 106, YELLOW), (566, 84, RED), (884, 112, YELLOW)):
        for y in range(by - 4, by + 4):                             # a balloon, its knot, its string
            for x in range(bx - 3, bx + 4):
                if ((x - bx) / 2.8) ** 2 + ((y - by + 0.5) / 3.6) ** 2 <= 1:
                    im.set(x % W, y, shade(col, 1.15 if x < bx and y < by else 0.88 if x > bx else 1.0))
        im.set(bx - 1, by - 2, (255, 255, 255))
        im.set(bx, by + 4, shade(col, 0.7))
        for k in range(7):
            im.set((bx + (1 if k % 4 in (1, 2) else 0)) % W, by + 5 + k, (230, 234, 240))
    top, kind, roofs = skyline(W, H)
    for xx in range(W):
        for h in range(top[xx]):
            y = H - 1 - h
            p = im.px[y * W + xx]
            far = (150, 160, 176) if kind[xx] != 1 else (140, 160, 160)
            a = 0.55 if kind[xx] != 2 else 0.62
            p[:3] = mix(p[:3], far, a * (0.9 + 0.2 * h32(xx // 3, h // 2, 31)))
    rf = random.Random(2293)
    n = 0
    for x0, wd in roofs:                                            # flags on the roofs, pale with distance
        if rf.random() < 0.15:
            continue
        spots = (x0 + wd // 2,) if wd < 50 else (x0 + wd // 4, x0 + 3 * wd // 4)
        for fx in spots:
            fx %= W
            ht = top[fx]
            if kind[fx] or ht > 19:
                continue
            col = mix(RED if n % 2 == 0 else FLAGS[(n // 2) % 3], (170, 190, 220), 0.25)
            n += 1
            for k in range(6):
                im.set(fx, H - 1 - ht - k, (120, 130, 150))
            for dy in range(3):
                for dx in range(1, 5):
                    im.set((fx + dx) % W, H - 1 - ht - 5 + dy + (1 if dx == 3 else 0), col)
    return im


# === the buses: pennants under the roof's edge, crossed flags front and back ======================================
def bus_pennants(im, letter):
    """A cord just under the cream gutter, sagging every 16, a small pennant every 8 (two colours by turns, neither
    the bus's own: every piece is 64 or 48 wide, so the cord runs on from piece to piece)."""
    cols = (YELLOW, BLUE) if letter == "E" else (RED, BLUE)

    def yc(x):
        return 12 + int(round(1.6 * math.sin(math.pi * (x % 16) / 16)))
    for k in range(im.w // 8):
        cx = k * 8 + 4
        top = yc(cx) + 1
        col = cols[k % 2]
        for j in range(7):
            half = 3 * (1 - j / 7)
            for x in range(int(round(cx - half)), int(round(cx + half))):
                im.set(x, top + j, shade(col, 1.08 if x < cx - 1 else 0.9 if x > cx else 1.0))
    for x in range(im.w):
        im.set(x, yc(x), (54, 50, 48))


def crossed_flags(im, cx, cy):
    """Two red-and-white flags on gilt staffs crossed at (cx, cy), flying outwards over the glass."""
    gilt = (226, 190, 90)
    for sgn in (-1, 1):
        n = 28
        for k in range(n + 1):                                      # the staff, from below the crossing outwards
            x, y = cx - sgn * 8 + sgn * 24 * k / n, cy + 6 - 26 * k / n
            im.set(int(round(x)), int(round(y)), gilt)
            im.set(int(round(x)) + 1, int(round(y)), shade(gilt, 0.7))
        tx, ty = cx + sgn * 16, cy - 20
        im.disc(tx, ty - 1, 1.4, gilt)
        for dx in range(17):
            x = tx + sgn * (dx + 1)
            wave = int(round(1.3 * math.sin(dx * 0.45)))
            for dy in range(10):
                im.set(x, ty + dy + wave, shade(RED if dy < 5 else WHITE, 0.92 if dx % 8 > 5 else 1.0))
            im.set(x, ty + 10 + wave, (60, 40, 40))


def BUS(im, livery, part, seed):
    if part in ("side", "end", "top"):
        bus_pennants(im, livery)
    elif part in ("front", "back"):
        crossed_flags(im, im.w // 2, 96)
