"""MAP25's machine hall and the experiment (PLAN.md, "MAP25, second version, part B: the experiment, and the ledger
at the brass frame (2026-11-30)" and "MAP25: BLUE and the way out behind the machine (2026-11-30)"): built into
tools/map_opendoor.py's Level by two calls, build(lv) where the passage north of Entryway is laid and fight(lv) after
the tenants; the desk's keys, the shutter and the machine's run are src/zscript/ledger25.zs, the model's block
tools/puzzle25.py (MACHINE, the experiment's step, its POCKET: the hall NOW, sealed).

MAP21's machine hall (tools/map_longrun.py, section 1: the same numbers, here as a local frame of 1024 by 768 whose
south-west corner is at O NOW), at both times, east of the passage: its doorway in its west wall (MAP21's to the
vestibule is in its east wall at the same y) and a corridor 64 wide west from it to the passage's east wall, south
of the yellow door. map_longrun is not imported (it builds all of MAP21 when it is): the hall is laid again here, and
every texture it wears has a name that does not hang on what else a process has built (classic.py imports
map_opendoor alone).
  THEN  the quiet hall on the morning of the experiment, MAP21's look: the machine with its frame 170 (the clocked
        door's alone) in its south face, a steel safety shutter down over the frame's mouth (SHUTTER_TAG: nothing is
        hung there, the frame is not reached), the desk on its dais with its panel (both key switches empty, the lamp
        dark: PANEL_NONE; since 2026-12-02), the banks, the consoles, the ducts, the pictures, the notice (TODAY) and the
        calendar (the 15th) by the doorway, nobody. Its doors in the passage stand open (THEN is at peace). USE at the
        panel with a key in hand puts it into its switch (the machine's first key, ledger25.zs AjarFirstKey, from the
        stores' closet NOW behind the red skull's door; the second, theatre25.zs AjarHallKey, from the fitting crew's
        toolbox in the theatre's booth; the panel shows which are in: PANEL, PANEL_SECOND); with both in they turn, the
        shutter goes up for good (AjarLedgerSay 3); with no key the desk lacks, nothing.
        The clocked door hung in 170 runs the machine (the hall brightens, its sound); taken down again THEN it stops.
        Round the hall MAP21's building (surroundings(); tools/post21.py, MAP21's own pieces; PLAN.md "MAP25: the
        machine hall's surroundings as MAP21's"): east the security post and the corridor's first stretch to its
        night grille, shut; the brass shutter in the north wall, shut.
  NOW   the heart of the leak, always Doom's (region SRC, Doom's textures by name, never Ajar's), sealed and never
        reached since 2026-12-03 (PLAN.md, "MAP25: the machine is the way AFTER, in one step"): the machine dead and
        whole (no frame: the clocked door hung in the machine opens AFTER), the desk and the dais, the ruined post
        behind the open doorway in the east wall, no monster, nothing to take. Its doorway in the passage is the
        passage's wall NOW (since 2026-12-05, when the neck NOW opened for good: the stub of the passage is
        Entryway's, the hall is not). Its rooms are kept for AFTER's dressing
        (map_opendoor_after.dress takes AFTER's look from the NOW twin) and for MAP21's pieces (tools/post21.py).
  AFTER the same hall forty years on: frame 170's far end in the machine's south face (FRAME + 3 x THEN_ID, the
        clocked door's other leaf while it hangs THEN in 170: then.zs MachineFrame), open to whatever is after the
        player (monsters follow him THEN through it as through any hung door, enemies.zs AjarSense; STORY.md, point 9),
        the megasphere on the dais; the post's supplies in the ruined post (map_opendoor_after.things).
"""
import math

import ajarmap
import budget
import gfx_longrun as GL
import post21
import stand21
import puzzle25 as P
from ajarthen import Part, NOW, THEN, AFTER, CLOCK_ONLY, CLOCK_TRIM, leak, DOOMS, ADOPTED, AR, THEN_ID

