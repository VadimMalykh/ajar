"""MAP30's end, as parts a map calls (PLAN.md, "MAP30 'As You Were': the level as designed for its first version",
"The end", "The ids"; "MAP30's end as one piece (the LOOP lab, second shape), as built"). Nothing is built at import.

The lab LOOP (tools/map_loop.py) builds the whole end with these and a stand-in piece of street; MAP30
(tools/map_asyouwere.py) calls the same, with the old hall 192 further east (x 2688: RED's far side's stub behind the
safe deposit's front; behind it the joints into the theatre and the hotel AFTER and a passage of Doom's stone to the
breach, tools/places30.py) and the other places as LOOP's, and
lists the same handlers (src/mapinfo.txt: LOOP's "AjarThenHandler", "AjarFlood", "AjarLoop", and the leak's). The rules are src/zscript/loop.zs (AjarLoop: the breach, Seize, the
rescue, RED off the frame, the capsule, the night room, the mouth, the step) and src/zscript/flood.zs (AjarFlood: the
flood, started by AjarLoop). Both find their places by the line ids and thing ids below, not by these coordinates.

The map is one of the times' rules: ajarthen.Times(m, off=(0, 8192), at=<a point of NOW>, before=True, old=True,
after=True, after_open=True); NOW's band is centred on `at`, AFTER's lies 8192 south of it. The places:

  true_map01(m)        NOW, at MAP01's own place: MAP01's cell (frame 101) and hall, pit, ledge and gallery
                       (map_hinges1.cell, .borrowed(whole=False)), MAP01's company and things, its BLUE and GREEN leaning
                       as MAP01 has them; its YELLOW is left out (the pit's frame 103 stays empty: a second hung YELLOW
                       would contend with the town's for a far side, and from the hall's floor west of THE END's line the
                       pit's frame cannot be seen). BLUE's and YELLOW's far sides keep their look with ids no door opens
                       and no time copies (TRUE_IDS: 2696, 2698, as OLD_IDS's; 212 + 2 x 20 was a bus doorway's id in
                       MAP30), MAP01's GREEN leans on the gallery with no far side. RED's far side in the hall is 201, as
                       MAP01's. The cell's south wall has the mouth's
                       target in its middle (CELL_SOUTH, two-sided with a nook: loop.zs makes it a wall once he is
                       clear of it).
  old_hall(m, dx, dy)  AFTER: MAP01's hall, pit, ledge, gallery and vault with MAP01's (0, 0) at (dx, dy), no
                       company, none of MAP01's doors, none of its pick-ups in the hall or on the gallery; the frames
                       113 (the hall's, in its south wall) and 114 (the pit's), none in the gallery's west bay: the
                       breach is there (breach()). GREEN hangs in 113 from the start, an old door of forty years
                       (rusted: "Rusted to its frame. Forty years.", then.zs OldOpenWords) open onto its far side in
                       the vault, 263. RED's far side in the hall's west wall is 261: RED hung AFTER opens there (then.zs
                       FarAt: far_id + 3 x THEN_ID). BLUE's and YELLOW's far sides, ids no door opens (OLD_IDS), are
                       shut faces forty years old as GREEN (loop.zs OLD_LOOKS: AJDQn, the surround AJTRnQ), and USE at
                       either says GREEN's words (OLD_FACES; Vadim, 2026-12-19). On the gallery a box of shells and two clips. The place itself is a ruin of Doom's
                       with MAP01's hall left in it (ruin(); PLAN.md, "MAP30: the old hall AFTER, a ruin of Doom's with
                       MAP01's hall left in it"): MAP01's hall forty years old toward RED in the west, Doom's stone
                       from the east, the roof down over the pit's south half with the sky through it, its rubble a
                       mound of terraces across the pit (the way out of the pit, up to the hall and to the ledge), the
                       gallery's east end broken off onto a heap that leads nowhere.
  breach(m, dx, dy)    (old_hall's) the gallery's west bay torn out: a squeeze 48 wide (ajarmap.squeeze: empty hands,
                       no monster) through the 16 of the hall's west wall at the gallery's floor (160), its mouth on
                       the street's side at x dx - 16, its line on the gallery's side BREACH, its sector BREACH_TAG
                       (Doom's stone: loop.zs brings its floor up once he is on the gallery). The street (a
                       landing at 160 against the mouth) is the map's.
  old_cell(m, dx, dy)  AFTER: MAP01's cell with (dx, dy) as its MAP01 (0, 0), frame 111 in its north wall, RED hung
                       in it from the start: open onto 261. Its spot NOW must have no frame (RED hung there would have
                       an old self here) and the true cell's spot AFTER (128, -1244 - 8192) none either.
  watched(m, dx, dy)   AFTER: the watched cell (frame 112) as old_cell's, with no south wall: darkness south of it and
                       the capsule (MAP31's boxes: 64 over the cell's floor, its glass 224 south of the cell's open side)
                       and the capsule's door CAPSULE_DOOR in the capsule's south wall.
  night(m, x, y)       AFTER: the night room, NIGHT_LEN long from (x, y) east, its west end NIGHT_WEST (the capsule
                       door's other end), its east end the mouth NIGHT_MOUTH onto CELL_SOUTH; the mouth's recess cut in
                       two by an unseen line, it and the recess's front blocking sound (mouth_hush).
  slam(m, x, y)        a spot down the street where a wall is heard to fall when he steps onto the gallery (loop.zs
                       Seize: the farthest first, 20 tics apart, the breach's own wall last).
"""
import ajarmap
import ajartime
import map_hinges1 as H1
from ajarmap import RED, GREEN, YELLOW, DOOR_T, OLD_DOOR
from ajartime import TIME
from udmf import rect, _clockwise

# --- ids (src/zscript/loop.zs AjarLoop, flood.zs AjarFlood) -----------------------------------------------------------
TRUE_FRAME = 101            # the true cell's frame (MAP01's)
RED_FAR = 201               # RED's far side in the true MAP01's hall (MAP01's, far_id(RED))
TRUE_IDS = dict(blue=2696, yellow=2698, green=0)    # far sides no door opens: kept out of the times' id arithmetic
OLD_FRAME, WATCH_FRAME, HALL_FRAME, PIT_FRAME = 111, 112, 113, 114
OLD_RED_FAR, OLD_GREEN_FAR = 261, 263       # far_id + 3 x THEN_ID: RED's and GREEN's far sides AFTER
OLD_IDS = dict(red=OLD_RED_FAR, green=OLD_GREEN_FAR, blue=2692, yellow=2694, hall=HALL_FRAME, pit=PIT_FRAME,
               gallery=None)
