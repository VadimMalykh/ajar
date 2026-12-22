"""The lobby on its side (PLAN.md, "The lobby on its side: the design agreed, and the lab"): MAP02's lobby and gallery as
MAP22 has them THEN (ajarmap.excerpt of map_hinges2, lit by day), with two frames, the turned lobby T and what is seen
through the frames. MAP22's generator calls build() on its lobby THEN (tools/side22.py lobby); tried first in a lab
map, SIDE3, taken out 2026-12-22.

Every number below is MAP02's (the lobby x 0..512, y 0..448, floor 0, ceiling 336; the gallery y 448..576, floor 112),
moved by the excerpt's (dx, dy).

  U       the lobby as built. Frame A lies in the checkered floor east of the runner (A: 64 by 153.6, its north
          end 28 from the face under the gallery; under a hatch: frame_into, side22.hatch), its jambs the frames' trim down to FFLOOR, a visual floor portal
          there onto pit A. Frame B stands in the gallery's back wall (x 96..160, z 112..240), its recess B_REAL deep,
          and beyond it copy B, joined to it.
  T       U turned a quarter about x (onside.Turn, k 1.2): the gallery's back wall its floor, the face under the
          gallery a ledge 106.7 over it, U's floor its south wall (y = toy), the doorway's wall its ceiling. A stands
          in its wall over the ledge (the sill 23.3 over it), its recess behind (FE), and behind that U as P_A has it
          (onside.turned more=); B lies in its floor at the ledge's foot, 64 deep, a visual floor portal there onto
          pit B. The rail lies flat at the ledge's edge: a solid 3D floor, its top and underside the rail's picture
          (masked: tagged cells of T, onside.turned tagged=).
  pit A   what lies beyond A as seen from U: T as P_A's inverse has it, U turned half about x under the hole
          (unstretched), moved by dpit_a.
  pit B   what lies beyond B as seen from T: U as P_B's inverse has it (stretched as T), moved by dpit_b.
  copy B  what lies beyond B as seen from U: T as P_B has it, U turned half about x behind the back wall, joined to
          B's recess (built into U's own map: nothing else lies there).

The moves (src/zscript/onside.zs S5..S7, AjarSide.Frames, unchanged): A is room 106's lying frame in the
lobby's measure, an AjarSideTurn with user_yaw 0. B is the same move with U and T in each other's places: an
AjarSideTurn with user_yaw 180 whose "U" is T (its hole in T's floor) and whose "T" is U (its standing frame in the
back wall); in its local frame every number is A's kind (the sill 112, the gallery's floor). P_B (T -> U): (x, y, z)
-> (x - tdx, Ywall + K 64 + K z, BZ1 + BZ2 - (y - toy) / K): falling in T is moving south out of the back wall, the
hole's end away from the ledge at the sill.

The things (src/zscript/onsidelobby.zs, AjarSideLobby): its numbers on a thing of their own (LOBBY_T).
"""
import copy

import ajarmap
import map_hinges2 as mh2
import onside
import side22
import sidetrace
from udmf import Map, rect

K = 1.2
TURN_T = 20900              # AjarSideTurn (onside.zs)
LOBBY_T = 20904             # AjarSideLobby (onsidelobby.zs): the lobby's numbers for its things
# MAP02's measure
LOBBY = (0, 0, 512, 576)    # the lobby and the gallery
FACE_Y = 448                # the face under the gallery (the rail's line)
WALL_Y = 576                # the gallery's back wall
GZ = 112                    # the gallery's floor
A = (352, 266.4, 416, 420)  # frame A lying in the checkered floor east of the runner, B's place mirrored about the
                            # lobby's middle (its north end 28 from the face; not under the rail's gap: the session's
                            # decision of 2026-12-21, PLAN.md)
RIM_W = 4                   # A lies under a hatch (PLAN.md, "MAP22: key 1 in room 106, the lobby's frame a secret under a
                            # hatch"; side22.hatch, onside.zs AjarSideHatch): a steel rim this wide round it