O = (640, 1408)                 # the hall's south-west corner NOW (THEN: + map_opendoor.OFF); MAP21's (0, 0)
SIZE = (1024, 768)
FLOOR = 56                      # map_opendoor.LEDGE: the passage's floor
H = 256                         # MAP21's rooms: this high over the floor
FRAME = P.MACHINE               # 170 THEN (FRAME + THEN_ID: the clocked door's alone), 210 AFTER (its far end); none NOW
DOOR = (352, 416)               # the hall's doorway in its west wall (local y; MAP21's to the vestibule, in its east wall)
PASSAGE_X = 416                 # the passage's east wall (map_opendoor: the stretch (288, 1728, 416, 1856))
LEAF = 16                       # the doors' leaves, against the passage
SHUTTER_TAG, LIGHT_TAG, PANEL_LINE = 2501, 2502, 2503    # (ledger25.zs: the same numbers)
DESK_SAY = 2513                 # AjarLedgerSay's tid: the desk's panel THEN (args[0] 3)
SHUTTER = (480, 312, 544, 320)  # THEN: the shutter over frame 170's mouth (local), down at the start (its ceiling on
                                # its floor), up for good once the keys are turned
EAST_DOOR = (352, 416)          # NOW and AFTER: an open doorway 48 deep in the hall's east wall (local y; until 2026-12-03
                                # the red skull's Doom door), into the ruined post; THEN the doorway into MAP21's
                                # security post (tools/post21.py)
# (Until 2026-12-25 three lines AFTER before frame 170's far end kept Doom's monsters, their shots and their sight from
# going THEN after the player: PLAN.md, "MAP25: the pocket before the machine's leaf taken out".)
AFTER_LIGHT = 112               # AFTER: the hall's light (lower than NOW's 160)
AT = post21.Spot(O, FLOOR)      # where MAP21's plan is laid: the post, the corridor's first stretch, the north shutter
# NOW the security post, ruined, behind the red skull's door (level coordinates): MAP21's post (post21.VEST_BOX) but
# its west 32, which the Doom door's alcove and leaf take (48 deep where MAP21's doorway is 16); BLUE leaning in it
CLOSET = (O[0] + post21.VEST_BOX[0] + 32, O[1] + post21.VEST_BOX[1], O[0] + post21.VEST_BOX[2],
          O[1] + post21.VEST_BOX[3])
STUB_END = 1024                 # THEN: the corridor seen through the grille ends here (local y), at a shut door
LEDGER_T, SAY_T = 20250, 20251                     # AjarLedger, AjarLedgerSay (mapinfo.txt)
FIGHT_CAUSE = 68                # AjarAmbush cause (ajar.zs AmbushTick): the hall NOW first stood in
MACHINE_LIT = 140               # NOW the machine's faces' own light (MAP21's)
NOW_LIGHT = 160
DOOM_HALL = dict(wall="STARTAN3", ftex="FLOOR4_8", ctex="CEIL3_5")    # the source's look (map_opendoor.DOOMLOOK)
# the art (tools/gfx_opendoor_machine.py draws them): the notice and the calendar by the doorway THEN (EX, shift 0),
# THEN's doors' face, the desk's panel THEN (the first key in, the second switch empty; both turned; none in; the second
# key in, the first switch empty), the shutter
NOTICE, CALENDAR, GATE_FACE = "AJMHNT2", "AJMHCL2", "AJMHDR2"
PANEL, PANEL_ON, SHUTTER_TEX = "AJMHKP0", "AJMHKP1", "AJMHSH2"
PANEL_NONE, PANEL_SECOND = "AJMHKP2", "AJMHKP3"         # (2026-12-02: the desk starts with both switches empty)
# ... and MAP21's post and stretch THEN in MAP25's own names (MAP21 numbers its by what else the build has made): the
# signs (gfx_institute.sign: look, part, words, shift, width, the way's head), the notice by the turnstile
# (gfx_longrun.notice on AR, shift 8, TODAY as the hall's: MAP21's says TOMORROW), the shut doors' faces (gfx_institute.face on CO, look 2: shift -> name). MAP21
# shows GATE_FACE THEN in its hall's west wall, where this hall's doorway is (map_longrun, section 8)
SIGNS = {"AJMHS0": (2, "AR", "PASSES", 48, 128, 112),
         "AJMHS2": (2, "CO", "GOODS LIFT", 16, 80, 112)}
