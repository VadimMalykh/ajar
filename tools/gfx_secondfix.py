"""MAP29 "Second Fix"'s pictures (tools/map_secondfix.py): the safe deposit's front, its doors, its clock, the gangway, and
two signs in the lettering of MAP22's shop signs (gfx_square.fascia: 5 by 5 capitals on a painted board).

  textures/AJ29SF   the safe deposit's front: rusticated stone, 64 by 640 laid from the top (a one-sided line under the
                    sky at 512: row r stands at 512 - r), a cornice at the top, a tall narrow barred window in each 64,
                    a granite plinth at the foot. Laid by its place in the world (map_secondfix: m.align).
  textures/AJ29S1   SAFE DEPOSIT, 128 by 16: gilt capitals on black, hung under the porch's edge.
  textures/AJ29S2   TELEPHONE / EXCHANGE, 64 by 16 in two lines: ivory on the exchange's brown, hung under its porch.
  textures/AJ29GO   the great doors from the street, 128 by 128 (top at the porch's ceiling): two oak leaves, iron
                    studs and straps, a stone lintel; shut for good (a later stage gives them no handle either).
  textures/AJ29GI   the same doors from the hall, 128 by 336: MAP01's hall wall (gfx.hall_walls, number 2) with the two
                    leaves in its lowest 192.
  textures/AJ29CK   the clock over the strongroom door, 128 by 208 (an upper laid from the lobby's ceiling at 336 down
                    to the door's reveal at 128): the hall's wall with a round enamel dial, its twelve marks and no hands
                    (a later stage draws them), over a stone lintel.
  textures/AJ29GW   the gangway raised on end, 128 by 256 (its face 128 long): chequer plate between two side stringers
                    with their folded handrail posts, the hinge along its foot, the hoist's eye at its head.
"""
import random

import gfx
from gfx import Img, shade, text, DIGITS

DIGITS.setdefault("X", ("10001", "01010", "00100", "01010", "10001"))     # as gfx_cinema's

STONE = (176, 168, 152)
GRANITE = (104, 102, 104)
GILT = (222, 186, 92)
BLACK = (22, 22, 24)
OAK = (92, 62, 36)
IRON = (40, 40, 44)
BROWN = (86, 56, 34)
IVORY = (232, 224, 200)


def front():
    im = Img(64, 640, STONE)
    im.noise(6, 2901)
    rnd = random.Random(2902)
    for row, y in enumerate(range(24, 470, 32)):                       # courses 32 high, joints offset by half
        im.rect(0, y, 64, y + 2, shade(STONE, 0.62))
        x = 0 if row % 2 else 32
        im.rect(x, y, x + 2, y + 32, shade(STONE, 0.62))
        for _ in range(3):                                             # weathering in the faces
            x0, y0 = rnd.randrange(64), y + 4 + rnd.randrange(24)
            im.rect(x0, y0, x0 + rnd.randint(2, 8), y0 + 1, shade(STONE, 0.86))
    im.rect(0, 0, 64, 18, shade(STONE, 1.08))                          # the cornice and its shadow
    im.rect(0, 14, 64, 18, shade(STONE, 0.78))
    im.rect(0, 18, 64, 24, shade(STONE, 0.5))
    # a tall narrow window in each 64: dark glass, iron bars, a stone surround and sill (182..290 over the pavement)
    im.rect(18, 214, 46, 334, shade(STONE, 1.1))
    im.rect(22, 220, 42, 326, (26, 30, 38))
    for y in range(220, 326):
        f = (y - 220) / 106
        im.rect(22, y, 42, y + 1, tuple(int(c * (1.2 - 0.5 * f)) for c in (30, 36, 48)))
    for x in (26, 31, 36):
        im.rect(x, 220, x + 2, 326, IRON)
    for y in (250, 296):
        im.rect(22, y, 42, y + 2, IRON)
    im.rect(14, 334, 50, 342, shade(STONE, 1.15))
    im.rect(14, 342, 50, 344, shade(STONE, 0.55))
    im.rect(0, 470, 64, 640, GRANITE)                                  # the plinth
    im.noise(5, 2903)
    im.rect(0, 470, 64, 474, shade(GRANITE, 1.3))
    return im


