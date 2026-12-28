"""The rig lab (map RIG, "Ajar: the rig lab"): MAP=RIG ./run.sh

MAP34's manned room as it is to be built (PLAN.md, "The rig: six posts, a crew of four" and "The rig, as to be built
(map RIG ...)"; the lab's report "The rig lab (built 2026-12-09)"): one room of goes in two times, six posts, a limit of
four goes, the fist only. The rules are src/zscript/crew.zs (the manned room lab's) and src/zscript/rig.zs (the crew
board, the plate), the tests src/zscript/rigtest.zs (MAP=RIG MODE=1, 3..9 tools/smoke.sh), the model tools/puzzle34.py.
The room is made by rig_room(), which MAP34's generator is to call (moved, with ids of its own), as PDOX's rooms are.

The hall (compass as on the automap; sizes in the room's own coordinates, its south-west corner at `at`; floors over
`z`): 1408 wide, 1600 deep, ceiling 320; THEN is NOW + (0, 4096).
  N, the near side (x 0..544, y 896..1472, floor 0): the room is come into by a drop of 64 from the west into a neck
    at N's floor (x -32..0, y 960..1088, open to N; the room's zone begins 16 past the drop, so that once the room is
    on he cannot step back onto the ledge; the caller's way in ends at x -32) and onto N (the landing about (32,
    1024)); post E just north of the landing, its lever a on the west wall; the first crew board
    on the west wall beyond it, the plate TEST RIG. CREW OF FOUR over the board; north of the board N's START lever
    (y 1416..1464, its plate START over it).
  START (PLAN.md, "MAP34: the rig's minute waits for START"): nothing in the rig runs until he throws a START lever
    (crew.zs AjarCrewStart, one thing each, its tid the lever line's Thing_Activate). N's for the first go (he comes
    into the room on N), F's for every later go (he comes out of the box into F); its spot 40 off the wall before it.
    The model's selves begin there (puzzle34: NS, FS). Each is a picture as high as its wall (gfx_rig AJKS320).
  Every post shows its name (puzzle34.NAMES: STAIR, BRIDGE 2, BRIDGE 1, SPAN, SHUTTER, BOOTH DOOR) on the boards and on
    a brass plate at the post: over each lever, on the booth's south wall (P2), on the gallery's east wall (P3). Each
    lever is a picture as high as its wall on the hall's own wall (gfx_rig: AJKV320, AJKV224).
  The pit (floor -96): trench 1 (y 576..896, x 0..544) with bridge b1 (x 192..320; down -80, up 0); the gap between N
    and F (x 544..864, y 576..1472: 320 wide, no bridge); trench 2 (x 864..1280, y 576..896) with bridge b2 (x
    1136..1264) and the booth standing in it.
  M (x 0..704, y 128..576) and Q (x 784..1280), floor 0, the wall between them 80 thick: the shutter s (y 448..512)
    and a window (y 224..432) in it.
  F, the far side (x 864..1408, y 896..1472): time door 1 (the box's) and the second board with the plate TEST RIG
    over it on its east wall, the way on W (an AjarCrewWay) in the same wall north of them (y 960..1024), F's START
    lever between W and time door 1 (y 1096..1144, its plate START over it); the stair (x 960..1280, y
    1344..1472, eight steps rising east from its foot at the west, flat until lever a) up to the north gallery.
  The booth (x 880..1104, y 656..880, floor -32) in trench 2, south of F: in from F by a step down 32 (one way), out
    by the shutter x (x 1024..1088) and a step of 16 each side of it; post P2 on the plate that holds s; windows west
    (across the gap onto M), south (onto Q, and through the wall's window onto M) and east (onto trench 2 and the
    south gallery's east part); its own time door in its south wall.
  The north gallery (y 1472..1600, floor 96, railed; the stair's head at x 1200..1280): post P1 at its east end, its
    lever c on the east wall; the clocked doorway cdN in the north wall at its west end (x 32..96), fixed.
  The south gallery (y 0..128, floor 96, railed): the clocked doorway cdS in the south wall at its west end, fixed; post
    P5 by it, its lever b on the south wall; the middle span (x 544..864; down -96, up 96: a slot with a time door
    while it is down); the east part, carried round the south-east corner along the east wall (x 1280..1408) to F's
    south edge, where post P3 stands on the plate that holds x, with a drop of 96 into F.
  THEN: the hall whole and plain (floor 0, out of reach), both galleries and a cross-walk along the west wall (x
    0..128) joining them, railed; off its middle the balcony (x 128..416, y 736..864) with post P4, lever d on the
    face of a pillar at its end (x 416..448). Lever d THEN moves NOW's span (a long cause of the room).
  Time doors (hall lines 3001 + 100 k ..): 1 F (the box's), 2 trench 1, 3 the gap (both at the pit's floor), 4 M, 5
    Q, 6 the booth, 7 the north gallery, 8 THEN (the cross-walk), 9 the south gallery west, 10 its east part (the east
    wall), 11 the span's slot. N has none of its own (the trench's). The box lies east of the hall.
The posts and the walks are puzzle34's (the specification's), the walks asserted against the built map.
"""
import ajarthen
import ajartime
import gfx_rig
import puzzle34
from ajarthen import Times, CLOCK_ONLY, CLOCK_TRIM, NOW, THEN
from map_pdox import pdox_shutter, PDOX_CAUSE_T, PDOX_ROOM_T
from udmf import Map, rect

CREW_ROOM_T, POST_T, CREW_WAY_T = 20440, 20441, 20442      # crew.zs
BOARD_T, RIG_PLATE_T = 20450, 20451                         # rig.zs: the crew board, the plate TEST RIG. CREW OF FOUR
OFF = 4096
REACH = 28                      # crew.zs AjarPost.REACH: a self's middle within this of the spot is on the post
MARK, MARK_FLAT = 32, "AJKMARK"  # the floor mark of a post without a plate: a square of another flat (gfx_rig), its
                                # corners within REACH of the spot (so that one who stands anywhere on it is on the
                                # post: a 64 square's corners are 45 off) and on the grid of 8; the player's own width
WALK = 8 * 35                   # a walk, units a second
RADIUS = 16
NECK_LONG = 32                  # the neck of the way in (x -32..0 at N's floor): the drop of 64 is at its west edge
HALL_NOW, HALL_THEN, PIT, BRIDGE, GALLERY = 0xD4D8DC, 0xF0E2C4, 0x9C9890, 0xA8C0E0, 0xDCE8D4
BOOTH, FAR, BOX, OUT = 0xE8DCD0, 0xE0E4D8, 0xFFE8C0, 0xE0F0D8

