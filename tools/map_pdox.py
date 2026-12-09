"""The paradox lab (map PDOX, "Ajar: the paradox lab"): MAP=PDOX ./run.sh

An engine and rules lab for the fourth secret level (PLAN.md, "The fourth
secret level: the paradox department", "The paradox lab: what it has to show"
and "The paradox lab (built 2026-11-30)"): rooms of goes (src/zscript/plate.zs)
joined with THEN and NOW (src/zscript/then.zs, tools/ajarthen.py) and with
credit; the rules are src/zscript/pdox.zs, the tests src/zscript/pdoxtest.zs
(MAP=PDOX MODE=1, 3..8 tools/smoke.sh). Plain colours, no look, no monsters.
THEN is NOW + (0, 4096). The two rooms are built by bridge_room() and
credit_room(), which MAP34 (tools/map_borrowed.py) calls too, moved and with
ids of its own (bridge_room() as its room 2; credit_room() was its room 4 until its third version, 2026-12-09); with the lab's arguments they make this map as before.

Room 1, the bridge and the gate (fight 1, a room of goes in two times). NOW,
from south to north: the near side N (0..512 by 0..512, where the player
starts), the trench (y 512..832: 320 wide, 96 deep) with the bridge P (x
192..320) over it, the far side F (y 832..1152) and in its north wall the gate
G (x 224..288); behind G a passage that ends in a drop of 64 into room 2. THEN
the same hall, whole (no trench, no gate), with the cause's lever on its east
wall just north of the clocked doorway (y 264..328; on F's north wall before
Vadim's first play: PLAN.md, "The paradox lab after Vadim's first play"). One cause (tid 31, sector tag 11): setting 0 P up (floor 0)
and G shut; setting 1 P down (floor -96) and G open (128). A fixed clocked
doorway in N's east wall (frame 101 NOW, 121 THEN: the clocked door hung there
from the start and nailed, by the AjarPdoxRoom). Time doors (hall lines 3101..
3104): 1 N's west wall, 2 F's west wall, 3 THEN in the west wall where the
trench is NOW, 4 the trench's west wall (so that the trench is no dead end);
the box west of N, with the plate that forgets.

Room 2, on credit (fight 2, a room of goes NOW only; floor -64). The near side
A2 (x 128..704, y 1296..1488, under the drop), the credit gate C in its east
wall (sector tag 601; it opens on credit no sooner than 0:10 of the go: the
room thing's args[4]), the far side B2 (x 720..1360, y 1232..1552) with C's
plate by the time door (within 200 of its mouth, so that a later go is on it
in two or three seconds), the time door in its south wall and the box behind
it, and the way on W (sector tag 602) in its east wall; behind W the exit.
"""
import ajarmap
import ajartime
from ajarthen import Times, CLOCK_ONLY, CLOCK_TRIM, Part, LA, FA, KA, KC
from udmf import Map, rect

m = Map()
OFF = 4096
HALL_NOW, HALL_THEN = 0xD4D8DC, 0xF0E2C4
BRIDGE, TRENCH, BOX = 0xA8C0E0, 0x9C9890, 0xFFE8C0
NEAR2, FAR2, OUT = 0xDCE8D4, 0xE8DCD0, 0xE0F0D8

PDOX_CAUSE_T, PDOX_ROOM_T, CREDIT_GATE_T, CREDIT_WAY_T = 20260, 20261, 20262, 20263
FE, FP, PT, SR = Part("FE"), Part("FP"), Part("PT"), Part("SR")     # MAP11's hall floor, pump room floor, tread plate, riser
CAUSE, CAUSE_TAG = 31, 11           # the cause's tid and the sector tag of P and G
FRAME = 101                         # the fixed clocked doorway (121 THEN)
GATE, WAY = 601, 602                # the credit gate's and the way on's sector tags
PLATE = (1136, 1296)                # by the time door's mouth (1040, 1232), off go 1's way along y 1392
NOT_BEFORE = 10                     # the credit gate opens on credit no sooner than this (seconds of the go)
START = (256, 64)
LEVER = ((512, 328), (512, 264))    # THEN, on N's east wall just north of the clocked doorway (192..256)

