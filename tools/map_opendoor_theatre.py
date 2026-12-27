"""MAP25, second version: the theatre THEN, YELLOW and the machine's second key (PLAN.md, "MAP25, second version, part
A: YELLOW's trip to the theatre (2026-11-30)", "MAP25: the porter's door and the stage (2026-11-30)", "MAP25: the
theatre without notices (2026-11-30)" and, what stands now, "MAP25: the field trials room and the crew's job
(2026-11-30)"). tools/map_opendoor.py calls build(lv) once the Institute is laid.

The story. The town of parts 1 and 2 was the Institute's field trial of doors (PLAN.md, "The story, as it is played",
line 1). THEN the trials room is where the jobs of that programme go out from: a row of the Institute's test doorways,
one to each site of the town, only the theatre's switched on; door leaves waiting on a rack, a tag on each with its
site's emblem; a table model of the town, the theatre's lamp lit. The theatre's job is half done: the fitting crew
is out on it, in the theatre's lighting booth, where they have fitted frame 145 and left YELLOW leaning beside it,
their coats, their flask, their toolbox and, on it, the machine's second key (signed out from the porter's key board,
whose empty hook carries a card with the theatre's masks). Nothing explains it, and nobody is there:
  * the Institute THEN: the porter's door, a service doorway in the lodge's east wall (PORTER_DOOR); behind it the
    turnstile, a 48 gap between two steel pedestals with brass rails to the walls on either side, the gap a squeeze
    (line id 500: empty hands only, both ways); behind that the trials room (TRIALS). In its north wall the row of
    test doorways (ROW, SITES), the theatre's the third: portal A (ajarmap.doorway 1, line ids 151 here, 251 in the
    booth), lit; the others dark and shut (a dark panel in the surround, or a dust sheet over the opening; the
    mouth blocks). In its east wall the arrivals gate, portal B's end (GATE: its mouth line 152; 252 in the office
    room), a plain service gate (PLAN.md "MAP25: the arrivals gate (2026-11-30)"). The rack of leaves (RACK,
    LEAVES_ON_RACK: sprites behind a rail, AjarTrialsLeaf), the town model on its table (TABLE, MODEL), a trolley,
    a workbench with a mug, a clipboard on a hook. NOW the lodge's wall there shows the door boarded up (AJ6TN;
    taken, Doom's wall), nothing behind it. The lodge's wall THEN carries the porter's key board (KEY_BOARD).
  * both portals go one way. A by a sill: its booth end is SILL above the booth's floor, in the booth's north wall
    (PORTAL_A), so the player steps down from it into the booth and cannot climb back (64 up; no jumping in the game);
    the booth's ceiling is raised THEN (BOOTH_CEIL) to take the doorway's height over the sill. B by a dark pane
    (arrivals_gate, GATE): a line portal of the office room's end alone onto the gate's mouth, which has none of its
    own; from the room the gate shows the pane, from the theatre to the room only (both ways, the room would lead to
    the theatre's ground without YELLOW ever hung).
  * the theatre THEN: a part of MAP03 (ajarmap.excerpt, MAP03's own look) at MAP03 + (DX, DY), east of everything
    else, peaceful (no monster; of MAP03's things only its lamps and, since 2026-12-05, the cloakroom's backpack:
    BACKPACK_AT), a new theatre: no door in it is nailed
    up (excerpt's nailed=False: a door whose room is left out is its own face, shut and whole), and none of MAP03's
    framed pictures of colour doors is on its walls (the Institute's later doing). Two excerpts, each from a copy of
    MAP03 holding only the rooms that come (SOURCE): the front of house (the foyer, the cloakroom by its door, the
    manager's office behind its open door, the bar by its opening, the circle up its stairs from the bar, the way into
    the stalls, the stalls, the pit, the stage and the flies over it, the backstage corridor off the stage and the
    green room) from the foyer, and the upper house (the gods, the booth through its door, the window; the bridge, its
    landing and the nook) from the gods. Changed from MAP03 in the copy (REPLACE): the office's door standing open
    (OFFICE_DOOR); the booth's ceiling
    raised; the trap is shut (the room under the stage and the grate block are stage floor at 64, the stage's boards),
    four rehearsal steps cross the pit on the aisle's line, the stage is dark (STAGE_LIGHT) but for a pool of light
    round the ghost light (POOL), and two masking legs (LEGS: curtain flats, solid to the stage's ceiling, 96 in front
    of its back wall) stand on it. The cloakroom's door and MAP03's bolted door 303 at the foot of the circle's stairs
    are ordinary doors (DOORS); the dressing rooms' doors and the star's are shut faces, their rooms not built; GREEN's
    far side in the flies is a dead recess (its door's face, no line id, no portal) and the nook no secret. MAP03's
    frames 101, 104 and 106 are plain wall. The flies, the bridge, the landing and the nook are scenery, seen from
    below: nothing leads up to them (in MAP03 only doors lead there, and THEN those doors are not hung yet). PLAN.md
    "MAP25: the theatre's cut rooms (built 2026-12-02)".
  * the Institute's in the theatre THEN, and nothing else of it: portal A's end in the booth; portal B's in the office
    room's north wall, where MAP03 has frame 106; the booth's frame (line id 145, THEN only: no frame at its spot NOW,
    so a door hung there leaves no old door and joins no region), its surround fresh plaster and new timber, and
    YELLOW's far side in the gods (line id 204, THEN only); the crew's things in the booth (CREW): YELLOW leaning
    beside its frame, the toolbox with the machine's second key on it (HALL_KEY_AT, HALL_KEY_T), a flask and a mug,
    tools by the frame, a dust sheet, two coats on hooks.
  * the booth's door to the gods does not open THEN, from either side: from inside USE says "Locked.", from the gods
    "Bolted on the far side." (AjarTheatre, src/zscript/theatre25.zs).
A door cannot be put down, the turnstile refuses it, and the booth's only way out is YELLOW hung in its frame 145 and
walked through to the gods; YELLOW taken down again leaves the player in the booth with it in hand, and only hung
again lets him out. So YELLOW hangs in 145 whenever the player is anywhere but the booth, once he has been there, and
the key leaves the booth only through it. The puzzle (tools/puzzle25.py theatre_check): the porter's door with empty
hands, portal A into the booth, the key from the toolbox, YELLOW into 145, through it into the gods, their drop to
the stalls, the foyer, the office's door, portal B, the trials room, the turnstile, home. The stage is not on the way.
The trip is required: the machine hall's doors THEN take the key (ledger25.zs AjarLedgerSay), and the experiment
needs the hall THEN.
"""
import ajarmap
import ajarthen
import map_hinges3
from ajarmap import PINK, YELLOW, far_id
from udmf import Map, rect

