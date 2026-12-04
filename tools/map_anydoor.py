"""MAP26 "Any Door Will Do": the fourth version (PLAN.md, "MAP26 "Any Door Will Do": the first version, as decided",
"... the first playable version", "... the second version, as decided", "... the second version (built ...)", "... the
third version, as decided", "... the third version (built ...)", "... the fourth version, as decided" and "... the
fourth version, as built"). Six of Doom II's maps, read from the player's own doom2.wad at build
time (tools/classic.py: nothing of id's in the repository, only indices, offsets and checksums), and Ajar's own map
between them. In build/ajar-classic.pk3 only; src/zscript/map26.zs is the level's code, tools/puzzle26.py its model.

The places (piece numbers, offsets; coordinates below are the level's unless said "MAP0n's own"):
  H, K  Tricks and Traps (MAP08), piece 1, as it is (0, 0): the room of eight doors (the hub), the cyberdemon's room, and
        behind three of the hub's doors what id had there: NE the rocket launcher's hall and its demons, NW the room
        of the imps on the ledges (BLUE leans in the red skull's niche), SE the corridor and the pit of imps.
  C     The Crusher (MAP06), piece 2, at C_D: the crusher's box, the stairs, the hall, the river and the pen.
  A     Underhalls (MAP02), piece 3, at A_D: from the start to the red card's trap; the level starts at id's start.
  D     Dead Simple (MAP07), piece 4, at D_D, tags 666 and 667 kept: the whole arena, its middle (the stair and the exit
        switch's block) replaced by Ajar's block: the stair that 667 raises (the first TEAL leaf leans at its top: the
        fourth version), frame 104 in its north face and the second doorway's far end in its east face.
  O     Circle of Death (MAP11), piece 5, at O_D: whole (the fourth version; the circle only in the third), id's lines as
        id's: the first doorway's far end in the east court's north wall, frame 108 in room 36 (behind id's blue door),
        the third doorway's near end where id's exit switch is.
  T     The Citadel (MAP19), piece 6, at T_D (the fourth version): whole, with id's monsters, but id's exit building
        (sectors 10 to 18) and its three skulls: the third doorway's far end in the alcove behind id's start, the second
        doorway's near end in the courtyard's west wall; in the exit building's hole Ajar's block (below).
  Ajar's own map: J1 (A's red door to the hub's S door), the hub's alcoves behind N, SW and W (each gate 96 or more
  deep), the bay of A's closet (GREEN's far side), the bay of A's blue armour room (VIOLET's far side), the waves'
  waiting room, and in The Citadel's exit building the way out: a forecourt on id's steps, id's three bars (skull
  locks), the night room (ajarmap.way_home: BLUE's far side behind a pane of glass in its mouth, the brass frame, which
  takes any door, and in the north wall frame 109 with the second TEAL leaf rusted in it).

Ids: frames 101 (A), 102 and 103 (C), 104 to 106 (D), 107 (the pit's rim), 108 (the Circle's room 36), 109 (the night
room's north wall: the rusted TEAL leaf), 190 the brass frame (any door; BLUE's makes the way out, mouths 590); far
sides 201 to 205 (RED C's box, BLUE the night room, GREEN A's closet, YELLOW K, VIOLET A's blue armour room); gates
4001 to 4008 (the hub's doors); the doorways 151 (the pit's south wall) / 251 (the Circle's east court), 152 (The
Citadel's courtyard) / 252 (D's block), 153 (the Circle's exit room, 64 wide) / 253 (The Citadel's start, 64 wide).
Sector tags of the own map: TAG_* below (6000 on); pieces' tags are classic's (10000 n + id's)."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import ajarmap
import classic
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
BRASS = ajarmap.HOME               # 190
WAY = 1                            # the first doorway: 151 in the pit's south wall, 251 in the Circle's east court
WAY2 = 2                           # the second: 152 in The Citadel's courtyard, 252 in D's block
WAY3 = 3                           # the third (64 wide): 153 in the Circle's exit room, 253 in The Citadel's start
TAG_J1DOOR = 6001                  # J1's red door (Door_LockedRaise, lock 129: any red key)
TAG_BARS = {ajarmap.BLUE: 6004, ajarmap.RED: 6005, ajarmap.YELLOW: 6006}   # id's three bars before the night room
TID_WAVE, TID_WAVE2 = 2601, 2641  # the hub's waves, waiting (map26.zs moves them into the hub when the yellow card, the
                                   # blue card is taken)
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
#   imps on skill 3, lowered by id's line 596 in the niche's mouth) and the niche 93 (BLUE leans where id has the red
#   skull: its ceiling raised from 64 to 112 for the door; map26.zs lowers the ledges too when BLUE is taken).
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
H_NICHE = 93                       # the red skull's niche: BLUE leans there
NICHE_BLUE = (1120, 3232)          # (id's red skull at (1120, 3216), 16 further in)
# the walls trim() leaves behind the alcoves, as (line, its first vertex, its second): each a seam into an own sector
SEAMS_H = {"N": (123, (1920, 2880), (2112, 2880)), "S": (67, (2080, 2344), (1952, 2344)),
           "SW": (101, (1856, 2336), (1768, 2424)), "W": (58, (1760, 2528), (1760, 2656))}
PIT_WAY = (351, 192)               # the doorway's near end: the pit's south wall, x 3104..2976 (y 1664)
PIT_FRAME = (84, 128)              # frame 107: the corridor's west wall (x 2176), y 1856..1984
PIT_SWITCH = 355                   # id's switch in the passage 26 (SR Door_Open tag 4: the SE door, for good)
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
# 904..1048, and GREEN's far side is in the bay's north wall: whoever comes through stands 100 north-east of the imps,
# behind their backs (they face south)
A_BAY = (282, (1608, 984), (1608, 904))
A_GREEN = ((1608, 1048), (1736, 1048))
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
    p = Piece(wadf, xl, "MAP02", A_N, *A_D, start=True)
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
# 667, raised by id's 667 as id's was), at its top the first TEAL leaf, leaning (the fourth version; the third doorway's
# near end stood there in the third, the brass frame until then); frame 104 in its north face, toward the mancubi; the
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
# - id's three skulls (things 370 blue, 404 red, 405 yellow) are out of their places: they lie in the night room, before
#   the brass frame. id's arachnotrons (226 on skill 3, 433 on 4-5) are hell knights. Things for more than one player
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
T_SKULLS = (370, 404, 405)
T_SPIDERS = (226, 433)
# Ajar's block in the hole (MAP19's own coordinates; own() adds T_D)
T_HOLE = (-64, 2176, 512, 2688)
T_NIGHT = (0, 2384)                # the night room's south-west corner: 320 by 256, the pane in its west mouth; its west
                                   # recess to x -96 and the rusted frame's to y 2736 lie in the thick wall's void
T_BARS = ((ajarmap.BLUE, 200, 208, 40), (ajarmap.RED, 216, 232, 38), (ajarmap.YELLOW, 240, 248, 39))
                                   # id's bars, as id's stand: (colour, x from, to; the skull that opens it, its type)
T_BAR_GAP = (192, 256)             # the opening they stand in (x), 8 deep: y 2376..2384, the night room's south wall
T_LOCKS = {ajarmap.BLUE: 5, ajarmap.RED: 4, ajarmap.YELLOW: 6}    # GZDoom's lockdefs: the skull alone (not "any")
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
    ajarmap.recess(m, (g1[0] + ax, g1[1] + ay), (g2[0] + ax, g2[1] + ay), (0, 1), 8, far_id(GREEN), HUB["E"][1],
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
    ajarmap.door(m, BLUE, NICHE_BLUE[0], NICHE_BLUE[1], angle=270)
    # behind SW: armour (NE's supplies are id's now: the launcher's hall). Ajar's own ammunition is gone (the second
    # version, point 6): id's alone stand over x2 on skill 3 (the budget, below)
    m.thing(1800, 2366, 2019, d_place="H")

    # D: the block in the hole. The stair's first step (tag 667: id's 667 raises it by its lower texture, 16, as it
    # raised id's), its top (40, the height of id's), where the first TEAL leaf leans (level()); its north wall plain
    # (the third doorway's near end stood in it in the third version; frame 104's recess, from the hole's north face,
    # ends 8 short of it)
    dx, dy = D_D
    s1 = [(-720 + dx, -288 + dy), (-592 + dx, -288 + dy), (-592 + dx, -256 + dy), (-720 + dx, -256 + dy)]
    m.sector(s1, floor=8, ceil=D_SKY, id=667, wall="BRICK4", side="STEP1", ftex="RROCK19", ctex="F_SKY1", light=192,
             d_look="d_step")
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
    """The way out (the fourth version, point 4), in The Citadel's exit building (T_HOLE, MAP19's own + T_D): from the
    south, the forecourt on id's steps (the seam T_SEAM), id's three bars in an opening 64 wide in its north wall, and
    the usual night room (ajarmap.way_home) north of them, the bars before its east half: BLUE's far side in its west
    end behind a pane of glass in its mouth (grille="glass", 2026-12-05; a grille with no gap across the room until
    then: a look into the room and no more), the brass frame in its east end, plain brass, taking any door (only BLUE
    hung there makes the way out, as in every night room), and in the north wall's east half frame 109 with the second
    TEAL leaf hung and rusted in it (level()). The bars are id's key doors and want the skulls (GZDoom's locks 5, 4, 6:
    the skull alone), which lie on the runner before the brass frame: taken, they open the bars from either side, for
    good. One bar open leaves gaps of 24 at most; two open leave 48 (blue and red, or
    red and yellow; id's sizes), which a player passes: the three skulls lie together, so it is the same."""
    tx, ty = T_D
    x1, y1, x2, y2 = T_HOLE
    nx, ny = T_NIGHT
    g1, g2 = T_BAR_GAP
    yb = ny - 8                                           # the bars' line: the forecourt's north wall
    m.sector([(x1 + tx, y1 + ty), (x2 + tx, y1 + ty), (x2 + tx, yb + ty), (x1 + tx, yb + ty)], floor=0, ceil=128,
             **T_LOOK, raw=dict(user_music=classic.MUSIC["MAP19"], user_piece=T_N))
    # the opening, 8 deep: id's bars and the gaps of 8 between them
    edges = sorted({g1, g2} | {v for _, a, b, _ in T_BARS for v in (a, b)})
    bars = {a: (colour, b) for colour, a, b, _ in T_BARS}
    for a, b in zip(edges, edges[1:]):
        poly = [(a + tx, yb + ty), (b + tx, yb + ty), (b + tx, ny + ty), (a + tx, ny + ty)]
        if a in bars:
            colour = bars[a][0]
            tex = {ajarmap.BLUE: "DOORBLU", ajarmap.RED: "DOORRED", ajarmap.YELLOW: "DOORYEL"}[colour]
            m.sector(poly, floor=0, ceil=0, wall=tex, ftex="RROCK02", ctex="FLAT20", light=144, id=TAG_BARS[colour],
                     raw=dict(user_music=classic.MUSIC["MAP19"], user_piece=T_N))
            # each face opens it, from either side, with its skull alone; it stays open (Door_LockedRaise, wait 0).
            # Both sides usable: which side of a shared line is its front is the map's to say (the night room's face
            # was built with the bar in front, and USE from the room did nothing)
            for p, q in ((poly[0], poly[1]), (poly[2], poly[3])):
                m.line(p, q, special=13, args=(TAG_BARS[colour], 16, 0, T_LOCKS[colour]), playeruse=True,
                       playeruseback=True, repeatspecial=True)
        else:
            m.sector(poly, floor=0, ceil=128, **T_LOOK, raw=dict(user_music=classic.MUSIC["MAP19"], user_piece=T_N))
    # the night room
    first = len(m.things)
    ajarmap.way_home(m, nx + tx, ny + ty, BLUE, grille="glass", width=128, height=128, stub=STUB_W, fit=True)
    # the candelabrum in the east half's north-east corner goes: it would stand in the rusted frame's doorway
    gone = [k for k in range(first, len(m.things)) if m.things[k]["type"] == 35
            and (m.things[k]["x"], m.things[k]["y"]) == (nx + tx + 288, ny + ty + 208)]
    assert len(gone) == 1
    del m.things[gone[0]]
    # frame 109 in the east half's north wall, 128 wide (x 176..304), its recess in the thick wall's void
    ajarmap.recess(m, (nx + 176 + tx, ny + 256 + ty), (nx + 304 + tx, ny + 256 + ty), (0, 1), 0, F_NR, HUB["E"][1],
                   height=128, stub=STUB_W, fit=True)
    # the three skulls on the runner before the brass frame; the room's supplies in the east half, before the bars
    for k, (colour, a, b, kind) in enumerate(T_BARS):
        m.thing(nx + 256 + tx, ny + 104 + 24 * k + ty, kind, d_place="NR")
    for t, x, y in ((2013, nx + 208, ny + 40), (2012, nx + 240, ny + 40)):
        m.thing(x + tx, y + ty, t, d_place="NR")


def level(wadf, xl):
    pieces = [hub(wadf, xl), crusher(wadf, xl), underhalls(wadf, xl), arena(wadf, xl), circle(wadf, xl),
              citadel(wadf, xl)]
    m = own()
    # GREEN leans in A's entry hall, by frame 101 (MAP02's own (880, 1816))
    ajarmap.door(m, GREEN, 880 + A_D[0], 1816 + A_D[1], angle=90)
    # VIOLET leans in The Crusher's nook (shut until the switch)
    ajarmap.door(m, VIOLET, C_VIOLET[0] + C_D[0], C_VIOLET[1] + C_D[1], angle=180)
    # the Pair (the fourth version): the first TEAL leaf leans at the top of D's stair, the second hangs in frame 109
    # in the night room's east half, rusted to it
    nx, ny = T_NIGHT
    ajarmap.pair(m, TEAL, (-656 + D_D[0], -200 + D_D[1], 270), (nx + 240 + T_D[0], ny + 232 + T_D[1], 90, F_NR), rusted=1)
    m.places = [t.pop("d_place", None) for t in m.things]     # (counts(): where each of the own map's things is)
    classic.music_by_place(pieces, m)
    check_void(pieces, m)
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


# --- what the build prints ------------------------------------------------------------------------------------------
PLACE_OF_PIECE = {H_N: "H", C_N: "C", A_N: "A", D_N: "D", O_N: "O", T_N: "T"}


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
    return out + budget(pieces, m)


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