POST_NOTICE = "AJMHNA2"
GOODS_CORR = "AJ28RSC"          # the sealed goods door from the corridor: MAP28's to its ceiling (160), over it the wall and
                                # its sign NO DOORS BEYOND THIS POINT where MAP21's is (gfx_return.sealed_corridor)
GOODS_VOICE_T, GOODS_VOICE_TID = 20386, 949        # map28.zs Map28Voice 2: MAP28's words of the 15th
FACES = {0: "AJMHF0", 32: "AJMHF1"}         # shift -> name
LIFT_FACE = "AJMHGL"            # the goods lift's leaves, shut and sealed (gfx_opendoor_machine.lift_shut; MAP28's 15th the same)
WRECK = dict(desk=("BROWN1", "FLOOR5_1"), counter=("SUPPORT3", "FLAT20"))     # NOW: what is left (the IWAD's)
STONE = "TANROCK2"              # NOW: Doom's stone where the institute had a way (MAP21's)

EX, FE, KE = Part("EX"), Part("FE"), Part("KE")
ZOM, SGT, IMP, PINK, CG, HK, BARON, REV, CACO, MANC, VILE = 3004, 9, 3001, 3002, 65, 69, 3003, 66, 3005, 67, 64
RADIUS = {PINK: 30, HK: 24, BARON: 24, CACO: 31, MANC: 48, VILE: 20, REV: 20, CG: 20, IMP: 20}


def L(p):
    """A point of the hall's local frame (MAP21's numbers) NOW."""
    return (O[0] + p[0], O[1] + p[1])


def LB(box):
    return (O[0] + box[0], O[1] + box[1], O[0] + box[2], O[1] + box[3])


def shift(a, b, out):
    """map_institute1._shift: where in its 64 a wall's texture stands at the left end of a-b looking `out`."""
    lo, hi = sorted((a[0], b[0]) if out[0] == 0 else (a[1], b[1]))
    return lo % 64 if out in ((0, 1), (-1, 0)) else -hi % 64


# --- the hall: MAP21's numbers (map_longrun section 1) ------------------------------------------------------------------
def pillar(side):
    return dict(floor=FLOOR + H, side=Part(side))


MACHINE = [((384, 320, 480, 448), pillar("MC")), ((544, 320, 640, 448), pillar("MC")),
           ((480, 384, 544, 448), pillar("MC")), ((480, 320, 544, 384), None),      # the frame's recess in its south face
           ((384, 256, 464, 320), pillar("MC")), ((560, 256, 640, 320), pillar("MC"))]   # its wings
# At the times the frame is there (THEN, AFTER) the machine's solid body behind the recess begins 32 further north than
# MAP21's: for a monster in the mouth the engine asks what its whole box, up to twice its radius beyond the leaf, would
# touch at the other time, and with MAP21's 48 the body's hidden face held back a demon (radius 30) and a cacodemon (31)
# for good. Nothing of it is seen: the body is as high as the hall. (2026-12-25)
BEHIND = (480, 384, 544, 416)
DAIS = ((416, 112, 608, 208), dict(floor=FLOOR + 8, side=Part("B4"), ftex=Part("FA")))
DESK_BOX = ((464, 144, 560, 176), dict(floor=FLOOR + 48, ftex=Part("DT"), side=Part("DS")))
BANKS = [(0, 448, 64, 704), (960, 448, 1024, 704)]                              # 128 high (THEN)
CONSOLES = [(64, 128, 128, 256), (896, 128, 960, 256)]                          # 48 high (THEN)
DUCTS = [(0, 416, 384, 448), (640, 416, 1024, 448), (416, 208, 448, 256), (576, 208, 608, 256)]
MACHINE_FACES = [((640, 448), (384, 448), "N"), ((384, 448), (384, 256), "W"), ((640, 256), (640, 448), "E"),
                 ((384, 256), (464, 256), "A"), ((560, 256), (640, 256), "B"),
                 ((464, 256), (464, 320), "I"), ((560, 320), (560, 256), "J"),
                 ((464, 320), (480, 320), "K"), ((544, 320), (560, 320), "L")]
TROLLEY_T, TALL_T, SMALL_T = 20195, 20196, 20197    # MAP21's apparatus THEN (apparatus.zs), look 1
MOUTH = (512, 320)              # the frame's mouth (local): the player comes out of it NOW facing south

