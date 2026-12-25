"""MAP27 "Vacant Possession" on Refueling Base, stage 1 (PLAN.md, "MAP27: another house, Refueling Base", and "MAP27 on
Refueling Base: stage 1 as built (2026-12-05)"; the rules of its doors the hinge lab's, "The hinge lab (built
2026-12-05)": tools/map_hinge.py, src/zscript/hinge.zs). Built by tools/classic.py (levels(): MAP27) into
build/ajar-classic.pk3 only, from the player's own doom2.wad: nothing of id's is in this file, only indices of Refueling
Base (the IWAD's MAP10, its checksum in classic.CHECKSUMS), offsets and the names of id's textures. src/zscript/map27.zs
is the level's code, tools/puzzle27.py its model (tools/build.py runs it), src/zscript/map27test.zs its tests.

Refueling Base twice, at two times of then.zs (ajarthen.Times(before=True, old=True)), ten years apart:
  * AFTER, Doom's time, at MAP10 + (SHIFT, 0): then.zs's THEN; frames and far sides there have the NOW id + 20, sector
    tags 10000 +. id's level: id's monsters, items, cards and traps by skill, id's lifts and teleporters (the monsters'
    903, 904, 905, 907; the player's 1011, from the store's closet 27 to the cave's ledge 180); the player starts on
    id's start with empty hands. Changed, and nothing else: the three hinge doorways (1, 2, 3 = id's door sectors 44,
    65, 162) and what hangs in them follow the eve (hinge.zs); id's exit 149 cut away at both times (its switch 784
    with it) and Ajar's passage to the night room in its place, from id's exit door 152, which opens from inside too
    (its inner face 786: Door_Raise by the tag NIGHT_DOOR_TAG); id's two back passages (BACK_PASSAGES: the store to the
    south-east hall, the hall to the cross-shaped hall) cut away at both times, their mouths wall, and id's switch for
    door 81 (DEAD_SWITCH, line 369) a plain wall; the ten-year door's frame (TEN) in the start room's south wall.
  * the EVE, ten years earlier, at MAP10 + (2 x SHIFT, 0): then.zs's BEFORE, ids + 40, tags 20000 +. The same walls,
    lit, empty: no monsters, no items, no cards, no locks, nothing that hurts; every teleporter and every walked trigger
    inert. Doorways 1 and 3 are hinge doorways; every other door of id's stands open (ARCHES); id's lifts are inert too,
    their floors as the map starts them (LIFTS: they led only to id's secret closets; since 2026-12-08), and so is the
    block 25 in the canteen (BLOCK25: a plain pier of the house, its top at 240; since 2026-12-08, the second round);
    what was done with each of id's 30 shut sectors is in the build's notes (EVE_NOTES). Its look (eve_look, look27.py):
    the Institute's, room by room from looktry.HAND["MAP10"]; door 3 and the night room's are the Institute's ordinary
    colour doors, YELLOW, VIOLET (hinge.zs Colour, tools/gfx_hinge.py EVE_COLOUR); AFTER id's leaves with no numeral
    (BIGDOOR1). The Flip is GREEN and PINK (its own pictures, gfx_hinge.make_flip's MAP27 set).
  NOW (the AjarThen thing's own time, at x 0) has nothing.
  The Chasm (chasm(): MAP24's ledge cavern behind doorway 3 by a leaf, or the gate) is sewn in at both times, north of each house, and
  shares our clock (PLAN.md, "MAP27: The Chasm at war at both hours, one place", 2026-12-06; Vadim, 2026-12-08: the
  eve's copy is The Chasm ten years before AFTER's): Doom's at both, the two copies the same (id's tenants, items,
  nukage, lava, secret and lines); what is done in it on the eve is so AFTER (map27.zs), nothing AFTER reaches back.

The doors (hinge door n: AjarDoor args[1] HINGE, args[0] its far side FAR0 + n; hinge.zs). Since the second version's
stage (a) (PLAN.md, "MAP27, the second version, stage (a): the Flip door, doorway 2 walled", 2026-12-07) the Flip in
place of doors 1 and 2 (GREEN, the store's, and PINK, the hall's):
  F  the Flip (hinge.zs FLIP, the flip lab's rule): one 128 wide door with two far sides, GREEN, the store (doorway 1's
     far face: sector 44, frame face line 215 toward the yard 42, far face 214 into the store 43; FlipA, its first)
     and PINK, the south-east hall (doorway 2's far face 202 into the hall 63, FLIP_HALL; FlipB). Hung, it opens onto
     the side that is next, and the other turns next. Leans on the eve in XA (room 144), in plain view from door 148's
     arch (LEAN), where door 1 leaned.
     Doorway 2 is no more: its yard side (the vestibule 64) is cut away at both times, so that 199 is the yard's south
     wall, flush with its neighbours (hall_side); its door sector 65 is the PINK side's recess, open at both times, its
     frame face 201 the recess's back.
  3  the exit's: id's 162's leaf (BIGDOOR1). Doorway 3 (sector 162, frame face 701 toward the octagon's 160, id's
     yellow card lock; far face 700 into XA 161). Leans on the eve on The Chasm's far platform (CHASM_LEAN).
  4  the night room's door: id's BIGDOOR6 by name, no numeral; no doorway of its own (its far side NIGHT_FAR, 324 AFTER,
     344 on the eve, the night room's west end). Hung on the eve in doorway 1 from the first tic (HUNG0): AFTER its old
     self hangs there in Doom's manner, opening onto the night room.
  8, 9, 10  The Chasm's three leaves L, M, R (since stages (b) and (c), PLAN.md "MAP27, the second version, stages (b)
     and (c)", 2026-12-07; in place of The Chasm's door 5, which is no more): 128 wide each, the gate lab's art
     (hinge.zs LEAF0). On the eve L leans in the study (LEAN 8: the console room 55, behind id's door 69's arch,
     against its west wall, facing east, the way in, Doom's own things round it, eve27.study27; where The Chasm's door
     leaned in the study's own branch; until 2026-12-07 in the cave 167, which is bare), M in the store at the aisle
     cross (LEAN 9), R on The Chasm's far platform beside YELLOW (CHASM_LEAN 10). Their far sides (FAR0 +
     8..10, 328..330 AFTER / 348..350 on the eve) are the gatehouse's west wall, a third each. They hang in the hinge
     doorways like any door, and in the row: three frames flush in id's line 409, HL's east wall (gate_row; ROW0 107:
     127..129 AFTER / 147..149 on the eve). The gatehouse (gatehouse(): The Chasm's dress, off corridor 50, so of The
     Chasm, at war at both hours) has the picture that breaks when the leaves hang out of order, and the gate's posts
     (hinge.zs). The tenant (hinge.zs TenantTick, rule T): the three in order and no tenant alive, a spider mastermind
     comes through the gate into HL and stays there. The burst wall (burst_wall: id's line 827, HL's east wall south
     of the row's niche): AFTER a hole (HOLE_TAG) into the pocket (POCKET) exactly while a tenant lives in HL on the
     eve; on the eve the pocket is an alcove of HL. Its clues (PLAN.md, "MAP27: the secret way's clues and its count",
     2026-12-08): AFTER while whole the hole's face toward HL is the eve's mouth bricked up (MOUTH_ID, gfx_hinge.BRICK27;
     hinge.zs HoleFaces27), and the pocket AFTER is a counted secret (pocket()): 18 in the level.
Every hinge doorway is made 32 deep face to face (map_hinge.deepen), its faces portal lines, its frame NO_TENYEAR; the
PINK side's recess the same depth.

The night room (night_room), the same room at both times, 320 by 256 at NIGHT (west of the exit's rooms, in the void
between the cave 109 and the ledge 180), floor 16 (the exit's). Its passage (PASSAGES: 64 wide, plain) runs north from
id's exit door 152 over 149's place, sewn to the door's inner face 786 (Piece.seam), then west to the night room's
south wall. AFTER: the usual night room (ajarmap.way_home's cells and look), the brass frame BRASS (210, 128 wide) in
its east end, the night room's door's far side in its west end, both mouths HOME_MOUTH. On the eve the same room bare
and lit, the brass frame's twin (230) a bare doorway.

Ids: hinge doorways 131, 133 AFTER / 151, 153 on the eve (frame faces), far faces 321, 323 / 341, 343 (321 / 341 the
Flip's GREEN side), the Flip's PINK side 322 / 342; the night room's
door's far side 324 / 344; the ten-year frame 121 / 141 (hinge.zs TEN_A, TEN_E); the brass frame 210 / 230; the way
out's mouths 590 (AFTER only); the leaves' far sides 328..330 / 348..350, the row 127..129 / 147..149, The Chasm's far
doorway 125 / 145; the found door's frame 124 / 144, its far side 221 / 241 (RED's); the hole's sector tag HOLE_TAG.

The found door (stage 2, as built for Monster Condo: map_hinge.found_room, hinge.zs FOUND_A / FOUND_E): Ajar's RED, 64
wide, hangs AFTER from the first tic, new and open, in frame FOUND_FRAME (124) in the east wall of the pocket behind the
burst wall (pocket(): FOUND_MOUTH, since stages (b) and (c); the cave's bay is plain cave again). AFTER the pocket is
shut but while the wall is burst; on the eve it is an alcove of the south-east hall in the Institute's dress, the
frame's twin (144) bare. Its far side is in the west wall of the found room (FOUND_ROOM), in the void east of the hall:
on the eve the lever of the cause, AFTER the gate (shut until the cause is 1) and the secret night room behind it
(secret_room, since 2026-12-16: its own door, BLUE, hung in its brass frame ends the level by secretnext, MAP34; until
then a short passage, secret_way, Exit_Secret).

The parts check (parts(): the build fails unless it holds): each house flooded on foot from its places' seeds, the
hinge doorways shut (the PINK side's recess is HL's); on the eve four parts, W (with the cross-shaped hall, the console room and the cave), ST, HL and
XA + XB + NR (HL with the pocket PK); AFTER, id's doors taken as passable (148 from XA only), W with the cave by door 174, ST with its one-way
teleporter to the cave (and so W), HL, XA + XB + NR (XB not back to XA). FR (the found room, its gate and the
secret night room, Ajar's own map) is a part of its own at both times, joined to the pocket only by the found door's frame
(fr_check()).
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import ajarmap
import classic as C
import eve27
import look27
import map_hinge as H
from ajarthen import Times, THEN, BEFORE

from udmf import Map

HOUSE = "MAP10"                  # Refueling Base (its checksum in classic.CHECKSUMS)
SHIFT = H.SHIFT                  # AFTER is MAP10 + (SHIFT, 0), the eve MAP10 + (2 SHIFT, 0); NOW (x 0) is empty
AFTER_N, EVE_N = H.AFTER_N, H.EVE_N
HINGE, THEN_ID, FRAME0, FAR0 = H.HINGE, H.THEN_ID, H.FRAME0, H.FAR0
DOORS = {1: dict(sector=44, frame=215, far=214, tex="BIGDOOR4"),
         3: dict(sector=162, frame=701, far=700, tex="BIGDOOR1")}
# doorway 2 as id built it: its door sector the Flip's PINK side's recess, its far face that side (hall_side), its yard
# side (the vestibule YARD_MOUTH) cut away
HALL = dict(sector=65, frame=201, far=202, tex="BIGDOOR4")
STROBE_SLOW = 67                 # (UDMF's dLight_StrobeSlow, id's sector type 3)
YARD_MOUTH = 64                  # 24 deep, between the yard 104 (line 199) and doorway 2's frame face 201
YARD_SOUTH = (189, 199, 185)     # the yard's south wall, east to west (x 704..384, y -128): ASHWALL4 laid on unbroken
FLIP = H.FLIP_N                  # the Flip: hinge.zs FLIP (6)
FLIP_STORE, FLIP_HALL = 1, 2     # its sides: FAR0 + 1 (doorway 1's far face, the store), FAR0 + 2 (HALL's, the hall)
# the face lines kept as they are by the eve's look and kept clear of its things (look27.apply, eve27.check)
FACES = {1: DOORS[1], 2: dict(far=HALL["far"]), 3: DOORS[3]}
NIGHT_DOOR = 4                   # the night room's door: hinge door 4 (no doorway of its own)
NIGHT_FAR = FAR0 + NIGHT_DOOR    # 304: its far side, 324 AFTER, 344 on the eve
HUNG0 = 1                        # the doorway the night room's door hangs in on the eve as the level begins
# Where the doors lean on the eve as the level begins (MAP10's own coordinates, facing; the sector each must stand in);
# door 3 in The Chasm (CHASM_LEAN). The far side each is placed with: LEAN_FAR
# (the gate as a loop, 2026-12-21: the Flip no longer leans in XA's room 144: it hangs on the eve from the first tic in the
# brass frame's twin, PINK, onto the hall: night_room(), FLIP_HUNG0)
# (Doom's part follows its door, 2026-12-21: the gate's left leaf no longer leans in the study: it hangs on the eve from
# the first tic in the frame S, in hall 58: S_FRAME, S_CUT)
LEAN = {9: (1183, 1600, 180, 0)}        # the gate's middle leaf: the store, where its two aisles cross (x 1087..1280,
                                        # y 1537..1662), facing west, down the aisle from the store's west side
LEAN_FAR = {FLIP: FAR0 + FLIP_STORE, 9: FAR0 + 9}
# Doom's part follows its door (PLAN.md of that name, 2026-12-21; tools/puzzle27v2.py VARIANT OUTANY): the frame S, for
# the gate's leaves only (hinge.zs Refuses), 128 wide, at both times; the left leaf hangs in it on the eve from the first
# tic. Since the second rough version (2026-12-22) it stands in the end wall of hall 58's south arm (line 447, 256 wide,
# clear of the pier's back, facing north up the hall): room 70, the four columns, is a memorable place and stays as it
# was. Of the hall's walls the frame fits (cut_place) it is the clean one for Vadim's renderer: the map ends behind it
# (tools/portalcheck.py: through a frame in the north arm's end wall, line 431, or the closet 71's, 526, the south-east
# hall 62 behind it could be drawn into the hall seen from the gatehouse).
# He starts AFTER in hall 58, looking down it into room 70 (Vadim's picture 6), inside Doom's first part (DOOM_AREA).
S_FRAME = 106                    # 126 AFTER, 146 on the eve (hinge.zs S_A, S_E)
S_CUT = (447, 96)                # from (736, -1920) to (608, -1920)
S_MOUTH = ((736, -1920), (608, -1920))
S_AT = (672, -1896, 90)          # the leaf hung in it: 24 in front of its face
S_SEC = 58
S_LEAF = 8
START_THING, START_AT = 3, (320, -1168, 0)      # id's player 1 start (in room 134), and where it stands now
GUN_THING, GUN_AT = 99, (416, -1216)            # id's shotgun, which lay by id's start (-864, 1952): by the new one
# Three boxes of shells for one who begins here with the pistol (Vadim, 2026-12-25: "Every map should work from pistol start";
# PLAN.md, "MAP27: shells for a pistol start, as built"), at every skill: one by the shotgun, straight before him as he begins; two in
# the gatehouse before its passage's mouth, side by side (MAP10's frame), where every way from the leaves to the ledges goes. The
# gatehouse is The Chasm's, so these two lie there at both hours, a pair each (map27.zs itemA, itemE): taken on the eve, gone AFTER.
SHELLS_T = 2049
SHELLS_START = (416, -1168)
SHELLS_GATE = ((1176, 4200), (1176, 4248))
# Doom's first part AFTER: what is reached from hall 58 without door 166 (id's sectors; doom_area() floods it and refuses
# another set), marked user_doom27 1, the rest of the house AFTER 2 (map27.zs: still until Doom is out)
DOOM_DOOR = 166
# Door 166 is the Institute's fire door at both times (2026-12-22, Vadim: "this door should be closed (kind of fire-door
# that we had in map25)"): shut on the eve too, MAP25's steel leaf on both faces, its jambs MAP25's trim, AFTER both
# rusted (MAP25's own AFTER); a Doom door by the player's USE (150 tics), no monster opens it or passes it
# (blockmonsters) until it is burst (map27.zs BurstDoor).
FIRE_FACES = (75, 76)            # its two faces: 164 | 166, 165 | 166
FIRE_JAMBS = (63, 64, 65, 66, 67, 68)     # one-sided, of 164, 166, 165
FIRE_LOOK = {False: ("AJ0B0128", "AJ0TRIM", "AJ0TRIF"), True: ("AJBO0128", "AJTRIM", "AJTRIMF")}   # (by eve)
# its cards: id's line, along it, the foot over the floor: the octagon's slanting wall just south of the door, and the hall
# 58's wall (96 wide) south of it
FIRE_CARDS = ((47, 42), (72, 48))
FIRE_CARD_Z = 76
# The eve's own small company in Doom's first part from the start: it came through the open leaf (type, x, y, angle)
EVE_COMPANY_TID = 640
EVE_COMPANY = ((3001, 800, -1640, 135), (3001, 780, -1800, 110), (3001, 1040, -1180, 180), (3002, 860, -1080, 180),
               (3002, 960, -1270, 180), (3005, 880, -1700, 130))
DOOM_AREA = {54, 55, 56, 57, 58, 59, 60, 61, 66, 67, 68, 69, 70, 71, 72, 100, 101, 165, 175, 176, 177, 178}
MUSIC = C.MUSIC["MAP27"]         # the house AFTER plays MAP27's own (D_ROMER2), as before, not Refueling Base's

# id's 30 shut sectors (the door sectors that stand shut as the map begins: rooms.txt of the outline)
SHUT = (6, 15, 28, 29, 30, 37, 44, 52, 65, 69, 72, 75, 76, 81, 85, 87, 89, 94, 108, 111, 112, 114, 116, 138, 140, 148,
        152, 162, 166, 174)
EXIT_SECTOR = 149                # id's exit, cut away at both times (its switch 784 with it)
BACK_PASSAGES = (78, 79, 80, 81, 85, 74, 75, 76)    # the store to the hall, the hall to the cross-shaped hall: cut away
DEAD_SWITCH = 369                # id's switch for door 81 (in the store's bay 32): no special, the wall's own texture
# the eve: every shut sector that is no hinge doorway and not cut away, an open arch or closet
ARCHES = tuple(s for s in SHUT if s not in BACK_PASSAGES and s not in [d["sector"] for d in DOORS.values()]
               and s != HALL["sector"])
# the lines that open them from afar (they go inert on the eve): line -> what it opens
TRIGGERS = {296: "the gun line for closet 6", 255: "the gun line for closet 15", 374: "the gun line for door 29",
            334: "the gun line for closet 37", 337: "the gun line for closet 52",
            999: "the switch for doors 28 and 30 (26's east wall)", 520: "the walked line for door 69 (in 58)",
            950: "the walked lines round the light 73 for closets 87, 89", 951: "", 952: "", 953: "",
            465: "the walked line for the blue card's closet 94 (in 84)", 9: "the walked line for pods 111, 114",
            98: "the walked line for pod 112", 103: "the walked line for pod 116",
            602: "the walked lines for door 140 (in 119)", 603: ""}
TELEPORTS = (903, 904, 905, 907, 1011)              # the monsters' four and the player's one: inert on the eve
# id's lifts' lines (592 walked over): working AFTER; inert on the eve (Vadim, 2026-12-08, from play: their faces there
# are plain wallpaper, an invisible switch; they lead only to id's secret closets, the low passage and 176's dead end,
# and the eve counts no secrets), their floors as the map starts them
LIFTS = {590: 177, 855: 177, 946: 59, 592: 176}
# id's switches round the block 25 in 24 (lower it): working AFTER; inert on the eve as the lifts (Vadim, 2026-12-08,
# from play: "This still working in institute"), the block a plain pier there, its floor as the map starts it (240)
BLOCK25 = (821, 822, 823, 824)
LIFT_SECTORS = (177, 59, 176, 25)    # id's lifts (the parts check AFTER takes their floors as meeting any floor)
EVE_LIFT_SECTORS = ()            # ... on the eve none (all inert)
NIGHT_DOOR_TAG = 960             # sector 152's tag AFTER (10960): its inner face 786 opens it by tag
SEAM = (786, (-1664, -736), (-1600, -736))     # 786 as trim() turns it (front 152): its first vertex, its second
# the passage: north from door 152 over 149's place, then west to the night room's south wall (x1, y1, x2, y2); it
# opens into the room over x -2160..-1968, so that the room's candelabrum at its corner (288, 48) stands inside it, by
# the mouth's east end, not in a narrow mouth's way (the way in at x -2096)
PASSAGES = ((-1664, -736, -1600, -616), (-2160, -680, -1664, -616))
NIGHT = (-2288, -616)            # the night room's south-west corner (320 by 256): x -2288..-1968, y -616..-360
NIGHT_FLOOR = 16                 # the exit's floor
PASSAGE_H = 128
BRASS = ajarmap.HOME             # 190: 210 AFTER, 230 on the eve
STUB_W = 80                      # a 128 wide recess's stub (MAP26's: a mancubus, an arachnotron)
TEN = 101                        # the ten-year frame: 121 AFTER, 141 on the eve (hinge.zs TEN_A, TEN_E)
TEN_CUT = (78, 80)               # the start room 134's south wall (y 2048, x -1216..-1408), from 80 along: x -1296..-1360,
                                 # beside the player's start (-1312, 2080): a quarter turn right from its facing (east)
TEN_LEAN = (-1252, 2068, 90)     # the ten-year door AFTER, leaning east of its frame against the same wall, facing north
HOME_MOUTH = ajarmap.HOME_MOUTH
# the eve's night room and its recesses: bare and lit
EVE_ROOM = dict(wall="WOOD8", ftex="FLOOR5_4", ctex="FLAT5_2")
EVE_TRIM = ("WOOD8", "FLOOR5_4")
NIGHT_COLOUR = ajarmap.VIOLET    # the night room's door on the eve in the Institute's look (hinge.zs Colour): its far side
                                 # wears VIOLET's surround (AJTR5, AJTF5), as a colour door's far side in every level
BRASS_TRIM = ("AJXA", "AJXAF")

# --- The Chasm (Doom II's MAP24, its ledge cavern) behind its door: a piece of its own at each time ------------------
CHASM = "MAP24"                  # its checksum in classic.CHECKSUMS
AFTER_C, EVE_C = 3, 4            # the pieces' numbers: AFTER's tags 30000 +, the eve's 40000 +
CHASM_D = (2048, 4992)           # MAP24 + (SHIFT + 2048, 4992) AFTER, + (2 SHIFT + 2048, 4992) on the eve: north of the
                                 # house (Refueling Base ends at y 2304; the cavern begins at 2600), inside each time's x band
# the lab's 18 sectors but the door 179 (its place is the far side's recess), the block 51 in corridor 50, and what lies
# wholly inside the cavern: the nukage's north end 2 with its pad 3 and the pier 5 there, the island 64
CHASM_KEEP = (0, 24, 25, 26, 31, 50, 54, 62, 63, 178, 60, 61, 52, 53, 30, 1, 27, 51, 2, 3, 5, 64)
CHASM_FAR_TRIM = ("METAL7", "FLOOR7_1")     # the leaves' far sides' surround (The Chasm's door's, stage (a))
DK = 105                         # the far doorway (the model's FAR): 125 AFTER, 145 on the eve (hinge.zs DK_A, DK_E)
DK_CUT = (267, 0)                # line 267 (platform 31 to sector 6, cut away), 128 wide
DK_TRIM = ("METAL5", "FLOOR7_1")
# the found door (map_hinge's, Ajar's RED)
FOUND_FRAME, FOUND_COLOUR = H.FOUND_FRAME, H.FOUND_COLOUR
# Since stages (b) and (c) (2026-12-07) the found door, its frame and the found room are behind the burst wall (the
# survey's B1, v2's readings 8 and 9): the frame in the pocket's east wall (Ajar's own map), the cave's bay plain
FOUND_MOUTH = ((2304, -432), (2304, -496))  # the frame's mouth in the pocket's east wall (x 2304), facing west
FOUND_STUB = 20                  # its recess 16 + 20 deep behind it (to x 2340)
FOUND_AT = (2280, -464)          # the found door hung AFTER: 24 in front of the frame's face, in the pocket
FOUND_ROOM = (2432, -640, 2624, -448)       # the found room (192 by 192; its far side's recess south of it, the secret
                                            # way north to y -240), in the void east of the pocket
FOUND_FLOOR = 0                  # the pocket's floor (the hall's)
# The secret night room behind the gate (2026-12-16, PLAN.md "MAP27: the secret night room, as built"; Vadim's note on
# his image5: "secret exit ... Should be our usual way-out"), AFTER only: 64 of passage north of the gate, then the room,
# 320 by 256 (the night room's, rose: MAP15's secret way out), BLUE's far side in its south wall and the brass frame
# SECRET_HOME (only BLUE) facing it in the north wall, as way_home's two ends turned a quarter; BLUE, the room's own door,
# stands on its rack in The Chasm AFTER (RACK_AT; until 2026-12-22 it leaned against the room's east wall). The far side's recess and stub (64) keep 16 clear of the found room
# and of the passage, the room 16 clear of the pocket (x 2304).
SR_PASSAGE = (2528, -432, 2592, -368)      # behind the gate (x 2528..2592, y -448..-432)
SR_ROOM = (2320, -368, 2640, -112)
SR_MOUTH = (2416, 2480)                     # the far side's and the frame's mouths (x), 64 wide, and the runner between them
SR_COLOUR = ajarmap.BLUE                    # the room's own door: MAP27 uses every other plain colour
SR_FAR = ajarmap.far_id(SR_COLOUR) + THEN_ID * THEN      # 222: its far side AFTER (then.zs FarAt), the frame's home
# BLUE on its rack (2026-12-22, PLAN.md "MAP27: Doom's part follows its door, the full version, part 2", point 1; the study's
# B2os-CP; src/zscript/rack27.zs, tools/gfx_rack27.py): on The Chasm's far platform 31, AFTER alone (MAP24's own numbers), along
# its north-west edge, 12 in from it, facing south-east, over the pit to the gatehouse: its middle 92 along the edge from the
# west point, where the ledge comes in, so that the way in and the far doorway stay clear. RACK_HEAD: its lamp's foot. The
# same lamp over its frame, SR_LAMP_Z over the floor.
RACK_AT = (-2934.5, 504.5, 315)
RACK_T, RACK_LAMP_T = 20910, 20911
RACK_HEAD = 112
SR_LAMP_Z = 120
# and once more in the gatehouse AFTER, on its west wall just north of the passage's mouth (line of 64, MAP24's x -904, y -704
# to -640; the mouth y -832 to -704), MOUTH_LAMP_Z over the floor: the clue that BLUE's light belongs to the way over the
# ledges, in sight from his walk between the gate's old leaves (x -860, y -960 to -1216). Not on the ledges: beams 8 wide.
MOUTH_LAMP_Z = 96
# while AFTER is still the eve's things stand there too in the rooms he walks from door 166 to the ten-year door and in
# those seen from that way (tools/eve27.py's rows; map27.zs KeepThings; PLAN.md, the full version, part 2, point 5): the
# octagon, the round hall, the corridor 123 and room 134 with their wing; in sight (map27test.zs SeenFromTheWay) the canteen,
# the yard, the way 117 to the boilers
KEEP_ROWS = ("G1", "G4", "G11", "M7", "G2", "M1", "G5", "M3", "G12")
GATE_LINE = 953                             # the gate's line on FR's side: no wide door through it (hinge.zs Narrow)
NO_TENYEAR = 9                   # a frame's args[4]: no ten-year door (then.zs)
# door 3 (YELLOW) and the gate's right leaf on the eve on platform 31 (MAP24's own coordinates; the platform is the
# diamond (-3008, 448), (-2912, 544), (-2880, 512), (-2880, 384), (-2912, 352), the far doorway its east side): each
# along one of the two west edges where the ledge comes in, 12 in from it and 72 along it from the west point, facing
# the platform's middle, so that the far doorway between them is clear and neither stands before the other
CHASM_LEAN = {3: (-2948, 490, 315), 10: (-2948, 406, 45)}
DEST = (-1136, -1100, 90)        # the pads' destination in corridor 50 (where the ledges begin), facing north

# --- the gate (the second version's stages (b) and (c), PLAN.md 2026-12-07; its rules the gate lab's, hinge.zs) -------
# Three Doom leaves, hinge doors 8 (left), 9 (middle), 10 (right) (hinge.zs LEAF0), each with its own far side in the
# gatehouse's west wall (FAR0 + n: 328.. AFTER, 348.. on the eve), side by side; the row of three frames flush in the
# south-east hall's east wall (ROW0 + k: 127.. AFTER, 147.. on the eve), so that in order the three are one opening 384
# wide onto the gatehouse. The row's mouths and the far sides are the same three by one translation (MAP10's frame):
# (1984, y) -> (GATE_X, y + GATE_TOP - ROW_TOP).
LEAVES = (8, 9, 10)
ROW0 = 107
ROW_LINE = 409                   # id's: the hall's east wall, (1984, 320) to (1984, -128): the row from its north end
ROW_TOP = 320                    # left y 320..192, middle 192..64, right 64..-64 (the last 64 wall)
GATE_HIGH, GATE_STUB = 128, 160  # (map_hinge's: a spider mastermind, 100 high, radius 128, fits, and stands behind a line)
GATE_X, GATE_TOP = 1144, 4096    # the far sides in the gatehouse's west wall: left y 4096..3968, middle ..3840, right ..3712
GATEHOUSE = (1144, 3648, 1656, 4352)        # (MAP10's frame: The Chasm is MAP24 + CHASM_D), north-east of corridor 50
GATE_PASSAGE = (1016, 4160, 1144, 4288)     # from 178 (id's blue door's face, line 146) east into the gatehouse
GATE_SEAM = (146, (1016, 4288), (1016, 4160))   # line 146 as trim() leaves it (front 178): its first vertex, its second
GATE_LOOK = dict(wall="METAL", ftex="FLOOR7_1", ctex="FLOOR4_5")     # The Chasm's own steel (its rooms' METAL; corridor
                                 # 50's METAL2 read black from the hall), corridor 50's floor and ceiling
GATE_LIGHT = 208                 # (lit so that the room's walls show through the gate as a room going back)
DAIS_APEX = 1160                 # the dais: a triangle on the floor, its base the far wall over the gate's width (x 1656,
                                 # y 3712..4096), its apex at the gate (x 1160, y 3904): its red lights run from the gate
                                 # to the far wall, so that the room's depth is read at once; one picture, which the gate
                                 # out of order shows cut (PLAN.md, the gate lab: "the gatehouse's picture")
DAIS_LOOK = dict(wall="SP_HOT1", ftex="TLITE6_5", floor=8, light=208)
TORCH = 46                       # id's tall red torch, at the far wall's two ends of the dais
# the burst wall: the hall's east wall's other half (id's line 827, (1984, -256) to (1984, -672); the survey's B1), the
# pocket behind it (v2's PK) and the found door's frame in the pocket's east wall
HOLE_LINE = 827
HOLE = (1984, -528, 2016, -400)  # AFTER the hole (hinge.zs HOLE_TAG: shut, its ceiling on its floor, until burst; 112
                                 # high when burst); on the eve the alcove's mouth, 128 high, always open
HOLE_TAG = 952                   # (hinge.zs HOLE_TAG)
EVE_HOLE_TAG = 956               # the gate as a loop (2026-12-21): the eve's hole, shut too until the tenant comes into the
                                 # hall, then burst for good at both times (hinge.zs EVE_HOLE_TAG, HoleTick)
FLIP_HUNG0 = True                # the gate as a loop: the Flip hangs in the brass frame's twin on the eve from the first tic
EVE_MOUTH_H = 128                # the eve's alcove mouth's height (the hole's sector on the eve): AFTER the bricked-up mouth
                                 # on the hall's face while whole is as high (tools/gfx_hinge.py BRICK27["mouth"])
EVE_MOUTH_ID = 957               # the same on the eve, the patch's mortar fresh (hinge.zs EVE_MOUTH_ID; gfx_hinge.BRICK27E)
MOUTH_ID = 952                   # AFTER: the hole's face toward the hall, its line id (hinge.zs MOUTH_ID: USE there while
                                 # whole says it is bricked up)
POCKET = (2016, -656, 2304, -272)
POCKET_H = 144
HALL_LOOK = {}                   # the hall's wall, floor, ceiling, light by time (house(): for the pocket's own sectors)
EVE_MOUTH = []                   # the eve's hole's face, its line in the eve's piece (burst_wall)
SEAM_NODE = {}                   # (piece number, line) -> the parts check's node for a seam (NR, PK), or none (a frame)
DEST_TID = 500                   # its thing id: the piece's tag base + this
# a pad of id's kind in each lava pit (the session, 2026-12-05: a fall costs the walk and no more, at both times):
# 63 in its south-east corner, 25 in the east arm of its ring, 54 east of its column (MAP24's own coordinates)
PIT_PADS = {63: (-2664, -476, -2600, -412), 25: (-1956, 128, -1892, 192), 54: (-1640, -1024, -1576, -960)}
PAD_LIKE, PAD_LINE = 60, 474     # id's pad 60 in the nukage and one of its edges: the model of a pad
PAD_RING, PAD_SEC = 600, 610     # + k (PIT_PADS' order: 63, 25, 54): the pads' rings and pads (the piece's tags): AFTER
                                 # a pit raised by id's lines takes its ring and pad with it (map27.zs)
PIT_RAISERS = (320, 321, 322, 323, 597, 1093, 1098, 1099, 1100, 1101, 1102)    # id's lines that raise the pits and 62
DAMAGE = (4, 5, 7, 11, 16)       # Doom's sector types that hurt
HEAVY = {3003, 69, 67, 68, 66, 71, 64}    # baron, hell knight, mancubus, arachnotron, revenant, pain elemental, arch-vile
CACODEMON = 3005                 # (tenants(): a heavier one stands in as this on skills 1 and 2)
# id's two items on the island 64 (34: a box of rockets, 61: the radiation suit): the island stands 64 above the
# nukage, its only neighbour, and every pad leads to corridor 50, so nobody can reach them: taken out at both times (the
# session, 2026-12-05: every item in the level can be had); the island stays, scenery
ISLAND_ITEMS = (34, 61)

# --- the parts check: the model's places by id's sectors (the seeds' parts must hold these and no other place's) ----
W_SECS = (134, 123, 24, 119, 127, 117, 118, 109, 96, 157, 40, 41, 103, 104, 105, 58, 54, 55, 56, 57)
CV_SECS = (167, 168, 169, 170, 171, 173, 179, 183, 184, 185)      # (and the ledge 180, reached AFTER by teleporter)
LEDGE = 180
ST_SECS = (0,)                   # (and the yellow card's sector, found by its place)
YELLOW_CARD = (1616, 1344)
HL_SECS = (62, 73, 84, 90, 91, 92, 93)
XA_SECS = (144, 145, 147, 161)
XB_SECS = (141, 142, 146, 151)
NR = "NR"                        # the night room (Ajar's own map, beyond the seam)
TELEPORT_1011 = (27, 180)        # AFTER: id's teleporter for the player, the store's closet 27 to the ledge
ONE_WAY = ((146, 148),)          # AFTER: door 148 from XB (its face 714 has no special): shut from there
STEP, OPENING = 24, 56
PARTS = []                       # what parts() found, for the build's summary (counts)
EVE_NOTES = []


# --- the eve's rules: what is not there ten years before -------------------------------------------------------------
def eve_rules(p):
    """No monsters, no items, no cards."""
    for i, t in enumerate(p.things):
        if t is not None and (t["type"] in C.MONSTER_TYPES or t["type"] in H.PICKUPS or t["type"] in H.KEYS):
            p.things[i] = None


SECRET = 9                       # Doom's secret sector type: none on the eve (nothing there to count)


def no_damage(p):
    """Nothing hurts, nothing counts: id's damaging and secret sectors lose their special (the eve's)."""
    hurt = {p.sectors[i]["special"] for i, s in enumerate(p.doom["sectors"]) if s["special"] in DAMAGE + (SECRET,)
            and p.sectors[i] is not None and p.sectors[i].get("special")}
    secs = [i for i, s in enumerate(p.sectors) if s is not None and s.get("special") in hurt]
    for i in secs:
        del p.sectors[i]["special"]
    p.notes.append(f"the eve: no damage, no secrets (specials {sorted(hurt)} off sectors {secs})")


def plain_wall(p, line):
    """A wall texture of the line's sector that is no switch: the line's own wall instead of a switch picture."""
    sec = p.side_sector(line, 0)
    for i, l in enumerate(p.lines):
        if l is None or i == line or "sideback" in l or p.side_sector(i, 0) != sec:
            continue
        t = p.sides[l["sidefront"]].get("texturemiddle", "")
        if t and not t.startswith(("SW1", "SW2")):
            return t
    raise ValueError(f"line {line}: no plain wall in sector {sec}")


def dead_switch(p):
    """id's switch for door 81 (cut away with the back passage): no special, the wall's own texture."""
    p.set_line(DEAD_SWITCH, None)
    sd = H.own_side(p, DEAD_SWITCH)
    sd["texturemiddle"] = plain_wall(p, DEAD_SWITCH)
    p.notes.append(f"line {DEAD_SWITCH}: id's switch for door 81 a plain wall ({sd['texturemiddle']})")


def eve_house(p):
    """The eve's machinery: every door open, every trigger, teleporter and lift (LIFTS, and the block 25: BLOCK25)
    inert, nothing that hurts."""
    for i in TRIGGERS:
        p.set_line(i, None)
    for i in TELEPORTS:
        p.set_line(i, None)
    for i in (*LIFTS, *BLOCK25):
        p.set_line(i, None)
    no_damage(p)
    EVE_NOTES.clear()
    for s in SHUT:
        if s == EXIT_SECTOR:
            continue
        if s in BACK_PASSAGES:
            what = "cut away at both times (a back passage)"
        elif s in [d["sector"] for d in DOORS.values()]:
            n = next(n for n, d in DOORS.items() if d["sector"] == s)
            what = f"hinge doorway {n}"
        elif s == HALL["sector"]:
            what = f"the Flip's PINK side's recess, open at both times (doorway 2 as was; its yard side {YARD_MOUTH} cut away)"
        else:
            lines = [i for i, w in TRIGGERS.items() if w and str(s) in w.replace(",", " ").split()]
            what = f"open (ceiling {p.sectors[s]['heightceiling']})" + (f"; its trigger{'s' if len(lines) > 1 else ''} "
                                                                         f"{lines} inert" if lines else "")
        EVE_NOTES.append(f"{s}: {what}")
    EVE_NOTES.append(f"teleporters {list(TELEPORTS)} inert; lifts by lines {sorted(LIFTS)} inert (sectors "
                     f"{sorted(set(LIFTS.values()))} as the map starts them); the block 25 (lines {list(BLOCK25)}) inert, its "
                     f"floor {p.sectors[25]['heightfloor']}")
    p.notes.append("the eve's shut sectors: " + "; ".join(EVE_NOTES))


def eve_look(p):
    """The eve's look: the light up (id's + H.EVE_LIGHT, at most 240), Hell's dressing and the corpses out, lamps for
    candles; unset or 1 (AJAR_LOOK27): on that the Institute's look (look27.apply), and the eve's own things, by
    AJAR_THINGS27 and eve27.TABLE (eve27.dress: none unless a row is on)."""
    look = look27.setting()
    for i, t in enumerate(p.things):
        if t is None:
            continue
        if t["type"] in H.HELL:
            p.things[i] = None
        elif t["type"] in H.CANDLES:
            t["type"] = H.LAMP
    for s in p.sectors:
        if s is not None:
            s["lightlevel"] = min(240, s["lightlevel"] + H.EVE_LIGHT)
    if look:
        look27.apply(p, FACES, look)
        eve27.store_walls(p)                    # the store's bays by its idea (AJAR_STORE27, eve27.STORE): 0 nothing
        eve27.dress(p, FACES)                   # its own things (AJAR_THINGS27, eve27.TABLE): none, unless a row is on


def doom_area(p):
    """AFTER: Doom's first part, flooded from hall 58 over every two-sided line but door 166's (doors, steps and lifts
    count as open: nothing of it leads out another way), marked for map27.zs; the rest of id's house marked 2."""
    near = {}
    for l in p.lines:
        if l is not None and "sideback" in l:
            a, b = (p.sides[l[k]]["sector"] for k in ("sidefront", "sideback"))
            near.setdefault(a, set()).add(b)
            near.setdefault(b, set()).add(a)
    seen, todo = {58}, [58]
    while todo:
        for b in near.get(todo.pop(), ()):
            if b not in seen and b != DOOM_DOOR:
                seen.add(b)
                todo.append(b)
    if seen != DOOM_AREA:
        raise ValueError(f"MAP27: Doom's first part AFTER is {sorted(seen)}, not {sorted(DOOM_AREA)}")
    for i, s in enumerate(p.sectors):
        if s is not None:
            s["user_doom27"] = (1 if i in seen else 3 if i == DOOM_DOOR else 4 if i == 148 else
                                5 if i == HALL["sector"] or i in [d["sector"] for d in DOORS.values()] else 2)
    p.notes.append(f"Doom's first part AFTER: sectors {sorted(seen)}, shut by door {DOOM_DOOR}")


