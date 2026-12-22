"""The wreck of MAP27's fire door 166 (PLAN.md, "MAP27: Doom's part follows its door, the second rough version"; Vadim,
2026-12-22, of the first version's hole with stone rubble: "it looks like there was a wall there, but it wasn't, it was a
door"): the steel leaf torn in pieces, each a body, a slab of the leaf's own face (ajarmap.bolt_face(128), its lowest 96)
bent and torn, as Wavefront models (GZDoom draws them for src/modeldef.txt's two classes, map27.zs AjarFireWreck and
AjarFireWreckOld, the same models in the leaf's rusted skin):
  frame A  the big half, 76 of the leaf's 128, lying on the floor with its outer face (the octagon's) up: bulged outward by
           the blows from inside and torn through by three claws side by side, the steel bent out along each tear (Vadim,
           2026-12-22: "it's difficult to understand how that happens when I just put the door out, any clues")
  frame B  the other half, 52 wide, leaning on the doorway's jamb
  frame C  the leaf's top strip, torn along its foot, still in its slot under the lintel
  frame D  a scrap
  frame E  not of the wreck: the whole leaf bulged outward, shown before the shut door's face for a moment at each blow
           (map27.zs AjarFireJolt)
Coordinates below are the game's (x, y, z up) at angle 0; the file has y up and its z the game's -y."""
import math

from gfx import unpng, Img
import ajarmap

W, H, THICK = 128, 96, 5
SKIN = 128
FINE = 2                                # the skin's texels a unit
DARK = 1 - (H + 12) / SKIN              # the skin's rows under the leaf's face, as v: the metal's edge in the dark, black, bare
BLACK = 1 - (H + 18) / SKIN             # torn steel
TORN = 1 - (H + 22) / SKIN
TEAR = (56, 47, 60, 50, 57, 44, 53)     # the tear between the halves: u by rows from the leaf's foot up


def tear(v):
    t = max(0.0, min(0.9999, v / H)) * (len(TEAR) - 1)
    i = int(t)
    return TEAR[i] + (TEAR[i + 1] - TEAR[i]) * (t - i)


class Mesh:
    def __init__(self):
        self.v, self.t, self.f = [], [], []

    def quad(self, pts, uvs):
        """Drawn from both sides."""
        k = len(self.v)
        self.v += pts
        self.t += uvs
        for tri in ((0, 1, 2), (0, 2, 3)):
            self.f.append([k + i for i in tri])
            self.f.append([k + i for i in reversed(tri)])

    def slab(self, us, vs, at, thick=THICK):
        """A bent slab: us(j) the columns' places u along row vs[j]; at(u, v, w) its point w deep behind the face."""
        n, m = len(us(0)), len(vs)
        P = [[(us(j)[i], vs[j]) for i in range(n)] for j in range(m)]
        uv = lambda q: (q[0] / SKIN, 1 - (H - q[1]) / SKIN)
        dark = lambda a: (a / SKIN, 1 - (H + 12) / SKIN)
        for j in range(m - 1):
            for i in range(n - 1):
                q = (P[j][i], P[j][i + 1], P[j + 1][i + 1], P[j + 1][i])
                for w in (0, thick):
                    self.quad([at(*c, w) for c in q], [uv(c) for c in q])
        rim = ([P[0][i] for i in range(n)] + [P[j][-1] for j in range(1, m)] + [P[-1][i] for i in range(n - 2, -1, -1)]
               + [P[j][0] for j in range(m - 2, -1, -1)])
        for a, b in zip(rim, rim[1:]):
            self.quad([at(*a, 0), at(*b, 0), at(*b, thick), at(*a, thick)],
                      [dark(4), dark(20), (20 / SKIN, dark(0)[1] - 4 / SKIN), (4 / SKIN, dark(0)[1] - 4 / SKIN)])

    def obj(self):
        out = ["# tools/gfx_fire27.py", "o wreck"]
        out += [f"v {x:.2f} {z:.2f} {-y:.2f}" for x, y, z in self.v]
        out += [f"vt {u:.4f} {v:.4f}" for u, v in self.t]
        out += ["f " + " ".join(f"{i + 1}/{i + 1}" for i in f) for f in self.f]
        return ("\n".join(out) + "\n").encode()


