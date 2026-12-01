"""The found door lab (map FOUND, "Ajar: the found door lab"): MAP=FOUND ./run.sh

An engine and rules lab for MAP34's sixth room, "the case is a door" (PLAN.md,
"The fourth secret level: the paradox department", item 5, and "The found door
lab (FOUND; built 2026-12-01)"). The paradox lab's sibling (tools/map_pdox.py):
plain colours, THEN the warmer one, no look, no monsters. The rules are
src/zscript/found.zs, the tests src/zscript/foundtest.zs (MAP=FOUND MODE=1, 3..7
tools/smoke.sh).

The idea: NOW the player finds a door hanging that nobody has hung yet. It is
taken, carried THEN through the clocked doorway and hung in the same frame:
which is how it came to be hanging there forty years on, to be found. The
door was never made by anybody.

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
- B, the far side (0..512 by 528..1040). NOW: in its north wall the way on W
  (x 224..288, y 1040..1056; AjarFoundWay, which keeps the contract: found.zs),
  behind it a passage that ends the lab; time door 3 in its west wall. THEN: B
  whole, no W (reached from A THEN through the open S).
- X, a sealed booth (768..1152 by 0..448), entered only through F: it is the far
  side of the found door D (GREEN; Times.far, at both times). NOW: P at (1096,
  224) and time door 4 in its north wall; THEN: time door 5.
- D hangs in F NOW from the start, marked found (found_door(): the AjarFoundDoor
  thing); nothing hangs in F THEN.
"""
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

PDOX_ROOM_T = 20261                 # AjarPdoxRoom (pdox.zs): the room keeps the paradox lab's rules, and nails the doorway
FOUND_T, FOUND_WAY_T = 20290, 20291     # AjarFoundDoor, AjarFoundWay (found.zs)
K = 1                               # the room of goes' fight number
CLOCK = 101                         # the fixed clocked doorway (121 THEN)
F = 102                             # the frame the found door hangs in (122 THEN)
D = ajarmap.GREEN                   # the found door's colour: no other door here, nothing special about it
S_TAG, W_TAG = 621, 622             # sector tags of the shutter S and the way on W
START = (256, 64)
F_MOUTH = ((0, 384), (0, 448))      # F in A's west wall
X_MOUTH = ((768, 192), (768, 256))  # D's far side in X's west wall
PLATE = (1096, 224)                 # P, at X's far end
S_FACE = ((224, 512), (288, 512))   # S's face on A's side
SHUT_TICS = 12                      # AjarShutter.TICS: a shutter shuts in so many tics
RUN = 16                            # the player running, a tic

t = Times(m, off=(0, OFF), at=(64, 400), old=True)     # THEN if y > 2448; old doors on (then.zs)


def found_door(m, x, y, frame, way, fight):
    """The AjarFoundDoor thing (found.zs): the colour door that hangs in `frame` (its line id NOW) from the start
    is a found door; `way` is the sector tag of the way on that keeps its contract (an AjarFoundWay shutter),
    `fight` the room of goes it is in. Put the door itself with ajarmap.door(frame=frame)."""
    m.thing(x, y, FOUND_T, args=(frame, way, fight))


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


first = len(m.polys)
# === A and B, at both times ===================================================================================
t.room((0, 0, 512, 512), floor=0, ceil=192, now=dict(light=190, color=HALL_NOW), then=dict(light=225, color=HALL_THEN))
t.room((0, 528, 512, 1040), floor=0, ceil=192, now=dict(light=190, color=FAR_NOW), then=dict(light=225, color=FAR_THEN))
# S: NOW a shutter (shut.zs) worked from A, held by P in X; THEN the same opening, open
ajartime.shutter(m, S_FACE[0], S_FACE[1], (0, 1), 0, S_TAG)
t.then.room((224, 512, 288, 528), floor=0, ceil=ajartime.SHUT_HIGH, light=200, wall="AJSHUT", ftex="AJTRIMF",
            ctex="AJTRIMF")
for p, q in (((224, 512), (224, 528)), ((288, 512), (288, 528))):
    t.then.line(p, q, mid="AJTRIM", dontpegbottom=True)
ajartime.shutter_plate(m, *PLATE, S_TAG)
# W, NOW in B's north wall: worked from the exit side (whoever is in it when it shuts is put out there)
ajartime.shutter(m, (224, 1056), (288, 1056), (0, -1), 0, W_TAG)
assert m.things[-1]["type"] == ajartime.SHUTTER_T
m.things[-1]["type"] = FOUND_WAY_T
# behind W the passage, and the end of the lab (out of the room's zones)
m.sector(rect(192, 1056, 320, 1184), floor=0, ceil=128, light=200, color=OUT)
m.sector(rect(192, 1184, 320, 1248), floor=0, ceil=128, light=230, color=OUT, ftex="AJTRIMF")
m.line((192, 1184), (320, 1184), special=243, playercross=True)
m.line((192, 1248), (320, 1248), mid="AJEXIT", exact=True)

