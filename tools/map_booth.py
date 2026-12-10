"""The control booth trial (map BOOTH): MAP=BOOTH ./run.sh

A lab for the return wall in a fight made for it (PLAN.md, "The return wall in MAP11: the control booth (design,
2026-12-10)" and "The control booth trial (built 2026-12-10)"). Both ORANGE leaves hang side by side in the test wall
from the start, out of everybody's reach: what goes in by one comes out of the other heading back into the hall,
displaced by twice the entry point's distance from the point midway between the frames (the lab UTURN measured it).
The player is shut in a booth of armoured glass; the only line of fire out of it is a firing slit that looks across a
railed test track at the pair. The company is let into the hall; it crowds the glass and cannot touch him (the glass
stops a claw, a missile's touch and a blast across it, all but the arch-vile's: the engine lets all three through a
pane), and he can hit it only by shooting into one leaf so that the shot comes out of the other, back into the hall
beside and behind his booth. src/zscript/booth.zs: the levers, the shutters, the way out, and the glass
(`ajar_booth_glass`); src/zscript/boothtest.zs: the tests (MODE=1..5); tools/booth_survey.py: the rays, by geometry.
No door rule, no solver change. No PUZZLE (as UTURN): nothing here can be lost; the booth's RELEASE opens it at any
time, and nothing of the player's is carried into it.

North is +y. All in map units.
  the hall      ceiling 160. Its north wall (y 1024) is the test wall: frames 121 (x -72..-8) and 122 (x 8..72), a
                pier of 16 between them (M, the point midway, at x 0; the portal lines 16 behind the face, y 1040),
                both ORANGE leaves hung in them from the start.
  the track     y 768..1024, x -176..176: a rail along y 768 (x -176..-48 and 48..176), a blocking line with a railing
                drawn on it (AJRAIL): no body crosses it, walking or flying; shots pass over it.
  the booth     x -48..48, y 672..768, ceiling 128, on the rail's line. Its east and west faces and its north face are
                panes (AJPANE: blocking, blockprojectiles, blockhitscan, not blockeverything: sight passes). In the
                north face, x -32..32, the firing slit: a sector 8 deep (y 768..776), its floor 28 (the sill) and its
                ceiling 68 (the head), its four lines blocking (no body fits a 40-high gap, and none is let in). In the
                west face, y 688..752, the booth's door: a steel door (sector x -56..-48, tag 21), open at the start.
                On its back wall (the machine's face, y 672) two levers: HALL LIVE (x 2..46) and RELEASE (x -46..-2).
  the machine   x -48..48, y 320..672, solid to the ceiling (no sector), straight behind the booth.
  the hall      stepped, square to the axes: the north part y 448..768, x -176..176 (an aisle each side of the machine
  proper        and the booth, x 48..176); the south part y 0..448, x -224..224, open across south of the machine. So
                shaped that no monster stands where it sees him and the pair cannot reach it but a few cells by the
                step's corners (booth_survey.py: parking cells; the first shape, 768 wide all through, had 447).
  the pens      x -224..224, y -336..-16, behind a full-width steel shutter (y -16..0, tag 22): 6 imps, 4 demons, 3
                shotgun guys, 2 chaingunners, 3 hell knights, 2 revenants, 2 mancubi, 2 cacodemons (24), all skills,
                facing north. Shut, they neither see nor hear the hall.
  the closet    x 240..368, y 96..224, behind the south part's east wall, its own steel shutter (x 224..240, tag 23):
                one arch-vile. The shutter opens when 5 or fewer of the 24 are alive.
  the cell      x -496..-240, y 224..416, behind a steel door with no handle in the south part's west wall (x
                -240..-224, y 288..352, tag 24): RED leans in it. The door opens when all 25 are dead.
  the night     ajarmap.way_home(m, -1100, 192, RED): x -1100..-780, y 192..448, the brass frame 190 in its east end;
  room          a corridor x -1036..-224, y 96..192 joins its south wall to the hall's west wall.
The start (-200, 160) facing north. By the booth's door in the west aisle (x -152..-88, y 676..740): a shotgun and 40
shells, a chaingun and 200 bullets, a rocket launcher and 20 rockets, a plasma rifle and 200 cells, a super shotgun,
green armour, four medikits.
"""
import ajarmap
from ajarmap import RED, ORANGE
from udmf import Map, rect

WALL = "STONE2"              # plain stock walls: a lab
MACHINE_TEX = "SHAWN2"       # the machine's faces
LEVER_T = 20640              # BoothLever (booth.zs): a lever's work, by args[0]
BOOTH_DOOR_TAG, COMPANY_TAG, VILE_TAG, CELL_TAG = 21, 22, 23, 24

