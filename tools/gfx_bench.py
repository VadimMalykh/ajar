"""The bodies of what stands on and round MAP28's check frame and rig 2 (PLAN.md, "MAP28: the check frame and rig 2, as
built"; placed by tools/check_frame.py; the class AjarBenchPart, src/zscript/checkframe.zs; src/modeldef.txt): Wavefront
models, one skin (models/ajbench.png). A wall or a block is the map's; what has bars, wires, a round face or a curve is
here. Coordinates are the game's at angle 0: x the way the thing faces (out of its wall), y to the right as one looks at
it, z up from the floor it stands on.
  A  the cage before rig 2's hatch, 56 deep, 64 wide, 56 high, on the plinth; its middle at 0, 0
  B  the catch pole on its two hooks, 81 long; the wall at x 0, the pole's height z 0
  C  the check trays: a steel rack of two shelves on their cabinet, IN over OUT; the 15th's paper in IN; the wall at x 0
  D  the same on the 13th: the paper in OUT
  E  the check frame's fittings on the 15th: the dials on the posts, the knobs, the head's two cables; the wall at x 0, the
     doorway's middle at y 0
  F  the same on the 13th: the open posts' cheeks and caps, their instrument heads (the dials at rest), the cables coiled
     on their pegs, the lamp's empty socket, the two front panels stood against the wall under the calendar
  G  the lamp on the north post, lit (full bright)
Light is painted: a face takes its material's shade from the way it looks (LIGHT: from above, the front and the left), as
the walls' pictures have it. Pictures (the paper, the labels, the dials, the panels) lie in the skin's lower part."""
import math

import gfx_longrun as GL
from gfx import Img, shade
from gfx_dogs3 import vn
from gfx_fire27 import Mesh
from gfx_power import h32
from gfx_quarter import BLUE_INK, INK, PAPER, RED
from gfx_rig_body import BRASS, WHITE, DIALS, bevel, blend, screw, stood_card

SKIN = 512
SHADES, CELL_W, CELL_H = 16, 32, 12                     # the skin's upper part: a row a material, a column a shade
MATS = {"steel": (128, 136, 142), "dark": (74, 82, 90), "enamel": (168, 186, 200), "alu": (204, 208, 212),
        "brass": (190, 150, 74), "red": (176, 44, 34), "black": (46, 46, 52), "copper": (196, 110, 58),
        "wood": (150, 112, 70), "rubber": (40, 40, 44), "paper": PAPER, "amber": (255, 190, 70), "dull": (112, 82, 50),
        "cream": (232, 226, 204), "tray": (112, 124, 134), "white": (244, 244, 238)}
ORDER = list(MATS)
LIGHT = (0.55, -0.42, 0.72)
# the pictures' places in the skin: x, y, w, h
PICS = dict(paper=(0, 200, 144, 104), hours=(148, 200, 96, 96), rest=(248, 200, 96, 96), here=(348, 200, 76, 76),
            there=(428, 200, 76, 76), stop=(348, 280, 76, 76), IN=(428, 280, 64, 32), OUT=(428, 316, 64, 32),
            floor=(0, 308, 128, 112), panel=(132, 308, 112, 176), latch=(248, 360, 48, 48), headL=(300, 360, 64, 80),
            headR=(368, 360, 64, 80), top=(436, 360, 64, 48),
            card=(248, 444, 208, 60))


def norm(v):
    n = math.sqrt(sum(a * a for a in v)) or 1.0
    return tuple(a / n for a in v)


def sub(a, b):
    return tuple(p - q for p, q in zip(a, b))


def cross(a, b):
    return a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]


