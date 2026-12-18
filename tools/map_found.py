"""The found door lab (map FOUND, "Ajar: the found door lab"): MAP=FOUND ./run.sh

An engine and rules lab for MAP34's sixth room, "the case is a door" (PLAN.md,
"The fourth secret level: the paradox department", item 5, "The found door
lab (FOUND; built 2026-12-01)" and "The found door: the way on is a gate, its
lever in the booth THEN (2026-12-02)"). The paradox lab's sibling
(tools/map_pdox.py): plain colours, THEN the warmer one, no look, no monsters.
The rules are src/zscript/found.zs, the tests src/zscript/foundtest.zs
(MAP=FOUND MODE=1, 3..8 tools/smoke.sh).

The idea: NOW the player finds a door hanging that nobody has hung yet. What
opens the way on is a lever in the booth THEN, and the only way into the booth
THEN is a door in its frame; the only door is the found one. Carried THEN
through the clocked doorway and hung in the same frame, it is the way to the
lever; and forty years on it still hangs there, rusted: the door that was found.

One room of goes in two times (fight 1; zones NOW and THEN, one clock, one box
with the plate that forgets). THEN is NOW + (0, 4096). The same plan at both
times:
- A, the near side (0..512 by 0..512), where the player starts (256, 64) facing
  north. In its east wall the fixed clocked doorway (frame 101, 121 THEN: the
  clocked door hung there from the start and nailed by the AjarPdoxRoom, as the
  paradox lab's). In its west wall frame F (102, 122 THEN; y 384..448) and time
  door 1 (y 224..288, by the box). The box west of A (-400..-208 by 160..352).
- S, a shutter in the wall between A and B (x 224..288, y 512..528), worked from
  A: NOW it is open only while somebody stands on its plate P in X; THEN the
  same opening stands open (no shutter thing: it is not needed THEN).
- B, the far side (0..512 by 528..1040); time door 3 in its west wall NOW (y
  592..656). In its west wall, straight across from the window, the way on W
  (x -16..0, y 768..896, 128 wide), a gate at both times: a sector of the cause
  CAUSE (an AjarPdoxCause, two settings: 0 shut, 1 open 128; THEN it moves over
  then.zs's 64 tics, NOW it is so at once with a shimmer: user_snapnow). Behind
  it NOW the caller's way on (WAY: west, north, then east along y 1056..1184
  from x -144; its first leg lit bright), out of the room's zones; THEN a stub
  64 deep, lit bright, and time door 6 in the stub's north wall.
- X, the booth (528..784 by 528..1040, ceiling 160), east of B: the far side of
  the found door D (GREEN; Times.far at both times, its mouth in X's south wall
  at x 624..688). Between B and X, at both times, a barred window (y 768..896
  in the wall x 512..528, sill 24, top 112, the bars pegged to the sill; every
  line blocking: seen through, never walked). On X's face of that wall, right
  beside the window (y 704..768), the gate's lever: live THEN (USE steps it on),
  NOW seized with rust as the past left it (Times.seized). One at it (standing
  at (568, 784), facing 211 to use it) has the lever and, through the window
  beside it, the gate in one look: the gate 4.8 degrees off its face, 35.8 from
  the way one faces. P at (600, 900) NOW; time door 4 NOW and 5 THEN at the
  north end of X's east wall (y 960..1024). X is entered only through F, at
  both times.
- D hangs in F NOW from the start, marked found (found_door(): the AjarFoundDoor
  thing); nothing hangs in F THEN.

The room is found_room() (2026-12-01), so that MAP34 built it again as its sixth
room (until its third version, 2026-12-09, which has it no more; (tools/map_borrowed.py: fight 6, moved and lowered, its own frames, tags,
cause and clocked door's number, no start, MAP34's passage on behind W)); the lab
calls it with its own numbers and its passage to the exit. Its search (alone())
asserts that one body alone never reaches the far side of W.
"""
import math
import re

import ajarmap
import ajartime
import ajarthen
from ajarthen import Times, CLOCK_ONLY, CLOCK_TRIM, THEN_ID
from udmf import Map, rect