NW, SW = 176, 224            # the hall proper's half widths: north part (y STEP_Y..768, the track the same), south part
STEP_Y = 448                 # (y 0..STEP_Y): stepped so that no monster stands in his sight where the pair cannot reach
HALL = (-SW, 0, SW, 1024)    # (its bounding box)
CEIL = 160
TRACK_Y = 768                # the rail's line (and the booth's north face)
WALL_Y = 1024                # the test wall's face
PORTAL_Y = WALL_Y + ajarmap.DEPTH   # the frames' portal lines
FRAMES = {121: (-72, -8), 122: (8, 72)}
BOOTH = (-48, 672, 48, 768)
BOOTH_CEIL = 128
SLIT = (-32, 32)             # the firing slit, across
SLIT_DEEP = 8                # ... its depth (y 768..776)
SILL, HEAD = 28, 68          # ... its floor and ceiling
DOOR = (-56, 688, -48, 752)  # the booth's door (its sector, x -56..-48: 8 thick, so that its shadow is small)
DOOR_OPEN = BOOTH_CEIL - 4   # (Door_Open: the lowest ceiling round it less 4)
MACHINE = (-48, 320, 48, 672)
PENS = (-SW, -336, SW, -16)
CLOSET = (SW + 16, 96, SW + 144, 224)
CELL = (-SW - 272, 224, -SW - 16, 416)
CELL_DOOR = (288, 352)
NIGHT = (-1100, 192)
CORRIDOR = (-1036, 96, -SW, 192)
START = (-200, 160)
LEVERS = {1: ((2, 46), "AJBOLV", 6401), 2: ((-46, -2), "AJBORL", 6402)}   # kind: (x span on y 672, picture, tid)
PANE = dict(mid="AJPANE", midboth=True, blocking=True, blockprojectiles=True, blockhitscan=True, exact=True)
RAIL = dict(mid="AJRAIL", midboth=True, blocking=True, blockmonsters=True, dontpegbottom=True)
SLIT_LINE = dict(blocking=True, blockmonsters=True)

m = Map()

# --- the hall proper, round the machine and the booth (and the booth door's sector) -----------------------------
bx1, by1, bx2, by2 = BOOTH
# the outline: the south part x -SW..SW from y 0 to STEP_Y, the north part x -NW..NW from STEP_Y to the rail
HALL_OUTLINE = [(-SW, 0), (-SW, STEP_Y), (-NW, STEP_Y), (-NW, TRACK_Y), (NW, TRACK_Y), (NW, STEP_Y), (SW, STEP_Y),
                (SW, 0)]
m.sector([(-SW, 0), (-SW, STEP_Y), (-NW, STEP_Y), (-NW, TRACK_Y), (bx1, TRACK_Y), (bx1, DOOR[3]), (DOOR[0], DOOR[3]),
          (DOOR[0], DOOR[1]), (bx1, DOOR[1]), (bx1, MACHINE[1]), (bx2, MACHINE[1]), (bx2, TRACK_Y), (NW, TRACK_Y),
          (NW, STEP_Y), (SW, STEP_Y), (SW, 0)],
         ceil=CEIL, light=192, wall=WALL)
# the machine's faces (one-sided: the machine is solid)
for a, b in (((bx1, MACHINE[1]), (bx1, MACHINE[3])), ((bx1, MACHINE[1]), (bx2, MACHINE[1])),
             ((bx2, MACHINE[1]), (bx2, MACHINE[3]))):
    m.line(a, b, mid=MACHINE_TEX)

# --- the track and the test wall: the pair ------------------------------------------------------------------------
s1, s2 = SLIT
m.sector([(-NW, TRACK_Y), (-NW, WALL_Y), (NW, WALL_Y), (NW, TRACK_Y), (s2, TRACK_Y), (s2, TRACK_Y + SLIT_DEEP),
          (s1, TRACK_Y + SLIT_DEEP), (s1, TRACK_Y)], ceil=CEIL, light=200, wall=WALL)
for n, (a, b) in FRAMES.items():
    ajarmap.recess(m, (a, WALL_Y), (b, WALL_Y), (0, 1), 0, n, 201)
ajarmap.pair(m, ORANGE, (-40, WALL_Y - 40, 90, 121), (40, WALL_Y - 40, 90, 122))
# the rail: the hall proper's north edge, both sides of the booth
m.line((-NW, TRACK_Y), (bx1, TRACK_Y), **RAIL)
m.line((bx2, TRACK_Y), (NW, TRACK_Y), **RAIL)

# --- the booth: its panes, the slit, the door, the levers -----------------------------------------------------------
m.sector(rect(bx1, by1, bx2, by2), ceil=BOOTH_CEIL, light=208, wall=MACHINE_TEX)
m.sector(rect(s1, TRACK_Y, s2, TRACK_Y + SLIT_DEEP), floor=SILL, ceil=HEAD, light=200, wall=MACHINE_TEX)
for a, b in (((bx1, by1), (bx1, DOOR[1])), ((bx1, DOOR[3]), (bx1, by2)), ((bx2, by1), (bx2, by2)),
             ((bx1, by2), (s1, by2)), ((s2, by2), (bx2, by2))):
    m.line(a, b, **PANE)
