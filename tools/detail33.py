"""MAP33's detail pass (2026-11-29, after Vadim's play: "we need much more details here ... it still looks more
like a draft"). The look (tools/power33.py) stays; what this adds is geometry and furniture: ribs, pipes and lamp
niches in the corridors, coffered ceilings, niches in the walls, bays and lifted rooflines in the yards, mounds of
coal, galleries overhead (3D floors), a skyline beyond the coal yard's wall, inlays in the floors, trusses, and a few
decoration sprites. The art is tools/gfx_detail33.py.

THE RULE: NOTHING THAT PLAYS MOVES. No new solid, step or height change on any floor a player or monster stands on
(the one exception: the chimney's plinth ring, nothing within 24 of it); every thing, line special, sector tag and
special as it was; detail goes on the walls (recessed behind the old wall line), overhead, into the floor as flats at
the same height, beyond the walls, and as sprites that are not solid. tools/detail33_compare.py proves it.

AJAR_DETAIL=0 (or AJAR_POWER=0, the plain level) builds the level exactly as before: every hook here then returns
what it was given and adds nothing.

How a place is detailed (the parts' tables: tools/detail33_p1.py, detail33_p2.py, detail33_p3.py):
  PLACES = {name: fn(S, feats) -> feats}   the place's own feats, handed to its area() or natural() call in
                                           tools/map_station.py (the hook line: feats = D.place(name, M, feats)).
                                           S is map_station as built so far. Names: S, coalyard, boiler, ash, pump,
                                           stack (part 1); gallery, workshop, R, yardfloor (part 2); tunnel0,
                                           tunnel1, switchyard, relay, pond, tower, duct (part 3).
  AFTER = [fn(S, X)]                       run once the map is built and before its checks: new sectors beyond the
                                           walls (niches, bays, rims), splits of plain sectors (corridors), 3D floors,
                                           mid-texture lines, decoration things (X is a Ctx).
  DRESS = [fn(S, L, X)]                    run inside power33.apply once every sector is dressed (L: its Look):
                                           faces that need the look (L.faces), and the like.
A feat's change dict may carry notes (d_<name>, never written to the map; udmf.Map.sector) that tell dress() what
to wear; see NOTES below. The vocabulary: corridor() (ribs, a pipe run, lamp niches, a runner), lift() (a strip
along a yard's wall whose sky is higher: the wall drawn up into a roofline, slot YL), bays(), mound() (finer tiers
of coal inside a heap's first), insert_crossings() (for natural(): feats that cross), ngon(); on the Ctx:
recess() (a niche or bay behind a wall, only where free() finds the plan behind it empty), split(), deck() (a 3D
floor), face_on(), sprite(), and X.mids (mid-texture lines, set by power33's line hook, not as line properties).
A new wall or flat slot goes in tools/gfx_detail33.py (SLOTS/FLATS and a painter, for every look).
Every change must keep tools/detail33_compare.py passing (plain.pk3 with AJAR_DETAIL=0 against the detail's).
"""
import math
import os
import random
from fractions import Fraction

ON = os.environ.get("AJAR_DETAIL", "1") != "0" and (os.environ.get("AJAR_POWER") or "mix") != "0"
DECOR_T = 20235            # src/zscript/decor33.zs: AjarDecor33, a sprite, not solid (args[0] its frame)
T3_BASE = 3600             # the 3D floors' tags (each a control sector off the map, beyond x -1000)
CTRL_AT = (-1200, 400)     # where the control sectors go: a row of 64 x 64 squares northwards from here

# NOTES (d_ keys a sector may carry), read by dress():
#   d_floor=(slot, floor)      an inlay: the flat `slot` where the sector's floor is `floor` (else nothing)
#   d_ceil=slot                the ceiling's flat
#   d_upper=(slot, params)     what a lower ceiling (a rib, a beam, a pipe, a duct) shows to the higher one beside it
#   d_walltop=top              the sector's own walls are its room's with the cornice at `top` (a rib in a corridor)
#   d_lift=(top, kind)         a lift strip: the yard's wall drawn up to a sky at `top` (gfx slot YL, kind)
#   d_niche=1                  a niche or recess beyond a wall: the room's own wall over and under its mouth
#   d_wall=(slot, params)      the sector's own walls; d_side=(slot, params) the face of a step up to it
#   d_wallfrom=(x, y)          the sector's own walls are those of the sector at x, y (a bay in a yard's wall)
#   d_face=(slot, params, a, b, out)   a wall piece a-b (seen looking `out`) wears `slot` laid from its left end
#   d_group=group              the power33 group whose look a new sector wears (sectors no place rule dresses)
#   d_t3=name                  under the 3D floor `name` (Ctx.deck): gets its tag as a second id (moreids)
#   d_band=k                   a marker that keeps a hall's cells apart (an edge for a truss line)
#   d_ctrl=name                a 3D floor's control sector


