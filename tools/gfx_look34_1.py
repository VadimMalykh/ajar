"""MAP34's look 1, "the proving ground" (PLAN.md, "Look: MAP34 (started 2026-12-27)"): the wing as the Institute's engineers
built it, in the manner of MAP11's Post Box: machine green and cream, brass plates, hazard stripes where a floor ends, gauges,
conduit and bulkhead lamps; NOW the same things rusted under forty years' dust.

A look's module holds (tools/look34.py reads these names and no others):
  NAME       the look's name
  MODELS     name -> (a function that returns a gfx_look34.Mesh, "" | "bright" (lit whatever the room's light) | "clear"
             (glass)); at most 52 of them used at once. A Part's put(name, ..) finds a name here first
  REPLACE    name of one of gfx_look34.BASE's bodies -> a function of its own for it, put where the base puts it
  LIPS       (may be left out) age 2 THEN, 3 NOW -> a function returning (material, height): the nosing of steps' and pits' sides
  PICS       (may be left out) "flats/J41...png" or "textures/J41...png" -> a function of the package's pictures, bytes
  spec(d), rig(d), end(d), joins(d)     one for each group, each handed the group's Part when the base is done: d.put(name, x,
             y, z, angle, then=, reach=), d.light(..), d.sector(x, y).  The groups' own coordinates: spec, rig and end those of
             map_spec.py, map_rig.py, map_end.py (z over that room's floor); joins the map's (d.z set by hand)"""
import math

from gfx_look28 import mix, mul, vn
from gfx_look34 import (BLACK, BRASS, CREAM, DUST, GREEN, INK, IRON, RUST, STEEL, WHITE, YELLOW, Mesh, aged, board, feed, lens,
                        metal, plain, riveted, stripes, wood)

NAME = "the proving ground"
MODELS = {}
LIPS = {2: lambda: (stripes(wide=8), 10), 3: lambda: (stripes(now=True, wide=8), 10)}


def body(name, how=""):
    def f(fn):
        MODELS[name] = (fn, how)
        return fn
    return f


REPLACE = {
    "pipe": lambda: feed(False, GREEN, band=[((8, 0, 24), (8, 0, 30)), ((8, 0, 62), (8, 0, 68)), ((56, 0, 88), (62, 0, 88)), ((110, 0, 88), (116, 0, 88)),
                                             ((128, 44, 88), (128, 50, 88))]),
    "pipenow": lambda: feed(True, mix(GREEN, RUST, 0.35), band=[((8, 0, 24), (8, 0, 30)), ((8, 0, 62), (8, 0, 68)), ((52, 0, 88), (58, 0, 88))], end=66),
}


# --- plates: brass or enamel, sized to their walls ---------------------------------------------------------------------
def plate(name, w, h, lines, base=BRASS, ink=INK, now=True, k=4):
    def f():
        m = Mesh(min(k, 500 / w), now)
        m.box(0, -w / 2, 0, 1.2, w / 2, h, {"f": board(lines, base, ink, now=now), "*": metal(mul(base, 0.7), now)}, faces="flrtd", edge=False)
        return m
    MODELS[name] = (f, "")


ENAMEL = (226, 220, 200)
plate("p_specimen", 84, 30, (("SPECIMEN", 9), ("KEEP BACK", 7)), YELLOW)
plate("p_shutter1", 88, 14, (("BLAST SHUTTER 1", 6.5),), ENAMEL)
plate("p_shutter2", 88, 14, (("BLAST SHUTTER 2", 6.5),), ENAMEL)
plate("p_feed", 40, 26, (("FEED", 7), ("KEEP OPEN", 4.4)), YELLOW)
plate("p_feedT", 40, 26, (("FEED", 7), ("KEEP OPEN", 4.4)), YELLOW, now=False)
plate("p_drop", 74, 26, (("DANGER", 9), ("DEEP PIT", 6)), YELLOW)
plate("p_cage1", 92, 26, (("CAGE 1", 9), ("LIVE ROCKETS", 6)), YELLOW)
plate("p_cage2", 92, 26, (("CAGE 2", 9), ("LIVE ROCKETS", 6)), YELLOW)
for _c in "ABC":
    plate("p_latch" + _c, 64, 11, ((f"LATCH {_c}", 6.4),), BRASS)