def fire_door(p, eve):
    """Door 166 the Institute's fire door (FIRE_FACES ...)."""
    leaf, trim, flat = FIRE_LOOK[eve]
    s = p.sectors[DOOM_DOOR]
    s.update(heightceiling=s["heightfloor"], textureceiling=flat)
    for i in FIRE_FACES:
        l = p.lines[i]
        if p.side_sector(i, 1) != DOOM_DOOR:
            raise ValueError(f"MAP27: line {i} is not door {DOOM_DOOR}'s face")
        p.set_line(i, "Door_Raise", 0, 16, 150, on="playeruse", repeat=True)
        l["blockmonsters"] = True
        l.pop("dontpegtop", None)
        sd = H.own_side(p, i)
        for k in [k for k in sd if k.startswith(("offset", "scale"))]:
            del sd[k]
        sd["texturetop"] = leaf
    for i in FIRE_JAMBS:
        sd = H.own_side(p, i)
        sd.update(texturemiddle=trim)
    p.notes.append(f"door {DOOM_DOOR}: the Institute's fire door ({leaf}), shut, no monster through it")


def fire_cards(p, eve):
    """MAP25's card FIRE DOOR / KEEP SHUT by door 166, on both its sides (Vadim, 2026-12-22, of the burst: "any clues");
    AFTER the same cards ten years on."""
    d = eve27.Dress(p)
    for line, at in FIRE_CARDS:
        d.wall("firecard" if eve else "firecard_old", line, at, z=FIRE_CARD_Z)