class Kit(Mesh):
    """Parts of a material, shaded by the way each face looks."""

    def tone(self, mat, n, bright=False):
        n, L = norm(n), norm(LIGHT)
        k = 1.0 if bright else max(0.0, 0.5 + 0.5 * sum(a * b for a, b in zip(n, L)))
        c = min(SHADES - 1, int(k * SHADES))
        x, y = c * CELL_W, ORDER.index(mat) * CELL_H
        return x, y

    def face(self, pts, mat, n=None, bright=False):
        """A flat face, `pts` its three or four corners."""
        n = n or cross(sub(pts[1], pts[0]), sub(pts[2], pts[0]))
        x, y = self.tone(mat, n, bright)
        uv = [((x + a) / SKIN, 1 - (y + b) / SKIN) for a, b in ((3, 3), (CELL_W - 3, 3), (CELL_W - 3, CELL_H - 3), (3, CELL_H - 3))]
        pts = list(pts) + [pts[-1]] * (4 - len(pts))
        self.quad(pts, uv)

    def box(self, x0, y0, z0, x1, y1, z1, mat, front=None):
        """`front`: a picture (PICS) on the face that looks out (+x)."""
        p = lambda i, j, k: ((x0, x1)[i], (y0, y1)[j], (z0, z1)[k])
        if front:
            self.pic([p(1, 0, 1), p(1, 1, 1), p(1, 1, 0), p(1, 0, 0)], front)
        else:
            self.face([p(1, 0, 1), p(1, 1, 1), p(1, 1, 0), p(1, 0, 0)], mat, (1, 0, 0))
        self.face([p(0, 0, 1), p(0, 1, 1), p(0, 1, 0), p(0, 0, 0)], mat, (-1, 0, 0))
        for j, n in ((0, -1), (1, 1)):
            self.face([p(0, j, 1), p(1, j, 1), p(1, j, 0), p(0, j, 0)], mat, (0, n, 0))
        for k, n in ((0, -1), (1, 1)):
            self.face([p(0, 0, k), p(0, 1, k), p(1, 1, k), p(1, 0, k)], mat, (0, 0, n))

    def pic(self, pts, name):
        """The picture `name` on a face: its corners from the top left on, clockwise as one looks at it."""
        x, y, w, h = PICS[name]
        self.quad(list(pts), [((x + a) / SKIN, 1 - (y + b) / SKIN) for a, b in ((0.5, 0.5), (w - 0.5, 0.5), (w - 0.5, h - 0.5), (0.5, h - 0.5))])

    @staticmethod
    def ring(c, along, r, n):
        a = norm(along)
        u = norm(cross(a, (0, 0, 1) if abs(a[2]) < 0.9 else (0, 1, 0)))
        v = cross(a, u)
        out = []
        for i in range(n):
            t = 2 * math.pi * (i + 0.5) / n
            d = tuple(math.cos(t) * p + math.sin(t) * q for p, q in zip(u, v))
            out.append((tuple(ci + r * di for ci, di in zip(c, d)), d))
        return out

    def rod(self, a, b, r, mat, n=8, caps=True, bright=False, r2=None):
        """A round bar from a to b."""
        A, B = self.ring(a, sub(b, a), r, n), self.ring(b, sub(b, a), r if r2 is None else r2, n)
        for i in range(n):
            j = (i + 1) % n
            self.face([A[i][0], A[j][0], B[j][0], B[i][0]], mat, tuple(p + q for p, q in zip(A[i][1], A[j][1])), bright)
        if caps:
            for R, c, nn in ((A, a, sub(a, b)), (B, b, sub(b, a))):
                for i in range(n):
                    self.face([c, R[i][0], R[(i + 1) % n][0]], mat, nn, bright)

    def wire(self, pts, r, mat, n=5, closed=False):
        """A bent bar or cable through `pts`."""
        m = len(pts)
        rings = []
        for i, p in enumerate(pts):
            q0 = pts[(i - 1) % m] if closed or i else p
            q1 = pts[(i + 1) % m] if closed or i < m - 1 else p
            rings.append((p, sub(q1, q0)))
        up = None
        R = []
        for p, d in rings:                                      # (each ring turned as the last one, so that the tube does not twist)
            a = norm(d)
            if up is None:
                up = (0, 0, 1) if abs(a[2]) < 0.9 else (0, 1, 0)
            u = norm(cross(a, up))
            v = cross(a, u)
            up = tuple(-t for t in v)
            R.append([(tuple(pi + r * (math.cos(t) * ui + math.sin(t) * vi) for pi, ui, vi in zip(p, u, v)),
                       tuple(math.cos(t) * ui + math.sin(t) * vi for ui, vi in zip(u, v)))
                      for t in (2 * math.pi * (k + 0.5) / n for k in range(n))])
        for i in range(m if closed else m - 1):
            A, B = R[i], R[(i + 1) % m]
            for k in range(n):
                j = (k + 1) % n
                self.face([A[k][0], A[j][0], B[j][0], B[k][0]], mat, tuple(p + q for p, q in zip(A[k][1], A[j][1])))
        if not closed:
            for ring, c, nn in ((R[0], pts[0], sub(pts[0], pts[1])), (R[-1], pts[-1], sub(pts[-1], pts[-2]))):
                for k in range(n):
                    self.face([c, ring[k][0], ring[(k + 1) % n][0]], mat, nn)

    def dial(self, y, z, r, x, face, rim="alu", deep=2.6, n=20):
        """A round instrument on a sheet at x: its case, its rim, the face sunk in it."""
        self.rod((x, y, z), (x + deep, y, z), r, rim, n, caps=False)
        P = lambda q, i, xx: (xx, y + q * math.sin(2 * math.pi * i / n), z + q * math.cos(2 * math.pi * i / n))
        px, py, pw, ph = PICS[face]
        T = lambda i: ((px + pw / 2 + (pw / 2 - 1) * math.sin(2 * math.pi * i / n)) / SKIN,
                       1 - (py + ph / 2 - (ph / 2 - 1) * math.cos(2 * math.pi * i / n)) / SKIN)
        mid = ((px + pw / 2) / SKIN, 1 - (py + ph / 2) / SKIN)
        q = r - 1.3
        for i in range(n):
            t = 2 * math.pi * (i + 0.5) / n
            self.face([P(r, i, x + deep), P(r, i + 1, x + deep), P(q, i + 1, x + deep + 0.4), P(q, i, x + deep + 0.4)], rim,
                      (1, 0.5 * math.sin(t), 0.5 * math.cos(t)))
            self.face([P(q, i, x + deep + 0.4), P(q, i + 1, x + deep + 0.4), P(q, i + 1, x + 1.2), P(q, i, x + 1.2)], "dark",
                      (0.3, -math.sin(t), -math.cos(t)))
            self.quad([(x + 1.2, y, z), P(q, i, x + 1.2), P(q, i + 1, x + 1.2), P(q, i + 1, x + 1.2)], [mid, T(i), T(i + 1), T(i + 1)])

    def coil(self, c, R, r, mat, turns=3, tail=None):
        """A cable coiled flat against a back and hung on a peg: `turns` rings, each a little out of the last one's place."""
        for k in range(turns):
            a, b = R - 0.7 * k, R * 1.18 - 0.5 * k
            self.wire([(c[0] + 1.6 * k * 0.8, c[1] + a * math.sin(t) + (0.6 if k % 2 else -0.4), c[2] + b * math.cos(t) - 0.5 * k)
                       for t in (2 * math.pi * i / 16 for i in range(16))], r, mat, closed=True)
        if tail:
            self.wire(tail, r, mat)


