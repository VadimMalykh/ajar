"""The side lab, step 2: Entryway's first hall on its side (map SIDEE, "Ajar: the side lab, Entryway's hall"; PLAN.md,
"The side lab, step 2" and "The side lab: the lying frame in Entryway's hall"). MAP=SIDEE ./run.sh; MAP=SIDEE
MODE=1..4 tools/smoke.sh (src/zscript/onsidetest3.zs).

Made by tools/classic.py (levels(), "SIDEE") from the player's own doom2.wad: id's geometry and pictures, and so the
turned copy and its baked pictures, are in build/ajar-classic.pk3 only, never in ajar.pk3 or the repository.

U: Doom II's Entryway, the hall the player sees first (sectors 0, 2..7: the start ledge, the hall with its two
pillars, the chevron stair; its passages 9..11 and the green corridor 52 left out, their openings walled as
classic.Piece.trim walls them), as it is, at its own coordinates. The way in is PIECE's: a corridor of Ajar's
(x -224..32, y 192..576, on the ledge's floor 56) and its throat, 64 wide, sewn to Entryway's line 1, the wall
behind Doom II's start. He walks north out of the throat onto the ledge and drops off it (48) into the hall: nothing
turns (way A is off in play, user_nowaya; MODE 1 and 2 turn it on for themselves).
The lying frame (as SIDE2's: onside_slope.lying_frame): a bare frame in the hall's floor (8) in the west pocket
beside the stair, FF (64 by 153.6, its north end 28 from the north wall), its jambs the frames' trim down to -56, a
visual floor portal there onto the pit. Whoever drops through it comes out of the same frame standing in the wall
of T: the hall turned a quarter about the x axis, stretched by Doom's 1.2 (tools/onside_slope.py), U's north wall
(y 1280: the top of the stair, line 21 where the corridor 52 was) its floor, U's floor (8) its wall; back through it
he is set at the hole's south rim, facing south (onside.zs S5, S6). T's slanting walls (the hall's eight sides, the
stair's chevrons) are its sloped floors, ceilings and 3D floors; behind the standing frame in T lies U as the move
has it (the same way built), under the hole the pit (U turned half about x, sectors as they are, upside down).
Way A (MODE 1, 2): who walks north out of the throat onto the ledge (y 704) is moved into T, falling.
"""
import classic
import onside_slope
from udmf import Map

TURN_T = 20900                  # AjarSideTurn (src/zscript/onside.zs)
KEEP = (0, 2, 3, 4, 5, 6, 7)    # Entryway's sectors turned
HALL = 0                        # the hall's floor (8): the lying frame lies in it
FLOOR = 8
Y0 = 1280                       # U's north wall: T's floor
DX, OY = 2048, 0                # T at x + 2048, its y from 0 (U's z 0)
K = 1.2
U_BOX = (-384, 704, 256, 1280)  # U: who is in this box is moved into T (way A: MODE 1, 2 only)
LEDGE = 56
WALL, FLOORTEX, CEIL = "BRONZE1", "FLOOR0_1", "FLOOR4_1"
# The lying frame: in the west pocket beside the stair at the north wall (between the slanting west wall, x -325.6 at
# its north end, and the stair's flank, x -239.2 there); its north end 28 from the north wall (T's sill 23.3, as SIDE2's)
FF = (-320, 1098.4, -256, 1252)
PORTAL_TAG = 3990               # the hole's sector (the floor portal); T's 3D floors' tags from 3000
DPIT = (0, -4000)               # the pit lies under the hole moved by this (x -384..256, y -2930..-1842)
ANCHOR = (-1200, -1200)         # the portal's anchor (its reference at ANCHOR + DPIT)


class Chunk:
    """A copy as a piece of the level (classic.records takes it as one of id's, its indices its own)."""

    def __init__(self, records, box, name):
        self.verts, self.lines, self.sides, self.sectors = records
        self.things, self.seams = [], []
        self.name, self.dx, self.dy, self.number = name, DX, OY, 0
        self.keep, self.exits, self.untranslated, self.notes = set(), [], {}, []
        self._box = box

    def bounds(self):
        return self._box


def approach():
    """The corridor and its throat (PIECE's, in id's pictures), the throat's north edge Entryway's line 1."""
    m = Map()
    look = dict(wall=WALL, ftex=FLOORTEX, ctex=CEIL, floor=LEDGE)
    m.sector([(-224, 192), (-224, 576), (32, 576), (32, 192)], ceil=LEDGE + 136, light=160, **look)
    m.sector([(-128, 576), (-128, 704), (-64, 704), (-64, 576)], ceil=LEDGE + 104, light=144, **look)
    return m


def piece(wadf, xl):
    p = classic.Piece(wadf, xl, "MAP01", 1)
    p.trim(sectors=KEEP)
    for i, t in enumerate(p.things):              # id's things in the hall (the start, the shotgun guys): none
        if t is not None:
            p.remove_thing(i)
    p.seam(1, (-64, 704), (-128, 704))          # line 1 as it runs; the throat behind it
    return p


def source(wadf, xl, hole):
    """The place to turn, joined as the level joins it: the hall (the lying frame's hole cut to `hole`, or none) and
    the way in."""
    p = piece(wadf, xl)
    if hole is not None:
        onside_slope.cut_hole(p, HALL, FF, hole)
    return classic.records([p], approach())[:4]


def level(wadf, xl):
    fr = onside_slope.lying_frame(lambda hole: source(wadf, xl, hole), ff=FF, floor=FLOOR, y0=Y0, dx=DX, oy=OY, k=K,
                                  dpit=DPIT, control=(3000, -2000), tags=3000, name="SIDEE")
    info, pit = fr["T"], fr["pit"]
    assert 3000 + info["controls"] < PORTAL_TAG, info["controls"]
    bx1, by1, bx2, by2 = info["box"]
    u = piece(wadf, xl)
    onside_slope.cut_hole(u, HALL, FF, fr["ffloor"], PORTAL_TAG)
    own = approach()
    onside_slope.anchors(own, ANCHOR, DPIT, PORTAL_TAG)
    own.thing(-96, 260, 1, angle=90)                                    # the start: the corridor, facing the throat
    ux1, uy1, ux2, uy2 = U_BOX
    own.thing(DX - 96, OY + 150, TURN_T, user_oy=OY, user_dx=DX, user_k=K, user_y0=Y0, user_ux1=ux1, user_uy1=uy1,
              user_ux2=ux2, user_uy2=uy2, user_tx1=float(bx1), user_tx2=float(bx2), user_ty2=float(by2), user_nowaya=1,
              **fr["user"])
    print(f"SIDEE: the hall turned: {info['cells']} cells, {info['planes']} planes, {info['controls']} control "
          f"sectors ({info.get('lights', 0)} of light), {info['sides']} sides' pictures; T and the copy behind its frame "
          f"{info['box']}; the pit: {pit['sectors']} sectors, {pit['planes']} planes, {pit['sides']} sides' pictures, "
          f"{pit['box']}")
    return [u, Chunk(info["records"], info["box"], "Entryway's hall turned"),
            Chunk(pit["records"], pit["box"], "Entryway's hall under the frame")], own
