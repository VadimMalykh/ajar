"""The Trio lab's pictures (tools/map_trio.py, src/zscript/trio.zs): the Trio's three leaves, the rule's lever and sign.

The leaf is drawn as gfx.door draws a colour door (64 by 96, the same frame, panels and knob, the same grab), in
near-black paint (BLACK, colour 18) with a big pale numeral in its upper panel where a colour door has its glyph:
I, II or III.

  sprites/AJ3IA0, AJ3JA0, AJ3KA0   leaves I, II and III, leaning and hung (as AJD<c>A0)
  textures/AJ3LF1, AJ3LF2, AJ3LF3  the same leaf as a texture: its shut face on its frame's line (a leaf whose target
                                   hangs nowhere), and the picture in the hand (as AJDR<c>)
  textures/AJTRLV0, AJTRLV1        the rule's lever on the loft's face (stone, 64 by 128): up (rule A), down (rule B).
                                   Not in ANIMDEFS: trio.zs sets the one that shows the rule (AjarTrioLever)
  textures/AJTRSA, AJTRSB          the rule's sign beside it (512 by 128): both rules written on it, the one that holds
                                   lit and the other dim
"""
import random

from gfx import Img, shade, lever, DIGITS

BLACK = (34, 33, 38)            # near-black paint, a little blue
PALE = (236, 230, 212)          # the numeral
STONE = (148, 146, 140)         # STONE2's grey, near enough, for the lever's and the sign's wall
NUMERALS = ("I", "II", "III")
GLYPHS = dict(DIGITS)           # the 5 by 5 face of gfx.text, and three more
GLYPHS.update({":": ("00000", "00100", "00000", "00100", "00000"), ",": ("00000", "00000", "00000", "00100", "01000"),
               "X": ("10001", "01010", "00100", "01010", "10001")})
RULES = ("RULE A: I ONTO II, II ONTO III, III ONTO I", "RULE B: EACH LEAF ONTO THE NEXT THAT HANGS")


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


def sign(lit):
    """The rule's sign, 512 by 128 (the loft's face is 128 high): a dark plate across it, the two rules, `lit` (0: A,
    1: B) bright and the other dim."""
    im = stone(512, 128, 177)
    im.rect(0, 30, 512, 98, (30, 29, 33))
    im.frame(0, 30, 512, 98, (176, 140, 66), 2)
    for k, text in enumerate(RULES):
        write(im, text, 4, 44 + 30 * k, (250, 240, 200) if k == lit else (92, 88, 84))
    return im


def make(out):
    for n in (1, 2, 3):
        d = leaf(n)
        out[f"textures/AJ3LF{n}.png"] = d.png()
        out[f"sprites/AJ3{'IJK'[n - 1]}A0.png"] = d.png(grab=(32, 96))
    wall = stone(64, 128, 178)
    out["textures/AJTRLV0.png"] = lever(wall, False, 128).png()
    out["textures/AJTRLV1.png"] = lever(wall, True, 128).png()
    out["textures/AJTRSA.png"] = sign(0).png()
    out["textures/AJTRSB.png"] = sign(1).png()
