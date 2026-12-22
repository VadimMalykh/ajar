"""The photograph at the lodge (PLAN.md, "The photograph at the lodge: the design" and "..., as built"): one picture,
in MAP11's lobby (AJIPH<look>, gfx_institute.photo_notice) and in MAP24's lobby THEN and NOW (sprite AJPH: A the
bare print THEN, B the print ringed in red with the card NOT STAFF. WHO? under it, NOW), and the plate camera that
took it, BEFORE in MAP24's yard B (sprite AJCM: its pieces, hanging.zs AjarCamera24; P the bulb's flare).

The print is the engine's own view (assets/photo/pierD.png: MAP24 BEFORE from the camera's lens to pier D, GREEN just
hung, the title scene's marine beside it at the mouth; map24.zs MODE=9, the view "the photograph's source", cropped
to 4:3 and reduced to 184 x 136), turned here into an old print: grey, gone yellow, grain, a paper margin. Everything
is drawn at twice the size (one pixel half a map unit) and shown at half: the print 48 x 36 on the wall, the card
58 x 26 under it; the whole notice 64 wide, from z 18 to z 92 (NOTICE_FOOT, NOTICE_TOP), on any wall at the height
where it hangs.
"""
import math
import os
import random

from gfx import Img, unpng

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(ROOT, "assets", "photo", "pierD.png")

NOTICE_W, NOTICE_H = 128, 148           # the notice at twice the size: 64 x 74
NOTICE_FOOT, NOTICE_TOP = 18, 92        # its foot and its top over the floor
PRINT = (16, 8, 96, 72)                 # the print in the notice: x, y, w, h (48 x 36 on the wall, z 52..88)
MARGIN = 2                              # the print's paper margin
CARD = (6, 88, 116, 52)                 # the card: x, y, w, h (58 x 26 on the wall, z 22..48)
RING = (60.5, 36.5, 14.0, 19.0)         # the ring round the figure, in the picture inside the margin: cx, cy, rx, ry

PENCIL = (176, 30, 28)                  # red grease pencil
PAPER = (224, 212, 176)                 # the print's margin, gone yellow
CARD_PAPER = (214, 198, 154)            # a manila card
DARK, LIGHT = (38, 30, 22), (232, 218, 178)     # the print's darkest and lightest: brown-black, cream