def eve_company(p):
    for kind, x, y, angle in EVE_COMPANY:
        if p.sector_at((x + p.dx, y + p.dy)) != S_SEC:
            raise ValueError(f"MAP27: the eve's company at ({x}, {y}) is not in hall {S_SEC}")
        p.add_thing(kind, x, y, angle, id=p.tag(EVE_COMPANY_TID))


def house(wadf, xl, eve, gate=True):
    k = EVE_N if eve else AFTER_N
    dx = SHIFT * (2 if eve else 1)
    p = C.Piece(wadf, xl, HOUSE, k, dx, 0, start=not eve, music=MUSIC)
    # id's exit, the two back passages and doorway 2's yard side are cut away at both times (first, while only id's
    # things stand in the map: trim() takes out a thing by the sector it stands in)
    gone = (EXIT_SECTOR,) + BACK_PASSAGES + (YARD_MOUTH,)
    p.trim(sectors=[i for i in range(len(p.sectors)) if i not in gone])
    dead_switch(p)
    if eve:
        eve_rules(p)
    else:
        doom_area(p)
        x, y, a = START_AT
        p.move_thing(START_THING, x, y, a)
        p.move_thing(GUN_THING, *GUN_AT)
    H.hinge_faces(p, eve, DOORS)
    hall_side(p, eve)
    if eve:
        H.arches(p, ARCHES, DOORS)
        eve_house(p)
        eve_look(p)
    fid = TEN + THEN_ID * (BEFORE if eve else THEN)
    p.cut(*TEN_CUT, fid, fid - THEN_ID if eve else fid + THEN_ID)
    if gate:                                 # (not in the parts the earlier maps take: map_parts.eve)
        sid = S_FRAME + THEN_ID * (BEFORE if eve else THEN)
        p.cut(*S_CUT, sid, sid - THEN_ID if eve else sid + THEN_ID, width=128, height=128, stub=STUB_W, fit=True,
              trim=EVE_TRIM if eve else DK_TRIM, only=NO_TENYEAR)
        next(l for l in p.lines if l is not None and l.get("id") == sid)["blockmonsters"] = True   # (as the far doorway's)
        fire_door(p, eve)
        fire_cards(p, eve)
        if eve:
            eve_company(p)
    gate_row(p, eve)
    burst_wall(p, eve)
    # id's exit door 152: its inner face (786, made a wall of 152 by trim()) the passage's mouth to the night room
    line, a, b = SEAM
    p.seam(line, (a[0] + dx, a[1]), (b[0] + dx, b[1]))
    SEAM_NODE[(p.number, line)] = NR
    l = p.lines[line]
    l.pop("dontpegtop", None)                  # (the door's face rides with the door, as id's other face 781)
    if not eve:
        # AFTER it opens from inside too, as from 781: Door_Raise by 152's tag, used from the passage (the line's back)
        p.sectors[EXIT_DOOR]["id"] = p.tag(NIGHT_DOOR_TAG)
        l.update(special=C.SPECIALS["Door_Raise"], arg0=p.tag(NIGHT_DOOR_TAG), arg1=16, arg2=150, playeruse=True,
                 playeruseback=True, repeatspecial=True)
        p.notes.append(f"line {line}: id's exit door 152 opened from the passage (Door_Raise {p.tag(NIGHT_DOOR_TAG)})")
    parts(p, eve)
    return p


