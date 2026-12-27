"""MAP25's theatre THEN (tools/map_opendoor_theatre.py): what it draws of its own. No notices, no signs (Vadim,
2026-11-30: "We need something simple that rather forces the player to do that, not explaining that he should do
that"; PLAN.md "MAP25: the theatre without notices").
  AJ6TN    64x256  the lodge's NOW wall (LA, look 3): the porter's door boarded up
  AJ6TR    64x56   the turnstile's brass rail (a see-through middle texture)
  AJ6TS    64x64   its pedestals' steel
  AJKHA0, AJKIH    the machine hall's key (src/zscript/theatre25.zs AjarHallKey): its sprite and its HUD icon, a steel
                   key on an Institute-blue tag with a clock face (MAP03's room keys are brass on a white tag)
  AJKFA0, AJKIF    the machine's first key (src/zscript/ledger25.zs AjarFirstKey, in the stores' closet NOW; 2026-12-02,
                   PLAN.md "MAP25: the machine's first key behind the stores' red door"): drawn beside the second, told
                   apart at a glance: the same steel key on a red tag with a white figure 1
The field trials room and the crew's job (PLAN.md, "MAP25: the field trials room and the crew's job"; no words
anywhere but the key board's numbers; the emblems are pictures, EMBLEMS):
  AJ6QE<k> 64x160  the wall over the row's k-th doorway (LA, look 2, from the ceiling 256): its enamel plate (the
                   site's emblem, the site's colour under it, a lamp over it: the theatre's lit), a stone lintel; MAP01's
                   cell a card pinned up instead, no lamp. AJ6QJ<k>L/R 16x256 the stone jambs beside it
  AJ6QP    64x96   a test doorway switched off: a dark panel. AJ6QS, AJ6QS1 64x96 a dust sheet hung over one
  AJ6QM    256x256 the town model's plan (the table its rows 64..256): streets, the river, the bus line and stops
  AJ6QB<k>, AJ6QW<k> 64x64 a site's block on the model: its roof (the emblem, four times: any 32 of it shows one)
                   and its sides, in the site's colour. AJ6QT 64x64 the table's side
  AJ6QK    128x160 the porter's key board (the lodge's wall THEN): twelve numbered hooks, eleven keys, the empty
                   one's outline the machine hall's key, a card with the masks on it
  AJ6QC    64x256  a clipboard on a hook (the trials room's west wall)
  AJ6QH    64x176  two coats on hooks (the booth's wall, AJ3XB); AJ6QF0/1 32x176, AJ6QF2 64x80 fresh plaster and new
                   timber round frame 145
  sprites AJQT A..M (map_opendoor_theatre.PROPS): the toolbox, a flask and a mug, tools, a dust sheet, a trolley, a
                   workbench, the model's bus, its lamps (dark, lit), the rack's leaves (GREEN, VIOLET, PINK, BLUE) each
                   with a tag bearing its site's emblem
The arrivals gate, the plain service gate (PLAN.md, "MAP25: the arrivals gate (2026-11-30)";
map_opendoor_theatre.GATE_TEX): a steel frame, six lamps as studs along its lintel, the row's sites in its order and
their colours, the theatre's alone lit (gate_lamp); a pane of dark glass (pane):
  AJ6QGP   64x96   the pane at the back of the opening; AJ6QGW 64x96 the opening's sides, AJ6QGC its floor and head
  AJ6QGL/R, AJ6QGO the frame on the room's face: its two jambs (GATE_JAMB x 256, from the ceiling) and the wall over
                   the opening with the lamps (64 x 160), cut from one picture (surround); AJ6QGO has a brightmap
                   (brightmaps/aj6qgo.png, added to GLDEFS): the lit lamp and its glow
  AJ6QGA   32x256  the plate beside it: an arrow coming out of a doorway, into the room
"""
import random

import math

import gfx
import gfx_institute as GI
from gfx import Img, shade, unpng
import map_opendoor_theatre as T

# (letters the later art of the build may use: these were added here first, and stay, so that nothing drawn after
# this module changes)
gfx.DIGITS.setdefault(",", ("00000", "00000", "00000", "00100", "01000"))
gfx.DIGITS.setdefault(":", ("00000", "00100", "00000", "00100", "00000"))
gfx.DIGITS.setdefault("W", ("10001", "10001", "10101", "11011", "10001"))
gfx.DIGITS.setdefault("K", ("10001", "10010", "11100", "10010", "10001"))
gfx.DIGITS.setdefault("'", ("00100", "00100", "00000", "00000", "00000"))

STEEL, TAG, FACE = (178, 186, 194), (38, 66, 132), (240, 240, 230)
FIRST_TAG = (176, 34, 30)           # the first key's tag (the desk's panel shows each key's bow in its tag's colour)
YELLOW = gfx.DOOR_COLOURS[4]