CAPSULE_DOOR = 2682         # the capsule's door: its portal line
NIGHT_WEST = 2683           # the night room's west end: the capsule door's other end
NIGHT_MOUTH = 2684          # the night room's east end: the brass frame's mouth
CELL_SOUTH = 2685           # the true cell's south wall, its middle 64: the mouth's target (T1)
BREACH = 2687               # the breach's line on the gallery's side
BREACH_TAG = 2688           # the breach's sector
SLAM_T = 2689               # tid of a spot where a wall is heard to fall (loop.zs Seize)
MAPSPOT = 9001
# the old hall's BLUE and YELLOW far sides, shut faces forty years old (loop.zs OLD_LOOKS; Vadim, 2026-12-19): the mouth
# of each (MAP01's coordinates) and the way out of it; USE there (Thing_Activate of a MapSpot whose tid is the face's id)
# says what old GREEN in 113 says, and opens nothing (loop.zs WorldLinePreActivated)
OLD_FACES = {OLD_IDS["blue"]: (((352, 832), (416, 832)), (0, 1)), OLD_IDS["yellow"]: (((1280, 288), (1280, 352)), (1, 0))}

# --- looks -------------------------------------------------------------------------------------------------------------
STONE = "STONE2"            # Doom's stone (the IWAD's): the breach's jambs, the wall that comes down in it (loop.zs)
STONE_F = "FLAT1"
RISE = 64                   # the capsule's floor over the watched cell's (MAP31's boxes: BOXF = 64)
GLASS_OFF = 224             # the capsule's glass (its outer face) south of the watched cell's open south side
GLASS_W = 160               # the pane's width
DARK, DARK_F = "BLAKWAL1", "CEIL4_1"    # the darkness round the watched cell: Doom II's black wall, its darkest flat
TIME_TRIM = ("AJYTT3", "AJYTT3")        # the time doors' dark surround in MAP31's look (map_secret1: tx("TT")), the
                                        # capsule's door's and the night room's west end's (task map30-end)
NIGHT_ROOM = 320            # the end's night room: a row of NIGHT_ROOMS rooms of way_home's length, NIGHT_STEP apart, as the
NIGHT_STEP = NIGHT_ROOM + 2 * ajarmap.DEPTH     # way out that opens onto itself shows them (night(); until 2026-12-16 one
NIGHT_ROOMS = 19            # room 6400 long, 1600 until 2026-12-13, Vadim: "can we make it even longer?")


def night_length(rooms=NIGHT_ROOMS):
    """From the first room's west wall to the last one's east wall."""
    return rooms * NIGHT_STEP - 2 * ajarmap.DEPTH


NIGHT_LEN = night_length()
GALLERY_BAY = (712, 760)    # the breach in MAP01's gallery's west bay (y 704..768), 48 wide


def true_map01(m):
    """The true cell and MAP01's hall at MAP01's own place, NOW: the things of MAP01 in MAP01's order (their
    difficulties alike). The cell's south wall has CELL_SOUTH in its middle: a plain one-sided wall there held whoever
    came through the mouth at a walk (his box still over the wall, every next step refused: PLAN.md, "The end's lab, as
    built"), so it is two-sided, brick in the middle on both sides, wrapped, shut to shots, missiles and sight, with a
    nook 32 deep behind it (x 96..160, y -1532..-1500) for his box to come out of; loop.zs makes it a wall to everything
    once he is clear of it."""
    H1.cell(m)
    H1.borrowed(m, whole=False, ids=TRUE_IDS, omit=(YELLOW,))
    m.cut((96, -1500), (160, -1500))
    m.sector(rect(96, -1532, 160, -1500), ceil=128, light=170, wall="AJBRICK")
    m.line((96, -1500), (160, -1500), id=CELL_SOUTH, mid="AJBRICK", midboth=True, wrapmidtex=True, blockhitscan=True,
           blockprojectiles=True, blocksight=True)


def breach(m, dx, dy):
    """The breach in the gallery's west bay (MAP01's x 0, y 704..768 at 160), MAP01's (0, 0) at (dx, dy): a squeeze 48
    wide through the 16 of wall, its mouth on the street's side. Doom's stone inside; on the gallery's side the hall's
    own wall over it. Both its lines have Doom's stone for their lower: unseen while its floor is the gallery's, it is
    what fills the hole when loop.zs brings the floor up to the ceiling (the wall come down: 48 by 64 of stone, from
    either side, the gallery's wall over it unbroken)."""
    y1, y2 = dy + GALLERY_BAY[0], dy + GALLERY_BAY[1]
    a, b, c, d = (dx - 16, y1), (dx - 16, y2), (dx, y1), (dx, y2)
    i = len(m.sectors)
    ajarmap.squeeze(m, b, a, (1, 0), 160)
    m.sectors[i].update(wall=STONE, side=STONE, ftex=STONE_F, ctex=STONE_F, id=BREACH_TAG)
    m.line(a, b, upper=STONE, lower=STONE)                          # the safe deposit's front over and under it
    m.line(c, d, id=BREACH, upper=f"AJHS{H1.HALL}", lower=STONE, dontpegtop=True)    # the gallery's wall over it, its bands in line


def old_hall(m, dx, dy):
    """MAP01's hall, pit, ledge, gallery and vault AFTER, MAP01's (0, 0) at (dx, dy) (the vault with it, x dx + 2000..
    dx + 2320): no company, none of MAP01's doors or of its pick-ups in the hall and on the gallery; GREEN hung in the
    hall's frame 113 from the start, forty years old, open onto the vault (263); the breach in the gallery's west bay;
    a box of shells and two clips on the gallery. The hall, pit, ledge and gallery are a ruin of Doom's with MAP01's
    hall left in it (ruin(): borrowed() builds MAP01's, ruin() lays its floor again in pieces, dressed)."""
    first = len(m.sectors)
    H1.borrowed(m, dx, dy, whole=False, vault=True, company=False, doors=False, ids=OLD_IDS, pickups=False, candles=False)
    # GREEN: an old door from the start (ajarmap.door(old=40)), its far side given as the one AFTER: an old door is no
    # colour door to then.zs FarAt, so it opens onto args[0] as it is
    m.thing(dx + 384, dy + 64, DOOR_T, args=(OLD_GREEN_FAR, GREEN, HALL_FRAME, OLD_DOOR))
    for face, ((a, b), out) in OLD_FACES.items():                   # BLUE's and YELLOW's faces old: USE says so
        a, b = (a[0] + dx, a[1] + dy), (b[0] + dx, b[1] + dy)
        m.line(a, b, special=130, args=(face,), playeruse=True, repeatspecial=True)
        m.thing((a[0] + b[0]) / 2 + out[0] * 8, (a[1] + b[1]) / 2 + out[1] * 8, MAPSPOT, id=face)
    breach(m, dx, dy)
    m.thing(dx + 120, dy + 736, 2008)                                  # shells
    m.thing(dx + 180, dy + 712, 2007)                                  # two clips
    m.thing(dx + 180, dy + 760, 2007)
    ruin(m, dx, dy, first)


