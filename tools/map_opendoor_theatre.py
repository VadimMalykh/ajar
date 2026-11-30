"""MAP25, second version, part A: YELLOW's trip to the theatre (PLAN.md, "MAP25, second version, part A: YELLOW's
trip to the theatre (2026-11-30)"). tools/map_opendoor.py calls build(lv) once the Institute is laid.

MAP03's YELLOW hangs as an old door in the theatre's lighting booth, which is bolted from inside. MAP25 says who hung
it there: the player did, THEN, and left through it.

  * the job: THEN a page of the porter's loans book on the lodge's south wall (AJ6TB, tools/gfx_theatre25.py):
    LOANS. ONE DOOR, YELLOW: TO THE THEATRE, LIGHTING BOOTH. DELIVERED. TO BE HUNG BY THE BEARER. LINE 6.
  * line 6: THEN the hall has an open front door in the middle of its south wall, onto a forecourt under the sky
    (the court's kit: its paving and brick THEN, low boundary walls with the sky over them), the stop's plate on the
    building's wall (AJ6TS) and the bus at the stop (ajarmap.bus, livery E, its one door plated 6). That door is
    doorway() number LINE (line ids 151 and 251) to the same door of the same bus at the theatre's stop. Both mouths
    are squeezes (line id 500): only empty hands get through, so no door rides the bus either way. NOW the hall's
    front door is nailed shut (AJ6TF0, AJ6TF1), with nothing behind it.
  * the theatre THEN: a part of MAP03 (ajarmap.excerpt, MAP03's own look) at MAP03 + (DX, DY), east of everything
    else, peaceful (no monster, no pick-up, no key): the foyer, the way into the stalls, the stalls and the pit; the
    gods, the lighting bridge and its landing, the booth and its window, which excerpt brings as scenery. Excerpted
    from a copy of MAP03 that holds only those rooms (SOURCE) and the two doors that stay behind, nailed up as excerpt
    does it (the cloakroom's, the office's); everything else is plain wall (the bar's opening; the stage, the curtain
    down over the pit's east wall). None of MAP03's frames or far sides comes along: the theatre's frames are its own
    (FRAMES, line ids 141 the foyer's, 144 the stalls', 145 the booth's: THEN only, no frame at their spot NOW, so a
    door hung in one leaves no old door and joins no region), and YELLOW's far side in the gods (line id 204, THEN
    only). YELLOW (new, THEN only) leans in the foyer by the box office under its docket (AJ6TD).
  * new THEN: the theatre's front door (the foyer's north wall, on the runner) onto its own forecourt and stop; the
    lighting man's stair from the pit up to the bridge's east end (64 wide, 20 steps of 16); a catwalk from the
    landing west and north to a drop of 64 into the booth (no way back up); the booth's door to the gods, which USE
    opens from inside only (a Doom door that shuts itself after BOOTH_CLOSE tics) and which says "Bolted on the far
    side." from the gods (AjarTheatre, src/zscript/theatre25.zs).
The puzzle: YELLOW up the stair and along the bridge, the drop into the booth, YELLOW hung in 145, out through it
into the gods; down the drop to the stalls and home by line 6 (tools/puzzle25.py theatre_check). The trip is
required: the ledger (src/zscript/ledger25.zs, AjarLedger.TheatrePaid is AjarTheatre.YellowHung) keeps the machine
hall's doors THEN shut, and the brass frame refusing BLUE, while YELLOW does not hang in 145 (PLAN.md, "MAP25, second
version: the two parts joined").
"""
import ajarmap
import map_hinges3
from ajarmap import YELLOW, far_id
from udmf import Map, rect

