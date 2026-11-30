"""MAP25, second version: the theatre THEN, YELLOW and the machine hall's key (PLAN.md, "MAP25, second version, part
A: YELLOW's trip to the theatre (2026-11-30)", "MAP25: the porter's door and the stage (2026-11-30)" and, what stands
now, "MAP25: the theatre without notices (2026-11-30)"). tools/map_opendoor.py calls build(lv) once the Institute is
laid.

The story (Vadim, 2026-11-30: "What if that test portal, created by institute leads directly into that room on the
top? And then we need to go into theatre for some reason, and the only way is to put yellow door there? And we don't
need way up in that case, we can have another portal on the ground to go back to institute."). THEN the machine
hall's doors are locked with a plain key lock (tools/map_opendoor_machine.py, ledger25.zs); its key lies on the
theatre's stage. Nothing explains it:
  * the Institute THEN: the porter's door, a service doorway in the lodge's east wall (PORTER_DOOR); behind it the
    turnstile, a 48 gap between two steel pedestals with brass rails to the walls on either side, the gap a squeeze
    (line id 500: empty hands only, both ways); behind that the goods lobby, empty but for two of the Institute's
    stone doorways (ajarmap.doorway's ends): A in its east wall (line ids 151 here, 251 in the booth), B in its north
    wall (152 here, 252 in the office room). NOW the lodge's wall there shows the door boarded up (AJ6TN; taken,
    Doom's wall), nothing behind it. The lodge's wall THEN is its ordinary wall.
  * both portals go one way, by a sill: A's booth end is SILL above the booth's floor, in the booth's north wall
    (PORTAL_A), so the player steps down from it into the booth and cannot climb back (64 up; no jumping in the game);
    the booth's ceiling is raised THEN (BOOTH_CEIL) to take the doorway's height over the sill. B's lobby end is
    LOBBY_SILL over the lobby's floor: from the theatre to the lobby only (both ways, the lobby would lead to the stage
    and the key without YELLOW ever hung).
  * the theatre THEN: a part of MAP03 (ajarmap.excerpt, MAP03's own look) at MAP03 + (DX, DY), east of everything
    else, peaceful (no monster, no pick-up: of MAP03's things only its lamps), a new theatre: no door in it is nailed
    up (excerpt's nailed=False: a door whose room is left out is its own face, shut and whole), and none of MAP03's
    framed pictures of colour doors is on its walls (the Institute's later doing). Two excerpts, each from a copy of
    MAP03 holding only the rooms that come (SOURCE): the front of house (the foyer, the manager's office behind its
    open door, the way into the stalls, the stalls, the pit, the stage and the flies over it) from the foyer, and the
    upper house (the gods, the booth through its door, the window; the bridge and its landing) from the gods. Changed
    from MAP03 in the copy (REPLACE): the office a bare room, its door standing open (OFFICE_DOOR); the booth's ceiling
    raised; the trap is shut (the room under the stage and the grate block are stage floor at 64, the stage's boards),
    four rehearsal steps cross the pit on the aisle's line, the stage is dark (STAGE_LIGHT) but for a pool of light
    round the ghost light (POOL), and two masking legs (LEGS: curtain flats, solid to the stage's ceiling, 96 in front
    of its back wall) stand on it. Everything else is plain wall (the bar's opening, the backstage corridor's, GREEN's
    far side in the flies, the nook, MAP03's frames 101, 104 and 106). The flies and the bridge are scenery, seen from
    below: nothing leads up to them.
  * the Institute's in the theatre THEN, and nothing else of it: portal A's end in the booth; portal B's in the office
    room's north wall, where MAP03 has frame 106; the booth's frame (line id 145, THEN only: no frame at its spot NOW,
    so a door hung there leaves no old door and joins no region) and YELLOW's far side in the gods (line id 204, THEN
    only); YELLOW, leaning in the booth beside its frame; the machine hall's key (HALL_KEY_T) on the stage by the ghost
    light.
  * the booth's door to the gods does not open THEN, from either side: from inside USE says "Locked.", from the gods
    "Bolted on the far side." (AjarTheatre, src/zscript/theatre25.zs).
A door cannot be put down, the turnstile refuses it, and the booth's only way out is YELLOW hung in its frame 145 and
walked through to the gods; YELLOW taken down again leaves the player in the booth with it in hand, and only hung
again lets him out. So YELLOW hangs in 145 whenever the player is anywhere but the booth, once he has been there. The
puzzle (tools/puzzle25.py theatre_check): the porter's door with empty hands, portal A into the booth, YELLOW into 145,
through it into the gods, their drop to the stalls, the steps over the pit, the stage, the key; the office's door,
portal B, the goods lobby, the turnstile, home. The trip is required: the machine hall's doors THEN take the key
(ledger25.zs AjarLedgerSay), and the experiment needs the hall THEN.
"""
import ajarmap
import map_hinges3
from ajarmap import YELLOW, far_id
from udmf import Map, rect

