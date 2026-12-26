"""Seen early, explained later: what the frames of maps 1 to 10 carry, and what hangs by each trial site's first frame
(PLAN.md, "The Institute's plate on the frames and the sites' emblems", 2026-12-26). The town was the Institute's field
trial; the player learns it in MAP25 and after.

  AJTRPH    the steel over a frame's mouth, 64 by 448 laid from the mouth's head up (ajarmap.recess(plate=True)):
            AJTRIM, and screwed to it over the middle of the mouth, its middle HEAD_MID over the mouth, the Institute's
            property plate: brass, 14 by 11, two screws, the Institute's mark cut into it (mark(): a door ajar in a
            ring, the stamp of MAP29's works order, gfx_secondfix.works_order). As high as the highest of them (416),
            so that it never begins again with a second plate; put together in textures.txt from two patches of 64 by
            64 at four times the size: AJTRP4 the steel alone, AJTRPHH its lowest 64 with the plate.
  AJTRPL    a frame's right jamb, 16 by 96, with the same plate, its middle 48 over the floor: for a frame with the
            room's own wall over it (recess(plate="jamb")). Four times the size (patch AJTRPLH).
  AJ1CRD    the cell's north wall right of its frame, 96 by 128 (map_hinges1.cell): AJBRICK, and pinned up in it, its
            middle 48 over the floor, the pencil card MAP25's trials room has over the cell's test doorway
            (gfx_theatre25.plate), forty years older. Drawn at four times the size (patch AJ1CRDH).
"""
import math
import random

from gfx import Img, cell_brick, shade, trim_img

BRASS = (160, 128, 70)
CUT = (52, 38, 20)              # the bottom of the engraving: dirt and shellac


def enlarged(src, k, w, h, x0=0, y0=0):
    """w by h (in src's pixels) of src, tiled, from (x0, y0), k times the size, blended as the renderer blends src
    itself (nearest would show src's pixels as blocks beside a wall that has src at its own size)."""
    im = Img(w * k, h * k)
    for y in range(h * k):
        v = y0 + (y + 0.5) / k - 0.5
        j = math.floor(v)
        fv = v - j
        for x in range(w * k):
            u = x0 + (x + 0.5) / k - 0.5
            i = math.floor(u)
            fu = u - i
            c = [0.0] * 3
            for jj, a in ((j, 1 - fv), (j + 1, fv)):
                for ii, b in ((i, 1 - fu), (i + 1, fu)):
                    p = src.px[(jj % src.h) * src.w + ii % src.w]
                    for n in range(3):
                        c[n] += p[n] * a * b
            im.px[y * im.w + x] = [round(v_) for v_ in c] + [255]
    return im


def mix(im, x, y, c, a):
    if a > 0 and 0 <= x < im.w and 0 <= y < im.h:
        p = im.px[y * im.w + x]
        im.px[y * im.w + x] = [max(0, min(255, round(p[i] * (1 - a) + c[i] * a))) for i in range(3)] + [255]


def mark(x, y, r):
    """How deep the Institute's mark is cut at (x, y), from its middle, its ring's outer radius r: 0 not at all, 1 a
    full cut. The mark is the stamp's of MAP29's works order (gfx_secondfix.works_order: a ring, in it a door's frame,
    and its leaf hinged on the left and swung out of it); without the stamp's lettering and the thin ring inside that,
    the door as large as they leave, and the leaf, a single line in the stamp, cut as a leaf seen aslant, its knob
    left standing."""
    if r * 0.87 <= math.hypot(x, y) <= r:
        return 1
    k = r / 14 * 1.55                                    # the stamp's ring is 14 in radius; its door 6 by 10
    u, v = x / k, y / k
    if -3 <= u <= 0.9:                                   # the leaf: its hinge the frame's left jamb, swung to the eye
        f = (u + 3) / 3.9
        lo, hi = -5 + 0.7 * f, 5 + 1.5 * f
        if lo <= v <= hi:
            if math.hypot(u - 0.15, v - 0.9) < 0.5:
                return 0
            return 1
        if lo - 0.5 <= v <= hi + 0.5 or u > 0.9:
            return 0
    t = 0.62                                             # the frame round it
    if -3.4 <= u <= 3.4 + t and -5 - t <= v <= 5 and (v <= -5 or u >= 3.4 or v >= 5 - t):
        return 1
    return 0


