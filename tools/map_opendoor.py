"""MAP25 "Open Door Policy": MAP=MAP25 ./run.sh (PLAN.md, "MAP25 "Open Door Policy": the first version, as decided",
"... the first playable version (built 2026-11-29)" and "MAP25: the building re-laid as blocks round a court").

The institute NOW and THEN (forty years earlier, 6144 east: tools/ajarthen.py, Times(old=True)), cut NOW into
regions of the leak (src/zscript/leak.zs; the numbers, the graph and the check are tools/puzzle25.py). A region is
Doom's NOW while a chain of doors open THEN joins it to the source: Doom II's Entryway, which the building runs into
at its north end (tools/classic.py sews the two together in build/ajar-classic.pk3; in ajar.pk3 alone a room of
Doom's stone stands where Entryway is). Untaken it is the institute as it is NOW (MAP11's look 3, Post Box).

Blocks round a court (y grows north): the hall (the start; the clocked door, GREEN) at the south-west, fire door D1,
then one corridor 128 wide in eight stretches round an open court: A and B north up the west block, C and D east
along the south block, E and F north up the east block, G west along the north block, H north from its west end
to D9 and the source (D9 is held open THEN by the machine's cables: it cannot be shut). A fire door between each
two stretches (D2..D8), each stretch with offices of its own region. Off the corridor, each behind a fire door of
its own: W1 (A, west: the dispensary, the blue card), E1 (A, east: the specimen room, sealed NOW, an ordinary
doorway THEN; the red skull), E2 (C, south: its strongroom behind a Doom door, RED), W3 (D, north: the stair hall
in the court's south-west corner; its stair up the court's west side to the gallery, U1..U4, behind DU1), E3 (D's
south-east corner, east: the reading rooms; the duct's south hatch), W4 (E, east: laboratories), E4 (F, east: the
canteen; the duct's north hatch), the stores (G, north: their closet behind a Doom door with the red skull's lock, Doom's supplies and the machine's
first key), the north stair (G,
south: the court's north-west corner; its lower flight gone NOW; DU2 at its head from U4), the porter's lodge off
the hall. The court is never entered and is no region: windows onto it from D, E, F, G and the gallery, glass that
nothing passes, shoots or sees through but the eye. East of A and B, where the building turns round its own inner
corner, two light wells of the court's kind (Level.wells; PLAN.md, "MAP25: light wells east of A and B"): well A
between E1 and B's east office, well B from that office north to C, south of E2 and up the slot between B and E2
(frame 103's recess and stub cut the slot in two), each with windows onto it from A and B as the court's. Beyond the
true outer walls, A's and B's west and C's north, four yards outside of the same kind (Level.yards; PLAN.md, "MAP25:
yards outside the west and north walls"), each between two wings that stand out from the wall, with windows onto it
as the court's; on its far side a boundary wall 160 high with the sky over it (LOW_WALL), so that it reads as outside
and not as a well. No window in MAP25 looks at a painted sky. North of
Entryway, NOW joined to it (the neck that joins Entryway's green corridor is open THEN, and NOW once its door is
opened: NECK; PLAN.md "MAP25: the yellow door NOW, the cloakroom's backpack, AFTER one storey and its frames old (built
2026-12-05)"; from 2026-12-03 to 12-05 it was a leaf shut for good; since "MAP25: the red skull's door at the neck
stands open NOW (built 2026-12-05)" the red skull's Doom door of AFTER is there NOW too, and since "MAP25: the red
skull's door at the neck is shut NOW, its lock to Entryway (built 2026-12-05)" it is shut NOW in the stores' red
door's look, the red skull's lock on Entryway's side, none on the stub's, once open open for good): the stub of the
passage, Doom's yellow door at its end in full view from Entryway's green corridor once the neck's door is open, DN,
the night room (BLUE's far side; NOW no brass frame, a dead end),
and east of the passage south of the yellow door MAP21's machine hall at both times (tools/map_opendoor_machine.py;
PLAN.md, "MAP25, second version, part B" and "MAP25: BLUE and the way out behind the machine"): THEN its doors stand
open and a shutter is down over the machine's frame, raised by turning the desk's two keys (the first from the
stores' closet NOW, behind the red skull's door, since 2026-12-02; the second from the theatre's lighting booth, reached THEN by the porter's door from the lodge, the Institute's test portal and YELLOW
hung there, the booth's only way out: tools/map_opendoor_theatre.py; PLAN.md, "MAP25: the theatre without notices");
NOW the machine hall is Doom's, sealed and never reached (its doorway in the passage the passage's wall NOW); the
machine is the way AFTER, where BLUE leans in the hall (PLAN.md, "MAP25: the machine is the way AFTER, in one step").
The duct
between the two hatches (Level.duct, laid from DUCT; PLAN.md, "MAP25: the duct, a service duct") is a service duct
in MAP11's pump room, with two pipe runs as sectors and its own light. The stairs' walls (W3's, the north stair's flights and
landing) wear a wall picture of their own height each (stair_wall, Level.stair_faces): the head under the ceiling,
the rows level along a flight, the foot at each step. The fire doors show that they can be shut (2026-11-29; PLAN.md,
"MAP25: fire doors that show they can be shut"): open, a leaf hangs HANG into its opening at both times (Level.fire),
and beside each face is its notice with a release button under it (Level.notices; Times.release; leak.zs lights its
lamp and makes the sounds). D1 alone has a closer (P.SHUT; PLAN.md "MAP25: RED is needed: D1 shuts itself"):
THEN it shuts itself a few seconds after it is opened, so it is never left open; no button, no hang.

build(classic) makes the map; `m` is the one ajar.pk3 has (classic False: the stand-in for Entryway).
"""
import os
from contextlib import contextmanager, nullcontext
import ajarmap
import ajarthen
import puzzle25 as P
from ajarmap import RED, BLUE, GREEN, far_id
from ajarthen import (Times, NOW, THEN, AFTER, Part, LB, CO, LA, AR, FL, FC, FA, FR, KL, KC, KA, heights, leak, DOOMS,
                      THEN_ID, HELD_CABLES, ADOPTED)
from udmf import Map

OFF = (6144, 0)                     # THEN is NOW shifted by this (Times: a point east of x 2976 is THEN)
AFTER_X = -3168                     # AFTER is NOW less OFF (Times(after=True)): a point west of x -3168 is AFTER
                                    # (PLAN.md, "MAP25: the second half in after"; tools/map_opendoor_after.py)
CEIL, OPEN = 192, 188               # the corridors' and the wings' ceiling; a fire door open (4 under it)
UP, UCEIL = 256, 416                # the gallery (the floor above): its floor and ceiling
LEDGE = 56                          # Entryway's ledge, its green corridor, the night room: the floor
NECK = (320, 1664, 384, 1728)       # the neck between Entryway's green corridor (its line 302) and the passage
NECK_TAG = 2504                     # the neck NOW (12-03..12-05 a leaf shut for good); the tag only marks it for the
                                    # tests (ledger25.zs AjarLedger.NECK_TAG): nothing moves it. Since 2026-12-05 (the
                                    # red skull's door in the neck NOW) it is on the neck's two pieces either side of
                                    # the leaf, not on the leaf: 72 high since the door is shut NOW (the alcove to
                                    # Entryway and the reveal to the stub)
NECK_DOOR = (1696, 1712)            # the red skull's Doom door's leaf across the neck (Level.neck_door): AFTER shut,
                                    # its key face north; NOW shut, its key face south (to Entryway), once open open
                                    # for good (since 2026-12-05; that morning it stood open, no special)
DOOR = (-160, -32)                  # H, the vestibule beyond D9 and the gallery strip: x (128 wide, centre -96)
# the corridor: eight stretches 128 wide round the court; a box each (a corner square is the stretch's nearer the
# hall), the fire door between two is 16 deep, the corridor's width
STRETCH_BOX = {
    P.A: (-1264, -6656, -1136, -5504), P.B: (-1264, -5488, -1136, -4208),       # the west block, north
    P.C: (-1120, -4336, -192, -4208), P.D: (-176, -4336, 1264, -4208),          # the south block, east
    P.E: (1136, -4192, 1264, -2528), P.F: (1136, -2512, 1264, -848),            # the east block, north
    P.G: (-160, -976, 1120, -848),                                              # the north block, west
    P.H: (-160, -832, -32, 320),                                                # north to D9
}
# a fire door between two stretches: (a, b, out: from the first region's side), and where each face's notice goes
# (fire(notes=)): "a" or "b" its side wall at that end of the mouth, "a+" or "b+" the wall the mouth's line runs on
# past that end, None no notice on that face
CORRIDOR_DOORS = {
    "D1": ((-1264, -6672), (-1136, -6672), (0, 1), ("b+", "b")),
    "D2": ((-1264, -5504), (-1136, -5504), (0, 1), ("b", "b")),
    "D3": ((-1136, -4336), (-1136, -4208), (1, 0), ("b", "b")),
    "D4": ((-192, -4336), (-192, -4208), (1, 0), ("b", "b")),
    "D5": ((1136, -4208), (1264, -4208), (0, 1), ("a+", "b")),
    "D6": ((1136, -2528), (1264, -2528), (0, 1), ("b", "a")),
    "D7": ((1136, -976), (1136, -848), (-1, 0), ("b", "b")),
    "D8": ((-160, -848), (-32, -848), (0, 1), ("b+", "b")),
    "D9": ((-160, 320), (-32, 320), (0, 1), ("b", None)),
}
HALL_BOX = (-1840, -7440, -560, -6672)
LODGE_BOX = (-544, -7248, -160, -6864)
W1_BOX = (-2112, -6416, -1280, -5744)
E1_BOX = (-1120, -6288, -416, -5744)
E2_BOX, STRONG_BOX = (-1040, -4976, -144, -4352), (-784, -5280, -400, -5024)
W3_BOXES = ((-32, -4192, 720, -3632), (-16, -3632, 720, -3440))   # the stair hall (16 off the landing)
E3_BOX = (1280, -4720, 2240, -3824)
W4_BOX = (1280, -3700, 2160, -3184)
E4_BOX = (1280, -2344, 2240, -1544)
ST_BOX, ST_CLOSET = (300, -832, 1004, -132), (524, -84, 780, 220)
NS_BOXES = ((-16, -1760, 672, -1136), (224, -1136, 672, -992))     # the north stair's wing (the lower flight apart)
# the stairs and the gallery, in the strip x -160..-32 up the court's west side
W3_FOOT = -4192                     # W3's stair: its foot (64 long), 16 steps (32 long, 16 up) to the landing (256), DU1
W3_LANDING = (-3616, -3488)
U_Y = [-3472, -2996, -2980, -2504, -2488, -2012, -1996, -1520]      # U1..U4: south, north ends (doors between)
NS_HEAD = (-1504, -1376)            # DU2 south of it; the upper flight 8 of 32 down north to the landing at 128
NS_LANDING = (-1120, -992)
# the offices: each stretch's rooms (its own region), (box, the doorway's mouth on the corridor's wall (a, b), out);
# 64 wide, 16 deep, open; floor and ceiling the stretch's (the gallery's at UP)
OFFICES = {
    P.A: [((-1664, -6656, -1280, -6432), ((-1264, -6576), (-1264, -6512)), (-1, 0)),
          ((-1120, -6608, -800, -6352), ((-1136, -6512), (-1136, -6448)), (1, 0))],
    P.B: [((-1600, -5360, -1280, -5104), ((-1264, -5264), (-1264, -5200)), (-1, 0)),
          ((-1600, -4912, -1280, -4656), ((-1264, -4816), (-1264, -4752)), (-1, 0)),
          ((-1120, -5408, -800, -5152), ((-1136, -5312), (-1136, -5248)), (1, 0))],
    P.C: [((-1008, -4192, -752, -3872), ((-912, -4208), (-848, -4208)), (0, 1)),
          ((-496, -4192, -240, -3872), ((-400, -4208), (-336, -4208)), (0, 1))],
    P.D: [((-112, -4672, 144, -4352), ((-16, -4336), (48, -4336)), (0, -1)),
          ((336, -4672, 592, -4352), ((432, -4336), (496, -4336)), (0, -1)),
          ((848, -4672, 1104, -4352), ((944, -4336), (1008, -4336)), (0, -1))],
    P.E: [((1280, -3168, 1600, -2912), ((1264, -3072), (1264, -3008)), (1, 0)),
          ((1280, -2816, 1600, -2560), ((1264, -2720), (1264, -2656)), (1, 0))],
    P.F: [((1280, -1528, 1600, -1272), ((1264, -1432), (1264, -1368)), (1, 0)),
          ((1280, -1192, 1600, -936), ((1264, -1096), (1264, -1032)), (1, 0))],
    P.G: [((-16, -832, 240, -512), ((80, -848), (144, -848)), (0, 1))],
    P.H: [((-16, -256, 240, 0), ((-32, -160), (-32, -96)), (1, 0)),
          ((-496, -448, -176, -192), ((-160, -352), (-160, -288)), (-1, 0)),
          ((-496, 0, -176, 256), ((-160, 96), (-160, 160)), (-1, 0))],
    P.U1: [((-496, -3376, -176, -3120), ((-160, -3280), (-160, -3216)), (-1, 0))],
    P.U2: [((-496, -2872, -176, -2616), ((-160, -2776), (-160, -2712)), (-1, 0))],
    P.U3: [((-496, -2448, -176, -2056), ((-160, -2284), (-160, -2220)), (-1, 0))],
    P.U4: [((-496, -1888, -176, -1632), ((-160, -1792), (-160, -1728)), (-1, 0))],
}
# the court: open to the sky, never entered, no region; 16 off every wall but where its windows are
COURT = (-16, -4192, 1120, -992)
COURT_CEIL = 512
COURT_OUT = (W3_BOXES[0][0] - 16, W3_BOXES[0][1] - 16, W3_BOXES[1][2] + 16, W3_BOXES[1][3] + 16), \
            (284, -3440, 380, -3360), (-48, -1776, NS_BOXES[0][2] + 16, -976), (284, -1840, 380, -1760)
# its windows: (region, the corridor's wall (axis, at), from, to, out into the court, floor, window width, least pier)
SILL, HEAD = 32, 160                # a window's sill and head over its floor (the gallery's: 32, 128)
COURT_WINDOWS = [
    (P.D, ("y", -4208), 752, 1024, (0, 1), 0, 128, 64),
    (P.E, ("x", 1136), -4080, -2640, (-1, 0), 0, 128, 64),
    (P.F, ("x", 1136), -2400, -1024, (-1, 0), 0, 128, 64),
    (P.G, ("y", -976), 704, 1072, (0, -1), 0, 128, 64),
    (P.U1, ("x", -32), -3408, -3012, (1, 0), UP, 64, 64),
    (P.U2, ("x", -32), -2964, -2520, (1, 0), UP, 64, 64),
    (P.U3, ("x", -32), -2472, -2028, (1, 0), UP, 64, 64),
    (P.U4, ("x", -32), -1980, -1792, (1, 0), UP, 64, 48),       # (U4's court side is short: piers of 48)
]
# the light wells (2026-11-29): east of A and B the building's own inner corner, not the sky. Two yards of the
# court's kind (open to the sky, floor 0, never entered, no region, the same at both times), each its box less the
# building round it grown by 16 (WELL_OUT; the strongroom stands at both times here, so that a well has one shape),
# and windows onto them in A's and B's east wall as the court's (court_window): (region, a, b, out)
WELLS = {
    "A": (-1120, E1_BOX[3] + 16, -800, OFFICES[P.B][2][0][1] - 16),     # between E1 and B's east office
    "B": (-1120, OFFICES[P.B][2][0][3] + 16, -800, STRETCH_BOX[P.C][1] - 16),   # B's east office to C, E2 west
}
FRAME103 = ((-1136, -4948), (-1136, -4884), (1, 0))       # in B's east wall: its recess and stub go into well B
FRAME108 = ((-912, E2_BOX[1]), (-848, E2_BOX[1]), (0, -1))  # in E2's south wall: the same