DX, DY = 10240, 0                   # the theatre THEN: MAP03 moved by this (a multiple of 64; THEN's Institute ends at x 8528)
FRAMES = {"booth": 145}             # the theatre's one frame (outside 101..118, 121..138, 190..192)
YELLOW_FAR = far_id(YELLOW)         # 204: its far side in the gods, THEN only (then.zs FarAt: no copy at 224, its own)
LINE_A, LINE_B = 1, 2               # the portals: 150 + n the Institute's end (the trials room), 250 + n the theatre's
BOOTH_TAG = 945                     # the booth's door's leaf (shut for good THEN)
THEATRE_T = 20236                   # AjarTheatre (src/zscript/theatre25.zs): args[0] 0 the watcher, 1 the bolt's voice
BOLT_TID = 946                      #   (from the gods), 2 the lock's (from inside)
WATCH_TID = 947
LOCK_TID = 948
HALL_KEY_T = 20237                  # AjarHallKey (theatre25.zs): the machine's second key
PROP_T, LEAF_T, LAMP_T = 20238, 20239, 20240    # AjarTrialsProp, AjarTrialsLeaf (a wall sprite), AjarTrialsLamp (lit):
                                    # scenery only (theatre25.zs), args[0] the frame of sprite AJQT (PROPS)
# (frames 15 to 18, P to S, are MAP03's rusted toolbox and MAP05's things: gfx_seenearly.py)
PROPS = dict(toolbox=0, flask=1, tools=2, sheet=3, trolley=4, bench=5, bus=6, lamp=7, lamp_lit=8,
             leaf_green=9, leaf_violet=10, leaf_pink=11, leaf_blue=12)

# MAP03's rooms that come (map_hinges3.m's sector numbers), in two excerpts (one would leave rooms of the gods behind:
# excerpt's scenery stops at their rows of seats). FRONT_KEEP, walked from the foyer: the foyer 0-35, the way into
# the stalls 36, the cloakroom 39-40 behind its door 41 (an ordinary door THEN), the office 42-47 with its desk and
# its door 48 (REPLACE: open), the bar 51-85 by its opening 86, the stalls 87-163, the pit 166-167, the stage 168-169
# and its lip 170-171, the room under it 172 and the grate block 177 (both shut: REPLACE), the backstage corridor's
# opening off the stage 178, the corridor 179-181, the dressing rooms' doors 184, 187 and the star's 200 (they stay
# behind: shut faces, their rooms not built), the green room 201-209 by its opening 210, the circle 211-219, its
# stairs 222-229 and the door at their foot into the bar 230 (MAP03's bolted door 303: an ordinary door THEN), the
# flies 254 (scenery) and GREEN's far side in them 255-256 (a dead recess: no line id, no portal). UPPER_KEEP, walked
# from the gods: the gods 231-245, the booth 248-249 and its door 252 (walked through: made an ordinary door for the
# walk, then shut for good), the window 253; the bridge 257, its landing 258 and the nook 259 come as scenery (the
# nook no secret). PLAN.md "MAP25: the theatre's cut rooms (built 2026-12-02)".
STAGE_KEEP = {168, 169, 170, 171, 172, 177, 254}
GREEN_FAR = {255, 256}               # GREEN's far side in the flies, x 1440..1504 on y -192: its recess and stub, dead
OFFICE_KEEP = set(range(42, 49))
CLOAK_KEEP = {39, 40, 41}
BAR_KEEP = set(range(51, 87))
CIRCLE_KEEP = set(range(211, 220)) | set(range(222, 231))
BACK_KEEP = {178, 179, 180, 181, 184, 187, 200} | set(range(201, 211))
FRONT_KEEP = (set(range(0, 37)) | CLOAK_KEEP | OFFICE_KEEP | BAR_KEEP | set(range(87, 164)) | {166, 167} | STAGE_KEEP
              | GREEN_FAR | CIRCLE_KEEP | BACK_KEEP)
LEAVES = {184, 187, 200}             # the dressing rooms' doors and the star's: shut faces (plain: no lock plate)
BOOTH_KEEP = {248, 249}
NOOK = 259
UPPER_KEEP = set(range(231, 246)) | BOOTH_KEEP | {252, 253, 257, 258, NOOK}
GODS_AT = (-224, 448)
ALL_KEPT = FRONT_KEEP | UPPER_KEEP
# the theatre's ordinary doors THEN (a, c, d, b: a-b the mouth on one side, c-d on the other; USE from both sides,
# they shut by themselves): the cloakroom's (MAP03's room door) and the one at the foot of the circle's stairs (MAP03's
# bolted door 303)
CLOAK_DOOR = ((-640, 1196), (-656, 1196), (-656, 1260), (-640, 1260))
STAIRS_DOOR = ((352, 1360), (352, 1344), (416, 1344), (416, 1360))
DOORS = (CLOAK_DOOR, STAIRS_DOOR)
DESK = (-384, 1760, -320, 1888)      # the office's desk (MAP03's, at 32): back THEN
# the bag nobody came back for (MAP03's cloakroom, map_hinges3: a backpack at (-840, 1320)), there THEN too, as in
# MAP10's and MAP22's theatres (2026-12-05, Vadim from play: "it's always here on other maps"); the one pick-up of
# the theatre THEN (PLAN.md, "MAP25: the yellow door NOW, the cloakroom's backpack, AFTER one storey and its frames old")
BACKPACK_T, BACKPACK_AT = 8, (-840, 1320)
# MAP03's own mapcheck problems in the cut rooms, mended THEN by the least (2026-12-02): the strip behind the bar's
# counter (32 wide, y 1648..1680) is the counter's, at its height (BAR_BACK); the sofa's ends in the green room (32 deep
# pockets beside the wall) its arms, at its back's height (SOFA_ARMS); three lamps 4 off the wall they touched (NUDGE)
BAR_BACK = (60, 65, 70, 75)          # behind the counter 59, 64, 69, 74
SOFA_ARMS = (204, 206, 207, 209)     # either end of the sofa 205 (seat) and 208 (back)
NUDGE = {(1168, 1072): (1168, 1068), (616, 1072): (616, 1068), (728, 1072): (728, 1068)}   # MAP03's: the corridor's
                                     # candle, the circle's two torches
PICTURES = ("AJ3P", "AJPA", "AJPB")  # MAP03's framed pictures of colour doors (ajarmap.picture): not THEN