def _mix(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def _over(im, x, y, c, a):
    """c laid over the pixel (x, y) at opacity a (0..1); an empty pixel takes c at a."""
    if not (0 <= x < im.w and 0 <= y < im.h) or a <= 0:
        return
    p = im.px[y * im.w + x]
    pa = p[3] / 255
    na = a + pa * (1 - a)
    if na <= 0:
        return
    for i in range(3):
        p[i] = int(round((c[i] * a + p[i] * pa * (1 - a)) / na))
    p[3] = int(round(na * 255))


def photograph(source=SOURCE, size=PRINT[2:], seed=2412, plate=(0.08, 0.6, 0.32)):
    """The print, 96 x 72 (48 x 36 on the wall): the engine's view grey, gone yellow, grained, in a paper margin. (Another
    source, twice the size less its margins, for another print: gfx_eve27 n_site_photo.)"""
    with open(source, "rb") as f:
        src = unpng(f.read())
    w, h = size[0] - 2 * MARGIN, size[1] - 2 * MARGIN
    assert (src.w, src.h) == (2 * w, 2 * h), (src.w, src.h)
    rnd = random.Random(seed)
    im = Img(size[0], size[1], PAPER)
    lum = []
    for y in range(h):
        for x in range(w):
            s = 0.0
            for dy in (0, 1):
                for dx in (0, 1):
                    r, g, b, _ = src.px[(2 * y + dy) * src.w + 2 * x + dx]
                    s += plate[0] * r + plate[1] * g + plate[2] * b                 # an old plate: blind to red
            lum.append(s / 4 / 255)
    lo, hi = sorted(lum)[len(lum) // 50], sorted(lum)[-len(lum) // 50]
    for y in range(h):
        for x in range(w):
            v = (lum[y * w + x] - lo) / max(hi - lo, 1e-6)
            v = min(1.0, max(0.0, v))
            v = v * v * (3 - 2 * v) * 0.55 + v * 0.45                    # a soft S: an old print's contrast
            u, t = (x + 0.5) / w - 0.5, (y + 0.5) / h - 0.5
            v *= 1 - 0.55 * (u * u + t * t) ** 1.2                      # the corners darker
            v = 0.07 + 0.86 * v + rnd.uniform(-0.05, 0.05)               # its grain
            c = _mix(DARK, LIGHT, min(1.0, max(0.0, v)))
            im.px[(y + MARGIN) * im.w + x + MARGIN] = list(c) + [255]
    for _ in range(14):                                                  # specks and a scratch or two
        x, y = rnd.randrange(MARGIN, im.w - MARGIN), rnd.randrange(MARGIN, im.h - MARGIN)
        _over(im, x, y, LIGHT if rnd.random() < 0.6 else DARK, 0.7)
    for k in range(2):
        x0, y0 = rnd.randrange(10, im.w - 10), rnd.randrange(4, 20)
        for i in range(rnd.randrange(12, 26)):
            _over(im, x0 + i // 5, y0 + i, LIGHT, 0.35)
    for x in range(im.w):                                               # the margin's worn edge
        for y in (0, im.h - 1):
            if rnd.random() < 0.3:
                _over(im, x, y, (170, 156, 120), 0.6)
    return im


def _stamp(mask, x, y, r):
    """A round brush of radius r at (x, y) into the coverage mask (dict (x, y) -> 0..1)."""
    for yy in range(int(math.floor(y - r - 1)), int(math.ceil(y + r + 1)) + 1):
        for xx in range(int(math.floor(x - r - 1)), int(math.ceil(x + r + 1)) + 1):
            d = math.hypot(xx + 0.5 - x, yy + 0.5 - y)
            c = min(1.0, max(0.0, r + 0.5 - d))
            if c > mask.get((xx, yy), 0):
                mask[(xx, yy)] = c


def _stroke(mask, pts, r):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / 0.3))
        for i in range(n + 1):
            _stamp(mask, x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, r)


def _ink(im, mask, colour, seed):
    """The mask laid on in grease pencil: waxy, its cover broken here and there."""
    rnd = random.Random(seed)
    for (x, y), c in sorted(mask.items()):
        _over(im, x, y, colour, c * rnd.uniform(0.78, 1.0))


# the hand: each letter strokes in a box 1 wide and 1 high (y down); its width in the box's height
def _ellipse(cx, cy, rx, ry, a0=0.0, a1=2 * math.pi, n=24):
    return [(cx + rx * math.cos(a0 + (a1 - a0) * k / n), cy + ry * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]


HAND = {
    "N": (0.72, [[(0, 1), (0, 0), (1, 1), (1, 0)]]),
    "O": (0.78, [_ellipse(0.5, 0.5, 0.5, 0.5, -1.7, 4.75)]),
    "T": (0.74, [[(0, 0.02), (1, 0)], [(0.5, 0.01), (0.47, 1)]]),
    "S": (0.62, [[(0.95, 0.14), (0.7, 0.0), (0.3, 0.0), (0.04, 0.18), (0.12, 0.42), (0.5, 0.5), (0.88, 0.6), (0.98, 0.82),
                  (0.72, 1.0), (0.28, 1.0), (0.02, 0.86)]]),
    "A": (0.76, [[(0, 1), (0.5, 0), (1, 1)], [(0.2, 0.62), (0.8, 0.6)]]),
    "F": (0.6, [[(0, 1), (0, 0), (1, 0.02)], [(0, 0.48), (0.75, 0.47)]]),
    ".": (0.18, [[(0.5, 0.9), (0.55, 1.0)]]),
    "W": (1.0, [[(0, 0), (0.22, 1), (0.5, 0.32), (0.78, 1), (1, 0)]]),
    "H": (0.72, [[(0, 0), (0, 1)], [(1, 0), (1, 1)], [(0, 0.5), (1, 0.48)]]),
    "?": (0.6, [[(0.02, 0.24), (0.2, 0.03), (0.55, 0.0), (0.92, 0.14), (0.92, 0.36), (0.5, 0.56), (0.5, 0.74)],
                [(0.48, 0.94), (0.52, 1.0)]]),
    " ": (0.42, []),
}


def write(mask, s, x, y, h, rnd, r=1.25, slant=0.12, gap=0.2):
    """s in the hand, its letters h high, from (x, y) (top left); returns the x it ends at."""
    for ch in s:
        w, strokes = HAND[ch]
        dy = rnd.uniform(-0.04, 0.04) * h
        for st in strokes:
            pts = []
            for (u, v) in st:
                u += rnd.uniform(-0.035, 0.035)
                v += rnd.uniform(-0.03, 0.03)
                pts.append((x + u * w * h + (1 - v) * slant * h, y + dy + v * h))
            _stroke(mask, pts, r)
        x += (w + gap) * h
    return x


def _width(s, h, gap=0.2):
    return sum((HAND[ch][0] + gap) * h for ch in s) - gap * h


def _pin(im, x, y, seed):
    """A drawing pin's head: brass, its shine up and left, a touch of shadow down and right."""
    for yy in range(y - 4, y + 6):
        for xx in range(x - 4, x + 6):
            d = math.hypot(xx - x - 1, yy - y - 1.2)
            if d < 3.4:
                _over(im, xx, yy, (40, 32, 24), 0.35 * min(1, 3.4 - d))
    for yy in range(y - 4, y + 5):
        for xx in range(x - 4, x + 5):
            d = math.hypot(xx - x, yy - y)
            if d < 3.3:
                t = min(1.0, max(0.0, (xx - x + yy - y) / 6 + 0.5))
                _over(im, xx, yy, _mix((236, 210, 120), (120, 88, 36), t), min(1.0, 3.3 - d))
    _over(im, x - 1, y - 1, (255, 246, 200), 0.9)


def notice(marked):
    """The notice, 128 x 148 on an empty ground (64 x 74 on the wall, its foot at NOTICE_FOOT): the print pinned at
    its top corners; `marked` (MAP11, MAP24 NOW) the figure ringed in red grease pencil and the card under it."""
    im = Img(NOTICE_W, NOTICE_H, (0, 0, 0, 0))
    px, py, pw, ph = PRINT
    for y in range(py + 2, py + ph + 2):                                 # its shadow on the wall
        for x in range(px + 2, px + pw + 2):
            _over(im, x, y, (20, 16, 12), 0.38)
    pr = photograph()
    for y in range(ph):
        for x in range(pw):
            im.px[(py + y) * im.w + px + x] = list(pr.px[y * pw + x])
    rnd = random.Random(2413)
    if marked:
        cx, cy, rx, ry = RING
        cx, cy = cx + px + MARGIN, cy + py + MARGIN
        mask = {}
        pts = []
        n = 60
        for k in range(n + 9):                                           # once round and a little past its start
            t = -1.9 + 2 * math.pi * k / n
            g = 1 + 0.07 * k / n + 0.03 * math.sin(3 * t + 0.4)
            pts.append((cx + rx * g * math.cos(t) + 0.6 * math.sin(k * 0.9), cy + ry * g * math.sin(t)))
        _stroke(mask, pts, 1.3)
        _ink(im, mask, PENCIL, 2414)
        x, y, w, h = CARD
        for yy in range(y + 2, y + h + 2):                               # the card's shadow, the card
            for xx in range(x + 2, x + w + 2):
                _over(im, xx, yy, (20, 16, 12), 0.38)
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                c = _mix(CARD_PAPER, (190, 172, 128), rnd.uniform(0, 0.12))
                im.px[yy * im.w + xx] = list(c) + [255]
        for xx in range(x, x + w):                                       # its edges handled
            _over(im, xx, y, (238, 226, 190), 0.7)
            _over(im, xx, y + h - 1, (150, 134, 96), 0.6)
        mask = {}
        lh = 13                                                          # NOT STAFF. (6.5 high on the wall)
        s1 = "NOT STAFF."
        write(mask, s1, x + (w - _width(s1, lh)) / 2 - 1, y + 10, lh, rnd)
        lh2 = 17                                                         # WHO? larger, pressed harder
        s2 = "WHO?"
        write(mask, s2, x + (w - _width(s2, lh2)) / 2 - 1, y + 10 + lh + 6, lh2, rnd, r=1.45)
        _ink(im, mask, PENCIL, 2415)
        _pin(im, x + w // 2, y + 4, 2416)
    _pin(im, px + 4, py + 4, 2417)
    _pin(im, px + pw - 5, py + 4, 2418)
    return im


def notice_on(wall):
    """The notice on a wall piece: `wall` 64 wide (row 0 at z wall.h), drawn again at twice the size under it."""
    out = Img(2 * wall.w, 2 * wall.h)
    for y in range(out.h):
        for x in range(out.w):
            out.px[y * out.w + x] = list(wall.px[(y // 2) * wall.w + x // 2])
    ov = notice(True)
    x0, y0 = (out.w - NOTICE_W) // 2, 2 * (wall.h - NOTICE_TOP)
    for y in range(NOTICE_H):
        for x in range(NOTICE_W):
            p = ov.px[y * NOTICE_W + x]
            if p[3]:
                _over(out, x0 + x, y0 + y, p[:3], p[3] / 255)
    return out


def sprite_notice(marked):
    """MAP24's: the notice alone, a plane on the wall (AjarLodgePhoto): what is not quite opaque (the shadows) left
    out, as a sprite has no half-seen pixels; its foot at the middle of its bottom row."""
    im = notice(marked)
    for p in im.px:
        p[3] = 255 if p[3] >= 200 else 0
    return im


# === the camera (AjarCamera24's pieces: hanging.zs) ===============================================================
WOOD, WOOD_D = (128, 74, 40), (86, 48, 26)          # the box, the board: mahogany
LEG = (156, 116, 66)                                # the tripod's ash
BRASS, BRASS_D = (204, 166, 84), (128, 96, 40)
LEATHER, LEATHER_L = (30, 26, 26), (70, 62, 58)
CLOTH, CLOTH_L = (26, 24, 32), (58, 54, 66)


def _rect(im, x1, y1, x2, y2, c):
    for y in range(max(0, y1), min(im.h, y2)):
        for x in range(max(0, x1), min(im.w, x2)):
            im.px[y * im.w + x] = list(c) + [255]


def _grain(im, seed, amount=8, step=None):
    rnd = random.Random(seed)
    for y in range(im.h):
        row = rnd.uniform(-amount, amount) * 0.5
        for x in range(im.w):
            p = im.px[y * im.w + x]
            if p[3]:
                d = rnd.uniform(-amount, amount) * 0.5 + (row if step is None else 0)
                for i in range(3):
                    p[i] = max(0, min(255, int(p[i] + d)))


def leg():
    """One leg, in its own plane: from the head (the picture's top middle) out to its foot (bottom right), 15 out and
    47 down (the head at 46); its brass shoe, its clamp halfway."""
    im = Img(64, 94, (0, 0, 0, 0))
    x0, y0, x1, y1 = 32.0, 0.0, 62.0, 93.0
    for y in range(94):
        t = y / 93
        cx = x0 + (x1 - x0) * t
        half = 3.0 - 1.2 * t
        for x in range(64):
            d = x + 0.5 - cx
            if abs(d) <= half:
                shade_ = 1.0 - 0.35 * (d + half) / (2 * half)           # rounded: lit on its left
                c = BRASS if (t > 0.93 or 0.46 < t < 0.5) else LEG
                c = tuple(int(v * shade_) for v in c)
                im.px[y * 64 + x] = list(c) + [255]
    _grain(im, 2420, 6)
    return im, (32, 94)


def head():
    im = Img(24, 24, (0, 0, 0, 0))
    for y in range(24):
        for x in range(24):
            d = math.hypot(x + 0.5 - 12, y + 0.5 - 12)
            if d <= 11.5:
                c = BRASS_D if d > 9.5 else WOOD_D
                im.px[y * 24 + x] = list(c) + [255]
    return im, (12, 12)


def box_face(front):
    """18 x 18 (36 x 36): a mahogany face framed, brass corners; the front with the bellows' mouth."""
    im = Img(36, 36, WOOD)
    _grain(im, 2421 + front, 10)
    for k in range(36):                                                  # its frame
        for (x, y) in ((k, 0), (k, 35), (0, k), (35, k), (k, 1), (1, k)):
            im.px[y * 36 + x] = list(WOOD_D) + [255]
    for (x, y) in ((0, 0), (31, 0), (0, 31), (31, 31)):                  # brass corners
        _rect(im, x, y, x + 5, y + 5, BRASS)
    if front:
        _rect(im, 7, 7, 29, 29, LEATHER)
    return im, (18, 36)


def box_side():
    im, grab = box_face(False)
    _rect(im, 12, 16, 24, 19, BRASS_D)                                   # a carrying handle's plate
    _rect(im, 14, 13, 22, 16, BRASS)
    return im, grab


def flat_square(size, c, rim=None, seed=2425, amount=8):
    im = Img(size, size, c)
    _grain(im, seed, amount)
    if rim:
        for k in range(size):
            for (x, y) in ((k, 0), (k, size - 1), (0, k), (size - 1, k)):
                im.px[y * size + x] = list(rim) + [255]
    return im, (size // 2, size // 2)


def bellows_side():
    """11 x 11: black leather in folds (lighter ridges across)."""
    im = Img(22, 22, LEATHER)
    for x in range(22):
        if x % 4 in (1, 2):
            for y in range(22):
                im.px[y * 22 + x] = list(LEATHER_L if x % 4 == 1 else _mix(LEATHER, LEATHER_L, 0.4)) + [255]
    _grain(im, 2426, 6)
    return im, (11, 22)


def bellows_top():
    im, grab = bellows_side()
    return im, (11, 11)


def lens_board():
    """12 x 12: mahogany, the barrel's brass flange in its middle."""
    im = Img(24, 24, WOOD)
    _grain(im, 2427, 10)
    for k in range(24):
        for (x, y) in ((k, 0), (k, 23), (0, k), (23, k)):
            im.px[y * 24 + x] = list(WOOD_D) + [255]
    for y in range(24):
        for x in range(24):
            d = math.hypot(x + 0.5 - 12, y + 0.5 - 12)
            if d <= 8.5:
                im.px[y * 24 + x] = list(BRASS_D if d > 7 else (20, 18, 18)) + [255]
    return im, (12, 24)


def barrel_side():
    """7 x 7: the brass barrel from the side, round (lit down its top), a ring at each end."""
    im = Img(14, 14, (0, 0, 0, 0))
    for y in range(14):
        t = abs(y - 6.5) / 7
        for x in range(14):
            c = BRASS if x not in (0, 1, 12, 13) else BRASS_D
            im.px[y * 14 + x] = [int(v * (1.1 - 0.5 * t if y < 7 else 1.0 - 0.6 * t)) for v in c] + [255]
    for p in im.px:
        for i in range(3):
            p[i] = min(255, p[i])
    return im, (7, 14)


def barrel_top():
    im, _ = barrel_side()
    return im, (7, 7)


def glass():
    """7 x 7: the lens's glass, dark, a highlight, in its brass rim."""
    im = Img(14, 14, (0, 0, 0, 0))
    for y in range(14):
        for x in range(14):
            d = math.hypot(x + 0.5 - 7, y + 0.5 - 7)
            if d <= 7:
                c = BRASS if d > 5.6 else _mix((18, 24, 34), (60, 80, 104), max(0.0, 1 - d / 5.6) * 0.7)
                im.px[y * 14 + x] = list(c) + [255]
    for (x, y) in ((4, 4), (5, 4), (4, 5)):
        im.px[y * 14 + x] = [220, 232, 240, 255]
    return im, (7, 14)


def _cloth(w, h, seed, top_round=False):
    """Dark cloth hanging: folds down it (lighter and darker streaks), its hem ragged."""
    rnd = random.Random(seed)
    im = Img(w, h, (0, 0, 0, 0))
    hem = [h - 1 - int(abs(math.sin(x * 0.45 + rnd.random())) * 4 + rnd.uniform(0, 2)) for x in range(w)]
    folds = [math.sin(x * 0.7 + 1.3) * 0.5 + math.sin(x * 0.23) * 0.5 for x in range(w)]
    for x in range(w):
        for y in range(hem[x] + 1):
            if top_round and y < 3 and (x < 3 - y or x > w - 4 + y):
                continue
            t = 0.5 + 0.5 * folds[x]
            im.px[y * w + x] = list(_mix(CLOTH, CLOTH_L, t * (0.6 if y > 4 else 1.0))) + [255]
    _grain(im, seed + 1, 5)
    return im


def cloth_back():
    """20 x 35.5 (40 x 71): down the box's back to well under it."""
    return _cloth(40, 71, 2430, top_round=True), (20, 71)


def cloth_side():
    """10.6 x 25.5 (21 x 51): over a side of the box, the back half of it."""
    return _cloth(21, 51, 2432), (10, 51)


def cloth_top():
    """20 x 20 over the box's top, flat."""
    im = Img(40, 40, CLOTH)
    for y in range(40):
        for x in range(40):
            t = 0.5 + 0.5 * math.sin(x * 0.5 + y * 0.15)
            im.px[y * 40 + x] = list(_mix(CLOTH, CLOTH_L, 0.55 * t)) + [255]
    _grain(im, 2434, 5)
    return im, (20, 20)


def flare():
    """The bulb's flare at the lens (drawn added to what is behind it: hanging.zs AjarCameraFlash): a white core in a
    warm glow, four short rays."""
    im = Img(48, 48, (0, 0, 0, 255))
    for y in range(48):
        for x in range(48):
            dx, dy = x + 0.5 - 24, y + 0.5 - 24
            d = math.hypot(dx, dy)
            v = max(0.0, 1 - d / 14) ** 1.6
            ray = max(0.0, 1 - min(abs(dx), abs(dy)) / 1.6) * max(0.0, 1 - d / 24)
            v = min(1.0, v + 0.8 * ray)
            im.px[y * 48 + x] = [int(255 * v), int(248 * v), int(224 * v), 255]
    return im, (24, 24)


# the pieces in frame order (A .. O; P the flare): what AjarCamera24 lays, frame by frame
CAMERA_PARTS = [leg, head, lambda: box_face(False), lambda: box_face(True), box_side,
                lambda: flat_square(24, WOOD, WOOD_D, 2428),                     # F the bed: 12 x 12
                bellows_side, bellows_top, lens_board, barrel_side, barrel_top, glass,
                cloth_back, cloth_side, cloth_top, flare]


def make(out):
    """The camera's pieces (AJCM A0 .. P0) and MAP24's two prints (AJPH A0 THEN, B0 NOW)."""
    for k, part in enumerate(CAMERA_PARTS):
        im, grab = part()
        out[f"sprites/AJCM{chr(65 + k)}0.png"] = im.png(grab=grab)
    for k, marked in enumerate((False, True)):
        out[f"sprites/AJPH{chr(65 + k)}0.png"] = sprite_notice(marked).png(grab=(NOTICE_W // 2, NOTICE_H))


if __name__ == "__main__":
    # the pictures at four times, for a look: python3 tools/gfx_photo.py <dir>
    import sys
    d = sys.argv[1]
    os.makedirs(d, exist_ok=True)
    out = {}
    make(out)
    for k, v in out.items():
        with open(os.path.join(d, os.path.basename(k)), "wb") as f:
            f.write(v)
    with open(os.path.join(d, "notice_marked.png"), "wb") as f:
        f.write(notice(True).png())
