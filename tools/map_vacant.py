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
    teleporters, the octagon's switch, switch 727 and the red skull's block inert. Its look (eve_look, AJAR_LOOK27):
    unset, the hinge lab's first take.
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
# Where doors 1 to 3 lean on the eve as the level begins (MAP27's own coordinates, facing):
LEAN = {1: (256, 1408, 180),     # the north cellar (71), facing west: seen from the red door's arch (x -136)
        2: (-576, -160, 270),    # the central hall (0), facing south: seen from doorway 1's mouth (door 114's north side)
        3: (-1016, 480, 180)}     # STAGE 1 ONLY (stage 2 moves this line: door 3 leans on The Chasm's far platform): the
                                 # closet under the octagon (30), facing west, toward arch 24
ARCHES = (24, 18, 82, 140, 142, 64, 155)     # the eve: every other door id's player opens by hand, an open arch
TELEPORTS = H.TELEPORTS          # (537, 752-755, 827, 932): nothing on the eve
STAIRS = {20: -120, 21: -112, 22: -104, 23: -96, 15: -64, 16: -56, 17: -48}     # room 8's stairs, built (the lab's numbers)
STAIRS_SWITCH = 610
BLOCK97, BLOCK97_SWITCH = 97, 924
CLOSET13, CLOSET13_LINE = 13, 663
TWIN_CLOSETS, TWIN_SWITCHES = (46, 130), (941, 944)
OCTAGON_SWITCH = 596
RED_SWITCH = 727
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
BRASS_TRIM = ("AJXA", "AJXAF")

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
    # sector 70 a lift: down from its switch above (line 7), called from the cellar by walking over line 476 (either
    # way), up again after Doom's wait
    sw, below, tag = LIFT70
    p.set_line(sw, "Plat_DownWaitUpStayLip", p.tag(tag), 32, 105, on="playeruse", repeat=True)
    p.set_line(below, "Plat_DownWaitUpStayLip", p.tag(tag), 32, 105, on="playercross", repeat=True)


def eve_look(p):
    """The eve's look (AJAR_LOOK27; unset: the hinge lab's first take, kept as it is until the look board): the light
    up, Hell's dressing and the corpses out, lamps for candles."""
    look = (os.environ.get("AJAR_LOOK27") or "").strip()
    assert look in ("", "0"), f"AJAR_LOOK27={look}: no look but the lab's take yet (unset)"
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
    line, a, b = CORRIDOR_SEAM
    p.seam(line, (a[0] + dx, a[1]), (b[0] + dx, b[1]))
    return p


def night_room(m, t):
    """The night room at both times, and the passage to it from the corridor's north wall."""
    both = (THEN, BEFORE)
    x, y = NIGHT
    z = NIGHT_FLOOR
    lo, hi = y + 64, y + 192
    t.room(PASSAGE, floor=z, ceil=0, only=both, wall="WOOD8", ftex="FLOOR5_4", ctex="FLAT5_2",
           then=dict(light=176), before=dict(light=232))
    for c in (t.then, t.before):
        X, Y = c.P((x, y))
        if c.then:
            ajarmap.room(m, [X, X + 320], [Y, Y + 96, Y + 160, Y + 256], lambda i, j: j == 1, ceil=z + 160, light=150,
                         wall="AJXW2", ftex="AJXG2", rug="AJXR2", ctex="AJXC2", floor=z)
            trim = BRASS_TRIM
        else:
            ajarmap.room(m, [X, X + 320], [Y, Y + 96, Y + 160, Y + 256], lambda i, j: j == 1, ceil=z + 160, light=232,
                         rug=EVE_ROOM["ftex"], lite=EVE_ROOM["ctex"], floor=z, **EVE_ROOM)
            trim = EVE_TRIM
        # the night room's door's far side, in the west end (its shut face: hinge.zs's AJHB5, BIGDOOR6 at 128 by 128)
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
    t = Times(m, off=(SHIFT, 0), at=(0, 0), before=True, old=True)
    for n in list(DOORS) + [NIGHT_DOOR]:
        for when in (0, THEN, BEFORE):
            if n in DOORS:
                t.used(FRAME0 + n + THEN_ID * when, f"hinge door {n}'s doorway")
                t.used(FAR0 + n + THEN_ID * when, f"hinge door {n}'s far side")
    for when in (THEN, BEFORE):
        t.used(TEN + THEN_ID * when, "the ten-year frame")
    night_room(m, t)
    t.ten_year(*TEN_LEAN, when=THEN)
    return m


def level(wadf, xl):
    pieces = [house(wadf, xl, False), house(wadf, xl, True)]
    eve = pieces[1]
    every = dict(skill1=True, skill2=True, skill3=True, skill4=True, skill5=True, single=True, coop=True, dm=True)
    # the night room's door hung in doorway 1 on the eve from the first tic (24 in front of its frame face)
    l = eve.lines[DOORS[1]["frame"]]
    a, b = eve.verts[l["v1"]], eve.verts[l["v2"]]
    nx, ny = H.right(a, b)
    eve.things.append(dict(x=float((a[0] + b[0]) / 2 + nx * 24), y=float((a[1] + b[1]) / 2 + ny * 24), type=ajarmap.DOOR_T,
                           arg0=NIGHT_FAR, arg1=HINGE, arg2=FRAME0 + 1 + THEN_ID * BEFORE, **every))
    # doors 1 to 3 leaning on the eve
    for n, (x, y, angle) in LEAN.items():
        assert eve.sector_at((x + 2 * SHIFT, y)) is not None, f"door {n} leans in the void"
        eve.things.append(dict(x=float(x + 2 * SHIFT), y=float(y), angle=angle, type=ajarmap.DOOR_T, arg0=FAR0 + n,
                               arg1=HINGE, **every))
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
    """What the build prints: monsters AFTER by skill and class, and what the eve holds."""
    out = []
    after, eve = pieces
    for band, sk in (("1-2", "skill1"), ("3", "skill3"), ("4-5", "skill4")):
        got = {}
        for t in after.things:
            if t is not None and t["type"] in C.NAMES and t.get(sk) and t.get("single"):
                got[C.NAMES[t["type"]]] = got.get(C.NAMES[t["type"]], 0) + 1
        out.append(f"    MAP27 AFTER skill {band}: {sum(got.values())} monsters: "
                   + ", ".join(f"{k} {v}" for k, v in sorted(got.items(), key=lambda kv: -kv[1])))
        items = sum(1 for t in after.things if t is not None and (t["type"] in H.PICKUPS or t["type"] in H.KEYS)
                    and t.get(sk) and t.get("single"))
        out[-1] += f"; {items} items and keys"
    keys = [C.KEYS[t["type"]] for t in after.things if t is not None and t["type"] in C.KEYS]
    out.append(f"    MAP27 AFTER keys: {', '.join(keys)}")
    left = [t["type"] for t in eve.things if t is not None and (t["type"] in C.MONSTER_TYPES or t["type"] in H.PICKUPS
                                                               or t["type"] in H.KEYS)]
    out.append(f"    MAP27 the eve: {len(left)} monsters, items and keys; "
               f"{sum(1 for t in eve.things if t is not None and t['type'] == ajarmap.DOOR_T)} hinge doors")
    return out
