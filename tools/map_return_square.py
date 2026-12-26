"""MAP28 "Return to Depot", the last part, "The last bus", third version: by the clock, line 2 to the theatre (PLAN.md,
"MAP28: the exit's third version, line 2 to the theatre, as built (2026-12-10)"; the second version, "MAP28: the last
part, second version, "The last bus" by the clock (built 2026-12-09)"; the first, "MAP28: the last part, "The last
bus", as built"). tools/map_return_depot.py calls build() at the end of part 3, while every copy's points lie part 3's
DY (1024) north (map_return_depot.build). The model is tools/puzzle28.py's part "last" (LastPart).

THEN only, the night of the 13th: MAP22's lane, bus 10, the square, the shelter, the stair, the line office, the night
room and the station, each at MAP22's own coordinates moved by (2176, 704) as the yard is (Z(); NOW's coordinates in
the map: MAP22's + (2176, 1728); THEN's 4096 more), in what MAP22 writes there THEN (its look 1, Working Day: the
AJJ1... names), in the dark under MAP07's stars, its lamps lit; and MAP03's theatre (tools/map_return_theatre.py).
Nothing of NOW, no secret.

The bus at night, every door a line on the stop's clock (night.zs NightLine, lines of THEN alone: no NOW shutter). Doors
1, 3, 6 (the south face, onto the square), 7 and 8 (the north face, onto the lane) have their blinds down for good
(a body in the door's opening, the night slats AJNSHT behind a lip 4 deep): "This line does not run at night."
(map28depot.zs Map28DepotVoice 2). Door 4 is LINE N4, 23.30 - 4.30 (plate AJ28DN4): a lip 4 deep, a blind 8 deep
(a long cause, SHUT_N4, `hold`) and frame 127 behind it (THEN alone), VIOLET hanging in it at the start: any door
hangs there, and it is walked through, taken or hung only while the blind is up. Door 5 is LINE 5, ВОКЗАЛ, 4.00 -
23.10 (plate AJ28DN5): a lip, a blind (SHUT_L5) and a fixed doorway (49) to MAP05's station, down at the start; USE at
it says "Line 5. The first bus is at 4.00." (Map28DepotVoice 5). Door 2 (the third version) is LINE 2, ТЕАТР, 6.00 -
22.30 (plate AJ28DN2): a lip, a blind (SHUT_L2) and a fixed doorway (50) to the theatre, down at the start; USE at it
says "Line 2. The first bus is at 6.00." (Map28DepotVoice 6). The stop's clock (NightClock, driven by the master
clock, no fixture) hangs on the shelter's wall by the timetable (AJ28DT2, the hours of every line, those of the
lines on the stop's clock in red); USE under it: "The stop's clock is set from the line office, / behind the brass
door." (Map28DepotVoice 4). The stop's post shows
the same hour (map28depot.zs: AJJS frames E..K). The shelter's route board and the line office's light lamp 4 while
N4 runs, in the colour of the door in door 4 (plain lit if none), lamp 5 while LINE 5 runs and lamp 2 while LINE 2
runs (map28depot.zs).

The shelter's brass door (AJ28DBD from the square, AJ28DBB from the stair) is locked for the night from both sides
(then.zs AjarThenLocked, as the museum's door) and never opens. Behind it the stair (64 wide, two steps of 21 and 22)
comes up to a landing under the night room's mouth and, east, a hall to the line office (64), all at the night room's
floor (64). The line office: the master clock (NightClock, master) with its winder under it (NightFixture: it puts the
hands on to the next hour at which a line changes, round the clock: 23.45, 4.00 LINE 5 opens, 4.30 LINE N4 shuts, 6.00
LINE 2 opens, 22.30 LINE 2 shuts, 23.10 LINE 5 shuts, 23.30 LINE N4 opens), the second route board, GREEN's far side
(223, THEN alone, its green trim: it leads where GREEN hangs, the property store from the start), and the night's
supplies. The night room is the first version's, clean: VIOLET's far side (225) in its west end, the brass frame (128,
plain brass since 2026-12-10: it takes any door, and only VIOLET hung there makes the way out; PLAN.md "The way out's
brass frame takes any door") in its east end.

The station: MAP05's, lifted THEN as MAP22 lifts it (ajarmap.excerpt, at MAP22's place: SX), by night: no monsters,
no pick-ups (its megasphere is MAP22's), nothing nailed up, its lights low and its lamps lit, the night sky over its open
parts (map_return_depot.sky). Its recesses: frame 101's place is line 5's far end; frames 102 and 104 are plain wall
(excerpt); the lost property office and the lamp room stay behind as their own shut faces; the waiting room's Doom door
opens as in MAP05; the turnstile comes as a plain gap 48 wide that only monsters are kept from (excerpt drops its
squeeze id). The third version: frame 131 (THEN alone, plain, its recess lit) in the vestibule's south wall beside line
5's mouth (MAP05's x 224..288; the waiting room fills the vestibule's east side), a standing lamp between them: the only
place there that takes a door. GREEN is no longer there.

The theatre (the third version; map_return_theatre.py): MAP03's foyer and cloakroom by night, LINE 2's far end in the
foyer's south wall (MAP03's frame 101), the property store north of the foyer with frame 132 (THEN alone) and GREEN in
it, its door bolted on the store's side ("Bolted on the other side." from the foyer).

The way out (puzzle28.py LastPart, L1, 18 moves): through VIOLET on the bus into the night room, to the office; the
winder once (4.00: LINE 5 opens, N4 still runs); out through VIOLET's far side onto the bus; VIOLET taken down (fight
2, the square: cause 10 + VIOLET); through line 5 to the station; VIOLET hung in frame 131; through it into the night
room; the winder twice (4.30 N4 shuts, 6.00 LINE 2 opens); out through GREEN's far side into the property store; GREEN
taken down (fight 1, the theatre: cause 10 + GREEN); the store's bolt drawn from inside; through the foyer and back
through LINE 2 to door 2 with GREEN; through line 5 to the station; at frame 131 GREEN swapped in for VIOLET (fight 3,
the station: the long cause FIGHT3, set by map28depot.zs when VIOLET is first taken out of frame 131; ambush cause
63); through GREEN into the office with VIOLET, up into the night room, VIOLET into the brass frame.

Ids: frames 127 (door 4), 128 (the brass frame), 131 (the station) and 132 (the property store), far sides 225 (VIOLET)
and 223 (GREEN), all THEN alone; doorways 49 (line ids 199, 299) and 50 (200, 300). Thing ids and tags: BUS_VOICE 2964;
SHUT_N4 2967 and SHUT_L5 2968 (causes and the blinds' tags); MASTER 2969, WINDER 2970, STOP_CLOCK 2971; CLOCK_VOICE
2972, L5_VOICE 2973; line ids LAMP4 2974 and LAMP5 2975 (both boards); STAND_TID 2977 (the stop's post); the third
version's SHUT_L2 2990, L2_VOICE 2991, LAMP2 2992, STORE_TAG 2993, STORE_VOICE 2994, FIGHT3 2995. 2965 and 2966 (the
first version's brass door) are retired.

The dressing (task map28-dress-b, 2026-12-11; PLAN.md "MAP28: the dressing of the goods cellar and the exit"; pictures
in tools/gfx_return_dressb.py): each line's plate on the bus's jamb beside its door at eye height (41..63), the door's
own head plain (AJ28BP1..8, DOOR_TOP); the shelter's timetable MAP22's sheet by night (AJ28DT2: the same eight rows,
N4 a row of its own under them); the line office furnished as the night clerk's (office_furniture: desk, ledger, desk
lamp 20660 with its pool, chair, filing cabinet, radiator, key board, coat; the town's lines and the night's duty
roster on the walls; 3D slabs tagged 28601..28618, their control sectors at SLAB_AT off the map); the station lit where
fight 3 is (station_lamps: four more standing lamps, pools round them); LINE 2's mouth in the foyer dressed as one of
its doorways (map_return_theatre.py JAMBS, dress_mouth2).

The square as MAP22's THEN (task square-28, 2026-12-13; PLAN.md "MAP28: the square on the night of the 13th as MAP22's
THEN"): the same area wall for wall as MAP22's square THEN since task map22-square2, by night (tools/map_return_houses.py:
the gateway and the street behind it, the sky at 512, the houses on their feet, the depot's range, the sky rule). The
bus a true block (ajarmap.bus(block=), bus_ends(block=True), bus_body() once its rooms are made: the heads' 3D floors
tagged 28620..28623, their control sectors west of the map); every blind is therefore its floor, up to the head at 96
when it is down (SHUT_N4, SHUT_L5, SHUT_L2 move floors: heights(floors=(96, 0))). Every bench the place's body
(square22.bench_parts, lay_bench: seat 16, armrests 24, back 32, each face its own picture), facing the bus. The museum's door a shut door 16 deep behind its face; the kiosk's handle on
the fence, locked for the night.
"""
import math

import ajarmap
import budget
import map_hinges5
import map_return_houses as HO
import map_return_theatre as THEATRE
import pinkyard22
import square22
from ajarmap import GREEN, VIOLET
from ajarthen import THEN, heights
from udmf import MONSTERS, rect

MX, MY = 2176, 704                      # MAP22's coordinates -> part 3's frame (as the yard: map_return_depot.Y)
LINE = 64                               # the night room's floor (MAP22's LINE)
NX, NY = 304, -560                      # the night room's south-west corner (MAP22's)
SX = 3200                               # MAP22's station (map_dayreturn.SX, map_hinges10's): MAP05's x 0 there
DOOR4 = 127                             # door 4's frame (THEN alone)
BRASS_FRAME = 128                       # the night room's brass frame (THEN alone; not ajarmap.HOME, 190, which a map with
                                        # two times keeps clear of: ajarthen.check_ids, as MAP21's night room, 106)
