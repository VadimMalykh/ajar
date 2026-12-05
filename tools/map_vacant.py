"""MAP27 "Vacant Possession", stage 1 (PLAN.md, "MAP27 "Vacant Possession": the eve, and Doom's own doors off their
hinges, the concept", "... the version as decided", and the hinge lab's report, "The hinge lab (built 2026-12-05)", whose
machinery this level is built on: tools/map_hinge.py, src/zscript/hinge.zs). Built by tools/classic.py (levels(): MAP27)
into build/ajar-classic.pk3 only, from the player's own doom2.wad: nothing of id's is in this file, only indices of
Monster Condo (the IWAD's MAP27, its checksum in classic.CHECKSUMS), offsets and the names of id's textures.
src/zscript/map27.zs is the level's code, tools/puzzle27.py its model (tools/build.py runs it).

Monster Condo twice, at two times of then.zs (ajarthen.Times(before=True, old=True)), ten years apart, as the hinge lab:
  * AFTER, Doom's time, at MAP27 + (SHIFT, 0): then.zs's THEN; frames and far sides there have the NOW id + 20, sector
    tags 10000 +. id's level: id's monsters, items, skulls and traps by skill, id's teleporters; the player starts on
    id's start with empty hands. Changed: the three hinge doorways (1, 2, 3 = id's door sectors 114, 87, 27) and what
    hangs in them follow the eve (hinge.zs); the night room in place of id's exit (sector 79, cut away at both times),
    entered from the corridor 77 through its north wall; the breach (BREACH: a way through the south hall's north wall
    and the central hall's south wall, east of door 114); the ten-year door's frame (TEN, in the south hall's west wall
    by the start; the ten-year door leans beside it); id's switch 727 and switch 804 guarded (map27.zs).
  * the EVE, ten years earlier, at MAP27 + (2 x SHIFT, 0): then.zs's BEFORE, ids + 40, tags 20000 +. No monsters, no
    items, no skulls, no locks. Doorways 1, 2, 3 are hinge doorways; every other door id's player opens by hand (ARCHES)
    an open arch; block 97 down, the closet 13 open, room 8's stairs built, sector 70 a lift worked from both ends (its
    switch above, line 7; a walk-over line below, 476 in the cellar), the twin closets 130 and 46 open, the house's
    teleporters, the octagon's switch, switch 727 and the red skull's block inert. Its look (eve_look, AJAR_LOOK27,
    tools/look27.py): unset or 1, the Institute's (MAP11's Post Box) room kind by room kind, and on the eve doors 1, 2,
    3 and the night room's are the Institute's ordinary colour doors, BLUE, GREEN, YELLOW, VIOLET (hinge.zs Institute,
    tools/gfx_hinge.py EVE_COLOUR; AFTER id's leaves as below); 0, the hinge lab's first take (id's leaves at both
    times).
  NOW (the AjarThen thing's own time, at x 0) has nothing.

The doors (hinge door n: AjarDoor args[1] HINGE, args[0] its far side FAR0 + n; hinge.zs):
  1  id's 114's leaf, a brass 1: own doorway 1 (sector 114, frame face line 82 toward the south hall 94, far face 83 into
     the central hall 0); leans on the eve in the north cellar (LEAN), in plain view from the red door's arch.
  2  id's 87's leaf (BIGDOOR1), a brass 2: doorway 2 (sector 87, frame face 306 toward 85 in the central hall, far face
     307 into the north-east rooms 86); leans on the eve in the central hall, in plain view from doorway 1's mouth.
  3  id's 27's leaf, a brass 3: doorway 3 (sector 27, frame face 626 toward room 8, the yellow skull's lock, far face
     751 into the north-west hall 26); its place is The Chasm's far platform (stage 2's): for stage 1 it leans on the
     eve in the closet under the octagon (30), LEAN[3], the one line stage 2 moves.
  4  the night room's door: id's BIGDOOR6 by name, no numeral (hinge.zs Look 5, tools/gfx_hinge.py); no doorway of its
     own in the house: its far side NIGHT_FAR (324 AFTER, 344 on the eve) is the night room's west end, 128 wide. Hung
     on the eve in doorway 1 from the first tic, so AFTER its old self hangs there in Doom's manner, opening onto the
     night room.
Every hinge doorway is made 32 deep face to face (map_hinge.deepen), its faces portal lines, its frame NO_TENYEAR.

The night room (night_room), the same room at both times, 320 by 256 at NIGHT, floor -128 (the corridor's), north of
the corridor 77, which a passage (PASSAGE, 120 wide, sewn to the corridor's north wall, line 812: Piece.seam) joins to
its south wall. AFTER: the usual night room (ajarmap.way_home's cells and look), the brass frame BRASS (210, 128 wide,
plain brass, takes any wide door; its home the night room's door's far side AFTER, so that the old self of that door
hung in it makes the way out: ComeHome) in its east end, the night room's door's far side in its west end, both mouths
HOME_MOUTH. On the eve the same room bare and lit (the corridor's wood and flats), the brass frame's twin (230) a bare
doorway with no home and no mouths: the night room's door hung there makes the room open onto itself and ends nothing.

Ids: hinge doorways 131-133 AFTER / 151-153 on the eve (frame faces), far faces 321-323 / 341-343 (map_hinge's
numbering); the night room's door's far side 324 / 344; the ten-year frame 121 / 141 (hinge.zs TEN_A, TEN_E); the brass
frame 210 / 230; the way out's mouths 590 (AFTER only). Stage 2 adds The Chasm (a foreign piece, piece number 3, its
own offsets), the found door's frame (104: 124 / 144, hinge.zs FOUND_A, FOUND_E) and its room.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import ajarmap
import classic as C
import look27
import map_hinge as H
from ajarthen import Times, THEN, BEFORE

from udmf import Map

SHIFT = H.SHIFT                  # AFTER is MAP27 + (SHIFT, 0), the eve MAP27 + (2 SHIFT, 0); NOW (x 0) is empty
AFTER_N, EVE_N = H.AFTER_N, H.EVE_N
HINGE, THEN_ID, FRAME0, FAR0 = H.HINGE, H.THEN_ID, H.FRAME0, H.FAR0
DOORS = {1: dict(sector=114, frame=82, far=83, tex="BIGDOOR7"),
         2: dict(sector=87, frame=306, far=307, tex="BIGDOOR1"),
         3: dict(sector=27, frame=626, far=751, tex="BIGDOOR7")}
NIGHT_DOOR = 4                   # the night room's door: hinge door 4 (no doorway of its own)
NIGHT_FAR = FAR0 + NIGHT_DOOR    # 304: its far side, 324 AFTER, 344 on the eve
# Where the doors lean on the eve as the level begins (MAP27's own coordinates, facing); door 3 in The Chasm (CHASM_LEAN)
LEAN = {1: (256, 1408, 180),     # the north cellar (71), facing west: seen from the red door's arch (x -136)
        2: (-576, -160, 270),    # the central hall (0), facing south: seen from doorway 1's mouth (door 114's north side)
        5: (-1016, 480, 180)}    # The Chasm's door: the closet under the octagon (30), facing west, toward arch 24
ARCHES = (24, 18, 82, 140, 142, 64, 155)     # the eve: every other door id's player opens by hand, an open arch
TELEPORTS = H.TELEPORTS          # (537, 752-755, 827, 932): nothing on the eve
STAIRS = {20: -120, 21: -112, 22: -104, 23: -96, 15: -64, 16: -56, 17: -48}     # room 8's stairs, built (the lab's numbers)
STAIRS_SWITCH = 610
BLOCK97, BLOCK97_SWITCH = 97, 924
CLOSET13, CLOSET13_LINE = 13, 663
TWIN_CLOSETS, TWIN_SWITCHES = (46, 130), (941, 944)
OCTAGON_SWITCH = 596
RED_SWITCH = 727
INSIDE_SWITCH = 804
LIFT70 = (7, 476, 20)            # the eve's lift: line 7 (its switch, in 70), line 476 (walked over, the cellar's side), tag 20
EXIT_SECTOR = 79                 # id's exit, cut away at both times
CORRIDOR_SEAM = (812, (-256, 1472), (-136, 1472))      # the corridor 77's north wall (its first vertex, its second)
PASSAGE = (-256, 1472, -136, 1536)                     # from it to the night room's south wall
NIGHT = (-448, 1536)             # the night room's south-west corner (320 by 256)
NIGHT_FLOOR = -128
BRASS = ajarmap.HOME             # 190: 210 AFTER, 230 on the eve
STUB_W = 80                      # a 128 wide recess's stub (MAP26's: a mancubus, an arachnotron)
TEN = 101                        # the ten-year frame: 121 AFTER, 141 on the eve (hinge.zs TEN_A, TEN_E)
TEN_CUT = (99, 112)              # the south hall's west wall (x -960, y -1792..-1600), from 112 along: y -1680..-1616,
                                 # the one of the lab's four walls seen from the start (39 degrees left of its facing)
TEN_LEAN = (-940, -1744, 0)      # the ten-year door AFTER, leaning south of its frame against the same wall, facing east
BREACH = (15, 128, 14)           # line 15 (the south hall's north wall, y -448, from x -512), 128 along: x -384..-256,
                                 # through to line 14 (the central hall's south wall, y -384)
BREACH_LOOK = dict(ceil=112, wall="BRICK1", ftex="MFLR8_3", ctex="FLOOR4_6")      # broken masonry (a first take)
HOME_MOUTH = ajarmap.HOME_MOUTH
# the eve's night room and its recesses: bare and lit (the corridor's wood and flats)
EVE_ROOM = dict(wall="WOOD8", ftex="FLOOR5_4", ctex="FLAT5_2")
EVE_TRIM = ("WOOD8", "FLOOR5_4")
NIGHT_COLOUR = ajarmap.VIOLET    # the night room's door on the eve in the Institute's look (hinge.zs Colour): its far side
                                 # wears VIOLET's surround (AJTR5, AJTF5), as a colour door's far side in every level
BRASS_TRIM = ("AJXA", "AJXAF")
FOUND_FRAME, FOUND_CUT, FOUND_COLOUR = H.FOUND_FRAME, H.FOUND_CUT, H.FOUND_COLOUR    # the found door (the hinge lab's)
SECRET_LONG = 192                # the secret way out behind the gate: a passage this long, its last 32 past the exit line

# --- The Chasm (Doom II's MAP24, its ledge cavern) behind its door: a piece of its own at each time ------------------
CHASM = "MAP24"                  # its checksum in classic.CHECKSUMS
AFTER_C, EVE_C = 3, 4            # the pieces' numbers: AFTER's tags 30000 +, the eve's 40000 +
CHASM_D = (2048, 4992)           # MAP24 + (SHIFT + 2048, 4992) AFTER, + (2 SHIFT + 2048, 4992) on the eve: north of the
                                 # house (MAP27 ends at y 1984; the cavern begins at 2600), inside each time's x band
# the lab's 18 sectors but the door 179 (its place is the far side's recess), the block 51 in corridor 50, and what lies
# wholly inside the cavern: the nukage's north end 2 with its pad 3 and the pier 5 there, the island 64
CHASM_KEEP = (0, 24, 25, 26, 31, 50, 54, 62, 63, 178, 60, 61, 52, 53, 30, 1, 27, 51, 2, 3, 5, 64)
CHASM_DOOR = 5                   # hinge door 5: id's BIGDOOR3 by name, no numeral (hinge.zs Look 6)
CHASM_FAR = (146, 0)             # its far side: line 146 (id's blue door 179's face toward 178), 128 wide, from its start
CHASM_FAR_TRIM = ("METAL7", "FLOOR7_1")
DK = 105                         # the far doorway (the model's DK): 125 AFTER, 145 on the eve (hinge.zs DK_A, DK_E)
DK_CUT = (267, 0)                # line 267 (platform 31 to sector 6, cut away), 128 wide
DK_TRIM = ("METAL5", "FLOOR7_1")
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
# id's two items on the island 64 (34: a box of rockets, 61: the radiation suit): the island stands 64 above the
# nukage, its only neighbour, and every pad leads to corridor 50, so nobody can reach them: taken out AFTER (the
# session, 2026-12-05: every item in the level can be had); the island stays, scenery
ISLAND_ITEMS = (34, 61)

# --- the eve's rules: what is not there ten years before -------------------------------------------------------------
def eve_rules(p):
    """No monsters, no items, no skulls."""
    for i, t in enumerate(p.things):
        if t is not None and (t["type"] in C.MONSTER_TYPES or t["type"] in H.PICKUPS or t["type"] in H.KEYS):
            p.things[i] = None


def eve_house(p):
    """The eve's machinery: the house walked both ways (hinge doorways and arches aside)."""
    for i in TELEPORTS:                    # Hell's: on the eve they do nothing
        p.set_line(i, None)
    p.set_sector(BLOCK97, heightfloor=0)   # block 97 down (its switch off)
    p.set_line(BLOCK97_SWITCH, None)
    p.set_sector(CLOSET13, heightceiling=H.open_height(p, CLOSET13))
    p.set_line(CLOSET13_LINE, None)
    for s, z in STAIRS.items():            # room 8's stairs built (their switch off)
        p.sectors[s]["heightfloor"] = z
    p.notes.append(f"room 8's stairs built: {STAIRS}")
    p.set_line(STAIRS_SWITCH, None)
    for s in TWIN_CLOSETS:
        p.set_sector(s, heightceiling=H.open_height(p, s))
    for i in TWIN_SWITCHES:
        p.set_line(i, None)
    p.set_line(OCTAGON_SWITCH, None)       # the octagon up, and it stays up
    p.set_line(RED_SWITCH, None)           # the red skull's block stays where it is
    p.set_line(INSIDE_SWITCH, None)        # id's switch 804 (door 27 from inside 47): inert, as the eve's other switches
    # sector 70 a lift: down from its switch above (line 7), called from the cellar by walking over line 476 (either
    # way), up again after Doom's wait
    sw, below, tag = LIFT70
    p.set_line(sw, "Plat_DownWaitUpStayLip", p.tag(tag), 32, 105, on="playeruse", repeat=True)
    p.set_line(below, "Plat_DownWaitUpStayLip", p.tag(tag), 32, 105, on="playercross", repeat=True)


