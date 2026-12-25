"""The bus depot's buildings round its yard (task map30-depot, 2026-12-13, the street range; task depot-fence,
2026-12-13, the garage and its wings): the depot's own sand-lime brick (gfx_look22_1's LIME by day, gfx_square's AJQB
forty years on), in bays between brick piers 32 wide: one tall steel workshop window a bay under a segmental brick
arch with a stone keystone, on a stone sill, from 176 to 400 (6 panes across, 9 up); over the windows plain brick
with a recessed panel a bay, and over the garage's three bays with doors the name on a deep green enamelled board; at
the top a corbelled brick cornice (three stepped courses and a dentil course) under a stone coping. The range's
pictures are 368 high, row 0 at 512 (from the fence's 144 to the sky's edge at 512). Until task depot-fence the range
stood over the whole of the lane's north side, the name over the bus gate and the porch's bay standing forward
(Vadim in MAP22's lane and yard: "Do we need this wall with windows above bus depot?"): since then the lane's north
side is the fence alone, and the depot's buildings stand behind the yard (tools/square22.py, "THE DEPOT'S SIDE OF THE
SQUARE"), seen the same from the lane, the square and the yard.

Names (<t>: 0 by day, THEN and BEFORE; nothing forty years on, NOW; AFTER after30's pass makes AJ30A* of NOW's):
  AJBDA<t>, AJBDB<t>, AJBDC<t>  128  a bay of the range: the wings' ends over the fence's last 120 at each end of the
                                     lane (ajarmap.depot_front, part "mid"); three, their glass different (a pane
                                     tilted open, panes catching the sky; NOW panes broken and boarded in other
                                     places): the bay k of the wall (its west pier at 128 k from x -2176) is "ABC"[k % 3]
  the garage's faces and their dressing: garage() below
  AJDWK0                        64 by 96  the wicket under the DEPOT porch by day, MAP29 THEN and MAP30 THEN and
                                     BEFORE (where the yard is never entered): a workshop window of the depot's,
                                     glazed, in its 16-deep reveal from the sill (48) to the head (144) (wicket_window;
                                     2026-12-16, until then a room door, AJHDOR, that read as a way in)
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


def pictures():
    """{name: Img} of every picture here laid on its own: the range's bays (a wing's end over the fence's ends)."""
    out = {}
    for look, t, seed in ((DAY, "0", 7100), (NOW, "", 7200)):
        for k, v in enumerate(VARIANTS):
            out[f"AJBD{v}{t}"] = bay(look, v, seed + 10 * k).im
    return out


def make(out):
    for name, im in pictures().items():
        out[f"textures/{name}.png"] = im.png()


# --- the garage and its wings round the yard (task depot-fence, 2026-12-13; tools/square22.py: band, garage) ---------
# The yard's three faces seen from the yard, each one picture from the yard's ground (48, its last rows under it) to
# the sky's 512, row 0 at 512: the range's bays (as above) from the stone course up (COURSE_TOP), a stone course
# (GROUND_TOP..COURSE_TOP), and under it the ground storey in the yard's own brick (by day MAP22's look's (DB, F 48:
# its green dado), forty years on gfx_square's AJQB), the piers on down to the ground. The garage (north, 1024: x -512
# ..512, its bays on the range's piers, each the variant the range has there) has the name BUS DEPOT over its three
# bays with doors (x -384..0: the bays of the BAY 1 / BAY 2 board), shut steel bay doors under their windows (by day
# painted the board's green, forty years on rusted); the wings (west and east, 448: four bays of 112 with the porch's
# narrower window) a door each. What is drawn on the yard's walls goes on the ground storey (garage_dressing).
#   AJBGN<t> 1024  the garage, from the west        AJBGW<t> 448  the west wing's face, from the south
#   AJBGE<t>  448  the east wing's face, from the north
#   AJBHHD0, AJBHHD0U, AJBHHDN, AJBHFD0, AJBHFDN, AJBHDP0  64/128: the first-aid post's handle (THEN thrown: U), its
#        plate over the niche, the fitters' tag, on the garage; AJBHBY0, AJBHNS0: MAP22's look's bay board and NO
#        SMOKING plate on the wings (drawn twice the size, as MAP22's look's pictures: patches AJBH..H, textures.txt)
GROUND_TOP, COURSE_TOP, GROUND = 168, 176, 48
R_COURSE, R_GROUND, R_FOOT = 512 - COURSE_TOP, 512 - GROUND_TOP, 512 - GROUND    # rows: 336, 344, 464
SIGN_BAYS = (1, 2, 3)                   # the garage's bays (from the west) under the name, with doors
WING_BAY = 112
WING_DOOR = {"W": 3, "E": 1}            # the bay of each wing's door (from the face's left)
PHASE = -2176                           # square22.DEPOT_PHASE: the range's piers (the garage's x from -512)


