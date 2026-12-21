"""The side lab, step 2 (map SIDE2): MAP02's guest room turned. MAP=SIDE2 ./run.sh; MAP=SIDE2 MODE=n tools/smoke.sh.
PLAN.md, "The room on its side" and "The side lab, step 2: real rooms".

The room is MAP02's own (tools/map_hinges2.guest, called into this map: not copied), as R102 and R104 have it: no
windows (they look at the sky, which cannot be turned), the bath through an open way (so that the tub and the sink are
seen), behind its ordinary door off a stretch of MAP02's ground-floor hall. Two things the lab adds to it: a bedside
table with a lamp on it, both bodies (sectors), beside the bed's head; and a frame in the back wall (x 16..80) with
BLUE hung in it, the way back (its far side in hall 2, north).

  hall A       x -208..464, y 160..288, MAP02's hall (its runner and raised lights); the start at its west end. The
               guest room's door at x 96..160 (Door_Raise, as in MAP02: USE opens it). Its east end opens onto the
               corridor E (x 464..592, y -1400..1320), which joins hall 2 (north) and hall R (south).
  U            the guest room, upright: x 0..256, y 304..560 (the bath x -144..-16, y 400..560, its open way at x -16..0);
               who comes through the door is moved into T on that tic (src/zscript/onside.zs, as SIDE's boxes).
  T            the same turned a quarter about the x axis and built stretched (S^-1 R S, k 1.2: tools/onside.py, as
               SIDE's): the hall's wall (U's south) its ceiling, the back wall (U's north) its floor, the frame there a
               hole in it (open while BLUE hangs; its leaf then lies as a lid beside it). At x 2048 + U's x, y 0.. (U's
               height times 1.2), z (560 - U's y) / 1.2. With it, turned, what is seen through its door and frame: hall
               A a shaft over the ceiling's door, hall 2 a pit under the floor's frame.
  hall 2       x -64..320, y 1000..1320: beyond the back frame (BLUE's far side in its south wall at x 16..80).
  hall R       x 592..1400, y -1400..-1272: the rolled way (PLAN.md, step 2, 3). Two copies of the room rolled a
               quarter about the axis of the walk (north): its east wall is the floor, its door a lying opening in hall
               R's north wall, walked into on the level (no move, no view turned): RP plain (k 1: the opening 108 wide,
               64 high; the room's proportions off under Doom's 1.2) at x 704.., RS stretched (k 1.2: true proportions,
               the opening 129.6 wide, 53.3 high) at x 1024... The door's foot is 96 above the room's east wall
               (MAP02's door stands in the middle of its wall): the rolled room's floor is that far under the opening.
"""
import ajarmap
import map_hinges2 as mh2
import onside
from ajarmap import BLUE, far_id
from udmf import Map, rect

