"""MAP30 "As You Were": the town and the round (PLAN.md, "MAP30 "As You Were": the level as designed for its first
version", and the second version, stage 1: "the town whole", task map30-whole; the machinery is the four-times lab's,
tools/map_round.py). MAP=MAP30 ./run.sh; the checks are src/zscript/map30test.zs (MAP=MAP30 MODE=n tools/smoke.sh).

The town of MAP29 (tools/map_secondfix.py's coordinates, its north half, redrawn here: that module is neither imported
nor touched) at four times, one description built at each by ajarthen.Times with a table of looks:
Times(off=(0, 8192), before=True, old=True, after=True, after_open=True). NOW at MAP29's place, THEN y + 8192, BEFORE y
+ 16384, AFTER y - 8192. The looks (LOOKS): THEN MAP22's Working Day by day (its square's walls, AJ22SKY, light 224);
BEFORE THEN's walls standing in, brighter (240); NOW the night of MAP29's NOW square (MAP10's square's pictures, AJ7SKY,
150 in the square, 144 in the street; the street's fronts the same pictures as THEN's, its lamps lit); AFTER NOW's walls
at NOW's light, and where a stretch is taken Doom's (the leak's look, TAKEN, the IWAD's textures by name).

The ground, in NOW's coordinates:
  the square R0   x 1664..2400, y 64..656, laid under a sky at the bus's height (144, as MAP22's square) and raised
                  by HOUSES below. Its walls are the fence's panels, 144 high. In its south side west of the gate
                  a stone pier (x 1904..2000, 16 into the square) with frame a (105) in it, its mouth y 80 facing north,
                  nothing but the stub behind it. Between the street's two fronts (x 2048..2400) the square's south
                  side is the street's open mouth (task map30-square2, 2026-12-12, as MAP29's: gate()): the forecourt
                  runs on to y 64 under the street's sky, and across it at y 64 MAP29's fence (the time's panels, a
                  blocking middle texture 144 high) from the west corner to the gateway (MAP22's place): two stone
                  piers x 2208..2224 and 2352..2400 (on to the east front), y 48..64, bodies 144 high under the open sky, the passage x 2224..2352
                  between them open to the sky. Open at every time.
                  Houses round the square's south, east and west sides (task map30-square, 2026-12-12: MAP29's THE
                  SKY OVER THE SQUARE, HOUSES; see HOUSES below): the open ground under the street's sky (512), every
                  wall still 144 high under a closing strip 8 deep; on the three sides the strips are the houses' feet
                  (a soffit at 144) carrying their fronts to 512: west of the street and on the west side MAP29's
                  south houses (AJ29QW), on the east side the street's east front (AJ9XS), the shelter an arcade
                  under the east house, a bay over frame a's pier. Each house ends at the street's front with MAP29's
                  8-wide return carrying its front (x 2048, y 64..72; y 64, x 2392..2400). NOW a fence panel lies
                  torn down in the forecourt beside the gateway (FALLEN_PANEL, 4 high).
                  The shelter x 2400..2688, y 496..656 (a roof at 128 over all of it), its brass door a shut face
                  (THEN and BEFORE MAP28's AJ28DBD, LINE 6 over it; NOW and AFTER MAP22 NOW's recess in brass with Doom's
                  stone at its back) on its south wall x 2464..2528, the route board on its east wall, the eight lines' as
                  in the other maps (LINES_LIT: lit are those whose door of the bus works at that time), the town plan
                  with the lamps of a, b and c round the corner from it (told()); the stop's post (2384,
                  472). The bus, free-standing: its south face at y 704 (x 1776..2576), its north face y 848, its ends;
                  a true block (task map30-square2: ajarmap.bus(block=), bus_body(): its body a sector with its floor
                  at 144 under the sky at 512, its pictures the body's lower textures; the door rooms in it under the
                  sky at 512 with a solid 3D floor for their heads, 96..144; the stubs behind the doorways' portal
                  lines under a sky ceiling at 96), so that what stands behind it is seen whole over its roof.
  the lane        (lane(); as MAP22's square has it, walked) the pockets past the bus's ends x 1536..1776 and
                  2576..2816, y 656..896 (240 wide), the strip 48 deep behind the bus, and behind it the lane x
                  1536..2816, y 896..1152; its walls the fence's panels under the houses' feet (the west house on along
                  the west pocket and the lane's west end, the east house on the east; the lane's north side the fence
                  alone, 144 high under the open sky, MAP22's yard behind it as scenery with the garage and its wings
                  round it (task depot-fence: depot_side(); until then the depot's street range, task map30-depot)):
                  two benches facing the bus (x
                  1984 and 2240, 128 long, y 1008..1040; the place's bench: seat 16, armrests 24, back 32), the
                  posters, the lamps at the ends of the north wall (1560, 1128) and (2792, 1128), the low brick piece
                  under the depot's porch (x 2592..2688, y 1088..1152, roof 128, its fascia on three sides); in the
                  north wall the depot's bus gate (x 2304..2432) its leaf down, and under the porch the wicket (x
                  2608..2672) shut in a recess 16 deep. THEN and BEFORE MAP22's lane by day (Working Day: AJJ1QF0, the
                  bills AJJ1P01..03, the new leaf AJ22GS, the wicket glazed: the depot's window AJDWK0), the lamps unlit; NOW MAP29's
                  NOW lane (AJQF, what is left of the posters AJQFA, AJQFB, the leaf rusted AJ22GSN, the wicket Doom's
                  stone), the lamps lit with their pools; AFTER NOW's at AFTER's light, no lamps. No way out of it,
                  nothing to take.
  the bus's line  three fixed doorways in the bus's south face (ajarmap.doorway 1, 2, 3), each a door of the bus 64
                  wide, 8 deep, then a squeeze 48 wide (16 deep: empty hands), a vestibule (y 728..760), the doorway's
                  mouth at y 760: 1 NOW (151) / AFTER (251) at slot 2, x 2080..2144; 2 NOW (152) / THEN (252) at slot
                  3, x 2208..2272 (MAP29's door 4); 3 THEN (153) / BEFORE (253) at slot 4, x 2336..2400. The bus has
                  its eight door places at every time (task map30-bus-places, 2026-12-23; as MAP10, 22, 28 and 29 have
                  them: south 1..6, slots 0..5; north 7 at slot 4 and 8 at slot 1), and the time's doorways are at
                  their places among them (AFTER 1 at place 3, NOW 1 and 2 at 3 and 4, THEN 2 and 3 at 4 and 5, BEFORE
                  3 at 5); every other place is a door out of use, shut (shut_place(): NOW and AFTER Doom's stone in
                  the door's trim, 6 in brass, the old number plates; THEN and BEFORE the bus's folding door).
                  NOW and AFTER the old bus's pictures (livery B), THEN and BEFORE bus 10's (E). Over each door a
                  plate saying where it goes (PLATE; tools/gfx_asyouwere.py): THE SAME STOP / FORTY YEARS ON, ...
                  (task map30-street: 108 wide over its door and the panels either side, the words 10 high on two
                  lines, AJ30P over the door, AJ30K the panels with the plate's ends).
  the forecourt   x 2048..2400, y -256..64, slabs, under the sky at 512 (as the whole street), to the fence.
  the High Street x 2048..2400, y -2944..-256 (and on south, MAP29's: below): the carriageway x 2128..2320 at 0, the
                  pavements at 8 (kerbs). Three stretches AFTER: R1 y -1120..-256 with the forecourt; R2 y -1776..-1136
                  and its wall strip y -1136..-1120; R3 y -2944..-1792 and its strip y -1792..-1776 (each strip across
                  the whole street, three pieces), and all of MAP29's ground south of it.
  west front x 2048: the forecourt's houses (MAP08's AJ8XS) to y -256; the department store's front (AJ8Y3, its
                  blinds down) y -1264..-256; houses y -1792..-1264 with the arcade's mouth (y -1776..-1648, cut by
                  map_secondfix_town); the building site's hoarding y -2304..-1792 (a body 16 deep, 144 high; the
                  houses behind it over it); houses to y -2944. (The first version's frames b and c in this front
                  are gone.)
  east front x 2400: houses (MAP09's AJ9XS) y -656..44 with the night room's hall's mouth (y -368..-272; the hall x
                  2400..2560, floor 0, ceiling 128); the telephone exchange's front (AJ9Y1) y -1104..-656 with its porch
                  (y -912..-784, the door shut, its sign) and X2's way out (y -1008..-944); MAP04's houses (AJ4Y1W) y
                  -1472..-1104 with the archway (y -1280..-1184, 48 deep, its iron gate shut, dark behind); houses y
                  -2048..-1472 with X3's way out (y -1648..-1584) or, BEFORE, the open ground (y -1712..-1520); the safe
                  deposit's pavement x 2400..2480, y -2944..-2048 before its front (AJ29SF) at x 2480, NOW and THEN
                  with MAP29's porch on it (SD_PORCH, sd_porch(): task map30-street); at y -2944 the
                  street goes on (the first version's end across it is gone), only the safe deposit's front turns
                  east there.
  the south ground MAP29's town south of y -2944 at every time, laid by tools/map_secondfix_town.build (GROUND_ONLY:
                  no cold store inside, no company) through a stand-in for MAP29's module (town(), TownMap: ids
                  2960..2979 + 100 a time, points shifted): the street's south half x 2048..2400, y -3840..-2944, the
                  railway's viaduct y -4096..-3840 (its gates shut under the arch); the picture house THE PALACE x
                  1104..2048, y -3584..-3104 (its front open, the foyer, the two passages, the box, the auditorium in
                  tiers, the back exit opening by USE onto L3; the film a blank lit screen, the cinema look 1's R0); the
                  market x 2400..3232, y -3760..-3088 (two gateways from the street, the stalls, the columns, the clock;
                  the cold store a shut room); the arcade x 1560..2048, y -1776..-1648; the back lanes L1 x 1432..1560,
                  y -2976..-800, L2 x 976..1560, y -3104..-2976, L3 x 976..1104, y -3600..-3104; the dock's gate at y
                  -800 shut at every time (GATE_SHUT; the leaves' bodies are the lane's ground). Their looks by time
                  (town_tex, town_light): THEN MAP29 by day (the street at LOOKS' light, the market +88, the arcade
                  +80), BEFORE the same brighter, NOW MAP29's night with its lamps' pools and the picture house in the
                  cinema's look 3, AFTER NOW's walls at AFTER's light with no lamp lit, taken Doom's by stretch
                  (TOWN_PARTS: every name these places show, by part, for doom_name). Their things: none AFTER;
                  of the module's pick-ups the first-aid post's medikits THEN and BEFORE (its shutter up) and the fire
                  point's berserk THEN (its glass broken), as MAP29's day (TOWN_PICKUPS, SUPPLIES_OPEN; task
                  map30-company); the company is MAP30's own (COMPANY AND FIGHTS, below); MAP29's night and day
                  scripts are not run (its clock still at each time's hour: Map30Clock, THEN 3.30, BEFORE 11.40, NOW
                  stopped at 11.45; its signal lit NOW and out THEN and BEFORE: Map30SignalOut, 20700,
                  src/zscript/map30.zs). THEN the film on the Palace's screen: NOW's square, live (map30.zs Map30Film;
                  task map30-street); the other times' screens blank (NOW, AFTER) or lit (BEFORE).
  the rooms       X1 x 2480..2800, y -256..0, floor 48 (MAP29's night room's place); X2 x 2528..2848, y -1008..-752,
                  floor 96 (behind the exchange); X3 x 2592..2848, y -1776..-1456, floor 144 (behind the houses south of
                  the archway; laid north to south). Night rooms (ajarmap.way_home's plan and look): the door's far side
                  in one end (BLUE 202 in X1's west end, YELLOW 204 in X2's west end, PINK 206 in X3's south end) and a
                  brass frame for that door only in the other (108, 109, 110; only=5). BEFORE, THEN and NOW: X3 drops
                  into X2 (a passage x 2784..2848 at 144, 48 down at X2's south wall) and X2 into X1 (x 2656..2720 at
                  96, 48 down at X1's south wall); X1 drops out into the hall (an opening x 2496..2560 at 48 in its south
                  wall), X2 into R1 (its passage to the exchange's front at 96: 88 down), X3 into R2 (its passage to the
                  houses' front at 144: 136 down). BEFORE only the houses before X3 are not built: eight steps from the
                  pavement up to X3's west side (x 2400..2592, y -1712..-1520), both ways. AFTER the rooms are Doom's,
                  sealed, sources of the leak, two or three of Doom's in each.
  the way on      AFTER only: on the safe deposit's pavement eight steps of Doom's stone up from y -2432 to -2176 (to
                  160) and a landing y -2176..-2112; in the front the breach: a passage of Doom's stone through it, x
                  2480..2512, the bay's 64 wide, floor 160, 96 high, the front's stone carrying on over its mouth. Then
                  the places (tools/places30.py, task map30-places): joint 1's line at x 2512 (its stub x 2512..2560;
                  backrooms.joint, lines 154/254), tunnel 1 (a squeeze 128 in: empty hands from there on) down into
                  the theatre's green room (MAP03, AFTER, west of the town), the stage, the house, the foyer, tunnel 2 to the hotel's front doors (MAP02),
                  the lobby, the hall, the dining room, the kitchen, tunnel 3 up to joint 2 (lines 155/255; its town
                  side at x 2608, its stub x 2560..2608), 64 of passage at 160 and the breach's own squeeze (x
                  2672..2688, 48 wide, y -2168..-2120; ajarend.breach) into the gallery of the old hall.
  the end         (tools/ajarend.py, as LOOP calls it: tools/map_loop.py; the rules src/zscript/loop.zs AjarLoop and
                  flood.zs AjarFlood) AFTER: the old hall (MAP01's hall, pit, ledge, gallery and vault) with MAP01's (0,
                  0) at OLD_HALL, x 2688 (192 east of the place in the notes: RED's far side in its west wall is a recess
                  16 deep and a stub 48 deep, which at 2496 would lie over the safe deposit's pavement; at 2560 it ended
                  behind the front; since task map30-places 128 further east, for the two joints' stubs and the
                  gallery's passage), y -2880; GREEN an old door in its frame 113, open onto the vault (x 4688..5008);
                  the old cell (frame 111, RED hung in it), the watched cell and the capsule, the
                  night room at LOOP's places (OLD, WATCH, NIGHT: east of x 6000, clear of limbo and the vault); three
                  spots where walls are heard to fall (SLAMS: the gateway's passage, R2's strip, R3's strip). NOW: the
                  true MAP01 at MAP01's own place (x 0..1300, west of the town), its YELLOW left out (ajarend.true_map01),
                  its BLUE and GREEN leaning as MAP01 has them; they are made after the town's doors, so that a lookup
                  by colour (AjarHandler.DoorOf: the thinkers in the order the things were spawned) finds the town's.
The frames b and c: b (106) in the auditorium's south wall on its lowest tier (FRAME_B_WALL, x 1184..1248, y -3568;
its mouth 4 behind it at y -3572, facing north, nothing behind), c (107) in the market hall's east wall under the clock
(FRAME_C_WALL, x 3216, y -3456..-3392; mouth x 3220, facing west, 48 and more of free floor before it). Each a reveal
of the wall's own picture (reveal()).
The doors: D1 BLUE hangs NOW in a, D2 YELLOW THEN in b, D3 PINK BEFORE in c. Their old selves: BLUE AFTER (forty years);
YELLOW NOW (forty), AFTER (eighty); PINK THEN (ten), NOW (fifty), AFTER (ninety); AFTER they stand open (then.zs
AfterOpen) onto the far side AFTER in their rooms.
The leak AFTER (leak.zs; regions in the copy AFTER): R1, R2, R3 are regions 1, 2, 3, X1, X2, X3 the sources 4, 5, 6.
Frame a's recess AFTER is of R1; b's and c's, deep in the south ground, of R3, with the look of the room they stand
in. R2 is also the arcade, the dock's gate and L1 north of y -1776; R3 all the rest south: Doom's wall across L1 is a
strip y -1792..-1776 built as R3's street strip (LANE_STRIP; town_regions()). A stretch taken:
Doom's look (TAKEN), its tenants, and Doom's wall: R1 Doom's stone up in the gateway's passage to the piers' top
(its floor, tag R1_TAG, held while anybody stands in it), R2 and R3
their strip's ceiling down on the street (R2_TAG, R3_TAG), its flat F_SKY1 while untaken and Doom's taken (the look
swaps it), so that the strip's faces (Doom's stone, DOOM_WALL) are drawn while it is down.
Told at the stop (told()): the town plan on the shelter's south wall east of the brass door (PLAN_AT, AJ30MD by day,
AJ30MN by night: the streets, THE PALACE, MARKET HALL, YOU ARE HERE, the numbers 1, 2, 3 and their key, 1 THE STOP, 2
THE PALACE, 3 THE MARKET), and on it a lamp for each of a, b and c, lit in the colour of the door that hangs there at
that time (AJR<R..Y><c>, AjarHandler.BoardTick; until task map30-route-board three lamps of the route board).
The player starts AFTER at the shelter's brass door facing the square, a shotgun and two boxes of shells by him.
Ids: frames NOW 105..110 (THEN + 20, BEFORE + 40, AFTER + 60); far sides 202, 204, 206 (+ 20 a time); the bus's
doorways 151..153 / 251..253; squeezes 500; the town plan's lamps 600 + a frame's id (705..707 NOW, 725..727 THEN,
745..747 BEFORE, 765..767 AFTER). Sector tags: R1_TAG..R3_TAG 3041..3043, DAY_SKY_TAG 3051 (3050 NOW's
sky until task square-30, kept free). Things:
the regions 21..26 (REGION_TID + n), Doom's DOOMS (950). The end's (tools/ajarend.py): the true MAP01's frames 101..104
and RED's far side 201, its BLUE's and YELLOW's far sides 2696, 2698; the old hall's frames 113, 114, its far sides 261,
263, 2692, 2694; the cells' frames 111, 112; 2682..2689 (the capsule's door, the night room's ends, the cell's south
wall, the breach's line and sector, the slam spots' tid). MAP29's town: its ids 2960..2979 + 100 a time (the
picture house's ports 2972..2974 and glare 2975 one-sided portals at each time). The companies NOW and THEN (task
map30-company: COMPANY_NOW, COMPANY_THEN, the ambushers BLUE_TAKEN and YELLOW_TAKEN, the supplies; src/zscript/map30.zs
Map30Company): thing ids 3310 YELLOW's NOW, 3311 PINK's NOW, 3312 PINK's THEN. One editor number is new (20700,
Map30SignalOut); no door kind is new; the new pictures are the bus's plates (AJ30P*), the town plan (AJ30M*) and its
lamps (AJR<R|S|T|V|W|Y>*), tools/gfx_asyouwere.py.
The street as MAP29's (task map30-street, 2026-12-19): the safe deposit's porch NOW and THEN (sd_porch: Map30PorchClock
20710, Map30Board 20711), the first-aid post's niche THEN and BEFORE (gate()), the archway's gate THEN speaking when
used (Map30Voice 20712, tid VOICE_TID 3440), the film THEN (town_tex keeps AJ29FM THEN; map30.zs Map30Film), the
market's clock NOW at 11.45 (Map30Clock args 2), the bus's plates at the bay's width (bus(); AJ30K*); pictures AJ3ZC0,
AJ3ZD0 (the porch's clock THEN and NOW), AJ3UA0 (its board NOW), AJ30K* (patches AJ0K*).
The secrets (task map30-secrets, 2026-12-19; four counted, one a time: kiosk(), cold_store(), yard(), after30.hole()):
the kiosk NOW (its door's leaf 3401, the shutter's sectors 3402 NOW and THEN, the handle's cause tid 3403, the bolted
door's line 3404), the cold store THEN (its door's sectors 3410 BEFORE, THEN, NOW; the latch's cause tid 3411), the yard
BEFORE (the plank's and the board's 3D floors 3420, 3421), the room AFTER (no ids). Editor number 20702 (Map30ColdPlate,
the cold store's plate); pictures AJ3VA0, AJ3VB0 (the plate new and NOW), AJ30CIN, AJ30CEN (the store's inside and door
NOW); the east houses' wound picture AJ3W9XS1 with the opening.
"""
import types

import ajarend as E
import ajarmap
import backrooms as XR
import ajarthen
import map_secondfix_town as TOWN
import pinkyard22
import square22
from ajarmap import BLUE, YELLOW, PINK
from ajarthen import Times, NOW, THEN, BEFORE, AFTER, heights, leak, DOOMS, THEN_ID
from udmf import Map, rect, _clockwise

m = Map()
OFF = 8192
AT = (2200, -1000)                      # the AjarThen thing: a point of NOW in the street
t = Times(m, off=(0, OFF), at=AT, before=True, old=True, after=True, after_open=True)
for _c, _l in zip((t.now, t.then, t.before, t.after), (150, 224, 240, 150)):
    _c.light = _l                           # each copy's default light (LOOKS)

TIMES = (NOW, THEN, BEFORE, AFTER)
EARLIER = (NOW, THEN, BEFORE)           # the times the rooms are open
STEP = {w: THEN_ID * ajarthen.ID_STEP[w] for w in TIMES}     # a copy's ids: NOW's + this
TN = {BEFORE: "B", THEN: "T", NOW: "N", AFTER: "A"}

