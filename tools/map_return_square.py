"""MAP28 "Return to Depot", the last part, "The last bus" (PLAN.md, "MAP28: Vadim's answers of 2026-12-08; the last
part: the square at night", and "MAP28: the last part, "The last bus", as built"). tools/map_return_depot.py calls
build() at the end of part 3, while every copy's points lie part 3's DY (1024) north (map_return_depot.build).

THEN only, the night of the 13th: MAP22's lane, bus 10, the square, the shelter, the stair and the night room, each at
MAP22's own coordinates moved by (2176, 704) as the yard is (Z(); NOW's coordinates in the map: MAP22's + (2176, 1728)),
in what MAP22 writes there THEN (its look 1, Working Day: the AJJ1... names, read from MAP22's built map), in the dark
under MAP07's stars, its lamps lit. Two doors have faces of their own, MAP22's without the lock plates (MAP28 has no
numbered keys): the brass door AJ28DBD, the museum's door AJ28DMD (gfx_return_depot.make_last). Nothing of NOW, no
monster, no pick-up, no secret.

The bus at night: every door of it is a line, and at a quarter to midnight only the night line runs. Doors 1, 2, 3, 5,
6 (the south face, onto the square), 7 and 8 (the north face, onto the lane) have their blinds down (a body in the
door's opening, the night slats AJNSHT behind a lip 4 deep; their plates as MAP22's): USE says "This line does not run
at night." (map28depot.zs Map28DepotVoice 2). Door 4 (the south face) is LINE N4, 23.30 - 4.30 (its plate AJ28DN4, the
shelter's timetable AJ28DT4): its blind is up, it is a frame (127, THEN alone) and VIOLET hangs in it from the start.
VIOLET's far side is the west end of the night room (225: far_id(VIOLET) + 20, THEN alone), the brass frame (128) its
east end (ajarmap.way_home, VIOLET only, as MAP22's for BLUE): the room clean, nothing across it. The shelter's brass
door (MAP22's place, its skin without the locks) is bolted on the stair's side (ajarmap.bolted, sector tag BRASS_TAG):
from the square USE says "Bolted on the other side. / It opens from the stair." (Map28DepotVoice 3); from the stair it
opens and stays open.

The way out, four moves: through VIOLET on the bus into the night room with empty hands; down the stair, the bolt
drawn; VIOLET taken off the bus; up the stair and into the brass frame (AjarHandler.ComeHome ends the level).

Ids: frames 127 (door 4) and 128 (the brass frame), both THEN alone; far side 225 (THEN alone); thing ids BUS_VOICE 2964 and BRASS_VOICE 2965, the brass door's
sector tag BRASS_TAG 2966.
"""
import ajarmap
from ajarmap import VIOLET

MX, MY = 2176, 704                      # MAP22's coordinates -> part 3's frame (as the yard: map_return_depot.Y)
LINE = 64                               # the night room's floor (MAP22's LINE)
NX, NY = 304, -560                      # the night room's south-west corner (MAP22's)
DOOR4 = 127                             # door 4's frame (THEN alone)
BRASS_FRAME = 128                       # the night room's brass frame (THEN alone; not ajarmap.HOME, 190, which a map with
                                        # two times keeps clear of: ajarthen.check_ids, as MAP21's night room, 106)
VIOLET_FAR = ajarmap.far_id(VIOLET) + 20     # 225: VIOLET's far side THEN (Times.far's id THEN)
BUS_VOICE, BRASS_VOICE, BRASS_TAG = 2964, 2965, 2966
BUS_H = ajarmap.BUS_H
SKY = dict(ceil=BUS_H, ctex="F_SKY1")   # nothing taller than the bus (ajarmap.bus, free)