K = 1.2
LIGHT = 175                 # the room (MAP02's rooms 150 to 175)
HALL_L = 165                # MAP02's ground-floor hall
DOOR_ID = 150               # the room door's mouth line (guest(line_id=)), for the tests
F2 = 102                    # the back wall's frame
HX1, HX2 = -208, 464        # hall A
H2Y = 1000                  # hall 2's south wall
TX, TOY = 2048, 0           # T: x shift, and its y anchor (U's floor)
CONTROL = (3000, -2000)     # the 3D floors' control sectors (T); the rolled copies' at y -2400, -2800
FRAME_X = 16                # the back frame x 16..80
LEAF = (80, 1)              # BLUE's leaf lies against the back wall x 80..144 (the hinge, and which way)
LEAF_SPR = {BLUE: "AJD" + "0123456789TY"[BLUE] + "A0"}
DOOR_OPEN = 108             # the room door's height open (Door_Raise: the lowest ceiling beside it, the room's 112, less 4)
RY1, RY2 = -1400, -1272     # hall R
RP_X, RS_X = 704, 1024      # the rolled copies' west edges (U's floor)
TURN_T = 20900              # AjarSideTurn
# The lying frame (PLAN.md, "The side lab: the lying frame, in and back"): a bare frame lying in U's floor, the way in.
# He drops into it and is moved by P (the quarter turn that undoes T's: U's -z is T's +y, x kept, its south end at the
# sill) out of the same frame standing in T's wall (U's floor), and back by P's inverse, after which the move back's span
# sets him standing south of the hole, facing the door (onside.zs, S6; PLAN.md, "The side lab: the way back by the same
# frame"). In U: the hole FF (x 104..168, y 378.4..532: 64 by 153.6, its north end 28 from the wall: T's sill 23.3 up, a
# step), its jambs down to FFLOOR. The upper
# FZM of them are U's own (16, as any frame's recess); at FZM is the move's plane; below it, down to FFLOOR, the jambs
# are T's recess (FE, 48: 57.6 in T) seen through the frame, and FFLOOR is a visual floor portal (Sector_SetPortal
# type 0) onto the pit: what lies beyond the frame, T as P has it (the room turned half about x: upside down under its
# own floor), built on empty map DPIT away. Behind the standing frame in T: U as P has it, built into T's copy.
FF = (104, 378.4, 168, 532)
FZM = -16                   # the move's plane in U (the eye passes it falling: he is moved into T)
FE = 48                     # T's recess behind the frame's plane, in U's measure (57.6 in T)
FFLOOR = FZM - FE           # the hole's floor in U: the portal's plane
PORTAL_TAG = 3990           # the hole's sectors (the floor portal)
DPIT = (0, 3000)            # the pit: built at its place under the hole moved by this (the portal's displacement)
PIT_CONTROL = (3000, -3200)
PIT_TAGS = 3800
LID_T = 20903               # AjarSideLid
# The niche high in the back wall over the bed's head (the side lab's "thing high on the back wall", PLAN.md, "The side
# lab: the way back by the same frame"): its sill at 80, out of his reach in U; a stimpack stands on it (placed by
# onside.zs, AjarSide.PlaceShelf, at SHELF in U and turned in T, where it lies in a tray in T's floor, clear of where
# the drop lands). A niche, not a shelf standing out of the wall: a shelf with room under it is a 3D floor upright,
# which onside.turned does not turn.
NICHE = (216, 560, 248, 576)
NICHE_Z = (80, 108)
SHELF = (232, 563, 80)                  # (out of reach from the lamp's top, 44: the stimpack's radius 8)

m = Map()


def guest_into(mm):
    """MAP02's guest room (map_hinges2.guest) built into `mm`: x 0, north of the hall, no windows, the bath open."""
    keep = mh2.m
    mh2.m = mm
    try:
        return mh2.guest(0, True, bathdoor=False, windows=False, light=LIGHT, line_id=DOOR_ID)
    finally:
        mh2.m = keep


def carve(mm, box, features):
    """The sector whose polygon is the rectangle `box` cut by `features` as ajarmap.fitted cuts a room (its own index
    kept for the first piece, so that what refers to sectors by index still does)."""
    want = set(rect(*box))
    i = next(i for i, p in enumerate(mm.polys) if set(p) == want)
    sec = mm.sectors[i]
    tmp = Map()
    base = {k: sec[k] for k in ("light", "wall", "ftex", "ctex", "color", "raw", "lift")}
    base.update(floor=sec["floor"], ceil=sec["ceil"], side=sec["side"])
    ajarmap.fitted(tmp, box, features, **base)
    mm.polys[i], mm.sectors[i] = tmp.polys[0], tmp.sectors[0]
    mm.polys.extend(tmp.polys[1:])
    mm.sectors.extend(tmp.sectors[1:])


