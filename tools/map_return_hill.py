"""MAP28 "Return to Depot", STAGE 2: part 2, the hill (PLAN.md, "MAP28 "Return to Depot": the labs accepted; the outline of
the first version", "MAP28: the outline as mended by its model" and "MAP28, stage 2: the hill, as built"). Built by
tools/map_return.py (build(m, t)) at two times only, NOW (a quarter to noon forty years on, the map's day sky) and THEN
(the night of the 13th at 23.45: MAP07's night sky AJ7SKY by a sky transfer, low light, lamps lit). MAP07's own pieces
(tools/map_hinges7.py: its fit, low, rail, bars, horizon, windows, faces) are laid into a scratch map at MAP07's own
coordinates and moved into this one at each time (transplant), so that the hill is MAP07's, look for look.

NOW's coordinates (THEN y + 4096):
  the hillside  x -992..800, y 2000..2400, floor 0, under the sky: the stump of the bridge tower (no sector) x -96..32,
                y 2272..2400, its porch x 32..96 (128 high, plain); frame 104 (124 THEN) in the stump's east face, x 32,
                y 2304..2368, plain; the blasting box on the open hillside south of the deck's west parapet (x 88..112,
                y 2132..2156, 20 high; THEN its plunger: Map28Blast 2910, once, the cable north along x 97..103 to the
                deck's south-west corner; NOW the same box rusted, no handle, Map28Voice 2917). The observatory's back
                along y 2000: x -400..800 its front with windows (lit THEN, dark by day NOW) and a door under a porch
                at x 352..416 (THEN "Locked for the night.", NOW nailed up).
  the court     x -992..-400, y 1696..2000 (MAP07's, court()): open to the hillside, the observatory's west wall along
                x -400, the eight steps up to the roof along it (x -464..-400, y 1728..1984), climbed to a gate at
                their head (THEN locked for the night, NOW rusted shut: Map28Voice 2918; until 2026-12-25 at their
                foot); the roof's edge along y 1696, behind it MAP07's roof (x -992..-208, y 928..1696, at UP: roof()),
                seen through the gate only; the garden wall along x -992 (152 high, treetops over it) with the
                stile's door in a recess (y 1792..1856; THEN locked, NOW nailed up: Map28Voice 2916) (garden()).
  the ravine    x -992..800, y 2400..2592, floor -128: the west steps (x -992..-736, y 2400..2464, eight of 16 up to the
                hillside), the cave's porch and door (x -816..-752, y 2592; its leaf a 3D floor of both times whose
                control sector is tagged 2905, raised by Map28Bolt 2905 THEN: the cave's lever, MAP07's, on the
                transit house's west wall x -448, y 3088..3152; NOW rusted solid), the pool (x 288..416, y 2464..2528).
                NOW only: steps out of the east half (x 544..800, from y 2400 to 2464..2504, up eastward to the
                hillside), since 2026-12-11 a worn path up the rock: ragged edges, earth treads, boulders and weeds
                beside it (east_steps_now(), STEPS_BOX, BOULDERS); since 2026-12-18 what is left of the low road's
                mouth north of the path's top step, packed with the fall, a low heap before it (NOW_PORTAL,
                MOUTH_HEAP; MAP07 the same). THEN a strip along each bank lit in soft steps
                (banks_glow(): 172 at the wall down to 136, over the ravine's 124) and a lamp by the path under the far bank
                (-320, 2568). THEN the stream (x 416..800, y 2512..2544, 8 under the floor) out of the pool's east
                side along the north part into the low road, and the low road's portal round its mouth in the east end
                wall (x 800: dressed stone jambs and lintel, the plate DEPOT). THEN both banks are railed (blocking
                lines, MAP07's rail) along their whole length but the west steps and the deck: the south bank x
                -736..-96 and 32..96 and 224..800, the north bank x -480..104 and 216..416 (the parapets' ends too).
  the deck      x 96..224 (parapets 8 wide, 40 high), y 2400..2592, floor 0, at both times (NOW old planks, THEN new):
                NightDeck, tags 2911 NOW / 2912 THEN, felled by NightFelled 2910 down to 8 over the ravine's floor
                (NOW its wreck's flat AJ28HWK). Since 2026-12-11 it lands as a wreck (deck_pieces(), wreck_beside():
                three lengths, the south one tilted -98..-110, -120, -112, two gaps to the floor with snapped joists, splintered breaks; THEN
                scorched where charges sat, NOW two boards rotted through; parapets lying and posts snapped beside it,
                risen from the floor as it lands: night.zs user_rest). While it stands its sides are a trestle (its parapets' side).
                THEN a steel gate across its knoll end (y 2592, x 104..216, a blocking mid texture AJ28HGA, "Locked for
                the night."), a striped barrier with the notice FOOTBRIDGE CONDEMNED across its south end (y 2400,
                AJ28HBA, blocking, line id 2914, Map28Voice 2908; the blast takes it), the charges on the trestle;
                NOW, while the bridge stands, that notice forty years on at the same end: its board fallen from the
                barrier's east post, which still stands at the east parapet's end (x 216), lying east along the
                hillside's edge, its face to the hillside (BOARD_AT; Map28Board, gone with the bridge's cause). While
                it stands it parts the ravine into a west half (x -992..96) and an east half (x 224..800).
  the knoll     x -480..416, y 2592..2944, MAP07's (the AjarThen thing stands on it NOW at (-256, 2896)).
  the house     MAP07's transit house x -448..-64, y 2960..3280, 160 high: the door to the knoll x -288..-224, y 2944
                (NOW an ordinary door, both ways, no lock plates; THEN shut, "Locked for the night."),
                windows x -416..-352 and -160..-96 in its south wall (both times), THEN the north door x -288..-224,
                y 3280..3296 to the covered way (an ordinary door; NOW a wall). THEN the Institute's stop: the clock
                (NightClock 2900, 23.45, going) on the east wall at y 3056 (96 up), its stop switch (2904, y
                3040..3072) under it (no winder since 2026-12-08); the PORTERS bay (FIRST 22.00, LAST 5.00) in the east wall
                y 3120..3184: the mouth x -64..-56 (96 high), the shutter x -56..-48 (causes 2901 THEN / 2902 NOW,
                tag = tid, `hold`), frame 103 (123 THEN) behind it at x -48, the clocked door's kind only (both times).
                The plate (NightLine, user_plate 6) over the mouth.
  the far bank  x -992..-480 and 416..800, y 2592..2944: open ground at 48 under the sky at 512, treetops through it
                (far_bank()), the building's front along its north edge (THEN at night never darker than 160:
                FRONT_NIGHT, build()), the horizons along x -992 and x 800 ending on it; under its west part:
  the cave      x -896..-672, y 2608..2800 (MAP07's), 112 high (its roof a 3D floor, the door's leaf and the porch's
                roof too: slabs(); the sectors open to the sky over the bank's top; the leaf's faces MAP07's door faces
                by the door lines' upper textures, laid 128 down; the porch's cream jambs beside the door and the
                cave's walls laid as MAP07's by their lines' offsets); THEN the porters' store: shelves along its north wall
                (x -896..-672, y 2768..2800, 32 high) with supplies, its inner room (y 2672..2768) a secret; NOW the same
                cave forty years on, a stimpack and two candles, no secret.
  the low road  THEN only: one tunnel from x 800 to the drop into the back lane at x 1440 (tools/map_return_depot.py
                builds only its end: the drop, the squeeze stair), ceiling -32, with a bend since 2026-12-09 (part 3
                moved 1024 north): east along y 2448..2544 to x 1152, the north leg x 1056..1152 up to y 3568, east
                along y 3472..3568 to x 1440. The walkway 64 wide (floor -128), the stream's channel 32 wide on its
                left going down (floor -136, AJWATER: along the north wall y 2512..2544, the north leg's west wall x
                1056..1088, the upper stretch's north wall y 3536..3568; Scroll_Floor on STREAM_TAG east, BEND_TAG
                north); MAP07's rock all along, a lit fitting (AJLITE) every 112 over the walkway with its pool of
                light (LOW_LIGHT). THEN a gate across the north leg at y 3208 (GATE_Y; walkway and channel: AJ28HGA,
                blocking, "Locked for the night." from both sides): the way on is by the goods cellar.
  the goods cellar (2026-12-10; PLAN.md, "MAP28: the goods cellar, as built"; cellar(), lamp()), west of the north leg:
                THEN the hoist's landing x 944..1056, y 2960..3136 (and its strip x 784..944 to y 3016..3040) at -128
                with its lamp, the call button (x 976..1008 on y 3136: Map28Hoist 2927, DoomEdNum 20391; AJ28HCL) and
                the notice beside it (AJ28HNS), the grille onto the shaft (y 3016, x 792..880), shells and a medikit.
                The hoist's car: frame 129 THEN / 109 NOW (plain, twinned) in its mouth at x 880, y 3040..3104, facing
                east (recess x 864..880, stub x 816..864), the car's sectors tagged 2926 at both times (THEN the car,
                NOW its wreck: one tag, so they rise and sink as one), home at -256, up at -128 (Map28Hoist: up on a
                call, back home by itself DWELL tics (8 s) after it came up, not while anybody stands in its mouth);
                barred sides (AJ28HCB / AJ28HCR NOW), plated (AJ28HCP / AJ28HCQ), the shaft round it (WELL, 24 wide,
                floor -272). The sill before the mouth x 880..944, y 3040..3104 (sectors 2928 NOW / 2929 THEN): open
                from -256 to -32, a 3D floor at -144..-128 in it (control sector at CTRL_SILL), so the mouth opens onto
                the landing when the car is up and onto the way under the sill when it is home; the access under it
                x 880..944, y 3104..3152 (ceiling -144); the cellar x 608..944, y 3152..3344 at -256, ceiling -112, lit
                (CELLAR_LIGHT: THEN two lamps, NOW one; CELLAR_LAMPS), racks (72 high) and crates (48) as bodies
                (RACKS, CRATES); the shaft and the car lit at its foot (WELL_LIGHT); THEN the landing's floor steel
                tread plate (AJ28HLF, the sill's top too); THEN the ramp's foot x
                944..1040, y 3152..3184, five steps of 21..22 north (RAMP_STEPS, 96 wide), its head y 3344..3456 at
                -128 and its mouth into the road x 1040..1056, y 3360..3456 (north of the gate). NOW the landing has
                fallen into the cellar: its floor in slabs at angles (FALL, x 944..1056, y 3008..3248: the walked ones
                21..23 a step, broken pieces beside them, two teeth of the landing at the stub's ragged end; tops
                AJ28HLR, broken sides AJ28HBE), from the sill's stub (and FALL_SOUTH) down to the cellar, daylight down
                a break in the roof over the top slabs (F_SKY1 at 64; light 192 there, falling to 144 at the foot), a
                fallen beam by the east wall (BEAM), the cellar's east part x 944..1056, y 3248..3344, the ramp's foot
                choked (CHOKED; above it rock); its company (a hell knight, demons, spectres, imps; two imps on the
                fall) and a little supply.
                The dressing (task map28-dress-b, 2026-12-11; pictures in tools/gfx_return_dressb.py): THEN a lamp in
                the shaft over the car (SHAFT_LAMP, the well 200, the car 212: CAR_LIGHT), the car's top rail with a
                hazard edge (AJ28BCU / AJ28BCV NOW), the landing's grille with wide openings (GRILLE); the ramp's steps
                with 96 clear over each tread (RAMP_CEILS). NOW the cellar is forty years abandoned (cellar_now): no
                lamp lit (THEN's fittings dead, AJ28BLD), daylight down a fallen vault bay at its west end (HOLE: sky,
                hanging roots AJ28BRO, the break's face AJ28BEH) onto a fall of brick and earth under it (HEAP, ragged
                levels off one another to 48 high, weeds on top, lumps at its foot), its light in rings (DAY_RINGS)
                over a grey dimness never under 104 (NOW_BASE, NOW_EAST); standing water at the floor's height in the
                north-east (WATER); the walls damp with a tide line (DAMP); the third rack toppled onto its side
                (TOPPLED, 16 high) and the crates sunk to heaps (NOW_CRATES) where THEN's stand.
Thing ids, tags, causes (2900..2949): 2900 the clock, 2901 / 2902 PORTERS' shutter THEN / NOW, (2903 the winder's,
gone), 2904 the switch, 2905 the cave's bolt (Map28Bolt, map28hill.zs, DoomEdNum 20387), 2906 AjarThenLocked (every
"Locked for the night." of part 2), 2907 the cave's lever NOW (Map28Voice 4: "rusted solid"), 2908 the barrier's words
(Map28Voice 5), 2909 the plunger, 2910 the bridge's cause (Map28Blast, a NightFelled), 2911 / 2912 the deck NOW / THEN,
2913 the stream's sectors THEN (the ravine's and the low road's channel), 2914 the barrier's line THEN, 2915 the
low road's north leg's channel (running north), 2916 the stile's door NOW (Map28Voice 8), 2917 the rusted blasting
box NOW (Map28Voice 7), 2918 the court's gate NOW (Map28Voice 6), 2919 / 2920 the cave's roof NOW / THEN, 2921 / 2922
the porch's roof (the porch's and the door's sectors), 2923 / 2925 the door's leaf (3D floors, slabs()), 2926 the
hoist's car (both times), 2927 its call button (Map28Hoist), 2928 / 2929 the sill NOW / THEN (its 3D floor), 2949
THEN's sky (Static_Init 190). Frames 103 / 123, 104 / 124 and 109 / 129 (the hoist's).
Lamps (the 13th's, stage 1's places): lit_room() lays a room with ceiling fittings (AJLITE) and their pools of light.
"""
import sys
from fractions import Fraction

import ajarmap
import dress28
import look28
import map_hinges7 as H7
from ajarthen import NOW, THEN, heights, CLOCK_ONLY, CLOCK_TRIM
from udmf import Map, rect

# --- numbers -----------------------------------------------------------------------------------------------------------
CLOCK_TID = 2900
SHUT = {THEN: 2901, NOW: 2902}          # PORTERS' shutter: its cause at each time (tid = its sector's tag)
SWITCH_TID = 2904                       # (2903 was the winder's, gone 2026-12-08)
CAVE = 2905                             # the cave door's bolt: Map28Bolt THEN, tag of the door's sector at both times
LOCKED = 2906                           # AjarThenLocked: "Locked for the night."
RUSTED = 2907                           # NOW: the cave's lever, rusted solid (map28.zs Map28Voice 4)
VOICE_T = 20386                         # Map28Voice
BRIDGE = 2910                           # the bridge's cause (map28hill.zs Map28Blast, a NightFelled): the blasting box
CONDEMNED = 2908                        # THEN: the barrier's words (map28.zs Map28Voice 5)
PLUNGER = 2909                          # THEN: the box's plunger (Map28Plunger), pushed down by the cause
BARRIER_ID = 2914                       # THEN: the barrier's line (the blast takes it away)
BLAST_T, PLUNGER_T, BOARD_T = 20388, 20389, 20390      # map28hill.zs
DECK = {NOW: 2911, THEN: 2912}          # NightDeck's sectors
SKY_TAG = 2949                          # THEN's sky sectors (AJ7SKY, by a sky transfer)
BAY_FRAME, STUMP_FRAME = 103, 104       # 123, 124 THEN
CLOCK_T, FIXTURE_T, FELLED_T, DECK_T, LINE_T = 20380, 20381, 20382, 20383, 20385     # night.zs
BOLT_T = 20387                          # Map28Bolt (map28hill.zs)
PORTERS_PLATE = 6                       # night.zs PLATES[6]; tools/gfx_return_hill.py draws it
FIRST, LAST = 22 * 60, 5 * 60           # PORTERS, 22.00 to 5.00
START, NOON = 23 * 60 + 45, 11 * 60 + 45
NIGHT_SKY = "AJ7SKY"

