"""The hinge lab (map HINGE, "Ajar: the hinge lab"; PLAN.md, "The hinge lab: what it has to show" and "The hinge lab
(built 2026-12-05)"), for MAP27 "Vacant Possession". MAP=HINGE ./run.sh. Built by tools/classic.py (levels(): HINGE)
into build/ajar-classic.pk3 only, from the player's own doom2.wad: nothing of id's is in this file, only indices of
Monster Condo (the IWAD's MAP27, its checksum in classic.CHECKSUMS) and offsets.

Monster Condo twice, at two times of then.zs (ajarthen.Times(before=True, old=True)), ten years apart:
  * AFTER, Doom's time, at MAP27 + (SHIFT, 0): then.zs's THEN (T_THEN, 1). Frames and far sides there have the
    NOW line id + 20. The house as id made it, its monsters and pickups out (the tests bring what they ask for).
  * the EVE, ten years earlier, at MAP27 + (2 x SHIFT, 0): then.zs's BEFORE (T_BEFORE, 2), ids + 40. The house
    before its tenants: the light up, Hell's dressing and the corpses out, lamps for candles (a first take), no door
    asks for a skull.
  NOW (the AjarThen thing's own time, at x 0) has nothing: the level is the two times alone.
  * Ajar's own room at each time, south of the start hall (classic.py sews its throat to Monster Condo's line 100,
    Piece.seam): frame 101 (64 wide; the ten-year door's: 121 AFTER, 141 the eve) and frame 102 (128 wide, a frame
    of Ajar's that a hinge door fits: 122, 142) in its south wall; on the eve also frame 103 (64 wide, east wall),
    which has no twin AFTER. The start is the eve's room, the ten-year door
    and GREEN leaning there. GREEN's far side is 128 wide (203: 223 AFTER, 243 the eve), cut into the start hall's
    west wall (line 99), so that Ajar's colour door fits a hinge doorway.

The hinge doors (HINGE: door n, its door sector, the face toward the other room (the frame face: AjarFrame there,
frame 110 + n), the face toward its own room (its far side: 300 + n), how much deeper its doorway is made):
  1  sector 114 (BIGDOOR7), frame face line 82 (to the start hall, 94), far face 83 (own room 0, the middle hall)
  2  sector 87 (BIGDOOR1), frame face 306 (to 85), far face 307 (own room 86, the north wing with the exit)
  3  sector 24 (BIGDOOR7), frame face 615 (to 8), far face 614 (own room 30)
  4  sector 27 (BIGDOOR7, the yellow skull's), frame face 626 (to 8), far face 751 (own room 26, the north-west
     wing with the blue skull)
Every hinge doorway is made deeper, 32 from face to face (the far face moved into its own room, at both times):
a walker is let through a face only while nothing blocks within its radius behind it (the eight doors lab, "The depth
behind the face"); id's 16 and 8 let nobody through. On the eve each door sector stands open (its ceiling at the
lowest ceiling beside it less 4, as Doom opens it) and its faces' specials are off: the frame face USEs its frame
(Thing_Activate), the far face has none. AFTER every face keeps Doom's own special (kept in an AjarDoomNote thing
while Line_SetPortal makes the portal at load; hinge.zs puts it back).

Hell's marble doors (82, the red skull's, before the exit; 18) are not hinge doors (the session, 2026-12-05): AFTER
they are id's doors untouched; on the eve bare arches (the door sector up, the specials off). So too every other
door that asks for a key on the eve (the blue skull's, 64; the yellow skull's 140). On the eve the house's
teleporters do nothing (TELEPORTS).

The found door (the session, 2026-12-05: a narrow door of Ajar's make, not a hinge door): RED, 64 wide, hangs AFTER
from the first tic, new and open, in frame 104 (124 AFTER, 144 on the eve), cut 64 wide into the west wall of id's
secret closet 129 (line 881, from 32 along: y -1056..-992 of MAP27, x -2144) at both times; on the eve its twin is
empty. Its far side (201: 221 AFTER, 241 the eve) is in the south wall of the found room, a room of Ajar's west of
the closet (own_map: FOUND_ROOM), at both times: on the eve the lever of the cause CAUSE in its north wall; AFTER
the gate (sector tag GATE_TAG, shut until the cause is 1) in its north wall, and the secret way out behind it (here
an alcove). hinge.zs: the door refuses every frame but its own two ("a found door goes where it was found") and
says FOUND's two lines (ten years).

The flip lab (2026-12-06; PLAN.md "The flip lab (built 2026-12-06)"): the Flip door, a wide door with two far sides
(hinge.zs, Flip*). It is hinge door FLIP_N (6): args[1] HINGE, args[0] its first side's line id, no doorway of its own,
leaning on the eve in Ajar's room (FLIP_AT) from the start. Its two far sides, 128 wide and 128 high, cut at both
times (FLIP_SIDES):
  first, ORANGE (306: 326 AFTER, 346 the eve)  the middle hall's north wall (room 0, door 1's own room; line 929 of
                                               MAP27, from 32 along: x -224..-96, y 1216), grey panels, dim
  second, TEAL (307: 327 AFTER, 347 the eve)   the green stone hall of the north-west wing (sector 38; line 796, the
                                               hall's east wall, x -992, from 96 along: y 1568..1440), bright
and a frame of Ajar's, 128 wide (FLIP_FRAME 106: 126 AFTER, 146 the eve), in the same wall as the ORANGE side (line
929 from 352 along: x 96..224), so that the Flip can hang in a doorway of the very room it opens onto.

The gate lab (2026-12-07; PLAN.md "The gate lab (built 2026-12-07)"; gate() below, hinge.zs's gate, gatetest.zs
MODE 17..25): south of Monster Condo, at both times, a hall with a row of three frames flush (384) in its north wall,
a spare frame in its west wall, a way in 80 wide from Ajar's room, and an east wall that AFTER can be burst into a
pocket; north-west of it a gatehouse 512 by 512 under the sky, with the three far sides of the gate's three leaves
(hinge doors 8, 9, 10: left, middle, right) side by side in its south wall. The leaves lean in Ajar's room on the eve.
"""
import math

