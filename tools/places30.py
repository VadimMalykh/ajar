"""MAP30's two places AFTER, between the breach and the old hall: the theatre (MAP03) and the hotel (MAP02), and the
ways that join them to the town (task `map30-places`, stage 1: the ground and the ways; PLAN.md, "MAP30: the theatre and
the hotel AFTER, as designed", and its "Stage 1 as built").

The way, in order (NOW's coordinates for the town's end, MAP03's and MAP02's own for the places):
  the mouth       the breach's passage through the safe deposit's front, x 2480..2512, y -2176..-2112 at 160, 96
                  high, then joint 1's line at x 2512 (its stub x 2512..2560).
  tunnel 1        (MAP03's coordinates) from joint 1's other line at x 2128, y 1440..1504 (its stub west of it) east
                  along y 1440..1504: 128 of passage, the squeeze (x 2256..2272, 48 wide: empty hands from here on,
                  and no monster of the places comes out; ajarmap.squeeze, Doom's stone), on to x 2384, then south down
                  six steps of 16 (160 to 64) and on at 64 to a ragged break in the green room's north wall (x
                  2320..2384, y 1152). Two lines that stop sound. (The squeeze is not in the mouth, where the brief put
                  it: 32 of passage there, and a demon, 60 wide, could not come through the joint past it.)
  the theatre     MAP03 lifted by ajarmap.excerpt from the foyer: the foyer, the stalls, the pit, the stage and all
                  backstage walked (the heap against the stage's front, the grate to the room under the stage sunk to
                  the pit's floor, the dressing rooms' doors torn off), with the circle, the gods and the bridge as
                  scenery. Out by the stalls' way into the foyer.
  tunnel 2        (MAP03's) a ragged break in the foyer's north wall (x 144..208, y 1680..1696), north to y 1840,
                  west along y 1776..1840 to the hotel's front doors (MAP02's x 512, y 16..144: the doors gone, an
                  opening 128 wide). Two lines that stop sound.
  the hotel       MAP02 lifted from the lobby: the lobby, the hall, rooms 101..106 (every door on the ground floor
                  torn off), the dining room, the kitchen; the balcony and the floor above as scenery.
  tunnel 3        (MAP02's) from the kitchen's north wall where frame 105 stood (x -1696..-1632, y 848) north, ten
                  steps of 16 (0 to 160), then east along y 1216..1280 to joint 2's line at x -1504 (its stub east).
  to the gallery  joint 2's other line at x 2608 (NOW's; its stub x 2560..2608), 64 of passage, the breach's squeeze
                  (ajarend.breach, x 2672..2688) into the old hall's gallery.
Every piece of the places is AFTER (then.zs: y < -5096), west of anything else of the level, at multiples of 64 from
their levels' own places (walls are laid by where they are). No company, no pick-ups, no keys, no doors that are carried
(stage 3 brings the company and the supplies); the look is MAP10's plain one at AFTER's light (stage 2: the ruin)."""
import copy

import ajarmap
import backrooms as XR
import map_hinges2
import sidetrace
import map_hinges3
import ruin30
from udmf import rect

STONE, STONE_F = "STONE2", "FLAT1"      # Doom's stone (ajarend.STONE, STONE_F)
WAY_LIGHT = 112                         # the tunnels' light (the breach's passage's: map_asyouwere.PASSAGE_LIGHT)
WAY_H = 96                              # the tunnels' height over their floor (the breach's passage's)
END_FLOOR = 160                         # the landing's, the gallery's
# the town's end (NOW's coordinates, AFTER's y by t.after.P): the front, the joints' lines, where their stubs meet, the
# breach's squeeze
FRONT_X, JOINT1_X, STUBS_X, JOINT2_X, BREACH_X = 2480, 2512, 2560, 2608, 2672
BAY = (-2176, -2112)                    # the landing's and the gallery's west bay's y
JOINT1, JOINT2 = 4, 5                   # backrooms.joint's n: lines 154/254 (the mouth, tunnel 1), 155/255 (tunnel 3,
                                        # the gallery's passage); the bus's doorways are 1..3