VIOLET_FAR = ajarmap.far_id(VIOLET) + 20     # 225: VIOLET's far side THEN (Times.far's id THEN)
GREEN_FAR = ajarmap.far_id(GREEN) + 20       # 223: GREEN's far side THEN, in the line office
DOORWAY5 = 49                           # line 5's doorway to the station (line ids 199, 299)
BUS_VOICE = 2964
SHUT_N4, SHUT_L5 = 2967, 2968           # the blinds' causes THEN (= their sectors' tags)
MASTER, WINDER, STOP_CLOCK = 2969, 2970, 2971
CLOCK_VOICE, L5_VOICE = 2972, 2973
LAMP4, LAMP5 = 2974, 2975               # line ids of lamps 4 and 5 on both route boards (map28depot.zs lights them)
STAND_TID = 2977                        # the stop's post (map28depot.zs sets its face to the stop's clock)
# >>> the third version (task map28-lines, 2026-12-10): line 2 to the theatre, the property store, frame 131 at the station
DOORWAY2 = 50                           # LINE 2's doorway to the theatre (line ids 200, 300)
SHUT_L2, L2_VOICE, LAMP2 = 2990, 2991, 2992      # line 2's blind (cause and tag), its words, lamp 2 on both boards
STORE_TAG, STORE_VOICE = 2993, 2994     # the property store's door (ajarmap.bolted), its words from the foyer
FIGHT3 = 2995                           # a long cause THEN (no sectors): set by map28depot.zs when VIOLET is first taken
                                        # out of the station's frame; the station's fight comes on it (ambush cause 63)
STATION_FRAME, STORE_FRAME = 131, 132   # frames of THEN alone (plain): the station's vestibule, the property store
L2_HOURS = (6 * 60, 22 * 60 + 30)       # LINE 2, 6.00 - 22.30
PLATE_L2 = 9                            # night.zs PLATES[9], "LINE 2"
PLATE2 = "AJ28DN2"                      # door 2's route plate: 2 ТЕАТР, 6.00 - 22.30 (over the door till the dressing:
                                        # now beside it, AJ28BP2)
TIMETABLE2 = "AJ28DT2"                  # MAP28's timetable: LINE 2's hours in red as N4's and 5's (TIMETABLE stays MAP29's)
STATION_FRAME_AT = ((224, 0), (288, 0))  # MAP05's coordinates: the vestibule's south wall beside line 5's mouth (out south)
STATION_LAMP_AT = (320, 20)             # a standing lamp between the frame and line 5's mouth
# <<< the third version
CLOCK_T, FIXTURE_T, LINE_T = 20380, 20381, 20385     # night.zs
START = 23 * 60 + 45                    # the master clock at the start
N4_HOURS = (23 * 60 + 30, 4 * 60 + 30)  # LINE N4, 23.30 - 4.30
L5_HOURS = (4 * 60, 23 * 60 + 10)       # LINE 5, 4.00 - 23.10
PLATE_N4, PLATE_L5 = 1, 8               # night.zs PLATES: "LINE N4", "LINE 5" (the winder's words)
BUS_H = ajarmap.BUS_H
SKY = dict(ceil=BUS_H, ctex="F_SKY1")   # the square's sky as first laid: raised to HO.SKY_TOP at the end of build() (task
                                        # square-28: MAP22's square THEN, houses round it, the bus a block)
SKY_TAG = 2962                          # map_return_depot.SKY_TAG: THEN's night sky (MAP07's stars), by its transfer
BUS_HEAD_TAG = 28620                    # ajarmap.bus_body's heads' 3D floors: tags from here on (none of MAP28's own)
BLIND_SHUT = 96                         # a blind's floor when it is down (its head, bus_body's, from 96 to the roof)
BLINDS = []                             # the blinds made by blind(floors=True): (sector, up at the start)

# what MAP22 writes THEN (look 1), by what it is
FENCE, MUSEUM, MUSEUM_WIN = "AJJ1QF0", "AJJ1MS0", "AJJ1MW0"
SHELTER, KIOSK = "AJJ1SS0", "AJJ1KS0"
LANE_BRICK = "AJJ1DB1"                  # the depot's brick on the lane's side (under the DEPOT porch)
EDGE = dict(shelter="AJJ1SF0", kiosk="AJJ1KF0", museum="AJJ1MF0", depot="AJJ1DF0")
ASPHALT, SLABS, SOFFIT = "AJJ1AS", "AJJ1PV", "AJJ1SC"
SEAT = dict(ftex="AJJ1BE", side="AJJ1BE0", floor=16)    # (MAP29 takes it from here: its benches are slabs still)


def bench(box, back):
    """A bench of the square as a body, the place's (square22.bench_parts: seat 16, armrests 24, back 32, its back
    along its `back` edge, "S" or "N"); fitted()'s features. Its pictures: square22.lay_bench, once it is made."""
    return [(r, dict(SEAT, floor=f)) for r, f in square22.bench_parts(box, back)]


FIRST_AID, HANDLE = "AJJ1FQ0", "AJJ1HQ0"
KIOSK_HANDLE = "AJJ1KL0"                # the kiosk's shutter's handle, the plate KIOSK (MAP22's, on the fence)
BRASS_SKIN = "AJ28DBD"                  # the shelter's brass door, look 1's (LINE 6 over it), no lock plates: no keys here
BRASS_BACK = "AJ28DBB"                  # the same door from the stair: its leaf, no plate
MUSEUM_DOOR = "AJ28DMD"                 # the museum's door, AJQMD1's face with the plain leaf: no lock plate 1
POSTERS = [((-192, -640), (-128, -640), "AJJ1P00"),     # the notice on the square's south fence
           ((-448, 448), (-384, 448), "AJJ1P01"),       # the playbill on the lane's north fence
           ((256, 448), (320, 448), "AJJ1P02"),         # the hotel's bill, the same fence
           ((640, 64), (640, 128), "AJJ1P03")]          # the museum's bill on the east fence
# MAP28's own (tools/gfx_return_depot.py, make_last)
PAPER = "AJ28DKP"                       # the kiosk's shut front, the 13th's paper in its glazed board
TIMETABLE = "AJ28DT4"                   # the shelter's timetable: every line with its hours
PLATE4 = "AJ28DN4"                      # door 4's route plate: N4, 23.30 - 4.30 (MAP22's is blank); MAP29's over the
                                        # door (MAP28's beside it since the dressing: AJ28BP4)
PLATE5 = "AJ28DN5"                      # door 5's: 5 ВОКЗАЛ, 4.00 - 23.10
DOOR_TOP = "AJ28BTP"                    # the dressing: over a door of the 10 no plate (the plates beside the doors,
                                        # AJ28BP1..8)
BLIND = "AJNSHT"                        # the night slats THEN (the halt's lines' shutters)
LAMP = 2028
DECOR = dict(tub=20220, bin=20221, stand=20222)     # MAP22's decor (town.zs), look 1; the stand's args[0] 5: 23.45
STAND_AT_2345 = 5

LAMPS = [(-480, -176), (192, -80), (-480, -608), (192, -608), (480, -80), (-616, 424), (616, 424),   # MAP22's
         (-256, 424), (288, 424)]                                                                  # the lane at night
POOLS = ((112, 25), (80, 50), (48, 80))  # MAP10's pools (map_return_depot.MAP10_POOLS)
SPOTS = [("tub", 0, -384), ("tub", 0, 320), ("tub", -476, -456), ("tub", -476, -280),
         ("bin", -216, -384), ("bin", 80, -384), ("bin", -216, 320), ("bin", 216, 320)]   # MAP22's (look22.SPOTS)
STOP_POST = (208, -232)                  # the stop's post and its clock (MAP22's stand)
NIGHT = dict(light=150, wall="AJXW2", ftex="AJXG2", ctex="AJXC2")
PASSAGE = dict(light=170, wall="AJXW2", ftex="AJXG2", ctex="AJXC2")
OFFICE = (528, -288, 816, -128)          # the line office (MAP22's coordinates), floor LINE
OFFICE_CEIL = LINE + 128

# the station (MAP05's coordinates, x from SX): what MAP22 keeps clear there, and where things go
GREEN_AT = (1700, 1250)                  # where MAP22 leans YELLOW: the far platform's east end (GREEN leaned there in the
                                         # second version; since the third it hangs in the property store)
MEGA_AT = (1060, 1100)                   # MAP22's megasphere
STATION_PICKUPS = (set(budget.AMMO) | set(budget.HEAL) | set(budget.ARM) | set(budget.WEAP)
                   | {83, 2022, 2024, 2025, 2026, 2045, 5, 6, 13, 38, 39, 40})
GORE = {10, 12, 15, 18, 19, 20, 21, 22, 23, 24, 79, 80, 81}
NIGHT_DIM = 80                           # the station by night: this much darker than MAP05 (never under 96)
STATION_AREAS = {   # MAP05's coordinates
    "farplat": (530, 1030, 1595, 1180), "tracks": (520, 520, 2040, 810),
    "plat1": (560, 330, 1900, 500),      # platform 1 (the third version's fight: none within 128 of frame 131 or the mouth)
    "conc": (40, 240, 470, 1000),        # the concourse between the turnstile and line 5's mouth
    "supplies": (64, 160, 320, 400),     # the concourse near the mouth
}
SQUARE_AREAS = {    # MAP22's coordinates
    "lane": (-620, 210, 400, 430), "south": (-440, -620, 190, -420), "kiosk": (-250, -630, -110, -500),
    "porch": (-440, -500, -330, -250), "middle": (-300, -340, 120, -120), "laneW": (-630, 200, -470, 440),
    "laneM": (-200, 220, 200, 430),
}
IMP, DEMON, SERGEANT, CHAINGUNNER, KNIGHT, REVENANT, CACO, MANCUBUS, ARACH, VILE = (
    3001, 3002, 9, 65, 69, 66, 3005, 67, 68, 64)
R = {CACO: 31, MANCUBUS: 48, ARACH: 64, KNIGHT: 24, DEMON: 30, REVENANT: 20}
TALL = {CACO: 56, MANCUBUS: 64, ARACH: 64, KNIGHT: 64, REVENANT: 64}


def Z(p):
    return (p[0] + MX, p[1] + MY)


def ZB(b):
    return (b[0] + MX, b[1] + MY, b[2] + MX, b[3] + MY)


def S5(p):
    """A point of MAP05's station, in part 3's frame (as Z)."""
    return Z((SX + p[0], p[1]))


def pools(spots, base, box):
    out = []
    for d, up in POOLS:
        for x, y in spots:
            a, b, c, e = max(x - d, box[0]), max(y - d, box[1]), min(x + d, box[2]), min(y + d, box[3])
            if a < c and b < e:
                out.append(((a, b, c, e), dict(light=min(255, base + up))))
    return out


def porch(th, box, tex, sides):
    x1, y1, x2, y2 = box
    ends = dict(S=((x1, y1), (x2, y1)), E=((x2, y1), (x2, y2)), N=((x2, y2), (x1, y2)), W=((x1, y2), (x1, y1)))
    for side in sides:
        th.line(*map(Z, ends[side]), upper=tex, exact=True)


