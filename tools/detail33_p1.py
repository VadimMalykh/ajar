"""MAP33's detail, part 1 (the yellow way) and every corridor of the three parts (tools/detail33.py says how).

S the gatehouse: a coffered ceiling (beams to 176 on a grid of 128 through the pillars, lamp coffers over the
counter and the middle), a terrazzo border, a mat at the north doorway; the key cabinet behind the counter, the time
clock and card racks by the north doorway, two radiators in the east wall (niches).
The coal yard (the showpiece): mounds of coal inside the heaps' first tiers; lift strips that draw its walls up into
a stepped roofline (the boiler house's bulk east, the gatehouse block and the gallery's parapet south, the coal store
west); bays in the east wall between its windows (a roller door, louvres); the rail gate in the west wall and two
tracks from it to a buffer stop; a conveyor gallery along the bunker (a 3D floor, 352 to 448) with a tripper house;
floodlights over brighter ground; hazard stripes before the gate and the mouth; beyond the north wall a rim with three
coal silos and a hopper tower (the skyline).
The boiler house: roof trusses (mid textures) every 352 with hanging lamps, flue ducts from the boilers to the north
wall (320: 192 over the catwalk), tall lit windows high in the south and west walls, gauge boards, the firing floor's
plate and drain.
The ash tunnel: ribs, lamps under the trays, the ash channel; the cache: shelves.
The pump room: pipes overhead (304), drains round the pumps, a tiled border, gauges, valve wheels.
The stack court: the chimney on a plinth ring rising to 1100 (a ladder, an ash door), lifted walls, bays, the flue
bridge from the west wall to the chimney (a 3D floor, 320 to 384).
"""
import math

import detail33 as D
from detail33 import lift, rect

G = 0


# =====================================================================================================================
# S, the gatehouse
# =====================================================================================================================
S_BEAM_X = (128, 256, 384, 512, 640)          # through the pillars' middles (256, 512)
S_BEAM_Y = (2656, 2784, 2912, 3040)           # (2784: the pillars' middle)
S_COFFERS = [(136, 2920, 248, 3032), (264, 2792, 376, 2904), (392, 2792, 504, 2904), (520, 2920, 632, 3032),
             (392, 3048, 504, 3200)]


def s_feats(S, feats):
    x1, y1, x2, y2 = S.S_BOX
    border = [((x1, y1, x2, y1 + 32), {}), ((x1, y2 - 32, x2, y2), {}), ((x1, y1 + 32, x1 + 32, y2 - 32), {}),
              ((x2 - 32, y1 + 32, x2, y2 - 32), {})]
    border = [(r, dict(d_floor=("BD", G))) for r, _ in border]
    beam = dict(ceil=176, d_upper=("BM", dict(kind="plaster", z=192)), d_ceil="BU")
    beams = [((x - 8, y1, x + 8, y2), beam) for x in S_BEAM_X] + [((x1, y - 8, x2, y + 8), beam) for y in S_BEAM_Y]
    coffers = [(c, dict(light=224, d_ceil="LC")) for c in S_COFFERS]
    mat = [((448, 3136, 576, 3200), dict(d_floor=("MT", G)))]
    over = [(r, dict(ch, ceil=192, d_upper=None, d_ceil=None)) for r, ch in feats]   # (the counter: no beam on it)
    return border + feats + coffers + beams + over + mat