EXIT_DOOR = 152


def gate_row(p, eve):
    """The row: id's line 409 split at 128, 256 and 384 from its north end; its first three pieces the mouths of the
    row's frames ROW0 + k (left, middle, right), each a seam into its recess in the own map (own_map: row()), with the
    frame's USE on it (special 130, as ajarmap.recess's mouth); the last 64 wall."""
    fid = ROW0 + THEN_ID * (BEFORE if eve else THEN)
    l = p.lines[ROW_LINE]
    a, b = p.verts[l["v1"]], p.verts[l["v2"]]
    if (a[0] - p.dx, a[1], b[0] - p.dx, b[1]) != (1984, ROW_TOP, 1984, -128) or "sideback" in l:
        raise ValueError(f"MAP27: line {ROW_LINE} is not the hall's east wall as surveyed: {a} {b}")
    pieces = p.split(ROW_LINE, 128, 256, 384)
    for k in range(3):
        q = p.lines[pieces[k]]
        p.seam(pieces[k], p.verts[q["v1"]], p.verts[q["v2"]])
        q.update(special=130, arg0=fid + k, playeruse=True, repeatspecial=True)
        SEAM_NODE[(p.number, pieces[k])] = None
    p.notes.append(f"line {ROW_LINE}: the row's mouths, lines {pieces[:3]} (frames {fid}..{fid + 2})")