DX, DY = 10240, 0                   # the theatre THEN: MAP03 moved by this (a multiple of 64; THEN's Institute ends at x 8528)
FRAMES = {"foyer": 141, "stalls": 144, "booth": 145}     # the theatre's frames (outside 101..118, 121..138, 190..192)
YELLOW_FAR = far_id(YELLOW)         # 204: its far side in the gods, THEN only (then.zs FarAt: no copy at 224, its own)
LINE = 1                            # the bus's doorway: 150 + LINE the Institute's end, 250 + LINE the theatre's
SLOT = 2                            # the bus's door (of 0..5, west to east) that is the doorway, at both stops
BOOTH_CLOSE = 105                   # the booth's door shuts itself this many tics after it is opened (3 s)
BOOTH_TAG = 945                     # its leaf
THEATRE_T = 20236                   # AjarTheatre (src/zscript/theatre25.zs): args[0] 0 the watcher, 1 the bolt's voice
BOLT_TID = 946                      # the bolt's voice (Thing_Activate from the gods' side of the booth's door)
WATCH_TID = 947

# MAP03's rooms that come (map_hinges3.m's sector numbers), in two excerpts (one would leave rooms of the gods behind:
# excerpt's scenery stops at their rows of seats). FRONT_KEEP, walked from the foyer: the foyer 0-35, the way into
# the stalls 36, the cloakroom's and the office's door leaves 41, 48 (they stay behind: nailed up), the stalls 87-163,
# the pit 166-167. UPPER_KEEP, walked from the gods: the gods 231-245, the booth 248-249 and its door 252 (walked
# through: made an ordinary door), the window 253; the bridge 257 and its landing 258 come as scenery.
FRONT_KEEP = set(range(0, 37)) | {41, 48} | set(range(87, 164)) | {166, 167}
LEAVES = {41, 48}
UPPER_KEEP = set(range(231, 246)) | {248, 249, 252, 253, 257, 258}
GODS_AT = (-224, 448)
ALL_KEPT = FRONT_KEEP | UPPER_KEEP

# MAP03's coordinates
FOYER_AT = (-200, 1352)             # where the excerpt is walked from
FRONT = ((64, 1680), (192, 1680))   # the theatre's front door: the foyer's north wall on the runner (x 96..160)
T_COURT = (-592, 1696, 208, 2016)   # its forecourt; the bus's face at y 2064, its pavement strip 2016..2064
T_BUS = (-592, 2064)
YELLOW_AT = (-528, 1640)            # leaning by the box office (its counter x -640..-576, y 1440..1616)
DOCKET = ((-640, 1680), (-576, 1680))   # the docket on the foyer's north wall beside it
PIT_EAST = 1152
STAIR_X = (1168, 1232)              # the lighting man's stair, 16 east of the pit's east wall
STAIR_STEPS = 20
STAIR_FOOT = (640, 736)             # its foot at the pit's floor (-48), the opening into the pit at y 672..736
STAIR_HEAD = (1152, -96, 1232, 0)   # at the bridge's floor (288), on from the bridge's east end
CATWALK = [(-560, -96, -448, 0), (-560, 0, -496, 256)]   # from the landing's west end, then north
SHAFT = (-560, 256, -496, 320)      # the drop: at the booth's floor, open to the booth along its south wall
BOOTH_DOOR = ((-464, 416), (-448, 416), (-448, 480), (-464, 480))   # MAP03's bolted leaf

# the Institute's (NOW's coordinates; built THEN by the THEN copy)
HALL_DOOR = ((-1264, -7440), (-1136, -7440))      # the hall's front door, the middle of its south wall
I_COURT = [(-1472, -7520, -928, -7456),           # the forecourt: 48 off frame 121's recess and GREEN's far side
           (-1584, -7840, -784, -7520)]
I_STRIPS = [((-1600, -7840, -1584, -7520), (-1584, -7840), (-1584, -7520)),   # its low boundary walls
            ((-784, -7840, -768, -7520), (-784, -7840), (-784, -7520))]
