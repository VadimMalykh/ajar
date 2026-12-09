"""The manned room lab (map CREW, "Ajar: the manned room lab"): MAP=CREW ./run.sh

A rules lab for MAP34's manned room (PLAN.md, "The manned room lab (map CREW): what it has to show" and "The
manned room lab (built 2026-12-08)"): a room of goes with a limit of goes and posts, each held in a go by a real
self (the player or an earlier self) or else by a figure of the player's later self; the rules are
src/zscript/crew.zs, the tests src/zscript/crewtest.zs (MAP=CREW MODE=1, 3..8 tools/smoke.sh). NOW only, plain
colours, no look, no monsters; the player has the fist only (crew.zs takes the rest at the first tic).

One room of goes (fight 1), from south to north:
  N (x 0..640, y 0..448), where the room is first come into (the player starts at (256, 64) facing north);
  the trench (x 0..512, y 448..768, floor -96) with the bridge B1 (x 192..320), down (floor -80) in setting 0 of
    the cause (tid 31, sector tag 11) and up (floor 0) in setting 1;
  M (x 0..512, y 768..960), beyond the bridge; in its north wall the shutter S2 (x 224..288, tag 21) and the
    booth's window (x 368..432, sill 32);
  the gallery (x 512..640, y 448..960, floor 64) along the east side of the trench and M, too high to climb from
    N, the trench or M; on its east wall the lever L1 (y 784..848) and time door 1 (y 880..944), from which the
    box is left; three steps (y 960..1056, floors 48, 32, 16) down north into F;
  F: Fw (x 0..352, y 976..1056) behind S2, the booth (x 368..448, y 976..1040) with S2's plate P2 at (408, 1008),
    open east onto the strip (x 448..512, y 976..1056), and Fn (x 0..640, y 1056..1280) with time door 2 in its
    west wall (y 1120..1184) and the way on W (x 448..512, y 1280..1296, tag 22) in its north wall; behind W the
    exit.
  Time doors 3 (the trench's west wall, at its floor) and 4 (N's west wall); the box east of the gallery (x
  784..976, y 816..1008) with the plate that forgets.
Posts: post 1 on the gallery at L1 (604, 816), facing the lever, 0:03 to 0:12, its act the cause's lever at 0:05;
post 2 on P2, facing the window, 0:08 to 0:16, no act. The limit: 3 goes.
"""
import ajartime
from map_pdox import pdox_shutter, PDOX_CAUSE_T, PDOX_ROOM_T
from udmf import Map, rect

m = Map()
HALL, BRIDGE, TRENCH, BOX = 0xD4D8DC, 0xA8C0E0, 0x9C9890, 0xFFE8C0
GALLERY, BOOTH, FAR, OUT = 0xDCE8D4, 0xE8DCD0, 0xE0E4D8, 0xE0F0D8

CREW_ROOM_T, POST_T, CREW_WAY_T = 20440, 20441, 20442     # src/mapinfo.txt (crew.zs)
K = 1                               # the room's fight number
LIMIT = 3                           # goes the minute holds
CAUSE, CAUSE_TAG = 31, 11           # B1's cause: its tid and B1's sector tag
S2, WAY = 21, 22                    # the shutter's and the way on's sector tags
GAL = 64                            # the gallery's floor
START = (256, 64)
SPOT1, SPOT2 = (604, 816), (408, 1008)          # the posts' middles (post 2's is P2)
POST1 = dict(frm=3, to=12, act=5)               # seconds of the go's clock
POST2 = dict(frm=8, to=16)
POST1_B, POST2_B = dict(POST1, to=7), dict(POST2, frm=10)      # the second setting (crewtest.zs MODE 5 sets it)
L1 = ((640, 784), (640, 848))       # the lever, on the gallery's east wall
DOOR1 = ((640, 880), (640, 944))    # time door 1, the box's way out, on the same wall
BOXR = (784, 816, 976, 1008)
BOX_MOUTH = (784, 912)

# --- the hall ----------------------------------------------------------------------------------
first = len(m.polys)
m.sector(rect(0, 0, 640, 448), floor=0, ceil=256, light=192, color=HALL)                      # N
m.sector(rect(0, 448, 192, 768), floor=-96, ceil=256, light=168, color=TRENCH)                # the trench, west of B1
m.sector(rect(192, 448, 320, 768), floor=-80, ceil=256, light=192, color=BRIDGE, id=CAUSE_TAG,  # B1, down
         raw={"user_floors": 1, "user_f0": -80, "user_f1": 0})
