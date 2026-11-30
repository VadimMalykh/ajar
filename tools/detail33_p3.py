"""MAP33's detail, part 3 (the red way) and the last hall (tools/detail33.py says how; part 1 and every corridor:
tools/detail33_p1.py; the art of what is here: tools/gfx_detail33_p3.py, its slots ending in 3).

The cable tunnel (box 3's way and the tunnel east): bands across the ceiling between the trays, a drain channel down
its middle, bulkhead lamps in niches under the trays, joint boxes in niches; the walls' cable brackets are the look's.
The switchyard: three sets of catenary wires (mid textures on cut lines, 300 to 400 over the ground, sagging between
the portals) from the gantry north over the transformer columns to the north wall; two steel portals across the yard
over the first and third rows (3D floors, 408 to 440) on lattice legs painted on the walls; bushings (sprites) on
the transformers; oily gravel beds round the plinths and cable trench covers from the transformers to the tunnel's
mouth and the relay room's way; bays in the walls; lift strips that step the roofline; beyond the south wall a rim
with two lattice pylons and their lines going off (one mid texture); floodlights over brighter ground.
The relay room: raised-floor tiles with two tiles lifted, relay racks in niches, a cable duct overhead (176) from
the west wall to the cabinets and conduits dropping into them, lamp coffers, a desk lamp in a niche.
The cooling pond: the tower's shell over its east wall (strips stepping up to 1100), a pump house on the west wall,
the other walls stepped 480 to 576, discharge pipe mouths (niches) high over the banks with a stain under each,
planks along the dry path, stripes at the outfall, a gauge post and reeds (sprites).
The cooling tower: its shell drawn up to 1100 all round (strips about 7 wide along its wall, on the ledge and where
there is none), ribbed, with a rim and a ladder; the pillars end under a ring beam (a lowered ceiling at 352: a 3D
floor would leave them cut flat at the sky over it); a ring of spray pipes over the basin (a 3D floor, 304 to 320);
drain gratings round the basin. (Over the outfall and the exit's shutter the shell keeps its notch: their lines
stay whole.)
The duct along R: a cable tray opposite the glass (104 clear), lamps in niches under it, joint boxes.
The switchgear hall L: roof trusses (mid textures, 320 to 384) with hanging lamps, most of them dead; busbar runs
along the north and south walls (lowered to 320); tall dirty windows high in the west and east walls (208 to 352);
on each stand a beam through its pillar (176) and a lamp coffer. Nothing on the hall's floor, its pedestals, bays,
cabinets, steps or railings; nothing lower than 300 over the ground.
"""
import math
from fractions import Fraction as Fr

import detail33 as D
from detail33 import lift

G = 0
FLOOD, LIVE = 0, 1                                  # sprites (AJ3D frames): A a floodlight, B a lit hanging lamp,
DEAD, GAUGE, REEDS, BUSHING = 22, 23, 24, 25        # W a dead one, X a gauge post, Y reeds, Z an insulator stack
MOUTHS = []                                         # the pond's pipe mouths (a, b, out, sill): their stains (dress)


def inlay(box, slot, floor):
    return (box, dict(d_floor=(slot, floor)))


def _yd_at(P0, P1):
    """The column of the yard's wall (YD, 256) at P0 of a face P0 -> P1, as the wall beside it is laid."""
    d = (P1[0] - P0[0], P1[1] - P0[1])
    ln = math.hypot(*d)
    return round((P0[0] * d[0] + P0[1] * d[1]) / ln) % 256


# =====================================================================================================================
# the cable tunnel
# =====================================================================================================================
def tunnel0_feats(S, feats):
    bands = [((152, y, 232, y + 16), dict(d_ceil="T3")) for y in (2048, 2176)]
    chan = [inlay((184, 2040, 200, 2272), "A3", G), inlay((200, 2040, 256, 2056), "E3", G)]
    return bands + feats + chan


def tunnel1_feats(S, feats):
    bands = [((x, 2008, x + 16, 2088), dict(d_ceil="T3")) for x in range(320, 1240, 128)]
    chan = [inlay((256, 2040, 1264, 2056), "E3", G)]
    return bands + feats + chan