def eve_look(p):
    """The eve's look (AJAR_LOOK27, tools/look27.py): the light up (id's + H.EVE_LIGHT, at most 240), Hell's dressing and
    the corpses out, lamps for candles (0: the hinge lab's first take, as it is); unset or 1: on that the Institute's
    look (look27.apply: walls, floors, ceilings by place, the candles' lamps out, no room under MAP11's darkest)."""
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
        look27.apply(p, DOORS, look)


def house(wadf, xl, eve):
    k = EVE_N if eve else AFTER_N
    dx = SHIFT * (2 if eve else 1)
    p = C.Piece(wadf, xl, "MAP27", k, dx, 0, start=not eve)
    # id's exit is cut away at both times (first, while only id's things stand in the map: trim() takes out a thing by
    # the sector it stands in): the night room stands north of the corridor and of 79's place
    # (x -448..-128, y 1536..1792; 79 was x -416..-312, y 1344..1472, its line to 77 now a wall)
    p.trim(sectors=[i for i in range(len(p.sectors)) if i != EXIT_SECTOR])
    if eve:
        eve_rules(p)
    H.hinge_faces(p, eve, DOORS)
    if eve:
        H.arches(p, ARCHES, DOORS)
        eve_house(p)
        eve_look(p)
    if not eve:
        line, at, other = BREACH
        p.breach(line, at, other, 128, **BREACH_LOOK)
    fid = TEN + THEN_ID * (BEFORE if eve else THEN)
    p.cut(*TEN_CUT, fid, fid - THEN_ID if eve else fid + THEN_ID)
    # the found door's frame in the west wall of id's secret closet 129, at both times (the hinge lab's)
    fid = FOUND_FRAME + THEN_ID * (BEFORE if eve else THEN)
    p.cut(*FOUND_CUT, fid, fid - THEN_ID if eve else fid + THEN_ID)
    line, a, b = CORRIDOR_SEAM
    p.seam(line, (a[0] + dx, a[1]), (b[0] + dx, b[1]))
    return p


