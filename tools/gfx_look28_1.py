"""MAP28's look 1, "Brick" (tools/look28.py says what the slots are; PLAN.md "Look: MAP28"): an engineer's culvert, the
cellar's vaults in red brick and limewash, the backs of the works, windows on the night, a parcels office."""
import math

from ajarthen import NOW, THEN
from gfx_look28 import (BLUE, LIME, RED, Pic, boards, bond, cloud, cloud2, dirt, flags, from_png, mix, mul, rnd, round_bar,
                        runs, soft, vn, vn2)

NAME = "Brick"

IRON = (58, 60, 64)
RUST = (128, 70, 38)
WASH = (206, 200, 184)                   # limewash
STONE = (142, 136, 122)
GLOW = (255, 214, 130)
SOOT = (40, 36, 36)
MOSS = (72, 92, 48)


# =====================================================================================================================
# plain brick, and what the walls share
# =====================================================================================================================
def salts(x, y, c, seed, amount=0.4, cell=9, per=64):
    """White bloom on the brick: grainy, thicker along the joints, never one smooth cloud."""
    n = soft((cloud(x, y, cell, seed, per) - 0.55) * 4) * (0.25 + 0.75 * vn(x, y, 1, 1, seed + 5, per)) * (0.45 + 0.55 * vn(x, y, 4, 2.5, seed + 6, per))
    return mix(c, (186, 176, 160), amount * n)


def red(x, y, phase=0, seed=1, soot=0.3, per=64, **k):
    return dirt(x + phase, y, bond(x, y, RED, seed, phase, per=per, **k), 40 + seed, soot)


def blue(x, y, phase=0, seed=2, **k):
    return bond(x, y, BLUE, seed, phase, mortar=(112, 110, 108), var=0.16, **k)


def plain(h, base=RED, seed=1, soot=0.3, age=0.0, damp=0.0):
    def make(out):
        def f(x, y, o):
            c = dirt(x, y, bond(x, y, base, seed, age=age), 40 + seed, soot)
            if damp:
                c = mix(c, (52, 60, 44), damp * soft((cloud(x, y, 20, 77) - 0.4) * 3))
                r = runs(x, y % 96, 79)
                c = mix(c, (196, 190, 176), 0.35 * r)
            return c
        return Pic(64, h).paint(f)
    return make


# =====================================================================================================================
# THE ROAD
# =====================================================================================================================
def road_rgb(x, y, phase=0):
    """The culvert's wall: 84 of it seen under the arch's bands; the lowest 18 (and what is below) blue brick, its top
    course laid on edge."""
    if y < 66:
        c = red(x, y, phase, soot=0.4)
        c = mul(c, 1.0 - 0.30 * soft((14 - y) / 14))                           # soot under the arch
        return salts(x + phase, y, c, 61, 0.55 * soft((y - 30) / 30))
    c = blue(x, y, phase, top=66)
    if y < 67:
        c = mul(c, 1.25)
    c = mix(c, (56, 66, 48), 0.55 * soft((y - 72) / 14) * (0.4 + 0.6 * vn(x + phase, y, 8, 6, 63)))      # damp at the foot
    return c


def road_wall(out):
    return Pic(64, 96).paint(lambda x, y, o: road_rgb(x, y))


