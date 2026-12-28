"""MAP29 "Second Fix", the fourth version, stage 1: the ground (PLAN.md, "MAP29: the fourth version as agreed", "His
answers (2026-12-13)" and "Stage 0 as built"; the design as put: tools/puzzle29v4.py). Laid into MAP29 by
tools/map_secondfix.py (build(M), after the town; the street's own changes are made there, where those places are
drawn: the night room gone, the exchange's front, the roof over X3's way out, the porch's pier, the service stair's
grille, the night's work).

What this module lays:
  X1           MAP30's, on the night room's ground (backrooms.ROOM[X1]: x 2480..2800, y -256..0, floor 48): BLUE's far side
               (202) in its west end, frame 108 (BLUE only) in its east end; its way out (X1_OUT) into the hall from the
               street (backrooms.HALL, floor 0), and the chain's last piece (x 2656..2720, y -368..-256, floor 96, 48 over
               X1's floor) from joint 6.
  the body     X2 and X3, their ways out to the joints and the chain X3 -> X2, MAP30's shapes exactly, all at one offset
               (BODY_OFF) in the void south-east of the market: X2 at x 4064..4384, y -3824..-3568 (floor 96; YELLOW's
               pattern 204 in its west end, frame 109, YELLOW only, in its east end), X3 at x 4128..4384, y -4592..-4272
               (floor 144; PINK's far side 206 in its south end, frame 110, PINK only, in its north end). Its lines are not
               drawn on the automap (line_hook).
  the joints   three fixed doorways (backrooms.joint, ids 154/254, 155/255, 156/256), each a passage's cross-section:
               4  X2's way out at the exchange's front: the real piece x 2400..2412 (y -1008..-944, floor 96, 88 over the
                  pavement), its stub to the call office's wall (2444);
               5  X3's way out at the houses' front, under the roof: the real piece x 2400..2416 under the parapet (floor
                  144, 136 over the pavement), the parapet over it a coping 8 higher (a slab 240..352), its line at the
                  parapet's back (x 2416), its stub to 2448 under the roof (a slab 240..320: the roof walked over it);
               6  the chain X2 -> X1: the real piece y -368..-256, its stub to -432 (MAP04's balcony ends at -448).
  frame c      MAP30's (107, the market hall's east wall x 3216, y -3456..-3392, a reveal of 4, the frame's mouth at x
               3220, facing west), PINK hung in it from the start, ten years rusted (ajarmap.door(old=10)).
  frame b      MAP30's place (106, the auditorium's south wall on its lowest tier, x 1184..1248, a reveal of 4, the mouth
               at y -3572, facing north), a bay (YELLOW alone; until 2026-12-23 the way-out door VIOLET too), its brass plate west of it.
  the back room   (until 2026-12-23 the level's night room, ajarmap.way_home; the way out is NOW's now, at the shelter:
               map_secondfix.now_square) south of the Palace at x 1424..1744, y -3936..-3680, floor 48: frame 190 in its
               east end, RED's alone (recess only=5, a plain trim, no way out), its west end bare wall; a passage 96 wide
               (x 1536..1632) from the auditorium's back tier (floor 48) through its south wall.
  the night door   from the lobby's south wall (x 3600..3696, where bay 105 was) south and west to the market hall's east
               wall (y -3232..-3136): a staff passage 96 wide (floor 0, 8 the last stretch), the door at its end opening
               from the passage's side only (as the call office's front door) and a jib door from the market's (its wall,
               no handle, nothing to USE); STAFF / TO THE MARKET on the passage's wall at its turn.
"""
import ajarmap
import backrooms as XR
from ajarmap import RED, BLUE, YELLOW, PINK, VIOLET
from udmf import rect