# --- A: the cage ----------------------------------------------------------------------------------------------------------
BARS = 6                                                # from bar to bar


def cage():
    """Its back open to the hatch; within the wings (x under 4) only its floor and its roof; the gate in the front, 40 wide,
    shut, bolted and locked; the card STOOD DOWN hung across it (on the machine's head the roof's edge would hide it)."""
    m = Kit()
    X0, X1, H, Y = -28, 28, 56, 31
    m.pic([(X0, -Y - 1, 0.25), (X0, Y + 1, 0.25), (X1, Y + 1, 0.25), (X1, -Y - 1, 0.25)], "floor")
    for s in (-1, 1):
        a, b = sorted((s * Y, s * (Y - 2.6)))
        m.box(X1 - 2.6, a, 0, X1, b, H, "steel")                                    # the corner angle
        m.box(X0, a, H - 2.4, X1, b, H, "steel")                                    # the roof's edge
        m.box(4, a, 0, X1, b, 2.2, "steel")
        m.box(4, a, 26, X1, b, 27.6, "steel")                                       # the side's middle rail
        for x in (9, 15, 21):
            m.rod((x, s * (Y - 1.3), 2), (x, s * (Y - 1.3), H - 2), 0.85, "steel")
    m.box(X1 - 2.6, -Y, H - 2.4, X1, Y, H, "steel")                                 # the front's head and foot
    m.box(X1 - 2.6, -Y, 0, X1, Y, 2.2, "steel")
    for y in range(-24, 25, BARS):                                                  # the roof: bars from the machine out
        m.rod((X0, y, H - 1.2), (X1 - 1, y, H - 1.2), 0.85, "steel")
    m.rod((0, -Y + 1, H - 2.6), (0, Y - 1, H - 2.6), 0.9, "steel")
    G = 20.5                                                                       # the gate, half
    for y in (-26, 26):
        m.rod((X1 - 1.3, y, 2), (X1 - 1.3, y, H - 2), 0.85, "steel")
    gx0, gx1 = X1 - 0.4, X1 + 1.8
    for a, b in ((-G, -G + 2.2), (G - 2.2, G)):                                     # its frame, before the front's
        m.box(gx0, a, 3.4, gx1, b, H - 4, "alu")
    for a, b in ((3.4, 5.6), (27, 29), (H - 6.2, H - 4)):
        m.box(gx0, -G + 2.2, a, gx1, G - 2.2, b, "alu")
    for y in range(-15, 16, BARS):
        m.rod((X1 + 0.7, y, 5), (X1 + 0.7, y, H - 5), 0.8, "steel")
    for z in (11, 33):                                                              # hinges, on the left, under the card
        m.box(gx1 - 0.6, -G - 4, z - 1.4, gx1 + 0.5, -G + 1.6, z + 1.4, "dark")
        m.rod((gx1 + 0.4, -G - 0.4, z - 3), (gx1 + 0.4, -G - 0.4, z + 3), 1.0, "brass")
    m.box(gx1 - 0.4, G - 8, 24, gx1 + 1.2, G + 6.5, 32, "dark", front="latch")      # the lock's plate, the bolt, the padlock
    m.rod((gx1 + 2.2, G - 10, 30), (gx1 + 2.2, G + 7, 30), 0.9, "alu")
    m.box(gx1 + 1.2, G - 3.4, 20.5, gx1 + 3.6, G + 1.4, 25.6, "brass")
    m.wire([(gx1 + 2.4, G - 1 + 1.6 * math.sin(t), 25.4 + 3.6 * max(0.0, math.cos(t))) for t in
            (math.pi * (-0.5 + k / 6) for k in range(7))], 0.45, "alu")
    m.box(X1 + 2, -26, 38, X1 + 2.7, 26, 53, "cream", front="card")                 # the card STOOD DOWN, wired to the head
    for y in (-23, 23):
        m.wire([(X1 + 2.8, y, 50.6), (X1 + 2.4, y, 53.4), (X1 + 0.4, y * 0.97, H + 0.4), (X1 - 1.4, y * 0.96, H + 0.4)], 0.35, "dark", 4)
    return m


