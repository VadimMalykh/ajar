"""The room on its side (PLAN.md, "The room on its side"; the side lab, map SIDE: tools/map_side.py): a place built a
second time, turned a quarter about the x axis, from its own description.

    import onside
    src = Map()                         # the upright place, built on its own: its rooms and what is seen through
    ...                                 # its frames, joined as if no portal were there (map_side.composite)
    turn = onside.Turn(y0=384, dx=1024, dy=0)
    info = onside.turned(m, src, turn, control=(4096, 0), tags=3000)

puts into the Map `m`, as a chunk (an island, as tools/lefthand.py's copy), the place turned:

    (x, y, z) upright  ->  (x + dx, z + dy, y0 - y + dz)

so that a wall facing north at y = y0 is the floor at dz, the wall of the way in (facing north at a lower y) the
ceiling, the floor a wall facing north (y = dy), the ceiling a wall facing south. Walls facing east or west stay
walls, their pictures turned a quarter in their own plane.

How. Every sector of `src` must be an axis-aligned rectangle (asserted): it is a box of empty space, its rectangle
from its floor to its ceiling. Turned, a box is again a box. The turned boxes are cut on one grid (every x and every
new y their edges have); in each cell of the grid the turned boxes that cover it are a set of z' intervals (touching
ones joined: across the upright line between two sectors there is nothing). A cell with any is a sector from the
lowest interval's floor to the highest's ceiling; each gap between two intervals is a solid 3D floor
(Sector_Set3dFloor, type 1, flags 1 + 16 or 32: no light effects, the side from the line's own upper or lower).

Pictures. Nothing is laid from the upright textures by rule: every face of the turned copy gets a picture baked for it
(bake(), at build time, from the pictures the build made: tools/gfx_side.py calls it last), texel by texel, by asking
what the upright place shows at the matching point (Look: Doom's own rules for flats, the three parts of a wall and
their pegging, the offsets). So a face of the copy shows exactly what the upright face shows there, whatever the
textures, offsets and pegging were upright, and wherever the copy's cells cut it. The pictures:
  - a plane (a floor, a ceiling, a 3D floor's top or underside): one picture for all the cells whose face lies at one
    height and faces one way, as large as their bounding box, laid by panning (u = x + xpan, v = -y + ypan, GZDoom's
    flats); a hole's floor (`hole`) has one of its own, so that its closed picture can be laid the same way
  - a line's side: one picture for its whole height (the cell's floor to its ceiling), its top at the cell's ceiling;
    on a two-sided line the upper and the lower both show it (upper unpegged, lower unpegged: both laid from the
    front ceiling), and a neighbour's 3D floor's side shows it too through the flag 16 (upper texture) with the side's
    middle y offset moved to the slab's top (GZDoom lays a 3D floor's side from the slab's top, hw_walls.cpp
    BuildFFBlock); a second neighbour slab in the same side goes through flag 32 (lower texture), whose picture is
    baked a second time with its top moved by the difference of the two slabs' tops.
Textures are named AJSD0000 on (textures/, used both as walls and as flats). Light: each cell takes the light of the
upright sectors it is made of, which must be the same (asserted: a cell of two lights would need a light 3D floor).

What is not turned here: things (onside.zs and map_side.py place turned ones by Turn.p), slopes, 3D floors upright,
line portals (the place is given joined: map_side.composite), a sector that is not a rectangle (Entryway's hall is not
all rectangles: tools/onside_slope.py turns any place about x, its slanting walls sloped planes).
"""
import bisect
import contextlib
import math
import struct
import zlib

JOBS = []           # (name, kind, data): what bake() draws
_counts = {}        # the next number of each prefix
_prefix = ["AJSD"]  # the prefix of the names made now (names())
TEXS = set()        # every name made


def _name():
    p = _prefix[0]
    n = "%s%04d" % (p, _counts.get(p, 0))
    _counts[p] = _counts.get(p, 0) + 1
    TEXS.add(n)
    return n


@contextlib.contextmanager
def names(prefix):
    """The pictures of the copies made inside this block are named <prefix>0000 on (a 4-letter prefix), counted on
    their own: MAP22's room on its side (tools/side22.py, AJSV) is made before the side lab's maps, whose AJSD numbers
    stay as they were."""
    was = _prefix[0]
    _prefix[0] = prefix
    try:
        yield
    finally:
        _prefix[0] = was