import ajarmap
import classic as C
from ajarthen import Times, THEN, BEFORE
from udmf import Map

SHIFT = 5120                     # AFTER is MAP27 + (SHIFT, 0), the eve MAP27 + (2 SHIFT, 0); NOW (x 0) is empty
AFTER_N, EVE_N = 1, 2            # the pieces' numbers: AFTER's tags 10000 +, the eve's 20000 +
HINGE = 13                       # AjarDoor args[1] of a hinge door (ajar.zs AjarDoor.HINGE)
THEN_ID = 20
FRAME0, FAR0 = 110, 300          # hinge door n: frame 110 + n, far side 300 + n (NOW's numbering: + 20 AFTER, + 40 the eve)
DEEP = 32                        # a hinge doorway's depth, face to face
DOORS = {1: dict(sector=114, frame=82, far=83, tex="BIGDOOR7"),
         2: dict(sector=87, frame=306, far=307, tex="BIGDOOR1"),
         3: dict(sector=24, frame=615, far=614, tex="BIGDOOR7"),
         4: dict(sector=27, frame=626, far=751, tex="BIGDOOR7")}
ARCHES = (82, 18)                # Hell's marble doors: bare arches on the eve
AFTER_TAG = 900                  # AFTER's hinge door sectors get the tag 10000 + 900 + n as well (hinge.zs: a far face's
                                 # Door_Raise of the doorway it leads through)
TELEPORTS = (537, 752, 753, 754, 755, 827, 932)     # the house's teleporter lines (Doom types 97, 39): nothing on the eve
FOUND_FRAME = 104                # the found door's frame: 124 AFTER, 144 on the eve
FOUND_CUT = (881, 32)            # closet 129's west wall (x -2144, y -960..-1088 of MAP27), from 32 along: 64 wide
FOUND_COLOUR = ajarmap.RED       # the found door: Ajar's RED, its far side 201 (221 AFTER, 241 on the eve)
FOUND_ROOM = (-2464, -1312, -2272, -1120)    # the found room (MAP27's numbers), west of the closet, floor -48
                                             # (its west edge at AFTER's x 2656: past the half shift, so THEN's)
FOUND_FLOOR = -48
CAUSE, GATE_TAG = 950, 950       # the found room's cause (its tid: on the eve, its lever in the room's north wall) and
                                 # the gate's sector tag AFTER (own map: no piece's tag base)
SEAM = ((-320, -2176), (-448, -2176))        # MAP27's line 100, the start hall's south wall (its two ends, id's coordinates)
GREEN_FAR = (99, 32)             # line 99 (the start hall's west wall, x -960, y -1792..-1600), from 32 along: 128 wide
FLIP_N = 6                       # the Flip door: hinge door 6 (hinge.zs FLIP); its sides' ids FAR0 + 6 and FAR0 + 7
FLIP_SIDES = {1: (929, 32, FAR0 + 6), 2: (796, 96, FAR0 + 7)}     # side: (line, from along, NOW's line id)
FLIP_FRAME = (929, 352, 106)     # the 128 frame beside the ORANGE side (126 AFTER, 146 the eve)
FLIP_AT = (-410, -2350, 0)       # where it leans on the eve (Ajar's room, NOW's numbers before the shift), facing east
FLIP_TRIM = {1: ("AJFTO", "AJFTO"), 2: ("AJFTT", "AJFTT")}       # the far sides' surrounds (gfx_hinge.make_flip)

