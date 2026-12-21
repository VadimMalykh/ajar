"""MAP22's room 106 THEN, and the room on its side in it (PLAN.md, "The room on its side in MAP22: the design put to
him" and "MAP22: the room on its side, as built"). tools/map_dayreturn.py calls build() last of all.

The room: MAP02's guest room 106 (map_hinges2.guest, called into MAP22's map: not copied) where MAP22's hotel THEN, an
excerpt of MAP02's ground floor (ajarmap.excerpt), had left its door as a shut face: 256 square, no windows, south of
the hall, its bath through an open doorway on its west side (no door: SIDE2's guest room's), forty years new and lit by
day as the excerpt's rooms are. THEN its door opens as any room's (nothing nailed, nothing locked THEN) and stays open
(Door_Open, not Door_Raise: the copies have it open, so nothing of the room changes after it is opened); monsters cannot
cross its doorway (blockmonsters on the door's two lines: the turn's company of the hall stays out). The side lab's guest room's bedside table and lamp (bodies)
beside the bed's head; a niche high in the back wall over the bed's head; and the lying frame in the floor.

The lying frame is the side lab's (tools/map_side2.py, SIDE2; src/zscript/onside.zs S5, S6), the same numbers in the
room's own measure (u from its west wall, v from its hall wall): the hole u 104..168, v 74.4..228 (64 by 153.6, its far
end 28 from the back wall), its jambs the frames' trim down to FFLOOR, a visual floor portal there onto the pit. 106
lies south of its hall, SIDE2's room north of its: the room is SIDE2's turned half about the vertical (and mirrored in
x, which nothing of the move cares about). So onside.zs works in a local frame, the room's points turned half about
the vertical through (CX2 / 2, CY2 / 2), (x, y) -> (CX2 - x, CY2 - y) (AjarSideTurn.user_yaw 180), in which every number
of the move is SIDE2's (the hole, the move's plane, T's recess, the sill, the back wall at local y 560); T, its copy
behind the frame and the pit are built here in the map's own frame, each turn the local one conjugated by that half
turn (onside.Turn.general):
  T     U turned a quarter about x, the back wall its floor, U's floor its wall facing south at y = TY (U's -z is T's
        +y: the other sense of SIDE2's), the door wall its ceiling: (x, y, z) -> (x, TY - k z, (y - YB) / k)
  P     the move through the frame, U -> T, T's own turn undone: (x, y, z) -> (x, TY + k (FE - FZM) + k z,
        FZS + (CY2 - FY1) / k - y / k)
  pit   T as P's inverse has it beyond the hole's floor portal: U turned half about x under the hole, moved DPIT:
        (x, y, z) -> (x + DPIT.x, YH - y + DPIT.y, FFLOOR - z), YH the hole's two y's summed
What each copy is made of (composite()): the room, its bath through its open doorway, the niche, the room's door open (as
the copies have it, as SIDE2's), the hall before it from its west end to x -7200 (105's door shut across it), and the
dining room's corner beyond the hall's west end, all lifted out of MAP22's map as built. T, the pit, their control
sectors and the portal's two anchors lie in MAP22's empty map north of everything THEN (y 16000 to 17600; the controls
and anchors east of everything), so that the automap's time and the status bar's are THEN in them; none of it is on
the automap (dontdraw, hidden). The pictures baked for them are AJSV0000 on (onside.names).

The thing in the niche: NICHE_THING (onside.zs AjarSide.PlaceShelf): 1 a soulsphere, 0 the lab's stimpack. Out of
reach upright by depth, not height. GZDoom touches a pick-up at the place a move is tried, before the wall stops the
move: a step of a move is at most his radius less 1 (15; a faster move is cut into steps), so his middle is tried up to
15 past the back wall's 16. After his play of 2026-12-21 ("I can take it without side frame, just staying on the bed":
16 into the niche, radius 8, a run into the wall from the pillow took it) it stands 22 into a niche 28 deep, radius 2
(AjarSideShelfSoul): the nearest a tried middle comes is 23, the touch needs under 18. The niche is too low to step into
(its sill 60) and too short to stand in (44). In T it lies in the niche's tray in the floor (28 deep in U, 23.3 in T:
under his step of 24, so the tray is no trap), drawn on the tray's floor under where the turned sphere's middle is.
"""
import copy

import ajarmap
import map_hinges2 as mh2
import onside
from udmf import Map, rect