# --- the line office furnished (the dressing, task map28-dress-b, 2026-12-11; PLAN.md "MAP28: the dressing of the goods
# cellar and the exit"): a bus line night clerk's office, the furniture bodies (MAP22's coordinates; heights over LINE).
# The desk on the north wall east of the master clock: its pedestal of three drawers (DESK_PEDESTAL, 31 high), its
# end panel (DESK_END), the knee hole between them open under the desktop (a 3D slab 27..31 over DESK_KNEE, tag
# DESK_TAG), the open ledger on it (LEDGER, its own slab 27..32, tag LEDGER_TAG), the desk lamp on the pedestal
# (Map28DeskLamp, DoomEdNum 20660) and its pool of light (DESK_POOL); the chair at the knee hole (CHAIR: four legs, the
# seat a slab 16..19, the back's posts 40 high and its slab 28..40; tags SEAT_TAG, BACK_TAG); the filing cabinet beside
# the desk (CABINET, 52 high); on the west wall the radiator (RADIATOR, 36 high), the key board over it (KEYS: a slab
# 4 deep 56..92); north of them
# the pegs (PEGS, pegs(): the greatcoat and the cap, bodies of slabs); papers on the walls: the town's
# lines (ROUTES, south wall) and the night's duty roster (ROSTER, over the desk). The office is laid in three strips
# (OFFICE_STRIPS) so that no cut of the furniture's grid runs into GREEN's far side (the east wall, y -240..-176) or the
# winder (the north wall, x 624..656); the clock, the winder, GREEN's far side, the way in and every supply keep their
# places with 64 clear before them (the walks of MODE 9..12: (584, -228), (640, -158), (724, -208))
OFFICE_STRIPS = ((528, -288, 656, -128), (656, -288, 776, -128), (776, -288, 816, -128))
DESK_PEDESTAL, DESK_KNEE, DESK_END = (680, -156, 706, -128), (706, -156, 758, -128), (758, -156, 762, -128)
DESK_TOP = 31
LEDGER = (716, -148, 748, -130)
LAMP_AT = (693, -146)                   # (18 off the wall: mapcheck's reach is 16)
DESK_POOL = [((672, -200, 776, -128), 196), ((680, -172, 764, -128), 208)]
CHAIR = (718, -184, 742, -158)          # its back to the south (the clerk faces the desk), its back's posts south of
#                                         -176: a 48 wide body stands in the knee hole before it (mapcheck)
CABINET = (658, -150, 680, -128)
RADIATOR = (528, -212, 540, -180)
KEYS = (528, -212, 532, -180)
PEGS = (528, -178, 536, -134)           # the pegs' corner of the west wall, laid as a grid of its own (pegs()): the board
PEG_AT, PEG_CAP_AT = -164, -145         # (65..71 over the floor, 2 deep), the coat's peg and the cap's
ROUTES = ((608, -288), (544, -288))     # the south wall's piece (from east to west, as it is seen)
ROSTER = ((696, -128), (760, -128))
DESK_TAG, LEDGER_TAG, SEAT_TAG, BACK_TAG, KEYS_TAG, PEGS_TAG = 28601, 28602, 28603, 28604, 28605, 28606   # (.. 28618)
SLAB_AT = (-1664, 1600)                 # the slabs' control sectors (64 square, 96 apart northward), off the map's west
DESK_LAMP_T = 20660


# --- the station by night, lit where fight 3 is (the dressing, 2026-12-11): MAP05's station dimmed by NIGHT_DIM (never
# under 96) is lit again where the company comes and he fights (STATION_LIT: the concourse's south part, platform 1,
# the tracks, the far platform's west part) a step up from the night's, and round the station's standing lamps (MAP05's and four
# more on the platforms' backs: STATION_NEW_LAMPS) in pools of STATION_POOL; the far corners stay at the night's
# (the concourse's north end, the platforms' east ends, the vestibule's corners). The station's sectors are cut along
# the pools' and the places' edges (only rectangles without a tag; the fights were placed before)
STATION_LIT = [((0, 0, 512, 1040), 122), ((512, 256, 1984, 512), 128), ((512, 512, 1984, 1024), 128),
               ((528, 1024, 1728, 1280), 128)]          # (MAP05's box, its light: the concourse's 110 + 12, the rest's 120 + 8)
STATION_POOL = [(128, 160), (140, 120), (152, 80), (164, 40)]           # (light, reach round the lamp)
STATION_POOL_LAMPS = [STATION_LAMP_AT, (24, 152), (488, 152), (600, 290), (1056, 290), (1400, 290), (1900, 290), (560, 1250),
                      (1000, 1250), (1400, 1250)]
STATION_NEW_LAMPS = [(1056, 290), (1400, 290), (1000, 1250), (1400, 1250)]     # on the platforms' backs, by the walls


def station_lamps(m, th, first, end):
    import udmf

    def A(b):
        (x1, y1), (x2, y2) = th.P(S5((b[0], b[1]))), th.P(S5((b[2], b[3])))
        return (x1, y1, x2, y2)
    lit = [(A(b), li) for b, li in STATION_LIT]
    rings = [(A((x - d, y - d, x + d, y + d)), li) for li, d in STATION_POOL for x, y in STATION_POOL_LAMPS]
    backs = {v.get("back") for v in m.lineprops.values() if v.get("back") is not None}
    edges = [b for b, _ in lit] + [b for b, _ in rings]
    def inside(poly, x, y):
        hit = False
        for k in range(len(poly)):
            (x1, y1), (x2, y2) = poly[k - 1], poly[k]
            if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
                hit = not hit
        return hit

    def light_of(a, c, b, d, light):              # (a pool only where the station is lit: not into its rooms)
        if any(z[0] <= a and b <= z[2] and z[1] <= c and d <= z[3] for z, _ in lit):
            for z, li in lit + rings:
                if z[0] <= a and b <= z[2] and z[1] <= c and d <= z[3]:
                    light = max(light, li)
        return light
    def on_edge(poly, p):
        return any(min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])
                   and (b[0] - a[0]) * (p[1] - a[1]) == (b[1] - a[1]) * (p[0] - a[0])
                   for a, b in zip(poly, poly[1:] + poly[:1]))
    specials = [tuple(k) for k, v in m.lineprops.items() if len(k) == 2 and v.get("special")]
    split = {}                                             # {a sector cut: (its outline, where its new cells begin)}
    for i in range(first, end):
        poly, sec = m.polys[i], m.sectors[i]
        square = all(p[0] == q[0] or p[1] == q[1] for p, q in zip(poly, poly[1:] + poly[:1]))
        if not square or sec["id"] or sec["special"] or i in backs or sec["ceil"] <= sec["floor"] or sec.get("lift"):
            continue
        xs, ys = sorted({p[0] for p in poly}), sorted({p[1] for p in poly})
        own = [(p, q) for p, q in specials if on_edge(poly, p) and on_edge(poly, q)]    # (no cut across a line
        bar_x = [(min(p[0], q[0]), max(p[0], q[0])) for p, q in own if p[1] == q[1]]      # with a special: frame
        bar_y = [(min(p[1], q[1]), max(p[1], q[1])) for p, q in own if p[0] == q[0]]      # 131's mouth, a door)
        cx = sorted(set(xs) | {v for b in edges for v in (b[0], b[2]) if xs[0] < v < xs[-1]
                               and not any(lo < v < hi for lo, hi in bar_x)})
        cy = sorted(set(ys) | {v for b in edges for v in (b[1], b[3]) if ys[0] < v < ys[-1]
                               and not any(lo < v < hi for lo, hi in bar_y)})
        if not any(z[0] < xs[-1] and xs[0] < z[2] and z[1] < ys[-1] and ys[0] < z[3] for z, _ in lit):
            continue                                       # (nothing lit reaches it)
        rows = []                                          # (the sector cut into the grid's cells, each row's runs of
        for c, d in zip(cy, cy[1:]):                       # one light joined: rectangles)
            run = None
            for a, b in zip(cx, cx[1:]):
                if not inside(poly, (a + b) / 2, (c + d) / 2):
                    if run:
                        rows.append(run)
                    run = None
                    continue
                li = light_of(a, c, b, d, sec["light"])
                if run and run[4] == li:
                    run = (run[0], c, b, d, li)
                else:
                    if run:
                        rows.append(run)
                    run = (a, c, b, d, li)
            if run:
                rows.append(run)
        if len({r[4] for r in rows}) == 1:
            sec["light"] = rows[0][4]
            continue
        assert sum((r[2] - r[0]) * (r[3] - r[1]) for r in rows) == abs(sum(
            a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, poly[1:] + poly[:1]))) // 2, i
        split[i] = (list(poly), len(m.sectors))
        for k, (a, c, b, d, li) in enumerate(rows):
            if k == 0:
                m.polys[i] = udmf._clockwise(list(rect(a, c, b, d)))
                sec["light"] = li
            else:
                m.polys.append(udmf._clockwise(list(rect(a, c, b, d))))
                m.sectors.append(dict(sec, light=li))
    # Which of a two-sided line's sectors it faces is the one declared first (unless back= says): a line on the
    # outline of a sector cut above, whose front was that sector, now faces its other one where a new cell (declared
    # last) meets it: frame 131's mouth (special 130) and the waiting room's door (12) did so. Each such line is given
    # back= its other sector, so that it faces the station's floor as before. (The waiting room's door has its back=
    # from excerpt since 2026-12-24, in this map's numbers; until then it was MAP05's, 99, and put right here.)
    cells = {j for i, (_, c0) in split.items() for j in range(c0, len(m.sectors))} | set(split)
    for key, val in m.lineprops.items():
        if len(key) != 2:
            continue
        p, q = tuple(key)
        for i, (outline, _) in split.items():
            if not (on_edge(outline, p) and on_edge(outline, q)):
                continue
            others = [j for j in range(len(m.sectors)) if j not in cells and on_edge(m.polys[j], p)
                      and on_edge(m.polys[j], q)]
            assert len(others) <= 1, (key, others)
            if others and others[0] > i and val.get("back") not in [others[0]]:
                assert val.get("back") is None or val["back"] not in cells, (key, val)
                val["back"] = others[0]
    for p in STATION_NEW_LAMPS:
        th.thing(*S5(p), LAMP)


