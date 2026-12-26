"""MAP28 "Return to Depot", the last part, third version: LINE 2's theatre by night (THEN only; PLAN.md, "MAP28: the
exit's third version, line 2 to the theatre, as built (2026-12-10)"). tools/map_return_square.py calls build() while it
lays the last part; the model is tools/puzzle28.py's part "last" (LastPart, regions "theatre" and "store").

MAP03's theatre ("Stage Door", tools/map_hinges3.py), lifted THEN as MAP25 lifts it (tools/map_opendoor_theatre.py: a
copy of MAP03 holding only the rooms that come, then ajarmap.excerpt(..., nailed=False): a new theatre, nothing nailed
up, none of MAP03's framed pictures of colour doors), in MAP03's own look (look 1, the opera house, as MAP25 THEN), at
MAP03 + (TX, TY) in part 3's frame (the map's NOW: MAP03 + (4224, 832); THEN 4096 more): x 3312..4576, y 1792..2976 NOW.
By night, as the station: 80 darker (never under 96), its lamps standing, its monsters and pick-ups left out (the
cloakroom's bag stays, as in every copy of the theatre: map_opendoor_theatre.BACKPACK_AT).

What comes: the foyer (MAP03's sectors 0..35) and the cloakroom by its door (39..41, the door an ordinary one, as
MAP25's). What stays behind: the way into the stalls (its mouth in the foyer's south wall shows the auditorium's two
doors, shut for the night: "Locked for the night.", the AJ3D<look>F face), the bar (its opening the foyer's wall), the
manager's office (its door's face, locked for the night). MAP03's foyer frame (101, the south wall x -256..-192) is
LINE 2's far end (doorway 50, line ids 200 and 300, from door 2 of the bus behind its blind), dressed as one of the
foyer's own doorways (the dressing, 2026-12-11: a mahogany architrave with gilt beads, its head carrying a small enamel
2; JAMBS, AJ28BAW / AJ28BAE / AJ28BAH; its recess's reveals and soffit in the square's dress_mouth2). Four playbill stands
(bodies 64 by 16, 104 high, the theatre's playbill on both faces, timber ends) stand in the foyer for the fight
(STANDS: added to MAP03's grid cells in the copy).

THE PROPERTY STORE (new, MAP03's own store's size, 448 by 384, 160 high; the back of the house's look, AJ3XW, lit 176):
north of the foyer, x -96..352, y 1696..2080 (MAP03's coordinates). Its door (STORE_DOOR, 96 wide, x 80..176 at y
1680..1696, at the head of the foyer's runner) is bolted on the store's side (ajarmap.bolted, tag STORE_TAG): from the
foyer USE says "Bolted on the other side." (map28depot.zs Map28DepotVoice 7, thing STORE_VOICE); USE from inside opens it
for good. Frame 132 (THEN alone, plain) in its north wall opposite the door, GREEN hanging in it from the start: GREEN's
far side (223) in the line office leads here at any hour while it hangs. Props as bodies: prop shelves on the west wall,
costume rails on the east wall, two painted flats standing free on feet (FLATS; 2026-12-10: off the door's wall),
three hampers (one a stack of two) (gfx_return_depot.make_theatre); a work lamp; supplies for the fight (a shell box, a
rocket box, a medikit, two stimpacks). Before its door on the foyer's side a lit patch of floor (160), a standing lamp
west of it and MAP03's candelabra east of it (DOOR_PATCH, DOOR_LAMPS): the brightest thing on the foyer's north side.

The fight (map_return_square.build, cause 10 + GREEN: GREEN first taken down) is placed in THEATRE_AREAS by the
square's Halton finder: in the foyer and before the store's door, in waves.
"""
import ajarmap
import map_hinges3
from map_opendoor_theatre import _split, _on_seg, CLOAK_DOOR, BACKPACK_T, BACKPACK_AT, PICTURES
from udmf import Map, rect