K = 1.2
TURN_T = 20900              # AjarSideTurn (onside.zs)
DAYLIGHT = 40               # map_dayreturn.DAYLIGHT: the excerpt's rooms THEN are this much lighter than in MAP02
X0, Y0 = -1248, 144         # room 106 in MAP02 (map_hinges2.R106): its west wall, its hall wall
LIGHT = 130                 # MAP02's 106 (THEN + DAYLIGHT)
DOOR_ID = 330               # the room door's mouth line (the tests)
NICHE_THING = 1             # the niche's thing: 1 a soulsphere (AjarSideShelfSoul), 0 the lab's stimpack
# the room's own measure: u from its west wall, v from its hall wall (MAP02's guest(), at(u, v))
HOLE = (104, 74.4, 168, 228)            # the lying frame: map_side2.FF less (0, 304) (SIDE2's room starts at y 304)
NICHE = (212, 256, 252, 284)            # over the bed's head (the bed u 192..256), 28 deep behind the back wall
NICHE_Z = (60, 104)                     # (deeper than 28.8 and its tray in T is deeper than his step: a trap)
SHELF = (236, 278)                      # the thing: 22 into the niche, on its sill, 4 off its middle away from the door
                                        # (seen whole from the door past the niche's near jamb)
TABLE = (168, 208, 192, 232)            # the lab's bedside table (24 high) and the lamp on it (to 44): map_side2.furnish
LAMP = (174, 214, 186, 226)
FZM, FE = -16, 48                       # map_side2's: the move's plane, T's recess behind the frame (U's measure)
FFLOOR = FZM - FE
FZS = (256 - HOLE[3]) / K               # the sill in T (23.3)
LOCAL_X = 272                           # local x = LOCAL_X - u: the hole's local x is SIDE2's (104..168)
LOCAL_Y = 304                           # local y = LOCAL_Y + v: SIDE2's room's y (the back wall at 560)
TY = 16256                              # T: U's floor is its wall at this y (THEN, north of everything)
DPIT = (0, 5120)                        # the pit lies under the hole moved by this (the floor portal's displacement)
CONTROL = (6400, 8000)                  # T's 3D floors' control sectors, and on east, 96 apart (east of everything)
PIT_CONTROL = (6400, 8400)
ANCHOR = (6400, 9000)                   # the floor portal's anchor line (its reference at ANCHOR + DPIT)
TAGS, PIT_TAGS, PORTAL_TAG = 6000, 6400, 6990
# what each copy is made of, besides the room (the map's frame): the hall from its west end to 104's wall, and the
# dining room's corner beyond the hall's west end (MAP02's x -1600..-1408)
HALL_BOX = (-1408, 160, -800, 288)
DINING_BOX = (-1600, -64, -1408, 288)


def place(dx, dy):
    """The room's points in the map: MAP02's moved by the hotel THEN's (dx, dy)."""
    def w(u, v):
        return (X0 + dx + u, Y0 + dy - v)

    def box(u1, v1, u2, v2):
        (xa, ya), (xb, yb) = w(u1, v1), w(u2, v2)
        return (min(xa, xb), min(ya, yb), max(xa, xb), max(ya, yb))
    return w, box


def _rect_index(mm, box):
    want = set(rect(*box))
    return next(i for i, p in enumerate(mm.polys) if set(p) == want)


def carve(mm, box, features):
    """The sector whose rectangle is `box` cut by `features` as ajarmap.fitted cuts a room (map_side2.carve)."""
    i = _rect_index(mm, box)
    sec = mm.sectors[i]
    tmp = Map()
    base = {k: sec[k] for k in ("light", "wall", "ftex", "ctex", "color", "raw", "lift")}
    base.update(floor=sec["floor"], ceil=sec["ceil"], side=sec["side"])
    ajarmap.fitted(tmp, box, features, **base)
    mm.polys[i], mm.sectors[i] = tmp.polys[0], tmp.sectors[0]
    mm.polys.extend(tmp.polys[1:])
    mm.sectors.extend(tmp.sectors[1:])


def _bbox(p):
    return (min(q[0] for q in p), min(q[1] for q in p), max(q[0] for q in p), max(q[1] for q in p))


def hole_into(mm, ff, floor, tag=0):
    """The lying frame's hole ff cut into the room's sectors, its floor at `floor`, its jambs the frames' trim
    (map_side2.hole_into)."""
    fx1, fy1, fx2, fy2 = ff
    for poly in [list(p) for p in mm.polys]:
        bx = _bbox(poly)
        cut = (max(bx[0], fx1), max(bx[1], fy1), min(bx[2], fx2), min(bx[3], fy2))
        if cut[0] >= cut[2] or cut[1] >= cut[3]:
            continue
        i = next(i for i, q in enumerate(mm.polys) if set(q) == set(poly))
        assert mm.sectors[i]["floor"] == 0, f"the lying frame over a sector not of the room's floor: {bx}"
        carve(mm, bx, [(cut, dict(floor=floor, side="AJTRIM", ftex="AJTRIMF", **({"id": tag} if tag else {})))])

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


