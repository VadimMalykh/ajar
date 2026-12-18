"""The night lab (map NIGHT): MAP=NIGHT ./run.sh

A rules and engine lab for MAP28 "Return to Depot", parts 2 and 3 (PLAN.md, "MAP28 'Return to Depot': Vadim's
answers, the test rig, and what the two labs have to show", "The night lab (map NIGHT): what it has to show", and "The
night lab (built 2026-12-06)"). Two times as in the then and now lab (tools/ajarthen.py, Times(old=True): a colour
door left hanging THEN is an old door NOW): THEN is the night of the 13th (a night sky by a sky transfer, low light,
lamps), NOW is a quarter to noon forty years on (the map's own sky, MAP22's day). NOW's coordinates below; THEN is
4096 north. No look of its own: MAP11's looks as in the then lab (NOW look 3, THEN look 2).

Lines by the clock (src/zscript/night.zs, NightClock, NightLine, NightFixture):
  the street  x -1536..1024, y 0..640, under the sky. The player starts THEN at (560, 120) facing north.
    The stop (x 0..1024): its north wall (y 640) has three shutters, each a mouth (8 deep, its lintel at 96), a
    shutter (8 deep, sectors moved by a long cause, `hold`), then what lies behind:
      LINE 4 (a day line, FIRST 5.30 LAST 23.10)  x 128..192: a fixed doorway to the near bank (n 1 NOW, 2 THEN)
      LINE N4 (a night line, FIRST 23.30 LAST 4.30)  x 448..512: a fixed doorway to the night end (n 3 NOW, 4 THEN)
      THE DOOR (FIRST 6.00 LAST 20.00)  x 768..832: frame 101 NOW / 121 THEN behind it
    The stop's clock on the same wall at x 320 (z 96..136), its winder (x 288..320) and its stop switch (x 320..352)
    under it, live THEN, dead NOW. Each line's hour plate over its mouth.
    The dispatcher's (x -1536..0): three small stops on the north wall, one line each, a clock beside each, all
    three driven by the master clock on the south wall (x -960), whose winder (x -1024..-992) and switch
    (x -928..-896) are there THEN:
      LINE 7 (FIRST 5.00 LAST 0.20)  x -1344..-1280 to closet A (n 5, 6)
      LINE 9 (FIRST 6.40 LAST 19.30)  x -960..-896 to closet B (n 7, 8)
      LINE N2 (FIRST 23.50 LAST 4.50)  x -576..-512 to closet C (n 9, 10)
  the night end  x 256..768, y 896..1152, roofed: LINE N4's far end in its south wall.
  closets A, B, C  y 896..1088 north of the dispatcher's: each line's far end in its south wall.
The clocks start at 0.40, going. A going clock THEN shows its hour, lit, its seconds hand going; NOW it stands at
11.45. A clock stopped THEN shows its hour at both times.

The bridge (night.zs, NightFelled, NightDeck):
  the near bank  x 1280..1792, y -256..768 under the sky, round the near tower: LINE 4's far end in its west wall
    (x 1280, y 224..288); BLUE's far side (202 / 222) in its south wall (x 1440..1504); where the ravine's culvert
    lets out (1440, -64). RED leans here THEN.
  the near tower  x 1616..1776, y 144..368 inside, roofed; in from the bank at x 1600 (y 224..288). Frames 103 / 123
    (north wall, x 1664..1728) and 104 / 124 (south wall). Its east side opens onto the deck (y 192..320): THEN a
    steel gate there (x 1776..1792), locked for the night (AjarThenLocked); NOW no gate.
  the deck  x 1792..1984 (192 long), y 192..320 (128 wide; parapets 8 wide and 40 high along both sides), floor 0,
    THEN new planks, NOW old ones. Sectors tagged 2891 NOW, 2892 THEN (NightDeck): felled, they go down into the
    ravine and come to rest, parapets and all, 8 over its floor (a wreck to step over, not a wall across it).
  the ravine  x 1792..1984, y -256..768, floor -128: its walls 128 high, nothing climbs out. At each end a culvert
    (x 1856..1920, y -320..-256 and 768..832, 96 high; monsters are kept out of them) whose teleport line (player
    only) puts the player on the near bank at the same time: two, since the deck standing parts the ravine.
  the far tower  x 2000..2160, y 144..368 inside, roofed; the deck comes in at x 1984..2000. Frame 102 / 122 in its
    east wall (y 224..288): the clocked door hung there shows NOW's tower and deck from THEN's. The lever THEN on the
    east wall beside it (y 304..368, cause 2890, NightFelled: down only). Out by its south wall (x 2048..2112).
  the far bank  x 1984..2560, y -256..128: RED's far side (201 / 221) in its south wall (x 2304..2368).
The stand (night.zs, NightStand; THEN only):
  the yard  x 2576..3072, y -256..256, in from the far bank at x 2560 (y -96..-32). The stand on its north wall:
    a rail line from x 2688 to 2816 at y 232 (a picture of two trestles and a rail; impassable), a door leaning
    against it faces south at (2752, 226). BLUE stands on it at the start. Frame 105 / 125 in the yard's south wall
    (x 2880..2944). In its east wall the chained wicket, a squeeze (y -96..-48), into the end (x 3088..3344).
Monsters NOW for play: two imps on the near bank, an imp in the night end, three imps, a demon and a knight on the
deck, a cacodemon over the ravine. The tests clear them and make their own.
The checks are src/zscript/nighttest.zs (MODE=1..7 tools/smoke.sh). The solver's model is tools/puzzle_night.py.
"""
import ajarmap
from ajarmap import RED, BLUE
from ajarthen import Times, NOW, THEN, LA, FL, FA, KL, KA, heights
from udmf import Map, rect

