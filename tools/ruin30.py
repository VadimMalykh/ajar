"""MAP30's theatre (MAP03) and hotel (MAP02) AFTER as ruins: the old hall's way ("same ruined condition", Vadim), task
`map30-places`, stage 2 (PLAN.md, "MAP30: the theatre and the hotel AFTER, as designed" and its "Stage 2 as built").
tools/places30.py calls theatre() and hotel() on its copies of MAP03 and MAP02 before it lifts them (their own
coordinates), and dress() on MAP30 once both are lifted. The pictures are tools/gfx_places30.py's.

Each place is Doom's from one side and its own walls eighty years on from the other, with a ragged break between:

  the theatre  its own east of the break: the stage, backstage, the pit and the front of the house; Doom's marble and
               red west of it: the back stalls, the gods, the west of the circle and the bridge, the way out, the
               foyer, the bar and the cloakroom. The break runs across the house at x 384..512 (walls: composites of
               the aged wall broken off over MARBLE1, laid on x 384..512; floors: the line BREAK_T, ragged). The rows of
               seats, the tiers' fronts and their railings and the box office counter are left standing in Doom's
               part, aged. The roof is down over the pit and the front stalls' south side: the sky through an
               irregular hole, the bridge fallen there, the south wall's top broken off over a pocket under the open
               sky (the cacodemons'), and the rubble a mound against the stage's front (BOX_T, re-laid in pieces).
  the hotel    its own east of the break: the lobby, the hall's east part, rooms 101 and 102, the east halves of 103
               and 104; Doom's wood and panels west of it: the hall's west part, the west halves of 103 and 104 with
               their baths, 105, 106, the dining room and the kitchen. The break runs through the hall at x -768..-704
               (BREAK_HALL) and through rooms 103 and 104 at x -704..-640 (BREAK_ROOM). The dining room's roof is down
               over its south side (BOX_D): sky, a mound of Doom's rubble against its south wall.
"""
import ajarend
from udmf import rect, _clockwise

# --- shared --------------------------------------------------------------------------------------------------------
RUBBLE_TOP, RUBBLE_SIDE = "AJ30TU", "AJ30TV"        # the theatre's rubble: plaster, brick, slate, timber, damask
BLOCK_WALL, BLOCK_ROOF, BLOCK_TOP, BLOCK_SLATE = "AJ30TKW", "AJ30TKR", "AJ30TKT", "AJ30TKS"   # fallen blocks
ROOF_EDGE_T = "AJ30TE"                              # the theatre's roof broken round its hole (plaster, lath, joists)
ROOF_EDGE_H = "WOOD12"                              # the hotel's: Doom's boards (the dining room is Doom's)
DOOM_RUBBLE = ("FLOOR6_2", "SP_ROCK1")              # Doom's rubble (the old hall's mound): the dining room's
SKY_T, SKY_H = 512, 192                             # the holes' skies (the roofs at 448 and 128)


def area(p):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1]))) / 2


def at(poly_pts, y):
    """x on the polyline [(x, y), ...] (y rising) at y, rounded."""
    for (ax, ay), (bx, by) in zip(poly_pts, poly_pts[1:]):
        if ay <= y <= by:
            return ax if by == ay else round(ax + (bx - ax) * (y - ay) / (by - ay))
    raise ValueError(y)


def split_x(s, i, line):
    """The rectangle sector i of s cut in two by the polyline `line` [(x, y), ...] (y rising, across it): i keeps the
    west part, a new sector (a copy) the east. Returns the new index."""
    p = s.polys[i]
    x1, y1, x2, y2 = min(v[0] for v in p), min(v[1] for v in p), max(v[0] for v in p), max(v[1] for v in p)
    assert len(p) == 4 and len({v[0] for v in p}) == 2, (i, p)
    cut = [(at(line, y1), y1)] + [(x, y) for x, y in line if y1 < y < y2] + [(at(line, y2), y2)]
    assert all(x1 < x < x2 for x, _ in cut), (i, p, cut)
    s.polys[i] = _clockwise([(x1, y1), (x1, y2)] + cut[::-1])
    s.polys.append(_clockwise(cut + [(x2, y2), (x2, y1)]))
    s.sectors.append(dict(s.sectors[i]))
    return len(s.sectors) - 1


def bands(bounds, Y, spec):
    """Pieces between boundaries: bounds[k] the x of boundary k at each row of Y; spec[k] the pieces of band k (between
    bounds k and k + 1) from south to north, each (lo, hi, props) with lo, hi cuts (row at its west end, row at its
    east end). Returns [(poly, props)]."""
    out = []
    for k, pieces in enumerate(spec):
        W, E = bounds[k], bounds[k + 1]
        assert pieces[0][0] == (0, 0) and pieces[-1][1] == (len(Y) - 1, len(Y) - 1), k
        for (lo, hi, props), nxt in zip(pieces, pieces[1:] + [None]):
            assert nxt is None or nxt[0] == hi, (k, lo, hi)
            assert lo[0] <= hi[0] and lo[1] <= hi[1] and (lo[0] < hi[0] or lo[1] < hi[1]), (k, lo, hi)
            poly = [(W[r], Y[r]) for r in range(lo[0], hi[0] + 1)] + [(E[r], Y[r]) for r in range(hi[1], lo[1] - 1, -1)]
            out.append((poly, props))
    return out


