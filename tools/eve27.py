"""MAP27's eve: every room's own things (PLAN.md, "MAP27: the eve's own things, the board (built 2026-12-06)").

The eve is Refueling Base (Doom II MAP10) sewn in as the Institute in its look 3 (look27.py); this gives its rooms what
an Institute keeps in them, by groups of id's sectors (G1 to G13) and seven memorable things (M1 to M7), each a row of
the board that Vadim takes or refuses. Only dressing: no way, floor, door or lift moves, and nothing stands where a
test walks, where a door leans or within 96 of a hinge doorway, a lift, the ten-year frame or the found door's bay
(check(), run by every build that places anything).

Each row is a function of its own, keyed by id's sector and line numbers of MAP10 (so that a map of 11 to 20 can take
one over later): ROWS. Things are of three kinds (src/zscript/eve27.zs):
  wall   on a wall or flat against it, a wall sprite 1 out of the wall's face (AjarEve27Wall): not solid
  free   a thing standing free, a sprite (AjarEve27): not solid (only what is too low or thin to be in the way)
  solid  a piece of furniture that stands in the way (AjarEve27Solid), its square of side 2 r: against a wall or a
         named set piece in a wide room
Pictures are gfx_eve27.ART's (the Institute's own, maps 11 to 19, reused; drawn new where none fits).

The switch: AJAR_THINGS27 = 0 nothing (the level as it was, file for file), 1 every row, a list of rows ("G1,G4,M2")
those, unset: TABLE (as chosen).

The store (G6's room, HAND's "archive" place) has three ideas (PLAN.md, "MAP27: the store, two other ideas, the board
(built 2026-12-06)"): AJAR_STORE27 = 0 as it was (the archive's stacks SK on the bays' three walls, look27's BOOKS
rule, and G6's things: file for file main's), 1 the fitters' shop, 2 the reading carrels; unset: STORE. It governs the
bays' walls (store_walls(), after look27.apply, whatever AJAR_THINGS27 says: a bay's back wall one whole picture of the
idea, gfx_eve27.STORE_BACKS, its side walls the room's own AR) and G6's things in the hall (g6).
"""
import math
import os
import re

import gfx_eve27 as A
import gfx_eve27body as B
import gfx_run27 as R27

ROWS = ("G1", "G2", "G3", "G4", "G5", "G6", "G7", "G8", "G9", "G10", "G11", "G12", "G13",
        "M1", "M2", "M3", "M4", "M5", "M6", "M7")
TABLE = {r: 1 for r in ROWS}            # as chosen (Vadim, 2026-12-06, the board): every row; G6 to be redone
NAMES = {
    "G1": "the start room and its corridors: the porter's lodge",
    "G2": "the tall room: the canteen",
    "G3": "the pool cave: the cistern",
    "G4": "the round hall and its pods: the cloakroom",
    "G5": "the yard: the gallery",
    "G6": "the store: its bays numbered",
    "G7": "the store's east room: the reading room",
    "G8": "the south-east hall and its closets: the trials hall",
    "G9": "the cross hall, its lobby and small room: the museum's way",
    "G10": "the console room: the control room",
    "G11": "the octagon: the waiting hall",
    "G12": "the cellars: the boiler house",
    "G13": "the exit's rooms: the offices",
    "M1": "block 25 a plain pier: the canteen's own wall, nothing on it",
    "M2": "depth marks on the pool's piers",
    "M3": "the gallery's painted scale",
    "M4": "a bay boarded up: SEALED BY ORDER",
    "M5": "the trials' booths A and B",
    "M6": "the four columns' brass plate",
    "M7": "palms under the octagon's lights",
}
KINDS = {"free": 20300, "wall": 20301, "solid": 20302}      # src/mapinfo.txt
NOTES = []                              # for the build's summary
STORE = 1                               # the store's idea (AJAR_STORE27 unset): Vadim's pick, 2026-12-06
STORE_IDEAS = {0: "as it is: the stacks", 1: "the fitters' shop", 2: "the reading carrels"}


def store():
    """The store's idea: AJAR_STORE27 (0, 1, 2), unset STORE."""
    v = (os.environ.get("AJAR_STORE27") or "").strip()
    if v == "":
        return STORE
    if v not in ("0", "1", "2"):
        raise ValueError(f"AJAR_STORE27={v}: 0 (as it is: the stacks), 1 (the fitters' shop), 2 (the reading carrels)")
    return int(v)


def setting():
    """The rows on, by AJAR_THINGS27 (see the module's text)."""
    v = os.environ.get("AJAR_THINGS27")
    if v is None or v == "":
        return {r for r in ROWS if TABLE[r]}
    v = v.strip()
    if v == "0":
        return set()
    if v == "1":
        return set(ROWS)
    on = {r.strip().upper() for r in v.split(",") if r.strip()}
    bad = on - set(ROWS)
    if bad:
        raise ValueError(f"AJAR_THINGS27: no row {sorted(bad)} (rows: {', '.join(ROWS)})")
    return on


# === placing ======================================================================================================
EVERY = dict(skill1=True, skill2=True, skill3=True, skill4=True, skill5=True, single=True, coop=True, dm=True)


class Dress:
    """Things and paint on the eve's house piece p (its coordinates MAP10's + p.dx: given here in MAP10's)."""

    def __init__(self, p):
        self.p = p
        self.placed = []                # dict(row, key, kind, x, y, z, r, angle, why)
        self.painted = []               # (row, line, what)
        self.row = None

    # --- where ---
    def v(self, i):
        x, y = self.p.verts[i]
        return (x - self.p.dx, y - self.p.dy)

    def side_line(self, line, back=False):
        l = self.p.lines[line]
        a, b = self.v(l["v1"]), self.v(l["v2"])
        return (b, a) if back else (a, b)

    def on_line(self, line, at=None, back=False):
        """The point `at` along line's side (from its start as seen from that side; None: its middle, < 0: from its
        end), and the side's normal (into the room)."""
        a, b = self.side_line(line, back)
        n = math.hypot(b[0] - a[0], b[1] - a[1])
        d = ((b[0] - a[0]) / n, (b[1] - a[1]) / n)
        at = n / 2 if at is None else at + n if at < 0 else at
        assert 0 <= at <= n, (line, at, n)
        return (a[0] + d[0] * at, a[1] + d[1] * at), (d[1], -d[0])

    # --- things ---
    def put(self, key, kind, x, y, z=0, r=0, angle=0, scale=100, why=None):
        frame = -1 if key is None else A.frame_of(key)
        h = 56
        if key is not None:
            im, _ = A.painted(key)
            h = max(8, round(im.h * scale / 100))
        t = dict(x=float(round(x + self.p.dx, 1)), y=float(round(y + self.p.dy, 1)), type=KINDS[kind],
                 angle=int(round(angle)) % 360, arg0=frame, **EVERY)
        if z:
            t["height"] = float(z)
        if scale != 100:
            t["arg1"] = scale
        if kind == "solid":
            t["arg2"], t["arg3"] = r, h
        self.p.things.append(t)
        self.placed.append(dict(row=self.row, key=key, kind=kind, x=x, y=y, z=z, r=r, h=h, why=why))

    def wall(self, key, line, at=None, z=None, back=False, out=1, scale=100):
        """A picture on line's side (z: its foot over the floor; None: where it was drawn to hang)."""
        (x, y), (nx, ny) = self.on_line(line, at, back)
        if z is None:
            z = A.painted(key)[1]
        self.put(key, "wall", x + nx * out, y + ny * out, z, 0, math.degrees(math.atan2(ny, nx)), scale)

    def against(self, key, line, at=None, r=16, back=False, kind="solid", scale=100, why=None):
        """A piece of furniture standing with its back to line's side, its square (side 2 r) 2 out of the face."""
        (x, y), (nx, ny) = self.on_line(line, at, back)
        k = r * (abs(nx) + abs(ny)) + 2       # (an axis-aligned square's reach toward the wall)
        self.put(key, kind, x + nx * k, y + ny * k, 0, r, math.degrees(math.atan2(ny, nx)), scale, why)

    def stand(self, key, x, y, r=16, kind="solid", angle=270, z=0, scale=100, why=None):
        self.put(key, kind, x, y, z, r, angle, scale, why)

    def body(self, key, x, y, z=0, angle=0, why=None):
        """A part of idea 1's workbench (gfx_eve27.BODY: sprite AJES; tools/store27.zs), at (x, y) of MAP10's, its foot
        (a flat one: its middle) z over the floor; a wall or flat part faces `angle`."""
        _, _, kind = A.BODY[A.BODY_OF[key]]
        im = A.body(key)
        t = dict(x=float(round(x + self.p.dx, 1)), y=float(round(y + self.p.dy, 1)), type=A.STORE_EDNUMS[kind],
                 angle=int(round(angle)) % 360, arg0=A.BODY_OF[key], **EVERY)
        if z:
            t["height"] = float(z)
        self.p.things.append(t)
        self.placed.append(dict(row=self.row, key=key, kind=kind, x=x, y=y, z=z, r=0, h=1 if kind == "flat" else im.h,
                                why=why))

    def part(self, key, x, y, z=0, angle=0, scale=100, width=None):
        """A part of a piece's body (gfx_eve27body.PARTS: sprites AJEP.., src/zscript/eve27body.zs) at (x, y) of
        MAP10's, its foot (a flat one: its middle) z over the floor, a wall or flat part facing `angle`; or, key
        "art:<ART key>", a picture of gfx_eve27.ART standing upright as the body's face. `width`: its width alone in
        hundredths (a picture the same down every column, stretched to a length)."""
        if key.startswith("art:"):
            self.put(key[4:], "wall", x, y, z, 0, angle, scale)
            return
        kind = B.KIND_OF[key]
        t = dict(x=float(round(x + self.p.dx, 1)), y=float(round(y + self.p.dy, 1)), type=B.EDNUMS[kind],
                 angle=int(round(angle)) % 360, arg0=B.PART_OF[key], **EVERY)
        if z:
            t["height"] = float(round(z, 1))
        if scale != 100:
            t["arg1"] = scale
        if width is not None and round(width) != scale:
            t["arg2"] = max(1, round(width))
        self.p.things.append(t)
        self.placed.append(dict(row=self.row, key=key, kind=kind, x=x, y=y, z=z, r=0,
                                h=1 if kind == "flat" else max(1, round(B.part(key).h * scale / 100)), why=None))

    # --- paint ---
    def paint(self, line, part, tex, ox=None, oy=None, back=False):
        """line's side: its `part` (mid, bottom, top) texture `tex`, its offsets in that part's own (the side's
        own offsets taken off, so that ox, oy are where the texture stands)."""
        l = self.p.lines[line]
        k = "sideback" if back else "sidefront"
        sides = [o for o in self.p.lines if o is not None]
        if sum(1 for o in sides if l[k] in (o.get("sidefront"), o.get("sideback"))) > 1:
            self.p.sides.append(dict(self.p.sides[l[k]]))
            l[k] = len(self.p.sides) - 1
        sd = self.p.sides[l[k]]
        q = {"mid": "texturemiddle", "bottom": "texturebottom", "top": "texturetop"}[part]
        sd[q] = tex
        bx, by = sd.get("offsetx", 0), sd.get("offsety", 0)
        if part == "mid" and "sideback" not in l:
            for s in ("offsetx_mid", "offsety_mid"):
                sd.pop(s, None)
            if ox is not None:
                sd["offsetx"] = int(ox)
            if oy is not None:
                sd["offsety"] = int(oy)
        else:
            if ox is not None:
                sd[f"offsetx_{part}"] = int(ox - bx)
            if oy is not None:
                sd[f"offsety_{part}"] = int(oy - by)
        self.painted.append((self.row, line, f"{part} {tex}"))