t = Times(m, off=(0, OFF), at=(64, 400))        # THEN if y > 2448


def pdox_shutter(m, a, b, out, floor, tag, kind, **k):
    """A shutter (ajartime.shutter) whose thing is one of the lab's own kinds (`k`: shutter()'s own)."""
    si = ajartime.shutter(m, a, b, out, floor, tag, **k)
    assert m.things[-1]["type"] == ajartime.SHUTTER_T
    m.things[-1]["type"] = kind
    return si


# === the two rooms, as functions: MAP34 "Borrowed Time" (tools/map_borrowed.py) builds them again ==========
def dist(a, b):
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5


def bridge_room(m, t, k, *, at=(0, 0), z=0, cause=CAUSE, tag=CAUSE_TAG, frame=FRAME, n=0, name="room 1",
                zone_y=(-16, 1296), start=None, entry=START, aged=None):
    """Room 1, the bridge and the gate, as a room of goes `k` (its box, time doors and zones) with its corner
    at `at`, its floor at `z` (the lab: (0, 0), 0); THEN is t's copy. `cause` the cause's tid, `tag` the sector
    tag of P and G, `frame` the fixed clocked doorway's line id (+ THEN_ID THEN), `n` the clocked door's
    number (Times.clocked). `zone_y`: the hall's zone NOW from and to (in the room's own y). `start`: the
    player's start (the lab's). `entry`: where a go begins on N's floor, for the lever's distance. Returns
    {"zone": the hall's zone NOW, "then": its zone THEN, "regions": on_foot's}.
    `aged` (MAP34's second version; None, the lab: as before): one hall at two ages, aged_bridge_room()."""
    if aged:
        return aged_bridge_room(m, t, k, at=at, z=z, cause=cause, tag=tag, frame=frame, n=n, name=name,
                                zone_y=zone_y, start=start, entry=entry, **aged)
    X, Y = at
    OFF = t.off[1]

    def P(x, y):
        return (X + x, Y + y)

    def B(x1, y1, x2, y2):
        return (X + x1, Y + y1, X + x2, Y + y2)

    first = len(m.polys)
    t.now.room(B(0, 0, 512, 512), floor=z, ceil=z + 192, light=190, color=HALL_NOW)                   # N
    t.now.room(B(0, 512, 192, 832), floor=z - 96, ceil=z + 192, light=170, color=TRENCH)              # the trench, west of P
    t.now.room(B(192, 512, 320, 832), floor=z, ceil=z + 192, light=190, color=BRIDGE, id=tag,         # P
               raw={"user_floors": 1, "user_f0": z, "user_f1": z - 96})
    t.now.room(B(320, 512, 512, 832), floor=z - 96, ceil=z + 192, light=170, color=TRENCH)            # the trench, east of P
    t.now.room(B(0, 832, 512, 1152), floor=z, ceil=z + 192, light=190, color=HALL_NOW)                # F
    # G: shut (its ceiling at its floor) in setting 0, open 128 in setting 1; it does not come down on anyone
    t.now.room(B(224, 1152, 288, 1168), floor=z, ceil=z, light=160, wall="AJBOLT", ftex="AJTRIMF", ctex="AJTRIMF",
               id=tag, raw={"user_ceils": 1, "user_c0": z, "user_c1": z + 128, "user_hold": 1})
    for p, q in ((P(224, 1152), P(288, 1152)), (P(224, 1168), P(288, 1168))):
        t.now.line(p, q, exact=True)
    for p, q in ((P(224, 1152), P(224, 1168)), (P(288, 1152), P(288, 1168))):
        t.now.line(p, q, mid="AJTRIM", dontpegbottom=True)
    t.now.room(B(192, 1168, 320, 1296), floor=z, ceil=z + 160, light=190, color=HALL_NOW)            # the passage, to the drop
    # THEN: the same hall, whole
    t.then.room(B(0, 0, 512, 512), floor=z, ceil=z + 192, light=225, color=HALL_THEN)
    t.then.room(B(0, 512, 512, 832), floor=z, ceil=z + 192, light=225, color=HALL_THEN)
    t.then.room(B(0, 832, 512, 1152), floor=z, ceil=z + 192, light=225, color=HALL_THEN)
    t.lever(P(*LEVER[0]), P(*LEVER[1]), cause)                                                         # live THEN, dead NOW
    t.then.thing(X + 470, Y + 296, PDOX_CAUSE_T, id=cause, args=(2, tag, 0, 0, 0))
    # the fixed clocked doorway: the clocked door hung in `frame` from the start (its other leaf THEN), nailed
    for c, colour in ((t.now, HALL_NOW), (t.then, HALL_THEN)):                                        # (as Times.clock_frame)
        c.frame(P(512, 192), P(512, 256), (1, 0), frame, z, only=CLOCK_ONLY, trim=CLOCK_TRIM, color=colour)
    t.clocked(X + 480, Y + 224, 0, frame=frame, n=n)
    m.thing(X + 64, Y + 64, PDOX_ROOM_T, args=(k, 0, 0, frame))
    if start:
        m.thing(*start, 1, angle=90)

    # the time doors, the box and the zones
    ajartime.hall_door(m, k, 1, P(0, 224), P(0, 288), (-1, 0), z, color=HALL_NOW)
    ajartime.hall_door(m, k, 2, P(0, 960), P(0, 1024), (-1, 0), z, color=HALL_NOW)
    ajartime.hall_door(m, k, 3, P(0, OFF + 640), P(0, OFF + 704), (-1, 0), z, color=HALL_THEN)
    ajartime.hall_door(m, k, 4, P(0, 640), P(0, 704), (-1, 0), z - 96, color=TRENCH)
    m.sector(rect(*B(-400, 160, -208, 352)), floor=z, ceil=z + 160, light=210, color=BOX)
    ajartime.box_door(m, k, 1, P(-208, 224), P(-208, 288), (1, 0), z, color=BOX)
    ajartime.zone(m, k, 1, *B(-400, 160, -208, 352), grow=64)
    ajartime.anew(m, X - 398, Y + 256, 0)
    zone_now = B(-80, zone_y[0], 592, zone_y[1])    # N, the trench, F, the passage, the stubs of the time doors and of the doorway
    zone_then = B(-80, OFF - 16, 592, OFF + 1176)
    for zz in (zone_now, zone_then):
        ajartime.zone(m, k, 0, *zz, goes=True)

    # no dead end: from every place of the room a time door on foot (the passage: the drop, out of the room)
    R1 = {"near": B(0, 0, 512, 512), "bridge": B(192, 512, 320, 832), "trench": B(0, 512, 512, 832),
          "far": B(0, 832, 512, 1152), "passage": B(192, 1168, 320, 1296), "then": B(0, OFF, 512, OFF + 1152)}
    ajartime.on_foot(name, R1,
                     [("near", "bridge", True), ("bridge", "far", True), ("near", "trench"), ("bridge", "trench"),
                      ("far", "trench"), ("near", "then", True)],
                     {"near": [P(0, 256)], "far": [P(0, 992)], "then": [P(0, OFF + 672)], "trench": [P(0, 672)],
                      "passage": [P(256, 1296)]})
    ajartime.covers(m, name, first, R1, zone=zone_now)
    ajartime.covers(m, name + " THEN", first, R1, zone=zone_then)
    # the trench is no gap to run across (320), and the drop out of the room no step to climb back (64)
    assert 832 - 512 >= 256 and 0 - (-64) >= 48

    # a later go reaches the lever in well under the time a go needs to cross P: entry -> the doorway -> the
    # lever at most half of entry -> P's north end
    doorway = (512, 224)
    lever_mid = ((LEVER[0][0] + LEVER[1][0]) / 2, (LEVER[0][1] + LEVER[1][1]) / 2)
    to_lever, to_p_end = dist(entry, doorway) + dist(doorway, lever_mid), dist(entry, (256, 832))
    assert to_lever <= to_p_end / 2, f"the lever is {to_lever:.0f} away, P's north end {to_p_end:.0f}"
    assert min(LEVER[0][1], LEVER[1][1]) >= 256 + 8, "the lever runs into the doorway's recess"
    return {"zone": zone_now, "then": zone_then, "regions": R1}