RIM = (A[0] - RIM_W, A[1] - RIM_W, A[2] + RIM_W, A[3] + RIM_W)
LEAF, LEAF_H = (424, 266.4, 456, 420), 4       # ... the leaf open, folded double on the floor east of it (the ways he goes,
LEAF_TOP = f"AJ2G{mh2.LOOK or 1}B"             # in U and in T, are west of it); its underside (gfx_hatch22.py)
A_VCAP = 3.0                # A's move caps his speed out of T's wall at this a tic (the session's decision, 2026-12-21;
                            # onside.zs CapOut); standing still on A's sill in T he is carried on out over it at the
                            # same speed (onsidelobby.zs SILL_PUSH): he comes to rest on the ledge within 96 of T's wall
FZM, FE = -16, 48           # A: the move's plane in U, T's recess behind A's standing frame (U's measure); room 106's
FFLOOR = FZM - FE
B = (96, 160)               # frame B standing in the back wall
BZ = (112, 240)             # ... from the gallery's floor up 128 (in T: 153.6 long)
assert (A, B, WALL_Y, GZ) == (sidetrace.A, sidetrace.B, sidetrace.WALL_Y, sidetrace.GZ)     # what they left forty years on
B_DEPTH = 64                # B's hole in T's floor (T's measure; its move's plane at -16, as A's in U)
B_REAL = K * FE             # B's recess in U (U's measure: 57.6): T's -16..-64 seen through
B_T = K * B_DEPTH           # ... as the turned source has it for T (76.8: T's 0..-64)
B_COPY = K * -FZM           # ... for copy B (19.2: T's own 0..-16)
RAIL = ((0, 224), (288, 512))                  # the rail's two runs (the gap x 224..288)
RAIL_H = 32                 # AJRAIL: 64 by 32, from the gallery's floor up
# what each copy is made of (MAP02's measure): the lobby and gallery, the ground-floor hall west of it and the upstairs
# hall east of it as far as can be seen from T, with the room doors on them (their sectors y 144..160, 288..304)
SOURCE = [LOBBY, (-768, 144, 0, 304), (512, 144, 1216, 304)]
SCENERY = SOURCE            # the things that stand there get a turned twin in T (onsidelobby.zs)


def _bbox(p):
    return (min(q[0] for q in p), min(q[1] for q in p), max(q[0] for q in p), max(q[1] for q in p))


def _area(p):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1]))) / 2


def carve(mm, i, features):
    """Sector i (a rectangle, its polygon maybe with points along its edges: the excerpt's) cut by `features` as
    ajarmap.fitted cuts a room (side22.carve, for an excerpt's sectors)."""
    box = _bbox(mm.polys[i])
    assert abs(_area(mm.polys[i]) - (box[2] - box[0]) * (box[3] - box[1])) < 1e-6, f"not a rectangle: {box}"
    sec = mm.sectors[i]
    tmp = Map()
    base = {k: sec[k] for k in ("light", "wall", "ftex", "ctex", "color", "raw", "lift")}
    base.update(floor=sec["floor"], ceil=sec["ceil"], side=sec["side"])
    ajarmap.fitted(tmp, box, features, **base)
    mm.polys[i], mm.sectors[i] = tmp.polys[0], tmp.sectors[0]
    mm.polys.extend(tmp.polys[1:])
    mm.sectors.extend(tmp.sectors[1:])