def chasm(wadf, xl, eve):
    """The Chasm's ledge cavern (MAP24's), at one time: cut to CHASM_KEEP, every opening to what goes sealed (Piece.trim)
    but two: The Chasm's door's far side where id's blue door stood, and the far doorway on platform 31. Every pad in the
    nukage, and one of the same kind in each lava pit, brings the player to corridor 50. AFTER id's monsters and items,
    the nukage and lava as id made them, id's lines that raise the pits; on the eve nobody, nothing to take, nothing
    that hurts, those lines inert; id's look at both times."""
    k = EVE_C if eve else AFTER_C
    dx = SHIFT * (2 if eve else 1) + CHASM_D[0]
    p = C.Piece(wadf, xl, CHASM, k, dx, CHASM_D[1])
    p.trim(sectors=CHASM_KEEP)
    if not eve:
        for i in ISLAND_ITEMS:
            p.remove_thing(i)
    if eve:
        eve_rules(p)
        for i in PIT_RAISERS:
            p.set_line(i, None)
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
    # on the eve nothing hurts: id's damaging sectors (and the pads' rings, made like them) lose their special
    if eve:
        hurt = {p.sectors[i]["special"] for i, s in enumerate(p.doom["sectors"]) if s["special"] in DAMAGE
                and p.sectors[i] is not None and p.sectors[i].get("special")}
        for s in p.sectors:
            if s is not None and s.get("special") in hurt:
                del s["special"]
        p.notes.append(f"the eve: no damage (specials {sorted(hurt)} off)")
    # The Chasm's door's far side, where id's blue door 179 stood (its face, line 146, now a wall of 178): the door
    # seen shut (AJHB6) until it hangs somewhere at this time
    far = FAR0 + CHASM_DOOR + THEN_ID * (BEFORE if eve else THEN)
    line, at = CHASM_FAR
    p.cut(line, at, far, far - THEN_ID if eve else far + THEN_ID, far_colour=1, width=128, height=128, stub=STUB_W,
          trim=CHASM_FAR_TRIM)
    fl = next(l for l in p.lines if l is not None and l.get("id") == far)
    p.sides[fl["sidefront"]]["texturemiddle"] = "AJHB6"
    # the far doorway: a frame 128 wide in platform 31's east wall (line 267; sector 6 cut away), no ten-year door
    fid = DK + THEN_ID * (BEFORE if eve else THEN)
    line, at = DK_CUT
    p.cut(line, at, fid, fid - THEN_ID if eve else fid + THEN_ID, width=128, height=128, stub=STUB_W, fit=True,
          trim=DK_TRIM, only=NO_TENYEAR)
    return p