def hole_edges(s, pieces, edge, sky):
    """Every edge of a piece under the sky whose other side is not under it gets the roof's broken edge as its
    upper (pieces: [(poly, props)])."""
    def inside(pt, poly):
        x, y, k = pt[0], pt[1], False
        for (ax, ay), (bx, by) in zip(poly, poly[1:] + poly[:1]):
            if (ay > y) != (by > y) and x < ax + (y - ay) * (bx - ax) / (by - ay):
                k = not k
        return k
    skies = [p for p, pr in pieces if pr.get("ctex") == "F_SKY1"]
    for poly in skies:
        for a, b in zip(poly, poly[1:] + poly[:1]):
            L = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            nx, ny = (b[1] - a[1]) / L, -(b[0] - a[0]) / L
            out = [q for q in ((mx + nx, my + ny), (mx - nx, my - ny)) if not inside(q, poly)]
            if out and not any(inside(out[0], q) for q in skies):
                s.line(a, b, upper=edge)


def lay(s, slots, pieces):
    """The pieces [(poly, props)] put into the sector slots `slots` (indices of sectors taken out) and after them."""
    for k, (poly, props) in enumerate(pieces):
        if k < len(slots):
            s.polys[slots[k]] = _clockwise(list(poly))
            s.sectors[slots[k]] = props
        else:
            s.polys.append(_clockwise(list(poly)))
            s.sectors.append(props)


# === the theatre (MAP03's coordinates) =================================================================================
# The break across the house: walls at x 384..512 (a 128 composite, BREAK_X), the floor along BREAK_T (x at y, y
# rising: the stalls' aisle x 368..448, the circle x 320..480, the bridge).
BREAK_X = (384, 512)
BREAK_T = [(436, -96), (414, -64), (432, -30), (420, 0), (404, 40), (416, 64), (430, 112), (398, 150), (420, 210),
           (392, 260), (414, 330), (402, 384), (426, 416), (396, 480), (418, 512), (404, 580), (430, 650), (400, 720),
           (422, 790), (410, 832), (416, 896), (440, 940), (404, 976), (452, 1024), (420, 1060), (436, 1088)]
STALLS_AISLE = (101, 102, 103, 104, 105, 106, 107)   # MAP03's stalls between the seats x 368..448 (cut by BREAK_T)
CIRCLE_WEST = (211, 212, 213)                        # the circle x 320..480
BRIDGE = 257                                         # the lighting bridge x 0..1152, y -96..0 at 288
STAGE = 168                                          # the stage x 1152..1792, y 0..640 (its sector 169 north of it)
PIT_STEP, PIT = 166, 167
TAKEN_T = (157, 158, 159)                           # the stalls x 880..1024, y 0..416: in BOX_T whole
BOX_T = (880, 0, 1216, 416)                         # the mound and the hole; and the bridge x BRIDGE_END..1152, y -96..0
BRIDGE_END = [(884, -96), (872, -70), (890, -46), (868, -22), (880, 0)]    # the bridge's broken end (its east)
# the strip of the south wall under the hole, and the pocket beyond it (added on MAP30, places30: abs = T(...))
WALL_Y = (-112, -96)
POCKET = (896, -416, 1136, -112)                    # 240 by 304, its floor POCKET_FLOOR, nobody walks there
POCKET_FLOOR = 336
# the south wall's top under the hole (x1, x2, top): standing to the roof (448) at its ends, down to 344..360 in a gap of
# 120 (x 968..1088) the cacodemons come through, its edge ragged
WALL_TOP = [(880, 896, 448), (896, 908, 440), (908, 920, 424), (920, 930, 430), (930, 944, 404), (944, 956, 386),
            (956, 968, 372), (968, 980, 356), (980, 996, 344), (996, 1008, 352), (1008, 1024, 348), (1024, 1036, 360),
            (1036, 1052, 346), (1052, 1064, 354), (1064, 1076, 350), (1076, 1088, 358), (1088, 1100, 376),
            (1100, 1110, 396), (1110, 1120, 384), (1120, 1136, 418), (1136, 1152, 448)]

# the mound's rows and boundaries (BOX_T: x 880..1216, y 0..416). Bands west to east: the aisle (x 880..944, kept free,
# 64 wide: two bands, the hole's west edge between them), T1 (16), T2 (32), T3 (48), the stage under the hole, the
# stage under the roof. On the way up (rows 4..13, y 96..312) every tread 64 deep and more (checked); beside it the
# rubble rises south to the fallen wall and falls north into the pit.
Y_T = [0, 24, 48, 72, 96, 120, 144, 168, 192, 216, 240, 264, 288, 312, 336, 360, 384, 416]
G_T = [
    [880] * 18,                                                                                     # the seats' edge
    [908, 916, 902, 914, 926, 910, 920, 904, 916, 928, 912, 906, 922, 914, 900, 918, 910, 912],      # the hole's west
    [952, 948, 956, 946, 952, 958, 950, 944, 948, 954, 946, 950, 948, 948, 952, 946, 944, 944],      # the mound's foot
    [1030, 1012, 1020, 1034, 1018, 1022, 1016, 1026, 1018, 1020, 1030, 1022, 1016, 1028, 1036, 1030, 1024, 1024],
    [1090, 1084, 1094, 1100, 1086, 1090, 1084, 1094, 1086, 1088, 1098, 1090, 1084, 1096, 1076, 1066, 1056, 1056],
    [1150, 1156, 1162, 1166, 1154, 1158, 1150, 1162, 1154, 1156, 1166, 1158, 1152, 1164, 1158, 1154, 1152, 1152],
    [1196, 1188, 1180, 1192, 1200, 1184, 1176, 1190, 1198, 1182, 1188, 1200, 1194, 1180, 1186, 1196, 1190, 1190],
    [1216] * 18,
]
TREADS = (16, 32, 48)
WAY_T = ((6, 12), (5, 11), (6, 12))                 # each tread's lane (rows of Y_T): y 144..288, 120..264, 144..288
# the bridge's fallen part (y -96..0) from its broken end to the flies' wall (x 1152): cuts (x at y -96, x at 0)
STRIP_CUTS = [(934, 926), (990, 1004), (1050, 1040), (1106, 1098)]
STRIP_FLOORS = [72, 96, 116, 104, 86]               # rubble rising to the wall; the third a block of the wall on it
STRIP_BLOCK = 2                                     # (that one: a block of the house's wall, 44 over the rubble)
LIGHT_T = dict(hole=192, hole_edge=180, near=156, stage_near=150)


