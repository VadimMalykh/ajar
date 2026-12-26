"""MAP22's room 106 THEN, and the room on its side in it (PLAN.md, "The room on its side in MAP22: the design put to
him" and "MAP22: the room on its side, as built"). tools/map_dayreturn.py calls build() last of all.

The room: MAP02's guest room 106 (map_hinges2.guest, called into MAP22's map: not copied) where MAP22's hotel THEN, an
excerpt of MAP02's ground floor (ajarmap.excerpt), had left its door as a shut face: 256 square, no windows, south of
the hall, its bath through an open doorway on its west side (no door: SIDE2's guest room's), forty years new and lit by
day as the excerpt's rooms are. THEN its door opens as any room's (nothing nailed, nothing locked THEN) and stays open
(Door_Open, not Door_Raise: the copies have it open, so nothing of the room changes after it is opened); monsters cannot
cross its doorway (blockmonsters on the door's two lines: the turn's company of the hall stays out). The side lab's guest room's bedside table and lamp (bodies)
beside the bed's head; a niche high in the back wall over the bed's head; and the lying frame in the floor.

The lying frame is the side lab's (its maps, SIDE2 the guest room's and SIDE3 the lobby's, were taken out on 2026-12-22,
their generators map_side2.py and map_side3.py with them; src/zscript/onside.zs S5, S6), the same numbers in the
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

The thing in the niche: NICHE_THING (onside.zs AjarSide.PlaceShelf): 4 key 1 (the real AjarKey1, since 2026-12-22: PLAN.md,
"MAP22: key 1 in room 106, the lobby's frame a secret under a hatch"; so 106 is on the only way), 1 a soulsphere (until
then), 0 the lab's stimpack. Out of
reach upright by depth, not height. GZDoom touches a pick-up at the place a move is tried, before the wall stops the
move: a step of a move is at most his radius less 1 (15; a faster move is cut into steps), so his middle is tried up to
15 past the back wall's 16. After his play of 2026-12-21 ("I can take it without side frame, just staying on the bed":
16 into the niche, radius 8, a run into the wall from the pillow took it) it stands 22 into a niche 28 deep, radius 2:
the nearest a tried middle comes is 23, the touch needs under 18. The niche is too low to step into
(its sill 60) and too short to stand in (44). In T it lies in the niche's tray in the floor (28 deep in U, 23.3 in T:
under his step of 24, so the tray is no trap), drawn on the tray's floor under where the turned thing's middle is.
"""
import copy

import ajarmap
import look_busdoor
import map_hinges2 as mh2
import onside
import sidetrace
from udmf import Map, rect

K = 1.2
TURN_T = 20900              # AjarSideTurn (onside.zs)
DAYLIGHT = 40               # map_dayreturn.DAYLIGHT: the excerpt's rooms THEN are this much lighter than in MAP02
X0, Y0 = -1248, 144         # room 106 in MAP02 (map_hinges2.R106): its west wall, its hall wall
LIGHT = 130                 # MAP02's 106 (THEN + DAYLIGHT)
DOOR_ID = 330               # the room door's mouth line (the tests)
NICHE_THING = 4             # the niche's thing: 4 key 1 (AjarKey1), 1 a soulsphere (AjarSideShelfSoul), 0 the lab's stimpack
MID = {1: (26.5, 12.5), 4: (10, 14)}    # its picture's middle over its foot, half its width (SOULA0: 39 less 12.5; AJK1A0: 28 by 20)
# the room's own measure: u from its west wall, v from its hall wall (MAP02's guest(), at(u, v))
HOLE = (104, 74.4, 168, 228)            # the lying frame: map_side2.FF less (0, 304) (SIDE2's room starts at y 304)
NICHE = (212, 256, 252, 284)            # over the bed's head (the bed u 192..256), 28 deep behind the back wall
NICHE_Z = (60, 104)                     # (deeper than 28.8 and its tray in T is deeper than his step: a trap)
SHELF = (236, 278)                      # the thing: 22 into the niche, on its sill, 4 off its middle away from the door
                                        # (seen whole from the door past the niche's near jamb)
assert sidetrace.HOLE == (X0 + HOLE[0], Y0 - HOLE[3], X0 + HOLE[2], Y0 - HOLE[1])         # what they left forty years on
assert sidetrace.NICHE == (X0 + NICHE[0], Y0 - NICHE[3], X0 + NICHE[2], Y0 - NICHE[1]) and sidetrace.NICHE_Z == NICHE_Z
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
    if mh2.LOOK:                                            # its number, as the hall's other doors have (map_dayreturn)
        m.line(a, b, upper=f"AJ2N{mh2.LOOK}6")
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
    up, half = MID.get(NICHE_THING, (0, -1e9))
    # its middle turned into T (local), lying on the tray's floor (rolled: half its width to its middle) if that is lower
    st = (su[0], oy + K * (NICHE_Z[0] + up), max((560 - su[1]) / K, -(NICHE[3] - NICHE[1]) / K + half))
    fx1, fx2 = sorted((LOCAL_X - HOLE[0], LOCAL_X - HOLE[2]))
    m.thing(w(136, 0)[0], TY - 64, TURN_T,                                     # (it stands in T: anywhere would do)
            user_oy=int(oy), user_dx=0, user_y0=560, user_k=float(K), user_f2=0,
            user_nowaya=1, user_yaw=180, user_cx2=float(cx2), user_cy2=float(cy2),
            user_dpx=float(-DPIT[0]), user_dpy=float(-DPIT[1]),                 # (the pit's place in the local frame)
            user_fx1=float(fx1), user_fy1=float(fy1), user_fx2=float(fx2), user_fy2=float(LOCAL_Y + HOLE[3]),
            user_fzm=float(FZM), user_fe=float(FE), user_fzs=float(FZS),
            user_shelfx=float(su[0]), user_shelfy=float(su[1]), user_shelfz=float(su[2]), user_shelfkind=NICHE_THING,
            user_shelftx=float(st[0]), user_shelfty=float(st[1]), user_shelftz=float(st[2]))
    return dict(T=info, pit=pit, cx2=cx2, cy2=cy2, oy=oy, rooms=secs)