def property_plate(im, x0, y0, w=56, h=44, seed=2601):
    """The plate on `im` at (x0, y0), w by h of its pixels (four to a unit)."""
    rnd = random.Random(seed)
    corner = 3
    def inside(x, y, inset=0):
        x, y, ww, hh, c = x - inset, y - inset, w - 2 * inset, h - 2 * inset, corner
        if not (0 <= x < ww and 0 <= y < hh):
            return False
        cx, cy = min(x, ww - 1 - x), min(y, hh - 1 - y)
        return cx >= c or cy >= c or (c - cx) ** 2 + (c - cy) ** 2 <= c * c + 1
    for y in range(-1, h + 3):                           # its shadow on the steel
        for x in range(-1, w + 3):
            if not inside(x, y):
                mix(im, x0 + x, y0 + y, (18, 18, 22), 0.55 if inside(x - 1, y - 1) else 0.3 if inside(x - 2, y - 2) else 0)
    rows = [rnd.uniform(-0.035, 0.035) for _ in range(h)]    # brushed along its length
    for y in range(h):
        for x in range(w):
            if not inside(x, y):
                continue
            f = 1.1 - 0.3 * y / h + rows[y] + rnd.uniform(-0.03, 0.03)
            f += 0.26 * math.exp(-((x + y * 0.6 - w * 0.36) / 6) ** 2)      # the light across it
            f -= 0.16 * math.exp(-((x + y * 0.6 - w * 0.98) / 9) ** 2)
            e = min(x, y, w - 1 - x, h - 1 - y)
            if not inside(x, y, 1):
                f *= 1.38 if x + y * w / h < w else 0.5                       # the bevel: lit above, dark below
            elif not inside(x, y, 2):
                f *= 1.16 if x + y * w / h < w else 0.7
            elif e < 5:
                f *= 0.86 + 0.02 * e                                          # polish does not reach the edge
            im.set(x0 + x, y0 + y, tuple(max(0, min(255, int(c * f))) for c in BRASS))
    cx, cy, r = x0 + w / 2, y0 + h / 2, h * 0.395
    N = 5
    def cover(px, py):
        return sum(mark(px + (i + 0.5) / N - cx, py + (j + 0.5) / N - cy, r) for i in range(N) for j in range(N)) / N / N
    for y in range(y0 + 2, y0 + h - 2):
        for x in range(x0 + 2, x0 + w - 2):
            a = cover(x, y)
            lip = max(0.0, cover(x - 1, y - 1) - a)                            # the cut's far lip catches the light
            mix(im, x, y, shade(BRASS, 1.5), lip * 0.6)
            mix(im, x, y, CUT, a * 0.92)
    for sx, turn in ((x0 + 5.2, 0.5), (x0 + w - 5.2, -0.9)):                  # two screws, countersunk
        for y in range(int(cy) - 5, int(cy) + 6):
            for x in range(int(sx) - 5, int(sx) + 6):
                ux, uy = x + 0.5 - sx, y + 0.5 - cy
                d = math.hypot(ux, uy)
                if d <= 3.0:
                    c = shade((168, 146, 98), 1.0 - 0.11 * (ux + uy))
                    if abs(ux * math.sin(turn) - uy * math.cos(turn)) < 0.75:
                        c = (44, 34, 20)                                      # the slot
                    mix(im, x, y, c, 1)
                elif d <= 3.9:
                    mix(im, x, y, (60, 44, 22), 0.6)


PLATE_W, PLATE_H = 14, 11       # the plate, in units
HEAD_MID = 8                    # its middle over the mouth (the lowest head is 16 high)


def jamb_plate():
    """AJTRPLH: 16 by 96 of AJTRIM at four times the size, the plate's middle 48 over the floor."""
    im = enlarged(trim_img(), 4, 16, 96)
    property_plate(im, 4 * 8 - 2 * PLATE_W, 4 * 48 - 2 * PLATE_H)
    return im


