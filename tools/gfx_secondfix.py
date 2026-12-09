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

The morning (stage 1: src/zscript/map29.zs):
  sprites AJ2A, AJ2B  a street clock's face, the night lab's (gfx_night.clock "going": the dial lit from inside, its
                    glow on the wall), one frame for each minute of STEPS: AJ2A A..Z the first 26, AJ2B A.. the rest
  sprites AJ2C, AJ2D  the same faces without the glow, a brass rim: the lobby's clock, laid over the painted dial of AJ29CK
  sprites AJ2EA0    a bar of the gate, fallen (a flat sprite on the ground)
  textures/AJ29TL   the plate beside the strongroom door, 128 by 336 (MAP01's hall wall, as AJ29CK): a brass plate at eye
                    height (52..24 over the floor, on the dado), TIME LOCK / OPENS 11.45
  textures/AJ29NT   door 4's back wall once the clocked door hangs there, 64 by 96: the same stop at night forty years on
                    (a dark sky, the stop's post and its clock, a lamp, dim)
  textures/AJ29BO   a door of bus 10 with its blind up, 64 by 96 (an upper, from the lintel down): the dark bus inside
  textures/AJ29FA   the first-aid post on the forecourt's west wall, 64 by 640 (MAP08's houses, AJ8XS, laid from the sky's
                    edge at 512): a brick pier instead of the shop's shutter, the FIRST AID plate on the shutter's box over
                    the niche (its mouth 40..120 over the ground)
  textures/AJ29SP   the dock's opened crate, its face 64 by 48: planks (as AJWOOD), SPORTING / DEPT stencilled
  flats/AJ29CO      the same crate opened, from above: straw and paper in it, the lid gone
"""
import random

import gfx
from gfx import Img, shade, text, DIGITS

DIGITS.setdefault("X", ("10001", "01010", "00100", "01010", "10001"))     # as gfx_cinema's
DIGITS.setdefault("K", ("10001", "10010", "11100", "10010", "10001"))
DIGITS.setdefault(".", ("000", "000", "000", "000", "010"))

# The minutes a clock of the morning shows, in order (src/zscript/map29.zs Map29.MinuteOf): 23.50, the night's, then
# from 0.00 to 11.45 every quarter of an hour, the wait on the bench
STEPS = [23 * 60 + 50] + [15 * k for k in range(48)]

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


def wood(w, h, seed):
    """Planks as AJWOOD (gfx.furniture), w by h."""
    im = Img(w, h, (122, 86, 54))
    for x in range(4, w, 9):
        im.rect(x, 0, x + 1, h, (104, 72, 44))
    im.noise(5, seed)
    return im


def indoor_face(v):
    """The lobby's clock at minute v: the night lab's face without its glow, a brass rim."""
    import gfx_clock
    im = Img(40, 40, (0, 0, 0, 0))
    gfx_clock.face(im, 19.5, 19.5, 16, (150, 118, 50), (240, 236, 222), (30, 28, 26), hm=(v // 60, v % 60), rim_w=2,
                   marks="bars", boss=(200, 40, 30))
    return im


def night_stop():
    """Door 4's back wall when the clocked door hangs there: the same stop at night forty years on, seen through it."""
    im = Img(64, 96, (10, 12, 24))
    for y in range(72):                                                # the sky, darker overhead
        f = y / 72
        im.rect(0, y, 64, y + 1, (int(8 + 14 * f), int(10 + 16 * f), int(22 + 26 * f)))
    rnd = random.Random(2951)
    for _ in range(14):                                                # stars
        im.set(rnd.randrange(64), rnd.randrange(44), (150, 150, 170))
    im.rect(0, 58, 64, 72, (20, 20, 26))                               # the houses across the square, unlit
    for x in (6, 22, 44):
        im.rect(x, 62, x + 5, 66, (54, 46, 30))                        # one window still lit
    im.rect(0, 72, 64, 96, (34, 34, 38))                               # the ground, wet and dim
    for y in range(72, 96, 3):
        im.rect(0, y, 64, y + 1, (30, 30, 34))
    im.rect(14, 22, 16, 92, (52, 54, 58))                              # the lamp's standard
    im.rect(10, 20, 20, 23, (60, 62, 66))
    im.disc(15, 18, 7, (58, 54, 42))                                   # its glow
    im.disc(15, 18, 3, (250, 220, 150))
    im.rect(4, 86, 27, 92, (46, 44, 40))                               # its pool on the ground
    im.rect(44, 34, 46, 94, (40, 42, 46))                              # the stop's post and its clock, stopped
    im.disc(45, 32, 6, (40, 42, 46))
    im.disc(45, 32, 5, (150, 146, 124))
    im.rect(45, 28, 46, 32, (30, 28, 26))
    im.rect(45, 32, 48, 33, (30, 28, 26))
    im.rect(40, 40, 50, 48, (70, 60, 40))                              # its route plate
    im.noise(3, 2952)
    return im


def blind_up():
    """A door of bus 10 with its blind up: the dark inside of the bus, seat backs against the far windows."""
    im = Img(64, 96, (16, 16, 20))
    im.rect(0, 0, 64, 4, (54, 56, 60))                                 # the blind rolled up under the lintel
    im.rect(0, 4, 64, 6, (30, 30, 34))
    im.rect(4, 14, 60, 46, (28, 32, 42))                               # the far windows, dark sky
    for x in (4, 31, 58):
        im.rect(x, 14, x + 2, 46, (14, 14, 18))
    for x in (8, 36):                                                  # seat backs
        im.rect(x, 40, x + 20, 62, (40, 30, 28))
        im.rect(x, 40, x + 20, 42, (58, 44, 40))
    im.rect(0, 84, 64, 96, (24, 24, 28))                               # the floor
    im.noise(3, 2953)
    return im


def first_aid():
    """MAP08's houses (AJ8XS) with a brick pier where the shop's fascia and shutter are, the FIRST AID plate on the
    roll shutter's box over the niche (rows 392..472, 120..40 over the ground: map_secondfix.AID)."""
    import gfx_store
    im = gfx_store.street(False)
    c = (74, 62, 62)
    brick = gfx_store.th.brick(64, 640, c, shade(c, 0.6), 2961)
    brick.noise(5, 2962)
    for y in range(352, 512):
        for x in range(64):
            im.px[y * 64 + x] = list(brick.px[y * 64 + x])
    im.rect(0, 376, 64, 392, (96, 98, 104))                            # the roll shutter's box
    im.rect(0, 376, 64, 377, (140, 142, 150))
    im.rect(0, 391, 64, 392, (50, 52, 56))
    im.rect(4, 378, 60, 390, (236, 232, 222))                          # the plate
    im.frame(4, 378, 60, 390, (176, 30, 26))
    text(im, "FIRST AID", 32 - (9 * 6 - 1) // 2, 381, (176, 30, 26), 1)
    im.rect(0, 392, 2, 472, shade(c, 0.5))                             # the niche's reveal
    im.rect(62, 392, 64, 472, shade(c, 0.5))
    return im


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

    # --- the morning (stage 1) -------------------------------------------------------------------------------------
    import gfx_night as GN
    for k, v in enumerate(STEPS):
        a, b = ("AJ2A", "AJ2C") if k < 26 else ("AJ2B", "AJ2D")
        L = chr(65 + k % 26)
        out[f"sprites/{a}{L}0.png"] = GN.clock(v, "going").png(grab=(20, 40))
        out[f"sprites/{b}{L}0.png"] = indoor_face(v).png(grab=(20, 40))

    im = hall(336)                                                     # TIME LOCK / OPENS 11.45, at eye height
    plate = (182, 150, 78)
    y0 = 284                                                           # 52..24 over the floor, on the dado
    im.rect(23, y0 - 1, 105, y0 + 29, (60, 46, 30))
    im.rect(24, y0, 104, y0 + 28, plate)
    im.rect(24, y0, 104, y0 + 1, shade(plate, 1.25))
    im.rect(24, y0 + 27, 104, y0 + 28, shade(plate, 0.6))
    for x, y in ((27, y0 + 3), (100, y0 + 3), (27, y0 + 24), (100, y0 + 24)):
        im.disc(x, y, 1, shade(plate, 0.55))
    text(im, "TIME LOCK", 64 - (9 * 6 - 1) // 2, y0 + 5, (40, 30, 20), 1)
    text(im, "OPENS 11.45", 64 - (11 * 6 - 1) // 2, y0 + 17, (40, 30, 20), 1)
    out["textures/AJ29TL.png"] = im.png()

    out["textures/AJ29NT.png"] = night_stop().png()
    out["textures/AJ29BO.png"] = blind_up().png()
    out["textures/AJ29FA.png"] = first_aid().png()

    im = wood(64, 48, 2971)                                            # the consignment's crate
    im.rect(0, 0, 64, 3, (84, 58, 34))
    im.rect(0, 45, 64, 48, (84, 58, 34))
    for x in (0, 61):
        im.rect(x, 0, x + 3, 48, (96, 66, 40))
    ink = (34, 28, 24)
    text(im, "SPORTING", 32 - (8 * 6 - 1) // 2, 14, ink, 1)
    text(im, "DEPT", 32 - (4 * 6 - 1) // 2, 24, ink, 1)
    out["textures/AJ29SP.png"] = im.png()
    im = Img(64, 64, (176, 150, 92))                                   # opened: straw, a sheet of paper, the planks' edges
    rnd = random.Random(2972)
    for _ in range(260):
        x, y = rnd.randrange(64), rnd.randrange(64)
        im.rect(x, y, x + rnd.randint(2, 6), y + 1, shade((176, 150, 92), rnd.uniform(0.6, 1.25)))
    im.rect(10, 34, 30, 50, (226, 222, 206))
    im.rect(0, 0, 64, 3, (122, 86, 54))
    im.rect(0, 0, 3, 64, (122, 86, 54))
    out["flats/AJ29CO.png"] = im.png()

    im = Img(64, 8, (0, 0, 0, 0))                                      # a bar of the gate, fallen
    im.rect(0, 2, 64, 6, (40, 40, 44))
    im.rect(0, 2, 64, 3, (84, 84, 90))
    for x in (6, 30, 56):
        im.rect(x, 1, x + 3, 7, (60, 44, 34))
    out["sprites/AJ2EA0.png"] = im.png(grab=(32, 4))
