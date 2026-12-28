"""MAP21's security post (the vestibule) and the first stretch of its corridor (the pocket), THEN, and the brass
shutter in the machine hall's north wall: the plan and the pieces that two maps lay, tools/map_longrun.py (MAP21,
sections 1 to 3) and tools/map_opendoor_machine.py (MAP25, where the same machine hall stands). PLAN.md: "MAP21:
colour doors by time, the pass office, and the way out built", "MAP21: the pocket is the corridor" and "MAP25: the
machine hall's surroundings as MAP21's (2026-12-01)".

Every number is MAP21's: the machine hall's south-west corner at (0, 0) NOW, the post's floor 0, the corridor's -40.
A map gives a Spot: `at`, its own point NOW for MAP21's (0, 0), and `z`, its floor for MAP21's 0. Each piece is laid
in the copy it is given (ajarthen's Copy), the same calls in the same order as MAP21 has always made them, so that
MAP21's built map is the same whether its code calls these or its own. What a piece names by words (a sign over a way)
is the map's own: it passes `sign`, since MAP21 numbers its signs with MAP11's (map_institute1.SIGNS) and MAP25 must
not (tools/classic.py builds MAP25 alone).
"""
import ajarmap
from ajarthen import Part, AR, CO, FR, FC, KA, KC

H = 256                                 # every room is this high over its floor (MAP11's walls)
LOW = -40                               # the corridor's floor (the post's is 0)
OVER = dict(dontpegtop=True)            # the wall over a way through: laid from the ceiling, as the wall beside it

# --- the plan --------------------------------------------------------------------------------------------------------
DOORWAY = ((1024, 352), (1024, 416))    # the machine hall's east doorway into the post (16 deep: the post from 1040)
VEST_BOX = (1040, 224, 1296, 544)       # the security post
BOOTH = (1104, 224, 1232, 288)          # the pass office, a glazed booth against the post's south wall
BOOTH_IN = (1112, 224, 1224, 280)       # ... inside its counter
COUNTERS = ((1104, 280, 1232, 288), (1104, 224, 1112, 280), (1224, 224, 1232, 280))
DESK = (1104, 432, 1200, 496)           # the porter's desk
STEP = (1256, 440, 1296, 504)           # the turnstile's step: down 16 before the squeeze
TURNSTILE = ((1296, 448), (1296, 496))  # the squeeze in the post's east wall (empty hands, both ways)
GOODS_EDGE = (1296, 272, 1312, 368)     # the goods edge: the post's floor to the corridor's (a drop of 40 in MAP21)
STRETCH = (1312, 160, 1504, 640)        # the corridor's first stretch (MAP21's pocket THEN)
GRILLE = ((1312, 640), (1504, 640))     # the night grille across it
NIGHT_FROM = 832                        # beyond the grille: a night lamp's pool every 256 from here
NORTH_SHUTTER = [(480, 768), (544, 768), (544, 784), (480, 784)]     # the brass shutter in the hall's north wall
KEY_BOX = (408, 756, 472, 768)          # MAP21 (2026-12-23): the night keys' box against that wall, west of the shutter
KEY_BOX_H = 64
FRAME103 = ((1504, 448), (1504, 512), (1, 0))     # MAP21's frames in the stretch: in its east wall,
FRAME104 = ((1344, 160), (1408, 160), (0, -1))    # ... in its south wall
LIFT_WAY = ((1504, 544), (1504, 624), (1, 0))     # the goods lift's doorway in its east wall, north of 103: in MAP21 a
LIFT_HEAD, LIFT_WORDS, LIFT_WAY_PART = 112, "GOODS LIFT", "CO"      # way 112 high under its sign; MAP25 and MAP28 show it shut (lift_shut)
# pictures THEN: (a, b, looking at it, gfx_longrun's kind, the wall's part)
POST_PICTURES = [((1088, 544), (1216, 544), (0, 1), "PB", "AR"),       # the pass and key board behind the desk
                 ((1296, 376), (1296, 440), (1, 0), "NT", "AR")]       # the notice by the turnstile
