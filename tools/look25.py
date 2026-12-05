"""MAP25's looks, the map's side (tools/map_opendoor.py calls dress() at the end of build(), once every other thing
of the map is placed; both versions of the map: ajar.pk3's and the one tools/classic.py sews to Entryway).
AJAR_LOOK25: 0 the plain level (this file is not even imported); 1, 2, 3 the Institute's dressing (half I) and that
Doom look (half II) for every group; unset or "mix" the table MIX below, group by group (Vadim's choice to come).
The art: tools/gfx_look25.py (the Institute's pictures and things, the shared slots, make()), and
tools/gfx_look25_<n>.py (Doom look n, data only: what each region wears while it is taken).

Every place NOW has two states and THEN a third:
  THEN          the Institute at peace (MAP11's "Thaw" walls, look 2), never taken;
  NOW untaken   the Institute forty years on (MAP11's "Post Box" walls, look 3);
  NOW taken     Doom's: the IWAD's textures by name, swapped in by src/zscript/leak.zs through each sector's
                user_look ("Post Box name=Doom's name ...", worked out per sector here).
Half I, "The Institute" (one version, on in looks 1 to 3; MIX's first number): the walls, floors and ceilings stay
the plain level's; pictures hang on pieces cut out of walls (PLACES: a picture texture per place and time, painted
over the plain wall exactly as the level lays it there) and things stand THEN (SPRITES, sprite AJ5Z). NOW, by
MAP21's ghosts' rule, a board or cabinet that hung THEN leaves its ghost on the Post Box wall, plates and paper stay
(dulled, yellowed), sprites leave nothing but the three wrecks (WRECKS). The duct's two pipe runs (sectors of
map_opendoor.Level.duct, plain in the plain level) are painted round: their faces to the walk and their flats
(PIPE_FACE, PIPE_FLAT; gfx_look25.pipe_face, pipe_flat), THEN painted, NOW rusted.
Half II, Doom's look of a taken region (MIX's second number; gfx_look25_<n>.LOOK, by region): the region's walls,
the narrow pieces at its corners (trim), at its door and frame jambs (jamb) and every 256 (panel), its step faces
(step), its floor, its ceiling and its lamp cells' ceiling (the plain level lights every other cell: light 160 NOW;
the duct's lamps are its KQ cells), what stands at each picture's place (a texture of the picture's width, or the
wall), what stands at the fire doors' notices (AJ5N, gfx_opendoor), the duct's pipes (pipe: their faces; pipeflat),
and Doom's own things (AjarDecorDoom, by sprite name).

How the leak swaps it (leak.zs reads nothing new for walls and flats):
  * a picture NOW is a texture of its own (AJ5Q<nnn>N, THEN AJ5Q<nnn>T) on its piece of wall; the region's
    user_look names what stands there taken (AJ5Q<nnn>N=COMPSTA1), as notice_looks does for the cards;
  * a trim, jamb, panel or step piece NOW wears a second name of the Post Box wall (AJ5U<part><role>: role T trim,
    J jamb, P panel, S step face; part CO, LA, LB, AR, PU), a copy of AJI<part>3 that draws exactly the same, laid as
    the plain wall is, so untaken the piece looks no different; the region's user_look maps that name to the
    look's trim, jamb, panel or step (AJ5UCOJ=TEKGREN4). A step face is the lower texture of the step's sector
    (its `side`), mapped by the step's own look, as leak.zs maps a lower face (not the small bore's: its `side` is
    its pipe face);
  * the duct's pipes NOW: the main's face is the upper of the line to the walk, the bore's the lower (both mapped by
    the pipe's own look), their flats the main's ceiling and the bore's floor; the duct's stairwells' wall
    (map_opendoor.DUCT_TALL) and its dead lamps (DUCT_DEAD) are mapped as its wall and its lamps;
  * NOW's walls of a dressed region are laid by world position modulo 256 (not 64): the same for the Post Box
    walls (64 wide), and Doom's 128 and 256 wide textures run on across the cells' cuts;
  * decor things: appended after every other thing (not solid, no tid, no special): AjarDecor25 (20233, the
    Institute's: args (frame of AJ5Z, 0 THEN always / 1 NOW while untaken)), AjarDecorDoom (20234, Doom's: args
    (index of decor25.zs KINDS, 2 NOW while taken)); leak.zs shows and hides them by their region (Decor).
Untouched in every look: frames and trim, far sides and their surrounds, door leaves (fire doors, Doom doors and
their alcoves and lock trims), the fire doors' notices (they keep their cards; taken they go with the look), the
clocked door, W3's nukage pit and its steps (their walls follow the room's wall), the duct's stairwells' walls (no
pieces cut there), the night room's AJX* and its stone cover, the stand-in source room (ajar.pk3 only), Entryway
(classic), limbo, the two seams.

Groups (the board's rows and MIX): hall (the hall, the lodge), spine (A to H, the vestibule and the throat), care
(W1, E1), paper (E2 and its strongroom, E3), labs (W4), mess (E4, the stores and their closet), ways (W3's wing and
stair, the north stair, the floor above, the duct), end (THEN's anteroom, the passage NOW and THEN).
tools/look25_compare.py checks that nothing moved; tools/board25_shots.sh photographs the tour (map25.zs MODE=5).
"""
import math
import os
import re

import puzzle25 as P

GROUPS = ("hall", "spine", "care", "paper", "labs", "mess", "ways", "end")
# The choice (to be Vadim's): for each group (the Institute's half on 1 / off 0, the Doom look 0..3; 0 the plain
# level's DOOMLOOK there). As built: the Institute on and Doom look 1 everywhere.
MIX = {
    "hall":  (1, 1),
    "spine": (1, 1),
    "care":  (1, 1),
    "paper": (1, 1),
    "labs":  (1, 1),
    "mess":  (1, 1),
    "ways":  (1, 1),
    "end":   (1, 1),
}
OFF = 6144
INSTITUTE_T, DOOM_T = 20233, 20234          # decor25.zs: AjarDecor25, AjarDecorDoom
ALWAYS, UNTAKEN, TAKEN = 0, 1, 2            # args[1]
WALL_PARTS = ("LB", "CO", "LA", "AR", "PU")       # PU: MAP11's pump room, the duct's (map_opendoor.STYLE["duct"])
ROLES = ("T", "J", "P", "S")                # trim (corners), jamb (doors, frames), panel (every 256), step face
TRIM_W, JAMB_W, PANEL_W, PANEL_EVERY = 16, 64, 64, 256
STEP_MAX = 24                               # a step face: a sector at most this much over each lower neighbour
NAME = {P.HALL: "hall", P.LODGE: "lodge", P.A: "A", P.B: "B", P.C: "C", P.D: "D", P.E: "E", P.F: "F", P.G: "G",
        P.H: "H", P.W1: "W1", P.E1: "E1", P.E2: "E2", P.W3: "W3", P.E3: "E3", P.W4: "W4", P.E4: "E4", P.ST: "ST",
        P.NS: "NS", P.U1: "U1", P.U2: "U2", P.U3: "U3", P.U4: "U4", P.DUCT: "duct", P.SRC: "src",
        P.NIGHT: "night"}