# --- the hotel's lobby THEN on its side (PLAN.md, "The lobby on its side: the design agreed, and the lab", "What MAP22
# gets", and "MAP22: the lobby on its side, as built"): the lab's (tools/onside_lobby.py) on MAP22's own lobby.
# Places in MAP02's measure, moved by the hotel THEN's (dx, dy). T lies north of everything THEN, east of room 106's T
# and pit (x -8000..-7200); the pits beside and beyond it; copy B behind the gallery's back wall (built into the map, as
# the lab's); the controls and the portals' anchors east of everything, beyond 106's.
LOBBY_TDX, LOBBY_TOY = 3200, 16500          # T: x as U's + 3200 (x -3968..-1984), U's floor its wall at y 16500
LOBBY_DPIT_A = (3200, 4750)                 # pit A: under A's hole moved this (y about 17150..17740)
LOBBY_DPIT_B = (2300, 0)                    # pit B: under T's B moved this (x -1668..316, y about 16520..17000)
LOBBY_CONTROL = (9600, 8000)                # the 3D floors' control sectors (rows 400 apart, east)
LOBBY_ANCHORS = (9600, 10400)               # the floor portals' anchor lines (references at + the pits' moves)
LOBBY_TAGS = 7000                           # sector tags 7000..8399 (106's are 6000..6990)
LOBBY_DOORWAY = (224, -16, 288, 0)          # the lobby's doorway onto the square (doorway 1: its line portal at y -16)
B_BOX = (64, 448, 192, 576)                 # before B's mouth on the gallery: no monster in it (blockmonsters round it):
                                            # he comes out of B into it (B x 96..160, its recess behind y 576) and
                                            # slides on to the rail (out of B he lands at y 464.4, his speed kept:
                                            # tests 2026-12-21), so it reaches the rail; west of it the gallery's
                                            # x 0..64 is no monster's (the design had it to y 504, the baron passing
                                            # south of it: he then stood where the player lands)
HATCH_AT = (9600, 10600)                    # the hatch's control sector
HATCH_TAG, LEAF_TAG, HATCH_CTAG, HATCH_TID, SLIP_TID = 8620, 8621, 8622, 8623, 8624
HATCH_T, SLIP_T = 20905, 20906              # AjarSideHatch (onside.zs), AjarHookSlip (map22.zs)
DESK = (48, 408, 208, 448)                  # the reception desk (map_hinges2), the key rack on the wall behind it
A_MARGIN = 32                               # the lobby's company comes out no nearer A's hole than this (its box)


