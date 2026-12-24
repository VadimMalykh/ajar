"""MAP22's fire stair to PINK's room (tools/pinkroom22.py): its iron, models and pictures (class AjarFireStair,
src/zscript/map22.zs; src/modeldef.txt). The treads and the landing are 3D floors, seen with the plate drawn here; the
model is what makes a stair of them: a string along each side of the flight, the wall's and the yard's, a handrail on
posts along the yard's, and the counterweight that balances it: an arm out from a girder on the garage's face over the stair's foot, a
cable from it to each string's outer end, and the weight on the wall, high while the stair is down and low while it is up.
POSES poses between the two (A down ... Q up), so that it goes with the treads. The skins are the trial bay's
(gfx_bay22.py), NOW rusted.
Coordinates: x and y the yard's (NOW's), moved to the actor's foot at the end; z from the ground.
  textures/AJ22TS, AJ22TSN, flats/AJ22TP, AJ22TPN   the treads' edge and the chequer plate they are trodden on, THEN, NOW
  textures/AJ22SL, AJ22SLU, AJ22SLN                 the catch in the hole's side: the bus gate's lever, its plate STAIR
"""
import random

import gfx_crew22
import gfx_dayreturn as DR
import pinkstair22 as P
from gfx import Img, shade, unpng
from gfx_bay22 import Bay
from gfx_power import mix
from gfx_dogs3 import vn

POSES = 17
FRAMES = "ABCDEFGHIJKLMNOPQ"
IRON = (66, 71, 78)
RUST = ((58, 36, 26), (98, 58, 36), (126, 74, 44))


def flight(p):
    """The stair at p (0 down, 1 up)."""
    m = Bay()
    g = P.GROUND
    tops = [a + p * (b - a) - g for _, _, a, b in P.TREADS]
    mid = [(x1 + x2) / 2 for x1, x2, _, _ in P.TREADS]
    slope = (tops[-1] - tops[0]) / (mid[-1] - mid[0])
    at = lambda x: tops[0] + (x - mid[0]) * slope
    x1, x2 = P.TREADS[0][0] - 10, P.TREADS[-1][1]
    ys, yn = P.STRINGS
    for y in P.STRINGS:                                                 # the strings, plates 3 thick with a lip along the top
        m.beam((x1, y - 1.5, at(x1) - 14), (x2 - x1, 0, at(x2) - at(x1)), (0, 3, 0), (0, 0, 24), "dark")
        m.beam((x1, y - 2, at(x1) + 9), (x2 - x1, 0, at(x2) - at(x1)), (0, 4, 0), (0, 0, 1.6), "steel")
    posts = [x1 + 2, x1 + 36, x1 + 70, x2 - 2]
    for x in posts:
        m.rod((x, ys, at(x) + 9), (x, ys, at(x) + 42), 1.1, "dark", 6)
    for h, r, mat in ((42, 1.7, "steel"), (26, 0.9, "dark")):           # the handrail, the rail under it
        m.rod((x1 - 3, ys, at(x1 - 3) + h), (x2, ys, at(x2) + h), r, mat, 8)
    # the counterweight: the bracket's arm out from the wall, a brace under it, a sheave at each string, one at the wall
    X, Z, wall = x1 + 2, P.SHEAVE - g, P.WALL
    m.box(X - 2, ys - 4, Z, X + 2, wall, Z + 5, "dark")
    g1, g2 = P.GIRDER                                                   # (over the window, on the piers beside it)
    m.box(g1, wall - 5, Z - 3, g2, wall, Z + 6, "dark")
    m.box(g1, wall - 6, Z + 6, g2, wall, Z + 7.5, "steel")
    for x in (g1, g2 - 8):
        m.box(x, wall - 6.5, Z - 10, x + 8, wall, Z + 12, "dark")
    m.beam((X - 1.5, wall - 5, Z + 5), (0, -26, 0), (3, 0, 0), (0, 0, 3), "steel")
    for y in P.STRINGS:
        m.rod((X, y - 1.4, Z - 4), (X, y + 1.4, Z - 4), 5.5, "steel", 12)
        m.rod((X + 5, y, Z - 4), (X + 5, y, at(X + 5) + 9), 0.7, "black", 5)
        m.box(X + 2, y - 2, at(X + 5) + 6, X + 8, y + 2, at(X + 5) + 13, "steel")
    travel = P.TREADS[0][3] - P.TREADS[0][2]
    top = P.WEIGHT - g - p * travel                                     # it goes down as the stair's end comes up
    wx = X - 8
    m.box(X - 9, yn - 1, Z - 2, X + 2, yn + 1, Z + 3, "dark")
    m.rod((wx, yn, Z), (wx, yn, top), 0.7, "black", 5)
    m.rod((wx, yn, top + 4), (wx, yn, top), 2.2, "steel", 8)
    for k in range(5):                                                  # five cast slabs on a rod
        m.box(wx - 7, wall - 9, top - 8 * (k + 1) + 0.8, wx + 7, wall - 0.6, top - 8 * k, "paint")
    m.v = [(x - P.FOOT[0], y - P.FOOT[1], z) for x, y, z in m.v]
    return m