# MAP03's coordinates
FOYER_AT = (-200, 1352)             # where the excerpt is walked from
PIT_EAST = 1152
TREADS = (1024, 1152)               # the rehearsal steps over the pit, on the aisle's line (y AISLE), 32 deep each
AISLE = (416, 480)
TREAD_Z = (16, 32, 48, 64)
STAGE_LIGHT = 120                   # the stage THEN: no show, the working lights off (MAP03: 200)
POOL = (1344, 224, 1792, 416)       # the ghost light's pool on the stage, to its back wall (seen from the booth's window)
POOL_LIGHT = 200                    # (248 while the key lay in it; now the ghost light's own)
WARM = 0xFFDCA8
LEGS = [(1680, 704, 1696, 832), (1680, 0, 1696, 192)]   # the masking legs, 96 in front of the back wall, full height
# (the north leg 704..832 since 2026-12-02: to 896 it stood in the backstage corridor's opening, x 1536..1728, and left a
# slot 32 wide behind it into the opening; 64 shorter, the way round its free end into the opening is 64 wide)
GHOST = (1472, 320)                 # the ghost light (MAP03's standing lamp, ajarmap.SCENERY_T), centre stage
LAMP = 2028
OFFICE = (-384, 1696, -128, 1952)   # MAP03's manager's office: THEN as MAP03's, its desk (DESK) in it
OFFICE_DOOR = 48                    # its door (MAP03's leaf, x -288..-224, y 1680..1696): open, the foyer's door
OPEN_CEIL = 96                      # (the opening; over it the foyer's wall and the door's architrave, AJ3D<look>F)
PORTAL_B = ((-288, 1952), (-224, 1952))      # portal B's theatre end, where MAP03 has frame 106 (out north)
BOOTH = (-720, 320, -464, 576)
BOOTH_CEIL = 400                    # THEN (MAP03: 336): over the sill, the doorway's 96
GODS = 224
SILL = GODS + 64                    # portal A's end: its floor over the booth's (no way back up)
PORTAL_A = ((-608, 576), (-544, 576))        # in the booth's north wall (out north)
YELLOW_AT = (-696, 536)             # YELLOW leans in the booth beside its frame (x -720, y 416..480), facing east
BOOTH_DOOR = ((-464, 416), (-448, 416), (-448, 480), (-464, 480))   # MAP03's bolted leaf
# the crew's job in the booth (MAP03's coordinates): what they left. The toolbox just east of portal A's line, the
# machine's second key on its lid (HALL_KEY_Z over the booth's floor: AjarHallKey has no gravity)
CREW = [("toolbox", (-520, 400)), ("flask", (-548, 388)), ("tools", (-692, 392)), ("sheet", (-640, 346))]
HALL_KEY_AT = (-520, 404)                    # on the lid, off portal A's line (x -576): not taken in passing
HALL_KEY_Z = 12
FRAME_JAMBS = (((-720, 384), (-720, 416)), ((-720, 480), (-720, 512)))   # fresh plaster either side of 145's mouth
COATS = ((-592, 320), (-656, 320))  # the coats on hooks, on the booth's south wall (out south: the wall seen from inside)

# the Institute's (NOW's coordinates; built THEN by the THEN copy)
PORTER_DOOR = ((-160, -7232), (-160, -7168))     # the service doorway in the lodge's east wall (out east), 16 deep
STRIP = (-144, -7312, -80, -7104)                # west of the turnstile, LOW high
LOW = 160
STILE = -80                                     # the turnstile's line: rails, the two pedestals, the gap (a squeeze)
GAP = (-7224, -7176)                             # 48, opposite the doorway
POSTS = [(STILE, -7240, STILE + 16, GAP[0]), (STILE, GAP[1], STILE + 16, -7160)]   # the pedestals, east of the line
POST_Z = 56
# the trials room: the Institute's THEN look (the lodge's walls, LA), TRIALS_CEIL high so that its walls show whole
TRIALS = (-80, -7648, 848, -7008)
TRIALS_CEIL = 256
TRIALS_LIGHT = 208
# the row of test doorways in its north wall, one a site of the town of parts 1 and 2 (PLAN.md, "MAP25: the field
# trials room and the crew's job"): (site, the map it is, its state). The theatre's is portal A; "sheet" a dust sheet
# over the opening, "dark" a dark panel in the surround. MAP01's cell at the west end, the least finished (its emblem
# a card pinned up, no lamp, a sheet over it: an idea for MAP30's end, not designed).
SITES = [("cell", "MAP01", "sheet"), ("hotel", "MAP02", "dark"), ("theatre", "MAP03", "portal"),
         ("station", "MAP05", "dark"), ("museum", "MAP06", "dark"), ("observatory", "MAP07", "sheet")]
ROW_Y = TRIALS[3]
ROW = [(32 + 128 * k, 96 + 128 * k) for k in range(len(SITES))]   # each opening, x1..x2 (64): the theatre's 288..352
JAMB = 16                                        # stone either side of each opening on the room's face
BAY_DEEP = 16                                    # a dark doorway's recess (as ajarmap.recess's DEPTH): nothing behind
LOBBY_A = ((ROW[2][0], ROW_Y), (ROW[2][1], ROW_Y))   # portal A's Institute end, in the row (out north)
assert SITES[2][0] == "theatre"
# the arrivals gate (PLAN.md, "MAP25: the arrivals gate (2026-11-30)"): portal B's end, in the room's east wall apart
# from the row, where every field site comes home to (the row is departures). One way by a dark pane, no sill: portal B
# is no doorway of the door code (no frame, no door thing) but a line portal of the office's end alone (line id 252,
# its target the gate's mouth GATE_ID, 152, which has no portal of its own: a plain two-sided line, not blocking).
# Walked through from the office, the player comes out of the mouth's front into the room, facing the room; seen from
# the office, the view is the room's from the mouth. From the room the mouth is an opening GATE_DEEP deep, its back a
# wall showing the pane (GATE_TEX pane): nothing passes, nothing of the office shows, USE does nothing (no special).
# The opening is deeper than the player is wide (radius 16), so that one just come out is clear of the pane: only the
# mouth's line is under him, and it blocks nothing.
GATE = ((TRIALS[2], -7296), (TRIALS[2], -7360))  # its mouth, north end first (out east, into the wall)
GATE_ID = 150 + LINE_B                           # 152
GATE_DEEP = 24
GATE_LIGHT = 176
# Its look, the plain service gate (Vadim's pick of three, 2026-11-30): a steel frame GATE_JAMB a side, the opening
# lined with steel, the six lamps as studs along the lintel (the row's sites in its order and their colours, the
# theatre's alone lit), an enamel plate beside it with an arrow coming out of a doorway into the room (PLATE_AT).
GATE_JAMB = 8
GATE_TEX = dict(pane="AJ6QGP", over="AJ6QGO", left="AJ6QGL", right="AJ6QGR", side="AJ6QGW", flat="AJ6QGC",
                plate="AJ6QGA")
