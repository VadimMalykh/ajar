"""The slow hall lab (map SLOW): MAP=SLOW ./run.sh

A rules and engine lab for MAP34's end (PLAN.md, "MAP34: Vadim's choice of 2026-12-08", "The slow hall lab (map SLOW):
what it has to show"; and "The slow hall lab (built 2026-12-08)"): no goes, one time, the fist only. A hall in which
monsters and missiles run one tic in four (src/zscript/slow.zs: AjarSlow, the zone; AjarSlowZone, the rule), a
corridor round it that runs as ever, three monsters in cages on the hall's edges. The checks:
src/zscript/slowtest.zs (MODE=1..n tools/smoke.sh).

  the hall    x 0..1280, y 0..512, ceiling 256, the zone (sector tag ZONE_TAG, factor 4): a cool blue light of its
              own (the surfaces tinted, light 160 against the corridor's 192). A pillar x 544..608, y 288..352 (the
              Revenant's missile is led round it). Marks on its floor: a ruler across the Cyberdemon's line (y 224..288)
              at x 256, 512, 768, 1024 (16 wide); the Mancubus's lane, a strip y 184..200 from x 640 to 1088 (the walk
              across its volley). On its south wall at x 448..512 the Revenant's mark (a lamp panel).
  the cages   lines that block monsters and the player (shots and sight pass), bars on them; part of the zone:
              the Cyberdemon's x -160..0, y 128..384 (west end); the Revenant's x 320..448, y 512..608 (north side);
              the Mancubus's x 768..960, y -128..0 (south side).
  RED         its frame in the hall's east wall (y 224..288, out east, 102; its recess and stub in the zone), RED leaning
              by it at (1232, 368); its far side in the corridor's north wall at x 1440..1504 (201, out north): what
              comes out of it flies south down the east corridor.
  doorways    four, 128 wide, through the hall's long walls at x 64..192 and 1088..1216 (north and south), not slow.
  corridor    round it all: x -320..1536, y -288..768, 128 wide, ceiling 128. Health in it: four medikits at its
              corners, two stimpacks. The player starts in its south part at (1152, -224), facing the south-east
              doorway.
"""
import ajarmap
from ajarmap import RED
from udmf import Map

m = Map()

ZONE_TAG = 430                  # the zone's sectors (slow.zs AjarSlow args[0])
FACTOR = 4                      # one tic in four (args[1])
SLOW_T = 20430                  # AjarSlow (src/mapinfo.txt)
ZONE_COLOR = 0xB4C8FF           # the zone's tint (surfaces only: a door keeps its own colour)
HALL = (0, 0, 1280, 512)
PILLAR = (544, 288, 608, 352)
CAGES = {"cyber": (-160, 128, 0, 384), "rev": (320, 512, 448, 608), "fat": (768, -128, 960, 0)}
# the cage's mouth on the hall: from, to
MOUTHS = {"cyber": ((0, 128), (0, 384)), "rev": ((320, 512), (448, 512)), "fat": ((768, 0), (960, 0))}
# the cast: kind, where, facing, tid (slowtest.zs SlowTest.CAST: the same)
CAST = {"cyber": (16, (-80, 256), 0, 431), "rev": (66, (384, 560), 270, 432), "fat": (67, (864, -64), 90, 433)}
DOORWAYS = [(64, -160, 192, 0), (1088, -160, 1216, 0), (64, 512, 192, 640), (1088, 512, 1216, 640)]
CORRIDOR = [(-320, -288, 1536, -160), (-320, 640, 1536, 768), (-320, -160, -192, 640), (1408, -160, 1536, 640)]
REDF = 102
RED_MOUTH = ((1280, 224), (1280, 288))
RED_FAR = ((1440, 768), (1504, 768))
RULER = [(x, 224, x + 16, 288) for x in (256, 512, 768, 1024)]
LANE = (640, 184, 1088, 200)
WALL_MARK = ((448, 0), (512, 0))

ZONE = dict(ceil=256, light=160, color=ZONE_COLOR, id=ZONE_TAG)
OPEN = dict(ceil=128, light=192)

# --- the hall, the cages, RED's frame: the zone --------------------------------------------------------------------
features = [(PILLAR, dict(floor=256))] + [(r, dict(ftex="AJRUG")) for r in RULER + [LANE]]
ajarmap.shaped(m, HALL, features, **ZONE)
for name, box in CAGES.items():
    x1, y1, x2, y2 = box
    m.sector([(x1, y1), (x1, y2), (x2, y2), (x2, y1)], **ZONE)
    m.line(*MOUTHS[name], blockmonsters=True, blockplayers=True, mid="MIDBARS1", midboth=True, dontpegbottom=True)
ajarmap.recess(m, *RED_MOUTH, (1, 0), 0, REDF, ajarmap.far_id(RED), color=ZONE_COLOR, tag=ZONE_TAG)
m.cut(*WALL_MARK)
m.line(*WALL_MARK, mid="LITE3", exact=True)

# --- the doorways and the corridor: as ever -------------------------------------------------------------------------
for x1, y1, x2, y2 in DOORWAYS + CORRIDOR:
    m.sector([(x1, y1), (x1, y2), (x2, y2), (x2, y1)], **OPEN)
ajarmap.recess(m, *RED_FAR, (0, 1), 0, ajarmap.far_id(RED), REDF, far_colour=RED)

# --- things ---------------------------------------------------------------------------------------------------------
m.thing(1152, -224, 1, angle=90)                                       # the player, facing the south-east doorway
m.thing(640, 64, SLOW_T, args=(ZONE_TAG, FACTOR))
for kind, (x, y), angle, tid in CAST.values():
    m.thing(x, y, kind, angle=angle, id=tid, skill=1)
ajarmap.door(m, RED, 1232, 368, angle=180)
for x, y in ((-256, -224), (1472, -224), (-256, 704), (1472, 704)):
    m.thing(x, y, 2012)                                                # medikits
for x, y in ((448, -224), (448, 704)):
    m.thing(x, y, 2011)                                                # stimpacks

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