def spread(a, b, n):
    return [a + (b - a) * i / n for i in range(n + 1)]


# the three claws' tears in the big half: the middle's u at v 48, its lowest v, its highest, its widest half width; they
# run up the leaf side by side, leaning alike
CLAWS = ((78, 16, 80, 3.4), (92, 9, 88, 4.2), (106, 18, 84, 3.6))
CLAW_LEAN = 0.16
LIP = 3.5                               # how much of the steel beside a tear is bent out


def claw(k, v):
    """(the middle's u, the half width) of tear k at v, its edge jagged."""
    u, v0, v1, w = CLAWS[k]
    mid = u + CLAW_LEAN * (v - 48) + 1.2 * math.sin(v * 0.11 + k)
    if not v0 < v < v1:
        return mid, 0.0
    t = (v - v0) / (v1 - v0)
    open_ = min(1.0, t * 5, (1 - t) * 2.2)                       # (it goes in deep and runs out)
    return mid, w * open_ * (0.86 + 0.14 * math.sin(v * 1.9 + 2.3 * k))


def lying():
    """Its outer face up: u along x, v along y; bulged up by the blows, two corners bent up, the three tears open to the
    dark under it, their edges standing up."""
    m = Mesh()
    vs = spread(0, H, 32)

    def z(u, v):
        bulge = 13 * max(0, 1 - ((u - 92) / 42) ** 2) * max(0, 1 - ((v - 50) / 54) ** 2)
        crease = 4 * max(0, 1 - abs(v - 52 - (u - 90) * 0.35) / 22)
        curl = 12 * max(0, (u - 104) / 24) ** 2 * max(0, (v - 50) / 46) + 9 * max(0, 1 - v / 26) * max(0, (74 - u) / 24)
        prop = 0.2 * (u - 52)                                    # (it lies on what is left of the frame's foot: its
        return THICK + 1 + bulge + crease + curl + prop          # door side higher, its face toward the octagon)

    # a row of points: (u, the skin's u, how far bent up); between the pairs OPEN there is nothing
    def row(v):
        pts = [(tear(v), tear(v), 0.0)]
        for k in range(3):
            c, w = claw(k, v)
            f = w / CLAWS[k][3]                                  # (0 where the tear is shut)
            jag = 1 + 0.25 * math.sin(v * 2.7 + k * 1.7)
            up = 2.6 * f * jag
            pts += [(c - w - LIP, c - w - LIP, 0.0), (c - w - 1.6 * f, c - w, up),
                    (c + w + 1.6 * f, c + w, up * 0.8), (c + w + LIP, c + w + LIP, 0.0)]
        return pts + [(W, W, 0.0)]
    rows = [row(v) for v in vs]
    holes = {2, 6, 10}                                           # (cells, by the point on their left)
    uv = lambda su, v: (su / SKIN, 1 - (H - v) / SKIN)
    P = lambda p, v, w: (p[0] - 90, v - H / 2, z(p[1], v) + p[2] - w)
    torn = [(0.1, TORN), (0.5, TORN), (0.5, TORN - 0.05), (0.1, TORN - 0.05)]
    dark = [(0.03, DARK), (0.12, DARK), (0.12, DARK - 0.03), (0.03, DARK - 0.03)]
    for j in range(len(vs) - 1):
        a, b, va, vb = rows[j], rows[j + 1], vs[j], vs[j + 1]
        for i in range(len(a) - 1):
            if i in holes:
                continue
            m.quad([P(a[i], va, 0), P(a[i + 1], va, 0), P(b[i + 1], vb, 0), P(b[i], vb, 0)],
                   [uv(a[i][1], va), uv(a[i + 1][1], va), uv(b[i + 1][1], vb), uv(b[i][1], vb)])
            m.quad([P(a[i], va, THICK), P(a[i + 1], va, THICK), P(b[i + 1], vb, THICK), P(b[i], vb, THICK)], dark)
        for i in [x for h in holes for x in (h, h + 1)]:         # the tears' own edges, bare steel
            if a[i][2] or b[i][2]:
                m.quad([P(a[i], va, 0), P(b[i], vb, 0), P(b[i], vb, THICK), P(a[i], va, THICK)], torn)
        for i in (0, len(a) - 1):                                # the slab's rim
            m.quad([P(a[i], va, 0), P(b[i], vb, 0), P(b[i], vb, THICK), P(a[i], va, THICK)], dark)
    for j in (0, len(vs) - 1):
        a, v = rows[j], vs[j]
        for i in range(len(a) - 1):
            m.quad([P(a[i], v, 0), P(a[i + 1], v, 0), P(a[i + 1], v, THICK), P(a[i], v, THICK)], dark)
    # the dark under it, seen through the tears
    m.quad([(-26, -42, 0.7), (32, -42, 0.7), (32, 42, 0.7), (-26, 42, 0.7)], [(0.03, BLACK), (0.12, BLACK), (0.12, BLACK - 0.02), (0.03, BLACK - 0.02)])
    return m


