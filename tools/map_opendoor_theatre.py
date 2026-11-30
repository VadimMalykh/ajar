"""MAP25, second version, part A: the theatre THEN, and the key (PLAN.md, "MAP25, second version, part A: YELLOW's
trip to the theatre (2026-11-30)" and "MAP25: the porter's door and the stage (2026-11-30)"). tools/map_opendoor.py
calls build(lv) once the Institute is laid.

In MAP03 every player goes through YELLOW's far side in the gods into the bolted lighting booth and takes key 3. MAP25's
law: what is taken NOW is owed to THEN. So the theatre's debt is the key: THEN the player, who has had it in a pocket
since MAP03 (src/zscript/theatre25.zs AjarTheatreKey, held from the level's first tic), hangs it on the booth's key
board and makes the booth a room only they will get into forty years on: bolted from inside, with YELLOW hung in it.
YELLOW is the tool; the player leaves through it.

  * the job: THEN a page of the porter's loans book on the lodge's south wall (AJ6TB, tools/gfx_theatre25.py), its
    words and, drawn big beside them, the key, an arrow, the theatre's masks and YELLOW's leaf.
  * the porter's door: THEN a service doorway in the lodge's east wall (PORTER_DOOR), its plate beside it (the masks,
    THEATRE. DELIVERIES.); behind it the turnstile, a 48 gap between two steel pedestals with brass rails to the walls
    on either side, the gap a squeeze (line id 500: empty hands only; a carried door stops there); behind that the
    goods lobby, where YELLOW leans under its plate (AJ6TY: the masks, the diamond, THE THEATRE DOOR. OPENS ON THE
    GALLERY.), and in its east wall doorway() number LINE (line ids 151 here, 251 there) to the theatre's foyer. YELLOW
    is carried through the doorway (no squeeze at the theatre's end) and never back past the turnstile. NOW the lodge's
    wall there shows the door boarded up (AJ6TN; taken, Doom's wall), nothing behind it.
  * the theatre THEN: a part of MAP03 (ajarmap.excerpt, MAP03's own look) at MAP03 + (DX, DY), east of everything
    else, peaceful (no monster, no pick-up, no key: of MAP03's things only its lamps). Two excerpts, each from a copy of
    MAP03 holding only the rooms that come (SOURCE): the front of house (the foyer, the way into the stalls, the
    stalls, the pit, the stage and the flies; the cloakroom's and the office's doors nailed up as excerpt does it)
    from the foyer, and the upper house (the gods, the booth through its door, the window; the bridge and its landing)
    from the gods. Changed from MAP03 in the copy (REPLACE): the trap is shut (the room under the stage and the grate
    block are stage floor at 64, the stage's boards), four rehearsal steps cross the pit on the aisle's line, and two
    masking legs (LEGS: curtain flats, solid to the stage's ceiling, 96 in front of its back wall) stand on the stage.
    Everything else is plain wall (the bar's opening, the backstage corridor's, GREEN's far side in the flies, the
    nook); none of MAP03's frames or far sides comes along: the theatre's frames are its own (FRAMES, line ids 141 the
    foyer's, 144 the stalls', 145 the booth's: THEN only, no frame at their spot NOW, so a door hung in one leaves no
    old door and joins no region), and YELLOW's far side in the gods (line id 204, THEN only).
  * new THEN in the theatre: the porter's door's end in the foyer's north wall (FOYER_DOOR: a timber surround, the
    foyer's wall over it with an architrave) with its plate; the wing stair from a pass door in the stage's back wall
    behind the north leg (WING, a timber surround), a dim passage south, up 14 steps of 16 to the flies' east end; a
    catwalk from the
    landing west and north to a drop of 64 into the booth (no way back up); the booth's door to the gods, which USE
    opens from inside only (a Doom door that shuts itself after BOOTH_CLOSE tics) and which says "Bolted on the far
    side." from the gods (AjarTheatre, src/zscript/theatre25.zs); the booth's key board (KEYBOARD: a hook over the
    key's painted outline; USE with the key leaves it there for good) and frame 145's mark (MARK: YELLOW's diamond);
    seven way-signs (SIGNS: the key and an arrow) at the route's turns; a ghost light on the bare stage.
  * the Institute THEN, by the machine hall's shut doors in the passage: the signal panel (PANEL: two lamps, the key's
    and the clocked door's, red while owed, green when paid; AjarTheatre swaps its picture).
The puzzle: the porter's door with empty hands, YELLOW from the lobby, the foyer, the stalls, the steps over the pit,
the stage, the wing stair, the flies, the bridge, the catwalk's drop into the booth, the key on the board and YELLOW
in 145, out through it into the gods; down the drop to the stalls and home by the porter's door (tools/puzzle25.py
theatre_check). The trip is required: the ledger (src/zscript/ledger25.zs, AjarLedger.TheatrePaid is
AjarTheatre.Paid: the key on the board and YELLOW in 145) keeps the machine hall's doors THEN shut, and the brass
frame refusing BLUE, while it is not paid (PLAN.md, "MAP25, second version: the two parts joined").
"""
import ajarmap
import map_hinges3
from ajarmap import YELLOW, far_id
from udmf import Map, rect