NEWSPAPER = ((1504, 256), (1504, 384), (1, 0), "WN", "CO")            # the wall newspaper in the stretch
CHECK_DOOR = ((1504, 384), (1504, 448), (1, 0))   # the check frame's room's door in it, south of 103 (MAP28's, where it is a
CHECK_DOOR_FACE = "AJ28RDS"                       # door and works); MAP21 THEN and MAP25 show it shut (check_door_shut)
SEALED = "AJ28RSE"                                # the goods door on the 15th: steel, sealed with paper (gfx_return.sealed)
SEALED_POST = "AJ28RSP"                           # ... its face in the post, up to the post's ceiling (gfx_return.post_face)
CLOCK = ((1312, 512), (1312, 640))                                     # MAP11's notices and clock (NB) in the stretch
SMALL_AT = (1176, 476)                  # a small piece of apparatus on the desk
TROLLEY_AT = (1468, 194)                # a trolley parked in the stretch's corner
# signs: (a, b, looking at it, the wall's part, words, the way's head over the floor)
PASSES = ((1232, 288), (1104, 288), (0, -1), "AR", "PASSES", 112)
NO_DOORS = ((1312, 272), (1312, 368), (-1, 0), "CO", "NO DOORS BEYOND THIS POINT", 168)

GLASS = dict(mid="AJGLAS", midboth=True, blocking=True, blockeverything=True, blockhitscan=True,
             blockprojectiles=True)


class Spot:
    """Where a map lays MAP21's plan: `at` its point NOW for MAP21's (0, 0), `z` its floor for MAP21's 0."""

    def __init__(self, at=(0, 0), z=0):
        self.at, self.z = at, z

    def p(self, q):
        return q if self.at == (0, 0) else (q[0] + self.at[0], q[1] + self.at[1])

    def box(self, b):
        return b if self.at == (0, 0) else (b[0] + self.at[0], b[1] + self.at[1], b[2] + self.at[0], b[3] + self.at[1])


MAP21 = Spot()


def look(wall, ftex, ctex, floor=0, **k):
    return dict(wall=wall, ftex=ftex, ctex=ctex, floor=floor, ceil=floor + H, **k)


def box(height, top, side, floor=0):
    return dict(floor=floor + height, ftex=Part(top), side=Part(side))


def fit(c, room, features, at=MAP21, **base):
    """ajarmap.fitted for one copy: the room `room` (MAP21's numbers, laid at `at`) cut along every feature's edges;
    a feature's changes (later ones win), or None: no sector there. Returns the sectors made."""
    xs = sorted({room[0], room[2]} | {v for r, _ in features for v in (r[0], r[2])})
    ys = sorted({room[1], room[3]} | {v for r, _ in features for v in (r[1], r[3])})
    made = []
    for x1, x2 in zip(xs, xs[1:]):
        for y1, y2 in zip(ys, ys[1:]):
            props, there = dict(base, **({"raw": dict(base["raw"])} if "raw" in base else {})), True
            for (a, b, cc, d), change in features:
                if a <= x1 and x2 <= cc and b <= y1 and y2 <= d:
                    if change is None:
                        there = False
                    else:
                        there = True
                        props.update(change)
            if there:
                made.append(c.room(at.box((x1, y1, x2, y2)), **props))
    return made


def vest(at=MAP21):
    return look(AR, FR, KA, at.z)


def corr(at=MAP21):
    return look(CO, FC, KC, at.z + LOW)


# --- the pieces, THEN (each in the copy given) -------------------------------------------------------------------------
def post(c, at=MAP21):
    """The post's floor: the porter's desk, the turnstile's step, the booth's footprint left out (booth())."""
    fit(c, VEST_BOX, [(DESK, box(40, "DT", "DS", at.z)), (STEP, dict(floor=at.z - 16, side=Part("B4"))),
                      (BOOTH, None)], at, **vest(at))