# Things: Doom's monsters (classic.NAMES) and pickups go at both times, the keys on the eve; on the eve Hell's dressing
# and the corpses too, and the candles and torches become lamps (2028).
PICKUPS = {2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2010, 2011, 2012, 2013, 2014, 2015, 2018, 2019, 2022,
           2023, 2024, 2025, 2026, 2045, 2046, 2047, 2048, 2049, 8, 17, 82, 83}
KEYS = {5, 6, 13, 38, 39, 40}
HELL = {10, 12, 15, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 41, 42, 49, 50, 51, 52, 53, 59, 60, 61, 62, 63,
        70, 73, 74, 75, 76, 77, 78, 79}
CANDLES = {34, 35, 44, 45, 46, 55, 56, 57}
LAMP = 2028
EVE_LIGHT = 64                   # the eve's light: id's + this, at most 240


def right(a, b):
    """The unit normal on the right of a -> b: a line's front side."""
    n = math.hypot(b[0] - a[0], b[1] - a[1])
    return ((b[1] - a[1]) / n, -(b[0] - a[0]) / n)


def own_side(p, line, front=True):
    """The line's side as one of its own (id's maps share some)."""
    l = p.lines[line]
    k = "sidefront" if front else "sideback"
    if sum(1 for o in p.lines if o is not None and l[k] in (o.get("sidefront"), o.get("sideback"))) > 1:
        p.sides.append(dict(p.sides[l[k]]))
        l[k] = len(p.sides) - 1
    return p.sides[l[k]]


def note(p, line, special, args, line_id):
    """An AjarDoomNote thing: the special the line gets back once Line_SetPortal has made its portal at load (hinge.zs:
    args[0] the line's index, set by classic.records; args[1] the special, args[2..4] its arguments 1 to 3)."""
    a, b = p.verts[p.lines[line]["v1"]], p.verts[p.lines[line]["v2"]]
    p.things.append(dict(x=float((a[0] + b[0]) / 2), y=float((a[1] + b[1]) / 2), type=C.NOTE_T, id=line_id, arg0=line,
                         arg1=special, arg2=args[1], arg3=args[2], arg4=args[3],
                         skill1=True, skill2=True, skill3=True, skill4=True, skill5=True, single=True, coop=True, dm=True))


def open_height(p, sec):
    """Where Doom opens a door: the lowest ceiling beside it, less 4."""
    near = set()
    for l in p.lines:
        if l is None or "sideback" not in l:
            continue
        a, b = p.sides[l["sidefront"]]["sector"], p.sides[l["sideback"]]["sector"]
        if sec in (a, b):
            near.add(b if a == sec else a)
    return min(p.sectors[s]["heightceiling"] for s in near) - 4


def deepen(p, n, d):
    """Door n's far face moved into its own room, so that the doorway is DEEP from face to face."""
    l = p.lines[d["far"]]
    a, b = p.verts[l["v1"]], p.verts[l["v2"]]
    f = p.lines[d["frame"]]
    fa = p.verts[f["v1"]]
    nx, ny = right(a, b)                       # into its own room
    now = abs((a[0] - fa[0]) * nx + (a[1] - fa[1]) * ny)
    k = DEEP - now
    assert 0 <= k <= 24, f"door {n}: {now} deep"
    for v in (l["v1"], l["v2"]):
        x, y = p.verts[v]
        p.verts[v] = (x + nx * k, y + ny * k)
    p.notes.append(f"door {n}: its far face (line {d['far']}) moved {k:g} into its own room ({now:g} -> {DEEP} deep)")
    return k


def frame_thing(p, n, d, fid):
    """The AjarFrame of door n's doorway: 8 in front of its frame face, in the other room."""
    l = p.lines[d["frame"]]
    a, b = p.verts[l["v1"]], p.verts[l["v2"]]
    nx, ny = right(a, b)
    p.things.append(dict(x=float((a[0] + b[0]) / 2 + nx * 8), y=float((a[1] + b[1]) / 2 + ny * 8), type=ajarmap.FRAME_T,
                         id=fid, arg0=fid, arg4=9, skill1=True, skill2=True, skill3=True, skill4=True, skill5=True,
                         single=True, coop=True, dm=True))       # args[4] NO_TENYEAR (then.zs): not the ten-year door's