class Turn:
    """A quarter turn, then a shift, then (with k != 1) the stretch that keeps the picture under Doom's pixel ratio.

    T-space (the step-1 copy): p_T = R p + t, R a rigid quarter turn (a signed permutation, det 1). The copy built in
    the map is T' = A(p_T): each axis i of T-space scaled about the anchor c (the image of the U point `pivot`) by
    f_i = s_j / s_i, j the U axis that becomes axis i, s = (1, 1, k). With k = 1.2 (Doom's) this is S^-1 R S: the
    engine draws the world as S (x, y, z) = (x, y, 1.2 z), so a copy built as S^-1 R S U is drawn as R (S U), the
    upright place as drawn, turned rigidly (PLAN.md, "The side lab, step 2"). Pictures are baked in T-space, a texel a
    unit as upright, and laid in T' with the scale 1 / f_i along each axis.

    Turn(y0, dx, dy, dz=0, k=1.0): the turn of step 1, about the x axis, (x, y, z) -> (x + dx, z + dy, y0 - y + dz):
    U's wall facing south at y = y0 the floor at dz; U's floor (z 0) the wall at y = dy. With `axis="y"`: the roll about
    the y axis (the axis of his walk north), (x, y, z) -> (z + dx, y + dy, x0 - x + dz) with x0 = y0: U's wall facing
    west at x = x0 (a room's east wall) is the floor at dz, U's floor the wall at x = dx facing east (k stretches U's
    height, now T's x, by k and U's width, now T's height, by 1 / k).
    """

    @classmethod
    def general(cls, R, b, k=1.0, like=None):
        """Any quarter or half turn R (a signed permutation, det 1) with the stretch k, as the map p -> F R p + b (F the
        stretch along each axis of the copy, by which U axis it comes from). `like`: a Turn whose T-space and stretch
        this one shares (its pivot c and f), so that several parts can be built into one copy (turned(more=)); the
        side lab's floor frame (map SIDE2): the move through it, P, beside T's own turn."""
        self = cls.__new__(cls)
        self.y0 = self.dx = self.dy = self.dz = None
        self.k, self.axis, self.R = k, "general", tuple(tuple(r) for r in R)
        s = (1.0, 1.0, float(k))
        self.f = tuple(s[next(j for j in range(3) if self.R[i][j])] / s[i] for i in range(3))
        if like is not None:
            assert all(abs(a - b2) < 1e-12 for a, b2 in zip(self.f, like.f)), (self.f, like.f)
            self.c = like.c
        else:
            self.c = (0.0, 0.0, 0.0)
        self.t = tuple(self.c[i] + (b[i] - self.c[i]) / self.f[i] for i in range(3))
        return self

    def __init__(self, y0, dx, dy, dz=0, k=1.0, axis="x"):
        self.y0, self.dx, self.dy, self.dz, self.k, self.axis = y0, dx, dy, dz, k, axis
        if axis == "x":
            self.R = ((1, 0, 0), (0, 0, 1), (0, -1, 0))
            self.t = (dx, dy, y0 + dz)
            pivot = (0, y0, 0)
        elif axis == "y":
            self.R = ((0, 0, 1), (0, 1, 0), (-1, 0, 0))
            self.t = (dx, dy, y0 + dz)
            pivot = (y0, 0, 0)
        else:
            raise ValueError(axis)
        s = (1.0, 1.0, float(k))
        self.f = tuple(s[next(j for j in range(3) if self.R[i][j])] / s[i] for i in range(3))
        self.c = self.pT(pivot)

    # T-space (rigid)
    def pT(self, p):
        R, t = self.R, self.t
        return tuple(sum(R[i][j] * p[j] for j in range(3)) + t[i] for i in range(3))

    def backT(self, q):
        R, t = self.R, self.t
        d = [q[i] - t[i] for i in range(3)]
        return tuple(sum(R[i][j] * d[i] for i in range(3)) for j in range(3))

    # T-space <-> T' (the stretch), one axis at a time
    def A(self, i, v):
        return self.c[i] + self.f[i] * (v - self.c[i])

    def Ainv(self, i, v):
        return self.c[i] + (v - self.c[i]) / self.f[i]

    def p(self, x, y, z):
        q = self.pT((x, y, z))
        return tuple(self.A(i, q[i]) for i in range(3))

    def back(self, x, y, z):
        return self.backT(tuple(self.Ainv(i, v) for i, v in enumerate((x, y, z))))

    def n(self, nx, ny, nz):
        R = self.R
        return tuple(sum(R[i][j] * (nx, ny, nz)[j] for j in range(3)) for i in range(3))

    def nback(self, nx, ny, nz):
        R = self.R
        return tuple(sum(R[i][j] * (nx, ny, nz)[i] for i in range(3)) for j in range(3))

    def stretched(self):
        return any(abs(f - 1) > 1e-12 for f in self.f)

    def flat_scale(self, d, part, pan):
        """Sector fields for a plane laid in T' whose T-space panning is `pan` (xpan, ypan)."""
        if not self.stretched():
            d["xpanning" + part], d["ypanning" + part] = float(pan[0]), float(pan[1])
            return
        fx, fy = self.f[0], self.f[1]
        cx, cy = self.c[0], self.c[1]
        d["xpanning" + part] = cx * (fx - 1) + fx * pan[0]
        d["ypanning" + part] = cy * (1 - fy) + fy * pan[1]
        d["xscale" + part] = 1 / fx
        d["yscale" + part] = 1 / fy

    def side_scale(self, sd, along):
        """Sidedef fields for a line along T-space axis `along` (0 x, 1 y): its pictures' texels a T-space unit."""
        if not self.stretched():
            return sd
        for part in ("top", "mid", "bottom"):
            sd["scalex_" + part] = 1 / self.f[along]
            sd["scaley_" + part] = 1 / self.f[2]
        return sd


def _bbox(poly):
    xs, ys = [p[0] for p in poly], [p[1] for p in poly]
    return min(xs), min(ys), max(xs), max(ys)


def _rect_of(poly, what):
    x1, y1, x2, y2 = _bbox(poly)
    corners = {(x1, y1), (x1, y2), (x2, y1), (x2, y2)}
    if not corners <= set(map(tuple, poly)) or any(p[0] not in (x1, x2) and p[1] not in (y1, y2) for p in poly):
        raise SystemExit(f"onside: {what} is not an axis-aligned rectangle: {poly}")
    return x1, y1, x2, y2