m = Map()
import gfx_institute
m.align |= gfx_institute.ALIGNED
t = Times(m, at=(0, 400), old=True)
t.light.update({NOW: 184, THEN: 112})        # (Times(light=) takes no dict with the times' numbers as keys)
for _c in t.copies:
    _c.light = t.light[_c.when]
OFF = t.off[1]

# --- the hours ------------------------------------------------------------------------------------------------------
NOON = 11 * 60 + 45                 # NOW every clock that went THEN stands at 11.45
START = 40                          # THEN the clocks go at 0.40


def mins(s):
    h, mi = s.split(".")
    return int(h) * 60 + int(mi)


def hm(v):
    return f"{v // 60}.{v % 60:02d}"


def in_service(v, first, last):
    """Is a line with these hours running at minute v? (A line whose last bus is after midnight wraps.)"""
    return first <= v < last if first < last else (v >= first or v < last)


# The lines: (plate number (night.zs PLATES), label, first, last, the clock that drives it)
STOP_CLOCK, MASTER, MINI = 2850, 2860, (2862, 2863, 2864)
LINES = [
    (0, "LINE 4", mins("5.30"), mins("23.10"), STOP_CLOCK),
    (1, "LINE N4", mins("23.30"), mins("4.30"), STOP_CLOCK),
    (2, "THE DOOR", mins("6.00"), mins("20.00"), STOP_CLOCK),
    (3, "LINE 7", mins("5.00"), mins("0.20"), MINI[0]),
    (4, "LINE 9", mins("6.40"), mins("19.30"), MINI[1]),
    (5, "LINE N2", mins("23.50"), mins("4.50"), MINI[2]),
]
DRIVER = {STOP_CLOCK: STOP_CLOCK, MASTER: MASTER, **{k: MASTER for k in MINI}}
CLOCKS = [STOP_CLOCK, MASTER] + list(MINI)
# every hour a clock face is drawn for (tools/gfx_night.py; night.zs builds the same list from the map's things):
# the clocks' start, every line's first and last, and a quarter to noon
HOURS = sorted({START, NOON} | {v for _, _, f, l, _ in LINES for v in (f, l)})


def row(driver):
    """A driving clock's day as a row of states, from START: [(minute, {plate: open})], one USE to the next."""
    lines = [ln for ln in LINES if DRIVER[ln[4]] == driver]
    changes = sorted({v for _, _, f, l, _ in lines for v in (f, l)})
    out, v = [], START
    for _ in range(len(changes) + 1):
        out.append((v, {p: in_service(v, f, l) for p, _, f, l, _ in lines}))
        v = next((c for c in changes if c > v), changes[0])
    return out


