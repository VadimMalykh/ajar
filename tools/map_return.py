"""MAP28 "Return to Depot" (PLAN.md, "MAP28 "Return to Depot": the labs accepted; the outline of the first version"
"MAP28, stage 1: the hall, as built" and "MAP28, stage 2: the hill, as built"). STAGE 1: part 1, "A quarter to": the
machine hall at three times, the calibration wing, the rig, the way to the transit house. STAGE 2: part 2, the hill
(tools/map_return_hill.py, called below as HILL.build(m, t); its docstring has every coordinate of it): MAP07's
transit house (the Institute's stop, PORTERS' bay), the knoll, the bridge, the hillside, the ravine and the cave, at
NOW and THEN, and on the low road the goods cellar (its hoist round the gate, 2026-12-10); its low road runs on at x 1056 into STAGE 3: part 3, the depot (tools/map_return_depot.py, called at
the end). The three parts were joined on 2026-12-07 (PLAN.md, "MAP28: the three parts joined"): one level from AFTER's
alcove to the lane's exit lines; since 2026-12-09 to the night room behind MAP22's square at night (the last part, "The
last bus": tools/map_return_square.py), its brass frame with VIOLET in it; its second version (2026-12-09), "The last
bus" by the clock: the bus's doors 4 and 5 on the stop's clock, the line office, MAP05's station by night, two fights.

The times (tools/ajarthen.py, Times(after=True, side=True); src/zscript/then.zs):
  AFTER   y - 4096   the hall as MAP25 left it: Doom's walls, roofless, the dead machine, the clocked door's leaf in 161;
                     the opening fight (AFTER_COMPANY, AFTER_MORE, AFTER_HEAVY), the megasphere on the dais (no secret)
  NOW     y          nothing of stage 1; the hill forty years on, a quarter to noon (stage 2); the depot (stage 3)
  THEN    y + 4096   the 13th at 23.45, a quarter to midnight: the hall dark, the machine behind its shutter, the wing,
                     the rig bare, the door rest, the goods door bolted on the post's side, no colour door at all;
                     the way out to the transit house; the hill at night (stage 2)
  SIDE    y + 8192   the 15th at 11.45, held (quarter.zs AjarStillness): the hall lit, the cast in mid-move (map28.zs
                     Map28Scene), the wing, the rig wired, the door rest

THE LAYOUT RULES FOR THE WHOLE LEVEL (stages 2 and 3 must fit them):
  * The AjarThen thing at AT (NOW): every copy lies within 2048 of AT in y, so NOW's coordinates of anything of the
    level are inside y 848..4944 (THEN +4096, SIDE +8192, AFTER -4096 of those).
  * Stage 2's hill stands at MAP07's own coordinates: the transit house is the box (-448, 2960) to (-64, 3280), the
    knoll south of it; its north door (x -288..-224, y 3280..3296, THEN only) is where the covered way from the hall
    ends (built by stage 2; stage 1's temporary exit switch there is gone).
  * x 1040..3300 by y 850..3650 is the depot's (stage 3; moved 1024 north on 2026-12-09, the last part's square and
    night room in its south, y 850..1900), less the low road's north leg (x 1056..1152 from y 2448, stage 2's).
  * Frame numbers (NOW's n; THEN n + 20, SIDE n + 40, AFTER n + 60): 101 the machine (141 the 15th, its leaf 161
    AFTER), 102 the rig (142 the 15th, 122 bare on the 13th); 103 PORTERS' bay (123 THEN; the clocked door only) and
    104 the stump (124 THEN), stage 2's; 105, 106 reserved for stage 3. The hall's colour
    frames are on the 15th alone (only=SIDE): 134 f1, 135 f2, 136 f3; on the 13th the same three are dressing only
    (dummy_frame: no frame thing, no portal; 131..133 unused). Far sides on the 15th only (RED and BLUE of the 15th
    open there alone): RED 241 in the wing's corridor, BLUE 242 in the hall's south wall; YELLOW is stage 3's.
  * Thing ids of stage 1: 2801..2814 the cast of the 15th (Map28Scene), 2890 / 2891 the door rest on the 15th / 13th
    (night.zs NightStand), 2861 / 2862 the goods door's voice on the 13th / 15th, 2863 / 2864 the room door's (map28.zs
    Map28Voice). Sector tags: 2860 the goods door on the 13th, 2870 the rig's room's door (both days). DoomEdNums:
    20386 Map28Voice. Stage 2's ids, tags and causes: 2900..2949 (tools/map_return_hill.py); DoomEdNum 20387 Map28Bolt.

NOW's coordinates (THEN y + 4096, SIDE y + 8192, AFTER y - 4096):
  the hall      MAP25's (tools/map_opendoor_machine.py, its local frame of 1024 by 768) with its south-west corner at
                O = (-128, 3584): x -128..896, y 3584..4352, floor 0, ceiling 256. The machine 384..640 by 256..448 local,
                its mouth in its south face (local 480..544 at y 320): the 15th frame 141 (the clocked door's alone), AFTER
                161 (its leaf); the 13th a steel shutter over the mouth and no frame. The desk on its dais (local 416..608
                by 112..208), the clock on the south wall (local 640..768), the notice and the calendar on the west wall
                (local y 256..352), the banks (local x 0..64 and 960..1024, y 448..704; the 15th and the 13th).
                West doorway local y 352..416 (world 3936..4000): the 13th open to the corridor; the 15th shut doors
                (AJMHDR2); AFTER a shallow alcove where he starts. East doorway local y 352..416: shut doors (the 15th, the
                13th), stone AFTER.
                f1 west wall local y 160..224 (world 3744..3808), f2 east wall the same, f3 north wall local x 224..288
                (world x 96..160). BLUE's far side in the south wall, local x 832..896 (world 704..768), east of the clock.
  the wing      (the 15th and the 13th; AFTER that corner is the plain wall) off the hall's north-east corner: the doorway in
                the east wall at local y 704..768 (world x 896..912, y 4288..4352; CALIBRATION over it), then MAP21's
                security post (tools/post21.py laid at post21.Spot((-128, 3936))): x 912..1168, y 4160..4480: the porter's
                desk, the glazed pass office, the key board, the turnstile, a squeeze (ajarmap.squeeze, empty hands only,
                no monster) in its east wall at x 1168..1184, y 4384..4432;
                the goods door beside it (x 1168..1184, y 4224..4320, 96 wide): the 13th bolted on the post's side
                (ajarmap.bolted, tag 2860: USE from the post draws the bolt for good), the 15th sealed for the experiment;
                the corridor (the stretch) x 1184..1376, y 4096..4576, floor -20, ceiling 140: the plate NO DOORS PAST THIS
                POINT on its west wall (y 4448..4576), the clock (y 4096..4224); the door rest against its north wall (the
                USE line x 1216..1344 at y 4576, the stand thing at (1280, 4570) facing south; since 2026-12-11 a body in
                the notch behind it, two trestles and a rail, dress28.rest, 3D floors tagged 2892/2893 the 13th and
                2894/2895 the 15th, their control sectors at x 7808); RED's far side in its south
                wall (x 1248..1312, y 4096; the 15th);
                the rig's room R x 1392..1648, y 4224..4480 (the quarter lab's R moved by (1056, 3072)), its doorway from
                the corridor at x 1376..1392, y 4320..4384: the room's door (tag 2870, head 112 open; CALIBRATION over it,
                the plate DOOR HELD WHILE FRAME IS LIVE on its leaf), shut on both days while anything hangs in the rig
                (map28.zs Map28Rig); the rig
                in its east wall (x 1648, y 4320..4384): 142 the 15th (the clocked door only), 122 on the 13th (bare).
  the way out   (the 13th only) the corridor x -384..-144, y 3904..4032 from the west doorway; its south leg x -384..-224,
                y 3632..3904; the back door (x -320..-224, y 3616..3632); the covered way x -320..-192, y 3296..3616; at its
                south end (y 3280..3296, x -288..-224) the transit house's north door (stage 2). Lit (stage 2; the
                dressing, 2026-12-11, lit_way()): ceiling fittings (AJLITE) in the corridor (2), its leg (2) and the
                covered way (2), each with a pool (eight-sided rings since 2026-12-25, steps of 6 over 112), and the end lamp
                over the house's north door (END_LAMP, the way brightening toward it in steps of 6 to 196); in the hall the 13th's six ceiling
                fittings (FITTINGS13, their pools eight-sided rings over 120; the 15th the same fittings unlit, AJ28ALU) and the
                standing lamp by its west doorway (local (40, 296)), its pool likewise (hall_glows()). The corridor has the same three
                fittings since 2026-12-25 (STRETCH_FITTINGS; the 13th 96 -> 120, its end walls lit by END_WALLS).
  the hill      stage 2: tools/map_return_hill.py.

STAGE 3: part 3, the depot (tools/map_return_depot.py, called at the end; src/zscript/map28depot.zs; the tests
map28depottest.zs, MODES 9..11; PLAN.md, "MAP28, stage 3: the depot, as built"). NOW's coordinates, THEN y + 4096
(since 2026-12-09 the whole part lies 1024 further north than it was first built: map_return_depot.DY):
  the low road's end  (THEN) its upper stretch x 1152..1440, y 3472..3568, floor -128, ceiling -32 (stage 2's low road
                bends to it: map_return_hill.low_road); its mouth in the back lane's west wall at x 1440, a free drop
                of 96. Beside it the squeeze stair: a squeeze x 1424..1440, y 3408..3456, 48 flat, three steps of 24
                west, the landing x 1184..1232, a squeeze x 1184..1232, y 3456..3472 up into the low road (empty hands
                only, no monster)
  the back lane  (both times) x 1440..2240, y 3232..3616, floor -224, sky 256 up (THEN MAP07's stars: a sky transfer on
                x 1840, tag 2962). The works halt in its east wall (x 2240): LINE 4 y 3248..3312 (fixed doorway 45 NOW,
                46 THEN, to the stop), FITTERS y 3344..3408 (frame 105 NOW, 125 THEN, the clocked door's only), the
                clock (2950, at y 3472; its winder y 3440..3472, 2952; its stop switch y 3472..3504, 2951), LINE N4 y
                3536..3600 (doorway 47 NOW,
                48 THEN, to the shelter); each line a mouth 8 deep and a shutter 8 deep (causes and tags 2953 / 2954
                FITTERS, 2955 / 2956 LINE 4, 2957 / 2958 LINE N4, THEN / NOW)
  the shop      x 1600..2176, y 2880..3216, floor -224: THEN the fitters' shop locked for the night (its door x 1856..1952,
                y 3216..3232, and every locked thing of the depot: AjarThenLocked 2960), F in its south wall x 1856..1920
                (126 THEN, 106 NOW), PINK leaning at (1760, 3192); NOW a ruin, the north half under the sky, open to the
                back lane x 1728..2048, the lodger at (1888, 2976) (frame 106 alone). The leaf store (2026-12-10): THEN
                the shop's east end x 2040..2176 behind a partition x 2032..2040 (its barred window y 2896..3056, its
                roller shutter y 3088..3184, sector tag 2980, down; its chain on the store's face y 3184..3216, 2981;
                the shutter's words from the shop 2982), YELLOW leaning at (2152, 3136), J (frame 130, THEN alone, PINK's
                alone) in the east wall y 2912..2976, PINK's far side (226) in the south wall x 2056..2120; NOW the
                partition a line of rubble, PINK's far side 206 into a pocket x 2048..2128, y 2880..2928 choked by the
                fallen roof; the second company (8 ambushers, cause 10 + YELLOW) about F NOW. The store's ids: tag and
                things 2980..2982, frame 130, far sides 206 / 226 (voices Map28DepotVoice args[0] 8 the shutter, 9 the
                chain); the FITTERS bay (105 / 125) takes the clocked door only since 2026-12-10
  the stop      x 2560..2880, y 3264..3520 (LINE 4's far end, its west wall y 3360..3424): THEN shut, its way on (x 2880)
                locked; NOW the den
  the shelter   x 2560..2816, y 2912..3136 (LINE N4's far end, its west wall y 2992..3056): THEN a secret
  the yard      (THEN) MAP22's depot moved by (2176, 1728): x 1664..2688, y 2272..2720, floor 48, sky at 512. YELLOW's far
                side x 2144..2208 at y 2272 (224 THEN; NOW 204 opens a choked recess x 2112..2240, y 2272..2368); the
                stand's rail x 2376..2488 at y 2720 (NightStand 2959 at (2432, 2714)); the bus gate x 2304..2432 (down for
                good), its lever x 2432..2496; the wicket x 2608..2672, y 2176..2272: a squeeze (x 2616..2664) and the
                guard line at y 2240 (line id 2963, map28depot.zs; its words 2961)
THE LAST PART, "The last bus" (THEN only; tools/map_return_square.py: MAP22's coordinates + (2176, 1728)):
  the lane      x 1536..2816, y 1920..2176, floor 0, fenced at both ends; the DEPOT porch x 2592..2688, y 2112..2176
  the bus 10    x 1776..2576, y 1728..1872 (south face y 1728: doors 1..6, door n x 1824 + 128 (n - 1) .. + 64; north
                face y 1872: door 7 x 2336..2400, door 8 x 1952..2016); blinds down for good on 1, 3, 6, 7, 8; door 4
                LINE N4 23.30-4.30 (its blind, tag 2967, then frame 127, THEN alone, VIOLET in it), door 5 LINE 5
                4.00-23.10 (its blind, tag 2968, then doorway 49 to the station), door 2 LINE 2 6.00-22.30 (the third
                version, 2026-12-10: its blind, tag 2990, then doorway 50 to the theatre); its strips y 1680..1728 and
                1872..1920, the ground past its ends x 1536..1776 and 2576..2816, y 1680..1920
  the square    x 1664..2400, y 1088..1680; the kiosk's front at y 1088 (x 1728..1920), the museum's door at x 1664
                (y 1328..1392), the first-aid post at x 2400 (y 1408..1472), the stop's post at (2384, 1496) (tid 2977)
  the shelter   x 2400..2688, y 1520..1680; the timetable x 2624..2688, the stop's clock (2971) at x 2576 and the brass
                door x 2464..2528 at y 1520 (locked for the night from both sides), the route board on x 2688
  the stair     x 2464..2528, y 1488..1512 (a foot, steps of 21 and 42), its landing x 2464..2624, y 1424..1488, the hall
                to the office x 2528..2704, y 1440..1504 (floor 64)
  the office    x 2704..2992, y 1440..1600, floor 64: the master clock (2969) and its winder (2970) at x 2816 on its north
                wall, the route board x 2800..2928 in its south wall, GREEN's far side 223 in its east wall (y 1488..1552)
  the night room x 2480..2800, y 1168..1424, floor 64 (ajarmap.way_home): VIOLET's far side 225 in its west wall, the
                brass frame 128 in its east wall, both y 1264..1328
  the station   MAP05's, x 5120..7616, y 1728..3920 (MAP05's (x, y) at (5376 + x, 1728 + y)): its mouth (line 5's far
                end) x 5728..5792 at y 1728; frame 131 (THEN alone) beside it, x 5600..5664 at y 1728, out south, lit
                (GREEN leaned on the far platform in the second version; since the third it hangs in the theatre)
  the theatre   (the third version; tools/map_return_theatre.py) MAP03's foyer and cloakroom lifted THEN, by night:
                MAP03's (x, y) at (4224 + x, 832 + y), x 3344..4576, y 1856..2512; LINE 2's far end (doorway 50) x
                3968..4032 at y 1856, the auditorium's and the office's doors locked for the night, four playbill
                stands; the property store x 4128..4576, y 2528..2912, its door x 4304..4400 at y 2512 bolted on the
                store's side (tag 2993), frame 132 (THEN alone) x 4320..4384 at y 2912 with GREEN in it from the start
DoomEdNum 20403 (map28depot.zs); the halt is night.zs's (FACES with 18.00 and 4.00, 22.30; PLATES[7] FITTERS, PLATES[8]
LINE 5, PLATES[9] LINE 2). Thing ids, tags and causes 2950..2964, 2967..2977 and 2990..2995 (the last part's:
map_return_square.py; 2965 and 2966 retired); frames 127, 128, 131 and 132, far sides 223 and 225 and doorways 49 and 50
the last part's.
"""
import ajarmap
import ajarthen
import check_frame
import dress28
import gfx_institute
import gfx_longrun as GL
import look28
import map_opendoor_machine as MM
import post21
import stand21
from ajarmap import RED, BLUE
from ajarthen import Times, Part, NOW, THEN, AFTER, SIDE, CO, LA, AR, FC, FA, KC, KA, CLOCK_ONLY, CLOCK_TRIM
from udmf import Map

