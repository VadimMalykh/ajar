"""MAP30 BEFORE: the safe deposit a building site behind a hoarding, the cell seen being built through its gate (task
map30-site, 2026-12-19; PLAN.md, "MAP30 BEFORE: the safe deposit a building site, the cell seen being built"; the
pictures tools/gfx_site30.py). Called by tools/map_asyouwere.py for each time right after street(): it builds only
BEFORE, where it takes the place of the safe deposit's wide pavement (x 2400..2480) and of its finished front (x 2480).
NOW, THEN and AFTER are not touched. NOW's coordinates throughout (BEFORE is y + 16384).

  the hoarding  a body x 2400..2416 on the street's east line, y -2944..-2048, its top at 144 under the street's sky
                (the west side's, map_asyouwere.west_front: look 1's fence panels AJJ1QF0, laid by their place);
                its ends at the corners the neighbours' flanks (AJ30KF).
  the gate      x 2400..2416, y -2624..-2496 (128): pavement under it, a wire-mesh gate of two leaves (AJ30KG, masked,
                blocking: nobody passes; shots and sight pass as through the yard's gate) on the street's line.
  the board     on the hoarding north of the gate, y -2432..-2304 (AJ30KP, the piece's lower texture): SAFE DEPOSIT /
                HIGH STREET, MAP01's plan pinned on it, TO OPEN NEXT SPRING.
  the site      x 2416..3200, y -2944..-2048, dug to -32 (clay, AJ30KE) under the street's sky, never entered. Its
                edges: north and south the flanks of the houses beside it to the sky (AJ30KF) as far as x 2656 (their
                depth), then their garden walls (MAP04's yard wall, AJ4G1, 192 high: strips 8 deep at 160 under a sky
                at 168, so that the sky is seen over them); east the backs of the houses beyond (AJ30KB) at x 3200.
                Behind the gate the trodden spoil steps down to the ground (-8, -20); spoil heaps along the north
                flank and the south garden wall.
  the cell      MAP01's (tools/map_hinges1.CELL, 256 by 256) square to the gate: inside x 2528..2784, y -2656..-2400,
                its floor MAP01's (AJFLOOR) at -24, its walls 16 thick of MAP01's brick (AJBRICK) half built in
                courses 48 to 96 high (corners 96, racked back), their tops AJ30KT; in the west wall, facing the
                gate, RED's frame at MAP01's size and place (the middle of the wall: its mouth y -2560..-2496, 64 wide,
                96 high): two jambs 8 wide, 104 high, the head a 3D floor 96..104 over the mouth (HEAD_TAG); the mouth
                open, its floor the recess floor. No door, no ceiling. The trim new timber, the builders' doorway
                every frame BEFORE is (AJRAWTR, AJRAWTF; since 2026-12-20, until then MAP01's AJTRIM, AJTRIMF).
  the hall      MAP01's hall's first courses east of the cell: walls 16 thick, 16 and 24 high (AJBRICK), x 2864..3136,
                y -2880..-2112, a gap in the west wall; at its south end the pit dug (x 2880..3120, y -2720..-2576,
                at -96) and the ledge beyond it, as MAP01's hall, pit and ledge lie along it.
  the things    bodies: a putlog scaffold against the cell's north wall (three poles, the boards a 3D floor 44..48,
                SCAF_TAG, the ledger a 3D floor 100..104 along the poles, RAIL_TAG), two stacks of bricks against its
                south wall, a heap of sand for the mortar by the hoarding, a ladder lying, a stack of planks; and (task
                map30-leftovers) a wheelbarrow between the gate and the sand (its tray a 3D floor, TRAY_TAG, its
                handles another, HANDLE_TAG, its wheel and legs bodies) and a drum mixer by the sand (a stand, two
                wheels, the drum's belly and neck as octagons, mouth up), both seen through the gate's south leaf
                from the pavement before its north half, clear of the frame's line of sight. Nothing alive, nothing to
                take, no lamp.
The street lamp MAP29 has on the safe deposit's pavement at (2456, -2920) stands BEFORE on the street's pavement at
(2376, -2920), as the east side's other lamps. Sector tags 3720..3724 (control sectors x 3264.., y -2560..-2496, 96 apart).
"""
from udmf import rect, _clockwise