GROUP = {P.HALL: "hall", P.LODGE: "hall", **{r: "spine" for r in P.STRETCHES}, P.W1: "care", P.E1: "care",
         P.E2: "paper", P.E3: "paper", P.W4: "labs", P.E4: "mess", P.ST: "mess",
         **{r: "ways" for r in (P.W3, P.NS, P.U1, P.U2, P.U3, P.U4, P.DUCT)}, P.SRC: "spine", P.NIGHT: "end"}
# the duct's pipes (map_opendoor.Level.duct: lv.duct_pipes, lv.duct_faces), painted by gfx_look25 (pipe_face,
# pipe_flat): + "T" THEN, "N" NOW. The main's face to the walk is the upper of the line between them, the small bore's
# the lower (its sector's `side`: not a step's face); the main's underside is its ceiling, the bore's top its floor.
PIPE_FACE = {"main": "AJDUM", "bore": "AJDUB"}
PIPE_FLAT = {"main": "AJDUFM", "bore": "AJDUFB"}
ANTEROOM = (-192, 704, 448, 1664)           # THEN's (NOW's coordinates), where Entryway is NOW
SEAMS = (((-128, 704), (-64, 704)), ((320, 1664), (384, 1664)))     # tools/classic.py sews these: never cut
NOTES = []


def setting():
    """AJAR_LOOK25: "mix" (unset or mix: the table MIX), 0, 1, 2 or 3."""
    v = (os.environ.get("AJAR_LOOK25") or "mix").strip()
    if v == "0":
        return 0
    if v == "mix":
        return "mix"
    assert v in ("1", "2", "3"), f"AJAR_LOOK25={v}: unset, mix, 0, 1, 2 or 3"
    return int(v)


def group_of(region, y):
    if region == P.SRC:
        return "spine" if y < 704 else "end"
    return GROUP.get(region)


# =============================================================================================================
# THE PICTURES: (region, a, b (NOW's coordinates: the piece of wall), out (the way the viewer looks at it), kind,
# times ("T" THEN, "N" NOW), params). Kinds: gfx_look25.PICTURES. A picture's index here is its name's number.
# =============================================================================================================
def _stretch(r):
    import map_opendoor as M
    return M.STRETCH[r]


