"""Act 3, level 1: "In the Long Run" (MAP21). PLAN.md, "MAP21 "In the Long
Run": the first version, as decided" and "... the first playable version";
"MAP21: colour doors by time, the pass office, and the way out built".

The institute twice: NOW (MAP11's look 3, Post Box: emptied, Doom's stone grown
through it, Doom's doors) and THEN, forty years before (look 2, Thaw: full,
every room locked for the night), THEN 8192 north of NOW (tools/ajarthen.py,
src/zscript/then.zs). The clocked door joins the two times: hung in a frame it
hangs in that frame's twin too, and each leads to the other. A colour door joins
places, never times: it has a far side at each time, and hung it leads to the
one at its frame's time.

Places (NOW's coordinates; x east, y north):
  hall      (0, 0, 1024, 768), the start: the machine in the middle, dark all
            level (THEN its own shutter down over its frame, NOW the frame, 101,
            empty: it takes no door); west of it the test frame 102 (the clocked
            door's alone, at both times; it hangs there at the start:
            2026-12-23); south of the machine the desk on a dais. THEN the brass
            shutter in the north wall, up for good once keys 1 and 2 are turned
            at the night keys' box beside it, and the night room (352..672, 784..1040) behind it: GREEN's far side in its
            west end, the brass frame HOME in its east end (plain brass, any
            door since 2026-12-10); GREEN hung there is the way out, built. NOW the same room dead, GREEN's
            far side its only way in. NOW the hall is sealed: its only way is
            the vestibule's bolted door.
  vestibule (1040, 224, 1296, 544). THEN the security post: open to the hall,
            the goods edge (a drop of 40 into the pocket, never back) and the
            turnstile (a squeeze), and the pass office, a glazed booth on the
            south wall (1104..1232, 224..288), locked: BLUE's far side THEN is
            in it, with the megasphere (a secret). NOW bolted on both sides,
            the booth's footprint only; BLUE's far side NOW is in it, and
            arriving draws both bolts (the hall wakes).
  corridor  (1312, 160, 1504, 2256), floor -40. THEN the player has only its
            first stretch, the pocket (y 160..640): a night grille at 640, the
            corridor at night beyond it (scenery); NOW the grille's wreck on
            that line and the turnstile's opening, choked. Frame 103 in its
            east wall (NOW the clocked door's alone, THEN any door's), frame 104
            in its south wall (the same, since 2026-11-28: the two laws).
  cellar    west of the corridor: the landing (1056..1232, 1088..1600, -40)
            with frame 105 in its east wall, the pit (576..1056, floor -200)
            with a stair down, the ledge (576..704, 1280..1472, -56), the store
            behind a pressure door in the pit's north wall (NOW only: key 2).
            The valve THEN (open at the start): NOW the pit stands full to -72.
  goods bay east of the corridor (1568..2160, 1088..1536, -40), frame 108 in
            its north wall; the gallery (2032..2160, 56) along its east wall,
            RED in the cage at its north end (y 1440..1536: wire mesh, THEN
            its gate shut and padlocked, NOW the leaf gone and the mesh torn).
            The belt THEN (standing at the start): NOW the hatch
            stair down to the bay cellar (the super shotgun, GREEN) is open;
            running, a heap of crates climbs to the gallery.
  optics    north of the corridor (1152..1664, 2320..2832, -40), frame 106 in
            its south wall. The beam THEN (at C at the start): NOW a burnt hole
            in wall A, B or C, a closet behind each (A: BLUE; B: a secret; C:
            the rocket launcher).
  lobby     MAP11's lobby and cloakroom, 2560 east (2560..3584, 0..640),
            sealed at both times; RED's far side at both times, frame 110.
            THEN key 1 hangs on the porter's key board on the north wall
            behind the desk's west end, the street doors have evening light in
            their glass (and on the floor before them), and the board of honour
            hangs whole on the south wall east of them; NOW where the boards
            hung.
  goods lift  east of the corridor (1520..2352, 528..720, -40), its doorway in
            the pocket's stretch: a landing, the shaft (256 across, the car
            its whole floor), the dispatch office; north of the shaft's foot
            the stores (-200). THEN the car is ridden; NOW it stands where it
            was left, a bridge or an open shaft, and the stores' back stair
            climbs to the corridor (section 7b; a fourth cause, 14, beside the
            main chain: no frame).
Room doors NOW are Doom's (BIGDOOR2, USE); THEN the same doorways are the
institute's doors, locked for the night. The checks: src/zscript/map21.zs.
"""
import math

import ajarmap
import ajarthen
import ajarwater as W
import budget
import map_institute1 as I1
import post21                       # the security post and the corridor's first stretch: MAP25 lays them too
import stand21                      # the test frame's stand: MAP25 and MAP28 lay it too
import puzzle21
import heap21                       # the heap of crates in the goods bay
from ajarmap import RED, BLUE, GREEN, far_id
from ajarthen import Times, Part, NOW, THEN, THEN_ID, heights
from udmf import Map

m = Map()
import gfx_institute
m.align |= gfx_institute.ALIGNED            # MAP11's walls are laid by where they are

OFF = (0, 8192)
t = Times(m, off=OFF, at=(512, 32), old=True)     # the AjarThen thing, in the hall NOW; a door left hanging: the
                                                # old door rule (2026-11-28, "The two laws in MAP21, MAP22 and MAP24")

# --- the apparatus THEN, and where it stood NOW (tools/gfx_longrun.py, src/zscript/apparatus.zs) -----------------
# The look each group of parts wears: 1 Lamps and Reels, 2 Copper and Porcelain, 3 Glass and Mercury. Vadim's
# choice is written here; AJAR_APPARATUS=1, 2 or 3 sets every group to that look (the look board's builds).
import os
import gfx_longrun as GL
APPARATUS = dict(cabinets=1, racks=1, benches=1, tanks=1, pumps=1, belt=1, consoles=1, pictures=1, things=1, emitter=1)
if os.environ.get("AJAR_APPARATUS"):
    APPARATUS = dict.fromkeys(APPARATUS, int(os.environ["AJAR_APPARATUS"]))
m.align |= GL.ALIGNED
TROLLEY_T, TALL_T, SMALL_T, EMITTER_LOOK_T = 20195, 20196, 20197, 20198      # (apparatus.zs)


def ap(part, group):
    """A part's texture in its group's look."""
    return GL.name(part, APPARATUS[group])


def apparatus(x, y, kind, solid=False):
    """A piece of apparatus THEN, a sprite (a trolley, a tall piece, a small thing): in the things' look;
    solid only where it stands flush against a wall and nobody walks."""
    t.then.thing(x, y, kind, args=(APPARATUS["things"], int(solid)))