def theatre(s, src):
    """The theatre's ruin on s (MAP03 as places30.theatre_source makes it, the heap not yet laid; src MAP03): the
    floor's break, the bridge broken off, the mound and the hole in BOX_T."""
    S = src.sectors
    for i in STALLS_AISLE + CIRCLE_WEST:
        split_x(s, i, BREAK_T)
    # --- the bridge: Doom's west of the break, its own to its broken end; the rest fell (BOX_T's strip)
    assert s.polys[BRIDGE] and S[BRIDGE]["floor"] == 288
    bt = [(x, y) for x, y in BREAK_T if -96 <= y <= 0]
    assert bt[0][1] == -96 and bt[-1][1] == 0
    s.polys[BRIDGE] = _clockwise([(0, -96), (0, 0)] + bt[::-1])
    s.polys.append(_clockwise(bt + BRIDGE_END[::-1]))
    s.sectors.append(dict(S[BRIDGE]))
    for a, b in zip(BRIDGE_END, BRIDGE_END[1:]):
        s.line(a, b, lower=RUBBLE_SIDE)                     # its broken end: the boards and joists snapped
    # the walls' break (x 384..512): its composites laid there (and the hotel's), their pieces cut at its ends
    for y in (-96, 0, 896, 1088):
        s.cut((BREAK_X[0], y), (BREAK_X[1], y))
    del s.lineprops[frozenset(((0, 0), (1152, 0)))]
    s.line((0, 0), (BRIDGE_END[-1][0], 0), mid="AJRAIL", midboth=True, blocking=True, dontpegbottom=True,
           floorpeg=True)
    # --- BOX_T: taken out, laid again
    x1, y1, x2, y2 = BOX_T
    slots = list(TAKEN_T)
    for i, keep in ((PIT_STEP, (1024, y2, 1056, 896)), (PIT, (1056, y2, 1152, 896))):
        s.polys[i] = rect(*keep)
    s.polys[STAGE] = [(x2, 0), (x2, y2), (1152, y2), (1152, 640), (1792, 640), (1792, 0)]    # still one sector (3990)
    stalls, step, pit, stage = S[158], S[PIT_STEP], S[PIT], dict(S[STAGE])
    roof, sky = dict(ctex=S[158]["ctex"]), dict(ctex="F_SKY1", ceil=SKY_T)
    rubble = dict(stalls, ftex=RUBBLE_TOP, side=RUBBLE_SIDE)
    L = LIGHT_T

    def P(base, floor=None, under=False, light=None, **k):
        d = dict(base, **(sky if under else dict(ceil=base["ceil"], ctex=base["ctex"])), **k)
        if floor is not None:
            d["floor"] = floor
        d["d_light"] = light or (L["hole"] if under else L["near"])
        d.pop("d_stage", None)
        return d

    def R(floor, under=True, light=None, **k):
        return P(rubble, floor, under, light, **k)
    st = dict(stage, ceil=448)
    spec = [
        [((0, 0), (17, 17), P(stalls, 0, light=L["near"]))],                                    # the aisle, west
        [((0, 0), (14, 15), P(stalls, 0, True, L["hole_edge"])),                                # ... east (the hole)
         ((14, 15), (17, 17), P(stalls, 0))],
        # T1, T2, T3: each band's lane (WAY_T) at its tread's height, beside it pieces 8 higher (south) and lower
        # (north), the crest south of them up to the fallen wall, the spill north of them down into the pit
        [((0, 0), (2, 1), R(40)), ((2, 1), (4, 5), R(28)), ((4, 5), (6, 6), R(24)),                 # T1
         ((6, 6), (12, 12), R(TREADS[0])),
         ((12, 12), (14, 13), R(8)),
         ((14, 13), (15, 14), R(4, light=L["hole_edge"])),
         ((15, 14), (17, 17), P(stalls, 0))],
        [((0, 0), (2, 2), R(60)), ((2, 2), (3, 4), R(44)), ((3, 4), (5, 5), R(40)),                 # T2
         ((5, 5), (11, 11), R(TREADS[1])),
         ((11, 11), (13, 12), R(24)),
         ((13, 12), (14, 14), dict(R(24 + 40), ftex=BLOCK_TOP, side=BLOCK_WALL)),       # a block of the house's wall
         ((14, 14), (15, 15), R(4, light=L["hole_edge"])),
         ((15, 15), (17, 17), P(step, -24))],
        [((0, 0), (1, 2), dict(R(76 + 44), ftex=BLOCK_SLATE, side=BLOCK_ROOF)),         # T3: a block of the roof
         ((1, 2), (4, 4), R(60)), ((4, 4), (6, 6), R(56)),
         ((6, 6), (12, 12), R(TREADS[2])),
         ((12, 12), (13, 14), R(40)),
         ((13, 14), (14, 15), R(20, light=L["hole_edge"])),
         ((14, 15), (15, 16), R(-16, False)),
         ((15, 16), (17, 17), P(pit, -48))],
        [((0, 0), (14, 13), P(st, 64, True, L["hole_edge"])),                                   # the stage under the hole
         ((14, 13), (17, 17), P(st, 64, light=L["stage_near"]))],
        [((0, 0), (17, 17), P(st, 64, light=L["stage_near"]))],
    ]
    pieces = bands(G_T, Y_T, spec)
    # the bridge's fallen part: rubble against the wall, a block of the wall on it
    cuts = [BRIDGE_END] + [[(a, -96), (b, 0)] for a, b in STRIP_CUTS] + [[(1152, -96), (1152, 0)]]
    for k, (w, e) in enumerate(zip(cuts, cuts[1:])):
        props = R(STRIP_FLOORS[k], light=L["hole"])
        if k == STRIP_BLOCK:
            props = dict(props, floor=STRIP_FLOORS[k] + 44, ftex=BLOCK_TOP, side=BLOCK_WALL)
        pieces.append((w + e[::-1], props))
    whole = (x2 - x1) * (y2 - y1) + area(BRIDGE_END + [(1152, 0), (1152, -96)])
    ajarend.check_tiling([p for p, _ in pieces], whole)
    # the way up: every tread 64 deep and more on it, the aisle 64 wide
    for k, (r1, r2) in zip((2, 3, 4), WAY_T):
        assert Y_T[r2] - Y_T[r1] >= 128                                     # 128 wide
        for r in range(r1, r2 + 1):
            assert G_T[k + 1][r] - G_T[k][r] >= 64, (k, r)                 # 64 deep
    for (a1, a2), (b1, b2) in zip(WAY_T, WAY_T[1:]):
        assert Y_T[min(a2, b2)] - Y_T[max(a1, b1)] >= 96                    # a demon (60) from one onto the next
    assert min(G_T[2]) - 880 >= 64
    lay(s, slots, pieces)
    hole_edges(s, pieces, ROOF_EDGE_T, sky)
    # the candelabrum on the stage's corner under the hole is gone with the roof
    s.things[:] = [t for t in s.things if (t["x"], t["y"], t["type"]) != (1176, 24, 35)]


