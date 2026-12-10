"""The fitter's lab's pictures (tools/map_fitter.py, src/zscript/fitter.zs; MAP29): the pattern, the plates, the booth.

  textures/AJPN<c>     a fitter's pattern (ajarmap.pattern), 64 by 96 on its line: a slate board with a door's outline
                       chalked on it full size (dashed, its panels, the knob, the hinges ticked, a measure over it),
                       in white chalk for a pattern of no colour (c 0), in the colour's own chalk for c 1..6. Cut, the
                       line shows the blank's back instead (as every far side).
  textures/AJPNE, flats/AJPNE   the slate of its shallow recess (walls, floor and lintel's underside).
  textures/AJPNP<c>    the pattern's plate: a strip of plain wall (STONE2's grey) 32 wide and 160 high, laid from the
                       floor, with a paper tag pinned at 44 to 92 up: a dab of the colour painted on it (c 1..6), or a
                       chip of bare pale wood (c 0: the blank stays plain).
  textures/AJBAY<c>    a bay's plate (ajarmap.bay): the same strip with a brass plate, four screws, and a small door
                       enamelled on it in the colour (c 1..6), or a bare pale wooden door with a chalked blank (c 0:
                       fitted for a plain door). Brass and a door on it: a frame's plate, not a pattern's tag.
  textures/AJBNCH      the booth's sign over its opening, 192 by 32: CLOCK, cream on dark green (the bench, where
                       MAP29's player waits for the morning; in the lab the switch of the vault's steel door).
  textures/AJSITEP     the site frame's plate (ajarmap.site, the building site; src/zscript/site.zs): a strip of plain
                       wall 64 wide and 160 high, laid from the floor, a small brass plate screwed to it at 64 to 100 up,
                       ROOM 14 / NOT BUILT engraved on it (MAP29's frame with no room behind it).
"""
import random

from gfx import Img, shade, DIGITS, DOOR_COLOURS

SLATE = (58, 64, 68)
CHALK = (232, 232, 222)
STONE = (148, 146, 140)          # STONE2's grey, near enough (as gfx_blank's plate)
WOOD = (214, 198, 166)           # the blank's planed pine (gfx_blank)
BRASS = (196, 160, 82)
PAPER = (236, 228, 204)


def slate(w, h, seed):
    im = Img(w, h, SLATE)
    im.noise(6, seed)
    return im


