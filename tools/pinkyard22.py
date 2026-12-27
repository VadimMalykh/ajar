"""PINK's room over the depot as the yard shows it, in every map that has the yard (MAP22 at both times, MAP10, MAP28's
night of the 13th): the measures of the room's openings, the crew's doorway in the garage's face, the filled doorway in
the room, the fire stair's iron (its measures: pinkstair22.py). In MAP22's NOW coordinates; no map module is imported
here (tools/map_hinges10.py reads this file, and tools/pinkroom22.py, MAP22's room itself, reads MAP10).
"""
import ajarmap
import ajarthen
import pinkstair22 as stair
import square22
from ajarthen import NOW, THEN
from udmf import rect

D, PF = 48, 144                         # the yard's ground (48), the room's floor (144)
X, Y = 96, 1072                         # the room's south-west corner (MAP10's way_longer)
HOLE = (224, 992, 288, Y)               # through the garage's face
HOLE_TOP = PF + 96
PORCH = (176, 928, 336, 992)            # MAP10's, in the yard under the hole: a roof (ROOF) over the yard's ground
ROOF = (D + 32 + 128, PF + 96)
DOOR = (-112, -64)                      # THEN's doorway in the garage's face (y 992), between the trial bay and the bench
WAY = ((X, Y + 16), (X, Y + 80))        # the doorway in the room's west wall, south of PINK's far side
CATCH = ((224, 1000), (224, 1064))      # the lever, in the hole's west side
CAUSE, TAG = 2215, 2208                 # the stair's cause; its control sectors' tag
STAIR_Y = (928, 992)
THICK, LANDING_THICK = 8, 8
FIRST_TAG = 2270                        # the 3D floors' tags: at each time the four slabs', then the porch's roof
IRON = {THEN: ("AJ22TS", "AJ22TP"), NOW: ("AJ22TSN", "AJ22TPN")}        # (side, flat)
SIGN = {THEN: "AJ22CS", NOW: "AJ22CSN"}                 # the plate over the crew's doorway (square22.DRESSED)
HELD_T = {THEN: 20671, NOW: 20672}                      # AjarFireStairHeld, AjarFireStairHeldNow (map22.zs)
LEVER = {THEN: "AJ22SL", NOW: "AJ22SLN"}
WALLS = {THEN: "AJ22PW0", NOW: "AJXW2"}                 # THEN the depot's own painted brick (gfx_crew22); NOW MAP10's paper

# the crew's furniture in the room, THEN (pinkroom22.rooms) and, forty years on, NOW in MAP22 and in MAP10 (crew_left): one
# list, so that it stands at one place in all three. The bodies; then the models (gfx_crew22): x, y, the part THEN
# (AjarBayPart) and NOW (AjarStorePart, gfx_storefit), angle, its solids (AjarEve27Solid's unseen), their radius and height
COUNTER, STEP = (X, 1240, X + 144, 1264), 40            # the issue counter: from the west wall, 48 of floor behind it, 64 past its end; its height
CRATES, CRATE_H = [(352, 1280, 400, 1328), (304, 1296, 336, 1328)], 24          # a step
PART_T, OLD_T, SOLID_T = 20670, 20922, 20302
CREW_MODELS = [
    (168, 1252, 5, 8, 0, (), 0, 0),                                             # the lamp over the counter
    (176, 1327, 6, 3, 270, [(120 + 16 * k, 1320) for k in range(8)], 8, 88),    # the rack behind the counter
    (336, 1073, 7, 4, 90, [(314 + 22 * k, 1082) for k in range(3)], 10, 74),    # the lockers (1 off the wall: on its line, 1072, MAP10 took them to be outside)
]
# NOW, both maps: what a crate stands in the way of, the cells on it, the candelabrum before it (384, 1296 without it)
CREW_CELLS, CREW_CANDLE = (372, 1300), (384, 1264)