# === bodies =======================================================================================================
# A piece of furniture that has a depth in life stands as a body (gfx_eve27body: its top, front, ends, the things on
# it; PLAN.md, "MAP27: the eve's furniture with depth, the signs smaller"), placed as the store's bench() places its
# own: from its back's middle M (1 out of the wall, or the middle of a free-standing piece less half its depth), along
# the wall t (u), out of it n (v). In the way: unseen solid blocks (AjarEve27Solid) over its footprint, axis-aligned
# squares as every solid thing here, small enough not to reach the wall behind and close enough that nobody walks
# between them; or `keep` (a free-standing piece whose old square already covers it): that square as it was.
GAP = 1                                    # the body's back this far out of the wall
BODIES = []                                # (row, name, x, y, angle): each body's middle and facing (the views, the notes)


def furn(d, name, line=None, at=None, back=False, xy=None, angle=None, z=0, keep=None, solid=True):
    F = B.furn(name)
    W, D = F["W"], F["D"]
    if line is not None:
        (x, y), (nx, ny) = d.on_line(line, at, back)
        mx, my = x + nx * GAP, y + ny * GAP
    else:
        a = math.radians(angle)
        nx, ny = math.cos(a), math.sin(a)
        mx, my = xy[0] - nx * D / 2, xy[1] - ny * D / 2
    tx, ty = -ny, nx
    an, at_ = math.degrees(math.atan2(ny, nx)), math.degrees(math.atan2(ty, tx))

    def P(u, v):
        return mx + tx * u + nx * v, my + ty * u + ny * v
    for p in F["parts"]:
        key, u, v, pz, face = p[:5]
        d.part(key, *P(u, v), z + pz, at_ if face == "t" else an, p[5] if len(p) > 5 else 100)
    if not solid:
        pass                                   # (a piece that was a picture on the wall and stays out of the way)
    elif keep:
        d.put(None, "solid", *xy, 0, keep, 0)
    else:
        e = abs(nx) + abs(ny)                  # a square's reach along n (and along t) per unit of its half side
        r = D / 2 / e
        n = max(1, math.ceil((W - D / e) / (D / e)) + 1)
        for k in range(n):
            u = 0 if n == 1 else -W / 2 + D / 2 + k * (W - D) / (n - 1)
            d.put(None, "solid", *P(u, D / 2), 0, max(1, round(r)), 0)     # (UDMF: an integer)
    BODIES.append((d.row, name, *P(0, D / 2), round(an)))


# === runs along walls: the boiler house's feed, a rail (Vadim, 2026-12-08, of the pipes "drawn on the wall": "what
# the idea of that piece of pipe drawn on the wall?") ==================================================================
# A run is a body along whole wall lines: `lines` in order, each from its start to its end as seen from the room (its
# front side), each starting where the last ended. At a corner the run turns with the wall, mitred: each piece of it
# ends where its offset line meets the next one's (an inside corner short of the corner, an outside one past it), so
# that no gap shows from anywhere in the room. At its two ends it turns into its own wall (an elbow, a flange on the
# wall), `start` along the first line and `end` short of the last one's end, never across an opening.
RUNS = []                                  # (row, what, lines, from (x, y), to (x, y), length): the notes, the report


def _wall(d, line):
    a, b = d.side_line(line)
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    t = ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
    return a, b, L, t, (t[1], -t[0])


def pipe_run(d, what, lines, z, start, end, flow=1, valves=(), flows=(), skip=()):
    """The feed and its return along `lines` (gfx_eve27body: PIPE_*), the feed's underside z over the floor. valves,
    flows: (line's index in `lines`, along it) where a stop valve and a FLOW stencil stand (flow 1: the water goes
    with the lines, -1 against them); skip: (index, from, to) where no bracket goes (something stands under the run).
    Returns P(k, u, v): the point u along line k, v out of it."""
    W = [_wall(d, ln) for ln in lines]
    for k in range(len(W) - 1):
        assert math.dist(W[k][1], W[k + 1][0]) < 0.01, (what, lines[k], lines[k + 1], "the lines do not meet")
    ext = [0.0]                                # tan of half the turn at each line's start (left turn > 0)
    for k in range(len(W) - 1):
        t0, t1 = W[k][3], W[k + 1][3]
        turn = math.atan2(t0[0] * t1[1] - t0[1] * t1[0], t0[0] * t1[0] + t0[1] * t1[1])
        ext.append(math.tan(turn / 2))
    ext.append(0.0)

    def P(k, u, v):
        a, _b, _L, t, n = W[k]
        return a[0] + t[0] * u + n[0] * v, a[1] + t[1] * u + n[1] * v

    O, V = B.PIPE_OUT, B.PIPE_V
    first, last = 0, len(W) - 1
    for k, (a, b, L, t, n) in enumerate(W):
        an, at_ = math.degrees(math.atan2(n[1], n[0])), math.degrees(math.atan2(t[1], t[0]))
        # the front's ends at v = O, the undersides' to the farthest of v 1 and O on their own side of the mitre
        u0 = start if k == first else -O * ext[k] - 0.5
        u1 = L - end if k == last else L + O * ext[k + 1] + 0.5
        w0 = start if k == first else min(-1 * ext[k], -O * ext[k])
        w1 = L - end if k == last else L + max(1 * ext[k + 1], O * ext[k + 1])
        d.part("pipe_front", *P(k, (u0 + u1) / 2, O), z, an, 100, (u1 - u0) / B.STRIP * 100)
        for key, dz in (("pipe_under_gr", 0), ("pipe_under_cu", B.PIPE_DIA + B.PIPE_GAP)):
            d.part(key, *P(k, (w0 + w1) / 2, V), z + dz, an, 100, (w1 - w0) / B.STRIP * 100)
        # what stands on this line of the run: valves, stencils, then brackets where nothing is
        busy = []
        for kk, u in valves:
            if kk == k:
                d.part("pipe_valvebody", *P(k, u, O + 0.6), z - 3, an)
                d.part("pipe_wheel", *P(k, u, O + 3.5), z + B.PIPE_DIA / 2 - 6.5, an)
                busy.append((u - 8, u + 8))
        for kk, u in flows:
            if kk == k:
                d.part("flow_r" if flow > 0 else "flow_l", *P(k, u, O + 0.3), z, an)
                busy.append((u - 20, u + 20))
        busy += [(f, t_) for kk, f, t_ in skip if kk == k]
        lo, hi = u0 + 12, u1 - 12
        n_br = max(1, round((hi - lo) / 48) + 1) if hi > lo else 0
        for i in range(n_br):
            u = (lo + hi) / 2 if n_br == 1 else lo + i * (hi - lo) / (n_br - 1)
            hit = [(f, t_) for f, t_ in busy if f - 3 <= u <= t_ + 3]
            if hit:                                 # (moved off what stands there, to its nearer side)
                f, t_ = hit[0]
                u = f - 4 if u - f < t_ - u else t_ + 4
                if not lo - 8 <= u <= hi + 8:
                    continue
            d.part("pipe_bracket", *P(k, u, O / 2 + 0.5), z - 2, at_)
            d.part("pipe_strap", *P(k, u, O + 0.4), z - 2, an)
        if k < last:                                # the joint: a bolted flange over the mitre, square to its middle
            m = P(k, L + O * ext[k + 1], O + 0.4)
            n1 = W[k + 1][4]
            bx, by = n[0] + n1[0], n[1] + n1[1]
            d.part("pipe_flange", *m, z - 2, math.degrees(math.atan2(by, bx)))
    # the two ends: the elbow into the wall, its front darkening, the flange plate on the wall
    for k, u, s in ((first, start, -1), (last, W[last][2] - end, 1)):
        a, b, L, t, n = W[k]
        an, at_ = math.degrees(math.atan2(n[1], n[0])), math.degrees(math.atan2(t[1], t[0]))
        d.part("pipe_elbow", *P(k, u, O / 2 + 0.5), z, at_)
        d.part("pipe_cap_r" if s > 0 else "pipe_cap_l", *P(k, u - s * 3, O + 0.2), z, an)
        d.part("wall_flange", *P(k, u - s * V, 0.6), z - 4, an)
    ends = (P(first, start, 0), P(last, W[last][2] - end, 0))
    length = sum(w[2] for w in W) - start - end
    RUNS.append((d.row, what, tuple(lines), tuple(round(c) for c in ends[0]), tuple(round(c) for c in ends[1]),
                 round(length)))
    return P


def rail(d, line, at, z, length, out=B.RAIL_OUT):
    """A bar on two brackets `out` from line's side (gfx_eve27body: RAIL_*), its top z over the floor, `length`
    long, its middle `at` along the line. Returns P(u, v) from that middle, and the angles out of the wall and along
    it."""
    P, an, at_ = on_wall(d, line, at)
    d.part("rail_front", *P(0, out), z - B.RAIL_H, an, 100, length / 32 * 100)
    d.part("rail_top", *P(0, out - B.RAIL_D / 2), z, an, 100, length / 32 * 100)
    for s in (-1, 1):
        d.part("rail_bracket", *P(s * (length / 2 - 3), out / 2), z - 9, at_)
    return P, an, at_