X1, X2, X3 = XR.X1, XR.X2, XR.X3
BODY_OFF = (1536, -2816)
ROOM_LIGHT, WAY_LIGHT = 176, 186        # MAP30's THEN: the rooms, the ways
HALL_LIGHT = 170                        # the hall from the street (the night room's hall's, until now)
CHAIN_END = (2656, -368, 2720, -256)    # the chain X2 -> X1's real piece (joint 6 at its south end)
X2_JOINT_X, X3_JOINT_X, CHAIN_JOINT_Y = 2412, 2416, -368
X2_STUB, X3_STUB, CHAIN_STUB = 32, 32, 64       # the real pieces' stubs (to x 2444, 2448; y -432)
BODY_STUB = 80
DOORWAYS = {"x2out": 4, "x3out": 5, "chain": 6}
COPING = 352                            # the parapet over X3's way out (the parapet: 344)
COPING_SKY = 360                        # ... its sector's sky (a line portal is drawn over its front sector's height)
SLAB_BOTTOM = 240                       # the slabs' foot: X3's way's ceiling (144 + 96)
TAG_COPING, TAG_ROOF = 2985, 2986       # sector tags of the two slabs (3D floors)
CONTROLS = [(200 + 96 * k, -3460, 264 + 96 * k, -3396) for k in range(2)]    # their control sectors, off the map
# frame c, frame b: MAP30's (tools/map_asyouwere.py FRAME_C_WALL, FRAME_B_WALL, FRAMES), PINK hung in c
FRAME_B, FRAME_C, X1F, X2F, X3F = 106, 107, XR.HOME[X1], XR.HOME[X2], XR.HOME[X3]
FRAME_B_WALL = ((1184, -3568), (1248, -3568))
FRAME_C_WALL = ((3216, -3456), (3216, -3392))
REVEAL = 4
PINK_HANGS = (3184, -3424)              # where PINK stands at the start (picks the sector: hung in c)
BAY_B_PLATE = "AJ29B4P"                 # frame b's brass plate on the auditorium's wall, west of it (gfx_secondfix)
PATTERN_X2_PLATE = "AJ29P4X"            # YELLOW's pattern's tag on X2's wall, past its north end (gfx_secondfix)
# the night room south of the Palace, its passage from the auditorium's back tier
NIGHT_ROOM = (1424, -3936)              # way_home's south-west corner: x 1424..1744, y -3936..-3680
NIGHT_FLOOR = 48
NIGHT_PASSAGE = (1536, -3680, 1632, -3568)
NIGHT_HALL = dict(light=170, wall="AJXW2", ftex="AJXG2", ctex="AJXC2")
# the night door: the staff passage from the lobby to the market
STAFF = dict(light=150, wall="AJTRIM", ftex="AJBOARD", ctex="AJTRIMF")
STAFF_CEIL = 128
STAFF_DOWN = (3600, -3232, 3696, -2880)         # from the lobby's south wall south (floor 0)
STAFF_ALONG = [((3400, -3232, 3600, -3136), 0), ((3236, -3232, 3400, -3136), 8)]   # then west, the last stretch at 8
NIGHT_DOOR = (-3232, -3136)                     # its y on the market hall's east wall (x 3216)
NIGHT_DOOR_TAG = 2987
NIGHT_DOOR_WAIT = 105                           # 3 seconds, then it shuts (the call office's front door's)
STAFF_SIGN = "AJ29NM"                           # STAFF / TO THE MARKET (gfx_secondfix), 96 wide
STAFF_SIGN_AT = ((3600, -3232), (3696, -3232))  # the passage's south wall at its turn, facing whoever comes from the lobby


# X2's supplies (2026-12-24): the walk home's stop between VIOLET's company and the street's (MAP30's coordinates, as X2)
X2_SUPPLIES = [(2049, 2600, -912), (2049, 2632, -912), (2048, 2600, -944), (2012, 2632, -944)]


def mark_body(m, since):
    for i in range(since, len(m.sectors)):
        m.sectors[i]["d_body"] = 1


def hide_body(m):
    """The body's lines not drawn on the automap: a line with a body sector on either side (it stands where nothing
    of the town is: a map of it would show rooms out in the void)."""
    before = m.line_hook

    def hook(ld, sides, a, b, si, other, tex):
        if before:
            before(ld, sides, a, b, si, other, tex)
        if m.sectors[si].get("d_body") or (other is not None and m.sectors[other].get("d_body")):
            ld["dontdraw"] = True
    m.line_hook = hook


def control(M, k, tag, bottom, top, ftex, ctex, side, offsety=0):
    """A slab's control sector, off the map; with lighting under the slab the control sector's (the way's)."""
    m = M.m
    c = CONTROLS[k]
    m.sector(rect(*c), floor=bottom, ceil=top, light=WAY_LIGHT, wall=side, ftex=ftex, ctex=ctex)
    m.line((c[0], c[1]), (c[0], c[3]), special=160, args=(tag, 1, 0, 255), dontdraw=True, mid=side,
           **({"sideuser": dict(offsety_mid=float(offsety))} if offsety else {}))
    for p, q in (((c[0], c[3]), (c[2], c[3])), ((c[2], c[3]), (c[2], c[1])), ((c[2], c[1]), (c[0], c[1]))):
        m.line(p, q, dontdraw=True)


