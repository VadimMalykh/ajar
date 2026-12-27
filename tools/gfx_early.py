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
  AJHXTRPH  AJTRPH while MAP09's hatch door hangs in the frame (hatch.zs, Raise: "AJHX" and the trim's name past AJ):
            AJHXTRIM with the plate where AJTRPH has it.
  AJSITE1   the cell's north wall right of its frame, 96 by 128 (map_hinges1.cell): AJBRICK, and pinned up in it, its
            middle 48 over the floor, the pencil card MAP25's trials room has over the cell's test doorway
            (gfx_theatre25.plate), forty years older. Drawn at four times the size (patch AJSITE1H).
  AJSITE2, 3, 5, 6, 7A and 7B
            the walls right of the first frames of MAP02, 3, 5, 6 and 7 (SITES; ajarmap.site_plate): each map's own wall
            there, its columns and rows as they lie, and screwed to it the enamel plate the trials room has over that
            site's doorway (gfx_theatre25.plate, without the lamp): 40 by 38, the same picture, forty years older. Its
            near edge 12 from the mouth, its middle 48 over the floor; MAP02's 84, over the candelabrum that stands
            before that wall. MAP07's hangs over the edge of the porch before its frame: 7A the wall under the porch,
            7B the gate's wall beside it, each with the whole plate, shown from its
            own part on (else its edge, blended with the other end of the picture, drew a line).