def hole_into(mm, floor, tag=0):
    """The lying frame's hole FF cut into the room's sectors (as carve cuts them), its floor at `floor`, its jambs the
    frames' trim."""
    fx1, fy1, fx2, fy2 = FF
    for poly in [list(p) for p in mm.polys]:
        xs, ys = [q[0] for q in poly], [q[1] for q in poly]
        box = (min(xs), min(ys), max(xs), max(ys))
        cut = (max(box[0], fx1), max(box[1], fy1), min(box[2], fx2), min(box[3], fy2))
        if cut[0] >= cut[2] or cut[1] >= cut[3]:
            continue
        i = next(i for i, q in enumerate(mm.polys) if set(q) == set(poly))
        assert mm.sectors[i]["floor"] == 0, f"the lying frame over a sector not of the room's floor: {box}"
        carve(mm, box, [(cut, dict(floor=floor, side="AJTRIM", ftex="AJTRIMF", **({"id": tag} if tag else {})))])
    # its jambs the frames' trim seen from inside it (a step's face shows the higher side's `side`: here the room's wall)
    def on_rim(a, b):
        if a[0] == b[0] and a[0] in (fx1, fx2):
            return fy1 - 1e-6 <= min(a[1], b[1]) and max(a[1], b[1]) <= fy2 + 1e-6
        if a[1] == b[1] and a[1] in (fy1, fy2):
            return fx1 - 1e-6 <= min(a[0], b[0]) and max(a[0], b[0]) <= fx2 + 1e-6
        return False
    for poly, sec in zip(mm.polys, mm.sectors):
        if sec["floor"] != floor:
            continue
        for a, b in zip(poly, poly[1:] + poly[:1]):
            if on_rim(a, b):
                mm.line(a, b, lower="AJTRIM")


def niche(mm):
    """The niche in the back wall over the bed's head (NICHE, its sill NICHE_Z[0]): wood inside, the room's wall below and
    above it."""
    mm.sector(rect(*NICHE), floor=NICHE_Z[0], ceil=NICHE_Z[1], light=LIGHT, wall="AJWOOD", ftex="AJWOOD", ctex="AJWOOD",
              side=mh2.ROOM.get("wall", "AJWALL"))


def furnish(mm):
    """The lab's bedside table (24 by 24, 24 high, wood) and the lamp on it (12 by 12, up to 44: a shade lit from
    inside), beside the bed's head: room (168..192, 208..232). Bodies, so that they turn with the rest."""
    carve(mm, (0, 512, 192, 536), [((168, 512, 192, 536), dict(floor=24, ftex="AJWOOD", side="AJWOOD")),
                                   ((174, 518, 186, 530), dict(floor=44, ftex="AJSDLB", side="AJSDLS"))])


def hall_a(mm, x1=HX1, x2=HX2):
    ajarmap.room(mm, [x1, x2], [160, 192, 256, 288], lambda i, j: j == 1, ceil=mh2.LOW, light=HALL_L, rug=mh2.RUG,
                 **mh2.HALLS)


def hall_2(mm, y):
    mm.sector(rect(-64, y, 320, y + 320), floor=0, ceil=128, light=HALL_L, **mh2.HALLS, ctex="AJCEIL")


def trim(mm, y1, y2, x, colour=None):
    """A recess's sector as ajarmap.recess draws it (a frame's, or with `colour` a far side's), without its portal."""
    wall, flat = (f"AJTR{colour}", f"AJTF{colour}") if colour else ("AJTRIM", "AJTRIMF")
    mm.sector(rect(x, y1, x + 64, y2), floor=0, ceil=ajarmap.DOOR_H, light=176, wall=wall, ftex=flat, ctex=flat)


def open_door(mm):
    """The room door's sector raised (in a copy: the door as he passes it)."""
    i = next(i for i, p in enumerate(mm.polys) if set(p) == set(rect(96, 288, 160, 304)))
    assert mm.sectors[i]["ceil"] == mm.sectors[i]["floor"] == 0, mm.sectors[i]
    mm.sectors[i]["ceil"] = DOOR_OPEN


def composite(shut=False, hole=None):
    """What is seen from inside U, joined: hall A (beyond the open door), the room, its back frame and through it
    (BLUE hung) the far side in hall 2 and hall 2, moved south so that the two portal lines lie on each other. `shut`:
    the frame empty (a wall of AJFRAME at its portal line, as Link leaves an empty frame)."""
    src = Map()
    hall_a(src)
    guest_into(src)
    furnish(src)
    niche(src)
    if hole is not None:
        hole_into(src, hole)
    open_door(src)
    trim(src, 560, 576, FRAME_X)
    if shut:
        src.line((FRAME_X, 576), (FRAME_X + 64, 576), mid="AJFRAME")
    else:
        moved = 576 + 16 - H2Y                         # hall 2's far side recess (y H2Y - 16..H2Y) onto 576..592
        trim(src, 576, 592, FRAME_X, BLUE)
        pan = float(moved % 64)            # (the level's y = the copy's - moved: v = -y + moved)
        src.sector(rect(-64, H2Y + moved, 320, H2Y + moved + 320), floor=0, ceil=128, light=HALL_L, **mh2.HALLS,
                   ctex="AJCEIL", raw=dict(ypanningfloor=pan, ypanningceiling=pan) if pan else None)
    return src