def hinge_faces(p, eve, doors=None):
    """Each hinge doorway: deeper, its two faces portal lines (Line_SetPortal at load, then their own special back:
    note()), a frame at it; on the eve its door sector open and its faces Ajar's. `doors`: another level's hinge doors
    (MAP27's, tools/map_vacant.py), DOORS's form."""
    k = (EVE_N if eve else AFTER_N)
    for n, d in (doors or DOORS).items():
        deepen(p, n, d)
        fid, xid = FRAME0 + n + THEN_ID * (BEFORE if eve else THEN), FAR0 + n + THEN_ID * (BEFORE if eve else THEN)
        top = own_side(p, d["frame"])["texturetop"]
        assert top == d["tex"], f"door {n}: its face is {top}, not {d['tex']}"
        for line, lid, target, frame in ((d["frame"], fid, xid, True), (d["far"], xid, fid, False)):
            l = p.lines[line]
            special = l.get("special", 0)
            args = [l.get(f"arg{i}", 0) for i in range(5)]
            if eve:
                special, args = (130, [lid, 0, 0, 0, 0]) if frame else (0, [0] * 5)
                for f in C.Piece.ACTIVATION + ("monsteractivate", "blockmonsters", "playerpush", "monsterpush"):
                    l.pop(f, None)
                if frame:
                    l.update(playeruse=True, repeatspecial=True)
                    # AJFRAME (64 by 96) over the whole mouth (classic.zs's MAP26 frames do the same: ajarmap.recess(fit=))
                    sd = own_side(p, line)
                    sd.update(scalex_mid=0.5, scaley_mid=round(96 / (open_height(p, d["sector"]) - p.sectors[d["sector"]]["heightfloor"]), 6))
            note(p, line, special, args, lid)
            for i in range(5):
                l.pop(f"arg{i}", None)
            l.update(id=lid, special=156, arg0=target, arg1=lid, arg2=1, arg3=1)
        frame_thing(p, n, d, fid)
        s = p.sectors[d["sector"]]
        if eve:
            s["heightceiling"] = open_height(p, d["sector"])
        else:
            tag = k * C.TAG_BASE + AFTER_TAG + n
            if "id" in s:
                s["moreids"] = str(tag)
            else:
                s["id"] = tag


def arches(p, more=ARCHES, doors=None):
    """The eve: Hell's marble doors, and every door that asks for a key, bare arches. `more`, `doors`: another level's
    arches and hinge doors (MAP27's)."""
    doors = doors or DOORS
    secs = set(more)
    for l in p.lines:
        if l is not None and l.get("special") == 13 and "sideback" in l:
            secs.add(p.sides[l["sideback"]]["sector"])
    for i, l in enumerate(p.lines):
        if l is None or "sideback" not in l:
            continue
        a, b = p.sides[l["sidefront"]]["sector"], p.sides[l["sideback"]]["sector"]
        if (a in secs or b in secs) and l.get("special") and l.get("special") != 156:
            p.set_line(i, None)
    for s in sorted(secs):
        if s in (d["sector"] for d in doors.values()):
            continue
        p.sectors[s]["heightceiling"] = open_height(p, s)
        p.notes.append(f"sector {s}: a bare arch on the eve")


def things(p, eve):
    for i, t in enumerate(p.things):
        if t is None:
            continue
        ty = t["type"]
        if ty in C.MONSTER_TYPES or ty in PICKUPS or (eve and (ty in KEYS or ty in HELL)):
            p.things[i] = None
        elif eve and ty in CANDLES:
            t["type"] = LAMP


def house(wadf, xl, eve):
    k = EVE_N if eve else AFTER_N
    dx = SHIFT * (2 if eve else 1)
    p = C.Piece(wadf, xl, "MAP27", k, dx, 0)
    things(p, eve)
    hinge_faces(p, eve)
    if eve:
        arches(p)
        for i in TELEPORTS:                    # Hell's: on the eve they do nothing
            p.set_line(i, None)
        for s in p.sectors:
            s["lightlevel"] = min(240, s["lightlevel"] + EVE_LIGHT)
    fid = FOUND_FRAME + THEN_ID * (BEFORE if eve else THEN)
    p.cut(*FOUND_CUT, fid, fid - THEN_ID if eve else fid + THEN_ID)
    p.seam(100, *((x + dx, y) for x, y in SEAM))
    line, at = GREEN_FAR
    gid = ajarmap.far_id(ajarmap.GREEN) + THEN_ID * (BEFORE if eve else THEN)
    p.cut(line, at, gid, gid - THEN_ID if eve else gid + THEN_ID, far_colour=ajarmap.GREEN, width=128)
    flip(p, eve)
    return p