def dress_mouth2(m, T3, th_first, d2_first):
    """The dressing: LINE 2's mouth in the foyer, its doorway's recess (ajarmap.doorway's, from d2_first) given the
    foyer's doorways' mahogany: reveals AJ28BRV, soffit AJ28BWD, its floor the foyer's own marble (the sector under
    MAP03's (-224, 1100), from th_first)."""
    def inside(i, p):
        x, y = p
        poly, n = m.polys[i], len(m.polys[i])
        hit = False
        for k in range(n):
            (x1, y1), (x2, y2) = poly[k], poly[(k + 1) % n]
            if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
                hit = not hit
        return hit
    recess = [i for i in range(d2_first, len(m.sectors)) if inside(i, T3((-224, 1018)))]
    hall = [i for i in range(th_first, d2_first) if inside(i, T3((-224, 1100)))]
    assert len(recess) == 1 and len(hall) == 1, (recess, hall)
    m.sectors[recess[0]].update(wall="AJ28BRV", ctex="AJ28BWD", ftex=m.sectors[hall[0]]["ftex"])


def slab3d(m, k, tag, bottom, top, side, top_flat, under_flat, light):
    """A solid 3D floor (Sector_Set3dFloor, 160) bottom..top in the sectors tagged `tag`, its control sector the k-th at
    SLAB_AT: its sides `side`, its top `top_flat`, its underside `under_flat`; `light` under it."""
    x, y = SLAB_AT[0], SLAB_AT[1] + 96 * k
    m.sector(rect(x, y, x + 64, y + 64), floor=bottom, ceil=top, light=light, wall=side, ftex=under_flat, ctex=top_flat)
    m.line((x, y), (x, y + 64), special=160, args=(tag, 1, 0, 255), dontdraw=True)
    for p, q in (((x, y + 64), (x + 64, y + 64)), ((x + 64, y + 64), (x + 64, y)), ((x + 64, y), (x, y))):
        m.line(p, q, dontdraw=True)


def pegs(m, AB, ids, room):
    """The pegs' corner (PEGS, 2026-12-25): a board with two brass pegs, the clerk's greatcoat hanging from one, the cap
    from the other: bodies, each part a 3D slab with its own picture (gfx_return_dressb: COAT_SLABS, COAT_SLEEVES,
    CAP_SLABS; heights over the floor), laid in the wall's corner cut along every part's edges. A slab's side is drawn on
    the line round it, by the line's own offset: the front's (along y) from the coat's middle, the ends' (along x) from
    the picture's END_U."""
    import gfx_return_dressb as GB
    x0, y0, x1, y1 = PEGS
    parts = [((x0, y0, x0 + 2, y1), 65, 71, "AJ28BPB", "AJ28BCW")]                       # the board
    parts += [((x0 + 2, y, x0 + 5, y + 2), 65, 67, "AJ28BPG", "AJ28BPG") for y in (PEG_AT - 1,)]
    for name, half, deep, z1, z2 in GB.COAT_SLABS:
        parts.append(((x0, PEG_AT - half, x0 + deep, PEG_AT + half), z1, z2, "AJ28B" + name, "AJ28BWF"))
    name, near, far, deep, z1, z2 = GB.COAT_SLEEVES
    sleeves = [(x0, PEG_AT - far, x0 + deep, PEG_AT - near), (x0, PEG_AT + near, x0 + deep, PEG_AT + far)]
    parts.append((sleeves, z1, z2, "AJ28B" + name, "AJ28BWF"))
    for name, half, deep, z1, z2 in GB.CAP_SLABS:
        parts.append(((x0 + 2, PEG_CAP_AT - half, x0 + deep, PEG_CAP_AT + half), z1, z2, "AJ28B" + name,
                      "AJ28BPK" if name == "H0" else "AJ28BWF"))
    boxes = [(b if isinstance(b, list) else [b]) for b, *_ in parts]
    xs = sorted({x0, x1} | {v for bs in boxes for b in bs for v in (b[0], b[2])})
    ys = sorted({y0, y1} | {v for bs in boxes for b in bs for v in (b[1], b[3])})
    for xa, xb in zip(xs, xs[1:]):
        for ya, yb in zip(ys, ys[1:]):
            tags = [PEGS_TAG + k for k, bs in enumerate(boxes)
                    if any(b[0] <= xa and xb <= b[2] and b[1] <= ya and yb <= b[3] for b in bs)]
            (a, b, c, d) = AB((xa, ya, xb, yb))
            m.sector([(a, b), (a, d), (c, d), (c, b)], **dict(room, **(ids(*tags) if tags else {})))
            middle = PEG_AT if ya < PEG_CAP_AT - 6 else PEG_CAP_AT
            m.line((c, b), (c, d), headcol=float((ya - middle + 32) % 64))                # its front, as the room sees it
            for y in (b, d):
                m.line((a, y), (c, y), headcol=float(GB.END_U + xa - x0))
    for k, (_, z1, z2, side, flat) in enumerate(parts):
        slab3d(m, 5 + k, PEGS_TAG + k, LINE + z1, LINE + z2, side, flat, flat, 160)


def office_furniture(m, th, office):
    import gfx_return_dressb as GB
    L = LINE

    def AB(b):
        (x1, y1), (x2, y2) = th.P(Z((b[0], b[1]))), th.P(Z((b[2], b[3])))
        return (x1, y1, x2, y2)

    def ids(*tags):
        return dict(id=tags[0], raw=dict(moreids=" ".join(str(t) for t in tags[1:]))) if len(tags) > 1 else dict(id=tags[0])

    # (the pictures' places in the world, as gfx_return_dressb drew them)
    lx, ly = th.P(Z((LEDGER[0], LEDGER[3])))
    assert (lx % 64, (-ly) % 64) == GB.LEDGER_UV, (lx % 64, (-ly) % 64)
    wood = dict(side="AJ28BDS", ftex="AJ28BDT")
    cx1, cy1, cx2, cy2 = CHAIR
    legs = [((cx1, cy1, cx1 + 3, cy1 + 3), 40), ((cx2 - 3, cy1, cx2, cy1 + 3), 40),       # the back's posts
            ((cx1, cy2 - 3, cx1 + 3, cy2), 16), ((cx2 - 3, cy2 - 3, cx2, cy2), 16)]       # the front legs
    feats = {0: [], 1: [], 2: [], 3: [], 4: []}
    feats[1] += [(AB(b), dict(light=li)) for b, li in DESK_POOL]
    feats[1] += [(AB(CABINET), dict(floor=L + 52, side="AJ28BFS", ftex="AJ28BFT"))]
    feats[1] += [(AB(DESK_PEDESTAL), dict(floor=L + DESK_TOP, **wood)), (AB(DESK_END), dict(floor=L + DESK_TOP, **wood))]
    feats[1] += [(AB(DESK_KNEE), ids(DESK_TAG)), (AB(LEDGER), ids(LEDGER_TAG))]
    feats[1] += [(AB(CHAIR), ids(SEAT_TAG)),
                 (AB((cx1 + 3, cy1, cx2 - 3, cy1 + 3)), ids(SEAT_TAG, BACK_TAG)),                 # between the posts
                 ] + ([(AB((cx1, DESK_KNEE[1], cx2, cy2)), ids(DESK_TAG, SEAT_TAG))]   # (the seat's front under the desk)
                      if cy2 > DESK_KNEE[1] else [])
    feats[1] += [(AB(b), dict(floor=L + h, side="AJ28BCW", ftex="AJ28BST",
                              **((ids(DESK_TAG, SEAT_TAG) if b[3] > DESK_KNEE[1] else ids(SEAT_TAG)) if h == 16
                                 else {}))) for b, h in legs]
    feats[0] += [(AB(RADIATOR), dict(floor=L + 36, side="AJ28BRA", ftex="AJ28BRB")),
                 (AB(KEYS), dict(floor=L + 36, side="AJ28BRA", ftex="AJ28BRB", **ids(KEYS_TAG)))]
    # (the west strip in four, round the pegs' corner)
    (x1, y1, x2, y2), (px1, py1, px2, py2) = OFFICE_STRIPS[0], PEGS
    boxes = [(x1, y1, x2, py1), *OFFICE_STRIPS[1:], (px2, py1, x2, py2), (x1, py2, x2, y2)]
    pegs(m, AB, ids, dict(floor=L, ceil=OFFICE_CEIL, **office))
    for k, box in enumerate(boxes):
        ajarmap.fitted(m, AB(box), feats[k], floor=L, ceil=OFFICE_CEIL, **office)
    for k, (tag, bottom, top, side, top_flat, under) in enumerate((
            (DESK_TAG, 27, DESK_TOP, "AJ28BDS", "AJ28BDT", "AJ28BCW"), (LEDGER_TAG, 27, DESK_TOP + 1, "AJ28BLE", "AJ28BLG", "AJ28BCW"),
            (SEAT_TAG, 16, 19, "AJ28BCW", "AJ28BST", "AJ28BCW"), (BACK_TAG, 28, 40, "AJ28BCK", "AJ28BCW", "AJ28BCW"),
            (KEYS_TAG, 56, 92, "AJ28BKY", "AJ28BCW", "AJ28BCW"))):
        slab3d(m, k, tag, L + bottom, L + top, side, top_flat, under, 160)
    # the bodies' faces: the desk's drawers to the room, the cabinet's drawers, the radiator's front
    for (a, b), tex in ((((680, -156), (706, -156)), "AJ28BDF"), (((658, -150), (680, -150)), "AJ28BFC")):
        th.line(Z(a), Z(b), lower=tex)
    # papers on the walls (flat: paper may be)
    for (a, b), tex in ((ROUTES, "AJ28BNR"), (ROSTER, "AJ28BND")):
        th.cut(Z(a), Z(b))
        th.line(Z(a), Z(b), mid=tex, exact=True)
    th.thing(*Z(LAMP_AT), DESK_LAMP_T)


def piece(th, a, b, **k):
    """A wall piece showing one picture: exact, so that a cut across it (a pool's edge) shows each part's own share."""
    th.cut(Z(a), Z(b))
    th.line(Z(a), Z(b), **dict(dict(exact=True), **k))