plate("p_rig", 124, 26, (("TEST RIG >", 14),), ENAMEL, (28, 52, 44))
plate("p_slow", 146, 26, (("SLOW HALL >", 14),), ENAMEL, (28, 52, 44))
plate("p_out", 118, 26, (("< WAY OUT", 14),), ENAMEL, (28, 52, 44))
plate("p_arms", 150, 22, (("COLLECT YOUR ARMS", 9),), BRASS)
plate("p_armoury", 118, 20, (("ARMOURY", 11),), BRASS)


# --- stripes -------------------------------------------------------------------------------------------------------------
def strip(long):
    """A painted band along a floor's edge, 9 wide: the thing on the edge, the band to its front, `long` along it."""
    def f():
        m = Mesh(2, True)
        m.quad([(0, -long / 2, 0.35), (0, long / 2, 0.35), (9, long / 2, 0.35), (9, -long / 2, 0.35)], long, 9, stripes(now=True, wide=8), edge=False, n=(0, 0, 1), shade=0.92)
        return m
    return f


for _w in (64, 32, 16):
    MODELS[f"strip{_w}"] = (strip(_w), "")


def jamb(high):
    def f():
        m = Mesh(2, True)
        m.box(0, -4, 0, 2.5, 4, high, stripes(now=True, wide=7), faces="flrt")
        return m
    return f


MODELS["jamb"] = (jamb(112), "")
MODELS["jambL"] = (jamb(88), "")


# --- instruments ---------------------------------------------------------------------------------------------------------
def dial(m, x, y, z, r, now, hand=90, c=CREAM):
    """A pressure gauge on a panel's face x: a brass rim, a scale over the top of a fan, a needle from its foot (`hand`: 90
    upright, 30..150), the lower third its maker's plate. (Nothing of a clock's face: no ring of marks, one short needle.)"""
    face = mix(c, (150, 132, 96), 0.55) if now else c

    def f(u, v, w, h, s):
        a, b = (u - w / 2) / r, (h / 2 - v) / r + 0.36                      # from the needle's foot
        d, t = math.hypot(a, b), math.degrees(math.atan2(b, a))
        q = face
        if b < 0.06:
            q = mul(IRON, 1.0 if b > -0.02 else 0.75)
        elif 0.94 < d < 1.12 and 28 < t < 152:
            q = (150, 48, 34) if t < 52 else INK if (t + 3) % 14 < 6 or d > 1.07 else face
        th = math.radians(hand)
        p, o = a * math.cos(th) + b * math.sin(th), -a * math.sin(th) + b * math.cos(th)
        if 0 < p < 0.98 and abs(o) < 0.055:
            q = INK
        return aged(q, u, v, s, 0.1, 0.4) if now else q
    m.tube((x, y, z), (x + 1.6, y, z), r + 0.9, metal(mix(BRASS, RUST, 0.4) if now else BRASS, now, 0.3), n=16)
    m.disc((x + 1.75, y, z), (1, 0, 0), r, f, n=16, k=5)


def lever_(m, x, y, z, now, up=True):
    m.box(x, y - 2, z - 7, x + 0.8, y + 2, z + 7, plain(BLACK))
    m.tube((x, y, z), (x + 6, y, z + (6 if up else -6)), 0.8, metal(STEEL, now, 0.8), n=7)
    m.ball((x + 6.4, y, z + (6.6 if up else -6.6)), 1.8, metal((120, 44, 34) if now else (170, 52, 40), now, 0.4))