def flip(p, eve):
    """The flip lab: the Flip's two far sides and the 128 frame beside the first (the frame first: a cut keeps the
    wall's index on the piece before the mouth, so the farther cut along line 929 goes first)."""
    t = BEFORE if eve else THEN
    line, at, fid = FLIP_FRAME
    p.cut(line, at, fid + THEN_ID * t, fid + THEN_ID * (THEN if eve else BEFORE), width=128, height=128, fit=True)
    for side, (line, at, xid) in FLIP_SIDES.items():
        lid = xid + THEN_ID * t
        p.cut(line, at, lid, lid - THEN_ID if eve else lid + THEN_ID, far_colour=ajarmap.ORANGE if side == 1 else ajarmap.TEAL,
              width=128, height=128, fit=True, trim=FLIP_TRIM[side])


def own_map():
    """Ajar's room at both times, south of the start hall: its throat's north edge is the seam."""
    m = Map()
    t = Times(m, off=(SHIFT, 0), at=(0, 0), before=True, old=True)
    for n in DOORS:
        t.used(FRAME0 + n, f"hinge door {n}'s doorway"); t.used(FRAME0 + n + THEN_ID, f"hinge door {n}'s doorway AFTER")
        t.used(FRAME0 + n + 2 * THEN_ID, f"hinge door {n}'s doorway on the eve")
    both = (THEN, BEFORE)
    a, b = SEAM
    t.room((b[0], -2192, a[0], a[1]), ceil=128, only=both, light=200)          # the throat
    t.room((-448, -2448, -176, -2192), ceil=160, only=both, light=200, then=dict(light=160))
    t.frame((-368, -2448), (-432, -2448), (0, -1), 101, only=both)
    t.frame((-208, -2448), (-336, -2448), (0, -1), 102, only=both, fit=True, height=128)
    t.frame((-176, -2288), (-176, -2352), (1, 0), 103, only=BEFORE)          # on the eve alone: a frame with no twin
    t.ten_year(-416, -2240, 0, when=BEFORE)
    found_room(m, t)
    t.before.thing(-304, -2288, 1, angle=90)                                    # the start, facing the house
    x, y = t.before.P((-224, -2240))
    ajarmap.door(m, ajarmap.GREEN, x, y, angle=180)
    t.used(FLIP_FRAME[2], "the flip lab's 128 frame"); t.used(FLIP_FRAME[2] + THEN_ID, "the flip lab's 128 frame AFTER")
    t.used(FLIP_FRAME[2] + 2 * THEN_ID, "the flip lab's 128 frame on the eve")
    for side, (_, _, xid) in FLIP_SIDES.items():
        for k in range(3):
            t.used(xid + k * THEN_ID, f"the Flip's far side {side}")
    x, y = t.before.P(FLIP_AT[:2])
    m.thing(x, y, ajarmap.DOOR_T, angle=FLIP_AT[2], args=(FLIP_SIDES[1][2], HINGE, 0, 0, 0))     # the Flip, leaning
    gate(m, t)
    return m


# --- the gate lab (2026-12-07; PLAN.md "The gate lab (built 2026-12-07)"; hinge.zs Gate*) ---------------------------
# MAP27's second version's gate of three Doom leaves, on the lab. All in NOW's numbers (t.then / t.before place them at
# both times; nothing NOW), south of Ajar's room and well clear of Monster Condo (its south edge y -2496):
#   the way in   Ajar's room's east wall, y -2448..-2368 (80 wide): corridor C1 (-176..448, -2448..-2368) east, C2
#                (368..448, -3088..-2448) south into the hall's north wall at its east end; a bend, so that a player in
#                C1 is out of sight of the hall
#   the hall     (-320..448, -3600..-3088), ceiling 192: in its north wall the row, frames 107, 108, 109 (127..129 AFTER,
#                147..149 the eve), 128 wide each, flush, x -128..256 (frame k: -256 + 128 k ..), 128 high, their recesses
#                (to y -3072) and stubs (160 deep, to -2912) touching; in its west wall the spare frame 116 (136 AFTER,
#                156 the eve), y -3408..-3280; its east wall (x 448) the burst wall: AFTER a hole sector (448..480,
#                -3392..-3296, tag HOLE_TAG, 96 wide, shut: ceiling at the floor) and the pocket behind it (480..736,
#                -3472..-3216); on the eve that wall is plain
#   the gatehouse (-1664..-1152, -3200..-2688), 512 by 512 under the sky, Doom's dress (ROCKRED1, SP_HOT1, RROCK09, a
#                LAVA1 stripe on the floor, no damage, two tall red torches): in its south wall the leaves' far sides, left,
#                middle, right west to east, x -1600..-1216, lines at y -3216 (308, 309, 310: 328..330 AFTER, 348..350 the
#                eve), so that in order leaf k in frame k carries (x, y) by (-1472, -144): one window
#   the leaves   hinge doors 8 (left), 9 (middle), 10 (right): args (FAR0 + n, HINGE); id's BIGDOOR5 by name, three
#                across, with Ajar's iron arch and straps over the three (tools/gfx_hinge.py make_gate); leaning apart on
#                the eve: the left in the hall's south-west, the middle in its south-east, the right in C2
GATE_LEAVES = {8: (-1600, (-192, -3584), 90), 9: (-1472, (320, -3584), 90), 10: (-1344, (440, -2760), 180)}
#                n: (its far side's west end x, where it leans, facing)
ROW_FRAMES = {107: -128, 108: 0, 109: 128}      # frame id: its west end x (the hall's north wall, y -3088)
SPARE_FRAME = 116
HALL = (-320, -3600, 448, -3088)
GATEHOUSE = (-1664, -3200, -1152, -2688)
HOLE = (448, -3392, 480, -3296)                  # AFTER only (hinge.zs GateHole)
POCKET = (480, -3472, 736, -3216)
HOLE_TAG = 952
GATE_HIGH, GATE_STUB = 128, 160                 # a spider mastermind (100 high, radius 128) fits, and stands behind a line
GATE_TRIM = ("SUPPORT3", "FLAT23")              # the far sides' surround (id's, by name)