# --- the old hall a ruin (ruin) -----------------------------------------------------------------------------------------
# PLAN.md, "MAP30: the old hall AFTER, a ruin of Doom's with MAP01's hall left in it". MAP01's coordinates throughout
# (ruin() adds dx, dy): the hall x 0..768, y 0..640 (floor 0), the pit x 768..1024 (-192), the ledge x 1024..1280 (0),
# the gallery x 0..768, y 640..832 (160). Doom has it from the east: the ledge, the pit and the hall's east end are
# Doom's and fallen in; toward the west, by RED, MAP01's hall stands forty years old (tools/gfx_oldhall.py, AJ30H*).
DOOM_WALL = STONE                       # Doom's wall (the IWAD's), as the breach's
ROOF = "STONE4"                         # the roof's broken edge round the hole (the IWAD's cracked stone)
ROCK_SIDE, ROCK_TOP = "SP_ROCK1", "FLOOR6_2"    # the fall of rubble: its faces and its tops (the IWAD's)
DOOM_FLOOR, DOOM_CEIL = "FLAT5_4", "CEIL5_1"     # Doom's floor (the ledge) and ceiling (where the roof stands)
SKY_H = 400                             # the hole's sky, over the roof (336, the pit's 352)
IWAD_NAMES = (DOOM_WALL, ROOF, ROCK_SIDE, ROCK_TOP, DOOM_FLOOR, DOOM_CEIL)      # for src/mapinfo.txt's precache
OLD_W, OLD_S, OLD_F = "AJ30HW", "AJ30HS", "AJ30HF"      # the hall's, the gallery's wall and its face, 512 wide
FLAGS, RUNNER, RUNNER_Y = "AJ30HG", "AJ30HR", "AJ30HQ"
OLD_CEIL, DEAD_STRIP = "AJ30HC", "AJ30HL"
RUBBLE, RUBBLE_SIDE, CHUNK_SIDE = "AJ30HU", "AJ30HV", "AJ30HB"
ALIGNED = {OLD_W: 512, OLD_S: 512, OLD_F: 512, DOOM_WALL: 128, "AJ30HE": 128}  # laid by place (ruin's line hook)
# (the north-east corner, the gallery's broken end and the heap: east, heap and gallery_east 20 up since task map30-end,
# from 132, 152 and 124: it read poorly from the hall's floor; light through the roof broken over the gallery's end)
LIGHT = dict(hall=136, gallery=144, gallery_east=144, near=148, ring=164, hole=190, east=152, ledge=136,
             ledge_near=156, heap=172)
# the hole in the roof: its west edge in the hall (from the south wall), its north edge in the hall to the pit's west
# edge; in the pit its north edge is the terraces' line P[4]; on the ledge from P[4]'s end back to the south wall
HOLE_W = [(656, 0), (650, 64), (628, 132), (642, 196), (622, 252)]
HOLE_N = [(680, 270), (726, 258)]
HOLE_E = [(1046, 226), (1080, 150), (1070, 70), (1096, 0)]
# the south wall's broken top under the hole: (x1, x2, top), a strip of wall 16 thick south of y 0; narrow strips, the
# top falling from the roof (336) at the hole's ends to about 236 over the pit, most steps small, a few deep bites
def wall_top(seed=3011):
    import random
    rnd = random.Random(seed)
    out, x = [], 656
    while x < 1096:
        w = min(rnd.choice((8, 12, 12, 16, 16, 20, 24)), 1096 - x)
        if 1096 - x - w < 8:
            w = 1096 - x
        c = (x + w / 2 - 656) / 440
        base = 330 - 96 * (1 - (2 * c - 1) ** 2) ** 0.7
        bite = rnd.random() < 0.12
        top = base - (rnd.randint(20, 36) if bite else rnd.randint(-6, 6))
        if out and not bite and abs(top - out[-1][2]) > 14:
            top = out[-1][2] + (14 if top > out[-1][2] else -14)
        out.append((x, x + w, int(min(top, 330))))
        x += w
    return out


WALL_TOP = wall_top()
# the mound: the crest's north edge P0, the terraces' heights (T1..T9) under it, the pit's floor -192
CREST_N = [(768, 138), (806, 152), (842, 128), (888, 146), (930, 124), (978, 144), (1024, 134)]
TERRACES = [-4, -26, -44, -68, -88, -110, -128, -152, -172]
# The terraces broken into lanes along the climb (task map30-end; Vadim's note of the first version: "the mound from the
# pit's floor reads as nine regular steps"), as tools/ruin30.py breaks the theatre's mound: in each terrace the way
# (MOUND_WAY: x from, x to) at the terrace's own height, every rise on it 18 to 24 and every tread of it 64 wide and
# more where it meets the next (a demon is 60: the flood climbs it), the way wandering a little from terrace to
# terrace; west and east of it pieces of rubble higher or lower (MOUND_WEST: the cuts west of the way and each piece's
# rise over the terrace, west to east; MOUND_EAST: the strip east of the way), none more than 24 from the piece beside
# it in its terrace, so that each is walked off onto the way; north to south they step by 2 to 48, so that the lanes do
# not line up into a stair. Blocks of fallen wall off the way (B2, B3 as before, and B4 on T8 against the pit's west
# wall).
MOUND_WAY = [(904, 1004), (912, 1008), (936, 1024), (920, 1000), (908, 996), (900, 1004), (916, 1010), (906, 998),
             (896, 1006)]
MOUND_WEST = [((832,), (6, 12)), ((820,), (6, 10)), ((826,), (4, -6)), ((856,), (-6, 8)), ((844,), (14, -4)),
              ((), (10,)), ((848,), (-8, 12)), ((830,), (16, 4)), ((860,), (8, -6))]
MOUND_EAST = [-6, 8, None, 12, 6, 6, -4, 10, -8]     # (None: the way to the pit's east wall)
B4X = (768, 812)            # the block on T8 against the pit's west wall, 36 over the terrace
# the gallery's broken east end: its edge from the face (y 640) back to the north wall's ledge
GALLERY_EDGE = [(624, 640), (646, 676), (668, 700), (700, 744), (720, 778), (768, 778)]


def terrace_lines(seed=3007):
    """P0 (the crest's north edge) and P1..P9 under it: lines across the pit from x 768 to x 1024, their corners off the
    grid, each line 34 to 40 north of the one before at its corners, every tread 33 deep at least (checked), no two
    edges in a row parallel. P4 is the hole's north edge in the pit: it meets the pit's sides at y 262..282."""
    import random
    rnd = random.Random(seed)
    while True:
        lines = [CREST_N]
        for k in range(1, 10):
            for _ in range(200):
                xs = [768] + sorted(rnd.sample(range(796, 1000, 4), 4)) + [1024]
                pts = [(x, round(y_at(lines[-1], x)) + rnd.randrange(34, 41)) for x in xs]
                if depth_ok(lines[-1], pts):
                    lines.append(pts)
                    break
            else:
                break
        if len(lines) == 10 and 262 <= lines[4][0][1] <= 282 and 262 <= lines[4][-1][1] <= 282:
            return lines


