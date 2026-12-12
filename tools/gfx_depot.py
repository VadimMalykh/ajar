"""The bus depot's street range: the front of the garage over the depot's wall in the lane behind the bus stop (task
map30-depot, 2026-12-13; Vadim in MAP30's lane: "houses cannot be there - ther's bus depot"). Drawn once for every map
that has the depot's yard behind that wall (MAP30 now; MAP22 and MAP29 later): tools/ajarmap.py depot_front() and
depot_piece() lay it.

The range is the depot's own sand-lime brick (the brick of its wall under the porch: gfx_look22_1's LIME by day,
gfx_square's AJQB forty years on), in bays of 128 between brick piers 32 wide (each picture a bay from the middle of
one pier to the middle of the next: the piers stand at every 128 of the wall's coordinate, over the gate's channels):
one tall steel workshop window a bay under a segmental brick arch with a stone keystone, on a stone sill, from 176
to 400 (6 panes across, 9 up); over the windows plain brick with a recessed panel a bay, and over the bus gate the
name on a deep green enamelled board; at the top a corbelled brick cornice (three stepped courses and a dentil course)
under a stone coping; a stone band at the foot. Every picture 368 high, its row 0 at 512 (a front from a house's foot
at 144 to the sky's edge at 512, top-pegged).

Names (<t>: 0 by day, THEN and BEFORE; nothing forty years on, NOW; AFTER after30's pass makes AJ30ABD* of NOW's):
  AJBDA<t>, AJBDB<t>, AJBDC<t>  128  a bay; three, their glass different (a pane tilted open, panes catching the
                                     sky; NOW panes broken and boarded in other places): the bay k of the wall (its
                                     west pier at 128 k) is "ABC"[k % 3]
  AJBDS<t>                       384  three bays (C, A, B: MAP30's order over its gate) with the board BUS DEPOT
                                     over their windows: one piece, laid exact, centred over the bus gate
  AJBDP<t>                       112  the porch's bay: the front of a bay that stands forward of the range over the
                                     depot's porch, a corner pier each side and a narrower window between
  AJBDQ<t>                        64  that bay's side: brick, a pier at each end, the cornice and the band round it
"""
import math
import random

from gfx import Img, shade, text
from gfx_power import h32
import gfx_look22_1 as DAYLOOK
import gfx_square

H = 368                         # 512 less 144
BAY = 128
PIER = 16                       # half a pier at each end of a bay
COPING, CORNICE, SIGN_TOP = 7, 44, 112      # rows: the coping's foot, the cornice's foot, the windows' zone's top
SILL, BAND = 326, 360           # the sill's top row, the stone band's
SPRING, CROWN = 128, 116        # the arch's springing row and its crown (the opening's top in the middle)
RING = 10                       # the arch's ring, radially

DAY = dict(brick=DAYLOOK.LIME, stone=(196, 192, 180), glass=(66, 78, 92), sky=(140, 156, 170), bar=(206, 210, 204),
           green=(36, 92, 62), cream=DAYLOOK.CREAM, dark=(30, 32, 36))
NOW = dict(brick=gfx_square.LIME, stone=(150, 146, 136), glass=(30, 36, 58), sky=(48, 56, 82), bar=(150, 150, 140),
           green=(62, 98, 80), cream=(204, 196, 168), dark=(10, 10, 12))
VARIANTS = "ABC"


