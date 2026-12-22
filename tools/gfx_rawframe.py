"""BEFORE's frames: the builders' doorway (PLAN.md, "BEFORE's frames are builders' doorways, the pattern plate, the
maker's plate", 2026-12-20). Ten years before THEN the Institute had not yet studied doors: the frame the first door
was found hanging in was an ordinary doorway of new timber in a pier of the wing's building site, and every frame of
the Institute was later cut to it. So a frame that stands BEFORE (MAP24's piers, MAP30's town; ajarmap.RAW_FRAME) is
the Institute's frame in raw wood: the same shape, size and places (the recess 16 deep, the mouth 64 by 96, the two
hinge places on the left), so that it is known at once for a frame a door can be hung in.

  AJRAWTR   the recess's walls (the jambs' linings, the stub), 64 by 128: planed deal, the grain running up, a board's
            joint at column 32, a knot; on the jamb's face (columns 0..16, what a 16 deep recess shows) two pairs of
            nail heads at rows 36 and 88, a carpenter's pencil line squared across it with its cross at row 58 (all
            inside rows 32..95, which a 96 high recess shows pegged from its top or from its foot)
  AJRAWTF   the head's soffit and the threshold (a flat, by the world's grid): four boards 16 wide along x, each with a
            butt joint where the sawn end grain shows (rings), two nail heads by it
  AJRAWFR   the empty face, 64 by 96 (AJFRAME's place): the dark of the recess behind a planed stop 2 wide, and on
            its left the two hinge places AJFRAME has its brass plates in (rows 14..26 and 70..82) cut into the stop
            as fresh housings, pencilled round, a screw's pilot hole top and bottom of each: a frame, no hinge yet
  AJRAWBD   the same doorway boarded up, 64 by 96 (the shut face of MAP24's far side 242, in the trial pit;
            ajarmap.RAW_FAR, 2026-12-22): the planed stop, and across it seven rough boards nailed at both ends, the
            dark behind them in the gaps
"""
import math
import random

from gfx import Img, shade

DEAL = (198, 164, 114)          # planed deal, new
LATE = (160, 120, 74)           # its latewood lines
PENCIL = (78, 76, 86)           # graphite
NAIL = (70, 68, 66)


def blend(im, x, y, c, a):
    if 0 <= x < im.w and 0 <= y < im.h:
        p = im.px[y * im.w + x]
        im.px[y * im.w + x] = [int(p[i] * (1 - a) + c[i] * a) for i in range(3)] + [255]


def grain_up(im, x1, x2, y1, y2, seed):
    """Deal with its grain running up (the columns x1..x2): latewood lines that wander a little, a soft sheen."""
    r = random.Random(seed)
    w = x2 - x1
    lines = []
    x = x1 + r.uniform(0.5, 2.5)
    while x < x2:
        lines.append((x, r.uniform(0.3, 1.1), r.uniform(0, 6.28), r.uniform(18, 46)))
        x += r.uniform(2.6, 5.4)
    for y in range(y1, y2):
        for xx in range(x1, x2):
            f = 1 + 0.04 * math.sin((xx - x1) / max(w, 1) * 3.1) + r.uniform(-0.025, 0.025)
            c = shade(DEAL, f)
            for lx, amp, ph, per in lines:
                d = abs(xx - (lx + amp * math.sin(y / per * 6.28 + ph)))
                if d < 0.7:
                    c = tuple(int(c[i] * 0.45 + LATE[i] * 0.55) for i in range(3))
                elif d < 1.4:
                    c = tuple(int(c[i] * 0.8 + LATE[i] * 0.2) for i in range(3))
            im.set(xx, y, c)