def course(im, L, r1=R_COURSE, r2=R_GROUND):
    """The stone course across a face, rows r1..r2: its top lit, its foot in shadow, joints."""
    st = L["stone"]
    for x in range(im.w):
        for y in range(r1, r2):
            c = shade(st, 1.14 if y == r1 else 0.68 if y == r2 - 1 else 0.96 + 0.05 * h32(x, y, 17))
            if x % 48 == 47 and r1 < y < r2 - 1:
                c = shade(st, 0.72)
            im.set(x, y, c)
        for k, f in enumerate((0.6, 0.78, 0.9)):        # its shadow on the brick under it
            p = im.px[(r2 + k) * im.w + x]
            im.set(x, r2 + k, shade(p[:3], f))


def piers_down(im, piers, r1=R_COURSE, r2=R_FOOT):
    """The piers (x1, x2) on down through the course and the ground storey to the ground: proud, a lit edge on their
    left, their shadow on the wall to the right."""
    for x1, x2 in piers:
        for y in range(r1, r2):
            for x in range(max(0, x1), min(im.w, x2)):
                p = im.px[y * im.w + x]
                im.set(x, y, shade(p[:3], 1.05))
            if x1 > 0:
                p = im.px[y * im.w + x1]
                im.set(x1, y, shade(p[:3], 1.1))
            for k in range(3):
                if x2 + k < im.w:
                    p = im.px[y * im.w + x2 + k]
                    im.set(x2 + k, y, shade(p[:3], (0.62, 0.74, 0.86)[k]))


