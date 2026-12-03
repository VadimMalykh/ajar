"""MAP25's machine hall and the experiment (PLAN.md, "MAP25, second version, part B: the experiment, and the ledger
at the brass frame (2026-11-30)" and "MAP25: BLUE and the way out behind the machine (2026-11-30)"): built into
tools/map_opendoor.py's Level by two calls, build(lv) where the passage north of Entryway is laid and fight(lv) after
the tenants; the desk's keys, the shutter and the machine's run are src/zscript/ledger25.zs, the model's block
tools/puzzle25.py (MACHINE, the experiment's step, the pocket).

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
  NOW   the heart of the leak, always Doom's (region SRC, Doom's textures by name, never Ajar's): the machine dead,
        its frame 150 the clocked door's far end (no leaf is seen or taken there: ledger25.zs), the desk and the dais;
        in the east wall a Doom door with the red skull's lock to MAP21's security post, ruined, where BLUE leans
        (CLOSET; east of it stone: the corridor does not exist NOW). With the
        corridor, the passage north of Entryway (sealed off from it: map_opendoor) and the night room it is a pocket
        reached only through the clocked door hung in the machine. The first time the player stands in it, the last
        fight comes in four waves (FIGHT; AjarAmbush cause FIGHT_CAUSE, AjarLedger.Arrived).
"""
import math

import ajarmap
import budget
import gfx_longrun as GL
import post21
import puzzle25 as P
from ajarthen import Part, NOW, THEN, AFTER, CLOCK_TRIM, leak, DOOMS, ADOPTED, AR, THEN_ID

O = (640, 1408)                 # the hall's south-west corner NOW (THEN: + map_opendoor.OFF); MAP21's (0, 0)
SIZE = (1024, 768)
FLOOR = 56                      # map_opendoor.LEDGE: the passage's floor
H = 256                         # MAP21's rooms: this high over the floor
FRAME = P.MACHINE               # 150 NOW, 170 THEN (the clocked door's alone at both times)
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
# the machine's second mouth (2026-12-03; PLAN.md "MAP25: the second half in after"): the machine's body is 128 deep
# and frame 170's recess and stub take the south half of its middle, so the way in stands out of the north face as a
# housing 96 wide (local x 464..560, y 448..608, its walls 16): NOW at its north end the red skull's Doom door
# (MOUTH_LEAF, lock 129, it stays open; from behind no key), the passage 80 deep south to the standing doorway's mouth
# (MOUTH_Y, 153; its recess 64 deep, back to the machine's body), AFTER the same passage, no door, the doorway's far end
# (253) at the same spot. THEN the north face is whole
HOUSING = (464, 448, 560, 608)
MOUTH_X = (480, 544)
MOUTH_Y = 512                   # the standing doorway's mouth (its recess south of it, 448..512)
MOUTH_LEAF = (592, 608)         # NOW: the Doom door's leaf (16 deep) at the housing's north end
STANDING = 3                    # the standing doorway's number (ajarthen.Times.standing: 153 NOW, 253 AFTER)
# NOW a pocket in front of frame 150 (as MAP34's clocked doorway's and the after lab's): its three lines block monsters,
# hitscan, projectiles and sight, so that nothing of Doom's goes THEN through the clocked door hung in the machine
POCKET = (480, 272, 544, 320)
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
SIGNS = {"AJMHS0": (2, "AR", "PASSES", 48, 128, 112), "AJMHS1": (2, "CO", "NO DOORS BEYOND THIS POINT", 16, 96, 168)}
POST_NOTICE = "AJMHNA2"
FACES = {0: "AJMHF0", 32: "AJMHF1"}         # shift -> name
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