DX, DY = 10240, 0                   # the theatre THEN: MAP03 moved by this (a multiple of 64; THEN's Institute ends at x 8528)
FRAMES = {"foyer": 141, "stalls": 144, "booth": 145}     # the theatre's frames (outside 101..118, 121..138, 190..192)
YELLOW_FAR = far_id(YELLOW)         # 204: its far side in the gods, THEN only (then.zs FarAt: no copy at 224, its own)
LINE = 1                            # the porter's doorway: 150 + LINE the Institute's end, 250 + LINE the theatre's
BOOTH_CLOSE = 105                   # the booth's door shuts itself this many tics after it is opened (3 s)
BOOTH_TAG = 945                     # its leaf
THEATRE_T = 20236                   # AjarTheatre (src/zscript/theatre25.zs): args[0] 0 the watcher, 1 the bolt's voice,
BOLT_TID = 946                      #   2 the key board's hook
WATCH_TID = 947
HOOK_TID = 948                      # the key board's hook (Thing_Activate from the board's line)
KEYBOARD_ID = 948                   # line ids: the key board (its picture swapped once the key hangs there)
PANEL_ID = 949                      #   the signal panel by the machine hall's doors THEN (four pictures)

# MAP03's rooms that come (map_hinges3.m's sector numbers), in two excerpts (one would leave rooms of the gods behind:
# excerpt's scenery stops at their rows of seats). FRONT_KEEP, walked from the foyer: the foyer 0-35, the way into
# the stalls 36, the cloakroom's and the office's door leaves 41, 48 (they stay behind: nailed up), the stalls 87-163,
# the pit 166-167, the stage 168-169 and its lip 170-171, the room under it 172 and the grate block 177 (both shut:
# REPLACE), the flies 254. UPPER_KEEP, walked from the gods: the gods 231-245, the booth 248-249 and its door 252
# (walked through: made an ordinary door), the window 253; the bridge 257 and its landing 258 come as scenery.
STAGE_KEEP = {168, 169, 170, 171, 172, 177, 254}
FRONT_KEEP = set(range(0, 37)) | {41, 48} | set(range(87, 164)) | {166, 167} | STAGE_KEEP
LEAVES = {41, 48}
UPPER_KEEP = set(range(231, 246)) | {248, 249, 252, 253, 257, 258}
GODS_AT = (-224, 448)
ALL_KEPT = FRONT_KEEP | UPPER_KEEP