def struck():
    """The whole leaf standing in its frame, seen from the octagon (x -), its middle driven out by a blow; its foot at z 0."""
    m = Mesh()
    us, vs = spread(0, W, 12), spread(0, H, 9)

    def at(u, v):
        return (-0.5 - 9 * max(0, 1 - ((u - 64) / 62) ** 2) * max(0, 1 - ((v - 44) / 50) ** 2), 64 - u, v)
    for j in range(len(vs) - 1):
        for i in range(len(us) - 1):
            q = ((us[i], vs[j]), (us[i + 1], vs[j]), (us[i + 1], vs[j + 1]), (us[i], vs[j + 1]))
            m.quad([at(*c) for c in q], [(u / SKIN, 1 - (H - v) / SKIN) for u, v in q])
    return m


def leaning():
    """Its foot out in the doorway (y +), its head on the jamb (y 0); u along x; bowed; the face away from the jamb."""
    m = Mesh()
    vs = spread(0, H, 10)

    def at(u, v, w):
        k = v / H
        out = 34 * (1 - k) + 5 + 7 * math.sin(math.pi * k) + 6 * max(0, (u - 30) / 26) * k
        return (u - 26, out - w, v * 0.94)
    m.slab(lambda j: spread(0, tear(vs[j]), 5), vs, at)
    return m


def strip():
    """The leaf's top, hanging from z 0 down; u along y (the doorway's width), its middle at 0."""
    m = Mesh()
    foot = (74, 80, 70, 84, 77, 86, 73, 82, 76, 71, 83, 78, 88, 75, 81, 74, 79)
    n = len(foot) - 1
    for i in range(n):
        a, b = W * i / n, W * (i + 1) / n
        for w in (-THICK / 2, THICK / 2):
            m.quad([(w, a - W / 2, foot[i] - H), (w, b - W / 2, foot[i + 1] - H), (w, b - W / 2, 0), (w, a - W / 2, 0)],
                   [(a / SKIN, 1 - (H - foot[i]) / SKIN), (b / SKIN, 1 - (H - foot[i + 1]) / SKIN), (b / SKIN, 1), (a / SKIN, 1)])
        y = 1 - (H + 12) / SKIN
        m.quad([(-THICK / 2, a - W / 2, foot[i] - H), (-THICK / 2, b - W / 2, foot[i + 1] - H),
                (THICK / 2, b - W / 2, foot[i + 1] - H), (THICK / 2, a - W / 2, foot[i] - H)],
               [(.03, y), (.1, y), (.1, y - .03), (.03, y - .03)])
    return m