def x1(M):
    """X1 on the night room's ground, its way out, the hall from the street, the chain's real piece (joint 6's B)."""
    m = M.m
    R = XR.Shifted(m, 0, 0)
    XR.cells(R, X1, light=ROOM_LIGHT)
    far, home, out = XR.ends(X1)
    f = XR.FLOOR[X1]
    ajarmap.recess(m, *far, out, f, ajarmap.far_id(BLUE), X1F, far_colour=BLUE)
    ajarmap.recess(m, *home, (-out[0], -out[1]), f, X1F, ajarmap.far_id(BLUE), home=ajarmap.far_id(BLUE), only=5,
                   trim=("AJXA2", "AJXF2"))
    XR.way(R, XR.X1_OUT, X1, light=WAY_LIGHT)
    m.sector(rect(*XR.HALL), floor=0, ceil=128, **dict(NIGHT_HALL, light=HALL_LIGHT))
    M.over((M.EF, XR.HALL[1]), (M.EF, XR.HALL[3]), M.HOUSES_E)
    XR.way(R, CHAIN_END, X2, light=WAY_LIGHT)


def x2_out_real(M):
    """X2's way out, its real piece in the exchange's front (the front's window there gone: map_secondfix.exchange)."""
    m = M.m
    y1, y2 = XR.X2_OUT[1], XR.X2_OUT[3]
    XR.way(XR.Shifted(m, 0, 0), (M.EF, y1, X2_JOINT_X, y2), X2, light=WAY_LIGHT)
    M.over((M.EF, y1), (M.EF, y2), M.EXCH, both=True)


def x3_out_real(M):
    """X3's way out, its real piece under the parapet (the roof's hole there: map_secondfix.roofs)."""
    m = M.m
    y1, y2 = XR.X3_OUT[1], XR.X3_OUT[3]
    f = XR.FLOOR[X3]
    roof_light = M.LT + 6
    m.sector(rect(M.EF, y1, X3_JOINT_X, y2), floor=f, ceil=COPING_SKY, light=roof_light, id=TAG_COPING,
             d_under_coping=1, **dict(XR.WAY, ctex="F_SKY1"))
    for y in (y1, y2):          # its sides, under the parapet: the way's wall, its foot at the way's floor
        m.line((M.EF, y), (X3_JOINT_X, y), lower=XR.WAY["wall"], lowery=COPING - SLAB_BOTTOM + 8)
    # the slabs: the coping (the parapet over the way, its face the front's), the roof over the stub
    control(M, 0, TAG_COPING, SLAB_BOTTOM, COPING, XR.WAY["ctex"], "AJTRIMF", M.YARD_FRONT, offsety=M.SKY_TOP - COPING)
    control(M, 1, TAG_ROOF, SLAB_BOTTOM, M.ROOF, XR.WAY["ctex"], f"AJ4M{M.H4.LOOK}", M.YARD_FRONT,
            offsety=M.SKY_TOP - M.ROOF)