def frame_into(mm, lb, floor, tag=0, shut=0):
    """Frame A cut into the lobby's floor: the hatch's steel rim, the hole in it, its floor at `floor` (None: none, the
    lobby's floor there), its jambs the frames' trim (side22.hole_into, for an excerpt's sectors), and the leaf folded open
    beside it. `shut` (the hatch's 3D floor's tag): as the level has it at the load, the leaf's place flat floor."""
    ff = lb.a
    fx1, fy1, fx2, fy2 = ff
    lx1, _, _, ly2 = lb.box(LEAF)
    for i in range(len(mm.polys)):
        bx = _bbox(mm.polys[i])
        raw = mm.sectors[i]["raw"]
        pan = dict(raw, xpanningfloor=float(-lx1 % 32), ypanningfloor=float(ly2 % 154))
        feats = [(lb.box(RIM), dict(ftex="AJTRIMF")),
                 (lb.box(LEAF), dict(id=side22.LEAF_TAG, side="AJTRIM") if shut else
                  dict(floor=LEAF_H, side="AJTRIM", ftex=LEAF_TOP, raw=pan))]
        if floor is None:
            feats.insert(1, (ff, {k: mm.sectors[i][k] for k in ("ftex",)}))
        else:
            hole = dict(floor=floor, side="AJTRIM", ftex="AJTRIMF")
            if tag:
                hole["id"] = tag
            if shut:
                hole["raw"] = dict(raw, moreids=str(shut))
            feats.insert(1, (ff, hole))
        cuts = []
        for r, change in feats:
            cut = (max(bx[0], r[0]), max(bx[1], r[1]), min(bx[2], r[2]), min(bx[3], r[3]))
            if cut[0] < cut[2] and cut[1] < cut[3]:
                cuts.append((cut, change))
        if not cuts:
            continue
        assert mm.sectors[i]["floor"] == 0, f"the lying frame over a sector not of the lobby's floor: {bx}"
        assert "moreids" not in raw and not mm.sectors[i]["id"], mm.sectors[i]
        carve(mm, i, cuts)
    if floor is None:
        return

    def on_rim(a, b):
        if a[0] == b[0] and a[0] in (fx1, fx2):
            return fy1 - 1e-6 <= min(a[1], b[1]) and max(a[1], b[1]) <= fy2 + 1e-6
        if a[1] == b[1] and a[1] in (fy1, fy2):
            return fx1 - 1e-6 <= min(a[0], b[0]) and max(a[0], b[0]) <= fx2 + 1e-6
        return False
    for poly, sec in zip(mm.polys, mm.sectors):
        if sec["floor"] != floor:
            continue
        for a, b in zip(poly, poly[1:] + poly[:1]):
            if on_rim(a, b):
                mm.line(a, b, lower="AJTRIM")


class Lobby:
    """The places, in the map's coordinates: the lobby moved by (dx, dy), T moved by (tdx, toy) (U's floor is T's wall
    at y = toy, x + tdx)."""

    def __init__(self, dx, dy, tdx, toy):
        self.dx, self.dy, self.tdx, self.toy = dx, dy, tdx, toy
        self.wall = WALL_Y + dy
        self.face = FACE_Y + dy
        self.a = (A[0] + dx, A[1] + dy, A[2] + dx, A[3] + dy)
        self.b = (B[0] + dx, B[1] + dx)
        self.fzs = (self.wall - self.a[3]) / K            # A's sill in T (130: 23.3 over the ledge)

    def box(self, b):
        return (b[0] + self.dx, b[1] + self.dy, b[2] + self.dx, b[3] + self.dy)

    def gallery_light(self, m):
        i = next(i for i, p in enumerate(m.polys) if _bbox(p)[1] >= self.face and _bbox(p)[3] <= self.wall
                 and _bbox(p)[0] >= self.dx and _bbox(p)[2] <= 512 + self.dx and m.sectors[i]["floor"] == GZ)
        return m.sectors[i]["light"], m.sectors[i]


def composite(base, lb, a_depth, b_depth, light):
    """A copy's source: the lobby as built (base, _clip of the map before the frames), A's hole a_depth deep (none: 0)
    with its hatch lying open (T, and what is seen through the frames, is only ever come to with it open), B's recess
    b_depth deep behind the back wall (none: 0), each closed by the frames' trim."""
    src = copy.deepcopy(base)
    src.line_hook = side22.pegged(src)
    frame_into(src, lb, -a_depth if a_depth else None)
    if b_depth:
        recess(src, lb, lb.wall + b_depth, light)
    return src


