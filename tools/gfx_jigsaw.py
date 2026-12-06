"""The jigsaw wall lab's pictures (tools/map_jigsaw.py, map JIGSAW): what the yard shows through the six openings,
made so that order is plain at a glance.

AJJIGW  the yard's far wall: one picture 1536 wide and 256 high. Six big figures 1 to 6, each in the colour of the
        door whose far side is at that place in the row (RED, BLUE, GREEN, YELLOW, VIOLET, PINK), on a pale ground;
        a thick black stripe from the bottom left corner to the top right one across all six; a grey band across
        at the figures' foot. Whole, the stripe is one straight line and the figures read 1 2 3 4 5 6.
AJJIGF  the yard's floor: pale, with a fine grid every 16 (so that a seam that doubles or drops a strip shows).
AJJIGB  the stripe painted across the yard's floor: black and yellow, the yellow as wide as the black.
"""
from gfx import Img, DIGITS

W, H = 1536, 256
COLOURS = [(220, 50, 40), (50, 90, 230), (40, 170, 70), (235, 190, 30), (150, 70, 220), (240, 100, 170)]


def far_wall():
    im = Img(W, H, (226, 222, 210))
    for x in range(0, W, 64):                                # a faint upright every 64: the picture's own ruler
        im.rect(x, 0, x + 1, H, (200, 196, 186))
    im.rect(0, 212, W, 228, (120, 120, 126))                 # the band at the figures' foot
    for k in range(6):
        glyph, c = DIGITS[str(k + 1)], COLOURS[k]
        s = 32                                               # a 3 x 5 figure at 32: 96 wide, 160 high
        x0, y0 = 256 * k + 80, 40
        for j, row in enumerate(glyph):
            for i, on in enumerate(row):
                if on == "1":
                    im.rect(x0 + i * s, y0 + j * s, x0 + (i + 1) * s, y0 + (j + 1) * s, c)
    for x in range(W):                                       # the stripe, bottom left to top right, 20 thick
        yc = (H - 1) - x * (H - 1) / (W - 1)
        for y in range(int(yc - 10), int(yc + 10)):
            im.set(x, y, (16, 16, 20))
    return im


def floor():
    im = Img(64, 64, (196, 196, 188))
    im.noise(4, 71)
    for i in range(0, 64, 16):
        im.rect(i, 0, i + 1, 64, (150, 150, 144))
        im.rect(0, i, 64, i + 1, (150, 150, 144))
    return im


def band():
    im = Img(64, 64, (24, 24, 28))
    for y in range(64):                                      # yellow and black chevrons at 45 degrees, 16 each
        for x in range(64):
            if ((x + y) // 16) % 2:
                im.set(x, y, (240, 200, 30))
    return im


def make(out):
    out["textures/AJJIGW.png"] = far_wall().png()
    for name, im in (("AJJIGF", floor()), ("AJJIGB", band())):
        out[f"textures/{name}.png"] = out[f"flats/{name}.png"] = im.png()