# --- B: the catch pole ------------------------------------------------------------------------------------------------------
def pole():
    m = Kit()
    for y in (-20, 10):                                                             # the hooks
        m.box(0, y - 2, -2, 0.8, y + 2, 7, "dark")
        m.wire([(0.6, y, 1), (2.4, y, -1.9), (3.8, y, -2.3), (5.2, y, -1.6), (5.8, y, 0.6)], 0.6, "steel")
    X = 3.8
    m.rod((X, -38, 0), (X, 20, 0), 1.25, "alu", 10)
    for a, b in ((-38, -26), (-9, 1)):                                             # its two grips, the end's knob
        m.rod((X, a, 0), (X, b, 0), 1.75, "rubber", 10)
        for k in range(int((b - a) // 2)):
            m.rod((X, a + 1 + 2 * k, 0), (X, a + 1.7 + 2 * k, 0), 1.95, "black", 10)
    m.rod((X, 19, 0), (X, 22, 0), 1.7, "brass", 10)                                 # the mouth the cable runs in
    m.wire([(X + 0.4 * math.sin(2 * t), 30.4 - 8.6 * math.cos(t), -2.2 * (1 - math.cos(t)) / 2 + 7.6 * math.sin(t))
            for t in (2 * math.pi * k / 24 for k in range(25))], 0.55, "black", 6)
    m.wire([(X, -38, 0), (X + 0.6, -40.4, -0.8), (X + 0.4, -41.4, -4), (X, -40.6, -7)], 0.5, "black")
    m.rod((X, -42, -7.6), (X, -39, -7.6), 1.0, "red", 8)                        # the cable's pull
    return m


# --- C, D: the check trays --------------------------------------------------------------------------------------------------
def trays(full):
    """On its cabinet (z 0 its top): 46 wide, 21 deep, 70 high. `full`: which tray has the paper, "IN" or "OUT"."""
    m = Kit()
    W, D, H = 22.5, 21, 70
    m.box(0, -W, 0, 1, W, H, "tray")                                                # the back
    for s in (-1, 1):
        a, b = sorted((s * W, s * (W - 1.4)))
        m.box(1, a, 0, D, b, H, "enamel")
    m.box(0, -W - 0.6, H, D + 0.6, W + 0.6, H + 1.6, "alu")                         # its top
    for name, z in (("OUT", 1), ("IN", 36)):
        m.box(1, -W + 1.4, z, D - 1, W - 1.4, z + 1.4, "enamel")                    # the tray's floor
        m.box(D - 1.6, -W + 1.4, z, D, W - 1.4, z + 5, "alu")                       # its lip
        m.rod((D - 0.8, -W + 1.4, z + 8), (D - 0.8, W - 1.4, z + 8), 0.55, "alu", 6)
        for y in (-12, 0, 12):
            m.rod((D - 0.8, y, z + 5), (D - 0.8, y, z + 8), 0.45, "alu", 6)
        m.box(D, -20, z - 1.4, D + 0.7, -6, z + 5.6, "white", front=name)           # its label
        if name == full:                                                            # the paper, folded, leaning back
            lean = lambda x, y, zz: (x - 0.16 * zz, y, z + 1.6 + zz)
            x0, x1, y0, y1, h = 9, 12, -16, 18, 25
            m.pic([lean(x1, y0, h), lean(x1, y1, h), lean(x1, y1, 0), lean(x1, y0, 0)], "paper")
            for j, n in ((y0, -1), (y1, 1)):                                        # (the fold's ends, its leaves)
                for k in range(3):
                    a, b = x0 + k, x0 + k + 1
                    m.face([lean(a, j, h), lean(b, j, h), lean(b, j, 0), lean(a, j, 0)], "paper" if k % 2 == 0 else "cream", (0.2, n, 0.1))
            for k in range(3):
                a, b = x0 + k, x0 + k + 1
                m.face([lean(a, y0, h), lean(a, y1, h), lean(b, y1, h), lean(b, y0, h)], "cream" if k == 1 else "paper", (0, 0, 1))
            m.face([lean(x0, y0, h), lean(x0, y1, h), lean(x0, y1, 0), lean(x0, y0, 0)], "paper", (-1, 0, 0))
    return m


# --- E, F, G: the check frame's fittings --------------------------------------------------------------------------------------
INNER, OUTER, FRONT, TALL = 40, 72, 24, 128             # the posts: rig_body.SIZES["C"]


def at(name, left):
    """A dial's place (DIALS: on its post's picture): y, z, radius."""
    u, z, r = DIALS[name]
    return (-OUTER if left else INNER) + u, z, r


def head_cables(m, s, x=10):
    """From a post's top into the head's side: a red cable and a black one, each in a gland."""
    for k, mat in enumerate(("red", "black")):
        xx, y = x + 5 * k - 4, s * (58 - 7 * k)
        m.rod((xx, y, TALL), (xx, y, TALL + 2), 1.9, "brass", 8)
        m.wire([(xx, y, TALL + 1), (xx, y, TALL + 6), (xx, y - s * 2, TALL + 10 - 2 * k), (xx, y - s * 6, TALL + 12 - 3 * k),
                (xx, s * INNER, TALL + 12 - 3 * k)], 1.1, mat, 6)
        m.rod((xx, s * (INNER + 2), TALL + 12 - 3 * k), (xx, s * INNER, TALL + 12 - 3 * k), 1.9, "brass", 8)


LAMP_Y = -64                                            # the lamp's place on the north post's top


def fittings():
    m = Kit()
    y, z, r = at("hours", True)
    m.dial(y, z, r, FRONT, "hours", "alu", 3)
    for name in ("here", "there"):
        y, z, r = at(name, False)
        m.dial(y, z, r, FRONT, name, "brass", 2.6)
    for s in (-1, 1):
        head_cables(m, s, 12)
    m.rod((12, LAMP_Y, TALL), (12, LAMP_Y, TALL + 2), 5.4, "dark", 12)              # the lamp's foot
    return m


def lamp():
    m = Kit()
    R, N, K = 4.4, 12, 5
    P = lambda i, k: (R * math.sin(math.pi / 2 * k / K) * math.cos(2 * math.pi * i / N), R * math.sin(math.pi / 2 * k / K) * math.sin(2 * math.pi * i / N),
                      4 + 1.25 * R * math.cos(math.pi / 2 * k / K))
    m.rod((0, 0, 1.5), (0, 0, 4), R, "amber", N)
    for i in range(N):
        for k in range(K):
            p = P(i + 0.5, k + 0.5)
            m.face([P(i, k), P(i + 1, k), P(i + 1, k + 1), P(i, k + 1)], "amber", (p[0], p[1], p[2] - 4 + 2))
    for t in (0, math.pi / 2):                                                      # its guard
        m.wire([(5.2 * math.cos(a) * math.cos(t), 5.2 * math.cos(a) * math.sin(t), 2 + 9.2 * math.sin(a)) for a in
                (math.pi * k / 10 for k in range(11))], 0.4, "steel", 5)
    m.wire([(5.1 * math.cos(a), 5.1 * math.sin(a), 5.5) for a in (2 * math.pi * k / 14 for k in range(14))], 0.4, "steel", 5, closed=True)
    return m


BASE, HEAD_Z = 20, 88                                   # the open posts' base (rig_body: bare), the instrument heads' foot


def unwired():
    m = Kit()
    for s in (-1, 1):
        lo, hi = sorted((s * INNER, s * OUTER))
        for a, b in ((lo, lo + 1.6), (hi - 1.6, hi)):                               # the cheeks
            m.box(8, a, BASE, FRONT, b, HEAD_Z, "enamel")
            m.box(FRONT - 1.2, a - 0.02, BASE, FRONT + 0.1, b + 0.02, HEAD_Z, "alu")
        m.box(8, lo, HEAD_Z, FRONT, hi, TALL, "enamel", front="headL" if s < 0 else "headR")
        m.pic([(8, lo, TALL + 0.05), (8, hi, TALL + 0.05), (FRONT, hi, TALL + 0.05), (FRONT, lo, TALL + 0.05)], "top")
        for z in (BASE + 4, HEAD_Z - 4):                                            # where the panel screws on
            for y in (lo + 3.4, hi - 3.4):
                m.box(FRONT - 4, y - 1.6, z - 1.6, FRONT - 3, y + 1.6, z + 1.6, "steel")
                m.rod((FRONT - 3, y, z), (FRONT - 2.4, y, z), 0.7, "dark", 6)
        c = s * (INNER + OUTER) / 2
        m.rod((8, c, 78), (18, c, 79), 1.1, "steel", 8)                             # a peg; the cables coiled on it
        m.coil((11, c, 66.5), 9.4, 1.15, "red" if s < 0 else "black",
               tail=[(12, c + 7, 58), (12.5, c + 9, 48), (13, c + 6, 38), (12, c + 3, 30), (13, c - 2, 24), (14, c - 7, BASE + 1.4), (18, c - 9, BASE + 1.2)])
        m.coil((15.4, c + 0.8, 67.5), 8, 0.95, "copper" if s < 0 else "red", turns=2,
               tail=[(16, c - 6.5, 60), (16.5, c - 8, 52), (17, c - 7, 43), (16.6, c - 8.4, 36)])
        m.rod((16.6, c - 8.4, 36), (16.5, c - 8.7, 31.5), 1.7, "black", 8)           # that one's plug
        m.rod((16.5, c - 8.7, 31.5), (16.5, c - 8.8, 29.6), 1.1, "brass", 8)
    y, z = -OUTER + 16, 111                                                         # the dials, at rest
    m.dial(y, z - 3, 12, FRONT, "rest", "alu", 3)
    m.dial(INNER + 16, z - 3, 10, FRONT, "stop", "brass", 2.6)
    for s in (-1, 1):                                                               # the head's glands, nothing in them
        for k in range(2):
            m.rod((8 + 5 * k, s * (INNER + 2), TALL + 12 - 3 * k), (8 + 5 * k, s * INNER, TALL + 12 - 3 * k), 1.9, "brass", 8)
            m.rod((8 + 5 * k, s * (INNER + 2.3), TALL + 12 - 3 * k), (8 + 5 * k, s * INNER, TALL + 12 - 3 * k), 1.1, "rubber", 8)
    m.rod((12, LAMP_Y, TALL), (12, LAMP_Y, TALL + 2), 5.4, "dark", 12)              # the lamp's foot, two wires out of it
    m.rod((12, LAMP_Y, TALL + 2), (12, LAMP_Y, TALL + 2.6), 2.2, "rubber", 10)
    for k, mat in ((-1, "red"), (1, "black")):
        m.wire([(12, LAMP_Y + k * 0.6, TALL + 2), (12.4, LAMP_Y + k * 1.4, TALL + 5), (13, LAMP_Y + k * 2.8, TALL + 6.5)], 0.45, mat)
    for k, (y, lean) in enumerate(((-93, 0.12), (-101, 0.17))):                     # the two panels, one before the other
        x = 1 + 2.6 * k
        P = lambda dx, yy, zz, y=y, x=x, lean=lean: (x + dx + lean * (44 - zz), y + yy, zz)
        m.pic([P(1.4, -14, 44), P(1.4, 14, 44), P(1.4, 14, 0), P(1.4, -14, 0)], "panel")
        for a, b in ((-14, -14), (14, 14)):
            m.face([P(0, a, 44), P(1.4, a, 44), P(1.4, b, 0), P(0, b, 0)], "alu", (0, a, 0))
        m.face([P(0, -14, 44), P(0, 14, 44), P(1.4, 14, 44), P(1.4, -14, 44)], "alu", (0, 0, 1))
        m.face([P(0, -14, 44), P(0, 14, 44), P(0, 14, 0), P(0, -14, 0)], "dark", (-1, 0, 0))
    return m


OFF = dict(B=-1, C=-1, D=-1, E=-20, F=-20)              # the thing stands so far out of the wall (check_frame.dress)
MODELS = dict(A=("ajbencha", cage), B=("ajbenchb", pole), C=("ajbenchc", lambda: trays("IN")), D=("ajbenchd", lambda: trays("OUT")),
              E=("ajbenche", fittings), F=("ajbenchf", unwired), G=("ajbenchg", lamp))


# === the skin =================================================================================================================
def dial_face(size, ground=GL.FACE):
    """A dial's face, `size` across: cream, shaded where its rim stands over it."""
    im = Img(size, size, ground)
    c = (size - 1) / 2
    for y in range(size):
        for x in range(size):
            d = math.hypot(x - c, y - c) / c
            k = 1.03 - 0.05 * d * d
            s = math.hypot(x - c - 2.5, y - c - 3.5) / c                             # the rim's shadow, from the upper left
            if s > 0.86:
                k *= 1 - 0.45 * min(1.0, (s - 0.86) / 0.12)
            im.px[y * size + x] = list(shade(ground, k)) + [255]
    return im


def ray(im, c, t, r1, r2, colour, wide=1.0):
    """A stroke from r1 to r2 along t (degrees from twelve, clockwise)."""
    a = math.radians(t)
    for i in range(int((r2 - r1) * 2) + 1):
        r = r1 + i / 2
        im.disc(c + r * math.sin(a), c - r * math.cos(a), wide, colour)


def glint(im):
    s = im.w
    for i in range(s):
        for j in range(5):
            x, y = s * 0.2 + i * 0.5 + j, s * 0.62 - i * 0.5
            if math.hypot(x - s / 2, y - s / 2) < s * 0.42:
                blend(im, int(x), int(y), (255, 255, 255), 0.22 if j < 3 else 0.12)


def hours_dial(at_hour):
    """HOURS BACK: 0 to 48 round three quarters of the face, a red mark at 36, the hand at `at_hour`."""
    im = dial_face(96)
    c, sweep = 47.5, lambda h: -135 + 270 * h / 48
    for h in range(0, 49, 2):
        big = h % 12 == 0
        ray(im, c, sweep(h), 34 if big else 38 if h % 6 == 0 else 40, 42, INK, 1.2 if big else 0.6)
    for k in range(24):
        ray(im, c, sweep(33) + k * (sweep(39) - sweep(33)) / 23, 43, 44.5, (206, 40, 30), 0.8)
    for h in (0, 12, 24, 36, 48):
        t, s = math.radians(sweep(h)), str(h)
        w = GL.card_width(s, 2)
        x, y = c + 26 * math.sin(t) - w / 2, c - 26 * math.cos(t) - 5
        GL.card_words(im, s, round(x), round(y), RED if h == 36 else INK, 2)
    ray(im, c + 1.5, sweep(at_hour), -10, 36, (150, 146, 134), 1.0)                  # the hand, its shadow first
    ray(im, c, sweep(at_hour), -10, 36, (190, 32, 26), 1.0)
    im.disc(c, c, 5, INK)
    im.disc(c - 1, c - 1, 2, (120, 120, 126))
    glint(im)
    return im


def clock_dial(day, hour=11, minute=45):
    """A clock's face with the day in its window; `day` None: stopped at twelve, the window empty."""
    im = dial_face(76, (244, 242, 232))
    c = 37.5
    for h in range(12):
        ray(im, c, 30 * h, 27 if h % 3 else 24, 31, INK, 0.7 if h % 3 else 1.4)
    for k in range(60):
        ray(im, c, 6 * k, 31, 31.5, (90, 90, 94), 0.4)
    im.rect(28, 46, 48, 60, (60, 60, 64))                                           # the day's window, under the middle
    im.rect(29, 47, 47, 59, (250, 250, 246) if day else (28, 28, 32))
    if day:
        GL.card_words(im, str(day), 38 - GL.card_width(str(day), 2) // 2, 48, RED, 2)
    m = 6 * minute if day else 0
    hh = 30 * hour + minute / 2 if day else 0
    for dx, col in ((1.5, (176, 172, 160)), (0, INK)):
        ray(im, c + dx, hh, -5, 17, col, 1.6)
        ray(im, c + dx, m, -7, 27, col, 1.0)
    im.disc(c, c, 3, INK)
    im.disc(c, c, 1, BRASS)
    glint(im)
    return im


def front_page():
    """The morning paper folded, 36 by 26 at four dots a unit: its head, the rules, the day large, a picture, the columns."""
    w, h = 144, 104
    im = Img(w, h, PAPER)
    for y in range(h):
        for x in range(w):
            im.px[y * w + x] = list(shade(PAPER, 1.0 - 0.1 * (y / h) ** 2 + 0.03 * (vn(x, y, 8801, 13) - 0.5))) + [255]
    for k, s in enumerate(("MORNING", "EDITION")):                              # (as large as the page takes them)
        GL.card_words(im, s, w // 2 - GL.card_width(s, 2) // 2, 4 + 12 * k, INK, 2)
    im.rect(5, 28, w - 5, 30, INK)
    s = "15TH"
    GL.card_words(im, s, w // 2 - GL.card_width(s, 6) // 2, 33, INK, 6)
    im.rect(5, 66, w - 5, 67, INK)
    im.rect(8, 71, 62, 100, (150, 150, 146))                                        # a halftone: the Institute's front
    for y in range(72, 99):
        for x in range(9, 61):
            v = 196 if y < 80 else 122 if (x - 9) % 9 in (2, 3, 4, 5) and y % 8 < 5 else 168
            v = 92 if 32 <= x < 39 and y > 88 else v
            v += 18 if (x + y) % 2 else -18
            im.px[y * w + x] = [v, v, int(v * 0.97), 255]
    for col, x0 in enumerate((68, 104)):
        for y in range(72, 100, 3):
            ln = 31 if h32(col, y, 8802) > 0.25 else 22
            for x in range(x0, x0 + ln):
                if h32(x // 2, y, 8803) > 0.2:
                    im.set(x, y, (104, 102, 98))
    im.rect(0, h - 3, w, h, shade(PAPER, 0.78))                                     # the fold
    return im


def name_card(s):
    im = Img(64, 32, WHITE)
    im.frame(0, 0, 64, 32, BLUE_INK, 2)
    k = 4 if GL.card_width(s, 4) < 58 else 3
    GL.card_words(im, s, 32 - GL.card_width(s, k) // 2, 6 if k == 4 else 8, BLUE_INK, k)
    return im


def cage_floor():
    """The plinth's top in the cage, 56 deep and 64 wide at two dots a unit, the machine's side up: a drained steel tray,
    worn, the bars' shadows on it (the lamp is over the room's middle, out and up), straw in its corners."""
    w, h = 128, 112
    im = Img(w, h, (112, 118, 122))
    for y in range(h):
        for x in range(w):
            k = 0.86 + 0.16 * vn(x, y, 8811, 25) + 0.05 * h32(x, y, 8812)
            if y < 56:
                k *= 0.66 + 0.34 * y / 56                                            # the dark between the wings
            im.px[y * w + x] = list(shade((112, 118, 122), k)) + [255]
    for y in range(8, h - 6, 12):                                                   # the drain's slots
        for x in range(12, w - 12, 20):
            im.rect(x, y, x + 12, y + 3, (34, 36, 40))
            im.rect(x, y + 3, x + 12, y + 4, (160, 166, 170))
    for k in range(-24, 25, BARS):                                                  # the roof's bars and the gate's
        for y in range(h):
            for d in range(3):
                blend(im, 64 + 2 * k + 5 + d, y, (16, 18, 22), 0.34 if d == 1 else 0.2)
    for y in (h - 34, h - 12):
        for x in range(w):
            blend(im, x, y, (16, 18, 22), 0.34)
            blend(im, x, y + 1, (16, 18, 22), 0.2)
    for i in range(150):                                                            # straw
        x, y = int(h32(i, 1, 8813) * w), int(h - 1 - (h32(i, 2, 8813) ** 2) * 70)
        x = x if h32(i, 3, 8813) < 0.35 else x // 4 if i % 2 else w - 1 - x // 4
        a, ln = h32(i, 4, 8813) * math.pi, 4 + h32(i, 5, 8813) * 7
        for j in range(int(ln)):
            blend(im, int(x + j * math.cos(a)), int(y + j * math.sin(a) * 0.6), shade((206, 176, 96), 0.75 + 0.4 * h32(i, 6, 8813)), 0.9)
    return im


def front_panel():
    """A post's front taken off, 28 by 44 at four dots: enamel, louvres, a pressed field, its empty screw holes."""
    w, h = 112, 176
    im = Img(w, h, GL.GB)
    for y in range(h):
        for x in range(w):
            im.px[y * w + x] = list(shade(GL.GB, 1.04 - 0.16 * y / h + 0.03 * (vn(x, y, 8821, 19) - 0.5))) + [255]
    bevel(im, 0, 0, w, h, GL.GB, t=3)
    for y in range(30, 96, 9):
        im.rect(18, y, w - 18, y + 3, shade(GL.GB, 0.4))
        im.rect(18, y + 3, w - 18, y + 5, shade(GL.GB, 1.2))
    for x in (12, w - 13):
        for y in (12, h - 13):
            im.disc(x, y, 5, shade(GL.GB, 0.7))
            im.disc(x, y, 3, (26, 28, 32))
    im.rect(18, 112, w - 18, 150, shade(GL.GB, 0.95))             # a pressed field under them
    bevel(im, 18, 112, w - 18, 150, GL.GB, up=False, t=2)
    for i in range(40):                                                             # scuffs at its foot
        x, y = int(h32(i, 1, 8822) * w), int(h - 4 - h32(i, 2, 8822) * 24)
        blend(im, x, y, (90, 98, 106), 0.5)
        blend(im, x + 1, y, (90, 98, 106), 0.4)
    return im


def instrument_head(left):
    """The open posts' upper box, 32 by 40 at two dots: the posts' bands (gfx_rig_body.shell) and the sheet, a dial on it."""
    import gfx_rig_body as RB
    whole = RB.shell(32, 128, 8700 + left)
    im = Img(32, 40)
    im.px = [list(p) for p in whole.px[:32 * 40]]
    im.rect(0, 38, 32, 40, GL.ALU)
    im.rect(0, 39, 32, 40, shade(GL.ALU, 0.55))
    im = GL.double(im)
    RB.sunk(im, 32, 40, 24 if left else 20)
    return im


def latch():
    im = Img(48, 48, (96, 104, 112))
    for y in range(48):
        im.rect(0, y, 48, y + 1, shade((96, 104, 112), 1.12 - 0.3 * y / 48))
    bevel(im, 0, 0, 48, 48, (96, 104, 112), t=2)
    for x in (6, 41):
        for y in (6, 41):
            screw(im, x, y)
    im.rect(8, 19, 40, 23, (30, 32, 36))
    return im


def skin():
    im = Img(SKIN, SKIN, (60, 60, 64))
    for row, (mat, c) in enumerate(MATS.items()):
        for col in range(SHADES):
            k = 0.34 + 0.92 * col / (SHADES - 1)
            hot = max(0.0, col - 11) / 4 * (0.4 if mat in ("steel", "alu", "brass", "copper", "amber") else 0.12)
            for y in range(CELL_H):
                for x in range(CELL_W):
                    q = [min(255, v * k) for v in c]
                    q = [v + (255 - v) * hot for v in q]
                    f = 1 + 0.05 * (h32(x + 40 * col, y + 20 * row, 8830) - 0.5)
                    im.px[(row * CELL_H + y) * SKIN + col * CELL_W + x] = [int(min(255, v * f)) for v in q] + [255]
    top = Img(64, 48, GL.GB)                                                        # a post's top: sheet, a rail along its edge
    bevel(top, 0, 0, 64, 48, GL.GB, t=2)
    top.noise(3, 8831)
    faces = dict(paper=front_page(), hours=hours_dial(36), rest=hours_dial(0), here=clock_dial(15), there=clock_dial(13),
                 stop=clock_dial(None), IN=name_card("IN"), OUT=name_card("OUT"), floor=cage_floor(), panel=front_panel(),
                 latch=latch(), card=stood_card(), headL=instrument_head(True), headR=instrument_head(False), top=top)
    for name, (x0, y0, w, h) in PICS.items():
        p = faces[name]
        assert (p.w, p.h) == (w, h), (name, p.w, p.h)
        for y in range(h):
            im.px[(y0 + y) * SKIN + x0:(y0 + y) * SKIN + x0 + w] = [list(q) for q in p.px[y * w:(y + 1) * w]]
    return im


def make(out):
    out["models/ajbench.png"] = skin().png()
    flat = Img(4, 4, MATS["steel"]).png()                                           # (the models' sprites: never seen)
    for frame, (name, build) in MODELS.items():
        kit, dx = build(), OFF.get(frame, 0)
        kit.v = [(x + dx, y, z) for x, y, z in kit.v]
        out[f"models/{name}.obj"] = kit.obj()
        out[f"sprites/AJ8R{frame}0.png"] = flat


if __name__ == "__main__":                                        # python3 gfx_bench.py <folder>: the files, to look at
    import sys
    o = {}
    make(o)
    for name, data in o.items():
        with open(f"{sys.argv[1]}/{name.split('/')[1]}", "wb") as f:
            f.write(data)