def blind(th, a, b, into, light, voice, *, tag=0, up=False, floors=False):
    """A door of the bus behind its blind: a lip 4 deep (the door's opening, 96 high, so that its plate stays over it),
    then the blind, a body 8 deep from the ground to the lintel (ceiling on its floor) showing the slats. With `tag`
    the blind is a line's (a long cause of that tid moves it: up while the line runs, `up` at the start); `voice`
    (a thing id) speaks at USE on the door's mouth, 0 none. With `floors` (MAP28 since task square-28: the bus a block)
    the blind is its floor, up to the lintel when it is down, and its face the lower texture; without (MAP29's, which
    takes this from here) its ceiling. Returns the line behind the blind (what the door leads to is made there)."""
    off = lambda p, d: (p[0] + into[0] * d, p[1] + into[1] * d)
    a2, b2, a3, b3 = off(a, 4), off(b, 4), off(a, 12), off(b, 12)
    th.sector([a, b, b2, a2], floor=0, ceil=96, light=light, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    # (task square-28: the bus a true block, ajarmap.bus_body: every room in it is open to the sky over the roof with a
    # head from its ceiling (96) to the roof, so a blind is its floor, up to the head when it is down: a ceiling of its
    # own under that sky would stand as a wall to the sky over the door. It comes down at the line's opening, and it
    # does not come up while anything stands in it, `hold`)
    if floors:
        # (shut, it is not a closed sector: a closed sector under a sky ceiling beside sky ceilings is drawn as the sky
        # from its head up, the old trick of a door to the outside, and the depot's range behind the bus was cut to
        # the stars in a column over every shut blind (seen in the joined round's sheets, 2026-12-13). So its ceiling
        # stays the sky at SKY_TOP over its head as every room's of the block, and what keeps USE from reaching over it
        # to the frame behind (door 4's: VIOLET was taken from frame 127 at 4.30 through that gap) is its face:
        # `blockuse` on the line before it, for good on a blind down for good, and on a line's blind while it is not
        # right down (map28depot.zs BlindsBlockUse, by the sector's tag))
        k = dict(id=tag, raw=heights(floors=(BLIND_SHUT, 0), hold=True)) if tag else {}
        i = th.sector([a2, b2, b3, a3], floor=0 if up else BLIND_SHUT, ceil=96, light=light, wall=BLIND,
                      ftex="AJTRIMF", ctex="AJTRIMF", side=BLIND, **k)
        BLINDS.append((i, up))
        th.line(a2, b2, lower=BLIND, **({} if up else {"blockuse": True}))
        if tag:
            th.line(a3, b3, lower=BLIND)
    else:
        k = dict(id=tag, raw=heights(ceils=(0, 96), hold=True)) if tag else {}
        th.sector([a2, b2, b3, a3], floor=0, ceil=96 if up else 0, light=light, wall=BLIND, ftex="AJTRIMF",
                  ctex="AJTRIMF", **k)
        # (the bus a block, ajarmap.bus_body: the blind shut is a head from the ground to the roof, its slats that head's
        # side, which GZDoom lays from the roof's 144 down: a picture 96 high stood its lower half over its upper half,
        # the bottom rail in the middle of the doorway (Vadim, 2026-12-16, MAP29's doors by day). `headrow` lays it
        # from the lintel at 96 again)
        th.line(a2, b2, upper=BLIND, dontpegtop=True, headrow=ajarmap.BUS_H - 96)
        if tag:
            th.line(a3, b3, upper=BLIND, dontpegtop=True, headrow=ajarmap.BUS_H - 96)
    if voice:
        th.line(a, b, special=130, args=(voice,), playeruse=True, repeatspecial=True)
    return a3, b3


def halton(i, b):
    f, r = 1, 0
    while i:
        f /= b
        r += f * (i % b)
        i //= b
    return r


class Finder:
    """Free spots in the sectors made since `first` (as map_dayreturn.spot: a Halton sequence, the same every build):
    the floor under a thing's middle, corners and sides one floor with room over it, clear of the things already
    there, of each other and of `avoid` (absolute points: mouths, far sides, the doors)."""

    def __init__(self, m, first, avoid):
        self.m, self.first, self.avoid, self.taken, self.boxes = m, first, avoid, [], {}
        for i in range(first, len(m.polys)):
            xs, ys = [v[0] for v in m.polys[i]], [v[1] for v in m.polys[i]]
            for cx in range(int(min(xs) // 256), int(max(xs) // 256) + 1):
                for cy in range(int(min(ys) // 256), int(max(ys) // 256) + 1):
                    self.boxes.setdefault((cx, cy), []).append(i)

    def at(self, x, y):
        for i in self.boxes.get((int(x // 256), int(y // 256)), ()):
            poly, hit = self.m.polys[i], False
            for (ax, ay), (bx, by) in zip(poly, poly[1:] + poly[:1]):
                if (ay > y) != (by > y) and x < ax + (y - ay) * (bx - ax) / (by - ay):
                    hit = not hit
            if hit:
                return self.m.sectors[i]
        return None

    def stands(self, x, y, r, tall):
        mid = self.at(x, y)
        if not mid or mid.get("special") or mid["ceil"] - mid["floor"] < tall + 8:
            return False
        for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1), (0, -1), (0, 1), (-1, 0), (1, 0)):
            s = self.at(x + dx * (r + 2), y + dy * (r + 2))
            if not s or s["floor"] != mid["floor"] or s["ceil"] - s["floor"] < tall + 8 or s.get("special"):
                return False
        return True

    def spot(self, box, r=20, tall=56):
        """box: absolute (x1, y1, x2, y2)."""
        x1, y1, x2, y2 = box
        for k in range(1, 4000):
            x = round((x1 + r + halton(k, 2) * (x2 - x1 - 2 * r)) / 8) * 8
            y = round((y1 + r + halton(k, 3) * (y2 - y1 - 2 * r)) / 8) * 8
            if not (x1 + r <= x <= x2 - r and y1 + r <= y <= y2 - r):
                continue
            if any(max(abs(x - tx), abs(y - ty)) < r + tr + 8 for tx, ty, tr in self.taken):
                continue
            if any(math.hypot(x - ax, y - ay) < 64 + r for ax, ay in self.avoid):
                continue
            if any(math.hypot(x - t["x"], y - t["y"]) < r + 28 for t in self.m.things):
                continue
            if not self.stands(x, y, r, tall):
                continue
            self.taken.append((x, y, r))
            return x, y
        raise AssertionError(f"MAP28's last part: no room for a thing of radius {r} in {box}")


def build(m, t, *, LANE_LIGHT, LOCKED_TID, VOICE_T):
    th = t.then
    BLINDS.clear()
    lt = LANE_LIGHT
    MEASURE = []
    first_sector = len(m.sectors)
    ab = lambda b: (*th.P(Z(b[:2])), *th.P(Z(b[2:])))           # a box of MAP22's coordinates, absolute THEN
    # (task square-28: MAP22's square THEN, the reference, by night: MAP22's walls of look 1 laid by their place along
    # the wall, as look22 lays them, and the houses' fronts, so that a wall cut by a lamp's pool shows no seam)
    m.align |= HO.ALIGNED
    sqp = HO.Place(m, th.dx + MX, th.dy + MY)                    # MAP22's coordinates, absolute THEN (as th and Z)

    # --- the square south of the bus: the kiosk's canopy, the museum's porch, two benches facing the bus (bodies, their
    # backs along their south edge: PLAN.md, the reference's mend); its lamps' pools
    box = (-512, -640, 224, -48)
    ajarmap.fitted(th, ZB(box), [(ZB(r), ch) for r, ch in pools(LAMPS, lt, box) + [
        ((-448, -640, -256, -576), dict(ceil=128, ctex=SOFFIT, wall=KIOSK)),          # before the kiosk: its canopy
        ((-512, -432, -448, -304), dict(ceil=128, ctex="AJBOARD", wall=MUSEUM))]      # before the museum's door
        + bench((-192, -400, -64, -368), "S") + bench((96, -400, 224, -368), "S")],
        floor=0, light=lt, ftex=ASPHALT, wall=FENCE, **SKY)
    for b, back in square22.BENCHES[:2]:                 # each face its own picture (the place's bench)
        square22.lay_bench(m, ab(b), back, now=False)
    porch(th, (-448, -640, -256, -576), EDGE["kiosk"], "NEW")
    porch(th, (-512, -432, -448, -304), EDGE["museum"], "NES")
    # the museum's side of the square: one building from the ground up, MAP22's panels (laid by their place: none of
    # them a line over another, so that a pool's edge across one keeps its picture)
    for y1, y2, tex in ((-640, -576, MUSEUM), (-576, -512, MUSEUM_WIN), (-512, -432, MUSEUM), (-304, -256, MUSEUM),
                        (-256, -192, MUSEUM_WIN), (-192, -128, MUSEUM)):
        piece(th, (-512, y1), (-512, y2), mid=tex, exact=False)
    for a, b in (((-512, -432), (-512, -400)), ((-512, -336), (-512, -304))):    # its wall under the porch (ceiling 128):
        th.line(Z(a), Z(b), dontpegbottom=True)                                   # laid from the ground, its plinth level
    # the museum's door, locked for the night (MAP22's face, AJQMD1, without its lock plate: AJ28DMD): shut in its
    # doorway 16 deep, as MAP22's door
    sqp.sector(rect(-528, -400, -512, -336), floor=0, ceil=0, light=lt, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    piece(th, (-512, -400), (-512, -336), upper=MUSEUM_DOOR, special=130, args=(LOCKED_TID,), playeruse=True,
          repeatspecial=True)
    # the kiosk, shut: its front (the door a plain piece THEN, as MAP22's), the day's paper in the middle piece, the
    # window barred with its shutter down (nothing behind it); on the fence east of it the shutter's handle with its
    # plate KIOSK (MAP22's AJJ1KL0), locked for the night
    piece(th, (-448, -640), (-384, -640), mid=KIOSK, exact=False)
    piece(th, (-256, -640), (-192, -640), mid=KIOSK_HANDLE, special=130, args=(LOCKED_TID,), playeruse=True,
          repeatspecial=True)
    # (a lamp's pool cuts this piece at x -368; PAPER is drawn at twice the size, and an exact line's offset is the
    # world's, not the texture's: so the west 16 is laid by hand, its offset 48 world = 96 texels)
    piece(th, (-384, -640), (-320, -640), mid=PAPER, exact=False)
    piece(th, (-384, -640), (-368, -640), mid=PAPER, exact=False, sideuser=dict(offsetx_mid=96.0))
    wa, wb = Z((-320, -640)), Z((-256, -640))
    o8 = lambda p, d: (p[0], p[1] - d)
    th.sector([wa, wb, o8(wb, 8), o8(wa, 8)], floor=32, ceil=96, light=170, wall="AJTRIM", ftex="AJTRIMF",
              ctex="AJTRIMF")
    th.line(wa, wb, mid="AJWIN", midboth=True, blocking=True, upper=KIOSK, lower=KIOSK, dontpegtop=True,
            dontpegbottom=True)
    th.sector([o8(wa, 8), o8(wb, 8), o8(wb, 16), o8(wa, 16)], floor=32, ceil=32, light=170, wall="AJ22FS",
              ftex="AJTRIMF", ctex="AJTRIMF")
    th.line(o8(wa, 8), o8(wb, 8), upper="AJ22FS", dontpegtop=True)
    for a, b, tex in POSTERS[:1]:
        piece(th, a, b, mid=tex)
    # the first-aid post on the square's east wall, facing the bus: its niche, the roll shutter down, the handle
    # "Locked for the night." (MAP22's place; the yard's post's way)
    a, b = Z((224, -256)), Z((224, -320))
    sill, top = 40, 120
    nook = dict(floor=sill, light=lt - 16, ftex="AJTRIMF", ctex="AJTRIMF")
    ox = lambda p, d: (p[0] + d, p[1])
    th.sector([a, b, ox(b, 4), ox(a, 4)], ceil=top, wall="AJTRIM", **nook)
    th.sector([ox(a, 4), ox(b, 4), ox(b, 12), ox(a, 12)], ceil=sill, wall="AJ22FS", **nook)
    th.sector([ox(a, 12), ox(b, 12), ox(b, 32), ox(a, 32)], ceil=top, wall="AJTRIM", **nook)
    for p in (a, b):
        th.line(ox(p, 4), ox(p, 12), mid="AJTRIM")
    th.line(a, b, upper=FIRST_AID, lower=FENCE, dontpegtop=True, dontpegbottom=True, exact="lower")  # (the fence under
    # it laid as one with the sign, as MAP22's)
    piece(th, (224, -384), (224, -320), mid=HANDLE, exact=True, special=130, args=(LOCKED_TID,), playeruse=True,
          repeatspecial=True)
    # --- the gateway in the square's south side and the street behind it, seen and never entered (task square-28:
    # MAP22's THEN, tools/map_return_houses.py gate()): the two piers, no lintel, the iron gate shut; the forecourt, the
    # High Street and its cross street, their fronts to 512, lit as MAP29's street on this night
    street_first = HO.gate(sqp, lt, SKY_TAG)
    street_end = len(m.sectors)

    # --- the shelter: its roof, the timetable, the stop's clock, the route board, the brass door
    box = (224, -208, 512, -48)
    roof = dict(ceil=128, ctex=SOFFIT, wall=SHELTER)
    ajarmap.fitted(th, ZB(box), [(ZB(r), ch) for r, ch in pools(LAMPS, lt + 10, box) + [
        ((256, -208, 512, -144), roof), ((448, -208, 512, -48), roof)]],
        floor=0, light=lt + 10, ftex=SLABS, wall=FENCE, **SKY)
    for a, b in (((256, -144), (448, -144)), ((256, -208), (256, -144)), ((448, -144), (448, -48)),
                 ((448, -48), (512, -48))):
        th.line(Z(a), Z(b), upper=EDGE["shelter"], exact=True)
    piece(th, (448, -208), (512, -208), mid=TIMETABLE2)      # (the third version: LINE 2 in red)
    # the stop's clock on the shelter's wall between the brass door and the timetable, driven by the master clock in
    # the line office (no winder here); USE at the wall under it says where it is set from
    th.thing(*Z((400, -207)), CLOCK_T, id=STOP_CLOCK, angle=90, height=64, args=(START, MASTER, 100, 0, 0))
    piece(th, (368, -208), (432, -208), special=130, args=(CLOCK_VOICE,), playeruse=True, repeatspecial=True,
          exact=False)                                  # (the shelter's wall laid as MAP22's)
    th.thing(*Z((400, -192)), VOICE_T, id=CLOCK_VOICE, args=(4,))
    for i in range(8):                                   # the route board: lamps 4 and 5 by their lines (map28depot.zs)
        n = i + 1
        p, q = Z((512, -56 - 16 * i)), Z((512, -72 - 16 * i))
        th.cut(p, q)
        th.line(p, q, mid=f"AJR{n}0", exact=True, **({2: dict(id=LAMP2), 4: dict(id=LAMP4), 5: dict(id=LAMP5)}.get(n, {})))

    # --- the bus in the middle, a true block (task square-28, as MAP22's THEN: ajarmap.bus(block=), bus_ends(block=True)
    # here, bus_body() at the end, once every room in its footprint is made): the ground past its two ends, the lane
    # behind it with its two benches as MAP30's (bodies, their backs to the depot)
    for box in ((-640, -48, -400, 192), (400, -48, 640, 192)):
        ajarmap.fitted(th, ZB(box), [(ZB(r), ch) for r, ch in pools(LAMPS, lt, box)], floor=0, light=lt,
                       ftex=ASPHALT, wall=FENCE, **SKY)
    box = (-640, 192, 640, 448)
    ajarmap.fitted(th, ZB(box), [(ZB(r), ch) for r, ch in pools(LAMPS, lt, box) + [
        ((416, 384, 512, 448), dict(ceil=128, ctex="AJBOARD", wall=LANE_BRICK))]      # under the depot's porch
        + bench((-192, 304, -64, 336), "N") + bench((64, 304, 192, 336), "N")],
        floor=0, light=lt, ftex=ASPHALT, wall=FENCE, **SKY)
    for b, back in square22.BENCHES[2:]:
        square22.lay_bench(m, ab(b), back, now=False)
    porch(th, (416, 384, 512, 448), EDGE["depot"], "SEW")    # (its ends laid as square22.depot_fascia, below)
    for a, b, tex in POSTERS[1:]:
        piece(th, a, b, mid=tex)
    wx1, wx2 = 432, 496                                  # the wicket's foot: 48 up into its passage
    th.line(Z((wx1, 448)), Z((wx2, 448)), lower=LANE_BRICK, upper="AJTRIM", dontpegtop=True, dontpegbottom=True,
            lowery=64)     # (since task depot-fence the lane's sky at 512 is over it, not the porch's soffit: its brick
    # laid from there as MAP22's look lays it, offset 64)
    bus = dict(floor=0, free=True, livery="E", light=lt + 20, ftex=SLABS, block=HO.SKY_TOP)
    k1 = len(m.sectors)
    south = ajarmap.bus(th, *Z((-400, 0)), face=1, first=1, **bus)
    k2 = len(m.sectors)
    north = ajarmap.bus(th, *Z((-400, 144)), face=-1, first=7, slots=(4, 1), **bus)
    for k in (k1, k2):                                   # (the strips before its faces laid under the low sky as the
        m.sectors[k]["ceil"] = BUS_H                     # square's ground: raised with it at the end)
    ajarmap.bus_ends(th, *Z((-400, 0)), livery="E", block=True)
    doors = {n + 1: mouth for n, mouth in enumerate(south)}
    doors[7], doors[8] = north
    for n, (a, b) in sorted(doors.items()):
        if n not in (2, 4, 5):
            blind(th, a, b, (0, 1) if n <= 6 else (0, -1), lt + 10, BUS_VOICE, floors=True)
    th.thing(*Z((0, -24)), VOICE_T, id=BUS_VOICE, args=(2,))     # (on the strip before the south face)
    # door 4: LINE N4, its blind up at the start, frame 127 (this time alone) behind it, VIOLET in it
    a4, b4 = blind(th, *doors[4], (0, 1), lt + 10, 0, tag=SHUT_N4, up=True, floors=True)
    t.frame(a4, b4, (0, 1), DOOR4, only=t.then.when)
    ajarmap.door(m, VIOLET, *th.P(Z((64, 20))), frame=DOOR4)
    # door 5: LINE 5, its blind down at the start, line 5's doorway behind it to the station (made with the station)
    a5, b5 = blind(th, *doors[5], (0, 1), lt + 10, L5_VOICE, tag=SHUT_L5, floors=True)
    th.thing(*Z((192, -24)), VOICE_T, id=L5_VOICE, args=(5, SHUT_L5))
    # >>> the third version: door 2, LINE 2, its blind down at the start, line 2's doorway behind it to the theatre
    a2, b2 = blind(th, *doors[2], (0, 1), lt + 10, L2_VOICE, tag=SHUT_L2, floors=True)
    th.thing(*Z((-192, -24)), VOICE_T, id=L2_VOICE, args=(6, SHUT_L2))
    # <<< the third version
    # >>> the dressing (task map28-dress-b): each door's route plate on the bus's side beside it, at the eye (41..63
    # over the ground: gfx_return_dressb.PLATES), on the piece to the door's right as one faces it (the south face's
    # piece east of the door, door 6's the bus's end; the north face's west of it); over the doors no plate
    for n, (a, b) in sorted(doors.items()):
        th.line(a, b, upper=DOOR_TOP)
        if n <= 6:
            p, q = b, (b[0] + (48 if n == 6 else 64), b[1])
        else:
            p, q = (a[0] - 64, a[1]), a
        th.line(p, q, lower=f"AJ28BP{n}")           # (the bus a block: its face's pictures are its body's lowers)
    # <<< the dressing
    # the lines on the stop's clock (night.zs NightLine, THEN alone: no NOW shutter, the plates the bus's own)
    for x, cause, (first, last), plate, up in ((64, SHUT_N4, N4_HOURS, PLATE_N4, 1), (192, SHUT_L5, L5_HOURS, PLATE_L5, 0),
                                               (-192, SHUT_L2, L2_HOURS, PLATE_L2, 0)):
        th.thing(*Z((x, -2)), LINE_T, angle=270, height=102, args=(STOP_CLOCK, cause, 0, first, last), user_plate=plate)
        t.cause(*Z((x - 16, -32)), cause, 2, tag=cause, start=up)

    # --- the shelter's brass door, locked for the night from both sides (as the museum's), 8 thick; behind it the stair
    # (64 wide: a foot at the ground, two steps of 21 and 22, under a ceiling of 128 so that the door's back shows
    # whole), the landing under the night room's mouth (x 304..448 as before), and east of the stair the hall to the
    # line office, all at LINE: from the stair's second step and the landing the hall is 64 wide
    door_a, door_b = Z((288, -208)), Z((352, -208))
    low = dict(PASSAGE, ceil=128)
    th.sector([Z(p) for p in ((288, -224), (288, -216), (352, -216), (352, -224))], floor=0, **low)
    th.sector([Z(p) for p in ((288, -232), (288, -224), (352, -224), (352, -232))], floor=21, **low)
    th.sector([Z(p) for p in ((288, -240), (288, -232), (352, -232), (352, -240))], floor=42, **low)
    # (the door after the stair's foot: the line between them has the foot as its front, so USE there is the stair's)
    th.sector([Z(p) for p in ((288, -216), (288, -208), (352, -208), (352, -216))], floor=0, ceil=0, wall="AJTRIM",
              ftex="AJTRIMF", ctex="AJTRIMF", light=150)
    hall = dict(PASSAGE, floor=LINE, ceil=LINE + 96)
    th.sector([Z(p) for p in ((288, -304), (288, -240), (448, -240), (448, -304))], **hall)
    th.sector([Z(p) for p in ((352, -240), (352, -224), (448, -224), (448, -240))], **hall)
    th.sector([Z(p) for p in ((448, -288), (448, -224), (528, -224), (528, -288))], **hall)
    th.line(door_a, door_b, upper=BRASS_SKIN, dontpegtop=True, exact=True, special=130, args=(LOCKED_TID,),
            playeruse=True, repeatspecial=True)
    th.line(Z((288, -216)), Z((352, -216)), upper=BRASS_BACK, exact=True, special=130, args=(LOCKED_TID,),
            playeruse=True, repeatspecial=True)
    th.line(Z((288, -240)), Z((352, -240)), upper="AJXW2", dontpegtop=True)

    # --- the line office (floor LINE, lit): the master clock and its winder on the north wall, the second route board
    # in a niche of the south wall, GREEN's far side in the east wall; the night's supplies
    ox1, oy1, ox2, oy2 = OFFICE
    # (its look is the stop's, not the night room's: the shelter's steel, paving and soffit. It is a room of the line,
    # and the stars stop at its door: the session's look at the views, 2026-12-09)
    office = dict(light=184, wall=SHELTER, ftex=SLABS, ctex=SOFFIT)
    office_furniture(m, th, office)                    # (the dressing: the office laid in three strips, furnished)
    th.line(Z((ox1, -288)), Z((ox1, -224)), upper=SHELTER, dontpegtop=True)
    mx = 640                                            # the clock and its winder
    th.thing(*Z((mx, oy2 - 1)), CLOCK_T, id=MASTER, angle=270, height=72, args=(START, 0, 125, 1, 0))
    wa_, wb_ = Z((mx + 16, oy2)), Z((mx - 16, oy2))
    th.cut(wa_, wb_)
    th.line(wa_, wb_, special=130, args=(WINDER,), playeruse=True, repeatspecial=True)
    th.thing(*Z((mx, oy2 - 2)), FIXTURE_T, id=WINDER, angle=270, height=40, args=(MASTER, 0))     # (not on the clock's spot)
    bx = 624                                            # the board: a niche 4 deep, 128 high, its eight lamps
    th.sector([Z(p) for p in ((bx, oy1 - 4), (bx, oy1), (bx + 128, oy1), (bx + 128, oy1 - 4))], floor=LINE,
              ceil=LINE + 128, **office)
    for i in range(8):
        n = i + 1
        p, q = Z((bx + 128 - 16 * i, oy1 - 4)), Z((bx + 112 - 16 * i, oy1 - 4))
        th.cut(p, q)
        th.line(p, q, mid=f"AJR{n}0", exact=True, **({2: dict(id=LAMP2), 4: dict(id=LAMP4), 5: dict(id=LAMP5)}.get(n, {})))
    t.far(Z((ox2, -176)), Z((ox2, -240)), (1, 0), GREEN, floor=LINE, target=DOOR4, now=False, after=False,
          side=False)
    for x, y, kind in ((560, -152, 2049), (600, -152, 2049), (784, -152, 2046), (784, -264, 17),
                       (560, -264, 2012), (600, -264, 2012), (712, -200, 2018)):
        th.thing(*Z((x, y)), kind)

    # --- the night room, clean (ajarmap.way_home): VIOLET's far side in its west end, the brass frame in its east end
    t.used(VIOLET_FAR, "far side VIOLET (THEN alone)")
    t.used(BRASS_FRAME, "the brass frame (THEN alone)")
    ajarmap.way_home(m, *th.P(Z((NX, NY))), VIOLET, far=VIOLET_FAR, floor=LINE, frame=BRASS_FRAME)    # (any door hangs there)
    th.line(Z((304, NY + 256)), Z((448, NY + 256)), upper="AJXW2", dontpegtop=True)
    for xx in (NX, NX + 320):                            # over the far side and the frame, the room's wall
        th.line(Z((xx, NY + 96)), Z((xx, NY + 160)), upper="AJXW2", dontpegtop=True)

    # --- lamps, MAP22's decor, the stop's post (its clock the stop's clock's hour: map28depot.zs)
    for p in LAMPS:
        th.thing(*Z(p), LAMP)
    for kind, x, y in SPOTS:
        th.thing(*Z((x, y)), DECOR[kind], angle=0, args=(1,))
    th.thing(*Z(STOP_POST), DECOR["stand"], angle=0, id=STAND_TID, args=(STAND_AT_2345,))
    square_last = len(m.sectors)

    # --- the station by night (MAP05's, as MAP22 lifts it THEN), line 5's far end in its vestibule, GREEN on its far
    # platform
    ft, fs, keys = len(m.things), len(m.sectors), set(m.lineprops)
    sdx, sdy = th.P(S5((0, 0)))
    station = ajarmap.excerpt(m, map_hinges5.m, (256, 64), sdx, sdy, nailed=False)
    m.things[ft:] = [x for x in m.things[ft:] if x["type"] not in MONSTERS | STATION_PICKUPS | GORE]
    for sec in m.sectors[fs:]:
        sec["light"] = max(96, sec["light"] - NIGHT_DIM)
    station_end = len(m.sectors)
    clock = f"AJ5CK{map_hinges5.LOOK}"
    for key in set(m.lineprops) - keys:              # the concourse's clock: new, going (MAP22 THEN's)
        if map_hinges5.LOOK and m.lineprops[key].get("mid") == clock:
            m.lineprops[key]["mid"] = clock + "N"
    mouth = station[0]
    assert {mouth[0], mouth[1]} == {th.P(S5((352, 0))), th.P(S5((416, 0)))}, station
    ajarmap.doorway(m, DOORWAY5, th.P(a5), th.P(b5), (0, 1), 0, *mouth)
    m.things[-1]["y"] = th.P(Z((192, 24)))[1]       # its leafless door behind the blind (its box from the blind on), not before the mouth
    t.used(150 + DOORWAY5, f"LINE 5's doorway {DOORWAY5}")
    t.used(250 + DOORWAY5, f"LINE 5's doorway {DOORWAY5}, its far end")
    for a, b in (((352, 0), (416, 0)), ((1088, 1280), (1152, 1280))):    # over the mouth and frame 104's place
        th.line(S5(a), S5(b), upper=f"AJ5A{map_hinges5.LOOK}", dontpegtop=True)
    th.thing(*S5(MEGA_AT), 83)
    # >>> the third version: frame 131 in the vestibule's south wall beside line 5's mouth, lit; a standing lamp between
    fa, fb = STATION_FRAME_AT
    t.frame(S5(fa), S5(fb), (0, -1), STATION_FRAME, only=t.then.when)
    th.line(S5(fa), S5(fb), upper=f"AJ5A{map_hinges5.LOOK}", dontpegtop=True)
    m.sectors[-2]["light"] = 208                     # (the recess, lit in the dark vestibule; its stub stays dark)
    th.thing(*S5(STATION_LAMP_AT), LAMP)
    t.cause(*S5((300, 200)), FIGHT3, 2)
    # --- the theatre by night (tools/map_return_theatre.py: MAP03's foyer and cloakroom, the property store), LINE 2's
    # far end in the foyer's south wall
    th_first, mouth2, T3, store_first = THEATRE.build(m, t, th, GREEN=GREEN, STORE_FRAME=STORE_FRAME,
                                                      STORE_TAG=STORE_TAG, STORE_VOICE=STORE_VOICE,
                                                      LOCKED_TID=LOCKED_TID, VOICE_T=VOICE_T)
    d2_first = len(m.sectors)
    ajarmap.doorway(m, DOORWAY2, th.P(a2), th.P(b2), (0, 1), 0, *mouth2)
    dress_mouth2(m, T3, th_first, d2_first)
    m.things[-1]["y"] = th.P(Z((-192, 24)))[1]      # its leafless door behind the blind, as line 5's
    t.used(150 + DOORWAY2, f"LINE 2's doorway {DOORWAY2}")
    t.used(250 + DOORWAY2, f"LINE 2's doorway {DOORWAY2}, its far end")
    # <<< the third version

    # --- the fights (ajarmap.ambush: in a flash, thinned by skill; staged, not tuned) and the station's supplies
    avoid = [th.P(p) for p in (Z((64, -24)), Z((192, -24)), Z((-320, -24)), Z((-192, -24)), Z((-64, -24)),
                               Z((320, -24)), Z((64, 168)), Z((-192, 168)), Z((464, 432)), Z((320, -200)),
                               S5((384, 24)), S5((256, 24)), S5(MEGA_AT), S5((520, 1152)), S5((1952, 470)))]
    avoid += [T3(p) for p in THEATRE.AVOID]
    fsq = Finder(m, first_sector, avoid)
    fst = Finder(m, fs, avoid)
    fth = Finder(m, th_first, avoid)

    def sq(name, n, kind):
        x1, y1, x2, y2 = SQUARE_AREAS[name]
        return [fsq.spot(ab((x1, y1, x2, y2)), R.get(kind, 20), TALL.get(kind, 56)) for _ in range(n)]

    def st(name, n, kind):
        x1, y1, x2, y2 = STATION_AREAS[name]
        return [fst.spot(ab((SX + x1, y1, SX + x2, y2)), R.get(kind, 20), TALL.get(kind, 56)) for _ in range(n)]

    def ta(name, n, kind):                             # the theatre (MAP03's coordinates)
        x1, y1, x2, y2 = THEATRE.THEATRE_AREAS[name]
        return [fth.spot((*T3((x1, y1)), *T3((x2, y2))), R.get(kind, 20), TALL.get(kind, 56)) for _ in range(n)]

    for kind in (2048, 2049, 2012, 2011, 2011):          # the concourse, by the mouth: before the platforms
        m.thing(*st("supplies", 1, 0)[0], kind)
    c1, c2 = 10 + GREEN, 10 + VIOLET
    # >>> the third version: fight 1 (the second version's station company) in the theatre, GREEN first taken down in the
    # property store: the foyer and before the store's door, in waves
    big = ta("arach", 1, ARACH)                       # (the arachnotron's room first: the foyer has its stands)
    ajarmap.ambush(m, c1, SERGEANT, *ta("north", 4, SERGEANT), angle=90)
    ajarmap.ambush(m, c1, CHAINGUNNER, *ta("west", 2, CHAINGUNNER), angle=45)
    ajarmap.ambush(m, c1, IMP, *ta("east", 4, IMP), angle=90)
    ajarmap.ambush(m, c1, DEMON, *ta("north", 2, DEMON), angle=90)
    ajarmap.ambush(m, c1, KNIGHT, *ta("middle", 2, KNIGHT), angle=45, after=3)
    ajarmap.ambush(m, c1, IMP, *ta("cloak", 2, IMP), angle=0, after=3)
    ajarmap.ambush(m, c1, ARACH, *big, angle=270, after=8)
    ajarmap.ambush(m, c1, REVENANT, *ta("middle", 2, REVENANT), angle=90, after=8)
    # fight 3, the station, VIOLET first taken out of frame 131 (the swap): the concourse and the platforms, none within
    # 128 of the frame or line 5's mouth (ambush cause 63: the long cause FIGHT3 set to 1, map28depot.zs)
    c3 = dict(arg=FIGHT3 * 16 + 1)
    ajarmap.ambush(m, 63, IMP, *st("conc", 3, IMP), angle=270, **c3)
    ajarmap.ambush(m, 63, SERGEANT, *st("plat1", 2, SERGEANT), angle=180, **c3)
    ajarmap.ambush(m, 63, CHAINGUNNER, *st("farplat", 2, CHAINGUNNER), angle=270, **c3)
    ajarmap.ambush(m, 63, DEMON, *st("tracks", 2, DEMON), angle=180, **c3)
    ajarmap.ambush(m, 63, KNIGHT, *st("conc", 2, KNIGHT), angle=270, after=4, **c3)
    ajarmap.ambush(m, 63, REVENANT, *st("plat1", 1, REVENANT), angle=180, after=8, **c3)
    # <<< the third version
    # fight 2, the square, VIOLET taken (the swap at door 4)
    ajarmap.ambush(m, c2, IMP, *sq("lane", 4, IMP), angle=270, after=1)
    ajarmap.ambush(m, c2, DEMON, *sq("south", 2, DEMON), angle=90, after=1)
    ajarmap.ambush(m, c2, KNIGHT, *sq("south", 2, KNIGHT), angle=90, after=1)
    ajarmap.ambush(m, c2, REVENANT, *sq("kiosk", 1, REVENANT), angle=90, after=6)
    ajarmap.ambush(m, c2, REVENANT, *sq("porch", 1, REVENANT), angle=0, after=6)
    ajarmap.ambush(m, c2, CACO, *sq("middle", 2, CACO), angle=90, after=6)
    ajarmap.ambush(m, c2, MANCUBUS, *sq("laneW", 1, MANCUBUS), angle=0, after=6)
    ajarmap.ambush(m, c2, VILE, *sq("laneM", 1, VILE), angle=270, after=10, skill=3)

    th_end = len(m.sectors)                         # (the theatre's count below, before the station's cells come)
    station_lamps(m, th, fs, station_end)          # (the dressing: after the fights are placed, on the sectors they saw)

    # --- the square as MAP22's THEN (task square-28; tools/map_return_houses.py): the bus a true block, its body and
    # the door rooms' heads (the heads' control sectors west of everything); the square's open ground to the sky at
    # 512, the houses round it on their feet, the lane's north side the fence alone (task depot-fence); the sky rule
    # asserted
    def inbus(poly):
        x1, y1, x2, y2 = HO.bbox(poly)
        bx = HO.at(HO.BUS_BOX, sqp)
        return bx[0] <= x1 and x2 <= bx[2] and bx[1] <= y1 and y2 <= bx[3]
    used = {s["id"] for s in m.sectors} | {int(v) for s in m.sectors for v in str(s["raw"].get("moreids", "")).split()}
    control = (min(p[0] for poly in m.polys for p in poly) - 512, th.P(Z((0, 0)))[1])
    rooms = [i for i, p in enumerate(m.polys) if inbus(p)]
    next_tag = ajarmap.bus_body(m, *sqp.P(HO.BUS_BOX[:2]), sky=HO.SKY_TOP, tag=BUS_HEAD_TAG, control=control,
                                livery="E")
    assert not used & set(range(BUS_HEAD_TAG, next_tag)), ("MAP28: the bus's head tags are taken",
                                                           used & set(range(BUS_HEAD_TAG, next_tag)))
    for p, q in ((a4, b4), (a5, b5), (a2, b2)):         # a line's blind from behind it (bus_body gave the wall behind's)
        m.lineprops[frozenset((th.P(p), th.P(q)))]["lower"] = BLIND
    # the depot's side of the square as MAP22's THEN (task depot-fence, 2026-12-13; square22, "THE DEPOT'S SIDE OF THE
    # SQUARE"): the depot's porch and YELLOW's canopy roofs under the open sky (3D floors), the depot's wall under the
    # fence (the wicket's squeeze keeps its head: a 3D floor down to 112), the yard's walls the garage's and its wings'
    depot_tag = next_tag
    dctl = (control[0] - 256, control[1])
    square22.depot_fascia(sqp, EDGE["depot"])
    square22.porch_posts(m, sqp, "0")                      # (task notes-porch-30: its posts under its outer corners)
    square22.roof_over(m, sqp, square22.DEPOT_PORCH, 128, square22.FENCE_TOP, tag=depot_tag, control=dctl, light=lt,
                       sides=EDGE["depot"])
    square22.canopy_posts(m, sqp, "0")                     # (task notes-square: its posts under its outer corners)
    square22.roof_over(m, sqp, square22.CANOPY, square22.FENCE_TOP, square22.FENCE_TOP + 16, tag=depot_tag + 1,
                       control=(dctl[0], dctl[1] + 96), light=lt, sides="AJTRIM")
    band, depot_end = square22.band(m, sqp, fence=FENCE, brick="AJJ1DB0", top="AJJ1OC", west=HO.HOUSE_W,
                                    east=HO.HOUSES_E, t="0", light=lt,
                                    low=((-32, 544 - ajarmap.DEPTH - square22.YELLOW_STUB, 32, 544),),
                                    leaf=((square22.DGATE[0], 448, square22.DGATE[1], 464),), porch=(416, 512),
                                    porch_brick=LANE_BRICK, entered=True, tags=(depot_tag + 2, depot_tag + 4),
                                    control=(dctl[0], dctl[1] + 192))
    pinkyard22.crew_door(sqp, lt, THEN)     # the crew's room over the garage as MAP22's THEN: its doorway shut for the night
    dressed = square22.garage(m, sqp, t="0")
    # ... its fire stair held up, the landing before its shut hole (map_return_depot: over the stand), the porch over it
    h1, _, h2, _ = pinkyard22.HOLE
    depot_end = pinkyard22.iron(m, sqp, THEN, lt, (dctl[0] - 256, dctl[1]), first=depot_end, held=True,
                                sill=(h1, 992, h2, 994)).stop
    assert not used & set(range(depot_tag, depot_end)), ("MAP28: the depot's roofs' tags are taken",
                                                         used & set(range(depot_tag, depot_end)))
    raised = HO.raise_square_sky(sqp)
    feet, fronts = HO.houses(sqp, lt)
    rule = HO.sky_rule(sqp)
    # THEN's night sky (MAP07's stars, map_return_depot.sky's transfer) over everything of the square and the street
    # open to it: the street runs south of the half of the shift, where map_return_depot.sky() does not reach
    tagged, town = 0, HO.at((-640, HO.HS["CROSS"][0], 640, 448), sqp)
    for s, poly in zip(m.sectors[first_sector:], m.polys[first_sector:]):
        if s["ctex"] != "F_SKY1" or not HO.inside(HO.bbox(poly), town):
            continue
        ids = str(s["raw"].get("moreids", "")).split()
        if s["id"] == SKY_TAG or str(SKY_TAG) in ids:
            continue
        if not s["id"]:
            s["id"] = SKY_TAG
        else:
            s["raw"] = dict(s["raw"], moreids=" ".join(ids + [str(SKY_TAG)]))
        tagged += 1
    MEASURE.append(f"MAP28's square as MAP22's THEN: the bus a block ({len(rooms)} rooms, head tags {BUS_HEAD_TAG}.."
                   f"{next_tag - 1}); {raised[0]} sectors raised to the sky at {HO.SKY_TOP}, {raised[1]} closing strips; "
                   f"{len(feet)} feet, {len(fronts)} fronts; the depot's wall under the fence {len(band)} sectors, the "
                   f"garage's dressing {len(dressed)} pieces; the sky rule: {rule[0]} "
                   f"sectors of the bus, {rule[1]} feet, {rule[2]} fronts; the street {street_end - street_first} "
                   f"sectors; {tagged} more sky sectors under the night's sky")

    MEASURE.append("MAP28 the last part, by the clock (third version): MAP22's square THEN at night (MAP22 + (2176, 1728) "
                   f"NOW); door 4 (N4) frame {DOOR4} with VIOLET behind blind {SHUT_N4}; door 5 (LINE 5) doorway "
                   f"{DOORWAY5} behind blind {SHUT_L5} to MAP05's station at MAP22's x {SX}, frame {STATION_FRAME} in its "
                   f"vestibule; door 2 (LINE 2) doorway {DOORWAY2} behind blind {SHUT_L2} to MAP03's theatre (MAP03 + "
                   f"({THEATRE.TX}, {THEATRE.TY + 1024}) NOW), the property store's frame {STORE_FRAME} with GREEN, its door "
                   f"bolted (tag {STORE_TAG}); the master clock {MASTER} and winder {WINDER} in the line office, GREEN's far "
                   f"side {GREEN_FAR}; VIOLET's far side {VIOLET_FAR}, the brass frame {BRASS_FRAME}; ambushers placed: "
                   f"the theatre {len(fth.taken)}, the square {len(fsq.taken)}, the station {len(fst.taken) - 5}")
    MEASURE.append(f"    the station: {th_first - fs} sectors (with frame 131), its places {station}; the theatre and the "
                   f"store {th_end - th_first} sectors (the store from {store_first - th_first})")
    del square_last
    return MEASURE