def sign(lines, w, paint, ink, seed):
    im = Img(w, 16, paint)
    im.rect(0, 0, w, 1, shade(paint, 1.6))
    im.rect(0, 15, w, 16, shade(paint, 0.5))
    if len(lines) == 1:
        n = len(lines[0]) * 6 - 1
        text(im, lines[0], (w - n) // 2, 5, ink, 1)
    else:
        for i, s in enumerate(lines):
            n = len(s) * 6 - 1
            text(im, s, (w - n) // 2, 2 + 7 * i, ink, 1)
    im.noise(4, seed)
    return im


def leaves(im, x0, y0, w, h, seed):
    """Two oak leaves side by side in the box (x0, y0, w, h): planks, two iron straps, studs, a ring on each."""
    rnd = random.Random(seed)
    im.rect(x0, y0, x0 + w, y0 + h, OAK)
    for x in range(x0, x0 + w, 8):
        im.rect(x, y0, x + 1, y0 + h, shade(OAK, 0.7))
        for _ in range(4):
            y = y0 + rnd.randrange(h)
            im.rect(x + 2, y, x + 7, y + rnd.randint(2, 6), shade(OAK, 0.9))
    half = w // 2
    im.rect(x0 + half - 1, y0, x0 + half + 1, y0 + h, shade(OAK, 0.4))    # the meeting of the leaves
    for f in (0.22, 0.78):
        y = y0 + int(h * f)
        im.rect(x0, y, x0 + w, y + 5, IRON)
        for x in range(x0 + 6, x0 + w, 12):
            im.disc(x, y + 2, 1, (120, 118, 112))
    for x in (x0 + half - 10, x0 + half + 10):
        im.disc(x, y0 + h // 2, 5, IRON)
        im.disc(x, y0 + h // 2, 3, OAK)
    im.frame(x0, y0, x0 + w, y0 + h, shade(OAK, 0.45), 2)


def make(out):
    out["textures/AJ29SF.png"] = front().png()
    out["textures/AJ29S1.png"] = sign(["SAFE DEPOSIT"], 128, BLACK, GILT, 2911).png()
    out["textures/AJ29S2.png"] = sign(["TELEPHONE", "EXCHANGE"], 64, BROWN, IVORY, 2912).png()

    im = Img(128, 128, shade(STONE, 1.05))                             # from the street
    im.noise(5, 2921)
    im.rect(0, 10, 128, 12, shade(STONE, 0.6))
    leaves(im, 8, 12, 112, 116, 2922)
    out["textures/AJ29GO.png"] = im.png()

    wall = gfx.hall_walls({})[2][0]                                     # MAP01's hall wall (AJHW2), 64 by 336
    def hall(h):
        im = Img(128, h)
        for y in range(h):
            for x in range(128):
                im.px[y * 128 + x] = list(wall.px[y * 64 + x % 64])
        return im
    im = hall(336)                                                     # from the hall
    im.rect(0, 136, 128, 144, (120, 96, 72))
    leaves(im, 4, 144, 120, 192, 2931)
    out["textures/AJ29GI.png"] = im.png()

    im = hall(208)                                                     # the clock over the strongroom door
    cx, cy = 64, 96
    im.disc(cx, cy, 46, (150, 118, 50))
    im.disc(cx, cy, 42, (196, 160, 74))
    im.disc(cx, cy, 39, (240, 236, 222))
    import math
    for k in range(12):
        a = k * math.pi / 6
        for r in range(31, 37 if k % 3 else 38):
            x, y = cx + round(r * math.sin(a)), cy - round(r * math.cos(a))
            im.rect(x - (1 if k % 3 == 0 else 0), y, x + 1, y + 1, BLACK)
    im.disc(cx, cy, 2, BLACK)
    im.rect(0, 192, 128, 208, shade(STONE, 0.95))                      # the lintel over the reveal
    im.rect(0, 192, 128, 194, shade(STONE, 1.2))
    im.rect(0, 206, 128, 208, shade(STONE, 0.5))
    out["textures/AJ29CK.png"] = im.png()

    steel = (120, 124, 130)
    im = Img(128, 256, steel)
    for y in range(0, 256, 8):                                         # chequer plate
        for x in range(12 + (y // 8 % 2) * 8, 116, 16):
            im.rect(x, y + 2, x + 6, y + 4, shade(steel, 1.25))
            im.rect(x, y + 4, x + 6, y + 5, shade(steel, 0.7))
    for x0 in (0, 116):                                                # the stringers, the handrail posts folded on them
        im.rect(x0, 0, x0 + 12, 256, shade(steel, 0.72))
        im.rect(x0 + 4, 0, x0 + 8, 256, shade(steel, 0.9))
        for y in range(24, 256, 56):
            im.rect(x0 + 2, y, x0 + 10, y + 6, (176, 140, 60))
    im.rect(0, 244, 128, 256, (60, 62, 66))                            # the hinge along its foot
    for x in range(8, 128, 24):
        im.rect(x, 242, x + 12, 256, (90, 92, 98))
    im.disc(64, 10, 6, (60, 62, 66))                                   # the hoist's eye at its head
    im.disc(64, 10, 3, steel)
    im.noise(5, 2941)
    out["textures/AJ29GW.png"] = im.png()