def crew_models(S, now):
    for x, y, then_part, now_part, angle, solids, radius, height in CREW_MODELS:
        S.thing(x, y, OLD_T if now else PART_T, angle=angle, args=(now_part if now else then_part,))
        for sx, sy in solids:
            S.thing(sx, sy, SOLID_T, args=(-1, 0, radius, height))


def crew_left(S, **look):
    """NOW, the room's floor north of the carpet with the counter and the crates in it, and the crew's racks, lockers and
    lamp: what forty years have left of them (pictures: gfx_depotroom). `look`: the room's own sector properties (MAP22's
    NOW: pinkroom22.rooms; MAP10: ajarmap.way_longer, which calls this for its north strip)."""
    x1, y1, x2, y2 = X, Y + 160, X + 320, Y + 256
    feats = []
    for (a, b, c, d), high, top in [(COUNTER, STEP, "AJDPCB")] + [(r, CRATE_H, t) for r, t in zip(CRATES, ("AJDPLA", "AJDPLB"))]:
        feats.append(((a, b, c, d), dict(floor=PF + high, ftex=top, raw=dict(xpanningfloor=float(-a % (c - a)),
                                                                              ypanningfloor=float(d % (d - b))))))
    ajarmap.shaped(S, (x1, y1, x2, y2), feats, **look)
    for a, b in (((x1, y1), (x1, y2)), ((x1, y2), (x2, y2)), ((x2, y1), (x2, y2))):      # (the paper runs on behind them)
        S.line(a, b, mid=look["wall"], exact=True)
    a, b, c, d = COUNTER
    for p, q, tex in (((a, b), (c, b), "AJDPCT"), ((c, b), (c, d), "AJDPCE"), ((c, d), (a, d), "AJDPCT")):
        S.line(p, q, lower=tex, exact="lower")
    for (a, b, c, d), tex in zip(CRATES, ("AJDPKA", "AJDPKB")):
        for p, q in (((a, d), (a, b)), ((a, b), (c, b)), ((c, b), (c, d))):
            S.line(p, q, lower=tex, exact="lower")
    crew_models(S, True)


def filled_way(S):
    """NOW the doorway in the room's west wall filled with stone: MAP22's NOW and MAP10."""
    a, b = WAY
    S.sector([a, b, (X - 16, b[1]), (X - 16, a[1])], floor=PF, ceil=PF + 96, light=150, wall="AJTRIM", ftex="AJTRIMF",
             ctex="AJTRIMF")
    S.line(a, b, upper=WALLS[NOW], dontpegtop=True)
    S.line((X - 16, a[1]), (X - 16, b[1]), mid="TANROCK2", dontpegbottom=True)