def gauges(now):
    """The feed's gauge board, 60 wide, 58 high: three gauges, two cocks, its plate."""
    m = Mesh(3, now, 0.3 if now else 0)
    m.box(0, -30, 0, 4, 30, 58, riveted(GREEN, now, 9, 2.6, 0.9, 0.5))
    dial(m, 4, 0, 40, 11, now, 38 if now else 104)
    dial(m, 4, -19.5, 21, 7.4, now, 148 if now else 96)
    dial(m, 4, 19.5, 21, 7.4, now, 144 if now else 78)
    for y in (-5, 5):
        m.tube((4, y, 14), (9, y, 14), 1.3, metal(BRASS, now, 0.6), n=8)
        m.box(8, y - 0.9, 9.5, 9.6, y + 0.9, 18.5, metal((150, 50, 38), now, 0.6))
    m.box(4, -16, 2, 4.6, 16, 8.4, {"f": board((("FEED LINE", 3.4),), BRASS, now=now, pad=1), "*": metal(BRASS)}, faces="f", edge=False, k=6)
    m.tube((2, 0, 58), (2, 0, 72), 1.6, metal(BRASS, now, 0.6), n=8)
    return m


MODELS["gauges"] = (lambda: gauges(True), "")
MODELS["gaugesT"] = (lambda: gauges(False), "")


@body("bench")
def bench():
    """The keeper's bench against H's south wall, 132 long, 30 deep, 33 high: drawers, a vice, a log, a feed bucket."""
    m = Mesh(2, True, 0.5)
    w, dk = wood((116, 82, 50), True, 7.5), wood((86, 62, 40), True, 9)
    m.box(1, -66, 30, 31, 66, 33.5, w)
    for y in (-62, -12, 38, 58):
        m.box(3, y, 0, 28, y + 4, 30, dk, faces="fblr")
    for y in (-58,):
        for i in range(3):
            m.box(27, y, 3 + 9 * i, 29.4, y + 46, 11.4 + 9 * i, wood((104, 74, 46), True, 12))
            m.box(29.4, y + 18, 6 + 9 * i, 30.6, y + 28, 8 + 9 * i, metal(BRASS, True, 0.5))
        m.box(3, y, 2, 27, y + 46, 30, dk, faces="b")
    m.box(4, -8, 7, 27, 40, 9, dk)                                                              # its shelf, two tins on it
    for y, r, c in ((2, 5.5, CREAM), (17, 6.5, GREEN)):
        m.tube((15, y, 9), (15, y, 22), r, metal(c, True, 0.7), n=12)
    m.box(12, 44, 33.5, 27, 58, 37, metal(IRON, True, 0.8))                                      # the vice
    m.box(18, 45, 37, 21, 57, 43, metal(IRON, True, 0.8))
    m.box(24, 45, 36, 27, 57, 43, metal(IRON, True, 0.8))
    m.tube((27, 51, 39), (37, 51, 39), 1.3, metal(STEEL, True, 0.8), n=8)
    m.tube((36, 45, 39), (36, 57, 39), 0.8, metal(STEEL, True, 0.8), n=6)

    def page(u, v, wd, h, s):
        c = (196, 184, 150)
        if 1.2 < u % (wd / 2) < wd / 2 - 1.4 and 2 < v < h - 1.5 and v % 1.6 < 0.5 and vn(u, v, 1.1, 1.6, 5) > 0.35:
            c = (84, 76, 66)
        if abs(u - wd / 2) < 0.4:
            c = (120, 108, 84)
        return mix(c, DUST, 0.35 * vn(u, v, 5, 5, 8))
    m.box(9, -38, 33.5, 23, -18, 35, {"t": page, "*": plain((120, 60, 44))}, k=5, edge=False)      # the log, open
    m.tube((13, 14, 33.5), (13, 14, 44), 7, metal(STEEL, True, 0.7), r2=8.4, n=14, caps=False)     # the bucket
    m.disc((13, 14, 40), (0, 0, 1), 7.6, plain((58, 44, 32), 0.3), n=14)
    m.box(5, -62, 33.5, 11, -54, 34.6, metal(IRON, True, 0.6))                                     # its lamp, dead
    m.tube((8, -58, 34), (8, -58, 52), 0.9, metal(BRASS, True, 0.6), n=7)
    m.tube((8, -58, 52), (15, -56, 55), 0.9, metal(BRASS, True, 0.6), n=7)
    m.tube((16, -56, 56.5), (18.5, -55.5, 51), 1.8, metal(GREEN, True, 0.6), r2=5.6, n=12, caps=False)
    return m