def lobby(m, dx, dy):
    """The lobby THEN on its side into MAP22's map m (the hotel THEN moved by dx, dy from MAP02): frame A lying in the
    lobby's floor, frame B standing in the gallery's back wall, T, the pits and copy B (onside_lobby.build), and the lines
    that keep monsters where they belong: round A's hole, along the rail and its gap, round the box before B's mouth.
    Returns onside_lobby.build's info."""
    import onside_lobby as ol
    lb = ol.Lobby(dx, dy, LOBBY_TDX, LOBBY_TOY)
    door = lb.box(LOBBY_DOORWAY)
    base = ol.clip(m, lb, [door])
    # the doorway's far end in the copies: its line portal onto the square (Line_SetPortal) is the map's, not a copy's:
    # there it is the doorway's own face (AJFRAME, as the line shows where its portal is not drawn)
    pl = frozenset(((door[0], door[1]), (door[2], door[1])))
    assert base.lineprops.get(pl, {}).get("special") == 156, ("the doorway's portal line is not where it was", base.lineprops.get(pl))
    base.lineprops[pl] = {k: v for k, v in base.lineprops[pl].items() if k not in ("special", "args", "id")}
    n0 = len(m.chunks)
    before = [(i, _chunk_box(ch)) for i, ch in enumerate(m.chunks)]
    info = ol.build(m, base, lb, prefix="AJSM", control=LOBBY_CONTROL, tags=LOBBY_TAGS, dpit_a=LOBBY_DPIT_A,
                    dpit_b=LOBBY_DPIT_B, anchors=LOBBY_ANCHORS,
                    numbers_at=(lb.a[0] + LOBBY_TDX + 32, LOBBY_TOY + 300))
    # where they lie: THEN (AjarThen.TimeOf: y over 5944 and under 18232), on nothing of the map's own chunks (room
    # 106's T, pit and controls: onside_lobby.build looks at the map's sectors only)
    for key in ("T", "pitA", "pitB", "copyB"):
        bx = info[key]["box"]
        assert 5944 < bx[1] and bx[3] < 18232, (key, bx)
    for verts, lines, sides, sectors, _ in m.chunks[n0:]:
        for poly in _chunk_sectors((verts, lines, sides, sectors)):
            for i, _ in before:
                for q in _chunk_sectors(m.chunks[i][:4]):
                    assert poly[2] <= q[0] or poly[0] >= q[2] or poly[3] <= q[1] or poly[1] >= q[3], (poly, q)
    # the lobby's own walls lit evenly, as T's and the copies' are (the lab's, map_side3)
    _even(m, [i for i, p in enumerate(m.polys) if min(q[0] for q in p) >= dx and max(q[0] for q in p) <= dx + 512
              and min(q[1] for q in p) >= dy - 16 and max(q[1] for q in p) <= dy + 640])
    # --- what keeps monsters where they belong (walkers and fliers; the player passes) ---------------------------------
    # round A's hole: its rim, every piece of it
    ax1, ay1, ax2, ay2 = lb.a
    rim = [((ax1, ay1), (ax2, ay1)), ((ax2, ay1), (ax2, ay2)), ((ax2, ay2), (ax1, ay2)), ((ax1, ay2), (ax1, ay1))]

    def on(p, a, b):
        return ((b[0] - a[0]) * (p[1] - a[1]) == (b[1] - a[1]) * (p[0] - a[0])
                and min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1]))
    def length(key):
        p, q = tuple(key)
        return abs(q[0] - p[0]) + abs(q[1] - p[1])
    pieces = [key for key in m.lineprops if any(all(on(p, a, b) for p in key) for a, b in rim)]
    assert abs(sum(length(k) for k in pieces) - 2 * (ax2 - ax1 + ay2 - ay1)) < 1e-6, pieces    # (hole_into's, whole)
    for key in pieces:
        m.lineprops[key]["blockmonsters"] = True
    hatch(m, lb, pieces)
    slip(m, lb)
    # along the whole rail and its gap: no monster of the lobby comes onto the gallery, the baron never leaves it (the
    # excerpt's lines: the two runs, the gap, the key rack's piece of the west run)
    rail = [key for key in m.lineprops if all(p[1] == lb.face and dx <= p[0] <= dx + 512 for p in key)]
    assert {(min(p[0] for p in k) - dx, max(p[0] for p in k) - dx) for k in rail} >= {(0, 224), (224, 288), (288, 512)}, rail
    for key in rail:
        m.lineprops[key]["blockmonsters"] = True
    # the box before B's mouth: the gallery cut round it (after the copies' source was taken: the copies are the room as
    # built), its open sides blocking monsters (its side along the rail is the rail's, blocking already)
    gi = [i for i, p in enumerate(m.polys) if _bbox(p) == (dx, lb.face, dx + 512, lb.wall)]
    assert len(gi) == 1 and m.sectors[gi[0]]["floor"] == ol.GZ, gi
    bb = lb.box(B_BOX)
    ol.carve(m, gi[0], [(bb, dict(floor=ol.GZ))])
    for a, b in (((bb[0], bb[3]), (bb[0], bb[1])), ((bb[0], bb[1]), (bb[2], bb[1])), ((bb[2], bb[1]), (bb[2], bb[3]))):
        if a[1] == b[1] == lb.face:
            continue                            # (a key of its own there would take the rail's props off that piece)
        m.line(a, b, blockmonsters=True)
    # the key rack behind the desk, one picture on the face under the gallery (x 48..208): the box cuts its line at 64 and
    # 192, and its pieces took the plain rail's properties (the rack was gone, 2026-12-21 to 12-22): each its part of it
    if mh2.LOOK:
        kx1, kx2 = dx + DESK[0], dx + DESK[2]
        rack = m.lineprops[frozenset(((kx1, lb.face), (kx2, lb.face)))]
        assert rack.get("lower", "").startswith("AJ2Y"), rack
        assert kx1 < bb[0] < bb[2] < kx2, bb
        for a, b in ((kx1, bb[0]), (bb[0], bb[2]), (bb[2], kx2)):
            m.line((a, lb.face), (b, lb.face), **dict(rack, exact="lower", whole=((kx1, lb.face), (kx2, lb.face))))
    info.update(base=base, a_margin=A_MARGIN, b_box=bb)
    info["door"] = doorway(m, lb, info, n0)
    return info