SHUT_TAG = {p: (2871 + 2 * p, 2872 + 2 * p) for p, *_ in LINES}      # a line's shutter: (THEN, NOW) cause tid = tag
SWITCH = {STOP_CLOCK: 2851, MASTER: 2861}                               # the stop switches
WINDER = {STOP_CLOCK: 2852, MASTER: 2865}                               # the winders
BRIDGE_CAUSE, DECK_NOW, DECK_THEN, GATE_LOCKED = 2890, 2891, 2892, 2893
STAND_TID, ESCAPE, ESCAPE_N = 2895, {NOW: 2896, THEN: 2897}, {NOW: 2886, THEN: 2887}
SKY_TAG = 2899
NIGHT_SKY = "AJ7SKY"                # MAP07's clear night (gfx_observatory)
CLOCK_T, FIXTURE_T, FELLED_T, DECK_T, STAND_T, LINE_T = 20380, 20381, 20382, 20383, 20384, 20385
SLATS = {NOW: "AJNSHN", THEN: "AJNSHT"}
DECK_FLAT = {NOW: "FLAT5_1", THEN: "FLAT5_2"}
RAIL_WALL = {NOW: "WOOD3", THEN: "WOOD1"}
WRECK_FLAT = "GRASS2"               # NOW the deck has lain forty years in the ravine (NightDeck, on landing)
ROCK, ROCK_FLAT = "TANROCK2", "RROCK09"

STREET = dict(wall=LA, ftex=FA, ctex="F_SKY1", ceil=160)
ROOF = dict(wall=LA, ftex=FA, ctex=KA, ceil=128)
TOWER = dict(wall=LA, ftex=FL, ctex=KL, ceil=160)
BANK = dict(wall=ROCK, ftex=FA, ctex="F_SKY1", ceil=192, side=ROCK)


def place(when, x, y, type, **k):
    t.by[when].thing(x, y, type, **k)


# --- the street -----------------------------------------------------------------------------------------------------
t.room((-1536, 0, 0, 640), **STREET)
t.room((0, 0, 1024, 640), **STREET)
# the sky transfer (THEN's night): on the line between the street's two halves, whose upper is never drawn
t.then.line((0, 0), (0, 640), special=190, args=(SKY_TAG, 255), upper=NIGHT_SKY)


def mouth(c, x, plate, wall_y=640, out=1):
    """A line's mouth and shutter in the wall at wall_y (out: +1 north, -1 south), x..x+64; returns the
    recess's mouth (where a doorway or a frame goes)."""
    y0, y1, y2 = wall_y, wall_y + 8 * out, wall_y + 16 * out
    _, _, first, last, clock = LINES[plate]
    start_open = in_service(START if c.then else NOON, first, last)
    c.room((x, min(y0, y1), x + 64, max(y0, y1)), floor=0, ceil=96, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF",
           light=c.light + 16)
    tag = SHUT_TAG[plate][0 if c.then else 1]
    c.room((x, min(y1, y2), x + 64, max(y1, y2)), floor=0, ceil=96 if start_open else 0, wall="AJTRIM",
           ftex="AJTRIMF", ctex="AJTRIMF", light=c.light + 16, id=tag, raw=heights(ceils=(0, 96), hold=True))
    c.line((x, y0), (x + 64, y0), upper=LA)
    for y in (y1, y2):
        c.line((x, y), (x + 64, y), upper=SLATS[c.when])
    # the line's thing (THEN) and its hour plate (night.zs draws the plate THEN and its NOW self) over the mouth
    if c.then:
        cause_then, cause_now = SHUT_TAG[plate]
        c.thing(x + 32, wall_y - out, LINE_T, angle=270 if out > 0 else 90, height=102,
                args=(clock, cause_then, cause_now, first, last), user_plate=plate)
        t.cause(x + 32, wall_y - 64 * out, cause_then, 2, tag=cause_then, start=1 if start_open else 0)
        t.cause(x + 40, wall_y - 64 * out, cause_now, 2, tag=cause_now,
                start=1 if in_service(NOON, first, last) else 0)
    return (x, y2), (x + 64, y2)


