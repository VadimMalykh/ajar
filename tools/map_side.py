"""The side lab (map SIDE): MAP=SIDE ./run.sh; MAP=SIDE MODE=n tools/smoke.sh. PLAN.md, "The room on its side" and
"The side lab, step 1: the box".

The Tilted door asked of the engine on a plain box: he steps through an upright door and falls out of a frame in the
ceiling of a room he has just seen through it, lying on its side. Two boxes, each in two copies:

  U, the box upright   x 0..256, y oy..oy + 384, floor 0, ceiling 128 (light 176, as everything here). Every face has
                       a picture of its own (tools/gfx_side.py). A step 16 high along the west wall (x 0..48). A far
                       side in the south wall (the way in: the door hung in the hall's frame opens onto it), a frame in
                       the north wall (the way on: a door hung in it opens onto the hall beyond). U is seen, through the
                       hall's door, and passed for a tic: whoever comes into it is moved into T (src/zscript/onside.zs).
  hall 1               x 0..256, y oy - 704..oy - 384: the hall he comes from; its frame in its north wall (the door
                       hangs in it from the start) opens onto U's far side. An opening in its east wall at its far end.
  hall 2               x 0..256, y oy + 832..oy + 1152: beyond U's north frame (the door hung there opens onto the far
                       side in its south wall). An opening in its east wall at its far end.
  the corridor         x 320..448, joining the four halls' openings (the two boxes'), so that he can walk round again.
  T, the box turned    U turned a quarter about the x axis (tools/onside.py): the south wall is the ceiling, the north
                       wall the floor, the floor a wall (facing north), the ceiling a wall (facing south), the step a
                       rib up the south-west corner. With it, turned, what is seen through its frames from inside:
                       hall 1 a shaft over the ceiling's hole, hall 2 a pit under the floor's (open while a door hangs
                       in U's north frame, shut as an empty frame is shut). At x 1024.., y oy..oy + 128.

  box A (oy 0): the far side at x 64..128, the north frame at x 160..224 (not opposite), the lamp a thing; RED hangs
         in hall 1's frame 101 (far side 201), BLUE in the north frame 102 (its far side 202 in hall 2).
  box B (oy 3072): both at x 96..160 (opposite: a fall from the ceiling's frame goes straight into the floor's), the
         lamp a body; GREEN in 103 (far side 203), YELLOW in 104 (far side 204).

The start: hall 1 of box A, facing the frame. No monsters (the tests make their own)."""
import ajarmap
import onside
from ajarmap import RED, BLUE, GREEN, YELLOW, far_id
from udmf import Map, rect

L = 176                     # one light everywhere: a turned cell takes the light of what it is made of (onside)
BW, BD, BH = 256, 384, 128  # the box
STEP_W, STEP_H = 48, 16
FH = 96                     # a door's height
TURN_T = 20900              # AjarSideTurn (onside.zs): a box's numbers, for the move
LAMP_T = 20901              # AjarSideLamp: the lamp hung in U
LAMPT_T = 20902             # AjarSideLampTurned: the lamp in T (args[0] the look: 0 rolled, 1 flat, 2 a wall sprite)
LID_T = 20903               # AjarSideLid: the leaf of the door hung in T's floor frame, lying flush beside it
# (things in T are put at their height by onside.zs from user_z, a height in the map: a thing's own height counts
# from the floor under it, which in T is the pit's bottom, under the 3D floors)
TX = 1024                   # T's x shift
K = 1.2                     # Doom's pixel ratio: T is built stretched, S^-1 R S U (PLAN.md, "The side lab, step 2"), so that
                            # under the engine's 1.2 it is drawn as U drawn, turned (until step 2: PixelRatio 1.0 on SIDE)
CONTROL_X = 2048            # where the 3D floors' control sectors stand

m = Map()


class Box:
    def __init__(self, oy, sx, nx, cs, cn, h1, f2, lamp, leaf, tags):
        self.oy, self.sx, self.nx, self.cs, self.cn, self.h1, self.f2 = oy, sx, nx, cs, cn, h1, f2
        self.lamp, self.leaf, self.tags = lamp, leaf, tags          # leaf: (hinge x, +1 east / -1 west)
        self.turn = onside.Turn(oy + BD, TX, oy, k=K)


A = Box(0, 64, 160, RED, BLUE, 101, 102, "sprite", (160, -1), 3000)
B = Box(3072, 96, 96, GREEN, YELLOW, 103, 104, "body", (160, 1), 3100)
LAMP_AT = (176, 160)        # the lamp, from the box's corner (x, y - oy); hung 88..128
LAMP_BODY = (176, 160, 16, 24)     # the body lamp: its corner (x, y - oy), its side, its height down from the ceiling


def wall(mm, a, b, tex, whole):
    mm.line(a, b, mid=tex, whole=whole)


