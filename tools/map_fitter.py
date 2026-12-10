"""The fitter's lab (map FITTER): MAP=FITTER ./run.sh

The skeleton of MAP29's puzzle (PLAN.md, MAP29), in stock walls: the player makes the building's lines from three
blanks. Three rules beside the blank door's (src/zscript/blank.zs; the lab BLANK): a fitter's PATTERN, where a blank is
cut and nothing ever hangs, with a plate that gives the blank its colour or none (ajarmap.pattern); a BAY, a frame
that takes only the door its plate names and the level's way-out door (ajarmap.bay); and a third blank, BLANK III.
And the fitters' rack: three door stands (ajarmap.rack), where a door is put down. The rules are
src/zscript/fitter.zs, the tests src/zscript/fittertest.zs (MODE=1..n), the model tools/fitter_solve_check.py.

  the shop     x -320..640, y 0..496, ceiling 160 (region "shop"). The player starts at (384, 96) facing north.
               BLANK I, II and III lean on the south wall at x 96, 224, 544. Pattern 150 (plain) in the east wall
               (y 192..256). The wicket, a squeeze in the north wall (x 128..176), into the hall. From the north
               wall (x -256..-128) a stair of 16 steps rises 256 to
  the roof     x -320..0, y 1024..1232, floor 256 (region "shop": walked both ways). Its east edge is a drop of 96
               into
  the gallery  x 0..768, y 1024..1216, floor 160 (region "gallery"). Pattern 152 (BLUE) and bay 104 (plain) in its
               north wall; a squeeze in the north wall (x 64..112) into a passage and six steps up west to the roof
               (empty hands only). Along its south side a railing with one gap (x 320..448): a drop of 160 into
  the hall     x 0..768, y 512..1024, floor 0 (region "hall"). Pattern 151 (RED) and bay 102 (BLUE) in its west
               wall. Its east side a railing with a gap (y 704..832): a drop of 192 into the well of
  the lobby    the well x 768..1024, y 576..944, floor -192; an open stair (64 wide, y 512..576, its foot x 768..832)
               up east from it to
               the ledge x 1024..1600, y 512..1024, floor 0; one region ("lobby"), walked both ways with a door. The
               service stair (80 wide, y 944..1024, its foot x 976..1024) up west from the well to a squeeze into the hall (x 768,
               y 960..1008): empty hands only. On the ledge: the rack of three stands (301, 302, 303) in the north
               wall; bay 105 (RED) in the east wall (y 576..640); a steel door (y 768..832) into
  the vault    x 1616..1872, y 672..928 (region "vault"), VIOLET leaning there. The steel door opens for good by
  the bench    a booth off the shop's south wall, x -224..-32, y -128..0, marked CLOCK (region "bench"): its switch.
  the night    ajarmap.way_home for VIOLET (no grille, no only), x -1024..-704, y 256..512 (region "night"); a hall
  room         (x -960..-320, y 160..256) joins its south wall to the shop's west wall, walked with a door.
No monsters and no other doors (the tests make their own, and take a BLUE door from a closet nobody reaches, its far
side in the vault's east wall).
"""
import ajarmap
from ajarmap import RED, BLUE, VIOLET, PLAIN_DOOR
from udmf import Map, rect

BLANK1, BLANK2, BLANK3 = ajarmap.BLANKS
SHOP = (-320, 0, 640, 496)
ROOF = (-320, 1024, 0, 1232)
GALLERY = (0, 1024, 768, 1216)
HALL = (0, 512, 768, 1024)
WELL = (768, 576, 1024, 944)
LEDGE = (1024, 512, 1600, 1024)
VAULT = (1616, 672, 1872, 928)
BENCH = (-224, -128, -32, 0)
NIGHT = (-1024, 256)
GAP = (320, 448)                 # the gallery's drop into the hall
WELL_GAP = (704, 832)            # the hall's drop into the well
UP, ROOF_Z, DOWN = 160, 256, -192
TALL = 384
VAULT_TAG = 40                   # the steel door's sector
WALL = "STONE2"
LOOK = dict(wall=WALL, light=192)