class Look:
    """What the upright place `src` (a udmf.Map) shows at a point of one of its faces, by Doom's rules: sample(p, n)
    with p on a face and n the face's normal into the empty side; returns (texture, u, v) or None (no face there)."""

    def __init__(self, src):
        self.verts, self.lines, self.sides, self.secs, _ = src.parts()
        self.rects = [_rect_of(p, f"sector {i}") for i, p in enumerate(src.polys)]
        self.xs = sorted({r[0] for r in self.rects} | {r[2] for r in self.rects})
        self.ys = sorted({r[1] for r in self.rects} | {r[3] for r in self.rects})
        self.zs = sorted({s["heightfloor"] for s in self.secs} | {s["heightceiling"] for s in self.secs})
        self.vl, self.hl = {}, {}
        for i, ld in enumerate(self.lines):
            a, b = self.verts[ld["v1"]], self.verts[ld["v2"]]
            if a[0] == b[0]:
                self.vl.setdefault(float(a[0]), []).append((min(a[1], b[1]), max(a[1], b[1]), i))
            elif a[1] == b[1]:
                self.hl.setdefault(float(a[1]), []).append((min(a[0], b[0]), max(a[0], b[0]), i))
            else:
                raise SystemExit(f"onside: a slanting line {a}-{b}")
        self.memo = {}
        self.sizes = None           # texture name -> (w, h): set by bake

    def sector_at(self, x, y):
        for i, (x1, y1, x2, y2) in enumerate(self.rects):
            if x1 < x < x2 and y1 < y < y2:
                return i
        return None

    def surface(self, p, n):
        """The face at p facing n, as a rule for (u, v): ("flat", tex, xpan, ypan) or ("wall", tex, sx, sy, ux, uy, u0,
        vref, v0) with u = ((p - (sx, sy)) . (ux, uy)) + u0 and v = vref - z + v0. Memoised by the upright grid cell."""
        key = (bisect.bisect_left(self.xs, p[0]), bisect.bisect_right(self.xs, p[0]),
               bisect.bisect_left(self.ys, p[1]), bisect.bisect_right(self.ys, p[1]),
               bisect.bisect_left(self.zs, p[2]), bisect.bisect_right(self.zs, p[2]), n)
        if key not in self.memo:
            self.memo[key] = self._surface(p, n)
        return self.memo[key]

    def _surface(self, p, n):
        x, y, z = p
        if n[0] == 0 and n[1] == 0:
            s = self.sector_at(x, y)
            if s is None:
                return None
            sec = self.secs[s]
            part = "floor" if n[2] > 0 else "ceiling"
            if abs(sec["height" + part] - z) > 0.01:
                return None
            return ("flat", sec["texture" + part], sec.get("xpanning" + part, 0.0), sec.get("ypanning" + part, 0.0))
        q = (x + n[0] * 0.5, y + n[1] * 0.5)
        s = self.sector_at(*q)
        if s is None:
            return None
        sec = self.secs[s]
        if not sec["heightfloor"] < z < sec["heightceiling"]:
            return None
        if n[0]:
            cand = [(lo, hi, i) for lo, hi, i in self.vl.get(float(x), ()) if lo <= y <= hi]
        else:
            cand = [(lo, hi, i) for lo, hi, i in self.hl.get(float(y), ()) if lo <= x <= hi]
        for _, _, i in cand:
            ld = self.lines[i]
            for k in ("sidefront", "sideback"):
                if k in ld and self.sides[ld[k]]["sector"] == s:
                    return self._wall(ld, k, s, z)
        return None

    def _wall(self, ld, k, s, z):
        sd = self.sides[ld[k]]
        a, b = self.verts[ld["v1"]], self.verts[ld["v2"]]
        if k == "sideback":
            a, b = b, a
        length = math.hypot(b[0] - a[0], b[1] - a[1])
        ux, uy = (b[0] - a[0]) / length, (b[1] - a[1]) / length
        sec = self.secs[s]
        other = None
        ok = "sideback" if k == "sidefront" else "sidefront"
        if ok in ld:
            other = self.secs[self.sides[ld[ok]]["sector"]]
        if other is None:
            part = "mid"
        elif z < other["heightfloor"]:
            part = "bottom"
        elif z > other["heightceiling"]:
            part = "top"
        else:
            part = "mid"
        tex = sd.get({"mid": "texturemiddle", "top": "texturetop", "bottom": "texturebottom"}[part], "-")
        if tex in ("-", ""):
            return None
        th = self.sizes[tex][1] if self.sizes else 0
        sy = sd.get("scaley_" + part, 1.0)
        if part == "mid":
            if other is None:
                vref = sec["heightfloor"] + th / sy if ld.get("dontpegbottom") else sec["heightceiling"]
            else:
                lo_c = min(sec["heightceiling"], other["heightceiling"])
                hi_f = max(sec["heightfloor"], other["heightfloor"])
                vref = hi_f + th / sy if ld.get("dontpegbottom") else lo_c
        elif part == "top":
            vref = sec["heightceiling"] if ld.get("dontpegtop") else other["heightceiling"] + th / sy
        else:
            vref = sec["heightceiling"] if ld.get("dontpegbottom") else other["heightfloor"]
        u0 = sd.get("offsetx", 0.0) + sd.get("offsetx_" + part, 0.0)
        v0 = sd.get("offsety", 0.0) + sd.get("offsety_" + part, 0.0)
        return ("wall", tex, a[0], a[1], ux, uy, u0, vref, v0, sd.get("scalex_" + part, 1.0), sy)

    def sample(self, p, n):
        f = self.surface(p, n)
        if f is None:
            return None
        if f[0] == "flat":
            return f[1], p[0] + f[2], -p[1] + f[3]
        _, tex, sx, sy, ux, uy, u0, vref, v0, kx, ky = f
        return tex, ((p[0] - sx) * ux + (p[1] - sy) * uy) * kx + u0, (vref - p[2]) * ky + v0