def gate(m, t):
    both = (THEN, BEFORE)
    for n in GATE_LEAVES:                       # (the frames: t.frame says so itself)
        for k in (THEN, BEFORE):
            t.used(FAR0 + n + k * THEN_ID, f"the gate's leaf {n}'s far side")
    # the way in, the hall, the row, the spare frame
    t.room((-176, -2448, 448, -2368), ceil=128, only=both, light=200)
    t.room((368, -3088, 448, -2448), ceil=128, only=both, light=200)
    x1, y1, x2, y2 = HALL
    t.room(HALL, ceil=192, only=both, light=208, then=dict(light=150))
    for fid, x in ROW_FRAMES.items():
        t.frame((x, y2), (x + 128, y2), (0, 1), fid, only=both, fit=True, height=GATE_HIGH, stub=GATE_STUB)
    t.frame((x1, -3280), (x1, -3408), (-1, 0), SPARE_FRAME, only=both, fit=True, height=GATE_HIGH, stub=GATE_STUB)
    # AFTER: the burst wall's hole (shut) and the pocket behind it
    t.then.room(HOLE, floor=0, ceil=0, light=150, id=HOLE_TAG)
    t.then.room(POCKET, ceil=144, light=112)
    for x in (HOLE[0], HOLE[2]):                # whole, its two faces' uppers hang from the ceiling as the walls beside them
        t.then.line((x, HOLE[1]), (x, HOLE[3]), dontpegtop=True)
    # the gatehouse, at both times
    gx1, gy1, gx2, gy2 = GATEHOUSE
    look = dict(wall="ROCKRED1", ftex="RROCK09", ctex="F_SKY1", light=192)
    a1, a2, b1, b2 = (gx1, -3100), (gx1, -3036), (gx2, -2844), (gx2, -2780)
    t.sector([(gx1, gy1), a1, b1, (gx2, gy1)], only=both, ceil=256, **look)
    t.sector([a1, a2, b2, b1], only=both, ceil=256, **dict(look, ftex="LAVA1"))
    t.sector([a2, (gx1, gy2), (gx2, gy2), b2], only=both, ceil=256, **look)
    t.line((gx1, gy2), (gx2, gy2), only=both, mid="SP_HOT1")
    for c in (t.then, t.before):
        for n, (x, _, _) in GATE_LEAVES.items():
            lid = FAR0 + n + THEN_ID * c.when
            other = FAR0 + n + THEN_ID * (BEFORE if c.when == THEN else THEN)
            ajarmap.recess(m, c.P((x, gy1)), c.P((x + 128, gy1)), (0, -1), 0, lid, other, far_colour=1, trim=GATE_TRIM,
                           height=GATE_HIGH, stub=GATE_STUB, fit=True)
        for x in (gx1 + 32, gx2 - 32):
            c.thing(x, gy2 - 32, 46)                                         # tall red torches (id's)
    # the leaves, leaning apart on the eve
    for n, (_, (x, y), ang) in GATE_LEAVES.items():
        px, py = t.before.P((x, y))
        m.thing(px, py, ajarmap.DOOR_T, angle=ang, args=(FAR0 + n, HINGE, 0, 0, 0))