m = Map()


def railing(a, b):
    m.line(a, b, mid="AJGRIL", midboth=True, blocking=True, wrapmidtex=True)


# --- the shop, the bench, the wicket ----------------------------------------------------------------------------
m.sector(rect(*SHOP), ceil=160, **LOOK)
m.thing(384, 96, 1, angle=90)
for x, kind in ((96, BLANK1), (224, BLANK2), (544, BLANK3)):
    m.thing(x, 40, ajarmap.DOOR_T, angle=90, args=(0, kind, 0, 0))
ajarmap.pattern(m, (640, 192), (640, 256), (1, 0), 0, 150, None, wall=WALL)
ajarmap.squeeze(m, (128, 496), (176, 496), (0, 1), 0)
m.thing(-256, 448, 2028)
m.thing(576, 448, 2028)
m.sector(rect(*BENCH), ceil=128, wall=WALL, light=176)
m.line((BENCH[0], 0), (BENCH[2], 0), upper="AJBNCH")                       # CLOCK over the booth (gfx_fitter)
m.cut((-160, BENCH[1]), (-96, BENCH[1]))
m.line((-96, BENCH[1]), (-160, BENCH[1]), special=11, args=(VAULT_TAG, 16), playeruse=True, mid="AJLEVR", exact=True)

# --- the stair, the roof, the gallery ---------------------------------------------------------------------------
m.sector(rect(-256, 496, -128, 512), ceil=160, **LOOK)
ajarmap.stairs(m, (-256, 512), (-128, 512), (0, 1), 0, ROOF_Z, steps=16, depth=32, ceil=TALL, **LOOK)
m.sector(rect(*ROOF), floor=ROOF_Z, ceil=TALL, **LOOK)
m.sector(rect(*GALLERY), floor=UP, ceil=TALL, wall=WALL, light=200)
ajarmap.pattern(m, (448, 1216), (512, 1216), (0, 1), UP, 152, BLUE, wall=WALL)
ajarmap.bay(m, (608, 1216), (672, 1216), (0, 1), UP, 104, PLAIN_DOOR)
m.cut((GAP[0], 1024), (GAP[1], 1024))
for a, b in ((0, GAP[0]), (GAP[1], 768)):
    railing((a, 1024), (b, 1024))
#     the way back for empty hands: a squeeze, a passage, six steps up west to the roof
ajarmap.squeeze(m, (64, 1216), (112, 1216), (0, 1), UP)
m.sector(rect(0, 1232, 128, 1296), floor=UP, ceil=288, wall=WALL, light=160)
ajarmap.stairs(m, (0, 1232), (0, 1296), (-1, 0), UP, ROOF_Z - UP, steps=6, depth=32, ceil=TALL, wall=WALL, light=160)
m.sector(rect(-320, 1232, -192, 1296), floor=ROOF_Z, ceil=TALL, wall=WALL, light=160)

# --- the hall ----------------------------------------------------------------------------------------------------
m.sector(rect(*HALL), ceil=TALL, wall=WALL, light=184)
ajarmap.pattern(m, (0, 608), (0, 672), (-1, 0), 0, 151, RED, wall=WALL)
ajarmap.bay(m, (0, 832), (0, 896), (-1, 0), 0, 102, BLUE)
m.thing(64, 576, 2028)
m.thing(704, 576, 2028)