def room(m, dx, dy):
    """Room 106 built into MAP22's map m where the excerpt left its door a shut face (THEN: the hotel moved by dx,
    dy). Returns (its sectors' range, the place helpers)."""
    w, box = place(dx, dy)
    a, b = w(96, -16), w(160, -16)                          # the door's mouth on the hall's side
    face = frozenset((a, b))
    assert m.lineprops.get(face, {}).get("mid") == f"AJ2D{mh2.LOOK}", ("106's door is not the excerpt's face", m.lineprops.get(face))
    del m.lineprops[face]                                   # (the face's middle texture would hang in the open door)
    # the excerpt's line properties of MAP02's bath door here (its door lines, sector numbers of MAP02's map, and its
    # jambs; no sector of the excerpt has these edges): this bath has an open doorway, so they go
    for p, q in ((w(0, 144), w(0, 208)), (w(-16, 144), w(-16, 208)), (w(-16, 144), w(0, 144)), (w(-16, 208), w(0, 208))):
        assert frozenset((p, q)) in m.lineprops, ("the excerpt's bath door of 106 is not where it was", p, q)
        del m.lineprops[frozenset((p, q))]
    first = len(m.sectors)
    keep = mh2.m, mh2.HALL
    mh2.m, mh2.HALL = m, (mh2.HALL[0] + dy, mh2.HALL[1] + dy)
    try:
        mh2.guest(X0 + dx, False, line_id=DOOR_ID, windows=False, light=LIGHT, bathdoor=False)
    finally:
        mh2.m, mh2.HALL = keep
    # the door, once opened, stays open (Door_Open, args tag 0: the line's back, speed 24, no light tag): the copies
    # are made with it open; every other guest room's door shuts by itself as ever
    c, d = w(96, 0), w(160, 0)
    for p, q in ((a, b), (c, d)):
        assert m.lineprops[frozenset((p, q))].get("special") == 12, ("106's door is not guest()'s", p, q)
        m.line(p, q, special=11, args=(0, 24, 0))
    # the lab's bedside table and the lamp on it, bodies (map_side2.furnish), in the row of the pillow
    carve(m, box(0, TABLE[1], 192, TABLE[3]), [(box(*TABLE), dict(floor=24, ftex="AJWOOD", side="AJWOOD")),
                                               (box(*LAMP), dict(floor=44, ftex="AJSDLB", side="AJSDLS"))])
    # the niche: wood inside, the room's wall below and above it (map_side2.niche)
    m.sector(rect(*box(*NICHE)), floor=NICHE_Z[0], ceil=NICHE_Z[1], light=LIGHT, wall="AJWOOD", ftex="AJWOOD",
             ctex="AJWOOD", side=mh2.ROOM.get("wall", "AJWALL"))
    for s in m.sectors[first:]:                             # lit by day, as the excerpt's rooms (map_dayreturn.peaceful)
        s["light"] = min(255, s["light"] + DAYLIGHT)
    # the turn's company of the hall stays out of it: no monster crosses its doorway
    m.line(a, b, blockmonsters=True)
    m.line(c, d, blockmonsters=True)
    return range(first, len(m.sectors)), w, box


def _clip(m, boxes):
    """A Map of what of m lies in `boxes` (each sector's rectangle cut to the box it meets; m's sectors must be
    rectangles there), with the line properties whose two ends lie in one box, and the cuts in them."""
    src = Map()
    src.align = set(m.align)
    index = {}                              # m's sector -> the copy's (its first piece)
    for i, (poly, sec) in enumerate(zip(m.polys, m.sectors)):
        bx = _bbox(poly)
        for b in boxes:
            r = (max(bx[0], b[0]), max(bx[1], b[1]), min(bx[2], b[2]), min(bx[3], b[3]))
            if r[0] >= r[2] or r[1] >= r[3]:
                continue
            area = abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, poly[1:] + poly[:1]))) / 2
            assert abs(area - (bx[2] - bx[0]) * (bx[3] - bx[1])) < 1e-6, f"side22: a sector not a rectangle: {bx}"
            index.setdefault(i, len(src.sectors))
            src.polys.append(rect(*r))
            src.sectors.append(copy.deepcopy(sec))

    def inside(p, b):
        return b[0] <= p[0] <= b[2] and b[1] <= p[1] <= b[3]
    for key, val in m.lineprops.items():
        if val and any(all(inside(p, b) for p in key) for b in boxes):
            src.lineprops[key] = copy.deepcopy(val)
            if "back" in val:               # (a door's line: its back is the door's sector, by index)
                src.lineprops[key]["back"] = index[val["back"]]
    src.cuts = {p for p in m.cuts if any(inside(p, b) for b in boxes)}
    return src