def y_at(line, x):
    for (ax, ay), (bx, by) in zip(line, line[1:]):
        if ax <= x <= bx:
            return ay + (by - ay) * (x - ax) / (bx - ax)
    raise ValueError(x)


def depth_ok(south, north):
    return all(y_at(north, x) - y_at(south, x) >= 33 for x in range(768, 1025))


def insert_at(line, x):
    """The line with a corner at x (its y rounded): where a block cuts a terrace."""
    if any(px == x for px, _ in line):
        return line
    y = round(y_at(line, x))
    return sorted(line + [(x, y)])


def between(south, north, x1=768, x2=1024):
    """The piece of the band between two lines from x1 to x2 (each a corner of both): a polygon."""
    s = [p for p in south if x1 <= p[0] <= x2]
    n = [p for p in north if x1 <= p[0] <= x2]
    return s + n[::-1]


def ruin(m, dx, dy, first):
    """The old hall a ruin: borrowed()'s hall, pit, ledge and gallery (the sectors from `first` in those boxes) taken
    out and laid again in pieces, and dressed:
      the dress  the west wall and the south wall to x 512, the face under the gallery to x 416, the gallery's walls to
                 x 576: MAP01's hall forty years on (AJ30HW, AJ30HS, AJ30HF; MAP01's four pictures aged, AJ30HP3, P5,
                 HT4, HT3); where its plaster ends a piece of each (AJ30HX at x 512..576 of the south wall, AJ30HY at
                 576..640 of the gallery's north wall, AJ30HZ at 416..480 of the face) broken off along a ragged line
                 into Doom's stone (STONE2), which is all east of them: the ledge, the pit above the hall's floor
                 (AJ30HE: STONE2 over the pit's cellar stone), the gallery's east end. The flags aged (AJ30HG), the
                 runner kept aged only from RED's far side to x 380..400 and before frame 113 to y 92..110, bare flags
                 where it is gone. The west niche dark, its candelabrum gone; the east one walled up in Doom's stone.
                 The west niche 120. No warm tint; the hall 136, the gallery 144 (124 east of x 416), 148 then 164 nearer the hole, 190
                 under it, the pit's terraces 168 down to 124 north of it, its floor 96. MAP01's two barrels and the
                 ledge's candelabra and lamps gone.
      the hole   the roof over the pit's south half, the hall's south-east corner and the ledge's south-west corner is
                 down: an outline HOLE_W, HOLE_N, P[4] and HOLE_E, its sky (F_SKY1) at SKY_H, the roof's broken edge
                 round it ROOF; the south wall under it broken off along a ragged top (WALL_TOP: a strip of wall 16
                 thick south of y 0, each piece's top its floor and its sky its ceiling, so that the sky shows over it).
      the mound  its rubble across the pit's south end: the crest (C1 +16, C2 +20, C3 +12) from the south wall to
                 CREST_N, a spill of +8 onto the hall's floor and onto the ledge, then nine terraces (TERRACES) north
                 down to the pit's floor at about y 456, each broken into lanes (MOUND_WAY, MOUND_WEST, MOUND_EAST,
                 mound_pieces: since task map30-end): the way at the terrace's height, every rise on it 18 to 24,
                 every tread 33 deep at least and 80 wide and more, meeting the next over 64 and more; rubble beside it
                 up to 16 higher or 8 lower; a way up from the pit to the hall and to the ledge, and across from the
                 hall to the ledge. Four blocks of fallen wall on it (AJ30HB on their sides): B1 against the south wall
                 on the crest (56 high), B2 on T6 west of the middle (40, 68 from the west wall), B3 on T3 in the middle
                 (48), B4 on T8 against the west wall (36); none on the way.
      the gallery's east end broken away along GALLERY_EDGE (a ledge of 54 and more left along the north wall);
                 its pieces lie below against the north-east corner, a heap of three tiers, +16, +40, +64 (its top 48
                 wide and more, lit 152, its sides SP_ROCK1 like the mound's): from its top to the gallery is 96.
      rubble     three low pieces of fallen plaster on the hall's floor (+8 to +14) against the walls, none in a way
                 from the gallery's edge to RED or out of GREEN.
    Every id, frame, recess and thing of MAP01's place stays; true_map01 and MAP01 are not touched (borrowed() is
    called as before)."""
    import gfx_oldhall as G
    hall_box = lambda p: all(0 <= x <= 1280 and 0 <= y <= 640 for x, y in p) or \
        all(0 <= x <= 768 and 640 <= y <= 832 for x, y in p)
    gone = [i for i in range(first, len(m.sectors))
            if hall_box([(x - dx, y - dy) for x, y in m.polys[i]])]
    assert len(gone) == 9 + 1 + 3 + 9, f"the old hall: {len(gone)} sectors of MAP01's hall, pit, ledge and gallery"
    for i in reversed(gone):
        del m.polys[i]
        del m.sectors[i]
    # a line's back=<sector> names a sector by its place in the list: those after the gone ones move down (else frame
    # 113's and 114's lines and the breach's faced away from the hall, and 113 was not used from it: LOOP mode 4)
    for p in m.lineprops.values():
        if p.get("back") is not None and p["back"] >= first:
            assert p["back"] not in gone, p
            p["back"] -= sum(1 for g in gone if g < p["back"])
    for s in m.sectors[first:]:
        if s["color"] == H1.WARM:
            s["color"] = None                                   # the recesses and niches: no warm tint
    # MAP01's things that go: the barrels, the ledge's candelabra and lamps, the niches' candelabra
    drop = {(690, 60, 2035), (724, 100, 2035), (1256, 232, 35), (1256, 408, 35), (1256, 24, 2028), (1256, 616, 2028),
            (160, -16, 35), (608, -16, 35)}
    m.things[:] = [t for t in m.things if (t["x"] - dx, t["y"] - dy, t["type"]) not in drop]
    for i, s in enumerate(m.sectors[first:], first):
        box = [(x - dx, y - dy) for x, y in m.polys[i]]
        if box and min(y for _, y in box) == -32 and max(y for _, y in box) == 0:       # a niche
            if min(x for x, _ in box) == 128:
                s.update(light=120, wall="AJTRIM")
            else:
                s.update(floor=32, ceil=32, wall=DOOM_WALL)      # walled up

    P = terrace_lines()
    assert P[4][0][1] > HOLE_N[-1][1] and P[4][0][1] < 288 and P[4][-1][1] < 288, P[4]
    # the blocks cut their terraces: corners at their ends in both lines
    B2X, B3X = (836, 888), (884, 936)
    for k in (5, 6):
        for x in B2X:
            P[k] = insert_at(P[k], x)
    for k in (2, 3):
        for x in B3X:
            P[k] = insert_at(P[k], x)
    for k in (7, 8):
        P[k] = insert_at(P[k], B4X[1])
    # ... and the lanes theirs
    for k in range(1, 10):
        for x in MOUND_WAY[k - 1] + MOUND_WEST[k - 1][0]:
            P[k - 1] = insert_at(P[k - 1], x)
            P[k] = insert_at(P[k], x)
    mound = mound_pieces(B2X, B3X)
    polys = []

    def S(poly, floor=0, ceil=336, light=LIGHT["hall"], wall=OLD_W, ftex=FLAGS, ctex=OLD_CEIL, side="AJPW1", **k):
        polys.append(poly)
        m.sector([(x + dx, y + dy) for x, y in poly], floor=floor, ceil=ceil, light=light, wall=wall, ftex=ftex,
                 ctex=ctex, side=side, **k)

    sky = dict(ceil=SKY_H, ctex="F_SKY1", light=LIGHT["hole"], wall=DOOM_WALL)
    strip = dict(ceil=352, lift=16, ctex=DEAD_STRIP)
    doom = dict(wall=DOOM_WALL, ctex=DOOM_CEIL)
    rock = dict(ftex=ROCK_TOP, side=ROCK_SIDE)
    chunk = dict(ftex=RUBBLE, side=CHUNK_SIDE)
    # --- the hall, west: MAP01's, aged ------------------------------------------------------------------------------
    R1 = [(196, 0), (198, 34), (220, 44), (246, 30), (252, 0)]
    R2 = [(0, 96), (28, 100), (44, 138), (34, 176), (0, 196)]
    S([(0, 0)] + R2 + [(0, 288), (352, 288), (352, 0)] + R1[::-1])
    S(R1, floor=10, ftex=RUBBLE, side=RUBBLE_SIDE)
    S(R2, floor=14, ftex=RUBBLE, side=RUBBLE_SIDE)
    torn_row = [(380, 352), (394, 334), (386, 316), (402, 300), (392, 288)]       # the runner's torn end
    S([(0, 288), (0, 352)] + torn_row, ftex=RUNNER, **strip)
    S(torn_row + [(416, 288), (416, 352)], **strip)
    torn_col = [(352, 92), (366, 104), (384, 96), (398, 110), (416, 100)]       # ... and before frame 113
    S([(352, 0)] + torn_col + [(416, 0)], ftex=RUNNER_Y, **strip)
    S(torn_col + [(416, 288), (352, 288)], **strip)
    S([(0, 352), (0, 640), (352, 640), (352, 352)])
    S([(352, 352), (352, 640), (416, 640), (416, 352)])
    # --- the hall, east: Doom's ceiling over it, brighter toward the hole ------------------------------------------
    R4 = [(516, 0), (520, 28), (540, 40), (560, 30), (576, 0)]
    ring = [(576, 0), (568, 62), (550, 170), (532, 240), (540, 288)]          # 148 west of it, 164 east
    S([(416, 0), (416, 288)] + ring[::-1] + R4[::-1][1:], light=LIGHT["near"], ctex=DOOM_CEIL)
    S(R4, floor=8, light=LIGHT["near"], ctex=DOOM_CEIL, ftex=RUBBLE, side=RUBBLE_SIDE)
    S(ring + [(768, 288), P[4][0]] + HOLE_N[::-1] + HOLE_W[::-1], light=LIGHT["ring"], **doom)
    spill_h = [(716, 0), (704, 52), (722, 104), (750, 124), (768, 126)]
    S(HOLE_W + HOLE_N + [P[4][0]] + spill_h[::-1], ftex=ROCK_TOP, **sky)
    S(spill_h + [(768, 0)], floor=8, **sky, **rock)
    S([(416, 288), (416, 352), (768, 352), (768, 288)], light=LIGHT["near"], **dict(doom, ceil=352, lift=16))
    # E2 and the heap under the gallery's broken end
    Q = GALLERY_EDGE
    k3 = [(662, 666), (686, 632), (724, 616), (756, 626), (768, 648)]
    k2 = [(692, 708), (710, 670), (744, 656), (768, 664)]
    k1 = [(714, 748), (718, 700), (744, 684), (768, 680)]            # its top: 48 wide at least (mapcheck SLOT)
    S([(416, 352), (416, 640)] + Q[:3] + k3 + [(768, 640), (768, 352)], light=LIGHT["east"], **doom)
    S([Q[2]] + k3 + k2[::-1] + [Q[3]], floor=16, light=LIGHT["heap"], ftex=RUBBLE, side=ROCK_SIDE, **doom)
    S([Q[3]] + k2 + k1[::-1] + [Q[4]], floor=40, light=LIGHT["heap"], ftex=RUBBLE, side=ROCK_SIDE, **doom)
    S([Q[4]] + k1 + [Q[5]], floor=64, light=LIGHT["heap"], ftex=RUBBLE, side=ROCK_SIDE, **doom)
    # --- the gallery -------------------------------------------------------------------------------------------------
    gal = dict(floor=160, light=LIGHT["gallery"], wall=OLD_S, side=OLD_F)
    S([(0, 640), (0, 704), (352, 704), (352, 640)], **gal)
    S([(0, 704), (0, 768), (352, 768), (352, 704)], **dict(gal, **strip))
    S([(0, 768), (0, 832), (352, 832), (352, 768)], **gal)
    S([(352, 640), (352, 832), (416, 832), (416, 640)], **dict(gal, **strip))
    S([(416, 640), (416, 832), (768, 832)] + Q[::-1], **dict(gal, light=LIGHT["gallery_east"], **doom, side=DOOM_WALL))
    # --- the pit and the mound -----------------------------------------------------------------------------------------
    c12 = [(842, 128), (826, 40), (846, 0)]
    c23 = [(930, 124), (912, 60), (924, 0)]
    B1 = [(968, 0), (960, 38), (984, 70), (1012, 60), (1016, 0)]
    # (the crest's north edge is P[0], CREST_N with the first terrace's lanes' corners in it)
    S([(768, 0)] + [p for p in P[0] if p[0] < 842] + c12, floor=16, **sky, **rock)
    S(c12[::-1] + [p for p in P[0] if 842 < p[0] < 930] + c23, floor=20, **sky, **rock)
    S(c23[::-1] + [p for p in P[0] if p[0] > 930] + [(1024, 0)] + B1[::-1], floor=12, **sky, **rock)
    S(B1, floor=68, **sky, **chunk)
    for k, h in enumerate(TERRACES, 1):
        south, north = P[k - 1], P[k]
        under = k <= 4
        lit = dict(sky) if under else dict(ceil=352, ctex=DOOM_CEIL, light=(168, 150, 136, 124, 124)[k - 5])
        if k == 5:
            lit["wall"] = ROOF                                   # the roof's broken edge, seen from under the hole
        for x1, x2, rise, block in mound[k - 1]:
            S(between(south, north, x1, x2), floor=h + rise, **dict(dict(doom, **lit), **(chunk if block else rock)))
    S([P[9][0]] + P[9][1:] + [(1024, 640), (768, 640)], floor=-192, ceil=352, light=120, ftex="AJPG1", ctex=DOOM_CEIL,
      wall="AJ30HE", raw=dict(lightfloor=96, lightfloorabsolute=True))
    # --- the ledge -------------------------------------------------------------------------------------------------
    spill_l = [(1024, 128), (1046, 116), (1066, 64), (1058, 0)]
    led = dict(ftex=DOOM_FLOOR, light=LIGHT["ledge"], **doom)
    S([P[4][-1]] + HOLE_E + spill_l[::-1], ftex=ROCK_TOP, **sky)
    S([(1024, 0)] + spill_l, floor=8, **sky, **rock)
    S([P[4][-1], (1024, 288), (1280, 288), (1280, 0)] + HOLE_E[::-1], **dict(led, light=LIGHT["ledge_near"]))
    S([(1024, 288), (1024, 352), (1280, 352), (1280, 288)], **dict(led, ceil=352, lift=16))
    S([(1024, 352), (1024, 640), (1280, 640), (1280, 352)], **led)
    check_tiling(polys, 1280 * 640 + 768 * 192)
    keep_fronts(m, first, len(m.sectors) - len(polys), [[(x + dx, y + dy) for x, y in q] for q in polys])
    # --- the south wall's broken top under the hole ---------------------------------------------------------------------
    for x1, x2, top in WALL_TOP:
        poly = [(x1, -16), (x1, 0), (x2, 0), (x2, -16)]
        clear_of(m, [(x + dx, y + dy) for x, y in poly])
        m.sector([(x + dx, y + dy) for x, y in poly], floor=top, ceil=top, light=LIGHT["hole"], wall=DOOM_WALL,
                 side=DOOM_WALL, ftex=ROCK_TOP, ctex="F_SKY1")

    # --- the walls, piece by piece ---------------------------------------------------------------------------------------
    def L(a, b, **k):
        m.line((a[0] + dx, a[1] + dy), (b[0] + dx, b[1] + dy), **k)

    def C(*pts):
        m.cut(*[(x + dx, y + dy) for x, y in pts])
    C((480, 640), (640, 832))
    L((128, 0), (192, 0), upper=OLD_W, lower=OLD_W)                     # the west niche: the aged wall round it
    L((576, 0), (640, 0), upper=DOOM_WALL, lower=DOOM_WALL)             # the east one walled up
    for c, (a, b) in G.HALL_PICS.items():
        L((a, 0), (b, 0), mid=f"AJ30HP{c}", exact=True)
    for c, (a, b) in G.GALLERY_PICS.items():
        L((a, 832), (b, 832), mid=f"AJ30HT{c}", exact=True)
    L((G.HALL_END[0], 0), (G.HALL_END[1], 0), mid="AJ30HX", exact=True)
    L((416, 832), (512, 832), mid=OLD_S)
    L((G.GALLERY_END[0], 832), (G.GALLERY_END[1], 832), mid="AJ30HY", exact=True)
    L((G.FACE_END[0], 640), (G.FACE_END[1], 640), lower="AJ30HZ", exact=True)
    for a, b in zip(Q, Q[1:]):
        L(a, b, lower=RUBBLE_SIDE)                                       # the gallery's broken edge
    L((864, 640), (928, 640), upper="AJ30HE", dontpegtop=True)           # over the pit's frame 114
    L((0, GALLERY_BAY[0]), (0, GALLERY_BAY[1]), upper=OLD_S)             # the gallery's wall over the breach
    for line in (HOLE_W + HOLE_N + [P[4][0]], P[4], [P[4][-1]] + HOLE_E):
        for a, b in zip(line, line[1:]):
            if a[1] or b[1]:
                L(a, b, upper=ROOF)                                      # the roof's broken edge round the hole

    # --- laid by place: the wide aged walls and Doom's stone run on unbroken from piece to piece --------------------------
    def hook(ld, sides, a, b, si, other, given, before=m.line_hook):
        if before:
            before(ld, sides, a, b, si, other, given)
        for key, (p, q) in (("sidefront", (a, b)), ("sideback", (b, a))):
            if key not in ld:
                continue
            p, q = (p[0] - dx, p[1] - dy), (q[0] - dx, q[1] - dy)
            if not all(0 <= x <= 1280 and -16 <= y <= 832 for x, y in (p, q)):
                continue
            if p[1] == q[1]:
                u = p[0] if q[0] > p[0] else -p[0]
            elif p[0] == q[0]:
                u = p[1] if q[1] > p[1] else -p[1]
            else:
                continue
            sd = sides[ld[key]]
            for part, field in (("top", "texturetop"), ("mid", "texturemiddle"), ("bottom", "texturebottom")):
                w = ALIGNED.get(sd.get(field))
                if w:
                    sd.pop("offsetx_" + part, None)
                    if u % w:
                        sd["offsetx_" + part] = float(u % w)
    m.line_hook = hook