BOX = (2416, -2944, 3200, -2048)        # the site behind the hoarding
EF, FRONT, S_END, N_END = 2400, 2480, -2944, -2048     # the street's east line, the finished front's, the frontage's ends
HOARD_X = (2400, 2416)
HOARD_TOP = 144
GATE_Y = (-2624, -2496)                 # 128: the panels' 64s from the frontage's south end
BOARD_Y = (-2432, -2304)                # (64 north of the gate: clear of the street lamp at y -2462)
GROUND, CELL_FLOOR = -32, -24
LIGHT = 240                             # BEFORE's street
EARTH, TOP, LADDER, FLANK, BACKS, SANDS = "AJ30KE", "AJ30KT", "AJ30KL", "AJ30KF", "AJ30KB", "AJ30KS"
GATE_TEX, BOARD_TEX = "AJ30KG", "AJ30KP"
BRICK, FLOOR = "AJBRICK", "AJFLOOR"
# the frame's trim: the builders' doorway of new timber, as every frame BEFORE (ajarmap.RAW_FRAME; PLAN.md, "BEFORE's
# frames are builders' doorways, the pattern plate, the maker's plate", 2026-12-20); until then MAP01's (AJTRIM)
TRIM, TRIMF = "AJRAWTR", "AJRAWTF"
GARDEN, GARDEN_TOP, GARDEN_SKY = "AJ4G1", 160, 168      # MAP04's yard wall, 192 from the ground: its coping at 160
FLANK_END = 2656                        # the houses beside the site: their depth from the street (x 2400..2656)
SKY = 512