# what MAP22 writes THEN (look 1), by what it is
FENCE, MUSEUM, MUSEUM_WIN = "AJJ1QF0", "AJJ1MS0", "AJJ1MW0"
SHELTER, KIOSK = "AJJ1SS0", "AJJ1KS0"
LANE_BRICK = "AJJ1DB1"                  # the depot's brick on the lane's side (under the DEPOT porch)
EDGE = dict(shelter="AJJ1SF0", kiosk="AJJ1KF0", museum="AJJ1MF0", depot="AJJ1DF0")
ASPHALT, SLABS, SOFFIT = "AJJ1AS", "AJJ1PV", "AJJ1SC"
SEAT = dict(ftex="AJJ1BE", side="AJJ1BE0", floor=16)
FIRST_AID, HANDLE = "AJJ1FQ0", "AJJ1HQ0"
BRASS_SKIN = "AJ28DBD"                  # the shelter's brass door, look 1's (LINE 6 over it), no lock plates: no keys here
MUSEUM_DOOR = "AJ28DMD"                 # the museum's door, AJQMD1's face with the plain leaf: no lock plate 1
POSTERS = [((-192, -640), (-128, -640), "AJJ1P00"),     # the notice on the square's south fence
           ((-448, 448), (-384, 448), "AJJ1P01"),       # the playbill on the lane's north fence
           ((256, 448), (320, 448), "AJJ1P02"),         # the hotel's bill, the same fence
           ((640, 64), (640, 128), "AJJ1P03")]          # the museum's bill on the east fence
# MAP28's own (tools/gfx_return_depot.py, make_last)
PAPER = "AJ28DKP"                       # the kiosk's shut front, the 13th's paper in its glazed board
TIMETABLE = "AJ28DT4"                   # the shelter's timetable: line 4 N4 23.30 - 4.30 (MAP22's has a dash)
PLATE4 = "AJ28DN4"                      # door 4's route plate: N4, 23.30 - 4.30 (MAP22's is blank)
BLIND = "AJNSHT"                        # the night slats THEN (the halt's lines' shutters)
LAMP = 2028
DECOR = dict(tub=20220, bin=20221, stand=20222)     # MAP22's decor (town.zs), look 1; the stand's args[0] 5: 23.45
STAND_AT_2345 = 5

LAMPS = [(-480, -176), (192, -80), (-480, -608), (192, -608), (480, -80), (-616, 424), (616, 424),   # MAP22's
         (-256, 424), (288, 424)]                                                                  # the lane at night
POOLS = ((112, 25), (80, 50), (48, 80))  # MAP10's pools (map_return_depot.MAP10_POOLS)
SPOTS = [("tub", 0, -384), ("tub", 0, 320), ("tub", -476, -456), ("tub", -476, -280),
         ("bin", -216, -384), ("bin", 208, -384), ("bin", -216, 320), ("bin", 216, 320)]   # MAP22's (look22.SPOTS)
STOP_POST = (208, -232)                  # the stop's post and its clock (MAP22's stand)
NIGHT = dict(light=150, wall="AJXW2", ftex="AJXG2", ctex="AJXC2")


def Z(p):
    return (p[0] + MX, p[1] + MY)


def ZB(b):
    return (b[0] + MX, b[1] + MY, b[2] + MX, b[3] + MY)


def pools(spots, base, box):
    out = []
    for d, up in POOLS:
        for x, y in spots:
            a, b, c, e = max(x - d, box[0]), max(y - d, box[1]), min(x + d, box[2]), min(y + d, box[3])
            if a < c and b < e:
                out.append(((a, b, c, e), dict(light=min(255, base + up))))
    return out


def porch(th, box, tex, sides):
    x1, y1, x2, y2 = box
    ends = dict(S=((x1, y1), (x2, y1)), E=((x2, y1), (x2, y2)), N=((x2, y2), (x1, y2)), W=((x1, y2), (x1, y1)))
    for side in sides:
        th.line(*map(Z, ends[side]), upper=tex, exact=True)


def piece(th, a, b, **k):
    """A wall piece showing one picture: exact, so that a cut across it (a pool's edge) shows each part's own share."""
    th.cut(Z(a), Z(b))
    th.line(Z(a), Z(b), **dict(dict(exact=True), **k))