def tunnel_after(S, X):
    lamp = dict(light=150, wall=("LF", {}), face=("LN", dict(c=52)), ctex="LC", ftex="SP")
    # tunnel 0: under its trays, west and east walls (the east one south of the corner)
    for a, b, out in (((128, 2144), (128, 2176), (-1, 0)), ((256, 2224), (256, 2256), (1, 0))):
        X.recess(a, b, out, 8, 40, 64, room=(a[0] - 4 * out[0], (a[1] + b[1]) // 2), **lamp)
    # tunnel 1: alternating sides every 192
    for k, x in enumerate(range(368, 1200, 192)):
        y, out = (1984, (0, -1)) if k % 2 == 0 else (2112, (0, 1))
        X.recess((x, y), (x + 32, y), out, 8, 40, 64, room=(x + 16, y - 4 * out[1]), **lamp)
    # joint boxes: a grey box, cables in at its top and bottom
    box = dict(face=("J3", dict(z=68)), wall=("NW", {}), ctex="SP", ftex="SP")
    for a, b, out in (((128, 2032), (128, 2080), (-1, 0)), ((640, 1984), (688, 1984), (0, -1)),
                      ((832, 2112), (880, 2112), (0, 1)), ((1040, 1984), (1088, 1984), (0, -1))):
        mid = ((a[0] + b[0]) // 2 - 4 * out[0], (a[1] + b[1]) // 2 - 4 * out[1])
        X.recess(a, b, out, 12, 32, 68, room=mid, **box)


# =====================================================================================================================
# the switchyard
# =====================================================================================================================
SW_WIRES = (1600, 1984, 2368)              # the three sets of wires (along y), over the transformer columns
PORTALS = ((1136, 1168), (1920, 1952))     # the portals' beams (along x), wall to wall
PORTAL_Z = (408, 440)
# (clear of the danger plates, the hut's opening, PINK and the way to the relay room)
SW_LIFTS = [((1280, 2104, 1680, 2112), 512, "block"), ((1680, 2104, 2240, 2112), 560, "block"),
            ((2240, 2104, 2680, 2112), 496, "parapet"), ((2760, 2104, 2808, 2112), 496, "parapet"),
            ((2808, 1032, 2816, 1208), 576, "block"), ((2808, 1288, 2816, 1400), 576, "block"),
            ((2808, 1480, 2816, 1976), 544, "block")]
TRENCH = [(1280, 2032, 1532, 2064), (1500, 1696, 1532, 2032), (1500, 1696, 2616, 1728), (2584, 1728, 2616, 2032),
          (2584, 2032, 2816, 2064)]
FLOODS = [((1440, 2100), (1344, 1780, 1536, 1980), 270), ((2804, 1340), (2560, 1250, 2752, 1430), 180),
          ((1290, 1036), (1300, 1000, 1480, 1110), 0)]
RIM = (1280, 448, 2816, 896)
PYLON_Y = 640


def sw_feats(S, feats):
    xs = (S.SW[0],) + SW_WIRES + (S.SW[2],)
    bands = [((a, S.SW[1], b, S.SW[3]), dict(d_band=("sw", k))) for k, (a, b) in enumerate(zip(xs, xs[1:]))]
    beds = [inlay((t[0] - 64, t[1] - 64, t[2] + 64, t[3] + 64), "O3", G) for t in S.TRANS]
    trench = [inlay(r, "I3", G) for r in TRENCH]
    for x in SW_WIRES:                      # from each transformer to the trench
        trench += [inlay((x - 16, 1296, x + 16, 1424), "I3", G), inlay((x - 16, 1648, x + 16, 1696), "I3", G)]
        if x != SW_WIRES[0]:
            trench.append(inlay((x - 16, 1728, x + 16, 1776), "I3", G))
    lit = [(r, dict(light=232)) for _, r, _ in FLOODS]
    portals = [((S.SW[0], a, S.SW[2], b), dict(d_t3=f"portal{k}")) for k, (a, b) in enumerate(PORTALS)]
    lifts = [lift(b, top, kind) for b, top, kind in SW_LIFTS]
    return D.insert_crossings(bands + beds + lit + feats + trench + portals + lifts)


def _lift_at(x, y):
    for (x1, y1, x2, y2), top, kind in SW_LIFTS:
        if x1 <= x <= x2 and y1 <= y <= y2:
            return top, kind
    return 448, "block"


def sw_after(S, X):
    yd = dict(F=0, part=3)
    # the wires: sagging between the portals (supports at y = 384 mod 768, the low point over the middle row),
    # straight from the portals to the gantry and to the north wall
    for x in SW_WIRES:
        X.mids.append(((x, 1152), (x, 1920), "X3", {}, 300, S.SKY, "yards"))
        X.mids.append(((x, S.SW[1]), (x, 1152), "Z3", {}, 300, S.SKY, "yards"))
        X.mids.append(((x, 1920), (x, 2104), "Z3", {}, 300, S.SKY, "yards"))
    # the portals: steel beams (3D floors), their legs painted on the walls they meet
    for k, (a, b) in enumerate(PORTALS):
        X.deck(f"portal{k}", PORTAL_Z[0], PORTAL_Z[1], ("G3", {}), "G3", "G3", "yards")
        for wx, out in ((S.SW[0], (-1, 0)), (S.SW[2], (1, 0))):
            top, kind = _lift_at(wx - 4 * out[0], (a + b) / 2)
            p, q = (wx, a), (wx, b)
            from power33 import oriented
            X.face_on(p, q, out, ("L3", dict(yd, top=top, kind=kind, at=_yd_at(*oriented(p, q, out)))), "yards")
    # bushings on the transformers' tops (three at the end towards the wires' low point)
    for t in S.TRANS:
        y = t[3] - 40 if (t[1] + t[3]) / 2 < 1536 else t[1] + 40
        for x in (t[0] + 32, (t[0] + t[2]) // 2, t[2] - 32):
            X.sprite(x, y, BUSHING)
    # bays: the north wall (between the bank's pieces and the plate), the east (between the hut, the plate, PINK
    # and the bank), the west (south of the bank, north of it)
    D.bays(S, X, (1280, 2112), (2816, 2112), (0, 1), [(64, 160), (176, 256), (624, 688), (720, 808), (1296, 1392)],
           faces=[("LV", yd), ("RD", yd), ("LV", yd), ("RD", yd), ("LV", yd)])
    D.bays(S, X, (2816, 896), (2816, 2112), (1, 0), [(400, 496), (592, 688)], faces=[("RD", yd), ("LV", yd)])
    D.bays(S, X, (1280, 896), (1280, 2112), (-1, 0), [(32, 128), (144, 208), (888, 944)],
           faces=[("RD", yd), ("LV", yd), ("LV", yd)])
    # floodlights high on the walls over their brighter ground
    for (x, y), _, ang in FLOODS:
        X.sprite(x, y, FLOOD, z=360, angle=ang)
    # the skyline: a rim beyond the south wall (its floor 24 under the wall's top, a sky just over it), a band of
    # sky at 1000 from the wall to the pylons' line, the line of two pylons and their wires: the side of a strip 8
    # wide raised to 990, painted on the sky's colour (a mid texture there was not drawn: GZDoom leaves out a masked
    # mid texture seen over a lower sky, as this is from the yard; and a lower texture's holes are drawn black)
    assert X.free(RIM, "n", 8), "the rim beyond the switchyard's south wall"
    band = ((1344, PYLON_Y, 2752, 896), dict(ceil=1000, light=255))  # (the strip across it whole: no pockets;
    # lit full, so that the strip's side on the sky's colour is the sky's own)
    line = ((1344, PYLON_Y, 2752, PYLON_Y + 8), dict(floor=990, d_side=("P3", {})))
    S.natural(RIM, [band, line], floor=424, ceil=470, ctex="F_SKY1", light=200, wall="AJWALL", color=None,
              d_group="yards", d_wallfrom=(2000, 1040))
    S.m.line((S.SW[0], S.SW[1]), (S.SW[2], S.SW[1]), blocking=True, blockmonsters=True)     # (264 over the gantry)


# =====================================================================================================================
# the relay room
# =====================================================================================================================
RELAY_DUCT = [(2944, 1936, 3216, 1968), (3184, 1840, 3216, 1936)]


def relay_feats(S, feats):
    floor = [inlay(S.RELAY, "F3", G), inlay((3136, 1984, 3200, 2048), "U3", G), inlay((3392, 1920, 3456, 1984), "U3", G)]
    coffers = [(c, dict(light=200, d_ceil="LC")) for c in ((3008, 2032, 3072, 2096), (3264, 2032, 3328, 2096),
                                                            (3456, 1888, 3520, 1952))]
    glow = [((3504, 2096, 3584, 2160), dict(light=208))]
    duct = [(r, dict(ceil=176, d_upper=("D3", dict(z=192)), d_ceil="D3")) for r in RELAY_DUCT]
    return floor + glow + feats + coffers + duct


def relay_after(S, X):
    rack = dict(face=("K3", {}), wall=("NW", {}), ctex="NB", ftex="NB")
    for a, b, out in (((2960, 1792), (3056, 1792), (0, -1)), ((3344, 1792), (3408, 1792), (0, -1)),
                      ((2944, 1928), (2944, 1976), (-1, 0)), ((3584, 1800), (3584, 1848), (1, 0))):
        X.recess(a, b, out, 16, 32, 176, room=((a[0] + b[0]) // 2 - 4 * out[0], (a[1] + b[1]) // 2 - 4 * out[1]),
                 gap=4, **rack)                          # (PINK's way and a room behind the west wall: 4 apart)
    # the desk lamp: a niche in the north wall by the east corner, lit (48 high: no body stands in it)
    X.recess((3536, 2160), (3576, 2160), (0, 1), 8, 32, 80, room=(3556, 2156), light=240, face=("Q3", {}),
             wall=("NW", {}), ctex="NB", ftex="NB", gap=4)  # (the workshop 16 behind the wall)
    # the conduits dropping from the duct into the cabinets, on the wall behind them
    X.face_on((3072, 1792), (3328, 1792), (0, -1), ("C3", {}), "cable")


# =====================================================================================================================
# the cooling pond
# =====================================================================================================================
TOWER_SHELL = [(400, 520, 780), (520, 640, 960), (640, 800, 1060), (800, 960, 1100), (1088, 1248, 1100),
               (1248, 1408, 1060), (1408, 1528, 960), (1528, 1648, 780)]
PUMP_HOUSE = (976, 1232, 640)


def pond_feats(S, feats):
    PG = S.PG
    yd = dict(F=PG, part=3, damp=1)
    lifts = [((4408, a, 4416, b), dict(ceil=t, d_wall=("S3", dict(yd, top=t)))) for a, b, t in TOWER_SHELL]
    lifts += [lift((4408, 328, 4416, 400), 560, "block"), lift((4408, 1648, 4416, 1720), 560, "block")]
    lifts += [lift((3048, 1720, 3424, 1728), 512, "block"), lift((3552, 1720, 3664, 1728), 512, "block"),
              lift((3664, 1720, 4416, 1728), 480, "parapet")]
    a, b, top = PUMP_HOUSE
    lifts += [((3040, a, 3048, b), dict(ceil=top, d_wall=("H3", dict(yd, top=top)))),
              lift((3040, 328, 3048, a), 528, "parapet"), lift((3040, b, 3048, 1728), 496, "parapet")]
    lifts += [lift((3040, 320, 3600, 328), 576, "block"), lift((3600, 320, 4416, 328), 496, "parapet")]
    planks = [inlay(r, "P3", PG) for r in ((3472, 1520, 3504, 1720), (3296, 1520, 3504, 1552), (3296, 760, 3328, 1552))]
    stripes = [inlay((4352, 960, 4416, 1088), "HZ", PG)]
    return D.insert_crossings(feats + planks + stripes + lifts)


def pond_after(S, X):
    PG = S.PG
    # discharge pipes' mouths high over the banks (west, north, south walls)
    for a, b, out, z in (((3040, 784), (3040, 880), (-1, 0), PG + 200), ((4032, 1728), (4128, 1728), (0, 1), PG + 200),
                         ((3712, 320), (3808, 320), (0, -1), PG + 248)):
        room = ((a[0] + b[0]) // 2 - 4 * out[0], (a[1] + b[1]) // 2 - 4 * out[1])
        if X.recess(a, b, out, 16, z, z + 96, room=room, face=("M3", dict(kind="mouth")),
                    wall=("M3", dict(kind="inside")), ctex="M3", ftex="M3") is not None:
            MOUTHS.append((a, b, out, z))
    # a gauge post in the water, reeds at its edge
    X.sprite(3452, 1120, GAUGE)
    for x, y in ((3420, 1290), (3350, 900), (4050, 1420)):
        X.sprite(x, y, REEDS)


# =====================================================================================================================
# the cooling tower
# =====================================================================================================================
def _in(o, i, k=Fr(1, 13)):
    """The point k of the way from o to i (exactly: on the edge o-i)."""
    return (D._num(o[0] + (i[0] - o[0]) * k), D._num(o[1] + (i[1] - o[1]) * k))


def tower_strips(S):
    """The strips along the tower's wall (about 7 wide): on each piece of the ledge, and where there is none (by
    the way in and the way out), each to a sky at 1100. Piece 345 (straight across the east) has the ladder."""
    out = []
    p = {}
    for a in S.RING:
        if a in S.FLAT:
            continue
        P = S.ledge_piece(a)
        oa, ob, ib, ia = P[0], P[1], P[2], P[-1]
        pa, pb = _in(oa, ia), _in(ob, ib)
        p[oa], p[ob] = pa, pb
        out.append(([oa, ob, pb, pa], "U3" if a == 345 else "W3"))
    o105, o135, o165, o195 = (S.tower_at(S.TRW, d) for d in (105, 135, 165, 195))
    out += [([o105, (4864, 1600), (4866, 1593), p[o105]], "W3"),       # (clear of the shutter's line)
            ([(4736, 1600), o135, p[o135], (4743, 1592)], "W3"),
            ([o165, (4544, 1088), (4551, 1087), p[o165]], "W3"),        # (the outfall's end: its line whole)
            ([(4544, 960), o195, p[o195], (4551, 961)], "W3")]
    return out


def tower_feats(S, feats):
    TC = S.TC
    strips = [(poly, dict(ceil=1100, d_wall=(slot, dict(F=S.TF)))) for poly, slot in tower_strips(S)]
    drain = [(D.ngon(TC[0], TC[1], 200, 24), dict(d_floor=("DR", S.TF)))]
    beam = [(D.ngon(TC[0], TC[1], 432, 48), dict(ceil=352, ctex="AJCEIL", d_ceil="R3", d_upper=("R3", {}))),
            (D.ngon(TC[0], TC[1], 336, 48), dict(ceil=S.SKY, ctex="F_SKY1", d_ceil=None, d_upper=None))]
    spray = [(D.ngon(TC[0], TC[1], 136, 24), dict(d_t3="spray")), (D.ngon(TC[0], TC[1], 120, 24), dict(d_t3=None))]
    return feats + strips + drain + beam + spray


def tower_after(S, X):
    X.deck("spray", 304, 320, ("Y3", {}), "Y3", "Y3", "yards")


# =====================================================================================================================
# the duct along R's south wall
# =====================================================================================================================
DUCT_OLD = [(5056 + 256 * i, 5056 + 256 * i + 32) for i in range(8)]        # (the duct's own lowered pieces)


def duct_feats(S, feats):
    tray = [((5072, 1856, 7024, 1880), dict(ceil=S.RF + 104, d_upper=("TR", {}), d_ceil="CA"))]
    keep = [((a, 1856, b, 1888), dict(d_upper=None, d_ceil=None)) for a, b in DUCT_OLD]
    return tray + feats + keep


def duct_after(S, X):
    RF = S.RF

    def clear(x1, x2):
        return all(x2 + 8 <= a or b + 8 <= x1 for a, b in DUCT_OLD)
    for x in range(5232, 7000, 384):
        if clear(x, x + 32):
            X.recess((x, 1856), (x + 32, 1856), (0, -1), 8, RF + 48, RF + 80, room=(x + 16, 1860), light=170,
                     wall=("LF", {}), face=("LN", dict(c=RF + 64)), ctex="LC", ftex="SP")
    for x in (5440, 6200, 6640):
        if clear(x, x + 48):
            X.recess((x, 1856), (x + 48, 1856), (0, -1), 12, RF + 32, RF + 68, room=(x + 24, 1860),
                     face=("J3", dict(z=RF + 68)), wall=("NW", {}), ctex="SP", ftex="SP")


# =====================================================================================================================
# the switchgear hall L (no hook: its floor's pieces are split here; nothing on them)
# =====================================================================================================================
L_TRUSS_Y = (2432, 2672, 3312)
L_TRUSS_X = (7856, 8144)
L_BUS = ((2368, 2400), (3360, 3392))
L_BUS_Z = 320
L_LAMPS = [(7950, 2672, DEAD), (8650, 2672, LIVE), (8000, 3312, LIVE), (8800, 3312, DEAD), (8100, 2432, DEAD),
           (8700, 2432, DEAD), (7856, 3000, DEAD), (8144, 3150, DEAD)]
L_WINDOWS = [((7808, 2464), (7808, 2528), (-1, 0)), ((7808, 2560), (7808, 2624), (-1, 0)),
             ((7808, 3104), (7808, 3168), (-1, 0)), ((7808, 3200), (7808, 3264), (-1, 0)),
             ((8960, 2544), (8960, 2608), (1, 0)), ((8960, 3152), (8960, 3216), (1, 0))]
STAND_BEAM = {1: (3480, 3496), 2: (2776, 2792), 3: (2264, 2280)}
STAND_COFFER = {1: (8400, 3528, 8528, 3576), 2: (7632, 2896, 7680, 3024), 3: (8240, 2184, 8368, 2232)}


def _bbox(p):
    return (min(q[0] for q in p), min(q[1] for q in p), max(q[0] for q in p), max(q[1] for q in p))


def l_after(S, X):
    m = S.m
    secs = m.sectors
    bus = dict(ceil=L_BUS_Z, d_upper=("B3", dict(z=S.LCEIL)), d_ceil="B3")

    def onbus(y1, y2):
        return any(a <= y1 and y2 <= b for a, b in L_BUS)

    def band(x1, y1):
        return (sum(x1 >= x for x in L_TRUSS_X), sum(y1 >= y for y in L_TRUSS_Y))
    tiles = [i for i, s in enumerate(secs) if s["id"] == S.LASTT and s["ceil"] == S.LCEIL and len(m.polys[i]) == 4]
    for i in tiles:
        bx = _bbox(m.polys[i])
        if secs[i]["floor"] == S.FL and onbus(bx[1], bx[3]):
            secs[i].update(bus)
            continue
        cuts_y = L_TRUSS_Y + ((L_BUS[0][1], L_BUS[1][0]) if secs[i]["floor"] == S.FL else ())
        xs = [x for x in L_TRUSS_X if bx[0] < x < bx[2]]
        ys = [y for y in cuts_y if bx[1] < y < bx[3]]
        if not xs and not ys:
            continue
        fl = secs[i]["floor"]

        def busy(y1, y2, fl=fl):
            return fl == S.FL and onbus(y1, y2)
        keep = next(band(c[0], c[1]) for c in _cells(bx, xs, ys) if not busy(c[1], c[3]))   # (the cell kept)

        def fn(x1, y1, x2, y2, keep=keep, busy=busy):
            if busy(y1, y2):
                return dict(bus)
            k = band(x1, y1)
            return {} if k == keep else dict(d_band=("L",) + k)
        X.split(i, xs, ys, fn)
    # the trusses (their lamps hang from them), clear of the busbars and of stand 3's steps
    for y in L_TRUSS_Y:
        segs = [((7808, y), (S.STEPS[0], y)), ((S.STEPS[2], y), (8960, y))] if y < S.STEPS[3] else [((7808, y), (8960, y))]
        for a, b in segs:
            X.mids.append((a, b, "TX", {}, L_BUS_Z, S.LCEIL, "hall"))
    for x in L_TRUSS_X:
        X.mids.append(((x, L_BUS[0][1]), (x, L_BUS[1][0]), "TX", {}, L_BUS_Z, S.LCEIL, "hall"))
    for x, y, frame in L_LAMPS:
        X.sprite(x, y, frame, z=300 - S.FL)              # (its foot 300 over the ground, its cord up to the truss)
    # the windows, high in the west and east walls
    for a, b, out in L_WINDOWS:
        assert X.recess(a, b, out, 8, 208, 352, room=(a[0] - 4 * out[0], (a[1] + b[1]) // 2), light=190,
                        face=("V3", {}), ctex="WL", ftex="WL") is not None, ("a window of L", a)
    # the stands: a beam through the pillar (176), a lamp coffer
    beam = dict(ceil=176, d_upper=("BM", dict(kind="plaster", z=192)), d_ceil="BU")
    for k in (1, 2, 3):
        tag = S.ST[k - 1]
        box = S.STAND_BOX[k]
        cof = STAND_COFFER[k]
        b1, b2 = STAND_BEAM[k]
        xend = box[2] - 8 if k == 2 else box[2]          # (stand 2's beam stops 8 short of its railing)
        for i in [i for i, s in enumerate(secs) if s["id"] == tag and len(m.polys[i]) == 4]:
            bx = _bbox(m.polys[i])
            xs = [v for v in (cof[0], cof[2], xend) if bx[0] < v < bx[2]]
            ys = [v for v in (b1, b2, cof[1], cof[3]) if bx[1] < v < bx[3]]

            def fn(x1, y1, x2, y2, b1=b1, b2=b2, cof=cof, xend=xend):
                if b1 <= y1 and y2 <= b2 and x2 <= xend:
                    return dict(beam)
                if cof[0] <= x1 and x2 <= cof[2] and cof[1] <= y1 and y2 <= cof[3]:
                    return dict(light=224, d_ceil="LC")
                return {}
            if not any(fn(*c) for c in _cells(bx, xs, ys)):
                continue
            X.split(i, xs, ys, fn)


def _cells(bx, xs, ys):
    xx = sorted({bx[0], bx[2], *xs})
    yy = sorted({bx[1], bx[3], *ys})
    return [(a, c, b, d) for a, b in zip(xx, xx[1:]) for c, d in zip(yy, yy[1:])]


# =====================================================================================================================
# the dress hook: the stains under the pond's pipe mouths (the wall under each niche's sill)
# =====================================================================================================================
def p3_dress(S, L, X):
    from power33 import oriented
    look = L.looks["yards"]
    for a, b, out, z in MOUTHS:
        P0, P1 = oriented(a, b, out)
        name = L.wall("N3", look=look, F=S.PG, part=3, damp=1, at=_yd_at(P0, P1), sill=z)
        L.faces.append(dict(P0=P0, P1=P1, part="bottom", name=name, w=96, scale=None, offx=0))


# =====================================================================================================================
# the control room behind the exit door (PLAN.md, "MAP33: the control room, the level's end"): relay racks in niches
# in its east wall, a gauge board beside them, lamp coffers in its ceiling (the console, the master switch and the
# mimic board are the look's: tools/power33_faces.py)
# =====================================================================================================================
CONTROL_RACKS = (3008, 3072, 3136)                   # each 48 along the east wall, from these y
CONTROL_GAUGES = (3216, 3344)                        # the gauge board on the east wall
CONTROL_COFFERS = [(9176, 3016, 9240, 3080), (9176, 3272, 9240, 3336), (9280, 3152, 9344, 3216)]


def control_after(S, X):
    x2 = S.CONTROL[2]
    rack = dict(face=("K3", {}), wall=("NW", {}), ctex="NB", ftex="NB")
    for y in CONTROL_RACKS:
        assert X.recess((x2, y), (x2, y + 48), (1, 0), 16, 32, 120, room=(x2 - 4, y + 24), gap=4, **rack) is not None, \
            ("no room for a rack behind the control room", y)
    a, b = (x2, CONTROL_GAUGES[0]), (x2, CONTROL_GAUGES[1])
    S.m.cut(a, b)
    X.face_on(a, b, (1, 0), ("GB", dict(z=112)), "cable")
    for i in [i for i, s in enumerate(S.m.sectors) if s["id"] == S.OUT and s["floor"] == S.G and s["ceil"] == S.G + 128
              and len(S.m.polys[i]) == 4 and _within(_bbox(S.m.polys[i]), S.CONTROL)]:
        bx = _bbox(S.m.polys[i])
        cof = [c for c in CONTROL_COFFERS if _within(c, bx)]
        if not cof:
            continue

        def fn(x1, y1, x2_, y2, cof=cof):
            return dict(light=224, d_ceil="LC") if any(_within((x1, y1, x2_, y2), c) for c in cof) else {}
        X.split(i, [v for c in cof for v in (c[0], c[2])], [v for c in cof for v in (c[1], c[3])], fn)


def _within(b, box):
    return box[0] <= b[0] and b[2] <= box[2] and box[1] <= b[1] and b[3] <= box[3]


PLACES = {"tunnel0": tunnel0_feats, "tunnel1": tunnel1_feats, "switchyard": sw_feats, "relay": relay_feats,
          "pond": pond_feats, "tower": tower_feats, "duct": duct_feats}
AFTER = [tunnel_after, sw_after, relay_after, pond_after, tower_after, duct_after, l_after, control_after]
DRESS = [p3_dress]