def scrap():
    m = Mesh()
    vs = [30, 38, 46]
    wide = {30: (20, 32), 38: (16, 37), 46: (23, 33)}
    m.slab(lambda j: spread(*wide[vs[j]], 3), vs, lambda u, v, w: (u - 27, v - 38, 4 + abs(u - 27) * 0.5 - w), thick=3)
    return m


def skin(out, leaf, claws=True, torn=((206, 208, 214), (120, 122, 128))):
    """The leaf's lowest 96 rows on top, FINE texels a unit; under them the torn metal's dark, black, and bare torn steel
    (`torn`: its light and its dark). With `claws` the three tears on it: the edges bent toward the light and away from it,
    bare steel along the tear, fine scores beside it where the claws' tips ran before they went through."""
    src = unpng(out[f"textures/{leaf}.png"])
    S = SKIN * FINE
    im = Img(S, S, (74, 72, 72))
    for y in range(H * FINE):
        for x in range(W * FINE):
            im.px[y * S + x] = list(src.px[(src.h - H + y // FINE) * src.w + x // FINE])
    r = [0, 0, 0]
    for x in range(W):
        p = src.px[(src.h - 40) * src.w + x]
        r = [a + b / W for a, b in zip(r, p)]
    hi, lo = torn
    im.rect(0, H * FINE, S, S, tuple(int(c * 0.55) for c in r))
    im.rect(0, (H + 16) * FINE, S, (H + 21) * FINE, (10, 9, 9))
    for y in range((H + 21) * FINE, S):
        for x in range(S):
            f = 0.5 + 0.5 * math.sin(x * 1.3 + math.sin(y * 0.9) * 2)
            im.px[y * S + x] = [int(a + (b - a) * f) for a, b in zip(lo, hi)] + [255]
    if not claws:
        return im
    mix = lambda p, q, f: [int(a + (b - a) * f) for a, b in zip(p[:3], q)] + [255]
    for y in range(H * FINE):
        v = H - (y + 0.5) / FINE
        for k in range(3):
            c, w = claw(k, v)
            u, v0, v1, _ = CLAWS[k]
            for x in range(int((c - 14) * FINE), min(S, int((c + 14) * FINE))):
                d = (x + 0.5) / FINE - c
                i = y * S + x
                if w > 0:
                    e = abs(d) - w
                    if e < 0:
                        im.px[i] = [8, 7, 7, 255]
                    elif e < 1.1:
                        im.px[i] = mix(im.px[i], hi if d < 0 else lo, 0.9)
                    elif e < LIP + 1:                            # the bent steel: one side to the light, one from it
                        f = 1 - (e - 1.1) / LIP
                        im.px[i] = mix(im.px[i], (250, 250, 250) if d < 0 else (0, 0, 0), 0.38 * f)
                elif v1 <= v < v1 + 9 or v0 - 5 < v <= v0:       # the claw's tip before it went through, and as it ran out
                    if abs(d) < 0.8:
                        im.px[i] = mix(im.px[i], hi, 0.7)
                    elif abs(d) < 1.6:
                        im.px[i] = mix(im.px[i], (0, 0, 0), 0.4)
    return im


def make(out):
    import look25_after as LA
    for k, m in (("a", lying()), ("b", leaning()), ("c", strip()), ("d", scrap()), ("e", struck())):
        out[f"models/ajfire{k}.obj"] = m.obj()
    out["models/ajfirenew.png"] = skin(out, ajarmap.bolt_face(W)).png()
    out["models/ajfireold.png"] = skin(out, LA.aged_bolt(W), torn=((150, 84, 44), (84, 46, 28))).png()
    leaf = skin(out, ajarmap.bolt_face(W), claws=False)      # (a model is drawn darker than the wall it stands for)
    leaf.px = [[min(255, int(c * 1.28)) for c in p[:3]] + [255] for p in leaf.px]
    out["models/ajfireleaf.png"] = leaf.png()
    im = Img(4, 4, (90, 92, 98))              # (the frames' sprites: never seen, the models are drawn for them)
    for f in "ABCDE":
        out[f"sprites/AJ7F{f}0.png"] = im.png()