def steel_door(im, x1, x2, top_row, L, now, seed, ribs=True):
    """A shut steel door from the ground (R_FOOT) up to `top_row` between x1 and x2, a stone lintel over it: by day
    painted the depot's green, ribbed, a rail across, its handle; forty years on the paint gone to rust."""
    import gfx_dayreturn as DR
    paint = shade(L["green"], 1.1) if not now else (92, 84, 70)
    st = L["stone"]
    im.rect(x1 - 4, top_row - 6, x2 + 4, top_row, shade(st, 0.98))                  # the lintel
    im.rect(x1 - 4, top_row - 6, x2 + 4, top_row - 5, shade(st, 1.15))
    im.rect(x1 - 4, top_row - 1, x2 + 4, top_row, shade(st, 0.7))
    im.rect(x1, top_row, x2, R_FOOT, shade(paint, 0.45))                              # the frame
    im.rect(x1 + 2, top_row + 2, x2 - 2, R_FOOT, paint)
    for x in range(x1 + 2, x2 - 2):
        for y in range(top_row + 2, R_FOOT):
            k = (x - x1 - 2) % 8 if ribs else 3
            f = 1.16 if k == 0 else 0.8 if k == 6 else 0.72 if k == 7 else 1.0
            im.set(x, y, shade(paint, f * (0.97 + 0.04 * h32(x // 3, y // 5, seed))))
    mid = (top_row + R_FOOT) // 2
    im.rect(x1 + 2, mid - 2, x2 - 2, mid + 2, shade(paint, 0.85))                      # a rail across
    im.rect(x1 + 2, mid - 2, x2 - 2, mid - 1, shade(paint, 1.2))
    hx = x2 - 12 if (x2 - x1) > 48 else x2 - 8
    im.rect(hx, mid + 6, hx + 3, mid + 16, (40, 40, 44))                                # its handle
    im.rect(x1 + 2, R_FOOT - 3, x2 - 2, R_FOOT, shade(paint, 0.55))                     # its foot
    if now:
        DR.rusted(im, x1, top_row, x2, R_FOOT, seed, 0.42)
        rnd = random.Random(seed + 3)
        for _ in range((x2 - x1) // 10):                                                # holes rusted through
            x, y = rnd.randrange(x1 + 3, x2 - 6), rnd.randrange(mid, R_FOOT - 6)
            im.rect(x, y, x + rnd.randrange(2, 5), y + rnd.randrange(2, 4), DR.RUST_DARK)
        DR.streaks(im, (x1 + x2) // 2, top_row - 6, 4, seed + 4, 30)


def compose(top, ground, w):
    """A face w wide: `top`'s rows down to the course (the range), the ground storey's brick under it."""
    im = Img(w, 512)
    for y in range(512):
        src = top if y < R_COURSE else ground
        im.px[y * w:(y + 1) * w] = [list(p) for p in src.px[y * w:(y + 1) * w]]
    return im


def strip(imgs, w):
    """The images (each 368 high: a range's pictures) side by side, as one 512 high (rows past 368 empty)."""
    out = Img(w, 512)
    x0 = 0
    for im in imgs:
        for y in range(min(H, 512)):
            out.px[y * w + x0:y * w + x0 + im.w] = [list(p) for p in im.px[y * im.w:(y + 1) * im.w]]
        x0 += im.w
    return out


def wing_bay(look, k, seed):
    """A wing's bay, 112: the porch's bay's window (24..88), its glass by k."""
    now = look is NOW
    b = Bay(WING_BAY, look, seed, window=(24, 88))
    b.cornice()
    b.panel(24, 88)
    b.piers_()
    kw = [dict(light_panes=[(1, 2), (4, 5)]), dict(open_panes=[(2, 3)], light_panes=[(0, 6)]),
          dict(light_panes=[(3, 1), (5, 7)]), dict(open_panes=[(4, 5)])][k % 4]
    if now:
        kw = [dict(broken=[(1, 2), (4, 6)]), dict(boarded=[(0, 3, 6, 2)], broken=[(2, 7)]),
              dict(broken=[(3, 1), (5, 5), (0, 7)]), dict(boarded=[(1, 5, 3, 3)])][k % 4]
    b.window(**kw)
    if now:
        b.aged()
    return b.im


def garage_faces(look, t, seed, ground):
    """{name: Img} the garage's and its wings' faces at the time (look DAY t "0", NOW t ""); `ground(w)` the ground
    storey's brick, w x 512, row 0 at 512."""
    now = look is NOW
    out = {}
    tops, sign = [], sign_range(look, seed + 50).im
    for i in range(8):
        x = -512 + BAY * i
        v = VARIANTS[((x - PHASE) // BAY) % 3]
        if i in SIGN_BAYS:
            k = i - SIGN_BAYS[0]
            piece = Img(BAY, H)
            for y in range(H):
                piece.px[y * BAY:(y + 1) * BAY] = [list(p) for p in sign.px[y * sign.w + k * BAY:y * sign.w + (k + 1) * BAY]]
            tops.append(piece)
        else:
            tops.append(bay(look, v, seed + 10 * VARIANTS.index(v)).im)
    n = compose(strip(tops, 8 * BAY), ground(8 * BAY), 8 * BAY)
    L = look
    course(n, L)
    piers_down(n, [(i * BAY - PIER, i * BAY + PIER) for i in range(9)])
    for i in SIGN_BAYS:                 # the bays' doors: as wide as the piers let them, up to the stone course's top
        steel_door(n, i * BAY + 18, i * BAY + 110, R_COURSE, L, now, seed + 300 + i)
    out[f"AJBGN{t}"] = n
    for face, s0 in (("W", 400), ("E", 500)):
        f = compose(strip([wing_bay(look, k, seed + s0 + 10 * k) for k in range(4)], 4 * WING_BAY), ground(4 * WING_BAY),
                    4 * WING_BAY)
        course(f, L)
        piers_down(f, [(k * WING_BAY - PIER, k * WING_BAY + PIER) for k in range(5)])
        d = WING_DOOR[face]
        steel_door(f, d * WING_BAY + 36, d * WING_BAY + 76, 512 - 136, L, now, seed + s0 + 90, ribs=False)
        out[f"AJBG{face}{t}"] = f
    return out


def slice_of(im, x1, x2):
    out = Img(x2 - x1, im.h)
    for y in range(im.h):
        out.px[y * out.w:(y + 1) * out.w] = [list(p) for p in im.px[y * im.w + x1:y * im.w + x2]]
    return out


def garage(out, then_look=1):
    """The garage's faces and what is drawn on them (task depot-fence), after MAP22's look and gfx_square (the
    grounds' brick): written into `out`, the bay board and NO SMOKING as twice-the-size patches with their
    textures.txt entries."""
    import gfx_dayreturn as DR
    import gfx_look22
    from gfx import unpng
    from gfx_power import Wall
    lk = gfx_look22.module(then_look)
    qb = unpng(out["textures/AJQB.png"])

    def ground_then(w):
        wall = Wall(w, 512, 512, 0, 64)
        lk.WALLS["DB"](wall, F=GROUND)
        return wall.im

    def ground_now(w):
        return DR.tiled(qb, w, 512)
    faces = {}
    for look, t, seed, ground in ((DAY, "0", 7100, ground_then), (NOW, "", 7200, ground_now)):
        faces.update(garage_faces(look, t, seed, ground))
    for name, im in faces.items():
        out[f"textures/{name}.png"] = im.png()
    out["textures/AJDWK0.png"] = wicket_window().png()      # the wicket glazed by day (MAP29, MAP30)
    N0, NN = faces["AJBGN0"], faces["AJBGN"]
    # (the first-aid post's handle and plate on the yard's east wall: square22.DEPOT_POST)
    E0, EN = faces["AJBGE0"], faces["AJBGE"]
    hd = slice_of(E0, 192, 256)
    out["textures/AJBHHD0.png"] = DR.handle_brick_on(slice_of(E0, 192, 256)).png()
    out["textures/AJBHHD0U.png"] = DR.handle_brick_up_on(hd).png()
    DR.thrown("AJBHHD0")
    out["textures/AJBHHDN.png"] = DR.handle_on(slice_of(EN, 192, 256), 512, GROUND, now=True).png()
    out["textures/AJBHFD0.png"] = DR.plate_on(slice_of(E0, 256, 320), 512, GROUND + DEPOT_POST_TOP).png()
    out["textures/AJBHFDN.png"] = DR.plate_on(slice_of(EN, 256, 320), 512, GROUND + DEPOT_POST_TOP, now=True).png()
    out["textures/AJBHDP0.png"] = DR.fitters_tag_on(slice_of(N0, 704, 832)).png()
    trial_bay(out, ground_then, ground_now, N0, NN)
    defs = []
    for name, face, x1, x2, kind in (("AJBHBY0", "AJBGW0", 64, 192, "bays"), ("AJBHNS0", "AJBGE0", 320, 384, "nosmoke")):
        w = Wall(x2 - x1, 512, 512, 0, 64)
        w.im = slice_of(faces[face], x1, x2)
        p = gfx_look22.double(w)
        lk.PICTURES[kind](p, dict(w=x2 - x1, words=gfx_look22.WORDS[kind]))
        out[f"patches/{name}H.png"] = p.im.png()
        defs.append(f'WallTexture "{name}", {p.w}, {p.H}\n{{\n\tXScale 2.0\n\tYScale 2.0\n\tWorldPanning\n\tPatch "{name}H", 0, 0\n}}\n')
    import gfx_crew22                                       # the plate over the crew's doorway (square22.DRESSED)
    for name, face, now in (("AJBHCS0", N0, False), ("AJBHCSN", NN, True)):
        w = Wall(48, 512, 512, 0, 64)
        w.im = slice_of(face, 400, 448)
        p = gfx_look22.double(w)
        gfx_crew22.sign_on(p, now)
        out[f"patches/{name}H.png"] = p.im.png()
        defs.append(f'WallTexture "{name}", {p.w}, {p.H}\n{{\n\tXScale 2.0\n\tYScale 2.0\n\tWorldPanning\n\tPatch "{name}H", 0, 0\n}}\n')
    old = out.get("textures.txt", b"")
    old = old if isinstance(old, bytes) else old.encode()
    out["textures.txt"] = old + ("\n// the depot's garage (tools/gfx_depot.py): MAP22's look's pictures on its wings\n"
                                 + "\n".join(defs)).encode()


BAY_W, BAY_CEIL, BAY_H = 136, 204, 156   # the trial bay's long walls; its ceiling's height; from the yard's 48 up to it
BAY_DOOR = (274, 366)                    # the middle bay door on the garage's face (AJBGN), from the west


def bay_door_inside(garage):
    """The middle bay door of the garage's face `garage` (an Img) from inside: seen from behind, darker."""
    x1, x2 = BAY_DOOR
    door = Img(x2 - x1, R_FOOT - R_COURSE)
    for y in range(door.h):
        for x in range(door.w):
            door.set(x, y, shade(tuple(garage.px[(R_COURSE + y) * garage.w + x2 - 1 - x][:3]), 0.8))
    return door


def trial_bay(out, ground_then, ground_now, garage_then, garage_now):
    """MAP22's fitters' trial bay behind the garage's middle bay door (tools/map_dayreturn.py, trial_bay; task
    map22-start-now), each picture hung from the ceiling:
      AJ22YW0, AJ22YW  136 x 156  a wall of it, THEN and NOW: the yard's brick (the garage's ground storey's)
      AJ22YT0          136 x 156  THEN the wall with the trial frame (its mouth 32..96 from the left, 96 high): the
                       fitters' tag over the frame
      AJ22YD0, AJ22YDN  92 x 128  the bay door from inside, THEN (its foot, while it is up) and NOW (bay_door_inside)"""
    import gfx_dayreturn as DR

    def wall(ground):
        g, im = ground(192), Img(BAY_W, BAY_H)
        for y in range(BAY_H):
            r = (512 - BAY_CEIL + y) * g.w
            im.px[y * BAY_W:(y + 1) * BAY_W] = [list(p) for p in g.px[r:r + BAY_W]]
        return im
    then = wall(ground_then)
    out["textures/AJ22YW0.png"] = then.png()
    out["textures/AJ22YW.png"] = wall(ground_now).png()
    card = Img(128, 160)                 # (fitters_tag_on draws the card 144..104 over the last row)
    for y in range(BAY_H):
        card.px[y * 128:(y + 1) * 128] = [list(p) for p in then.px[y * BAY_W:y * BAY_W + 128]]
    DR.fitters_tag_on(card)
    for y in range(BAY_H):
        then.px[y * BAY_W:y * BAY_W + 128] = [list(p) for p in card.px[y * 128:(y + 1) * 128]]
    out["textures/AJ22YT0.png"] = then.png()
    out["textures/AJ22YD0.png"] = bay_door_inside(garage_then).png()
    out["textures/AJ22YDN.png"] = bay_door_inside(garage_now).png()


def wicket_window(look=DAY, seed=7300):
    """AJDWK0: the wicket's opening under the DEPOT porch glazed as the depot's workshop windows are (Bay.window: a pale
    steel frame, glazing bars one pixel, the glass dark with the sky caught in its upper panes, a glint), 64 by 96,
    the opening's whole (laid from its head at 144 to the sill at 48): 4 panes across and 5 up, the bottom row a
    steel panel. Seen through nothing: the yard behind it is never entered (MAP29, MAP30)."""
    L = look
    w, h = 64, 96
    im = Img(w, h, shade(L["bar"], 0.9))
    fx1, fx2, fy1, fy2 = 3, w - 3, 3, h - 3                 # the glass inside the frame
    panel = fy2 - 14                                        # a steel panel at the foot (a kick plate's height)
    cols = [fx1 + round(k * (fx2 - fx1) / 4) for k in range(5)]
    rows = [fy1 + round(k * (panel - fy1) / 4) for k in range(5)]
    for y in range(fy1, fy2):
        for x in range(fx1, fx2):
            if y >= panel:
                c = shade(L["bar"], 0.72 + 0.04 * h32(x // 4, y // 4, seed))
                if y in (panel, panel + 1) or y == fy2 - 1:
                    c = shade(L["bar"], 0.6 if y != panel + 1 else 1.0)
                im.set(x, y, c)
                continue
            if x + 1 in cols[1:4] or y + 1 in rows[1:4]:
                im.set(x, y, L["bar"])                      # a glazing bar
                continue
            c = max(k for k in range(4) if cols[k] <= x)
            r = max(k for k in range(4) if rows[k] <= y)
            v = (y - rows[r]) / max(1, rows[r + 1] - 1 - rows[r])
            u = (x - cols[c]) / max(1, cols[c + 1] - 1 - cols[c])
            g = L["glass"]
            sky = max(0.0, 0.55 - 0.12 * r - 0.4 * v)       # the sky caught in the upper panes
            g = tuple(int(g[i] + (L["sky"][i] - g[i]) * sky * 0.7) for i in range(3))
            g = shade(g, 0.93 + 0.12 * h32(c, r, seed + 1))
            if abs((u - v * 0.5) - 0.3) < 0.07 and v < 0.6 and h32(c, r, seed + 2) < 0.15:
                g = shade(g, 1.28)                          # a glint
            im.set(x, y, g)
    for y in range(h):                                      # the frame's edges: lit on top and left, shaded right
        for x in range(w):
            if x < 1 or y < 1:
                im.set(x, y, shade(L["bar"], 1.08))
            elif x >= w - 1 or y >= h - 1:
                im.set(x, y, shade(L["bar"], 0.62))
    for x in range(fx1, fx2):                               # the glass's shade under the frame's head
        p = im.px[fy1 * w + x]
        im.set(x, fy1, shade(tuple(p[:3]), 0.7))
    im.noise(2, seed + 3)
    return im


DEPOT_POST_TOP = 96                     # square22.DEPOT_POST_TOP: the depot's first-aid post's niche's top over the ground


if __name__ == "__main__":
    import sys
    for name, im in pictures().items():
        with open(f"{sys.argv[1]}/{name}.png", "wb") as f:
            f.write(im.png())