# --- the last fight: (kind, count, after: seconds it holds back once the player first stands in the hall NOW,
# skill: the lowest it is there on (None: thinned as ambushers are), spots (local)). 20 on skill 3 (Vadim's table)
FIGHT = [
    (HK, 2, 0, None, [(320, 224), (704, 224)]),                                  # round the machine's south face,
    (IMP, 4, 0, None, [(400, 96), (624, 96), (336, 336), (688, 336)]),           # 128..256 from the frame
    (REV, 2, 3, None, [(96, 288), (928, 288)]),                                  # the west and east walls
    (CG, 2, 3, None, [(96, 160), (928, 160)]),
    (CACO, 2, 3, None, [(112, 576), (912, 576)]),
    (VILE, 1, 7, 2, [(512, 640)]),                                               # north of the machine (it hides the
    (PINK, 2, 7, None, [(352, 624), (672, 624)]),                                # frame's mouth from the arch-vile)
    (BARON, 2, 12, None, [(64, 64), (960, 64)]),                                 # the four corners
    (MANC, 1, 12, None, [(944, 704)]),
    (IMP, 2, 12, None, [(64, 704), (144, 704)]),
]
MEGA = (584, 160)               # a megasphere on the dais beside the desk
SUPPLY = (2049, 2046, 17)       # map_opendoor.SUPPLY's tier 2; RATIO 2.0; the health as its rule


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
        machine = MACHINE
        if c.then:
            furn = [(r, dict(floor=FLOOR + 128, ftex=GL.name("CT", 1), side=GL.name("CS", 1))) for r in BANKS]
            furn += [(r, dict(floor=FLOOR + 48, ftex=GL.name("CK", 1), side=GL.name("CN", 1))) for r in CONSOLES]
            base = dict(wall=EX, ftex=FE, ctex=KE, id=LIGHT_TAG, light=176)
            furn.append((SHUTTER, dict(ceil=FLOOR, wall=SHUTTER_TEX, ctex="AJTRIMF", id=SHUTTER_TAG)))
        elif c.now:
            furn = [(POCKET, {})]
            base = dict(DOOM_HALL, light=NOW_LIGHT, raw=leak(P.SRC))
        else:                                   # AFTER: NOW's dead hall, no frame (its recess the machine's body)
            furn = []
            base = dict(DOOM_HALL, light=AFTER_LIGHT)
            machine = [(r, ch if ch is not None else pillar("MC")) for r, ch in MACHINE]
        if not c.then:
            furn.append((HOUSING, None))        # (the second mouth's housing: its passage and recess laid below)
        furn += [(r, dict(ftex="AJUDU2" if c.then else "AJUDU3")) for r in DUCTS]
        fit(c, (0, 0) + SIZE, machine + [DAIS, DESK_BOX] + furn, floor=FLOOR, ceil=FLOOR + H, **base)
    # the frame: the clocked door's alone at both times (its trim says so); not one of the leak's frames
    lv.tagged(P.SRC, lambda: t.clock_frame(L((480, 320)), L((544, 320)), (0, 1), FRAME, FLOOR, when=(NOW, THEN)))
    t.line(L((480, 320)), L((544, 320)), upper=Part("MC"), dontpegtop=True)
    for c in t.copies:                          # the machine's faces (map_longrun: MACHINE_FACES), NOW and AFTER dead
        dead = not c.then
        lit = dict(lit=MACHINE_LIT) if dead else {}
        for a, b, face in MACHINE_FACES:
            c.line(L(a), L(b), lower=GL.mach_name(face, dead), exact="lower", **lit)
        if c.after:                             # (AFTER no frame: the face where its mouth is NOW, plain)
            c.line(L((480, 320)), L((544, 320)), lower=GL.mach_name("I", True), **lit)
            continue
        c.line(L((480, 320)), L((544, 320)), upper=GL.mach_name("O", c.now))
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
    for (x, y), kind, solid in (((288, 736), TALL_T, 1), ((736, 736), TALL_T, 1), ((168, 584), TROLLEY_T, 0),
                                ((548, 158), SMALL_T, 0)):
        then.thing(*L((x, y)), kind, args=(1, solid))
    # the doorway: the hall's wall goes on over it
    t.line(L((0, DOOR[0])), L((0, DOOR[1])), now=dict(upper=DOOM_HALL["wall"]), after=dict(upper=DOOM_HALL["wall"]),
           then=dict(upper=EX), dontpegtop=True)
    # the corridor, from the doors' leaves to the hall; NOW from the passage itself (no door there NOW)
    y0, y1 = O[1] + DOOR[0], O[1] + DOOR[1]
    x0 = PASSAGE_X + LEAF
    t.room((x0, y0, O[0], y1), floor=FLOOR, ceil=FLOOR + 128,
           now=dict(DOOM_HALL, light=NOW_LIGHT, raw=leak(P.SRC)), after=dict(DOOM_HALL, light=AFTER_LIGHT),
           then=dict(wall=Part("CO"), ftex=Part("FC"), ctex=Part("KC"), light=216))
    t.now.room((PASSAGE_X, y0, x0, y1), floor=FLOOR, ceil=FLOOR + 128, **DOOM_HALL, light=NOW_LIGHT, raw=leak(P.SRC))
    t.after.room((PASSAGE_X, y0, x0, y1), floor=FLOOR, ceil=FLOOR + 128, **DOOM_HALL, light=AFTER_LIGHT)
    # THEN: the institute's doors (the MACHINE HALL face), standing open (THEN is at peace)
    gate = then.sector([(PASSAGE_X, y0), (x0, y0), (x0, y1), (PASSAGE_X, y1)], floor=FLOOR, ceil=FLOOR + 124,
                       wall=GATE_FACE, ftex="AJTRIMF", ctex="AJTRIMF", light=176)
    for y in (y0, y1):
        then.line((PASSAGE_X, y), (x0, y), mid="AJTRIM", dontpegbottom=True)
    # NOW and AFTER: an open doorway 48 deep in the hall's east wall (the red skull's Doom door was there until
    # 2026-12-03: it is the second mouth's now), the ruined post behind it; NOW its supplies for AFTER (fight())
    ex = O[0] + SIZE[0]
    ey0, ey1 = O[1] + EAST_DOOR[0], O[1] + EAST_DOOR[1]
    t.now.room((ex, ey0, ex + 48, ey1), floor=FLOOR, ceil=FLOOR + 128, **DOOM_HALL, light=NOW_LIGHT, raw=leak(P.SRC))
    t.after.room((ex, ey0, ex + 48, ey1), floor=FLOOR, ceil=FLOOR + 128, **DOOM_HALL, light=AFTER_LIGHT)
    for c in (t.now, t.after):
        c.line((ex, ey0), (ex, ey1), upper=DOOM_HALL["wall"], dontpegtop=True)
        c.line((ex + 48, ey0), (ex + 48, ey1), upper=DOOM_HALL["wall"], dontpegtop=True)
    assert CLOSET[0] == ex + 48 and CLOSET[1] < ey0 and ey1 < CLOSET[3]
    surroundings(lv)
    second_mouth(lv)
    # the ledger: one thing NOW (it watches the machine, the desk's keys, the player's first steps in the hall NOW)
    t.now.thing(*L((512, 700)), LEDGER_T)
    lv.machine = dict(hall=LB((0, 0) + SIZE), corridor=(PASSAGE_X, y0, O[0], y1), closet=CLOSET,
                      housing=LB(HOUSING), pocket=LB(POCKET))