@body("board")
def noticeboard():
    """Over the bench: a board with the keeper's sheets and keys' hooks, 84 by 44."""
    m = Mesh(3, True, 0.2)
    cork = lambda u, v, w, h, s: mul((128, 98, 64), 0.8 + 0.3 * vn(u, v, 2, 2, s) + 0.1 * vn(u, v, 11, 9, s + 1))   # noqa: E731
    m.box(0, -42, 0, 1.5, 42, 44, cork)
    fr = wood((84, 60, 38), True, 30)
    for a, b, c, d in ((-44, 44, 42, 46), (-44, 44, -2, 2), (-44, -40, 2, 42), (40, 44, 2, 42)):
        m.box(0, a, c, 3, b, d, fr, faces="flrtd")

    def sheet(title, rows):
        def f(u, v, w, h, s, k):
            c = mix((206, 194, 158), (150, 128, 86), 0.5 * vn(u, v, 6, 7, s))
            return c
        t = board(((title, 3.0),) + tuple((r, 2.1) for r in rows), (204, 192, 156), (52, 46, 40), (190, 176, 140), True, 1.0, 0.05)
        return t
    for y, z, w, h, t, rows in ((-36, 8, 30, 30, "FEEDING", ("06.00 ONE CAN", "12.00 ONE CAN", "18.00 ONE CAN")), (-2, 14, 24, 24, "IN HERE", ("NO RUNNING", "NO SHOUTING")),
                                (25, 6, 13, 18, "KEYS", ("ASK",))):
        m.box(1.6, y, z, 1.9, y + w, z + h, {"f": sheet(t, rows), "*": plain((180, 168, 136))}, faces="f", edge=False, k=6)
    for i in range(3):
        m.tube((1.5, 27 + 4 * i, 34), (4, 27 + 4 * i, 34.5), 0.5, metal(BRASS, True), n=6)
    m.tube((3.6, 31, 33.5), (3.6, 31.6, 27), 0.6, metal(STEEL, True, 0.6), n=6)
    return m


@body("panel")
def panel():
    """The booth's lever panel, 84 wide, z 0..66: six levers under the posts' names, three gauges, a lamp each."""
    m = Mesh(3, True, 0.2)
    m.box(0, -42, 0, 6, 42, 66, riveted(GREEN, True, 11, 2.6, 0.9, 0.4))
    m.box(6, -39, 40, 6.8, 39, 63, metal(CREAM, True, 0.3), faces="flrtd")
    for i, (y, hand) in enumerate(((-26, 146), (0, 100), (26, 40))):
        dial(m, 6.8, y, 51.5, 8.6, True, hand)
    for i in range(6):
        y = -32.5 + 13 * i
        lever_(m, 6, y, 19, True, i not in (1, 4))
        m.tube((6, y, 33), (7.4, y, 33), 2.0, metal(BRASS, True, 0.5), n=9, capmat=plain((74, 66, 50)))
    m.box(6, -20, 2, 6.6, 20, 8, {"f": board((("RIG CONTROL", 3.6),), BRASS, now=True, pad=1), "*": metal(BRASS)}, faces="f", edge=False, k=6)
    for y in (-30, 0, 30):
        m.tube((3, y, 66), (3, y, 78), 1.6, metal(STEEL, True, 0.5), n=7)
    return m