"""
import math
import random

from gfx import Img, cell_brick, shade, trim_img, unpng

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
    """How the Institute's mark is worked at (x, y), from its middle, its ring's outer radius r: 0 not at all, 1 cut
    into the brass, -1 the leaf, left standing and polished. The mark is the stamp's of MAP29's works order
    (gfx_secondfix.works_order: a ring, in it a door's frame, and its leaf hinged on the left and swung out of it);
    without the stamp's lettering and the thin ring inside that, the door as large as they leave, and the leaf, a
    single line in the stamp, as a leaf seen aslant. Dark are only the frame's outline and the opening the leaf leaves
    (a leaf cut dark as a whole read as a keyhole from across a room)."""
    if r * 0.87 <= math.hypot(x, y) <= r:
        return 1
    k = r / 14 * 1.62                                    # the stamp's ring is 14 in radius; its door 6 by 10
    u, v = x / k, y / k
    if -3.3 <= u <= 0.9:                                 # the leaf: its hinge the frame's left jamb, swung to the eye
        f = (u + 3.3) / 4.2
        lo, hi = -5 + 0.5 * f, 5 + 1.3 * f
        if lo <= v <= hi:
            return 1 if math.hypot(u - 0.05, v - 0.7) < 0.5 else -1            # its knob
        if v <= hi + 0.6 and v > hi:                     # the leaf's foot stands clear of the frame's sill
            return 1
    if 0.9 < u <= 3.3 and -5 <= v <= 5:                  # the opening beside it
        return 1
    if -4.0 <= u <= 4.0 and -5.7 <= v <= 5 and (v <= -5 or abs(u) >= 3.3):     # the frame: its head and jambs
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
    def cover(px, py, what=1):
        return sum(mark(px + (i + 0.5) / N - cx, py + (j + 0.5) / N - cy, r) == what
                   for i in range(N) for j in range(N)) / N / N
    for y in range(y0 + 2, y0 + h - 2):
        for x in range(x0 + 2, x0 + w - 2):
            a = cover(x, y)
            lip = max(0.0, cover(x - 1, y - 1) - a)                            # the cut's far lip catches the light
            mix(im, x, y, shade(BRASS, 1.5), lip * 0.6)
            mix(im, x, y, shade(BRASS, 1.42), cover(x, y, -1) * 0.7)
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
    """AJSITE1H: the cell's wall right of its frame at four times the size, the trials room's card pinned in it, 40 years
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


# --- the enamel plates ----------------------------------------------------------------------------------------------
K = 4                           # pixels to a unit
# key: (the site, the wall's texture as the map has it, the width and height of the piece of wall, the column of the
# wall's texture it begins at, the plate's middle: units from the piece's left end, from its top)
SITES = {"2": ("hotel", "AJ2L1", 64, 336, -224, 32, 336 - 84),
         "3": ("theatre", "AJ3F1", 96, 176, 256, 32, 176 - 48),
         "5": ("station", "AJ5A1", 64, 128, -352, 32, 128 - 48),
         "6": ("museum", "AJ6L2", 160, 192, -416, 32, 192 - 48),
         "7A": ("observatory", "AJ7A3", 64, 128, 224, 32, 128 - 48),
         "7B": ("observatory", "AJ28HGW", 64, 152, 224, 32, 152 - 48)}
# the forty years on each: chips (x, y in units from the plate's left top corner, radius), the screw that has bled
# (0..3: left and right above, left and right below) and how far down the rust has run
WEAR = {"hotel": ([(39.2, 30, 2.6), (13, 0.6, 1.5)], 0, 13),
        "theatre": ([(0.6, 35.5, 3.0), (30.5, 37.4, 1.4)], 1, 15),
        "station": ([(38.5, 1.2, 2.8), (1, 20, 1.3)], 0, 11),
        "museum": ([(8, 37.6, 2.4), (39.4, 13, 1.4)], 1, 12),
        "observatory": ([(1.2, 2.2, 2.9), (27, 37.6, 1.6)], 1, 16)}


def smooth_grid(grid):
    """An emblem's 12 by 12 at K pixels a unit (two units a square), its corners rounded as a stencil's: how far (u, v),
    in units from its left top corner, is covered."""
    R = 1.0
    pts = [(i * 0.5, j * 0.5) for i in range(-2, 3) for j in range(-2, 3) if i * i + j * j <= 5]

    def at(u, v):
        n = 0
        for du, dv in pts:
            c, r = math.floor((u + du * R) / 2), math.floor((v + dv * R) / 2)
            n += 0 <= c < 12 and 0 <= r < 12 and grid[r][c]
        f = n / len(pts)
        return max(0.0, min(1.0, (f - 0.38) * 4))
    return at


def dome_at(u, v):
    """The observatory's emblem (gfx_theatre25._dome) by the curve its squares were laid from: the dome with its slit, the
    house under it with its door, a star."""
    if math.sqrt(abs(u - 21)) + math.sqrt(abs(v - 3)) <= math.sqrt(3.3):
        return 1.0
    x = u - 12
    if 4 <= v < 16:
        half = 10.4 * math.sqrt(max(0.0, 1 - ((15.6 - v) / 11.6) ** 2))
        return float(abs(x) <= half and not (0 <= x < 2 and v < 12))
    if 16.6 <= v < 24:
        return float(abs(x) <= 10 and not (abs(x) <= 2 and v >= 20))
    return 0.0


def pediment_at(u, v):
    """The museum's (EMBLEMS): its pediment's slopes straight, the columns with their heads and feet, the steps."""
    x = abs(u - 12)
    if v < 8:
        return float(x <= (v - 0.2) * 1.95 if v < 6 else x <= 12)
    if 10 <= v < 18:
        n = min(abs(x - 4), abs(x - 10))
        return float(n <= (2 if v < 11 or v >= 17 else 1.45))
    return float(20 <= v < 21.8 and x <= 11 or 22.2 <= v < 24 and x <= 12)


def masks_at(u, v):
    """The theatre's two masks (gfx_theatre25.masks), (u, v) in units from the emblem's middle: a colour and how far it
    covers, or None. Comedy gold behind on the left, tragedy white before it on the right, as there."""
    got = None
    for dx, dy, face, ink, smile in ((-5, -2, (232, 196, 80), (90, 60, 20), True), (5, 3, (236, 236, 230), (40, 40, 60), False)):
        x, y = u - dx - 0.5, v - dy - 0.5
        q = (x / 6.5) ** 2 + (y / 8.7) ** 2
        if q > 1.12:
            continue
        if q > 1:                                        # its edge, drawn round
            got = (shade(ink, 0.8), 1)
            continue
        c = shade(face, 1.04 - 0.16 * q - 0.012 * (x + y))
        ex = abs(x) - 3.0                                # the eyes: almonds, the brow over them
        if (abs(y + 2.5 - 0.42 * ex * ex) < 0.72 - 0.12 * ex * ex and abs(ex) < 1.8 if smile else
                (ex / 1.7) ** 2 + ((y + 2.0 - 0.38 * ex) / 0.95) ** 2 <= 1):
            c = ink
        elif abs(y + (4.9 if smile else 4.3) - (0.0 if smile else 0.42) * ex - (0.24 if smile else 0.05) * ex * ex) < 0.38 \
                and abs(ex) < 1.9:
            c = shade(ink, 1.25)
        elif abs(x) < 0.55 and -1.4 < y < 1.0:           # the nose
            c = shade(c, 0.86)
        lo, hi = ((2.6 + 0.0 - 0.11 * x * x + 0.9, 4.9 - 0.17 * x * x + 0.9) if smile else
                  (3.0 + 0.17 * x * x, 5.0 + 0.10 * x * x))  # the mouth: open, its corners up or down
        if lo <= y <= hi and abs(x) < 4.2:
            c = ink
        got = (c, 1)
    return got


def enamel(im, site, cx, cy):
    """The site's plate (gfx_theatre25.plate) on `im` (K pixels a unit), its middle at (cx, cy) units, forty years old:
    the enamel dull and chalky, chipped to the iron at an edge or two, the rust of one screw run down it."""
    from gfx_theatre25 import EMBLEMS, ENAMEL, RIM, SITE_COL
    W, H = 40, 38
    X0, Y0 = (cx - W / 2) * K, (cy - H / 2) * K
    rnd = random.Random("early " + site)
    chips, bled, run = WEAR[site]
    grid = None if site == "theatre" else {"observatory": dome_at, "museum": pediment_at}.get(site) or smooth_grid(EMBLEMS[site])
    screws = [(2, 2), (W - 2, 2), (2, H - 2), (W - 2, H - 2)]
    ph = [rnd.uniform(0, 6.28) for _ in range(6)]
    w, h = W * K, H * K

    def body(px, py):                                    # its corners a little round
        qx, qy = min(px, w - 1 - px), min(py, h - 1 - py)
        return qx >= 0 and qy >= 0 and (qx >= 5 or qy >= 5 or (5 - qx) ** 2 + (5 - qy) ** 2 <= 27)
    for py in range(-1, h + 9):                          # its shadow on the wall
        for px in range(-1, w + 9):
            if not body(px, py):
                a = 0.5 if any(body(px - d, py - d) for d in (1, 3, 5)) else 0.25 if body(px - 7, py - 7) else 0
                mix(im, int(X0) + px, int(Y0) + py, (24, 22, 22), a)
    for py in range(h):
        for px in range(w):
            if not body(px, py):
                continue
            u, v = (px + 0.5) / K, (py + 0.5) / K
            e = min(u, v, W - u, H - v)
            c = RIM if e < 2 else ENAMEL
            if 3 <= u <= W - 3 and H - 7 <= v <= H - 3:
                c = SITE_COL[site]
            if grid:
                a = grid(u - W / 2 + 12, v - 15 + 12)
                c = tuple(c[i] * (1 - a) + RIM[i] * a for i in range(3))
            else:
                g = masks_at(u - W / 2, v - 15)
                c = g[0] if g else c
            # dull: less colour, chalk in clouds, yellowed and dirty towards the foot and in the rim's corner
            grey = sum(c) / 3
            cloud = math.sin(u * 0.31 + ph[0]) * math.sin(v * 0.27 + ph[1]) + 0.6 * math.sin(u * 0.13 + v * 0.44 + ph[2])
            chalk = 0.10 + 0.05 * cloud
            c = [(q * 0.80 + grey * 0.20) for q in c]
            c = [q * (1 - chalk) + k * chalk for q, k in zip(c, (168, 162, 146))]
            f = 0.90 - 0.10 * v / H + rnd.uniform(-0.02, 0.02)
            f *= 1 - 0.20 * math.exp(-abs(e - 2.2) / 0.35) - 0.10 * math.exp(-e / 0.5)
            c = [c[0] * f, c[1] * f * 0.985, c[2] * f * 0.94]
            # the light on it: pressed iron, the rim's edge raised
            if e < 0.5:
                k = 1.14 if (u + v * W / H) < W else 0.72
                c = [q * k for q in c]
            # the rust from the screw
            sx, sy = screws[bled]
            wob = 0.35 * math.sin(v * 0.9 + ph[3]) + 0.2 * math.sin(v * 2.3 + ph[4])
            if v > sy:
                t = (v - sy) / run
                wide = 1.15 * (1 - 0.55 * t)
                a = max(0.0, 1 - abs(u - sx - wob * min(1, t * 2)) / max(wide, 0.2)) * max(0.0, 1 - t) ** 0.7
                c = [q * (1 - 0.75 * a) + k * 0.75 * a for q, k in zip(c, (124, 66, 30))]
            for ux, uy in screws:
                d = math.hypot(u - ux, v - uy)
                if d < 2.0:
                    a = (0.5 if (ux, uy) == (sx, sy) else 0.22) * (1 - d / 2.0)
                    c = [q * (1 - a) + k * a for q, k in zip(c, (110, 60, 30))]
            # the chips: the ground coat's dark lip, then iron, rusted
            for n, (x, y, r) in enumerate(chips):
                th = math.atan2(v - y, u - x)
                rr = r * (1 + 0.20 * math.sin(3 * th + ph[n]) + 0.13 * math.sin(7 * th + ph[n + 2]))
                d = math.hypot(u - x, v - y)
                if d < rr:
                    if d > rr - 0.45:
                        c = [34, 34, 42]
                    else:
                        k = 0.5 + 0.5 * math.sin(u * 2.1 + ph[1]) * math.sin(v * 1.7 + ph[5])
                        c = [66 + 52 * k, 50 + 16 * k, 44 - 12 * k]
                        c = [q * rnd.uniform(0.88, 1.1) for q in c]
                elif d < rr + 1.1:
                    a = 0.42 * (1 - (d - rr) / 1.1)
                    c = [q * (1 - a) + k * a for q, k in zip(c, (126, 74, 40))]
            for ux, uy in screws:                        # the screws' heads, their slots
                x, y = u - ux, v - uy
                d = math.hypot(x, y)
                if d <= 0.95:
                    turn = ph[int(ux + uy) % 6]
                    c = [v_ * (1.0 - 0.22 * (x + y)) for v_ in ((112, 92, 76) if (ux, uy) == (sx, sy) else (134, 132, 130))]
                    if abs(x * math.sin(turn) - y * math.cos(turn)) < 0.2:
                        c = [44, 38, 34]
            im.set(int(X0) + px, int(Y0) + py, tuple(max(0, min(255, int(q))) for q in c))


def site_wall(out, key):
    """AJSITE<key>'s patch: the piece of wall with the site's plate."""
    site, tex, w, h, col, cx, cy = SITES[key]
    im = enlarged(unpng(out[f"textures/{tex}.png"]), K, w, h, x0=col)
    enamel(im, site, cx, cy)
    return im


def hatch_head(out):
    """AJHXTRPP: AJHXTRIM (the hatch's leaf over the hatch, 20 rows, and the steel over that) with the plate."""
    src = unpng(out["textures/AJHXTRIM.png"])
    im = enlarged(src, 4, src.w, src.h)
    property_plate(im, 4 * 32 - 2 * PLATE_W, 4 * (src.h - HATCH_ROWS - HEAD_MID) - 2 * PLATE_H)
    return im


HATCH_ROWS = 20                 # the leaf over the hatch: DOOR_H less hatch.zs TOP

PATCHES = {"AJTRP4": head_steel, "AJTRPHH": head_plate, "AJTRPLH": jamb_plate, "AJSITE1H": cell_card}
# name: (width, height in the patches' pixels, four to a unit, [(patch, x, y)])
WALLS = {"AJTRPH": (256, 1792, [("AJTRP4", 0, 256 * i) for i in range(6)] + [("AJTRPHH", 0, 1536)]),
         "AJTRPL": (64, 384, [("AJTRPLH", 0, 0)]),
         "AJSITE1": (384, 512, [("AJSITE1H", 0, 0)])}


def pictures(out):
    """All the patches, {name: Img}, and the walls made of them; `out`: make_all's, for the maps' own walls."""
    ims = {name: paint() for name, paint in PATCHES.items()}
    walls = dict(WALLS)
    drawn = [(f"AJSITE{key}", f"AJSITE{key}"[:7] + ("P" if len(key) == 2 and key[1] == "A" else
                                                    "Q" if len(key) == 2 else "H"), lambda key=key: site_wall(out, key))
             for key, v in SITES.items() if f"textures/{v[1]}.png" in out]        # (a map without its look: no plate)
    if "textures/AJHXTRIM.png" in out:
        drawn.append(("AJHXTRPH", "AJHXTRPP", lambda: hatch_head(out)))
    for name, patch, paint in drawn:
        im = ims[patch] = paint()
        walls[name] = (im.w, im.h, [(patch, 0, 0)])
    return ims, walls


def make(out):
    """After make_all has written textures.txt. (WorldPanning: a wall cut in pieces shows each its part, udmf.py `whole`,
    whose offsets are in units.)"""
    ims, walls = pictures(out)
    for name, im in ims.items():
        out[f"patches/{name}.png"] = im.png()
    entries = [f'WallTexture "{name}", {w}, {h}\n{{\n\tXScale 4.0\n\tYScale 4.0\n\tWorldPanning\n'
               + "".join(f'\tPatch "{p}", {x}, {y}\n' for p, x, y in parts) + "}\n"
               for name, (w, h, parts) in walls.items()]
    old = out.get("textures.txt", b"")
    old = old if isinstance(old, bytes) else old.encode()
    out["textures.txt"] = old + ("\n// the Institute's plate on the frames, the sites' emblems by them (tools/gfx_early.py)\n"
                                 + "".join(entries)).encode()
