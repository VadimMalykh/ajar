"""MAP28's pictures of the walk's mends (PLAN.md, "MAP28: the walk's mends (2026-12-26)"), called by tools/gfx_return.py.
All drawn at twice the world's size (textures.txt) but the flats.

The back lane's goods, each picture as wide and high as the face it stands on (map_return_depot.FACES, ROUND), T on the
13th, N forty years on:
  AJ28M1 80 by 64 / 56   the porters' stack: two crates, one on the other, its long face   AJ28M2 48 wide, its ends
  AJ28M3 32 by 32        the low crate beside it (THEN)
  AJ28M4 48 by 40        the crate on the barrow, its long face                            AJ28M5 32 wide, its ends
  AJ28M6 48 by 24        THEN the parcels on the stack; NOW (56 by 16) fallen, a pulp      AJ28M7 40 wide, its ends
  AJ28M8 64 by 32 / 20   the barrow's side: one wheel, its leg                             AJ28M9 48 wide, its ends
  AJ28MA 32 by 28, AJ28MB 48 by 28   NOW the crate fallen before the barrow
  AJ28MP 72 by 8, AJ28MQ 48 by 8     the pallet's side and ends
  AJ28MD 110 by 52       an oil drum all round: its label at the middle of the north face (LABEL_U)
  AJ28MC 110 by 58       the dustbin all round, its number there
  AJ28MHT 64 by 8        the barrow's handles, ash
The goods cellar's crates (map_return_hill.CRATE_FACES), each side as wide as the crate: THEN 48 high, PORTERS whole on the
sides that hold it, a brace and nothing printed on those of 32; NOW sunk to a heap, nothing left to read:
  AJ28ME 48 wide   AJ28MF 32   AJ28MJ 40, AJ28MK 32 (its ends)   AJ28ML 40
The ruin's rubble (map_return_depot.RUIN; a lower, laid from its top):
  AJ28MRB, AJ28MRC 64 by 64   the depot's sand-lime brick in lumps, a few courses still together, tilted, dust between
  AJ28MRD 64 by 64            mortar dust, chips, laths and splinters of the roof
  AJ28MBM 64 by 16, AJ28MBF (flat)   the roof's timbers: old sawn wood, grey, its checks and nail holes; its top
  AJ28MGS 64 by 256   the yard's loading hole over the stand: MAP22's shutter in shadow
  AJ28MRT, AJ28MRW (flats)    its top: dust, chips, half bricks; W with weeds
The theatre's foyer by night (sprites, scale 0.5: map28dress.zs Map28FoyerLamp, Map28WallLamp):
  AJ8MA0 the standard lamp, 74 high   AJ8MB0 the wall bracket, two arms, 26 wide
"""
import math
import random

from gfx import Img, shade, text
from gfx_dayreturn import slats
from gfx_return_depot import GREEN_P, IRON, LIME, PINE, rot
from gfx_return_dressb import scaled

LABEL_U = 62.6                          # along a drum's face from the south face's west end to the north face's middle
ROUND_W = 110
STENCIL = (44, 38, 32)
CLEAR = (0, 0, 0, 0)


def mix(a, b, f):
    return tuple(int(x + (y - x) * f) for x, y in zip(a[:3], b[:3]))


def blend(im, x, y, c, f):
    if 0 <= x < im.w and 0 <= y < im.h:
        p = im.px[y * im.w + x]
        p[:3] = mix(p, c, f)