PIT = H7.PIT                            # the ravine's floor, -128
HILL_BOX = (-992, 2000, 800, 2400)
STUMP = (-96, 2272, 32, 2400)
PORCH = (32, 2272, 96, 2400)
STUMP_FACE = ((32, 2368), (32, 2304))   # frame 104 (its mouth; it goes west into the stump)
STUMP_PORCH = ((32, 2368), (32, 2400))  # the stump's east face beside frame 104: plain (the lever there went 2026-12-08)
# the bridge is blown, not levered (Vadim, 2026-12-08: "It's very non-realistic"; he chose the blasting box): THEN a
# blasting box on the porch against the stump, south of frame 124's mouth (y 2304..2368), the firing cable along the
# porch's floor by the rail to the deck's south-west corner, the charges on the trestle (gfx_return_hill.trestle), a
# striped barrier with the notice across the deck's south end; NOW the notice's board, fallen, at the same end
# (Vadim, 2026-12-09: "Realistically this thing should be a little bit further from explosion"): the box stands on the
# open hillside straight south of the deck's west parapet, 244 from it, the cable straight north to the deck's corner;
# NOW the same box at the same place, rusted, its handle gone (Map28Voice 7)
BOX = (88, 2132, 112, 2156)             # the box, 20 high (blocking sides, pushed from any side), its plunger on top THEN
BOX_H = 20
WIRE = (97, 2156, 103, 2400)            # THEN: the cable on the ground, from the box's north side to the deck's corner
BOX_NOW = 2917                          # NOW: its words (Map28Voice 7, "rusted through")
BARRIER = ((104, 2400), (216, 2400))    # THEN: across the deck's south end, 40 high (AJ28HBA at half scale)
BOARD_AT = (260, 2396)                  # NOW: the barrier's notice forty years on, at the deck's south end where the
                                        # barrier stands THEN (Vadim, 2026-12-09: "Still demolition sign on the wrong
                                        # side of the bridge in the future."): its board fallen from the east post,
                                        # which stands at x 212..218 (the east parapet's end), lying east along the
                                        # hillside's edge to x 312, so the deck's mouth (x 104..216) is clear; its face
                                        # south to the hillside as the barrier's, its back to the deck. Gone once the
                                        # bridge is blown (args[1] BRIDGE). Nothing at the knoll end at either time
# MAP07's court under the roof's north edge (Vadim, 2026-12-09: "Can we build it as in early Observatory map, but get it
# closed (door and stairs)?"), in place of the garden wall: map_hinges7's "the hillside, the ravine, the knoll"
COURT = (-992, 1696, -400, 2000)
COURT_STEPS = [((-464, 1952 - 32 * i, -400, 1984 - 32 * i), 20 * (i + 1)) for i in range(8)]   # up to the roof (UP)
LANDING, GATEPOST = (-464, 1696, -400, 1728), (-416, 1696, -400, 1720)   # (MAP07's post, 8 short of the gate before it)
# since 2026-12-25 the steps are climbed at both times and the gate stands at their top; what is seen through it is MAP07's
# roof as deep as MAP07 has it (roof()), between its west wall, the wall along y 928 and the dome; nobody gets onto it
ROOF = (-992, 928, -400, 1696)          # the roof at UP, MAP07's rail along its north edge (y 1696)
ROOF_CORNERS = ([(-400, 1120), (-208, 928), (-400, 928)], [(-400, 1504), (-208, 1696), (-400, 1696)])   # where it runs in
#                                         beside the dome (MAP07's), the dome's slanting walls their long sides
ROOF_DOOR = ((-400, 1248), (-400, 1312))    # the door to the dome's gallery, under its porch: shut (NOW nailed up)
ROOF_PORCH = (-464, 1216, -400, 1344)
SKYLIGHTS = ((-832, 1088, -704, 1216), (-832, 1408, -704, 1536))    # lit from below THEN; NOW dark, panes gone (AJ28HSK)
ROOF_RAILS = (((-992, 1696), (-704, 1696)), ((-640, 1696), (-464, 1696)))   # MAP07's (a gap to jump down by)
ROOF_SHUT = (((-704, 1696), (-640, 1696)), ((-464, 1696), (-464, 1728)))    # that gap, and the landing's open side behind
#                                         the gate: blocking, nothing drawn (a run off the steps never gets so far)
STEPS_GATE = ((-464, 1728), (-400, 1728))   # across the steps' head: THEN locked for the night, NOW rusted shut
STEPS_SIDE = ((-464, 1952), (-464, 1984))   # MAP07's rail beside the first step (the only one stepped onto)
GATE_NOW = 2918                         # NOW: the gate's words (Map28Voice 6)
STILE = ((-992, 1792), (-992, 1856))    # the stile's place in the court's west wall: a door in a recess 16 deep
STILE_NOW = 2916                        # NOW: nailed up (Map28Voice 8)
GARDEN = (-1136, 1696, -992, 2000)      # behind the court's west wall: the wall's top (152); south of it the building
#                                         (its north face y 1696, x -1136..-992, over the garden wall; the roof's west wall)
RAVINE = (-992, 2400, 800, 2592)
DECK_BOX = (96, 2400, 224, 2592)        # parapets x 96..104 and 216..224
GATE = ((104, 2592), (216, 2592))       # THEN
KNOLL = (-480, 2592, 416, 2944)
HOUSE = (-448, 2960, -64, 3280)
DOOR_KNOLL = ((-288, 2944), (-224, 2944))
DOOR_NORTH = ((-288, 3280), (-224, 3280))
WINDOWS = (-416, -160)                  # the house's two windows onto the knoll (x .. x + 64, y 2944..2960)
BAY = (3120, 3184)                      # PORTERS' bay in the east wall (x -64): its y
SWITCH = ((-64, 3040), (-64, 3072))     # the stop switch, under the clock (no winder: Vadim's note of 2026-12-08)
CLOCK_AT = (-65, 3056)
CAVE_LEVER = ((-448, 3088), (-448, 3152))
CAVE_DOOR = ((-816, 2592), (-752, 2592))
CAVE1, CAVE2 = (-896, 2608, -672, 2672), (-896, 2672, -672, 2800)
SHELF_BOX = (-896, 2768, -672, 2800)    # THEN: the store's shelves (32 high)
POOL = (288, 2464, 416, 2528)
OBS_PORCH = (320, 2000, 448, 2064)
# the far bank west of the knoll (Vadim, 2026-12-09, image6: "the sky overlaps the building"): open ground at the bank's
# top from the hill's west edge to the knoll, under the sky to 512 as all the hill's open air, treetops on two-sided
# lines through it (far_bank()); the cave and its porch under it are roofed by 3D floors (Sector_Set3dFloor, solid),
# so that nothing over them is closed under a lower sky (MAP07's SHELF is gone)
WOOD_W = (-992, 2592, -480, 2944)
WOOD_XS = (-992, -896, -816, -752, -672, -576, -496, -480)
WOOD_YS = (2592, 2608, 2704, 2800, 2880, 2944)
WOOD_E_XS = (416, 496, 576, 656, 736, 800)   # ... and east of the knoll, where MAP07's horizon ran along y 2592, x 416
WOOD_F = 48
CAVE_BOX = (-896, 2608, -672, 2800)      # CAVE1 and CAVE2 together
CAVE_PORCH = (-848, 2528, -720, 2592)    # the cave door's porch in the ravine (MAP07's low(), 128 high)
CAVE_SLAB = {NOW: 2919, THEN: 2920}      # the cave's roof (-16..48 over its floor's -128), tag of the cave's sectors
PORCH_SLAB = {NOW: 2921, THEN: 2922}     # the porch's roof (0..48), tag of the porch's and the door's sectors
LEAF = {NOW: 2923, THEN: 2925}           # the door's leaf (from -128 shut, from -32 open, to 0), tag of the door's sector;
                                         # its control sector is tagged CAVE (2905): Map28Bolt moves its floor
CTRL_AT = (-1280, 2600)                  # the control sectors (64 by 64, 96 apart northward), at each time's place
OBS_DOOR = ((352, 2000), (416, 2000))
TUNNEL = (800, 2448, 1440, 2544)        # THEN: the low road, one tunnel to the drop into the back lane (stage 3's, x 1440)
WALKWAY, CHANNEL = (2448, 2512), (2512, 2544)       # ... its walkway and the stream's channel along its north wall
# (2026-12-09: part 3 moved 1024 north in the map; the low road bends to it, low_road(): the north leg x 1056..1152 from
# y 2448, its channel the west 32; the upper stretch y 3472..3568 east to the drop at x 1440, its channel the north 32)
BEND_X, BEND_Y = (1056, 1152), (3472, 3568)
BEND_FITTINGS = [2592 + 112 * k for k in range(8)]  # the north leg's lit fittings (along y)
BEND_TAG = 2915                         # the north leg's channel: its water runs north (Scroll_Floor)
STREAM = (416, 2512, 800, 2544)         # THEN: the stream out of the pool along the ravine's north part into the low road
STREAM_TAG = 2913                       # ... its sectors and the channel's: the water runs east (Scroll_Floor)
STREAM_F = PIT - 8
LOW_FITTINGS = [856 + 112 * k for k in range(6)]    # the low road's lit fittings (32 by 32 over the walkway's middle)
LOW_LIGHT = dict(base=144, pool=192, lamp=216)      # between them, round them (80 long), under them
LOW_LOOK = dict(wall="AJ7XR", ftex=H7.ROCKF, ctex="AJ7XR")      # MAP07's rock, end to end (and the squeeze stair's)
PORTAL = {(2400, 2448): "AJ28HP1", (2544, 2592): "AJ28HP2"}       # THEN: the end wall's pieces beside the mouth (x 800)
LINTEL = "AJ28HPL"                      # ... and over it (tools/gfx_return_hill.py portal())
WEST_STEPS = [((-768 - 32 * i, 2400, -736 - 32 * i, 2464), PIT + 16 * (i + 1)) for i in range(8)]
EAST_STEPS = [((544 + 16 * i, 2400, 560 + 16 * i, y2), PIT + 8 * (i + 1))           # NOW only: rock, uneven; sixteen
              for i, y2 in enumerate((2464, 2464, 2472, 2472, 2472, 2480, 2480, 2488,   # rises of 8 since 2026-12-25 (eight
                                      2488, 2496, 2496, 2504, 2504, 2512, 2512, 2512))]     # of 16 read as a stair)
RAILS_THEN = [((-736, 2400), (-96, 2400)), ((32, 2400), (96, 2400)), ((224, 2400), (800, 2400)),
              ((-480, 2592), (104, 2592)), ((216, 2592), (416, 2592))]       # (the parapets' ends too)

# --- the goods cellar on the low road's north leg (2026-12-10, task map28-cellar; PLAN.md, "MAP28: the goods cellar, as
# built"): the porters' goods hoist, a car holding one frame (109 NOW, 129 THEN) that rises and sinks at both times at
# once (one sector tag for THEN's car and NOW's wreck: lift.zs moves every sector of a tag; map28hill.zs Map28Hoist),
# a gate across the road north of it, the cellar under the hill west of the road and its ramp up past the gate. NOW a
# sealed pocket: the landing fallen into the cellar, the ramp choked. cellar() lays it; build() the frame and things.
CAR_TAG = 2926                          # the car THEN and the wreck NOW (the recess, its stub, the cage's pieces)
HOIST_TID = 2927                        # Map28Hoist: the call button on the landing THEN (its line's Thing_Activate)
SLAB = {NOW: 2928, THEN: 2929}          # the sill over the car's home bay: a 3D floor (NOW the stub, all that is left)
HOIST_T = 20391                         # Map28Hoist (map28hill.zs), an AjarLiftButton
CAR_FRAME = 109                         # 129 THEN; plain (any door), twinned
CAR_TOP, CAR_HOME = PIT, PIT - 128      # the landing's height (the road's, -128) and the car's home (the cellar's, -256)
CAR_H = ajarmap.DOOR_H                  # the car as high as its frame's recess (too low to stand in, but the frame)
DWELL = 8 * 35                          # tics the car stands at the landing before it goes home by itself
HOIST_SPEED = 8                         # FloorAndCeiling_*ByValue speed: one unit a tic, 128 in under four seconds
CAR_MOUTH = ((880, 3104), (880, 3040))  # the frame's mouth, facing east onto the sill (out (-1, 0): the recess x 864..880,
CAR_BOX = (816, 3040, 880, 3104)        # its stub x 816..864); the car: the recess and the stub, barred sides
WELL = [(792, 3016, 880, 3040), (792, 3104, 880, 3128), (792, 3040, 816, 3104)]    # the shaft round the car: south,
#                                         north, back (24 wide: nobody stands in it), its pit WELL_F
WELL_F = CAR_HOME - 16                  # its pit
SILL = (880, 3040, 944, 3104)           # in front of the mouth: the landing's sill THEN (a 3D floor at -144..-128) over
SILL_UNDER = CAR_TOP - 16               # the car's home bay (the cellar's floor under it)
LANDING_BOX = [(944, 2960, 1056, 3136), (880, 2960, 944, 3040), (784, 2960, 880, 3016)]    # THEN: main, by the sill,
#                                         the window strip (its grille onto the shaft along y 3016, x 792..880)
HOIST_BUTTON = ((976, 3136), (1008, 3136))         # THEN: the call button in the landing's north wall
GATE_Y = 3208                           # THEN: the gate across the north leg (x 1056..1152), "Locked for the night."
ACCESS = (880, 3104, 944, 3152)         # the way under the sill from the cellar (its ceiling the sill's underside)
CELLAR = (608, 3152, 944, 3344)         # the goods cellar (both times), floor CAR_HOME
CELLAR_FOOT = (944, 3152, 1040, 3184)   # THEN: before the ramp
RAMP_X = (944, 1040)
RAMP_STEPS = [((944, 3184 + 32 * k, 1040, 3216 + 32 * k), f) for k, f in enumerate((-235, -213, -192, -171, -149))]
RAMP_CEILS = (-96, -80, -64, -48, -32)  # the steps' ceilings (the dressing, 2026-12-11: a soffit rising 16 a step, so that
#                                         117..139 is clear over each tread; was -112, -104, -88, -64, -48: 101..123)
RAMP_HEAD = (944, 3344, 1040, 3456)     # THEN at the road's height; its mouth into the road x 1040..1056, y 3360..3456
RAMP_MOUTH = (1040, 3360, 1056, 3456)
# NOW: the landing's floor fallen into the cellar (2026-12-10, mended: not a stair). Its slabs lie between slanted
# breaks L1..L5 (each at an angle to the next; their points on whole units), the walked slab of each band in the middle
# (21..23 a step down, so it climbs back too: -130, -152, -174, -197, -218, -238, -256), beside it broken pieces
# tipped up or sunk, none within 16 of x 1000 where he walks and none a pocket a body 32 wide could stand in (the
# third slab runs to the east wall, wide enough for the fall's imp there to stand on it alone); the landing's
# own floor on their tops (AJ28HLR), the raw break on their sides (AJ28HBE). Two teeth of the landing still standing
# at the stub's end (T1, T2: its ragged edge, -130). Over the top slabs the roof has broken: daylight down a shaft
# (F_SKY1 at 64), bright there and falling off toward the cellar. Each: (polygon, floor, light, sky)
_FT1 = [(944, 3008), (966, 3008), (955, 3019), (964, 3030), (944, 3040)]
_FT2 = [(944, 3092), (972, 3089), (960, 3100), (966, 3110), (944, 3112)]
FALL = [
    (_FT1, CAR_TOP - 2, 192, True),                                                                      # T1
    ([(966, 3008), (1056, 3008), (1056, 3060), (944, 3044), (944, 3040), (964, 3030), (955, 3019)], -152, 192, True),
    ([(944, 3044), (1056, 3060), (1056, 3080), (1028, 3083), (972, 3089), (944, 3092)], -174, 184, True),  # B2
    (_FT2, CAR_TOP - 2, 176, False),                                                                     # T2
    ([(944, 3112), (966, 3110), (960, 3100), (972, 3089), (968, 3127), (944, 3124)], -180, 176, False),  # B3 west
    ([(972, 3089), (1028, 3083), (1056, 3080), (1056, 3114), (1012, 3114), (968, 3127)], -197, 176, False),  # B3
    ([(944, 3124), (968, 3127), (965, 3167), (944, 3170)], -236, 164, False),                           # B4 west
    ([(968, 3127), (1012, 3114), (1056, 3114), (1056, 3168), (1007, 3165), (965, 3167)], -218, 164, False),  # B4
    ([(944, 3170), (965, 3167), (972, 3204), (944, 3200)], -226, 152, False),                           # B5 west
    ([(965, 3167), (1007, 3165), (1056, 3168), (1056, 3216), (1028, 3212), (972, 3204)], -238, 152, False),  # B5
    ([(944, 3200), (972, 3204), (1028, 3212), (1056, 3216), (1056, 3248), (944, 3248)], -256, 144, False),  # B6
]
FALL_SOUTH = ((880, 3008, 944, 3040), CAR_TOP - 2)    # NOW: beside the stub, the landing still standing (its floor)
FALL_LIGHT = 176                                       # the stub and FALL_SOUTH NOW, under the break
FALL_SKY = 64                                          # the break's top: the day sky
BEAM = [(1044, 3258), (1056, 3256), (1056, 3330), (1046, 3334)]      # NOW: a beam of the landing, fallen by the wall
NOW_CELLAR_EAST = (944, 3248, 1056, 3344)
NOW_CELLAR_EAST_LIGHT = 136
CHOKED = [((944, 3344, 1040, 3368), -235), ((944, 3368, 1040, 3392), -213)]  # NOW: the ramp's foot, choked above
CELLAR_LIGHT = {THEN: dict(base=164, pool=192, lamp=216), NOW: dict(base=132, pool=160, lamp=184)}
CELLAR_LAMPS = {THEN: [(700, 3248), (860, 3248)], NOW: []}  # NOW none lit (the dressing): THEN's fittings, dead
WELL_LIGHT = {THEN: 200, NOW: 144}       # the shaft round the car, lit at its foot (the car at home seen through the
#                                         grille); the car's own sectors CAR_LIGHT (build())
# the dressing (2026-12-11): THEN a lamp in the shaft's ceiling over the car's back (SHAFT_LAMP, AJLITE), the car lit
# under it (its roof's rim in hazard stripes: AJ28BCU THEN, AJ28BCV NOW, the upper over its roof on its three shaft
# sides, riding with it), the landing's window onto the shaft a grille of four bars 25 apart (GRILLE: AJ28BGW, the gates'
# AJ28HGA before), so that the car at home reads from the landing
CAR_LIGHT = {THEN: 212, NOW: 144}
SHAFT_LAMP = (792, 3056, 816, 3088)
SHAFT_LAMP_LIGHT = 232
GRILLE = "AJ28BGW"
LANDING_FLOOR = {THEN: "AJ28HLF", NOW: "AJ28HLR"}    # the landing's floor (steel plate), the slabs' tops NOW
# the cellar's furniture, bodies on the floor (both times, NOW rotten): racks 16 deep and 72 high along the north and
# west walls, crates 48 high (one fallen in NOW, 24); the way from the access (x 880..944) to the ramp's foot and to
# the fall (x 944..) is kept clear, and the middle (the lamp's pool) for the fight
RACKS = [(624, 3328, 688, 3344), (704, 3328, 768, 3344), (784, 3328, 848, 3344), (608, 3176, 624, 3240),
         (608, 3256, 624, 3320)]