TX, TY = 4224, -192                     # MAP03's coordinates -> part 3's frame (DY = 1024 more in the map)
FOYER_AT = (-200, 1352)                 # where the excerpt is walked from (MAP03's start)
FOYER = set(range(0, 36))               # MAP03's foyer (fitted: 6 by 6 cells)
LINE2_RECESS = {37, 38}                 # MAP03's foyer frame 101 and its stub: LINE 2's far end (excerpt's place)
CLOAK = {39, 40, 41}                    # the cloakroom and its door
OFFICE_DOOR = 48                        # the manager's office's door: stays behind, its face shut
KEEP = FOYER | LINE2_RECESS | CLOAK | {OFFICE_DOOR}
LEAVES = (OFFICE_DOOR,)
LINE2_MOUTH = ((-256, 1024), (-192, 1024))           # (out south)
JAMBS = (((-272, 1024), (-256, 1024)), ((-192, 1024), (-176, 1024)))   # the dressing: the architrave beside the mouth
AUDITORIUM = (((64, 1024), (128, 1024)), ((128, 1024), (192, 1024)))   # the way into the stalls: its two doors, shut
OFFICE_FACE = ((-288, 1680), (-224, 1680))
NIGHT_DIM = 80
# the playbill stands: bodies across the foyer's cells (MAP03's grid: x -640, -576, -480, -352, 96, 160, 240; y 1024,
# 1320, 1384, 1440, 1616, 1648, 1680), clear of the runners and of each other
STANDS = [(-432, 1200, -368, 1216), (-48, 1200, 16, 1216), (-432, 1496, -368, 1512), (-48, 1496, 16, 1512)]
STAND_TOP = 104
PLAYBILL = "AJ28LPB"
# the property store
STORE = (-96, 1696, 352, 2080)
STORE_CEIL = 160
STORE_LIGHT = 176
STORE_LOOK = dict(wall="AJ3XW", ftex="AJ3XF", ctex="AJCEIL")
STORE_DOOR = ((80, 1680), (176, 1680))  # its mouth on the foyer's side (out north, into the store: the bolt's side)
STORE_FRAME_AT = ((96, 2080), (160, 2080))           # frame 132 (out north)
PROPS = [   # (box, floor, side, top)
    ((-96, 1792, -64, 2080), 112, "AJ28LPS", "AJWOOD"),          # the prop shelves, the west wall
    ((312, 1792, 352, 1920), 80, "AJ28LCR", "AJTRIMF"),          # the costume rails, the east wall
    ((312, 1984, 352, 2080), 80, "AJ28LCR", "AJTRIMF"),
    ((0, 1856, 64, 1904), 40, "AJ28LHM", "AJ28LHT"),             # hampers
    ((0, 1968, 64, 2016), 80, "AJ28LHM", "AJ28LHT"),             # (two, one on the other)
    ((184, 1856, 248, 1904), 40, "AJ28LHM", "AJ28LHT"),
]
WOOD_ENDS = ("AJ28LPS", "AJ28LCR")                   # their short sides are timber
# two painted flats standing free in the store (2026-12-10, mended: no longer flush in the door's wall, where from frame
# 132 they read as windows onto a garden by day): bodies 128 by 16, 128 high, their painted face south (AJ28LFL: a
# column and a drape on a dark painted wall), their back north (AJ28LFB: raw canvas, the timber frame, the braces),
# timber ends, each on two feet behind it (stage braces' weights, 8 by 24, 20 high). (box, the feet's boxes)
FLATS = [((176, 1760, 304, 1776), ((184, 1776, 192, 1800), (288, 1776, 296, 1800))),
         ((-48, 1784, 80, 1800), ((-40, 1800, -32, 1824), (64, 1800, 72, 1824)))]
