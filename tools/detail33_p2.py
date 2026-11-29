"""MAP33's detail, part 2 (the green way) and the common places (tools/detail33.py says how; part 1 and every
corridor: tools/detail33_p1.py; the art: tools/gfx_detail33_p2.py, slots ending in 2).

Box 2 and box 3: a lamp coffer in the ceiling, a dark terrazzo border.
The gallery: cross beams from its piers (144), a lamp coffer between each two, a border and a runner; lockers and
radiators in niches in its south wall.
The workshop: a north-light roof (bays of 128: a low roof at 232, its glazed face north, lit glass at 256; the lathes'
bay all glass), a lineshaft over the lathes (248) with a belt down to each lathe (middle textures on cut lines),
chequer plate round the lathes, white walkway lines; tool racks and lockers in niches; the armoury's shelves.
The yard in the middle: its walls drawn up (lift strips on the floor: the workshop's block west 512, the turbine
hall's side east 640, tall window bands; the ledges', the terrace's and the corner's by rims beyond their walls,
since their sectors are each one and tagged: map_station.py's LV); bays (roller doors, louvres) in the floor's west
wall and the ledges' outer walls; a pipe bridge across the floor (a 3D floor, 288 to 336); concrete pads round the
pumps, gutters at the ledges' feet, white-on-black stripes at the stairs' heads and feet; four floodlights over
brighter ground.
The mezzanine: cross beams, an edge girder over the drop, a row of lamp coffers, gauge boards and lamps in niches.
The turbine hall R: roof trusses (middle textures, 304 to 384) with hanging lamps, crane rails along the south wall
(over the bays' fronts) and on the gantry's north wall (320), the travelling crane parked at the east end (a girder
256 to 312, its crab 240 to 320 with the hook block), tall windows in the north wall over the gantry, chequer plate
round the casings, stripes round the pits, cable trench covers from the casings to the east wall.
"""
import sys

import ajarmap
import detail33 as D
from detail33 import lift, rect

G, RF = 0, -128


def _say(*a):
    print("detail33_p2:", *a, file=sys.stderr)


# =====================================================================================================================
# box 2 and box 3 (ajarthird.box: one sector each, no hook): split, their id kept
# =====================================================================================================================
def boxes_after(S, X):
    for box in (S.BOX2_BOX, S.BOX3_BOX):
        i = X.find_rect(box)
        x1, y1, x2, y2 = box
        cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
        cof = (cx - 64, cy - 48, cx + 64, cy + 48)
        light = min(255, S.m.sectors[i]["light"] + 32)

        def cell(c1, d1, c2, d2, box=box, cof=cof, light=light):
            x1, y1, x2, y2 = box
            ch = {}
            if c1 < x1 + 32 or c2 > x2 - 32 or d1 < y1 + 32 or d2 > y2 - 32:
                ch["d_floor"] = ("BD", G)
            if cof[0] <= c1 and c2 <= cof[2] and cof[1] <= d1 and d2 <= cof[3]:
                ch.update(light=light, d_ceil="LC")
            return ch
        X.split(i, (x1 + 32, x2 - 32, cof[0], cof[2]), (y1 + 32, y2 - 32, cof[1], cof[3]), cell)


# =====================================================================================================================
# the gallery
# =====================================================================================================================
GAL_PIERS = [896 + 192 * i for i in range(15)]          # its pieces at the south wall (64 wide, 128 high)


def gallery_feats(S, feats):
    x1, y1, x2, y2 = S.GALLERY
    bd = dict(d_floor=("BD", G))
    border = [((x1, y1, x2, y1 + 32), bd), ((x1, y2 - 32, x2, y2), bd), ((x1, y1 + 32, x1 + 32, y2 - 32), bd),
              ((x2 - 32, y1 + 32, x2, y2 - 32), bd)]
    runner = [((x1 + 128, 3600, x2 - 160, 3648), dict(d_floor=("RN", G)))]
    beams = [((x, 3552, x + 64, y2), dict(ceil=144, d_upper=("BM", dict(kind="plaster", z=160)), d_ceil="BU"))
             for x in GAL_PIERS]
    coffers = [((x + 96, 3584, x + 160, 3664), dict(light=216, d_ceil="LC")) for x in GAL_PIERS if x + 160 <= x2 - 32]
    return border + runner + list(feats) + beams + coffers