def recess(mm, lb, y2, light):
    """B's recess: the frames' trim, from the back wall to y2; the gallery's wall over its mouth."""
    x1, x2 = lb.b
    mm.sector(rect(x1, lb.wall, x2, y2), floor=BZ[0], ceil=BZ[1], light=light, wall="AJTRIM", ftex="AJTRIMF",
              ctex="AJTRIMF")
    mm.line((x1, lb.wall), (x2, lb.wall), upper=mh2.BALCONY.get("wall", "AJWALL"))


def rail_jobs(lb, look, turn):
    """The rail lying flat in a copy whose turn lays U's y along its z (T, pit B): its two faces (up 1: the face whose
    normal is the copy's +z; -1 the other), baked from U's own rail (its line's middle texture, masked) as onside bakes
    a plane. Returns the two pictures' names, the box they are laid over, the runs' rectangles in it (the cells to be
    tagged) and the plane's height, all in onside's T-space (Turn.pT: before the map's measure, Turn.A)."""
    pts = [turn.pT((lb.dx + x, lb.dy + FACE_Y, z)) for x in (0, 512) for z in (GZ, GZ + RAIL_H)]    # (T-space: onside's)
    box = (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts))
    z = pts[0][2]
    rects = []
    for a, b in RAIL:
        xa, xb = turn.pT((lb.dx + a, lb.dy + FACE_Y, GZ))[0], turn.pT((lb.dx + b, lb.dy + FACE_Y, GZ))[0]
        rects.append((min(xa, xb), box[1], max(xa, xb), box[3]))
    names = []
    for up in (1, -1):
        nm = onside._name()
        onside.JOBS.append((nm, "flat", dict(look=look, turn=turn, box=box, z=z, up=up, rects=rects, stamps=())))
        names.append(nm)
    return names, box, rects, z


def rail_slab(m, turn, rail, tags, at, light):
    """The rail lying flat (rail_jobs's) as a solid 3D floor 1 thick under its plane, one control sector for each run,
    at `at` (x, y), 96 apart (Sector_Set3dFloor: tag, 1 solid, flags 1 no light effects, alpha: drawn as its picture's
    own alpha says, the rail's clear parts clear). `tags`: the copy's tagged cells' tags, one for each run."""
    names, box, _, z = rail
    top = turn.A(2, z)
    w, h = int(round(box[2] - box[0])), int(round(box[3] - box[1]))
    raw = dict(hidden=True)
    turn.flat_scale(raw, "floor", ((-box[0]) % w, box[3] % h))
    turn.flat_scale(raw, "ceiling", ((-box[0]) % w, box[3] % h))
    for k, tag in enumerate(tags):
        rx, ry = at[0] + 96 * k, at[1]
        m.sector(rect(rx, ry, rx + 64, ry + 64), floor=top - 1, ceil=top, light=light, ftex=names[1],
                 ctex=names[0], wall="AJRAIL", raw=dict(raw))
        m.line((rx, ry), (rx, ry + 64), special=160, args=(tag, 1, 1, RAIL_ALPHA, 0), dontdraw=True)
        for p, q in (((rx, ry + 64), (rx + 64, ry + 64)), ((rx + 64, ry + 64), (rx + 64, ry)), ((rx + 64, ry), (rx, ry))):
            m.line(p, q, dontdraw=True)


RAIL_FLIPPED = "AJSBRLF"    # AJRAIL upside down (src/textures.side3: a TEXTURES lump, FlipY)