# === the rows =====================================================================================================
# G1: the start room 134 (the porter's lodge: id's 136 its step, 135 its niche), the corridors 137, 138, 125 to 133
# and 128, and the corridor south 123 (with 124 to the canteen). The ten-year frame's wall (line 78, the frame at x
# -1360..-1296) and a quarter turn round the start (the room's middle) stay clear: everything in the room's north-west.
def g1(d):
    d.wall("keyboard", 598, 32, z=40, scale=70)             # the key board behind the desk (the north wall, x -1408..-1344)
    furn(d, "desk", 598, 32)                                # the porter's desk, its back to it
    d.wall("plate_lodge", 0, 120, z=100)                    # PORTER on the west wall, over the desk's end
    d.wall("noticeboard", 79, 96, z=40, scale=70)           # the corridor south 123 (128 high): a notice board (x -448, y 1696)
    furn(d, "bench", 79, 96)                                # a bench under it
    firepoint(d, 80, 64)                                    # a fire point (x -768, y 1984)
    d.wall("warning", 5, 100, z=64)                         # MAP11's DO NOT OPEN ANYTHING (x -704, y 1444)
    sign(d, "passes", 6, 64)                                # MAP18's PASSES MUST BE SHOWN (x -512, y 1408)
    sign(d, "safety", 82, 32)                               # MAP18's SAFETY FIRST (x -448, y 2016)


# the fire point (Vadim, 2026-12-08: "this just drawn doesn't look good"; it was one picture on the wall): the board
# FIRE POINT alone a picture (a plate is flat), its middle FP_MID over the floor; under it a rail on two brackets 9 out
# of the wall, two fire buckets hung from it by their handles (round: free sprites), the extinguisher standing at the
# wall's foot beside them. Nothing of it more than 13 out of the wall: not solid.
FP_MID, FP_RAIL = 52, 40
FP_BUCKETS = (-12, 2)                       # along the wall from the board's middle (north +); the rail -20..10
FP_EXT = 19


def firepoint(d, line, at):
    s = 60
    d.wall("firepoint", line, at, z=round(FP_MID - A.painted("firepoint")[0].h * s / 200), scale=s)
    P, _an, _at = rail(d, line, at - 5, FP_RAIL, 30)
    for u in FP_BUCKETS:
        d.part("bucket", *P(u + 5, B.RAIL_OUT - 1), FP_RAIL + 4 - B.part("bucket").h)     # (its handle over the bar)
    d.part("extinguisher", *P(FP_EXT + 5, 5), 0)


# the signs and charts drawn for MAP17's and MAP18's walls (look4) were hung here at their size there, larger than a
# door (Vadim, 2026-12-06: "This could be smaller"): at these hundredths, their middle SIGN_MID over the floor (the
# eye is at 41)
SIGNS = {"passes": 58, "safety": 55, "output": 58, "tests": 58, "boilerhouse": 58, "goggles": 58, "furnace": 58,
         "rota": 60, "recorder": 60}
SIGN_MID = 48


def sign(d, key, line, at=None):
    s = SIGNS[key]
    d.wall(key, line, at, z=round(SIGN_MID - A.painted(key)[0].h * s / 200), scale=s)


# G2: the tall room 24 as the canteen (its mouth 46 from the yard, the alcove to corridor 124): tables with their
# benches in two rows clear of block 25 (96 round it: AFTER id's lift), the aisle from the mouth 46 free; the serving
# counter with its urn on the east wall, the menu over it; the pans, the rota, the plate.
CANTEEN_TABLES = ((-164, 1500), (-164, 1620), (-164, 2148), (-36, 2148), (92, 2148))


def g2(d):
    for x, y in CANTEEN_TABLES:
        furn(d, "tableset", xy=(x, y), angle=270, keep=28)    # (its length east-west, a bench north and south)
    furn(d, "counter", 813, 96)                              # the counter (x 256, y 2144), the urn at its end
    d.wall("menu", 813, 96, z=64, scale=70)
    pans(d, 816, 416)                                        # pans on a rail, jars on a shelf (the north wall, x 160)
    sign(d, "rota", 811, 128)                                # the shift rota (the west wall, y 1600)
    d.wall("plate_canteen", 815, 96, z=120)                  # CANTEEN (the alcove's north, x -256, y 2144)


# the pans (MAP14's picture of pans on a rail over a shelf of jars was one picture on the wall: the fire point's fault,
# Vadim 2026-12-08), as the fire point: a rail on brackets, the pans and ladles hung from it by their handles, flat as
# a pan is and facing out (wall parts, 2 in front of the wall); over it a shelf on brackets, the jars on it (round:
# free sprites). 32 west of where the picture hung, so that the counter's end (x 233) leaves a slant to see it from.
PAN_RAIL, PAN_SHELF, PAN_LEN = 78, 100, 104
PAN_HANG = (("pan_big", -40), ("ladle", -25), ("pan_small", -12), ("pan_big", 6), ("ladle", 21), ("pan_small", 36),
            ("ladle", 47))
JARS = (("jar_a", -44), ("jar_b", -33), ("jar_c", -22), ("jar_a", -8), ("jar_c", 7), ("jar_b", 20), ("jar_a", 33),
        ("jar_b", 45))


def pans(d, line, at):
    P, an, at_ = rail(d, line, at, PAN_RAIL, PAN_LEN)
    for key, u in PAN_HANG:
        d.part(key, *P(u, B.RAIL_OUT - 2), PAN_RAIL + 1 - B.part(key).h, an)
    d.part("shelf_top", *P(0, B.SHELF_D / 2 + 0.5), PAN_SHELF, an, 100, PAN_LEN / 32 * 100)
    d.part("shelf_edge", *P(0, B.SHELF_D + 0.5), PAN_SHELF - 3, an, 100, PAN_LEN / 32 * 100)
    for s in (-1, 1):
        d.part("rail_bracket", *P(s * (PAN_LEN / 2 - 6), B.RAIL_OUT / 2), PAN_SHELF - 3 - 9, at_)
    for key, u in JARS:
        d.part(key, *P(u, 4.5), PAN_SHELF, 0)


def m1(d):
    """Block 25 (id's lift, its four faces 821..824 inert on the eve: map_vacant.BLOCK25): a plain pier of the house
    (2026-12-08, Vadim: "This still working in institute"; until then the kitchen hoist, HOIST stencilled on its faces
    and yellow and black edging at their foot). Its faces (their lower textures, 240 high) wear the canteen's own wall
    as look27.apply laid it on every wall of the room, by world position and from the floor up, so that the dado runs
    on from the room's walls at the same height: nothing is painted on them, nothing invites USE. This only checks
    that they do."""
    import look27
    import map_vacant as V
    p = d.p
    want = look27.T(look27.ROWS["canteen"][0])
    for i in V.BLOCK25:
        l = p.lines[i]
        sd = [p.sides[l[k]] for k in ("sidefront", "sideback") if k in l and p.sides[l[k]]["sector"] == 24]
        assert len(sd) == 1 and sd[0].get("texturebottom") == want, \
            f"M1: block 25's face {i} toward the canteen wears {[s.get('texturebottom') for s in sd]}, not {want}"
        assert not l.get("special"), f"M1: block 25's face {i} has special {l.get('special')} on the eve"


# G3: the pool cave as the cistern: the pump set and its pipes on the dry walk 119 (against its south-east wall 556),
# the gauge board; the water as it is (FWATER1: the Institute has no still water of its own, MAP20's is FWATER1)
#   (2026-12-08, Vadim: "what the idea of that piece of pipe drawn on the wall?" and "this thing in the middle looks
#   like displaced"): the boiler house's feed. The pump sends the cistern's water along the cellar way to the boilers:
#   the pair of pipes runs the walk's whole south-east wall and on round its two short walls 557, 558 to the doorway
#   into the way 117 (line 117), where it turns into the wall; at its north-east end, where the walk ends at the pool,
#   it turns into the wall too. The pump's riser goes up to the feed and back to it; the gauge board hangs under the
#   run, a shallow box, its three tappings going up into the feed.
WALK_RUN = (556, 557, 558)
PUMP_AT = 300                               # the pump's middle along 556 (its riser at + 22, 22 out of its back)
GAUGE_AT = 190                              # the gauge board's middle along 556 (its 65 clear of the pump's 88)
GAUGE_TAPS = (-20, 0, 20)


def g3(d):
    furn(d, "pump", 556, PUMP_AT)
    z = B.RUN_Z["walk"]
    rx = PUMP_AT + 22                       # the riser (furn "pump": u 22, v 22, from its back 1 out of the wall)
    pipe_run(d, "the cistern's walk", WALK_RUN, z, start=12, end=12, flow=1,
             valves=((0, 372),), flows=((0, 440), (1, 37)),
             skip=((0, GAUGE_AT - 28, GAUGE_AT + 28), (0, rx - 8, rx + 8)))
    # the riser's branch back to the feed: from inside the run's front (v 8) into the riser's back (v 1 + 22 - 4)
    P, an, at_ = on_wall(d, 556, rx)
    v0, v1 = B.PIPE_OUT - 1, GAP + 22 - B.PIPE_DIA / 2 + 1
    for s in (-1, 1):
        d.part("pipe_seg", *P(s * B.PIPE_DIA / 2, (v0 + v1) / 2), z, at_, 100, (v1 - v0) / 16 * 100)
    d.part("branch_under", *P(0, (v0 + v1) / 2), z, an, round((v1 - v0) / 16 * 100), 100)
    # the gauge board: a box GB_D deep on the wall, its top GB_TOP, its three tappings up into the feed
    P, an, at_ = on_wall(d, 556, GAUGE_AT)
    g, D = B.part("gb_front"), B.GB_D
    W, H = g.w * B.GB_S / 100, g.h * B.GB_S / 100
    d.part("gb_front", *P(0, D + 0.5), B.GB_TOP - H, an, B.GB_S)
    d.part("gb_top", *P(0, D / 2 + 0.5), B.GB_TOP, an, B.GB_S)
    for s in (-1, 1):
        d.part("gb_end", *P(s * (W / 2 - 0.5), D / 2 + 0.5), B.GB_TOP - H, at_, B.GB_S)
    for u in GAUGE_TAPS:                    # (over the dials: 34 of the picture's 108 apart, at 60 hundredths)
        d.part("tap", *P(u, 3), B.GB_TOP, 0)
        d.part("pipe_wheel", *P(u, 4.5), B.GB_TOP + 3, an, 50)