def grain_along(im, x1, x2, y1, y2, seed):
    """Deal with its grain running along x (a board of the flat)."""
    r = random.Random(seed)
    lines = []
    y = y1 + r.uniform(0.5, 2.0)
    while y < y2:
        lines.append((y, r.uniform(0.2, 0.8), r.uniform(0, 6.28), r.uniform(20, 50)))
        y += r.uniform(2.4, 4.8)
    for yy in range(y1, y2):
        for x in range(x1, x2):
            c = shade(DEAL, 0.96 + 0.06 * math.sin((yy - y1) / (y2 - y1) * 3.1) + r.uniform(-0.025, 0.025))
            for ly, amp, ph, per in lines:
                d = abs(yy - (ly + amp * math.sin(x / per * 6.28 + ph)))
                if d < 0.7:
                    c = tuple(int(c[i] * 0.5 + LATE[i] * 0.5) for i in range(3))
            im.set(x, yy, c)


def nail(im, x, y):
    """A wire nail's head, driven flush: 2 by 2, dark, a glint top left."""
    im.rect(x, y, x + 2, y + 2, NAIL)
    im.set(x, y, (150, 146, 140))
    blend(im, x + 2, y + 2, (90, 70, 50), 0.4)            # its dent's shadow
    blend(im, x - 1, y - 1, (120, 96, 66), 0.25)


def knot(im, cx, cy, rx, ry):
    for y in range(int(cy - ry - 3), int(cy + ry + 4)):
        for x in range(int(cx - rx - 3), int(cx + rx + 4)):
            d = math.hypot((x - cx) / rx, (y - cy) / ry)
            if d <= 1:
                im.set(x, y, shade((120, 80, 44), 0.8 + 0.3 * d))
            elif d <= 1.9:
                blend(im, x, y, LATE, 0.45 * (1.9 - d))
    im.set(int(cx), int(cy), (84, 54, 30))


def trim_wall():
    im = Img(64, 128)
    grain_up(im, 0, 32, 0, 128, 5101)
    grain_up(im, 32, 64, 0, 128, 5102)
    for y in range(128):                                    # the boards' joint
        im.set(32, y, shade(DEAL, 0.52))
        blend(im, 33, y, (255, 240, 210), 0.25)
        blend(im, 31, y, (90, 66, 40), 0.25)
    knot(im, 46, 108, 2.2, 3.4)
    for y in (36, 88):                                      # the lining's nails, a pair across the jamb's face
        nail(im, 3, y)
        nail(im, 11, y + 1)
    for x in (37, 58):                                      # and the other board's (the stub's walls)
        nail(im, x, 40 if x == 37 else 92)
    for x in range(1, 15):                                  # the pencil line squared across the jamb, row 58
        blend(im, x, 58, PENCIL, 0.75 if 2 <= x <= 13 else 0.4)
    for k in range(5):                                      # its cross on the waste side, under the line
        blend(im, 6 + k, 60 + k, PENCIL, 0.7)
        blend(im, 10 - k, 60 + k, PENCIL, 0.7)
    for k in range(3):                                      # a carpenter's tick by it
        blend(im, 3 + k, 53 - k, PENCIL, 0.55)
    blend(im, 2, 52, PENCIL, 0.5)
    return im


def trim_flat():
    im = Img(64, 64)
    joints = (40, 12, 52, 26)                               # the butt joint of each board, staggered
    for b in range(4):
        y1, y2 = 16 * b, 16 * b + 16
        j = joints[b]
        grain_along(im, 0, j, y1, y2, 5200 + b)
        grain_along(im, j, 64, y1, y2, 5210 + b)
        for x in range(64):                                 # the boards' edges
            im.set(x, y1, shade(DEAL, 0.55))
            blend(im, x, y1 + 1, (255, 240, 210), 0.2)
        # the butt joint: the left board's sawn end, its end grain (rings) in a band 3 wide
        for y in range(y1 + 1, y2):
            im.set(j, y, shade(DEAL, 0.45))
            for dx in (1, 2, 3):
                ring = math.sin(math.hypot(dx + 6, y - (y1 + 8 + b % 2 * 3)) * 2.2)
                im.set(j - dx, y, shade((182, 140, 92), 0.86 + 0.12 * ring))
        nail(im, j + 4, y1 + 4)
        nail(im, j + 4, y2 - 5)
    return im