# --- one hall at two ages (MAP34's second version, 2026-12-01; PLAN.md "MAP34 "Borrowed Time": the second
# version"): THEN the hall new, MAP11's look 2 (Thaw), full light, every lamp lit; NOW the same hall forty years
# on, look 3 (Post Box): dimmer, some lamps dead, the floor stained, the bridges rusted (tools/gfx_borrowed.py) --
def dress(kind, *, lamp=True, stain=False):
    """A sector's dress at two ages, as Times.room's keywords: `kind` "place" (a floor of the hall), "trench" or
    "bridge"; NOW `lamp` its tube still lit (else dead and the place darker), `stain` its floor stained."""
    if kind == "trench":
        now, then = dict(ftex=FP, ctex=KA, light=112), dict(ftex=FE, ctex=KA, light=200)
    elif kind == "bridge":
        now = dict(ftex="AJ34BR3", side="AJ34BS3", ctex=KC if lamp else KA, light=152 if lamp else 132)
        then = dict(ftex=PT, side=SR, ctex=KA, light=224)
    else:
        now = dict(ftex="AJ34ST3" if stain else FA, ctex=KC if lamp else KA, light=160 if lamp else 136)
        then = dict(ftex=FA, ctex=KA, light=224)
    return dict(wall=LA, now=now, then=then)