def the_box(mm, k):
    """U: the box upright, into `mm` (the level, or the place to be turned)."""
    oy, sx, nx = k.oy, k.sx, k.nx
    mm.sector(rect(STEP_W, oy, BW, oy + BD), floor=0, ceil=BH, light=L, wall="AJSDE", ftex="AJSDFL", ctex="AJSDCE")
    mm.sector(rect(0, oy, STEP_W, oy + BD), floor=STEP_H, ceil=BH, light=L, wall="AJSDW", side="AJSDRS",
              ftex="AJSDST", ctex="AJSDCE")
    s_whole, n_whole = ((BW, oy), (0, oy)), ((0, oy + BD), (BW, oy + BD))
    for a, b in (((BW, oy), (sx + 64, oy)), ((sx, oy), (STEP_W, oy)), ((STEP_W, oy), (0, oy))):
        wall(mm, a, b, "AJSDS", s_whole)
    for a, b in (((0, oy + BD), (STEP_W, oy + BD)), ((STEP_W, oy + BD), (nx, oy + BD)),
                 ((nx + 64, oy + BD), (BW, oy + BD))):
        wall(mm, a, b, "AJSDN", n_whole)
    wall(mm, (BW, oy + BD), (BW, oy), "AJSDE", ((BW, oy + BD), (BW, oy)))
    wall(mm, (0, oy), (0, oy + BD), "AJSDW", ((0, oy), (0, oy + BD)))
    if k.lamp == "body":
        x, y, s, h = LAMP_BODY
        mm.sector(rect(x, oy + y, x + s, oy + y + s), floor=0, ceil=BH - h, light=L, wall="AJSDLS", ftex="AJSDFL",
                  ctex="AJSDLB")


def hall(mm, k, n, y1, y2, far_y, opening_y, moved=0):
    """Hall n (1 or 2) of box k, x 0..BW, y1..y2; its far end wall at far_y; its east opening at opening_y.. `moved`:
    this copy lies that far north of the hall in the level (composite): its floor and ceiling panned back, so that their
    tiles lie as in the level's (step 1 left them 32 off: the way back's picture differed by 10%)"""
    pan = float(moved % 64)
    raw = dict(ypanningfloor=pan, ypanningceiling=pan) if pan else None
    mm.sector(rect(0, y1, BW, y2), floor=0, ceil=BH, light=L, wall=f"AJSDH{n}", ftex=f"AJSDF{n}", ctex=f"AJSDC{n}",
              raw=raw)
    mm.line((0, far_y), (BW, far_y), mid=f"AJSDX{n}", whole=((BW, far_y), (0, far_y)) if far_y == y1 else
            ((0, far_y), (BW, far_y)))
    mm.sector(rect(BW, opening_y, BW + 64, opening_y + 64), floor=0, ceil=FH, light=L, wall=f"AJSDH{n}",
              ftex=f"AJSDF{n}", ctex=f"AJSDC{n}", raw=raw)


def trim(mm, y1, y2, x, colour=None):
    """A recess's sector, as ajarmap.recess draws it (a frame's, or with `colour` a far side's), without its portal."""
    wall_, flat = (f"AJTR{colour}", f"AJTF{colour}") if colour else ("AJTRIM", "AJTRIMF")
    mm.sector(rect(x, y1, x + 64, y2), floor=0, ceil=FH, light=176, wall=wall_, ftex=flat, ctex=flat)


def level(k):
    """Box k as it stands in the level: U, its far side and frame, the halls with theirs, the doors hung."""
    oy, sx, nx = k.oy, k.sx, k.nx
    the_box(m, k)
    ajarmap.recess(m, (sx + 64, oy), (sx, oy), (0, -1), 0, far_id(k.cs), k.h1, far_colour=k.cs)
    ajarmap.recess(m, (nx, oy + BD), (nx + 64, oy + BD), (0, 1), 0, k.f2, far_id(k.cn))
    hall(m, k, 1, oy - 704, oy - 384, oy - 704, oy - 704)
    ajarmap.recess(m, (sx, oy - 384), (sx + 64, oy - 384), (0, 1), 0, k.h1, far_id(k.cs))
    hall(m, k, 2, oy + 832, oy + 1152, oy + 1152, oy + 1088)
    ajarmap.recess(m, (nx + 64, oy + 832), (nx, oy + 832), (0, -1), 0, far_id(k.cn), k.f2, far_colour=k.cn)
    ajarmap.door(m, k.cs, sx + 32, oy - 420, frame=k.h1)
    ajarmap.door(m, k.cn, nx + 32, oy + 360, frame=k.f2)
    if k.lamp == "sprite":
        m.thing(LAMP_AT[0], oy + LAMP_AT[1], LAMP_T)


