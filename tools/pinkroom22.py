"""MAP22: PINK's room over the depot, at both times, and the fire stair that leads up to it (PLAN.md, "MAP22: PINK's
room over the depot, a rough version"). MAP10's room (map_hinges10: ajarmap.way_longer at (96, 1072), its floor PF 144,
the hole through the garage's face, the porch in the yard under it) built in MAP22's NOW coordinates, S the copy.

  THEN  the field-trial crew's issue room: in by a doorway in the garage's face (DOOR), up a stair inside the garage to
        a doorway in the room's west wall (WAY); at the hole, its loading door, the stair's catch.
  NOW   MAP10's room, a counted secret: the doorway in the face shut (its shutter down, rusted), WAY filled with stone.

The fire stair, the sixth of MAP22's long causes (CAUSE 2215; 0 up, the start; 1 down): three iron treads, 3D floors whose
control sectors the cause moves (floor and ceiling together), in both copies, and a landing before the hole that stays.
Its measures: pinkstair22.py; its strings, handrail and counterweight a model (gfx_firestair22.py; map22.zs,
AjarFireStair). Heard by map22.zs (StairSound): the control sectors lie off the map, where then.zs's rule would sound
them.

No frame and nothing to put a door down on, at either time: tools/puzzle22.py does not know the room.
"""
import ajarmap
import ajarthen
import map_hinges10 as ten
import pinkstair22 as stair
import square22
from ajarmap import PINK
from ajarthen import NOW, THEN
from udmf import rect

D, PF = ten.D, ten.PF                   # the yard's ground (48), the room's floor (144)
X, Y = 96, 720 + ten.DY                 # the room's south-west corner (MAP10's way_longer)
CEIL = PF + 160
HOLE = (224, 992, 288, Y)               # through the garage's face
PORCH = (176, 928, 336, 992)            # MAP10's, in the yard under the hole: a roof (ROOF) over the yard's ground
ROOF = (D + 32 + 128, PF + 96)
DOOR = (-112, -64)                      # THEN's doorway in the garage's face (y 992), between the trial bay and the bench
WAY = ((X, Y + 16), (X, Y + 80))        # the doorway in the room's west wall, south of PINK's far side
CATCH = ((224, 1000), (224, 1064))      # the lever, in the hole's west side
CAUSE, TAG = 2215, 2208                 # the stair's cause; its control sectors' tag
STAIR_Y = (928, 992)
THICK, LANDING_THICK = 8, 8
FIRST_TAG = 2270                        # the 3D floors' tags: at each time the four slabs', then the porch's roof
IRON = {THEN: ("AJ22TS", "AJ22TP"), NOW: ("AJ22TSN", "AJ22TPN")}        # (side, flat)
LEVER = {THEN: "AJ22SL", NOW: "AJ22SLN"}
WALLS = {THEN: "AJBRICK", NOW: "AJXW2"}                 # THEN the depot's own brick; NOW MAP10's paper
ROOM = dict(floor=PF, ceil=CEIL, wall="AJXW2", ctex="AJXC2")