def burst_wall(p, eve):
    """The burst wall: id's line 827 split at the hole (HOLE: y -400..-528), its middle piece a seam into the own map's
    hole (AFTER: shut until burst, hinge.zs HoleTick; on the eve the pocket's open mouth). The hall's look by time for the
    pocket (HALL_LOOK)."""
    l = p.lines[HOLE_LINE]
    a, b = p.verts[l["v1"]], p.verts[l["v2"]]
    if (a[0] - p.dx, a[1], b[0] - p.dx, b[1]) != (1984, -256, 1984, -672) or "sideback" in l:
        raise ValueError(f"MAP27: line {HOLE_LINE} is not the hall's burst wall as surveyed: {a} {b}")
    hall = p.sectors[p.side_sector(HOLE_LINE, 0)]
    HALL_LOOK[BEFORE if eve else THEN] = dict(wall=p.sides[l["sidefront"]]["texturemiddle"], ftex=hall["texturefloor"],
                                              ctex=hall["textureceiling"], light=hall["lightlevel"])
    pieces = p.split(HOLE_LINE, -256 - HOLE[3], -256 - HOLE[1])
    q = p.lines[pieces[1]]
    if not eve:
        # the hole's picture AFTER (tools/gfx_hinge.py HOLE27) is id's wall laid as it lies here: its texture, its offset
        # along line 827's run, and the hall's ceiling over the hole's height
        import gfx_hinge
        H27, sd = gfx_hinge.HOLE27, p.sides[q["sidefront"]]
        got = (HALL_LOOK[THEN]["wall"], sd.get("offsetx", 0) % H27["tw"], sd.get("offsety", 0), hall["heightceiling"] - hall["heightfloor"],
               bool(l.get("dontpegbottom")))
        want = (H27["wall"], H27["u0"] % H27["tw"], 0, H27["v0"] + H27["h"], False)
        if gfx_hinge.HOLE27P["v0"] + H27["h"] != POCKET_H:
            raise ValueError("MAP27: tools/gfx_hinge.py HOLE27P is not laid under the pocket's ceiling")
        if got != want:
            raise ValueError(f"MAP27: the burst wall's piece is not as tools/gfx_hinge.py HOLE27 lays its picture: {got}, wanted {want}")
        # ... and the bricked-up mouth (gfx_hinge.BRICK27: 128 wide, so the offset modulo 128; the hall's whole height
        # under its ceiling, pegged to it as the seam pegs its upper; the mouth the eve's, as high as pocket() makes it)
        B = gfx_hinge.BRICK27
        got = (HALL_LOOK[THEN]["wall"], sd.get("offsetx", 0) % B["w"], sd.get("offsety", 0), hall["heightceiling"] - hall["heightfloor"],
               B["mouth"], HOLE[3] - HOLE[1])
        want = (B["wall"], B["u0"] % B["w"], 0, B["h"], EVE_MOUTH_H, B["w"])
        if got != want:
            raise ValueError(f"MAP27: the burst wall's piece is not as tools/gfx_hinge.py BRICK27 lays its picture: {got}, wanted {want}")
    p.seam(pieces[1], p.verts[q["v1"]], p.verts[q["v2"]])
    if not eve:
        # AFTER whole (as the level begins): the hall's face shows the mouth bricked up (its upper: the shut hole's whole
        # height), and USE there says so (hinge.zs: MOUTH_ID's special is only for USE to be seen; HoleFaces27 takes it
        # and the brick off while burst)
        if not q.get("dontpegtop"):
            raise ValueError(f"MAP27: the burst wall's seam {pieces[1]} is not pegged to the hall's ceiling")
        p.sides[q["sidefront"]]["texturetop"] = gfx_hinge.BRICK27["name"]
        q.update(id=MOUTH_ID, special=130, arg0=MOUTH_ID, playeruse=True, repeatspecial=True)
        p.notes.append(f"line {pieces[1]}: the hole's face AFTER bricked up ({gfx_hinge.BRICK27['name']}), line id {MOUTH_ID}")
    if eve:
        # the gate as a loop: the eve's mouth shut until the tenant comes (its upper the hall's own wall down to the floor)
        # (since 2026-12-22 the same bricked-up patch as AFTER, its mortar fresh, on the wall the eve's look lays: level())
        p.sides[q["sidefront"]]["texturetop"] = HALL_LOOK[BEFORE]["wall"]
        q["dontpegtop"] = True
        EVE_MOUTH[:] = [pieces[1]]
    SEAM_NODE[(p.number, pieces[1])] = None      # (shut at both times until burst: the parts check takes it as a wall)
    p.notes.append(f"line {HOLE_LINE}: the burst wall's hole, line {pieces[1]} (y {HOLE[1]}..{HOLE[3]})")


def eve_mouth(p):
    """The bricked-up mouth on the eve (gfx_hinge.BRICK27E), once the eve's look is on the hall's walls; USE there says so."""
    import gfx_hinge
    B, q = gfx_hinge.BRICK27E, p.lines[EVE_MOUTH[0]]
    sd = p.sides[q["sidefront"]]
    got = (sd["texturetop"], sd.get("offsetx", 0) % B["w"], sd.get("offsety", 0), EVE_MOUTH_H, HOLE[3] - HOLE[1], bool(q.get("dontpegtop")))
    want = (B["wall"], B["u0"] % B["w"], 0, B["mouth"], B["w"], True)
    if got != want:
        raise ValueError(f"MAP27: the eve's burst wall's piece is not as tools/gfx_hinge.py BRICK27E lays its picture: {got}, wanted {want}")
    sd["texturetop"] = B["name"]
    q.update(id=EVE_MOUTH_ID, special=130, arg0=EVE_MOUTH_ID, playeruse=True, repeatspecial=True)
    p.notes.append(f"line {EVE_MOUTH[0]}: the hole's face on the eve bricked up ({B['name']}), line id {EVE_MOUTH_ID}")


def hall_side(p, eve):
    """Doorway 2 walled, its far side the Flip's PINK side (the module's docstring): the yard's south wall laid on
    unbroken over the vestibule's mouth (199, a wall of the yard since trim()); the door sector 65 open, a recess as
    deep as a hinge doorway (map_hinge.deepen), its far face 202 the side's portal line (FlipFar(2): 302 + 20 t), the
    door's special off it (hinge.zs FlipFaces sets the line's special and face AFTER; on the eve the Flip's own)."""
    east, mid, west = (p.lines[i] for i in YARD_SOUTH)
    assert "sideback" not in mid and p.sides[mid["sidefront"]]["texturemiddle"] == "ASHWALL4", "line 199 not a wall"
    for line in (east, mid):
        a, b = p.verts[line["v1"]], p.verts[line["v2"]]
        assert a[1] == b[1] == -128 and a[0] > b[0], ("the yard's south wall", a, b)
    off = 0
    for line in (east, mid, west):                      # (each side its own: trim() made 199's)
        sd = p.sides[line["sidefront"]]
        sd["offsetx"] = off
        a, b = p.verts[line["v1"]], p.verts[line["v2"]]
        off += round(abs(a[0] - b[0]))
    mid.pop("dontpegtop", None)
    # id's slow strobe in the yard's strip before the wall took its dark from the vestibule (128); with the vestibule
    # cut away it has no darker neighbour, and Doom then strobes it down to black: off, the strip steady at its light
    yard = p.sectors[p.sides[mid["sidefront"]]["sector"]]
    if yard.get("special") == STROBE_SLOW:
        del yard["special"]
    H.deepen(p, 2, HALL)
    xid = FAR0 + FLIP_HALL + THEN_ID * (BEFORE if eve else THEN)
    l = p.lines[HALL["far"]]
    for k in [k for k in l if k == "special" or k.startswith("arg") or k in C.Piece.ACTIVATION
              + ("monsteractivate", "blockmonsters", "playerpush", "monsterpush", "repeatspecial")]:
        del l[k]
    l.update(id=xid, special=156, arg0=xid - THEN_ID if eve else xid + THEN_ID, arg1=xid, arg2=1, arg3=1)
    s = p.sectors[HALL["sector"]]
    s["heightceiling"] = H.open_height(p, HALL["sector"])
    p.notes.append(f"doorway 2 walled: lines {list(YARD_SOUTH)} the yard's south wall unbroken; sector {HALL['sector']} "
                   f"the Flip's PINK side's recess (ceiling {s['heightceiling']}), line {HALL['far']} its far face {xid}")


