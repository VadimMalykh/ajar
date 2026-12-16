"""MAP22's look 1, "Working Day" (tools/gfx_look22.py says what a look is; tools/look22.py where it goes). Sober,
real, in use: the town on an ordinary weekday forty years before NOW. The same objects as NOW, gfx_square's own
drawing with its ageing off: clean pale concrete panels, terracotta and stone without stains, sheet steel freshly
painted blue-green (the colour NOW's rust has left of it, unfaded), sand-lime brick over a dark green dado, even
asphalt and pale slabs, benches in park green, cream bus roofs. Pictures: letterpress posters, black and one red
on white or cream paper with a thin rule; a white enamel plate with red letters; a black board painted white.
Things: a concrete planter with marigolds, a green pressed-steel litter bin, the stop's post with a round clock at
a quarter to, a fitter's red tool trolley. The buses as built (no BUS).
"""
import math
import random

import gfx_square
from gfx import Img
from gfx_bus import blend
from gfx_look22 import (from_img, narrow, narrow_width, sprite_img, wide_centre)
from gfx_power import h32, mix, shade, text_width

FENCE = (184, 182, 172)              # the fence's concrete, new
SHELTER = (78, 140, 138)             # gfx_square.STEEL (92, 124, 126) unfaded: a little lighter, more saturated
KIOSK = (62, 98, 150)                # the kiosk's blue, fresh (gfx_square's (70, 96, 130))
LIME = (208, 204, 192)               # sand-lime brick, clean
DADO = (42, 86, 60)                  # the depot's painted dado
GREEN = (62, 128, 70)                # park green (the benches, the bin)
INK = (26, 24, 24)
RED = (184, 34, 30)
CREAM = (238, 230, 206)
WHITE = (244, 242, 234)

_cache = {}


def cached(key, fn):
    if key not in _cache:
        _cache[key] = fn()
    return _cache[key]


# === walls ======================================================================================================
def fence_img():
    im = gfx_square.fence(301, aged=False, conc=FENCE)
    for y in range(108, 118):                                       # a faint dust line at the panel's foot
        for x in range(64):
            blend(im, x, y, (132, 122, 100), 0.03 + 0.012 * (y - 108))
    return im


def w_fence(w):
    from_img(w, cached("fence", fence_img), 144)


def w_museum(w):
    from_img(w, cached("museum", lambda: gfx_square.museum(311, aged=False)), 144)


def museum_window():
    """The museum's side with a real window: stone round glass that holds the sky, a blind half drawn."""
    im = gfx_square.museum(312, aged=False)
    stone = gfx_square.BUFF
    im.rect(14, 30, 50, 100, shade(stone, 0.95))
    im.rect(15, 31, 49, 33, shade(stone, 1.08))
    for y in range(34, 96):                                         # the glass: the sky in it, darker down
        f = (y - 34) / 62
        for x in range(18, 46):
            c = mix((168, 196, 222), (70, 92, 112), min(1, f * 1.3))
            if (x - 18) + (y - 34) // 2 in (20, 21, 30):              # a glint
                c = mix(c, (236, 242, 248), 0.5)
            im.set(x, y, c)
    blind = (230, 220, 188)
    for y in range(34, 60):                                         # the blind, half down
        for x in range(18, 46):
            im.set(x, y, shade(blind, 0.9 if (y - 34) % 4 == 3 else 1.0))
    im.rect(18, 59, 46, 61, shade(blind, 0.7))
    im.set(31, 61, (90, 80, 60))
    im.set(31, 62, (90, 80, 60))
    im.rect(31, 34, 33, 96, (238, 234, 222))                        # the frame: white paint
    im.rect(18, 62, 46, 64, (238, 234, 222))
    im.frame(18, 34, 46, 96, (238, 234, 222), 1)
    im.rect(12, 100, 52, 104, shade(stone, 1.05))                   # the sill
    im.rect(12, 103, 52, 104, shade(stone, 0.75))
    return im


def w_museum_window(w):
    from_img(w, cached("museumw", museum_window), 144)


