"""MAP30 BEFORE: the safe deposit a building site behind a hoarding, the cell seen being built (tools/site30.py; PLAN.md,
"MAP30 BEFORE: the safe deposit a building site, the cell seen being built"). Every name begins AJ30K.

  AJ30KG   the hoarding's gate (a masked middle texture, 128 by 144 on the wall, drawn at twice the size: patch AJ30KGH,
           textures.txt): two leaves of angle iron, painted the builders' green, filled with galvanised diamond mesh, a
           middle rail; hinges on the outer stiles, a drop bolt at the foot of the left leaf; a chain round the two
           meeting stiles and a brass padlock on it; a small enamel plate NO ADMITTANCE on the right leaf. Clear
           (alpha 0) between the wires and under the leaves.
  AJ30KP   the builders' board on the hoarding north of the gate (its piece's lower texture, 128 by 144 on the wall,
           drawn at four times the size: patch AJ30KPH): the hoarding's panels (look 1's fence, AJJ1QF0) and on them,
           bolted on, a painted board 112 by 72 (z 24..96, its middle 60): SAFE DEPOSIT / HIGH STREET, and pinned to it the drawing, MAP01's
           ground plan from MAP01's own boxes (tools/map_hinges1.py: the hall, the pit, the ledge, the gallery over the
           hall's north side, the cell; the frames as gaps in the walls), blueprint, the cell hatched in red; under it
           TO OPEN NEXT SPRING (ten years before the Institute comes to the town: THEN's kiosk paper
           says THE INSTITUTE: TOMORROW).
  AJ30KE   the dug ground: clay with stones and a few darker wet patches (a flat, and the same as a wall texture for the
           sides of the spoil).
  AJ30KS   the builders' sand by the hoarding (a flat, and the same as a wall texture for the heap's sides).
  AJ30KT   the top of a wall half built: the cell's brick (AJBRICK) seen from above, its joints full of fresh mortar.
  AJ30KL   the ladder lying on the ground (a flat: its rails at columns 41..43 and 53..55, laid by the world's 64 grid,
           so that it falls on the body x 2600..2616; rungs every 16; the clay between).
  AJ30KF   a house's flank: plain brick in MAP09's houses' brick (AJ9XS: bricks 16 by 8), 64 by 128.
  AJ30KB   the backs of the houses beyond the site: MAP09's house (AJ9XS) with a back window where its front door and
           railings are, 64 by 640 laid from the top as the fronts.
  (task map30-leftovers) the wheelbarrow: AJ30KW its tray's side (and its legs), AJ30KX its tray from above (a flat for
  its place on the world's grid), AJ30KY a wheel's face (the clay at its corners), AJ30KZ the tread (a flat); the
  mixer: AJ30KM its stand's side, AJ30KN the stand's top, AJ30KD the drum's side (hoops), AJ30KO the drum from above
  (a flat for its place: the shoulder, the neck's top, the mouth).
"""
import math
import random

from gfx import Img, unpng, shade, DIGITS

K = "AJ30K"
GREEN_PAINT = (52, 84, 60)              # the builders' green: the gate's iron, the board's border and letters
WIRE = (176, 182, 184)                  # galvanised mesh
CREAM = (238, 232, 212)                 # the board's ground
BLUEPRINT, BP_LINE = (36, 72, 150), (226, 236, 250)
RED = (190, 40, 34)
BRASS = (204, 170, 84)

# MAP01's boxes (tools/map_hinges1.py; site30 asserts the cell against map_hinges1.CELL): the hall x 0..768 and the
# ledge x 1024..1280 either side of the pit x 768..1024, all y 0..640; the gallery over the hall's north side y
# 640..832 (x 0..768); the cell x 0..256, y -1500..-1244. The frames (gaps in the walls, 64 wide): the cell's (x 96..160
# in its north wall), RED's far side (the hall's west wall, y 288..352), the hall's frame (its south wall, x 352..416), the
# pit's (its north wall, x 864..928), YELLOW's far side (the ledge's east wall, y 288..352), the gallery's frame (its
# west wall, y 704..768) and BLUE's far side (its north wall, x 352..416)
HALL, PIT, LEDGE = (0, 0, 768, 640), (768, 0, 1024, 640), (1024, 0, 1280, 640)
GALLERY, CELL = (0, 640, 768, 832), (0, -1500, 256, -1244)
GAPS = [("N", CELL, 96, 160), ("W", HALL, 288, 352), ("S", HALL, 352, 416), ("N", PIT, 864, 928),
        ("E", LEDGE, 288, 352), ("W", GALLERY, 704, 768), ("N", GALLERY, 352, 416)]