# --- the parts check -----------------------------------------------------------------------------------------------
def walk_graph(p, eve):
    """Where the player walks in piece p, one way each: {sector: {sector}} (NR for the night room beyond the seam).
    A two-sided line that is not blocking, its opening 56 or more, a step up of 24 or less (a drop either way); the
    hinge doorways shut; a lift's floor meets any floor (on the eve none is one: EVE_LIFT_SECTORS). AFTER every other door of id's open (but door 148 from XB,
    ONE_WAY), and id's teleporter 1011."""
    hinge = {d["sector"] for d in DOORS.values()}
    lifts = EVE_LIFT_SECTORS if eve else LIFT_SECTORS

    def fc(s):
        S = p.sectors[s]
        f, c = S["heightfloor"], S["heightceiling"]
        if (not eve or s == DOOM_DOOR) and c <= f and s not in hinge:      # (on the eve the fire door alone is shut)
            c = H.open_height(p, s)
        return f, c

    g = {}
    for i, l in enumerate(p.lines):
        if l is None or "sideback" not in l or l.get("blocking"):
            continue
        a, b = p.side_sector(i, 0), p.side_sector(i, 1)
        if a == b or a in hinge or b in hinge:
            continue
        for u, v in ((a, b), (b, a)):
            if not eve and (u, v) in ONE_WAY:
                continue
            fu, cu = fc(u)
            fv, cv = fc(v)
            lift = u in lifts or v in lifts
            if cv - fv < OPENING or cu - fu < OPENING:
                continue
            if not lift and (fv - fu > STEP or min(cu, cv) - max(fu, fv) < OPENING):
                continue
            g.setdefault(u, set()).add(v)
    for i in p.seams:
        node = SEAM_NODE.get((p.number, i))
        if node is None:
            continue                            # (the row's frames, the shut hole AFTER: no way by themselves)
        s = p.side_sector(i, 0)
        g.setdefault(s, set()).add(node)
        g.setdefault(node, set()).add(s)
    if not eve:
        a, b = TELEPORT_1011
        g.setdefault(a, set()).add(b)
    return g


def reach(g, seed):
    seen, st = {seed}, [seed]
    while st:
        u = st.pop()
        for v in g.get(u, ()):
            if v not in seen:
                seen.add(v)
                st.append(v)
    return seen


def parts(p, eve):
    """The parts check (the module's docstring): ValueError unless the house falls into the model's parts."""
    g = walk_graph(p, eve)
    yc = p.sector_at((YELLOW_CARD[0] + p.dx, YELLOW_CARD[1]))
    W, CV, ST, HL = set(W_SECS), set(CV_SECS), set(ST_SECS) | {yc}, set(HL_SECS)
    X = set(XA_SECS) | set(XB_SECS) | {NR}
    if eve:
        # four parts that only hung doors join
        want = {"W": (134, W | CV, ST | HL | X), "ST": (0, ST, W | CV | HL | X), "HL": (62, HL, W | CV | ST | X | {"PK"}),      # (the gate as a loop: the eve's pocket walled until the burst)
                "XA+XB+NR": (144, X, W | CV | ST | HL), "NR": (NR, X, W | CV | ST | HL)}
    else:
        want = {"W": (134, W | CV, ST | HL | X | {LEDGE}), "ST": (0, ST | CV | {LEDGE} | W, HL | X),
                "HL": (62, HL, W | CV | ST | X), "XA+XB+NR": (144, X, W | CV | ST | HL),
                "XB": (141, set(XB_SECS) | {NR}, set(XA_SECS) | W | CV | ST | HL), "NR": (NR, {NR} | set(XB_SECS), set(XA_SECS))}
    got, bad = {}, []
    for name, (seed, must, never) in want.items():
        r = reach(g, seed)
        got[name] = r
        if not must <= r:
            bad.append(f"{name} does not reach {sorted(must - r, key=str)}")
        if r & never:
            bad.append(f"{name} reaches {sorted(r & never, key=str)}")
    four = [got[k] for k in ("W", "ST", "HL", "XA+XB+NR")]
    if eve:
        for i in range(4):
            for j in range(i + 1, 4):
                if four[i] & four[j]:
                    bad.append(f"parts {i} and {j} meet in {sorted(four[i] & four[j], key=str)}")
    walkable = {s for s in g} | {v for vs in g.values() for v in vs}
    none = sorted((walkable - set().union(*four)) - {NR, "PK"}, key=str)
    when = "the eve" if eve else "AFTER"
    line = (f"MAP27 parts {when}: " + ", ".join(f"{k} {len(got[k])} sectors" for k in ("W", "ST", "HL", "XA+XB+NR"))
            + (f"; ST reaches W and the cave by id's teleporter; XB reaches {sorted(got['XB'], key=str)}"
               if not eve else "") + f"; reached from none of them: {none or 'none'}")
    if bad:
        raise ValueError(f"MAP27's parts check {when} fails: " + "; ".join(bad) + "\n" + line)
    PARTS.append(line + ": ok")
    p.notes.append(line + ": ok")


def tenants(p):
    """The Chasm's tenants by skill (PLAN.md, "MAP27: The Chasm at war at both hours, one place"): skills 3, 4 and 5 as
    id made them; skills 1 and 2 get the monsters id gives skill 3, in id's places (and none of their own), a monster
    heavier than a cacodemon (HEAVY) among them standing in as a cacodemon on those two skills."""
    easy = ("skill1", "skill2")
    for i, t in enumerate(list(p.things)):
        if t is None or t["type"] not in C.MONSTER_TYPES:
            continue
        on = bool(t.get("skill3"))
        for k in easy:
            t.pop(k, None)
        if not on:
            continue
        if t["type"] in HEAVY:
            d = dict(t, type=CACODEMON, **{k: True for k in easy})
            for k in ("skill3", "skill4", "skill5"):
                d.pop(k, None)
            p.things.append(d)
            p.notes.append(f"thing {i} ({C.NAMES[t['type']]}): a cacodemon in its place on skills 1 and 2")
        else:
            t.update({k: True for k in easy})
    p.notes.append("The Chasm's tenants: skills 1 and 2 have skill 3's")


def chasm(wadf, xl, eve):
    """The Chasm's ledge cavern (MAP24's), at one time: cut to CHASM_KEEP, every opening to what goes sealed (Piece.trim)
    but two: the way to the gatehouse where id's blue door stood (line 146), and the far doorway on platform 31. Every pad in the
    nukage, and one of the same kind in each lava pit, brings the player to corridor 50. The same at both times (PLAN.md,
    "MAP27: The Chasm at war at both hours, one place", 2026-12-06): id's monsters (tenants(): skills 1 and 2 have
    skill 3's) and items, the nukage and lava as id made them, id's lines that raise the pits, id's secret; id's look.
    The eve's copy is The Chasm ten years before AFTER's (map27.zs, Map27: what is killed, taken, raised, spent or found
    on the eve is so AFTER, a tenant killed there lying AFTER as an old corpse; nothing done AFTER reaches back; each
    copy's tenants live by themselves at both hours), and its tenants are kept in it there
    (blockmonsters on the leaves' far sides in the gatehouse and on the far doorway's frame, and AjarSense does not lead
    them through)."""
    k = EVE_C if eve else AFTER_C
    dx = SHIFT * (2 if eve else 1) + CHASM_D[0]
    p = C.Piece(wadf, xl, CHASM, k, dx, CHASM_D[1])
    p.trim(sectors=CHASM_KEEP)
    for i in ISLAND_ITEMS:
        p.remove_thing(i)
    tenants(p)
    # the pads: one of id's kind in each lava pit, then every teleporter of the piece to corridor 50
    for k, (pit, box) in enumerate(PIT_PADS.items()):
        p.pad(pit, box, PAD_LIKE, PAD_LINE, ids=(p.tag(PAD_RING + k), p.tag(PAD_SEC + k)))
    tid = p.tag(DEST_TID)
    x, y, angle = DEST
    p.add_thing(14, x, y, angle, id=tid)
    pads = []
    for i, l in enumerate(p.lines):
        if l is not None and l.get("special") == C.SPECIALS["Teleport"]:
            l.pop("arg1", None)
            l["arg0"] = tid
            pads.append(i)
    p.notes.append(f"teleporters to corridor 50 (thing {tid}): lines {pads}")
    # the way to the gatehouse (the own map's gatehouse(), The Chasm's too): where id's blue door 179 stood, its face
    # line 146 (a wall of 178 since trim()) a seam into the passage east (stages (b) and (c); The Chasm's door's far
    # side was here until then)
    s178 = p.sectors[178]
    if (s178["heightfloor"], s178["heightceiling"]) != (0, 128):
        raise ValueError(f"MAP27: sector 178 is {s178['heightfloor']}..{s178['heightceiling']}, not 0..128 (the gatehouse's passage)")
    line, a, b = GATE_SEAM
    ox = SHIFT * (2 if eve else 1)
    p.seam(line, (a[0] + ox, a[1]), (b[0] + ox, b[1]))
    # the far doorway: a frame 128 wide in platform 31's east wall (line 267; sector 6 cut away), no ten-year door
    fid = DK + THEN_ID * (BEFORE if eve else THEN)
    line, at = DK_CUT
    p.cut(line, at, fid, fid - THEN_ID if eve else fid + THEN_ID, width=128, height=128, stub=STUB_W, fit=True,
          trim=DK_TRIM, only=NO_TENYEAR)
    fl = next(l for l in p.lines if l is not None and l.get("id") == fid)
    fl["blockmonsters"] = True                  # (nor by a door hung there)
    p.notes.append(f"line {fid} (the far doorway): blockmonsters")
    return p


def secret_room(m, t, at):
    """The secret night room behind the found room's gate, AFTER only (map_hinge.found_room's `secret`; at: the gate's
    back, (x1, y, x2)): a way out the player builds, in the look of the secret ways out (MAP15's, ajarmap.way_home(
    rose=True), its two ends turned a quarter): BLUE's far side (SR_FAR) in the south wall, the brass frame
    SECRET_HOME facing it in the north wall, taking BLUE only; BLUE hung there, both mouths (SECRET_MOUTH) end the level
    by Exit_Secret (ajar.zs ComeHome: MAPINFO's secretnext, MAP34). Nothing in it is a secret (the level's is the
    pocket's). Both ends 64 wide, as BLUE is, which is not here (rack()): the frame is empty, a blue lamp over it. The
    gate's line (GATE_LINE) lets no wide door through."""
    xa, y, xb = at
    assert (xa, y, xb) == (SR_PASSAGE[0], SR_PASSAGE[1], SR_PASSAGE[2]), at
    z = FOUND_FLOOR
    c = t.then
    rose = dict(color=ajarmap.ROSE)
    look = dict(wall="AJXW2", ftex="AJXG2", ctex="AJXC2", **rose)
    # the gate's line, FR's side (the gate is 16 deep, y - 16 .. y)
    c.line((xa, y - 16), (xb, y - 16), id=GATE_LINE)
    c.room(SR_PASSAGE, floor=z, ceil=z + 128, light=150, **look)
    x0, y0, x1, y1 = SR_ROOM
    ma, mb = SR_MOUTH
    first = len(m.sectors)
    ajarmap.room(m, [c.P((v, 0))[0] for v in (x0, ma, mb, x1)], [y0, y1], lambda i, j: i == 1,
                 ceil=z + 160, light=150, rug="AJXR2", floor=z, **look)
    for k in range(first, len(m.sectors)):           # (the runner along y, as way_out(turned=True) has its flats)
        m.sectors[k]["raw"] = dict(m.sectors[k]["raw"], rotationfloor=90.0, rotationceiling=90.0)
    t.used(SR_FAR, "the secret night room's door's far side (BLUE AFTER)")
    ajarmap.recess(m, c.P((mb, y0)), c.P((ma, y0)), (0, -1), z, SR_FAR, ajarmap.SECRET_HOME, far_colour=SR_COLOUR, **rose)
    c.frame((mb, y1), (ma, y1), (0, 1), ajarmap.SECRET_HOME, z, twin=False, only=True, home=SR_FAR,
            trim=(f"AJXA{SR_COLOUR}", f"AJXF{SR_COLOUR}"), **rose)
    for yy in (y0, y1):
        c.line((ma, yy), (mb, yy), id=ajarmap.SECRET_MOUTH)
    for cx, cy in ((x0 + 32, y0 + 48), (x0 + 32, y1 - 48), (x1 - 32, y1 - 48)):
        c.thing(cx, cy, 35)                          # candelabra (the fourth's corner is the way in)
    c.thing((ma + mb) / 2, y1 - 0.5, RACK_LAMP_T, angle=270, height=SR_LAMP_Z, args=(1,))


