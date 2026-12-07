"""The quarter lab (map QUARTER): MAP=QUARTER ./run.sh

A rules and engine lab for MAP28's part 1, "a quarter to" (PLAN.md, "MAP28 "Return to Depot": Vadim's answers, the
test rig, and what the two labs have to show", "The quarter lab (map QUARTER): what it has to show"; and "The
quarter lab (built 2026-12-06)"): no puzzle, the labs' plain Institute look (as the after lab's). One small hall
with a side room, at four times (tools/ajarthen.py, Times(after=True, side=True)):

  AFTER   NOW minus the offset (y - 4096): the hall dead, the clocked door's other leaf in the machine (its far end)
  NOW     the side room alone (y as given): one plain frame, twinned on the 13th
  THEN    the 13th, at night (y + 4096): the time NOW is twinned with; the machine without a frame, the rig bare
  SIDE    the 15th at 11:45 (y + 8192, then.zs T_SIDE): the machine's frame, the rig, the held minute

NOW's coordinates:
  the hall   x -384..384, y 0..1024, ceiling 192 (THEN, AFTER, SIDE). In its south wall the machine's frame (x
             -32..32, out south): SIDE 141 the machine's (Times.machine_frame(when=SIDE): the clocked door only; hung
             there its other leaf is AFTER in 161, its far end); THEN plain wall. AFTER a pocket in front of 161 (x
             -64..64, y 0..48) whose three lines block monsters only (shots and sight go through: point 2).
             RED's frame in its east wall (y 608..672: 122 / 162 / 142), BLUE's in its west wall (y 320..384: 123 /
             163 / 143); RED's far side in its north wall at x -256..-192 (221 / 261 / 241), BLUE's at x 64..128
             (222 / 262 / 242). No colour door's far side NOW (no hall NOW).
  C          a corridor x 192..320, y 1024..1344, ceiling 160, open onto the hall (THEN, AFTER, SIDE)
  R          the rig's room x 336..592, y 1152..1408, ceiling 160, at every time; its doorway from C in its west wall
             (x 320..336, y 1248..1312, head at 112; CALIBRATION over it on C's side). NOW: R alone, the doorway its
             wall.
             The rig's frame in R's east wall (y 1248..1312, out east; Times.rig_frame): SIDE 144 the rig's (the
             clocked door only; hung there its other leaf is THEN in 124, two days back), THEN 124 bare ("not wired").
             The rig's housing round it, its plate over it (RIG 2. REACH: 48 HOURS.), the trays south of it, a calendar
             north of it; a second calendar on R's west wall north of the doorway (seen through the leaf from the
             doorway: the view through a hung door is the other copy as seen from beyond the frame, looking back).
             A plain frame in R's north wall (x 432..496): NOW 105, THEN 125, twinned (the clocked door NOW <-> THEN).
The cast THEN on the 15th (SIDE; tids 501..507, quarter.zs QuarterScene sets them going at the start): an imp, a
demon in mid-stride, a lost soul in mid-charge, a cacodemon in the air, a mancubus, a revenant, a barrel; RED and
BLUE lean by the machine. The player starts AFTER, facing the machine's leaf; the clocked door hangs in the machine
(141 SIDE, its leaf in 161 AFTER) from the start. The checks: src/zscript/quartertest.zs (MODE=1..n tools/smoke.sh).
"""
import ajarmap
import ajarthen
from ajarmap import RED, BLUE
from ajarthen import Times, NOW, THEN, AFTER, SIDE, CO, LA, AR, FC, FA, FR, KC, KA, CLOCK_TRIM
from udmf import Map

m = Map()
import gfx_institute
m.align |= gfx_institute.ALIGNED            # MAP11's walls are laid by where they are
t = Times(m, at=(464, 1280), after=True, side=True)     # the AjarThen thing in R NOW

HALL = (-384, 0, 384, 1024)
POCKET = (-64, 0, 64, 48)                   # AFTER, in front of the machine's far end
C = (192, 1024, 320, 1344)
R = (336, 1152, 592, 1408)
DOORWAY = (320, 1248, 336, 1312)
MACH, REDF, BLUEF, RIG, PLAIN = 101, 102, 103, 104, 105
CAST = dict(imp=501, demon=502, soul=503, caco=504, fatso=505, rev=506, barrel=507)

MACHINE = dict(wall=AR, ftex=FR, ctex=KA, ceil=192)
CORRIDOR = dict(wall=CO, ftex=FC, ctex=KC, ceil=160)
ROOM = dict(wall=LA, ftex=FA, ctex=KA, ceil=160)
# AFTER: Doom's textures by name (the IWAD's), as the after lab's AFTER
MACH_D = dict(wall="TEKGREN2", ftex="FLOOR7_1", ctex="CEIL3_5")
CORR_D = dict(wall="STARTAN3", ftex="FLOOR4_8", ctex="CEIL3_5")
ROOM_D = dict(wall="BROWN1", ftex="FLOOR5_1", ctex="CEIL5_1")
# light: the 15th at a quarter to noon, the 13th at night, AFTER as the after lab's, NOW as dim as ever
LIGHT = {"hall": {THEN: 96, SIDE: 208, AFTER: 144}, "corridor": {THEN: 104, SIDE: 192, AFTER: 128},
         "room": {NOW: 104, THEN: 144, SIDE: 200, AFTER: 112}}