def pocket(m, T):
    """The south wall's broken top under the hole and the pocket beyond it, on MAP30 (T: MAP03's to the map's). The
    wall is a strip 16 thick (WALL_Y), each piece's top its floor and the sky its ceiling; the pocket under the open
    sky is the cacodemons': nobody comes there on foot, and from the wings its floor and what stands on it are under
    the wall's top."""
    out = []
    ajarend.clear_of(m, [T(p) for p in rect(WALL_TOP[0][0], POCKET[1], WALL_TOP[-1][1], WALL_Y[1])])
    for x1, x2, top in WALL_TOP:
        out.append(m.sector([T(p) for p in rect(x1, WALL_Y[0], x2, WALL_Y[1])], floor=top, ceil=SKY_T, light=LIGHT_T["hole"],
                            wall="STONE2", side="STONE2", ftex=RUBBLE_TOP, ctex="F_SKY1"))
        # the house's side of the strip: the south wall (its full height's picture, laid from the roof at 448)
        m.line(T((x1, WALL_Y[1])), T((x2, WALL_Y[1])), lower="AJ3H1A", dontpegbottom=True, lowery=448 - SKY_T)
    out.append(m.sector([T(p) for p in rect(*POCKET)], floor=POCKET_FLOOR, ceil=SKY_T, light=184, wall="STONE2",
                        side="STONE2", ftex=RUBBLE_TOP, ctex="F_SKY1"))
    return out


# === the hotel (MAP02's coordinates) ===================================================================================
BREAK_HALL = (-768, -704)                           # the hall's walls: a 64 composite
BREAK_ROOM = (-704, -640)                           # rooms 103 and 104: their back walls
F_HALL = [(-748, 160), (-730, 176), (-742, 192), (-724, 214), (-752, 236), (-736, 256), (-722, 272), (-740, 288)]
F_ROOM = [(-668, -112), (-682, -88), (-660, -64), (-686, -30), (-664, 10), (-678, 48), (-658, 96), (-676, 144),
          (-664, 304), (-686, 340), (-670, 400), (-684, 450), (-660, 512), (-676, 536), (-666, 560)]
HALL_SECTORS = (37, 38, 39)
ROOM_HALVES = (106, 107, 108, 109, 126, 127, 128, 129)     # rooms 103, 104 x -800..-608
# the dining room's south half (x -1920..-1408, y -64..344; the tables' row y 40..104 in it): the roof down over its
# middle, its rubble a mound against the south wall; its west end (x < -1840: a mancubus, 96 wide, stands and turns there)
# and the way from the hall to the kitchen's door (the room's north part, y 344..512) kept clear
TAKEN_D = (40, 45, 50, 41, 46, 51, 42, 47, 52)
BOX_D = (-1920, -64, -1408, 344)
X_D = [-1920, -1872, -1840, -1808, -1776, -1744, -1728, -1696, -1664, -1632, -1600, -1568, -1536, -1504, -1472,
       -1440, -1408]
# boundaries (y at each column of X_D), south to north: the wall, the crest's edge, the mound's foot, the spill's edge,
# the tables' row (y 40 under the table x -1728..-1600, 104 its north edge), the hole's north edge, the box's
G_D = [
    [-64] * 17,
    [-64, -64, -40, -34, -46, -30, -36, -24, -40, -28, -34, -42, -30, -44, -64, -64, -64],
    [-64, -48, -18, -6, -20, 2, -8, 6, -12, 4, -6, -16, -2, -20, -40, -64, -64],
    [-52, -30, 10, 18, 4, 24, 40, 40, 40, 40, 40, 14, 22, 0, -20, -44, -52],
    [104] * 17,
    [216, 230, 206, 240, 222, 250, 236, 260, 244, 226, 252, 232, 214, 238, 220, 206, 216],
    [344] * 17,
]
# each column's bands: (floor of crest, mound, spill), and which bands lie under the sky (the hole's outline by column)
HOLE_D = {0: (-1872, -1472), 1: (-1872, -1472), 2: (-1840, -1504), 3: (-1808, -1536), 4: (-1776, -1568)}
LIGHT_D = dict(hole=176, near=150, room=136)