CELL_IN = (2528, -2656, 2784, -2400)    # 256 by 256 (map_hinges1.CELL), its middle y -2528 = the gate's north leaf's
# (the frame's mouth seen whole through that leaf's mesh, clear of the meeting stiles and the padlock at y -2560: a
# cell on the gate's middle stood exactly behind them)
CELL_OUT = (2512, -2672, 2800, -2384)
MOUTH = (-2560, -2496)                  # RED's frame: the middle 64 of the west wall (MAP01's 96..160 of its 256)
JAMB_H, DOOR_H = 104, 96
# the cell's walls, (box, height over the cell's floor): corners 96, racked back between, the west wall low beside
# its jambs (so that the frame stands up from it); the jambs and the mouth below
WALLS = [
    # west, facing the gate (x 2512..2528), south to north
    ((2512, -2672, 2528, -2656), 96), ((2512, -2656, 2528, -2624), 80), ((2512, -2624, 2528, -2592), 64),
    ((2512, -2592, 2528, -2568), 80),
    ((2512, -2488, 2528, -2464), 64), ((2512, -2464, 2528, -2432), 48), ((2512, -2432, 2528, -2400), 80),
    ((2512, -2400, 2528, -2384), 96),
    # south (y -2704..-2688), west to east
    ((2528, -2672, 2576, -2656), 96), ((2576, -2672, 2640, -2656), 80), ((2640, -2672, 2704, -2656), 64),
    ((2704, -2672, 2752, -2656), 80), ((2752, -2672, 2800, -2656), 96),
    # east (x 2784..2800), south to north
    ((2784, -2656, 2800, -2608), 96), ((2784, -2608, 2800, -2544), 80), ((2784, -2544, 2800, -2480), 64),
    ((2784, -2480, 2800, -2432), 80), ((2784, -2432, 2800, -2384), 96),
    # north (y -2432..-2416), west to east
    ((2528, -2400, 2592, -2384), 80), ((2592, -2400, 2656, -2384), 64), ((2656, -2400, 2720, -2384), 48),
    ((2720, -2400, 2784, -2384), 64),
]
JAMBS = ((2512, -2568, 2528, -2560), (2512, -2496, 2528, -2488))
MOUTH_BOX = (2512, MOUTH[0], 2528, MOUTH[1])
# the hall's first courses (box, height over the ground), the pit and the ledge at its south end
HALL_OUT = (2864, -2880, 3136, -2112)
HALL_WALLS = [
    ((2864, -2880, 2880, -2736), 24), ((2864, -2736, 2880, -2608), 16),           # west (a gap y -2608..-2544)
    ((2864, -2544, 2880, -2368), 24), ((2864, -2368, 2880, -2112), 16),
    ((2880, -2128, 3008, -2112), 24), ((3008, -2128, 3120, -2112), 16),           # north
    ((3120, -2880, 3136, -2600), 16), ((3120, -2600, 3136, -2112), 24),           # east
    ((2880, -2880, 3000, -2864), 16), ((3000, -2880, 3120, -2864), 24),           # south
]
PIT = (2880, -2720, 3120, -2576)        # MAP01's pit across the hall (its 256 of 1280: here 144 of the hall's 736)
PIT_FLOOR = -96
# the builders' things
POLES = [(x, -2336, x + 8, -2328) for x in (2552, 2648, 2744)]    # 48 off the cell's north face (y -2384)
POLE_TOP = 128
SCAFFOLD = (2544, -2384, 2760, -2328)   # the boards from the wall to the poles' far side (a 3D floor 44..48)
LEDGER = (2544, -2336, 2760, -2328)     # along the poles (a 3D floor 100..104)
BRICKS = [((2576, -2712, 2624, -2672), 40), ((2624, -2704, 2672, -2672), 24)]     # against the cell's south wall
SAND = [((2432, -2840, 2488, -2784), 6), ((2439, -2833, 2481, -2791), 13), ((2446, -2826, 2474, -2798), 20),
        ((2453, -2819, 2467, -2805), 26)]          # the builders' sand for the mortar, a heap by the hoarding
LADDER_BOX = (2600, -2872, 2616, -2760)                 # lying (its flat's rails at x 2600 + 1..15)
PLANKS = (2560, -2208, 2688, -2176)
SPOIL = [((2416, -2656, 2448, -2464), 24), ((2448, -2672, 2480, -2448), 12),     # the trodden way down from the gate
         ((2496, -2104, 2656, -2048), 16), ((2528, -2080, 2624, -2048), 32),      # along the north flank
         ((2688, -2936, 2880, -2896), 16), ((2720, -2936, 2848, -2912), 32)]      # along the south garden wall
