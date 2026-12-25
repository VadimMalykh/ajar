"""MAP22: PINK's room over the depot, at both times, and the fire stair that leads up to it (PLAN.md, "MAP22: PINK's
room over the depot, finished"). MAP10's room (map_hinges10: ajarmap.way_longer at (96, 1072), its floor PF 144,
the hole through the garage's face, the porch in the yard under it) built in MAP22's NOW coordinates, S the copy.

  THEN  the field-trial crew's issue room: in by a doorway in the garage's face (DOOR), up a stair inside the garage to
        a doorway in the room's west wall (WAY); at the hole, its loading door, the stair's catch.
  NOW   MAP10's room, a counted secret: the doorway in the face shut (its shutter down, rusted), WAY filled with stone.

The fire stair, the sixth of MAP22's long causes (CAUSE 2215; 0 up, the start; 1 down): three iron treads, 3D floors whose
control sectors the cause moves (floor and ceiling together), in both copies, and a landing before the hole that stays.
Its iron and the measures the yard has in other maps too: pinkyard22.py; the flight's: pinkstair22.py; its strings, handrail and counterweight a model (gfx_firestair22.py; map22.zs,
AjarFireStair). Heard by map22.zs (StairSound): the control sectors lie off the map, where then.zs's rule would sound
them.

THEN's walls, furniture and the plate over the doorway: gfx_crew22.py. No frame and nothing to put a door down on, at
either time: in tools/puzzle22.py the room is two regions, pinkT and pinkN, and the stair a cause.
"""
import ajarmap
import map_hinges10 as ten
from ajarmap import PINK
from ajarthen import NOW, THEN
from pinkyard22 import CATCH, CAUSE, D, DOOR, HOLE, LEVER, PF, SIGN, TAG, WALLS, WAY, X, Y, crew_door, filled_way
from pinkyard22 import iron                                             # noqa: F401 (map_dayreturn calls it from here)
from udmf import rect

assert (D, PF, X, Y) == (ten.D, ten.PF, 96, 720 + ten.DY)               # MAP10's room, in the one place with its yard
CEIL = PF + 160
COUNTER = (X, 1240, X + 144, 1264)      # THEN, the issue counter: from the west wall, 48 of floor behind it, 64 past its end
STEP = 40                               # ... its height
ALIGNED = {"AJ22PW0", "AJ22PH0", "AJ22PS0"}             # (laid by world position)
ROOM = dict(floor=PF, ceil=CEIL, wall="AJXW2", ctex="AJXC2")