PLATE_AT = ((TRIALS[2], -7280), (TRIALS[2], -7248))   # the plate's piece of wall beside the gate (north of it)
LIT_A = 232                                      # portal A's recess (the others 176 as ajarmap's; the dark ones DARK_BAY)
DARK_BAY = 112
# PINK's store THEN (PLAN.md, "PINK's store THEN, a rough version to play"): the room PINK opens onto in MAP03 to MAP06,
# the crew's issue store no. 6, east of the trials room behind the wall they share (48 thick); not turned, not mirrored.
# Its opening's shutter (a long cause, 0 up at the start, 1 down; its thing AjarStoreShutter, theatre25.zs) is worked
# by the handle on the trials room's side alone. PINK's far side is in the same wall: no PINK door is in MAP25, so it
# shows its shut face for good. Its stub is STORE_STUB deep, not 48: nothing ever goes through, and 16 + 48 would come
# out in the trials room.
STORE_AT = (896, -7264)                          # its south-west corner (the early maps' (4000, 0))
STORE_STUB = 8
STORE_LIGHT = 200
STORE_WAY = tuple(STORE_AT[1] + v for v in ajarmap.STORE_WAY)      # y -7232..-7136
STORE_UP = ajarmap.STORE_WAY_H - 8               # the shutter up: its bottom rail in sight under the opening's head
STORE_T, STORE_TID, STORE_TAG = 20921, 955, 956
STORE_HANDLE = ((TRIALS[2], -7064), (TRIALS[2], -7128))   # on the trials room's east wall, 8 north of the opening
# (steel, the shutter's; handle, the wall behind the switch box, its twin AJ6QSLU with the arm's shadow down; under, the bar's)
STORE_TEX = dict(steel="AJ6QSF", six="AJ6QN6", handle="AJ6QSL", under="AJSFU")
STORE_HANDLE_PART = 6                            # the switch box, a model (AjarStorePart: 6 its arm up, 7 down; the shutter sets it)
# its goods, on the bench and the crates of ajarmap.store_fit (the store's own coordinates): the launchers before the boxes
STORE_GOODS = [(2003, (409, 152)), (2003, (409, 232)),               # rocket launchers
               (2046, (416, 123)), (2046, (416, 169)), (2046, (416, 215)), (2046, (416, 261)),     # boxes of rockets
               (2019, (424, 360)), (2018, (376, 360)),               # megaarmor, green armour
               (2048, (412, 32)), (2048, (430, 18)), (2049, (364, 32)), (2049, (384, 18))]         # bullets, shells
# the rack of leaves waiting to go out, on a timber plinth behind a brass rail along the south wall: scenery (sprites)
RACK = (176, -7648, 528, -7584)
RACK_Z = 8
LEAVES_ON_RACK = [("leaf_green", "hotel", 232, 86), ("leaf_violet", "station", 312, 95), ("leaf_pink", "museum", 392, 84),
                  ("leaf_blue", "observatory", 472, 97)]    # (sprite, its tag's site, x, angle); at y -7624 / -7618
# the town model: a low table (blocked all round: no standing on it), the plan on its top (AJ6QM, 256 x 256, the table
# its rows 64..256), a block for each site of the row with its emblem on its roof, a lamp at each, the theatre's lit,
# the bus line painted, a small bus on it at the square
TABLE = (256, -7424, 512, -7232)
TABLE_Z = 16
MODEL = {"cell": ((288, -7296), 10), "hotel": ((320, -7392), 18), "theatre": ((384, -7296), 16),
         "station": ((480, -7360), 10), "museum": ((416, -7392), 12), "observatory": ((448, -7264), 24)}
BUS_AT = (392, -7340)
# ordinary life: a trolley of fittings by the rack, a workbench with a mug in the south-east corner, a clipboard on a
# hook on the west wall south of the turnstile
LIFE = [("trolley", (112, -7570), 90), ("bench", (776, -7600), 90)]
CLIPBOARD = ((-80, -7440), (-80, -7376))
# the porter's key board THEN, on the lodge's south wall where the loans book was (scenery: no special)
KEY_BOARD = ((-224, -7248), (-352, -7248))       # (out south; seen from inside its left end is the east one)

NOW_DOOR = "AJ6TN"                  # the lodge's service door NOW, boarded up (64 x 160 on the lodge's wall)
TEX = dict(rail="AJ6TR", post="AJ6TS", panel="AJ6QP", sheet="AJ6QS", sheet1="AJ6QS1", table="AJ6QT", plan="AJ6QM",
           board="AJ6QK", clip="AJ6QC", coats="AJ6QH", fresh0="AJ6QF0", fresh1="AJ6QF1", fresh_up="AJ6QF2")


def emblem_tex(k):
    """The wall over the k-th doorway of the row (its plate) and its jambs: AJ6QE<k>, AJ6QJ<k>L, AJ6QJ<k>R."""
    return f"AJ6QE{k}", f"AJ6QJ{k}L", f"AJ6QJ{k}R"



def T(p):
    return (p[0] + DX, p[1] + DY)


def _on_seg(p, a, b):
    if (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]):
        return False
    return min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])


def _split(box, hole):
    """box less hole (both x1, y1, x2, y2): the rectangles round it, then hole's part in box (or None)."""
    x1, y1, x2, y2 = box
    hx1, hy1, hx2, hy2 = max(x1, hole[0]), max(y1, hole[1]), min(x2, hole[2]), min(y2, hole[3])
    if hx1 >= hx2 or hy1 >= hy2:
        return [box], None
    out = [r for r in ((x1, y1, x2, hy1), (x1, hy2, x2, y2), (x1, hy1, hx1, hy2), (hx2, hy1, x2, hy2))
           if r[2] > r[0] and r[3] > r[1]]
    return out, (hx1, hy1, hx2, hy2)