def hotel(s, src):
    """The hotel's ruin on s (MAP02 as places30.hotel_source makes it; src MAP02): the floor's break through the hall
    and rooms 103 and 104, the dining room's hole and mound."""
    for y in (160, 288):
        s.cut((BREAK_HALL[0], y), (BREAK_HALL[1], y))
    for y in (-112, 560):
        s.cut((BREAK_ROOM[0], y), (BREAK_ROOM[1], y))
    for x in (-1088, -1024, -640, -576, -192, -128):          # the room numbers' plates beside the doorways
        s.cut((x, 160), (x, 288))
    for i in HALL_SECTORS:
        split_x(s, i, F_HALL)
    for i in ROOM_HALVES:
        split_x(s, i, F_ROOM)
    S = src.sectors
    floor = dict(S[40])
    table_sec = dict(S[46])
    roof, sky = dict(ceil=128, ctex=floor["ctex"]), dict(ceil=SKY_H, ctex="F_SKY1")
    L = LIGHT_D

    def P(base, h=None, under=False, light=None, **k):
        d = dict(base, **(sky if under else roof), **k)
        if h is not None:
            d["floor"] = h
        d["d_light"] = light or (L["hole"] if under else L["near"])
        return d

    def R(h, under=True, light=None):
        return P(dict(floor, ftex=DOOM_RUBBLE[0], side=DOOM_RUBBLE[1]), h, under, light)
    # pieces column by column (x cuts at X_D's columns), each column's bands south to north
    pieces = []
    for c in range(len(X_D) - 1):
        x = (X_D[c] + X_D[c + 1]) / 2
        crest = 48 if -1776 <= x <= -1568 else 32 if -1840 <= x <= -1504 else 0
        mound = 24 if -1808 <= x <= -1536 else 12 if -1872 <= x <= -1472 else 0
        spill = 8 if -1840 <= x <= -1504 else 0
        table = -1728 <= x <= -1600
        for b, h in enumerate((crest, mound, spill, 28 if table else 0, 0, 0)):
            lo, hi = G_D[b], G_D[b + 1]
            if lo[c] == hi[c] and lo[c + 1] == hi[c + 1]:
                continue
            under = b in HOLE_D and HOLE_D[b][0] <= x <= HOLE_D[b][1]
            poly = [(X_D[c], lo[c]), (X_D[c], hi[c]), (X_D[c + 1], hi[c + 1]), (X_D[c + 1], lo[c + 1])]
            poly = [p for k, p in enumerate(poly) if p != poly[k - 1]]
            if b == 3 and table:
                props = P(table_sec, 28, under)
            elif h == 0:
                props = P(floor, 0, under, L["hole"] if under else L["room"])
            else:
                props = R(h, under)
            pieces.append((poly, props))
    ajarend.check_tiling([p for p, _ in pieces], area(rect(*BOX_D)))
    assert all(G_D[3][c] == 40 for c in range(X_D.index(-1728), X_D.index(-1600) + 1))    # the table stands as it was
    assert all(min(G_D[5][c], G_D[5][c + 1]) - 104 >= 64 for c in range(16))
    lay(s, list(TAKEN_D), pieces)
    hole_edges(s, pieces, ROOF_EDGE_H, sky)