# where the places stand: MAP03's (0, 0) and MAP02's (0, 0) in NOW's coordinates (AFTER: y - 8192)
THEATRE = (-2560, -2816)
HOTEL = (THEATRE[0] - 576, THEATRE[1] + 1728)       # the lobby 48 north of the foyer (MAP03's x -576..-64, y 1728..2176)
STAGE_TAG = 3990                        # the stage's sectors (map30.zs Map30Places saved there until 2026-12-20; no more)
# MAP03's (the theatre's own coordinates)
T_JOINT = ((2128, 1440), (2128, 1504))  # joint 1's line in the theatre's ground (stub x 2048..2128)
T_SQUEEZE = 2256                        # tunnel 1's squeeze, x 2256..2272 (128 of passage before it: a demon fits)
T_BREAK = (2320, 2384)                  # tunnel 1's break in the green room's north wall (y 1152)
T_STEPS = [(1400, 144), (1360, 128), (1320, 112), (1280, 96), (1240, 80)]   # tunnel 1's steps down (south end, floor)
T2_X = (144, 208)                       # tunnel 2's north leg (the foyer's north wall y 1680..1696)
T2_Y = (1776, 1840)                     # ... its west leg
GRATE = 177                             # MAP03's grate between the pit and the room under the stage (sunk)
DOOR_LEAVES_T = (184, 187, 200)         # the dressing rooms' doors and the star's (RED's room's, two locks)
STAGE_SECTORS = (168, 169)              # MAP03's stage, on which the save is made
# MAP03's mapcheck mends (map_opendoor_theatre's): the bar's counter to the wall, the sofa's arms, three lamps off the wall
BAR_BACK = (60, 65, 70, 75)
SOFA_ARMS = (204, 206, 207, 209)
NUDGE = {(1168, 1072): (1168, 1068), (616, 1072): (616, 1068), (728, 1072): (728, 1068)}
# The cloakroom's backpack lit (Vadim's note of 2026-12-19, "here should be backpack in theatre, right?": at the room's
# 104 the bag by the counter read as a dark blob). MAP03's two sectors of the room (map_hinges3's fitted(): the counter
# x -912..-880 at 48, the floor x -880..-656) cut into a grid; the corner by the counter's north end, where the bag lies
# (BACKPACK in SUPPLIES_T) and Doom's candelabrum stands on the counter (ruin30.T_THINGS), CLOAK_LIT, a ring round it
# CLOAK_RING, the rest the room's own (ruin30.T_LIGHT). MAP03's coordinates.
CLOAK_SECTORS = (39, 40)
CLOAK_XS, CLOAK_YS = (-912, -880, -792, -752, -656), (1100, 1236, 1284, 1356)
CLOAK_LIT, CLOAK_RING = 168, 136
# MAP02's
H_FRONT = ((512, 16), (512, 144))       # the front doors (a picture, AJ2X1): an opening to tunnel 2
H_KITCHEN = (-1696, -1632)              # tunnel 3's mouth in the kitchen's north wall (y 848: frame 105's place)
H_JOINT = ((-1504, 1216), (-1504, 1280))    # joint 2's line (stub x -1504..-1424)
DOOR_LEAVES_H = (65, 74, 85, 94, 114, 125, 134, 141, 151, 171, 180, 187)  # the kitchen's door, rooms 101..106, baths
# what of the levels' things comes along: what stands (lamps, candles, columns, trees, the dead and the blood), the
# barons' old bones; no monster, pick-up, key, door or frame
DECOR = ajarmap.SCENERY_T | {ajarmap.BONES_T} | {10, 12, 15, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31,
                                                  32, 33, 36, 37, 41, 42, 43, 47, 49, 50, 51, 52, 53, 54, 59, 60, 61,
                                                  62, 63, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81}
STONE_LOOK = dict(light=WAY_LIGHT, wall=STONE, side=STONE, ftex=STONE_F, ctex=STONE_F)