def pegged(mm):
    """map_dayreturn.carried's pegging (MAP10's rules 2 and 3: walls that carry on over an opening), for a copy's
    own sectors, so that its pictures are laid as the map's are."""
    def hook(ld, sides, a, b, si, other, given):
        if other is None or given["mid"] not in (None, "AJWIN"):
            return
        for part, flag, shows in (("top", "dontpegtop", lambda s, o: s["ceil"] > o["ceil"]),
                                  ("bottom", "dontpegbottom", lambda s, o: o["floor"] > s["floor"])):
            seen = [(k, mm.sectors[x]) for k, x, y in (("sidefront", si, other), ("sideback", other, si))
                    if shows(mm.sectors[x], mm.sectors[y])]
            if ld.get(flag) or not seen or any(sides[ld[k]].get("texture" + part) != s["wall"] for k, s in seen):
                continue
            ld[flag] = True
            for k, s in seen:
                if s["lift"]:
                    sides[ld[k]]["offsety_" + part] = float(-s["lift"])
    return hook


def _hidden(m, n_chunks):
    """The chunks made since n_chunks off the automap (lines not drawn, sectors not on the textured one), their walls
    lit evenly (no fake contrast: a wall of U turned into a floor, or a floor into a wall, keeps its light; the side lab
    has this by its map's evenlighting, MAP22 cannot)."""
    for verts, lines, sides, sectors, _ in m.chunks[n_chunks:]:
        for ld in lines:
            ld["dontdraw"] = True
        for sd in sides:
            sd["nofakecontrast"] = True
        for s in sectors:
            s["hidden"] = True


def _even(m, secs):
    """The room's own walls lit evenly (no fake contrast), as T's and the pit's are (_hidden): the hook m has (MAP22's
    pegging, map_dayreturn.carried) and then this, on the faces of the room's sectors only (the hall keeps its own)."""
    before = m.line_hook
    secs = set(secs)

    def hook(ld, sides, a, b, si, other, given):
        if before:
            before(ld, sides, a, b, si, other, given)
        for k in ("sidefront", "sideback"):
            if k in ld and sides[ld[k]]["sector"] in secs:
                sides[ld[k]]["nofakecontrast"] = True
    m.line_hook = hook