# --- conduit and lamps ---------------------------------------------------------------------------------------------------
@body("conduit")
def conduit():
    """Two pipes along a wall, 128 long, on three brackets; the thing in its middle."""
    m = Mesh(2, True, 0.25)
    m.tube((4, -64, 3), (4, 64, 3), 2.6, metal(GREEN, True, 0.5), n=9, caps=False)
    m.tube((3, -64, -4), (3, 64, -4), 1.6, metal(STEEL, True, 0.6), n=8, caps=False)
    for y in (-48, 0, 48):
        m.box(0, y - 2, -8, 7.4, y + 2, 7.4, metal(IRON, True, 0.5))
    m.tube((4, 30, 3), (4, 34, 3), 3.5, metal(IRON, True, 0.5), n=9)
    return m


@body("cage")
def cage():
    """A bulkhead lamp's iron: a long box on the wall, 26 wide and 13 high, three hoops over its glass."""
    m = Mesh(3, True, 0.2)
    m.box(0, -13, -6.5, 2.4, 13, 6.5, metal(GREEN, True, 0.4))
    ir = metal(STEEL, True, 0.4)
    for y in (-7, 0, 7):
        m.path([(2.4, y, -5.4), (7.6, y, -4), (7.6, y, 4), (2.4, y, 5.4)], 0.5, ir, n=5)
    m.tube((7.8, -11, 0), (7.8, 11, 0), 0.45, ir, n=5)
    m.tube((1.2, 0, 6.5), (1.2, 0, 16), 1.1, metal(STEEL, True, 0.5), n=6)
    return m


def bulb(c):
    def f():
        m = Mesh(3)
        m.box(2.4, -10.5, -3.8, 6.6, 10.5, 3.8, lens(c), edge=False, shade=1.0, n=(0.42, -0.36, 0.83))
        return m
    return f


MODELS["bulb"] = (bulb((255, 226, 160)), "bright")
MODELS["amber"] = (bulb((255, 170, 60)), "bright")


# --- the end's leak ----------------------------------------------------------------------------------------------------------
LEAK_Z = 226


@body("leakpipe")
def leakpipe():
    """From the hall's north wall 196 south under the ceiling to a valve that weeps; the thing under the valve (its middle at
    0, 0), the wall to the north (+x here), the floor at 0."""
    m = Mesh(2, True, 0.25)
    p, ir = metal(mix(GREEN, IRON, 0.35), True, 1.0), metal(IRON, True, 0.8)
    z = LEAK_Z
    m.tube((0, 0, z), (212, 0, z), 5, p, n=12)
    for x in (6, 70, 140):
        m.tube((x - 2, 0, z), (x + 2, 0, z), 6.6, ir, n=12)
    m.tube((208, 0, z), (212, 0, z), 11, riveted(IRON, True, 6, 1.6, 0.8, 0.8), n=14)
    for x in (40, 160):
        m.tube((x, 0, z), (x, 0, 256), 1.2, ir, n=6)
        m.tube((x - 1.5, 0, z), (x + 1.5, 0, z), 6.2, ir, n=12)
    m.ball((-3, 0, z), 8.2, metal(mix(BRASS, RUST, 0.55), True, 1.0), n=12, m=8)
    m.tube((-3, 0, z - 6), (-3, 0, z - 13), 3.4, ir, r2=2.4, n=9)
    m.tube((-3, 0, z + 6), (-3, 0, z + 12), 1.2, ir, n=7)
    m.tube((-3, -8, z + 12), (-3, 8, z + 12), 1.1, metal((130, 46, 36), True, 0.8), n=7)
    m.ball((-3, 0, z - 13), 2.6, plain((150, 190, 214), 0.1), squash=(1, 1, 1.4))
    return m