def empty_face():
    fr = Img(64, 96, (40, 36, 33))
    fr.noise(5, 5301)
    stop = Img(64, 96)                                      # the planed stop round the face, 2 wide (as AJFRAME's edge)
    grain_up(stop, 0, 64, 0, 96, 5302)
    for y in range(96):
        for x in range(64):
            if x < 2 or x >= 62 or y < 2:
                fr.set(x, y, stop.px[y * 64 + x][:3])
    for y in range(96):                                     # its inner edge in shadow
        blend(fr, 2, y, (12, 10, 8), 0.6)
        blend(fr, 61, y, (12, 10, 8), 0.5)
    for x in range(2, 62):
        blend(fr, x, 2, (12, 10, 8), 0.6)
    for y0 in (14, 70):                                     # the hinge places, where AJFRAME has its brass plates
        fr.rect(2, y0, 8, y0 + 12, (222, 192, 142))         # the housing, fresh cut, pared
        for y in range(y0, y0 + 12):
            blend(fr, 7, y, (150, 112, 70), 0.6)            # its back shoulder
        for x in range(2, 8):
            blend(fr, x, y0 + 11, (120, 88, 54), 0.5)
        for x in range(1, 9):                               # pencilled round
            blend(fr, x, y0 - 1, PENCIL, 0.8)
            blend(fr, x, y0 + 12, PENCIL, 0.8)
        for y in range(y0 - 1, y0 + 13):
            blend(fr, 8, y, PENCIL, 0.8)
        for yy in (y0 + 2, y0 + 9):                         # the screws' pilot holes
            fr.set(4, yy, (70, 50, 30))
            blend(fr, 5, yy, (70, 50, 30), 0.5)
    return fr


def boards_face():
    """The doorway boarded up: rough boards laid across between the stops, each its own tone and length,
    a dark gap under each, two nails at each end."""
    im = Img(64, 96, (26, 22, 18))
    stop = Img(64, 96)
    grain_up(stop, 0, 64, 0, 96, 5302)
    for y in range(96):
        for x in range(64):
            if x < 2 or x >= 62 or y < 2:
                im.set(x, y, stop.px[y * 64 + x][:3])
    r = random.Random(5401)
    #        top, height, tone, left end, right end
    rows = ((3, 12, 0.86, 3, 61), (17, 13, 0.78, 2, 61), (32, 10, 0.90, 3, 62), (44, 12, 0.80, 3, 60),
            (57, 13, 0.87, 2, 61), (72, 10, 0.76, 4, 62), (84, 12, 0.84, 3, 61))
    for k, (top, high, tone, xa, xb) in enumerate(rows):
        b = Img(64, high)
        grain_along(b, 0, 64, 0, high, 5410 + k)
        for x in range(xa, xb):
            for y in range(high):
                c = shade(b.px[y * 64 + x][:3], tone * (1.12 if y == 0 else 0.72 if y == high - 1 else 1.0)
                          * (0.8 if x in (xa, xb - 1) else 1.0))
                im.set(x, top + y, c)
            for d, a in ((0, 0.75), (1, 0.4)):                  # its shadow in the gap
                blend(im, x, top + high + d, (8, 6, 5), a)
        for x in (xa + 3, xb - 5):
            nail(im, x + r.randint(-1, 1), top + 2)
            nail(im, x + r.randint(-1, 1), top + high - 4)
        if k in (1, 4):
            knot(im, 24 if k == 1 else 41, top + 6, 3.2, 1.9)
    return im


def make(out):
    out["textures/AJRAWBD.png"] = boards_face().png()
    out["textures/AJRAWTR.png"] = trim_wall().png()
    out["flats/AJRAWTF.png"] = trim_flat().png()
    out["textures/AJRAWFR.png"] = empty_face().png()
