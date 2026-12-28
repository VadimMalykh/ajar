"""MAP34's look 2, "the animal house" (PLAN.md, "Look: MAP34 (started 2026-12-27)"): the wing as the Institute's keepers ran
it: feed trolleys and trays, catch poles on their hooks, cards at the cages, hose reels and drains, a pen of clawed steel under
the walkways; NOW the same things rusted, the cards yellow and some fallen, old straw. What a look's module holds is said at the
head of gfx_look34_1.py. No red, green, blue, yellow or pink on anything (they are doors' colours): galvanised steel, black iron,
brass, wood, sacking, cream enamel with brown letters. What stands on a floor and is not solid goes 15 out of its wall at most:
nobody's middle comes nearer than 16. After gfx_bench.py's catch pole, gfx_spec23.py's cards, gfx_look25.py's jars."""
import math

from gfx import Img
from gfx_look28 import cloud, mix, mul, rnd, soft, vn
from gfx_look34 import (BLACK, BRASS, CREAM, DUST, IRON, RUST, RUST_D, STEEL, WHITE, Mesh, aged, board, bone_mat, lens, metal, plain,
                        riveted, text_w, whole, wood, write)

NAME = "the animal house"
MODELS, REPLACE = {}, {}
GALV = (150, 156, 156)
ENAMEL, BROWN = (226, 218, 194), (66, 44, 28)
SACK = (166, 138, 96)
GRAIN = (206, 168, 98)
RUBBER = (40, 38, 38)
OAK = (112, 80, 50)


def body(name, how=""):
    def f(fn):
        MODELS[name] = (fn, how)
        return fn
    return f


def both(name):
    """A body at both times: `name` NOW, `name`T THEN; the function is handed now."""
    def f(fn):
        MODELS[name] = (lambda: fn(True), "")
        MODELS[name + "T"] = (lambda: fn(False), "")
        return fn
    return f


def paper(now):
    return (204, 184, 134) if now else (230, 220, 188)


def card(m, x, y1, z1, y2, z2, lines, now, k=6, turn=None):
    """A card's face at x (thin), its words brown-black; forty years yellow it."""
    m.box(x, y1, z1, x + 0.35, y2, z2, {"f": board(lines, paper(now), (44, 34, 26), mul(paper(now), 0.8), now, 1.2, 0.03),
                                        "*": plain(mul(paper(now), 0.85))}, faces="flrt", edge=False, k=k, turn=turn)


# --- plates: cream enamel, brown letters, sized to their walls -------------------------------------------------------------
def plate(name, w, h, lines, base=ENAMEL, ink=BROWN, now=True, k=4):
    def f():
        m = Mesh(min(k, 500 / w), now)
        m.box(0, -w / 2, 0, 1.2, w / 2, h, {"f": board(lines, base, ink, now=now, worn=0.06), "*": metal(mul(base, 0.7), now)}, faces="flrtd", edge=False)
        return m
    MODELS[name] = (f, "")


plate("p_feed", 40, 26, (("FEED", 7), ("KEEP OPEN", 4.4)))
plate("p_feedT", 40, 26, (("FEED", 7), ("KEEP OPEN", 4.4)), now=False)
plate("p_shutter1", 88, 14, (("BLAST SHUTTER 1", 6),))
plate("p_shutter2", 88, 14, (("BLAST SHUTTER 2", 6),))
plate("p_pen", 74, 26, (("THE PEN", 9), ("DEEP PIT", 6)))
plate("p_house", 196, 26, (("ANIMAL HOUSE >", 14),))
plate("p_only", 104, 34, (("KEEPERS", 10), ("ONLY", 10)))
plate("p_cages", 180, 26, (("LARGE CAGES >", 14),))
plate("p_out", 118, 26, (("< WAY OUT", 14),))
plate("p_leave", 150, 20, (("LEAVE ARMS HERE", 10),))
plate("p_collect", 160, 22, (("COLLECT ARMS HERE", 10),))
plate("p_boots", 40, 10, (("BOOTS", 5),), k=5)


# --- the lamp: an enamelled dish on a bent arm ------------------------------------------------------------------------------
@body("lamp")
def lamp_():
    m = Mesh(2, True, 0.3)
    ir = metal(IRON, True, 0.5)
    m.box(0, -4, -6, 1.6, 4, 8, ir)
    m.path([(1, 0, 4), (10, 0, 9), (16, 0, 6)], 0.9, ir, n=7)
    m.tube((16, 0, 7), (16, 0, 3), 2.6, ir, n=9)
    m.tube((16, 0, 4), (16, 0, -2), 3, metal(CREAM, True, 0.35), r2=10, n=16, caps=False)
    return m


@body("bulb", "bright")
def bulb():
    m = Mesh(3)
    m.disc((16, 0, -1.6), (0, 0, -1), 9, lens((255, 222, 150)), n=16, shade=1.2)
    m.ball((16, 0, -2.4), 3, plain((255, 250, 226), 0.02))
    return m


# --- the feed trolley: 74 long, 26 deep, by its wall (x 1..27); three trays above, two pails below ----------------------------
def tray(m, x1, y1, z, x2, y2, now, full):
    """An enamelled tray 3.4 high with a lip, what is left of the feed in it."""
    e = metal(CREAM, now, 0.35, 0.03)
    m.box(x1, y1, z, x2, y2, z + 0.7, e)
    for a, b, c, d in ((x1, y1, x2, y1 + 0.9), (x1, y2 - 0.9, x2, y2), (x1, y1 + 0.9, x1 + 0.9, y2 - 0.9), (x2 - 0.9, y1 + 0.9, x2, y2 - 0.9)):
        m.box(a, b, z + 0.7, c, d, z + 3.4, {"t": plain((58, 60, 66)), "*": e})
    if full:
        c = mix(GRAIN, (96, 82, 60), 0.6) if now else GRAIN

        def meal(u, v, w, h, s):
            return mul(c, 0.7 + 0.5 * rnd(u * 2, v * 2, s) + 0.2 * cloud(u, v, 5, s))
        n = 6
        m.sheet(lambda a, b: (x1 + 1 + (x2 - x1 - 2) * b, y1 + 1 + (y2 - y1 - 2) * a, z + 0.8 + full * (math.sin(math.pi * a) * math.sin(math.pi * b)) ** 0.6 if 0 < a < 1 and 0 < b < 1 else z + 0.8),
                n, n, y2 - y1, x2 - x1, meal, edge=False, n=(0, 0, 1))


def pail(m, x, y, z, now, r=6.4, h=11.5):
    g = metal(GALV, now, 0.7)
    m.tube((x, y, z), (x, y, z + h), r * 0.76, g, r2=r, n=14, caps=False)
    m.disc((x, y, z + 0.4), (0, 0, 1), r * 0.76, g, n=14)
    m.disc((x, y, z + h * 0.62), (0, 0, 1), r * 0.9, plain((70, 56, 40), 0.35), n=14)
    for q in (0.12, 0.97):
        m.tube((x, y, z + h * q - 0.5), (x, y, z + h * q + 0.5), r * (0.76 + 0.24 * q) + 0.35, g, n=14, caps=False)
    m.path([(x, y + r * math.cos(t), z + h - 1 - 4.4 * math.sin(t)) for t in (math.pi * i / 8 for i in range(9))], 0.38, metal(IRON, now), n=5)