def replaced():
    """What the copy of MAP03 has in place of some of its sectors: {sector number: [(polygon, sector), ...]}. The
    office's door open (the office as MAP03's, its desk too); the booth's ceiling raised; the trap shut
    (the room under the stage, the grate block: stage floor in the stage's boards); the pit cut by the rehearsal steps
    (north and south of them the pit as it was, each half entered by its own step from the stalls); the stage dark but
    for the ghost light's pool, its masking legs standing on it."""
    src = map_hinges3.m
    S = src.sectors
    out = {}
    # the office as MAP03's (2026-12-02: its desk back, clear of the open door, portal B and MODE=9's way to it)
    desk = next(i for i in OFFICE_KEEP if src.polys[i] == rect(*DESK) or sorted(src.polys[i]) == sorted(rect(*DESK)))
    assert S[desk]["floor"] == 32 and DESK[2] < PORTAL_B[0][0] and DESK[2] < -288
    # its door, standing open: the opening OPEN_CEIL high, the leaf's face (its plain one, no lock plate) over it
    leaf = S[OFFICE_DOOR]
    assert leaf["floor"] == leaf["ceil"] == 0
    out[OFFICE_DOOR] = [(src.polys[OFFICE_DOOR], dict(leaf, ceil=OPEN_CEIL, wall=ajarmap.PLAIN.get(leaf["wall"], leaf["wall"])))]
    # the bar's counter to the wall, the sofa's arms (mapcheck: no slot 32 wide)
    for i in BAR_BACK:
        assert S[i]["floor"] == 0 and S[i - 1]["floor"] == 40 and src.polys[i][0][0] == src.polys[i - 1][0][0], i
        out[i] = [(src.polys[i], dict(S[i - 1]))]
    for i in SOFA_ARMS:
        assert S[i]["floor"] == map_hinges3.STAGE and S[208]["floor"] == map_hinges3.STAGE + 40
        out[i] = [(src.polys[i], dict(S[208]))]
    # the booth: taller THEN (portal A's sill and doorway in its north wall)
    for i in BOOTH_KEEP:
        assert S[i]["floor"] == GODS and S[i]["ceil"] < BOOTH_CEIL
        out[i] = [(src.polys[i], dict(S[i], ceil=BOOTH_CEIL))]
    # the stage: shut, dark
    dark = dict(S[168], id=0, special=0, light=STAGE_LIGHT)
    out[172] = [(rect(1168, 640, 1424, 896), dark)]
    out[177] = [(rect(1152, 736, 1168, 800), dark)]
    for i in (170, 171):
        out[i] = [(src.polys[i], dict(S[i], light=STAGE_LIGHT))]
    y1, y2 = AISLE
    x0, x1 = TREADS
    wood = dict(ftex="AJWOOD", side="AJWOOD")      # map_hinges3.WOOD
    for i, (a, b) in ((166, (1024, 1056)), (167, (1056, 1152))):
        out[i] = [(rect(a, 0, b, y1), dict(S[i])), (rect(a, y2, b, 896), dict(S[i]))]
    for k, z in enumerate(TREAD_Z):
        a = x0 + 32 * k
        pit = 166 if a < 1056 else 167
        out[pit].append((rect(a, y1, a + 32, y2), dict(S[pit], floor=z, light=165, **wood)))
    assert x0 + 32 * len(TREAD_Z) == x1 == PIT_EAST and TREAD_Z[-1] == map_hinges3.STAGE
    # the masking legs: curtain flats standing on the stage, solid to its ceiling (a sector with its floor there);
    # the ghost light's pool
    for i in (168, 169):
        box = (min(p[0] for p in src.polys[i]), min(p[1] for p in src.polys[i]),
               max(p[0] for p in src.polys[i]), max(p[1] for p in src.polys[i]))
        stage = dict(S[i], light=STAGE_LIGHT, id=0, special=0)
        pool = dict(stage, light=POOL_LIGHT, color=WARM)
        leg = dict(stage, floor=S[i]["ceil"], side=S[i]["wall"])
        pieces, legs = [box], []
        for g in LEGS:
            nxt = []
            for r in pieces:
                rest, cut = _split(r, g)
                nxt += rest
                if cut:
                    legs.append(cut)
            pieces = nxt
        out[i] = [(rect(*r), leg) for r in legs]
        for r in pieces:
            rest, cut = _split(r, POOL)
            out[i] += [(rect(*q), dict(stage)) for q in rest] + ([(rect(*cut), dict(pool))] if cut else [])
    return out


def source(keep, leaves=(), doors=(), replace=None):
    """MAP03 holding only the rooms `keep` (map_hinges3.m's sector numbers): their lines' properties and cuts on
    their edges alone, without MAP03's pictures of colour doors (PICTURES: the Institute's later doing). `leaves`: door
    leaves that stay behind, without any properties (no USE: excerpt shows them shut, by the leaf's own wall). `doors`:
    leaves (a, c, d, b) made ordinary doors (special 12 both sides: excerpt walks through them and brings them; the
    booth's, so that the booth comes as ground with the gods, the cloakroom's and the circle's stairs' door; build()
    then gives each its own lines). A far side's portal line (GREEN's in the flies) comes dead: its door's face only,
    no line id, no portal. `replace`: replaced()'s, sectors that stand changed in the copy."""
    src = map_hinges3.m
    replace = replace or {}
    s = Map()
    s.align = set(src.align)
    for i in sorted(keep):
        for poly, sec in replace.get(i, [(src.polys[i], src.sectors[i])]):
            s.polys.append(list(poly))
            s.sectors.append(dict(sec))
    edges = [(p[k], p[(k + 1) % len(p)]) for p in s.polys for k in range(len(p))]
    leaf_edges = [(p[k], p[(k + 1) % len(p)]) for i in leaves for p in [src.polys[i]] for k in range(len(p))]

    def kept(key):
        a, b = tuple(key)
        if any(_on_seg(a, u, v) and _on_seg(b, u, v) for u, v in edges):
            return True
        # a straight line along several kept edges end to end (MAP03's railings along the stalls' north wall, cut
        # by the circle's and the stalls' sectors)
        if a[0] != b[0] and a[1] != b[1]:
            return False
        ax = 0 if a[1] == b[1] else 1
        lo, hi = sorted((a[ax], b[ax]))
        at = lo
        for s0, s1 in sorted((min(u[ax], v[ax]), max(u[ax], v[ax])) for u, v in edges
                             if u[1 - ax] == v[1 - ax] == a[1 - ax] and u[ax] != v[ax]):
            if s0 > at:
                break
            at = max(at, s1)
        return at >= hi

    def sides(key):
        """MAP03's sectors along the line `key` (sharing more than a point of it)."""
        a, b = tuple(key)
        out = set()
        for i, p in enumerate(src.polys):
            for k in range(len(p)):
                u, v = p[k], p[(k + 1) % len(p)]
                if (v[0] - u[0]) * (a[1] - u[1]) - (v[1] - u[1]) * (a[0] - u[0]) or \
                        (v[0] - u[0]) * (b[1] - u[1]) - (v[1] - u[1]) * (b[0] - u[0]):
                    continue
                ax = 0 if u[0] != v[0] else 1
                lo, hi = max(min(a[ax], b[ax]), min(u[ax], v[ax])), min(max(a[ax], b[ax]), max(u[ax], v[ax]))
                if hi > lo:
                    out.add(i)
        return out

    for key, p in src.lineprops.items():
        if not kept(key):
            continue
        a, b = tuple(key)
        if any(_on_seg(a, u, v) and _on_seg(b, u, v) for u, v in leaf_edges):
            continue
        if not sides(key) <= ALL_KEPT:             # where the excerpt ends: the room's own wall (not a railing)
            continue
        if str(p.get("mid", "")).startswith(PICTURES):
            continue                               # a picture of a door: the foyer's own wall THEN
        if p.get("special") == 156:                # a far side: dead, its door's face and nothing else
            p = {k: p[k] for k in ("mid",) if k in p}
        s.lineprops[key] = dict(p)
    for a, c, d, b in doors:
        for p, q in ((a, b), (c, d)):
            s.lineprops[frozenset((p, q))] = dict(special=12, args=(0, 24, 105), playeruse=True, exact=True)
    s.cuts = {c for c in src.cuts if any(_on_seg(c, u, v) for u, v in edges)}
    s.things = list(src.things)
    return s


