"""MAP22's hotel THEN: what tells of key 1 in room 106, and the hatch over the lobby's lying frame (PLAN.md, "MAP22: key 1
in room 106, the lobby's frame a secret under a hatch"). gfx_hotel.make calls make() for each hotel look n.

  AJ2Y<n>N          the key rack behind the desk (AJ2Y<n>) with hook 1 empty but for a paper slip, 106, hung on it; the
                    first row's hooks numbered in brass
  AJ2N<n>1 .. <n>6  the hall's room doors (AJ2D<n>) with their numbers 101 to 106 on a white enamel plate
  AJ2G<n>T          the hatch's leaf from above, 64 by 154: the lobby's floor out of step with the floor round it, the
                    fold along its middle, a ring pull let into the half that is lifted (the west one)
  AJ2G<n>B          ... from below, folded double, 32 by 154: boards on two battens
MAP02, MAP10 and MAP30 show none of these.
"""
import math
import random

from gfx import Img, shade, digit, BRASS

# 5 by 7 figures, written with a pen
PEN = {"1": ("00100", "01100", "10100", "00100", "00100", "00100", "01110"),
       "0": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
       "6": ("00110", "01000", "10000", "11110", "10001", "10001", "01110")}
# plate figures, 4 by 7
PLATE = {"0": ("0110", "1001", "1001", "1001", "1001", "1001", "0110"),
         "1": ("0010", "0110", "0010", "0010", "0010", "0010", "0111"),
         "2": ("0110", "1001", "0001", "0010", "0100", "1000", "1111"),
         "3": ("1110", "0001", "0001", "0110", "0001", "0001", "1110"),
         "4": ("1001", "1001", "1001", "1111", "0001", "0001", "0001"),
         "5": ("1111", "1000", "1110", "0001", "0001", "1001", "0110"),
         "6": ("0110", "1000", "1000", "1110", "1001", "1001", "0110")}
LEAF_W, LEAF_L = 64, 154
# the lobby's floor at the hatch's north-west corner (the hole's x 352, y 420 in MAP02, MAP22's hotel moved by (-6400,
# 12288)): its texel there, and how far the leaf's is out of step
CORNER, STEP = (32, 28), (6, 5)


def copy(im):
    c = Img(im.w, im.h)
    c.px = [list(p) for p in im.px]
    return c


def tone(im, x, y, f):
    if 0 <= x < im.w and 0 <= y < im.h:
        im.set(x, y, shade(tuple(im.px[y * im.w + x][:3]), f))


def glyphs(im, font, s, x, y, c, gap=1):
    for ch in s:
        for j, row in enumerate(font[ch]):
            for i, on in enumerate(row):
                if on == "1":
                    im.set(x + i, y + j, c)
        x += len(font[ch][0]) + gap


def rack(kr):
    """The key rack kr (gfx.py keyrack: cells of 14 by 14 from (9, 244), 16 apart, 9 by 3; a cell's hook at (7, 3)) with
    the slip on hook 1."""
    im = copy(kr)
    dark = (40, 28, 18)
    for i in range(9):                                          # the first row's numbers, in the cells' corners
        x = 9 + 16 * i
        digit(im, str(i + 1), x + 1, 245, shade(BRASS, 0.72), 1)
    im.rect(13, 246, 22, 258, dark)                             # hook 1's cell: empty
    im.rect(10, 261, 22, 274, dark)                             # the hook under it: empty (the slip hangs over it)
    im.set(16, 263, BRASS)
    im.rect(15, 245, 18, 246, BRASS)                            # hook 1, bent up at its end
    im.set(15, 246, BRASS)
    im.set(17, 246, shade(BRASS, 0.7))
    im.set(16, 247, shade(BRASS, 0.8))
    # the slip: 21 by 15, hanging by a hole at its top, a little aslant (its right side lower), its foot curling
    paper, x0, y0, w, h = (240, 232, 208), 6, 249, 22, 16
    def drop(i):
        return i // 9                                           # aslant
    for i in range(w):                                          # its shadow on the rack
        for j in range(h):
            tone(im, x0 + i + 2, y0 + j + drop(i) + 2, 0.5)
    for i in range(w):
        for j in range(h):
            f = 1.0 - 0.10 * (i / w) - 0.05 * (j / h)
            if j >= h - 2:
                f *= 0.86 if j == h - 1 else 1.05               # the curl at its foot
            if i == 0 or j == 0:
                f *= 1.05
            if i == w - 1:
                f *= 0.8
            if i + (h - 1 - j) < 4 and i + (h - 1 - j) >= 3:    # a corner turned up: its edge
                f *= 0.7
            if i + (h - 1 - j) < 3:
                continue                                        # ... and the corner gone behind it
            im.set(x0 + i, y0 + j + drop(i), shade(paper, f))
    for i, j in ((9, 1), (10, 1), (9, 2), (10, 2)):             # the hole it hangs by, the hook through it
        im.set(x0 + i, y0 + j + drop(i), (96, 74, 50))
    im.set(16, 248, shade(BRASS, 0.9))
    im.set(16, 249, BRASS)
    im.set(16, 250, shade(BRASS, 1.2))
    ink = (34, 36, 66)
    for n, ch in enumerate("106"):                              # 106, in ink
        gx = x0 + 3 + 6 * n
        for j, row in enumerate(PEN[ch]):
            for i, on in enumerate(row):
                if on == "1":
                    im.set(gx + i, y0 + 5 + j + drop(gx + i - x0), ink)
    return im


