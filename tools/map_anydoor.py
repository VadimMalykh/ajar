"""MAP26 "Any Door Will Do": the fifth version (PLAN.md, "MAP26 "Any Door Will Do": the first version, as decided",
"... the first playable version", "... the second version, as decided", "... the second version (built ...)", "... the
third version, as decided", "... the third version (built ...)", "... the fourth version, as decided" and "... the
fourth version, as built" and "... the fifth version (built 2026-12-22)": BLUE at the top of the arena's stair, both
TEAL leaves loose in the hub's NW, the night room whole and its bars shut for good, four frames more). Six of Doom II's
maps, read from the player's own doom2.wad at build time (tools/classic.py: nothing of id's in the repository, only indices, offsets and checksums), and Ajar's own map
between them; and since 2026-12-22 a seventh, Entryway's first hall, where the level starts (tools/entry26.py). In build/ajar-classic.pk3 only; src/zscript/map26.zs is the level's code, tools/puzzle26.py its model.

The places (piece numbers, offsets; coordinates below are the level's unless said "MAP0n's own"):
  H, K  Tricks and Traps (MAP08), piece 1, as it is (0, 0): the room of eight doors (the hub), the cyberdemon's room, and
        behind three of the hub's doors what id had there: NE the rocket launcher's hall and its demons, NW the room
        of the imps on the ledges (the two TEAL leaves lean in the red skull's niche and beside it), SE the corridor and the pit of imps.
  C     The Crusher (MAP06), piece 2, at C_D: the crusher's box, the stairs, the hall, the river and the pen.
  E     Entryway (MAP01), piece 7, at entry26.E_D: its first hall with the start ledge, and the green corridor; the level
        starts at id's start there. The lying frame in the hall's floor, the room on its side it leads to, the green
        armour in the niche: tools/entry26.py. A passage of Ajar's from the green corridor's end into A's room 7. Part
        of A in the model (on foot, no door, no key).
  A     Underhalls (MAP02), piece 3, at A_D: from id's start room (7; the level's own start until 2026-12-22) to the red
        card's trap.
  D     Dead Simple (MAP07), piece 4, at D_D, tags 666 and 667 kept: the whole arena, its middle (the stair and the exit
        switch's block) replaced by Ajar's block: the stair that 667 raises (BLUE leans at its top: the fifth
        version), frame 104 in its north face and the second doorway's far end in its east face.
  O     Circle of Death (MAP11), piece 5, at O_D: whole (the fourth version; the circle only in the third), id's lines as
        id's: the first doorway's far end in the east court's north wall, frame 108 in room 36 (behind id's blue door),
        the third doorway's near end where id's exit switch is, frame 112 in id's exit room, frame 113 in the yard one stair
        up from the east court.
  T     The Citadel (MAP19), piece 6, at T_D (the fourth version): whole, with id's monsters, but id's exit building
        (sectors 10 to 18) and its three skulls: the third doorway's far end in the alcove behind id's start, the second
        doorway's near end in the courtyard's west wall, frame 110 beside it; in the exit building's hole Ajar's block (below).
  Ajar's own map: J1 (A's red door to the hub's S door), the hub's alcoves behind N, SW and W (each gate 96 or more
  deep), the bay of A's closet (GREEN's far side), the bay of A's blue armour room (VIOLET's far side), the waves'
  waiting room, and in The Citadel's exit building the way out: a forecourt on id's steps (frame 111), id's three bars
  (rusted shut: no way), the night room (ajarmap.way_home: BLUE's far side, the brass frame, which takes any door, and in
  the north wall frame 109, empty). Doors alone lead into the night room: BLUE hung anywhere, or one hung in 109 or 190.

Ids: frames 101 (A), 102 and 103 (C), 104 to 106 (D), 107 (the pit's rim), 108 (the Circle's room 36), 109 (the night
room's north wall), 110 (The Citadel's courtyard), 111 (its forecourt), 112 (the Circle's exit room), 113 (the Circle's
east yard), 190 the brass frame (any door; BLUE's makes the way out, mouths 590); far
sides 201 to 205 (RED C's box, BLUE the night room, GREEN A's closet, YELLOW K, VIOLET A's blue armour room); gates
4001 to 4008 (the hub's doors); the doorways 151 (the pit's south wall) / 251 (the Circle's east court), 152 (The
Citadel's courtyard) / 252 (D's block), 153 (the Circle's exit room, 64 wide) / 253 (The Citadel's start, 64 wide).
Sector tags of the own map: TAG_* below (6000 on), the turned hall's 7000 to 7900 (entry26); pieces' tags are classic's
(10000 n + id's)."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import ajarmap
import classic
import entry26
from classic import Piece, HUB, far_id, NAMES, KEYS
from udmf import Map

RED, BLUE, GREEN, YELLOW, VIOLET = ajarmap.RED, ajarmap.BLUE, ajarmap.GREEN, ajarmap.YELLOW, ajarmap.VIOLET
TEAL = ajarmap.TEAL
H_N, C_N, A_N, D_N, O_N, T_N = 1, 2, 3, 4, 5, 6
A_D = (624, -400)                  # Underhalls: its entry hall's north-east wall (x 1312..1472 of MAP02) under the hub's S
C_D = (4600, 1500)                 # The Crusher, east of everything
D_D = (8000, 2000)                 # Dead Simple, further east
O_D = (4400, -2200)                # Circle of Death, south of The Crusher, between the pit and Dead Simple
T_D = (11776, 0)                   # The Citadel, east of Dead Simple (on the 64 grid: x 8832..14400, y -2752..3264)

# --- ids --------------------------------------------------------------------------------------------------------
F_A, F_C1, F_C2, F_DN, F_DYN, F_DYS, F_PIT, F_O, F_NR = 101, 102, 103, 104, 105, 106, 107, 108, 109
F_TC, F_TF, F_OX, F_OY = 110, 111, 112, 113   # The Citadel's courtyard, its forecourt; the Circle's exit room, its east yard
BRASS = ajarmap.HOME               # 190
WAY = 1                            # the first doorway: 151 in the pit's south wall, 251 in the Circle's east court
WAY2 = 2                           # the second: 152 in The Citadel's courtyard, 252 in D's block
WAY3 = 3                           # the third (64 wide): 153 in the Circle's exit room, 253 in The Citadel's start
TAG_J1DOOR = 6001                  # J1's red door (Door_LockedRaise, lock 129: any red key)
TAG_BARS = {ajarmap.BLUE: 6004, ajarmap.RED: 6005, ajarmap.YELLOW: 6006}   # id's three bars before the night room
TID_WAVE, TID_WAVE2 = 2601, 2641  # the hub's waves, waiting (map26.zs moves them into the hub when the yellow card, the
                                   # blue card is taken)
TID_BARS = 2695                    # nobody's: what the bars' lines ask for (Thing_Activate; map26.zs says the words)
LOCK_RED, LOCK_BLUE, LOCK_YELLOW = 129, 130, 131

# --- H and K: Tricks and Traps ------------------------------------------------------------------------------------
# Kept: the octagon (30) and its sky square (35); the eight alcoves on the hub's side, the door sectors and what id had
# right behind them (N 77, E the room 18, S the step 28, SW 44, W the sill 39); K, the cyberdemon's room (47, its step
# 50, its pillars 48, 51, 60, the niche 49 where id's yellow skull lies). Everything the alcoves stood on is at the
# hub's floor (0); the door sectors shut at 0.
# The second version (point 1): behind three doors what id had there, its things and its lines as id's:
# - NE: the alcove 66, the rocket launcher's hall 65 and its floor 112 to 116 (the stair that id's line 211, W1, builds
#   when the launcher is fetched, tag 11), the demons' closet 21 (twelve on skill 3; 24 up from the hall: they come
#   down the stair), with id's switch there that opens NE again (218, SR, tag 12) after id's line 648 (W1) has shut it.
#   (Its other way out, 118, is cut: the switch 208 opens nothing.)
# - NW: the alcove 83, the moat 79 (nukage, 72 down, 16 wide) round the platform 80 (tag 22: id's line 599 in the room
#   lowers it into the nukage, the switch 572 raises it), 91, the room 90 with the ledges 92, 94, 95, 96 (tag 27: 24
#   imps on skill 3, lowered by id's line 596 in the niche's mouth) and the niche 93 (a TEAL leaf leans where id has the
#   red skull: its ceiling raised from 64 to 112 for the door; the other leans beside it; map26.zs lowers the ledges too
#   when either is taken).
# - SE: the corridor 23 (id's shotgun) and the pit 22 with its passages 25, 26 (25 imps on skill 3; id's teleporter,
#   line 352, from the pit's west edge up to the corridor). The first fixed doorway has its near end (151) in the pit's
#   south wall (line 351), its far end (251) in the Circle's east porch (the third version; in D's block until then);
#   frame 107 in the corridor's west wall (line 84), looking east along it and across the pit.
H_NE = (65, 112, 113, 114, 115, 116, 21)
# The third version, point 1: the reward closet. id's switch 208 in the demons' closet (S1 Door_Open, tag 13) opens the
# hall's north door 118, which led on to the rest of id's map; 118 and the stub behind it (119 and 120, 128 wide and
# 128 deep) are kept as a closet, shut beyond (120's step up to 121 a wall); in it a soulsphere and a cell pack.
H_CLOSET = (118, 119, 120)
H_CLOSET_WALL = (226, "STARG1")    # 120's north side, the step up to 121 (cut): a wall in the closet's own STARG1
H_CLOSET_ITEMS = ((2013, 3008, 3744), (17, 3008, 3680))     # (MAP08's own coordinates; 120 is 16 up, 119 at the hall's)
H_NW = (79, 80, 90, 91, 92, 93, 94, 95, 96)
H_SE = (23, 22, 25, 26)
H_K = (47, 48, 49, 50, 51, 60)
# The lion's cage (PLAN.md, "MAP26: the room behind E, the lion's cage", built 2026-12-03): the room behind E (18) was
# id's teleporter room; the METAL4 block in its east side is a cabin. Kept now: its door 20 (64 by 64, tag 1: 10001),
# whose face is the lion (line 243, upper SW2LION: GR Door_Open, as id's: a shot opens it, for good), and the cabin 16
# behind it (64 by 64, 128 high); id's teleporter between them (line 249) is off. The pads at the block's ends (17, 19)
# stay cut (lines 242 and 248, walls). In the cabin an arch-vile on every skill, asleep, facing the lion, and behind
# it against the east wall a BFG9000 (not the level's only one, as this said until 2026-12-03: Dead Simple has id's own
# in its yard, and since the fourth version the whole Circle of Death has id's (its thing 110)).
# The cabin's floor is the room's FLAT18 (2026-12-04; it was id's GATE1 still, the arrival pad's star: with the
# teleporter off, a pad that takes nobody anywhere. Vadim, playing: "why it shown as teleport?").
H_CAGE = (20, 16)
H_CAGE_LINES_OFF = (242, 248, 249)  # 242 and 248: the pads' teleporters (walls once 17 and 19 are cut); 249 the cabin's
H_CAGE_VILE = (64, 2520, 2528, 180)     # (MAP08's own = the level's) its box 2500..2540: clear of the door's line (2496)
H_CAGE_BFG = (2006, 2544, 2528)
H_KEEP = (30, 35, 74, 75, 36, 33, 31, 45, 42, 82, 78, 76, 37, 34, 32, 46, 43, 84, 77, 66, 18, 28, 44, 39, 83) + H_K \
    + H_NE + H_NW + H_SE + H_CLOSET + H_CAGE
H_ALCOVES = (74, 75, 36, 33, 31, 45, 42, 82, 77, 66, 18, 28, 44, 39, 83)
H_DOORS = (78, 76, 37, 34, 32, 46, 43, 84)
H_NICHE = 93                       # the red skull's niche: a TEAL leaf leans there
# the two TEAL leaves: one in the niche (id's red skull at (1120, 3216)), which is 64 wide and holds one leaf; the other
# beside its mouth, on the slanted wall west of it (line 563, (1088, 3264) to (960, 3328)), 20 off it
NW_LEAVES = ((1120, 3232, 90), (1033, 3314, 63))
# the walls trim() leaves behind the alcoves, as (line, its first vertex, its second): each a seam into an own sector
SEAMS_H = {"N": (123, (1920, 2880), (2112, 2880)), "S": (67, (2080, 2344), (1952, 2344)),
           "SW": (101, (1856, 2336), (1768, 2424)), "W": (58, (1760, 2528), (1760, 2656))}
PIT_WAY = (351, 192)               # the doorway's near end: the pit's south wall, x 3104..2976 (y 1664)
PIT_FRAME = (84, 128)              # frame 107: the corridor's west wall (x 2176), y 1856..1984
PIT_SWITCH = 355                   # id's switch in the passage 26 (SR Door_Open tag 4: the SE door, for good)
SE_JAMBS = (79, 87)                # the SE alcove's jambs on the hub's side: DOORBLU2, as W's DOORRED2 and NW's DOORYEL2
K_YELLOW = (409, 32)               # YELLOW's far side: K's east step's wall (x 1792), y 2080..1952, facing the cyberdemon
K_CYBER = 100                      # id's cyberdemon (1344, 2016), facing east
K_NICHE = (1248, 2016)             # the niche behind it: the blue card, where id has the yellow skull (thing 123)
E_TENANTS = [(3001, 2368, 2480, 180, 1), (3001, 2400, 2560, 180, 1), (9, 2336, 2608, 180, 1), (9, 2400, 2640, 180, 3),
             (3001, 2344, 2536, 180, 3), (9, 2496, 2656, 180, 4), (3001, 2496, 2400, 180, 4), (3004, 2288, 2640, 180, 1)]


def hub(wadf, xl):
    p = Piece(wadf, xl, "MAP08", H_N)
    l63, l64 = p.lines[63], p.lines[64]           # the S door opens from J1's side too (as in the eight doors lab)
    for k in [k for k in l63 if k == "special" or k.startswith("arg") or k in Piece.ACTIVATION]:
        l64[k] = l63[k]
    p.notes.append("line 64 (the S door's far face): line 63's DR special")
    p.set_sector(50, heightfloor=-32)             # K's east step level with the room: YELLOW's far side is on its floor
    p.set_sector(H_NICHE, heightceiling=112)      # BLUE stands in the niche (96 high)
    for i in (378, 379, 380, 402):                # its teleport lines (barons'), and the niche's switch
        p.set_line(i, None)
    for s in H_ALCOVES:
        p.set_sector(s, heightfloor=0)
    for s in H_DOORS:
        p.set_sector(s, heightfloor=0, heightceiling=0)
    # the cage at the hub's floor too (id's 8: a step down out of it, and its door's lower face bare once the room is at
    # 0); the door shut on its floor (id's stood 8 open, a slit the arch-vile would see and burn the player through)
    p.set_sector(20, heightfloor=0, heightceiling=0)
    p.set_sector(16, heightfloor=0, texturefloor="FLAT18")      # no pad's star: nothing teleports here now
    p.trim(sectors=H_KEEP)
    for i in H_CAGE_LINES_OFF:                    # id's teleports on the E room's walls and into the cabin: off
        p.set_line(i, None)
    line, tex = H_CLOSET_WALL                      # the reward closet (the third version, point 1)
    p.set_side(line, texturemiddle=tex)
    for t, x, y in H_CLOSET_ITEMS:
        p.add_thing(t, x, y)
    for i, t in enumerate(p.things):              # K: the cyberdemon alone; the skulls out (the blue card in)
        if t is not None and (t["type"] in classic.MONSTER_TYPES and i != K_CYBER and p.sector_at((t["x"], t["y"])) in H_K
                              or t["type"] in KEYS):
            p.remove_thing(i)
    p.add_thing(5, *K_NICHE)
    for name, (line, a, b) in SEAMS_H.items():
        p.seam(line, a, b)
    # The leash (the second version, point 2): the hub's three key gates are Doom's key doors that shut again (id's W
    # and NW are D1 doors, open for good): Door_LockedRaise with a wait of 150, repeatable; SE gets a blue lock. A key
    # door is opened by the player alone (doomlab.zs, AjarDoomLab.Leash).
    for line in (60, 111):
        p.set_line(line, "Door_LockedRaise", 0, 16, 150, p.lines[line]["arg3"], repeat=True)
    p.set_line(97, "Door_LockedRaise", 0, 16, 150, LOCK_BLUE, repeat=True)
    # ... and is marked blue as id marks W and NW (2026-12-11, Vadim, playing: "Blue-key door is not indicating blue
    # (yellow and red - ok)"): id's key marking in this hub is the alcove's two jambs on the hub's side, DOORRED2 (W:
    # lines 48, 57) and DOORYEL2 (NW: 102, 110), 16 long, one column of skulls each; door faces (BIGDOOR3) and tracks
    # are plain. SE's jambs (79, 87; BROWNGRN as the plain alcoves') get DOORBLU2. They run square to the diagonal
    # door, 16 * sqrt(2) long: the 16-wide texture drawn that wide (scalex_mid), one column of skulls as on W and NW.
    # The backs are left as id's: W's sill (STONE2) and NW's alcove behind (SUPPORT3) carry no marking, nor does SE's.
    for i in SE_JAMBS:
        p.set_side(i, texturemiddle="DOORBLU2", scalex_mid=round(16 / math.hypot(16, 16), 6))
    # each opens from behind too, with its key (W's and NW's other faces had nothing: id's are D1 doors worked from the
    # hub); id's switch in the pit's passage that opened SE for good does it as the key door does
    back = {43: (39, LOCK_RED), 84: (83, LOCK_YELLOW), 34: (23, LOCK_BLUE)}
    for door, (behind, lock) in back.items():
        i = next(i for i, l in enumerate(p.lines) if l is not None and "sideback" in l
                 and {p.side_sector(i, 0), p.side_sector(i, 1)} == {door, behind})
        tag = p.sectors[door].get("id") or p.tag(7000 + door)
        p.sectors[door]["id"] = tag
        p.set_line(i, "Door_LockedRaise", tag, 16, 150, lock, repeat=True)
        p.lines[i]["playeruseback"] = True
    p.set_line(PIT_SWITCH, "Door_LockedRaise", p.sectors[34]["id"], 16, 150, LOCK_BLUE, repeat=True)
    for name, (line, gid, *_rest) in HUB.items():
        p.gate(line, gid, far_id(RED))
    # SE: the doorway's near end in the pit's south wall, frame 107 in the corridor's west wall
    line, at = PIT_WAY
    m1, m2, out = p.cut(line, at, 150 + WAY, 250 + WAY, width=128, height=128, arch="frame", stub=STUB_W, fit=True)
    mid = ((m1[0] + m2[0]) / 2 - out[0] * 24, (m1[1] + m2[1]) / 2 - out[1] * 24)
    p.add_thing(ajarmap.DOOR_T, mid[0], mid[1], arg0=250 + WAY, arg2=150 + WAY, arg3=1)
    line, at = PIT_FRAME
    p.cut(line, at, F_PIT, HUB["E"][1], width=128, height=128, stub=STUB_W, fit=True)
    line, at = K_YELLOW
    p.cut(line, at, far_id(YELLOW), HUB["E"][1], far_colour=YELLOW, width=128, height=128, stub=STUB_W, fit=True)
    for kind, x, y, ang, least in E_TENANTS:      # the tenants behind E
        monster(p, kind, x, y, ang, least)
    kind, x, y, ang = H_CAGE_VILE                 # the lion's cage: the arch-vile, every skill, and the BFG behind it
    monster(p, kind, x, y, ang, 1)
    p.add_thing(*H_CAGE_BFG)
    return p


# --- A: Underhalls ------------------------------------------------------------------------------------------------
# Gone: the rooms beyond the red key's way in id's map (the exit's, 17 to 21), the east rooms (31 to 37, 60 to 62), the
# west water and its rooms (44 to 52, 55, 59, 92, 93, 95, 96). Kept: the start, the entry hall, the inner building, the
# water ring, the hall of the two trap closets, the yard, the red card's niche. J1 leaves through the entry hall's
# north-east wall (lines 31, 33, 32: x 1312..1472 at y 1888 of MAP02's own), behind Ajar's red door.
A_GONE = {17, 18, 19, 20, 21, 31, 32, 33, 34, 35, 36, 37, 60, 61, 62, 44, 45, 46, 47, 48, 49, 50, 51, 52, 55, 59,
          92, 93, 95, 96}
A_J1 = (31, 33, 32)                # the entry hall's north-east wall, west to east
A_FRAME = (153, 16)                # frame 101: the entry hall's north-west wall, x 656..784 (MAP02's own), by the start
# GREEN's far side: the closet's own north wall cannot take one 128 wide (the water ring's wall is 32 behind it), so the
# closet's east wall (line 282, x 1608, y 904..984 of MAP02's own) is a seam into a bay of Ajar's, x 1608..1736, y
# 904..1048, and GREEN's far side is in the bay's east wall (y 912..1040, facing west; its recess and stub in the void
# east of the bay): whoever comes through stands east of the imps, behind their backs (they face south).
# (2026-12-16, PLAN.md "MAP26: the ceiling behind GREEN": it was in the bay's north wall until then, and Underhalls'
# sector north of the closet (the level's sector 86: own x 448..1600, y 992..1888, its ceiling at 72) reaches round
# behind that wall, its slanted south-east side 8 from the stub. GZDoom's GLES renderer, his, clips nothing behind a
# line portal by a plane, so that sector's ceiling, 64 lower, was drawn through the open door over the bay's (Vadim:
# "see ceiling behind the green door"). Behind the east wall nothing reaches over the far side's line:
# tools/portalcheck.py.)
A_BAY = (282, (1608, 984), (1608, 904))
A_GREEN = ((1736, 1040), (1736, 912))
A_CLOSET = 68                      # the closet (its ceiling raised from 72 to 136, as in the eight doors lab)
# The known secret by a door (the second version, point 4): Underhalls' blue armour room (79, the secret, six shotgun
# guys on skill 3). Its own door (81, from the crates' top 80 in the red card's building) is a slit now, 64..96 (the
# floors are 40: at a player's eye, 32 high, passed by nobody), its specials (id's 114, tag 2, both faces) off. id's
# other ways (85, a ledge 88 over the yard; the teleporter 94 to the start: out only) were kept until the fourth
# version, which shuts them (its point 6: they were the one way out of a place shut off behind the player, and The
# Crusher could be shut for good with the yellow card in it): the ledge's edge over the yard (line 304) is a window
# nobody passes (blocking), the teleporter's pad plain floor (79's flats) and its line (423) does nothing. The room is
# left by VIOLET's far side alone, as K is by its door. In
# 79 no wall is 128 long (the room is 80 wide): its south wall (line 429, x 1000..1080 at y 296) is a seam into a bay
# of Ajar's (x 972..1100, y 168..296), VIOLET's far side (205) in the bay's south wall. 79's ceiling raised from 120
# to 168 (the far side is 128 high).
A_ARMOUR, A_SLIT = 79, 81
A_SLIT_Z = (64, 96)
A_SLIT_LINES = ((268, "BIGBRIK1"), (293, "METAL2"))      # the slit's faces (80's side, 79's): their lower walls
A_ARMOUR_SEAM = (429, (1080, 296), (1000, 296))
A_VIOLET = ((1100, 168), (972, 168))                     # the bay's south wall, east to west (the bay north of it)
A_BAY_V = ((972, 168), (972, 296), (1000, 296), (1080, 296), (1100, 296), (1100, 168))
A_LEDGE_EDGE = 304                 # the ledge 85's edge over the yard 73: a window (the fourth version, point 6)
A_PAD, A_PAD_LINE = 94, 423        # the teleporter's pad and its line (WR Teleport, tag 13): plain floor, no special


def underhalls(wadf, xl):
    p = Piece(wadf, xl, "MAP02", A_N, *A_D)
    p.set_sector(A_CLOSET, heightceiling=136)
    p.set_sector(A_ARMOUR, heightceiling=168)
    p.set_sector(A_SLIT, heightfloor=A_SLIT_Z[0], heightceiling=A_SLIT_Z[1])
    for i, tex in A_SLIT_LINES:
        p.set_line(i, None)
        p.set_side(i, texturebottom=tex)
    p.trim(sectors=[i for i in range(len(p.sectors)) if i not in A_GONE])
    p.lines[A_LEDGE_EDGE]["blocking"] = True       # the armour room's other ways out shut (the fourth version, point 6)
    p.notes.append(f"line {A_LEDGE_EDGE} (the ledge's edge over the yard): blocking")
    p.set_line(A_PAD_LINE, None)
    p.set_sector(A_PAD, texturefloor="CRATOP2", textureceiling="FLAT5_5")
    for i in A_J1:
        l = p.lines[i]
        p.seam(i, p.verts[l["v1"]], p.verts[l["v2"]])
        # Ajar's red door is right behind: its face is this line's upper part
        p.set_line(i, "Door_LockedRaise", TAG_J1DOOR, 16, 150, LOCK_RED, repeat=True)
        p.set_side(i, texturetop="DOORRED2", texturebottom="DOORRED2", offsetx=0)
        l.pop("dontpegtop", None)
    line, at = A_FRAME
    p.cut(line, at, F_A, HUB["E"][1], width=128, stub=STUB_W, fit=True)
    line, a, b = A_BAY
    p.seam(line, (a[0] + p.dx, a[1] + p.dy), (b[0] + p.dx, b[1] + p.dy))
    p.add_thing(82, 1696, 944)                     # the closet's super shotgun, in the bay (MAP02's own coordinates)
    line, a, b = A_ARMOUR_SEAM
    p.seam(line, (a[0] + p.dx, a[1] + p.dy), (b[0] + p.dx, b[1] + p.dy))
    return p


# --- C: The Crusher -----------------------------------------------------------------------------------------------
# Kept: the hall (103), the river (101, 56 below it: nukage), the pen (102, the hall's floor, across the river), the
# stairs up to the crusher's box (108 to 114) and the box (115, tag 13), the switch's niche (117) and what id had by
# it (118, 123), the river's way out (124, 125: a teleporter to the stairs' top). The switch (line 587) starts the
# crusher and raises the river to the hall's floor (map26.zs): the pen is open. Its stop line (303) is off; used again
# the switch stops the crusher (map26.zs). The box's floor is let down 128 to the hall's (C_BOX_FLOOR): id's box stands
# 128 over the hall, open to it on its south and west sides, and Doom's chase walks at the player's way (straight; a
# horde under that edge stays there: map26.zs MODE=1, measured 2026-12-01), so what follows the player to RED's far
# side never came into the box. Level with the hall, the box is walked into from the hall on two sides; its stairs
# (108 to 114) end 112 over it.
C_BOX, C_BOX_FLOOR = 115, -512
C_BLOCK_SIDE = "BRONZE3"         # the crusher's block's side, as id's lines 301 to 303 show it to the hall
C_KEEP = (101, 102, 103, 108, 109, 110, 111, 112, 113, 114, 115, 117, 118, 123, 124, 125)
C_RIVER, C_PEN = 101, 102
C_RIVER_TAG = 90                   # (MAP06 has no tag 90: 20090 in the level)
C_RED = (299, 96)                  # RED's far side: the box's north wall, x -224..-96 (MAP06's own)
C_FRAMES = ((F_C1, 582, 64), (F_C2, 233, 256))     # the hall's east wall (y 1024..896) and north wall (x 256..384)
C_SWITCH = 587
C_YELLOW = (-784, 304)             # the yellow card: the pen's back (its south-west corner), MAP06's own
# The Crusher's own secret, the nook at the river's end (124, with id's teleporter 125 up to the stairs' top): VIOLET
# leans there (the second version, point 4). As id made it, the nook is 80 high and 8 over the river: walked into from
# the river while the river is down, and not at all once it is up (32 under the nook's ceiling). So it is shut until
# the switch (its ceiling on its floor, tag 91: 20091) and the switch's first use raises its ceiling 160, to 112 over the
# raised river (map26.zs): reached once the switch has raised the river, across where the horde stood.
C_NOOK, C_NOOK_TAG = 124, 91
C_VIOLET = (592, 312)              # VIOLET, in the nook (MAP06's own), clear of the teleporter (125: y 192..256)
# The Crusher's numbers (point 5): the hall's far end, south-east of the box, round the switch's niche: six more of the
# horde from skill 3, and on 4 to 5 as many again as bring C to 1.3 of skill 3's, asleep, their backs to the box
C_FAR_END = (60, 460, 470, 1060)   # the box to search for places (MAP06's own); the hall alone (103)
C_BOX_MID = (-160, 1056)


def crusher(wadf, xl):
    p = Piece(wadf, xl, "MAP06", C_N, *C_D)
    p.set_sector(C_RIVER, id=p.tag(C_RIVER_TAG))
    p.set_line(303, None)
    p.set_sector(C_BOX, heightfloor=C_BOX_FLOOR)
    nook = p.sectors[C_NOOK]
    p.set_sector(C_NOOK, id=p.tag(C_NOOK_TAG), heightceiling=nook["heightfloor"])
    p.lines[C_SWITCH]["repeatspecial"] = True
    p.lines[C_SWITCH]["user_crushswitch"] = 1
    p.trim(sectors=C_KEEP)
    for i, t in enumerate(p.things):              # id's monsters but the four demons of the hall and pen; id's keys
        if t is not None and ((t["type"] in classic.MONSTER_TYPES and not 87 <= i <= 90) or t["type"] in KEYS):
            p.remove_thing(i)
    line, at = C_RED
    m1, m2, _ = p.cut(line, at, far_id(RED), HUB["E"][1], far_colour=RED, width=128, height=128, stub=STUB_W, fit=True)
    # The crusher's side at RED's far side (2026-12-03: Vadim, "I kind of don't see it's side"). The cut's mouth is a
    # two-sided line between the box and the recess (128 high); once the crusher's block is lower than the recess's
    # ceiling, its face over the mouth is that line's upper part on the recess's side, which had no texture: through RED
    # the block was not seen coming down. It gets the face the hall sees (id's lines 301 to 303, BRONZE3), drawn up from
    # the block's bottom so that it comes down with it (not pegged to the top: the wall over the mouth on the box's side,
    # SUPPORT3, is then laid from the recess's ceiling up, 256 under the box's, as the wall beside it is from the ceiling)
    k = next(i for i, o in enumerate(p.lines) if o is not None and "sideback" in o
             and {tuple(p.verts[o["v1"]]), tuple(p.verts[o["v2"]])} == {tuple(m1), tuple(m2)})
    p.lines[k].pop("dontpegtop", None)
    p.sides[p.lines[k]["sideback"]]["texturetop"] = C_BLOCK_SIDE
    p.notes.append(f"line {k} (RED's far side's mouth in the crusher's box): back upper {C_BLOCK_SIDE}, not pegged to the top")
    for fid, line, at in C_FRAMES:
        p.cut(line, at, fid, HUB["E"][1], width=128, height=128, stub=STUB_W, fit=True)
    p.add_thing(6, *C_YELLOW)
    # the horde, in the pen: (kind, how many from skill 1, from 3, from 4)
    # (on 4-5 only 4 more than on 3: the pen and the river hold 69 bodies whose boxes do not touch, and a body that
    # starts in another cannot move; the design's 1.3 of skill 3 would want 87)
    horde = [(69, 9, 6, 1), (3002, 15, 10, 1), (58, 15, 10, 0), (66, 0, 0, 2)]
    # the pen and the river both: what stands in the river cannot climb out of it either (56 up to the pen or the hall)
    # (62 apart in a row, the rows 61: two demons' boxes, 60 wide, never touch)
    spots = grid(p, C_PEN, (-802, 287, 496, 1072), 62, avoid=[C_YELLOW], margin=31, hexagonal=True, rows=61)
    spots += grid(p, C_RIVER, (-802, 287, 496, 1072), 62, margin=31, hexagonal=True, rows=61)
    place(p, horde, spots, angle=45)
    # the hall's far end: (kind, from skill 1, from 3, from 4)
    far = [(69, 0, 2, 4), (3002, 0, 2, 5), (58, 0, 2, 5), (66, 0, 0, 2)]
    spots = grid(p, 103, C_FAR_END, 64, avoid=[(512 - 64, 800), (448, 960), (320, 1024)], margin=32)
    spots = [q for q in spots if not (-40 <= q[0] <= 240 and 860 <= q[1] <= 1060)]      # (the stairs' foot)
    place(p, far, spots, angle=None, away=C_BOX_MID)
    return p


# --- D: Dead Simple -----------------------------------------------------------------------------------------------
# Whole, but its middle: the stair (1, tag 667), its top (2) and the exit switch's block (3) are cut away, and the hole
# (x -736..-480, y -288..-32 of MAP07's own) is Ajar's block: from the courtyard's side, the stair (its first step tag
# 667, raised by id's 667 as id's was), at its top BLUE, leaning (the fifth version; a TEAL leaf in the fourth); frame 104 in its north face, toward the mancubi; the
# second doorway's far end (252, from The Citadel's courtyard since the fourth version) in its east face. Frames 105 and 106 in the yard's north and
# south walls (seen once 666 opens it).
D_TRIM = (1, 2, 3)
D_STAIR = (180, 16, 144)           # the hole's south wall, split: its middle (x -720..-592) is the stair's mouth
D_DOORWAY = (181, 16)              # the hole's east wall, y -272..-144: the second doorway's far end (252), clear of
                                   # frame 104's stub
D_FRAMES = ((F_DN, 182, 64), (F_DYN, 61, 1024), (F_DYS, 44, 1024))
STUB_W = 80                        # every recess's stub (ajarmap.recess, stub): a 128 wide door lets an arachnotron through
D_H = 120                          # the arena is 120 high (8..128): its frames are
D_SKY = 200                        # the block's own sectors: sky, higher than the courtyard's (the frame at the top)


def arena(wadf, xl):
    p = Piece(wadf, xl, "MAP07", D_N, *D_D, keep=(666, 667))
    p.trim(sectors=[i for i in range(len(p.sectors)) if i not in D_TRIM])
    line, a1, a2 = D_STAIR
    mid = p.split(line, a1, a2)[1]
    l = p.lines[mid]
    p.seam(mid, p.verts[l["v1"]], p.verts[l["v2"]])
    line, at = D_DOORWAY
    p.cut(line, at, 250 + WAY2, 150 + WAY2, width=128, height=D_H, arch="far", stub=STUB_W, fit=True)
    for fid, line, at in D_FRAMES:
        p.cut(line, at, fid, HUB["E"][1], width=128, height=D_H, stub=STUB_W, fit=True)
    # company for id's twelve (skill 3): nothing that 666 (mancubi) or 667 (arachnotrons) counts
    ring = [(3001, 10, 4, 3)]
    yard = [(3001, 6, 4, 3), (71, 0, 0, 3)]
    court = [(3005, 5, 3, 2)]
    place(p, ring, grid(p, 10, (-1400, -960, 120, 512), 96), angle=0)
    place(p, yard, grid(p, 4, (-1700, -1200, 430, 750), 160, avoid=[(-608, 640), (-608, -1088)]), angle=0)
    place(p, court, grid(p, 0, (-1120, -740, -100, 300), 128, avoid=[(-608, -160)], keep_off=220), angle=0)
    return p


# --- O: Circle of Death (the fourth version, point 1: whole) ----------------------------------------------------------
# Nothing of MAP11 is cut (the third version kept the circle alone): id's lines work as id's (the switch in 58 that
# raises the strip 48 to the island, tag 4: 50004; the line on the island that opens the booth to the high ledge; the
# switch in the high room that lowers the shaft's blocks; both teleporters), id's red and blue doors open to MAP26's own
# cards (their locks are "any red key", "any blue key"), id's three secrets (29, 107, 116) count.
# - The island's bridge rises by id's switch (line 462) or when everything on the island is dead, whichever comes first
#   and only once (map26.zs: the island's tag 46, 50046 in the level, for its tenants).
# - Keys, and things for more than one player, are taken out: id's red key (on the island) and blue card. The backpack,
#   the blur sphere and the soulsphere (taken out of the third version as not reached) are back where id has them, and
#   id's two cell packs on the high ledge; the island's prize (a blue armour) stays.
# - id's three arachnotrons are changed (Dead Simple's 667 counts every arachnotron of the level): the two of the east
#   yard (things 141, 142) to hell knights, the one in the exit room's corridor (215) to a baron.
# - The first doorway's far end (251) in the east court's north wall (line 151, x 1728..1856 at y 1600: sector 95): the
#   player comes out east of the ring and walks west through the porch.
# - Frame 108 in room 36's west wall (behind id's blue door), as in the third version; the doorway there went.
# - The third doorway's near end (153, 64 wide, as id's switch) where id's exit switch is: line 827, the exit room's
#   east wall (x 2392, y 2624..2560); its far end (253) in The Citadel's start.
O_RING, O_LIFT, O_INNER, O_ISLAND, O_STRIP, O_LEDGE, O_NORTH, O_SOUTH, O_PORCH, O_DOOR, O_ROOM = \
    1, 50, 45, 46, 48, 47, 0, 38, 93, 37, 36
O_ISLAND_TAG = 46                  # (MAP11 has no tag 46: 50046 in the level) the island, for map26.zs's tenants
O_STRIP_TAG = 4                    # id's: 50004, the bridge
O_BRIDGE_SWITCH = 462              # id's switch in 58 (S1 Plat_RaiseAndStayTx0, tag 4)
O_SECRETS = (29, 107, 116)
O_COURT_WAY = (151, 0)             # the first doorway's far end (251): the east court's north wall, 128 long
O_ROOM_FRAME = (437, 96)           # frame 108: room 36's west wall, y 960..1088
O_EXIT_WAY = (827, 0)              # the third doorway's near end (153): id's exit switch, 64 wide
O_EXIT_WALL = (830, 831)           # the exit room's north wall is three lines of 64 in a row (y 2688); frame 112
                                   # takes the east two as one, x 2240..2368. Further west its leaf stood across the third
                                   # doorway (153), and a USE at the leaf met the doorway
O_YARD_FRAME = (318, 96)           # frame 113: the north wall of the yard (67) one stair up from the east court, y 1728, x 1968..2096
O_CHANGED = {141: 69, 142: 69, 215: 3003}  # id's arachnotrons: two hell knights, a baron
O_PRIZE = (2019, 480, 1376)        # a blue armour, on the island
# Ajar's tenants (the third version's: about 21 more on skill 3): (kind, from skill 1, from 3, from 4)
O_CACOS = [(3005, 2, 2, 2)]        # over the nukage: 2 / 4 / 6
O_KNIGHTS = [(69, 0, 3, 1)]        # on the ring's west half, before the blue door: 0 / 3 / 4
O_ISLANDERS = [(66, 448, 1376, 1), (66, 512, 1376, 3), (64, 480, 1312, 4)]     # revenants 1 / 2 / 2, an arch-vile on 4-5


def circle(wadf, xl):
    p = Piece(wadf, xl, "MAP11", O_N, *O_D)
    p.set_sector(O_ISLAND, id=p.tag(O_ISLAND_TAG))
    for i, t in enumerate(p.things):
        if t is not None and (t["type"] in KEYS or not t["single"]):
            p.remove_thing(i)
    for i, kind in O_CHANGED.items():
        assert p.things[i]["type"] == 68, (i, p.things[i])
        p.things[i]["type"] = kind
        p.notes.append(f"thing {i}: an arachnotron made type {kind}")
    p.add_thing(O_PRIZE[0], O_PRIZE[1], O_PRIZE[2])
    # the first doorway's far end in the east court
    line, at = O_COURT_WAY
    p.cut(line, at, 250 + WAY, 150 + WAY, width=128, height=128, arch="far", stub=STUB_W, fit=True)
    line, at = O_ROOM_FRAME
    p.cut(line, at, F_O, HUB["E"][1], width=128, height=128, stub=STUB_W, fit=True)
    # the third doorway's near end where id's exit switch was (a door without a leaf, fixed in its frame), as high as
    # the room (128): no wall over it
    line, at = O_EXIT_WAY
    m1, m2, out = p.cut(line, at, 150 + WAY3, 250 + WAY3, width=64, height=128, arch="frame", stub=STUB_W, fit=True)
    mid = ((m1[0] + m2[0]) / 2 - out[0] * 24, (m1[1] + m2[1]) / 2 - out[1] * 24)
    p.add_thing(ajarmap.DOOR_T, mid[0] - p.dx, mid[1] - p.dy, arg0=250 + WAY3, arg2=150 + WAY3, arg3=1)
    # frame 112 in the exit room's north wall: two of its lines joined to one (no wall moves)
    i1, i2 = O_EXIT_WALL
    l1, l2 = p.lines[i1], p.lines[i2]
    assert l1["v2"] == l2["v1"] and "sideback" not in l1 and "sideback" not in l2
    l1["v2"] = l2["v2"]
    p.lines[i2] = None
    gone = l2["sidefront"]
    del p.sides[gone]                              # (GZDoom refuses a map with a side no line uses)
    for l in p.lines:
        for k in ("sidefront", "sideback"):
            if l is not None and l.get(k, -1) > gone:
                l[k] -= 1
    p.cut(i1, 0, F_OX, HUB["E"][1], width=128, height=128, stub=STUB_W, fit=True)
    line, at = O_YARD_FRAME
    p.cut(line, at, F_OY, HUB["E"][1], width=128, height=128, stub=STUB_W, fit=True)
    # Ajar's tenants: cacodemons over the three nukages, hell knights on the ring's west half, and on the island
    spots = grid(p, O_INNER, (40, 870, 920, 1760), 128, avoid=[(480, 1312)], margin=40)
    spots = [q for q in spots if not (360 <= q[0] <= 600 and 1190 <= q[1] <= 1800)]    # (off the island and the strip)
    spots += grid(p, O_NORTH, (-480, 1960, 1440, 2460), 192, margin=40)
    spots += grid(p, O_SOUTH, (-320, 360, 1440, 620), 192, margin=40)
    place(p, O_CACOS, spots, angle=None, away=(480, 1312))
    spots = grid(p, O_RING, (-190, 1000, 100, 1700), 64, margin=32)
    place(p, O_KNIGHTS, spots, angle=0)
    for kind, x, y, least in O_ISLANDERS:
        monster(p, kind, x + p.dx, y + p.dy, 0, least)
    return p


# --- T: The Citadel (the fourth version, point 2) ---------------------------------------------------------------------
# Whole, with id's monsters (thinned by id's own skill flags only), its lifts, teleporters, crushers, secrets and weapons,
# under MAP26's sky (a joined level has one), but:
# - id's exit building (sectors 10 to 18: the walk round it, the antechamber, the three bars, the court with the exit
#   pit) is cut away; the hole inside its thick wall (x -64..512, y 2176..2688 of MAP19's own; the wall 64 thick with
#   void in it) holds Ajar's block (own(): the forecourt, seamed to id's steps 9 along line 1196, the bars, the night
#   room).
# - id's three skulls (things 370 blue, 404 red, 405 yellow) are out of the level (the fifth version; the bars they opened
#   stay shut). id's arachnotrons (226 on skill 3, 433 on 4-5) are hell knights. Things for more than one player
#   are out (the cyberdemon 436 among them).
# - The third doorway's far end (253, 64 wide) in the alcove behind id's start (sector 180: line 2, its back wall,
#   x 496..432 at y -2256), its ceiling raised from 72 to 136 (8 + 128: the doorway is as high as the exit room is):
#   the player steps out where id's level begins.
# - The second doorway's near end (152, 128 wide) in the courtyard's west wall (line 404, x -368: at 128 along it),
#   its far end (252) in Dead Simple's block, as built.
T_GONE = (10, 11, 12, 13, 14, 15, 16, 17, 18)
T_SEAM = (1196, (-64, 2176), (512, 2176))   # id's steps (9) to the walk (10): the forecourt's south edge
T_STEP = "STEP6"                   # the step's face (16, from 9 up to the forecourt), as id's
T_ALCOVE, T_ALCOVE_CEIL = 180, 136
T_ALCOVE_WAY = (2, 0)              # the alcove's back wall, 64 long
T_COURT_WAY = (404, 128)           # the courtyard's (39) west wall
T_COURT_FRAME = ((-368, 432), (-368, 720), 64)      # frame 110: the same wall north of that doorway, y 496..624
T_SKULLS = (370, 404, 405)
T_SPIDERS = (226, 433)
# Ajar's block in the hole (MAP19's own coordinates; own() adds T_D)
T_HOLE = (-64, 2176, 512, 2688)
T_NIGHT = (0, 2384)                # the night room's south-west corner: 320 by 256; its west
                                   # recess to x -96 and frame 109's to y 2736 lie in the thick wall's void
T_BARS = ((ajarmap.BLUE, 200, 208), (ajarmap.RED, 216, 232), (ajarmap.YELLOW, 240, 248))
                                   # id's bars, as id's stand: (colour, x from, to); shut for good
T_BAR_GAP = (192, 256)             # the opening they stand in (x), 8 deep: y 2376..2384, the night room's south wall
T_LOOK = dict(wall="STONE2", ftex="RROCK16", ctex="RROCK04", light=144)   # id's walk's (10) flats, the wall's face


def citadel(wadf, xl):
    p = Piece(wadf, xl, "MAP19", T_N, *T_D)
    p.set_sector(T_ALCOVE, heightceiling=T_ALCOVE_CEIL)
    p.trim(sectors=[i for i in range(len(p.sectors)) if i not in T_GONE])
    for i, t in enumerate(p.things):
        if t is not None and (t["type"] in KEYS or not t["single"]):
            p.remove_thing(i)
    for i in T_SKULLS:
        assert p.things[i] is None, i              # (taken out with the keys)
    for i in T_SPIDERS:
        assert p.things[i]["type"] == 68, (i, p.things[i])
        p.things[i]["type"] = 69
        p.notes.append(f"thing {i}: an arachnotron made a hell knight")
    line, a, b = T_SEAM
    p.seam(line, (a[0] + p.dx, a[1] + p.dy), (b[0] + p.dx, b[1] + p.dy))
    p.set_side(line, texturebottom=T_STEP)
    line, at = T_ALCOVE_WAY
    p.cut(line, at, 250 + WAY3, 150 + WAY3, width=64, height=128, arch="far", stub=STUB_W, fit=True)
    line, at = T_COURT_WAY
    m1, m2, out = p.cut(line, at, 150 + WAY2, 250 + WAY2, width=128, height=128, arch="frame", stub=STUB_W, fit=True)
    mid = ((m1[0] + m2[0]) / 2 - out[0] * 24, (m1[1] + m2[1]) / 2 - out[1] * 24)
    p.add_thing(ajarmap.DOOR_T, mid[0] - p.dx, mid[1] - p.dy, arg0=250 + WAY2, arg2=150 + WAY2, arg3=1)
    a, b, at = T_COURT_FRAME                       # frame 110 in what the doorway left of the wall
    a, b = (a[0] + p.dx, a[1] + p.dy), (b[0] + p.dx, b[1] + p.dy)
    line, = [i for i, l in enumerate(p.lines) if l is not None and "sideback" not in l
             and tuple(p.verts[l["v1"]]) == a and tuple(p.verts[l["v2"]]) == b]
    p.cut(line, at, F_TC, HUB["E"][1], width=128, height=128, stub=STUB_W, fit=True)
    return p


# --- helpers --------------------------------------------------------------------------------------------------------
def monster(p, kind, x, y, angle, least, **more):
    """A monster in piece p at (x, y) of the level, there from skill `least` (1: all, 3: from Resident, 4: the two
    hardest) up."""
    i = p.add_thing(kind, x - p.dx, y - p.dy, angle, **more)
    for n in range(1, least):
        p.things[i][f"skill{n}"] = False
    return i


def grid(p, sector, box, step, avoid=(), keep_off=0, margin=40, hexagonal=False, rows=None):
    """Spots of piece p (in its map's own coordinates) on a grid in `box` (x1, y1, x2, y2) that lie in `sector` with
    `margin` all round, not within 96 of `avoid` nor of a monster of the piece, and (keep_off) not within that much
    of the box's middle.
    `hexagonal`: rows step * 0.87 apart (or `rows`), every second one shifted by half a step."""
    x1, y1, x2, y2 = box
    out = []
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    y = y1
    row = 0
    while y <= y2:
        x = x1 + (step / 2 if hexagonal and row % 2 else 0)
        row += 1
        while x <= x2:
            ok = all(p.sector_at((x + p.dx + dx, y + p.dy + dy)) == sector
                     for dx, dy in ((0, 0), (margin, 0), (-margin, 0), (0, margin), (0, -margin),
                                    (margin, margin), (-margin, -margin), (margin, -margin), (-margin, margin)))
            ok = ok and all(math.hypot(x - a, y - b) > 96 for a, b in avoid)
            # clear of the piece's monsters there already (id's, and those placed before: Doom's boxes, 96 apart)
            ok = ok and all(max(abs(x + p.dx - t["x"]), abs(y + p.dy - t["y"])) > 96
                            for t in p.things if t is not None and t["type"] in classic.MONSTER_TYPES)
            ok = ok and (not keep_off or math.hypot(x - cx, y - cy) > keep_off)
            if ok:
                out.append((x, y))
            x += step
        y += (rows or math.ceil(step * 0.87)) if hexagonal else step
    return out


def place(p, kinds, spots, angle=0, away=None):
    """kinds: (type, from skill 1, from 3, from 4): spread over the spots in turn (the spots of the map's own). `away`
    (with angle None): each faces away from that point (the map's own)."""
    todo = []
    for kind, a, b, c in kinds:
        todo += [(kind, 1)] * a + [(kind, 3)] * b + [(kind, 4)] * c
    # mixed: one of each kind in turn
    by = {}
    for k in todo:
        by.setdefault(k[0], []).append(k)
    mixed = []
    while any(by.values()):
        for k in list(by):
            if by[k]:
                mixed.append(by[k].pop(0))
    if len(mixed) > len(spots):
        raise ValueError(f"{p.name}: {len(mixed)} monsters, {len(spots)} spots")
    step = len(spots) / len(mixed)
    for n, (kind, least) in enumerate(mixed):
        x, y = spots[int(n * step)]
        a = angle if angle is not None else round(math.degrees(math.atan2(y - away[1], x - away[0]))) % 360
        monster(p, kind, x + p.dx, y + p.dy, a, least)


# --- Ajar's own map ----------------------------------------------------------------------------------------------
PLAIN = dict(wall="STARTAN3", ftex="FLOOR4_8", ctex="CEIL3_5", light=176)
DOOR_TEX = dict(wall="DOORTRAK", ftex="FLAT20", ctex="FLAT20")
WAVE_ROOM = (2880, 860)            # the waves' waiting room's south-west corner (the void south of the pit)
# the waves (the second version, point 3): (kind, from skill). The first, when the yellow card is taken: 10 / 16 / 21,
# imps and demons, on skill 3 two hell knights, on 4 to 5 two more and two cacodemons; the second, when the blue card
# is taken: 4 / 6 / 8, two barons and the rest knights
WAVE1 = [(3001, 1)] * 6 + [(3002, 1)] * 4 + [(69, 3)] * 2 + [(3001, 3)] * 2 + [(3002, 3)] * 2 \
    + [(69, 4)] * 2 + [(3005, 4)] * 2 + [(3001, 4)]
WAVE2 = [(3003, 1)] * 2 + [(69, 1)] * 2 + [(69, 3)] * 2 + [(69, 4)] * 2


def own():
    m = Map()
    # J1: Ajar's red door behind the entry hall's north-east wall, its corridor (up 24 in three steps), a room, the
    # corridor on to the hub's S door (the step behind it, MAP08's line 67). (The second version: the room is narrower,
    # x 1888..2064, so that frame 107's recess in the SE corridor's west wall, x 2080..2176, has void behind it; YELLOW's
    # far side's stub, east of K, ends at x 1888.)
    ax = A_D[0]
    y0 = 1888 + A_D[1]                                  # 1488
    xs = [1312 + ax, 1344 + ax, 1408 + ax, 1472 + ax]   # 1936, 1968, 2032, 2096
    m.sector([(xs[0], y0), (xs[1], y0), (xs[2], y0), (xs[3], y0), (xs[3], y0 + 16), (xs[0], y0 + 16)],
             floor=-24, ceil=-24, id=TAG_J1DOOR, light=160, **DOOR_TEX, d_look="j1_door")
    m.line((xs[0], y0 + 16), (xs[3], y0 + 16), special=13, args=(TAG_J1DOOR, 16, 150, LOCK_RED), playeruse=True,
           playeruseback=True, repeatspecial=True, upper="DOORRED2")
    m.sector([(xs[0], y0 + 16), (xs[3], y0 + 16), (xs[3], 1632), (xs[0], 1632)], floor=-24, ceil=104, **PLAIN,
             d_look="j1_corridor")
    m.sector([(xs[0], 1632), (xs[3], 1632), (xs[3], 1648), (xs[0], 1648)], floor=-16, ceil=104, **PLAIN, side="STEP4",
             d_look="j1_step")
    m.sector([(xs[0], 1648), (xs[3], 1648), (xs[3], 1664), (xs[0], 1664)], floor=-8, ceil=104, **PLAIN, side="STEP4",
             d_look="j1_step")
    m.sector([(xs[0], 1664), (2064, 1664), (xs[3], 1664), (xs[3], 1728), (2064, 1728), (xs[0], 1728)], floor=0, ceil=104,
             **PLAIN, d_look="j1_landing")
    m.sector([(1888, 1728), (xs[0], 1728), (2064, 1728), (2064, 2112), (1952, 2112), (1888, 2112)], floor=0, ceil=192,
             **PLAIN, d_look="j1_room")
    m.sector([(1952, 2112), (2064, 2112), (2080, 2112), (2080, 2344), (1952, 2344)], floor=0, ceil=136, **PLAIN,
             d_look="j1_s")
    j1 = [(3004, 1920, 1792, 90, 1), (9, 2032, 1792, 90, 1), (3001, 1920, 2048, 270, 1), (3001, 2032, 2048, 270, 3),
          (9, 1976, 1920, 270, 3), (3001, 1976, 2064, 270, 4), (9, 2032, 1968, 270, 1), (3004, 1920, 1920, 0, 1)]
    for kind, x, y, ang, least in j1:
        m.thing(x, y, kind, angle=ang, skill=least, d_place="J1")

    # A's closet's bay (A_BAY) with GREEN's far side, as high as the closet (raised to 136), with A's music
    ax, ay = A_D
    m.sector([(1608 + ax, 904 + ay), (1608 + ax, 984 + ay), (1608 + ax, 1048 + ay), (1736 + ax, 1048 + ay),
              (1736 + ax, 904 + ay)], floor=8, ceil=136, wall="STONE4", ftex="FLAT5_4", ctex="FLAT5_4", light=144,
             raw=dict(user_music=classic.MUSIC["MAP02"], user_piece=A_N), d_look="bay_green")
    (g1, g2) = A_GREEN
    ajarmap.recess(m, (g1[0] + ax, g1[1] + ay), (g2[0] + ax, g2[1] + ay), (1, 0), 8, far_id(GREEN), HUB["E"][1],
                   far_colour=GREEN, height=128, stub=STUB_W, fit=True)
    # A's blue armour room's bay (A_BAY_V) with VIOLET's far side, as high as the room (raised to 168), with A's music;
    # not the secret itself (79 is): the secret is counted a step further, in the room
    m.sector([(x + ax, y + ay) for x, y in A_BAY_V], floor=40, ceil=168, wall="BIGBRIK1", ftex="CRATOP2", ctex="FLAT5_5",
             light=128, raw=dict(user_music=classic.MUSIC["MAP02"], user_piece=A_N), d_look="bay_violet")
    (v1, v2) = A_VIOLET
    ajarmap.recess(m, (v1[0] + ax, v1[1] + ay), (v2[0] + ax, v2[1] + ay), (0, -1), 40, far_id(VIOLET), HUB["E"][1],
                   far_colour=VIOLET, height=128, stub=STUB_W, fit=True)

    # the hub's alcoves behind N, SW and W: an own sector behind each, at the hub's floor, 136 high (the alcoves' ceiling)
    hall = dict(wall="STARTAN3", ftex="FLAT14", ctex="CEIL4_3", light=144)
    m.sector([(1920, 2880), (2112, 2880), (2112, 2976), (1920, 2976)], ceil=136, **hall, d_look="n")       # N
    m.sector([(1856, 2336), (1768, 2424), (1696, 2352), (1784, 2264)], ceil=136, **hall, d_look="sw")     # SW
    m.sector([(1760, 2528), (1760, 2656), (1632, 2656), (1632, 2528)], ceil=136, **hall, d_look="w")      # W
    ajarmap.door(m, RED, 2016, 2928, angle=270)
    ajarmap.door(m, YELLOW, 1680, 2592, angle=0)
    # behind SW: armour (NE's supplies are id's now: the launcher's hall). Ajar's own ammunition is gone (the second
    # version, point 6): id's alone stand over x2 on skill 3 (the budget, below)
    m.thing(1800, 2366, 2019, d_place="H")

    # D: the block in the hole. The stair's first step (tag 667: id's 667 raises it by its lower texture, 16, as it
    # raised id's), its top (40, the height of id's), where BLUE leans (level()); its north wall plain
    # (the third doorway's near end stood in it in the third version; frame 104's recess, from the hole's north face,
    # ends 8 short of it)
    dx, dy = D_D
    s1 = [(-720 + dx, -288 + dy), (-592 + dx, -288 + dy), (-592 + dx, -256 + dy), (-720 + dx, -256 + dy)]
    m.sector(s1, floor=8, ceil=D_SKY, id=667, wall="BRICK4", side="STEP1", ftex="RROCK19", ctex="F_SKY1", light=192,
             d_look="d_step")
    # a USE from the first step does not reach over the top's edge until 667 has raised the step (map26.zs, WorldTick):
    # it reached BLUE, 72 on and 32 up, before the last fight (found by the test, 2026-12-22)
    m.line((-720 + dx, -256 + dy), (-592 + dx, -256 + dy), blockuse=True)
    m.sector([(-720 + dx, -256 + dy), (-592 + dx, -256 + dy), (-592 + dx, -176 + dy), (-720 + dx, -176 + dy)],
             floor=40, ceil=D_SKY, wall="BRICK4", side="STEP1", ftex="RROCK20", ctex="F_SKY1", light=192,
             d_look="d_top")

    way_out(m)

    # the waves' waiting room, shut: map26.zs moves the first wave into the hub when the yellow card is taken, the
    # second when the blue card is
    wx, wy = WAVE_ROOM
    m.sector([(wx, wy), (wx + 576, wy), (wx + 576, wy + 448), (wx, wy + 448)], ceil=128, light=96,
             **{k: v for k, v in PLAIN.items() if k != "light"})
    for n, (kind, least) in enumerate(WAVE1):
        m.thing(wx + 48 + 64 * (n % 8), wy + 48 + 64 * (n // 8), kind, skill=least, id=TID_WAVE + n, d_place="H1")
    for n, (kind, least) in enumerate(WAVE2):
        m.thing(wx + 48 + 64 * (n % 8), wy + 304 + 64 * (n // 8), kind, skill=least, id=TID_WAVE2 + n, d_place="H2")

    # the look (tools/look26.py, AJAR_LOOK26; PLAN.md "Look: MAP26, Ajar's own rooms"): the places' textures, flats and
    # lights by the sectors' d_look notes; over J1's room's two openings (to the landing, to the corridor on to S) the
    # room's wall, laid on from the wall above. Unset or 0: nothing (the plain level, byte for byte)
    import look26
    look26.dress(m, room="j1_room", openings=[((xs[0], 1728), (2064, 1728)), ((1952, 2112), (2064, 2112))])
    return m


def way_out(m):
    """The way out (the fifth version), in The Citadel's exit building (T_HOLE, MAP19's own + T_D): from the south, the
    forecourt on id's steps (the seam T_SEAM) with frame 111 in its north wall, id's three bars in an opening 64 wide in
    the same wall, and the usual night room (ajarmap.way_home) north of them, seen through the bars: BLUE's far side in
    its west end, the brass frame in its east end, plain brass, taking any door (only BLUE hung there makes the way out,
    as in every night room), and in the north wall frame 109, plain and empty. The bars are id's, shut for good: a USE at
    them, from either side, with any card or door in hand, says so (map26.zs, Map26.Bars; the lines are marked by
    Thing_Activate on TID_BARS, which is nobody's)."""
    tx, ty = T_D
    x1, y1, x2, y2 = T_HOLE
    nx, ny = T_NIGHT
    g1, g2 = T_BAR_GAP
    yb = ny - 8                                           # the bars' line: the forecourt's north wall
    m.sector([(x1 + tx, y1 + ty), (x2 + tx, y1 + ty), (x2 + tx, yb + ty), (x1 + tx, yb + ty)], floor=0, ceil=128,
             **T_LOOK, raw=dict(user_music=classic.MUSIC["MAP19"], user_piece=T_N))
    # the opening, 8 deep: id's bars and the gaps of 8 between them
    edges = sorted({g1, g2} | {v for _, a, b in T_BARS for v in (a, b)})
    bars = {a: (colour, b) for colour, a, b in T_BARS}
    for a, b in zip(edges, edges[1:]):
        poly = [(a + tx, yb + ty), (b + tx, yb + ty), (b + tx, ny + ty), (a + tx, ny + ty)]
        if a in bars:
            colour = bars[a][0]
            tex = {ajarmap.BLUE: "DOORBLU", ajarmap.RED: "DOORRED", ajarmap.YELLOW: "DOORYEL"}[colour]
            m.sector(poly, floor=0, ceil=0, wall=tex, ftex="RROCK02", ctex="FLAT20", light=144, id=TAG_BARS[colour],
                     raw=dict(user_music=classic.MUSIC["MAP19"], user_piece=T_N))
        else:
            m.sector(poly, floor=0, ceil=128, **T_LOOK, raw=dict(user_music=classic.MUSIC["MAP19"], user_piece=T_N))
        # both faces, the bars' and the gaps' between them (a USE goes through a gap)
        for p, q in ((poly[0], poly[1]), (poly[2], poly[3])):
            m.line(p, q, special=130, args=(TID_BARS,), playeruse=True, playeruseback=True, repeatspecial=True)
    # the night room
    first = len(m.things)
    ajarmap.way_home(m, nx + tx, ny + ty, BLUE, width=128, height=128, stub=STUB_W, fit=True)
    # the candelabrum in the north-east corner goes: it would stand in frame 109's doorway
    gone = [k for k in range(first, len(m.things)) if m.things[k]["type"] == 35
            and (m.things[k]["x"], m.things[k]["y"]) == (nx + tx + 288, ny + ty + 208)]
    assert len(gone) == 1
    del m.things[gone[0]]
    # frame 109 in the north wall's east half, 128 wide (x 176..304), its recess in the thick wall's void
    ajarmap.recess(m, (nx + 176 + tx, ny + 256 + ty), (nx + 304 + tx, ny + 256 + ty), (0, 1), 0, F_NR, HUB["E"][1],
                   height=128, stub=STUB_W, fit=True)
    # frame 111 in the forecourt's north wall, east of the bars (x 360..488): its stub 48 deep, not 80, to end 8
    # short of the brass frame's recess (x 320..416 from y 2448 up)
    ajarmap.recess(m, (360 + tx, yb + ty), (488 + tx, yb + ty), (0, 1), 0, F_TF, HUB["E"][1], height=128, stub=48, fit=True)
    # the room's supplies in the east half, before the bars
    for t, x, y in ((2013, nx + 208, ny + 40), (2012, nx + 240, ny + 40)):
        m.thing(x + tx, y + ty, t, d_place="NR")


def level(wadf, xl):
    pieces = [hub(wadf, xl), crusher(wadf, xl), underhalls(wadf, xl), arena(wadf, xl), circle(wadf, xl),
              citadel(wadf, xl)]
    m = own()
    pieces += entry26.build(wadf, xl, m, pieces)
    # GREEN leans in A's entry hall, by frame 101 (MAP02's own (880, 1816))
    ajarmap.door(m, GREEN, 880 + A_D[0], 1816 + A_D[1], angle=90)
    # VIOLET leans in The Crusher's nook (shut until the switch)
    ajarmap.door(m, VIOLET, C_VIOLET[0] + C_D[0], C_VIOLET[1] + C_D[1], angle=180)
    # BLUE leans at the top of D's stair (the last fight's prize); both TEAL leaves are loose, in the hub's NW
    ajarmap.door(m, BLUE, -656 + D_D[0], -200 + D_D[1], angle=270)
    ajarmap.pair(m, TEAL, *NW_LEAVES)
    m.places = [t.pop("d_place", None) for t in m.things]     # (counts(): where each of the own map's things is)
    classic.music_by_place(pieces, m)
    check_void(pieces, m)
    barrels(pieces, m)
    return pieces, m


def check_void(pieces, m):
    """Ajar's own sectors lie in the pieces' void (each one's middle and corners pulled 4 in)."""
    for k, poly in enumerate(m.polys):
        cx = sum(v[0] for v in poly) / len(poly)
        cy = sum(v[1] for v in poly) / len(poly)
        pts = [(cx, cy)] + [(v[0] + (cx - v[0]) * 4 / max(1, math.hypot(cx - v[0], cy - v[1])),
                             v[1] + (cy - v[1]) * 4 / max(1, math.hypot(cx - v[0], cy - v[1]))) for v in poly]
        for p in pieces:
            for q in pts:
                s = p.sector_at(q)
                if s is not None:
                    raise ValueError(f"MAP26: own sector {k} at {q} lies in {p.name}'s sector {s}")


# --- barrels where a shot through a door reaches them (PLAN.md, "MAP26: barrels where a shot through a door reaches
# them (built 2026-12-10)": the rule as built, and every opening measured) ---------------------------------------------
# No blast goes through a door: a barrel serves only the room it stands in. A cluster (2 or 3 of Doom's barrels) stands
# in front of an "opening" (one end of a door's portal: a colour door's far side, a frame, an end of a fixed doorway),
# where a level shot fired through the door at the other end comes out. barrels() checks every rule on the level as
# built and refuses the build when a cluster breaks one (a monster or a wall moved later):
#   1 in the opening's room and its fire cone: 192 to 512 in front, no further to the side than 32 + a quarter of that;
#   2 the first barrel (the one shot) reached by a level shot of a player 200 in front of the other end's middle: on
#     the line from his image (200 behind the opening's middle) to it, from where that line comes out of the opening,
#     no wall, no floor over 16 up, no ceiling under 64, no solid thing's box (monsters of the skills the cluster
#     stands on, 4 clear of it; an item does not stop a shot), no other barrel of its own;
#   3 its floor at the opening's floor or up to 16 above (a level shot flies about 36 over the shooter's floor);
#   4 the cluster stands on exactly the skills on which three or more weak monsters (150 hp or less) stand within 112 of
#     one of its barrels; its barrels a chain, 40 to 72 apart (they set each other off);
#   5 out of the way: 8 clear of every thing's box, 64 from any other thing, 24 from a wall or a line with a special, in
#     no passage under 160 wide, on no sector with a tag something refers to, no damaging floor, no teleporter's pad, and
#     every way 64 wide past it still there (cells a body 64 wide stands in, joined, before and after);
#   6 only in Doom's pieces (not in Ajar's own rooms, not in Dead Simple, not in K), 256 or more from the start;
#   and in The Crusher (where the horde is led and crushed): none within 192 of the crusher's box or of RED's far side,
#   and every way 160 wide there still 160 wide.
# Each cluster: the opening's line id, its barrels (the level's coordinates; the first is the one shot), the lowest
# skill it stands on (it stands on that one and every harder one).
BARRELS = [
    (151, ((3072, 1840), (3128, 1880), (3096, 1928)), 1),     # the pit's doorway end: imps all round
    # (none elsewhere: every other opening, the hub's gates included, was measured and takes none; PLAN.md's table)
]
BARREL_T, BARREL_R = 2035, 10
SHOT_CLEAR = 4                                      # rule 2: the shot passes that far clear of a box (a test's shot that
                                                    # passed 1 off an imp's box hit the imp: GZDoom's sums, not ours)
WEAK = {3004, 9, 65, 84, 3001, 3002, 58}           # 150 hp or less
BOX_R = {3004: 20, 9: 20, 3001: 20, 65: 20, 84: 20, 3002: 30, 58: 30, 69: 24, 3003: 24, 66: 20, 3006: 16, 3005: 31,
         67: 48, 68: 64, 71: 31, 16: 40, 64: 20, 7: 128, 72: 16, 2035: 10}
SOLID_DECOR = {25, 26, 27, 28, 29, 30, 31, 32, 33, 35, 36, 37, 41, 42, 43, 44, 45, 46, 47, 48, 54, 55, 56, 57, 70, 72,
               85, 86, 2028, 2035}
NOT_THINGS = {ajarmap.FRAME_T, ajarmap.DOOR_T, classic.NOTE_T, 1}   # no box (frames, doors, notes); the start
TELEPORTS = {70, 71, 215}
ZS_TAGS = {20013, 20090, 20091, 10027, 667, 666, 50046, 50004, 10013, 50013, 50015, 6004, 6005, 6006, 6001, 10022,
           10011, 30001, 10001}             # sector tags map26.zs names (and Dead Simple's two: A_BossDeath's)
CRUSHER_TAG = 20013


def _dist(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = dx * dx + dy * dy
    t = 0 if n == 0 else max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / n))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


def _crosses(p, q, a, b):
    def cr(o, u, v):
        return (u[0] - o[0]) * (v[1] - o[1]) - (u[1] - o[1]) * (v[0] - o[0])
    return (cr(a, b, p) > 0) != (cr(a, b, q) > 0) and (cr(p, q, a) > 0) != (cr(p, q, b) > 0)


def _ray(p, d, lines, far=400):
    q = (p[0] + d[0] * far, p[1] + d[1] * far)
    best = far
    for a, b, *_r in lines:
        den = (q[0] - p[0]) * (b[1] - a[1]) - (q[1] - p[1]) * (b[0] - a[0])
        if abs(den) < 1e-9:
            continue
        t = ((a[0] - p[0]) * (b[1] - a[1]) - (a[1] - p[1]) * (b[0] - a[0])) / den
        s = ((a[0] - p[0]) * (q[1] - p[1]) - (a[1] - p[1]) * (q[0] - p[0])) / den
        if 0 <= t <= 1 and 0 <= s <= 1:
            best = min(best, t * far)
    return best


class Level:
    """The joined level's records (classic.records), for the barrels' rules."""
    def __init__(self, pieces, m):
        verts, lines, sides, self.sectors, self.things = classic.records(pieces, m)
        self.n_piece = sum(1 for p in pieces for s in p.sectors if s is not None)
        self.lines = []
        for ld in lines:
            fs = sides[ld["sidefront"]]["sector"]
            bs = sides[ld["sideback"]]["sector"] if "sideback" in ld else None
            self.lines.append((tuple(verts[ld["v1"]]), tuple(verts[ld["v2"]]), fs, bs, ld))
        self.band = {}
        for i, (a, b, *_r) in enumerate(self.lines):
            for k in range(int(min(a[1], b[1]) // 64), int(max(a[1], b[1]) // 64) + 1):
                self.band.setdefault(k, []).append(i)
        self.referred = set(ZS_TAGS)          # sector tags something refers to
        for l in self.lines:
            if l[4].get("special"):
                self.referred |= {l[4].get(f"arg{k}") for k in range(5)}
        for t in self.things:
            self.referred |= {t.get(f"arg{k}") for k in range(5)}
        self.referred -= {None, 0}
        self.start = next((t["x"], t["y"]) for t in self.things if t["type"] == 1)

    def sector_at(self, p):
        best, hit = None, None
        for i in self.band.get(int(p[1] // 64), ()):
            a, b = self.lines[i][0], self.lines[i][1]
            if (a[1] > p[1]) == (b[1] > p[1]):
                continue
            x = a[0] + (p[1] - a[1]) * (b[0] - a[0]) / (b[1] - a[1])
            if x >= p[0] and (best is None or x < best):
                best, hit = x, i
        if hit is None:
            return None
        a, b, fs, bs, _ = self.lines[hit]
        return fs if (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) < 0 else bs

    def wall_like(self, l):
        """A wall to a walker: one-sided, blocking, a step over 24, or under 56 between floor and ceiling."""
        a, b, fs, bs, ld = l
        if bs is None or ld.get("blocking"):
            return True
        f, k = self.sectors[fs], self.sectors[bs]
        if abs(f["heightfloor"] - k["heightfloor"]) > 24:
            return True
        return min(f["heightceiling"], k["heightceiling"]) - max(f["heightfloor"], k["heightfloor"]) < 56

    def opening(self, lid):
        got = [l for l in self.lines if l[4].get("id") == lid and l[4].get("special") == 156]
        assert len(got) == 1, f"MAP26 barrels: {len(got)} portal lines with id {lid}"
        a, b = got[0][0], got[0][1]
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
        n = (u[1], -u[0])                       # the side the portal line faces: the room (eight.zs, Inward)
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        floor = self.sectors[self.sector_at((mid[0] + n[0] * 8, mid[1] + n[1] * 8))]["heightfloor"]
        return mid, n, u, L, floor


def _skills_of(t):
    return {k for k in range(1, 6) if t.get(f"skill{k}")}


def barrels(pieces, m, clusters=BARRELS):
    """The clusters, checked by the rule (above) on the level as built, put at the end of Ajar's own map's things (no
    other thing's index moves) on the skills they stand on. m.barrel_lines: what the build prints."""
    lv = Level(pieces, m)
    m.barrel_lines = []
    assert len(clusters) <= 5 and sum(len(c[1]) for c in clusters) <= 14, "MAP26 barrels: at most 5 clusters, 14 barrels"
    crusher = {i for i, sd in enumerate(lv.sectors) if sd.get("id") == CRUSHER_TAG}
    c_lines = [l for l in lv.lines if l[2] in crusher or l[3] in crusher or l[4].get("id") == far_id(RED)]
    for lid, spots, least in clusters:
        mid, n, u, width, of = lv.opening(lid)
        say = f"MAP26 barrels at {lid}"
        near = [l for l in lv.lines if _dist(mid, l[0], l[1]) < 1100]
        walls = [l for l in near if lv.wall_like(l)]
        special = [l for l in near if l[4].get("special") and not (l[4].get("id") == lid and l[4]["special"] == 156)]
        things = [t for t in lv.things if math.hypot(t["x"] - mid[0], t["y"] - mid[1]) < 1100]
        on = tuple(range(least, 6))
        pieces_of = set()
        for k, p in enumerate(spots):
            rx, ry = p[0] - mid[0], p[1] - mid[1]
            f, s = rx * n[0] + ry * n[1], rx * u[0] + ry * u[1]
            what = f"{say}: barrel {k + 1} at {p} ({f:.0f} in front, {s:.0f} along)"
            # 1
            assert 192 <= f <= 512 and abs(s) <= 32 + f / 4, f"{what}: out of the fire cone (rule 1)"
            ends = [(mid[0] + u[0] * (width / 2 - 8) * j, mid[1] + u[1] * (width / 2 - 8) * j) for j in (-1, -0.5, 0, 0.5, 1)]
            assert any(not any(_crosses(q, p, l[0], l[1]) for l in walls) for q in ends), f"{what}: not in the opening's room (rule 1)"
            sec = lv.sector_at(p)
            assert sec is not None, f"{what}: in the void"
            sd = lv.sectors[sec]
            # 6
            assert sec < lv.n_piece and sd.get("user_piece") in (H_N, C_N, A_N, O_N, T_N), f"{what}: not in Doom's pieces (rule 6)"
            assert place_of(pieces, m, p[0], p[1], sd["user_piece"]) != "K", f"{what}: in K (rule 6)"
            assert math.hypot(p[0] - lv.start[0], p[1] - lv.start[1]) >= 256, f"{what}: by the start (rule 6)"
            pieces_of.add(sd["user_piece"])
            # 3
            assert 0 <= sd["heightfloor"] - of <= 16, f"{what}: its floor {sd['heightfloor']}, the opening's {of} (rule 3)"
            # 5
            assert sd.get("id") not in lv.referred and not sd.get("special", 0) & ~1024, \
                f"{what}: a tagged or damaging sector (rule 5)"
            for l in special:
                if l[4]["special"] in TELEPORTS and sec in (l[2], l[3]):
                    vs = [v for x in lv.lines if sec in (x[2], x[3]) for v in (x[0], x[1])]
                    assert max(v[0] for v in vs) - min(v[0] for v in vs) > 160 or \
                        max(v[1] for v in vs) - min(v[1] for v in vs) > 160, f"{what}: on a teleporter's pad (rule 5)"
            assert all(_dist(p, l[0], l[1]) >= 24 for l in walls), f"{what}: within 24 of a wall (rule 5)"
            assert all(_dist(p, l[0], l[1]) >= 24 for l in special), f"{what}: within 24 of a line with a special (rule 5)"
            for t in things:
                if t["type"] in NOT_THINGS or not _skills_of(t):
                    continue
                r = BOX_R.get(t["type"])
                if r is not None:
                    assert max(abs(t["x"] - p[0]), abs(t["y"] - p[1])) >= BARREL_R + r + 8, \
                        f"{what}: in the box of {NAMES.get(t['type'], t['type'])} at ({t['x']:.0f}, {t['y']:.0f}) (rule 5)"
                else:
                    assert math.hypot(t["x"] - p[0], t["y"] - p[1]) >= 64 + BARREL_R, \
                        f"{what}: within 64 of thing {t['type']} at ({t['x']:.0f}, {t['y']:.0f}) (rule 5)"
            for q in spots[:k]:
                assert math.hypot(q[0] - p[0], q[1] - p[1]) >= 40, f"{what}: under 40 from another barrel (rule 4)"
            lw = [l for l in walls if _dist(p, l[0], l[1]) < 400]
            chord = min(_ray(p, (math.cos(a), math.sin(a)), lw) + _ray(p, (-math.cos(a), -math.sin(a)), lw)
                        for a in (math.radians(d) for d in range(0, 180, 15)))
            assert chord >= 160, f"{what}: in a passage {chord:.0f} wide (rule 5)"
            if sd["user_piece"] == C_N:
                assert all(_dist(p, l[0], l[1]) >= 192 for l in c_lines), \
                    f"{what}: within 192 of the crusher's box or RED's far side"
        # 4: a chain, 40 to 72 apart
        linked = {0}
        while True:
            more = {j for j in range(len(spots)) if j not in linked and any(
                math.hypot(spots[j][0] - spots[i][0], spots[j][1] - spots[i][1]) <= 72 for i in linked)}
            if not more:
                break
            linked |= more
        assert 2 <= len(spots) <= 3 and len(linked) == len(spots), f"{say}: not a chain of 2 or 3 within 72 (rule 4)"
        # 4: the skills it stands on
        weak = {k: sum(1 for t in things if t["type"] in WEAK and t.get(f"skill{k}")
                       and any(math.hypot(t["x"] - p[0], t["y"] - p[1]) <= 112 for p in spots)) for k in range(1, 6)}
        want = tuple(k for k in range(1, 6) if weak[k] >= 3)
        assert want == on, f"{say}: weak monsters within 112 by skill {weak}: it stands on {want}, not {on} (rule 4)"
        # 2: the first barrel reached by the shot of a player 200 in front of the other end's middle: it comes out of the
        # opening where the line from his image (200 behind this one's middle) to the barrel crosses it
        p = spots[0]
        f = (p[0] - mid[0]) * n[0] + (p[1] - mid[1]) * n[1]
        v = (mid[0] - n[0] * 200, mid[1] - n[1] * 200)
        out_at = (v[0] + (p[0] - v[0]) * 200 / (200 + f), v[1] + (p[1] - v[1]) * 200 / (200 + f))
        for a, b, fs, bs, ld in near:
            if (ld.get("id") == lid and ld.get("special") == 156) or not _crosses(out_at, p, a, b):
                continue
            assert bs is not None, f"{say}: a wall between the opening and the first barrel (rule 2)"
            for sx in (fs, bs):
                assert lv.sectors[sx]["heightfloor"] <= of + 16 and lv.sectors[sx]["heightceiling"] >= of + 64, \
                    f"{say}: a step or a low ceiling between the opening and the first barrel (rule 2)"
        L = math.hypot(p[0] - out_at[0], p[1] - out_at[1])
        for t in things:
            if t["type"] in NOT_THINGS or not (_skills_of(t) & set(on)) or not (t["type"] in BOX_R or t["type"] in SOLID_DECOR):
                continue
            r = BOX_R.get(t["type"], 32 if t["type"] == 54 else 16)
            r += SHOT_CLEAR
            if _dist((t["x"], t["y"]), out_at, p) > r * 1.5:
                continue
            for k in range(int(L / 4) + 1):
                q = (out_at[0] + (p[0] - out_at[0]) * k * 4 / L, out_at[1] + (p[1] - out_at[1]) * k * 4 / L)
                assert not (max(abs(q[0] - t["x"]), abs(q[1] - t["y"])) < r and math.hypot(q[0] - p[0], q[1] - p[1]) > 1), \
                    f"{say}: {NAMES.get(t['type'], t['type'])} at ({t['x']:.0f}, {t['y']:.0f}) across the shot (rule 2)"
        for q in spots[1:]:                     # nor another barrel of its own (the shot would set that one off first)
            assert _dist(q, out_at, p) >= BARREL_R + 2, f"{say}: its barrel at {q} across the shot at the first (rule 2)"
        # 5: the ways past it (64 wide), and in The Crusher the horde's (160)
        for clear in ((32, 80) if C_N in pieces_of else (32,)):
            cut = _ways_cut(lv, walls, spots, clear, (mid[0] + n[0] * 40, mid[1] + n[1] * 40))
            assert not cut, f"{say}: {cut} (rule 5)"
        for p in spots:
            m.thing(p[0], p[1], BARREL_T, skill=least)
            m.places.append(place_of(pieces, m, p[0], p[1], next(iter(pieces_of))))
        m.barrel_lines.append(
            f"    MAP26 barrels at {lid}: {len(spots)} at {', '.join(f'({x}, {y})' for x, y in spots)} (the first is the "
            f"one shot), on skills {least} to 5; weak monsters within 112, skill 1 / 3 / 4: {weak[1]} / {weak[3]} / {weak[4]}")


def _ways_cut(lv, walls, spots, clear, point, pad=320, cell=8):
    """Whether the cluster cuts a way `2 clear` wide: the cells of a box round it where a body stands `clear` from
    every wall, joined 4-ways, before and after the barrels stand (each `clear` + 10 from them); cells on the box's edge
    (and `point`, before the opening) joined before must still be joined after. Returns why, or None."""
    x0, y0 = min(p[0] for p in spots) - pad, min(p[1] for p in spots) - pad
    nx = int((max(p[0] for p in spots) + pad - x0) / cell) + 1
    ny = int((max(p[1] for p in spots) + pad - y0) / cell) + 1
    c = (x0 + nx * cell / 2, y0 + ny * cell / 2)
    lw = [l for l in walls if _dist(c, l[0], l[1]) < pad * 2 + 200]
    base = [[lv.sector_at((x0 + i * cell, y0 + j * cell)) is not None
             and all(_dist((x0 + i * cell, y0 + j * cell), l[0], l[1]) >= clear for l in lw)
             for j in range(ny)] for i in range(nx)]
    after = [[base[i][j] and all(math.hypot(x0 + i * cell - p[0], y0 + j * cell - p[1]) >= BARREL_R + clear for p in spots)
              for j in range(ny)] for i in range(nx)]

    def parts(free):
        lab = [[-1] * ny for _ in range(nx)]
        k = 0
        for i in range(nx):
            for j in range(ny):
                if free[i][j] and lab[i][j] < 0:
                    todo = [(i, j)]
                    lab[i][j] = k
                    while todo:
                        a, b = todo.pop()
                        for x, y in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                            if 0 <= x < nx and 0 <= y < ny and free[x][y] and lab[x][y] < 0:
                                lab[x][y] = k
                                todo.append((x, y))
                    k += 1
        return lab
    la, lb = parts(base), parts(after)
    edge = [(i, j) for i in range(nx) for j in (0, ny - 1)] + [(i, j) for i in (0, nx - 1) for j in range(ny)]
    i, j = round((point[0] - x0) / cell), round((point[1] - y0) / cell)
    if 0 <= i < nx and 0 <= j < ny:
        edge.append((i, j))
    joined = {}
    for i, j in edge:
        if after[i][j]:
            joined.setdefault(la[i][j], set()).add(lb[i][j])
    split = [v for v in joined.values() if len(v) > 1]
    return f"a way {2 * clear} wide cut in {len(split[0])}" if split else None


# --- what the build prints ------------------------------------------------------------------------------------------
PLACE_OF_PIECE = {H_N: "H", C_N: "C", A_N: "A", D_N: "D", O_N: "O", T_N: "T",
                  entry26.E_N: "A"}      # (Entryway's hall: on foot into A, no door and no key between)


def place_of(pieces, m, x, y, piece=None, d_place=None):
    if d_place:
        return d_place
    if piece == H_N:
        if x < 1900 and y < 2300:
            return "K"
        if x < 1860 and y > 2740:
            return "NW"
        if (x > 2150 and y > 2740) or (x > 2600 and y > 2400):
            return "NE"
        if x > 2150 and y < 2300:
            return "SE"
        return "H"
    return PLACE_OF_PIECE.get(piece, "?")


def counts(pieces, m):
    """Monsters by place and skill (1-2, 3, 4-5), as the build prints them."""
    table = {}
    def add(where, kind, skills):
        for band, sk in (("1-2", "skill1"), ("3", "skill3"), ("4-5", "skill4")):
            if skills.get(sk):
                table.setdefault(where, {}).setdefault(band, {}).setdefault(NAMES[kind], 0)
                table[where][band][NAMES[kind]] += 1
    for p in pieces:
        for t in p.things:
            if t is not None and t["type"] in NAMES:
                add(place_of(pieces, m, t["x"], t["y"], p.number), t["type"], t)
    for t, least, where in zip(m.things, m._skills(), m.places):
        if t["type"] in NAMES:
            sk = {f"skill{n}": True for n in range(least, 6)}
            add(where or "?", t["type"], sk)
    out = []
    tot = {"1-2": 0, "3": 0, "4-5": 0}
    for where in ("A", "J1", "H", "H1", "H2", "NE", "NW", "SE", "O", "T", "C", "K", "D"):
        row = table.get(where, {})
        n = {b: sum(row.get(b, {}).values()) for b in tot}
        for b in tot:
            tot[b] += n[b]
        kinds = ", ".join(f"{k} {v}" for k, v in sorted(row.get("3", {}).items(), key=lambda kv: -kv[1]))
        label = {"H": "H (E's tenants)", "H1": "H, the first wave", "H2": "H, the second wave", "SE": "SE (the corridor, the pit)",
                 "O": "O (the Circle of Death)", "T": "T (The Citadel)"}.get(where, where)
        out.append(f"    MAP26 {label}: {n['1-2']} / {n['3']} / {n['4-5']} monsters (skill 1-2 / 3 / 4-5); skill 3: {kinds}")
    out.append(f"    MAP26 in all: {tot['1-2']} / {tot['3']} / {tot['4-5']} "
               f"({tot['1-2'] / tot['3']:.2f} and {tot['4-5'] / tot['3']:.2f} of skill 3)")
    return out + budget(pieces, m) + getattr(m, "barrel_lines", []) + [m.start_line]


# --- the budget (the second version, point 6) ----------------------------------------------------------------------
# budget.py's reckon over the pieces' things and the own map's, by place. The horde (C's monsters: the crusher is for
# them) and the cyberdemon (the doors are for it) are not paid for in ammunition. id's own items stand at x2.46 on
# skill 3 by themselves (x4.1 on skill 1): Ajar's own ammunition of the first version (J1's box of bullets, the
# chaingun and bullets behind SW, the cells and rockets in BLUE's room) is taken out; its health and armour stay.
UNPAID = ("C", "K")
BUDGET_PLACES = ("A", "J1", "H", "H1", "H2", "NE", "NW", "SE", "NR", "O", "T", "C", "K", "D")


def budget(pieces, m):
    import budget as bud
    things, skills, places = [], [], []
    for p in pieces:
        for t in p.things:
            if t is None:
                continue
            least = next((n for n in range(1, 6) if t.get(f"skill{n}")), 9)
            things.append(dict(t, args=[t.get(f"arg{k}", 0) for k in range(5)]))
            skills.append(least)
            places.append(place_of(pieces, m, t["x"], t["y"], p.number))
    for t, least, where in zip(m.things, m._skills(), m.places):
        things.append(t)
        skills.append(least)
        places.append(where or "?")
    out = []
    for level in (3, 1, 4):
        paid = [t for t, w in zip(things, places) if not (w in UNPAID and t["type"] in bud.HP)]
        psk = [s for t, s, w in zip(things, skills, places) if not (w in UNPAID and t["type"] in bud.HP)]
        r = bud.reckon(paid, psk, level)
        am = r["ammo"]
        row = []
        for where in BUDGET_PLACES:
            sel = [(t, s) for t, s, w in zip(things, skills, places) if w == where]
            q = bud.reckon([t for t, _ in sel], [s for _, s in sel], level)
            row.append(f"{where} hp {q['hp']} dmg {q['dmg']}")
        out.append(f"    MAP26 budget skill {level} (C's horde and the cyberdemon unpaid): hp {r['hp']}, ammunition {r['dmg']} "
                   f"(x{r['dmg'] / max(1, r['hp']):.2f}: shells {am['sh']}, bullets {am['bu']}, rockets {am['ro']}, cells {am['ce']}); "
                   f"health {r['heal']}, armour {r['armor']}; weapons and packs "
                   + ", ".join(f"{w} {r['weapons'].count(w)}" for w in sorted(set(r["weapons"]))))
        if level == 3:
            out.append("    MAP26 budget skill 3 by place: " + "; ".join(row))
    return out