def w_bench(w):
    def fn(x, z):
        if z >= 10:
            return shade(GREEN, 1.15 if z == 16 else 0.95 + 0.06 * h32(x, z, 7))
        if x % 64 in (4, 5, 6, 7, 56, 57, 58, 59):
            return (44, 44, 46)
        return (40, 46, 40)
    w.fill(w.z0, w.bot, fn)


def w_shelter(w):
    from_img(w, cached("shelter", lambda: gfx_square.sheet(341, paint=SHELTER, aged=False)), 128)


def kiosk_img():
    im = gfx_square.sheet(331, paint=KIOSK, aged=False)
    im.rect(0, 30, 64, 34, shade(KIOSK, 0.6))                       # the counter's shelf and head
    im.rect(0, 92, 64, 96, shade(KIOSK, 0.6))
    galv = (178, 184, 188)
    for y in range(34, 92):                                         # the shutter, down: galvanised slats
        f = (1.12, 1.02, 0.92, 0.72)[(y - 34) % 4]
        for x in range(64):
            im.set(x, y, shade(galv, f * (0.97 + 0.06 * h32(x, y, 3))))
    im.rect(0, 87, 64, 92, shade(galv, 0.8))                        # its bottom bar, a lock in the middle
    im.rect(30, 88, 34, 91, (60, 60, 64))
    return im


def w_kiosk(w):
    from_img(w, cached("kiosk", kiosk_img), 128)