def hatch(m, lb, rim):
    """The hatch over A (AjarSideHatch, onside.zs; as MAP26's, entry26.hatch): the hole's 3D floor (a solid one, its top the
    leaf flush with the lobby's floor), its control sector and its thing; the lines at its edge used by hand; nothing of it
    on the automap. `rim`: the line properties' keys of the hole's edge."""
    import onside_lobby as ol
    n = mh2.LOOK or "1"
    x, y = HATCH_AT
    ax1, ay1, ax2, ay2 = lb.a
    lx1, ly1, lx2, ly2 = lb.box(ol.LEAF)
    light = next(s["light"] for p, s in zip(m.polys, m.sectors) if _bbox(p)[2] == ax1 and s["ftex"] == "AJTRIMF")
    # (its floor's flat and panning are the leaf's when it lies open: AjarSideHatch takes them from here)
    m.sector(rect(x, y, x + 64, y + 64), floor=-ol.LEAF_H, ceil=0, light=light, wall="AJTRIM", ftex=f"AJ2G{n}B", ctex=f"AJ2G{n}T",
             id=HATCH_CTAG, raw=dict(hidden=True, xpanningceiling=float(-ax1 % 64), ypanningceiling=float(ay2 % 154),
                                     xpanningfloor=float(-lx1 % 32), ypanningfloor=float(ly2 % 154)))
    m.line((x, y), (x, y + 64), special=160, args=(HATCH_TAG, 1, 1, 255, 0), dontdraw=True)
    for p, q in (((x, y + 64), (x + 64, y + 64)), ((x + 64, y + 64), (x + 64, y)), ((x + 64, y), (x, y))):
        m.line(p, q, dontdraw=True)
    m.thing((ax1 + ax2) / 2, (ay1 + ay2) / 2, HATCH_T, id=HATCH_TID, user_x1=float(ax1), user_y1=float(ay1), user_x2=float(ax2),
            user_y2=float(ay2), user_ctag=HATCH_CTAG, user_leaftag=LEAF_TAG, user_leafh=ol.LEAF_H)
    # used from either side of a line (its thing refuses while somebody stands on the leaf)
    use = dict(special=130, args=(HATCH_TID,), playeruse=True, playeruseback=True, repeatspecial=True, dontdraw=True)
    for key in rim:
        m.lineprops[key].update(use)
    r = lb.box(ol.RIM)
    for a, b in (((r[0], r[1]), (r[2], r[1])), ((r[2], r[1]), (r[2], r[3])), ((r[2], r[3]), (r[0], r[3])), ((r[0], r[3]), (r[0], r[1]))):
        m.line(a, b, **use)
    for a, b in (((lx1, ly1), (lx2, ly1)), ((lx2, ly1), (lx2, ly2)), ((lx2, ly2), (lx1, ly2)), ((lx1, ly2), (lx1, ly1))):
        m.line(a, b, dontdraw=True)


def slip(m, lb):
    """USE at the desk from the lobby's side (every way to the rack crosses the desk's edge) says what hook 1 shows."""
    x1, y1, x2, y2 = lb.box(DESK)
    for a, b in (((x1, y1), (x2, y1)), ((x1, y1), (x1, y2)), ((x2, y1), (x2, y2))):
        m.line(a, b, special=130, args=(SLIP_TID,), playeruse=True, playeruseback=True, repeatspecial=True)
    m.thing((x1 + x2) / 2, (y1 + y2) / 2, SLIP_T, id=SLIP_TID)


# --- the doorway onto the square, in T and the copies (PLAN.md, "MAP22: the lobby on its side, as built", "The doorway
# in T and the copies"). In U the doorway's far end is a line portal onto the square; in T and the copies it was the
# portal line's own face. Now each copy where the far end can be seen goes on through it into the outside as it is seen
# from the lobby, turned as that copy is: the square's arch beyond the doorway (16 deep, its jambs AJARCH, 144 high), the
# paving before the hotel and the asphalt beyond, 640 on, lit as the square by day; the sky everywhere else (no far
# houses, no bus). Built as a source in U's measure (outside_src) and turned by onside.turned with the copy's own turn
# moved to free ground, joined to the copy by a portal: T's far end (a ceiling) by a ceiling portal, pit B's (a floor,
# seen through B's floor portal) by a floor portal, copy B's (a wall) by a line portal. The sky: F_SKY1 planes, and
# beside each wall of the outside a closed sector with F_SKY1 planes (GZDoom draws the sky over a wall whose back sector
# is closed and sky like its front: hw_walls.cpp SkyTop, SkyBottom; a lower sky only where the line has no lower
# texture), all tagged with MAP22's sky transfer (AJ22SKY). Pit A: its far end cannot be seen through A (the hole's
# depth keeps the eye's slope over 0.42; the doorway lies 266 beyond A's far end, its top 96 under the portal's plane).
SQUARE_ARCH = (224, -32, 288, -16)          # the square's arch outside the doorway (MAP02's measure; the square's 1677)
OUT_X = (-64, 576)                          # the outside's width, and its far end: the ground runs on 640 past the arch
OUT_Y = -656
OUT_TOP = 512                               # the square's sky (its sectors' ceilings)
SKY_MARK = "AJFRAME"                        # (the source's sky faces: never laid; F_SKY1 or a closed sky sector instead)
SKY_TAG = 2200                              # map_dayreturn.SKY_TAG: the sky transfer's tag
DOOR_TAGS = 8400                            # the outsides' 3D floors' tags (8400.., 8450.., 8500..), the portals' 8600..
DOOR_IDS = (8602, 8603)                     # copy B's line portal: its line (the far end), the outside's line
DOOR_D = dict(T=(4800, 0), pitB=(3600, 0), copyB=(10400, 3000))     # each outside: its copy's turn moved this far
DOOR_CONTROL = (1536, 17400)                # the outsides' control sectors, rows 200 apart, and the portals' anchors
DOOR_ANCHORS = (5000, 17900)
# T's sky (task map22-small-mends, 2026-12-23): looking up T's doorway he looks at U's horizon, but the engine's sky is the
# world's, upright: over him was its cap, a plain blue. So the sky of T's outside is a sky box: a room apart (SKY_ROOM)
# whose ceiling and walls show THEN's sky laid on its side as T is (gfx_side.sky_box: the engine's dome of the same
# picture, turned), seen from its middle (SkyViewpoint) in every sky plane and sky wall of the outside (a SkyPicker in each
# of its sectors), at no distance and without a seam, as a sky. Pit B's and copy B's outsides keep the engine's.
SKY_ROOM = (3000, 17300)                    # its south-west corner
SKY_SIDE, SKY_UP, SKY_DOWN = 480, 200, 10   # its side, and its ceiling and floor from the viewpoint's height (the engine
                                            # draws heights K times: 200 up is seen as 240, half the side)
