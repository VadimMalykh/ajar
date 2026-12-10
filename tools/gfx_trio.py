"""The Trio lab's pictures (tools/map_trio.py, src/zscript/trio.zs): the Trio's three leaves and the rule's plate.

The leaf is drawn as gfx.door draws a colour door (64 by 96, the same frame, panels and knob, the same grab), in
near-black paint (BLACK, colour 18) with a big pale numeral in its upper panel where a colour door has its glyph:
I, II or III.

  sprites/AJ3IA0, AJ3JA0, AJ3KA0   leaves I, II and III, leaning and hung (as AJD<c>A0)
  textures/AJ3LF1, AJ3LF2, AJ3LF3  the same leaf as a texture: its shut face on its frame's line (a leaf whose target
                                   hangs nowhere), and the picture in the hand (as AJDR<c>)
  textures/AJTRSB                  the rule's plate on the loft's face (384 by 128): the lab's one rule, B, written on
                                   it; never switched. (Rule A, the ring, is the tests' only, by the cvar
                                   ajar_trio_rule 0: nothing in the level shows or sets it. The lever that flipped the
                                   two, AJTRLV0/1, and rule A's sign AJTRSA went on 2026-12-10, the task trio-b-only.)
  textures/AJ3FT, flats/AJ3FF      a black frame's trim (ajarmap.black_frame, MAP13's ring): the recess's sides and its
                                   head and sill, in the leaves' near-black paint with a pale bead at the mouth
"""
from gfx import Img, shade, DIGITS

BLACK = (34, 33, 38)            # near-black paint, a little blue
PALE = (236, 230, 212)          # the numeral
STONE = (148, 146, 140)         # STONE2's grey, near enough, for the plate's wall
NUMERALS = ("I", "II", "III")
GLYPHS = dict(DIGITS)           # the 5 by 5 face of gfx.text, and three more
GLYPHS.update({":": ("00000", "00100", "00000", "00100", "00000"), ",": ("00000", "00000", "00000", "00100", "01000"),
               "X": ("10001", "01010", "00100", "01010", "10001")})
TITLE = "THE TRIO:"
RULE = ("EACH LEAF OPENS ONTO", "THE NEXT THAT HANGS")     # rule B, as the leaf's own words say it (trio.zs First)


def leaf(n):
    """Leaf n (1, 2, 3) of the Trio."""
    im = Img(64, 96, BLACK)
    im.frame(0, 0, 64, 96, shade(BLACK, 0.45), 3)
    for y1, y2 in ((8, 44), (52, 88)):
        im.rect(9, y1, 55, y2, shade(BLACK, 1.35))
        im.frame(9, y1, 55, y2, shade(BLACK, 0.6), 2)
    im.noise(4, 170 + n)
    im.disc(53, 49, 3, (200, 196, 186))                   # a pale knob
    # the numeral: n strokes 4 wide and 24 high, a bar over and under them, in the upper panel
    xs = {1: [30], 2: [24, 36], 3: [19, 30, 41]}[n]
    for x in xs:
        im.rect(x, 14, x + 4, 38, PALE)
    for y in (12, 37):
        im.rect(xs[0] - 3, y, xs[-1] + 7, y + 3, PALE)
    return im


def stone(w, h, seed):
    im = Img(w, h, STONE)
    im.noise(9, seed)
    for y in range(0, h, 32):                             # courses, as a plain stone wall
        im.rect(0, y, w, y + 1, shade(STONE, 0.82))
    return im


def write(im, s, x, y, c, scale=2):
    for n, ch in enumerate(s):
        for j, row in enumerate(GLYPHS[ch]):
            for i, on in enumerate(row):
                if on == "1":
                    im.rect(x + (n * 6 + i) * scale, y + j * scale, x + (n * 6 + i) * scale + scale, y + j * scale + scale, c)


def sign():
    """The rule's plate, 384 by 128 (the loft's face is 128 high): a dark plate in a brass rim, sized to its words, on
    stone; "THE TRIO:" in brass over the rule in pale capitals, each line centred, 3 to a glyph's dot."""
    w, scale = 384, 3
    im = stone(w, 128, 177)
    span = lambda s: len(s) * 6 * scale - scale                     # a line's width: 6 dots to a letter, less the last gap
    pw = max(span(s) for s in RULE) + 20
    x0 = (w - pw) // 2
    im.rect(x0, 16, x0 + pw, 104, (30, 29, 33))
    im.frame(x0, 16, x0 + pw, 104, (176, 140, 66), 2)
    for text, y, c in ((TITLE, 26, (210, 170, 84)), (RULE[0], 54, (250, 240, 200)), (RULE[1], 78, (250, 240, 200))):
        write(im, text, (w - span(text)) // 2, y, c, scale)
    return im


def trim():
    """A black frame's sides (64 by 96): the leaves' paint on steel, a pale bead down its edge, rubbed in places."""
    im = Img(64, 96, shade(BLACK, 1.15))
    im.noise(5, 178)
    for x in (0, 31, 32, 63):                             # the beads: a pale line at the mouth whichever way it is laid
        im.rect(x, 0, x + 1, 96, shade(PALE, 0.72))
    for y in range(0, 96, 24):                            # the seams of the steel
        im.rect(0, y, 64, y + 1, shade(BLACK, 0.7))
    return im


def trim_flat():
    im = Img(64, 64, shade(BLACK, 1.1))
    im.noise(5, 179)
    for k in (0, 63):
        im.rect(0, k, 64, k + 1, shade(PALE, 0.6))
        im.rect(k, 0, k + 1, 64, shade(PALE, 0.6))
    return im


def make(out):
    for n in (1, 2, 3):
        d = leaf(n)
        out[f"textures/AJ3LF{n}.png"] = d.png()
        out[f"sprites/AJ3{'IJK'[n - 1]}A0.png"] = d.png(grab=(32, 96))
    out["textures/AJTRSB.png"] = sign().png()
    out["textures/AJ3FT.png"] = trim().png()
    out["flats/AJ3FF.png"] = trim_flat().png()