def composite(k, *, shut=False):
    """The upright place as it is seen from inside U, joined: U, its far side's recess and beyond it hall 1's frame
    and hall 1 (moved +352, so that the frame's portal line lies on the far side's), its north frame's recess and
    beyond it the far side in hall 2 and hall 2 (moved -416). `shut`: the north frame empty (its back a wall of
    AJFRAME, as Link leaves an empty frame), nothing beyond it."""
    src = Map()
    oy, sx, nx = k.oy, k.sx, k.nx
    the_box(src, k)
    trim(src, oy - 16, oy, sx, k.cs)                # the far side's recess
    trim(src, oy - 32, oy - 16, sx)                 # hall 1's frame
    hall(src, k, 1, oy - 352, oy - 32, oy - 352, oy - 352, moved=352)
    trim(src, oy + BD, oy + BD + 16, nx)            # the north frame
    if shut:
        src.line((nx, oy + BD + 16), (nx + 64, oy + BD + 16), mid="AJFRAME")
    else:
        trim(src, oy + BD + 16, oy + BD + 32, nx, k.cn)     # the far side in hall 2
        hall(src, k, 2, oy + BD + 32, oy + BD + 352, oy + BD + 352, oy + BD + 288, moved=-416)
    return src


def turned(k):
    src, shut = composite(k), composite(k, shut=True)
    hole = (k.nx + TX, oy_t(k), k.nx + 64 + TX, oy_t(k) + FH)
    lx = TX + k.leaf[0] + k.leaf[1] * 32          # where U's leaf lies against the north wall, turned: flat on T's floor
    lid = (lx - 32, oy_t(k), lx + 32, oy_t(k) + FH, 0)
    info = onside.turned(m, src, k.turn, control=(CONTROL_X, k.oy - 512), tags=k.tags, name=f"T{k.oy}", hole=hole,
                         closed=(shut, -16), lid=lid, leaves=[(c, LEAF[c]) for c in (k.cs, k.cn)], mirror=LID_MIRROR)
    k.info = info
    return info


LEAF = {c: "AJD" + "0123456789TY"[c] + "A0" for c in range(1, 12)}     # the leaves' sprites (ajar.zs AjarDoor.spr)
LID_MIRROR = True             # the leaf's columns right to left on the lid (as U's wall sprite shows it; onsidetest MODE 2)


def oy_t(k):
    return k.turn.dy


for k in (A, B):
    level(k)
    turned(k)
    # the corridor's share: from hall 1's opening to hall 2's
    m.sector(rect(BW + 64, k.oy - 704, BW + 192, k.oy + 1152), floor=0, ceil=BH, light=L, wall="AJWALL")
m.sector(rect(BW + 64, A.oy + 1152, BW + 192, B.oy - 704), floor=0, ceil=BH, light=L, wall="AJWALL")
m.thing(A.sx + 32, A.oy - 600, 1, angle=90)


def tex_no(name):
    return int(name[4:])


for k in (A, B):
    i = k.info
    hx, hdir = k.leaf
    m.thing(TX + 128, k.oy + 64, TURN_T, user_oy=k.oy, user_sx=k.sx, user_nx=k.nx, user_dx=TX, user_f2=k.f2,
            user_holetag=i["hole_tag"], user_holeopenz=float(i["hole_open"]), user_holeclosedz=float(i["hole_closed"]),
            user_k=float(K), user_y0=k.oy + BD, user_ux1=0, user_uy1=k.oy - 16, user_ux2=BW, user_uy2=k.oy + BD + 16,
            user_tx1=float(TX), user_tx2=float(TX + 320), user_ty2=float(k.oy + BH * K),
            user_hx1=float(TX + k.nx), user_hx2=float(TX + k.nx + 64), user_hy2=float(k.oy + FH * K),
            user_opentex=tex_no(i["hole_open_tex"]), user_closedtex=tex_no(i["hole_closed_tex"]),
            user_leafx=hx, user_leafdir=hdir, user_lamp=1 if k.lamp == "body" else 0,
            user_lidtag=i["lid_tag"], user_lidplain=tex_no(i["lid_tex"]), user_lidceil=int(i["lid_on"] == "ceiling"),
            user_lidc1=k.cs, user_lidt1=tex_no(i["lid_leaves"][k.cs]), user_lidc2=k.cn, user_lidt2=tex_no(i["lid_leaves"][k.cn]))
    if k.lamp == "sprite":
        for look in (0, 1, 2):
            x, y, z = k.turn.p(LAMP_AT[0], k.oy + LAMP_AT[1], BH - 20)
            m.thing(x, y, LAMPT_T, args=(look,), user_z=z)
    lx, ly, _ = k.turn.p(hx + hdir * 32, k.oy + BD, FH / 2)
    m.thing(lx, ly, LID_T, user_z=1)

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
