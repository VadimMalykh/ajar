"""MAP30's end, as parts a map calls (PLAN.md, "MAP30 'As You Were': the level as designed for its first version",
"The end", "The ids"; "MAP30's end as one piece (the LOOP lab, second shape), as built"). Nothing is built at import.

The lab LOOP (tools/map_loop.py) builds the whole end with these and a stand-in piece of street; MAP30
(tools/map_asyouwere.py) calls the same, with the old hall 64 further east (x 2560: RED's far side's stub behind the
safe deposit's front; a passage of Doom's stone through the front to the breach) and the other places as LOOP's, and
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
                       FarAt: far_id + 3 x THEN_ID). BLUE's and YELLOW's far sides keep their look, ids no door opens
                       (OLD_IDS). On the gallery a box of shells and two clips.
  breach(m, dx, dy)    (old_hall's) the gallery's west bay torn out: a squeeze 48 wide (ajarmap.squeeze: empty hands,
                       no monster) through the 16 of the hall's west wall at the gallery's floor (160), its mouth on
                       the street's side at x dx - 16, its line on the gallery's side BREACH, its sector BREACH_TAG
                       (Doom's stone: loop.zs brings its ceiling down once he is on the gallery). The street (a
                       landing at 160 against the mouth) is the map's.
  old_cell(m, dx, dy)  AFTER: MAP01's cell with (dx, dy) as its MAP01 (0, 0), frame 111 in its north wall, RED hung
                       in it from the start: open onto 261. Its spot NOW must have no frame (RED hung there would have
                       an old self here) and the true cell's spot AFTER (128, -1244 - 8192) none either.
  watched(m, dx, dy)   AFTER: the watched cell (frame 112) as old_cell's, with no south wall: darkness south of it and
                       the capsule (MAP31's boxes: 64 over the cell's floor, its glass 224 south of the cell's open side)
                       and the capsule's door CAPSULE_DOOR in the capsule's south wall.
  night(m, x, y)       AFTER: the night room, NIGHT_LEN long from (x, y) east, its west end NIGHT_WEST (the capsule
                       door's other end), its east end the mouth NIGHT_MOUTH onto CELL_SOUTH.
  slam(m, x, y)        a spot down the street where a wall is heard to fall when he steps onto the gallery (loop.zs
                       Seize: the farthest first, 20 tics apart, the breach's own wall last).
"""
import ajarmap
import ajartime
import map_hinges1 as H1
from ajarmap import RED, GREEN, YELLOW, DOOR_T, OLD_DOOR
from ajartime import TIME
from udmf import rect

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

# --- looks -------------------------------------------------------------------------------------------------------------
STONE = "STONE2"            # Doom's stone (the IWAD's): the breach's jambs, the wall that comes down in it (loop.zs)
STONE_F = "FLAT1"
RISE = 64                   # the capsule's floor over the watched cell's (MAP31's boxes: BOXF = 64)
GLASS_OFF = 224             # the capsule's glass (its outer face) south of the watched cell's open south side
GLASS_W = 160               # the pane's width
DARK, DARK_F = "BLAKWAL1", "CEIL4_1"    # the darkness round the watched cell: Doom II's black wall, its darkest flat
NIGHT_LEN = 1600            # the night room's length (way_home's is 320)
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
    own wall over it (loop.zs shows Doom's stone there when the wall comes down)."""
    y1, y2 = dy + GALLERY_BAY[0], dy + GALLERY_BAY[1]
    a, b, c, d = (dx - 16, y1), (dx - 16, y2), (dx, y1), (dx, y2)
    i = len(m.sectors)
    ajarmap.squeeze(m, b, a, (1, 0), 160)
    m.sectors[i].update(wall=STONE, side=STONE, ftex=STONE_F, ctex=STONE_F, id=BREACH_TAG)
    m.line(a, b, upper=STONE, lower=STONE)                          # the safe deposit's front over and under it
    m.line(c, d, id=BREACH, upper=f"AJHS{H1.HALL}", dontpegtop=True)    # the gallery's wall over it, its bands in line


def old_hall(m, dx, dy):
    """MAP01's hall, pit, ledge, gallery and vault AFTER, MAP01's (0, 0) at (dx, dy) (the vault with it, x dx + 2000..
    dx + 2320): no company, none of MAP01's doors or of its pick-ups in the hall and on the gallery; GREEN hung in the
    hall's frame 113 from the start, forty years old, open onto the vault (263); the breach in the gallery's west bay;
    a box of shells and two clips on the gallery."""
    H1.borrowed(m, dx, dy, whole=False, vault=True, company=False, doors=False, ids=OLD_IDS, pickups=False, candles=False)
    # GREEN: an old door from the start (ajarmap.door(old=40)), its far side given as the one AFTER: an old door is no
    # colour door to then.zs FarAt, so it opens onto args[0] as it is
    m.thing(dx + 384, dy + 64, DOOR_T, args=(OLD_GREEN_FAR, GREEN, HALL_FRAME, OLD_DOOR))
    breach(m, dx, dy)
    m.thing(dx + 120, dy + 736, 2008)                                  # shells
    m.thing(dx + 180, dy + 712, 2007)                                  # two clips
    m.thing(dx + 180, dy + 760, 2007)


def old_cell(m, dx, dy):
    """MAP01's cell AFTER, (dx, dy) its MAP01 (0, 0): frame 111, RED hung in it from the start (its far side the one
    AFTER, 261, by the times' rule), the cell's two candles."""
    H1.cell(m, dx, dy, frame=OLD_FRAME)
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
    H1.cell(m, dx, dy, frame=WATCH_FRAME)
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
    # its door, in the middle of its south wall: the time door's look (ajartime.box_door)
    da, db = (cx + 32, box[1]), (cx - 32, box[1])
    ajarmap.recess(m, da, db, (0, -1), RISE, CAPSULE_DOOR, NIGHT_WEST, far_colour=TIME)
    m.line(da, db, upper="AJYB3", dontpegtop=True)
    return box


def night(m, x, y, length=NIGHT_LEN):
    """The night room AFTER, as ajarmap.way_home builds it but `length` long, with no door of its own: x..x + length,
    y..y + 256, the rug its whole length, a pair of candelabra every 256. Its west end (NIGHT_WEST, the time door's
    look) is the capsule door's other end; its east end, the brass frame's recess (no frame: nothing hangs there), is
    the mouth: a line portal (NIGHT_MOUTH) onto the true cell's south wall (CELL_SOUTH)."""
    ajarmap.room(m, [x, x + length], [y, y + 96, y + 160, y + 256], lambda i, j: j == 1, ceil=160, light=150,
                 wall="AJXW2", ftex="AJXG2", rug="AJXR2", ctex="AJXC2")
    lo, hi = y + 128 - 32, y + 128 + 32
    ajarmap.recess(m, (x, lo), (x, hi), (-1, 0), 0, NIGHT_WEST, CAPSULE_DOOR, far_colour=TIME)
    ajarmap.recess(m, (x + length, lo), (x + length, hi), (1, 0), 0, NIGHT_MOUTH, CELL_SOUTH, arch="far",
                   trim=("AJXA", "AJXAF"))
    for cx in range(32, length, 256):
        for cy in (48, 208):
            m.thing(x + cx, y + cy, 35)


def slam(m, x, y):
    """A spot down the street where a wall is heard to fall when he steps onto the gallery (loop.zs Seize)."""
    m.thing(x, y, MAPSPOT, id=SLAM_T)