# --- the last fight NOW went on 2026-12-03 (PLAN.md, "MAP25: the machine is the way AFTER, in one step"): the hall NOW
# is never stood in. AFTER the megasphere on the dais beside the desk (map_opendoor_after.fight: AFTER's own fight)
MEGA = (584, 160)


def fit(c, box, features, **base):
    """map_longrun.fit, the local frame: the room `box` cut along every feature's edges; a feature's changes (later
    ones win), or None: no sector there. Returns the sectors made."""
    xs = sorted({box[0], box[2]} | {v for r, _ in features for v in (r[0], r[2])})
    ys = sorted({box[1], box[3]} | {v for r, _ in features for v in (r[1], r[3])})
    made = []
    for x1, x2 in zip(xs, xs[1:]):
        for y1, y2 in zip(ys, ys[1:]):
            props, there = dict(base, **({"raw": dict(base["raw"])} if "raw" in base else {})), True
            for (a, b, cc, d), change in features:
                if a <= x1 and x2 <= cc and b <= y1 and y2 <= d:
                    if change is None:
                        there = False
                    else:
                        there = True
                        props.update(change)
            if there:
                made.append(c.room(LB((x1, y1, x2, y2)), **props))
    return made


def build(lv):
    """The hall at both times, its frame (and THEN its shutter), the desk's panel, the corridor and THEN's doors, the
    red skull's Doom door and the closet NOW, the ledger's things."""
    m, t = lv.m, lv.t
    then = t.then
    m.align |= GL.ALIGNED
    # NOW: Doom's (the source's region, its textures by name), the machine dead, its desk and dais; THEN MAP21's
    for c in t.copies:
        machine = MACHINE + [(BEHIND, None)]
        if c.then:
            furn = [(r, dict(floor=FLOOR + 128, ftex=GL.name("CT", 1), side=GL.name("CS", 1))) for r in BANKS]
            furn += [(r, dict(floor=FLOOR + 48, ftex=GL.name("CK", 1), side=GL.name("CN", 1))) for r in CONSOLES]
            base = dict(wall=EX, ftex=FE, ctex=KE, id=LIGHT_TAG, light=176)
            furn.append((SHUTTER, dict(ceil=FLOOR, wall=SHUTTER_TEX, ctex="AJTRIMF", id=SHUTTER_TAG)))
            over = stand21.stand(z=FLOOR) + [post21.key_box_feature(AT)]      # MAP21's test frame, the night keys' box
        elif c.now:                             # NOW: the machine whole, no frame (its recess the machine's body)
            furn, over = [], [(stand21.FOOT, {})]                             # (AFTER's wreck of the test frame: its grid)
            base = dict(DOOM_HALL, light=NOW_LIGHT, raw=leak(P.SRC))
            machine = [(r, ch if ch is not None else pillar("MC")) for r, ch in machine]
        else:                                   # AFTER: NOW's dead hall, frame 170's far end in the machine's face
            furn, over = [], [stand21.hole()]                                 # (its wreck: laid below)
            base = dict(DOOM_HALL, light=AFTER_LIGHT)
        furn += [(r, dict(ftex="AJUDU2" if c.then else "AJUDU3")) for r in DUCTS] + over
        fit(c, (0, 0) + SIZE, machine + [DAIS, DESK_BOX] + furn, floor=FLOOR, ceil=FLOOR + H, **base)
    # MAP21's test frame (tools/stand21.py; PLAN.md, "The test frame in MAP25 and MAP28"): on the 15th it stands as on the
    # 14th, empty; the clocked door's alone and with no twin, so that it takes no door at all (then.zs ClockedRefuses).
    # Not one of the leak's frames (puzzle25.FRAMES), as 170 is not. AFTER its wreck, MAP28's; NOW nothing
    a, b, out = stand21.MOUTH
    then.frame(L(a), L(b), out, stand21.EMPTY, FLOOR, twin=False, only=CLOCK_ONLY, trim=CLOCK_TRIM,
               stub=stand21.TF_STUB)
    stand21.faces(then, AT)
    stand21.wreck(t.after, AT, [(r, dict(ftex="AJUDU3")) for r in DUCTS], floor=FLOOR, ceil=FLOOR + H, **DOOM_HALL, light=AFTER_LIGHT)
    # the frame: THEN the clocked door's alone (its trim says so), its far end AFTER (ajarthen.Times.machine_frame:
    # then.zs MachineFrame); not one of the leak's frames, none NOW
    t.machine_frame(L((480, 320)), L((544, 320)), (0, 1), FRAME, FLOOR)
    t.line(L((480, 320)), L((544, 320)), upper=Part("MC"), dontpegtop=True)
    for c in t.copies:                          # the machine's faces (map_longrun: MACHINE_FACES), NOW and AFTER dead
        dead = not c.then
        lit = dict(lit=MACHINE_LIT) if dead else {}
        for a, b, face in MACHINE_FACES:
            c.line(L(a), L(b), lower=GL.mach_name(face, dead), exact="lower", **lit)
        if c.now:                               # (NOW no frame: the face where its mouth is THEN, plain)
            c.line(L((480, 320)), L((544, 320)), lower=GL.mach_name("I", True), **lit)
            continue
        c.line(L((480, 320)), L((544, 320)), upper=GL.mach_name("O", dead))
        for x in (480, 544):
            c.line(L((x, 320)), L((x, 336)), lower=CLOCK_TRIM[0], dontpegbottom=True)
    t.line(L((480, 176)), L((544, 176)), now=dict(lower="AJTHK3"), after=dict(lower="AJTHK3"),
           then=dict(lower=PANEL_NONE, special=130, args=(DESK_SAY,),
           playeruse=True, playeruseback=True, repeatspecial=True, id=PANEL_LINE))     # the desk's panel (THEN: its
           # two key switches; used from the dais north of the desk, the line's back)
    then.thing(*L((512, 200)), SAY_T, id=DESK_SAY, args=(3,))
    # THEN: the banks' fronts, the pictures, the apparatus (MAP21's places)
    for (a, b) in (((64, 448), (64, 704)), ((960, 704), (960, 448))):
        n = (abs(b[0] - a[0]) + abs(b[1] - a[1])) // 64
        for k in range(n):
            p = (a[0] + (b[0] - a[0]) * k // n, a[1] + (b[1] - a[1]) * k // n)
            q = (a[0] + (b[0] - a[0]) * (k + 1) // n, a[1] + (b[1] - a[1]) * (k + 1) // n)
            then.cut(L(p), L(q))
            then.line(L(p), L(q), lower=f"AJUCB1{'ABCD'[(p[0] + p[1]) // 64 % 4]}")
    def hang(a, b, tex):
        then.cut(L(a), L(b))
        then.line(L(a), L(b), mid=tex, exact=True)
    hang((640, 0), (768, 0), Part("NB"))                                        # the clock, going
    hang((64, 768), (192, 768), Part("CP"))                                     # the desk's old controls; a warning
    hang((832, 768), (896, 768), Part("WS"))
    assert shift(then.P(L((576, 768))), then.P(L((704, 768))), (0, 1)) == 0
    hang((576, 768), (704, 768), GL.picture_name("SC", 1, "EX", 0))            # the machine's schematic
    # by the doorway, where the player passes them: the notice (TODAY) and the calendar (the 15th)
    for a, b in (((0, 320), (0, 256)), ((0, 352), (0, 320))):
        assert shift(then.P(L(a)), then.P(L(b)), (-1, 0)) == 0
    hang((0, 320), (0, 256), NOTICE)
    hang((0, 352), (0, 320), CALENDAR)
    # (2026-12-20) MAP28's CALIBRATION doorway at the north end of the east wall (local y 704..768, 16 deep, its head
    # at 96), shut THEN: the Institute's double doors (gfx_return AJ28RCD), a face only, no USE, CALIBRATION over it
    # (AJ28RSG); NOW the hall's Doom wall goes on (as MAP28's AFTER: that corner is the plain wall)
    then.sector([L((1024, 704)), L((1024, 768)), L((1040, 768)), L((1040, 704))], floor=FLOOR, ceil=FLOOR + 96,
                wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF", light=176)
    then.line(L((1040, 704)), L((1040, 768)), mid="AJ28RCD", exact=True)
    then.line(L((1024, 704)), L((1024, 768)), upper="AJ28RSG", dontpegtop=True)
    for (x, y), kind, solid in (((288, 736), TALL_T, 1), ((736, 736), TALL_T, 1), ((168, 584), TROLLEY_T, 0),
                                ((548, 158), SMALL_T, 0)):
        then.thing(*L((x, y)), kind, args=(1, solid))
    # the doorway: the hall's wall goes on over it
    t.line(L((0, DOOR[0])), L((0, DOOR[1])), now=dict(upper=DOOM_HALL["wall"]), after=dict(upper=DOOM_HALL["wall"]),
           then=dict(upper=EX), dontpegtop=True)
    # the corridor, from the doors' leaves to the hall; AFTER from the passage itself (no door there AFTER). NOW the
    # doorway in the passage is the passage's wall (since 2026-12-05: the neck NOW is open and the stub of the passage
    # is walked into from Entryway; the hall NOW stays sealed, never reached, PLAN.md "MAP25: the yellow door NOW, the
    # cloakroom's backpack, AFTER one storey and its frames old"): the leaves' 16 a sector shut (its ceiling on its
    # floor), Doom's wall by name (the passage's NOW: DOOMLOOK[SRC]) run on over it from both sides, no USE. (There is
    # no shut door face of the hall's own NOW: GATE_FACE and MAP21's shut doors are the Institute's, THEN.)
    y0, y1 = O[1] + DOOR[0], O[1] + DOOR[1]
    x0 = PASSAGE_X + LEAF
    t.room((x0, y0, O[0], y1), floor=FLOOR, ceil=FLOOR + 128,
           now=dict(DOOM_HALL, light=NOW_LIGHT, raw=leak(P.SRC)), after=dict(DOOM_HALL, light=AFTER_LIGHT),
           then=dict(wall=Part("CO"), ftex=Part("FC"), ctex=Part("KC"), light=216))
    t.now.room((PASSAGE_X, y0, x0, y1), floor=FLOOR, ceil=FLOOR, **DOOM_HALL, light=NOW_LIGHT, raw=leak(P.SRC))
    for x in (PASSAGE_X, x0):
        t.now.line((x, y0), (x, y1), dontpegtop=True)
    t.after.room((PASSAGE_X, y0, x0, y1), floor=FLOOR, ceil=FLOOR + 128, **DOOM_HALL, light=AFTER_LIGHT)
    # THEN: the institute's doors (the MACHINE HALL face), standing open (THEN is at peace)
    gate = then.sector([(PASSAGE_X, y0), (x0, y0), (x0, y1), (PASSAGE_X, y1)], floor=FLOOR, ceil=FLOOR + 124,
                       wall=GATE_FACE, ftex="AJTRIMF", ctex="AJTRIMF", light=176)
    for y in (y0, y1):
        then.line((PASSAGE_X, y), (x0, y), mid="AJTRIM", dontpegbottom=True)
    # NOW and AFTER: an open doorway 48 deep in the hall's east wall (the red skull's Doom door was there until
    # 2026-12-03), the ruined post behind it; AFTER the supplies there (map_opendoor_after.things)
    ex = O[0] + SIZE[0]
    ey0, ey1 = O[1] + EAST_DOOR[0], O[1] + EAST_DOOR[1]
    t.now.room((ex, ey0, ex + 48, ey1), floor=FLOOR, ceil=FLOOR + 128, **DOOM_HALL, light=NOW_LIGHT, raw=leak(P.SRC))
    t.after.room((ex, ey0, ex + 48, ey1), floor=FLOOR, ceil=FLOOR + 128, **DOOM_HALL, light=AFTER_LIGHT)
    for c in (t.now, t.after):
        c.line((ex, ey0), (ex, ey1), upper=DOOM_HALL["wall"], dontpegtop=True)
        c.line((ex + 48, ey0), (ex + 48, ey1), upper=DOOM_HALL["wall"], dontpegtop=True)
    assert CLOSET[0] == ex + 48 and CLOSET[1] < ey0 and ey1 < CLOSET[3]
    surroundings(lv)
    # the ledger: one thing NOW (it watches the machine and the desk's keys; the hall NOW is never stood in)
    t.now.thing(*L((512, 700)), LEDGER_T)
    lv.machine = dict(hall=LB((0, 0) + SIZE), corridor=(PASSAGE_X, y0, O[0], y1), closet=CLOSET)


def sign(c, a, b, out, part, words, head):
    """post21's sign: one of SIGNS, by its words (the key asserted: the same picture as MAP21's)."""
    name = {v[2]: k for k, v in SIGNS.items()}[words]
    w = abs(a[0] - b[0]) + abs(a[1] - b[1])
    assert SIGNS[name] == (c.look, part, words, shift(c.P(a), c.P(b), out), w, head), (name, c.look, shift(c.P(a), c.P(b), out), w)
    c.line(a, b, upper=name, exact=True, dontpegtop=True)


def surroundings(lv):
    """The hall's surroundings as MAP21's (PLAN.md, "MAP25: the machine hall's surroundings as MAP21's (2026-12-01)";
    tools/post21.py, MAP21's own pieces). THEN: the east doorway open into the security post (the porter's desk, the
    glazed pass office, the key board, the notice, the turnstile, the goods door), the corridor's first stretch beyond
    it (the clock, the wall newspaper, NO DOORS BEYOND THIS POINT; frames 103 and 104 shut doors here, faces only, the
    goods lift's doorway shut in its reveal), the night grille shut across it and the corridor beyond seen to STUB_END
    (scenery: the grille stops everything), the brass shutter in the hall's north wall (a face: MAP25's night room is
    elsewhere). Nothing to pick up, no monster, no frame; USE at the faces does nothing and says nothing (but the goods
    lift's: "Locked.", and the goods door's). The goods way (MAP21's edge) is shut and sealed for the experiment, as
    MAP28 shows it on the same day (post21.goods_sealed; since 2026-12-28, until then an open way of two steps): the
    stretch is reached by the turnstile alone, with empty hands. NOW: behind the red skull's door the same post, ruined, in the source's Doom look (BLUE leans in
    it); east of it stone: the stretch does not exist NOW."""
    m, t = lv.m, lv.t
    then, now = t.then, t.now
    z = FLOOR
    # THEN: the doorway (16 deep, MAP21's), the walls going on over it
    a, b = (AT.p(q) for q in post21.DOORWAY)
    then.opening(a, b, (1, 0), z)
    then.line(a, b, upper=EX, dontpegtop=True)
    then.line((a[0] + 16, a[1]), (b[0] + 16, b[1]), upper=AR, dontpegtop=True)
    post21.post(then, AT)
    post21.booth(then, sign, AT)
    post21.turnstile(m, then, AT)

    def hang(a, b, out, tex, sh):
        a, b = AT.p(a), AT.p(b)
        assert shift(then.P(a), then.P(b), out) == sh, (tex, shift(then.P(a), then.P(b), out))
        then.cut(a, b)
        then.line(a, b, mid=tex, exact=True)
    for a, b, out, kind, part in post21.POST_PICTURES:
        if kind == "PB":
            hang(a, b, out, GL.picture_name("PB", 1, "AR", 0), 0)       # (AJUPB1: MAP21's, by its own name)
        else:
            hang(a, b, out, POST_NOTICE, 8)
    then.thing(*AT.p(post21.SMALL_AT), SMALL_T, args=(1, 0))
    post21.stretch(then, AT)
    post21.night(then, STUB_END, AT)
    post21.grille(then, AT)
    # the goods door, laid after the post and the stretch: its lines face them, and USE works a line from its front
    x1, y0, y1 = post21.GOODS_EDGE[2], post21.GOODS_EDGE[1], post21.GOODS_EDGE[3]
    ga, gb = AT.p((x1, y1)), AT.p((x1, y0))
    assert shift(then.P(gb), then.P(ga), (-1, 0)) == 16                 # (as GOODS_CORR's wall is drawn)
    post21.goods_sealed(then, (ga, gb), z + post21.LOW, GOODS_VOICE_TID, corridor=GOODS_CORR, up=-post21.LOW - 20)
    then.thing(ga[0] + 16, (ga[1] + gb[1]) // 2, GOODS_VOICE_T, id=GOODS_VOICE_TID, args=(2, 0))
    post21.turnstile_back(then, AT)
    then.cut(*(AT.p(q) for q in post21.CLOCK))
    then.line(*(AT.p(q) for q in post21.CLOCK), mid=Part("NB"), exact=True)
    a, b, out, kind, part = post21.NEWSPAPER
    hang(a, b, out, GL.picture_name("WN", 1, "CO", 0), 0)              # (AJUWN1)
    then.thing(*AT.p(post21.TROLLEY_AT), TROLLEY_T, args=(1, 0))
    post21.check_door_shut(then, AT)                    # the check frame's room's door, MAP28's, shut: a face too
    # the shut doors: where MAP21 has frames 103 and 104, and the corridor's end beyond the grille
    for a, b, out in (post21.FRAME103, post21.FRAME104, ((1376, STUB_END), (1440, STUB_END), (0, 1))):
        a, b = AT.p(a), AT.p(b)
        sh = shift(then.P(a), then.P(b), out)
        then.cut(a, b)
        then.line(a, b, mid=FACES[sh], exact=True)
    # ... and where MAP21 has the goods lift's doorway: its reveal and its sign, its two steel leaves shut in it, sealed
    # for the day. USE says "Locked.", as the theatre's booth does (the same thing says it: map_opendoor_theatre.LOCK_TID)
    from map_opendoor_theatre import LOCK_TID
    a, b, out = post21.LIFT_WAY
    post21.lift_shut(then, LIFT_FACE, z + post21.LOW, 170, AT, special=130, args=(LOCK_TID,), playeruse=True,
                     repeatspecial=True)
    sign(then, AT.p(a), AT.p(b), out, Part(post21.LIFT_WAY_PART), post21.LIFT_WORDS, post21.LIFT_HEAD)
    post21.north_shutter(then, AT)
    post21.key_box(then, at=AT, lid=True)                              # the night keys' box, its lid shut: a face too
    # NOW: the ruined post (MAP21's plan in Doom's look): the desk's wreck, stubs of the pass office's counter, no glass;
    # in the east wall, where the goods edge and the turnstile were, Doom's stone
    side, top = WRECK["desk"]
    cside, ctop = WRECK["counter"]
    x0 = CLOSET[0] - O[0]
    wrecks = [((1104, 432, 1168, 496), dict(floor=z + 24, side=side, ftex=top)),       # the desk, broken in two
              ((1168, 456, 1200, 496), dict(floor=z + 10, side=side, ftex=top)),
              ((1104, 280, 1152, 288), dict(floor=z + 24, side=cside, ftex=ctop)),     # the counter's stubs
              ((1104, 224, 1112, 280), dict(floor=z + 24, side=cside, ftex=ctop)),
              ((1200, 280, 1232, 288), dict(floor=z + 8, side=cside, ftex=ctop)),
              ((1224, 224, 1232, 256), dict(floor=z + 16, side=cside, ftex=ctop)),
              ((1104, 224, 1232, 288), dict(ftex="FLAT5_4"))]                           # (its floor: the booth's)
    wrecks = [wrecks[-1]] + wrecks[:-1]
    post21.fit(now, (x0,) + post21.VEST_BOX[1:], wrecks, AT, floor=z, ceil=z + post21.H, **DOOM_HALL, light=144,
               raw=leak(P.SRC))
    post21.fit(t.after, (x0,) + post21.VEST_BOX[1:], wrecks, AT, floor=z, ceil=z + post21.H, **DOOM_HALL, light=104)
    for (y1, y2) in ((272, 368), (448, 496)):
        a, b = AT.p((1296, y1)), AT.p((1296, y2))
        for c in (now, t.after):
            c.cut(a, b)
            c.line(a, b, mid=STONE, exact=True)


def fight(lv):
    """The hall's things for the fight, laid after the level's own: AFTER the megasphere on the dais (until 2026-12-03
    NOW's, with the last fight NOW, which went). Returns the lines."""
    lv.t.after.thing(*L(MEGA), 83)
    lv.fight_things = []
    return ["    MAP25 the machine hall NOW: sealed, never stood in (no fight, no supplies); AFTER a megasphere on the "
            "dais by the desk"]
