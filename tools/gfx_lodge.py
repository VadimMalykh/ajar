"""MAP19's prologue, the gate lodge (tools/map_paper.py, LODGE; src/zscript/lodge19.zs; PLAN.md, "You are the far side").

    AJ9PA0, AJ9PB0   the inspection lamp over the cell's glass, red and green (AjarLodgeLamp): a round signal lamp, its
                     glass a ball in a black iron cage under a hood, on a wall bracket; drawn at twice its size (the
                     actor's Scale 0.5)
    AJ9BS, AJ9BT     the waiting room's bench, its seat: the front rail and the legs (20 high), the slats on top (flat)
    AJ9BB, AJ9BU     ... its back against the wall: slats on two uprights (60 high), its top rail (flat)
    AJ9SD            the staff door in the staff side's south wall: the Institute's steel staff door with STAFF over it
                     (gfx_institute.face), on the gatehouse's wall CK

BROWN's leaf (AJDR22, AJDK, AJNK) and its far side's surround are gfx.py's (brown_door, BROWN); the signs are
gfx_institute's (map_paper.OWN_SIGNS); the clock is MAP29's lobby clock (Map29Clock, AJ2C / AJ2D); the knock, the
clock's tick and the stamp are tools/sfx.py's (LODGE).
"""
import math
import random

from gfx import Img, shade

IRON = (38, 36, 34)
RED_GLASS = (214, 44, 32)
GREEN_GLASS = (52, 200, 84)


def lamp(glass, lit):
    """32 by 40: the hood, the ball of glass in its cage, the bracket and its wall plate at the back."""
    im = Img(32, 40, (0, 0, 0, 0))
    cx, cy, r = 16, 20, 10
    im.rect(14, 0, 18, 8, shade(IRON, 1.3))                     # the stem from the bracket
    im.rect(15, 0, 16, 8, shade(IRON, 2.0))
    for y in range(8, 12):                                       # the hood: a flat cone
        w = 8 + (y - 8) * 2
        im.rect(cx - w, y, cx + w, y + 1, shade(IRON, 1.6 - 0.15 * (y - 8)))
    im.rect(cx - 14, 12, cx + 14, 13, shade(IRON, 0.7))
    for y in range(cy - r, cy + r + 1):                          # the ball of glass, lit from inside (lit) or by the room
        for x in range(cx - r, cx + r + 1):
            d = math.hypot(x - cx + 0.5, y - cy + 0.5)
            if d > r:
                continue
            t = d / r
            if lit:
                c = tuple(min(255, int(v * (1.35 - 0.55 * t) + 60 * (1 - t) ** 2)) for v in glass)
            else:
                c = shade(glass, 0.55 - 0.25 * t)
            im.set(x, y, c)
    im.disc(cx - 4, cy - 4, 2, (255, 255, 240) if lit else shade(glass, 1.1))   # the highlight
    for x in (cx - 6, cx, cx + 6):                               # the cage's bars over the glass
        for y in range(cy - r + 1, cy + r):
            if math.hypot(x - cx, y - cy) < r - 0.5:
                im.set(x, y, IRON)
    im.rect(cx - r, cy - 1, cx + r + 1, cy + 1, IRON)
    im.rect(cx - 6, cy + r, cx + 7, cy + r + 3, shade(IRON, 1.3))   # the cap underneath
    im.rect(cx - 3, cy + r + 3, cx + 4, cy + r + 5, IRON)
    return im


OAK = (122, 82, 46)                                              # the bench: varnished oak, as BROWN's leaf


def grain(im, x1, y1, x2, y2, c, seed, along="x"):
    """A board of wood from (x1, y1) to (x2, y2): its grain along x or y, lit a little at its top edge."""
    rnd = random.Random(seed)
    ph = rnd.uniform(0, 6)
    for y in range(y1, y2):
        for x in range(x1, x2):
            u, v = (x, y) if along == "x" else (y, x)
            g = 1 + 0.08 * math.sin(v * 1.6 + 2.5 * math.sin(u * 0.07 + ph)) + rnd.uniform(-0.03, 0.03)
            im.set(x, y, shade(c, g))
    if along == "x":
        im.rect(x1, y1, x2, y1 + 1, shade(c, 1.25))
        im.rect(x1, y2 - 1, x2, y2, shade(c, 0.6))
    else:
        im.rect(x1, y1, x1 + 1, y2, shade(c, 1.2))
        im.rect(x2 - 1, y1, x2, y2, shade(c, 0.62))


def bench_front():
    """The seat's front, 64 by 20 from the seat down: the front rail 5 high, under it the dark under the seat and a
    pair of legs at each end of the 64 (a leg every 64 along the bench), the floor's shadow at their feet."""
    im = Img(64, 20, (24, 20, 18))
    grain(im, 0, 0, 64, 5, shade(OAK, 1.05), 2301)
    im.rect(0, 5, 64, 6, (14, 12, 10))
    for x0 in (0, 58):
        grain(im, x0, 6, x0 + 6, 20, shade(OAK, 0.85), 2302 + x0, along="y")
    im.rect(6, 17, 58, 18, (34, 30, 26))                         # the stretcher between the legs
    im.noise(2, 2305)
    return im


def bench_top():
    """The seat from above: five slats along the bench, 11 wide, dark gaps of 2 between them."""
    im = Img(64, 64, (20, 16, 14))
    for k in range(5):
        y0 = 1 + k * 13
        grain(im, 0, y0, 64, y0 + 11, shade(OAK, 1.0 + 0.04 * (k % 2)), 2310 + k)
    im.noise(2, 2316)
    return im


def bench_back():
    """The back, 64 by 64 from its top: three slats along it, 10 high with gaps of 6 (the dark of the wall behind
    them), on uprights at each end of the 64."""
    im = Img(64, 64, (40, 36, 32))
    for x0 in (0, 59):
        grain(im, x0, 0, x0 + 5, 64, shade(OAK, 0.8), 2320 + x0, along="y")
    for k in range(3):
        y0 = 2 + k * 16
        grain(im, 0, y0, 64, y0 + 10, OAK, 2325 + k)
    im.noise(2, 2329)
    return im


def back_top():
    im = Img(64, 64)
    grain(im, 0, 0, 64, 64, shade(OAK, 1.05), 2330)
    return im


def make(out):
    out["sprites/AJ9PA0.png"] = lamp(RED_GLASS, True).png(grab=(16, 40))
    out["sprites/AJ9PB0.png"] = lamp(GREEN_GLASS, True).png(grab=(16, 40))
    out["textures/AJ9BS.png"] = bench_front().png()
    out["flats/AJ9BT.png"] = bench_top().png()
    out["textures/AJ9BB.png"] = bench_back().png()
    out["flats/AJ9BU.png"] = back_top().png()
    import gfx_institute
    import map_institute1 as I1
    n = I1.LOOK or 3
    out["textures/AJ9SD.png"] = gfx_institute.face(n, "CK", I1._shift((864, -32), (928, -32), (0, -1)), "", "STAFF").png()