def secret_way(m, t, at):
    """The secret way out behind the found room's gate, AFTER (map_hinge.found_room): a short passage in the look of
    the secret ways out (MAP15's rose, ajarmap.way_home(rose=True)); crossing its line SECRET_LONG - 32 along ends the
    level by Exit_Secret (MAPINFO's secretnext: MAP34)."""
    xa, y, xb = at
    z = H.FOUND_FLOOR
    c = t.then
    look = dict(floor=z, ceil=z + 112, light=160, wall="AJXW2", ftex="AJXG2", ctex="AJXC2", color=ajarmap.ROSE)
    end = y + SECRET_LONG - 32
    c.room((xa, y, xb, end), **look)
    c.room((xa, end, xb, y + SECRET_LONG), **dict(look, ftex="AJXR2"))
    c.line((xa, end), (xb, end), special=C.SPECIALS["Exit_Secret"], playercross=True)


def night_room(m, t, look=None):
    """The night room at both times, and the passage to it from the corridor's north wall. `look`: the eve's in the
    Institute's look (look27.own_look: the way to the night room, EV, its walls from the floor up), or None."""
    both = (THEN, BEFORE)
    x, y = NIGHT
    z = NIGHT_FLOOR
    lo, hi = y + 64, y + 192
    eve_room = dict(EVE_ROOM, **look["way"]) if look else EVE_ROOM
    t.room(PASSAGE, floor=z, ceil=0, only=both, wall="WOOD8", ftex="FLOOR5_4", ctex="FLAT5_2",
           then=dict(light=176), before=dict(light=232, **(look["way"] if look else {})))
    if look:                                        # (128 high: the 160 wall from the floor up)
        x1, y1, x2, y2 = PASSAGE
        for a, b in (((x1, y1), (x1, y2)), ((x2, y1), (x2, y2))):
            t.before.line(a, b, dontpegbottom=True)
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
    for n in list(DOORS) + [NIGHT_DOOR]:
        for when in (0, THEN, BEFORE):
            if n in DOORS:
                t.used(FRAME0 + n + THEN_ID * when, f"hinge door {n}'s doorway")
                t.used(FAR0 + n + THEN_ID * when, f"hinge door {n}'s far side")
    for when in (THEN, BEFORE):
        t.used(TEN + THEN_ID * when, "the ten-year frame")
        t.used(FOUND_FRAME + THEN_ID * when, "the found door's frame")
        t.used(DK + THEN_ID * when, "The Chasm's far doorway")
        t.used(FAR0 + CHASM_DOOR + THEN_ID * when, "The Chasm's door's far side")
    night_room(m, t, look)
    H.found_room(m, t, secret=secret_way, before_look=look and look["lab"])
    t.ten_year(*TEN_LEAN, when=THEN)
    return m