# --- the looks ------------------------------------------------------------------------------------------------------
# the street's fronts: the same pictures at every time (MAP29's, MAP22's THEN), by day or by night
HOUSES_W, HOUSES_E = "AJ8XS", "AJ9XS"   # MAP08's houses, MAP09's houses
STORE, BLIND, BLIND_SLOT = "AJ8Y3", "AJ29W1", "AJ29W2"      # the department store, its blinds down (one stopped short)
EXCH, EXCH_WIN, EXCH_PORCH, SIGN_EX = "AJ9Y1", "AJ9YB1", "AJ9YP1", "AJ29S2"   # the telephone exchange
YARD_FRONT = "AJ4Y1W"                   # MAP04's houses' front (look 1)
FACADE = "AJ29SF"                       # the safe deposit's stone front
KERB = "AJ28DKB"
GATE_BARS = "AJ8XG"                     # MAP08's iron gate (the archway's)
DARK = "AJ4G1"                          # MAP04's passage wall: the dark behind the archway's gate
SHUT_DOOR = "AJHDOR"                    # the exchange's door, shut
BRASS_DOOR = "AJ28DBD"                  # the shelter's brass door, LINE 6 over it: a shut face THEN and BEFORE; NOW and AFTER
BRASS = ("AJXA", "AJXAF")              # it is gone (task same-town): MAP22 NOW's recess in brass, Doom's stone at its back
BRASS_AFTER = ("AJ30XA", "AJ30XA")     # AFTER's brass there: AJXA under a name of the town's own, so that after30 ages it
NIGHT = XR.NIGHT                         # a night room (ajarmap.way_home)
TRIM = dict(wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
# BEFORE a frame is the builders' doorway of new timber (ajarmap.RAW_FRAME; PLAN.md, "BEFORE's frames are builders'
# doorways, the pattern plate, the maker's plate", 2026-12-20): frames a, b and c and the reveals before b and c
RAW_TRIM = dict(wall=ajarmap.RAW_TRIM[0], ftex=ajarmap.RAW_TRIM[1], ctex=ajarmap.RAW_TRIM[1])
m.align |= {HOUSES_W, HOUSES_E, STORE, BLIND, BLIND_SLOT, EXCH, EXCH_WIN, FACADE}   # laid by their place (MAP22's)
m.align |= {"AJQF", "AJQB"}             # NOW's fence and brick, cut by the lane's pools (gfx_square.ALIGNED, as MAP29)
# the square's dressing (task square-30): every wall the reference lays by its place, laid so here: NOW's pictures
# (gfx_square.ALIGNED), THEN's look's laid slots (tools/look22.py: the fence QF, the museum MS and MW, the shelter SS,
# the kiosk KS, the depot's brick DB; not the benches' BE, which MAP22 names outright), the houses' fronts and the
# museum's storeys (MAP22's HOUSES)
m.align |= {"AJQFA", "AJQFB", "AJQM", "AJQMA", "AJQMP", "AJQK", "AJQS", "AJ22FQN",
            "AJJ1QF0", "AJJ1MS0", "AJJ1MW0", "AJJ1SS0", "AJJ1KS0", "AJJ1DB1",
            "AJ29QM", "AJ29QMN", "AJ29QMB", "AJ29QMC"}

# (the lane behind the bus: lane_brick the depot's brick on the lane's side under its porch, lane_fascia that porch's
# edge, seat a bench's top and sides, leaf the depot's bus gate's shutter, wicket what shuts the gate from the lane:
# by day the depot's window glazed in it (2026-12-16; a shut room door until then), at night Doom's stone; posters (NOW's x or y of the piece, its wall, its texture): THEN MAP22's
# whole bills by day (map_return_square.POSTERS), NOW what is left of them (MAP22's NOW pieces, as MAP29's NOW lane))
DAY = dict(fence="AJJ1QF0", ground="AJJ1AS", slabs="AJJ1PV", soffit="AJJ1SC", shelter="AJJ1SS0", fascia="AJJ1SF0",
           stone="AJ22GP", bus="E", sky="AJ22SKY", stand=1,          # MAP22's look 1, Working Day
           lane_brick="AJJ1DB1", lane_fascia="AJJ1DF0", seat=("AJJ1BE", "AJJ1BE0"), leaf="AJ22GS", wicket="AJDWK0",
           posters=((1728, "N", "AJJ1P01"), (2432, "N", "AJJ1P02"), (768, "E", "AJJ1P03")), depot="0")
DARKNESS = dict(fence="AJQF", ground="AJQAS", slabs="AJQPV", soffit="AJQSC", shelter="AJQS", fascia="AJQSF",
                stone="AJ22GPN", bus="B", sky="AJ7SKY", stand=4,     # MAP29's NOW square (MAP10's), MAP22's gate NOW
                lane_brick="AJQB", lane_fascia="AJQDF", seat=("AJQBE", "AJQBE"), leaf="AJ22GSN", wicket="TANROCK2",
                posters=((1728, "N", "AJQFA"), (2432, "N", "AJQFA"), (2048, "N", "AJQFB"), (768, "E", "AJQFA"),
                         (960, "W", "AJQFB")), depot="")
LOOKS = {THEN: dict(DAY, light=224, street=224, room=176),
         BEFORE: dict(DAY, light=240, street=240, room=190),
         NOW: dict(DARKNESS, light=150, street=144, room=150, sky=None),     # NOW: the level's own sky too (task
                                                                             # square-30: MAP10's and MAP22's NOW brown)
         AFTER: dict(DARKNESS, light=150, street=150, room=144, sky=None)}   # AFTER: the level's own sky (Doom's SKY1)

# AFTER taken: Doom's, by stretch (the IWAD's textures by name; src/mapinfo.txt precaches them)
DOOM_WALL, DOOM_TOP = "TANROCK2", "RROCK09"             # Doom's stone: the walls across the street, the steps
TAKEN = {
    1: dict(wall="BROWN1", window="BRWINDOW", door="DOOR3", slabs="FLOOR4_8", ground="FLOOR5_2", soffit="CEIL5_1",
            trim="METAL", light=176),
    2: dict(wall="STONE2", window="STONE3", door="DOOR3", slabs="FLAT5_4", ground="FLOOR6_2", soffit="CEIL3_5",
            trim="METAL", bars="MIDBARS3", light=176),
    3: dict(wall="BROWN96", window="BROWN96", door="DOOR3", slabs="FLAT1_1", ground="RROCK09", soffit="CEIL3_5",
            trim="METAL", facade="BSTONE2", fence="BROWNHUG", bars="MIDGRATE", light=176),
}
ROOM_D = {4: dict(wall="STARTAN3", ftex="FLOOR4_8", ctex="CEIL3_5"),
          5: dict(wall="BROWN1", ftex="FLOOR5_1", ctex="CEIL5_1"),
          6: dict(wall="GRAY5", ftex="FLAT5_4", ctex="CEIL3_5")}
ROOM_D_LIGHT = 144
PRECACHE = sorted({v for d in TAKEN.values() for k, v in d.items() if k != "light"}
                  | {v for d in ROOM_D.values() for v in d.values()} | {DOOM_WALL, DOOM_TOP, "FLAT1"})


def taken(n, *, strip=False):
    """Region n's look taken: every name its sectors AFTER show, NOW's, to Doom's (Times.look)."""
    d = TAKEN[n]
    a = LOOKS[AFTER]
    parts = {HOUSES_W: d["wall"], HOUSES_E: d["wall"], STORE: d["wall"], BLIND: d["window"], BLIND_SLOT: d["window"],
             EXCH: d["wall"], EXCH_WIN: d["window"], EXCH_PORCH: d["wall"], SIGN_EX: d["wall"], SHUT_DOOR: d["door"],
             YARD_FRONT: d["wall"], FACADE: d.get("facade", d["wall"]), KERB: d["wall"], DARK: d["wall"],
             a["slabs"]: d["slabs"], a["ground"]: d["ground"], a["soffit"]: d["soffit"], a["stone"]: DOOM_WALL,
             "AJ4A1": d["wall"], "AJ4E1": d["soffit"], "AJ4F1": d["ground"], "AJ30GKN": d["wall"],   # (same-town)
             a["fence"]: d.get("fence", d["wall"]), "AJTRIM": d["trim"], "AJTRIMF": d["slabs"],
             NIGHT["wall"]: d["wall"], NIGHT["ftex"]: d["slabs"], NIGHT["ctex"]: d["soffit"]}
    if "bars" in d:
        parts[GATE_BARS] = d["bars"]
    if strip:
        parts["F_SKY1"] = "FLAT1"       # Doom's wall across the street: its ceiling down, no more sky
    return t.look(parts, when=AFTER)


def stretch(n, *, strip=False):
    """raw= of a sector AFTER of stretch n (leak.zs): its region, its look and light taken."""
    return leak(n, taken(n, strip=strip), TAKEN[n]["light"])


TAKEN_LOOK = {n: taken(n) for n in TAKEN}

# --- the places (NOW's coordinates) -----------------------------------------------------------------------------------
SKY_LOW, SKY_TOP = ajarmap.BUS_H, 512   # the square's sky (nothing taller than the bus), the street's
SQ = (1664, 64, 2400, 656)              # the square R0
SQ_SPLIT = 2208                         # its two halves (the sky transfer's line between them), between the benches
PIER = (1904, 2000)                     # the stone pier of frame a, 16 into the square
FRAME_A_AT = ((1920, 80), (1984, 80))   # frame a's mouth (out (0, -1))
GATE = (2224, 2352)                     # the gateway's passage, y 48..64
GATE_PIERS = ((2208, 2224), (2352, 2400))   # the east pier runs on to the east front (x 2400): a slab 32 wide beside it was a slot
GATE_Y, GATE_BACK = 64, 48              # the fence's line, the piers' backs (the forecourt's side)
PIER_TOP = SKY_LOW                      # the piers: stone bodies the fence's height, under the open sky
FALLEN_PANEL = (2120, 0, 2216, 24)      # NOW: the fence panel torn down, in the forecourt beside the gate
SHELTER = (2400, 496, 2688, 656)
SHELTER_TOP = 128
BRASS_AT = (2464, 2528)                 # the brass door on the shelter's south wall
BOARD_AT = 648                          # the route board on the shelter's east wall: its eight lamps from y 648 down
                                        # to 520 (MAP22's (512, -56): the place's)
LINES_LIT = {NOW: (3, 4), THEN: (4, 5), BEFORE: (5,), AFTER: (3,)}      # its lines that run: the bus's doors (BUS)
STOP_POST = (2384, 472)
BUS_X, BUS_Y = 1776, 704                # the bus's south face: its west end
# the pockets past the bus's ends and the lane behind it, at every time, as the other maps have them (MAP22's square:
# its x -640..640 is x 1536..2816 here, its y 192 is y 896), walked (task map30-square2, 2026-12-12: the bus a true
# block, ajarmap.bus(block=), bus_body(), so that the houses round the square and the lane stand whole over it; until
# then MAP29's narrower pockets and the lane fenced off, since the sky over a void bus cut whatever stood behind it)
POCKETS = ((1536, 656, 1776, 896), (2576, 656, 2816, 896))      # 240 wide (MAP22's; the bus's north strip y 848..896)
LANE = (1536, 896, 2816, 1152)          # 256 deep, end to end, walked
LANE_LAMPS = ((1560, 1128), (2792, 1128))       # at the ends of its north wall (MAP22's, at every time; lit NOW)
LANE_PORCH = (2592, 1088, 2688, 1152)   # the low brick piece under the depot's porch, its fascia on three sides
DGATE = (2304, 2432)                    # the depot's bus gate in the north wall: its leaf down (MAP22's DGATE)
WICKET = (2608, 2672)                   # the gate from the lane (MAP28's wicket) under the porch: shut
WICKET_FLOOR, WICKET_TOP = 48, 144      # its passage's floor and top (MAP22's, a step of 48 up from the lane)
WICKET_H = {"AJDWK0": 96, "TANROCK2": 128}     # what shuts it: its picture's height (laid from its foot)
# the lane's two benches facing the bus, their backs to the depot: the place's (square22.BENCHES[2:], bench_parts:
# seat 16, armrests 24, back 32), x 1984 and 2240, 128 long, y 1008..1040
LANE_BENCHES = [((x1 + 2176, y1 + 704, x2 + 2176, y2 + 704), back) for (x1, y1, x2, y2), back in square22.BENCHES[2:]]
POOLS = ((112, 25), (80, 50), (48, 80))  # MAP10's pools of lamplight (map_return_square.POOLS): half-width, + light
BUS = {1: (NOW, AFTER), 2: (NOW, THEN), 3: (THEN, BEFORE)}   # doorway n: its frame end's time, its far end's
BUS_SLOT = {1: 2, 2: 3, 3: 4}           # ... its door's slot in the south face (ajarmap.bus)
assert all(LINES_LIT[w] == tuple(sorted(BUS_SLOT[n] + 1 for n in BUS if w in BUS[n])) for w in LINES_LIT)
BUS_DOOR_X = {n: BUS_X + 48 + 128 * k for n, k in BUS_SLOT.items()}     # 2080, 2208, 2336
# the plate over each door, where it goes (tools/gfx_asyouwere.py, AJ30P<livery><k>): 1 FORTY YEARS ON, 2 FORTY YEARS
# BACK, 3 TEN YEARS BACK, 4 TEN YEARS ON
PLATE = {(1, NOW): 1, (1, AFTER): 2, (2, NOW): 2, (2, THEN): 1, (3, THEN): 3, (3, BEFORE): 4}

WF, EF = 2048, 2400                     # the west and east fronts
CW = (2128, 2320)                       # the carriageway
PAVE = 8
FORE = (2048, -256, 2400, GATE_BACK)    # the forecourt (and on to the fence: gate())
STREET_N, STREET_S = -256, -2944
# the High Street's lamps at every time but AFTER, NOW lit with their pools (task map30-then29, 2026-12-16: at MAP29's
# places, map_secondfix.STREET_LAMPS between the forecourt and the street's south end: until then the east side's at
# y -1200, -1440 and -2000; -1760 is MAP29's since one dropping out of X3's way out stood on its lamp at -1600; AFTER's
# torches, after30.STREET_LAMPS, stay where they were)
STREET_LAMPS = ((2072, -420), (2072, -880), (2072, -1360), (2072, -1840), (2072, -2320), (2072, -2800),
                (2376, -640), (2376, -1120), (2376, -1760), (2376, -2080), (2376, -2462),
                (2072, -2920), (2456, -2920))   # (MAP29's last two, by the street's old end: their pools reach on
                                                # south, laid by the town module NOW: stand_in)
STRETCH = {1: (-1120, -256), 2: (-1776, -1136), 3: (-2944, -1792)}     # each stretch's street, y
WALL = {2: (-1136, -1120), 3: (-1792, -1776)}                          # the strips across the street, y
R1_TAG, R2_TAG, R3_TAG = 3041, 3042, 3043
TAG = {1: R1_TAG, 2: R2_TAG, 3: R3_TAG}
SD_FRONT, SD_N = 2480, -2048            # the safe deposit's front, the north end of its wider pavement
REVEAL = 4
# frame b: in the picture house's auditorium, the south wall's lowest tier (floor 0), its mouth facing north onto the
# side aisle (64 wide, y -3568..-3504); frame c: in the market hall's east wall (x 3216) under the clock, facing west
# onto the aisle by the clock (112 wide). Each a reveal of the room (REVEAL deep), the frame at its back, void behind
FRAME_B_WALL = ((1184, -3568), (1248, -3568))
FRAME_C_WALL = ((3216, -3456), (3216, -3392))
DOOR_B_AT, DOOR_C_AT = (1216, -3536), (3184, -3424)       # where YELLOW and PINK hang at the start (THEN, BEFORE)
FRAMES = {105: (*FRAME_A_AT, (0, -1), 0),
          106: ((1184, -3572), (1248, -3572), (0, -1), 0),
          107: ((3220, -3456), (3220, -3392), (1, 0), 8)}
FRAME_REVEALS, FRAME_RECESSES = {}, {}
HOARDING = (2032, -2304, 2048, -1792)
HALL = XR.HALL
PORCH = (2400, -912, 2432, -784)
PORCH_DOOR = (-880, -816)
ARCH = (2400, -1280, 2448, -1184)
# The ways by the hour THEN (task map30-street): of MAP29's ways that speak when used while the hour keeps them shut
# (map29.zs Map29.UseHours, its voices tid 2995), at THEN's hour MAP30 has the Palace's doors (open: past two), the
# market's gateways (open: past eight) and the archway's iron gate (shut by day): the gate alone speaks, MAP29's
# YARD_WORDS' first line ("The yard is locked by day."; its second, the stair to the roofs, is MAP29's puzzle's). The
# hours' boards are not used, in MAP29 or here: they are read. map30.zs Map30Voice.
VOICE_T, VOICE_TID = 20712, 3440
BRASS_VOICE_TID = 3441                  # the shelter's brass door THEN (then.zs AjarThenLocked)
ARCH_BEYOND = (2448, -1280, 2496, -1184)
# THEN, NOW and AFTER (all but BEFORE, whose builders' yard is walked) the archway is MAP29's (task same-town, 2026-12-28;
# map_secondfix.ARCH, ARCH_COVER): covered to ARCH_COVER in MAP04's gate passage (PASSAGE4: its walls, setts and vault,
# floor 0, 160 high), then its alley under the street's sky between the yard's houses' fronts. MAP29's alley runs on to
# x 2848 and the yard; here it ends ALLEY_END, 16 before the chain from X3 to X2 (x 2784)
ARCH_COVER, ALLEY_END = 2528, 2768
PASSAGE4 = dict(wall="AJ4A1", ftex="AJ4F1", ctex="AJ4E1")      # map_hinges4.PASSAGE's, look 1
STORE_RUN = (-1264, -256)
# (task map30-then29: MAP29's windows, map_secondfix.front's, where its wall is MAP30's: one at -1088 stopped short,
# -832 down)
# The dock's doorway (task same-town, 2026-12-28; until then a show window of MAP30's own at -704): where MAP29 has it,
# the same opening, shut by its gate (gfx_sametown AJ30GK: MAP29's leaves, open there at 23.50 and 11.45; its board,
# V4.HOURS_BOARDS, says SHUT 1 P.M. TO 6 P.M.), a body with nothing behind it; at every time the store's front has it,
# NOW and AFTER the gate forty years on (AJ30GKN; AFTER aged further, after30 KIND_TOWN)
DOCK_DOOR, DOCK_REVEAL, GATE_THICK, DOCK_TOP = (-688, -560), 4, 8, 192      # map_secondfix's
DOCK_GATE = {0: "AJ30GKN", 1: "AJ30GK"}     # by day (THEN, BEFORE) or not
STORE_WINDOWS = ((-1216, BLIND), (-1088, BLIND_SLOT), (-960, BLIND), (-832, BLIND), (-448, BLIND_SLOT),
                 (-320, BLIND))
EXCH_RUN = (-1104, -656)
EXCH_WINDOWS = ((-1088, EXCH_WIN), (-768, EXCH_WIN))
YARD_RUN = (-1472, -1104)

R1, R2, R3 = range(1, 4)               # the regions AFTER (leak.zs); the rooms' (4, 5, 6): tools/backrooms.py
X1, X2, X3 = XR.X1, XR.X2, XR.X3
FRAME_A, FRAME_B, FRAME_C = 105, 106, 107
HOME1, HOME2, HOME3 = XR.HOME[X1], XR.HOME[X2], XR.HOME[X3]
TAKES = {FRAME_A: R1, FRAME_B: R2, FRAME_C: R3}
# the three rooms, their ways out and the chain: one description with MAP29's (tools/backrooms.py)
ROOM, ALONG, FLOOR, COLOUR, HOME = XR.ROOM, XR.ALONG, XR.FLOOR, XR.COLOUR, XR.HOME
X1_OUT, X2_OUT, X3_OUT, CHAIN = XR.X1_OUT, XR.X2_OUT, XR.X3_OUT, XR.CHAIN
OPEN_GROUND = (2400, -1712, 2592, -1520)    # BEFORE: eight steps up from the pavement to X3
SD_STEPS = (-2432, -2176)               # AFTER: the steps up the safe deposit's pavement (y), to 160
LANDING = (-2176, -2112)                # ... and the breach's passage, the gallery's west bay (MAP01's y 704..768)
END_FLOOR = 160
# the breach's mouth (x 2480..2512) and the gallery's passage (x 2608..2672) are tools/places30.py's, with the two joints
OLD_HALL = (2688, -2880)                # AFTER: MAP01's (0, 0) of the old hall (NOW's coordinates)
OLD, WATCH, NIGHT_AT = (6000, -8000), (8000, -8000), (10000, -10400)     # AFTER (the map's coordinates): LOOP's places
SLAMS = ((2288, 56), (2224, -1128), (2224, -1784))      # AFTER: the gateway's passage, R2's strip, R3's strip
LIMBO = (5000, -1000, 5512, -488)       # AFTER
START = (2496, 536, 180)                # AFTER, at the shelter's brass door, facing the square
NOW_SKY_TAG, DAY_SKY_TAG = 3050, 3051


def region_of(first, n, when=AFTER, look=None):
    """The sectors made since `first` in the copy `when` are of region n (a frame's or a far side's recess and stub,
    a reveal); `look`: their look taken too."""
    lo, hi = t.by[when].dy - OFF // 2, t.by[when].dy + OFF // 2
    for s, poly in zip(m.sectors[first:], m.polys[first:]):
        if all(lo < p[1] < hi for p in poly):
            s["raw"] = dict(s["raw"], user_leak=n, **({"user_look": look} if look else {}))


def run(cp, x, y1, y2, tex, pieces=()):
    """A run of a front at x from y1 to y2 in `tex`; `pieces`: (y, y_end, texture or None) laid in theirs (None: an
    opening, left as it is). Every piece is cut at its ends (map_secondfix.front)."""
    cur = y1
    for a, b, w in sorted(pieces):
        assert cur <= a and b <= y2, (x, y1, y2, a, b)
        if cur < a:
            cp.cut((x, cur), (x, a))
            cp.line((x, cur), (x, a), mid=tex)
        if w:
            cp.cut((x, a), (x, b))
            cp.line((x, a), (x, b), mid=w)
        cur = b
    if cur < y2:
        cp.cut((x, cur), (x, y2))
        cp.line((x, cur), (x, y2), mid=tex)


def over(cp, a, b, tex, lower=None):
    """The front `tex` carries on over the opening a-b (top-pegged from the sky's edge), and under it (`lower`)."""
    cp.line(a, b, upper=tex, dontpegtop=True, **(dict(lower=lower, dontpegbottom=True) if lower else {}))


# =================================================================================================================
# THE SQUARE (R0, never Doom's)
# =================================================================================================================
# the square's dressing at each time (task square-30, 2026-12-13; PLAN.md, "The square with the bus is one place"): the
# reference's (MAP22's square THEN, tools/map_dayreturn.py; NOW square22's table) in MAP22's NOW coordinates + (2176,
# 704). By day (THEN, BEFORE) MAP22's look 1, Working Day, by name; NOW and AFTER the table's NOW pictures (AFTER's own
# names put on by after30, KIND_SQUARE)
SQ_DAY = dict(kiosk="AJJ1KS0", kiosk_edge="AJJ1KF0", paper="AJJ1P07", museum="AJJ1MS0", museum_win="AJJ1MW0",
              porch_wall="AJJ1MS0", porch_edge="AJJ1MF0", notice="AJJ1P00", aid="AJJ1FQ0", aid_handle="AJJ1HQ0",
              shutter="AJ22FS", storeys="AJ29QM", porch_rows=16)
SQ_NIGHT = dict(kiosk="AJQK", kiosk_edge="AJQKF", paper="AJQK", museum="AJQM", museum_win="AJQMA",
                porch_wall="AJQMP", porch_edge="AJQMF", notice="AJQFA", aid="AJ22FQN", aid_handle="AJ22HQN",
                shutter="AJ22FSN", storeys="AJ29QM?", porch_rows=0)
SQ_DRESS = {THEN: SQ_DAY, BEFORE: SQ_DAY, NOW: SQ_NIGHT, AFTER: SQ_NIGHT}
KIOSK_CANOPY = ((1728, 64, PIER[0], 80), (1728, 80, 1920, 128))    # MAP22's (-448, -640, -256, -576), round the pier's
                                                                    # west end (x 1904..1920, y 64..80: frame a's)
KIOSK_PAPER = (1792, 1856)              # the kiosk's front on the fence's line: its steel x 1728..1792, its paper, its
KIOSK_WINDOW = (1856, PIER[0])          # window (MAP22's x -320..-256: here 48 wide, the pier standing in its east 16)
KIOSK_SILL, KIOSK_TOP = 32, 96          # the window's bars' sill and top (map_dayreturn.bars)
# The kiosk's secret (task map30-secrets, 2026-12-19; PLAN.md, "MAP30: the secrets, as designed"): MAP22's NOW. Its room
# behind the front MAP22's (x -464..-240, y -848..-656) less its east 32 (frame a's stub x 1920..1984 stands there):
# KIOSK_ROOM the piece at the door, KIOSK_SECRET the rest (the secret, the soul sphere, the bell in its south wall).
# The roll shutter behind the window's bars a long cause THEN (MAP22's): 0 down, 1 up; its sectors tagged THEN and NOW
# (BEFORE and AFTER down for good, untagged); its handle THEN on the kiosk's own front between the door and the window,
# the paper's piece (MAP22's, the 64 east of the window, is frame a's pier here; the paper stays BEFORE and AFTER), the
# canopy's floor clear before it, dead NOW. (Until the coordinator's look, 2026-12-19, on the fence west of the kiosk:
# behind the square's lamp, used at a slant.) NOW, the shutter left up, the bell is shot through the bars and unbolts the
# steel door (MAP22's bolted door, x 1728..1792); THEN the same room bare behind the window, its door a plain wall
KIOSK_ROOM = (1712, -16, PIER[0], 48)
KIOSK_SECRET = (1712, -144, PIER[0], -16)
KIOSK_DOOR = ((1728, 64), (1792, 64))
KIOSK_BELL = ((1840, -144), (PIER[0], -144))       # MAP22's x -320..-256 on the back wall, 16 west (the room is 32 less)
KIOSK_HANDLE = ((KIOSK_PAPER[0], 64), (KIOSK_PAPER[1], 64))       # x 1792..1856
KIOSK_DOOR_TAG, KIOSK_TAG, KIOSK_CAUSE, KIOSK_BOLT = 3401, 3402, 3403, 3404   # the door's leaf; the shutter's sectors
                                                                    # (THEN, NOW); its cause (tid); the leaf's line id
KIOSK_UP = {THEN: KIOSK_TOP, NOW: KIOSK_TOP - 8}   # the shutter's edge, up (NOW rusted, 8 under the window's top)
KIOSK_LOOK = {NOW: dict(light=170, color=ajarmap.ROSE, wall="AJSAFE"),    # MAP22's room NOW, and THEN (by day but
              THEN: dict(light=160, wall="AJJ1SS0")}                     # dim, the look's steel)
NOTICE = (PIER[1], WF)                  # MAP22's notice x -192..-128 on the fence: here east of the pier (48 of it)
MUSEUM_X = SQ[0]                        # the museum's side of the square (x 1664: MAP22's x -512)
MUSEUM_PORCH = (1664, 272, 1728, 400)   # MAP22's (-512, -432, -448, -304), roofed at 128
MUSEUM_DOOR = (304, 368)                # its door, shut (MAP22's -400..-336)
MUSEUM_WINDOWS = (128, 448)             # the museum's side's two windows (MAP22's PIECES -576 and -256)
MUSEUM_FENCE = 576                      # from here north the fence (MAP22's -128)
AID = (EF, 320, 384, 448)               # the stop's first-aid post on the square's east side: its handle y 320..384, its
AID_SILL, AID_TOP = 40, 120             # hatch y 384..448 (MAP22's x 224, y -384..-256), the niche's sill and top
SHELTER_ROOF = ((2432, 496, 2688, 560), (2624, 496, 2688, 656))    # the shelter's roof, an L (MAP22's (256, -208, 512,
                                                                    # -144) and (448, -208, 512, -48)), the rest open
SQUARE_BENCHES = [((x1 + 2176, y1 + 704, x2 + 2176, y2 + 704), back) for (x1, y1, x2, y2), back in square22.BENCHES[:2]]
SQUARE_LAMPS = ((1696, 528), (1696, 96), (2368, 96), (2368, 624), (2656, 624))  # MAP22's (-480, -176), (-480, -608),
                                                                    # (192, -608), (192, -80) (80 before door 3 THEN and
                                                                    # BEFORE: 64 clear between it and the bus), (480, -80)
LANE_LAMPS_MORE = ((1920, 1128), (2464, 1128))  # the two more on the lane's north side (square22.LAMPS: MAP28's, MAP29's)
TUBS = ((1700, 248), (1700, 424), (2176, 320), (2176, 1024))       # THEN and BEFORE (square22.THINGS: gone NOW)
BINS = ((1960, 320), (2256, 320), (1960, 1024), (2392, 1024))
# (FORE_BENCH ((2232, -176, 2344, -144), "S"), the forecourt's bench facing the gate: gone at every time, 2026-12-16)
FORE_LAMPS = ((2072, -200), (2204, -152))       # the forecourt's (MAP22's HS_LAMPS (-104, -904), (28, -856)), not AFTER
STREET_CLOCK = (2336, 16)               # the street clock on its post by the gate (MAP22's (160, -688)), not AFTER
FIRST_AID_FRONT = ((WF, -144), (WF, -80))   # THEN and BEFORE MAP29's first-aid post on the forecourt's west front: a
FIRST_AID_KITS = (-124, -100)           # niche 32 deep, its mouth AID_SILL..AID_TOP (40..120), two medikits in it, its
                                        # shutter up (MAP29's by day); until task map30-street the post's picture only
FENCE_KNOCKED = ((2112, GATE_Y), (2176, GATE_Y))    # NOW and AFTER a panel of the fence with a corner knocked out


def bench_faces(cp, box, back):
    """A bench of the place (a body of square22.bench_parts in box, NOW's coordinates) dressed at cp's time by
    square22.lay_bench, each face its own picture: THEN and BEFORE THEN's, NOW and AFTER NOW's (AFTER's then aged by
    after30's pass, KIND_BENCH)."""
    square22.lay_bench(m, (*cp.P(box[:2]), *cp.P(box[2:])), back, now=cp.when in (NOW, AFTER))


def square(cp):
    L, w = LOOKS[cp.when], cp.when
    D = SQ_DRESS[w]
    ground = dict(floor=0, ftex=L["ground"], wall=L["fence"], light=L["light"], ceil=SKY_LOW, ctex="F_SKY1")
    x1, y1, x2, y2 = SQ
    # the ground, the kiosk's canopy, the museum's porch, the two benches as bodies (square22.bench_parts)
    top, side = L["seat"]
    feats = [(r, dict(ftex=top, side=side, floor=f)) for box, back in SQUARE_BENCHES
             for r, f in square22.bench_parts(box, back)]
    canopy = dict(ceil=128, ctex=L["soffit"], wall=D["kiosk"])
    feats += [(r, canopy) for r in KIOSK_CANOPY]
    feats += [(MUSEUM_PORCH, dict(ceil=128, ctex="AJBOARD", wall=D["porch_wall"]))]
    for box in ((x1, 80, SQ_SPLIT, y2), (SQ_SPLIT, 80, x2, y2), (x1, y1, PIER[0], 80), (PIER[1], y1, x2, 80)):
        ajarmap.shaped(cp, box, feats, **ground)
    for box, back in SQUARE_BENCHES:                        # each face its own picture (the place's bench), however
        bench_faces(cp, box, back)                          # the ground before it is cut (NOW the lamps' pools)
    if L["sky"]:                        # the sky transfer: on the line between the two halves (never drawn)
        cp.cut((SQ_SPLIT, 300), (SQ_SPLIT, 364))
        cp.line((SQ_SPLIT, 300), (SQ_SPLIT, 364), special=190, args=(DAY_SKY_TAG, 255), upper=L["sky"])
    # the pier of frame a: stone, 144 high, 16 into the square
    stone = L["stone"]
    (ma, mb) = FRAME_A_AT
    for a, b in (((PIER[0], y1), (PIER[0], 80)), ((PIER[0], 80), ma), (mb, (PIER[1], 80)), ((PIER[1], 80), (PIER[1], y1))):
        cp.line(a, b, mid=stone)
    over(cp, ma, mb, stone)
    gate(cp)
    kiosk(cp, D)
    museum(cp, D)
    first_aid(cp, D)
    # the shelter: its roof at 128 an L, the rest open (MAP22's), the brass door shut, the route board
    sh = dict(floor=0, ftex=L["slabs"], wall=L["fence"], light=L["light"] + 10, ceil=SKY_LOW, ctex="F_SKY1")
    roof = dict(ceil=SHELTER_TOP, ctex=L["soffit"], wall=L["shelter"])
    ajarmap.shaped(cp, SHELTER, [(r, roof) for r in SHELTER_ROOF], **sh)
    for a, b in (((2432, 560), (2624, 560)), ((2432, 496), (2432, 560)), ((2624, 560), (2624, 656)),
                 ((2624, 656), (2688, 656))):
        cp.line(a, b, upper=L["fascia"], exact=True)
    sy1 = SHELTER[1]
    cp.cut((BRASS_AT[0], sy1), (BRASS_AT[1], sy1))
    if w in (THEN, BEFORE):
        cp.room((BRASS_AT[0], sy1 - 8, BRASS_AT[1], sy1), floor=0, ceil=0, light=L["light"], **TRIM)     # (MAP29's: a leaf)
        # (THEN USE at it says what MAP22's says the same day to who has neither key 3 nor 4: no such key here)
        says = dict(special=130, args=(BRASS_VOICE_TID,), playeruse=True, repeatspecial=True) if w == THEN else {}
        cp.line((BRASS_AT[0], sy1), (BRASS_AT[1], sy1), upper=BRASS_DOOR, exact=True, **says)
        if says:
            cp.thing(sum(BRASS_AT) // 2, sy1 + 32, ajarthen.LOCKED_T, id=BRASS_VOICE_TID, args=(ajarmap.LOCK["34"],))
    else:                               # (map_dayreturn.stone(): 16 deep, 96 high, the brass on up to the roof)
        wall, flat = BRASS_AFTER if w == AFTER else BRASS
        cp.room((BRASS_AT[0], sy1 - 16, BRASS_AT[1], sy1), floor=0, ceil=ajarmap.DOOR_H, light=L["light"], wall=wall,
                ftex=flat, ctex=flat)
        cp.line((BRASS_AT[0], sy1 - 16), (BRASS_AT[1], sy1 - 16), mid=SHUT_STONE, dontpegbottom=True)
    for i in range(8):                  # the route board, as the other maps': a lamp for each door of the bus, no line driven
        p, q = (SHELTER[2], BOARD_AT - 16 * i), (SHELTER[2], BOARD_AT - 16 * (i + 1))
        cp.cut(p, q)
        cp.line(p, q, mid=f"AJR{i + 1}{7 if i + 1 in LINES_LIT[w] else 0}", exact=True)
    cp.thing(*STOP_POST, 20222, angle=0, args=(L["stand"],))
    if w != AFTER:                      # the lamps (AFTER: after30's torches where they stood)
        for p in SQUARE_LAMPS:
            cp.thing(*p, 2028)
    if w in (THEN, BEFORE):             # what stands about the square by day (square22.THINGS: gone NOW)
        for p in TUBS:
            cp.thing(*p, 20220, args=(1,))
        for p in BINS:
            cp.thing(*p, 20221, args=(1,))
    lane(cp, ground)


def kiosk(cp, D):
    """The kiosk under the south house (MAP22's, map_dayreturn): its front on the fence's line under its canopy, its
    paper, its window's bars, its roll shutter behind them, the canopy's edge (PRESS) on its three open sides. NOW and
    THEN its room behind (KIOSK_ROOM: the secret NOW), BEFORE and AFTER nothing behind the shutter, down for good."""
    y = SQ[1]
    w = cp.when
    if w in (NOW, THEN):
        look = dict(ceil=112, ftex="AJFLOOR", ctex="AJCEIL", **KIOSK_LOOK[w])
        cp.room(KIOSK_ROOM, **look)
        cp.room(KIOSK_SECRET, **look, special=1024 if w == NOW else 0)
    if w == NOW:
        ajarmap.bolted(cp, *KIOSK_DOOR, (0, -1), 0, KIOSK_DOOR_TAG, line_id=KIOSK_BOLT)
        ajarmap.unbolt(cp, (KIOSK_ROOM[0], KIOSK_ROOM[1]), (KIOSK_ROOM[2], KIOSK_ROOM[1]), KIOSK_DOOR_TAG)
        cp.cut(*KIOSK_BELL)
        cp.line(*KIOSK_BELL, special=11, args=(KIOSK_DOOR_TAG, 32), impact=True, mid="AJTARG", exact=True)
        cp.thing(1824, -80, 2013)                   # the soul sphere (MAP22's, at (-352, -784))
    elif w == AFTER:                                # its steel door rusted shut (gfx_look25_after: AJBOLT's AFTER)
        cp.cut(*KIOSK_DOOR)
        cp.line(*KIOSK_DOOR, mid="AJ0BOLT", exact=True)
    p1, p2 = KIOSK_PAPER
    cp.cut((p1, y), (p2, y))
    cp.line((p1, y), (p2, y), mid=D["paper"])
    k1, k2 = KIOSK_WINDOW
    cp.cut((k1, y), (k2, y))
    cp.sector([(k1, y), (k2, y), (k2, y - 8), (k1, y - 8)], floor=KIOSK_SILL, ceil=KIOSK_TOP, light=170, wall="AJTRIM",
              ftex="AJTRIMF", ctex="AJTRIMF")
    cp.line((k1, y), (k2 + 16, y), mid="AJWIN", midboth=True, blocking=True, upper=D["kiosk"], lower=D["kiosk"],
            dontpegtop=True, dontpegbottom=True, exact="lower")  # (laid as MAP22's 64: its east 16 behind the pier)
    moves = dict(id=KIOSK_TAG, raw=heights(ceils=(KIOSK_SILL, KIOSK_UP[w])), side=KIOSK_LOOK[w]["wall"]) \
        if w in (NOW, THEN) else {}
    cp.sector([(k1, y - 8), (k2, y - 8), (k2, y - 16), (k1, y - 16)], floor=KIOSK_SILL, ceil=KIOSK_SILL, light=170,
              wall=D["shutter"], ftex="AJTRIMF", ctex="AJTRIMF", **moves)
    for x in KIOSK_WINDOW:                  # the shutter's channels
        cp.line((x, y - 16), (x, y - 8), mid="AJTRIM")
    edge = D["kiosk_edge"]
    for a, b in (((1728, 64), (1728, 128)), ((1728, 128), (1920, 128)), ((1920, 64), (1920, 128))):
        cp.line(a, b, upper=edge, exact=True)    # (the east edge laid as MAP22's 64: its south 16 behind the pier)
    n1, n2 = NOTICE                         # the notice on the fence east of the pier (its west 16 behind the pier)
    cp.cut((n1, y), (n2, y))
    cp.line((n1 - 16, y), (n2, y), mid=D["notice"], exact=True)


def museum(cp, D):
    """The museum's side of the square (MAP22's west side): its stone and its two windows to the fence's height, the
    porch roofed at 128 before its door, shut (the door's face over a closed leaf), the porch's edge (MUSEUM) on its
    three open sides; its upper storeys are its house's front (HOUSES: "museum")."""
    x = MUSEUM_X
    run(cp, x, SQ[1], MUSEUM_PORCH[1], D["museum"], [(y, y + 64, D["museum_win"]) for y in MUSEUM_WINDOWS
                                                      if y + 64 <= MUSEUM_PORCH[1]])
    run(cp, x, MUSEUM_PORCH[3], MUSEUM_FENCE, D["museum"], [(y, y + 64, D["museum_win"]) for y in MUSEUM_WINDOWS
                                                             if y >= MUSEUM_PORCH[3]])
    rows = {"offsety_mid": float(D["porch_rows"])} if D["porch_rows"] else None    # (look22: MS's rows from 144)
    d1, d2 = MUSEUM_DOOR
    for a, b in ((MUSEUM_PORCH[1], d1), (d2, MUSEUM_PORCH[3])):
        cp.cut((x, a), (x, b))
        cp.line((x, a), (x, b), mid=D["porch_wall"], sideuser=rows)
    cp.cut((x, d1), (x, d2))
    cp.sector([(x - 16, d1), (x - 16, d2), (x, d2), (x, d1)], floor=0, ceil=0, light=LOOKS[cp.when]["light"],
              wall="AJQMD1", ftex="AJTRIMF", ctex="AJTRIMF")
    px1, py1, px2, py2 = MUSEUM_PORCH
    for a, b in (((px1, py1), (px2, py1)), ((px2, py1), (px2, py2)), ((px2, py2), (px1, py2))):
        cp.line(a, b, upper=D["porch_edge"], exact=True)


def first_aid(cp, D):
    """The stop's first-aid post on the square's east side (MAP22's, x 224 there): its handle, its hatch, a niche with
    a sill (FIRST AID over it). By day its roll shutter down to the sill; NOW and AFTER as MAP22 NOW finds it
    (square22.fixtures_now): the shutter rusted away to a stub, the niche empty."""
    x, h1, h2, h3 = AID
    L = LOOKS[cp.when]
    cp.cut((x, h1), (x, h2))
    cp.line((x, h1), (x, h2), mid=D["aid_handle"], exact=True)
    cp.cut((x, h2), (x, h3))
    nook = dict(floor=AID_SILL, light=L["light"] - 16, ftex="AJTRIMF", ctex="AJTRIMF")
    down = cp.when in (THEN, BEFORE)
    cp.sector(rect(x, h2, x + 4, h3), ceil=AID_TOP, wall="AJTRIM", **nook)
    cp.sector(rect(x + 4, h2, x + 12, h3), ceil=AID_SILL if down else AID_TOP - 8, wall=D["shutter"], **nook)
    if not down:
        cp.sector(rect(x + 12, h2, x + 32, h3), ceil=AID_TOP, wall="AJTRIM", **nook)
    for y in (h2, h3):
        cp.line((x + 4, y), (x + 12, y), mid="AJTRIM")
    cp.line((x, h2), (x, h3), upper=D["aid"], lower=L["fence"], dontpegtop=True, dontpegbottom=True)


def gate(cp):
    """The square's south side between the street's two fronts (task map30-square2, 2026-12-12; Vadim at the gateway:
    "Shouldn't it be street here (even if gate is closed)?", "it shouldn't be house above the street. It's properly
    done in map29"): no house over it. The forecourt and the High Street stand open to the sky (512) up to the square,
    as MAP29's square has it (map_secondfix.street, THE SKY OVER THE SQUARE): the forecourt runs on to the fence's line
    (y 64) and across it at y 64 stands MAP29's fence, the time's panels, a body as deep and as high as the
    piers (GATE_BACK..GATE_Y), from the west corner to the gateway (the east pier runs on to the east front: a slab 32 wide
    between them was a slot, mapcheck). The houses over the square end at the street's fronts, each
    with MAP29's 8-wide return carrying its front (houses(): the south-west house's foot ends at x 2048, the east
    house's begins at x 2392), so that the street's flank, the return and the house over the square are one corner.
    The gateway keeps its place: two stone piers, each a body with a top (a sector with its floor at the fence's
    height, the stone its sides, under the sky at 512: never a void, never a ceiling under the open sky, which would
    both stand as a tower to the sky), the passage between them open to the sky, no lintel. AFTER while R1 is taken
    Doom's stone stands in the passage to the piers' height: its floor up (R1_TAG), its sides Doom's stone, its top
    Doom's; it waits while anybody stands in it (user_hold: then.zs, a held floor does not come up under him)."""
    L, w = LOOKS[cp.when], cp.when
    after = w == AFTER
    r1 = dict(raw=stretch(R1)) if after else {}
    stone = L["stone"]
    sky = dict(ceil=SKY_TOP, ctex="F_SKY1", light=L["street"])
    (p1, p2), (q1, q2) = GATE_PIERS
    fore = dict(sky, floor=0, ftex=L["slabs"], **r1)
    # (a body since 2026-12-16, the piers' depth and height: until then a middle texture across the line at GATE_Y, which
    # stopped him and the monsters and let sight, shots and fireballs through: Vadim, "monsters can shoot me through the
    # fence")
    cp.room((WF, GATE_BACK, p1, GATE_Y), **dict(fore, floor=PIER_TOP, ftex="AJTRIMF", wall=HOUSES_W, side=L["fence"]))
    assert q2 == EF                         # no slab east of the east pier (mapcheck: 32 wide between it and the front)
    pier = dict(sky, floor=PIER_TOP, ftex="AJTRIMF", wall=stone, side=stone, **r1)
    cp.room((p1, GATE_BACK, p2, GATE_Y), **pier)
    cp.room((q1, GATE_BACK, q2, GATE_Y), **pier)
    passage = dict(fore)
    if after:                               # R1's wall: Doom's stone up in the passage while R1 is taken
        passage.update(id=R1_TAG, wall=DOOM_WALL, side=DOOM_WALL,
                       raw=dict(stretch(R1), **heights(floors=(0, PIER_TOP), hold=True, raised=DOOM_TOP)))
    cp.room((GATE[0], GATE_BACK, GATE[1], GATE_Y), **passage)
    # MAP29's fence: from the west corner to the gateway's pier (the east pier stands against the east front)
    fence = dict(lower=L["fence"], blocking=True, exact="lower")
    cp.cut((WF, GATE_Y), (p1, GATE_Y))
    cp.line((WF, GATE_Y), (p1, GATE_Y), **fence,
            **(dict(sideuser={"offsetx_bottom": 0.0}) if L["fence"] == DAY["fence"] else {}))   # (look22's: from its ends)
    if w in (NOW, AFTER):                   # NOW a panel of it with a corner knocked out (square22.PIECES), each piece
        (k1, _), (k2, _) = FENCE_KNOCKED     # laid by its place on both its faces as MAP22's (a line of its own)
        for a, b, tex in ((WF, k1, L["fence"]), (k1, k2, "AJQFB"), (k2, p1, L["fence"])):
            cp.cut((a, GATE_Y), (b, GATE_Y))
            cp.line((a, GATE_Y), (b, GATE_Y), **dict(fence, lower=tex))
    # the piers' faces on the square's side, blocking, as MAP22's (square22.gateway): the east one's in two pieces, each
    # one picture whatever of the square's grid (the bench's end) crosses it
    cp.cut((q1 + 16, GATE_Y))
    for a, b in ((p1, p2), (q1, q1 + 16), (q1 + 16, q2)):
        cp.cut((a, GATE_Y), (b, GATE_Y))
        cp.line((a, GATE_Y), (b, GATE_Y), lower=stone, blocking=True, exact="lower")
    # the forecourt as MAP29's street has it, what of it is seen from the square (MAP22's, task square-30): the lamps by
    # the gate and the street clock on its post (not AFTER: the forecourt is R1's, taken and given back), by day the
    # first-aid post on the west front
    if w != AFTER:
        for p in FORE_LAMPS:
            cp.thing(*p, 2028)
        cp.thing(*STREET_CLOCK, 20222, angle=90, args=(L["stand"],))
    if w in (THEN, BEFORE):                 # MAP29's niche by day (task map30-street; map_secondfix.morning, SUPPLIES)
        (x, y1), (_, y2) = FIRST_AID_FRONT
        cp.room((x - 32, y1, x, y2), floor=AID_SILL, ceil=AID_TOP, light=L["street"] - 16, **TRIM)
        cp.cut(*FIRST_AID_FRONT)
        cp.line(*FIRST_AID_FRONT, upper="AJ29FA", lower="AJ29FA", dontpegtop=True, dontpegbottom=True, exact=True)
        for y in FIRST_AID_KITS:
            cp.thing(x - 16, y, 2012)                 # a medikit (MEDIKIT, below)


def pools(spots, base, box):
    """The pools of light round lamps at `spots` inside `box`: features for ajarmap.shaped (map_return_square.pools)."""
    out = []
    for d, up in POOLS:
        for x, y in spots:
            a, b, c, e = max(x - d, box[0]), max(y - d, box[1]), min(x + d, box[2]), min(y + d, box[3])
            if a < c and b < e:
                out.append(((a, b, c, e), dict(light=min(255, base + up))))
    return out


def depot_place(cp):
    """MAP22's NOW coordinates at cp's time (square22's functions): the square is MAP22's + (2176, 704) + cp's."""
    return square22.Here(m, 2176 + cp.dx, 704 + cp.dy)


def lane(cp, ground):
    """The ground past the bus's two ends and the lane behind it, walked, as the other maps have them (MAP22's square;
    task map30-square2, 2026-12-12: Vadim behind the bus, "Houses should be visible in full like in map29", with the
    lane as everywhere else, the bus now a true block): the pockets 240 wide (POCKETS), the strip 48 deep behind the
    bus, the lane behind it end to end. In it, as MAP22 has it: the two benches, the posters, the lamps at the ends of
    the north wall, the low brick piece under the depot's porch with its fascia; the depot's bus gate its leaf down,
    the wicket shut: no way out of it. Its walls the fence's panels to 144 under the houses' feet (houses(): the west
    house runs on north along the west pocket and the lane's west end, the east house likewise on the east; the lane's
    north side the fence alone since task depot-fence, depot_side(), its porch a roof under the open sky). By day (THEN, BEFORE) MAP22's lane in
    the Working Day look, the gate's new leaf, the wicket glazed, the lamps unlit; NOW MAP29's NOW lane, the leaf
    rusted, the wicket Doom's stone, the lamps lit with their pools; AFTER NOW's at AFTER's light, the lamps dark
    (none). Laid under the low sky: raise_square_sky() raises the open ground."""
    L, w = LOOKS[cp.when], cp.when
    lit = ()                                # (NOW the lamps' pools are laid once the houses stand: square_pools())
    for box in POCKETS:
        ajarmap.shaped(cp, box, pools(lit, L["light"], box), **ground)
    top, side = L["seat"]
    seat = dict(ftex=top, side=side)
    benches = [(r, dict(seat, floor=f)) for box, back in LANE_BENCHES for r, f in square22.bench_parts(box, back)]
    porch = dict(ceil=SHELTER_TOP, ctex="AJBOARD", wall=L["lane_brick"])
    ajarmap.shaped(cp, LANE, pools(lit, L["light"], LANE) + benches + [(LANE_PORCH, porch)], **ground)
    for box, back in LANE_BENCHES:          # the place's bench, each face its own picture
        bench_faces(cp, box, back)
    x1, y1, x2, y2 = LANE_PORCH
    for a, b in (((x1, y1), (x2, y1)), ((x2, y1), (x2, y2)), ((x1, y2), (x1, y1))):    # the porch's fascia: S, E, W
        cp.line(a, b, upper=L["lane_fascia"], exact=True)
    n = LANE[3]
    for at, wall, tex in L["posters"]:      # the bills on the lane's and the east pocket's walls
        a, b = {"N": ((at, n), (at + 64, n)), "E": ((POCKETS[1][2], at), (POCKETS[1][2], at + 64)),
                "W": ((LANE[0], at), (LANE[0], at + 64))}[wall]
        cp.cut(a, b)
        cp.line(a, b, mid=tex, exact=True)
    # the depot's bus gate: its leaf down, a floor at the fence's top under the open sky (MAP22's since task
    # depot-fence: square22.gate_leaf), the channels either side
    g1, g2 = DGATE
    cp.cut((g1, n), (g2, n))
    square22.gate_leaf(m, depot_place(cp), leaf=L["leaf"], light=L["light"], shut=True)
    # the wicket under the porch: a passage 16 deep in trim at MAP22's heights (its floor a step of 48 up, its top over
    # the porch's soffit: the trim over the porch's edge seen from it), the depot's window (by day) or Doom's stone at its
    # back, the depot's brick under it
    k1, k2 = WICKET
    cp.cut((k1, n), (k2, n))
    cp.room((k1, n, k2, n + 16), floor=WICKET_FLOOR, ceil=WICKET_TOP, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF",
            light=L["light"] - 10)
    cp.line((k1, n + 16), (k2, n + 16), lower=L["wicket"],                  # (a lower on the depot's wall since task
            lowery=WICKET_H[L["wicket"]] - (WICKET_TOP - WICKET_FLOOR))     # depot-fence, its foot on the sill)
    cp.line((k1, n), (k2, n), upper="AJTRIM", lower=L["lane_brick"], dontpegtop=True, dontpegbottom=True,
            lowery=64 if L["lane_brick"] == "AJJ1DB1" else 0)   # (since task depot-fence the lane's sky at 512 is over
    # it, not the porch's soffit: by day its brick laid from there as MAP22's look lays it, offset 64)
    if w != AFTER:
        for p in LANE_LAMPS + LANE_LAMPS_MORE:
            cp.thing(*p, 2028)


PLAN_AT = ((2528, SHELTER[1]), (2688, SHELTER[1]))     # the town plan: the shelter's south wall east of the brass door
assert PLAN_AT[0][0] == BRASS_AT[1] and BOARD_AT < SHELTER[3] and BOARD_AT - 128 > SHELTER[1]


def told(cp):
    """At the stop, at every time: the town plan on the shelter's wall (tools/gfx_asyouwere.py AJ30M: by day new, by
    night forty years old), and on it the lamps of the frames a, b and c, each a strip of the wall of its own, its picture
    the plan with that lamp (AJR<name><colour>, dark as made), with the line id 600 + the frame's: BoardTick lights it in the colour of the door there."""
    import gfx_asyouwere as pictures
    look = "D" if cp.when in (THEN, BEFORE) else "N"
    cp.cut(*PLAN_AT)
    cp.line(*PLAN_AT, mid=f"AJ30M{look}", exact=True)
    (_, y), (left, _) = PLAN_AT                     # (seen from the north: its left end is the east one)
    for frame, name, (u1, u2) in zip((FRAME_A, FRAME_B, FRAME_C), pictures.PLAN_LAMP_NAMES[look],
                                     pictures.PLAN_STRIPS.values()):
        p, q = (left - u1, y), (left - u2, y)
        cp.cut(p, q)
        cp.line(p, q, mid=f"AJR{name}0", id=600 + cp.fid(frame), exact=True, whole=(cp.P(PLAN_AT[0]), cp.P(PLAN_AT[1])))


# the bus's door places (task map30-bus-places, 2026-12-23; PLAN.md, "MAP30: the bus keeps its eight door places"): 1..6
# in the south face at slots 0..5, 7 and 8 in the north face at slots 4 and 1 (square22.ground's, every map's bus). The
# time's doorways (BUS, BUS_SLOT) are at place slot + 1; each other place is shut, in the look the other maps give it:
#   NOW and AFTER (the old bus; AFTER's body is NOW's, its pictures not aged: after30's KIND has no name of the bus, so
#   its places are NOW's too): map_secondfix's and map_dayreturn's stone(): a recess 16 deep in the door's trim, Doom's
#   stone at its back, 6's trim brass; over each its number plate AJBN<n>, 4's the lost one (AJBN0; NOW a doorway is there)
#   THEN and BEFORE (bus 10): MAP29's by day: a lip 4 deep in the trim (6's in brass, since task same-town), the
#   bus's own folding door AJ29BO shut behind it;
#   over it no plate (AJ28BTP), the route plate AJ28BP<n> on the piece at its right as one faces it (6's the bus's end)
# No place is a frame: nothing hangs there, nothing is used.
NORTH_SLOTS = {7: 4, 8: 1}
SHUT_STONE, SHUT_LEAF = "TANROCK2", "AJ29BO"
BRASS_PLACE, LOST_PLATE = 6, 4
SHUT_BACKS = []         # (a, b, props): each shut place's back, laid once the bus's body is made (bus_body gives a room's
                        # back the room's trim)


def shut_place(cp, n, a, b):
    """Door place n (its mouth a-b in the bus's face, NOW's coordinates) out of use at cp's time."""
    L, day = LOOKS[cp.when], cp.when in (THEN, BEFORE)
    d = 1 if n <= 6 else -1
    deep = 4 if day else 16
    wall, flat = BRASS if n == BRASS_PLACE else ("AJTRIM", "AJTRIMF")
    x1, x2, y1, y2 = a[0], b[0], *sorted((a[1], a[1] + d * deep))
    cp.room((x1, y1, x2, y2), floor=0, ceil=ajarmap.DOOR_H, light=L["light"] + (10 if day else 0), wall=wall, ftex=flat,
            ctex=flat)
    # (the back a lower of the body, whose top is BUS_H: the leaf, 96 high, laid from the lintel; the stone from the floor)
    SHUT_BACKS.append((cp.P((x1, a[1] + d * deep)), cp.P((x2, a[1] + d * deep)),
                       dict(lower=SHUT_LEAF, lowery=ajarmap.BUS_H - ajarmap.DOOR_H) if day else
                       dict(lower=SHUT_STONE, dontpegbottom=True)))
    if day:
        cp.line(a, b, upper="AJ28BTP")
        if n > 6:
            cp.line((x1 - 64, a[1]), a, lower=f"AJ28BP{n}")
        else:
            cp.line(b, (x2 + (48 if n == 6 else 64), a[1]), lower=f"AJ28BP{n}")
    elif n == LOST_PLATE:
        cp.line(a, b, upper="AJBN0")


def bus(cp):
    """The bus at the stop, free-standing, its eight door places at every time: in its south face the doorways this
    time has, each behind a squeeze, the other places shut (shut_place)."""
    L, w = LOOKS[cp.when], cp.when
    doors = sorted(n for n, ends in BUS.items() if w in ends)
    strip = dict(floor=0, ftex=L["slabs"], light=L["light"] + 20)      # (MAP22's: the stop's strips 20 over the square)
    k = len(m.sectors)
    south = ajarmap.bus(cp, BUS_X, BUS_Y, face=1, first=1, free=True, livery=L["bus"], block=SKY_TOP, **strip)
    k2 = len(m.sectors)
    north = ajarmap.bus(cp, BUS_X, BUS_Y + ajarmap.BUS_H, face=-1, first=7, slots=tuple(NORTH_SLOTS.values()), free=True,
                        livery=L["bus"], block=SKY_TOP, wall=L["fence"], **strip)
    for i in (k, k2):                   # the strips laid under the low sky as the square's ground, so that
        m.sectors[i]["d_strip"] = True  # (not lit by the lamps' pools NOW: square_pools)
        m.sectors[i]["ceil"] = SKY_LOW  # raise_square_sky() raises them and closes them where they meet the shelter
                                        # (the east house's foot over its fascia; at the sky's height the fascia stood
                                        # 384 high over the shelter)
    ajarmap.bus_ends(cp, BUS_X, BUS_Y, livery=L["bus"], block=True)
    # (NOW two panels were pegged from the strip's sky as MAP22 NOW's, 80 rows off their neighbours: MAP22's and MAP10's
    # wall-carrying hook took a plain panel for the strip's own wall; mended there and here in the squares' join)
    inside =dict(floor=0, ceil=96, light=L["light"] - 30, **TRIM)
    # the plates read across the square (task map30-street): each 108 wide over its door's piece and 22 of the panel on
    # either side (gfx_asyouwere: AJ30K<livery><piece><time> the panel's picture with the plate's end on it)
    import gfx_asyouwere
    assert gfx_asyouwere.PLATES_AT[TN[w]] == (L["bus"], tuple((n, PLATE[n, w]) for n in doors)), (w, doors)
    places = dict(enumerate(south + north, 1))
    working = {BUS_SLOT[n] + 1 for n in doors}
    for n, (a, b) in places.items():        # (before the doorways: where a shut place's route plate is on a panel with a
        if n not in working:                # word plate's end, the panel is AJ30K's, with both: gfx_asyouwere.ROUTE_AT)
            shut_place(cp, n, a, b)
    for n in doors:
        a, b = places[BUS_SLOT[n] + 1]
        x0 = a[0]
        cp.line(a, b, upper=f"AJ30P{L['bus']}{PLATE[n, w]}")                 # its plate: where it goes
        p = 2 + 2 * n                                                       # (ajarmap.bus's piece of door n's slot)
        assert x0 == BUS_X + 48 + 64 * p, (n, x0)
        for q in (p - 1, p + 1):
            cp.line((BUS_X + 48 + 64 * q, BUS_Y), (BUS_X + 112 + 64 * q, BUS_Y), lower=f"AJ30K{L['bus']}{q}{TN[w]}")
        cp.room((x0, BUS_Y, x0 + 64, BUS_Y + 8), **inside)                 # the door's opening
        k = len(m.sectors)
        ajarmap.squeeze(m, cp.P((x0 + 8, BUS_Y + 8)), cp.P((x0 + 56, BUS_Y + 8)), (0, 1), 0)
        m.sectors[k].update(ceil=96, light=L["light"] - 40)
        cp.room((x0, BUS_Y + 24, x0 + 64, BUS_Y + 56), **inside)           # the vestibule, then the doorway's mouth
    return doors


def doorways():
    for n, (a, b) in BUS.items():
        x0 = BUS_DOOR_X[n]
        mouth = lambda c: (c.P((x0, BUS_Y + 56)), c.P((x0 + 64, BUS_Y + 56)))
        t.used(150 + n, f"the bus's doorway {n}")
        t.used(250 + n, f"the bus's doorway {n}, its far end")
        ajarmap.doorway(m, n, *mouth(t.by[a]), (0, 1), 0, *mouth(t.by[b]), (0, 1), 0,
                        a_bus=dict(livery=LOOKS[a]["bus"], behind=56), b_bus=dict(livery=LOOKS[b]["bus"], behind=56))


# =================================================================================================================
# THE FORECOURT AND THE HIGH STREET
# =================================================================================================================
# The safe deposit's porch NOW and THEN (task map30-street, 2026-12-19; PLAN.md, "MAP30: the street as MAP29's, the
# film, the plates"): MAP29's (tools/map_secondfix.py PORCH, PIERS, BOARD, CLOCKS, GREAT_OUT, SIGN_SD, WICKET; that
# module is not imported, its numbers are written here) on MAP30's plain front: the porch's box roofed at 128 (its
# fascia the front's stone, its soffit the time's), the two piers (AJ29PR, the first under the porch to its soffit, the
# second to the sky; their hollows outside the level, as MAP29's), the great doors shut (AJ29GO) and the SAFE DEPOSIT
# sign hung under the porch's edge (AJ29S1), the wicket bolted (AJ29WK at the back of its opening, 16 deep, 64 high),
# nothing behind them. The board VAULT OPENS 11.45 A.M. on the first pier (map30.zs Map30Board: THEN MAP29's, NOW forty
# years on) and the porch's clock on its edge (Map30PorchClock: THEN going at THEN_HOUR, NOW stopped at 11.45). The
# lamp before it is the street's (2376, -2462): lit NOW, grey THEN (Map30Day). NOW the porch lit 30 over the street, as
# MAP29's night; THEN by day 10 under it, as the exchange's porch. BEFORE the plain front (another task's building
# site); AFTER Doom's steps and the breach.
SD_PORCH = (2400, -2832, SD_FRONT, -2464)
SD_PIERS = ((-2600, -2520), (-2184, -2104))
SD_PIER_X, SD_PIER = 2440, "AJ29PR"
SD_DOORS, SD_DOORS_TEX = (-2816, -2688), "AJ29GO"       # the great doors (MAP01's (16, 64..192) of the hall)
SD_SIGN = "AJ29S1"                                      # SAFE DEPOSIT, under the porch's edge before the doors
SD_WICKET, SD_WICKET_TEX = (-2672, -2624), "AJ29WK"     # the wicket (MAP29's squeeze: 16 deep, 64 high), bolted
PORCH_CLOCK_T, BOARD_T = 20710, 20711                   # map30.zs Map30PorchClock, Map30Board
SD_BOARD = (2439, -2560, 180, 58)                       # (x, y, angle, height over the pavement): on the pier's face
SD_CLOCK = (2399, -2544, 180, 126, 80)                  # ... and size per cent: on the porch's edge


def sd_porch(cp, sd):
    """The safe deposit's pavement NOW or THEN with MAP29's porch on it (above)."""
    L, w = LOOKS[cp.when], cp.when
    box = (EF, STREET_S, SD_FRONT, SD_N)
    lit = STREET_LAMPS if w == NOW else ()
    light = L["street"] + 30 if w == NOW else L["street"] - 10
    body = dict(floor=SKY_TOP, ftex="AJTRIMF", side=SD_PIER)
    piers = []
    for y1, y2 in SD_PIERS:
        b = dict(body, floor=128) if SD_PORCH[1] <= y1 and y2 <= SD_PORCH[3] else body
        piers += [((SD_PIER_X, y1, SD_PIER_X + 8, y2), b), ((SD_PIER_X + 8, y1, SD_FRONT, y1 + 8), b),
                  ((SD_PIER_X + 8, y2 - 8, SD_FRONT, y2), b), ((SD_PIER_X + 8, y1 + 8, SD_FRONT, y2 - 8), dict(d_hole=1))]
    first = len(m.sectors)
    ajarmap.shaped(cp, box, pools(lit, L["street"], box) + [(SD_PORCH, dict(ceil=128, ctex=L["soffit"], light=light))]
                   + pools(lit, light, SD_PORCH) + piers, **sd)
    for i in range(len(m.sectors) - 1, first - 1, -1):                 # the piers' hollows: outside the level
        if m.sectors[i].get("d_hole"):
            del m.sectors[i], m.polys[i]
    x1, y1, x2, y2 = SD_PORCH
    d1, d2 = SD_DOORS                   # (the sign's line laid before the porch's edge, which it lies on: NOW the lamps'
    cp.cut((x1, d1), (x1, d2))          # pools cut it, and each piece takes the first line laid that it lies on)
    cp.line((x1, d1), (x1, d2), mid=SD_SIGN, upper=FACADE, dontpegtop=True, exact=True)
    cp.line((x1, y1), (x1, y2), upper=FACADE, dontpegtop=True)         # the porch's edge: the front's stone
    for y in (y1, y2):
        cp.line((x1, y), (x2, y), upper=FACADE, dontpegtop=True)
    cp.cut((SD_FRONT, d1), (SD_FRONT, d2))
    cp.line((SD_FRONT, d1), (SD_FRONT, d2), mid=SD_DOORS_TEX, exact=True)
    # the front under the porch: its stone laid from the sky's edge as the rest of the front (top-pegged it starts at the
    # porch's soffit, 384 higher in the picture: bandcheck's step at the porch's ends)
    for a, b in ((y1, d1), (d2, SD_WICKET[0]), (SD_WICKET[1], y2)):
        cp.cut((SD_FRONT, a), (SD_FRONT, b))
        cp.line((SD_FRONT, a), (SD_FRONT, b), mid=FACADE, sideuser={"offsety_mid": float(SKY_TOP - 128)})
    k1, k2 = SD_WICKET
    cp.cut((SD_FRONT, k1), (SD_FRONT, k2))
    cp.room((SD_FRONT, k1, SD_FRONT + 16, k2), floor=PAVE, ceil=PAVE + 64, light=light - 24, **TRIM)
    cp.line((SD_FRONT, k1), (SD_FRONT, k2), upper=FACADE, dontpegtop=True,     # (its stone from the sky's edge too)
            sideuser={"offsety_top": float(SKY_TOP - 128)})
    cp.line((SD_FRONT + 16, k1), (SD_FRONT + 16, k2), mid=SD_WICKET_TEX)
    x, y, a, z = SD_BOARD
    cp.thing(x, y, BOARD_T, angle=a, height=z, args=(int(w == NOW),))
    x, y, a, z, size = SD_CLOCK
    cp.thing(x, y, PORCH_CLOCK_T, angle=a, height=z, args=(int(w == NOW), size))


def street(cp):
    L, w = LOOKS[cp.when], cp.when
    after = w == AFTER
    sky = dict(ceil=SKY_TOP, ctex="F_SKY1", light=L["street"])
    pave = dict(floor=PAVE, ftex=L["slabs"], side=KERB, wall=HOUSES_W, **sky)
    road = dict(floor=0, ftex=L["ground"], wall=HOUSES_W, **sky)
    fore = dict(road, ftex=L["slabs"], **(dict(raw=stretch(R1)) if after else {}))
    panel = [(FALLEN_PANEL, dict(floor=4, ftex=L["fence"], side=L["fence"]))] if w == NOW else []
    ajarmap.shaped(cp, FORE, panel, **fore)                 # NOW: a fence panel lies torn down beside the gate
    pieces = lambda y1, y2: (((WF, y1, CW[0], y2), pave), ((CW[0], y1, CW[1], y2), road), ((CW[1], y1, EF, y2), pave))
    for n, (y1, y2) in STRETCH.items():
        for box, k in pieces(y1, y2):
            if w == NOW:                # NOW the lamps lit, their pools on the street (MAP29's night: its street())
                ajarmap.shaped(cp, box, pools(STREET_LAMPS, L["street"], box), **k)
            elif w == THEN and box[0] == WF and y1 <= NAILED[1] <= y2:      # (the board nailed over the hoarding's gap)
                ajarmap.shaped(cp, box, [(NAILED, dict(id=NAILED_TAG))], **k)
            else:
                cp.room(box, **dict(k, **(dict(raw=stretch(n)) if after else {})))
    for n, (y1, y2) in WALL.items():     # AFTER: Doom's wall across the street while the stretch is taken
        for box, k in pieces(y1, y2):
            extra = {}
            if after:
                extra = dict(id=TAG[n], wall=DOOM_WALL, raw=dict(stretch(n, strip=True),
                                                                   **heights(ceils=(SKY_TOP, k["floor"]), hold=True)))
            cp.room(box, **dict(k, **extra))
    # the safe deposit's pavement (AFTER: the steps up to the breach, the landing)
    sd = dict(pave, wall=HOUSES_E, **(dict(raw=stretch(R3)) if after else {}))
    if w in (NOW, THEN):                # MAP29's porch on it (task map30-street)
        sd_porch(cp, sd)
    elif not after:
        cp.room((EF, STREET_S, SD_FRONT, SD_N), **sd)
    else:
        s1, s2 = SD_STEPS
        cp.room((EF, STREET_S, SD_FRONT, s1), **sd)
        cp.room((EF, LANDING[1], SD_FRONT, SD_N), **sd)
        # (R3's region, task map30-end: the front over the steps and the landing then changes with the stretch as the
        # walls beside it, leak.zs swapping a wall by its own sector's look; until then it kept the town's picture
        # taken)
        stone = dict(ceil=SKY_TOP, ctex="F_SKY1", light=TAKEN[3]["light"], wall=DOOM_WALL, side=DOOM_WALL,
                     ftex=DOOM_TOP, raw=stretch(R3))
        for i in range(8):
            y = s1 + 32 * i
            cp.room((EF, y, SD_FRONT, y + 32), floor=PAVE + (END_FLOOR - PAVE) * (i + 1) // 8, **stone)
        cp.room((EF, LANDING[0], SD_FRONT, LANDING[1]), floor=END_FLOOR, **stone)
        # (the breach's passage through the front, x 2480..2512, and the way on: tools/places30.py)
    # the fronts
    cp.line((WF, FORE[1]), (WF, GATE_Y), mid=HOUSES_W)     # (to the fence: gate())
    cp.line((EF, FORE[1]), (EF, GATE_Y), mid=HOUSES_E)
    west_front(cp)
    east_front(cp)
    cp.cut((EF, STREET_S), (SD_FRONT, STREET_S))     # the corner house's north return (the street runs on south: town())
    cp.line((EF, STREET_S), (SD_FRONT, STREET_S), mid=HOUSES_E)
    cp.line((EF, SD_N), (SD_FRONT, SD_N), mid=HOUSES_E)
    breach = (LANDING if after else None)
    run(cp, SD_FRONT, STREET_S, SD_N, FACADE, [(breach[0], breach[1], None)] if breach else [])
    if after:
        over(cp, (SD_FRONT, LANDING[0]), (SD_FRONT, LANDING[1]), FACADE)     # the front's stone over the passage
    if w != AFTER:
        for p in STREET_LAMPS:
            cp.thing(*p, 2028)


def reveal(cp, a, b, out, floor, tex, light):
    """A frame's reveal in a wall a-b (`out`: into the wall): its mouth REVEAL behind the wall, the reveal of the place
    it stands in (AFTER: of that stretch, by town_looks(), so that the wall over it goes with the place); the wall
    `tex` carries on over it (that edge's own line: nothing of the wall's own line, a middle texture, is on it). The
    frame itself is made at its back (FRAMES)."""
    c, d = (a[0] + out[0] * REVEAL, a[1] + out[1] * REVEAL), (b[0] + out[0] * REVEAL, b[1] + out[1] * REVEAL)
    k = len(m.sectors)
    cp.sector([a, b, d, c], floor=floor, ceil=floor + ajarmap.DOOR_H, light=light,
              **(RAW_TRIM if cp.when == BEFORE else TRIM))
    cp.cut(a, b)
    cp.line(a, b, upper=tex, dontpegtop=True)
    return k


# The exchange's door on the porch (task map30-then29, 2026-12-16): MAP29's call office front door, shut (map_secondfix
# .exchange): a reveal 4 deep in trim, the leaf 4 thick and 96 high (a closed sector whose wall is the door: the shut
# door's picture from its foot), the porch's wall over it, the leaf's track; nothing behind it (MAP30 has no call office).
# Until then a middle texture on the porch's back wall to its soffit, which showed the top of the door's picture: a grey
# slab. Its face by time: THEN and BEFORE the door new, NOW forty years on (AJ30DRN, gfx_asyouwere.door_now), AFTER
# eighty (after30's AJ30AHDR of SHUT_DOOR; taken Doom's DOOR3).
DOOR_FACE = {THEN: SHUT_DOOR, BEFORE: SHUT_DOOR, NOW: "AJ30DRN", AFTER: SHUT_DOOR}
DOOR_REVEAL, DOOR_LEAF, DOOR_H = 4, 4, 96


def porch_door(cp):
    L, w = LOOKS[cp.when], cp.when
    r = dict(raw=stretch(R1)) if w == AFTER else {}
    x0 = PORCH[2]
    y1, y2 = PORCH_DOOR
    x1, x2 = x0 + DOOR_REVEAL, x0 + DOOR_REVEAL + DOOR_LEAF
    cp.room((x0, y1, x1, y2), floor=PAVE, ceil=PAVE + DOOR_H, light=L["street"] - 30, **TRIM, **r)
    cp.room((x1, y1, x2, y2), floor=PAVE, ceil=PAVE, light=L["street"] - 30, wall=DOOR_FACE[w], ftex="AJTRIMF",
            ctex="AJTRIMF", **r)
    cp.cut((x0, y1), (x0, y2))
    cp.line((x0, y1), (x0, y2), upper=EXCH_PORCH, dontpegtop=True)
    for y in (y1, y2):
        cp.line((x1, y), (x2, y), mid="AJTRIM", dontpegbottom=True)        # the door's track


# THEN the hoarding has MAP29's gap (map_secondfix.SITE_GAP, its broken panels AJ29HA, AJ29HB either side), boarded up from
# behind since the morning (AJ30GP on a body 8 behind the panels' face: the site is not built here) and MAP29's scaffold
# board, which leans beside it there, nailed across it (NAILED: a 3D floor against the panels, NAILED_Z over the pavement:
# he does not fit under it). Task same-town, 2026-12-28
SITE_GAP = (-2240, -2192)
NAILED, NAILED_Z = (WF, -2280, WF + 4, -2154), (52, 66)
NAILED_TAG, NAILED_K = 3422, 6          # its sector tag; its control sector's slot THEN (6: BEFORE's yard's, another copy)


def hoarding_then(cp, k):
    x1, y1, x2, y2 = HOARDING
    g1, g2 = SITE_GAP
    cp.room((x1, y1, x2, g1), **k)
    cp.room((x1, g2, x2, y2), **k)
    cp.room((x1, g1, x2 - 8, g2), **dict(k, side="AJ30GP"))
    cp.room((x2 - 8, g1, x2, g2), **dict(k, floor=PAVE))
    for a, b, tex in ((g1 - 64, g1, "AJ29HA"), (g2, g2 + 64, "AJ29HB")):
        cp.cut((x2, a), (x2, b))
        cp.line((x2, a), (x2, b), lower=tex, exact="lower")
    x = TOWN.CONTROL_X + 96 * NAILED_K
    c = (x, -3300, x + 64, -3236)
    cp.sector(rect(*c), floor=PAVE + NAILED_Z[0], ceil=PAVE + NAILED_Z[1], light=k["light"], wall="AJ30SB", ftex="AJBOARD",
              ctex="AJBOARD")
    cp.line((c[0], c[1]), (c[0], c[3]), special=160, args=(NAILED_TAG, 1, 1, 255), dontdraw=True, mid="AJ30SB")
    for p, q in (((c[0], c[3]), (c[2], c[3])), ((c[2], c[3]), (c[2], c[1])), ((c[2], c[1]), (c[0], c[1]))):
        cp.line(p, q, dontdraw=True)


def west_front(cp):
    L, w = LOOKS[cp.when], cp.when
    run(cp, WF, STORE_RUN[0], STORE_RUN[1], STORE, [(y, y + 64, tx) for y, tx in STORE_WINDOWS] + [(*DOCK_DOOR, None)])
    (y1, y2), gx = DOCK_DOOR, WF - DOCK_REVEAL
    k = dict(light=L["street"], ftex=L["slabs"] if w == AFTER else "AJ8FK3", ctex="AJTRIMF",
             **(dict(raw=stretch(R1)) if w == AFTER else {}))
    cp.room((gx, y1, WF, y2), floor=0, ceil=DOCK_TOP, wall="AJTRIM", **k)
    cp.room((gx - GATE_THICK, y1, gx, y2), floor=0, ceil=0, wall=DOCK_GATE[int(w in (THEN, BEFORE))], **k)
    over(cp, (WF, y1), (WF, y2), STORE)
    run(cp, WF, HOARDING[3], STORE_RUN[0], HOUSES_W)        # one line: the arcade's mouth is cut into it (town())
    # the building site's hoarding: a body 16 deep, the fence's height; over it the houses behind
    k = dict(floor=SKY_LOW, ceil=SKY_TOP, ctex="F_SKY1", ftex="AJTRIMF", wall=HOUSES_W, side=L["fence"],
             light=L["street"], **(dict(raw=stretch(R3)) if w == AFTER else {}))
    if w == THEN:
        hoarding_then(cp, k)
    else:
        cp.room(HOARDING, **k)
    run(cp, WF, STREET_S, HOARDING[1], HOUSES_W)
    if w == THEN:                       # the Institute's notice on the hoarding, where MAP29 has it (map_secondfix.site)
        cp.cut((WF, -2080), (WF, -2016))
        cp.line((WF, -2080), (WF, -2016), lower=SQ_DAY["notice"])


def east_front(cp):
    L, w = LOOKS[cp.when], cp.when
    after, before = w == AFTER, w == BEFORE
    r = lambda n: dict(raw=stretch(n)) if after else {}
    soffit = L["soffit"]
    # the night room's hall (X1's way out drops into it)
    cp.room(HALL, floor=0, ceil=128, light=L["street"] + 10, wall=NIGHT["wall"], ftex=NIGHT["ftex"], ctex=NIGHT["ctex"],
            **r(R1))
    over(cp, (EF, HALL[1]), (EF, HALL[3]), HOUSES_E)
    # the exchange's porch, its door shut, its sign hung under the porch's edge (MAP29's)
    cp.room(PORCH, floor=PAVE, ceil=128, light=L["street"] - 10, wall=EXCH_PORCH, ftex=L["slabs"], ctex=soffit, **r(R1))
    over(cp, (EF, PORCH[1]), (EF, PORCH[3]), EXCH)
    porch_door(cp)
    cp.cut((EF, PORCH_DOOR[0]), (EF, PORCH_DOOR[1]))
    cp.line((EF, PORCH_DOOR[0]), (EF, PORCH_DOOR[1]), mid=SIGN_EX, upper=EXCH, dontpegtop=True)     # (the front over it: MAP29's)
    # the archway: its iron gate shut, dark behind
    if before:
        cp.room(ARCH, floor=PAVE, ceil=160, light=L["street"] - 24, wall=YARD_FRONT, ftex=L["slabs"], ctex=soffit)
        cp.room(ARCH_BEYOND, floor=PAVE, ceil=160, light=L["street"] - 24, wall=DARK, ftex=L["slabs"], ctex=soffit)
    else:                               # (THEN's light MAP29's, night and day: 20 under its night)
        cp.room(ARCH, floor=0, ceil=160, light=NIGHT_LT - 20, **PASSAGE4, **r(R2))
        cp.room((ARCH[2], ARCH[1], ARCH_COVER, ARCH[3]), floor=0, ceil=160, light=NIGHT_LT - 20 if w == THEN else 96,
                **PASSAGE4, **r(R2))
    over(cp, (EF, ARCH[1]), (EF, ARCH[3]), YARD_FRONT)
    if not before:                      # (BEFORE no gate: the builders' yard behind is open, yard())
        cp.line((ARCH[2], ARCH[1]), (ARCH[2], ARCH[3]), mid=GATE_BARS, midboth=True, blocking=True)
    if w == THEN:                       # THEN shut by day, it speaks when used: MAP29's words (task map30-street; VOICE_T)
        cp.line((ARCH[2], ARCH[1]), (ARCH[2], ARCH[3]), special=130, args=(VOICE_TID,), playeruse=True,
                playeruseback=True, repeatspecial=True)
        cp.thing(ARCH[2] - 8, (ARCH[1] + ARCH[3]) // 2, VOICE_T, id=VOICE_TID)
    yard(cp)
    # the fronts, with the rooms' ways out (BEFORE, THEN and NOW) and BEFORE the open ground
    run(cp, EF, EXCH_RUN[1], STREET_N, HOUSES_E, [(HALL[1], HALL[3], None)])
    run(cp, EF, EXCH_RUN[0], EXCH_RUN[1], EXCH, [(y, y + 64, tx) for y, tx in EXCH_WINDOWS] + [(PORCH[1], PORCH[3], None)]
        + ([] if after else [(X2_OUT[1], X2_OUT[3], None)]))
    run(cp, EF, YARD_RUN[0], YARD_RUN[1], YARD_FRONT, [(ARCH[1], ARCH[3], None)])
    if before:                          # BEFORE the fitters' yard's south building is not built: the open ground
        run(cp, EF, SD_N, YARD_RUN[0], HOUSES_E, [(OPEN_GROUND[1], OPEN_GROUND[3], None)])
    else:                               # THEN, NOW and AFTER its roof and parapet, X3's way out under them (MAP29's)
        run(cp, EF, SD_N, ROOF_RUN[0], HOUSES_E)
        yard_roof(cp)


# The yard behind the archway (task map30-secrets, 2026-12-19; PLAN.md, "MAP30: the secrets, as designed"): BEFORE a
# builders' yard, the archway without its gate; THEN, NOW and AFTER the gate shut as before, the same yard seen through
# its bars and never entered (by day lit as the street, NOW dark, no lamp; AFTER as its street stretch untaken: of no
# region). On free ground between X2 and X3 (YARD_ALLEY, YARD_RETURN: clear of X2, X3, the chain, the yard roof's
# building and the ways out): from the passage's end an alley east under the sky, then a return north out of sight of
# the street, its end the level's fourth counted secret (BEFORE, blue armour). MAP04's yard (MAP29's archway's): walls
# its yard wall's yellow brick to their coping (AJ4G1, 192) under the sky, its setts (AJ4F1). BEFORE the builders'
# things, each a body: a stack of bricks, a heap of mortar, a plank on two trestles, scaffold poles with a board; each
# along a wall, 72 of the alley and 80 of the return kept clear
YARD_ALLEY = (ARCH_BEYOND[2], ARCH[1], 2704, ARCH[3])       # x 2496..2704, y -1280..-1184
YARD_RETURN = (2608, ARCH[3], 2704, -1056)                  # x 2608..2704, y -1184..-1056
YARD_SECRET = (2608, -1120, 2704, -1056)
YARD_SKY = PAVE + 192                   # the walls' coping (AJ4G1 192 from the setts)
YARD_LIGHT = {BEFORE: 240, THEN: 224, NOW: 96, AFTER: 112}     # (all but BEFORE's: MAP29's alley, task same-town)
YARD_BRICKS = (2520, -1280, 2568, -1256)                    # a stack of new bricks on the south wall, 32 high
YARD_MORTAR = ((2584, -1280, 2616, -1256), (2592, -1276, 2608, -1264))  # a heap of mortar: its foot 8, its top 16
YARD_TRESTLES = ((2640, -1278, 2656, -1262), (2680, -1278, 2696, -1262))  # two trestles, 28, the plank on them;
#                                         16 wide: 24 between them (at 40 apart mapcheck saw a SLOT under the plank)
YARD_PLANK = (2632, -1280, 2704, -1260)
YARD_POLES = ((2610, -1176, 2618, -1168), (2610, -1146, 2618, -1138))   # two scaffold poles by the return's west wall,
YARD_BOARD = (2610, -1176, 2618, -1138)                     # a board across them at 104
YARD_PLANK_TAG, YARD_BOARD_TAG = 3420, 3421     # (BEFORE: the plank's and the board's 3D floors, control slots 6, 7)
YARD_ARMOUR = (2656, -1084)


def yard(cp):
    w = cp.when
    if w != BEFORE:                     # MAP29's alley, seen through the gate's bars, never entered
        cp.room((ARCH_COVER, ARCH[1], ALLEY_END, ARCH[3]), floor=0, ceil=SKY_TOP, ctex="F_SKY1", light=YARD_LIGHT[w],
                wall=YARD_FRONT, ftex=PASSAGE4["ftex"])
        over(cp, (ARCH_COVER, ARCH[1]), (ARCH_COVER, ARCH[3]), YARD_FRONT)
        return
    look = dict(floor=PAVE, ceil=YARD_SKY, ctex="F_SKY1", wall="AJ4G1", ftex="AJ4F1", light=YARD_LIGHT[w])
    feats = []
    if w == BEFORE:
        feats += [(YARD_BRICKS, dict(floor=PAVE + 32, side="AJ4XR", ftex="AJ4XR")),
                  (YARD_MORTAR[0], dict(floor=PAVE + 8, side="AJ4XS", ftex="AJ4XS")),
                  (YARD_MORTAR[1], dict(floor=PAVE + 16, side="AJ4XS", ftex="AJ4XS")),
                  (YARD_PLANK, dict(id=YARD_PLANK_TAG))]
        feats += [(b, dict(floor=PAVE + 28, side="AJWOOD", ftex="AJWOOD", id=YARD_PLANK_TAG)) for b in YARD_TRESTLES]
        feats += [(YARD_BOARD, dict(id=YARD_BOARD_TAG))]
        feats += [(b, dict(floor=YARD_SKY - 16, side="AJWOOD", ftex="AJWOOD", id=YARD_BOARD_TAG)) for b in YARD_POLES]
        feats += [(YARD_SECRET, dict(special=1024))]
    ajarmap.shaped(cp, YARD_ALLEY, [f for f in feats if f[0][1] < YARD_ALLEY[3]], **look)
    ajarmap.shaped(cp, YARD_RETURN, [f for f in feats if f[0][3] > YARD_RETURN[1]], **look)
    over(cp, (ARCH_BEYOND[2], ARCH[1]), (ARCH_BEYOND[2], ARCH[3]), DARK)    # over the passage's mouth: the wall's top
    for k, (tag, z, b) in enumerate(((YARD_PLANK_TAG, PAVE + 28, "AJBOARD"), (YARD_BOARD_TAG, 104, "AJBOARD"))):
        x = TOWN.CONTROL_X + 96 * (6 + k)
        c = (x, -3300, x + 64, -3236)
        cp.sector(rect(*c), floor=z, ceil=z + 4, light=YARD_LIGHT[w], wall="AJWOOD", ftex=b, ctex=b)
        cp.line((c[0], c[1]), (c[0], c[3]), special=160, args=(tag, 1, 1, 255), dontdraw=True, mid="AJWOOD")
        for p, q in (((c[0], c[3]), (c[2], c[3])), ((c[2], c[3]), (c[2], c[1])), ((c[2], c[1]), (c[0], c[1]))):
            cp.line(p, q, dontdraw=True)
    cp.thing(*YARD_ARMOUR, 2019)


# The fitters' yard's south building at X3's way out (task map30-then29, 2026-12-16; Vadim, 2026-12-16: MAP30 gives way
# to MAP29): as MAP29 has it (map_secondfix.roofs, map_secondfix_v4.x3_out_real), the front a parapet over the street,
# a body x 2400..2416 its top at 344 under the open sky, MAP04's houses' brick (YARD_FRONT) laid from the sky's 512 as
# the fronts beside it; behind it a flat roof at 320 under the sky (its slates, its neighbours' flanks MAP04's passage
# wall, AJ4G1) to x 2576, its back a strip 8 deep at 328 under the sky (the upper between two skies is not drawn: over
# it the sky), so that from the west pavement the flanks are seen over the parapet as MAP29's are, and nothing behind
# them; 8 of void before X3 (x 2592). The roof is nobody's: the parapet's back (x 2416) blocks, the roof is 312 over the
# pavement, and over X3's way out the coping's sky is 8 over its top. THEN and NOW X3's way out runs under it as a real
# corridor (floor 144, its ceiling 240): under the parapet the coping, a slab 240..352 (a 3D floor, tag ROOF_TAGS[time]
# [0]) in a sector whose sky is at 360; under the roof the roof's slab 240..320 (ROOF_TAGS[time][1]) under the roof's
# sky (and the back strip's); the last 8 before X3 a plain piece of the way. Under the slabs the way's light (the
# control sectors'). AFTER the building stands whole (the rooms are sealed), of R2, taken and given back as the street;
# BEFORE as built.
ROOF_RUN = (-1744, -1472)               # map_secondfix.ROOF_BOX's y: the roof's south and north flanks
ROOF, PARAPET_TOP = 320, 344            # map_secondfix.ROOF; its parapet (ROOF + 24)
ROOF_BACK, ROOF_END = 2576, 2584        # the roof's back strip x 2576..2584, its sky at ROOF_BACK_SKY
ROOF_BACK_SKY = ROOF + 8
ROOF_LOOK = dict(ftex="AJ4M1", wall="AJ4G1", side="AJ4L1")     # map_secondfix's slates (MAP04's look 1)
COPING, COPING_SKY, SLAB_BOTTOM = 352, 360, 240   # map_secondfix_v4's: the coping's top, its sector's sky, the slabs' foot
ROOF_TAGS = {THEN: (3110, 3111), NOW: (3112, 3113)}    # the coping's and the roof's 3D floors (sector tags)
ROOF_CONTROL = (-1200, -720)            # their control sectors, 64 square, 96 apart along x (off the map)


def roof_slab(k, tag, top, top_flat, light):
    """A slab's control sector (map_secondfix_v4.control): its side the front's brick laid from the sky's 512, its foot
    the way's ceiling, its top `top_flat`; the light under it its own (the way's)."""
    c = (ROOF_CONTROL[0] + 96 * k, ROOF_CONTROL[1], ROOF_CONTROL[0] + 96 * k + 64, ROOF_CONTROL[1] + 64)
    m.sector(rect(*c), floor=SLAB_BOTTOM, ceil=top, light=light, wall=YARD_FRONT, ftex=XR.WAY["ctex"], ctex=top_flat)
    m.line((c[0], c[1]), (c[0], c[3]), special=160, args=(tag, 1, 0, 255), dontdraw=True, mid=YARD_FRONT,
           sideuser=dict(offsety_mid=float(SKY_TOP - top)))
    for p, q in (((c[0], c[3]), (c[2], c[3])), ((c[2], c[3]), (c[2], c[1])), ((c[2], c[1]), (c[0], c[1]))):
        m.line(p, q, dontdraw=True)


def yard_roof(cp):
    L, w = LOOKS[cp.when], cp.when
    after = w == AFTER
    region = dict(raw=stretch(R2)) if after else {}
    y1, y2 = ROOF_RUN
    a, b = X3_OUT[1], X3_OUT[3]
    rows = [(y1, y2)] if after else [(y1, a), (b, y2)]
    sky = dict(ctex="F_SKY1", light=L["street"] + 6, **region)
    for r1, r2 in rows:
        cp.room((EF, r1, EF + 16, r2), floor=PARAPET_TOP, ceil=SKY_TOP, ftex="AJTRIMF", wall=ROOF_LOOK["wall"],
                side=YARD_FRONT, **sky)
        cp.room((EF + 16, r1, ROOF_BACK, r2), floor=ROOF, ceil=SKY_TOP, **ROOF_LOOK, **sky)
        cp.room((ROOF_BACK, r1, ROOF_END, r2), floor=ROOF, ceil=ROOF_BACK_SKY, **ROOF_LOOK, **sky)
        cp.line((EF + 16, r1), (EF + 16, r2), blocking=True)          # nobody steps off the parapet onto the roof
        cp.cut((EF, r1), (EF, r2))
        cp.line((EF, r1), (EF, r2), lower=YARD_FRONT, dontpegbottom=True)     # the parapet's face, from the sky's 512
    if after:
        return
    # X3's way out under the coping and the roof (THEN and NOW)
    f = FLOOR[X3]
    tc, tr = ROOF_TAGS[w]
    under = dict(wall=XR.WAY["wall"], ftex=XR.WAY["ftex"], ctex="F_SKY1", light=L["street"] + 6)
    cp.room((EF, a, EF + 16, b), floor=f, ceil=COPING_SKY, id=tc, **under)
    cp.room((EF + 16, a, ROOF_BACK, b), floor=f, ceil=SKY_TOP, id=tr, **under)
    cp.room((ROOF_BACK, a, ROOF_END, b), floor=f, ceil=ROOF_BACK_SKY, id=tr, **under)
    XR.way(cp, (ROOF_END, a, ROOM[X3][0], b), X3, light=L["room"] + 10)
    for y in (a, b):                    # its sides under the slabs: the way's wall, as its ceiling (240) lays it
        cp.line((EF, y), (EF + 16, y), lower=XR.WAY["wall"], lowery=SLAB_BOTTOM - PARAPET_TOP)
        cp.line((EF + 16, y), (ROOF_END, y), lower=XR.WAY["wall"], lowery=SLAB_BOTTOM - ROOF)
    cp.cut((EF, a), (EF, b))
    cp.line((EF, a), (EF, b), lower=YARD_FRONT, dontpegbottom=True,   # the front under the mouth, from the sky's 512
            lowery=SKY_TOP - COPING_SKY)                               # (as MAP29's: laid from the coping's sky)
    k = 2 * (w == NOW)
    # (the coping's light the street's: the front under the mouth takes the light under the slab, and is the street's
    # wall; under the roof the way's)
    roof_slab(k, tc, COPING, "AJTRIMF", L["street"] + 6)
    roof_slab(k + 1, tr, ROOF, ROOF_LOOK["ftex"], L["room"] + 10)


# =================================================================================================================
# THE ROOMS
# =================================================================================================================
def rooms():
    for x, box in ROOM.items():
        f = FLOOR[x]
        c = COLOUR[x]
        for cp in t.copies:
            L = LOOKS[cp.when]
            if cp.when == AFTER:            # Doom's, sealed: a source of the leak
                cp.room(box, floor=f, ceil=f + 160, light=ROOM_D_LIGHT, raw=leak(x), **ROOM_D[x])
            else:
                XR.cells(cp, x, light=L["room"])
        far, home, out = XR.ends(x)
        first = len(m.sectors)
        t.far(*far, out, c, floor=f)
        region_of(first, x)
        first = len(m.sectors)
        for cp in t.copies:                 # its home frame: that door only (a plain frame for one door: no way out)
            cp.frame(*home, (-out[0], -out[1]), HOME[x], f, home=cp.far_line(c), only=5,
                     trim=(f"AJXA{c}", f"AJXF{c}"))
        region_of(first, x)
    # BEFORE, THEN and NOW: the ways out (drops) and the chain X3 -> X2 -> X1 (drops)
    for cp in t.copies:
        if cp.when == AFTER:
            continue
        L = LOOKS[cp.when]
        light = L["room"] + 10
        XR.way(cp, X1_OUT, X1, light=light)
        XR.way(cp, X2_OUT, X2, light=light)
        over(cp, (EF, X2_OUT[1]), (EF, X2_OUT[3]), EXCH, lower=EXCH)
        for x, box in CHAIN.items():
            XR.way(cp, box, x, light=light)
        if cp.when == BEFORE:               # the houses before X3 not built yet: open ground, eight steps up (THEN
                                            # and NOW X3's way out runs under the yard's roof: yard_roof())
            gx1, gy1, gx2, gy2 = OPEN_GROUND
            for i in range(8):
                cp.room((gx1 + 24 * i, gy1, gx1 + 24 * (i + 1), gy2), floor=PAVE + (FLOOR[X3] - PAVE) * (i + 1) // 8,
                        ceil=SKY_TOP, ctex="F_SKY1", light=L["street"], wall=HOUSES_E, side=L["stone"],
                        ftex=L["slabs"])
            over(cp, (ROOM[X3][0], gy1), (ROOM[X3][0], gy2), HOUSES_E)


# =================================================================================================================
# THE SOUTH GROUND: MAP29's four places (tools/map_secondfix_town.py, its build() called once per time)
# =================================================================================================================
TOWN_IDS = range(2960, 2980)            # the town module's sector tags, line ids and thing ids (its head)
TOWN_STEP = 100                         # ... a copy's: NOW's + TOWN_STEP x ajarthen.ID_STEP (THEN 3060.., BEFORE 3160..)
TOWN_TIDS = {TOWN.SIGNAL_TID, TOWN.CLOCK_TID, 2991}     # thing ids no script of MAP30's names (2991: MAP29's LAMP_TID)
# the town's own pick-ups, the times each is there (task map30-company: as MAP29's by day): the first-aid post's two
# medikits THEN and BEFORE (its shutter up), the fire point's berserk THEN (its glass broken); the cold store's prize never
TOWN_PICKUPS = {2012: (THEN, BEFORE), 2013: (), 2023: (THEN,)}
SUPPLIES_OPEN = {TOWN.AID_TAG: (THEN, BEFORE), TOWN.FIRE_GLASS: (THEN,)}     # their shutter and glass open, by time
AID_OPEN = TOWN.HALL_FLOOR + 120 - 4    # the shutter up: as Door_Open leaves it, 4 under its neighbours' ceiling
FIRE_BROKEN = "AJ29FH"                  # the fire point's glass broken (map29town.zs Map29Town.Supplies)
SIGNAL_OUT_T = 20700                    # map30.zs Map30SignalOut: the viaduct's signal by day, out (Map29Signal's B)
MAP30_CLOCK_T = 20701                   # map30.zs Map30Clock: the market hall's clock THEN at THEN_HOUR (task map30-then29)
POOLS = ((112, 25), (80, 50), (48, 80))  # MAP10's pools of light (map_return_square.POOLS)
SETTS = "AJ4F1"                         # the lane's setts (MAP04's yard, look 1: map_hinges4.YARD)
MAP29_SLABS, MAP29_ASPHALT = "AJJ1PV", "AJJ1AS"     # MAP29's street (map_return_square.SLABS, ASPHALT): each time's
NIGHT_LT = 144                          # MAP29's night (map_secondfix.LT): the light the module lays
CANOPY_CONTROL = (TOWN.CONTROL_X + 96, -3300, TOWN.CONTROL_X + 160, -3236)   # the canopy's 3D floor's control sector
CANOPY_LIGHT = {NOW: TOWN.CANOPY_LIGHT[0], THEN: TOWN.CANOPY_LIGHT[1], BEFORE: TOWN.CANOPY_LIGHT[1] + 16, AFTER: 136}
DAYLIT = ((TOWN.MARKET, TOWN.DAY["market"] - TOWN.LIGHT["market"]), (TOWN.ARCADE, TOWN.DAY["arcade"] - TOWN.LIGHT["arcade"]),
          (TOWN.DOCK_GATE, 64))         # by day these come up as MAP29's day has them (map29town.zs Map29Town)
CANOPY_OUT = {"AJ29SL": "AJ29SM", "AJ29CC": "AJ29CQ"}   # the canopy's lamps and bulbs out (by day, and AFTER)
CINEMA_NOW = {f"AJY{p}{TOWN.LOOK}": f"AJY{p}3" for p in ("G", "F", "B", "W", "SP", "SS", "SB", "SF", "HF", "HC", "FF",
                                                          "FC", "FL", "BF", "PB", "BC", "RG", "R0", "BO", "PA", "PD", "TT",
                                                          "CS", "SD", "SE")}   # NOW (and AFTER): MAP31's own
                                                                                    # cinema, look 3
assert set(CINEMA_NOW) == set(TOWN.CIN.values())
GATE_SHUT = "AJ29GL"                    # the dock's gate shut: its two leaves (64 each) across the lane's north end
L1_N = -1776                            # AFTER: the lane L1 north of here is of R2 (with the arcade), south of it R3


def town_tex(w, v):
    """A texture of the town module in the copy w's look."""
    if v == TOWN.FILM_TEX and w != THEN:    # the film THEN only (task map30-street: map30.zs Map30Film, NOW's square
        v = TOWN.CIN["R0"]                  # live); the other times' screens blank and lit (NOW and AFTER: CINEMA_NOW)
    if v == MAP29_SLABS:
        return LOOKS[w]["slabs"]
    if v == MAP29_ASPHALT:
        return LOOKS[w]["ground"]
    if w != NOW and v in CANOPY_OUT:
        return CANOPY_OUT[v]
    if w in (NOW, AFTER) and v in CINEMA_NOW:
        return CINEMA_NOW[v]
    return v


def inbox(p, box):
    return box[0] <= p[0] <= box[2] and box[1] <= p[1] <= box[3]


def middle(poly):
    xs, ys = [p[0] for p in poly], [p[1] for p in poly]
    return ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2)


def town_light(w, k, poly):
    """The town's light (laid at MAP29's night) at the copy w: NOW as laid; THEN and BEFORE by day (the open air the
    street's light, its lamps' pools gone; the market's hall, the arcade and the dock's gate up as MAP29's day; the
    picture house its own); AFTER no lamp lit (the open air the street's)."""
    light, c = k["light"], middle(poly)
    if inbox(c, CANOPY_CONTROL):
        return CANOPY_LIGHT[w]
    if w == NOW:
        return light
    if k.get("ctex") == "F_SKY1" and light >= NIGHT_LT:
        return LOOKS[w]["street"]
    if w in (THEN, BEFORE):
        for box, up in DAYLIT:
            if inbox(c, box):
                return light + up + (16 if w == BEFORE else 0)
    return light


class TownKeys:
    """m.lineprops as the town module sees it: its keys in NOW's coordinates."""
    def __init__(self, cp):
        self.cp = cp

    def _k(self, key):
        return frozenset(self.cp.P(p) for p in key)

    def __contains__(self, key):
        return self._k(key) in m.lineprops

    def __getitem__(self, key):
        return m.lineprops[self._k(key)]

    def __setitem__(self, key, v):
        m.lineprops[self._k(key)] = v

    def __delitem__(self, key):
        del m.lineprops[self._k(key)]

    def pop(self, key, *default):
        return m.lineprops.pop(self._k(key), *default)


class TownMap:
    """The Map the town module lays into, standing for the copy cp of MAP30's: every point in the copy's place, every
    texture in its look (town_tex), the module's ids the copy's own (TOWN_STEP), its light the copy's (town_light),
    what MAP30 does not take left out (AFTER no thing of it; the pick-ups; the ids no script here names)."""
    def __init__(self, cp):
        self.cp, self.when = cp, cp.when
        self.sectors, self.polys, self.align = m.sectors, m.polys, m.align
        self.lineprops = TownKeys(cp)

    def rid(self, v):
        return v + TOWN_STEP * ajarthen.ID_STEP[self.when] if v in TOWN_IDS else v

    def sector(self, poly, **k):
        for key in ("wall", "side", "ftex", "ctex"):
            if k.get(key):
                k[key] = town_tex(self.when, k[key])
        if k.get("id") == TOWN.AID_TAG and self.when in SUPPLIES_OPEN[TOWN.AID_TAG]:
            k["ceil"] = AID_OPEN                # by day the first-aid post's shutter up (as Map29Town.Supplies opens it)
        if k.get("id"):
            k["id"] = self.rid(k["id"])
        if "light" in k:
            k["light"] = town_light(self.when, k, poly)
        return m.sector([self.cp.P(p) for p in poly], **k)

    def line(self, a, b, **k):
        for key in ("mid", "upper", "lower"):
            if k.get(key):
                k[key] = town_tex(self.when, k[key])
        if k.get("id") == TOWN.FIRE_GLASS and self.when in SUPPLIES_OPEN[TOWN.FIRE_GLASS]:
            k.update(mid=FIRE_BROKEN, blocking=False)       # by day the fire point's glass broken (Map29Town.Supplies)
        if k.get("id"):
            k["id"] = self.rid(k["id"])
        if k.get("args"):
            k["args"] = (self.rid(k["args"][0]),) + tuple(k["args"][1:])
        if k.get("whole"):
            k["whole"] = tuple(self.cp.P(p) for p in k["whole"])
        if k.get("fit"):
            k["fit"] = (self.cp.P(k["fit"][0]), k["fit"][1])
        m.line(self.cp.P(a), self.cp.P(b), **k)

    def cut(self, *pts):
        m.cut(*(self.cp.P(p) for p in pts))

    def thing(self, x, y, type, **k):
        w = self.when
        if w == AFTER or (type in TOWN_PICKUPS and w not in TOWN_PICKUPS[type]) or type == ajarmap.AMBUSH_T:
            return
        if k.get("id") in TOWN_TIDS:
            del k["id"]
        if type == TOWN.SIGNAL_T and w in (THEN, BEFORE):
            type = SIGNAL_OUT_T
        if type == TOWN.TOWN_CLOCK_T and w in (THEN, BEFORE, NOW):
            type = MAP30_CLOCK_T                # (its hour: 0 THEN's 3.30, 1 BEFORE's 11.40, 2 NOW stopped at 11.45: task
            k["args"] = ({THEN: 0, BEFORE: 1, NOW: 2}[w], *tuple(k.get("args", ()))[1:])     # map30-street)
        m.thing(*self.cp.P((x, y)), type, **k)


def stand_in(cp):
    """What the town module takes from MAP29's module (map_secondfix_town.build(M)), for the copy cp."""
    tm = TownMap(cp)

    def cut_line(a, b, **k):
        tm.cut(a, b)
        tm.line(a, b, **k)

    def front(x, y1, y2, tex, windows=(), win=None):         # (map_secondfix.front, with no windows here)
        assert not windows
        cut_line((x, y1), (x, y2), mid=tex)

    def pools(spots, base, box):                              # (map_return_square.pools)
        out = []
        for d, up in POOLS:
            for x, y in spots:
                a, b, c, e = max(x - d, box[0]), max(y - d, box[1]), min(x + d, box[2]), min(y + d, box[3])
                if a < c and b < e:
                    out.append(((a, b, c, e), dict(light=min(255, base + up))))
        return out

    return types.SimpleNamespace(
        m=tm, GROUND_ONLY=True, WF=WF, EF=EF, STREET_S=STREET_S, SD_FRONT=SD_FRONT, CW=CW, PAVE=PAVE, LT=NIGHT_LT,
        OPEN=dict(ceil=SKY_TOP, ctex="F_SKY1"), LAMP=2028, LAMP_TID=2991,
        STREET_LAMPS=list(STREET_LAMPS) if cp.when == NOW else [], SLABS=MAP29_SLABS,
        ASPHALT=MAP29_ASPHALT, HOUSES_W=HOUSES_W, HOUSES_E=HOUSES_E, H4=types.SimpleNamespace(YARD=dict(ftex=SETTS)),
        BULKHEAD_T=20578, cut_line=cut_line, front=front, pools=pools,
        # the store's arcade's gate (map_secondfix_town.other_gate): NOW the bars and MAP08's arcade behind them
        # (tools/other30.py, laid after the town: other30.gate, other30.copy), at the other times its board doors
        OTHER_ARCADE=cp.when == NOW, OTHER_LIGHT=OTHER_LIGHT[cp.when])


# AFTER, taken: the town's names (NOW's, as AFTER wears them) by what each is, to the stretch's Doom name (TAKEN)
def _parts(**by):
    return {n: part for part, names in by.items() for n in names.split()}


TOWN_PARTS = _parts(
    wall="AJ8XS AJ9XS AJ28DKB AJ8K3 AJ4G1 AJ29LB AJ29LC AJ29LW AJ29MW AJ29MA AJ29CB AJ29VB AJ29R3 AJ29NB AJ29BL AJ29FB "
         "AJ29GZ AJYB3 AJYF3 AJYG3 AJYW3 AJYPB3 AJYPD3 AJYR03 AJYSP3",
    window="AJ29R1 AJ29FG AJYBO3",
    door="AJ29LD AJ29LX AJ29LY AJ29R2 AJ29EX AJ29CD AJ22FS",
    facade="AJ29CF AJ29CN AJ29MF AJ29VD AJ29VA AJ29VP AJ29RN",
    bars="AJ29GL AJ29MG AJ29VG AJ29RA",
    trim="AJTRIM AJ28DBN AJ29BK AJ29CQ AJ29FS AJ29FT AJ29HC AJ29IC AJ29KC AJ29PJ AJ29PK AJ29PN AJ29PQ AJ29TB AJ29TS "
         "AJ29TT AJ29WS AJYCS3 AJYSB3 AJYSS3 AJYTT3 AJYSD3 AJYSE3",
    slabs="AJTRIMF AJQPV AJ28DBL AJ29BJ AJ29FU AJ29HD AJ29TP AJ29TQ AJ29WT AJ29RF AJBOARD AJYBF3 AJYFF3 AJYHF3 AJYRG3 "
          "AJYSF3",
    ground="AJQAS AJ4F1",
    soffit="AJ29GF AJ29GY AJ29SM AJYBC3 AJYFC3 AJYFL3 AJYHC3",
    keep="AJFRAME CEIL5_1",
    rail="AJRAIL")
TOWN_PARTS["AJ30BPA"] = "wall"          # frame b's plate AFTER (task map30-then29): taken, the auditorium's wall Doom's
TOWN_PARTS["STONE2"] = "keep"           # the cold store's doorway AFTER (task map30-secrets): Doom's stone already
# the foyer stair's rails taken: Doom's iron bars (the IWAD's MIDBARS3, 64 by 72, standing from each step as the brass
# rail did; task map30-end: until then they kept the town's polished brass in Doom's look)
RAIL_DOOM = "MIDBARS3"
LANE_STRIP = (TOWN.L1[0], WALL[3][0], TOWN.L1[2], WALL[3][1])   # Doom's wall across the lane: R3's, as the street's
TOWN_PARTS[TOWN.OTHER_BOARDS] = "door"  # the store's arcade's gate shut by board doors (task other-one): taken, Doom's
OTHER_BOX = (WF - TOWN.OTHER_REVEAL - TOWN.OTHER_LEAF, TOWN.OTHER_GATE[0], WF, TOWN.OTHER_GATE[1])
# its reveal's light: NOW lit by the street's lamp before it (2072, -1360), by day the street's less a shade
OTHER_LIGHT = {NOW: LOOKS[NOW]["street"] + 26, THEN: LOOKS[THEN]["street"] - 24, BEFORE: LOOKS[BEFORE]["street"] - 24,
               AFTER: LOOKS[AFTER]["street"] - 24}


def doom_name(n, region):
    """Name n (a texture or flat of the south ground AFTER) in region n's look taken; None: it stays."""
    if n in ("F_SKY1", "-", None) or n == DOOM_WALL:
        return None
    part = TOWN_PARTS.get(n)
    assert part, f"the south ground AFTER: {n} has no part in TOWN_PARTS"
    if part == "keep":
        return None
    if part == "rail":
        return RAIL_DOOM
    d = TAKEN[region]
    return d.get(part) or d["wall" if part in ("facade", "fence", "bars", "sign") else part]


def names_on_edges(todo):
    """For each sector first..last: the names on its floor, ceiling, walls and the faces on its edges (a line's middle,
    upper and lower, whichever side), so that its look taken names each (leak.zs: a face goes by its owner's look)."""
    vert, horiz = {}, {}
    for key, p in m.lineprops.items():
        if len(key) != 2:
            continue
        a, b = tuple(key)
        nm = {p[k] for k in ("mid", "upper", "lower") if p.get(k)}
        if not nm:
            continue
        if a[0] == b[0]:
            vert.setdefault(a[0], []).append((min(a[1], b[1]), max(a[1], b[1]), nm))
        elif a[1] == b[1]:
            horiz.setdefault(a[1], []).append((min(a[0], b[0]), max(a[0], b[0]), nm))
    out = {}
    for i in todo:
        s, poly = m.sectors[i], m.polys[i]
        nm = {s["ftex"], s["ctex"], s["wall"], s["side"]}
        for a, b in zip(poly, poly[1:] + poly[:1]):
            if a[0] == b[0]:
                lo, hi, at = min(a[1], b[1]), max(a[1], b[1]), vert.get(a[0], ())
            elif a[1] == b[1]:
                lo, hi, at = min(a[0], b[0]), max(a[0], b[0]), horiz.get(a[1], ())
            else:
                continue
            for u, v, names in at:
                if u < hi and v > lo:
                    nm |= names
        out[i] = nm
    return out


def town_look(names, region, strip=False):
    pairs = sorted((n, doom_name(n, region)) for n in names)
    look = " ".join(f"{n}={d}" for n, d in pairs if d and d != n)
    return (look + " F_SKY1=FLAT1").strip() if strip else look


def town_regions():
    """AFTER: each sector of the south ground, the frames' reveals and recesses AFTER, of its region with its look
    taken; Doom's wall across the lane L1 (LANE_STRIP: its sectors cut out of the lane's)."""
    first, last = TOWN_SECTORS[AFTER]
    dy = t.after.dy
    x1, y1, x2, y2 = LANE_STRIP
    added = []
    for i in range(first, last):                            # the lane's sectors across the strip, cut along it
        poly = m.polys[i]
        bx1, by1 = min(p[0] for p in poly), min(p[1] for p in poly) - dy
        bx2, by2 = max(p[0] for p in poly), max(p[1] for p in poly) - dy
        if not (bx1 >= x1 and bx2 <= x2 and by1 < y2 and by2 > y1):
            continue
        assert len(poly) == 4 and m.sectors[i]["ctex"] == "F_SKY1", ("the lane's strip cuts a sector it cannot", poly)
        cuts = sorted({by1, by2} | {v for v in (y1, y2) if by1 < v < by2})
        pieces = [rect(bx1, a + dy, bx2, b + dy) for a, b in zip(cuts, cuts[1:])]
        m.polys[i] = _clockwise(pieces[0])
        for p in pieces[1:]:
            added.append(m.sector(p, **{k: v for k, v in m.sectors[i].items() if k != "raw"}, raw=dict(m.sectors[i]["raw"])))
    todo = list(range(first, last)) + added
    todo += [FRAME_REVEALS[AFTER, n] for n in (FRAME_B, FRAME_C)]
    recess = {}
    for n in (FRAME_B, FRAME_C):
        a, b = FRAME_RECESSES[n]
        for i in range(a, b):
            if all(p[1] < AT[1] - OFF // 2 for p in m.polys[i]):
                recess[i] = TAKES[n]
                todo.append(i)
    names = names_on_edges(todo)
    for i in todo:
        s, c = m.sectors[i], middle(m.polys[i])
        c = (c[0], c[1] - dy)
        if i in recess:
            n = recess[i]
        elif inbox(c, TOWN.ARCADE) or inbox(c, TOWN.DOCK_GATE) or (inbox(c, TOWN.L1) and c[1] > L1_N) or \
                inbox(c, OTHER_BOX):            # (the store's arcade's gate: its board doors, on R2's street)
            n = R2
        else:
            n = R3
        strip = inbox(c, LANE_STRIP) and LANE_STRIP[1] < c[1] < LANE_STRIP[3] and i not in recess
        light = TAKEN[n]["light"] if s["ctex"] == "F_SKY1" else ROOM_D_LIGHT + 16
        raw = dict(s["raw"], **leak(n, town_look(names[i], n, strip), light))
        if strip:
            s.update(id=TAG[R3], wall=DOOM_WALL)
            raw.update(heights(ceils=(SKY_TOP, s["floor"]), hold=True))
        s["raw"] = raw


TOWN_SECTORS = {}                       # each copy's sectors of the south ground: (first, last)


def town(cp):
    """The south ground at the copy cp's time, and MAP30's changes to it: the dock's gate shut (its leaves across the
    lane, not folded back)."""
    first = len(m.sectors)
    TOWN.build(stand_in(cp))
    for i in range(first, len(m.sectors)):                  # the leaves folded back: the lane's ground
        bb = [p - d for p, d in zip(min(m.polys[i]) + max(m.polys[i]), (cp.dx, cp.dy, cp.dx, cp.dy))]
        if tuple(bb) in [tuple(g) for g in TOWN.GATE_LEAVES]:
            m.sectors[i].update(floor=0, ftex=SETTS, side=m.sectors[i]["wall"])
    g = TOWN.DOCK_GATE
    cp.line((g[0], g[1]), (g[2], g[1]), mid=GATE_SHUT, midboth=True, blocking=True, dontpegbottom=True)
    cp.line((g[0], g[3]), (g[2], g[3]), mid=DARK)
    cold_store(cp, first)
    TOWN_SECTORS[cp.when] = (first, len(m.sectors))


# The cold store's secret (task map30-secrets, 2026-12-19; PLAN.md, "MAP30: the secrets, as designed"): the module's cold
# store (map_secondfix_town: COLD, its door COLD_DOOR on the hall's side) built inside at BEFORE, THEN and NOW as MAP29's
# town builds it, without the stray place and without MAP29's door rule (USE from inside): its walls, drain, rail and
# hooks, caged lamp. BEFORE bare (new), THEN MAP29's (stacked ice, crates, the soul sphere on a block of ice, the ground
# before it the secret: COLD_SECRET), NOW nothing in it, dark, forty years on (gfx_asyouwere: AJ30CIN, AJ30CEN). Its door
# a long cause BEFORE (its latch: a lever on the hall's side west of the door, live BEFORE, dead THEN and NOW): pulled,
# the door stands open BEFORE, THEN and NOW (the door's sectors at those times tagged COLD_TAG, its heights); pulled back,
# shut at all three. Its line on the hall's side blocks monsters (none walks in to be shut in). AFTER nothing inside, the
# doorway Doom's stone. Over the door at the three times the plate COLD STORE / KEEP THIS DOOR SHUT (Map30ColdPlate)
COLD_TAG, COLD_CAUSE = 3410, 3411       # the door's sectors (BEFORE, THEN, NOW: moreids); the latch's cause (tid)
COLD_OPEN = TOWN.HALL_FLOOR + TOWN.COLD_CEIL - 4        # the door up (as MAP29's Door_Open leaves it)
COLD_LATCH = ((3024, TOWN.COLD_BOX[3]), (3088, TOWN.COLD_BOX[3]))    # on the hall's side, west of the door
COLD_PLATE_T = 20702                    # map30.zs Map30ColdPlate
COLD_PLATE = (3112, TOWN.COLD_BOX[3] + 1, 144)  # its foot's middle, its height over the hall's floor (186 by 52)
COLD_LIGHT_NOW = 96                     # NOW its lamp gone, dark
COLD_LOOK = {BEFORE: dict(wall=TOWN.COLD_IN, door=TOWN.COLD_DOOR_IN),
             THEN: dict(wall=TOWN.COLD_IN, door=TOWN.COLD_DOOR_IN),
             NOW: dict(wall="AJ30CIN", door="AJ30CEN")}
COLD_RAIL_K = 4                         # the rail's control sector: the module's own slot for it (map_secondfix_town)
# THEN's secret: the ground before the block of ice across the store's walkable width (east of the crates along the
# west wall, under the rail's south edge): every way from the door to the soul sphere crosses it (one sector: no other
# feature cuts it). Not MAP29's COLD_SECRET (the ground before MAP29's stray place, away from the prize)
COLD_SECRET = (TOWN.COLD_CRATES[0][0][2], TOWN.COLD_PRIZE_BLOCK[3], TOWN.COLD[2], TOWN.COLD_RAIL[1])   # x 3008..3200,
#                                                                                                  y -3648..-3624


def cold_store(cp, first):
    w = cp.when
    c1, cy1, c2, cy2 = TOWN.COLD_DOOR
    door = [i for i in range(first, len(m.sectors))
            if (min(m.polys[i]), max(m.polys[i])) == (cp.P((c1, cy1)), cp.P((c2, cy2)))]
    assert len(door) == 1, door
    if w == AFTER:                      # the doorway Doom's stone
        cp.line((c1, cy2), (c2, cy2), upper="STONE2")
        return
    m.sectors[door[0]]["raw"].update(moreids=str(COLD_TAG), **heights(ceils=(TOWN.HALL_FLOOR, COLD_OPEN), hold=True))
    cp.line((c1, cy2), (c2, cy2), blockmonsters=True)
    look = COLD_LOOK[w]
    x1, y1, x2, y2 = TOWN.COLD
    floor, ceil = TOWN.HALL_FLOOR, TOWN.HALL_FLOOR + TOWN.COLD_CEIL
    light = COLD_LIGHT_NOW if w == NOW else town_light(w, dict(light=TOWN.LIGHT["cold"]), rect(*TOWN.COLD))

    def body(b, top, side, ftex="AJTRIMF", **k):
        return (b, dict(floor=top, side=side, ftex=ftex, **k))
    feats = [(TOWN.COLD_DRAIN, dict(ftex="AJ29K2"))]
    if w == THEN:
        feats += [body(b, floor + h, "AJ29KI", ftex="AJ29KJ") for b, h in TOWN.COLD_ICE]
        feats += [body(b, floor + h, "AJ29KC", ftex="AJBOARD") for b, h in TOWN.COLD_CRATES]
        feats.append(body(TOWN.COLD_PRIZE_BLOCK, floor + 20, "AJ29KI", ftex="AJ29KJ", light=light + 24))
        feats.append((COLD_SECRET, dict(special=1024)))
    rail = TOWN.RAIL_TAG + TOWN_STEP * ajarthen.ID_STEP[w]
    r1, r2, r3, r4 = TOWN.COLD_RAIL
    rm = (r2 + r4) // 2
    if w != NOW:                        # the rail and its hooks (NOW taken down with the rest)
        feats += [((r1, r2, r3, rm), dict(id=rail)), ((r1, rm, r3, r4), dict(id=rail))]
    ajarmap.shaped(cp, TOWN.COLD, feats, floor=floor, ceil=ceil, light=light, wall=look["wall"], ftex="AJ29K1",
                   ctex="AJTRIMF")
    cp.line((c1, y2), (c2, y2), upper=look["door"])
    if w != NOW:
        cp.line((r1, rm), (r3, rm), mid="AJ29KH", whole=(cp.P((r1, rm)), cp.P((r3, rm))))
        k = TOWN.CONTROL_X + 96 * COLD_RAIL_K
        c = (k, -3300, k + 64, -3236)
        cp.sector(rect(*c), floor=ceil - 24, ceil=ceil - 18, light=NIGHT_LT,
                  wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
        cp.line((c[0], c[1]), (c[0], c[3]), special=160, args=(rail, 1, 1, 255), dontdraw=True, mid="AJTRIM")
        for p, q in (((c[0], c[3]), (c[2], c[3])), ((c[2], c[3]), (c[2], c[1])), ((c[2], c[1]), (c[0], c[1]))):
            cp.line(p, q, dontdraw=True)
        cp.thing(TOWN.CAGE_LAMP["x"], TOWN.CAGE_LAMP["y"], TOWN.CAGE_LAMP_T, angle=TOWN.CAGE_LAMP["angle"],
                 height=TOWN.CAGE_LAMP["height"])
    if w == THEN:
        bx1, by1, bx2, by2 = TOWN.COLD_PRIZE_BLOCK
        cp.thing((bx1 + bx2) // 2, (by1 + by2) // 2, 2013)      # the soul sphere on its block of ice
    px, py, ph = COLD_PLATE
    cp.thing(px, py, COLD_PLATE_T, angle=90, height=ph, args=(int(w == NOW),))


# =================================================================================================================
# BUILD
# =================================================================================================================
import sys                                      # noqa: E402
import site30                                   # noqa: E402  (BEFORE: the safe deposit a building site)
for _cp in t.copies:
    square(_cp)
    told(_cp)
    bus(_cp)
    street(_cp)
    site30.site(_cp, sys.modules[__name__])    # BEFORE: the safe deposit a building site (tools/site30.py)
    town(_cp)
doorways()
# the store's arcade's gate NOW: the bars, MAP08's arcade behind them by a portal onto a copy off the plan (tools/other30.py)
import other30                                  # noqa: E402
other30.gate(t.now, OTHER_LIGHT[NOW], GATE_BARS)
other30.copy(m)
# the kiosk's shutter (kiosk()): its cause THEN in the shut kiosk (MAP22's), its handle on its front, the paper's piece
t.cause(1824, 16, KIOSK_CAUSE, 2, tag=KIOSK_TAG, start=0)
t.lever(*KIOSK_HANDLE, KIOSK_CAUSE, foot=False, tex={NOW: "AJ22KLN", THEN: "AJ22KL"})
# the cold store's latch (cold_store()): its cause BEFORE in the store, its lever on the hall's side west of the door
t.cause(3120, -3660, COLD_CAUSE, 2, tag=COLD_TAG, start=0, when=BEFORE)
t.lever(*COLD_LATCH, COLD_CAUSE, when=BEFORE)
# the bus a block (task map30-square2): its body and the door rooms' heads at each time, once every room in it is made
BUS_HEAD_TAG, BUS_CONTROL = 3080, (-1200, -400)
_tag = BUS_HEAD_TAG
for _k, _cp in enumerate(t.copies):
    _tag = ajarmap.bus_body(m, *_cp.P((BUS_X, BUS_Y)), sky=SKY_TOP, tag=_tag, control=(BUS_CONTROL[0] + 96 * _k, BUS_CONTROL[1]),
                            livery=LOOKS[_cp.when]["bus"])
for _a, _b, _props in SHUT_BACKS:       # the shut places' backs (shut_place)
    m.line(_a, _b, **_props)
assert _tag <= 3100, _tag            # (3080..3099 free: no other sector tag of MAP30 there)
rooms()
# the frames: a in the square's pier; b in the picture house's auditorium (its south wall, the lowest tier, facing north
# onto the side aisle), c in the market hall's east wall under the clock (facing west); b and c each behind a reveal of
# the room it stands in
for _cp in t.copies:
    _w = _cp.when
    FRAME_REVEALS[_w, FRAME_B] = reveal(_cp, *FRAME_B_WALL, (0, -1), 0, town_tex(_w, TOWN.CIN["G"]), TOWN.LIGHT["aud"] - 16)
    FRAME_REVEALS[_w, FRAME_C] = reveal(_cp, *FRAME_C_WALL, (1, 0), TOWN.HALL_FLOOR, TOWN.MKT_WALL,
                                        town_light(_w, dict(light=TOWN.LIGHT["market"] - 16), FRAME_C_WALL))
# frame b takes YELLOW and no other door THEN, NOW and AFTER (task map30-then29: MAP29's bay, fitted for YELLOW from the
# night of the 13th on, its plate beside it; here the rule every brass frame of the rooms has: only=5, no way out); BEFORE
# the fitters have not been there yet: any door, no plate
B_YELLOW = (THEN, NOW, AFTER)
B_ONLY = {"now" if w == NOW else "then" if w == THEN else "after": dict(only=5, home=t.by[w].far_line(YELLOW))
          for w in B_YELLOW}
for _n, (_a, _b, _out, _f) in FRAMES.items():
    _k = len(m.sectors)
    t.frame(_a, _b, _out, _n, _f, **(B_ONLY if _n == FRAME_B else {}), before=ajarmap.RAW_FRAME)     # (BEFORE: timber)
    FRAME_RECESSES[_n] = (_k, len(m.sectors))       # AFTER its recess is of the stretch it takes (b, c: town_regions,
    if _n == FRAME_A:                               # with the look of the room they stand in)
        region_of(_k, TAKES[_n])

# frame b's brass plate on the auditorium's wall west of it, where MAP29 has it (map_secondfix_v4.frame_b, ajarmap._plate):
# THEN MAP29's own (AJ29B4P, on the THEN auditorium's wall AJYG1), NOW forty years on (AJ30BPN on cinema look 3's wall,
# gfx_asyouwere.plate_b), AFTER eighty (AJ30BPA on AFTER's wall AJ30AYG, gfx_after30.plate_b; taken Doom's: TOWN_PARTS)
FRAME_B_PLATE = {THEN: "AJ29B4P", NOW: "AJ30BPN", AFTER: "AJ30BPA"}
for _w, _tex in FRAME_B_PLATE.items():
    ajarmap._plate(t.by[_w], *FRAME_B_WALL, -1, _tex)

# the doors, hung at the start
ajarmap.door(m, BLUE, *t.now.P((1952, 136)), frame=FRAME_A)                          # D1, NOW in a
ajarmap.door(m, YELLOW, *t.then.P(DOOR_B_AT), frame=FRAME_B + STEP[THEN])            # D2, THEN in b
ajarmap.door(m, PINK, *t.before.P(DOOR_C_AT), frame=FRAME_C + STEP[BEFORE])          # D3, BEFORE in c

# AFTER: the south ground's regions (R2 the arcade and the lane north of L1_N, R3 the rest), Doom's wall across the
# lane (R3's, as the street's strip), and every new sector's look taken (town_regions)
town_regions()

# AFTER: the tenants (Doom's commonest), the regions, limbo, the player
TENANTS = {R1: ((2200, -600, 3001), (2260, -900, 3004), (2160, -380, 3001)),
           R2: ((2200, -1400, 3001), (2280, -1650, 9)),
           R3: ((2200, -2300, 3001), (2280, -2650, 3004)),
           X1: ((2600, -40, 3001), (2720, -220, 3001), (2740, -40, 3004)),
           X2: ((2640, -800, 3001), (2780, -980, 3001)),
           X3: ((2640, -1500, 3001), (2800, -1720, 9))}
for _n, _spots in TENANTS.items():
    for _x, _y, _kind in _spots:
        t.after.thing(_x, _y, _kind, angle=90, id=DOOMS, skill=1)
REGION_AT = {R1: (2224, -700), R2: (2224, -1450), R3: (2224, -2400)}
for _n, (_x, _y) in REGION_AT.items():
    t.region(_n, _x, _y, tag=TAG[_n], when=AFTER)
for _n, (_x1, _y1, _x2, _y2) in ROOM.items():
    t.region(_n, (_x1 + _x2) / 2, (_y1 + _y2) / 2, source=True, when=AFTER)
t.limbo(LIMBO, when=AFTER, floor=0, ceil=128, **TRIM)
t.after.thing(START[0], START[1], 1, angle=START[2])
t.after.thing(2440, 536, 2001)                  # a shotgun and two boxes of shells by him
t.after.thing(2440, 600, 2049)
t.after.thing(2440, 568, 2049)

# =================================================================================================================
# THE END (tools/ajarend.py; made after the town's doors: see the head of this file)
# =================================================================================================================
E.true_map01(m)                                 # NOW, MAP01's own place
E.old_hall(m, *t.after.P(OLD_HALL))             # AFTER, behind the safe deposit's front; its breach at x 2672..2688
import places30                                 # noqa: E402  (the theatre and the hotel AFTER, the ways to them)
PLACES = places30.build(m, t.after.P)
E.old_cell(m, *OLD)
E.watched(m, *WATCH)
E.night(m, *NIGHT_AT)
for _p in SLAMS:
    E.slam(m, *t.after.P(_p))

# =================================================================================================================
# COMPANY AND FIGHTS (task map30-company, 2026-12-13; PLAN.md, "MAP30: company and fights, as designed: Doom thins as
# he goes back"). NOW and THEN Doom's, by line: each monster and each ambusher carries its company's thing id, the line
# it came by (COMPANY_TIDS: YELLOW's NOW, PINK's NOW, PINK's THEN). While that line's old door does not hang in its
# frame at that time (b 106 NOW, c 107 NOW, c 127 THEN) the company is away (src/zscript/map30.zs Map30Company: its
# living in the leak's limbo, its corpses and drops hidden, its ambushers not coming). BEFORE nobody; AFTER as built
# (the leak's tenants above). Made after the end's things, so that the true MAP01's company keeps its thinning by kind.
# Every place in NOW's coordinates; (kind, x, y, angle, deaf): deaf, the monster wakes only by sight (UDMF ambush:
# Doom's deaf monsters), and the doors' sight (enemies.zs AjarSense) wakes it as any. Monsters carry no skill= (Doom's
# own thinning by kind, udmf._skills); ambushers ajarmap.ambush's.
# Supplies: plain Doom pick-ups, the town's (no tid), the same on every skill. THEN and BEFORE the town's own come back by
# time in the stand-in (TownMap: the market's first-aid post open, its two medikits, THEN and BEFORE; the foyer's fire
# point broken open with its berserk pack THEN only).
# =================================================================================================================
COMPANY_TIDS = {"YELLOW NOW": 3310, "PINK NOW": 3311, "PINK THEN": 3312}
COMPANY_FRAMES = {"YELLOW NOW": FRAME_B, "PINK NOW": FRAME_C, "PINK THEN": FRAME_C + STEP[THEN]}     # its line's frame
DEAF, AWAKE = True, False
# NOW, the night: (place, line, necessary way, [(kind, x, y, angle, deaf)])
COMPANY_NOW = [
    ("greeting", "YELLOW NOW", True,             # X1: they see him through BLUE from the square, out by BLUE
     [(3001, 2580, -60, 180, DEAF), (3001, 2580, -200, 180, DEAF), (3001, 2640, -128, 180, DEAF)]),
    ("exchange", "YELLOW NOW", True,             # R1 under X2's way out and round the porch: not deaf
     [(3004, 2370, -990, 90, AWAKE), (3004, 2370, -1040, 90, AWAKE), (9, 2290, -990, 90, AWAKE), (9, 2290, -880, 90, AWAKE),
      (3001, 2380, -850, 90, AWAKE), (3001, 2360, -790, 90, AWAKE)]),
    ("archway", "PINK NOW", True,                # R2 under X3's way out, by the archway and the arcade's mouth
     [(66, 2360, -1620, 90, DEAF), (3001, 2300, -1660, 90, DEAF), (3001, 2370, -1540, 90, DEAF), (3001, 2160, -1300, 90, DEAF),
      (65, 2370, -1240, 90, DEAF), (65, 2090, -1520, 90, DEAF)]),
    ("arcade", "PINK NOW", False,                # the second way: two spectres in the arcade
     [(58, 1720, -1712, 0, DEAF), (58, 1900, -1712, 0, DEAF)]),
    ("lane", "YELLOW NOW", False,                # L1, and the back exit in L3: their backs to L3's approach
     [(3001, 1496, -2426, 90, DEAF), (3001, 1496, -2126, 90, DEAF),
      (3004, 1010, -3560, 270, DEAF), (3004, 1066, -3560, 270, DEAF), (9, 1040, -3500, 270, DEAF)]),
    ("site", "PINK NOW", True,                   # R3's north part, by the hoarding and the safe deposit's front
     [(69, 2224, -2150, 90, DEAF), (3002, 2160, -2000, 90, DEAF), (3002, 2290, -2050, 90, DEAF),
      (3001, 2090, -2200, 90, DEAF), (3001, 2440, -2250, 90, DEAF)]),     # (at -2150 until task map30-street: in the porch's second pier)
    ("cacodemons", "PINK NOW", True,             # high over the street's south end, from the viaduct's end
     [(3005, 2176, -3760, 90, DEAF), (3005, 2272, -3760, 90, DEAF), (3005, 2224, -3680, 90, DEAF)]),
    ("market", "PINK NOW", False,                # the hall: those by the gateways see him at the Palace's front
     [(3001, 2460, -3550, 180, DEAF), (3001, 2460, -3296, 180, DEAF), (3001, 2780, -3312, 180, DEAF),
      (3001, 2980, -3312, 180, DEAF), (3001, 3160, -3540, 180, DEAF),
      (9, 2560, -3440, 180, DEAF), (9, 2980, -3536, 180, DEAF), (9, 2480, -3424, 180, DEAF),
      (65, 2880, -3420, 180, DEAF), (65, 2880, -3230, 180, DEAF),
      (3002, 2700, -3536, 180, DEAF), (3002, 2900, -3700, 180, DEAF), (3002, 2700, -3152, 180, DEAF),
      (69, 2560, -3700, 180, DEAF), (69, 3000, -3152, 180, DEAF),
      (3003, 3140, -3424, 180, DEAF)]),          # the baron under the clock, before frame c
    ("X3", "PINK NOW", False,                    # out by c when he is in the market
     [(66, 2650, -1520, 270, DEAF), (66, 2780, -1530, 270, DEAF), (3001, 2640, -1600, 270, DEAF),
      (3001, 2800, -1610, 270, DEAF)]),
    ("foyer", "YELLOW NOW", True,
     [(9, 1960, -3480, 0, DEAF), (9, 1960, -3220, 0, DEAF), (3001, 1850, -3510, 0, DEAF), (3001, 1850, -3200, 0, DEAF)]),
    ("auditorium", "YELLOW NOW", True,           # the dark rows, watching the screen; two imps on the top tier
     [(58, 1312, -3472, 180, DEAF), (58, 1408, -3408, 180, DEAF), (58, 1504, -3472, 180, DEAF),
      (58, 1312, -3216, 180, DEAF), (58, 1408, -3280, 180, DEAF),
      (3001, 1608, -3440, 180, DEAF), (3001, 1608, -3250, 180, DEAF)]),
    ("X2", "YELLOW NOW", True,                   # out by b when he is in the auditorium's aisle
     [(3001, 2620, -800, 180, DEAF), (3001, 2600, -960, 180, DEAF), (3001, 2780, -880, 180, DEAF),
      (69, 2700, -800, 180, DEAF), (69, 2740, -960, 180, DEAF), (66, 2780, -800, 180, DEAF), (66, 2670, -960, 180, DEAF)]),
]
# NOW: BLUE first taken (YELLOW's line): ambushers in the night room's hall (out by its mouth into the forecourt and
# through the gateway at him) and in X1 (a 48 drop out of it: they wait for him there), unseen from the square
BLUE_TAKEN = [(3002, 2432, -320), (9, 2484, -346), (9, 2484, -294), (65, 2536, -346), (3001, 2536, -294),     # the hall
              (3002, 2760, -50), (9, 2690, -40), (9, 2770, -210), (3001, 2700, -128), (3001, 2630, -230)]   # X1
# THEN, by day: all PINK's (ten years)
COMPANY_THEN = [
    ("first out", "PINK THEN", True, [(3001, 2360, -1620, 90, AWAKE), (3001, 2300, -1560, 90, AWAKE)]),     # R2
    ("market", "PINK THEN", True,
     [(3001, 2780, -3312, 180, DEAF), (3001, 2980, -3312, 180, DEAF), (3001, 2700, -3536, 180, DEAF),
      (3001, 2880, -3420, 180, DEAF), (3002, 2700, -3152, 180, DEAF), (3002, 2900, -3700, 180, DEAF),
      (69, 3140, -3424, 180, DEAF)]),           # the hell knight by the clock
    ("X3", "PINK THEN", True, [(3001, 2640, -1600, 270, DEAF), (3001, 2800, -1610, 270, DEAF), (66, 2720, -1520, 270, DEAF)]),
]
# THEN: YELLOW first taken (PINK's line): ambushers just inside the market's gateways; across the street into the
# Palace's foyer as he carries YELLOW out
YELLOW_TAKEN = [(9, 2450, -3580), (3001, 2450, -3524), (65, 2500, -3552),     # the south gateway
                (9, 2450, -3330), (3001, 2450, -3270), (3001, 2500, -3300)]   # the north gateway
CACO_HEIGHT = {(2176, -3760): 192, (2272, -3760): 192, (2224, -3680): 224}
# Supplies: (kind, x, y, place, necessary way). NOW: the night's, the market's prize and the lane's not on the
# necessary way; THEN and BEFORE the town's own by day (the stand-in) and THEN's two
SHELLS, SHELL_BOX, CLIP, AMMO_BOX = 2008, 2049, 2007, 2048
STIM, MEDIKIT, GREEN, BLUE_ARMOUR, BACKPACK = 2011, 2012, 2018, 2019, 8
SUPPLIES_NOW = [
    (SHELL_BOX, 2440, 600, "shelter", True), (STIM, 2470, 600, "shelter", True), (STIM, 2470, 570, "shelter", True),
    (2002, 2104, -30, "forecourt", True), (AMMO_BOX, 2140, -30, "forecourt", True), (GREEN, 2288, -125, "forecourt", True),
    (82, 2410, -840, "porch", True), (SHELLS, 2410, -872, "porch", True), (MEDIKIT, 2410, -808, "porch", True),
    (SHELLS, 2424, -1250, "archway", True), (CLIP, 2424, -1226, "archway", True), (MEDIKIT, 2424, -1202, "archway", True),
    (SHELLS, 2070, -2050, "hoarding", True), (STIM, 2070, -2100, "hoarding", True), (STIM, 2070, -2140, "hoarding", True),
    (MEDIKIT, 2080, -3300, "canopy", True), (MEDIKIT, 2080, -3380, "canopy", True), (SHELLS, 2100, -3240, "canopy", True),
    (CLIP, 2100, -3440, "canopy", True),
    (SHELLS, 1840, -3540, "foyer", True), (MEDIKIT, 1840, -3150, "foyer", True),
    (SHELLS, 1610, -3340, "auditorium", True), (MEDIKIT, 1180, -3530, "auditorium", True), (CLIP, 1260, -3530, "auditorium", True),
    (AMMO_BOX, 1080, -3520, "lane", False), (STIM, 1000, -3500, "lane", False), (STIM, 1000, -3530, "lane", False),
    (SHELLS, 1800, -1676, "lane", False),
    (2003, 3190, -3470, "market", False), (2046, 3190, -3380, "market", False), (2046, 3190, -3350, "market", False),
    (BLUE_ARMOUR, 2938, -3424, "market", False), (BACKPACK, 3180, -3560, "market", False),
    (SHELL_BOX, 3180, -3300, "market", False), (SHELL_BOX, 3150, -3300, "market", False), (AMMO_BOX, 3180, -3270, "market", False),
    (MEDIKIT, 3130, -3150, "market", False), (MEDIKIT, 3160, -3150, "market", False), (MEDIKIT, 3190, -3150, "market", False),
]
SUPPLIES_THEN = [(SHELL_BOX, 1840, -3540, "foyer", True), (AMMO_BOX, 3094, -3424, "scales", True), (CLIP, 3094, -3448, "scales", True),
                 (CLIP, 3094, -3400, "scales", True), (CLIP, 3094, -3376, "scales", True)]   # (the scales' stall: 10 in from
# its east edge, reached from the clock's aisle)
COMPANY_THINGS = []                     # (index in m.things, time, line or None, place, necessary way): for the tests' notes
SUPPLY_THINGS = []                      # ... and the reckoning ($S's script: budget.reckon by time)


def company():
    for when, table in ((NOW, COMPANY_NOW), (THEN, COMPANY_THEN)):
        cp = t.by[when]
        for place, line, need, spots in table:
            for kind, x, y, angle, deaf in spots:
                k = dict(angle=angle, id=COMPANY_TIDS[line])
                if deaf:
                    k["ambush"] = True
                if (x, y) in CACO_HEIGHT:
                    k["height"] = CACO_HEIGHT[x, y]
                COMPANY_THINGS.append((len(m.things), when, line, place, need))
                cp.thing(x, y, kind, **k)
    for when, cause, line, spots in ((NOW, 10 + BLUE, "YELLOW NOW", BLUE_TAKEN), (THEN, 10 + YELLOW, "PINK THEN", YELLOW_TAKEN)):
        cp = t.by[when]
        for kind, x, y in spots:
            i = len(m.things)
            ajarmap.ambush(m, cause, kind, cp.P((x, y)), angle=180 if when == THEN else 90)
            m.things[i]["id"] = COMPANY_TIDS[line]           # its company's: what comes of it is that company's (map30.zs)
            COMPANY_THINGS.append((i, when, line, "BLUE taken" if when == NOW else "YELLOW taken", True))
    for when, table in ((NOW, SUPPLIES_NOW), (THEN, SUPPLIES_THEN)):
        for kind, x, y, place, need in table:
            SUPPLY_THINGS.append((len(m.things), when, place, need))
            t.by[when].thing(x, y, kind)
    # the ids are MAP30's alone: no other thing, line or sector has them
    tids = set(COMPANY_TIDS.values())
    other = [th for th in m.things if th.get("id") in tids and th not in [m.things[i] for i, *_ in COMPANY_THINGS]]
    lids = {p.get("id") for p in m.lineprops.values()} | {s["id"] for s in m.sectors}
    assert not other and not tids & lids, ("MAP30's company ids are taken", other, tids & lids)
    kinds = {th["type"] if th["type"] != ajarmap.AMBUSH_T else th["args"][1] for th in (m.things[i] for i, *_ in COMPANY_THINGS)}
    assert kinds <= {3004, 9, 65, 3001, 3002, 58, 3006, 3005, 69, 3003, 66}, kinds   # what fits a door (the flood's kinds)


company()
places30.company(m, t.after.P)          # the theatre's and the hotel's AFTER (after the town's: its thinning as it was)
# (task map30-street) nothing of NOW's or THEN's stands in the porch's piers or the wicket, or within 32 of a pier's face
for _cp in (t.now, t.then):
    for _y1, _y2 in SD_PIERS + (SD_WICKET,):
        _bx = (_cp.P((SD_PIER_X - 32, _y1 - 32)), _cp.P((SD_FRONT + 16, _y2 + 32)))
        _in = [th for th in m.things if _bx[0][0] < th["x"] < _bx[1][0] and _bx[0][1] < th["y"] < _bx[1][1]
               and th["type"] not in (BOARD_T, PORCH_CLOCK_T)]
        assert not _in, _in

# =================================================================================================================
# THEN AS MAP29 LEAVES IT (task map30-then29, 2026-12-16; PLAN.md, "Handed over (2026-12-14)", stage 4, and "Stage 4 as
# built"): MAP30's THEN is the afternoon of MAP29's day. Frame b's plate and its rule (above, with the frames), the
# street's lamps (STREET_LAMPS), the fitters' yard's roof at X3's way out (yard_roof) and the exchange's door
# (porch_door) are laid with their places; here the boards of the ways' hours and the clocks.
# =================================================================================================================
import map_secondfix_v4 as V4           # noqa: E402  (its tables only: it lays nothing when imported)
# the hours' boards THEN, MAP29's at MAP29's places (V4.HOURS_BOARDS: the Palace's front, the yard's on the parapet
# south of the archway, the market's at either end of its front): map29.zs Map29Hours, a wall sprite (nothing of
# MAP29's handler is needed); NOW forty years on they are gone, BEFORE not yet up (the fitters' night was the 13th)
for _x, _y, _a, _h, _kind in V4.HOURS_BOARDS:
    t.then.thing(_x, _y, V4.HOURS_T, angle=_a, height=_h, args=(_kind,))
# the clocks THEN at one afternoon hour, THEN_HOUR (the Palace's matinee on): the stop's post in the square and the
# street clock's post by the gate (town.zs AjarTownStand args[0] STAND_THEN: look 1's post, AJJSL0) and the market
# hall's clock (MAP30_CLOCK_T, map30.zs Map30Clock: MAP29's face, AJ3ZA0; TownMap.thing). Until then 11.40 (MAP22's
# THEN, gfx_clock.GOING) and the market's at MAP29's 23.50. BEFORE, another day, the posts keep 11.40 and the market's
# clock goes with them (its args[0] 1; MAP29's 23.50 was the night's).
THEN_HOUR = (15, 30)
STAND_THEN = 6
_lo, _hi = t.then.dy - OFF // 2, t.then.dy + OFF // 2
_stands = [th for th in m.things if th["type"] == 20222 and _lo < th["y"] < _hi]
assert len(_stands) == 2 and all(tuple(th["args"]) == (LOOKS[THEN]["stand"],) for th in _stands), _stands
for _th in _stands:
    _th["args"] = (STAND_THEN,)
assert [th["type"] for th in m.things if _lo < th["y"] < _hi].count(MAP30_CLOCK_T) == 1

# =================================================================================================================
# HOUSES ROUND THE SQUARE (task map30-square, 2026-12-12: Vadim of the first version's square, "city looks completely
# wrong", and of its mend by MAP22's way, the town seen only through the gateway: "no it's wrong (in map22 too). It
# should be done as in map29"). MAP29's THE SKY OVER THE SQUARE: HOUSES (tools/map_secondfix.py raise_square_sky,
# houses, sky_rule), at each of the four times. The square, its pockets, strips and lane are laid under the low sky;
# here every open-air sector of them goes up to the street's sky (512), and along each of their edges that has no open
# ground at 512 beyond it a closing strip RING deep keeps the low sky (144), so that every wall still ends at 144 with
# the sky over it. A front that is seen must have its building: on the square's south, east and west sides
# (HOUSES) the closing strips are the houses' feet, no sky (a soffit at 144), and each edge of a foot on open ground
# carries the house's front from 144 to 512 (top-pegged, as over() lays the street's); each house's outer corner is
# closed. Since task map30-square2 (2026-12-12) the bus is a true block (ajarmap.bus_body) and no sky strip stays: the
# houses stand on every side, the lane's north side too, and over the street's mouth none (gate()).
# =================================================================================================================
RING = 8
HOUSE_W = "AJ29QW"                      # MAP29's south houses (gfx_secondfix: the storeys of MAP08's houses, 368 high)
m.align |= {HOUSE_W}
SQUARE_BOX = (1536, GATE_BACK, 2816, LANE[3])   # the square with its pockets, its strips and the lane, and the
                                                # street's mouth before the fence (the returns over its ends) (NOW's)
# the houses: their name, the box in which every closing strip is a house's foot, the front over it (the first box
# that holds a foot names it). West of the street and on the west side one house of MAP29's south front (AJ29QW: no
# shops over a square), on the east side the street's east front (AJ9XS): two buildings round the square's two
# southern corners, the street's mouth between them. Behind the bus (task map30-square2) the west house runs on north
# along the west pocket and the lane's west end, the east house likewise on the east, and the lane's north side is
# the fence alone (task depot-fence: depot_side(); until then the bus depot's street range, task map30-depot, and
# before that one long house in AJ29QW). No sky lower than the street's anywhere in the square's box: every wall is a house's
# foot.
# Since task square-30 (2026-12-13) as MAP22's square THEN (map_dayreturn HOUSES22, square22.HOUSES; PLAN.md, "The
# square with the bus is one place"): the south-west house runs north round the kiosk's canopy (to y 136), the west
# side to the west pocket's south end is the museum (AJ29QM by day, NOW its storeys by the bay: MUSEUM_NOW), round its
# porch (to x 1736), the house beyond it on the west pocket and the lane's west end MAP29's south house.
MUSEUM_NOW = "AJ29QM?"                  # NOW and AFTER the museum's storeys by the bay (square22.MUSEUM_BAYS: AJ29QMN, B, C)
NORTH_BOX = (1536 + RING, LANE_PORCH[1] - RING, 2816 - RING, LANE[3])    # (the depot's range's foot until task
                                                                        # depot-fence: the fence alone since, depot_side)
HOUSES = [("south-west", (1672, GATE_Y, WF, 136), HOUSE_W),               # to the street's west front: its return at x 2048
          ("museum", (1536, GATE_Y, 1736, 664), "AJ29QM"),
          ("west", (1536, 664, 1672, LANE[3]), HOUSE_W),
          ("east", (EF - RING, GATE_Y, 2816, LANE[3]), HOUSES_E)]        # with the shelter (an arcade under it); its
                                                                          # return at y 64 over the fence's east end
BUS_BOX = (BUS_X, BUS_Y, BUS_X + 800, BUS_Y + ajarmap.BUS_H)     # the bus's footprint (a block: ajarmap.bus_body)


def bbox(poly):
    xs, ys = [v[0] for v in poly], [v[1] for v in poly]
    return min(xs), min(ys), max(xs), max(ys)


def is_rect(poly):
    x1, y1, x2, y2 = bbox(poly)
    return {(x1, y1), (x1, y2), (x2, y1), (x2, y2)} <= set(map(tuple, poly)) and \
        all(v[0] in (x1, x2) or v[1] in (y1, y2) for v in poly)


def inside(b, box):
    return box[0] <= b[0] and b[2] <= box[2] and box[1] <= b[1] and b[3] <= box[3]


def at(box, cp):
    return (box[0] + cp.dx, box[1] + cp.dy, box[2] + cp.dx, box[3] + cp.dy)


def open_top(j):
    s = m.sectors[j]
    return s["ctex"] == "F_SKY1" and s["ceil"] == SKY_TOP


def raise_square_sky(cp):
    """The square's open ground (cp's time) up to SKY_TOP, its closing strips RING deep at SKY_LOW (map_secondfix's)."""
    from udmf import _clockwise
    box = at(SQUARE_BOX, cp)
    low = [i for i, s in enumerate(m.sectors) if s["ctex"] == "F_SKY1" and s["ceil"] == SKY_LOW
           and inside(bbox(m.polys[i]), box)]
    for i in low:
        assert is_rect(m.polys[i]), f"MAP30's square: a sector that is not a rectangle {m.polys[i]}"
        m.sectors[i]["ceil"] = SKY_TOP
    on = {}                                 # open ground at SKY_TOP: the edges it lies on, by line
    for j, (poly, s) in enumerate(zip(m.polys, m.sectors)):
        if s["ctex"] != "F_SKY1" or s["ceil"] != SKY_TOP:
            continue
        for a, b in zip(poly, poly[1:] + poly[:1]):
            if a[0] == b[0]:
                on.setdefault(("v", a[0]), []).append((min(a[1], b[1]), max(a[1], b[1]), j))
            elif a[1] == b[1]:
                on.setdefault(("h", a[1]), []).append((min(a[0], b[0]), max(a[0], b[0]), j))

    def gaps(key, s, e, own):
        cov = sorted((max(s, u), min(e, v)) for u, v, j in on.get(key, ()) if j != own and u < e and v > s)
        out, p = [], s
        for u, v in cov:
            if u > p:
                out.append((p, u))
            p = max(p, v)
        if p < e:
            out.append((p, e))
        return out

    n = 0
    for i in low:
        x1, y1, x2, y2 = bbox(m.polys[i])
        rings = [(x1, u, min(x1 + RING, x2), v) for u, v in gaps(("v", x1), y1, y2, i)]
        rings += [(max(x2 - RING, x1), u, x2, v) for u, v in gaps(("v", x2), y1, y2, i)]
        rings += [(u, y1, v, min(y1 + RING, y2)) for u, v in gaps(("h", y1), x1, x2, i)]
        rings += [(u, max(y2 - RING, y1), v, y2) for u, v in gaps(("h", y2), x1, x2, i)]
        if not rings:
            continue
        xs = sorted({x1, x2} | {c for r in rings for c in (r[0], r[2])})
        ys = sorted({y1, y2} | {c for r in rings for c in (r[1], r[3])})
        base, first = dict(m.sectors[i]), True
        for c1, c2 in zip(xs, xs[1:]):          # the first piece takes the sector's own place, the others go at the end
            for d1, d2 in zip(ys, ys[1:]):
                props = dict(base)
                if any(r[0] <= c1 and c2 <= r[2] and r[1] <= d1 and d2 <= r[3] for r in rings):
                    props["ceil"] = SKY_LOW
                    n += 1
                poly = _clockwise([tuple(v) for v in rect(c1, d1, c2, d2)])
                if first:
                    m.polys[i], m.sectors[i], first = poly, props, False
                else:
                    m.polys.append(poly)
                    m.sectors.append(props)
    return len(low), n


def square_rects(cp):
    box = at(SQUARE_BOX, cp)
    return {i: bbox(p) for i, p in enumerate(m.polys) if inside(bbox(p), box)}


def beside(rects, i):
    """What lies across each side of rectangle i: [(side, j, the shared part's ends)] (map_secondfix's)."""
    x1, y1, x2, y2 = rects[i]
    out = []
    for j, (u1, v1, u2, v2) in rects.items():
        if j == i:
            continue
        for hit, mine, lo, hi in ((u2 == x1, "W", max(y1, v1), min(y2, v2)), (u1 == x2, "E", max(y1, v1), min(y2, v2)),
                                  (v2 == y1, "S", max(x1, u1), min(x2, u2)), (v1 == y2, "N", max(x1, u1), min(x2, u2))):
            if hit and lo < hi:
                x = {"W": x1, "E": x2}.get(mine)
                y = {"S": y1, "N": y2}.get(mine)
                out.append((mine, j, ((x, lo), (x, hi)) if x is not None else ((lo, y), (hi, y))))
    return out


def props_at(a, b):
    """The properties the line a-b is written with (udmf Map.parts' props_for)."""
    p = m.lineprops.get(frozenset((a, b)))
    if p is not None:
        return p
    for key, val in m.lineprops.items():
        if ajarmap._on(key, a, b):
            return dict(val, whole=tuple(key)) if val.get("exact") else val
    return {}


def front_over(a, b, tex, cp=None):
    """The front `tex` from a house's foot (144) to the sky's edge (512) on the line a-b, top-pegged. MUSEUM_NOW: the
    museum's storeys NOW, by the bay (square22.MUSEUM_BAYS, counted in MAP22's NOW coordinates as square22's
    front_over: the copy's offset and (2176, 704) taken off), the line cut at every 64."""
    for key in m.lineprops:
        if key != frozenset((a, b)) and len(key) == 2 and all(ajarmap._on(frozenset((a, b)), v, v) for v in key):
            raise ValueError(f"a house's front {a}-{b}: the line {tuple(key)} lies inside it")
    if tex != MUSEUM_NOW:
        m.lineprops[frozenset((a, b))] = dict(props_at(a, b), upper=tex, dontpegtop=True)
        return
    base = props_at(a, b)
    horiz = a[1] == b[1]
    lo, hi = sorted((a[0], b[0]) if horiz else (a[1], b[1]))
    o = cp.dx + 2176 if horiz else cp.dy + 704
    pt = (lambda u: (u, a[1])) if horiz else (lambda u: (a[0], u))
    cuts = sorted({lo, hi} | set(range(lo - lo % 64 + 64, hi, 64)))
    for u, v in zip(cuts, cuts[1:]):
        m.cut(pt(u), pt(v))
        bay = square22.MUSEUM_BAYS[((u - o) // 64) % len(square22.MUSEUM_BAYS)]
        m.lineprops[frozenset((pt(u), pt(v)))] = dict(base, upper=f"AJ29QM{bay}", dontpegtop=True)


def depot_side(cp, tag, control):
    """The lane's north side the fence alone at cp's time (task depot-fence, 2026-12-13: Vadim in MAP22, "Maybe for bus
    depot side just fence will be enough as it was before?", "It's of course for the all maps where we see this place";
    square22, "THE DEPOT'S SIDE OF THE SQUARE"; until then the depot's street range over the lane, task map30-depot):
    behind the fence MAP22's yard as scenery, never entered (square22.standin_yard: its ground at 48, the garage and its
    wings round it, their pictures of cp's time), the depot's wall under the fence to its top under the open sky, the
    gate's leaf and the wicket open to the sky over it; the fence's whole line holds monsters and flyers at any height
    (blockmonsters, blockfloaters); the depot's porch a roof under the open sky (a 3D floor, `tag`). Returns the next
    free tag."""
    L = LOOKS[cp.when]
    day = cp.when in (THEN, BEFORE)
    P = depot_place(cp)
    square22.standin_yard(m, P, t=L["depot"], light=L["light"], floor_flat="AJJ1OC" if day else "AJQOC")
    if cp.when != BEFORE:                                   # (MAP22's THEN and NOW; it hangs there AFTER as well; BEFORE the
        pinkyard22.seen_over_the_fence(m, P, THEN if cp.when == THEN else NOW)       # field trials' crew is not there yet)
    square22.depot_fascia(P, L["lane_fascia"])
    square22.porch_posts(m, P, L["depot"])                 # (task notes-porch-30: its posts under its outer corners)
    square22.roof_over(m, P, square22.DEPOT_PORCH, SHELTER_TOP, square22.FENCE_TOP, tag=tag, control=control,
                       light=L["light"], sides=L["lane_fascia"])
    band, nxt = square22.band(m, P, fence=L["fence"], brick="AJJ1DB0" if day else "AJQB",
                              top="AJJ1OC" if day else "AJQOC", west=HOUSE_W, east=HOUSES_E, t=L["depot"],
                              light=L["light"], leaf=((128, 448, 256, 464),), porch=(416, 512),
                              porch_brick=L["lane_brick"], entered=False, tags=(tag + 1, tag + 3),
                              control=(control[0], control[1] + 96))
    return max(nxt, tag + 1)


def houses(cp):
    """The closing strips in the houses' boxes become their feet (a soffit at SKY_LOW), their outer corners closed,
    and every edge of a foot on open ground at SKY_TOP gets the house's front (map_secondfix's). Returns the feet and
    the fronts."""
    from udmf import _clockwise
    L = LOOKS[cp.when]
    rects = square_rects(cp)
    boxes = [(name, at(box, cp), house_tex(tex, cp)) for name, box, tex in HOUSES]
    foot = {}
    for i, b in rects.items():
        s = m.sectors[i]
        if s["ctex"] == "F_SKY1" and s["ceil"] == SKY_LOW:
            for name, box, tex in boxes:
                if inside(b, box):
                    foot[i] = (name, tex)
                    break
    feet = [rects[i] for i in foot]

    def covered(x1, y1, x2, y2):            # a foot along the whole of this side
        return any(g[0] <= x1 and x2 <= g[2] and g[1] <= y1 and y2 <= g[3] for g in feet)
    corners = []
    for i, house in list(foot.items()):
        x1, y1, x2, y2 = rects[i]
        if x2 - x1 <= RING:
            ends = [((x1, y2, x2, y2 + RING), "EW"), ((x1, y1 - RING, x2, y1), "EW")]
        else:
            ends = [((x2, y1, x2 + RING, y2), "NS"), ((x1 - RING, y1, x1, y2), "NS")]
        for q, across in ends:
            sides = [(q[2], q[1], q[2], q[3]), (q[0], q[1], q[0], q[3])] if across == "EW" else \
                [(q[0], q[3], q[2], q[3]), (q[0], q[1], q[2], q[1])]
            if q[2] - q[0] == RING and q[3] - q[1] == RING and any(covered(*sd) for sd in sides) \
                    and q not in [c for c, h in corners]:
                corners.append((q, house))
    for q, house in corners:
        hits = [j for j, b in rects.items() if open_top(j) and j not in foot and inside(q, b)]
        if not hits:
            continue
        j = hits[0]
        x1, y1, x2, y2 = rects[j]
        xs, ys = sorted({x1, x2, q[0], q[2]}), sorted({y1, y2, q[1], q[3]})
        base, first = dict(m.sectors[j]), True
        for c1, c2 in zip(xs, xs[1:]):
            for d1, d2 in zip(ys, ys[1:]):
                poly = _clockwise([tuple(v) for v in rect(c1, d1, c2, d2)])
                if first:
                    m.polys[j], m.sectors[j], k, first = poly, dict(base), j, False
                else:
                    m.polys.append(poly)
                    m.sectors.append(dict(base))
                    k = len(m.sectors) - 1
                rects[k] = (c1, d1, c2, d2)
                if (c1, d1, c2, d2) == q:
                    foot[k] = house
    for i, (name, tex) in foot.items():
        m.sectors[i].update(ceil=SKY_LOW, ctex=L["soffit"], d_house=name)
    fronts = []
    for i, (name, tex) in sorted(foot.items()):
        for side, j, (a, b) in beside(rects, i):
            if open_top(j):
                front_over(a, b, tex, cp)
                fronts.append((a, b, tex))
    return foot, fronts


def square_pools(cp):
    """NOW the pools of lamplight round every lamp of the square and the lane on the open ground (square22.pools, MAP22
    NOW's: each open-air sector cut along the pools' edges, each piece in a pool lit the square's light + its step,
    never darker than it was; not the bus's strips, lit as the bus's own); the fronts over the ground keep its light
    (square22.front_lights). Returns the pieces lit."""
    base = LOOKS[cp.when]["light"]
    box = at(SQUARE_BOX, cp)
    rings = [((x - d + cp.dx, y - d + cp.dy, x + d + cp.dx, y + d + cp.dy), base + up)
             for d, up in POOLS for x, y in SQUARE_LAMPS + LANE_LAMPS + LANE_LAMPS_MORE]
    todo = [i for i, p in enumerate(m.polys) if open_top(i) and inside(bbox(p), box) and not m.sectors[i].get("d_bus")
            and is_rect(p) and not m.sectors[i].get("d_strip")]
    # (the houses' and the depot's fronts keep the ground's light, square22.pools: its box in MAP22's coordinates)
    keep = square22.front_lights(m, types.SimpleNamespace(dx=cp.dx + SQUARE_BOX[0] - square22.SQUARE_BOX[0],
                                                          dy=cp.dy + SQUARE_BOX[3] - square22.SQUARE_BOX[3]))
    n = 0
    for i in todo:
        x1, y1, x2, y2 = bbox(m.polys[i])
        mine = [(r, lt) for r, lt in rings if r[0] < x2 and r[2] > x1 and r[1] < y2 and r[3] > y1]
        if not mine:
            continue
        xs = sorted({x1, x2} | {c for r, lt in mine for c in (r[0], r[2]) if x1 < c < x2})
        ys = sorted({y1, y2} | {c for r, lt in mine for c in (r[1], r[3]) if y1 < c < y2})

        def mark(c1, d1, c2, d2, props):
            nonlocal n
            lit = [lt for r, lt in mine if r[0] <= c1 and c2 <= r[2] and r[1] <= d1 and d2 <= r[3]]
            if lit and max(lit) > props["light"]:
                props["light"] = min(255, max(lit))
                n += 1
        square22.split_rect(m, i, xs, ys, mark)
    square22.keep_front_lights(m, keep)
    return n


def house_tex(tex, cp):
    """A house's front at cp's time: the museum's storeys NOW and AFTER by the bay (MUSEUM_NOW)."""
    return MUSEUM_NOW if tex == "AJ29QM" and cp.when in (NOW, AFTER) else tex


def museum_covers(a, b):
    """The edge a-b of the museum's foot on open ground is covered end to end by its storeys NOW, top-pegged."""
    horiz = a[1] == b[1]
    c, lo, hi = (a[1], min(a[0], b[0]), max(a[0], b[0])) if horiz else (a[0], min(a[1], b[1]), max(a[1], b[1]))
    got = 0
    for k, v in m.lineprops.items():
        if len(k) != 2:
            continue
        p1, p2 = tuple(k)
        if horiz and p1[1] == p2[1] == c:
            u1, u2 = sorted((p1[0], p2[0]))
        elif not horiz and p1[0] == p2[0] == c:
            u1, u2 = sorted((p1[1], p2[1]))
        else:
            continue
        if min(u2, hi) > max(u1, lo):
            assert v.get("upper") in ("AJ29QMN", "AJ29QMB", "AJ29QMC") and v.get("dontpegtop"), \
                f"MAP30's sky rule: the museum's front at {tuple(k)} is not its storeys NOW ({v})"
            got += min(u2, hi) - max(u1, lo)
    assert got == hi - lo, f"MAP30's sky rule: the museum's front at {a}-{b} not whole ({got})"


def sky_rule(cp):
    """The square's open air at cp's time (task map30-square2, 2026-12-12; MAP29's THE SKY OVER THE SQUARE without its
    sky strips): no sky in the square's box lower than SKY_TOP, but the stubs behind the bus's doorways (their portal
    as high as the door, their ceiling the sky at the door's height, inside the bus); every closing strip a house's
    foot (SKY_LOW under the soffit, at most RING across), every edge of a foot on open ground at SKY_TOP with its
    house's front, top-pegged; each house there; the bus a block: its footprint the body (its floor BUS_H under the sky
    at SKY_TOP) and the door rooms (the sky at SKY_TOP, a 3D floor's tag for their heads); no fence across the lane,
    the pockets POCKETS; between the street's fronts no house over the street's mouth, the returns carrying their
    fronts, the fence from the west corner to the gateway. Returns the bus's sectors, the feet and the fronts."""
    L = LOOKS[cp.when]
    rects = square_rects(cp)
    lows, feet = 0, []
    for i, b in rects.items():
        s = m.sectors[i]
        x1, y1, x2, y2 = b
        if s.get("d_house"):
            box = at({name: box for name, box, tex in HOUSES}[s["d_house"]], cp)
            assert s["ceil"] == SKY_LOW and s["ctex"] == L["soffit"] and min(x2 - x1, y2 - y1) <= RING and inside(b, box), \
                f"MAP30's sky rule: a house's foot that is not one: {b} {s['ceil']} {s['ctex']}"
            feet.append(i)
            continue
        if inside(b, at(BUS_BOX, cp)):
            if s.get("d_bus_stub"):
                ok = s["ctex"] == "F_SKY1" and s["ceil"] == ajarmap.DOOR_H
            elif s.get("d_bus") == "body":
                ok = open_top(i) and s["floor"] == ajarmap.BUS_H
            else:
                ok = s.get("d_bus") == "room" and open_top(i) and str(s["raw"].get("moreids", "")).split()
            assert ok, f"MAP30's sky rule: the bus is no block at {b}: {s.get('d_bus')} {s['floor']} {s['ceil']} {s['ctex']}"
            lows += 1
            continue
        assert s["ctex"] != "F_SKY1" or s["ceil"] == SKY_TOP, \
            f"MAP30's sky rule: an open-air sector under a sky at {s['ceil']} where a house should stand: {b}"
    for name, box, tex in HOUSES:
        assert any(m.sectors[i]["d_house"] == name for i in feet), f"MAP30's sky rule: no house on the {name} side"
    n = 0
    for i in feet:
        tex = house_tex({name: tex for name, box, tex in HOUSES}[m.sectors[i]["d_house"]], cp)
        for side, j, (a, b) in beside(rects, i):
            if open_top(j):
                if tex == MUSEUM_NOW:
                    museum_covers(a, b)
                    n += 1
                    continue
                p = props_at(a, b)
                assert p.get("upper") == tex and p.get("dontpegtop"), \
                    f"MAP30's sky rule: a house's foot {rects[i]} borders open ground at {a}-{b} with no front ({p})"
                n += 1
    north = at(NORTH_BOX, cp)
    stray = [tuple(k) for k, v in m.lineprops.items() if v.get("upper") == HOUSE_W and len(k) == 2
             and all(inside((q[0], q[1], q[0], q[1]), north) for q in k)
             and not any(all(q[0] == e for q in k) for e in (north[0], north[2]))]    # (the west and east houses'
                                                                                     # fronts along the lane's ends)
    assert not stray, f"MAP30's sky rule: the old house's front left on the depot's side: {stray}"
    y = LANE[1] + cp.dy
    across = [k for k, v in m.lineprops.items() if v.get("blocking") and len(k) == 2 and all(q[1] == y for q in k)]
    assert not across, f"MAP30's sky rule: a fence across the lane: {across}"
    for box in POCKETS:                     # the pockets walked from the bus's ends to the outer walls
        bx = at(box, cp)
        part = [r for r in rects.values() if inside(r, bx)]
        assert sum((r[2] - r[0]) * (r[3] - r[1]) for r in part) == (bx[2] - bx[0]) * (bx[3] - bx[1]) and \
            all(m.sectors[i]["floor"] == 0 for i, r in rects.items() if inside(r, bx)), f"MAP30's sky rule: a pocket not whole {box}"
    # the street open over the gate (task map30-square2): between the street's fronts the square's south side is no
    # house: no foot, no soffit, no low sky from the forecourt's north part to the houses' depth over the square, but
    # the east house's foot along x 2392..2400; the returns at x 2048 and on y 64 at x 2392..2400 carry their fronts;
    # the fence from the west corner to the gateway's west pier (the east pier runs on to the east front)
    box = at((WF, GATE_BACK, EF - RING, 96), cp)
    for i, p in enumerate(m.polys):
        b = bbox(p)
        if inside(b, box):
            s = m.sectors[i]
            assert open_top(i) and not s.get("d_house"), \
                f"MAP30's sky rule: over the street's mouth a house's foot, a soffit or a low sky {b} {s['ceil']} {s['ctex']}"
    for (a, b), tex in ((((WF, GATE_Y), (WF, GATE_Y + RING)), HOUSE_W), (((EF - RING, GATE_Y), (EF, GATE_Y)), HOUSES_E)):
        p = props_at(cp.P(a), cp.P(b))
        assert p.get("upper") == tex and p.get("dontpegtop"), f"MAP30's sky rule: no return at {a}-{b} ({p})"
    for a, b in (((WF, GATE_Y), (GATE_PIERS[0][0], GATE_Y)),):
        p = m.lineprops.get(frozenset((cp.P(a), cp.P(b))), {})
        assert p.get("lower") == L["fence"] and p.get("blocking"), f"MAP30's sky rule: no fence at {a}-{b}"
    return lows, len(feet), n


def bus_pieces_rule():
    """The block bus's pictures whole (task map30-depot, 2026-12-13: Vadim, "Map30 - Bus image displaced"): each end's
    picture (AJ?USF, AJ?USR) and each panel of its faces is the lower texture of one line of the map's description,
    which bus_body()'s rows (and anything else) may cut into pieces; every piece, on both its sides, must carry the
    offset of its place along that one picture (ajarmap.bus(block=), bus_ends(block=True): exact="lower"). Checked on
    the lines as written (a line hook, udmf Map.parts); BUS_PIECES counts the pieces checked, by picture."""
    import re
    keys = {}                               # (axis, its coordinate) -> [(lo, hi, (p1, p2))] of the pictures' lines
    for key, v in m.lineprops.items():
        if len(key) == 2 and re.fullmatch(r"AJ[A-Z]US[0-9FRYZ]?", str(v.get("lower", ""))):
            p1, p2 = sorted(key)
            if p1[0] == p2[0]:
                keys.setdefault(("x", p1[0]), []).append((p1[1], p2[1], (p1, p2)))
            elif p1[1] == p2[1]:
                keys.setdefault(("y", p1[1]), []).append((p1[0], p2[0], (p1, p2)))
    before = m.line_hook

    def hook(ld, sides, a, b, si, other, given):
        if before:
            before(ld, sides, a, b, si, other, given)
        if a[0] == b[0]:
            axis, c, lo, hi = "x", a[0], min(a[1], b[1]), max(a[1], b[1])
        elif a[1] == b[1]:
            axis, c, lo, hi = "y", a[1], min(a[0], b[0]), max(a[0], b[0])
        else:
            return
        for u1, u2, whole in keys.get((axis, c), ()):
            if not (u1 <= lo and hi <= u2):
                continue
            for k, (p, q) in (("sidefront", (a, b)), ("sideback", (b, a))):
                if k not in ld:
                    continue
                sd = sides[ld[k]]
                o = min(whole, key=lambda e: (e[0] - p[0]) * (q[0] - p[0]) + (e[1] - p[1]) * (q[1] - p[1]))
                want = abs(p[0] - o[0]) + abs(p[1] - o[1])
                assert abs(sd.get("offsetx_bottom", 0.0) - want) < 1e-6, \
                    f"MAP30's bus: a piece {p}-{q} of the picture {sd.get('texturebottom')} on {whole} starts it at " \
                    f"{sd.get('offsetx_bottom', 0.0)}, its place is {want}"
                BUS_PIECES[sd.get("texturebottom")] = BUS_PIECES.get(sd.get("texturebottom"), 0) + 1
            return
    m.line_hook = hook


BUS_PIECES = {}
bus_pieces_rule()

HOUSE_COUNT = {}
DEPOT_BAND = {}
POOLS_LIT = {}
_used = {s["id"] for s in m.sectors} | {int(v) for s in m.sectors for v in str(s["raw"].get("moreids", "")).split()}
DEPOT_TAG = 3070                                # the depot's porch roofs' 3D floors (depot_side): tags from here on
_tag, _x0 = DEPOT_TAG, min(p[0] for poly in m.polys for p in poly) - 1024
for _cp in t.copies:
    _first = len(m.sectors)
    _tag = depot_side(_cp, _tag, (_x0, _cp.dy))
    DEPOT_BAND[TN[_cp.when]] = len(m.sectors) - _first
assert _tag <= BUS_HEAD_TAG and not _used & set(range(DEPOT_TAG, _tag)), \
    ("MAP30: the depot's roofs' tags are taken", _used & set(range(DEPOT_TAG, _tag)))
for _cp in t.copies:
    _raised = raise_square_sky(_cp)
    _feet, _fronts = houses(_cp)
    POOLS_LIT[TN[_cp.when]] = square_pools(_cp) if _cp.when == NOW else 0
    HOUSE_COUNT[TN[_cp.when]] = _raised + sky_rule(_cp)
    # frame a's mouth is used from its front (the square's side) only, and a line's front faces the sector declared
    # first: the foot before the pier is a piece put at the end, after the frame's recess, so name the recess its back
    _mouth = frozenset(_cp.P(p) for p in FRAME_A_AT)
    _in = _cp.P((sum(p[0] for p in FRAME_A_AT) / 2, FRAME_A_AT[0][1] - 4))
    _recess = [i for i, p in enumerate(m.polys) if bbox(p)[0] < _in[0] < bbox(p)[2] and bbox(p)[1] < _in[1] < bbox(p)[3]
               and is_rect(p)]
    assert len(_recess) == 1 and _mouth in m.lineprops, f"MAP30: frame a's recess or mouth not found at {_in}"
    m.lineprops[_mouth]["back"] = _recess[0]

# the sky: THEN's and BEFORE's day (sky transfers on the square's middle line); NOW and AFTER the level's own, Doom's
# brown SKY1 (task square-30, 2026-12-13: NOW's sky as MAP10's, MAP22's and MAP29's NOW, not MAP07's stars, AJ7SKY,
# until then by a transfer on NOW_SKY_TAG: the whole copy NOW, the square, the street and the south ground)
for _poly, _s in zip(m.polys, m.sectors):
    if _s["ctex"] != "F_SKY1":
        continue
    _y = min(v[1] for v in _poly)
    _tag = DAY_SKY_TAG if _y > AT[1] + OFF // 2 else None
    if _tag is None:
        continue
    if _s["id"]:
        _s["raw"] = dict(_s["raw"], moreids=(str(_s["raw"].get("moreids", "")) + f" {_tag}").strip())
    else:
        _s["id"] = _tag


# --- AFTER's own look, Left standing (tools/after30.py; the switch AJAR_AFTER30=0: as built, nothing applied) -------------
import after30                                  # noqa: E402
if after30.LOOK:
    import sys
    MAPINFO = after30.apply(sys.modules[__name__])

# --- the times' ids ------------------------------------------------------------------------------------------------
problems = ajarthen.check_ids(m)
assert not problems, problems


# --- the proof (tools/solve.py with four times: afters, after_open, "free"; ROUND's graph on the town) --------------
def R(name, w):
    return f"{name}@{TN[w]}"


_frames = {FRAME_A: "R0", FRAME_B: "R3", FRAME_C: "R3", HOME1: "X1", HOME2: "X2", HOME3: "X3"}
_walk = []
for _w in EARLIER:
    for _a, _b in (("R0", "R1"), ("R1", "R2"), ("R2", "R3")):
        _walk += [(R(_a, _w), R(_b, _w)), (R(_b, _w), R(_a, _w))]
    _walk += [(R("X3", _w), R("X2", _w)), (R("X2", _w), R("X1", _w))]                  # one way: drops
    _walk += [(R("X1", _w), R("R1", _w)), (R("X2", _w), R("R1", _w)), (R("X3", _w), R("R2", _w))]   # out only
for (_a, _b), _f in ((("R0", "R1"), FRAME_A), (("R1", "R2"), FRAME_B), (("R2", "R3"), FRAME_C)):
    _free = {"free": _f + STEP[AFTER]}               # AFTER: Doom's wall into the stretch while a door fills that frame
    _walk += [(R(_a, AFTER), R(_b, AFTER), "", None, _free), (R(_b, AFTER), R(_a, AFTER), "", None, _free)]
_walk += [(R("R2", BEFORE), R("X3", BEFORE)), (R("X3", BEFORE), R("R2", BEFORE))]   # the open ground
for _u, _v in ((AFTER, NOW), (NOW, THEN), (THEN, BEFORE)):                         # the bus: no door rides it
    _walk += [(R("R0", _u), R("R0", _v), "", "squeeze"), (R("R0", _v), R("R0", _u), "", "squeeze")]
_walk += [(R("R3", AFTER), "end", "", "squeeze")]                                   # the breach

PUZZLE = dict(
    start=R("R0", AFTER), goal="end", old=True, after_open=True,
    names={BLUE: "BLUE (D1)", YELLOW: "YELLOW (D2)", PINK: "PINK (D3)"},
    frames={n + STEP[w]: R(r, w) for n, r in _frames.items() for w in TIMES},
    twins={n: n + STEP[THEN] for n in _frames},
    befores={n + STEP[THEN]: n + STEP[BEFORE] for n in _frames},
    afters={n: n + STEP[AFTER] for n in _frames},
    only={**{HOME[x] + STEP[w]: COLOUR[x] for x in HOME for w in TIMES}, **{FRAME_B + STEP[w]: YELLOW for w in B_YELLOW}},
    doors={COLOUR[x]: dict(home=R(f"X{x - 3}", NOW), home_then=R(f"X{x - 3}", THEN), home_before=R(f"X{x - 3}", BEFORE),
                           home_after=R(f"X{x - 3}", AFTER), frame=f)
           for x, f in ((X1, FRAME_A), (X2, FRAME_B + STEP[THEN]), (X3, FRAME_C + STEP[BEFORE]))},
    walk=_walk,
)

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap("MAP30"))