# the ids of the lab (MAP34 gives its own): causes' tids a b c d, their sector tags, the shutters', the way on's, the
# clocked doorways' frames (+ THEN_ID THEN) and their doors' numbers, the posts' tids (the boards read them)
IDS = dict(cause=dict(stair=31, b1=32, b2=33, span=34), tag=dict(stair=11, b1=12, b2=13, span=14), s=21, x=22, way=23,
           frame_n=101, frame_s=102, door_n=0, door_s=1, post=dict(E=41, P1=42, P5=43, P4=44, P2=45, P3=46),
           start=dict(N=47, F=48))
START_T = 20452                 # crew.zs: AjarCrewStart, a START lever of a manned room (its tid: the lever line's)
START_PLATE = 7                 # AjarRigPlate args[0]: the plate START (gfx_rig AJKPH0)

# the specification's walks (puzzle34.WALKS); where the built map could not keep one within a quarter-second, the
# number it keeps instead (PLAN.md, "The rig lab (built 2026-12-09)", the walks)
SPEC_WALKS = dict(puzzle34.WALKS)
MOVED = {"P5_P3": "the south gallery runs the hall's width and round the corner to F's south edge",
         "P3_F": "F's walks are reckoned from before time door 1, west of the drop",
         "F_W": "W is at F's east end, by time door 1"}
SPEC_WALKS.update(P5_P3=6.5, P3_F=1.5, F_W=1)