SKY_TID = 8610
SKY_PICS = dict(top="AJSMSKT", n="AJSMSKN", e="AJSMSKE", s="AJSMSKS", w="AJSMSKW")
SKY_BOX = {}                                # what gfx_side draws them from: sky (the picture's name)


def outside_src(lb):
    """The square beyond the doorway as the lobby sees it, in the map's measure (U moved by lb.dx, lb.dy): a source for
    onside.turned. Its sky faces (the ceilings, the far end, the sides, the facade's back) show SKY_MARK."""
    import onside_lobby as ol
    src = Map()
    x1, x2 = OUT_X

    def sec(b, floor, ftex, light, side=SKY_MARK, raw=None):
        return src.sector(rect(*lb.box(b)), floor=floor, ceil=OUT_TOP, light=light, wall=SKY_MARK, ftex=ftex,
                          ctex=SKY_MARK, side=side, raw=raw)
    pan = dict(ypanningfloor=32.0)          # (the square's flats are laid from its own origin: y 32 off the lobby's)
    ax1, ay1, ax2, ay2 = SQUARE_ARCH
    look = look_busdoor.arch("E", ax1 + lb.dx, ay1 + lb.dy, 176)            # (AJAR_BUSDOOR; unset: the pale arch)
    sec(SQUARE_ARCH, 0, look["ftex"] if look else "AJARCHF", look["light"] if look else 176, raw=look["raw"] if look else pan)
    sec((x1, ay1, ax1, ay2), 144, "AJTRIMF", 170, side="AJARCH")         # the facade 144 high, the arch's jambs
    sec((ax2, ay1, x2, ay2), 144, "AJTRIMF", 170, side="AJARCH")
    sec((176, -80, x2, ay1), 0, "AJJ1PV", 244, raw=pan)                     # the paving before the hotel (the square's 162)
    sec((x1, -80, 176, ay1), 0, "AJJ1AS", 224, raw=pan)                     # the asphalt
    sec((x1, OUT_Y, x2, -80), 0, "AJJ1AS", 224, raw=pan)
    for x in (ax1, ax2):                    # the jambs: laid from the arch's sky (512) down, as the square's 5186, 5187
        a, b = (x + lb.dx, ay1 + lb.dy), (x + lb.dx, ay2 + lb.dy)
        if look:                            # (its picture is 96 high, the bus's lintel: from there down, and again above it)
            src.line(a, b, lower=look["left"] if x == ax1 else look["right"], lowery=144 - 96)
        else:
            src.line(a, b, lower="AJARCH", dontpegbottom=True)
    assert ol.FACE_Y > 0 and SQUARE_ARCH[3] == LOBBY_DOORWAY[1]
    return src


def _ids(d):
    return [d["id"]] + [int(t) for t in str(d.get("moreids", "")).split()] if "id" in d else []


def _add_id(d, tag):
    if "id" not in d:
        d["id"] = tag
    else:
        d["moreids"] = (str(d.get("moreids", "")) + " " + str(tag)).strip()


def _cells(chunk, box, key, z):
    """The chunk's sectors inside box (x1, y1, x2, y2) whose `key` (heightfloor, heightceiling) is z."""
    verts, lines, sides, sectors = chunk[:4]
    pts = {}
    for ld in lines:
        for k in ("sidefront", "sideback"):
            if k in ld:
                pts.setdefault(sides[ld[k]]["sector"], []).extend((verts[ld["v1"]], verts[ld["v2"]]))
    e = 1e-6
    return [s for s, v in pts.items() if box[0] - e <= min(p[0] for p in v) and max(p[0] for p in v) <= box[2] + e
            and box[1] - e <= min(p[1] for p in v) and max(p[1] for p in v) <= box[3] + e
            and abs(sectors[s][key] - z) < 1e-6]