def build(lv):
    m, t = lv.m, lv.t
    first_sector, first_thing = len(m.sectors), len(m.things)
    _clear_of(m, first_sector)
    # --- the theatre THEN: MAP03's part, new (nothing nailed up) -----------------------------------------------------
    rep = replaced()
    places = ajarmap.excerpt(m, source(FRONT_KEEP, LEAVES, DOORS, replace=rep), FOYER_AT, DX, DY, nailed=False)
    places += ajarmap.excerpt(m, source(UPPER_KEEP, doors=[BOOTH_DOOR], replace=rep), GODS_AT, DX, DY, nailed=False)
    assert not places, places                      # (no working recess came along: GREEN's far side is dead)
    m.things[first_thing:] = [th for th in m.things[first_thing:] if th["type"] in ajarmap.SCENERY_T]
    for th in m.things[first_thing:]:
        at = NUDGE.get((th["x"] - DX, th["y"] - DY))
        if at:
            th["x"], th["y"] = T(at)
    assert sum(1 for th in m.things[first_thing:] if (th["x"] - DX, th["y"] - DY) in NUDGE.values()) == len(NUDGE)
    m.thing(*T(BACKPACK_AT), BACKPACK_T)           # the cloakroom's bag, as MAP03's
    lv.theatre_sectors = (first_sector, len(m.sectors))
    _cut_rooms(m, first_sector)
    # the office's door, open: over the opening the foyer's wall and the door's architrave (its face laid from the
    # foyer's ceiling), the office's own wall on its side
    d = OFFICE_DOOR
    (ax, ay), (bx, by) = (-288, 1680), (-224, 1680)
    face = ajarmap.PLAIN.get(map_hinges3.m.sectors[d]["wall"], map_hinges3.m.sectors[d]["wall"])
    m.line(T((ax, ay)), T((bx, by)), upper=face, dontpegtop=True)
    m.line(T((ax, ay + 16)), T((bx, by + 16)), upper=map_hinges3.SIDE.get("wall", "AJWALL"), dontpegtop=True)
    # the ghost light, centre stage, in its pool (the theatre's own: nothing lies by it)
    assert LAMP in ajarmap.SCENERY_T
    m.thing(*T(GHOST), LAMP)
    # the booth's door to the gods (MAP03's leaf, brought by the excerpt as an ordinary door for the walk): shut for
    # good THEN; USE: from inside the lock's voice ("Locked."), from the gods the bolt's
    a, c, d, b = (T(p) for p in BOOTH_DOOR)        # a-b on the booth's side (x -464), c-d on the gods' (x -448)
    leaf = _leaf(m, first_sector, BOOTH_DOOR)
    m.sectors[leaf]["id"] = BOOTH_TAG
    m.line(a, b, special=130, args=(LOCK_TID,), playeruse=True, repeatspecial=True, exact=True, back=leaf)
    m.line(c, d, special=130, args=(BOLT_TID,), playeruse=True, repeatspecial=True, exact=True, back=leaf)
    m.thing(*T((-424, 448)), THEATRE_T, id=BOLT_TID, args=(1, BOOTH_TAG))
    m.thing(*T((-500, 448)), THEATRE_T, id=LOCK_TID, args=(2, BOOTH_TAG))
    m.thing(*T((-600, 400)), THEATRE_T, id=WATCH_TID, args=(0, FRAMES["booth"]))
    # the booth's frame, YELLOW's far side in the gods; YELLOW leaning beside its frame
    t.used(FRAMES["booth"], "the theatre's frame (the booth)")
    ajarmap.recess(m, T((-720, 416)), T((-720, 480)), (-1, 0), GODS, FRAMES["booth"], YELLOW_FAR,
                   plate="jamb")                # (over its mouth the fresh plaster, not MAP03's steel)
    t.used(YELLOW_FAR, "YELLOW's far side (the theatre's gods, THEN)")
    ajarmap.recess(m, T((-256, 768)), T((-192, 768)), (0, 1), GODS, YELLOW_FAR, FRAMES["booth"], far_colour=YELLOW)
    ajarmap.door(m, YELLOW, *T(YELLOW_AT), angle=0)
    # the crew's job, half done: the frame's surround just fitted (fresh plaster, new timber), their things, the
    # machine's second key on the toolbox's lid
    for (p, q), tex in zip(FRAME_JAMBS, (TEX["fresh0"], TEX["fresh1"])):
        m.cut(T(p), T(q))
        m.line(T(p), T(q), mid=tex)
    m.line(T((-720, 416)), T((-720, 480)), upper=TEX["fresh_up"], dontpegtop=True)
    p, q = COATS
    m.cut(T(p), T(q))
    m.line(T(p), T(q), mid=TEX["coats"])
    for what, at in CREW:
        m.thing(*T(at), PROP_T, angle=90, args=(PROPS[what],))
    m.thing(*T(HALL_KEY_AT), HALL_KEY_T, height=HALL_KEY_Z)
    # --- the Institute THEN: the porter's door, the turnstile, the trials room; NOW the door boarded up -----------
    trials_room(lv)
    d1, d2 = PORTER_DOOR
    t.now.cut(d1, d2)
    t.now.line(d1, d2, mid=NOW_DOOR, exact=True)
    lv.notes.setdefault(_lodge(), set()).add((NOW_DOOR, "LA"))      # taken, Doom's wall (notice_looks)
    _clear_of(m, first_sector, check=True)
    lv.theatre_more = len(m.sectors) - lv.theatre_sectors[1]


def _leaf(m, first, door):
    """The sector (from `first` on) of the leaf whose corners are `door` (MAP03's coordinates)."""
    xs, ys = [T(p)[0] for p in door], [T(p)[1] for p in door]
    box = (min(xs), min(ys), max(xs), max(ys))
    return next(i for i in range(first, len(m.sectors)) if m.sectors[i]["floor"] == m.sectors[i]["ceil"]
                and (min(p[0] for p in m.polys[i]), min(p[1] for p in m.polys[i]),
                     max(p[0] for p in m.polys[i]), max(p[1] for p in m.polys[i])) == box)


