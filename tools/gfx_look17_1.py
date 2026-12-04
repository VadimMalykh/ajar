"""MAP17's and MAP18's look 1, "Goods Shed" (tools/look17.py, gfx_look17.py: the slots this fills).

Older than the Institute, as MAP20's waterworks is: a railway goods depot of about 1910 that the
Institute was built onto. Yellow stock brick, whitewashed above a black tarred dado; wood-block and
stone-flag floors; timber roof trusses with roof lights, boarded ceilings in the small rooms; cast-iron
columns and brackets in black; enamel numbers; stencilled marks; hooks and chains. No wall, floor or
ceiling in a door's colour (RED, GREEN, BLUE, TEAL, ORANGE: the doors and MAP17's stamps): neutrals only,
browns, buffs, black, soot, brass.

MAP17: the hall a receiving shed; the press hall iron and soot over a stone plinth on stone flags; the
kiln firebrick banded with iron under a brick vault; labelling a clerk's office in matchboard with
pigeonholes; the wing a loading bank (whitewash, a deep tar dado, stone flags), its bay's number 105 in
enamel (the dispatcher's board's number for the bay), a platform scale against the wall, sacks for the
racks.
MAP18: the yard and the court setts and brick under a stone coping, the clock tower a station clock tower
(a dial over each of its doorways); the regulator room a signal cabin in matchboard; the delay hall the
long shed, its three lanes on wood block between stone flags; the stair hall plain brick with iron
treads; the rotunda a roundhouse (brick piers); corridors whitewashed brick over the tarred dado;
the entrance hall a booking hall in glazed brick; the upper rooms matchboard under buff distemper,
ledgers and plan chests; the canteen a mess room (scrubbed tables, a tea board and urn); the basement
whitewashed brick under brick vaults, the boilers riveted iron.
"""
import math
import random

import gfx_institute as GI                      # (also the lettering's J, Z, K, W, X)
from gfx import Img, shade, text
from gfx_bus import blend, mix
from gfx_cinema import blot, paste

NAME = "Goods Shed"

STOCK = (184, 160, 110)                          # yellow stock brick
STOCKS = ((184, 160, 110), (172, 152, 108), (194, 170, 118), (158, 142, 108), (176, 150, 100), (140, 124, 94))
MORTAR = (150, 142, 124)
LIME = (226, 222, 206)
TAR = (30, 29, 28)
SOOT = (46, 43, 40)
STONE = (166, 158, 140)
FIRE = (204, 182, 136)
IRON = (40, 40, 42)
OAK = (104, 74, 46)
VARNISH = (122, 86, 52)
DEAL = (198, 176, 134)
CREAM = (226, 216, 186)
BUFF = (204, 188, 150)
BRASS = (176, 148, 80)
GLAZE = (98, 68, 44)
PLATE_GROUND, PLATE_INK = (28, 27, 26), (226, 218, 190)
SIGN = (PLATE_GROUND, PLATE_INK, (150, 140, 112), (70, 66, 60))


# === bands ===========================================================================================
def _h(*k):
    """A fixed number in 0..1 from the numbers k (the same every build)."""
    return random.Random(sum(v * 7919 ** i for i, v in enumerate(k))).random()