# the fixed clocked doorway in A's east wall (as the paradox lab's: hung from the start, nailed by the room thing)
for c, colour in ((t.now, HALL_NOW), (t.then, HALL_THEN)):
    c.frame((512, 192), (512, 256), (1, 0), CLOCK, 0, only=CLOCK_ONLY, trim=CLOCK_TRIM, color=colour)
t.clocked(480, 224, 0, frame=CLOCK, n=0)
m.thing(64, 64, PDOX_ROOM_T, args=(K, 0, 0, CLOCK))

# F in A's west wall, at both times; D hangs in it NOW from the start, found
t.frame(F_MOUTH[0], F_MOUTH[1], (-1, 0), F, 0, now=dict(color=HALL_NOW), then=dict(color=HALL_THEN))
ajarmap.door(m, D, 40, 416, frame=F)
found_door(m, 40, 470, F, W_TAG, K)
m.thing(*START, 1, angle=90)

# === X, the booth: D's far side at both times =====================================================================
x_first = len(m.polys)
t.room((768, 0, 1152, 448), floor=0, ceil=160, now=dict(light=200, color=BOOTH_NOW), then=dict(light=225, color=BOOTH_THEN))
t.far(X_MOUTH[0], X_MOUTH[1], (-1, 0), D, 0, now=dict(color=BOOTH_NOW), then=dict(color=BOOTH_THEN))

# === the time doors, the box and the zones ============================================================================
ajartime.hall_door(m, K, 1, (0, 224), (0, 288), (-1, 0), 0, color=HALL_NOW)                       # A NOW, by the box
ajartime.hall_door(m, K, 2, (0, OFF + 224), (0, OFF + 288), (-1, 0), 0, color=HALL_THEN)           # A THEN
ajartime.hall_door(m, K, 3, (0, 752), (0, 816), (-1, 0), 0, color=FAR_NOW)                         # B NOW
ajartime.hall_door(m, K, 4, (928, 448), (992, 448), (0, 1), 0, color=BOOTH_NOW)                    # X NOW
ajartime.hall_door(m, K, 5, (928, OFF + 448), (992, OFF + 448), (0, 1), 0, color=BOOTH_THEN)       # X THEN
x_last = len(m.polys)
m.sector(rect(-400, 160, -208, 352), floor=0, ceil=160, light=210, color=BOX)
ajartime.box_door(m, K, 1, (-208, 224), (-208, 288), (1, 0), 0, color=BOX)
ajartime.zone(m, K, 1, -400, 160, -208, 352, grow=64)
ajartime.anew(m, -398, 256, 0)
ZONES = [(-80, -16, 592, 1040),                         # A and B NOW, with the stubs of F, the doorway, time doors 1 and 3
         (688, -16, 1168, 528),                         # X NOW, with the stubs of its far side and time door 4
         (-80, OFF - 16, 592, OFF + 1056),              # A and B THEN
         (688, OFF - 16, 1168, OFF + 528)]              # X THEN
for z in ZONES:
    ajartime.zone(m, K, 0, *z, goes=True)

# no dead end: from every place a time door on foot (without an earlier self; D hangs in F NOW at the start)
R = {"a_now": (0, 0, 512, 512), "b_now": (0, 528, 512, 1040), "x_now": (768, 0, 1152, 448),
     "a_then": (0, OFF, 512, OFF + 512), "b_then": (0, OFF + 528, 512, OFF + 1040), "x_then": (768, OFF, 1152, OFF + 448)}
ajartime.on_foot("the found door room", R,
                 [("a_now", "a_then", True),            # the clocked doorway
                  ("a_now", "x_now", True),             # D, hung in F NOW from the start
                  ("a_then", "b_then", True)],          # S stands open THEN
                 {"a_now": [(0, 256)], "a_then": [(0, OFF + 256)], "b_now": [(0, 784)], "x_now": [(960, 448)],
                  "x_then": [(960, OFF + 448)]})
for z in ZONES:
    ajartime.covers(m, "the found door room", first, R, zone=z)
# X is entered only through F: what is reached on foot from it, at either time, is X and its recesses
sealed_to(m, x_first, x_first + 1, (688, -16, 1168, 528))
sealed_to(m, x_first + 1, x_first + 2, (688, OFF - 16, 1168, OFF + 528))
# B NOW is reached only through S (NOW and THEN are joined only by the clocked doorway, in A)
assert ZONES[0][3] <= 1040 < 1056, "the way on lies out of the room"

# MODE 6: one body cannot be at S while P holds it. From P through X's mouth, F and on to S's face, running,
# takes more than twice the shutter's shutting (and a shutter that is shutting puts whoever is in it back on A's side).
alone = dist(PLATE, mid(X_MOUTH)) + dist(mid(F_MOUTH), mid(S_FACE))
assert alone >= 2 * SHUT_TICS * RUN, f"P to S is {alone:.0f}, running {alone / RUN:.0f} tics"
WALK_P_TO_S = alone

assert not ajarthen.check_ids(m), ajarthen.check_ids(m)
assert all(y < 400 + OFF / 2 for p in m.polys for _, y in p if y < OFF / 2), "a NOW room lies past half the shift"
assert THEN_ID == 20

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