def on_wall(d, line, at):
    """P(u, v) from the point `at` along line's side (u along it, v out of it), the angles out of it and along it."""
    (x, y), (nx, ny) = d.on_line(line, at)
    tx, ty = -ny, nx

    def P(u, v):
        return x + tx * u + nx * v, y + ty * u + ny * v
    return P, math.degrees(math.atan2(ny, nx)), math.degrees(math.atan2(ty, tx))


PIERS = {"A": range(119, 127), "B": range(127, 135), "C": range(135, 143)}     # id's three piers in the pool 127
WALK_EDGE = (796, 118)                                     # the walk 119's edge to the pool


def m2(d):
    """The pool's three piers (one-sided octagons, 24 a face, in 127: floor -8, ceiling 248): the red line DEPTH_LINE
    over the floor on every face, the scale with its figures on the face toward the walk."""
    for name, lines in PIERS.items():
        pts = [d.on_line(i, 0)[0] for i in lines]
        cx, cy = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
        # the walk's nearest point
        best = None
        for e in WALK_EDGE:
            a, b = d.side_line(e)
            q = nearest(a, b, (cx, cy))
            dd = math.hypot(q[0] - cx, q[1] - cy)
            if best is None or dd < best[0]:
                best = (dd, q)
        ux, uy = best[1][0] - cx, best[1][1] - cy
        face = max(lines, key=lambda i: d.on_line(i)[1][0] * ux + d.on_line(i)[1][1] * uy)
        for i in lines:
            a, b = d.side_line(i)
            n = math.hypot(b[0] - a[0], b[1] - a[1])
            d.paint(i, "mid", "AJEVD1" if i == face else "AJEVD2", ox=round(32 - n / 2), oy=0)


# G4: the round hall 96 (its middle 47, 95 under the roof-light) and its four pods 98, 110, 113, 115 (arches 111,
# 112, 114, 116) as the cloakroom: a coat rail on each pod's back wall, a short counter at one side of each arch
# (inside, the arch's way 64 clear), benches on the hall's outer wall; the roof-light as one pane in an iron frame
POD_BACKS = ((932, 88), (932, 152), (939, 112), (917, 116), (924, 128))
POD_COUNTERS = ((932, 24), (939, 200), (917, 200), (924, 40))     # a pod's back wall, along it: the counter's end


def g4(d):
    """(With the gate's things the four pods are the showcases of the finds, study27, and no cloakroom any more: Vadim,
    2026-12-22, "in those 4 pods I meant to be exponates"; the earlier maps' hall keeps its cloaks: GATE False.)"""
    if not GATE:
        for line, at in POD_BACKS:
            d.wall("coats", line, at, z=52)                 # (a pod is 128 high)
        for line, at in POD_COUNTERS:
            furn(d, "countershort", line, at)
    furn(d, "bench", 37)
    furn(d, "bench", 26)
    if not GATE:
        d.wall("plate_cloaks", 553, 128, z=96)               # CLOAKS on pod 113's outer wall, toward the hall's north
    for s in (95,):
        d.p.sectors[s]["textureceiling"] = "AJEVKR"
    d.painted.append(("G4", None, "sector 95's ceiling AJEVKR"))


# G5: the yard 40, 41, 103, 104, 105 as the gallery: benches at long intervals along its walls, nothing in its middle
def g5(d):
    furn(d, "bench", 186, 300)                               # the west wall (x 384, y 204)
    furn(d, "bench", 868, 240)                               # the east wall (y 528)
    furn(d, "bench", 867, 300)                               # (y 1076)


YARD_EAST = (877, 867, 881, 868, 873)                     # the yard's east wall, x 704, north to south (877, 881 posts)
SCALE_NORTH = 1408                                        # the gallery's north end (y): the scale's 0


def m3(d):
    """The gallery's east wall from its north end (y 1408) to its south (-128), 1536 long: AJEVSC laid by world
    position (column = 1408 - y), a tick every 64, a figure every 128 counting south."""
    for line in YARD_EAST:
        a, b = d.side_line(line)
        assert a[0] == b[0] == 704 and a[1] > b[1], (line, a, b)
        part = "mid" if "sideback" not in d.p.lines[line] else "bottom"
        d.paint(line, part, "AJEVSC", ox=SCALE_NORTH - a[1], oy=0)


# G6: the store 0 and its bays: a number stencilled over each bay's mouth (on the store's side, over the bay's
# lintel), a card index cabinet, the library ladder, a trolley of box files; nothing at doorway 1's mouth
# (where door 2 leaned, (544, 1600), before the Flip: kept clear as it was)
BAYS = (312, 313, 314, 316, 317, 318, 324,                # the north row, west to east
        325, 326, 386, 387,                               # the east side, north to south (327: the way east, no bay)
        384, 383, 380,                                    # the south side, east to west
        308, 310, 309,                                    # the west side, south to north
        311, 315, 643, 649, 319, 320, 321, 322, 323, 377, 378, 379, 381, 382, 385)    # the stacks' bays
SEALED = 316                                              # M4: bay 18 (x 1024..1152, y 2112..2176): nothing of play


def g6(d):
    idea = store()
    for n, line in enumerate(BAYS, 1):
        d.wall(f"bay{n}", line, None, z=92)
    BENCHLESS.clear()
    if idea == 0:
        furn(d, "cardcab", 252, 64)                           # the card index cabinet (y 1920, x 1024)
        d.wall("cardindex", 244, 64)                          # MAP11's wall of small drawers (y 1920, x 768)
        d.wall("ladder", 264, 40, z=0)                        # the ladder against a stack (y 1664, x 1320)
        d.against("trolley", 363, 64, r=20)                   # a trolley of box files (y 1472, x 1344)
    elif idea == 1:                                           # the fitters' shop
        W = walks()
        for n, line in enumerate(BAYS, 1):                    # a workbench in each bay with a back wall
            if BACKS.get(line) is not None and line != SEALED:
                bench(d, n, BACKS[line], W)
        furn(d, "trestles", 252, 74)                          # trestles and a plank (y 1920, x 1014: 10 west of the
                                                              # cabinet's place, 32 clear of view 87's camera)
        furn(d, "timberrack", 244, 64, solid=False)           # the timber rack (y 1920, x 768: the drawers' place); not
                                                              # solid, as it was (blocks 22 deep there cut a way, the check)
        furn(d, "partstrolley", 363, 64)                      # the parts trolley (y 1472, x 1344: the trolley's place)
        d.wall("plate_fitters", 252, 64, z=104)               # FITTERS over the trestles
        d.wall("notice_tools", 278, 64)                       # RETURN TOOLS TO THE BOARD (y 1920, x 1344)
    else:                                                     # the reading carrels
        furn(d, "cardcab", 252, 64)
        d.wall("cardindex", 244, 64)
        d.wall("plate_records", 252, 64, z=104)               # RECORDS over the card cabinet
        d.wall("notice_silence", 278, 64)                     # SILENCE (y 1920, x 1344)
        for n, line in enumerate(BAYS, 1):                    # a stool in each carrel, before its desk
            back = BACKS.get(line)
            if back is None or line == SEALED:
                continue
            (x, y), (nx, ny) = d.on_line(back, None)
            d.put("stool", "free", x + nx * STOOL_OUT, y + ny * STOOL_OUT, 0, 0, math.degrees(math.atan2(ny, nx)))


# idea 1's workbench: a body of sprites with fixed directions standing against the bay's back wall (gfx_eve27.BODY,
# tools/store27.zs), placed from the back wall's middle M, along it t, out of it into the bay n: the point (u, v) is
# M + u t + v n. The bench is BENCH_W long (u -56..56), BENCH_D deep (v 0..26), its top BENCH_H over the bay's floor;
# its solid part five unseen blocks (AjarEve27Solid, side 26) along it, so that nobody walks through it.
BENCH_THINGS = (    # by variant (the bay's number less 1, mod 3): the vice's end, what stands on the top, what is under it
    dict(vice=44, on=(("mallet", -12, 12), ("timber", 16, 10)), under=(("partsbox", -28), ("offcuts", 22))),
    dict(vice=-44, on=(("plane", 6, 12), ("gluepot", 28, 9)), under=(("partsbox", -26), ("drawers", 24))),
    dict(vice=44, on=(("timber", -22, 12), ("mallet", 18, 10)), under=(("offcuts", -24), ("partsbox", 26))),
)
BLOCKS = (-51, -25.5, 0, 25.5, 51)          # the unseen blocks' middles along the bench (u), each 13 out (v), r 13


BENCHLESS = []                              # (bay, why): bays of idea 1 with a back wall and no bench


def bench(d, n, back, W):
    """Bay n's workbench against its back wall `back`; none (BENCHLESS) where a test's place or walk (walks(), the
    check's) lies within WALK of its solid blocks: there the bay's floor stays as the tests have it."""
    import gfx_eve27 as G
    v = (n - 1) % 3
    (mx, my), (nx, ny) = d.on_line(back, None)
    tx, ty = -ny, nx
    an, at = math.degrees(math.atan2(ny, nx)), math.degrees(math.atan2(ty, tx))

    def P(u, w):
        return mx + tx * u + nx * w, my + ty * u + ny * w
    near = [(a, b) for u in BLOCKS for a, b in W if box_seg(P(u, 13), 13, a, b) < WALK]
    if near:
        BENCHLESS.append((n, f"a test's place {near[0][0]}" + ("" if near[0][0] == near[0][1] else f"-{near[0][1]}")))
        return
    W, D, H = G.BENCH_W, G.BENCH_D, G.BENCH_H
    d.body(f"top{v + 1}", *P(0, D / 2 + 0.5), H, an)     # (a flat sprite's picture runs across its angle)
    d.body("front", *P(0, D + 0.5), 0, an)
    d.body("back", *P(0, 1.5), 0, an)
    for s in (-1, 1):
        d.body("end", *P(s * (W / 2 - 0.5), D / 2 + 0.5), 0, at)
    d.body("shelf", *P(0, D / 2), 5, an)
    k = BENCH_THINGS[v]
    d.body("vice", *P(k["vice"], D - 2), H)
    for key, u, w in k["on"]:
        d.body(key, *P(u, w), H)
    for key, u in k["under"]:
        d.body(key, *P(u, D / 2), 6)
    for u in BLOCKS:
        x, y = P(u, 13)
        d.put(None, "solid", x, y, 0, 13, 0)


# the store's walls by the idea: every side of the archive place that look27 gave the stacks SK becomes the room's own
# wall AR (as laid: SK and AR are both 256 high, by world position), and the back wall of each bay one whole picture
BACKS = {}                     # a bay's mouth line -> its back wall's line (store_walls fills it)
STOOL_OUT = 22                 # a carrel's stool: this far out of the back wall (the desk is painted on it)