def brick(im, y1, y2, cols=STOCKS, mortar=MORTAR, bw=16, bh=8, var=0.05, seed=0):
    """Stretcher bond, laid from the top of the texture (rows of bh, bricks bw long, mortar 1)."""
    rnd = random.Random(seed + 31)
    for y in range(y1, y2):
        r = y // bh
        off = bw // 2 if r % 2 else 0
        for x in range(im.w):
            xx = x + off
            if y % bh == bh - 1 or xx % bw == bw - 1:
                c = shade(mortar, 1 + rnd.uniform(-0.04, 0.04))
            else:
                k = (xx // bw) % (im.w // bw)
                c = cols[int(_h(seed, r, k) * len(cols))]
                f = 1 + (_h(seed, r, k, 1) - 0.5) * 2 * var + rnd.uniform(-0.035, 0.035)
                if y % bh == 0:
                    f *= 1.06
                c = shade(c, f)
            im.set(x, y, c)


def wash(im, y1, y2, c=LIME, f=0.8, seed=0, flakes=6):
    """Whitewash over what is there: its courses show through."""
    rnd = random.Random(seed + 57)
    for y in range(max(0, y1), min(im.h, y2)):
        for x in range(im.w):
            p = im.px[y * im.w + x]
            im.px[y * im.w + x] = list(mix(p, c, f)) + [255]
    for _ in range(flakes if min(im.h, y2) > max(0, y1) + 1 else 0):     # where it has worn thin
        cx, cy, r = rnd.randrange(im.w), rnd.randrange(max(0, y1), max(1, min(im.h, y2))), rnd.randrange(3, 7)
        for y in range(cy - r, cy + r):
            for x in range(cx - r, cx + r):
                if y1 <= y < y2 and 0 <= y < im.h and (x - cx) ** 2 + (y - cy) ** 2 < r * r * rnd.uniform(0.3, 1):
                    blend(im, x % im.w, y, (176, 160, 118), 0.3)


def tar(im, y1, y2, seed=0, c=TAR):
    """A tarred dado: black, a little gloss, its top edge painted by hand."""
    rnd = random.Random(seed + 73)
    edge = [max(0, y1 + (1 if _h(seed, x // 5) > 0.7 else 0)) for x in range(im.w)]
    for x in range(im.w):
        for y in range(edge[x], y2):
            p = im.px[y * im.w + x]
            q = mix(p, c, 0.9)
            if rnd.random() < 0.04:
                q = shade(q, 1.6)
            im.px[y * im.w + x] = list(q) + [255]
    for _ in range(3):                                          # a run or two below the edge (on the dado: unseen) and above
        x = rnd.randrange(2, im.w - 2)
        for k in range(rnd.randrange(1, 4)):
            blend(im, x, y1 - 1 - k, c, 0.5)


def soot(im, y1, y2, f0=0.85, f1=0.0, seed=0, c=SOOT):
    """Soot from y1 (f0 of it) fading to y2 (f1)."""
    rnd = random.Random(seed + 91)
    for y in range(max(0, y1), min(im.h, y2)):
        t = (y - y1) / max(1, y2 - y1)
        f = f0 + (f1 - f0) * t
        for x in range(im.w):
            blend(im, x, y, c, max(0, f + rnd.uniform(-0.06, 0.06)))


def grime(im, n=18):
    for x in range(im.w):
        for k in range(n):
            blend(im, x, im.h - 1 - k, (40, 36, 30), 0.35 * (1 - k / n))


def beam(im, y1, y2, c=OAK, seed=0):
    """A timber wall plate or rail: grain along it, its underside in shadow."""
    rnd = random.Random(seed + 11)
    for y in range(y1, y2):
        for x in range(im.w):
            g = 1 + 0.06 * math.sin(x * 0.21 + y * 1.7) + rnd.uniform(-0.04, 0.04)
            im.set(x, y, shade(c, g))
    im.rect(0, y1, im.w, y1 + 1, shade(c, 1.3))
    im.rect(0, y2 - 1, im.w, y2, shade(c, 0.5))


def coping(im, y1, y2, c=STONE):
    """A stone coping: blocks of 32, a drip under it."""
    for y in range(y1, y2):
        for x in range(im.w):
            joint = x % 32 == 31
            im.set(x, y, shade(c, 0.7 if joint else 1.12 if y == y1 else 1 - 0.1 * (y - y1) / (y2 - y1)))
    im.rect(0, y2, im.w, y2 + 2, (60, 56, 50))


def ashlar(im, y1, y2, c=STONE, seed=0):
    rnd = random.Random(seed + 13)
    for y in range(y1, y2):
        for x in range(im.w):
            joint = x % 32 == 31 or y == y1
            im.set(x, y, shade(c, 0.66 if joint else 1 + rnd.uniform(-0.05, 0.05) - 0.08 * (x // 32 % 2)))


def boards(im, y1, y2, c=VARNISH, w=8, seed=0):
    """Matchboard: upright boards w wide, a V-groove between them."""
    rnd = random.Random(seed + 17)
    for y in range(y1, y2):
        for x in range(im.w):
            k = x % w
            if k == 0:
                f = 0.5
            elif k == 1:
                f = 1.18
            else:
                f = 1 + 0.05 * math.sin(y * 0.13 + (x // w) * 2.1 + 0.6 * math.sin(y * 0.031)) + (_h(seed, x // w) - 0.5) * 0.1
            im.set(x, y, shade(c, f + rnd.uniform(-0.02, 0.02)))


def rail(im, y, c=OAK, t=4):
    im.rect(0, y, im.w, y + t, c)
    im.rect(0, y, im.w, y + 1, shade(c, 1.35))
    im.rect(0, y + t - 1, im.w, y + t, shade(c, 0.5))
    im.rect(0, y + t, im.w, y + t + 1, shade(c, 0.4))


def plain(im, y1, y2, c, var=0.03, seed=0):
    rnd = random.Random(seed + 19)
    for y in range(y1, y2):
        for x in range(im.w):
            im.set(x, y, shade(c, 1 + rnd.uniform(-var, var) + 0.02 * math.sin(x * 0.3 + y * 0.11)))


def glazed(im, y1, y2, c, seed=0):
    """Glazed brick: each brick's top lit, a hard joint."""
    brick(im, y1, y2, cols=(c, shade(c, 0.94), shade(c, 1.05)), mortar=shade(c, 0.62), var=0.02, seed=seed)
    for y in range(y1, y2):
        if y % 8 == 1:
            for x in range(im.w):
                if (x + (8 if (y // 8) % 2 else 0)) % 16 not in (15, 0):
                    blend(im, x, y, (255, 250, 236), 0.35)


def rivets(im, y, c=IRON, step=8, x0=4):
    for x in range(x0, im.w, step):
        im.disc(x, y, 1.2, shade(c, 1.9))
        im.set(x + 1, y + 1, shade(c, 0.6))


def strap(im, y, t=6):
    im.rect(0, y, im.w, y + t, IRON)
    im.rect(0, y, im.w, y + 1, (76, 76, 78))
    rivets(im, y + t // 2, step=16, x0=8)


# === walls =============================================================================================
def wall(style, h):
    im = Img(64, h, STOCK)
    s = sum(ord(ch) for ch in style) * 3 + h
    if style == "shed":                                         # the receiving shed, the delay hall, the workshop
        brick(im, 0, h, seed=s)
        beam(im, 0, 8, seed=s)
        wash(im, int(h * 0.42), h - 48, seed=s)
        tar(im, h - 48, h, seed=s)
        soot(im, 8, int(h * 0.3), 0.25, 0.0, seed=s)
    elif style == "bank":                                       # the loading bank: whitewash to the plate, a deep dado
        brick(im, 0, h, seed=s)
        beam(im, 0, 8, seed=s)
        wash(im, 8, h - 64, seed=s, flakes=10)
        tar(im, h - 64, h, seed=s)
        im.rect(0, h - 70, 64, h - 68, (48, 46, 42))            # a black line over it, painted
    elif style in ("low", "corridor"):                          # small rooms, corridors: whitewash over a tar dado
        brick(im, 0, h, seed=s)
        wash(im, 0, h - 44, seed=s, flakes=5)
        tar(im, h - 44, h, seed=s)
    elif style == "cellar":                                     # the basement: damp whitewash, a tar dado
        brick(im, 0, h, seed=s)
        wash(im, 0, h - 40, f=0.72, seed=s, flakes=12)
        tar(im, h - 40, h, seed=s)
        rnd = random.Random(s)
        for _ in range(3):
            blot(im, rnd.randrange(8, 56), rnd.randrange(h // 3, h - 50), rnd.randrange(8, 14), (120, 112, 86), 0.3)
    elif style == "boilerwall":
        brick(im, 0, h, seed=s)
        wash(im, 0, h - 40, f=0.6, seed=s, flakes=12)
        tar(im, h - 40, h, seed=s)
        soot(im, 0, int(h * 0.7), 0.7, 0.1, seed=s)
    elif style == "soot":                                       # the press hall: brick under soot, a stone plinth
        brick(im, 0, h, seed=s)
        soot(im, 0, h - 40, 0.78, 0.12, seed=s)
        ashlar(im, h - 28, h, seed=s)
        strap(im, int(h * 0.45))                                # a tie bar along the wall
    elif style == "fire":                                       # the kiln: firebrick banded with iron, a brick vault over
        brick(im, 0, h, cols=(FIRE, shade(FIRE, 0.92), shade(FIRE, 1.05), (186, 160, 116)), mortar=(176, 166, 146),
              bw=16, bh=8, seed=s)
        for y in (int(h * 0.22), int(h * 0.6)):
            strap(im, y)
        soot(im, 0, int(h * 0.5), 0.75, 0.05, seed=s)
        grime(im, 26)
    elif style == "match":                                      # a clerk's office, the porter's hut: matchboard
        plain(im, 0, 20, CREAM, seed=s)
        rail(im, 20, OAK)
        boards(im, 25, h - 44, seed=s)
        rail(im, h - 44, OAK, 5)
        boards(im, h - 39, h, c=shade(VARNISH, 0.8), seed=s + 1)
        rail(im, h - 8, shade(OAK, 0.7), 8)
    elif style == "cabin":                                      # the regulator room: a signal cabin, boarded
        boards(im, 0, h, c=(128, 96, 62), seed=s)
        rail(im, 0, OAK, 6)
        rail(im, h - 48, OAK, 5)
        rail(im, h - 8, shade(OAK, 0.7), 8)
    elif style == "office":                                     # the upper rooms: matchboard dado under buff distemper
        plain(im, 0, 14, CREAM, seed=s)
        rail(im, 14, OAK)                                       # the picture rail
        plain(im, 19, h - 60, BUFF, seed=s)
        rail(im, h - 60, OAK, 5)
        boards(im, h - 55, h - 8, seed=s)
        rail(im, h - 8, shade(OAK, 0.7), 8)
    elif style == "yardwall":                                   # the yard and the court
        brick(im, 0, h, seed=s)
        coping(im, 0, 12)
        rnd = random.Random(s)
        for _ in range(4):                                      # rain off the coping
            x = rnd.randrange(2, 62)
            for k in range(rnd.randrange(30, 90)):
                blend(im, x, 14 + k, (70, 66, 56), 0.25 * (1 - k / 90))
        tar(im, h - 24, h, seed=s)
        grime(im, 30)
    elif style in ("tower", "towerclock"):                      # the clock tower: brick, stone bands, a louvred top
        brick(im, 0, h, seed=s)
        coping(im, 0, 14)
        im.rect(14, 30, 50, 120, (34, 32, 30))                  # the belfry's louvres
        for y in range(34, 118, 7):
            im.rect(14, y, 50, y + 3, (92, 84, 70))
            im.rect(14, y, 50, y + 1, (130, 120, 100))
        im.frame(12, 28, 52, 122, STONE, 2)
        for y in (128, 260, h - 120):
            im.rect(0, y, 64, y + 8, STONE)
            im.rect(0, y + 8, 64, y + 9, (70, 64, 56))
        if style == "towerclock":                               # over the doorway: the dial, at a quarter to
            cx, cy, r = 31.5, 200, 27
            im.disc(cx, cy, r + 3, STONE)
            im.disc(cx, cy, r + 1, (30, 28, 26))
            im.disc(cx, cy, r, (234, 230, 214))
            for k in range(12):
                a = k * math.pi / 6
                for d in range(r - 5, r - 1):
                    im.set(int(cx + d * math.sin(a)), int(cy - d * math.cos(a)), (30, 28, 26))
            for d in range(0, 22):                              # the minute hand: at 9 (a quarter to)
                im.rect(int(cx - d), int(cy) - 1, int(cx - d) + 1, int(cy) + 1, (24, 22, 20))
            for d in range(0, 14):                              # the hour hand: three quarters past ... towards 12
                a = -0.13
                im.rect(int(cx + d * math.sin(a)) - 1, int(cy - d * math.cos(a)), int(cx + d * math.sin(a)) + 1,
                        int(cy - d * math.cos(a)) + 1, (24, 22, 20))
            im.disc(cx, cy, 2, (24, 22, 20))
        tar(im, h - 24, h, seed=s)
        grime(im, 30)
    elif style == "stair":                                      # the stair hall: plain brick
        brick(im, 0, h, seed=s)
        soot(im, 0, h // 3, 0.18, 0.0, seed=s)
        grime(im, 14)
    elif style == "round":                                      # the roundhouse: brick piers, a stone band
        brick(im, 0, h, seed=s)
        for x0 in (0, 56):
            for y in range(0, h):
                for x in range(x0, x0 + 8):
                    blend(im, x, y, (240, 226, 180), 0.12)
            im.rect(x0 + (7 if x0 == 0 else 0), 0, x0 + (8 if x0 == 0 else 1), h, (90, 80, 62))
        for y in (h // 3, h // 3 + 8):
            im.rect(0, y, 64, y + 6, STONE)
        im.rect(0, h // 3 + 6, 64, h // 3 + 7, (70, 64, 56))
        tar(im, h - 32, h, seed=s)
        soot(im, 0, h // 3, 0.45, 0.05, seed=s)
    elif style == "glazed":                                     # the booking hall: brown glazed dado, cream glazed brick
        glazed(im, 0, h - 64, (222, 212, 184), seed=s)
        wash(im, 0, int(h * 0.3), f=0.55, seed=s, flakes=0)
        glazed(im, h - 64, h, GLAZE, seed=s + 1)
        im.rect(0, h - 66, 64, h - 62, shade(GLAZE, 1.25))      # its bullnose
        im.rect(0, h - 66, 64, h - 65, (236, 220, 190))
    elif style == "mess":                                       # the mess room: whitewash over a brown glazed dado
        brick(im, 0, h, seed=s)
        wash(im, 0, h - 56, seed=s, flakes=4)
        glazed(im, h - 56, h, GLAZE, seed=s + 1)
        im.rect(0, h - 58, 64, h - 55, shade(GLAZE, 1.3))
    elif style == "cage":                                       # the goods lift's car: boards across, iron straps
        for y in range(h):
            for x in range(64):
                f = 0.55 if y % 12 == 0 else 1 + 0.05 * math.sin(x * 0.2 + y)
                im.set(x, y, shade((136, 104, 68), f))
        for y in (8, h // 2, h - 16):
            strap(im, y, 5)
    elif style == "stepstone":                                  # a step's face: stone, its nosing lit
        ashlar(im, 0, h, c=(150, 142, 126), seed=s)
        im.rect(0, 0, 64, 2, (196, 188, 168))
        im.rect(0, 2, 64, 3, (90, 84, 74))
    elif style == "ironstep":                                   # the stair's riser: cast iron, a chequered nosing
        im.rect(0, 0, 64, h, (44, 44, 46))
        for x in range(0, 64, 4):
            im.rect(x, 0, x + 2, 3, (96, 96, 98))
        im.rect(0, 3, 64, 4, (20, 20, 22))
        for x in range(8, 64, 16):
            im.disc(x, 9, 1.2, (90, 90, 92))
    # --- furniture, from the side -------------------------------------------------------------------
    elif style == "bench":                                      # a deal bench: a top, legs, a shelf under
        im = Img(64, h, (30, 26, 22))
        beam(im, 0, 6, DEAL, seed=s)
        for x in (3, 55):
            im.rect(x, 6, x + 6, h, shade(OAK, 1.05))
            im.rect(x, 6, x + 1, h, shade(OAK, 1.3))
        if h > 40:
            beam(im, h - 14, h - 10, shade(DEAL, 0.8), seed=s)
        im.rect(9, 6, 55, 8, (18, 16, 14))
    elif style == "planchest":                                  # the drawing office: plan chests, wide shallow drawers
        im = Img(64, h, OAK)
        boards(im, 0, h, c=OAK, w=64, seed=s)
        for y in range(4, h - 4, 8):
            im.rect(2, y, 62, y + 1, (40, 28, 18))
            im.rect(26, y + 3, 38, y + 5, BRASS)
        im.rect(0, 0, 64, 3, shade(OAK, 1.3))
    elif style == "desk":                                       # a clerk's desk: drawers, brass handles
        im = Img(64, h, OAK)
        boards(im, 0, h, c=shade(OAK, 1.05), w=32, seed=s)
        im.rect(0, 0, 64, 3, shade(OAK, 1.35))
        for x0 in (4, 36):
            im.frame(x0, 6, x0 + 24, h - 4, shade(OAK, 0.6), 1)
            im.rect(x0 + 9, 14, x0 + 15, 16, BRASS)
    elif style == "counter":                                    # a counter or a servery: matchboard front, a top
        im = Img(64, h, VARNISH)
        boards(im, 0, h, c=VARNISH, w=8, seed=s)
        beam(im, 0, 5, OAK, seed=s)
        im.rect(0, h - 4, 64, h, (34, 28, 22))
    elif style == "table":                                      # a scrubbed table: its top, its legs
        im = Img(64, h, (28, 24, 20))
        beam(im, 0, 5, DEAL, seed=s)
        for x in (4, 54):
            im.rect(x, 5, x + 6, h, (150, 126, 90))
    elif style == "stage":                                      # a loading stage: brick under a timber baulk
        brick(im, 0, h, seed=s)
        beam(im, 0, 10, OAK, seed=s)
        rivets(im, 5, step=32, x0=16)
        grime(im, 16)
    elif style == "sacks":                                      # sacks stacked on a pallet
        im = Img(64, h, (22, 20, 18))
        rnd = random.Random(s)
        for row, y0 in enumerate(range(0, h - 8, 14)):
            off = 16 if row % 2 else 0
            for x0 in range(-32 + off, 64, 32):
                c = shade((164, 140, 98), rnd.uniform(0.85, 1.08))
                for y in range(y0 + 1, y0 + 14):
                    for x in range(x0 + 1, x0 + 31):
                        e = min(x - x0, x0 + 31 - x, y - y0, y0 + 14 - y)
                        f = 0.7 + 0.3 * min(1, e / 4) + rnd.uniform(-0.04, 0.04)
                        if (x + y) % 3 == 0:
                            f *= 0.94
                        im.set(x % 64 if 0 <= x < 64 else x % 64, y, shade(c, f))
                if 0 <= x0 + 8 < 64:
                    text(im, "X", x0 + 13, y0 + 5, (60, 50, 36), 1)
        beam(im, h - 8, h, shade(OAK, 0.8), seed=s)
    elif style == "kerb":                                       # a raised bed's stone kerb
        ashlar(im, 0, h, seed=s)
        im.rect(0, 0, 64, 2, (196, 188, 168))
    elif style in ("ledgers", "shelves"):                       # shelves to the ceiling: ledgers, or the stores' boxes and sacks
        im = Img(64, h, (30, 24, 18))
        rnd = random.Random(s)
        for y0 in range(0, h, 32):
            beam(im, y0 + 28, y0 + 32, OAK, seed=s + y0)
            x = 2
            while x < 62:
                if style == "ledgers":
                    w = rnd.randrange(4, 8)
                    c = rnd.choice(((92, 60, 40), (60, 48, 40), (120, 96, 66), (40, 38, 36), (138, 116, 84)))
                    top = y0 + rnd.randrange(4, 9)
                    im.rect(x, top, min(62, x + w), y0 + 28, c)
                    im.rect(x, top + 5, min(62, x + w), top + 7, (190, 170, 120))
                    x += w + 1
                else:
                    w = rnd.randrange(12, 22)
                    c = rnd.choice(((150, 126, 90), (164, 140, 98), (120, 100, 70)))
                    top = y0 + rnd.randrange(6, 14)
                    im.rect(x, top, min(62, x + w), y0 + 28, c)
                    im.frame(x, top, min(62, x + w), y0 + 28, shade(c, 0.6), 1)
                    x += w + 2
        for x in (0, 63):
            im.rect(x, 0, x + 1, h, OAK)
    elif style == "boiler":                                     # a boiler: riveted iron plate
        im = Img(64, h, (52, 50, 48))
        for y in range(h):
            for x in range(64):
                g = 1 + 0.25 * math.cos((x - 32) / 34 * math.pi / 2) - 0.12 + random.Random(s + y * 64 + x).uniform(-0.04, 0.04)
                im.set(x, y, shade((56, 54, 52), g))
        for y in range(6, h, 40):
            im.rect(0, y, 64, y + 2, (30, 30, 30))
            rivets(im, y + 5, step=8, x0=4)
        cy = h // 2
        im.disc(32, cy, 10, BRASS)                              # a gauge
        im.disc(32, cy, 8, (232, 226, 206))
        im.rect(32, cy - 6, 33, cy, (20, 20, 20))
        soot(im, 0, h // 3, 0.4, 0.0, seed=s)
    elif style == "range":                                      # the kitchen's ranges: black iron, oven doors, a brass rail
        im = Img(64, h, (36, 36, 38))
        im.rect(0, 0, 64, 4, (70, 70, 72))
        im.rect(0, 6, 64, 8, BRASS)
        for x0 in (4, 34):
            im.rect(x0, 12, x0 + 26, h - 8, (26, 26, 28))
            im.frame(x0, 12, x0 + 26, h - 8, (80, 80, 82), 1)
            im.rect(x0 + 20, 24, x0 + 23, 30, BRASS)
        im.rect(0, h - 4, 64, h, (22, 22, 22))
    elif style == "casks":                                      # casks on their sides, stacked
        im = Img(64, h, (22, 18, 14))
        for y0 in range(0, h, 32):
            for x0 in (0, 32):
                cx, cy = x0 + 15.5, y0 + 15.5
                for y in range(y0, y0 + 32):
                    for x in range(x0, x0 + 32):
                        d = math.hypot(x - cx, y - cy)
                        if d < 15:
                            ring = abs(d - 12.5) < 1 or abs(d - 7) < 0.8
                            im.set(x, y, (50, 46, 42) if ring else shade((128, 92, 56), 1 - d / 40))
    elif style == "machine":                                    # a machine's cast-iron bed
        im = Img(64, h, (44, 46, 46))
        im.rect(0, 0, 64, 6, (80, 82, 82))
        for x0 in (6, 38):
            im.rect(x0, 10, x0 + 20, h - 6, (34, 36, 36))
            im.frame(x0, 10, x0 + 20, h - 6, (70, 72, 72), 1)
        im.disc(32, h // 2, 4, BRASS)
        im.rect(0, h - 6, 64, h, (28, 28, 28))
    elif style == "pier":                                       # a brick pier, a stone cap and base
        brick(im, 0, h, seed=s)
        im.rect(0, 0, 64, 16, STONE)
        im.rect(0, 16, 64, 18, (70, 64, 56))
        im.rect(0, h - 20, 64, h, STONE)
        im.rect(0, h - 21, 64, h - 20, (90, 84, 74))
        for x in (0, 63):
            im.rect(x, 0, x + 1, h, shade(STOCK, 0.6))
    else:
        raise SystemExit(f"look 1 (Goods Shed): no wall style {style!r}")
    im.noise(2, s)
    return im


# === flats ===============================================================================================
def flat(style):
    s = sum(ord(ch) for ch in style) * 5
    rnd = random.Random(s)
    im = Img(64, 64, (100, 90, 70))
    if style in ("block", "lane", "blockdark"):                 # wood block in a basket weave
        base = {"block": (118, 86, 56), "lane": (142, 106, 66), "blockdark": (84, 64, 46)}[style]
        for y in range(64):
            for x in range(64):
                q = ((x // 16) + (y // 16)) % 2
                u, v = (x % 16, y % 16) if q else (y % 16, x % 16)
                joint = v % 8 == 7 or u == 15
                c = shade(base, 1 + (_h(s, x // 16, y // 16, v // 8) - 0.5) * 0.16)
                im.set(x, y, shade(c, 0.62 if joint else 1 + 0.05 * math.sin(u * 0.7) + rnd.uniform(-0.03, 0.03)))
        if style == "lane":                                     # the lane's painted edges
            for y in (0, 1, 62, 63):
                for x in range(64):
                    im.set(x, y, (214, 206, 180))
    elif style == "flags":                                      # stone flags
        rows = ((0, 24), (24, 40), (40, 64))
        for r, (y1, y2) in enumerate(rows):
            cuts = [(0, 24, 64), (16, 48), (0, 40)][r]
            cuts = sorted(set(cuts))
            for y in range(y1, y2):
                for x in range(64):
                    k = sum(1 for c in cuts if x >= c)
                    joint = y == y1 or x in cuts
                    c = shade(STONE, 1 + (_h(s, r, k) - 0.5) * 0.18 + rnd.uniform(-0.04, 0.04))
                    im.set(x, y, shade(c, 0.6) if joint else c)
        for _ in range(4):
            blot(im, rnd.randrange(64), rnd.randrange(64), rnd.randrange(5, 12), (90, 84, 70), 0.18, wrap=True)
    elif style == "setts":                                      # granite setts
        for y in range(64):
            r = y // 8
            off = 8 if r % 2 else 0
            for x in range(64):
                joint = y % 8 == 7 or (x + off) % 16 == 15
                c = shade((126, 124, 120), 1 + (_h(s, r, (x + off) // 16 % 4) - 0.5) * 0.22 + rnd.uniform(-0.07, 0.07))
                im.set(x, y, (56, 54, 50) if joint else c)
    elif style in ("boards", "planks"):                         # floorboards (or a stage's planks)
        base = (136, 104, 70) if style == "boards" else (120, 96, 66)
        for x in range(64):
            pl = x // 8
            cut = int(_h(s, pl) * 64)
            c = shade(base, 1 + (_h(s, pl, 1) - 0.5) * 0.16)
            for y in range(64):
                if x % 8 == 7:
                    im.set(x, y, shade(c, 0.5))
                elif y == cut:
                    im.set(x, y, shade(c, 0.6))
                else:
                    im.set(x, y, shade(c, 1 + 0.05 * math.sin(y * 0.4 + pl) + rnd.uniform(-0.03, 0.03)))
            for dy in (-3, 3):
                im.set(x - x % 8 + 3, (cut + dy) % 64, (50, 44, 38))
    elif style == "brickpave":                                  # brick paviors, buff and worn
        brick(im, 0, 64, cols=((172, 150, 112), (160, 140, 106), (150, 128, 96)), mortar=(110, 102, 88), seed=s)
    elif style == "firefloor":                                  # the kiln's floor: firebrick, ash in the joints
        brick(im, 0, 64, cols=(FIRE, shade(FIRE, 0.9), (180, 156, 112)), mortar=(120, 116, 108), seed=s)
        for _ in range(5):
            blot(im, rnd.randrange(64), rnd.randrange(64), rnd.randrange(6, 14), (70, 66, 60), 0.25, wrap=True)
    elif style == "quarry":                                     # quarry tiles, buff and black
        for y in range(64):
            for x in range(64):
                q = ((x // 16) + (y // 16)) % 2
                joint = x % 16 == 15 or y % 16 == 15
                c = (172, 146, 104) if q else (44, 42, 40)
                im.set(x, y, (120, 112, 98) if joint else shade(c, 1 + rnd.uniform(-0.05, 0.05)))
    elif style in ("tread", "chequer"):                         # iron chequer plate
        for y in range(64):
            for x in range(64):
                d = (abs((x % 8) - 3.5) + abs((y % 8) - 3.5))
                im.set(x, y, shade((70, 70, 72), 1.35 if d < 1.6 and (x // 8 + y // 8) % 2 else 1 + rnd.uniform(-0.04, 0.04)))
        if style == "tread":
            for x in range(64):
                im.set(x, 0, (36, 36, 38))
    elif style in ("truss", "trusssoot", "rooflight"):          # roof boarding, a tie beam, a roof light's glass
        dark = style == "trusssoot"
        for y in range(64):
            for x in range(64):
                c = (104, 82, 58) if not dark else (60, 52, 44)
                im.set(x, y, shade(c, 0.6 if y % 7 == 0 else 1 + 0.05 * math.sin(x * 0.3 + y) + rnd.uniform(-0.03, 0.03)))
        if style == "rooflight" or style == "truss":
            g0 = 30 if style == "truss" else 4
            g1 = 58 if style == "truss" else 60
            for y in range(g0, g1):
                for x in range(64):
                    bar = x % 16 in (0, 1) or y in (g0, g1 - 1)
                    im.set(x, y, (60, 58, 54) if bar else shade((206, 208, 200), 1 + rnd.uniform(-0.03, 0.03)))
        if style != "rooflight":
            beam(im, 0, 9, (80, 60, 40) if not dark else (44, 38, 32), seed=s)
            rivets(im, 4, step=32, x0=16)
        soot(im, 0, 64, 0.25 if dark else 0.0, 0.25 if dark else 0.0, seed=s)
    elif style == "boarded":                                    # a boarded ceiling, distempered
        for y in range(64):
            for x in range(64):
                im.set(x, y, shade((206, 196, 168), 0.7 if y % 8 == 0 else 1 + rnd.uniform(-0.025, 0.025)))
        blot(im, rnd.randrange(64), rnd.randrange(64), 12, (160, 140, 100), 0.18, wrap=True)
    elif style in ("vault", "vaultlamp"):                       # a brick vault, whitewashed (and a caged lamp)
        brick(im, 0, 64, seed=s)
        wash(im, 0, 64, f=0.68, seed=s, flakes=4)
        soot(im, 0, 64, 0.12, 0.12, seed=s)
        if style == "vaultlamp":
            im.disc(31.5, 31.5, 9, (40, 40, 40))
            im.disc(31.5, 31.5, 7, (255, 244, 206))
            for k in range(-9, 10, 6):
                im.rect(31 + k, 22, 32 + k, 41, (40, 40, 40))
    elif style == "soil":                                       # a bed's earth
        for y in range(64):
            for x in range(64):
                im.set(x, y, shade((92, 72, 52), 1 + rnd.uniform(-0.12, 0.1)))
    elif style in ("deal", "desktop", "sacktop"):               # tops: scrubbed deal, a desk's leather and ink, sacks
        if style == "deal":
            for y in range(64):
                for x in range(64):
                    im.set(x, y, shade(DEAL, 0.72 if y % 16 == 15 else 1 + 0.04 * math.sin(x * 0.25 + y // 16) + rnd.uniform(-0.03, 0.03)))
        elif style == "desktop":
            for y in range(64):
                for x in range(64):
                    im.set(x, y, shade((70, 54, 40), 1 + rnd.uniform(-0.04, 0.04)))
            im.frame(3, 3, 61, 61, (54, 44, 36), 3)
            im.disc(48, 14, 3, (30, 30, 34))
        else:
            for y in range(64):
                for x in range(64):
                    q = ((x // 32) + (y // 32)) % 2
                    e = min(x % 32, 31 - x % 32, y % 32, 31 - y % 32)
                    im.set(x, y, shade((164, 140, 98), (0.7 + 0.3 * min(1, e / 5)) * (0.94 if (x + y) % 3 == 0 else 1) * (1.05 if q else 0.97)))
    else:
        raise SystemExit(f"look 1 (Goods Shed): no flat style {style!r}")
    im.noise(2, s)
    return im


# === name plates and pictures ==============================================================================
def plate(im, words, cx, y):
    """A cast-iron plate: black, a cream rim inside its edge, cream letters."""
    tw = len(words) * 6 - 1
    x0 = cx - tw // 2
    im.rect(x0 - 5, y - 1, x0 + tw + 5, y + 13, PLATE_GROUND)
    im.frame(x0 - 3, y + 1, x0 + tw + 3, y + 11, shade(PLATE_INK, 0.8), 1)
    text(im, words, x0, y + 4, PLATE_INK, 1)


def enamel(im, x1, y1, x2, y2, lines, ground=(232, 228, 214), ink=(26, 24, 22), sc=1):
    """An enamel plate with lines of words, centred."""
    im.rect(x1, y1, x2, y2, ground)
    im.frame(x1, y1, x2, y2, shade(ink, 1.2), 1)
    im.frame(x1 + 2, y1 + 2, x2 - 2, y2 - 2, ink, 1)
    for x, y in ((x1 + 1, y1 + 1), (x2 - 2, y1 + 1), (x1 + 1, y2 - 2), (x2 - 2, y2 - 2)):
        im.set(x, y, (80, 80, 80))
    lh = 6 * sc + 2
    y = (y1 + y2) // 2 - len(lines) * lh // 2 + 1
    for ln in lines:
        text(im, ln, (x1 + x2) // 2 - (len(ln) * 6 * sc - sc) // 2, y, ink, sc)
        y += lh


def chips(im, rnd, x1, y1, x2, y2, n=4):
    for _ in range(n):
        x, y = rnd.randrange(x1, x2), rnd.randrange(y1, y2)
        im.disc(x, y, rnd.uniform(0.6, 1.4), (40, 40, 46))


def picture(pid, bg):
    im = bg
    h, w = im.h, im.w
    rnd = random.Random(sum(ord(c) for c in pid))
    eye = max(64, h - 72)                                       # about eye height, from the floor (low rooms: lower)
    if pid == "stand_clear":                                    # an enamel plate by the hopper's chute
        enamel(im, 6, eye - 22, 58, eye + 18, ["STAND", "CLEAR", "OF THE", "CHUTE"])
        chips(im, rnd, 7, eye - 21, 57, eye + 17)
    elif pid == "tariff":                                       # the receiving shed's board of hours
        x1, y1, x2, y2 = 10, eye - 46, w - 10, eye + 18
        im.rect(x1, y1, x2, y2, (34, 32, 30))
        im.frame(x1, y1, x2, y2, OAK, 3)
        for k, ln in enumerate(("GOODS RECEIVED", "7 AM TO 5 PM", "NO PARCELS", "AFTER 4 PM")):
            text(im, ln, w // 2 - (len(ln) * 6 - 1) // 2, y1 + 8 + k * 13, (222, 214, 186) if k != 2 else (200, 190, 150), 1)
    elif pid == "chains":                                       # hooks and chains on a rail
        beam(im, eye - 70, eye - 64, OAK)
        for x0, ln in ((14, 70), (34, 52), (50, 84)):
            im.rect(x0 - 2, eye - 64, x0 + 3, eye - 60, IRON)
            for k in range(0, ln, 5):
                y = eye - 60 + k
                if (k // 5) % 2:
                    im.rect(x0, y, x0 + 1, y + 5, (70, 70, 72))
                else:
                    im.frame(x0 - 1, y, x0 + 2, y + 5, (64, 64, 66), 1)
            y = eye - 60 + ln
            im.rect(x0 - 1, y, x0 + 2, y + 6, (60, 60, 62))     # the hook
            im.rect(x0 + 2, y + 4, x0 + 5, y + 6, (60, 60, 62))
            im.rect(x0 + 4, y + 1, x0 + 5, y + 5, (60, 60, 62))
    elif pid == "danger":                                       # a notice by the press
        enamel(im, 12, eye - 30, w - 12, eye + 14, ["DANGER", "MIND YOUR HANDS", "AT THE PRESS"], ground=(226, 220, 200))
        chips(im, rnd, 13, eye - 29, w - 13, eye + 13, 6)
    elif pid == "fireirons":                                    # rakes, a slice and shovels for the kiln
        beam(im, eye - 92, eye - 86, OAK)
        for k, x0 in enumerate(range(14, w - 8, 20)):
            im.rect(x0 - 2, eye - 88, x0 + 2, eye - 84, IRON)
            im.rect(x0, eye - 84, x0 + 2, eye + 30, (60, 58, 56))
            if k % 3 == 0:                                      # a rake
                im.rect(x0 - 6, eye + 30, x0 + 8, eye + 33, (50, 48, 46))
                for t in range(-6, 8, 3):
                    im.rect(x0 + t, eye + 33, x0 + t + 1, eye + 38, (50, 48, 46))
            elif k % 3 == 1:                                    # a shovel
                im.rect(x0 - 5, eye + 30, x0 + 7, eye + 44, (78, 76, 74))
                im.frame(x0 - 5, eye + 30, x0 + 7, eye + 44, (46, 44, 42), 1)
            else:                                               # a slice
                im.rect(x0 - 2, eye + 30, x0 + 4, eye + 48, (70, 68, 66))
        soot(im, eye - 100, eye + 50, 0.15, 0.15)
    elif pid == "pyrometer":                                    # the kiln's pyrometer and its damper's chain
        cx, cy = 40, eye - 20
        im.rect(cx - 22, cy - 22, cx + 22, cy + 30, OAK)
        im.disc(cx, cy, 18, BRASS)
        im.disc(cx, cy, 15, (232, 226, 206))
        for k in range(9):
            a = -2.3 + k * 4.6 / 8
            im.set(int(cx + 12 * math.sin(a)), int(cy - 12 * math.cos(a)), (30, 28, 26))
        for d in range(13):
            im.set(int(cx + d * math.sin(0.9)), int(cy - d * math.cos(0.9)), (30, 28, 26))
        text(im, "PYROMETER", cx - 26, cy + 22, PLATE_INK, 1)
        for k in range(0, 120, 5):                              # the damper's chain, a weight
            y = eye - 110 + k
            if (k // 5) % 2:
                im.rect(96, y, 97, y + 5, (70, 70, 72))
            else:
                im.frame(95, y, 98, y + 5, (64, 64, 66), 1)
        im.rect(90, eye + 10, 103, eye + 26, IRON)
        soot(im, 0, h // 2, 0.3, 0.0)
    elif pid == "pigeonholes":                                  # a rack of pigeonholes, papers in them
        x1, y1, x2, y2 = 8, eye - 70, w - 8, eye + 6
        im.rect(x1, y1, x2, y2, OAK)
        for y in range(y1 + 4, y2 - 4, 12):
            for x in range(x1 + 4, x2 - 4, 14):
                im.rect(x, y, x + 12, y + 10, (36, 28, 20))
                if rnd.random() < 0.7:
                    im.rect(x + 1, y + 3 + rnd.randrange(3), x + 11, y + 10, rnd.choice(((222, 214, 190), (206, 196, 168), (186, 174, 140))))
        im.frame(x1, y1, x2, y2, shade(OAK, 0.6), 2)
        im.rect(x1 + 4, y2 - 1, x2 - 4, y2 + 3, shade(OAK, 1.2))
    elif pid == "scale":                                        # a platform weighing machine's column and dial
        cx = w // 2
        im.rect(cx - 6, eye - 30, cx + 6, h - 6, IRON)
        im.rect(cx - 30, h - 10, cx + 30, h - 2, (60, 60, 62))
        im.disc(cx, eye - 44, 24, IRON)
        im.disc(cx, eye - 44, 21, (232, 228, 212))
        for k in range(10):
            a = -2.4 + k * 4.8 / 9
            im.rect(int(cx + 17 * math.sin(a)), int(eye - 44 - 17 * math.cos(a)), int(cx + 17 * math.sin(a)) + 1,
                    int(eye - 44 - 17 * math.cos(a)) + 2, (30, 28, 26))
        for d in range(15):
            im.set(int(cx + d * math.sin(-1.6)), int(eye - 44 - d * math.cos(-1.6)), (30, 28, 26))
        text(im, "AVERY", cx - 14, eye - 36, (30, 28, 26), 1)
        enamel(im, cx - 30, eye - 10, cx + 30, eye + 6, ["10 CWT"])
    elif pid == "bay105":                                       # the bay's number, as on the dispatcher's board
        enamel(im, 8, eye - 40, 56, eye - 8, ["105"], ground=(28, 27, 26), ink=(232, 228, 214), sc=2)
        text(im, "BAY", 23, eye - 2, (40, 38, 34), 1)
    elif pid == "coats":                                        # coats and a cap on hooks
        beam(im, eye - 76, eye - 70, OAK)
        for k, (x0, c) in enumerate(((12, (60, 52, 44)), (36, (88, 76, 58)))):
            im.rect(x0 + 6, eye - 72, x0 + 9, eye - 66, BRASS)
            for y in range(eye - 66, eye + 34):
                ww = 9 + min(6, (y - (eye - 66)) // 5)
                im.rect(x0 + 8 - ww, y, x0 + 8 + ww, y + 1, shade(c, 1 + 0.06 * math.sin(y * 0.5 + k)))
            im.rect(x0 + 7, eye - 66, x0 + 9, eye + 20, shade(c, 0.6))
        im.rect(46, eye - 82, 60, eye - 76, (40, 38, 36))       # a cap
    elif pid == "teaboard":                                     # the mess room's board and its urn
        beam(im, eye - 6, eye, OAK)                             # the urn's shelf, behind the board
        im.rect(8, eye - 56, 76, eye + 8, (36, 38, 36))
        im.frame(8, eye - 56, 76, eye + 8, OAK, 3)
        for k, ln in enumerate(("TEA  1D", "BREAD  1D", "DRIPPING", "CAKE  2D")):
            text(im, ln, 14, eye - 48 + k * 13, (214, 212, 200), 1)
        cx = 102
        for y in range(eye - 48, eye - 6):
            ww = 13 if y > eye - 44 else 9
            for x in range(cx - ww, cx + ww):
                im.set(x, y, shade((176, 174, 166), 0.75 + 0.4 * math.cos((x - cx) / ww * 1.4)))
        im.rect(cx - 6, eye - 52, cx + 6, eye - 48, (120, 118, 112))
        im.rect(cx - 2, eye - 18, cx + 2, eye - 12, BRASS)      # its tap
        im.rect(cx + 2, eye - 14, cx + 6, eye - 12, BRASS)
    elif pid == "station_clock":                                # a clock in a case, at a quarter to; the office's plate
        cx, cy = w // 2, eye - 50
        im.rect(cx - 26, cy - 26, cx + 26, cy + 30, OAK)
        im.disc(cx, cy, 22, BRASS)
        im.disc(cx, cy, 20, (236, 232, 216))
        for k in range(12):
            a = k * math.pi / 6
            im.rect(int(cx + 17 * math.sin(a)), int(cy - 17 * math.cos(a)), int(cx + 17 * math.sin(a)) + 1,
                    int(cy - 17 * math.cos(a)) + 2, (30, 28, 26))
        for d in range(16):
            im.set(cx - d, cy, (24, 22, 20))
            im.set(cx - d, cy + 1, (24, 22, 20))
        for d in range(11):
            im.set(int(cx - d * 0.13), cy - d, (24, 22, 20))
            im.set(int(cx - d * 0.13) + 1, cy - d, (24, 22, 20))
        im.disc(cx, cy, 2, (24, 22, 20))
        plate(im, "GOODS OFFICE", cx, cy + 40)
    elif pid == "goods_doors":                                  # the street doors: boarded double doors, strap hinges
        x1, x2, top = 8, w - 8, h - 140
        for x in range(x1, x2):
            for y in range(top, h):
                f = 0.55 if (x - x1) % 8 == 0 else 1 + 0.04 * math.sin(y * 0.1 + x)
                im.set(x, y, shade((96, 72, 48), f))
        im.rect(w // 2 - 1, top, w // 2 + 1, h, (30, 24, 18))
        im.frame(x1 - 4, top - 4, x2 + 4, h, STONE, 4)
        for y in (top + 20, h - 30):
            for xa, xb in ((x1, w // 2 - 6), (w // 2 + 6, x2)):
                im.rect(xa, y, xb, y + 4, IRON)
        im.rect(w // 2 - 10, top + 70, w // 2 + 10, top + 74, IRON)   # the bar
    elif pid == "staffonly":                                    # an enamel plate: black on cream
        enamel(im, 14, eye - 30, w - 14, eye + 6, ["STAFF ONLY", "BY ORDER"])
        chips(im, rnd, 15, eye - 29, w - 15, eye + 5, 5)
    elif pid == "lamps":                                        # hand lamps on hooks
        beam(im, eye - 60, eye - 54, OAK)
        for x0 in (10, 30, 50) if w == 64 else range(10, w - 10, 20):
            im.rect(x0 + 1, eye - 54, x0 + 3, eye - 48, IRON)
            im.rect(x0 - 4, eye - 48, x0 + 8, eye - 30, (52, 50, 48))
            im.rect(x0 - 2, eye - 45, x0 + 6, eye - 34, (210, 196, 150))
            im.rect(x0 - 5, eye - 30, x0 + 9, eye - 27, (40, 38, 36))
    elif pid == "notices":                                      # a notice board: sheets pinned to it
        x1, y1, x2, y2 = 8, eye - 60, w - 8, eye + 4
        im.rect(x1, y1, x2, y2, (120, 96, 64))
        im.frame(x1, y1, x2, y2, OAK, 3)
        for k in range(6):
            x, y = x1 + 6 + (k % 3) * ((x2 - x1 - 12) // 3), y1 + 6 + (k // 3) * 28
            im.rect(x, y, x + (x2 - x1 - 12) // 3 - 4, y + 24, (226 - k * 4, 220 - k * 4, 198 - k * 6))
            for ly in range(y + 6, y + 22, 4):
                im.rect(x + 3, ly, x + (x2 - x1 - 12) // 3 - 8, ly + 1, (150, 146, 136))
            im.disc(x + 10, y + 2, 1, (60, 60, 60))
    elif pid == "buckets":                                      # sand buckets on a rail (black: no red on these walls)
        beam(im, eye - 30, eye - 24, OAK)
        for x0 in range(8, w - 12, 18):
            im.rect(x0, eye - 24, x0 + 14, eye - 6, (36, 36, 38))
            im.rect(x0, eye - 24, x0 + 14, eye - 22, (70, 70, 72))
            text(im, "S", x0 + 5, eye - 18, (220, 214, 190), 1)
    elif pid == "drawings":                                     # the drawing office: a plan pinned up (a building's outline, no numbers)
        x1, y1, x2, y2 = 8, eye - 60, w - 8, eye + 6
        im.rect(x1, y1, x2, y2, (224, 222, 210))
        im.frame(x1, y1, x2, y2, (120, 116, 104), 1)
        for y in range(y1 + 8, y2 - 8, 14):
            im.rect(x1 + 8, y, x2 - 8, y + 1, (60, 60, 70))
        for x in range(x1 + 8, x2 - 6, 22):
            im.rect(x, y1 + 8, x + 1, y2 - 8, (60, 60, 70))
    else:
        raise SystemExit(f"look 1 (Goods Shed): no picture {pid!r}")
    return im


# === the places ===========================================================================================
def _p(wall, floor, ceil, **more):
    return dict(wall=wall, floor=floor, ceil=ceil, **more)


SHED_SIDES = dict(B4="bench", B6="bench", B9="bench")
DEFAULT = dict(
    sides=dict(DS="desk", US="counter", B4="bench", B6="bench", B9="bench", TS="table", GF="counter", SK="ledgers",
               TK="machine", PS="stage", PI="pier", MC="machine", SR="stepstone"),
    tops=dict(DT="desktop", UT="deal", BT="deal", TT="deal", PT="planks", GT="boards"),
    step="stepstone",
    pics=dict(WS="stand_clear", GA="pyrometer", CI="pigeonholes", CT="coats", MN="teaboard", NB="station_clock",
              SD="goods_doors", ST="goods_doors", MO="notices", FD="notices", BB="notices", CB="pigeonholes",
              CP="notices"),
)
PLACES = {
    # MAP17
    "hall": _p("shed", "block", "truss"),
    "store": _p("low", "boards", "boarded"),
    "press": _p("soot", "flags", "trusssoot", step="stepstone"),
    "kiln": _p("fire", "firefloor", "vault"),
    "label": _p("match", "boards", "boarded"),
    "wing": _p("bank", "flags", "truss", sides=dict(B6="sacks"), tops=dict(BT="sacktop")),
    "closet": _p("low", "boards", "boarded"),
    "way": _p("low", "flags", "boarded"),
    # MAP18: the yard
    "yard": _p("yardwall", "setts", "boarded", sides=dict(PS="stage"), tops=dict(PT="planks")),
    "hut": _p("match", "boards", "boarded"),
    "hutarchive": _p("match", "boards", "boarded", sides=dict(SK="ledgers")),
    "court": _p("yardwall", "setts", "boarded", flats=dict(FL="flags"), sides=dict(TS="kerb"), tops=dict(TT="soil")),
    "tower": _p("tower", "setts", "boarded", over="towerclock"),
    # the halls
    "regulator": _p("cabin", "boards", "boarded"),
    "delay": _p("shed", "flags", "truss", rug="lane", lite="rooflight"),
    "stairhall": _p("stair", "flags", "boarded", step="ironstep"),
    "foot": _p("stair", "chequer", "truss", step="ironstep"),
    "flight": _p("stair", "tread", "truss", step="ironstep"),
    "head": _p("stair", "chequer", "truss", step="ironstep"),
    "rotunda": _p("round", "flags", "truss"),
    # the ways
    "porch": _p("corridor", "flags", "boarded"),
    "entrance": _p("glazed", "flags", "boarded"),
    "cloak": _p("match", "boards", "boarded"),
    "eastway": _p("corridor", "flags", "boarded"),
    "ncorr": _p("corridor", "flags", "boarded"),
    "spine": _p("corridor", "boards", "boarded"),
    "courtway": _p("corridor", "flags", "boarded"),
    "rotside": _p("corridor", "flags", "boarded"),
    **{f"stretch{i}": _p("corridor", "flags", "boarded") for i in range(5)},
    "liftway": _p("corridor", "flags", "boarded"),
    "rotway5792": _p("corridor", "flags", "boarded"),
    "rotway6144": _p("corridor", "flags", "boarded"),
    "gallery": _p("corridor", "boards", "boarded"),
    "hexwest": _p("corridor", "boards", "boarded"),
    "hexeast": _p("corridor", "boards", "boarded"),
    "car": _p("cage", "tread", "boarded"),
    # the upper rooms
    "nosize": _p("office", "boards", "boarded"),
    "drawing": _p("office", "boards", "boarded", sides=dict(B4="planchest"), tops=dict(BT="deal")),
    "workshop": _p("shed", "block", "truss", sides=dict(TK="machine")),
    **{f"office{k}": _p("office", "boards", "boarded") for k in range(4)},
    "archive": _p("office", "boards", "boarded", sides=dict(SK="ledgers")),
    "timekeepers": _p("office", "boards", "boarded"),
    "hex": _p("office", "boards", "boarded"),
    "square": _p("office", "boards", "boarded"),
    "orange": _p("low", "block", "boarded"),
    # the canteen
    "canteen": _p("mess", "quarry", "boarded", sides=dict(DS="counter"), tops=dict(DT="deal")),
    "kitchen": _p("mess", "quarry", "boarded", sides=dict(TK="range")),
    "steps": _p("cellar", "flags", "vault", step="stepstone"),
    # the basement
    "cellar": _p("cellar", "brickpave", "vault", sides=dict(TK=("casks", 192))),
    "stores": _p("cellar", "flags", "vault", sides=dict(SK=("shelves", 192))),
    "mid": _p("cellar", "flags", "vault"),
    "boiler": _p("boilerwall", "brickpave", "vault", flats=dict(KQ="vaultlamp"), sides=dict(TK=("boiler", 224))),
    "cache": _p("cellar", "flags", "vault"),
    "sstore": _p("cellar", "flags", "vault"),
}
HANG = {
    "MAP17": [
        ((192, 0), (320, 0), "tariff", "hall"),                 # the hall's south wall, behind the start
        ((448, 0), (512, 0), "chains", "hall"),
        ((1088, 0), (1216, 0), "danger", "press"),              # the press hall's south wall
        ((1152, -448), (1280, -448), "fireirons", "kiln"),      # the kiln's south wall
        ((1152, 960), (1280, 960), "pigeonholes", "label"),     # labelling's north wall
        ((1920, -448), (2048, -448), "scale", "wing"),          # the wing's south wall
        ((1728, -64), (1728, 0), "bay105", "wing"),             # beside the bay (105 on the dispatcher's board)
    ],
    "MAP18": [                                                  # each in the middle of a plain wall (tools/look17.py: places)
        ((1024, 0), (1152, 0), "tariff", "yard"),               # the yard's south wall
        ((3584, 256), (3712, 256), "notices", "entrance"),      # the booking hall's south wall
        ((128, 2048), (256, 2048), "lamps", "regulator"),       # the signal cabin's north wall: hand lamps
        ((1024, 1280), (1152, 1280), "buckets", "delay"),       # the long shed's south wall: sand buckets
        ((1152, 2288), (1280, 2288), "lamps", "ncorr"),         # the north corridor
        ((1024, 2688), (1152, 2688), "drawings", "drawing"),    # the drawing office's south wall
        ((2432, 2688), (2496, 2688), "chains", "workshop"),     # the workshop's south wall
        ((5824, 320), (5952, 320), "staffonly", "canteen"),     # the mess room's south wall
        ((7232, 2592), (7360, 2592), "fireirons", "boiler"),    # the boiler room's north wall
    ],
}