m = Map()
OFF = 4096
HALL_NOW, HALL_THEN = 0xD4D8DC, 0xF0E2C4        # A, as the paradox lab's halls
FAR_NOW, FAR_THEN = 0xE8DCD0, 0xF6E4C4          # B
BOOTH_NOW, BOOTH_THEN = 0xDCE8D4, 0xF4E8C0      # X
BOX, OUT = 0xFFE8C0, 0xE0F0D8

PDOX_CAUSE_T, PDOX_ROOM_T = 20260, 20261    # AjarPdoxCause (the gate's cause: its throws are a room of goes'), AjarPdoxRoom
FOUND_T = 20290                     # AjarFoundDoor (found.zs)
K = 1                               # the room of goes' fight number
CLOCK = 101                         # the fixed clocked doorway (121 THEN)
F = 102                             # the frame the found door hangs in (122 THEN)
D = ajarmap.GREEN                   # the found door's colour: no other door here, nothing special about it
S_TAG, W_TAG = 621, 622             # sector tags of the shutter S and the gate W (the cause's)
CAUSE, SEIZED = 33, 6033            # the gate's cause (its tid) and its seized lever's thing NOW (the cause's + 6000)
START = (256, 64)
F_MOUTH = ((0, 384), (0, 448))      # F in A's west wall
X_BOX = (528, 528, 784, 1040)       # the booth X, east of B
X_MOUTH = ((624, 528), (688, 528))  # D's far side in X's south wall (out of X: south)
PLATE = (600, 900)                  # P, in X by the window (S's far face is in sight from it, through the window)
WINDOW = (768, 896)                 # the barred window in the wall x 512..528 between B and X (y)
SILL, TOP = 24, 112                 # its sill and head over the floor (the bars pegged to the sill: their rails at 24..32
                                    # and 88..96, clear of the band, about 38..48, through which the gate is seen)
LEVER = ((528, 704), (528, 768))    # the gate's lever on X's face of the window's wall, right beside (south of) the window
LEVER_STAND = (568, 784)            # where one stands to throw it: before the window's south end, 40 out from the wall
LEVER_AIM = (528, 760)              # ... facing the lever's north end, 8 from the window: the gate through the window
                                    # beside it is in the same look
CAUSE_AT = (576, 736)               # the cause's thing (THEN) and the seized lever's (NOW)
GATE = (-16, 768, 0, 896)           # W in B's west wall, straight across from the window (its middle level with the window's)
GATE_OPEN = 128                     # how high it opens
STUB = (-80, 768, -16, 896)         # behind W THEN: a stub 64 deep, lit bright (time door 6 in its north wall)
STUB_DOOR = ((-80, 896), (-16, 896))
WAY = [(-144, 768, -16, 896), (-144, 896, -16, 1056)]   # behind W NOW: west, then north (the caller goes on east at
WAY_EAST = (-144, 1056, 1184)                           # y 1056..1184 from x -144: WAY_EAST)
B_DOOR = ((0, 592), (0, 656))       # time door 3 in B's west wall (south of W)
X_DOOR = ((784, 960), (784, 1024))  # X's time door (4 NOW, 5 THEN) at the north end of its east wall
S_FACE = ((224, 512), (288, 512))   # S's face on A's side
SHUT_TICS = 12                      # AjarShutter.TICS: a shutter shuts in so many tics
RUN, FOOT = 16, 8                   # the player running, walking, a tic

t = Times(m, off=(0, OFF), at=(64, 400), old=True)     # THEN if y > 2448; old doors on (then.zs)


def found_door(m, x, y, frame, fight):
    """The AjarFoundDoor thing (found.zs): the colour door that hangs in `frame` (its line id NOW) from the start
    is a found door; `fight` the room of goes it is in. Put the door itself with ajarmap.door(frame=frame).
    (args[1] was the way on's tag while the way on was a contract, R4: gone 2026-12-02, 0.)"""
    m.thing(x, y, FOUND_T, args=(frame, 0, fight))