@body("puddle", "clear")
def puddle():
    m = Mesh(2)

    def f(u, v, w, h, s):
        a, b = u / w * 2 - 1, v / h * 2 - 1
        t = math.atan2(b, a)
        d = math.hypot(a, b) / (0.74 + 0.13 * math.sin(3 * t + 1) + 0.09 * math.sin(5 * t))
        if d > 1:
            return (0, 0, 0, 0)
        c = mix((36, 50, 66), (66, 88, 110), vn(u, v, 17, 9, 4))
        r = math.hypot(a * w / 2, b * h / 2)
        if r < 26 and r % 8 < 1.3:                                        # the rings of the drops
            c = mix(c, (190, 214, 232), 0.75 - r / 48)
        elif d > 0.94:
            c = mix(c, (150, 176, 198), 0.6)
        elif (u + 2 * v) % 41 < 3 and vn(u, v, 13, 9, 7) > 0.5:
            c = (150, 178, 204)
        return (*c, 205)
    m.quad([(-44, -58, 0.45), (-44, 58, 0.45), (44, 58, 0.45), (44, -58, 0.45)], 116, 88, f, edge=False, n=(0, 0, 1), shade=1.0)
    return m


# =====================================================================================================================
# the four groups
# =====================================================================================================================
def lamp(d, x, y, z, ang, then=False, colour="bulb", radius=112, light=(190, 170, 128)):
    """A bulkhead lamp on a wall, lit."""
    d.put("cage", x, y, z, ang, then)
    d.put(colour, x, y, z, ang, then)
    if radius:
        a = math.radians(ang)
        d.light(x + 14 * math.cos(a), y + 14 * math.sin(a), z, radius, light, then)