LOOK28 = look28.chosen()                # the level's look by AJAR_LOOK28 (tools/look28.py); None: as it is

m = Map()
m.align |= gfx_institute.ALIGNED        # MAP11's walls are laid by where they are
m.align |= GL.ALIGNED                   # ... and MAP21's machine hall's

AT = (-256, 2896)                       # the AjarThen thing, NOW
t = Times(m, at=AT, after=True, side=True)
t.light.update({THEN: 96, SIDE: 208, AFTER: 160})         # (Times(light=) takes no time as a key: set here)
for _c in t.copies:
    _c.light = t.light[_c.when]

# (stage 1's sealed closet NOW round the AjarThen thing is gone: the thing stands on stage 2's knoll)
import map_return_hill as HILL          # STAGE 2: the hill and the goods cellar (tools/map_return_hill.py); the 13th's lamps

O = (-128, 3584)                        # the hall's south-west corner NOW (MAP25's local (0, 0))
SIZE = (1024, 768)
H = 256                                 # the hall's ceiling over its floor (0)
EX, FE, KE = Part("EX"), Part("FE"), Part("KE")
MACH, RIG = 101, 102                    # 141 / 161; 142 / 122
# (the 13th: f1, f2, f3 are dressing only, frames to the eye that nothing hangs in: dummy_frame(); 131..133 unused)
F15 = {1: 134, 2: 135, 3: 136}          # ... on the 15th (only=SIDE)
CAST = range(2801, 2815)                # the 15th's cast (map28.zs Map28Scene: the same numbers)
STAND_T, STAND_TID = 20384, {SIDE: 2890, THEN: 2891}     # night.zs NightStand
TALL_T, TROLLEY_T, SMALL_T = MM.TALL_T, MM.TROLLEY_T, MM.SMALL_T     # MAP21's apparatus (apparatus.zs)
DOOM_HALL = dict(wall="STARTAN3", ftex="FLOOR4_8", ctex="F_SKY1")  # AFTER: MAP25's Doom look, roofless
STONE = "TANROCK2"                      # AFTER: Doom's stone where the Institute had a way
# the art (tools/gfx_return.py)
CAL13 = "AJ28RC3"                       # the hall's calendar on the 13th (MAP25's AJMHCL2 shows the 15th)
CALIB = "AJ28RSG"                       # CALIBRATION over the wing's doorway, the hall's side (EX)
NO_DOORS = "AJ28RNP"                    # NO DOORS PAST THIS POINT, the corridor's west wall
WING_WALL = "AJ28RCW"                   # the wing's corridor's wall, 160 high: CO as in MAP21 and MAP25, blue to 120 (2026-12-28)
WING_CLOCK = "AJ28RCQ"                  # CLOCK there, its wood as high as in those maps
CLOCK = "AJINQ2"                        # MAP11's clock at a quarter to (the 15th: 11.45; the 13th: 23.45, the same face)
LIGHT = {"hall": {THEN: 120, SIDE: 208}, "post": {THEN: 96, SIDE: 200}, "corridor": {THEN: 120, SIDE: 192},
         "room": {THEN: 96, SIDE: 200}, "way": {THEN: 112}, "covered": {THEN: 112}}