def gallery_after(S, X):
    for k, x in enumerate(GAL_PIERS[:-1]):             # (the last span: the doorway down to the workshop's corridor)
        a = x + 64
        if k % 2 == 0:
            n = X.recess((a + 16, 3520), (a + 112, 3520), (0, -1), 16, 32, 152, room=(a + 64, 3528),
                         face=("L2", {}), wall=("LF", {}), ctex="NB", ftex="NB")
        else:
            n = X.recess((a + 32, 3520), (a + 96, 3520), (0, -1), 16, 32, 96, room=(a + 64, 3528),
                         face=("RA", {}), ctex="NB", ftex="NB")
        if n is None:
            _say("no niche in the gallery's south wall at", a)


# =====================================================================================================================
# the workshop and the armoury
# =====================================================================================================================
LATHE_BAY = 2560                     # the bay of the lathes: all glass, the lineshaft through it
SHAFT_Y = (2616, 2632)
BELT_Y = (2592, 2656)                # the belts' lines (their middle under the shaft)
BELTS_X = (3104, 3488)               # over the lathes' headstocks


def work_feats(S, feats):
    x1, y1, x2, y2 = S.WORK_BOX
    out = [((l[0] - 32, l[1] - 32, l[2] + 32, l[3] + 32), dict(d_floor=("C2", G))) for l in S.LATHES]
    wl = dict(d_floor=("Y2", G))
    out += [((2720, 2392, 3808, 2400), wl), ((2720, 2848, 3808, 2856), wl), ((2896, 2400, 2904, 2848), wl),
            ((3616, 2400, 3624, 2848), wl)]
    glass = dict(light=224, d_ceil="Q2")
    for k in range((y2 - y1) // 128):
        s = y1 + 128 * k
        if s == LATHE_BAY:
            out.append(((x1, s, x2, s + 128), glass))
            continue
        out.append(((x1, s, x2, s + 8), dict(ceil=232, d_upper=("N2", {}), d_ceil="KB")))
        out.append(((x1, s + 8, x2, s + 56), dict(ceil=232, d_upper=("BM", dict(kind="rib", z=256)), d_ceil="KB")))
        out.append(((x1, s + 56, x2, s + 128), glass))
    out.append(((x1, SHAFT_Y[0], x2, SHAFT_Y[1]), dict(ceil=248, d_upper=("PP", dict(kind="main", z=256)),
                                                       d_ceil="PX")))
    out += [((bx, BELT_Y[0], bx + 16, BELT_Y[1]), dict(d_band=("belt", k))) for k, bx in enumerate(BELTS_X)]
    return out + list(feats)


def work_after(S, X):
    def rec(a, b, out, lo, hi, face, wall):
        room = ((a[0] + b[0]) // 2 - 8 * out[0], (a[1] + b[1]) // 2 - 8 * out[1])
        if X.recess(a, b, out, 16, lo, hi, room=room, face=face, wall=wall, ctex="NB", ftex="NB") is None:
            _say("no niche at", a, b)
    for x in (3008, 3264, 3520):                                       # tool racks: the north wall
        rec((x, 3072), (x + 128, 3072), (0, 1), 48, 176, ("K2", {}), ("NW", {}))
    for y in (2576, 2896):                                             # the west wall
        rec((2688, y), (2688, y + 128), (-1, 0), 48, 176, ("K2", {}), ("NW", {}))
    rec((2736, 2176), (2864, 2176), (0, -1), 48, 176, ("K2", {}), ("NW", {}))       # the south wall
    for y in (2192, 2320, 2688):                                       # lockers: the east wall
        rec((3840, y), (3840, y + 96), (1, 0), 32, 176, ("L2", {}), ("LF", {}))
    for x in (3616, 3728):                                             # and the south wall's east end
        rec((x, 2176), (x + 96, 2176), (0, -1), 32, 176, ("L2", {}), ("LF", {}))
    for a, b, out in (((2400, 2496), (2528, 2496), (0, 1)), ((2544, 2496), (2672, 2496), (0, 1)),
                      ((2400, 2240), (2528, 2240), (0, -1)), ((2544, 2240), (2672, 2240), (0, -1))):
        rec(a, b, out, 32, 112, ("SV", {}), ("NW", {}))                # the armoury's shelves
    for bx in BELTS_X:
        X.mids.append(((bx, BELT_Y[0]), (bx, BELT_Y[1]), "E2", {}, 72, 256, "machine"))


# =====================================================================================================================
# the yard in the middle
# =====================================================================================================================
YB = (2952, 3016)                    # the pipe bridge's y (from the floor's west wall to its east wall)
YBRIDGE = (288, 336)
# floodlights: (the sprite's place, the brighter ground on the floor, its angle)
YFLOODS = [((3974, 2700), (3990, 2630, 4190, 2800), 0), ((4730, 2800), (4470, 2700, 4700, 2900), 180),
           ((4200, 3578), (4200, 3240, 4400, 3430), 270), ((4180, 2118), (4130, 2262, 4330, 2420), 90)]
FLOOR_TOP_W, FLOOR_TOP_E = 512, 640  # the floor's walls drawn up: the workshop's block, the turbine hall's side
L1_TOP, L3_TOP = 576, 544            # the north ledge's wall (the pump room's block), the south ledge's
BAYS_X = [(4032, 4128), (4256, 4352), (4480, 4576)]


def yard_feats(S, feats):
    FL = S.FLOOR2
    X1, X2, Y1, Y2 = S.YX1, S.YX2, S.YY1, S.YY2
    lit = [(r, dict(light=236)) for _, r, _ in YFLOODS]
    pads = [(ajarmap.octagon(p[0] - 24, p[1] - 24, p[2] + 24, p[3] + 24, 52), dict(d_floor=("D2", FL)))
            for p in S.PUMPS3]
    gut = [((X1, Y1, X2, Y1 + 16), dict(d_floor=("DR", FL))), ((X1, Y2 - 16, X2, Y2), dict(d_floor=("DR", FL)))]
    hz = [((S.W_STAIRS[2], S.W_STAIRS[1], S.W_STAIRS[2] + 32, S.W_STAIRS[3]), dict(d_floor=("HZ", FL))),
          ((S.E_STAIRS[0] - 32, S.E_STAIRS[1], S.E_STAIRS[0], S.E_STAIRS[3]), dict(d_floor=("HZ", FL)))]
    bridge = [((X1, YB[0], X2, YB[1]), dict(d_t3="ypipes"))]
    lifts = [lift((X1, a, X1 + 8, b), FLOOR_TOP_W, "block") for a, b in ((Y1, S.SHED_NOTCH[1]),
                                                                         (S.SHED_NOTCH[3], S.W_STAIRS[1]),
                                                                         (S.W_STAIRS[3], Y2))]
    lifts += [((X2 - 8, a, X2, b), dict(ceil=FLOOR_TOP_E, d_wall=("R2", dict(F=FL, part=2, top=FLOOR_TOP_E))))
              for a, b in ((Y1, S.E_STAIRS[1]), (S.E_STAIRS[3], S.TERRACE[1]))]
    return D.insert_crossings(lit + pads + gut + hz + bridge + lifts + list(feats))


def _bays(S, X, a, b, out, spans, *, top, wall, faces, plinth=40, depth=24, id=None):
    """detail33.bays with the bay's walls given (the yard's wall drawn up to `top`) and its id (the place's own,
    so that each level's sectors stay as they were: map_station.py's LV)."""
    (ax, ay), (bx, by) = a, b
    ux, uy = (1 if bx > ax else -1 if bx < ax else 0), (1 if by > ay else -1 if by < ay else 0)
    made = []
    for k, (t1, t2) in enumerate(spans):
        p = (ax + ux * t1, ay + uy * t1)
        q = (ax + ux * t2, ay + uy * t2)
        room = ((p[0] + q[0]) / 2 - out[0] * 4, (p[1] + q[1]) / 2 - out[1] * 4)
        rs = S.m.sectors[X.at(*room)]
        fl = {S.m.sectors[X.at(ax + ux * (t1 + (t2 - t1) * j / 8) - out[0] * 2,
                                ay + uy * (t1 + (t2 - t1) * j / 8) - out[1] * 2)]["floor"] for j in range(9)}
        f = max(fl) + plinth
        face = (faces[k][0], dict(faces[k][1], top=top, F=f - plinth))
        s = X.recess(p, q, out, depth, f, top, room=room, sky=True, side=("SF", {}), face=face, wall=wall,
                     group="yards", niche=False, id=id)
        if s is None:
            _say("no bay at", p, q)
        made.append(s)
        assert rs["ctex"] == "F_SKY1"
    return made


def _rim(S, X, box, face, top, spec, room):
    """A rim beyond a yard's wall (its floor 24 under the yard's sky, its own sky at `top`): the wall seen drawn
    up to `top` without a new sector on the yard's side. Its floor is 400 and more over every floor beside it (and
    MAP33 has no jump), so its mouth only blocks monsters: a line that blocks players would narrow the walk's grid
    (map_station.walk_lengths keeps 12 off such a line) and change --walk. It is the place's own (YPLACE: where it
    meets a bay, no way out of the place)."""
    if not X.free(box, face, 0):
        _say("no rim at", box)
        return None
    x1, y1, x2, y2 = box
    s = S.m.sector(rect(*box), floor=S.SKY - 24, ceil=top, ctex="F_SKY1", light=200, wall="AJWALL", color=None,
                   id=S.YPLACE, d_group="yards", d_wall=spec, d_wallfrom=room)
    mouth = {"n": ((x1, y2), (x2, y2)), "s": ((x1, y1), (x2, y1)), "e": ((x2, y1), (x2, y2)),
             "w": ((x1, y1), (x1, y2))}[face]
    S.m.line(*mouth, blockmonsters=True)
    X.niches += 1
    return s


def yard_after(S, X):
    YP = S.YPLACE
    X1, X2 = S.YX1, S.YX2
    lv1 = dict(F=G, part=1)
    lv3 = dict(F=S.SOUTH3, part=3)
    # bays: the floor's west wall (between the shed, the stairs and the bank), the ledges' outer walls
    _bays(S, X, (X1, S.YY1), (X1, S.YY2), (-1, 0), [(32, 128), (424, 520)], top=FLOOR_TOP_W,
          wall=("YL", dict(F=S.FLOOR2, part=2, top=FLOOR_TOP_W, kind="block")),
          faces=[("RD", dict(part=2)), ("LV", dict(part=2))], id=YP)
    _bays(S, X, (X1, 3584), (X2, 3584), (0, 1), [(a - X1, b - X1) for a, b in BAYS_X], top=L1_TOP,
          wall=("YL", dict(lv1, top=L1_TOP, kind="bh")),
          faces=[("LV", dict(part=1)), ("RD", dict(part=1)), ("LV", dict(part=1))], id=YP)
    _bays(S, X, (X1, 2112), (X2, 2112), (0, -1), [(a - X1, b - X1) for a, b in BAYS_X], top=L3_TOP,
          wall=("YL", dict(lv3, top=L3_TOP, kind="block")),
          faces=[("RD", dict(part=3)), ("LV", dict(part=3)), ("RD", dict(part=3))], id=YP)
    # rims: between the bays, the ledges' west ends, the terrace's and the corner's walls
    xs = [X1] + [v for ab in BAYS_X for v in ab] + [X2]
    for a, b in zip(xs[::2], xs[1::2]):
        _rim(S, X, (a, 3584, b, 3600), "s", L1_TOP, ("YL", dict(lv1, top=L1_TOP, kind="bh")), ((a + b) // 2, 3576))
        _rim(S, X, (a, 2096, min(b, X2 - 8), 2112), "n", L3_TOP, ("YL", dict(lv3, top=L3_TOP, kind="block")),
             ((a + b) // 2, 2120))
    _rim(S, X, (X1 - 16, 3456, X1, 3584), "e", FLOOR_TOP_W, ("YL", dict(lv1, top=FLOOR_TOP_W, kind="block")),
         (X1 + 8, 3520))
    _rim(S, X, (X1 - 16, 2112, X1, 2240), "e", FLOOR_TOP_W, ("YL", dict(lv3, top=FLOOR_TOP_W, kind="block")),
         (X1 + 8, 2176))
    hall1 = ("R2", dict(lv1, top=FLOOR_TOP_E))
    hall3 = ("R2", dict(lv3, top=FLOOR_TOP_E))
    _rim(S, X, (4736, 3568, 4904, 3576), "s", 512, ("YL", dict(lv1, top=512, kind="parapet")), (4800, 3560))
    _rim(S, X, (5040, 3152, 5048, 3256), "w", FLOOR_TOP_E, hall1, (5032, 3200))         # (clear of the shutter,
    _rim(S, X, (5040, 3464, 5048, 3568), "w", FLOOR_TOP_E, hall1, (5032, 3500))         # the GANTRY plate)
    _rim(S, X, (4744, 3144, 5040, 3152), "n", FLOOR_TOP_E, hall1, (4900, 3160))
    _rim(S, X, (4864, 2000, 4872, 2240), "w", FLOOR_TOP_E, hall3, (4856, 2120))
    _rim(S, X, (4744, 2240, 4864, 2248), "s", FLOOR_TOP_E, hall3, (4800, 2232))
    # the stairs' heads: their top steps striped
    for x, y in ((S.W_STAIRS[0] + 16, (S.W_STAIRS[1] + S.W_STAIRS[3]) // 2),
                 (S.E_STAIRS[2] - 16, (S.E_STAIRS[1] + S.E_STAIRS[3]) // 2)):
        s = S.m.sectors[S.sec_at(x, y)]
        s["d_floor"] = ("HZ", s["floor"])
    # the pipe bridge
    X.deck("ypipes", YBRIDGE[0], YBRIDGE[1], ("P2", {}), "GU", "FU", "yards")
    # the floodlights, 320 up
    for (x, y), _, ang in YFLOODS:
        X.sprite(x, y, 0, z=320 - S.m.sectors[S.sec_at(x, y)]["floor"], angle=ang)


# =====================================================================================================================
# the mezzanine (one sector, no hook): split
# =====================================================================================================================
def mezz_after(S, X):
    i = X.find_rect(S.MEZZ)
    x1, y1, x2, y2 = S.MEZZ
    beams = [(y, y + 16) for y in range(y1 + 112, y2 - 64, 128)]
    gaps = list(zip([y1] + [b for _, b in beams], [a for a, _ in beams] + [y2]))
    cof = [((a + b) // 2 - 24, (a + b) // 2 + 24) for a, b in gaps]
    cx = ((x1 + x2) // 2 - 32, (x1 + x2) // 2 + 32)
    edge = x2 - 16
    beam = dict(d_upper=("BM", dict(kind="rib", z=384)), d_ceil="BU")

    def cell(c1, d1, c2, d2):
        if c1 >= edge:
            return dict(beam, ceil=336)
        if any(a <= d1 and d2 <= b for a, b in beams):
            return dict(beam, ceil=352)
        if cx[0] <= c1 and c2 <= cx[1] and any(a <= d1 and d2 <= b for a, b in cof):
            return dict(light=208, d_ceil="LC")
        return {}
    X.split(i, (edge,) + cx, [v for ab in beams + cof for v in ab], cell)
    # gauge boards and lamps in the west wall, a gauge board in the south wall
    for y in (2464, 2720, 2976):
        if X.recess((x1, y), (x1, y + 128), (-1, 0), 8, 64, 192, room=(x1 + 8, y + 64), face=("GB", dict(z=192)),
                    ctex="NB", ftex="NB") is None:
            _say("no gauge board in the mezzanine at", y)
    for y in (2640, 2896):
        X.recess((x1, y), (x1, y + 32), (-1, 0), 8, 64, 96, room=(x1 + 8, y + 16), light=200, wall=("LF", {}),
                 face=("LN", dict(c=80)), ctex="LC", ftex="SP")
    if X.recess((4896, y1), (5024, y1), (0, -1), 8, 64, 192, room=(4960, y1 + 8), face=("GB", dict(z=192)),
                ctex="NB", ftex="NB") is None:
        _say("no gauge board in the mezzanine's south wall")


# =====================================================================================================================
# the turbine hall R and the gantry over it
# =====================================================================================================================
TRUSS_R = (5216, 5536, 5856, 6176, 6496, 6816)      # (no line along a pit's railing, none through a bay)
TRUSS_LO = 304
RAIL_Z = 320
RAIL_S = (2048, 2176)                # the south rail's beam: from the wall over the bays' fronts
RAIL_N = 3360                        # the north rail's: on the gantry's north wall
GIRDER = (6864, 6928)                # the crane, parked at the east end: its girder from rail to rail
CRAB = (6848, 2688, 6944, 2784)      # its crab


def r_feats(S, feats):
    x1, y1, x2, y2 = S.R_BOX
    xs = (x1,) + TRUSS_R + (x2,)
    bands = [((a, y1, b, y2), dict(d_band=("r", k))) for k, (a, b) in enumerate(zip(xs, xs[1:])) if k]
    rings = [((c[0] - 32, c[1] - 32, c[2] + 32, c[3] + 32), dict(d_floor=("C2", RF))) for c in S.CASINGS]
    stripes = [((p[0] - 16, p[1] - 16, p[2] + 16, p[3] + 16), dict(d_floor=("HZ", RF)))
               for p in [S.SPIDER_PIT] + list(S.CONDENSERS)]
    tr = dict(d_floor=("V2", RF))
    c0, c1 = S.CASINGS
    trench = [((c1[2], 2688, x2, 2720), tr), ((5600, c0[3], 5632, 2832), tr), ((5600, 2832, x2, 2856), tr)]
    rail = [((x1, RAIL_S[0], x2, RAIL_S[1]), dict(ceil=RAIL_Z, d_upper=("J2", dict(z=384)), d_ceil="GU"))]
    crane = [((GIRDER[0], RAIL_S[1], GIRDER[1], y2), dict(d_t3="rgirder")), (CRAB, dict(d_t3="rcrab"))]
    bays_back = [(b, dict(ceil=384, d_upper=None, d_ceil=None)) for b in S.BAYS if b[1] == y1]
    return bands + rings + stripes + trench + rail + crane + list(feats) + bays_back


def r_after(S, X):
    gx1, gy1, gx2, gy2 = S.GANTRY_BOX
    i = X.find_rect(S.GANTRY_BOX)

    def cell(c1, d1, c2, d2):
        ch = {}
        k = sum(1 for t in TRUSS_R if t <= c1)
        if k:
            ch["d_band"] = ("r", k)
        if d1 >= RAIL_N and gx1 + 16 <= c1 and c2 <= gx2 - 16:
            ch.update(ceil=RAIL_Z, d_upper=("J2", dict(z=384)), d_ceil="GU")
        elif d2 <= RAIL_N and GIRDER[0] <= c1 and c2 <= GIRDER[1]:
            ch["d_t3"] = "rgirder"
        return ch
    X.split(i, TRUSS_R + (gx1 + 16, gx2 - 16) + GIRDER, (RAIL_N,), cell)
    # tall windows high in the north wall, under the rail's beam
    for x in range(gx1 + 64, gx2 - 64, 256):
        if X.recess((x, gy2), (x + 64, gy2), (0, 1), 8, 144, 304, room=(x + 32, gy2 - 8), light=224,
                    face=("WN", {}), ctex="WL", ftex="WL") is None:
            _say("no window in R's north wall at", x)
    # the roof trusses from rail to rail, a lamp hanging from each over the floor's two aisles
    for x in TRUSS_R:
        X.mids.append(((x, RAIL_S[1]), (x, RAIL_N), "TX", {}, TRUSS_LO, 384, "machine"))
        for y in (2400, 3008):
            X.sprite(x, y, 1, z=TRUSS_LO - 40 - S.m.sectors[S.sec_at(x, y)]["floor"])
    # the crane: its girder and its crab
    X.deck("rgirder", 256, 312, ("G2", {}), "GU", "FU", "machine")
    X.deck("rcrab", 240, 320, ("H2", {}), "FU", "FU", "machine")


PLACES = {"gallery": gallery_feats, "workshop": work_feats, "yardfloor": yard_feats, "R": r_feats}
AFTER = [boxes_after, gallery_after, work_after, yard_after, mezz_after, r_after]
DRESS = []