def room_only():
    """The room as the rolled copies take it: the room, the bath and its open way, the open door (its mouth is the
    lying opening in hall R); no hall."""
    src = Map()
    guest_into(src)
    furnish(src)
    open_door(src)
    return src


# --- the level ---------------------------------------------------------------------------------------------------
hall_a(m)
at = guest_into(m)
furnish(m)
niche(m)
hole_into(m, FFLOOR, PORTAL_TAG)
ajarmap.recess(m, (FRAME_X, 560), (FRAME_X + 64, 560), (0, 1), 0, F2, far_id(BLUE))
ajarmap.door(m, BLUE, FRAME_X + 32, 540, frame=F2)
hall_2(m, H2Y)
ajarmap.recess(m, (FRAME_X + 64, H2Y), (FRAME_X, H2Y), (0, -1), 0, far_id(BLUE), F2, far_colour=BLUE)
m.sector(rect(HX2, RY1, HX2 + 128, H2Y + 320), floor=0, ceil=128, light=HALL_L, wall="AJWALL")      # corridor E
m.sector(rect(320, H2Y + 192, HX2, H2Y + 256), floor=0, ceil=96, light=HALL_L, wall="AJWALL")      # hall 2 to it
m.sector(rect(HX2 + 128, RY1, 1400, RY2), floor=0, ceil=128, light=HALL_L, **mh2.HALLS, ctex="AJCEIL")   # hall R
m.thing(HX1 + 32, 224, 1, angle=0)

# --- T: way A ------------------------------------------------------------------------------------------------------
turn = onside.Turn(560, TX, TOY, k=K)
hole = (TX + FRAME_X, TOY, TX + FRAME_X + 64, TOY + ajarmap.DOOR_H)
lx = TX + LEAF[0] + LEAF[1] * 32
lid = (lx - 32, TOY, lx + 32, TOY + ajarmap.DOOR_H, 0)
# P, the move through the lying frame: U -> T, (x, y, z) -> (x + TX, TOY - K FE - K (z - FZM), FZS + (y - FF[1]) / K):
# U's -z is T's +y (out of the wall), U's y T's height, the hole's south end at the sill. Its linear part is T's own turn
# undone (AjarSideTurn.Back's).
FZS = (560 - FF[3]) / K     # the sill in T: the hole's north end's height in T's wall (T's own turn of it)
PT = onside.Turn.general(((1, 0, 0), (0, 0, -1), (0, 1, 0)), (TX, TOY - K * FE + K * FZM, FZS - FF[1] / K), k=K, like=turn)
info = onside.turned(m, composite(hole=-FE), turn, control=CONTROL, tags=3000, name="T-guest", hole=hole,
                     closed=(composite(shut=True, hole=-FE), -16), lid=lid, leaves=[(BLUE, LEAF_SPR[BLUE])], mirror=True,
                     more=[(composite(hole=FZM), PT, [(LEAF_SPR[BLUE], lx - TX - 32, lx - TX + 32, 0, ajarmap.DOOR_H,
                                                       560, True)])])