CRATES = [((632, 3168, 680, 3216), 48), ((704, 3152, 736, 3184), 48), ((800, 3168, 840, 3200), 48),
          ((632, 3272, 672, 3312), 48)]
# NOW, forty years on (the dressing, task map28-dress-b, 2026-12-11; PLAN.md "MAP28: the dressing of the goods cellar
# and the exit"; cellar_now()): no lamp lit, the two fittings THEN's, dead (AJ28BLD); one bay of the vault fallen in at
# the west end, open to the day (HOLE: F_SKY1 at FALL_SKY; its sides AJ28BEH, roots hanging from its edge AJ28BRO), the
# heap of brick and earth under it (HEAP, ragged levels, weeds where the day falls), the daylight's pool round it
# (DAY_RINGS: 188 under the hole, 12 less each ring, to the cellar's grey NOW_BASE); standing water at the floor's
# height in the north-east part (WATER, AJ28BWA), the east rack of the north wall toppled into it (TOPPLED, lying on its
# back from its place, 16 high), the crates sunk to heaps where they stood (NOW_CRATES), the walls damp to a tide line
# 22 over the floor (DAMP)
DAMP = "AJ28BDW"
NOW_BASE, NOW_EAST = 116, 126           # the cellar's grey; toward the fall's foot (x 880..944), NOW_CELLAR_EAST 136
HOLE = (628, 3226, 680, 3264)
# The heap under the hole (the mend of 2026-12-11, "it looks built, not fallen"): a fall of brick and earth, not a
# stepped pyramid. Its pieces in the order they are laid (heap_pieces(): a later one lies on an earlier one), each a
# convex outline with no edge along the walls; several pieces of one floor make a level's ragged outline. The levels lie
# off one another and rise unequally (5, 11, 5, 11, 5): steep on the west under the hole's wall, its fall spilt east
# and south-east, where the vault's east edge gave way first, two blocks lying on that slope (J1, J2). On top a crown of
# three pieces side by side at three heights (C1..C3), none on top of another (stacked, small ones read as a post); at
# its foot five lumps (K1..K5), some a little way off, none under the hell knight's 24 at (740, 3250). The face of
# each piece (B the brick AJ28BHB, E the earth AJ28BHS) changes along each level's rise, so that no level reads as a
# course; weeds on top where the day falls.
# (name, floor, face, weeds, outline)
HEAP = [
    ("L1a", -251, "E", 0, [(625, 3238), (631, 3224), (650, 3220), (666, 3226), (659, 3262), (640, 3267), (630, 3257)]),
    ("L1b", -251, "B", 0, [(656, 3222), (698, 3212), (717, 3218), (711, 3237), (688, 3245), (662, 3239)]),
    ("L1c", -251, "E", 0, [(660, 3265), (666, 3240), (692, 3234), (711, 3245), (708, 3262), (685, 3270)]),
    ("L2a", -240, "B", 0, [(629, 3250), (640, 3233), (661, 3229), (667, 3235), (658, 3261), (644, 3267), (636, 3263)]),
    ("L2b", -240, "E", 0, [(662, 3234), (682, 3227), (695, 3242), (692, 3257), (667, 3262)]),
    ("J1", -241, "B", 0, [(690, 3222), (704, 3216), (709, 3226), (695, 3232)]),
    ("J2", -245, "E", 0, [(691, 3259), (701, 3254), (705, 3263), (693, 3266)]),
    ("L3a", -235, "E", 0, [(638, 3235), (652, 3228), (674, 3233), (690, 3246), (678, 3255), (650, 3250)]),
    ("L3b", -235, "B", 0, [(637, 3249), (648, 3243), (662, 3252), (656, 3264), (640, 3261)]),
    ("L4a", -224, "B", 1, [(634, 3252), (646, 3237), (661, 3241), (666, 3255), (650, 3264)]),
    ("L4b", -224, "E", 1, [(658, 3240), (673, 3232), (685, 3239), (675, 3253), (666, 3249)]),
    ("L5a", -219, "E", 1, [(637, 3251), (659, 3236), (665, 3248), (657, 3257)]),
    ("L5b", -219, "B", 1, [(663, 3242), (675, 3234), (683, 3247), (669, 3253)]),
    ("C1", -215, "B", 1, [(641, 3248), (647, 3242), (655, 3249), (650, 3257)]),
    ("C2", -208, "E", 1, [(655, 3245), (667, 3242), (672, 3246), (663, 3254)]),
    ("C3", -212, "E", 1, [(665, 3249), (671, 3236), (678, 3245), (674, 3252)]),
    ("K1", -249, "B", 0, [(717, 3211), (725, 3208), (731, 3213), (727, 3221), (721, 3219)]),
    ("K2", -250, "E", 0, [(696, 3206), (703, 3200), (711, 3203), (709, 3208), (702, 3212)]),
    ("K3", -247, "E", 0, [(709, 3278), (715, 3274), (722, 3279), (720, 3286), (711, 3283)]),
    ("K4", -252, "B", 0, [(685, 3276), (692, 3272), (696, 3275), (695, 3279), (688, 3281)]),
    ("K5", -251, "E", 0, [(748, 3201), (750, 3196), (756, 3200), (755, 3204), (751, 3206)]),
]
HEAP_PAD = (624, 3196, 760, 3288)       # the part of the cellar's floor the heap's pieces are cut into
HEAP_FACE = dict(B="AJ28BHB", E="AJ28BHS")
DAY_RINGS = [(200, 8), (188, 18), (176, 30), (164, 44), (152, 60), (140, 78), (128, 98)]   # (light, reach past the hole)
HOLE_LIGHT = 212
WATER = [(752, 3284, 880, 3328), (776, 3270, 864, 3292), (848, 3296, 904, 3344), (736, 3304, 784, 3328)]
TOPPLED = ((784, 3256, 848, 3328), 2)    # the rack RACKS[2] (784..848 on the north wall), lying where it fell
NOW_CRATES = (36, 32, 24, 36)           # the crates' heights NOW (THEN 48): sunk to heaps of board
# Each side of a crate has a picture as wide as itself (tools/gfx_return_mends.py), laid whole over what cuts it (2026-12-26:
# a picture of 64 on sides of 32 to 48 began anew at every pool's edge, and PORTERS read "P", "POR"); of CRATES in their
# order: (its south and north sides, its west and east ones), T after it THEN, N NOW
CRATE_FACES = (("AJ28ME", "AJ28ME"), ("AJ28MF", "AJ28MF"), ("AJ28MJ", "AJ28MK"), ("AJ28ML", "AJ28ML"))
NOTICE = ((1008, 3136), (1056, 3136))      # THEN: the hoist's notice beside its button (gfx_return_hill.hoist_notice)
CTRL_SILL = (CTRL_AT[0], CTRL_AT[1] + 96 * 3)          # the sill's control sector at each time (slabs()' row, the 4th)

LIGHT = {NOW: dict(hill=200, knoll=200, ravine=168, house=176, cave=120),
         THEN: dict(hill=120, knoll=120, ravine=124, house=168, cave=144)}
FRONT_NIGHT = 160         # THEN: the least light of the building's front at night (build(); the knoll's pools 145..200)
LAMP, TECHLAMP, CANDLE = 2028, 86, 34
LAMPS_THEN = [(60, 2250), (-600, 2060), (200, 2060), (640, 2060),          # the hillside
              (-340, 2912), (-170, 2912), (110, 2912), (274, 2912),       # the knoll (MAP07's)
              (-680, 2496), (300, 2420), (760, 2420),                     # the ravine: the west steps' foot, the pool,
              (48, 2424), (560, 2424),                                    # the portal; the wreck's west end, the stream
              (-320, 2568)]                                               # by the path under the far bank (2026-12-11)
HOUSE_LAMPS = [(-424, 2984), (-96, 2984)]                                 # MAP07's first; the second moved from the bay

DECK_FLAT = {NOW: "FLAT5_1", THEN: "FLAT5_2"}       # (the night lab's)
RAIL_WALL = {NOW: "WOOD3", THEN: "WOOD1"}
WRECK_FLAT = "AJ28HWK"                  # (tools/gfx_return_hill.py wreck())
TRESTLE = {NOW: "AJ28HTN", THEN: "AJ28HTR"}         # the deck's sides while it stands (its parapets' side)
SLATS = {NOW: "AJNSHN", THEN: "AJNSHT"}


def in_service(v):
    return v >= FIRST or v < LAST


# --- MAP07's pieces, laid into a scratch map and moved into this one ---------------------------------------------------
def transplant(src, m, dy):
    """Everything of the scratch map `src` into `m`, y + dy (its sectors, lines, cuts; a line's back= sector renumbered)."""
    base = len(m.sectors)
    for poly, s in zip(src.polys, src.sectors):
        m.polys.append([(x, y + dy) for x, y in poly])
        m.sectors.append(dict(s, raw=dict(s["raw"])))
    for key, val in src.lineprops.items():
        v = dict(val)
        if "back" in v:
            v["back"] += base
        if "fit" in v:                                                 # (H7.slant: a point of the wall, its stretch)
            (x, y), scale = v["fit"]
            v["fit"] = ((x, y + dy), scale)
        assert "whole" not in v, v
        m.line(*[(x, y + dy) for x, y in key], **v)
    m.cut(*[(x, y + dy) for x, y in src.cuts])
    for th in src.things:
        m.things.append(dict(th, y=th["y"] + dy))
    m.align |= src.align
    assert not src.chunks and not src.joins and src.line_hook is None


class Scratch:
    """MAP07's module drawing into a map of our own for a while (its functions use their module's `m` and LAMPS)."""
    def __init__(self, lamps):
        self.tmp, self.lamps = Map(), lamps

    def __enter__(self):
        self.saved = H7.m, H7.LAMPS, H7.DIM
        H7.m, H7.LAMPS, H7.DIM = self.tmp, self.lamps, bool(self.lamps)     # by day (no lamps) no pools, no glow
        return self.tmp

    def __exit__(self, *a):
        H7.m, H7.LAMPS, H7.DIM = self.saved


def T(tag, pic=""):
    return H7.T(tag, pic)


# The wreck (the dressing, 2026-12-11; Vadim: "a plain slab"): the deck falls in three lengths that come to rest at
# heights of their own (night.zs NightDeck: a sector's user_rest moves its rest, -120, by that much), two gaps between
# them down to the ravine's floor (its rock shows, user_wreck), joists snapped across each gap; the breaks' faces the
# splintered ends of the planks (the lengths' `side`, seen only once they are down: THEN pale new timber AJ28ASP, NOW
# grey AJ28ASQ). THEN the planks where a charge sat scorched (AJ28ASC); NOW the same pieces grey (AJ28HWK) and two
# boards rotted through to the rock. Beside it, flat in the ravine's floor until the deck lands and then risen
# (user_rest over the floor's -128): two parapets lying off to the sides (their boarding up), three trestle posts
# snapped and standing (AJ28APT THEN, AJ28APN NOW), one lying aslant. All clear of the tests' walks (map28hilltest.zs
# MODE 7: the company's places, the banks' runs at x 76 and 300, the run across at y 2496; map28test.zs MODE 3's walk
# along y 2490..2496); (160, 2496) and the parapets at y 2496 come to rest at -120 as before.
# Since 2026-12-25 the outer two lie clearly apart from the middle one (10 over it and 5 under it before, which did not
# read): the south length tilted up onto the bank's foot in three strips of 12 (-98, -104, -110), the north one 8 over the
# middle (-112). The middle one stays (the tests and the way along the ravine walk it), 24 at most between two
WRECK_LENGTHS = [(2400, 2412, 22), (2412, 2424, 16), (2424, 2436, 10), (2456, 2536, 0), (2556, 2592, 8)]   # (y from, y
#                                                                                                    to, user_rest)
WRECK_GAPS = [(2436, 2456), (2536, 2556)]                               # down to the floor (-128)
WRECK_JOISTS = [(124, 132), (188, 196)]                                 # snapped across each gap: -123
WRECK_SCORCH = [(104, 2456, 140, 2480), (184, 2404, 216, 2424)]         # THEN where the charges at (100, 2464) and
                                                                        # (220, 2408) sat
WRECK_ROTTED = [(120, 2500, 128, 2528), (192, 2562, 200, 2588)]         # NOW: two boards rotted through
SPLINTER = {THEN: "AJ28ASP", NOW: "AJ28ASQ"}
POST_SIDE = {THEN: "AJ28APT", NOW: "AJ28APN"}
POST_TOP = {THEN: "AJ28ARF", NOW: WRECK_FLAT}
# beside it: (shape, user_rest, what): a parapet lying (8 high), a post standing (snapped), a post lying aslant
WRECK_WEST = [((56, 2528, 80, 2588), 0, "rail"), ((84, 2572, 92, 2580), 44, "post")]
WRECK_EAST = [((236, 2404, 260, 2468), 0, "rail"), ((228, 2524, 236, 2532), 48, "post"), ((228, 2580, 236, 2588), 36, "post"),
              ([(252, 2540), (258, 2534), (304, 2580), (298, 2586)], 4, "post")]   # (its sides at 45 degrees)
WRECK_OFF = -8                                                          # the gaps and the rotted boards: on the floor


def _rest(rest, wreck=None):
    r = dict(user_rest=rest) if rest else {}
    return dict(r, user_wreck=wreck) if wreck else r


