"""MAP26 "Any Door Will Do": the first playable version (PLAN.md, "MAP26 "Any Door Will Do": the first version, as
decided" and "... the first playable version"). Four of Doom II's maps, read from the player's own doom2.wad at build
time (tools/classic.py: nothing of id's in the repository, only indices, offsets and checksums), and Ajar's own map
between them. In build/ajar-classic.pk3 only; src/zscript/map26.zs is the level's code, tools/puzzle26.py its model.

The places (piece numbers, offsets; coordinates below are the level's unless said "MAP0n's own"):
  H, K  Tricks and Traps (MAP08), piece 1, as it is (0, 0): the room of eight doors (the hub) and the cyberdemon's room.
  C     The Crusher (MAP06), piece 2, at C_D: the crusher's box, the stairs, the hall, the river and the pen.
  A     Underhalls (MAP02), piece 3, at A_D: from the start to the red card's trap; the level starts at id's start.
  D     Dead Simple (MAP07), piece 4, at D_D, tags 666 and 667 kept: the whole arena, its middle (the stair and the exit
        switch's block) replaced by Ajar's block: the stair that 667 raises, the brass frame at its top, frame 104 in its
        north face and J2's doorway in its east face.
  Ajar's own map: J1 (A's red door to the hub's S door), the hub's alcoves (each gate 96 or more deep), J2 (the SE
  alcove's blue door to the doorway into D), BLUE's room, the wave's waiting room.

Ids: frames 101 (A), 102 and 103 (C), 104 to 106 (D), 190 the brass frame (BLUE's alone: the way out, mouths 590); far
sides 201 to 204 (RED C's box, BLUE its room, GREEN A's closet, YELLOW K); gates 4001 to 4008 (the hub's doors); the
doorway 151 (J2's end) / 251 (D's block). Sector tags of the own map: TAG_* below (6000 on); pieces' tags are classic's
(10000 n + id's)."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import ajarmap
import classic
from classic import Piece, HUB, far_id, NAMES, KEYS
from udmf import Map

RED, BLUE, GREEN, YELLOW = ajarmap.RED, ajarmap.BLUE, ajarmap.GREEN, ajarmap.YELLOW
H_N, C_N, A_N, D_N = 1, 2, 3, 4
A_D = (624, -400)                  # Underhalls: its entry hall's north-east wall (x 1312..1472 of MAP02) under the hub's S
C_D = (4600, 1500)                 # The Crusher, east of everything
D_D = (8000, 2000)                 # Dead Simple, further east

# --- ids --------------------------------------------------------------------------------------------------------
F_A, F_C1, F_C2, F_DN, F_DYN, F_DYS = 101, 102, 103, 104, 105, 106
BRASS = ajarmap.HOME               # 190
WAY = 1                            # the doorway's number: 151 at J2's end, 251 in D's block
TAG_J1DOOR = 6001                  # J1's red door (Door_LockedRaise, lock 129: any red key)
TAG_BLUEDOOR = 6002                # the SE alcove's blue door (lock 130)
TID_WAVE = 2601                    # the hub's wave, waiting (map26.zs moves them into the hub when the yellow card is taken)
WAVE_SPOTS = [(1872, 2448), (2160, 2448), (1872, 2736), (2160, 2736), (2016, 2416), (2016, 2768), (1840, 2592), (2192, 2592)]
LOCK_RED, LOCK_BLUE = 129, 130

# --- H and K: Tricks and Traps ------------------------------------------------------------------------------------
# Kept: the octagon (30) and its sky square (35); the eight alcoves on the hub's side, the door sectors and what id had
# right behind them (N 77, NE 66, E the room 18, S the step 28, SW 44, W the sill 39, NW 83; SE nothing: its door's far
# face, line 98, is the seam into Ajar's alcove); K, the cyberdemon's room (47, its step 50, its pillars 48, 51, 60, the
# niche 49 where id's yellow skull lies). Everything the alcoves stood on is at the hub's floor (0); the door sectors
# shut at 0.
H_KEEP = (30, 35, 74, 75, 36, 33, 31, 45, 42, 82, 78, 76, 37, 34, 32, 46, 43, 84, 77, 66, 18, 28, 44, 39, 83,
          47, 48, 49, 50, 51, 60)
H_ALCOVES = (74, 75, 36, 33, 31, 45, 42, 82, 77, 66, 18, 28, 44, 39, 83)
H_DOORS = (78, 76, 37, 34, 32, 46, 43, 84)
# the walls trim() leaves behind the alcoves, as (line, its first vertex, its second): each a seam into an own sector
SEAMS_H = {"N": (123, (1920, 2880), (2112, 2880)), "NE": (78, (2184, 2840), (2272, 2752)),
           "SE": (98, (2248, 2440), (2160, 2352)), "S": (67, (2080, 2344), (1952, 2344)),
           "SW": (101, (1856, 2336), (1768, 2424)), "W": (58, (1760, 2528), (1760, 2656)),
           "NW": (600, (1768, 2760), (1856, 2848))}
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
    for i in (378, 379, 380, 402):                # its teleport lines (barons'), and the niche's switch
        p.set_line(i, None)
    for s in H_ALCOVES:
        p.set_sector(s, heightfloor=0)
    for s in H_DOORS:
        p.set_sector(s, heightfloor=0, heightceiling=0)
    p.trim(sectors=H_KEEP)
    for i in (242, 243, 248):                     # id's teleports and a door on the E room's walls, now walls
        p.set_line(i, None)
    for i, t in enumerate(p.things):              # K: the cyberdemon alone; the yellow skull out (the blue card in)
        if t is not None and (t["type"] in classic.MONSTER_TYPES and i != K_CYBER or t["type"] in KEYS):
            p.remove_thing(i)
    p.add_thing(5, *K_NICHE)
    for name, (line, a, b) in SEAMS_H.items():
        p.seam(line, a, b)
    # SE's door opens from the alcove (its far face had none: Tricks and Traps' other side was a room of its own)
    p.set_line(98, "Door_Raise", p.tag(4), 16, 150, repeat=True)
    p.lines[98].update(monsteractivate=True, playeruseback=True)
    for name, (line, gid, *_rest) in HUB.items():
        p.gate(line, gid, far_id(RED))
    line, at = K_YELLOW
    p.cut(line, at, far_id(YELLOW), HUB["E"][1], far_colour=YELLOW, width=128, height=128, stub=STUB_W)
    for kind, x, y, ang, least in E_TENANTS:      # the tenants behind E
        monster(p, kind, x, y, ang, least)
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


def underhalls(wadf, xl):
    p = Piece(wadf, xl, "MAP02", A_N, *A_D, start=True)
    p.set_sector(A_CLOSET, heightceiling=136)
    p.trim(sectors=[i for i in range(len(p.sectors)) if i not in A_GONE])
    for i in A_J1:
        l = p.lines[i]
        p.seam(i, p.verts[l["v1"]], p.verts[l["v2"]])
        # Ajar's red door is right behind: its face is this line's upper part
        p.set_line(i, "Door_LockedRaise", TAG_J1DOOR, 16, 150, LOCK_RED, repeat=True)
        p.set_side(i, texturetop="DOORRED2", texturebottom="DOORRED2", offsetx=0)
        l.pop("dontpegtop", None)
    line, at = A_FRAME
    p.cut(line, at, F_A, HUB["E"][1], width=128, stub=STUB_W)
    line, a, b = A_BAY
    p.seam(line, (a[0] + p.dx, a[1] + p.dy), (b[0] + p.dx, b[1] + p.dy))
    p.add_thing(82, 1696, 944)                     # the closet's super shotgun, in the bay (MAP02's own coordinates)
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
C_KEEP = (101, 102, 103, 108, 109, 110, 111, 112, 113, 114, 115, 117, 118, 123, 124, 125)
C_RIVER, C_PEN = 101, 102
C_RIVER_TAG = 90                   # (MAP06 has no tag 90: 20090 in the level)
C_RED = (299, 96)                  # RED's far side: the box's north wall, x -224..-96 (MAP06's own)
C_FRAMES = ((F_C1, 582, 64), (F_C2, 233, 256))     # the hall's east wall (y 1024..896) and north wall (x 256..384)
C_SWITCH = 587
C_YELLOW = (-784, 304)             # the yellow card: the pen's back (its south-west corner), MAP06's own


def crusher(wadf, xl):
    p = Piece(wadf, xl, "MAP06", C_N, *C_D)
    p.set_sector(C_RIVER, id=p.tag(C_RIVER_TAG))
    p.set_line(303, None)
    p.set_sector(C_BOX, heightfloor=C_BOX_FLOOR)
    p.lines[C_SWITCH]["repeatspecial"] = True
    p.lines[C_SWITCH]["user_crushswitch"] = 1
    p.trim(sectors=C_KEEP)
    for i, t in enumerate(p.things):              # id's monsters but the four demons of the hall and pen; id's keys
        if t is not None and ((t["type"] in classic.MONSTER_TYPES and not 87 <= i <= 90) or t["type"] in KEYS):
            p.remove_thing(i)
    line, at = C_RED
    p.cut(line, at, far_id(RED), HUB["E"][1], far_colour=RED, width=128, height=128, stub=STUB_W)
    for fid, line, at in C_FRAMES:
        p.cut(line, at, fid, HUB["E"][1], width=128, height=128, stub=STUB_W)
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
    return p


# --- D: Dead Simple -----------------------------------------------------------------------------------------------
# Whole, but its middle: the stair (1, tag 667), its top (2) and the exit switch's block (3) are cut away, and the hole
# (x -736..-480, y -288..-32 of MAP07's own) is Ajar's block: from the courtyard's side, the stair (its first step tag
# 667, raised by id's 667 as id's was), at its top the brass frame; frame 104 in its north face, toward the mancubi;
# the doorway from J2 in its east face. Frames 105 and 106 in the yard's north and south walls (seen once 666 opens it).
D_TRIM = (1, 2, 3)
D_STAIR = (180, 16, 144)           # the hole's south wall, split: its middle (x -720..-592) is the stair's mouth
D_DOORWAY = (181, 16)              # the hole's east wall, y -272..-144: the doorway's far end (251), clear of frame 104's stub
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
    p.cut(line, at, 250 + WAY, 150 + WAY, width=128, height=D_H, arch="far", stub=STUB_W)
    for fid, line, at in D_FRAMES:
        p.cut(line, at, fid, HUB["E"][1], width=128, height=D_H, stub=STUB_W)
    # company for id's twelve (skill 3): nothing that 666 (mancubi) or 667 (arachnotrons) counts
    ring = [(3001, 10, 4, 3)]
    yard = [(3001, 6, 4, 3), (71, 0, 0, 3)]
    court = [(3005, 5, 3, 2)]
    place(p, ring, grid(p, 10, (-1400, -960, 120, 512), 96), angle=0)
    place(p, yard, grid(p, 4, (-1700, -1200, 430, 750), 160, avoid=[(-608, 640), (-608, -1088)]), angle=0)
    place(p, court, grid(p, 0, (-1120, -740, -100, 300), 128, avoid=[(-608, -160)], keep_off=220), angle=0)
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


def place(p, kinds, spots, angle=0):
    """kinds: (type, from skill 1, from 3, from 4): spread over the spots in turn (the spots of the map's own)."""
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
        monster(p, kind, x + p.dx, y + p.dy, angle, least)


# --- Ajar's own map ----------------------------------------------------------------------------------------------
PLAIN = dict(wall="STARTAN3", ftex="FLOOR4_8", ctex="CEIL3_5", light=176)
DOOR_TEX = dict(wall="DOORTRAK", ftex="FLAT20", ctex="FLAT20")


def own():
    m = Map()
    # J1: Ajar's red door behind the entry hall's north-east wall, its corridor (up 24 in three steps), a room, the
    # corridor on to the hub's S door (the step behind it, MAP08's line 67)
    ax = A_D[0]
    y0 = 1888 + A_D[1]                                  # 1488
    xs = [1312 + ax, 1344 + ax, 1408 + ax, 1472 + ax]   # 1936, 1968, 2032, 2096
    m.sector([(xs[0], y0), (xs[1], y0), (xs[2], y0), (xs[3], y0), (xs[3], y0 + 16), (xs[0], y0 + 16)],
             floor=-24, ceil=-24, id=TAG_J1DOOR, light=160, **DOOR_TEX)
    m.line((xs[0], y0 + 16), (xs[3], y0 + 16), special=13, args=(TAG_J1DOOR, 16, 150, LOCK_RED), playeruse=True,
           playeruseback=True, repeatspecial=True, upper="DOORRED2")
    m.sector([(xs[0], y0 + 16), (xs[3], y0 + 16), (xs[3], 1632), (xs[0], 1632)], floor=-24, ceil=104, **PLAIN)
    m.sector([(xs[0], 1632), (xs[3], 1632), (xs[3], 1648), (xs[0], 1648)], floor=-16, ceil=104, **PLAIN, side="STEP4")
    m.sector([(xs[0], 1648), (xs[3], 1648), (xs[3], 1664), (xs[0], 1664)], floor=-8, ceil=104, **PLAIN, side="STEP4")
    m.sector([(xs[0], 1664), (xs[3], 1664), (xs[3], 1728), (xs[0], 1728)], floor=0, ceil=104, **PLAIN)
    m.sector([(1888, 1728), (xs[0], 1728), (xs[3], 1728), (2208, 1728), (2208, 2112), (2080, 2112), (1952, 2112),
              (1888, 2112)], floor=0, ceil=192, **PLAIN)
    m.sector([(1952, 2112), (2080, 2112), (2080, 2344), (1952, 2344)], floor=0, ceil=136, **PLAIN)
    j1 = [(3004, 1920, 1792, 90, 1), (9, 2176, 1792, 90, 1), (3001, 1952, 2048, 270, 1), (3001, 2144, 2048, 270, 3),
          (9, 2048, 1920, 270, 3), (3001, 2016, 2064, 270, 4), (9, 2112, 1984, 270, 1), (3004, 1936, 1920, 0, 1)]
    for kind, x, y, ang, least in j1:
        m.thing(x, y, kind, angle=ang, skill=least, d_place="J1")
    m.thing(2016, 1776, 2048, d_place="J1")             # a clip box... (bullets: 2048 is a box of bullets)

    # A's closet's bay (A_BAY) with GREEN's far side, as high as the closet (raised to 136), with A's music
    ax, ay = A_D
    m.sector([(1608 + ax, 904 + ay), (1608 + ax, 984 + ay), (1608 + ax, 1048 + ay), (1736 + ax, 1048 + ay),
              (1736 + ax, 904 + ay)], floor=8, ceil=136, wall="STONE4", ftex="FLAT5_4", ctex="FLAT5_4", light=144,
             raw=dict(user_music=classic.MUSIC["MAP02"], user_piece=A_N))
    (g1, g2) = A_GREEN
    ajarmap.recess(m, (g1[0] + ax, g1[1] + ay), (g2[0] + ax, g2[1] + ay), (0, 1), 8, far_id(GREEN), HUB["E"][1],
                   far_colour=GREEN, height=128, stub=STUB_W)

    # the hub's alcoves: an own sector behind each, at the hub's floor, 136 high (the alcoves' ceiling)
    hall = dict(wall="STARTAN3", ftex="FLAT14", ctex="CEIL4_3", light=144)
    m.sector([(1920, 2880), (2112, 2880), (2112, 2976), (1920, 2976)], ceil=136, **hall)                    # N
    m.sector([(2184, 2840), (2272, 2752), (2344, 2824), (2256, 2912)], ceil=136, **hall)                    # NE
    m.sector([(1856, 2336), (1768, 2424), (1696, 2352), (1784, 2264)], ceil=136, **hall)                    # SW
    m.sector([(1760, 2528), (1760, 2656), (1632, 2656), (1632, 2528)], ceil=136, **hall)                    # W
    m.sector([(1768, 2760), (1856, 2848), (1784, 2920), (1696, 2832)], ceil=136, **hall)                    # NW
    ajarmap.door(m, RED, 2016, 2928, angle=270)
    ajarmap.door(m, YELLOW, 1680, 2592, angle=0)
    ajarmap.door(m, BLUE, 1752, 2840, angle=315)
    # supplies behind NE and SW
    for t, x, y in ((2003, 2264, 2832), (2046, 2286, 2810), (2046, 2242, 2854), (2012, 2256, 2840),
                    (2002, 1776, 2344), (2048, 1754, 2366), (2048, 1798, 2322), (2019, 1800, 2366)):
        m.thing(x, y, t, d_place="H")

    # SE: the alcove, its blue door, J2 (a room on the way) and the doorway's near end (151) in the room's east wall
    m.sector([(2160, 2352), (2248, 2440), (2320, 2368), (2232, 2280)], ceil=136, **hall)
    m.sector([(2232, 2280), (2320, 2368), (2328, 2360), (2240, 2272)], floor=0, ceil=0, id=TAG_BLUEDOOR,
             light=144, **DOOR_TEX)
    for a, b in (((2232, 2280), (2320, 2368)), ((2240, 2272), (2328, 2360))):
        m.line(a, b, special=13, args=(TAG_BLUEDOOR, 16, 150, LOCK_BLUE), playeruse=True, playeruseback=True,
               repeatspecial=True, upper="DOORBLU2")
    m.sector([(2240, 2272), (2328, 2360), (2400, 2288), (2312, 2200)], ceil=136, **PLAIN)
    m.sector([(2312, 2200), (2400, 2288), (2688, 2288), (2688, 1792), (2312, 1792)], ceil=192, **PLAIN)
    a1, a2 = (2688, 2112), (2688, 1984)
    ajarmap.recess(m, a1, a2, (1, 0), 0, 150 + WAY, 250 + WAY, arch="frame", height=128, stub=STUB_W)
    m.thing(2688 - 24, 2048, ajarmap.DOOR_T, args=(250 + WAY, 0, 150 + WAY, 1))
    j2 = [(3001, 2400, 2112, 0, 1), (3001, 2400, 1856, 0, 3), (3002, 2560, 2176, 180, 1), (3002, 2560, 1888, 180, 3),
          (3005, 2496, 2016, 180, 1), (9, 2624, 2224, 180, 1), (9, 2624, 1856, 180, 4), (3001, 2640, 2032, 180, 1),
          (58, 2496, 1856, 180, 4), (9, 2560, 2032, 180, 3)]
    for kind, x, y, ang, least in j2:
        m.thing(x, y, kind, angle=ang, skill=least, d_place="J2")
    for t, x, y in ((2012, 2360, 1840), (2049, 2360, 2160), (2010, 2420, 1990)):
        m.thing(x, y, t, d_place="J2")

    # BLUE's room: its far side (202) in the west wall, supplies
    bx, by = 2800, 2600
    m.sector([(bx, by), (bx + 320, by), (bx + 320, by + 256), (bx, by + 256)], ceil=160, light=200,
             wall="AJWALL", ftex="AJFLOOR", ctex="AJCEIL", color=0xE8F0FF)
    ajarmap.recess(m, (bx, by + 64), (bx, by + 192), (-1, 0), 0, far_id(BLUE), BRASS, far_colour=BLUE, height=128, stub=STUB_W)
    m.line((bx, by + 64), (bx, by + 192), id=ajarmap.HOME_MOUTH)
    for t, x, y in ((2013, bx + 256, by + 128), (2047, bx + 160, by + 64), (2047, bx + 160, by + 192),
                    (2046, bx + 224, by + 64), (2046, bx + 224, by + 192), (2012, bx + 96, by + 224)):
        m.thing(x, y, t, d_place="BLUE")

    # D: the block in the hole. The stair's first step (tag 667: id's 667 raises it by its lower texture, 16, as it
    # raised id's), its top (40, the height of id's), the brass frame in the top's north wall
    dx, dy = D_D
    s1 = [(-720 + dx, -288 + dy), (-592 + dx, -288 + dy), (-592 + dx, -256 + dy), (-720 + dx, -256 + dy)]
    m.sector(s1, floor=8, ceil=D_SKY, id=667, wall="BRICK4", side="STEP1", ftex="RROCK19", ctex="F_SKY1", light=192)
    m.sector([(-720 + dx, -256 + dy), (-592 + dx, -256 + dy), (-592 + dx, -176 + dy), (-720 + dx, -176 + dy)],
             floor=40, ceil=D_SKY, wall="BRICK4", side="STEP1", ftex="RROCK20", ctex="F_SKY1", light=192)
    b1, b2 = (-720 + dx, -176 + dy), (-592 + dx, -176 + dy)
    ajarmap.recess(m, b1, b2, (0, 1), 40, BRASS, far_id(BLUE), trim=(f"AJXA{BLUE}", f"AJXF{BLUE}"),
                   home=far_id(BLUE), only=True, height=128, stub=24)
    m.line(b1, b2, id=ajarmap.HOME_MOUTH)

    # the wave's waiting room, shut: map26.zs moves them into the hub when the yellow card is taken
    m.sector([(3000, 1000), (3256, 1000), (3256, 1256), (3000, 1256)], ceil=128, light=96, **{k: v for k, v in PLAIN.items() if k != "light"})
    wave = [(3001, 1), (3001, 1), (3002, 1), (3001, 3), (3002, 3), (3001, 3), (3002, 4), (3001, 4)]
    for n, (kind, least) in enumerate(wave):
        m.thing(3032 + 64 * (n % 4), 1032 + 64 * (n // 4), kind, skill=least, id=TID_WAVE + n, d_place="H")
    return m


def level(wadf, xl):
    pieces = [hub(wadf, xl), crusher(wadf, xl), underhalls(wadf, xl), arena(wadf, xl)]
    m = own()
    # GREEN leans in A's entry hall, by frame 101 (MAP02's own (880, 1816))
    ajarmap.door(m, GREEN, 880 + A_D[0], 1816 + A_D[1], angle=90)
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
PLACE_OF_PIECE = {H_N: "H", C_N: "C", A_N: "A", D_N: "D"}


def place_of(pieces, m, x, y, piece=None, d_place=None):
    if d_place:
        return d_place
    if piece == H_N:
        return "K" if x < 1900 and y < 2300 else "H"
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
    for where in ("A", "J1", "H", "C", "K", "J2", "D"):
        row = table.get(where, {})
        n = {b: sum(row.get(b, {}).values()) for b in tot}
        for b in tot:
            tot[b] += n[b]
        kinds = ", ".join(f"{k} {v}" for k, v in sorted(row.get("3", {}).items(), key=lambda kv: -kv[1]))
        out.append(f"    MAP26 {where}: {n['1-2']} / {n['3']} / {n['4-5']} monsters (skill 1-2 / 3 / 4-5); skill 3: {kinds}")
    out.append(f"    MAP26 in all: {tot['1-2']} / {tot['3']} / {tot['4-5']} "
               f"({tot['1-2'] / tot['3']:.2f} and {tot['4-5'] / tot['3']:.2f} of skill 3)")
    return out