# === the names: each place's own aged (gfx_places30), Doom's (the IWAD's), by where a surface is ======================
# (own, Doom's) for every name of the place's look that changes; one name only: the same on both sides of the break
# (what is left standing: the seats, the tiers' fronts and railings, the furniture)
T_NAMES = {
    "AJ3H1A": ("AJ30TA", "MARBLE1"), "AJ3H1B": ("AJ30TB", "MARBLE1"), "AJ3H1C": ("AJ30TA", "MARBLE1"),
    "AJ3H1D": ("AJ30TD", "MARBLE1"), "AJ3F1": ("GSTONE1", "GSTONE1"), "AJ3G1": ("GSTONE1", "GSTONE1"),
    "AJ3B1": ("SP_HOT1", "SP_HOT1"), "AJ3XP": ("GSTONE1", "GSTONE1"), "AJ3P12": ("GSTONE1", "GSTONE1"),
    "AJ3P15": ("GSTONE1", "GSTONE1"),
    "AJ3T1A": ("AJ30TFA",) * 2, "AJ3T1B": ("AJ30TFB",) * 2, "AJ3T1C": ("AJ30TFC",) * 2, "AJ3S1": ("AJ30TS",) * 2,
    "AJWOOD": ("AJ30TW",) * 2, "AJRAIL": ("AJ30TRL",) * 2, "AJ3K1": ("AJ30TK",) * 2,
    "AJ3XW": ("AJ30TXW",) * 2, "AJ3XD": ("AJ30TXD",) * 2, "AJ3XS": ("AJ30TXS",) * 2, "AJ3XG": ("AJ30TXG",) * 2,
    "AJ3XU": ("AJ30TXU",) * 2, "AJ3XL": ("AJ30TXL",) * 2, "AJ3XM": ("AJ30TXM",) * 2, "AJ3XN": ("AJ30TXN",) * 2,
    "AJ3XB": ("MARBLE1",) * 2, "AJ3D1F": ("GSTONE1",) * 2, "AJ3D1F1": ("GSTONE1",) * 2, "AJCLOTH": ("AJ30QN",) * 2,
    "AJTRIM": ("AJTRIM", "DOORTRAK"),           # a torn-off door's jambs: the game's own trim, Doom's door track
}
T_FLATS = {
    "AJ3M1": ("AJ30TM", "FLOOR7_2"), "AJ3C1": ("AJ30TC", "DEM1_5"), "AJ3E1": ("AJ30TC", "DEM1_5"),
    "AJ3O1": ("AJ30TM", "DEM1_6"), "AJ3R1": ("AJ30TR", "FLAT5_3"), "AJ3L1": ("AJ30TL", "TLITE6_5"),
    "AJBOARD": ("AJ30TBD", "FLOOR7_2"), "AJ3XF": ("AJ30TXF", "FLOOR7_2"), "AJCEIL": ("AJ30HC", "DEM1_5"),
    "AJ3S1": ("AJ30TS",) * 2, "AJWOOD": ("AJ30TW",) * 2, "AJCLOTH": ("AJ30QN",) * 2, "AJLITE": ("AJ30HL", "TLITE6_6"),
    "AJRUG": ("AJ30TR", "FLAT5_3"),
}
H_NAMES = {
    "AJ2L1": ("AJ30QL", "PANEL7"), "AJ2M1": ("AJ30QM", "PANEL7"), "AJ2H1": ("AJ30QH", "PANEL7"),
    "AJ2W1": ("AJ30QW", "PANEL9"), "AJ2T1": ("AJ30QT", "PANEL6"), "AJ2KW": ("WOODMET1", "WOODMET1"),
    "AJ2Y1": ("AJ30QY",) * 2, "AJ2Z1": ("AJ30QZ",) * 2, "AJ2P11": ("AJ30QP1",) * 2, "AJ2P15": ("AJ30QP5",) * 2,
    "AJ2S1": ("AJ30QS",) * 2, "AJWOOD": ("AJ30TW",) * 2, "AJCLOTH": ("AJ30QN",) * 2, "AJSTEEL": ("AJ30QK",) * 2,
    "AJRAIL": ("AJ30TRL",) * 2, "AJ2E1": ("AJ30QT", "GRAY1"), "AJ2U1": ("AJ30QH", "PANEL7"),
    "AJTRIM": ("AJTRIM", "DOORTRAK"),
    "AJ2VNW": ("AJ30QVN",) * 2,                                 # room 106's niche (tools/sidetrace.py)
    "AJ2VW1": ("AJ30QVW",) * 2, "AJARCH": ("AJ30QA",) * 2,      # the gallery's doorway (tools/sidetrace.py)
}
H_FLATS = {
    "AJ2F1": ("AJ30QF", "FLAT5_2"), "AJ2R1": ("AJ30QR", "FLAT5_3"), "AJ2C1": ("AJ30QC", "FLAT5_5"),
    "AJ2B1": ("AJ30QB", "FLOOR0_3"), "AJ2KF": ("FLOOR0_1", "FLOOR0_1"), "AJCEIL": ("AJ30HC", "CEIL1_1"),
    "AJLITE": ("AJ30HL", "TLITE6_6"), "AJ2Q1": ("AJ30QQ",) * 2, "AJ2S1": ("AJ30QS",) * 2, "AJWOOD": ("AJ30TW",) * 2,
    "AJCLOTH": ("AJ30QN",) * 2, "AJSTEEL": ("AJ30QK",) * 2, "AJPILLOW": ("AJ30QN",) * 2, "AJWATER": ("AJ30QN",) * 2,
    "AJBOARD": ("AJ30TBD", "FLAT5_2"),
    "AJ2VNF": ("AJ30QVS",) * 2, "AJ2VNC": ("AJ30QVT",) * 2,     # room 106's niche
    "AJ2VF1": ("AJ30QVF",) * 2, "AJARCHF": ("AJ30QA",) * 2,     # the side frames' trace (tools/sidetrace.py)
}
DINING = (-1920, -64, -1408, 512)                   # the dining room's Doom's names (the hall's are the others)
DINING_NAMES = {"PANEL7": "PANEL8", "FLAT5_2": "FLAT5_1"}
# the break's composites, by (name, the wall's run: +1 east, -1 west): x1..x2 in the place's coordinates
# (the tiers' fronts, AJ3T1A..C, stand whole across it: left standing, aged on both sides of it)
T_BREAKS = {("AJ3H1B", 1): "AJ30TZB", ("AJ3H1D", -1): "AJ30TZD"}
H_BREAKS = {("AJ2H1", 1): ("AJ30QZN", BREAK_HALL), ("AJ2H1", -1): ("AJ30QZS", BREAK_HALL),
            ("AJ2W1", 1): ("AJ30QYN", BREAK_ROOM), ("AJ2W1", -1): ("AJ30QYS", BREAK_ROOM)}
# the room numbers' plates (gfx_places30.PLATES): the hall's wall x1..x1 + 64 beside each doorway, (x1, the wall's y)
PLATES_AT = {(-192, 288): "AJ30QD1", (-192, 160): "AJ30QD2", (-640, 288): "AJ30QD3", (-640, 160): "AJ30QD4",
             (-1088, 288): "AJ30QD5", (-1088, 160): "AJ30QD6"}
# the tunnels' mouths: the wall round each broken ragged into Doom's stone, one picture laid from its first column:
# (place, the wall's line y or x, its first column's u, the wall's run) -> name (gfx_places30.MOUTHS draws them)
MOUTHS = {"AJ30TMG": ("T", ("y", 1152), 2256, 1), "AJ30TMF": ("T", ("y", 1680), 80, 1),
          "AJ30QMF": ("H", ("x", 512), -160, -1), "AJ30QMK": ("H", ("y", 848), -1760, 1)}