def _segments(spans):
    """(lo, hi, light) spans of one cell, touching ones of one light joined: the open space bottom to top, by light."""
    out = []
    for lo, hi, light in sorted(spans):
        if out and lo <= out[-1][1] + 1e-9 and out[-1][2] == light:
            out[-1][1] = max(out[-1][1], hi)
        else:
            out.append([lo, hi, light])
    return [tuple(sg) for sg in out]


def _light_below(c, z):
    """The light of the open space of cell c just below height z (a slab's bottom or a light's boundary)."""
    return max((sg for sg in c["segs"] if sg[1] <= z + 1e-9), key=lambda sg: sg[1])[2]


def _merge(ivs):
    ivs = sorted(ivs)
    out = []
    for lo, hi in ivs:
        if out and lo <= out[-1][1] + 1e-9:
            out[-1][1] = max(out[-1][1], hi)
        else:
            out.append([lo, hi])
    return [tuple(iv) for iv in out]


def turned(dest, src, turn, *, control, tags, name="T", hole=None, closed=None, lid=None, leaves=(), mirror=False,
           more=(), tagged=()):
    """Puts `src` turned by `turn` into `dest` (a chunk); control sectors for the 3D floors at `control` (x, y) and on
    east, 96 apart; sector tags from `tags` on. `hole`: (x1, y1, x2, y2) in the copy, a floor frame's mouth: its cells
    are tagged (info["hole_tag"]) and their floor gets a picture of its own; `closed`: (a Map of the place with that
    frame shut, the height of its shut face in the copy): a second picture of the hole's floor, shut. `lid`: (x1, y1, x2, y2, z)
    in the copy, where the leaf of a door hung in that floor frame lies flush (as large as the leaf's sprite): its cells
    are tagged too (info["lid_tag"]), and beside its own picture (info["lid_tex"]) it gets one with each of `leaves`
    lying on it ((colour, sprite lump) pairs: info["lid_leaves"], colour to picture; `mirror` the sprite's columns
    right to left). (A flat sprite cannot be the lid: GZDoom drew it as one row of the leaf smeared along it, in all of
    five ways tried; PLAN.md, "The side lab, step 1".) `more`: further (src, turn) parts built into the same copy, each
    turn made by Turn.general(like=turn) (the same T-space and stretch); no cell may hold space of two parts (asserted),
    and each face is baked from its own part (SIDE2's floor frame: T and, behind the frame in T's wall, U as the move
    through it has it). `tagged`: rectangles in the copy whose cells get a tag each (info["tagged"], in order: the lobby's
    rail, tools/onside_lobby.py, a 3D floor put into them). Returns info."""
    look = Look(src)
    parts = [(look, turn)] + [(Look(m2[0]), m2[1]) for m2 in more]
    # a part's stamps: (sprite lump, x1, x2, z1, z2, y, mirror): a picture lying flat on the source's wall plane y over
    # x1..x2, z1..z2 (a leaf hung flat against a wall, which the source does not hold), drawn into that part's flats
    stamps = [()] + [tuple(m2[2]) if len(m2) > 2 else () for m2 in more]
    for _, t2 in parts[1:]:
        assert t2.c == turn.c and t2.f == turn.f, f"onside {name}: a part not made like the copy's turn"
    boxes = []
    for pi, (lk, tn) in enumerate(parts):
        for i, r in enumerate(lk.rects):
            sec = lk.secs[i]
            x1, y1, x2, y2 = r
            a = tn.pT((x1, y1, sec["heightfloor"]))
            b = tn.pT((x2, y2, sec["heightceiling"]))
            boxes.append((min(a[0], b[0]), max(a[0], b[0]), min(a[1], b[1]), max(a[1], b[1]), min(a[2], b[2]),
                          max(a[2], b[2]), sec["lightlevel"], pi))
    cuts = [r for r in (hole, lid) if r] + list(tagged)
    xs = sorted({b[0] for b in boxes} | {b[1] for b in boxes} | {v for r in cuts for v in (r[0], r[2])})
    ys = sorted({b[2] for b in boxes} | {b[3] for b in boxes} | {v for r in cuts for v in (r[1], r[3])})
    cells = {}
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            cx1, cx2, cy1, cy2 = xs[i], xs[i + 1], ys[j], ys[j + 1]
            cov = [b for b in boxes if b[0] <= cx1 and cx2 <= b[1] and b[2] <= cy1 and cy2 <= b[3] and b[5] > b[4]]
            if not cov:
                continue
            if len({b[7] for b in cov}) > 1:
                raise SystemExit(f"onside {name}: the cell {(cx1, cy1, cx2, cy2)} holds space of two parts")
            ivs = _merge([(b[4], b[5]) for b in cov])
            segs = _segments([(b[4], b[5], b[6]) for b in cov])
            def inside(r):
                return bool(r) and r[0] <= cx1 and cx2 <= r[2] and r[1] <= cy1 and cy2 <= r[3]
            kind = "hole" if inside(hole) else "lid" if inside(lid) else ""
            cells[(i, j)] = dict(rect=(cx1, cy1, cx2, cy2), ivs=ivs, segs=segs, light=segs[-1][2], hole=kind,
                                 mixed=len({sg[2] for sg in segs}) > 1, part=cov[0][7])
    # --- the planes, by height and facing (and the hole's floor apart) ---------------------------------------------
    planes = {}

    def plane(z, up, rect, kind="", part=0):
        g = planes.setdefault((z, up, kind, part), dict(rects=[]))
        g["rects"].append(rect)
        return (z, up, kind, part)

    for c in cells.values():
        ivs = c["ivs"]
        # (the lid lies on the face up at its height in its cells: the floor, or a slab's top)
        islid = c["hole"] == "lid"
        pc = c["part"]
        c["floor"] = plane(ivs[0][0], 1, c["rect"], "lid" if islid and ivs[0][0] == lid[4] else
                           "" if islid else c["hole"], pc)
        c["ceil"] = plane(ivs[-1][1], -1, c["rect"], "", pc)
        c["gaps"] = []
        for n, ((alo, ahi), (blo, bhi)) in enumerate(zip(ivs, ivs[1:])):
            kind = "lid" if islid and blo == lid[4] else ""
            c["gaps"].append(dict(lo=ahi, hi=blo, top=plane(blo, 1, c["rect"], kind, pc),
                                  bottom=plane(ahi, -1, c["rect"], "", pc)))
        for k, g in enumerate(c["gaps"]):
            g["slot"] = 16 if k == len(c["gaps"]) - 1 else 32
    for key, g in planes.items():
        bx1 = min(r[0] for r in g["rects"]); by1 = min(r[1] for r in g["rects"])
        bx2 = max(r[2] for r in g["rects"]); by2 = max(r[3] for r in g["rects"])
        w, h = int(bx2 - bx1), int(by2 - by1)
        g["name"] = _name()
        g["pan"] = ((-bx1) % w, by2 % h)
        lk, tn = parts[key[3]]
        JOBS.append((g["name"], "flat", dict(look=lk, turn=tn, box=(bx1, by1, bx2, by2), z=key[0], up=key[1],
                                              rects=g["rects"], stamps=stamps[key[3]])))
    AX, AY, AZ = (lambda v: turn.A(0, v)), (lambda v: turn.A(1, v)), (lambda v: turn.A(2, v))
    info = dict(name=name, cells=len(cells), planes=len(planes))
    if hole:
        hk = [k for k in planes if k[2] == "hole"]
        assert len(hk) == 1, f"onside {name}: the hole's floor is not one plane: {hk}"
        g = planes[hk[0]]
        info.update(hole_open=AZ(hk[0][0]), hole_open_tex=g["name"])
        if closed:
            csrc, cz = closed
            cname = _name()
            bx1 = min(r[0] for r in g["rects"]); by1 = min(r[1] for r in g["rects"])
            bx2 = max(r[2] for r in g["rects"]); by2 = max(r[3] for r in g["rects"])
            JOBS.append((cname, "flat", dict(look=Look(csrc), turn=turn, box=(bx1, by1, bx2, by2), z=cz, up=1,
                                             rects=g["rects"])))
            info.update(hole_closed=AZ(cz), hole_closed_tex=cname)
    if lid:
        lk = [k for k in planes if k[2] == "lid"]
        assert len(lk) == 1, f"onside {name}: the lid's floor is not one plane: {lk}"
        g = planes[lk[0]]
        # on a slab's top the picture is its control sector's ceiling's (the control sector tagged), else the cells' floor
        info.update(lid_tex=g["name"], lid_leaves={}, lid_on="floor" if any(c["floor"] == lk[0] for c in cells.values())
                    else "ceiling")
        lb = lid[:4]
        for colour, lump in leaves:
            nm = _name()
            JOBS.append((nm, "flat", dict(look=look, turn=turn, box=lb, z=lk[0][0], up=1, over=(lump, mirror))))
            info["lid_leaves"][colour] = nm
    # --- the 3D floors: one control sector for each slab and its two faces ---------------------------------------
    # Light: a cell is one sector, lit by its top span's light; each slab lights what is under it with its control
    # sector's light (the span just below it) and, inside an interval, each boundary where the light changes is a
    # non-solid 3D floor (invisible) that does the same (GZDoom's light list: the area below a 3D floor takes its
    # control sector's light unless flag 1). A cell of one light keeps flag 1 on its slabs (as in step 1).
    controls, tag = {}, [tags]
    for c in cells.values():
        c["tags"] = []
        for g in c["gaps"]:
            lit = _light_below(c, g["lo"]) if c["mixed"] else c["light"]
            key = (g["lo"], g["hi"], g["slot"], lit, g["top"], g["bottom"], c["mixed"])
            if key not in controls:
                controls[key] = tag[0]
                tag[0] += 1
            c["tags"].append(controls[key])
        for a, b in zip(c["segs"], c["segs"][1:]):
            if abs(a[1] - b[0]) < 1e-9:             # touching spans of two lights
                key = ("light", a[1], a[2])
                if key not in controls:
                    controls[key] = tag[0]
                    tag[0] += 1
                c["tags"].append(controls[key])
    if hole:
        info["hole_tag"] = tag[0]
        tag[0] += 1
    if lid:
        info["lid_tag"] = tag[0]
        tag[0] += 1
    info["tagged"] = []
    for _ in tagged:
        info["tagged"].append(tag[0])
        tag[0] += 1
    info["controls"] = len(controls)
    # --- the records ---------------------------------------------------------------------------------------------
    verts, vidx, lines, sides, sectors = [], {}, [], [], []

    def vi(p, mapped=True):
        p = (float(AX(p[0]) if mapped else p[0]), float(AY(p[1]) if mapped else p[1]))
        if p not in vidx:
            vidx[p] = len(verts)
            verts.append(p)
        return vidx[p]

    sec_of = {}
    for k, c in sorted(cells.items()):
        g_f, g_c = planes[c["floor"]], planes[c["ceil"]]
        d = dict(heightfloor=AZ(c["ivs"][0][0]), heightceiling=AZ(c["ivs"][-1][1]), texturefloor=g_f["name"],
                 textureceiling=g_c["name"], lightlevel=c["light"])
        turn.flat_scale(d, "floor", g_f["pan"])
        turn.flat_scale(d, "ceiling", g_c["pan"])
        ids = list(c["tags"]) + ([info[c["hole"] + "_tag"]] if c["hole"] == "hole" or (c["hole"] == "lid" and
                                                                                       info["lid_on"] == "floor") else [])
        r = c["rect"]
        ids += [t for t, q in zip(info["tagged"], tagged) if q[0] <= r[0] and r[2] <= q[2] and q[1] <= r[1] and r[3] <= q[3]]
        if ids:
            d["id"] = ids[0]
            if len(ids) > 1:
                d["moreids"] = " ".join(str(t) for t in ids[1:])
        sec_of[k] = len(sectors)
        sectors.append(d)
    njobs = [0]

    def column(start, along, normal, top, height, length, k, other_k):
        nm = _name()
        njobs[0] += 1
        # the face: where cell k is open and the other cell (if any) is not (what the copy draws of this picture)
        on = (cells[k]["ivs"], cells[other_k]["ivs"] if other_k is not None else ())
        lk, tn = parts[cells[k]["part"]]
        JOBS.append((nm, "col", dict(look=lk, turn=tn, start=start, along=along, normal=normal, top=top,
                                     height=height, length=length, on=on)))
        return nm

    def side_for(k, other_k, start, along, normal, length):
        """The sidedef of cell k on a line whose other side is cell other_k (or None), its u laid from `start`."""
        c = cells[k]
        lo, hi = c["ivs"][0][0], c["ivs"][-1][1]
        sd = turn.side_scale(dict(sector=sec_of[k]), 0 if along[0] else 1)
        if other_k is None:
            sd["texturemiddle"] = column(start, along, normal, hi, hi - lo, length, k, None)
            return sd
        o = cells[other_k]
        olo, ohi = o["ivs"][0][0], o["ivs"][-1][1]
        # what of the other cell's slabs can be seen from this one: a slab that meets this cell's open space
        seen = [g for g in o["gaps"] if any(min(g["hi"], b) > max(g["lo"], a) + 1e-9 for a, b in c["ivs"])]
        up = [g for g in seen if g["slot"] == 16]
        down = [g for g in seen if g["slot"] == 32]
        if len(up) > 1 or len(down) > 1:
            raise SystemExit(f"onside {name}: a side of cell {c['rect']} sees {len(up)} slabs through its upper and "
                             f"{len(down)} through its lower")
        if not (olo > lo or ohi < hi or seen):
            return sd
        pic = column(start, along, normal, hi, hi - lo, length, k, other_k)
        sd["texturetop"] = sd["texturebottom"] = pic
        if up:
            sd["offsety_mid"] = float(hi - up[0]["hi"])
        if down:
            if up:
                delta = down[0]["hi"] - up[0]["hi"]
                if delta:
                    sd["texturebottom"] = column(start, along, normal, hi + delta, hi - lo, length, k, other_k)
                    sd["offsety_bottom"] = float(delta)
            else:
                sd["offsety_mid"] = float(hi - down[0]["hi"])
        return sd

    nx, ny = len(xs), len(ys)
    for i in range(nx):                     # lines along y at x = xs[i]: west cell (i-1, j), east cell (i, j)
        for j in range(ny - 1):
            w, e = (i - 1, j) if (i - 1, j) in cells else None, (i, j) if (i, j) in cells else None
            if not (w or e):
                continue
            a, b = (xs[i], ys[j]), (xs[i], ys[j + 1])
            L = ys[j + 1] - ys[j]
            if e:                           # v1 a (south), v2 b (north): the front faces east
                ld = dict(v1=vi(a), v2=vi(b))
                sides.append(side_for(e, w, a, (0, 1), (1, 0, 0), L)); ld["sidefront"] = len(sides) - 1
                if w:
                    sides.append(side_for(w, e, b, (0, -1), (-1, 0, 0), L)); ld["sideback"] = len(sides) - 1
            else:
                ld = dict(v1=vi(b), v2=vi(a))
                sides.append(side_for(w, None, b, (0, -1), (-1, 0, 0), L)); ld["sidefront"] = len(sides) - 1
            lines.append(ld)
    for j in range(ny):                     # lines along x at y = ys[j]: south cell (i, j-1), north cell (i, j)
        for i in range(nx - 1):
            s, n = (i, j - 1) if (i, j - 1) in cells else None, (i, j) if (i, j) in cells else None
            if not (s or n):
                continue
            a, b = (xs[i], ys[j]), (xs[i + 1], ys[j])
            L = xs[i + 1] - xs[i]
            if s:                           # v1 a (west), v2 b (east): the front faces south
                ld = dict(v1=vi(a), v2=vi(b))
                sides.append(side_for(s, n, a, (1, 0), (0, -1, 0), L)); ld["sidefront"] = len(sides) - 1
                if n:
                    sides.append(side_for(n, s, b, (-1, 0), (0, 1, 0), L)); ld["sideback"] = len(sides) - 1
            else:
                ld = dict(v1=vi(b), v2=vi(a))
                sides.append(side_for(n, None, b, (-1, 0), (0, 1, 0), L)); ld["sidefront"] = len(sides) - 1
            lines.append(ld)
    for ld in lines:
        if "sideback" in ld:
            ld.update(twosided=True, dontpegtop=True, dontpegbottom=True)
        else:
            ld["blocking"] = True
    # the control sectors
    cx, cy = control
    for k, (key, t) in enumerate(sorted(controls.items(), key=lambda kv: kv[1])):
        x1, y1 = cx + 96 * k, cy
        sq = [(x1, y1), (x1, y1 + 64), (x1 + 64, y1 + 64), (x1 + 64, y1)]
        if key[0] == "light":
            _, z, light = key
            sectors.append(dict(heightfloor=AZ(z) - 0.01, heightceiling=AZ(z), texturefloor="AJTRIMF",
                                textureceiling="AJTRIMF", lightlevel=light))
            si = len(sectors) - 1
            for p, q in zip(sq, sq[1:] + sq[:1]):
                sides.append(dict(sector=si, texturemiddle="AJTRIM"))
                ld = dict(v1=vi(p, False), v2=vi(q, False), sidefront=len(sides) - 1, blocking=True, dontdraw=True)
                if p == sq[0]:
                    ld.update(special=160, arg0=t, arg1=3, arg2=0, arg3=0)      # non-solid, light effects, invisible
                lines.append(ld)
            info["lights"] = info.get("lights", 0) + 1
            continue
        lo, hi, slot, light, top, bottom, mixed = key
        gt, gb = planes[top], planes[bottom]
        sectors.append(dict(heightfloor=AZ(lo), heightceiling=AZ(hi), texturefloor=gb["name"], textureceiling=gt["name"],
                            lightlevel=light))
        turn.flat_scale(sectors[-1], "floor", gb["pan"])
        turn.flat_scale(sectors[-1], "ceiling", gt["pan"])
        if top[2] == "lid":
            sectors[-1]["id"] = info["lid_tag"]
        si = len(sectors) - 1
        for p, q in zip(sq, sq[1:] + sq[:1]):        # clockwise: the front (right) faces in
            sides.append(dict(sector=si, texturemiddle="AJTRIM"))
            ld = dict(v1=vi(p, False), v2=vi(q, False), sidefront=len(sides) - 1, blocking=True, dontdraw=True)
            if p == sq[0]:
                ld.update(special=160, arg0=t, arg1=1, arg2=(0 if mixed else 1) + slot, arg3=255)
            lines.append(ld)
    dest.chunks.append((verts, lines, sides, sectors, []))
    info.update(sides=njobs[0], box=(AX(xs[0]), AY(ys[0]), AX(xs[-1]), AY(ys[-1])), xcuts=[AX(x) for x in xs],
                ycuts=[AY(y) for y in ys],
                zrange=(AZ(min(c["ivs"][0][0] for c in cells.values())), AZ(max(c["ivs"][-1][1] for c in cells.values()))))
    return info


