"""The wreck of MAP27's fire door 166 (PLAN.md, "MAP27: Doom's part follows its door, the second rough version"; Vadim,
2026-12-22, of the first version's hole with stone rubble: "it looks like there was a wall there, but it wasn't, it was a
door"): the steel leaf torn in pieces, each a body, a slab of the leaf's own face (ajarmap.bolt_face(128), its lowest 96)
bent and torn, as Wavefront models (GZDoom draws them for src/modeldef.txt's two classes, map27.zs AjarFireWreck and
AjarFireWreckOld, the same models in the leaf's rusted skin):
  frame A  the big half, 76 of the leaf's 128, buckled, lying on the floor
  frame B  the other half, 52 wide, leaning on the doorway's jamb
  frame C  the leaf's top strip, torn along its foot, still in its slot under the lintel
  frame D  a scrap
Coordinates below are the game's (x, y, z up) at angle 0; the file has y up and its z the game's -y."""
import math

from gfx import unpng, Img
import ajarmap

W, H, THICK = 128, 96, 5
SKIN = 128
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


def lying():
    """Face up: u along x, v along y; a ridge across it where it was struck, two corners bent up."""
    m = Mesh()
    vs = spread(0, H, 12)

    def at(u, v, w):
        ridge = 9 * max(0, 1 - abs(v - 52 - (u - 90) * 0.35) / 30)
        curl = 12 * max(0, (u - 104) / 24) ** 2 * max(0, (v - 50) / 46) + 9 * max(0, 1 - v / 26) * max(0, (74 - u) / 24)
        return (u - 90, v - H / 2, THICK + 1 + ridge + curl - w)
    m.slab(lambda j: spread(tear(vs[j]), W, 8), vs, at)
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


def skin(out, leaf):
    """The leaf's lowest 96 rows on top, the torn metal's colour under them."""
    src = unpng(out[f"textures/{leaf}.png"])
    im = Img(SKIN, SKIN, (74, 72, 72))
    for y in range(H):
        for x in range(W):
            im.px[y * SKIN + x] = list(src.px[(src.h - H + y) * src.w + x])
    r = [0, 0, 0]
    for x in range(W):
        p = src.px[(src.h - 40) * src.w + x]
        r = [a + b / W for a, b in zip(r, p)]
    im.rect(0, H, SKIN, SKIN, tuple(int(c * 0.55) for c in r))
    return im


def make(out):
    import look25_after as LA
    for k, m in (("a", lying()), ("b", leaning()), ("c", strip()), ("d", scrap())):
        out[f"models/ajfire{k}.obj"] = m.obj()
    out["models/ajfirenew.png"] = skin(out, ajarmap.bolt_face(W)).png()
    out["models/ajfireold.png"] = skin(out, LA.aged_bolt(W)).png()
    im = Img(4, 4, (90, 92, 98))              # (the frames' sprites: never seen, the models are drawn for them)
    for f in "ABCD":
        out[f"sprites/AJ7F{f}0.png"] = im.png()