for a, b in (((s1, TRACK_Y), (s2, TRACK_Y)), ((s1, TRACK_Y + SLIT_DEEP), (s2, TRACK_Y + SLIT_DEEP)),
             ((s1, TRACK_Y), (s1, TRACK_Y + SLIT_DEEP)), ((s2, TRACK_Y), (s2, TRACK_Y + SLIT_DEEP))):
    m.line(a, b, **SLIT_LINE)
m.sector(rect(*DOOR), ceil=DOOR_OPEN, light=192, wall="AJBOLT", ftex="AJTRIMF", ctex="AJTRIMF", id=BOOTH_DOOR_TAG)
for kind, ((a, b), tex, tid) in LEVERS.items():
    m.cut((a, by1), (b, by1))
    m.line((a, by1), (b, by1), special=130, args=(tid,), playeruse=True, repeatspecial=True, mid=tex, exact=True)
    m.thing((a + b) / 2, by1 + 24, LEVER_T, id=tid, args=(kind,))



def _plates(ld, sides, a, b, si, other, tex):
    """The levers' pictures are 64 wide on 44 of wall (one-sided lines: udmf's midscale is for two-sided ones)."""
    if tex.get("mid") in [t for _, t, _ in LEVERS.values()]:
        sides[ld["sidefront"]]["scalex_mid"] = 64 / 44


m.line_hook = _plates

# --- the arms, by the booth's door ----------------------------------------------------------------------------------
m.thing(-88, 740, 2001)                                   # a shotgun, and 40 shells (two boxes)
for x in (-104, -120):
    m.thing(x, 740, 2049)
m.thing(-136, 740, 82)                                    # a super shotgun
m.thing(-152, 740, 2018)                                  # green armour
m.thing(-88, 724, 2002)                                   # a chaingun, and 200 bullets (four boxes)
for x in (-104, -120, -136, -152):
    m.thing(x, 724, 2048)
m.thing(-88, 708, 2003)                                   # a rocket launcher, and 20 rockets (four boxes)
for x in (-104, -120, -136, -152):
    m.thing(x, 708, 2046)
m.thing(-88, 692, 2004)                                   # a plasma rifle, and 200 cells (two packs)
for x in (-104, -120):
    m.thing(x, 692, 17)
for x, y in ((-136, 692), (-152, 692), (-136, 676), (-152, 676)):
    m.thing(x, y, 2012)                                   # four medikits
# (the south wall's two in the machine's shadow, x -80..64, where no returned shot comes: a lamp is solid, and in the
# corners they stopped his rockets and plasma that the survey sends to the wall)
for x, y in ((-48, 24), (40, 24), (-NW + 24, 1000), (NW - 24, 1000), (-SW + 24, STEP_Y - 24),
             (SW - 24, STEP_Y - 24)):
    m.thing(x, y, 2028)                                   # lamps
m.thing(START[0], START[1], 1, angle=90)

# --- the company: the shutter, the pens ---------------------------------------------------------------------------
ajarmap.steel(m, (-SW, 0), (SW, 0), (0, -1), 0, COMPANY_TAG)
m.sector(rect(*PENS), ceil=CEIL, light=176, wall=WALL)
COMPANY = (                                                                   # in four rows, 448 wide
    [(3001, x, -48) for x in (-200, -150, -100, 100, 150, 200)] +             # imps
    [(3002, x, -120) for x in (-192, -128, 128, 192)] +                       # demons
    [(69, x, -120) for x in (-64, 0, 64)] +                                   # hell knights
    [(9, x, -192) for x in (-200, -150, -100)] +                              # shotgun guys
    [(65, x, -192) for x in (150, 200)] +                                     # chaingunners
    [(66, x, -192) for x in (-40, 40)] +                                      # revenants
    [(67, x, -276) for x in (-160, -50)] +                                    # mancubi
    [(3005, x, -276) for x in (70, 170)]                                      # cacodemons
)
assert len(COMPANY) == 24
for t, x, y in COMPANY:
    m.thing(x, y, t, angle=90, skill=1)

# --- the arch-vile's closet ------------------------------------------------------------------------------------------
ajarmap.steel(m, (SW, CLOSET[1]), (SW, CLOSET[3]), (1, 0), 0, VILE_TAG)
m.sector(rect(*CLOSET), ceil=128, light=160, wall=WALL)
m.thing((CLOSET[0] + CLOSET[2]) / 2, (CLOSET[1] + CLOSET[3]) / 2, 64, angle=180, skill=1)

# --- the cell and its steel door --------------------------------------------------------------------------------------
ajarmap.steel(m, (-SW, CELL_DOOR[0]), (-SW, CELL_DOOR[1]), (-1, 0), 0, CELL_TAG)
m.sector(rect(*CELL), ceil=128, light=176, wall=WALL)
ajarmap.door(m, RED, CELL[0] + 32, (CELL[1] + CELL[3]) / 2, angle=0)
m.thing(CELL[2] - 24, CELL[3] - 24, 2028)

# --- the night room and its corridor ---------------------------------------------------------------------------------
ajarmap.way_home(m, NIGHT[0], NIGHT[1], RED)
m.sector(rect(*CORRIDOR), ceil=128, light=176, wall=WALL)

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