def sealed_to(m, first, last, box):
    """Every sector reached on foot (over two-sided lines that do not block) from the sectors first..last-1 has
    its middle within box (x1, y1, x2, y2): nothing walks into X but through its portals."""
    text = m.textmap()
    sides = [int(s) for s in re.findall(r"sidedef\{[^}]*?sector=(\d+);", text)]
    lines = re.findall(r"linedef\{([^}]*)\}", text)
    seen, todo = set(range(first, last)), list(range(first, last))
    while todo:
        s = todo.pop()
        for ld in lines:
            if "sideback" not in ld or "blocking=true" in ld:
                continue
            a = sides[int(re.search(r"sidefront=(\d+);", ld).group(1))]
            b = sides[int(re.search(r"sideback=(\d+);", ld).group(1))]
            for p, q in ((a, b), (b, a)):
                if p == s and q not in seen:
                    seen.add(q)
                    todo.append(q)
    for si in seen:
        p = m.polys[si]
        cx, cy = sum(q[0] for q in p) / len(p), sum(q[1] for q in p) / len(p)
        assert box[0] <= cx <= box[2] and box[1] <= cy <= box[3], f"X is not sealed: sector {si} at {cx, cy}"


def dist(a, b):
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5


def mid(seg):
    return ((seg[0][0] + seg[1][0]) / 2, (seg[0][1] + seg[1][1]) / 2)


def apart(a, b):
    """Do the boxes a and b (x1, y1, x2, y2) not overlap (touching is apart)?"""
    return a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1]


# --- the search: one body alone (2026-12-02) ------------------------------------------------------------------
# A state is (place, where D is, the lever's setting). Places: a, b, x NOW; aT, bT, xT, stubT THEN; "far" past W
# NOW (the way on). D: "F" in F NOW (as found), "hand", "FT" in F THEN (its old door then hangs in F NOW). The
# clocked doorway joins a and aT always; F NOW joins a and x while D or its old door hangs there (D in F or in
# FT); F THEN joins aT and xT while D hangs in it; S THEN stands open (aT, bT); S NOW lets a body through only
# while somebody else stands on P (`held`: never for one body alone); W joins b and far NOW, and bT and stubT
# THEN, while the cause is 1. D is taken at a (as found), hung at a or aT; at aT it is never taken down again
# (found.zs: the found door stays). The lever is in xT; X NOW holds only the seized one. A time door ends the go.
def moves(state, held=False):
    p, d, s = state
    out = []
    walk = {"a": ["aT"], "aT": ["a", "bT"], "bT": ["aT"]}.get(p, [])[:]
    if d in ("F", "FT"):
        walk += {"a": ["x"], "x": ["a"]}.get(p, [])
    if d == "FT":
        walk += {"aT": ["xT"], "xT": ["aT"]}.get(p, [])
    if held:
        walk += {"a": ["b"], "b": ["a"]}.get(p, [])
    if s == 1:
        walk += {"b": ["far"], "bT": ["stubT"], "stubT": ["bT"]}.get(p, [])
    out += [(q, d, s) for q in walk]
    if p == "a" and d == "F":
        out.append((p, "hand", s))                    # take D (as found)
    if p == "a" and d == "hand":
        out.append((p, "F", s))                       # hang it again NOW
    if p == "aT" and d == "hand":
        out.append((p, "FT", s))                      # hang it THEN
    if p == "xT":
        out.append((p, d, 1 - s))                     # the lever
    return out


def alone():
    """Every state one body alone reaches from the start (a, D found in F NOW, the gate shut)."""
    seen, todo = {("a", "F", 0)}, [("a", "F", 0)]
    while todo:
        for q in moves(todo.pop()):
            if q not in seen:
                seen.add(q)
                todo.append(q)
    return seen


ALONE = alone()
assert not any(p in ("far", "b") for p, _, _ in ALONE), f"one body alone passes S or W: {sorted(ALONE)}"
assert ("xT", "FT", 1) in ALONE and ("stubT", "FT", 1) in ALONE, "one body alone should throw the lever and pass W THEN"
# order one, the solution: go 1 through D into X NOW and on P (S held from then on); go 2 takes D, carries it THEN,
# hangs it in F THEN, goes through it to the lever, throws it, comes back (USE at D THEN: it stays), back NOW, through
# S while the self holds it, through W
GO1 = [("a", "F", 0), ("x", "F", 0)]
GO2 = [("a", "F", 0), ("a", "hand", 0), ("aT", "hand", 0), ("aT", "FT", 0), ("xT", "FT", 0), ("xT", "FT", 1),
       ("aT", "FT", 1), ("a", "FT", 1), ("b", "FT", 1), ("far", "FT", 1)]