def rail_upright(m, lb, chunk, turn):
    """The rail standing upside down in a copy turned half about x (pit A, copy B): its line's two sides given the rail's
    picture flipped (RAIL_FLIPPED) as their middle texture, its bottom (U's top bar) where the turn puts U's z 144.
    The lines are the copy's own, between its cells (the copy's chunk, as onside.turned left it)."""
    verts, lines, sides, sectors, _ = chunk
    yr = turn.p(lb.dx, lb.dy + FACE_Y, GZ)[1]
    zb = min(turn.p(lb.dx, lb.dy + FACE_Y, GZ)[2], turn.p(lb.dx, lb.dy + FACE_Y, GZ + RAIL_H)[2])
    runs = []
    for a, b in RAIL:
        xa, xb = turn.p(lb.dx + a, lb.dy, 0)[0], turn.p(lb.dx + b, lb.dy, 0)[0]
        runs.append((min(xa, xb), max(xa, xb)))
    n = 0
    for ld in lines:
        if "sideback" not in ld:
            continue
        (x1, y1), (x2, y2) = verts[ld["v1"]], verts[ld["v2"]]
        if abs(y1 - yr) > 0.01 or abs(y2 - yr) > 0.01:
            continue
        lo, hi = min(x1, x2), max(x1, x2)
        if not any(a - 0.01 <= lo and hi <= b + 0.01 for a, b in runs):
            continue
        fl = max(sectors[sides[ld[k]]["sector"]]["heightfloor"] for k in ("sidefront", "sideback"))
        for k in ("sidefront", "sideback"):
            sd = sides[ld[k]]
            sd["texturemiddle"] = RAIL_FLIPPED
            sd["offsety_mid"] = float(zb - fl)
            sd["offsetx_mid"] = float((x1 if k == "sidefront" else -x2) % 64)
        ld["dontpegbottom"] = True
        n += 1
    assert n, (yr, runs)
    return n