# (the dressing, 2026-12-11: the 13th's hall 96 -> 120 under its own ceiling fittings, the way out 96 and the covered way
# 80 -> 112, each lit by fittings with stepped pools, the covered way's end door under a lamp of its own: dress28.py;
# 2026-12-25: the wing's corridor 96 -> 120 as the hall, under three fittings of its own; the post beside it stays 96)


HALL_SPOT = post21.Spot(O, 0)           # where MAP21's hall is laid, for tools/stand21.py


def L(p):
    """A point of the hall's local frame (MAP25's numbers) NOW."""
    return (O[0] + p[0], O[1] + p[1])


def LB(b):
    return (O[0] + b[0], O[1] + b[1], O[0] + b[2], O[1] + b[3])


def fit(c, box, features, **base):
    """map_opendoor_machine.fit in this map's frame: `box` (local) cut along every feature's edges; a feature's changes
    (later ones win), or None: no sector there."""
    xs = sorted({box[0], box[2]} | {v for r, _ in features for v in (r[0], r[2])})
    ys = sorted({box[1], box[3]} | {v for r, _ in features for v in (r[1], r[3])})
    for x1, x2 in zip(xs, xs[1:]):
        for y1, y2 in zip(ys, ys[1:]):
            props, there = dict(base), True
            for (a, b, cc, d), change in features:
                if a <= x1 and x2 <= cc and b <= y1 and y2 <= d:
                    if change is None:
                        there = False
                    else:
                        there = True
                        props.update(change)
            if there:
                c.room(LB((x1, y1, x2, y2)), **props)


def hang(c, a, b, tex):
    """A picture on the wall piece a-b (local), in copy c."""
    c.cut(L(a), L(b))
    c.line(L(a), L(b), mid=tex, exact=True)


# === the hall at three times ========================================================================================
PILLAR = dict(floor=H, side=Part("MC"))
MACHINE_BOXES = [r for r, _ in MM.MACHINE]                 # the machine's blocks (and its recess, left out)
RECESS = (480, 320, 544, 384)
assert RECESS in MACHINE_BOXES
MEGA = (592, 192)                                          # AFTER: the megasphere on the dais (MAP25's at (584, 160));
                                                           # until 2026-12-08 in a secret cell, which it was not


# the hall's ceiling fittings (the dressing, 2026-12-11; local): on the 13th lit, each with a pool of eight-sided rings over the
# base (120: 132, 144, 156, under it 168; since 2026-12-25 eight-sided and in steps of 4, dress28.fall), clear of the machine, the pictures and the banks' fronts; on the 15th the
# same fittings unlit (AJ28ALU; the hall's light as it was); AFTER roofless, none. (x, y, the pool's outer half-size)
FITTINGS13 = [(176, 144, 112), (848, 144, 112), (512, 144, 104), (208, 576, 112), (816, 576, 112), (512, 608, 112)]
FITTING_UNLIT = "AJ28ALU"               # tools/gfx_return_dress.py