def rust(im, seed, f):
    """Paint and zinc gone to rust: patches of no shape (noise over three sizes), pitted, running down below them.
    `f`: how much of it is gone."""
    r = random.Random(seed)
    w, h = im.w, im.h
    grids = [(n, [[r.random() for _ in range(w // n + 2)] for _ in range(h // n + 2)]) for n in (23, 9, 4)]

    def field(x, y):
        v = 0.0
        for (n, g), k in zip(grids, (0.5, 0.32, 0.18)):
            i, j, u, t = x // n, y // n, x % n / n, y % n / n
            v += k * ((g[j][i] * (1 - u) + g[j][i + 1] * u) * (1 - t) + (g[j + 1][i] * (1 - u) + g[j + 1][i + 1] * u) * t)
        return v
    ranked = sorted(field(x, y) for y in range(0, h, 2) for x in range(0, w, 2))
    edge = ranked[int((1 - f) * (len(ranked) - 1))]
    run = [0.0] * w                                              # what runs down from the patch above, by column
    for y in range(h):
        for x in range(w):
            v = field(x, y) - edge
            if v > 0:
                deep = min(1.0, v * 9)
                c = mix((150, 86, 46), (84, 46, 30), deep)
                blend(im, x, y, shade(c, r.uniform(0.8, 1.12)), 0.45 + 0.5 * deep)
                if deep > 0.95 and r.random() < 0.06:
                    im.set(x, y, (36, 24, 20))
                run[x] = max(run[x], deep * r.uniform(0.5, 0.9))
            elif run[x] > 0.05:
                blend(im, x, y, (132, 76, 44), 0.5 * run[x])
                run[x] *= 0.9


def board(im, r, x1, y1, x2, y2, c, along="x"):
    """One sawn board: its tone, its grain along it, its top edge lit and its lower edge in shadow."""
    t = shade(c, r.uniform(0.9, 1.07))
    im.rect(x1, y1, x2, y2, t)
    n = max(2, (x2 - x1) * (y2 - y1) // 90)
    for _ in range(n):
        g = shade(t, r.choice((0.88, 0.92, 1.06)))
        if along == "x":
            x, y = r.randrange(x1, x2), r.randrange(y1, y2)
            im.rect(x, y, min(x2, x + r.randrange(6, 26)), y + 1, g)
        else:
            x, y = r.randrange(x1, x2), r.randrange(y1, y2)
            im.rect(x, y, x + 1, min(y2, y + r.randrange(6, 26)), g)
    if r.random() < 0.5:                                         # a knot
        x, y = r.randrange(x1, x2), r.randrange(y1, y2)
        for dx, dy, f in ((0, 0, 0.5), (1, 0, 0.6), (-1, 0, 0.7), (0, 1, 0.7), (0, -1, 0.75)):
            if x1 <= x + dx < x2 and y1 <= y + dy < y2:
                im.set(x + dx, y + dy, shade(t, f))
    if along == "x":
        im.rect(x1, y1, x2, y1 + 1, shade(t, 1.14))
        im.rect(x1, y2 - 1, x2, y2, shade(c, 0.5))
    else:
        im.rect(x1, y1, x1 + 1, y2, shade(t, 1.14))
        im.rect(x2 - 1, y1, x2, y2, shade(c, 0.5))


def nail(im, x, y, now):
    im.rect(x, y, x + 2, y + 2, (70, 66, 62) if not now else (92, 54, 34))
    im.set(x, y, (150, 146, 138) if not now else (120, 72, 44))


def arrow(im, cx, y, c):
    """THIS SIDE UP: an arrow 10 wide, 16 high, over a line."""
    for k in range(6):
        im.rect(cx - k, y + k, cx + k + 1, y + k + 1, c)
    im.rect(cx - 2, y + 6, cx + 3, y + 14, c)
    im.rect(cx - 6, y + 16, cx + 7, y + 18, c)


def crate_tier(im, r, y1, y2, now, label, big, wood=PINE):
    """One crate's face over the picture's width, y1..y2: boards across, a frame of battens nailed on; the stencil whole,
    in the middle."""
    w, c, bat = im.w, wood, shade(wood, 0.86)
    n = max(3, round((y2 - y1) / 14))
    for k in range(n):
        board(im, r, 0, y1 + (y2 - y1) * k // n, w, y1 + (y2 - y1) * (k + 1) // n, c)
    if w >= 140:                                                 # a wide face has two battens more
        for x in (w * 3 // 16, w * 13 // 16 - 9):
            board(im, r, x, y1 + 8, x + 9, y2 - 8, bat, "y")
            for y in (y1 + 14, y2 - 17):
                nail(im, x + 3, y, now)
    board(im, r, 0, y1, w, y1 + 8, bat)                          # the rails
    board(im, r, 0, y2 - 8, w, y2, bat)
    for x in (0, w - 9):                                         # the corner posts
        board(im, r, x, y1, x + 9, y2, bat, "y")
        for y in (y1 + 3, y2 - 6):
            nail(im, x + 3, y, now)
    for x in range(30, w - 20, 36):
        nail(im, x, y1 + 3, now)
        nail(im, x, y2 - 5, now)
    ink = STENCIL if not now else (74, 68, 60)
    mid = (y1 + y2) // 2
    if label == "DEPOT":
        s = 2 if w >= 84 else 1
        text(im, "DEPOT", (w - (30 * s - s)) // 2, mid - (5 * s) // 2 - (0 if big else 8), ink, s)
        if not big:                                              # (a crate by itself has its arrows under the word)
            for x in ((w // 2 - 14, w // 2 + 14) if w >= 84 else (w // 2,)):
                arrow(im, x, mid + 2, ink)
    elif label == "UP":
        text(im, "UP", w // 2 - 11, mid - 5, ink, 2)
        for x in (w // 2 - 24, w // 2 + 23):
            arrow(im, x, mid - 9, ink)


def aged(im, seed, breaks=2):
    """Forty years in the open: grey, split, a board stove in here and there, green at the foot."""
    r = random.Random(seed)
    rot(im, seed, 0.85)
    for _ in range(breaks):                                      # a board broken in: the dark behind, its splintered ends
        x, y, w = r.randrange(12, max(13, im.w - 34)), r.randrange(10, max(11, im.h - 24)), r.randrange(14, 26)
        for yy in range(y, min(im.h - 9, y + 11)):
            a, b = x + r.randrange(0, 5), x + w - r.randrange(0, 5)
            im.rect(a, yy, b, yy + 1, (20, 18, 16))
            im.set(a - 1, yy, (150, 144, 130))
            im.set(b, yy, (72, 68, 60))
    for x in range(im.w):
        for k in range(r.randrange(3, 12)):
            blend(im, x, im.h - 1 - k, (62, 80, 44), 0.5 * (1 - k / 12))


def crate(w, h, now, tiers, seed):
    """A crate's face w by h (world units), or two crates one on the other (`tiers`)."""
    im = Img(2 * w, 2 * h, PINE)
    r = random.Random(seed)
    n = len(tiers)
    for k, label in enumerate(tiers):
        crate_tier(im, r, 2 * h * k // n, 2 * h * (k + 1) // n, now, label, n > 1)
    if n > 1:                                                    # the upper crate's shadow on the lower
        for x in range(im.w):
            blend(im, x, h, (20, 16, 12), 0.7)
            blend(im, x, h + 1, (20, 16, 12), 0.4)
    im.noise(3, seed)
    if now:
        aged(im, seed + 1, 1 + n)
    return im


PORTERS_WOOD = (150, 112, 70)                                    # the cellar's crates (gfx_return_hill.crate_side's)
TALL = {"P": ("1110", "1001", "1001", "1110", "1000", "1000", "1000"), "O": ("0110", "1001", "1001", "1001", "1001", "1001", "0110"),
        "R": ("1110", "1001", "1001", "1110", "1010", "1001", "1001"), "T": ("111", "010", "010", "010", "010", "010", "010"),
        "E": ("1111", "1000", "1000", "1110", "1000", "1000", "1111"), "S": ("0111", "1000", "1000", "0110", "0001", "0001", "1110")}
NARROW = {"P": ("110", "101", "101", "110", "100", "100", "100"), "O": ("111", "101", "101", "101", "101", "101", "111"),
          "R": ("110", "101", "101", "110", "101", "101", "101"), "T": ("111", "010", "010", "010", "010", "010", "010"),
          "E": ("111", "100", "100", "110", "100", "100", "111"), "S": ("111", "100", "100", "111", "001", "001", "111")}


def porters_crate(w, seed):
    """THEN a side of one of the cellar's crates, w by 48: PORTERS whole between its corner posts and its arrows under it; a
    side too narrow for the word has a brace and no print."""
    im = Img(2 * w, 96, PORTERS_WOOD)
    r = random.Random(seed)
    crate_tier(im, r, 0, 96, False, "", True, PORTERS_WOOD)
    if w < 40:
        bat = shade(PORTERS_WOOD, 0.86)
        for x in range(9, im.w - 9):                             # the brace, from post to post
            y = 9 + (x - 9) * 66 // (im.w - 18)
            for k in range(13):
                im.set(x, y + k, shade(bat, 1.2 if k == 0 else 0.55 if k == 12 else 0.97 + 0.05 * math.sin(k * 2.1 + x / 9)))
        for x in (12, im.w - 15):
            nail(im, x, 14 + (x - 9) * 66 // (im.w - 18), False)
    else:
        face = TALL if w >= 48 else NARROW
        x = (im.w - sum(2 * len(face[ch][0]) + 2 for ch in "PORTERS") + 2) // 2
        for ch in "PORTERS":
            for j, row in enumerate(face[ch]):
                for i, on in enumerate(row):
                    if on == "1":
                        im.rect(x + 2 * i, 30 + 2 * j, x + 2 * i + 2, 32 + 2 * j, STENCIL)
            x += 2 * len(face[ch][0]) + 2
        for x in (im.w // 2 - 14, im.w // 2 + 14):
            arrow(im, x, 56, STENCIL)
    im.noise(3, seed)
    return im


def sunk_crate(w, h, seed):
    """NOW the same side sunk to a heap, w by h: its boards sprung from the posts, sagged and broken through, the dark behind
    them, a rail hanging, grey and green with rot."""
    im = Img(2 * w, 2 * h, (26, 22, 18))
    r = random.Random(seed)
    wood = (100, 87, 67)

    def plank(x1, x2, y1, y2, t, c):
        """A board from (x1, y1) to (x2, y2), t thick, its ends splintered."""
        for i in range(t):
            a, b = x1 - r.randrange(0, 5), x2 + r.randrange(0, 5)
            for x in range(a, b):
                y = y1 + (y2 - y1) * (x - x1) / max(1, x2 - x1) + i
                k = 1.24 if i == 0 else 0.5 if i == t - 1 else 0.9 + 0.12 * math.sin(x / 11 + i * 1.7) + r.uniform(-0.05, 0.05)
                im.set(x, int(y), shade(c, k))
    n = max(3, round(2 * h / 13))
    for k in range(n):
        y = 2 * h * k // n + r.randrange(1, 4)
        c = shade(wood, r.uniform(0.72, 1.05))
        t = 2 * h // n - r.randrange(1, 4)
        tilt = r.randrange(-5, 6)
        if r.random() < 0.55:                                    # broken through, its two halves hanging to the break
            x = r.randrange(im.w // 4, 3 * im.w // 4)
            g = r.randrange(5, 12)
            plank(0, x - g, y, y + abs(tilt), t, c)
            plank(x + g, im.w, y + abs(tilt), y, t, shade(c, 0.93))
        else:
            plank(0, im.w, y, y + tilt, t, c)
    plank(0, im.w * 5 // 8, 3, 11, 8, shade(wood, 0.84))         # the top rail, off at one end
    for x, lean in ((2, 4), (im.w - 11, -5)):                    # the posts, leaning in
        for y in range(2 * h):
            xx = x + int(lean * (1 - y / (2 * h)))
            for i in range(9):
                im.set(xx + i, y, shade(wood, (1.12 if i == 0 else 0.5 if i == 8 else 0.86) * r.uniform(0.95, 1.05)))
        for y in (8, 2 * h - 10):
            nail(im, x + 3, y, True)
            blend(im, x + 4, y + 2, (92, 54, 34), 0.6)
            blend(im, x + 4, y + 3, (92, 54, 34), 0.4)
    for _ in range(im.w * h // 14):                              # mould, thicker to the foot
        x, y = r.randrange(im.w), int(2 * h * r.random() ** 0.6)
        blend(im, x, min(y, 2 * h - 1), (62, 80, 48), r.uniform(0.3, 0.75))
    for x in range(im.w):
        for k in range(r.randrange(3, 11)):
            blend(im, x, im.h - 1 - k, (50, 62, 38), 0.55 * (1 - k / 11))
    im.noise(3, seed)
    return im


def parcel(im, r, x1, y1, x2, y2, label):
    """One parcel in brown paper: its paper's folds, string both ways with a knot, an address label, a stamp."""
    c = shade((164, 128, 84), r.uniform(0.86, 1.1))
    for y in range(y1, y2):
        for x in range(x1, x2):
            im.set(x, y, shade(c, r.uniform(0.96, 1.03) - 0.10 * (y - y1) / (y2 - y1)))
    im.rect(x1, y1, x2, y1 + 1, shade(c, 1.22))
    im.rect(x1, y1, x1 + 1, y2, shade(c, 1.1))
    im.rect(x2 - 1, y1, x2, y2, shade(c, 0.6))
    im.rect(x1, y2 - 1, x2, y2, shade(c, 0.55))
    for k in range(5):                                           # the folded flap's crease
        im.set(x1 + 2 + k, y1 + 2 + k, shade(c, 0.8))
        im.set(x2 - 3 - k, y1 + 2 + k, shade(c, 0.8))
    sx, sy = (x1 + x2) // 2 + r.randrange(-3, 4), (y1 + y2) // 2 + r.randrange(-2, 3)
    for y in range(y1, y2):
        im.set(sx, y, (222, 212, 180))
        im.set(sx + 1, y, shade(c, 0.7))
    for x in range(x1, x2):
        im.set(x, sy, (222, 212, 180))
        im.set(x, sy + 1, shade(c, 0.7))
    im.rect(sx - 1, sy - 1, sx + 3, sy + 3, (232, 222, 190))
    im.set(sx - 2, sy + 3, (222, 212, 180))
    im.set(sx + 3, sy + 3, (222, 212, 180))
    if label:
        lx, ly = sx + 4, sy + 4
        if lx + 13 < x2 - 1 and ly + 8 < y2 - 1:
            im.rect(lx, ly, lx + 13, ly + 8, (236, 232, 216))
            for k, n in enumerate((8, 10, 6)):
                im.rect(lx + 1, ly + 1 + 2 * k, lx + 1 + n, ly + 2 + 2 * k, (90, 86, 100))
            im.rect(lx + 10, ly + 1, lx + 12, ly + 3, (180, 60, 50))


def parcels(w, h, rows, seed):
    im = Img(2 * w, 2 * h, (90, 70, 46))
    r = random.Random(seed)
    for x1, y1, x2, label in rows:
        parcel(im, r, x1, y1, x2, 2 * h, label)
        for y in range(y1 + 2, 2 * h):                           # its shadow on the one behind
            blend(im, x2, y, (30, 22, 14), 0.5)
    return im


def pulp(w, h, seed):
    """NOW the parcels: paper gone to a grey pulp in layers, string, a corner of a label, weeds."""
    im = Img(2 * w, 2 * h, (96, 88, 74))
    r = random.Random(seed)
    for y in range(0, im.h, 3):
        c = shade((122, 112, 94), r.uniform(0.7, 1.08))
        x = 0
        while x < im.w:
            n = r.randrange(8, 26)
            im.rect(x, y + r.choice((0, 0, 1)), min(im.w, x + n), y + 3, shade(c, r.uniform(0.85, 1.1)))
            x += n
            im.rect(x, y, x + 1, y + 3, (48, 44, 36))
        im.rect(0, y + 2, im.w, y + 3, shade(c, 0.62))
    for x in range(im.w):                                        # its head sagged, not a ruled line
        for k in range(int(2 + 2 * math.sin(x / 7.0) + 2 * math.sin(x / 3.1 + 1))):
            im.set(x, k, (54, 50, 42))
    for _ in range(3):
        x, y = r.randrange(4, im.w - 14), r.randrange(5, im.h - 10)
        im.rect(x, y, x + 9, y + 5, (176, 170, 150))
        im.rect(x + 1, y + 2, x + 6, y + 3, (120, 116, 112))
    for _ in range(w // 2):
        x = r.randrange(im.w)
        for k in range(r.randrange(3, 10)):
            im.set(x + k // 4, im.h - 1 - k, shade((86, 124, 56), r.uniform(0.7, 1.1)))
    im.noise(4, seed)
    return im


def wheel(im, cx, cy, r0, now):
    """A cast wheel with a rubber tyre, face on."""
    for y in range(max(0, int(cy - r0)), min(im.h, int(cy + r0) + 1)):
        for x in range(int(cx - r0), int(cx + r0) + 1):
            dx, dy = x - cx, y - cy
            d = math.hypot(dx, dy)
            if d > r0:
                continue
            lit = 1.0 - 0.35 * (dx + dy) / (2 * r0)
            if d > r0 - 5:                                       # the tyre
                im.set(x, y, shade((44, 43, 44), lit * (1.3 if d < r0 - 4 else 1.0)) if not now else shade((66, 58, 50), lit))
            elif d > r0 - 8:                                     # the rim
                im.set(x, y, shade((122, 124, 126) if not now else (112, 66, 42), lit))
            elif d < 5:                                          # the hub and its nut
                im.set(x, y, shade((150, 60, 48) if not now else (104, 62, 42), lit * (1.25 if d < 2 else 1.0)))
            else:
                a = (math.degrees(math.atan2(dy, dx)) + 360) % 60
                spoke = abs(a - 30) * math.pi / 180 * d < 2.0
                im.set(x, y, shade((150, 60, 48) if not now else (108, 64, 42), lit) if spoke else (24, 24, 25))


def barrow_side(w, h, now, end):
    """The porters' barrow's side (one wheel, whole, its leg under the handles) or its end (`end`: the tailboard, the two
    tyres edge on, the axle)."""
    im = Img(2 * w, 2 * h, (30, 30, 31))
    r = random.Random(2951 + end)
    paint = GREEN_P if not now else (96, 84, 62)
    tray = 2 * h - 24 if not now else 2 * h - 12                 # the tray's foot (NOW sunk on its rims)
    for y in range(tray, 2 * h):                                 # under it: the ground's dusk, not a hole
        for x in range(2 * w):
            im.set(x, y, shade((46, 46, 49), 1.1 - 0.35 * (1 - (y - tray) / (2 * h - tray))))
    n = 3
    for k in range(n):                                           # boards, painted
        board(im, r, 0, tray * k // n, 2 * w, tray * (k + 1) // n, paint)
    im.rect(0, 0, 2 * w, 3, shade(paint, 1.35))
    for x in ((0, 2 * w // 3, 4 * w // 3, 2 * w - 7) if not end else (0, 2 * w - 7)):      # iron straps with bolts
        im.rect(x, 0, x + 7, tray, shade(IRON, 1.5))
        im.rect(x, 0, x + 1, tray, shade(IRON, 2.2))
        im.rect(x + 6, 0, x + 7, tray, shade(IRON, 0.8))
        for y in (6, tray - 8):
            im.rect(x + 2, y, x + 5, y + 3, (140, 140, 144))
    im.rect(0, tray - 3, 2 * w, tray + 2, shade(IRON, 1.6))      # the frame's angle iron
    im.rect(0, tray - 3, 2 * w, tray - 2, shade(IRON, 2.4))
    if end:
        im.rect(w - 16, 6, w + 16, tray - 8, (206, 200, 178))    # its number's plate
        im.frame(w - 16, 6, w + 16, tray - 8, STENCIL, 1)
        if tray > 30:
            text(im, "07", w - 11, 13, STENCIL, 2)
        else:
            text(im, "07", w - 5, tray // 2 - 3, STENCIL, 1)
        im.rect(6, 2 * h - 12, 2 * w - 6, 2 * h - 9, shade(IRON, 1.3))
        for x in (6, 2 * w - 16):                                # the tyres, edge on
            y1 = 2 * h - 24 if not now else 2 * h - 14
            im.rect(x, y1, x + 10, 2 * h, (46, 45, 46))
            for y in range(y1, 2 * h, 3):
                im.rect(x + 1, y, x + 9, y + 1, (66, 65, 66))
            im.rect(x, y1, x + 1, 2 * h, (74, 73, 74))
    else:
        wheel(im, 42, 2 * h - 19 if not now else 2 * h - 8, 19, now)
        im.rect(104, tray, 110, 2 * h, shade(IRON, 1.6))         # the leg
        im.rect(104, tray, 105, 2 * h, shade(IRON, 2.4))
        im.rect(100, 2 * h - 3, 114, 2 * h, shade(IRON, 1.3))
    if now:
        rust(im, 2953 + end, 0.28)
    else:
        for _ in range(16):                                      # paint knocked off
            x, y = r.randrange(2 * w), r.randrange(tray)
            im.rect(x, y, x + r.randrange(1, 4), y + 1, (150, 130, 96))
    im.noise(2, 2955)
    return im


def pallet(w, now):
    """A pallet's side: three blocks between the deck boards and the foot boards, the dark between them."""
    im = Img(2 * w, 16, (26, 24, 22))
    r = random.Random(2957 + w)
    c = shade(PINE, 0.92)
    board(im, r, 0, 0, 2 * w, 5, c)
    board(im, r, 0, 12, 2 * w, 16, shade(c, 0.9))
    for x in (0, w - 8, 2 * w - 16):
        board(im, r, x, 5, x + 16, 12, shade(c, 0.85), "y")
        nail(im, x + 7, 1, now)
    if now:
        aged(im, 2959, 0)
    im.noise(3, 2960)
    return im


def round_light(u):
    """The light on a round body along its face, 0 at the label (north, into the lane)."""
    d = (u - LABEL_U + ROUND_W / 2) % ROUND_W - ROUND_W / 2
    return 0.8 + 0.3 * math.cos(d / ROUND_W * 2 * math.pi)


def drum(now):
    """An oil drum all round, 52 high: chimes at head and foot, two rolled hoops, paint, one label."""
    im = Img(2 * ROUND_W, 104, (0, 0, 0))
    c = (44, 78, 134) if not now else (104, 74, 54)
    r = random.Random(2961)
    prof = {}                                                    # the hoops' roundness, by row
    for y0 in (0, 98):
        for k, f in enumerate((1.25, 1.1, 0.9, 0.7, 0.55, 0.8)):
            prof[y0 + k] = f
    for y0 in (32, 66):
        for k, f in enumerate((0.8, 1.15, 1.35, 1.2, 1.0, 0.75, 0.55, 0.85)):
            prof[y0 + k] = f
    for y in range(104):
        for x in range(im.w):
            im.set(x, y, shade(c, round_light(x / 2) * prof.get(y, 1.0) * r.uniform(0.97, 1.03)))
    lx = int(2 * LABEL_U)
    if not now:
        for y in range(41, 65):                                  # the label: a yellow band with the word, its edge
            for x in range(lx - 28, lx + 28):
                edge = y in (41, 42, 63, 64) or x in (lx - 28, lx - 27, lx + 26, lx + 27)
                im.set(x, y, (40, 40, 44) if edge else shade((228, 196, 66), r.uniform(0.96, 1.03)))
        text(im, "OIL", lx - 17, 47, (36, 34, 36), 2)
        for x0 in (lx + 64, lx - 72):                            # oil run down from the bung
            for y in range(5, 5 + r.randrange(30, 70)):
                for dx in range(3):
                    blend(im, (x0 + dx + (y // 17)) % im.w, y, (26, 24, 26), 0.55)
        for _ in range(30):
            x, y = r.randrange(im.w), r.randrange(6, 98)
            for k in range(r.randrange(2, 9)):
                im.set((x + k) % im.w, y + k // 3, (134, 140, 150))
    else:
        for y in range(42, 64):
            for x in range(lx - 27, lx + 27):
                blend(im, x, y, (170, 150, 96), 0.35)
        for _ in range(14):                                      # what is left of the paint
            x, y = r.randrange(im.w), r.randrange(6, 90)
            for _ in range(50):
                blend(im, (x + r.randrange(-9, 10)) % im.w, y + r.randrange(-6, 7), (62, 84, 118), 0.6)
        rust(im, 2963, 0.55)
        for x0 in (30, lx + 20):                                 # rusted through
            for k in range(60):
                im.set((x0 + r.randrange(-6, 7)) % im.w, 80 + r.randrange(-5, 6), (22, 16, 14))
    return im


def bin_side(now):
    """A galvanised dustbin all round, 58 high: the lid's rim, ribs down it, two handles, the depot's number."""
    im = Img(2 * ROUND_W, 116, (0, 0, 0))
    c = (158, 162, 166) if not now else (118, 112, 102)
    r = random.Random(2965)
    for y in range(116):
        for x in range(im.w):
            rib = (1.12, 1.05, 1.0, 1.0, 0.97, 0.94, 0.9, 0.84, 0.9, 1.0)[x % 10] if 14 <= y < 106 else 1.0
            f = round_light(x / 2) * rib * r.uniform(0.97, 1.03)
            if y < 12:                                           # the lid
                f *= (1.3, 1.2, 1.1, 1.05, 1.0, 1.0, 0.98, 0.95, 0.9, 0.8, 0.5, 0.35)[y]
            elif y in (12, 13):
                f *= 0.6
            elif y >= 106:                                       # the foot's hoop
                f *= (1.2, 1.1, 1.0, 0.95, 0.9, 0.85, 0.8, 0.75, 0.7, 0.6)[y - 106]
            im.set(x, y, shade(c, f))
    lx = int(2 * LABEL_U)
    for x0 in ((lx + 55) % im.w, (lx - 55) % im.w):              # the handles, one each side
        for x in range(-12, 13):
            y = 30 + int(8 * math.sqrt(max(0, 1 - (x / 12) ** 2)))
            for d in range(3):
                im.set((x0 + x) % im.w, y + d, shade((92, 96, 100) if not now else (110, 70, 48), 1.2 - 0.3 * d))
        for x in (-13, 11):
            im.rect(x0 + x, 26, x0 + x + 3, 34, (120, 124, 128) if not now else (110, 74, 52))
    ink = (56, 60, 66) if not now else (92, 88, 82)
    text(im, "DEPOT", lx - 29, 50, ink, 2)
    if now:
        rust(im, 2967, 0.22)
        for x in range(im.w):
            n = r.randrange(10, 34)
            for k in range(n):
                blend(im, x, 115 - k, (112, 62, 36), 0.7 * (1 - k / n))
    return im


def handle():
    im = Img(128, 16, (176, 144, 98))
    r = random.Random(2969)
    board(im, r, 0, 0, 128, 16, (176, 144, 98))
    im.rect(0, 0, 128, 3, (206, 176, 128))
    im.rect(0, 12, 128, 16, (118, 92, 60))
    return im


# --- the ruin's rubble ------------------------------------------------------------------------------------------------
DUST = (132, 126, 112)


def brick_lump(im, r, cx, cy, w, h, slope, dark):
    """A lump of the lime-brick wall (w by h) tilted: bricks 24 by 11 in bond, its broken edge ragged, lit from above,
    its shadow under it."""
    a = math.atan(slope)
    ca, sa = math.cos(a), math.sin(a)
    ragged = [r.uniform(0.72, 1.0) for _ in range(9)]
    tone = {}
    off = r.randrange(24)
    done = set()
    for y in range(int(cy - w), int(cy + w) + 1):
        for x in range(int(cx - w), int(cx + w) + 1):
            dx, dy = x - cx, y - cy
            u, v = dx * ca + dy * sa, -dx * sa + dy * ca
            k = ragged[int((math.atan2(v, u) + math.pi) / (2 * math.pi) * 8.99)]
            if abs(u) > w / 2 * k or abs(v) > h / 2 * (0.6 + 0.4 * k):
                continue
            row = int((v + 200) // 11)
            uu = u + 240 + off + (12 if row % 2 else 0)
            col = int(uu // 24)
            joint = uu % 24 < 2 or (v + 200) % 11 < 2
            t = tone.setdefault((row, col), r.uniform(0.84, 1.08))
            c = shade((150, 142, 126), dark * 0.85) if joint else shade(LIME, dark * t * r.uniform(0.96, 1.03))
            if not joint and (v + 200) % 11 < 3:
                c = shade(c, 1.12)
            if 0 <= y < im.h:
                im.set(x % im.w, y, c)
                done.add((x, y))
    for x, y in done:                                            # its edges: lit above, dark under it
        if (x, y - 1) not in done:
            blend(im, x % im.w, y, (240, 236, 224), 0.35)
        if (x, y + 1) not in done:
            blend(im, x % im.w, y, (30, 28, 24), 0.5)
            for k in (1, 2, 3):
                if (x, y + k) not in done:
                    blend(im, x % im.w, y + k, (22, 20, 18), 0.6 - 0.15 * k)


def chips(im, r, n, y1=0, y2=None):
    """Half bricks and chips in the dust, each with its lit edge and its shadow."""
    y2 = y2 or im.h
    for _ in range(n):
        x, y, w, h = r.randrange(im.w), r.randrange(y1, y2), r.choice((4, 5, 7, 10)), r.choice((3, 4, 5, 6))
        c = shade(LIME, r.uniform(0.55, 0.95))
        if r.random() < 0.08:
            c = shade((160, 104, 78), r.uniform(0.7, 1.0))       # an old red one from the chimney
        lean = r.choice((-1, 0, 1))
        for yy in range(h):
            for xx in range(w):
                if (xx, yy) in ((0, 0), (w - 1, h - 1)):
                    continue
                if y + yy < im.h:
                    im.set((x + xx + lean * yy // 2) % im.w, y + yy, shade(c, 1.18 if yy == 0 else 0.8 if yy == h - 1 else 1))
        for xx in range(w):
            blend(im, (x + xx + lean * h // 2) % im.w, y + h, (24, 22, 20), 0.6)


def dust(im, r):
    for y in range(im.h):
        for x in range(im.w):
            im.px[y * im.w + x][:3] = shade(mix(DUST, (92, 84, 70), r.uniform(0.0, 0.7)), r.uniform(0.68, 0.95))


def rubble_side(seed):
    im = Img(128, 128, DUST)
    r = random.Random(seed)
    dust(im, r)
    chips(im, r, 60)
    spots = [(x, y) for y in (12, 38, 66, 94, 120) for x in range(8, 128, 34)]
    r.shuffle(spots)
    for x, y in spots:
        if r.random() < 0.9:
            brick_lump(im, r, x + r.randrange(-9, 10), y + r.randrange(-7, 8), r.randrange(26, 50), r.randrange(15, 32),
                       r.uniform(-0.75, 0.75), r.uniform(0.6, 0.95))
    chips(im, r, 26)
    return im


def lath(im, r, x, y, n, slope, w, c):
    for k in range(n):
        yy = int(y + slope * k)
        for d in range(w):
            if 0 <= yy + d < im.h:
                im.set((x + k) % im.w, yy + d, shade(c, 1.2 if d == 0 else 0.7 if d == w - 1 else 1.0))
        blend(im, (x + k) % im.w, yy + w, (20, 18, 16), 0.6)


def rubble_dust():
    im = Img(128, 128, DUST)
    r = random.Random(2977)
    dust(im, r)
    chips(im, r, 110)
    for _ in range(5):
        brick_lump(im, r, r.randrange(128), r.randrange(6, 120), r.randrange(16, 28), 13, r.uniform(-0.6, 0.6), r.uniform(0.6, 0.85))
    for _ in range(16):                                          # laths and splinters of the roof
        c = shade(r.choice(((112, 90, 64), (96, 84, 70), (128, 104, 72))), r.uniform(0.7, 1.0))
        lath(im, r, r.randrange(128), r.randrange(2, 120), r.randrange(18, 52), r.uniform(-0.8, 0.8), r.choice((2, 3, 4)), c)
    chips(im, r, 30)
    return im


def rubble_top(weeds):
    im = Img(64, 64, DUST)
    r = random.Random(2979 + weeds)
    dust(im, r)
    for p in im.px:
        p[:3] = shade(p[:3], 1.12)
    for _ in range(46):
        x, y, w, h = r.randrange(64), r.randrange(64), r.choice((3, 4, 6, 9)), r.choice((2, 3, 4))
        c = shade(LIME, r.uniform(0.6, 1.0))
        for yy in range(h):
            for xx in range(w):
                im.set((x + xx) % 64, (y + yy) % 64, shade(c, 1.12 if yy == 0 else 0.75 if yy == h - 1 else 1))
        for xx in range(w):
            blend(im, (x + xx) % 64, (y + h) % 64, (30, 28, 24), 0.5)
    for _ in range(4):
        x, y, s = r.randrange(64), r.randrange(64), r.uniform(-1, 1)
        for k in range(r.randrange(12, 26)):
            for d in (0, 1):
                im.set((x + k) % 64, (int(y + s * k) + d) % 64, (118, 96, 66) if d == 0 else (70, 58, 42))
    for _ in range(46 if weeds else 5):
        cx, cy = r.randrange(64), r.randrange(64)
        for _ in range(r.randrange(4, 8)):
            dx, dy = r.choice(((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)))
            for j in range(1, r.randrange(2, 5)):
                im.set((cx + dx * j) % 64, (cy + dy * j) % 64, shade((86, 126, 56), r.uniform(0.7, 1.2)))
    return im


def timber(w, h, seed):
    """Old sawn timber: grey-brown, long grain, checks along it, a nail hole here and there."""
    im = Img(w, h, (0, 0, 0))
    r = random.Random(seed)
    tone = [r.uniform(0.86, 1.1) for _ in range(h)]
    for y in range(h):
        for x in range(w):
            wave = tone[int(y + 1.6 * math.sin(2 * math.pi * x / w + y * 0.3)) % h]
            im.set(x, y, shade((124, 106, 84), wave * r.uniform(0.94, 1.05)))
    for _ in range(w * h // 420):
        x, y = r.randrange(w), r.randrange(h)
        for k in range(r.randrange(8, 30)):
            blend(im, (x + k) % w, y, (52, 44, 36), 0.6)
    for _ in range(w * h // 900):
        x, y = r.randrange(w), r.randrange(h)
        im.set(x, y, (44, 32, 26))
        blend(im, x, (y + 1) % h, (110, 64, 40), 0.6)
    return im


# --- the theatre's lamps ----------------------------------------------------------------------------------------------
GILT = (206, 164, 74)


def turned(im, cx, y1, y2, half, c):
    """A turned metal stem: light on its left, dark on its right."""
    for y in range(y1, y2):
        h = half(y) if callable(half) else half
        for x in range(-h, h + 1):
            im.set(cx + x, y, shade(c, 1.25 - 0.75 * (x + h) / (2 * h + 1)))
        im.set(cx - max(0, h - 1), y, shade(c, 1.5))


def silk(im, cx, y1, y2, top, foot, bow=0.0):
    """A lamp's silk shade, lit from inside: gathered folds, a gilt rim, a fringe."""
    for y in range(y1, y2):
        t = (y - y1) / (y2 - 1 - y1)
        half = top + (foot - top) * t + bow * math.sin(math.pi * t)
        for x in range(int(-half), int(half) + 1):
            u = x / half
            glow = 1.0 - 0.42 * abs(u) ** 2 - 0.22 * abs(t - 0.62)
            fold = 0.05 * math.cos(math.asin(max(-1, min(1, u))) * 15)
            im.set(cx + x, y, shade((255, 226, 164), min(1.0, max(0.45, glow + fold))))
    for y, h in ((y1, top), (y1 + 1, top), (y2 - 2, foot), (y2 - 1, foot)):
        for x in range(int(-h), int(h) + 1):
            im.set(cx + x, y, shade(GILT, 1.15 - 0.4 * abs(x) / max(1, h)))
    for x in range(int(-foot), int(foot) + 1):
        for k in range(5 if x % 2 else 3):
            im.set(cx + x, y2 + k, shade((226, 178, 96), 1.0 - 0.12 * k))


def standard_lamp():
    """AJ8MA0: a standard lamp, 74 high (148 rows): a gilt fluted column on a round stepped foot, a pleated silk shade."""
    im = Img(68, 148, CLEAR)
    cx = 34

    def column(y):
        for y0, y1, h in ((46, 50, 3), (50, 54, 2), (74, 78, 4), (78, 82, 3), (118, 122, 4), (122, 127, 5), (127, 131, 4)):
            if y0 <= y < y1:
                return h
        return 2
    turned(im, cx, 40, 133, column, GILT)
    for y in range(133, 148):                                    # the foot, wider down, in two steps
        h = 7 + (y - 133) if y < 139 else 15 + (y - 139) // 3 if y < 144 else 19
        for x in range(-h, h + 1):
            im.set(cx + x, y, shade(GILT, (1.2 if y in (133, 139, 144) else 0.95) - 0.55 * (x + h) / (2 * h + 1)))
    im.rect(cx - 1, 2, cx + 2, 8, GILT)                          # the finial
    im.rect(cx - 2, 3, cx + 3, 6, shade(GILT, 1.2))
    silk(im, cx, 8, 42, 14, 29, 2.0)
    return im


def wall_bracket():
    """AJ8MB0: a gilt wall bracket, 26 wide, 30 high: a back plate with a shell at its head, two scrolled arms, a candle
    lamp with a small silk shade on each."""
    im = Img(56, 62, CLEAR)
    cx = 28
    for y in range(20, 60):                                      # the back plate: an oval drawn out to a drop
        t = (y - 20) / 40
        h = int(6 * math.sin(math.pi * min(1, t * 1.25)) + 1) if t < 0.8 else max(0, int(4 * (1 - t) * 5))
        for x in range(-h, h + 1):
            im.set(cx + x, y, shade(GILT, 1.2 - 0.6 * (x + h) / (2 * h + 1)))
    for a in range(-75, 76, 25):                                 # the shell
        for k in range(4, 12):
            x, y = cx + k * math.sin(math.radians(a)), 24 - k * math.cos(math.radians(a))
            im.set(int(round(x)), int(round(y)), shade(GILT, 1.3 - 0.03 * k))
            im.set(int(round(x)) + 1, int(round(y)), shade(GILT, 0.75))
    for s in (-1, 1):                                            # the arms: down, out and up
        for k in range(60):
            t = k / 59
            x, y = cx + s * 17 * t, 42 + 9 * math.sin(math.pi * t) - 6 * t
            for d in (0, 1, 2):
                im.set(int(round(x)), int(round(y)) + d, shade(GILT, (1.3, 1.0, 0.6)[d]))
        px = cx + s * 17
        im.rect(px - 4, 34, px + 5, 37, GILT)                    # the drip pan
        im.rect(px - 4, 34, px + 5, 35, shade(GILT, 1.35))
        im.rect(px - 1, 24, px + 2, 34, (240, 232, 208))         # the candle
        silk(im, px, 9, 24, 5, 10)
    return im


def make(out):
    entries = []

    def two(name, im):
        scaled(out, name, im, entries, im.w // 2, im.h // 2, world=True)
    T, N = False, True
    two("AJ28M1T", crate(80, 64, T, ("DEPOT", "UP"), 2911))
    two("AJ28M1N", crate(80, 56, N, ("DEPOT", "UP"), 2911))
    two("AJ28M2T", crate(48, 64, T, ("DEPOT", "UP"), 2913))
    two("AJ28M2N", crate(48, 56, N, ("DEPOT", "UP"), 2913))
    two("AJ28M3T", crate(32, 32, T, ("DEPOT",), 2915))
    two("AJ28M4T", crate(48, 40, T, ("DEPOT",), 2917))
    two("AJ28M4N", crate(48, 40, N, ("DEPOT",), 2917))
    two("AJ28M5T", crate(32, 40, T, ("DEPOT",), 2919))
    two("AJ28M5N", crate(32, 40, N, ("DEPOT",), 2919))
    two("AJ28MAN", crate(32, 28, N, ("",), 2921))
    two("AJ28MBN", crate(48, 28, N, ("",), 2923))
    two("AJ28M6T", parcels(48, 24, [(0, 0, 50, 1), (50, 0, 96, 1), (6, 20, 36, 0), (60, 26, 88, 0)], 2925))
    two("AJ28M7T", parcels(40, 24, [(0, 0, 42, 1), (42, 0, 80, 1), (26, 24, 56, 0)], 2927))
    two("AJ28M6N", pulp(56, 16, 2929))
    two("AJ28M7N", pulp(40, 16, 2931))
    two("AJ28M8T", barrow_side(64, 32, T, 0))
    two("AJ28M8N", barrow_side(64, 20, N, 0))
    two("AJ28M9T", barrow_side(48, 32, T, 1))
    two("AJ28M9N", barrow_side(48, 20, N, 1))
    for w, k in ((72, "P"), (48, "Q")):
        two(f"AJ28M{k}T", pallet(w, T))
        two(f"AJ28M{k}N", pallet(w, N))
    two("AJ28MDT", drum(T))
    two("AJ28MDN", drum(N))
    two("AJ28MCT", bin_side(T))
    two("AJ28MCN", bin_side(N))
    two("AJ28MHT", handle())
    for k, w, h, seed in (("E", 48, 36, 2985), ("F", 32, 32, 2987), ("J", 40, 24, 2989), ("K", 32, 24, 2991), ("L", 40, 36, 2993)):
        two(f"AJ28M{k}T", porters_crate(w, seed))
        two(f"AJ28M{k}N", sunk_crate(w, h, seed))
    two("AJ28MRB", rubble_side(2973))
    two("AJ28MRC", rubble_side(2975))
    two("AJ28MRD", rubble_dust())
    beam = timber(128, 32, 2981)
    for x in range(128):                                         # its upper edge lit, its lower in shadow
        for y, f in ((0, 1.3), (1, 1.15), (29, 0.8), (30, 0.62), (31, 0.42)):
            beam.set(x, y, shade(beam.px[y * 128 + x][:3], f))
    two("AJ28MBM", beam)
    out["flats/AJ28MBF.png"] = timber(64, 64, 2983).png()
    dark = slats(64, 256, (146, 162, 178), seed=2280, rail=8)    # MAP22's AJ22GS (gfx_dayreturn), in the shadow of its hole
    for y in range(256):
        for x in range(64):
            dark.set(x, y, shade(dark.px[y * 64 + x][:3], 0.42))
    out["textures/AJ28MGS.png"] = dark.png()
    out["flats/AJ28MRT.png"] = rubble_top(0).png()
    out["flats/AJ28MRW.png"] = rubble_top(1).png()
    out["sprites/AJ8MA0.png"] = standard_lamp().png(grab=(34, 147))
    out["sprites/AJ8MB0.png"] = wall_bracket().png(grab=(28, 40))
    old = out.get("textures.txt", b"")
    old = old if isinstance(old, bytes) else old.encode()
    out["textures.txt"] = old + ("\n// MAP28, the walk's mends (tools/gfx_return_mends.py): the back lane's goods and the "
                                 "ruin's rubble, twice the size\n" + "".join(entries)).encode()