def booth(c, sign, at=MAP21, special=0):
    """The pass office: solid below and glazed above, nothing passes; PASSES over it (`sign`: the map's, as
    sign(c, a, b, out, part, words, head)). `special`: its inside's (MAP21: a secret, BLUE's far side's room)."""
    z = at.z
    c.room(at.box(BOOTH_IN), floor=z, **(dict(special=special) if special else {}),
           ceil=z + H, wall=AR, ftex=FR, ctex=KA, light=200)
    for r in COUNTERS:
        c.room(at.box(r), floor=z + 24, ceil=z + 112, wall=AR, ftex=Part("DT"), ctex=KA, side=Part("DS"))
    for a, b in (((1104, 288), (1232, 288)), ((1104, 224), (1104, 288)), ((1232, 224), (1232, 288)),
                 ((1112, 280), (1224, 280)), ((1112, 224), (1112, 280)), ((1224, 224), (1224, 280))):
        c.line(at.p(a), at.p(b), **GLASS)
    a, b, out, part, words, head = PASSES
    sign(c, at.p(a), at.p(b), out, Part(part), words, head)


def goods_edge(c, at=MAP21, floor=0):
    """The goods edge: a way 16 deep and 128 high from the post's floor to the stretch's, `floor` over the post's."""
    c.room(at.box(GOODS_EDGE), floor=at.z + floor, ceil=at.z + 128, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF",
           light=200)
    c.line(at.p((1296, 272)), at.p((1296, 368)), upper=AR, **OVER)


def from_post(face, up):
    """The goods door's upper picture on the post's side: `face`, 276 high, the leaves' feet 20 under the post's floor, which
    stands `up` over the corridor's, where the shut door's sector is. (Until 2026-12-28 MAP28's picture was 256 high, and
    the post showed the leaves' feet a second time under its ceiling.)"""
    return dict(upper=face, **(dict(sideuser=dict(offsety_top=up - 20.0)) if up != 20 else {}))


def goods_sealed(c, mouth, floor, tid, *, up, corridor=None):
    """The goods way as it is on the 15th, the experiment's day (MAP25, MAP28; PLAN.md, "The same places that differ
    between maps", 3): the two steel leaves shut and sealed with paper from both sides (SEALED), never opened. `mouth`:
    its ends on the corridor's side, north to south (the post is 16 west of it); `floor` the corridor's; USE at either
    face sets off the thing `tid` (map28.zs Map28Voice 2: "Sealed for the experiment. / It stays shut today.").
    `up`: how far the post's floor stands over the corridor's (MAP28 20, MAP25 40): the leaves' lowest 20
    are under it in both maps (from_post). `corridor`: another picture for the corridor's face (MAP25: the wall over
    it with its sign). Lay the post and the corridor first: a line faces the sector laid
    first, and USE works it from there."""
    ga, gb = mouth
    gc, gd = (ga[0] - 16, ga[1]), (gb[0] - 16, gb[1])
    c.sector([ga, gb, gd, gc], floor=floor, ceil=floor, light=160, wall=SEALED, ftex="AJTRIMF", ctex="AJTRIMF")
    for p, q, more in ((ga, gb, dict(upper=corridor) if corridor else {}),
                       (gd, gc, from_post(SEALED_POST, up))):
        c.line(p, q, special=130, args=(tid,), playeruse=True, repeatspecial=True, exact=True, **more)
    for p, q in ((ga, gc), (gb, gd)):
        c.line(p, q, mid="AJTRIM", dontpegbottom=True)


def check_door_shut(c, at=MAP21):
    """The check frame's room's door as the stretch shows it where the room is not built (MAP21 THEN, MAP25): MAP28's
    leaf and its sign CALIBRATION (gfx_return.room_door_shut), a face on solid wall: no USE, nothing said."""
    a, b = at.p(CHECK_DOOR[0]), at.p(CHECK_DOOR[1])
    c.cut(a, b)
    c.line(a, b, mid=CHECK_DOOR_FACE, exact=True)


def turnstile(m, c, at=MAP21):
    """The turnstile: a squeeze (ajarmap.squeeze) in the post's east wall, its floor 20 under the post's."""
    a, b = TURNSTILE
    ajarmap.squeeze(m, c.P(at.p(a)), c.P(at.p(b)), (1, 0), at.z - 20)
    c.line(at.p(a), at.p(b), upper=AR, **OVER)