def body(M):
    """X2, X3, their ways to the joints, the chains (X3 -> X2 whole, X2 -> X1 to joint 6), at BODY_OFF."""
    m = M.m
    since = len(m.sectors)
    B = XR.Shifted(m, *BODY_OFF)
    for x in (X2, X3):
        XR.cells(B, x, light=ROOM_LIGHT)
    # X2: YELLOW's pattern in its west end (its far side, 204), frame 109 (YELLOW only) in its east end
    far, home, out = XR.ends(X2)
    f = XR.FLOOR[X2]
    ajarmap.pattern(m, B.P(far[0]), B.P(far[1]), out, f, ajarmap.far_id(YELLOW), YELLOW, wall=XR.WAY["wall"],
                    plate=1, plate_tex=PATTERN_X2_PLATE)
    ajarmap.recess(m, B.P(home[0]), B.P(home[1]), (-out[0], -out[1]), f, X2F, ajarmap.far_id(YELLOW),
                   home=ajarmap.far_id(YELLOW), only=5, trim=("AJXA4", "AJXF4"))
    # X3: PINK's far side in its south end (PINK hangs in frame c), frame 110 (PINK only) in its north end
    far, home, out = XR.ends(X3)
    f = XR.FLOOR[X3]
    ajarmap.recess(m, B.P(far[0]), B.P(far[1]), out, f, ajarmap.far_id(PINK), FRAME_C, far_colour=PINK)
    ajarmap.recess(m, B.P(home[0]), B.P(home[1]), (-out[0], -out[1]), f, X3F, ajarmap.far_id(PINK),
                   home=ajarmap.far_id(PINK), only=5, trim=("AJXA6", "AJXF6"))
    # the ways: X2's and X3's out to their joints, the chain X3 -> X2, the chain X2 -> X1 to joint 6
    XR.way(B, (X2_JOINT_X, XR.X2_OUT[1], XR.X2_OUT[2], XR.X2_OUT[3]), X2, light=WAY_LIGHT)
    XR.way(B, (X3_JOINT_X, XR.X3_OUT[1], XR.X3_OUT[2], XR.X3_OUT[3]), X3, light=WAY_LIGHT)
    XR.way(B, XR.CHAIN[X3], X3, light=WAY_LIGHT)
    c = XR.CHAIN[X2]
    XR.way(B, (c[0], c[1], c[2], CHAIN_JOINT_Y), X2, light=WAY_LIGHT)
    for kind, x, y in X2_SUPPLIES:
        B.thing(x, y, kind)
    mark_body(m, since)
    return B


def joints(M, B):
    """The three fixed doorways: A in the body, B on the real ground (backrooms.joint)."""
    m = M.m
    since = len(m.sectors)
    y1, y2 = XR.X2_OUT[1], XR.X2_OUT[3]
    sa, _ = XR.joint(m, DOORWAYS["x2out"], (B.P((X2_JOINT_X, y1)), B.P((X2_JOINT_X, y2))), (-1, 0),
                     ((X2_JOINT_X, y1), (X2_JOINT_X, y2)), (1, 0), floor=XR.FLOOR[X2], stub_a=BODY_STUB, stub_b=X2_STUB)
    mark_body(m, since)
    y1, y2 = XR.X3_OUT[1], XR.X3_OUT[3]
    since = len(m.sectors)
    sa, _ = XR.joint(m, DOORWAYS["x3out"], (B.P((X3_JOINT_X, y1)), B.P((X3_JOINT_X, y2))), (-1, 0),
                     ((X3_JOINT_X, y1), (X3_JOINT_X, y2)), (1, 0), floor=XR.FLOOR[X3], stub_a=BODY_STUB, stub_b=X3_STUB,
                     b_sector=dict(ceil=M.SKY_TOP, ctex="F_SKY1", id=TAG_ROOF, light=M.LT + 6))
    m.sectors[sa]["d_body"] = 1
    x1_, _, x2_, _ = CHAIN_END
    since = len(m.sectors)
    sa, _ = XR.joint(m, DOORWAYS["chain"], (B.P((x1_, CHAIN_JOINT_Y)), B.P((x2_, CHAIN_JOINT_Y))), (0, 1),
                     ((x1_, CHAIN_JOINT_Y), (x2_, CHAIN_JOINT_Y)), (0, -1), floor=XR.FLOOR[X2], stub_a=BODY_STUB,
                     stub_b=CHAIN_STUB)
    m.sectors[sa]["d_body"] = 1