for legs, held in ((GO1, False), (GO2, True)):
    for a, b in zip(legs, legs[1:]):
        assert b in moves(a, held=held and a[0] == "a" and b[0] == "b"), f"order one: {a} to {b} is no move"
ON_FOOT = {("a", "x"), ("a", "aT"), ("aT", "xT"), ("xT", "aT"), ("aT", "a"), ("a", "b"), ("b", "far")}
for a, b in zip(GO2, GO2[1:]):
    assert a[0] == b[0] or (a[0], b[0]) in ON_FOOT, f"order one: {a[0]} to {b[0]} is not a walk"


def found_room(m, t, k, *, at=(0, 0), z=0, clock=CLOCK, frame=F, n=0, door=D, s_tag=S_TAG, w_tag=W_TAG, cause=CAUSE,
               seized=SEIZED, zone_y=-16, start=START, beyond=None, name="the found door room"):
    """The found door room (A, S, B, the gate W and its lever, the window, X, D, the clocked doorway, the time
    doors, the box and the zones) as a room of goes `k` with its corner at `at` and its floor at `z` (the lab:
    (0, 0), 0); THEN is t's copy (t made with old=True). `clock` the fixed clocked doorway's frame (its line id
    NOW, + THEN_ID THEN), `frame` F's, `n` the clocked door's number (Times.clocked), `door` D's colour, `s_tag`
    the sector tag of the shutter S, `w_tag` that of the gate W (its cause's), `cause` the cause's tid and
    `seized` the seized lever's thing's tid. `zone_y`: where A's zone NOW begins, in the room's own y (the lab:
    -16; MAP34, whose A is come into by a drop at its south wall: 16, once the body is wholly over it). `start`:
    the player's start (the lab's; None: none). `beyond(m)`: what lies behind W NOW (the lab: its passage and
    exit). MAP34's second version built it as its room 6. Returns {"zones": the zones, "regions":
    on_foot's, "walk_p_to_s": MODE 6's run, "x_foot": X with its recesses (x1, y1, x2, y2), "s_seen": S's far
    face in sight from P, "go2": go 2's walk of order one from the box's door to S (its length)}."""
    X, Y = at
    OFF = t.off[1]

    def P(x, y):
        return (X + x, Y + y)

    def B(x1, y1, x2, y2):
        return (X + x1, Y + y1, X + x2, Y + y2)

    first = len(m.polys)
    # === A and B, at both times ===============================================================================
    t.room(B(0, 0, 512, 512), floor=z, ceil=z + 192, now=dict(light=190, color=HALL_NOW),
           then=dict(light=225, color=HALL_THEN))
    t.room(B(0, 528, 512, 1040), floor=z, ceil=z + 192, now=dict(light=190, color=FAR_NOW),
           then=dict(light=225, color=FAR_THEN))
    # S: NOW a shutter (shut.zs) worked from A, held by P in X; THEN the same opening, open
    ajartime.shutter(m, P(*S_FACE[0]), P(*S_FACE[1]), (0, 1), z, s_tag)
    t.then.room(B(224, 512, 288, 528), floor=z, ceil=z + ajartime.SHUT_HIGH, light=200, wall="AJSHUT", ftex="AJTRIMF",
                ctex="AJTRIMF")
    for p, q in (((224, 512), (224, 528)), ((288, 512), (288, 528))):
        t.then.line(P(*p), P(*q), mid="AJTRIM", dontpegbottom=True)
    ajartime.shutter_plate(m, *P(*PLATE), s_tag)
    # W, in B's west wall at both times, straight across from the window: a gate of the cause, shut (its ceiling at
    # its floor) in setting 0, open GATE_OPEN in setting 1; it does not come down on anyone (as MAP34's room 2's G)
    t.room(B(*GATE), floor=z, ceil=z, light=160, wall=ajarmap.bolt_face(GATE[3] - GATE[1]), ftex="AJTRIMF",
           ctex="AJTRIMF", id=w_tag,
           raw={"user_ceils": 1, "user_c0": z, "user_c1": z + GATE_OPEN, "user_hold": 1})
    for p, q in ((P(GATE[0], GATE[1]), P(GATE[0], GATE[3])), (P(GATE[2], GATE[1]), P(GATE[2], GATE[3]))):
        t.line(p, q, exact=True)
    for p, q in ((P(GATE[0], GATE[1]), P(GATE[2], GATE[1])), (P(GATE[0], GATE[3]), P(GATE[2], GATE[3]))):
        t.line(p, q, mid="AJTRIM", dontpegbottom=True)
    # behind W: NOW the caller's (WAY and on east from WAY_EAST: out of the room's zones; its first leg lit bright,
    # so that the open gate is a bright opening); THEN a stub, bright too, and time door 6
    if beyond:
        beyond(m)
    t.then.room(B(*STUB), floor=z, ceil=z + 160, light=255, color=0xFFF4D8)

    # the fixed clocked doorway in A's east wall (as the paradox lab's: hung from the start, nailed by the room thing)
    for c, colour in ((t.now, HALL_NOW), (t.then, HALL_THEN)):
        c.frame(P(512, 192), P(512, 256), (1, 0), clock, z, only=CLOCK_ONLY, trim=CLOCK_TRIM, color=colour)
    t.clocked(X + 480, Y + 224, 0, frame=clock, n=n)
    m.thing(X + 64, Y + 64, PDOX_ROOM_T, args=(k, 0, 0, clock))

    # F in A's west wall, at both times; D hangs in it NOW from the start, found
    t.frame(P(*F_MOUTH[0]), P(*F_MOUTH[1]), (-1, 0), frame, z, now=dict(color=HALL_NOW), then=dict(color=HALL_THEN))
    ajarmap.door(m, door, X + 40, Y + 416, frame=frame)
    found_door(m, X + 40, Y + 470, frame, k)
    if start:
        m.thing(*start, 1, angle=90)

    # === X, the booth east of B: D's far side at both times ==========================================================
    x_first = len(m.polys)
    t.room(B(*X_BOX), floor=z, ceil=z + 160, now=dict(light=200, color=BOOTH_NOW), then=dict(light=225, color=BOOTH_THEN))
    t.far(P(*X_MOUTH[0]), P(*X_MOUTH[1]), (0, -1), door, z, now=dict(color=BOOTH_NOW), then=dict(color=BOOTH_THEN))
    # the barred window between B and X, at both times (as MAP34's fight's: two halves of 8, B's and X's, the bars
    # between them, every line blocking walkers, monsters, shots and sight): seen through, never walked
    windows = []
    for c in t.copies:
        for x1, x2, colour in ((512, 520, FAR_THEN if c.then else FAR_NOW), (520, 528, BOOTH_THEN if c.then else BOOTH_NOW)):
            windows.append(c.room(B(x1, WINDOW[0], x2, WINDOW[1]), floor=z + SILL, ceil=z + TOP, light=225 if c.then else 200,
                                  color=colour))
        for x in (512, 520, 528):
            c.line(P(x, WINDOW[0]), P(x, WINDOW[1]), blocking=True, blockmonsters=True, blockhitscan=True,
                   blockprojectiles=True, blocksight=True, **(dict(mid="MIDBARS3", midboth=True, dontpegbottom=True) if x == 520 else {}))
    # the gate's lever on X's face of the window's wall, right beside the window: live THEN, seized with rust NOW (as
    # MAP34's rooms 2 and 3). One at it has the lever and, through the window beside it, the gate in one look.
    t.lever(P(*LEVER[0]), P(*LEVER[1]), cause)
    t.seized(P(*LEVER[0]), P(*LEVER[1]), cause, seized, P(*CAUSE_AT))
    t.then.thing(*P(*CAUSE_AT), PDOX_CAUSE_T, id=cause, args=(2, w_tag, 0, 0, 0), user_snapnow=1)

    # === the time doors, the box and the zones ========================================================================
    ajartime.hall_door(m, k, 1, P(0, 224), P(0, 288), (-1, 0), z, color=HALL_NOW)                    # A NOW, by the box
    ajartime.hall_door(m, k, 2, P(0, OFF + 224), P(0, OFF + 288), (-1, 0), z, color=HALL_THEN)        # A THEN
    ajartime.hall_door(m, k, 3, P(*B_DOOR[0]), P(*B_DOOR[1]), (-1, 0), z, color=FAR_NOW)              # B NOW
    ajartime.hall_door(m, k, 4, P(*X_DOOR[0]), P(*X_DOOR[1]), (1, 0), z, color=BOOTH_NOW)             # X NOW
    ajartime.hall_door(m, k, 5, P(X_DOOR[0][0], OFF + X_DOOR[0][1]), P(X_DOOR[1][0], OFF + X_DOOR[1][1]), (1, 0), z,
                       color=BOOTH_THEN)                                                               # X THEN
    x_last = len(m.polys)
    ajartime.hall_door(m, k, 6, P(STUB_DOOR[0][0], OFF + STUB_DOOR[0][1]), P(STUB_DOOR[1][0], OFF + STUB_DOOR[1][1]),
                       (0, 1), z, color=FAR_THEN)                                                        # the stub THEN
    m.sector(rect(*B(-400, 160, -208, 352)), floor=z, ceil=z + 160, light=210, color=BOX)
    ajartime.box_door(m, k, 1, P(-208, 224), P(-208, 288), (1, 0), z, color=BOX)
    ajartime.zone(m, k, 1, *B(-400, 160, -208, 352), grow=64)
    ajartime.anew(m, X - 398, Y + 256, 0)
    x_zone = (X_BOX[0] - 8, X_MOUTH[0][1] - 72, X_DOOR[0][0] + 80, X_BOX[3])    # X, its mouth's recess and stub, its time door's
    # A and B NOW are two boxes: west of x 0 the zone stops short of W, so that W and the way behind it lie out of it
    zones = [B(-80, zone_y, 592, WINDOW[0] - 16),   # A and B's south part NOW, with the stubs of F, the doorway, time doors 1, 3
             B(0, WINDOW[0] - 16, 592, 1040),       # B's north part NOW, up to its west wall (W in it)
             B(*x_zone),                            # X NOW
             B(-80, OFF - 16, 592, OFF + 1040),     # A and B THEN, with the gate, the stub behind it and its time door
             B(x_zone[0], OFF + x_zone[1], x_zone[2], OFF + x_zone[3])]     # X THEN
    for zz in zones:
        ajartime.zone(m, k, 0, *zz, goes=True)

    # no dead end: from every place a time door on foot (without an earlier self; D hangs in F NOW at the start). The
    # stub THEN has its own: an earlier self's second throw may shut the gate THEN behind one who stands in it.
    R = {"a_now": B(0, 0, 512, 512), "b_now": B(0, 528, 512, 1040), "x_now": B(*X_BOX),
         "a_then": B(0, OFF, 512, OFF + 512), "b_then": B(0, OFF + 528, 512, OFF + 1040),
         "x_then": B(X_BOX[0], OFF + X_BOX[1], X_BOX[2], OFF + X_BOX[3]),
         "stub_then": B(STUB[0], OFF + STUB[1], STUB[2], OFF + STUB[3])}
    ajartime.on_foot(name, R,
                     [("a_now", "a_then", True),            # the clocked doorway
                      ("a_now", "x_now", True),             # D, hung in F NOW from the start
                      ("a_then", "b_then", True),           # S stands open THEN
                      ("b_then", "stub_then")],             # W THEN, open by the lever
                     {"a_now": [P(0, 256)], "a_then": [P(0, OFF + 256)], "b_now": [P(*mid(B_DOOR))], "x_now": [P(*mid(X_DOOR))],
                      "x_then": [P(X_DOOR[0][0], OFF + mid(X_DOOR)[1])], "stub_then": [P(mid(STUB_DOOR)[0], OFF + STUB_DOOR[0][1])]})
    for zz in zones:
        ajartime.covers(m, name, first, R, zone=zz)
    # X is entered only through F: what is reached on foot from it, at either time, is X and its recesses
    sealed_to(m, x_first, x_first + 1, B(*x_zone))
    sealed_to(m, x_first + 1, x_first + 2, B(x_zone[0], OFF + x_zone[1], x_zone[2], OFF + x_zone[3]))
    for si in windows:
        assert ajartime.sealed(m, si), f"{name}: something walks into the window between B and X"
    # X and its recesses keep clear of A, B, the clocked doorway's recess, the box, every time door's recess, F's,
    # the gate and the stub (in the room's own numbers)
    x_foot = (X_BOX[0], X_MOUTH[0][1] - 64, X_DOOR[0][0] + 64, X_BOX[3])
    b_door = (B_DOOR[0][0] - 64, B_DOOR[0][1], 0, B_DOOR[1][1])
    stub_door = (STUB_DOOR[0][0], STUB_DOOR[0][1], STUB_DOOR[1][0], STUB_DOOR[0][1] + 64)
    way = WAY + [(WAY_EAST[0], WAY_EAST[1], 1024, WAY_EAST[2])]       # (the east leg as far as past X, at least)
    for other in ((0, 0, 512, 512), (0, 528, 512, 1040), (512, 192, 576, 256), (-400, 160, -208, 352),
                  (-64, 224, 0, 288), b_door, (-64, 384, 0, 448), GATE, STUB, stub_door, *way):
        assert apart(x_foot, other), f"{name}: X runs into {other}"
    # W and the way behind it NOW lie out of every zone NOW (the room is left by W), clear of the box, time door 3
    # and F; the gate, the stub THEN and its time door lie in the zone THEN; W is 128 wide, level with the window
    for box in [GATE] + way:
        for zz in zones[:3]:
            assert apart(B(*box), zz), f"{name}: the way on {box} lies in the zone {zz}"
        for other in ((-400, 160, -208, 352), (-64, 224, 0, 288), b_door, (-64, 384, 0, 448)):
            assert apart(box, other), f"{name}: the way on {box} runs into {other}"
    zt = zones[3]
    for box in (GATE, STUB, stub_door):
        assert zt[0] <= X + box[0] and X + box[2] <= zt[2] and zt[1] <= Y + OFF + box[1] and Y + OFF + box[3] <= zt[3], box
    assert (GATE[1] + GATE[3]) / 2 == (WINDOW[0] + WINDOW[1]) / 2 and GATE[3] - GATE[1] == 128 and GATE[2] == 0

    # MODE 6: one body cannot be at S while P holds it. From P through X's mouth, F and on to S's face, running,
    # takes more than twice the shutter's shutting (and a shutter that is shutting puts whoever is in it back on A's side).
    walk_alone = dist(PLATE, mid(X_MOUTH)) + dist(mid(F_MOUTH), mid(S_FACE))
    assert walk_alone >= 2 * SHUT_TICS * RUN, f"P to S is {walk_alone:.0f}, running {walk_alone / RUN:.0f} tics"
    # the gate seen through the window from where one stands at the lever (at either time: the same plan); S's far
    # face from P (said, not asserted)
    spaces = [B(*X_BOX) + (z, z + 160), B(512, WINDOW[0], 528, WINDOW[1]) + (z + SILL, z + TOP), B(0, 528, 512, 1040) + (z, z + 192)]
    eye = z + 41
    g_mid = (GATE[2], (GATE[1] + GATE[3]) / 2)
    assert ajartime.seen(spaces, P(*LEVER_STAND) + (eye,), P(g_mid[0] + 4, g_mid[1]) + (z + 48,)), \
        f"{name}: the gate is not seen from the lever through the window"
    s_seen = ajartime.seen(spaces, P(*PLATE) + (eye,), P(256, 536) + (z + 40,))
    # how the gate is seen from the lever: its face (normal east, into B) at `gate_off` degrees, `gate_turn` degrees
    # from the way one faces to use the lever, `gate_px` of an 819 wide screen at 90 degrees (the face's width across
    # the line of sight, over the distance)
    gx, gy = g_mid[0] - LEVER_STAND[0], g_mid[1] - LEVER_STAND[1]
    gate_off = math.degrees(math.atan2(abs(gy), abs(gx)))
    use = math.atan2(LEVER_AIM[1] - LEVER_STAND[1], LEVER_AIM[0] - LEVER_STAND[0])
    gate_turn = abs((math.degrees(math.atan2(gy, gx) - use) + 180) % 360 - 180)
    gate_px = (GATE[3] - GATE[1]) * math.cos(math.radians(gate_off)) / math.hypot(gx, gy) * 410
    assert gate_off <= 25, f"{name}: the gate is seen {gate_off:.0f} degrees off its face from the lever"
    assert gate_turn <= 45, f"{name}: the gate is {gate_turn:.0f} degrees from the way one faces at the lever"
    # one standing at the lever uses it facing LEVER_AIM: its aim on the lever, within 64, the lever beside the window
    assert LEVER[0][0] == LEVER_AIM[0] == 528 and min(LEVER[0][1], LEVER[1][1]) < LEVER_AIM[1] < max(LEVER[0][1], LEVER[1][1])
    assert dist(LEVER_STAND, LEVER_AIM) < 64 and max(LEVER[0][1], LEVER[1][1]) == WINDOW[0]
    # the time door and the lever do not share a wall
    assert X_DOOR[0][0] != LEVER[0][0]
    # go 2 of order one, on foot: out of the box's door, to F (take D), the clocked doorway, F THEN (hang it), into
    # X THEN to the lever, back out by F THEN (USE at D: it stays), the doorway, F NOW (the old door), S
    door1, doorway, f_at = (60, 256), (600, 224), (40, 416)
    go2 = ajartime.walk(door1, f_at, (440, 224), doorway) + ajartime.walk(f_at, (-8, 416)) + \
        ajartime.walk(mid(X_MOUTH), LEVER_STAND) * 2 + ajartime.walk(f_at, (440, 224), doorway) + \
        ajartime.walk(f_at, (440, 224), doorway) + ajartime.walk(f_at, (256, 470), mid(S_FACE))
    return {"zones": zones, "regions": R, "walk_p_to_s": walk_alone, "x_foot": B(*x_foot), "s_seen": s_seen, "go2": go2,
            "gate_off": gate_off, "gate_px": gate_px,
            "gate_turn": gate_turn, "use_angle": math.degrees(use) % 360}