def mound_pieces(B2X, B3X):
    """Each terrace's pieces west to east, (x from, x to, rise over the terrace, a block of wall or not), and the checks:
    the way's every tread meets the next over 64 and more, no rise on it over 24 (the pit's floor -192 to T9, T9 up to
    T1); every piece not a block is within 24 of the piece beside it in its terrace; the pieces cover the pit's width."""
    blocks = {3: (B3X, 48), 6: (B2X, 40), 8: (B4X, 36)}
    out = []
    for k in range(1, 10):
        (w1, w2), (cuts, rises), east = MOUND_WAY[k - 1], MOUND_WEST[k - 1], MOUND_EAST[k - 1]
        edges = [768] + list(cuts) + [w1]
        west = [(a, b, r, False) for a, b, r in zip(edges, edges[1:], rises)]
        if k in blocks:
            (b1, b2), up = blocks[k]
            cut = []
            for a, b, r, _ in west:
                if b <= b1 or a >= b2:
                    cut.append((a, b, r, False))
                    continue
                if a < b1:
                    cut.append((a, b1, r, False))
                if b > b2:
                    cut.append((b2, b, r, False))
            west = sorted(cut + [(b1, b2, up, True)])
        row = west + [(w1, w2, 0, False)] + ([(w2, 1024, east, False)] if east is not None else [])
        assert row[0][0] == 768 and row[-1][1] == 1024 and all(a[1] == b[0] and a[0] < a[1] for a, b in zip(row, row[1:])), (k, row)
        for a, b in zip(row, row[1:]):
            assert a[3] or b[3] or abs(a[2] - b[2]) <= 24, ("the mound: a step over 24 along terrace", k, a, b)
        out.append(row)
    floors = [-192] + TERRACES[::-1]
    assert all(0 < hi - lo <= 24 for lo, hi in zip(floors, floors[1:])), floors
    for (a1, a2), (b1, b2) in zip(MOUND_WAY, MOUND_WAY[1:]):
        assert min(a2, b2) - max(a1, b1) >= 64, ("the mound's way narrower than 64", (a1, a2), (b1, b2))
    for k, (w1, w2) in enumerate(MOUND_WAY, 1):
        b = blocks.get(k)
        assert w2 - w1 >= 80 and (not b or b[0][1] <= w1 or b[0][0] >= w2), ("the mound's way", k, w1, w2)
    return out