def _cut_rooms(m, first):
    """The rooms MAP25's theatre THEN first left out (2026-12-02): its two ordinary doors given their own lines
    (source() copies the lines with MAP03's sector numbers in back=, and excerpt drops one that is not the line's),
    as ajarmap.roomdoor lays them: USE from both sides, shut by themselves; and what must hold of them: GREEN's far
    side and the nook geometry only, nothing of MAP03's that is not scenery."""
    for door in DOORS:
        leaf = _leaf(m, first, door)
        a, c, d, b = (T(p) for p in door)
        for p, q in ((a, b), (c, d)):
            m.line(p, q, special=12, args=(0, 24, 150), playeruse=True, monsteruse=True, repeatspecial=True, exact=True,
                   back=leaf)
    secs = range(first, len(m.sectors))
    assert not any(m.sectors[i].get("special") or m.sectors[i].get("id") for i in secs)   # no secret, no tag
    far = [i for i in secs if sorted(m.polys[i]) == sorted(T(p) for p in map_hinges3.m.polys[255])]
    nook = [i for i in secs if sorted(m.polys[i]) == sorted(T(p) for p in map_hinges3.m.polys[NOOK])]
    assert len(far) == 1 and len(nook) == 1, (far, nook)
    dead = frozenset(T(p) for p in ((1440, -208), (1504, -208)))
    assert not {"special", "id", "args"} & set(m.lineprops.get(dead, {})), m.lineprops.get(dead)