GARDENS = ((FLANK_END, -2056, 3200, -2048), (FLANK_END, -2944, 3200, -2936))
# the wheelbarrow and the mixer (task map30-leftovers): bodies, seen through the gate's south leaf from the pavement
# before the gate's north half, south of the frame's line of sight (y -2560..-2496). Their tops are flats drawn for
# their place on the world's 64 grid: each is centred on a cell's middle (x and y 32 modulo 64).
# The wheelbarrow, its handles to the gate (west), its wheel east: the tray a 3D floor 12..24 over the ground
# (TRAY_TAG), 28 by 22, its wheel a body 12 high under its nose and out of it, two legs 12 high under its back, two
# handles a 3D floor 16..19 (HANDLE_TAG) 22 long from its back
BARROW_AT = (2464, -2720)
TRAY = (2450, -2731, 2478, -2709)
TRAY_Z, HANDLE_Z = (12, 24), (16, 19)
WHEEL = (2470, -2722, 2482, -2718)
LEGS = [(2450, -2729, 2454, -2726), (2450, -2714, 2454, -2711)]
HANDLES = [(2428, -2729, 2450, -2726), (2428, -2714, 2450, -2711)]
# the mixer by the sand, as for the mortar: a stand 28 by 24, 16 high, a wheel 14 high on either side, the drum on it
# mouth up: its belly an octagon 22 across to 34, its neck one 14 across to 42 (the mouth on its top)
MIXER_AT = (2528, -2784)
STAND = (2514, -2796, 2542, -2772)
STAND_H, DRUM_R, DRUM_H, NECK_R, NECK_H = 16, 11, 34, 7, 42
MIXER_WHEELS = [(2522, -2800, 2534, -2796), (2522, -2772, 2534, -2768)]
WHEEL_H = 14
HEAD_TAG, SCAF_TAG, RAIL_TAG, TRAY_TAG, HANDLE_TAG = 3720, 3721, 3722, 3723, 3724
CONTROL = (3264, -2560)                 # the 3D floors' control sectors, 64 square, 96 apart along x
SD_LAMP, LAMP_AT = (2456, -2920), (2376, -2920)
TRAY_SIDE, TRAY_TOP, TYRE, RUBBER = "AJ30KW", "AJ30KX", "AJ30KY", "AJ30KZ"
STAND_SIDE, STAND_TOP, DRUM_SIDE, DRUM_TOP = "AJ30KM", "AJ30KN", "AJ30KD", "AJ30KO"
for _x, _y in (BARROW_AT, MIXER_AT):
    assert _x % 64 == 32 and _y % 64 == 32, "a body's top drawn for the middle of a 64 cell"
assert (TRAY[0] + TRAY[2]) / 2 == BARROW_AT[0] and (TRAY[1] + TRAY[3]) / 2 == BARROW_AT[1]


def drum(r):
    """A piece of the mixer's drum: a regular octagon r round MIXER_AT, its sides facing the four ways and the four
    diagonals (corners on whole numbers)."""
    import math
    cx, cy = MIXER_AT
    pts = []
    for k in range(8):
        a = math.radians(22.5 + 45 * k)
        pts.append((cx + round(r * math.cos(a)), cy + round(r * math.sin(a))))
    return pts