def lab_exit(m):
    """The lab's way behind W: west, north (WAY), east along y 1056..1184 (WAY_EAST) to the end of the lab."""
    for i, box in enumerate(WAY):
        m.sector(rect(*box), floor=0, ceil=128, light=240 if i == 0 else 200, color=OUT)
    m.sector(rect(WAY_EAST[0], WAY_EAST[1], 320, WAY_EAST[2]), floor=0, ceil=128, light=200, color=OUT)
    m.sector(rect(192, 1184, 320, 1248), floor=0, ceil=128, light=230, color=OUT, ftex="AJTRIMF")
    m.line((192, 1184), (320, 1184), special=243, playercross=True)
    m.line((192, 1248), (320, 1248), mid="AJEXIT", exact=True)


ROOM = found_room(m, t, K, beyond=lab_exit)
ZONES = ROOM["zones"]
WALK_P_TO_S = ROOM["walk_p_to_s"]

assert not ajarthen.check_ids(m), ajarthen.check_ids(m)
assert all(y < 400 + OFF / 2 for p in m.polys for _, y in p if y < OFF / 2), "a NOW room lies past half the shift"
assert THEN_ID == 20

MEASURE = [f"FOUND: one body alone reaches {len(ALONE)} states (place, D, the lever), never B NOW or past W; "
           f"order one's legs are moves on foot",
           f"    from P to S alone {WALK_P_TO_S:.0f} ({WALK_P_TO_S / RUN:.0f} tics running, S shuts in {SHUT_TICS}); "
           f"S's far face {'is' if ROOM['s_seen'] else 'is NOT'} in sight from P through the window; the gate from the lever "
           f"{ROOM['gate_off']:.1f} degrees off its face, {ROOM['gate_turn']:.1f} from the way one faces to use it "
           f"({ROOM['use_angle']:.1f}), about {ROOM['gate_px']:.0f} px wide",
           f"    order one's go 2, on foot from the box's door to S: {ROOM['go2']:.0f} ({ROOM['go2'] / FOOT:.0f} tics walking, "
           f"and the stops)"]

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