def recess_box(a, b, out):
    """The box a frame's recess and its stub stand in (ajarmap.recess: DEPTH, then STUB)."""
    d = ajarmap.DEPTH + ajarmap.STUB
    xs = (a[0], b[0], a[0] + out[0] * d, b[0] + out[0] * d)
    ys = (a[1], b[1], a[1] + out[1] * d, b[1] + out[1] * d)
    return (min(xs), min(ys), max(xs), max(ys))


def grown(box, k=16):
    return (box[0] - k, box[1] - k, box[2] + k, box[3] + k)


WELL_OUT = [grown(b) for b in (E2_BOX, STRONG_BOX, recess_box(*FRAME103), recess_box(*FRAME108))]
WELL_OUT.append((WELL_OUT[3][2], WELL_OUT[3][1], -800, WELL_OUT[0][1]))  # the nook (32 wide) east of frame 108's
                                                                        # stub, north of the strongroom: nobody sees it
WELL_LIGHT = {"now": 144, "then": 200}  # a little under the court's: narrow wells
WELL_WINDOWS = [
    (P.A, (-1136, -5680), (-1136, -5616), (1, 0)),
    (P.B, (-1136, -5040), (-1136, -4976), (1, 0)), (P.B, (-1136, -4784), (-1136, -4720), (1, 0)),
    (P.B, (-1136, -4592), (-1136, -4528), (1, 0)), (P.B, (-1136, -4464), (-1136, -4400), (1, 0)),
]
# the yards outside (2026-11-29): beyond the building's true outer walls, A's and B's west (x -1264) and C's north
# (y -4208), where the painted windows to the sky were. Ground of the court's kind (Level.yard: open to the sky,
# floor 0, never entered, no region, the same at both times, lit as the court), each in the gap between two wings
# that stand out from the outer wall, 16 off every wall of the building: box, and its sides away from the building
# ("w" west, "n" north). Those are no building's brick but a boundary wall LOW_WALL high with nothing over it but
# the sky (Level.yards: a strip 16 deep beyond the edge, its floor and its sky ceiling at LOW_WALL); the flanks are
# the court's brick to COURT_CEIL, as a well's walls
YARDS = {
    "west south": ((-1600, -5728, -1280, -5376), "w"),     # between W1 and B's first west office
    "west middle": ((-1600, -5088, -1280, -4928), "w"),    # between B's two west offices
    "west north": ((-1600, -4640, -1280, -4192), "wn"),    # north of B's second west office
    "north": ((-736, -4192, -512, -3872), "n"),            # between C's two north offices
}
LOW_WALL = 160
# and the windows onto them as the court's (court_window), where the windows to the sky were: (region, a, b, out)
YARD_WINDOWS = [
    (P.A, (-1264, -5680), (-1264, -5616), (-1, 0)),
    (P.B, (-1264, -5456), (-1264, -5392), (-1, 0)), (P.B, (-1264, -5008), (-1264, -4944), (-1, 0)),
    (P.B, (-1264, -4528), (-1264, -4464), (-1, 0)), (P.B, (-1264, -4400), (-1264, -4336), (-1, 0)),
    (P.C, (-720, -4208), (-656, -4208), (0, 1)), (P.C, (-592, -4208), (-528, -4208), (0, 1)),
]
# the stairs' walls (2026-11-29): MAP11's wall picture is 256 high, drawn from the ceiling, and a room of 192 shows its
# top 192 (the wing's LA: the head under the ceiling, the tiles, the rail at the foot). A stair's walls are up to 400
# high over steps of 16: the picture ran on down them and began again, its foot mid-wall, at another height on each
# step. Each step's wall (and the north stair's landing's) wears a picture of its own height (stair_wall(look, h),
# tools/gfx_opendoor.py): the head under the ceiling, the tiles on down from it, level along the flight, the rail at
# the step's floor (Level.stair_faces)
def stair_wall(look, h):
    return f"AJSW{look}{h:03d}"


NIGHT = (192, 2016)                 # the night room's south-west corner (ajarmap.way_home: 320 by 256)
BRASS_TAG = 499                     # (the night room's region tag: the stone over the brass frame)
BRASS_AFTER = P.BRASS + 60          # the brass frame AFTER (177: NOW's 117 + 3 x THEN_ID, clear of 190 and of 117)
HELD_TID = 89                       # D9's AjarLeakHeld
FRAMES_AFTER = (101, 102, 104)      # the frames built AFTER as well (161, 162, 164): the hall's two and D's
LEAF_TAG = 300                      # + the fire door's number in P.FIRE's order: its leaf THEN
REGION_TAG = 400                    # + a region's number: its sectors that stand differently taken


def rooms_of(region):
    """The boxes of a region's rooms (its corridor, offices, wings), for the look (look25.region_spots)."""
    out = [STRETCH_BOX[region]] if region in STRETCH_BOX else []
    out += [box for box, door, o in OFFICES.get(region, ())]
    out += {P.HALL: [HALL_BOX], P.LODGE: [LODGE_BOX], P.W1: [W1_BOX], P.E1: [E1_BOX], P.E2: [E2_BOX, STRONG_BOX],
            P.W3: list(W3_BOXES), P.E3: [E3_BOX], P.W4: [W4_BOX], P.E4: [E4_BOX], P.ST: [ST_BOX], P.NS: list(NS_BOXES),
            P.DUCT: [DUCT.box(0, DuctPlace.CRAWL_V[0], DuctPlace.W, DuctPlace.CRAWL_V[1])], P.SRC: [(DOOR[0], 336, DOOR[1], 576)],
            **{r: [(DOOR[0], U_Y[2 * k], DOOR[1], U_Y[2 * k + 1])]
               for k, r in enumerate((P.U1, P.U2, P.U3, P.U4))}}.get(region, [])
    return out


# --- the looks: NOW (MAP11's look 3) as built; taken, Doom's (the IWAD's textures by name) -----------------------------
PU, FP, KP, KQ = Part("PU"), Part("FP"), Part("KP"), Part("KQ")     # MAP11's pump room: wall (192 high), floor,
                                                                    # ceiling, the ceiling where its lamp is
STYLE = {"hall": dict(wall=LB, ftex=FL, ctex=KL), "spine": dict(wall=CO, ftex=FC, ctex=KC),
         "court": dict(wall="AJ5CW3", ftex="AJ5CF3", ctex="F_SKY1"),
         "wing": dict(wall=LA, ftex=FA, ctex=KA), "store": dict(wall=AR, ftex=FR, ctex=KA),
         "duct": dict(wall=PU, ftex=FP, ctex=KP)}
# the duct's own art (tools/gfx_opendoor.py): its stairwells' wall, 256 high (MAP11's pump room wall is 192 and the
# stairs are up to 240: rows 0..164 are AJIPU<n>'s, below them its lower band goes on), THEN and NOW; a dead lamp NOW
DUCT_TALL = {2: "AJDUW2", 3: "AJDUW3"}
DUCT_DEAD = "AJDUKD3"
DOOMLOOK = {   # region -> {part: Doom's}; nearer the source, more of Entryway's own
    P.HALL: {LB: "STARTAN3", FL: "FLOOR4_8", KL: "CEIL3_5"},
    P.A: {CO: "STARTAN3", FC: "FLOOR4_8", KC: "CEIL3_5"}, P.B: {CO: "STARTAN3", FC: "FLOOR4_8", KC: "CEIL3_5"},
    P.C: {CO: "STARGR1", FC: "FLOOR4_8", KC: "CEIL3_5"}, P.D: {CO: "STARGR1", FC: "FLOOR5_1", KC: "CEIL5_1"},
    P.E: {CO: "BROWN1", FC: "FLOOR5_1", KC: "CEIL5_1"}, P.F: {CO: "BROWN1", FC: "FLOOR0_1", KC: "CEIL3_3"},
    P.G: {CO: "TEKGREN2", FC: "FLOOR3_3", KC: "GRNLITE1"}, P.H: {CO: "TEKGREN2", FC: "FLOOR3_3", KC: "GRNLITE1"},
    P.W1: {LA: "GRAY1", FA: "FLOOR0_1", KA: "CEIL3_3"}, P.E1: {LA: "GRAY4", FA: "FLAT14", KA: "CEIL1_1"},
    P.E2: {LA: "BROWNGRN", FA: "FLOOR0_3", KA: "CEIL5_2"}, P.W3: {LA: "STARTAN2", FA: "FLOOR4_8", KA: "CEIL3_5"},
    P.E3: {LA: "BROWN96", FA: "FLOOR5_2", KA: "CEIL5_1"}, P.W4: {LA: "TEKWALL4", FA: "FLOOR1_1", KA: "TLITE6_4"},
    P.E4: {LA: "CEMENT2", FA: "FLAT5_4", KA: "CEIL3_3"}, P.ST: {AR: "SUPPORT3", FR: "FLAT20", KA: "CEIL5_2"},
    P.NS: {LA: "STONE2", FA: "FLAT1", KA: "CEIL3_3"}, P.LODGE: {LA: "BROWN1", FA: "FLOOR5_1", KA: "CEIL5_1"},
    P.U1: {CO: "STONE2", FC: "FLAT5_4", KC: "CEIL3_3"}, P.U2: {CO: "STONE2", FC: "FLAT5_4", KC: "CEIL3_3"},
    P.U3: {CO: "STONE3", FC: "FLAT5_4", KC: "CEIL3_3"}, P.U4: {CO: "STONE3", FC: "FLAT5_4", KC: "CEIL3_3"},
    P.DUCT: {PU: "SUPPORT3", FP: "FLOOR4_8", KP: "CEIL5_2", KQ: "CEIL5_2", DUCT_TALL[3]: "SUPPORT3",
             DUCT_DEAD: "CEIL5_2"},
    P.NIGHT: {"AJXW2": "STONE2", "AJXG2": "FLOOR0_1", "AJXR2": "FLOOR0_1", "AJXC2": "CEIL3_3", "AJXR2L": "CEIL3_3"},
    P.SRC: {CO: "STARTAN3", FC: "FLOOR4_8", KC: "CEIL3_5"},
}
for _r in OFFICES:                  # a stretch's offices (the wing's parts) taken: its corridor's Doom
    DOOMLOOK[_r].update({LA: DOOMLOOK[_r][CO], FA: DOOMLOOK[_r][FC], KA: DOOMLOOK[_r][KC]})
LOCKTRIM = {0: "DOORTRAK", 129: "DOORRED", 130: "DOORBLU", 131: "DOORYEL"}
LIGHT = {"now": 136, "then": 216, "doom": 176}
COURT_LIGHT = {"now": 168, "then": 232}  # the court: a grey sky NOW, a fine day THEN
COURT_THEN = dict(wall="AJ5CW2", ftex="AJ5CF2")        # (gfx_opendoor: the paving and the brick THEN; NOW's: STYLE)
# the duct (Level.duct): lower than the rest; along the crawl a lamp every other cell, its pool brighter
DUCT_LIGHT = {"then": 160, "then_pool": 208, "now": 112, "now_pool": 144, "then_stair": 176, "now_stair": 120}
DUCT_DEAD_CELLS = (8, 18)                       # the crawl's cells (of 64, from the south) whose lamp is dead NOW


class DuctPlace:
    """Where the duct is: everything of it (Level.duct, look25's pictures and Doom's spots there, the tour's views in
    map25.zs by hand) is laid in the duct's own coordinates (u, v) and put in the level by this. u runs across, from
    the bore's wall (u 0) to the main's (u 128: the main and the Doom door's closet are on this wall); v runs north,
    from the south end of the south landing (v 0) to the north end of the north one (v 2256). `origin` is the level
    point of the bore's wall at v 0; `side` +1 puts the main's wall east of the bore's (x grows with u), -1 west (the
    duct mirrored east-west). The hatches HS and HN are in the bore's wall. Along v (the same at any place):
      0..128      the south landing (floor 0), HS in its wall at u -16..0
      128..320    eight steps of 24, each 16 down (the last, 296..320, at the crawl's floor -128)
      320..1936   the crawl (CRAWL_V), cells of 64 from its south mouth (the last one 16)
      1936..2128  eight steps up; 2128..2256 the north landing, HN in its wall at u 0..-16
    Across: the small bore u 0..16 (BORE_U), the walk 16..104, the main 104..128 (MAIN_U); the Doom door's mouth at
    u 128, v 1100..1164, the closet u 176..304, v 1068..1196. The lamps' flat (KQ: its lamp at the flat's corners)
    is panned to have its lamp at u 64 and in each lamp cell's middle (today's place: no x panning, y 32)."""
    W, LEN = 128, 2256
    CRAWL_V = (320, 1936)
    BORE_U, MAIN_U = 16, 104
    DOOR_V, CLOSET = (1100, 1164), (176, 1068, 304, 1196)

    def __init__(self, origin, side):
        self.origin, self.side = origin, side

    def x(self, u):
        return self.origin[0] + (u if self.side > 0 else self.W - u)

    def p(self, u, v):
        return (self.x(u), self.origin[1] + v)

    def y(self, v):
        return self.origin[1] + v

    def box(self, u0, v0, u1, v1):
        xa, xb = sorted((self.x(u0), self.x(u1)))
        return (xa, self.y(v0), xb, self.y(v1))

    def out(self, du):
        """A direction across the duct (+1: toward the main's wall) in the level."""
        return (du * self.side, 0)

    def lamp_pan(self):
        """The lamp flat's panning (x, y) for a lamp at u 64 and in the middle of the crawl's cells. Today's place
        gives (0, 32), which was looked at; elsewhere it assumes a flat's texture is read at (x + x panning, -y + y
        panning), not tried: look at the lamps after a move."""
        return ((-self.x(64)) % 64, (self.y(self.CRAWL_V[0]) + 32) % 64)


DUCT = DuctPlace((2256, -4144), 1)              # x 2256..2384, y -4144..-1888, the main on the east wall
                                                # (the court plan: the old place moved by (1232, +656))
PRECACHE = sorted({v for d in DOOMLOOK.values() for v in d.values()} | set(LOCKTRIM.values())
                  | {"DOOR3", "NUKAGE1", "NUKAGE2", "NUKAGE3", "FLAT20"})