# --- baking --------------------------------------------------------------------------------------------------------
def _png(w, h, rows):
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data))
    raw = b"".join(b"\0" + bytes(r) for r in rows)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 6)) + chunk(b"IEND", b""))


MISSING = (255, 0, 255, 255)     # a texel the upright place shows nothing at (never seen if the copy is right)
EDGE = 2                         # a face's texels the upright place shows nothing at, filled from the face this deep
STATS = dict(pictures=0, off=0, edge=0, holes=0, empty=0)


def finish(w, h, cols, face):
    """The picture's texels (row by row, RGBA or None where the upright place shows nothing) made ready to lay:
    `face[i]` says whether texel i lies on a face the copy draws (None: all do). Texels off the faces (a plane's
    picture is its rectangle, a wall's spans the whole cell; the rest is never drawn) take the colour of the nearest
    texel of a face, so that the engine's filtering and mipmaps never pull a foreign colour into a face's edge (step 2:
    the magenta hairlines at the joints). A texel on a face with nothing upright there is taken from its neighbours
    within EDGE texels; deeper it stays MISSING, a fault of the copy that must stay seen. Counts in STATS."""
    from collections import deque
    n = w * h
    out = list(cols)
    dist = [-1] * n
    q = deque()
    for i in range(n):
        if cols[i] is not None:
            dist[i] = 0
            q.append(i)
    while q:
        i = q.popleft()
        d, c, x = dist[i] + 1, out[i], i % w
        for j in (i - 1 if x > 0 else -1, i + 1 if x < w - 1 else -1, i - w, i + w):
            if 0 <= j < n and dist[j] < 0:
                dist[j] = d
                out[j] = c
                q.append(j)
    STATS["pictures"] += 1
    if not q and face is not None and not any(face):
        STATS["empty"] += 1
    for i in range(n):
        if cols[i] is not None:
            continue
        if face is not None and not face[i]:
            STATS["off"] += 1
            if dist[i] < 0:
                out[i] = (0, 0, 0, 0)       # a picture with no face at all (a wall 0 high): never drawn, as before
        elif 0 < dist[i] <= EDGE:
            STATS["edge"] += 1
        else:
            STATS["holes"] += 1
            out[i] = MISSING
    return out