FLAT_TOP, FOOT_TOP = 128, 20
# the store's door seen from the foyer: a lit patch of floor before it (light 160 against the foyer's 96 by night) and a
# standing lamp west of it, MAP03's own candelabra east of it at (216, 1656) (2026-12-10, mended: the door was too dim to
# be found)
DOOR_PATCH = (64, 1616, 192, 1680)
DOOR_PATCH_LIGHT = 160
DOOR_LAMPS = [(40, 1656)]
STANDING_LAMP = 2028
TECHLAMP = 86
STORE_THINGS = [((-40, 1744), TECHLAMP), ((232, 2000), 2049), ((264, 2040), 2046), ((200, 2048), 2012),
                ((-32, 1930), 2011), ((-32, 1964), 2011)]
GREEN_AT = (128, 2060)                  # (a point in the frame's room: ajarmap.door(frame=...) picks the sector)
# where the fight stands (MAP03's coordinates; map_return_square places it)
THEATRE_AREAS = {
    "arach": (-330, 1400, -60, 1600), "north": (-60, 1400, 230, 1660), "west": (-570, 1060, -260, 1620),
    "east": (-200, 1060, 230, 1310), "middle": (-570, 1060, 230, 1660), "cloak": (-880, 1110, -670, 1340),
}
AVOID = [(-224, 1040), (128, 1672), (-648, 1228), (-256, 1664), (128, 1040)]   # line 2, the store's door, the cloakroom's,
                                                                               # the office's, the auditorium's


# --- the foyer's light by night (2026-12-26, "MAP28: the walk's mends": its walls were black and fight 1 is fought here):
# its own lamps lit, their pools falling evenly over floor, ceiling and walls (dress28.relight): MAP03's candelabra where
# they stand, MAP03's three floor lamps and the one by the store's door as standard lamps (they were bollards, a street's;
# map28dress.zs Map28FoyerLamp, as wide and as high to a body), and gilt brackets on the walls (Map28WallLamp: nothing
# to bump into). The cloakroom the same: three brackets. The walls, the floor and the furniture are MAP03's
FOYER_BOX, CLOAK_BOX = (-640, 1024, 240, 1680), (-912, 1100, -656, 1356)
NIGHT_BASE = {FOYER_BOX: 148, CLOAK_BOX: 132}
FOYER_LAMP_T, WALL_LAMP_T, CANDELABRA_T = 20661, 20662, 35
BRACKET_Z = 84                          # their plates' middle over the floor
BRACKETS = [(-520, 1028), (-336, 1028), (-112, 1028),              # the south wall, two of them beside LINE 2's doorway
            (-416, 1676), (-160, 1676),                            # the north: over the sofa, by the office's door
            (-636, 1130), (-636, 1290), (-636, 1528),              # the west: the cloakroom's door between two, the box office
            (236, 1200),                                           # the east
            (-784, 1104), (-784, 1352), (-908, 1228)]              # the cloakroom: its side walls, over its counter
LAMP_FALL = {FOYER_LAMP_T: (208, 208), CANDELABRA_T: (136, 180), WALL_LAMP_T: (176, 196)}      # (reach, light at the lamp)


def night_light(m, P, first, end):
    """The foyer's and the cloakroom's lamps and their light; `first`..`end` the excerpt's sectors, P: MAP03's point ->
    absolute THEN. Called once the fights are placed (the lamps' places are the same to them)."""
    import dress28

    def at(b):
        return (*P(b[:2]), *P(b[2:]))
    boxes = [at(b) for b in NIGHT_BASE]
    lamps = [((x, y), WALL_LAMP_T) for x, y in map(P, BRACKETS)]
    for x in m.things:
        if x["type"] in (STANDING_LAMP, CANDELABRA_T) and any(b[0] <= x["x"] <= b[2] and b[1] <= x["y"] <= b[3] for b in boxes):
            if x["type"] == STANDING_LAMP:
                x["type"] = FOYER_LAMP_T
            lamps.append(((x["x"], x["y"]), x["type"]))
    assert len(lamps) == len(BRACKETS) + 8, lamps
    base = min(NIGHT_BASE.values())
    dress28.relight(m, range(first, end), list(zip(boxes, NIGHT_BASE.values())),
                    [(p, dress28.fall(*LAMP_FALL[kind], base, step=6)) for p, kind in lamps])
    for x, y in map(P, BRACKETS):
        m.thing(x, y, WALL_LAMP_T, height=BRACKET_Z)