def fitting_rim(c, x, y):
    """The rim round a ceiling fitting's glass (32 square, 8 up): seen from under it, it is the upper texture of its own
    edges, which would be the room's wall, laid from its foot (the hall's hazard stripes, until 2026-12-25)."""
    p = [(x - 16, y - 16), (x + 16, y - 16), (x + 16, y + 16), (x - 16, y + 16)]
    for a, b in zip(p, p[1:] + p[:1]):
        c.line(a, b, upper="AJTRIM")


def hall_glows(c):
    """The 13th's light in the hall: the fittings' pools and the standing lamp's by the west doorway (dress28.glow)."""
    base = LIGHT["hall"][THEN]
    feats = []
    for x, y, r in FITTINGS13:
        feats += dress28.glow(L((x, y)), dress28.fall(r, base + 48, base), eight=True)
    # the standing lamp by the west doorway (stage 2's): its pool eight-sided too, cut off at the west wall (the calendar
    # and the notice are exact pictures: a ring's edge on one leaves it whole)
    feats += dress28.glow(L(LAMP13), dress28.fall(LAMP13_POOL, base + 52, base), LB((0, 0) + SIZE), eight=True)
    return feats


def hall(c):
    dead = c.after
    if dead:
        pillar = dict(floor=H, side="AJ0MC")
        machine = [(r, None if r == RECESS else pillar) for r in MACHINE_BOXES]
        furn = [((MM.DAIS[0]), dict(floor=8, side="AJ0B4", ftex="FLOOR5_1")),
                (MM.DESK_BOX[0], dict(floor=48, ftex="AJ0DT", side="AJ0DS"))]
        furn += [(r, dict(ftex="AJ0DU")) for r in MM.DUCTS] + [stand21.hole()]
        base = dict(DOOM_HALL, light=LIGHT_AFTER)
    else:
        # the 13th: the mouth's recess is the machine's body (no frame), a steel shutter 96 high before it
        machine = [(r, PILLAR if (r != RECESS or c.then) else None) for r in MACHINE_BOXES]
        furn = [(MM.DAIS[0], dict(floor=8, side=Part("B4"), ftex=Part("FA"))),
                (MM.DESK_BOX[0], dict(floor=48, ftex=Part("DT"), side=Part("DS")))]
        furn += [(r, dict(floor=128, ftex=GL.name("CT", 1), side=GL.name("CS", 1))) for r in MM.BANKS]
        furn += [(r, dict(ftex="AJUDU2")) for r in MM.DUCTS]
        if c.then:
            furn.append((MM.SHUTTER, dict(floor=96, side=MM.SHUTTER_TEX)))
        else:                                   # the 15th: MAP21's test frame, set up on the 14th (tools/stand21.py)
            furn += stand21.stand()
        base = dict(wall=EX, ftex=FE, ctex=KE, light=LIGHT["hall"][c.when])
    if dead:
        fit(c, (0, 0) + SIZE, machine + furn, floor=0, ceil=H, **base)
        stand21.wreck(c, HALL_SPOT, [(r, dict(ftex="AJ0DU")) for r in MM.DUCTS], floor=0, ceil=H, **base)            # ... AFTER its wreck, MAP25's
        return
    # the 13th and the 15th (the dressing, 2026-12-11): ajarmap.shaped, so that the fittings' pools join up; the
    # machine's recess on the 15th is no sector (the frame's), as fit()'s None
    feats = [(LB(r), dict(d_hole=1) if ch is None else ch) for r, ch in machine + furn]
    if c.then:
        feats += hall_glows(c)
    for x, y, _ in FITTINGS13:
        feats.append((LB((x - 16, y - 16, x + 16, y + 16)), dict(ceil=H + 8, ctex="AJLITE" if c.then else FITTING_UNLIT,
                                                                       wall="AJTRIM")))
    first = len(m.sectors)
    ajarmap.shaped(c, LB((0, 0) + SIZE), feats, floor=0, ceil=H, settle=dress28.brightest, **base)
    for i in range(len(m.sectors) - 1, first - 1, -1):
        if m.sectors[i].get("d_hole"):
            del m.sectors[i], m.polys[i]
    for x, y, _ in FITTINGS13:
        fitting_rim(c, *L((x, y)))
    for r, _ in machine + furn:                     # the machine's and the furniture's corners, where its faces are laid
        x1, y1, x2, y2 = LB(r)
        c.cut((x1, y1), (x1, y2), (x2, y1), (x2, y2))


LIGHT_AFTER = 160
# STAGE 2 (the 13th too dark to read): a standing lamp by the west doorway (local), its pool of light (hall_glows())
LAMP13 = (40, 296)
LAMP13_POOL = 112
for c in (t.then, t.side, t.after):
    hall(c)

# the test frame on the 15th (tools/stand21.py; PLAN.md, "The test frame in MAP25 and MAP28"): it stands empty, the
# clocked door's alone and with no twin: it takes no door (then.zs ClockedRefuses). None on the 13th, a wreck AFTER
t.side.frame(*(L(p) for p in stand21.MOUTH[:2]), stand21.MOUTH[2], stand21.EMPTY, twin=False, only=CLOCK_ONLY,
             trim=CLOCK_TRIM, stub=stand21.TF_STUB)
stand21.faces(t.side, HALL_SPOT)

# the machine's frame: the 15th 141 (the clocked door's alone), AFTER 161 (its leaf); none on the 13th
t.machine_frame(L((480, 320)), L((544, 320)), (0, 1), MACH, when=SIDE)
for c in (t.then, t.side, t.after):            # the machine's faces (MAP21's), AFTER dead and eighty years old
    for a, b, face in MM.MACHINE_FACES:
        c.line(L(a), L(b), lower=("AJ0X" + face) if c.after else GL.mach_name(face), exact="lower")
    if c.then:                                 # (the 13th: the face where its mouth is, plain, behind the shutter)
        c.line(L((480, 320)), L((544, 320)), lower=GL.mach_name("I"))
        c.line(L((480, 312)), L((544, 312)), lower=MM.SHUTTER_TEX, dontpegbottom=True)
        continue
    c.line(L((480, 320)), L((544, 320)), upper=("AJ0XO" if c.after else GL.mach_name("O")), dontpegtop=True)
    for x in (480, 544):
        c.line(L((x, 320)), L((x, 336)), lower=("AJ0CKTR" if c.after else CLOCK_TRIM[0]), dontpegbottom=True)

# the desk's panel: the 15th both keys turned (the machine runs), the 13th both switches empty, AFTER dead
t.line(L((480, 176)), L((544, 176)), side=dict(lower=MM.PANEL_ON), then=dict(lower=MM.PANEL_NONE),
       after=dict(lower="AJ0HK"), only=(THEN, SIDE, AFTER))