DX, DY = 10240, 0                   # the theatre THEN: MAP03 moved by this (a multiple of 64; THEN's Institute ends at x 8528)
FRAMES = {"booth": 145}             # the theatre's one frame (outside 101..118, 121..138, 190..192)
YELLOW_FAR = far_id(YELLOW)         # 204: its far side in the gods, THEN only (then.zs FarAt: no copy at 224, its own)
LINE_A, LINE_B = 1, 2               # the portals: 150 + n the Institute's end (the goods lobby), 250 + n the theatre's
BOOTH_TAG = 945                     # the booth's door's leaf (shut for good THEN)
THEATRE_T = 20236                   # AjarTheatre (src/zscript/theatre25.zs): args[0] 0 the watcher, 1 the bolt's voice
BOLT_TID = 946                      #   (from the gods), 2 the lock's (from inside)
WATCH_TID = 947
LOCK_TID = 948
HALL_KEY_T = 20237                  # AjarHallKey (theatre25.zs): the machine hall's key

# MAP03's rooms that come (map_hinges3.m's sector numbers), in two excerpts (one would leave rooms of the gods behind:
# excerpt's scenery stops at their rows of seats). FRONT_KEEP, walked from the foyer: the foyer 0-35, the way into
# the stalls 36, the cloakroom's door leaf 41 (it stays behind: a shut door of the foyer), the office 42-47 and its
# door 48 (REPLACE: a bare room behind an open door), the stalls 87-163, the pit 166-167, the stage 168-169 and its lip
# 170-171, the room under it 172 and the grate block 177 (both shut: REPLACE), the flies 254 (scenery). UPPER_KEEP,
# walked from the gods: the gods 231-245, the booth 248-249 and its door 252 (walked through: made an ordinary door
# for the walk, then shut for good), the window 253; the bridge 257 and its landing 258 come as scenery.
STAGE_KEEP = {168, 169, 170, 171, 172, 177, 254}
OFFICE_KEEP = set(range(42, 49))
FRONT_KEEP = set(range(0, 37)) | {41} | OFFICE_KEEP | set(range(87, 164)) | {166, 167} | STAGE_KEEP
LEAVES = {41}
BOOTH_KEEP = {248, 249}
UPPER_KEEP = set(range(231, 246)) | BOOTH_KEEP | {252, 253, 257, 258}
GODS_AT = (-224, 448)
ALL_KEPT = FRONT_KEEP | UPPER_KEEP
PICTURES = ("AJ3P", "AJPA", "AJPB")  # MAP03's framed pictures of colour doors (ajarmap.picture): not THEN

# MAP03's coordinates
FOYER_AT = (-200, 1352)             # where the excerpt is walked from
PIT_EAST = 1152
TREADS = (1024, 1152)               # the rehearsal steps over the pit, on the aisle's line (y AISLE), 32 deep each
AISLE = (416, 480)
TREAD_Z = (16, 32, 48, 64)
STAGE_LIGHT = 120                   # the stage THEN: no show, the working lights off (MAP03: 200)
POOL = (1344, 224, 1792, 416)       # the ghost light's pool on the stage, to its back wall (seen from the booth's window)
POOL_LIGHT = 248
WARM = 0xFFDCA8
LEGS = [(1680, 704, 1696, 896), (1680, 0, 1696, 192)]   # the masking legs, 96 in front of the back wall, full height
GHOST = (1472, 320)                 # the ghost light (MAP03's standing lamp, ajarmap.SCENERY_T), centre stage
LAMP = 2028
HALL_KEY_AT = (1424, 320)           # the machine hall's key, on the boards by the ghost light, on the house's side
OFFICE = (-384, 1696, -128, 1952)   # MAP03's manager's office: THEN a bare room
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