I_BUS = (-1584, -7888)
STOP_SIGN = ((-1536, -7520), (-1472, -7520))     # the stop's plate on the building's wall, west of the narrow part
COURT_CEIL = 256                                   # (the bus's face wants the sky; the hall is 256 high)
LODGE_BOOK = ((-320, -7248), (-192, -7248))        # the loans book's page on the lodge's south wall THEN

T_COURT_STRIPS = [((T_COURT[0] - 16, T_COURT[1], T_COURT[0], T_COURT[3]), (T_COURT[0], T_COURT[1]), (T_COURT[0], T_COURT[3])),
                  ((T_COURT[2], T_COURT[1], T_COURT[2] + 16, T_COURT[3]), (T_COURT[2], T_COURT[1]), (T_COURT[2], T_COURT[3]))]

NOW_DOOR = ("AJ6TF0", "AJ6TF1")     # the hall's front door NOW, nailed shut (two 64s)
TEX = dict(book="AJ6TB", docket="AJ6TD", stop="AJ6TS")


def T(p):
    return (p[0] + DX, p[1] + DY)


def _on_seg(p, a, b):
    if (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]):
        return False
    return min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])


def source(keep, leaves=(), leaf=None):
    """MAP03 holding only the rooms `keep` (map_hinges3.m's sector numbers): their lines' properties and cuts on
    their edges alone. `leaves`: door leaves that stay behind, without any properties (no USE: excerpt nails them up,
    by the leaf's own wall). `leaf`: the booth's, made an ordinary door (special 12 both sides: excerpt walks through
    it and brings it, so that the booth comes as ground with the gods; build() then gives it its own lines)."""
    src = map_hinges3.m
    s = Map()
    s.align = set(src.align)
    s.polys = [list(src.polys[i]) for i in sorted(keep)]
    s.sectors = [dict(src.sectors[i]) for i in sorted(keep)]
    edges = [(p[k], p[(k + 1) % len(p)]) for p in s.polys for k in range(len(p))]
    leaf_edges = [(p[k], p[(k + 1) % len(p)]) for i in leaves for p in [src.polys[i]] for k in range(len(p))]

    def kept(key):
        a, b = tuple(key)
        return any(_on_seg(a, u, v) and _on_seg(b, u, v) for u, v in edges)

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
        s.lineprops[key] = dict(p)
    if leaf:
        a, c, d, b = leaf
        for p, q in ((a, b), (c, d)):
            s.lineprops[frozenset((p, q))] = dict(special=12, args=(0, 24, BOOTH_CLOSE), playeruse=True, exact=True)
    s.cuts = {c for c in src.cuts if any(_on_seg(c, u, v) for u, v in edges)}
    s.things = list(src.things)
    return s