def found_room(m, t, secret=None, before_look=None, room=FOUND_ROOM, floor=FOUND_FLOOR):
    """The found door's room, west of closet 129 (MAP27's numbers; t.then and t.before place them): its far side in the
    south wall at both times; on the eve the cause's lever in the north wall; AFTER the gate in the north wall (shut
    until the cause is 1) and an alcove behind it, standing for the secret way out. `secret` (MAP27, tools/map_vacant.py):
    instead of the alcove, secret(m, t, (x1, y, x2)): the way out behind the gate, from y between x1 and x2 northward.
    `before_look` (MAP27, tools/look27.py): the room's wall, ftex, ctex on the eve; its walls laid from the floor up.
    `room`, `floor` (MAP27 on Refueling Base: its own place and floor): the room's box and floor, else the lab's."""
    both = (THEN, BEFORE)
    x0, y0, x1, y1 = room
    z = floor
    t.room(room, floor=z, ceil=z + 128, only=both, light=176, before=dict(light=208, **(before_look or {})))
    if before_look:                            # (128 high: the 256 wall from the floor up; the far side, the lever kept)
        for a, b in (((x0, y0), (x0, y1)), ((x1, y0), (x1, y1)), ((x0, y0), (x0 + 64, y0)), ((x0 + 128, y0), (x1, y0)),
                     ((x0, y1), (x0 + 16, y1)), ((x0 + 80, y1), (x1, y1))):
            t.before.line(a, b, dontpegbottom=True)
    # the found door's far side (RED's), 64 wide in the south wall, at both times (as Times.far, the two copies only)
    a, b = (x0 + 128, y0), (x0 + 64, y0)
    for c, o in ((t.then, t.before), (t.before, t.then)):
        t.used(c.far_line(FOUND_COLOUR), "the found door's far side")
        ajarmap.recess(m, c.P(a), c.P(b), (0, -1), z, c.far_line(FOUND_COLOUR), o.far_line(FOUND_COLOUR), far_colour=FOUND_COLOUR)
    # the lever, in the north wall's west half: live on the eve, where it was AFTER (dead)
    la, lb = (x0 + 16, y1), (x0 + 80, y1)
    t.cut(la, lb, only=both)
    t.before.line(la, lb, special=130, args=(CAUSE,), playeruse=True, repeatspecial=True, mid="AJTHL1", exact=True,
                  dontpegbottom=True)
    t.then.line(la, lb, mid="AJTHD2", exact=True, dontpegbottom=True)
    t.cause(x0 + 96, y1 - 32, CAUSE, 2, tag=GATE_TAG, when=BEFORE)
    # AFTER: the gate (16 deep, 64 wide) in the north wall's east half and the alcove behind it
    g = (x1 - 96, y1, x1 - 32, y1 + 16)
    t.then.room(g, floor=z, ceil=z, light=160, wall="AJBOLT", ftex="AJTRIMF", ctex="AJTRIMF", id=GATE_TAG,
                raw={"user_ceils": 1, "user_c0": z, "user_c1": z + 96, "user_hold": 1})
    if secret:
        secret(m, t, (x1 - 96, y1 + 16, x1 - 32))
    else:
        t.then.room((x1 - 128, y1 + 16, x1, y1 + 144), floor=z, ceil=z + 128, light=255)


def level(wadf, xl):
    pieces = [house(wadf, xl, False), house(wadf, xl, True)]
    p = pieces[1]
    # the hinge doors: 1 to 4 hung in their own doorways on the eve from the first tic
    for n, d in DOORS.items():
        l = p.lines[d["frame"]]
        a, b = p.verts[l["v1"]], p.verts[l["v2"]]
        nx, ny = right(a, b)
        x, y = (a[0] + b[0]) / 2 + nx * 24, (a[1] + b[1]) / 2 + ny * 24
        p.things.append(dict(
            x=float(x), y=float(y), type=ajarmap.DOOR_T, arg0=FAR0 + n, arg1=HINGE, arg2=FRAME0 + n + THEN_ID * BEFORE,
            skill1=True, skill2=True, skill3=True, skill4=True, skill5=True, single=True, coop=True, dm=True))
    # the found door: RED, hung AFTER in frame 124 from the first tic (closet 129, its middle 24 into the closet)
    l = pieces[0].lines[FOUND_CUT[0]]
    a = pieces[0].verts[l["v1"]]
    pieces[0].things.append(dict(
        x=float(a[0] + 24), y=float(a[1] + FOUND_CUT[1] + 32), type=ajarmap.DOOR_T, arg0=ajarmap.far_id(FOUND_COLOUR),
        arg1=FOUND_COLOUR, arg2=FOUND_FRAME + THEN_ID * THEN,
        skill1=True, skill2=True, skill3=True, skill4=True, skill5=True, single=True, coop=True, dm=True))
    own = own_map()
    C.music_by_place(pieces, own)
    return pieces, own


