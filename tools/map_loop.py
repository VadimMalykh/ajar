"""The loop lab (map LOOP, "Ajar: the loop lab"): MAP=LOOP ./run.sh; MAP=LOOP MODE=n tools/smoke.sh.

MAP30's end as one piece (PLAN.md, "MAP30 'As You Were': the level as designed for its first version", "The end";
"MAP30's end as one piece (the LOOP lab, second shape), as built"), in the times' rules and at the places MAP30 has
them, with a stand-in piece of street before the breach. The parts are tools/ajarend.py's (MAP30 calls the same); the
rules src/zscript/loop.zs (AjarLoop) and src/zscript/flood.zs (AjarFlood), the tests src/zscript/looptest.zs
(LoopTest).

The times: Times(off=(0, 8192), at=AT, before=True, old=True, after=True, after_open=True), as MAP30's. NOW's band is
y -5096..3096 (centred on AT), AFTER's y -13288..-5096. Nothing is built THEN or BEFORE.

  NOW    the true MAP01 (ajarend.true_map01) at MAP01's own place: x 0..1300, y -1532..848. MAP30's town lies east of
         it (x 1536..3800).
  AFTER  the old hall (ajarend.old_hall) with MAP01's (0, 0) at OLD_HALL (2496, -11072): MAP30's safe deposit, the
         hall x 2496..3776, y -11072..-10240, the gallery's west bay (and the breach) at x 2496, y -10360..-10312 at
         160; the vault with it at x 4496..4816.
         The old cell (ajarend.old_cell) at OLD, the watched cell and the capsule (ajarend.watched) at WATCH, the night
         room (ajarend.night) at NIGHT: east of x 6000, out of the town's way.
  The street piece (THE STAND-IN BLOCK below; MAP30's street replaces it): AFTER, west of the safe deposit's front (x
         2480), x 2224..2480, y -10624..-10240, floor 0, open to the sky, Doom's look. Against the front a flight of
         seven steps up 160 (x 2384..2480, y -10608..-10384, northward) to a landing (y -10384..-10288) before the
         breach's mouth. He starts there with a shotgun, a chaingun, a box of shells and a box of bullets beside him; two
         spots up the street where walls are heard to fall (ajarend.slam).
"""
import ajarend as E
import ajarthen
from ajarthen import Times
from udmf import Map, rect

AT = (2300, -1000)          # the AjarThen thing: NOW's band is centred here (MAP30's: a point of its town NOW)
OLD_HALL = (2496, -11072)   # MAP01's (0, 0) of the old hall: MAP30's safe deposit, (2496, -2880) less 8192
OLD = (6000, -8000)         # the old cell's MAP01 (0, 0): x 6000..6256, y -9500..-9244
WATCH = (8000, -8000)       # the watched cell's: x 8000..8256, y -9500..-9244; the capsule south of it to y -9980
NIGHT = (10000, -10400)     # the night room's south-west corner: x 10000..11600, y -10400..-10144

m = Map()
t = Times(m, off=(0, 8192), at=AT, before=True, old=True, after=True, after_open=True)

E.true_map01(m)
E.old_hall(m, *OLD_HALL)
E.old_cell(m, *OLD)
E.watched(m, *WATCH)
E.night(m, *NIGHT)

# === THE STAND-IN BLOCK: a piece of street AFTER before the breach (MAP30's street replaces all of it) ==================
SKY, CEIL = "F_SKY1", 400
STREET = dict(wall="STARTAN3", side=E.STONE, ftex="FLOOR4_8", ctex=SKY, ceil=CEIL, light=160)
FRONT = dict(STREET, wall=E.STONE)                          # what stands against the safe deposit's front: its stone
FRONT_X = OLD_HALL[0] - 16                                  # the safe deposit's front: 16 of wall west of the hall
SX1, SY1, SY2 = FRONT_X - 256, -10624, -10240
STEP_X = FRONT_X - 96                                       # the steps and the landing: x STEP_X..FRONT_X
STEPS_Y = SY1 + 16                                          # seven steps of 32 north from here, up 160
LAND = (STEPS_Y + 7 * 32, STEPS_Y + 7 * 32 + 96)            # the landing, y; the breach's mouth (y -10360..-10312) on it
m.sector(rect(SX1, SY1, STEP_X, SY2), **STREET)
m.sector(rect(STEP_X, SY1, FRONT_X, STEPS_Y), **FRONT)
m.sector(rect(STEP_X, LAND[1], FRONT_X, SY2), **FRONT)
for i in range(7):
    m.sector(rect(STEP_X, STEPS_Y + 32 * i, FRONT_X, STEPS_Y + 32 * (i + 1)), **dict(FRONT, floor=160 * (i + 1) // 7))
m.sector(rect(STEP_X, LAND[0], FRONT_X, LAND[1]), **dict(FRONT, floor=160))
m.thing(SX1 + 80, SY1 + 64, 1, angle=90)                    # the player start, facing north up the street
for (x, y), kind in (((SX1 + 40, SY1 + 120), 2001), ((SX1 + 120, SY1 + 120), 2002),     # a shotgun, a chaingun,
                     ((SX1 + 40, SY1 + 160), 2049), ((SX1 + 120, SY1 + 160), 2048)):   # shells and bullets, boxes
    m.thing(x, y, kind)
E.slam(m, SX1 + 128, SY2 + 1100)                            # down the street: the farther wall
E.slam(m, SX1 + 128, SY2 + 500)                             # ... the nearer
# === end of the stand-in block =========================================================================================

problems = ajarthen.check_ids(m)
assert not problems, problems

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