# the banks' fronts, the pictures (the 15th and the 13th)
for c in (t.then, t.side):
    for (a, b) in (((64, 448), (64, 704)), ((960, 704), (960, 448))):
        n = (abs(b[0] - a[0]) + abs(b[1] - a[1])) // 64
        for k in range(n):
            p = (a[0] + (b[0] - a[0]) * k // n, a[1] + (b[1] - a[1]) * k // n)
            q = (a[0] + (b[0] - a[0]) * (k + 1) // n, a[1] + (b[1] - a[1]) * (k + 1) // n)
            c.cut(L(p), L(q))
            c.line(L(p), L(q), lower=f"AJUCB1{'ABCD'[(p[0] + p[1]) // 64 % 4]}")
    hang(c, (640, 0), (768, 0), CLOCK)                                  # the clock: 11.45 / 23.45
    hang(c, (64, 768), (192, 768), Part("CP"))                          # the desk's old controls; a warning
    hang(c, (832, 768), (896, 768), Part("WS"))
    hang(c, (576, 768), (704, 768), GL.picture_name("SC", 1, "EX", 0))  # the machine's schematic
    hang(c, (0, 352), (0, 320), CAL13 if c.then else MM.CALENDAR)      # the calendar: 13, 15
    if c.side:
        hang(c, (0, 320), (0, 256), MM.NOTICE)                          # EXPERIMENT 1 TODAY (the 13th: no notice)
    for (x, y), kind, solid in (((352, 736), TALL_T, 1), ((736, 736), TALL_T, 1), ((168, 584), TROLLEY_T, 0),
                                ((548, 158), SMALL_T, 0)):
        c.thing(*L((x, y)), kind, args=(1, solid))
assert MM.shift(t.then.P(L((0, 320))), t.then.P(L((0, 256))), (-1, 0)) == 0      # (the notice's and calendar's shift)
assert MM.shift(t.then.P(L((640, 0))), t.then.P(L((768, 0))), (0, -1)) == 0

# the hall's colour frames: single copies, no twin (they refuse the clocked door: then.zs ClockedRefuses)
FRAMES = {1: ((0, 224), (0, 160), (-1, 0)), 2: ((1024, 224), (1024, 160), (1, 0)), 3: ((224, 768), (288, 768), (0, 1))}


def dummy_frame(c, a, b, out):
    """A frame to the eye only (the 13th's f1, f2, f3): ajarmap.recess's surround and its empty frame, no AjarFrame,
    no portal, no USE: nothing hangs in it."""
    b1 = (a[0] + out[0] * ajarmap.DEPTH, a[1] + out[1] * ajarmap.DEPTH)
    b2 = (b[0] + out[0] * ajarmap.DEPTH, b[1] + out[1] * ajarmap.DEPTH)
    c.sector([a, b, b2, b1], floor=0, ceil=ajarmap.DOOR_H, light=176, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    c.line(b1, b2, mid="AJFRAME")


for k, (a, b, out) in FRAMES.items():
    dummy_frame(t.then, L(a), L(b), out)
    t.frame(L(a), L(b), out, F15[k], only=SIDE)
# BLUE's far side: the south wall east of the clock, on the 15th only (RED and BLUE of the 15th open there alone)
t.far(L((832, 0)), L((896, 0)), (0, -1), BLUE, now=False, then=False, after=False, target=t.side.fid(MACH))     # 242

# --- the doorways of the hall -----------------------------------------------------------------------------------------
WD = (L((0, 416)), L((0, 352)))         # the west doorway's mouth (world x -128, y 4000..3936)
ED = (L((1024, 416)), L((1024, 352)))   # the east doorway's


def shut_doors(c, mouth, out, face):
    """A doorway 16 deep with the Institute's doors shut in it (MAP25's face), or Doom's stone AFTER."""
    a, b = mouth
    ca, cb = (a[0] + out[0] * 16, a[1]), (b[0] + out[0] * 16, b[1])
    c.sector([a, b, cb, ca], floor=0, ceil=128, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF",
             light=LIGHT["hall"].get(c.when, LIGHT_AFTER))
    c.line(ca, cb, mid=face, exact=True)
    c.line(a, b, upper=EX if not c.after else DOOM_HALL["wall"], dontpegtop=True)


# west: the 13th open (the way out), the 15th shut, AFTER his start (an alcove 64 deep)
t.then.opening(WD[0], WD[1], (-1, 0))
t.then.line(WD[0], WD[1], upper=EX, dontpegtop=True)
t.then.line((WD[0][0] - 16, WD[0][1]), (WD[1][0] - 16, WD[1][1]), upper=CO, dontpegtop=True)
shut_doors(t.side, WD, (-1, 0), MM.GATE_FACE)
START = (-160, 3968)
t.after.room((-192, 3936, -128, 4000), floor=0, ceil=128, wall=DOOM_HALL["wall"], ftex=DOOM_HALL["ftex"],
             ctex="CEIL3_5", light=144)
t.after.line(WD[0], WD[1], upper=DOOM_HALL["wall"], dontpegtop=True)
t.after.line((-192, 3936), (-192, 4000), mid=STONE)
# east: shut at both days, stone AFTER
shut_doors(t.then, ED, (1, 0), MM.GATE_FACE)
shut_doors(t.side, ED, (1, 0), MM.GATE_FACE)
shut_doors(t.after, ED, (1, 0), STONE)

# === the calibration wing (the 15th and the 13th) ===================================================================
SPOT = post21.Spot((O[0], O[1] + 352), 0)       # MAP21's post laid so that its doorway is the hall's NE corner
WING_DOOR = tuple(SPOT.p(q) for q in post21.DOORWAY)
assert WING_DOOR == ((896, 4288), (896, 4352)), WING_DOOR
STRETCH = (1184, 4096, 1376, 4576)              # the corridor
assert SPOT.p(post21.TURNSTILE[0])[0] + 16 == STRETCH[0]
STAND = (1216, 1344, 4576)                      # the door rest's rail: x from, x to, y (the notch behind it to 4600)
STAND_AT = (1280, 4570)                         # the stand thing (a door on it leans here, facing south)
NOTCH = 24
END_WALLS = 160                                 # the 13th: the light of the corridor's end walls
REST_TAGS = {THEN: (2892, 2893), SIDE: (2894, 2895)}     # the rest's 3D floors, the rail's and the stretchers' (dress28)
REST_CONTROLS = {THEN: (7808, 0), SIDE: (7808, 256)}    # ... their control sectors, east of everything
WING_FLOOR = -20                                # past the turnstile (MAP21's floor goes down by the post's step)
STRETCH_FITTINGS = [(1280, 4192), (1280, 4336), (1280, 4480)]     # the corridor's ceiling fittings (its middle line)
GOODS = ((1184, 4320), (1184, 4224))           # the goods door's mouth on the corridor's side (the post's x 1168)
LIFT_FACE = {THEN: "AJ28RGN", SIDE: MM.LIFT_FACE}   # MAP21's goods lift's leaves, shut; the 15th's sealed, as MAP25's
GOODS_TAG = 2860                                # its sector (the 13th: ajarmap.bolted)
VOICE_T, VOICE_TID = 20386, {THEN: 2861, SIDE: 2862}     # map28.zs Map28Voice: the goods door's words
ROOM_DOOR_TAG = 2870                            # the rig's room's door, both days (map28.zs Map28Rig moves it)
ROOM_DOOR_WING = "AJ28RDC"                      # ... on the corridor's side
ROOM_DOOR_TEX = "AJ28RDR"                       # its face: CALIBRATION over it, the leaf with its plate (gfx_return.py)
ROOM_VOICE_TID = {THEN: 2863, SIDE: 2864}       # USE at it held: Map28Voice 3
GOODS_POST = "AJ28RGP"                          # ... its face in the post (post21.from_post)
WHITE_DOOR = "AJ28RWD"                          # where MAP21 has frame 103: MAP25's white shut door, both days (a face)
GOODS_FACE = "AJ28RGD"                          # ... on the 13th, bolted: the same two leaves, no paper
R = (1392, 4224, 1648, 4480)                    # the rig's room (the quarter lab's R moved by QL)
QL = (1056, 3072)
R_DOOR = (1376, 4320, 1392, 4384)
CORRIDOR = dict(wall=CO, ftex=FC, ctex=KC, ceil=160)
ROOM = dict(wall=LA, ftex=FA, ctex=KA, ceil=160)
# the 13th's standing lamp in the rig's room (task map28-night-company, 2026-12-25), as the hall's by the west doorway: in
# the corner north of the room's door, behind the arrival's box of shells (ARRIVAL_SHELLS), its pool on the floor round
# both. From the room's south-west corner. None on the 15th, as the hall's
ROOM_LAMP = (22, 232)


def lit_way(c, box, fittings, *, light, more=(), lamp=56, bodies=(), **base):
    """The 13th's ways (the dressing, 2026-12-11; stage 2's HILL.lit_room before it): the room `box` with a ceiling
    fitting (32 by 32, AJLITE, 8 up) at each of `fittings`, each with its pool, `lamp` half-wide and 48 over the room
    under it, eight-sided in even steps of 6 (2026-12-25; three squares in steps of 12 before); `more`: further
    features (the end lamp's). `lamp` 0: the fittings unlit, no pools (the 15th). `bodies`: what stands on the floor
    (a look's, tools/look28.py)."""
    feats = list(more)
    for x, y in fittings if lamp else ():
        feats += dress28.glow((x, y), dress28.fall(lamp, light + 48, light, step=6), box, eight=True)
    for x, y in fittings + ([END_LAMP] if more else []):
        feats.append(((x - 16, y - 16, x + 16, y + 16), dict(wall="AJTRIM", ctex="AJLITE" if lamp else FITTING_UNLIT,
                                                             ceil=base["ceil"] + 8)))
    feats += bodies
    ajarmap.shaped(c, box, feats, light=light, settle=dress28.brightest, **base)
    for x, y in fittings + ([END_LAMP] if more else []):
        fitting_rim(c, x, y)


def room_glows():
    """The rig's room on the 13th: its standing lamp's pool, eight-sided, in steps of 6 over the room's 96
    (dress28.glow). Its rings end 8 off the west wall, whose calendar and door are each one line: the strip there in
    pieces between those, each at its middle's light."""
    base, (x, y) = LIGHT["room"][THEN], R[:2]
    lx, ly = x + ROOM_LAMP[0], y + ROOM_LAMP[1]
    rings = dress28.fall(208, base + 132, base, core=48, step=6)           # (as far, and as bright by the lamp, as before)
    feats = dress28.glow((lx, ly), rings, (x + 8, y, x + 256, y + 256), eight=True)
    for y1, y2 in ((32, 64), (64, 96), (96, 160), (160, 192), (192, 256)):
        far = max(abs(x + 4 - lx), abs(y + (y1 + y2) / 2 - ly))
        feats += dress28.glow((x, y), [((x, y + y1, x + 8, y + y2), max([v for half, v in rings if half >= far] + [base]))])
    return feats


def q(p):
    """A point of the quarter lab's R (tools/map_quarter.py) in this map."""
    return (p[0] + QL[0], p[1] + QL[1])


assert (q((336, 1152)) + q((592, 1408))) == R and (q((320, 1248)) + q((336, 1312))) == R_DOOR

for c in (t.side, t.then):
    lp = LIGHT["post"][c.when]
    # the doorway from the hall, CALIBRATION over it on the hall's side
    a, b = WING_DOOR
    c.opening(a, b, (1, 0), 0)
    c.line(a, b, upper=CALIB, dontpegtop=True)
    c.line((a[0] + 16, a[1]), (b[0] + 16, b[1]), upper=AR, dontpegtop=True)
    # MAP21's security post: its floor with the porter's desk and the turnstile's step, the glazed pass office, the
    # key board, the turnstile (a squeeze in its east wall); the wall over the turnstile on the corridor's side
    n0 = len(m.sectors)
    post21.post(c, SPOT)
    post21.booth(c, MM.sign, SPOT)
    post21.turnstile(m, c, SPOT)
    post21.turnstile_back(c, SPOT, WING_WALL)
    for i in range(n0, len(m.sectors)):          # (post21 lays them in the copy's light: this level's own)
        if m.sectors[i]["light"] == t.light[c.when]:
            m.sectors[i]["light"] = lp
    pa, pb = SPOT.p(post21.POST_PICTURES[0][0]), SPOT.p(post21.POST_PICTURES[0][1])
    assert MM.shift(c.P(pa), c.P(pb), (0, 1)) == 0
    c.cut(pa, pb)
    c.line(pa, pb, mid=GL.picture_name("PB", 1, "AR", 0), exact=True)      # the pass and key board behind the desk
    c.thing(*SPOT.p(post21.SMALL_AT), SMALL_T, args=(1, 0))
    # the corridor, the door rest in a notch of its north wall (night.zs NightStand: the night lab's stand)
    x1, x2, sy = STAND
    sx0, sy0, sx1, sy1 = STRETCH
    lc = LIGHT["corridor"][c.when]
    wf = dict(floor=WING_FLOOR, ceil=WING_FLOOR + 160, wall=WING_WALL)
    # its three ceiling fittings on its middle line (2026-12-25; the hall's: lit on the 13th, each with its pool, which ends
    # clear of every wall, so that no picture, door or far side on them is cut; the same unlit on the 15th)
    lit_way(c, STRETCH, STRETCH_FITTINGS, light=lc, lamp=72 if c.then else 0, **dict(CORRIDOR, **wf))
    # the rest as a body (the dressing, 2026-12-11; dress28.rest): two trestles and a rail in the notch, timber, solid;
    # the USE line where it was, open (its card gone), the door leaning on the rail 2 behind it
    dress28.rest(c, (x1, sy), (x2, sy), NOTCH, WING_FLOOR, REST_TAGS[c.when], **dict(CORRIDOR, ceil=wf["ceil"], wall=WING_WALL),
                 light=lc + 16 if c.then else lc)
    if c.then:                                              # its two end walls, beyond the pools and shaded as every wall
        for a, b in (((sx0, sy0), (sx1, sy0)), ((sx0, sy), (x1, sy)), ((x2, sy), (sx1, sy)),     # across the light, were
                     ((x1, sy + NOTCH), (x2, sy + NOTCH))):                                      # black from its far end
            c.line(a, b, lit=END_WALLS)
    dress28.rest_controls(m, REST_CONTROLS[c.when], REST_TAGS[c.when], lc, WING_FLOOR)
    c.line((x1, sy), (x2, sy), blocking=True, special=130, args=(STAND_TID[c.when],), playeruse=True,
           repeatspecial=True)
    c.thing(*STAND_AT, STAND_T, id=STAND_TID[c.when], angle=270)
    # the corridor's pictures: the plate by the turnstile, the clock
    for (ya, yb), tex in (((4448, 4576), NO_DOORS), ((4096, 4224), WING_CLOCK)):
        c.cut((sx0, ya), (sx0, yb))
        c.line((sx0, yb), (sx0, ya), mid=tex, exact=True)
    # the goods door, the post to the corridor (x 1168..1184, y 4224..4320): bolted on the post's side on the 13th
    # (ajarmap.bolted: USE from the post draws the bolt for good; from the corridor its voice says so), sealed for the
    # experiment on the 15th (never opens; its voice from either side)
    ga, gb = GOODS
    if c.then:
        ajarmap.bolted(m, c.P(ga), c.P(gb), (-1, 0), WING_FLOOR, GOODS_TAG, face=GOODS_FACE)
        c.line((ga[0] - 16, ga[1]), (gb[0] - 16, gb[1]), **post21.from_post(GOODS_POST, -WING_FLOOR))
        c.line(ga, gb, special=130, args=(VOICE_TID[THEN],), playeruse=True, repeatspecial=True)
    else:
        post21.goods_sealed(c, GOODS, WING_FLOOR, VOICE_TID[SIDE], up=-WING_FLOOR)
    c.thing(1200, 4272, VOICE_T, id=VOICE_TID[c.when], args=(1 if c.then else 2, GOODS_TAG if c.then else 0))
    # MAP21's goods lift's doorway, north of the rig's room's (post21.LIFT_WAY): its reveal and its sign, the leaves shut.
    # The 13th's say "Locked for the night." as every locked door then (part 2's thing says it); the 15th's are sealed
    # for the experiment, and their words are the goods door's of that day
    la, lb = SPOT.p(post21.LIFT_WAY[0]), SPOT.p(post21.LIFT_WAY[1])
    assert la[0] == sx1 and MM.shift(c.P(la), c.P(lb), (1, 0)) == 48, (la, MM.shift(c.P(la), c.P(lb), (1, 0)))
    post21.lift_shut(c, LIFT_FACE[c.when], WING_FLOOR, lc, SPOT, special=130,
                     args=(HILL.LOCKED if c.then else VOICE_TID[SIDE],), playeruse=True, repeatspecial=True)
    c.line(la, lb, upper="AJ28RGL", exact=True, dontpegtop=True)
    # where MAP21 has frame 103, between the lift and the rig's room's door: MAP25's white shut door, a face on solid wall
    # (2026-12-28; PLAN.md, "The same places that differ between maps", 3): no USE, nothing said, no frame to offer a door to
    fa, fb = SPOT.p(post21.FRAME103[0]), SPOT.p(post21.FRAME103[1])
    assert fa[0] == sx1 and MM.shift(c.P(fa), c.P(fb), (1, 0)) == 32 and fa[1] == R_DOOR[3] and fb[1] < la[1]
    c.cut(fa, fb)
    c.line(fa, fb, mid=WHITE_DOOR, exact=True)
    # the rig's room, its doorway, the rig: the quarter lab's (tools/map_quarter.py, moved by QL)
    # the room's door (the interlock; map28.zs Map28Rig): a rising lab door in the doorway, open while the rig is empty,
    # held shut on both days while anything hangs in it; its face both sides, DOOR HELD WHILE FRAME IS LIVE, and USE at
    # it held says so (Map28Voice 3)
    c.room(R_DOOR, **dict(ROOM, floor=WING_FLOOR, ceil=WING_FLOOR + 112), light=LIGHT["room"][c.when], id=ROOM_DOOR_TAG)
    for p_, q_, tex in ((q((320, 1312)), q((320, 1248)), ROOM_DOOR_WING), (q((336, 1248)), q((336, 1312)), ROOM_DOOR_TEX)):
        c.line(p_, q_, upper=tex, dontpegtop=True, special=130, args=(ROOM_VOICE_TID[c.when],), playeruse=True,
               playeruseback=True, repeatspecial=True)
    c.thing(1360, 4300, VOICE_T, id=ROOM_VOICE_TID[c.when], args=(3, ROOM_DOOR_TAG))
    # the room itself: the check frame's body, its trays and calendars, rig 2 with its cage (tools/check_frame.py)
    check_frame.dress(c, R, {k: v for k, v in ROOM.items() if k != "ceil"}, WING_FLOOR, LIGHT["room"][c.when],
                      glows=room_glows() if c.then else ())
t.rig_frame(q((592, 1312)), q((592, 1248)), (1, 0), RIG, WING_FLOOR, bare_trim=("AJTRIM", "AJTRIMF"))     # 142 the 15th, 122 the 13th
# RED's far side: the corridor's south wall, on the 15th only
t.far((1248, 4096), (1312, 4096), (0, -1), RED, WING_FLOOR, now=False, then=False, after=False, target=t.side.fid(MACH))     # 241

# === the way out (the 13th) ==========================================================================================
W_CORR = (-384, 3904, -144, 4032)
S_LEG = (-384, 3632, -224, 3904)
BACK_DOOR = (-320, 3616, -224, 3632)
COVERED = (-320, 3296, -192, 3616)      # (STAGE 2: from 3296; the transit house's north door is y 3280..3296)
th = t.then
# the end door's lamp (the dressing, 2026-12-11): a fitting over the transit house's north door at the covered way's
# end, the way brightening toward it in steps of 6 across the whole width (no band on the walls), the door the
# brightest thing seen from the covered way's far end
END_LAMP = (-256, 3304)
# The engine draws a wall that runs east-west 16 darker and one that runs north-south 16 lighter; at the ways' 112 the first
# were black from a few steps off (the covered way's end, the corridor's behind it; 2026-12-26). These have 32 more: as
# light as the long walls beside them. (The corridor by the rig's room has the same, END_WALLS.)
WAY_ENDS = LIGHT["covered"][THEN] + 32
END_RAMP = [((COVERED[0], COVERED[1], COVERED[2], COVERED[1] + 112 - 8 * k), 112 + 6 * (k + 1)) for k in range(14)]


# STAGE 2: the corridors lit by ceiling fittings, the covered way's end the transit house's north door
lit_way(th, W_CORR, [(-208, 3968), (-320, 3968)], **CORRIDOR, light=LIGHT["way"][THEN])
lit_way(th, S_LEG, [(-304, 3824), (-304, 3712)], **CORRIDOR, light=LIGHT["way"][THEN])
th.room(BACK_DOOR, floor=0, ceil=128, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF", light=LIGHT["way"][THEN])
th.line((-320, 3632), (-224, 3632), upper=CO, dontpegtop=True, lit=WAY_ENDS)
lit_way(th, COVERED, [(-256, 3560), (-256, 3448)], wall=CO, ftex=FC, ctex=KC, ceil=128, light=LIGHT["covered"][THEN],
        more=dress28.glow(END_LAMP, END_RAMP),
        bodies=look28.way(LOOK28, th, COVERED, CO, 256, LIGHT["covered"][THEN]) if LOOK28 and LOOK28.spec("way") else ())
th.line((-320, 3616), (-224, 3616), upper=CO, dontpegtop=True, lit=WAY_ENDS)
for a, b in (((-224, 3616), (-192, 3616)), ((-384, 3632), (-320, 3632)),          # the walls across the ways, beyond the pools:
             ((-384, 4032), (-144, 4032)), ((-224, 3904), (-144, 3904))):        # black from the covered way's far end
    th.line(a, b, lit=WAY_ENDS)
th.thing(*L(LAMP13), HILL.TECHLAMP)                                         # STAGE 2: the lamp by the west doorway

# === STAGE 2: the hill (tools/map_return_hill.py) ======================================================================
HILL.build(m, t, LOOK28)

# === the things ======================================================================================================
# AFTER: the start, what he is given, the company, the megasphere
t.after.thing(*START, 1, angle=0)
for (x, y), kind in (((48, 304), 2001), ((48, 464), 2002), ((96, 304), 2049), ((96, 464), 2048), ((144, 304), 2003),
                     ((144, 464), 2046), ((192, 304), 2046), ((192, 464), 2018), ((176, 384), 2012)):
    t.after.thing(*L((x, y)), kind)          # a shotgun, a chaingun, shells, bullets, a rocket launcher, rockets, armour, a medikit
# AFTER's company: the level's opening fight (Vadim, 2026-12-08: "start battle could be bigger"), twenty at skill 3 and
# up, in two beats. The first awake: the first version's eight where they stood, with the chaingunners, two imps and a
# demon more in the west half. The second deaf (`ambush`), the heavy ones in the east half and behind the machine: the
# fight grows as he comes round the machine to its mouth. Nothing in the west doorway's alcove, nothing within 96 of
# the mouth's line (local x 480..544 at y 320), every one its width clear of the machine, the dais and the others.
AFTER_COMPANY = [((900, 650), 3001), ((880, 260), 3001), ((150, 660), 3001), ((700, 100), 3001),
                 ((600, 600), 3002), ((800, 460), 3002), ((330, 110), 3002), ((512, 600), 3005)]
AFTER_MORE = [((200, 560), 65), ((300, 680), 65), ((260, 40), 3001), ((60, 720), 3001), ((330, 520), 3002)]
AFTER_HEAVY = [((840, 140), 3005), ((940, 120), 69), ((640, 720), 69), ((560, 700), 66), ((960, 560), 66),
               ((420, 690), 67), ((780, 620), 68)]
for (x, y), kind in AFTER_COMPANY:
    t.after.thing(*L((x, y)), kind, angle=180, **({"height": 48} if kind == 3005 else {}))
# the twelve more are thinned on the easier skills as udmf._skills thins a kind (of each kind 1 keeps every second, 2
# three in four, the first always), counted among themselves, so that the rest of the level keeps its own count
_seen = {}
for beat, places in ((False, AFTER_MORE), (True, AFTER_HEAVY)):
    for (x, y), kind in places:
        i = _seen[kind] = _seen.get(kind, -1) + 1
        t.after.thing(*L((x, y)), kind, angle=180 if x > 512 else 0, ambush=beat,
                      skill=1 if i % 2 == 0 else 3 if i % 4 == 3 else 2, **({"height": 64} if kind == 3005 else {}))
# AFTER's supplies for it (PLAN.md, "MAP28: Vadim's play notes of 2026-12-08"): a super shotgun beside the shotgun,
# a box of rockets and of bullets by the row, a box of shells and a medikit in the east half
for (x, y), kind in (((48, 256), 82), ((240, 304), 2046), ((240, 464), 2048), ((900, 380), 2049), ((880, 520), 2012)):
    t.after.thing(*L((x, y)), kind)
t.after.thing(*L(MEGA), 83)          # the megasphere on the dais, in plain sight (no secret since 2026-12-08)
# the clocked door, hung in the machine on the 15th from the start (its leaf in 161 AFTER)
t.clocked(*L((512, 300)), 90, frame=t.side.fid(MACH), when=SIDE)
# the 15th: RED and BLUE lean by the machine (taken down for the experiment); the 13th has no colour door
for x, colour in ((440, RED), (584, BLUE)):
    ajarmap.door(m, colour, *t.side.P(L((x, 232))), angle=270)
# the cast of the 15th, as each stood at 11.45 (map28.zs Map28Scene sets it going; the stillness holds it)
CAST_PLACES = [  # (local x, y, kind, angle, z); the first imp and the first demon east and south of the test frame's stand
    (348, 400, 3001, 0, 0), (720, 400, 3001, 180, 0), (250, 90, 3001, 45, 0), (760, 610, 3001, 225, 0),   # imps
    (300, 280, 3002, 0, 0), (690, 250, 3002, 180, 0), (512, 70, 3002, 90, 0),                         # demons
    (512, 250, 3006, 90, 24), (640, 560, 3006, 135, 40),                                               # lost souls
    (180, 620, 3005, 0, 32),                                                                           # a cacodemon
    (940, 300, 69, 180, 0), (840, 72, 3003, 90, 0),                                                    # a hell knight, a baron
    (330, 192, 67, 180, 0), (780, 240, 66, 0, 0)]                                                      # a mancubus, a revenant
assert len(CAST_PLACES) == len(CAST)
for (x, y, kind, angle, z), tid in zip(CAST_PLACES, CAST):
    t.side.thing(*L((x, y)), kind, angle=angle, id=tid, **({"height": z} if z else {}))

# the dressing (2026-12-11): the hall's 13th and 15th are laid joined (ajarmap.shaped), so every line given in them is cut
# at its ends, as fit()'s full grid did
for _c in (t.then, t.side):
    _x1, _y1, _x2, _y2 = (v + d for v, d in zip(LB((0, 0) + SIZE), (_c.dx, _c.dy, _c.dx, _c.dy)))
    for _key in list(m.lineprops):
        for _p in _key:
            if _x1 <= _p[0] <= _x2 and _y1 <= _p[1] <= _y2:
                m.cuts.add(_p)

# === AFTER in its eighty-year trim: the machine's frame's far end (look25_after.OLD_CLOCK) ==============================
_after_y = AT[1] - 2048
for s, poly in zip(m.sectors, m.polys):
    if max(p[1] for p in poly) < _after_y:
        for k, old, new in (("wall", "AJCKTR", "AJ0CKTR"), ("side", "AJCKTR", "AJ0CKTR"), ("ftex", "AJCKTF", "AJ0CKTF"),
                            ("ctex", "AJCKTF", "AJ0CKTF")):
            if s[k] == old:
                s[k] = new

# === STAGE 3: the depot (tools/map_return_depot.py) =================================================================
import map_return_depot                                       # noqa: E402
_stage3 = len(m.sectors)
MEASURE = map_return_depot.build(m, t, LOOK28)
map_return_depot.sky(m, _stage3, AT[1] + 2048)                # THEN's sky over the depot: MAP07's night
m.align |= {"AJ22FD"}

# === the arrival (task map28-night-company, 2026-12-25) ==============================================================
# What followed him through the check frame from the 15th (STORY.md, "Monsters THEN, the rule"): on the long cause ARRIVAL,
# which map28.zs (Map28Rig.ArrivalTick) sets the first tic he stands THEN, three imps and a demon come about a second later in the
# check frame's room, 88 to 131 from the middle of frame 122's mouth on both sides of his way out of it (y 8432..8464
# kept clear), facing into the room; all in one tic, and each takes its first step as it comes: 16 between them and more. After every other ambusher, so that the three fights and NOW's keep their thinning;
# the four are two imps on the easiest difficulty, three on the next, and the demon too from the designed one on.
ARRIVAL = 2996
ARRIVAL_IMPS, ARRIVAL_DEMON = ((134, 80), (234, 222), (170, 216)), (200, 60)       # from the room's south-west corner
_arr = lambda p: t.then.P((R[0] + p[0], R[1] + p[1]))                               # noqa: E731
assert (m.ambushers + 1) % 4 == 1, m.ambushers
t.cause(R[0] + 128, R[1] + 128, ARRIVAL, 2)
ajarmap.ambush(m, ajarthen.AMBUSH_CAUSE, 3001, *map(_arr, ARRIVAL_IMPS[:2]), angle=180, arg=ARRIVAL * 16 + 1)
ajarmap.ambush(m, ajarthen.AMBUSH_CAUSE, 3002, _arr(ARRIVAL_DEMON), angle=180, arg=ARRIVAL * 16 + 1)
ajarmap.ambush(m, ajarthen.AMBUSH_CAUSE, 3001, _arr(ARRIVAL_IMPS[2]), angle=180, arg=ARRIVAL * 16 + 1)
# what they cost a pistol start, which comes here with 15 bullets (tools/ammocount/map28.py): a box of shells on the 13th's
# floor, lit by the room's standing lamp behind it (ROOM_LAMP; the room is dark, and without the lamp it was a black lump),
# in plain sight as he steps out of the frame and clear of his way to the door (local y 96..160). The demon comes south of
# the mouth and the imps' two northern places are east of the line from the mouth to the box. Not AFTER, where the 15th's
# cast could take it from him; the 15th's room has neither
ARRIVAL_SHELLS = (80, 190)
t.then.thing(R[0] + ARRIVAL_SHELLS[0], R[1] + ARRIVAL_SHELLS[1], 2049)
t.then.thing(R[0] + ROOM_LAMP[0], R[1] + ROOM_LAMP[1], HILL.TECHLAMP)

if LOOK28:
    LOOK28.finish(m)
problems = ajarthen.check_ids(m)
assert not problems, problems

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
