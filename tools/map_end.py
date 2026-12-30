"""The end room lab (map END, "Ajar: the end room lab"): MAP=END ./run.sh

MAP34's room "One door, three latches, twelve seconds" (PLAN.md, "MAP34: the rig and the end, as to be built", "The end,
as to be built (map END ...)"; as built: "The end room lab (built 2026-12-09)"). No goes, one time, the fist only. The
slow hall of the lab SLOW (src/zscript/slow.zs: monsters and missiles in it run one tic in four), a Cyberdemon caged at
its west end, a Revenant caged behind a screen in the middle of its north side; the way out is a steel door D that
opens when its three latches are blown at one time (src/zscript/end.zs; a latch is spec.zs's blast plate made
general: AjarBlast with user_kinds and user_time). The tests: src/zscript/endtest.zs (MAP=END MODE=n tools/smoke.sh).

end_room(m, o) makes the room with its south-west corner at o (MAP34's generator calls it); the lab puts a start that
drops into the hall at its south-west and, behind D, a short passage to the exit. Room coordinates (o = (0, 0)):

  the hall    x 0..1280, y 0..512, ceiling 256, all of it the zone (tag ZONE, factor 4), tinted cool blue.
  the cyber   cage x -368..-272, y 208..304 (the zone): AjarEndCyber (Doom's Cyberdemon that fires
              on time, speed 0) at (-320, 256) facing east; between it and the hall its screen: a slot 64 wide (y
              208..272) through 272 of wall (x -272..0), barred at the hall. It sees a fan of the hall: RED's spot, A's
              spot, the lane's south part, not the fetch spot in the lane nor the passage's mouth (asserted).
  the rev     cage x 592..688, y 576..800 (the zone), the Revenant (AjarEndRevenant: Doom's, speed 0) at (640, 704)
              facing south; between it and the hall the screen: a slot 48 wide (x 616..664) through 64 of wall
              (y 512..576), barred at the hall. It sees one lane of the hall, a strip about x 552..728 (asserted).
  D           a steel door 128 wide in the south wall, x 1056..1184 (an arch 16 deep, the door 16 deep behind it);
              three lamps over it, one per latch, lettered A, B, C from left to right as seen from the hall (A the
              east one). It opens when all three latches are blown at once, and stays open. Used while shut it says
              so (AjarEndDoor).
  RED         its frame in the east wall, y 64..128 (out east); RED leans by the south wall at (896, 24). Its far side
              is in the sealed room's west wall, facing latch C across it.
  latch A     in the east wall, y 208..304, straight down the hall from the Cyberdemon: rockets blow it.
  the glass   a window in the east wall, y 336..432 (sill 32, head 128): through it the sealed room and latch C.
  the sealed  room S, x 1376..1632, y 320..528, not in the zone, no way in (bars in RED's far side's mouth: shots
  room        pass, nobody walks in). Latch C in its east wall, facing RED's far side (rockets blow it).
  the passage off the hall's north-east corner (in the zone): north (x 1088..1280, y 512..736), a turn east into a
              second leg (x 1280..1472, y 544..928), a turn north to its end: latch B in its north wall (rockets and
              revenant missiles blow it). No straight line from either cage reaches it (asserted).
  megasphere  at (48, 48), where the room is come into (out of both monsters' sight: asserted).

A latch: a plate 96 wide in a framed alcove (floor 16, head 104) with its lamp over it: a plain round lamp with the
latch's letter on it (no clock face: in this game a clock means a time door), red while it holds, green while it is
blown (let go), amber in its last three seconds; blown, its plate springs up and shows the dark slot behind; it sets
itself again LATCH_TIME tics after its last blast. Its letter is painted large on the wall by it (A over its lamp, C
beside the glass, B beside its latch and once more by the passage's mouth with an arrow into it).
"""
import math

import ajarmap
import ajartime
from ajarmap import RED
from udmf import Map, rect

ZONE_COLOR = 0xB4C8FF           # the zone's tint (as SLOW)
SEALED_COLOR = 0xE8DCC8         # the sealed room: warm, out of the zone
LATCH_TIME = 12 * 35            # tics a latch stays blown after its last blast: twelve seconds (PLAN.md, "The end room
                                # lab": with the Cyberdemon firing on time MODE 4's longest span of ten was 5.1 s, 7.8 s
                                # from the blast of the rocket he drew; 1.5 to 2 times that, not under 12)