@body("trolley")
def trolley():
    m = Mesh(2, True, 0.4)
    fr, dk = metal(GALV, True, 0.7), metal(IRON, True, 0.7)
    for x in (3, 25):
        for y in (-34, 34):
            m.tube((x, y, 6), (x, y, 31), 1.1, fr, n=8)
            m.tube((x, y, 7.5), (x, y, 5), 1.7, dk, n=8)
            m.box(x - 1.9, y - 1.6, 3, x + 1.9, y + 1.6, 6, dk, faces="fblr")
            m.tube((x - 1.0, y + 1, 3.2), (x + 1.0, y + 1, 3.2), 3.2, plain(RUBBER), n=14, capmat=metal(GALV, True, 0.8))
    for z in (10, 31):
        m.box(1.6, -36, z, 26.4, 36, z + 1.4, metal(GALV, True, 0.6))
        for y in (-36, 35.2):
            m.box(1.6, y, z + 1.4, 26.4, y + 0.8, z + 3, fr)
        m.box(1.6, -35.2, z + 1.4, 2.4, 35.2, z + 3, fr)
        m.box(25.6, -35.2, z + 1.4, 26.4, 35.2, z + 3, fr)
    m.path([(4, 36, 29), (4, 42, 37), (24, 42, 37), (24, 36, 29)], 1.0, fr, n=8)                      # what it is pushed by
    m.tube((8, 42, 37), (20, 42, 37), 1.5, plain(RUBBER), n=9)
    for i, full in enumerate((2.6, 0, 3.4)):
        tray(m, 4.5, -33 + 22.6 * i, 32.5, 23.5, -13 + 22.6 * i, True, full)
    m.box(12, -3, 33.4, 13.6, 7, 34.2, metal(STEEL, True, 0.6))                                       # a scoop in the empty one
    m.tube((13, -8, 35), (13, -2, 34.6), 2.7, metal(STEEL, True, 0.6), n=10)
    pail(m, 14, -22, 11.4, True)
    pail(m, 14, -5, 11.4, True)
    m.ball((14, 19, 17), 10, sacking(True), n=12, m=8, squash=(0.95, 1.35, 0.62))                     # a sack lying
    m.tube((14, 31, 17.6), (14, 35, 19), 2.0, sacking(True), r2=3.6, n=9)
    card(m, 26.5, -14, 24, 14, 31, (("CAGES 1 AND 2", 2.0),), True, k=8)
    return m


def sacking(now, words=None):
    base = mix(SACK, (128, 116, 94), 0.45) if now else SACK

    def f(u, v, w, h, s):
        k = 0.86 + 0.16 * ((int(u * 2) + int(v * 2)) % 2) + 0.22 * cloud(u, v, 7, s) - 0.05
        c = mul(base, k)
        if vn(u, v, 1.2, 9, s + 4) > 0.8:
            c = mul(c, 0.82)
        return mix(c, DUST, 0.25 * vn(u, v, 8, 6, s)) if now else c
    return f