def deck_pieces(when):
    """The deck's features for ajarmap.shaped in DECK_BOX: standing as before (the deck at 0, the parapets at 40, their
    outer faces the trestle); its pieces' rests and their looks once down."""
    then = when == THEN
    down = None if then else WRECK_FLAT
    feats = []

    def span(y1, y2, **k):
        rest, wreck = k.pop("rest", 0), k.pop("wreck", None)
        feats.append(((104, y1, 216, y2), dict(raw=_rest(rest, wreck), side=k.get("side", SPLINTER[when]))))
        for x1, x2 in ((96, 104), (216, 224)):
            feats.append(((x1, y1, x2, y2), dict(floor=40, side=TRESTLE[when], raw=_rest(rest, wreck))))

    for y1, y2, rest in WRECK_LENGTHS:
        span(y1, y2, rest=rest, wreck=down)
    for y1, y2 in WRECK_GAPS:
        span(y1, y2, rest=WRECK_OFF, wreck=H7.ROCKF)
        for x1, x2 in WRECK_JOISTS:
            feats.append(((x1, y1, x2, y2), dict(raw=_rest(-3, down or DECK_FLAT[when]), side=SPLINTER[when])))
    for r in (WRECK_SCORCH if then else WRECK_ROTTED):
        for y1, y2, rest in WRECK_LENGTHS:                             # (one that lies over two strips in two pieces)
            if y1 < r[3] and r[1] < y2:
                feats.append(((r[0], max(r[1], y1), r[2], min(r[3], y2)),
                              dict(raw=_rest(rest, "AJ28ASC") if then else _rest(WRECK_OFF, H7.ROCKF), side=SPLINTER[when])))
    return feats


def wreck_beside(when, west):
    """The wreck's pieces beside the deck, features for the ravine's fit: flat in its floor until the deck lands."""
    tag, flat = DECK[when], DECK_FLAT[when] if when == THEN else WRECK_FLAT
    out = []
    for shape, rest, what in (WRECK_WEST if west else WRECK_EAST):
        top, side = (flat, TRESTLE[when]) if what == "rail" else (POST_TOP[when], POST_SIDE[when])
        out.append((shape, dict(id=tag, side=side, raw=_rest(rest, top))))   # (rest over -120)
    return out


def wreck_landed(when=NOW, rest=-120):
    """The wreck as NightDeck leaves it once down (rest: args[3] - args[2], -120), as plain features for a ravine's fit:
    each piece at its own floor (rest + user_rest), its flat the one it shows once down (user_wreck), no tag, nothing
    that moves. MAP07 is NOW after the blast from its start (Vadim's note of 2026-12-16, "leftovers of the bridge, that
    we demolish later"): map_hinges7 lays these into its ravine, at these coordinates."""
    out = []
    pieces = [(s, dict(c, side=c.get("side", SPLINTER[when]))) for s, c in deck_pieces(when)]
    pieces += [(s, dict(c)) for s, c in wreck_beside(when, True) + wreck_beside(when, False)]
    for shape, change in pieces:
        raw = dict(change.pop("raw", {}))
        change.pop("id", None)
        change.pop("floor", None)
        out.append((shape, dict(change, floor=rest + raw.get("user_rest", 0),
                                ftex=raw.get("user_wreck") or change.get("ftex") or DECK_FLAT[when])))
    return out


# NOW the east steps a worn path up the rock (the dressing, 2026-12-11; Vadim: "stacked blocks"): sixteen
# rises of 8 eastward (EAST_STEPS; eight of 16 until 2026-12-25), each step's
# edges ragged, the treads earth worn into the grass (AJ28AEP), worn rock (AJ28ARK, no courses) on the risers; north of them the ravine's floor and
# boulders lying at the path's side (bodies: BOULDERS, the same rock all over), weeds round their feet (AJ28AWR). Laid by hand in STEPS_BOX
# (east_steps_now()): the ravine's floor there is a hole in its fit. The way up as wide as before or wider (64 at
# least: each tread from the bank's wall at y 2400 to its north edge, never south of EAST_STEPS's)
STEPS_BOX = (512, 2400, 800, 2520)
STEP_YS = (2400, 2424, 2448, 2464, 2472, 2480, 2488, 2496, 2504, 2512, 2520)     # the risers' points (along y)
_JAG = (0, 4, -3, 5, -5, 2, -2, 6, -4, 3, -6, 1)
_LEAN = (4, -5, 6, 1, -6, 5, -3)             # each riser's own lean and bow (east_steps_now())
_BOW = (3, 6, -4, 5, -1)
STEP_PATH, STEP_WEEDS, BOULDER_TOP, STEP_ROCK = "AJ28AEP", "AJ28AWR", "AJ28ARK", "AJ28ARK"
# the boulders against the far wall (y 2592), 48 clear of the steps' north edges (2512 at most) and of each other or
# less than 32 apart, so that no pocket is left that a body 32 wide gets into and one 48 wide does not (mapcheck's SLOT); their
# corners cut at 45 degrees, so that the ravine's grid meets them at whole units
BOULDERS = [(ajarmap.octagon(520, 2564, 560, 2592, 10), 18), (ajarmap.octagon(584, 2560, 632, 2592, 12), 28),
            (ajarmap.octagon(680, 2560, 744, 2592, 14), 44), (ajarmap.octagon(752, 2566, 800, 2592, 9), 24)]


# NOW the low road's mouth forty years on (Vadim's note of 2026-12-18, of MAP07's east end: "looks strange why it's just
# solid wall there even though later we have hole there"): the bank came down over the tunnel's mouth and the worn
# path goes up over the slide. The path's top step meets the end wall (x 800) from y 2400 to 2512, at the hillside's 0:
# under it lie THEN's south jamb, the mouth's south two thirds (y 2448..2512), the lintel over them and the plate's
# place. North of it the rest shows from the ravine's floor (lower textures on x 800, laid from the strip's 32 behind
# the end wall: gfx_return_hill.portal_now): the north jamb (y 2544..2592), the mouth's north end (2512..2544) packed
# with the fall up to the lintel, the lintel's north stone, the DEPOT plate hanging by its north fixing. Before it on
# the floor the path leaves free a low heap of fallen stone (MOUTH_HEAP, the boulders' rock; under 24, so it is walked
# over and is no step to anything), the rubble between (MOUTH_RUBBLE, AJ28HRB). Nothing of it is a way.
NOW_PORTAL = {(2544, 2592): "AJ28HQ2", (2512, 2544): "AJ28HQM"}
MOUTH_RUBBLE = (720, 2520, 800, 2548)
MOUTH_HEAP = [(ajarmap.octagon(774, 2521, 800, 2546, 6), 14), (ajarmap.octagon(744, 2525, 764, 2543, 5), 7)]
RUBBLE = "AJ28HRB"


def weeds(poly):
    """The weeds round a boulder's foot: its box 12 wider each way (to the far wall, kept north of STEPS_BOX and in
    the ravine; square, so that no slant of it crosses a boulder's off the whole units)."""
    xs, ys = [p[0] for p in poly], [p[1] for p in poly]
    return (max(min(xs) - 12, 224), max(min(ys) - 12, STEPS_BOX[3]), min(max(xs) + 12, 800), 2592)