def keep_rooms(p):
    """The rooms of the eve whose things stand AFTER too while the house is still (KEEP_ROWS): their sectors user_keep27 1;
    the palms' own 2 (map27.zs KeepThings withers them)."""
    for r in KEEP_ROWS:
        for i in eve27.ROW_SECTORS[r]:
            if p.sectors[i] is not None:
                p.sectors[i]["user_keep27"] = 1
    for i in eve27.ROW_SECTORS["M7"]:
        p.sectors[i]["user_keep27"] = 2


def rack(p):
    """BLUE on its rack, its lamp on the rack's head (RACK_AT), on The Chasm's far platform AFTER."""
    x, y, angle = RACK_AT
    assert p.sector_at((x + p.dx, y + p.dy)) is not None, "BLUE's rack stands in the void"
    p.add_thing(RACK_T, x, y, angle)
    p.add_thing(RACK_LAMP_T, x, y, angle, height=float(RACK_HEAD))
    p.add_thing(ajarmap.DOOR_T, x, y, angle, arg0=ajarmap.far_id(SR_COLOUR), arg1=SR_COLOUR)


def night_room(m, t, look=None):
    """The night room at both times, and the passage to it from id's exit door 152. `look`: the eve's in the
    Institute's look (look27.own_look: the way to the night room, EV, its walls from the floor up), or None."""
    both = (THEN, BEFORE)
    x, y = NIGHT
    z = NIGHT_FLOOR
    lo, hi = y + 64, y + 192
    eve_room = dict(EVE_ROOM, **look["way"]) if look else EVE_ROOM
    for box in PASSAGES:
        t.room(box, floor=z, ceil=z + PASSAGE_H, only=both, wall="WOOD8", ftex="FLOOR5_4", ctex="FLAT5_2",
               then=dict(light=176), before=dict(light=232, **(look["way"] if look else {})))
        if look:                                    # (128 high: the 160 wall from the floor up)
            x1, y1, x2, y2 = box
            for a, b in (((x1, y1), (x1, y2)), ((x2, y1), (x2, y2)), ((x1, y1), (x2, y1)), ((x1, y2), (x2, y2))):
                t.before.line(a, b, dontpegbottom=True)
    # the seam's edge AFTER: id's exit door seen shut from the passage (its back's upper: classic._sew)
    _, a, b = SEAM
    t.line(a, b, only=THEN, mid="EXITDOOR")
    for c in (t.then, t.before):
        X, Y = c.P((x, y))
        if c.then:
            ajarmap.room(m, [X, X + 320], [Y, Y + 96, Y + 160, Y + 256], lambda i, j: j == 1, ceil=z + 160, light=150,
                         wall="AJXW2", ftex="AJXG2", rug="AJXR2", ctex="AJXC2", floor=z)
            trim = BRASS_TRIM
        else:
            ajarmap.room(m, [X, X + 320], [Y, Y + 96, Y + 160, Y + 256], lambda i, j: j == 1, ceil=z + 160, light=232,
                         rug=eve_room["ftex"], lite=eve_room["ctex"], floor=z, **eve_room)
            # (in the Institute's look the night room's door is VIOLET on the eve: its far side in VIOLET's surround)
            trim = (f"AJTR{NIGHT_COLOUR}", f"AJTF{NIGHT_COLOUR}") if look else EVE_TRIM
        # the night room's door's far side, in the west end (its shut face: hinge.zs's AJHB5, BIGDOOR6 at 128 by 128;
        # on the eve in the Institute's look AJHIB5, VIOLET's leaf scaled to the face)
        far = NIGHT_FAR + THEN_ID * c.when
        other = NIGHT_FAR + THEN_ID * (BEFORE if c.then else THEN)
        t.used(far, "the night room's door's far side")
        ajarmap.recess(m, c.P((x, lo)), c.P((x, hi)), (-1, 0), z, far, other, far_colour=1, trim=trim, height=128,
                       stub=STUB_W)
        b1, b2 = c.P((x - ajarmap.DEPTH, lo)), c.P((x - ajarmap.DEPTH, hi))
        m.line(b1, b2, mid="AJHB5")
        if c.then:
            for xx in (x, x + 320):                 # the mouths: the way out, once it is built (ComeHome)
                c.line((xx, lo), (xx, hi), id=HOME_MOUTH)
            for cx, cy in ((32, 48), (32, 208), (288, 48), (288, 208)):
                c.thing(x + cx, y + cy, 35)          # candelabra
    # the gate as a loop (2026-12-21): the Flip hung on the eve from the first tic in the brass frame's twin, PINK, onto the
    # hall (hinge.zs Next(): its first hang in MAP27 onto PINK); 24 in front of the frame's face, in the night room
    if FLIP_HUNG0:
        t.before.thing(x + 320 - 24, (lo + hi) / 2, ajarmap.DOOR_T, angle=180,
                       args=(FAR0 + FLIP_HALL, HINGE, BRASS + THEN_ID * BEFORE))
    # the brass frame (east end), 128 wide; its twin on the eve a bare doorway with no home
    t.frame((x + 320, lo), (x + 320, hi), (1, 0), BRASS, z, only=both, height=128, stub=STUB_W, fit=True,
            then=dict(trim=BRASS_TRIM, home=NIGHT_FAR + THEN_ID), before=dict(trim=EVE_TRIM))


def row(m, t):
    """The row's three frames, their recesses behind the mouths gate_row() made of line 409's pieces (the seams). On the
    eve in the trim of the eve's other empty frames (the night room's bare doorway: EVE_TRIM), each empty frame's picture
    the Institute's empty panel between wooden jambs under a lintel (AJROWF: hinge.zs RowBlank, tools/gfx_hinge.py
    row_frame): three empty door frames of that family standing jamb to jamb."""
    for k in range(3):
        top = ROW_TOP - 128 * k
        t.frame((1984, top), (1984, top - 128), (1, 0), ROW0 + k, 0, only=(THEN, BEFORE), fit=True, height=GATE_HIGH,
                stub=GATE_STUB, before=dict(trim=EVE_TRIM))


def gatehouse(m, t):
    """The gatehouse at both times, The Chasm's (user_piece AFTER_C, EVE_C and its music, as the piece's sectors: one
    place with it, map27.zs): the passage from 178 (the seam at line 146) east into the room; in the room's west wall the
    three leaves' far sides (blockmonsters: The Chasm's tenants do not leave by them; shots and sight cross), left to
    right from the north; on its floor the dais, its base the far wall over the gate's width, its apex toward the gate;
    a tall red torch at each end of the dais; two boxes of shells before the passage's mouth (SHELLS_GATE); AFTER the blue lamp by the passage's mouth (MOUTH_LAMP_Z). Big enough for the tenant (256 wide) to stand and turn: 512 by 704."""
    x1, y1, x2, y2 = GATEHOUSE
    music = C.MUSIC.get(CHASM, "")
    base_n, base_s, apex = (x2, GATE_TOP), (x2, GATE_TOP - 384), (DAIS_APEX, GATE_TOP - 192)
    for c in (t.then, t.before):
        raw = dict(user_piece=AFTER_C if c.then else EVE_C, **({"user_music": music} if music else {}))
        c.room(GATE_PASSAGE, floor=0, ceil=128, light=160, raw=raw, **GATE_LOOK)
        west = [(x1, y) for y in (y1, GATE_TOP - 384, GATE_TOP - 256, GATE_TOP - 128, GATE_TOP, GATE_PASSAGE[1],
                                  GATE_PASSAGE[3], y2)]
        c.sector(west + [(x2, y2), base_n, apex, base_s, (x2, y1)], floor=0, ceil=256, light=GATE_LIGHT, raw=raw, **GATE_LOOK)
        c.sector([base_n, base_s, apex], ceil=256, ctex=GATE_LOOK["ctex"], raw=raw, **DAIS_LOOK)
        for k, n in enumerate(LEAVES):
            top = GATE_TOP - 128 * k
            lid = FAR0 + n + THEN_ID * c.when
            other = FAR0 + n + THEN_ID * (BEFORE if c.then else THEN)
            ajarmap.recess(m, c.P((x1, top)), c.P((x1, top - 128)), (-1, 0), 0, lid, other, far_colour=1,
                           trim=CHASM_FAR_TRIM, height=GATE_HIGH, stub=GATE_STUB, fit=True)
            bx = x1 - ajarmap.DEPTH
            m.line(c.P((bx, top)), c.P((bx, top - 128)), blockmonsters=True)
        for y in (GATE_TOP - 384 + 24, GATE_TOP - 24):
            c.thing(x2 - 24, y, TORCH)
        for x, y in SHELLS_GATE:
            c.thing(x, y, SHELLS_T)
        if c.then:
            c.thing(x1 + 0.5, (GATE_PASSAGE[3] + y2) / 2, RACK_LAMP_T, angle=0, height=MOUTH_LAMP_Z, args=(1,))


def pocket(m, t, secret):
    """The pocket behind the burst wall (v2's PK) and the found door's frame in its east wall, at both times, each in its
    time's hall's look (HALL_LOOK). AFTER the hole (HOLE_TAG, shut: its ceiling on its floor; hinge.zs HoleTick opens it
    while a tenant lives in the eve's hall) and the pocket dark behind it; on the eve the hole the pocket's open mouth,
    128 high: an alcove of the hall. AFTER the pocket (one sector, the one the player steps into from the hole) is a
    counted secret (PLAN.md, "MAP27: the secret way's clues and its count", Vadim's choice of 2026-12-08): `secret`, Doom's
    sector type 9 as GZDoom's translation makes it, written as id's secret sectors AFTER carry theirs (C.Piece); the
    hole, the eve's pocket, the found room and the secret way count nothing."""
    for c in (t.then, t.before):
        lk = HALL_LOOK[c.when]
        look = dict(wall=lk["wall"], ftex=lk["ftex"], ctex=lk["ctex"])
        if c.then:
            c.room(HOLE, floor=0, ceil=0, light=112, id=HOLE_TAG, **look)
            c.room(POCKET, floor=0, ceil=POCKET_H, light=112, special=secret, **look)
            for x in (HOLE[0], HOLE[2]):        # (whole: its two faces' uppers hang from the ceiling, as the walls beside)
                c.line((x, HOLE[1]), (x, HOLE[3]), dontpegtop=True)
        else:
            # (the gate as a loop: shut as AFTER's until the tenant comes into the hall: hinge.zs HoleTick opens it to
            # EVE_MOUTH_H for good)
            c.room(HOLE, floor=0, ceil=0, light=lk["light"], id=EVE_HOLE_TAG, **look)
            c.room(POCKET, floor=0, ceil=POCKET_H, light=lk["light"], **look)
            for x in (HOLE[0], HOLE[2]):
                c.line((x, HOLE[1]), (x, HOLE[3]), dontpegtop=True)
    (a, b) = FOUND_MOUTH
    # (the gate as a loop: G takes no ten-year door at either time, as the hinge doorways: NO_TENYEAR)
    t.frame(a, b, (1, 0), FOUND_FRAME, FOUND_FLOOR, only=(THEN, BEFORE), stub=FOUND_STUB,
            then=dict(only=NO_TENYEAR), before=dict(only=NO_TENYEAR))


