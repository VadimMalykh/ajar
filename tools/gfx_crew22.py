"""The field-trial crew's issue room over MAP22's depot THEN (PINK's room, tools/pinkroom22.py) and the way up to it: its
walls, its furniture, the sign over its doorway in the garage's face.

The walls are the depot's own (gfx_look22_1, the garage's ground storey): sand-lime brick over the painted dado, laid from
the ceiling down:
  textures/AJ22PW0   64 x 160  the room's, its floor at 144
  textures/AJ22PH0   64 x 96   the hole's sides
  textures/AJ22PS0   64 x 208  the stairwell's, its foot at 48
  textures/AJ22PN0  192 x 208  ... its north wall whole (from x -112): the dado goes up with the stair
  textures/AJ22PU0  128 x 208  ... the wall south of the stair (from the stair's head down to its foot, as it is faced)
The counter is a body of the map; its front AJ22CT0 (128 x 40) and its end AJ22CE0 (24 x 40).
The rest are models of the trial bay's kit and skin (gfx_bay22.Bay; class AjarBayPart, frames E..H), x out of the wall the
thing stands at, y along it, z from the floor:
  E  the stairwell's handrail on its brackets and the lamp over the stair (origin: the stair's foot, STAIR_AT)
  F  the lamp over the counter
  G  the rack behind the counter: 128 long, 16 deep, four shelves of kit
  H  three lockers, 64 long, 20 deep, 72 high
The sign (gfx_depot.garage puts it on the garage's face: sign_on): STORES, THEN new, NOW faded."""
import math

import gfx_look22_1 as L1
from gfx import Img, shade
from gfx_bay22 import Bay
from gfx_dogs3 import vn
from gfx_power import h32, mix

FOOT, FLOOR = 48, 144                   # the yard's ground, the room's floor
STAIR = (-48, 80)                       # the stair's x: four steps of 32
WELL_CEIL, ROOM_CEIL = 256, 304
STAIR_AT = (-80, 1120)                  # where the handrail's model stands
CREAM = (232, 226, 204)


def painted(w, h, top, dado, left=0, turn=False):
    """The depot's wall, `w` wide, row 0 at the height `top`; column c at x = left + c (turn: left - c); `dado(x)` the
    height of its painted part's foot at x (48 high)."""
    lime, im = L1.lime_img(), Img(w, h)
    mean = sum(L1.LIME)
    for y in range(h):
        z = top - y
        for c in range(w):
            x = left - 1 - c if turn else left + c
            p = lime.px[(int(-z) % 64) * 64 + c % 64]
            f = z - dado(x)
            col = p[:3]
            if f < 48:
                k = 0.7 if f >= 46 else 0.9 + 0.12 * sum(p[:3]) / mean + 0.03 * h32(c, z, 9)
                col = shade(L1.DADO, k)
            im.px[y * w + c] = [int(min(255, v)) for v in col] + [255]
    return im


def slope(x):
    """The dado's foot along the stair: the line of the steps' edges, level before and after them."""
    return FOOT + max(0, min(FLOOR - FOOT, (x - STAIR[0]) * 0.75 + (24 if x > STAIR[0] - 32 else 0)))