def aged_bridge_room(m, t, k, *, at, z, cause, tag, frame, n, name, zone_y, start, entry, seized, bay=1):
    """Room 1 as one hall at two ages (bridge_room(aged=)): THEN the same trench, bridge P, far side, gate G and
    passage as NOW (the passage THEN ends in a wall where NOW it drops into the next room), P and G THEN moved
    by the same cause as NOW's, over then.zs's 64 tics (the lever's machine); NOW at once, with a shimmer (the
    cause's user_snapnow). The lever NOW seized with rust (Times.seized; `seized` its thing's tid). The bay
    number `bay` on the trench's east wall at both times. Time doors (hall lines): 1 N, 2 F, 3 the trench
    THEN (west half), 4 the trench (west half), 5 N THEN, 6 F THEN, 7 the passage THEN, 8 the trench's east
    half, 9 the same THEN (a body that falls in east of a standing bridge is no longer shut in there).
    Returns as bridge_room."""
    X, Y = at
    OFF = t.off[1]

    def P(x, y):
        return (X + x, Y + y)

    def B(x1, y1, x2, y2):
        return (X + x1, Y + y1, X + x2, Y + y2)

    first = len(m.polys)
    floors = {"user_floors": 1, "user_f0": z, "user_f1": z - 96}
    t.room(B(0, 0, 512, 512), floor=z, ceil=z + 192, **dress("place"))                                # N
    t.room(B(0, 512, 192, 832), floor=z - 96, ceil=z + 192, **dress("trench"))                        # the trench, west of P
    t.room(B(192, 512, 320, 832), floor=z, ceil=z + 192, id=tag, raw=floors, **dress("bridge"))       # P, at both times
    t.room(B(320, 512, 512, 832), floor=z - 96, ceil=z + 192, **dress("trench"))                      # the trench, east of P
    t.room(B(0, 832, 512, 1152), floor=z, ceil=z + 192, **dress("place", lamp=False, stain=True))     # F
    # G at both times: shut (its ceiling at its floor) in setting 0, open 128 in setting 1
    t.room(B(224, 1152, 288, 1168), floor=z, ceil=z, light=160, wall="AJBOLT", ftex="AJTRIMF", ctex="AJTRIMF",
           id=tag, raw={"user_ceils": 1, "user_c0": z, "user_c1": z + 128, "user_hold": 1})
    for p, q in ((P(224, 1152), P(288, 1152)), (P(224, 1168), P(288, 1168))):
        t.line(p, q, exact=True)
    for p, q in ((P(224, 1152), P(224, 1168)), (P(288, 1152), P(288, 1168))):
        t.line(p, q, mid="AJTRIM", dontpegbottom=True)
    d = dress("place")                                                                                 # the passage: NOW to the
    t.now.room(B(192, 1168, 320, 1296), floor=z, ceil=z + 160, wall=d["wall"], **d["now"])            # drop, THEN to a wall
    t.then.room(B(192, 1168, 320, 1280), floor=z, ceil=z + 160, wall=d["wall"], **d["then"])
    t.lever(P(*LEVER[0]), P(*LEVER[1]), cause)                                                         # live THEN
    t.seized(P(*LEVER[0]), P(*LEVER[1]), cause, seized, (X + 470, Y + 296))                           # seized NOW
    t.then.thing(X + 470, Y + 296, PDOX_CAUSE_T, id=cause, args=(2, tag, 0, 0, 0), user_snapnow=1)
    for c in t.copies:                                                                                 # (as Times.clock_frame)
        c.frame(P(512, 192), P(512, 256), (1, 0), frame, z, only=CLOCK_ONLY, trim=CLOCK_TRIM)
    t.clocked(X + 480, Y + 224, 0, frame=frame, n=n)
    m.thing(X + 64, Y + 64, PDOX_ROOM_T, args=(k, 0, 0, frame))
    if start:
        m.thing(*start, 1, angle=90)
    # the bay number on the trench's east wall, fresh THEN and faded NOW
    t.cut(P(512, 640), P(512, 704))
    for c in t.copies:
        c.line(P(512, 640), P(512, 704), mid=f"AJ34N{bay}{c.look}", exact=True)

    # the time doors, the box and the zones
    for j, (x, y, out, fl) in enumerate(((0, 224, (-1, 0), z), (0, 960, (-1, 0), z), (0, OFF + 640, (-1, 0), z - 96),
                                         (0, 640, (-1, 0), z - 96), (0, OFF + 224, (-1, 0), z),
                                         (0, OFF + 960, (-1, 0), z), (192, OFF + 1184, (-1, 0), z),
                                         (512, 544, (1, 0), z - 96), (512, OFF + 544, (1, 0), z - 96)), 1):
        ajartime.hall_door(m, k, j, P(x, y), P(x, y + 64), out, fl)
    m.sector(rect(*B(-400, 160, -208, 352)), floor=z, ceil=z + 160, light=210, color=BOX)
    ajartime.box_door(m, k, 1, P(-208, 224), P(-208, 288), (1, 0), z, color=BOX)
    ajartime.zone(m, k, 1, *B(-400, 160, -208, 352), grow=64)
    ajartime.anew(m, X - 398, Y + 256, 0)
    zone_now = B(-80, zone_y[0], 592, zone_y[1])
    zone_then = B(-80, OFF - 16, 592, OFF + 1280)       # the passage THEN too (it ends at 1280)
    for zz in (zone_now, zone_then):
        ajartime.zone(m, k, 0, *zz, goes=True)

    # no dead end: from every place of the room, at either time, a time door on foot
    R1 = {}
    for sfx, dy in (("", 0), ("T", OFF)):
        R1.update({"near" + sfx: B(0, dy, 512, dy + 512), "bridge" + sfx: B(192, dy + 512, 320, dy + 832),
                   "trench" + sfx: B(0, dy + 512, 192, dy + 832), "trenchE" + sfx: B(320, dy + 512, 512, dy + 832),
                   "far" + sfx: B(0, dy + 832, 512, dy + 1152),
                   "passage" + sfx: B(192, dy + 1168, 320, dy + (1296 if not sfx else 1280))})
    links = [("near", "nearT", True)]                    # the doorway
    for s in ("", "T"):
        links += [("near" + s, "bridge" + s, True), ("bridge" + s, "far" + s, True), ("far" + s, "passage" + s, True)]
        links += [(a + s, b + s) for a in ("near", "bridge", "far") for b in ("trench", "trenchE")]
    ajartime.on_foot(name, R1, links,
                     {"near": [P(0, 256)], "far": [P(0, 992)], "trench": [P(0, 672)], "trenchE": [P(512, 576)],
                      "passage": [P(256, 1296)], "nearT": [P(0, OFF + 256)], "farT": [P(0, OFF + 992)],
                      "trenchT": [P(0, OFF + 672)], "trenchET": [P(512, OFF + 576)], "passageT": [P(192, OFF + 1216)]})
    ajartime.covers(m, name, first, R1, zone=zone_now)
    ajartime.covers(m, name + " THEN", first, R1, zone=zone_then)
    assert zone_then[3] <= Y + OFF + 1280, "the passage THEN reaches past its zone"
    assert 832 - 512 >= 256 and 0 - (-64) >= 48
    doorway = (512, 224)
    lever_mid = ((LEVER[0][0] + LEVER[1][0]) / 2, (LEVER[0][1] + LEVER[1][1]) / 2)
    to_lever, to_p_end = dist(entry, doorway) + dist(doorway, lever_mid), dist(entry, (256, 832))
    assert to_lever <= to_p_end / 2, f"the lever is {to_lever:.0f} away, P's north end {to_p_end:.0f}"
    return {"zone": zone_now, "then": zone_then, "regions": R1}