# --- the catch pole: 104 long on two hooks, along its wall --------------------------------------------------------------------
@body("pole")
def pole():
    m = Mesh(3, True, 0.2)
    X = 4.6
    ir = metal(IRON, True, 0.6)
    for y in (-30, 16):
        m.box(0, y - 2.4, -4, 1, y + 2.4, 8, ir)
        m.path([(0.8, y, 2), (2.6, y, -2.2), (5.2, y, -3), (7.2, y, -1.6), (7.6, y, 1.6)], 0.8, ir, n=6)
    m.tube((X, -50, 0), (X, 30, 0), 1.5, metal(GALV, True, 0.75), n=10)
    for a, b in ((-50, -36), (-14, 0)):                                              # its two grips
        m.tube((X, a, 0), (X, b, 0), 2.1, plain(RUBBER, 0.15), n=10)
        for i in range(int((b - a) // 2.4)):
            m.tube((X, a + 1 + 2.4 * i, 0), (X, a + 2 + 2.4 * i, 0), 2.45, plain(BLACK), n=10)
    m.tube((X, 29, 0), (X, 33, 0), 2.1, metal(mix(BRASS, RUST_D, 0.35), True, 0.4), n=10)              # the mouth of the noose
    loop = [(X + 0.5 * math.sin(2 * t), 43.5 - 10.5 * math.cos(t), -1.6 * (1 - math.cos(t)) + 9 * math.sin(t)) for t in (2 * math.pi * i / 22 for i in range(23))]
    for p, q in zip(loop, loop[1:]):
        m.tube(p, q, 0.75, metal((62, 60, 58), True, 0.5), n=6, caps=False)
    m.path([(X, -50, 0), (X + 0.6, -53, -1), (X + 0.4, -54, -5), (X, -53, -9)], 0.55, plain((52, 50, 48)), n=5)
    m.tube((X, -56, -9.6), (X, -50, -9.6), 1.2, wood(OAK, True, 9), n=8)                               # what the noose is drawn by
    return m


# --- the feeding cards over the trolley: a board 92 by 46, two rows; two have fallen ---------------------------------------------
CARDS = [("CELL", "BY THE PIPE"), ("CAGE 1", "06.00 18.00"), ("CAGE 2", "06.00 18.00"), ("TANK", "BY THE PIPE"),
         ("PEN", "DOWN CHUTE"), ("PUPS", "ONE TRAY"), ("STORE", "DRY FEED"), ("SPARE", "")]
FALLEN = (3, 5)


@body("cards")
def cards():
    m = Mesh(3, True, 0.2)
    m.box(0, -46, 0, 1.6, 46, 50, wood(OAK, True, 10))
    fr = wood(mul(OAK, 0.7), True, 30)
    for a, b, c, d in ((-48, 48, 48, 52), (-48, 48, -2, 2), (-48, -45, 2, 48), (45, 48, 2, 48)):
        m.box(0, a, c, 3.2, b, d, fr, faces="flrtd")
    m.box(1.6, -28, 41, 2.2, 28, 47.6, {"f": board((("FEEDING", 4.4),), ENAMEL, BROWN, now=True, pad=0.8, worn=0.04), "*": plain(ENAMEL)}, faces="flrtd", edge=False, k=6)
    for i, (who, what) in enumerate(CARDS):
        y, z = -43.5 + 22 * (i % 4), 22.5 - 19 * (i // 4)
        m.tube((1.5, y + 10.5, z + 15.6), (3.4, y + 10.5, z + 16), 0.5, metal(IRON, True), n=6)
        if i in FALLEN:                                                             # the wood is paler where it hung
            m.box(1.6, y + 1, z + 1, 1.7, y + 20, z + 16.6, wood((150, 118, 82), False, 10), faces="f", edge=False, shade=0.95)
            continue
        a = math.radians(-7 if i == 6 else 1.5 * ((i * 7) % 3 - 1))                       # hung a little out of true

        def turn(p, a=a, cy=y + 10.5, cz=z + 16):
            dy, dz = p[1] - cy, p[2] - cz
            return (p[0], cy + dy * math.cos(a) - dz * math.sin(a), cz + dy * math.sin(a) + dz * math.cos(a))
        card(m, 2.2, y + 1, z + 1, y + 20, z + 16.6, ((who, 3.1),) + (((what, 1.5),) if what else ()), True, k=8, turn=turn)
    return m


@body("fallen")
def fallen():
    """Two cards on the floor under the board, one on its face."""
    m = Mesh(4, True, 0.5)
    for x, y, a, i in ((33, -30, 0.5, 3), (36, 14, -0.9, None)):
        c, s = math.cos(a), math.sin(a)
        P = [(x + p * c - q * s, y + p * s + q * c, 0.4 + 0.5 * (p > 0)) for p, q in ((-8, -9.5), (-8, 9.5), (8, 9.5), (8, -9.5))]
        t = board(((CARDS[3][0], 3.1), (CARDS[3][1], 1.5)), paper(True), (44, 34, 26), mul(paper(True), 0.8), True, 1.2, 0.05) if i else plain(mul(paper(True), 0.82), 0.12)
        m.quad(P, 19, 16, t, edge=False, n=(0, 0, 1), k=6)
    return m


# --- a hose reel on a wall: 40 across, 14 deep, its middle at the thing -----------------------------------------------------------
@body("reel")
def reel():
    m = Mesh(3, True, 0.0)
    ir, g = metal(IRON, True, 0.7), metal(GALV, True, 0.7)
    m.box(0, -5, -14, 1.4, 5, 14, ir)                                              # its plate, its arm
    m.tube((1.4, 0, 0), (14, 0, 0), 2.2, ir, n=10)
    m.tube((2.2, 0, 0), (3.2, 0, 0), 19.5, g, n=28)                                 # the back's disc

    def wraps(u, v, w, h, s):
        a, b = u - w / 2, v - h / 2
        d = math.hypot(a, b)
        q = (d + 0.25 * math.sin(3 * math.atan2(b, a))) % 2.7
        return mul(mix((92, 74, 58), DUST, 0.25 * vn(u, v, 6, 6, s)), 0.45 + 0.75 * math.sin(math.pi * q / 2.7))
    m.tube((3.2, 0, 0), (10.6, 0, 0), 16.4, lambda u, v, w, h, s: mul((92, 74, 58), 0.45 + 0.7 * math.sin(math.pi * (v % 2.5) / 2.5)), n=28, capmat=wraps)
    ring = [(11.6, 18.6 * math.cos(2 * math.pi * i / 24), 18.6 * math.sin(2 * math.pi * i / 24)) for i in range(25)]
    for p, q in zip(ring, ring[1:]):                                               # the front's rim, its spokes, its nave
        m.tube(p, q, 1.0, g, n=6, caps=False)
    for i in range(4):
        t = math.pi * (0.25 + i / 2)
        m.tube((11.6, 0, 0), (11.6, 18 * math.cos(t), 18 * math.sin(t)), 0.9, g, n=6, caps=False)
    m.tube((10.6, 0, 0), (13.6, 0, 0), 4.2, ir, n=14, capmat=metal(mix(BRASS, RUST_D, 0.3), True, 0.4))
    m.tube((12.2, 9, 9), (14.8, 9, 9), 1.1, wood(OAK, True, 9), n=8)                 # the winding knob
    hose = plain((74, 60, 48), 0.12)                                                # the end, hanging, its nozzle
    m.path([(8, 15.6, -4), (8.6, 17.4, -12), (8.2, 16.8, -22), (7.6, 15.4, -29)], 1.4, hose, n=8)
    m.tube((7.6, 15.4, -28), (7.3, 14.6, -33), 2.0, metal(mix(BRASS, RUST_D, 0.25), True, 0.35), n=10)
    m.tube((7.3, 14.6, -33), (7.0, 13.8, -40), 1.7, metal(mix(BRASS, RUST_D, 0.25), True, 0.35), r2=0.9, n=10)
    return m


# --- drains: a channel before the cell, a square grate in the pit ----------------------------------------------------------------------
def grating(m, x1, y1, x2, y2, bar=5.0, z=0.5):
    """An iron grate let into the floor, its slots across y, stained round about."""
    W, D = y2 - y1, x2 - x1

    def f(u, v, w, h, s):
        e = min(u, v, w - u, h - v)
        if e < 1.6:
            return aged(mul(GALV, 0.75 if e < 0.4 else 1.0), u, v, s, 0.5, 0.3)
        q = (u - 1.6) % bar
        if q < bar * 0.52:
            return (12, 12, 11) if q > 0.5 else (30, 28, 26)
        return aged(mul(IRON, 1.35 if q < bar * 0.62 else 1.0), u, v, s, 0.85, 0.35)

    def stain(u, v, w, h, s):
        a, b = max(0, 9 - u, u - w + 9) / 9, max(0, 9 - v, v - h + 9) / 9
        k = math.hypot(a, b) + 0.5 * cloud(u, v, 6, 3)
        return (0, 0, 0, 0) if k > 0.95 else mul((66, 58, 44), 0.8 + 0.4 * vn(u, v, 4, 4, s))
    m.quad([(x1 - 9, y1 - 9, z - 0.2), (x1 - 9, y2 + 9, z - 0.2), (x2 + 9, y2 + 9, z - 0.2), (x2 + 9, y1 - 9, z - 0.2)], W + 18, D + 18, stain, edge=False, n=(0, 0, 1), k=2, shade=0.9)
    m.quad([(x1, y1, z), (x1, y2, z), (x2, y2, z), (x2, y1, z)], W, D, f, edge=False, n=(0, 0, 1), k=3)


@body("channel")
def channel():
    m = Mesh(3, True)
    grating(m, -6, -72, 6, 72)
    return m


@body("drain")
def drain():
    m = Mesh(3, True)
    grating(m, -17, -17, 17, 17, 5.6)
    return m


# --- the card at a cell's or a cage's mouth: 40 by 34 in an iron frame --------------------------------------------------------------------
def cagecard(name, lines):
    def f():
        m = Mesh(3, True, 0.1)
        ir = metal(IRON, True, 0.6)
        m.box(0, -21, 0, 1, 21, 35, metal(GALV, True, 0.5))
        for a, b, c, d in ((-22, 22, 34, 36), (-22, 22, -1, 1), (-22, -20, 1, 34), (20, 22, 1, 34)):
            m.box(0, a, c, 2.6, b, d, ir, faces="flrtd")
        card(m, 1.1, -19.6, 1.4, 19.6, 33.6, lines, True, k=7)
        m.tube((1, -8, 36), (1, 0, 41), 0.45, ir, n=5)                               # hung by a wire from a nail
        m.tube((1, 8, 36), (1, 0, 41), 0.45, ir, n=5)
        m.tube((0, 0, 41), (3, 0, 41.4), 0.8, ir, n=6)
        return m
    MODELS[name] = (f, "")


cagecard("c_cell", (("SPECIMEN", 5.1), ("FED BY THE PIPE", 2.5), ("KEEP BACK", 4.4)))
cagecard("c_cage1", (("CAGE 1", 6.4), ("LIVE ROCKETS", 3.2), ("FEED 06.00 18.00", 2.3), ("KEEP BACK", 3.2)))
cagecard("c_cage2", (("CAGE 2", 6.4), ("LIVE ROCKETS", 3.2), ("FEED 06.00 18.00", 2.3), ("KEEP BACK", 3.2)))


# --- K: the feed drum on the pipe over the wheel, the jars on their stand --------------------------------------------------------------------
@both("drum")
def drum(now):
    """From the wheel's thing (the pipe's middle 8 out): a drum 27 across, z 26 to 62, a lid, a window in its front, its plate."""
    m = Mesh(3, now, 0.35 if now else 0)
    X, g, ir = 14.6, metal(GALV, now, 0.75), metal(IRON, now, 0.7)
    m.tube((8, 0, 17), (X, 0, 26), 4.4, ir, r2=11, n=16, caps=False)                   # the cone it empties by
    m.tube((X, 0, 26), (X, 0, 62), 13.4, g, n=24)
    for z in (27, 44, 60.5):
        m.tube((X, 0, z), (X, 0, z + 1.6), 14.1, ir, n=24, caps=False)
    m.tube((X, 0, 62), (X, 0, 64.5), 12.4, metal(mul(GALV, 0.9), now, 0.7), r2=9.5, n=24)
    m.path([(X + 1, -4, 64.4), (X + 1, -4, 67.4), (X + 1, 4, 67.4), (X + 1, 4, 64.4)], 0.6, ir, n=6)       # the lid's handle
    for s in (-1, 1):                                                               # its straps to the wall
        m.box(0, s * 13.4 - 0.6, 50, X, s * 13.4 + 0.6, 53, ir)
    F = X + 13.6
    m.box(F - 3, -10, 47, F + 0.6, 10, 58, {"f": board((("FEED", 5),), ENAMEL, BROWN, now=now, pad=1, worn=0.05), "*": metal(ENAMEL, now)}, faces="flrtd", edge=False, k=5)

    def level(u, v, w, h, s):                                                       # the slot one sees the meal by
        if min(u, w - u) < 0.7 or min(v, h - v) < 0.7:
            return mul(BRASS, 0.8 if now else 1.0)
        full = v > h * (0.86 if now else 0.3)
        return mul(mix(GRAIN, (90, 74, 52), 0.55 if now else 0), 0.8 + 0.4 * rnd(u * 3, v * 3, s)) if full else (38, 36, 32)
    m.box(F - 3, -2.4, 29.5, F + 0.6, 2.4, 43, {"f": level, "*": metal(BRASS, now, 0.4)}, faces="flrtd", edge=False, k=5)
    return m


def jar(m, x, y, z, r, h, now, i):
    liq = ((198, 164, 104), (186, 142, 82), (196, 178, 132), (176, 150, 104))[i % 4]
    dry = 0.45 + 0.25 * rnd(i, 3, 7) if now else 0.1                                    # (the spirit dried away)
    fill = mix(liq, (104, 80, 48), 0.55) if now else liq
    flesh = mix((226, 210, 184), (150, 124, 90), 0.55 if now else 0.12)
    kind = i % 3                                                                        # what is kept in it: a claw, a curled tail, a lobe

    def kept(p, q):
        """How far inside the thing (p, q) lies (0: outside, 1: its middle), p across and q down, -1..1 of its place."""
        if kind == 0:                                                                   # three talons from a knuckle
            k = 1 - math.hypot(p / 0.55, (q + 0.55) / 0.4)
            for o in (-0.42, 0.0, 0.42):
                t = (q + 0.5) / 1.4
                if 0 < t < 1:
                    k = max(k, 1 - abs(p - o - 0.3 * t * t) / (0.2 * (1 - t) + 0.03))
            return k
        if kind == 1:                                                                   # a tail, wound twice
            best = 0
            for n in range(26):
                t = n / 25
                a, rr = 9.5 * t, 0.12 + 0.68 * t
                best = max(best, 1 - math.hypot(p - rr * math.cos(a), (q - rr * math.sin(a) * 0.95)) / (0.21 - 0.08 * t))
            return best
        return 1 - math.hypot(p / 0.8, q / (0.85 - 0.25 * p))

    def side(u, v, w, h_, s):
        a, q = (u / w * 4) % 1.0, 1 - v / h_                                            # (a tube's v runs up from its foot)
        c = mul(fill, 1.06 - 0.3 * abs(a - 0.45)) if q > dry else mix((186, 194, 190), DUST, 0.6 if now else 0.1)
        k = kept((a - 0.5) * w / 4 / (r * 0.62), (q - (dry + 1) / 2 - 0.03) * h_ / (h_ * (1 - dry) * 0.42)) if q > dry else 0
        if k > 0:                                                                       # lit from the left, dim at its edge
            c = mix(mix(mul(fill, 0.55), mul(flesh, 0.5), 0.4), mul(flesh, 1.12 - 0.35 * a), soft(k * 2.2))
        if 0 < q - dry < 0.03:
            c = mul(c, 1.35)
        if a < 0.09:
            c = mix(c, WHITE, 0.15 if now else 0.6)
        return mix(c, DUST, 0.4 * vn(u, v, 5, 4, s)) if now else c
    m.tube((x, y, z), (x, y, z + h), r, side, n=14, caps=False)
    m.tube((x, y, z + h), (x, y, z + h + 1.0), r * 0.86, plain((190, 200, 196)), n=14, caps=False)
    m.tube((x, y, z + h + 1), (x, y, z + h + 2.6), r * 0.98, metal(CREAM if i % 3 else BLACK, now, 0.4), n=14)
    m.box(x + r - 0.6, y - r * 0.62, z + 1.4, x + r + 0.15, y + r * 0.62, z + 4.6,
          {"f": lambda u, v, w, h_, s: (70, 60, 50) if 0.9 < v < 1.4 and 0.6 < u < w - 0.6 or 2.0 < v < 2.4 and 0.6 < u < w * 0.7 else paper(now), "*": plain(paper(now))},
          faces="flrt", edge=False, k=5)


@both("jars")
def jars(now):
    """A stand of three shelves, 62 wide, 14 deep, 74 high, against its wall."""
    m = Mesh(3, now, 0.5 if now else 0)
    w, dk = wood(OAK, now, 7), wood(mul(OAK, 0.75), now, 9)
    for y in (-31, 28.6):
        m.box(0.6, y, 0, 14.4, y + 2.4, 74, dk)
    m.box(0.4, -28.6, 4, 1.4, 28.6, 72, dk, faces="f")
    shelves = (6, 29, 51)
    for z in shelves + (72.4,):
        m.box(1.4, -28.6, z - 1.6, 14.2, 28.6, z, w)
    for k, z in enumerate(shelves):
        m.box(13.4, -28.6, z, 14.2, 28.6, z + 1.8, metal(BRASS, now, 0.4))               # the rail before them
        y = -27.4 + 1.2 * k
        i = 0
        while y < 20:
            r = (4.6, 5.6, 4.0, 5.0)[(i + 2 * k) % 4]
            if now and (k, i) in ((1, 2), (2, 1)):                                    # two are gone: a ring in the dust
                m.disc((7.6, y + r, z + 0.15), (0, 0, 1), r, plain(mul(OAK, 0.7)), n=14)
            else:
                jar(m, 7.6, y + r, z, r, (15, 13, 17.4, 11)[(i + k) % 4] - (3.5 if k == 2 else 0), now, i + 3 * k)
            y += 2 * r + 1.6
            i += 1
    return m


# --- the pit: clawed plates, the trough, the chute, straw, bones --------------------------------------------------------------------------------
PLATE_W, PLATE_H = 60, 80


def clawed(which):
    """A steel sheet on the pit's side, clawed: fours of gouges, bright once, rust in them NOW; its foot at the thing."""
    RAKES = {0: ((14, 16, 26, 60, 4), (40, 8, 32, 44, 4), (30, 50, 46, 76, 3)), 1: ((44, 14, 26, 66, 4), (10, 34, 20, 74, 3), (12, 6, 34, 20, 3)),
             2: ((8, 10, 40, 40, 4), (50, 24, 42, 70, 4), (14, 56, 24, 77, 4), (30, 8, 26, 30, 2))}[which]

    def f(u, v, w, h, s):
        c = base(u, v, w, h, s)
        for x1, y1, x2, y2, n in RAKES:
            L = math.hypot(x2 - x1, y2 - y1)
            dx, dy = (x2 - x1) / L, (y2 - y1) / L
            for i in range(n):
                ox = x1 + 4.2 * i * abs(dy) + 1.2 * math.sin(i * 2 + x1)
                oy = y1 - 4.2 * i * dx * (1 if dy > 0 else -1) + 3 * abs(i - 1.3)
                t = (u - ox) * dx + (v - oy) * dy
                ln = L * (1 - 0.12 * abs(i - 1.2))
                if -1 < t < ln:
                    p = t / ln
                    d = (u - ox) * -dy + (v - oy) * dx - 1.6 * math.sin(p * 2.4 + i * 0.3)
                    r = 1.05 * min(1, (p + 0.03) * 7, (1 - p) * 2.2 + 0.15)
                    if abs(d) < r:
                        c = mul((30, 24, 20), 1.0) if d < 0.15 * r else mix((190, 188, 180), RUST, 0.45 * vn(u, v, 3, 5, 8))
                    elif abs(d) < r + 0.6:
                        c = mul(c, 1.35 if d > 0 else 0.6)
        return c
    base = riveted(mix(GALV, IRON, 0.35), True, 14, 3.4, 1.3, 0.5)

    def make():
        m = Mesh(3, True, 0.2)
        m.box(0, -PLATE_W / 2, 0, 1.4, PLATE_W / 2, PLATE_H, {"f": f, "*": metal(IRON, True, 0.8)}, faces="flrt")
        if which == 1:                                                              # a corner torn off the wall
            m.quad([(1.6, PLATE_W / 2 - 15, PLATE_H - 0.5), (9, PLATE_W / 2 - 1, PLATE_H - 4), (1.6, PLATE_W / 2, PLATE_H - 17), (1.6, PLATE_W / 2 - 13, PLATE_H - 14)], 15, 15, metal(IRON, True, 1.0))
        return m
    return make


for _i in range(3):
    MODELS[f"claw{_i}"] = (clawed(_i), "")


@body("trough")
def trough():
    """96 long, 15 deep, 13 high, against the pit's side: riveted sheet, a rolled lip, what dried in it."""
    m = Mesh(2, True, 0.3)
    g = riveted(GALV, True, 11, 2, 0.8, 0.85)
    m.quad([(15, -48, 13), (15, 48, 13), (11.5, 48, 2), (11.5, -48, 2)], 96, 11.6, g)
    m.quad([(14, 48, 12.4), (14, -48, 12.4), (11, -46, 5), (11, 46, 5)], 96, 8, metal(mul(GALV, 0.7), True, 0.9))
    m.box(0.6, -48, 2, 2, 48, 14, g, faces="ftlr")
    for y in (-48, 46.8):
        m.box(1, y, 1, 13.6, y + 1.2, 13, g)
    m.quad([(2, -46.8, 5.4), (2, 46.8, 5.4), (11.4, 46.8, 5.4), (11.4, -46.8, 5.4)], 93, 9.4, lambda u, v, w, h, s: mul((78, 64, 44), 0.6 + 0.7 * cloud(u, v, 6, s) + 0.2 * rnd(u, v, s)), edge=False, n=(0, 0, 1))
    m.tube((14.4, -48, 13), (14.4, 48, 13), 0.9, metal(STEEL, True, 0.7), n=7)
    for y in (-38, 0, 38):
        m.box(1, y - 2, 0, 12, y + 2, 2, metal(IRON, True, 0.8), faces="flr")
    return m


@body("chute")
def chute():
    """Down the side of the gallery into the pen; the thing on the pit's floor, the gallery's floor 192 over it. A hopper hung
    outside the railing, a square duct on straps down the wall, a lip over the trough."""
    m = Mesh(2, True, 0.25)
    g, ir = riveted(GALV, True, 12, 2, 0.8, 0.7), metal(IRON, True, 0.8)
    T, B = 222, 194                                                               # the hopper: 44 by 24 above, 18 by 12 below
    top, low = ((1.5, -22), (1.5, 22), (26, 22), (26, -22)), ((1.5, -9), (1.5, 9), (13.5, 9), (13.5, -9))
    for i in range(4):
        j = (i + 1) % 4
        m.quad([(*top[j], T), (*top[i], T), (*low[i], B), (*low[j], B)], math.dist(top[i], top[j]), T - B, g)
    for i in range(4):
        m.tube((*top[i], T), (*top[(i + 1) % 4], T), 1.1, metal(STEEL, True, 0.6), n=7)
    m.box(1.5, -9, 40, 13.5, 9, B, g, faces="flr")
    for z in (56, 104, 152, 188):
        m.box(0, -14, z, 14.6, 14, z + 3.4, ir, faces="flrtd")
    m.quad([(13.5, -9, 41), (13.5, 9, 41), (22, 11, 22), (22, -11, 22)], 20, 21, metal(GALV, True, 1.0))     # the lip
    for y1, y2 in ((-9, -11), (9, 11)):
        m.quad([(1.5, y1, 40), (13.5, y1, 41), (22, y2, 22), (5, y1, 30)], 18, 16, metal(GALV, True, 0.9))
    m.box(26, -15, T - 13, 26.8, 15, T - 4, {"f": board((("FEED", 5),), ENAMEL, BROWN, now=True, pad=1), "*": metal(ENAMEL, True)}, faces="flrtd", edge=False, k=5)
    return m


def straw_skin(w, h, k, seed, n, solid=0.0):
    """Strands of old straw, w by h units at k texels: n of them; `solid`: how much of the middle is thatched over."""
    W, H = round(w * k), round(h * k)
    px = [(0, 0, 0, 0)] * (W * H)
    for j in range(H):
        for i in range(W):
            a, b = (i + 0.5) / W * 2 - 1, (j + 0.5) / H * 2 - 1
            d = math.hypot(a, b) + 0.45 * (cloud(i / k, j / k, 9, seed) - 0.5)
            if d < solid:
                px[j * W + i] = mul((82, 70, 50), 0.6 + 0.6 * rnd(i, j, seed)) + (255,)
    for q in range(n):
        t, d = 6.283 * rnd(q, 1, seed), rnd(q, 2, seed) ** 0.7
        x, y = W / 2 + d * W * 0.46 * math.cos(t), H / 2 + d * H * 0.46 * math.sin(t)
        a, ln = 6.283 * rnd(q, 3, seed), (6 + 9 * rnd(q, 4, seed)) * k
        c = mul(mix((150, 132, 94), (104, 94, 76), rnd(q, 5, seed)), 0.7 + 0.5 * rnd(q, 6, seed))
        for s in range(int(ln)):
            i, j = int(x + (s - ln / 2) * math.cos(a)), int(y + (s - ln / 2) * math.sin(a))
            if 0 <= i < W and 0 <= j < H:
                px[j * W + i] = tuple(mul(c, 1.15 if s % 7 else 0.75)) + (255,)

    def f(u, v, w_, h_, s, k_):
        return px[min(H - 1, int(v / h_ * H)) * W + min(W - 1, int(u / w_ * W))]
    f.exact = True
    return f


def straw(w, d, high, seed, n, solid):
    def f():
        m = Mesh(3, True)
        lay = straw_skin(w, d, 3, seed, n // 2, 0.0)
        m.quad([(-d / 2, -w / 2, 0.3), (-d / 2, w / 2, 0.3), (d / 2, w / 2, 0.3), (d / 2, -w / 2, 0.3)], w, d, lay, edge=False, n=(0, 0, 1))
        mat = straw_skin(w * 0.8, d * 0.8, 3, seed + 1, n, solid)

        def dome(a, b):
            x, y = (b - 0.5) * 2, (a - 0.5) * 2
            r = min(1, math.hypot(x, y))
            return (x * d * 0.4, y * w * 0.4, 0.5 + high * (1 - r * r) * (0.75 + 0.5 * vn(a * 10, b * 10, 3, 3, seed)))
        m.sheet(dome, 9, 9, w * 0.8, d * 0.8, mat, edge=False, n=(0, 0, 1))
        for i in range(26):                                                       # stalks that stand out of it
            t, r, q = 6.283 * rnd(i, 1, seed + 5), rnd(i, 2, seed + 5) * 0.36, 6.283 * rnd(i, 3, seed + 5)
            p = (r * d * math.cos(t), r * w * math.sin(t), high * 0.7)
            m.tube(p, (p[0] + 7 * math.cos(q), p[1] + 7 * math.sin(q), p[2] + 1 + 4 * rnd(i, 4, seed)), 0.28, plain((146, 128, 92), 0.2), n=4, caps=False)
        return m
    return f


MODELS["straw1"] = (straw(110, 64, 7, 31, 900, 0.62), "")
MODELS["straw2"] = (straw(70, 56, 4, 47, 420, 0.4), "")


@body("oldbones")
def oldbones():
    """What it was fed: an ox's skull, two thigh bones, a run of ribs, forty years dry."""
    m = Mesh(3, True)
    b, bd = bone_mat(), bone_mat(0.8)

    def long(p, q, r):
        m.tube(p, q, r, b, n=8)
        for e, o in ((p, q), (q, p)):
            t = math.atan2(o[1] - e[1], o[0] - e[0]) + math.pi / 2
            for s in (-1, 1):
                m.ball((e[0] + s * r * 0.8 * math.cos(t), e[1] + s * r * 0.8 * math.sin(t), e[2]), r * 1.3, b, n=7, m=5)
    long((-16, -30, 2.4), (8, -22, 2.2), 1.6)
    long((14, -8, 2.2), (30, -25, 2.2), 1.4)
    long((-24, 24, 2), (-10, 34, 2), 1.2)
    for i in range(5):                                                            # ribs, lying one by another
        x = -20 + 6.5 * i
        arc = [(x + 1.5 * i * 0.2 * q, 2 + 13 * math.cos(0.3 + q * 0.27) - 6, 1.2 + (4.5 - 0.5 * i) * math.sin(0.3 + q * 0.27)) for q in range(10)]
        for p, q in zip(arc, arc[1:]):
            m.tube(p, q, 0.85, b if i % 2 else bd, n=6, caps=False)
    sx, sy = 20, 18                                                               # the skull, its muzzle to the wall's other side
    m.ball((sx, sy, 5.5), 7, b, n=12, m=8, squash=(0.95, 0.85, 0.72))
    m.tube((sx + 3, sy, 5), (sx + 19, sy + 2, 3.2), 4.6, b, r2=2.6, n=10)
    dark = plain((28, 22, 16), 0.1)
    for a in (-1, 1):
        m.ball((sx + 5.4, sy + 4.2 * a, 7.0), 1.9, dark, n=7, m=5)
        m.ball((sx + 18.6, sy + 2 + 1.1 * a, 4.2), 0.8, dark, n=6, m=4)
        hn = [(sx - 2, sy + 5 * a, 8.5), (sx - 3, sy + 11 * a, 10), (sx - 1, sy + 15 * a, 13), (sx + 2, sy + 16.5 * a, 16)]
        for i, (p, q) in enumerate(zip(hn, hn[1:])):
            m.tube(p, q, 1.9 - 0.5 * i, metal((112, 96, 72), True, 0.1), r2=1.4 - 0.5 * i, n=7)
    return m


# --- at the posts: a keeper's stool, a rack of cards --------------------------------------------------------------------------------------------
@both("stool")
def stool(now):
    m = Mesh(3, now, 0.4 if now else 0)
    w, dk = wood(OAK, now, 5), wood(mul(OAK, 0.8), now, 9)
    m.tube((0, 0, 20.6), (0, 0, 22.6), 6.8, dk, n=18, capmat=w)
    for i in range(4):
        t = math.pi * (0.25 + i / 2)
        m.tube((3.6 * math.cos(t), 3.6 * math.sin(t), 20.8), (6.2 * math.cos(t), 6.2 * math.sin(t), 0), 0.95, dk, r2=0.8, n=7)
        u = t + math.pi / 2
        m.tube((5.2 * math.cos(t), 5.2 * math.sin(t), 8), (5.2 * math.cos(u), 5.2 * math.sin(u), 8), 0.55, dk, n=6, caps=False)
    return m


def slip(word, c):
    """A card of the rack: its word in capitals, a rule, lines in a hand under it."""
    cache = {}

    def f(u, v, w, h, s, k):
        if "px" not in cache:
            W, H = round(w * k), round(h * k)
            px = [mul(c, 0.94 + 0.09 * vn(i / k, j / k, 1.5, 1.5, s) - (0.12 if min(i, W - 1 - i) < 1 or j < 1 else 0)) for j in range(H) for i in range(W)]
            write(px, W, H, word, (w - text_w(word, 1.15)) / 2, 0.7, 1.15, (40, 32, 26), 0.9, k)
            for i in range(round(0.4 * k), round((w - 0.4) * k)):
                px[round(2.3 * k) * W + i] = (128, 74, 52)
            for n in range(4):                                                        # the hand: loops and gaps
                end = (0.9, 0.75, 0.95, 0.5)[(n + len(word)) % 4]
                for i in range(round(0.5 * k), round((w - 0.4) * k * end)):
                    x = i / k
                    if vn(x, n, 0.75, 1, s + 3) < 0.3:
                        continue
                    y = 3.0 + 0.72 * n + 0.16 * math.sin(x * 11 + n) + 0.1 * math.sin(x * 23 + 2 * n)
                    q = min(H - 1, round(y * k)) * W + i
                    px[q] = mix(px[q], (62, 56, 66), 0.75)
            cache["px"] = (px, W, H)
        px, W, H = cache["px"]
        return px[min(H - 1, int(v * k)) * W + min(W - 1, int(u * k))]
    f.exact = True
    return f


@both("rackcards")
def rackcards(now):
    """A wall rack, 26 wide, 30 high, 4 deep: two rows of slots, a card standing in most."""
    m = Mesh(3, now, 0.3 if now else 0)
    w, dk = wood(OAK, now, 9), wood(mul(OAK, 0.72), now, 9)
    m.box(0, -13, 0, 0.9, 13, 30, dk)
    for y in (-14, 13):
        m.box(0, y, -0.5, 4.2, y + 1, 30.5, w)
    for k, z in enumerate((1, 15.5)):
        m.box(0.9, -13, z - 1, 4.2, 13, z, w)
        m.box(3.4, -13, z, 4.2, 13, z + 5.6, w)
        for i in range(4):
            y = -12.4 + 6.3 * i
            if i:
                m.box(0.9, y - 0.4, z, 3.4, y, z + 5.6, dk, faces="lrt")
            if now and (k, i) in ((0, 2), (1, 0), (1, 3)):
                continue
            up, lean = 11.6 - 1.4 * rnd(i, k, 5), 0.4 * (rnd(i, k, 9) - 0.5)
            c = mix(paper(now), (170, 150, 110), 0.5 * rnd(i, k, 3))
            m.quad([(1.4, y + 0.5 + lean, z + up), (1.4, y + 5.3 + lean, z + up), (2.6, y + 5.1, z), (2.6, y + 0.4, z)], 4.8, up,
                   slip(("CELL", "CAGE", "PEN", "TANK", "PUPS", "FEED", "PEN", "CAGE")[i + 4 * k], c), k=9, edge=False)
    return m


# --- the end: a feed tray before each cage; the torn sack on its high shelf, the heap under it ------------------------------------------------------
@body("feedtray")
def feedtray():
    m = Mesh(3, True, 0.3)
    tray(m, 1.5, -17, 0.2, 15, 17, True, 1.6)
    return m


SHELF_Z = 170                                                                    # the shelf's top over the floor
TEAR = 24                                                                       # the tear's distance from the wall


def lump(m, c, r, mat, dent=0.12, seed=1, n=16, k=10):
    """A filled sack: a ball r (x, y, z), square in its corners, slumped, flat below; its middle's front away from its seam."""
    def P(a, b):
        t, q = 2 * math.pi * a - math.pi, math.pi * b
        sq = lambda v, e: math.copysign(abs(v) ** e, v)    # noqa: E731
        s = math.sin(q) ** 0.7
        g = 1 + dent * (vn(a * 16, b * 9, 3, 2, seed) - 0.5) * 2 * math.sin(q)
        return (c[0] + r[0] * s * sq(math.cos(t), 0.7) * g, c[1] + r[1] * s * sq(math.sin(t), 0.7) * g, max(c[2] - r[2] * 0.8, c[2] + r[2] * sq(math.cos(q), 0.8) * g))

    def nor(a, b):
        t, q = 2 * math.pi * a - math.pi, math.pi * b
        return (math.sin(q) * math.cos(t), math.sin(q) * math.sin(t), math.cos(q))
    m.sheet(P, n, k, 2 * math.pi * max(r[0], r[1]), math.pi * r[2], mat, edge=False, normal=nor)


def sackprint(base, words, th, at=0.5, down=0.5):
    """The sacking `base` with a word stencilled on its front."""
    cache = {}

    def f(u, v, w, h, s, k):
        if "px" not in cache:
            W, H = round(w * k), round(h * k)
            px = [(0, 0, 0, 0)] * (W * H)
            write(px, W, H, words, w * at - text_w(words, th) / 2, h * down - th / 2, th, BROWN, 1.3, k)
            cache["px"] = (px, W, H)
        px, W, H = cache["px"]
        c, q = base(u, v, w, h, s), px[min(H - 1, int(v * k)) * W + min(W - 1, int(u * k))]
        return mix(c, q[:3], q[3] / 255 * (0.75 if rnd(u * 2, v * 2, 4) > 0.25 else 0.3)) if q[3] else c
    f.exact = True
    return f


@body("sacks")
def sacks():
    """The shelf on its brackets, 84 long; a sack standing on it, and one lying, its corner torn over the edge. The thing on the
    floor under it, at the wall."""
    m = Mesh(2.5, True, 0.35)
    z = SHELF_Z
    m.box(0, -42, z - 2.4, 24, 42, z, wood(OAK, True, 8))
    ir = metal(IRON, True, 0.7)
    for y in (-32, 32):
        m.box(0, y - 1.5, z - 22, 1.4, y + 1.5, z - 2.4, ir)
        m.box(1.4, y - 1.5, z - 4, 22, y + 1.5, z - 2.4, ir)
        m.tube((1.4, y, z - 20), (20, y, z - 4), 1.1, ir, n=7)
    cloth = sacking(True)
    lump(m, (12, 24, z + 15), (10.5, 14, 18), sackprint(cloth, "FEED", 7, 0.5, 0.52), seed=3)             # the one that stands
    m.tube((12, 24, z + 31), (12, 24, z + 35), 3.4, cloth, r2=6, n=10, caps=False)
    m.tube((12, 24, z + 31.4), (12, 24, z + 32.6), 3.9, plain((92, 74, 50)), n=10)
    lump(m, (12.5, -11, z + 8.6), (12, 20, 10.6), sackprint(cloth, "FEED", 7, 0.44, 0.45), seed=8)           # the one that lies
    m.box(TEAR - 1.4, -17, z + 0.6, TEAR + 0.5, -7, z + 7.6, plain((24, 19, 14), 0.2), faces="flrtd", edge=False)   # the tear, its flaps
    meal = lambda u, v, w, h, s: mul(GRAIN, 0.65 + 0.5 * rnd(u * 2.5, v * 2.5, s))                    # noqa: E731
    m.quad([(TEAR - 1, -15.4, z + 4.6), (TEAR - 1, -8.6, z + 4.6), (TEAR + 1.4, -10.4, z - 1.6), (TEAR + 1.4, -13.6, z - 1.6)], 7, 7, meal, edge=False)
    m.quad([(TEAR - 0.6, -18, z + 9), (TEAR - 0.4, -11, z + 8.4), (TEAR + 4, -12, z + 5), (TEAR + 3.4, -17.6, z + 4)], 7, 5, cloth, edge=False)
    m.quad([(TEAR + 0.4, -7.4, z + 7), (TEAR, -5, z + 5), (TEAR + 2.4, -5.4, z - 5), (TEAR + 2.2, -8, z - 4)], 3, 10, cloth, edge=False)
    return m


@body("heap")
def heap():
    """The grain on the floor, 60 across, 9 high at its middle; the thing at its middle."""
    m = Mesh(3, True)

    def meal(u, v, w, h, s):
        a, b = u / w * 2 - 1, v / h * 2 - 1
        d = math.hypot(a, b) + 0.22 * (cloud(u, v, 6, 5) - 0.5)
        if d > 0.94 or d > 0.7 and rnd(u * 3, v * 3, 7) < (d - 0.7) * 3.4:
            return (0, 0, 0, 0)
        return mul(mix(GRAIN, (150, 128, 88), soft((d - 0.3) * 1.6)), 0.66 + 0.45 * rnd(u * 2.5, v * 2.5, s) + 0.15 * cloud(u, v, 4, 2))

    def P(a, b):
        x, y = b * 2 - 1, a * 2 - 1
        r = min(1, math.hypot(x, y))
        return (x * 26, y * 30, 0.4 + 9 * (1 - r) ** 1.25)
    m.sheet(P, 14, 14, 60, 52, meal, edge=False, normal=lambda a, b: (0.55 * (b * 2 - 1), 0.55 * (a * 2 - 1), 0.8))
    return m


# --- by the hatch: the boot rack ------------------------------------------------------------------------------------------------------------------
def boot(m, x, y, z, s=1.0, fall=False):
    """A rubber boot, its toe out from the wall."""
    r = metal((58, 54, 50), True, 0.0, 0.05, 0.5)
    if fall:                                                                      # one that has gone over
        m.tube((x - 4, y - 7, z + 2.8), (x - 3, y + 3, z + 2.6), 2.6, r, r2=2.8, n=9)
        m.ball((x - 1, y + 5, z + 2.4), 4.4, r, n=9, m=6, squash=(1.1, 0.6, 0.55))
        return
    m.tube((x - 3.4, y, z + 2), (x - 3.6, y, z + 13.5), 2.5, r, r2=2.9, n=10, capmat=plain((16, 15, 14)))
    m.ball((x + 0.4, y, z + 2.3), 5.6, r, n=10, m=6, squash=(1.0, 0.48, 0.44))
    m.box(x - 5.6, y - 2.2, z, x + 5.4, y + 2.2, z + 0.9, plain((34, 32, 30)))
    m.tube((x - 3.6, y, z + 12.2), (x - 3.6, y, z + 13.6), 3.15, plain((120, 108, 84), 0.1), n=10, caps=False)


@body("boots")
def boots():
    """60 wide, 15 deep, 40 high: slatted shelves, five pairs left."""
    m = Mesh(3, True, 0.4)
    w, dk = wood(OAK, True, 5), wood(mul(OAK, 0.75), True, 9)
    for y in (-30, 28):
        m.box(0.6, y, 0, 14.6, y + 2, 40, dk)
    for z in (4, 22, 39):
        for x in (1, 6, 11):
            m.box(x, -28, z - 1.4, x + 3.6, 28, z, w)
    for z, ys in ((4, (-24, -18, 0, 6, 17, 23)), (22, (-23, -17, -6, 0))):
        for y in ys:
            boot(m, 7.4, y, z)
    boot(m, 7.4, 16, 22, fall=True)
    return m


# --- the grain as it falls (map34look.zs: Map34Grain): a pinch of it, and it skipping on the heap ----------------------------------------------------
def grains(fr):
    def f(out):
        w, h, n = ((14, 44, 40), (40, 20, 20), (52, 26, 16), (60, 16, 10))["ABCD".index(fr)]
        im = Img(w, h, (0, 0, 0, 0))
        for i in range(n):
            if fr == "A":
                x, y = w / 2 + (rnd(i, 1, 3) + rnd(i, 2, 3) - 1) * 5.5, 1 + (h - 4) * rnd(i, 3, 3)
            else:
                t = math.pi * rnd(i, 1, 5)
                x, y = w / 2 + (w / 2 - 3) * math.cos(t) * (0.5 + 0.5 * rnd(i, 2, 5)), h - 3 - (h - 6) * math.sin(t) * rnd(i, 3, 5)
            c = mul((236, 196, 118), 0.75 + 0.4 * rnd(i, 4, 3))
            for dx, dy, q in ((0, 0, 1.08), (1, 0, 0.9), (0, 1, 0.85), (1, 1, 0.62), (0, 2, 0.6)):
                X, Y = int(x) + dx, int(y) + dy
                if 0 <= X < w and 0 <= Y < h:
                    im.px[Y * w + X] = whole(mul(c, q))
        return im.png(grab=(w // 2, h // 2))
    return f


PICS = {f"sprites/J4GR{fr}0.png": grains(fr) for fr in "ABCD"}


# =====================================================================================================================
# the four groups
# =====================================================================================================================
def lamp(d, x, y, z, ang, radius=112, light=(190, 168, 124)):
    """An enamelled lamp on a wall, lit."""
    d.put("lamp", x, y, z, ang)
    d.put("bulb", x, y, z, ang)
    if radius:
        a = math.radians(ang)
        d.light(x + 18 * math.cos(a), y + 18 * math.sin(a), z - 4, radius, light)


def trolley_at(d, x, y, z, ang):
    """The trolley, its back to the wall at (x, y), solid (three blocks of 13)."""
    d.put("trolley", x, y, z, ang)
    a = math.radians(ang)
    for s in (-24, 0, 24):
        d.place(20302, round(x + 14 * math.cos(a) - s * math.sin(a)), round(y + 14 * math.sin(a) + s * math.cos(a)), z, 0, args=(-1, 0, 13, 36))


def spec(d):
    # K at both times: the drum over the wheel, the jars, the plate on the feed
    for then, t in ((True, "T"), (False, "")):
        d.put("drum" + t, 976, 161, 52, 90, then, reach=70)
        d.put("jars" + t, 872, 160.5, 0, 90, then, reach=76)
        d.put("p_feed" + t, 1018, 161, 44, 90, then)
    # H: the keeper's station on the south wall
    trolley_at(d, 440, 0.5, 0, 90)
    d.put("cards", 440, 1, 52, 90)
    d.put("fallen", 440, 1, 0, 90)
    d.put("pole", 556, 1, 70, 90)
    lamp(d, 440, 1, 134, 90)
    lamp(d, 1, 560, 122, 0)
    # the cell's two mouths: its card, the drain, the hose; a second pole on F's side
    for y, ang, off in ((895, 270, 1), (993, 90, 1)):
        d.put("c_cell", 466, y, 46, ang)
    d.put("channel", 384, 878, 0, 270, reach=90)
    d.put("reel", 540, 895.5, 52, 270)
    d.put("pole", 556, 993, 66, 90)
    d.put("p_shutter1", 767, 288, 102, 180)
    d.put("p_shutter2", 384, 1631, 102, 270)
    lamp(d, 639, 1200, 122, 180)
    lamp(d, 200, 1631, 122, 270)


def rig(d):
    foot = -96
    # the pen: clawed plates on the pit's sides
    for i, (x, y, ang) in enumerate([(48, 576.5, 90), (128, 576.5, 90), (372, 576.5, 90), (450, 576.5, 90), (580, 576.5, 90), (660, 576.5, 90),       # its south side
                                     (60, 895.5, 270), (140, 895.5, 270), (366, 895.5, 270), (444, 895.5, 270),                             # ... north, under N
                                     (544.5, 960, 0), (544.5, 1050, 0), (544.5, 1140, 0), (544.5, 1290, 0), (544.5, 1390, 0),              # ... under N's east edge
                                     (863.5, 960, 180), (863.5, 1040, 180), (863.5, 1160, 180), (863.5, 1240, 180), (863.5, 1360, 180),      # ... under F
                                     (900, 576.5, 90), (1000, 576.5, 90)]):                                                                  # the booth's trench
        d.put(f"claw{i % 3}", x, y, foot + 8, ang)
    d.put("chute", 620, 1471.5, foot, 270, reach=230)
    d.put("trough", 620, 1471.5, foot, 270)
    d.put("trough", 440, 576.5, foot, 90)
    d.put("drain", 430, 700, foot, 0)
    d.put("drain", 700, 1180, foot, 0)
    d.put("straw1", 610, 1380, foot, 20, reach=70)
    d.put("straw1", 100, 840, foot, 80, reach=70)
    d.put("straw2", 480, 640, foot, 140)
    d.put("straw2", 800, 1000, foot, 250)
    d.put("straw2", 70, 620, foot, 10)
    d.put("oldbones", 600, 1300, foot, 40)
    d.put("oldbones", 372, 640, foot, 200)
    d.put("p_pen", 1, 480, 60, 0)
    # at the posts: a stool by the wall, a rack of cards over it or beside
    G = 96
    for (sx, sy, sz, sa), (cx, cy, cz, ca), then in (
            ((-16, 1079.5, 0, 270), (-16, 1087, 44, 270), False),                          # STAIR: in the neck, beside its lever
            ((1398, 1590, G, 180), (1352, 1599, G + 44, 270), False),                     # BRIDGE 2
            ((272, 8.5, G, 90), (272, 1, G + 44, 90), False),                             # BRIDGE 1
            ((407, 852, G, 180), (415, 752, G + 44, 180), True),                         # SPAN
            ((889, 800, -32, 0), (881, 822, -32 + 44, 0), False),                         # SHUTTER, in the booth
            ((1399, 776, G, 180), (1407, 776, G + 44, 180), False)):                      # BOOTH DOOR
        t = "T" if then else ""
        d.put("stool" + t, sx, sy, sz, sa, then)
        d.put("rackcards" + t, cx, cy, cz, ca, then)


def end(d):
    d.put("c_cage1", 1, 300, 44, 0)
    d.put("feedtray", 0.5, 240, 0, 0)
    d.put("pole", 1, 140, 70, 0)
    d.put("c_cage2", 700, 511, 44, 270)
    d.put("feedtray", 640, 511.5, 0, 270)
    d.put("pole", 790, 511, 70, 270)
    d.put("reel", 540, 511.5, 52, 270)
    # the sign of slowness: the torn sack on its shelf, its grain hanging on the way down (slow.zs's own rule), the heap
    x, y = 400, 511.5
    d.put("sacks", x, y, 0, 270, reach=220)
    d.put("heap", x - 12, y - TEAR - 2.5, 0, 270)
    d.leak(x - 12, y - TEAR - 2.5, SHELF_Z - 3, 1)
    d.light(x - 12, y - 70, 130, 150, (180, 160, 120))


def joins(d):
    import map_borrowed as B
    x1, y1, x2, y2 = B.PASS45
    d.z = B.Z4
    d.put("p_house", x1 + 300, y2 - 1, 66, 270, reach=100)
    for i in range(4):
        lamp(d, x1 + 144 + 256 * i, y2 - 1, 122, 270)
    trolley_at(d, x1 + 400, y1 + 0.5, 0, 90)
    d.put("pole", x1 + 560, y1 + 1, 66, 90)
    d.z = B.Z5
    ax1, ay1, ax2, ay2 = B.PASS_B
    lamp(d, ax2 - 1, ay2 - 32, 104, 180)
    lamp(d, ax2 - 1, (ay1 + ay2) / 2, 104, 180)
    d.put("p_only", ax2 - 1, ay2 - 150, 56, 180)
    d.put("reel", ax2 - 0.5, ay2 - 250, 52, 180)
    cx1, cy1, cx2, cy2 = B.PASS_C
    for i in range(3):
        lamp(d, cx1 + 144 + 256 * i, cy2 - 1, 104, 270)
    d.put("p_cages", cx1 + 272, cy2 - 1, 60, 270, reach=95)
    sx1, sy1, sx2, sy2 = B.START_E
    d.put("p_cages", sx1 + 120, sy2 - 1, 62, 270, reach=95)
    lamp(d, sx1 + 120, sy2 - 1, 110, 270)
    # the hatch, its boot rack; the way out
    d.z = 0
    d.put("p_leave", 256, 5, 9, 90, reach=80)
    d.put("boots", 420, 0.5, 0, 90)
    d.put("p_boots", 420, 1, 46, 90)
    d.z = B.ZE
    wx1, wy1, wx2, wy2 = B.WAY_OUT
    d.put("p_out", wx1 + 1, wy2 - 120, 62, 0)
    lamp(d, wx1 + 1, wy2 - 120, 108, 0)
    lamp(d, wx1 + 1, wy1 + 60, 108, 0)
    d.put("p_collect", wx2 - 1, (B.RACK[1] + B.RACK[3]) / 2, 9, 180, reach=85)