def edge(d, x1, y1, x2, y2, ang):
    """The stripes along a floor's edge from (x1, y1) to (x2, y2), on the side `ang`."""
    n = abs(x2 - x1) + abs(y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    a = math.radians(ang)
    at = 0
    while at < n:
        w = next(w for w in (64, 32, 16) if w <= n - at)
        t = at + w / 2
        d.put(f"strip{w}", x1 + ux * t + 0.5 * math.cos(a), y1 + uy * t + 0.5 * math.sin(a), d.over, ang)
        at += w


def spec(d):
    d.over = 0
    # K: the gauges beside the wheel, the plate on the feed, at both times
    for then, t in ((True, "T"), (False, "")):
        d.put("gauges" + t, 890, 161, 38, 90, then)
        d.put("p_feed" + t, 1018, 161, 44, 90, then)
    # H: the keeper's bench and board on the south wall, lamps, the cell's mouths
    d.put("bench", 440, 0.5, 0, 90, reach=70)
    d.place(20302, 440, 16, 0, 0, args=(-1, 0, 15, 34))
    for x in (400, 480):
        d.place(20302, x, 16, 0, 0, args=(-1, 0, 15, 34))
    d.put("board", 440, 1, 58, 90)
    lamp(d, 440, 1, 128, 90)
    lamp(d, 1, 560, 118, 0)
    for y, ang, py in ((895, 270, 880), (993, 90, 1010)):                 # the cell's two mouths
        for x in (331, 437):
            d.put("jamb", x, y, 0, ang)
        edge(d, 336, y, 432, y, ang)
    d.put("p_specimen", 496, 895, 60, 270)
    d.put("p_specimen", 496, 993, 60, 90)
    d.put("p_shutter1", 767, 288, 102, 180)
    d.put("p_shutter2", 384, 1631, 102, 270)
    lamp(d, 639, 1200, 118, 180)
    lamp(d, 200, 1631, 118, 270)


def rig(d):
    d.over = 0
    for x1, y1, x2, y2, ang in ((544, 896, 544, 1472, 180), (0, 896, 192, 896, 90), (320, 896, 544, 896, 90),          # N
                                (0, 576, 192, 576, 270), (320, 576, 704, 576, 270),                                    # M
                                (784, 576, 1136, 576, 270),                                                            # Q
                                (864, 896, 864, 1472, 0)):                                                             # F
        edge(d, x1, y1, x2, y2, ang)
    d.put("panel", 881, 824, -32 + 26, 0)
    for x in (180, 440, 860, 1130):                                       # the galleries' signal lamps
        lamp(d, x, 1599, 96 + 92, 270, colour="amber", radius=96, light=(255, 180, 90))
    for x in (560, 900, 1150):
        lamp(d, x, 1, 96 + 92, 90, colour="amber", radius=0)
    lamp(d, 1407, 640, 96 + 92, 180, colour="amber", radius=96, light=(255, 180, 90))
    lamp(d, 1, 400, 120, 0)
    d.put("p_drop", 1, 480, 60, 0)
    d.put("conduit", 1, 416, 150, 0, reach=70)
    d.put("conduit", 1, 288, 150, 0, reach=70)


def end(d):
    d.over = 0
    for y in (203, 277):
        d.put("jamb", 1, y, 0, 0)
    edge(d, 1, 208, 1, 272, 0)
    d.put("p_cage1", 1, 240, 134, 0)
    for x in (611, 669):
        d.put("jamb", x, 511, 0, 270)
    edge(d, 616, 511, 664, 511, 270)
    d.put("p_cage2", 640, 511, 134, 270)
    d.put("p_latchA", 1279, 256, 2.5, 180)
    for y in (203.5, 308.5):
        d.put("jambL", 1279, y, 16, 180)
    d.put("p_latchB", 1376, 927, 2.5, 270)
    for x in (1323.5, 1428.5):
        d.put("jambL", x, 927, 16, 270)
    from map_end import latch_c_y
    cy = latch_c_y()
    d.put("p_latchC", 1631, cy, 2.5, 180)
    # 5: the leak: the pipe from the north wall, its valve over (400, 300), the drops, their puddle
    d.put("leakpipe", 400, 300, 0, 90, reach=230)
    d.put("puddle", 400, 297, 0, 90)
    d.leak(400, 297, LEAK_Z - 15)
    d.light(400, 285, 150, 150, (150, 180, 220))


def joins(d):
    import map_borrowed as B
    x1, y1, x2, y2 = B.PASS45
    d.z = B.Z4
    n = int((x2 - x1 - 64) // 128)
    for i in range(n):
        d.put("conduit", x1 + 96 + 128 * i, y2 - 1, 134, 270, reach=70)
    for i in range(4):
        lamp(d, x1 + 160 + 256 * i, y2 - 1, 112, 270)
    d.put("p_rig", x1 + 288, y2 - 1, 62, 270)
    d.z = B.Z5
    ax1, ay1, ax2, ay2 = B.PASS_B
    lamp(d, ax2 - 1, ay2 - 32, 96, 180)
    lamp(d, ax2 - 1, (ay1 + ay2) / 2, 96, 180)
    for i in range(3):
        d.put("conduit", ax2 - 1, ay1 + 200 + 128 * i, 114, 180, reach=70)
    cx1, cy1, cx2, cy2 = B.PASS_C
    for i in range(6):
        d.put("conduit", cx1 + 80 + 128 * i, cy2 - 1, 114, 270, reach=70)
    for i in range(3):
        lamp(d, cx1 + 144 + 256 * i, cy2 - 1, 94, 270)
    d.put("p_slow", cx1 + 272, cy2 - 1, 58, 270)
    sx1, sy1, sx2, sy2 = B.START_E
    d.put("p_slow", sx1 + 130, sy2 - 1, 62, 270)
    lamp(d, sx1 + 130, sy2 - 1, 104, 270)
    # the hatch, the way out
    d.z = 0
    d.put("p_armoury", 256, 5, 9, 90)
    d.z = B.ZE
    wx1, wy1, wx2, wy2 = B.WAY_OUT
    d.put("p_out", wx1 + 1, wy2 - 120, 62, 0)
    lamp(d, wx1 + 1, wy2 - 120, 104, 0)
    lamp(d, wx1 + 1, wy1 + 60, 104, 0)
    d.put("p_arms", wx2 - 1, (B.RACK[1] + B.RACK[3]) / 2, 9, 180)