def brick_at(x, y, base, seed, period=BAY):
    """The brick of the wall at column x, row y of a picture (stretcher bond, 16 by 8, the courses from the top; the
    same brick wherever the picture is cut, repeating every `period`)."""
    row = y // 8
    off = 8 if row % 2 else 0
    if y % 8 == 7 or (x + off) % 16 == 15:
        return shade(base, 0.8 + 0.04 * h32(x, y, seed + 1))
    col = ((x + off) // 16) % (period // 16)
    return shade(base, 0.9 + 0.14 * h32(col, row, seed) + 0.03 * h32(x, y, seed + 2))


def smooth(x, y, cw, ch, seed, period):
    """Value noise in [0, 1): h32 on a lattice cw by ch, read bilinearly (repeating every `period` across)."""
    i, j = x // cw, y // ch
    fx, fy = (x % cw) / cw, (y % ch) / ch
    n = max(1, period // cw)
    a, b = h32(i % n, j, seed), h32((i + 1) % n, j, seed)
    c, d = h32(i % n, j + 1, seed), h32((i + 1) % n, j + 1, seed)
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    return (a + (b - a) * fx) * (1 - fy) + (c + (d - c) * fx) * fy


class Bay:
    """A bay's picture (or the porch bay's front, or its side): the layers painted in turn."""

    def __init__(self, w, look, seed, piers=(0, None), window=(24, 104)):
        self.w, self.L, self.seed = w, look, seed
        self.im = Img(w, H)
        self.piers = [(0, PIER), (w - PIER, w)] if piers else []
        self.win = window
        L = look
        for y in range(H):
            for x in range(w):
                self.im.set(x, y, brick_at(x, y, L["brick"], seed))

    def px(self, x, y):
        return tuple(self.im.px[y * self.w + x][:3])

    def mul(self, x, y, f):
        if 0 <= x < self.w and 0 <= y < H:
            self.im.set(x, y, shade(self.px(x, y), f))

    def mix(self, x, y, c, f):
        if 0 <= x < self.w and 0 <= y < H:
            p = self.px(x, y)
            self.im.set(x, y, tuple(int(p[i] + (c[i] - p[i]) * f) for i in range(3)))

    # --- the parts ------------------------------------------------------------------------------------------------
    def piers_(self):
        """The piers stand forward of the wall: a lighter face, a lit edge on their left, a shadow cast on the wall to
        the right of each."""
        for x1, x2 in self.piers:
            for y in range(CORNICE, BAND):
                for x in range(x1, x2):
                    self.mul(x, y, 1.05)
                if x1 > 0:
                    self.mul(x1, y, 1.12)                       # the pier's lit edge
                if x2 < self.w:
                    for k in range(3):
                        self.mul(x2 + k, y, (0.62, 0.74, 0.86)[k])   # its shadow on the wall
            for x in range(x1, x2):                             # the pier dies into the cornice: a shadow under it
                self.mul(x, CORNICE, 0.7)

    def cornice(self):
        """Corbelled brick: three stepped courses and a dentil course, each step's shadow under it; a stone coping."""
        L, w = self.L, self.w
        st = L["stone"]
        for x in range(w):
            for y in range(COPING):
                c = shade(st, 1.18 if y == 0 else 0.62 if y == COPING - 1 else 1.0 + 0.03 * h32(x, y, 5))
                if x % 32 == 31 and 0 < y < COPING - 1:
                    c = shade(st, 0.7)                          # the coping stones' joints
                self.im.set(x, y, c)
            for y in range(COPING, COPING + 2):
                self.mul(x, y, 0.5)                             # the coping's shadow
            for y in range(9, 17):
                self.mul(x, y, 1.07)                            # course A, furthest out
            for y in (17, 18):
                self.mul(x, y, 0.55 if y == 17 else 0.7)
            for y in range(19, 26):                             # the dentils: headers with gaps between
                if x % 12 >= 8:
                    self.mul(x, y, 0.42 if y < 21 else 0.5)
                else:
                    self.mul(x, y, 1.04)
                    if x % 12 == 0:
                        self.mul(x, y, 1.1)
            for y in (26, 27):
                self.mul(x, y, 0.6)
            for y in range(28, 36):
                self.mul(x, y, 1.03)                            # course B
            self.mul(x, 36, 0.62)
            self.mul(x, 37, 0.78)
            self.mul(x, CORNICE - 1, 0.82)

    def band(self):
        st = self.L["stone"]
        for x in range(self.w):
            for y in range(BAND, H):
                c = shade(st, 1.14 if y == BAND else 0.7 if y == H - 1 else 0.96 + 0.05 * h32(x, y, 7))
                if x % 48 == 47 and BAND < y < H - 1:
                    c = shade(st, 0.72)
                self.im.set(x, y, c)

    def panel(self, x1, x2, y1=54, y2=100):
        """A recessed brick panel between the piers: the brick in shade, its top and left inner edges dark, its bottom
        and right ones catching the light."""
        for y in range(y1, y2):
            for x in range(x1, x2):
                self.mul(x, y, 0.92)
        for x in range(x1, x2):
            for k, f in enumerate((0.55, 0.7, 0.84)):
                self.mul(x, y1 + k, f)
            self.mul(x, y2 - 1, 1.14)
        for y in range(y1, y2):
            for k, f in enumerate((0.62, 0.8)):
                self.mul(x1 + k, y, f)
            self.mul(x2 - 1, y, 1.1)

    def window(self, open_panes=(), light_panes=(), broken=(), boarded=(), lit_glass=None):
        """The workshop window: a segmental arch of radial bricks with a stone keystone over a reveal; the steel frame
        (pale, its glazing bars one pixel) of 6 panes across and 9 up; the stone sill. `open_panes` (col, row) tilted
        open (a dark slot at the top, the tilted glass lighter under it), `light_panes` catching the sky, `broken` (a
        jagged hole into the dark, shards in the corners), `boarded` ((col, row, cols, rows): planks over panes)."""
        L, seed = self.L, self.seed
        x1, x2 = self.win
        span = x2 - x1
        cx = (x1 + x2) / 2
        rise = SPRING - CROWN
        R = ((span / 2) ** 2 + rise ** 2) / (2 * rise)
        cy = CROWN + R
        a0 = math.atan2(SPRING - cy, x1 - cx)                  # the springing's angle (left), its mirror right
        a1 = math.atan2(SPRING - cy, x2 - cx)

        def d(x, y):
            return math.hypot(x + 0.5 - cx, y + 0.5 - cy)

        def ang(x, y):
            return math.atan2(y + 0.5 - cy, x + 0.5 - cx)

        def opening(x, y):
            return x1 <= x < x2 and SILL > y and (y >= SPRING or d(x, y) <= R)
        # the arch's ring: radial bricks, a keystone
        nv = 13
        for y in range(int(cy - R - RING) - 1, SPRING + 1):
            for x in range(x1 - 8, x2 + 8):
                r = d(x, y)
                a = ang(x, y)
                if not (R < r <= R + RING and a0 <= a <= a1):
                    continue
                t = (a - a0) / (a1 - a0)
                k = int(t * nv)
                f = t * nv - k
                if k == nv // 2:                                # the keystone, stone, a little proud
                    c = shade(L["stone"], 1.06 if f < 0.5 else 0.96)
                elif f < 0.07 or r > R + RING - 1:
                    c = shade(L["brick"], 0.74)
                else:
                    c = shade(L["brick"], 0.94 + 0.12 * h32(k, 3, seed + 9) + 0.03 * h32(x, y, seed))
                self.im.set(x, y, c)
        kx = int(cx)                                            # the keystone stands above the ring
        for y in range(int(cy - R - RING) - 2, int(cy - R - RING) + 1):
            for x in range(kx - 3, kx + 3):
                self.im.set(x, y, shade(L["stone"], 1.08 if y == int(cy - R - RING) - 2 else 1.0))
        # the reveal: the opening in shade, deeper on its left and under the arch (the light from the upper left)
        for y in range(int(CROWN) - 1, SILL):
            for x in range(x1, x2):
                if opening(x, y):
                    self.im.set(x, y, shade(L["brick"], 0.58 if x < x1 + 3 else 0.86 if x >= x2 - 3 else 0.7))
                    if y < SPRING and d(x, y) > R - 3:
                        self.im.set(x, y, shade(L["brick"], 0.5))
        # the frame and the glass
        fx1, fx2 = x1 + 3, x2 - 3                              # the frame's outside
        gx1, gx2 = fx1 + 2, fx2 - 2                            # the glass
        top_r = R - 3                                           # the frame's outside under the arch
        gy2 = SILL - 2
        cols = [gx1 + round(k * (gx2 - gx1 + 1) / 6) for k in range(7)]          # each pane's first column
        rows = [SPRING - 2 + round(k * (gy2 - (SPRING - 2) + 1) / 9) for k in range(10)]
        rows[0] = 0
        broken_set = set(broken)
        boards = [(c, r) for c0, r0, nc, nr in boarded for c in range(c0, c0 + nc) for r in range(r0, r0 + nr)]
        rnd = random.Random(seed + 40)
        for y in range(int(CROWN) + 1, SILL):
            for x in range(fx1, fx2):
                r = d(x, y)
                if y < SPRING and r > top_r:
                    continue
                if x < gx1 or x >= gx2 or y >= gy2 or (y < SPRING and r > top_r - 2):
                    self.im.set(x, y, shade(L["bar"], 0.9 if x < gx1 or y < SPRING else 0.8))    # the frame
                    continue
                if x + 1 in cols[1:6] or y + 1 in rows[1:9]:
                    self.im.set(x, y, L["bar"])                 # a glazing bar
                    continue
                c = max(k for k in range(6) if cols[k] <= x)
                rr = max(k for k in range(9) if rows[k] <= y)
                pt, pb = (rows[rr] if rr else int(CROWN)), rows[rr + 1] - 1
                v = (y - pt) / max(1, pb - pt)
                u = (x - cols[c]) / max(1, cols[c + 1] - 1 - cols[c])
                if (c, rr) in boards:
                    plank = (y - rows[0]) // 6
                    g = shade((112, 98, 76), 0.86 + 0.2 * h32(plank, c // 2, seed + 50))
                    if y % 6 == 5:
                        g = shade(g, 0.6)
                    if (x - cols[c]) in (2, 3) and y % 6 == 2:
                        g = (40, 36, 30)                        # nails
                    self.im.set(x, y, g)
                    continue
                if (c, rr) in broken_set:
                    jag = 0.3 + 0.4 * h32(int(u * 5), rr, seed + 60)
                    shard = (u < jag * 0.6 and v < 0.35 - u * 0.4) or (u > 1 - jag * 0.5 and v > 0.7 + (1 - u) * 0.6)
                    self.im.set(x, y, shade(L["glass"], 1.3) if shard else L["dark"])
                    continue
                g = L["glass"]
                g = tuple(int(g[i] + (L["sky"][i] - g[i]) * max(0.0, 0.45 - 0.5 * v) * 0.6) for i in range(3))
                g = shade(g, 0.93 + 0.12 * h32(c, rr, seed + 70))
                if (c, rr) in light_panes:
                    g = tuple(int(g[i] + (L["sky"][i] - g[i]) * 0.7) for i in range(3))
                if (c, rr) in open_panes:                       # a hopper tilted in at its top
                    if v < 0.32:
                        g = L["dark"]
                    elif v < 0.38:
                        g = shade(L["bar"], 1.0)
                    else:
                        g = tuple(int(g[i] + (L["sky"][i] - g[i]) * 0.55) for i in range(3))
                if lit_glass is None and abs((u - v * 0.5) - 0.3) < 0.06 and v < 0.6 and h32(c, rr, seed + 80) < 0.12:
                    g = shade(g, 1.25)                          # a glint
                self.im.set(x, y, g)
        # the sill: stone, wider than the opening, its shadow on the brick under it
        st = L["stone"]
        for y in range(SILL, SILL + 8):
            for x in range(x1 - 4, x2 + 4):
                self.im.set(x, y, shade(st, 1.18 if y == SILL else 0.66 if y == SILL + 7 else 1.0 + 0.03 * h32(x, y, 8)))
        for x in range(x1 - 4, x2 + 4):
            self.mul(x, SILL + 8, 0.6)
            self.mul(x, SILL + 9, 0.8)
        return rnd

    def board(self, x1, x2, y1=50, y2=104, word="BUS DEPOT", aged=False):
        """The name: a deep green enamelled board, a cream border, cream letters (the town's hand: gfx.text, as the
        BUS STOP and DEPOT fascias), fixed flat over the wall; its shadow under it and on its right."""
        L = self.L
        g, cr = L["green"], L["cream"]
        for y in range(y1, y2):
            for x in range(x1, x2):
                c = shade(g, 1.08 - 0.12 * (y - y1) / (y2 - y1) + 0.02 * h32(x, y, 11))
                if y1 + 3 <= y < y1 + 6 or y2 - 6 <= y < y2 - 3 or x1 + 3 <= x < x1 + 6 or x2 - 6 <= x < x2 - 3:
                    c = cr                                      # the border, inset
                if y in (y1, y2 - 1) or x in (x1, x2 - 1):
                    c = shade(g, 0.55)                          # the board's edge
                self.im.set(x, y, c)
        for x in range(x1 + 2, x2 + 2):
            for k, f in enumerate((0.55, 0.72, 0.86)):
                self.mul(x, y2 + k, f)
        for y in range(y1 + 2, y2):
            for k, f in enumerate((0.6, 0.8)):
                self.mul(x2 + k, y, f)
        s = 6
        n = len(word) * 6 * s - s
        tx, ty = (x1 + x2) // 2 - n // 2, (y1 + y2) // 2 - 5 * s // 2
        text(self.im, word, tx + 1, ty + 2, shade(g, 0.6), s)       # the enamel's letters a little raised
        text(self.im, word, tx, ty, cr, s)
        for bx, by in ((x1 + 9, y1 + 9), (x2 - 10, y1 + 9), (x1 + 9, y2 - 10), (x2 - 10, y2 - 10)):
            self.im.rect(bx, by, bx + 2, by + 2, shade(cr, 0.6))     # its screws
        if aged:                                                # forty years: faded, chipped, rust from the screws
            rnd = random.Random(self.seed + 90)
            for y in range(y1, y2):
                for x in range(x1, x2):
                    self.mix(x, y, (150, 150, 140), 0.12 + 0.1 * h32(x // 6, y // 6, self.seed + 91))
            for k in range(12):                                 # enamel chipped off, most at the edges
                edge = k % 3 != 0
                cx = rnd.randrange(x1 + 1, x2 - 3)
                cy = rnd.choice((y1 + 1, y1 + 2, y2 - 4, y2 - 3)) if edge else rnd.randrange(y1 + 8, y2 - 8)
                n = rnd.randrange(2, 6)
                for j in range(n):
                    x, y = cx + j, cy + (j * 3 // n) % 2
                    self.im.set(x, y, (40, 34, 30) if h32(x, y, 3) < 0.7 else (100, 56, 32))
            for bx, by in ((x1 + 9, y1 + 9), (x2 - 10, y1 + 9), (x1 + 9, y2 - 10), (x2 - 10, y2 - 10)):
                n = rnd.randrange(8, 22)
                for k in range(n):
                    self.mix(bx + (k % 3 == 2), by + 2 + k, (110, 56, 28), 0.6 * (1 - k / n))

    def aged(self):
        """Forty years: grime down from the coping and the sills, soot under the cornice, damp at the foot, the brick
        darker in patches (gfx_square's streaks)."""
        rnd = random.Random(self.seed + 100)
        w = self.w
        for x in range(w):
            for y in range(COPING, CORNICE + 24):
                self.mix(x, y, (40, 38, 34), 0.28 * (1 - (y - COPING) / (CORNICE + 24 - COPING)))
            for y in range(BAND - 30, BAND):
                self.mix(x, y, (44, 42, 36), 0.35 * ((y - (BAND - 30)) / 30) ** 2)
        for _ in range(max(3, w // 18)):
            x, n = rnd.randrange(w), rnd.randrange(30, 140)
            for k in range(n):
                self.mix(x, COPING + 2 + k, (40, 38, 34), 0.32 * (1 - k / n))
                self.mix(x + 1, COPING + 2 + k, (40, 38, 34), 0.18 * (1 - k / n))
        x1, x2 = self.win if self.win else (0, 0)
        for _ in range(4 if self.win else 0):                  # rust run down from the steel over the sill
            x, n = rnd.randrange(x1, x2), rnd.randrange(20, 60)
            for k in range(n):
                self.mix(x, SILL + 8 + k, (96, 60, 34), 0.4 * (1 - k / n))
        for y in range(H):                                      # the brick darker in broad soft patches
            for x in range(w):
                self.mul(x, y, 0.93 + 0.07 * smooth(x, y, 40, 30, self.seed + 101, w))


def bay(look, v, seed):
    """A bay, variant v ("A", "B", "C")."""
    now = look is NOW
    b = Bay(BAY, look, seed)
    b.cornice()
    b.panel(24, 104)
    b.piers_()
    kw = {"A": dict(open_panes=[(2, 4), (3, 4)], light_panes=[(0, 1), (5, 6)]),
          "B": dict(light_panes=[(1, 0), (4, 2), (2, 7)]),
          "C": dict(open_panes=[(4, 3)], light_panes=[(0, 5), (3, 1)])}[v]
    if now:
        kw = {"A": dict(broken=[(1, 2), (4, 6)], boarded=[(2, 4, 2, 2)]),
              "B": dict(broken=[(0, 7), (3, 1), (5, 4)], open_panes=[(2, 5)]),
              "C": dict(broken=[(2, 0), (5, 2)], boarded=[(0, 6, 2, 3)])}[v]
    b.window(**kw)
    b.band()
    if now:
        b.aged()
    return b


def sign_range(look, seed, order="CAB"):
    """Three bays (`order`: their variants) with the board over their windows, between the panels' heights."""
    now = look is NOW
    out = Img(3 * BAY, H)
    for k, v in enumerate(order):
        b = bay(look, v, seed + 7 * k)
        for y in range(H):
            out.px[y * 3 * BAY + k * BAY:y * 3 * BAY + (k + 1) * BAY] = [list(p) for p in b.im.px[y * BAY:(y + 1) * BAY]]
    s = Bay(3 * BAY, look, seed)
    s.im = out
    s.board(PIER, 3 * BAY - PIER, aged=now)
    return s


def porch_front(look, seed):
    """The porch's bay (112): a corner pier each side, a window 64 wide between."""
    b = Bay(112, look, seed, window=(24, 88))
    b.cornice()
    b.panel(24, 88)
    b.piers_()
    b.window(**({} if look is DAY else dict(boarded=[(0, 3, 6, 3)], broken=[(1, 7), (4, 1)])))
    b.band()
    if look is NOW:
        b.aged()
    return b


def porch_side(look, seed):
    """That bay's side (64): a pier at each end, the cornice and the band round it."""
    b = Bay(64, look, seed, window=None)
    b.cornice()
    b.piers_()
    b.band()
    if look is NOW:
        b.aged()
    return b


def pictures():
    """{name: Img} of every picture here."""
    out = {}
    for look, t, seed in ((DAY, "0", 7100), (NOW, "", 7200)):
        for k, v in enumerate(VARIANTS):
            out[f"AJBD{v}{t}"] = bay(look, v, seed + 10 * k).im
        out[f"AJBDS{t}"] = sign_range(look, seed + 50).im
        out[f"AJBDP{t}"] = porch_front(look, seed + 60).im
        out[f"AJBDQ{t}"] = porch_side(look, seed + 70).im
    return out


def make(out):
    for name, im in pictures().items():
        out[f"textures/{name}.png"] = im.png()


if __name__ == "__main__":
    import sys
    for name, im in pictures().items():
        with open(f"{sys.argv[1]}/{name}.png", "wb") as f:
            f.write(im.png())