def clock(x, y, tid, *, angle, scale=100, master=0, is_master=False, winder=None, switch=None):
    """A clock on the wall THEN at x, y (its bottom at 96), driven by `master` if given; `winder` and `switch` the
    wall pieces (a, b) of its fixtures (USE there THEN works them; NOW they are dead)."""
    t.then.thing(x, y, CLOCK_T, id=tid, angle=angle, height=96, args=(START, master, scale, 1 if is_master else 0, 0))
    for kind, piece, ftid in ((0, winder, WINDER.get(tid)), (1, switch, SWITCH.get(tid))):
        if not piece:
            continue
        a, b = piece
        t.cut(a, b)
        t.then.line(a, b, special=130, args=(ftid,), playeruse=True, repeatspecial=True)
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        dx, dy = (0, -1) if angle == 270 else (0, 1)
        t.then.thing(mx + dx, my + dy, FIXTURE_T, id=ftid, angle=angle, height=40, args=(tid, kind))


def stop_street(c):
    # the stop: LINE 4, LINE N4, THE DOOR
    m4 = mouth(c, 128, 0)
    n4 = mouth(c, 448, 1)
    dr = mouth(c, 768, 2)
    ajarmap.doorway(m, 1 if c.now else 2, c.P(m4[0]), c.P(m4[1]), (0, 1), 0,
                    c.P((1280, 224)), c.P((1280, 288)), (-1, 0), 0)
    ajarmap.doorway(m, 3 if c.now else 4, c.P(n4[0]), c.P(n4[1]), (0, 1), 0,
                    c.P((448, 896)), c.P((512, 896)), (0, -1), 0)
    # the dispatcher's: three small stops
    for k, (x, closet) in enumerate(((-1344, -1408), (-960, -1024), (-576, -640))):
        mm = mouth(c, x, 3 + k)
        ajarmap.doorway(m, 5 + 2 * k + (0 if c.now else 1), c.P(mm[0]), c.P(mm[1]), (0, 1), 0,
                        c.P((x, 896)), c.P((x + 64, 896)), (0, -1), 0)
    return dr


t.both(stop_street)
for n in range(1, 11):
    t.used(150 + n, f"line doorway {n}")
    t.used(250 + n, f"line doorway {n}, far end")
t.frame((768, 656), (832, 656), (0, 1), 101)
clock(320, 639, STOP_CLOCK, angle=270, winder=((288, 640), (320, 640)), switch=((320, 640), (352, 640)))
clock(-960, 1, MASTER, angle=90, scale=140, is_master=True, winder=((-1024, 0), (-992, 0)), switch=((-928, 0), (-896, 0)))
for k, x in enumerate((-1344, -960, -576)):
    clock(x - 40, 639, MINI[k], angle=270, scale=80, master=MASTER)

# the night end, and the closets
t.room((256, 896, 768, 1152), **ROOF)
for x in (-1408, -1024, -640):
    t.room((x, 896, x + 192, 1088), **ROOF)

# lamps THEN (the street at night), none NOW
for x, y in ((-1200, 60), (-700, 60), (-200, 60), (250, 60), (850, 60)):
    place(THEN, x, y, 2028)

# --- the bridge -----------------------------------------------------------------------------------------------------
t.room((1280, -256, 1792, 64), **BANK)                         # the near bank, south of the tower
t.room((1280, 64, 1600, 448), **BANK)                          # ... west of it
t.room((1280, 448, 1792, 768), **BANK)                         # ... north of it
t.far((1440, -256), (1504, -256), (0, -1), BLUE)               # BLUE's far side: 202 NOW, 222 THEN
t.opening((1600, 224), (1600, 288), (1, 0))                    # into the near tower
t.room((1616, 144, 1776, 368), **TOWER)
t.frame((1664, 368), (1728, 368), (0, 1), 103)
t.frame((1664, 144), (1728, 144), (0, -1), 104)