def _skyed(m, jobs, chunk, sky_up, unseen_up, unseen_wall=None):
    """The outside's faces that show SKY_MARK: a plane facing sky_up (-1 a ceiling, 1 a floor) becomes F_SKY1, a wall gets a
    closed sky sector behind it; planes facing unseen_up, and the one-sided walls unseen_wall(a, b) says, are never seen
    (the eye is always on their back), laid with AJTRIM. Their pictures are not baked. Returns the number of sky planes
    and sky walls."""
    import onside
    verts, lines, sides, sectors, _ = chunk
    sky_planes, plain, sky_cols = set(), set(), set()
    for name, kind, d in jobs:
        look, turn = d["look"], d["turn"]
        if kind == "flat":
            n = turn.nback(0, 0, d["up"])
            seen = {(look.surface(turn.backT(((r[0] + r[2]) / 2, (r[1] + r[3]) / 2, d["z"])), n) or (0, None))[1]
                    for r in d["rects"]} - {None}
            sky = SKY_MARK in seen
            assert not sky or seen == {SKY_MARK}, (name, seen)
            if d["up"] == unseen_up:
                plain.add(name)
            elif sky:
                assert d["up"] == sky_up, (name, d["up"])
                sky_planes.add(name)
        else:
            (sx, sy), (ax, ay), L = d["start"], d["along"], d["length"]
            p = (sx + ax * L / 2, sy + ay * L / 2, d["top"] - d["height"] / 2)
            f = look.surface(turn.backT(p), turn.nback(*d["normal"]))
            if f is not None and f[1] == SKY_MARK:
                sky_cols.add(name)
    if unseen_wall:
        for ld in lines:
            sd = sides[ld["sidefront"]]
            if "sideback" not in ld and sd.get("texturemiddle") in sky_cols and unseen_wall(verts[ld["v1"]], verts[ld["v2"]]):
                plain.add(sd["texturemiddle"])
                sky_cols.discard(sd["texturemiddle"])
                sd["texturemiddle"] = "AJTRIM"
                for k in [k for k in sd if k.startswith("scale") or k.startswith("offset")]:
                    del sd[k]
    for s in sectors:
        for part in ("floor", "ceiling"):
            if s.get("texture" + part) in sky_planes:
                s["texture" + part] = "F_SKY1"
                if SKY_TAG not in _ids(s):
                    _add_id(s, SKY_TAG)
            elif s.get("texture" + part) in plain:
                s["texture" + part] = "AJTRIMF"
                for k in ("xpanning", "ypanning", "xscale", "yscale"):
                    s.pop(k + part, None)
    walls = [ld for ld in lines if sides[ld["sidefront"]].get("texturemiddle") in sky_cols]
    for ld in lines:
        for k in ("sidefront", "sideback"):
            if k in ld and (sides[ld[k]].get("texturetop") in sky_cols or sides[ld[k]].get("texturebottom") in sky_cols):
                raise SystemExit(f"side22: the outside has a sky face on a two-sided line: {ld}")
    assert all("sideback" not in ld for ld in walls)
    # the closed sky sectors: one height for all, the lowest floor beside them under a sky ceiling, the highest
    # ceiling over a sky floor (so no wall part of theirs is ever drawn)
    fronts = [sectors[sides[ld["sidefront"]]["sector"]] for ld in walls]
    h = min(s["heightfloor"] for s in fronts) if sky_up == -1 else max(s["heightceiling"] for s in fronts)
    vidx = {tuple(v): i for i, v in enumerate(verts)}
    seg = {}
    for i, ld in enumerate(lines):
        seg[(ld["v1"], ld["v2"])] = i

    def vi(p):
        p = (float(p[0]), float(p[1]))
        if p not in vidx:
            vidx[p] = len(verts)
            verts.append(p)
        return vidx[p]
    for ld in walls:
        a, b = verts[ld["v1"]], verts[ld["v2"]]
        L = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
        nx, ny = -(b[1] - a[1]) / L * 8, (b[0] - a[0]) / L * 8         # (the left of v1 -> v2: away from the front)
        sectors.append(dict(heightfloor=h, heightceiling=h, texturefloor="F_SKY1", textureceiling="F_SKY1",
                            lightlevel=200, id=SKY_TAG, hidden=True))
        si = len(sectors) - 1
        sd = sides[ld["sidefront"]]
        for k in [k for k in sd if k != "sector"]:
            del sd[k]
        sides.append(dict(sector=si))
        ld.update(sideback=len(sides) - 1, twosided=True)
        ld.pop("blocking", None)
        v1, v2, v1o, v2o = ld["v1"], ld["v2"], vi((a[0] + nx, a[1] + ny)), vi((b[0] + nx, b[1] + ny))
        for p, q in ((v1, v1o), (v1o, v2o), (v2o, v2)):      # (the strip on their right: v2 v1 v1o v2o clockwise)
            sides.append(dict(sector=si))
            if (q, p) in seg:                               # (a strip beside it: the line between them two-sided)
                other = lines[seg[(q, p)]]
                other.update(sideback=len(sides) - 1, twosided=True)
                other.pop("blocking", None)
                continue
            lines.append(dict(v1=p, v2=q, sidefront=len(sides) - 1, blocking=True, dontdraw=True))
            seg[(p, q)] = len(lines) - 1
    keep = [j for j in onside.JOBS if j[0] not in sky_planes | plain | sky_cols]
    onside.JOBS[:] = keep
    return len(sky_planes), len(walls)


