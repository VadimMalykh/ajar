"""The side lab, step 2: Entryway's first hall on its side (map SIDEE, "Ajar: the side lab, Entryway's hall"; PLAN.md,
"The side lab, step 2"). MAP=SIDEE ./run.sh; MAP=SIDEE MODE=1..2 tools/smoke.sh (src/zscript/onsidetest3.zs).

Made by tools/classic.py (levels(), "SIDEE") from the player's own doom2.wad: id's geometry and pictures, and so the
turned copy and its baked pictures, are in build/ajar-classic.pk3 only, never in ajar.pk3 or the repository.

U: Doom II's Entryway, the hall the player sees first (sectors 0, 2..7: the start ledge, the hall with its two
pillars, the chevron stair; its passages 9..11 and the green corridor 52 left out, their openings walled as
classic.Piece.trim walls them), as it is, at its own coordinates. The way in is PIECE's: a corridor of Ajar's
(x -224..32, y 192..576, on the ledge's floor 56) and its throat, 64 wide, sewn to Entryway's line 1, the wall
behind Doom II's start. Who walks north out of the throat onto the ledge (y 704) is moved, way A, into T: the hall
turned a quarter about the x axis, stretched by Doom's 1.2 (tools/onside_slope.py), U's north wall (y 1280: the top
of the stair, line 21 where the corridor 52 was) its floor. Its slanting walls (the hall's eight sides, the stair's
chevrons) are its sloped floors, ceilings and 3D floors; the throat is the hole in T's ceiling he fell from.
"""
import classic
import onside
import onside_slope
from udmf import Map

TURN_T = 20900                  # AjarSideTurn (src/zscript/onside.zs)
KEEP = (0, 2, 3, 4, 5, 6, 7)    # Entryway's sectors turned
Y0 = 1280                       # U's north wall: T's floor
DX, OY = 2048, 0                # T at x + 2048, its y from 0 (U's z 0)
K = 1.2
U_BOX = (-384, 704, 256, 1280)  # U: who is in this box is moved into T
LEDGE = 56
WALL, FLOOR, CEIL = "BRONZE1", "FLOOR0_1", "FLOOR4_1"


class Chunk:
    """The turned copy as a piece of the level (classic.records takes it as one of id's, its indices its own)."""

    def __init__(self, records, box):
        self.verts, self.lines, self.sides, self.sectors = records
        self.things, self.seams = [], []
        self.name, self.dx, self.dy, self.number = "Entryway's hall turned", DX, OY, 0
        self.keep, self.exits, self.untranslated, self.notes = set(), [], {}, []
        self._box = box

    def bounds(self):
        return self._box


def approach():
    """The corridor and its throat (PIECE's, in id's pictures), the throat's north edge Entryway's line 1."""
    m = Map()
    look = dict(wall=WALL, ftex=FLOOR, ctex=CEIL, floor=LEDGE)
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


def level(wadf, xl):
    # the place to turn: the hall and the way in, joined as the level joins them
    src_p = piece(wadf, xl)
    verts, lines, sides, sectors, _ = classic.records([src_p], approach())
    turn = onside.Turn(Y0, DX, OY, k=K)
    info = onside_slope.turned((verts, lines, sides, sectors), turn, control=(3000, -2000), tags=3000, name="SIDEE")
    bx1, by1, bx2, by2 = info["box"]
    chunk = Chunk(info["records"], info["box"])
    own = approach()
    own.thing(-96, 260, 1, angle=90)                                    # the start: the corridor, facing the throat
    ux1, uy1, ux2, uy2 = U_BOX
    own.thing(DX - 96, OY + 150, TURN_T, user_oy=OY, user_dx=DX, user_k=K, user_y0=Y0, user_ux1=ux1, user_uy1=uy1,
              user_ux2=ux2, user_uy2=uy2, user_tx1=float(bx1), user_tx2=float(bx2), user_ty2=float(by2))
    print(f"SIDEE: the hall turned: {info['cells']} cells, {info['planes']} planes, {info['controls']} control "
          f"sectors ({info.get('lights', 0)} of light), {info['sides']} sides' pictures; T {info['box']}")
    return [piece(wadf, xl), chunk], own
