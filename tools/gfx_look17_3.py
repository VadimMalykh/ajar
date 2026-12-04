"""MAP17's and MAP18's look 3, "Sorting Office" (tools/look17.py, gfx_look17.py: the slots this fills).

The Post Box taken at its word: a closed establishment is known by a post box number, and this wing is
where its mail and parcels are handled, the Institute's sorting office, kept as it was fitted out, orderly
and worn smooth. All through: a dado of varnished honey pine matchboard to about 96 under buff distemper
and a picture rail, cream above the rail; brown lino in the ways and offices, scrubbed pine boards in the
work rooms, stone flags at the entrances; cream plaster ceilings with enamel pendant shades, boarded
ceilings with skylight strips in the big halls; brass hooks, rails, scales and plates; wooden sorting
frames, canvas sacks on hooks, notice boards. Honey pine, buff, cream, brown, black, brass: no wall, floor
or ceiling in a door's colour (MAP17: RED, GREEN, BLUE, TEAL, VIOLET and the stamps'; MAP18: TEAL, ORANGE,
BLUE, RED, GREEN), so no pillar-box red, and the pine is honey to brown, never orange.

MAP17: the hall the receiving office (a run of sorting frames over the dado, sacks on hooks, scrubbed
boards), the store behind the hopper a sack store; the press hall the baling room (pine boarded to the
picture rail, stone flags); the kiln the drying and sealing oven (cream glazed brick over a black
enamelled iron dado); labelling the labelling room (a rack of rubber stamps); the wing the parcels counter
(a panelled counter front as its dado, the brass scale, TIMES OF COLLECTION), the closets a strongroom.
MAP18: the yard and the court flagged between buff rendered walls under a stone coping, the clock tower
rendered with a round dial over each doorway; the regulator room the time office (panelled, the master
clock); the delay hall the sorting floor (its lanes brown lino between scrubbed boards); the stair hall
panelled under a handrail; the rotunda the public hall (a ring of writing desks as its dado); the ways
matchboard and distemper on lino; the upper rooms clerks' offices; the canteen the refreshment room
(tongue and groove under a plate shelf, brown and cream lino squares); the basement the dead-letter store
(limewashed brick piers, racks of parcels and sacks, a boiler in black iron). Every clock: a quarter to
twelve.
"""
import math
import random

import gfx_institute  # noqa: F401  (the lettering's J, Z and the full stop)
from gfx import Img, shade, text
from gfx_bus import blend, mix
from gfx_cinema import blot

NAME = "Sorting Office"

CREAM = (234, 224, 196)
BUFF = (212, 192, 148)
PINE = (184, 146, 96)                       # honey pine, varnished (never orange: its saturation kept down)
PINE_LT = (204, 174, 126)
PINE_DK = (128, 96, 62)
SCRUB = (206, 186, 148)                     # scrubbed pine boards
SKIRT = (84, 60, 40)
LINO = (106, 78, 54)                        # brown linoleum
LINO_C = (216, 202, 166)                    # cream linoleum
BLACK = (32, 30, 28)
BRASS = (192, 162, 86)
STONE = (186, 176, 152)                     # York stone
RENDER = (208, 190, 148)
CANVAS = (182, 164, 124)
KRAFT = (158, 124, 82)                      # brown paper
LIME = (232, 228, 214)
INK = (40, 30, 22)
GILT = (226, 196, 112)
BOARD = (64, 44, 28)                        # a signwriter's board, dark varnish
SIGN = ((228, 218, 188), (52, 38, 26), BRASS, (126, 100, 68))


def _h(*k):
    """A fixed number in 0..1 from the numbers k (the same every build)."""
    return random.Random(sum(v * 7919 ** i for i, v in enumerate(k))).random()