def _sky_box(m, outside):
    """T's sky (SKY_ROOM, above): the room, its viewpoint, and a picker in every sector of the chunk `outside` whose ceiling
    is the sky."""
    import onside_lobby as ol
    assert abs(SKY_UP * ol.K - SKY_SIDE / 2) < 1e-6
    sky = [p["upper"] for p in m.lineprops.values() if p.get("special") == 190 and tuple(p.get("args", ()))[:2] == (SKY_TAG, 255)]
    assert len(sky) == 1, sky
    SKY_BOX["sky"] = sky[0]
    assert not any(t.get("id") == SKY_TID for t in m.things)
    x, y = SKY_ROOM
    d = SKY_SIDE
    verts = [(float(x), float(y)), (float(x), float(y + d)), (float(x + d), float(y + d)), (float(x + d), float(y))]
    sides = [dict(sector=0, texturemiddle=SKY_PICS[k], scaley_mid=ol.K) for k in "wnes"]     # (each from its left as seen)
    lines = [dict(v1=i, v2=(i + 1) % 4, sidefront=i, blocking=True) for i in range(4)]
    # (the flat's picture begins at the room's north-west corner)
    sectors = [dict(heightfloor=0, heightceiling=SKY_UP + SKY_DOWN, texturefloor="AJTRIMF", textureceiling=SKY_PICS["top"],
                    lightlevel=255, xpanningceiling=float(-x % d), ypanningceiling=float((y + d) % d))]
    every = dict({f"skill{k}": True for k in range(1, 6)}, single=True, coop=True, dm=True)
    m.chunks.append((verts, lines, sides, sectors, [dict(x=x + d / 2, y=y + d / 2, height=float(SKY_DOWN), type=9080, angle=0,
                                                         id=SKY_TID, **every)]))
    n = 0
    for i, s in enumerate(outside[3]):
        if s["textureceiling"] == "F_SKY1" and s["heightceiling"] > s["heightfloor"]:
            x1, y1, x2, y2 = _cell_box(outside, i)
            outside[4].append(dict(x=(x1 + x2) / 2, y=(y1 + y2) / 2, type=9081, angle=0, arg0=SKY_TID, arg1=1, **every))   # (1: the ceiling)
            n += 1
    assert n
    return n