m.sector(rect(320, 448, 512, 768), floor=-96, ceil=256, light=168, color=TRENCH)              # ... east of B1
m.sector(rect(0, 768, 512, 960), floor=0, ceil=256, light=192, color=HALL)                    # M
m.sector(rect(512, 448, 640, 960), floor=GAL, ceil=256, light=216, color=GALLERY)             # the gallery
for i, (y1, fl) in enumerate(((960, 48), (992, 32), (1024, 16))):                            # its steps down into F
    m.sector(rect(512, y1, 640, y1 + 32), floor=fl, ceil=224, light=200, color=GALLERY)
m.sector(rect(0, 976, 352, 1056), floor=0, ceil=192, light=192, color=FAR)                    # Fw, behind S2
m.sector(rect(368, 976, 448, 1040), floor=0, ceil=128, light=216, color=BOOTH)                # the booth
m.sector(rect(448, 976, 512, 1056), floor=0, ceil=192, light=192, color=FAR)                  # the strip before it
m.sector(rect(0, 1056, 640, 1280), floor=0, ceil=192, light=192, color=FAR)                   # Fn
# S2 in M's north wall, worked from M; its plate P2 in the booth, seen from M through the window
ajartime.shutter(m, (224, 960), (288, 960), (0, 1), 0, S2)
ajartime.shutter_plate(m, *SPOT2, S2)
from map_pdox import gate_window
win = gate_window(m, (368, 960), (432, 960), (0, 1), 0)
# L1: the cause's lever, live NOW (a lever that works at every time, ajarthen.LIVE)
m.cut(*L1)
m.line(*L1, special=130, args=(CAUSE,), playeruse=True, repeatspecial=True, mid="AJTHL3", exact=True,
       dontpegbottom=True)
m.thing(480, 32, PDOX_CAUSE_T, id=CAUSE, args=(2, CAUSE_TAG, 0, 0, 0))
# the shift NOW to THEN (ajarthen.Times' thing): nothing is built THEN, but then.zs moves a cause's sectors only on a
# map that has one
m.thing(96, 32, 20180, args=(0, 4096))
# the room's things: a room of goes with the paradox lab's causes (AjarPdoxRoom), and a manned room
m.thing(64, 32, PDOX_ROOM_T, args=(K, 0, 0, 0, 0))
m.thing(32, 32, CREW_ROOM_T, args=(K, LIMIT, WAY, 1))            # (1: the fist only)
m.thing(*SPOT1, POST_T, angle=0, args=(K, POST1["frm"], POST1["to"], CAUSE, POST1["act"]))
m.thing(*SPOT2, POST_T, angle=270, args=(K, POST2["frm"], POST2["to"], 0, 0))
m.thing(*START, 1, angle=90)
# W, worked from the exit side (as the paradox lab's way on), and behind it the exit
pdox_shutter(m, (448, 1296), (512, 1296), (0, -1), 0, WAY, CREW_WAY_T)
m.sector(rect(416, 1296, 544, 1424), floor=0, ceil=128, light=200, color=OUT)
m.sector(rect(416, 1424, 544, 1488), floor=0, ceil=128, light=230, color=OUT, ftex="AJTRIMF")
m.line((416, 1424), (544, 1424), special=243, playercross=True)
m.line((416, 1488), (544, 1488), mid="AJEXIT", exact=True)

# --- the time doors, the box and the zones --------------------------------------------------------
ajartime.hall_door(m, K, 1, *DOOR1, (1, 0), GAL, color=GALLERY)
ajartime.hall_door(m, K, 2, (0, 1120), (0, 1184), (-1, 0), 0, color=FAR)
ajartime.hall_door(m, K, 3, (0, 576), (0, 640), (-1, 0), -96, color=TRENCH)
ajartime.hall_door(m, K, 4, (0, 192), (0, 256), (-1, 0), 0, color=HALL)
m.sector(rect(*BOXR), floor=0, ceil=160, light=210, color=BOX)
ajartime.box_door(m, K, 1, (784, 880), (784, 944), (-1, 0), 0, color=BOX)
ajartime.zone(m, K, 1, *BOXR, grow=64)
ajartime.anew(m, 974, 912, 180)
ZONE = (-80, -16, 712, 1280)        # the hall, the stubs of its time doors; not W (y 1280..1296) nor the exit
ajartime.zone(m, K, 0, *ZONE, goes=True)
assert ZONE[2] < BOXR[0] - 64, "the hall's zone and the box's overlap"