def ctext(im, s, cx, y, c, sc=1):
    text(im, s, cx - (len(s) * 6 * sc - sc) // 2, y, c, sc)


# === bands ===========================================================================================
def plain(im, y1, y2, c, var=0.025, seed=0, mottle=0.03):
    """Distemper or plaster: flat, a soft mottle (seamless left to right)."""
    rnd = random.Random(seed + 19)
    for y in range(max(0, y1), min(im.h, y2)):
        for x in range(im.w):
            m = mottle * (math.sin(x * math.pi / 32 + y * 0.05 + seed) * 0.6 + math.sin(y * 0.021 + seed * 0.3) * 0.4)
            im.set(x, y, shade(c, 1 + m + rnd.uniform(-var, var)))


def boards(im, y1, y2, c=PINE, w=8, seed=0, groove=True):
    """Matchboard (or tongue and groove): upright boards w wide, a bead or V between them."""
    rnd = random.Random(seed + 17)
    for y in range(max(0, y1), min(im.h, y2)):
        for x in range(im.w):
            k = x % w
            if groove and k == 0:
                f = 0.55
            elif groove and k == 1:
                f = 1.16
            else:
                f = 1 + 0.05 * math.sin(y * 0.11 + (x // w) * 2.3 + 0.7 * math.sin(y * 0.027 + x // w)) \
                    + (_h(seed, x // w) - 0.5) * 0.12
            im.set(x, y, shade(c, f + rnd.uniform(-0.02, 0.02)))


def hgrain(im, y1, y2, c, seed=0):
    """A length of timber along the wall: grain along it."""
    rnd = random.Random(seed + 11)
    for y in range(max(0, y1), min(im.h, y2)):
        for x in range(im.w):
            im.set(x, y, shade(c, 1 + 0.05 * math.sin(x * math.pi / 16 + y * 1.3) + rnd.uniform(-0.03, 0.03)))


def rail(im, y, c=PINE_DK, t=4):
    """A moulded rail: lit on its top, a shadow under it."""
    if y >= im.h:
        return
    hgrain(im, y, y + t, c, seed=y)
    im.rect(0, y, im.w, y + 1, shade(c, 1.35))
    im.rect(0, y + t - 1, im.w, y + t, shade(c, 0.6))
    im.rect(0, y + t, im.w, y + t + 1, shade(BUFF, 0.55))


def skirting(im, t=10):
    h = im.h
    hgrain(im, h - t, h, SKIRT, seed=t)
    im.rect(0, h - t, im.w, h - t + 1, shade(SKIRT, 1.5))
    im.rect(0, h - t + 2, im.w, h - t + 3, shade(SKIRT, 0.7))


def raised(im, x1, y1, x2, y2, c):
    """A raised and fielded panel inside its frame: bevels lit from above."""
    for y in range(y1, y2):
        for x in range(x1, x2):
            e = min(x - x1, x2 - 1 - x, y - y1, y2 - 1 - y)
            g = 1 + 0.04 * math.sin(y * 0.09 + x * 0.02) + (_h(x1, y1, (x - x1) // 6) - 0.5) * 0.05
            if e < 4:                                           # the bevel
                top = (y - y1) <= min(x - x1, x2 - 1 - x) and (y - y1) < 4
                left = (x - x1) < 4 and (x - x1) <= (y2 - 1 - y)
                g *= 1.16 if top or left else 0.8
            im.set(x, y, shade(c, g))
    im.frame(x1 - 1, y1 - 1, x2 + 1, y2 + 1, shade(c, 0.55), 1)


def panelling(im, y1, y2, c=PINE, per=2, rows=None, seed=0):
    """Framed panelling from y1 to y2: stiles and rails, `per` panels in 64, rows by their heights."""
    boards(im, y1, y2, shade(c, 0.94), w=64, seed=seed, groove=False)     # the stiles and rails
    rows = rows or [y2 - y1]
    y = y1
    pw = 64 // per
    for rh in rows:
        for k in range(per):
            raised(im, k * pw + 5, y + 6, (k + 1) * pw - 5, y + rh - 6, shade(c, 1.07))
        im.rect(0, y, 64, y + 1, shade(c, 1.25))
        y += rh


def frames(im, x1, y1, x2, y2, seed=0, cell=(14, 12), paper=0.6):
    """A sorting frame: pine pigeonholes, letters and packets in them, brass label slips under each row."""
    rnd = random.Random(seed + 41)
    im.rect(x1, y1, x2, y2, PINE_DK)
    cw, ch = cell
    for y in range(y1 + 3, y2 - 3 - ch + 1, ch + 2):
        for x in range(x1 + 3, x2 - 2 - cw + 1, cw + 2):
            im.rect(x, y, x + cw, y + ch, (54, 40, 28))
            im.rect(x, y, x + cw, y + 1, (40, 30, 22))
            if rnd.random() < paper:
                top = y + rnd.randrange(2, max(3, ch - 4))
                c = rnd.choice(((228, 220, 196), (214, 204, 176), (196, 182, 148), KRAFT))
                im.rect(x + 1, top, x + cw - 1 - rnd.randrange(0, 3), y + ch, c)
                im.rect(x + 1, top, x + cw - 1, top + 1, shade(c, 1.08))
            im.rect(x + 3, y + ch, x + cw - 3, y + ch + 1, BRASS)
        hgrain(im, y + ch, y + ch + 2, PINE, seed=y)
    im.frame(x1, y1, x2, y2, shade(PINE, 0.8), 2)
    im.rect(x1, y1, x2, y1 + 1, shade(PINE, 1.3))


def sack(im, x0, y0, y1, seed=0, word=None):
    """A canvas mail sack hung by its neck from a hook at (x0, y0), its foot at y1."""
    rnd = random.Random(seed + 67)
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0)
        hw = 3 + int(11 * min(1, t * 3)) - (int(4 * (t - 0.85) / 0.15) if t > 0.85 else 0)
        for x in range(x0 - hw, x0 + hw + 1):
            d = (x - x0) / max(1, hw)
            f = 0.78 + 0.3 * math.cos(d * 1.4) + rnd.uniform(-0.04, 0.04)
            if (x + 2 * y) % 5 == 0:
                f *= 0.95
            if t < 0.3 and abs(x - x0) % 3 == 0:               # the gathered neck
                f *= 0.8
            im.set(x % im.w, y, shade(CANVAS, f))
    im.rect(x0 - 4, y0 + 6, x0 + 5, y0 + 8, (90, 70, 46))      # the cord
    im.rect(x0 - 1, y0 - 5, x0 + 2, y0 + 1, BRASS)             # the hook
    if word:
        ctext(im, word, x0 + 1, y0 + (y1 - y0) * 2 // 3, (92, 74, 50), 1)


def rivets(im, y, c, step=8, x0=4):
    for x in range(x0, im.w, step):
        im.set(x, y, shade(c, 1.4))
        im.set(x + 1, y + 1, shade(c, 0.6))


def brick(im, y1, y2, cols, mortar, bw=16, bh=8, seed=0):
    """Stretcher bond, laid from the top of the texture."""
    rnd = random.Random(seed + 31)
    for y in range(max(0, y1), min(im.h, y2)):
        r = y // bh
        off = bw // 2 if r % 2 else 0
        for x in range(im.w):
            xx = x + off
            if y % bh == bh - 1 or xx % bw == bw - 1:
                c = shade(mortar, 1 + rnd.uniform(-0.03, 0.03))
            else:
                k = (xx // bw) % (im.w // bw)
                c = shade(cols[int(_h(seed, r, k) * len(cols))], 1 + (_h(seed, r, k, 1) - 0.5) * 0.08 + rnd.uniform(-0.03, 0.03))
                if y % bh == 0:
                    c = shade(c, 1.05)
            im.set(x, y, c)


def glazed(im, y1, y2, c, seed=0):
    """Glazed brick: a hard joint, each brick's top edge catching the light."""
    brick(im, y1, y2, (c, shade(c, 0.96), shade(c, 1.03)), shade(c, 0.7), seed=seed)
    for y in range(max(0, y1), min(im.h, y2)):
        if y % 8 == 1:
            for x in range(im.w):
                if (x + (8 if (y // 8) % 2 else 0)) % 16 not in (15, 0):
                    blend(im, x, y, (255, 252, 240), 0.3)


def ashlar(im, y1, y2, c=STONE, bw=32, bh=None, seed=0, joint=0.72):
    rnd = random.Random(seed + 13)
    for y in range(max(0, y1), min(im.h, y2)):
        r = (y - y1) // bh if bh else 0
        off = bw // 2 if r % 2 else 0
        for x in range(im.w):
            j = (x + off) % bw == bw - 1 or y == y1 or (bh and (y - y1) % bh == 0)
            im.set(x, y, shade(c, joint if j else 1 + rnd.uniform(-0.04, 0.04) + (_h(seed, r, (x + off) // bw) - 0.5) * 0.08))


def dado(im, top, c=PINE, seed=0, cap=PINE_DK):
    """The matchboard dado: a moulded cap at `top`, boards to the skirting."""
    boards(im, top + 5, im.h - 10, c, seed=seed)
    rail(im, top, cap, 5)
    skirting(im)


def rail_y(h):
    """Where the picture rail runs: high in a low room, about 7 ft up in a tall one."""
    return max(10, min(h - 150, int(h * 0.22)))


def upper(im, h, y2, seed=0, body=BUFF):
    """Cream above the picture rail, buff distemper under it, down to y2."""
    ry = rail_y(h)
    plain(im, 0, ry, CREAM, seed=seed)
    plain(im, ry + 4, y2, body, seed=seed + 1)
    rail(im, ry, PINE_DK, 4)


def worn(im, y1, y2, seed=0):
    """Hands and shoulders have worn a band smooth and a little dark."""
    for y in range(max(0, y1), min(im.h, y2)):
        f = 0.06 * math.sin(math.pi * (y - y1) / max(1, y2 - y1))
        for x in range(im.w):
            blend(im, x, y, (70, 52, 36), f)


# === walls =============================================================================================
def wall(style, h):
    im = Img(64, h, BUFF)
    s = sum(ord(ch) for ch in style) * 3 + h
    d = h - 96                                                  # the dado's top
    if style in ("distemper", "receiving", "sackwall"):         # offices, ways; the receiving office; the sack store
        upper(im, h, d, seed=s)
        dado(im, d, seed=s)
        worn(im, d + 6, d + 30, seed=s)
        if style == "receiving":                                # a run of sorting frames on the dado's cap
            top = max(rail_y(h) + 10, d - 86)
            frames(im, 0, top, 64, d - 2, seed=s)
            im.rect(0, d - 2, 64, d, shade(PINE_DK, 0.7))
        elif style == "sackwall":                               # a hook rail, sacks hung from it over the dado
            y0 = rail_y(h) + 8
            rail(im, y0, PINE_DK, 5)
            for k, x0 in enumerate((16, 48)):
                sack(im, x0, y0 + 9, min(h - 14, y0 + 88), seed=s + k, word="MAIL" if k == 0 else None)
    elif style == "baling":                                     # the baling room: boarded to the picture rail
        ry = rail_y(h)
        plain(im, 0, ry, CREAM, seed=s)
        boards(im, ry + 4, h - 10, shade(PINE, 0.9), w=12, seed=s)
        rail(im, ry, PINE_DK, 4)
        rail(im, d, PINE_DK, 6)                                 # a chair rail where the bales rub
        worn(im, d + 6, h - 12, seed=s)
        skirting(im, 12)
    elif style == "oven":                                       # the sealing oven: cream glazed brick, black enamelled iron
        glazed(im, 0, h - 40, (226, 214, 182), seed=s)
        im.rect(0, h - 46, 64, h - 42, BRASS)                   # a brass rail on the iron
        im.rect(0, h - 46, 64, h - 45, (236, 212, 140))
        im.rect(0, h - 42, 64, h, (24, 24, 26))
        for y in range(h - 42, h):
            for x in range(64):
                g = 1 + 0.35 * math.exp(-((y - (h - 36)) / 3) ** 2) + (0.25 if x % 32 in (0, 1) else 0)
                im.set(x, y, shade((30, 30, 32), g))
        for x in (16, 48):
            im.disc(x, h - 22, 1.5, (120, 120, 124))
    elif style == "counter":                                    # the parcels counter: its panelled front as the dado
        top = h - 108
        upper(im, h, top, seed=s)
        hgrain(im, top, top + 10, PINE_DK, seed=s)              # the counter's top, its brass edge
        im.rect(0, top, 64, top + 1, shade(PINE_DK, 1.4))
        im.rect(0, top + 8, 64, top + 10, BRASS)
        im.rect(0, top + 10, 64, top + 12, (40, 30, 20))
        panelling(im, top + 12, h - 10, PINE, per=2, seed=s)
        skirting(im, 10)
    elif style == "strong":                                     # the strongroom: steel lining, painted cream, riveted
        plain(im, 0, h, (220, 210, 184), var=0.015, seed=s, mottle=0.015)
        for y in range(0, h, 40):
            im.rect(0, y, 64, y + 1, (150, 140, 118))
            rivets(im, y + 4, (220, 210, 184), step=8, x0=4)
        for x in (0, 32):
            im.rect(x, 0, x + 1, h, (150, 140, 118))
        im.rect(0, h - 48, 64, h, (104, 80, 56))                # a brown painted dado
        im.rect(0, h - 50, 64, h - 48, (60, 44, 30))
        rivets(im, h - 44, (104, 80, 56), step=8, x0=4)
        im.rect(0, h - 4, 64, h, (52, 38, 26))
    elif style in ("render", "tower", "towerclock"):            # the yard, the court, the clock tower: buff render
        rnd = random.Random(s)
        plain(im, 0, h, RENDER, var=0.03, seed=s, mottle=0.04)
        for y in range(16, h, 16):                              # scored in courses, as ashlar
            off = 16 if (y // 16) % 2 else 0
            im.rect(0, y, 64, y + 1, shade(RENDER, 0.86))
            for x in ((off + 31) % 64, (off + 63) % 64):
                im.rect(x, y - 15, x + 1, y, shade(RENDER, 0.88))
        ashlar(im, 0, 12, (196, 188, 168), seed=s)              # the coping and its drip
        im.rect(0, 12, 64, 14, (96, 88, 74))
        for _ in range(4):                                      # rain off the coping
            x = rnd.randrange(2, 62)
            for k in range(rnd.randrange(30, 110)):
                blend(im, x, 14 + k, (120, 108, 84), 0.22 * (1 - k / 110))
        ashlar(im, h - 28, h, (170, 160, 138), bw=32, seed=s)   # a stone plinth
        im.rect(0, h - 29, 64, h - 28, (220, 212, 190))
        for x in range(64):
            for k in range(20):
                blend(im, x, h - 1 - k, (96, 86, 70), 0.3 * (1 - k / 20))
        if style != "render":
            for y in (128, 260, h - 120):                       # stone bands
                ashlar(im, y, y + 8, (196, 188, 168), seed=s + y)
                im.rect(0, y + 8, 64, y + 9, (104, 96, 80))
            cx, top, bot = 32, 34, 118                          # the belfry: a round-headed opening, louvres
            for y in range(top - 14, bot + 4):
                for x in range(cx - 20, cx + 21):
                    r = math.hypot(x - cx, y - top)
                    inside = y >= top and abs(x - cx) <= 16 or y < top and r <= 16
                    rim = (y >= top and abs(x - cx) <= 20 or y < top and r <= 20) and not inside
                    if rim:
                        im.set(x, y, shade((196, 188, 168), 1 - 0.1 * (y > bot)))
                    elif inside:
                        im.set(x, y, (40, 34, 28))
            for y in range(top - 6, bot, 7):
                for x in range(cx - 16, cx + 17):
                    if y >= top or math.hypot(x - cx, y - top) <= 15:
                        im.set(x, y, (120, 94, 64))
                        im.set(x, y + 1, (120, 94, 64))
                        im.set(x, y + 2, (82, 62, 42))
            im.rect(cx - 20, bot, cx + 21, bot + 4, (196, 188, 168))
        if style == "towerclock":                               # over the doorway: the dial, at a quarter to twelve
            dial(im, 31.5, 200, 27, rim=(196, 188, 168), face=(236, 230, 210), ring=(40, 34, 28))
    elif style == "match":                                      # the porter's hut: matchboard to 128, distemper over
        top = max(16, h - 128)
        upper(im, h, top, seed=s)
        dado(im, top, seed=s)
        worn(im, h - 96, h - 70, seed=s)
    elif style == "panel":                                      # the time office, the lift's car: panelled all over
        plain(im, 0, 8, CREAM, seed=s)
        rail(im, 8, PINE_DK, 5)
        rows, left = [], h - 13 - 10
        while left > 0:
            rh = 56 if not rows else min(left, 100)
            if left - rh < 24:
                rh = left
            rows.append(rh)
            left -= rh
        panelling(im, 13, h - 10, PINE, per=2, rows=rows[::-1], seed=s)
        skirting(im, 10)
        if h <= 160:
            worn(im, h - 64, h - 40, seed=s)
    elif style == "hall":                                       # the entrance: a panelled dado under buff distemper
        upper(im, h, d, seed=s)
        rail(im, d, PINE_DK, 6)
        panelling(im, d + 6, h - 10, PINE, per=2, seed=s)
        skirting(im, 10)
    elif style == "stair":                                      # the stair hall: panelling, a handrail on brass brackets
        upper(im, h, d - 4, seed=s)
        rail(im, d - 4, PINE_DK, 6)
        panelling(im, d + 2, h - 10, PINE, per=2, seed=s)
        skirting(im, 10)
        hy = d - 26                                             # the handrail
        for x in (16, 48):
            im.rect(x - 1, hy + 5, x + 2, hy + 16, BRASS)
            im.rect(x - 3, hy + 14, x + 4, hy + 17, shade(BRASS, 0.75))
        for y in range(hy - 5, hy + 6):                         # a round rail of dark polished pine, its sheen
            for x in range(64):
                im.set(x, y, shade((112, 80, 50), 1.35 - 0.09 * abs(y - hy + 2) + 0.03 * math.sin(x * 0.4)))
        im.rect(0, hy - 3, 64, hy - 2, (214, 182, 130))
        for x in range(64):
            blend(im, x, hy + 6, (60, 44, 30), 0.6)
            blend(im, x, hy + 7, (60, 44, 30), 0.3)
    elif style == "public":                                     # the public hall: a ring of writing desks as its dado
        ry = rail_y(h)
        plain(im, 0, ry, CREAM, seed=s)
        rail(im, ry, PINE_DK, 4)
        ptop = max(ry + 10, h - 210)
        plain(im, ry + 4, ptop, BUFF, seed=s + 1)
        rail(im, ptop, PINE_DK, 5)
        panelling(im, ptop + 5, h - 110, PINE, per=2, seed=s)
        hgrain(im, h - 110, h - 104, PINE_DK, seed=s)          # the desk's back: a cap, a board, inkwells and pen trays
        im.rect(0, h - 110, 64, h - 109, shade(PINE_DK, 1.4))
        boards(im, h - 104, h - 74, PINE_LT, w=64, seed=s, groove=False)
        for x in (16, 48):
            im.disc(x, h - 84, 4, BRASS)
            im.disc(x, h - 84, 2, (20, 18, 18))
            im.rect(x - 12, h - 78, x - 6, h - 76, (60, 46, 32))
        for y in range(h - 74, h - 64):                         # the sloping top, a leather inset, its brass lip
            for x in range(64):
                im.set(x, y, shade(PINE_LT, 1.12 - 0.02 * (y - (h - 74))))
        im.rect(0, h - 72, 64, h - 66, (92, 70, 50))
        im.rect(0, h - 65, 64, h - 63, BRASS)
        im.rect(0, h - 63, 64, h - 61, (40, 30, 20))
        panelling(im, h - 61, h - 8, PINE, per=2, seed=s + 2)  # the desks' fronts
        im.rect(0, h - 8, 64, h, SKIRT)
        im.rect(0, h - 8, 64, h - 7, shade(SKIRT, 1.4))
    elif style == "tongue":                                     # the refreshment room: tongue and groove, a plate shelf
        top = max(20, h - 132)
        upper(im, h, top, seed=s)
        boards(im, top + 8, h - 10, PINE, w=10, seed=s)
        hgrain(im, top, top + 8, PINE_DK, seed=s)              # the shelf
        im.rect(0, top, 64, top + 1, shade(PINE_DK, 1.4))
        for x in (8, 40):                                       # its brackets
            for k in range(8):
                im.rect(x + k // 2, top + 8 + k, x + 6 - k // 2, top + 9 + k, shade(PINE_DK, 0.9))
        for x in (16, 48):                                      # plates stood on it
            if top - 18 > 0:
                im.disc(x, top - 8, 9, (240, 236, 224))
                im.disc(x, top - 8, 6, (226, 220, 204))
                for a in range(0, 360, 10):
                    im.set(int(x + 8 * math.cos(math.radians(a))), int(top - 8 + 8 * math.sin(math.radians(a))), (116, 90, 60))
        skirting(im, 10)
    elif style in ("limewash", "boilerwall"):                  # the basement: limewashed brick, a pier every bay
        brick(im, 0, h, ((168, 144, 112), (156, 134, 104), (178, 154, 118)), (140, 130, 112), seed=s)
        for y in range(h):
            for x in range(64):
                p = im.px[y * 64 + x]
                im.px[y * 64 + x] = list(mix(p, LIME, 0.66 if x >= 12 else 0.74)) + [255]
        for y in range(h):                                      # the pier's edge, its shadow
            im.set(12, y, (150, 144, 128))
            blend(im, 13, y, (90, 84, 72), 0.4)
            blend(im, 14, y, (90, 84, 72), 0.2)
            blend(im, 0, y, (255, 255, 250), 0.3)
        rnd = random.Random(s)
        for _ in range(3):
            blot(im, rnd.randrange(16, 60), rnd.randrange(h // 3, max(h // 3 + 1, h - 30)), rnd.randrange(8, 14),
                 (176, 166, 132), 0.22)
        for x in range(64):
            for k in range(16):
                blend(im, x, h - 1 - k, (110, 100, 82), 0.35 * (1 - k / 16))
        if style == "boilerwall":
            for y in range(int(h * 0.6)):
                for x in range(64):
                    blend(im, x, y, (60, 56, 52), 0.5 * (1 - y / (h * 0.6)) + 0.04 * math.sin(x * 0.3))
    # --- step faces ------------------------------------------------------------------------------------
    elif style == "riser":                                      # a pine riser, a brass nosing
        hgrain(im, 0, h, PINE, seed=s)
        im.rect(0, 0, 64, 3, BRASS)
        im.rect(0, 0, 64, 1, (240, 220, 150))
        im.rect(0, 3, 64, 5, (60, 44, 30))
        for x in range(64):
            blend(im, x, h - 1, (40, 30, 20), 0.5)
    elif style == "stonestep":                                  # a stone step, its nosing worn round
        ashlar(im, 0, h, (176, 168, 146), bw=64, seed=s)
        im.rect(0, 0, 64, 3, (216, 208, 186))
        im.rect(0, 3, 64, 4, (110, 102, 86))
    # --- furniture, from the side ----------------------------------------------------------------------
    elif style == "desk":                                       # a clerk's pedestal desk: drawers, a kneehole
        boards(im, 0, h, PINE, w=64, seed=s, groove=False)
        im.rect(0, 0, 64, 3, shade(PINE, 1.3))
        im.rect(22, 6, 42, h, (44, 32, 22))
        for x0 in (3, 44):
            for y in range(6, h - 4, 12):
                im.frame(x0, y, x0 + 17, min(h - 4, y + 11), shade(PINE, 0.62), 1)
                im.rect(x0 + 6, y + 5, x0 + 11, y + 6, BRASS)
        im.rect(0, h - 3, 64, h, SKIRT)
    elif style == "front":                                      # a counter's front: panelled, a brass-edged top
        hgrain(im, 0, 5, PINE_DK, seed=s)
        im.rect(0, 5, 64, 7, BRASS)
        panelling(im, 7, h - 5, PINE, per=2, seed=s)
        im.rect(0, h - 5, 64, h, SKIRT)
    elif style in ("bench", "table"):                           # a sorting bench, a scrubbed table: a top, legs, a shelf
        im = Img(64, h, (40, 30, 22))
        top = SCRUB if style == "table" else PINE_LT
        hgrain(im, 0, 5, top, seed=s)
        im.rect(0, 0, 64, 1, shade(top, 1.2))
        hgrain(im, 5, 11, shade(PINE, 0.92), seed=s + 1)        # the apron, brass label holders on it
        if style == "bench":
            for x in (12, 44):
                im.rect(x, 7, x + 8, 10, BRASS)
        for x in (3, 55):
            im.rect(x, 11, x + 6, h, shade(PINE, 0.95))
            im.rect(x, 11, x + 1, h, shade(PINE, 1.2))
        if h > 40:                                              # the shelf under, sacks on it
            hgrain(im, h - 14, h - 10, shade(PINE, 0.85), seed=s + 2)
            for x0 in (14, 34):
                for y in range(max(12, h - 30), h - 14):
                    for x in range(x0, x0 + 16):
                        im.set(x, y, shade(CANVAS, 0.75 + 0.25 * math.cos((x - x0 - 8) / 9)))
    elif style == "sortframe":                                  # a sorting frame on its stand
        im = Img(64, h, (40, 30, 22))
        frames(im, 0, 0, 64, h - 24, seed=s)
        hgrain(im, h - 24, h - 18, PINE_LT, seed=s)             # the ledge to sort on
        im.rect(0, h - 24, 64, h - 23, shade(PINE_LT, 1.2))
        for x in (3, 55):
            im.rect(x, h - 18, x + 6, h, shade(PINE, 0.9))
    elif style == "planchest":                                  # the drawing office: plan chests in pine
        boards(im, 0, h, PINE, w=64, seed=s, groove=False)
        for y in range(4, h - 4, 8):
            im.rect(2, y, 62, y + 1, (60, 44, 28))
            im.rect(26, y + 3, 38, y + 5, BRASS)
        im.rect(0, 0, 64, 3, shade(PINE, 1.3))
        im.rect(0, h - 3, 64, h, SKIRT)
    elif style in ("ledgers", "racks", "pigeons"):              # shelves to the ceiling: ledgers; parcels and sacks; pigeonholes
        im = Img(64, h, (44, 32, 22))
        rnd = random.Random(s)
        if style == "pigeons":
            frames(im, 0, 0, 64, h, seed=s, cell=(14, 18), paper=0.75)
        else:
            for y0 in range(0, h, 32):
                hgrain(im, y0 + 28, y0 + 32, PINE, seed=s + y0)
                im.rect(0, y0 + 28, 64, y0 + 29, shade(PINE, 1.3))
                x = 2
                while x < 62:
                    if style == "ledgers":
                        w = rnd.randrange(4, 8)
                        c = rnd.choice(((96, 64, 40), (54, 44, 36), (128, 100, 66), (34, 32, 30), (150, 128, 92)))
                        top = y0 + rnd.randrange(3, 8)
                        im.rect(x, top, min(62, x + w), y0 + 28, c)
                        im.rect(x, top + 4, min(62, x + w), top + 6, (206, 188, 140))
                        im.rect(x, y0 + 22, min(62, x + w), y0 + 23, shade(c, 0.7))
                        x += w + 1
                    else:
                        w = rnd.randrange(12, 22)
                        top = y0 + rnd.randrange(6, 14)
                        if rnd.random() < 0.35:                 # a sack
                            for yy in range(top, y0 + 28):
                                for xx in range(x, min(62, x + w)):
                                    im.set(xx, yy, shade(CANVAS, 0.78 + 0.25 * math.cos((xx - x - w / 2) / (w / 2) * 1.2)))
                        else:                                   # a parcel in brown paper, string, a label
                            c = shade(KRAFT, rnd.uniform(0.9, 1.1))
                            im.rect(x, top, min(62, x + w), y0 + 28, c)
                            im.frame(x, top, min(62, x + w), y0 + 28, shade(c, 0.65), 1)
                            mx = x + w // 2
                            im.rect(mx, top, mx + 1, y0 + 28, (226, 214, 180))
                            im.rect(x, (top + y0 + 28) // 2, min(62, x + w), (top + y0 + 28) // 2 + 1, (226, 214, 180))
                            im.rect(x + 2, top + 2, x + 7, top + 6, (236, 230, 210))
                        x += w + 2
            for x in (0, 63):
                im.rect(x, 0, x + 1, h, PINE)
    elif style == "parcels":                                    # parcels stacked on a rack: brown paper and string
        im = Img(64, h, (40, 30, 22))
        rnd = random.Random(s)
        for y0 in range(0, h - 6, 16):
            off = 12 if (y0 // 16) % 2 else 0
            for x0 in range(-24 + off, 64, 24):
                c = shade(KRAFT, rnd.uniform(0.86, 1.1))
                for y in range(y0 + 1, y0 + 16):
                    for x in range(x0 + 1, x0 + 24):
                        e = min(x - x0, x0 + 24 - x, y - y0, y0 + 16 - y)
                        im.set(x % 64, y, shade(c, 0.75 + 0.25 * min(1, e / 3)))
                im.rect((x0 + 12) % 64, y0 + 1, (x0 + 12) % 64 + 1, y0 + 16, (226, 214, 180))
                for x in range(x0 + 1, x0 + 24):
                    im.set(x % 64, y0 + 8, (226, 214, 180))
                if rnd.random() < 0.5:
                    for y in range(y0 + 3, y0 + 7):
                        for x in range(x0 + 3, x0 + 9):
                            im.set(x % 64, y, (236, 230, 210))
        hgrain(im, h - 6, h, PINE, seed=s)
    elif style == "workbench":                                  # a repair bench: pine, drawers, a black iron vice
        im = Img(64, h, (40, 30, 22))
        hgrain(im, 0, 6, PINE_LT, seed=s)
        boards(im, 6, h - 4, PINE, w=32, seed=s)
        for x0 in (4, 36):
            im.frame(x0, 10, x0 + 24, 26, shade(PINE, 0.6), 1)
            im.rect(x0 + 9, 17, x0 + 15, 19, BRASS)
        im.rect(24, 0, 40, 10, (36, 36, 38))
        im.rect(24, 0, 40, 1, (90, 90, 94))
        im.rect(30, 10, 34, 18, (36, 36, 38))
        im.rect(0, h - 4, 64, h, SKIRT)
    elif style == "range":                                      # the kitchen's range: black enamel, a brass rail, nickel
        im = Img(64, h, (28, 28, 30))
        im.rect(0, 0, 64, 4, (70, 70, 74))
        im.rect(0, 6, 64, 8, BRASS)
        for x0 in (4, 34):
            im.rect(x0, 12, x0 + 26, h - 8, (20, 20, 22))
            im.frame(x0, 12, x0 + 26, h - 8, (90, 90, 96), 1)
            im.rect(x0 + 6, 20, x0 + 20, 22, (196, 198, 200))
        im.rect(0, h - 4, 64, h, (16, 16, 16))
    elif style == "boiler":                                     # the boiler: black iron, its brass gauge and plate
        im = Img(64, h, (34, 34, 36))
        for y in range(h):
            for x in range(64):
                g = 1 + 0.35 * math.cos((x - 32) / 34 * math.pi / 2) - 0.15 + random.Random(s + y * 64 + x).uniform(-0.03, 0.03)
                im.set(x, y, shade((40, 40, 42), g))
        for y in range(8, h, 48):
            im.rect(0, y, 64, y + 2, (20, 20, 20))
            rivets(im, y + 5, (40, 40, 42), step=8, x0=4)
        cy = h // 2
        im.rect(28, cy - 44, 36, cy - 40, BRASS)                # a water gauge: a glass tube between brass cocks
        im.rect(28, cy - 4, 36, cy, BRASS)
        im.rect(30, cy - 40, 34, cy - 4, (150, 156, 150))
        im.rect(30, cy - 22, 34, cy - 4, (96, 104, 100))
        im.rect(30, cy - 40, 31, cy - 4, (226, 232, 226))
        im.rect(36, cy - 43, 40, cy - 41, BRASS)
        im.rect(16, cy + 10, 48, cy + 20, BRASS)
        im.rect(18, cy + 12, 46, cy + 18, shade(BRASS, 0.8))
    elif style == "dock":                                       # the yard's loading stage: stone, a pine rubbing strip
        ashlar(im, 0, h, (176, 168, 146), bw=32, bh=16, seed=s)
        hgrain(im, 0, 8, PINE_DK, seed=s)
        im.rect(0, 0, 64, 1, shade(PINE_DK, 1.4))
        for x in (16, 48):
            im.disc(x, 4, 1, (60, 60, 60))
        for x in range(64):
            for k in range(12):
                blend(im, x, h - 1 - k, (90, 80, 64), 0.3 * (1 - k / 12))
    elif style == "kerb":                                       # a raised bed's stone kerb
        ashlar(im, 0, h, (182, 174, 152), bw=32, seed=s)
        im.rect(0, 0, 64, 2, (220, 212, 190))
    elif style == "column":                                     # a plastered pier: a moulded cap, a panelled base
        plain(im, 0, h, CREAM, seed=s)
        for y, t in ((0, 4), (6, 3), (11, 2)):
            im.rect(0, y, 64, y + t, shade(CREAM, 1.06))
            im.rect(0, y + t, 64, y + t + 1, shade(CREAM, 0.72))
        for x in range(64):
            for y in range(16, h - 96):
                blend(im, x, y, (150, 130, 96), 0.1 * (1 - math.cos((x - 32) / 32 * math.pi / 2)))
        rail(im, h - 96, PINE_DK, 6)
        panelling(im, h - 90, h - 10, PINE, per=1, seed=s)
        skirting(im, 10)
    elif style == "balustrade":                                 # a gallery's front: a rail, balusters
        im = Img(64, h, (44, 34, 24))
        hgrain(im, 0, 8, PINE_DK, seed=s)
        for x in range(4, 64, 12):
            im.rect(x, 8, x + 5, h - 8, PINE)
            im.rect(x, 8, x + 1, h - 8, PINE_LT)
        hgrain(im, h - 8, h, PINE_DK, seed=s)
    else:
        raise SystemExit(f"look 3 (Sorting Office): no wall style {style!r}")
    im.noise(2, s)
    return im


def dial(im, cx, cy, r, rim=BRASS, face=(236, 232, 214), ring=INK, hands=INK):
    """A round clock face at a quarter to twelve (all the Institute's stopped clocks)."""
    im.disc(cx, cy, r + 3, rim)
    im.disc(cx, cy, r + 1, ring)
    im.disc(cx, cy, r, face)
    for k in range(60):
        a = k * math.pi / 30
        long_ = k % 5 == 0
        for d in range(r - (5 if long_ else 2), r - 1):
            im.set(int(round(cx + d * math.sin(a))), int(round(cy - d * math.cos(a))), ring)
            if long_ and r > 14:
                im.set(int(round(cx + d * math.sin(a) + math.cos(a))), int(round(cy - d * math.cos(a) + math.sin(a))), ring)
    a_min = -math.pi / 2                                        # the minute hand at nine: a quarter to
    for d in range(0, int(r * 0.82)):
        x, y = cx + d * math.sin(a_min), cy - d * math.cos(a_min)
        im.rect(int(x), int(y) - (1 if r > 14 else 0), int(x) + 1, int(y) + 1, hands)
    a_hr = -math.pi / 2 / 12                                    # the hour hand three quarters of the way to twelve
    for d in range(0, int(r * 0.52)):
        x, y = cx + d * math.sin(a_hr), cy - d * math.cos(a_hr)
        im.rect(int(x) - (1 if r > 14 else 0), int(y), int(x) + 1, int(y) + 1, hands)
    im.disc(cx, cy, max(1, r // 12), hands)


# === flats ===============================================================================================
def flat(style):
    s = sum(ord(ch) for ch in style) * 5
    rnd = random.Random(s)
    im = Img(64, 64, (120, 100, 70))
    if style in ("lino", "lane"):                               # brown linoleum (the delay hall's lanes: a run of it)
        for y in range(64):
            for x in range(64):
                j = 0.05 * math.sin(x * 0.19 + 1.7 * math.sin(y * 0.07)) + 0.03 * math.sin(y * 0.41 + x * 0.05)
                im.set(x, y, shade(LINO, 1 + j + rnd.uniform(-0.025, 0.025)))
        for _ in range(6):                                      # polish worn pale in patches
            blot(im, rnd.randrange(64), rnd.randrange(64), rnd.randrange(8, 16), (150, 118, 84), 0.12, wrap=True)
        if style == "lane":                                     # its brass edge strips
            for y in (0, 1, 62, 63):
                for x in range(64):
                    im.set(x, y, BRASS if y in (0, 63) else shade(BRASS, 0.7))
    elif style == "linosq":                                     # brown and cream lino squares
        for y in range(64):
            for x in range(64):
                q = ((x // 32) + (y // 32)) % 2
                c = LINO_C if q else LINO
                j = 0.04 * math.sin(x * 0.23 + 1.3 * math.sin(y * 0.09))
                im.set(x, y, shade(c, 1 + j + rnd.uniform(-0.025, 0.025)))
        for k in (0, 32):
            im.rect(k, 0, k + 1, 64, (84, 66, 48))
            im.rect(0, k, 64, k + 1, (84, 66, 48))
    elif style in ("boards", "stairboards", "dockboards"):      # scrubbed pine boards (the stair's darker, the stage's oak-dark)
        base = {"boards": SCRUB, "stairboards": PINE, "dockboards": (150, 124, 90)}[style]
        bw = 8 if style != "dockboards" else 16
        for x in range(64):
            pl = x // bw
            cut = int(_h(s, pl) * 64)
            c = shade(base, 1 + (_h(s, pl, 1) - 0.5) * 0.12)
            for y in range(64):
                if x % bw == bw - 1:
                    im.set(x, y, shade(c, 0.6))
                elif y == cut:
                    im.set(x, y, shade(c, 0.66))
                else:
                    im.set(x, y, shade(c, 1 + 0.045 * math.sin(y * 0.35 + pl * 1.7 + 0.8 * math.sin(x * 0.9)) + rnd.uniform(-0.025, 0.025)))
            for dy in (-3, 3):
                im.set(x - x % bw + bw // 2, (cut + dy) % 64, shade(c, 0.5))
    elif style == "strip":                                      # the public hall: narrow honey strips, the joints staggered
        for y in range(64):
            r = y // 4
            for x in range(64):
                cut = (x + int(_h(s, r) * 64)) % 32
                c = shade((166, 138, 102), 1 + (_h(s, r, (x + int(_h(s, r) * 64)) // 32) - 0.5) * 0.16)
                im.set(x, y, shade(c, 0.6 if y % 4 == 3 or cut == 0 else 1 + 0.04 * math.sin(x * 0.3 + r) + rnd.uniform(-0.02, 0.02)))
    elif style in ("flags", "path"):                            # York stone flags (the court's paths: small square ones)
        if style == "flags":
            rows = ((0, 32, (0, 40)), (32, 64, (20,)))
        else:
            rows = ((0, 16, (0, 16, 32, 48)), (16, 32, (8, 24, 40, 56)), (32, 48, (0, 16, 32, 48)), (48, 64, (8, 24, 40, 56)))
        for r, (y1, y2, cuts) in enumerate(rows):
            for y in range(y1, y2):
                for x in range(64):
                    k = sum(1 for c in cuts if x >= c)
                    joint = y == y1 or x in cuts
                    c = shade(STONE, 1 + (_h(s, r, k) - 0.5) * 0.14 + rnd.uniform(-0.035, 0.035))
                    im.set(x, y, shade(c, 0.66) if joint else c)
        for _ in range(3):
            blot(im, rnd.randrange(64), rnd.randrange(64), rnd.randrange(6, 12), (130, 120, 100), 0.12, wrap=True)
    elif style == "quarry":                                     # the oven's floor: buff quarry tiles
        for y in range(64):
            for x in range(64):
                joint = x % 16 == 15 or y % 16 == 15
                c = shade((184, 156, 112), 1 + (_h(s, x // 16, y // 16) - 0.5) * 0.14 + rnd.uniform(-0.03, 0.03))
                im.set(x, y, (126, 116, 100) if joint else c)
    elif style in ("plaster", "plasterplain"):                  # cream plaster (an enamel pendant shade in each bay)
        for y in range(64):
            for x in range(64):
                im.set(x, y, shade(CREAM, 1 + 0.015 * math.sin(x * 0.2 + y * 0.13) + rnd.uniform(-0.015, 0.015)))
        if style == "plaster":
            for x in range(64):                                 # a shallow beam at the bay's edge
                im.set(x, 0, shade(CREAM, 0.86))
                im.set(0, x, shade(CREAM, 0.86))
                im.set(x, 1, shade(CREAM, 1.04))
                im.set(1, x, shade(CREAM, 1.04))
            im.disc(31.5, 31.5, 4, shade(CREAM, 0.92))        # the rose, the shade from under: white enamel, a dark rim
            im.disc(31.5, 31.5, 9, (40, 38, 36))
            im.disc(31.5, 31.5, 8, (238, 238, 232))
            im.disc(31.5, 31.5, 4, (255, 246, 214))
            im.disc(31.5, 31.5, 2, (255, 255, 240))
    elif style in ("skylight", "boardceil", "glass"):          # pine boarded ceiling (a skylight strip across it); the glass
        for y in range(64):
            for x in range(64):
                im.set(x, y, shade((172, 140, 96), 0.62 if x % 8 == 0 else 1 + 0.04 * math.sin(y * 0.3 + x // 8) + rnd.uniform(-0.025, 0.025)))
        if style in ("skylight", "glass"):
            g0, g1 = (20, 44) if style == "skylight" else (0, 64)
            for y in range(g0, g1):
                for x in range(64):
                    bar = x % 16 in (0, 1) or (style == "skylight" and y in (g0, g0 + 1, g1 - 2, g1 - 1))
                    im.set(x, y, (92, 70, 46) if bar else shade((222, 226, 214), 1 + 0.03 * math.sin(x * 0.4 + y * 0.2) + rnd.uniform(-0.02, 0.02)))
    elif style in ("joists", "jlamp"):                          # the basement: joists and boards, limewashed (and a caged lamp)
        for y in range(64):
            for x in range(64):
                joist = y % 32 < 8
                c = (196, 188, 168) if joist else (214, 208, 192)
                f = 0.7 if y % 32 in (8, 31) else 1 + rnd.uniform(-0.03, 0.03)
                im.set(x, y, shade(c, f))
        if style == "jlamp":
            im.disc(31.5, 47.5, 8, (40, 40, 40))
            im.disc(31.5, 47.5, 6, (255, 244, 206))
            for k in (-6, 0, 6):
                im.rect(31 + k, 39, 32 + k, 56, (40, 40, 40))
    elif style == "soil":                                       # a bed's earth
        for y in range(64):
            for x in range(64):
                im.set(x, y, shade((96, 76, 54), 1 + rnd.uniform(-0.12, 0.1)))
    elif style in ("leather", "pinetop", "scrubbed", "parceltop"):  # tops: a desk's leather, varnished pine, scrubbed deal, parcels
        if style == "leather":
            for y in range(64):
                for x in range(64):
                    im.set(x, y, shade(PINE, 1 + 0.03 * math.sin(x * 0.3) + rnd.uniform(-0.02, 0.02)))
            for y in range(6, 58):
                for x in range(6, 58):
                    im.set(x, y, shade((84, 62, 44), 1 + rnd.uniform(-0.04, 0.04)))
            im.frame(6, 6, 58, 58, BRASS, 1)
            im.disc(50, 12, 3, (30, 26, 24))
        elif style in ("pinetop", "scrubbed"):
            c = PINE_LT if style == "pinetop" else SCRUB
            for y in range(64):
                for x in range(64):
                    im.set(x, y, shade(c, 0.7 if y % 16 == 15 else 1 + 0.04 * math.sin(x * 0.22 + y // 16 * 1.3) + rnd.uniform(-0.025, 0.025)))
        else:
            for y in range(64):
                for x in range(64):
                    q = ((x // 32) + (y // 32)) % 2
                    e = min(x % 32, 31 - x % 32, y % 32, 31 - y % 32)
                    im.set(x, y, shade(KRAFT, (0.74 + 0.26 * min(1, e / 4)) * (1.05 if q else 0.96)))
            for k in (15, 47):
                im.rect(k, 0, k + 1, 64, (226, 214, 180))
                im.rect(0, k, 64, k + 1, (226, 214, 180))
    else:
        raise SystemExit(f"look 3 (Sorting Office): no flat style {style!r}")
    im.noise(2, s)
    return im


# === name plates and pictures ==============================================================================
def plate(im, words, cx, y):
    """A signwritten board: dark varnished pine, a gilt line inside its edge, gilt letters."""
    tw = len(words) * 6 - 1
    x0 = cx - tw // 2
    im.rect(x0 - 5, y - 1, x0 + tw + 5, y + 13, BOARD)
    im.rect(x0 - 5, y - 1, x0 + tw + 5, y, shade(BOARD, 1.6))
    im.frame(x0 - 3, y + 1, x0 + tw + 3, y + 11, shade(GILT, 0.75), 1)
    text(im, words, x0, y + 4, GILT, 1)


def enamel(im, x1, y1, x2, y2, lines, ground=(232, 224, 200), ink=(58, 40, 26), sc=1):
    """An enamel plate, cream on a brown rim, lines of words centred."""
    im.rect(x1, y1, x2, y2, ground)
    im.frame(x1, y1, x2, y2, shade(ink, 1.3), 1)
    im.frame(x1 + 2, y1 + 2, x2 - 2, y2 - 2, ink, 1)
    lh = 6 * sc + 2
    y = (y1 + y2) // 2 - len(lines) * lh // 2 + 1
    for ln in lines:
        ctext(im, ln, (x1 + x2) // 2, y, ink, sc)
        y += lh


def boardframe(im, x1, y1, x2, y2, c=PINE_DK, t=3):
    im.frame(x1, y1, x2, y2, c, t)
    im.rect(x1, y1, x2, y1 + 1, shade(c, 1.4))
    for x in range(x1 + 2, x2 - 2):
        blend(im, x, y2, (40, 30, 20), 0.5)


def picture(pid, bg):
    im = bg
    h, w = im.h, im.w
    rnd = random.Random(sum(ord(c) for c in pid))
    eye = max(64, h - 72)                                       # about eye height, from the floor (low rooms: lower)
    if pid == "chute":                                          # by the hopper's chute
        enamel(im, 5, eye - 24, 59, eye + 18, ["PARCEL", "CHUTE", "STAND", "CLEAR"])
    elif pid == "oven_gauge":                                   # the oven's thermometer and its bell pull
        cx, cy = 40, eye - 24
        im.rect(cx - 24, cy - 24, cx + 24, cy + 34, PINE)
        boardframe(im, cx - 24, cy - 24, cx + 24, cy + 34)
        im.disc(cx, cy, 18, BRASS)
        im.disc(cx, cy, 15, (238, 232, 214))
        for k in range(9):
            a = -2.3 + k * 4.6 / 8
            im.rect(int(cx + 12 * math.sin(a)), int(cy - 12 * math.cos(a)), int(cx + 12 * math.sin(a)) + 1,
                    int(cy - 12 * math.cos(a)) + 2, INK)
        for d in range(13):
            im.set(int(cx + d * math.sin(0.6)), int(cy - d * math.cos(0.6)), INK)
        im.disc(cx, cy, 2, INK)
        ctext(im, "OVEN", cx, cy + 22, GILT, 1)
        rail(im, eye - 100, PINE_DK, 5)                         # a bell pull on a cord, brass ring at its foot
        im.rect(96, eye - 95, 98, eye + 8, (120, 96, 60))
        for a in range(0, 360, 8):
            for r in (4, 5):
                im.set(int(round(97 + r * math.cos(math.radians(a)))), int(round(eye + 12 + r * math.sin(math.radians(a)))), BRASS)
    elif pid == "sacks":                                        # canvas sacks on brass hooks, a hook rail
        y0 = eye - 82
        rail(im, y0, PINE_DK, 6)
        xs = (18, 46) if w == 64 else (18, 46, 74, 102)
        for k, x0 in enumerate(xs):
            sack(im, x0, y0 + 10, y0 + 10 + 70 + (k % 2) * 8, seed=k, word="MAIL" if k % 2 == 0 else None)
    elif pid == "receiving":                                    # an enamel plate: the hall's name
        enamel(im, 1, eye - 26, 63, eye - 2, ["RECEIVING", "OFFICE"])
    elif pid == "notices":                                      # a notice board: sheets pinned to it, painted heading
        x1, y1, x2, y2 = 8, eye - 66, w - 8, eye + 6
        im.rect(x1, y1, x2, y2, (150, 118, 80))
        for y in range(y1, y2):                                 # its baize gone brown
            for x in range(x1, x2):
                if (x + y) % 3 == 0:
                    blend(im, x, y, (120, 92, 60), 0.3)
        boardframe(im, x1, y1, x2, y2)
        im.rect(x1 + 3, y1 + 3, x2 - 3, y1 + 14, BOARD)
        ctext(im, "NOTICES", (x1 + x2) // 2, y1 + 6, GILT, 1)
        cw = (x2 - x1 - 12) // 3
        for k in range(6):
            x, y = x1 + 6 + (k % 3) * cw + rnd.randrange(0, 3), y1 + 19 + (k // 3) * 24 + rnd.randrange(0, 3)
            pc = (236 - k * 3, 230 - k * 3, 210 - k * 6)
            im.rect(x, y, x + cw - 4, y + 21, pc)
            for ly in range(y + 5, y + 19, 3):
                im.rect(x + 3, ly, x + cw - 4 - 3 - rnd.randrange(0, 6), ly + 1, (150, 140, 124))
            im.disc(x + cw // 2 - 2, y + 1, 1, BRASS)
    elif pid == "seals":                                        # the sealing room: brass seals on a rack, a plate
        x1, y1, x2, y2 = 14, eye - 54, w - 14, eye - 8
        im.rect(x1, y1, x2, y2, PINE)
        boardframe(im, x1, y1, x2, y2)
        for x in range(x1 + 10, x2 - 6, 12):                    # each a pine handle, a brass foot
            im.rect(x - 2, y1 + 8, x + 2, y1 + 22, PINE_DK)
            im.disc(x, y1 + 8, 3, PINE_LT)
            im.rect(x - 4, y1 + 22, x + 4, y1 + 27, BRASS)
            im.rect(x - 4, y1 + 22, x + 4, y1 + 23, (240, 220, 150))
        for x in range(x1 + 8, x2 - 8, 10):                     # sticks of wax, brown and black
            c = (96, 64, 40) if (x // 10) % 2 else (40, 34, 30)
            im.rect(x, y1 + 32, x + 6, y1 + 40, c)
        enamel(im, w // 2 - 30, eye - 2, w // 2 + 30, eye + 14, ["SEALS"])
    elif pid == "stamps":                                       # a rack of rubber stamps
        x1, y1, x2, y2 = 6, eye - 64, w - 6, eye + 2
        im.rect(x1, y1, x2, y2, PINE)
        boardframe(im, x1, y1, x2, y2)
        for r, y in enumerate(range(y1 + 8, y2 - 12, 18)):
            hgrain(im, y + 12, y + 15, PINE_DK, seed=y)
            for x in range(x1 + 8, x2 - 6, 10):
                im.disc(x, y, 3, PINE_LT if (x + r) % 3 else (96, 70, 48))
                im.rect(x - 1, y + 2, x + 1, y + 8, PINE_DK)
                im.rect(x - 4, y + 8, x + 4, y + 12, (30, 28, 28))
                im.rect(x - 4, y + 8, x + 4, y + 9, (90, 84, 74))
        if w >= 128:
            im.rect(x1 + 20, y2 - 4, x2 - 20, y2 + 8, BOARD)
            ctext(im, "RUBBER STAMPS", (x1 + x2) // 2, y2 - 1, GILT, 1)
    elif pid == "collection":                                   # TIMES OF COLLECTION
        x1, y1, x2, y2 = 4, eye - 62, w - 4, eye + 14
        im.rect(x1, y1, x2, y2, (232, 224, 200))
        boardframe(im, x1, y1, x2, y2, BRASS, 2)
        im.rect(x1 + 2, y1 + 2, x2 - 2, y1 + 24, BOARD)
        ctext(im, "TIMES OF", (x1 + x2) // 2, y1 + 5, GILT, 1)
        ctext(im, "COLLECTION", (x1 + x2) // 2, y1 + 14, GILT, 1)
        for k, ln in enumerate(("8.30 AM", "11.00 AM", "2.15 PM", "5.30 PM", "7.00 PM")):
            ctext(im, ln, (x1 + x2) // 2, y1 + 29 + k * 9, INK, 1)
    elif pid == "scale":                                        # the parcels scale: brass pans on a beam, weights
        cx = w // 2
        hgrain(im, eye + 4, eye + 10, PINE_DK, seed=3)          # its shelf
        im.rect(0, eye + 4, w, eye + 5, shade(PINE_DK, 1.4))
        for k in range(10):
            blend(im, 6 + k * 5, eye + 10, (40, 30, 20), 0.4)
        im.rect(cx - 3, eye - 30, cx + 3, eye + 4, BRASS)       # the pillar
        im.rect(cx - 10, eye, cx + 10, eye + 4, shade(BRASS, 0.8))
        im.rect(cx - 24, eye - 32, cx + 25, eye - 29, BRASS)    # the beam, level
        im.disc(cx, eye - 31, 3, (240, 220, 150))
        for px_ in (cx - 20, cx + 20):                          # the pans
            im.rect(px_ - 1, eye - 29, px_ + 1, eye - 12, shade(BRASS, 0.8))
            for y in range(eye - 12, eye - 6):
                ww = 9 - (y - (eye - 12))
                im.rect(px_ - ww, y, px_ + ww + 1, y + 1, shade(BRASS, 1.1 - 0.05 * (y - (eye - 12))))
        for k, (x, r) in enumerate(((cx + 16, 3), (cx + 22, 2))):   # weights on one pan, a parcel on the other
            im.rect(x - r, eye - 12 - 2 * r, x + r, eye - 12, (60, 56, 50))
        im.rect(cx - 27, eye - 22, cx - 13, eye - 12, KRAFT)
        im.rect(cx - 21, eye - 22, cx - 20, eye - 12, (226, 214, 180))
        ctext(im, "AVERY", cx, eye - 44, INK, 1)
    elif pid == "wallbox":                                      # a letter box let into the yard's wall, its plate
        cx = w // 2
        y0 = eye - 64
        for y in range(y0, y0 + 70):                            # a stone surround in the render
            for x in range(cx - 32, cx + 32):
                im.set(x, y, shade((196, 188, 168), 1 + rnd.uniform(-0.04, 0.04)))
        im.frame(cx - 32, y0, cx + 32, y0 + 70, (140, 132, 112), 2)
        im.rect(cx - 27, y0 + 8, cx + 27, y0 + 62, (36, 34, 32))      # the box's face: black iron
        im.rect(cx - 16, y0 + 18, cx + 16, y0 + 24, BRASS)            # the brass flap
        im.rect(cx - 16, y0 + 24, cx + 16, y0 + 25, (20, 18, 16))
        ctext(im, "LETTERS", cx, y0 + 30, GILT, 1)
        enamel(im, cx - 25, y0 + 40, cx + 25, y0 + 56, ["7.00 PM"])
    elif pid == "master":                                       # the master clock in its long case, a quarter to twelve
        cx = w // 2
        top, bot = max(4, eye - 60), h - 12
        im.rect(cx - 22, top, cx + 22, bot, PINE)
        boardframe(im, cx - 22, top, cx + 22, bot)
        dial(im, cx, top + 22, 17)
        y1 = top + 44                                           # the pendulum's window, the bob hanging still
        if bot - 12 > y1 + 10:
            im.rect(cx - 10, y1, cx + 10, bot - 10, (40, 32, 24))
            im.frame(cx - 10, y1, cx + 10, bot - 10, BRASS, 1)
            im.rect(cx, y1 + 2, cx + 1, bot - 20, BRASS)
            im.disc(cx, bot - 18, 4, BRASS)
    elif pid == "ledgers":                                      # a wall shelf of ledgers
        for r, y0 in enumerate((eye - 70, eye - 34)):
            hgrain(im, y0 + 28, y0 + 33, PINE, seed=r)
            im.rect(4, y0 + 28, w - 4, y0 + 29, shade(PINE, 1.3))
            for x in (10, w - 14):
                for k in range(6):
                    im.rect(x + k // 2, y0 + 33 + k, x + 4 - k // 2, y0 + 34 + k, PINE_DK)
            x = 8
            while x < w - 10:
                bw = rnd.randrange(5, 9)
                c = rnd.choice(((96, 64, 40), (54, 44, 36), (128, 100, 66), (34, 32, 30), (150, 128, 92)))
                top = y0 + rnd.randrange(2, 8)
                im.rect(x, top, x + bw, y0 + 28, c)
                im.rect(x, top + 4, x + bw, top + 6, (206, 188, 140))
                x += bw + 1
    elif pid == "frames":                                       # a sorting frame on the wall
        frames(im, 8, eye - 72, w - 8, eye + 4, seed=7, cell=(14, 14))
        im.rect(12, eye + 4, w - 12, eye + 8, PINE_LT)
    elif pid == "doors":                                        # the street doors: panelled pine, glazed, brass plates
        x1, x2, top = 8, w - 8, h - 150
        im.rect(x1 - 6, top - 6, x2 + 6, h, (196, 188, 168))   # the stone surround
        im.rect(x1, top, x2, h, PINE)
        mid = w // 2
        for xa, xb in ((x1, mid), (mid, x2)):
            im.frame(xa, top, xb, h, PINE_DK, 2)
            im.rect(xa + 6, top + 8, xb - 6, top + 62, (52, 56, 56))   # the glass
            for y in range(top + 8, top + 62):
                blend(im, xa + 6 + (y - top) // 3, y, (200, 204, 196), 0.25)
            im.rect((xa + xb) // 2 - 1, top + 8, (xa + xb) // 2 + 1, top + 62, PINE_DK)
            raised(im, xa + 7, top + 72, xb - 7, h - 10, PINE)
            im.rect((xb - 8) if xa == x1 else (xa + 4), top + 66, (xb - 4) if xa == x1 else (xa + 8), top + 90, BRASS)
        im.rect(mid - 1, top, mid + 1, h, (40, 30, 20))
    elif pid == "nbclock":                                      # a round clock over the office's name
        cx, cy = w // 2, eye - 54
        dial(im, cx, cy, 20)
        plate(im, "SORTING OFFICE", cx, cy + 30)
    elif pid == "clock":                                        # the refreshment room's clock, its plate
        cx, cy = w // 2, eye - 52
        dial(im, cx, cy, 18, rim=PINE_DK)
        plate(im, "REFRESHMENTS", cx, cy + 28)
    elif pid == "capes":                                        # capes and caps on brass hooks
        rail(im, eye - 78, PINE_DK, 6)
        for k, (x0, c) in enumerate(((16, (70, 64, 58)), (46, (112, 86, 60)))):
            im.rect(x0 - 1, eye - 72, x0 + 2, eye - 66, BRASS)
            y0 = eye - 67
            for y in range(y0, eye + 6):                        # a cape: round shoulders, falling in folds
                t = y - y0
                ww = 4 + int(7 * math.sqrt(min(1, t / 8))) + t // 14
                for x in range(x0 - ww, x0 + ww + 1):
                    d = (x - x0) / max(1, ww)
                    f = 0.8 + 0.3 * math.cos(d * 1.3) + 0.08 * math.sin((x - x0) * 1.1 + t * 0.05)
                    im.set(x, y, shade(c, f))
            im.rect(x0 - 4, y0, x0 + 5, y0 + 3, shade(c, 0.65))     # the collar
            im.rect(x0 - 6, eye - 85, x0 + 7, eye - 79, shade(c, 0.85))   # the cap on the rail, its peak
            im.rect(x0 - 8, eye - 79, x0 + 2, eye - 77, shade(BLACK, 1.2))
    elif pid == "urn":                                          # the refreshment room's board and its urn
        hgrain(im, eye - 6, eye, PINE_DK, seed=1)               # the urn's shelf
        x1, y1, x2, y2 = 8, eye - 64, 76, eye + 4
        im.rect(x1, y1, x2, y2, BOARD)
        boardframe(im, x1, y1, x2, y2, PINE, 3)
        for k, ln in enumerate(("TEA  1D", "COCOA  1D", "BUNS  1D", "SOUP  2D")):
            text(im, ln, x1 + 7, y1 + 9 + k * 14, GILT, 1)
        cx = 102
        for y in range(eye - 50, eye - 6):
            ww = 13 if y > eye - 46 else 9
            for x in range(cx - ww, cx + ww):
                im.set(x, y, shade((200, 198, 190), 0.7 + 0.45 * math.cos((x - cx) / ww * 1.4)))
        im.rect(cx - 13, eye - 30, cx + 13, eye - 28, BRASS)
        im.rect(cx - 6, eye - 54, cx + 6, eye - 50, (140, 138, 132))
        im.rect(cx - 2, eye - 18, cx + 2, eye - 12, BRASS)      # its tap
        im.rect(cx + 2, eye - 14, cx + 6, eye - 12, BRASS)
    elif pid == "deadletter":                                   # the store's board
        x1, y1, x2, y2 = 10, eye - 44, w - 10, eye - 6
        im.rect(x1, y1, x2, y2, BOARD)
        im.frame(x1 + 2, y1 + 2, x2 - 2, y2 - 2, shade(GILT, 0.75), 1)
        ctext(im, "DEAD LETTERS", w // 2, y1 + 9, GILT, 1)
        ctext(im, "NO ADMITTANCE", w // 2, y1 + 23, GILT, 1)
        for x in (x1 + 5, x2 - 6):
            im.disc(x, y1 + 5, 1, BRASS)
    else:
        raise SystemExit(f"look 3 (Sorting Office): no picture {pid!r}")
    return im


# === the places ===========================================================================================
def _p(wall, floor, ceil, **more):
    return dict(wall=wall, floor=floor, ceil=ceil, **more)


DEFAULT = dict(
    sides=dict(DS="desk", US="front", B4="bench", B6="bench", B9="sortframe", TS="table", GF="balustrade",
               SK="ledgers", TK="workbench", PS="dock", PI="column", MC="column", SR="riser"),
    tops=dict(DT="leather", UT="pinetop", BT="pinetop", TT="scrubbed", PT="dockboards", GT="boards"),
    step="riser",
    pics=dict(WS="chute", GA="oven_gauge", CI="frames", CT="capes", MN="urn", NB="nbclock", SD="doors",
              ST="doors", MO="notices", FD="notices", BB="notices", CB="frames", CP="notices"),
)
OFFICE = dict(wall="distemper", floor="lino", ceil="plaster")
PLACES = {
    # MAP17
    "hall": _p("receiving", "boards", "skylight"),
    "store": _p("sackwall", "boards", "boardceil"),
    "press": _p("baling", "flags", "skylight"),
    "kiln": _p("oven", "quarry", "plasterplain", step="stonestep"),
    "label": _p("distemper", "boards", "plaster"),
    "wing": _p("counter", "lino", "skylight", sides=dict(B6="parcels"), tops=dict(BT="parceltop")),
    "closet": _p("strong", "lino", "plasterplain"),
    "way": _p("distemper", "lino", "plaster"),
    # MAP18: the yard
    "yard": _p("render", "flags", "boardceil", step="stonestep"),
    "hut": _p("match", "boards", "plaster"),
    "hutarchive": _p("match", "boards", "plaster", sides=dict(SK="pigeons")),
    "court": _p("render", "flags", "boardceil", flats=dict(FL="path"), sides=dict(TS="kerb"), tops=dict(TT="soil"),
                step="stonestep"),
    "tower": _p("tower", "flags", "boardceil", over="towerclock"),
    # the halls
    "regulator": _p("panel", "lino", "plaster"),
    "delay": _p("receiving", "boards", "boardceil", rug="lane", lite="glass"),
    "stairhall": _p("stair", "boards", "plaster"),
    "foot": _p("stair", "stairboards", "plaster"),
    "flight": _p("stair", "stairboards", "plaster"),
    "head": _p("stair", "stairboards", "plaster"),
    "rotunda": _p("public", "strip", "skylight"),
    # the ways
    "porch": _p("hall", "flags", "plaster", step="stonestep"),
    "entrance": _p("hall", "flags", "plaster", step="stonestep"),
    "cloak": dict(OFFICE),
    "eastway": dict(OFFICE),
    "ncorr": dict(OFFICE),
    "spine": dict(OFFICE),
    "courtway": dict(OFFICE),
    "rotside": dict(OFFICE),
    **{f"stretch{i}": dict(OFFICE) for i in range(5)},
    "liftway": dict(OFFICE),
    "rotway5792": dict(OFFICE),
    "rotway6144": dict(OFFICE),
    "gallery": dict(OFFICE),
    "hexwest": dict(OFFICE),
    "hexeast": dict(OFFICE),
    "car": _p("panel", "boards", "plasterplain"),
    # the upper rooms: clerks' offices
    "nosize": dict(OFFICE),
    "drawing": _p("distemper", "lino", "plaster", sides=dict(B4="planchest"), tops=dict(BT="pinetop")),
    "workshop": _p("distemper", "boards", "skylight"),
    **{f"office{k}": dict(OFFICE) for k in range(4)},
    "archive": _p("distemper", "lino", "plaster", sides=dict(SK="ledgers")),
    "timekeepers": dict(OFFICE),
    "hex": dict(OFFICE),
    "square": dict(OFFICE),
    "orange": dict(OFFICE),
    # the refreshment room
    "canteen": _p("tongue", "linosq", "plaster", sides=dict(DS="front"), tops=dict(DT="pinetop")),
    "kitchen": _p("tongue", "linosq", "plaster", sides=dict(TK="range")),
    "steps": _p("limewash", "flags", "joists", step="stonestep"),
    # the basement: the dead-letter store
    "cellar": _p("limewash", "flags", "joists", sides=dict(TK=("parcels", 192)), step="stonestep"),
    "stores": _p("limewash", "flags", "joists", sides=dict(SK=("racks", 192)), step="stonestep"),
    "mid": _p("limewash", "flags", "joists", step="stonestep"),
    "boiler": _p("boilerwall", "flags", "joists", flats=dict(KQ="jlamp"), sides=dict(TK=("boiler", 224)),
                 step="stonestep"),
    "cache": _p("limewash", "flags", "joists", step="stonestep"),
    "sstore": _p("limewash", "flags", "joists", step="stonestep"),
}
HANG = {
    "MAP17": [                                                  # the plain walls look 1 found (tools/look17.py: places)
        ((192, 0), (320, 0), "sacks", "hall"),                  # the receiving office's south wall, behind the start
        ((448, 0), (512, 0), "receiving", "hall"),
        ((1088, 0), (1216, 0), "notices", "press"),             # the baling room's south wall
        ((1152, -448), (1280, -448), "seals", "kiln"),          # the sealing oven's south wall
        ((1152, 960), (1280, 960), "stamps", "label"),          # labelling's north wall: a rack of rubber stamps
        ((1920, -448), (2048, -448), "collection", "wing"),     # the parcels counter's south wall: TIMES OF COLLECTION
        ((1728, -64), (1728, 0), "scale", "wing"),              # beside the bay: the brass scale on its shelf
    ],
    "MAP18": [
        ((1024, 0), (1152, 0), "wallbox", "yard"),              # the yard's south wall: a letter box in it
        ((3584, 256), (3712, 256), "collection", "entrance"),   # the entrance's south wall
        ((128, 2048), (256, 2048), "master", "regulator"),      # the time office's north wall: the master clock
        ((1024, 1280), (1152, 1280), "sacks", "delay"),         # the sorting floor's south wall
        ((1152, 2288), (1280, 2288), "notices", "ncorr"),       # the north corridor
        ((1024, 2688), (1152, 2688), "ledgers", "drawing"),     # the drawing office's south wall: a shelf of ledgers
        ((2432, 2688), (2496, 2688), "stamps", "workshop"),     # the workshop's south wall
        ((5824, 320), (5952, 320), "clock", "canteen"),         # the refreshment room's south wall
        ((7232, 2592), (7360, 2592), "deadletter", "boiler"),   # the boiler room's north wall
    ],
}