def second_mouth(lv):
    """The machine's second mouth (HOUSING): NOW the red skull's Doom door at the housing's north end (lock 129; it
    stays open once opened; from behind it opens without a key), the passage 80 deep south to the standing doorway's
    mouth (153, open exactly while the clocked door hangs in the machine, 170 THEN: AjarStanding, after.zs); AFTER the
    same passage, no door, the doorway's far end (253). NOW the pocket's three lines in front of frame 150."""
    t = lv.t
    x0, x1 = (O[0] + x for x in MOUTH_X)
    ly0, ly1 = (O[1] + y for y in MOUTH_LEAF)
    my = O[1] + MOUTH_Y
    leaf = t.now.sector([(x0, ly0), (x0, ly1), (x1, ly1), (x1, ly0)], wall="DOOR3", ftex="FLAT20", ctex="FLAT20",
                        floor=FLOOR, ceil=FLOOR, light=160, raw=leak(P.SRC))
    t.now.line((x0, ly1), (x1, ly1), special=13, args=(0, 24, 0, 129), playeruse=True, repeatspecial=True, exact=True,
               back=leaf)                                       # the red skull's lock; it stays open
    t.now.line((x0, ly0), (x1, ly0), special=11, args=(0, 24), playeruse=True, repeatspecial=True, exact=True,
               back=leaf)                                       # from behind: no key, it stays open
    for x in (x0, x1):
        t.now.line((x, ly0), (x, ly1), mid="DOORRED", dontpegbottom=True)
    passage = dict(floor=FLOOR, ceil=FLOOR + 128, **DOOM_HALL)
    t.now.room((x0, my, x1, ly0), **passage, light=NOW_LIGHT, raw=leak(P.SRC))
    t.after.room((x0, my, x1, ly1), **passage, light=AFTER_LIGHT)
    t.standing(STANDING, (x0, my), (x1, my), (0, -1), FRAME + THEN_ID, ((x0 + x1) // 2, my + 40), floor=FLOOR)
    # the pocket in front of frame 150 NOW
    px0, py0, px1, py1 = LB(POCKET)
    for a, b in (((px0, py1), (px0, py0)), ((px0, py0), (px1, py0)), ((px1, py0), (px1, py1))):
        t.now.line(a, b, blockmonsters=True, blockhitscan=True, blockprojectiles=True, blocksight=True)


def sign(c, a, b, out, part, words, head):
    """post21's sign: one of SIGNS, by its words (the key asserted: the same picture as MAP21's)."""
    name = {v[2]: k for k, v in SIGNS.items()}[words]
    w = abs(a[0] - b[0]) + abs(a[1] - b[1])
    assert SIGNS[name] == (c.look, part, words, shift(c.P(a), c.P(b), out), w, head), (name, c.look, shift(c.P(a), c.P(b), out), w)
    c.line(a, b, upper=name, exact=True, dontpegtop=True)


def surroundings(lv):
    """The hall's surroundings as MAP21's (PLAN.md, "MAP25: the machine hall's surroundings as MAP21's (2026-12-01)";
    tools/post21.py, MAP21's own pieces). THEN: the east doorway open into the security post (the porter's desk, the
    glazed pass office, the key board, the notice, the turnstile, the goods edge), the corridor's first stretch beyond
    it (the clock, the wall newspaper, NO DOORS BEYOND THIS POINT; frames 103 and 104 shut doors here, faces only),
    the night grille shut across it and the corridor beyond seen to STUB_END (scenery: the grille stops everything),
    the brass shutter in the hall's north wall (a face: MAP25's night room is elsewhere). Nothing to pick up, no
    monster, no frame; USE at the faces does nothing and says nothing. The goods edge is a step of 20 and 20 (in MAP21
    a drop of 40, one way): with no frame in the stretch a door carried down could not be carried out, so it is a way
    both ways here. NOW: behind the red skull's door the same post, ruined, in the source's Doom look (BLUE leans in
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
    post21.goods_edge(then, AT, floor=-20)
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
    post21.no_doors(then, sign, AT)
    post21.turnstile_back(then, AT)
    then.cut(*(AT.p(q) for q in post21.CLOCK))
    then.line(*(AT.p(q) for q in post21.CLOCK), mid=Part("NB"), exact=True)
    a, b, out, kind, part = post21.NEWSPAPER
    hang(a, b, out, GL.picture_name("WN", 1, "CO", 0), 0)              # (AJUWN1)
    then.thing(*AT.p(post21.TROLLEY_AT), TROLLEY_T, args=(1, 0))
    # the shut doors: where MAP21 has frames 103 and 104, and the corridor's end beyond the grille
    for a, b, out in (post21.FRAME103, post21.FRAME104, ((1376, STUB_END), (1440, STUB_END), (0, 1))):
        a, b = AT.p(a), AT.p(b)
        sh = shift(then.P(a), then.P(b), out)
        then.cut(a, b)
        then.line(a, b, mid=FACES[sh], exact=True)
    post21.north_shutter(then, AT)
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
    """The last fight (FIGHT) as ambushers, laid after the level's own (the thinning counts on); the hall's supplies
    by the level's rule (the hall its own place: ammunition RATIO times the hit points on skill 3, then a medikit
    every 500 and a stimpack every 400), along the walls; the budget asserted at every skill. Returns the lines."""
    import map_opendoor as M
    m, t = lv.m, lv.t
    mine, spots = [], []
    mx, my = MOUTH
    for kind, n, after, skill, where in FIGHT:
        assert len(where) == n, (kind, where)
        for x, y in where:
            assert 128 <= math.hypot(x - mx, y - my) <= 256 or after, (kind, x, y)
            r = RADIUS.get(kind, 20)
            assert r + 16 <= x <= SIZE[0] - r - 16 and r + 16 <= y <= SIZE[1] - r - 16, (kind, x, y)
            assert all(max(abs(x - a), abs(y - b)) >= r + rb + 8 for a, b, rb in spots), (kind, x, y)
            # (clear of the way to the red skull's door in the east wall: 96 deep, 32 either side of its mouth)
            assert not (x + r > SIZE[0] - 96 and EAST_DOOR[0] - 32 < y + r and y - r < EAST_DOOR[1] + 32), (kind, x, y)
            # (clear of the pocket in front of frame 150 and of the second mouth's housing, by its radius and 8)
            for bx0, by0, bx1, by1 in (POCKET, HOUSING):
                assert x + r + 8 <= bx0 or x - r - 8 >= bx1 or y + r + 8 <= by0 or y - r - 8 >= by1, (kind, x, y)
            spots.append((x, y, r))
            i = m.ambushers = getattr(m, "ambushers", -1) + 1
            angle = round(math.degrees(math.atan2(my - y, mx - x)) / 45) * 45 % 360
            mine.append(len(m.things))
            m.thing(*L((x, y)), ajarmap.AMBUSH_T, angle=angle, id=ADOPTED, args=(FIGHT_CAUSE, kind, after, 0),
                    skill=skill if skill is not None else 1 if i % 2 == 0 else 3 if i % 4 == 3 else 2)
    assert sum(n for k, n, a, s, w in FIGHT) == 20
    assert sum(budget.HP[k] * n for k, n, a, s, w in FIGHT) == 6500
    # the arch-vile does not see the frame's mouth: every line from it to the mouth crosses the machine's body
    body = (384, 320, 640, 448)
    for kind, n, after, skill, where in FIGHT:
        if kind == VILE:
            for x, y in where:
                for mxx in (480, 496, 512, 528, 544):
                    ok = False
                    for k in range(1, 64):
                        px, py = x + (mxx - x) * k / 64, y + (320 - y) * k / 64
                        if body[0] < px < body[2] and body[1] < py < body[3]:
                            ok = True
                    assert ok, ("the arch-vile sees the frame's mouth", (x, y), mxx)
    hp = sum(budget.HP[k] * n for k, n, a, s, w in FIGHT)
    have = sum(budget.DMG[budget.DROP[k][0]] * budget.DROP[k][1] * n for k, n, a, s, w in FIGHT if k in budget.DROP)
    items, i = [], 0
    while have < M.RATIO * hp:
        kind = SUPPLY[i % 3]
        items.append(kind)
        a, v = budget.AMMO[kind]
        have += budget.DMG[a] * v
        i += 1
    items += [2012] * max(1, hp // 500) + [2011] * (hp // 400)
    # along the walls, 40 in, clear of the ambushers (their radius and M.AMBUSH_CLEAR), of the doorway, of each other
    ring = []
    w, h = SIZE
    ring += [(x, 40) for x in range(40, w - 39, 16)] + [(w - 40, y) for y in range(56, h - 39, 16)]
    ring += [(x, h - 40) for x in range(w - 56, 39, -16)] + [(40, y) for y in range(h - 56, 55, -16)]
    ok = [p for p in ring if all(max(abs(p[0] - a), abs(p[1] - b)) >= r + M.AMBUSH_CLEAR for a, b, r in spots)
          and not (p[0] < 96 and DOOR[0] - 48 <= p[1] <= DOOR[1] + 48)
          and not (p[0] > SIZE[0] - 96 and EAST_DOOR[0] - 48 <= p[1] <= EAST_DOOR[1] + 48)]
    step = len(ok) / len(items)
    picked = []
    for k in range(len(items)):
        p = ok[int(k * step)]
        assert all(max(abs(p[0] - a), abs(p[1] - b)) >= 40 for a, b in picked), (p, len(items), len(ok))
        picked.append(p)
    first = len(m.things)
    for kind, p in zip(items, picked):
        t.now.thing(*L(p), kind, id=DOOMS)
    t.now.thing(*L(MEGA), 83, id=DOOMS)
    supplies = list(range(first, len(m.things)))
    skills = m._skills()
    worst = {}
    for level in (1, 2, 3, 4):
        r = budget.reckon([m.things[j] for j in mine + supplies], [skills[j] for j in mine + supplies], level)
        ratio = r["dmg"] / max(r["hp"], 1)
        assert ratio >= 1.6, ("the machine hall", level, r)
        worst[level] = (ratio, sum(r["monsters"].values()))
    lv.fight_things = mine
    return [f"    MAP25 the machine hall NOW (its own place; the last fight, 4 waves, cause {FIGHT_CAUSE}): "
            + ", ".join(f"skill {lv_} {n} monsters, ammunition x{ratio:.2f}" for lv_, (ratio, n) in worst.items())
            + f"; {len(items)} supplies along the walls ({len(items) - len([k for k in items if k in (2011, 2012)])} "
            f"ammunition, {len([k for k in items if k in (2011, 2012)])} health) and a megasphere by the desk"]