def open_cells(box, outs, merge=False):
    """The open ground of `box` less the boxes `outs`, as rectangles: a grid on every edge, each row's free cells
    joined along x; `merge`, then cells of the same x span one above the other joined along y."""
    xs = {box[0], box[2]}
    ys = {box[1], box[3]}
    for b in outs:
        xs |= {min(max(b[0], box[0]), box[2]), min(max(b[2], box[0]), box[2])}
        ys |= {min(max(b[1], box[1]), box[3]), min(max(b[3], box[1]), box[3])}
    xs, ys = sorted(xs), sorted(ys)
    def free(x, y):
        return not any(b[0] < x < b[2] and b[1] < y < b[3] for b in outs)
    cells = []
    for j in range(len(ys) - 1):
        i = 0
        while i < len(xs) - 1:
            if not free((xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2):
                i += 1
                continue
            k = i
            while k + 1 < len(xs) - 1 and free((xs[k + 1] + xs[k + 2]) / 2, (ys[j] + ys[j + 1]) / 2):
                k += 1
            cells.append((xs[i], ys[j], xs[k + 1], ys[j + 1]))
            i = k + 1
    if merge:
        joined = []
        for c in cells:
            below = next((d for d in joined if d[0] == c[0] and d[2] == c[2] and d[3] == c[1]), None)
            if below:
                joined[joined.index(below)] = (c[0], below[1], c[2], c[3])
            else:
                joined.append(c)
        cells = joined
    return cells


def cuts(lo, hi, step):
    n = max(1, round((hi - lo) / step))
    return [lo] + [lo + round((hi - lo) * i / n / 8) * 8 for i in range(1, n)] + [hi]


NOTICES = {}            # texture name -> (look, part, shift, label, h, lamp): gfx_opendoor draws them
LABEL = {P.W1: "DISPENSARY", P.E2: "RECORDS", P.W3: "STAIRS", P.E3: "READING", P.W4: "LABS", P.E4: "CANTEEN",
         P.ST: "STORES", P.NS: "STAIRS", P.DUCT: "DUCT", P.SRC: "MACHINE", P.NIGHT: "NIGHT ROOM"}
# a fire door open THEN (and NOW while it is open THEN) hangs HANG under the opening's top, but leaves at least CLEAR
# under it (Level.fire); its release button's centre is BUTTON_Z over the floor (gfx_opendoor.notice)
HANG, CLEAR, BUTTON_Z = 48, 96, 48
CLOSER = 150            # D1's closer (P.SHUT): THEN it stands open this many tics (about 4 s, a Doom door's), then shuts
NIGHT_WALL = "AJXW2"    # the night room's wall at both times (ajarmap.way_home): DN's face there carries its button


def notice_name(look, part, shift, label, h=192, lamp=None):
    """The picture of a fire door's notice: MAP11's wall `part` in `look` (or the night room's, part "XW"), from
    `shift` into its 64, on a wall `h` high (laid from the ceiling); `label` what lies beyond; `lamp` None the
    card alone (D9's), else the card over the release button: "dead" (NOW), "open" (THEN, lit green), "shut"
    (THEN, red)."""
    key = (look, part, shift, label, h, lamp)
    for name, k in NOTICES.items():
        if k == key:
            return name
    name = f"AJ5N{len(NOTICES):03d}"
    NOTICES[name] = key
    return name


class Level:
    def __init__(self, classic):
        self.classic = classic
        self.m = m = Map()
        import gfx_institute
        m.align |= gfx_institute.ALIGNED
        self.t = Times(m, off=OFF, at=(-96, -4272), old=True, after=True)
        self.looks = {r: self.t.look(d) for r, d in DOOMLOOK.items()}
        self.notes = {}                                  # region -> the notices on its walls NOW (and their parts)
        self.stair_steps, self.stair_rooms = set(), set()   # Level.stair_faces: the walls it lays; the stairs' pieces
        self.unnoticed = []                              # notices left out: (door, face, p, q, what the wall was)
        self.hangs, self.leaf_open = {}, {}              # fire door -> its leaf's hang open, its open ceiling
        self.buttons = []                                # release buttons: (door, face, p, q)

    # --- helpers ----------------------------------------------------------------------------------------------------
    @contextmanager
    def no_after(self):
        """What is built inside is built NOW and THEN alone (the parts AFTER has not: the floor above, the stairs, the
        duct, the lodge, the theatre; PLAN.md "MAP25: the second half in after, the version as decided"): Times
        without its copy AFTER meanwhile, so that t.room and the rest, t.frame, t.far and fire_door (its third leaf)
        leave AFTER out."""
        t = self.t
        keep = (t.after, t.copies, t.by)
        t.after, t.copies = None, (t.now, t.then)
        t.by = {c.when: c for c in t.copies}
        try:
            yield
        finally:
            t.after, t.copies, t.by = keep

    def leakraw(self, region, light=None, **k):
        return leak(region, self.looks.get(region, ""), LIGHT["doom"] if light is None else light, **k)

    def area(self, box, region, kind, *, ceil=CEIL, floor=0, step=192, only=None, now=None, then=None, lamps=True):
        """A room of `region` at both times (or `only` one), cut into a grid of about `step`; every other cell
        of every other row a pool of lamp light (a corridor, one cell across: every other cell)."""
        xs, ys = cuts(box[0], box[2], step), cuts(box[1], box[3], step)
        line = len(xs) == 2 or len(ys) == 2
        made = []
        for i in range(len(xs) - 1):
            for j in range(len(ys) - 1):
                lit = lamps and ((i + j) % 2 == 1 if line else i % 2 == 1 and j % 2 == 1)
                nw = dict(light=LIGHT["now"] + (24 if lit else 0),
                          raw=self.leakraw(region, LIGHT["doom"] + (32 if lit else 0)))
                nw.update(now or {})
                th = dict(light=LIGHT["then"] + (16 if lit else 0))
                th.update(then or {})
                made += self.t.room((xs[i], ys[j], xs[i + 1], ys[j + 1]), floor=floor, ceil=ceil,
                                    **STYLE[kind], now=nw, then=th, only=only)
        return made

    def tagged(self, region, build):
        """Runs build() and puts the sectors it made NOW (a frame's or a far side's recess and stub) in `region`."""
        first = len(self.m.sectors)
        build()
        for s, poly in zip(self.m.sectors[first:], self.m.polys[first:]):
            if all(AFTER_X < p[0] < 2976 for p in poly):
                s["raw"]["user_leak"] = region

    def frame(self, n, a, b, out, floor=0):
        """Frame n at both times; AFTER too for the hall's two and D's (FRAMES_AFTER: 161, 162, 164)."""
        self.mouths = getattr(self, "mouths", []) + [((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)]     # (ambush_spots)
        only = None if n in FRAMES_AFTER else (NOW, THEN)
        self.tagged(P.FRAMES[n], lambda: self.t.frame(a, b, out, n, floor=floor, only=only))

    def far(self, colour, a, b, out, floor=0):
        self.tagged(P.FAR[colour], lambda: self.t.far(a, b, out, colour, floor=floor))

    def fire(self, name, a, b, out, *, floor=0, high=OPEN, at=None, notes=("b+", "b+")):
        """Fire door `name` (P.FIRE), a-b its mouth, `out` from the first region's side, `high` 4 under the opening's
        top. Open THEN its leaf hangs into the opening (2026-11-29, PLAN.md "MAP25: fire doors that show they can be
        shut"): HANG under the top, but never leaving less than CLEAR under it (then what fits, at least 16;
        self.hangs: name -> hang), at both times (fire_door(hangs=)). Beside it, on each face, its notice with a
        release button under it (notices; D9, held open, keeps its plain notice and its leaf as it was).
        D1 (P.SHUT, 2026-11-29; PLAN.md "MAP25: RED is needed: D1 shuts itself") has a closer: THEN a Doom door that
        shuts itself after CLOSER tics (fire_door(closer=)), its cause never set; plain notices (KEEP SHUT, which it
        obeys) and no release button, no hang."""
        tid, ra, rb, start = P.FIRE[name]
        k = list(P.FIRE).index(name)
        held, closer = name in P.HELD, name in P.SHUT
        top = high + 4
        hang = 0 if held or closer else HANG if top - floor - HANG >= CLEAR else max(16, top - floor - CLEAR)
        assert top - floor - hang >= CLEAR or held or closer, (name, top - floor, hang)
        self.hangs[name] = hang
        pieces = self.notices(name, a, b, out, notes, lay=held or closer)
        self.t.fire_door(a, b, out, tid, LEAF_TAG + k, floor=floor, high=top - hang if hang else high, start=start,
                         at=at, held=(HELD_TID, HELD_CABLES) if held else None, hangs=not (held or closer),
                         buttons=[] if held or closer else pieces, closer=CLOSER if closer else 0)
        self.leaf_open[name] = top - hang if hang else high

    def notices(self, name, a, b, out, notes=("b+", "b+"), lay=True):
        """The fire door's notice (gfx_opendoor) on the wall beside it, on each face (`notes`: the first region's
        face, the second's), 64 of wall at both times: "b+" (or "a+") the wall the mouth's line runs on past its
        end b (a), a door in a corridor's side wall; "b" (or "a") the side wall at that end of the mouth, from 16
        back from the face, a door across a corridor; None none. On the corridor's face of a door that leads off it,
        the name of what is beyond. A piece that is no plain wall of MAP11's (or of the night room's, AJXW2), or not
        one sector's edge, is left out, and said (self.unnoticed).
        Since 2026-11-29 each notice has the door's release button under it (gfx_opendoor.notice: the button at
        hand height, the card above it): the pieces are returned as fire_door(buttons=) takes them, (p, q,
        {NOW: dead, "open": lit green, "shut": red}), and laid by fire_door; `lay` (D9, held open, no button):
        laid here as plain notices, as before. self.buttons: (door, face, p, q) of each button."""
        tid, ra, rb, start = P.FIRE[name]
        made = []
        d = ((b[0] - a[0]) // max(abs(b[0] - a[0]), 1), (b[1] - a[1]) // max(abs(b[1] - a[1]), 1))
        def at(p, v, k):
            return (p[0] + v[0] * k, p[1] + v[1] * k)
        for face, (how, here, there) in enumerate(zip(notes, (ra, rb), (rb, ra))):
            if how is None:
                continue
            e = b if how[0] == "b" else a
            back = (-out[0], -out[1]) if face == 0 else out
            base = e if face == 0 else at(e, out, 16)        # the face's end
            if how.endswith("+"):
                away = d if how[0] == "b" else (-d[0], -d[1])
                p, q = base, at(base, away, 64)
            else:
                p, q = at(base, back, 16), at(base, back, 80)
            def on(u, v, w):                     # w on the segment u-v (axis-aligned walls)
                return (min(u[0], v[0]) <= w[0] <= max(u[0], v[0]) and min(u[1], v[1]) <= w[1] <= max(u[1], v[1])
                        and (u[0] == v[0] == w[0] or u[1] == v[1] == w[1]))
            wall, room = None, None
            for slide in range(3):               # a cell's edge ends between p and q: on from that end
                ends = []
                for sec, poly in zip(self.m.sectors, self.m.polys):
                    for i in range(len(poly)):
                        u, v = poly[i - 1], poly[i]
                        if on(u, v, p) and on(u, v, q):
                            wall, room = sec.get("wall"), sec
                            break
                        if on(u, v, p) and (u[0] == v[0] == q[0] or u[1] == v[1] == q[1]):
                            ends += [w for w in (u, v) if w != p and on(p, q, w)]
                    if wall:
                        break
                if wall or not ends:
                    break
                step = (q[0] - p[0]) // 64, (q[1] - p[1]) // 64
                p = min(ends, key=lambda w: abs(w[0] - p[0]) + abs(w[1] - p[1]))
                q = (p[0] + step[0] * 64, p[1] + step[1] * 64)
            self.t.cut(p, q)
            night = wall == NIGHT_WALL
            if not (night or isinstance(wall, str) and wall.startswith("AJI") and wall.endswith("3")):
                self.unnoticed.append((name, face, p, q, wall))
                continue
            part = "XW" if night else wall[3:5]
            shift = min(p[p[1] != q[1]], q[p[1] != q[1]]) % 64
            label = LABEL.get(there) if here in P.STRETCHES and there not in P.STRETCHES else None
            h = room["ceil"] - room["floor"]
            if lay:
                for c in (self.t.now, self.t.then):
                    tex = notice_name(c.look, part, shift, label, h)
                    c.line(p, q, mid=tex)
                    if c.now:
                        self.notes.setdefault(here, set()).add((tex, part))
                continue
            pics = {NOW: notice_name(3, part, shift, label, h, "dead"),
                    "open": notice_name(2, part, shift, label, h, "open"),
                    "shut": notice_name(2, part, shift, label, h, "shut")}
            self.notes.setdefault(here, set()).add((pics[NOW], part))
            self.buttons.append((name, face, p, q))
            made.append((p, q, pics))
        return made

    def doom_door(self, a, b, out, region, lock, *, floor=0, beyond=None, then=True, kind="spine", always=False,
                  delay=150, stays=False, tag=0):
        """A Doom door in a wall of `region` (a-b its mouth on the room's side, `out` through it, 48 deep: an
        alcove of 32 and the leaf), there only while the region is taken: untaken the alcove is shut to the wall
        (its ceiling on its floor) and shows nothing, no lock. `lock`: Doom's lock (129 red, 130 blue, 131 yellow,
        0 none). The alcove's ceiling moves with the region's tag. THEN (`then`) the wall is plain. `kind`: the
        STYLE the alcove wears (the room's: shut, its wall is what the room shows at the mouth). For the duct
        ("duct") the mouth is upper-unpegged too, so that the shut alcove's face is laid from the room's ceiling
        as the walls either side of it are (the duct's own reason: the secret is not to show). `always`: the region
        is the source (always taken): the alcove stands open from the start and is moved by nothing (until
        2026-12-03 the machine hall's door to BLUE's closet; since 2026-12-05 the neck's red skull's door NOW,
        neck_door), `tag` its id. `delay`: the lock face's (Door_LockedRaise's; 0: once open it stays open);
        `stays`: the far face Door_Open (no key, once open it stays open) instead of Door_Raise (150 tics)."""
        m, t = self.m, self.t
        def p(q, d):
            return (q[0] + out[0] * d, q[1] + out[1] * d)
        look = self.t.look(dict(DOOMLOOK.get(region, {}), AJTRIM=LOCKTRIM[lock]))
        leaflook = self.t.look({CO: "DOOR3", "AJTRIM": LOCKTRIM[lock], "AJTRIMF": "FLAT20"})
        if always:
            al = t.now.sector([a, b, p(b, 32), p(a, 32)], floor=floor, ceil=floor + 72, **STYLE[kind],
                              light=LIGHT["now"], id=tag, raw=leak(region, look, 160))
        else:
            al = t.now.sector([a, b, p(b, 32), p(a, 32)], floor=floor, ceil=floor, **STYLE[kind],
                              light=LIGHT["now"], id=REGION_TAG + region,
                              raw=dict(leak(region, look, 160), **heights(ceils=(floor, floor + 72), hold=True)))
        if kind == "duct":
            t.now.line(a, b, dontpegtop=True)
        for q in (a, b):
            t.now.line(q, p(q, 32), mid="AJTRIM", dontpegbottom=True)
        leaf = t.now.sector([p(a, 32), p(b, 32), p(b, 48), p(a, 48)], floor=floor, ceil=floor, wall=CO,
                            ftex="AJTRIMF", ctex="AJTRIMF", light=160, raw=leak(region, leaflook, doom=True))
        if lock:
            t.now.line(p(a, 32), p(b, 32), special=13, args=(0, 24, delay, lock), playeruse=True, repeatspecial=True,
                       exact=True, back=leaf)
        else:
            t.now.line(p(a, 32), p(b, 32), special=12, args=(0, 24, 150), playeruse=True, repeatspecial=True,
                       exact=True, back=leaf)
        far = dict(special=11, args=(0, 24)) if stays else dict(special=12, args=(0, 24, 150))
        t.now.line(p(a, 48), p(b, 48), **far, playeruse=True, repeatspecial=True, exact=True, back=leaf)
        for q in (a, b):
            t.now.line(p(q, 32), p(q, 48), mid="AJTRIM", dontpegbottom=True)
        return al

    def open_door_after(self, a, b, out, region, lock):
        """AFTER, where doom_door() is NOW: its alcove and leaf one open doorway 48 deep (the door gone, no lock: PLAN.md,
        "MAP25: the second half in after, the version as decided"), Doom's track either side."""
        def p(q, d):
            return (q[0] + out[0] * d, q[1] + out[1] * d)
        A = self.t.after
        A.sector([a, b, p(b, 48), p(a, 48)], floor=0, ceil=72, wall="DOORTRAK", ftex="FLAT20", ctex="FLAT20")
        for q in (a, b):
            A.line(q, p(q, 48), mid=LOCKTRIM[lock], dontpegbottom=True)

    def duct(self):
        """The service duct (P.DUCT), from E3 (HS) north to E4 (HN), 128 down in the middle, at both times in MAP11's
        pump room (STYLE["duct"]: AJIPU, 192 high; THEN concrete with a painted pipe band, NOW whitewashed brick over
        tar). All of it is laid from DUCT (a DuctPlace: its origin and side; the numbers below are its u and v).
        Each end a landing (floor 0) and eight steps of 16 down, their ceiling 112, light THEN 176 / NOW 120, no
        lamps; the steps' walls (up to 240 high) the duct's tall wall (DUCT_TALL). Between them the crawl (v 320..
        1936; today y -4480..-2864), floor -128, ceiling -16, cut along its length into cells of 64 (the last 16 a
        cell of its own) and across into three strips:
          the small bore  u 0..16 (today x 1024..1040), its floor 16 up: a pipe on the floor; it runs on over the
                          south stair's last step (which is at the crawl's floor) into the riser of the step above
                          it, and at the north end into the first step's;
          the walk        u 16..104;
          the main        u 104..128 (today x 1128..1152), its ceiling 24 down: a pipe under the ceiling (its walls
                          laid from the crawl's ceiling: lift -24); it ends in the walls over the two mouths, which
                          are laid from the stairwells' ceiling (upper-unpegged).
        Every other cell a lamp over the walk (KQ, panned so that its lamp is the cell's middle: DuctPlace.lamp_pan)
        and a pool of light across the three strips: THEN 160 / 208, NOW 112 / 144, two lamps dead NOW
        (DUCT_DEAD_CELLS: their flat DUCT_DEAD, no pool); taken LIGHT["doom"], +32 in every lamp's cell. In the
        main's wall, under the main, the Doom door to Doom's closet (the duct's secret). The plain level's pipes wear
        the duct's wall and flats; tools/look25.py paints them (self.duct_pipes: sector -> "main" or "bore", both
        times; self.duct_faces: the main's face to the walk, NOW's coordinates)."""
        t, d = self.t, DUCT
        D = DUCT_LIGHT
        W, (c0, c1) = d.W, d.CRAWL_V
        st = STYLE["duct"]
        self.m.align |= set(DUCT_TALL.values())
        self.duct_pipes = {}
        self.duct_faces = {"main": [(d.p(d.MAIN_U, c0), d.p(d.MAIN_U, c1))]}
        xpan, ypan = d.lamp_pan()
        pan = dict({"xpanningceiling": float(xpan)} if xpan else {}, **({"ypanningceiling": float(ypan)} if ypan else {}))

        def stair(v0, v1, floor, u0=0, u1=W, tall=True, pipe=None):
            box = d.box(u0, v0, u1, v1)
            made = t.room(box, floor=floor, ceil=112, **st, now=dict(light=D["now_stair"], raw=self.leakraw(P.DUCT)),
                          then=dict(light=D["then_stair"]))
            if tall:
                for u in (u for u in (0, W) if u in (u0, u1)):
                    t.line(d.p(u, v0), d.p(u, v1), now=dict(mid=DUCT_TALL[3]), then=dict(mid=DUCT_TALL[2]))
            if pipe:
                self.duct_pipes.update((si, pipe) for si in made)

        stair(0, 128, 0, tall=False)                                 # the south landing, HS in the bore's wall
        self.fire("HS", d.p(-16, 0), d.p(-16, 128), d.out(1), high=108, at=d.p(-48, 64),
                  notes=("b+", "a"))                                     # (the duct's face: the landing's end wall)
        for i in range(7):
            stair(128 + 24 * i, 152 + 24 * i, -16 * (i + 1))
        stair(c0 - 24, c0, -112, u1=d.BORE_U, pipe="bore")            # the last step: the small bore on it
        stair(c0 - 24, c0, -128, u0=d.BORE_U)
        vs = list(range(c0, c1, 64)) + [c1]
        for j, (va, vb) in enumerate(zip(vs, vs[1:])):
            lamp = j % 2 == 0 and vb - va == 64
            dead = lamp and j in DUCT_DEAD_CELLS
            for ua, ub, kind in ((0, d.BORE_U, "bore"), (d.BORE_U, d.MAIN_U, "walk"), (d.MAIN_U, W, "main")):
                k = dict(st, floor=-112 if kind == "bore" else -128, ceil=-40 if kind == "main" else -16)
                if kind == "main":
                    k["lift"] = -24
                walk_lamp = kind == "walk" and lamp
                if walk_lamp:
                    k["ctex"] = KQ
                nw = dict(light=D["now_pool"] if lamp and not dead else D["now"],
                          raw=dict(self.leakraw(P.DUCT, LIGHT["doom"] + (32 if lamp else 0)), **(pan if walk_lamp else {})))
                if walk_lamp and dead:
                    nw["ctex"] = DUCT_DEAD
                th = dict(light=D["then_pool"] if lamp else D["then"], raw=dict(pan if walk_lamp else {}))
                made = t.room(d.box(ua, va, ub, vb), **k, now=nw, then=th)
                if kind != "walk":
                    self.duct_pipes.update((si, kind) for si in made)
        for v in (c0, c1):                                           # the walls over the mouths
            t.line(d.p(0, v), d.p(W, v), dontpegtop=True)
        # off the crawl, under the main, Doom's only: a closet behind a Doom door (no lock), the duct's secret
        self.doom_door(d.p(W, d.DOOR_V[0]), d.p(W, d.DOOR_V[1]), d.out(1), P.DUCT, 0, floor=-128, kind="duct")
        self.area(d.box(*d.CLOSET), P.DUCT, "duct", floor=-128, ceil=-32, step=128, only=NOW, lamps=False,
                  now=dict(special=1024))
        for i in range(8):
            stair(c1 + 24 * i, c1 + 24 * (i + 1), -128 + 16 * (i + 1))
        stair(c1 + 192, d.LEN, 0, tall=False)                        # the north landing, HN in the bore's wall
        self.fire("HN", d.p(0, c1 + 192), d.p(0, d.LEN), d.out(-1), high=108, at=d.p(32, c1 + 256),
                  notes=("b", "b+"))                                     # (the duct's face: the landing's end wall)

    # --- the building -----------------------------------------------------------------------------------------------
    def room_door(self, region, a, b, out, *, floor=0, ceil=128):
        """An open doorway 16 deep (a-b its 64 mouth, `out` through it) between two places of one region."""
        c, d = (a[0] + out[0] * 16, a[1] + out[1] * 16), (b[0] + out[0] * 16, b[1] + out[1] * 16)
        xs, ys = sorted({a[0], b[0], c[0], d[0]}), sorted({a[1], b[1], c[1], d[1]})
        self.area((xs[0], ys[0], xs[-1], ys[-1]), region, "spine", floor=floor, ceil=floor + ceil, step=128,
                  lamps=False)

    def wing(self, region, boxes, name, a, b, out, kind="wing", step=160, ceil=CEIL, notes=("b+", "b+")):
        """A wing (its boxes, each a room of the region) behind fire door `name`, a-b its mouth in the corridor's
        wall, `out` into the wing."""
        for box in boxes:
            self.area(box, region, kind, step=step, ceil=ceil)
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        side = (-out[1], out[0]) if out[0] == 0 else (out[1], -out[0])
        self.fire(name, a, b, out, at=(mid[0] - out[0] * 32 + abs(side[0]) * 96, mid[1] - out[1] * 32 + abs(side[1]) * 96),
                  notes=notes)

    def build(self):
        m, t = self.m, self.t
        x0, x1 = DOOR
        # the hall: the start
        hb = HALL_BOX
        self.area(hb, P.HALL, "hall", ceil=256, step=256)
        self.frame(101, (-1584, hb[1]), (-1520, hb[1]), (0, -1))
        self.frame(102, (hb[0], -7088), (hb[0], -7024), (-1, 0))
        self.far(GREEN, (-848, hb[1]), (-784, hb[1]), (0, -1))
        # the porter's lodge: THEN an ordinary doorway in the hall's east wall, NOW the wall (as E1); its closet
        # a Doom door (no lock): the secret, for a lodge given away with GREEN (hung THEN in 118, the hall taken)
        t.room((-560, -7120, -544, -6992), floor=0, ceil=128, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF",
               only=THEN)
        with self.no_after():                                                     # (AFTER: shut behind its wall)
            self.area(LODGE_BOX, P.LODGE, "wing", ceil=160, step=192)
        self.frame(118, (LODGE_BOX[2], -7088), (LODGE_BOX[2], -7024), (1, 0))
        self.doom_door((-384, LODGE_BOX[3]), (-320, LODGE_BOX[3]), (0, 1), P.LODGE, 0)
        self.area((-416, -6816, -288, -6688), P.LODGE, "wing", ceil=96, step=128, only=NOW, lamps=False,
                  now=dict(special=1024))                                        # the secret: Doom's closet
        # the corridor: its eight stretches, the fire doors between them, the offices
        for r in P.STRETCHES:
            self.area(STRETCH_BOX[r], r, "spine", step=128)
        for name, (a, b, out, notes) in CORRIDOR_DOORS.items():
            mid = ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)
            self.fire(name, a, b, out, at=(mid[0] - out[0] * 32, mid[1] - out[1] * 32), notes=notes)
        for r, rooms in OFFICES.items():
            floor = UP if r in (P.U1, P.U2, P.U3, P.U4) else 0
            for box, (a, b), out in rooms:
                with self.no_after() if floor else nullcontext():     # (the floor above: not AFTER)
                    self.area(box, r, "wing", floor=floor, ceil=floor + (128 if floor else CEIL), step=128)
                    self.room_door(r, a, b, out, floor=floor, ceil=96 if floor else 128)
        self.frame(103, *FRAME103)
        self.frame(104, (720, -4336), (784, -4336), (0, -1))
        self.frame(105, (1264, -2448), (1264, -2384), (1, 0))
        self.frame(106, (x0, -600), (x0, -536), (-1, 0))
        self.far(RED, (x1, -400), (x1, -336), (1, 0))
        # the wings, each behind its fire door in the corridor's wall
        self.wing(P.W1, [W1_BOX], "FW1", (-1264, -6144), (-1264, -6016), (-1, 0))
        self.frame(107, (W1_BOX[0], -6112), (W1_BOX[0], -6048), (-1, 0))
        self.wing(P.E2, [E2_BOX], "FE2", (-656, -4336), (-528, -4336), (0, -1))
        self.frame(108, *FRAME108)
        self.wing(P.W3, W3_BOXES, "FW3", (288, -4208), (416, -4208), (0, 1))
        self.frame(109, (300, W3_BOXES[1][3]), (364, W3_BOXES[1][3]), (0, 1))
        self.wing(P.E3, [E3_BOX], "FE3", (1264, -4336), (1264, -4208), (1, 0), notes=("a", "b+"))
        self.frame(110, (1732, E3_BOX[1]), (1796, E3_BOX[1]), (0, -1))
        self.wing(P.W4, [W4_BOX], "FW4", (1264, -3504), (1264, -3376), (1, 0))
        self.frame(111, (W4_BOX[2], -3472), (W4_BOX[2], -3408), (1, 0))
        self.wing(P.E4, [E4_BOX], "FE4", (1264, -2016), (1264, -1888), (1, 0))
        self.frame(112, (1732, E4_BOX[3]), (1796, E4_BOX[3]), (0, 1))
        self.wing(P.ST, [ST_BOX], "FST", (588, -848), (716, -848), (0, 1), kind="store")
        self.frame(113, (ST_BOX[2], -500), (ST_BOX[2], -436), (1, 0))
        self.wing(P.NS, NS_BOXES, "FNS", (288, -976), (416, -976), (0, -1))
        self.frame(114, (300, NS_BOXES[0][1]), (364, NS_BOXES[0][1]), (0, -1))
        # E1, the specimen room: no fire door; THEN an ordinary doorway from A, NOW the wall
        self.area(E1_BOX, P.E1, "wing", step=160)
        t.room((-1136, -6080, -1120, -5952), floor=0, ceil=128, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF",
               only=(THEN, AFTER))                                              # (AFTER: open, as THEN's)
        self.frame(115, (E1_BOX[2], -6048), (E1_BOX[2], -5984), (1, 0))
        self.frame(116, (-768, E1_BOX[1]), (-704, E1_BOX[1]), (0, -1))
        # E2's strongroom: a Doom door (the blue card) in its south wall
        self.doom_door((-624, E2_BOX[1]), (-560, E2_BOX[1]), (0, -1), P.E2, 130)
        self.area(STRONG_BOX, P.E2, "store", step=128, only=(NOW, AFTER), ceil=128)
        self.open_door_after((-624, E2_BOX[1]), (-560, E2_BOX[1]), (0, -1), P.E2, 130)
        # the stores' closet: a Doom door (the red skull) in their north wall; Doom's supplies in it and the machine's
        # first key (things())
        self.doom_door((620, ST_BOX[3]), (684, ST_BOX[3]), (0, 1), P.ST, 129)
        self.area(ST_CLOSET, P.ST, "store", step=128, only=(NOW, AFTER), ceil=128)
        self.open_door_after((620, ST_BOX[3]), (684, ST_BOX[3]), (0, 1), P.ST, 129)
        # W3's stair, up the strip west of the stair hall: whole while W3 is not taken; taken, a pit of nukage 16
        # deep (its steps are the region's tag); its landing, DU1 into the gallery
        # (AFTER none of it: W3's stair and the north stair are gone, the gallery with them; the foot of W3's and the
        # north stair's lower flight a heap of rubble AFTER: tools/map_opendoor_after.py)
        after_off = self.no_after()
        after_off.__enter__()
        self.stair_rooms |= set(self.area((x0, W3_FOOT, x1, W3_FOOT + 64), P.W3, "wing", step=128, lamps=False))
        for i in range(16):                                                                     # (the stair's foot)
            y = W3_FOOT + 64 + 32 * i
            z = 16 * (i + 1)
            self.stair_steps |= set(t.room((x0, y, x1, y + 32), floor=z, ceil=UCEIL, **STYLE["wing"],
                   now=dict(light=LIGHT["now"], id=REGION_TAG + P.W3,
                            raw=dict(self.leakraw(P.W3, damage=5), **heights(floors=(z, -16)),
                                     user_look=self.t.look(dict(DOOMLOOK[P.W3], **{FA: "NUKAGE1"})))),
                   then=dict(light=LIGHT["then"])))
        assert W3_FOOT + 64 + 32 * 16 == W3_LANDING[0]
        self.stair_rooms |= set(self.area((x0, W3_LANDING[0], x1, W3_LANDING[1]), P.W3, "wing", floor=UP, ceil=UCEIL,
                                          step=128, lamps=False))
        # the gallery: U1..U4 up the court's west side, fire doors between
        for k, r in enumerate((P.U1, P.U2, P.U3, P.U4)):
            self.area((x0, U_Y[2 * k], x1, U_Y[2 * k + 1]), r, "spine", floor=UP, ceil=UCEIL, step=128)
        # the north stair: DU2 from U4 to its head, its upper flight down north to a landing at 128, and its lower
        # flight east from the landing into the wing (THEN only: NOW the landing stands 128 over the floor)
        assert U_Y[-1] + 16 == NS_HEAD[0]
        self.stair_rooms |= set(self.area((x0, NS_HEAD[0], x1, NS_HEAD[1]), P.NS, "wing", floor=UP, ceil=UCEIL,
                                          step=128, lamps=False))
        for i in range(8):
            y = NS_HEAD[1] + 32 * i
            self.stair_steps |= set(self.area((x0, y, x1, y + 32), P.NS, "wing", floor=UP - 16 * (i + 1), ceil=UCEIL,
                                              step=128, lamps=False))
        # their fire doors (the notices on the strip's west wall: the court's windows are on its east)
        self.fire("DU1", (x0, W3_LANDING[1]), (x1, W3_LANDING[1]), (0, 1), floor=UP, high=UCEIL - 4,
                  at=(-96, W3_LANDING[1] - 32), notes=("a", "a"))
        for k, name in enumerate(["DUa", "DUb", "DUc"]):
            yb = U_Y[2 * k + 1]
            self.fire(name, (x0, yb), (x1, yb), (0, 1), floor=UP, high=UCEIL - 4, at=(-96, yb - 32), notes=("a", "a"))
        self.fire("DU2", (x0, NS_HEAD[0]), (x1, NS_HEAD[0]), (0, -1), floor=UP, high=UCEIL - 4,
                  at=(-96, NS_HEAD[0] + 32), notes=("a", "a"))
        assert NS_HEAD[1] + 256 == NS_LANDING[0]
        self.stair_steps |= set(self.area((x0, NS_LANDING[0], x1, NS_LANDING[1]), P.NS, "wing", floor=128,
                                          ceil=UCEIL, step=128, lamps=False))
        for i in range(8):
            x = x1 + 32 * i
            z = 128 - 16 * (i + 1)
            self.stair_steps |= set(self.area((x, NS_LANDING[0], x + 32, NS_LANDING[1]), P.NS, "wing", floor=0,
                                              step=128, lamps=False, then=dict(floor=z)))
        assert x1 + 256 == NS_BOXES[1][0]
        # the duct: from E3 (HS) north to E4 (HN), 128 down in the middle (Level.duct, from DUCT)
        self.duct()
        after_off.__exit__(None, None, None)
        # the court and its windows; the light wells east of A and B and theirs; the yards outside and theirs
        self.court()
        self.wells()
        self.yards()
        # beyond D9: the vestibule, seven steps up to the ledge's floor, the throat (Entryway's line 1 at its end)
        self.area((x0, 336, x1, 384), P.SRC, "spine", step=256, lamps=False)
        for i in range(7):
            y = 384 + 24 * i
            self.area((x0, y, x1, y + 24), P.SRC, "spine", floor=8 * (i + 1), step=256, lamps=False)
        self.area((x0, 552, x1, 576), P.SRC, "spine", floor=LEDGE, step=256, lamps=False)
        self.area((-128, 576, -64, 704), P.SRC, "spine", floor=LEDGE, ceil=LEDGE + 104, step=128, lamps=False)
        if not self.classic:
            # Entryway's stand-in: a room of Doom's stone, the throat at its south end, the passage at its north
            # (through the neck, open: the room's wall goes on over it, as Entryway's line 302 does)
            m.sector([(-192, 704), (-192, 1664), (448, 1664), (448, 704)], floor=LEDGE, ceil=LEDGE + 200,
                     light=176, wall="STONE2", ftex="FLOOR0_1", ctex="CEIL3_3", raw=leak(P.SRC))
            m.line((NECK[0], NECK[1]), (NECK[2], NECK[1]), upper="STONE2", dontpegtop=True)
            t.after.room((-192, 704, 448, 1664), floor=LEDGE, ceil=LEDGE + 200, wall="STONE2", ftex="FLOOR0_1",
                         ctex="CEIL3_3")                                       # (AFTER as NOW: the stand-in)
        # THEN: the anteroom where Entryway is NOW
        t.then.room((-192, 704, 448, 1664), floor=LEDGE, ceil=LEDGE + 200, **STYLE["hall"], light=LIGHT["then"])
        # the passage north of Entryway's green corridor: the yellow door, DN, the night room. Its neck to the green
        # corridor (Entryway's line 302; in ajar.pk3 alone the stand-in room's wall) is open THEN, and NOW, past the
        # red skull's Doom door (below), since 2026-12-05 (PLAN.md, "MAP25: the yellow door NOW, the cloakroom's
        # backpack, AFTER one storey and its frames old": Entryway's green corridor runs on into the stub of the
        # passage and Doom's yellow door stands at its end, in full view once the neck's door is open; from 2026-12-03
        # to 12-05 a leaf shut for good, 12-02 to 12-03 open while the machine ran, until 11-30 open); the machine
        # hall's doorway in the stub's east wall is the passage's wall NOW
        # (map_opendoor_machine: the hall NOW stays sealed, never reached). NECK_TAG marks the neck NOW for the tests;
        # nothing moves it. AFTER the red skull's Doom door across it on Ajar's side of the seam (NECK_DOOR: its key
        # face north, to the passage; from Entryway's side it opens without a key; once open it stays open); NOW the
        # same door shut, in the stores' red door's look, its key face south, to Entryway, no key from the stub; once
        # open it stays open (since 2026-12-05: neck_door)
        self.area(NECK, P.SRC, "spine", floor=LEDGE, ceil=LEDGE + 128, step=128, lamps=False, only=THEN)
        assert NECK[2] - NECK[0] >= 64
        self.neck_door()
        self.area((288, 1728, 416, 1856), P.SRC, "spine", floor=LEDGE, ceil=LEDGE + 128, step=128, lamps=False)
        self.yellow_door((288, 1856), (416, 1856))
        self.area((288, 1872, 416, 2000), P.SRC, "spine", floor=LEDGE, ceil=LEDGE + 128, step=128, lamps=False)
        self.night_room()                                # (before DN: its button is on the night room's wall)
        self.fire("DN", (288, 2000), (416, 2000), (0, 1), floor=LEDGE, high=LEDGE + 124, at=(352, 1968),
                  notes=("b", "b+"))             # (the passage's east wall; the night room's south wall, NIGHT_WALL)
        # east of the passage, south of the yellow door: MAP21's machine hall at both times, its doors in the passage
        # (tools/map_opendoor_machine.py; PLAN.md, "MAP25, second version, part B"; BLUE's closet NOW)
        import map_opendoor_machine
        map_opendoor_machine.build(self)
        # the regions, limbo
        spots = {P.HALL: (-1200, -7048), P.LODGE: (-352, -7056), P.W1: (-1728, -6080), P.E1: (-736, -6016),
                 P.E2: (-592, -4664), P.W3: (344, -3816), P.E3: (1760, -4272), P.W4: (1720, -3442),
                 P.E4: (1760, -1944), P.ST: (652, -482), P.NS: (448, -1376), P.DUCT: DUCT.p(64, 1200),
                 P.NIGHT: (272, 2144), P.SRC: (-96, 360),
                 **{r: (rooms[0][0][0] + 40, rooms[0][0][1] + 40) for r, rooms in OFFICES.items()}}
                    # (a stretch's: in a corner of its first office)
        assert set(spots) == set(P.REGIONS), set(P.REGIONS) ^ set(spots)
        self.region_spots = list(spots.values())
        tags = {P.W3, P.E2, P.ST, P.LODGE, P.DUCT}
        for n, (x, y) in spots.items():
            t.region(n, x, y, source=n in P.SOURCES, tag=BRASS_TAG if n == P.NIGHT else REGION_TAG + n if n in tags else 0)
        t.limbo((1600, -7440, 2112, -6928), ceil=128, wall=CO, ftex=FC, ctex=KC)
        self.stair_faces()

    def stair_faces(self):
        """The stairs' walls (stair_wall): every wall of a step (self.stair_steps: W3's 16, the north stair's upper
        flight, its landing, its lower flight) not 192 high wears the picture of its own height, laid from the
        ceiling: its one-sided walls (mid), and its face over a lower ceiling beside it (upper, upper-unpegged: W3's
        side over the stair hall, the lower flight's start under the landing). The walls under a flight seen from the
        room beside it (W3's from the stair hall), and a face higher than a step's (the north stair's landing over the
        lower flight NOW, 128), are lower-unpegged, laid from that room's ceiling as its own wall is. (W3's landing and the north stair's head, 160 high and their pictures on them, keep MAP11's wall.) NOW's
        pictures are the region's look's too (user_look: the look's wall taken)."""
        m = self.m
        edges = {}
        for si, poly in enumerate(m._split()):
            for a, b in zip(poly, poly[1:] + poly[:1]):
                edges[(a, b)] = si
        self.stair_tex = {}                                  # name -> the regions it is on NOW
        for (a, b), si in sorted(edges.items()):
            s, o = m.sectors[si], edges.get((b, a))
            if si not in self.stair_steps:
                continue
            h, look = s["ceil"] - s["floor"], 3 if a[0] < 2976 else 2
            name = s["wall"] if h == CEIL else stair_wall(look, h)
            if o is None and h != CEIL:
                m.line(a, b, mid=name)
            elif o is not None and m.sectors[o]["ceil"] < s["ceil"]:
                m.line(a, b, upper=name, dontpegtop=True)
            else:
                continue
            if name != s["wall"]:
                self.stair_tex.setdefault(name, set()).add(s["raw"].get("user_leak", 0) if look == 3 else 0)
        for (a, b), si in edges.items():                     # (under a flight or a landing: its face toward a
            o = edges.get((b, a))                            # room beside it, or any face higher than a step's)
            if si in self.stair_steps and o is not None and m.sectors[o]["floor"] < m.sectors[si]["floor"] and (
                    o not in self.stair_steps | self.stair_rooms or m.sectors[si]["floor"] - m.sectors[o]["floor"] > 24):
                m.line(a, b, dontpegbottom=True)
        m.align |= set(self.stair_tex)
        for s in m.sectors:                                  # NOW taken: the look's wall
            raw = s.get("raw") or {}
            r = raw.get("user_leak")
            if raw.get("user_look") and r in DOOMLOOK and LA in DOOMLOOK[r]:
                extra = [f"{nm}={DOOMLOOK[r][LA]}" for nm, rs in sorted(self.stair_tex.items()) if r in rs]
                if extra:
                    raw["user_look"] += " " + " ".join(extra)

    def court(self):
        """The court: open to the sky (COURT_CEIL), floor 0, never entered, of no region (always the institute's), at
        both times; 16 off every wall of the building round it (COURT, less COURT_OUT) but where its windows are.
        A window (COURT_WINDOWS) is 16 deep in that 16: the corridor's half (8, its region, its look taken) and the
        court's half (8), the sill and the head between, and glass on the line between the halves, which nothing
        passes (players, monsters, shots, hitscans) and nothing sees through but the eye (blocksight; and it stops
        sound: blocksound, so that a shot across the court wakes nobody on the far side). The gallery's windows (on
        the floor above, UP) NOW and THEN alone (2026-12-05: AFTER has no floor above, and the court AFTER is one
        storey high, map_opendoor_after.one_storey)."""
        self.court_cells = open_cells(COURT, COURT_OUT)
        self.yard(self.court_cells, COURT_LIGHT)
        self.windows = []
        for region, (axis, at), lo, hi, out, floor, w, pier in COURT_WINDOWS:
            n = (hi - lo - pier) // (w + pier)
            free = hi - lo - n * w
            sill, head = (SILL, HEAD) if floor == 0 else (32, 128)
            for k in range(n):
                s0 = lo + round(free * (k + 1) / (n + 1) / 8) * 8 + w * k     # (on the 8s)
                a, b = ((at, s0), (at, s0 + w)) if axis == "x" else ((s0, at), (s0 + w, at))
                with self.no_after() if floor else nullcontext():
                    self.court_window(region, a, b, out, floor + sill, floor + head)
                self.windows.append((region, a, b, out, floor))

    def yard(self, cells, light):
        """Open ground of the court's kind on `cells` (each cut at 384, so that none is concave): floor 0, the sky at
        COURT_CEIL, no region, the court's paving and brick at each time, `light` (now, then)."""
        t = self.t
        for box in cells:
            xs2, ys2 = cuts(box[0], box[2], 384), cuts(box[1], box[3], 384)
            for i in range(len(xs2) - 1):
                for j in range(len(ys2) - 1):
                    t.room((xs2[i], ys2[j], xs2[i + 1], ys2[j + 1]), floor=0, ceil=COURT_CEIL, **STYLE["court"],
                           now=dict(light=light["now"]), then=dict(light=light["then"], **COURT_THEN))

    def wells(self):
        """The light wells east of A and B (WELLS, less WELL_OUT): yards of the court's kind, lit WELL_LIGHT, each
        16 off every wall of the building round it (checked here against every sector built so far), and their
        windows in A's and B's east wall (WELL_WINDOWS: as the court's, 64 wide, sill SILL, head HEAD; in
        self.windows with the court's)."""
        first = len(self.m.polys)
        self.well_cells = {k: open_cells(box, WELL_OUT, merge=True) for k, box in WELLS.items()}
        for name, cells in self.well_cells.items():
            for c in cells:
                self._clear(c, first, name)
            self.yard(cells, WELL_LIGHT)
        for region, a, b, out in WELL_WINDOWS:
            assert self._faces(a, b, out, self.well_cells), (a, b)
            self.court_window(region, a, b, out, SILL, HEAD, light=WELL_LIGHT)
            self.windows.append((region, a, b, out, 0))

    def yards(self):
        """The yards outside A's and B's west wall and C's north wall (YARDS): ground of the court's kind, lit as the
        court, each 16 off every wall of the building (checked here against every sector built so far, as are its
        boundary strips), and their windows (YARD_WINDOWS: as the court's, 64 wide, sill SILL, head HEAD; in
        self.windows with the court's and the wells'). On each side away from the building (its `low` sides) a
        boundary wall LOW_WALL high with the sky over it, Doom's way: beyond the edge a strip 16 deep, shut (its floor
        and its F_SKY1 ceiling both at LOW_WALL), so that the yard sees a lower face LOW_WALL high, the court's brick
        of each time laid from the yard's ceiling (lower-unpegged: its courses level with the flanks'), and over it
        nothing but the sky (the face between two sky ceilings is not drawn; a shut sector's sky is drawn down to it).
        Nothing beyond is ever seen."""
        first = len(self.m.polys)
        self.yard_cells = {}
        strips = []
        for name, (box, low) in YARDS.items():
            self._clear(box, first, name)
            self.yard_cells[name] = [box]
            x0, y0, x1, y1 = box
            for side in low:
                strip, a, b = {"w": ((x0 - 16, y0, x0, y1), (x0, y0), (x0, y1)),
                               "n": ((x0, y1, x1, y1 + 16), (x0, y1), (x1, y1))}[side]
                self._clear(strip, first, name + " (its boundary)")
                strips.append((strip, a, b))
        for name, cells in self.yard_cells.items():
            self.yard(cells, COURT_LIGHT)
        for strip, a, b in strips:
            self.t.room(strip, floor=LOW_WALL, ceil=LOW_WALL, **STYLE["court"],
                        now=dict(light=COURT_LIGHT["now"]), then=dict(light=COURT_LIGHT["then"], **COURT_THEN))
            self.t.line(a, b, dontpegbottom=True)
        for region, a, b, out in YARD_WINDOWS:
            assert self._faces(a, b, out, self.yard_cells), (a, b)
            self.court_window(region, a, b, out, SILL, HEAD)
            self.windows.append((region, a, b, out, 0))

    def _clear(self, c, first, name):
        """The box c is 16 off every sector of NOW among the first `first` (THEN's are laid NOW's way)."""
        for poly in self.m.polys[:first]:
            xs, ys = [p[0] for p in poly], [p[1] for p in poly]
            if min(xs) >= 2976:
                continue
            assert (min(xs) - c[2] >= 16 or c[0] - max(xs) >= 16 or min(ys) - c[3] >= 16
                    or c[1] - max(ys) >= 16), (name, c, poly)

    def _faces(self, a, b, out, cells):
        """The window a-b (in an x wall, `out` east or west, or a y wall, `out` north or south) faces the ground of
        `cells` (name -> boxes) all along its width: 16 out of it, a cell's near edge covers a..b."""
        ax = 0 if out[0] else 1                  # the coordinate across the wall
        at = a[ax] + 16 * (out[0] or out[1])
        lo, hi = sorted((a[1 - ax], b[1 - ax]))
        spans = sorted((c[1 - ax], c[3 - ax]) for c in sum(cells.values(), [])
                       if (c[ax] if (out[0] or out[1]) > 0 else c[ax + 2]) == at)
        y = lo
        for y0, y1 in spans:
            if y0 <= y < y1:
                y = y1
        return y >= hi

    def court_window(self, region, a, b, out, sill, head, light=COURT_LIGHT):
        def off(p, k):
            return (p[0] + out[0] * k, p[1] + out[1] * k)
        t = self.t
        kind = STYLE["spine"]
        t.sector([a, b, off(b, 8), off(a, 8)], floor=sill, ceil=head, **kind,
                 now=dict(light=LIGHT["now"] + 16, raw=self.leakraw(region)), then=dict(light=LIGHT["then"] + 16))
        t.sector([off(a, 8), off(b, 8), off(b, 16), off(a, 16)], floor=sill, ceil=head, **dict(STYLE["court"], ctex=KL),
                 now=dict(light=light["now"]), then=dict(light=light["then"], **COURT_THEN))
        t.line(off(a, 8), off(b, 8), mid="AJGLAS", midboth=True, blocking=True, blockhitscan=True,
               blockprojectiles=True, blocksight=True, blocksound=True)
        t.line(a, b, dontpegbottom=True, dontpegtop=True)            # the sill's face and the head's: as the wall runs

    def neck_door(self):
        """AFTER the red skull's Doom door across the neck (NECK_DOOR, its leaf 16 deep): the key face north (lock 129,
        Door_LockedRaise with no delay: once open it stays open), the face south, to Entryway, Door_Open (no key);
        the neck either side of it the spine's (map_opendoor_after.dress: Doom's by FALLBACK; its three sectors take
        no twin NOW, lv.after_no_twin, so that AFTER's neck stays as it was when NOW's was one sector).
        NOW (PLAN.md, "MAP25: the red skull's door at the neck is shut NOW, its lock to Entryway (built 2026-12-05)";
        on the morning of 12-05 it stood open with no special) the same door shut, in the look of the stores' red door
        (doom_door, the source's: always taken, its alcove standing open and moved by nothing): the neck's south piece
        (y 1664..1696, 32 deep) is its alcove to Entryway, 72 high, its two side walls the lock's strips (DOORRED);
        the leaf (NECK_DOOR, 16 deep) DOOR3, FLAT20, its jambs DOORRED, rising to 68; the north piece (y 1712..1728)
        72 high too, a plain reveal in the stub's own wall (no strips: no lock on that side). Over the mouth the walls
        go on: Entryway's green corridor's (in the classic package line 302, sewn by classic.py SEAM25; in ajar.pk3
        alone the stand-in room's STONE2 upper) and the stub's south wall. AFTER's door mirrored: the face to Entryway
        (the alcove's) the red skull's lock (Door_LockedRaise (0, 24, 0, 129): no delay, once open it stays open; no
        key, USE gives the lock's message and nothing else); the face to the stub Door_Open (0, 24), no key, it stays
        open. No monsteruse; nothing shuts it again and the machine does not move it. No lock on the stub's side:
        whoever stands in the stub with the door still shut came from behind the yellow door (BLUE's far side into the
        night room NOW, then the yellow door from behind with no key, which shuts again after him) and must never be
        shut in; by the model he carries the red skull anyway ("no BLUE without the red skull"), but the door does not
        lean on that. NECK_TAG on the neck's two pieces either side of the leaf (72 high: ledger25.zs NeckPiecesOpen).
        THEN the neck is the plain 128-high gap (the call in build())."""
        t = self.t
        x0, y0, x1, y1 = NECK
        ly0, ly1 = NECK_DOOR
        assert ly0 - y0 == 32 and ly1 - ly0 == 16
        self.doom_door((x0, y0), (x1, y0), (0, 1), P.SRC, 129, floor=LEDGE, always=True, delay=0, stays=True,
                       tag=NECK_TAG)
        self.area((x0, ly1, x1, y1), P.SRC, "spine", floor=LEDGE, ceil=LEDGE + 72, step=128, lamps=False, only=NOW,
                  now=dict(id=NECK_TAG))
        first = len(self.m.sectors)
        self.area((x0, y0, x1, ly0), P.SRC, "spine", floor=LEDGE, ceil=LEDGE + 128, step=128, lamps=False, only=AFTER)
        self.area((x0, ly1, x1, y1), P.SRC, "spine", floor=LEDGE, ceil=LEDGE + 128, step=128, lamps=False, only=AFTER)
        A = t.after
        leaf = A.sector([(x0, ly0), (x0, ly1), (x1, ly1), (x1, ly0)], wall="DOOR3", ftex="FLAT20", ctex="FLAT20",
                        floor=LEDGE, ceil=LEDGE, light=144)
        self.after_no_twin = set(range(first, len(self.m.sectors)))
        A.line((x0, ly1), (x1, ly1), special=13, args=(0, 24, 0, 129), playeruse=True, repeatspecial=True, exact=True,
               back=leaf)                                       # the red skull's lock; it stays open
        A.line((x0, ly0), (x1, ly0), special=11, args=(0, 24), playeruse=True, repeatspecial=True, exact=True,
               back=leaf)                                       # from Entryway's side: no key, it stays open
        for x in (x0, x1):
            A.line((x, ly0), (x, ly1), mid="DOORRED", dontpegbottom=True)

    def yellow_door(self, a, b):
        """NOW a Doom door across the passage, Entryway's yellow card's (131), in the source (always Doom's); THEN
        an open doorway."""
        m, t = self.m, self.t
        c, d = (a[0], a[1] + 16), (b[0], b[1] + 16)
        leaf = t.now.sector([a, c, d, b], floor=LEDGE, ceil=LEDGE, wall="DOORYEL", ftex="FLAT20", ctex="FLAT20",
                            light=176, raw=leak(P.SRC, doom=True))
        t.now.line(a, b, special=13, args=(0, 24, 150, 131), playeruse=True, repeatspecial=True, exact=True,
                   back=leaf, upper="DOORYEL")
        t.now.line(c, d, special=12, args=(0, 24, 150), playeruse=True, repeatspecial=True, exact=True, back=leaf,
                   upper="DOORYEL")
        for p, q in ((a, c), (b, d)):
            t.now.line(p, q, mid="DOORTRAK", dontpegbottom=True)
        t.then.room((a[0], a[1], b[0], b[1] + 16), floor=LEDGE, ceil=LEDGE + 128, wall="AJTRIM", ftex="AJTRIMF",
                    ctex="AJTRIMF", light=LIGHT["then"])
        # AFTER the same Doom door as NOW, the yellow card's lock (no region: it works whatever is taken)
        A = t.after
        leaf = A.sector([a, c, d, b], floor=LEDGE, ceil=LEDGE, wall="DOORYEL", ftex="FLAT20", ctex="FLAT20", light=144)
        A.line(a, b, special=13, args=(0, 24, 150, 131), playeruse=True, repeatspecial=True, exact=True, back=leaf,
               upper="DOORYEL")
        A.line(c, d, special=12, args=(0, 24, 150), playeruse=True, repeatspecial=True, exact=True, back=leaf,
               upper="DOORYEL")
        for p, q in ((a, c), (b, d)):
            A.line(p, q, mid="DOORTRAK", dontpegbottom=True)

    def night_room(self):
        """NOW ajarmap.way_home's room (BLUE's far side, the brass frame 117, BLUE's alone), in region NIGHT; the 64
        of runner before the brass frame Doom's stone while the room is taken. THEN the same room, plain, BLUE's
        far side's copy THEN (222) in its west end and the wall where the brass frame is NOW."""
        m, t = self.m, self.t
        x, y = NIGHT
        cover = dict(id=BRASS_TAG, raw=dict(leak(P.NIGHT, self.looks[P.NIGHT], 96),
                                            **heights(ceils=(LEDGE + 160, LEDGE), hold=True)))
        self.tagged(P.NIGHT, lambda: ajarmap.way_home(m, x, y, BLUE, only=True, floor=LEDGE, frame=P.BRASS,
                                                         cover=cover))
        self.no_brass_now()
        for s in m.sectors[-40:]:
            if s.get("raw", {}).get("user_leak") == P.NIGHT and "user_look" not in s["raw"]:
                s["raw"].update(user_look=self.looks[P.NIGHT], user_dlight=144)
        X, Y = t.then.P((x, y))
        ajarmap.room(m, [X, X + 320], [Y, Y + 96, Y + 160, Y + 256], lambda i, j: j == 1, ceil=LEDGE + 160,
                     light=200, wall="AJXW2", ftex="AJXG2", rug="AJXR2", ctex="AJXC2", floor=LEDGE)
        t.used(far_id(BLUE) + THEN_ID, "BLUE's far side THEN")
        ajarmap.recess(m, (X, Y + 96), (X, Y + 160), (-1, 0), LEDGE, far_id(BLUE) + THEN_ID, far_id(BLUE),
                       far_colour=BLUE)
        # AFTER the room again, way_home's: BLUE's far side AFTER (262) and a brass frame of its own (BRASS_AFTER, BLUE's
        # alone), the 64 before it covered while DN is open THEN (DN's tag: a cause's sector AFTER stands at its
        # setting at once, then.zs), as NOW's is while the room is taken; hung there BLUE ends the level as in NOW's
        X, Y = t.after.P((x, y))
        far = t.after.far_line(BLUE)
        t.used(far, "BLUE's far side AFTER")
        t.used(BRASS_AFTER, "the brass frame AFTER")
        dn = LEAF_TAG + list(P.FIRE).index("DN")
        ajarmap.way_home(m, X, Y, BLUE, only=True, floor=LEDGE, frame=BRASS_AFTER, far=far,
                         cover=dict(id=dn, raw=heights(ceils=(LEDGE + 160, LEDGE), hold=True)))
        self.night_after = (X, Y)

    def no_brass_now(self):
        """NOW the brass frame (P.BRASS) is no way out (2026-12-03, PLAN.md "MAP25: the machine is the way AFTER, in one
        step": the night room NOW is sealed): way_home's recess stays (AFTER's twin for map_opendoor_after.dress, the
        cover's region), its line a plain shut frame (no portal, no id, blocking everything), its mouth no USE, no
        AjarFrame thing. BLUE's far side NOW (far_id(BLUE)) stays: the door's own, wherever it hangs NOW."""
        m = self.m
        frames = [k for k, pr in m.lineprops.items() if pr.get("id") == P.BRASS and pr.get("special") == 156
                  and all(AFTER_X < v[0] < 2976 for v in k)]
        mouths = [k for k, pr in m.lineprops.items() if pr.get("special") == 130 and tuple(pr.get("args", ()))[:1] == (P.BRASS,)
                  and all(AFTER_X < v[0] < 2976 for v in k)]
        things = [i for i, th in enumerate(m.things) if th["type"] == ajarmap.FRAME_T and th.get("id") == P.BRASS]
        assert len(frames) == len(mouths) == len(things) == 1, (frames, mouths, things)
        pr = m.lineprops[frames[0]]
        for key in ("id", "special", "args"):
            pr.pop(key, None)
        pr.update(blocking=True, blockeverything=True)
        pr = m.lineprops[mouths[0]]
        for key in ("special", "args", "playeruse", "repeatspecial"):
            pr.pop(key, None)
        del m.things[things[0]]

    def notice_looks(self):
        """A region taken: its notices are Doom's wall too (they are walls of its sectors: the look names them)."""
        for s in self.m.sectors:
            raw = s.get("raw") or {}
            r = raw.get("user_leak")
            if r in self.notes and raw.get("user_look"):
                doom = DOOMLOOK.get(r, {})
                extra = " ".join(f"{tex}={doom[Part]}" for tex, part in sorted(self.notes[r]) for Part in doom
                                 if isinstance(Part, ajarthen.Part) and Part == part
                                 or part == "XW" and Part == NIGHT_WALL)          # (DN's button in the night room)
                if extra and extra not in raw["user_look"]:
                    raw["user_look"] = raw["user_look"] + " " + extra

    def tenants(self):
        """Doom's monsters and supplies, each a thing of its region (tid DOOMS: there while the region is taken), and
        the key ambushes; then the budget, by region (budget.reckon): its supplies' damage at least 1.6 times its
        tenants' hit points at every skill."""
        import budget
        m, t = self.m, self.t
        avoid = [START, CLOCKED_AT, GREEN_AT, RED_AT, BLUE_AT, *KEYSPOT.values(),
                 *self.region_spots, *((NIGHT[0] + cx, NIGHT[1] + cy) for cx in (32, 288) for cy in (48, 208))]
        self.region_of = {}                              # thing index -> region (the budget)
        reserved = {}                                    # key -> its ambushers in parts of regions (ambush_spots)
        def put(region, x, y, type, **k):
            self.region_of[len(m.things)] = region
            t.now.thing(x, y, type, id=DOOMS, **k)
        def waves_in(region, files):
            """{key: [(index, wave)]}: the key ambushes' waves that stand in parts of this region, its files (files)
            or its first room's parts (WHERE)."""
            out = {}
            for name, (r_, waves) in AMBUSHES.items():
                for j, w in enumerate(waves):
                    if w[3] and stands_in(r_, w[3]) == region and isinstance(w[3], tuple) == files:
                        out.setdefault(name, []).append((j, w))
            return out
        for region, (boxes, mix, weapon) in TENANTS.items():
            kinds = [k for k, n in mix for _ in range(n)]
            area = sum((b[2] - b[0]) * (b[3] - b[1]) for b in boxes)
            share = [round(len(kinds) * (b[2] - b[0]) * (b[3] - b[1]) / area) for b in boxes]
            share[0] += len(kinds) - sum(share)
            mons, rest = [], []
            for k, (b, n) in enumerate(zip(boxes, share)):
                sp = spread(b, 2 * n + (8 if k == 0 else 1), avoid=avoid)
                mons += sp[0:2 * n:2]
                rest += sp[1:2 * n:2] + sp[2 * n:]
            # the key ambushes' files in this region's corridor (FILE): their spots first, so that its tenants keep
            # clear of them (they stand on the corridor's centre line, where spread() puts tenants too)
            placed, taken = [], []             # (x, y, radius): its tenants; (x, y, radius, wave): its ambushers
            for name, ws in waves_in(region, True).items():
                reserved.setdefault(name, []).extend(self.ambush_spots(name, boxes, ws, avoid, placed, taken))
            for kind in sorted(kinds, key=lambda k: -RADIUS.get(k, 20)):
                r = RADIUS.get(kind, 20)
                spot = next(p for p in mons + rest if all(max(abs(p[0] - a), abs(p[1] - b)) > r + rb + 8
                                                        for a, b, rb, *_ in placed + taken))
                (mons if spot in mons else rest).remove(spot)
                placed.append((*spot, r))
                put(region, *spot, kind, angle=270 if region in P.STRETCHES else 90)
            rest = mons + rest
            if weapon:
                put(region, *rest.pop(), weapon)
            # the key ambushes that stand in parts of this region's first room (WHERE): their spots now, clear of its
            # tenants, so that its supplies keep clear of them (laid below, in AMBUSHES' order)
            for name, ws in waves_in(region, False).items():
                reserved.setdefault(name, []).extend(self.ambush_spots(name, boxes, ws, avoid, placed, taken))
            rest = [p for p in rest
                    if all(max(abs(p[0] - a), abs(p[1] - b)) >= rb + AMBUSH_CLEAR for a, b, rb, *_ in taken)]
            hp = sum(budget.HP[k] for k in kinds) + sum(budget.HP[k] * n for name, (r_, waves) in AMBUSHES.items()
                                                         for k, n, after, where, skill in waves
                                                         if stands_in(r_, where) == region)
            have = sum(budget.DMG[budget.DROP[k][0]] * budget.DROP[k][1] for k in kinds if k in budget.DROP)
            items, i = [], 0
            while have < RATIO * hp:
                kind = SUPPLY[TIER.get(region, 2)][i % 3]
                items.append(kind)
                a, v = budget.AMMO[kind]
                have += budget.DMG[a] * v
                i += 1
            own = region in OWN_HEALTH                      # (U3, U4: health by its tenants, the fill in its offices)
            heal = sum(budget.HP[k] for k in kinds) if own else hp
            items += [2012] * max(1, heal // 500) + [2011] * (heal // 400)
            where = boxes
            if own:
                where = _O(region)
                rest = [p for p in rest if any(b[0] < p[0] < b[2] and b[1] < p[1] < b[3] for b in where)]
                if OWN_HEALTH[region] and 2011 in items:    # (U3's first stimpack where it was, in the gallery)
                    items.remove(2011)
                    put(region, *OWN_HEALTH[region], 2011)
            if len(items) > len(rest) and taken:            # (E1: the red skull's ambush asks for more)
                rest += more_spots(where, len(items) - len(rest), avoid, placed + [w[:3] for w in taken], rest)
            assert len(items) <= len(rest), (region, len(items), len(rest))
            for kind, (x, y) in zip(items, rest):
                put(region, x, y, kind)
        # the key ambushes
        for name, (region, waves) in AMBUSHES.items():
            assert all(k in budget.HP and k in budget.NAME for k, n, after, where, skill in waves), name
            assert all(where in WHERE + (None,) or isinstance(where, tuple) and len(where) == 3 and where[0] == FILE
                       and where[1] in TENANTS for k, n, after, where, skill in waves), name
            row = [(k, after, skill) for k, n, after, where, skill in waves if not where for _ in range(n)]
            mine = [(th["x"], th["y"]) for i, th in enumerate(m.things) if self.region_of.get(i) == region]
            spots = []                                     # its rooms in turn, on the 16s, clear of its tenants
            for box in TENANTS[region][0]:
                for y in range(box[1] + 48, box[3] - 47, 16):
                    for x in range(box[0] + 48, box[2] - 47, 16):
                        if (len(spots) < len(row) and all(abs(x - a) > 72 or abs(y - b) > 72 for a, b in avoid)
                                and all(max(abs(x - a), abs(y - b)) >= 56 for a, b in mine + spots)):
                            spots.append((x, y))
            assert len(spots) == len(row), (name, region)
            laid = [(k, x, y, 90, after, skill, region) for (k, after, skill), (x, y) in zip(row, spots)]
            laid += [e[1:] for e in sorted(reserved.get(name, []), key=lambda e: e[0])]     # (in the waves' order)
            for kind, x, y, angle, after, skill, stands in laid:
                i = m.ambushers = getattr(m, "ambushers", -1) + 1
                self.region_of[len(m.things)] = stands
                m.thing(x, y, ajarmap.AMBUSH_T, angle=angle, id=ADOPTED,
                        args=(AMBUSH_KEY, kind, after, 0, P.KEYS[name][0]),
                        skill=skill if skill is not None else 1 if i % 2 == 0 else 3 if i % 4 == 3 else 2)
        self.ambush_laid = reserved                         # (the report)
        # the hall's own (not Doom's: there at every time): a shotgun, shells, two green armours
        for x, y, kind in ((-1264, -7148, 2001), (-1136, -7148, 2049), (-1040, -7148, 2018), (-1328, -7148, 2018)):
            m.thing(x, y, kind)

    def ambush_spots(self, name, boxes, waves, avoid, placed, taken):
        """The spots of a key's waves that stand in parts of one region (its `boxes`): in its first room (WHERE) or
        in file in one of its rooms (FILE). `waves` [(index, wave)]; returns [(index, kind, x, y, angle, after, skill,
        region)] in the waves' order. Each on the 16s, 48 in from the walls (a file's 32 and its radius and 8: two
        abreast across a 128 gallery), clear (72) of `avoid` and of the frames' mouths, clear of the tenants `placed`
        and of the spots before it (`taken`, which it adds to: (x, y, radius, wave)) by both radii and 8; a file's
        only of its own wave's (a spot of a later wave still stood on waits until it is free,
        AjarHandler.AmbushTick); the nearest such to its target: a wave's targets spread over its part, or a file's
        own (one wave: the same `after` and `where`). Facing the key."""
        import math
        kx, ky = KEYSPOT[name]
        shut = list(avoid) + getattr(self, "mouths", [])
        def cands(box, margin=48):
            x0, y0, x1, y1 = box
            up = lambda v: -(-v // 16) * 16                # (on the 16s: the first room's walls may not be)
            return [(x, y) for y in range(up(y0 + margin), y1 - margin + 1, 16)
                    for x in range(up(x0 + margin), x1 - margin + 1, 16)
                    if all(abs(x - a) > 72 or abs(y - b) > 72 for a, b in shut)]
        x0, y0, x1, y1 = boxes[0]
        mid = (x0 + x1) // 2
        corners = sorted(((x0 + 64, y0 + 64), (x0 + 64, y1 - 64), (x1 - 64, y0 + 64), (x1 - 64, y1 - 64)),
                         key=lambda c: -math.hypot(c[0] - kx, c[1] - ky))
        part = {"ring": lambda x, y: RING[0] <= math.hypot(x - kx, y - ky) <= RING[1],
                "west": lambda x, y: x <= mid,
                "corners": lambda x, y: True, "far": lambda x, y: True}
        def targets(where, n):
            if isinstance(where, tuple):
                assert len(where[2]) == n, (name, where, n)
                return list(where[2])
            if where == "ring":
                return [(kx + 128 * math.cos(math.radians(90 + 360 * j / n)),
                         ky + 128 * math.sin(math.radians(90 + 360 * j / n))) for j in range(n)]
            if where == "west":
                return spread((x0, y0, mid, y1), n, margin=48)
            if where == "corners":
                return [corners[j % 4] for j in range(n)]
            return [corners[0]] * n
        out, groups = [], {}
        for j, (kind, n, after, where, skill) in waves:
            groups.setdefault((after, where), []).extend([(j, kind, skill)] * n)
        for (after, where), wave in groups.items():
            if isinstance(where, tuple):                   # a file: in the region's room its targets are in
                box = next(b for b in boxes if all(b[0] < x < b[2] and b[1] < y < b[3] for x, y in where[2]))
                cand, inside, near, edge = cands(box, 32), lambda x, y: True, 32, box
            else:
                cand, inside, near = cands(boxes[0]), part[where], 192 if where in ("corners", "far") else None
                edge = None
            for (j, kind, skill), (tx, ty) in zip(wave, targets(where, len(wave))):
                r = RADIUS.get(kind, 20)
                clear = placed + [(a, b, rb) for a, b, rb, w in taken
                                  if w == (after, where) or not isinstance(where, tuple)]
                ok = [p for p in cand if inside(*p)
                      and (edge is None or min(p[0] - edge[0], edge[2] - p[0], p[1] - edge[1], edge[3] - p[1]) >= r + 8)
                      and all(max(abs(p[0] - a), abs(p[1] - b)) >= r + rb + 8 for a, b, rb in clear)]
                assert ok, (name, kind, where)
                x, y = min(ok, key=lambda p: (math.hypot(p[0] - tx, p[1] - ty), p))
                assert near is None or math.hypot(x - tx, y - ty) <= near, (name, kind, where, (x, y))
                taken.append((x, y, r, (after, where)))
                angle = round(math.degrees(math.atan2(ky - y, kx - x)) / 45) * 45 % 360
                out.append((j, kind, x, y, angle, after, skill, stands_in(AMBUSHES[name][0], where)))
        return out

    def night_empty(self):
        """The night room NOW is a dead end with nothing in it (2026-12-03): nothing lies in NIGHT_BOX but what the room
        itself is made of (NIGHT_OWN, way_home's). Called once every thing is laid (build())."""
        x0, y0, x1, y1 = NIGHT_BOX
        odd = [(i, th["type"], th["x"], th["y"]) for i, th in enumerate(self.m.things)
               if x0 <= th["x"] <= x1 and y0 <= th["y"] <= y1 and th["type"] not in NIGHT_OWN]
        assert not odd, f"MAP25: things NOW in the night room, which has nothing in it (index, type, x, y): {odd}"

    def budget(self):
        import budget
        m = self.m
        skills = m._skills()
        out, worst = [], {}
        for region in TENANTS:
            idx = [i for i, r in self.region_of.items() if r == region]
            if region == P.HALL:
                idx += [i for i, th in enumerate(m.things) if th["type"] in (2001, 2049, 2018) and "id" not in th]
            for level in (1, 2, 3, 4):
                r = budget.reckon([m.things[i] for i in idx], [skills[i] for i in idx], level)
                ratio = r["dmg"] / max(r["hp"], 1)
                assert ratio >= 1.6, (P.REGIONS[region], level, r)
                worst[level] = min(worst.get(level, 99), ratio)
        now = [i for i, th in enumerate(m.things) if th["x"] > AFTER_X]      # (AFTER's: map_opendoor_after.fight)
        totals = {lv: budget.reckon([m.things[i] for i in now], [skills[i] for i in now], lv) for lv in (1, 2, 3, 4)}
        self.monsters = {lv: sum(r["monsters"].values()) for lv, r in totals.items()}
        out.append("    MAP25 budget by region (" + str(len(TENANTS)) + " regions with tenants): the least ammunition "
                   "to hit points, " + ", ".join(f"skill {lv} x{w:.2f}" for lv, w in worst.items()))
        out.append("    MAP25 monsters NOW and THEN (with the key ambushes): " + ", ".join(f"skill {lv} {n}" for lv, n in self.monsters.items()))
        return out

    def things(self):
        m, t = self.m, self.t
        m.thing(*START, 1, angle=90)                                     # the start, in the hall
        t.clocked(*CLOCKED_AT, 90)
        ajarmap.door(m, GREEN, *GREEN_AT, angle=90)
        ajarmap.door(m, RED, *RED_AT, angle=90)                          # in E2's strongroom
        ajarmap.door(m, BLUE, *t.after.P(BLUE_AT), angle=90)              # AFTER, in the hall (the second half)
        t.now.thing(ST_CLOSET[0] + 84, 68, 2013, id=DOOMS)                # the stores' closet: a soul sphere, ...
        t.now.thing(ST_CLOSET[2] - 84, 68, 2019, id=DOOMS)                # ... a blue armour
        # ... and at its back, in the middle, the machine's first key (2026-12-02; ledger25.zs AjarFirstKey; PLAN.md
        # "MAP25: the machine's first key behind the stores' red door"): Doom's thing of the stores, as their supplies
        num, place = P.FIRST_KEY
        assert place == "ST_CL" and P.PLACES[place] == P.ST
        assert ST_CLOSET[0] < FIRST_KEY_AT[0] < ST_CLOSET[2] and ST_CLOSET[3] - 48 <= FIRST_KEY_AT[1] < ST_CLOSET[3] - 20
        assert FIRST_KEY_AT[0] == (ST_CLOSET[0] + ST_CLOSET[2]) // 2
        t.now.thing(*FIRST_KEY_AT, num, id=DOOMS)
        t.now.thing(-384, -6752, 2023, id=DOOMS)                        # the lodge's secret: a berserk pack, ...
        t.now.thing(-320, -6752, 2019, id=DOOMS)                        # ... a blue armour
        t.now.thing(*DUCT.p(240, 1132), 2013, id=DOOMS)                 # the duct's: a soul sphere, in its closet
        t.now.thing(-96, W3_LANDING[0] + 32, 2023, id=DOOMS)            # W3's landing, taken: a berserk pack at the
                                                                         # edge, before the drop into the pit
        for name, (num, place) in P.KEYS.items():
            x, y = KEYSPOT[name]
            t.now.thing(x, y, num, id=DOOMS)


START, CLOCKED_AT, GREEN_AT = (-1200, -7248), (-1552, -7348), (-816, -7348)
RED_AT = (-592, -5152)
BLUE_AT = CLOCKED_AT                # BLUE: AFTER, in the hall where the clocked door leans NOW (since 2026-12-03; until then
                                    # NOW in the machine hall's closet, MAP21's security post, behind the red skull's door)
KEYSPOT = {"blue card": (-1804, -6080), "yellow card": (-96, -2100), "red skull": (-704, -5948)}
FIRST_KEY_AT = (652, 180)           # the machine's first key: the stores' closet's back, in the middle (puzzle25.FIRST_KEY)

# --- tenants and supplies -----------------------------------------------------------------------------------------------
ZOM, SGT, IMP, PINK, SPEC, CG, HK, BARON, REV, CACO, MANC, ARACH = 3004, 9, 3001, 3002, 58, 65, 69, 3003, 66, 3005, 67, 68
RADIUS = {PINK: 30, SPEC: 30, HK: 24, BARON: 24, CACO: 31, MANC: 48, ARACH: 64}
def _S(r):
    """A stretch's corridor, less 96 at each end (its doors)."""
    x0, y0, x1, y1 = STRETCH_BOX[r]
    return (x0, y0 + 96, x1, y1 - 96) if y1 - y0 > x1 - x0 else (x0 + 96, y0, x1 - 96, y1)
def _U(k):
    return (DOOR[0], U_Y[2 * k], DOOR[1], U_Y[2 * k + 1])
def _O(r):
    return [box for box, door, out in OFFICES.get(r, ())]
# region -> (the boxes its tenants and its supplies stand in, its tenants at skill 3 (thinned below it), the weapon
# that is Doom's there): more and harder towards the source. A stretch's offices first: what is wider than the
# corridor bears stands in them (spread() fills the first box most)
TENANTS = {
    P.HALL: ([HALL_BOX], [(ZOM, 4), (SGT, 2)], None),
    P.LODGE: ([LODGE_BOX], [(IMP, 2)], None),
    P.A: (_O(P.A) + [_S(P.A)], [(ZOM, 8), (SGT, 4), (IMP, 2)], None),
    P.W1: ([W1_BOX], [(ZOM, 4), (IMP, 4), (SGT, 2)], 2002),
    P.E1: ([E1_BOX], [(IMP, 3), (PINK, 2)], None),
    P.B: (_O(P.B) + [_S(P.B)], [(ZOM, 8), (SGT, 4), (IMP, 4)], None),
    P.C: (_O(P.C) + [_S(P.C)], [(SGT, 4), (IMP, 6), (PINK, 2)], None),
    P.E2: ([E2_BOX, STRONG_BOX], [(IMP, 4), (SGT, 3), (CG, 2), (PINK, 2)], 82),
    P.D: (_O(P.D) + [_S(P.D)], [(ZOM, 2), (SGT, 4), (IMP, 6), (PINK, 3), (SPEC, 2)], None),
    P.W3: ([W3_BOXES[0]], [(IMP, 6), (CACO, 2)], None),
    P.E3: ([E3_BOX], [(IMP, 4), (CG, 3), (REV, 2)], 2003),
    P.DUCT: ([DUCT.box(0, DuctPlace.CRAWL_V[0], DuctPlace.W, DuctPlace.CRAWL_V[1])], [(PINK, 4), (SPEC, 2)], None),
    P.E: (_O(P.E) + [_S(P.E)], [(CG, 4), (IMP, 6), (PINK, 2), (HK, 2)], None),
    P.W4: ([W4_BOX], [(IMP, 5), (REV, 2), (CACO, 2)], None),
    P.E4: ([E4_BOX], [(CG, 4), (IMP, 4), (MANC, 1), (REV, 2)], 2004),
    P.F: (_O(P.F) + [_S(P.F)], [(CG, 4), (IMP, 4), (HK, 2), (CACO, 2)], None),
    P.U1: (_O(P.U1) + [_U(0)], [(IMP, 4), (SGT, 2)], None), P.U2: (_O(P.U2) + [_U(1)], [(IMP, 4), (PINK, 2)], None),
    P.U3: (_O(P.U3) + [_U(2)], [(IMP, 3), (SPEC, 2), (HK, 1)], None),
    P.U4: (_O(P.U4) + [_U(3)], [(IMP, 4), (CG, 2)], None),
    P.G: (_O(P.G) + [_S(P.G)], [(CG, 4), (IMP, 6), (REV, 2), (MANC, 1)], None),
    P.ST: ([ST_BOX], [(IMP, 4), (HK, 2)], None),
    P.NS: ([NS_BOXES[0]], [(IMP, 4), (CACO, 2), (ARACH, 1)], None),
    P.H: (_O(P.H) + [_S(P.H)], [(CG, 4), (IMP, 6), (HK, 2), (BARON, 1), (REV, 2)], None),
}
# (the night room NOW has no tenants: since 2026-12-03 it is reached only through BLUE itself, a dead end with no frame
# and nothing in it; Level.night_empty() asserts that nothing NOW but what the room is made of lies in NIGHT_BOX)
NIGHT_BOX = (NIGHT[0], NIGHT[1], NIGHT[0] + 320, NIGHT[1] + 256)
NIGHT_OWN = {35, ajarthen.LEAK_REGION_T}    # way_home's four candelabra; the region's own mark (t.region, AjarLeakRegion)
# Doom's keys bring more (AjarAmbush cause 67: args[4] the key's editor number; tid ADOPTED: a tenant of where it comes).
# key -> (the region it lies in, its waves in the order they are laid: (kind, count, after: the seconds it holds back
# once the key is taken (args[2]), where (WHERE: a part of the key's region's first room; a FILE: (FILE, the region,
# targets) in that region's room the targets are in; None: the key's region's rooms row by row from the first one's
# south-west corner, as all three were before 2026-11-29), skill: the lowest difficulty it is there on (None: thinned
# as ambushers are, ajarmap.ambush))). Laid in this order and counted in it for the thinning: the red skull's last,
# so that the blue card's and the yellow card's keep their difficulty (PLAN.md, "MAP25: the red skull's ambush,
# bigger"). Each a tenant of the region it stands in (its budget, its turn in tenants()). The yellow card's, 16 where
# there were 4 (a multiple of four: the red skull's and the machine hall's thinning as before), all with their skill:
# since 2026-12-02 from three sides at once, at 0, 3 and 6 s: hell knights abreast on the way home and the baron
# behind them, demons and spectres in file from the north and hell knights abreast after them, spectres and then
# chaingunners in U3's office (its "corners": its west half does not hold them besides the spectres). Nobody in the
# gallery's line shoots another's back or the other end: only hell knights and the baron throw along it (they do not
# hurt each other), the north presses with teeth, hitscan is in the office only (PLAN.md, "MAP25: the yellow card's
# ambush, three sides at once"; it was a pincer in files, 12, from 2026-12-01)
AMBUSH_KEY = 67
FILE = "file"
U3_SOUTH = (FILE, P.U3, ((-128, -2336), (-64, -2336)))         # U3's gallery, the way home, just south of the office
U3_END = (FILE, P.U3, ((-96, -2416),))                          # ... behind them, at its south end
U4_DUC = (FILE, P.U4, ((-96, -1936), (-96, -1856)))             # U4's gallery past DUc, in file (twice: 0 s and 3 s)
U4_BEHIND = (FILE, P.U4, ((-96, -1776), (-96, -1696)))          # ... behind them
U4_ABREAST = (FILE, P.U4, ((-128, -1856), (-64, -1856)))        # ... two abreast, the last
AMBUSHES = {"blue card": (P.W1, [(IMP, 4, 0, None, None), (SGT, 2, 0, None, None)]),
            "yellow card": (P.U3, [(HK, 1, 0, U3_SOUTH, 1), (HK, 1, 0, U3_SOUTH, 2),
                                   (PINK, 1, 0, U4_DUC, 1), (PINK, 1, 0, U4_DUC, 2),
                                   (SPEC, 1, 0, "west", 1), (SPEC, 1, 0, "west", 2),
                                   (PINK, 1, 3, U4_DUC, 1), (PINK, 1, 3, U4_DUC, 3),
                                   (SPEC, 1, 3, U4_BEHIND, 1), (SPEC, 1, 3, U4_BEHIND, 1),
                                   (CG, 1, 3, "corners", 1), (CG, 1, 3, "corners", 2), (CG, 1, 3, "corners", 3),
                                   (BARON, 1, 6, U3_END, 3),
                                   (HK, 1, 6, U4_ABREAST, 1), (HK, 1, 6, U4_ABREAST, 3)]),
            "red skull": (P.E1, [(HK, 2, 0, "ring", None), (IMP, 4, 0, "ring", None),
                                 (CG, 2, 2, "west", None), (PINK, 3, 2, "west", None),
                                 (REV, 2, 5, "corners", None), (CACO, 2, 5, "corners", None),
                                 (BARON, 1, 8, "far", 2)])}
# where a wave stands in the region's first room: "ring" round the key, RING from it; "west" its west half; "corners"
# its corners, the furthest from the key first; "far" the corner furthest from the key. Each spot 48 in from the
# walls, clear of `avoid` and of the frames' mouths (72), of the region's tenants and of each other by their radii
# (+8); the region's supplies keep AMBUSH_CLEAR more than an ambusher's radius off its spot. A FILE's spots are the
# nearest such to its targets (within 32; 32 in from the walls and the ambusher's radius and 8, not 48: since
# 2026-12-02 its ranks stand two abreast across the 128 gallery), clear of its own wave's (not of the other waves':
# a spot still stood on waits until it is free), laid before the region's tenants, which keep clear of them
WHERE = ("ring", "west", "corners", "far")


def stands_in(region, where):
    """The region a key's wave stands in: a FILE's own, else the key's (`region`)."""
    return where[1] if isinstance(where, tuple) else region
RING = (96, 160)
AMBUSH_CLEAR = 28                   # an item's radius (20) and 8
# regions whose medikits and stimpacks follow their own tenants' hit points only (the ambushers count for ammunition
# alone) and whose fill stands in their offices only, the gallery kept for the fight; a place: where its first
# stimpack stands instead (U3's, in the gallery, as before). Since 2026-12-02 (PLAN.md, "MAP25: the yellow card's
# ambush, three sides at once"): the first build of it had 22 supplies in U3, ten of them in the gallery at the hell
# knights' feet
OWN_HEALTH = {P.U3: (-96, -2226), P.U4: None}
# supplies, by tier (the stretches' order): what fills a region's ammunition to RATIO times its tenants' hit points
SUPPLY = {0: (2049, 2048, 2008), 1: (2049, 2048, 2046), 2: (2049, 2046, 17)}
RATIO = 2.0
TIER = {**{r: 0 for r in (P.HALL, P.LODGE, P.A, P.W1, P.E1, P.B, P.C, P.E2)},
        **{r: 1 for r in (P.D, P.W3, P.E3, P.DUCT, P.E, P.W4, P.U1, P.U2)}}


def spread(box, n, margin=64, step=64, avoid=()):
    """n spots spread over the box (a lattice `step` apart, `margin` in from its walls), none within 72 of `avoid`."""
    def axis(lo, hi):
        if hi - lo <= 2 * margin:
            return [(lo + hi) // 2]
        k = max(1, (hi - lo - 2 * margin) // step)
        return [lo + margin + (hi - lo - 2 * margin) * i // k for i in range(k + 1)]
    pts = [(x, y) for y in axis(box[1], box[3]) for x in axis(box[0], box[2])
           if all(abs(x - a) > 72 or abs(y - b) > 72 for a, b in avoid)]
    if len(pts) < n and step > 32:
        return spread(box, n, margin, step - 16, avoid)
    assert len(pts) >= n, (box, n, len(pts))
    return [pts[(i * len(pts)) // n] for i in range(n)] if n else []


def more_spots(boxes, n, avoid, things, have):
    """n more spots for supplies in the boxes (a region short of them: E1 with the red skull's ambush), on the 16s and
    48 in from the walls, clear (72) of `avoid`, AMBUSH_CLEAR more than each of `things` (x, y, radius: its tenants
    and ambushers) and 40 off each of `have` and of each other; each the one furthest from all of these."""
    cand = [(x, y) for b in boxes for y in range(b[1] + 48, b[3] - 47, 16) for x in range(b[0] + 48, b[2] - 47, 16)
            if all(abs(x - a) > 72 or abs(y - c) > 72 for a, c in avoid)
            and all(max(abs(x - a), abs(y - c)) >= r + AMBUSH_CLEAR for a, c, r in things)]
    near = [(a, c) for a, c, r in things] + list(have)
    out = []
    for _ in range(n):
        ok = [p for p in cand if all(max(abs(p[0] - a), abs(p[1] - c)) >= 40 for a, c in list(have) + out)]
        assert ok, (boxes, n, len(out))
        p = max(ok, key=lambda p: (min(max(abs(p[0] - a), abs(p[1] - c)) for a, c in near + out), p))
        out.append(p)
    return out


def build(classic=False):
    """The level (Level: its map .m); classic: no stand-in for Entryway (tools/classic.py sews Entryway in)."""
    lv = Level(classic)
    lv.build()
    import map_opendoor_after                         # AFTER: the rubble, the breach (the second half: map_opendoor_after.py)
    map_opendoor_after.build(lv)
    import map_opendoor_theatre                       # THEN: YELLOW's trip to the theatre (the porter's door, MAP03's part)
    with lv.no_after():
        map_opendoor_theatre.build(lv)
    lv.things()
    map_opendoor_after.things(lv)
    lv.notice_looks()
    lv.tenants()
    import map_opendoor_machine                 # the last fight in the machine hall NOW, after the key ambushes
    fought = map_opendoor_machine.fight(lv)
    fought += map_opendoor_after.fight(lv)            # AFTER's (the second half), after NOW's: their thinning as it was
    lv.budgeted = lv.budget() + fought
    problems = ajarthen.check_ids(lv.m)
    assert not problems, problems
    # the look (tools/look25.py; AJAR_LOOK25: 0 the plain level, and look25 is not even imported)
    if (os.environ.get("AJAR_LOOK25") or "mix").strip() != "0":
        import look25
        look25.dress(lv)
    # AFTER's look (tools/look25_after.py; AJAR_AFTER25: 0 AFTER as built, and look25_after is not even imported)
    after_look = (os.environ.get("AJAR_AFTER25") or "mix").strip() != "0"
    if after_look:
        import look25_after
        look25_after.before_dress(lv)
    lv.budgeted.append(map_opendoor_after.dress(lv))  # (AFTER in Doom's textures: last, after the look NOW)
    if after_look:
        line = look25_after.dress(lv)
        if line:
            lv.budgeted.append(line)
    lv.night_empty()                                  # (every thing laid: the night room NOW has nothing in it)
    return lv


_lv = build()
m = _lv.m
MEASURE = P.check() + _lv.budgeted
MEASURE += __import__("map_opendoor_theatre").measure(_lv)
_odd = {n: h for n, h in _lv.hangs.items() if h != HANG and n not in P.SHUT}
MEASURE.append(f"    MAP25 fire doors: {len(_lv.buttons)} release buttons on {len({b[0] for b in _lv.buttons})} doors; "
               f"open THEN a leaf hangs {HANG} into the opening but at " + ", ".join(f"{n} {h}" for n, h in _odd.items())
               + "; faces without a notice: " + (", ".join(f"{n} {f}" for n, f, p, q, w in _lv.unnoticed) or "none")
               + f"; {len(NOTICES)} notice pictures; " + ", ".join(sorted(P.SHUT))
               + f" shuts itself THEN after {CLOSER} tics (a closer: no button, no hang)")
if getattr(_lv, "LOOKSPEC", None):
    import look25
    MEASURE.append("    " + _lv.MEASURE_LOOK)
    MEASURE += ["      " + n for n in look25.NOTES]
    MAPINFO = look25.mapinfo(_lv.LOOKSPEC)
    if getattr(_lv, "AFTERSPEC", None):             # (AFTER's look: its IWAD names precached too)
        import look25_after
        MAPINFO = look25_after.precache(MAPINFO, _lv)
        MEASURE += ["      " + n for n in look25_after.NOTES]
_xs = [x for poly in m.polys for x, y in poly if AFTER_X < x < 2976]
_ys = [y for poly in m.polys for x, y in poly if AFTER_X < x < 2976]
MEASURE.append(f"    MAP25: {len(m.sectors)} sectors, {len(m.things)} things; NOW {max(_xs) - min(_xs)} x {max(_ys) - min(_ys)}"
               f" (without Entryway), {len(P.REGIONS)} regions of 30")

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