def s_after(S, X):
    # the key cabinet behind the counter (west wall), the time clock and card racks (west wall; the north wall by the
    # doorway, where they were, has the barred frame of the Pair: map_station.py, S_MOUTH),
    # two radiators (east wall, clear of picture 2)
    assert X.recess((0, 3056), (0, 3184), (-1, 0), 24, 40, 168, room=(8, 3120), face=("PH", {}), wall=("NW", {}),
                    ctex="NB", ftex="NB") is not None, "the key cabinet"
    assert X.recess((0, 2640), (0, 2768), (-1, 0), 16, 32, 160, room=(8, 2704), face=("TC", {}),
                    wall=("NW", {}), ctex="NB", ftex="NB") is not None, "the time clock"
    for ya, yb in ((2624, 2752), (3104, 3168)):
        assert X.recess((768, ya), (768, yb), (1, 0), 16, 32, 96, room=(760, (ya + yb) // 2), face=("RA", {}),
                        ctex="NB", ftex="NB") is not None, "a radiator"


# =====================================================================================================================
# every corridor of the three parts (detail33.corridor): (box, the side of its pipe run, lamps, ribs, runner)
# =====================================================================================================================
CORRIDORS = [
    # part 1: S to the coal yard, its lobby, the boiler house's lobby, the gantry's end to stand 1
    ((448, 3216, 576, 3552), "e", True, True, True),
    ((448, 3568, 576, 3696), None, False, True, True),          # the coal yard's lobby (YLOB)
    ((1952, 4352, 2064, 4480), None, False, True, True),        # the boiler house's lobby (BLOB)
    ((7056, 3264, 7424, 3392), "n", True, True, True),
    ((7296, 3456, 8192, 3584), "n", True, True, True),
    # part 2: box 2's corridors, the gallery's way down, the workshop's corridor and lobby, to the yard, the
    # mezzanine's corridor, the passage to stand 2
    ((720, 2368, 1024, 2496), "s", True, True, True),
    ((896, 2496, 1024, 3504), "w", True, True, True),
    ((3712, 3216, 3840, 3504), "e", True, True, True),
    ((2960, 3104, 3840, 3216), "n", True, True, True),
    ((2752, 3104, 2944, 3216), None, False, True, True),        # the workshop's lobby (WLOB)
    ((3856, 2816, 3968, 2944), None, False, True, True),
    ((4752, 2304, 4864, 2432), None, False, True, True),
    ((7312, 2816, 7616, 2944), "n", True, True, True),
    # part 3: the tower's passage north, the corridor beyond the duct, the corridor to stand 3
    ((4736, 1616, 4864, 1984), "e", True, True, True),
    ((7040, 1856, 7616, 1984), "s", True, True, True),
    ((7488, 2240, 8192, 2336), "s", True, True, True),
]


def corridors(S, X):
    for box, pipe, lamps, ribs, runner in CORRIDORS:
        D.corridor(S, X, box, pipe=pipe, lamps=lamps, ribs=ribs, runner=runner)


# =====================================================================================================================
# the coal yard
# =====================================================================================================================
YARD_LIFTS = [  # (box, top, kind): the strips along its walls' feet
    ((256, 3712, 448, 3720), 544, "block"), ((576, 3712, 896, 3720), 544, "block"),      # the gatehouse block (south)
    ((896, 3712, 1920, 3720), 512, "parapet"),                                           # the gallery's parapet
    ((1912, 3720, 1920, 4352), 640, "bh"), ((1912, 4480, 1920, 4992), 640, "bh"),        # the boiler house (east)
    ((256, 3720, 264, 4672), 576, "store"),                                              # the coal store (west)
    ((1912, 4504, 1920, 4552), 1000, "chimney"),     # the stack court's chimney, seen over the boiler house's roof
]
EAST_BAYS = [(3728, 3824, ("LV", {})), (3920, 4016, ("RD", {})), (4112, 4208, ("LV", {}))]
TRACKS = [(3776, 3840), (3904, 3968)]
TRACK_END = 1536
RAIL_GATE = (3744, 4000)                       # the rail gate's face on the west wall (y)
GALLERY_Y = (4816, 4912)
TRIPPER_X = (1040, 1168)
FLOODS = [((1912, 3872), (1664, 3776, 1856, 3968), 180), ((1912, 4240), (1664, 4160, 1856, 4320), 180),
          ((1120, 3720), (1024, 3744, 1216, 3904), 90), ((264, 4480), (448, 4400, 640, 4560), 0)]


def coal_feats(S, feats):
    # the heaps: their first tiers as they were, finer tiers of coal inside up to about their old tops
    tiers = {id(t): (hi, k) for hi, h in enumerate(S.HEAPS) for k, t in enumerate(h)}
    out = []
    for s, ch in feats:
        if id(s) in tiers:
            hi, k = tiers[id(s)]
            if k:
                continue
            out.append((s, ch))
            floors = [32, 46, 60, 74, 88, 102] if len(S.HEAPS[hi]) == 3 else [32, 45, 58, 70]
            for t, f in D.mound(S, 40 + hi, s, floors):
                out.append((t, dict(ch, floor=f)))
            continue
        out.append((s, ch))
    # inlays: the tracks from the rail gate, their buffer stops; hazard stripes before the gate and the mouth
    inl = [((256, a, TRACK_END, b), dict(d_floor=("RL", G))) for a, b in TRACKS]
    inl += [((TRACK_END - 64, a, TRACK_END, b), dict(d_floor=("BF", G))) for a, b in TRACKS]
    inl += [((1856, 4352, 1912, 4480), dict(d_floor=("HZ", G))), ((448, 3720, 576, 3752), dict(d_floor=("HZ", G)))]
    # the floodlights' ground
    lit = [(r, dict(light=236)) for _, r, _ in FLOODS]
    # the gallery's and the tripper house's ground (3D floors over it: detail33.Ctx.deck)
    deck = [((256, GALLERY_Y[0], 1920, GALLERY_Y[1]), dict(d_t3="gallery")),
            ((TRIPPER_X[0], 4800, TRIPPER_X[1], 4928), dict(d_t3="tripper"))]
    lifts = [lift(b, top, kind) for b, top, kind in YARD_LIFTS]
    return D.insert_crossings(lit + out + inl + deck + lifts)


def coal_after(S, X):
    # bays in the east wall between its windows, sky at the boiler house's 640
    D.bays(S, X, (1920, 3712), (1920, 4992), (1, 0), [(a - 3712, b - 3712) for a, b, _ in EAST_BAYS], top=640,
           faces=[f for _, _, f in EAST_BAYS])
    # (no bays in the south wall: the gallery's own window bays fill the 16 behind it, from 960 to 1856)
    # the conveyor gallery and the tripper house over the bunker (their undersides 304 and 288 over the coal at 48)
    X.deck("gallery", 352, 448, ("GA", {}), "GU", "CQ", "yards")
    X.deck("tripper", 336, 448, ("GT", {}), "GU", "CQ", "yards")
    # the skyline: a rim beyond the north wall (its floor 24 under the wall's top, a sky just over it, so that its
    # far walls are never seen from the yard) with three coal silos and a hopper tower rising out of it
    rim = (256, 4992, 1920, 5376)
    feats = [(D.ngon(x, 5184, 96, 16), dict(floor=f, ceil=1000, d_wall=("SI", {}), d_side=("SI", {}),
                                            d_floor=("KS", f))) for x, f in ((560, 760), (800, 720), (1040, 780))]
    feats.append(((1344, 5056, 1600, 5312), dict(floor=680, ceil=1000, d_wall=("HT", {}), d_side=("HT", {}),
                                                 d_floor=("KS", 680))))
    # (a sky lower than a silo's top cuts it off at that height, as GZDoom draws a step up no higher than the
    # ceiling before it: so the rim's sky is at 1000 from the wall to the silos' and the tower's middles, and 470
    # round that, where its walls are, so that no wall of the rim's stands higher than the yard sees)
    band = ((400, 4992, 1700, 5184), dict(ceil=1000))
    S.natural(rim, D.insert_crossings([band] + feats), floor=424, ceil=470, ctex="F_SKY1", light=200,
              wall="AJWALL", color=None, d_group="yards", d_wallfrom=(1000, 4960))
    S.m.line((256, 4992), (1920, 4992), blocking=True, blockmonsters=True)       # (nothing goes over: 24 high)
    # the rail gate: a face on the west wall (the bank lies against its foot)
    X.face_on((256, RAIL_GATE[0]), (256, RAIL_GATE[1]), (-1, 0), ("RG", {}), "yards")
    # floodlights high on the walls, over their patches of ground
    for (x, y), _, ang in FLOODS:
        X.sprite(x + (-6 if x > 1000 else 6 if x < 400 else 0), y + (6 if y < 3800 else 0), 0, z=320, angle=ang)


# =====================================================================================================================
# the boiler house
# =====================================================================================================================
TRUSS_X = (2112, 2464, 2816, 3168, 3520)
TRUSS_LO = 304


def boil_feats(S, feats):
    xs = (S.BOIL_BOX[0],) + TRUSS_X + (S.BOIL_BOX[2],)
    bands = [((a, S.BOIL_BOX[1], b, S.BOIL_BOX[3]), dict(d_band=k)) for k, (a, b) in enumerate(zip(xs, xs[1:]))]
    inl = [((2144, 4128, 3488, 4192), dict(d_floor=("CQ", G))), ((2144, 4112, 3488, 4128), dict(d_floor=("DR", G)))]
    ducts = [((b[0] + 72, b[3], b[0] + 152, S.BOIL_BOX[3]),             # (from the boiler's back, over its top)
              dict(ceil=304, d_upper=("FD", dict(z=384)), d_ceil="FU")) for b in S.BOILERS]
    return bands + feats + inl + ducts


BH_WINDOWS_S = (2592, 2672, 2960, 3040, 3312, 3440)
BH_WINDOWS_W = ((3776, 3840), (3968, 4032), (4160, 4224), (4608, 4672))


def boil_after(S, X):
    for x in BH_WINDOWS_S:
        assert X.recess((x, 3712), (x + 64, 3712), (0, -1), 8, 208, 352, room=(x + 32, 3720), light=224,
                        face=("WN", {}), ctex="WL", ftex="WL") is not None, ("a tall window", x)
    for a, b in BH_WINDOWS_W:
        assert X.recess((2048, a), (2048, b), (-1, 0), 8, 208, 352, room=(2056, (a + b) // 2), light=224,
                        face=("WN", {}), ctex="WL", ftex="WL") is not None, ("a tall window", a)
    for a, b, out, x in (((3584, 4096), (3584, 4224), (1, 0), 3576), ((3584, 3728), (3584, 3824), (1, 0), 3576),
                         ((2048, 4240), (2048, 4336), (-1, 0), 2056)):
        assert X.recess(a, b, out, 8, 64, 192, room=(x, (a[1] + b[1]) // 2), face=("GB", dict(z=192)),
                        ctex="NB", ftex="NB") is not None, ("a gauge board", a)
    for x in TRUSS_X:
        X.mids.append(((x, 3712), (x, 4992), "TX", {}, TRUSS_LO, 384, "boiler"))
        if 2200 < x < 3500:
            for y in (3904, 4672):
                X.sprite(x, y, 1, z=384 - 56)


# =====================================================================================================================
# the ash tunnel and its cache
# =====================================================================================================================
def ash_feats(S, feats):
    # (ribs as bands of the ceiling's flat only: the tunnel is 104 high, and nothing lower than 128 is lowered)
    ribs = [((x, 3840, x + 16, 3968), dict(d_ceil="BU")) for x in range(3600 + 96, 4352 - 32, 192)]
    chan = [((3600, 3888, 4352, 3920), dict(d_floor=("AC", G)))]
    return ribs + feats + chan                   # (the trays, later, keep their 80 over the ribs)


def ash_after(S, X):
    k = 0
    for x in range(3600 + 192 - 16, 4352 - 48, 256):
        side = k % 2
        y, out = (3840, (0, -1)) if side == 0 else (3968, (0, 1))
        X.recess((x, y), (x + 32, y), out, 8, 40, 72, room=(x + 16, y - 8 * out[1]), light=150,
                 wall=("LF", {}), face=("LN", dict(c=56)), ctex="LC", ftex="SP")
        k += 1
    # the cache's shelves
    for a, b, out in (((4384, 4032), (4512, 4032), (0, 1)), ((4448, 3776), (4576, 3776), (0, -1))):
        assert X.recess(a, b, out, 16, 32, 112, room=((a[0] + b[0]) // 2, a[1] - 8 * out[1]), face=("SV", {}),
                        wall=("NW", {}), ctex="NB", ftex="NB") is not None, "the cache's shelves"


# =====================================================================================================================
# the pump room
# =====================================================================================================================
def pump_feats(S, feats):
    import ajarmap
    x1, y1, x2, y2 = S.PUMP1
    F = S.CAT
    border = [((x1, y1, x2, y1 + 32), 0), ((x1, y2 - 32, x2, y2), 0), ((x1, y1 + 32, x1 + 32, y2 - 32), 0),
              ((x2 - 32, y1 + 32, x2, y2 - 32), 0)]
    border = [(r, dict(d_floor=("QB", F))) for r, _ in border]
    drains = [(ajarmap.octagon(p[0] - 16, p[1] - 16, p[2] + 16, p[3] + 16, 46), dict(d_floor=("DR", F)))
              for p in S.PUMPS1]
    top = F + 192
    pipes = [((x1, 4400, x2, 4432), "PX"), ((x1, 4656, x2, 4688), "PX"), ((4016, y1, 4048, y2), "PY"),
             ((4416, y1, 4448, y2), "PY")]                       # (between the pumps, never over them)
    pipes = [(r, dict(ceil=top - 16, d_upper=("PP", dict(kind="main", z=top)), d_ceil=c)) for r, c in pipes]
    return border + drains + feats + pipes


def pump_after(S, X):
    F = S.CAT
    for a, b, out in (((3968, 4992), (4096, 4992), (0, 1)), ((3968, 4352), (4096, 4352), (0, -1))):
        assert X.recess(a, b, out, 8, F + 64, F + 128, room=((a[0] + b[0]) // 2, a[1] - 8 * out[1]),
                        face=("GB", dict(z=F + 128)), ctex="NB", ftex="NB") is not None, "a pump room gauge"
    for x, y in ((3840, 4660), (4224, 4660), (3700, 4544), (4500, 4800)):
        X.sprite(x, y, 2, z=176 - 24)


# =====================================================================================================================
# the stack court
# =====================================================================================================================
RING_R, RING_TOP = 208, 1100
STACK_LIFTS = [((4864, 3584, 4872, 4864), 600, "bh"), ((4872, 3584, 6144, 3592), 512, "parapet"),
               ((4872, 4856, 5504, 4864), 560, "tower")]
FLUE = (320, 384)


def _flue_poly(S):
    C = S.CHIMNEY
    v6, v7 = C[6], C[7]
    return [(4864, 4600), v7, v6, (4864, 4664)]


def stack_feats(S, feats):
    ring = (D.ngon(5504, 4224, RING_R, 16), dict(floor=32, ceil=RING_TOP, d_side=("SF", {}), d_floor=("KS", 32)))
    lifts = [lift(b, top, kind) for b, top, kind in STACK_LIFTS]
    flue = (_flue_poly(S), dict(d_t3="flue"))
    return D.insert_crossings(feats + [ring] + lifts + [flue])


def stack_after(S, X):
    # nothing stands within 24 of the chimney's plinth ring (the one new solid)
    ring = D.ngon(5504, 4224, RING_R, 16)
    import ajartime
    for t in S.m.things:
        if not (S.STACK[0] < t["x"] < S.STACK[2] and S.STACK[1] < t["y"] < S.STACK[3]):
            continue
        r = ajartime.RADIUS.get(t["type"], 16)
        d = min(S._dist_seg((t["x"], t["y"]), a, b) for a, b in zip(ring, ring[1:] + ring[:1]))
        assert d >= r + 24, ("a thing by the chimney's plinth", t["type"], t["x"], t["y"], d)
    # the flue bridge: 3D floor 320 to 384, every floor under it 288 or more below
    X.deck("flue", FLUE[0], FLUE[1], ("FD", {}), "FU", "SP", "yards")
    # bays: the west wall south of the bank, the north wall west of the ledge
    D.bays(S, X, (4864, 3584), (4864, 4864), (-1, 0), [(32, 128), (160, 256)], top=600,
           faces=[("RD", {}), ("LV", {})])
    D.bays(S, X, (4864, 4864), (6144, 4864), (0, 1), [(32, 128), (160, 256)], top=560,
           faces=[("LV", {}), ("RD", {})])
    X.sprite(4870, 4100, 0, z=360, angle=0)
    X.sprite(5600, 3590, 0, z=360, angle=90)


def stack_check(S, X):
    """(after the 3D floors' sectors are known) every floor under the flue bridge 288 or more below it"""


# =====================================================================================================================
# the dress hooks: faces that need the look (the chimney's ladder and ash door)
# =====================================================================================================================
def stack_dress(S, L, X):
    from power33 import oriented
    C = S.CHIMNEY
    look = L.looks["yards"]
    for i, kind in ((8, "door"), (11, "ladder"), (12, "ladder")):
        a, b = C[i], C[(i + 1) % len(C)]
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        P0, P1 = oriented(a, b, (5504 - mid[0], 4224 - mid[1]))
        ln = math.hypot(P1[0] - P0[0], P1[1] - P0[1])
        name = L.wall("CK", look=look, kind=kind)
        L.faces.append(dict(P0=P0, P1=P1, part="mid", name=name, w=64, scale=round(64 / ln, 5), offx=0))


PLACES = {"S": s_feats, "coalyard": coal_feats, "boiler": boil_feats, "ash": ash_feats, "pump": pump_feats,
          "stack": stack_feats}
AFTER = [corridors, s_after, coal_after, boil_after, ash_after, pump_after, stack_after]
DRESS = [stack_dress]