def blit(im, src, x, y, w, h):
    """src scaled to w x h (nearest) at x, y; its see-through pixels left out."""
    for j in range(h):
        for i in range(w):
            p = src.px[(j * src.h // h) * src.w + i * src.w // w]
            if p[3] > 128:
                im.set(x + i, y + j, p[:3])


def boarded_door():
    """The lodge's service door NOW (64 x 256 of the lodge's wall, 160 show from its ceiling): a leaf of 128 from the
    floor, gone dark, three boards nailed across it."""
    im = GI.on_wall(3, "LA", 64, 0)
    wood = (88, 62, 42)
    top = 160 - 128
    im.rect(0, top - 6, 64, top, (70, 66, 60))                  # the lintel
    im.rect(0, top, 64, 160, wood)
    for x in range(5, 64, 9):
        im.rect(x, top, x + 1, 160, shade(wood, 0.86))
    im.frame(0, top, 64, 160, shade(wood, 0.5), 3)
    im.frame(12, top + 12, 52, top + 58, shade(wood, 0.6), 2)   # the panels
    im.frame(12, top + 70, 52, top + 118, shade(wood, 0.6), 2)
    im.disc(54, top + 66, 3, (150, 126, 70))                    # the handle
    rnd = random.Random(41)
    for n, y in enumerate((top + 24, top + 60, top + 98)):
        tilt = (-3, 3, -2)[n]
        board = shade((150, 118, 78), rnd.uniform(0.82, 1.0))
        for x in range(64):
            yy = y + round(tilt * (x - 32) / 32)
            im.rect(x, yy, x + 1, yy + 12, board)
            im.set(x, yy, shade(board, 0.6))
            im.set(x, yy + 11, shade(board, 0.6))
        for nx in (6, 58):
            ny = y + round(tilt * (nx - 32) / 32) + 6
            im.disc(nx, ny - 3, 1, (58, 56, 60))
            im.disc(nx, ny + 3, 1, (58, 56, 60))
    im.noise(4, 77)
    return im


def rail():
    """The turnstile's rails, 56 high from the floor (lower unpegged): brass, see-through between."""
    im = Img(64, 56, (0, 0, 0, 0))
    brass, dark = (206, 170, 84), (120, 92, 40)
    im.rect(0, 4, 64, 9, brass)
    im.rect(0, 9, 64, 10, dark)
    im.rect(0, 30, 64, 33, shade(brass, 0.85))
    for x in (2, 34):
        im.rect(x, 4, x + 4, 56, brass)
        im.rect(x + 3, 4, x + 4, 56, dark)
    im.rect(0, 52, 64, 56, (70, 70, 74))                          # the foot plate
    return im


def post():
    """The turnstile's pedestals: brushed steel, a black and yellow band at hand height."""
    im = Img(64, 64, (150, 156, 162))
    for y in range(0, 64, 3):
        im.rect(0, y, 64, y + 1, (164, 170, 176))
    im.rect(0, 10, 64, 18, YELLOW)
    for x in range(-8, 72, 8):
        for y in range(10, 18):
            im.rect(x + y - 10, y, x + y - 6, y + 1, (24, 24, 24))
    im.rect(0, 0, 64, 3, (90, 94, 100))
    im.noise(3, 4011)
    return im


def hall_key():
    """The machine hall's key, 28 x 20 as MAP03's room keys are (gfx.py): a steel key, its tag the Institute's blue
    with a white clock face at ten past ten (the clocked door's)."""
    k = Img(28, 20, (0, 0, 0, 0))
    k.disc(6, 8, 5, STEEL)                                       # bow
    k.disc(6, 8, 2, (0, 0, 0, 0))
    k.rect(10, 7, 22, 10, STEEL)                                 # stem
    k.rect(18, 10, 20, 14, STEEL)                                # bits
    k.rect(21, 10, 23, 13, STEEL)
    k.rect(13, 3, 27, 19, TAG)                                   # tag
    k.frame(13, 3, 27, 19, shade(TAG, 0.55), 1)
    k.disc(20, 11, 5, FACE)                                      # the clock face
    for x, y in ((20, 10), (20, 9), (20, 8), (21, 10), (22, 10), (23, 9)):
        k.set(x, y, (30, 30, 36))                                # its hands
    return k


def first_key():
    """The machine's first key, 28 x 20 as the second (hall_key): the same steel key, its tag red with a white 1 on it,
    so that the two are told apart at a glance on the floor and on the HUD."""
    k = Img(28, 20, (0, 0, 0, 0))
    k.disc(6, 8, 5, STEEL)                                       # bow
    k.disc(6, 8, 2, (0, 0, 0, 0))
    k.rect(10, 7, 22, 10, STEEL)                                 # stem
    k.rect(18, 10, 20, 14, STEEL)                                # bits
    k.rect(21, 10, 23, 13, STEEL)
    k.rect(13, 3, 27, 19, FIRST_TAG)                             # tag
    k.frame(13, 3, 27, 19, shade(FIRST_TAG, 0.55), 1)
    k.rect(20, 6, 23, 17, FACE)                                  # the figure 1: its stem, its flag, its foot
    k.rect(18, 7, 20, 9, FACE)
    k.rect(18, 15, 25, 17, FACE)
    return k


# --- the field trials room and the crew's job (2026-11-30) ------------------------------------------------------------
SITE_COL = {"cell": (118, 114, 108), "hotel": (52, 140, 84), "theatre": (176, 36, 48), "station": (44, 76, 150),
            "museum": (196, 150, 64), "observatory": (40, 128, 150)}
ENAMEL, RIM, LIT, DEAD = (30, 44, 92), (232, 232, 224), (255, 206, 90), (74, 74, 80)
PAPER, PENCIL = (236, 230, 210), (96, 96, 104)


def _grid(rows):
    return [[c != "." for c in r] for r in rows]


def _dome():
    g = [[False] * 12 for _ in range(12)]
    for r in range(2, 8):                                            # the dome, its slit open
        half = 5.2 * math.sqrt(max(0.0, 1 - ((7.5 - r) / 5.6) ** 2))
        for c in range(12):
            if abs(c + 0.5 - 6) <= half and not (c in (6,) and r < 6):
                g[r][c] = True
    for r in range(8, 12):                                           # the house under it, its door
        for c in range(1, 11):
            g[r][c] = not (c in (5, 6) and r >= 10)
    for r, c in ((0, 10), (1, 9), (1, 10), (1, 11), (2, 10)):        # a star
        g[r][c] = True
    return g


EMBLEMS = {
    "cell": _grid(["############", "#...#..#...#", "#...#..#...#", "#...#..#...#", "#...#..#...#", "############",
                   "#...#..#...#", "#...#..#...#", "#...#..#...#", "#...#..#...#", "#...#..#...#", "############"]),
    "hotel": _grid(["............", "##..........", "##..........", "##..........", "##.###......", "##.###......",
                    "############", "############", "##........##", "#..........#", "#..........#", "............"]),
    "station": _grid(["............", ".##....####.", ".##....#..#.", "########..#.", "###########.", "###########.",
                      "###########.", ".##..##..##.", ".##..##..##.", "............", "############", "............"]),
    "museum": _grid([".....##.....", "...######...", ".##########.", "############", "............", "##.##..##.##",
                     "##.##..##.##", "##.##..##.##", "##.##..##.##", "............", "############", "############"]),
    "observatory": _dome(),
}


def masks(im, cx, cy):
    """The theatre's two masks, about 24 x 22: comedy (gold, a smile) and tragedy (white, a frown) overlapping (as the
    removed plates of "the porter's door and the stage" drew them)."""
    for dx, dy, face, ink, smile in ((-5, -2, (232, 196, 80), (90, 60, 20), True),
                                     (5, 3, (236, 236, 230), (40, 40, 60), False)):
        x0, y0 = cx + dx, cy + dy
        for j in range(-8, 9):
            half = int(6 * (1 - (j / 8.6) ** 2) ** 0.5)
            im.rect(x0 - half, y0 + j, x0 + half + 1, y0 + j + 1, face)
        for ex in (-4, 2):                                       # the eyes
            im.rect(x0 + ex, y0 - 3, x0 + ex + 2, y0 - 1, ink)
        for i in range(-3, 4):                                   # the mouth
            yy = (y0 + 3 + (1 if abs(i) < 2 else 0)) if smile else (y0 + 4 - (1 if abs(i) < 2 else 0))
            im.set(x0 + i, yy, ink)


def emblem(im, site, cx, cy, big, ink):
    """A site's emblem centred at cx, cy: 24 across (big) or 12. The theatre's is the masks in their own colours."""
    if site == "theatre":
        if big:
            masks(im, cx, cy)
            return
        m = Img(24, 24, (0, 0, 0, 0))
        masks(m, 12, 11)
        for j in range(12):
            for i in range(12):
                p = m.px[(2 * j) * 24 + 2 * i]
                if p[3] > 128:
                    im.set(cx - 6 + i, cy - 6 + j, p[:3])
        return
    g, k = EMBLEMS[site], 2 if big else 1
    for r in range(12):
        for c in range(12):
            if g[r][c]:
                im.rect(cx - 6 * k + c * k, cy - 6 * k + r * k, cx - 6 * k + (c + 1) * k, cy - 6 * k + (r + 1) * k, ink)


def tiled(src, w, h, shift=0, row=0):
    im = Img(w, h)
    for y in range(h):
        for x in range(w):
            im.px[y * w + x] = list(src.px[((y + row) % src.h) * src.w + (x + shift) % src.w])
    return im


def la(w, shift, h=256):
    """The trials room's and the lodge's wall THEN (LA, look 2), w wide from `shift` into its 64, its top h rows."""
    im = GI.on_wall(2, "LA", w, shift)
    if h < im.h:
        out = Img(w, h)
        out.px = [list(p) for p in im.px[:w * h]]
        return out
    return im


def lamp_on(im, cx, cy, lit):
    """The small indicator lamp over a doorway's plate: amber and glowing when the doorway is on."""
    im.disc(cx, cy, 4.5, (60, 60, 64))
    if lit:
        for r, c in ((7.5, (250, 226, 170)), (6, (255, 220, 130))):
            for y in range(int(cy - r), int(cy + r) + 1):
                for x in range(int(cx - r), int(cx + r) + 1):
                    d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
                    if 4.5 < d <= r and 0 <= x < im.w and 0 <= y < im.h:
                        p = im.px[y * im.w + x]
                        im.set(x, y, tuple(int(p[i] * 0.6 + c[i] * 0.4) for i in range(3)))
    im.disc(cx, cy, 3.5, LIT if lit else DEAD)
    im.disc(cx - 1, cy - 1, 1, (255, 255, 236) if lit else (120, 120, 128))


def plate(im, site, cx, top, lamp):
    """The enamel plate of a test doorway (40 x 38 from `top`): the Institute's blue, a white rim, the emblem, the
    site's colour along its foot; its lamp just over it. MAP01's cell: a card pinned up, no lamp."""
    if site == "cell":
        x1, y1, x2, y2 = cx - 15, top + 2, cx + 15, top + 34
        im.rect(x1 + 2, y1 + 2, x2 + 2, y2 + 2, (60, 58, 54))
        im.rect(x1, y1, x2, y2, PAPER)
        im.frame(x1, y1, x2, y2, shade(PAPER, 0.75), 1)
        emblem(im, site, cx, (y1 + y2) // 2, True, PENCIL)
        for px in (x1 + 3, x2 - 4):
            im.disc(px, y1 + 2, 1.2, (190, 40, 40))                 # the drawing pins
        return
    x1, y1, x2, y2 = cx - 20, top, cx + 20, top + 38
    im.rect(x1 + 2, y1 + 2, x2 + 2, y2 + 2, (40, 40, 44))
    im.rect(x1, y1, x2, y2, ENAMEL)
    im.frame(x1, y1, x2, y2, RIM, 2)
    im.rect(x1 + 3, y2 - 7, x2 - 3, y2 - 3, SITE_COL[site])
    emblem(im, site, cx, y1 + 15, True, RIM)
    for sx, sy in ((x1 + 1, y1 + 1), (x2 - 2, y1 + 1), (x1 + 1, y2 - 2), (x2 - 2, y2 - 2)):
        im.set(sx, sy, (150, 150, 156))
    if lamp is not None:
        lamp_on(im, cx, top - 9, lamp)


def lintel(im, y1, y2, arch):
    for y in range(y1, y2):
        for x in range(im.w):
            im.px[y * im.w + x] = list(arch.px[(y % arch.h) * arch.w + x % arch.w])
    im.rect(0, y1, im.w, y1 + 1, shade(arch.px[0][:3], 0.7))


def over_doorway(site, lit, arch, h=160, top=98, shift=32):
    """The wall over a doorway of the trials room (as an upper laid from the ceiling): h rows over the opening."""
    im = la(64, shift, h)
    lintel(im, h - 16, h, arch)
    plate(im, site, 32, top, None if site == "cell" else lit)
    return im


def jamb(shift, arch):
    """A stone jamb of a doorway on the room's face: the wall to 144 from the ceiling, the stone below (the opening's
    96 and the lintel's 16)."""
    im = la(16, shift)
    lintel(im, 144, 256, arch)
    return im


def dark_panel():
    im = Img(64, 96, (26, 30, 38))
    for y in range(96):
        for x in range(64):
            f = 0.85 + 0.3 * y / 96
            im.set(x, y, shade((26, 30, 38), f))
    for x in range(64):                                              # a dull reflection across the glass
        for y in range(96):
            d = abs((x + y * 0.55) - 52)
            if d < 7:
                p = im.px[y * 64 + x]
                im.set(x, y, tuple(min(255, int(v + (7 - d) * 3.2)) for v in p[:3]))
    im.frame(0, 0, 64, 96, (96, 102, 110), 3)
    im.frame(3, 3, 61, 93, (14, 16, 20), 1)
    return im


def dust_sheet(seed, base):
    """A dust sheet hung over an opening from a batten: folds, the hem a little short of the floor, uneven."""
    rnd = random.Random(seed)
    im = Img(64, 96, (0, 0, 0, 0))
    phase = [rnd.uniform(0, 6.3) for _ in range(3)]
    hem = [92 - int(3 * (1 + math.sin(x / 7 + phase[0]))) - rnd.randint(0, 1) for x in range(64)]
    for x in range(64):
        fold = 0.86 + 0.08 * math.sin(x / 4.3 + phase[1]) + 0.06 * math.sin(x / 1.9 + phase[2])
        for y in range(4, hem[x]):
            sag = 0.03 * math.sin((x + y * 0.3) / 6)
            im.set(x, y, shade(base, fold + sag - 0.04 * (y > hem[x] - 4)))
    im.rect(0, 0, 64, 4, (112, 84, 56))                              # the batten
    im.rect(0, 3, 64, 4, (70, 52, 34))
    im.noise(3, seed)
    for p in im.px:                                                  # (noise touched the see-through too)
        if p[3] == 0:
            p[0] = p[1] = p[2] = 0
    return im


def plan():
    """The town model's plan on the table's top: 256 x 256, the table its rows 64..256 (north at the top). Streets,
    the river, two parks, the square, the railway off to the east, the hill under the observatory, the bus line red
    with a stop at every site. A block stands on each site (map_opendoor_theatre.MODEL)."""
    rnd = random.Random(2511)
    land, street, kerb = (204, 200, 180), (228, 226, 216), (176, 172, 156)
    im = Img(256, 256, land)
    for y in range(64, 256, 16):                                      # the survey grid, faint
        im.rect(0, y, 256, y + 1, shade(land, 0.95))
    for x in range(0, 256, 16):
        im.rect(x, 64, x + 1, 256, shade(land, 0.95))

    def at(x, y):                                                     # a point of the level (NOW) on the plan
        return x - T.TABLE[0], 64 + (T.TABLE[3] - y)
    for r in range(48, 8, -8):                                        # the hill, north-east
        im.disc(*at(464, -7248), r, shade((190, 186, 150), 1.0 - r / 400))
    for (x1, y1), (x2, y2) in ((at(262, -7404), at(300, -7418)), (at(440, -7316), at(470, -7330))):      # parks
        im.rect(x1, y1, x2, y2, (150, 178, 118))
        for _ in range(10):
            im.disc(rnd.randint(x1 + 2, x2 - 3), rnd.randint(y1 + 2, y2 - 3), 1.6, (104, 140, 86))
    for t in range(0, 300):                                           # the river, south-east to north-west
        x = 256 - t * 0.9
        y = 250 - t * 0.42 + 6 * math.sin(t / 24)
        im.disc(x, y, 4.5, (120, 160, 196))
    # streets: an avenue east-west through the square, cross streets
    for y in (at(0, -7344)[1], at(0, -7280)[1]):
        im.rect(0, y - 4, 256, y + 4, street)
    for x in (at(368, 0)[0], at(272, 0)[0], at(464, 0)[0]):
        im.rect(x - 4, 64, x + 4, 256, street)
    sq = at(360, -7328) + at(424, -7360)                              # the square
    im.rect(sq[0], sq[1], sq[2], sq[3], (226, 214, 190))
    im.frame(sq[0], sq[1], sq[2], sq[3], kerb, 1)
    for k in range(6):
        im.disc(sq[0] + 6 + 10 * k, sq[1] + 3, 1, (120, 150, 100))      # its trees
    # the railway, from the station off the table's east edge
    rx, ry = at(512, -7368)
    sx, sy = at(480, -7368)
    for y in (ry - 2, ry + 2):
        im.rect(sx, y, 256, y + 1, (90, 86, 84))
    for x in range(sx, 256, 4):
        im.rect(x, ry - 3, x + 1, ry + 4, (120, 100, 80))
    # the bus line: a red strip from stop to stop, a white stop by each site
    stops = [at(x + 16, y - 6) for x, y in ((288, -7296), (320, -7392), (384, -7296), (416, -7392), (480, -7360),
                                            (448, -7264))]
    sqc = at(392, -7340)
    route = [stops[0], (stops[0][0], sqc[1] - 20), (stops[1][0], sqc[1] - 20), stops[1], (stops[1][0], sqc[1]), sqc,
             (stops[2][0], sqc[1]), stops[2], (stops[2][0], sqc[1] - 20), (stops[5][0], sqc[1] - 20), stops[5],
             (stops[5][0], stops[4][1] - 10), (stops[4][0], stops[4][1] - 10), stops[4], (stops[4][0], sqc[1] + 14),
             (stops[3][0], sqc[1] + 14), stops[3]]
    for (x1, y1), (x2, y2) in zip(route, route[1:]):
        n = int(max(abs(x2 - x1), abs(y2 - y1))) + 1
        for i in range(n + 1):
            x, y = x1 + (x2 - x1) * i / n, y1 + (y2 - y1) * i / n
            im.rect(int(x) - 1, int(y) - 1, int(x) + 2, int(y) + 2, (196, 44, 38))
    for x, y in stops + [sqc]:
        im.disc(x, y, 3, (250, 250, 244))
        im.disc(x, y, 1.5, (196, 44, 38))
    im.noise(3, 2512)
    return im


def block_top(site):
    """A site's roof on the model: its colour, the emblem in white, four times (each 32 of the 64 one roof)."""
    col = SITE_COL[site]
    im = Img(64, 64, col)
    for ox in (0, 32):
        for oy in (0, 32):
            im.frame(ox, oy, ox + 32, oy + 32, shade(col, 0.7), 1)
            emblem(im, site, ox + 16, oy + 16, True, (246, 244, 236))
    return im


def block_side(site):
    col = shade(SITE_COL[site], 0.85)
    im = Img(64, 64, col)
    for y in range(4, 64, 8):
        for x in range(3, 64, 6):
            im.rect(x, y, x + 2, y + 3, (236, 232, 200) if site == "theatre" else shade(col, 1.35))
    im.rect(0, 0, 64, 1, shade(col, 1.2))
    return im


def table_side():
    im = Img(64, 64, (96, 64, 40))
    rnd = random.Random(77)
    for y in range(0, 64, 3):
        im.rect(0, y, 64, y + 1, shade((96, 64, 40), rnd.uniform(0.88, 1.06)))
    im.rect(0, 0, 64, 3, (150, 112, 70))
    return im


def small_key(im, x, y, col):
    """A small brass key hanging from a hook at x, y, its tag beside it."""
    im.disc(x, y + 3, 2, col)
    im.disc(x, y + 3, 0.8, (40, 34, 30))
    im.rect(x, y + 5, x + 1, y + 13, col)
    im.rect(x + 1, y + 10, x + 3, y + 11, col)
    im.rect(x + 1, y + 12, x + 3, y + 13, col)
    im.rect(x + 3, y + 4, x + 8, y + 11, (232, 226, 206))           # the tag
    im.frame(x + 3, y + 4, x + 8, y + 11, (160, 150, 130), 1)


def key_board(hall_key):
    """The porter's key board on the lodge's south wall THEN (128 wide, from x -224 east to -352; 160 high from the
    ceiling): a dark panel, twelve hooks numbered over them, eleven keys; on the empty hook (7) a card with the
    masks, and painted under it the outline of the machine hall's key (the HUD's picture). No words."""
    im = la(128, 32, 160)
    x1, y1, x2, y2 = 4, 26, 124, 126
    im.rect(x1 + 2, y1 + 2, x2 + 2, y2 + 2, (30, 28, 26))
    im.rect(x1, y1, x2, y2, (58, 46, 38))
    im.frame(x1, y1, x2, y2, (150, 120, 70), 2)
    brass = (206, 176, 96)
    empty = 7
    for n in range(12):
        col, row = n % 4, n // 4
        cx, cy = x1 + 15 + 30 * col, y1 + 8 + 32 * row
        num = str(n + 1)
        nx = cx - (len(num) * 4 - 1) // 2
        im.rect(nx - 2, cy - 1, nx + len(num) * 4 + 1, cy + 6, (214, 190, 120))
        for i, ch in enumerate(num):
            gfx.digit(im, ch, nx + 4 * i, cy, (40, 30, 20), 1)
        hy = cy + 9
        im.rect(cx, hy, cx + 2, hy + 3, brass)                        # the hook
        im.rect(cx, hy + 2, cx + 4, hy + 3, brass)
        if n + 1 == empty:
            # the outline of the machine hall's key, painted where it hangs; the card with the masks on the hook
            k = hall_key
            ox, oy = cx - 10, hy + 4
            for j in range(k.h):
                for i in range(k.w):
                    if k.px[j * k.w + i][3] < 128:
                        continue
                    edge = any(not (0 <= i + di < k.w and 0 <= j + dj < k.h) or k.px[(j + dj) * k.w + i + di][3] < 128
                               for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)))
                    if edge:
                        im.set(ox + (i * 3) // 4, oy + (j * 3) // 4, (226, 222, 208))
            im.rect(cx + 2, hy + 3, cx + 3, hy + 6, (200, 196, 180))       # the card's string
            im.rect(cx - 5, hy + 6, cx + 10, hy + 21, PAPER)
            im.frame(cx - 5, hy + 6, cx + 10, hy + 21, shade(PAPER, 0.7), 1)
            emblem(im, "theatre", cx + 2, hy + 13, False, None)
        else:
            small_key(im, cx + 1, hy + 2, brass if n % 3 else (180, 182, 188))
    return im


def clipboard():
    """A clipboard on a hook on the trials room's west wall (64 of LA from 48; its wall 256 from the ceiling)."""
    im = la(64, 48)
    hx, hy = 32, 150
    im.rect(hx - 1, hy, hx + 2, hy + 4, (150, 154, 160))
    x1, y1, x2, y2 = 20, 154, 44, 186
    im.rect(x1 + 2, y1 + 2, x2 + 2, y2 + 2, (70, 70, 70))
    im.rect(x1, y1, x2, y2, (150, 110, 64))
    im.rect(x1 + 2, y1 + 6, x2 - 2, y2 - 2, (240, 238, 228))
    im.rect(x1 + 7, y1, x2 - 7, y1 + 5, (170, 172, 178))
    for k, y in enumerate(range(y1 + 9, y2 - 4, 3)):                 # a list (lines, no words), some ticked
        im.rect(x1 + 6, y, x2 - 4 - (k * 5) % 7, y + 1, (130, 130, 150))
        im.rect(x1 + 3, y - 1, x1 + 5, y + 1, (60, 120, 60) if k < 3 else (190, 190, 196))
    im.rect(x2 - 1, y1 + 8, x2 + 1, y1 + 30, (220, 190, 60))          # a pencil on a string
    return im


def coats(booth):
    """Two coats on hooks on the booth's south wall (its wall, from the ceiling 400 THEN: 176 high)."""
    im = tiled(booth, 64, 176)
    im.rect(4, 90, 60, 94, (110, 80, 50))                             # the hook rail, 82 over the floor
    for hx, col in ((18, (54, 60, 84)), (44, (110, 86, 60))):
        im.rect(hx - 1, 92, hx + 1, 98, (180, 170, 140))
        for y in range(96, 146):
            w = 6 + min(8, (y - 96) // 2)
            im.rect(hx - w, y, hx + w, y + 1, shade(col, 0.9 + 0.1 * math.sin(y / 5 + hx)))
        im.rect(hx - 1, 98, hx + 1, 146, shade(col, 0.6))              # the front's line
        for sy in (110, 124, 138):
            im.set(hx + 2, sy, (200, 190, 160))
        im.rect(hx - 13, 104, hx - 10, 140, shade(col, 0.75))          # a sleeve
    return im


def fresh(booth, w, h, casing, top_rows=None):
    """Fresh plaster and new timber round frame 145: the booth's wall, a patch of new plaster from `top_rows` (rows
    from the ceiling 400) down, and the new timber casing beside the opening on `casing`'s side ('L' or 'R' for the
    jambs, 'B' along the foot of the head piece)."""
    im = tiled(booth, w, h)
    rnd = random.Random(w * 7 + h)
    plaster = (226, 216, 198)
    start = top_rows if top_rows is not None else 70
    for x in range(w):
        edge = start + int(4 * math.sin(x / 5.0)) + rnd.randint(0, 2)
        for y in range(max(0, edge), h):
            im.set(x, y, shade(plaster, 0.96 + 0.05 * math.sin((x * 0.7 + y) / 4.0)))
    timber = (214, 172, 110)
    if casing in ("L", "R"):
        x0 = 0 if casing == "L" else w - 8
        for x in range(x0, x0 + 8):
            for y in range(72, h - 6):
                im.set(x, y, shade(timber, 0.92 + 0.08 * math.sin(y / 3.0 + x)))
        im.rect(x0 + (7 if casing == "L" else 0), 72, x0 + (8 if casing == "L" else 1), h - 6, shade(timber, 0.7))
        im.rect(0, h - 6, w, h, (98, 80, 64))                           # the skirting
    else:
        for y in range(h - 8, h):
            for x in range(w):
                im.set(x, y, shade(timber, 0.92 + 0.08 * math.sin(x / 3.0 + y)))
        im.rect(0, h - 8, w, h - 7, shade(timber, 0.7))
    return im


def sprite(w, h):
    return Img(w, h, (0, 0, 0, 0))


def s_toolbox():
    im = sprite(48, 24)
    box = (52, 92, 80)
    im.rect(2, 8, 46, 24, box)
    im.rect(2, 8, 46, 11, shade(box, 1.25))
    im.frame(2, 8, 46, 24, shade(box, 0.6), 1)
    im.rect(14, 2, 34, 4, (60, 60, 64))                               # the handle
    im.rect(14, 2, 16, 9, (60, 60, 64))
    im.rect(32, 2, 34, 9, (60, 60, 64))
    for x in (8, 38):
        im.rect(x, 12, x + 3, 15, (190, 190, 196))                     # the catches
    im.rect(4, 22, 44, 24, shade(box, 0.5))
    return im


def s_flask():
    im = sprite(22, 24)
    im.rect(2, 2, 10, 24, (140, 40, 44))                               # a tartan flask
    for y in range(4, 24, 5):
        im.rect(2, y, 10, y + 1, (40, 90, 60))
    im.rect(4, 2, 6, 24, (40, 90, 60))
    im.rect(2, 0, 10, 3, (190, 190, 196))
    im.rect(13, 15, 20, 24, (236, 230, 214))                           # a mug
    im.frame(18, 17, 22, 21, (236, 230, 214), 1)
    im.rect(14, 15, 19, 16, (120, 80, 50))                             # tea in it
    return im


def s_tools():
    im = sprite(48, 12)
    im.rect(2, 7, 22, 9, (150, 110, 60))                               # a hammer
    im.rect(20, 4, 24, 12, (120, 122, 128))
    im.rect(24, 6, 44, 11, (170, 174, 180))                            # a saw
    for x in range(25, 44, 2):
        im.set(x, 11, (110, 112, 118))
    im.rect(40, 4, 47, 9, (160, 110, 60))
    im.rect(4, 10, 20, 12, (226, 196, 60))                             # a spirit level
    im.rect(11, 10, 13, 12, (120, 200, 160))
    for x in (30, 33, 36):
        im.set(x, 3, (200, 200, 210))                                  # screws
    return im


def s_sheet():
    im = sprite(56, 18)
    rnd = random.Random(9)
    for x in range(56):
        top = int(9 - 7 * math.sin(math.pi * x / 56) - 2 * math.sin(x / 3.1)) + rnd.randint(0, 1)
        for y in range(max(0, top), 18):
            im.set(x, y, shade((222, 218, 204), 0.86 + 0.1 * math.sin(x / 2.7 + y / 3)))
    return im


def s_trolley():
    im = sprite(44, 42)
    al = (170, 176, 184)
    for x in (3, 39):
        im.rect(x, 6, x + 2, 38, al)
    for y in (14, 30):
        im.rect(1, y, 43, y + 2, al)
    im.rect(6, 4, 22, 14, (150, 110, 64))                               # a crate of fittings
    for x in range(8, 22, 4):
        im.rect(x, 6, x + 2, 9, (200, 180, 100))                       # hinges in it
    im.disc(32, 9, 5, (60, 60, 66))                                     # a coil of draught strip
    im.disc(32, 9, 2, (0, 0, 0, 0))
    im.rect(6, 22, 38, 30, (200, 196, 186))                             # boxes of screws
    im.rect(20, 22, 21, 30, (150, 150, 140))
    for x in (5, 39):
        im.disc(x, 39, 2.5, (40, 40, 44))
    return im


def s_bench():
    im = sprite(60, 44)
    wood = (150, 110, 66)
    im.rect(0, 16, 60, 21, wood)
    im.rect(0, 16, 60, 17, shade(wood, 1.25))
    for x in (3, 54):
        im.rect(x, 21, x + 3, 44, shade(wood, 0.7))
    im.rect(3, 36, 57, 38, shade(wood, 0.7))
    im.rect(8, 9, 15, 16, (236, 230, 214))                               # the mug
    im.frame(13, 11, 17, 14, (236, 230, 214), 1)
    im.rect(20, 13, 40, 16, (240, 238, 228))                             # papers
    im.rect(22, 12, 38, 13, (226, 224, 214))
    im.rect(44, 4, 50, 16, (120, 124, 130))                              # a vice
    im.rect(42, 4, 52, 6, (100, 104, 110))
    return im


def s_bus():
    im = sprite(22, 10)
    red = gfx.DOOR_COLOURS[1]
    im.rect(0, 1, 22, 8, red)
    im.rect(1, 2, 21, 4, (220, 230, 236))
    for x in range(4, 21, 4):
        im.rect(x, 2, x + 1, 4, red)
    im.rect(0, 0, 22, 1, shade(red, 0.7))
    for x in (4, 17):
        im.disc(x, 8, 1.6, (30, 30, 34))
    return im


def s_lamp(lit):
    im = sprite(11, 16)
    im.rect(5, 6, 6, 16, (90, 92, 98))
    if lit:
        im.disc(5, 4, 4.5, (255, 236, 170))
        im.disc(5, 4, 3, (255, 210, 90))
    else:
        im.disc(5, 4, 2.5, (66, 66, 72))
        im.set(4, 3, (130, 130, 140))
    return im


def s_leaf(colour, site):
    """A door leaf waiting on the rack (the game's own leaf, gfx.door), a manila tag on its knob with the site's
    emblem."""
    im = gfx.door(colour)
    im.rect(52, 50, 53, 56, (60, 56, 50))
    x1, y1, x2, y2 = 44, 56, 60, 74
    im.rect(x1, y1, x2, y2, (216, 196, 148))
    im.frame(x1, y1, x2, y2, (150, 130, 90), 1)
    im.disc(52, y1 + 2, 1, (120, 100, 70))
    emblem(im, site, 52, y1 + 10, False, shade(SITE_COL[site], 0.8))
    return im


# --- the arrivals gate (2026-11-30): the plain service gate -------------------------------------------------------
STEEL_G = (166, 172, 180)


def mix(a, b, f):
    return tuple(int(a[i] * (1 - f) + b[i] * f) for i in range(3))


def gate_lamp(im, bm, cx, cy, r, site, lit):
    """One lamp of the gate's indicator, a stud on the lintel: a dark bezel ring, the glass in the site's own colour.
    Lit: the colour at full strength (its brightest channel 255: red stays red, no white in it), a pinpoint of
    reflection, a glow of the same colour on the steel round it, all of it in the brightmap bm (whatever the room's
    light). Dark: the same colour dimmed, still plainly that colour against the steel, a glint on the glass."""
    col = SITE_COL[site]
    if lit:
        hot = tuple(min(255, int(c * 255 / max(col))) for c in col)
        for y in range(int(cy - r - 3), int(cy + r + 4)):
            for x in range(int(cx - r - 3), int(cx + r + 4)):
                d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
                if r < d <= r + 3 and 0 <= x < im.w and 0 <= y < im.h:
                    t = 1 - (d - r) / 3
                    p = im.px[y * im.w + x]                      # the steel in that light: tinted, not whitened
                    tint = tuple(min(255, int(p[i] * hot[i] / 255 * 1.3 + hot[i] * 0.2)) for i in range(3))
                    im.set(x, y, mix(p[:3], tint, 0.9 * t))
                    bm.set(x, y, (int(140 * t),) * 3)
    im.disc(cx, cy, r, (58, 60, 66))
    if lit:
        im.disc(cx, cy, r - 1, hot)
        bm.disc(cx, cy, r - 1, (255, 255, 255))
        im.set(int(cx - r * 0.4), int(cy - r * 0.4), mix(hot, (255, 255, 255), 0.45))
    else:
        im.disc(cx, cy, r - 1, mix(col, (20, 20, 24), 0.5))
        im.set(int(cx - r * 0.4), int(cy - r * 0.4), mix(col, (255, 255, 255), 0.5))
        im.set(int(cx - r * 0.4) + 1, int(cy - r * 0.4), mix(col, (255, 255, 255), 0.25))


def pane():
    """The dark glass at the back of the gate: deep blue-black, lighter where it takes the room's light at the top, two
    soft streaks of reflection across it; a steel frame with screws. It must read as glass: neither a hole nor a
    wall."""
    im = Img(64, 96)
    top, low = (46, 58, 74), (12, 16, 24)
    for y in range(96):
        base = mix(top, low, min(1.0, y / 70))
        for x in range(64):
            c = base
            for at, w, k in ((30, 9, 30), (50, 3, 22), (12, 2, 12)):         # streaks, slanting down to the right
                d = abs((x - y * 0.45) - at + 20)
                if d < w:
                    c = mix(c, (150, 170, 196), k / 100 * (1 - d / w))
            im.set(x, y, c)
    for x in range(64):                                                   # the room's floor caught low in the glass
        for y in range(70, 78):
            p = im.px[y * 64 + x]
            im.set(x, y, mix(p[:3], (90, 96, 104), 0.18 * (1 - abs(y - 74) / 4)))
    im.frame(0, 0, 64, 96, STEEL_G, 4)
    im.frame(4, 4, 60, 92, shade(STEEL_G, 0.45), 1)
    for x, y in ((2, 2), (61, 2), (2, 93), (61, 93), (2, 48), (61, 48)):
        im.set(x, y, (90, 92, 98))
    return im


def surround(shift):
    """The steel frame on the room's wall, 8 a side (T.GATE_JAMB) and the lintel 16, the six lamps as studs along the
    lintel, the row's sites west to east (T.SITES), the theatre's lit. 80 x 256 from the ceiling: the opening is cols
    8..72, rows 160..256. Returns the picture and its brightmap."""
    J = T.GATE_JAMB
    im = la(64 + 2 * J, shift)
    bm = Img(im.w, im.h, (0, 0, 0))
    for x1, y1, x2, y2 in ((0, 144, J, 256), (im.w - J, 144, im.w, 256), (0, 144, im.w, 160)):
        for y in range(y1, y2):
            for x in range(x1, x2):
                im.set(x, y, shade(STEEL_G, 0.94 + 0.06 * math.sin(y * 1.7 + x * 0.3)))
    im.rect(0, 144, im.w, 145, shade(STEEL_G, 1.2))
    im.rect(0, 144, 1, 256, shade(STEEL_G, 1.15))
    im.rect(im.w - 1, 144, im.w, 256, shade(STEEL_G, 0.55))
    im.rect(J - 1, 159, J, 256, shade(STEEL_G, 0.45))
    im.rect(im.w - J, 159, im.w - J + 1, 256, shade(STEEL_G, 0.45))
    im.rect(J, 159, im.w - J, 160, shade(STEEL_G, 0.45))
    for y in (170, 210, 250):
        for x in (3, im.w - 4):
            im.set(x, y, (96, 98, 104))
    step = 10
    for k, (site, _, _) in enumerate(T.SITES):
        gate_lamp(im, bm, im.w / 2 + (k - 2.5) * step, 152, 4.4, site, site == "theatre")
    return im, bm


def gate_plate(shift):
    """The plate beside the gate (32 of the wall, from the ceiling 256): enamel, an arrow coming out of a doorway, to
    the left: out of the gate (to its right, seen from the room) into the room."""
    im = la(32, shift)
    x1, y1, x2, y2 = 2, 162, 30, 196
    im.rect(x1 + 2, y1 + 2, x2 + 2, y2 + 2, (40, 40, 44))
    im.rect(x1, y1, x2, y2, ENAMEL)
    im.frame(x1, y1, x2, y2, RIM, 2)
    im.frame(18, 168, 26, 190, RIM, 1)                                    # the doorway
    im.rect(19, 189, 26, 190, RIM)
    im.rect(10, 178, 22, 181, LIT)                                        # the arrow out of it
    for i in range(6):
        im.rect(5 + i, 179 - i, 6 + i, 180 + i + 1, LIT)
    for sx, sy in ((x1 + 1, y1 + 1), (x2 - 2, y1 + 1), (x1 + 1, y2 - 2), (x2 - 2, y2 - 2)):
        im.set(sx, sy, (150, 150, 156))
    return im


def steel_sheet(seed):
    im = Img(64, 64)
    rnd = random.Random(seed)
    for y in range(64):
        f = 0.9 + 0.08 * rnd.random()
        for x in range(64):
            im.set(x, y, shade(STEEL_G, f * (0.97 + 0.03 * math.sin(x * 2.1))))
    im.frame(0, 0, 64, 64, shade(STEEL_G, 0.6), 1)
    return im


def arrivals(out):
    """The arrivals gate's art: the frame cut into its jambs and the wall over the opening (that one with a
    brightmap, for the lit lamp), the pane, the opening's steel, the plate."""
    g, J = T.GATE_TEX, T.GATE_JAMB
    (_, gn), _ = T.GATE
    sur, bm = surround((-(gn + J)) % 64)                  # the east wall's LA, from the frame's north end
    def cut(src, x1, x2, h):
        im = Img(x2 - x1, h)
        for y in range(h):
            im.px[y * im.w:(y + 1) * im.w] = [list(p) for p in src.px[y * src.w + x1:y * src.w + x2]]
        return im
    out[f"textures/{g['left']}.png"] = cut(sur, 0, J, 256).png()
    out[f"textures/{g['over']}.png"] = cut(sur, J, J + 64, 160).png()
    out[f"textures/{g['right']}.png"] = cut(sur, J + 64, 2 * J + 64, 256).png()
    out[f"brightmaps/{g['over'].lower()}.png"] = cut(bm, J, J + 64, 160).png()
    out["gldefs.txt"] = (out.get("gldefs.txt", b"") + f'\nbrightmap texture "{g["over"]}"\n{{\n\tmap '
                         f'"brightmaps/{g["over"].lower()}.png"\n}}\n'.encode())
    out[f"textures/{g['pane']}.png"] = pane().png()
    out[f"textures/{g['side']}.png"] = steel_sheet(2534).png()
    out[f"flats/{g['flat']}.png"] = steel_sheet(2535).png()
    (_, pn), _ = T.PLATE_AT
    out[f"textures/{g['plate']}.png"] = gate_plate((-pn) % 64).png()


def trials(out):
    arch = unpng(out["textures/AJARCH.png"])
    booth = unpng(out["textures/AJ3XB.png"])
    for k, (site, _, state) in enumerate(T.SITES):
        over, left, right = T.emblem_tex(k)
        x1, x2 = T.ROW[k]
        out[f"textures/{over}.png"] = over_doorway(site, state == "portal", arch, shift=x1 % 64).png()
        out[f"textures/{left}.png"] = jamb((x1 - T.JAMB) % 64, arch).png()
        out[f"textures/{right}.png"] = jamb(x2 % 64, arch).png()
        out[f"flats/AJ6QB{k}.png"] = block_top(site).png()
        out[f"textures/AJ6QW{k}.png"] = block_side(site).png()
    arrivals(out)
    out[f"textures/{T.TEX['panel']}.png"] = dark_panel().png()
    out[f"textures/{T.TEX['sheet']}.png"] = dust_sheet(5, (228, 224, 212)).png()
    out[f"textures/{T.TEX['sheet1']}.png"] = dust_sheet(11, (206, 200, 186)).png()
    out[f"flats/{T.TEX['plan']}.png"] = plan().png()
    out[f"textures/{T.TEX['table']}.png"] = table_side().png()
    out[f"textures/{T.TEX['board']}.png"] = key_board(hall_key()).png()
    out[f"textures/{T.TEX['clip']}.png"] = clipboard().png()
    out[f"textures/{T.TEX['coats']}.png"] = coats(booth).png()
    out[f"textures/{T.TEX['fresh0']}.png"] = fresh(booth, 32, 176, "R").png()
    out[f"textures/{T.TEX['fresh1']}.png"] = fresh(booth, 32, 176, "L").png()
    out[f"textures/{T.TEX['fresh_up']}.png"] = fresh(booth, 64, 80, "B", top_rows=50).png()
    sprites = {"toolbox": s_toolbox(), "flask": s_flask(), "tools": s_tools(), "sheet": s_sheet(),
               "trolley": s_trolley(), "bench": s_bench(), "bus": s_bus(), "lamp": s_lamp(False),
               "lamp_lit": s_lamp(True), "leaf_green": s_leaf(3, "hotel"), "leaf_violet": s_leaf(5, "station"),
               "leaf_pink": s_leaf(6, "museum"), "leaf_blue": s_leaf(2, "observatory")}
    assert set(sprites) == set(T.PROPS)
    for name, fr in T.PROPS.items():
        im = sprites[name]
        out[f"sprites/AJQT{chr(65 + fr)}0.png"] = im.png(grab=(im.w // 2, im.h))


# --- PINK's store (map_opendoor_theatre.issue_store, ajarmap.store_shutter) ----------------------------------------
STENCIL = (38, 36, 40)


def stencil_six(im, cx, cy, h, seed):
    """A big 6 stencilled on the wall, h high, its middle at cx, cy: square-shouldered, two bridges that hold the
    counter, the paint a little thin here and there."""
    w, s, mid, gap = 0.7 * h, 0.2 * h, 0.42 * h, max(1.5, 0.035 * h)
    def rr(u, v, x1, y1, x2, y2, r):
        dx, dy = max(x1 + r - u, 0, u - x2 + r), max(y1 + r - v, 0, v - y2 + r)
        return x1 <= u <= x2 and y1 <= v <= y2 and dx * dx + dy * dy <= r * r
    def ink(u, v):
        if not rr(u, v, 0, 0, w, h, 0.26 * h) or rr(u, v, s, mid + s, w - s, h - s, 0.1 * h):
            return False
        if s < v < mid and u > s and not (u > w - s and v < 1.35 * s):
            return False
        if v >= mid and u > w / 2 and not rr(u, v, 0, mid, w, h, 0.26 * h):
            return False
        return not (abs(u - w / 2) < gap and v > mid)
    rnd = random.Random(seed)
    x0, y0 = cx - w / 2, cy - h / 2
    for y in range(max(0, int(y0) - 1), min(im.h, int(y0 + h) + 2)):
        for x in range(max(0, int(x0) - 1), min(im.w, int(x0 + w) + 2)):
            n = sum(ink(x + (i + 0.5) / 4 - x0, y + (j + 0.5) / 4 - y0) for i in range(4) for j in range(4)) / 16
            f = n * (0.72 if rnd.random() < 0.1 else 0.93)
            if f:
                im.set(x, y, mix(im.px[y * im.w + x][:3], STENCIL, f))


def store(out):
    import ajarmap
    import gfx_dayreturn as DR
    import gfx_storefit
    n = T.STORE_TEX
    way = ajarmap.STORE_WAY[1] - ajarmap.STORE_WAY[0]
    # the trials room's face over the opening (north end first), the store's (south end first; both times)
    im = la(way, -T.STORE_WAY[1] % 64, T.TRIALS_CEIL - ajarmap.STORE_WAY_H)
    stencil_six(im, way / 2, im.h - 46, 68, 2561)
    out[f"textures/{n['six']}.png"] = im.png()
    im = tiled(unpng(out["textures/AJSAFE.png"]), way, ajarmap.STORE_SIZE[2] - ajarmap.STORE_WAY_H, ajarmap.STORE_WAY[0] % 64)
    stencil_six(im, way / 2, im.h / 2, 42, 2562)
    out[f"textures/{ajarmap.STORE_SIX}.png"] = im.png()
    # the shutter: new THEN, dull NOW; its bottom bar, the room's furniture and the handle's models: gfx_storefit
    gfx_storefit.make(out, {n["steel"]: (DR.slats(way, 128, (178, 182, 184), seed=2563), False),
                            ajarmap.STORE_STEEL: (DR.slats(way, 128, (132, 138, 148), seed=2564), True)})
    # the wall behind the handle: its shadow, the arm up while the shutter is up (the cause's setting 0), down in the twin (1)
    (_, north), (_, south) = T.STORE_HANDLE
    for name, up in ((n["handle"], True), (n["handle"] + "U", False)):
        out[f"textures/{name}.png"] = gfx_storefit.handle_wall(la(north - south, -north % 64), T.TRIALS_CEIL, up).png()
    DR.thrown(n["handle"])


def make(out):
    out[f"textures/{T.NOW_DOOR}.png"] = boarded_door().png()
    out[f"textures/{T.TEX['rail']}.png"] = rail().png()
    out[f"textures/{T.TEX['post']}.png"] = post().png()
    key = hall_key()
    out["sprites/AJKHA0.png"] = key.png(grab=(14, 20))
    out["graphics/AJKIH.png"] = key.png()
    first = first_key()
    out["sprites/AJKFA0.png"] = first.png(grab=(14, 20))
    out["graphics/AJKIF.png"] = first.png()
    trials(out)
    store(out)