def places():
    import map_opendoor as M
    out = []

    def pic(region, a, b, look_out, kind, times="TN", **params):
        out.append((region, a, b, look_out, kind, times, params))

    # the corridor: a stretch's letter on its wall soon after the door it is entered by from the hall (B's beside the
    # window onto the yard, not over it: map_opendoor.YARD_WINDOWS); a direction plate beside each wing's door (on
    # the corridor's wall, at the mouth's far end from its notice)
    for r, (a, b, look_out) in (
            (P.A, ((-1264, -6496), (-1264, -6368), (-1, 0))), (P.B, ((-1264, -5392), (-1264, -5264), (-1, 0))),
            (P.C, ((-1072, -4336), (-944, -4336), (0, -1))), (P.D, ((-160, -4336), (-32, -4336), (0, -1))),
            (P.E, ((1264, -4096), (1264, -3968), (1, 0))), (P.F, ((1264, -2352), (1264, -2224), (1, 0))),
            (P.G, ((976, -976), (1104, -976), (0, -1))), (P.H, ((-160, -800), (-160, -672), (-1, 0)))):
        pic(r, a, b, look_out, "letter", letter="ABCDEFGH"[P.STRETCHES.index(r)])
    for name, region, a, b, look_out in (
            ("FW1", P.A, (-1264, -6208), (-1264, -6144), (-1, 0)), ("FE2", P.C, (-720, -4336), (-656, -4336), (0, -1)),
            ("FW3", P.D, (224, -4208), (288, -4208), (0, 1)), ("FE3", P.D, (1104, -4336), (1168, -4336), (0, -1)),
            ("FW4", P.E, (1264, -3568), (1264, -3504), (1, 0)), ("FE4", P.F, (1264, -2080), (1264, -2016), (1, 0)),
            ("FST", P.G, (524, -848), (588, -848), (0, 1)), ("FNS", P.G, (224, -976), (288, -976), (0, -1))):
        there = P.FIRE[name][2]
        side = -1 if oriented(a, b, look_out)[1] == b else 1        # the door on the viewer's right: -1
        pic(region, a, b, look_out, "direction", label=M.LABEL[there], side=side)
    pic(P.A, (-1136, -6144), (-1136, -6080), (1, 0), "direction", label="SPECIMENS", side=1)    # E1's doorway THEN
    # a wall newspaper or the machine's schematic every two stretches
    pic(P.B, (-1264, -4656), (-1264, -4528), (-1, 0), "newspaper")
    pic(P.D, (176, -4336), (304, -4336), (0, -1), "schematic")
    pic(P.F, (1264, -1336), (1264, -1208), (1, 0), "newspaper")
    pic(P.H, (-32, -704), (-32, -576), (1, 0), "schematic")
    # H THEN: the machine's cables in a trunk at head height along the west wall, north into D9 (it holds it open)
    y1 = M.STRETCH_BOX[P.H][3]
    pic(P.H, (-160, 176), (-160, 256), (-1, 0), "trunk", times="T", door=False)
    pic(P.H, (-160, 256), (-160, y1), (-1, 0), "trunk", times="T", door="R", plate=("MACHINE", "HALL"))
    # the hall and the porter's lodge
    hb = M.HALL_BOX
    pic(P.HALL, (-1584, hb[3]), (-1456, hb[3]), (0, 1), "directory")
    pic(P.HALL, (-912, hb[3]), (-848, hb[3]), (0, 1), "clock", stopped="15 TO 12")   # (every stopped clock: 11:45)
    pic(P.HALL, (hb[2], -7184), (hb[2], -7120), (1, 0), "plate", lines=("PORTER",), arrow=0)
    pic(P.LODGE, (-480, -7248), (-352, -7248), (0, -1), "passboard")
    # W1 the dispensary
    pic(P.W1, (-1984, -5744), (-1856, -5744), (0, 1), "medicine")
    pic(P.W1, (-1824, -6416), (-1696, -6416), (0, -1), "hatch", bell=True)
    pic(P.W1, (-1696, -6416), (-1632, -6416), (0, -1), "cross")
    # E1 the specimen room
    for x in (-928, -800, -672):
        pic(P.E1, (x, -5744), (x + 128, -5744), (0, 1), "jars", n=x + 1104)
    pic(P.E1, (-416, -6240), (-416, -6112), (1, 0), "jars", n=7)
    pic(P.E1, (-416, -5920), (-416, -5792), (1, 0), "jars", n=8)
    pic(P.E1, (-640, -6288), (-512, -6288), (0, -1), "drawers")
    # E2 the records room, its strongroom
    for x in (-960, -832, -448):
        pic(P.E2, (x, -4352), (x + 128, -4352), (0, 1), "cardindex", n=x + 1088)
    pic(P.E2, (-400, -4976), (-272, -4976), (0, -1), "plate", lines=("RECORDS", "ISSUE"), arrow=0, big=True)
    pic(P.E2, (-560, -4976), (-432, -4976), (0, -1), "strongroom")
    # W3 the stair hall: GROUND at the stair's foot, FIRST at its head
    pic(P.W3, (-160, -4192), (-160, -4128), (-1, 0), "floorplate", lines=("GROUND",), arrow="N", up="FIRST")
    pic(P.W3, (-32, -3600), (-32, -3536), (1, 0), "floorplate", lines=("FIRST",), arrow="N", up=None)
    # E3 the reading rooms
    for x in (1344, 1472, 1600):
        pic(P.E3, (x, -3824), (x + 128, -3824), (0, 1), "bookcase", n=x - 1232)
    pic(P.E3, (2240, -4656), (2240, -4528), (1, 0), "periodicals")
    pic(P.E3, (1408, -4720), (1536, -4720), (0, -1), "plate", lines=("SILENCE",), arrow=0, big=True)
    # W4 the laboratories
    pic(P.W4, (1344, -3184), (1472, -3184), (0, 1), "labcab", n=1)
    pic(P.W4, (1472, -3184), (1600, -3184), (0, 1), "labcab", n=2)
    pic(P.W4, (1728, -3184), (1856, -3184), (0, 1), "console")
    pic(P.W4, (1600, -3700), (1728, -3700), (0, -1), "fume")
    # E4 the canteen
    pic(P.E4, (1536, -2344), (1664, -2344), (0, -1), "serving")
    pic(P.E4, (1664, -2344), (1792, -2344), (0, -1), "menu")
    pic(P.E4, (2240, -2240), (2240, -2176), (1, 0), "clock", stopped="15 TO 12")
    # the stores
    for k, x in enumerate((316, 444, 700, 828)):
        pic(P.ST, (x, -132), (x + 128, -132), (0, 1), "rack", bay=k + 1)
    pic(P.ST, (1004, -760), (1004, -632), (1, 0), "plate", lines=("STORES", "ISSUE"), arrow=0, big=True)
    # the gallery: the doors of offices further on, a notice board in U2's office
    for region, ya, name in ((P.U1, -3184, ("DIRECTOR",)), (P.U2, -2680, ("ACCOUNTS",)),
                             (P.U3, -2180, ("DRAWING", "OFFICE")), (P.U4, -1680, ("TYPING",))):
        pic(region, (-160, ya), (-160, ya + 64), (-1, 0), "office", name=name)
    pic(P.U2, (-400, -2616), (-272, -2616), (0, 1), "noticeboard")
    # the north stair: FIRST at its head, GROUND by the foot of its (THEN's) lower flight
    pic(P.NS, (-32, -1488), (-32, -1424), (1, 0), "floorplate", lines=("FIRST",), arrow="N", up=None)
    pic(P.NS, (480, -992), (608, -992), (0, 1), "floorplate", lines=("GROUND",), arrow="W", up="FIRST")
    # the duct: laid from map_opendoor.DUCT (its u, v: the bore's wall u 0, the main's u 128); the valve stands on
    # the small bore, the two branches hang from the main
    d = M.DUCT
    for u, v, kind, params in ((0, 384, "stencil", dict(lines=("DUCT", "D TO F"))), (d.W, 576, "pipes", dict(n=1)),
                               (0, 1216, "valve", {}), (d.W, 1600, "pipes", dict(n=2))):
        w = 128 if kind == "stencil" else 64
        pic(P.DUCT, d.p(u, v), d.p(u, v + w), d.out(1 if u else -1), kind, **params)
    # the offices of the corridor: a notice board or a cabinet on the wall facing the doorway
    for r, rooms in M.OFFICES.items():
        if r in (P.U2,):
            continue
        for k, (box, (da, db), o) in enumerate(rooms):
            kind = ("cardindex", "noticeboard", "labcab")[(P.STRETCHES + (P.U1, P.U2, P.U3, P.U4)).index(r) % 3]
            cx, cy = (box[0] + box[2]) // 2, (box[1] + box[3]) // 2
            if o[0]:                                     # the doorway in its east or west wall: the far wall
                x = box[0] if o[0] < 0 else box[2]
                pic(r, (x, cy - 64), (x, cy + 64), o, kind, **({"n": k + 1} if kind != "noticeboard" else {}))
            else:
                y = box[1] if o[1] < 0 else box[3]
                pic(r, (cx - 64, y), (cx + 64, y), o, kind, **({"n": k + 1} if kind != "noticeboard" else {}))
    # THEN's anteroom (where Entryway is NOW): the experiment's notice (TODAY) and calendar (the 15th) on the way to
    # the passage, the machine's schematic; the cables from the machine hall's doors in the passage (since part B of
    # the second version, 2026-11-30: the real doors, tools/map_opendoor_machine.py, where the picture of them hung
    # on the west wall before) along the passage's east side, into the anteroom by the mouth's east corner, down its
    # east wall and along its south wall to the throat
    ax0, ay0, ax1, ay1 = ANTEROOM
    pic(None, (64, ay1), (128, ay1), (0, 1), "notice", times="T")
    pic(None, (128, ay1), (192, ay1), (0, 1), "calendar", times="T")
    pic(None, (ax0, 1280), (ax0, 1152), (-1, 0), "schematic", times="T")
    pic(None, (416, 1760), (416, 1728), (1, 0), "trunk", times="T", door="L")        # from the doors (their south jamb)
    pic(None, (416, 1728), (384, 1728), (0, -1), "trunk", times="T", door=False)
    pic(None, (384, 1728), (384, 1664), (1, 0), "trunk", times="T", door=False)
    pic(None, (384, ay1), (ax1, ay1), (0, 1), "trunk", times="T", door=False)
    for ya in range(1664, 704, -128):
        pic(None, (ax1, ya), (ax1, max(704, ya - 128)), (1, 0), "trunk", times="T", door=False)
    for xa in range(448, 0, -128):
        pic(None, (xa, ay0), (max(0, xa - 128), ay0), (0, -1), "trunk", times="T", door=False)
    pic(None, (0, ay0), (-64, ay0), (0, -1), "trunk", times="T", door="R", plate=("FROM THE", "MACHINE"))
    return out


# =============================================================================================================
# THE INSTITUTE'S THINGS: (kind, region, x, y (NOW's), times: "T" THEN always, "W" NOW the wreck while untaken)
# =============================================================================================================
SPRITES = ("bench", "trolley", "screen", "jarstand", "libtrolley", "files", "readtable", "chair", "stool",
           "cylinders", "table1", "table2", "cases", "sacktruck", "coatstand", "drum", "trolley_down", "coat_down",
           "table_down", "tree", "tree_bare", "lamppost", "lamppost_old")
                                             # AJ5Z frames A, B, C ... in this order (gfx_look25.SPRITES)