def in_rects(rects, x, y):
    return any(r[0] <= x <= r[2] and r[1] <= y <= r[3] for r in rects)


def in_ivs(ivs, z):
    return any(lo < z < hi for lo, hi in ivs)


def bake(out):
    """Draws every picture JOBS asks for into `out` (gfx.make_all's dict: the upright pictures are read from it)."""
    import gfx
    pics = {}
    STATS.update(pictures=0, off=0, edge=0, holes=0, empty=0)

    def pic(name):
        if name not in pics:
            data = out.get(f"textures/{name}.png") or out.get(f"flats/{name}.png")
            if data is None:
                raise SystemExit(f"onside: {name} is not made by the build and cannot be baked (a Doom texture?)")
            im = gfx.unpng(data)
            pics[name] = (im.w, im.h, [tuple(p) for p in im.px])
        return pics[name]

    class Sizes(dict):
        def __missing__(self, name):
            w, h, _ = pic(name)
            return (w, h)
    sizes = Sizes()
    for name, kind, d in JOBS:
        look, turn = d["look"], d["turn"]
        look.sizes = sizes
        if kind == "flat":
            bx1, by1, bx2, by2 = d["box"]
            w, h = int(bx2 - bx1), int(by2 - by1)
            n = turn.nback(0, 0, d["up"])
            pts = [(bx1 + i + 0.5, by2 - j - 0.5, d["z"]) for j in range(h) for i in range(w)]
            rects = d.get("rects")
            face = None if rects is None else [in_rects(rects, p[0], p[1]) for p in pts]
        else:
            w, h = int(round(d["length"])), int(round(d["height"]))
            n = turn.nback(*d["normal"])
            sx, sy = d["start"]
            ax, ay = d["along"]
            pts = [(sx + ax * (i + 0.5), sy + ay * (i + 0.5), d["top"] - j - 0.5) for j in range(h) for i in range(w)]
            ivs, oivs = d["on"]
            face = [in_ivs(ivs, p[2]) and not any(lo < p[2] < hi for lo, hi in oivs) for p in pts]
        cols = []
        for p in pts:
            s = look.sample(turn.backT(p), n)
            if s is None:
                cols.append(None)
            else:
                tw, th, px = pic(s[0])
                cols.append(px[(int(math.floor(s[2])) % th) * tw + int(math.floor(s[1])) % tw])
        cols = finish(w, h, cols, face)
        rows = [bytearray(b"".join(bytes(c) for c in cols[j * w:(j + 1) * w])) for j in range(h)]
        if d.get("over"):
            lump, mirror = d["over"]
            data = out.get(f"sprites/{lump}.png")
            if data is None:
                raise SystemExit(f"onside: the leaf {lump} is not made by the build")
            im = gfx.unpng(data)
            assert (im.w, im.h) == (w, h), f"onside {name}: the leaf {lump} is {im.w} by {im.h}, the lid {w} by {h}"
            px = [tuple(p) for p in im.px]
            for j in range(h):
                for i in range(w):
                    c = px[j * w + (w - 1 - i if mirror else i)]
                    if len(c) < 4 or c[3] > 0:
                        rows[j][i * 4:i * 4 + 4] = bytes((c[0], c[1], c[2], 255))
        for lump, sx1, sx2, sz1, sz2, sy, smirror in (d.get("stamps") or ()) if kind == "flat" else ():
            data = out.get(f"sprites/{lump}.png")
            if data is None:
                raise SystemExit(f"onside: the stamp {lump} is not made by the build")
            im = gfx.unpng(data)
            spx = [tuple(p) for p in im.px]
            for k, p in enumerate(pts):
                u = turn.backT(p)
                if abs(u[1] - sy) > 2 or not (sx1 <= u[0] < sx2 and sz1 <= u[2] < sz2):
                    continue
                ci = min(im.w - 1, int((u[0] - sx1) * im.w / (sx2 - sx1)))
                if smirror:
                    ci = im.w - 1 - ci
                cj = min(im.h - 1, int((sz2 - u[2]) * im.h / (sz2 - sz1)))
                c = spx[cj * im.w + ci]
                if len(c) < 4 or c[3] > 0:
                    i, j = k % w, k // w
                    rows[j][i * 4:i * 4 + 4] = bytes((c[0], c[1], c[2], 255))
        out[f"textures/{name}.png"] = _png(w, h, rows)
    print(f"onside: {len(JOBS)} pictures baked for the turned copies; texels off the faces filled {STATS['off']}, "
          f"at a face's edge filled {STATS['edge']}, holes left MISSING {STATS['holes']}; pictures with no face "
          f"(walls 0 high, left transparent) {STATS['empty']}")
