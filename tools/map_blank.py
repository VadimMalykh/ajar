"""The blank door lab (map BLANK): MAP=BLANK ./run.sh

A lab for the blank door (PLAN.md, "New doors in maps 8 to 13", B: MAP08; "The
blank door lab"): an unpainted door that has no far side until it is first put
to an empty plain frame. That frame becomes its far side for good (it is
"spent": a far side, which takes no door), the door stays in the hand, and from
then on it is a colour door whose far side is that frame. A frame with a paint
plate beside it (AjarBlankPaint) gives the door its colour as well. The rule is
src/zscript/blank.zs; the tests src/zscript/blanktest.zs (MODE=1..5).

  the shop     x 0..768, y 0..512, ceiling 160 (region "shop"). The player
               starts at (384, 96) facing north. BLANK I leans at (160, 40),
               BLANK II at (608, 40), on the south wall. Frame 101 in the north
               wall (x 352..416), frame 102 in the west wall (y 192..256). On
               the east side stairs (y 192..320) rise 128 to
  the gallery  x 1024..1280, y 0..512, floor 128, ceiling 288 (region "shop":
               walked both ways). Frame 103 in its north wall (x 1120..1184),
               frame 104 in its east wall (y 224..288): the painting frame, a
               VIOLET plate on the wall beside it (y 304..336). Its south side is
               a railing with a gap 128 wide (x 1088..1216): a drop of 128 into
  the pit      x 960..1408, y -512..0, floor 0 (region "pit"). Three plain
               frames, 105 (x 1056..1120) and 106 (x 1248..1312) in its south
               wall and 107 in its east wall (y -288..-224); FOUR since the
               solver found the pit with three stuck (PLAN.md): 108 in its east
               wall (y -128..-64). RED leans against the south wall at (1184,
               -472). The only way out on foot is a squeeze (empty hands) in its
               west wall (y -256..-208) into a passage back to the shop's south
               wall (x 672..768), clear of BLANK II.
  the night    ajarmap.way_home for RED (no grille, no only), x -768..-448,
  room         y 448..704 (region "night"): RED's far side in its west end, the
               brass frame 190 in its east end. A hall (x -704..0, y 352..448)
               joins its south wall to the shop's west wall: it is walked into
               with a door in hand.
No monsters and no other doors (the tests make their own).
"""
import ajarmap
from ajarmap import RED, VIOLET, far_id
from udmf import Map, rect

BLANK1, BLANK2 = 14, 15      # a blank door's args[1] (AjarDoor.BLANK1, BLANK2): BLANK I and BLANK II
PAINT_T = 20310              # AjarBlankPaint: args[0] a frame's line id, args[1] the colour it gives a blank cut there
PAINTED = 104                # the gallery's painting frame, and its colour
PAINT_COLOUR = VIOLET
SHOP = (0, 0, 768, 512)
GALLERY = (1024, 0, 1280, 512)
PIT = (960, -512, 1408, 0)
NIGHT = (-768, 448)          # the night room's south-west corner (320 by 256)
GAP = (1088, 1216)           # the gallery's drop into the pit
UP = 128                     # the gallery's floor
WALL = "STONE2"              # plain stock walls: a lab

m = Map()


def recess(a, b, out, floor, line_id):
    ajarmap.recess(m, a, b, out, floor, line_id, 201)


# --- the shop -------------------------------------------------------------------------------------------------
m.sector(rect(*SHOP), ceil=160, light=192, wall=WALL)
recess((352, 512), (416, 512), (0, 1), 0, 101)
recess((0, 192), (0, 256), (-1, 0), 0, 102)
m.thing(384, 96, 1, angle=90)
m.thing(160, 40, ajarmap.DOOR_T, angle=90, args=(0, BLANK1, 0, 0))
m.thing(608, 40, ajarmap.DOOR_T, angle=90, args=(0, BLANK2, 0, 0))
m.thing(64, 448, 2028)                                   # lamps
m.thing(704, 448, 2028)

# --- the stairs and the gallery -------------------------------------------------------------------------------
ajarmap.stairs(m, (768, 192), (768, 320), (1, 0), 0, UP, steps=8, depth=32, ceil=UP + 160, light=192, wall=WALL)
m.sector(rect(*GALLERY), floor=UP, ceil=UP + 160, light=200, wall=WALL)
recess((1120, 512), (1184, 512), (0, 1), UP, 103)
recess((1280, 224), (1280, 288), (1, 0), UP, PAINTED)
m.cut((1280, 304), (1280, 336))
m.line((1280, 304), (1280, 336), mid=f"AJBLKP{PAINT_COLOUR}", dontpegbottom=True)     # the paint plate (gfx_blank)
m.thing(1264, 256, PAINT_T, args=(PAINTED, PAINT_COLOUR))
m.cut((GAP[0], 0), (GAP[1], 0))
for a, b in ((GALLERY[0], GAP[0]), (GAP[1], GALLERY[2])):
    m.line((a, 0), (b, 0), mid="AJGRIL", midboth=True, blocking=True, wrapmidtex=True)      # the railing

# --- the pit, the squeeze and the passage back --------------------------------------------------------------
m.sector(rect(*PIT), ceil=UP + 160, light=176, wall=WALL)
recess((1120, -512), (1056, -512), (0, -1), 0, 105)
recess((1312, -512), (1248, -512), (0, -1), 0, 106)
recess((1408, -288), (1408, -224), (1, 0), 0, 107)
recess((1408, -128), (1408, -64), (1, 0), 0, 108)
ajarmap.door(m, RED, 1184, -472, angle=90)
ajarmap.squeeze(m, (960, -256), (960, -208), (-1, 0), 0)
m.sector(rect(768, -288, 944, -176), ceil=128, light=160, wall=WALL)
m.sector(rect(672, -288, 768, 0), ceil=128, light=160, wall=WALL)
m.thing(1184, -256, 2028)

# --- the night room and its hall -------------------------------------------------------------------------------
ajarmap.way_home(m, *NIGHT, RED)
m.sector(rect(-704, 352, 0, 448), ceil=128, light=176, wall=WALL)

PUZZLE = dict(
    start="shop", goal="exit", complete=True, home_frame=ajarmap.HOME,
    names={**ajarmap.NAMES, BLANK1: "BLANK I", BLANK2: "BLANK II"},
    walk=[("shop", "pit"),                                   # the drop from the gallery
          ("pit", "shop", "", "squeeze"),                    # the squeeze and the passage
          ("shop", "night"), ("night", "shop")],             # the hall
    frames={101: "shop", 102: "shop", 103: "shop", 104: "shop", 105: "pit", 106: "pit", 107: "pit", 108: "pit",
            ajarmap.HOME: "night"},
    doors={RED: dict(home="night", lean="pit"),
           BLANK1: dict(blank=True, lean="shop"), BLANK2: dict(blank=True, lean="shop")},
)

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