FIGURES = {"1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
           "2": [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
           "3": [".###.", "#...#", "....#", "..##.", "....#", "#...#", ".###."],
           "4": ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."],
           "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
           "6": [".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."]}


def tally(n, phase):
    """A white figure painted on the brick through a stencil: a disc of black first."""
    def make(out):
        p = Pic(32, 96).paint(lambda x, y, o: road_rgb(x, y, phase))
        cx, cy, r = 16, 44, 12

        def ground(x, y, o, d):
            thin = vn(x, y, 1.5, 1.5, 90 + n)
            return mix(o, (34, 34, 36), 0.86 if thin > 0.2 else 0.5)
        p.disc(cx, cy, r, ground)

        def ring(x, y, o):
            d = math.hypot(x - cx, y - cy)
            return mix(o, (222, 218, 204), 0.85) if r - 1.6 <= d <= r - 0.6 and vn(x, y, 1.5, 1.5, 95) > 0.18 else None
        p.paint(ring)
        g = FIGURES[str(n)]
        for j, row in enumerate(g):
            for i, ch in enumerate(row):
                if ch == "#":
                    x, y = cx - 5 + i * 2, cy - 7 + j * 2
                    p.paint(lambda u, v, o: mix(o, (228, 224, 210), 0.92 if vn(u, v, 1.2, 1.2, 97 + n) > 0.2 else 0.45), (x, y, x + 2, y + 2))
        return p
    return make


def road_step(out):
    """The bands' faces: a course of headers on edge, its foot the arris."""
    def f(x, y, o):
        i = math.floor(x / 4)
        u, v = x - 4 * i, y % 6
        if u < 0.5 or v < 0.5:
            return mul(LIME, 0.55)
        c = mul(RED, 0.80 + 0.3 * rnd(i, int(y // 6), 8))
        return mul(c, 0.72 if v > 5.4 else 1.1 if u < 1 else 0.98)
    return Pic(64, 12).paint(f)


def soffit(out):
    """The arch's underside: stretchers along x, sooty."""
    def f(x, y, o):
        j = math.floor(y / (16 / 3))
        v = y - j * 16 / 3
        u = (x + (j % 2) * 32 / 3) % (64 / 3)
        i = math.floor((x + (j % 2) * 32 / 3) / (64 / 3)) % 3
        if u < 0.5 or v < 0.5:
            c = mul(LIME, 0.5)
        else:
            c = mul(RED, 0.72 + 0.26 * rnd(i, j, 12))
            if v < 1 or u < 1:
                c = mul(c, 1.12)
        c = mul(c, 1 - 0.42 * soft((cloud2(x, y, 32, 14) - 0.3) * 2))
        return mix(c, (184, 178, 164), 0.35 * soft((cloud2(x, y, 16, 19) - 0.6) * 5) * vn2(x, y, 1, 20) * (0.3 + vn2(x, y, 4, 21)))
    return Pic(64, 64).paint(f)


def headers(out):
    """The bands' undersides: bricks on edge, both ways alike."""
    def f(x, y, o):
        u, v = x % 4, y % (32 / 3)
        i, j = math.floor(x / 4), math.floor(y / (32 / 3))
        if u < 0.5 or v < 0.5:
            return mul(LIME, 0.5)
        return mul(RED, (0.74 + 0.3 * rnd(i, j, 22)) * (1.1 if u < 1 else 0.95) * (1 - 0.3 * cloud2(x, y, 16, 23)))
    return Pic(64, 64).paint(f)


ROWS = [(24, [28, 36]), (20, [40, 24]), (20, [22, 26, 16])]


def road_floor(out):
    def f(x, y, o):
        c = flags(x, y, STONE, 31, ROWS)
        w = cloud2(x, y, 32, 35)
        c = mul(c, 0.96 - 0.28 * soft((w - 0.45) * 3))                          # worn hollows, wet
        return mix(c, (70, 84, 92), 0.25 * soft((w - 0.62) * 6))
    return Pic(64, 64).paint(f)


def kerb(out):
    """Blue brick on edge at the channel: columns 0..8 run along y, rows 48..56 along x (where the kerb lies)."""
    def f(x, y, o):
        a = y if x < 8 and not 48 <= y < 56 else x
        b = x if x < 8 and not 48 <= y < 56 else y - 48
        i, u = math.floor(a / 4), a % 4
        if u < 0.5:
            return (58, 58, 60)
        c = mul(BLUE, 0.92 + 0.34 * rnd(i, 3, 41))
        if u < 1 or b % 8 < 0.5:
            c = mul(c, 1.35)
        if b % 8 > 7.4:
            c = mul(c, 1.3)
        return mul(c, 0.9 + 0.2 * vn2(x, y, 4, 43))
    return Pic(64, 64).paint(f)


def kerb_side(out):
    def f(x, y, o):
        u = x % 4
        c = (54, 54, 58) if u < 0.5 else mul(BLUE, 0.8 + 0.3 * rnd(math.floor(x / 4), 3, 41))
        return mul(mix(c, (44, 58, 42), 0.75 * soft((y - 2) / 5)), 1.3 if y < 0.5 else 1)
    return Pic(64, 8).paint(f)


def cable(out):
    """The cable's side: black rubber, a light along its upper edge, a lead clip's tape now and then."""
    def f(x, y, o):
        c = mul((46, 46, 50), 1.7 if 0.4 < y < 1 else 1.0 if y < 2 else 0.6)
        return mix(c, (120, 120, 118), 0.6) if 30 < x < 31.5 else c
    return Pic(64, 3).paint(f)


def flat_iron(c=IRON, seed=3):
    return lambda out: Pic(64, 64).paint(lambda x, y, o: mul(c, 0.85 + 0.3 * vn2(x, y, 4, seed)))


def bracket(out):
    """An iron bracket with its bolts: front (0..3) and cheeks."""
    p = Pic(8, 10).paint(lambda x, y, o: mul(IRON, 1.35 if y < 0.5 or x < 0.5 else 0.6 if y > 9.4 else 1.0))
    p.rect(1, 1.5, 2.5, 3, (150, 150, 148))
    p.rect(1, 7, 2.5, 8.5, (140, 140, 138))
    return p


def cage_lamp(out):
    """The bulkhead lamp from the front, 20 by 14: an iron back, the lit glass, the cage's wires over it."""
    p = Pic(20, 14).paint(lambda x, y, o: mul(IRON, 1.4 if y < 0.5 or x < 0.5 else 0.6 if y > 13.4 or x > 19.4 else 0.95))

    def glass(x, y, o):
        d = ((x - 10) / 7.6) ** 2 + ((y - 7) / 4.9) ** 2
        if d > 1:
            return (28, 28, 30) if d < 1.28 else None
        return mix((255, 250, 226), (236, 178, 84), d ** 1.5)
    p.paint(glass)
    wire = (48, 46, 44)
    for x in (4.5, 7.5, 10, 12.5, 15.5):
        p.rect(x - 0.25, 1.5, x + 0.25, 12.5, wire)
    for y in (4.5, 7, 9.5):
        p.rect(2, y - 0.25, 18, y + 0.25, wire)
    for x in (0.75, 18):
        for y in (0.75, 12):
            p.rect(x, y, x + 1, y + 1, (150, 148, 140))
    return p


def _lamps(s_list, z=66):
    return [(s - 10, s + 10, 1, 7, z, z + 14, "AJ281RLP", "AJ281IRN") for s in s_list]


_FIT = [56, 168] + [496 + 112 * k for k in range(8)] + [1384, 1528, 1640]     # (1416 is over the squeeze: beside it)
_HANG = [s for s in range(32, 1650, 64) if all(abs(s - f) > 13 for f in _FIT) and not 1400 < s < 1464]
_TALLY = [(128, 0), (384, 1), (640, 2), (896, 3), (1152, 4), (1472, 5)]        # (s, figure - 1)


def _phase(s):
    """The tile's column at a picture's left end, the picture s..s+32 along the walkway's wall."""
    if s < 352:
        return -(800 + s + 32) % 64
    if s < 1376:
        return -(2448 + s - 352 + 32) % 64
    return -(1152 + s - 1376 + 32) % 64


ROAD = dict(
    wall="AJ281RWL", floor="AJ281RFL", kerb="AJ281RKB", kerbside="AJ281RKS", ceil="AJ281RCE", step="AJ281RST",
    bands=[(10, 6, "AJ281RBA"), (6, 12, "AJ281RBA")], fitting=None,
    floats=[(12, 1652, 2, 4, 61, 64, "AJ281RCB", "AJ281IRN")] + _lamps(_FIT)
           + [(s - 1.5, s + 1.5, 1, 5, 57, 67, "AJ281RBK", "AJ281IRN") for s in _HANG],
    pictures=[(s, 32, f"AJ281RN{n + 1}") for s, n in _TALLY],
    stair=dict(wall="AJ281BRK", side="AJ281BRK", floor="AJ281RFL", ceil="AJ281RCE"))


# =====================================================================================================================
# THE CELLAR
# =====================================================================================================================
def _arch(x, y):
    """The bay's arch at x, y (64 wide, the pier's halves at both ends): "pier", "ring", "over" (the spandrel), "in"
    and for the ring the brick's number."""
    if x < 7 or x > 57:
        return ("pier", 0) if y > 40 else ("over", 0)
    r, cx, cy = 28.0, 32.0, 28.0 + 24.5                                       # (springs at y 40, crown at y 24.5)
    d = math.hypot(x - cx, y - cy)
    if y > 40:
        return ("in", 0)
    if d < r:
        return ("in", 0)
    if d < r + 9:
        return ("ring", math.floor(math.atan2(x - cx, cy - y) * (r + 4) / 3.2 + 100))
    return ("over", 0)


def bay(now):
    def make(out):
        def f(x, y, o):
            k, n = _arch(x, y)
            if k == "in":
                b = bond(x, y, RED, 3, age=0.3 if now else 0)
                d = 1.0
                if now:                                                       # the wash off in sheets, more of it low down
                    s = 0.62 * vn(x, y, 13, 17, 101) + 0.38 * vn(x, y, 5, 5, 102)
                    edge = 0.60 - 0.30 * soft((y - 60) / 70)
                    d = 0.0 if s > edge else 1.0
                    lip = 0 < s - edge < 0.025
                relief = 0.90 if (y % 6) < 0.5 else 1.0
                w = mul(WASH, relief * (0.88 + 0.16 * cloud(x, y, 18, 105)))
                if now:
                    w = mix(w, (150, 140, 116), 0.55 * soft((cloud(x, y, 22, 107) - 0.35) * 2.2))
                    w = mix(w, (118, 96, 66), 0.6 * runs(x, y - 24, 109, length=90))
                else:
                    w = mix(w, (140, 132, 116), 0.5 * soft((y - 126) / 18))      # scuffed at the foot
                c = mix(b, w, d * (0.95 if not now else 0.93))
                if now and lip:
                    c = mul(c, 0.55)
                ring = math.hypot(x - 32, y - 52.5)
                if y <= 40 and ring > 25.5 or y > 40 and (x < 9 or x > 55.5):         # the shade of the arch and the pier
                    c = mul(c, 0.72)
            elif k == "ring":
                t = (math.atan2(x - 32, 52.5 - y) * 32 / 3.2 + 100) % 1
                rad = math.hypot(x - 32, y - 52.5) - 28
                if t < 0.16 or rad < 0.4 or 4.3 < rad < 4.8:
                    c = mul(LIME, 0.6)
                else:
                    c = mul(RED, (0.88 + 0.36 * rnd(n, int(rad > 4.5), 5)) * (1.15 if t < 0.32 else 1.0))
                if rad > 8.4:
                    c = mul(c, 0.6)
            else:
                c = red(x, y, seed=6, soot=0.35, age=0.25 if now else 0)
                if k == "pier":
                    e = 7 - x if x < 7 else x - 57
                    c = mul(c, 1.18 if e < 0.6 else 1.04)
                    if 40 < y < 46:                                             # the springing's stone
                        c = mul(STONE, (1.2 if y < 40.6 else 0.6 if y > 45.4 else 0.95) * (0.9 + 0.2 * vn(x, y, 3, 3, 9)))
            if y > 132 and not now:
                c = mix(mul(c, 0.8), (70, 62, 56), 0.35)
            if now:
                tide = 112 + 3 * vn(x, y, 8, 200, 111)
                if y > tide:
                    c = mix(c, (58, 70, 44), 0.35 + 0.45 * vn(x, y, 6, 5, 113))
                    c = mul(c, 0.86)
                elif y > tide - 5:                                            # the salts it left
                    c = mix(c, (222, 218, 204), 0.75 * vn(x, y, 2, 2, 115) * (1 if y > tide - 2 else 0.5))
            return c
        return Pic(64, 144).paint(f)
    return make


def riser(now):
    """A step of the ramp: its stone nosing, brick under it."""
    def make(out):
        def f(x, y, o):
            if y < 5:
                c = mul(STONE, (1.25 if y < 0.8 else 0.55 if y > 4.4 else 0.95) * (0.88 + 0.24 * vn(x, y, 5, 3, 51)))
                return mul(c, 0.5) if x % 32 < 0.5 else c
            return mul(red(x, y, seed=7, top=5, age=0.3 if now else 0), 0.62 if y < 6.5 else 0.95)
        return Pic(64, 32).paint(f)
    return make


def cellar_floor(now):
    def make(out):
        def f(x, y, o):
            c = flags(x, y, mul(STONE, 0.98), 33, [(22, [34, 30]), (20, [20, 24, 20]), (22, [30, 34])])
            if now:
                c = mix(c, (84, 78, 62), 0.55 * soft((cloud2(x, y, 24, 37) - 0.3) * 2.4))
                c = mix(c, (74, 88, 50), 0.65 * soft((cloud2(x, y, 14, 39) - 0.56) * 5))
                c = mul(c, 0.86)
            else:
                c = mul(c, 1 - 0.22 * soft((cloud2(x, y, 24, 37) - 0.4) * 3))
            return c
        return Pic(64, 64).paint(f)
    return make


def land_floor(now):
    """The hoist's bay (x 880..944, y 3040..3152): flags, an iron-edged channel along it to a grate."""
    def make(out):
        base = cellar_floor(now)(out)

        def f(x, y, o):
            # flats lie by the world: x 880 is column 48, y 3040 (and 3104) row 32
            u = (x - 48) % 64                                                 # 0 at the car's mouth, 64 at the far side
            if 6 <= u < 20:
                if u < 8 or u >= 18:
                    c = mul(RUST if now else IRON, 1.5 if u % 1 < 0.5 and (u < 6.5 or 18 <= u < 18.5) else 1.1)
                    return mul(c, 0.8 + 0.3 * vn2(x, y, 3, 45)) if (y % 16) > 1 else mul(c, 1.5)
                c = mul((38, 36, 34), 0.8 + 0.5 * vn2(x, y, 5, 47))
                if y % 32 < 14:
                    c = (24, 22, 22) if (y % 3.5) < 1.75 else mul(RUST if now else IRON, 1.25)
                return c
            return o
        return base.paint(f)
    return make


def cellar_ceil(now):
    def make(out):
        base = soffit(out)

        def f(x, y, o):
            c = mul(o, 1.08)
            if now:
                c = mix(c, (190, 184, 170), 0.6 * soft((cloud2(x, y, 16, 53) - 0.52) * 4) * vn2(x, y, 1, 54) * (0.3 + vn2(x, y, 4, 55)))
                c = mix(c, (60, 74, 46), 0.5 * soft((cloud2(x, y, 20, 57) - 0.55) * 4))
            return c
        return base.paint(f)
    return make


def hole_edge(out):
    """The fallen bay's edge, 176 from the sky down: turf, earth with roots, the vault's brick broken off at the foot."""
    def f(x, y, o):
        turf = 8 + 3 * vn(x, 0, 4, 1, 71)
        broken = 136 + 9 * vn(x, 0, 11, 1, 73) + 4 * rnd(math.floor(x / 5), 1, 74)
        if y < turf:
            return mul((86, 128, 52), 0.6 + 0.7 * vn(x, y, 1, 4, 75))
        if y > broken:
            c = red(x, y, seed=8, age=0.4)
            return mul(c, 0.55 if y < broken + 1.5 else 1.0)
        c = mix((92, 66, 42), (52, 38, 28), soft((y - 10) / 110))
        c = mul(c, 0.78 + 0.44 * cloud(x, y, 12, 76))
        if vn(x, y, 4, 3, 78) > 0.80:                                        # stones
            c = mul((128, 122, 110), 0.7 + 0.5 * vn(x, y, 1.5, 1.5, 79))
        return mul(c, 0.7) if y < turf + 2 else c
    p = Pic(64, 176).paint(f)
    for k in range(9):                                                         # roots down the earth and over the brick
        x, y, a = 3 + 7 * k, 10 + 14 * rnd(k, 0, 81), 0.0
        end = 96 + 76 * rnd(k, 1, 81)
        while y < end:
            a = 0.7 * a + 1.5 * (rnd(k, int(y), 82) - 0.5)
            nx, ny = x + a, y + 3
            t = max(0.5, 1.5 * (1 - y / 190))
            for q in (-64, 0, 64):
                p.line(x + q, y, nx + q, ny, mul((150, 116, 78), 0.7 + 0.5 * rnd(k, 3, 83)), t)
            if rnd(k, int(y), 84) > 0.85:
                p.line(x, y, x + 5 * (rnd(k, int(y), 85) - 0.5) * 2, y + 7, (118, 90, 60), 0.5)
            x, y = nx % 64, ny
    return p


def fall_side(out):
    """The fallen landing's broken sides, 96 from the top of each block down: the steel floor's torn edge, under it the
    vault's brick as it broke: bricks gone from the face and dark behind, others snapped short, their ends out, black
    where the damp stands in it."""
    def cell(x, y):
        """The bond's brick there: its number, its course, how far in it, its length."""
        j = math.floor((y - 3) / 6)
        L, off = (64 / 3, 0.0) if j % 2 == 0 else (32 / 3, 16 / 3)
        i = math.floor((x - off) / L)
        return i % round(64 / L), j, x - off - i * L, y - 3 - 6 * j, L

    def gone(i, j, L):
        return rnd(i + (9 if L < 12 else 0), j, 141) < (0.40 if j < 2 else 0.24)

    def f(x, y, o):
        lip = 2.2 + 1.6 * vn(x, 0, 5, 1, 143) ** 2 + (1.5 if vn(x, 0, 2.6, 1, 144) > 0.74 else 0)
        if y < lip:                                                          # the plate: rust, its cut edge lit
            return mul(mix(RUST, (72, 46, 36), vn(x, y, 3, 1.5, 145)), 1.5 if y < 0.5 else 0.6 if y > lip - 0.5 else 0.95)
        i, j, u, v, L = cell(x, y)
        c = bond(x, y, RED, 8, top=3.0, age=0.5)
        if j < 0 or gone(i, j, L):                                             # a brick out: the next one in, in the dark
            c = mul(bond(x + 9, y + 2, RED, 147, top=3.0, age=0.5), 0.42)
            c = mul(c, 0.45 + 0.55 * soft(v / 2.5))
        else:
            cut = L * (0.45 + 0.4 * rnd(i, j, 149)) if rnd(i, j, 148) < 0.42 else L
            edge = cut + 1.6 * (vn(x, y, 2, 1.6, 151) - 0.5) * 2
            if cut < L and u > edge:                                          # snapped: the rough break, then the hollow
                c = mul((150, 84, 62), 0.75 + 0.5 * rnd(x * 2, y * 2, 152)) if u < edge + 1.6 else mul(c, 0.40)
        c = mul(c, 1 - 0.45 * soft((lip + 5 - y) / 5))                          # under the plate
        c = mix(c, (46, 44, 36), 0.55 * soft((cloud(x, y, 21, 153) - 0.45) * 3))
        return mix(c, MOSS, 0.45 * soft((cloud(x, y, 13, 155) - 0.58) * 7))
    p = Pic(64, 96).paint(f)
    for k in range(6):                                                       # loose ones, stood out of it aslant
        w, cx, cy, a = 9.5 + 1.5 * rnd(k, 0, 157), 64 * (k + rnd(k, 1, 157)) / 6, 15 + 6 * math.floor(13 * rnd(k, 2, 157)), (rnd(k, 3, 157) - 0.5) * 0.36
        tone = mul(RED, 0.78 + 0.25 * rnd(k, 4, 157))
        for q in (-64, 0, 64):
            _brickbat(p, cx + q, cy, w, 5, a, tone, k)
    return p


def on_brick(name, box, phase):
    """One of the landing's own plates (the call button, the notice) taken off the rock and put on this brick."""
    def make(out):
        o = from_png(out[f"textures/{name}.png"])
        p = Pic(o.uw, 96).paint(lambda x, y, c: red(x, y, phase, seed=9))
        x1, y1, x2, y2 = box
        p.shadow(x1 + 1, y1 + 1, x2 + 1.5, y2 + 2, 0.5)
        for j in range(y1 * 2, y2 * 2):
            for i in range(x1 * 2, x2 * 2):
                p.px[j * p.w + i] = o.px[j * o.w + i]
        return p
    return make


def heap_face(brick):
    """What the fall is made of, seen from the side: this vault's bricks in lumps, or earth with a brick in it."""
    def make(out):
        def f(x, y, o):
            c = mul((92, 74, 54), 0.62 + 0.6 * cloud(x, y, 8, 121))
            return mul(c, 1.2) if y < 1 else c
        p = Pic(64, 64).paint(f)
        for k in range(150 if brick else 34):
            w, h = (9, 3.6) if rnd(k, 0, 123) < 0.6 else (4.6, 3.6)
            cx, cy = 64 * rnd(k, 1, 123), 64 * rnd(k, 2, 123)
            a = (rnd(k, 3, 123) - 0.5) * 1.5
            tone = mul(mix(RED, LIME, 0.35 * rnd(k, 5, 123)), 0.7 + 0.5 * rnd(k, 4, 123))
            for q in (-64, 0, 64):
                _brickbat(p, cx + q, cy, w, h, a, tone, k)
        return p
    return make


def _brickbat(p, cx, cy, w, h, a, tone, k):
    ca, sa = math.cos(a), math.sin(a)

    def f(x, y, o):
        u, v = (x - cx) * ca + (y - cy) * sa, -(x - cx) * sa + (y - cy) * ca
        if abs(u) > w / 2 or abs(v) > h / 2:
            return mul(o, 0.6) if o and abs(u - 0.5) < w / 2 and abs(v - 1) < h / 2 else None
        e = 1.3 if v < -h / 2 + 0.6 else 0.62 if v > h / 2 - 0.6 else 1.0
        return mul(tone, e * (0.88 + 0.24 * vn(x, y, 1.5, 1.5, 125 + k % 7)))
    p.paint(f, (cx - w, cy - w, cx + w, cy + w))


def heap_top(weeds):
    def make(out):
        p = Pic(64, 64).paint(lambda x, y, o: mul((104, 84, 62), 0.62 + 0.62 * cloud2(x, y, 10, 131)))
        for k in range(60):
            w, h = (9, 4) if rnd(k, 0, 133) < 0.6 else (4.6, 4)
            cx, cy, a = 64 * rnd(k, 1, 133), 64 * rnd(k, 2, 133), 3.1 * rnd(k, 3, 133)
            tone = mul(mix(RED, LIME, 0.35 * rnd(k, 5, 133)), 0.7 + 0.5 * rnd(k, 4, 133))
            for q in (-64, 0, 64):
                for r in (-64, 0, 64):
                    if -8 < cx + q < 72 and -8 < cy + r < 72:
                        _brickbat(p, cx + q, cy + r, w, h, a, tone, k)
        if weeds:
            _tufts(p, 260, 135)
        return p
    return make


def _tufts(p, n, seed, where=None):
    """Grass seen from above: short blades from their tufts, round the flat's edges."""
    for k in range(n):
        cx, cy = where(k) if where else (64 * rnd(k, 1, seed), 64 * rnd(k, 2, seed))
        a, r = 6.28 * rnd(k, 3, seed), 1.5 + 2.5 * rnd(k, 4, seed)
        c = mul((96, 126, 56), 0.6 + 0.6 * rnd(k, 5, seed))
        for q in (-64, 0, 64):
            for s in (-64, 0, 64):
                if -5 < cx + q < 69 and -5 < cy + s < 69:
                    p.line(cx + q, cy + s, cx + q + r * math.cos(a), cy + s + r * math.sin(a), c, 0.5)


_CELLAR = dict(wall="AJ281CWL", raw="AJ281CRW", plain="AJ281BRK", shaft="AJ281CSH", riser="AJ281CRI", floor="AJ281CFL",
               landfloor="AJ281CLF", ceil="AJ281CCE", rampceil="AJ281CCE")
CELLAR = {THEN: dict(_CELLAR, button="AJ281CBU", notice="AJ281CNT"),
          NOW: dict(_CELLAR, wall="AJ281CWN", raw="AJ281CRN", plain="AJ281CRN", shaft="AJ281CSN", riser="AJ281CRJ",
                    floor="AJ281CFN", landfloor="AJ281CLN", ceil="AJ281CCN", rampceil="AJ281CCN", hole="AJ281CHO", fallside="AJ281CFB", light=142,
                    heap=dict(B="AJ281CHB", E="AJ281CHE", T="AJ281CHT", W="AJ281CHW"))}


# =====================================================================================================================
# THE LANE
# =====================================================================================================================
COPE, PLINTH = 10, 220                    # the coping's height; where the blue plinth begins (36 high)


def lane_rgb(x, y, phase=0, now=False):
    if y < COPE:                                                             # the coping stones
        c = mul(STONE, (1.2 if y < 1 else 0.5 if y > COPE - 1 else 0.98) * (0.86 + 0.24 * cloud(x + phase, y, 10, 141)))
        c = mul(c, 0.5) if (x + phase) % 32 < 0.5 else c
        return mix(c, (70, 80, 50), 0.6 * vn(x + phase, y, 5, 4, 143)) if now else c
    if y < PLINTH:
        c = red(x, y, phase, seed=1, soot=0.26, top=COPE, age=0.14 if now else 0)
        c = mul(c, 1 - 0.35 * soft((COPE + 5 - y) / 5))
        c = mul(c, 1 - 0.30 * runs(x + phase, y - COPE, 145, length=110))
        if now:
            c = salts(x + phase, y, c, 147, 0.45, 12)
            c = mix(c, (66, 78, 48), 0.6 * soft((y - 176) / 40) * vn(x + phase, y, 7, 7, 149))
        return c
    if y < PLINTH + 5:                                                       # the plinth's splayed course
        u = (x + phase) % (32 / 3)
        return mul(BLUE, 0.6 if u < 0.5 else 1.45 if y < PLINTH + 1 else 1.18)
    c = blue(x, y, phase, top=PLINTH + 5)
    if now:
        c = mix(c, (64, 80, 44), 0.7 * soft((y - 226) / 28) * vn(x + phase, y, 6, 6, 151))
    return mul(c, 0.78 if y < PLINTH + 6 else 1.0)


def lane_wall(now):
    return lambda out: Pic(64, 256).paint(lambda x, y, o: lane_rgb(x, y, 0, now))


def _window(p, x1, top, x2, sill, lit, now, seed, bars=True, rise=7):
    """A blind window in brick: a segmental head of headers, a stone sill, a wooden sash behind iron bars. lit: the
    light behind it; now: broken panes."""
    w = x2 - x1
    r = (w * w / 4 + rise * rise) / (2 * rise)
    cx, cy = (x1 + x2) / 2, top + r

    def head(y_off):
        return lambda x: cy - math.sqrt(max(0, (r + y_off) ** 2 - (x - cx) ** 2))
    lo, hi = head(0), head(8)

    def f(x, y, o):
        if y < lo(x) - 0.01 and x1 - 3 < x < x2 + 3 and y > hi(x):            # the ring
            t = math.atan2(x - cx, cy - y) * (r + 4) / 3.4
            q = t - math.floor(t)
            if q < 0.16 or y > lo(x) - 0.5:
                return mul(LIME, 0.62)
            return mul(RED, (0.92 + 0.4 * rnd(math.floor(t), 7, seed)) * (1.12 if q < 0.3 else 1))
        if not (x1 <= x < x2 and lo(x) <= y < sill):
            return None
        d = min(x - x1, y - lo(x))
        if d < 3:                                                             # the reveal: in shade on the left and above
            return mul(red(x, y, 0, seed=4), 0.42)
        if x2 - x < 1.5:
            return mul(red(x, y, 0, seed=4), 1.15)
        # the sash
        u, v = x - x1 - 3, y - top - 3
        gw, gh = (w - 4.5) / 4, (sill - top - 3) / max(3, round((sill - top) / 13))
        i, j = math.floor(u / gw), math.floor(v / gh)
        fu, fv = u - i * gw, v - j * gh
        frame = (120, 124, 112) if not now else (104, 98, 84)
        if fu < 0.7 or fv < 0.7 or u < 1.5 or y > sill - 2 or gw * 4 - u < 1.2:
            return mul(frame, (1.1 if fv < 0.7 else 0.85) * (0.55 if not lit and not now else 0.8))
        n = rnd(i, j, seed)
        if now:
            star = math.hypot(fu - gw * (0.3 + 0.4 * n), fv - gh * 0.5) + 2.5 * (vn(x, y, 2, 2, seed + 1) - 0.5)
            if n < 0.62 and star < 1.5 + 3.5 * rnd(i, j, seed + 2):
                return mul((16, 15, 16), 0.7 + 0.5 * vn(x, y, 3, 3, seed))
            return mul((92, 98, 90), 0.6 + 0.5 * vn(x, y, 4, 4, seed + 3))
        if lit:
            k = 0.80 + 0.35 * vn(x, y, 14, 18, seed + 5) - 0.12 * n
            k *= 1 - 0.45 * soft((v - (sill - top) * 0.62) / 12)                 # things stand on the bench inside
            return mul((255, 208, 122), k)
        c = mul((44, 52, 66), 0.75 + 0.5 * rnd(i, j, seed + 6))
        return mix(c, (110, 124, 146), 0.35) if abs((fu + fv) - gw * 0.9) < 0.6 else c
    p.paint(f, (x1 - 4, top - 10, x2 + 4, sill))
    # the sill
    p.bevel(x1 - 3, sill, x2 + 3, sill + 4, mul(STONE, 1.02))
    p.shadow(x1 - 3, sill + 4, x2 + 4, sill + 8)
    if bars:
        n = max(3, round(w / 7))
        col = RUST if now else (40, 42, 46)
        for k in range(1, n):
            x = x1 + w * k / n
            y0 = lo(x) + 1
            p.rect(x - 0.5, y0, x, sill, mul(col, 1.35 if now else 1.7))
            p.rect(x, y0, x + 0.5, sill, mul(col, 0.7))
        for y in (top + (sill - top) * 0.33, top + (sill - top) * 0.72):
            p.rect(x1, y, x2, y + 0.5, mul(col, 1.5))
            p.rect(x1, y + 0.5, x2, y + 1.0, mul(col, 0.6))
    if now:                                                                 # rust down from the bars' feet
        p.paint(lambda x, y, o: mix(o, RUST, 0.75 * vn(x, 0, 1.2, 1, seed + 8, 64) ** 2 * (1 - (y - sill) / 34) * (1.6 if y > sill + 4 else 1)),
                (x1, sill, x2, sill + 34))


def lane_piece(w, phase, now, lit=(0, 0), seed=200, upper=True, lower=True):
    """A length of the wall with a tall ground-floor window and a small one over it."""
    def make(out):
        p = Pic(w, 256).paint(lambda x, y, o: lane_rgb(x, y, phase, now))
        c = w / 2
        if lower:
            _window(p, c - 20, 112, c + 20, 196, lit[0], now, seed)
        if upper:
            _window(p, c - 16, 40, c + 16, 80, lit[1], now, seed + 20, bars=False, rise=5)
        return p
    return make


def loading_door(phase, now):
    """The loading door on the first floor (shut, its foot 104 over the ground), its iron sill and strap hinges."""
    def make(out):
        p = Pic(80, 256).paint(lambda x, y, o: lane_rgb(x, y, phase, now))
        x1, x2, top, foot = 14, 66, 60, 144
        p.bevel(x1 - 6, top - 12, x2 + 6, top, mul(STONE, 0.98), seed=211)            # a stone lintel
        p.shadow(x1, top, x2, top + 3, 0.5)
        wood = (92, 104, 88) if not now else (104, 96, 82)

        def f(x, y, o):
            c = boards(x - x1, y, wood, 6.5, 213)
            if now:
                c = mix(c, (138, 124, 104), 0.7 * soft((vn(x, y, 3, 12, 215) - 0.4) * 4))
                c = mul(c, 0.85)
                if vn(x, y, 5, 22, 217) > 0.86 and y > 100:
                    return (24, 20, 18)
            if abs(x - 40) < 0.75:
                return (18, 16, 16)
            return mul(c, 0.55) if y < top + 3 or x < x1 + 2 else c
        p.paint(f, (x1, top, x2, foot))
        iron = RUST if now else IRON
        for y in (top + 12, foot - 16):
            for a, b in ((x1, 34), (46, x2)):
                p.bevel(a, y, b, y + 3, iron, 1.5, 0.5)
                for q in range(int(a) + 3, int(b) - 1, 6):
                    p.rect(q, y + 1, q + 1, y + 2, mul(iron, 1.8))
        for a, b in ((x1, 39), (41, x2)):                                       # a ledge between the hinges
            p.bevel(a, top + 40, b, top + 46, mul(wood, 0.9))
        p.bevel(36, top + 50, 44, top + 53, iron, 1.6, 0.5)                     # the bar
        p.bevel(x1 - 5, foot, x2 + 5, foot + 5, iron, 1.6, 0.45)
        p.shadow(x1 - 5, foot + 5, x2 + 7, foot + 11)
        if now:
            p.paint(lambda x, y, o: mix(o, RUST, 0.8 * vn(x, 0, 1.5, 1, 219, 64) ** 2 * (1 - (y - foot) / 60)), (x1 - 4, foot + 5, x2 + 4, foot + 65))
        return p
    return make


PLATE_FONT = {
    "Д": [".###.", ".#.#.", ".#.#.", ".#.#.", ".#.#.", "#####", "#...#"], "Е": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "П": ["#####", "#...#", "#...#", "#...#", "#...#", "#...#", "#...#"], "О": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "Н": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"], "К": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "Р": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."], "У": ["#...#", "#...#", "#...#", ".####", "....#", "....#", ".###."],
    "И": ["#...#", "#...#", "#..##", "#.#.#", "##..#", "#...#", "#...#"], "Т": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "Ь": ["#....", "#....", "#....", "####.", "#...#", "#...#", "####."], "С": [".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."],
    "Л": ["..###", ".#..#", ".#..#", ".#..#", ".#..#", "#...#", "#...#"], "А": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "Ы": ["#...#", "#...#", "#...#", "###.#", "#.#.#", "#.#.#", "###.#"], "Ц": ["#..#.", "#..#.", "#..#.", "#..#.", "#..#.", "#####", "....#"],
    "Х": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"], "Я": [".####", "#...#", "#...#", ".####", "..#.#", ".#..#", "#...#"],
    "Г": ["#####", "#....", "#....", "#....", "#....", "#....", "#...."], "Б": ["#####", "#....", "#....", "####.", "#...#", "#...#", "####."],
    "В": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."], "З": [".###.", "#...#", "....#", "..##.", "....#", "#...#", ".###."],
    "Ш": ["#.#.#", "#.#.#", "#.#.#", "#.#.#", "#.#.#", "#.#.#", "#####"], "Ч": ["#...#", "#...#", "#...#", ".####", "....#", "....#", "....#"],
    "М": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"], "Ж": ["#.#.#", "#.#.#", ".###.", "..#..", ".###.", "#.#.#", "#.#.#"],
    " ": ["....."] * 7, ".": ["....."] * 6 + ["..#.."], "-": ["....."] * 3 + [".###."] + ["....."] * 3}
PLATE_FONT.update({k: v for k, v in FIGURES.items()})
PLATE_FONT.update({"0": [".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."], "7": ["#####", "....#", "...#.", "..#..", ".#...", ".#...", ".#..."],
                   "8": [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."], "9": [".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."]})


PLATE_FONT.update({"G": [".###.", "#...#", "#....", "#.###", "#...#", "#...#", ".###."], "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
                   "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."], "I": [".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."]})
PLATE_FONT.update({a: PLATE_FONT[b] for a, b in zip("OHT", "ОНТ")})              # (English letters: the hoist's plate, as it was)


def letters(p, s, x, y, c, dot=0.5):
    """5 by 7 letters, `dot` units a dot; returns the x after them."""
    x, y = round(x * 2) / 2, round(y * 2) / 2
    for ch in s:
        for j, row in enumerate(PLATE_FONT[ch]):
            for i, q in enumerate(row):
                if q == "#":
                    p.rect(x + i * dot, y + j * dot, x + (i + 1) * dot, y + (j + 1) * dot, c)
        x += 6 * dot
    return x


def wide(s, dot=0.5):
    return len(s) * 6 * dot - dot


def enamel(p, x, y, lines, ground, ink, now, dot=0.5, seed=221):
    """An enamel plate on the wall: a rim, four screws, the lines set in the middle; NOW chipped to the rust."""
    w = max(wide(s, dot) for s in lines) + 8
    h = len(lines) * 9 * dot + 5
    p.shadow(x + 1, y + 1, x + w + 1.5, y + h + 1.5, 0.55)
    p.bevel(x, y, x + w, y + h, ground, 1.25, 0.6, 0.02)
    p.paint(lambda u, v, o: ink if min(u - x, v - y, x + w - u, y + h - v) < 1.5 and min(u - x, v - y, x + w - u, y + h - v) > 1 else None, (x, y, x + w, y + h))
    for n, s in enumerate(lines):
        letters(p, s, x + (w - wide(s, dot)) / 2, y + 3 + n * 9 * dot, ink, dot)
    for u in (x + 1.5, x + w - 2.5):
        for v in (y + h / 2 - 0.5,):
            p.rect(u, v, u + 1, v + 1, (150, 150, 146))
    if now:
        def chip(u, v, o):
            e = min(u - x, v - y, x + w - u, y + h - v)
            n = vn(u, v, 3, 3, seed)
            if n > 0.74 - 0.18 * (e < 2.5):
                return mul(RUST, 0.6 + 0.6 * vn(u, v, 1, 1, seed + 1))
            return mix(o, (120, 100, 78), 0.35)
        p.paint(chip, (x, y, x + w, y + h))
        p.paint(lambda u, v, o: mix(o, RUST, 0.7 * vn(u, 0, 1.5, 1, seed + 2) ** 2 * (1 - (v - y - h) / 30)), (x, y + h, x + w, y + h + 30))
    return w, h


def plate_piece(phase, now, lines, ground, ink, y=150, dot=1.0):
    def make(out):
        p = Pic(64, 256).paint(lambda x, yy, o: lane_rgb(x, yy, phase, now))
        w = max(wide(s, dot) for s in lines) + 8
        assert w <= 62, (lines, w)
        enamel(p, (64 - w) / 2, y, lines, ground, ink, now, dot)
        return p
    return make


def ivy(w, phase, seed=231, thick=1.0):
    """The wall NOW with ivy up it from the ground: stems, then leaves over them, each with its own light."""
    def make(out):
        p = Pic(w, 256).paint(lambda x, y, o: lane_rgb(x, y, phase, True))
        for k in range(int(w / 7)):
            x, y, a = w * (0.1 + 0.8 * rnd(k, 0, seed)), 256.0, 0.0
            top = 60 + 130 * rnd(k, 1, seed)
            while y > top:
                a = 0.8 * a + 1.3 * (rnd(k, int(y), seed + 1) - 0.5)
                p.line(x, y, x + a, y - 4, (78, 62, 44), 1.0)
                x, y = min(w - 3, max(3, x + a)), y - 4
        leaves = []
        for k in range(int(w * 26 * thick)):
            x, y = w * rnd(k, 2, seed), 256 - 214 * rnd(k, 3, seed) ** 1.25
            side = min(1.0, min(x, w - x) / 9)
            dens = (0.35 + 0.9 * vn(x, y, 16, 26, seed + 5, w)) * side * (1.15 - 0.75 * (256 - y) / 214)
            if rnd(k, 4, seed) < dens * 1.15:
                leaves.append((y, x, k))
        for y, x, k in sorted(leaves, reverse=True):
            tone = mul(mix((54, 84, 40), (104, 136, 62), rnd(k, 5, seed)), 0.65 + 0.5 * rnd(k, 6, seed))
            r = 1.5 + 1.4 * rnd(k, 7, seed)

            def leaf(u, v, o, d, tone=tone, cx=x, cy=y, r=r):
                ang = math.atan2(v - cy, u - cx)
                if d > 0.72 + 0.28 * math.cos(3 * ang + 1.5):                     # three lobes
                    return mul(o, 0.55) if d < 0.9 and o else None
                return mul(tone, 1.25 if u + v < cx + cy - r * 0.3 else 0.85)
            p.disc(x, y, r, leaf)
        return p
    return make


def rails(now):
    """The hoist's guide rails up this wall, 96 wide (rails at x 0..8 and 56..64, the platform between them)."""
    def make(out):
        # (faced westward its left end is y 2448 + 1024: column 0x10 of the tile)
        p = Pic(96, 256).paint(lambda x, y, o: lane_rgb(x, y, 16, now))
        iron = RUST if now else (70, 74, 80)
        if now:                                                                # the band over the platform
            p.paint(lambda x, y, o: mix(mul((150, 126, 60) if (x + y) % 12 < 6 else (52, 44, 38), 0.8), RUST, vn(x, y, 3, 3, 243)), (8, 162, 56, 168))
            for x in (18, 45):                                                   # where the plate was
                for y in (184, 197):
                    p.rect(x, y, x + 1, y + 1, (26, 22, 20))
            p.paint(lambda x, y, o: mix(o, RUST, 0.6 * vn(x, 0, 1.5, 1, 245, 96) ** 2 * (y - 160) / 90), (0, 168, 72, 256))
        else:
            p.paint(lambda x, y, o: mul((206, 172, 60) if (x + y) % 12 < 6 else (36, 34, 34), 0.9), (8, 162, 56, 168))
            enamel(p, 15, 182, ("GOODS", "HOIST"), (226, 222, 206), (40, 58, 116), False, 1.0)
        for x in (0, 56):
            def f(u, v, o, x=x):
                t = u - x
                k = 1.5 if t < 1 else 0.45 if 3 < t < 5 else 0.7 if t > 7.2 else 1.0
                c = mul(iron, k * (0.85 + 0.3 * vn(u, v, 2, 6, 241)))
                return mul(c, 0.55) if v % 24 < 1 else c
            p.shadow(x + 6, 150, x + 11, 256, 0.5)
            p.paint(f, (x, 148, x + 8, 256))
            for y in range(158, 256, 24):                                       # its clips
                p.bevel(x - 2, y, x + 10, y + 3, mul(iron, 0.95), 1.5, 0.5)
        return p
    return make


def shop_door(out):
    """The shop's locked door in this wall, 96 by 256: the level's own steel leaf (AJBO0096, its lowest 96) under a stone
    lintel, the brick round it."""
    leaf = from_png(out["textures/AJBO0096.png"])
    # (faced southward its left end is x 1952: column 32 of the tile)
    p = Pic(96, 256).paint(lambda x, y, o: lane_rgb(x, y, 32, False))
    top = 160 * 2
    for j in range(96 * 2):
        for i in range(p.w):
            p.px[(top + j) * p.w + i] = leaf.px[(leaf.h - 96 * 2 + j) * leaf.w + i]
    p.bevel(0, 148, 96, 160, mul(STONE, 0.98), seed=273)
    p.shadow(0, 160, 96, 162, 0.5)
    for x in (31.75, 63.75):
        p.rect(x, 148.5, x + 0.5, 160, mul(STONE, 0.5))
    return p


def pipe_side(now):
    """A cast-iron downpipe, 4 across, its joints and ears."""
    def make(out):
        base = (64, 70, 68) if not now else (110, 68, 44)

        def f(x, y, o):
            c = mul(base, round_bar(x % 4, 4) * (0.88 + 0.24 * vn(x, y, 1, 6, 251)))
            if now and vn(x, y, 2, 9, 253) < 0.4:
                c = mix(c, (62, 66, 62), 0.7)
            j = y % 56
            return mul(c, 1.35 if j < 1 else 0.5 if 5 < j < 6 else 1.12) if j < 6 else c
        return Pic(8, 256).paint(f)
    return make


def hopper_side(now):
    def make(out):
        base = (64, 70, 68) if not now else (116, 70, 44)

        def f(x, y, o):
            c = mul(base, (1.5 if y < 1 else 0.5 if 3 < y < 3.8 else 1.35 if y < 3 else 1.05 - 0.04 * y) * (0.88 + 0.24 * vn(x, y, 2, 2, 255)))
            return mul(c, 1.35) if 4 < x < 8 and 6 < y < 9 and (x - 6) ** 2 + (y - 7.5) ** 2 < 2 else c
        return Pic(16, 14).paint(f)
    return make


def beam_side(now):
    """The hoist's beam, a rolled joist 8 deep."""
    c = RUST if now else (88, 60, 48)
    return lambda out: Pic(64, 8).paint(lambda x, y, o: mul(c, (1.5 if y < 0.5 else 0.45 if 1.5 < y < 2.2 else 1.25 if 6.5 < y < 7 else 0.75 if y > 7.4 else 1.0 if y < 1.5 or y > 6.5 else 0.72)
                                                               * (0.85 + 0.3 * vn(x, y, 3, 2, 257))))


def pulley(now):
    """The pulley under the beam's end with its rope and hook: 16 wide, 72 high, masked."""
    def make(out):
        p = Pic(16, 72)
        iron = RUST if now else IRON
        p.bevel(7, 0, 9, 5, iron)
        p.disc(8, 9, 6, lambda x, y, o, d: mul(iron, 1.5 if d > 0.9 else 0.5 if d > 0.72 else (1.15 if (math.atan2(y - 9, x - 8) * 3 / math.pi) % 1 < 0.3 or d < 0.25 else 0.35)))
        rope = (168, 144, 100) if not now else (120, 104, 78)
        end = 60 if not now else 34
        for x in (2, 13):
            stop = end if x == 13 else (24 if not now else 18)
            p.paint(lambda u, v, o: mul(rope, 0.7 + 0.5 * (((u - v * 0.7) % 2) < 1)), (x, 9, x + 1.5, stop))
        if not now:                                                          # the hook
            p.bevel(12, 60, 15.5, 63, iron)
            for a in range(0, 27):
                t = a / 26 * 4.4 - 0.6
                p.disc(12.5 + 2.6 * math.cos(t), 67 + 2.6 * math.sin(t), 0.7, mul(iron, 1.5))
            p.rect(13.4, 62, 14.4, 66, mul(iron, 1.3))
        return p
    return make


def grass_ground(out):
    """The lane's own paving NOW, grass in its joints."""
    p = from_png(out["textures/AJQAS.png"])
    w = p.uw

    def f(x, y, o):
        c = mix(o, (100, 92, 74), 0.35 * soft((cloud2(x, y, 20, 261, w) - 0.35) * 2.5))
        return mix(c, (76, 92, 52), 0.55 * soft((cloud2(x, y, 12, 263, w) - 0.58) * 6))
    p.paint(f)
    q = Pic(64, 64)
    for j in range(q.h):
        for i in range(q.w):
            q.px[j * q.w + i] = p.px[(j % p.h) * p.w + i % p.w]

    def joints(k):
        a = 64 * rnd(k, 8, 265)
        b = 16 * math.floor(4 * rnd(k, 9, 265)) + 1.5 * (rnd(k, 10, 265) - 0.5)
        return (a, b) if rnd(k, 11, 265) < 0.5 else (b, a)
    _tufts(q, 230, 267, joints)
    return q


def _pipe(x, now, wall):
    """A downpipe with its hopper head by the north or the south wall, x its left side."""
    s = "N" if now else ""
    if wall == "n":
        a, b, h1, h2 = 2588, 2592, 2584, 2592
    else:
        a, b, h1, h2 = 2208, 2212, 2208, 2216
    return [((x - 3, h1, x + 7, h2), (232, 246), "AJ281LH" + ("N" if now else "T"), "AJ281LIN" if now else "AJ281IRN"),
            ((x, a, x + 4, b), (0, 240), "AJ281LP" + ("N" if now else "T"), "AJ281LIN" if now else "AJ281IRN")]


def _beam(x, now):
    return [((x - 3, 2552, x + 3, 2592), (208, 216), "AJ281LB" + ("N" if now else "T"), "AJ281LIN" if now else "AJ281IRN")]


# The pieces of the walls: (from, to, picture); a picture's phase is the tile's column at its left end: north x, south -x.
_LANE_N = [(1472, 1536, "A"), (1728, 1792, "B"), (1856, 1920, "A"), (1984, 2064, "D"), (2112, 2176, "B")]
_LANE_S = [(1472, 1536, "B"), (1600, 1664, "A"), (1984, 2048, "B")]
_L = {THEN: dict(A="AJ281LWA", B="AJ281LWB", D="AJ281LDO"), NOW: dict(A="AJ281LWC", B="AJ281LWD", D="AJ281LDN")}


def _pieces(row, when, more=()):
    return [(a, b, _L[when][k]) for a, b, k in row] + list(more)


LANE = {
    THEN: dict(wall="AJ281LWT", ground="AJQAS", rails="AJ281LRL", shopdoor="AJ281LSD",
               north=_pieces(_LANE_N, THEN, [(1920, 1984, "AJ281LPA")]),
               south=_pieces(_LANE_S, THEN, [(1696, 1760, "AJ281LPB")]),
               west=[(2240, 2304, "AJ281LWB")],
               bodies=_pipe(1548, False, "n") + _pipe(2086, False, "n") + _pipe(1572, False, "s") + _pipe(2068, False, "s")
                      + _beam(2024, False),
               planes=[((2016, 2560, 2032, 2561), "s", "AJ281LPU", 138)]),
    NOW: dict(wall="AJ281LWN", ground="AJ281LGR", rails="AJ281LRN",
              north=_pieces(_LANE_N, NOW, [(1920, 1984, "AJ281LPC")]),
              south=[(1472, 1536, "AJ281LWD"), (1600, 1664, "AJ281LWC"), (2064, 2192, "AJ281LIV")],
              west=[(2240, 2304, "AJ281LWD")],
              bodies=_pipe(1548, True, "n") + _pipe(1572, True, "s") + _beam(2024, True)
                     + [((2083, 2584, 2093, 2592), (232, 246), "AJ281LHN", "AJ281LIN"), ((2086, 2588, 2090, 2592), (160, 240), "AJ281LPN", "AJ281LIN"),
                        ((2040, 2566, 2100, 2570), 4, "AJ281LPF", "AJ281LIN")],
              planes=[((2016, 2560, 2032, 2561), "s", "AJ281LPV", 138)]),
}


def fallen_pipe(out):
    c = (110, 68, 44)
    return Pic(64, 4).paint(lambda x, y, o: mul(c, round_bar(y, 4) * (0.85 + 0.3 * vn(x, y, 6, 1, 271)) * (0.55 if x % 28 < 1 else 1.25 if x % 28 < 4 else 1)))


# =====================================================================================================================
# THE COVERED WAY
# =====================================================================================================================
def night(out):
    """What the way's windows look on, 64 by 72: the night over the wood's tops, a star or two."""
    def f(x, y, o):
        c = mix((14, 18, 38), (46, 56, 88), soft(y / 60))
        return mul(c, 0.94 + 0.12 * cloud(x, y, 20, 281))
    p = Pic(64, 72).paint(f)
    for k in range(14):
        x, y = 64 * rnd(k, 1, 283), 34 * rnd(k, 2, 283)
        p.rect(round(x * 2) / 2, round(y * 2) / 2, round(x * 2) / 2 + 0.5, round(y * 2) / 2 + 0.5, mul((210, 216, 236), 0.5 + 0.5 * rnd(k, 3, 283)))
    for layer, (n, base, tall, tone) in enumerate(((11, 46, 14, (26, 34, 52)), (8, 40, 26, (15, 22, 30)), (6, 52, 30, (8, 13, 17)))):
        for k in range(n):
            cx = 64 * (k + 0.8 * rnd(k, layer, 285)) / n
            top = base - tall * (0.35 + 0.75 * rnd(k, layer, 287)) + 8
            half = 4.5 + 2.5 * layer
            for q in (-64, 0, 64):
                def fir(x, y, o, cx=cx + q, top=top, k=k):
                    d = y - top
                    tier = (d % 6) / 6
                    w = min(half, 0.6 + d * 0.24) * (0.62 + 0.5 * tier) + 0.8 * (rnd(int(y * 2), k, 289) - 0.5)
                    if abs(x - cx) > w:
                        return None
                    return mul(tone, 1.25 if x < cx and tier < 0.4 else 1.0)
                p.paint(fir, (cx + q - half - 2, top, cx + q + half + 2, 72))
    return p


def steel_window(out):
    """The way's window, 64 by 72, masked: a steel frame, five panes by six, a hopper light with its stay in the middle."""
    p = Pic(64, 72)
    steel, e = (112, 122, 116), 0.5

    def bar(x1, y1, x2, y2, k=1.0):
        p.paint(lambda x, y, o: mul(steel, k * (1.35 if y < y1 + e or x < x1 + e else 0.5 if y > y2 - e or x > x2 - e else 0.95)), (x1, y1, x2, y2))
    for i in range(1, 5):
        bar(i * 12.8 - 0.75, 2, i * 12.8 + 0.75, 70)
    for j in range(1, 6):
        bar(2, j * 12 - 0.75, 62, j * 12 + 0.75)
    for r in ((0, 0, 64, 2.5), (0, 69, 64, 72), (0, 0, 2.5, 72), (61.5, 0, 64, 72)):
        bar(*r)
    for r in ((12, 23, 52, 25), (12, 47, 52, 49), (12, 23, 14, 49), (50, 23, 52, 49)):      # the light that opens
        bar(*r, k=1.12)
    bar(30, 45, 34, 47, 1.5)
    bar(31.5, 46, 32.5, 52, 1.6)
    return p


def reveal(out):
    return Pic(16, 72).paint(lambda x, y, o: mul((196, 198, 192), (0.62 + 0.02 * x) * (0.94 + 0.12 * vn(x, y, 4, 6, 291))))


def sill_flat(out):
    return Pic(64, 64).paint(lambda x, y, o: mul((178, 180, 176), 0.9 + 0.16 * cloud2(x, y, 12, 293)))


def radiator(out):
    """A cast radiator's front, 48 by 28: columns with a slot between, feet, the valve."""
    def f(x, y, o):
        u = x % 4
        if y > 25:
            return mul((150, 148, 138), 0.9) if u > 1 and (int(x // 4) in (0, 1, 10, 11)) else (26, 26, 26)
        c = mul((186, 184, 172), round_bar(u, 4) * (0.95 + 0.1 * vn(x, y, 2, 8, 295)))
        if u < 0.5 and 2.5 < y < 22.5:
            return (34, 33, 32)
        if y < 1:
            c = mul(c, 1.2)
        return mul(c, 0.6) if y > 24.4 else mul(c, 1.12) if 2.5 < y < 3.2 or 21.5 < y < 22.3 else c
    p = Pic(48, 28).paint(f)
    p.disc(45.5, 21, 1.6, lambda x, y, o, d: mul((140, 60, 44), 1.3 if d < 0.6 else 0.8))
    return p


def radiator_top(out):
    return Pic(64, 64).paint(lambda x, y, o: (52, 50, 48) if y % 4 < 0.5 else mul((192, 190, 178), 0.85 + 0.2 * (y % 4 < 1.5) - 0.02 * (x % 8)))


_WIN = [3312, 3424, 3536]
WAY = dict(windows=dict(at=[(s, y, y + 64) for s in "we" for y in _WIN], sill=40, head=112, deep=16, frame="AJ281WFR",
                        night="AJ281WNI", side="AJ281WRV", flat="AJ281WSL", light=136),
           bodies=[((-320, y + 8, -312, y + 56), 28, "AJ281WRD", "AJ281WRT") for y in (3312, 3536)]
                  + [((-200, 3432, -192, 3480), 28, "AJ281WRD", "AJ281WRT")])


# =====================================================================================================================
# THE STORE
# =====================================================================================================================
def lattice(now):
    """The pigeonholes' front, 128 by 80, masked: eight by five holes, a label under each; NOW half its boards gone."""
    def make(out):
        p = Pic(128, 80)
        wood = (142, 104, 62) if not now else (96, 84, 68)

        def bar(x1, y1, x2, y2, along):
            p.paint(lambda x, y, o: mul(wood, (1.3 if (y < y1 + 0.5 if along == "x" else x < x1 + 0.5) else 0.55 if (y > y2 - 0.5 if along == "x" else x > x2 - 0.5) else 1)
                                        * (0.82 + 0.34 * (vn(x, y, 12, 0.8, 301, 128) if along == "x" else vn(x, y, 0.8, 12, 301, 128)))), (x1, y1, x2, y2))
        for i in range(1, 8):
            for j in range(5):
                if not now or rnd(i, j, 303) > 0.55:
                    bar(16 * i - 1, 16 * j, 16 * i + 1, 16 * j + 16, "y")
        for j in range(1, 6):
            y2 = min(80, 16 * j + 1.5)
            for i in range(8):
                if not now or rnd(i, j, 305) > 0.45 or j == 5:
                    bar(16 * i, 16 * j - 1.5, 16 * i + 16, y2, "x")
                    if not now and j < 5:
                        p.bevel(16 * i + 5, 16 * j - 1, 16 * i + 11, 16 * j + 1, (222, 212, 184), 1.1, 0.8)
        for r in ((0, 0, 128, 3), (0, 77, 128, 80)):
            bar(*r, "x")
        for r in ((0, 0, 3, 80), (125, 0, 128, 80)):
            bar(*r, "y")
        return p
    return make


def _parcel(p, x1, y1, x2, y2, k):
    """A parcel's front: brown paper, a fold's light, string crossed over it, a label."""
    tone = mul([(176, 138, 92), (158, 120, 78), (188, 156, 112), (150, 132, 104)][k % 4], 0.86 + 0.24 * rnd(k, 1, 311))
    p.bevel(x1, y1, x2, y2, tone, 1.2, 0.6, 0.05, 313 + k)
    cx, cy = x1 + (x2 - x1) * (0.35 + 0.3 * rnd(k, 2, 311)), (y1 + y2) / 2
    s = (92, 72, 48) if k % 3 else (170, 60, 48)
    p.rect(round(cx * 2) / 2, y1, round(cx * 2) / 2 + 0.5, y2, s)
    p.rect(x1, round(cy * 2) / 2, x2, round(cy * 2) / 2 + 0.5, s)
    if x2 - x1 > 7 and y2 - y1 > 5:
        a = x1 + 1.5 if k % 2 else x2 - 5
        p.bevel(a, y1 + 1.5, a + 3.5, y1 + 4, (226, 218, 194), 1.05, 0.85)
        p.rect(a + 0.5, y1 + 2.5, a + 2.5, y1 + 3, (90, 80, 70))


def parcels(out):
    """What lies in the holes, 128 by 80: the holes' dark, a parcel or three in most, a bundle of letters."""
    def f(x, y, o):
        u, v = x % 16, y % 16
        return mul((66, 50, 34), 0.45 + 0.5 * soft(v / 16) * soft((u + 2) / 12))
    p = Pic(128, 80).paint(f)
    for j in range(5):
        for i in range(8):
            foot, x, k = 16 * j + 14.5, 16 * i + 1.5, i * 7 + j * 13
            r = rnd(i, j, 315)
            if r < 0.12:
                continue
            if r < 0.30:                                                       # letters on end
                n = 0
                while x + n < 16 * i + 11:
                    h = 7 + 3 * rnd(k, n, 317)
                    p.bevel(x + n, foot - h, x + n + 1, foot, mul((214, 204, 178), 0.7 + 0.35 * rnd(k, n, 319)), 1.1, 0.8)
                    n += 1
                continue
            w = 7 + 5.5 * rnd(k, 3, 317)
            h = 5 + 5 * rnd(k, 4, 317)
            _parcel(p, x, foot - h, x + w, foot, k)
            if h < 7.5:
                _parcel(p, x + 1, foot - h - 4.5, x + w - 1.5, foot - h, k + 3)
            if w < 9.5:
                _parcel(p, x + w + 0.5, foot - 7, 16 * i + 14.5, foot, k + 5)
    return p


def rack_back(out):
    return Pic(64, 112).paint(lambda x, y, o: mul(boards(x, y, (92, 70, 46), 8, 321), 0.75))


def wood_side(now, h):
    c = (134, 98, 60) if not now else (98, 88, 72)

    def make(out):
        def f(x, y, o):
            k = mul(boards(x, y, c, h / 2 if h < 12 else 8, 323, "x"), 1.25 if y < 0.5 else 1)
            if now:
                k = mix(k, (70, 76, 50), 0.4 * vn(x, y, 6, 4, 325))
            return k
        return Pic(64, h).paint(f)
    return make


def cave_picture(w, draw, phase=0):
    """A piece of the cave's own wall (112 high) with something hung on it; phase: the wall's column at its left end."""
    def make(out):
        import map_hinges7 as H7
        base = from_png(out[f"textures/{H7.CAVEW}.png"])
        p = Pic(w, 112)
        for j in range(p.h):
            for i in range(p.w):
                p.px[j * p.w + i] = base.px[(j % base.h) * base.w + (i + 2 * phase) % base.w]
        draw(p)
        return p
    return make


def tariff(p):
    """The parcels tariff: a board of white letters on black, weights and prices."""
    p.shadow(3, 25, 63, 81, 0.6)
    p.bevel(2, 22, 62, 78, (120, 84, 50), 1.35, 0.5)
    p.bevel(4, 24, 60, 76, (30, 34, 36), 0.7, 1.5, 0.08)
    ink = (226, 222, 206)
    letters(p, "ПОСЫЛКИ", (64 - wide("ПОСЫЛКИ")) / 2, 27, (232, 190, 92))
    p.rect(8, 32, 56, 32.5, (150, 140, 110))
    for n, (a, b) in enumerate((("1 К", "20"), ("3 К", "35"), ("5 К", "50"), ("10 К", "80"), ("20 К", "1.40"))):
        y = 35 + 7.5 * n
        letters(p, a, 9, y, ink)
        letters(p, b, 54 - wide(b), y, ink)
        for x in range(26, 40, 3):
            p.rect(x, y + 3, x + 0.5, y + 3.5, (130, 128, 118))


def clock_on(p):
    """The office's clock, a quarter to twelve, as the halt's when the level begins."""
    cx, cy = 16, 32
    p.disc(cx + 1.5, cy + 2, 12.5, lambda x, y, o, d: mul(o, 0.5))
    p.disc(cx, cy, 12, lambda x, y, o, d: mul((110, 74, 44), 1.4 if x + y < cx + cy - 6 else 0.8))
    p.disc(cx, cy, 10, lambda x, y, o, d: mul((228, 222, 202), 0.72 if d > 0.93 else 0.96 + 0.06 * (x + y < cx + cy)))
    for h in range(12):
        a = h * math.pi / 6
        r = 6.8 if h % 3 == 0 else 7.6
        p.line(cx + r * math.sin(a), cy - r * math.cos(a), cx + 8.6 * math.sin(a), cy - 8.6 * math.cos(a), (40, 36, 34), 0.9 if h % 3 == 0 else 0.5)
    for a, r, t in ((11.75 * math.pi / 6, 5, 1.1), (45 * math.pi / 30, 7.6, 0.7)):
        p.line(cx, cy, cx + r * math.sin(a), cy - r * math.cos(a), (28, 26, 26), t)
    p.disc(cx, cy, 0.9, (120, 40, 34))


def tariff_now(p):
    """Its board NOW: hung by one corner, the letters flaked."""
    tariff(p)
    p.paint(lambda x, y, o: mix(mix(o, (96, 88, 74), 0.55), (64, 74, 52), 0.7 * soft((vn(x, y, 9, 9, 331) - 0.5) * 5)), (2, 22, 62, 78))


def clock_now(p):
    """Where the clock hung: its pale round and the nail."""
    p.disc(16, 32, 12, lambda x, y, o, d: mul(o, 1.28 if d < 0.94 else 1.1))
    p.rect(15.5, 24, 16.5, 25, (120, 80, 50))


def scale_base(now):
    c = (74, 92, 84) if not now else (112, 74, 48)
    return lambda out: Pic(32, 6).paint(lambda x, y, o: mul(c, (1.5 if y < 0.6 else 0.5 if y > 5.3 else 1) * (0.85 + 0.3 * vn(x, y, 3, 2, 341))))


def scale_top(now):
    """The scale's platform: chequer plate in an iron rim (it lies at x -888..-864, y 2696..2720: by the world)."""
    def make(out):
        c = (118, 124, 126) if not now else (124, 82, 54)

        def f(x, y, o):
            u, v = (x + y) % 6, (x - y) % 6
            k = 1.35 if (u < 1 and v % 6 < 3) or (v < 1 and u % 6 >= 3) else 0.9
            return mul(c, k * (0.8 + 0.35 * cloud2(x, y, 12, 343)))
        return Pic(64, 64).paint(f)
    return make


def scale_post(now):
    c = (74, 92, 84) if not now else (112, 74, 48)
    return lambda out: Pic(8, 48).paint(lambda x, y, o: mul(c, round_bar(x, 6) * (0.88 + 0.24 * vn(x, y, 2, 6, 345))))


def scale_dial(now):
    """The dial's head from the room, 16 by 16: a white face in an iron ring, the hand at nothing."""
    def make(out):
        c = (74, 92, 84) if not now else (112, 74, 48)
        p = Pic(16, 16).paint(lambda x, y, o: mul(c, 1.4 if y < 0.6 or x < 0.6 else 0.6 if y > 15.3 or x > 15.3 else 1))
        p.disc(8, 8, 7, lambda x, y, o, d: mul((226, 222, 206) if not now else (150, 136, 106), 0.6 if d > 0.92 else 1 - (0.35 * vn(x, y, 3, 3, 347) if now else 0)))
        for k in range(11):
            a = -2.3 + 0.46 * k
            p.line(8 + 5 * math.sin(a), 8 - 5 * math.cos(a), 8 + 6.1 * math.sin(a), 8 - 6.1 * math.cos(a), (50, 46, 42), 0.5)
        p.line(8, 9, 8 + 5 * math.sin(-2.3 if not now else 2.6), 8 - 5 * math.cos(-2.3 if not now else 2.6), (170, 40, 32) if not now else (80, 50, 36), 0.7)
        p.disc(8, 8, 1, (50, 48, 46))
        return p
    return make


def truck(out):
    """The sack truck standing on its blade, 20 by 54, masked: two ash rails curved to handles, slats, iron ties."""
    p = Pic(20, 54)
    ash = (166, 122, 72)
    for x in (2, 15):
        p.paint(lambda u, v, o: mul(ash, (1.3 if u < x + 0.5 else 0.6 if u > x + 2.5 else 1) * (0.85 + 0.3 * vn(u, v, 0.8, 10, 351))), (x, 4, x + 3, 53))
        p.rect(x, 0, x + 3, 5, (44, 40, 38))                                      # the grips
        p.rect(x, 0, x + 0.5, 5, (88, 82, 78))
    for y in (12, 22, 32, 42):
        p.paint(lambda u, v, o: mul(ash, (1.25 if v < y + 0.5 else 0.55 if v > y + 2.5 else 0.92) * (0.85 + 0.3 * vn(u, v, 8, 0.8, 353))), (4, y, 16, y + 3))
        for x in (2.5, 16):
            p.rect(x + 0.5, y + 1, x + 1.5, y + 2, (190, 186, 174))
    p.bevel(1, 50, 19, 54, IRON, 1.7, 0.5)
    return p


def wheel(out):
    """A spoked iron wheel, 12 across, masked."""
    p = Pic(12, 12)

    def f(x, y, o, d):
        if d > 0.80:
            return mul((60, 60, 64), 1.5 if x + y < 9 else 0.9)
        if d < 0.24:
            return (150, 146, 136)
        return mul((150, 52, 42), 1.1) if (math.atan2(y - 6, x - 6) * 3 / math.pi + 0.15) % 1 < 0.32 / max(0.3, d) * 0.6 else None
    p.disc(6, 6, 6, f)
    return p


def box_side(k):
    def make(out):
        p = Pic(24, 16)
        _parcel(p, 0, 0, 24, 16, k)
        return p
    return make


def box_top(out):
    def f(x, y, o):
        c = mul((176, 138, 92), 0.88 + 0.2 * cloud2(x, y, 8, 361))
        return (92, 72, 48) if x % 16 < 0.5 or y % 16 < 0.5 else c
    return Pic(64, 64).paint(f)


OLD = (150, 122, 86)                 # the fallen rack's wood


def pale_place(p):
    """Where the rack stood for forty years, 128 by 112: the wall clean and pale in its outline, the dust's dark edge round
    it, its two iron fixings torn half out of their holes, rust under them, a splinter of the rack on one."""
    def f(x, y, o):
        if max(o) > 118 or o[0] > o[1] + 8:                                       # the cave's crystals did not grow behind it
            o = mul((70, 84, 78), 0.92 + 0.16 * rnd(int(x * 2), int(y * 2), 399))
        d = min(x, 128 - x, y) + 1.6 * (vn(x, y, 5, 5, 401, 128) - 0.5)
        c = mix(mul(o, 1.6), (176, 180, 164), 0.42)
        if d < 2.6:
            return mul(o, 0.42 + 0.1 * d)
        c = mul(c, 1 - 0.30 * soft((8 - d) / 6))
        return mix(c, (70, 84, 60), 0.45 * soft((vn(x, y, 11, 30, 403, 128) - 0.62) * 5) * soft((y - 30) / 50))
    p.paint(f)
    for cx, cy, k in ((23, 30, 1), (103, 33, 2)):
        def hole(x, y, o, d, k=k):                                                # the plaster burst round it, down to the brick
            r = d + 0.42 * (vn(x, y, 2.5, 2.5, 405 + k, 128) - 0.5)
            return None if r > 0.86 else mul(o, 1.28) if r > 0.68 else mul((96, 66, 50), 0.55 + 0.6 * vn(x, y, 2, 2, 407, 128))
        p.disc(cx, cy, 8.5, hole)
        p.paint(lambda x, y, o, cx=cx, cy=cy: mix(o, (108, 58, 34), 0.75 * soft(1 - abs(x - cx - 0.8 * math.sin(y / 5)) / (2.6 - (y - cy) / 28))
                                                  * soft((60 - (y - cy)) / 40)), (cx - 4, cy + 5, cx + 4, 98))
        p.shadow(cx - 4, cy + 1, cx + 9, cy + 9, 0.6)
        p.bevel(cx - 5, cy - 1.5, cx + 6, cy + 1.5, (124, 76, 48), 1.5, 0.45, 0.2)       # the iron, one end pulled out and hanging
        p.line(cx + 5, cy, cx + 8, cy + 7, (136, 84, 52), 2.4)
        p.line(cx + 4.4, cy + 0.4, cx + 7.2, cy + 7, (182, 122, 80), 0.6)
        p.disc(cx - 2.5, cy, 1, (44, 32, 28))
        if k == 1:
            p.shadow(cx + 4, cy + 6, cx + 14, cy + 19, 0.6)
            p.paint(lambda x, y, o: mul(boards(x, y, OLD, 8, 409), 1.15) if y < 46 + 5 * vn(x, y, 1, 50, 411, 128) and y > 34 + 3 * vn(x, y, 1, 50, 413, 128) else None,
                    (cx + 4, cy + 3, cx + 11, cy + 22))


def dirty_cheek(p):
    p.paint(lambda x, y, o: mul(o, 0.72 + 0.2 * vn(x, y, 6, 20, 415)))


_BACK = {"L": ((28,), 42, 60), "R": ((8, 52), 34, 56, 16)}      # a half's lost boards; the rows (by the world) where it broke


def rack_lying(half):
    """The rack on its face: its back's boards up, 8 wide, nailed at each shelf; where one is gone the pigeonholes under
    it; the broken ends pale, what is under a higher piece in its shadow. By the world: 16 a hole, both ways."""
    lost, *rows = _BACK[half]
    seed = 421 if half == "L" else 431

    def make(out):
        def f(x, y, o):
            i = int(x // 8)
            if any(i == int(g // 8) for g in lost):
                u, v = x % 8, y % 16
                if v < 1.5:
                    c = mul(OLD, 0.95 if v < 0.5 else 0.62)                       # a shelf's edge
                else:
                    c = mul((46, 36, 26), 0.5 + 0.7 * vn2(x, y, 5, seed))
                    if rnd(i, y // 16, seed + 1) > 0.35 and v > 6 + 2 * vn2(x, y, 3, seed + 2) and 1 < u < 7:
                        c = mul((150, 124, 86), 0.55 + 0.5 * vn2(x, y, 2, seed + 3))    # a parcel's rest in it
                if u < 1.2:
                    c = mul(c, 0.45)
                return c
            c = mul(boards(x, y, OLD, 8, seed), 1.12)
            u = x % 8
            if (abs(u - 2) < 0.5 or abs(u - 6) < 0.5) and abs(y % 16 - 0.75) < 0.5:
                return (58, 34, 24)                                               # nails, and rust down from them
            if abs(u - (2 if u < 4 else 6)) < 0.6 and 1 < y % 16 < 1 + 6 * rnd(int(x // 4), y // 16, seed + 8) - 1.5:
                c = mix(c, (92, 54, 34), 0.45)
            c = mix(c, (74, 86, 54), 0.75 * soft((cloud2(x, y, 14, seed + 4) - 0.52) * 6))
            c = mul(c, 0.82 + 0.3 * vn2(x, y, 9, seed + 5))
            for r in rows:
                e = r - y                                                         # toward the wall: the broken end of this piece
                if 0 <= e < 0.8 + 2.4 * rnd(int(x * 2), r, seed + 6):
                    c = mul((196, 168, 122), 0.95 + 0.2 * rnd(int(x * 2), 1, seed + 7))
                elif -5 < e < 0:
                    c = mul(c, 0.38 + 0.12 * -e)
            return c
        return Pic(64, 64).paint(f)
    return make


def rack_step(seed):
    """The edge of a broken piece, 64 by 16: the boards' splintered ends, the dark under them, a shelf's edge in it."""
    def make(out):
        def f(x, y, o):
            i = int(x // 8)
            end = 2.2 + 1.4 * rnd(i, 1, seed) + 2.6 * max(0, rnd(int(x), 2, seed) - 0.55)
            if y < end and x % 8 > 0.5:
                return mul((190, 160, 116), (1.15 if y < 0.6 else 0.62 if y > end - 0.6 else 0.9) * (0.8 + 0.35 * rnd(int(x * 2), int(y), seed + 1)))
            c = mul((44, 34, 26), 0.45 + 0.5 * vn(x, y, 6, 3, seed + 2))
            if x % 16 < 1.5:
                return mul(OLD, (0.7 if x % 16 < 0.5 else 0.42) * soft((17 - y) / 9))
            return mul(OLD, 0.5) if 8.5 < y < 10 and rnd(i, 3, seed) > 0.4 else c
        return Pic(64, 16).paint(f)
    return make


def rack_burst(seed, foot):
    """The front edge, the rack's old top, 64 by 16: its board torn off, the pigeonholes open, what was in them squeezed out
    on the floor (foot: how high it stands)."""
    def make(out):
        p = Pic(64, 16).paint(lambda x, y, o: mul((52, 40, 28), 0.35 + 0.4 * soft((x % 16) / 14)))
        for i in range(4):
            x, r = 16 * i, rnd(i, 1, seed)
            if r > 0.25:                                                          # a parcel pressed flat, or a wad of letters
                h = 4 + 3.5 * rnd(i, 2, seed)
                if r > 0.7:                                                       # (letters slid flat over one another)
                    p.paint(lambda u, v, o: mul((190, 174, 138), (0.5 if v % 1 < 0.5 else 0.9) * (0.7 + 0.35 * rnd(int(v), i, seed + 1)))
                            if x + 2.5 + 3 * rnd(int(v), i, seed + 5) < u < x + 14.5 - 4 * rnd(int(v), i, seed + 6) else None, (x + 2, foot - h, x + 15, 16))
                else:
                    _parcel(p, x + 2.5, foot - h, x + 14.5, 16, i + seed)
                    p.paint(lambda u, v, o: mix(o, (66, 74, 48), 0.5 * vn(u, v, 4, 3, seed + 2)), (x + 2, foot - h, x + 15, 16))
            lean = 1.5 * (rnd(i, 3, seed) - 0.5)
            top = 0 if rnd(i, 4, seed) > 0.3 else 5
            p.paint(lambda u, v, o: mul(OLD, (1.25 if u - x - lean * v / 16 < 0.7 else 0.7) * (0.8 + 0.3 * vn(u, v, 1, 6, seed + 3)))
                    if 0 <= u - x - lean * v / 16 < 2 and v > top + 1.5 * rnd(int(u * 2), 5, seed) else None, (x - 1, 0, x + 4, 16))
        p.paint(lambda x, y, o: mul((190, 160, 116), (1.2 if y < 0.6 else 0.8) * (0.8 + 0.3 * rnd(int(x), 1, seed + 4)))
                if y < 1.6 + 1.6 * max(0, rnd(int(x), 2, seed + 4) - 0.5) else mul(o, 0.6) if y < 4 else None, (0, 0, 64, 4))
        return p
    return make


def crushed_side(out):
    """A rotted parcel's side, 64 by 12: brown paper sunk in folds, string still round it, black at its foot."""
    def f(x, y, o):
        sag = y + 1.6 * math.sin(x * math.pi / 8 + 2 * vn(x, 0, 8, 1, 441))
        c = mul((164, 128, 84), (1.3 if y < 0.6 else 1) * (0.62 + 0.5 * vn(x, sag * 2, 16, 3, 443)))
        c = mix(c, (74, 82, 52), 0.6 * soft((vn(x, y, 7, 5, 445) - 0.5) * 4))
        c = mul(c, 1 - 0.45 * soft((y - 3) / 6))
        return (74, 58, 40) if x % 12 < 0.6 else c
    return Pic(64, 12).paint(f)


def crushed_top(out):
    """Its top, by the world: paper fallen in on what was inside, creased, the string, a label's pale rest."""
    def f(x, y, o):
        a, b = cloud2(x, y, 7, 447), cloud2(x + 0.7, y + 0.7, 7, 447)
        c = mul((172, 136, 92), 0.92 + 5.5 * (b - a) + 0.25 * (a - 0.5))
        c = mix(c, (76, 84, 54), 0.7 * soft((cloud2(x, y, 11, 449) - 0.53) * 6))
        if x % 12 < 0.6 or (y + 1) % 11 < 0.6:
            return (80, 62, 42)
        if 4 < x % 12 < 9 and 4 < (y + 1) % 11 < 7.5 and rnd(x // 12, (y + 1) // 11, 451) > 0.5:
            return mul((216, 206, 176), 0.8 + 0.2 * vn2(x, y, 2, 453))
        return c
    return Pic(64, 64).paint(f)


def spilled(half):
    """The cave's floor before the rack (rows 60..64 and 0..32 by the world), letters and torn paper lying on it."""
    def make(out):
        import map_hinges7 as H7
        base = from_png(out[f"textures/{H7.ROCKF}.png"])
        p = Pic(64, 64)
        for j in range(p.h):
            for i in range(p.w):
                p.px[j * p.w + i] = base.px[((j + 128 if j < 64 else j) % base.h) * base.w + i % base.w]    # (its rows go round at 128)
        for k in range(11):
            cx, cy, a = 5 + 54 * rnd(k, 1, 461 + half), 1 + 22 * rnd(k, 2, 461 + half) ** 1.4, 3.1 * rnd(k, 3, 461 + half)
            w, h = (4.5, 3) if k % 3 else (3.2, 4.4)
            tone = mul([(206, 194, 160), (184, 166, 124), (162, 132, 90)][k % 3], 0.75 + 0.25 * rnd(k, 4, 461 + half))
            ca, sa = math.cos(a), math.sin(a)
            for dark in (True, False):
                def f(x, y, o):
                    x, y = x - cx - 0.5 * dark, y - cy - 0.5 * dark
                    u, v = x * ca + y * sa, y * ca - x * sa
                    if abs(u) > w or abs(v) > h or (u > w - 2.2 and v > h - 2.2 * rnd(k, 5, 461)):
                        return None
                    if dark:
                        return mul(o, 0.5)
                    if k % 3 and -w + 1 < u < w - 3 and v % 1.5 < 0.5 and abs(v) < h - 1:
                        return mul(tone, 0.62)
                    return mix(mul(tone, 1.1 if v < -h + 0.5 else 1), (84, 88, 58), 0.45 * vn2(x + 20, y + 20, 4, 463))
                p.paint(f, (max(0, cx - 7), max(0, cy - 7), min(64, cx + 7), min(64, cy + 7)))
        return p
    return make


def _scale(now):
    s = "N" if now else "T"
    return [((-890, 2692, -862, 2720), 6, "AJ281SB" + s, "AJ281SP" + s), ((-896, 2703, -890, 2709), 48, "AJ281SO" + s, "AJ281IRN" if not now else "AJ281LIN"),
            ((-896, 2698, -888, 2714), (44, 60), "AJ281SD" + s, "AJ281IRN" if not now else "AJ281LIN")]


RISE = 0.42


def _fallen():
    """The rack NOW: off the wall and over the counter, its back up, broken in two along it and each half across: sloped
    pieces from the wall (43 there, the niche's floor) down to its front edge (13 and 11), the upper ones over the lower
    ones' broken ends; the counter's two ends under its sides; before it what was in it. The way before it is as it was:
    y 2756, what is lower than 9 apart."""
    old, wood = ("AJ281SWN", "AJ281SWG"), []
    for (x1, x2), half in (((-848, -784), "L"), ((-784, -720), "R")):
        for k, (y1, y2, z) in enumerate([(2756, 2774, 13), (2774, 2800, 25)] if half == "L" else [(2760, 2782, 11), (2782, 2800, 23.5)]):
            wood.append(((x1, y1, x2, y2), dict(z=z, rise=RISE), f"AJ281SF{'S' if k else 'B' if half == 'L' else 'D'}", f"AJ281SF{half}"))
            wood.append(((x1 - 4, y1, x1, y2) if half == "L" else (x2, y1, x2 + 4, y2), dict(z=z + 2, rise=RISE), *old))     # the frame's side
    soft_ = ("AJ281SRS", "AJ281SRH")
    return [((-848, 2724, -784, 2756), 0, "AJ281SRS", "AJ281SPL"), ((-784, 2724, -720, 2760), 0, "AJ281SRS", "AJ281SPR"),
            ((-896, 2768, -852, 2800), 22, *old), ((-716, 2768, -672, 2800), 15, *old)] + wood + [
        ((-845, 2742, -821, 2756), 5, *soft_), ((-841, 2747, -827, 2756), 8, *soft_), ((-816, 2744, -804, 2753), 3, *soft_),
        ((-752, 2744, -726, 2760), 4, *soft_), ((-745, 2749, -731, 2760), 8, *soft_), ((-722, 2738, -708, 2749), 3, *soft_),
        ((-692, 2652, -676, 2676), 6, *soft_)]


STORE = {
    THEN: dict(niche=dict(box=(-848, 2800, -720, 2816), floor=32, flat="AJ281SWF", side="AJ281SWS", back="AJ281SRB", cheek="AJ281SRB",
                          layers=[(2800, "AJ281SRK"), (2808, "AJ281SPA")]),
               pictures=[("e", 2688, 2752, "AJ281STA"), ("w", 2728, 2760, "AJ281SCK")], counter=("AJ281SWC", "AJ281SWF"),
               bodies=_scale(False) + [((-692, 2624, -674, 2644), 2, "AJ281SIR", "AJ281IRN"), ((-692, 2652, -676, 2676), 16, "AJ281SX1", "AJ281SXT"),
                                       ((-690, 2656, -678, 2672), 26, "AJ281SX2", "AJ281SXT")],
               planes=[((-678, 2624, -677, 2644), "w", "AJ281STR", 2), ((-688, 2624, -676, 2625), "s", "AJ281SWH", 2), ((-688, 2643, -676, 2644), "n", "AJ281SWH", 2)]),
    NOW: dict(niche=dict(box=(-848, 2800, -720, 2816), floor=36, rise=RISE, flat="AJ281SFL", side="AJ281SFS", back="AJ281SRN", cheek="AJ281SCH", layers=[]), light=148,
              pictures=[("e", 2688, 2752, "AJ281STN"), ("w", 2728, 2760, "AJ281SCN")], counter=None,
              bodies=_scale(True) + _fallen()),
}


# =====================================================================================================================
def _n(x):
    return x % 64


PICS = {
    "AJ281BRK": ("tile", 64, 96, plain(96)),
    "AJ281IRN": ("flat", 64, 64, flat_iron()),
    "AJ281LIN": ("flat", 64, 64, flat_iron((112, 70, 44), 4)),
    # the road
    "AJ281RWL": ("tile", 64, 96, road_wall), "AJ281RST": ("tile", 64, 12, road_step), "AJ281RCE": ("flat", 64, 64, soffit),
    "AJ281RBA": ("flat", 64, 64, headers), "AJ281RFL": ("flat", 64, 64, road_floor), "AJ281RKB": ("flat", 64, 64, kerb),
    "AJ281RKS": ("tile", 64, 8, kerb_side), "AJ281RCB": ("wall", 64, 3, cable), "AJ281RBK": ("wall", 8, 10, bracket),
    "AJ281RLP": ("wall", 20, 14, cage_lamp),
    **{f"AJ281RN{n + 1}": ("wall", 32, 96, tally(n + 1, _phase(s))) for s, n in _TALLY},
    # the cellar
    "AJ281CWL": ("tile", 64, 144, bay(False)), "AJ281CWN": ("tile", 64, 144, bay(True)), "AJ281CRW": ("tile", 64, 96, plain(96, seed=9)),
    "AJ281CBU": ("wall", 32, 96, on_brick("AJ28HCL", (4, 28, 28, 64), 976 % 64)), "AJ281CNT": ("wall", 48, 96, on_brick("AJ28HNS", (1, 14, 47, 74), 1008 % 64)),
    "AJ281CRN": ("tile", 64, 96, plain(96, seed=9, age=0.3, damp=0.6)), "AJ281CSH": ("tile", 64, 96, plain(96, BLUE, 10)),
    "AJ281CSN": ("tile", 64, 96, plain(96, BLUE, 10, age=0.2, damp=0.6)), "AJ281CRI": ("tile", 64, 32, riser(False)),
    "AJ281CRJ": ("tile", 64, 32, riser(True)), "AJ281CFL": ("flat", 64, 64, cellar_floor(False)), "AJ281CFN": ("flat", 64, 64, cellar_floor(True)),
    "AJ281CLF": ("flat", 64, 64, land_floor(False)), "AJ281CLN": ("flat", 64, 64, land_floor(True)), "AJ281CCE": ("flat", 64, 64, cellar_ceil(False)),
    "AJ281CCN": ("flat", 64, 64, cellar_ceil(True)), "AJ281CHO": ("tile", 64, 176, hole_edge), "AJ281CFB": ("tile", 64, 96, fall_side), "AJ281CHB": ("wall", 64, 64, heap_face(True)),
    "AJ281CHE": ("wall", 64, 64, heap_face(False)), "AJ281CHT": ("flat", 64, 64, heap_top(False)), "AJ281CHW": ("flat", 64, 64, heap_top(True)),
    # the lane
    "AJ281LWT": ("tile", 64, 256, lane_wall(False)), "AJ281LWN": ("tile", 64, 256, lane_wall(True)), "AJ281LGR": ("flat", 64, 64, grass_ground),
    "AJ281LRL": ("wall", 96, 256, rails(False)), "AJ281LRN": ("wall", 96, 256, rails(True)),
    "AJ281LWA": ("wall", 64, 256, lane_piece(64, 0, False, (1, 0), 201)), "AJ281LWB": ("wall", 64, 256, lane_piece(64, 0, False, (0, 1), 205)),
    "AJ281LWC": ("wall", 64, 256, lane_piece(64, 0, True, seed=201)), "AJ281LWD": ("wall", 64, 256, lane_piece(64, 0, True, seed=207)),
    "AJ281LDO": ("wall", 80, 256, loading_door(0, False)), "AJ281LDN": ("wall", 80, 256, loading_door(0, True)),
    "AJ281LPA": ("wall", 64, 256, plate_piece(0, False, ("СКЛАД", "2"), (38, 62, 122), (232, 232, 224))),
    "AJ281LPB": ("wall", 64, 256, plate_piece(32, False, ("РУКИ", "МЫТЬ"), (226, 222, 206), (150, 38, 32), dot=1.0)),
    "AJ281LPC": ("wall", 64, 256, plate_piece(0, True, ("СКЛАД", "2"), (38, 62, 122), (232, 232, 224))),
    "AJ281LIV": ("wall", 128, 256, ivy(128, _n(-2192))), "AJ281LPT": ("wall", 8, 256, pipe_side(False)), "AJ281LPN": ("wall", 8, 256, pipe_side(True)),
    "AJ281LSD": ("wall", 96, 256, shop_door), "AJ281LHT": ("wall", 16, 14, hopper_side(False)), "AJ281LHN": ("wall", 16, 14, hopper_side(True)), "AJ281LBT": ("wall", 64, 8, beam_side(False)),
    "AJ281LBN": ("wall", 64, 8, beam_side(True)), "AJ281LPU": ("wall", 16, 72, pulley(False)), "AJ281LPV": ("wall", 16, 72, pulley(True)),
    "AJ281LPF": ("wall", 64, 4, fallen_pipe),
    # the way
    "AJ281WNI": ("wall", 64, 72, night), "AJ281WFR": ("wall", 64, 72, steel_window), "AJ281WRV": ("wall", 16, 72, reveal),
    "AJ281WSL": ("flat", 64, 64, sill_flat), "AJ281WRD": ("wall", 48, 28, radiator), "AJ281WRT": ("flat", 64, 64, radiator_top),
    # the store
    "AJ281SRK": ("wall", 128, 80, lattice(False)), "AJ281SPA": ("wall", 128, 80, parcels), "AJ281SRB": ("wall", 64, 112, rack_back),
    "AJ281SRN": ("wall", 128, 112, cave_picture(128, pale_place, _n(-848))), "AJ281SCH": ("wall", 16, 112, cave_picture(16, dirty_cheek, 48)), "AJ281SWS": ("wall", 64, 32, wood_side(False, 32)), "AJ281SWC": ("tile", 64, 32, wood_side(False, 32)),
    "AJ281SWF": ("flat", 64, 64, lambda out: Pic(64, 64).paint(lambda x, y, o: boards(x, y, (146, 108, 66), 8, 327, "x"))),
    "AJ281SWG": ("flat", 64, 64, lambda out: Pic(64, 64).paint(lambda x, y, o: mix(boards(x, y, (96, 86, 70), 8, 327, "x"), (66, 74, 48), 0.5 * vn2(x, y, 9, 329)))),
    "AJ281SWN": ("wall", 64, 24, wood_side(True, 24)), "AJ281SFL": ("flat", 64, 64, rack_lying("L")), "AJ281SFR": ("flat", 64, 64, rack_lying("R")),
    "AJ281SFS": ("tile", 64, 16, rack_step(433)), "AJ281SFB": ("tile", 64, 16, rack_burst(435, 13)), "AJ281SFD": ("tile", 64, 16, rack_burst(438, 11)),
    "AJ281SPL": ("flat", 64, 64, spilled(0)), "AJ281SPR": ("flat", 64, 64, spilled(1)), "AJ281SRS": ("tile", 64, 12, crushed_side),
    "AJ281SRH": ("flat", 64, 64, crushed_top), "AJ281STA": ("wall", 64, 112, cave_picture(64, tariff)), "AJ281STN": ("wall", 64, 112, cave_picture(64, tariff_now)),
    "AJ281SCK": ("wall", 32, 112, cave_picture(32, clock_on)), "AJ281SCN": ("wall", 32, 112, cave_picture(32, clock_now)),
    "AJ281SBT": ("wall", 32, 6, scale_base(False)), "AJ281SBN": ("wall", 32, 6, scale_base(True)), "AJ281SPT": ("flat", 64, 64, scale_top(False)),
    "AJ281SPN": ("flat", 64, 64, scale_top(True)), "AJ281SOT": ("wall", 8, 48, scale_post(False)), "AJ281SON": ("wall", 8, 48, scale_post(True)),
    "AJ281SDT": ("wall", 16, 16, scale_dial(False)), "AJ281SDN": ("wall", 16, 16, scale_dial(True)), "AJ281STR": ("wall", 20, 54, truck),
    "AJ281SWH": ("wall", 12, 12, wheel), "AJ281SIR": ("wall", 32, 6, scale_base(False)), "AJ281SX1": ("wall", 24, 16, box_side(4)),
    "AJ281SX2": ("wall", 24, 16, box_side(1)), "AJ281SXT": ("flat", 64, 64, box_top),
}