def rig_room(m, t, k, *, at=(0, 0), z=0, ids=IDS, limit=puzzle34.LIMIT, fist=True, look=None, name="the rig"):
    """The rig as room of goes `k` with its south-west corner at `at`, its floors over `z`; THEN is t's copy. Builds
    the hall at both times, its box (east of it), time doors, zones, posts, causes, shutters, the way on W (its far
    side, east of x 1424, is the caller's), the boards, the START levers and the neck of the way in (x -32..0: the
    caller's way in ends at its west edge, 64 over N). Returns {"landing", "way" (W's mouth on the far side), "walks"
    (measured, seconds at a walk), "regions", "zones", "neck", "starts" (each START's spot)}. Asserts its walks,
    sights and the model."""
    X, Y = at
    OFF = t.off[1]
    FL, PT, GL, CE = z, z - 96, z + 96, z + 320

    def P(x, y):
        return (X + x, Y + y)

    def B(x1, y1, x2, y2):
        return (X + x1, Y + y1, X + x2, Y + y2)

    def T(x, y):                                # a point of the copy THEN
        return (X + x, Y + y + OFF)

    tag, tid = ids["tag"], ids["cause"]
    first = len(m.polys)
    # the posts without a plate, their spots (NOW's coordinates; P4's is THEN's), marked on the floor
    marks = {"E": P(40, 1120), "P1": P(1376, 1536), "P5": P(320, 40), "P4": P(384, 800)}

    def marked(make, box, spot, **k):
        """The floor `box` made by make(rect, **k) in pieces round the mark centred on `spot` (columns, so that the
        walls at the box's sides are not cut by it); the mark's flat is MARK_FLAT."""
        x1, y1, x2, y2 = box
        h = MARK // 2
        mx1, my1, mx2, my2 = spot[0] - h, spot[1] - h, spot[0] + h, spot[1] + h
        assert x1 < mx1 and mx2 < x2 and y1 < my1 and my2 < y2, f"{name}: a mark at {spot} leaves its floor"
        for r in ((x1, y1, mx1, y2), (mx1, y1, mx2, my1), (mx1, my2, mx2, y2), (mx2, y1, x2, y2)):
            make(r, **k)
        make((mx1, my1, mx2, my2), **dict(k, ftex=MARK_FLAT))

    def now_room(r, **k):
        m.sector(rect(*r), **k)

    shutters = {}                               # sector index: how high it opens (the walks are measured open)
    windows = []                                # (seen through, never walked)
    # --- NOW -----------------------------------------------------------------------------------------------------
    marked(now_room, B(0, 896, 544, 1472), marks["E"], floor=FL, ceil=CE, light=200, color=HALL_NOW)     # N
    # the neck: the way in's last 32 at N's floor, open to N; the caller's way in ends at its west edge, the lip of
    # the drop of 64 (PLAN.md, "MAP34: the rig's dead end after the plate that forgets")
    NECK = B(-NECK_LONG, 960, 0, 1088)
    neck = m.sector(rect(*NECK), floor=FL, ceil=CE, light=200, color=HALL_NOW)
    m.sector(rect(*B(0, 576, 192, 896)), floor=PT, ceil=CE, light=168, color=PIT)                       # trench 1
    m.sector(rect(*B(192, 576, 320, 896)), floor=z - 80, ceil=CE, light=192, color=BRIDGE, id=tag["b1"],  # b1
             raw={"user_floors": 1, "user_f0": z - 80, "user_f1": FL})
    m.sector(rect(*B(320, 576, 544, 896)), floor=PT, ceil=CE, light=168, color=PIT)
    for b in ((544, 576, 704, 1472), (704, 640, 784, 1472), (784, 576, 864, 1472)):                     # the gap
        m.sector(rect(*B(*b)), floor=PT, ceil=CE, light=160, color=PIT)
    for b in ((864, 576, 1136, 640), (1120, 640, 1136, 896), (1264, 576, 1280, 896)):                    # trench 2
        m.sector(rect(*B(*b)), floor=PT, ceil=CE, light=168, color=PIT)
    m.sector(rect(*B(1136, 576, 1264, 896)), floor=z - 80, ceil=CE, light=192, color=BRIDGE, id=tag["b2"],  # b2
             raw={"user_floors": 1, "user_f0": z - 80, "user_f1": FL})
    m.sector(rect(*B(0, 128, 704, 576)), floor=FL, ceil=CE, light=200, color=HALL_NOW)                  # M
    m.sector(rect(*B(784, 128, 1280, 576)), floor=FL, ceil=CE, light=200, color=HALL_NOW)               # Q
    # F, with the stair along the north gallery's face: eight steps rising east, flat until lever a
    m.sector(rect(*B(864, 896, 1408, 1344)), floor=FL, ceil=CE, light=200, color=FAR)
    m.sector(rect(*B(864, 1344, 960, 1472)), floor=FL, ceil=CE, light=200, color=FAR)
    for i in range(8):
        m.sector(rect(*B(960 + 40 * i, 1344, 1000 + 40 * i, 1472)), floor=FL, ceil=CE, light=208, color=GALLERY,
                 id=tag["stair"], raw={"user_floors": 1, "user_f0": FL, "user_f1": FL + 12 * (i + 1)})
    m.sector(rect(*B(1280, 1344, 1408, 1472)), floor=FL, ceil=CE, light=200, color=FAR)
    # the galleries
    marked(now_room, B(0, 1472, 1408, 1600), marks["P1"], floor=GL, ceil=CE, light=216, color=GALLERY)  # north
    marked(now_room, B(0, 0, 544, 128), marks["P5"], floor=GL, ceil=CE, light=216, color=GALLERY)       # south, west
    m.sector(rect(*B(544, 0, 864, 128)), floor=PT, ceil=CE, light=192, color=BRIDGE, id=tag["span"],    # the span
             raw={"user_floors": 1, "user_f0": PT, "user_f1": GL})
    m.sector(rect(*B(864, 0, 1280, 128)), floor=GL, ceil=CE, light=216, color=GALLERY)                  # south, east
    m.sector(rect(*B(1280, 0, 1408, 896)), floor=GL, ceil=CE, light=216, color=GALLERY)                 # ... round the corner
    for a, b in ((P(0, 1472), P(1200, 1472)), (P(1280, 1472), P(1408, 1472)),                          # railings: the stair's
                 (P(0, 128), P(704, 128)), (P(784, 128), P(1280, 128)), (P(1280, 128), P(1280, 896))):  # head and P3's drop open
        ajarthird_railing(m, a, b)
    # the wall between M and Q (x 704..784): s, and a window beside it
    shutters[ajartime.shutter(m, P(704, 448), P(704, 512), (1, 0), FL, ids["s"], thick=80)] = 96
    windows.append(window(m, P(704, 224), P(704, 432), (1, 0), FL, thick=80, sill=48, top=88))  # onto Q: a sill 48
    #   up and a head 8 under s's, so that it reads as a window and not as a second way
    mq = m.sectors[windows[-1]]
    assert mq["floor"] - FL >= 40 and mq["ceil"] - FL < 96, f"{name}: the window beside s reads as a way"
    # the booth in trench 2 (outer walls x 864..1120, y 640..896)
    m.sector(rect(*B(880, 656, 1024, 880)), floor=z - 32, ceil=z + 96, light=224, color=BOOTH)
    m.sector(rect(*B(1024, 720, 1104, 880)), floor=z - 32, ceil=z + 96, light=224, color=BOOTH)        # (its door south)
    m.sector(rect(*B(896, 880, 960, 896)), floor=z - 32, ceil=z + 96, light=210, color=BOOTH)           # in: a step down
    shutters[ajartime.shutter(m, P(1024, 880), P(1088, 880), (0, 1), z - 16, ids["x"])] = 96              # out: x
    windows.append(window(m, P(880, 672), P(880, 768), (-1, 0), z - 32))         # west, across the gap onto M
    windows.append(window(m, P(944, 656), P(1008, 656), (0, -1), z - 32))        # south, onto Q
    windows.append(window(m, P(1104, 752), P(1104, 848), (1, 0), z - 32))        # east, onto P3
    # --- THEN: the hall whole and plain; the galleries, the cross-walk and the balcony ------------------------------
    t.then.sector([P(128, 128), P(128, 736), P(448, 736), P(448, 864), P(128, 864), P(128, 1472), P(1408, 1472),
                   P(1408, 128)], floor=FL, ceil=CE, light=232, color=HALL_THEN)
    t.then.room(B(0, 1472, 1408, 1600), floor=GL, ceil=CE, light=232, color=HALL_THEN)
    t.then.room(B(0, 0, 1408, 128), floor=GL, ceil=CE, light=232, color=HALL_THEN)
    t.then.room(B(0, 128, 128, 1472), floor=GL, ceil=CE, light=232, color=HALL_THEN)                    # the cross-walk
    marked(t.then.room, B(128, 736, 416, 864), marks["P4"], floor=GL, ceil=CE, light=240, color=HALL_THEN)  # the balcony; the
                                                                                                    # pillar x 416..448
    for a, b in ((T(128, 1472), T(1408, 1472)), (T(128, 128), T(1408, 128)), (T(128, 128), T(128, 736)),
                 (T(128, 864), T(128, 1472)), (T(128, 736), T(416, 736)), (T(416, 864), T(128, 864))):
        ajarthird_railing(m, a, b)
    # --- the clocked doorways, fixed: cdN (north wall, the north gallery's west end) and cdS (south wall) -------------
    for c in t.copies:
        c.frame(P(32, 1600), P(96, 1600), (0, 1), ids["frame_n"], GL, only=CLOCK_ONLY, trim=CLOCK_TRIM)
        c.frame(P(96, 0), P(32, 0), (0, -1), ids["frame_s"], GL, only=CLOCK_ONLY, trim=CLOCK_TRIM)
    t.clocked(X + 64, Y + 1568, 90, frame=ids["frame_n"], n=ids["door_n"])
    t.clocked(X + 64, Y + 32, 270, frame=ids["frame_s"], n=ids["door_s"])
    m.thing(X + 480, Y + 1000, PDOX_ROOM_T, args=(k, 0, 0, ids["frame_n"]))        # the room's (causes put back ...)
    m.thing(X + 480, Y + 1040, PDOX_ROOM_T, args=(0, 0, 0, ids["frame_s"]))        # cdS: it only nails
    # --- causes and levers ------------------------------------------------------------------------------------------
    for i, what in enumerate(("stair", "b1", "b2")):                              # NOW, live NOW
        m.thing(X + 400 + 32 * i, Y + 960, PDOX_CAUSE_T, id=tid[what], args=(2, tag[what], 0, 0, 0))
    t.then.thing(X + 700, Y + 1000, PDOX_CAUSE_T, id=tid["span"], args=(2, tag["span"], 0, 0, 0))   # d, THEN
    # each lever a picture as high as its wall, on the hall's own wall (gfx_rig: AJKV<h>), so that the wall runs on
    # unbroken behind the switch and the picture is not begun again over it (Vadim, 2026-12-09: "on the top there's
    # another switch (near the ceiling)": E's was MAP11's lab wall, 256 high, on N's 320)
    # (the room's own coordinates, NOW's: P4's is THEN's less OFF)
    levers = {"E": ((0, 1088), (0, 1152), "stair", NOW, CE - FL), "P1": ((1408, 1568), (1408, 1504), "b2", NOW, CE - GL),
              "P5": ((352, 0), (288, 0), "b1", NOW, CE - GL), "P4": ((416, 832), (416, 768), "span", THEN, CE - GL)}
    for post, (a, b, what, when, h) in levers.items():
        a, b = (T(*a), T(*b)) if when == THEN else (P(*a), P(*b))
        m.cut(a, b)
        m.line(a, b, special=130, args=(tid[what],), playeruse=True, repeatspecial=True, mid=gfx_rig.lever_name(h),
               exact=True, dontpegbottom=True)
    lever_floor = {"E": FL, "P1": GL, "P5": GL, "P4": GL}
    g0 = Geo(m, first, {})
    for post, (a, b, what, when, h) in levers.items():
        si = g0.at((X + (a[0] + b[0]) / 2 + (b[1] - a[1]) / 8, Y + (a[1] + b[1]) / 2 - (b[0] - a[0]) / 8
                    + (OFF if when == THEN else 0)))
        s = m.sectors[si]
        assert (s["floor"], s["ceil"] - s["floor"]) == (lever_floor[post], h), \
            f"{name}: {post}'s lever is not as high as its wall ({s['ceil'] - s['floor']} high, the picture {h})"
        assert s["wall"] == "AJWALL", f"{name}: {post}'s lever stands on {s['wall']}, its picture on AJWALL"
    # --- the START levers (crew.zs AjarCrewStart; PLAN.md, "MAP34: the rig's minute waits for START"): N's on the west
    # wall north of the board, F's on the east wall between W and time door 1; each a picture START_W wide and as
    # high as its wall (gfx_rig AJKS320), laid from the wall's column START_SHIFT: the wall piece before it on its line
    # ends there (N: 1152..1416, 264 = 128 * 2 + 8; F: 1152..1144). The thing stands on its spot, 40 off the wall,
    # facing the lever; its tid is the line's Thing_Activate
    starts = {"N": ((0, 1416), (0, 1464), (40, 1440), 180), "F": ((1408, 1144), (1408, 1096), (1368, 1120), 0)}
    for side, (a, b, spot, ang) in starts.items():
        assert abs(a[1] - b[1]) == gfx_rig.START_W and a[0] == b[0]
        m.cut(P(*a), P(*b))
        m.line(P(*a), P(*b), special=130, args=(ids["start"][side],), playeruse=True, repeatspecial=True,
               mid=gfx_rig.start_name(), exact=True, dontpegbottom=True)
        m.thing(X + spot[0], Y + spot[1], START_T, angle=ang, id=ids["start"][side], args=(k,))
        si = g0.at((X + a[0] + (b[1] - a[1]) / 8, Y + (a[1] + b[1]) / 2))
        s = m.sectors[si]
        assert (s["floor"], s["ceil"] - s["floor"]) == (FL, gfx_rig.START_H), \
            f"{name}: {side}'s START lever is not as high as its wall ({s['ceil'] - s['floor']} high, the picture {gfx_rig.START_H})"
        assert s["wall"] == "AJWALL", f"{name}: {side}'s START lever stands on {s['wall']}, its picture on AJWALL"
        assert abs(spot[0] - a[0]) == 40 and min(a[1], b[1]) < spot[1] < max(a[1], b[1]), f"{name}: {side}'s START spot"
    # --- the posts: E, P1, P5 NOW; P4 THEN; P2 and P3 on their plates ----------------------------------------------
    spots = {"E": (marks["E"], 180), "P1": (marks["P1"], 0), "P5": (marks["P5"], 270), "P4": ((marks["P4"][0], marks["P4"][1] + OFF), 0),
             "P2": (P(912, 704), 180), "P3": (P(1344, 856), 90)}
    for name_, (where, frm, to, act, what) in puzzle34.POSTS.items():
        (x, y), ang = spots[name_]
        m.thing(x, y, POST_T, angle=ang, id=ids["post"][name_],
                args=(k, frm, to, tid[what] if act is not None else 0, act or 0))
    # each mark lies on its post's spot, wholly within REACH of it (crew.zs: one whose middle stands anywhere on it is on
    # the post), at the post's floor
    for n, c in marks.items():
        (x, y), _ = spots[n]
        h = MARK // 2
        mk = [si for si in range(first, len(m.polys)) if m.sectors[si].get("ftex") == MARK_FLAT
              and min(q[0] for q in m.polys[si]) == x - h and min(q[1] for q in m.polys[si]) == y - h]
        assert len(mk) == 1, f"{name}: post {n} has {len(mk)} marks under its spot"
        poly = m.polys[mk[0]]
        assert all(((q[0] - x) ** 2 + (q[1] - y) ** 2) ** 0.5 < REACH for q in poly), f"{name}: {n}'s mark is wider than its reach"
        assert all(abs(q[0] - x) == h and abs(q[1] - y) == h for q in poly), f"{name}: {n}'s mark is not centred on its spot"
    ajartime.shutter_plate(m, *spots["P2"][0], ids["s"])
    ajartime.shutter_plate(m, *spots["P3"][0], ids["x"])
    m.thing(X + 480, Y + 1080, CREW_ROOM_T, args=(k, limit, ids["way"], int(fist)))
    # --- the way on W, worked from the far side (x 1424 on is the caller's) ----------------------------------------
    shutters[pdox_shutter(m, P(1424, 960), P(1424, 1024), (-1, 0), FL, ids["way"], CREW_WAY_T)] = 96
    # --- the boards and the plates: on N's west wall beside E, on F's east wall by time door 1 --------------------
    # (rig.zs: the board 230 across, 145 high; gfx_rig's BOARD_W, BOARD_H at its SCALE). Along each wall nothing
    # overlaps (8 or more between) and all stays on the wall
    BW, BH = gfx_rig.BOARD_W * gfx_rig.SCALE, gfx_rig.BOARD_H * gfx_rig.SCALE
    PW, PH = gfx_rig.PLATE_W, gfx_rig.PLATE_H
    BOARD_Z, PLATE_Z, GAP = 8, 48, 8

    def span(c, w):
        return (c - w / 2, c + w / 2)

    def apart(what, run, items):
        """`items` (what, (from, to)) along one wall: each on the wall's solid run, and GAP or more apart."""
        for n_, (lo, hi) in items:
            assert run[0] <= lo and hi <= run[1], f"{name}: on {what}, {n_} ({lo:.0f}..{hi:.0f}) leaves the wall {run}"
        s = sorted(items, key=lambda it: it[1][0])
        for (n1, (_, hi)), (n2, (lo, _)) in zip(s, s[1:]):
            assert lo - hi >= GAP, f"{name}: on {what}, {n1} and {n2} are {lo - hi:.0f} apart"

    # the posts' name plates (gfx_rig: AJKPB0..G0, AjarRigPlate args[0] 1..6 by puzzle34.ORDER), each at its post's
    # time: over each lever, centred on its piece, the bottom 88 over the post's floor (the lever's iron plate ends 78
    # up; a figure at the lever, 56 high, does not hide it); P2's and P3's on the wall one coming to the plate faces,
    # the bottom 64 over that floor. (where along the wall, the wall's run, its floor, the height over it)
    LEVER_TOP, FIGURE_H = 52 + 26, 56                   # gfx.lever: the switch's plate to 26 over its middle, 52 up
    # Each name plate carries the post's own lamp (Vadim, 2026-12-09: "Can we also mark posts?"; rig.zs: the board's
    # AjarCrewLamp, 1.5 times its size, showing what the post's row on the board shows): just right of the plate as one
    # facing it sees it, its middle at the plate's; P2's over the plate (its wall, between the booth's corner and its
    # south window, is 64 long and the plate 62). AjarRigPlate args: the post (1..6), the lamp's middle along the
    # plate's right from the plate's, the lamp's foot over the plate's, the fight
    LAMP, LAMP_GAP = gfx_rig.LAMP_D * gfx_rig.POST_LAMP_SCALE, 2
    plates = {"E": ((1, 1120), 0, FL, 88), "P1": ((1407, 1536), 180, GL, 88), "P5": ((320, 1), 90, GL, 88),
              "P4": ((415, 800 + OFF), 180, GL, 88), "P2": ((912, 657), 90, z - 32, 64), "P3": ((1407, 840), 180, GL, 64)}
    plate_span = {}
    for i, post in enumerate(puzzle34.ORDER):
        (px, py), ang, fl, up = plates[post]
        w, h = gfx_rig.name_size(post)
        c = py if ang in (0, 180) else px
        right = {0: 1, 180: -1, 90: -1, 270: 1}[ang]          # the plate's right along the wall's coordinate
        if post == "P2":
            along, lamp_up = 0, h + LAMP_GAP
            plate_span[post] = span(c, max(w, LAMP))
        else:
            along, lamp_up = round(w / 2 + LAMP_GAP + LAMP / 2), round((h - LAMP) / 2)
            lamp_c = c + right * along
            plate_span[post] = (min(c - w / 2, lamp_c - LAMP / 2), max(c + w / 2, lamp_c + LAMP / 2))
        assert fl + up + lamp_up + LAMP < CE, f"{name}: {post}'s lamp meets the ceiling"
        if post in levers:
            a, b = levers[post][:2]
            piece = (min(a[1], b[1]), max(a[1], b[1])) if a[0] == b[0] else (min(a[0], b[0]), max(a[0], b[0]))
            assert abs(c - sum(piece) / 2 - (OFF if post == "P4" else 0)) < 1, \
                f"{name}: {post}'s name plate is not centred over its lever"
            assert up >= LEVER_TOP + 8 and up >= FIGURE_H, f"{name}: {post}'s name plate is hidden"
        else:
            assert 56 <= up <= 72, f"{name}: {post}'s name plate is not at eye height"
        m.thing(X + px, Y + py, RIG_PLATE_T, angle=ang, height=float(up), args=(i + 1, along, lamp_up, k))

    def with_plate(post):
        a, b = levers[post][:2]
        lo, hi = (min(a[1], b[1]), max(a[1], b[1])) if a[0] == b[0] else (min(a[0], b[0]), max(a[0], b[0]))
        if post == "P4":
            lo, hi = lo + OFF, hi + OFF
        return (f"lever {puzzle34.NAMES[post]} and its plate", (min(lo, plate_span[post][0]), max(hi, plate_span[post][1])))

    # the START levers' plates (AjarRigPlate args[0] START_PLATE, frame H, no lamp): centred over the lever, 88 up as
    # the posts' plates over theirs
    sw, _ = gfx_rig.name_size(gfx_rig.START_NAME)
    start_item = {}
    for side, (a, b, spot, ang) in starts.items():
        c = (a[1] + b[1]) / 2
        m.thing(X + a[0] + (1 if side == "N" else -1), Y + c, RIG_PLATE_T, angle=0 if side == "N" else 180,
                height=88.0, args=(START_PLATE, 0, 0, k))
        assert 88 >= LEVER_TOP + 8 and FL + 88 + gfx_rig.NAME_H < CE
        lo, hi = min(a[1], b[1]), max(a[1], b[1])
        start_item[side] = ("lever START and its plate", (min(lo, c - sw / 2), max(hi, c + sw / 2)))
    # N's west wall (x 0): solid from the neck's mouth (y 1088) to the north gallery's railing (1472): lever E's piece
    # (1088..1152) with its plate, then the board (moved south to the first free place, 2026-12-10, so that START fits
    # north of it), the plate TEST RIG over the board (the board 230 across: it does not fit beside), START at the
    # north end
    n_run, e_item = (1088, 1472), with_plate("E")
    nb = e_item[1][1] + GAP + BW / 2
    npl = (nb, BOARD_Z + BH + 12)
    assert FL + npl[1] + PH < CE, f"{name}: the plate TEST RIG over N's board meets the ceiling"
    apart("N's west wall", n_run, [e_item, ("the board", span(nb, BW)), start_item["N"]])
    m.thing(X + 1, Y + nb, BOARD_T, angle=0, height=float(BOARD_Z), args=(k,))
    m.thing(X + 1, Y + npl[0], RIG_PLATE_T, angle=0, height=float(npl[1]))
    # F's east wall (x 1408, y 896..1472): W (960..1024), START (where the plate TEST RIG hung until 2026-12-10), time
    # door 1 (1152..1216), the board with the plate TEST RIG over it, as on N
    fb = (1216 + GAP + 1472) / 2
    fpl = (fb, BOARD_Z + BH + 12)
    apart("F's east wall", (896, 1472), [("W", (960, 1024)), start_item["F"],
                                         ("time door 1", (1152, 1216)), ("the board", span(fb, BW))])
    m.thing(X + 1407, Y + fb, BOARD_T, angle=180, height=float(BOARD_Z), args=(k,))
    m.thing(X + 1407, Y + fpl[0], RIG_PLATE_T, angle=180, height=float(fpl[1]))
    # the other posts' walls: P1's, the north gallery's east wall; P5's, the south gallery's south wall east of cdS
    # (time door 9 at 384..448); P4's, the pillar's face THEN; P2's, the booth's south wall between its south-west
    # corner and its south window; P3's, the south gallery's east wall (time door 10 at 384..448)
    apart("the north gallery's east wall", (1472, 1600), [with_plate("P1")])
    apart("the south gallery's south wall", (96, 544), [with_plate("P5"), ("time door 9", (384, 448))])
    apart("the pillar THEN", (736 + OFF, 864 + OFF), [with_plate("P4")])
    apart("the booth's south wall", (880, 944), [("the plate SHUTTER", plate_span["P2"])])
    apart("the south gallery's east wall", (0, 896), [("the plate BOOTH DOOR", plate_span["P3"]),
                                                       ("time door 10", (384, 448))])

    # --- time doors, the box, the zones ----------------------------------------------------------------------------
    doors = [(P(1408, 1152), P(1408, 1216), (1, 0), FL, FAR), (P(0, 704), P(0, 768), (-1, 0), PT, PIT),
             (P(784, 640), P(720, 640), (0, -1), PT, PIT), (P(0, 256), P(0, 320), (-1, 0), FL, HALL_NOW),
             (P(784, 144), P(784, 208), (-1, 0), FL, HALL_NOW), (P(1104, 720), P(1040, 720), (0, -1), z - 32, BOOTH),
             (P(640, 1600), P(704, 1600), (0, 1), GL, GALLERY), (T(0, 384), T(0, 448), (-1, 0), GL, HALL_THEN),
             (P(448, 0), P(384, 0), (0, -1), GL, GALLERY), (P(1408, 384), P(1408, 448), (1, 0), GL, GALLERY),
             (P(736, 0), P(672, 0), (0, -1), PT, PIT)]
    for j, (a, b, out, fl, colour) in enumerate(doors, 1):
        ajartime.hall_door(m, k, j, a, b, out, fl, color=colour)
    BOXR = B(1760, 1088, 1952, 1280)
    m.sector(rect(*BOXR), floor=FL, ceil=z + 160, light=210, color=BOX)
    ajartime.box_door(m, k, 1, P(1760, 1152), P(1760, 1216), (-1, 0), FL, color=BOX)
    ajartime.zone(m, k, 1, *BOXR, grow=64)
    ajartime.anew(m, X + 1950, Y + 1184, 180)
    zones = [B(-80, -80, 1440, 944), B(0, 944, 1408, 1680), B(1408, 1088, 1488, 1280),   # not W (y 960..1024 east of 1408)
             B(-NECK_LONG + RADIUS, 960, 0, 1088)]                                         # the neck, 16 past the lip
    zone_then = (X - 80, Y + OFF - 80, X + 1488, Y + OFF + 1680)
    for zz in zones + [zone_then]:
        ajartime.zone(m, k, 0, *zz, goes=True)
    assert zones[0][2] < BOXR[0] - 64 and zones[2][2] < BOXR[0] - 64, "the hall's zone and the box's overlap"
    # the way in: the room begins only once the body is wholly past the lip (a place on the ledge is never in the room,
    # a place in the room never on the ledge: once the room is on he cannot step back onto the ledge and out of it,
    # which ended the room for good; the plate that forgets puts him back where he first stood, so on the room's floor)
    lip = NECK[0]
    assert all(zz[0] - lip >= RADIUS for zz in zones + [zone_then] if zz[1] < NECK[3] and zz[3] > NECK[1]), \
        f"{name}: on the way in, the room's zone begins less than a player's radius (16) past the lip of the drop"
    assert m.sectors[neck]["floor"] == m.sectors[first]["floor"] == FL, f"{name}: the neck's floor is not N's"

    # --- no dead end: from every place, at both settings of every cause, a time door on foot -----------------------
    R = {"N": B(0, 896, 544, 1472), "neck": NECK, "T1w": B(0, 576, 192, 896), "b1": B(192, 576, 320, 896),
         "pit": B(320, 576, 864, 1472), "T2": B(864, 576, 1136, 640), "b2": B(1120, 576, 1280, 896),
         "M": B(0, 128, 704, 576), "Q": B(784, 128, 1280, 576), "F": B(864, 896, 1408, 1472),
         "booth": B(880, 656, 1104, 896), "GN": B(0, 1472, 1408, 1600), "GSw": B(0, 0, 544, 128),
         "span": B(544, 0, 864, 128), "GSe": B(864, 0, 1408, 896), "then": (X, Y + OFF, X + 1408, Y + OFF + 1600)}
    DOORS = {"F": [P(1408, 1184)], "T1w": [P(0, 736)], "pit": [P(752, 640)], "M": [P(0, 288)], "Q": [P(784, 176)],
             "booth": [P(1072, 720)], "GN": [P(672, 1600)], "then": [T(0, 416)], "GSw": [P(416, 0)],
             "GSe": [P(1408, 416)], "span": [P(704, 0)]}
    always = [("neck", "N", True), ("N", "T1w"),("N", "b1"), ("N", "pit"), ("M", "T1w"), ("M", "b1"), ("M", "pit"), ("b1", "T1w", True),
              ("b1", "pit", True), ("pit", "T2", True), ("Q", "pit"), ("Q", "T2"), ("Q", "b2"), ("F", "pit"),
              ("F", "b2"), ("b2", "T2", True), ("F", "booth"), ("GSw", "span"), ("GSe", "span"), ("GSe", "F"),
              ("GN", "then", True), ("GSw", "then", True)]
    up = [("N", "b1", True), ("M", "b1", True), ("Q", "b2", True), ("F", "b2", True), ("F", "GN", True),
          ("GSw", "span", True), ("GSe", "span", True), ("M", "Q", True), ("booth", "F")]
    ajartime.on_foot(name, R, always, DOORS)                    # every cause at its first setting, the shutters shut
    upr = dict(R, T1w=R["T1w"])                                 # every cause thrown, the shutters open: b1 and b2 up
    ajartime.on_foot(name + " (thrown)", upr,                   # cut the pit (the bridges at 0 are no step from it)
                     [l for l in always if l[:2] not in {("b1", "T1w"), ("b1", "pit"), ("b2", "T2")}] + up, DOORS)
    regions = dict(R)
    then_floor = [si for si in range(first, len(m.polys)) if m.sectors[si]["color"] == HALL_THEN
                  and m.sectors[si]["floor"] == FL]           # THEN's hall floor: out of reach (railed)
    ajartime.covers(m, name, first, R, zone=(X - 80, Y - 80, X + 1488, Y + 1680), exempt=list(shutters) + windows)
    ajartime.covers(m, name + " THEN", first, R, zone=zone_then, exempt=then_floor)

    # --- the walks, measured on the built map (every cause thrown, the shutters open) --------------------------------
    g = Geo(m, first, shutters)
    FH = P(1136, 1184)                          # F: where its walks are reckoned from (before time door 1's mouth)
    MP, QP = P(441, 525), P(993, 519)           # M and Q: on the way from b1 to s, and from s to b2
    E, P1, P5, P2, P3 = (spots[n][0] for n in ("E", "P1", "P5", "P2", "P3"))
    P4 = spots["P4"][0]
    cdN, cdS = (P(64, 1616), T(64, 1616)), (T(64, -16), P(64, -16))     # each doorway's portal NOW and THEN
    TM = T(64, 800)
    NS, FS = (P(*starts[sd][2]) for sd in ("N", "F"))
    paths = {
        "NS_N": [NS, E],                                                # the first self: N's START to E (at 0:03)
        "FS_F": [FS, FH],                                               # every later self: F's START to F's point
        "F_P1": [FH, P(944, 1400), P(1248, 1400), P(1248, 1504), P1],   # to the stair's foot, up it, east to P1
        "P1_cdN": [P1, P(1248, 1536), P(64, 1540), cdN[0]],
        "cdN_Tm": [cdN[1], T(64, 1560), TM],
        "Tm_cdS": [TM, T(64, 40), cdS[0]],
        "Tm_P4": [TM, P4],
        "cdS_P5": [cdS[1], P(64, 40), P5],
        "P5_P3": [P5, P(1344, 64), P3],                                 # over the span, round the corner
        "P3_F": [P3, P(1344, 930), FH],                                 # the drop
        "F_P2": [FH, P(928, 920), P(928, 860), P2],                     # the step down into the booth
        "P2_F": [P2, P(1056, 860), P(1056, 920), FH],                   # out through x
        "F_W": [FH, P(1392, 992)],                                     # to W (it opens at the end)
        "N_M": [E, P(256, 912), P(256, 560), MP],                       # over b1
        "M_Q": [MP, P(680, 480), P(800, 480), QP],                      # through s
        "Q_F": [QP, P(1200, 560), P(1200, 912), FH],                    # over b2
    }
    walks = {w: g.length(p, w) / WALK for w, p in paths.items()}
    walks["drop"] = SPEC_WALKS["drop"]
    for w, sec in walks.items():
        want = SPEC_WALKS[w]
        assert abs(sec - want) <= 0.25, f"{name}: walk {w} measures {sec:.2f}s, the table says {want}s"
    # START: E begins at 0:03, so N's START is at most 1.5 s from E's spot at a walk; and with every way shut (every
    # cause at its first setting, the shutters shut) neither START is reached on foot from the other's side (each go's
    # START is the one on its own side: he cannot walk to the other before the minute runs)
    assert walks["NS_N"] <= 1.5, f"{name}: N's START is {walks['NS_N']:.2f}s from E's spot"
    nxt = {r: set() for r in R}
    for a_, b_, *both in always:
        nxt[a_].add(b_)
        if both and both[0]:
            nxt[b_].add(a_)

    def region(p):
        return next(r for r, (x1, y1, x2, y2) in R.items() if x1 <= p[0] <= x2 and y1 <= p[1] <= y2)

    for src_, dst_ in ((NS, FS), (FS, NS)):
        seen, todo = {region(src_)}, [region(src_)]
        while todo:
            for q in nxt[todo.pop()] - seen:
                seen.add(q)
                todo.append(q)
        assert region(dst_) not in seen, f"{name}: with every way shut one START is reached on foot from the other's"
    # the selves out of the box: the way from time door 1 to the stair is open, and the stair wide enough for a later
    # self to step round an earlier one standing on it (four radii)
    assert 1472 - 1344 >= 8 * RADIUS, "the stair is too narrow to step round a self on it"

    # --- sight: the figure at each post seen from where the player stands when it acts ------------------------------
    eye, head = 41, 48
    def at_(p, zz):
        return (p[0], p[1], zz)
    sights = [
        ("E's figure from the landing", at_(P(32, 1024), FL + eye), at_(E, FL + head)),
        ("E's figure from F", at_(FH, FL + eye), at_(E, FL + head)),
        ("P1's figure from F, before time door 1", at_(P(1300, 1150), FL + eye), at_(P1, GL + head)),
        ("P5's figure from b1's north end", at_(P(256, 920), FL + eye), at_(P5, GL + head)),
        ("P2's figure from M off b1, across the gap through the booth's west window", at_(P(360, 556), FL + eye),
         at_(P2, z - 32 + head)),
        ("P3's figure from the booth", at_(P2, z - 32 + eye), at_(P3, GL + head)),
    ]
    for what, p, q in sights:
        assert g.sees(p, q), f"{name}: {what} is not seen"
    # P4's figure THEN, through cdN from the north gallery and through cdS from the south gallery: the line through
    # the doorway's portal, THEN turned about its middle (a door in the same wall at the other time)
    for what, v, portal_now, portal_then in (("cdN", at_(P(96, 1488), GL + eye), cdN[0], cdN[1]),
                                              ("cdS", at_(P(96, 112), GL + eye), cdS[1], cdS[0])):
        q = at_(P4, GL + head)
        cx, cy = portal_then
        folded = (2 * portal_now[0] - (q[0] - cx + portal_now[0]), 2 * portal_now[1] - (q[1] - cy + portal_now[1]))
        tt = (portal_now[1] - v[1]) / (folded[1] - v[1])
        cross = (v[0] + (folded[0] - v[0]) * tt, portal_now[1], v[2] + (q[2] - v[2]) * tt)
        assert abs(cross[0] - portal_now[0]) <= 32 - 4, f"{name}: P4 is not seen through {what} ({cross[0]:.0f})"
        back = (2 * portal_then[0] - (cross[0] - portal_now[0] + portal_then[0]), portal_then[1], cross[2])
        nudge = 24 if what == "cdN" else -24
        assert g.sees(v, (cross[0], cross[1] - nudge, cross[2])), f"{name}: the way to {what} is not clear"
        assert g.sees((back[0], back[1] - nudge, back[2]), q), f"{name}: THEN, P4 is not seen from {what}"
    # P2's and P3's name plates: within 160 of the post's spot, and seen from it and from the way to it (the plate's
    # middle, a unit off its wall)
    for post, way in (("P2", [P(928, 920), P(928, 860)]), ("P3", [P(1344, 64), P(1344, 480), P(1344, 760)])):
        (px, py), ang, fl, up = plates[post]
        face = {0: (1, 0), 90: (0, 1), 180: (-1, 0), 270: (0, -1)}[ang]
        mid = (X + px + face[0], Y + py + face[1], fl + up + gfx_rig.NAME_H / 2)
        spot = spots[post][0]
        assert ((mid[0] - spot[0]) ** 2 + (mid[1] - spot[1]) ** 2) ** 0.5 <= 160, f"{name}: {post}'s plate is far from it"
        for p in [spot] + way:
            pf = g.floor(g.at(p))
            assert g.sees((p[0], p[1], pf + eye), mid), f"{name}: {post}'s plate is not seen from {p}"

    if look:                                    # MAP34's look board (tools/look34.py: the group "rig"); the lab gives none
        look.rig(first, at, z)
    return {"landing": P(32, 1024), "way": P(1424, 992), "walks": walks, "regions": regions, "zones": zones,
            "spots": spots, "then": zone_then, "neck": NECK, "starts": {"N": NS, "F": FS}}