# MAP03's coordinates
FOYER_AT = (-200, 1352)             # where the excerpt is walked from
PIT_EAST = 1152
TREADS = (1024, 1152)               # the rehearsal steps over the pit, on the aisle's line (y AISLE), 32 deep each
AISLE = (416, 480)
TREAD_Z = (16, 32, 48, 64)
FOYER_DOOR = ((-128, 1680), (-64, 1680))     # the porter's door's end: the foyer's north wall (out north)
FOYER_PLATE = ((-64, 1680), (0, 1680))       # INSTITUTE. PORTER'S LODGE.
WING = (800, 864)                   # the pass door in the stage's back wall (x 1792), 64 wide, 16 deep, behind the north leg
SHAFT_X = (1808, 1872)              # the wing stair: east of the stage; its foot a level passage at 64 from the pass
STEPS_TOP = 448                     #   door south to y STEPS_TOP, then 14 steps south
WING_STEPS = 14
LEGS = [(1680, 704, 1696, 896), (1680, 0, 1696, 192)]   # the masking legs, 96 in front of the back wall, full height
CASING = [((1792, 784), (1792, 800)), ((1792, 864), (1792, 880))]   # the pass door's jambs on the stage's side
WING_HEAD = (1792, -64, 1872, 0)    # at the flies' floor (288), joined to the flies' east end along x 1792
GHOST = (1472, 320)                 # the ghost light (MAP03's standing lamp, ajarmap.SCENERY_T)
LAMP = 2028
CATWALK = [(-560, -96, -448, 0), (-560, 0, -496, 256)]   # from the landing's west end, then north
SHAFT = (-560, 256, -496, 320)      # the drop: at the booth's floor, open to the booth along its south wall
BOOTH_DOOR = ((-464, 416), (-448, 416), (-448, 480), (-464, 480))   # MAP03's bolted leaf
KEYBOARD = ((-720, 512), (-720, 576))        # the booth's west wall, opposite the window (seen from the gods)
MARK = ((-720, 352), (-720, 416))            # frame 145's mark, just south of it on the same wall
# the way-signs (gfx_theatre25.sign): (a, b, part, texture, background, arrow); part "upper", "lower" or "mid"
SIGNS = [
    (((64, 1024), (192, 1024)), "upper", "AJ6TW1", "foyer", "up"),       # the foyer: over the way into the stalls
    (((1152, 480), (1152, 544)), "lower", "AJ6TW2", "front", "right"),   # the stage's front by the steps over the pit
    (((1680, 720), (1680, 848)), "mid", "AJ6TW3", "curtain", "right"),    # the north leg's face (a wall: the leg is a hole), round its free end
    (((SHAFT_X[0], WING_HEAD[1]), (SHAFT_X[1], WING_HEAD[1])), "mid", "AJ6TW4", "stair", "right"),   # the stair's head
    (((-560, -64), (-560, 0)), "mid", "AJ6TW5", "stair", "right"),        # the catwalk's end wall, from the landing
    (((-560, 320), (-496, 320)), "upper", "AJ6TW6", "booth", "down"),     # over the drop into the booth
    (((1792, WING[0]), (1792, WING[1])), "upper", "AJ6TW7", "curtain", "up"),   # over the pass door, behind the leg
]

# the Institute's (NOW's coordinates; built THEN by the THEN copy)
PORTER_DOOR = ((-160, -7232), (-160, -7168))     # the service doorway in the lodge's east wall (out east), 16 deep
DOOR_PLATE = ((-160, -7168), (-160, -7104))      # its plate, on the lodge's wall north of it (frame 118 at -7088)
LOBBY = (-144, -7312, 144, -7104)                 # the goods lobby: the turnstile's strip west of x STILE, then the lobby
STILE = -80                                     # the turnstile's line: rails, the two pedestals, the gap (a squeeze)
GAP = (-7224, -7176)                             # 48, opposite the doorway
POSTS = [(STILE, -7240, STILE + 16, GAP[0]), (STILE, GAP[1], STILE + 16, -7160)]   # the pedestals, east of the line
POST_Z = 56
LOBBY_DOOR = ((144, -7232), (144, -7168))          # the doorway's Institute end, the lobby's east wall (out east)
YELLOW_AT = (96, -7268)                         # YELLOW leans in the lobby, against its south wall, beside its plate
YELLOW_PLATE = ((0, -7312), (64, -7312))        # on the south wall, west of it
LODGE_BOOK = ((-352, -7248), (-160, -7248))      # the loans book, open, on the lodge's south wall THEN (192 wide)
LOBBY_CEIL = 160
PANEL = ((416, 1824), (416, 1856))               # the signal panel THEN: the passage's east wall north of the doors