WRECKS = {"trolley": "trolley_down", "coatstand": "coat_down", "table1": "table_down"}
THINGS = [
    ("bench", P.HALL, -1664, -6748), ("bench", P.HALL, -744, -6748),
    ("trolley", P.W1, -1924, -5848), ("screen", P.W1, -1484, -6348),
    ("jarstand", P.E1, -844, -5948), ("jarstand", P.E1, -584, -6148),
    ("libtrolley", P.E2, -638, -4456), ("files", P.E2, -228, -4906), ("files", P.E2, -968, -4906),
    ("readtable", P.E3, 1592, -4144), ("chair", P.E3, 1532, -4144), ("readtable", P.E3, 1952, -4144),
    ("chair", P.E3, 2012, -4144), ("chair", P.E3, 1592, -4394),
    ("stool", P.W4, 1440, -3290), ("stool", P.W4, 1720, -3290), ("cylinders", P.W4, 2060, -3620),
    ("table1", P.E4, 1532, -1744), ("table2", P.E4, 1792, -1744), ("table1", P.E4, 2052, -1744),
    ("table2", P.E4, 1532, -2044),
    ("cases", P.ST, 892, -772), ("cases", P.ST, 372, -772), ("sacktruck", P.ST, 612, -282),
    ("coatstand", P.U2, -460, -2650), ("coatstand", P.U3, -460, -2160),
    # (the anteroom's cable drum THEN, ("drum", None, 160, 1300), removed 2026-11-30: Vadim, "it doesn't make much
    # sense"; its sprite frame stays in SPRITES so that no other frame is renumbered)
]
# the offices of the corridor: a table and a chair in each (map_opendoor.OFFICES), a coat stand by every second door
def _office_things():
    import map_opendoor as M
    out = []
    for r, rooms in M.OFFICES.items():
        for k, (box, (da, db), o) in enumerate(rooms):
            cx, cy = (box[0] + box[2]) // 2, (box[1] + box[3]) // 2
            out += [("table2" if k % 2 else "table1", r, cx + o[0] * 32, cy + o[1] * 32),
                    ("chair", r, cx + o[0] * 32 - o[1] * 48 + o[0] * 0, cy + o[1] * 32 + o[0] * 48)]
            if k % 2 == 0 and r not in (P.U2, P.U3):
                out.append(("coatstand", r, (da[0] + db[0]) // 2 + o[0] * 40 + abs(o[1]) * 64,
                            (da[1] + db[1]) // 2 + o[1] * 40 + abs(o[0]) * 64))
    return out
# the court: never anyone's but the institute's (its things stand at both times, by no region): THEN two young trees
# in leaf and the lamp posts lit, a bench; NOW the trees bare, the posts rusted and dark (frames *_bare, *_old)
COURT_THINGS = [("tree", 360, -2900), ("tree", 760, -2100), ("lamppost", 160, -2500), ("lamppost", 960, -2500),
                ("lamppost", 560, -3300), ("lamppost", 560, -1900), ("bench", 560, -2620), ("bench", 900, -3900)]
COURT_NOW = {"tree": "tree_bare", "lamppost": "lamppost_old", "bench": "bench"}
WRECK_AT = {("trolley", P.W1), ("coatstand", P.U2), ("table1", P.E4)}       # the three wrecks NOW (by the first)


# =============================================================================================================
# APPLY
# =============================================================================================================
SHIFTS = "0123456789ABCDEF"                 # an alias's shift into its 64, in 4s (AJ5U<part><role><shift>)


class Look:
    """What the build asks gfx_look25 for (lv.LOOKSPEC): pictures, aliases, sprites, Doom's names used."""

    def __init__(self, n):
        self.n = n
        self.groups = dict(MIX) if n == "mix" else {g: (1, n) for g in GROUPS}
        for g, (inst, dl) in self.groups.items():
            assert inst in (0, 1) and dl in (0, 1, 2, 3), (g, inst, dl)
        self.pics = {}              # name -> spec (gfx_look25.picture)
        self.aliases = set()        # AJ5U<part><role><shift>
        self.sprites = set()        # frames of AJ5Z (0 = A)
        self.doom = set()           # Doom's textures and flats named
        self.doom_sprites = set()   # Doom's sprites named
        self.faces = []             # dict(P0, P1, name, kind, w, used)
        self.pipes = set()          # the duct's pipes' faces and flats (PIPE_FACE, PIPE_FLAT names)
        self.problems = []
        self.counts = {}
        self.mods = {}
        self.collect = False
        self.doom_looks = sorted({dl for _, dl in self.groups.values()})

    def module(self, k):
        if k not in self.mods:
            import gfx_look25
            self.mods[k] = gfx_look25.module(k)
        return self.mods[k]


def dress(lv):
    """map_opendoor's last step: the look the build asks for, or nothing (the plain level)."""
    n = setting()
    if n == 0:
        return None
    apply(lv, n)
    return n


def inside(p, box):
    return box[0] <= p[0] <= box[2] and box[1] <= p[1] <= box[3]


def point_in(poly, x, y):
    n = False
    for a, b in zip(poly, poly[1:] + poly[:1]):
        if (a[1] > y) != (b[1] > y) and x < a[0] + (y - a[1]) * (b[0] - a[0]) / (b[1] - a[1]):
            n = not n
    return n


def oriented(a, b, out):
    """(P0, P1) of the wall a-b seen looking `out`: P0 at the viewer's left."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    return (a, b) if dy * -out[0] - dx * -out[1] > 0 else (b, a)


def along(p, a, b):
    """The texture's u at p on a side running a -> b (udmf.side's world position, axis-aligned walls)."""
    if a[1] == b[1]:
        return p[0] if b[0] > a[0] else -p[0]
    return p[1] if b[1] > a[1] else -p[1]


def line_key(p, q):
    if p[1] == q[1]:
        return ("h", p[1])
    if p[0] == q[0]:
        return ("v", p[0])
    return ("s", p, q)


def aji3(name):
    return isinstance(name, str) and len(name) == 6 and name[:3] == "AJI" and name[5] == "3" and name[3:5] in WALL_PARTS


def apply(lv, n):
    import map_opendoor as M
    m = lv.m
    L = Look(n)
    lv.LOOKSPEC = L
    secs, polys = m.sectors, m.polys
    NOTES.clear()

    # --- every sector: its time, region, group --------------------------------------------------------------
    def box(i):
        p = polys[i]
        return (min(q[0] for q in p), min(q[1] for q in p), max(q[0] for q in p), max(q[1] for q in p))
    twin = {}
    for i in range(len(secs)):
        if M.AFTER_X < box(i)[0] < 2976:
            twin[frozenset(polys[i])] = i
    info = {}                                           # i -> (time "N"/"T"/"A", region or None, group or None)
    for i, s in enumerate(secs):
        b = box(i)
        c = ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
        if b[2] < M.AFTER_X:                            # AFTER (the second half): not this look's (map_opendoor_after)
            info[i] = ("A", None, None)
        elif b[0] < 2976:
            r = (s.get("raw") or {}).get("user_leak")
            info[i] = ("N", r, group_of(r, c[1]) if r else None)
        else:
            j = twin.get(frozenset((x - OFF, y) for x, y in polys[i]))
            r = (secs[j].get("raw") or {}).get("user_leak") if j is not None else None
            g = group_of(r, c[1]) if r else ("end" if inside((c[0] - OFF, c[1]), ANTEROOM) else None)
            info[i] = ("T", r, g)

    def sector_at(x, y):
        for i, poly in enumerate(polys):
            if point_in(poly, x + 0.25, y + 0.25):
                return i
        return None

    def doom_of(group):
        return L.groups[group][1] if group else 0

    def inst_of(group):
        return L.groups[group][0] if group else 0

    def look_mod(group):
        return L.module(doom_of(group))

    # the sectors a Doom look dresses: NOW, of a region the leak takes, with a look string of Post Box names; not
    # the doors' leaves and alcoves (AJTRIM), the night room, the stand-in, frames and far sides (not MAP11's walls)
    def plain_look(i):
        s = secs[i]
        raw = s.get("raw") or {}
        t, r, g = info[i]
        if t != "N" or not r or r == P.NIGHT or not raw.get("user_look") or raw.get("user_doom"):
            return False
        return "AJTRIM" not in raw["user_look"] and aji3(s["wall"])
    w3_steps = {i for i, s in enumerate(secs) if info[i][0] == "N" and info[i][1] == P.W3
                and "NUKAGE1" in (s.get("raw") or {}).get("user_look", "")}
    dressed = {i for i in range(len(secs)) if plain_look(i) and i not in w3_steps}

    # --- the pictures (half I) --------------------------------------------------------------------------------
    pictures_by_region = {}                             # region -> [(name NOW, kind, w)]
    for idx, (region, a, b, look_out, kind, times, params) in enumerate(places()):
        g = group_of(region, a[1]) if region else "end"
        if not inst_of(g):
            continue
        for t in times:
            dx = OFF if t == "T" else 0
            A, B = (a[0] + dx, a[1]), (b[0] + dx, b[1])
            P0, P1 = oriented(A, B, look_out)
            w = int(round(math.hypot(P1[0] - P0[0], P1[1] - P0[1])))
            mid = ((P0[0] + P1[0]) / 2 - look_out[0] * 2, (P0[1] + P1[1]) / 2 - look_out[1] * 2)
            si = sector_at(*mid)
            if si is None:
                L.problems.append(f"picture {idx} {kind} {t}: no sector at {mid}")
                continue
            s = secs[si]
            wall = s["wall"]
            if not (isinstance(wall, str) and len(wall) == 6 and wall[:3] == "AJI" and wall[3:5] in WALL_PARTS):
                L.problems.append(f"picture {idx} {kind} {t}: on {wall}")
                continue
            name = f"AJ5Q{idx:03d}{t}"
            m.cut(P0, P1)
            L.faces.append(dict(P0=P0, P1=P1, name=name, kind="pic", w=w, used=False))
            L.pics[name] = dict(pic=kind, time=t, w=w, H=s["ceil"] - s["floor"], z0=s["ceil"], F=s["floor"],
                                C=s["ceil"], shift=0, region=region, group=g, idx=idx, params=params,
                                basespec=None)
            if t == "N":
                pictures_by_region.setdefault(region, []).append((name, kind, w))

    # --- the duct's pipes (half I): painted round, at both times -----------------------------------------------
    pipes = {si: kind for si, kind in getattr(lv, "duct_pipes", {}).items() if inst_of(info[si][2])}
    for si, kind in pipes.items():
        t, s = info[si][0], secs[si]
        if kind == "main":
            s["ctex"] = PIPE_FLAT["main"] + t
        else:
            s["ftex"] = PIPE_FLAT["bore"] + t
            s["side"] = PIPE_FACE["bore"] + t
            L.pipes.add(PIPE_FACE["bore"] + t)
        L.pipes.add(PIPE_FLAT[kind] + t)
    if pipes:
        for a, b in lv.duct_faces["main"]:
            for t, dx in (("N", 0), ("T", OFF)):
                m.line((a[0] + dx, a[1]), (b[0] + dx, b[1]), upper=PIPE_FACE["main"] + t)
                L.pipes.add(PIPE_FACE["main"] + t)
    m.align |= {nm for nm in L.pipes if nm.startswith(tuple(PIPE_FACE.values()))}

    # --- the trims, jambs and panels NOW (half II): pieces of the dressed sectors' one-sided walls -------------
    claimed = {}                                        # line key -> [(lo, hi)] along it: kept as they are
    for key in m.lineprops:
        p1, p2 = tuple(key)
        k = line_key(p1, p2)
        if k[0] == "s":
            continue
        c = 0 if k[0] == "h" else 1
        claimed.setdefault(k, []).append((min(p1[c], p2[c]), max(p1[c], p2[c])))
    for fc in L.faces:
        k = line_key(fc["P0"], fc["P1"])
        c = 0 if k[0] == "h" else 1
        claimed.setdefault(k, []).append((min(fc["P0"][c], fc["P1"][c]), max(fc["P0"][c], fc["P1"][c])))
    for a, b in SEAMS:
        claimed.setdefault(line_key(a, b), []).append((min(a[0], b[0]), max(a[0], b[0])))
    split = m._split()
    edges = {}
    for si, poly in enumerate(split):
        for a, b in zip(poly, poly[1:] + poly[:1]):
            edges[(a, b)] = si
    runs = {}                                           # (line key, direction sign) -> [(lo, hi, si)]
    for (a, b), si in edges.items():
        if (b, a) in edges or si not in dressed:
            continue
        k = line_key(a, b)
        if k[0] == "s":
            continue
        c = 0 if k[0] == "h" else 1
        sgn = 1 if b[c] > a[c] else -1
        runs.setdefault((k, sgn), []).append((min(a[c], b[c]), max(a[c], b[c]), si))
    merged = []                                         # (key, sgn, lo, hi, [(lo, hi, si)])
    for (k, sgn), segs in runs.items():
        segs.sort()
        cur = None
        for seg in segs:
            if cur and abs(cur[1] - seg[0]) < 1e-6:
                cur[1] = seg[1]
                cur[2].append(seg)
            else:
                if cur:
                    merged.append((k, sgn, cur[0], cur[1], cur[2]))
                cur = [seg[0], seg[1], [seg]]
        if cur:
            merged.append((k, sgn, cur[0], cur[1], cur[2]))
    ends = {}
    for k, sgn, lo, hi, segs in merged:
        for t in (lo, hi):
            ends.setdefault(pt_of(k, t), set()).add(k[0])

    openings = []                                       # (point, inward normal, region, along away from it)
    pieces = []                                         # (start, end (in the side's direction), role, si)
    for k, sgn, lo, hi, segs in merged:
        cl = sorted((max(lo, a), min(hi, b)) for a, b in claimed.get(k, ()) if a < hi and b > lo)
        free, pos = [], lo
        for a, b in cl:
            if a > pos:
                free.append((pos, a))
            pos = max(pos, b)
        if pos < hi:
            free.append((pos, hi))
        d = (1, 0) if k[0] == "h" else (0, 1)
        d = (d[0] * sgn, d[1] * sgn)
        inward = (d[1], -d[0])                          # the room is to the right of the side's direction
        for f0, f1 in free:
            if f1 - f0 < 16:
                continue
            spans = []
            for t, inner in ((f0, 1), (f1, -1)):
                if t not in (lo, hi):
                    continue                            # beside a picture, a notice, a lever: nothing more
                corner = len(ends.get(pt_of(k, t), ())) > 1
                wd = min(TRIM_W if corner else JAMB_W, (f1 - f0) // 2) // 8 * 8
                if wd >= 8:
                    spans.append((min(t, t + inner * wd), max(t, t + inner * wd), "T" if corner else "J"))
                if not corner:
                    seg = next(sg for sg in segs if sg[0] <= t <= sg[1])
                    openings.append((pt_of(k, t), inward, info[seg[2]][1], (d[0] * inner * sgn, d[1] * inner * sgn)))
            for kk in range(int(math.floor(f0 / PANEL_EVERY)) - 1, int(math.ceil(f1 / PANEL_EVERY)) + 1):
                a, b = kk * PANEL_EVERY + 96, kk * PANEL_EVERY + 96 + PANEL_W
                if a >= f0 and b <= f1 and all(b + 16 <= s0 or a - 16 >= s1 for s0, s1, _ in spans):
                    spans.append((a, b, "P"))
            for a, b, role in spans:
                seg = next(sg for sg in segs if sg[0] <= (a + b) / 2 <= sg[1])
                p, q = pt_of(k, a), pt_of(k, b)
                if sgn < 0:
                    p, q = q, p
                pieces.append((p, q, role, seg[2]))
    kept = []
    for p, q, role, si in pieces:
        part = secs[si]["wall"][3:5]
        u0 = along(p, p, q) % 64
        if u0 % 4:
            NOTES.append(f"no {role} piece at {p}-{q}: not on the 4s")
            continue
        kept.append((p, q, role, si))
        name = f"AJ5U{part}{role}{SHIFTS[int(u0) // 4]}"
        m.cut(p, q)
        L.faces.append(dict(P0=p, P1=q, name=name, kind="alias", w=int(math.hypot(q[0] - p[0], q[1] - p[1])),
                            used=False, region=info[si][1]))
    L.counts["pieces"] = {r: sum(1 for x in kept if x[2] == r) for r in "TJP"}

    # --- step faces: a dressed sector a little over its lower neighbours wears the step's name as its `side` -----
    low = {}
    for (a, b), si in edges.items():
        o = edges.get((b, a))
        if o is not None and si in dressed:
            rise = secs[si]["floor"] - secs[o]["floor"]
            if rise > 0:
                low.setdefault(si, []).append(rise)
    steps = sorted(si for si, rises in low.items() if max(rises) <= STEP_MAX and si not in pipes)
    region_aliases = {}
    for fc in L.faces:
        if fc["kind"] == "alias":
            region_aliases.setdefault(fc["region"], set()).add(fc["name"])
    for si in steps:
        nm = f"AJ5U{secs[si]['wall'][3:5]}S0"
        secs[si]["side"] = nm
        m.align.add(nm)
        region_aliases.setdefault(info[si][1], set()).add(nm)
    L.counts["steps"] = len(steps)
    for names in region_aliases.values():
        L.aliases |= names

    # --- each dressed sector's look taken: its old pairs, then the look's -------------------------------------------
    looks = {}
    role_key = {"T": "trim", "J": "jamb", "P": "panel", "S": "step"}
    for i in sorted(dressed | w3_steps):
        s = secs[i]
        raw = s["raw"]
        t, r, g = info[i]
        lk = look_mod(g).region(NAME[r])
        if i in w3_steps:                               # W3's pit: its flats and faces as they are, its wall the room's
            pairs = [kv if not kv.startswith("AJSW") else kv.split("=")[0] + "=" + lk["wall"]    # (the stair's walls)
                     for kv in raw["user_look"].split() if not kv.startswith(f"AJI{s['wall'][3:5]}3=")]
            raw["user_look"] = " ".join([f"AJI{s['wall'][3:5]}3={lk['wall']}"] + pairs)
            L.doom.add(lk["wall"])
            continue
        pairs = dict(kv.split("=", 1) for kv in raw["user_look"].split())
        lamp = s["light"] >= M.LIGHT["now"] + 24 or s["ctex"] in ("AJIKQ3", M.DUCT_DEAD)   # (the duct's lamps)
        for part in WALL_PARTS:
            pairs[f"AJI{part}3"] = lk["wall"]
        if M.DUCT_TALL[3] in pairs:                     # the duct's stairwells' wall
            pairs[M.DUCT_TALL[3]] = lk["wall"]
        for nm in getattr(lv, "stair_tex", ()):         # the stairs' walls (map_opendoor.stair_wall): the wall
            if nm in pairs:
                pairs[nm] = lk["wall"]
        for nm in sorted(region_aliases.get(r, ())):
            pairs[nm] = lk[role_key[nm[6]]]
        if isinstance(s["ftex"], str) and s["ftex"].startswith("AJIF"):
            pairs[s["ftex"]] = lk["floor"]
        if isinstance(s["ctex"], str) and (s["ctex"].startswith("AJIK") or s["ctex"] == M.DUCT_DEAD):
            pairs[s["ctex"]] = lk["lamp"] if lamp else lk["ceil"]
        if i in pipes:                                  # the duct's pipes: their faces and flats
            kind = pipes[i]
            pairs[PIPE_FLAT[kind] + "N"] = lk["pipeflat"]
            pairs[PIPE_FACE[kind] + "N"] = lk["pipe"]
        for nm, kind, w in pictures_by_region.get(r, ()):
            pairs[nm] = look_mod(g).picture(NAME[r], kind, w)
        for tex, pt in sorted(lv.notes.get(r, ())):
            pairs[tex] = lk["notice"]
        raw["user_look"] = " ".join(f"{a}={b}" for a, b in pairs.items())
        L.doom |= {v for k, v in pairs.items()}
        looks[raw["user_look"]] = looks.get(raw["user_look"], 0) + 1
    L.counts["looks"] = len(looks)
    L.counts["dressed"] = len(dressed)

    # --- the decor things, after every other thing ------------------------------------------------------------
    before = [(t["x"], t["y"]) for t in m.things]
    inst = 0
    wrecked = set()
    for kind, region, x, y in THINGS + _office_things():
        g = group_of(region, y) if region else "end"
        if not inst_of(g):
            continue
        fr = SPRITES.index(kind)
        m.thing(x + OFF, y, INSTITUTE_T, angle=0, args=(fr, ALWAYS))
        L.sprites.add(fr)
        inst += 1
        if (kind, region) in WRECK_AT and (kind, region) not in wrecked:
            wrecked.add((kind, region))
            fw = SPRITES.index(WRECKS[kind])
            m.thing(x + 24, y + 8, INSTITUTE_T, angle=0, args=(fw, UNTAKEN))
            L.sprites.add(fw)
            inst += 1
    if any(inst for inst, dl in L.groups.values()):
        for kind, x, y in COURT_THINGS:                 # the court's: THEN as they were, NOW as they are, always
            for t, k, dx in (("T", kind, OFF), ("N", COURT_NOW[kind], 0)):
                fr = SPRITES.index(k)
                m.thing(x + dx, y, INSTITUTE_T, angle=0, args=(fr, ALWAYS))
                L.sprites.add(fr)
                inst += 1
    import gfx_look25
    kinds = gfx_look25.doom_kinds()
    spots = region_spots(lv, info, sector_at, openings, before)
    doomt = 0
    for region in sorted(spots):
        g = group_of(region, spots[region]["y"])
        for kind, where, every in look_mod(g).region(NAME[region]).get("things", ()):
            assert kind in kinds, f"{kind}: not in decor25.zs KINDS"
            for x, y in spots[region].get(where, ())[::every]:
                m.thing(x, y, DOOM_T, angle=0, args=(kinds.index(kind), TAKEN))
                L.doom_sprites.add(kind)
                doomt += 1
    L.counts["things"] = (inst, doomt)

    # --- the hook: the faces' textures; NOW's aligned walls by world position mod 256 ---------------------------
    m.line_hook = make_hook(lv, L, info)
    L.collect = True
    m.parts()
    L.collect = False
    L.problems += [f"the face {fc['name']} on {fc['P0']}-{fc['P1']} is on no line" for fc in L.faces if not fc["used"]]
    L.problems += [f"{nm}: no wall under it" for nm, sp in L.pics.items() if not sp["basespec"]]
    assert not L.problems, L.problems[:8]
    check_iwad(L)
    lv.MEASURE_LOOK = (
        f"MAP25: {what(L)}: {len(L.pics)} pictures, pieces cut NOW {L.counts['pieces']} (T trim, J jamb, P panel), "
        f"{L.counts['steps']} step sectors, {len(pipes)} pipe sectors (the duct's, {len(L.pipes)} faces and flats), "
        f"{L.counts['dressed']} sectors dressed in {L.counts['looks']} looks; "
        f"{L.counts['things'][0]} of the Institute's things and {L.counts['things'][1]} of Doom's; "
        f"{len(L.doom)} Doom textures and flats, {len(L.doom_sprites)} Doom sprites")


def pt_of(k, t):
    return (t, k[1]) if k[0] == "h" else (k[1], t)


def what(L):
    if L.n == "mix":
        return "the mix (" + ", ".join(f"{g} {a}/{b}" for g, (a, b) in L.groups.items()) + ", Institute/Doom)"
    return f"look {L.n} (the Institute and Doom look {L.n})"


def region_spots(lv, info, sector_at, openings, before):
    """Where Doom's things may stand in each region: corners (40 in from each corner of its rooms; none in a box
    under 192 wide, a corridor: 40 in is the middle of its walk), walls (every
    256, 32 out), jambs (beside each door and frame, 40 out and 28 aside), centre; each in a sector of that region,
    none within 40 of a thing of the plain level."""
    import map_opendoor as M
    boxes = {r: M.rooms_of(r) for r in P.REGIONS if M.rooms_of(r)}
    secs = lv.m.sectors

    def ok(x, y, region):
        i = sector_at(x, y)
        if i is None or info[i][1] != region or info[i][0] != "N":
            return False
        s = secs[i]
        if s["ceil"] - s["floor"] < 96 or (s.get("raw") or {}).get("user_doom"):
            return False
        if M.NECK[0] <= x <= M.NECK[2] and M.NECK[1] <= y <= M.NECK[3]:
            return False            # (the neck to Entryway, open NOW since 2026-12-05: a walk 64 wide, nothing in it)
        return all(abs(x - a) > 40 or abs(y - b) > 40 for a, b in before)
    out = {}
    for region, bxs in boxes.items():
        d = out.setdefault(region, dict(corners=[], walls=[], jambs=[], centre=[], y=(bxs[0][1] + bxs[0][3]) / 2))
        for x0, y0, x1, y1 in bxs:
            for x, y in ((x0 + 40, y0 + 40), (x1 - 40, y0 + 40), (x1 - 40, y1 - 40), (x0 + 40, y1 - 40)):
                if min(x1 - x0, y1 - y0) >= 192 and ok(x, y, region):
                    d["corners"].append((x, y))
            for side in range(4):
                if side % 2 == 0:
                    yy = y0 + 32 if side == 0 else y1 - 32
                    for x in range(int(math.ceil((x0 + 128) / 256)) * 256, int(x1) - 96, 256):
                        if ok(x, yy, region):
                            d["walls"].append((x, yy))
                else:
                    xx = x1 - 32 if side == 1 else x0 + 32
                    for y in range(int(math.ceil((y0 + 128) / 256)) * 256, int(y1) - 96, 256):
                        if ok(xx, y, region):
                            d["walls"].append((xx, y))
            c = ((x0 + x1) // 2, (y0 + y1) // 2)
            if ok(*c, region):
                d["centre"].append(c)
    for (px, py), inward, region, away in openings:
        if region not in out:
            continue
        if M.NECK[0] <= px <= M.NECK[2] and M.NECK[1] < py < M.NECK[3]:
            continue                # (the neck's walls either side of the red skull's door NOW, since 2026-12-05,
                                    # shut since that evening: its leaf is Doom's, not dressed, so they end beside it; no jamb spot
                                    # there, so the spots and the things stand as before, the TLP2 lamp at (376, 1732))
        x, y = px + inward[0] * 40 + away[0] * 28, py + inward[1] * 40 + away[1] * 28
        if ok(x, y, region) and all(abs(x - a) > 48 or abs(y - b) > 48 for a, b in out[region]["jambs"]):
            out[region]["jambs"].append((x, y))
    return out


def make_hook(lv, L, info):
    """udmf's line hook: a picture's face gets its texture (its start at the face's start; the plain wall under it
    recorded for its painter), a piece its alias (its start at the piece's start: the alias is the Post Box wall
    shifted by the piece's place, so that it draws as before); NOW's other walls of MAP11's Post Box (and the steps'
    aliases) laid by world position (udmf's m.align, modulo 64) are laid modulo 256 instead, which draws them as
    before and runs Doom's wider textures on."""
    m = lv.m
    secs = m.sectors
    index = {}
    for fc in L.faces:
        index.setdefault(line_key(fc["P0"], fc["P1"]), []).append(fc)
    import look24

    def find(p, q):
        for fc in index.get(line_key(p, q), ()):
            P0, P1 = fc["P0"], fc["P1"]
            d = (P1[0] - P0[0], P1[1] - P0[1])
            ln = math.hypot(*d)
            u = (d[0] / ln, d[1] / ln)
            if (q[0] - p[0]) * u[0] + (q[1] - p[1]) * u[1] <= 0:
                continue
            t1 = (p[0] - P0[0]) * u[0] + (p[1] - P0[1]) * u[1]
            t2 = (q[0] - P0[0]) * u[0] + (q[1] - P0[1]) * u[1]
            if -0.01 <= t1 and t2 <= ln + 0.01:
                return fc, t1
        return None, 0

    def laid(name):
        return aji3(name) or (isinstance(name, str) and name.startswith("AJ5U") and name.endswith("S0"))

    def hook(ld, sides, a, b, si, other, given):
        both = [(sides[ld["sidefront"]], si, a, b)]
        if other is not None:
            both.append((sides[ld["sideback"]], other, b, a))
        for sd, f, p, q in both:
            F = secs[f]
            if other is None:
                fc, t1 = find(p, q)
                if fc is not None:
                    fc["used"] = True
                    tex = sd.get("texturemiddle")
                    if fc["kind"] == "pic":
                        spec = L.pics[fc["name"]]
                        if L.collect:
                            rec = look24.plain_under(sd, "texturemiddle", "mid", ld, F, None, t1)
                            if "bad" in rec:
                                L.problems.append(f"{fc['name']}: on {rec['bad']} at {p}-{q}")
                            elif spec["basespec"] is None:
                                spec["basespec"] = dict(rec, plain=True)
                            elif dict(spec["basespec"], plain=None) != dict(rec, plain=None):
                                L.problems.append(f"{fc['name']}: the wall under it differs at {p}-{q}: {rec}, "
                                                  f"{spec['basespec']}")
                            if F["ceil"] != spec["C"] or F["floor"] != spec["F"]:
                                L.problems.append(f"{fc['name']}: its pieces' heights differ at {p}-{q}")
                            if ld.get("dontpegbottom"):
                                L.problems.append(f"{fc['name']}: on a lower-unpegged line at {p}-{q}")
                        sd["texturemiddle"] = fc["name"]
                        sd.pop("offsety_mid", None)     # (a lifted room's too, the duct's main: the picture is
                                                        # its room's height from its ceiling, and the wall under
                                                        # it was taken with its offsets: plain_under)
                    else:
                        if not aji3(tex) or tex[3:5] != fc["name"][4:6]:
                            L.problems.append(f"the piece {fc['name']} on {tex} at {p}-{q}")
                            continue
                        sd["texturemiddle"] = fc["name"]
                    if t1 > 0.01:
                        sd["offsetx_mid"] = round(t1, 3)
                    else:
                        sd.pop("offsetx_mid", None)
                    continue
            if info.get(f, ("T",))[0] != "N" or (p[0] != q[0] and p[1] != q[1]):
                continue
            u = along(p, p, q) % 256
            for part, key in (("top", "texturetop"), ("mid", "texturemiddle"), ("bottom", "texturebottom")):
                have = float(sd.get("offsetx_" + part, 0)) + float(sd.get("offsetx", 0))
                if laid(sd.get(key)) and not any(k.startswith("scale") for k in sd) and (have - u) % 64 == 0:
                    if u:
                        sd["offsetx_" + part] = float(u)
                    else:
                        sd.pop("offsetx_" + part, None)
    return hook


# =============================================================================================================
# THE IWAD: every Doom name a look uses is one doom2.wad has (when it is there: tools/classic.py's run, and the
# build's when build.sh mounts it)
# =============================================================================================================
IWAD = os.environ.get("AJAR_IWAD", "/iwad/doom2.wad")


def iwad_names(path):
    import struct
    with open(path, "rb") as f:
        data = f.read()
    kind, n, at = struct.unpack_from("<4sii", data, 0)
    d = [(data[at + 16 * i + 8:at + 16 * i + 16].rstrip(b"\0").decode("latin1").upper(),
          *struct.unpack_from("<ii", data, at + 16 * i)) for i in range(n)]
    lump = {nm: (p, s) for nm, p, s in d}
    tex = set()
    for tl in ("TEXTURE1", "TEXTURE2"):
        if tl in lump:
            p, s = lump[tl]
            k = struct.unpack_from("<i", data, p)[0]
            for o in struct.unpack_from(f"<{k}i", data, p + 4):
                tex.add(data[p + o:p + o + 8].rstrip(b"\0").decode("latin1").upper())
    flats, sprites, mode = set(), set(), None
    for nm, p, s in d:
        if nm in ("F_START", "FF_START", "S_START", "SS_START"):
            mode = nm[0] if nm[0] != "F" or nm == "F_START" else "F"
            mode = "F" if "F" in nm[:2] else "S"
            continue
        if nm in ("F_END", "FF_END", "S_END", "SS_END"):
            mode = None
            continue
        if mode == "F":
            flats.add(nm)
        elif mode == "S":
            sprites.add(nm[:4])
    return tex, flats, sprites


def check_iwad(L):
    if not os.path.exists(IWAD):
        NOTES.append(f"the Doom names not checked: no IWAD at {IWAD}")
        return
    tex, flats, sprites = iwad_names(IWAD)
    bad = sorted(nm for nm in L.doom if nm not in tex and nm not in flats)
    bad += sorted(f"sprite {nm}" for nm in L.doom_sprites if nm not in sprites)
    assert not bad, f"MAP25's look names what doom2.wad does not have: {bad}"
    NOTES.append(f"the Doom names checked against {IWAD}: {len(L.doom)} textures and flats, "
                 f"{len(L.doom_sprites)} sprites")


def mapinfo(L):
    """build.py's MAPINFO edit: MAP25's PrecacheTextures with the look's Doom names added (they are swapped in at
    run time and must be loaded with the level, as the plain level's are)."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "..", "src", "mapinfo.txt")) as f:
        text = f.read()
    at = text.index('\nmap MAP25 "')
    block = text[at:text.index("\n}", at)]
    line = next(ln for ln in block.split("\n") if ln.strip().startswith("PrecacheTextures"))
    old = re.findall(r'"([^"]+)"', line)
    names = sorted(set(old) | {n for n in L.doom if not n.startswith("AJ")})
    return {line.strip(): "PrecacheTextures = " + ", ".join(f'"{n}"' for n in names)}