# the Institute's (NOW's coordinates; built THEN by the THEN copy)
PORTER_DOOR = ((-160, -7232), (-160, -7168))     # the service doorway in the lodge's east wall (out east), 16 deep
LOBBY = (-144, -7312, 144, -7104)                 # the goods lobby: the turnstile's strip west of x STILE, then the lobby
STILE = -80                                     # the turnstile's line: rails, the two pedestals, the gap (a squeeze)
GAP = (-7224, -7176)                             # 48, opposite the doorway
POSTS = [(STILE, -7240, STILE + 16, GAP[0]), (STILE, GAP[1], STILE + 16, -7160)]   # the pedestals, east of the line
POST_Z = 56
LOBBY_A = ((144, -7232), (144, -7168))           # portal A's Institute end, the lobby's east wall (out east)
LOBBY_B = ((48, -7104), (112, -7104))            # portal B's, the lobby's north wall (out north)
LOBBY_SILL = 64                                   # ... its floor over the lobby's (one way: from the theatre)
LOBBY_CEIL = 160                                  # (= LOBBY_SILL + the doorway's 96)

NOW_DOOR = "AJ6TN"                  # the lodge's service door NOW, boarded up (64 x 160 on the lodge's wall)
TEX = dict(rail="AJ6TR", post="AJ6TS")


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
    office a bare room (the theatre's side look, no desk), its door open; the booth's ceiling raised; the trap shut
    (the room under the stage, the grate block: stage floor in the stage's boards); the pit cut by the rehearsal steps
    (north and south of them the pit as it was, each half entered by its own step from the stalls); the stage dark but
    for the ghost light's pool, its masking legs standing on it."""
    src = map_hinges3.m
    S = src.sectors
    out = {}
    # the office: one bare room; nothing where its desk was
    out[42] = [(rect(*OFFICE), dict(S[42], id=0, special=0))]
    out.update({i: [] for i in range(43, 48)})
    assert [S[i]["wall"] for i in OFFICE_KEEP - {OFFICE_DOOR}] == [map_hinges3.SIDE.get("wall", "AJWALL")] * 6
    # its door, standing open: the opening OPEN_CEIL high, the leaf's face (its plain one, no lock plate) over it
    leaf = S[OFFICE_DOOR]
    assert leaf["floor"] == leaf["ceil"] == 0
    out[OFFICE_DOOR] = [(src.polys[OFFICE_DOOR], dict(leaf, ceil=OPEN_CEIL, wall=ajarmap.PLAIN.get(leaf["wall"], leaf["wall"])))]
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


def source(keep, leaves=(), leaf=None, replace=None):
    """MAP03 holding only the rooms `keep` (map_hinges3.m's sector numbers): their lines' properties and cuts on
    their edges alone, without MAP03's pictures of colour doors (PICTURES: the Institute's later doing). `leaves`: door
    leaves that stay behind, without any properties (no USE: excerpt shows them shut, by the leaf's own wall). `leaf`:
    the booth's, made an ordinary door (special 12 both sides: excerpt walks through it and brings it, so that the
    booth comes as ground with the gods; build() then gives it its own lines). `replace`: replaced()'s, sectors that
    stand changed in the copy."""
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
        if str(p.get("mid", "")).startswith(PICTURES):
            continue                               # a picture of a door: the foyer's own wall THEN
        s.lineprops[key] = dict(p)
    if leaf:
        a, c, d, b = leaf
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
    places = ajarmap.excerpt(m, source(FRONT_KEEP, LEAVES, replace=rep), FOYER_AT, DX, DY, nailed=False)
    places += ajarmap.excerpt(m, source(UPPER_KEEP, leaf=BOOTH_DOOR, replace=rep), GODS_AT, DX, DY, nailed=False)
    assert not places, places                      # (no recess came along: they are not in the sources)
    m.things[first_thing:] = [th for th in m.things[first_thing:] if th["type"] in ajarmap.SCENERY_T]
    lv.theatre_sectors = (first_sector, len(m.sectors))
    # the office's door, open: over the opening the foyer's wall and the door's architrave (its face laid from the
    # foyer's ceiling), the office's own wall on its side
    d = OFFICE_DOOR
    (ax, ay), (bx, by) = (-288, 1680), (-224, 1680)
    face = ajarmap.PLAIN.get(map_hinges3.m.sectors[d]["wall"], map_hinges3.m.sectors[d]["wall"])
    m.line(T((ax, ay)), T((bx, by)), upper=face, dontpegtop=True)
    m.line(T((ax, ay + 16)), T((bx, by + 16)), upper=map_hinges3.SIDE.get("wall", "AJWALL"), dontpegtop=True)
    # the ghost light, centre stage, and the machine hall's key on the boards beside it, in its pool
    assert LAMP in ajarmap.SCENERY_T
    m.thing(*T(GHOST), LAMP)
    m.thing(*T(HALL_KEY_AT), HALL_KEY_T)
    # the booth's door to the gods (MAP03's leaf, brought by the excerpt as an ordinary door for the walk): shut for
    # good THEN; USE: from inside the lock's voice ("Locked."), from the gods the bolt's
    a, c, d, b = (T(p) for p in BOOTH_DOOR)        # a-b on the booth's side (x -464), c-d on the gods' (x -448)
    box = (a[0], a[1], d[0], d[1])
    leaf = next(i for i in range(first_sector, len(m.sectors)) if m.sectors[i]["floor"] == m.sectors[i]["ceil"]
                and (min(p[0] for p in m.polys[i]), min(p[1] for p in m.polys[i]),
                     max(p[0] for p in m.polys[i]), max(p[1] for p in m.polys[i])) == box)
    m.sectors[leaf]["id"] = BOOTH_TAG
    m.line(a, b, special=130, args=(LOCK_TID,), playeruse=True, repeatspecial=True, exact=True, back=leaf)
    m.line(c, d, special=130, args=(BOLT_TID,), playeruse=True, repeatspecial=True, exact=True, back=leaf)
    m.thing(*T((-424, 448)), THEATRE_T, id=BOLT_TID, args=(1, BOOTH_TAG))
    m.thing(*T((-500, 448)), THEATRE_T, id=LOCK_TID, args=(2, BOOTH_TAG))
    m.thing(*T((-600, 400)), THEATRE_T, id=WATCH_TID, args=(0, FRAMES["booth"]))
    # the booth's frame, YELLOW's far side in the gods; YELLOW leaning beside its frame
    t.used(FRAMES["booth"], "the theatre's frame (the booth)")
    ajarmap.recess(m, T((-720, 416)), T((-720, 480)), (-1, 0), GODS, FRAMES["booth"], YELLOW_FAR)
    t.used(YELLOW_FAR, "YELLOW's far side (the theatre's gods, THEN)")
    ajarmap.recess(m, T((-256, 768)), T((-192, 768)), (0, 1), GODS, YELLOW_FAR, FRAMES["booth"], far_colour=YELLOW)
    ajarmap.door(m, YELLOW, *T(YELLOW_AT), angle=0)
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
    # the test portals (ajarmap.doorway, their theatre's ends the Institute's stone doorway too), each one way by a
    # sill at its far end (64 up: not climbed, and there is no jumping): A from the lobby's east wall to the booth's
    # north wall, SILL over the booth's floor; B from the office room's north wall to the lobby's, LOBBY_SILL over the
    # lobby's floor (else the stage and its key would be walked to from the lobby, YELLOW never hung)
    for n, (l1, l2), lout, lz, (p1, p2), pout, pz in ((LINE_A, LOBBY_A, (1, 0), 0, PORTAL_A, (0, 1), SILL),
                                                      (LINE_B, LOBBY_B, (0, 1), LOBBY_SILL, PORTAL_B, (0, 1), 0)):
        ajarmap.doorway(m, n, then.P(l1), then.P(l2), lout, lz, T(p1), T(p2), pout, pz)
    t.now.cut(d1, d2)
    t.now.line(d1, d2, mid=NOW_DOOR, exact=True)
    lv.notes.setdefault(_lodge(), set()).add((NOW_DOOR, "LA"))      # taken, Doom's wall (notice_looks)
    _clear_of(m, first_sector, check=True)
    lv.theatre_more = len(m.sectors) - lv.theatre_sectors[1]


def measure(lv):
    a, b = lv.theatre_sectors
    xs = [p[0] for poly in lv.m.polys[a:b] for p in poly]
    return [f"    MAP25 the theatre THEN (MAP03 + {DX}, x {min(xs)}..{max(xs)}): {b - a} sectors of MAP03's (the office "
            f"bare behind its open door; the booth {BOOTH_CEIL} high; the stage's trap shut, {len(TREAD_Z)} steps over the "
            f"pit, the stage dark but the ghost light's pool), {lv.theatre_more} more for its frame, the portals, the "
            f"porter's door, the turnstile and the goods lobby; one frame, "
            + ", ".join(f"{n} ({k})" for k, n in FRAMES.items()) + f", YELLOW's far side {YELLOW_FAR} (the gods); portal "
            f"A doorway {150 + LINE_A}/{250 + LINE_A} into the booth over a sill {SILL - GODS} high, portal B "
            f"{150 + LINE_B}/{250 + LINE_B} from the office room to the lobby over one {LOBBY_SILL} high (each one way); a squeeze at the turnstile; the booth's door shut for "
            f"good; the machine hall's key on the stage; nothing nailed up, no sign"]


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