def number_plate(door, number):
    """The room door (gfx_hotel's AJ2D<n>: its leaf the lowest 96 rows) with an enamel plate, on the upper panel's top rail."""
    im = copy(door)
    T = im.h - 128
    x0, y0, w, h = 21, T + 60, 22, 13
    im.rect(26, T + 50, 38, T + 58, tuple(im.px[(T + 60) * im.w + 30][:3]))    # (the blank brass plate comes off)
    for y in range(T + 50, T + 58):
        for x in range(26, 38):
            im.px[y * im.w + x] = list(im.px[(y + 10) * im.w + x])
    for y in range(h):
        for x in range(w):
            corner = (x in (0, w - 1)) and (y in (0, h - 1))
            if corner:
                continue
            tone(im, x0 + x + 1, y0 + y + 1, 0.55)
    for y in range(h):
        for x in range(w):
            if (x in (0, w - 1)) and (y in (0, h - 1)):
                continue
            edge = x in (0, w - 1) or y in (0, h - 1)
            im.set(x0 + x, y0 + y, (34, 40, 52) if edge else shade((238, 238, 230), 1.03 - 0.012 * y))
    for x in (2, w - 3):                                        # its two screws
        im.set(x0 + x, y0 + h // 2, BRASS)
    glyphs(im, PLATE, number, x0 + 4, y0 + 3, (24, 28, 44))
    return im


def leaf_top(floor):
    """`floor`: the lobby's flat, 64 square."""
    im = Img(LEAF_W, LEAF_L)
    for j in range(LEAF_L):
        for i in range(LEAF_W):
            im.px[j * LEAF_W + i] = list(floor.px[((j + CORNER[1] + STEP[1]) % 64) * 64 + (i + CORNER[0] + STEP[0]) % 64])
    for j in range(LEAF_L):                                     # the fold
        tone(im, 31, j, 0.5)
        tone(im, 32, j, 1.12)
    for i in range(LEAF_W):                                     # the leaf's own edge against the rim
        tone(im, i, 0, 0.6)
        tone(im, i, LEAF_L - 1, 0.6)
    for j in range(LEAF_L):
        tone(im, 0, j, 0.6)
        tone(im, LEAF_W - 1, j, 0.6)
    cx, cy = 15.5, LEAF_L - 18.5                                # the ring pull in its cup, at the end he comes from
    for j in range(int(cy) - 11, int(cy) + 13):
        for i in range(4, 28):
            d = math.hypot(i - cx, j - cy)
            if d < 10:                                          # the cup: steel, dark, lit on its far side
                s = 0.62 + 0.25 * ((i - cx) + (j - cy)) / 14
                im.set(i, j, shade((86, 90, 98), s))
            elif d < 11:
                im.set(i, j, (60, 62, 68))
            if 5.4 <= d < 8:                                    # the ring, lit from the north-west
                s = 0.78 + 0.42 * ((cx - i) + (cy - j)) / (max(d, 1) * 1.4142)
                im.set(i, j, shade((178, 182, 192), s))
    for j in range(int(cy) - 9, int(cy) - 5):                   # its hinge
        for i in range(13, 19):
            im.set(i, j, (112, 116, 126) if j < int(cy) - 6 else (52, 54, 60))
    return im


def leaf_below():
    im = Img(LEAF_W // 2, LEAF_L, (122, 92, 60))
    rnd = random.Random(2212)
    w = LEAF_W // 2
    for k in range(4):                                          # four boards along it
        f = rnd.choice((0.9, 0.97, 1.04))
        im.rect(8 * k, 0, 8 * k + 8, LEAF_L, shade((122, 92, 60), f))
        im.rect(8 * k, 0, 8 * k + 1, LEAF_L, (62, 44, 28))
        for _ in range(9):                                      # grain
            x, y, n = 8 * k + rnd.randint(2, 7), rnd.randint(0, LEAF_L - 20), rnd.randint(10, 34)
            for j in range(y, min(LEAF_L, y + n)):
                tone(im, x, j, 0.9)
    im.noise(4, 2213)
    for y in (22, 122):                                         # two battens, screwed
        im.rect(2, y, w - 2, y + 10, (104, 76, 48))
        im.rect(2, y, w - 2, y + 1, (150, 116, 76))
        im.rect(2, y + 9, w - 2, y + 10, (60, 42, 26))
        im.rect(2, y + 10, w - 2, y + 12, (74, 54, 36))
        for x in (5, 12, 19, 26):
            im.rect(x, y + 4, x + 2, y + 6, (176, 178, 184))
            im.set(x + 1, y + 5, (80, 82, 88))
    im.frame(0, 0, w, LEAF_L, (58, 60, 66), 1)                  # its steel edge
    return im


def make(out, n, floor, door, kr):
    """The pictures of look n: its floor flat, its room door, its key rack (Imgs)."""
    out[f"textures/AJ2Y{n}N.png"] = rack(kr).png()
    for k in range(1, 7):
        out[f"textures/AJ2N{n}{k}.png"] = number_plate(door, f"10{k}").png()
    out[f"flats/AJ2G{n}T.png"] = leaf_top(floor).png()
    out[f"flats/AJ2G{n}B.png"] = leaf_below().png()