def level(wadf, xl):
    pieces = [house(wadf, xl, False), house(wadf, xl, True), chasm(wadf, xl, False), chasm(wadf, xl, True)]
    eve = pieces[1]
    every = dict(skill1=True, skill2=True, skill3=True, skill4=True, skill5=True, single=True, coop=True, dm=True)
    # the night room's door hung in doorway 1 on the eve from the first tic (24 in front of its frame face)
    l = eve.lines[DOORS[1]["frame"]]
    a, b = eve.verts[l["v1"]], eve.verts[l["v2"]]
    nx, ny = H.right(a, b)
    eve.things.append(dict(x=float((a[0] + b[0]) / 2 + nx * 24), y=float((a[1] + b[1]) / 2 + ny * 24), type=ajarmap.DOOR_T,
                           arg0=NIGHT_FAR, arg1=HINGE, arg2=FRAME0 + 1 + THEN_ID * BEFORE, **every))
    # doors 1, 2 and The Chasm's leaning in the house on the eve, door 3 in The Chasm
    for p, lean, (ox, oy) in ((eve, LEAN, (2 * SHIFT, 0)), (pieces[3], CHASM_LEAN, (2 * SHIFT + CHASM_D[0], CHASM_D[1]))):
        for n, (x, y, angle) in lean.items():
            assert p.sector_at((x + ox, y + oy)) is not None, f"door {n} leans in the void"
            p.things.append(dict(x=float(x + ox), y=float(y + oy), angle=angle, type=ajarmap.DOOR_T, arg0=FAR0 + n,
                                 arg1=HINGE, **every))
    # the found door: Ajar's RED, hung AFTER in frame 124 from the first tic (closet 129, 24 into the closet)
    after = pieces[0]
    l = after.lines[FOUND_CUT[0]]
    a = after.verts[l["v1"]]
    after.things.append(dict(x=float(a[0] + 24), y=float(a[1] + FOUND_CUT[1] + 32), type=ajarmap.DOOR_T,
                             arg0=ajarmap.far_id(FOUND_COLOUR), arg1=FOUND_COLOUR, arg2=FOUND_FRAME + THEN_ID * THEN, **every))
    own = own_map()
    C.music_by_place(pieces, own)
    check_void(pieces, own)
    return pieces, own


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
    """What the build prints: monsters AFTER by skill and class (the house, The Chasm), and what the eve holds."""
    out = []
    after, eve, cafter, ceve = pieces
    for name, p in (("MAP27 AFTER", after), ("MAP27 The Chasm AFTER", cafter)):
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
    for name, p in (("MAP27 the eve", eve), ("MAP27 The Chasm on the eve", ceve)):
        left = [t["type"] for t in p.things if t is not None and (t["type"] in C.MONSTER_TYPES or t["type"] in H.PICKUPS
                                                                 or t["type"] in H.KEYS)]
        out.append(f"    {name}: {len(left)} monsters, items and keys; "
                   f"{sum(1 for t in p.things if t is not None and t['type'] == ajarmap.DOOR_T)} hinge doors")
    return out