def gate(c):
    """The deck's near end: THEN a steel gate, locked for the night; NOW nothing (a lintel)."""
    if c.now:
        c.room((1776, 192, 1792, 320), floor=0, ceil=128, wall=LA, ftex=FL, ctex=KL)
        return
    c.room((1776, 192, 1792, 320), floor=0, ceil=0, wall=ajarmap.bolt_face(128), ftex="AJTRIMF", ctex="AJTRIMF",
           light=c.light)
    for x in (1776, 1792):              # one leaf, 128 wide, even where the rooms beside cut its lines
        c.line((x, 192), (x, 320), special=130, args=(GATE_LOCKED,), playeruse=True, repeatspecial=True, exact=True)


t.both(gate)
t.locked(1700, 256, GATE_LOCKED)


def deck(c):
    tag = DECK_NOW if c.now else DECK_THEN
    raw = dict(user_wreck=WRECK_FLAT) if c.now else {}
    d = dict(ctex="F_SKY1", ceil=192, id=tag, raw=raw)
    c.room((1792, 200, 1984, 312), floor=0, ftex=DECK_FLAT[c.when], wall=RAIL_WALL[c.when], **d)
    for y1, y2 in ((192, 200), (312, 320)):                     # the parapets
        c.room((1792, y1, 1984, y2), floor=40, ftex=DECK_FLAT[c.when], wall=RAIL_WALL[c.when],
               side=RAIL_WALL[c.when], **d)
    c.thing(1888, 256, DECK_T, args=(BRIDGE_CAUSE, tag, 128, 8, 1 if c.now else 0))   # down to -128 + 8, parapets too


t.both(deck)
RAVINE = dict(floor=-128, ceil=192, wall=ROCK, side=ROCK, ftex=ROCK_FLAT, ctex="F_SKY1")
t.room((1792, -256, 1984, 192), **RAVINE)
t.room((1792, 320, 1984, 768), **RAVINE)


def culvert(c):
    """At each end of the ravine a culvert monsters are kept out of; its teleport line puts the player on the near
    bank, at his own time. (Two: while the deck stands it parts the ravine in two.) The culvert's inner half is
    declared first, so that the teleport line's front faces the ravine."""
    k = dict(floor=-128, ceil=-32, wall="AJTRIM", ftex=ROCK_FLAT, ctex="AJTRIMF", light=c.light - 16)
    for mouth, inner, outer, line, tid, at in ((-256, (-288, -256), (-320, -288), -288, ESCAPE[c.when], (1440, -64)),
                                              (768, (768, 800), (800, 832), 800, ESCAPE_N[c.when], (1440, 640))):
        c.room((1856, inner[0], 1920, inner[1]), **k)
        c.room((1856, outer[0], 1920, outer[1]), **k)
        c.line((1856, mouth), (1920, mouth), blockmonsters=True)
        c.line((1856, line), (1920, line), special=70, args=(tid,), playercross=True, repeatspecial=True)
        c.thing(*at, 14, id=tid, angle=0)


t.both(culvert)
t.opening((1984, 192), (1984, 320), (1, 0))                    # the deck's far end, into the far tower (128 wide)
t.room((2000, 144, 2160, 368), **TOWER)
t.frame((2160, 224), (2160, 288), (1, 0), 102)
t.lever((2160, 304), (2160, 368), BRIDGE_CAUSE)
place(THEN, 2100, 200, FELLED_T, id=BRIDGE_CAUSE, args=(2, 0, 0, 0, 0))
t.opening((2048, 128), (2112, 128), (0, 1))                    # out by the south wall, onto the far bank
t.room((1984, -256, 2560, 128), **BANK)
t.far((2304, -256), (2368, -256), (0, -1), RED)                # RED's far side: 201 NOW, 221 THEN

# --- the yard and the stand -----------------------------------------------------------------------------------------
YARD = dict(wall=LA, ftex=FA, ctex="F_SKY1", ceil=160)
t.opening((2560, -96), (2560, -32), (1, 0))
STAND = (2688, 2816, 232)           # the rail: x from, x to, y
STAND_DOOR = (2752, 226)            # where a door on it leans (facing south)


