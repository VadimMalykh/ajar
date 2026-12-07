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
    inert. Doorways 1 and 3 are hinge doorways; every other door of id's stands open (ARCHES); id's lifts work (LIFTS);
    what was done with each of id's 30 shut sectors is in the build's notes (EVE_NOTES). Its look (eve_look, look27.py):
    the Institute's, room by room from looktry.HAND["MAP10"]; door 3 and the night room's are the Institute's ordinary
    colour doors, YELLOW, VIOLET (hinge.zs Colour, tools/gfx_hinge.py EVE_COLOUR); AFTER id's leaves with no numeral
    (BIGDOOR1). The Flip is GREEN and PINK (its own pictures, gfx_hinge.make_flip's MAP27 set).
  NOW (the AjarThen thing's own time, at x 0) has nothing.
  The Chasm (chasm(): MAP24's ledge cavern behind The Chasm's door) is sewn in at both times, north of each house, and
  is not of either time (PLAN.md, "MAP27: The Chasm at war at both hours, one place", 2026-12-06): Doom's at both, the
  two copies the same (id's tenants, items, nukage, lava, secret and lines), kept in step as one place by map27.zs.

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
  5  The Chasm's door (id's BIGDOOR3): leans on the eve in the study (the console room 55, behind id's door 69's arch),
     facing its way in, Doom's own things round it (eve27.study27); until 2026-12-07 it leaned in the cave 167.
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
out's mouths 590 (AFTER only); The Chasm's door's far side 325 / 345, its far doorway 125 / 145; the found door's frame
124 / 144, its far side 221 / 241 (RED's).

The found door (stage 2, as built for Monster Condo: map_hinge.found_room, hinge.zs FOUND_A / FOUND_E): Ajar's RED, 64
wide, hangs AFTER from the first tic, new and open, in frame FOUND_FRAME (124) cut into the back of the cave's 64 wide
bay (FOUND_CUT: id's line 1014, x -1120, y -1728..-1664, moved 8 west by FOUND_BACK; in sector 183, where id's sphere stands):
dead ahead of the ledge 180 where id's teleporter 1011 sets the player down, the secret's own way in; not seen from
the stairs from door 174 (a found door is found). On the eve its twin (144) is bare and the bay empty. Its far side is
in the south wall of the found room (FOUND_ROOM, the bay's floor), in the void south of the stairs: on the eve the
lever of the cause in its north wall, AFTER the gate (shut until the cause is 1) and the secret way out behind it
(secret_way: Exit_Secret, MAPINFO's secretnext MAP34).

The parts check (parts(): the build fails unless it holds): each house flooded on foot from its places' seeds, the
hinge doorways shut (the PINK side's recess is HL's); on the eve four parts, W (with the cross-shaped hall, the console room and the cave), ST, HL and
XA + XB + NR; AFTER, id's doors taken as passable (148 from XA only), W with the cave by door 174, ST with its one-way
teleporter to the cave (and so W), HL, XA + XB + NR (XB not back to XA). FR (the found room, its gate and the
secret way, Ajar's own map) is a part of its own at both times, joined to the cave only by the found door's frame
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
LEAN = {FLIP: (-1344, -880, 180, 144),  # the Flip: XA's room 144, facing west: seen from door 148's arch (x -1512..-1496)
        5: (-32, -696, 0, 55)}          # The Chasm's door: in the study (the console room 55, behind id's door 69),
                                        # against its west wall, facing east, the way in (eve27.study27: Doom's things
                                        # round it; PLAN.md, "MAP27: the study, Doom's own things"); the cave is bare
LEAN_FAR = {FLIP: FAR0 + FLIP_STORE, 5: FAR0 + 5}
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
LIFTS = {590: 177, 855: 177, 946: 59, 592: 176}     # id's lifts' lines (592 walked over): working at both times
BLOCK25 = (821, 822, 823, 824)   # id's switches round the block 25 in 24 (lower it): working at both times
LIFT_SECTORS = (177, 59, 176, 25)    # (the parts check takes their floors as meeting any floor)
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
CHASM_DOOR = 5                   # hinge door 5: id's BIGDOOR3 by name, no numeral (hinge.zs Look 6)
CHASM_FAR = (146, 0)             # its far side: line 146 (id's blue door 179's face toward 178), 128 wide, from its start
CHASM_FAR_TRIM = ("METAL7", "FLOOR7_1")
DK = 105                         # the far doorway (the model's FAR): 125 AFTER, 145 on the eve (hinge.zs DK_A, DK_E)
DK_CUT = (267, 0)                # line 267 (platform 31 to sector 6, cut away), 128 wide
DK_TRIM = ("METAL5", "FLOOR7_1")
# the found door (map_hinge's, Ajar's RED): its frame in the back of the cave's bay (line 1014, 64 long, filled), its
# room and the secret way in the void east and south of it, south of the stairs (their south wall y -1664)
FOUND_FRAME, FOUND_COLOUR = H.FOUND_FRAME, H.FOUND_COLOUR
FOUND_CUT = (1014, 0)            # id's line 1014: (-1120, -1664) to (-1120, -1728), the bay's back, facing west
FOUND_BACK = 8                   # the bay's back moved 8 west (to x -1128: the bay 64 wide, 56 deep), and the recess
FOUND_STUB = 20                  # behind it 16 + 20 deep (to x -1092): a player (radius 16) reaches the portal at the
                                 # recess's back (16 behind the face) only with 16 more behind it, and the recess may not
                                 # touch the corner (-1088, -1664) of the stairs' annex (cut_place's rule)
FOUND_BAY = 183                  # the bay's sector (the cave's east part)
FOUND_AT = (-1152, -1696)        # the found door hung AFTER: 24 in front of the frame's face, in the bay
FOUND_ROOM = (-1056, -2112, -864, -1920)    # the found room (192 by 192; its far side's recess south of it to -2176)
FOUND_FLOOR = 56                 # the bay's floor
SECRET_LONG = 192                # the secret way out behind the gate: a passage this long (to y -1712), its last 32
                                 # past the exit line
NO_TENYEAR = 9                   # a frame's args[4]: no ten-year door (then.zs)
CHASM_LEAN = {3: (-2944, 448, 180)}     # door 3 on the eve on platform 31, facing the ledges (MAP24's own coordinates)
DEST = (-1136, -1100, 90)        # the pads' destination in corridor 50 (where the ledges begin), facing north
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
    """The eve's machinery: every door open, every trigger and teleporter inert, nothing that hurts; the lifts work."""
    for i in TRIGGERS:
        p.set_line(i, None)
    for i in TELEPORTS:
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
    EVE_NOTES.append(f"teleporters {list(TELEPORTS)} inert; lifts by lines {sorted(LIFTS)} and the block 25 (lines "
                     f"{list(BLOCK25)}) working")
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


def house(wadf, xl, eve):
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
    H.hinge_faces(p, eve, DOORS)
    hall_side(p, eve)
    if eve:
        H.arches(p, ARCHES, DOORS)
        eve_house(p)
        eve_look(p)
    fid = TEN + THEN_ID * (BEFORE if eve else THEN)
    p.cut(*TEN_CUT, fid, fid - THEN_ID if eve else fid + THEN_ID)
    # the found door's frame at both times (the eve's twin bare)
    if p.sectors[FOUND_BAY]["heightfloor"] != FOUND_FLOOR:
        raise ValueError(f"MAP27: the bay's floor is {p.sectors[FOUND_BAY]['heightfloor']}, not FOUND_FLOOR {FOUND_FLOOR}")
    l = p.lines[FOUND_CUT[0]]
    for v in (l["v1"], l["v2"]):
        x, y = p.verts[v]
        p.verts[v] = (x - FOUND_BACK, y)
    p.notes.append(f"line {FOUND_CUT[0]}: the bay's back moved {FOUND_BACK} west (x {-1120 - FOUND_BACK}), the found door's frame in it")
    fid = FOUND_FRAME + THEN_ID * (BEFORE if eve else THEN)
    p.cut(*FOUND_CUT, fid, fid - THEN_ID if eve else fid + THEN_ID, stub=FOUND_STUB)
    # id's exit door 152: its inner face (786, made a wall of 152 by trim()) the passage's mouth to the night room
    line, a, b = SEAM
    p.seam(line, (a[0] + dx, a[1]), (b[0] + dx, b[1]))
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
    hinge doorways shut; a lift's floor meets any floor. AFTER every other door of id's open (but door 148 from XB,
    ONE_WAY), and id's teleporter 1011."""
    hinge = {d["sector"] for d in DOORS.values()}

    def fc(s):
        S = p.sectors[s]
        f, c = S["heightfloor"], S["heightceiling"]
        if not eve and c <= f and s not in hinge:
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
            lift = u in LIFT_SECTORS or v in LIFT_SECTORS
            if cv - fv < OPENING or cu - fu < OPENING:
                continue
            if not lift and (fv - fu > STEP or min(cu, cv) - max(fu, fv) < OPENING):
                continue
            g.setdefault(u, set()).add(v)
    for i in p.seams:
        s = p.side_sector(i, 0)
        g.setdefault(s, set()).add(NR)
        g.setdefault(NR, set()).add(s)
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
        want = {"W": (134, W | CV, ST | HL | X), "ST": (0, ST, W | CV | HL | X), "HL": (62, HL, W | CV | ST | X),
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
    none = sorted((walkable - set().union(*four)) - {NR}, key=str)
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
    but two: The Chasm's door's far side where id's blue door stood, and the far doorway on platform 31. Every pad in the
    nukage, and one of the same kind in each lava pit, brings the player to corridor 50. The same at both times (PLAN.md,
    "MAP27: The Chasm at war at both hours, one place", 2026-12-06): id's monsters (tenants(): skills 1 and 2 have
    skill 3's) and items, the nukage and lava as id made them, id's lines that raise the pits, id's secret; id's look.
    The two copies are kept in step as one place by map27.zs (Map27: what is killed, taken, raised or found in one is so
    in the other; the copy at the time the player is not in is held still), and its tenants are kept in it there
    (blockmonsters on its door's far side and on the far doorway's frame, and AjarSense does not lead them through)."""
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
    # The Chasm's door's far side, where id's blue door 179 stood (its face, line 146, now a wall of 178): the door
    # seen shut (AJHB6) until it hangs somewhere at this time
    far = FAR0 + CHASM_DOOR + THEN_ID * (BEFORE if eve else THEN)
    line, at = CHASM_FAR
    p.cut(line, at, far, far - THEN_ID if eve else far + THEN_ID, far_colour=1, width=128, height=128, stub=STUB_W,
          trim=CHASM_FAR_TRIM)
    fl = next(l for l in p.lines if l is not None and l.get("id") == far)
    p.sides[fl["sidefront"]]["texturemiddle"] = "AJHB6"
    fl["blockmonsters"] = True                  # (its tenants do not leave by it: shots and sight still cross)
    # the far doorway: a frame 128 wide in platform 31's east wall (line 267; sector 6 cut away), no ten-year door
    fid = DK + THEN_ID * (BEFORE if eve else THEN)
    line, at = DK_CUT
    p.cut(line, at, fid, fid - THEN_ID if eve else fid + THEN_ID, width=128, height=128, stub=STUB_W, fit=True,
          trim=DK_TRIM, only=NO_TENYEAR)
    fl = next(l for l in p.lines if l is not None and l.get("id") == fid)
    fl["blockmonsters"] = True                  # (nor by a door hung there)
    p.notes.append(f"lines {far}, {fid} (its door's far side, the far doorway): blockmonsters")
    return p


def secret_way(m, t, at):
    """The secret way out behind the found room's gate, AFTER (map_hinge.found_room): a short passage in the look of
    the secret ways out (MAP15's rose, ajarmap.way_home(rose=True)); crossing its line SECRET_LONG - 32 along ends the
    level by Exit_Secret (MAPINFO's secretnext: MAP34). (Monster Condo's, on the found room's floor here.)"""
    xa, y, xb = at
    z = FOUND_FLOOR
    c = t.then
    look = dict(floor=z, ceil=z + 112, light=160, wall="AJXW2", ftex="AJXG2", ctex="AJXC2", color=ajarmap.ROSE)
    end = y + SECRET_LONG - 32
    c.room((xa, y, xb, end), **look)
    c.room((xa, end, xb, y + SECRET_LONG), **dict(look, ftex="AJXR2"))
    c.line((xa, end), (xb, end), special=C.SPECIALS["Exit_Secret"], playercross=True)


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
    # the brass frame (east end), 128 wide; its twin on the eve a bare doorway with no home
    t.frame((x + 320, lo), (x + 320, hi), (1, 0), BRASS, z, only=both, height=128, stub=STUB_W, fit=True,
            then=dict(trim=BRASS_TRIM, home=NIGHT_FAR + THEN_ID), before=dict(trim=EVE_TRIM))


def own_map():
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
        t.used(FOUND_FRAME + THEN_ID * when, "the found door's frame")
        t.used(DK + THEN_ID * when, "The Chasm's far doorway")
        t.used(FAR0 + CHASM_DOOR + THEN_ID * when, "The Chasm's door's far side")
    night_room(m, t, look)
    H.found_room(m, t, secret=secret_way, before_look=look and look["lab"], room=FOUND_ROOM, floor=FOUND_FLOOR)
    t.ten_year(*TEN_LEAN, when=THEN)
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
    # the Flip and The Chasm's door leaning in the house on the eve, door 3 in The Chasm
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
    # the found door: Ajar's RED, hung AFTER in frame 124 from the first tic (24 in front of its face, in the bay)
    after = pieces[0]
    x, y = FOUND_AT
    got = after.sector_at((x + SHIFT, y))
    assert got == FOUND_BAY, f"the found door hangs in sector {got}, not the bay {FOUND_BAY}"
    after.things.append(dict(x=float(x + SHIFT), y=float(y), angle=180, type=ajarmap.DOOR_T, arg0=ajarmap.far_id(FOUND_COLOUR),
                             arg1=FOUND_COLOUR, arg2=FOUND_FRAME + THEN_ID * THEN, **every))
    own = own_map()
    C.music_by_place(pieces, own)
    check_void(pieces, own)
    fr_check(pieces, own)
    return pieces, own


def fr_check(pieces, m):
    """FR, the found room with its gate and the secret way (Ajar's own map), is a part of its own at both times: none
    of Ajar's other rooms touches it (the night room and its passage), and in each house the found door's frame opens
    from the cave alone (its recess's sector meets only CV's sectors). ValueError else; its line in the build's notes."""
    x0, y0, x1, y1 = FOUND_ROOM
    area = (x0, y0 - ajarmap.DEPTH - ajarmap.STUB, x1, y1 + 16 + SECRET_LONG)      # the far side's recess to the way's end
    out = []
    for k, off in ((THEN, SHIFT), (BEFORE, 2 * SHIFT)):
        box = (area[0] + off - 1, area[1] - 1, area[2] + off + 1, area[3] + 1)
        inside, touch = 0, []
        for i, poly in enumerate(m.polys):
            xs, ys = [v[0] for v in poly], [v[1] for v in poly]
            pb = (min(xs), min(ys), max(xs), max(ys))
            if pb[2] < box[0] or pb[0] > box[2] or pb[3] < box[1] or pb[1] > box[3]:
                continue
            if box[0] < pb[0] and pb[2] < box[2] and box[1] < pb[1] and pb[3] < box[3]:
                inside += 1
            else:
                touch.append((i, pb))
        if touch or not inside:
            raise ValueError(f"MAP27's FR at {k}: {inside} sectors inside, others touching it: {touch}")
        out.append(inside)
    for p, when in ((pieces[0], "AFTER"), (pieces[1], "the eve")):
        fid = FOUND_FRAME + THEN_ID * (BEFORE if p is pieces[1] else THEN)
        fl = [i for i, l in enumerate(p.lines) if l is not None and l.get("id") == fid]
        if len(fl) != 1:
            raise ValueError(f"MAP27: the found door's frame {fid} {when}: {len(fl)} lines")
        rec = {p.sector_at((FOUND_AT[0] + 24 + 8 + p.dx, FOUND_AT[1]))} - {None}        # (behind the frame's face)
        if not rec or rec & set(CV_SECS):
            raise ValueError(f"MAP27: no recess behind the found door's frame {fid} {when}: {sorted(rec)}")
        # the recess and its stub (new sectors of the cut): what they meet outside themselves must be the cave's
        ids = len(p.doom["sectors"])
        near, grew = set(), True
        while grew:
            grew = False
            for i, l in enumerate(p.lines):
                if l is None or "sideback" not in l:
                    continue
                a, b = p.side_sector(i, 0), p.side_sector(i, 1)
                for u, v in ((a, b), (b, a)):
                    if u in rec and v not in rec:
                        if v >= ids:
                            rec.add(v)
                            grew = True
                        else:
                            near.add(v)
        if not near or not near <= set(CV_SECS) or len(rec) > 3:
            raise ValueError(f"MAP27: the found door's frame {fid} {when} (recess {sorted(rec)}) opens onto sectors "
                             f"{sorted(near)}, not the cave alone")
    line = (f"MAP27 parts FR: the found room, its gate and the secret way, {out[0]} sectors AFTER, {out[1]} on the eve, "
            f"touching none of Ajar's other rooms; joined to the cave (sector {FOUND_BAY}) only by the found door's frame "
            f"{FOUND_FRAME + THEN_ID * THEN} / {FOUND_FRAME + THEN_ID * BEFORE}: ok")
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