def ajarthird_railing(m, a, b):
    """A gallery's railing (ajarthird.railing): a two-sided line nobody walks over; shots and sight pass it."""
    m.line(a, b, mid="AJRAIL", midboth=True, blocking=True, blockmonsters=True, dontpegbottom=True)


def window(m, a, b, out, floor, *, thick=16, sill=8, top=120):
    """An opening in a wall, seen through, never walked (both its faces block): a-b its edge on one side, `out`
    through the wall. Returns its sector."""
    c = (a[0] + out[0] * thick, a[1] + out[1] * thick)
    d = (b[0] + out[0] * thick, b[1] + out[1] * thick)
    si = m.sector([a, b, d, c], floor=floor + sill, ceil=floor + top, light=200, wall="AJTRIM", ftex="AJTRIMF",
                  ctex="AJTRIMF")
    for p, q in ((a, b), (c, d)):
        m.line(p, q, blocking=True, blockmonsters=True)
    return si


class Geo:
    """The built map as the generator measures it: which sector a point is in, its floor and ceiling with every
    cause thrown (a sector's user_f1) and the shutters open; the railings and windows that block."""

    def __init__(self, m, first, shutters):
        self.m, self.shutters = m, shutters
        self.boxes = []
        for si, p in enumerate(m.polys):
            xs, ys = [q[0] for q in p], [q[1] for q in p]
            self.boxes.append((min(xs), min(ys), max(xs), max(ys)))
        self.block = [tuple(key) for key, v in m.lineprops.items() if v.get("blocking") or v.get("blockplayers")]

    def at(self, p):
        x, y = p
        for si, (x1, y1, x2, y2) in enumerate(self.boxes):
            if not (x1 <= x <= x2 and y1 <= y <= y2):
                continue
            poly, inside = self.m.polys[si], False
            for (ax, ay), (bx, by) in zip(poly, poly[1:] + poly[:1]):
                if (ay > y) != (by > y) and x < ax + (y - ay) * (bx - ax) / (by - ay):
                    inside = not inside
            if inside:
                return si
        return None

    def floor(self, si):
        s = self.m.sectors[si]
        return s["raw"].get("user_f1", s["floor"]) if s["raw"].get("user_floors") else s["floor"]

    def ceil(self, si):
        s = self.m.sectors[si]
        return s["floor"] + self.shutters[si] if si in self.shutters else s["ceil"]

    def length(self, path, name):
        """The length of a walk through `path` (points, and ("jump", n): through a portal, n units of recesses),
        asserted walkable by a body of RADIUS: in the level at every 4 units, no step up over 24, room to stand,
        clear of the railings and windows."""
        total, prev, last = 0.0, None, None
        for p in path:
            if isinstance(p[0], str):
                total += p[1]
                prev, last = None, None
                continue
            if prev is not None:
                d = ((p[0] - prev[0]) ** 2 + (p[1] - prev[1]) ** 2) ** 0.5
                total += d
                for i in range(int(d // 4) + 1):
                    f = i * 4 / d if d else 0
                    q = (prev[0] + (p[0] - prev[0]) * f, prev[1] + (p[1] - prev[1]) * f)
                    last = self.stand(q, last, name)
            else:
                last = self.stand(p, last, name)
            prev = p
        return total

    def stand(self, q, last, name):
        r = RADIUS - 1
        sis = [self.at((q[0] + dx, q[1] + dy)) for dx, dy in ((0, 0), (-r, -r), (-r, r), (r, -r), (r, r))]
        assert None not in sis, f"walk {name}: a body at {q} is in a wall"
        fl = max(self.floor(si) for si in sis)
        ce = min(self.ceil(si) for si in sis)
        assert ce - fl >= 56, f"walk {name}: no room to stand at {q}"
        assert last is None or fl <= last + 24, f"walk {name}: a step of {fl - last} up at {q}"
        for a, b in self.block:
            assert seg_dist(q, a, b) >= RADIUS, f"walk {name}: at {q} it runs into the railing or window {a}-{b}"
        return fl

    def sees(self, p, q):
        """Is the point q (x, y, z) seen from p: every 4 units of the line in the level, between floor and ceiling (the
        shutters and windows open, railings no bar)."""
        d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
        for i in range(1, int(d // 4)):
            f = i * 4 / d
            x, y, zz = (p[j] + (q[j] - p[j]) * f for j in range(3))
            si = self.at((x, y))
            if si is None or not self.floor(si) < zz < self.ceil(si):
                return False
        return True


def seg_dist(p, a, b):
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = max(0, min(1, ((p[0] - ax) * dx + (p[1] - ay) * dy) / (dx * dx + dy * dy)))
    return ((p[0] - ax - t * dx) ** 2 + (p[1] - ay - t * dy) ** 2) ** 0.5


# === the lab: the room, a start that drops onto N, and behind W a short passage to the exit ======================
m = Map()
t = Times(m, off=(0, OFF), at=(64, 400))        # THEN if y > 2448
built = rig_room(m, t, 1)
m.sector(rect(-192, 960, -NECK_LONG, 1088), floor=64, ceil=224, light=200, color=OUT)  # the way in: a drop of 64 into
#                                                                                         the neck (rig_room's)
m.thing(-160, 1024, 1, angle=0)
m.sector(rect(1424, 960, 1552, 1024), floor=0, ceil=128, light=200, color=OUT)         # behind W
m.sector(rect(1552, 960, 1616, 1024), floor=0, ceil=128, light=230, color=OUT, ftex="AJTRIMF")
m.line((1552, 960), (1552, 1024), special=243, playercross=True)
m.line((1616, 960), (1616, 1024), mid="AJEXIT", exact=True)
assert not ajarthen.check_ids(m), ajarthen.check_ids(m)
WALKS = built["walks"]
MODEL = puzzle34.check(WALKS, say=lambda s: None, name="the rig as built")

if __name__ == "__main__":
    import sys
    for w in puzzle34.WALKS:
        print(f"walk {w:7s} measured {WALKS[w]:5.2f}s, specification {puzzle34.WALKS[w]}s"
              + (f", the table {SPEC_WALKS[w]}s ({MOVED[w]})" if w in MOVED else ""), file=sys.stderr)
    for line in MODEL:
        print(line, file=sys.stderr)
    sys.stdout.write(m.textmap())