def yard(c):
    x1, x2, y = STAND
    if c.then:
        c.sector([(2576, -256), (2576, 256), (x1, 256), (x1, y), (x2, y), (x2, 256), (3072, 256), (3072, -256)], **YARD)
        c.room((x1, y, x2, 256), floor=0, **YARD)
        c.line((x1, y), (x2, y), mid="AJNSTR", blocking=True, dontpegbottom=True, midboth=True,
               special=130, args=(STAND_TID,), playeruse=True, repeatspecial=True)
        for x in (x1, x2):
            c.line((x, y), (x, 256), mid="AJNSTS", blocking=True, dontpegbottom=True, midboth=True)
        c.thing(*STAND_DOOR, STAND_T, id=STAND_TID, angle=270)
    else:
        c.room((2576, -256, 3072, 256), **YARD)
    ajarmap.squeeze(m, c.P((3072, -96)), c.P((3072, -48)), (1, 0), 0)
    c.room((3088, -256, 3344, 128), **ROOF)


t.both(yard)
t.frame((2880, -256), (2944, -256), (0, -1), 105)
for x, y in ((2620, 200), (3020, 200), (2620, -200)):
    place(THEN, x, y, 2028)

# --- the doors, the start, things for play by hand ------------------------------------------------------------------
t.clocked(624, 200, 90, when=THEN)
ajarmap.door(m, RED, *t.then.P((1440, 320)), angle=0)
ajarmap.door(m, BLUE, *t.then.P(STAND_DOOR), angle=270)
m.thing(*t.then.P((560, 120)), 1, angle=90)
for x, kind in ((400, 2001), (432, 2049), (464, 2002), (496, 2048)):    # a shotgun, shells, a chaingun, bullets
    place(THEN, x, 96, kind)
for x, y, kind, ang in ((1400, 560, 3001, 180), (1480, 620, 3001, 180), (512, 1050, 3001, 270),
                        (1814, 224, 3001, 0), (1814, 288, 3001, 0), (1858, 256, 3001, 0), (1912, 280, 3002, 0),
                        (1958, 225, 69, 180)):        # (no two boxes overlap: things that do hold each other up)
    place(NOW, x, y, kind, angle=ang, skill=1)
place(NOW, 1888, 560, 3005, angle=270, skill=1, height=64)    # a cacodemon over the ravine

# --- the night: THEN's sky sectors take MAP07's night sky -----------------------------------------------------------
_then_y = 400 + OFF / 2
for s, poly in zip(m.sectors, m.polys):
    if s["ctex"] == "F_SKY1" and min(p[1] for p in poly) > _then_y:
        if not s["id"]:
            s["id"] = SKY_TAG
        else:
            s["raw"] = dict(s["raw"], moreids=str(SKY_TAG))

# --- what the build prints (build.py: MEASURE) ----------------------------------------------------------------------
MEASURE = [f"NIGHT: clock faces at {len(HOURS)} hours: {' '.join(hm(v) for v in HOURS)}"]
for drv, name in ((STOP_CLOCK, "the stop's clock"), (MASTER, "the master clock")):
    plates = [ln for ln in LINES if DRIVER[ln[4]] == drv]
    MEASURE.append(f"    {name}'s day, one USE to the next (" + ", ".join(f"{lab} {hm(f)}-{hm(l)}" for _, lab, f, l, _ in plates) + "):")
    for v, state in row(drv):
        MEASURE.append(f"        {hm(v):>5}  " + "  ".join(f"{lab} {'open' if state[p] else 'shut'}"
                                                         for p, lab, *_ in plates))
    MEASURE.append(f"        and on round to {hm(row(drv)[1][0])} (the start, {hm(START)}, is no line's hour)")
    MEASURE.append(f"        NOW, going: 11.45  " +"  ".join(f"{lab} {'open' if in_service(NOON, f, l) else 'shut'}"
                                                         for _, lab, f, l, _ in plates))
import ajarthen
_problems = ajarthen.check_ids(m)
assert not _problems, _problems

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