def trials_room(lv):
    """THEN: the porter's door, the turnstile, the trials room (its row of test doorways, portal A among them, portal
    B's end, the rack, the town model, a trolley, a workbench, a clipboard); the porter's key board in the lodge."""
    m, t = lv.m, lv.t
    then = t.then
    LA, FA, KA = (then.tex(_part(n)) for n in ("LA", "FA", "KA"))
    d1, d2 = PORTER_DOOR
    trim = dict(wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    then.room((d1[0], d1[1], d1[0] + 16, d2[1]), floor=0, ceil=128, light=200, **trim)
    then.room(STRIP, floor=0, ceil=LOW, light=200, wall=LA, ftex=FA, ctex=KA)
    # the room, its pedestals, the table and its model, the rack's plinth (ajarmap.shaped: later pieces win)
    feats = [(p, dict(floor=POST_Z, side=TEX["post"], ftex="AJTRIMF")) for p in POSTS]
    feats.append((TABLE, dict(floor=TABLE_Z, ftex=TEX["plan"], side=TEX["table"])))
    for k, (site, _, _) in enumerate(SITES):
        (x, y), h = MODEL[site]
        lit = site == "theatre"
        feats.append(((x, y, x + 32, y + 32), dict(floor=TABLE_Z + h, ftex=f"AJ6QB{k}", side=f"AJ6QW{k}",
                                                   light=248 if lit else TRIALS_LIGHT, color=WARM if lit else None)))
    feats.append((RACK, dict(floor=RACK_Z, ftex="AJTRIMF", side="AJTRIM")))
    shift = lambda r: (r[0] + then.dx, r[1] + then.dy, r[2] + then.dx, r[3] + then.dy)
    ajarmap.shaped(m, shift(TRIALS), [(shift(r), c) for r, c in feats], floor=0, ceil=TRIALS_CEIL,
                   light=TRIALS_LIGHT, wall=LA, ftex=FA, ctex=KA)
    x0, y0, x1, y1 = STRIP
    for ya, yb in ((y0, POSTS[0][1]), (POSTS[1][3], y1)):     # the brass rails, the walls to the pedestals
        then.line((STILE, ya), (STILE, yb), mid=TEX["rail"], midboth=True, blocking=True, dontpegbottom=True)
    then.line((STILE, GAP[0]), (STILE, GAP[1]), id=ajarmap.SQUEEZE, blockmonsters=True)
    # the table: nobody stands on it (16 is a step: blocked all round)
    tx0, ty0, tx1, ty1 = TABLE
    for p, q in (((tx0, ty0), (tx1, ty0)), ((tx1, ty0), (tx1, ty1)), ((tx1, ty1), (tx0, ty1)), ((tx0, ty1), (tx0, ty0))):
        then.line(p, q, blocking=True)
    # the rack: a brass rail round its plinth's open sides
    rx0, ry0, rx1, ry1 = RACK
    for p, q in (((rx0, ry1), (rx1, ry1)), ((rx0, ry0), (rx0, ry1)), ((rx1, ry0), (rx1, ry1))):
        then.line(p, q, mid=TEX["rail"], midboth=True, blocking=True, dontpegbottom=True)
    # the row of test doorways: portal A the theatre's (ajarmap.doorway, its booth end over a sill), the rest dark
    for k, ((site, _, state), (x1, x2)) in enumerate(zip(SITES, ROW)):
        over, left, right = emblem_tex(k)
        a, b = (x1, ROW_Y), (x2, ROW_Y)
        if state == "portal":
            n0 = len(m.sectors)
            ajarmap.doorway(m, LINE_A, then.P(a), then.P(b), (0, 1), 0, T(PORTAL_A[0]), T(PORTAL_A[1]), (0, 1), SILL)
            m.sectors[n0]["light"] = LIT_A                  # its recess at this end, lit
            m.sectors[n0]["color"] = WARM
        else:
            then.room((x1, ROW_Y, x2, ROW_Y + BAY_DEEP), floor=0, ceil=ajarmap.DOOR_H, light=DARK_BAY,
                      wall="AJARCH", ftex="AJARCHF", ctex="AJARCHF")
            then.line((x1, ROW_Y + BAY_DEEP), (x2, ROW_Y + BAY_DEEP), mid=TEX["panel"])
            sheet = dict(mid=TEX["sheet1" if site == "cell" else "sheet"]) if state == "sheet" else {}
            then.line(a, b, blocking=True, **sheet)
        then.line(a, b, upper=over, dontpegtop=True)
        for p, q, tex in (((x1 - JAMB, ROW_Y), a, left), (b, (x2 + JAMB, ROW_Y), right)):
            then.cut(p, q)
            then.line(p, q, mid=tex)
    arrivals_gate(lv)
    issue_store(lv)
    # the rack's leaves, the model's lamps and its bus, ordinary life
    for what, site, x, angle in LEAVES_ON_RACK:
        then.thing(x, -7624 + (6 if angle > 90 else 0), LEAF_T, angle=angle, args=(PROPS[what],))
    for site, ((x, y), h) in MODEL.items():
        lit = site == "theatre"
        then.thing(x + 16, y - 6, LAMP_T if lit else PROP_T, angle=270, args=(PROPS["lamp_lit" if lit else "lamp"],))
    then.thing(*BUS_AT, PROP_T, angle=270, args=(PROPS["bus"],))
    for what, (x, y), angle in LIFE:
        then.thing(x, y, PROP_T, angle=angle, args=(PROPS[what],))
    p, q = CLIPBOARD
    then.cut(p, q)
    then.line(p, q, mid=TEX["clip"])
    # the porter's key board on the lodge's south wall (scenery: USE does nothing)
    p, q = KEY_BOARD
    then.cut(p, q)
    then.line(p, q, mid=TEX["board"])


def arrivals_gate(lv):
    """Portal B, one way: the office's end a line portal to the gate's mouth (which has none of its own); the gate in
    the trials room's east wall, its pane at the back; its steel frame and the plate beside it."""
    m, then = lv.m, lv.t.then
    g = GATE_TEX
    # the office's end, as the doorway's far end was (ajarmap.recess: its opening, the stub behind the portal line),
    # with no blank face on its portal line: it is never shut, nothing hangs there
    p1, p2 = T(PORTAL_B[0]), T(PORTAL_B[1])
    ajarmap.recess(m, p1, p2, (0, 1), 0, 250 + LINE_B, GATE_ID, arch="far")
    m.line((p1[0], p1[1] + ajarmap.DEPTH), (p2[0], p2[1] + ajarmap.DEPTH), mid=None)
    # the gate: its opening, the pane at its back (a wall), the mouth the arrival (no portal, no special, not blocking)
    (gx, gn), (_, gs) = GATE
    side = dict(wall=g["side"], ftex=g["flat"], ctex=g["flat"], light=GATE_LIGHT)
    then.room((gx, gs, gx + GATE_DEEP, gn), floor=0, ceil=ajarmap.DOOR_H, **side)
    then.line((gx + GATE_DEEP, gn), (gx + GATE_DEEP, gs), mid=g["pane"])
    then.line((gx, gn), (gx, gs), id=GATE_ID, upper=g["over"], dontpegtop=True)
    # the steel frame's face either side, on the room's east wall; the plate beside it
    for p, q, tex in (((gx, gn + GATE_JAMB), (gx, gn), g["left"]), ((gx, gs), (gx, gs - GATE_JAMB), g["right"]),
                      (PLATE_AT[0], PLATE_AT[1], g["plate"])):
        then.cut(p, q)
        then.line(p, q, mid=tex)


def issue_store(lv):
    """PINK's store THEN: the room, PINK's far side, the opening from the trials room with its shutter, its handle, its
    number on both faces, the goods."""
    m, t = lv.m, lv.t
    then = t.then
    sx, sy = STORE_AT
    at = lambda x, y: then.P((sx + x, sy + y))
    ajarmap.store_fit(m, *at(0, 0), False, light=STORE_LIGHT)
    far = far_id(PINK) + ajarthen.THEN_ID
    t.used(far, "PINK's far side (the store, THEN)")
    ajarmap.recess(m, at(0, 160), at(0, 224), (-1, 0), 0, far, YELLOW_FAR, far_colour=PINK, stub=STORE_STUB)
    # the opening: the trials room's side of it, the shutter STORE_BACK from the store's face, the store's side
    x0, x1, (y1, y2), high = TRIALS[2], sx, STORE_WAY, ajarmap.STORE_WAY_H
    s2 = x1 - ajarmap.STORE_BACK
    s1 = s2 - 8
    trim = dict(wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF", light=STORE_LIGHT)
    then.room((x0, y1, s1, y2), ceil=high, **trim)
    then.room((s1, y1, s2, y2), ceil=STORE_UP, id=STORE_TAG, raw=ajarthen.heights(ceils=(STORE_UP, 0), hold=True),
              **dict(trim, wall=STORE_TEX["steel"], side="AJTRIM", ctex=STORE_TEX["under"]))
    then.room((s2, y1, x1, y2), ceil=high, **trim)
    for y in (y1, y2):                              # the shutter's channels
        then.line((s1, y), (s2, y), mid="AJTRIM", dontpegbottom=True)
    # (exact: the trials room's pieces cut its wall, the picture runs on over them)
    then.line((x0, y1), (x0, y2), upper=STORE_TEX["six"], dontpegtop=True, exact=True)
    then.line((x1, y1), (x1, y2), upper=ajarmap.STORE_SIX, dontpegtop=True, exact=True)
    then.thing(sx + 224, sy + 192, STORE_T, id=STORE_TID, args=(2, STORE_TAG))
    a, b = STORE_HANDLE
    then.cut(a, b)
    then.line(a, b, special=130, args=(STORE_TID,), playeruse=True, repeatspecial=True, mid=STORE_TEX["handle"], exact=True)
    then.thing(a[0] - 1, (a[1] + b[1]) // 2, ajarmap.STORE_PART_T, angle=180, args=(STORE_HANDLE_PART,))
    for what, (x, y) in STORE_GOODS:
        then.thing(sx + x, sy + y, what, angle=180)


def measure(lv):
    a, b = lv.theatre_sectors
    xs = [p[0] for poly in lv.m.polys[a:b] for p in poly]
    return [f"    MAP25 the theatre THEN (MAP03 + {DX}, x {min(xs)}..{max(xs)}): {b - a} sectors of MAP03's (the office "
            f"behind its open door, its desk; the cloakroom by its door, the bar by its opening, the circle by its "
            f"stairs and the door at their foot (ordinary doors), the backstage corridor and the green room, the "
            f"dressing rooms' doors shut faces; GREEN's far side in the flies a dead recess, the nook no secret; the "
            f"booth {BOOTH_CEIL} high; the stage's trap shut, {len(TREAD_Z)} steps over the "
            f"pit, the stage dark but the ghost light's pool), {lv.theatre_more} more for its frame, the portals, the "
            f"porter's door, the turnstile, the trials room and the key board; one frame, "
            + ", ".join(f"{n} ({k})" for k, n in FRAMES.items()) + f", YELLOW's far side {YELLOW_FAR} (the gods); the "
            f"trials room's row of {len(SITES)} test doorways (" + ", ".join(f"{s} {m} {st}" for s, m, st in SITES)
            + f"), portal A doorway {150 + LINE_A}/{250 + LINE_A} into the booth over a sill {SILL - GODS} high (one way), "
            f"portal B a line portal {250 + LINE_B} of the office room's alone onto the arrivals gate's mouth {GATE_ID} "
            f"(one way: a pane {GATE_DEEP} behind it); {len(LEAVES_ON_RACK)} leaves on the rack (scenery), the town model on its table; a squeeze at the "
            f"turnstile; the booth's door shut for good; the machine's second key on the crew's toolbox in the booth; "
            f"nothing nailed up, no sign"]


def _part(name):
    from ajarthen import Part
    return Part(name)


def _lodge():
    import puzzle25
    return puzzle25.LODGE


def _clear_of(m, first, check=False):
    """Before: nothing is where the theatre goes (x 9000 and on). After: what was built here (from `first`) overlaps
    nothing that was there before (by boxes; touching is not overlapping: the porter's doorway touches the lodge)."""
    if not check:
        for poly in m.polys[:first]:
            assert all(p[0] < 9000 for p in poly), poly
        return
    def box(poly):
        xs, ys = [p[0] for p in poly], [p[1] for p in poly]
        return min(xs), min(ys), max(xs), max(ys)
    old = [box(p) for p in m.polys[:first]]
    for poly in m.polys[first:]:
        b = box(poly)
        if b[0] >= 9000:
            continue
        for o in old:
            assert not (b[0] < o[2] and b[2] > o[0] and b[1] < o[3] and b[3] > o[1]), (b, o)