# --- checks --------------------------------------------------------------------------------------
R = {"near": (0, 0, 640, 448), "trench": (0, 448, 512, 768), "middle": (0, 768, 512, 960),
     "gallery": (512, 448, 640, 960), "steps": (512, 960, 640, 1056), "farW": (0, 976, 352, 1056),
     "booth": (368, 976, 448, 1040), "strip": (448, 976, 512, 1056), "farN": (0, 1056, 640, 1280)}
# no dead end: from every place a time door on foot, with B1 down and S2 shut (drops one way)
ALWAYS = [("near", "trench"), ("middle", "trench"), ("gallery", "middle"), ("gallery", "trench"),
          ("gallery", "steps", True), ("steps", "farN", True), ("steps", "strip"), ("farN", "farW", True),
          ("farN", "strip", True), ("strip", "booth", True)]
DOORS = {"gallery": [(640, 912)], "farN": [(0, 1152)], "trench": [(0, 608)], "near": [(0, 224)]}
ajartime.on_foot("the manned room", R, ALWAYS, DOORS)
ajartime.covers(m, "the manned room", first, R, zone=ZONE)
assert ajartime.sealed(m, win), "something walks into the booth's window"


def reach(frm, links):
    nxt = {r: set() for r in R}
    for a, b, *both in links:
        nxt[a].add(b)
        if both and both[0]:
            nxt[b].add(a)
    seen, todo = {frm}, [frm]
    while todo:
        for q in nxt[todo.pop()] - seen:
            seen.add(q)
            todo.append(q)
    return seen


# the gallery and the booth are not reached from N on foot, even with B1 up (S2 is held from the booth)
from_n = reach("near", ALWAYS + [("near", "middle", True)])
assert not {"gallery", "steps", "booth"} & from_n, from_n
# ... and with S2 open the far side is (go 1's way)
assert "farN" in reach("near", ALWAYS + [("near", "middle", True), ("middle", "farW", True)])
# the walls are walls: no step of 24 or less up to the gallery from N, the trench or M; the trench no gap to run
# across (it is 320 long, B1 its only way over)
assert GAL > 24 + 24 and 768 - 448 >= 256

# times, at the tests' walking pace (8 a tic; Doom's walk is 8.3, its run 16.7)
WALK = 8 * 35
MOVE = 64 / 35                      # a cause's sectors move over 64 tics (then.zs MOVE_TICS)
SHUT_TICS = 12 / 35                 # a shutter opens over 12 (shut.zs TICS)
walk = ajartime.walk
d1 = 16 + 16 + walk((640, 912), SPOT1)          # the box's door, the recesses, the spot
d12 = walk(SPOT1, (560, 1040), (480, 1008), SPOT2)      # post 1 to post 2: down the steps, the strip, the booth
d2 = 16 + 16 + walk((640, 912), (560, 1040), (480, 1008), SPOT2)
go1 = walk((256, 448), (256, 1000))             # go 1: from B1's south end over B1 and M through S2
for name, (p1, p2) in (("the first setting", (POST1, POST2)), ("the second setting", (POST1_B, POST2_B))):
    assert d1 / WALK <= p1["frm"] - 1, f"{name}: post 1 is {d1 / WALK:.1f}s from the box"
    assert d2 / WALK <= p2["frm"] - 1, f"{name}: post 2 is {d2 / WALK:.1f}s from the box"
    up = p1["act"] + MOVE                       # B1 up
    through = up + go1 / WALK                   # go 1, waiting at B1's south end, at S2 at a walk (there it
    # waits for S2 if it comes sooner), and through it two seconds before post 2's end at least
    assert max(through, p2["frm"] + SHUT_TICS) + 2 <= p2["to"], f"{name}: go 1 is through S2 at {through:.1f}s"
# one self, both posts (the second setting): post 1 to post 2 in the gap, a second to spare
assert d12 / WALK <= POST2_B["frm"] - POST1_B["to"] - 1, f"post 1 to post 2 is {d12 / WALK:.1f}s"
# and in the first setting not: the spans overlap
assert POST2["frm"] < POST1["to"]
# go 1 leaves by time door 2 (Fn) and go 2 by time door 1 beside its post, out of each other's way
assert walk(SPOT1, (640, 912)) < 160

if __name__ == "__main__":
    import sys
    print(f"box to post 1 {d1:.0f} ({d1 / WALK:.1f}s), to post 2 {d2:.0f} ({d2 / WALK:.1f}s), post 1 to post 2 "
          f"{d12:.0f} ({d12 / WALK:.1f}s), go 1 B1 to S2 {go1:.0f} ({go1 / WALK:.1f}s)", file=sys.stderr)
    sys.stdout.write(m.textmap())