def check_tiling(polys, area):
    """The pieces cover the hall, pit, ledge and gallery once: each a simple polygon, no two crossing or one's corner
    inside another, and their areas add up to the whole."""
    def ar(p):
        return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1]))) / 2

    def cross(a, b, c, d):
        def o(p, q, r):
            v = (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
            return (v > 0) - (v < 0)
        return o(a, b, c) * o(a, b, d) < 0 and o(c, d, a) * o(c, d, b) < 0

    def inside(pt, p):
        x, y = pt
        n, k = len(p), False
        for i in range(n):
            (ax, ay), (bx, by) = p[i], p[(i + 1) % n]
            if (ay > y) != (by > y) and x < ax + (y - ay) * (bx - ax) / (by - ay):
                k = not k
        return k

    def on_edge(pt, p):
        for a, b in zip(p, p[1:] + p[:1]):
            if (b[0] - a[0]) * (pt[1] - a[1]) == (b[1] - a[1]) * (pt[0] - a[0]) and \
                    min(a[0], b[0]) <= pt[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= pt[1] <= max(a[1], b[1]):
                return True
        return False
    total = sum(ar(p) for p in polys)
    assert abs(total - area) < 0.5, f"the old hall's pieces: area {total}, the hall's {area}"
    edges = [list(zip(p, p[1:] + p[:1])) for p in polys]
    for i, p in enumerate(polys):
        assert len(set(p)) == len(p), f"piece {i} repeats a corner: {p}"
        for j in range(len(edges[i])):
            for k in range(j + 1, len(edges[i])):
                assert not cross(*edges[i][j], *edges[i][k]), f"piece {i} crosses itself: {p}"
    for i, p in enumerate(polys):
        bx = (min(x for x, _ in p), min(y for _, y in p), max(x for x, _ in p), max(y for _, y in p))
        for j, q in enumerate(polys):
            if i >= j:
                continue
            if max(x for x, _ in q) < bx[0] or min(x for x, _ in q) > bx[2] or \
                    max(y for _, y in q) < bx[1] or min(y for _, y in q) > bx[3]:
                continue
            for e in edges[i]:
                for f in edges[j]:
                    assert not cross(*e, *f), f"pieces {i} and {j} cross: {e} {f}"
            for pt in q:
                assert on_edge(pt, p) or not inside(pt, p), f"a corner of piece {j} inside piece {i}: {pt}"
            for pt in p:
                assert on_edge(pt, q) or not inside(pt, q), f"a corner of piece {i} inside piece {j}: {pt}"


def keep_fronts(m, first, new, pieces):
    """A two-sided line faces the sector declared first (udmf), and MAP01's hall was declared before its recesses,
    frames' recesses, niches and the breach; its pieces now come after them. So each line between a piece and one of
    those (m.sectors[first:new]) is given back=<that sector>, as if the hall came first: frames 113 and 114 are used from
    the hall and the pit, the breach's line faces as before. A line that names its back already keeps it."""
    def inside(pt, poly):
        x, y, k = pt[0], pt[1], False
        for (ax, ay), (bx, by) in zip(poly, poly[1:] + poly[:1]):
            if (ay > y) != (by > y) and x < ax + (y - ay) * (bx - ax) / (by - ay):
                k = not k
        return k

    def holding(a, b):          # the props given for a line the edge a-b lies on (udmf's props_for, the longest)
        for key, val in m.lineprops.items():
            p1, p2 = tuple(key)
            ex, ey = p2[0] - p1[0], p2[1] - p1[1]
            if all(ex * (v[1] - p1[1]) - ey * (v[0] - p1[0]) == 0 and
                   0 <= ((v[0] - p1[0]) * ex + (v[1] - p1[1]) * ey) / (ex * ex + ey * ey) <= 1 for v in (a, b)):
                return val
        return {}
    for j in range(first, new):
        poly = m.polys[j]
        for a, b in zip(poly, poly[1:] + poly[:1]):
            L = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            nx, ny = (b[1] - a[1]) / L, -(b[0] - a[0]) / L
            out = [(mx + nx, my + ny), (mx - nx, my - ny)]
            out = [q for q in out if not inside(q, poly)]
            if not out or not any(inside(out[0], q) for q in pieces):
                continue
            given = holding(a, b)
            if given.get("back") is None:
                m.line(a, b, **dict(given, back=j))


def clear_of(m, poly):
    """poly overlaps none of m's sectors (the broken wall's strip, south of the hall's wall, in MAP30's town AFTER)."""
    x1, y1 = min(x for x, _ in poly), min(y for _, y in poly)
    x2, y2 = max(x for x, _ in poly), max(y for _, y in poly)
    for q in m.polys:
        if max(x for x, _ in q) <= x1 or min(x for x, _ in q) >= x2 or max(y for _, y in q) <= y1 or \
                min(y for _, y in q) >= y2:
            continue
        cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
        raise AssertionError(f"the old hall's broken wall at ({cx}, {cy}) overlaps a sector: {q[:4]}...")


def old_cell(m, dx, dy):
    """MAP01's cell AFTER, (dx, dy) its MAP01 (0, 0): frame 111, RED hung in it from the start (its far side the one
    AFTER, 261, by the times' rule), the cell's two candles."""
    H1.cell(m, dx, dy, frame=OLD_FRAME, card=False)
    for x, y in H1.CANDLES:
        m.thing(x + dx, y + dy, 34)
    ajarmap.door(m, RED, 128 + dx, -1300 + dy, frame=OLD_FRAME)


def watched(m, dx, dy):
    """The watched cell and the capsule AFTER (the cell's MAP01 (0, 0) at (dx, dy)). The capsule is as one of MAP31's
    boxes (tools/map_secret1.py, BOXF): RISE over the watched cell's floor, his view level, the glass with its sill 8
    over the capsule's floor; set back GLASS_OFF south of the cell's open south side, darkness between (he cannot get
    into it, the glass is solid). The watched copy of the cell has no south wall: the dark room adjoins it there.
    Returns the capsule's box (x1, y1, x2, y2)."""
    m.align |= {"AJYB3"}        # the capsule's wall, laid by its place in the world (as MAP31's look has it)
    H1.cell(m, dx, dy, frame=WATCH_FRAME, card=False)
    for x, y in H1.CANDLES:
        m.thing(x + dx, y + dy, 34)
    cx = dx + 128
    go = dy - 1500 - GLASS_OFF                                          # the glass's outer face (the dark room's side)
    gi = go - 16                                                        # ... and its capsule side
    box = (cx - 112, gi - 240, cx + 112, gi)                           # 224 by 240
    m.sector(rect(*box), floor=RISE, ceil=RISE + 128, light=210, wall="AJYB3", ftex="AJYBF3", ctex="AJYBC3")
    # the darkness: a room of black from the glass to the cell's open side, wider than the cell, lower and higher
    m.sector(rect(dx - 128, go, dx + 256 + 128, dy - 1500), floor=-64, ceil=256, light=0, wall=DARK, ftex=DARK_F,
             ctex=DARK_F)
    m.line((dx, dy - 1500), (dx + 256, dy - 1500), upper=DARK, lower=DARK)   # the cell's open side
    # the pane: black over and under it on the dark side, the capsule's wall on the capsule's side
    ga, gb = (cx - GLASS_W // 2, go), (cx + GLASS_W // 2, go)
    ia, ib = (ga[0], gi), (gb[0], gi)
    ajartime.glass(m, gb, ga, (0, -1), RISE, trim=("AJYGT3", "AJYGT3"))
    m.line(ga, gb, upper=DARK, lower=DARK)
    m.line(ia, ib, upper="AJYB3", lower="AJYB3", dontpegbottom=True, mid="AJYGL3", midboth=True)
    # its door, in the middle of its south wall: the time door's look in MAP31's dark trim (ajartime.box_door as
    # tools/map_secret1.py lays it in its look: TIME_TRIM)
    da, db = (cx + 32, box[1]), (cx - 32, box[1])
    ajarmap.recess(m, da, db, (0, -1), RISE, CAPSULE_DOOR, NIGHT_WEST, far_colour=TIME, trim=TIME_TRIM)
    m.line(da, db, upper="AJYB3", dontpegtop=True)
    return box


def night(m, x, y, rooms=NIGHT_ROOMS):
    """The night room AFTER, the end's: the usual way out as it is seen from inside (ajarmap.way_home built: the room
    opens onto itself and stands there again and again down the line), but built, so that nobody is in it twice (Vadim,
    2026-12-16: "can we add walls with open frames, so it will more like our usual infinite way-out, but without me
    duplicated?"). `rooms` night rooms of way_home's size and look in a row from (x, y) east, each with its four
    candelabra where way_home has them; between two of them a wall as thick as the two frames of a way out back to back
    (2 DEPTH) with an open doorway of their brass, 64 wide and DOOR_H high, the runner's width. Until then one room
    6400 long without a wall. Its west end (NIGHT_WEST, the time door's look) is the capsule door's other end; its east
    end, the brass frame's recess (no frame: nothing hangs there), is the mouth: a line portal (NIGHT_MOUTH) onto the
    true cell's south wall (CELL_SOUTH)."""
    lo, hi = y + 128 - 32, y + 128 + 32
    for i in range(rooms):
        a = x + i * NIGHT_STEP
        ajarmap.room(m, [a, a + NIGHT_ROOM], [y, y + 96, y + 160, y + 256], lambda i, j: j == 1, ceil=160, light=150,
                     wall="AJXW2", ftex="AJXG2", rug="AJXR2", ctex="AJXC2")
        for cx, cy in ((32, 48), (32, 208), (NIGHT_ROOM - 32, 48), (NIGHT_ROOM - 32, 208)):
            m.thing(a + cx, y + cy, 35)
        if i:
            m.sector([(a - 2 * ajarmap.DEPTH, lo), (a, lo), (a, hi), (a - 2 * ajarmap.DEPTH, hi)], floor=0,
                     ceil=ajarmap.DOOR_H, light=176, wall="AJXA", ftex="AJXAF", ctex="AJXAF")
    end = x + night_length(rooms)
    ajarmap.recess(m, (x, lo), (x, hi), (-1, 0), 0, NIGHT_WEST, CAPSULE_DOOR, far_colour=TIME, trim=TIME_TRIM)
    ajarmap.recess(m, (end, lo), (end, hi), (1, 0), 0, NIGHT_MOUTH, CELL_SOUTH, arch="far", trim=("AJXA", "AJXAF"))
    mouth_hush(m, end, lo, hi)


MOUTH_SPLIT = ajarmap.DEPTH // 2    # the mouth's recess cut in two this far behind its front (mouth_hush)


def mouth_hush(m, end, lo, hi):
    """Sound stopped at the mouth (task map30-leftovers). GZDoom carries a noise through a line portal into the front
    sector of its target line with the count of sound-blocking lines it has crossed so far (p_enemy.cpp
    P_RecursiveSound: the portal's own flag is not counted), and CELL_SOUTH's front is the true cell itself; Doom stops
    sound at the second such line. So the two are on the night room's side, before the portal: the mouth's recess
    (16 deep, the sector ajarmap.recess has just declared, its stub after it) is cut in two MOUTH_SPLIT behind its
    front, and the front and the cut both block sound. The two halves are the recess's own (floor, ceiling, light,
    flats, wall); the cut is a two-sided line with nothing to draw (the same floor and ceiling on both sides), and the
    recess's two side walls are each laid as one picture over their two pieces (exact: the back piece's offset 8).
    The portal line is told to keep facing the recess (its back the stub): the stub was declared before the back half,
    and a line faces the sector declared first."""
    i = len(m.sectors) - 2                              # the recess (its stub is the last)
    mid, back = end + MOUTH_SPLIT, end + ajarmap.DEPTH
    assert set(m.polys[i]) == {(end, lo), (end, hi), (back, lo), (back, hi)}, f"the mouth's recess: {m.polys[i]}"
    m.polys[i] = _clockwise(rect(end, lo, mid, hi))    # the front half keeps the recess's index and props
    s = m.sectors[i]
    m.sector(rect(mid, lo, back, hi), floor=s["floor"], ceil=s["ceil"], light=s["light"], wall=s["wall"],
             ftex=s["ftex"], ctex=s["ctex"], color=s["color"], side=s["side"], id=s["id"])
    m.line((back, lo), (back, hi), back=i + 1)         # the portal line still faces the recess, not its stub
    m.line((end, lo), (end, hi), blocksound=True)
    m.line((mid, lo), (mid, hi), blocksound=True)
    m.line((end, lo), (back, lo), exact=True)
    m.line((end, hi), (back, hi), exact=True)


def slam(m, x, y):
    """A spot down the street where a wall is heard to fall when he steps onto the gallery (loop.zs Seize)."""
    m.thing(x, y, MAPSPOT, id=SLAM_T)