def crew_door(S, light, when):
    """The doorway in the garage's face shut, a recess 8 deep, the plate over it: its rusted leaf NOW (MAP22, MAP10), its
    shutter down for the night THEN (MAP28). Before square22.garage()."""
    d1, d2 = DOOR
    S.sector(rect(d1, 992, d2, 1000), floor=D, ceil=D + 96, light=light, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    S.line((d1, 1000), (d2, 1000), mid={NOW: "AJ22GSN", THEN: "AJ22GS"}[when], dontpegbottom=True)
    S.line((d1, 992), (d2, 992), upper=SIGN[when], dontpegtop=True)


def seen_over_the_fence(m, S, when):
    """MAP29 and MAP30, whose yard is scenery behind the fence (square22.standin_yard: what is not seen is left out): of all
    this only the fire stair's model, held up: its girder and sheaves stand over the bus and the fence from the gateway on."""
    m.thing(*S.P(stair.FOOT), HELD_T[when], angle=0)


def iron(m, S, when, light, control, first=None, held=False, sill=None, roof=True):
    """The porch's roof and the stair, 3D floors in the yard at one time, once the garage's face is drawn. Returns the
    tags used (five from `first`). `held` (MAP28 and MAP10, where nobody lets it down): the flight up, nothing that moves, and its
    model a thing of the map. `sill`: a box in the wall that the landing's iron goes on into (MAP28's shut hole). `roof`
    False: the porch's roof is there already (MAP10's own)."""
    k0 = first or FIRST_TAG + (0 if when == THEN else 5)
    y1, y2 = STAIR_Y
    slabs = [(a, b, *stair.TREAD_Y, down, up, THICK) for a, b, down, up in stair.TREADS]
    slabs.append((*stair.LANDING[:2], y1, y2, stair.LANDING[2], stair.LANDING[2], LANDING_THICK))
    edges = sorted({v for s in slabs for v in s[:2]} | {PORCH[0], PORCH[2]})
    for i, b in list(square22.sectors_in(m, (-512, y1, 512, y2), S).items()):
        lx, rx = b[0], b[2]
        cuts = [e + S.dx for e in edges if lx < e + S.dx < rx]
        for j, (c1, d1, c2, d2) in square22.split_rect(m, i, [lx, *cuts, rx], [b[1], b[3]],
                                                       lambda *a: None) if cuts else [(i, b)]:
            if stair.TREADS[0][0] <= c1 - S.dx and c2 - S.dx <= stair.TREADS[-1][1]:       # the strings' strips
                ys = [e + S.dy for e in stair.TREAD_Y if d1 < e + S.dy < d2]
                square22.split_rect(m, j, [c1, c2], [d1, *ys, d2], lambda *a: None)
    cx, cy = control
    side, flat = IRON[when]
    for k, (x1, x2, ya, yb, down, up, thick) in enumerate(slabs):
        under = square22.sectors_in(m, (x1, ya, x2, yb), S)
        assert sum((b[2] - b[0]) * (b[3] - b[1]) for b in under.values()) == (x2 - x1) * (yb - ya), (when, x1, x2)
        if sill and k == len(slabs) - 1:
            under.update(square22.sectors_in(m, sill, S))
        for i in under:
            s = m.sectors[i]
            ids = str(s["raw"].get("moreids", "")).split()
            s["raw"] = dict(s["raw"], moreids=" ".join(ids + [str(k0 + k)]))
        y = cy + 96 * k
        moves = {} if up == down or held else dict(id=TAG, raw=ajarthen.heights(floors=(up - thick, down - thick), ceils=(up, down)))
        m.sector(rect(cx, y, cx + 64, y + 64), floor=up - thick, ceil=up, light=light, wall=side, ftex=flat, ctex=flat,
                 **moves)
        m.line((cx, y), (cx, y + 64), special=160, args=(k0 + k, 1, 1, 255))
    if roof:
        square22.roof3d(m, list(square22.sectors_in(m, PORCH, S)), *ROOF, tag=k0 + 4, control=(cx, cy + 96 * 4), light=light,
                        sides="AJTRIM")
    # a USE line in the garage's face before a piece of the yard cut here (MAP28's stand): the piece is a new sector, made
    # after the one behind the line, and udmf.py would face the line that way: its front stays the yard's
    fy = y2 + S.dy
    for key, v in list(m.lineprops.items()):
        if not v.get("special") or len(key) != 2 or {q[1] for q in key} != {fy}:
            continue
        lo, hi = sorted(q[0] for q in key)
        if hi <= edges[0] + S.dx or lo >= edges[-1] + S.dx:
            continue
        xs = sorted({q[0] for poly in m.polys for q in poly if q[1] == fy and lo <= q[0] <= hi} | {lo, hi})
        behind = [(a, b, square22.sector_at(m, ((a + b) / 2, fy + 1))) for a, b in zip(xs, xs[1:])]
        if all(i is not None for _, _, i in behind):
            del m.lineprops[key]
            for a, b, i in behind:
                m.lineprops[frozenset(((a, fy), (b, fy)))] = dict(v, back=i)
    if held:
        S.thing(*stair.FOOT, HELD_T[when], angle=0)
    return range(k0, k0 + 5)