SLOW_T = 20430                  # AjarSlow (slow.zs): the zone (args tag, factor)
BLAST_T = 20422                 # AjarBlast (spec.zs): a latch is one with user_kinds and user_time
DOOR_T = 20460                  # AjarEndDoor (end.zs)
LAMP_T = 20461                  # AjarBlastLamp (spec.zs)
REV_T = 20462                   # AjarEndRevenant (end.zs)
MARK_T = 20463                  # AjarEndMark (end.zs): a latch's letter painted on a wall (args 0..2), an arrow (3)
CYBER_ED = 20464                # AjarEndCyber (end.zs): Doom's Cyberdemon that fires on time, speed 0
MEGA_ED = 83
KIND_ROCKET, KIND_TRACER = 1, 2  # AjarBlast.KIND_*

# --- the room, in its own coordinates --------------------------------------------------------------------------------
HALL = (0, 0, 1280, 512)
HALL_CEIL = 256
CYBER_CAGE = (-368, 208, -272, 304)    # 96 square: with speed 0 it stands at its home, the one place
CYBER_HOME = (-320, 256)
CYBER_SLOT = (-272, 208, 0, 272)        # its screen: the slot from its cage to the hall (barred at x 0)
FETCH_ROW = 360                         # the fetch (endtest.zs MODE 4): he holds on a missile's line at x 592..688 of
FETCH_X = (568, 712)                    # this row and steps 72 aside; then the long way round, west towards
FETCH_WEST = (300, 250)                 # this, its first FETCH_STEPS out of the Cyberdemon's sight (asserted)
FETCH_STEPS = 112
REV_SLOT = (616, 512, 664, 576)          # the screen's slot (barred at y 512)
REV_CAGE = (592, 576, 688, 800)
REV_HOME = (640, 704)
LANE = (552, 0, 728, 512)               # what the Revenant sees of the hall lies in this strip (asserted)
DOOR_X = (1056, 1184)                   # D in the south wall
DOOR_H = 128
DOOR_TEX = "BIGDOOR2"
RED_MOUTH = ((1280, 64), (1280, 128))   # the frame (out east)
RED_LEAN = (896, 24)
RED_SPOT = (1240, 96)                   # where the player stands to draw a rocket into RED
A_Y = (208, 304)                        # latch A on the east wall
A_SPOT = (1240, 256)                    # where the player stands to draw a rocket onto A
WINDOW = (1280, 336, 1376, 432)         # the glass's tunnel (its pane on the hall's wall, x 1280)
SEALED = (1376, 320, 1632, 528)
RED_FAR = ((1376, 448), (1376, 512))    # RED's far side in S's west wall (out west: what comes out flies east)
P1 = (1088, 512, 1280, 736)             # the passage: north from the hall's NE corner,
P2 = (1280, 544, 1472, 928)             # then east, then north to latch B
B_X = (1328, 1424)                      # latch B in P2's north wall (y 928)
MEGA = (48, 48)
WAY_IN = ((0, 0), (96, 0))              # where the room is come into (the lab: a drop from the south)
ALCOVE, PLATE = 8, 8                    # a latch's alcove and plate, deep
LATCH_SILL, LATCH_HEAD = 16, 104
EYE_CYBER, EYE_REV = 82.5, 42.0         # eyes over the floor (the engine's: 3/4 of the height)
ROCKET_R = 11


def latch_c_y():
    """Latch C's middle on S's east wall: where a rocket fired at somebody standing before the hung RED comes out of
    its far side and lands (the frame and the far side are a translation: both face east)."""
    ys = [y for _, _, y in red_rocket_lines()]
    return round((min(ys) + max(ys)) / 2 / 8) * 8


def cyber_places(step=20):
    """Where the Cyberdemon's middle can be: its home. It has speed 0 (AjarEndCyber), takes no splash (Doom's
    NORADIUSDMG), and nothing reaches it to push it (the bars keep the player out; the Revenant does not see it)."""
    return [CYBER_HOME]


def spots(p, d=8):
    return [(p[0] + dx, p[1] + dy) for dx in (-d, 0, d) for dy in (-d, 0, d)]