def build(m, dx, dy):
    """106 THEN and its lying frame, T, the pit and the move's numbers, into MAP22's map m (the hotel THEN moved by
    dx, dy from MAP02)."""
    secs, w, box = room(m, dx, dy)
    _even(m, secs)
    # the copies' source: the room as built, its door open, the hall before it and the dining room's corner
    roombox = box(-160, -16, 256, NICHE[3])
    hall = (HALL_BOX[0] + dx, HALL_BOX[1] + dy, HALL_BOX[2] + dx, HALL_BOX[3] + dy)
    dining = (DINING_BOX[0] + dx, DINING_BOX[1] + dy, DINING_BOX[2] + dx, DINING_BOX[3] + dy)
    for poly in m.polys:                    # nothing else of the map in the room's box but the room
        bx = _bbox(poly)
        if bx[0] < roombox[2] and bx[2] > roombox[0] and bx[1] < roombox[3] and bx[3] > roombox[1]:
            assert roombox[0] <= bx[0] and bx[2] <= roombox[2] and roombox[1] <= bx[1] and bx[3] <= roombox[3], bx
    base = _clip(m, [roombox, hall, dining])
    door = _rect_index(base, box(96, -16, 160, 0))
    assert base.sectors[door]["ceil"] == base.sectors[door]["floor"] == 0, base.sectors[door]
    base.sectors[door]["ceil"] = 108                        # open, for good (Door_Open: the room's 112 less 4)
    ff = box(*HOLE)

    def composite(hole=None):
        src = copy.deepcopy(base)
        src.line_hook = pegged(src)
        if hole is not None:
            hole_into(src, ff, hole)
        return src
    hole_into(m, ff, FFLOOR, PORTAL_TAG)                    # the real one (after the copies' source was taken)
    # the local frame: (x, y) -> (CX2 - x, CY2 - y), u -> LOCAL_X - u, v -> LOCAL_Y + v
    cx2 = LOCAL_X + w(0, 0)[0]
    cy2 = LOCAL_Y + w(0, 0)[1]
    yb = w(0, 256)[1]                                       # the back wall's y (T's floor)
    fy1 = LOCAL_Y + HOLE[1]                                 # the hole's local south edge (SIDE2's 378.4)
    oy = cy2 - TY                                           # T's local anchor (onside.zs user_oy)
    turn = onside.Turn.general(((1, 0, 0), (0, 0, -1), (0, 1, 0)), (0, TY, -yb / K), k=K)
    pt = onside.Turn.general(((1, 0, 0), (0, 0, 1), (0, -1, 0)), (0, TY + K * FE - K * FZM, FZS + (cy2 - fy1) / K),
                             k=K, like=turn)
    yh = ff[1] + ff[3]
    ht = onside.Turn.general(((1, 0, 0), (0, -1, 0), (0, 0, -1)), (DPIT[0], yh + DPIT[1], FFLOOR), k=1.0)
    n = len(m.chunks)
    with onside.names("AJSV"):
        info = onside.turned(m, composite(-FE), turn, control=CONTROL, tags=TAGS, name="T-106",
                             more=[(composite(FZM), pt)])
        pit = onside.turned(m, composite(), ht, control=PIT_CONTROL, tags=PIT_TAGS, name="pit-106")
    assert TAGS + info["controls"] < PIT_TAGS and PIT_TAGS + pit["controls"] < PORTAL_TAG, (info["controls"], pit["controls"])
    _hidden(m, n)
    # where they lie: THEN (AjarThen.TimeOf: y over 5944 and under 18232), on nothing of the map
    spots = [info["box"], pit["box"]]
    for bx in spots:
        assert 5944 < bx[1] and bx[3] < 18232, bx
        for poly in m.polys:
            pb = _bbox(poly)
            assert pb[2] <= bx[0] or pb[0] >= bx[2] or pb[3] <= bx[1] or pb[1] >= bx[3], (bx, pb)
    assert info["box"][3] <= pit["box"][1] or pit["box"][3] <= info["box"][1], spots
    # the floor portal (map_side2's): anchor and reference lines (Sector_SetPortal: tag, type 0 visual, plane 0 floor, 0
    # anchor / 1 the reference, alpha 0); the view moves by the reference's middle less the anchor's
    for (ax, ay), which in ((ANCHOR, 0), ((ANCHOR[0] + DPIT[0], ANCHOR[1] + DPIT[1]), 1)):
        m.sector(rect(ax, ay, ax + 64, ay + 64), floor=0, ceil=0, light=160, raw=dict(hidden=True))
        m.line((ax, ay), (ax, ay + 64), special=57, args=(PORTAL_TAG, 0, 0, which, 0), dontdraw=True)
        for p, q in (((ax, ay + 64), (ax + 64, ay + 64)), ((ax + 64, ay + 64), (ax + 64, ay)), ((ax + 64, ay), (ax, ay))):
            m.line(p, q, dontdraw=True)
    # the move's numbers (onside.zs AjarSideTurn), in the local frame: SIDE2's but for T's place and the thing
    su = (LOCAL_X - SHELF[0], LOCAL_Y + SHELF[1], NICHE_Z[0])                   # the thing in U, on the sill
    mid = NICHE_Z[0] + 26.5 if NICHE_THING else NICHE_Z[0]                      # (SOULA0: 39 over its foot less 12.5)
    # its middle turned into T (local), lying on the tray's floor (the rolled sphere 12.5 to its middle) if that is lower
    st = (su[0], oy + K * mid, max((560 - su[1]) / K, -(NICHE[3] - NICHE[1]) / K + 12.5 if NICHE_THING else -1e9))
    fx1, fx2 = sorted((LOCAL_X - HOLE[0], LOCAL_X - HOLE[2]))
    m.thing(w(136, 0)[0], TY - 64, TURN_T,                                     # (it stands in T: anywhere would do)
            user_oy=int(oy), user_dx=0, user_y0=560, user_k=float(K), user_f2=0,
            user_nowaya=1, user_yaw=180, user_cx2=float(cx2), user_cy2=float(cy2),
            user_fx1=float(fx1), user_fy1=float(fy1), user_fx2=float(fx2), user_fy2=float(LOCAL_Y + HOLE[3]),
            user_fzm=float(FZM), user_fe=float(FE), user_fzs=float(FZS),
            user_shelfx=float(su[0]), user_shelfy=float(su[1]), user_shelfz=float(su[2]), user_shelfkind=NICHE_THING,
            user_shelftx=float(st[0]), user_shelfty=float(st[1]), user_shelftz=float(st[2]))
    return dict(T=info, pit=pit, cx2=cx2, cy2=cy2, oy=oy, rooms=secs)