def build(m, base, lb, *, prefix, control, tags, dpit_a, dpit_b, anchors, numbers_at, light=None):
    """The frames, T, the pits and copy B into the map m, whose lobby (moved as lb says) is built; base: _clip of m over
    the copies' SOURCE before this (the copies' source). control: (x, y) where the 3D floors' control sectors go (rows
    of them 400 apart, east); tags: the first sector tag; anchors: (x, y) of the two floor portals' anchor lines (A's,
    B's 128 east); numbers_at: (x, y) of the numbers things. Returns info."""
    glight, gsec = lb.gallery_light(m)
    light = light or glight
    out = dict(lobby=lb)
    turn = onside.Turn(lb.wall, lb.tdx, lb.toy, k=K)
    # P_A, the move through A (U -> T): side22's in the lobby's measure
    pa = onside.Turn.general(((1, 0, 0), (0, 0, -1), (0, 1, 0)),
                             (lb.tdx, lb.toy - K * FE + K * FZM, lb.fzs - lb.a[1] / K), k=K, like=turn)
    # pit A: P_A's inverse of T (U turned half about x under the hole), moved dpit_a
    hta = onside.Turn.general(((1, 0, 0), (0, -1, 0), (0, 0, -1)),
                              (dpit_a[0], lb.a[1] + lb.a[3] + dpit_a[1], FFLOOR), k=1.0)
    # pit B: P_B's inverse of U (x + tdx, toy + K (BZ1 + BZ2 - z), (y - Ywall - B_T) / K), moved dpit_b
    pb = onside.Turn.general(((1, 0, 0), (0, 0, -1), (0, 1, 0)),
                             (lb.tdx + dpit_b[0], lb.toy + K * (BZ[0] + BZ[1]) + dpit_b[1], -(lb.wall + B_T) / K), k=K)
    # copy B: P_B of T (U turned half about x behind the back wall): (x, 2 Ywall + B_T - y, BZ1 + BZ2 - z)
    hb = onside.Turn.general(((1, 0, 0), (0, -1, 0), (0, 0, -1)), (0, 2 * lb.wall + B_T, BZ[0] + BZ[1]), k=1.0)
    x1, x2 = lb.b
    bhole = (x1 + lb.tdx, lb.toy + BZ[0], x2 + lb.tdx, lb.toy + BZ[1])     # B lying in T's floor (T-space)
    n0 = len(m.chunks)
    cx, cy = control
    with onside.names(prefix):
        tsrc = composite(base, lb, FE, B_T, light)
        rail_t = rail_jobs(lb, onside.Look(tsrc), turn)
        info = onside.turned(m, tsrc, turn, control=(cx, cy), tags=tags, name="T-lobby", hole=bhole,
                             more=[(composite(base, lb, -FZM, B_T, light), pa)], tagged=rail_t[2])
        t2 = tags + 400
        # (pit A shows B's recess only far off and aslant: 64 deep, a depth floats keep exact, where 76.8 left the
        # recess's end unfound by the bake, its picture MISSING)
        pita = onside.turned(m, composite(base, lb, 0, 64, light), hta, control=(cx, cy + 400), tags=t2,
                             name="pit A")
        rail_upright(m, lb, m.chunks[-1], hta)
        t3 = t2 + 200
        srcb = composite(base, lb, -FFLOOR, 0, light)
        rail_b = rail_jobs(lb, onside.Look(srcb), pb)
        pitb = onside.turned(m, srcb, pb, control=(cx, cy + 800), tags=t3, name="pit B", tagged=rail_b[2])
        t4 = t3 + 400
        copyb = onside.turned(m, composite(base, lb, -FFLOOR, B_COPY, light), hb, control=(cx, cy + 1200), tags=t4,
                              name="copy B")
        rail_upright(m, lb, m.chunks[-1], hb)
    assert info["hole_tag"] < t2 and max(info["tagged"]) < t2, (info["controls"], info["hole_tag"])
    assert t2 + pita["controls"] < t3 and max([t3 + pitb["controls"]] + pitb["tagged"]) < t4, (pita["controls"], pitb["controls"])
    portal_a, rail_tag = t4 + copyb["controls"] + 1, t4 + copyb["controls"] + 2
    assert portal_a < tags + 1400
    side22._hidden(m, n0)
    # where they lie: on nothing of the map, nor on each other (copy B touches only B's recess, made below)
    spots = [info["box"], pita["box"], pitb["box"], copyb["box"]]
    for i, bx in enumerate(spots):
        for poly in m.polys:
            qb = _bbox(poly)
            assert qb[2] <= bx[0] or qb[0] >= bx[2] or qb[3] <= bx[1] or qb[1] >= bx[3] + 1e-6, (i, bx, qb)
        for bx2 in spots[i + 1:]:
            assert bx2[2] <= bx[0] or bx2[0] >= bx[2] or bx2[3] <= bx[1] or bx2[1] >= bx[3], (bx, bx2)
    out.update(T=info, pitA=pita, pitB=pitb, copyB=copyb, tags=(tags, portal_a, rail_tag))
    # --- U: A's hole, B's recess and copy B joined to it ----------------------------------------------------------------
    yj = [y for y in copyb["ycuts"] if abs(y - (lb.wall + B_REAL)) < 1e-6]
    assert len(yj) == 1, ("copy B's recess does not end at the real one's", copyb["ycuts"])
    yj = yj[0]
    xj = [x for x in copyb["xcuts"] if abs(x - x1) < 1e-6 or abs(x - x2) < 1e-6]
    assert len(xj) == 2, copyb["xcuts"]
    xj = sorted(xj + [x for x in copyb["xcuts"] if xj[0] < x < xj[1]])     # (copy B's cells may be cut across it)
    frame_into(m, lb, FFLOOR, portal_a, shut=side22.HATCH_TAG)
    recess(m, lb, yj, light)
    m.cut(*[(x, yj) for x in xj])
    for xa, xb in zip(xj, xj[1:]):
        m.join((xa, yj), (xb, yj))
    first_u = len(m.sectors)        # (the sectors made since: the hole's pieces are carved in place, so not counted)
    # --- the two floor portals: anchor and reference (as side22's; Sector_SetPortal: tag, 0 visual, 0 floor, 0 anchor
    # / 1 the reference, alpha 0) ------------------------------------------------------------------------------------
    ax, ay = anchors
    for k, (tag, d) in enumerate(((portal_a, dpit_a), (info["hole_tag"], dpit_b))):
        for (px, py), which in (((ax + 128 * k, ay), 0), ((ax + 128 * k + d[0], ay + d[1]), 1)):
            m.sector(rect(px, py, px + 64, py + 64), floor=0, ceil=0, light=160, raw=dict(hidden=True))
            m.line((px, py), (px, py + 64), special=57, args=(tag, 0, 0, which, 0), dontdraw=True)
            for p, q in (((px, py + 64), (px + 64, py + 64)), ((px + 64, py + 64), (px + 64, py)),
                         ((px + 64, py), (px, py))):
                m.line(p, q, dontdraw=True)
    # --- the rail lying flat in T and in pit B: solid 3D floors (rail_slab)
    rail_slab(m, turn, rail_t, info["tagged"], (cx, cy + 1600), light)
    rail_slab(m, pb, rail_b, pitb["tagged"], (cx, cy + 1700), light)
    # --- the numbers ----------------------------------------------------------------------------------------------
    nx, ny = numbers_at
    # A: a lying frame's AjarSideTurn, yaw 0
    m.thing(nx, ny, TURN_T, user_oy=float(lb.toy), user_dx=float(lb.tdx), user_y0=float(lb.wall), user_k=float(K),
            user_f2=0, user_nowaya=1, user_fx1=float(lb.a[0]), user_fy1=float(lb.a[1]), user_fx2=float(lb.a[2]),
            user_fy2=float(lb.a[3]), user_fzm=float(FZM), user_fe=float(FE), user_fzs=float(lb.fzs),
            user_dpx=float(dpit_a[0]), user_dpy=float(dpit_a[1]), user_vcap=A_VCAP)
    # B: the same move with U and T in each other's places, in the local frame (x, y) -> (cx2 - x, cy2 - y): its "U"
    # is T (the hole lying in T's floor), its "T" is U (the frame standing in the back wall)
    cx2 = float(2 * lb.dx + lb.tdx + 256)
    cy2 = float(2 * lb.toy + lb.wall)
    m.thing(nx + 32, ny, TURN_T, user_yaw=180, user_cx2=cx2, user_cy2=cy2, user_oy=float(cy2 - lb.wall),
            user_dx=float(lb.tdx), user_y0=0, user_k=float(K), user_f2=0, user_nowaya=1,
            user_fx1=float(cx2 - (x2 + lb.tdx)), user_fx2=float(cx2 - (x1 + lb.tdx)),
            user_fy1=float(cy2 - (lb.toy + K * BZ[1])), user_fy2=float(cy2 - (lb.toy + K * BZ[0])),
            user_fzm=float(FZM), user_fe=float(FE), user_fzs=float(BZ[0]))
    # the lobby's things: U's box, the scenery's boxes, T's turn and footprint
    ux1, uy1, ux2, uy2 = lb.box(LOBBY)
    boxes = {}
    for n, b in enumerate(SCENERY[:4]):
        bb = lb.box(b)
        for k, v in zip(("x1", "y1", "x2", "y2"), bb):
            boxes[f"user_s{n + 1}{k}"] = float(v)
    tb = info["box"]
    m.thing(nx + 64, ny, LOBBY_T, user_ux1=float(ux1), user_uy1=float(uy1), user_ux2=float(ux2), user_uy2=float(uy2),
            user_dx=float(lb.tdx), user_oy=float(lb.toy), user_y0=float(lb.wall), user_k=float(K),
            user_tx1=float(tb[0]), user_ty1=float(tb[1]), user_tx2=float(tb[2]), user_ty2=float(tb[3]),
            user_gz=float(GZ), user_facey=float(lb.face), **boxes)
    out.update(cx2=cx2, cy2=cy2, first_u=first_u)
    return out


RAIL_ALPHA = 255            # the rail's 3D floor: 255 drawn as its picture says (masked where it is clear)


def clip(m, lb, extra=()):
    """The copies' source: what of m lies in SOURCE (moved) and the boxes `extra` (the map's own: a lab's corridor):
    side22._clip, without the line properties' `back` (which way a door's line faces: an excerpt's name MAP02's
    sectors by MAP02's numbers, and the copies are baked from either side alike)."""
    keep = {key: val for key, val in m.lineprops.items() if "back" in val}
    for key, val in keep.items():
        m.lineprops[key] = {k: v for k, v in val.items() if k != "back"}
    try:
        return side22._clip(m, [lb.box(b) for b in SOURCE] + list(extra))
    finally:
        m.lineprops.update(keep)