def own_map(secret):
    """Ajar's own map of the level; `secret`: Doom's secret sector type as GZDoom translates it (pocket())."""
    m = Map()
    look = look27.own_look(look27.setting())
    if look:
        m.align |= look["align"]
    t = Times(m, off=(SHIFT, 0), at=(0, 0), before=True, old=True)
    for n in DOORS:
        for when in (0, THEN, BEFORE):
            t.used(FRAME0 + n + THEN_ID * when, f"hinge door {n}'s doorway")
            t.used(FAR0 + n + THEN_ID * when, f"hinge door {n}'s far side")
    for when in (0, THEN, BEFORE):
        t.used(FAR0 + FLIP_HALL + THEN_ID * when, "the Flip's PINK side")
    for when in (THEN, BEFORE):
        t.used(TEN + THEN_ID * when, "the ten-year frame")
        t.used(S_FRAME + THEN_ID * when, "the museum's way's frame S")
        t.used(DK + THEN_ID * when, "The Chasm's far doorway")
        for n in LEAVES:
            t.used(FAR0 + n + THEN_ID * when, f"the gate's leaf {n}'s far side")
    night_room(m, t, look)
    row(m, t)
    gatehouse(m, t)
    pocket(m, t, secret)
    H.found_room(m, t, secret=secret_room, before_look=look and look["lab"], room=FOUND_ROOM, floor=FOUND_FLOOR)
    t.ten_year(*TEN_LEAN, when=THEN, aged=True)        # the clock department's make, eighty years on (2026-12-20)
    return m


def level(wadf, xl):
    PARTS.clear()
    pieces = [house(wadf, xl, False), house(wadf, xl, True), chasm(wadf, xl, False), chasm(wadf, xl, True)]
    eve = pieces[1]
    every = dict(skill1=True, skill2=True, skill3=True, skill4=True, skill5=True, single=True, coop=True, dm=True)
    # the night room's door hung in doorway 1 on the eve from the first tic (24 in front of its frame face)
    l = eve.lines[DOORS[HUNG0]["frame"]]
    a, b = eve.verts[l["v1"]], eve.verts[l["v2"]]
    nx, ny = H.right(a, b)
    eve.things.append(dict(x=float((a[0] + b[0]) / 2 + nx * 24), y=float((a[1] + b[1]) / 2 + ny * 24), type=ajarmap.DOOR_T,
                           arg0=NIGHT_FAR, arg1=HINGE, arg2=FRAME0 + HUNG0 + THEN_ID * BEFORE, **every))
    # the Flip and two of the leaves leaning in the house on the eve (door 3 and the third leaf in The Chasm)
    for n, (x, y, angle, sec) in LEAN.items():
        got = eve.sector_at((x + 2 * SHIFT, y))
        assert got == sec, f"door {n} leans in sector {got}, not {sec}"
        eve.things.append(dict(x=float(x + 2 * SHIFT), y=float(y), angle=angle, type=ajarmap.DOOR_T, arg0=LEAN_FAR[n],
                               arg1=HINGE, **every))
    ox, oy = 2 * SHIFT + CHASM_D[0], CHASM_D[1]
    for n, (x, y, angle) in CHASM_LEAN.items():
        assert pieces[3].sector_at((x + ox, y + oy)) is not None, f"door {n} leans in the void"
        pieces[3].things.append(dict(x=float(x + ox), y=float(y + oy), angle=angle, type=ajarmap.DOOR_T, arg0=FAR0 + n,
                                     arg1=HINGE, **every))
    rack(pieces[2])
    pieces[0].add_thing(SHELLS_T, *SHELLS_START)
    eve_mouth(eve)
    keep_rooms(eve)
    # the gate's left leaf hung on the eve in the frame S from the first tic
    x, y, angle = S_AT
    eve.things.append(dict(x=float(x + 2 * SHIFT), y=float(y), angle=angle, type=ajarmap.DOOR_T, arg0=FAR0 + S_LEAF,
                           arg1=HINGE, arg2=S_FRAME + THEN_ID * BEFORE, **every))
    # the found door: Ajar's RED, hung AFTER in frame 124 from the first tic (24 in front of its face, in the pocket)
    after = pieces[0]
    x, y = FOUND_AT
    after.things.append(dict(x=float(x + SHIFT), y=float(y), angle=180, type=ajarmap.DOOR_T, arg0=ajarmap.far_id(FOUND_COLOUR),
                             arg1=FOUND_COLOUR, arg2=FOUND_FRAME + THEN_ID * THEN, **every))
    own = own_map(xl.sector(SECRET))
    C.music_by_place(pieces, own)
    check_void(pieces, own)
    fr_check(pieces, own)
    return pieces, own


def fr_check(pieces, m):
    """FR, the found room with its gate and the secret night room (Ajar's own map), is a part of its own at both times: none
    of Ajar's other rooms touches it, and the found door's frame (its recess and stub, in the pocket's east wall) meets
    the pocket and nothing else. ValueError else; its line in the build's notes. (The pocket meets the hall only by the
    burst wall's hole: own_map's pocket(), the parts check.)"""
    x0, y0, x1, y1 = FOUND_ROOM
    # the found room with its far side's recess and the gate; the secret night room with its frame's stub; between
    # them the passage and the room's far side's recess (the found door's frame's recess lies west of that, x 2304..2340)
    areas = [(x0, y0 - ajarmap.DEPTH - ajarmap.STUB, x1, y1 + 16),
             (SR_ROOM[0], SR_ROOM[1], SR_ROOM[2], SR_ROOM[3] + ajarmap.DEPTH + ajarmap.STUB),
             (SR_MOUTH[0] - 4, SR_PASSAGE[1] - 8, SR_PASSAGE[2] + 8, SR_ROOM[1])]
    out = []

    def bbox(poly):
        xs, ys = [v[0] for v in poly], [v[1] for v in poly]
        return (min(xs), min(ys), max(xs), max(ys))

    def touching(box):
        return [(i, bbox(poly)) for i, poly in enumerate(m.polys)
                if not (bbox(poly)[2] < box[0] or bbox(poly)[0] > box[2] or bbox(poly)[3] < box[1] or bbox(poly)[1] > box[3])]

    for k, off in ((THEN, SHIFT), (BEFORE, 2 * SHIFT)):
        boxes = [(a[0] + off - 1, a[1] - 1, a[2] + off + 1, a[3] + 1) for a in areas]
        inside, touch = set(), {}
        for box in boxes:
            for i, pb in touching(box):
                if box[0] < pb[0] and pb[2] < box[2] and box[1] < pb[1] and pb[3] < box[3]:
                    inside.add(i)
                else:
                    touch[i] = pb
        touch = [(i, pb) for i, pb in sorted(touch.items()) if i not in inside]
        inside = len(inside)
        if touch or not inside:
            raise ValueError(f"MAP27's FR at {k}: {inside} sectors inside, others touching it: {touch}")
        out.append(inside)
        (fx, fa), (_, fb) = FOUND_MOUTH
        rb = (fx + off - 1, min(fa, fb) - 1, fx + off + ajarmap.DEPTH + FOUND_STUB + 1, max(fa, fb) + 1)
        mine, others = [], []
        for i, pb in touching(rb):
            (mine if rb[0] < pb[0] + 1 and pb[2] < rb[2] and rb[1] < pb[1] + 1 and pb[3] < rb[3] else others).append(pb)
        pocket = (POCKET[0] + off, POCKET[1], POCKET[2] + off, POCKET[3])
        if len(mine) != 2 or others != [pocket]:
            raise ValueError(f"MAP27: the found door's frame at {k} (its recess and stub {mine}) meets {others}, not the "
                             f"pocket {pocket} alone")
    line = (f"MAP27 parts FR: the found room, its gate and the secret night room, {out[0]} sectors AFTER, {out[1]} on the eve, "
            f"touching none of Ajar's other rooms; joined to the pocket behind the burst wall only by the found door's "
            f"frame {FOUND_FRAME + THEN_ID * THEN} / {FOUND_FRAME + THEN_ID * BEFORE}: ok")
    PARTS.append(line)
    pieces[0].notes.append(line)


def check_void(pieces, m):
    """Ajar's own sectors lie in the pieces' void (each one's middle and corners pulled 4 in)."""
    for k, poly in enumerate(m.polys):
        cx = sum(v[0] for v in poly) / len(poly)
        cy = sum(v[1] for v in poly) / len(poly)
        pts = [(cx, cy)] + [(v[0] + (cx - v[0]) * 4 / max(1, math.hypot(cx - v[0], cy - v[1])),
                             v[1] + (cy - v[1]) * 4 / max(1, math.hypot(cx - v[0], cy - v[1]))) for v in poly]
        for p in pieces:
            x1, y1, x2, y2 = p.bounds()
            for q in pts:
                if not (x1 <= q[0] <= x2 and y1 <= q[1] <= y2):
                    continue                    # (sector_at is for points within the piece)
                s = p.sector_at(q)
                if s is not None:
                    raise ValueError(f"MAP27: own sector {k} at {q} lies in {p.name}'s sector {s} (piece {p.number})")


def counts(pieces, own):
    """What the build prints: monsters AFTER by skill and class (the house, The Chasm), what the eve holds, the parts."""
    out = []
    after, eve, cafter, ceve = pieces
    for name, p in (("MAP27 AFTER", after), ("MAP27 The Chasm AFTER", cafter), ("MAP27 The Chasm on the eve", ceve)):
        for band, sk in (("1-2", "skill1"), ("3", "skill3"), ("4-5", "skill4")):
            got = {}
            for t in p.things:
                if t is not None and t["type"] in C.NAMES and t.get(sk) and t.get("single"):
                    got[C.NAMES[t["type"]]] = got.get(C.NAMES[t["type"]], 0) + 1
            out.append(f"    {name} skill {band}: {sum(got.values())} monsters: "
                       + ", ".join(f"{k} {v}" for k, v in sorted(got.items(), key=lambda kv: -kv[1])))
            items = sum(1 for t in p.things if t is not None and (t["type"] in H.PICKUPS or t["type"] in H.KEYS)
                        and t.get(sk) and t.get("single"))
            out[-1] += f"; {items} items and keys"
    keys = [C.KEYS[t["type"]] for t in after.things + cafter.things if t is not None and t["type"] in C.KEYS]
    out.append(f"    MAP27 AFTER keys: {', '.join(keys)}")
    for name, p in (("MAP27 the eve", eve),):
        left = [t["type"] for t in p.things if t is not None and (t["type"] in C.MONSTER_TYPES or t["type"] in H.PICKUPS
                                                                 or t["type"] in H.KEYS)]
        out.append(f"    {name}: {len(left)} monsters, items and keys; "
                   f"{sum(1 for t in p.things if t is not None and t['type'] == ajarmap.DOOR_T)} hinge doors")
    out += [f"    {line}" for line in PARTS]
    out.append("    MAP27 the eve's 30 shut sectors: " + "; ".join(EVE_NOTES))
    return out