def back_wall(p, mouth):
    """The bay of mouth line `mouth` (its back side the bay): its back wall, the one-sided line of the bay 128 long
    parallel to the mouth, or None (a bay that opens through to a closet or the room east: no back wall)."""
    m = p.lines[mouth]
    bay = p.sides[m["sideback"]]["sector"]
    a, b = p.verts[m["v1"]], p.verts[m["v2"]]
    for i, l in enumerate(p.lines):
        if l is None or i == mouth or "sideback" in l or p.sides[l["sidefront"]]["sector"] != bay:
            continue
        c, e = p.verts[l["v1"]], p.verts[l["v2"]]
        cross = (b[0] - a[0]) * (e[1] - c[1]) - (b[1] - a[1]) * (e[0] - c[0])
        if abs(cross) < 1e-6 and round(math.hypot(e[0] - c[0], e[1] - c[1])) == 128:
            return i
    return None


def store_walls(p):
    """The store's bays in the idea's walls (nothing for idea 0: look27's stacks stay)."""
    import look27
    NOTES.clear()
    idea = store()
    BACKS.clear()
    if not idea:
        return None
    archive = {s for kind, secs in look27.PLACES.values() if kind == "archive" for s in secs}
    pics = A.STORE_BACKS[idea]
    stack, wall = look27.T(look27.STACK), look27.T(look27.ROWS["archive"][0])
    backs, open_bays = [], []
    for n, mouth in enumerate(BAYS, 1):
        i = back_wall(p, mouth)
        if i is None:
            open_bays.append(n)
            continue
        BACKS[mouth] = i
        sd = p.sides[p.lines[i]["sidefront"]]
        assert sd["texturemiddle"] == stack, (n, i, sd["texturemiddle"])
        sd["texturemiddle"] = pics[(n - 1) % len(pics)]      # one whole picture: from the line's start, top at the lintel
        sd["offsetx"], sd["offsety"] = 0, 0
        for q in ("offsetx_mid", "offsety_mid"):
            sd.pop(q, None)
        backs.append(n)
    sides = 0
    done = {p.lines[i]["sidefront"] for i in BACKS.values()}
    for l in p.lines:
        if l is None:
            continue
        for k in ("sidefront", "sideback"):
            if k not in l or l[k] in done:
                continue
            sd = p.sides[l[k]]
            if sd["sector"] not in archive:
                continue
            for q in ("texturetop", "texturemiddle", "texturebottom"):
                if sd.get(q) == stack:
                    sd[q] = wall
                    sides += 1
    NOTES.append(f"MAP27 the store: AJAR_STORE27={os.environ.get('AJAR_STORE27', '(unset: STORE)')}, idea {idea} "
                 f"({STORE_IDEAS[idea]}): {len(backs)} bays' back walls {'/'.join(pics)} (bays {backs}); no back wall "
                 f"in bays {open_bays} (they open through); {sides} sides of the stacks {stack} now {wall}")
    return True


def m4(d):
    """Bay 18 boarded across: the boards and SEALED BY ORDER on its mouth (the store's side), and two unseen blocks
    filling the bay behind them (nothing to see or have in it at either time; no test goes in)."""
    (x, y), (nx, ny) = d.on_line(SEALED, None)
    d.put("sealed", "wall", x + nx, y + ny, 2, 0, math.degrees(math.atan2(ny, nx)))
    for bx in (1056, 1120):
        d.put(None, "solid", bx, 2144, 0, 32, 0, why="M4's block: fills bay 18 behind its boards")


# G7: the store's east room 26 (with 27 to 30) as the reading room (72 high): the reading table with its lamp, two
# card cabinets, box files; nothing in the ways from doors 29 and 28
def g7(d):
    furn(d, "readtable", xy=(2210, 1472), angle=180, keep=26)  # the east side, its length along the wall x 2240
    furn(d, "cardcab", 1000, 248)                             # the north wall (x 2200)
    furn(d, "cardcab", 1002, 40)                              # the south wall (x 2200)
    furn(d, "boxfiles", 996, 120)                             # the box files on the middle block's south face
    d.wall("plate_reading", 997, 64, z=36)                    # READING ROOM on its east face


# G8: the south-east hall 62 (and 73, the aisle 84, the steps 90 to 94) as the trials hall: instrument stands along
# the south wall, a bench on the west, the blackboard on the west wall too (since the second version's gate the east
# wall is the row and the burst wall's alcove: map_vacant.ROW_LINE, HOLE_LINE), the caution notice between the booths;
# its middle and its east side empty (the tenant's way in)
def g8(d):
    for x in (1200, 1400, 1600):
        d.stand("instrument", x, -850, r=12)
    furn(d, "bench", 415)
    d.wall("blackboard", 398, 384, z=34, scale=75)
    sign(d, "tests", 476, 128)
    d.wall("plate_trials", 398, 256, z=120)


BOOTHS = {"A": (88, 477, 480), "B": (86, 478, 484)}       # M5: closet sector, back wall, west wall


def m5(d):
    """The closets 88 and 86 as booths A and B: a large stencilled letter on each back wall, high (seen through the
    arch from the hall), the same instrument on its stand inside each, and the booth's plate."""
    for ch, (sec, back, side) in BOOTHS.items():
        d.wall(f"letter{ch}", back, None, z=120)
        (x, y), _ = d.on_line(back, None)
        d.stand("instrument", x, y - 22, r=10, why=f"booth {ch}'s instrument: at the back, nothing behind it")
        d.wall(f"booth{ch}", side, 60, z=72)


# G9: the cross hall 58, its lobby 60 (61) and the small room 70 (71, 72): benches along the cross hall's west arm,
# a glass display case in the lobby; room 70 keeps id's four green pillars
def g9(d):
    furn(d, "bench", 448, 420)                                # x 576, y -1500
    furn(d, "bench", 448, 160)                                # y -1760
    furn(d, "case", 593, 96)                                  # the lobby's south wall (x 160)


# False: the eve's house without the gate's own things (the frame S, the fire door 166, the finds and the photographs in
# the round hall's pods): the parts taken into the earlier maps (map_parts.eve: MAP11's wing is this house)
GATE = True


def m6(d):
    """Room 70's east wall between the pillars (x 1792, y -1280): FOUR COLUMNS. / FOUND ON THE SITE."""
    d.wall("brassplate", 685, None, z=52)


# G10: the console room 55 (54, 56, 57, 59, 100, 101) as the control room: the switchboard and the chart recorder
# on the west wall, instrument cabinets on the east, a desk on the steps by the console; the lift 59 clear
def g10(d):
    furn(d, "switchboard", 500, 300)
    sign(d, "recorder", 500, 180)
    furn(d, "cabinet", 504, 64)
    furn(d, "cabinet", 504, 150)
    furn(d, "deskbare", xy=(200, -110), angle=270)
    d.wall("plate_control", 501, 96, z=120)


# G11: the octagon 158 (157, 160 to 166) as the waiting hall: a bench on two walls, the floor open
def g11(d):
    furn(d, "bench", 59, 144)                                 # the north wall (y -256)
    furn(d, "bench", 45, 96)                                  # the east wall (x -256)


LIT = ((-704, -792), (-448, -992))                         # M7: the octagon's lit squares 157, 163 (their middles)


def m7(d):
    for x, y in LIT:
        d.stand("palm", x, y, r=12, why="a palm in its tub under a lit square (a set piece of a wide room)")


# G12: the cellars 117, 118, 109 and the way 150 to 156 as the boiler house: two boilers, the coal heap, oil drums,
# pipes, the workbench and the boiler house's notices; the cave 167..185 (the found door's) left as it is
def g12(d):
    d.against("boiler", 580, None, r=28)                      # the round cave 109's east wall
    d.against("boiler", 150, None, r=28)                      # its south-east wall
    furn(d, "coal", 152)                                      # its west wall
    sign(d, "boilerhouse", 533)
    sign(d, "goggles", 149)
    sign(d, "furnace", 532)
    furn(d, "lathe", 147)
    furn(d, "drums", 577)                                     # 118's north wall
    # the way 117: the feed from the cistern (g3) along its whole west side, from the doorway to the walk (line 117)
    # to the doorway into the cellar 118 (line 155), the drums' and the boilers' side; the workbench on its east
    pipe_run(d, "the way 117", WAY_RUN, B.RUN_Z["way"], start=12, end=12, flow=-1,
             valves=((0, 60), (6, 90)), flows=((2, 130), (4, 128)))
    furn(d, "workbench", 569)
    run27(d)


# The big run (Vadim's MAP23 card BIG RUN / TINY; PLAN.md, "MAP27: the keepers' things on the eve, as built"): the
# cellar's cave is the run, shut off from the way in by a front of MAP23's planks (gfx_run27) from the cave's north
# wall to its south one, its keepers' side at x RUN_X: 72 clear from there to the east wall, the way to the bay. The
# gate, 88, right before the mouth, stands open, its leaf folded back on the run's side of the front. In the way: one
# row of blocks from RUN_X to 16 west of it, 10 between two (nothing walks through). AFTER the still house keeps it
# all, dusty (G12 is one of map_vacant.KEEP_ROWS); with Doom out map27.zs TornRun puts the torn front there.
RUN_X, RUN_N, RUN_S = -1256, -1237, -1856          # the front's face to the keepers; the cave's walls there
RUN_GATE = (-1440, -1352)                          # the gate: the mouth's own width
RUN_SECS = (179, 183)                              # the cave
RUN_WHY = "the run's front: it divides the cave, its gate 88 wide (map27test.zs MODE 39 walks both ways)"