# --- the lobby: the well, the open stair, the ledge, the service stair --------------------------------------------
m.sector(rect(*WELL), floor=DOWN, ceil=TALL, wall=WALL, light=160)
#     the open stair: its foot (64 of the well's floor) and eight steps of 24 up east to the ledge
m.sector(rect(768, 512, 832, 576), floor=DOWN, ceil=TALL, wall=WALL, light=168)
ajarmap.stairs(m, (832, 512), (832, 576), (1, 0), DOWN, -DOWN, steps=8, depth=24, ceil=TALL, wall=WALL, light=168)
#     the service stair: its foot (48) and eight steps of 24 up west to the squeeze
m.sector(rect(976, 944, 1024, 1024), floor=DOWN, ceil=TALL, wall=WALL, light=150)
ajarmap.stairs(m, (976, 944), (976, 1024), (-1, 0), DOWN, -DOWN, steps=8, depth=24, ceil=TALL, wall=WALL, light=150)
ajarmap.squeeze(m, (768, 960), (768, 1008), (1, 0), 0)
m.cut((768, WELL_GAP[0]), (768, WELL_GAP[1]))
for a, b in ((512, WELL_GAP[0]), (WELL_GAP[1], 944)):
    railing((768, a), (768, b))                                             # the hall's rail over the well
railing((1024, 576), (1024, 1024))                                          # the ledge's
m.sector(rect(*LEDGE), ceil=TALL, wall=WALL, light=184)
ajarmap.rack(m, (1024, 1024), (1600, 1024), (0, 1), 0, (301, 302, 303), ceil=TALL, wall=WALL, light=184)
ajarmap.bay(m, (1600, 576), (1600, 640), (1, 0), 0, 105, RED)
ajarmap.steel(m, (1600, 768), (1600, 832), (1, 0), 0, VAULT_TAG)
m.sector(rect(*VAULT), ceil=128, wall=WALL, light=176)
ajarmap.door(m, VIOLET, 1800, 800, angle=180)
#     for the tests only (fittertest.zs: a bay takes an ordinary door of its colour): a BLUE door shut in a closet that
#     nobody reaches, its far side in the vault's east wall. Not in the PUZZLE: no way to it
ajarmap.recess(m, (1872, 768), (1872, 832), (1, 0), 0, ajarmap.far_id(BLUE), ajarmap.HOME, far_colour=BLUE)
m.sector(rect(2000, 672, 2064, 736), ceil=128, wall=WALL, light=96)
ajarmap.door(m, BLUE, 2032, 704, angle=180)
m.thing(1400, 960, 2028)
m.thing(1700, 720, 2028)

# --- the night room and its hall ---------------------------------------------------------------------------------
ajarmap.way_home(m, *NIGHT, VIOLET)
m.sector(rect(-960, 160, -320, 256), ceil=128, wall=WALL, light=176)

PUZZLE = dict(
    start="shop", goal="exit", complete=True, home_frame=ajarmap.HOME,
    names={**ajarmap.NAMES, BLANK1: "BLANK I", BLANK2: "BLANK II", BLANK3: "BLANK III"},
    walk=[("shop", "bench"), ("bench", "shop"), ("shop", "night"), ("night", "shop"),
          ("shop", "gallery"),                                  # the drop from the roof
          ("gallery", "shop", "", "squeeze"),                   # the way back for empty hands
          ("gallery", "hall"), ("hall", "lobby"),               # the two drops
          ("hall", "shop", "", "squeeze"), ("shop", "hall", "", "squeeze"),     # the wicket
          ("lobby", "hall", "", "squeeze"),                     # the service stair
          ("lobby", "vault", "t"), ("vault", "lobby", "t")],
    keys={"t": "bench"},
    frames={150: "shop", 151: "hall", 152: "gallery", 104: "gallery", 102: "hall", 105: "lobby",
            ajarmap.HOME: "night"},
    patterns={150: None, 151: RED, 152: BLUE},
    only={104: (PLAIN_DOOR, VIOLET), 102: (BLUE, VIOLET), 105: (RED, VIOLET)},
    stands={301: "lobby", 302: "lobby", 303: "lobby"},
    doors={VIOLET: dict(home="night", lean="vault"),
           BLANK1: dict(blank=True, lean="shop"), BLANK2: dict(blank=True, lean="shop"),
           BLANK3: dict(blank=True, lean="shop")},
)

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