def dark(light):
    """AFTER's light for a place's sector (MAP02's lobby 200 -> 136, MAP03's stage 160 -> 120)."""
    return max(96, int(96 + (light - 96) * 0.4) // 8 * 8)


def opening_of(sec):
    """A door's leaf made an opening: its jambs (the leaf's sides, AJTRIM) stay, the door is gone."""
    return dict(sec, ceil=sec["floor"] + ajarmap.DOOR_H, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF", light=170, id=0,
                special=0)


def unhang(s, i):
    """The lines of the leaf i lose their door (special, lock, line id): it is a plain opening."""
    def on(v, a, b):
        return ((b[0] - a[0]) * (v[1] - a[1]) == (b[1] - a[1]) * (v[0] - a[0])
                and min(a[0], b[0]) <= v[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= v[1] <= max(a[1], b[1]))
    p = s.polys[i]
    n = 0
    for a, b in zip(p, p[1:] + p[:1]):
        for key, props in s.lineprops.items():
            if all(on(v, a, b) for v in key) and props.get("special") in (12, 13):
                for k in ("special", "args", "id", "playeruse", "repeatspecial"):
                    props.pop(k, None)
                n += 1
    assert n == 2, (i, n)                       # its two faces


def theatre_source():
    """MAP03 as it stands AFTER, to be lifted: the dressing rooms' doors torn off, the grate sunk to the pit's floor
    (the room under the stage walked out of), MAP03's mapcheck mends, the ruin (ruin30.theatre: the mound against the
    stage, the hole over it, the break across the house)."""
    src = map_hinges3.m
    s = copy.deepcopy(src)
    S = src.sectors
    for i in DOOR_LEAVES_T:
        assert S[i]["floor"] == S[i]["ceil"] == map_hinges3.STAGE, i
        s.sectors[i] = opening_of(S[i])
        unhang(s, i)
    assert S[GRATE]["floor"] == map_hinges3.STAGE and S[167]["floor"] == -48
    s.sectors[GRATE] = dict(S[GRATE], floor=-48, id=0)
    for i in BAR_BACK:
        assert S[i]["floor"] == 0 and S[i - 1]["floor"] == 40 and src.polys[i][0][0] == src.polys[i - 1][0][0], i
        s.sectors[i] = dict(S[i - 1])
    for i in SOFA_ARMS:
        assert S[i]["floor"] == map_hinges3.STAGE and S[208]["floor"] == map_hinges3.STAGE + 40
        s.sectors[i] = dict(S[208])
    for i in STAGE_SECTORS:
        s.sectors[i] = dict(S[i], d_stage=1)
    ruin30.theatre(s, src)                  # the ruin's (stage 2): the break, the mound and the hole
    for th in s.things:
        at = NUDGE.get((th["x"], th["y"]))
        if at:
            th["x"], th["y"] = at
    cloak_light(s, src)
    return s


def cloak_light(s, src):
    """The cloakroom's corner by the counter's north end lit (CLOAK_LIT, CLOAK_RING): its two sectors cut along
    CLOAK_XS, CLOAK_YS (the first cell in each one's place, the rest after every other sector), each cell its light as
    d_light (ruin30.dress keeps it)."""
    xs, ys = CLOAK_XS, CLOAK_YS
    for i in CLOAK_SECTORS:
        poly = src.polys[i]
        x1, x2 = min(p[0] for p in poly), max(p[0] for p in poly)
        y1, y2 = min(p[1] for p in poly), max(p[1] for p in poly)
        assert len(poly) == 4 and (y1, y2) == (ys[0], ys[-1]) and x1 in xs and x2 in xs, (i, poly)
    for i in CLOAK_SECTORS:
        poly, sec = s.polys[i], s.sectors[i]
        x1, x2 = min(p[0] for p in poly), max(p[0] for p in poly)
        cells = [(a, b, c, d) for a, c in zip(xs, xs[1:]) if x1 <= a and c <= x2 for b, d in zip(ys, ys[1:])]
        for k, (a, b, c, d) in enumerate(cells):
            light = CLOAK_LIT if c <= xs[2] and b >= ys[2] else CLOAK_RING if c <= xs[3] and b >= ys[1] else None
            props = dict(sec, d_light=light) if light else {k2: v for k2, v in sec.items() if k2 != "d_light"}
            rect = [(a, b), (a, d), (c, d), (c, b)]
            if k == 0:
                s.polys[i], s.sectors[i] = rect, props
            else:
                s.polys.append(rect)
                s.sectors.append(props)


def hotel_source():
    """MAP02 as it stands AFTER, to be lifted: every door of the ground floor torn off, the front doors gone."""
    src = map_hinges2.m
    s = copy.deepcopy(src)
    for i in DOOR_LEAVES_H:
        assert src.sectors[i]["floor"] == src.sectors[i]["ceil"] == 0, i
        s.sectors[i] = opening_of(src.sectors[i])
        unhang(s, i)
    front = s.lineprops[frozenset(H_FRONT)]
    assert front.get("mid", "").startswith("AJ2X"), front
    del s.lineprops[frozenset(H_FRONT)]
    ruin30.hotel(s, src)                    # the ruin's (stage 2): the break, the dining room's mound and hole
    return s


def lift(m, src, at, dx, dy):
    """ajarmap.excerpt of src from `at`, moved by dx, dy: its things only those that stand (DECOR), its light AFTER's.
    Returns the new sectors' indices."""
    first, things, keys = len(m.sectors), len(m.things), set(m.lineprops)
    ajarmap.excerpt(m, src, at, dx, dy, bones=True)
    # excerpt brings every line's properties of src, also where nothing of it came (MAP10's pieces lie far apart):
    # here the two places are near each other, and one's stray lines would fall on the other's walls
    edges = [(p[k], p[(k + 1) % len(p)]) for p in m.polys[first:] for k in range(len(p))]

    def on(v, a, b):
        return ((b[0] - a[0]) * (v[1] - a[1]) == (b[1] - a[1]) * (v[0] - a[0])
                and min(a[0], b[0]) <= v[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= v[1] <= max(a[1], b[1]))
    for key in set(m.lineprops) - keys:
        u, v = tuple(key)
        if not any(on(u, a, b) and on(v, a, b) for a, b in edges):
            del m.lineprops[key]
    m.things[things:] = [th for th in m.things[things:] if th["type"] in DECOR]
    for s in m.sectors[first:]:
        s["light"] = dark(s["light"])
    return list(range(first, len(m.sectors)))


def way(m, poly, floor, **k):
    """A piece of a tunnel of Doom's stone."""
    return m.sector(poly, floor=floor, ceil=k.pop("ceil", floor + WAY_H), **dict(STONE_LOOK, **k))


def hide(m, i):
    """The sector i's lines are not drawn on the automap (a joint's stub: the passage reads as one)."""
    p = m.polys[i]
    for a, b in zip(p, p[1:] + p[:1]):
        m.line(a, b, dontdraw=True)


def build(m, P):
    """The places and their ways. P: NOW's coordinates to the map's AFTER (Times.after.P)."""
    tx, ty = P(THEATRE)
    hx, hy = P(HOTEL)
    T = lambda p: (p[0] + tx, p[1] + ty)        # noqa: E731  (MAP03's coordinates to the map's)
    H = lambda p: (p[0] + hx, p[1] + hy)        # noqa: E731  (MAP02's)
    out = {}

    # --- the mouth: the passage through the front to joint 1 ----------------------------------------------------------
    y1, y2 = P((0, BAY[0]))[1], P((0, BAY[1]))[1]
    out["mouth"] = way(m, rect(FRONT_X, y1, JOINT1_X, y2), END_FLOOR)
    # --- the gallery's passage: joint 2 to the breach's squeeze (ajarend.breach at BREACH_X) ---------------------------
    out["passage"] = way(m, rect(JOINT2_X, y1, BREACH_X, y2), END_FLOOR)

    # --- the theatre ------------------------------------------------------------------------------------------------
    first = len(m.sectors)
    out["theatre"] = lift(m, theatre_source(), (-200, 1352), tx, ty)
    out["stage"] = [k for k in out["theatre"] if m.sectors[k].pop("d_stage", None)]
    for k in out["stage"]:
        m.sectors[k]["id"] = STAGE_TAG
    for k in range(first, len(m.sectors)):
        m.sectors[k].pop("d_stage", None)
    # tunnel 1: joint 1's line, east, the squeeze, the steps down, the break into the green room
    (ax, ay1), (_, ay2) = T_JOINT
    b1, b2 = T_BREAK
    q1, q2 = T_SQUEEZE, T_SQUEEZE + 16
    t1 = [way(m, [T(p) for p in rect(ax, ay1, q1, ay2)], END_FLOOR)]           # from the joint east
    i = len(m.sectors)
    ajarmap.squeeze(m, T((q1, ay2 - 8)), T((q1, ay1 + 8)), (1, 0), END_FLOOR)
    m.sectors[i].update(wall=STONE, side=STONE, ftex=STONE_F, ctex=STONE_F, light=WAY_LIGHT)
    m.line(T((q1, ay1 + 8)), T((q1, ay2 - 8)), upper=STONE)
    m.line(T((q2, ay1 + 8)), T((q2, ay2 - 8)), upper=STONE)
    out["squeeze"] = i
    t1 += [way(m, [T(p) for p in rect(q2, ay1, b1, ay2)], END_FLOOR),
           way(m, [T(p) for p in rect(b1, ay1, b2, ay2)], END_FLOOR)]         # the corner
    top = ay1
    for south, floor in T_STEPS:
        t1.append(way(m, [T(p) for p in rect(b1, south, b2, top)], floor))
        top = south
    t1.append(way(m, [T(p) for p in rect(b1, 1168, b2, top)], map_hinges3.STAGE))
    # the break: the green room's wall (16) torn through, its sides ragged
    t1.append(way(m, [T(p) for p in [(b1, 1152), (b1 - 6, 1158), (b1 + 2, 1168), (b2 - 4, 1168), (b2 + 5, 1161),
                                     (b2, 1152)]], map_hinges3.STAGE, ceil=map_hinges3.STAGE + 88))
    m.line(T((b1, 1400)), T((b2, 1400)), blocksound=True)                    # sound stops in the tunnel (two lines)
    m.line(T((b1, 1280)), T((b2, 1280)), blocksound=True)
    out["tunnel1"] = t1
    sa, sb = XR.joint(m, JOINT1, (T(T_JOINT[0]), T(T_JOINT[1])), (-1, 0), ((JOINT1_X, y1), (JOINT1_X, y2)), (1, 0),
                      floor=END_FLOOR, height=WAY_H, stub_a=80, stub_b=STUBS_X - JOINT1_X, look=STONE_LOOK)
    hide(m, sa)
    hide(m, sb)

    # --- tunnel 2: the foyer to the hotel's front doors ---------------------------------------------------------------
    x1, x2 = T2_X
    w1, w2 = T2_Y
    hfx = H(H_FRONT[0])[0] - tx                 # the hotel's front in MAP03's coordinates (x -64)
    t2 = [way(m, [T(p) for p in [(x1, 1680), (x1 + 5, 1686), (x1 - 3, 1696), (x2 + 4, 1696), (x2 - 2, 1689),
                                 (x2, 1680)]], 0, ceil=88),                   # the foyer's north wall torn through
          way(m, [T(p) for p in rect(x1, 1696, x2, w1)], 0),
          way(m, [T(p) for p in rect(x1, w1, x2, w2)], 0),                    # the corner
          way(m, [T(p) for p in rect(64, w1, x1, w2)], 0),
          way(m, [T(p) for p in rect(hfx + 32, w1, 64, w2)], 0)]
    # the hotel's front doors gone: their place an opening of the doors' width, 32 deep, to the tunnel
    fy1, fy2 = H(H_FRONT[0])[1] - ty, H(H_FRONT[1])[1] - ty
    t2.append(way(m, [T(p) for p in rect(hfx, fy1, hfx + 32, fy2)], 0, ceil=128))
    m.line(T((x1, w1)), T((x2, w1)), blocksound=True)
    m.line(T((64, w1)), T((64, w2)), blocksound=True)
    out["tunnel2"] = t2

    # --- the hotel ------------------------------------------------------------------------------------------------------
    out["hotel"] = lift(m, hotel_source(), (256, 96), hx, hy)
    blind = sidetrace.blind(m, hx, hy, 112, 104, jamb=88)    # the garden's doorway on the gallery (the side frames' trace)
    if blind is not None:
        m.sectors[blind]["d_light"] = 112
        out["hotel"].append(blind)
    # tunnel 3: the kitchen's north wall (where frame 105 stood), north, ten steps up, east to joint 2
    k1, k2 = H_KITCHEN
    (jx, jy1), (_, jy2) = H_JOINT
    t3 = [way(m, [H(p) for p in [(k1, 848), (k1 - 4, 856), (k1 + 3, 864), (k2 - 2, 864), (k2 + 5, 857), (k2, 848)]],
              0, ceil=88),
          way(m, [H(p) for p in rect(k1, 864, k2, 896)], 0)]
    for n in range(10):
        t3.append(way(m, [H(p) for p in rect(k1, 896 + 32 * n, k2, 928 + 32 * n)], 16 * (n + 1)))
    assert 928 + 32 * 9 == jy1 and 16 * 10 == END_FLOOR
    t3.append(way(m, [H(p) for p in rect(k1, jy1, k2, jy2)], END_FLOOR))      # the corner
    t3.append(way(m, [H(p) for p in rect(k2, jy1, jx, jy2)], END_FLOOR))
    m.line(H((k1, 896 + 32 * 3)), H((k2, 896 + 32 * 3)), blocksound=True)
    m.line(H((k2, jy1)), H((k2, jy2)), blocksound=True)
    out["tunnel3"] = t3
    sa, sb = XR.joint(m, JOINT2, (H(H_JOINT[0]), H(H_JOINT[1])), (1, 0), ((JOINT2_X, y1), (JOINT2_X, y2)), (-1, 0),
                      floor=END_FLOOR, height=WAY_H, stub_a=80, stub_b=JOINT2_X - STUBS_X, look=STONE_LOOK)
    hide(m, sa)
    hide(m, sb)
    # the ruin's look (stage 2): names by the side of each place's break, lights, the pocket, Doom's lights
    out["pocket"] = ruin30.dress(m, out, (tx, ty), (hx, hy), T, H)
    # the two stubs behind the front meet at x STUBS_X: nothing passes there (nothing could: a thing's centre never
    # leaves its side of a portal line), nor is anything seen or heard across it
    m.line((STUBS_X, y1), (STUBS_X, y2), blocking=True, blockeverything=True, blocksight=True, blocksound=True,
           dontdraw=True)
    return out


# =================================================================================================================
# THE COMPANY AND THE SUPPLIES (stage 3; PLAN.md, "MAP30: the theatre and the hotel AFTER, as designed" and its "Stage 3
# as built"). Plain monsters of the level: no thing id, no line, no region of the leak (map30.zs Map30Places.InPlaces
# tells the places' things by where they stand, for the tests). Not deaf but the hotel's six nests (UDMF ambush: they
# wake by sight alone, as he passes their torn doorways). Thinned on skills 1 and 2 by kind, as the town's (no skill=:
# udmf._skills); made after the town's company (map_asyouwere calls company() after its own), so that the town's
# thinning stays as it was. Supplies: plain pick-ups, the same on every skill.
# (kind, x, y, angle, deaf): the places' own coordinates (MAP03's for the theatre, MAP02's for the hotel)
# =================================================================================================================
ZOMBIE, SERGEANT, IMP, DEMON, SPECTRE, CG, KNIGHT, REVENANT, CACO, MANCUBUS = 3004, 9, 3001, 3002, 58, 65, 69, 66, 3005, 67
DEAF, AWAKE = True, False
EAST, NORTH, SOUTH = 0, 90, 270
# the theatre: backstage nobody; the house about 35, all asleep until he is seen or heard, facing the stage
COMPANY_T = [
    # (2026-12-19, the house fought itself; mended by placement only: the demons on the south aisle and the mound's
    # lanes' feet; the shotgun guys along the stalls' north edge by the pit, their line to the stage over the pit; the
    # imps in the back rows, behind everyone; the circle's chaingunners at its west end, the imps east of them, so that
    # the imps going east along the rail toward him never cross the chaingunners' line)
    ("stalls", [(DEMON, 912, 150, EAST, AWAKE), (DEMON, 912, 270, EAST, AWAKE), (DEMON, 912, 40, EAST, AWAKE),   # the lanes'
                (DEMON, 800, 32, EAST, AWAKE), (DEMON, 680, 32, EAST, AWAKE), (DEMON, 560, 32, EAST, AWAKE),     # feet, the south aisle
                (IMP, 160, 260, EAST, AWAKE), (IMP, 408, 200, EAST, AWAKE), (IMP, 240, 448, EAST, AWAKE),
                (IMP, 330, 448, EAST, AWAKE), (IMP, 160, 620, EAST, AWAKE), (IMP, 408, 680, EAST, AWAKE),
                (IMP, 280, 760, EAST, AWAKE), (IMP, 536, 760, EAST, AWAKE),
                (SERGEANT, 990, 640, EAST, AWAKE), (SERGEANT, 990, 720, EAST, AWAKE), (SERGEANT, 990, 800, EAST, AWAKE),
                (SERGEANT, 990, 870, EAST, AWAKE)]),
    ("pit", [(KNIGHT, 1104, 500, EAST, AWAKE), (KNIGHT, 1104, 780, EAST, AWAKE)]),            # by the baron's bones
    ("circle", [(IMP, 620, 936, SOUTH, AWAKE), (IMP, 740, 932, SOUTH, AWAKE), (IMP, 860, 940, SOUTH, AWAKE),
                (IMP, 990, 930, SOUTH, AWAKE), (CG, 420, 932, SOUTH, AWAKE), (CG, 500, 932, SOUTH, AWAKE)]),
    ("gods", [(REVENANT, -40, 260, EAST, AWAKE), (REVENANT, -40, 640, EAST, AWAKE), (MANCUBUS, -100, 448, EAST, AWAKE)]),
    ("bridge", [(IMP, 300, -48, EAST, AWAKE), (IMP, 550, -48, EAST, AWAKE), (IMP, 780, -48, EAST, AWAKE)]),
    ("pocket", [(CACO, 960, -330, NORTH, AWAKE), (CACO, 1072, -330, NORTH, AWAKE), (CACO, 1016, -200, NORTH, AWAKE)]),
]
# the hotel: the lobby awake to a shot; each guest room a nest, deaf, out of sight of the hall's east end and in
# sight of its own torn doorway; the dining room awake; the kitchen nobody
COMPANY_H = [
    ("lobby", [(IMP, 400, 90, EAST, AWAKE), (IMP, 420, 330, EAST, AWAKE), (IMP, 160, 250, EAST, AWAKE),
               (SERGEANT, 22, 426, EAST, AWAKE),                                   # behind the desk (at its west end)
               (CG, 120, 512, SOUTH, AWAKE), (CG, 400, 512, SOUTH, AWAKE)]),           # the balcony (112)
    ("101", [(SERGEANT, -200, 440, SOUTH, DEAF), (SERGEANT, -260, 480, SOUTH, DEAF)]),
    ("102", [(IMP, -210, 20, NORTH, DEAF), (IMP, -270, -20, NORTH, DEAF), (IMP, -220, -70, NORTH, DEAF)]),
    ("103", [(SPECTRE, -650, 420, SOUTH, DEAF), (SPECTRE, -730, 490, SOUTH, DEAF)]),      # the dark room
    ("104", [(REVENANT, -680, 20, NORTH, DEAF)]),                                       # RED's room in MAP02
    ("105", [(KNIGHT, -1110, 430, SOUTH, DEAF), (IMP, -1180, 480, SOUTH, DEAF), (IMP, -1070, 350, SOUTH, DEAF)]),  # the suite
    ("106", [(CG, -1110, 20, NORTH, DEAF), (CG, -1170, 60, NORTH, DEAF)]),
    ("dining", [(MANCUBUS, -1860, 400, EAST, AWAKE), (IMP, -1560, 450, EAST, AWAKE), (IMP, -1760, 260, EAST, AWAKE)]),
]
SHELLS, SHELL_BOX, CLIP, AMMO_BOX, ROCKET, ROCKET_BOX = 2008, 2049, 2007, 2048, 2010, 2046
LAUNCHER, STIM, MEDIKIT, GREEN, BONUS_ARMOUR = 2003, 2011, 2012, 2018, 2015
BACKPACK = 8
# (kind, x, y, place): on tables and floors where they are seen from the doorways
SUPPLIES_T = [
    # backstage, before the house: what the house needs (revenants, knights, a mancubus, cacodemons at range)
    (SHELL_BOX, 2200, 944, "green room"), (MEDIKIT, 2290, 944, "green room"), (GREEN, 2250, 1100, "green room"),
    # the rocket launcher on his way to the corridor, its rockets by the shells, before him as he comes out of tunnel 1
    # (task map30-ammo-way, 2026-12-25: until then in the star's room, which he passes at right angles)
    (LAUNCHER, 2215, 1030, "green room"), (ROCKET_BOX, 2330, 944, "green room"), (ROCKET, 2236, 944, "green room"),
    (ROCKET, 2254, 944, "green room"),
    (SHELLS, 1250, 1320, "dressing room 1"), (SHELLS, 1310, 1320, "dressing room 1"), (MEDIKIT, 1200, 1150, "dressing room 1"),
    (AMMO_BOX, 1600, 1320, "dressing room 2"), (STIM, 1660, 1320, "dressing room 2"),
    (MEDIKIT, 1880, 1300, "the star's"),
    # the house: on the stage's back and in the pit, so that he must move to resupply
    (ROCKET_BOX, 1760, 320, "the stage's back"), (SHELL_BOX, 1760, 200, "the stage's back"),
    (STIM, 1760, 440, "the stage's back"), (STIM, 1760, 490, "the stage's back"),
    (ROCKET_BOX, 1104, 640, "the pit"), (SHELL_BOX, 1104, 860, "the pit"), (STIM, 1080, 440, "the pit"),
    (STIM, 1128, 440, "the pit"),
    # the cloakroom (Doom's side of the break): the bag nobody came back for, at MAP03's own spot (map_hinges3: (-840,
    # 1320), 40 off the counter, 36 off the north wall), as in every copy of the theatre (map_opendoor_theatre.BACKPACK_AT;
    # Vadim, 2026-12-19: "Map30 - here should be backpack in theatre, right?")
    (BACKPACK, -840, 1320, "cloakroom"),
]
SUPPLIES_H = [
    # each nest's room pays for itself, in the room or its bath
    (SHELLS, -128, 470, "101"), (STIM, -430, 480, "101"),
    (SHELLS, -128, -20, "102"), (CLIP, -300, 100, "102"),
    (SHELLS, -576, 450, "103"), (SHELLS, -576, 500, "103"), (STIM, -880, 470, "103"),
    (ROCKET, -576, 10, "104"), (ROCKET, -576, -30, "104"), (SHELLS, -760, 100, "104"), (STIM, -880, -30, "104"),
    (SHELLS, -1024, 430, "105"), (SHELLS, -1024, 480, "105"), (CLIP, -1200, 330, "105"),
    (MEDIKIT, -1328, 536, "105"),                                   # in the bath, on the tub: where MAP02 hid key 3
    (ROCKET_BOX, -1024, -20, "106"),
    # the kitchen, before the flood (quiet): health and a little more
    (MEDIKIT, -1850, 640, "kitchen"), (MEDIKIT, -1850, 700, "kitchen"), (SHELL_BOX, -1850, 770, "kitchen"),
    (AMMO_BOX, -1500, 600, "kitchen"),
    (BONUS_ARMOUR, -1600, 800, "kitchen"), (BONUS_ARMOUR, -1570, 800, "kitchen"), (BONUS_ARMOUR, -1540, 800, "kitchen"),
    (BONUS_ARMOUR, -1510, 800, "kitchen"), (BONUS_ARMOUR, -1480, 800, "kitchen"),
]
COMPANY_THINGS = []         # (index in m.things, "T" or "H", place): for the reckoning (budget.reckon) and the notes
SUPPLY_THINGS = []


def company(m, P):
    """The places' company and supplies on MAP30 (P: NOW's coordinates to AFTER's, as build's)."""
    tx, ty = P(THEATRE)
    hx, hy = P(HOTEL)
    for where, (ox, oy), table, supplies in (("T", (tx, ty), COMPANY_T, SUPPLIES_T), ("H", (hx, hy), COMPANY_H, SUPPLIES_H)):
        for place, spots in table:
            for kind, x, y, angle, deaf in spots:
                COMPANY_THINGS.append((len(m.things), where, place))
                k = dict(ambush=True) if deaf else {}
                m.thing(x + ox, y + oy, kind, angle=angle, **k)
        for kind, x, y, place in supplies:
            SUPPLY_THINGS.append((len(m.things), where, place))
            m.thing(x + ox, y + oy, kind)
    assert not any(m.things[i].get("id") for i, *_ in COMPANY_THINGS)
