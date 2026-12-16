"""MAP22's look 3, "New Town" (tools/gfx_look22.py says what a look is; tools/look22.py where it goes). The town was
handed over last week: everything new in the builder's sense, not yet painted, not yet used, the marks of making
still on it, and nobody about. The same objects as NOW (gfx_square's drawing, its ageing off), forty years younger
and a few days old. Palette: very pale fresh concrete, red-lead primer, raw pine, jet-black asphalt, yellow sand.

Square: the fence's panels fresh from the mould (pale warm concrete, the formwork's boards printed faintly on it,
lifting loops of wire at the top, a crayon type mark, sand at the blocks' foot); jet-black asphalt just rolled
(roller bands, a sparkle); slabs just laid, sand in the joints; benches of bare planed pine with knots on legs in
red-lead; the museum's side in brand-new bright terracotta with crisp pale mortar, its window with the glaziers'
whitewash cross on each pane; MUSEUM stencilled black on a bare board. Stop: the shelter's ribbed steel in red-lead
primer with a chalk tick, its soffit bare galvanised sheet; the kiosk in grey primer, its shutter down in bare
galvanised steel with the maker's paper label; BUS STOP and PRESS stencilled black on primer grey. Depot: the
sand-lime brick bright with crisp white mortar, no dado yet: a blue chalk line snapped at 48 over the floor with a
level mark; the floor fresh pale concrete, floated, chalked setting-out lines; DEPOT stencilled on primer grey;
raw pine benches. Buses: delivered this week: a paper taped inside a window, a yellow chalk delivery mark on the
skirt, a paper strip across the top of the windscreen and the back window. Sky: a pale high morning, thin cloud,
haze, and the far town still going up: two tower cranes and the bare frames of unfinished blocks.
Pictures: posters put up before there is a place to paste them: black stencil and one blue on boards of
unpainted plywood (its grain, four nails), a plain rule for an emblem; the notice a typed sheet pinned to such a
board with a round stamp; NO SMOKING stencilled red straight on the brick; the bay board a new plywood board.
Things: a staked sapling in fresh earth with a paper tag; a new galvanised dustbin with its label on; the stop's
post with its clock wrapped in brown paper and string; a wooden cable drum with two tins of paint on it.
"""
import math
import random

import gfx
import gfx_square
from gfx import Img
from gfx_bus import blend
from gfx_look22 import NARROW, narrow_width, sprite_img
from gfx_power import h32, mix, shade, text_width

FENCE = (198, 190, 170)              # the fence's concrete, days out of the mould: pale and warm
SAND = (212, 180, 108)               # yellow building sand
PRIMER = (186, 84, 50)               # red-lead primer, matt
GREY = (138, 140, 136)               # grey primer
GALV = (184, 188, 190)               # bare galvanised steel
PINE = (214, 184, 136)               # planed pine, unpainted
PLY = (220, 192, 146)                # unpainted plywood
TERRA = (196, 92, 56)                # brand-new terracotta
MORTAR = (226, 216, 198)             # its mortar, crisp and pale
STONE = (224, 190, 134)              # the museum's stone, new
LIME = (200, 196, 182)               # sand-lime brick, new
WHITE_MORTAR = (232, 230, 222)
CHALK_BLUE = (64, 104, 190)
INK = (24, 22, 22)                   # stencil black
BLUE = (34, 74, 156)                 # the posters' one colour
STENCIL_RED = (192, 38, 30)
TYPE = (36, 36, 52)                  # a typewriter's ribbon
PAPER = (242, 240, 232)
KRAFT = (178, 136, 88)               # brown paper
TWINE = (226, 212, 172)

_cache = {}


def cached(key, fn):
    if key not in _cache:
        _cache[key] = fn()
    return _cache[key]


# === lettering: a stencil face (the game's 5 x 5 face, or the narrow 3 x 5, with bridges across its counters) =====
def glyph(ch, face):
    if face == "w":
        return gfx.DIGITS[ch]
    s = NARROW[ch]
    return tuple(s[j * 3:(j + 1) * 3] for j in range(5))