NOW_DOOR = "AJ6TN"                  # the lodge's service door NOW, boarded up (64 x 160 on the lodge's wall)
TEX = dict(book="AJ6TB", door_plate="AJ6TP", foyer_plate="AJ6TF", yellow_plate="AJ6TY", rail="AJ6TR",
           post="AJ6TS", board=("AJ6TK0", "AJ6TK1"), mark="AJ6TM", panel=("AJ6TL0", "AJ6TL1", "AJ6TL2", "AJ6TL3"))


def T(p):
    return (p[0] + DX, p[1] + DY)


def _on_seg(p, a, b):
    if (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]):
        return False
    return min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])


def replaced():
    """What the copy of MAP03 has in place of some of its sectors: {sector number: [(polygon, sector), ...]}. The
    trap shut (the room under the stage, the grate block: stage floor in the stage's boards); the pit cut by the
    rehearsal steps (north and south of them the pit as it was, each half entered by its own step from the stalls)."""
    src = map_hinges3.m
    S = src.sectors
    boards = dict(S[168], id=0, special=0)
    out = {172: [(rect(1168, 640, 1424, 896), boards)], 177: [(rect(1152, 736, 1168, 800), boards)]}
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
    # the masking legs: curtain flats standing on the stage, solid to its ceiling (a sector with its floor there)
    for i in (168, 169):
        x1_, y1_, x2_, y2_ = (min(p[0] for p in src.polys[i]), min(p[1] for p in src.polys[i]),
                              max(p[0] for p in src.polys[i]), max(p[1] for p in src.polys[i]))
        ceil = S[i]["ceil"]
        leg = dict(S[i], floor=ceil, side=S[i]["wall"], id=0, special=0)
        lx1, ly1, lx2, ly2 = next(g for g in LEGS if y1_ <= g[1] and g[3] <= y2_)
        out[i] = [(rect(x1_, y1_, lx1, y2_), dict(S[i])), (rect(lx2, y1_, x2_, y2_), dict(S[i])),
                  (rect(lx1, ly1, lx2, ly2), leg)]
        out[i] += [(rect(lx1, a, lx2, b), dict(S[i])) for a, b in ((y1_, ly1), (ly2, y2_)) if b > a]
    return out