def run27(d):
    src = open(os.path.join(HERE, "..", "src/zscript/map27.zs")).read()
    assert int(re.search(r"\bTORN_S = (\d+)", src).group(1)) == B.PART_OF["torn_s"], "map27.zs ETorn: not gfx_eve27body.PARTS' numbers"
    e, w = RUN_X - 1, RUN_X - 9                    # its two faces, planks and posts flush (no slit beside a post)
    s, n = RUN_GATE

    def panel(key, y, faces=(0, 180)):
        for a in faces:
            d.part(key, e if a == 0 else w, y, 0, a)
        d.part("run_cap", RUN_X - 5, y, R27.H, 0, width=100 * B.part(key).w / R27.PANEL)

    def post(y, faces=(0, 180)):
        for a in faces:
            d.part("run_post", e if a == 0 else w, y, 0, a)
    # south of the gate: its post, six panels, five posts between them, one at the wall
    pitch = (s - 5 - (RUN_S + 5)) / 6
    for i in range(7):
        post(s - 5 - i * pitch)
        if i < 6:
            panel("run_panel", s - 5 - (i + 0.5) * pitch)
    # north of it: the leaf lies on the run's side of its first 88
    post(n + 5, (0,))
    panel("run_panel", n + 10 + 29, (0,))
    post(n + 73, (0,))
    d.part("run_panel37", e, (n + 78 + RUN_N) / 2, 0, 0)
    d.part("run_panel27", w, RUN_N - 13.5, 0, 180)
    d.part("run_cap", RUN_X - 5, (n + 78 + RUN_N) / 2, R27.H, 0, width=100 * 37 / R27.PANEL)
    # the gate: its two jambs, the beam over it, the leaf (its hinges at the north jamb)
    d.part("run_post", RUN_X - 5, n, 0, 270)
    d.part("run_post", RUN_X - 5, s, 0, 90)
    mid = (s + n) / 2
    for a, x in ((0, e), (180, w)):
        d.part("run_beam", x, mid, R27.POST_H, a)
    d.part("run_beamunder", RUN_X - 5, mid, R27.POST_H, 0)
    for a, y in ((90, n + 10), (270, s - 10)):
        d.part("run_beam", RUN_X - 5, y, R27.POST_H, a, width=8)
    lx = w - 2                                     # the leaf's back; 5 thick
    d.part("run_leaf", lx - 5, n + 44, 0, 180)
    d.part("run_leafend", lx - 2.5, n, 0, 270)
    d.part("run_leafend", lx - 2.5, n + 88, 0, 90)
    d.part("run_cap", lx - 2.5, n + 44, R27.H, 0, width=100 * 88 / R27.PANEL)
    # MAP23's card, at MAP23's height, by the gate on the side to the bay
    d.part("run_card", e + 1, s - 10 - 6 - 26, R27.CARD_Z, 0)
    # in the way
    for a, b in ((n, RUN_N), (RUN_S, s)):
        k = max(2, math.ceil((b - a - 16) / 26) + 1)
        for i in range(k):
            d.put(None, "solid", RUN_X - 8, a + 8 + i * (b - a - 16) / (k - 1), 0, 8, 0, why=RUN_WHY)



WAY_RUN = (572, 573, 571, 570, 564, 565, 566)     # from the doorway into 118 (x -1744, y 128) to the walk's (-1560, 1208)


# G13: the exit's rooms 141 to 148 as the offices: a desk, a coat stand, filing, the output chart, the plate; nothing
# near the Flip's lean (-1344, -880; door 1's before it), nothing in XB's way or the passage to the night room
def g13(d):
    furn(d, "desk", 711, 110)                                 # against the west wall (x -1472, y -1106), standing out of it
    d.stand("coatstand", -1460, -1200, r=10)
    furn(d, "filing", 702, 52, z=2)                           # (52, not 48: its end clear of the west wall, its blocks
                                                              # 96 from the Flip's lean)
    sign(d, "output", 711, 260)
    d.wall("plate_offices", 702, 150, z=120)


ROW_FN = dict(G1=g1, G2=g2, G3=g3, G4=g4, G5=g5, G6=g6, G7=g7, G8=g8, G9=g9, G10=g10, G11=g11, G12=g12, G13=g13,
              M1=m1, M2=m2, M3=m3, M4=m4, M5=m5, M6=m6, M7=m7)
# each row's sectors (id's), for the check: a row's things stand in its own
ROW_SECTORS = {
    "G1": (134, 135, 136, 137, 138, 125, 126, 127, 128, 129, 130, 131, 132, 133, 123, 124),
    "G2": (24, 46), "M1": (24,),
    "G3": (139, 127, 140, 119, 120, 121, 122), "M2": (127,),
    "G4": (96, 47, 95, 98, 110, 113, 115, 111, 112, 114, 116),
    "G5": (40, 41, 103, 104, 105), "M3": (40, 41, 103, 104, 105),
    "G6": (0,) + (20, 21, 17, 18, 2, 3, 4, 1, 10, 33, 32, 83, 82, 77, 45, 23, 22, 19, 16, 53, 13, 14, 7, 9, 8, 11,
                  50, 36, 51, 38, 39, 35),
    "M4": (0, 18),
    "G7": (26, 27, 28, 29, 30),
    "G8": (62, 73, 84, 90, 91, 92, 93, 94, 86, 87, 88, 89), "M5": (86, 88),
    "G9": (58, 60, 61, 70, 71, 72), "M6": (70,),
    "G10": (54, 55, 56, 57, 59, 100, 101),
    "G11": (157, 158, 160, 161, 162, 163, 164, 165, 166), "M7": (157, 163),
    "G12": (117, 118, 109, 156, 150, 155, 154, 153, 167, 168, 169, 170, 171, 173, 179, 180, 183, 184, 185),
    "G13": (141, 142, 143, 144, 145, 146, 147, 148),
    "D": (54, 55, 56, 57, 96, 98, 110, 113, 115),      # the finds in the round hall's pods and on one's outer wall, the
                                               # log page in the study (study27)
}


def dress(p, doors):
    """The eve's house piece p, its things by the switch, and the study (study27, always). Then check()."""
    on = setting()
    d = Dress(p)
    BODIES.clear()
    RUNS.clear()
    for r in ROWS:
        if r in on:
            d.row = r
            ROW_FN[r](d)
    d.row = "D"
    if GATE:
        study27(d, "G10" in on)                 # (the log page lies on G10's desk: with G10 off, no page)
    check(d, doors)
    rows = [t for t in d.placed if t["row"] != "D"]          # (the study: its own line below)
    solid = sum(1 for t in rows if t["kind"] == "solid")
    if BENCHLESS:
        NOTES.append(f"MAP27 the store: no bench in bays {', '.join(f'{n} ({why})' for n, why in BENCHLESS)}")
    NOTES.append(f"MAP27 the eve's things: AJAR_THINGS27={os.environ.get('AJAR_THINGS27', '(unset: the table)')}; "
                 f"rows on {', '.join(r for r in ROWS if r in on)}; {len(rows)} things ({solid} solid), "
                 f"{len(d.painted)} paints; the check: clear")
    mine = [t for t in d.placed if t["row"] == "D"]
    lx, ly, _a, ls = study_lean()
    NOTES.append(f"MAP27 the study: the keepers' {len(KEEPERS)} things and {sum(1 for t in mine if t['kind'] == 'thing')} of Doom's on plinths, the "
                 f"switch and the marble block on pallets ({len(STUDY)} tags); the finds' table with "
                 f"{sum(1 for t in mine if t['kind'] == 'free' and t['key'] not in KEEPERS)} finds; "
                 f"{'the log page' if any(t['kind'] == 'log' for t in mine) else 'no log page (G10 off)'}; "
                 f"{len(mine)} things ({sum(1 for t in mine if t['kind'] == 'solid')} solid); the gate's left leaf "
                 f"hangs in S at ({lx}, {ly}) (sector {ls}); the check: clear")
    NOTES.append(f"MAP27 the eve's furniture: {len(BODIES)} bodies ("
                 + ", ".join(f"{k} {sum(1 for b in BODIES if b[1] == k)}" for k in dict.fromkeys(b[1] for b in BODIES))
                 + f"), {sum(1 for t in rows if (t['key'] or '') in B.KIND_OF)} parts of AJEP..")
    for row, what, lines, a, b, n in RUNS:
        NOTES.append(f"MAP27 {row}'s feed along {what}: lines {', '.join(map(str, lines))}, from {a} to {b} (MAP10's), "
                     f"{n} long, turning into the wall at both ends")
    return d


# === the check ====================================================================================================
TESTS = "src/zscript/map27test.zs"
HERE = os.path.dirname(os.path.abspath(__file__))
CLEAR = 96                       # from a hinge doorway, a door's lean, a lift, the ten-year frame, the found door's bay
WAY = 64                         # every way stays this wide: a walker this wide goes wherever it went before
FAT_WINDOW, FAT_STEP = 192, 4    # (fat_split: how far round a solid thing it looks, and how finely)
WALK = 32                        # a solid thing's square from a test's walk


def nearest(a, b, q):
    dx, dy = b[0] - a[0], b[1] - a[1]
    n2 = dx * dx + dy * dy
    t = 0 if n2 == 0 else max(0, min(1, ((q[0] - a[0]) * dx + (q[1] - a[1]) * dy) / n2))
    return (a[0] + dx * t, a[1] + dy * t)


def seg_dist(a, b, q):
    n = nearest(a, b, q)
    return math.hypot(n[0] - q[0], n[1] - q[1])


def box_seg(c, r, a, b):
    """The distance from the square (centre c, half side r) to the segment a-b (0: they meet)."""
    best = 1e9
    n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 2))
    for k in range(n + 1):
        q = (a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n)
        dx, dy = max(abs(q[0] - c[0]) - r, 0), max(abs(q[1] - c[1]) - r, 0)
        best = min(best, math.hypot(dx, dy))
    return best