def bank_front(a, b, group="cabinets"):
    """THEN: a cabinet bank's front a-b (64s from a multiple of 64): each 64 its own cabinet, by where it is."""
    (x1, y1), (x2, y2) = a, b
    n = (abs(x2 - x1) + abs(y2 - y1)) // 64
    for k in range(n):
        p = (x1 + (x2 - x1) * k // n, y1 + (y2 - y1) * k // n)
        q = (x1 + (x2 - x1) * (k + 1) // n, y1 + (y2 - y1) * (k + 1) // n)
        t.then.cut(p, q)
        t.then.line(p, q, lower=f"AJUCB{APPARATUS[group]}{'ABCD'[(p[0] + p[1]) // 64 % 4]}")


def picture(a, b, out, kind, part, group="pictures"):
    """THEN: the wall piece a-b, seen looking `out`, shows gfx_longrun's picture `kind` on the wall `part`."""
    sh = I1._shift(t.then.P(a), t.then.P(b), out)
    look = APPARATUS[group] if kind in GL.HOME else 2                   # (the notice and the calendar: one of a kind)
    hang_raw(t.then, a, b, GL.picture_name(kind, look, part, sh))


apic = picture          # (sections 4 to 6 have a picture() of their own: there the apparatus's is apic())


def ghost(a, b, out, part, rects, stubs=None):
    """NOW: the wall piece a-b, seen looking `out`, shows where things stood or hung THEN: `rects` (x1, y1,
    x2, y2) in the piece's picture, y from the top of the 256 (furniture h high: (x1, 256 - h, x2, 256);
    a picture: GL.RECT[kind])."""
    sh = I1._shift(a, b, out)
    w = abs(a[0] - b[0]) + abs(a[1] - b[1])
    hang_raw(t.now, a, b, GL.ghost_name(part, w, rects, sh, stubs))


def hang_raw(c, a, b, tex):
    c.cut(a, b)
    c.line(a, b, mid=tex, exact=True)

EX, EV, LB, CK, CO, LA, AR, PU = (Part(p) for p in ("EX", "EV", "LB", "CK", "CO", "LA", "AR", "PU"))
FE, FL, FC, FA, FR, FP = (Part(p) for p in ("FE", "FL", "FC", "FA", "FR", "FP"))
KE, KL, KC, KA, KP = (Part(p) for p in ("KE", "KL", "KC", "KA", "KP"))
H = 256                                     # every room is this high over its floor (MAP11's walls)
LOW = -40                                   # the corridor's floor, and the rooms off it
STONE, STONE_FLAT = "TANROCK2", "RROCK09"   # Doom's stone, grown through the building NOW
DOOM_DOOR, TRACK = "BIGDOOR2", "DOORTRAK"   # Doom's room doors NOW

# tags and tids
BOLTS = 2100            # the vestibule's two bolted doors (ajarmap.bolted)
SHUTTER = 2101          # the brass shutter THEN (opened by the night keys)
BASIN, PDOOR, LAMP = 2110, 2111, 2112       # the cellar's pit (ajarwater), the store's pressure door, its lamps
HEAP = 2120             # the heap's sectors (the belt; tools/heap21.py)
HOLES = 2130            # optics' three holes (the beam)
BELT_TAG = 921          # THEN's belt (ajarmap.BELT_TAG + 21)
VALVE, BELT, BEAM = 11, 12, 13              # the causes' tids (then.zs, map21.zs)
CAR_CAUSE, CAR = 14, 2150                   # the goods lift: its cause, the car's sectors (section 7b)
DESK = 2140             # the desk (AjarLongRunDesk, map21.zs)
LOCKED = 2141           # THEN's room doors: "Locked for the night." (AjarThenLocked)
DESK_T = 20187
KEYS, KEYS_T = 2142, 20585                  # the night keys' box by the brass shutter THEN (AjarNightKeys, map21.zs)

ZOMBIE, SERGEANT, IMP, DEMON, SPECTRE = 3004, 9, 3001, 3002, 58
CHAINGUNNER, KNIGHT, BARON, REVENANT, SOUL, CACO, MANCUBUS, ARACH = 65, 69, 3003, 66, 3006, 3005, 67, 68


fit, look, box = post21.fit, post21.look, post21.box     # (ajarmap.fitted for one copy; a room's look; a box in it)


def pillar(side, floor=0):                  # to the ceiling: the machine, a tank, a pillar
    return dict(floor=floor + H, side=Part(side))


def hang(c, a, b, part):
    """The wall piece a-b shows MAP11's picture `part` in the copy's look."""
    c.cut(a, b)
    c.line(a, b, mid=Part(part), exact=True)


def stone(c, a, b):
    """NOW: Doom's stone where the institute had a way (a wall piece)."""
    c.cut(a, b)
    c.line(a, b, mid=STONE, exact=True)


OVER = dict(dontpegtop=True)    # the wall over a way through: laid from the ceiling, as the wall beside it
# (PLAN.md, "MAP21: the pocket is the corridor": an upper texture is laid from the way's head unless it is
# upper-unpegged, so MAP11's 256-high walls stood 96 out of line over every frame, far side and opening;
# map_institute1.over() has always unpegged them)


def frame(a, b, out, n, wall, floor=0, clock=None, **k):
    """A twinned frame; the wall over its mouth is the room's, in line with
    the wall beside it. `clock`: the copies where it takes only the clocked
    door."""
    if clock:
        t.clock_frame(a, b, out, n, floor, when=clock, **k)
    else:
        t.frame(a, b, out, n, floor, **k)
    t.line(a, b, upper=wall, **OVER)


def sign(c, a, b, out, part, words, oh):
    """MAP11's plate with `words` over the way a-b, seen looking `out`, in the
    copy's look (map_institute1.SIGNS: gfx_institute draws it)."""
    w = abs(a[0] - b[0]) + abs(a[1] - b[1])
    key = (c.look, part, words, I1._shift(c.P(a), c.P(b), out), w, oh)
    c.line(a, b, upper=I1.SIGNS.setdefault(key, f"AJIS{c.look}{len(I1.SIGNS):02d}"), exact=True, **OVER)


def room_door(a, b, out, floor, wall_near, wall_far, name, *, thick=64):
    """A room door in a wall `thick` deep; a-b its mouth on the corridor's
    side, `out` into the room. NOW Doom's: a door sector between two jamb
    strips, USE opens it (Door_Raise), monsters too. THEN no way through:
    from inside the room the institute's door, shut, "Locked for the
    night." (AjarThenLocked), and the same door on the corridor's wall
    beyond the night grille, `name` over it; declare the rooms first.
    Over it inside the room, at both times, the same plate: CORRIDOR (THEN
    on the door's face, NOW over Doom's door); NOW `name` over it on the
    corridor's side."""
    def p(q, d):
        return (q[0] + out[0] * d, q[1] + out[1] * d)
    n = t.now
    a1, b1, a2, b2, a3, b3 = p(a, 16), p(b, 16), p(a, thick - 16), p(b, thick - 16), p(a, thick), p(b, thick)
    n.sector([a, b, b1, a1], floor=floor, ceil=floor + 96, wall=wall_near, ftex="FLAT20", ctex="FLAT20", light=140)
    n.sector([a2, b2, b3, a3], floor=floor, ceil=floor + 96, wall=wall_far, ftex="FLAT20", ctex="FLAT20", light=140)
    d = n.sector([a1, b1, b2, a2], floor=floor, ceil=floor, wall=DOOM_DOOR, ftex="FLAT20", ctex="FLAT20", light=140)
    for q1, q2 in ((a1, b1), (a2, b2)):
        n.line(q1, q2, back=d, special=12, args=(0, 32, 150), playeruse=True, monsteruse=True, repeatspecial=True)
    for q1, q2 in ((a, a3), (b, b3)):
        n.line(q1, q2, mid=TRACK, dontpegbottom=True)
    sign(n, a, b, out, wall_near, name, 96)
    sign(n, a3, b3, (-out[0], -out[1]), wall_far, "CORRIDOR", 96)
    th = t.then                                     # THEN: the door's face on the room's wall
    key = (th.look, wall_far, I1._shift(th.P(a3), th.P(b3), (-out[0], -out[1])), "", "CORRIDOR")
    th.cut(a3, b3)
    th.line(a3, b3, mid=I1.FACES.setdefault(key, f"AJID{th.look}{len(I1.FACES):02d}"), special=130, args=(LOCKED,),
            playeruse=True, repeatspecial=True, exact=True)
    # ... and on the corridor's wall, seen through the night grille: the same door shut, `name` over it (nobody
    # comes here; the wall between is solid, as NOW's walls are where the door is not)
    key = (th.look, wall_near, I1._shift(th.P(a), th.P(b), out), "", name)
    th.cut(a, b)
    th.line(a, b, mid=I1.FACES.setdefault(key, f"AJID{th.look}{len(I1.FACES):02d}"), special=130, args=(LOCKED,),
            playeruse=True, repeatspecial=True, exact=True)


# =================================================================================================
# 1. THE MACHINE HALL (the start)
# =================================================================================================
HALL = look(EX, FE, KE)
MACHINE = [((384, 320, 480, 448), pillar("MC")), ((544, 320, 640, 448), pillar("MC")),
           ((480, 384, 544, 448), pillar("MC")), ((480, 320, 544, 384), None),      # 101's recess in its south face (NOW)
           ((384, 256, 464, 320), pillar("MC")), ((560, 256, 640, 320), pillar("MC"))]   # its wings, either side of 101
# the desk it is run from, south of it on a dais: through 101 the other time's desk and machine are in view
DAIS = ((416, 112, 608, 208), dict(floor=8, side=Part("B4"), ftex=Part("FA")))
DESK_BOX = ((464, 144, 560, 176), box(40, "DT", "DS", floor=8))
# THEN the apparatus: two banks of cabinets against the west and east walls in the north half, two low consoles in
# the south half, cable ducts in the floor from the machine to the banks and from the dais to the machine (at both
# times: NOW their covers are gone). NOW the banks' and consoles' footprints, and on the walls where they stood.
BANKS = [(0, 448, 64, 704), (960, 448, 1024, 704)]                              # 128 high
CONSOLES = [(64, 128, 128, 256), (896, 128, 960, 256)]                          # 48 high
# THEN the machine's own shutter is down over its frame's mouth, all level: the look MAP25 has before the desk's keys
# (tools/map_opendoor_machine.py SHUTTER, SHUTTER_TEX: held to its numbers in section 8) and MAP28 on the 13th; behind
# it the machine's body, no frame. NOW the frame stands empty and takes no door (CLOCK_SHUT).
MACHINE_SHUTTER, MACHINE_SHUTTER_TEX = (480, 312, 544, 320), "AJMHSH2"
# The test frame 102 / 122 (Vadim, 2026-12-23; PLAN.md, "MAP21: the forty-year door in a test frame, a rough version"):
# free-standing on the hall's west floor, the clocked door's alone at both times; the Institute took the door off the
# town bus on the 14th and hung it here. Its body: tools/stand21.py, which MAP25 and MAP28 lay as well.
DUCTS = [(0, 416, 384, 448), (640, 416, 1024, 448), (416, 208, 448, 256), (576, 208, 608, 256)]
for c in t.copies:
    if c.then:
        furn = [(r, dict(floor=128, ftex=ap("CT", "cabinets"), side=ap("CS", "cabinets"))) for r in BANKS]
        furn += [(r, dict(floor=48, ftex=ap("CK", "consoles"), side=ap("CN", "consoles"))) for r in CONSOLES]
    else:
        furn = [(r, dict(ftex="AJIFE2")) for r in BANKS + CONSOLES]
    furn += [(r, dict(ftex="AJUDU3" if c.now else "AJUDU2")) for r in DUCTS]
    furn += stand21.stand(c.now)
    if c.then:
        furn += [((480, 320, 544, 384), pillar("MC")), (MACHINE_SHUTTER, dict(floor=96, side=MACHINE_SHUTTER_TEX)),
                 post21.key_box_feature()]
    fit(c, (0, 0, 1024, 768), MACHINE + [DAIS, DESK_BOX] + furn, **HALL, **(dict(light=176) if c.then else {}))
    hang(c, (640, 0), (768, 0), "NB")                                           # the clock: going THEN, stopped NOW
bank_front((64, 448), (64, 704))
bank_front((960, 704), (960, 448))
BANK_GHOST = [(0, 128, 256, 256)]
ghost((0, 448), (0, 704), (-1, 0), "EX", BANK_GHOST, (2,))
ghost((1024, 448), (1024, 704), (1, 0), "EX", BANK_GHOST, (1,))
# by the doorway to the vestibule, where the player leaving the hall passes them: the notice and the calendar THEN;
# NOW the notice's ghost and the calendar's same page, yellowed
picture((1024, 256), (1024, 320), (1, 0), "NT", "EX")
ghost((1024, 256), (1024, 320), (1, 0), "EX", [GL.RECT["NT"]])
picture((1024, 416), (1024, 448), (1, 0), "CL", "EX")
hang_raw(t.now, (1024, 416), (1024, 448), GL.picture_name("CL", 3, "EX", I1._shift((1024, 416), (1024, 448), (1, 0))))
picture((576, 768), (704, 768), (0, 1), "SC", "EX")                            # the machine's schematic, THEN (NOW: stone)
apparatus(288, 736, TALL_T, solid=True)                                         # two tall pieces against the north wall,
apparatus(736, 736, TALL_T, solid=True)                                         # either side of the night room's wall
apparatus(168, 584, TROLLEY_T)                                                  # a trolley left by the west bank
apparatus(548, 158, SMALL_T)                                                    # on the desk
# the machine's frame, NOW alone and with no twin: it takes no door in this level (then.zs, ClockedRefuses)
t.now.frame((480, 320), (544, 320), (0, 1), 101, twin=False, only=ajarthen.CLOCK_SHUT, trim=ajarthen.CLOCK_TRIM)
# the test frame: the portal pair, and the faces over its mouth up to the ceiling (THEN the plate and the paper tag)
t.clock_frame(*stand21.MOUTH, 102, stub=stand21.TF_STUB)
for c in t.copies:
    stand21.faces(c, old=c.now)
post21.key_box(t.then, KEYS)
t.then.thing(440, 736, KEYS_T, id=KEYS)
# the machine's faces (PLAN.md, "MAP21: the machine's faces"): each one picture at the face's width, laid from the
# face's start over every piece the hall's cells cut it into (exact="lower"); THEN look 1, NOW the same dead
# (gfx_longrun, AJUM<face>1 and AJUX<face>1: look 1's machine in every look of the apparatus). The face a-b,
# a its left end for one looking at it: the north face, the west (the wing's side and the body's in one plane),
# the east; the wings' south faces, their inner faces in the alcove, the body's south face beside 101's mouth.
MACHINE_FACES = [((640, 448), (384, 448), "N"), ((384, 448), (384, 256), "W"), ((640, 256), (640, 448), "E"),
                 ((384, 256), (464, 256), "A"), ((560, 256), (640, 256), "B"),
                 ((464, 256), (464, 320), "I"), ((560, 320), (560, 256), "J"),
                 ((464, 320), (480, 320), "K"), ((544, 320), (560, 320), "L")]
MACHINE_LIT = 140       # NOW the faces' own light (the hall is 120): the dead machine is to read across the hall
for c in t.copies:
    lit = dict(lit=MACHINE_LIT) if c.now else {}
    for a, b, face in MACHINE_FACES:
        c.line(a, b, lower=GL.mach_name(face, c.now), exact="lower", **lit)
    if c.then:              # the machine's face over its shutter, and the shutter
        c.line((480, 320), (544, 320), lower=GL.mach_name("O"), exact="lower")
        c.line((480, 312), (544, 312), lower=MACHINE_SHUTTER_TEX, dontpegbottom=True)
        continue
    c.line((480, 320), (544, 320), upper=GL.mach_name("O", c.now))             # over 101's mouth, to the ceiling
    for x in (480, 544):    # 101's sides: the recess runs into the machine's pillars, whose face they showed; the
        c.line((x, 320), (x, 336), lower=ajarthen.CLOCK_TRIM[0], dontpegbottom=True)    # trim, as in a wall
t.clocked(256, 332, 90, frame=102)                             # found hung in the test frame
t.line((480, 176), (544, 176), special=130, args=(DESK,), playeruse=True, playeruseback=True, repeatspecial=True,   # its panel faces the machine
       now=dict(lower="AJTHK3"), then=dict(lower="AJTHK2"))
t.now.thing(512, 192, DESK_T, id=DESK)                                         # one desk thing: it tells the times apart
hang(t.then, (64, 768), (192, 768), "CP")                                       # the desk's old controls; a warning
hang(t.then, (832, 768), (896, 768), "WS")
# north wall: THEN the brass shutter and the night room; NOW Doom's stone (all of it)
post21.north_shutter(t.then, id=SHUTTER)
# The way out is built by the player (Vadim, 2026-11-26: "I also don't like that exit is ready again. Let's
# make me build it"). THEN the night room behind the shutter: GREEN's far side (its copy THEN, far_id + THEN_ID)
# in its west end, the brass frame HOME in its east end (a THEN frame with no twin): plain brass, it takes any door
# since 2026-12-10 and only GREEN makes the way out (PLAN.md, "The way out's brass frame takes any door"; until then
# GREEN's alone, inlaid with green). NOW the same room on the same spot, dead: dark, no candelabra, GREEN's far side
# (its own id) in its west end, Doom's stone where the brass frame is THEN; no way in or out but GREEN.
NIGHT = (352, 784)
ajarmap.way_home(m, *t.then.P(NIGHT), GREEN, far=far_id(GREEN) + THEN_ID)
ajarmap.room(m, [352, 672], [784, 880, 944, 1040], lambda i, j: j == 1, ceil=160, light=70, wall="AJXW2",
             ftex="AJXG2", rug="AJXR2", ctex="AJXC2", floor=0)
ajarmap.recess(m, (352, 880), (352, 944), (-1, 0), 0, far_id(GREEN), far_id(GREEN) + THEN_ID, far_colour=GREEN)
stone(t.now, (672, 880), (672, 944))
# over GREEN's far side (both times) and HOME (THEN) the night room's wall goes on, laid as the wall beside it
# (ajarmap's night room shows the doorway's trim there, from the way's head up: a column to the ceiling)
for c in t.copies:
    c.line((352, 880), (352, 944), upper="AJXW2", **OVER)
t.then.line((672, 880), (672, 944), upper="AJXW2", **OVER)
for x0, x1 in ((0, 384), (384, 640), (640, 1024)):
    t.now.line((x0, 768), (x1, 768), mid=STONE)
t.now.cut((384, 768), (640, 768))
# the start: MAP20's sluice in the south wall, shut behind the player (NOW)
t.now.sector([(480, -16), (480, 0), (544, 0), (544, -16)], floor=0, ceil=0, wall="AJSHUT", ftex="AJTRIMF",
             ctex="AJTRIMF", light=120)
m.thing(512, 64, 1, angle=90)
# the hall NOW: Doom's lamps
for x, y in ((96, 96), (928, 96), (96, 672), (928, 672)):
    t.now.thing(x, y, 2028)                                                      # floor lamps
# --- the doorway to the vestibule: THEN open; NOW bolted on the vestibule's side
t.then.opening((1024, 352), (1024, 416), (1, 0))
t.then.line((1024, 352), (1024, 416), upper=EX, **OVER)                       # the walls go on over it
t.then.line((1040, 352), (1040, 416), upper=AR, **OVER)
ajarmap.bolted(m, (1024, 352), (1024, 416), (1, 0), 0, BOLTS)

# =================================================================================================
# 2. THE VESTIBULE
# =================================================================================================
VEST = post21.vest()
BOOTH = post21.BOOTH                        # the pass office THEN, against the south wall; NOW its footprint
fit(t.now, (1040, 224, 1296, 544), [((1232, 272, 1264, 336), dict(floor=-20, side=Part("SR"))),
                                    ((1264, 272, 1296, 336), dict(floor=-40, side=Part("SR"))),
                                    ((1104, 432, 1200, 496), dict(ftex="AJIFR2")),    # the porter's desk's footprint
                                    (BOOTH, dict(ftex="AJIFR2"))], **VEST)
t.now.line((1232, 272), (1232, 336), lower=Part("SR"))                          # the top rise, as the lower one
post21.post(t.then)                         # the porter's desk, the turnstile's step; the booth's footprint left out
# (the turnstile's step: down 16 before the squeeze, whose ceiling (-20 + 64) leaves 60 over it; 56 over the
# vestibule's floor would not let the player in)
t.far((1136, 224), (1200, 224), (0, -1), BLUE)                                 # BLUE's far side, NOW and THEN
t.line((1136, 224), (1200, 224), upper=AR, **OVER)
# THEN the pass office, around BLUE's far side: locked for the night, solid below and glazed above (nothing
# passes), PASSES over it; inside, the megasphere, and its floor is a secret (the lobby NOW no longer). Reached only through
# BLUE hung in a frame THEN, left only back through it (region boothT).
post21.booth(t.then, sign, special=1024)                                        # where BLUE lets one in: the secret
t.then.thing(1168, 256, 83)                                                     # the megasphere, seen over the counter
ajarmap.unbolt(m, (1136, 224), (1200, 224), BOLTS)                              # arriving draws both bolts
ajarmap.bolted(m, (1312, 272), (1312, 336), (-1, 0), LOW, BOLTS)               # to the corridor (NOW)
# THEN: the goods edge (out with a door, never in) and the turnstile (empty hands, both ways)
post21.goods_edge(t.then)
post21.turnstile(m, t.then)
# THEN the pass and key board behind the porter's desk, the notice by the turnstile, a small thing on the desk;
# NOW where they hung (the south wall's strip is the pass office's: nothing of the apparatus there)
for a, b, out, kind, part in post21.POST_PICTURES:
    picture(a, b, out, kind, part)
    ghost(a, b, out, part, [GL.RECT[kind]])
apparatus(*post21.SMALL_AT, SMALL_T)

# =================================================================================================
# 3. THE CORRIDOR (NOW) / THE POCKET (THEN)
# =================================================================================================
# The pocket THEN is the corridor's first stretch (PLAN.md, "MAP21: the pocket is the corridor"): THEN the
# corridor goes on beyond the night grille, at night (scenery: the grille stops everything, and its rooms'
# doors are shut); NOW the grille's wreck stands on the same line, and the turnstile's opening is there, choked.
CORR = post21.corr()
GRILLE = post21.GRILLE
POCKET_NOW = 136                # NOW the first stretch is lighter than the rest (104): through 123 THEN the clock
                                # and the turnstile's wreck opposite 103 are made out
FLOOR_BARS = [((1344, 576, 1408, 640), "AJ21GB1"), ((1408, 640, 1472, 704), "AJ21GB2")]   # NOW: bars lying there
fit(t.now, (1312, 160, 1504, 640), [(r, dict(ftex=f)) for r, f in FLOOR_BARS if r[1] < 640], **CORR, light=POCKET_NOW)
fit(t.now, (1312, 640, 1504, 2256), [(r, dict(ftex=f)) for r, f in FLOOR_BARS if r[1] >= 640], **CORR, light=104)
# its wreck: stubs, nothing in the way; one picture across the corridor, laid on each piece of the line where it
# lies (exact): the floor's bars cut the line at 1344, 1408 and 1472, and each piece had begun the picture again,
# so that the stubs set in the west wall hung in the air across the corridor (Vadim, 2026-12-16, image13)
t.now.line(*GRILLE, mid="AJ21GRW", midboth=True, exact=True)
post21.stretch(t.then)
post21.night(t.then, 2256)          # beyond the grille THEN: dim, the tubes out, a night lamp's pool every 256
post21.grille(t.then)
post21.no_doors(t.then, sign)
post21.turnstile_back(t.then)                                                   # the turnstile, opposite 123
# NOW the turnstile's opening: Doom's stone in it, the turnstile's bent bars across it (12 deep, not 16: the
# vestibule's wall is at 1296, and NOW nothing joins them but the bolted door)
t.now.room((1300, 448, 1312, 496), floor=-24, ceil=44, wall=STONE, ftex=STONE_FLAT, ctex="AJTRIMF", side=STONE,
           light=POCKET_NOW)
t.now.line((1312, 448), (1312, 496), mid="AJ21TRW", blocking=True, blockeverything=True, dontpegbottom=True,
           upper=CO, **OVER)
for c in t.copies:
    hang(c, *post21.CLOCK, "NB")                                                # the clock in the pocket's stretch
picture(*post21.NEWSPAPER)                                                      # THEN a wall newspaper; NOW its ghost
ghost(*post21.NEWSPAPER[:3], "CO", [GL.RECT["WN"]])
apparatus(*post21.TROLLEY_AT, TROLLEY_T)                                        # a trolley parked in the corner
frame((1504, 448), (1504, 512), (1, 0), 103, CO, LOW, clock=(NOW,))
frame((1344, 160), (1408, 160), (0, -1), 104, CO, LOW, clock=(NOW,))         # the stretch's south end: NOW the clocked
# door's alone, as 103 (THEN any door's): the two laws, 2026-11-28 (PLAN.md, "The two laws in MAP21, MAP22 and MAP24")

# =================================================================================================
# 4. THE CELLAR (the valve: undo a cause)
# =================================================================================================
# --- THE CAUSES MADE READABLE (PLAN.md, "MAP21: the causes made readable"), sections 4 to 6: THEN the
# device does the thing, small; NOW its wreck is at the same spot and the result where it was putting
# it; the frame faces the spot that changes, the lever is on the frame's own wall beside it, the
# target(s) at the device opposite. Over each lever, at both times, a name plate. The pictures asked
# for here are drawn by tools/gfx_then.py (make_longrun); the things are map21.zs's.
GOODS_T, WRECK_T, STREAM_T, RUMBLE_T = 20188, 20189, 20191, 20192
PICTURES = {}       # (kind, look, part, shift, words): texture name, for gfx_then.make_longrun


def picture(c, kind, part, a, b, out, words=""):
    """A picture of `kind` (gfx_then.make_longrun: L a live lever THEN, D a dead one NOW, F the shut
    goods-in flap, P the pipe, B the plan board, S a wall's letter over where the beam strikes it) on the
    copy's wall `part` for the wall piece a-b seen looking `out`, its wall laid as the wall around it is."""
    key = (kind, c.look, part, I1._shift(c.P(a), c.P(b), out), words)
    return PICTURES.setdefault(key, f"AJ21{kind}{len(PICTURES):02d}")


def lever_plate(a, b, out, cause, words, part):
    """The cause's lever on the wall piece a-b (seen looking `out`), with a plate `words` over it."""
    t.lever(a, b, cause, tex={NOW: picture(t.now, "D", part, a, b, out, words),
                              THEN: picture(t.then, "L", part, a, b, out, words)})


PIT, WATER, LEDGE = -200, -72, -56
STEPS = [(1056 - 32 * (i + 1), LOW + (PIT - LOW) * (i + 1) // 7) for i in range(7)]       # x of each step's west edge, its floor
# (the stair is one built thing: its fronts, the landing's too, MAP11's step front SR and its treads GT; its north side,
# seen from the pit, a picture for each step's own height with the slabs' joints measured from the pit's floor,
# gfx_longrun.stair_flank. Vadim, 2026-12-25: "stairs side is badly drawn"; until then the lab bench's cupboards)
CELLAR = look(LA, FA, KA, LOW)
TANKS = [(672, 1104, 736, 1168), (864, 1520, 928, 1584), (736, 1520, 800, 1584)]     # 64 square, 256 high (TK)
PUMP = (576, 1104, 672, 1168)                       # the valve's pump, under its pipe run, west of its tank
CELLAR_CONSOLE = (1136, 1552, 1232, 1600)           # on the landing, against its north wall
# The pipe (PLAN.md, "MAP21: the pipe is real"): a round downpipe, an octagon 24 across standing 4 clear of the
# pit's west wall, solid from the room's ceiling down to its open mouth at MOUTH; its floor is the pit's (NOW the
# water stands in it too). Its cell of fit's grid (PIPE_CELL: plain pit, its edges already lines of the grid) is
# left out of fit and laid by hand, so that no new line runs across the room: the pit round the pipe is two pieces
# that meet the cell's edges only at its corners and, under the pipe, at its south edge (pit beside pit); the west
# wall's picture, the ledge's face and frame 105 stay cut as they were.
MOUTH, PIPE_AT, PIPE_CELL = -16, (592, 1248), (576, 1184, 672, 1280)
PIPE_RING = ajarmap.octagon(580, 1236, 604, 1260, 7)
PIPE_FACES = {}     # a pipe's line (its world ends, a frozenset) -> its copy's centre: pipe_hook lays the faces round


def pipe_cell(c, pit):
    """The pipe's cell in the copy c, `pit` what fit gives the plain pit there."""
    x1, y1, x2, y2 = PIPE_CELL
    ring = PIPE_RING
    (a, b) = (587, 597)                                         # the pipe's south face is (a, 1236)-(b, 1236)
    rest = ring[ring.index((b, 1236)):] + ring[:ring.index((a, 1236)) + 1]      # round it from b to a by the north
    c.sector([(x1, y1), (x1, y2), (x2, y2), (x2, y1), (b, y1)] + rest + [(a, y1)], **pit)
    c.sector([(a, y1), (a, 1236), (b, 1236), (b, y1)], **pit)  # under the pipe, down to the cell's south edge
    c.sector(ring, **dict(pit, ceil=MOUTH, ctex=f"AJ21PM{c.look}"))
    for p, q in zip(ring, ring[1:] + ring[:1]):
        c.line(p, q, upper=f"AJ21PF{c.look}")
        PIPE_FACES[frozenset((c.P(p), c.P(q)))] = c.P(PIPE_AT)


def pipe_hook(ld, sides, a, b, si, other, given, before=m.line_hook):
    """The pipe's faces: one texture round the pipe (AJ21PFn, 80 wide, 10 a face, counter-clockwise from the face
    toward the room, east), each face's side toward the pit at its place in it; no fake contrast (the texture is
    shaded round)."""
    if before:
        before(ld, sides, a, b, si, other, given)
    centre = PIPE_FACES.get(frozenset((a, b)))
    if centre is None:
        return
    for key, start in (("sidefront", a), ("sideback", b)):
        sd = sides[ld[key]]
        if m.sectors[sd["sector"]]["ceil"] == MOUTH:            # the pipe's own side: never seen
            continue
        k = round((math.degrees(math.atan2(start[1] - centre[1], start[0] - centre[0])) + 22.5) / 45) % 8
        if k:
            sd["offsetx_top"] = float(10 * k)
        sd["nofakecontrast"] = True


m.line_hook = pipe_hook
for c in t.copies:
    tag = dict(id=BASIN) if c.now else {}
    feats = [((576, 1088, 1056, 1600), dict(floor=PIT, ftex=Part("FP"), **tag)),
             ((576, 1280, 704, 1472), dict(floor=LEDGE, side="AJULF3" if c.now else "AJULF2", ftex=Part("FA"), **tag))]
    feats += [((x, 1088, x + 32, 1184), dict(floor=f, side=Part("SR"), ftex=Part("GT" if f > PIT else "FP"), **tag))
              for x, f in STEPS]
    if c.then:                                                                      # THEN: tanks in the dry pit
        feats += [(r, dict(floor=PIT + 256, ftex=ap("TT", "tanks"), side=ap("TK", "tanks"))) for r in TANKS]
        feats += [(PUMP, dict(floor=PIT + 48, ftex=ap("PT", "pumps"), side=ap("PM", "pumps"))),
                  (CELLAR_CONSOLE, dict(floor=LOW + 48, ftex=ap("CK", "consoles"), side=ap("CN", "consoles")))]
    else:                                                                           # NOW: where they stood
        feats += [(r, dict(ftex="AJIFP2")) for r in TANKS + [PUMP]]
        feats += [(CELLAR_CONSOLE, dict(ftex="AJIFA2"))]
    fit(c, (576, 1088, 1232, 1600), feats + [(PIPE_CELL, None)], **CELLAR)
    pipe_cell(c, dict(CELLAR, **feats[0][1]))                   # the cell is plain pit (what fit gave it)
    for x, f in STEPS:
        if f > PIT:
            m.align.add(GL.flank_name(c.look, f - PIT))
            c.line((x, 1184), (x + 32, 1184), lower=GL.flank_name(c.look, f - PIT))
    c.line((1056, 1088), (1056, 1184), lower=Part("SR"))        # the last rise, up to the landing
room_door((1312, 1440), (1312, 1504), (-1, 0), LOW, CO, LA, "CELLAR", thick=80)
frame((1232, 1248), (1232, 1312), (1, 0), 105, LA, LOW)
# the store (NOW): behind a pressure door in the pit's north wall; it cannot see 105
t.now.room((608, 1632, 736, 1760), floor=PIT, ceil=PIT + 128, wall=LA, ftex=FP, ctex=KA, light=96)
W.pressure_door(m, (640, 1600), (704, 1600), (0, 1), PIT, PDOOR, (BASIN, 0), LAMP,
                look=dict(wall="SPCDOOR1", ftex="FLAT20", ctex="FLAT20"), strip=dict(wall="SUPPORT2", ftex="FLAT20"))
ajarmap.key(m, 2, 672, 1712)
W.basin(m, BASIN, 480 * 512, LOW, floor=PIT, at=(800, 1350))
W.rate(m, 900, 1350, 0, 0, W.FLOAT)                                             # the player floats up when idle in it
t.cause(1144, 1500, VALVE, 2, basin=BASIN, depth=WATER - PIT, start=1)           # 0 shut (dry), 1 open (full): found open
lever_plate((1232, 1328), (1232, 1392), (1, 0), VALVE, "VALVE", LA)             # on the landing's east wall, beside 105
t.target(588, 1376, VALVE, z=44)                                                # on the ledge, across the pit: 105 sees it
apic((576, 1312), (576, 1440), (-1, 0), "GB", "LA", group="pumps")              # the valve's gauges, over the target
ghost((576, 1312), (576, 1440), (-1, 0), "LA", [GL.RECT["GB"]])                 # (NOW where they hung)
apic((1072, 1600), (1136, 1600), (0, 1), "PP", "LA")                            # on the landing: a pipe run THEN,
ghost((1072, 1600), (1136, 1600), (0, 1), "LA", [GL.RECT["PP"]])                # its ghost NOW; the console's ghost
ghost((1136, 1600), (1232, 1600), (0, 1), "LA", [(0, 208, 96, 256)], (2,))
# the pipe (PIPE_RING, above), just south of the ledge, at both times: its mouth at MOUTH, over NOW's water;
# on the west wall behind it, the plates that hold it (a picture, "P"). Open, a thin stream falls from its
# bore: THEN to the pit's floor (a wet patch there), NOW onto the water; shut, the pipe is dry (AjarStream,
# map21.zs, shown by the valve's setting at once)
PIPE = ((576, 1216), (576, 1280))
for c in t.copies:
    c.cut(*PIPE)
    c.line(*PIPE, mid=picture(c, "P", LA, *PIPE, (-1, 0)), exact=True)
    c.thing(*PIPE_AT, STREAM_T, args=(VALVE, 1, MOUTH - PIT, BASIN if c.now else 0))
for c in t.copies:
    hang(c, (1088, 1088), (1216, 1088), "NB")                                   # the clock on the landing

# =================================================================================================
# 5. THE GOODS BAY (the belt: make a cause)
# =================================================================================================
BAY = look(AR, FR, KA, LOW)
UP_ = 56                                                                         # the gallery
RACKS = [(1616, 1376, 1696, 1440), (1760, 1376, 1840, 1440)]
MOTOR = (1568, 1216, 1632, 1264)                    # THEN the belt's motor, at the flap's end, north of the belt
BAY_CONSOLE = (1760, 1488, 1840, 1536)              # THEN a console against the north wall, west of the lever
# The heap NOW: a pile of crates over the hatch and round its foot while the belt has run, the hatch's three steps
# down to the cellar while it has not (tools/heap21.py; Vadim, 2026-12-16, image1: until then three straight
# terraces of equal boxes, HEAP_STEPS = [(1840, -64, -16), (1904, -88, 8), (1968, -112, 32)], x, standing, running)
HEAPED = heap21.Heap()
assert (heap21.LOW, heap21.GALLERY) == (LOW, UP_), "the heap's model: the bay's floor and the gallery's"
assert not HEAPED.check(), HEAPED.check()
for _name, _states in (("CLIMB_WEST", (True,)), ("CLIMB_NORTH", (True,)), ("ROUND_FOOT", (True, False))):
    for _run in _states:
        _ok, _, _bad = heap21.walk_ok(HEAPED, getattr(heap21, _name), _run)
        assert _ok, (_name, _run, _bad)
    # (the test walks them: map21.zs, MODE=44, the same points)
    _zs = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "zscript", "map21.zs")).read()
    _pts = [v for p in getattr(heap21, _name) for v in p]
    assert f"static const double {_name}[] = {{ {', '.join(str(v) for v in _pts)} }};" in _zs, f"map21.zs's {_name}"
# The belt, at both times: out of the goods-in flap in the west wall, east along the south side to the hatch
# (the heap's footprint). THEN it runs and crates ride it into the hatch, an open hole, railed (players may
# not cross its rail, monsters not its north side; crates drop through), dark inside; new ones come out of the flap
# (AjarGoodsIn, map21.zs). NOW the same belt, rusted and still; the flap shut; the crates that stood on it
# THEN stand on it in dust while it never ran; the hatch is the stair down or under the heap.
FLAP, BELT_END, HATCH = 1520, 1840, (1840, 1088, 2032, 1216)        # the goods-in alcove THEN is FLAP..1568
assert HATCH == heap21.HATCH and BELT_END == heap21.REGION[0]
HATCH_FLOOR = LOW - 128
BELT_SPEED = 2          # units a tic: a crate takes about 4 s from the flap to the hatch (MODE=4 measures it)
# RED's cage (PLAN.md, "MAP21: the lobby and the gallery THEN as designed"): the gallery's north end, its own floor of
# tread plate; wire mesh 96 high on the gallery's floor along its edge over the bay (x 2032) and across the gallery
# (y 1440) either side of the gate's opening (2064..2128). The mesh stops players and monsters, not shots, and is seen
# through. THEN clean, the gate shut and padlocked (nobody comes onto the gallery THEN); NOW rusted, sagging, torn in
# a corner, the gate's leaf gone, its hinges left on the post: the player walks in and takes RED.
CAGE = (2032, 1440, 2160, 1536)
CAGE_GATE = ((2064, 1440), (2128, 1440))
MESH = dict(midboth=True, blocking=True, dontpegbottom=True, floorpeg=True, exact=True)
MESH_INSIDE = {}            # a mesh texture as seen from outside the cage: the same mirrored, for the side within it
for c in t.copies:
    feats = [((2032, 1088, 2160, 1536), dict(floor=UP_, side=Part("B6"), ftex=Part("FA")))]
    feats += [(CAGE, dict(floor=UP_, side=Part("B6"), ftex=Part("PT"), d_cage=True))]
    feats += [((1568, 1120, BELT_END, 1216), None)]                                 # the belt's band
    if c.now:
        feats += [(heap21.REGION, None)]                                            # the heap's: laid below
        feats += [(r, dict(ftex="AJIFR2")) for r in RACKS + [MOTOR, BAY_CONSOLE]]  # where the apparatus stood
    else:
        feats += [(HATCH, None)]
        feats += [(r, dict(floor=LOW + 96, ftex=ap("RT", "racks"), side=ap("RS", "racks"))) for r in RACKS]
        feats += [(MOTOR, dict(floor=LOW + 48, ftex=ap("BT", "belt"), side=ap("BM", "belt"))),
                  (BAY_CONSOLE, dict(floor=LOW + 48, ftex=ap("CK", "consoles"), side=ap("CN", "consoles")))]
    fit(c, (1568, 1088, 2160, 1536), feats, **BAY)
    if c.now:
        HEAPED.lay(c, HEAP, **BAY).hook(m)
    first = len(m.sectors)
    ajarmap.belt(m, c.P((1568, 1168)), c.P((BELT_END, 1168)), BELT_TAG if c.then else 0, floor=LOW, scroll=False,
                 light=c.light)
    for sec in m.sectors[first:]:                                               # under the room's own ceiling
        sec.update(ceil=LOW + H, ctex=c.tex(KA), wall=c.tex(AR))
        bed = sec["ftex"] == "FLAT20"
        if c.now:                                                               # rusted and still
            sec.update(ftex="AJ21BT3" if bed else "AJ21CT3", side="AJ21CS3")
        else:                                                                   # THEN new: the apparatus's belt
            sec.update(ftex=ap("BB" if bed else "BC", "belt"), side=ap("BS", "belt"))
    if c.then:
        # the goods-in alcove behind the flap: low and dark, where the crates come from out of sight
        first = len(m.sectors)
        ajarmap.belt(m, c.P((FLAP, 1168)), c.P((1568, 1168)), BELT_TAG, floor=LOW, scroll=False, light=48)
        for sec in m.sectors[first:]:
            sec.update(ceil=LOW + 40, ctex="FLAT20", wall=c.tex(AR), side=ap("BS", "belt"),
                       ftex=ap("BB" if sec["ftex"] == "FLAT20" else "BC", "belt"))
        for y1, y2 in ((1120, 1136), (1136, 1200), (1200, 1216)):
            c.line((1568, y1), (1568, y2), dontpegtop=True, **(dict(mid="AJ21FLP") if y1 == 1136 else {}))
        # the hatch: a rim of 8 at the floor along the walls, and the hole, dark (its ceiling lit as the room's)
        x1, y1, x2, y2 = HATCH
        for r in ((x1, y1, x2, y1 + 8), (x2 - 8, y1 + 8, x2, y2)):
            c.room(r, floor=LOW, ceil=LOW + H, wall=AR, side="SUPPORT2", ftex=FR, ctex=KA)
        c.room((x1, y1 + 8, x2 - 8, y2), floor=HATCH_FLOOR, ceil=LOW + H, wall=AR, ftex="CEIL5_1", ctex=KA, light=40,
               raw=dict(lightceiling=c.light, lightceilingabsolute=True))
        c.line((x1, y2), (x2, y2), mid="AJ21RAL", blockplayers=True, blockmonsters=True)     # its rail, posts and a bar
        # over the belt's end the bar only, and players only: a monster-blocking line stops every thing that
        # is not a player, crates too (THEN has no monsters but those come through a door)
        c.line((x1, y1), (x1, y2), mid="AJ21RAW", blockplayers=True)
    else:
        c.cut((1568, 1136), (1568, 1200))                                           # the flap, shut
        c.line((1568, 1136), (1568, 1200), mid=picture(c, "F", AR, (1568, 1136), (1568, 1200), (-1, 0)),
               dontpegbottom=True)
    # the cage's mesh (the gate's leaf THEN only): each side of a line shows its texture from its own left end, so
    # the side outside shows the piece as drawn (gfx_longrun.mesh: as seen looking east from the bay, north from the
    # gallery's open part) and the side within the cage its mirror (cage_hook)
    c.cut(*CAGE_GATE)
    pieces = [((2032, 1536), (2032, 1440), "L"), ((2032, 1440), (2064, 1440), "W"), ((2128, 1440), (2160, 1440), "E")]
    pieces += [(*CAGE_GATE, "G")] if c.then else []
    for a, b, kind in pieces:
        out_tex, in_tex = GL.mesh_name(kind, c.now), GL.mesh_name(kind, c.now, inside=True)
        MESH_INSIDE[out_tex] = in_tex
        c.line(a, b, mid=out_tex, **MESH)


def cage_hook(ld, sides, a, b, si, other, given, before=m.line_hook):
    """The cage's mesh seen from within the cage: the piece's mirror, so that a post, a hinge or the tear stands at
    one place in the world from both sides."""
    if before:
        before(ld, sides, a, b, si, other, given)
    inside = MESH_INSIDE.get(given.get("mid"))
    if inside is None or other is None:
        return
    for key in ("sidefront", "sideback"):
        sd = sides[ld[key]]
        if m.sectors[sd["sector"]].get("d_cage"):
            sd["texturemiddle"] = inside


m.line_hook = cage_hook
for x1, y1, x2, y2 in RACKS:                                                    # THEN the racks' long faces
    for y in (y1, y2):
        t.then.cut((x1, y), (x2, y))
        t.then.line((x1, y), (x2, y), lower=ap("RF", "racks"))
ghost((1568, 1216), (1568, 1264), (-1, 0), "AR", [(0, 208, 48, 256)], (1,))     # NOW where the motor stood
ghost((1760, 1536), (1840, 1536), (0, 1), "AR", [(0, 208, 80, 256)], (2,))      # ... and the console
room_door((1504, 1280), (1504, 1344), (1, 0), LOW, CO, AR, "GOODS")
frame((1904, 1536), (1968, 1536), (0, 1), 108, AR, LOW)                       # looking straight at the hatch
lever_plate((1840, 1536), (1904, 1536), (0, 1), BELT, "BELT", AR)               # beside it
# the bay cellar (NOW): the hatch stair's foot, south of the last step; and a secret beside it
t.now.room((1968, 1024, 2032, 1088), floor=-112, ceil=-40, wall="SUPPORT2", ftex="FLAT20", ctex="FLAT20", light=110)
t.now.room((1904, 880, 2096, 1024), floor=-112, ceil=16, wall=PU, ftex=FP, ctex=KP, light=110)
t.now.room((2096, 912, 2112, 976), floor=-112, ceil=-16, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF", light=100)
t.now.room((2112, 880, 2240, 1008), floor=-112, ceil=16, wall=PU, ftex=FP, ctex=KP, light=90, special=1024)
t.now.thing(2000, 940, 82)                                                      # the super shotgun
ajarmap.door(m, GREEN, 1928, 952, angle=0)                                      # GREEN, against the west wall
t.cause(1700, 1300, BELT, 2, tag=HEAP)                                          # 0 standing (found), 1 running
t.belt_run(1700, 1340, BELT, BELT_TAG, (BELT_SPEED, 0))
t.then.thing(1544, 1168, GOODS_T, args=(BELT, 4, 68, 1568 - 1544))             # the goods-in: 4 crates on it, 68 apart
t.target(1936, 1100, BELT, z=LOW + 46 - HATCH_FLOOR)                            # over the hatch, clear of its rail
t.now.thing(1936, 1152, RUMBLE_T, args=(BELT,))                                 # NOW: the heap's rumble while it moves
ajarmap.door(m, RED, 2096, 1480, angle=270)                                     # on the gallery

# =================================================================================================
# 6. OPTICS (the beam: choose a cause)
# =================================================================================================
OPT = look(LA, FA, KA, LOW)
OPT_BENCHES = [(1216, 2400, 1312, 2448), (1216, 2688, 1296, 2736)]       # clear of the lines from 126 to the targets and of the beams
for c in t.copies:
    feats = [((1344, 2512, 1472, 2640), dict(ftex=Part("FN")))]                     # an inlay under the emitter, both times
    feats += [(r, dict(floor=LOW + 48, ftex=ap(("OTA", "OTB")[i], "benches"), side=ap("OB", "benches")) if c.then
               else dict(ftex="AJIFA2")) for i, r in enumerate(OPT_BENCHES)]
    if c.now:       # light from a gap in the roof along the north wall, and on the walls A and C: the plan board
        feats += [((1152, 2704, 1664, 2832), dict(light=184)),       # and the plates read from 106 and through it
                  ((1152, 2480, 1216, 2672), dict(light=168)), ((1600, 2480, 1664, 2672), dict(light=168))]
    fit(c, (1152, 2320, 1664, 2832), feats, **OPT)
    hang(c, (1664, 2672), (1664, 2800), "NB")
room_door((1376, 2256), (1440, 2256), (0, 1), LOW, CO, LA, "OPTICS")
frame((1536, 2320), (1600, 2320), (0, -1), 106, LA, LOW)
lever_plate((1600, 2320), (1664, 2320), (0, -1), BEAM, "BEAM", LA)              # beside 106
# opposite 106 on the north wall, at both times (NOW faded): the plan board, the room as one faces it, the
# emitter in the middle (OFF), A the west wall on the left, B the north wall at the top, C the east wall on
# the right. THEN its four targets sit on it at those places (B and OFF 24 apart across, so that a shot,
# autoaimed or not, takes the one aimed at)
BOARD = ((1472, 2832), (1664, 2832))
for c in t.copies:
    c.cut(*BOARD)
    c.line(*BOARD, mid=picture(c, "B", LA, *BOARD, (0, 1)), exact=True)
BOARD_TARGETS = ((1556, 0, 72), (1504, 1, 72), (1580, 2, 136), (1632, 3, 72))     # x, setting, the middle's height
OPEN = LOW + 96
HOLE_AT = {1: ((1136, 2544, 1152, 2608), (1008, 2512, 1136, 2640), (1152, 1136)),       # A, west: hole, closet, faces
           2: ((1376, 2832, 1440, 2848), (1344, 2848, 1472, 2976), (2832, 2848)),       # B, north
           3: ((1664, 2544, 1680, 2608), (1680, 2512, 1808, 2640), (1664, 1680))}       # C, east
for n, (hole, closet, faces) in HOLE_AT.items():
    ceils = tuple(OPEN if s == n else LOW for s in range(4))
    t.now.room(hole, floor=LOW, ceil=ceils[3], wall="ASHWALL2", ftex="AJTRIMF", ctex="AJTRIMF", id=HOLES,
               raw=heights(ceils=ceils, hold=True))
    t.now.room(closet, floor=LOW, ceil=LOW + 128, wall=LA, ftex=FA, ctex=KA, light=100,
               **(dict(special=1024) if n == 2 else {}))
    x1, y1, x2, y2 = hole
    look_at = {1: (-1, 0), 2: (0, 1), 3: (1, 0)}[n]
    for f in faces:                                                                 # shut, the wall goes on over it
        a, b = ((f, y1), (f, y2)) if n != 2 else ((x1, f), (x2, f))
        if f == faces[0]:                   # the room's side: its letter over it, at both times (THEN where the beam strikes)
            t.now.line(a, b, upper=picture(t.now, "S", LA, a, b, look_at, "ABC"[n - 1]), dontpegtop=True)
            t.then.cut(a, b)
            t.then.line(a, b, mid=picture(t.then, "S", LA, a, b, look_at, "ABC"[n - 1]), exact=True)
        else:
            t.now.line(a, b, upper=LA, dontpegtop=True)
t.cause(1408, 2700, BEAM, 4, tag=HOLES, start=3)                                # 0 off, 1 A, 2 B, 3 C: found at C
t.beam(1408, 2576, BEAM, (180, 90, 0))
t.now.thing(1408, 2576, WRECK_T, args=(APPARATUS["emitter"],))                   # NOW: the emitter's wreck, on the inlay
t.then.thing(1408, 2576, EMITTER_LOOK_T, args=(APPARATUS["emitter"], 0, BEAM))      # THEN: the emitter, lit or OFF
apparatus(1184, 2352, TALL_T, solid=True)                                       # tall pieces in the west corners
apparatus(1184, 2800, TALL_T, solid=True)
apic((1152, 2400), (1152, 2464), (-1, 0), "PP", "LA")                           # a pipe run on the west wall
ghost((1152, 2400), (1152, 2464), (-1, 0), "LA", [GL.RECT["PP"]])
for x, setting, z in BOARD_TARGETS:                                             # off, A, B, C: on the plan board
    t.target(x, 2820, BEAM, setting, z=z - 10 - LOW)
ajarmap.door(m, BLUE, 1056, 2576, angle=0)                                      # behind A
t.now.thing(1416, 2920, 2013)                                                   # behind B, the secret: a soul sphere
t.now.thing(1376, 2900, 2046)                                                   # ... rockets
t.now.thing(1744, 2576, 2003)                                                   # behind C: the rocket launcher
t.now.thing(1760, 2540, 2046)

# =================================================================================================
# 7. THE LOBBY (MAP11's, 2560 east): RED's far side THEN; frame 110
# =================================================================================================
LX = 2560
LOBBY = look(LB, FL, KL)
# THEN as designed (PLAN.md, "MAP21: the lobby and the gallery THEN as designed"; the outline's point 7): the street
# doors with evening light in their glass and its patch on the floor before them; the board of honour whole, every
# photograph up, on the south wall east of the doors (THEN the long wall is the mosaic); the porter's key board on the
# north wall behind the desk's west end, key 1 hanging on it. NOW where the two boards hung (ghosts); the doors as
# they are.
STREET = ((LX + 448, 0), (LX + 576, 0))
EVENING_PATCH = (LX + 456, 0, LX + 568, 160)       # the light that falls in through the doors' glass, THEN
HONOUR = ((LX + 640, 0), (LX + 896, 0))
KEY_BOARD = ((LX + 320, 640), (LX + 384, 640))
# key 1's sprite (AJK1A0, 28 x 20, its foot at the thing's height) has its ring at the left, the ring's middle 7.5 left
# of the sprite's and its top 17 over its foot. On the board it is drawn at half its size (KEY1_SCALE: whole, it is
# half the board's width, beside keys drawn 5 wide), so the ring's middle is 3.75 left of the thing and its top 8.5
# over its foot: the thing stands so that the ring hangs from hook 1 (3 rows deep), 17 off the wall (tools/mapcheck.py
# wants its radius, 16, clear of the wall); taken by walking up to the wall
KEY1_SCALE = 0.5
KEY1_AT = (LX + 320 + GL.KB_HOOK1[0] + 1 + 4, 640 - 17)
KEY1_Z = 256 - (GL.KB_HOOK1[1] + 3) - 8
for c in t.copies:
    feats = [((LX + 384, 352, LX + 640, 416), box(40, "DT", "DS")),
             ((LX + 224, 160, LX + 288, 224), pillar("PI")), ((LX + 736, 160, LX + 800, 224), pillar("PI")),
             ((LX + 224, 416, LX + 288, 480), pillar("PI")), ((LX + 736, 416, LX + 800, 480), pillar("PI"))]
    if c.then:
        feats += [(EVENING_PATCH, dict(raw=dict(lightfloor=min(255, c.light + 40), lightfloorabsolute=True,
                                                color_floor=0xFFD8B0)))]          # (the floor only: not the wall)
    fit(c, (LX, 0, LX + 1024, 640), feats, **LOBBY)
    fit(c, (LX - 336, 64, LX - 16, 256), [((LX - 336, 64, LX - 304, 256), box(48, "UT", "US"))],
        floor=0, ceil=160, wall=CK, ftex=FC, ctex=KC, light=c.light - 40)
    c.opening((LX, 128), (LX, 192), (-1, 0))
    c.line((LX, 128), (LX, 192), upper=LB, **OVER)
    c.line((LX - 16, 128), (LX - 16, 192), upper=CK, **OVER)
    if c.then:                                                                      # the street doors: THEN in the
        assert I1._shift(*STREET, (0, -1)) == 0                                     # evening light
        hang_raw(c, *STREET, GL.EVENING_DOORS)
    else:
        hang(c, *STREET, "ST")
    hang(c, (LX + 64, 640), (LX + 320, 640), "MO")
    hang(c, (LX + 768, 640), (LX + 896, 640), "NB")
    hang(c, (LX + 640, 640), (LX + 768, 640), "FD")                                 # THE FIRST DOOR: NOW aged, THEN fresh
    for y in (64, 128, 192):
        hang(c, (LX - 336, y), (LX - 336, y + 64), "CT")
    c.cut((LX + 384, 640), (LX + 640, 640))                                         # the way north, sealed
    c.line((LX + 384, 640), (LX + 640, 640), mid="AJSHUT" if c.then else STONE, exact=True)
t.far((LX, 288), (LX, 352), (-1, 0), RED)                                      # RED's far side, NOW and THEN
t.line((LX, 288), (LX, 352), upper=LB, **OVER)
frame((LX + 1024, 288), (LX + 1024, 352), (1, 0), 110, LB)
# the boards THEN (gfx_longrun: drawn for walls laid from a multiple of 64) and NOW where they hung
assert I1._shift(*KEY_BOARD, (0, 1)) == 0 and I1._shift(*HONOUR, (0, -1)) == 0
hang_raw(t.then, *KEY_BOARD, GL.KEY_BOARD)
# NOW MAP11's photograph at the lodge (map_institute1 "PH": NOT STAFF. WHO?) is pinned there, over the board's ghost
# (PLAN.md, "The photograph at the lodge, as built"); THEN the board holds this piece
assert I1._shift(*KEY_BOARD, (0, 1)) == 0
hang_raw(t.now, *KEY_BOARD, GL.photo_ghost_name("LB", 64, [GL.RECT["KB"]]))
hang_raw(t.then, *HONOUR, GL.HONOUR_BOARD)
ghost(*HONOUR, (0, -1), "LB", [GL.RECT["HB"]])
# key 1 THEN hangs on the porter's key board, under hook 1: held up (no gravity: a UDMF thing's gravity 0) and drawn
# at half size (its scale), taken by walking up to the wall; the class is MAP11's, unchanged
t.then.thing(*KEY1_AT, ajarmap.KEY_T["1"], height=float(KEY1_Z), gravity=0.0, scalex=KEY1_SCALE, scaley=KEY1_SCALE)
t.then.thing(LX - 240, 160, 8)                                                  # a backpack in the cloakroom
for x, y, k in ((LX + 300, 300, 18), (LX + 700, 120, 19), (LX + 820, 520, 20), (LX + 160, 560, 15), (LX + 600, 200, 10)):
    t.now.thing(x, y, k)                                                        # MAP11's fight, forty years on

# =================================================================================================
# 7b. THE GOODS LIFT (a fourth long cause, beside the main chain: no frame, no stand, nothing the chain needs)
# =================================================================================================
# A first version (2026-12-24). West to east: the doorway in the corridor's east wall, in the pocket's stretch;
# the landing; the shaft, the room's whole depth and 256 across, so that no run crosses it (tools' note "gaps are run
# across"); the dispatch office. North of the shaft's foot the stores. The car is the shaft's floor, at both times one
# cause's (CAR_CAUSE: 0 down, found; 1 up), as MAP24's hoist. THEN the levers call and send it (landing, office, stores,
# a post on the car itself), and a target on the landing's north wall is seen from frame 104 NOW through the clocked
# door. NOW it stands where it was left.
# Nothing is lost (tools/puzzle21_lift.py). THEN each place has a lever of its own, so the car always comes. NOW: up,
# the way is level; down, the shaft's floor is open to the stores, whose back door opens from inside onto the stair to
# the corridor. Every way is 64 wide or more, for a door in hand too, and nothing here takes a door.
CAR_DOWN, CAR_UP = -200, LOW
LIFT_WAY = post21.LIFT_WAY[0] + (1520, post21.LIFT_WAY[1][1])      # the doorway, 80 wide (MAP25 and MAP28 show it shut)
LANDING = (1520, 528, 1776, 720)
OFFICE = (2032, 528, 2352, 720)
STORES = (1808, 736, 2192, 864)
STORES_WAY = (1840, 720, 1968, 736)                     # from the car's north side, at the shaft's foot
CAR_BOX = (1776, 536, 2032, 712)                        # the car between its rails; 8 beyond them to the walls
CAR_POST = (1872, 528, 1936, 544)                       # the post with its lever, on the car
BACK_DOOR = ((1808, 752), (1808, 816))                  # the stores' back door, at the stair's foot
LIFT_ROOM = look(AR, FR, KA, LOW)
LIFT_NOW = dict(light=POCKET_NOW)                       # as the corridor's first stretch
STORE_ROOM = look(AR, FR, KA, CAR_DOWN)
SHAFT_WALL = PU
FOOTPRINT = dict(ftex="AJIFR2")
CRATE = dict(side="AJDSTOR", ftex="AJDSTOF")
LANDING_CRATE = (1568, 672, 1632, 720)
# The doorway's two leaves, 36 wide, 2 thick, 108 high, hung on the landing's side and standing open at both times (bodies;
# NOW rusted, as they were left): the north one back flat against the landing's west wall, the south one, for which that
# wall is too short, square to it. The corridor's faces of both are the ones seen. The way between them is 80, as it was.
# MAP25 and MAP28 show the same leaves shut (post21.lift_shut).
LEAF_N, LEAF_S = (1520, 624, 1522, 660), (1520, 542, 1556, 544)
LEAF_H = post21.LIFT_HEAD - 4
OFFICE_DESKS = [(2144, 528, 2240, 576), (2112, 680, 2208, 720)]
DOCKETS = (2224, 688, 2288, 720)
STORE_RACKS = [(1872, 832, 2128, 864)]
STORE_CRATES = [((2128, 736, 2192, 800), 64), ((2128, 800, 2192, 864), 48), ((2064, 736, 2128, 784), 32)]
FALLEN = [((1888, 808, 1984, 840), 16), ((2096, 752, 2160, 816), 16)]      # NOW: racks down on their faces


def car(c, here):
    """The car: the shaft's whole floor, one tag, every piece of it moved alike; the rails stand on it."""
    def deck(box, over=0, **k):
        # (drawn up, as MAP24's hoist: then.zs puts it at its setting at the first tic)
        c.room(box, **dict(here, floor=CAR_UP + over, ftex=Part("PT"), side=Part("PS"), id=CAR,
                           raw=heights(floors=(CAR_DOWN + over, CAR_UP + over)), **k))
    x1, y1, x2, y2 = CAR_BOX
    px1, _, px2, py = CAR_POST
    c.sector([(x1, y1), (x1, y2), (x2, y2), (x2, y1), (px2, y1), (px2, py), (px1, py), (px1, y1)],
             **dict(here, floor=CAR_UP, ftex=Part("PT"), side=Part("PS"), id=CAR,
                    raw=heights(floors=(CAR_DOWN, CAR_UP))))
    deck(CAR_POST, over=56)
    deck((x1, 528, px1, y1))
    deck((px2, 528, x2, y1))
    for a, b in ((x1, STORES_WAY[0]), (STORES_WAY[0], STORES_WAY[2]), (STORES_WAY[2], x2)):
        deck((a, y2, b, 720))
    rail = dict(mid="AJ21RAL" if c.then else "AJ21RL3", midboth=True, blocking=True, dontpegbottom=True)
    for a, b in (((x1, y1), (px1, y1)), ((px2, y1), (x2, y1)), ((x1, y2), (STORES_WAY[0], y2)),
                 ((STORES_WAY[2], y2), (x2, y2))):
        c.line(a, b, **rail)
    # the shaft's own walls under the landing's floor: 8 back from the room's walls, which go on over them
    for box in ((x1, 520, x2, 528), (x1, 720, STORES_WAY[0], 728), (STORES_WAY[2], 720, x2, 728)):
        c.room(box, floor=CAR_DOWN, ceil=LOW, wall=SHAFT_WALL, ftex=FP, ctex="AJTRIMF")
        y = 528 if box[1] == 520 else 720
        c.line((box[0], y), (box[2], y), upper=AR, **OVER)
    c.room(STORES_WAY, floor=CAR_DOWN, ceil=LOW, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    c.line((STORES_WAY[0], 720), (STORES_WAY[2], 720), upper=AR, **OVER)
    c.line((STORES_WAY[0], 736), (STORES_WAY[2], 736), upper=AR, **OVER)
    # the post's lever: a lower texture, so that it rides with the car
    c.line((px1, py), (px2, py), lower="AJ21CP2" if c.then else "AJ21CP3",
           **(dict(special=130, args=(CAR_CAUSE,), playeruse=True, playeruseback=True, repeatspecial=True)
              if c.then else {}))


def lift_lever(a, b, out):
    t.lever(a, b, CAR_CAUSE, tex={NOW: picture(t.now, "D", AR, a, b, out, "LIFT"),
                                  THEN: picture(t.then, "U", AR, a, b, out, "LIFT")})


for c in t.copies:
    here = dict(LIFT_ROOM, **(LIFT_NOW if c.now else {}))
    # (NOW its threshold is the corridor's floor going on, in the corridor's light: until 2026-12-24 THEN's trim flat, at
    # THEN's light of 170, a lighter tile in the dark corridor)
    c.room(LIFT_WAY, floor=LOW, ceil=LOW + post21.LIFT_HEAD, wall="AJTRIM", ftex="AJTRIMF" if c.then else FC,
           ctex="AJTRIMF", light=170 if c.then else POCKET_NOW)
    x1, y1, x2, y2 = LIFT_WAY
    sign(c, (x1, y1), (x1, y2), (1, 0), CO, post21.LIFT_WORDS, post21.LIFT_HEAD)
    c.line((x2, y1), (x2, y2), upper=AR, **OVER)
    # the landing (its east edge shows the shaft's wall under it)
    # (in three strips, so that each leaf's face is one piece of line)
    old = "" if c.then else "3"
    leaf = dict(floor=LOW + LEAF_H, side="AJ21GE" + old, ftex="AJTRIMF")
    x1, y1, x2, y2 = LANDING
    fit(c, (x1, y1, x2, LEAF_S[3]), [(LEAF_S, leaf)], **here)
    fit(c, (x1, LEAF_S[3], x2, LEAF_N[1]), [], **here)
    fit(c, (x1, LEAF_N[1], x2, y2), [(LEAF_N, leaf), (LANDING_CRATE, dict(CRATE, floor=LOW + 48) if c.then else FOOTPRINT)],
        **here)
    c.line((LEAF_S[0], LEAF_S[3]), (LEAF_S[2], LEAF_S[3]), lower="AJ21GL" + old, exact="lower")
    c.line((LEAF_N[2], LEAF_N[1]), (LEAF_N[2], LEAF_N[3]), lower="AJ21GR" + old, exact="lower")
    car(c, here)
    for x in (LANDING[2], OFFICE[0]):
        c.line((x, 528), (x, 536), lower=SHAFT_WALL)
        c.line((x, 536), (x, 712), lower=SHAFT_WALL)
        c.line((x, 712), (x, 720), lower=SHAFT_WALL)
    # the office: NOW its first 64 are one sector, the counted secret
    first = (OFFICE[0], OFFICE[1], OFFICE[0] + 64, OFFICE[3])
    c.room(first, **here, **(dict(special=1024) if c.now else {}))
    if c.then:
        feats = [(r, box(40, "DT", "DS", LOW)) for r in OFFICE_DESKS]
        feats += [(DOCKETS, dict(floor=LOW + 96, ftex=ap("RT", "racks"), side=ap("RS", "racks")))]
    else:
        feats = [(r, FOOTPRINT) for r in OFFICE_DESKS + [DOCKETS]]
    fit(c, (first[2], OFFICE[1], OFFICE[2], OFFICE[3]), feats, **here)
    hang(c, (2080, 720), (2208, 720), "NB")                                     # the clock
    # the stores
    if c.then:
        feats = [(r, dict(floor=CAR_DOWN + 96, ftex=ap("RT", "racks"), side=ap("RS", "racks"))) for r in STORE_RACKS]
        feats += [(r, dict(CRATE, floor=CAR_DOWN + h)) for r, h in STORE_CRATES]
    else:
        feats = [(r, FOOTPRINT) for r in STORE_RACKS + [r for r, _ in STORE_CRATES]]
        feats += [(r, dict(floor=CAR_DOWN + h, ftex="AJ21CT3", side="AJ21CS3")) for r, h in FALLEN]
    fit(c, STORES, feats, **STORE_ROOM, light=184 if c.then else 120)
for x1, y1, x2, y2 in STORE_RACKS + [DOCKETS]:                                  # THEN the racks' long faces
    t.then.cut((x1, y1), (x2, y1))
    t.then.line((x1, y1), (x2, y1), lower=ap("RF", "racks"))
apparatus(1696, 692, TROLLEY_T)                                                 # on the landing; on the first desk
apparatus(2192, 552, SMALL_T)
lift_lever((1712, 528), (1776, 528), (0, -1))                                   # the landing's, at the shaft's edge
lift_lever((2032, 528), (2096, 528), (0, -1))                                   # the office's
lift_lever((1968, 736), (2032, 736), (0, -1))                                   # the stores', beside the way in
t.cause(1700, 624, CAR_CAUSE, 2, tag=CAR)                                       # 0 down (found), 1 up
t.target(1549, 708, CAR_CAUSE, z=44)       # seen from 104 NOW through the doorway, between its south jamb and the north
                                           # leaf: from 40 before the door, x 1374 to 1401 hit (measured)
t.locked(1540, 640, LOCKED)     # who says "Locked for the night." for every line with LOCKED: until 2026-12-24 the map had no
                                # such thing, and the room doors THEN were silent too
# the stores' back door and, NOW, its stair up to the corridor: both its doors open from inside alone (USE lines on
# one side), the upper one flush with the corridor's wall. THEN the same door, locked for the night, and no more
(bx, by1), (_, by2) = BACK_DOOR
n, th = t.now, t.then
top, foot = (1504, by1, 1520, by2), (1776, by1, 1792, by2)
n.room((1792, by1, bx, by2), floor=CAR_DOWN, ceil=CAR_DOWN + 96, wall=TRACK, ftex="FLAT20", ctex="FLAT20", light=120)
d = n.room(foot, floor=CAR_DOWN, ceil=CAR_DOWN, wall=DOOM_DOOR, ftex="FLAT20", ctex="FLAT20", light=120)
n.line((1792, by1), (1792, by2), back=d, special=12, args=(0, 32, 150), playeruse=True, repeatspecial=True)
n.room((1736, by1, 1776, by2), floor=CAR_DOWN, ceil=CAR_DOWN + 128, wall=STONE, ftex=STONE_FLAT, ctex=STONE_FLAT, light=104)
for k in range(7):                                                              # seven treads, 20 up and 24 deep each
    z = CAR_DOWN + 20 * (k + 1)
    n.room((1712 - 24 * k, by1, 1736 - 24 * k, by2), floor=z, ceil=z + 128, wall=STONE, ftex=STONE_FLAT,
           ctex=STONE_FLAT, light=104)
n.room((1520, by1, 1568, by2), floor=LOW, ceil=LOW + 96, wall=STONE, ftex=STONE_FLAT, ctex=STONE_FLAT, light=120)
d = n.room(top, floor=LOW, ceil=LOW, wall=DOOM_DOOR, ftex="FLAT20", ctex="FLAT20", light=120)
n.line((1520, by1), (1520, by2), back=d, special=12, args=(0, 32, 150), playeruse=True, repeatspecial=True)
n.line((1504, by1), (1504, by2), upper=CO, **OVER)                              # the corridor's side: its wall, flush
for x1, x2 in ((1504, 1520), (1776, 1792)):
    for y in (by1, by2):
        n.line((x1, y), (x2, y), mid=TRACK, dontpegbottom=True)
sign(n, *BACK_DOOR, (-1, 0), AR, "CORRIDOR", 96)
key = (th.look, AR, I1._shift(th.P(BACK_DOOR[0]), th.P(BACK_DOOR[1]), (-1, 0)), "", "CORRIDOR")
th.cut(*BACK_DOOR)
th.line(*BACK_DOOR, mid=I1.FACES.setdefault(key, f"AJID{th.look}{len(I1.FACES):02d}"), special=130, args=(LOCKED,),
        playeruse=True, repeatspecial=True, exact=True)

# =================================================================================================
# THE FIGHTS AND WHAT IS PICKED UP (Doom's monsters NOW; THEN is quiet but for key 1's ambush)
# =================================================================================================
AREAS = {   # name: the box things stand in (NOW's coordinates unless THEN), its copy
    "hall": ((48, 480, 976, 736), NOW), "hallS": ((48, 48, 360, 288), NOW),
    "corrS": ((1328, 560, 1488, 1000), NOW), "corrM": ((1328, 1000, 1488, 1900), NOW),
    "corrN": ((1328, 1900, 1488, 2240), NOW),
    "landing": ((1072, 1104, 1216, 1584), NOW), "pit": ((720, 1200, 1040, 1584), NOW),
    "bay": ((1584, 1232, 2016, 1520), NOW), "gallery": ((2040, 1104, 2152, 1440), NOW),
    "baycell": ((1912, 888, 2088, 1016), NOW),
    "optics": ((1168, 2336, 1648, 2816), NOW),
    "stores": ((1936, 744, 2184, 856), NOW), "office": ((2088, 536, 2340, 712), NOW),
    "lobbyT": ((LX + 320, 40, LX + 992, 150), THEN), "lobbyE": ((LX + 850, 180, LX + 1000, 600), THEN),
}
AVOID = [(256, 312), (256, 384), (256, 440), (344, 352),                        # the test frame, the ways past it
         (512, 300), (512, 64), (512, 160), (512, 230), (1040, 384), (1168, 240), (1490, 480), (1296, 304), (1248, 1280), (1300, 1472),
         (1520, 1312), (1936, 1520), (1408, 2272), (1568, 2336), (1408, 2576), (LX + 1008, 320), (LX + 16, 320),
         (2096, 1480), (1056, 2576), (1144, 1500), KEY1_AT,
         (1000, 1136), (1200, 1360), (672, 1616), (1408, 2700), (720, 1560), (1632, 2352),
         (1376, 176), (1928, 952)]                                       # frame 104's mouth, GREEN
TAKEN = []
R = {CACO: 31, MANCUBUS: 48, ARACH: 64, BARON: 24, KNIGHT: 24, DEMON: 30, SPECTRE: 30}
PART_OF = []            # (thing index, part) for every monster and pickup: the budget by part
PROBLEMS = []


def halton(i, b):
    f, r = 1, 0
    while i:
        f /= b
        r += f * (i % b)
        i //= b
    return r


def spot(name, r=20):
    """A free place for a thing of radius r in area `name` (a Halton sequence: the same every build)."""
    (x1, y1, x2, y2), when = AREAS[name]
    for k in range(1, 4000):
        x = round((x1 + r + halton(k, 2) * (x2 - x1 - 2 * r)) / 8) * 8
        y = round((y1 + r + halton(k, 3) * (y2 - y1 - 2 * r)) / 8) * 8
        if not (x1 + r <= x <= x2 - r and y1 + r <= y <= y2 - r):
            continue
        if any(max(abs(x - tx), abs(y - ty)) < r + tr + 8 for tx, ty, tr, tw in TAKEN if tw == when):
            continue
        if any(math.hypot(x - ax, y - ay) < 72 + r for ax, ay in AVOID):
            continue
        px, py = t.copies[when].P((x, y))
        if any(math.hypot(px - th["x"], py - th["y"]) < r + 28 for th in m.things):     # lamps, pickups, the others
            continue
        TAKEN.append((x, y, r, when))
        return x, y
    PROBLEMS.append(f"no room in {name}")
    return x1 + 64, y1 + 64


def mark(part, first):
    PART_OF.extend((i, part) for i in range(first, len(m.things)))


def put(part, name, kind, n, angle=0):
    first = len(m.things)
    for _ in range(n):
        x, y = spot(name, R.get(kind, 20))
        t.copies[AREAS[name][1]].thing(x, y, kind, angle=angle)
    mark(part, first)


def ambush(part, name, cause, kind, n, *, arg=None, angle=0, after=0, near=0):
    """An ambush of n at free spots of `name`: ajarmap's (cause 1..49), or
    ajarthen's (cause 62, 63: `arg`), or the water's (61: `arg` (tag, height))."""
    first = len(m.things)
    spots = [t.copies[AREAS[name][1]].P(spot(name, R.get(kind, 20))) for _ in range(n)]
    if cause == W.AMBUSH_UNDER:
        W.water_ambush(m, False, arg[0], arg[1], kind, *spots, angle=angle, after=after, near=near)
    elif cause >= 62:
        ajarthen.ambush(m, cause, arg, kind, *spots, angle=angle, after=after, near=near)
    else:
        ajarmap.ambush(m, cause, kind, *spots, angle=angle, after=after, near=near)
    mark(part, first)


def items(part, *spec):
    """Pickups: (x, y, kind) in NOW's coordinates, or (x, y, kind, THEN)."""
    first = len(m.things)
    for x, y, kind, *when in spec:
        t.copies[when[0] if when else NOW].thing(x, y, kind)
    mark(part, first)


# --- the hall: the start's shotgun; it wakes when the bolts are drawn (the level's biggest fight)
items("hall", (384, 64, 2001), (640, 64, 2049), (400, 160, 2049), (624, 160, 2048), (160, 400, 2046),
      (864, 400, 2046), (160, 560, 17), (864, 560, 17), (128, 240, 2012), (896, 240, 2012), (512, 200, 2018),
      (288, 112, 2049), (736, 112, 2049))
ambush("hall", "hall", ajarthen.AMBUSH_BOLTS, MANCUBUS, 2, arg=BOLTS, angle=270)
ambush("hall", "hall", ajarthen.AMBUSH_BOLTS, KNIGHT, 3, arg=BOLTS, angle=270, after=1)
ambush("hall", "hall", ajarthen.AMBUSH_BOLTS, REVENANT, 2, arg=BOLTS, angle=270, after=2)
ambush("hall", "hall", ajarthen.AMBUSH_BOLTS, CACO, 3, arg=BOLTS, angle=270, after=3)
ambush("hall", "hall", ajarthen.AMBUSH_BOLTS, BARON, 1, arg=BOLTS, angle=270, after=4)
ambush("hall", "hallS", ajarthen.AMBUSH_BOLTS, IMP, 4, arg=BOLTS, angle=90, after=2)
# --- the corridor: the first fight on stepping out of 103; chaingunners at its far end; demons from the rooms
items("corridor", (1456, 400, 2002), (1360, 400, 2048), (1360, 1200, 2048), (1456, 1700, 2049), (1360, 2000, 2049),
      (1456, 2100, 2048), (1456, 900, 2011), (1360, 1600, 2012), (1408, 1100, 2049), (1456, 1500, 2048),
      (1408, 1950, 2015), (1360, 640, 2049))
put("corridor", "corrS", ZOMBIE, 6, 270)
put("corridor", "corrS", SERGEANT, 4, 270)
put("corridor", "corrS", IMP, 4, 270)
put("corridor", "corrM", IMP, 4, 270)
put("corridor", "corrM", DEMON, 4, 270)
put("corridor", "corrM", SERGEANT, 2, 270)
put("corridor", "corrN", CHAINGUNNER, 4, 270)
put("corridor", "corrN", IMP, 3, 270)
# --- the cellar: on the landing; spectres and demons in the dry pit, a knight by the store; cacodemons and
# lost souls over the water when it first stands full again. On the ledge the plasma rifle.
items("cellar", (640, 1376, 2004), (656, 1440, 2047), (640, 1312, 2019), (1080, 1560, 2049), (1200, 1120, 2048),
      (1176, 1560, 2012), (900, 1500, 2046), (1000, 1250, 17))
put("cellar", "landing", IMP, 3, 180)
put("cellar", "landing", SERGEANT, 3, 180)
ambush("cellar", "pit", W.AMBUSH_UNDER, SPECTRE, 3, arg=(BASIN, PIT + 8), angle=0, after=1)
ambush("cellar", "pit", W.AMBUSH_UNDER, DEMON, 3, arg=(BASIN, PIT + 8), angle=0, after=2)
first = len(m.things)
W.water_ambush(m, False, BASIN, PIT + 8, KNIGHT, (720, 1560), angle=270, after=3)
mark("cellar", first)
ambush("cellar", "pit", ajarthen.AMBUSH_CAUSE, CACO, 3, arg=VALVE * 16 + 1, angle=0, after=1)
ambush("cellar", "pit", ajarthen.AMBUSH_CAUSE, SOUL, 4, arg=VALVE * 16 + 1, angle=0, after=2)
# --- the goods bay: among the racks and on the gallery; revenants; an ambush when RED is taken
items("bay", (1600, 1500, 2049), (1640, 1500, 2048), (2120, 1120, 2046), (2000, 960, 2049), (1960, 960, 2049),
      (1600, 1260, 2012), (1800, 1500, 2008), (1840, 1500, 2008))
put("bay", "bay", SERGEANT, 4, 180)
put("bay", "bay", IMP, 4, 180)
put("bay", "bay", REVENANT, 2, 180)
put("bay", "gallery", IMP, 2, 180)
put("bay", "gallery", SERGEANT, 2, 180)
put("bay", "baycell", IMP, 2, 90)
ambush("bay", "bay", 10 + RED, IMP, 3, angle=0, after=1)
ambush("bay", "bay", 10 + RED, KNIGHT, 2, angle=0, after=2)
ambush("bay", "bay", 10 + RED, CHAINGUNNER, 2, angle=0, after=3)
# ... and when GREEN is taken in the bay cellar: four in the bay above, so that the player climbs the stair into it
ambush("bay", "bay", 10 + GREEN, IMP, 2, angle=270, after=1)
ambush("bay", "bay", 10 + GREEN, KNIGHT, 1, angle=270, after=1)
ambush("bay", "bay", 10 + GREEN, CHAINGUNNER, 1, angle=270, after=2)
# --- optics: knights and an arachnotron; an ambush through the holes when BLUE is taken
items("optics", (1200, 2360, 2047), (1620, 2360, 2047), (1200, 2780, 17), (1620, 2780, 2046), (1300, 2780, 2048),
      (1500, 2780, 2049), (1408, 2360, 2011), (1300, 2360, 2049))
put("optics", "optics", KNIGHT, 3, 270)
put("optics", "optics", ARACH, 1, 270)
put("optics", "optics", IMP, 4, 270)
ambush("optics", "optics", 10 + BLUE, CACO, 2, angle=270, after=1)
ambush("optics", "optics", 10 + BLUE, SOUL, 3, angle=270, after=1)
ambush("optics", "optics", 10 + BLUE, REVENANT, 1, angle=270, after=2)
ambush("optics", "optics", 10 + BLUE, DEMON, 3, angle=270, after=2)
# --- the lobby THEN: key 1 taken, the ruin's monsters come in (THEN's only fight)
items("lobby", (LX + 128, 96, 2049, THEN), (LX + 896, 96, 2048, THEN), (LX + 128, 544, 2046, THEN),
      (LX + 896, 544, 2049, THEN), (LX + 448, 96, 2012, THEN))
# ... and on Resident and up (PLAN.md, "MAP21: a cyberdemon in key 1's ambush", Vadim 2026-12-02), as its last wave
# a cyberdemon at the street doors, facing the desk and the key board behind it: for it two cell packs and two medikits, one of
# each in the cloakroom (by the backpack) and in the lobby's west and north; and a plasma rifle in the cloakroom, so
# that the cells are of use to a player who passed the cellar ledge's by
CYBER, CYBER_AT = 16, (LX + 512, 96)
items("lobby", (LX - 100, 208, 17, THEN), (LX - 100, 112, 2012, THEN), (LX + 128, 416, 17, THEN),
      (LX + 640, 560, 2012, THEN), (LX - 160, 160, 2004, THEN))
TAKEN.append(CYBER_AT + (40, THEN))                                             # (its radius: the others keep off)
ambush("lobby", "lobbyT", 1, IMP, 4, angle=90, after=0)
ambush("lobby", "lobbyT", 1, SERGEANT, 3, angle=90, after=1)
ambush("lobby", "lobbyE", 1, KNIGHT, 1, angle=180, after=1)
ambush("lobby", "lobbyE", 1, CACO, 2, angle=180, after=3)
first = len(m.things)
ajarmap.ambush(m, 1, CYBER, t.then.P(CYBER_AT), angle=90, after=6, skill=3)
mark("lobby", first)
# --- the goods lift NOW (a first guess): a small company, the stores' plain reward, the office's behind its secret
for x, y in ((1744, 700), (2080, 552), (1832, 840)):
    t.now.thing(x, y, 2028)                                                     # Doom's floor lamps, as the hall's
items("lift", (1872, 776, 2049), (2160, 840, 2049), (1840, 792, 2048), (1872, 840, 2012), (2000, 840, 17),
      (2320, 552, 2023), (2320, 696, 2046), (2280, 640, 2046))
put("lift", "stores", IMP, 2, 180)
put("lift", "stores", DEMON, 1, 180)
put("lift", "office", KNIGHT, 1, 180)
put("lift", "office", SERGEANT, 2, 180)
items("night", (416, 912, 2015), (480, 912, 2015), (544, 912, 2015), (608, 912, 2015))   # the dead night room NOW
items("secrets", (LX + 960, 320, 2019), (2176, 944, 2023), (2200, 920, 2018), (2160, 980, 2046))
# --- the lodgers NOW (Ajar's own company; enemies.zs): one in the goods bay's 108, one in the cellar landing's 105 on
# "Short stay" and up, each in its one frame (args: it sleeps till the player is that near; the frame) and gone while
# an old door hangs in it (AjarLodger.TimesLaw). None THEN. Placed last, so that nothing placed before moves
for part, (x, y), angle, fr, skill in (("bay", (1936, 1488), 270, 108, 1), ("cellar", (1200, 1280), 180, 105, 2)):
    first = len(m.things)
    t.now.thing(x, y, 20005, angle=angle, args=(320, fr), skill=skill)
    mark(part, first)
# --- for a pistol start (PLAN.md, "MAP21: the plasma rifle in the corridor and the vestibule's shells, as built"): the
# way carries 540 cells and had no gun for them. NOW, on every skill, a plasma rifle before 103, where he first steps out
# into the corridor, 85 from the chaingun; and a box of shells before BLUE's far side in the vestibule, on his way to the
# bolts that wake the hall. After the lodgers, so that nothing placed before moves
items("corridor", (1400, 464, 2004))
items("hall", (1136, 352, 2049))

# --- the budget, part by part: each part's ammunition does at least 1.6 times its monsters' health (Resident)
SKILLS = m._skills()
BUDGET = {}
for part in dict.fromkeys(p for _, p in PART_OF):
    idx = [i for i, p in PART_OF if p == part]
    for level in (3, 1):
        BUDGET[(part, level)] = budget.reckon([m.things[i] for i in idx], [SKILLS[i] for i in idx], level)
    r = BUDGET[(part, 3)]
    if part != "secrets":
        assert r["dmg"] >= 1.6 * r["hp"], budget.line(part, r, 3)
MONSTERS = {lv: sum(budget.reckon(m.things, SKILLS, lv)["monsters"].values()) for lv in (1, 2, 3, 4)}
assert 110 <= MONSTERS[3] <= 140, MONSTERS
assert not PROBLEMS, PROBLEMS

# =================================================================================================
# 8. THE HALL'S WEST WALL: MAP25's side (PLAN.md, "MAP25: the machine hall's surroundings as MAP21's (2026-12-01)")
# =================================================================================================
# MAP25 has the same hall, with its doorway in this wall to the passage north of Entryway. THEN here the hall's doors
# onto it, shut, the plain MACHINE HALL face as MAP25 shows them (tools/gfx_opendoor_machine.py): a face only, 16 deep,
# USE does nothing and says nothing. NOW Doom's stone, as everywhere the institute had a way. Laid last, so that nothing
# else in the map is renumbered.
from map_opendoor_machine import GATE_FACE, SHUTTER as _S25, SHUTTER_TEX as _T25
assert (_S25, _T25) == (MACHINE_SHUTTER, MACHINE_SHUTTER_TEX), "the machine's shutter is MAP25's"
WEST_DOORS = ((0, 352), (0, 416))
(_, y0), (_, y1) = WEST_DOORS
t.then.sector([(-16, y0), (0, y0), (0, y1), (-16, y1)], floor=0, ceil=128, wall=GATE_FACE, ftex="AJTRIMF",
              ctex="AJTRIMF", light=176)
for y in (y0, y1):
    t.then.line((-16, y), (0, y), mid="AJTRIM", dontpegbottom=True)
t.then.line(*WEST_DOORS, upper=EX, **OVER)                                     # the hall's wall goes on over them
stone(t.now, *WEST_DOORS)

# =================================================================================================
# 9. THE HALL'S EAST WALL: MAP28's CALIBRATION doorway, shut (2026-12-20; PLAN.md, "The story's experiment: the run
# card at the machine and the door left for the morning", part B)
# =================================================================================================
# MAP28's hall has a doorway at the north end of this wall (local y 704..768, 16 deep, its head at 96) into the
# calibration wing, CALIBRATION over it (tools/map_return.py WING_DOOR, gfx_return AJ28RSG). Here the same doorway
# at the same place, shut: the Institute's double doors in it (AJ28RCD), a face only, USE does nothing and says
# nothing (as the west doors, section 8). NOW its twin forty years on (AJ28RCO, the sign AJ28RSO). Laid last, as 8.
CALIB_DOOR = ((1024, 704), (1024, 768))
(_, y0), (_, y1) = CALIB_DOOR
for c, face, sign_, lt in ((t.then, "AJ28RCD", "AJ28RSG", 176), (t.now, "AJ28RCO", "AJ28RSO", 120)):
    c.sector([(1024, y0), (1024, y1), (1040, y1), (1040, y0)], floor=0, ceil=96, wall="AJTRIM", ftex="AJTRIMF",
             ctex="AJTRIMF", light=lt)
    c.line((1040, y0), (1040, y1), mid=face, exact=True)
    c.line(*CALIB_DOOR, upper=sign_, **OVER)                                  # the hall's wall over it, the sign

# =================================================================================================
# THE PUZZLE (tools/puzzle21.py, as built): solved in the full build; nothing stuck, nothing lost
# =================================================================================================
PUZZLE = puzzle21.BUILT

if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["budget"]:
        for (part, level), r in BUDGET.items():
            print(budget.line(part, r, level))
        print("monsters by skill:", MONSTERS)
    else:
        sys.stdout.write(m.textmap())