def red_rocket_lines():
    """For every place of the Cyberdemon and of the player before RED: (where the rocket crosses the frame's mouth,
    where it crosses the portal, where it lands on S's east wall). Its line from the Cyberdemon's middle to the
    player's (as SpawnMissile aims), through the frame (x 1280..1296), out of the far side moved by (64, 256)."""
    fx = RED_MOUTH[0][0]
    shift = (RED_FAR[0][0] - ajarmap.DEPTH - (fx + ajarmap.DEPTH),
             (RED_FAR[0][1] + RED_FAR[1][1]) / 2 - (RED_MOUTH[0][1] + RED_MOUTH[1][1]) / 2)
    out = []
    for c in cyber_places():
        for p in spots(RED_SPOT):
            k = (p[1] - c[1]) / (p[0] - c[0])
            at = lambda x: c[1] + k * (x - c[0])
            y_mouth, y_portal = at(fx), at(fx + ajarmap.DEPTH)
            # out of the far side: the same line moved by `shift`
            land_x = SEALED[2] - ROCKET_R
            y_land = at(land_x - shift[0]) + shift[1]
            out.append((y_mouth, y_portal, y_land))
    return out


def end_room(m, o=(0, 0), *, z=0, zone=4600, door=4610, latches=(4611, 4612, 4613), tids=(4621, 4622), frame=102,
             latch_time=LATCH_TIME, look=None):
    """The end room with its south-west corner at o: the hall (the zone), both cages and their monsters, D and its
    lamps, RED's frame and RED, latch A, the glass and the sealed room with RED's far side and latch C, the passage
    and latch B, the megasphere. `z` the hall's floor (the lab 0; every height of the room over it); `zone` the zone's
    sector tag; `door` D's sector tag; `latches` A's, B's and C's
    plate tags; `tids` the Cyberdemon's and the Revenant's; `frame` the frame's line id (RED's far side is
    ajarmap.far_id(RED)). Returns the places a caller joins to: 'in' (the way in, an edge of the hall's south wall,
    to be met by the caller's own sector), 'out' (D's far edge, y o-32: the caller's passage meets it), 'start' (a
    place in the hall by the way in)."""
    ox, oy = o
    P = lambda x, y: (x + ox, y + oy)
    R = lambda b: (b[0] + ox, b[1] + oy, b[2] + ox, b[3] + oy)
    first = len(m.polys)
    zone_look = dict(floor=z, ceil=z + HALL_CEIL, light=160, color=ZONE_COLOR, id=zone)
    ta, tb, tc = latches

    # --- the hall, the cages, the passage: the zone -----------------------------------------------------------------
    m.sector(rect(*R(HALL)), **zone_look)
    m.sector(rect(*R(CYBER_CAGE)), floor=z, ceil=z + 160, light=176, color=ZONE_COLOR, id=zone, wall="AJBOLT")
    m.sector(rect(*R(CYBER_SLOT)), floor=z, ceil=z + 128, light=150, color=ZONE_COLOR, id=zone, wall="AJBOLT")
    m.line(P(0, CYBER_SLOT[1]), P(0, CYBER_SLOT[3]), blockmonsters=True, blockplayers=True, mid="MIDBARS1", midboth=True,
           dontpegbottom=True)
    m.sector(rect(*R(REV_SLOT)), floor=z, ceil=z + 128, light=150, color=ZONE_COLOR, id=zone, wall="AJBOLT")
    m.line(P(616, 512), P(664, 512), blockmonsters=True, blockplayers=True, mid="MIDBARS1", midboth=True, dontpegbottom=True)
    m.sector(rect(*R(REV_CAGE)), floor=z, ceil=z + 160, light=176, color=ZONE_COLOR, id=zone, wall="AJBOLT")
    m.sector(rect(*R(P1)), **zone_look)
    m.sector(rect(*R(P2)), **zone_look)

    # --- RED's frame (its recess and stub in the zone), RED leaning -------------------------------------------------
    ajarmap.recess(m, P(*RED_MOUTH[0]), P(*RED_MOUTH[1]), (1, 0), z, frame, ajarmap.far_id(RED), color=ZONE_COLOR, tag=zone)
    ajarmap.door(m, RED, *P(*RED_LEAN), angle=90)

    # --- the glass and the sealed room (not the zone), RED's far side, bars in its mouth ----------------------------
    m.sector(rect(*R(WINDOW)), floor=z + 32, ceil=z + 128, light=200, color=SEALED_COLOR, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    m.line(P(1280, WINDOW[1]), P(1280, WINDOW[3]), mid="AJPANE", midboth=True, blocking=True, blockprojectiles=True,
           blockhitscan=True, exact=True, midscale=(128 / 96, 1.0))
    m.sector(rect(*R(SEALED)), floor=z, ceil=z + 160, light=200, color=SEALED_COLOR)
    ajarmap.recess(m, P(*RED_FAR[0]), P(*RED_FAR[1]), (-1, 0), z, ajarmap.far_id(RED), frame, far_colour=RED)
    m.line(P(*RED_FAR[0]), P(*RED_FAR[1]), blockmonsters=True, blockplayers=True, mid="MIDBARS1", midboth=True,
           dontpegbottom=True)

    # --- the latches -----------------------------------------------------------------------------------------------
    cy = latch_c_y()

    def latch(a, b, out, tag, kinds, letter, color=None):
        """A latch whose alcove's mouth is a-b on the room's wall, `out` into the wall: the alcove (fixed), the plate
        behind it (spec.zs AjarBlast: its ceiling springs up when blown), the lamp over it."""
        a, b = P(*a), P(*b)
        o1 = lambda p, d: (p[0] + out[0] * d, p[1] + out[1] * d)
        a2, b2, a3, b3 = o1(a, ALCOVE), o1(b, ALCOVE), o1(a, ALCOVE + PLATE), o1(b, ALCOVE + PLATE)
        m.sector([a, b, b2, a2], floor=z + LATCH_SILL, ceil=z + LATCH_HEAD, light=176, wall="AJTRIM", ftex="AJTRIMF",
                 ctex="AJTRIMF", color=color)
        m.line(a, b, upper="AJWALL", lower="AJWALL")
        m.sector([a2, b2, b3, a3], floor=z + LATCH_SILL, ceil=z + LATCH_SILL, light=112, wall="AJBOLT", ftex="AJTRIMF",
                 ctex="AJTRIMF", id=tag)
        m.line(a2, b2, upper="AJSHUT")
        ang = {(0, 1): 270, (0, -1): 90, (1, 0): 180, (-1, 0): 0}[tuple(out)]
        mx, my = (a2[0] + b3[0]) / 2, (a2[1] + b3[1]) / 2
        m.thing(mx, my, BLAST_T, angle=ang, args=(tag, LATCH_HEAD - LATCH_SILL), user_kinds=kinds, user_time=latch_time)
        lx, ly = (a[0] + b[0]) / 2 - out[0] * 2, (a[1] + b[1]) / 2 - out[1] * 2
        m.thing(lx, ly, LAMP_T, angle=ang, height=float(LATCH_HEAD + 12), args=(tag, letter))

    latch((1280, A_Y[1]), (1280, A_Y[0]), (1, 0), ta, KIND_ROCKET, 1)
    latch((B_X[0], 928), (B_X[1], 928), (0, 1), tb, KIND_ROCKET | KIND_TRACER, 2)
    latch((1632, cy + 48), (1632, cy - 48), (1, 0), tc, KIND_ROCKET, 3, color=SEALED_COLOR)

    # --- the letters painted on the walls (2 off the wall; 50 across and 60 high, B's beside its latch 40 by 48). A's
    #     over its lamp: beside it, between it and RED's frame, the hung RED's leaf would hide it from the hall ------
    m.thing(*P(1278, (A_Y[0] + A_Y[1]) / 2), MARK_T, angle=180, height=float(LATCH_HEAD + 60), args=(0,))  # A, over A
    m.thing(*P(1278, (WINDOW[3] + HALL[3]) / 2), MARK_T, angle=180, height=40.0, args=(2,))        # C, beside the glass
    m.thing(*P((P2[0] + B_X[0]) / 2, 926), MARK_T, angle=270, height=40.0, args=(1, 80))          # B, beside B
    m.thing(*P(P1[0] - 88, 510), MARK_T, angle=270, height=48.0, args=(1,))                       # B at the passage's mouth
    m.thing(*P(P1[0] - 32, 510), MARK_T, angle=270, height=63.0, args=(3,))                       # ... and an arrow into it

    # --- D: the arch, the door, its lamps and its thing --------------------------------------------------------------
    dx1, dx2 = DOOR_X
    m.sector(rect(*R((dx1, -16, dx2, 0))), floor=z, ceil=z + DOOR_H, light=160, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF",
             color=ZONE_COLOR)
    m.line(P(dx1, 0), P(dx2, 0), upper="AJWALL")
    m.sector(rect(*R((dx1, -32, dx2, -16))), floor=z, ceil=z, light=160, wall="DOORTRAK", ftex="AJTRIMF", ctex="AJTRIMF",
             id=door)
    m.line(P(dx1, -16), P(dx2, -16), upper=DOOR_TEX)
    m.line(P(dx1, -32), P(dx2, -32), upper=DOOR_TEX)
    m.thing(*P((dx1 + dx2) / 2, 8), DOOR_T, angle=90, args=(door, DOOR_H), user_latcha=ta, user_latchb=tb, user_latchc=tc)
    for i, t in enumerate((ta, tb, tc)):                   # A, B, C from left to right as seen from the hall: A east
        m.thing(*P((dx1 + dx2) / 2 + (1 - i) * 40, 2), LAMP_T, angle=90, height=float(DOOR_H + 24), args=(t, i + 1))

    # --- the monsters, the zone's thing, the megasphere ----------------------------------------------------------------
    m.thing(*P(*CYBER_HOME), CYBER_ED, angle=0, id=tids[0], skill=1)
    m.thing(*P(*REV_HOME), REV_T, angle=270, id=tids[1], skill=1)
    m.thing(*P(640, 64), SLOW_T, args=(zone, 4))
    m.thing(*P(*MEGA), MEGA_ED)
    if look:                                    # MAP34's look board (tools/look34.py: the group "end"); the lab gives none
        look.end(first, o, z)
    return {"in": (P(*WAY_IN[0]), P(*WAY_IN[1])), "out": (P(dx1, -32), P(dx2, -32)), "start": P(*MEGA)}


# === the lab: a start that drops into the hall at its south-west, behind D a passage to the exit ==================
m = Map()
ROOM = end_room(m)
# the glass's tunnel cut behind both of RED's portal lines, as in MAP34 (ajarmap.cut_behind, map_borrowed.py)
_g = m.polys.index(rect(*WINDOW))
for _mouth, _way in ((RED_MOUTH[0], (1, 0)), (RED_FAR[0], (-1, 0))):
    _g = ajarmap.cut_behind(m, _g, _mouth, _way)
NECK = (0, -64, 96, 0)                  # floor 48: the drop into the hall at its south-west
START_ROOM = (-224, -256, 96, -64)      # west of the neck: out of the Cyberdemon's sight (asserted)
START = (-160, -160)
m.sector(rect(*NECK), floor=48, ceil=176, light=192)
m.sector(rect(*START_ROOM), floor=48, ceil=176, light=192)
m.thing(*START, 1, angle=0)
OUT_WAY = (DOOR_X[0], -224, DOOR_X[1], -32)
m.sector(rect(*OUT_WAY), floor=0, ceil=DOOR_H, light=192)
m.sector(rect(DOOR_X[0], -288, DOOR_X[1], -224), floor=0, ceil=DOOR_H, light=230, ftex="AJTRIMF")
m.line((DOOR_X[0], -224), (DOOR_X[1], -224), special=243, playercross=True)
m.line((DOOR_X[0], -288), (DOOR_X[1], -288), mid="AJEXIT", exact=True)


# === the asserts ======================================================================================================
ROOM_SPACES = [b + (0, HALL_CEIL) for b in (HALL, P1, P2)] + [CYBER_CAGE + (0, 160), CYBER_SLOT + (0, 128),
    REV_SLOT + (0, 128), REV_CAGE + (0, 160), WINDOW + (32, 128), SEALED + (0, 160), (DOOR_X[0], -16, DOOR_X[1], 0, 0, DOOR_H)]
SPACES = list(ROOM_SPACES)      # with the way in's (asserts())
seen = ajartime.seen


def rev_eyes():
    return [(REV_HOME[0] + dx, REV_HOME[1] + dy, EYE_REV) for dx in (-4, 0, 4) for dy in (-4, 0, 4)]


def cyber_eyes():
    return [(x, y, EYE_CYBER) for x, y in cyber_places(40)]


def rev_sees(q):
    return any(seen(SPACES, e, q) for e in rev_eyes())


def cyber_sees(q):
    return any(seen(SPACES, e, q) for e in cyber_eyes())


def body(p):
    """Points of a player standing at p: the middle and the four sides of its box, at its feet, middle and head."""
    return [(p[0] + dx, p[1] + dy, z) for dx, dy in ((0, 0), (-16, 0), (16, 0), (0, -16), (0, 16)) for z in (4, 28, 52)]


def asserts(way_in, start_room):
    """The room's sight lines, aims and widths (room coordinates, the hall's floor 0), with the caller's way in:
    `way_in` its spaces, (x1, y1, x2, y2, floor, ceiling) each, joined to the hall by the drop at WAY_IN; `start_room`
    (x1, y1, x2, y2, floor) the place the player waits in before the drop, out of the Cyberdemon's sight. Returns the
    lines the lab prints (LINES)."""
    global LANE_SEEN, CY, C_LAND, FETCH_PLACES, B_FACE
    SPACES[:] = ROOM_SPACES + [tuple(b) for b in way_in]
    START_ROOM, floor_in = start_room[:4], start_room[4]
    # 1. no straight line from either cage reaches latch B: every point of its face (and of its alcove's mouth), at
    #    every height of the plate, from every place of the Cyberdemon's eye and the Revenant's
    B_FACE = [(x, 928 - 1, z) for x in range(B_X[0] + 2, B_X[1] - 1, 8) for z in (LATCH_SILL + 2, 60, LATCH_HEAD - 2)]
    for q in B_FACE:
        assert not cyber_sees(q), f"latch B is seen from the Cyberdemon's cage at {q}"
        assert not rev_sees(q), f"latch B is seen from the Revenant's cage at {q}"
    # ... nor any place of its last leg north of the turn (the whole of P2 above y 736)
    for x in range(P2[0] + 16, P2[2] - 15, 32):
        for y in range(752, P2[3] - 15, 32):
            assert not cyber_sees((x, y, 28)), f"the Cyberdemon sees the passage's last leg at {(x, y)}"

    # 2. the Revenant sees one lane: what it sees of the hall (a grid of 16, a body's middle) lies within LANE, and the
    #    lane's middle from y 32 to 480 is seen; it sees nothing of RED's frame, latch A, the glass, D, the passage, the
    #    way in
    VIS = [(x, y) for x in range(8, 1280, 16) for y in range(8, 512, 16) if rev_sees((x, y, 28))]
    assert VIS and all(LANE[0] <= x <= LANE[2] for x, y in VIS), \
        f"the Revenant sees the hall outside its lane: x {min(x for x, _ in VIS)}..{max(x for x, _ in VIS)}"
    assert all(rev_sees((640, y, 28)) for y in range(32, 481, 16)), "the Revenant does not see the whole of its lane's middle"
    LANE_SEEN = (min(x for x, _ in VIS), max(x for x, _ in VIS))
    for name, p in (("RED's spot", RED_SPOT), ("A's spot", A_SPOT), ("the passage", (1184, 600)), ("D", (1120, 24)),
                    ("the megasphere", MEGA), ("the glass", (1250, 384))):
        assert not any(rev_sees(q) for q in body(p)), f"the Revenant sees {name}"

    # 3. the start room is out of the Cyberdemon's sight (and the drop and the megasphere: its screen shows it a fan of the
    #    hall); it sees RED's spot, A's spot and the lane's south part, not the passage's mouth
    for x in range(START_ROOM[0] + 16, START_ROOM[2] - 15, 16):
        for y in range(START_ROOM[1] + 16, START_ROOM[3] - 15, 16):
            assert not any(cyber_sees((q[0], q[1], q[2] + floor_in)) for q in body((x, y))), f"the Cyberdemon sees the start room at {(x, y)}"
    for name, p in (("RED's spot", RED_SPOT), ("A's spot", A_SPOT), ("the lane", (640, 200))):
        assert all(cyber_sees(q) for q in body(p) if q[2] == 28), f"the Cyberdemon does not see {name}"
    MOUTH_SPOTS = ((1110, 500), (1170, 500), (1230, 500), (1150, 520), (1200, 515), (1184, 496))     # (MODE 3's and more)
    for p in MOUTH_SPOTS:
        assert not any(cyber_sees(q) for q in body(p)), f"the Cyberdemon sees the passage's mouth at {p}"
    for name, p in (("the megasphere", MEGA), ("the drop", (48, 16))):
        assert not any(cyber_sees(q) for q in body(p)), f"the Cyberdemon sees {name}"

    # 4. latch A is straight down the hall: a rocket fired at the player standing before it (from every place of the
    #    Cyberdemon in its cage) lands on its face, well within its width
    for c in cyber_places():
        for p in spots(A_SPOT):
            k = (p[1] - c[1]) / (p[0] - c[0])
            y = c[1] + k * (1280 - ROCKET_R - c[0])
            assert A_Y[0] + 8 <= y <= A_Y[1] - 8, f"a rocket at the player before A from {c} lands at y {y:.0f}"

    # 5. RED sends it to latch C: the rocket crosses the frame's mouth and its portal within the opening (less its
    #    radius), and out of the far side it lands on C's face within its width
    CY = latch_c_y()
    for ym, yp, yl in red_rocket_lines():
        for yy in (ym, yp):
            assert RED_MOUTH[0][1] + ROCKET_R <= yy <= RED_MOUTH[1][1] - ROCKET_R, f"a rocket meant for RED crosses its mouth at y {yy:.0f}"
        assert CY - 40 <= yl <= CY + 40, f"a rocket through RED lands at y {yl:.0f}, latch C is at {CY}"
        assert SEALED[1] + 16 <= CY - 48 and CY + 48 <= SEALED[3] - 16
    C_LAND = (min(l for *_, l in red_rocket_lines()), max(l for *_, l in red_rocket_lines()))

    # 6. ways the player passes are 48 or more wide: the way in, the passage, D
    assert WAY_IN[1][0] - WAY_IN[0][0] >= 48 and P1[2] - P1[0] >= 48 and P2[2] - P2[0] >= 48 and DOOR_X[1] - DOOR_X[0] >= 48
    # the passage's two legs turn: its mouth faces north, its second leg runs from P1 east, its end (B) faces south
    assert P1[1] == HALL[3] and P2[0] == P1[2] and P2[1] > P1[1] and P2[3] > P1[3]

    # 7. the fetch is out of the Cyberdemon's sight: every place he holds on a missile's line in the lane (x 568..712 of
    #    FETCH_ROW, 8 either side of it) and the first FETCH_STEPS of the long way round from either end towards FETCH_WEST,
    #    the whole of his body
    FETCH_PLACES = [(x, FETCH_ROW + dy) for x in range(FETCH_X[0], FETCH_X[1] + 1, 8) for dy in (-8, 0, 8)]
    for x0 in FETCH_X:
        d = math.hypot(FETCH_WEST[0] - x0, FETCH_WEST[1] - FETCH_ROW)
        FETCH_PLACES += [(x0 + (FETCH_WEST[0] - x0) * k / d, FETCH_ROW + (FETCH_WEST[1] - FETCH_ROW) * k / d)
                         for k in range(0, FETCH_STEPS + 1, 8)]
    for p in FETCH_PLACES:
        assert not any(cyber_sees(q) for q in body(p)), f"the Cyberdemon sees the fetch at ({p[0]:.0f}, {p[1]:.0f})"
    assert all(rev_sees((x, FETCH_ROW, 28)) for x in range(616, 665, 8)), "the Revenant does not see the fetch row's middle"

    # 8. its rockets at RED's spot and at A's leave by its slot: their lines, with a rocket's radius, inside the slot at
    #    both its ends
    for c in cyber_places():
        for p in spots(A_SPOT) + spots(RED_SPOT):
            for x in (CYBER_SLOT[0], CYBER_SLOT[2]):
                y = c[1] + (p[1] - c[1]) * (x - c[0]) / (p[0] - c[0])
                assert CYBER_SLOT[1] + ROCKET_R <= y <= CYBER_SLOT[3] - ROCKET_R, f"a rocket at {p} from {c} meets its slot's side at x {x}, y {y:.0f}"
    return (f"the fetch hidden from the Cyberdemon ({len(FETCH_PLACES)} places); the Revenant sees the hall at x {LANE_SEEN[0]}..{LANE_SEEN[1]} (its lane, asserted within {LANE[0]}..{LANE[2]}); "
            f"latch C at y {CY - 48}..{CY + 48}, rockets through RED land at y {C_LAND[0]:.0f}..{C_LAND[1]:.0f}; "
            f"latch B seen from neither cage ({len(B_FACE)} points of its face)")


LINES = asserts([START_ROOM + (48, 176), NECK + (48, 176)], START_ROOM + (48,))

import ajarthen
assert not ajarthen.check_ids(m), ajarthen.check_ids(m)


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--lines"]:
        print(LINES)
    else:
        sys.stdout.write(m.textmap())