GLYPHS = dict(DIGITS)
GLYPHS.setdefault("X", ("10001", "01010", "00100", "01010", "10001"))    # (NEXT: the game's font has none)


def write(im, s, x, y, c, dot):
    """The game's 5 by 5 capitals, each dot `dot` pixels square, top left at x, y."""
    for n, ch in enumerate(s):
        if ch == " ":
            continue
        for j, row in enumerate(GLYPHS[ch]):
            for i, on in enumerate(row):
                if on == "1":
                    im.rect(x + (n * 6 + i) * dot, y + j * dot, x + (n * 6 + i + 1) * dot, y + (j + 1) * dot, c)


def width(s, dot):
    return (len(s) * 6 - 1) * dot


def centred(im, s, cx, y, c, dot, shadow=None):
    x = cx - width(s, dot) // 2
    if shadow:
        write(im, s, x + max(1, dot // 3), y + max(1, dot // 3), shadow, dot)
    write(im, s, x, y, c, dot)


def wrap(im, x, y, c):
    im.set(x % im.w, y % im.h, c)


# --- the ground -------------------------------------------------------------------------------------------------------
CLAY = (126, 96, 68)


def earth():
    rnd = random.Random(3071)
    im = Img(64, 64, CLAY)
    im.noise(9, 3072)
    for _ in range(14):                                     # darker damp patches and paler dried ones, wrapped
        cx, cy, r = rnd.randrange(64), rnd.randrange(64), rnd.uniform(3, 7)
        f = rnd.choice((0.84, 0.88, 1.1))
        for y in range(int(cy - r), int(cy + r) + 1):
            for x in range(int(cx - r), int(cx + r) + 1):
                if (x - cx) ** 2 + (y - cy) ** 2 <= r * r * rnd.uniform(0.6, 1.0):
                    p = im.px[(y % 64) * 64 + x % 64]
                    wrap(im, x, y, shade(p[:3], f))
    for _ in range(40):                                     # stones: grey, lit on top, a shadow under
        x, y = rnd.randrange(64), rnd.randrange(64)
        g = rnd.randint(118, 160)
        stone = (g, g - 4, g - 10)
        w = rnd.choice((1, 2, 2, 3))
        for i in range(w):
            wrap(im, x + i, y, shade(stone, 1.15))
            wrap(im, x + i, y + 1, stone)
            wrap(im, x + i, y + 2, shade(CLAY, 0.7))
    return im


def sand():
    """The builders' sand by the hoarding, for the mortar: sharp sand, buff, fine grain, damp darker patches, a few
    small stones; a flat, and the same as a wall texture for the heap's sides."""
    rnd = random.Random(3075)
    base = (184, 160, 112)
    im = Img(64, 64, base)
    im.noise(7, 3076)
    for _ in range(10):                                     # damp patches, wrapped
        cx, cy, r = rnd.randrange(64), rnd.randrange(64), rnd.uniform(3, 8)
        for y in range(int(cy - r), int(cy + r) + 1):
            for x in range(int(cx - r), int(cx + r) + 1):
                if (x - cx) ** 2 + (y - cy) ** 2 <= r * r * rnd.uniform(0.5, 1.0):
                    p = im.px[(y % 64) * 64 + x % 64]
                    wrap(im, x, y, shade(p[:3], 0.9))
    for _ in range(260):                                    # the grain: single lighter and darker grains
        x, y = rnd.randrange(64), rnd.randrange(64)
        p = im.px[y * 64 + x]
        wrap(im, x, y, shade(p[:3], rnd.choice((0.78, 0.84, 1.12, 1.18))))
    for _ in range(12):                                     # small stones
        x, y = rnd.randrange(64), rnd.randrange(64)
        g = rnd.randint(120, 150)
        wrap(im, x, y, (g, g - 6, g - 14))
        wrap(im, x, y + 1, shade(base, 0.7))
    return im


def wall_top():
    """The cell's brick seen from above (AJBRICK's colours): stretchers 32 by 8, the joints full of fresh mortar."""
    rnd = random.Random(3073)
    mortar = (198, 190, 176)
    im = Img(64, 64, mortar)
    im.noise(6, 3074)
    for row in range(8):
        y = row * 8
        off = 16 if row % 2 else 0
        for k in range(3):
            x = off + k * 32 - 32
            c = shade((150, 140, 132), rnd.uniform(0.9, 1.06))
            for yy in range(y + 1, y + 7):
                for xx in range(x + 1, x + 31):
                    if 0 <= xx < 64:
                        im.set(xx, yy, shade(c, 1 + rnd.uniform(-0.05, 0.05)))
    for _ in range(10):                                     # smears of mortar over the bricks
        x, y = rnd.randrange(64), rnd.randrange(64)
        for i in range(rnd.randint(2, 6)):
            wrap(im, x + i, y, shade(mortar, rnd.uniform(0.95, 1.05)))
    return im


def ladder(ground):
    """The ladder lying (a flat on the world's grid: the body x 2600..2616 is columns 40..56): two rails, rungs
    every 16 rows, the clay between."""
    im = Img(64, 64)
    im.px = [list(p) for p in ground.px]
    wood = (168, 128, 82)
    for x0 in (41, 53):
        for y in range(64):
            im.set(x0, y, shade(wood, 1.12))
            im.set(x0 + 1, y, wood)
            im.set(x0 + 2, y, shade(wood, 0.74))
            im.set(x0 + 3, y, shade(CLAY, 0.6))             # its shadow on the clay
    for y0 in (6, 22, 38, 54):
        for x in range(44, 53):
            im.set(x, y0, shade(wood, 1.08))
            im.set(x, y0 + 1, shade(wood, 0.9))
            im.set(x, y0 + 2, shade(CLAY, 0.62))
    return im


# --- the wheelbarrow and the mixer (task map30-leftovers; tools/site30.py BARROW_AT, MIXER_AT) ---------------------
BARROW_GREEN = (58, 92, 64)             # the tray: the builders' green, a shade lighter than the gate's iron
MIXER_ORANGE = (204, 104, 34)
RUBBER_C = (34, 32, 32)
MORTAR = (150, 146, 136)


def tray_side():
    """The wheelbarrow's tray from the side (a 3D floor's side, 12 high under its top): pressed steel in the builders'
    green, the rolled rim a light line along the top, a darker band where the side turns under, mortar splashed on it,
    a few scratches to the bare steel; 64 by 16, its rows from the top (12 shown)."""
    rnd = random.Random(3080)
    im = Img(64, 16, BARROW_GREEN)
    im.noise(5, 3081)
    for x in range(64):
        im.set(x, 0, shade(BARROW_GREEN, 1.45))            # the rolled rim, lit
        im.set(x, 1, shade(BARROW_GREEN, 1.15))
        im.set(x, 2, shade(BARROW_GREEN, 0.62))            # its shadow under it
        for y in range(9, 16):                             # the side turning under: darker toward the foot
            im.set(x, y, shade(BARROW_GREEN, 0.86 - 0.06 * (y - 9)))
    for _ in range(9):                                     # mortar splashed over the rim
        x, n = rnd.randrange(64), rnd.randint(1, 4)
        for y in range(1, 1 + n):
            im.set(x, y, shade(MORTAR, rnd.uniform(0.9, 1.08)))
            if rnd.random() < 0.5:
                im.set((x + 1) % 64, y, shade(MORTAR, 0.9))
    for _ in range(6):                                     # scratches to the bare steel
        x, y = rnd.randrange(64), rnd.randrange(3, 9)
        for i in range(rnd.randint(2, 5)):
            im.set((x + i) % 64, y, (128, 130, 126))
    return im


def tray_top():
    """The tray seen from above (a flat for the world's 64 grid: the body x 2450..2478, y -2731..-2709 is columns
    18..46 and rows 21..43): the rolled rim all round, the steel inside falling to a dark bottom, a little old mortar
    crusted in the bottom and a trowel's worth left at the nose. Outside the tray the flat is never seen (clay)."""
    rnd = random.Random(3082)
    im = Img(64, 64, CLAY)
    x1, y1, x2, y2 = 18, 21, 46, 43
    for y in range(y1, y2):
        for x in range(x1, x2):
            d = min(x - x1, x2 - 1 - x, y - y1, y2 - 1 - y)         # how far in from the rim
            if d == 0:
                c = shade(BARROW_GREEN, 1.4)
            elif d == 1:
                c = shade(BARROW_GREEN, 0.7)
            else:
                c = shade(BARROW_GREEN, max(0.5, 0.95 - 0.07 * d))    # the sides falling in to the bottom
            im.set(x, y, c)
    for _ in range(14):                                    # the old mortar crusted in the bottom, a few grey flecks
        x, y = rnd.randrange(x1 + 6, x2 - 6), rnd.randrange(y1 + 6, y2 - 6)
        im.set(x, y, shade(MORTAR, 0.62))
    cy = (y1 + y2 - 1) / 2
    for y in range(y1 + 5, y2 - 5):                        # a lump of fresh mortar left at the nose
        for x in range(x2 - 13, x2 - 4):
            if (x - (x2 - 8.5)) ** 2 / 16 + (y - cy) ** 2 / 20 <= 1:
                im.set(x, y, shade(MORTAR, 1.08 if y < cy else 0.9))
    return im


def tyre(ground):
    """A wheel's face (a body's side, 12 or 14 high): a black tyre, its tread's edge, a grey steel hub and its bolts,
    in the face's first 12 columns (both wheels' faces are 12 long), the corners the clay it stands in (the body is a box: its corners
    read as the mud round the wheel); 16 by 16, from the top."""
    im = Img(16, 16)
    im.px = [list(ground.px[(y % 64) * 64 + x]) for y in range(16) for x in range(16)]
    cx, cy = 5.5, 6.5
    for y in range(16):
        for x in range(16):
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            if d <= 6.4:
                im.set(x, y, shade(RUBBER_C, 1.35 if y < cy - 3 else 1.0))
            if d <= 3.2:
                im.set(x, y, (120, 122, 124) if d > 1.2 else (70, 72, 74))
    im.set(4, 6, (60, 60, 62))
    im.set(7, 6, (60, 60, 62))
    for y in range(13, 16):                                 # the mud it sinks into
        for x in range(16):
            im.set(x, y, shade(CLAY, 0.8))
    return im


def rubber():
    """The top of a wheel (a flat): the tread, black rubber with its ribs."""
    im = Img(64, 64, RUBBER_C)
    for y in range(0, 64, 3):
        for x in range(64):
            im.set(x, y, shade(RUBBER_C, 1.5))
    return im


def stand_side():
    """The mixer's stand (a body's side, 16 high): orange steel, the engine's cover with a louvred grille, the stand's
    angle-iron frame dark at its edges, rust and spilt cement at the foot; 64 by 16, from the top."""
    rnd = random.Random(3084)
    im = Img(64, 16, MIXER_ORANGE)
    im.noise(6, 3085)
    for x in range(64):
        im.set(x, 0, shade(MIXER_ORANGE, 1.25))
        im.set(x, 15, (70, 52, 40))
        im.set(x, 14, shade(MORTAR, 0.8) if rnd.random() < 0.5 else (90, 62, 40))
    for x0 in (0, 27, 31, 58):                              # the frame's uprights (28 and 24 long faces)
        for y in range(16):
            im.set(x0, y, (58, 46, 40))
    for y in range(4, 11, 2):                              # the engine cover's louvres
        for x in range(6, 22):
            im.set(x, y, shade(MIXER_ORANGE, 0.5))
            im.set(x, y + 1, shade(MIXER_ORANGE, 1.18))
    return im


def stand_top():
    """The stand's top round the drum (a flat): orange steel, cement spilt on it, a few bolts."""
    rnd = random.Random(3086)
    im = Img(64, 64, shade(MIXER_ORANGE, 0.92))
    im.noise(5, 3087)
    for _ in range(50):
        x, y = rnd.randrange(64), rnd.randrange(64)
        im.set(x, y, shade(MORTAR, rnd.uniform(0.8, 1.05)))
    return im


def drum_side():
    """The drum's side (its belly's faces 18 high over the stand, its neck's 8 over the belly): orange, raised hoops,
    lit at the top and darker toward the foot, cement dried in streaks; 16 by 32, from the top. The same in every
    column but the streaks, so the faces of 5 to 9 meet without a seam."""
    rnd = random.Random(3088)
    im = Img(16, 32, MIXER_ORANGE)
    for y in range(32):
        f = 1.25 if y < 2 else 1.08 - 0.012 * y
        for x in range(16):
            im.set(x, y, shade(MIXER_ORANGE, f))
    for y0 in (6, 14, 22):                                 # the hoops
        im.rect(0, y0, 16, y0 + 1, shade(MIXER_ORANGE, 1.35))
        im.rect(0, y0 + 1, 16, y0 + 2, shade(MIXER_ORANGE, 0.6))
    for _ in range(4):                                     # cement run down from the mouth
        x, n = rnd.randrange(16), rnd.randint(3, 9)
        for y in range(1, 1 + n):
            im.set(x, y, shade(MORTAR, rnd.uniform(0.85, 1.0)))
    return im


def drum_top():
    """The drum from above, mouth up (a flat for the world's grid: the octagons round x 2528, y -2784 are centred on
    column 32, row 32): the belly's orange shoulder (22 across), the neck's top (14), its lip with cement on it, the
    dark mouth 9 across, a mixing blade inside."""
    rnd = random.Random(3090)
    im = Img(64, 64, shade(MIXER_ORANGE, 1.1))
    for y in range(64):
        for x in range(64):
            d = ((x - 31.5) ** 2 + (y - 31.5) ** 2) ** 0.5
            if d <= 11:
                im.set(x, y, shade(MIXER_ORANGE, 1.18 - 0.02 * d))     # the belly's shoulder
            if d <= 6.4:
                im.set(x, y, shade(MIXER_ORANGE, 1.28))     # the neck's top
            if d <= 5.4:
                im.set(x, y, shade(MORTAR, 0.95))           # the lip, cement on it
            if d <= 4.4:
                im.set(x, y, (28, 24, 22))                  # the mouth
            if 1.5 <= d <= 4 and abs(x - 31.5) < 0.8:
                im.set(x, y, (78, 70, 64))                  # a blade inside
    for _ in range(8):                                     # cement splashed on the shoulder
        a = rnd.uniform(0, 6.283)
        im.set(round(31.5 + 8.5 * math.cos(a)), round(31.5 + 8.5 * math.sin(a)), shade(MORTAR, 0.8))
    return im


# --- the houses round it -----------------------------------------------------------------------------------------------
BRICK, JOINT = (62, 56, 63), (38, 35, 38)               # MAP09's houses' brick (AJ9XS) and its joints


def flank():
    """A house's flank: plain brick as MAP09's houses' (AJ9XS: bricks 16 by 8, the joints a row and a column)."""
    rnd = random.Random(3075)
    im = Img(64, 128, JOINT)
    for row in range(16):
        y = row * 8
        off = 8 if row % 2 else 0
        for k in range(5):
            x = off + k * 16 - 16
            c = shade(BRICK, rnd.uniform(0.88, 1.1))
            for yy in range(y + 1, y + 8):
                for xx in range(x + 1, x + 16):
                    if 0 <= xx < 64:
                        im.set(xx, yy, c)
    im.noise(4, 3076)
    for _ in range(3):                                      # soot run down from the top here and there
        x = rnd.randrange(60)
        for y in range(rnd.randrange(40, 128)):
            for i in range(3):
                p = im.px[y * 64 + x + i]
                im.set(x + i, y, shade(p[:3], 0.9))
    return im


def backs(front):
    """The backs of the houses beyond the site: MAP09's house (AJ9XS, 64 by 640) with a back window (its upper
    storey's window, lintel and sill, rows 244..336) where its front door and railings are, brick under it (the
    courses kept in step: every piece moved by a multiple of 16 rows)."""
    im = Img(64, 640)
    rows = list(range(0, 388)) + list(range(244, 336)) + list(range(336, 368)) + list(range(512, 640))
    assert len(rows) == 640
    for y, src in enumerate(rows):
        im.px[y * 64:(y + 1) * 64] = [list(p) for p in front.px[src * 64:(src + 1) * 64]]
    return im


# --- the gate ----------------------------------------------------------------------------------------------------------
def gate():
    """AJ30KGH: 256 by 288 (the wall's 128 by 144 at twice the size). Clear but for the iron, the wire, the chain."""
    W, H = 256, 288
    im = Img(W, H, (0, 0, 0, 0))
    iron, lit, dark = GREEN_PAINT, shade(GREEN_PAINT, 1.35), shade(GREEN_PAINT, 0.6)
    top, foot = 4, H - 6                                    # the leaves stand 3 off the ground, 2 under the hoarding's top
    leaves = ((4, 126), (130, 252))                         # each leaf's outer edges (a gap of 4 at the meeting)
    for a, b in leaves:
        # the mesh first: diamonds of galvanised wire 14 across, two strands crossing, a lit and a shaded side
        for y in range(top, foot):
            for x in range(a, b):
                u, v = (x - a + y) % 14, (x - a - y) % 14
                if u == 0 or v == 0:
                    im.set(x, y, WIRE)
                elif u == 1 or v == 1:
                    im.set(x, y, shade(WIRE, 0.62))
        # the angle iron: stiles, top, middle and bottom rails, 6 wide, lit on the top and left
        for x1, y1, x2, y2 in ((a, top, a + 6, foot), (b - 6, top, b, foot), (a, top, b, top + 6), (a, foot - 6, b, foot),
                               (a, 138, b, 144)):
            im.rect(x1, y1, x2, y2, iron)
            im.rect(x1, y1, x2, y1 + 1, lit)
            im.rect(x1, y1, x1 + 1, y2, lit)
            im.rect(x1, y2 - 1, x2, y2, dark)
            im.rect(x2 - 1, y1, x2, y2, dark)
        for x, y in ((a + 3, top + 3), (b - 4, top + 3), (a + 3, foot - 4), (b - 4, foot - 4)):    # gusset rivets
            im.set(x, y, shade(GREEN_PAINT, 1.6))
    for y in (30, 240):                                     # the hinges on the outer stiles: straps and pins
        for x1, x2 in ((0, 14), (W - 14, W)):
            im.rect(x1, y, x2, y + 8, (58, 58, 56))
            im.rect(x1, y, x2, y + 1, (96, 96, 92))
        im.rect(0, y - 4, 3, y + 12, (44, 44, 42))
        im.rect(W - 3, y - 4, W, y + 12, (44, 44, 42))
    im.rect(116, 230, 121, H, (70, 70, 68))                 # the drop bolt at the left leaf's meeting stile, into the ground
    im.rect(113, 228, 124, 234, (88, 88, 84))
    im.rect(116, 230, 117, H, (110, 110, 104))
    # the chain: three turns round the two meeting stiles (oval links, alternately flat and edge on), its tail
    # hanging from the lowest turn to the padlock
    link, link_lit, clear = (84, 84, 88), (156, 156, 160), (0, 0, 0, 0)
    for w in range(3):
        y = 126 + 8 * w + (w % 2)
        for n, x in enumerate(range(108, 148, 5)):
            if n % 2:
                im.rect(x, y + 1, x + 6, y + 3, link)
                im.rect(x, y + 1, x + 6, y + 2, link_lit)
            else:
                im.rect(x, y, x + 6, y + 4, link)
                im.rect(x + 1, y + 1, x + 5, y + 3, clear)
                im.set(x, y, link_lit)
    for n, y in enumerate(range(146, 160, 4)):
        if n % 2:
            im.rect(127, y, 129, y + 5, link)
        else:
            im.rect(126, y, 130, y + 5, link)
            im.rect(127, y + 1, 129, y + 4, clear)
    bx, by = 120, 170                                       # the padlock's body, its shackle through the last links
    im.rect(bx + 3, by - 10, bx + 13, by, (150, 150, 156))
    im.rect(bx + 5, by - 8, bx + 11, by, (0, 0, 0, 0))
    im.rect(bx, by, bx + 16, by + 18, BRASS)
    im.rect(bx, by, bx + 16, by + 2, shade(BRASS, 1.25))
    im.rect(bx, by, bx + 2, by + 18, shade(BRASS, 1.15))
    im.rect(bx + 14, by, bx + 16, by + 18, shade(BRASS, 0.62))
    im.rect(bx, by + 16, bx + 16, by + 18, shade(BRASS, 0.55))
    im.rect(bx + 7, by + 8, bx + 9, by + 13, (40, 34, 20))   # its keyhole
    im.set(bx + 7, by + 7, (40, 34, 20))
    # NO ADMITTANCE: a small enamel plate wired to the right leaf's mesh, at the eye's height
    px1, py1, px2, py2 = 150, 92, 238, 112
    im.rect(px1 + 2, py1 + 2, px2 + 2, py2 + 2, (0, 0, 0, 90))
    im.rect(px1, py1, px2, py2, (240, 238, 230))
    im.frame(px1, py1, px2, py2, RED, 2)
    centred(im, "NO ADMITTANCE", (px1 + px2) // 2, py1 + 5, RED, 1)
    for x in (px1 + 4, px2 - 5):
        im.rect(x, py1 + 3, x + 2, py1 + 5, (90, 90, 90))
    return im


# --- the builders' board ------------------------------------------------------------------------------------------------
def board(fence):
    """AJ30KPH: 512 by 576 (the wall's 128 by 144 at four times the size): the hoarding's two panels (`fence`, 64 by
    144, look 1's AJJ1QF0) and the board bolted on them, its top 48 under the hoarding's (z 96; the pavement is at
    8), its foot at z 24: 112 by 72; bolted at its corners, its shadow on the panels."""
    S = 4
    W, H = 128 * S, 144 * S
    im = Img(W, H)
    for y in range(H):
        for x in range(W):
            im.px[y * W + x] = list(fence.px[(y // S) * fence.w + (x // S) % fence.w])
    x1, y1, x2, y2 = 8 * S, 48 * S, 120 * S, 120 * S
    # its shadow on the panels, the posts it is bolted to (two battens behind its ends, showing under it)
    im.rect(x1 + 10, y1 + 10, x2 + 10, y2 + 10, (0, 0, 0))
    for y in range(y1 + 10, y2 + 10):
        for x in range(x1 + 10, x2 + 10):
            p = fence.px[((y // S) % fence.h) * fence.w + (x // S) % fence.w]
            im.set(x, y, shade(p[:3], 0.62))
    # the board: painted cream, a green border, a lit top edge and a shaded foot
    im.rect(x1, y1, x2, y2, CREAM)
    rnd = random.Random(3077)
    for y in range(y1, y2):                                 # the paint's brush marks, along the board
        f = 1 + rnd.uniform(-0.015, 0.015)
        for x in range(x1, x2):
            if rnd.random() < 0.5:
                im.set(x, y, shade(CREAM, f + rnd.uniform(-0.02, 0.02)))
    im.frame(x1, y1, x2, y2, GREEN_PAINT, 10)
    im.frame(x1 + 14, y1 + 14, x2 - 14, y2 - 14, GREEN_PAINT, 2)
    im.rect(x1, y1, x2, y1 + 2, shade(GREEN_PAINT, 1.5))
    im.rect(x1, y2 - 3, x2, y2, shade(GREEN_PAINT, 0.55))
    im.rect(x2 - 3, y1, x2, y2, shade(GREEN_PAINT, 0.6))
    for bx, byy in ((x1 + 5, y1 + 5), (x2 - 6, y1 + 5), (x1 + 5, y2 - 6), (x2 - 6, y2 - 6)):    # its four bolts
        im.disc(bx, byy, 3, (90, 92, 88))
        im.set(bx - 1, byy - 1, (170, 170, 164))
    cx = (x1 + x2) // 2
    # SAFE DEPOSIT (the fascia's words, AJ29S1) in the builders' green, signwritten with a shadow; HIGH STREET under it
    centred(im, "SAFE DEPOSIT", cx, y1 + 18, GREEN_PAINT, 4, shadow=(150, 150, 126))
    centred(im, "HIGH STREET", cx, y1 + 44, (40, 40, 40), 3)
    # the drawing, pinned on: blueprint paper 102 by 42 on the wall (in the patch's pixels here)
    sx1, sy1, sx2, sy2 = x1 + 20, y1 + 64, x2 - 20, y1 + 250
    im.rect(sx1 + 6, sy1 + 6, sx2 + 6, sy2 + 6, shade(CREAM, 0.7))                         # its shadow on the board
    plan(im, sx1, sy1, sx2, sy2)
    for px, py in ((sx1 + 7, sy1 + 7), (sx2 - 8, sy1 + 7), (sx1 + 7, sy2 - 8), (sx2 - 8, sy2 - 8)):   # drawing pins
        im.disc(px + 1, py + 2, 4, (60, 50, 40))
        im.disc(px, py, 4, RED)
        im.disc(px - 1, py - 1, 1, (240, 150, 140))
    # the builder's line under the drawing
    centred(im, "TO OPEN NEXT SPRING", cx, sy2 + 6, (40, 40, 40), 2)       # (BEFORE: no Institute in the town yet)
    return im


def plan(im, x1, y1, x2, y2):
    """MAP01's ground plan on blueprint paper in the box (patch pixels): MAP01's north to the left (the board faces
    west: as it lies before one looking east at it), its y across, its x down; the cell hatched in red."""
    rnd = random.Random(3078)
    for y in range(y1, y2):
        for x in range(x1, x2):
            im.set(x, y, shade(BLUEPRINT, 1 + rnd.uniform(-0.04, 0.04)))
    im.frame(x1 + 4, y1 + 4, x2 - 4, y2 - 4, BP_LINE, 1)
    write(im, "GROUND PLAN", x1 + 18, y1 + 10, BP_LINE, 2)
    # the scale: MAP01's y from 900 (left) to -1560 (right) across, x from -60 (top) to 1340 (down)
    mx1, my1, mx2, my2 = x1 + 14, y1 + 26, x2 - 14, y2 - 8
    k = min((mx2 - mx1) / 2460, (my2 - my1) / 1400)
    ox = mx1 + ((mx2 - mx1) - 2460 * k) * 0.85        # (room on the left for the gallery's name)
    oy = my1 + ((my2 - my1) - 1400 * k) / 2

    def P(x, y):
        return int(round(ox + (900 - y) * k)), int(round(oy + (x + 60) * k))

    def outline(b, t=2, c=BP_LINE, dashed=False):
        (u1, v1), (u2, v2) = P(b[0], b[3]), P(b[2], b[1])
        for u in range(u1, u2 + 1):
            if not dashed or (u // 4) % 2 == 0:
                im.rect(u, v1, u + 1, v1 + t, c)
                im.rect(u, v2 - t + 1, u + 1, v2 + 1, c)
        for v in range(v1, v2 + 1):
            if not dashed or (v // 4) % 2 == 0:
                im.rect(u1, v, u1 + t, v + 1, c)
                im.rect(u2 - t + 1, v, u2 + 1, v + 1, c)

    def fill(b, c, step=0):
        (u1, v1), (u2, v2) = P(b[0], b[3]), P(b[2], b[1])
        for v in range(v1, v2):
            for u in range(u1, u2):
                if not step or (u + v) % step == 0:
                    im.set(u, v, c)

    fill(PIT, shade(BLUEPRINT, 0.8))                        # the pit: darker, cross-hatched
    fill(PIT, shade(BP_LINE, 0.75), 6)
    fill(CELL, RED, 5)                                      # the cell: hatched in red
    for b in (HALL, LEDGE, CELL):
        outline(b, 3)
    outline(PIT, 2)
    outline(GALLERY, 2, dashed=True)                        # the gallery: over the hall, dashed
    for side, b, a1, a2 in GAPS:                            # the frames: gaps in the walls, a thin line across
        if side in "NS":                                    # (a wall along MAP01's x: down the drawing)
            u = P(0, b[3] if side == "N" else b[1])[0]
            v1, v2 = sorted((P(a1, 0)[1], P(a2, 0)[1]))
            for v in range(v1 + 1, v2):
                for du in range(-3, 4):
                    im.set(u + du, v, BLUEPRINT)
                im.set(u, v, BP_LINE)
        else:                                               # (a wall along MAP01's y: across the drawing)
            v = P(b[0] if side == "W" else b[2], 0)[1]
            u1, u2 = sorted((P(0, a1)[0], P(0, a2)[0]))
            for u in range(u1 + 1, u2):
                for dv in range(-3, 4):
                    im.set(u, v + dv, BLUEPRINT)
                im.set(u, v, BP_LINE)
    # the names, in the drawing's small capitals: in the hall, the pit and the ledge; the gallery's under its strip's
    # end, the cell's under its box
    for name, (x, y) in (("HALL", (384, 320)), ("PIT", (896, 320)), ("LEDGE", (1152, 320))):
        u, v = P(x, y)
        n = width(name, 2)
        im.rect(u - n // 2 - 2, v - 7, u + n // 2 + 3, v + 6, BLUEPRINT)
        write(im, name, u - n // 2, v - 5, BP_LINE, 2)
    u, v = P(768, 640)
    write(im, "GALLERY", u - 4 - width("GALLERY", 2), v + 6, BP_LINE, 2)
    u, v = P(0, -1372)[0], P(256, 0)[1]
    write(im, "CELL", u - width("CELL", 2) // 2, v + 6, BP_LINE, 2)
    # north: an arrow to the left in the top right corner, N under it
    ax, ay = x2 - 46, y1 + 14
    im.rect(ax, ay, ax + 24, ay + 2, BP_LINE)
    for i in range(6):
        im.rect(ax + i, ay - i, ax + i + 1, ay + i + 2, BP_LINE)
    write(im, "N", ax + 28, ay - 4, BP_LINE, 2)


# --- make -------------------------------------------------------------------------------------------------------------
def make(out):
    ground = earth()
    out[f"flats/{K}E.png"] = out[f"textures/{K}E.png"] = ground.png()
    out[f"flats/{K}T.png"] = wall_top().png()
    out[f"flats/{K}S.png"] = out[f"textures/{K}S.png"] = sand().png()
    out[f"flats/{K}L.png"] = ladder(ground).png()
    out[f"textures/{K}F.png"] = flank().png()
    out[f"textures/{K}B.png"] = backs(unpng(out["textures/AJ9XS.png"])).png()
    out[f"textures/{K}W.png"] = tray_side().png()          # the wheelbarrow
    out[f"flats/{K}X.png"] = tray_top().png()
    out[f"textures/{K}Y.png"] = tyre(ground).png()
    out[f"flats/{K}Z.png"] = rubber().png()
    out[f"textures/{K}M.png"] = stand_side().png()         # the mixer
    out[f"flats/{K}N.png"] = stand_top().png()
    out[f"textures/{K}D.png"] = drum_side().png()
    out[f"flats/{K}O.png"] = drum_top().png()
    entries = []
    for name, im, s in ((f"{K}G", gate(), 2), (f"{K}P", board(unpng(out["textures/AJJ1QF0.png"])), 4)):
        out[f"patches/{name}H.png"] = im.png()
        entries.append(f'WallTexture "{name}", {im.w}, {im.h}\n{{\n\tXScale {s}.0\n\tYScale {s}.0\n'
                       f'\tPatch "{name}H", 0, 0\n}}\n')
    old = out.get("textures.txt", b"")
    old = old if isinstance(old, bytes) else old.encode()
    out["textures.txt"] = old + ("\n// MAP30 BEFORE's building site (tools/gfx_site30.py): the gate, the board\n"
                                 + "".join(entries)).encode()