def site(cp, M):
    """BEFORE only (M: tools/map_asyouwere's module)."""
    if cp.when != M.BEFORE:
        return
    m = M.m
    L = M.LOOKS[cp.when]
    import map_hinges1
    assert map_hinges1.CELL == rect(0, -1500, 256, -1244) and CELL_IN[2] - CELL_IN[0] == 256 == CELL_IN[3] - CELL_IN[1]
    assert (EF, FRONT, S_END, N_END) == (M.EF, M.SD_FRONT, M.STREET_S, M.SD_N)
    sky = dict(ceil=SKY, ctex="F_SKY1", light=LIGHT)
    # --- the wide pavement's sector (street()) becomes the gate's: the hoarding and the site take its ground -------
    corners = {cp.P(p) for p in rect(EF, S_END, FRONT, N_END)}
    k = [i for i, poly in enumerate(m.polys) if set(poly) == corners]
    assert len(k) == 1, ("MAP30 BEFORE: the safe deposit's pavement not found", k)
    k = k[0]
    n = cp.room((EF, GATE_Y[0], HOARD_X[1], GATE_Y[1]), floor=M.PAVE, ftex=L["slabs"], wall=FLANK, side=EARTH, **sky)
    m.polys[k], m.sectors[k] = m.polys[n], m.sectors[n]
    del m.polys[n], m.sectors[n]
    # --- the finished front and the corner returns: not built --------------------------------------------------------
    fx = cp.P((FRONT, 0))[0]
    y1, y2 = cp.P((0, S_END))[1], cp.P((0, N_END))[1]
    gone = [key for key in m.lineprops if len(key) == 2 and all(p[0] == fx and y1 <= p[1] <= y2 for p in key)]
    assert gone, "MAP30 BEFORE: the safe deposit's front not found"
    for key in gone:
        del m.lineprops[key]
    for y in (S_END, N_END):                # the neighbours' flanks from the street's line back (street(): AJ9XS)
        cp.line((EF, y), (FRONT, y), mid=FLANK)
    # --- the hoarding, the gate, the board -----------------------------------------------------------------------------
    body = dict(floor=HOARD_TOP, ftex="AJTRIMF", wall=FLANK, side=L["fence"], **sky)
    cp.room((EF, S_END, HOARD_X[1], GATE_Y[0]), **body)
    cp.room((EF, GATE_Y[1], HOARD_X[1], N_END), **body)
    cp.cut((EF, BOARD_Y[0]), (EF, BOARD_Y[1]))
    cp.line((EF, GATE_Y[0]), (EF, GATE_Y[1]), mid=GATE_TEX, midboth=True, blocking=True, dontpegbottom=True)
    cp.line((EF, BOARD_Y[0]), (EF, BOARD_Y[1]), lower=BOARD_TEX)
    # --- the site ----------------------------------------------------------------------------------------------------
    course = lambda h, base=CELL_FLOOR: dict(floor=base + h, side=BRICK, ftex=TOP)
    feats = [(b, dict(floor=GROUND + h, ftex=EARTH, side=EARTH)) for b, h in SPOIL]
    feats += [(PIT, dict(floor=PIT_FLOOR))]
    feats += [(b, course(h, GROUND)) for b, h in HALL_WALLS]
    feats += [(CELL_IN, dict(floor=CELL_FLOOR, ftex=FLOOR))]
    feats += [(b, course(h)) for b, h in WALLS]
    feats += [(b, dict(floor=CELL_FLOOR + JAMB_H, side=TRIM, ftex=TRIMF)) for b in JAMBS]
    feats += [(MOUTH_BOX, dict(floor=CELL_FLOOR, ftex=TRIMF, id=HEAD_TAG))]
    feats += [(SCAFFOLD, dict(id=SCAF_TAG)), (LEDGER, dict(id=SCAF_TAG, raw=dict(moreids=str(RAIL_TAG))))]
    feats += [(b, dict(floor=POLE_TOP, side="AJWOOD", ftex="AJWOOD", id=SCAF_TAG, raw=dict(moreids=str(RAIL_TAG))))
              for b in POLES]
    feats += [(b, dict(floor=GROUND + h, side=BRICK, ftex=TOP)) for b, h in BRICKS]
    feats += [(b, dict(floor=GROUND + h, side=SANDS, ftex=SANDS)) for b, h in SAND]
    feats += [(LADDER_BOX, dict(floor=GROUND + 4, side="AJWOOD", ftex=LADDER))]
    feats += [(PLANKS, dict(floor=GROUND + 32, side="AJWOOD", ftex="AJBOARD"))]
    feats += [(b, dict(floor=GARDEN_TOP, ceil=GARDEN_SKY, wall=GARDEN, side=GARDEN, ftex="AJ4F1")) for b in GARDENS]
    # the wheelbarrow (the tray first: what lies under it keeps its tag) and the mixer
    feats += [(TRAY, dict(id=TRAY_TAG))]
    feats += [(WHEEL, dict(floor=GROUND + TRAY_Z[0], side=TYRE, ftex=RUBBER))]
    feats += [(b, dict(floor=GROUND + TRAY_Z[0], side=TRAY_SIDE, ftex=RUBBER)) for b in LEGS]
    feats += [(b, dict(id=HANDLE_TAG)) for b in HANDLES]
    feats += [(STAND, dict(floor=GROUND + STAND_H, side=STAND_SIDE, ftex=STAND_TOP))]
    feats += [(b, dict(floor=GROUND + WHEEL_H, side=TYRE, ftex=RUBBER)) for b in MIXER_WHEELS]
    feats += [(drum(DRUM_R), dict(floor=GROUND + DRUM_H, side=DRUM_SIDE, ftex=DRUM_TOP))]
    feats += [(drum(NECK_R), dict(floor=GROUND + NECK_H, side=DRUM_SIDE, ftex=DRUM_TOP))]
    M.ajarmap.shaped(cp, BOX, feats, floor=GROUND, ftex=EARTH, wall=FLANK, side=EARTH, **sky)
    cp.line((BOX[2], GARDENS[1][3]), (BOX[2], GARDENS[0][1]), mid=BACKS)        # the backs of the houses beyond
    # the brick's courses in the world's phase: every face of brick laid lower-unpegged, from the sky ceiling (SKY,
    # the same over the whole site), not from each piece's top; the uneven tops of the walls otherwise put a course's
    # joints half a brick (a step of 16) or half a course (the hall's 16 and 24) off at each step (bandcheck)
    box = [cp.P(p) for p in rect(*BOX)]
    bx1, bx2 = min(p[0] for p in box), max(p[0] for p in box)
    by1, by2 = min(p[1] for p in box), max(p[1] for p in box)
    jambs = [[cp.P(p) for p in rect(*j)] for j in JAMBS]
    def on_jamb(a, b):
        for poly in jambs:
            for p, q in zip(poly, poly[1:] + poly[:1]):
                if all((v[0] - p[0]) * (q[1] - p[1]) == (v[1] - p[1]) * (q[0] - p[0])
                       and min(p[0], q[0]) <= v[0] <= max(p[0], q[0]) and min(p[1], q[1]) <= v[1] <= max(p[1], q[1])
                       for v in (a, b)):
                    return True
        return False
    for poly, sec in zip(m.polys, m.sectors):
        if sec.get("side") != BRICK or not all(bx1 <= v[0] <= bx2 and by1 <= v[1] <= by2 for v in poly):
            continue
        for a, b in zip(poly, poly[1:] + poly[:1]):
            if not on_jamb(a, b):
                m.line(a, b, dontpegbottom=True)
    # --- the 3D floors: the frame's head, the scaffold's boards, its ledger ------------------------------------------
    for i, (tag, z1, z2, wall, flat) in enumerate(((HEAD_TAG, CELL_FLOOR + DOOR_H, CELL_FLOOR + JAMB_H, TRIM, TRIMF),
                                                   (SCAF_TAG, 44, 48, "AJWOOD", "AJBOARD"),
                                                   (RAIL_TAG, 100, 104, "AJWOOD", "AJWOOD"),
                                                   (TRAY_TAG, GROUND + TRAY_Z[0], GROUND + TRAY_Z[1], TRAY_SIDE,
                                                    TRAY_TOP),
                                                   (HANDLE_TAG, GROUND + HANDLE_Z[0], GROUND + HANDLE_Z[1], "AJWOOD",
                                                    "AJWOOD"))):
        x = CONTROL[0] + 96 * i
        c = (x, CONTROL[1], x + 64, CONTROL[1] + 64)
        cp.sector(rect(*c), floor=z1, ceil=z2, light=LIGHT, wall=wall, ftex=flat, ctex=flat)
        cp.line((c[0], c[1]), (c[0], c[3]), special=160, args=(tag, 1, 1, 255), dontdraw=True, mid=wall)
        for p, q in (((c[0], c[3]), (c[2], c[3])), ((c[2], c[3]), (c[2], c[1])), ((c[2], c[1]), (c[0], c[1]))):
            cp.line(p, q, dontdraw=True)
    # --- MAP29's lamp on the wide pavement: on the street's pavement ------------------------------------------------
    at = cp.P(SD_LAMP)
    lamp = [t for t in m.things if (t["x"], t["y"]) == at and t["type"] == 2028]
    assert len(lamp) == 1, lamp
    lamp[0]["x"], lamp[0]["y"] = cp.P(LAMP_AT)