def head_steel():
    """AJTRP4: AJTRIM at four times the size."""
    return enlarged(trim_img(), 4, 64, 64)


def head_plate():
    """AJTRPHH: the same with the plate, its middle HEAD_MID over its lowest row."""
    im = head_steel()
    property_plate(im, 4 * 32 - 2 * PLATE_W, 4 * (64 - HEAD_MID) - 2 * PLATE_H)
    return im


# --- the cell's card ------------------------------------------------------------------------------------------------
def cell_card():
    """AJ1CRDH: the cell's wall right of its frame at four times the size, the trials room's card pinned in it, 40 years
    on. The card is that one's: its size, its drawing (gfx_theatre25.EMBLEMS: each bar two units), its two pins; what
    the size gives is the pencil: each bar an outline gone over by hand and strokes across it."""
    from gfx_theatre25 import EMBLEMS, PAPER
    k, W, H, cx, top = 4, 96, 128, 32, 62                # the card: 30 by 32 at (cx - 15, top + 2), as plate() has it
    im = enlarged(cell_brick(), k, W, H)
    x1, y1, x2, y2 = (cx - 15) * k, (top + 2) * k, (cx + 15) * k, (top + 34) * k
    gx, gy, cellw = (cx - 12) * k, (top + 18 - 12) * k, 2 * k        # emblem()'s 12 by 12, two units each
    grid = EMBLEMS["cell"]
    rnd = random.Random(2602)
    curl = 19                                            # the lower right corner has come up

    def bar(x, y):
        """How far inside the drawing's bars (x, y) is, in pixels; below 0 outside (to 3)."""
        def on(px, py):
            c, r = int((px - gx) // cellw), int((py - gy) // cellw)
            return 0 <= c < 12 and 0 <= r < 12 and grid[r][c]
        here = on(x, y)
        for d in range(1, 4):
            if any(on(x + i, y + j) != here for i, j in ((d, 0), (-d, 0), (0, d), (0, -d))):
                return d if here else -d
        return 4 if here else -4

    def paper(x, y):
        return x1 <= x < x2 and y1 <= y < y2 and (x2 - 1 - x) + (y2 - 1 - y) >= curl

    for y in range(y1 - 2, y2 + 10):                     # its shadow on the brick, deeper under the loose corner
        for x in range(x1 - 2, x2 + 10):
            s = 0.5 if any(paper(x - d, y - d) for d in (1, 2, 3)) else 0.25 if paper(x - 5, y - 5) else 0
            if (x2 - 1 - x) + (y2 - 1 - y) < curl and x1 <= x < x2 + 1 and y1 <= y < y2 + 1:
                s = 0.6
            mix(im, x, y, (24, 20, 18), s)
    spots = [(rnd.uniform(x1 + 6, x2 - 6), rnd.uniform(y1 + 10, y2 - 6), rnd.uniform(1.2, 3.6)) for _ in range(16)]
    for y in range(y1, y2):
        for x in range(x1, x2):
            if not paper(x, y):
                continue
            edge = min(x - x1, x2 - 1 - x, y - y1, y2 - 1 - y)
            u, v = (x - x1) / (x2 - x1), (y - y1) / (y2 - y1)
            t = 0.86 + 0.03 * math.sin(5 * u + 2.2 * v) - 0.20 * math.exp(-edge / 6) - 0.05 * v
            base = [p * q for p, q in zip(PAPER, (t, t * 0.90, t * 0.70))]              # yellowed, browner at its edges
            for sx, sy, sr in spots:                                                   # foxing
                a = 0.34 * max(0.0, 1 - math.hypot(x - sx, y - sy) / (sr + 1.5))
                base = [base[i] * (1 - a) + (132, 84, 40)[i] * a for i in range(3)]
            d = abs(math.hypot(x - x1 - 6, y - y2 - 6) - 58 - 2 * math.sin(x * 0.21))   # a damp's tide line, dried
            if d < 2:
                base = [b * (0.92 + 0.04 * d) for b in base]
            grain = rnd.uniform(-5, 5)
            b = bar(x + 0.9 * math.sin(y * 0.11), y + 0.9 * math.sin(x * 0.09 + 1))     # the hand's wander
            a = 0.0
            if b > 0:
                a = 0.80 if b <= 1 else 0.60 if b == 2 else 0.0                         # the outline
                if b > 1:                                                              # the strokes across the bar
                    a = max(a, 0.40 + 0.32 * max(0.0, math.sin((x + y) * 1.25 + 0.5 * math.sin(y * 0.4))))
            elif b == -1:
                a = 0.22
            a *= 0.92 + 0.02 * grain                                                    # the paper's tooth
            base = [base[i] * (1 - a) + (70, 66, 70)[i] * a + grain for i in range(3)]
            im.set(x, y, tuple(max(0, min(255, int(c))) for c in base))
    for i in range(curl + 1):                            # the corner turned up: its back, a lit edge along the fold
        for j in range(curl + 1 - i):
            f = 0.6 + 0.4 * ((i + j) / curl) ** 1.5
            im.set(x2 - 1 - curl + i, y2 - 1 - curl + j, shade((198, 168, 118), f) if i + j < curl else (224, 202, 156))
    for px in (cx - 12, cx + 11):                        # the pins, dull, and the rust they bled
        X, Y = px * k + 2, (top + 4) * k + 2
        for y in range(Y - 7, Y + 26):
            for x in range(X - 7, X + 9):
                d = math.hypot(x + 0.5 - X, y + 0.5 - Y)
                if y > Y and abs(x + 0.5 - X) < 2.6:
                    mix(im, x, y, (120, 62, 28), 0.40 * max(0.0, 1 - (y - Y) / 25) * (1 - abs(x + 0.5 - X) / 3.4))
                if math.hypot(x - 1.5 - X, y - 2 - Y) <= 4.8:
                    mix(im, x, y, (50, 34, 24), 0.45)
        for y in range(Y - 6, Y + 7):
            for x in range(X - 6, X + 7):
                ux, uy = x + 0.5 - X, y + 0.5 - Y
                if math.hypot(ux, uy) <= 4.8:
                    mix(im, x, y, shade((138, 46, 38), 1.05 - 0.07 * (ux + uy)), min(1, 5.2 - math.hypot(ux, uy)))
                if math.hypot(ux + 1.5, uy + 1.6) <= 1.2:
                    mix(im, x, y, (214, 150, 136), 0.75)
    return im


PATCHES = {"AJTRP4": head_steel, "AJTRPHH": head_plate, "AJTRPLH": jamb_plate, "AJ1CRDH": cell_card}
# name: (width, height in the patches' pixels, how many of them to a unit, [(patch, x, y)])
WALLS = {"AJTRPH": (256, 1792, 4, [("AJTRP4", 0, 256 * i) for i in range(6)] + [("AJTRPHH", 0, 1536)]),
         "AJTRPL": (64, 384, 4, [("AJTRPLH", 0, 0)]),
         "AJ1CRD": (384, 512, 4, [("AJ1CRDH", 0, 0)])}


def make(out):
    """After make_all has written textures.txt."""
    for name, paint in PATCHES.items():
        out[f"patches/{name}.png"] = paint().png()
    entries = [f'WallTexture "{name}", {w}, {h}\n{{\n\tXScale {k}.0\n\tYScale {k}.0\n'
               + "".join(f'\tPatch "{p}", {x}, {y}\n' for p, x, y in parts) + "}\n"
               for name, (w, h, k, parts) in WALLS.items()]
    old = out.get("textures.txt", b"")
    old = old if isinstance(old, bytes) else old.encode()
    out["textures.txt"] = old + ("\n// the Institute's plate on the frames, the sites' emblems by them (tools/gfx_early.py)\n"
                                 + "".join(entries)).encode()


if __name__ == "__main__":                               # the patches as they are drawn, for a look: gfx_early.py <folder>
    import os
    import sys
    for name_, paint_ in PATCHES.items():
        with open(os.path.join(sys.argv[1], name_ + ".png"), "wb") as f:
            f.write(paint_().png())