def replaced():
    """MAP03's foyer cells that hold a playbill stand, cut round it: {sector number: [(polygon, sector), ...]}."""
    src = map_hinges3.m
    out = {}
    for st in STANDS:
        cell = next(i for i in FOYER if min(p[0] for p in src.polys[i]) <= st[0] and st[2] <= max(p[0] for p in src.polys[i])
                    and min(p[1] for p in src.polys[i]) <= st[1] and st[3] <= max(p[1] for p in src.polys[i]))
        S = src.sectors[cell]
        assert S["floor"] == 0 and S["ceil"] > STAND_TOP + 56 and not S.get("ftex", "").startswith("AJ3R"), (cell, S)
        box = out.pop(cell, None)
        pieces = box or [(src.polys[cell], dict(S))]
        nxt = []
        for poly, sec in pieces:
            b = (min(p[0] for p in poly), min(p[1] for p in poly), max(p[0] for p in poly), max(p[1] for p in poly))
            if sec.get("floor") != 0:
                nxt.append((poly, sec))
                continue
            rest, hole = _split(b, st)
            nxt += [(rect(*r), dict(S)) for r in rest]
            if hole:
                nxt.append((rect(*hole), dict(S, floor=STAND_TOP, side=PLAYBILL, ftex="AJTRIMF")))
        out[cell] = nxt
    # the lit patch before the store's door: each foyer cell it touches cut round its part (its light set after the
    # excerpt's dimming, by the mark)
    for cell in FOYER:
        poly = src.polys[cell]
        b = (min(p[0] for p in poly), min(p[1] for p in poly), max(p[0] for p in poly), max(p[1] for p in poly))
        if b[2] <= DOOR_PATCH[0] or b[0] >= DOOR_PATCH[2] or b[3] <= DOOR_PATCH[1] or b[1] >= DOOR_PATCH[3]:
            continue
        assert cell not in out and sorted(poly) == sorted(rect(*b)), cell
        rest, hole = _split(b, DOOR_PATCH)
        out[cell] = [(rect(*r), dict(src.sectors[cell])) for r in rest] + \
                    [(rect(*hole), dict(src.sectors[cell], user_doorpatch=1))]
    return out


def source(replace):
    """MAP03 holding only KEEP (map_hinges3.m's sector numbers), as map_opendoor_theatre.source: lines' properties on
    their edges alone, and only where both sides are kept (where the excerpt ends, the room's own wall); no picture of a
    colour door; the office's leaf (LEAVES) without any properties, so that excerpt shows it shut by its own face; the
    cloakroom's door an ordinary door (build() gives it its lines). Unlike MAP25's, the foyer frame's portal line stays
    alive: excerpt returns its place, LINE 2's far end."""
    src = map_hinges3.m
    s = Map()
    s.align = set(src.align)
    for i in sorted(KEEP):
        for poly, sec in replace.get(i, [(src.polys[i], src.sectors[i])]):
            s.polys.append(list(poly))
            s.sectors.append(dict(sec))
    edges = [(p[k], p[(k + 1) % len(p)]) for p in s.polys for k in range(len(p))]
    leaf_edges = [(p[k], p[(k + 1) % len(p)]) for i in LEAVES for p in [src.polys[i]] for k in range(len(p))]

    def kept(key):
        a, b = tuple(key)
        return any(_on_seg(a, u, v) and _on_seg(b, u, v) for u, v in edges)

    def sides(key):
        a, b = tuple(key)
        out = set()
        for i, p in enumerate(src.polys):
            for k in range(len(p)):
                u, v = p[k], p[(k + 1) % len(p)]
                if (v[0] - u[0]) * (a[1] - u[1]) - (v[1] - u[1]) * (a[0] - u[0]) or \
                        (v[0] - u[0]) * (b[1] - u[1]) - (v[1] - u[1]) * (b[0] - u[0]):
                    continue
                ax = 0 if u[0] != v[0] else 1
                lo, hi = max(min(a[ax], b[ax]), min(u[ax], v[ax])), min(max(a[ax], b[ax]), max(u[ax], v[ax]))
                if hi > lo:
                    out.add(i)
        return out

    for key, p in src.lineprops.items():
        if not kept(key):
            continue
        a, b = tuple(key)
        if any(_on_seg(a, u, v) and _on_seg(b, u, v) for u, v in leaf_edges):
            continue
        if not sides(key) <= KEEP:
            continue
        if str(p.get("mid", "")).startswith(PICTURES):
            continue
        s.lineprops[key] = dict(p)
    a, c, d, b = CLOAK_DOOR
    for p, q in ((a, b), (c, d)):
        s.lineprops[frozenset((p, q))] = dict(special=12, args=(0, 24, 105), playeruse=True, exact=True)
    s.cuts = {c for c in src.cuts if any(_on_seg(c, u, v) for u, v in edges)}
    s.things = list(src.things)
    return s