def build(lv):
    m, t = lv.m, lv.t
    first_sector, first_thing = len(m.sectors), len(m.things)
    _clear_of(m, first_sector)
    # --- the theatre THEN: MAP03's part -----------------------------------------------------------------------------
    places = ajarmap.excerpt(m, source(FRONT_KEEP, LEAVES), FOYER_AT, DX, DY)
    places += ajarmap.excerpt(m, source(UPPER_KEEP, leaf=BOOTH_DOOR), GODS_AT, DX, DY)
    assert not places, places                      # (no recess came along: they are not in the sources)
    m.things[first_thing:] = [th for th in m.things[first_thing:] if th["type"] in ajarmap.SCENERY_T]
    lv.theatre_sectors = (first_sector, len(m.sectors))
    # the curtain down over the pit's east wall, where the stage was (but the stair's opening)
    for a, b in (((PIT_EAST, 0), (PIT_EAST, STAIR_FOOT[0] + 32)), ((PIT_EAST, STAIR_FOOT[1]), (PIT_EAST, 896))):
        m.cut(T(a), T(b))
        m.line(T(a), T(b), mid=map_hinges3.CURTAIN)
    look = dict(wall=map_hinges3.STAIR["wall"], ftex=map_hinges3.STAIR["ftex"], ctex=map_hinges3.DARKC)
    # the lighting man's stair: from the pit (-48) up 21 of 16 to the bridge's floor (288)
    x1, x2 = STAIR_X
    m.sector([T(p) for p in rect(PIT_EAST, STAIR_FOOT[0] + 32, x1, STAIR_FOOT[1])], floor=-48, ceil=-48 + 128,
             light=150, **dict(look, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF"))
    m.sector([T(p) for p in rect(x1, STAIR_FOOT[0], x2, STAIR_FOOT[1])], floor=-48, ceil=144, light=150, **look)
    for k in range(STAIR_STEPS):                   # step k + 1 from the head down: 272 .. -32
        y0 = 32 * k
        z = 288 - 16 * (k + 1)
        m.sector([T(p) for p in rect(x1, y0, x2, y0 + 32)], floor=z, ceil=min(448, z + 192), light=150, **look)
    assert 32 * STAIR_STEPS == STAIR_FOOT[0] and 288 - 16 * STAIR_STEPS == -32
    m.sector([T(p) for p in rect(*STAIR_HEAD)], floor=288, ceil=448, light=160, **look)
    # the catwalk from the landing to the drop into the booth
    for box in CATWALK:
        m.sector([T(p) for p in rect(*box)], floor=288, ceil=400, light=150, **look)
    m.sector([T(p) for p in rect(*SHAFT)], floor=224, ceil=400, light=140, **look)
    # the booth's door to the gods (MAP03's leaf, brought by the excerpt): a Doom door from inside (it shuts itself),
    # the bolt's voice from the gods
    a, c, d, b = (T(p) for p in BOOTH_DOOR)        # a-b on the booth's side (x -464), c-d on the gods' (x -448)
    box = (a[0], a[1], d[0], d[1])
    leaf = next(i for i in range(first_sector, len(m.sectors)) if m.sectors[i]["floor"] == m.sectors[i]["ceil"]
                and (min(p[0] for p in m.polys[i]), min(p[1] for p in m.polys[i]),
                     max(p[0] for p in m.polys[i]), max(p[1] for p in m.polys[i])) == box)
    m.sectors[leaf]["id"] = BOOTH_TAG
    m.line(a, b, special=12, args=(0, 24, BOOTH_CLOSE), playeruse=True, repeatspecial=True, exact=True, back=leaf)
    m.line(c, d, special=130, args=(BOLT_TID,), playeruse=True, repeatspecial=True, exact=True, back=leaf)
    m.thing(*T((-424, 448)), THEATRE_T, id=BOLT_TID, args=(1, BOOTH_TAG))
    m.thing(*T((-224, 1500)), THEATRE_T, id=WATCH_TID, args=(0, FRAMES["booth"]))
    # the frames, YELLOW's far side in the gods, YELLOW by the box office
    for name, (m1, m2, out, floor) in {"foyer": ((-256, 1024), (-192, 1024), (0, -1), 0),
                                       "stalls": ((224, 896), (288, 896), (0, 1), 0),
                                       "booth": ((-720, 416), (-720, 480), (-1, 0), 224)}.items():
        t.used(FRAMES[name], f"the theatre's frame ({name})")
        ajarmap.recess(m, T(m1), T(m2), out, floor, FRAMES[name], YELLOW_FAR)
    t.used(YELLOW_FAR, "YELLOW's far side (the theatre's gods, THEN)")
    ajarmap.recess(m, T((-256, 768)), T((-192, 768)), (0, 1), 224, YELLOW_FAR, FRAMES["booth"], far_colour=YELLOW)
    ajarmap.door(m, YELLOW, *T(YELLOW_AT), angle=270)
    m.cut(*(T(p) for p in DOCKET))
    m.line(*(T(p) for p in DOCKET), mid=TEX["docket"], exact=True)
    # the theatre's front door, its forecourt and stop
    (f1, f2) = FRONT
    m.sector([T(p) for p in rect(f1[0], f1[1], f2[0], f1[1] + 16)], floor=0, ceil=128, light=200,
             **map_hinges3.SIDE)
    m.line(T(f1), T(f2), upper=map_hinges3.FOYER["wall"], dontpegtop=True)
    court = dict(wall="AJ5CW2", ftex="AJ5CF2", ctex="F_SKY1")
    m.sector([T(p) for p in rect(*T_COURT)], floor=0, ceil=COURT_CEIL, light=232, **court)
    for box, p, q in T_COURT_STRIPS:
        m.sector([T(v) for v in rect(*box)], floor=160, ceil=160, light=232, **court)
        m.line(T(p), T(q), dontpegbottom=True)
    theirs = ajarmap.bus(m, *T(T_BUS), face=1, first=6, slots=(SLOT,), livery="E", light=232, ftex="AJ5CF2")
    # --- the Institute THEN: the hall's front door, the forecourt, the stop; NOW the door nailed shut -------------
    h1, h2 = HALL_DOOR
    t.then.room((h1[0], h1[1] - 16, h2[0], h1[1]), floor=0, ceil=128, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    for box in I_COURT:
        t.then.room(box, floor=0, ceil=COURT_CEIL, light=232, **court)
    for box, p, q in I_STRIPS:
        t.then.room(box, floor=160, ceil=160, light=232, **court)
        t.then.line(p, q, dontpegbottom=True)
    t.then.cut(*STOP_SIGN)
    t.then.line(*STOP_SIGN, mid=TEX["stop"], exact=True, dontpegbottom=True)
    ours = ajarmap.bus(m, *t.then.P(I_BUS), face=-1, first=6, slots=(SLOT,), livery="E", light=232, ftex="AJ5CF2")
    (a1, a2), (b1, b2) = ours[0], theirs[0]
    ajarmap.doorway(m, LINE, a1, a2, (0, -1), 0, b1, b2, (0, 1), 0)
    for p, q in ((a1, a2), (b1, b2)):              # no door rides the bus: a squeeze at each end
        m.line(p, q, id=ajarmap.SQUEEZE, blockmonsters=True)
    for k, x in enumerate((h1[0], h1[0] + 64)):
        t.now.cut((x, h1[1]), (x + 64, h1[1]))
        t.now.line((x, h1[1]), (x + 64, h1[1]), mid=NOW_DOOR[k], exact=True)
        lv.notes.setdefault(_hall(), set()).add((NOW_DOOR[k], "LB"))      # taken, Doom's wall (notice_looks)
    # the loans book THEN
    t.then.cut(*LODGE_BOOK)
    t.then.line(*LODGE_BOOK, mid=TEX["book"], exact=True)
    _clear_of(m, first_sector, check=True)
    lv.theatre_more = len(m.sectors) - lv.theatre_sectors[1]


def measure(lv):
    a, b = lv.theatre_sectors
    xs = [p[0] for poly in lv.m.polys[a:b] for p in poly]
    return [f"    MAP25 the theatre THEN (MAP03 + {DX}, x {min(xs)}..{max(xs)}): {b - a} of MAP03's sectors, "
            f"{lv.theatre_more} more for its stair, catwalk, door, frames and the two stops; frames "
            + ", ".join(f"{n} ({k})" for k, n in FRAMES.items()) + f", YELLOW's far side {YELLOW_FAR} (the gods); line 6: "
            f"doorway {150 + LINE}/{250 + LINE}, a squeeze at each end; the booth's door shuts after {BOOTH_CLOSE} tics"]


def _hall():
    import puzzle25
    return puzzle25.HALL


def _clear_of(m, first, check=False):
    """Before: nothing is where the theatre goes (x 9000 and on). After: what was built here (from `first`) overlaps
    nothing that was there before (by boxes, 16 apart, but where it is meant to touch: the hall's opening, which
    touches the hall)."""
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