DOOM = {"hall": MACH_D, "corridor": CORR_D, "room": ROOM_D}


def per(kind):
    """A place's differences by time."""
    L = LIGHT[kind]
    return dict(now=dict(light=L.get(NOW, 104)), then=dict(light=L[THEN]), side=dict(light=L[SIDE]),
                after=dict(DOOM[kind], light=L[AFTER]))


# --- the hall: THEN (the 13th), SIDE (the 15th) whole; AFTER round the pocket ---------------------------------------
t.room(HALL, **MACHINE, **per("hall"), only=(THEN, SIDE))
px0, py0, px1, py1 = POCKET
for box in ((-384, py1, 384, 1024), (-384, py0, px0, py1), (px1, py0, 384, py1), POCKET):
    t.after.room(box, **dict(MACHINE, **MACH_D), light=LIGHT["hall"][AFTER])
for a, b in (((px0, py0), (px0, py1)), ((px0, py1), (px1, py1)), ((px1, py1), (px1, py0))):
    t.after.line(a, b, blockmonsters=True)
t.machine_frame((-32, 0), (32, 0), (0, -1), MACH, when=SIDE)         # 141 SIDE, 161 AFTER
t.frame((384, 672), (384, 608), (1, 0), REDF, only=(THEN, AFTER, SIDE))         # 122, 162, 142
t.frame((-384, 384), (-384, 320), (-1, 0), BLUEF, only=(THEN, AFTER, SIDE))     # 123, 163, 143
t.far((-256, 1024), (-192, 1024), (0, 1), RED, now=False, target=t.side.fid(REDF))       # 221, 261, 241
t.far((64, 1024), (128, 1024), (0, 1), BLUE, now=False, target=t.side.fid(BLUEF))       # 222, 262, 242

# --- C, the doorway, R ----------------------------------------------------------------------------------------------
PROBE_TAG = 900      # C AFTER: a sector the engine freeze probe moves (quartertest.zs MODE 3); nothing else uses it
t.room(C, **CORRIDOR, **dict(per("corridor"), after=dict(per("corridor")["after"], id=PROBE_TAG)), only=(THEN, AFTER, SIDE))
t.room(DOORWAY, **dict(ROOM, ceil=112), **per("room"), only=(THEN, AFTER, SIDE))
t.room(R, **ROOM, **per("room"))
t.rig_frame((592, 1312), (592, 1248), (1, 0), RIG, bare_trim=("AJTRIM", "AJTRIMF"))     # 144 SIDE, 124 THEN
t.frame((432, 1408), (496, 1408), (0, 1), PLAIN, only=(NOW, THEN))                     # 105 NOW, 125 THEN

# the rig's things (tools/gfx_quarter.py): on R's east wall, south to north: the trays (y 1152..1216), the housing's
# side (1216..1248), the frame, its plate over it (the mouth's upper), the housing's side (1312..1344), a calendar
# (1344..1408); on its west wall, north of the doorway, the second calendar (1312..1344). The 15th's (5) and the
# 13th's (3): on the 13th the housing is open, its cables coiled, the plate the same.
import gfx_quarter as GQ
for c in (t.side, t.then):
    d = 5 if c.side else 3
    for (y1, y2), tex in (((1152, 1216), GQ.TRAYS), ((1216, 1248), GQ.SIDE_S), ((1312, 1344), GQ.SIDE_N),
                          ((1344, 1408), GQ.CAL_A)):
        c.cut((592, y2), (592, y1))
        c.line((592, y2), (592, y1), mid=f"{tex}{d}", exact=True)
    c.line((592, 1312), (592, 1248), upper=f"{GQ.PLATE}{d}")
    c.cut((336, 1312), (336, 1344))
    c.line((336, 1312), (336, 1344), mid=f"{GQ.CAL_B}{d}", exact=True)
    c.line((320, 1312), (320, 1248), upper=GQ.SIGN)          # CALIBRATION, over the doorway on C's side

# --- things ---------------------------------------------------------------------------------------------------------
t.after.thing(0, 320, 1, angle=270)                                    # the player, AFTER, facing the machine's leaf
t.clocked(0, 60, 90, frame=t.side.fid(MACH), when=SIDE)                # hung in the machine from the start
for x, colour in ((-256, RED), (256, BLUE)):                           # leaning by the machine on the 15th
    ajarmap.door(m, colour, *t.side.P((x, 64)), angle=90)
for x, y, kind in ((-96, 360, 2001), (-64, 360, 2008), (96, 360, 2003), (128, 360, 2010), (160, 360, 2010)):
    t.after.thing(x, y, kind)                                          # a shotgun, shells, a rocket launcher, rockets
# the cast on the 15th (quarter.zs QuarterScene: what each is doing at 11:45)
for (x, y, kind, angle, z), tid in zip(((256, 352, 3001, 180, 0), (-224, 960, 3002, 270, 0), (128, 560, 3006, 225, 24),
                                        (96, 950, 3005, 270, 24), (-256, 640, 67, 0, 0), (-288, 280, 66, 315, 0),
                                        (-96, 480, 2035, 0, 0)), CAST.values()):
    t.side.thing(x, y, kind, angle=angle, id=tid, skill=1, **({"height": z} if z else {}))

problems = ajarthen.check_ids(m)
assert not problems, problems

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