def build(m, t, th, *, GREEN, STORE_FRAME, STORE_TAG, STORE_VOICE, LOCKED_TID, VOICE_T):
    """Lays the theatre THEN with the copy `th` moved by (TX, TY) (MAP03's coordinates), and puts it back. Returns
    (the first sector, LINE 2's far end (m1, m2, out, floor) absolute, P: MAP03's point -> absolute THEN)."""
    th.dx += TX
    th.dy += TY
    try:
        return _build(m, t, th, GREEN, STORE_FRAME, STORE_TAG, STORE_VOICE, LOCKED_TID, VOICE_T)
    finally:
        th.dx -= TX
        th.dy -= TY


def _build(m, t, th, GREEN, STORE_FRAME, STORE_TAG, STORE_VOICE, LOCKED_TID, VOICE_T):
    P = th.P
    first, ft = len(m.sectors), len(m.things)
    places = ajarmap.excerpt(m, source(replaced()), FOYER_AT, *P((0, 0)), nailed=False)
    assert len(places) == 1 and {places[0][0], places[0][1]} == {P(LINE2_MOUTH[0]), P(LINE2_MOUTH[1])}, places
    m.things[ft:] = [x for x in m.things[ft:] if x["type"] in ajarmap.SCENERY_T]
    th.thing(*BACKPACK_AT, BACKPACK_T)
    for sec in m.sectors[first:]:
        sec["light"] = max(96, sec["light"] - NIGHT_DIM)
        if sec.pop("user_doorpatch", None):
            sec["light"] = DOOR_PATCH_LIGHT
    excerpt_end = len(m.sectors)
    # the cloakroom's door, an ordinary door (as map_opendoor_theatre._cut_rooms): its own lines, USE from both sides
    xs = [P(p)[0] for p in CLOAK_DOOR]
    ys = [P(p)[1] for p in CLOAK_DOOR]
    leaf = next(i for i in range(first, excerpt_end) if m.sectors[i]["floor"] == m.sectors[i]["ceil"]
                and (min(p[0] for p in m.polys[i]), min(p[1] for p in m.polys[i]), max(p[0] for p in m.polys[i]),
                     max(p[1] for p in m.polys[i])) == (min(xs), min(ys), max(xs), max(ys)))
    a, c, d, b = (P(p) for p in CLOAK_DOOR)
    for p, q in ((a, b), (c, d)):
        m.line(p, q, special=12, args=(0, 24, 150), playeruse=True, monsteruse=True, repeatspecial=True, exact=True,
               back=leaf)
    # the auditorium's doors (the way into the stalls) and the office's door: shut faces, locked for the night
    face = map_hinges3.FDOOR                     # (MAP03's foyer door, its plain leaf: the office's face too)
    for p in {AUDITORIUM[0][0], AUDITORIUM[0][1], AUDITORIUM[1][1], *OFFICE_FACE}:
        th.cut(p)
    for p, q in AUDITORIUM:
        th.line(p, q, mid=face, dontpegbottom=True, exact=True, special=130, args=(LOCKED_TID,), playeruse=True,
                repeatspecial=True)
    th.line(*OFFICE_FACE, special=130, args=(LOCKED_TID,), playeruse=True, repeatspecial=True)
    # >>> the dressing (task map28-dress-b, 2026-12-11): LINE 2's mouth dressed as one of the foyer's doorways, its lines
    # and its recess where they were: the architrave on the wall beside it (JAMBS: AJ28BAW, AJ28BAE) and its head over
    # the opening (the mouth's upper AJ28BAH) with the small enamel 2 as the bus doors carry (tools/gfx_return_dressb.py);
    # the recess itself (made by the square's ajarmap.doorway after this) is given mahogany reveals and soffit there
    # (tools/map_return_square.py, dress_mouth2)
    import gfx_return_dressb as GB

    for (a, b), tex, x0 in zip(JAMBS, ("AJ28BAW", "AJ28BAE"), GB.JAMB_X0):
        assert (-P(b)[0]) % 64 == x0, (P(b), x0)                  # (the wall's lay at the piece's start, as drawn)
        th.cut(a, b)
        th.line(a, b, mid=tex)
    assert (-P(LINE2_MOUTH[1])[0]) % 64 == 0
    th.line(*LINE2_MOUTH, upper="AJ28BAH")
    # <<< the dressing
    # the playbill stands' ends: timber
    for x1, y1, x2, y2 in STANDS:
        for x in (x1, x2):
            th.line((x, y1), (x, y2), lower="AJWOOD")
    # --- the property store, its bolted door, frame 132 with GREEN in it
    store_first = len(m.sectors)
    bodies = [(box, dict(floor=top, side=side, ftex=flat, light=STORE_LIGHT)) for box, top, side, flat in PROPS]
    for box, feet in FLATS:
        bodies.append((box, dict(floor=FLAT_TOP, side="AJWOOD", ftex="AJTRIMF", light=STORE_LIGHT)))
        bodies += [(f, dict(floor=FOOT_TOP, side="AJWOOD", ftex="AJTRIMF", light=STORE_LIGHT)) for f in feet]
    ajarmap.fitted(th, STORE, bodies, floor=0, ceil=STORE_CEIL, light=STORE_LIGHT, **STORE_LOOK)
    for (x1, y1, x2, y2), feet in FLATS:                 # the flats' faces: painted south, raw canvas north
        th.line((x1, y1), (x2, y1), lower="AJ28LFL")
        th.line((x1, y2), (x2, y2), lower="AJ28LFB")
    for (x1, y1, x2, y2), top, side, flat in PROPS:
        if side not in WOOD_ENDS:
            continue
        if x2 - x1 < y2 - y1:
            ends = (((x1, y1), (x2, y1)), ((x1, y2), (x2, y2)))
        else:
            ends = (((x1, y1), (x1, y2)), ((x2, y1), (x2, y2)))
        for p, q in ends:
            inner = STORE[1] < p[1] < STORE[3] if p[1] == q[1] else STORE[0] < p[0] < STORE[2]
            if inner:
                th.line(p, q, lower="AJWOOD")
    sa, sb = STORE_DOOR
    ajarmap.bolted(m, P(sa), P(sb), (0, 1), 0, STORE_TAG)
    th.line(sa, sb, special=130, args=(STORE_VOICE,), playeruse=True, repeatspecial=True)
    th.thing(128, 1656, VOICE_T, id=STORE_VOICE, args=(7, STORE_TAG))
    t.frame(*STORE_FRAME_AT, (0, 1), STORE_FRAME, only=t.then.when)
    ajarmap.door(m, GREEN, *P(GREEN_AT), frame=STORE_FRAME)
    for (x, y), kind in STORE_THINGS:
        th.thing(x, y, kind)
    for x, y in DOOR_LAMPS:
        th.thing(x, y, STANDING_LAMP)
    dx, dy = th.dx, th.dy
    return first, places[0], (lambda p: (p[0] + dx, p[1] + dy)), store_first