def counter(w, h):
    """The counter's front: a plank top's edge, framed panels painted the depot's green, a kick board."""
    im = Img(w, h)
    top, green = (160, 112, 66), shade(L1.DADO, 1.25)
    for y in range(h):
        for x in range(w):
            u = x % 32 if w > 32 else round(x * 31 / (w - 1))
            if y < 4:                                                   # the top's edge, over the front
                c = shade(top, (1.25, 1.05, 0.95, 0.55)[y] * (0.95 + 0.1 * h32(x // 9, 0, 31)))
            elif y >= h - 5:
                c = shade((52, 46, 40), 1.2 if y == h - 5 else 0.9)
            else:
                c = green
                if u in (0, 31):                                        # the joint between two frames
                    c = shade(green, 0.55 if u == 31 else 1.18)
                elif 5 <= u <= 26 and 9 <= y <= h - 10:                 # the sunk panel, lit from above and the left
                    c = shade(green, 0.55 if y == 9 or u == 5 else 1.3 if y == h - 10 or u == 26 else 0.84)
                elif y == 4:
                    c = shade(green, 0.5)                               # the top's shadow
                c = shade(c, 0.96 + 0.08 * vn(x, y, 2301, 5))
            im.px[y * w + x] = [int(min(255, v)) for v in c] + [255]
    return im


def lamp(m, x, y, top, drop):
    """An enamelled shade on a flex, `drop` under the ceiling at `top`."""
    z = top - drop
    m.rod((x, y, top - 1.5), (x, y, top), 3, "dark", 8)
    m.rod((x, y, z + 7), (x, y, top - 1.5), 0.5, "black", 5)
    m.rod((x, y, z + 5), (x, y, z + 9), 1.8, "steel", 8)
    m.rod((x, y, z), (x, y, z + 5), 9, "oil", 14, caps=False, r2=2)
    m.rod((x, y, z - 0.8), (x, y, z), 9.3, "oil", 14, caps=False)
    m.rod((x, y, z + 0.4), (x, y, z + 0.6), 8.4, "enamel", 14, bright=True)
    m.rod((x, y, z - 2.6), (x, y, z + 0.4), 1.6, "enamel", 8, bright=True, r2=2.4)


def rail():
    """The handrail on the stairwell's north wall (y 32 from the origin), the lamp over the stair."""
    m = Bay()
    ox = STAIR_AT[0]
    wall, r = 1152 - STAIR_AT[1], 3.6
    at = lambda x: 24 + (x - STAIR[0]) * 0.75 + 34                      # over the steps' edges (z from the foot)
    x1, x2, x3 = STAIR[0] - 18, STAIR[1] - 32, STAIR[1] - 2             # the foot's end, over the last edge, the head's end
    pts = [(x1, wall, at(x1)), (x1, wall - r, at(x1)), (x2, wall - r, at(x2)), (x3, wall - r, at(x2)), (x3, wall, at(x2))]
    for a, b in zip(pts, pts[1:]):
        m.rod((a[0] - ox, *a[1:]), (b[0] - ox, *b[1:]), 1.5, "beech", 8)
    for x in (x1 + 14, (x1 + x2) / 2 + 2, x2 - 8):                      # its brackets
        z = at(x)
        m.box(x - ox - 1.6, wall - 0.6, z - 7, x - ox + 1.6, wall, z - 1, "dark")
        m.rod((x - ox, wall - 0.4, z - 5), (x - ox, wall - r, z - 1.2), 0.6, "dark", 6)
    lamp(m, 8 - ox, 0, WELL_CEIL - FOOT, 26)
    return m


def room_lamp():
    m = Bay()
    lamp(m, 0, 0, ROOM_CEIL - FLOOR - 40, 56)                             # (it stands on the counter, 40 high)
    return m


def crate(m, x1, y1, x2, y2, z, h, mat="deal"):
    """A box on a shelf: two battens on its front, its lid proud of it."""
    m.box(x1, y1, z, x2, y2, z + h - 1, mat)
    m.box(x1 - 0.3, y1 - 0.3, z + h - 1, x2 + 0.3, y2 + 0.3, z + h, mat)
    for y in (y1 + 1.2, y2 - 2.8):
        m.box(x2, y, z, x2 + 0.5, y + 1.6, z + h - 1, "beech")


def coil(m, x, y, z, r, mat, turns=4):
    """A cable wound flat."""
    for k in range(turns):
        ring = [(x + r * math.sin(t * math.pi / 6), y + r * math.cos(t * math.pi / 6), z + 0.9 + 1.6 * k) for t in range(12)]
        m.wire(ring, 0.9, mat, 5, closed=True)


def rack():
    """The rack of issued kit: six uprights, four shelves; boxes, lamps, cans, cable."""
    m = Bay()
    W, D, H = 64, 15, 88
    for y in (-W, -1, W - 2):
        for x in (0.5, D - 2):
            m.box(x, y, 0, x + 1.5, y + 2, H, "paint")
        for z in (24, 60):
            m.box(2, y + 0.6, z, D - 2, y + 1.4, z + 1.6, "paint")
    shelves = (6, 28, 50, 72)
    for z in shelves:
        m.box(0.8, -W + 0.3, z - 1.4, D - 0.4, W - 0.3, z, "steel")
        m.box(D - 0.6, -W + 0.3, z - 2.6, D, W - 0.3, z + 0.4, "paint")
    a, b, c, d = shelves
    crate(m, 2, -60, 13, -38, a, 15)                                    # the bottom: the heavy boxes, two cans
    crate(m, 2, -34, 13, -8, a, 17, "beech")
    for y in (12, 25):
        m.box(3, y - 5, a, 12, y + 5, a + 14, "oil")
        m.box(4, y - 1, a + 14, 11, y + 1, a + 16.4, "oil")
        m.rod((10, y + 3, a + 14), (10, y + 3, a + 15.6), 1.4, "steel", 8)
    crate(m, 2, 36, 13, 58, a, 12)
    for y in (-54, -42, -30):                                           # hand lamps, a row
        m.box(5, y - 3.4, b, 12, y + 3.4, b + 7, "red")
        m.rod((12, y, b + 4), (13.4, y, b + 4), 2.8, "steel", 10)
        m.wire([(6, y, b + 7), (6.6, y, b + 10), (11, y, b + 10), (11.6, y, b + 7)], 0.5, "black")
    coil(m, 7.5, -13, b, 5, "black")
    crate(m, 2, 6, 13, 26, b, 13)
    coil(m, 7.5, 38, b, 5.4, "brass", 5)
    coil(m, 7.5, 52, b, 4.8, "black", 3)
    for k, y in enumerate((-56, -48, -40, -32)):                        # tins; a toolbox; books of issue
        m.rod((7.5, y, c), (7.5, y, c + 9), 3.4, ("oil", "red", "oil", "steel")[k], 10)
    m.box(3, -24, c, 12, -4, c + 7, "paint")
    m.box(2.7, -24.3, c + 7, 12.3, -3.7, c + 8.2, "paint")
    m.wire([(7.5, -18, c + 8), (7.5, -17, c + 10.4), (7.5, -11, c + 10.4), (7.5, -10, c + 8)], 0.5, "steel")
    for k in range(7):
        m.box(3, 6 + 2.7 * k, c, 11, 8.4 + 2.7 * k, c + 11 - k % 3, ("red", "oil", "black", "paint")[k % 4])
    crate(m, 2, 34, 13, 60, c, 14, "beech")
    crate(m, 2, -58, 13, -34, d, 12)                                    # the top
    for y in (-22, -8, 14, 28):                                         # helmets
        m.rod((7, y, d), (7, y, d + 1), 5.4, "brass", 12)
        m.rod((7, y, d + 1), (7, y, d + 5.4), 4.6, "brass", 12, r2=2.4)
    crate(m, 2, 42, 13, 58, d, 10)
    return m


def lockers(top=True):
    """Three steel lockers side by side on a plinth, a helmet and a box on them (`top` False: nothing, gfx_storefit)."""
    m = Bay()
    W, D, H = 32, 19, 72
    m.box(1, -W + 1, 0, D - 1, W - 1, 4, "dark")
    m.box(0.5, -W, 4, D, W, H, "paint")
    m.box(0.3, -W - 0.4, H, D + 0.6, W + 0.4, H + 1.4, "paint")
    w = 2 * W / 3
    for k in range(3):
        y1, y2 = -W + k * w + 0.8, -W + (k + 1) * w - 0.8
        m.box(D, y1 - 0.8, 4, D + 0.15, y2 + 0.8, H, "dark")            # the gap round the door
        m.box(D, y1, 5.4, D + 1, y2, H - 1.4, "paint")
        for z in (58, 61, 64, 12, 15):                                  # louvres
            m.beam((D + 1, y1 + 4, z), (0, y2 - y1 - 8, 0), (0.9, 0, -1.2), (0, 0, 0.5), "steel")
            m.box(D + 1, y1 + 4, z - 1.6, D + 1.05, y2 - 4, z - 0.4, "black")
        m.box(D + 1, (y1 + y2) / 2 - 3.4, 49, D + 1.4, (y1 + y2) / 2 + 3.4, 53, "brass")      # its number plate
        m.box(D + 1, y2 - 4, 34, D + 1.6, y2 - 1.6, 41, "steel")                                # the handle on its plate
        m.box(D + 1.6, y2 - 3.6, 37, D + 3, y2 - 2, 38.6, "steel")
        m.box(D + 0.2, y1 - 0.5, 14, D + 1.3, y1 + 0.6, 20, "steel")                              # hinges
        m.box(D + 0.2, y1 - 0.5, 54, D + 1.3, y1 + 0.6, 60, "steel")
    if not top:
        return m
    m.rod((9, -18, H + 1.4), (9, -18, H + 2.4), 5.6, "brass", 12)
    m.rod((9, -18, H + 2.4), (9, -18, H + 7), 4.8, "brass", 12, r2=2.4)
    crate(m, 3, 4, 15, 26, H + 1.4, 11)
    return m


def sign_on(p, now=False):
    """The plate STORES over the doorway, on `p`, a Wall of the garage's face at twice its size (48 wide): z 147..163."""
    from gfx import text
    import gfx_dayreturn as DR
    cx, top, bot = p.w // 2, 2 * 164, 2 * 148
    c1, c2 = cx - 44, cx + 44
    p.rect(c1 + 2, top - 2, c2 + 2, bot - 2, (0, 0, 0), 0.3)
    p.rect(c1, top, c2, bot, shade(L1.DADO, 0.6))
    p.rect(c1 + 1, top - 1, c2 - 1, bot + 1, CREAM)
    p.frame(c1 + 4, top - 4, c2 - 4, bot + 4, L1.DADO, 2)
    text(p.im, "STORES", cx - 35, p.z0 - top + 11, L1.DADO, 2)
    for c in (c1 + 2, c2 - 4):
        p.rect(c, (top + bot) // 2 + 1, c + 2, (top + bot) // 2 - 1, (110, 110, 114))
    if now:
        r1, r2 = p.z0 - top, p.z0 - bot
        for r in range(r1, r2):
            for c in range(c1, c2):
                q = p.im.px[r * p.w + c]
                col = mix(tuple(q[:3]), (120, 108, 86), 0.5)
                # rust from the edges and the two screws inwards
                d = min(c - c1, c2 - 1 - c, r - r1, r2 - 1 - r, math.hypot(c - c1 - 3, r - (r1 + r2) / 2) - 3,
                        math.hypot(c2 - 3 - c, r - (r1 + r2) / 2) - 5)
                f = vn(c, r, 2310, 9) * 0.7 + 0.3 * vn(c, r, 2311, 3) - 0.035 * d
                if f > 0.34:
                    col = mix(col, ((58, 36, 26), (98, 58, 36), (126, 74, 44))[min(2, int(3 * vn(c, r, 2312, 3)))],
                              min(0.9, (f - 0.34) * 7))
                p.im.px[r * p.w + c] = [int(v) for v in col] + [255]
        DR.streaks(p.im, c1 + 3, r2 - 14, 3, 2312, 26)
        DR.streaks(p.im, c2 - 4, r2 - 14, 3, 2313, 30)


MODELS = {"E": ("ajcrew22a", rail), "F": ("ajcrew22b", room_lamp), "G": ("ajcrew22c", rack), "H": ("ajcrew22d", lockers)}


def make(out):
    flat = lambda z: lambda x: z
    out["textures/AJ22PW0.png"] = painted(64, 160, ROOM_CEIL, flat(FLOOR)).png()
    hole = painted(64, 96, FLOOR + 96, flat(FLOOR))
    out["textures/AJ22PH0.png"] = hole.png()
    out["textures/AJ22PS0.png"] = painted(64, WELL_CEIL - FOOT, WELL_CEIL, flat(FOOT)).png()
    out["textures/AJ22PN0.png"] = painted(192, WELL_CEIL - FOOT, WELL_CEIL, slope, left=-112).png()
    out["textures/AJ22PU0.png"] = painted(128, WELL_CEIL - FOOT, WELL_CEIL, slope, left=STAIR[1], turn=True).png()
    out["textures/AJ22CT0.png"] = counter(128, 40).png()
    out["textures/AJ22CE0.png"] = counter(24, 40).png()
    for f, (name, build) in MODELS.items():
        out[f"models/{name}.obj"] = build().obj()
        out[f"sprites/AJ8B{f}0.png"] = Img(4, 4, (132, 138, 142)).png()             # (the models' sprites: never seen)
    return hole
