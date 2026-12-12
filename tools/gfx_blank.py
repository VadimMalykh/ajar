"""The blank door lab's pictures (tools/map_blank.py, src/zscript/blank.zs): the blank door, unpainted.

The leaf is drawn as gfx.door draws a colour door (64 by 96, the same frame, panels and knob, the same grab), but in
bare pale planed wood with streaks of grey primer and no colour, and with its numeral chalked where a colour door has
its glyph: I for BLANK I, II for BLANK II, III for BLANK III (the fitter's lab, MAP29), IV for BLANK IV (the fitter's
lab's building site, src/zscript/site.zs), V for BLANK V (MAP29's second blank at the site).

  sprites/AJBIA0, AJBJA0, AJBQA0, AJBVA0, AJBSA0   BLANK I, II, III, IV and V: the leaf, leaning and hung (as AJD<c>A0)
  sprites/AJBLA0, AJBMA0, AJBZA0, AJBXA0, AJBTA0   the same nailed to its frame: two planks across it (as AJN<c>A0)
  textures/AJBLK1..5       the same leaf as a texture: the shut back on its far side's line, and the picture in the hand
                           (as AJDR<c>)
  textures/AJBLKP<c>       the paint plate beside a frame that paints (AjarBlankPaint): a small plate painted in that
                           colour, with a brush, on a strip of the plain wall 32 wide and 160 high (the gallery's height),
                           laid from the floor (the map's line is lower-unpegged). c is 1..6.
"""
import random

from gfx import Img, shade, DOOR_COLOURS

WOOD = (214, 198, 166)          # planed pine, pale
PRIMER = (196, 198, 196)        # streaks of grey primer
CHALK = (246, 246, 238)
STONE = (148, 146, 140)         # STONE2's grey, near enough, for the plate's wall


def leaf(n):
    """BLANK n's leaf (n 1 to 5)."""
    rnd = random.Random(140 + n)
    im = Img(64, 96, WOOD)
    for x in range(64):                                   # grain: long faint lines, a little wavy
        if rnd.random() < 0.22:
            c = shade(WOOD, 0.9 + rnd.random() * 0.05)
            for y in range(96):
                xx = x + (1 if (y // (9 + x % 5)) % 2 else 0)
                im.set(xx, y, c)
    im.frame(0, 0, 64, 96, shade(WOOD, 0.62), 3)
    for y1, y2 in ((8, 44), (52, 88)):
        im.rect(9, y1, 55, y2, shade(WOOD, 0.93))
        im.frame(9, y1, 55, y2, shade(WOOD, 0.74), 2)
    for _ in range(7):                                    # primer: a few long diagonal brush streaks, thin and broken
        x0, y0 = rnd.randint(-20, 50), rnd.randint(0, 90)
        length, width = rnd.randint(18, 40), rnd.randint(2, 4)
        for i in range(length):
            if rnd.random() < 0.15:
                continue
            for w in range(width):
                x, y = x0 + i, y0 - i // 2 + w
                if 0 <= x < 64 and 0 <= y < 96:
                    p = im.px[y * 64 + x]
                    im.set(x, y, tuple((p[k] + PRIMER[k] * 2) // 3 for k in range(3)))
    im.noise(5, 150 + n)
    im.disc(53, 49, 3, (150, 140, 120))                   # a bare knob: no brass yet
    # the numeral, chalked: n strokes 3 wide, 20 high, with a bar over and under (I, II), a little broken; IV: one
    # stroke with its bars and a V beside it, two strokes from its top corners to a point at the foot; V: the V alone, in the
    # middle, with no bars
    xs = {1: [31], 2: [26, 35], 3: [22, 31, 40], 4: [20], 5: []}[n]
    if n in (4, 5):
        v = 28 if n == 4 else 23
        for y in range(17, 37):
            k = (y - 17) * 7 // 19
            for x in (v + k, v + 17 - k):
                for w in range(3):
                    if rnd.random() < 0.82:
                        im.set(x + w - 1, y, CHALK)
    for x in xs:
        for y in range(17, 37):
            for w in range(3):
                if rnd.random() < 0.82:
                    im.set(x + w, y, CHALK)
    for y in (15, 36) if xs else ():
        for x in range(xs[0] - 3, xs[-1] + 6):
            for w in range(2):
                if rnd.random() < 0.8:
                    im.set(x, y + w, CHALK)
    return im


def nailed(im):
    """Two planks across a leaf, as gfx.py nails a colour door (AJN<c>)."""
    for y0 in (22, 62):
        for i in range(64):
            y = y0 + i // 6
            im.rect(i, y, i + 1, y + 7, (150, 110, 70))
            im.set(i, y, (90, 64, 40))
            im.set(i, y + 6, (90, 64, 40))
        for x in (5, 58):
            im.disc(x, y0 + x // 6 + 3, 1, (220, 220, 225))
    return im


def plate(c):
    """The paint plate for colour c: a strip of wall 32 by 160, laid from the floor, a plate on it at 48 to 88 up."""
    rnd = random.Random(170 + c)
    im = Img(32, 160, STONE)
    im.noise(9, 160 + c)
    top, bot = 160 - 92, 160 - 44                         # 44 to 92 over the floor
    im.rect(2, top, 30, bot, (70, 66, 60))                # the plate's dark rim
    im.rect(4, top + 2, 28, bot - 2, shade(DOOR_COLOURS[c], 0.9))
    for _ in range(6):                                    # brush marks in the paint
        x = rnd.randint(5, 25)
        for y in range(top + 3, bot - 3):
            if rnd.random() < 0.7:
                im.set(x, y, shade(DOOR_COLOURS[c], 1.08))
    for y in range(top + 8, top + 30):                    # a brush laid across it, handle down to the right
        im.rect(8 + (y - top - 8) // 2, y, 11 + (y - top - 8) // 2, y + 1, (120, 84, 50))
    im.rect(6, top + 4, 13, top + 10, (60, 50, 40))       # its bristles
    im.rect(7, top + 5, 12, top + 9, shade(DOOR_COLOURS[c], 0.8))
    return im


def make(out):
    for n, sp, nl in ((1, "AJBI", "AJBL"), (2, "AJBJ", "AJBM"), (3, "AJBQ", "AJBZ"), (4, "AJBV", "AJBX"), (5, "AJBS", "AJBT")):
        d = leaf(n)
        out[f"textures/AJBLK{n}.png"] = d.png()
        out[f"sprites/{sp}A0.png"] = d.png(grab=(32, 96))
        out[f"sprites/{nl}A0.png"] = nailed(d).png(grab=(32, 96))
    for c in DOOR_COLOURS:
        out[f"textures/AJBLKP{c}.png"] = plate(c).png()