def rooms(S, t, now, light):
    """The room, the hole, and THEN the way in, at one time; before square22.garage() draws the garage's face."""
    x1, y1, x2, y2 = X, Y, X + 320, Y + 256
    look = dict(ROOM, light=160 if now else 192, ftex="AJXG2" if now else "AJBOARD")
    W = WALLS[NOW if now else THEN]
    look.update(wall=W, ctex="AJXC2" if now else "AJBOARD")
    if now:
        look["color"] = ten.ROSE
    if now:
        for a, b, more in ((y1, y1 + 96, {}), (y1 + 96, y1 + 160, dict(ftex="AJXR2", special=1024)), (y1 + 160, y2, {})):
            S.sector(rect(x1, a, x2, b), **dict(look, **more))
    else:
        ajarmap.fitted(S, (x1, y1, x2, y2), [(box, dict(floor=PF + 24, ftex="AJWOOD", side="AJWOOD")) for box in CRATES],
                       **look)
    S.sector(rect(*HOLE), floor=PF, ceil=PF + 96, light=light, wall="AJBRICK", ftex="AJTRIMF", ctex="AJTRIMF")
    S.line((HOLE[0], Y), (HOLE[2], Y), upper=W, dontpegtop=True)
    # the east wall's brass frame, as MAP10's: stone in it NOW; THEN a roll shutter down in it (the first-aid posts')
    f1, f2 = (x2, y1 + 96), (x2, y1 + 160)
    S.sector([f1, f2, (x2 + 16, f2[1]), (x2 + 16, f1[1])], floor=PF, ceil=PF + 96, light=150, wall="AJXA", ftex="AJXAF",
             ctex="AJXAF")
    S.line((x2 + 16, f1[1]), (x2 + 16, f2[1]), mid="TANROCK2" if now else "AJ22FS", dontpegbottom=True)
    S.line(f1, f2, upper=W, dontpegtop=True)
    # the doorway in the west wall
    a, b = WAY
    S.sector([a, b, (x1 - 16, b[1]), (x1 - 16, a[1])], floor=PF, ceil=PF + 96, light=150, wall="AJTRIM", ftex="AJTRIMF",
             ctex="AJTRIMF")
    S.line(a, b, upper=W, dontpegtop=True)
    d1, d2 = DOOR
    if now:
        S.line((x1 - 16, a[1]), (x1 - 16, b[1]), mid="TANROCK2", dontpegbottom=True)
        S.sector(rect(d1, 992, d2, 1000), floor=D, ceil=D + 96, light=light, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
        S.line((d1, 1000), (d2, 1000), mid="AJ22GSN", dontpegbottom=True)
        return
    reveal = dict(floor=D, light=light - 16, ftex="AJTRIMF", ctex="AJTRIMF")
    S.sector(rect(d1, 992, d2, 996), ceil=D + 96, wall="AJTRIM", **reveal)
    S.sector(rect(d1, 996, d2, 1004), ceil=D + 84, wall="AJ22GS", **reveal)          # its shutter, up
    for x in DOOR:
        S.line((x, 996), (x, 1004), mid="AJTRIM")
    S.sector(rect(d1, 1004, d2, 1008), ceil=D + 96, wall="AJTRIM", **reveal)
    well = dict(ceil=PF + 112, light=176, wall="AJBRICK", ftex="AJSTEEL", ctex="AJBOARD")
    S.sector(rect(-112, 1008, -48, b[1]), floor=D, **well)
    ajarmap.stairs(S, (-48, a[1]), (-48, b[1]), (1, 0), D, PF - D, steps=4, depth=32, **well)


def fixtures(t):
    """PINK's far side (shut at both times), the stair's cause and its catch."""
    t.far((X, Y + 96), (X, Y + 160), (-1, 0), PINK, floor=PF)
    for c in t.copies:
        c.line((X, Y + 96), (X, Y + 160), upper=WALLS[c.when], dontpegtop=True)
    t.cause(256, 1040, CAUSE, 2, tag=TAG, start=0)
    t.lever(*CATCH, CAUSE, foot=False, tex=LEVER)


def iron(m, S, when, light, control):
    """The porch's roof and the stair, 3D floors in the yard at one time, once the garage's face is drawn. Returns the
    tags used."""
    k0 = FIRST_TAG + (0 if when == THEN else 5)
    y1, y2 = STAIR_Y
    slabs = [(a, b, *stair.TREAD_Y, down, up, THICK) for a, b, down, up in stair.TREADS]
    slabs.append((*stair.LANDING[:2], y1, y2, stair.LANDING[2], stair.LANDING[2], LANDING_THICK))
    edges = sorted({v for s in slabs for v in s[:2]} | {PORCH[0], PORCH[2]})
    for i, b in list(square22.sectors_in(m, (-512, y1, 512, y2), S).items()):
        lx, rx = b[0], b[2]
        cuts = [e + S.dx for e in edges if lx < e + S.dx < rx]
        for j, (c1, d1, c2, d2) in square22.split_rect(m, i, [lx, *cuts, rx], [b[1], b[3]],
                                                       lambda *a: None) if cuts else [(i, b)]:
            if stair.TREADS[0][0] <= c1 - S.dx and c2 - S.dx <= stair.TREADS[-1][1]:       # the strings' strips
                ys = [e + S.dy for e in stair.TREAD_Y if d1 < e + S.dy < d2]
                square22.split_rect(m, j, [c1, c2], [d1, *ys, d2], lambda *a: None)
    cx, cy = control
    side, flat = IRON[when]
    for k, (x1, x2, ya, yb, down, up, thick) in enumerate(slabs):
        under = square22.sectors_in(m, (x1, ya, x2, yb), S)
        assert sum((b[2] - b[0]) * (b[3] - b[1]) for b in under.values()) == (x2 - x1) * (yb - ya), (when, x1, x2)
        for i in under:
            s = m.sectors[i]
            ids = str(s["raw"].get("moreids", "")).split()
            s["raw"] = dict(s["raw"], moreids=" ".join(ids + [str(k0 + k)]))
        y = cy + 96 * k
        moves = {} if up == down else dict(id=TAG, raw=ajarthen.heights(floors=(up - thick, down - thick), ceils=(up, down)))
        m.sector(rect(cx, y, cx + 64, y + 64), floor=up - thick, ceil=up, light=light, wall=side, ftex=flat, ctex=flat,
                 **moves)
        m.line((cx, y), (cx, y + 64), special=160, args=(k0 + k, 1, 1, 255))
    square22.roof3d(m, list(square22.sectors_in(m, PORCH, S)), *ROOF, tag=k0 + 4, control=(cx, cy + 96 * 4), light=light,
                    sides="AJTRIM")
    return range(k0, k0 + 5)


# what lies in the room: NOW MAP10's things; THEN the crew's stock (NOW's coordinates)
NOW_THINGS = [(256, 1112, 83), (160, 1292, 2013), (352, 1292, 17), (352, 1112, 17)]
CRATES = [(352, 1280, 400, 1328), (304, 1296, 336, 1328)]       # THEN, 24 high: a step
THEN_THINGS = [(376, 1304, 2046), (320, 1310, 2008), (376, 1104, 2018), (376, 1140, 2049), (330, 1100, 2008)]