def blind(th, a, b, into, light, voice):
    """A door of the bus with its blind down: a lip 4 deep (the door's opening, 96 high, so that its plate stays over
    it), then the blind, a body 8 deep from the ground to the lintel (ceiling on its floor) showing the slats."""
    off = lambda p, d: (p[0] + into[0] * d, p[1] + into[1] * d)
    a2, b2, a3, b3 = off(a, 4), off(b, 4), off(a, 12), off(b, 12)
    th.sector([a, b, b2, a2], floor=0, ceil=96, light=light, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    th.sector([a2, b2, b3, a3], floor=0, ceil=0, light=light, wall=BLIND, ftex="AJTRIMF", ctex="AJTRIMF")
    th.line(a2, b2, upper=BLIND, dontpegtop=True)
    th.line(a, b, special=130, args=(BUS_VOICE,), playeruse=True, repeatspecial=True)


def build(m, t, *, LANE_LIGHT, LOCKED_TID, VOICE_T):
    th = t.then
    lt = LANE_LIGHT
    MEASURE = []

    # --- the square south of the bus: the kiosk's canopy, the museum's porch, two seats; its lamps' pools
    box = (-512, -640, 224, -48)
    ajarmap.fitted(th, ZB(box), [(ZB(r), ch) for r, ch in pools(LAMPS, lt, box) + [
        ((-448, -640, -256, -576), dict(ceil=128, ctex=SOFFIT, wall=KIOSK)),          # before the kiosk: its canopy
        ((-512, -432, -448, -304), dict(ceil=128, ctex="AJBOARD", wall=MUSEUM)),      # before the museum's door
        ((-192, -400, -64, -368), SEAT), ((64, -400, 192, -368), SEAT)]],
        floor=0, light=lt, ftex=ASPHALT, wall=FENCE, **SKY)
    porch(th, (-448, -640, -256, -576), EDGE["kiosk"], "NEW")
    porch(th, (-512, -432, -448, -304), EDGE["museum"], "NES")
    for a, b in (((-512, -640), (-512, -432)), ((-512, -304), (-512, -128))):    # the museum's side of the square
        piece(th, a, b, mid=MUSEUM)
    for a, b in (((-512, -432), (-512, -400)), ((-512, -336), (-512, -304))):    # its wall under the porch (ceiling 128):
        th.line(Z(a), Z(b), dontpegbottom=True)                                   # laid from the ground, its plinth level
    for y in (-576, -256):
        piece(th, (-512, y), (-512, y + 64), mid=MUSEUM_WIN)
    # the museum's door, locked for the night (MAP22's face, AJQMD1, without its lock plate: AJ28DMD)
    piece(th, (-512, -400), (-512, -336), mid=MUSEUM_DOOR, special=130, args=(LOCKED_TID,), playeruse=True,
          repeatspecial=True)
    # the kiosk, shut: its front (the door a plain piece THEN, as MAP22's), the day's paper in the middle piece, the
    # window barred with its shutter down (nothing behind it)
    piece(th, (-448, -640), (-384, -640), mid=KIOSK)
    # (a lamp's pool cuts this piece at x -368; PAPER is drawn at twice the size, and an exact line's offset is the
    # world's, not the texture's: so the west 16 is laid by hand, its offset 48 world = 96 texels)
    piece(th, (-384, -640), (-320, -640), mid=PAPER, exact=False)
    piece(th, (-384, -640), (-368, -640), mid=PAPER, exact=False, sideuser=dict(offsetx_mid=96.0))
    wa, wb = Z((-320, -640)), Z((-256, -640))
    o8 = lambda p, d: (p[0], p[1] - d)
    th.sector([wa, wb, o8(wb, 8), o8(wa, 8)], floor=32, ceil=96, light=170, wall="AJTRIM", ftex="AJTRIMF",
              ctex="AJTRIMF")
    th.line(wa, wb, mid="AJWIN", midboth=True, blocking=True, upper=KIOSK, lower=KIOSK, dontpegtop=True,
            dontpegbottom=True)
    th.sector([o8(wa, 8), o8(wb, 8), o8(wb, 16), o8(wa, 16)], floor=32, ceil=32, light=170, wall="AJ22FS",
              ftex="AJTRIMF", ctex="AJTRIMF")
    th.line(o8(wa, 8), o8(wb, 8), upper="AJ22FS", dontpegtop=True)
    for a, b, tex in POSTERS[:1]:
        piece(th, a, b, mid=tex)
    # the first-aid post on the square's east wall, facing the bus: its niche, the roll shutter down, the handle
    # "Locked for the night." (MAP22's place; the yard's post's way)
    a, b = Z((224, -256)), Z((224, -320))
    sill, top = 40, 120
    nook = dict(floor=sill, light=lt - 16, ftex="AJTRIMF", ctex="AJTRIMF")
    ox = lambda p, d: (p[0] + d, p[1])
    th.sector([a, b, ox(b, 4), ox(a, 4)], ceil=top, wall="AJTRIM", **nook)
    th.sector([ox(a, 4), ox(b, 4), ox(b, 12), ox(a, 12)], ceil=sill, wall="AJ22FS", **nook)
    th.sector([ox(a, 12), ox(b, 12), ox(b, 32), ox(a, 32)], ceil=top, wall="AJTRIM", **nook)
    for p in (a, b):
        th.line(ox(p, 4), ox(p, 12), mid="AJTRIM")
    th.line(a, b, upper=FIRST_AID, lower=FENCE, dontpegtop=True, dontpegbottom=True, exact=True)
    piece(th, (224, -384), (224, -320), mid=HANDLE, exact=True, special=130, args=(LOCKED_TID,), playeruse=True,
          repeatspecial=True)

    # --- the shelter: its roof, the timetable, the route board, the brass door
    box = (224, -208, 512, -48)
    roof = dict(ceil=128, ctex=SOFFIT, wall=SHELTER)
    ajarmap.fitted(th, ZB(box), [(ZB(r), ch) for r, ch in pools(LAMPS, lt + 10, box) + [
        ((256, -208, 512, -144), roof), ((448, -208, 512, -48), roof)]],
        floor=0, light=lt + 10, ftex=SLABS, wall=FENCE, **SKY)
    for a, b in (((256, -144), (448, -144)), ((256, -208), (256, -144)), ((448, -144), (448, -48)),
                 ((448, -48), (512, -48))):
        th.line(Z(a), Z(b), upper=EDGE["shelter"], exact=True)
    piece(th, (448, -208), (512, -208), mid=TIMETABLE)
    for i in range(8):                                   # the route board: the day lines' lamps dark, N4's VIOLET's
        n = i + 1
        p, q = Z((512, -56 - 16 * i)), Z((512, -72 - 16 * i))
        th.cut(p, q)
        th.line(p, q, mid=f"AJR{n}0", exact=True, **(dict(id=600 + DOOR4) if n == 4 else {}))

    # --- the bus, free in the middle: the ground past its two ends, the lane behind it
    for box in ((-640, -48, -400, 192), (400, -48, 640, 192)):
        ajarmap.fitted(th, ZB(box), [(ZB(r), ch) for r, ch in pools(LAMPS, lt, box)], floor=0, light=lt,
                       ftex=ASPHALT, wall=FENCE, **SKY)
    box = (-640, 192, 640, 448)
    ajarmap.fitted(th, ZB(box), [(ZB(r), ch) for r, ch in pools(LAMPS, lt, box) + [
        ((416, 384, 512, 448), dict(ceil=128, ctex="AJBOARD", wall=LANE_BRICK)),     # under the depot's porch
        ((-192, 304, -64, 336), SEAT), ((64, 304, 192, 336), SEAT)]],
        floor=0, light=lt, ftex=ASPHALT, wall=FENCE, **SKY)
    porch(th, (416, 384, 512, 448), EDGE["depot"], "SEW")
    for a, b, tex in POSTERS[1:]:
        piece(th, a, b, mid=tex)
    wx1, wx2 = 432, 496                                  # the wicket's foot: 48 up into its passage
    th.line(Z((wx1, 448)), Z((wx2, 448)), lower=LANE_BRICK, upper="AJTRIM")
    bus = dict(floor=0, free=True, livery="E", light=lt + 20, ftex=SLABS)
    south = ajarmap.bus(th, *Z((-400, 0)), face=1, first=1, **bus)
    north = ajarmap.bus(th, *Z((-400, 144)), face=-1, first=7, slots=(4, 1), **bus)
    ajarmap.bus_ends(th, *Z((-400, 0)), livery="E")
    doors = {n + 1: mouth for n, mouth in enumerate(south)}
    doors[7], doors[8] = north
    for n, (a, b) in sorted(doors.items()):
        if n != 4:
            blind(th, a, b, (0, 1) if n <= 6 else (0, -1), lt + 10, BUS_VOICE)
    th.thing(*Z((0, -24)), VOICE_T, id=BUS_VOICE, args=(2,))     # (on the strip before the south face)
    # door 4: LINE N4, its blind up, a frame of this time alone, VIOLET in it
    t.frame(*doors[4], (0, 1), DOOR4, only=t.then.when)
    th.line(*doors[4], upper=PLATE4, exact=True)
    ajarmap.door(m, VIOLET, *th.P(Z((64, 8))), frame=DOOR4)

    # --- the stair up from the brass door (MAP22's: four steps of 16) and its landing under the night room
    PASSAGE = dict(light=170, wall="AJXW2", ftex="AJXG2", ctex="AJXC2")
    ajarmap.stairs(th, Z((288, -224)), Z((448, -224)), (0, -1), 0, LINE, steps=4, depth=16, ceil=LINE + 96, **PASSAGE)
    th.sector([Z(p) for p in ((288, -304), (288, -288), (448, -288), (448, -304))], floor=LINE, ceil=LINE + 96,
              **PASSAGE)
    # the brass door at the stair's foot, bolted on the stair's side (after the shelter and the stair: a line's front side
    # is the sector laid first, and the bolt's line is used from the door's own side, the stair's)
    ba, bb = Z((288, -208)), Z((352, -208))
    ajarmap.bolted(m, th.P(ba), th.P(bb), (0, -1), 0, BRASS_TAG)
    th.line(ba, bb, upper=BRASS_SKIN, dontpegtop=True, exact=True, special=130, args=(BRASS_VOICE,), playeruse=True,
            repeatspecial=True)
    th.thing(*Z((320, -200)), VOICE_T, id=BRASS_VOICE, args=(3, BRASS_TAG))
    # --- the night room, clean (ajarmap.way_home): VIOLET's far side in its west end, the brass frame in its east end
    t.used(VIOLET_FAR, "far side VIOLET (THEN alone)")
    t.used(BRASS_FRAME, "the brass frame (THEN alone)")
    ajarmap.way_home(m, *th.P(Z((NX, NY))), VIOLET, far=VIOLET_FAR, only=True, floor=LINE, frame=BRASS_FRAME)
    th.line(Z((304, NY + 256)), Z((448, NY + 256)), upper="AJXW2", dontpegtop=True)
    for xx in (NX, NX + 320):                            # over the far side and the frame, the room's wall
        th.line(Z((xx, NY + 96)), Z((xx, NY + 160)), upper="AJXW2", dontpegtop=True)

    # --- lamps, MAP22's decor, the stop's post with its clock at a quarter to twelve
    for p in LAMPS:
        th.thing(*Z(p), LAMP)
    for kind, x, y in SPOTS:
        th.thing(*Z((x, y)), DECOR[kind], angle=0, args=(1,))
    th.thing(*Z(STOP_POST), DECOR["stand"], angle=0, args=(STAND_AT_2345,))

    MEASURE.append("MAP28 the last part: MAP22's square THEN at night (MAP22 + (2176, 1728) in NOW's coordinates); "
                   f"door 4 frame {DOOR4} with VIOLET, VIOLET's far side {VIOLET_FAR}, the brass frame {BRASS_FRAME}, "
                   f"the brass door's tag {BRASS_TAG}")
    return MEASURE