# what the hook lays by place: the width of every picture by name (the IWAD's by doom2.wad's TEXTURE1)
WIDE = {"AJ30TA": 512, "AJ30TB": 512, "AJ30TD": 512, "AJ30TFA": 512, "AJ30TFB": 512, "AJ30TFC": 512, "AJ30TK": 512,
        "AJ30TS": 128, "AJ30TW": 128, "AJ30TRL": 256, "AJ30TXW": 512, "AJ30TXD": 512, "AJ30TXS": 512, "AJ30TXG": 512,
        "AJ30TXU": 256, "AJ30TXL": 256, "AJ30TXM": 256, "AJ30TXN": 256, "AJ30TV": 128,
        "AJ30TKW": 128, "AJ30TKR": 128, "AJ30TZB": 128, "AJ30TZD": 128,
        "AJ30TE": 128,
        "AJ30QL": 512, "AJ30QM": 512, "AJ30QH": 512, "AJ30QW": 512, "AJ30QT": 256, "AJ30QS": 128, "AJ30QN": 128,
        "AJ30QK": 128, "AJ30QD1": 64, "AJ30QD2": 64, "AJ30QD3": 64, "AJ30QD4": 64, "AJ30QD5": 64, "AJ30QD6": 64,
        "AJ30QZN": 64, "AJ30QZS": 64, "AJ30QYN": 64, "AJ30QYS": 64,
        "MARBLE1": 128, "REDWALL": 128, "GSTONE1": 256, "SP_HOT1": 256, "PANEL6": 64, "PANEL7": 64, "PANEL8": 64,
        "PANEL9": 64, "WOODMET1": 64, "WOOD12": 64, "STONE2": 128, "SP_ROCK1": 128, "DOORTRAK": 8, "GRAY1": 64}
IWAD_NAMES = ("MARBLE1", "REDWALL", "GSTONE1", "SP_HOT1", "PANEL6", "PANEL7", "PANEL8", "PANEL9", "WOODMET1", "WOOD12",
              "FLOOR7_2", "DEM1_5", "DEM1_6", "FLAT5_3", "TLITE6_5", "FLAT5_2", "FLAT5_1", "FLAT5_5", "FLOOR0_3",
              "FLOOR0_1", "CEIL1_1", "TLITE6_6", "DOORTRAK", "GRAY1")       # (src/mapinfo.txt's MAP30 PrecacheTextures)


def t_doom(x, y):
    """Doom's side of the theatre's break at (x, y) (MAP03's)."""
    if x >= 1152:
        return False                                # the stage, backstage, the flies
    if y > 1088:
        return True                                 # the front of the house: foyer, bar, cloakroom, office, stairs
    return x < at(BREAK_T, max(-96, min(1088, y)))


def h_doom(x, y):
    """Doom's side of the hotel's break at (x, y) (MAP02's)."""
    if 160 <= y <= 288:
        return x < at(F_HALL, y)
    if -112 <= y <= 560 and -944 <= x <= -544:
        return x < at(F_ROOM, max(-112, min(560, y))) if not 144 < y < 304 else x < -704
    return x < -704


# --- light (the places' own coordinates: first box wins); sectors laid by theatre() and hotel() carry their own --------
T_LIGHT = [((2128, 896, 2448, 1152), 112),                         # the green room
           ((1152, 1104, 1408, 1360), 100), ((1472, 1104, 1728, 1360), 92), ((1792, 1104, 2048, 1360), 108),
           ((1152, 896, 2128, 1100), 104),                         # the corridor, the wings' way
           ((1168, 640, 1424, 896), 100),                          # under the stage
           ((1152, -224, 1792, 0), 112),                           # the flies
           ((1152, 0, 1792, 896), 132),                            # the stage
           ((1024, 0, 1152, 896), 136),                            # the pit
           ((-448, -96, 1152, 0), 136), ((-448, -96, 0, 128), 136),  # the bridge
           ((-720, 128, 0, 768), 136),                             # the gods
           ((320, 896, 1024, 1088), 144),                          # the circle
           ((0, 0, 1024, 896), 144),                               # the stalls
           ((-640, 1024, 240, 1680), 120), ((256, 1360, 1024, 1680), 116), ((-912, 1100, -656, 1356), 104),
           ((-384, 1696, -128, 1952), 104), ((-6000, -6000, 6000, 6000), 112)]
H_LIGHT = [((0, 0, 512, 448), 128), ((0, 448, 512, 576), 124),
           ((-1408, 160, 0, 288), 112),
           ((-496, 288, -96, 600), 112), ((-496, -160, -96, 160), 120),        # 101, 102 (and their baths)
           ((-944, 288, -544, 600), 96), ((-944, -160, -544, 160), 116),       # 103 (the darkest), 104
           ((-1392, 288, -992, 800), 108), ((-1392, -160, -992, 160), 104),    # 105, 106
           ((-1920, -64, -1408, 512), 136), ((-1920, 528, -1408, 848), 130), ((-6000, -6000, 6000, 6000), 112)]
# Doom's own lights where Doom has it (the IWAD's things; standing against walls, where nobody walks through them); where
# the place's own lamp stands (MAP03's in the stalls' and the foyer's corners, MAP02's in the dining room) it becomes Doom's
T_THINGS = [(46, -424, 152), (46, -424, 744), (46, 24, 24), (46, 24, 872), (57, -616, 1048), (57, 216, 1048),
            (57, 1000, 1656), (57, -616, 1656),
            (35, -896, 1334)]       # a candelabrum on the cloakroom's counter, by the backpack: its light (places30.CLOAK_LIT)
H_THINGS = [(35, -1896, 488), (35, -1432, 488), (35, -1432, 824)]


def light_of(table, x, y):
    return next(v for (x1, y1, x2, y2), v in table if x1 <= x <= x2 and y1 <= y <= y2)