def gate_window(m, a, b, out, floor, *, thick=16, sill=32, top=120, wall="AJWALL"):
    """An opening beside a gate (MAP34's second version: one watches through it an earlier self come up to the
    gate and go through): a-b its edge on one side of the wall, `out` through the wall. Seen and shot through,
    never walked: its sill `sill` over `floor` (no step climbs it) and both its faces impassable. `wall` the
    rooms' wall, over and under it. Returns its sector (ajartime.sealed() says nothing walks into it)."""
    c = (a[0] + out[0] * thick, a[1] + out[1] * thick)
    d = (b[0] + out[0] * thick, b[1] + out[1] * thick)
    si = m.sector([a, b, d, c], floor=floor + sill, ceil=floor + top, light=200, wall="AJTRIM", ftex="AJTRIMF",
                  ctex="AJTRIMF")
    for p, q in ((a, b), (c, d)):
        m.line(p, q, blocking=True, upper=wall, lower=wall)
    assert sill > 24, "a window's sill is a step"
    return si


def credit_room(m, k, *, at=(0, 0), z=-64, gate=GATE, way=WAY, name="room 2", ledge=0, colour=None, window=False,
                not_before=NOT_BEFORE):
    """Room 2, on credit, as a room of goes `k` with the lab's room 2 moved by `at` and its floor at `z` (the
    lab: (0, 0), -64). `gate` and `way` the sector tags of the credit gate C and the way on W. Its near side is
    come into by a drop from the south at x 192..320; `ledge`: its zone begins that far north of the drop (16:
    once the body is wholly over the drop; the lab: 0). Behind W (x 1376 on) is the caller's. Returns
    {"zones": the hall's zones}.
    MAP34's second version (both None/False in the lab): `colour` (0xRRGGBB) C's colour, as room 5's gates: C
    lit in it, a band of it 80 deep across B2 under the plate, and C's thing's user_colour (its owed stretches'
    marks on the go bar, table.zs); `window`: an opening beside C in the same wall (gate_window), from which
    one in B2 watches an earlier self come up to C and go through. The return has "window": its sector.
    `not_before`: C opens on credit no sooner than that many seconds of the go (the lab: NOT_BEFORE, 0:10;
    MAP34 since 2026-12-08: 5)."""
    X, Y = at

    def P(x, y):
        return (X + x, Y + y)

    def B(x1, y1, x2, y2):
        return (X + x1, Y + y1, X + x2, Y + y2)

    first = len(m.polys)
    m.sector(rect(*B(128, 1296, 704, 1488)), floor=z, ceil=z + 192, light=200, color=NEAR2)      # A2, under the drop
    pdox_shutter(m, P(704, 1360), P(704, 1424), (1, 0), z, gate, CREDIT_GATE_T, **({"color": colour} if colour else {}))
    if colour:                                                                                   # C, worked from A2
        m.things[-1]["user_colour"] = colour
        for y1, y2 in ((1232, PLATE[1] - 40), (PLATE[1] - 40, PLATE[1] + 40), (PLATE[1] + 40, 1552)):   # B2, banded
            band = y1 == PLATE[1] - 40
            m.sector(rect(*B(720, y1, 1360, y2)), floor=z, ceil=z + 192, light=220 if band else 200,
                     color=colour if band else FAR2)
    else:
        m.sector(rect(*B(720, 1232, 1360, 1552)), floor=z, ceil=z + 192, light=200, color=FAR2)      # B2
    win = gate_window(m, P(704, 1432), P(704, 1480), (1, 0), z) if window else None              # beside C, north of it
    ajartime.shutter_plate(m, *P(*PLATE), gate)
    pdox_shutter(m, P(1376, 1360), P(1376, 1424), (-1, 0), z, way, CREDIT_WAY_T)              # W, worked from the exit side
    m.thing(X + 1300, Y + 1500, PDOX_ROOM_T, args=(k, gate, way, 0, not_before))
    assert min(dist(PLATE, (712, 1392)), dist(PLATE, (720, 1392))) >= 256, "the plate is too near its gate"
    assert dist(PLATE, (1040, 1232)) <= 200, "the plate is too far from the time door's mouth"
    assert abs(PLATE[1] - 1392) >= 64, "the plate stands on the way from the gate to the way on"

    # the time door, the box and the zones
    ajartime.hall_door(m, k, 1, P(1008, 1232), P(1072, 1232), (0, -1), z, color=FAR2)
    m.sector(rect(*B(944, 880, 1136, 1072)), floor=z, ceil=z + 160, light=210, color=BOX)
    ajartime.box_door(m, k, 1, P(1008, 1072), P(1072, 1072), (0, 1), z, color=BOX)
    ajartime.zone(m, k, 1, *B(944, 880, 1136, 1072), grow=64)
    ajartime.anew(m, X + 1134, Y + 976, 180)
    zones = [B(120, 1296 + ledge, 720, 1496), B(720, 1160, 1360, 1560)]     # A2 with C's first half; B2 with the stub, to W
    for zz in zones:
        ajartime.zone(m, k, 0, *zz, goes=True)
    assert zones[1][1] > Y + 1072 + 64, "the room's box zone and hall zone overlap"

    R2 = {"near2": B(128, 1296, 704, 1488), "far2": B(720, 1232, 1360, 1552)}
    ajartime.on_foot(name, R2, [("near2", "far2")], {"far2": [P(1040, 1232)]})     # C always opens from A2
    ajartime.covers(m, name, first, R2, zone=B(120, 1160, 1360, 1560))
    if win is not None:
        assert ajartime.sealed(m, win), f"{name}: something walks into the window beside the gate"
    return {"zones": zones, "window": win}


# === room 1: the bridge and the gate =========================================
bridge_room(m, t, 1, start=START)

# === room 2: on credit ========================================================
credit_room(m, 2)

# the exit, behind W (out of the room's zones)
m.sector(rect(1376, 1328, 1504, 1456), floor=-64, ceil=96, light=200, color=OUT)
m.sector(rect(1504, 1328, 1568, 1456), floor=-64, ceil=96, light=230, color=OUT, ftex="AJTRIMF")
m.line((1504, 1328), (1504, 1456), special=243, playercross=True)
m.line((1568, 1328), (1568, 1456), mid="AJEXIT", exact=True)

import ajarthen
assert not ajarthen.check_ids(m), ajarthen.check_ids(m)
assert all(OFF + 0 > 400 + OFF / 2 > y for y in (1560, 1552)), "a NOW room lies past half the shift"

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