def plate(now, edge):
    """64 by 64. The tread from above: chequer plate, its bars worn bright; its edge: a folded channel."""
    im = Img(64, 64, IRON)
    for y in range(64):
        for x in range(64):
            k = 0.92 + 0.16 * vn(x, y, 2291, 9)
            if edge:
                k *= (1.5, 1.2, 0.95, 0.95, 0.95, 0.95, 0.8, 0.55)[y % 8]       # (as high as a tread is thick)
                if x % 32 in (2, 3) and y % 8 in (3, 4):
                    k *= 1.45 if y % 8 == 3 else 0.7
            else:
                u, v = x % 8, y % 8
                a = (x // 8 + y // 8) % 2
                bar = (u == v or u == v + 1) if a else (u + v == 7 or u + v == 8)
                if bar and 1 <= u <= 6:
                    k *= 1.5
                elif (u == v + 2) if a else (u + v == 9):
                    k *= 0.7
            c = shade(IRON, k)
            if now:
                f = vn(x, y, 2292 + edge, 8) * 0.7 + 0.3 * vn(x, y, 2294, 3)
                if f > 0.42:
                    c = mix(c, shade(RUST[min(2, int(3 * vn(x, y, 2295, 4)))], k), min(0.85, (f - 0.42) * 5))
                c = mix(c, (120, 114, 100), 0.08)
            im.px[y * 64 + x] = [int(min(255, q)) for q in c] + [255]
    return im


def make(out):
    for k, f in enumerate(FRAMES):
        out[f"models/ajfs22{f.lower()}.obj"] = flight(k / (POSES - 1)).obj()
        out[f"sprites/AJ8F{f}0.png"] = Img(4, 4, IRON).png()             # (the models' sprites: never seen)
    for now, n in ((False, ""), (True, "N")):
        out[f"textures/AJ22TS{n}.png"] = plate(now, True).png()
        out[f"flats/AJ22TP{n}.png"] = plate(now, False).png()
    # (THEN on the hole's side in the depot's painted brick, the crew's room's: gfx_crew22; NOW on MAP10's)
    now_wall = DR.tiled(unpng(out["textures/AJBRICK.png"]), 64, 96)
    hole = gfx_crew22.make(out)
    wall = lambda: DR.tiled(hole, 64, 96)
    lever = dict(gate=True, seed=2296, word="STAIR", hand=44)
    out["textures/AJ22SL.png"] = DR.handle_on(wall(), 96, 0, **lever).png()
    out["textures/AJ22SLU.png"] = DR.handle_on(wall(), 96, 0, up=True, **lever).png()
    out["textures/AJ22SLN.png"] = DR.handle_on(now_wall, 96, 0, now=True, **lever).png()
    DR.thrown("AJ22SL")