# --- numbers for MAP27's design (point 8; classic.py numbers MAP27) ------------------------------------------------
def more_numbers(p):
    """Monster Condo's doors, switches and lifts, teleporters, walk-over lines, secrets, the rooms as a graph."""
    d = p.doom
    xl_lines = p.lines
    sec = p.sectors

    def sd(l, k):
        s = l.get("sidefront" if k == 0 else "sideback")
        return None if s is None else p.sides[s]["sector"]

    def length(l):
        a, b = p.verts[l["v1"]], p.verts[l["v2"]]
        return math.hypot(b[0] - a[0], b[1] - a[1])

    names = {v: k for k, v in C.SPECIALS.items()}
    adj = {}
    for i, l in enumerate(xl_lines):
        if l is None or "sideback" not in l:
            continue
        a, b = sd(l, 0), sd(l, 1)
        if a != b:
            adj.setdefault(a, set()).add(b)
            adj.setdefault(b, set()).add(a)
    doors = sorted(s for s in range(len(sec)) if sec[s]["heightceiling"] == sec[s]["heightfloor"]
                   and any(xl_lines[i] is not None and xl_lines[i].get("special") in (10, 11, 12, 13, 249)
                           and sd(xl_lines[i], 1) == s for i in range(len(xl_lines))))
    print(f"  doors (a sector shut at the start whose face has a door special): {len(doors)}")
    for s in doors:
        faces = [i for i, l in enumerate(xl_lines) if l is not None and "sideback" in l and s in (sd(l, 0), sd(l, 1))
                 and length(l) >= 32 and (p.sides[l["sidefront"]].get("texturetop") or "").startswith(("BIG", "MARB", "SPC", "DOOR", "PANEL", "PIPE", "SW", "WOOD", "TEK", "EXIT"))]
        rooms = sorted(adj.get(s, ()))
        op = open_height(p, s)
        print(f"    sector {s}: rooms {rooms}, floor {sec[s]['heightfloor']}, opens to {op} ({op - sec[s]['heightfloor']} high)")
        for i in faces:
            l = xl_lines[i]
            room = sd(l, 0) if sd(l, 1) == s else sd(l, 1)
            sp = l.get("special", 0)
            lock = l.get("arg3", 0) if sp == 13 else 0
            other = [j for j in faces if j != i]
            depth = ""
            if other:
                a, b = p.verts[l["v1"]], p.verts[l["v2"]]
                o = xl_lines[other[0]]
                oa = p.verts[o["v1"]]
                nx, ny = right(a, b)
                depth = f", {abs((oa[0] - a[0]) * nx + (oa[1] - a[1]) * ny):g} to the other face"
            print(f"      face line {i}: {length(l):g} wide, {p.sides[l['sidefront']].get('texturetop')}, "
                  f"{names.get(sp, sp) if sp else 'no special'}{' lock ' + str(lock) if lock else ''}, toward room {room}{depth}")
    print("  switches, lifts and walk-over lines (special, tag, what the tag moves):")
    for i, l in enumerate(d["lines"]):
        if not l["special"]:
            continue
        tr = xl_lines[i].get("special")
        on = [k for k in ("playeruse", "playercross", "impact", "monstercross") if xl_lines[i].get(k)]
        if l["tag"] or "playercross" in on:
            moved = [s for s, x in enumerate(d["sectors"]) if x["tag"] == l["tag"]] if l["tag"] else []
            print(f"    line {i}: Doom type {l['special']} ({names.get(tr, tr)}), {'/'.join(on) or 'no activation'}, "
                  f"tag {l['tag']} -> sectors {moved}")
    secrets = [s for s, x in enumerate(d["sectors"]) if x["special"] == 9]
    print(f"  secrets (sector type 9): {secrets}")
    print("  the rooms as a graph (sectors joined by a two-sided line; doors in brackets):")
    for s in sorted(adj):
        if s in doors:
            continue
        print(f"    {s}: " + ", ".join(f"[{t}]" if t in doors else str(t) for t in sorted(adj[s])))
    print("  walls with void behind that take a frame (64 / 128 wide), by room:")
    for width in (64, 128):
        by = {}
        for i, a, b, ln, s, ok in C.frame_walls(p, 0, 0, 1e9, width):
            by.setdefault(s, []).append(f"line {i} ({ln:g} long, {len(ok)} places)")
        print(f"    {width} wide: {sum(len(v) for v in by.values())} walls in {len(by)} rooms")
        for s in sorted(by):
            print(f"      room {s}: " + "; ".join(by[s]))