def bridges(ch, face):
    """The dots of a glyph a stencil leaves as bridges: the one over each closed counter, and the one under it when
    the glyph has a single counter that reaches down to its foot (O, D, 0)."""
    key = (ch, face)
    if key in _cache:
        return _cache[key]
    rows = glyph(ch, face)
    W, Hh = len(rows[0]), len(rows)
    out = set()
    seen = set()
    holes = []
    for j in range(Hh):
        for i in range(W):
            if rows[j][i] == "0" and (i, j) not in seen:
                comp, stack, edge = [], [(i, j)], False
                seen.add((i, j))
                while stack:
                    a, b = stack.pop()
                    comp.append((a, b))
                    if a in (0, W - 1) or b in (0, Hh - 1):
                        edge = True
                    for da, db in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        q = (a + da, b + db)
                        if 0 <= q[0] < W and 0 <= q[1] < Hh and rows[q[1]][q[0]] == "0" and q not in seen:
                            seen.add(q)
                            stack.append(q)
                if not edge:
                    holes.append(comp)
    for comp in holes:
        top = min(b for a, b in comp)
        cols = sorted(a for a, b in comp if b == top)
        a = cols[len(cols) // 2]
        if top > 0 and rows[top - 1][a] == "1":
            out.add((a, top - 1))
        if len(holes) == 1 and W == 5:
            bot = max(b for a, b in comp)
            cols = sorted(a for a, b in comp if b == bot)
            a = cols[len(cols) // 2]
            if bot + 1 == Hh - 1 and rows[bot + 1][a] == "1":
                out.add((a, bot + 1))
    _cache[key] = out
    return out


def cell(face, k):
    return (6 if face == "w" else 4) * k


def width(s, k, face):
    return len(s) * cell(face, k) - k


def stencil_mask(s, k, face="w", bridged=True):
    """The pixels of s, (dx, dy) from its top left, dy downwards; bridges cut as a stencil's (a slit at k > 1)."""
    pix = set()
    for n, ch in enumerate(s):
        rows = glyph(ch, face)
        br = bridges(ch, face) if bridged else ()
        for j, row in enumerate(rows):
            for i, v in enumerate(row):
                if v != "1":
                    continue
                cut = (i, j) in br
                g = max(1, round(k / 3))
                mid = (k - g) // 2
                for dy in range(k):
                    for dx in range(k):
                        if cut and face == "n" and k == 1:
                            cut = False
                        if cut and (k == 1 or mid <= dx < mid + g):
                            continue
                        pix.add((n * cell(face, k) + i * k + dx, j * k + dy))
    return pix


def spray(put, pix, col, seed, halo=0.13):
    """Paint the pixels `pix` through a stencil: dense paint, a faint overspray round it."""
    for (x, y) in pix:
        put(x, y, col, 0.86 + 0.14 * h32(x, y, seed))
    if halo:
        ring = set()
        for (x, y) in pix:
            for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                q = (x + d[0], y + d[1])
                if q not in pix:
                    ring.add(q)
        for (x, y) in ring:
            put(x, y, col, halo * (0.6 + 0.8 * h32(x, y, seed + 1)))


def wall_put(p, c0, ztop):
    return lambda x, y, col, a: p.at(c0 + x, ztop - y, col, a)


def img_put(im, x0, y0):
    return lambda x, y, col, a: blend(im, x0 + x, y0 + y, col, a)


def stencil_wall(p, s, cx, ztop, col, k, face="w", seed=7, halo=0.13):
    spray(wall_put(p, cx - width(s, k, face) // 2, ztop), stencil_mask(s, k, face), col, seed, halo)


def typed_wall(p, s, cx, ztop, col, k, face="w", seed=9):
    """s typed: every letter struck a little harder or softer."""
    x0 = cx - width(s, k, face) // 2
    for n, ch in enumerate(s):
        m = stencil_mask(ch, k, face, bridged=False)
        a = 0.72 + 0.28 * h32(n, len(s), seed)
        put = wall_put(p, x0 + n * cell(face, k), ztop)
        for (x, y) in m:
            put(x, y, col, a * (0.9 + 0.1 * h32(x, y, seed)))


# === walls ======================================================================================================
def in_lozenge(x, y):
    """True where gfx_square.fence casts a lozenge (its geometry: four across, seven down)."""
    if not (4 <= x < 60 and 6 <= y < 118):
        return False
    col, row = (x - 4) // 14, (y - 6) // 16
    if row > 6:
        return False
    u, v = ((x - 4 - col * 14) - 6.5) / 7, ((y - 6 - row * 16) - 7.5) / 8
    return abs(u) + abs(v) <= 1


def fence_img():
    """gfx_square's panel fresh from the mould: the boards of the formwork printed faintly on its face, two
    lifting loops of wire at its top, the crayon mark of its type, sand at the blocks' foot."""
    im = gfx_square.fence(301, aged=False, conc=FENCE)
    for y in range(3, 118):                                         # the formwork's boards, 8 rows each
        board = y // 8
        t = 0.965 + 0.06 * h32(board, 3, 61)
        for x in range(4, 60):
            if in_lozenge(x, y):
                continue
            p = im.px[y * 64 + x]
            f = t * (0.9 if y % 8 == 0 else 1.0) * (0.99 + 0.02 * h32(x // 5, board, 62))
            p[:3] = shade(p[:3], f)
    wire = (92, 90, 88)
    for x0 in (15, 45):                                             # lifting loops, cast in, sticking up
        for y in range(0, 5):
            im.set(x0, y, wire)
            im.set(x0 + 4, y, wire)
        im.rect(x0, 0, x0 + 5, 1, wire)
        im.set(x0 + 1, 5, shade(FENCE, 0.8))
        im.set(x0 + 5, 5, shade(FENCE, 0.8))
    crayon = (70, 96, 160)                                          # the panel's type, in crayon
    for n, ch in enumerate("P-6"):
        g = NARROW[ch]
        for j in range(5):
            for i in range(3):
                if g[j * 3 + i] == "1":
                    blend(im, 44 + n * 4 + i, 104 + j, crayon, 0.3 + 0.12 * h32(i, j, 63))
    r = random.Random(64)                                           # sand heaped at the foot, blown into the gap
    prof = [3 + 2.2 * math.sin(x * 0.21 + 1) + 1.4 * math.sin(x * 0.53 + 2) for x in range(64)]
    for x in range(64):
        top = 144 - max(1, int(prof[x] + r.uniform(0, 1.2)))
        for y in range(top, 144):
            blend(im, x, y, shade(SAND, 0.92 + 0.14 * h32(x, y, 65)), 0.85)
        for k in range(3):                                          # a trace of it on the blocks' top
            if (x < 14 or x >= 50) and r.random() < 0.35:
                blend(im, x, 121 + k // 2, SAND, 0.4)
    return im


def w_fence(w):
    from_img(w, cached("fence", fence_img), 144)


def from_img(w, im, ztop):
    def fn(x, z):
        p = im.px[(int(ztop - z) % im.h) * im.w + x % im.w]
        return (p[0], p[1], p[2])
    w.fill(w.z0, w.bot, fn)


def bricks(w, h, base, mortar, seed, var=(0.94, 1.05), bw=16, bh=8):
    """gfx_square's bond (16 x 8, every other course half a brick on), each brick's tone by its place so that the
    tile wraps without a seam; mortar its own colour."""
    im = Img(w, h, mortar)
    per = w // bw
    for y in range(h):
        row = y // bh
        for x in range(w):
            xs = x - (bw // 2 if row % 2 else 0)
            col = (xs // bw) % per
            if y % bh == bh - 1 or xs % bw == bw - 1:
                c = shade(mortar, 0.97 + 0.05 * h32(x, y, seed))
            else:
                t = var[0] + (var[1] - var[0]) * h32(col, row, seed)
                c = shade(base, t * (0.97 + 0.05 * h32(x, y, seed + 1)))
            im.px[y * w + x] = [c[0], c[1], c[2], 255]
    return im


def museum_img():
    """gfx_square's museum side, the day it was finished: bright terracotta, crisp pale mortar, clean new stone."""
    im = bricks(64, 144, TERRA, MORTAR, 311)
    im.rect(0, 0, 64, 14, STONE)
    im.rect(0, 14, 64, 16, shade(STONE, 0.6))
    for x in range(2, 64, 8):
        im.rect(x, 8, x + 4, 14, shade(STONE, 0.8))
    im.rect(0, 112, 64, 144, shade(STONE, 0.88))
    im.rect(0, 112, 64, 114, shade(STONE, 1.08))
    im.rect(0, 128, 64, 129, shade(STONE, 0.62))
    for y in range(16, 144):                                        # a crisp new stone: only a faint tooling
        for x in range(64):
            if y < 16 or y >= 112:
                p = im.px[y * 64 + x]
                p[:3] = shade(p[:3], 0.98 + 0.04 * h32(x, y // 2, 312))
    return im


def w_museum(w):
    from_img(w, cached("museum", museum_img), 144)


def museum_window():
    """The museum's side with its window glazed last week: new pine frame, clear glass with the sky in it, the
    glaziers' whitewash cross on every pane."""
    im = Img(64, 144)
    im.px = [list(p) for p in cached("museum", museum_img).px]
    im.rect(14, 30, 50, 100, shade(STONE, 0.95))
    im.rect(15, 31, 49, 33, shade(STONE, 1.08))
    for y in range(34, 96):
        f = (y - 34) / 62
        for x in range(18, 46):
            im.set(x, y, mix((176, 202, 226), (78, 98, 118), min(1, f * 1.3)))
    panes = ((18, 34, 31, 62), (33, 34, 46, 62), (18, 64, 31, 96), (33, 64, 46, 96))
    wash = (238, 238, 232)
    for x1, y1, x2, y2 in panes:                                    # the whitewash X, brushed on
        n = 60
        for i in range(n + 1):
            t = i / n
            for (ax, ay, bx, by) in ((x1 + 1, y1 + 1, x2 - 2, y2 - 2), (x2 - 2, y1 + 1, x1 + 1, y2 - 2)):
                x = ax + (bx - ax) * t
                y = ay + (by - ay) * t
                a = 0.78 * (0.75 + 0.25 * math.sin(t * 9 + x1))
                blend(im, int(x), int(y), wash, a)
                blend(im, int(x) + 1, int(y), wash, a * 0.8)
    frame = shade(PINE, 0.95)
    im.rect(31, 34, 33, 96, frame)
    im.rect(18, 62, 46, 64, frame)
    im.frame(18, 34, 46, 96, frame, 1)
    im.rect(31, 34, 32, 96, shade(PINE, 1.05))
    im.rect(12, 100, 52, 104, shade(STONE, 1.05))
    im.rect(12, 103, 52, 104, shade(STONE, 0.75))
    return im


def w_museum_window(w):
    from_img(w, cached("museumw", museum_window), 144)


def pine(x, y, seed, along=True, knots=True):
    """Planed pine: its grain along the board, a knot now and then (x along the board, y across it; a board is
    8 wide: y // 8 is the board)."""
    b = y // 8
    u, v = (x, y) if along else (y, x)
    g = 0.95 + 0.05 * math.sin(u * 0.19 + 2.4 * math.sin(v * 0.9 + b * 1.7) + b)
    g *= 0.985 + 0.03 * h32(u // 3, v, seed)
    c = shade(PINE, g)
    kx = int(h32(b, 1, seed) * 64)                                  # one knot to a board's 64
    if knots and h32(b, 2, seed) < 0.75:
        ky = b * 8 + 3 + int(h32(b, 3, seed) * 2)
        d = math.hypot(((x - kx + 32) % 64 - 32) / 1.6, y - ky)
        if d < 1.4:
            return shade((140, 90, 50), 0.9)
        if d < 3.2:
            return mix(c, (172, 120, 70), 0.55 * (1 - (d - 1.4) / 1.8))
    return c


def w_bench(w):
    def fn(x, z):
        if z >= 10:
            if z == 16:
                return shade(pine(x, 3, 71), 1.08)
            return pine(x, 16 - int(z), 71)
        if x % 64 in (4, 5, 6, 7, 56, 57, 58, 59):                 # the legs, in red-lead
            return shade(PRIMER, 0.9 + 0.08 * h32(x, int(z), 72))
        return (44, 40, 36)
    w.fill(w.z0, w.bot, fn)


def primer_blotch(im, seed, amount=0.035):
    """Primer laid on by hand: a slow unevenness, no shine."""
    for y in range(im.h):
        for x in range(im.w):
            f = 1 + amount * (math.sin(x * 0.11 + y * 0.05 + seed) * math.sin(y * 0.07 - x * 0.03 + seed * 2))
            p = im.px[y * im.w + x]
            p[:3] = shade(p[:3], f)


def shelter_img():
    """The shelter's ribbed sheet in red-lead primer, not yet painted; a chalk tick on it."""
    im = gfx_square.sheet(341, paint=PRIMER, aged=False)
    primer_blotch(im, 3)
    chalk = (236, 232, 222)
    for k in range(4):                                              # the tick: down, then up and on
        blend(im, 38 + k, 70 + k, chalk, 0.85)
        blend(im, 38 + k, 71 + k, chalk, 0.5)
    for k in range(9):
        blend(im, 42 + k, 73 - k, chalk, 0.85)
        blend(im, 42 + k, 74 - k, chalk, 0.45)
    return im


def w_shelter(w):
    from_img(w, cached("shelter", shelter_img), 128)


def spangle(im, seed, x1, y1, x2, y2, amount=0.05, n=None):
    """Galvanising's crystals: patches of a slightly different grey, edge to edge (wrapping across the tile)."""
    r = random.Random(seed)
    w, h = x2 - x1, y2 - y1
    pts = [(r.uniform(0, w), r.uniform(0, h), r.uniform(-1, 1)) for _ in range(n or max(8, w * h // 40))]
    for y in range(y1, y2):
        for x in range(x1, x2):
            best, t = 1e9, 0
            for px_, py_, tt in pts:
                dx = abs(x - x1 - px_)
                dx = min(dx, w - dx)
                dy = abs(y - y1 - py_)
                dy = min(dy, h - dy)
                d = dx * dx + dy * dy * 1.3
                if d < best:
                    best, t = d, tt
            p = im.px[y * im.w + x]
            p[:3] = shade(p[:3], 1 + amount * t)


def kiosk_img():
    """The kiosk's ribbed sheet in grey primer, its shutter down in bare galvanised slats with the maker's paper
    label still on it."""
    im = gfx_square.sheet(331, paint=GREY, aged=False)
    primer_blotch(im, 5, 0.03)
    im.rect(0, 30, 64, 34, shade(GREY, 0.66))
    im.rect(0, 92, 64, 96, shade(GREY, 0.66))
    for y in range(34, 92):
        f = (1.1, 1.02, 0.94, 0.76)[(y - 34) % 4]
        for x in range(64):
            im.set(x, y, shade(GALV, f))
    spangle(im, 332, 0, 34, 64, 92, 0.06)
    im.rect(0, 87, 64, 92, shade(GALV, 0.82))
    im.rect(30, 88, 34, 91, (64, 64, 68))
    label = (240, 238, 228)                                         # the maker's label
    im.rect(41, 75, 53, 83, (120, 120, 122))
    im.rect(40, 74, 52, 82, label)
    im.rect(42, 76, 50, 77, (40, 60, 120))
    for y in (78, 80):
        im.rect(42, y, 42 + 4 + (y % 3) * 2, y + 1, (110, 110, 116))
    return im


def w_kiosk(w):
    from_img(w, cached("kiosk", kiosk_img), 128)


def lime_img():
    return bricks(64, 64, LIME, WHITE_MORTAR, 321, var=(0.95, 1.04))


def w_brick(w, F=0):
    """The depot's sand-lime brick, new, crisp white mortar; no dado yet: a blue chalk line snapped at F + 48,
    and the level's mark by it."""
    lime = cached("lime", lime_img)

    def fn(x, z):
        p = lime.px[(int(-z) % 64) * 64 + x]
        return (p[0], p[1], p[2])
    w.fill(w.z0, w.bot, fn)
    line = F + 48
    for c in range(w.w):
        x = (w.shift + c) % 64
        w.at(c, line, CHALK_BLUE, 0.7 + 0.25 * h32(x, 1, 81))
        for dz in (-2, -1, 1, 2, 3):                                # the chalk's dust, flicked off the string
            if h32(x, dz, 82) < 0.08:
                w.at(c, line + dz, CHALK_BLUE, 0.18)
        u = (x - 22) % 64                                           # the level's mark: a triangle on the line
        if u < 7:
            for dz in range(1, 6):
                if dz == 5 or abs(u - 3) == round((dz - 1) * 0.75):
                    w.at(c, line + dz, CHALK_BLUE, 0.8)


def w_wood(w):
    def fn(x, z):
        k = int(z)
        if k % 8 == 0:
            return shade(PINE, 0.62)
        return pine(x, (-k) % 64, 91)
    w.fill(w.z0, w.bot, fn)


WALLS = {"QF": w_fence, "MS": w_museum, "MW": w_museum_window, "BE": w_bench, "SS": w_shelter, "KS": w_kiosk,
         "DB": w_brick, "BW": w_wood}


# --- the canopies' edges: gfx_square.fascia's layout, the word stencilled ---------------------------------------
def fascia(word, paint, ink, seed, sign=False, board=False, w=64):
    im = Img(w, 16, paint)
    if board:                                                       # a bare board: pine, its grain along it
        for y in range(16):
            for x in range(w):
                im.set(x, y, pine(x, y + 2, seed, knots=False))
    else:
        im.noise(3, seed)
        primer_blotch(im, seed, 0.03)
    im.rect(0, 0, w, 1, shade(paint, 1.15))
    im.rect(0, 14, w, 16, shade(paint, 0.5))
    n = len(word) * 6 - 1
    x = w // 2 - n // 2 + (7 if sign else 0)
    if sign:                                                        # the stop's own sign: a black A on yellow
        im.rect(x - 14, 2, x - 3, 13, (226, 186, 40))
        im.frame(x - 14, 2, x - 3, 13, (30, 28, 24), 1)
        gfx.text(im, "A", x - 11, 5, (30, 28, 24), 1)
    spray(img_put(im, x, 5), stencil_mask(word, 1), ink, seed, 0.1)
    return im


EDGES = {
    "MF": lambda: fascia("MUSEUM", PINE, INK, 353, board=True),
    "SF": lambda: fascia("BUS STOP", GREY, INK, 351, sign=True),
    "KF": lambda: fascia("PRESS", GREY, INK, 352),
    "DF": lambda: fascia("DEPOT", GREY, INK, 354, w=gfx_square.DEPOT_FASCIA_W),
}


# === flats ======================================================================================================
def f_asphalt():
    """Jet black, rolled this week: the roller's bands, the chippings' sparkle, nothing else."""
    im = Img(64, 64, (38, 38, 42))
    for y in range(64):
        for x in range(64):
            band = 1 + 0.035 * math.cos((x + 3) / 64 * 2 * math.pi * 3)
            im.set(x, y, shade((38, 38, 42), band * (0.95 + 0.1 * h32(x, y, 401))))
    r = random.Random(402)
    for _ in range(50):
        x, y = r.randrange(64), r.randrange(64)
        im.set(x, y, (64, 64, 68) if r.random() < 0.5 else (54, 54, 60))
    for _ in range(5):
        im.set(r.randrange(64), r.randrange(64), (96, 96, 100))
    return im


def f_slabs():
    """Slabs just laid, pale and clean, yellow sand still brushed into the joints."""
    im = Img(64, 64, (196, 192, 178))
    im.noise(3, 411)
    for sx in (0, 32):
        for sy in (0, 32):
            t = 0.97 + 0.05 * h32(sx, sy, 412)
            for y in range(sy, sy + 32):
                for x in range(sx, sx + 32):
                    p = im.px[y * 64 + x]
                    p[:3] = shade(p[:3], t)
    for i in (0, 32):
        for k in range(64):
            for d, a in ((0, 1.0), (1, 0.85), (2, 0.18), (-1, 0.18)):
                c = shade(SAND, 0.9 + 0.15 * h32(k, i + d, 413))
                blend(im, (i + d) % 64, k, c, a * (0.8 + 0.2 * h32(k, d, 414)))
                blend(im, k, (i + d) % 64, c, a * (0.8 + 0.2 * h32(d, k, 415)))
    r = random.Random(416)
    for _ in range(40):                                             # sand left on the slabs
        blend(im, r.randrange(64), r.randrange(64), SAND, 0.35)
    return im


def f_bench():
    im = Img(64, 64, (44, 40, 36))
    for y0 in range(0, 64, 8):
        for y in range(y0, y0 + 6):
            for x in range(64):
                c = pine(x, y - y0 + 1 + y0, 421)
                im.set(x, y, shade(c, 1.08 if y == y0 else 1.0))
    for x in (6, 57):
        for y0 in range(0, 64, 8):
            im.set(x, y0 + 3, (110, 110, 112))
    return im


def f_soffit():
    """Under a canopy: bare galvanised sheet, ribbed."""
    im = Img(64, 64)
    for x in range(64):
        f = (1.04, 1.0, 0.94, 0.86)[x % 8 // 2]
        for y in range(64):
            im.set(x, y, shade(GALV, f * 0.92))
    spangle(im, 431, 0, 0, 64, 64, 0.06)
    return im


def f_depot():
    """Fresh pale concrete, floated smooth, the setting-out chalked on it; no oil."""
    base = (194, 190, 180)
    im = Img(64, 64, base)
    for y in range(64):
        for x in range(64):
            sw = math.sin(math.hypot(x - 20, y - 70) * 0.35) * math.sin(math.hypot(x - 60, y + 10) * 0.29)
            im.set(x, y, shade(base, 0.985 + 0.015 * sw + 0.02 * h32(x, y, 441)))
    for k in range(64):                                             # the setting-out: chalk lines and a cross
        blend(im, k, 22, (120, 146, 200), 0.32 + 0.12 * h32(k, 1, 442))
        blend(im, 44, k, (120, 146, 200), 0.32 + 0.12 * h32(k, 2, 443))
    for d in range(-3, 4):
        blend(im, 44 + d, 22 + d, (110, 136, 196), 0.45)
        blend(im, 44 + d, 22 - d, (110, 136, 196), 0.45)
    return im


def f_roof():
    """A new bus's roof from above: clean cream, crisp seams, the hatch."""
    im = Img(64, 64, (236, 228, 204))
    im.noise(2, 451)
    for x in (0, 32):
        im.rect(x, 0, x + 1, 64, (206, 198, 172))
    im.frame(18, 20, 46, 44, (204, 196, 170), 2)
    im.rect(20, 22, 44, 23, (246, 240, 220))
    return im


def f_wood():
    im = Img(64, 64)
    for y in range(64):
        for x in range(64):
            im.set(x, y, shade(PINE, 0.62) if y % 8 == 0 else pine(x, y, 461))
    return im


FLATS = {"AS": f_asphalt, "PV": f_slabs, "BE": f_bench, "SC": f_soffit, "OC": f_depot, "RF": f_roof, "BW": f_wood}


# === pictures (drawn at twice the size: every height in half units) ==============================================
def ply(c, z, seed):
    g = 0.955 + 0.045 * math.sin(c * 0.21 + 2.8 * math.sin(z * 0.031 + c * 0.017 + seed))
    g *= 0.985 + 0.03 * h32(c // 2, z // 7, seed)
    return shade(PLY, g)


def board(p, c1, ztop, c2, zbot, seed, nails=None):
    """A sheet of unpainted plywood nailed up: its shadow, its grain, a darker cut edge, four nails."""
    p.rect(c1 + 3, ztop - 3, c2 + 3, zbot - 3, (0, 0, 0), 0.25)
    for z in range(ztop, zbot, -1):
        for c in range(c1, c2):
            p.at(c, z, ply(c, z, seed))
    p.frame(c1, ztop, c2, zbot, shade(PLY, 0.78), 1)
    p.rect(c1, zbot + 2, c2, zbot, shade(PLY, 0.7))
    for (c, z) in nails or ((c1 + 5, ztop - 5), (c2 - 6, ztop - 5), (c1 + 5, zbot + 6), (c2 - 6, zbot + 6)):
        p.disc(c + 0.5, z - 0.5, 2.0, (78, 78, 82))
        p.at(c, z, (170, 170, 176))


def fit(it, room):
    """A line as large as it goes in `room`: the wide face at its size, else the narrow face, else smaller."""
    kind, text, col, k = it
    for kk in range(k, 0, -1):
        for face in ("w", "n"):
            if width(text, kk, face) <= room:
                return (kind, text, col, kk, face)
    return (kind, text, col, 1, "n")


def column(p, cx, ztop, zbot, items, room, seed):
    """Items from ztop down to zbot, the room left shared between them: ("s"|"t", text, colour, k) stencilled or
    typed; ("rule", thickness, colour, half-width); ("gap", height)."""
    items = [fit(it, room) if it[0] in ("s", "t") else it for it in items]
    used = sum(it[3] * 5 if it[0] in ("s", "t") else it[1] for it in items)
    extra = (ztop - zbot - used) / (len(items) + 1)
    z = ztop - extra
    for n, it in enumerate(items):
        if it[0] == "s":
            stencil_wall(p, it[1], cx, int(z), it[2], it[3], it[4], seed + n)
            z -= it[3] * 5
        elif it[0] == "t":
            typed_wall(p, it[1], cx, int(z), it[2], it[3], it[4], seed + n)
            z -= it[3] * 5
        else:
            if it[0] == "rule":
                hw = it[3]
                for c in range(cx - hw, cx + hw):
                    for dz in range(it[1]):
                        p.at(c, int(z) - dz, it[2], 0.86 + 0.14 * h32(c, dz, seed))
            z -= it[1]
        z -= extra


def poster(p, ht, items, seed):
    """A plywood board 48 wide, `ht` high, its foot 40 up, its words stencilled on it."""
    cx = p.w // 2
    foot = 2 * 40
    c1, c2 = cx - 52, cx + 52
    board(p, c1, foot + 2 * ht, c2, foot, seed)
    column(p, cx, foot + 2 * ht - 10, foot + 10, items, 2 * 52 - 12, seed)
    return c1, c2, foot


def p_notice(p, spec):
    """A typed sheet pinned to a plywood board, a round stamp on it."""
    w = spec["words"]                    # THE INSTITUTE / NOTICE / LINE 6 CLOSED / TOMORROW / FROM A QUARTER TO
    cx = p.w // 2
    foot, ht = 80, 2 * 72
    c1, c2 = cx - 52, cx + 52
    board(p, c1, foot + ht, c2, foot, 501)
    s1, s2, st, sb = c1 + 9, c2 - 9, foot + ht - 9, foot + 12     # the sheet
    p.rect(s1 + 2, st - 2, s2 + 2, sb - 2, (0, 0, 0), 0.2)
    for z in range(st, sb, -1):
        for c in range(s1, s2):
            p.at(c, z, shade(PAPER, 0.98 + 0.03 * h32(c, z, 502)))
    for c, z in ((s1 + 3, st - 3), (s2 - 4, st - 3), (s1 + 3, sb + 4), (s2 - 4, sb + 4)):
        p.disc(c + 0.5, z - 0.5, 2.2, (196, 160, 64))               # drawing pins
        p.at(c, z, (240, 220, 150))
    column(p, cx, st - 8, sb + 6, [("t", w[0], TYPE, 1), ("t", w[1], TYPE, 2), ("rule", 1, TYPE, 30),
                                   ("t", w[2], TYPE, 1), ("t", w[3], TYPE, 2), ("t", w[4], TYPE, 1)], s2 - s1 - 8, 503)
    sx, sz = s2 - 17, sb + 20                                       # the stamp, struck a little askew
    violet = (86, 66, 150)
    for z in range(sz - 15, sz + 16):
        for c in range(sx - 15, sx + 16):
            d = math.hypot(c + 0.5 - sx, z - 0.5 - sz)
            if 12 <= d <= 14 or 8.5 <= d <= 9.5:
                p.at(c, z, violet, 0.55 * (0.6 + 0.4 * h32(c, z, 504)))
            elif d < 8 and abs(z - sz) <= 1 and abs(c - sx) <= 6:
                p.at(c, z, violet, 0.5 * (0.6 + 0.4 * h32(c, z, 505)))
    for i in range(24):                                             # the ring's lettering, as dots
        a = i / 24 * 2 * math.pi + 0.3
        if i % 6:
            p.at(int(sx + 11 * math.cos(a)), int(sz + 11 * math.sin(a)), violet, 0.5)


def p_bill(p, spec):
    the, opera = spec["words"][0].split(" ", 1)                     # THE OPERA / TONIGHT AT 7
    tonight, at = spec["words"][1].split(" ", 1)
    poster(p, 80, [("s", the, INK, 2), ("s", opera, BLUE, 3), ("rule", 2, INK, 40), ("s", tonight, INK, 2),
                   ("s", at, INK, 3)], 511)


def p_museum(p, spec):
    w = spec["words"]                    # MUSEUM / NATURAL HISTORY / OPEN DAILY / 10 TO 5
    poster(p, 80, [("s", w[0], BLUE, 2), ("s", w[1], INK, 1), ("rule", 2, INK, 40), ("rule", 6, PLY, 1),
                   ("rule", 2, INK, 40), ("s", w[2], INK, 1), ("s", w[3], INK, 2)], 512)


def p_planet(p, spec):
    w = spec["words"]                    # PLANETARIUM / THE NIGHT SKY / DAILY AT 6
    daily, at = w[2].split(" ", 1)
    poster(p, 80, [("s", w[0], BLUE, 2), ("s", w[1], INK, 1), ("rule", 2, INK, 40), ("s", daily, INK, 2),
                   ("s", at, INK, 3)], 513)


def p_hotel(p, spec):
    stay, name, line, door = spec["words"]                          # STAY AT THE / GRAND HOTEL / LINE 1 / TO THE DOOR
    grand, hotel = name.split(" ", 1)
    poster(p, 72, [("s", stay, INK, 1), ("s", grand, INK, 2), ("s", hotel, BLUE, 3), ("rule", 2, INK, 40),
                   ("s", line, INK, 2), ("s", door, INK, 1)], 514)


def p_paper(p, spec):
    """The kiosk's glazed board (new pine), the day's paper in it, its masthead plain black."""
    date, head = spec["words"]           # THE 14TH / THE INSTITUTE: TOMORROW
    cx = p.w // 2
    ztop, zbot = 2 * 102, 2 * 42
    c1, c2 = cx - 56, cx + 56
    p.rect(c1 + 2, ztop - 2, c2 + 2, zbot - 2, (0, 0, 0), 0.25)
    for z in range(ztop, zbot, -1):
        for c in range(c1, c2):
            p.at(c, z, shade(pine(c, z % 64, 521, along=False), 0.95))
    p.frame(c1, ztop, c2, zbot, shade(PINE, 0.7), 1)
    p.frame(c1 + 5, ztop - 5, c2 - 5, zbot + 5, shade(PINE, 0.72), 1)
    n1, n2, nt, nb = c1 + 6, c2 - 6, ztop - 6, zbot + 6
    p.rect(n1, nt, n2, nb, (238, 236, 226))
    p.rect(n1 + 5, nt - 4, n2 - 5, nt - 16, INK)                    # the masthead: plain black
    p.rect(n1 + 4, nt - 19, n2 - 4, nt - 20, INK)
    narrow_x = n2 - 4 - narrow_width(date, 2)
    for (x, y) in stencil_mask(date, 2, "n", bridged=False):
        p.at(narrow_x + x, nt - 23 - y, INK)
    p.rect(n1 + 4, nt - 35, n2 - 4, nt - 36, INK)
    first, second = " ".join(head.split(" ", 2)[:2]), head.split(" ", 2)[2]
    for s, k, z in ((first, 1, nt - 41), (second, 2, nt - 51)):
        x0 = cx - text_width(s, k) // 2
        for (x, y) in stencil_mask(s, k, "w", bridged=False):
            p.at(x0 + x, z - y, INK)
    for col in range(3):
        a = n1 + 4 + col * ((n2 - n1 - 8) // 3)
        for z in range(nt - 67, nb + 3, -3):
            ln = (n2 - n1 - 8) // 3 - 4 - int(6 * h32(col, z, 11) if z % 15 == 0 else 0)
            p.rect(a, z, a + ln, z - 1, (128, 126, 122))
    for k in range(-40, 120):                                       # the glass: a sheen across it
        p.rect(n1 + k, nt - k, n1 + k + 10, nt - k - 1, (255, 255, 255), 0.12)


def p_nosmoke(p, spec):
    """NO SMOKING stencilled red straight on the brick."""
    no, smoking = spec["words"][0].split(" ")
    cx = p.w // 2
    ztop = 2 * (48 + 96)
    stencil_wall(p, no, cx, ztop - 2, STENCIL_RED, 3, "w", 531, 0.16)
    stencil_wall(p, smoking, cx, ztop - 22, STENCIL_RED, 2, "w", 532, 0.16)


def p_bays(p, spec):
    """The bay board: a new sheet of plywood, its rows stencilled."""
    w = spec["words"]                    # BAY 1, 10, BAY 2, 20
    cx = p.w // 2
    ztop, zbot = 2 * (48 + 112), 2 * (48 + 56)
    c1, c2 = cx - 112, cx + 112
    nails = [(c, z) for c in (c1 + 5, cx, c2 - 6) for z in (ztop - 5, zbot + 6)]
    board(p, c1, ztop, c2, zbot, 541, nails)
    rows = [(w[0], w[1]), (w[2], w[3]), ("", ""), ("", "")]
    rh = (ztop - zbot - 8) // 4
    div = cx + 28
    for k, (bay, line) in enumerate(rows):
        top = ztop - 4 - k * rh
        if k:
            for c in range(c1 + 10, c2 - 10):
                for dz in range(2):
                    p.at(c, top - dz, INK, 0.85 + 0.15 * h32(c, dz, 542))
        if bay:
            spray(wall_put(p, c1 + 16, top - (rh - 15) // 2), stencil_mask(bay, 3), INK, 543 + k)
            stencil_wall(p, line, div + (c2 - div) // 2, top - (rh - 15) // 2, BLUE, 3, "w", 545 + k)
    for z in range(ztop - 12, zbot + 10, -1):
        for dc in range(2):
            p.at(div + dc, z, INK, 0.85 + 0.15 * h32(dc, z, 547))


PICTURES = {"notice": p_notice, "bill": p_bill, "museum": p_museum, "planet": p_planet, "hotel": p_hotel,
            "paper": p_paper, "nosmoke": p_nosmoke, "bays": p_bays}


# === sprites ======================================================================================================
def s_tub():
    """A sapling staked in a square bed of fresh earth (a pine edging board before it), a paper tag on it."""
    im = sprite_img(34, 30)
    r = random.Random(601)
    earth = (92, 66, 46)
    for x in range(4, 30):                                          # the earth, heaped a little over the board
        top = 21 + int(1.5 * math.cos((x - 17) / 13 * 1.4) * -1 + r.uniform(0, 1.2))
        for y in range(top, 26):
            im.set(x, y, shade(earth, (1.15 if y == top else 1.0) * (0.85 + 0.25 * h32(x, y, 602))))
    for y in range(25, 30):                                         # the edging board
        for x in range(2, 32):
            im.set(x, y, shade(pine(x, y - 22, 603), 1.06 if y == 25 else 0.94 if y == 29 else 1.0))
    im.rect(2, 25, 3, 30, shade(PINE, 0.7))
    im.rect(31, 25, 32, 30, shade(PINE, 0.7))
    for y in range(1, 26):                                          # the stake, pale, a pointed cut at its top
        im.set(21, y, shade(PINE, 1.0))
        im.set(22, y, shade(PINE, 0.78))
    im.set(22, 1, (0, 0, 0, 0))
    bark = (104, 78, 56)                                            # the sapling: a thin stem, a lean
    stem = []
    for y in range(4, 24):
        x = 16 + int(round((24 - y) * 0.06))
        stem.append((x, y))
        im.set(x, y, bark)
    for (x0, y0, dx, n) in ((17, 9, 1, 4), (17, 7, -1, 5), (16, 13, -1, 4), (17, 12, 1, 3), (17, 5, 1, 3)):
        for k in range(n):
            im.set(x0 + dx * k, y0 - k // 2, bark)
    leaf = (118, 168, 70)
    for _ in range(26):                                             # few small leaves: it was planted last week
        x, y = r.uniform(11, 23), r.uniform(1, 12)
        if abs(x - 16.5) + abs(y - 6) * 0.9 < 7.5:
            im.set(int(x), int(y), shade(leaf, r.uniform(0.82, 1.15)))
    for y in (10, 18):                                              # the ties
        for x in range(17, 21):
            im.set(x, y, TWINE)
    im.set(13, 13, TWINE)                                           # the tag: a string, a paper label
    im.rect(12, 14, 15, 18, PAPER)
    im.set(13, 16, (120, 120, 130))
    return im, (17, 30)


def s_bin():
    """A new galvanised dustbin with its lid on and its label still on it."""
    im = sprite_img(18, 32)
    for y in range(8, 31):
        for x in range(2, 16):
            u = (x - 8.5) / 7
            f = 1.12 - 0.3 * u * u + (0.08 if u < -0.3 else -0.1 if u > 0.5 else 0)
            if y in (12, 21, 28):
                f *= 1.14
            elif y in (13, 22, 29):
                f *= 0.8
            im.set(x, y, shade(GALV, f * (0.96 + 0.08 * h32(x // 2, y // 3, 611))))
    im.rect(2, 30, 16, 32, shade(GALV, 0.7))
    for y in range(5, 9):                                           # the lid, a little domed, its handle
        for x in range(1 + (8 - y) // 2, 17 - (8 - y) // 2):
            im.set(x, y, shade(GALV, 1.15 if y == 5 else 1.0 if y < 8 else 0.78))
    im.rect(6, 3, 12, 4, shade(GALV, 0.85))
    im.rect(6, 3, 7, 5, shade(GALV, 0.85))
    im.rect(11, 3, 12, 5, shade(GALV, 0.85))
    for x in (1, 16):                                               # its two handles
        im.set(x, 10, shade(GALV, 0.7))
        im.set(x, 11, shade(GALV, 0.7))
    im.rect(5, 15, 12, 20, PAPER)                                   # the maker's label
    im.rect(5, 15, 12, 16, BLUE)
    im.rect(6, 17, 11, 18, (120, 120, 126))
    return im, (9, 32)


def s_stand():
    """The stop's post, its clock not yet shown: the head wrapped in brown paper and tied with string."""
    im = sprite_img(26, 100)
    im.rect(12, 20, 15, 100, PRIMER)
    im.rect(12, 20, 13, 100, shade(PRIMER, 1.2))
    im.rect(14, 20, 15, 100, shade(PRIMER, 0.8))
    im.rect(9, 96, 18, 100, shade(PRIMER, 0.8))
    cx, cy = 13, 11
    for y in range(0, 24):                                          # the parcel: the round head, a little lumpy,
        for x in range(1, 26):                                      # gathered at its neck
            d = math.hypot(x - cx, y - cy)
            rr = 10.8 + 0.7 * math.sin(math.atan2(y - cy, x - cx) * 5 + 1)
            neck = y >= 20 and abs(x - cx) <= 3 - (y - 20) // 2
            if d <= rr or neck:
                lit = 1.12 - 0.22 * (x - cx + (y - cy) * 0.6) / 12
                crease = 0.85 if (x * 3 + y * 2) % 11 == 0 or (x * 2 - y * 3) % 13 == 0 else 1.0
                im.set(x, y, shade(KRAFT, lit * crease * (0.95 + 0.08 * h32(x, y, 621))))
    for y in range(1, 22):                                          # the string, twice round, a bow at the neck
        im.set(cx, y, TWINE)
    for x in range(3, 24):
        im.set(x, cy, TWINE)
    for (x, y) in ((11, 21), (10, 22), (15, 21), (16, 22), (12, 23), (14, 23)):
        im.set(x, y, TWINE)
    return im, (13, 100)


def s_kit():
    """A wooden cable drum standing on its flange, black cable on it, two tins of paint on top."""
    im = sprite_img(32, 30)
    for y in range(25, 30):                                         # the bottom flange: planks' edges
        for x in range(1, 31):
            im.set(x, y, shade(pine(y, x, 631, along=False, knots=False), 1.0 if y > 25 else 1.1))
    for y in range(15, 25):                                         # the cable wound on the core
        for x in range(5, 27):
            u = (x - 16) / 11
            f = (1.4 if y % 2 == 0 else 1.0) * (1.1 - 0.35 * u * u)
            im.set(x, y, shade((34, 34, 36), f))
    for y in range(12, 15):                                         # the top flange
        for x in range(1, 31):
            im.set(x, y, shade(pine(y, x, 632, along=False, knots=False), 1.12 if y == 12 else 0.95))
    for x in (4, 27):                                               # its bolts
        im.set(x, 13, (90, 90, 96))
        im.set(x, 27, (90, 90, 96))
    for x0, top, band in ((5, 4, BLUE), (17, 5, PRIMER)):           # two tins: grey tinplate, paper labels
        for y in range(top, 12):
            for x in range(x0, x0 + 8):
                f = 1.15 if x == x0 + 1 else 0.78 if x == x0 + 7 else 1.0
                im.set(x, y, shade((176, 178, 182), f))
        im.rect(x0, top + 2, x0 + 8, top + 6, PAPER)
        im.rect(x0, top + 3, x0 + 8, top + 5, band)
        im.rect(x0, top, x0 + 8, top + 1, (206, 208, 212))
        im.set(x0 + 1, top - 1, (120, 120, 126))                    # the wire handle
        im.set(x0 + 6, top - 1, (120, 120, 126))
        im.rect(x0 + 2, top - 2, x0 + 6, top - 1, (120, 120, 126))
    return im, (16, 30)


SPRITES = {"tub": s_tub, "bin": s_bin, "stand": s_stand, "kit": s_kit}


# === the sky ======================================================================================================
def SKY(base):
    """A pale, high morning: thin streaks of cloud, a haze towards the horizon, the sun where AJ22SKY has it; in the
    lowest rows the far town (look 1's roofs and poplars) still going up: two tower cranes and the bare frames of
    unfinished blocks, pale with distance. Wraps at 1024."""
    W, H = base.w, base.h
    top, low = (104, 146, 204), (214, 224, 232)
    im = Img(W, H)
    for y in range(H):
        c = mix(top, low, (y / (H - 1)) ** 1.25)
        im.px[y * W:(y + 1) * W] = [[c[0], c[1], c[2], 255] for _ in range(W)]
    r = random.Random(3301)
    for _ in range(34):                                             # cirrus: long thin streaks, fibrous
        cx, cy = r.randrange(W), r.uniform(20, 170)
        ln, th = r.uniform(80, 280), r.uniform(1.5, 5)
        a0, tilt = r.uniform(0.18, 0.42), r.uniform(-0.08, 0.08)
        for dx in range(int(-ln / 2), int(ln / 2)):
            t = dx / (ln / 2)
            env = (1 - t * t) ** 1.5
            yc = cy + dx * tilt + 3 * math.sin(dx * 0.02 + cx)
            for dy in range(int(-th * 2), int(th * 2) + 1):
                y = int(yc + dy)
                if not 0 <= y < H:
                    continue
                v = abs(dy) / th
                if v > 2:
                    continue
                fib = 0.65 + 0.35 * math.sin(dx * 0.31 + dy * 1.7 + cx)
                a = a0 * env * math.exp(-v * v) * fib
                p = im.px[y * W + (cx + dx) % W]
                p[:3] = mix(p[:3], (248, 250, 252), a)
    sx, sy = 300, 150                                               # the sun, softened by the haze
    for y in range(sy - 70, sy + 71):
        for x in range(sx - 70, sx + 71):
            d = math.hypot(x - sx, y - sy)
            if d < 70 and 0 <= y < H:
                p = im.px[y * W + x % W]
                p[:3] = mix(p[:3], (255, 250, 232), 1 if d < 8 else 0.5 * (1 - d / 70) ** 2.2)
    for y in range(H - 80, H):                                      # the haze
        f = ((y - (H - 80)) / 80) ** 1.6 * 0.55
        for x in range(W):
            p = im.px[y * W + x]
            p[:3] = mix(p[:3], (228, 228, 222), f)
    # --- the far town: look 1's skyline (the same seed: the same roofs, the same poplars), then what is going up
    hgt = [0] * W
    kind = [0] * W
    rr = random.Random(2290)
    x = 0
    while x < W:
        wd = rr.randrange(24, 90)
        ht = rr.randrange(5, 14)
        pitched = rr.random() < 0.3
        for i in range(wd):
            xx = (x + i) % W
            h = ht + (min(i, wd - 1 - i) // 3 if pitched else 0)
            hgt[xx] = max(hgt[xx], min(h, ht + 5))
        x += wd + rr.randrange(0, 30)
    for _ in range(16):
        cx, ht, half = rr.randrange(W), rr.randrange(14, 22), rr.uniform(2.2, 3.4)
        for i in range(-4, 5):
            xx = (cx + i) % W
            for h in range(ht):
                f = h / ht
                if abs(i) <= half * math.sin(math.pi * min(1, f * 1.1 + 0.08)):
                    if h >= hgt[xx]:
                        hgt[xx] = h + 1
                        kind[xx] = 1
    far = (150, 160, 176)
    mask = {}                                                       # (x, h) -> alpha of what stands there

    def put(xx, h, a):
        xx %= W
        if 0 <= h < 24:
            mask[(xx, h)] = max(mask.get((xx, h), 0), a)
    for xx in range(W):
        for h in range(hgt[xx]):
            put(xx, h, 0.55 if kind[xx] != 1 else 0.5)
    for x0, wd, floors in ((96, 46, 6), (448, 38, 5), (540, 30, 6), (872, 52, 5)):   # bare frames of new blocks
        ht = floors * 3 + 1
        for i in range(wd + 1):
            for h in range(ht):
                if i % 5 == 0 or h % 3 == 0:                        # columns and floor slabs, the sky between
                    put(x0 + i, h, 0.5)
                elif h < 4 or (i < 10 and h < ht - 3):              # the lowest storeys and one end walled in
                    put(x0 + i, h, 0.42)
    for mx, jib, side in ((150, 54, 1), (500, 46, -1)):            # two tower cranes
        for h in range(23):                                         # the mast, a lattice
            put(mx, h, 0.62)
            put(mx + 1, h, 0.62 if h % 2 else 0.35)
        for i in range(-12 if side > 0 else -jib, jib + 1 if side > 0 else 13):
            put(mx + i, 21, 0.6)                                    # the jib and the counter-jib
            if (i * side) > 0 and i % 2 == 0:
                put(mx + i, 20, 0.3)
        for i in range(3):                                          # the counterweight, the cab
            for h in (19, 20):
                put(mx - side * (9 + i), h, 0.68)
        put(mx + 2 * side, 20, 0.6)
        put(mx + 2 * side, 19, 0.6)
        hook = mx + side * (jib - 14)
        for h in range(12, 21):                                     # the hook's line, a load on it
            put(hook, h, 0.4)
        for i in (-1, 0, 1):
            put(hook + i, 11, 0.55)
        put(mx, 22, 0.62)
        put(mx, 23, 0.5)                                            # the top of the mast's head
    for (xx, h), a in mask.items():
        y = H - 1 - h
        p = im.px[y * W + xx]
        p[:3] = mix(p[:3], far, a * (0.92 + 0.16 * h32(xx // 3, h // 2, 31)))
    return im


# === the buses: delivered this week ===============================================================================
def BUS(im, livery, part, seed):
    """Over gfx_dayreturn's pieces: a paper taped inside one window of a side piece, a yellow chalk delivery mark on
    the black skirt of another, a paper strip across the top of the windscreen and of the back window."""
    v = seed - (2200 if livery == "E" else 2300)
    strip = (240, 238, 226)
    if part == "side" and v == 1:                                   # a sheet taped inside the glass
        for y in range(52, 72):
            for x in range(38, 52):
                blend(im, x, y, mix(strip, (150, 190, 222), 0.12), 0.95)
        for y in range(56, 70, 3):
            for x in range(40, 40 + 6 + (y * 7) % 5):
                blend(im, x, y, (80, 80, 96), 0.7)
        im.rect(40, 54, 50, 55, (60, 60, 80))
        for (x, y) in ((37, 51), (50, 51), (37, 70), (50, 70)):     # tape at its corners
            for dx in range(3):
                blend(im, x + dx, y + dx // 2, (232, 222, 170), 0.6)
    if part == "side" and v == 3:                                   # the delivery mark in yellow chalk
        chalk = (236, 214, 84)
        for (x, y) in stencil_mask("14", 1):
            blend(im, 20 + x, 136 + y, chalk, 0.85)
        for x in range(17, 30):
            blend(im, x, 142, chalk, 0.7)
        for k in range(3):
            blend(im, 32 + k, 139 + k, chalk, 0.8)
        for k in range(6):
            blend(im, 35 + k, 141 - k, chalk, 0.8)
    if part in ("front", "back"):                                   # a paper strip across the top of the glass
        x1, x2, y1 = (14, 130, 40) if part == "front" else (30, 114, 44)
        for y in range(y1, y1 + 6):
            for x in range(x1, x2):
                blend(im, x, y, shade(strip, 0.97 + 0.04 * h32(x, y, seed)), 0.95)
        for x in range(x1 + 6, x2 - 6, 5):
            if h32(x, 1, seed) < 0.7:
                im.rect(x, y1 + 2, x + 3, y1 + 4, (70, 80, 120))