def stretch(c, at=MAP21):
    c.room(at.box(STRETCH), **corr(at))


def night(c, end, at=MAP21):
    """The corridor beyond the grille, at night, from the grille to y `end`: dim, the tubes out, a night lamp's pool
    every 256 (on the corridor's middle line)."""
    pools = []
    for y in range(NIGHT_FROM, end, 256):
        pools += [((1312, y - 96, 1504, y + 96), dict(light=128)),
                  ((1376, y - 32, 1440, y + 32), dict(light=160, ctex="AJ21NL"))]
    fit(c, (1312, 640, 1504, end), pools, at, **dict(corr(at), ctex="AJ21KN"), light=88)


def grille(c, at=MAP21):
    """The night grille, shut: it stops everything."""
    c.line(*(at.p(q) for q in GRILLE), mid="AJGRIL", midboth=True, blocking=True, wrapmidtex=True,
           dontpegbottom=True)


def no_doors(c, sign, at=MAP21):
    a, b, out, part, words, head = NO_DOORS
    sign(c, at.p(a), at.p(b), out, Part(part), words, head)


def turnstile_back(c, at=MAP21, wall=CO):
    """The stretch's wall over the turnstile (`wall`: MAP28's, 160 high)."""
    c.line(at.p((1312, 448)), at.p((1312, 496)), upper=wall, **OVER)


def lift_shut(c, face, floor, light, at=MAP21, **use):
    """The goods lift's doorway as it stands when nobody uses the lift (MAP25, MAP28): MAP21's reveal, 16 deep, and at
    its back, where the leaves hang, the two of them shut (`face`); nothing behind. `use`: what USE at them does. The
    wall over the way with its sign is the map's own."""
    a, b = at.p(LIFT_WAY[0]), at.p(LIFT_WAY[1])
    c.room((a[0], a[1], a[0] + 16, b[1]), floor=floor, ceil=floor + LIFT_HEAD, wall="AJTRIM", ftex="AJTRIMF",
           ctex="AJTRIMF", light=light)
    c.line((a[0] + 16, a[1]), (b[0] + 16, b[1]), mid=face, exact=True, **use)


def north_shutter(c, at=MAP21, **k):
    """The brass shutter in the machine hall's north wall, shut (`k`: MAP21's tag, which the machine opens)."""
    c.sector([at.p(q) for q in NORTH_SHUTTER], floor=at.z, ceil=at.z, wall="AJSHUT", ftex="AJTRIMF", ctex="AJTRIMF",
             light=160, **k)
    for x in (480, 544):
        c.line(at.p((x, 768)), at.p((x, 784)), mid="AJTRIM", dontpegbottom=True)


def key_box_feature(at=MAP21):
    """The night keys' box beside the brass shutter, THEN (PLAN.md, "A way out that does not start the machine", A):
    a steel cabinet 64 wide, 12 deep and 64 high against the hall's north wall; a feature for fit() of the hall."""
    return KEY_BOX, dict(floor=at.z + KEY_BOX_H, side="AJ21KS", ftex="AJ21KT")


def key_box(c, tid=0, at=MAP21, lid=False):
    """... its front: the plate DUTY ROOM / NIGHT KEYS 1 AND 2 over its two locks (tools/gfx_testframe21.py: AJ21KB0
    the locks empty, AJ21KB1 both keys turned; map21.zs AjarNightKeys shows it). USE works the thing `tid`; the line
    has the same number. `lid` (MAP25, the 15th): the same cabinet under its shut steel lid (AJ21KB2), a face only, no
    USE and nothing said, as the brass shutter beside it."""
    x1, y1, x2, _ = KEY_BOX
    if lid:
        c.line(at.p((x1, y1)), at.p((x2, y1)), lower="AJ21KB2", exact="lower")
        return
    c.line(at.p((x1, y1)), at.p((x2, y1)), lower="AJ21KB0", exact="lower", id=tid, special=130, args=(tid,),
           playeruse=True, playeruseback=True, repeatspecial=True)