def source(keep, leaves=(), leaf=None, replace=None):
    """MAP03 holding only the rooms `keep` (map_hinges3.m's sector numbers): their lines' properties and cuts on
    their edges alone. `leaves`: door leaves that stay behind, without any properties (no USE: excerpt nails them up,
    by the leaf's own wall). `leaf`: the booth's, made an ordinary door (special 12 both sides: excerpt walks through
    it and brings it, so that the booth comes as ground with the gods; build() then gives it its own lines).
    `replace`: replaced()'s, sectors that stand changed in the copy."""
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
    places = ajarmap.excerpt(m, source(FRONT_KEEP, LEAVES, replace=replaced()), FOYER_AT, DX, DY)
    places += ajarmap.excerpt(m, source(UPPER_KEEP, leaf=BOOTH_DOOR), GODS_AT, DX, DY)
    assert not places, places                      # (no recess came along: they are not in the sources)
    m.things[first_thing:] = [th for th in m.things[first_thing:] if th["type"] in ajarmap.SCENERY_T]
    lv.theatre_sectors = (first_sector, len(m.sectors))
    look = dict(wall=map_hinges3.STAIR["wall"], ftex=map_hinges3.STAIR["ftex"], ctex=map_hinges3.DARKC)
    # the ghost light on the bare stage
    assert LAMP in ajarmap.SCENERY_T
    m.thing(*T(GHOST), LAMP)
    # the wing stair: the pass door in the stage's back wall behind the north leg (a timber surround: its jambs, its
    # head; the casing either side on the stage's face), the foot a dim level passage south, 14 steps of 16 south
    # to the flies' floor, its head
    w1, w2 = WING
    x1, x2 = SHAFT_X
    m.align |= {"AJ6TC", "AJ6TU"}
    m.cut(*(T(p) for ab in CASING for p in ab))
    for a, b in CASING:
        m.line(T(a), T(b), mid="AJ6TC")
    m.sector([T(p) for p in rect(1792, w1, x1, w2)], floor=64, ceil=64 + 128, light=120,
             **dict(look, wall="AJ6TA", ftex="AJBOARD", ctex="AJ6TA"))
    m.sector([T(p) for p in rect(x1, STEPS_TOP, x2, w2)], floor=64, ceil=64 + 192, light=110, **look)
    w1 = STEPS_TOP
    for k in range(1, WING_STEPS + 1):             # step k from the foot: 80 .. 288
        z = 64 + 16 * k
        m.sector([T(p) for p in rect(x1, w1 - 32 * k, x2, w1 - 32 * (k - 1))], floor=z, ceil=min(448, z + 192),
                 light=150, **look)
    assert w1 - 32 * WING_STEPS == WING_HEAD[3] and 64 + 16 * WING_STEPS == map_hinges3.FLIES
    m.cut(T((1792, WING_HEAD[1])))
    m.sector([T(p) for p in rect(*WING_HEAD)], floor=288, ceil=448, light=155, **look)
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
    # the key board in the booth (USE: the key left on its hook), frame 145's mark
    m.cut(*(T(p) for p in KEYBOARD))
    m.line(*(T(p) for p in KEYBOARD), mid=TEX["board"][0], id=KEYBOARD_ID, special=130, args=(HOOK_TID,),
           playeruse=True, repeatspecial=True, exact=True)
    m.thing(*T((-700, 544)), THEATRE_T, id=HOOK_TID, args=(2, KEYBOARD_ID))
    m.cut(*(T(p) for p in MARK))
    m.line(*(T(p) for p in MARK), mid=TEX["mark"], exact=True)
    # the frames, YELLOW's far side in the gods
    for name, (m1, m2, out, floor) in {"foyer": ((-256, 1024), (-192, 1024), (0, -1), 0),
                                       "stalls": ((224, 896), (288, 896), (0, 1), 0),
                                       "booth": ((-720, 416), (-720, 480), (-1, 0), 224)}.items():
        t.used(FRAMES[name], f"the theatre's frame ({name})")
        ajarmap.recess(m, T(m1), T(m2), out, floor, FRAMES[name], YELLOW_FAR)
    t.used(YELLOW_FAR, "YELLOW's far side (the theatre's gods, THEN)")
    ajarmap.recess(m, T((-256, 768)), T((-192, 768)), (0, 1), 224, YELLOW_FAR, FRAMES["booth"], far_colour=YELLOW)
    # the way-signs (and the foyer's plate by the porter's door)
    for (p, q), part, tex, bg, arrow in SIGNS:
        m.cut(T(p), T(q))
        m.line(T(p), T(q), **{part: tex}, exact=True)
    m.cut(*(T(p) for p in FOYER_PLATE))
    m.line(*(T(p) for p in FOYER_PLATE), mid=TEX["foyer_plate"], exact=True)
    # --- the Institute THEN: the porter's door, the turnstile, the goods lobby; NOW the door boarded up -----------
    then = t.then
    d1, d2 = PORTER_DOOR
    trim = dict(wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    then.room((d1[0], d1[1], d1[0] + 16, d2[1]), floor=0, ceil=128, light=200, **trim)
    lobby = dict(wall=_part("LA"), ftex=_part("FA"), ctex=_part("KA"))
    x0, y0, x3, y3 = LOBBY
    then.room((x0, y0, STILE, y3), floor=0, ceil=LOBBY_CEIL, light=200, **lobby)
    ys = sorted({y0, y3, POSTS[0][1], POSTS[0][3], POSTS[1][1], POSTS[1][3]})
    for ya, yb in zip(ys, ys[1:]):                 # east of the turnstile's line: cut where the pedestals are
        for xa, xb in ((STILE, STILE + 16), (STILE + 16, x3)):
            if xa == STILE and any(p[1] == ya and p[3] == yb for p in POSTS):
                then.room((xa, ya, xb, yb), floor=POST_Z, ceil=LOBBY_CEIL, light=200,
                          **dict(lobby, side=TEX["post"], ftex="AJTRIMF"))
            else:
                then.room((xa, ya, xb, yb), floor=0, ceil=LOBBY_CEIL, light=200, **lobby)
    for ya, yb in ((y0, POSTS[0][1]), (POSTS[1][3], y3)):     # the brass rails, the walls to the pedestals
        then.line((STILE, ya), (STILE, yb), mid=TEX["rail"], midboth=True, blocking=True, dontpegbottom=True)
    then.line((STILE, GAP[0]), (STILE, GAP[1]), id=ajarmap.SQUEEZE, blockmonsters=True)
    then.cut(*DOOR_PLATE)
    then.line(*DOOR_PLATE, mid=TEX["door_plate"], exact=True)
    then.cut(*YELLOW_PLATE)
    then.line(*YELLOW_PLATE, mid=TEX["yellow_plate"], exact=True)
    ajarmap.door(m, YELLOW, *then.P(YELLOW_AT), angle=90)
    a1, a2 = (then.P(p) for p in LOBBY_DOOR)
    b1, b2 = (T(p) for p in FOYER_DOOR)
    # (ajarmap.doorway, its foyer's end dressed as the foyer's: the timber surround, the foyer's wall over it with an
    # architrave, laid from the foyer's ceiling as the wall beside it)
    ajarmap.recess(m, a1, a2, (1, 0), 0, 150 + LINE, 250 + LINE, arch="frame")
    ajarmap.recess(m, b1, b2, (0, 1), 0, 250 + LINE, 150 + LINE, arch="far", trim=("AJ6TA", "AJ6TA"))
    m.thing((a1[0] + a2[0]) / 2 - 24, (a1[1] + a2[1]) / 2, ajarmap.DOOR_T, args=(250 + LINE, 0, 150 + LINE, 1))
    m.line(b1, b2, upper="AJ6TU", dontpegtop=True)
    t.now.cut(d1, d2)
    t.now.line(d1, d2, mid=NOW_DOOR, exact=True)
    lv.notes.setdefault(_lodge(), set()).add((NOW_DOOR, "LA"))      # taken, Doom's wall (notice_looks)
    # the loans book THEN
    then.cut(*LODGE_BOOK)
    then.line(*LODGE_BOOK, mid=TEX["book"], exact=True)
    # the signal panel by the machine hall's doors THEN
    then.cut(*PANEL)
    then.line(*PANEL, mid=TEX["panel"][0], id=PANEL_ID, exact=True)
    _clear_of(m, first_sector, check=True)
    lv.theatre_more = len(m.sectors) - lv.theatre_sectors[1]


def measure(lv):
    a, b = lv.theatre_sectors
    xs = [p[0] for poly in lv.m.polys[a:b] for p in poly]
    return [f"    MAP25 the theatre THEN (MAP03 + {DX}, x {min(xs)}..{max(xs)}): {b - a} sectors of MAP03's (the stage's "
            f"trap shut, {len(TREAD_Z)} steps over the pit), {lv.theatre_more} more for its wing stair, catwalk, door, "
            f"frames, the porter's door, the turnstile and the goods lobby; frames "
            + ", ".join(f"{n} ({k})" for k, n in FRAMES.items()) + f", YELLOW's far side {YELLOW_FAR} (the gods); the "
            f"porter's door: doorway {150 + LINE}/{250 + LINE}, a squeeze at the turnstile; {len(SIGNS)} way-signs; the "
            f"booth's door shuts after {BOOTH_CLOSE} tics"]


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