def frame_c(M):
    """Frame c in the market hall's east wall, a reveal of the hall's wall before it; PINK hung in it, ten years old."""
    m = M.m
    T = M.TOWN
    a, b = FRAME_C_WALL
    c, d = (a[0] + REVEAL, a[1]), (b[0] + REVEAL, b[1])
    m.sector([a, b, d, c], floor=T.HALL_FLOOR, ceil=T.HALL_FLOOR + ajarmap.DOOR_H, light=T.LIGHT["market"] - 16,
             wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    m.cut(a, b)
    m.line(a, b, upper=T.MKT_WALL, dontpegtop=True)
    ajarmap.recess(m, c, d, (1, 0), T.HALL_FLOOR, FRAME_C, ajarmap.far_id(PINK))
    ajarmap.door(m, PINK, *PINK_HANGS, frame=FRAME_C, old=10)


def frame_b(M):
    """Frame b in the auditorium's south wall on its lowest tier: a bay (YELLOW alone since 2026-12-23), a reveal
    of the auditorium's wall before it, its brass plate on the wall west of it."""
    m = M.m
    T = M.TOWN
    a, b = FRAME_B_WALL
    c, d = (a[0], a[1] - REVEAL), (b[0], b[1] - REVEAL)
    m.sector([a, b, d, c], floor=0, ceil=ajarmap.DOOR_H, light=T.LIGHT["aud"] - 16, wall="AJTRIM", ftex="AJTRIMF",
             ctex="AJTRIMF")
    m.cut(a, b)
    m.line(a, b, upper=T.CIN["G"], dontpegtop=True)
    ajarmap.bay(m, c, d, (0, -1), 0, FRAME_B, YELLOW, plate=0)
    ajarmap._plate(m, a, b, -1, BAY_B_PLATE)        # the plate on the auditorium's wall itself, west of the reveal


def night_room(M):
    """The Palace's back room, RED's: the night room's walls (the fitters' sheet names it so), frame 190 in its east end
    for RED alone, in a plain trim (since 2026-12-23, Vadim: "Yes go with 1 for map29 end": the way out is NOW's, at the
    shelter; until then ajarmap.way_home stood here), its passage from the auditorium's back tier."""
    m = M.m
    T = M.TOWN
    x, y = NIGHT_ROOM
    ajarmap.room(m, [x, x + 320], [y, y + 96, y + 160, y + 256], lambda i, j: j == 1, ceil=NIGHT_FLOOR + 160, light=150,
                 wall="AJXW2", ftex="AJXG2", rug="AJXR2", ctex="AJXC2", floor=NIGHT_FLOOR)
    ajarmap.recess(m, (x + 320, y + 96), (x + 320, y + 160), (1, 0), NIGHT_FLOOR, ajarmap.HOME, ajarmap.far_id(RED),
                   home=ajarmap.far_id(RED), only=5)
    m.line((x + 320, y + 96), (x + 320, y + 160), upper="AJXW2", dontpegtop=True)      # over the frame the room's wall
    for cx, cy in ((32, 48), (32, 208), (288, 48), (288, 208)):
        m.thing(x + cx, y + cy, 35)                               # candelabra
    x1, y1, x2, y2 = NIGHT_PASSAGE
    m.sector(rect(*NIGHT_PASSAGE), floor=NIGHT_FLOOR, ceil=NIGHT_FLOOR + 128, **NIGHT_HALL)
    m.cut((x1, y2), (x2, y2))
    m.line((x1, y2), (x2, y2), upper=T.CIN["G"], dontpegtop=True)          # the opening in the auditorium's wall
    m.line((x1, y1), (x2, y1), upper="AJXW2", dontpegtop=True)             # ... and in the night room's north wall


STAFF_DOOR_FACE = "AJ29SR"              # the staff door from the passage (gfx_secondfix.staff_door, 96 by 96)


def night_door(M):
    """The staff passage from the lobby to the market, its door (from the passage's side only), the jib door's face on
    the market's side, the sign."""
    m = M.m
    T = M.TOWN
    x1, y1, x2, y2 = STAFF_DOWN
    m.sector(rect(*STAFF_DOWN), floor=0, ceil=STAFF_CEIL, **STAFF)
    m.cut((x1, y2), (x2, y2))
    m.line((x1, y2), (x2, y2), upper=M.LOOK1["wall"], dontpegtop=True)    # its mouth in the lobby's south wall
    for box, f in STAFF_ALONG:
        m.sector(rect(*box), floor=f, ceil=STAFF_CEIL, **STAFF)
    w = T.HALL[2]                       # the hall's east wall (3216); the wall 16 thick to the market's east edge
    d1, d2 = NIGHT_DOOR
    leaf = len(m.sectors)
    m.sector(rect(w, d1, w + 4, d2), floor=T.HALL_FLOOR, ceil=T.HALL_FLOOR, light=STAFF["light"], wall="AJHDOR",
             ftex="AJTRIMF", ctex="AJTRIMF", id=NIGHT_DOOR_TAG)                 # the door: a leaf 4 thick, flush
    m.sector(rect(w + 4, d1, STAFF_ALONG[-1][0][0], d2), floor=T.HALL_FLOOR, ceil=T.HALL_FLOOR + 96, **STAFF)
    m.cut((w, d1), (w, d2))
    m.line((w, d1), (w, d2), upper=T.MKT_WALL, dontpegtop=True)           # the jib door: the hall's wall, nothing to USE
    m.line((w + 4, d1), (w + 4, d2), upper=STAFF_DOOR_FACE, special=12,       # (pegged at its foot: it rises)
           args=(NIGHT_DOOR_TAG, 16, NIGHT_DOOR_WAIT), playeruse=True, repeatspecial=True, back=leaf)
    for y in (d1, d2):
        m.line((w, y), (w + 4, y), mid="AJTRIM", dontpegbottom=True)        # the door's track
    m.line((STAFF_ALONG[-1][0][0], d1), (STAFF_ALONG[-1][0][0], d2), upper="AJTRIM", dontpegtop=True)
    m.cut(*STAFF_SIGN_AT)
    m.line(*STAFF_SIGN_AT, mid=STAFF_SIGN)


# --- The ways by the hour (stage 2, 2026-12-14): what each needs on the ground; Map29.Hours (map29.zs) changes them at
# their hours during the wait. The Palace's doors and the market's gates are the town's (map_secondfix_town: ENTRY_DOOR,
# MARKET_GATE_ID, MARKET_LEAF_TAG); here the lines of the rest, the voices that answer USE and the boards.
ARCH_GATE_ID = 2978                     # the archway's iron gate (line id): none at night, MAP30 THEN's from 6.00
ARCH_GATE_X = 2448                      # 48 into the archway, as MAP30's (ARCH 48 deep, its gate at the far end)
WICKET_ID = 2979                        # the wicket's hall end (line id): open at night, bolted from 6.00
HOURS_T = 20584                         # map29.zs Map29Hours: a board (args[0] 0 the Palace's, 1 the yard's, 2 the market's, 3 the dock's)
# the voices (Map29Voice, tid M.HOURS_TID): (x, y, kind) with kind 2 the Palace (its doors, its back exit), 3 the yard,
# 4 the wicket, 5 the staff door, 6 a gateway, 7 the stair's grille
HOURS_VOICES = [(2038, -3344, 2), (1124, -3520, 2), (ARCH_GATE_X, -1232, 3), (2488, -2648, 4), (3218, -3184, 5),
                (2408, -3552, 6), (2408, -3296, 6), (3216, -2896, 7)]
# the boards (x, y, angle, height over the floor, kind): the Palace's on its front north of the canopy (its whole width,
# y -3216..-3104), the yard's on the front south of the archway's mouth, the market's either end of its front
HOURS_BOARDS = [(2049, -3160, 0, 40, 0), (2399, -1480, 180, 48, 1), (2399, -3688, 180, 56, 2), (2399, -3160, 180, 56, 2),
                (2049, -512, 0, 48, 3)]     # (the dock's gate's, north of it: task same-town)


def hours(M):
    m = M.m
    use = dict(special=130, args=(M.HOURS_TID,), playeruse=True, playeruseback=True, repeatspecial=True)
    y1, y2 = M.ARCH[1], M.ARCH[3]
    m.line((ARCH_GATE_X, y1), (ARCH_GATE_X, y2), id=ARCH_GATE_ID, **use)
    m.line(M.P(0, 208), M.P(0, 256), id=WICKET_ID, **use)
    m.line(*M.SERVICE_GRILLE, **use)
    for x, y, kind in HOURS_VOICES:
        m.thing(x, y, M.VOICE_T, id=M.HOURS_TID, args=(kind,))
    for x, y, a, h, kind in HOURS_BOARDS:
        m.thing(x, y, HOURS_T, angle=a, height=h, args=(kind,))


def build(M):
    """Lays the fourth version's ground into M.m (M: tools/map_secondfix as a module). Returns lines for MEASURE."""
    m = M.m
    first = len(m.sectors)
    x1(M)
    x2_out_real(M)
    x3_out_real(M)
    B = body(M)
    joints(M, B)
    frame_c(M)
    frame_b(M)
    night_room(M)
    night_door(M)
    hours(M)
    hide_body(m)
    return [f"MAP29 the fourth version, stage 1 (the ground): {len(m.sectors) - first} sectors more (X1, the body: X2, "
            f"X3 and the chain at {BODY_OFF}, three joints, frames b and c, the night room by the Palace, the staff "
            f"passage)"]