def chalk_line(im, x1, y1, x2, y2, c, rnd, dash=0, width=2):
    """A chalk stroke from (x1, y1) to (x2, y2), a little broken; `dash` > 0: dashes that long, as long gaps."""
    n = max(abs(x2 - x1), abs(y2 - y1))
    for i in range(n + 1):
        if dash and (i // dash) % 2:
            continue
        x = x1 + (x2 - x1) * i // max(n, 1)
        y = y1 + (y2 - y1) * i // max(n, 1)
        for w in range(width):
            if rnd.random() < 0.8:
                im.set(x + (w if y1 == y2 else 0) * 0 + (w if x1 == x2 else 0), y + (w if y1 == y2 else 0), c)


def pattern(c):
    """The pattern's board: a door's outline in chalk, white or in colour c."""
    rnd = random.Random(300 + c)
    im = slate(64, 96, 310 + c)
    ink = CHALK if not c else shade(DOOR_COLOURS[c], 1.25)
    faint = tuple((a * 2 + b) // 3 for a, b in zip(SLATE, ink))
    x1, x2, top = 6, 57, 12                                         # the leaf: 52 wide, from 12 down to the floor
    chalk_line(im, x1, top, x2, top, ink, rnd, dash=5)
    chalk_line(im, x1, top, x1, 95, ink, rnd, dash=5)
    chalk_line(im, x2, top, x2, 95, ink, rnd, dash=5)
    for y1, y2 in ((20, 50), (58, 88)):                             # the panels, faint
        chalk_line(im, 13, y1, 50, y1, faint, rnd, width=1)
        chalk_line(im, 13, y2, 50, y2, faint, rnd, width=1)
        chalk_line(im, 13, y1, 13, y2, faint, rnd, width=1)
        chalk_line(im, 50, y1, 50, y2, faint, rnd, width=1)
    for a in range(0, 360, 30):                                     # the knob: a small ring
        import math
        im.set(int(48 + 3 * math.cos(math.radians(a))), int(54 + 3 * math.sin(math.radians(a))), ink)
    for y in (22, 80):                                              # the hinges, ticked
        chalk_line(im, 3, y, 9, y, ink, rnd)
        chalk_line(im, 3, y + 4, 9, y + 4, ink, rnd)
    chalk_line(im, 6, 5, 57, 5, faint, rnd, width=1)                # the measure over it, arrow to arrow
    for x, d in ((6, 1), (57, -1)):
        for k in range(1, 4):
            im.set(x + d * k, 5 - k, faint)
            im.set(x + d * k, 5 + k, faint)
    return im


def plate_strip(seed):
    im = Img(32, 160, STONE)
    im.noise(9, seed)
    return im


def tag(c):
    """The pattern's plate: a paper tag pinned to the wall, the colour daubed on it, or a chip of bare wood."""
    return tag_on(plate_strip(340 + c), c, 160 - 92, 160 - 44)    # 44 to 92 over the floor


def tag_on(im, c, top, bot):
    """The tag drawn on `im` (a strip 32 wide: the lab's stone, or a level's own wall) between rows top and bot."""
    rnd = random.Random(330 + c)
    im.rect(5, top + 4, 27, bot, shade(PAPER, 0.75))                # its shadow
    im.rect(4, top + 2, 26, bot - 2, PAPER)
    im.rect(4, top + 2, 26, top + 4, shade(PAPER, 0.85))
    im.disc(15, top + 6, 2, (160, 40, 40))                          # the pin
    sw = DOOR_COLOURS[c] if c else WOOD
    for y in range(top + 14, bot - 8):                              # the dab: ragged edges
        l, r = 7 + rnd.randint(0, 2), 23 - rnd.randint(0, 2)
        im.rect(l, y, r, y + 1, shade(sw, 0.92 + rnd.random() * 0.12))
    if not c:                                                       # bare wood: its grain
        for y in range(top + 16, bot - 8, 4):
            im.rect(8, y, 22, y + 1, shade(WOOD, 0.85))
    for x in range(7, 24, 3):                                       # a pencilled line under it
        im.set(x, bot - 5, (90, 90, 96))
    return im


def bay_plate(c):
    """A bay's plate: brass, screwed to the wall, a little door on it in the colour (or bare wood)."""
    return bay_on(plate_strip(350 + c), c, 160 - 100, 160 - 44)    # 44 to 100 over the floor


def bay_on(im, c, top, bot):
    """The bay's plate drawn on `im` (a strip 32 wide) between rows top and bot (56 apart: its little door's size)."""
    im.rect(3, top + 1, 30, bot + 1, shade(BRASS, 0.5))
    im.rect(2, top, 29, bot, BRASS)
    im.frame(2, top, 29, bot, shade(BRASS, 0.72), 2)
    for x, y in ((5, top + 3), (25, top + 3), (5, bot - 4), (25, bot - 4)):
        im.disc(x, y, 1, shade(BRASS, 0.55))
    leaf = DOOR_COLOURS[c] if c else WOOD
    im.rect(9, top + 9, 22, bot - 8, shade(leaf, 0.7))              # the little door: its frame, its leaf
    im.rect(10, top + 10, 21, bot - 9, leaf)
    im.rect(11, top + 13, 20, top + 26, shade(leaf, 0.9))
    im.rect(11, top + 30, 20, bot - 12, shade(leaf, 0.9))
    im.disc(18, top + 29, 1, shade(BRASS, 1.1))
    if not c:                                                       # a blank's: no paint, a chalked stroke
        im.rect(15, top + 15, 16, top + 24, (246, 246, 238))
    return im


def sign():
    im = Img(192, 32, (38, 70, 52))
    im.noise(4, 361)
    im.frame(0, 0, 192, 32, (24, 44, 32), 2)
    im.frame(3, 3, 189, 29, (196, 176, 120), 1)
    glyphs = dict(DIGITS, K=("101", "110", "100", "110", "101"))       # (gfx.DIGITS has no K)
    for n, ch in enumerate("CLOCK"):
        for j, row in enumerate(glyphs[ch]):
            for i, on in enumerate(row):
                if on == "1":
                    im.rect(56 + n * 18 + i * 3, 9 + j * 3, 59 + n * 18 + i * 3, 12 + j * 3, (232, 222, 190))
    return im


def site_plate():
    """ROOM 14 / NOT BUILT: a brass plate on a strip of the lab's stone, 64 by 160, the plate 64 to 100 over the floor."""
    from gfx import text
    im = Img(64, 160, STONE)
    im.noise(9, 371)
    top, bot = 160 - 100, 160 - 64
    im.rect(4, top + 1, 62, bot + 1, shade(BRASS, 0.45))            # its shadow on the wall
    im.rect(3, top, 61, bot, BRASS)
    im.frame(3, top, 61, bot, shade(BRASS, 0.72), 1)
    im.rect(4, top + 1, 60, top + 2, shade(BRASS, 1.12))             # the light along its top edge
    for x, y in ((6, top + 3), (57, top + 3), (6, bot - 4), (57, bot - 4)):
        im.disc(x, y, 1, shade(BRASS, 0.55))
    ink = shade(BRASS, 0.32)                                        # engraved, filled dark
    text(im, "ROOM 14", 11, top + 7, ink, 1)
    text(im, "NOT BUILT", 5, top + 21, ink, 1)
    return im


def make(out):
    for c in range(7):
        out[f"textures/AJPN{c}.png"] = pattern(c).png()
        out[f"textures/AJPNP{c}.png"] = tag(c).png()
        out[f"textures/AJBAY{c}.png"] = bay_plate(c).png()
    edge = slate(64, 64, 320)
    out["textures/AJPNE.png"] = out["flats/AJPNE.png"] = edge.png()
    out["textures/AJBNCH.png"] = sign().png()
    out["textures/AJSITEP.png"] = site_plate().png()