def rooms(S, t, now, light):
    """The room, the hole, and THEN the way in, at one time; before square22.garage() draws the garage's face."""
    x1, y1, x2, y2 = X, Y, X + 320, Y + 256
    look = dict(ROOM, light=160 if now else 192, ftex="AJXG2" if now else "AJBOARD")
    W = WALLS[NOW if now else THEN]
    look.update(wall=W, ctex="AJXC2" if now else "AJBOARD")
    if now:
        look["color"] = ten.ROSE
        for a, b, more in ((y1, y1 + 96, {}), (y1 + 96, y1 + 160, dict(ftex="AJXR2", special=1024)), (y1 + 160, y2, {})):
            S.sector(rect(x1, a, x2, b), **dict(look, **more))
        S.sector(rect(*HOLE), floor=PF, ceil=PF + 96, light=light, wall="AJBRICK", ftex="AJTRIMF", ctex="AJTRIMF")
    else:
        ajarmap.fitted(S, (x1, y1, x2, y2), [(box, dict(floor=PF + 24, ftex="AJWOOD", side="AJWOOD")) for box in CRATES]
                       + [(COUNTER, dict(floor=PF + STEP, ftex="AJJ1BW", side="AJ22CT0"))], **look)
        cx1, cy1, cx2, cy2 = COUNTER
        for a, b, tex in (((cx1, cy1), (cx2, cy1), "AJ22CT0"), ((cx2, cy1), (cx2, cy2), "AJ22CE0"),
                          ((cx2, cy2), (cx1, cy2), "AJ22CT0")):
            S.line(a, b, lower=tex, exact="lower")
        # the hole, its loading shutter rolled up in its head
        h1, h2, h3, h4 = HOLE
        S.sector(rect(h1, h2, h3, h2 + 8), floor=PF, ceil=PF + 84, light=light, wall="AJ22GS", ftex="AJTRIMF", ctex="AJTRIMF")
        for x in (h1, h3):
            S.line((x, h2), (x, h2 + 8), mid="AJTRIM")
        S.sector(rect(h1, h2 + 8, h3, h4), floor=PF, ceil=PF + 96, light=light, wall="AJ22PH0", ftex="AJTRIMF", ctex="AJTRIMF")
        for x, y, part, angle, solids, radius, height in FURNITURE:
            S.thing(x, y, PART_T, angle=angle, args=(part,))
            for sx, sy in solids:
                S.thing(sx, sy, SOLID_T, args=(-1, 0, radius, height))
    S.line((HOLE[0], Y), (HOLE[2], Y), upper=W, dontpegtop=True)
    # the east wall's brass frame, as MAP10's: stone in it NOW; THEN a roll shutter down in it (the first-aid posts')
    f1, f2 = (x2, y1 + 96), (x2, y1 + 160)
    S.sector([f1, f2, (x2 + 16, f2[1]), (x2 + 16, f1[1])], floor=PF, ceil=PF + 96, light=150, wall="AJXA", ftex="AJXAF",
             ctex="AJXAF")
    S.line((x2 + 16, f1[1]), (x2 + 16, f2[1]), mid="TANROCK2" if now else "AJ22FS", dontpegbottom=True)
    S.line(f1, f2, upper=W, dontpegtop=True)
    if now:
        filled_way(S)
        crew_door(S, light, NOW)
        return
    # the doorway in the west wall
    a, b = WAY
    S.sector([a, b, (x1 - 16, b[1]), (x1 - 16, a[1])], floor=PF, ceil=PF + 96, light=150, wall="AJTRIM", ftex="AJTRIMF",
             ctex="AJTRIMF")
    S.line(a, b, upper=W, dontpegtop=True)
    # the way in: the doorway in the garage's face, its shutter up; the stair inside
    d1, d2 = DOOR
    reveal = dict(floor=D, light=light - 16, ftex="AJTRIMF", ctex="AJTRIMF")
    S.sector(rect(d1, 992, d2, 996), ceil=D + 96, wall="AJTRIM", **reveal)
    S.sector(rect(d1, 996, d2, 1004), ceil=D + 84, wall="AJ22GS", **reveal)
    for x in DOOR:
        S.line((x, 996), (x, 1004), mid="AJTRIM")
    S.sector(rect(d1, 1004, d2, 1008), ceil=D + 96, wall="AJTRIM", **reveal)
    S.line((d1, 992), (d2, 992), upper=SIGN[THEN], dontpegtop=True)
    well = dict(ceil=PF + 112, wall="AJ22PS0", side="AJTRIM", ftex="AJSTEEL", ctex="AJBOARD")
    # (each in two at BAY_FRAME, the line of the fitters' trial frame beside it, its far end when a door hangs there: his
    # renderer clips nothing behind a portal, and a sector across that line would be drawn in the doorway: portalcheck.py)
    for y1, y2 in ((1008, BAY_FRAME), (BAY_FRAME, b[1])):
        S.sector(rect(-112, y1, -48, y2), floor=D, light=176, **well)
    for y1, y2 in ((a[1], BAY_FRAME), (BAY_FRAME, b[1])):                       # (under its lamp)
        ajarmap.stairs(S, (-48, y1), (-48, y2), (1, 0), D, PF - D, steps=4, depth=32, light=208, **well)
    S.line((d1, 1008), (d2, 1008), upper="AJ22PS0", dontpegtop=True)
    S.line((-112, b[1]), (80, b[1]), mid="AJ22PN0", exact=True)
    S.line((-48, a[1]), (80, a[1]), mid="AJ22PU0", exact=True)


def fixtures(t):
    """PINK's far side (shut at both times), the stair's cause and its catch."""
    t.far((X, Y + 96), (X, Y + 160), (-1, 0), PINK, floor=PF)
    for c in t.copies:
        c.line((X, Y + 96), (X, Y + 160), upper=WALLS[c.when], dontpegtop=True)
    t.cause(256, 1040, CAUSE, 2, tag=TAG, start=0)
    t.lever(*CATCH, CAUSE, foot=False, tex=LEVER)


# what lies in the room: NOW MAP10's things; THEN the crew's stock (NOW's coordinates)
NOW_THINGS = [(256, 1112, 83), (160, 1292, 2013), (352, 1292, 17), (352, 1112, 17)]
CRATES = [(352, 1280, 400, 1328), (304, 1296, 336, 1328)]       # THEN, 24 high: a step
THEN_THINGS = [(376, 1304, 2046), (320, 1310, 2008), (392, 1112, 2018), (376, 1144, 2049), (336, 1124, 2008)]
# THEN's furniture, models of the trial bay's kit (gfx_crew22; AjarBayPart, solid by AjarEve27Solid's unseen): x, y, part,
# angle, its solids, their radius and height
PART_T, SOLID_T = 20670, 20302
BAY_FRAME = 1104                        # y of the trial bay's frame (x -224..-160; id 127 THEN)
FURNITURE = [
    (-80, 1120, 4, 0, (), 0, 0),                                                # the stairwell's handrail and lamp
    (168, 1252, 5, 0, (), 0, 0),                                                # the lamp over the counter
    (176, 1327, 6, 270, [(120 + 16 * k, 1320) for k in range(8)], 8, 88),       # the rack behind the counter
    (336, 1072, 7, 90, [(314 + 22 * k, 1082) for k in range(3)], 10, 74),       # the lockers
]