def doorway(m, lb, info, n0):
    """The outside beyond the doorway's far end, in T, pit B and copy B (above). n0: the first of the lobby's chunks
    (T, pit A, pit B, copy B, in onside_lobby.build's order)."""
    import onside
    import onside_lobby as ol
    K_ = ol.K
    turn = onside.Turn(lb.wall, lb.tdx, lb.toy, k=K_)
    pb_b = (lb.tdx + LOBBY_DPIT_B[0], lb.toy + K_ * (ol.BZ[0] + ol.BZ[1]) + LOBBY_DPIT_B[1], -(lb.wall + ol.B_T) / K_)
    hb_b = (0, 2 * lb.wall + ol.B_T, ol.BZ[0] + ol.BZ[1])
    PB_R, HB_R = ((1, 0, 0), (0, 0, -1), (0, 1, 0)), ((1, 0, 0), (0, -1, 0), (0, 0, -1))
    turns = dict(T=turn, pitB=onside.Turn.general(PB_R, pb_b, k=K_), copyB=onside.Turn.general(HB_R, hb_b, k=1.0))
    moved = dict(T=onside.Turn(lb.wall, lb.tdx + DOOR_D["T"][0], lb.toy + DOOR_D["T"][1], k=K_),
                 pitB=onside.Turn.general(PB_R, (pb_b[0] + DOOR_D["pitB"][0], pb_b[1] + DOOR_D["pitB"][1], pb_b[2]), k=K_),
                 copyB=onside.Turn.general(HB_R, (hb_b[0] + DOOR_D["copyB"][0], hb_b[1] + DOOR_D["copyB"][1], hb_b[2]),
                                           k=1.0))
    chunks = dict(T=m.chunks[n0], pitB=m.chunks[n0 + 2], copyB=m.chunks[n0 + 3])
    dx1, dx2 = LOBBY_DOORWAY[0] + lb.dx, LOBBY_DOORWAY[2] + lb.dx
    far = LOBBY_DOORWAY[1] + lb.dy                          # the far end's y in U
    used = {t for s in m.sectors for t in ([s["id"]] if s["id"] else []) + [int(x) for x in
            str(s["raw"].get("moreids", "")).split()]}
    used |= {t for ch in m.chunks for s in ch[3] for t in _ids(s)}
    lids = {p.get("id") for p in m.lineprops.values()} | {ld.get("id") for ch in m.chunks for ld in ch[1]}
    assert not used & set(range(DOOR_TAGS, DOOR_TAGS + 210)), sorted(used & set(range(DOOR_TAGS, DOOR_TAGS + 210)))
    assert not lids & set(DOOR_IDS), lids & set(DOOR_IDS)
    out = {}
    before = [b for ch in m.chunks for b in _chunk_sectors(ch[:4])] + [_bbox(p) for p in m.polys]
    n1, np0 = len(m.chunks), len(m.polys)
    for k, (key, sky_up, unseen_up) in enumerate((("T", -1, 1), ("pitB", 1, -1), ("copyB", 1, None))):
        tn, mv = turns[key], moved[key]
        # the far end in the copy: where the turn puts the doorway's far plane (a ceiling, a floor or a wall)
        pts = [tn.p(x, far, z) for x in (dx1, dx2) for z in (0, 96)]
        box = (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts))
        j0 = len(onside.JOBS)
        with onside.names("AJSM"):
            res = onside.turned(m, outside_src(lb), mv, control=(DOOR_CONTROL[0], DOOR_CONTROL[1] + 200 * k),
                                tags=DOOR_TAGS + 50 * k, name="outside " + key)
        assert res["controls"] < 50, res["controls"]
        unseen = None
        if key == "copyB":                  # (the facade's back, beside and in the arch: the line portal's other end)
            yb = box[1] + DOOR_D["copyB"][1]
            unseen = lambda a, b: abs(a[1] - yb) < 1e-6 and abs(b[1] - yb) < 1e-6
        planes, walls = _skyed(m, onside.JOBS[j0:], m.chunks[-1], sky_up, unseen_up, unseen)
        res.update(sky_planes=planes, sky_walls=walls)
        if key == "T":
            t_out = m.chunks[-1]
        ch = chunks[key]
        if key == "copyB":
            # a line portal (Line_SetPortal: the outside's line, type 0 visual, no plane anchor: the same heights)
            verts, lines, sides = ch[:3]
            src = [ld for ld in lines if "sideback" not in ld and all(abs(verts[ld[v]][1] - box[1]) < 1e-6 and
                   dx1 - 1e-6 <= verts[ld[v]][0] <= dx2 + 1e-6 for v in ("v1", "v2"))]
            assert len(src) == 1 and abs(box[1] - box[3]) < 1e-6, (src, box)
            src[0].update(id=DOOR_IDS[0], special=156, arg0=DOOR_IDS[1])
            ov, ol_, _ = m.chunks[-1][:3]
            y = box[1] + DOOR_D["copyB"][1]
            tgt = [ld for ld in ol_ if "sideback" not in ld and all(abs(ov[ld[v]][1] - y) < 1e-6 and
                   dx1 + DOOR_D["copyB"][0] - 1e-6 <= ov[ld[v]][0] <= dx2 + DOOR_D["copyB"][0] + 1e-6 for v in ("v1", "v2"))]
            assert len(tgt) == 1, tgt
            a, b = [verts[src[0][v]] for v in ("v1", "v2")]
            c, d = [ov[tgt[0][v]] for v in ("v1", "v2")]
            assert abs(a[0] + DOOR_D["copyB"][0] - d[0]) < 1e-6 and abs(b[0] + DOOR_D["copyB"][0] - c[0]) < 1e-6, (a, b, c, d)
            tgt[0]["id"] = DOOR_IDS[1]
            res["cells"] = 0
        else:
            # a sector portal on the far end's cells (Sector_SetPortal: tag, 0 displaced, plane, 0 anchor / 1 reference)
            hkey = "heightceiling" if key == "T" else "heightfloor"
            zf = pts[0][2]
            cells = _cells(ch, box, hkey, zf)
            area = sum((r[2] - r[0]) * (r[3] - r[1]) for r in (_cell_box(ch, s) for s in cells))
            assert cells and abs(area - (box[2] - box[0]) * (box[3] - box[1])) < 1e-3, (key, cells, box)
            tag = DOOR_TAGS + 200 + k
            for s in cells:
                _add_id(ch[3][s], tag)
            plane = 1 if key == "T" else 0
            ax, ay = DOOR_ANCHORS[0] + 200 * k, DOOR_ANCHORS[1]
            for (px, py), which in (((ax, ay), 0), ((ax + DOOR_D[key][0], ay + DOOR_D[key][1]), 1)):
                m.sector(rect(px, py, px + 64, py + 64), floor=0, ceil=0, light=160, raw=dict(hidden=True))
                m.line((px, py), (px, py + 64), special=57, args=(tag, 0, plane, which, 0), dontdraw=True)
                for p, q in (((px, py + 64), (px + 64, py + 64)), ((px + 64, py + 64), (px + 64, py)), ((px + 64, py), (px, py))):
                    m.line(p, q, dontdraw=True)
            res["cells"] = len(cells)
        out[key] = res
    out["T"]["sky_box"] = _sky_box(m, t_out)
    _hidden(m, n1)
    # where they lie: THEN, on nothing made before, nor on each other
    mine = [_chunk_sectors(ch[:4]) for ch in m.chunks[n1:]] + [[_bbox(p)] for p in m.polys[np0:]]
    for i, group in enumerate(mine):
        for b in group:
            assert 5944 < b[1] and b[3] < 18232, b
            for q in before + [q for g in mine[i + 1:] for q in g]:
                assert q[2] <= b[0] or q[0] >= b[2] or q[3] <= b[1] or q[1] >= b[3], (b, q)
    return out


def _cell_box(chunk, s):
    verts, lines, sides = chunk[:3]
    v = [verts[ld[e]] for ld in lines for k in ("sidefront", "sideback") if k in ld and sides[ld[k]]["sector"] == s
         for e in ("v1", "v2")]
    return (min(p[0] for p in v), min(p[1] for p in v), max(p[0] for p in v), max(p[1] for p in v))


def _chunk_sectors(chunk):
    """The bounding boxes of a chunk's sectors (x1, y1, x2, y2)."""
    verts, lines, sides, sectors = chunk[:4]
    pts = {}
    for ld in lines:
        for k in ("sidefront", "sideback"):
            if k in ld:
                si = sides[ld[k]]["sector"]
                pts.setdefault(si, []).extend((verts[ld["v1"]], verts[ld["v2"]]))
    return [(min(p[0] for p in v), min(p[1] for p in v), max(p[0] for p in v), max(p[1] for p in v))
            for v in pts.values()]


def _chunk_box(chunk):
    verts = chunk[0]
    return (min(v[0] for v in verts), min(v[1] for v in verts), max(v[0] for v in verts), max(v[1] for v in verts))