def dress(m, out, theatre_at, hotel_at, T, H):
    """MAP30's places, once lifted (out: places30's; theatre_at, hotel_at: where MAP03's and MAP02's (0, 0) are): each
    sector's flats by the side of the break it is on, its light, the pocket and the wall's broken top, Doom's lights,
    and a line hook that names every wall by where it is and lays the wide pictures by place."""
    tx, ty = theatre_at
    hx, hy = hotel_at
    TS, HS = set(out["theatre"]), set(out["hotel"])
    pocket_secs = pocket(m, T)
    TS |= set(pocket_secs)
    for place, secs, (ox, oy), flats, doom, lights in (("T", TS, theatre_at, T_FLATS, t_doom, T_LIGHT),
                                                       ("H", HS, hotel_at, H_FLATS, h_doom, H_LIGHT)):
        for i in secs:
            s, poly = m.sectors[i], m.polys[i]
            cx = sum(p[0] for p in poly) / len(poly) - ox
            cy = sum(p[1] for p in poly) / len(poly) - oy
            d = doom(cx, cy)
            for k in ("ftex", "ctex"):
                if s[k] in flats:
                    s[k] = flats[s[k]][1 if d else 0]
                    if place == "H" and d and DINING[0] <= cx <= DINING[2] and DINING[1] <= cy <= DINING[3]:
                        s[k] = DINING_NAMES.get(s[k], s[k])
            own = s.pop("d_light", None)
            if i not in pocket_secs:
                s["light"] = own or light_of(lights, cx, cy)
    for at, table in ((T, T_THINGS), (H, H_THINGS)):
        for kind, x, y in table:
            x, y = at((x, y))
            here = [th for th in m.things if abs(th["x"] - x) < 1 and abs(th["y"] - y) < 1]
            if here:
                here[0]["type"] = kind                      # the place's own lamp there becomes Doom's light
            else:
                m.thing(x, y, kind)

    for p, q in H_FRONT_LINE:
        m.line(H(p), H(q), mid="AJ30QMD", midboth=True)                 # what is left of the front doors' frame
    names = {"T": T_NAMES, "H": H_NAMES}
    origin = {"T": theatre_at, "H": hotel_at}
    mouths = {(place, axis, v, run): (name, u0) for name, (place, (axis, v), u0, run) in MOUTHS.items()}
    old = m.line_hook

    def rename(place, name, d, mx, my, run, axis):
        """The name a surface of the place's `name` takes at (mx, my) (d: on Doom's side)."""
        new = names[place][name][1 if d else 0]
        if place == "T" and d and new == "MARBLE1" and mx == -448:
            return "REDWALL"                                    # the gods' back wall: Doom's red
        if place == "H" and d and DINING[0] <= mx <= DINING[2] and DINING[1] <= my <= DINING[3]:
            return DINING_NAMES.get(new, new)
        if axis == "y" and place == "T" and BREAK_X[0] <= mx < BREAK_X[1]:
            return T_BREAKS.get((name, run), new)
        if axis == "y" and place == "H" and name == "AJ2H1" and (round(mx - 32), my) in PLATES_AT:
            return PLATES_AT[(round(mx - 32), my)]
        if axis == "y" and place == "H" and (name, run) in H_BREAKS:
            comp, (b1, b2) = H_BREAKS[(name, run)]
            if b1 <= mx < b2:
                return comp
        return new

    def hook(ld, sides, a, b, si, other, given):
        if old:
            old(ld, sides, a, b, si, other, given)
        place = "T" if si in TS or other in TS else "H" if si in HS or other in HS else None
        if place is None:
            return
        ox, oy = origin[place]
        doom = t_doom if place == "T" else h_doom
        for key, (p, q) in (("sidefront", (a, b)), ("sideback", (b, a))):
            if key not in ld:
                continue
            sd = sides[ld[key]]
            p, q = (p[0] - ox, p[1] - oy), (q[0] - ox, q[1] - oy)
            mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            if p[1] == q[1]:
                run, u, axis, v = (1 if q[0] > p[0] else -1), (p[0] if q[0] > p[0] else -p[0]), "y", p[1]
            elif p[0] == q[0]:
                run, u, axis, v = (1 if q[1] > p[1] else -1), (p[1] if q[1] > p[1] else -p[1]), "x", p[0]
            else:
                run = u = axis = v = None
            mouth = mouths.get((place, axis, v, run)) if run else None
            if mouth and not 0 <= u - mouth[1] < MOUTH_W[mouth[0]]:
                mouth = None
            for part, field in (("mid", "texturemiddle"), ("top", "texturetop"), ("bottom", "texturebottom")):
                name = sd.get(field)
                if not name or name == "-":
                    continue
                if mouth and part != "bottom" and name != "AJ30QMD":
                    new, off = mouth[0], u - mouth[1]
                    if part == "top":
                        ld["dontpegtop"] = True                 # laid from the room's ceiling, as the wall beside it
                elif name in names[place]:
                    new = rename(place, name, doom(mx, my), mx, my, run, axis)
                    off = u % WIDE[new] if run is not None and new in WIDE else None
                else:
                    continue
                sd[field] = new
                if off is not None and new not in EXACT:
                    sd.pop("offsetx_" + part, None)
                    if off:
                        sd["offsetx_" + part] = float(off)
    m.line_hook = hook
    return pocket_secs


MOUTH_W = {"AJ30TMG": 192, "AJ30TMF": 160, "AJ30QMF": 160, "AJ30QMK": 192}
EXACT = {"AJ30QY", "AJ30QZ", "AJ30QP1", "AJ30QP5"}         # laid from the line's start as MAP02's were (exact)
H_FRONT_LINE = [((512, 16), (512, 144))]