def lime_img():
    """gfx_square's bricks, the brick across the tile's edge in one colour (in its own drawing the two ends differ:
    a seam every 64)."""
    im = gfx_square.bricks(64, 64, LIME, 321, mortar=0.8)
    for y in range(64):
        if (y // 8) % 2 and y % 8 != 7:
            for x in range(7):
                im.px[y * 64 + x][:3] = im.px[y * 64 + x + 56][:3]
    return im


def w_brick(w, F=0):
    lime = cached("lime", lime_img)

    def fn(x, z):
        p = lime.px[(int(-z) % 64) * 64 + x]
        if F <= z < F + 48:                                         # the dado: paint over the brick
            if z >= F + 46:
                return shade(DADO, 0.7)
            lum = (p[0] + p[1] + p[2]) / (3 * sum(LIME) / 3)
            return shade(DADO, 0.9 + 0.12 * lum + 0.03 * h32(x, int(z), 9))
        return (p[0], p[1], p[2])
    w.fill(w.z0, w.bot, fn)


def w_wood(w):
    wood = (160, 112, 66)

    def fn(x, z):
        k = int(z) // 8
        if int(z) % 8 == 0:
            return shade(wood, 0.55)
        return shade(wood, 0.9 + 0.12 * h32(k, x // 16, 5) + 0.05 * math.sin(x * 0.7 + k))
    w.fill(w.z0, w.bot, fn)


WALLS = {"QF": w_fence, "MS": w_museum, "MW": w_museum_window, "BE": w_bench, "SS": w_shelter, "KS": w_kiosk,
         "DB": w_brick, "BW": w_wood}

EDGES = {
    "MF": lambda: gfx_square.fascia("MUSEUM", shade(gfx_square.BUFF, 0.95), (90, 40, 26), 353, aged=False),
    "SF": lambda: gfx_square.fascia("BUS STOP", shade(SHELTER, 0.85), (240, 236, 220), 351, sign=True, aged=False),
    "KF": lambda: gfx_square.fascia("PRESS", shade(KIOSK, 0.85), (240, 236, 220), 352, aged=False),
    "DF": lambda: gfx_square.fascia("DEPOT", (54, 60, 68), (236, 192, 44), 354, aged=False, w=gfx_square.DEPOT_FASCIA_W),
}


# === flats ======================================================================================================
def flat(base, seed, amount):
    im = Img(64, 64, base)
    im.noise(amount, seed)
    return im


def f_asphalt():
    im = flat((70, 70, 74), 401, 5)
    r = random.Random(402)
    for _ in range(260):
        blend(im, r.randrange(64), r.randrange(64), (104, 104, 106) if r.random() < 0.6 else (48, 48, 52), 0.5)
    return im


def f_slabs():
    im = flat((172, 170, 160), 411, 4)
    for sx in (0, 32):
        for sy in (0, 32):
            t = 0.96 + 0.07 * h32(sx, sy, 4)
            for y in range(sy, sy + 32):
                for x in range(sx, sx + 32):
                    p = im.px[y * 64 + x]
                    p[:3] = shade(p[:3], t)
    for i in (0, 32):
        im.rect(i, 0, i + 1, 64, (138, 136, 128))
        im.rect(0, i, 64, i + 1, (138, 136, 128))
    return im


def f_bench():
    im = Img(64, 64, (36, 42, 36))
    for y0 in range(0, 64, 8):
        for y in range(y0, y0 + 6):
            for x in range(64):
                im.set(x, y, shade(GREEN, (1.12 if y == y0 else 1.0) * (0.96 + 0.06 * h32(x // 4, y0, 8))))
    for x in (6, 57):
        for y0 in range(0, 64, 8):
            im.set(x, y0 + 3, (70, 70, 72))
    return im


def f_soffit():
    pale = (212, 214, 206)
    im = Img(64, 64)
    for x in range(64):
        f = (1.04, 1.0, 0.95, 0.9)[x % 8 // 2]
        for y in range(64):
            im.set(x, y, shade(pale, f))
    im.noise(2, 421)
    return im


def f_depot():
    im = flat((178, 176, 168), 431, 4)
    im.rect(0, 0, 64, 1, (146, 144, 138))
    im.rect(0, 0, 1, 64, (146, 144, 138))
    for cx, cy, rad in ((40, 26, 6),):                              # one light oil mark
        for y in range(cy - rad, cy + rad):
            for x in range(cx - rad, cx + rad):
                d = math.hypot(x - cx, y - cy) / rad
                if d < 1:
                    blend(im, x, y, (110, 106, 104), 0.1 * (1 - d * d))
    return im


def f_roof():
    im = flat((228, 220, 194), 441, 3)
    for x in (0, 32):
        im.rect(x, 0, x + 1, 64, (198, 190, 164))
    im.frame(18, 20, 46, 44, (186, 178, 154), 2)
    return im


def f_wood():
    wood = (168, 120, 72)
    im = Img(64, 64)
    for y in range(64):
        for x in range(64):
            k = y // 8
            im.set(x, y, shade(wood, 0.55) if y % 8 == 0 else
                   shade(wood, 0.9 + 0.12 * h32(k, x // 16, 6) + 0.05 * math.sin(x * 0.6 + k)))
    return im


FLATS = {"AS": f_asphalt, "PV": f_slabs, "BE": f_bench, "SC": f_soffit, "OC": f_depot, "RF": f_roof, "BW": f_wood}


# === pictures (drawn at twice the size: every height in half units) ==============================================
def lines_h(items):
    return sum(it[3] * 5 if it[0] in ("w", "n") else it[1] for it in items)


def fit(it, room):
    """A line as large as it goes in `room`: its face and size as asked, else the narrow face, else smaller."""
    kind, text, col, k = it
    tries = [(kind, k), ("n", k)] + [(f, kk) for kk in range(k - 1, 0, -1) for f in ("w", "n")]
    for f, kk in tries:
        if (text_width(text, kk) if f == "w" else narrow_width(text, kk)) <= room:
            return (f, text, col, kk)
    return ("n", text, col, 1)


def column(p, cx, ztop, zbot, items, width):
    """Items from ztop down to zbot, the room left over shared between them: ("w"|"n", text, colour, k) a line in
    the wide or the narrow face; ("rule", thickness, colour); ("gap", height) room kept for a drawing."""
    items = [fit(it, width) if it[0] in ("w", "n") else it for it in items]
    gaps = len(items) + 1
    extra = (ztop - zbot - lines_h(items)) / gaps
    z = ztop - extra
    for it in items:
        if it[0] == "w":
            wide_centre(p, it[1], cx, int(z), it[2], it[3])
            z -= it[3] * 5
        elif it[0] == "n":
            narrow(p, it[1], cx - narrow_width(it[1], it[3]) // 2, int(z), it[2], it[3])
            z -= it[3] * 5
        else:
            if it[0] == "rule":
                p.rect(cx - width // 2, int(z), cx + width // 2, int(z) - it[1], it[2])
            z -= it[1]
        z -= extra


def paper(p, c1, ztop, c2, zbot, ground, seed, rule=True):
    """A sheet pasted on the wall: its shadow, the paper, a faint grain, a thin rule inside its edge."""
    p.rect(c1 + 2, ztop - 2, c2 + 2, zbot - 2, (0, 0, 0), 0.22)
    for z in range(ztop, zbot, -1):
        for c in range(c1, c2):
            p.at(c, z, shade(ground, 0.97 + 0.04 * h32(c, z, seed)))
    if rule:
        p.frame(c1 + 4, ztop - 4, c2 - 4, zbot + 4, INK, 1)


def poster(p, spec, wd, ht, ground, items, seed):
    cx = p.w // 2
    foot = 2 * 40
    c1, c2 = cx - wd, cx + wd
    paper(p, c1, foot + 2 * ht, c2, foot, ground, seed)
    column(p, cx, foot + 2 * ht - 8, foot + 8, items, 2 * wd - 14)
    return c1, c2, foot


def p_notice(p, spec):
    w = spec["words"]                    # THE INSTITUTE / NOTICE / LINE 6 CLOSED / TOMORROW / FROM A QUARTER TO
    poster(p, spec, 52, 68, CREAM, [("w", w[0], INK, 1), ("w", w[1], RED, 2), ("rule", 1, INK), ("w", w[2], INK, 1),
                                    ("w", w[3], INK, 2), ("n", w[4], INK, 1)], 501)


def p_bill(p, spec):
    the, opera = spec["words"][0].split(" ", 1)                     # THE OPERA / TONIGHT AT 7
    tonight, at = spec["words"][1].split(" ", 1)
    poster(p, spec, 52, 80, WHITE, [("w", the, INK, 1), ("w", opera, RED, 3), ("rule", 1, INK), ("w", tonight, INK, 2),
                                    ("w", at, INK, 3)], 502)


def spiral(p, cx, cz, turns, rad, col):
    n = 160
    for i in range(n):
        a = i / n * turns * 2 * math.pi
        r = rad * i / n
        p.rect(int(cx + r * math.cos(a)), int(cz + r * math.sin(a)) + 1, int(cx + r * math.cos(a)) + 2,
               int(cz + r * math.sin(a)) - 1, col)


def p_museum(p, spec):
    w = spec["words"]                    # MUSEUM / NATURAL HISTORY / OPEN DAILY / 10 TO 5
    c1, c2, foot = poster(p, spec, 52, 80, CREAM, [("w", w[0], INK, 2), ("w", w[1], INK, 1), ("rule", 1, INK),
                                                   ("gap", 26), ("w", w[2], INK, 1),
                                                   ("n", w[3], RED, 2)], 503)
    spiral(p, p.w // 2, foot + 76, 2.6, 11, RED)                    # an ammonite, the museum's sign


def p_planet(p, spec):
    w = spec["words"]                    # PLANETARIUM / THE NIGHT SKY / DAILY AT 6
    daily, at = w[2].split(" ", 1)
    c1, c2, foot = poster(p, spec, 52, 80, WHITE, [("n", w[0], INK, 2), ("gap", 22),
                                                   ("w", w[1], RED, 1), ("rule", 1, INK), ("w", daily, INK, 1),
                                                   ("w", at, INK, 3)], 504)
    cx, cz = p.w // 2, foot + 104                                    # a ringed planet and three stars
    p.disc(cx, cz, 7, INK)
    for i in range(120):
        t = i / 120 * 2 * math.pi
        x, z = cx + 17 * math.cos(t), cz + 4 * math.sin(t + 0.3)
        if math.sin(t) > 0 and abs(x - cx) < 8:
            continue                                                # (behind the planet)
        p.rect(int(x), int(z) + 1, int(x) + 1, int(z) - 1, INK)
    for sx, sz in ((-30, 8), (27, 9), (33, -7)):
        p.rect(cx + sx - 2, cz + sz + 1, cx + sx + 3, cz + sz, INK)
        p.rect(cx + sx, cz + sz + 3, cx + sx + 1, cz + sz - 2, INK)


def p_hotel(p, spec):
    stay, name, line, door = spec["words"]                          # STAY AT THE / GRAND HOTEL / LINE 1 / TO THE DOOR
    grand, hotel = name.split(" ", 1)
    poster(p, spec, 52, 72, CREAM, [("w", stay, INK, 1), ("w", grand, INK, 2), ("w", hotel, RED, 3), ("rule", 1, INK),
                                    ("w", line, INK, 2), ("w", door, INK, 1)], 505)


def p_paper(p, spec):
    """The kiosk's glazed board, the day's paper in it."""
    date, head = spec["words"]           # THE 14TH / THE INSTITUTE: TOMORROW
    cx = p.w // 2
    ztop, zbot = 2 * 102, 2 * 42
    c1, c2 = cx - 56, cx + 56
    p.rect(c1 + 2, ztop - 2, c2 + 2, zbot - 2, (0, 0, 0), 0.25)
    p.rect(c1, ztop, c2, zbot, shade(KIOSK, 0.55))                  # the board's frame
    p.rect(c1 + 3, ztop - 3, c2 - 3, zbot + 3, shade(KIOSK, 0.75))
    n1, n2, nt, nb = c1 + 6, c2 - 6, ztop - 6, zbot + 6             # the paper
    p.rect(n1, nt, n2, nb, (236, 232, 218))
    for i, (a, b) in enumerate(((n1 + 6, n1 + 26), (n1 + 30, n1 + 58), (n1 + 62, n1 + 80), (n1 + 84, n2 - 6))):
        p.rect(a, nt - 5, b, nt - 15, INK)                         # the masthead, as bars
        p.rect(a + 2, nt - 7, b - 2, nt - 9, (236, 232, 218))
    p.rect(n1 + 4, nt - 18, n2 - 4, nt - 19, INK)
    narrow(p, date, n2 - 4 - narrow_width(date, 2), nt - 22, INK, 2)
    p.rect(n1 + 4, nt - 34, n2 - 4, nt - 35, INK)
    first, second = head.split(" ", 2)[:2], head.split(" ", 2)[2]
    wide_centre(p, " ".join(first), cx, nt - 40, INK, 1)
    wide_centre(p, second, cx, nt - 50, INK, 2)
    for col in range(3):                                            # the columns of small print
        a = n1 + 4 + col * ((n2 - n1 - 8) // 3)
        for z in range(nt - 66, nb + 3, -3):
            ln = (n2 - n1 - 8) // 3 - 4 - int(6 * h32(col, z, 11) if z % 15 == 0 else 0)
            p.rect(a, z, a + ln, z - 1, (130, 128, 122))
    for k in range(-40, 120):                                       # the glass: a sheen across it
        c = n1 + k
        z = nt - k
        p.rect(c, z, c + 10, z - 1, (255, 255, 255), 0.12)


def p_nosmoke(p, spec):
    words = spec["words"][0].split(" ")  # NO SMOKING
    cx = p.w // 2
    ztop, zbot = 2 * (48 + 96), 2 * (48 + 72)
    c1, c2 = cx - 50, cx + 50
    p.rect(c1 + 2, ztop - 2, c2 + 2, zbot - 2, (0, 0, 0), 0.25)
    p.rect(c1, ztop, c2, zbot, (70, 70, 74))                        # the enamel's dark rim
    p.rect(c1 + 1, ztop - 1, c2 - 1, zbot + 1, (246, 246, 242))
    p.frame(c1 + 4, ztop - 4, c2 - 4, zbot + 4, RED, 2)
    for cc, cz in ((c1 + 3, ztop - 3), (c2 - 4, ztop - 3), (c1 + 3, zbot + 3), (c2 - 4, zbot + 3)):
        p.rect(cc, cz + 1, cc + 2, cz - 1, (120, 120, 124))
    column(p, cx, ztop - 6, zbot + 6, [("w", words[0], RED, 2), ("w", words[1], RED, 2)], 80)


def p_bays(p, spec):
    w = spec["words"]                    # BAY 1, 10, BAY 2, 20
    cx = p.w // 2
    ztop, zbot = 2 * (48 + 112), 2 * (48 + 56)
    c1, c2 = cx - 112, cx + 112
    p.rect(c1 + 3, ztop - 3, c2 + 3, zbot - 3, (0, 0, 0), 0.25)
    p.rect(c1, ztop, c2, zbot, (90, 64, 40))                        # its wooden frame
    p.rect(c1 + 4, ztop - 4, c2 - 4, zbot + 4, (24, 26, 26))         # the board, black
    paint = (234, 234, 226)
    rows = [(w[0], w[1]), (w[2], w[3]), ("", ""), ("", "")]
    rh = (ztop - zbot - 8) // 4
    for k, (bay, line) in enumerate(rows):
        top = ztop - 4 - k * rh
        if k:
            p.rect(c1 + 10, top, c2 - 10, top - 1, paint)
        p.rect(cx + 28, top, cx + 29, top - rh, paint)
        if bay:
            p.text(bay, c1 + 16, top - (rh - 10) // 2, paint, 2)
            narrow(p, line, cx + 28 + (c2 - cx - 28) // 2 - narrow_width(line, 2) // 2, top - (rh - 10) // 2,
                   paint, 2)
    p.rect(c1 + 4, zbot + 6, c2 - 4, zbot + 4, (60, 60, 60))        # chalk dust on its ledge


PICTURES = {"notice": p_notice, "bill": p_bill, "museum": p_museum, "planet": p_planet, "hotel": p_hotel,
            "paper": p_paper, "nosmoke": p_nosmoke, "bays": p_bays}


# === sprites ======================================================================================================
def s_tub():
    """A square concrete planter with marigolds."""
    im = sprite_img(34, 30)
    conc = FENCE
    for y in range(16, 30):
        for x in range(3, 31):
            f = 1.08 if x < 9 else 0.86 if x > 25 else 1.0
            im.set(x, y, shade(conc, f * (0.96 + 0.06 * h32(x, y, 21))))
    im.rect(2, 14, 32, 17, shade(conc, 1.15))
    im.rect(3, 29, 31, 30, shade(conc, 0.7))
    r = random.Random(22)
    for _ in range(70):                                             # the leaves
        x, y = r.uniform(4, 30), r.uniform(5, 15)
        im.disc(x, y, 1.5, shade((70, 120, 52), r.uniform(0.8, 1.1)))
    for _ in range(18):                                             # the marigolds
        x, y = r.uniform(5, 29), r.uniform(3, 12)
        im.disc(x, y, 1.6, (236, 140, 24) if r.random() < 0.6 else (246, 196, 40))
        im.set(int(x), int(y), (150, 70, 20))
    return im, (17, 30)


def s_bin():
    """A green pressed-steel litter bin on a short post."""
    im = sprite_img(18, 32)
    im.rect(8, 18, 10, 32, (64, 66, 68))                            # the post
    im.rect(7, 30, 11, 32, (54, 56, 58))
    for y in range(4, 22):
        for x in range(2, 16):
            f = (1.12, 1.0, 0.86)[(x - 2) % 3] * (1.08 if x < 5 else 0.9 if x > 13 else 1)
            im.set(x, y, shade(GREEN, f))
    im.rect(1, 3, 17, 5, shade(GREEN, 1.25))                        # the rim
    for y in range(8, 20, 4):
        for x in range(4, 15, 3):
            im.set(x, y, (24, 36, 24))
    im.rect(2, 21, 16, 22, shade(GREEN, 0.7))
    return im, (9, 32)


def s_stand(hm=None, aged=False):
    """The stop's post with a round clock. MAP22 THEN (the town at peace, the clock going): twenty to twelve
    (gfx_clock.GOING; until 2026-12-04 a quarter to). `aged`: the same post NOW, forty years on, stopped at a quarter
    to twelve (gfx_clock.STOPPED): its paint gone to rust, the dial yellowed, the glass cracked (MAP10's stop by the
    shelter, frame D of AJJS: tools/map_hinges10.py, gfx_square.make)."""
    import gfx_clock
    hm = hm or (gfx_clock.STOPPED if aged else gfx_clock.GOING)
    im = sprite_img(26, 100)
    post = (70, 96, 96) if not aged else (96, 84, 70)
    im.rect(12, 20, 15, 100, post)
    im.rect(12, 20, 13, 100, shade(post, 1.25))
    im.rect(9, 96, 18, 100, shade(post, 0.8))
    cx, cy = 13, 11
    rim, dial, ink = (30, 32, 34), (246, 244, 236), INK
    if aged:
        rim, dial, ink = (52, 44, 38), (214, 196, 148), (60, 50, 40)
    im.disc(cx, cy, 10.5, rim)
    im.disc(cx, cy, 9, dial)
    for h in range(12):                                             # the hours
        a = h / 12 * 2 * math.pi
        im.set(int(round(cx + 7.5 * math.sin(a))), int(round(cy - 7.5 * math.cos(a))), (30, 30, 30) if not aged else ink)
    gfx_clock.hands(im, cx, cy, hm, 4.5, 6.5, ink)                  # the minute hand the longer
    im.set(cx, cy, RED if not aged else (120, 50, 36))
    if aged:
        r = random.Random(2241)
        for y in range(20, 96):                                     # rust down the post, flakes of the old paint
            for x in range(12, 15):
                if r.random() < 0.35:
                    im.set(x, y, shade((132, 70, 40), r.uniform(0.7, 1.1)))
                elif r.random() < 0.12:
                    im.set(x, y, shade((70, 96, 96), 0.8))
        for x, y in ((6, 6), (7, 7), (8, 8), (9, 8), (10, 9), (16, 13), (17, 14), (18, 14), (19, 15),
                     (14, 4), (14, 5), (15, 6)):                    # the glass cracked from a blow
            im.set(x, y, (232, 232, 224))
        for x in (3, 23):                                           # the rim's rust
            for y in range(8, 15, 3):
                im.set(x, y, (120, 64, 36))
    return im, (13, 100)


def s_stand_now():
    """MAP10's stop: the post of MAP22's stand (look 1) as it stands NOW, stopped at a quarter to twelve."""
    return s_stand(aged=True)


def s_kit():
    """A fitter's red tool trolley."""
    im = sprite_img(32, 30)
    red = (186, 40, 32)
    im.rect(3, 6, 29, 24, red)
    im.rect(3, 6, 6, 24, shade(red, 1.2))
    im.rect(26, 6, 29, 24, shade(red, 0.75))
    for y in (11, 16, 20):                                          # the drawers, their handles
        im.rect(4, y, 28, y + 1, shade(red, 0.55))
        im.rect(13, y + 2, 19, y + 3, (200, 200, 204))
    im.rect(2, 4, 30, 6, (60, 60, 64))                              # the tray on top, a spanner in it
    im.rect(9, 3, 20, 4, (176, 178, 182))
    im.rect(29, 1, 31, 8, (150, 150, 156))                          # its handle
    for x in (7, 25):
        im.disc(x, 26.5, 3, (26, 26, 28))
        im.set(x, 26, (140, 140, 140))
    return im, (16, 30)


SPRITES = {"tub": s_tub, "bin": s_bin, "stand": s_stand, "kit": s_kit}


# === the sky ======================================================================================================
def SKY(base):
    """AJ22SKY's clouds, with a low far horizon of the town along its lowest rows: roofs, poplars, one chimney,
    pale with distance (at most 24 rows)."""
    im = base
    W, H = im.w, im.h
    r = random.Random(2290)
    top = [0] * W                                                   # the skyline's height over the bottom, by column
    kind = [0] * W
    x = 0
    while x < W:
        wd = r.randrange(24, 90)
        ht = r.randrange(5, 14)
        pitched = r.random() < 0.3
        for i in range(wd):
            xx = (x + i) % W
            h = ht + (min(i, wd - 1 - i) // 3 if pitched else 0)
            top[xx] = max(top[xx], min(h, ht + 5))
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
    cx = 760                                                        # one chimney
    for i in range(-2, 2):
        top[cx + i] = 23
        kind[cx + i] = 2
    for xx in range(W):
        for h in range(top[xx]):
            y = H - 1 - h
            p = im.px[y * W + xx]
            far = (150, 160, 176) if kind[xx] != 1 else (140, 160, 160)
            a = 0.55 if kind[xx] != 2 else 0.62
            p[:3] = mix(p[:3], far, a * (0.9 + 0.2 * h32(xx // 3, h // 2, 31)))
    return im


BUS = None