assert 3000 + info["controls"] + 2 <= 3200, info["controls"]
# The pit, P's inverse of T: the room turned half about x, (x, y, z) -> (x, FF[1] + FF[3] - y, FFLOOR - z), moved DPIT
HT = onside.Turn.general(((1, 0, 0), (0, -1, 0), (0, 0, -1)), (DPIT[0], FF[1] + FF[3] + DPIT[1], FFLOOR), k=1.0)
pit = onside.turned(m, composite(), HT, control=PIT_CONTROL, tags=PIT_TAGS, name="pit")
assert PIT_TAGS + pit["controls"] < PORTAL_TAG, pit["controls"]
# the floor portal: anchor and reference lines (Sector_SetPortal: tag, type 0 visual, plane 0 floor, 0 anchor / 1 the
# reference, alpha 0: the floor's own picture not drawn over it); the view moves by the reference's middle less the
# anchor's, in x and y only
for (ax, ay), which in (((-600, -600), 0), ((-600 + DPIT[0], -600 + DPIT[1]), 1)):
    m.sector(rect(ax, ay, ax + 64, ay + 64), floor=0, ceil=0, light=160)
    m.line((ax, ay), (ax, ay + 64), special=57, args=(PORTAL_TAG, 0, 0, which, 0))


def tex_no(name):
    return int(name[4:])


bx1, by1, bx2, by2 = info["box"]
m.thing(TX + 128, TOY + 64, TURN_T, user_oy=TOY, user_sx=96, user_nx=FRAME_X, user_dx=TX, user_f2=F2,
        user_holetag=info["hole_tag"], user_holeopenz=float(info["hole_open"]), user_holeclosedz=float(info["hole_closed"]),
        user_opentex=tex_no(info["hole_open_tex"]), user_closedtex=tex_no(info["hole_closed_tex"]),
        user_leafx=LEAF[0], user_leafdir=LEAF[1], user_lamp=0,
        user_lidtag=info["lid_tag"], user_lidplain=tex_no(info["lid_tex"]), user_lidceil=int(info["lid_on"] == "ceiling"),
        user_lidc1=BLUE, user_lidt1=tex_no(info["lid_leaves"][BLUE]), user_lidc2=0, user_lidt2=0,
        user_k=float(K), user_y0=560, user_ux1=0, user_uy1=304, user_ux2=256, user_uy2=576,
        user_tx1=float(bx1), user_tx2=float(bx2), user_ty2=float(by2),
        user_hx1=float(TX + FRAME_X), user_hx2=float(TX + FRAME_X + 64), user_hy2=float(TOY + ajarmap.DOOR_H * K),
        user_nowaya=1, user_fx1=float(FF[0]), user_fy1=float(FF[1]), user_fx2=float(FF[2]), user_fy2=float(FF[3]),
        user_fzm=float(FZM), user_fe=float(FE), user_fzs=float(FZS),
        user_dpx=float(DPIT[0]), user_dpy=float(DPIT[1]),
        user_shelfx=float(SHELF[0]), user_shelfy=float(SHELF[1]), user_shelfz=float(SHELF[2]))
llx, lly, _ = turn.p(LEAF[0] + LEAF[1] * 32, 560, ajarmap.DOOR_H / 2)
m.thing(llx, lly, LID_T, user_z=1)

# --- the rolled way: two copies of the room rolled about the y axis (the walk north), joined to hall R ----------------
ROLLED = {}
for name, x, k, cy in (("RP", RP_X, 1.0, -2400), ("RS", RS_X, K, -2800)):
    # U's east wall (x 256) the floor; U's door foot (x 160) at hall R's floor: dz = -(256 - 160) / k
    rt = onside.Turn(256, x, RY2 - 288, dz=-(256 - 160) / k, k=k, axis="y")
    ri = onside.turned(m, room_only(), rt, control=(3000, cy), tags=3200 if name == "RP" else 3400, name=f"T-{name}")
    # the door's mouth (U's y 288, x 96..160, z 0..108) is the lying opening: x' over U's z, z' over U's x
    xa, _, za = rt.p(160, 288, 0)
    xb, _, zb = rt.p(96, 288, DOOR_OPEN)
    ROLLED[name] = dict(turn=rt, info=ri, opening=(min(xa, xb), max(xa, xb), min(za, zb), max(za, zb)))
    # hall R's north wall is joined to the copy's door cells, cut where the copy's cells are cut
    cuts = sorted({rt.p(96, 288, z)[0] for z in (0, DOOR_OPEN)} | {v for v in ri["xcuts"] if min(xa, xb) < v < max(xa, xb)})
    m.cut(*[(c, RY2) for c in cuts])
    for a, b in zip(cuts, cuts[1:]):
        m.join((a, RY2), (b, RY2))

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