def fat_split(c, walls, solids):
    """Does the solid things' standing cut a way WAY wide near c? Round c (FAT_WINDOW each way, on a grid of
    FAT_STEP) the places where a walker WAY wide fits, without the things and with them: any part of the first that
    falls in two (more than a sliver each) has lost a way. Returns what was cut, or None."""
    R = WAY / 2 - 0.5
    n = 2 * FAT_WINDOW // FAT_STEP + 1
    x0, y0 = c[0] - FAT_WINDOW, c[1] - FAT_WINDOW
    free = bytearray([1]) * (n * n)

    def mark(arr, bx0, by0, bx1, by1, dist):
        i0, i1 = max(0, int((bx0 - R - x0) // FAT_STEP)), min(n - 1, int((bx1 + R - x0) // FAT_STEP) + 1)
        j0, j1 = max(0, int((by0 - R - y0) // FAT_STEP)), min(n - 1, int((by1 + R - y0) // FAT_STEP) + 1)
        for j in range(j0, j1 + 1):
            for i in range(i0, i1 + 1):
                if arr[j * n + i] and dist((x0 + i * FAT_STEP, y0 + j * FAT_STEP)) < R:
                    arr[j * n + i] = 0

    lo, hi = (x0 - WAY, y0 - WAY), (x0 + 2 * FAT_WINDOW + WAY, y0 + 2 * FAT_WINDOW + WAY)
    for a, b in walls:
        if max(a[0], b[0]) < lo[0] or min(a[0], b[0]) > hi[0] or max(a[1], b[1]) < lo[1] or min(a[1], b[1]) > hi[1]:
            continue
        mark(free, min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]),
             lambda q, a=a, b=b: seg_dist(a, b, q))
    with_things = bytearray(free)
    for o in solids:
        r = o["r"]
        if abs(o["x"] - c[0]) > FAT_WINDOW + r + WAY or abs(o["y"] - c[1]) > FAT_WINDOW + r + WAY:
            continue
        mark(with_things, o["x"] - r, o["y"] - r, o["x"] + r, o["y"] + r,
             lambda q, o=o, r=r: math.hypot(max(abs(q[0] - o["x"]) - r, 0), max(abs(q[1] - o["y"]) - r, 0)))

    def parts(arr, within=None):
        seen = bytearray(n * n)
        out = []
        for k in range(n * n):
            if not arr[k] or seen[k] or (within is not None and within[k] != within_id):
                continue
            stack, part = [k], []
            seen[k] = 1
            while stack:
                m = stack.pop()
                part.append(m)
                i, j = m % n, m // n
                for mm in ((m - 1) if i else -1, (m + 1) if i < n - 1 else -1, (m - n) if j else -1, (m + n) if j < n - 1 else -1):
                    if mm >= 0 and arr[mm] and not seen[mm] and (within is None or within[mm] == within_id):
                        seen[mm] = 1
                        stack.append(mm)
            out.append(part)
        return out

    label = [0] * (n * n)
    for k, part in enumerate(parts(free), 1):
        for m in part:
            label[m] = k
    SLIVER = 48
    for within_id in set(label) - {0}:
        pieces = [q for q in parts(with_things, label) if len(q) >= SLIVER]
        if len(pieces) > 1:
            where = [(round(x0 + (q[0] % n) * FAT_STEP), round(y0 + (q[0] // n) * FAT_STEP)) for q in pieces]
            return f"{len(pieces)} parts, at {where}"
    return None


def walks():
    """The tests' walks on the eve and AFTER in MAP10's coordinates (map27test.zs: Go's and the paths' strings, the
    arches' walks, every E(x, y)), as segments; the Chasm's (GoK, PitFall, the ledges: MAP24's own) left out."""
    out = []
    src = open(os.path.join(HERE, "..", TESTS)).read()
    for ln in src.splitlines():
        if re.search(r"GoK\(|PitFall\(|PoseK\(|string Ledge|LedgeBack\(\)|Ledge\(\)", ln):
            continue
        for s in re.findall(r'"((?:-?\d+,-?\d+;)+-?\d+,-?\d+)"', ln):
            pts = [tuple(int(v) for v in q.split(",")) for q in s.split(";")]
            out += list(zip(pts, pts[1:]))
        for m in re.finditer(r"\bArch\(\"\w+\", (-?\d+), (-?\d+), (-?\d+), (-?\d+)\)", ln):
            x1, y1, x2, y2 = map(int, m.groups())
            out.append(((x1, y1), (x2, y2)))
        for m in re.finditer(r"\bE\((-?\d+), (-?\d+)\)", ln):
            q = (int(m.group(1)), int(m.group(2)))
            out.append((q, q))
    return out


def point_in(d, sec, q):
    """Is q (MAP10's) in sector sec of the piece (by its lines' sides)?"""
    p = d.p
    inside = False
    for l in p.lines:
        if l is None:
            continue
        ss = [p.sides[l[k]]["sector"] for k in ("sidefront", "sideback") if k in l]
        if sec not in ss or ss.count(sec) == 2:
            continue
        a, b = d.v(l["v1"]), d.v(l["v2"])
        if (a[1] > q[1]) != (b[1] > q[1]):
            x = a[0] + (q[1] - a[1]) * (b[0] - a[0]) / (b[1] - a[1])
            if x > q[0]:
                inside = not inside
    return inside


def check(d, doors):
    """Every placed thing in its row's sectors and under its ceiling, CLEAR from what must stay clear, a solid one's square WALK from every
    test's walk and leaving between itself and any wall or solid thing no way, or one WAY wide. Raises on a breach."""
    import map_vacant as V
    p = d.p
    bad = []
    lines = [(i, l) for i, l in enumerate(p.lines) if l is not None]

    def seg(i):
        l = p.lines[i]
        return d.v(l["v1"]), d.v(l["v2"])

    keep = []                                             # (what, a, b): segments to keep CLEAR from
    for n, dr in doors.items():
        for k in ("frame", "far"):
            if k in dr:                                   # (2: the Flip's PINK side, a far face alone: map_vacant.FACES)
                keep.append((f"hinge doorway {n}'s {k} {dr[k]}", *seg(dr[k])))
    for n, (x, y, *_r) in V.LEAN.items():
        keep.append((f"door {n}'s lean", (x, y), (x, y)))
    tx, ty, *_r = V.TEN_LEAN
    keep.append(("the ten-year door's lean", (tx, ty), (tx, ty)))
    if GATE:
        keep.append(("the frame S", *V.S_MOUTH))
    keep.append(("the ten-year frame", (-1360, 2048), (-1296, 2048)))
    keep.append(("the row's mouths", (1984, V.ROW_TOP - 384), (1984, V.ROW_TOP)))
    keep.append(("the burst wall's hole", (1984, V.HOLE[1]), (1984, V.HOLE[3])))
    for x in (1820, 1900):                                # the tenant's way in: its box (256) from the row's middle west
        keep.append(("the tenant's way in", (x, V.ROW_TOP - 384), (x, V.ROW_TOP)))
    lift_secs = set(V.LIFT_SECTORS)
    for i, l in lines:
        ss = {p.sides[l[k]]["sector"] for k in ("sidefront", "sideback") if k in l}
        if ss & lift_secs or i in V.LIFTS or i in V.BLOCK25:          # (AFTER's lifts, the block 25 among them: kept
            keep.append((f"a lift or the block 25 (line {i})", *seg(i)))  # clear on the eve too, inert as they are)
    for (x1, y1, x2, y2) in V.PASSAGES + ((V.NIGHT[0], V.NIGHT[1], V.NIGHT[0] + 320, V.NIGHT[1] + 256), V.FOUND_ROOM):
        for t in d.placed:
            if min(x1, x2) - CLEAR <= t["x"] <= max(x1, x2) + CLEAR and min(y1, y2) - CLEAR <= t["y"] <= max(y1, y2) + CLEAR:
                bad.append(f"{t['row']} {t['key']} at ({t['x']:.0f}, {t['y']:.0f}): by the night room, its passage or the found room")
    W = walks()

    def barring(i, l):
        """Is line i a wall to a walker (one-sided, blocking, a step over 24, or under 56 to stand)?"""
        if "sideback" not in l or l.get("blocking"):
            return True
        a, b = p.sectors[p.sides[l["sidefront"]]["sector"]], p.sectors[p.sides[l["sideback"]]["sector"]]
        if a is b:
            return False
        if abs(a["heightfloor"] - b["heightfloor"]) > 24:
            return True
        return min(a["heightceiling"], b["heightceiling"]) - max(a["heightfloor"], b["heightfloor"]) < 56

    walls = [seg(i) for i, l in lines if barring(i, l)]
    solids = [t for t in d.placed if t["kind"] == "solid"]
    for t in d.placed:
        c = (t["x"], t["y"])
        name = f"{t['row']} {t['key'] or 'block'} at ({t['x']:.0f}, {t['y']:.0f})"
        home = [s for s in ROW_SECTORS[t["row"]] if point_in(d, s, c)]
        if not home:
            bad.append(f"{name}: not in its row's sectors")
        else:
            S = p.sectors[home[0]]
            if t["z"] + t["h"] > S["heightceiling"] - S["heightfloor"]:
                bad.append(f"{name}: {t['z'] + t['h']:.0f} high in sector {home[0]}, "
                           f"{S['heightceiling'] - S['heightfloor']} to its ceiling")
        for what, a, b in keep:
            if home and home[0] in RUN_SECS and what.startswith("hinge doorway 3's"):
                continue                              # (id's walls 725 and 719 between: the cave's north wall, no way)
            g = box_seg(c, t["r"], a, b)
            if g < CLEAR:
                bad.append(f"{name}: {g:.0f} from {what} (< {CLEAR})")
        if t["kind"] != "solid":
            continue
        for a, b in W:
            g = box_seg(c, t["r"], a, b)
            if g < WALK:
                bad.append(f"{name}: {g:.0f} from a test's walk {a}-{b} (< {WALK})")
        if not t["why"]:
            cut = fat_split(c, walls, solids)
            if cut:
                bad.append(f"{name}: a way 64 wide cut ({cut})")
    if bad:
        raise ValueError("MAP27 the eve's things, the check:\n  " + "\n  ".join(bad))
    return True


# === the study (PLAN.md, "MAP27: the study, Doom's own things (Vadim, 2026-12-07; a board, nothing merged)") ======
# How The Chasm's door is shown to lead to another world, Doom's (Vadim, 2026-12-07: "this should be some doom
# artefacts. Pillar, standard doom switch, something like that. Not clocks or something that never appeared in doom.";
# his pick on the board the same day: everything, log 1, the switch SW1COMP). The Chasm's door leans in the console
# room 55 (id's sectors 54 to 57, behind id's door 69, an arch: line 516 on its east), not in the cave: against the
# west wall, facing the way in. Since the gate (stages (b) and (c)) The Chasm's door is the gate's three leaves, and
# the left one, L, leans here in its place (map_vacant.LEAN[8]: the one place that says so). Before it, on the north
# side of the
# way from the arch to the door, Doom's own things that the Institute brought back through it, each on a plinth of the
# Institute's make with its numbered tag on the plinth's front edge (STUDY: in the tags' order), all facing that way:
# a row of three nearest it (the techno lamp, its light on the door; the barrel; the skull pillar), two behind them,
# between (the tall green firestick, the tall green pillar), and at the back the short blue firestick and the switch
# on its pallet. Plinths 40 square and 12 high (gfx_study27), the switch's pallet 80 by 32; 72 clear between any two
# and between the rows, so that a way 64 wide still runs between them wherever one ran (eve27's check, on its grid of
# 4: the room's north end, its steps and the desk, stay reached); the way from the arch to the door is clear, 64
# before the door. A row or an arc before the door itself does not fit: it stands 72 north of the lift 59 (line 946, y
# -768), and eve27's check keeps everything 96 from the lift and from the door's lean, so the floor south of y -672
# and within 96 of the door is bare; east of the door is the way in. The log page lies on the room's desk (G10's
# deskbare, at (200, -110) on the steps 57), read by USE.
STUDY_FLAG_SECTOR = 134                   # the eve's start room: its user_study27 (1: built) and user_doorleanx,
                                          # user_doorleany (where The Chasm's door leans: the tests, study27.zs Lean)
STUDY_FACE = 270                          # the plinths' fronts and tags: south, to the way in
# SINCE 2026-12-22 (PLAN.md, "MAP27: Doom's part follows its door, the second rough version") the finds stand in the four
# pods of the round hall 96 (Vadim: "in those 4 pods I meant to be exponates"), each pod a showcase, its things facing
# its opening: 113 (south) the skull pillar, the green firestick and the green pillar; 115 (east) the barrel and the
# marble block; 98 (west) the lamp and the blue firestick; 110 (north) the finds' table. The switch's slab (138 on its
# pallet, a pod is 128) stands against pod 110's outer south wall, facing the way in from the octagon, the two
# photographs of the site on the wall at its two sides. The study keeps G10's desk and the log page. The paragraph above tells how they stood at first.
# SINCE 2026-12-23 (PLAN.md, "MAP27: the keepers' things on the eve, as built") the keepers' three things of MAP23's
# specimen room are 1 to 3, in one pod side by side as they stand there: 113, whose three went to the red pillar's
# place between the lamp and the blue firestick (98) and to the two sides of the finds' table (110, across the hall
# from the keepers', with the skull, 11, theirs too). The site's ten are 4 to 10 and 12 to 14. (number, thing, x, y,
# facing); a pod's things: 113 1 2 3; 98 9 6 4 and 110 7 13 14 11 8 from the left as seen; 115 12 5; the switch 10.
STUDY = ((1, "collar", -688, 658, 270), (2, "horn", -608, 658, 270), (3, "prints", -528, 658, 270),
         (4, "lamp", -84, 592, 180), (5, "barrel", -1128, 604, 0), (6, "skullcol", -84, 648, 180),
         (7, "greentorch", -512, 230, 90), (8, "greencol", -704, 230, 90),
         (9, "bluetorch", -84, 704, 180), (10, "switch", -608, 174, 270),
         (12, "marble", -1128, 682, 0))
KEEPERS = ("collar", "horn", "prints")    # MAP23's: tools/gfx_spec23.py's pictures (AJYC), tools/spec23.py's way to stand
CASE = "a pod, a showcase: nothing behind the finds"
# the photographs: id's line (pod 110's outer south wall), along it, over the floor
STUDY_PHOTOS = (("sitephoto", 389, 48, 44), ("sitephoto2", 389, 208, 44))
# Vadim's second word (the same day: "I liked Lost Soul and some doom signs from the last version though. We can leave
# them. So they're on the table, and some bigger ones (like pillars, or fragments of walls) nearby in the study
# room."): the last board's trestle table, a body, where it stood (against the dais's east wall, line 505, x 256, its
# middle at y -232; sector 56, floor 16), with the small things on it behind their cards, then 9 to 11 (gfx_study27.FINDS);
# and the marble block (8, a fragment of a wall, as the switch is) on its pallet on the dais's west side. The dais
# (56) is a band round the steps 57: wide only at its two walls, so it holds the table at one and one block at the
# other; a second new fragment has no room (72 clear) on the floor or the dais.
STUDY_TABLE = (-608, 226, 90)             # its middle (pod 110's back wall, line 932, y 208), facing the pod's opening
STUDY_TABLE_BLOCKS = ((-50, -17, 17, 50), 16)   # four unseen solid blocks r 16 along it
STUDY_DESK = (200, -110)                  # G10's deskbare's middle (eve27.g10); the page on it, a little east
STUDY_PAGE = (12, -2)                     # (along the desk, out of its back's middle line)
STUDY_SECTORS = (54, 55, 56, 57)


def study_lean():
    """Where the study's subject leans on the eve (MAP10's x, y, facing, sector): since the gate (stages (b) and (c))
    the gate's left leaf L, map_vacant.LEAN[8], where The Chasm's door (door 5, no more) leaned."""
    import map_vacant as V
    return (*V.S_AT, V.S_SEC)         # (since 2026-12-21 hung in the frame S)


def _sput(d, kind, key, x, y, z=0, angle=0, args=(), h=1):
    """One of the study's things (src/zscript/study27.zs; gfx_study27.EDNUMS) at (x, y) of MAP10's, its foot (a
    flat one: its middle) z over the floor."""
    import gfx_study27 as S
    t = dict(x=float(round(x + d.p.dx, 1)), y=float(round(y + d.p.dy, 1)), type=S.EDNUMS[kind],
             angle=int(round(angle)) % 360, **EVERY)
    for i, a in enumerate(args):
        t[f"arg{i}"] = a
    if z:
        t["height"] = float(round(z, 1))
    d.p.things.append(t)
    d.placed.append(dict(row=d.row, key=key, kind=kind, x=x, y=y, z=z, r=0, h=h, why=None))


def _box(d, x, y, W, D, H, top, front, back, end, z=0, front_kind="wall", face=STUDY_FACE):
    """A box standing at (x, y) (its middle), facing `face`: its top lying at z + H, its front, back and ends
    upright (each 0.5 inside its edge, as eve27.furn's), each facing out of the box as furn's parts do (its picture
    reads as drawn from the side it faces). Returns P(u, v): along the front (u) and out of it (v)."""
    from spec23 import _art
    a = math.radians(face)
    nx, ny = round(math.cos(a), 9), round(math.sin(a), 9)
    tx, ty = -ny, nx
    an, at_ = face, math.degrees(math.atan2(ty, tx))

    def P(u, v):
        return x + tx * u + nx * v, y + ty * u + ny * v

    _sput(d, "flat", top, *P(0, 0), z + H, an, _art(top)[0])
    _sput(d, front_kind, front, *P(0, D / 2 - 0.5), z, an, *_art(front))
    _sput(d, "wall", back, *P(0, -D / 2 + 0.5), z, an + 180, *_art(back))
    for s in (-1, 1):
        _sput(d, "wall", end, *P(s * (W / 2 - 0.5), 0), z, at_ if s > 0 else at_ + 180, *_art(end))
    return P


def study27(d, page=True):
    """The finds in the round hall's pods: the keepers' things and Doom's on their plinths with their tags, the switch and
    the marble on pallets, the table's three; the page on the study's desk."""
    import gfx_spec23 as G
    import gfx_study27 as S
    from spec23 import _art
    lx, ly, _a, _s = study_lean()
    for n, key, x, y, face in STUDY:
        if key in ("switch", "marble"):
            P = _box(d, x, y, S.PALLET_W, S.PALLET_D, S.PALLET_H, "pallet_top", "pallet_side", "pallet_side", "pallet_end",
                     face=face)
            for u in (-24, 0, 24):                       # (the pallet's 80 by 32: three blocks, unseen)
                d.put(None, "solid", *P(u, 0), 0, 16, why=CASE)
            if key == "switch":
                _box(d, x, y, S.SLAB_W, S.SLAB_D, S.SLAB_H, "slab_top", "slab_sw1", "slab_back", "slab_end",
                     z=S.PALLET_H, front_kind="switch", face=face)
            else:
                _box(d, x, y, S.MARBLE_W, S.MARBLE_D, S.MARBLE_H, "marble_top", "marble_face", "marble_back",
                     "marble_end", z=S.PALLET_H, face=face)
            depth, top = S.PALLET_D, S.PALLET_H
        else:
            P = _box(d, x, y, S.PLINTH_W, S.PLINTH_W, S.PLINTH_H, "plinth_top", "plinth_side", "plinth_side", "plinth_side",
                     face=face)
            d.put(None, "solid", x, y, 0, S.PLINTH_W // 2, why=CASE)
            depth, top = S.PLINTH_W, S.PLINTH_H
            if key not in KEEPERS:
                k = S.THING_OF[key]
                _sput(d, "thing", key, x, y, S.PLINTH_H, face, (k,), S.THINGS[k][5])
        _sput(d, "wall", f"tag{n}", *P(0, depth / 2 - 2), top, face, (S.index(f"tag{n}"),), S.TAG_H)
        if key in KEEPERS:                               # as spec23._row: the card on the plinth's front, then the thing at
            card, h = _art(f"card{n}")                   # the plinth's very middle, after its top in the list
            _sput(d, "wall", f"card{n}", *P(0, depth / 2 + 0.3), (top - h) / 2, face, card, h)
            if key == "prints":
                _box(d, x, y, G.REST_W, G.REST_D, G.REST_H, "rest_top", "rest_side", "rest_side", "rest_end", z=top, face=face)
                _box(d, x, y, G.SLAB_W, G.SLAB_D, G.SLAB_H, "print_top", "print_front", "print_back", "print_end",
                     z=top + G.REST_H - 1, face=face)
            else:
                _sput(d, "free", key, x, y, top, face, *_art(key))
    # the finds' table, its cards on its top; on it the finds, each behind its card: 13, 14, 11 from the left as seen
    tx_, ty_, tf = STUDY_TABLE
    P = _box(d, tx_, ty_, S.FT_W, S.FT_D, S.FT_H, "ft_top27", "ft_front", "ft_back", "ft_end", face=tf)
    us, r = STUDY_TABLE_BLOCKS
    for u in us:
        d.put(None, "solid", *P(u, 0), 0, r)
    for i, (key, _n, _w, sc) in enumerate(S.FINDS):
        _sput(d, "free", key, *P((i - (len(S.FINDS) - 1) / 2) * S.FT_STEP, 1), S.FT_H, tf, (S.index(key), sc),
              S.height(key))
    for key, ln, at, z in STUDY_PHOTOS:
        d.wall(key, ln, at, z=z, scale=25)
    if page:
        import gfx_eve27body as Bd
        dx, dy = STUDY_DESK
        u, v = STUDY_PAGE
        _sput(d, "log", "page", dx + u, dy + v, Bd.DESK_H + 0.5, 270, (S.index("page"),))
    p = d.p
    p.sectors[STUDY_FLAG_SECTOR]["user_study27"] = 1
    p.sectors[STUDY_FLAG_SECTOR]["user_doorleanx"], p.sectors[STUDY_FLAG_SECTOR]["user_doorleany"] = lx, ly