def _mods():
    import detail33_p1
    import detail33_p2
    import detail33_p3
    return (detail33_p1, detail33_p2, detail33_p3)


def place(name, S, feats):
    """The hook for a place's area() or natural() call: its feats with the detail's."""
    if not ON:
        return feats
    feats = list(feats)
    for mod in _mods():
        fn = getattr(mod, "PLACES", {}).get(name)
        if fn:
            feats = fn(S, feats)
    return feats


def after(S):
    """The hook once the map is built, before its checks."""
    if not ON:
        return
    X = Ctx(S)
    for mod in _mods():
        for fn in getattr(mod, "AFTER", ()):
            fn(S, X)
    X.finish()
    S.DETAIL = X
    X.line = (f"    the detail (AJAR_DETAIL): {len(S.m.sectors) - X.n0} sectors more, {len(X.decor)} sprites, "
              f"{len(X.decks)} 3D floors, {X.niches} niches and bays")


# =====================================================================================================================
# geometry helpers
# =====================================================================================================================
def rect(x1, y1, x2, y2):
    return [(x1, y1), (x1, y2), (x2, y2), (x2, y1)]


def _num(v):
    if isinstance(v, Fraction) and v.denominator == 1:
        return int(v)
    return v


def _orient(p, q, r):
    v = (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return (v > 0) - (v < 0)


def _isrect(s):
    return len(s) == 4 and not isinstance(s[0], (tuple, list))


def insert_crossings(feats):
    """natural() takes pieces that lie in each other or touch, never cross: where an edge of one feat crosses an
    edge of another (a lift strip along a wall and the banks heaped against it), put the crossing point into
    both polygons as a corner (exactly: a Fraction where it is not whole). Nothing changes shape."""
    polys = [list(rect(*s)) if _isrect(s) else [tuple(p) for p in s] for s, _ in feats]
    edges = []
    for pi, poly in enumerate(polys):
        for ei in range(len(poly)):
            a, b = poly[ei], poly[(ei + 1) % len(poly)]
            edges.append((pi, ei, a, b))
    cells = {}
    for k, (pi, ei, a, b) in enumerate(edges):
        for cx in range(int(min(a[0], b[0]) // 128), int(max(a[0], b[0]) // 128) + 1):
            for cy in range(int(min(a[1], b[1]) // 128), int(max(a[1], b[1]) // 128) + 1):
                cells.setdefault((cx, cy), []).append(k)
    extra = {}
    seen = set()
    for lst in cells.values():
        for i in range(len(lst)):
            for j in range(i + 1, len(lst)):
                k1, k2 = lst[i], lst[j]
                if (k1, k2) in seen:
                    continue
                seen.add((k1, k2))
                p1, e1, a, b = edges[k1]
                p2, e2, c, d = edges[k2]
                if p1 == p2 or len({a, b, c, d}) < 4:
                    continue
                if _orient(a, b, c) * _orient(a, b, d) < 0 and _orient(c, d, a) * _orient(c, d, b) < 0:
                    dx1, dy1 = b[0] - a[0], b[1] - a[1]
                    dx2, dy2 = d[0] - c[0], d[1] - c[1]
                    den = dx1 * dy2 - dy1 * dx2
                    t = Fraction((c[0] - a[0]) * dy2 - (c[1] - a[1]) * dx2, 1) / den
                    u = Fraction((c[0] - a[0]) * dy1 - (c[1] - a[1]) * dx1, 1) / den
                    x = (_num(Fraction(a[0]) + t * dx1), _num(Fraction(a[1]) + t * dy1))
                    extra.setdefault((p1, e1), []).append((t, x))
                    extra.setdefault((p2, e2), []).append((u, x))
    if not extra:
        return feats
    out = []
    for pi, (s, ch) in enumerate(feats):
        poly = polys[pi]
        new = []
        for ei, p in enumerate(poly):
            new.append(p)
            for t, x in sorted(extra.get((pi, ei), ()), key=lambda q: q[0]):
                if x != new[-1]:
                    new.append(x)
        out.append((new if any((pi, ei) in extra for ei in range(len(poly))) else s, ch))
    return out


def mound(S, seed, tier1, floors, *, inset=(12, 24), least=10):
    """Finer tiers of coal inside a heap's first tier `tier1` (kept exactly): one tier for each of `floors` after
    the first, each an irregular convex polygon inset `inset` (min, max) more than the one before and `least` or
    more inside it. Returns [(polygon, floor)] for the inner tiers (as many as fit)."""
    rng = random.Random(seed * 7919 + 13)
    xs, ys = [p[0] for p in tier1], [p[1] for p in tier1]
    rx, ry = (max(xs) - min(xs)) / 2 / 0.96, (max(ys) - min(ys)) / 2 / 0.96
    out, prev, d = [], tier1, 0.0
    for f in floors[1:]:
        for _ in range(800):
            dd = d + rng.uniform(*inset)
            c = (sum(p[0] for p in prev) / len(prev), sum(p[1] for p in prev) / len(prev))
            rxk = rx - dd * rx / max(rx, ry)
            ryk = ry - dd * ry / max(rx, ry)
            if min(rxk, ryk) < 22:
                return out
            try:
                t = S.blob(rng, c[0] + rng.uniform(-8, 8), c[1] + rng.uniform(-8, 8), rxk, ryk, rng.choice((6, 7, 8)))
            except AssertionError:
                continue
            if S.margin(t, prev) >= least:
                out.append((t, f))
                prev, d = t, dd
                break
        else:
            return out
    return out


def ngon(cx, cy, r, n, turn=0.5):
    return [(round(cx + r * math.cos(2 * math.pi * (i + turn) / n)), round(cy + r * math.sin(2 * math.pi * (i + turn) / n)))
            for i in range(n)]


# =====================================================================================================================
# the after pass's context
# =====================================================================================================================
class Ctx:
    """What the after pass adds: sectors (through S.m), decoration things (appended last, by finish()), 3D floors
    (decks: their control sectors off the map), and the counts."""

    def __init__(self, S):
        self.S = S
        self.m = S.m
        self.n0 = len(S.m.sectors)
        self.decor = []
        self.decks = {}            # name -> (tag, bottom, top, side slot, bottom flat, top flat, group)
        self.niches = 0
        self.mids = []             # (a, b, slot, params, lo, hi, group): mid-texture lines (trusses), set in dress()
        self.faces = []            # (slot, params, a, b, out, group): faces on walls that are there (dress())

    # --- looking ------------------------------------------------------------------------------------------------
    def at(self, x, y):
        return self.S.sec_at(x, y)

    def free(self, box, face, gap=8):
        """Is the rectangle `box` (x1, y1, x2, y2) free plan, with `gap` more on every side but `face` (the side it
        opens on: 'n', 's', 'e' or 'w'), where nothing of the map lies?"""
        x1, y1, x2, y2 = box
        g = {k: gap for k in "nsew"}
        g[face] = -1
        x1, x2, y1, y2 = x1 - g["w"], x2 + g["e"], y1 - g["s"], y2 + g["n"]
        x = x1 + 0.5
        while x < x2:
            y = y1 + 0.5
            while y < y2:
                if self.S.sec_at(x - 0.5, y - 0.5) is not None:
                    return False
                y += 4
            x += 4
        return True

    def find_rect(self, box):
        want = set(rect(*box))
        for i, p in enumerate(self.m.polys):
            if len(p) == 4 and set(p) == want:
                return i
        raise AssertionError(("no sector of the rectangle", box))

    def props(self, i):
        s = self.m.sectors[i]
        kw = {k: v for k, v in s.items() if k not in ("raw",)}
        kw["raw"] = dict(s["raw"])
        return kw

    # --- adding -------------------------------------------------------------------------------------------------
    def sector(self, poly, **kw):
        return self.m.sector(poly, **kw)

    def split(self, i, xs, ys, fn):
        """Cut the rectangular sector i at the coordinates xs (along x) and ys: fn(x1, y1, x2, y2) -> the changes of
        that cell (a dict; {} for none). Cells alike are joined along x, then along y. The cell with no change
        keeps the sector's number (there must be one)."""
        p = self.m.polys[i]
        bx = (min(q[0] for q in p), min(q[1] for q in p), max(q[0] for q in p), max(q[1] for q in p))
        xs = sorted({bx[0], bx[2]} | {x for x in xs if bx[0] < x < bx[2]})
        ys = sorted({bx[1], bx[3]} | {y for y in ys if bx[1] < y < bx[3]})
        cells = {}
        for a in range(len(xs) - 1):
            for b in range(len(ys) - 1):
                cells[a, b] = fn(xs[a], ys[b], xs[a + 1], ys[b + 1]) or {}
        rects = []
        runs = {}
        for b in range(len(ys) - 1):
            a = 0
            while a < len(xs) - 1:
                k = a
                while k + 1 < len(xs) - 1 and cells[k + 1, b] == cells[a, b]:
                    k += 1
                key = (a, k, repr(sorted(cells[a, b].items(), key=repr)))
                if key in runs and runs[key][-1][1] == b:
                    runs[key][-1][1] = b + 1
                else:
                    runs.setdefault(key, []).append([b, b + 1, cells[a, b]])
                a = k + 1
        for (a, k, _), spans in runs.items():
            for b1, b2, ch in spans:
                rects.append(((xs[a], ys[b1], xs[k + 1], ys[b2]), ch))
        base = self.props(i)
        keep = next(n for n, (r, ch) in enumerate(rects) if not ch)
        out = []
        for n, (r, ch) in enumerate(rects):
            if n == keep:
                from udmf import _clockwise
                self.m.polys[i] = _clockwise(rect(*r))
                out.append(i)
            else:
                kw = dict(base, raw=dict(base["raw"]))
                kw.update(ch)
                out.append(self.m.sector(rect(*r), **kw))
        return out

    def recess(self, a, b, out, depth, z_lo, z_hi, *, room, light=None, face=None, wall=None, side=None,
               ctex=None, ftex=None, sky=False, group=None, gap=8, niche=True, id=None):
        """A niche or bay behind the wall a-b (along x or y; `out` points into the wall) `depth` deep, its floor
        z_lo and ceiling z_hi, if there is free plan for it (else None). `room`: a point of the sector before it
        (its id, light and look are the niche's). face: (slot, params) on its back wall; wall, side: (slot, params)
        or None (the room's own)."""
        (ax, ay), (bx, by) = a, b
        if out[0]:
            x1, x2 = (ax, ax + depth) if out[0] > 0 else (ax - depth, ax)
            box = (x1, min(ay, by), x2, max(ay, by))
            fc = "w" if out[0] > 0 else "e"
        else:
            y1, y2 = (ay, ay + depth) if out[1] > 0 else (ay - depth, ay)
            box = (min(ax, bx), y1, max(ax, bx), y2)
            fc = "s" if out[1] > 0 else "n"
        if not self.free(box, fc, gap):
            return None
        ri = self.at(*room)
        assert ri is not None, ("no room before a niche", a, b)
        rs = self.m.sectors[ri]
        notes = dict(d_room=room)
        if group:
            notes["d_group"] = group
        if niche:
            notes["d_niche"] = 1
        if wall:
            notes["d_wall"] = wall
        else:
            notes["d_wallfrom"] = room
        if side:
            notes["d_side"] = side
        if face:
            # the back wall: a-b moved `depth` into the wall
            pa = (ax + out[0] * depth, ay + out[1] * depth)
            pb = (bx + out[0] * depth, by + out[1] * depth)
            notes["d_face"] = (face[0], face[1], pa, pb, out)
        if ctex:
            notes["d_ceil"] = ctex
        if ftex:
            notes["d_floor"] = (ftex, z_lo)
        s = self.m.sector(rect(*box), floor=z_lo, ceil=z_hi, light=light if light is not None else rs["light"],
                          wall=rs["wall"], ftex=rs["ftex"], ctex="F_SKY1" if sky else rs["ctex"], color=None,
                          id=rs["id"] if id is None else id, **notes)
        self.niches += 1
        return s

    def deck(self, name, bottom, top, side, bflat, tflat, group):
        """A 3D floor (Sector_Set3dFloor, solid) under the sectors marked d_t3=name: its control sector off the map."""
        assert name not in self.decks
        self.decks[name] = (T3_BASE + len(self.decks), bottom, top, side, bflat, tflat, group)

    def face_on(self, a, b, out, spec, group):
        """The wall piece a-b, seen looking `out`, wears spec (slot, params) laid from its left end."""
        self.faces.append((spec[0], spec[1], a, b, out, group))

    def sprite(self, x, y, frame, z=0, angle=0):
        self.decor.append((x, y, frame, z, angle))

    def finish(self):
        m = self.m
        # the 3D floors: tags on the sectors under them, control sectors
        used = set()
        for i, s in enumerate(m.sectors):
            name = s.get("d_t3")
            if name:
                assert name in self.decks, name
                s["raw"] = dict(s["raw"], moreids=str(self.decks[name][0]))
                used.add(name)
        for k, (name, (tag, bottom, top, side, bflat, tflat, group)) in enumerate(sorted(self.decks.items(), key=lambda kv: kv[1][0])):
            assert name in used, ("a 3D floor over nothing", name)
            x, y = CTRL_AT[0], CTRL_AT[1] + 96 * k
            poly = rect(x, y, x + 64, y + 64)
            m.sector(poly, floor=bottom, ceil=top, light=160, wall="AJWALL", ftex="AJFLOOR", ctex="AJCEIL",
                     d_ctrl=name, d_group=group, d_wall=side, d_floor=(bflat, bottom), d_ceil=tflat)
            m.line((x, y), (x, y + 64), special=160, args=(tag, 1, 1, 255))
        for x, y, frame, z, angle in self.decor:
            kw = {"height": float(z)} if z else {}
            m.thing(x, y, DECOR_T, angle=angle, args=(frame,), **kw)


# =====================================================================================================================
# the vocabulary
# =====================================================================================================================
RIB_EVERY, RIB_W, RIB_DROP = 192, 16, 12
PIPE_W, PIPE_DROP = 16, 20
LAMP_EVERY, LAMP_W, LAMP_DEEP = 384, 32, 8


def corridor(S, X, box, *, pipe="n", lamps=True, runner=True, ribs=True, end=16, lamp_from=None, lamp_skip=()):
    """A plain corridor or way (a rectangular sector, about 128 wide and 128 high): ribs across its ceiling every
    192 (16 wide, 12 down), a pipe run along one upper corner (`pipe`: the side 'n', 's', 'e', 'w' or None; 16
    wide, 20 down), bulkhead lamps in niches in its walls (32 wide, 8 deep, 64 to 96 over the floor) alternating
    sides every 384 where there is free plan, a runner down its middle (another flat, the same height). Nothing
    within `end` of its two ends changes (the doorways and shutters there keep their lines whole)."""
    i = X.find_rect(box)
    s = S.m.sectors[i]
    F, C = s["floor"], s["ceil"]
    x1, y1, x2, y2 = box
    along_x = (x2 - x1) >= (y2 - y1)
    a1, a2, b1, b2 = (x1, x2, y1, y2) if along_x else (y1, y2, x1, x2)
    wd = b2 - b1
    rib_at = []
    if ribs:
        p = a1 + RIB_EVERY // 2
        while p + RIB_W <= a2 - end - 8:
            if p >= a1 + end + 8:
                rib_at.append((p, p + RIB_W))
            p += RIB_EVERY
    pipe_b = None
    if pipe:
        hi_side = pipe in ("n", "e")
        pipe_b = (b2 - PIPE_W, b2) if hi_side else (b1, b1 + PIPE_W)
    run_b = None
    if runner and wd >= 96:
        mid = (b1 + b2) // 2
        hw = 24 if wd >= 112 else 16
        run_b = (mid - hw, mid + hw)
    acuts = {a1 + end, a2 - end} | {v for r in rib_at for v in r}
    bcuts = set(pipe_b or ()) | set(run_b or ())
    top = C

    def cell(c1, d1, c2, d2):
        a_lo, a_hi, b_lo, b_hi = (c1, c2, d1, d2) if along_x else (d1, d2, c1, c2)
        inner = a1 + end <= a_lo and a_hi <= a2 - end
        ch = {}
        rib = any(r[0] <= a_lo and a_hi <= r[1] for r in rib_at)
        onpipe = inner and pipe_b and pipe_b[0] <= b_lo and b_hi <= pipe_b[1]
        if rib:
            ch.update(ceil=C - RIB_DROP, d_upper=("BM", dict(kind="rib")), d_walltop=top, d_ceil="BU")
        if onpipe:
            ch.update(ceil=C - PIPE_DROP, d_upper=("PP", dict(kind="conduit")), d_walltop=top,
                      d_ceil="PX" if along_x else "PY")
        if inner and run_b and run_b[0] <= b_lo and b_hi <= run_b[1]:
            ch.update(d_floor=("RN" if along_x else "RM", F))
        return ch
    if along_x:
        X.split(i, acuts, bcuts, cell)
    else:
        X.split(i, bcuts, acuts, cell)
    # the lamps
    if lamps:
        sides = ("s", "n") if along_x else ("w", "e")
        k = 0
        p = (lamp_from if lamp_from is not None else a1 + LAMP_EVERY // 2) - LAMP_W // 2
        while p + LAMP_W <= a2 - end - 24:
            if p >= a1 + end + 24 and k not in lamp_skip:
                side = sides[k % 2]
                for sd in (side, sides[(k + 1) % 2]):          # (the other wall if this one has no room behind)
                    if along_x:
                        wy = y1 if sd == "s" else y2
                        a, b, out = (p, wy), (p + LAMP_W, wy), (0, -1 if sd == "s" else 1)
                        room = (p + LAMP_W // 2, wy - 8 * out[1])
                    else:
                        wx = x1 if sd == "w" else x2
                        a, b, out = (wx, p), (wx, p + LAMP_W), (-1 if sd == "w" else 1, 0)
                        room = (wx - 8 * out[0], p + LAMP_W // 2)
                    n = X.recess(a, b, out, LAMP_DEEP, F + 64, F + 96, room=room, light=min(255, s["light"] + 24),
                                 wall=("LF", {}), face=("LN", dict(c=F + 80)), ctex="LC", ftex="SP")
                    if n is not None:
                        break
            k += 1
            p += LAMP_EVERY
    return i


def lift(box, top, kind):
    """A lift strip: a strip along the foot of a yard's wall, the same floor, a sky ceiling at `top`, so that the
    wall behind it is drawn up to there (its texture YL: the yard's wall with a cap at `top`, `kind` of block)."""
    return (box, dict(ceil=top, d_lift=(top, kind)))


def bays(S, X, a, b, out, spans, *, depth=24, plinth=40, top=None, room_in=4, faces=(), group="yards"):
    """Wall bays in a yard's wall a-b (`out` points into the wall): for each (t1, t2) along it, the wall set back
    `depth` behind a plinth `plinth` over the floor before it (its sky at `top`, default the room's ceiling),
    where there is free plan behind. faces: for each bay (slot, params) or None on its back wall."""
    (ax, ay), (bx, by) = a, b
    ux, uy = (1 if bx > ax else -1 if bx < ax else 0), (1 if by > ay else -1 if by < ay else 0)
    made = []
    for k, (t1, t2) in enumerate(spans):
        p = (ax + ux * t1, ay + uy * t1)
        q = (ax + ux * t2, ay + uy * t2)
        mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        room = (mid[0] - out[0] * room_in, mid[1] - out[1] * room_in)
        ri = X.at(*room)
        assert ri is not None, ("no yard before a bay", p, q)
        rs = S.m.sectors[ri]
        # the floor before the bay all along it
        fl = set()
        n = int(abs(t2 - t1) // 8)
        for j in range(n + 1):
            t = t1 + (t2 - t1) * j / n
            si = X.at(ax + ux * t - out[0] * 2, ay + uy * t - out[1] * 2)
            fl.add(S.m.sectors[si]["floor"] if si is not None else None)
        if None in fl:
            continue
        f = max(fl) + plinth
        face = faces[k] if k < len(faces) else None
        if face:                                       # (its texture by the heights it is shown at)
            face = (face[0], dict(face[1], top=top or rs["ceil"], F=f - plinth))
        s = X.recess(p, q, out, depth, f, top or rs["ceil"], room=room, sky=rs["ctex"] == "F_SKY1",
                     side=("SF", {}), face=face, group=group, niche=False)
        if s is not None:
            made.append(s)
    return made


# =====================================================================================================================
# the look's side (tools/power33.py calls dress() once it has dressed every place, before its check that every
# sector is dressed): what each note wears, in the look of its place
# =====================================================================================================================
def dress(S, L, ROLE, LOOKOF):
    if not ON or not getattr(S, "DETAIL", None):
        return
    import gfx_power
    from power33 import oriented
    X = S.DETAIL
    m = S.m
    secs = m.sectors
    L.niches, L.uppers = set(), {}

    def look_of(i):
        s = secs[i]
        if LOOKOF.get(i):
            return LOOKOF[i]
        if s.get("d_room"):
            j = S.sec_at(*s["d_room"])
            if j is not None and LOOKOF.get(j):
                return LOOKOF[j]
        return L.looks[s.get("d_group") or "boiler"]

    def W(spec, lk):
        slot, params = spec
        return L.wall(slot, look=lk, **params)

    noted = [i for i, s in enumerate(secs) if any(k.startswith("d_") for k in s)]
    looks = {i: look_of(i) for i in noted}
    for i in noted:                                   # first: own walls (lifts, ribs, given walls)
        s, lk = secs[i], looks[i]
        if s.get("d_lift"):
            top, kind = s["d_lift"]
            base = L.tex[s["wall"]]
            assert base["slot"] == "YD", (i, s["wall"])
            s["wall"] = L.wall("YL", look=base["look"], top=top, kind=kind, **base["params"])
        if s.get("d_walltop") is not None and s["wall"] in L.tex:
            base = L.tex[s["wall"]]
            s["wall"] = L.wall(base["slot"], look=base["look"], **dict(base["params"], top=s["d_walltop"]))
        if s.get("d_wall"):
            s["wall"] = W(s["d_wall"], lk)
        if s.get("d_side"):
            s["side"] = W(s["d_side"], lk)
    for i in noted:                                   # then what is borrowed from beside, flats, faces
        s, lk = secs[i], looks[i]
        if s.get("d_wallfrom"):
            j = S.sec_at(*s["d_wallfrom"])
            if not s.get("d_wall"):
                s["wall"] = secs[j]["wall"]
            if not s.get("d_side") and s["floor"] > secs[j]["floor"]:
                s["side"] = secs[j]["wall"]
        if s.get("d_floor"):
            slot, fl = s["d_floor"]
            if s["floor"] == fl:
                s["ftex"] = L.flat(slot, look=lk)
        if s.get("d_ceil") and s["ctex"] != "F_SKY1":
            s["ctex"] = L.flat(s["d_ceil"], look=lk)
        if s.get("d_upper"):
            L.uppers[i] = W(s["d_upper"], lk)
        if s.get("d_niche"):
            L.niches.add(i)
        if s.get("d_face"):
            slot, params, a, b, out = s["d_face"]
            P0, P1 = oriented(a, b, out)
            L.faces.append(dict(P0=P0, P1=P1, part="mid", name=L.wall(slot, look=lk, **params),
                                w=gfx_power.SLOTS[slot]["w"], scale=None, offx=0))
        if s.get("d_ctrl"):
            s["color"] = None
        LOOKOF[i] = lk
        ROLE[i] = ROLE.get(i) or "detail"
    # the mid-texture lines (trusses): their texture's heights are given, not found by laying the map
    # (set by the line hook on every piece of the line a-b: power33.make_hook; not a line property, which
    # tools/mapcheck.py would take for a railing)
    L.mid_lines = []
    for a, b, slot, params, lo, hi, group in X.mids:
        name = L.wall(slot, look=L.looks[group], **params)
        t = L.tex[name]
        t["lo"], t["hi"] = min(t["lo"], lo), max(t["hi"], hi)
        L.mid_lines.append((a, b, name))
    for slot, params, a, b, out, group in X.faces:
        P0, P1 = oriented(a, b, out)
        L.faces.append(dict(P0=P0, P1=P1, part="mid", name=L.wall(slot, look=L.looks[group], **params),
                            w=gfx_power.SLOTS[slot]["w"], scale=None, offx=0))
    S.MEASURE.append(X.line)
    for mod in _mods():
        for fn in getattr(mod, "DRESS", ()):
            fn(S, L, X)