def east_steps_now(tmp, rav):
    """NOW's east steps in STEPS_BOX: the risers B0..B16 (B16 the east wall, straight), each a ragged line north along
    STEP_YS; step k between B(k) and B(k+1), south of its ragged north edge, from its y2 (EAST_STEPS's) on B(k) to a
    point on B(k+1) no further south, by a point between; north of it the ravine's floor. West of B0 the floor to the
    box's edge. Each riser is a line of its own (a lean, a bow and the jags of _JAG, 11 at most from its nominal place and
    never nearer than 4 to the next), so that no two run side by side as a stair's do."""
    x0, y0, x1, y1 = STEPS_BOX
    n, step = len(EAST_STEPS), 16
    jag = iter(_JAG * 40)
    B = []
    for k in range(n + 1):
        lean, bow = _LEAN[k % len(_LEAN)], _BOW[k % len(_BOW)]
        line = []
        for y in STEP_YS:
            t = min(1, (y - y0) / 96)                             # 0 at the bank's wall, 1 at the path's north edge
            line.append(0 if k == n else round(lean * (2 * t - 1) + bow * (1 - (2 * t - 1) ** 2) + next(jag) * 0.7))
        B.append(line)
    for k in range(1, n + 1):                                         # never nearer than 4 to the one before it
        B[k] = [max(d, p + 4 - step) for d, p in zip(B[k], B[k - 1])]
    for k in range(n - 1, -1, -1):                                    # ... nor past the wall
        B[k] = [min(d, q + step - 4) for d, q in zip(B[k], B[k + 1])]
    B[n] = [0] * len(STEP_YS)
    B = [[(544 + step * k + d, y) for d, y in zip(line, STEP_YS)] for k, line in enumerate(B)]
    floor = dict(rav)
    tmp.sector([(x0, y0)] + B[0] + [(x0, y1)], **floor)
    for k, (r, f) in enumerate(EAST_STEPS):
        y2 = r[3]
        jw = STEP_YS.index(y2)                                   # its north edge: from y2 on B(k)
        je = jw + (k % 3 == 0 and y2 < 2512)                     # ... to y2 or the next point on B(k + 1) (the wall: 2512)
        (xa, ya), (xb, yb) = B[k][jw], B[k + 1][je]
        mid = [((xa + xb) // 2, max(y2, (ya + yb) // 2 + (3 if k % 2 else 0)))] if xb - xa > 8 else []
        north = [B[k][jw]] + mid + [B[k + 1][je]]
        tmp.sector(B[k][:jw + 1] + mid + B[k + 1][je::-1], **dict(rav, floor=f, ftex=STEP_PATH, side=STEP_ROCK))
        tmp.sector(north + B[k + 1][je + 1:] + B[k][jw + 1:][::-1], **floor)


def east_path():
    """NOW's worn path up out of the ravine's east half, as features for the ravine's fit: the weeds round the
    boulders' feet, the boulders, and STEPS_BOX a hole (d_hole) that east_path_laid() fills. MAP07's ravine lays the
    same (map_hinges7: the hill after the blast is MAP28 NOW's, and the path with it)."""
    return ([(weeds(poly), dict(ftex=STEP_WEEDS)) for poly, _ in BOULDERS]
            + [(poly, dict(floor=PIT + h, ftex=BOULDER_TOP, side=STEP_ROCK)) for poly, h in BOULDERS]
            + [(MOUTH_RUBBLE, dict(ftex=RUBBLE))]
            + [(poly, dict(floor=PIT + h, ftex=BOULDER_TOP, side=STEP_ROCK)) for poly, h in MOUTH_HEAP]
            + [(STEPS_BOX, dict(d_hole=1))])


def east_path_laid(tmp, rav, first):
    """The hole east_path() left in the fit (its sectors made since `first`) taken out, and the steps laid in it by
    hand (east_steps_now(), `rav` the ravine's floor)."""
    for i in range(len(tmp.sectors) - 1, first - 1, -1):
        if tmp.sectors[i].get("d_hole"):
            del tmp.sectors[i], tmp.polys[i]
    east_steps_now(tmp, rav)
    for (y1, y2), tex in NOW_PORTAL.items():                   # what shows of the portal (and the end wall's block)
        tmp.cut((800, y1), (800, y2))
        tmp.line((800, y1), (800, y2), lower=tex, exact="lower", blocking=True)


# THEN the ravine's two walls (the dressing, 2026-12-11; Vadim: the far wall near black from the south bank): a strip of
# the floor along each bank lit in soft steps (dress28.glow: the brightest of it and a lamp's pool), so that the banks'
# faces (the lines' lowers, lit by the ravine's side) read from the other bank; and a lamp by the path at the longest
# dark stretch (LAMPS_THEN's last, the ravine's west half by the far bank)
BANK_GLOW = [(16, 172), (40, 160), (64, 148), (88, 136)]   # (out from the bank's face, light): the ravine's base is
                                                            # 124 (at 144 by the walls they were still black in a view)


def banks_glow(when):
    if when != THEN:
        return []
    x1, y1, x2, y2 = RAVINE
    feats = []
    for d, light in reversed(BANK_GLOW):
        feats += dress28.glow(None, [((x1, y2 - d, x2, y2), light), ((x1, y1, x2, y1 + d), light)])
    return feats


def piece(when, look=None, dy=0):
    """The hill at one time, at NOW's coordinates, in a map of its own (`look`: MAP28's, tools/look28.py, laid `dy` north of
    here; MAP07 asks for no look)."""
    then = when == THEN
    L = LIGHT[when]
    if look and look.spec("store", when):
        L = dict(L, cave=look.spec("store", when).get("light", L["cave"]))
    lamps = {LAMP: LAMPS_THEN, TECHLAMP: HOUSE_LAMPS} if then else {}
    with Scratch(lamps) as tmp:
        # the hillside
        hill = dict(floor=0, light=L["hill"], ftex="AJGRASS", **H7.WILD)
        rock = dict(floor=48, side=H7.STONE)
        H7.fit((-992, 2000, -96, 2400), [((-672, 2128, -608, 2192), rock), ((-352, 2256, -288, 2320), rock)], **hill)
        H7.fit((-96, 2000, 32, 2272), [], **hill)
        blast = ([(BOX, dict(floor=BOX_H, ftex="AJ28HBT", side="AJ28HBX")), (WIRE, dict(ftex="AJ28HWR"))] if then
                 else [(BOX, dict(floor=BOX_H, ftex="AJ28HBU", side="AJ28HBN"))])    # NOW rusted, no handle, no cable
        H7.fit((32, 2000, 800, 2400), [(PORCH, H7.low()), (OBS_PORCH, H7.low()), ((416, 2128, 480, 2192), rock)] + blast,
               above=H7.FRONT, **hill)
        court(tmp, when, L)
        H7.over((32, 2400), (96, 2400), H7.FRONT)                     # the stump's porch, from the ravine
        # the observatory's back: windows (lit THEN), a door under a porch, the garden wall west of it
        for s in (-256, 128, 256, 576):
            tmp.cut((s, 2000), (s + 64, 2000))
            tmp.line((s, 2000), (s + 64, 2000), mid=T("YA" if then else "YB"))
        face = H7._face("D", "A", OBS_DOOR[0], (0, -1))
        tmp.cut(*OBS_DOOR)
        if then:
            tmp.line(*OBS_DOOR, mid=face, special=130, args=(LOCKED,), playeruse=True, repeatspecial=True, exact=True)
        else:
            tmp.line(*OBS_DOOR, mid=ajarmap.boarded(face), exact=True)
        tmp.cut((-400, 2000))
        H7.front(((-400, 2000), (800, 2000)))
        H7.front(((-96, 2272), (-96, 2400)), ((-96, 2272), (32, 2272)), ((-96, 2400), (32, 2400)))   # the stump
        tmp.cut(*STUMP_PORCH)
        x1, y1, x2, y2 = BOX                                           # the blasting box: its four sides, pushed from
        for a, b in (((x1, y1), (x2, y1)), ((x2, y1), (x2, y2)), ((x2, y2), (x1, y2)), ((x1, y2), (x1, y1))):
            tmp.line(a, b, blocking=True, special=130, args=(BRIDGE if then else BOX_NOW,), playeruse=True,
                     playeruseback=True, repeatspecial=True)   # any side (they face the box: pushed from their back)
        # the ravine: the west steps, the shelf along the far bank's foot, the cave's porch; the pool; NOW the east steps
        rav = dict(floor=PIT, light=L["ravine"], ftex=H7.ROCKF, **H7.WILD)
        steps = [(r, dict(floor=f, ftex=H7.PAVE, side=H7.STONE)) for r, f in WEST_STEPS]
        # (no SHELF, MAP07's sky down to 48 along the bank's foot: the bank's top is open ground under the sky at 512,
        # far_bank(); the porch's roof is a 3D floor, PORCH_SLAB, as the cave's and the door's leaf: slabs())
        first = len(tmp.sectors)
        H7.fit((-992, 2400, 96, 2592), steps + [(CAVE_PORCH, dict(id=PORCH_SLAB[when]))] + banks_glow(when)
               + wreck_beside(when, west=True), above="AJ7XR", **rav)
        east = [(POOL, dict(ftex="AJWATER"))]
        if then:
            east += [(STREAM, dict(floor=STREAM_F, ftex="AJWATER", id=STREAM_TAG))]
        else:                                                          # NOW: the worn path up (east_steps_now())
            east += east_path()
        H7.fit((224, 2400, 800, 2592), east + banks_glow(when) + wreck_beside(when, west=False), above="AJ7XR",
               **rav)
        dress28.lit(tmp, first)
        if not then:
            east_path_laid(tmp, rav, first)
        for (y1, y2), tex in PORTAL.items() if then else ():       # the portal's jambs (and MAP07's rock over them)
            tmp.line((800, y1), (800, y2), mid=tex, exact=True)
        # the deck (the night lab's, turned): planks, parapets; NightDeck moves them
        # (the dressing, 2026-12-11: in pieces that come to rest at heights of their own, deck_pieces())
        tag = DECK[when]
        d = dict(ctex="F_SKY1", ceil=512, id=tag, light=L["ravine"] + (32 if then else 16))
        ajarmap.shaped(tmp, DECK_BOX, deck_pieces(when), floor=0, ftex=DECK_FLAT[when], wall=RAIL_WALL[when], **d)
        for x in (DECK_BOX[0], DECK_BOX[2]):                       # its trestle one picture along the deck, whatever pieces
            tmp.line((x, DECK_BOX[1]), (x, DECK_BOX[3]), exact="lower")     # it lands in (each began the picture anew)
        # the cave: its door (a bolt of both times, Map28Bolt), the two rooms; THEN the porters' store. Over all of
        # them the bank's top is open ground under the sky (far_bank()): the door's sector and the cave's are open to
        # the sky at 512 and roofed by 3D floors (slabs()): the leaf (LEAF, its control sector moved by the bolt), the
        # porch's roof over the door (PORCH_SLAB), the cave's roof (CAVE_SLAB, 112 over its floor as MAP07's)
        cave_door(tmp, L, LEAF[when], PORCH_SLAB[when])
        cave = dict(floor=PIT, ceil=512, ctex="F_SKY1", light=L["knoll"], wall=H7.CAVEW, ftex=H7.ROCKF,
                    id=CAVE_SLAB[when])
        niche = None
        dressed = bool(look and look.spec("store", when))
        if dressed:                                                    # (tools/look28.py: MAP28's look alone)
            niche = look28.store(look, tmp, sys.modules[__name__], when, cave,
                                 dict(floor=PIT + 32, ftex=T("WD"), side=T("WD")), dy)
        else:
            tmp.sector(rect(*CAVE1), **cave)
        if dressed:
            pass
        elif then:
            tmp.sector(rect(CAVE2[0], CAVE2[1], CAVE2[2], SHELF_BOX[1]), special=1024, **cave)    # the store: a secret
            tmp.sector(rect(*SHELF_BOX), **dict(cave, floor=PIT + 32, ftex=T("WD"), side=T("WD")))
        else:
            tmp.sector(rect(*CAVE2), **cave)
        slabs(tmp, when, L)                                            # (its walls: far_bank(), with the trees on them)
        # the knoll
        kn = dict(floor=0, light=L["knoll"], ftex="AJGRASS", **H7.WILD)
        if not then and H7.LOOK:                                       # the wood between the building's wings: MAP07's
            kn["wall"] = WOOD_DAY                                      # picture has the night sky over its tips
        H7.fit(KNOLL, [((128, 2880, 256, 2944), H7.low()), ((-320, 2880, -192, 2944), H7.low()),
                       ((-416, 2720, -352, 2784), dict(floor=48, side=H7.STONE))], above=H7.FRONT, **kn)
        for s in (0, 320):                                             # the house's painted windows east of it
            tmp.cut((s, 2944), (s + 64, 2944))
            tmp.line((s, 2944), (s + 64, 2944), mid=T("YA" if then else "YB"))
        # the transit house: two real windows onto the knoll, its door, the transit instrument, the seat
        for x in WINDOWS:
            H7.bars((x, 2944), (x + 64, 2944), (0, 1), 0, H7.FRONT, T("T"))
        H7.fit(HOUSE, [((-288, 3088, -224, 3152), H7.CASE), ((-128, 3216, -64, 3280), H7.SEAT)],
               floor=0, ceil=160, light=L["house"], **H7.TRANSIT)
        H7.pictures("T", 3280, (-384, -192) if then else (-384, -256))
        a, b = DOOR_KNOLL
        if then:                                                       # shut for the night
            c, e = (a[0], a[1] + 16), (b[0], b[1] + 16)
            tmp.sector([a, b, e, c], floor=0, ceil=0, light=160, wall="AJHDOR", ftex="AJTRIMF", ctex="AJTRIMF")
            for p, q in ((a, b), (c, e)):
                tmp.line(p, q, special=130, args=(LOCKED,), playeruse=True, repeatspecial=True, exact=True)
            for p, q in ((a, c), (b, e)):
                tmp.line(p, q, mid="AJTRIM", dontpegbottom=True)
            ajarmap.roomdoor(tmp, *DOOR_NORTH, (0, 1), 0)              # to the covered way (stage 1's)
        else:                                                          # an ordinary door, both ways (Vadim, 2026-12-08:
            ajarmap.roomdoor(tmp, a, b, (0, 1), 0)                     # MAP07's locks 3 and 4 shut him out on the knoll)
        H7._doors("D", a, b, (0, 1), "A", "T", 16)                     # (no lock plates on either face)
        tmp.cut(*CAVE_LEVER)                                           # MAP07's lever of the cave (THEN it works)
        live = dict(special=130, args=(CAVE if then else RUSTED,), playeruse=True, repeatspecial=True)   # NOW: its words
        tmp.line(*CAVE_LEVER, mid=("AJ7LV" + H7.LOOK) if H7.LOOK else "AJLEVR", exact=True, **live)
        # the horizon round the hill (MAP07's); THEN the ravine's east end is the low road's
        back = H7.FRONT or "AJBRICK"
        # (since 2026-12-09 along the hill's east and west edges only, from end to end, each ending on the building:
        # the far bank between them is open ground, far_bank(), so no sky lower than the building's lies before it)
        if then:
            H7.horizon([(800, 2000), (800, 2400)], back, "AJ7XR")
            H7.horizon([(800, 2592), (800, 2944)], "AJ7XR", back)
        else:
            H7.horizon([(800, 2000), (800, 2944)], back, back)
        west = len(tmp.sectors)
        H7.horizon([(-992, 2944), (-992, 2000)], back, "")                # (its ends: the building, the court's wall)
        if not then:
            country_by_day(tmp, west)
        garden(tmp, when, L)
        far_bank(tmp, L, back, WOOD_XS, WOOD_YS, CAVE_DOOR, niche=niche)
        far_bank(tmp, L, back, WOOD_E_XS, WOOD_YS)
        cellar(tmp, when, L, look, dy)                                           # the goods cellar on the low road
        if then:
            H7.rail(*RAILS_THEN)
            # the bridge's gate across the deck's knoll end
            tmp.line(*GATE, mid="AJ28HGA", midboth=True, blocking=True, dontpegbottom=True, exact=True,
                     special=130, args=(LOCKED,), playeruse=True, repeatspecial=True)
            # the barrier across its south end: condemned, wired to be blown (the blast takes it: Map28Blast; its
            # face to the hillside, its back AJ28HBB set by Map28Blast on the deck's side)
            tmp.line(*BARRIER, mid="AJ28HBA", midboth=True, midscale=(2, 2), blocking=True, dontpegbottom=True,
                     exact=True, id=BARRIER_ID, special=130, args=(CONDEMNED,), playeruse=True, playeruseback=True,
                     repeatspecial=True)
            low_road(tmp, look, dy)
            # the sky transfer: MAP07's night (on a line between two of the hillside's sky sectors, never drawn)
            tmp.cut((32, 2000), (32, 2064))
            tmp.line((32, 2000), (32, 2064), special=190, args=(SKY_TAG, 255), upper=NIGHT_SKY)
    for sec in tmp.sectors:                     # the horizon's strips (MAP07's NIGHT) as light as the hill at this time
        if sec["light"] == H7.NIGHT:
            sec["light"] = L["hill"]
    return tmp


GARDEN_WALL = 152      # MAP07's garden wall, its coping (AJ7G3 rows 360..512 under MAP07's sky at 512)
GATE_TEX = {THEN: "AJ28HSG", NOW: "AJ28HSR"}        # the steps' gate (tools/gfx_return_hill.py steps_gate)
STILE_TEX = {THEN: "AJ28HSD", NOW: "AJ28HSB"}       # the stile's door in the garden wall; NOW nailed up (stile_door)


def court(tmp, when, L):
    """MAP07's court under the roof's north edge, in place of the garden wall that stood along y 2000 (Vadim, 2026-12-09,
    image5: "I don't quite like that this whole area is just a wall. Doesn't make much sense. Can we build it as in early
    Observatory map, but get it closed (door and stairs)?"). Laid with map_hinges7's helpers as MAP07 lays it ("the
    hillside, the ravine, the knoll": ajarmap.fitted of (-992, 1696, -400, 2000), BUILT), at both times:
    - the court COURT, grass, under the sky, open to the hillside along y 2000; its east side the observatory's west
      wall (BUILT's FRONT, full height), turning the corner from the back's front at (-400, 2000);
    - the eight steps up to the roof along that wall (PAVE, STONE, 20 each from y 1984 south to 1728), climbed at both times
      (2026-12-25; until then the gate stood at their foot), the landing at UP with MAP07's gatepost behind an iron gate
      across their head (THEN locked for the night, NOW rusted shut), and MAP07's rail beside the first step (the only one
      a body steps onto from the court); the others' west sides open, a run off them lands on the court's grass;
    - its south side the roof's edge with MAP07's rail along y 1696 (its gap too), behind it MAP07's roof, seen through the
      gate's bars from the top step and never reached (roof(), ROOF_SHUT);
    - its west side the garden wall with the stile's door in a recess (garden(), STILE)."""
    then = when == THEN
    feats = [(r, dict(floor=f, ftex=H7.PAVE, side=H7.STONE)) for r, f in COURT_STEPS]
    feats += [(LANDING, dict(floor=H7.UP, ftex="AJTRIMF", side=H7.STONE)),
              (GATEPOST, dict(floor=H7.UP + 56, ftex="AJTRIMF", side=H7.STONE))]
    ajarmap.fitted(tmp, COURT, feats, floor=0, light=L["hill"], ftex="AJGRASS", **H7.BUILT)
    roof(tmp, when, L)
    H7.rail(*ROOF_RAILS)
    for a, b in ROOF_SHUT:
        tmp.cut(a, b)
        tmp.line(a, b, blocking=True)
    H7.rail(STEPS_SIDE)
    tmp.line(*STEPS_GATE, mid=GATE_TEX[when], midboth=True, blocking=True, dontpegbottom=True, exact=True, special=130,
             args=(LOCKED if then else GATE_NOW,), playeruse=True, playeruseback=True, repeatspecial=True)


def roof(tmp, when, L):
    """The observatory's roof over the court (2026-12-25), MAP07's own ("the roof, between the lane and the dome": the same
    box, the same helpers): its two skylights, the porch and the door to the dome's gallery, the dome's cornice and drum
    along x -400 with its two slanting walls, the full height of the building's walls west and south of it. THEN its
    skylights are lit from below as the house's windows are, the door shut; NOW they are dark, dirty, panes gone
    (AJ28HSK), the door nailed up as the back's (ajarmap.boarded). To be looked at only."""
    then = when == THEN
    sky = H7.SKYLIGHT if then else dict(H7.SKYLIGHT, light=L["hill"], ftex="AJ28HSK", side="AJ28HSK")
    dome = H7.T("YD")
    H7.fit(ROOF, [(ROOF_PORCH, H7.low(H7.UP))] + [(r, sky) for r in SKYLIGHTS], above=dome, floor=H7.UP, light=L["hill"],
           ftex=H7.ROOFF, **H7.ROOFO)
    for corner in ROOF_CORNERS:
        tmp.sector(corner, floor=H7.UP, light=L["hill"], ftex=H7.ROOFF, **H7.ROOFO)
        H7.slant(corner[0], corner[1], mid=dome)
    x = ROOF[2]
    H7.front(((x, 1120), (x, 1216)), ((x, 1344), (x, 1504)), tex=dome)
    face = H7._face("D", "A", ROOF_DOOR[0], (1, 0))
    tmp.cut(*ROOF_DOOR)
    tmp.line(*ROOF_DOOR, mid=face if then else ajarmap.boarded(face), exact=True)


def country_by_day(tmp, first):
    """NOW the country west of the hill by day (2026-12-25; H7.horizon's strips since `first`): from the court's steps he
    looks over the wood's tops, and MAP07's country beyond (AJ7XH: a night picture, 32 high) let the day sky's lower edge
    show between them as a dark band. Its strip is a rise of land now: hills in haze up to COUNTRY (AJ28HCY, on the
    line where the strip began), their skyline over it (AJ28HCZ, see-through, 64), the sky behind. THEN, and in MAP07,
    the night sky is one blue to its foot and the country with its lights stays as it is."""
    x1, x2 = HILL_BOX[0] - 144, HILL_BOX[0] - 112
    for sec, poly in zip(tmp.sectors[first:], tmp.polys[first:]):
        if sec["ceil"] == 32 and min(p[0] for p in poly) == x1:
            sec.update(floor=COUNTRY, ceil=COUNTRY + 64, side="AJ28HCY", wall=H7.FRONT)
            y1, y2 = min(p[1] for p in poly), max(p[1] for p in poly)
            tmp.line((x2, y1), (x2, y2), mid="AJ28HCZ")           # (hung from its sky)
            # what closes it, nothing drawn: behind it and past its north end (the building stands on the two strips
            # before it only: a wall here would show its last 64 beside the building's corner)
            for box in ((x1 - 16, y1, x1, y2), (x1, y2, x2, y2 + 16)):
                tmp.sector(rect(*box), floor=COUNTRY, ceil=COUNTRY, ctex="F_SKY1", ftex="AJ7XK", light=sec["light"],
                           wall="AJ7XR", side="AJ7XR")
            return
    raise AssertionError("the west horizon's far strip")


WOOD_DAY = "AJ28HWD"  # NOW: AJ7XN with the day's sky painted over its tips (gfx_return_hill.wood_by_day)
COUNTRY = 136          # its hills' height; their skyline up to 64 over it


def garden(tmp, when, L):
    """The court's west wall: MAP07's garden wall (AJ28HGW, GARDEN_WALL high), the wood's treetops over it (AJ7XT on the
    line, in the opening of the wall's top under the sky), from the hillside to the roof's west end (GARDEN, behind the
    court and the roof's strip). The stile's place (MAP07: a squeeze at x -1008, y 1800..1848, from the lane MAP28 has
    not): a plain wooden door in a recess 16 deep (STILE), its face the lower of the recess's back (AJ28HSD; NOW nailed
    up, AJ28HSB), the treetops over it as over the wall; THEN "Locked for the night.", NOW nailed shut (Map28Voice 8).
    The hill's west horizon ends on it (Vadim, 2026-12-09, image4: "The issue is still here (the hole)"): its strips
    end square at y 2000 against the wall's top, so the wall turns the corner behind the horizon's own trees, its
    treetops over it there too, thinning out at its west end (AJ28HTW); no opening, no piece standing alone. What closes
    the wall's top and the roof's strip lies under the sky, closed, where nothing is behind it."""
    h = GARDEN_WALL
    shut = dict(floor=h, ceil=h, ctex="F_SKY1", ftex="AJ7XK", light=L["hill"], wall="AJ7XR", side="AJ7XR")
    top = dict(shut, ceil=512, side="AJ28HGW", wall=H7.FRONT)
    x1, y1, x2, y2 = GARDEN
    (sx, s1), (_, s2) = STILE
    # (2026-12-25: the sky over it at 512 as the hill's, so that the building's north face behind its south end, the roof's
    # west wall turning the corner, is seen over it; the treetops stand on the wall's top)
    sx -= 16
    tmp.sector(rect(x1, y1, sx, y2), **top)
    tmp.sector(rect(sx, y1, x2, s1), **top)
    tmp.sector(rect(sx, s2, x2, y2), **top)
    tmp.sector(rect(sx, s1, x2, s2), floor=0, ceil=512, ctex="F_SKY1", ftex=H7.PAVE, light=L["hill"],
               wall="AJ28HGW", side="AJ28HGW")                         # the stile's recess
    tmp.sector(rect(x1 - 16, y1, x1, y2), **shut)                      # what closes them (nothing drawn)
    # the treetops stand on the wall's top (h; over the recess, whose floor is the ground's, raised to it), the wall laid
    # from its own top
    trees = dict(mid="AJ7XT", blocking=True, dontpegbottom=True, sideuser={"offsety_bottom": float(h - 512)})
    tmp.line((x2, y1), (x2, y2), **trees)
    mid = (sx + 16, (s1 + s2) // 2)                                    # (the court's own fit cuts the line there)
    tmp.cut(mid)
    for a, b in ((STILE[0], mid), (mid, STILE[1])):
        tmp.line(a, b, midraise=h, special=130, args=(LOCKED if when == THEN else STILE_NOW,), playeruse=True,
                 playeruseback=True, repeatspecial=True, **trees)
    tmp.line((sx, s1), (sx, s2), lower=STILE_TEX[when])                # the door's face
    tmp.cut((-1072, y2))
    tmp.line((-1072, y2), (x2, y2), **trees)                           # over the horizon's end, turning the corner
    tmp.line((-1104, y2), (-1072, y2), **dict(trees, mid="AJ28HTW"))   # ... and thinning out


def far_bank(tmp, L, back, xs, ys, door=None, hole=None, niche=None):
    """The far bank west and east of the knoll (Vadim, 2026-12-09, image6, THEN from the hillside's west part: "Also here -
    the sky overlaps the building"). (MAP07 has the same bank since 2026-12-26, map_hinges7.cave().) In MAP07 nothing could lie on the bank's top over the cave, so the sky came down to
    48 along the bank's foot (SHELF), the knoll's horizons ran along x -480 and along y 2592 and x 416 (their country
    under a sky at 32) and a strip closed under the sky ended the west one on the bank: each a sky lower than the
    building behind it (the knoll's north wall, 512, AJ7XN and FRONT), and a sky draws over everything behind it. Now
    the bank from the hill's west edge to the knoll (xs WOOD_XS) and from the knoll to the east edge (WOOD_E_XS) is real
    open ground at WOOD_F under the sky at 512, as every open-air sector of the hill: a grid of strips (xs by ys) whose
    inner lines carry the treetops (AJ7XT, two-sided, standing on the ground), so what is behind shows over and between
    them. The west one has the cave and its door cut out of it (their sectors open to the same sky, roofed by 3D floors:
    slabs()); trees stand on the cave's walls too (the slab's top is the ground there), not on the door's. Its north edge
    is the building's front, the west and east horizons end on it; the knoll's edge blocking (48 down to it), the
    ravine's bank blocking but at the door. `hole`: a rectangle within one cell of the grid, on its edges or not, that is
    the caller's (MAP07's Stray place beside its cave): no ground laid there, the trees round it as they are."""
    g = dict(floor=WOOD_F, ceil=512, ctex="F_SKY1", ftex="AJ7XK", light=L["knoll"], wall=back, side="AJ7XR")
    holes = []
    if door:
        (dx1, dy1), (dx2, _) = door
        holes = [(CAVE_BOX, "cave"), ((dx1, dy1, dx2, dy1 + 16), "door")]
    cut_x = set()
    if niche:                                                          # a look's niche behind the store's counter (look28)
        holes.append((niche, "cave"))
        cut_x = {niche[0], niche[2]} - set(xs)
        xs, ys = sorted({*xs, *cut_x}), sorted({*ys, niche[3]})

    def kind(x, y):                                                    # what the point (a cell's middle) is in
        for box, name in holes:
            if box[0] < x < box[2] and box[1] < y < box[3]:
                return name
        return "wood"

    for x1, x2 in zip(xs, xs[1:]):
        for y1, y2 in zip(ys, ys[1:]):
            if kind((x1 + x2) / 2, (y1 + y2) / 2) == "wood":
                for r in around((x1, y1, x2, y2), hole):
                    tmp.sector(rect(*r), **g)
    tree = dict(mid="AJ7XT", midboth=True, dontpegbottom=True)
    cavewall = dict(tree, lower=H7.CAVEW, sideuser={"offsety_bottom": -16.0})   # the cave's walls laid from its
    #                                    roof (-16) as MAP07's (a lower-unpegged lower is laid from the sky at 512)
    for i, x in enumerate(xs[1:-1], 1):                                # the treetops on the inner lines: not on the
        for y1, y2 in zip(ys, ys[1:]):                                 # door's, none inside the cave
            k = {kind(x - 8, (y1 + y2) / 2), kind(x + 8, (y1 + y2) / 2)}
            if "door" not in k and k != {"cave"}:
                if x in cut_x:                                         # (the niche's own cuts carry no trees)
                    if "cave" in k:
                        tmp.line((x, y1), (x, y2), **{p: v for p, v in cavewall.items() if p != "mid"})
                    continue
                tmp.cut((x, y1), (x, y2))
                tmp.line((x, y1), (x, y2), **cavewall if "cave" in k else tree)
    for y in ys[1:-1]:
        for x1, x2 in zip(xs, xs[1:]):
            k = {kind((x1 + x2) / 2, y - 8), kind((x1 + x2) / 2, y + 8)}
            if niche and y == niche[3] and "cave" not in k:
                continue
            if "door" not in k and k != {"cave"}:
                tmp.cut((x1, y), (x2, y))
                tmp.line((x1, y), (x2, y), **cavewall if "cave" in k else tree)
    knoll = xs[-1] if door else xs[0]
    tmp.line((knoll, ys[0]), (knoll, ys[-1]), blocking=True)          # nothing walks or flies off the knoll
    for x1, x2 in ((xs[0], dx1), (dx2, xs[-1])) if door else ((xs[0], xs[-1]),):    # ... or out of the ravine, but
        tmp.cut((x1, ys[0]), (x2, ys[0]))                              # by the door
        tmp.line((x1, ys[0]), (x2, ys[0]), blocking=True)


def around(cell, hole):
    """The rectangle `cell` without the rectangle `hole` (None, or one that does not lie in it: the cell as it is)."""
    x1, y1, x2, y2 = cell
    if not hole or not (x1 <= hole[0] and y1 <= hole[1] and hole[2] <= x2 and hole[3] <= y2):
        return [cell]
    a, b, c, d = hole
    return [r for r in ((x1, y1, x2, b), (x1, b, a, d), (c, b, x2, d), (x1, d, x2, y2)) if r[0] < r[2] and r[1] < r[3]]


def cave_door(tmp, L, leaf, porch):
    """The cave's door in the ravine's far bank (MAP28's at each time, and MAP07's since 2026-12-26): its sector open to the
    sky over the bank, `leaf` the tag of its leaf's 3D floor, `porch` that of the porch's roof over it (slabs()); its
    faces, its reveals, the cream jambs beside it."""
    a, b = CAVE_DOOR
    c, e = (a[0], a[1] + 16), (b[0], b[1] + 16)
    tmp.sector([a, b, e, c], floor=PIT, ceil=512, light=L["knoll"], wall="AJBOLT", ftex="AJTRIMF", ctex="F_SKY1",
               id=leaf, raw=dict(moreids=str(porch)))
    # the leaf's faces: the lower half of MAP07's door faces (the lintel and the steel), as an upper texture laid
    # from the door's ceiling showed them; a 3D floor's side is laid from the slab's top (0) by the line's mid
    # offsets, so 128 down
    tmp.line(a, b, exact=True, sideuser={"offsety_mid": 128.0})
    tmp.line(c, e, exact=True, sideuser={"offsety_mid": 128.0})
    for p, q in ((a, c), (b, e)):                                  # the reveals (the bank's top beside them),
        tmp.line(p, q, lower="AJTRIM", sideuser={"offsety_bottom": -48.0})   # laid from the floor as before
    H7._doors("Z", a, b, (0, 1), "A", "XG", 16)                    # (its faces: the leaf's, FF_UPPERTEXTURE)
    for (x1, x2), u in (((CAVE_PORCH[0], a[0]), 48.0), ((b[0], CAVE_PORCH[2]), 16.0)):   # the cream jambs beside
        tmp.cut((x1, a[1]), (x2, a[1]))                            # it, under the porch's roof (0) as before:
        tmp.line((x1, a[1]), (x2, a[1]), blocking=True, lower=T("A"),   # the bank's top (48) behind them
                 sideuser={"offsetx_bottom": u, "offsety_bottom": -48.0})


def slabs(tmp, when, L, at=CTRL_AT, cause=CAVE, moved=heights(floors=(PIT, PIT + 96))):
    """The 3D floors under the bank's top (Sector_Set3dFloor, 160, solid): the cave's roof (CAVE_SLAB, -16..48), the
    porch's roof over the porch and the door (PORCH_SLAB, 0..48, its sides MAP07's rock), the door's leaf (LEAF: its
    control sector tagged CAVE with the cause's floors, from -128 shut to -32 open, its top 0; its faces the door's
    lines' upper textures, MAP07's door faces: flag 16). The light under each is its control sector's (the cave's,
    the ravine's), over them the open air's. The control sectors stand off the hill, at this time's place (`at`).
    `cause`, `moved`: the leaf's control sector's tag and its raw fields (MAP07: its lever's tag, no cause)."""
    x, y = at
    for k, (tag, lo, hi, light, side, bottom, top, flags, raw, cid) in enumerate((
            (CAVE_SLAB[when], PIT + 112, WOOD_F, L["cave"], H7.CAVEW, "AJCEIL", "AJ7XK", 0, None, 0),
            (PORCH_SLAB[when], 0, WOOD_F, L["ravine"], "AJ7XR", H7.PORCH or "AJCEIL", "AJ7XK", 0, None, 0),
            (LEAF[when], PIT, 0, L["ravine"], "AJBOLT", "AJTRIMF", "AJTRIMF", 16, moved, cause))):
        y0 = y + 96 * k
        tmp.sector(rect(x, y0, x + 64, y0 + 64), floor=lo, ceil=hi, light=light, wall=side, ftex=bottom, ctex=top,
                   id=cid, raw=raw)
        tmp.line((x, y0), (x, y0 + 64), special=160, args=(tag, 1, flags, 255), dontdraw=True)
        for p, q in (((x, y0 + 64), (x + 64, y0 + 64)), ((x + 64, y0 + 64), (x + 64, y0)), ((x + 64, y0), (x, y0))):
            tmp.line(p, q, dontdraw=True)


def stretch(tmp, axis, a1, a2, walk, chan, fittings, chan_span=None, tag=STREAM_TAG, splits=()):
    """One straight stretch of the low road, along x (axis 0) or y (1): the walkway from a1 to a2 across `walk` (its two
    edges), the channel across `chan` from `chan_span`'s first to its second (along the stretch), a lit fitting at each
    of `fittings` (along it) over the walkway's middle, its pool of light round it (80 long). `splits`: more places
    along it where its sectors end (the goods cellar's gate across the north leg)."""
    w1, w2 = walk
    c1, c2 = chan
    s1, s2 = chan_span or (a1, a2)
    lo, hi = min(a1, s1), max(a2, s2)
    vs = sorted({a1, a2, s1, s2} | {v for f in fittings for v in (f - 40, f - 16, f + 16, f + 40) if lo < v < hi}
                | {v for v in splits if lo < v < hi})
    r = (lambda a, b, u, v: rect(a, u, b, v)) if axis == 0 else (lambda a, b, u, v: rect(u, a, v, b))
    for a, b in zip(vs, vs[1:]):
        near = any(f - 40 <= a and b <= f + 40 for f in fittings)
        under = any(f - 16 <= a and b <= f + 16 for f in fittings)
        lit = dict(floor=PIT, ceil=PIT + 96, light=LOW_LIGHT["pool" if near else "base"], **LOW_LOOK)
        if a1 <= a and b <= a2:
            if under:
                tmp.sector(r(a, b, w1, w1 + 16), **lit)
                tmp.sector(r(a, b, w1 + 16, w2 - 16), **dict(lit, ceil=PIT + 104, ctex="AJLITE", light=LOW_LIGHT["lamp"]))
                tmp.sector(r(a, b, w2 - 16, w2), **lit)
            else:
                tmp.sector(r(a, b, w1, w2), **lit)
        if s1 <= a and b <= s2:
            tmp.sector(r(a, b, c1, c2), **dict(lit, floor=STREAM_F, ftex="AJWATER", id=tag))


def low_road(tmp, look=None, dy=0):
    """THEN: the low road, one tunnel from x 800 (TUNNEL's west end) to the drop into the back lane at x 1440 (stage 3
    builds its end in the back lane's west wall, the drop and the squeeze stair). Since 2026-12-09 with a bend (part 3
    lies 1024 further north than it was first built: PLAN.md, "MAP28: the last part, "The last bus", as built"): east to
    x 1152, north up the north leg (x 1056..1152) to y 3568, east again (y 3472..3568) to the drop. The walkway 64 wide,
    the stream's channel 32 wide and 8 under it on the walkway's left going down (the north wall, the west wall, the
    north wall: STREAM_TAG running east, the north leg's BEND_TAG running north), MAP07's rock all along, a lit fitting
    every 112 over the walkway with its pool of light; the portal's lintel over its mouth."""
    x1, y1, x2, y2 = TUNNEL
    nx1, nx2 = BEND_X
    ny1, ny2 = BEND_Y
    if look and look.spec("road"):                                     # (tools/look28.py: MAP28's look alone)
        look28.road(look, tmp, sys.modules[__name__], dy)
    else:
        low_road_plain(tmp)
    tmp.line((x1, y1), (x1, y2), upper=LINTEL, dontpegtop=True, exact=True)     # laid from the ravine's sky (512)
    # the stream runs east: Scroll_Floor(tag, no control sector, the texture only, x, y), 128 + 32 a unit a tic; up the
    # north leg it runs north
    for tag, flow, speed in ((STREAM_TAG, ((1024, y2), (1032, y2)), (128 + 16, 128)),
                             (BEND_TAG, ((nx1, 2608), (nx1, 2600)), (128, 128 + 16))):
        tmp.cut(*flow)
        tmp.line(*flow, special=223, args=(tag, 0, 0) + speed, exact=True)


def low_road_plain(tmp):
    """Its three stretches as they are."""
    x1, y1, x2, y2 = TUNNEL
    nx1, nx2 = BEND_X
    ny1, ny2 = BEND_Y
    stretch(tmp, 0, x1, nx1 + 32, WALKWAY, CHANNEL, LOW_FITTINGS[:2], chan_span=(x1, nx1))
    stretch(tmp, 1, y1, ny1 + 64, (nx1 + 32, nx2), (nx1, nx1 + 32), BEND_FITTINGS, chan_span=(CHANNEL[0], ny2),
            tag=BEND_TAG, splits=(GATE_Y,))
    stretch(tmp, 0, nx2, x2, (ny1, ny1 + 64), (ny1 + 64, ny2), LOW_FITTINGS[3:], chan_span=(nx1 + 32, x2))


def lamp(box, at, light, size=32):
    """Features for ajarmap.fitted: a ceiling fitting (`size` square, AJLITE) at `at` and its pool of light (96 across),
    clipped to the room's `box`; `light` a dict of base, pool and lamp."""
    x, y = at
    h = size // 2
    return [((max(box[0], x - 48), max(box[1], y - 48), min(box[2], x + 48), min(box[3], y + 48)), dict(light=light["pool"])),
            ((x - h, y - h, x + h, y + h), dict(light=light["lamp"], ctex="AJLITE"))]


def cellar(tmp, when, L, look=None, dy=0):
    """The goods cellar on the low road (PLAN.md, "MAP28: the goods cellar, as built"), at one time, at NOW's coordinates.
    THEN: the hoist's landing west of the north leg (LANDING_BOX, at the road's height), its sill before the car's mouth
    (SILL: a 3D floor over the car's home bay, so that the mouth opens onto the landing when the car is up and onto the
    cellar when it is home), the shaft round the car (WELL: 24 wide, nobody stands in it; a grille onto it from the
    landing's window strip, blocking, and blocking lines wherever it meets a floor), the gate across the road, the way
    under the sill (ACCESS), the cellar, the ramp up past the gate into the road (RAMP_STEPS, RAMP_HEAD, RAMP_MOUTH).
    NOW: the sill's stub, the landing fallen into the cellar as a rubble stair (FALL, FALL_SOUTH), the shaft and the
    wreck, the cellar, the ramp's foot choked (CHOKED). The car itself (the frame's recess and stub, tag CAR_TAG) is
    build()'s (Times.frame)."""
    then = when == THEN
    li = CELLAR_LIGHT[when]
    rock = dict(LOW_LOOK)
    landing = well = under = ramp = room = rock
    lk = look.spec("cellar", when) if look else None                    # (tools/look28.py: MAP28's look alone)
    if lk:
        landing = dict(wall=lk["raw"], side=lk["plain"], ftex=lk["floor"], ctex=lk["ceil"])
        well = dict(landing, wall=lk["shaft"], side=lk["shaft"])
        under = dict(landing, wall=lk["plain"], ftex=lk["landfloor"])
        ramp = dict(landing, side=lk["riser"], ctex=lk["rampceil"])
        room = dict(landing, wall=lk["plain"])                          # (its bays: at the end)
    gate = dict(exact=True) if look and look.spec("road") else {}       # (the look's road has more cuts across it)
    top = CAR_TOP + 96                                                  # the road's ceiling, -32
    if then:
        main = LANDING_BOX[0]
        deck = dict(landing, ftex=LANDING_FLOOR[THEN])
        extra = look.bodies(lk.get("landing", ()), CAR_TOP, li["base"]) if lk else []      # (a look's bodies there)
        inside = lambda b: [((max(r[0], b[0]), max(r[1], b[1]), min(r[2], b[2]), min(r[3], b[3])), ch) for r, ch in extra    # noqa: E731
                            if r[0] < b[2] and b[0] < r[2] and r[1] < b[3] and b[1] < r[3]]
        ajarmap.fitted(tmp, main, lamp(main, (1000, 3048), li) + inside(main), floor=CAR_TOP, ceil=top, light=li["base"], **deck)
        for box in LANDING_BOX[1:]:
            if inside(box):
                ajarmap.fitted(tmp, box, inside(box), floor=CAR_TOP, ceil=top, light=li["base"], **deck)
            else:
                tmp.sector(rect(*box), floor=CAR_TOP, ceil=top, light=li["base"], **deck)
        tmp.cut(*HOIST_BUTTON, *NOTICE)
        tmp.line(*HOIST_BUTTON, special=130, args=(HOIST_TID,), playeruse=True, repeatspecial=True,
                 mid=lk["button"] if lk else "AJ28HCL",
                 exact=True)
        tmp.line(*NOTICE, mid=lk["notice"] if lk else "AJ28HNS", exact=True)
        tmp.line((792, 3016), (880, 3016), mid=GRILLE, midboth=True, blocking=True, dontpegbottom=True)  # the grille
        for x1, x2 in ((1056, 1088), (1088, 1152)):                     # the gate across the road, the channel too
            tmp.cut((x1, GATE_Y), (x2, GATE_Y))
            tmp.line((x1, GATE_Y), (x2, GATE_Y), mid="AJ28HGA", midboth=True, blocking=True, dontpegbottom=True,
                     special=130, args=(LOCKED,), playeruse=True, playeruseback=True, repeatspecial=True, **gate)
    else:
        slab = dict(landing, ftex=LANDING_FLOOR[NOW], side=(lk or {}).get("fallside", "AJ28HBE"))
        b, f = FALL_SOUTH
        tmp.sector(rect(*b), floor=f, ceil=top, light=FALL_LIGHT, **slab)
        for poly, f, light, sky in FALL:
            tmp.sector(poly, floor=f, ceil=FALL_SKY if sky else top, light=light,
                       **(dict(slab, ctex="F_SKY1") if sky else slab))
    tmp.line((880, 3016), (880, 3040), blocking=True)
    # the sill (NOW its stub): open from the cellar's floor to the road's ceiling, the 3D floor in it
    sill = dict(under, floor=CAR_HOME, ceil=top, light=li["base"] if then else FALL_LIGHT, id=SLAB[when])
    if then and inside(SILL):
        ajarmap.fitted(tmp, SILL, inside(SILL), **sill)
    else:
        tmp.sector(rect(*SILL), **sill)
    x, y = CTRL_SILL
    tmp.sector(rect(x, y, x + 64, y + 64), floor=SILL_UNDER, ceil=CAR_TOP, light=li["base"], wall=(lk or {}).get("fallside", "AJ28HBE")
               if not then else landing["wall"], ftex=lk["ceil"] if lk else "AJCEIL", ctex=LANDING_FLOOR[when])
    tmp.line((x, y), (x, y + 64), special=160, args=(SLAB[when], 1, 0, 255), dontdraw=True)
    for p, q in (((x, y + 64), (x + 64, y + 64)), ((x + 64, y + 64), (x + 64, y)), ((x + 64, y), (x, y))):
        tmp.line(p, q, dontdraw=True)
    # the shaft round the car
    for box in WELL:
        if then and box == WELL[2]:                                     # THEN its lamp over the car (the dressing)
            bx1, by1, bx2, by2 = box
            lit = SHAFT_LAMP
            for b in ((bx1, by1, bx2, lit[1]), (bx1, lit[3], bx2, by2)):
                tmp.sector(rect(*b), floor=WELL_F, ceil=top, light=WELL_LIGHT[when], **well)
            tmp.sector(rect(*lit), floor=WELL_F, ceil=top, light=SHAFT_LAMP_LIGHT, **dict(well, ctex="AJLITE"))
            continue
        tmp.sector(rect(*box), floor=WELL_F, ceil=top, light=WELL_LIGHT[when], **well)
    # under the sill, the way into the cellar
    tmp.sector(rect(*ACCESS), floor=CAR_HOME, ceil=SILL_UNDER, light=li["base"], **under)
    tmp.line((880, 3104), (880, 3128), blocking=True)
    # the cellar, its racks and crates (bodies: their sides the lower textures, their tops flats)
    if then:
        rack = dict(side="AJ28HRK", ftex="AJTRIMF", floor=CAR_HOME + 72)
        furniture = [(box, rack) for box in RACKS]
        for box, hgt in CRATES:
            furniture.append((box, dict(side="AJ28HKS", ftex="AJ28HKF", floor=CAR_HOME + hgt)))
        lamps = [f for at in CELLAR_LAMPS[when] for f in lamp(CELLAR, at, li)]
        if lk:
            furniture += look.bodies(lk.get("bodies", ()), CAR_HOME, li["base"], dy)
        ajarmap.fitted(tmp, CELLAR, lamps + furniture, floor=CAR_HOME, ceil=CAR_HOME + 144,
                       light=li["base"], **room)
    else:
        cellar_now(tmp, room, look, lk, dy)
    cellar_faces(tmp, then)
    if then:
        tmp.sector(rect(*CELLAR_FOOT), floor=CAR_HOME, ceil=CAR_HOME + 144, light=li["base"], **ramp)
        for (box, f), c in zip(RAMP_STEPS, RAMP_CEILS):
            tmp.sector(rect(*box), floor=f, ceil=c, light=li["base"], **ramp)
        tmp.sector(rect(*RAMP_HEAD), floor=CAR_TOP, ceil=top, light=li["base"], **ramp)
        tmp.sector(rect(*RAMP_MOUTH), floor=CAR_TOP, ceil=top, light=li["base"], **ramp)
    else:
        x1, y1, x2, y2 = NOW_CELLAR_EAST
        east = max(NOW_CELLAR_EAST_LIGHT, lk.get("light", 0) if lk else 0)
        tmp.sector([(x1, y1), (x2, y1), BEAM[1], BEAM[0], BEAM[3], BEAM[2], (x2, y2), (x1, y2)], floor=CAR_HOME,
                   ceil=CAR_HOME + 144, light=east, **dict(room, wall=lk["wall"] if lk else DAMP))
        tmp.sector(BEAM, floor=CAR_HOME + 24, ceil=CAR_HOME + 144, light=east,
                   **dict(room, ftex="AJTRIMF", side="AJ28HCQ"))
        for box, f in CHOKED:
            tmp.sector(rect(*box), floor=f, ceil=f + 96, light=li["base"], **ramp)
    if lk:                                                              # the cellar's walls in whole bays, corner to corner
        P = look.place(dy)
        x1, y1, x2, y2 = CELLAR
        P.bays((x1, y2), (x2, y2), lk["wall"])
        P.bays((x1, y1), (x1, y2), lk["wall"])
        P.bays((ACCESS[0], y1), (x1, y1), lk["wall"])
        P.bays((x2, y2 if then else NOW_CELLAR_EAST[1]), (x2, CELLAR_FOOT[3] if then else y1), lk["wall"])
        P.wall((x2, y1), (ACCESS[0], y1), lk["wall"], "top")            # over the way under the sill
        for p, q, name, *more in lk.get("pictures", ()):                # pieces that wear a picture of their own
            tmp.cut(p, q)
            P.wall(p, q, name, *more)                                   # (more: part, top)


def cellar_faces(tmp, then):
    """The sides of the cellar's crates (CRATE_FACES) and racks, each one picture from its own end over every cut."""
    racks = [box for k, box in enumerate(RACKS) if then or k != TOPPLED[1]] + ([] if then else [TOPPLED[0]])
    faces = [(box, None, None) for box in racks]
    faces += [(box, *(name + "NT"[then] for name in names)) for (box, _), names in zip(CRATES, CRATE_FACES)]
    for (x1, y1, x2, y2), face, end in faces:
        for a, b, tex in (((x1, y1), (x2, y1), face), ((x1, y2), (x2, y2), face), ((x1, y1), (x1, y2), end), ((x2, y1), (x2, y2), end)):
            if a[1] == b[1] and a[1] in (CELLAR[1], CELLAR[3]) or a[0] == b[0] and a[0] in (CELLAR[0], CELLAR[2]):
                continue                                                # (against the cellar's wall)
            tmp.line(a, b, exact="lower", **(dict(lower=tex) if tex else {}))


class PadCells:
    """Stands in for the map in ajarmap.fitted(): the cells inside `pad` are kept (cells: [(poly, props)]) to be cut
    into the heap's pieces, the rest go to the map."""
    def __init__(self, m, pad):
        self.m, self.pad, self.cells = m, pad, []

    def sector(self, poly, **props):
        x1, y1, x2, y2 = self.pad
        if all(x1 <= x <= x2 and y1 <= y <= y2 for x, y in poly):
            self.cells.append((poly, props))
        else:
            self.m.sector(poly, **props)


def _area2(poly):
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, poly[1:] + poly[:1]))


def _halves(poly, a, b):
    """The convex polygon `poly` cut by the line a-b: (its part left of a->b, its part right of it), exact."""
    def s(p):
        return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
    left, right = [], []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        sp, sq = s(p), s(q)
        if sp >= 0:
            left.append(p)
        if sp <= 0:
            right.append(p)
        if sp * sq < 0:
            t = Fraction(sp) / (sp - sq)
            x = (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
            left.append(x)
            right.append(x)
    return left, right


def _merged(pieces):
    """Two pieces with the same props that share a whole edge made one, while the two together stay convex (the cuts
    leave many slivers of plain floor within one cell)."""
    pieces = [(p if _area2(p) > 0 else p[::-1], props) for p, props in pieces]     # all counter-clockwise
    while True:
        owner = {}
        for k, (poly, _) in enumerate(pieces):
            for a, b in zip(poly, poly[1:] + poly[:1]):
                owner[(a, b)] = k
        used, merged = set(), 0
        for k in range(len(pieces)):
            if k in used:
                continue
            poly, props = pieces[k]
            for i, (a, b) in enumerate(zip(poly, poly[1:] + poly[:1])):
                j = owner.get((b, a))
                if j is None or j == k or j in used or pieces[j][1] != props:
                    continue
                other = pieces[j][0]
                o, n = other.index(b), len(other)                       # other runs b -> a: its rest goes in a -> b
                union = poly[:i + 1] + [other[(o + 2 + t) % n] for t in range(n - 2)] + poly[i + 1:]
                if all(_turn(p, q, r) for p, q, r in zip(union, union[1:] + union[:1], union[2:] + union[:2])):
                    pieces[k] = (union, props)
                    pieces[j] = None
                    used |= {j, k}
                    merged += 1
                    break
        pieces = [p for p in pieces if p is not None]
        if not merged:
            return [(_straight(p), props) for p, props in pieces]


def _turn(p, q, r):
    """p -> q -> r turns left or runs straight on (not back)."""
    cross = (q[0] - p[0]) * (r[1] - q[1]) - (q[1] - p[1]) * (r[0] - q[0])
    return cross > 0 or cross == 0 and (q[0] - p[0]) * (r[0] - q[0]) + (q[1] - p[1]) * (r[1] - q[1]) > 0


def _straight(poly):
    """`poly` without the corners where it runs straight on (the merges leave them; any a neighbour needs is put back
    by heap_pieces)."""
    out = [q for p, q, r in zip(poly[-1:] + poly[:-1], poly, poly[1:] + poly[:1])
           if (q[0] - p[0]) * (r[1] - q[1]) != (q[1] - p[1]) * (r[0] - q[0])]
    return out


def heap_pieces(cells, heap=None, layers=None):
    """The cells of the heap's pad (rectangles with their props: the daylight's rings, the hole, the dead fittings)
    cut along HEAP's outlines, each piece laid over what is under it: [(outline, props)]. Exact (fractions), so that
    two pieces meet at the same points; every point where one piece's corner lies on another's edge is put into that
    edge too, so that the builder (udmf) needs to find none on a slanting edge. `heap`: the pictures of HEAP's sides
    and tops, when a look gives its own (tools/look28.py). `layers`: another heap's pieces than HEAP's, [(outline,
    what the piece changes: the properties, or a function of the properties under it that gives them, None where it
    changes nothing)] (the depot's ruin: map_return_depot.ruin_heap)."""
    heap = heap or dict(HEAP_FACE, T="AJ28BHT", W="AJ28BHW")           # (or a look's: tools/look28.py)
    pieces = [([(Fraction(x), Fraction(y)) for x, y in poly], props) for poly, props in cells]
    if layers is None:
        layers = [(outline, dict(floor=floor, side=heap[face], ftex=heap["W" if weeds else "T"]))
                  for name, floor, face, weeds, outline in HEAP]
    for outline, lay in layers:
        shape = [(Fraction(x), Fraction(y)) for x, y in outline]
        if _area2(shape) < 0:
            shape.reverse()                                             # counter-clockwise: inside left of each edge
        edges = list(zip(shape, shape[1:] + shape[:1]))
        out = []
        for poly, props in pieces:
            change = lay(props) if callable(lay) else lay
            if change is None:
                out.append((poly, props))
                continue
            inside, rest = poly, []
            for a, b in edges:
                inside, outside = _halves(inside, a, b)
                if _area2(outside) != 0:
                    rest.append(outside)
                if _area2(inside) == 0:
                    break
            if _area2(inside) == 0:
                out.append((poly, props))                               # not under this piece: as it was
            else:
                out += [(r, props) for r in rest] + [(inside, dict(props, **change))]
        pieces = out
    clean = []
    for poly, props in pieces:
        pts = []
        for p in poly:
            if not pts or p != pts[-1]:
                pts.append(p)
        if pts[0] == pts[-1]:
            pts.pop()
        clean.append((pts, props))
    clean = _merged(clean)
    cells = {}                                                        # the corners by squares of 16
    for p in {p for poly, _ in clean for p in poly}:
        cells.setdefault((int(p[0] // 16), int(p[1] // 16)), []).append(p)
    done = []
    for poly, props in clean:
        full = []
        for a, b in zip(poly, poly[1:] + poly[:1]):
            full.append(a)
            on = []
            near = [v for i in range(int(min(a[0], b[0]) // 16), int(max(a[0], b[0]) // 16) + 1)
                    for j in range(int(min(a[1], b[1]) // 16), int(max(a[1], b[1]) // 16) + 1)
                    for v in cells.get((i, j), ())]
            for v in near:
                if v in (a, b) or not (min(a[0], b[0]) <= v[0] <= max(a[0], b[0])
                                       and min(a[1], b[1]) <= v[1] <= max(a[1], b[1])):
                    continue
                if (b[0] - a[0]) * (v[1] - a[1]) == (b[1] - a[1]) * (v[0] - a[0]):
                    on.append(v)
            on.sort(key=lambda v: abs(v[0] - a[0]) + abs(v[1] - a[1]))
            full += on
        done.append(([tuple(int(c) if c.denominator == 1 else float(c) for c in p) for p in full], props))
    return done


def cellar_now(tmp, rock, look=None, lk=None, dy=0):
    """The goods cellar NOW (the dressing, 2026-12-11): see HOLE, HEAP, DAY_RINGS, WATER, TOPPLED, NOW_CRATES, DAMP.
    Every body where THEN's stands (the racks, the crates, the fittings); the heap and the toppled rack clear of the
    walks (the fall's foot x 912..1000, the access x 880..944) and of the company's places."""
    x1, y1, x2, y2 = CELLAR
    hx1, hy1, hx2, hy2 = HOLE
    dim = lk.get("light", NOW_BASE) if lk else NOW_BASE
    feats = [((max(x1, hx1 - d), max(y1, hy1 - d), min(x2, hx2 + d), min(y2, hy2 + d)), dict(light=max(li, dim)))
             for li, d in reversed(DAY_RINGS)]
    feats.append(((880, y1, x2, y2), dict(light=max(NOW_EAST, dim))))
    feats += [(box, dict(ftex="AJ28BWA")) for box in WATER]
    for k, box in enumerate(RACKS):
        if k != TOPPLED[1]:
            feats.append((box, dict(side="AJ28HRN", ftex="AJTRIMF", floor=CAR_HOME + 72)))
    feats.append((TOPPLED[0], dict(side="AJ28BRL", ftex="AJ28BRT", floor=CAR_HOME + 16)))
    for (box, _), hgt in zip(CRATES, NOW_CRATES):
        feats.append((box, dict(side="AJ28BKH", ftex="AJ28BKT", floor=CAR_HOME + hgt)))
    if lk:
        feats += look.bodies(lk.get("bodies", ()), CAR_HOME, dim, dy)
    feats.append((HEAP_PAD, {}))
    feats.append((HOLE, dict(ceil=FALL_SKY, ctex="F_SKY1", light=HOLE_LIGHT)))
    for x, y in CELLAR_LAMPS[THEN]:                                     # THEN's fittings, dead
        feats.append(((x - 16, y - 16, x + 16, y + 16), dict(ctex="AJ28BLD")))
    pad = PadCells(tmp, HEAP_PAD)
    ajarmap.fitted(pad, CELLAR, feats, floor=CAR_HOME, ceil=CAR_HOME + 144, light=dim,
                   **dict(rock, wall=lk["wall"] if lk else DAMP))
    for poly, props in heap_pieces(pad.cells, lk and lk["heap"]):
        tmp.sector(poly, **props)
    for a, b in (((hx1, hy1), (hx2, hy1)), ((hx2, hy1), (hx2, hy2)), ((hx2, hy2), (hx1, hy2)), ((hx1, hy2), (hx1, hy1))):
        tmp.line(a, b, upper=lk["hole"] if lk else "AJ28BEH")
    for a, b in (((hx1, hy1), (hx2, hy1)), ((hx2, hy2), (hx1, hy2))):     # the roots from the long edges
        tmp.line(a, b, mid="AJ28BRO", midboth=True)


def bay(c):
    """PORTERS' bay in the house's east wall (the night lab's mouth(), turned to face west): the mouth, the shutter,
    the frame behind it (both times), the plate and the shutter's causes (THEN)."""
    y1, y2 = BAY
    start_open = in_service(START if c.then else NOON)
    c.room((-64, y1, -56, y2), floor=0, ceil=96, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF", light=c.light + 16)
    c.room((-56, y1, -48, y2), floor=0, ceil=96 if start_open else 0, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF",
           light=c.light + 16, id=SHUT[c.when], raw=heights(ceils=(0, 96), hold=True))
    c.line((-64, y1), (-64, y2), upper=T("T"))
    for x in (-56, -48):
        c.line((x, y1), (x, y2), upper=SLATS[c.when])
    c.frame((-48, y2), (-48, y1), (1, 0), BAY_FRAME, only=CLOCK_ONLY, trim=CLOCK_TRIM)


def night_front(m, north):
    """The building's front along y `north` never drawn darker than FRONT_NIGHT (MAP28 THEN, build(); MAP07)."""
    hook = m.line_hook

    def front_at_night(ld, sides, a, b, si, other, tex):
        if hook:
            hook(ld, sides, a, b, si, other, tex)
        if other is None and a[1] == b[1] == north and m.sectors[si]["light"] < FRONT_NIGHT:
            sides[ld["sidefront"]].update(light=FRONT_NIGHT, lightabsolute=True)
    m.line_hook = front_at_night


def build(m, t, look=None):
    m.align |= H7.m.align                                              # MAP07's walls are laid by where they are
    m.align |= {WOOD_DAY}                                              # ... and so is its wood by day
    for c in (t.now, t.then):
        transplant(piece(c.when, look, c.dy), m, c.dy)
        bay(c)
    # THEN at night the building's front along the hill's north edge (y 2944) is drawn dim, never darker than
    # FRONT_NIGHT: at the knoll's 120 its stretches beyond the lamps' pools, the far bank's and the horizons', were a
    # black slab against the stars from the hillside (the session, 2026-12-09); the pools over the knoll (170, 200) stay
    # the brightest part
    night_front(m, 2944 + t.then.dy)
    # the frames: 103 / 123 (the bay's, built in bay()), 104 / 124 in the stump, plain but for the Institute's plate (MAP07's 104)
    t.frame(*STUMP_FACE, (-1, 0), STUMP_FRAME, only=(NOW, THEN), plate=True)
    # the goods hoist's frame: in its car THEN, in the car's wreck NOW (one tag: they rise and sink as one); the call
    # button's thing on the landing THEN (map28hill.zs Map28Hoist: up on a call, home by itself after DWELL)
    t.frame(*CAR_MOUTH, (-1, 0), CAR_FRAME, floor=CAR_HOME, only=(NOW, THEN), tag=CAR_TAG,
            then=dict(trim=("AJ28HCP", "AJ28HKF")), now=dict(trim=("AJ28HCQ", "AJ28HKF")))
    # its cage: barred sides onto the shaft (see-through, blocking), and the landing's shaft gate over its mouth
    (x1, y1, x2, y2) = CAR_BOX
    for a, b in (((x1, y1), (x2, y1)), ((x1, y2), (x2, y2)), ((x1, y1), (x1, y2))):
        t.line(a, b, blocking=True, midboth=True, then=dict(mid="AJ28HCB", upper="AJ28BCU"),
               now=dict(mid="AJ28HCR", upper="AJ28BCV"))
    t.line(*CAR_MOUTH, dontpegtop=True, then=dict(upper="AJ28HLG"), now=dict(upper="AJ28HLN"))
    for sec, poly in zip(m.sectors, m.polys):         # the car lit as its shaft (its stub was ajarmap's dark 96)
        if sec["id"] == CAR_TAG:
            sec["light"] = CAR_LIGHT[THEN if min(q[1] for q in poly) > 3104 + 2048 else NOW]
    t.then.thing(992, 3112, HOIST_T, id=HOIST_TID, args=(CAR_TAG, CAR_TOP, CAR_HOME, DWELL, HOIST_SPEED))
    th, now = t.then, t.now
    # the stop THEN: the clock, its winder and switch, PORTERS' line (night.zs; map_night.py's mouth() and clock())
    th.thing(*CLOCK_AT, CLOCK_T, id=CLOCK_TID, angle=180, height=96, args=(START, 0, 100, 0, 0))
    # (no winder here since 2026-12-08: NOW's shutter follows only a stopped clock, so winding it does nothing that
    # matters; the works halt keeps both. The stop switch alone, under the clock)
    for kind, piece_, ftid in ((1, SWITCH, SWITCH_TID),):
        t.cut(*piece_, only=(NOW, THEN))
        th.line(*piece_, special=130, args=(ftid,), playeruse=True, repeatspecial=True)
        mx, my = (piece_[0][0] + piece_[1][0]) / 2, (piece_[0][1] + piece_[1][1]) / 2
        th.thing(mx - 2, my, FIXTURE_T, id=ftid, angle=180, height=40, args=(CLOCK_TID, kind))   # (2 off: not on the clock's spot)
    yc = sum(BAY) / 2
    th.thing(-65, yc, LINE_T, angle=180, height=102, args=(CLOCK_TID, SHUT[THEN], SHUT[NOW], FIRST, LAST),
             user_plate=PORTERS_PLATE)
    t.cause(-120, yc, SHUT[THEN], 2, tag=SHUT[THEN], start=1 if in_service(START) else 0)
    t.cause(-120, yc + 8, SHUT[NOW], 2, tag=SHUT[NOW], start=1 if in_service(NOON) else 0)
    # the bridge: its cause (down only), the deck at each time; the cave's bolt; the words for what is locked THEN
    # (the blast: args[1] the barrier's line, args[2] the deck's length; the plunger on the box's top)
    th.thing(40, 2100, BLAST_T, id=BRIDGE, args=(2, BARRIER_ID, DECK_BOX[3] - DECK_BOX[1], PLUNGER, 0))
    th.thing((BOX[0] + BOX[2]) / 2, (BOX[1] + BOX[3]) / 2, PLUNGER_T, id=PLUNGER, angle=0)
    th.thing(150, 2300, VOICE_T, id=CONDEMNED, args=(5, 0))
    x, y = BOARD_AT                                    # NOW: the notice's board, fallen, its face to the hillside (south),
    now.thing(x, y, BOARD_T, angle=270, args=(0, BRIDGE))      # its back to the deck; gone with the bridge (BRIDGE set)
    now.thing(x, y + 1, BOARD_T, angle=90, args=(1, BRIDGE))
    # NOW: the words of the court's shut ways and of the rusted box (map28.zs Map28Voice 6, 8, 7); THEN the gate and the
    # stile's door are "Locked for the night." (LOCKED)
    for k, (tid, voice) in enumerate(((GATE_NOW, 6), (STILE_NOW, 8), (BOX_NOW, 7))):
        now.thing(700 + 24 * k, 2100, VOICE_T, id=tid, args=(voice, 0))
    for c in (now, th):
        c.thing(160, 2496, DECK_T, args=(BRIDGE, DECK[c.when], 128, 8, 1 if c.now else 0))
    th.thing(-400, 3120, BOLT_T, id=CAVE, args=(2, CAVE, 0, 0, 0))
    now.thing(-400, 3120, VOICE_T, id=RUSTED, args=(4, 0))
    t.locked(-400, 3200, LOCKED)
    things(t)
    # THEN's sky: every THEN sector under the sky takes MAP07's night (Static_Init on the line in piece())
    lo, hi = 2896 + 2048, 2896 + 2048 + 4096          # THEN: more than half the offset past the AjarThen thing
    for s, poly in zip(m.sectors, m.polys):
        ys = [p[1] for p in poly]
        if s["ctex"] == "F_SKY1" and min(ys) >= lo and max(ys) <= hi:
            if not s["id"]:
                s["id"] = SKY_TAG
            elif s["id"] != SKY_TAG:
                s["raw"] = dict(s["raw"], moreids=str(SKY_TAG))


def things(t):
    now, th = t.now, t.then
    # lamps: THEN lit (their pools in piece()); NOW MAP07's knoll lamps and the house's stand, by day
    for x, y in LAMPS_THEN:
        th.thing(x, y, LAMP)
    for x, y in ((-340, 2912), (-170, 2912), (110, 2912), (274, 2912), (60, 2250)):
        now.thing(x, y, LAMP)
    for c in (now, th):
        for x, y in HOUSE_LAMPS:
            c.thing(x, y, TECHLAMP)
    # NOW's company (MAP07's ambush in the house; the knoll's garden; a few on the deck; two cacodemons over the
    # ravine), thinned by skill as every Doom monster is (udmf._skills)
    now.thing(-160, 3120, 3003, angle=270, ambush=True)                 # a baron
    now.thing(-380, 3040, 69, angle=270, ambush=True)                   # a hell knight
    for x, y in ((-100, 2700), (300, 2760)):
        now.thing(x, y, 66, angle=270)                                  # revenants
    for x, y in ((-300, 2660), (60, 2860), (360, 2640)):
        now.thing(x, y, 3001, angle=270)                                # imps
    now.thing(380, 2800, 65, angle=270)                                 # a chaingunner
    for x, y, kind in ((130, 2440, 3001), (190, 2440, 3001), (160, 2530, 3002)):
        now.thing(x, y, kind, angle=90)                                 # on the deck: two imps, a demon
    for x in (-250, 480):
        now.thing(x, 2496, 3005, angle=90, height=128)                  # cacodemons over the ravine
    # the goods cellar NOW: a hell knight, demons, spectres, imps in the cellar; two imps on the fall (nothing that flies:
    # the pocket is sealed and low); thinned by skill as above
    now.thing(740, 3250, 69, angle=0)                                   # a hell knight
    for x, y in ((800, 3260), (880, 3260)):
        now.thing(x, y, 3002, angle=90)                                 # demons
    for x, y in ((890, 3190), (1010, 3280)):
        now.thing(x, y, 58, angle=0)                                    # spectres
    for x, y in ((955, 3320), (1000, 3230)):
        now.thing(x, y, 3001, angle=90)                                 # imps by the fall's foot
    for x, y in ((1000, 3060), (1030, 3140)):
        now.thing(x, y, 3001, angle=270)                                # imps on the fall
    # its supplies: THEN on the landing (shells, a medikit), NOW in the cellar a little
    th.thing(1036, 2976, 2049)
    th.thing(1036, 3008, 2012)
    now.thing(900, 3320, 2008)
    now.thing(760, 3175, 2011)
    # health and ammunition where MAP07 has them (fewer), and THEN's store
    for x, y, kind in ((-440, 2900, 2012), (-440, 2860, 2049), (380, 2900, 2046), (-200, 3250, 2012),
                       (700, 2360, 2011), (-960, 2560, 2049), (712, 2536, 2012)):
        now.thing(x, y, kind)
    now.thing(-780, 2730, 2011)                                         # the cave, forty years on: a stimpack
    for x, y in ((-872, 2632), (-696, 2632)):
        now.thing(x, y, CANDLE)
    for x, kind in ((-860, 2012), (-800, 2049), (-740, 2046), (-700, 17)):
        th.thing(x, 2780, kind)                                         # the porters' store: on its shelves
    for x, y in ((-872, 2632), (-696, 2632)):
        th.thing(x, y, CANDLE)
    th.thing(-200, 2100, 2012)                                          # THEN on the hillside: a medikit


def lit_room(c, box, fittings, *, light, **base):
    """The room `box` (copy c's room()), with a ceiling fitting (32 by 32, AJLITE, 8 up) at each of `fittings` and a
    pool of light round it (96 across, +40): the 13th's lamps (stage 2's mend of stage 1)."""
    feats = []
    for x, y in fittings:
        feats.append(((x - 48, y - 48, x + 48, y + 48), dict(light=light + 40)))
    for x, y in fittings:
        feats.append(((x - 16, y - 16, x + 16, y + 16), dict(light=min(255, light + 96), ctex="AJLITE",
                                                             ceil=base["ceil"] + 8)))
    xs = sorted({box[0], box[2]} | {max(box[0], min(box[2], v)) for r, _ in feats for v in (r[0], r[2])})
    ys = sorted({box[1], box[3]} | {max(box[1], min(box[3], v)) for r, _ in feats for v in (r[1], r[3])})
    for x1, x2 in zip(xs, xs[1:]):
        for y1, y2 in zip(ys, ys[1:]):
            props = dict(base, light=light)
            for (a, b, cc, d), change in feats:
                if a <= x1 and x2 <= cc and b <= y1 and y2 <= d:
                    props.update(change)
            c.room((x1, y1, x2, y2), **props)
