"""Shared pieces for Ajar maps: door colours, frame/far-side recesses, door things.

Line ids: 1xx = frames, 200 + colour = that door's far side; a fixed
doorway number n uses 150 + n and 250 + n
(number 9 is every level's way out: way_out()). 270-289 are the places a
Stray door may open onto (stray_place). 190 is the frame of a way out the
player builds (way_home), 590 both of its mouths; 193 and 591 the same for
a secret way out the player builds (MAP15). 194 and 195 are the two plain
brass frames of a way out built with a Pair (way_pair, MAP20).
"""
import look_busdoor

FRAME_T, DOOR_T = 20001, 20002
KEY_T = {"1": 20011, "2": 20012, "3": 20013, "4": 20014}      # room keys, by number
BONES_T = 20224     # AjarOldBones (town.zs): a monster dead forty years, a prop; args[0] whose (1 baron, 2 mancubus)
LOCK = {"1": 41, "2": 42, "3": 43, "4": 44, "12": 45, "23": 46, "34": 47, "123": 48}   # src/lockdefs.txt
RED, BLUE, GREEN, YELLOW, VIOLET, PINK = 1, 2, 3, 4, 5, 6
STRAY = 7           # the Stray door: no far side of its own (see stray_place)
TEAL, ORANGE = 8, 9 # the colours of Pairs (see pair)
NAMES = {RED: "RED", BLUE: "BLUE", GREEN: "GREEN", YELLOW: "YELLOW", VIOLET: "VIOLET", PINK: "PINK"}
# A Pair's two leaves in a PUZZLE graph (solve.py): keys of their own, since
# both are one colour. doors={**ajarmap.leaves(TEAL, "hall", "hall"), ...}
LEAVES = {TEAL: (81, 82), ORANGE: (91, 92)}
NAMES.update({81: "a TEAL leaf", 82: "the other TEAL leaf", 91: "an ORANGE leaf", 92: "the other ORANGE leaf"})
# The Trio (the Trio lab, tools/map_trio.py; src/zscript/trio.zs): three leaves of BLACK, chalked I, II and III. In a
# PUZZLE graph (solve.py, "The Trio") each leaf has a key of its own, 170 + 10 x (the trio's number - 1) + its index:
# the first trio's are 171, 172, 173. doors={**ajarmap.trio_leaves(1, "hall", "hall", 105), ...}, and
# names={**ajarmap.NAMES, **ajarmap.trio_names(1)}
BLACK = 18          # the Trio's colour: AjarDoor args[1] (AjarTrio.BLACK)
TRIO_LEAF = 10      # a Trio leaf's door thing args[3]: TRIO_LEAF x the trio's number + its index (1, 2, 3)
TRIO_MOUNTED = 100  # ... plus this for a leaf that starts hung and is mounted, bolted to its frame (trio(mounted=))
NUMERALS = ("I", "II", "III")


def trio_key(number, index):
    return 170 + 10 * (number - 1) + index


def trio_names(number):
    return {trio_key(number, i): f"BLACK {n}" for i, n in enumerate(NUMERALS, 1)}


def leaves(colour, *where):
    """The PUZZLE entries of a Pair's two leaves: each of `where` is the
    region a leaf leans in, or the line id of the frame it starts hung in."""
    a, b = LEAVES[colour]
    return {k: dict(pair=o, **({"lean": w} if isinstance(w, str) else {"frame": w}))
            for k, o, w in ((a, b, where[0]), (b, a, where[1]))}


def trio_leaves(number, *where):
    """The PUZZLE entries of a Trio's three leaves, I, II, III: each of `where` is the region a leaf leans in, or the
    line id of the frame it starts hung in (solve.py, "The Trio"; the PUZZLE also needs trio_rule)."""
    assert len(where) == 3
    return {trio_key(number, i): dict(trio=(number, i), **({"lean": w} if isinstance(w, str) else {"frame": w}))
            for i, w in enumerate(where, 1)}


BLACK_FRAME = 18    # a frame's args[4] (recess only=): a black frame (black_frame; AjarTrio, trio.zs)
BLACK_TRIM = ("AJ3FT", "AJ3FF")         # its dark trim (gfx_trio.py)


def black_frame(m, m1, m2, out, floor, line_id, takes, *, color=None):
    """A black frame (MAP13's ring, 2026-12-10): a frame with a dark trim of its own that takes only the leaves
    `takes` of the level's Trio (indices: 1 I, 2 II, 3 III) and no other door. On a map with a black frame a leaf
    hangs in no other frame (AjarTrio.Refuses, trio.zs). The frame's args[1] holds the leaves as bits (bit i: leaf i),
    args[4] BLACK_FRAME. In a PUZZLE graph: `only={line_id: (the leaves' keys)}`, and every plain frame `only` the
    doors that are not leaves. Its numeral plate is the map's own picture (MAP13: gfx_institute2)."""
    assert takes and set(takes) <= {1, 2, 3}
    recess(m, m1, m2, out, floor, line_id, far_id(RED), color=color, trim=BLACK_TRIM,
           home=sum(1 << i for i in set(takes)), only=BLACK_FRAME)
DEPTH = 16          # recess depth
PLATE_HEAD, PLATE_JAMB = "AJTRPH", "AJTRPL"      # a steel frame's head, its jamb, with the Institute's plate on it (recess(plate=))
DOOR_H = 96
# Space behind each portal line (engine requirement). A thing crosses when its
# centre does, and its whole box must then still fit in front of the stub's
# back wall: the stub has to be deeper than the thing's radius plus one step
# of its walk. 32 let zombies through but not a demon (radius 30, step 10).
STUB = 48


def far_id(colour):
    return 200 + colour


# The builders' doorway (PLAN.md, "BEFORE's frames are builders' doorways, the pattern plate, the maker's plate",
# 2026-12-20): BEFORE (ten years before THEN) the Institute had not yet studied doors, and its frames are later copies
# of the one the first door was found hanging in. So a frame that stands BEFORE (MAP24's piers, MAP30's town) is new
# unpainted timber, the same shape and size as the Institute's (AJTRIM, AJTRIMF, AJFRAME): tools/gfx_rawframe.py.
# recess(**RAW_FRAME): its trim, and `blank`, its empty face, written on the portal line as the UDMF field user_blank
# of its sides too, so that AjarHandler.Link shows it, not AJFRAME, each time the frame is emptied (rawframe.zs).
RAW_TRIM = ("AJRAWTR", "AJRAWTF")
RAW_FACE = "AJRAWFR"
RAW_FRAME = dict(trim=RAW_TRIM, blank=RAW_FACE)
# ... and a far side that stands BEFORE, where nobody knows of doors yet (MAP24's trial pit, 242, 2026-12-22): the same
# timber, and while its door is not hung a doorway boarded up, not the door's colour (`blank` on a far side: user_shut)
RAW_BOARDS = "AJRAWBD"
RAW_FAR = dict(trim=RAW_TRIM, blank=RAW_BOARDS)


SITE_PICTURES = {f"AJSITE{k}" for k in (1, 2, 3, 5, 6, "7A", "7B")}


def site_plate(m, a, b, which, whole=None):
    """The plate MAP25's field trials room has over a site's test doorway, on the wall a-b beside that site's first frame
    (maps 1, 2, 3, 5, 6, 7; gfx_early.py: the whole piece of wall a-b, as wide and as high as it stands in the map, a the
    end at the left of who looks at it or at the right; `whole`: the picture's own two ends, where a-b shows a part of
    it). An excerpt() brings it to NOW's copies alone (`emblems`)."""
    tex = f"AJSITE{which}"
    assert tex in SITE_PICTURES
    m.line(a, b, mid=tex, exact=True, **(dict(whole=whole) if whole else {}))


def recess(m, m1, m2, out, floor, line_id, target, *, far_colour=None, color=None, arch=None, trim=None,
           home=0, chain=None, only=False, tag=0, height=None, stub=None, fit=False, blank=None,
           stub_dry=False, plate=False):
    """A 64-wide door recess whose mouth is m1-m2 and which goes `out` of the room.

    Frames (far_colour None) get an AjarFrame thing and a usable mouth line.
    Far sides show the closed door of their colour until that door is hung.
    `target` is any valid portal line id; the script empties every portal at load.
    `arch` ("frame" or "far") makes it one end of a fixed doorway instead: see doorway().
    `trim` is (texture, flat) for the surround instead of the usual one.
    `home` (frames only) is the far-side line id of the door that makes this
    frame a way out: see way_home(). `chain` (frames only) is (the far-side
    line id of the pair's other door, the line id of the other brass frame):
    see brass_pair(). `only` (frames with `home`): no other door hangs in it;
    2: none but the two of `home` and `chain`, and it is no way out by itself
    (way_longer). `only=3` with `home` a Pair's colour (TEAL, ORANGE): the
    frame takes a leaf of that Pair and nothing else (MAP12's booth; in a
    PUZZLE graph `only={frame: the two leaves' keys}`). `only=4` with `home` a
    plain colour: the frame takes any door but that one, and its trim says so
    (MAP11's archive; in a PUZZLE graph `only={frame: every other door}`).
    `only=PAIR_ANY` (7) with `chain` (the other frame, 0): the frame takes any
    door, and it is one of the two frames of a way out built with a Pair
    (way_pair). `tag` is a sector tag for the recess and its stub: that of
    the lift car it is in, so that it rides with the car (see lift_button).
    `height`: the recess and stub that high, not DOOR_H (MAP26's 128 wide doors: a cyberdemon is 110 high).
    `stub`: the stub that deep, not STUB (MAP26: a thing is let through a portal line only while the far end of its
    box, past the line, is in a sector: a mancubus (radius 48) and an arachnotron (64) need more than 48).
    `fit`: the picture on the portal line (the shut door's face, the empty frame) scaled to the mouth, where that is
    not 64 by 96 (MAP26: 128 by 128; unscaled, its 64 by 96 picture stood twice side by side over a gap 32 high).
    `blank`: a frame's empty face, not AJFRAME, also each time the frame is emptied (RAW_FRAME: BEFORE's
    builders' doorway; the portal line's sides carry it as user_blank, src/zscript/rawframe.zs); a far side's
    face while its door is not hung, not the shut door of its colour (RAW_FAR; carried as user_shut).
    `stub_dry` (with a `tag` that is a basin's: MAP20): the stub is cut in two 1 behind the portal line, and only the
    sliver that touches the line keeps the tag; nothing needs water further in. GLES draws in a door's opening what
    is in the sector behind its portal line (PLAN.md, "The GLES doors viewed"): the whole stub's water was a band.
    Not the whole stub without the tag: the water's side then stands on the portal line, over the empty frame.
    A stub in a lift car or on a belt keeps the tag whole: it moves with the recess.
    `plate` (a frame of the plain steel, 96 high; maps 1 to 10, 2026-12-26): the Institute's property plate, screwed
    to the frame's head over the middle of its mouth (PLATE_HEAD, gfx_early.py: the steel over the mouth, up to 448,
    is that picture). plate="jamb": where the room's own wall stands over the mouth (the map gives the mouth's line an
    `upper`), so that the frame has no face there: on its right jamb as one stands before it, the middle 48 over the
    floor (PLATE_JAMB: the whole jamb).
    """
    h = height or DOOR_H
    b1 = (m1[0] + out[0] * DEPTH, m1[1] + out[1] * DEPTH)
    b2 = (m2[0] + out[0] * DEPTH, m2[1] + out[1] * DEPTH)
    if arch:
        wall, flat, mid = (trim or ("AJARCH", "AJARCHF")) + ("AJFRAME",)
    elif far_colour:
        wall, flat, mid = f"AJTR{far_colour}", f"AJTF{far_colour}", f"AJDR{far_colour}"
    else:
        wall, flat, mid = "AJTRIM", "AJTRIMF", "AJFRAME"
    if trim:
        wall, flat = trim
    elif only == 4:
        wall, flat = f"AJNO{home}", f"AJNF{home}"
    m.sector([m1, m2, b2, b1], floor=floor, ceil=floor + h, light=176,
             wall=wall, ftex=flat, ctex=flat, color=color, id=tag)
    # GZDoom only lets things walk through a portal line that has real space
    # behind it, so every portal line gets a small dark stub sector at its back.
    st = stub or STUB
    cuts = [(0, 1, tag), (1, st, 0)] if stub_dry and tag else [(0, st, tag)]
    q = lambda p, d: (p[0] + out[0] * d, p[1] + out[1] * d)
    for near, deep, t in cuts:
        m.sector([q(b1, near), q(b2, near), q(b2, deep), q(b1, deep)], floor=floor, ceil=floor + h, light=96,
                 wall=wall, ftex=flat, ctex=flat, id=t)
    if len(cuts) > 1:
        m.line(q(b1, 1), q(b2, 1), upper="-", lower="-")
    # Line_SetPortal: target id, this line, type 1 (teleporter), align to floor
    width = ((m2[0] - m1[0]) ** 2 + (m2[1] - m1[1]) ** 2) ** 0.5
    scale = {"midscale": (64 / width, DOOR_H / h)} if fit and (abs(width - 64) > 1e-6 or h != DOOR_H) else {}
    if plate:
        assert not (far_colour or arch or trim or only == 4) and h == DOOR_H, (line_id, "no plain steel frame: no plate")
        if plate == "jamb":
            on_right = (m2[0] - m1[0]) * out[1] - (m2[1] - m1[1]) * out[0] > 0   # m2 at the right of who looks `out`
            m.line(*((m2, b2) if on_right else (m1, b1)), mid=PLATE_JAMB)
        else:
            m.line(m1, m2, upper=PLATE_HEAD, exact=True)
    if blank and not arch:
        mid = blank
        scale = dict(scale, sideuser={"user_shut" if far_colour else "user_blank": blank})
    m.line(b1, b2, id=line_id, special=156, args=(target, 0, 1, 1), mid=mid, **scale)
    if arch == "frame" or not (arch or far_colour):
        m.line(m1, m2, special=130, args=(line_id,), playeruse=True, repeatspecial=True)
        m.thing((b1[0] + b2[0]) / 2 - out[0] * 8, (b1[1] + b2[1]) / 2 - out[1] * 8,
                FRAME_T, id=line_id, height=0, args=(line_id, home) + tuple(chain or (0, 0)) + (int(only),))


LIFT = 700          # sector tag of a level's lift car, and of the recesses in it
LIFT_T = 20050      # AjarLiftButton


def lift_button(m, a, b, z, tid, at, *, tag=LIFT, tex="AJEXIT", foot=False):
    """A button on the wall a-b that sends the lift car (every sector with
    `tag`: the car, and the recesses in it, made with recess(tag=)) to the
    floor height z. The car's floor and ceiling move together, so a landing
    is a sector beside it whose floor is at a stop's height and whose
    ceiling is lower than the car's floor at the next stop up: at any other
    stop it is a wall. `tid` is a thing id of its own for each button, `at` any
    spot in the room for the thing that stands for it. `foot`: `tex` is
    laid from the floor up (a plate at hand height on a strip of its own).
    A frame or a far side in the car rides with it (src/zscript/lift.zs)."""
    m.cut(a, b)
    m.line(a, b, special=130, args=(tid,), playeruse=True, repeatspecial=True, mid=tex, exact=True,
           **(dict(dontpegbottom=True) if foot else {}))
    m.thing(at[0], at[1], LIFT_T, id=tid, args=(tag, z))


TARGET_T, EMITTER_T, WATCH_T = 20060, 20061, 20062     # AjarTarget, AjarEmitter, AjarWatch (src/zscript/optics.zs)


# The steel leaf (bolted(), steel(), ajarthen's fire doors, the labs' gates) is drawn once for each width a mouth of
# one has (gfx.bolt_leaf): one leaf as wide as the mouth, never the 64 one begun again or cut (Vadim, MAP20's back
# stair, 2026-12-18: "should this door look this way?"; tools/doorfacecheck.py). A new width: add it here.
BOLT_WIDTHS = (64, 96, 128, 192, 448, 640)


def bolt_face(width):
    """The steel leaf's picture for a mouth `width` wide: AJBOLT (64), AJBO0096, AJBO0128 ..."""
    w = round(width)
    if abs(w - width) > 0.01 or w not in BOLT_WIDTHS:
        raise ValueError(f"no steel leaf is drawn {width:g} wide (ajarmap.BOLT_WIDTHS: {BOLT_WIDTHS}): add the width "
                         "there, or the 64 one would be begun again or cut on the door")
    return "AJBOLT" if w == 64 else f"AJBO{w:04d}"


def mouth(a, b):
    return ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5


def steel(m, a, b, out, floor, tag, *, thick=16):
    """A steel door with no handle on either side, between two rooms `thick`
    apart: a-b is its mouth (one of BOLT_WIDTHS), `out` points to the other room. It opens
    for good when the target() with its `tag` is set off. In a PUZZLE graph:
    a walk link each way that needs a key (a letter) listed in `sights`."""
    c = (a[0] + out[0] * thick, a[1] + out[1] * thick)
    d = (b[0] + out[0] * thick, b[1] + out[1] * thick)
    m.sector([a, b, d, c], floor=floor, ceil=floor, light=160, wall=bolt_face(mouth(a, b)), ftex="AJTRIMF",
             ctex="AJTRIMF", id=tag)
    for p, q in ((a, b), (c, d)):
        m.line(p, q, exact=True)
    for p, q in ((a, c), (b, d)):
        m.line(p, q, mid="AJTRIM", dontpegbottom=True)


def target(m, x, y, tag, *, beam=False, z=32, unseen=False, noblast=False, back=False):
    """Something to shoot, `z` above the floor at x, y (stand it 12 clear of
    its wall): set off, it opens every steel() door with `tag`. A plain one
    is set off by any shot of the player's, also through a hung door (the
    engine carries bullets through). With `beam` it is a sensor, and only an
    emitter()'s beam sets it off. In a PUZZLE graph: `sights`. `unseen`:
    until it is set off it is drawn only in mirrors. `noblast` (MAP09's bolt,
    behind a glass pane: a blast goes by sight, and sight passes the pane):
    a blast does not set it off, only a direct hit (args[3]). `back` (with
    `beam`; MAP13's RETURN, behind the emitter's own lamp): the beam has come
    home round the Trio's ring, and it says so (args[4])."""
    assert beam or not back
    m.thing(x, y, TARGET_T, height=z, args=(tag, int(beam), int(unseen), int(noblast), int(back)))


UNSEEN_T = 20093    # AjarUnseen


def unseen(m, box):
    """Every monster that stands in `box` (x1, y1, x2, y2) when the level
    begins is drawn only in mirrors (a Line_Mirror wall) while it is alive
    and in the box. So is one an ambush() brings into the box later
    (2026-11-19)."""
    x1, y1, x2, y2 = box
    m.thing((x1 + x2) / 2, (y1 + y2) / 2, UNSEEN_T, args=((x2 - x1) // 2, (y2 - y1) // 2))


def emitter(m, x, y, angle, tid, a, b, *, tex="AJEXIT", foot=False):
    """A fixed lamp at x, y that fires a beam along `angle` (40 above the
    floor) when the button on the wall piece a-b is pressed. The beam is a
    missile: it goes through a hung door and keeps its line, so it comes out
    square to whatever frame the door of the far side it flew into hangs in.
    `foot`: `tex` is laid from the floor up, as in lift_button()."""
    m.thing(x, y, EMITTER_T, angle=angle, id=tid)
    m.cut(a, b)
    m.line(a, b, special=130, args=(tid,), playeruse=True, repeatspecial=True, mid=tex, exact=True,
           **(dict(dontpegbottom=True) if foot else {}))


def watch(m, box, colour):
    """The room `box` (x1, y1, x2, y2) is the far side of the door `colour`,
    and what lives there fires through that door wherever it hangs: at the
    player before its frame, and at whatever is in another watched room
    whose door hangs in the frame facing it (AjarHandler.OpticsTick)."""
    x1, y1, x2, y2 = box
    m.thing((x1 + x2) / 2, (y1 + y2) / 2, WATCH_T, args=((x2 - x1) // 2, (y2 - y1) // 2, far_id(colour)))


OLD_DOOR = 4        # door thing args[3]: an old door from the start, forty years (door(old=40)), or ten (args[4] 10)


def door(m, colour, x, y, *, angle=0, frame=0, unseen=False, old=0):
    """A door thing. With `frame` it starts hung there (x, y only pick the sector);
    otherwise it leans at x, y facing `angle`. `unseen`: until it is first
    taken it is drawn only in mirrors (and has no glow). `old=40` (with
    `frame`): it is an old door from the start, a colour door hung there forty
    years ago and rusted to its frame (AjarDoor.OLD, made at load: ajar.zs
    WorldLoaded). It looks forty years old, so does its far side's surround,
    and nobody takes it down or swaps it: in a PUZZLE graph it `stays` in
    that frame. To every tool here it is the colour door it was (args[1]).
    `old=10` (MAP29's PINK in the market, the fourth version): the same, hung there ten years ago: it has the look then.zs
    gives an old self ten years old (dulled, AJO1..6; its far side's surround AJTRnO), args[4] 10 (forty: args[4] 0, as
    every map before it)."""
    assert old in (0, 10, 40) and not (old and (unseen or not frame)), \
        "an old door is forty or ten years old and hangs from the start"
    m.thing(x, y, DOOR_T, angle=angle, args=(far_id(colour), colour, frame, OLD_DOOR if old else 2 if unseen else 0)
            + ((10,) if old == 10 else ()))


RUSTED_LEAF = 5      # door thing args[3]: a Pair's leaf hung from the start and rusted to its frame (pair(rusted=))


def pair(m, colour, *leaves, unseen=None, rusted=None):
    """A Pair: two leaves of one colour (TEAL or ORANGE) that open onto each
    other and have no far side. Each of `leaves` is (x, y, angle) for one
    that leans there, or (x, y, angle, frame) for one that starts hung.
    `unseen` (0 or 1): that leaf, which must lean, is drawn only in mirrors
    until it is first taken, as door(unseen=True) (the lab MIR, room 4).
    `rusted` (0 or 1): that leaf, which must start hung, is rusted to its
    frame (MAP26's night room, 2026-12-03): nobody takes it down or swaps it
    out ("Rusted to its frame.", as an old door), and it opens onto its twin
    wherever that hangs, as any leaf (AjarDoor.rusted, ajar.zs). In a PUZZLE
    graph that frame is the loose leaf's far side."""
    assert len(leaves) == 2 and colour in (TEAL, ORANGE)
    assert unseen is None or (unseen in (0, 1) and len(leaves[unseen]) == 3), "only a leaning leaf can be unseen"
    assert rusted is None or (rusted in (0, 1) and len(leaves[rusted]) == 4), "only a hung leaf can be rusted"
    for i, (x, y, angle, *frame) in enumerate(leaves):
        flag = 2 if i == unseen else RUSTED_LEAF if i == rusted else 0
        m.thing(x, y, DOOR_T, angle=angle, args=(0, colour, frame[0] if frame else 0, flag, colour))


def trio(m, *leaves, number=1, mounted=()):
    """A Trio (src/zscript/trio.zs): three leaves of BLACK, chalked I, II and III, with no far side of their own. Hung,
    a leaf opens one way onto the frame where another leaf of the trio hangs (which one is the rule: AjarTrio); a leaf
    whose target hangs nowhere is a shut door. Each of `leaves`, in the order I, II, III, is (x, y, angle) for one that
    leans there, or (x, y, angle, frame) for one that starts hung in that frame. `number` tells two trios in one map
    apart (1 on). `mounted`: the indices (1 I, 2 II, 3 III) of leaves that start hung and are mounted, bolted to their
    frames (MAP12's test bay, 2026-12-11): nobody takes one down or swaps it out, and it opens onto the next leaf that
    hangs as any leaf (AjarDoor.rusted, made at load by AjarTrio.Load: args[3] + TRIO_MOUNTED). In a PUZZLE graph:
    trio_leaves(), and that frame `stays` that leaf."""
    assert len(leaves) == 3 and 1 <= number <= 9
    assert set(mounted) <= {1, 2, 3} and all(len(leaves[i - 1]) == 4 for i in mounted), "only a hung leaf is mounted"
    for i, (x, y, angle, *frame) in enumerate(leaves, 1):
        flag = TRIO_MOUNTED if i in mounted else 0
        m.thing(x, y, DOOR_T, angle=angle, args=(0, BLACK, frame[0] if frame else 0, flag + TRIO_LEAF * number + i, 0))


FLIP = 20           # the Flip as an ordinary door: AjarDoor args[1] (AjarFlip.FLIP, flip.zs); the lab FLIP
FLIP_KEY = 20       # its key in a PUZZLE graph (solve.py, "The Flip as an ordinary door"): doors={FLIP_KEY:
                    # dict(flip=(region_a, region_b), lean=region)}, names={**NAMES, **FLIP_NAMES}
FLIP_NAMES = {FLIP_KEY: "the FLIP door"}


def flip(m, colour_a, colour_b, x, y, *, angle=0):
    """The Flip as an ordinary door (src/zscript/flip.zs; the lab FLIP, tools/map_flip.py): one 64 leaf with two far
    sides, far_id(colour_a) (its first) and far_id(colour_b), each a far side of a colour that has no door of its own
    on the map (recess(..., far_id(colour), ..., far_colour=colour)). It leans at x, y facing `angle` (it never starts
    hung). Every hang makes it open onto the side that is next (colour_a at the start), and the other becomes next.
    The thing's args: (far_id(colour_a), FLIP, 0, far_id(colour_b), 0); flip.zs takes args[3] into the door's own
    fields at load and makes it 0. Its pictures are drawn for YELLOW and PINK, in that order (gfx_hinge.py FLIP64;
    flip.zs ShutTex, Hand): another pair of colours wants a set of its own."""
    assert (colour_a, colour_b) == (YELLOW, PINK), "the 64 Flip's pictures are YELLOW's and PINK's (gfx_hinge.FLIP64)"
    m.thing(x, y, DOOR_T, angle=angle, args=(far_id(colour_a), FLIP, 0, far_id(colour_b), 0))


def doorway(m, n, a1, a2, a_out, a_floor, b1, b2, b_out, b_floor, *, a_color=None, b_color=None, trim=None,
            a_bus=None, b_bus=None, own_far=False):
    """Fixed doorway number n: a plain stone opening that joins two places for
    the whole level. Nobody can take it, and it has no colour: it is part of
    the building. In a PUZZLE graph it is two walk links, one each way.

    Underneath it is a door without a leaf, fixed in its frame (door thing
    args[3]), so monsters, shots and lodgers treat it like any hung door.

    `a_bus`, `b_bus`: that end is in a bus's side (bus()): dict(livery=, and behind=, head=, line=, front= as
    look_busdoor.end has them), and wears the look of the bus's doorways (AJAR_BUSDOOR, tools/look_busdoor.py)
    on every map with the bus alike; with AJAR_BUSDOOR=0 it is the plain opening as before. The other end's recess
    wears it too, unless the map dresses that end itself (`own_far`: LINE 2's mouth in MAP28's foyer)."""
    recess(m, a1, a2, a_out, a_floor, 150 + n, 250 + n, color=a_color, arch="frame", trim=trim)
    if a_bus:
        look_busdoor.end(m, a1, a2, a_out, **a_bus)
    recess(m, b1, b2, b_out, b_floor, 250 + n, 150 + n, color=b_color, arch="far", trim=trim)
    if b_bus:
        look_busdoor.end(m, b1, b2, b_out, **b_bus)
    elif a_bus and not own_far:
        look_busdoor.far(m, b1, b2, b_out, a_bus["livery"])
    m.thing((a1[0] + a2[0]) / 2 - a_out[0] * 24, (a1[1] + a2[1]) / 2 - a_out[1] * 24, DOOR_T,
            args=(250 + n, 0, 150 + n, 1))


WAY_OUT = 9         # the doorway number of every level's way out


def way_out(m, x, y, colour, *, floor=0, turned=False):
    """The way out, the same in every level: far sides have a colour, the
    way out has none. A night room (ink walls and ceiling with gold stars,
    dark floor with brass inlay, gold runner), 320 by 256 with its south-west
    corner at x, y on floor 0. The far side of the door `colour` is in the
    middle of its south wall. A brass doorway joins its west and east ends,
    which face each other down the room, so through either you see the room
    again and your own back in it; walking into either ends the level.
    Candelabra stand at both ends and repeat in the doorway. Put company
    in it with things; in a PUZZLE graph it is the goal.

    `colour` None (MAP17): no far side; the middle of the south wall is
    plain wall, and the caller makes the way in (a room touching it there
    opens onto it).

    `turned` (MAP20): the same room turned a quarter, x and y changed over
    about its south-west corner: 256 by 320, the way in in the middle of its
    west wall (y + 128 .. y + 192), the doorway joining its south and north
    ends. Its flats are turned with it (the sectors' rotation), so the room
    looks as it does elsewhere.

    It uses doorway number WAY_OUT (line ids 159 and 259). `floor`: the
    room's floor, where it is not 0 (MAP18's is in the basement)."""
    first = len(m.sectors)
    P, O = _night_room(m, x, y, floor, turned)
    if colour:
        recess(m, P(128, 0), P(192, 0), O(0, -1), floor, far_id(colour), 150 + WAY_OUT, far_colour=colour)
    doorway(m, WAY_OUT, P(320, 96), P(320, 160), O(1, 0), floor,
            P(0, 96), P(0, 160), O(-1, 0), floor, trim=("AJXA", "AJXAF"))
    for xx in (0, 320):
        m.line(P(xx, 96), P(xx, 160), special=243, args=(), playeruse=False, repeatspecial=False,
               playercross=True)
    for cx, cy in ((32, 48), (32, 208), (288, 48), (288, 208)):
        m.thing(*P(cx, cy), 35)                                   # candelabra
    if turned:
        for s in m.sectors[first:]:
            s["raw"] = dict(s["raw"], rotationfloor=90.0, rotationceiling=90.0)


def _night_room(m, x, y, floor, turned, cuts=(), color=None):
    """The night room's nine cells (way_out, way_pair): 320 by 256 with its south-west corner at x, y, or
    turned a quarter. Returns P(dx, dy), a point of the room (dx, dy) from its corner as it lies along x,
    and O(ox, oy), a direction, the same way. `cuts`: more places along it where its cells are cut (way_pair's
    grates), the runner and the way in to it as they were. `color`: a tint (way_pair's rose)."""
    def P(dx, dy):
        return (x + dy, y + dx) if turned else (x + dx, y + dy)

    def O(ox, oy):
        return (oy, ox) if turned else (ox, oy)

    along, across = sorted([0, 128, 192, 320] + list(cuts)), [0, 96, 160, 256]
    runner = lambda i, j: j == 1 or (along[i] == 128 and j == 0)
    if turned:
        room(m, [x + v for v in across], [y + v for v in along], lambda i, j: runner(j, i),
             ceil=floor + 160, light=150, wall="AJXW2", ftex="AJXG2", rug="AJXR2", ctex="AJXC2",
             **(dict(floor=floor) if floor else {}), **(dict(color=color) if color is not None else {}))
    else:
        room(m, [x + v for v in along], [y + v for v in across], runner,
             ceil=floor + 160, light=150, wall="AJXW2", ftex="AJXG2", rug="AJXR2", ctex="AJXC2",
             **(dict(floor=floor) if floor else {}), **(dict(color=color) if color is not None else {}))
    return P, O


PAIR_HOME, PAIR_HOME2 = 194, 195        # the two brass frames of a way out built with a Pair (way_pair)
SECRET_PAIR, SECRET_PAIR2 = 196, 197    # ... of a secret way out built with a Pair (way_pair(frames=, mouth=SECRET_MOUTH))
PAIR_ANY = 7                            # a frame's args[4] (recess only=): any door; a pair home with the frame in args[2]


def way_pair(m, x, y, *, floor=0, turned=False, grate=None, frames=None, mouth=None, rose=False):
    """A way out the player builds with a Pair (MAP20, 2026-11-28; plain
    frames since 2026-11-29). The night room of way_out(), but its two ends
    are not joined: in each stands an empty frame of plain brass, as
    way_home()'s (line ids PAIR_HOME at the west end, PAIR_HOME2 at the
    east; turned, the south and north ends), the two facing each other down
    the room. Neither says which door it wants: each takes any door, which
    hangs and swaps there as in any frame (recess only=PAIR_ANY) and opens
    where it always opens. Both leaves of one Pair (any Pair) hung there,
    one in each, and the room opens onto itself (each leaf leads to the
    other's frame, the Pair's own rule), and walking into either end ends
    the level (AjarHandler.ComeHome, for both leaves: Hang, PairHome).
    Either leaf can be taken down again, before and after (since
    2026-12-02: until then both stayed for good once both hung): taken
    down, or swapped out, the way out is shut again (AjarHandler.UnHome).
    Any other door there makes nothing: a leaf alone is shut or opens onto
    its twin's frame, as anywhere.

    No far side: the room needs a way in by which the doors are carried,
    the caller's (`turned`: the middle of its west wall, as way_out's; not
    turned, the middle of its south wall, x + 128 .. x + 192). Both mouths
    have line id HOME_MOUTH. Each frame's args[2] names the other (the way
    home of a Pair: AjarHandler.PairHome), args[1] and args[3] stay 0.

    `grate` (MAP20, as way_home's for MAP24): (tag, flat), the 32 of runner
    before each frame a grate of that flat, it and both frames' recesses
    with that sector tag (one OUTFALL basin, ajarwater: what comes through a
    door there runs away; the two frames, in one basin, link no water).

    A secret way out built with a Pair (MAP20's second night room, behind
    the left-handed bath, 2026-11-29): `frames` (SECRET_PAIR, SECRET_PAIR2)
    are the two frames' line ids instead (the first at the west or south
    end), `mouth` SECRET_MOUTH the mouths', and `rose` gives it the look of
    PINK's places (ROSE, as way_home(rose=True); its carpet is no secret
    sector here: the caller's way in is). Both leaves hung there, the mouths
    end the level by Exit_Secret, and the plain way out is not touched
    (AjarHandler.SecretFrame, ComeHome), as with way_home's SECRET_HOME."""
    one, two = frames or (PAIR_HOME, PAIR_HOME2)
    tinted = dict(color=ROSE) if rose else {}
    first = len(m.sectors)
    P, O = _night_room(m, x, y, floor, turned, (32, 288) if grate else (), **tinted)
    if grate:
        for a, b in ((0, 32), (288, 320)):
            cell = {P(a, 96), P(a, 160), P(b, 160), P(b, 96)}
            k = next(i for i in range(first, len(m.sectors)) if set(m.polys[i]) == cell)
            m.sectors[k].update(ftex=grate[1], id=grate[0])
    brass = dict(trim=("AJXA", "AJXAF"), only=PAIR_ANY, **(dict(tag=grate[0], stub_dry=True) if grate else {}), **tinted)
    recess(m, P(320, 96), P(320, 160), O(1, 0), floor, two, one, chain=(one, 0), **brass)
    recess(m, P(0, 96), P(0, 160), O(-1, 0), floor, one, two, chain=(two, 0), **brass)
    for xx in (0, 320):
        m.line(P(xx, 96), P(xx, 160), id=mouth or HOME_MOUTH)
    for cx, cy in ((32, 48), (32, 208), (288, 48), (288, 208)):
        m.thing(*P(cx, cy), 35)                                   # candelabra
    if turned:
        for s in m.sectors[first:]:
            s["raw"] = dict(s["raw"], rotationfloor=90.0, rotationceiling=90.0)


HOME, HOME_MOUTH = 190, 590
SECRET_HOME, SECRET_MOUTH = 193, 591    # a secret way out the player builds (way_home(frame=, mouth=))
SQUEEZE = 500       # line id of every squeeze (AjarHandler.Squeeze): see squeeze()


def way_home(m, x, y, colour, *, grille=False, only=False, floor=0, frame=HOME, mouth=HOME_MOUTH, rose=False,
              barred=False, far=None, grate=None, cover=None, width=64, height=None, stub=None, fit=False):
    """A way out the player has to build (MAP05 on). The same night room as
    way_out(), 320 by 256 with its south-west corner at x, y on floor 0, but
    its two ends are not joined yet: the far side of the door `colour` is in
    the west end (in its own colour's surround) and an empty brass frame
    (line id HOME) in the east end,
    facing each other down the room. Hang that door in that frame and the
    room opens onto itself: the door becomes the doorway of way_out(), and
    walking into either end ends the level (AjarHandler.ComeHome). It is
    still a door (since 2026-12-02; until then it stayed for good): taken
    down again, or swapped out, the way out is shut again (UnHome).

    Going through the door from wherever it hangs brings you here without
    it, so the room needs another way in, by which the door can be carried:
    the caller's job (its north and south walls are free). In a PUZZLE graph:
    the door's home and the frame HOME are in the same region, and
    `home_frame=HOME` makes hanging it there the goal.

    With `grille` (MAP08) a brass grille stands across the middle of the
    room, with a gap by the south wall that only empty hands pass (a
    squeeze). Coming through the door from wherever it hangs then brings
    you to the west half and no further with anything in hand: the frame's
    half needs a way in of its own. In a PUZZLE graph the halves are two
    regions and `home_door` names the door. `grille="shut"` (MAP26's fourth
    version until 2026-12-05): the same grille with no gap at all. Neither is
    to be called again: Vadim wants no grille in any night room ("Way-out
    should be clean", 2026-12-05).

    `grille="glass"` (MAP26 since 2026-12-05): the room clean and whole, and
    one pane of glass (AJPANE, scaled to the opening) in the mouth of the far
    side, the line that carries `mouth` at the west end. It stops the player,
    monsters and anything that walks or slides (blocking), projectiles and
    shots, not the eye: whoever comes through the door from
    wherever it hangs stands in its recess, sees the whole room, the brass
    frame at its far end, and goes no further. In a PUZZLE graph the far
    side is a region of its own with no way to the room. Built (the door in
    the brass frame), the pane ends the level when walked into, as the other
    mouth does when crossed (AjarHandler.ComeHome: a blocking mouth is an exit
    by push as well).

    With `only` (MAP08 since 2026-11-16, instead of the grille) the brass
    frame takes no door but `colour` (and its brass is inlaid with that
    colour, to be told by). Then no other door hung there makes a
    way in for it, and it comes in on foot or not at all. In a PUZZLE graph:
    `only={HOME: colour}`. `floor`: the room's floor, where it is not 0
    (MAP12's is on the top floor).

    A secret way out the player builds (MAP15 since 2026-11-19): `frame` and
    `mouth` are SECRET_HOME and SECRET_MOUTH instead, and `rose` gives it the
    look of PINK's places (ROSE, as way_longer()) and makes the carpet strip
    one secret sector. Hung there, the door turns its mouths into
    Exit_Secret, and the plain way out is not touched (ComeHome).

    With `barred` (MAP17) it is the other way round: the brass frame takes any
    door but `colour` (recess only=4); its brass carries that door's
    colour struck through (AJXN, since 2026-12-16). Hanging a door
    there never makes the way out by itself. What does is the caller's
    (MAP17's ring round the line, map17.zs). In a PUZZLE graph `only={frame:
    every other door}`, and the goal is the caller's.

    `far`: the line id of the door's far side here, where it is not
    far_id(colour): on a map with two times the copy then is far_id + 20
    (ajarthen.Times.far, then.zs FarAt; MAP21's night room then), and the
    frame names that copy as the one that makes it the way out.

    `grate` (MAP24): (tag, flat), the west end an OUTFALL basin (ajarwater):
    a grate of that flat 32 deep across the runner before the far side, it
    and the far side's recess with that sector tag, so that water that comes
    through the door runs out there.

    `cover` (MAP25): a dict of sector properties for the 64 of runner before the brass frame (its own sector:
    id, raw, wall ...), so that something can stand over the frame there (the leak's Doom stone, taken).

    `width`, `height`, `stub` (MAP26, whose doors are 128 wide and 128 high): the far side's and the brass frame's
    mouths that wide (about the room's middle, y + 128), their recesses that high and their stubs that deep
    (recess()); the room is the same."""
    tinted = dict(color=ROSE) if rose else {}
    far = far or far_id(colour)
    first = len(m.sectors)
    xs = [x, x + 160, x + 320] if grille and grille != "glass" else [x, x + 320]
    room(m, sorted(xs + ([x + 32] if grate else []) + ([x + 256] if cover else [])), [y, y + 96, y + 160, y + 256],
         lambda i, j: j == 1, ceil=floor + 160, light=150, wall="AJXW2", ftex="AJXG2", rug="AJXR2", ctex="AJXC2",
         floor=floor, **tinted, **(dict(strip=dict(special=1024)) if rose else {}))
    if grate:
        cell = {(x, y + 96), (x, y + 160), (x + 32, y + 160), (x + 32, y + 96)}
        k = next(i for i in range(first, len(m.sectors)) if set(m.polys[i]) == cell)
        m.sectors[k].update(ftex=grate[1], id=grate[0])
    if cover:
        cell = {(x + 256, y + 96), (x + 256, y + 160), (x + 320, y + 160), (x + 320, y + 96)}
        k = next(i for i in range(first, len(m.sectors)) if set(m.polys[i]) == cell)
        m.sectors[k].update(cover)
    if grille == "shut":
        for a, b in ((y, y + 96), (y + 96, y + 160), (y + 160, y + 256)):
            m.line((x + 160, a), (x + 160, b), mid="AJGRIL", midboth=True, blocking=True, wrapmidtex=True)
    elif grille and grille != "glass":
        m.cut((x + 160, y + 16), (x + 160, y + 64))
        for a, b in ((y, y + 16), (y + 64, y + 96), (y + 96, y + 160), (y + 160, y + 256)):
            m.line((x + 160, a), (x + 160, b), mid="AJGRIL", midboth=True, blocking=True, wrapmidtex=True)
        m.line((x + 160, y + 16), (x + 160, y + 64), id=SQUEEZE, blockmonsters=True)
    brass = ("AJXA", "AJXAF")
    # the far side keeps the surround of its colour, so that whoever gets here
    # by another way (a Stray door) can tell which door belongs in the frame
    lo, hi = y + 128 - width // 2, y + 128 + width // 2
    size = dict(height=height, stub=stub, fit=fit)
    recess(m, (x, lo), (x, hi), (-1, 0), floor, far, frame, far_colour=colour, **tinted,
           **(dict(tag=grate[0]) if grate else {}), **size)
    # ... and a frame that takes that door only says so: its brass is inlaid
    # with the door's colour; one that takes any door but that one (barred) says that: its brass carries the plate of
    # the door's colour struck through, as MAP11's archive frames' trim (AJNO) does (Vadim, 2026-12-16, MAP17)
    trim = (f"AJXA{colour}", f"AJXF{colour}") if only else (f"AJXN{colour}", f"AJXNF{colour}") if barred else brass
    recess(m, (x + 320, lo), (x + 320, hi), (1, 0), floor, frame, far,
           trim=trim, home=colour if barred else far,
           only=4 if barred else only, **tinted, **size)
    for xx in (x, x + 320):
        m.line((xx, lo), (xx, hi), id=mouth)
    if grille == "glass":
        # the pane in the far side's mouth: it stops everything but the eye (AjarHandler.ComeHome: built, it ends the
        # level when walked into, as the other mouth does when crossed)
        h = height or DOOR_H
        scale = {"midscale": (128 / width, 128 / h)} if (width, h) != (128, 128) else {}
        # (not blockeverything: GZDoom's sight checks stop at such a line. exact: the room's cells cut the mouth in
        # three, and the pane is one picture across them, not three with their edges between)
        m.line((x, lo), (x, hi), id=mouth, mid="AJPANE", midboth=True, blocking=True, blockprojectiles=True,
               blockhitscan=True, exact=True, **scale)
    for cx, cy in ((32, 48), (32, 208), (288, 48), (288, 208)):
        m.thing(x + cx, y + cy, 35)                               # candelabra


def way_round(m, x, y, colour, *, frame=HOME, n=WAY_OUT, floor=0):
    """A way out the player builds, the other way round (Vadim, 2026-11-16).
    The night room again, 320 by 256 with its south-west corner at x, y, but
    nothing in it faces anything. In its west wall two brass openings stand
    side by side and are one fixed doorway (number n): walk into either and
    you come out of the other, back into the room. In its east wall, the
    same way, the far side of the door `colour` and beside it an empty brass
    frame (line id `frame`). Hang that door in that frame and the east wall
    turns you round as well: through any of the four openings the room now
    repeats, and you stand in every second one, seen from behind. Then
    walking into any of them ends the level.

    Until then one turn alone never shows you yourself: the room seen
    through an opening is the room turned half round about the pier between
    the two, and the pier hides the spot where you would be.

    Everything else as way_home(): the door needs another way in (the north
    and south walls are free), and in a PUZZLE graph `home_frame=frame` is
    the goal."""
    lo, hi = (y + 32, y + 96), (y + 160, y + 224)
    room(m, [x, x + 320], [y, lo[0], lo[1], hi[0], hi[1], y + 256], lambda i, j: j in (1, 3),
         floor=floor, ceil=floor + 160, light=150, wall="AJXW2", ftex="AJXG2", rug="AJXR2", ctex="AJXC2")
    brass = ("AJXA", "AJXAF")
    doorway(m, n, (x, lo[0]), (x, lo[1]), (-1, 0), floor, (x, hi[0]), (x, hi[1]), (-1, 0), floor, trim=brass)
    recess(m, (x + 320, lo[0]), (x + 320, lo[1]), (1, 0), floor, far_id(colour), frame, far_colour=colour)
    recess(m, (x + 320, hi[0]), (x + 320, hi[1]), (1, 0), floor, frame, far_id(colour), trim=brass,
           home=far_id(colour))
    for xx in (x, x + 320):
        for a, b in (lo, hi):
            m.line((xx, a), (xx, b), id=HOME_MOUTH)
    for cx in (32, 288):
        m.thing(x + cx, y + 128, 35)                              # candelabra, on the piers


AMBUSH_T = 20030    # AjarAmbush: a monster that is not there yet
TRIO_TAKEN = 70     # an ambush's cause: a leaf of the Trio first taken (AjarHandler.AmbushTick)


def ambush(m, cause, kind, *spots, angle=0, after=0, near=0, skill=None, arg=0):
    """Monsters of Doom editor number `kind` that come in a flash at `spots`
    when the player takes something: `cause` is a room key's number (1..4),
    or 10 plus the colour of a door, taken for the first time; or 20 plus the
    tag of a target() or sensor, once that is set off (MAP15, 2026-11-20); or
    40 plus the tag a checker opens, once its order is filled (MAP17, map17.zs;
    49 there: its way out's ring first closed, AjarRing); TRIO_TAKEN (70), a
    leaf of the Trio first taken, any of the three (MAP13; a leaf's colour,
    BLACK, is past 10 plus any colour's).
    `near`: they hold back further until the player is within that distance
    of the spot and in sight of it: an ambush in a room the player comes back
    to, not one that walks out to meet him. Doom's oldest
    trick, and nothing the solver needs to know about. They are thinned on
    the easier difficulties as placed monsters are (udmf.Map._skills): of a
    level's ambushers, in the order given, every second one stays on 1 and
    three in four on 2. Keep the spots clear of walls and of each other;
    one whose place is taken waits until it is free. `after`: seconds they
    hold back once the thing is taken: a second wave, when the first looked
    like all of it. `skill`: the lowest difficulty they are there on,
    instead of the thinning (MAP19's cyberdemon and arch-vile, 2026-11-24);
    they still take their turns in the count, so that the thinning of the
    ambushers after them is as it would be with thinned ones in their place.
    `arg`: the cause's own argument (args[4]): MAP20's cause 66, a door first
    hung in the brass frame `arg` or in the other of its night room
    (way_pair; AjarHandler.AmbushTick)."""
    for x, y in spots:
        i = m.ambushers = getattr(m, "ambushers", -1) + 1
        m.thing(x, y, AMBUSH_T, angle=angle, args=(cause, kind, after, near) + ((arg,) if arg else ()),
                skill=skill if skill is not None else 1 if i % 2 == 0 else 3 if i % 4 == 3 else 2)


LINE_T = 20006      # AjarLine: the middle of the room a chain runs through
HOME2 = 191         # the second brass frame of a chain


HOME3 = 192         # the third frame of a longer chain (way_longer)
ROSE = 0xFFC0DC     # the tint of PINK's places


def way_through(m, x, y, a, b, *, floor=0, longer=None):
    """The way out as a chain (Vadim, 2026-11-16; MAP09 on): this is the room
    at its far end. The night room, 320 by 256 with its south-west corner at
    x, y, and nothing in it but the far sides of two doors: `a` in its west
    end, `b` in its east end, each in its own colour's surround, facing each
    other down the room. Somewhere else brass_pair() puts two brass frames.
    With both doors hung in those, either way round, the two rooms open onto
    each other without end; the player walks through into this one, and
    leaving it again, by either door, ends the level (AjarHandler.ChainTick).
    Leaving it by the way out on foot (below) ends nothing.

    Nothing else leads here, so until then it is a dead end with two door
    backs in it; and with the two doors hung in any two frames it is a way
    between them, for whatever is carried. A Stray door may open onto either
    far side, so the room needs a way out on foot: the caller's job (its
    north and south walls are free; a drop, so that it stays a way out only;
    and not within 64 of the middle of an end wall, where ChainTick takes a
    leaving for one by a door).
    In a PUZZLE graph: both doors' home, and `home_chain`."""
    room(m, [x, x + 320], [y, y + 96, y + 160, y + 256], lambda i, j: j == 1, floor=floor,
         ceil=floor + 160, light=150, wall="AJXW2", ftex="AJXG2", rug="AJXR2", ctex="AJXC2")
    recess(m, (x, y + 96), (x, y + 160), (-1, 0), floor, far_id(a), HOME, far_colour=a)
    recess(m, (x + 320, y + 96), (x + 320, y + 160), (1, 0), floor, far_id(b), HOME, far_colour=b)
    m.thing(x + 160, y + 128, LINE_T, args=(160, 128) + ((HOME3, far_id(longer)) if longer else ()))
    for cx, cy in ((32, 48), (32, 208), (288, 48), (288, 208)):
        m.thing(x + cx, y + cy, 35)                               # candelabra


def way_longer(m, x, y, c, a, b, *, floor=0, north=None, **base):
    """The third room of a longer chain, and a secret way out (Vadim,
    2026-11-17; MAP10). A room 320 by 256 with its south-west corner at x, y:
    the far side of the door `c` in its west end, an empty brass frame (line
    id HOME3) in its east end, facing each other down the room. It is the
    room `c` has always opened onto: a secret (the sector is one), with
    whatever the caller puts in it. Nothing else leads here.

    The plain way out is way_through()'s loop of two rooms. Hang `c` in one
    of the brass_pair() frames instead, one of the pair's own doors in the
    other, and the pair's second door in this room's frame: now three rooms
    open onto each other without end, this one between the other two.
    Closing that loop is a secret of its own, and leaving the line by it is
    the secret way out (AjarHandler.LoopLen). A door comes in here only
    through `c`, hung somewhere else at the time.

    The frame takes any door (Vadim, 2026-11-18; AjarFrame args[4] = 2 only
    marks it as the third frame). What makes that safe: no Stray door opens
    onto `c`'s far side (AjarHandler.StrayPool, and the solver), so whoever
    hangs a door here came through `c`, which hangs somewhere they can walk
    to, and the door can be fetched again. (With a Stray door bringing them
    here with anything in hand, the solver found levels lost.) Only `c`
    itself does not hang here: the room would open onto itself, and left by
    its way out on foot it would be shut for good.

    The room wants a way out on foot all the same, as in way_through(): the
    caller's job. In a PUZZLE graph: `c`'s home, frame HOME3, and
    home_chain's `secret`.

    `north`: a function that makes the floor north of the carpet instead, with
    what stands on it (pinkyard22.crew_left); it is given the room's look."""
    look = dict(dict(ceil=floor + 160, light=160, wall="AJXW2", ftex="AJXG2", ctex="AJXC2", color=ROSE), **base)
    for y1, y2, strip in ((y, y + 96, {}), (y + 160, y + 256, {}),
                          (y + 96, y + 160, dict(ftex="AJXR2", special=1024))):   # one secret: the carpet you arrive on
        if north and y1 == y + 160:
            north(m, floor=floor, **look)
            continue
        m.sector(rect4(x, y1, x + 320, y2), floor=floor, **dict(look, **strip))
    recess(m, (x, y + 96), (x, y + 160), (-1, 0), floor, far_id(c), HOME, far_colour=c, color=ROSE)
    recess(m, (x + 320, y + 96), (x + 320, y + 160), (1, 0), floor, HOME3, far_id(c), trim=("AJXA", "AJXAF"),
           color=ROSE, home=far_id(a), chain=(far_id(b), 0), only=2)


def brass_pair(m, w1, w2, e1, e2, floor, a, b, *, outs=((-1, 0), (1, 0))):
    """The two brass frames of a chain (see way_through), line ids HOME and
    HOME2: w1-w2 is the mouth of the one in a west wall, e1-e2 of the one in
    an east wall, facing each other across the caller's room (`outs`: the
    two walls' directions, if they are others). The doors `a` and `b` belong
    in them, either way round; they are frames like any other, and whatever
    hangs in them can be taken down again.

    One of the two may be in a lift car instead (MAP14: two recess() calls
    with `chain=`, the car's with `tag=`), across a landing from the other:
    the loop is then closed only while the car stands at that floor
    (AjarHandler.BrassLevel; `home_chain=dict(level=n)` in a PUZZLE graph)."""
    brass = ("AJXA", "AJXAF")
    recess(m, w1, w2, outs[0], floor, HOME, far_id(a), trim=brass, home=far_id(a), chain=(far_id(b), HOME2))
    recess(m, e1, e2, outs[1], floor, HOME2, far_id(a), trim=brass, home=far_id(a), chain=(far_id(b), HOME))


BUS_H = 144         # how tall the bus stands


PLAIN_ONCE = {"C": 5}                   # a livery whose plain panel AJ?US has unlike edges: its copy for a face, AJ?US5, is
                                        # not repeated (gfx_bus.gutters: no thin line at its joints)


def bus(m, x, y, *, face=1, floor=0, first=1, slots=range(6), deep=48, free=False, livery="B", block=None, **ground):
    """One face of the bus (Vadim's idea, 2026-11-16; MAP10): the flat red
    outline of a bus standing at its stop, 800 long, with room for six
    openings: one in each of `slots` (0..5, west to east), numbered from
    `first`. x, y is the west end of the face,
    which looks south (face=1) or north (-1). Returns the doors' mouths,
    [(m1, m2), ...]: the caller makes a recess() of each, going into the bus
    (0, face): a frame, a far side, an end of a doorway(). The bus is 64 deep
    behind a face, so two faces back to back want 144 between them.

    The bus is not a room and has no roof to stand on: it is a block
    BUS_H high, with the sky over it. In front of the
    face is a strip of pavement `deep` wide whose sky is BUS_H up too (that
    is what keeps the wall over each door from being drawn, and anything
    from flying over). `ground` is the strip's floor (ftex=, light=...).

    `livery` is the letter of another bus's textures (gfx_bus.LIVERIES).

    `free` (Vadim, 2026-11-17: a bus you can walk round, as in the film):
    the strip's ends are open, the caller's ground goes on past them and
    round the bus, and bus_ends() gives the bus its front and its back.
    The engine draws sky over a solid block as far up as the sky goes, so
    nothing that can be seen behind a free bus may stand taller than it:
    the walls of the place it stands in are BUS_H high (sky at BUS_H).

    `block` (MAP30, task map30-square2, 2026-12-12: Vadim, behind the bus, "Houses should be visible in full"): the
    sky's height over the place (512). The bus is then a true block, bus_body(): a sector BUS_H high under that sky,
    so that what stands behind it is seen whole over its roof. The strip's sky is at `block`, the face's pictures
    are lower textures (the body's side) instead of middle textures of one-sided lines. Without it every map builds
    as before."""
    y2 = y - face * deep
    m.sector(rect4(x, min(y, y2), x + 800, max(y, y2)), floor=floor, ceil=block or floor + BUS_H,
             **dict(dict(light=170, wall=f"AJ{livery}US", ctex="F_SKY1"), **ground))
    pic = "lower" if block else "mid"
    one = {"exact": "lower"} if block else {}   # a block's face pieces each one picture, wherever the body cuts them
    mouths, slots = [], list(slots)
    for k in range(11):                    # eleven pieces of 64 between the two ends: a door's place and a panel by turns
        a = (x + 48 + 64 * k, y)
        b = (a[0] + 64, y)
        m.cut(a, b)
        if k % 2 == 0 and k // 2 in slots:
            m.line(a, b, upper=f"AJ{livery}N{first + slots.index(k // 2)}")
        else:                              # no two panels alike side by side (gfx_bus: AJ?US, AJ?US1..4)
            v = (k * 3 + (2 if face < 0 else 0) + first) % 5
            v = v or PLAIN_ONCE.get(livery, 0)
            m.line(a, b, **{pic: f"AJ{livery}US{v or ''}"}, **one)
    for k in slots:
        mouths.append(((x + 48 + 128 * k, y), (x + 112 + 128 * k, y)))
    # an end's texture has the bus's corner on its left (Z) or its right (Y), as it is looked at
    ends = [((x, y), (x + 48, y), "Z" if face > 0 else "Y"), ((x + 752, y), (x + 800, y), "Y" if face > 0 else "Z")]
    for a, b, end in ends:
        m.line(a, b, **{pic: f"AJ{livery}US{end}"}, **one)
    if not free:
        for a, b in (((x, y), (x, y2)), ((x + 800, y), (x + 800, y2))):
            m.line(a, b, mid=f"AJ{livery}USZ")
    return mouths


def bus_ends(m, x, y, livery="B", block=False):
    """The front (west) and the back (east) of a free-standing bus whose two
    faces are bus(x, y, face=1) and bus(x, y + BUS_H, face=-1): 144 wide.
    `block`: a block bus (bus(block=)): the pictures are the body's lower textures, each end one picture laid on its
    pieces (exact="lower": bus_body()'s rows cut the end's line where the rooms inside the bus have their edges, and
    each piece started the picture again: Vadim, 2026-12-13, MAP30, "Bus image displaced"; MAP29's free bus has the
    same mend for its middle texture, map_secondfix's exact=True)."""
    for xx, tex in ((x, f"AJ{livery}USF"), (x + 800, f"AJ{livery}USR")):
        m.cut((xx, y), (xx, y + 144))
        m.line((xx, y), (xx, y + 144), **({"lower": tex, "exact": "lower"} if block else {"mid": tex}))


def parked_bus(m, box, livery="B", front="west", lit=None):
    """The four faces of a bus that is only a bus (the depot's: MAP10, MAP22, MAP28). `box` (x1, y1, x2, y2; the map's
    own coordinates), 128 wide from south to north and a number of 64s long, is already a rectangle of the yard's
    fitted() with its floor BUS_H over the yard's. Its front (AJ?USP) stands on the `front` end ("west" or "east"), its
    back (AJ?USQ) on the other, the side's panel (AJ?US) along both long sides. Each face is one picture laid over the
    whole of it (exact="lower"), however the yard's grid (the lamps' pools, the furniture) cuts its line: until task
    bus-ends (2026-12-25) the panel was only the block's side= and each piece started it again: slits, halves of windows.
    Call it when the yard is done (its porch's roof, the fire stair: pinkyard22.iron): every piece of a face is given its
    own properties, what it has already (the roof's edge over the bus, square22.roof3d's `sides`) and its part of the
    face's picture.
    `lit`: {"west", "east", "south", "north": light}, one light all over a face that the pools' steps would cross: a
    change of shade in the middle of a face reads as a corner. A face not in it has the yard's."""
    x1, y1, x2, y2 = box
    assert y2 - y1 == 128 and (x2 - x1) % 64 == 0 and front in ("west", "east"), (box, front)
    corners = {v for p in m.polys for v in p} | m.cuts
    for p, q, tex, face in (((x1, y1), (x1, y2), "P" if front == "west" else "Q", "west"),
                             ((x2, y1), (x2, y2), "P" if front == "east" else "Q", "east"),
                             ((x1, y1), (x2, y1), "", "south"), ((x1, y2), (x2, y2), "", "north")):
        assert p in corners and q in corners, f"no block for a parked bus at {box}"
        on = sorted(v for v in corners if _on((p, q), v, v))
        for a, b in zip(on, on[1:]):
            key = frozenset((a, b))
            has = m.lineprops.get(key) or next((v for k, v in m.lineprops.items() if len(k) == 2 and _on(k, a, b)), {})
            assert not {"lower", "exact", "special"} & set(has), (box, a, b, has)
            m.lineprops[key] = dict(has, lower=f"AJ{livery}US{tex}", exact="lower", whole=(p, q),
                                    **({"lit": lit[face]} if face in (lit or {}) else {}))


BUS_ROOF = "AJTRIMF"                    # a block bus's roof (never seen from the ground)
BUS_STUB = 80                           # a block bus's stubs reach this far from their portal line (bus_body)


def _edges(poly):
    return {frozenset((a, b)) for a, b in zip(poly, poly[1:] + poly[:1])}


def bus_body(m, x, y, *, sky, tag, control, floor=0, livery="B", stub_sky=True):
    """The body of a block bus (bus(block=sky), task map30-square2, 2026-12-12) whose two faces are bus(x, y, face=1)
    and bus(x, y + BUS_H, face=-1), made after every room inside its footprint (x..x + 800, y..y + BUS_H): the door's
    openings, squeezes, vestibules and the recesses and stubs of the frames, far sides and doorways in it. Laid so that
    nothing over the bus is drawn but the sky at `sky` and what stands behind it:
    - the body: the footprint but those rooms, sectors with their floor at BUS_H (its faces' pictures their lower
      textures, bus() and bus_ends()) and the sky at `sky` over them;
    - each room (but a stub) keeps its floor and gets the sky at `sky`; its head, from its ceiling up to BUS_H, is a
      solid 3D floor (Sector_Set3dFloor(tag, 1, 1 + 16, 255): no light effects, so each room keeps its own light; its
      sides the upper texture of the line they stand on: the plate over a door is the mouth line's upper, as it was),
      its bottom the room's ceiling flat; one control sector (64 square, off the map, from `control` on 96 apart) for
      each kind of head (its bottom, flat and light), tags from `tag` on. Between a room and the body the line shows
      the room's wall as its lower (the body's floor over the room), nothing over the roof;
    - a stub (the back of a portal line: on a two-sided line GZDoom's portal fills only the opening between the back
      sector's floor and ceiling) keeps its ceiling, so that the portal stays as high as the door; with `stub_sky`
      that ceiling is the sky (two sky ceilings side by side draw no upper wall); and it goes on into the body to
      BUS_STUB from its portal line (below: a big one is let through only so), short of any other room in its way.
    Returns the next free tag."""
    from udmf import _clockwise
    box = (x, y, x + 800, y + BUS_H)

    def bb(poly):
        xs, ys = [v[0] for v in poly], [v[1] for v in poly]
        return min(xs), min(ys), max(xs), max(ys)
    rooms = [i for i, p in enumerate(m.polys) if box[0] <= bb(p)[0] and bb(p)[2] <= box[2] and box[1] <= bb(p)[1]
             and bb(p)[3] <= box[3]]
    edges = {i: _edges(m.polys[i]) for i in rooms}
    stubs = set()
    for key, v in m.lineprops.items():
        if v.get("special") == 156:
            two = [i for i in rooms if key in edges[i]]
            if len(two) == 2:
                stubs.add(max(two))         # recess() makes the recess, then the stub
    # the stubs as deep as the bus lets them be (task square-now's join, 2026-12-13): with the bus a block the walls of a
    # stub are two-sided, the body's floor at BUS_H behind them, and GZDoom checks a thing crossing a line portal at the
    # far end, translated, against the two-sided lines its box touches there (p_map.cpp PIT_CheckPortal; one-sided lines
    # are not looked at, so an outline bus's stubs never held anyone): at STUB's 48 a box of radius 29 or more is held
    # (MAP29's door 4: a demon or a cacodemon). Each stub goes on into the body to BUS_STUB from its portal line, short of
    # any other room in its way; two stubs facing each other across the bus share the room between their portal lines
    for i in sorted(stubs):
        port = next(key for key in m.lineprops if key in edges[i] and m.lineprops[key].get("special") == 156)
        (px, py), (qx, qy) = sorted(port)
        x1, y1, x2, y2 = bb(m.polys[i])
        if py == qy:                                # a horizontal portal line: the stub goes north or south
            axis, lo, hi, at = 1, x1, x2, py
            d = 1 if y2 > py else -1
        else:
            axis, lo, hi, at = 0, y1, y2, px
            d = 1 if x2 > px else -1
        limit = (box[3] if d > 0 else box[1]) if axis else (box[2] if d > 0 else box[0])
        limit -= d * 8                              # (a strip of the body stays between a stub and the far face)
        for j in rooms:
            if j == i:
                continue
            r = bb(m.polys[j])
            a1, a2, c1, c2 = (r[0], r[2], r[1], r[3]) if axis else (r[1], r[3], r[0], r[2])
            if a2 <= lo or a1 >= hi:
                continue                            # not across the stub's width
            near = c1 if d > 0 else c2
            if (near - at) * d <= 0:
                continue                            # behind the portal line: the recess, the door room
            if j in stubs:                          # another stub facing this one: the half way between the lines
                other = next(key for key in m.lineprops if key in edges[j] and m.lineprops[key].get("special") == 156)
                o = sorted(other)[0][axis]
                if (o - at) * d > 0:
                    near = (at + o) // 2 if (at + o) % 2 == 0 else (at + o) / 2
            limit = min(limit, near) if d > 0 else max(limit, near)
        far = at + d * BUS_STUB
        far = min(far, limit) if d > 0 else max(far, limit)
        old = (y2 if d > 0 else y1) if axis else (x2 if d > 0 else x1)
        if (far - old) * d <= 0:
            continue
        if axis:
            nb = (x1, min(at, far), x2, max(at, far))
        else:
            nb = (min(at, far), y1, max(at, far), y2)
        m.polys[i] = _clockwise([tuple(v) for v in rect4(*nb)])
        edges[i] = _edges(m.polys[i])
    heads = {}
    for i in rooms:
        s = m.sectors[i]
        if i in stubs:
            if stub_sky:
                s["ctex"] = "F_SKY1"
            s["d_bus_stub"] = 1
            continue
        k = (s["ceil"], s["ctex"], s["light"], s["wall"]) + ((i,) if s.get("d_ownhead") else ())   # (look_busdoor.dress)
        if k not in heads:
            heads[k] = tag + len(heads)
        ids = str(s["raw"].get("moreids", "")).split()
        s["raw"] = dict(s["raw"], moreids=" ".join(ids + [str(heads[k])]))
        s.update(ceil=sky, ctex="F_SKY1", d_bus="room")
    # the body: the footprint's grid cells outside every room, joined along each row
    xs = sorted({box[0], box[2]} | {c for i in rooms for c in (bb(m.polys[i])[0], bb(m.polys[i])[2])})
    ys = sorted({box[1], box[3]} | {c for i in rooms for c in (bb(m.polys[i])[1], bb(m.polys[i])[3])})
    taken = [bb(m.polys[i]) for i in rooms]
    body = dict(floor=floor + BUS_H, ceil=sky, ctex="F_SKY1", ftex=BUS_ROOF, wall=f"AJ{livery}US", light=170,
                d_bus="body")
    for y1, y2 in zip(ys, ys[1:]):
        run = None
        for x1, x2 in list(zip(xs, xs[1:])) + [(None, None)]:
            free = x1 is not None and not any(r[0] <= x1 and x2 <= r[2] and r[1] <= y1 and y2 <= r[3] for r in taken)
            if free:
                run = (run[0], x2) if run else (x1, x2)
            elif run:
                m.sector(rect4(run[0], y1, run[1], y2), **body)
                run = None
    # a room's walls on the body: the room's own wall, as its lower (the body's floor over it)
    for i in rooms:
        if i in stubs:
            continue
        x1, y1, x2, y2 = bb(m.polys[i])
        for a, b in (((x1, y1), (x2, y1)), ((x2, y1), (x2, y2)), ((x1, y2), (x2, y2)), ((x1, y1), (x1, y2))):
            if a[1] == b[1] and a[1] in (box[1], box[3]):
                continue                    # the bus's face: the mouth
            if frozenset((a, b)) in m.lineprops and "special" in m.lineprops[frozenset((a, b))]:
                continue
            m.cut(a, b)
            m.line(a, b, lower=m.sectors[i]["wall"], upper=m.sectors[i]["wall"])
            own = m.lineprops[frozenset((a, b))]
            if own.get("mid") == PLATE_JAMB:                    # a frame's jamb with the plate (recess(plate="jamb")):
                own.update(lower=own.pop("mid"), lowery=BUS_H - DOOR_H)     # laid from the lintel, as in a wall
    for k, ((bottom, flat, light, wall, *_), t) in enumerate(sorted(heads.items(), key=lambda kv: kv[1])):
        cx, cy = control[0], control[1] + 96 * k
        m.sector(rect4(cx, cy, cx + 64, cy + 64), floor=bottom, ceil=floor + BUS_H, light=light, wall=wall,
                 ftex=flat, ctex=BUS_ROOF)
        m.line((cx, cy), (cx, cy + 64), special=160, args=(t, 1, 1 + 16, 255))
    return tag + len(heads)


DEPOT_BAY = 128         # the depot's range: a bay from the middle of one pier to the middle of the next


def depot_front(m, a, b, *, t="", phase=0, part="upper"):
    """The bus depot's range (tools/gfx_depot.py; task map30-depot, 2026-12-13) on the line a-b (axis-aligned, either
    way round): as its upper texture, a house's front from its foot up to the sky's edge, top-pegged (the pictures are
    368 high: from 144 to 512); `part` "mid", the middle texture of a one-sided wall from 144 to the sky (task
    depot-fence: the garage's wings' ends over the fence's last 120 at each end of the lane, square22.band). `t` the
    time's letter of the pictures ("0" by day, "" forty years on). The piers stand at every DEPOT_BAY of the wall's
    coordinate from `phase`; the line is cut there and each piece shows its part of its bay (whole=: a piece cut again
    by anything else keeps its place), the bay k (its first pier at phase + 128 k) the variant "ABC"[k % 3]. (Until
    task depot-fence also the name BUS DEPOT over three bays, `sign`, and depot_piece() for the porch's bay: the range
    stood over the whole lane.)"""
    horiz = a[1] == b[1]
    assert horiz or a[0] == b[0], (a, b)
    lo, hi = sorted((a[0], b[0]) if horiz else (a[1], b[1]))
    at = (lambda u: (u, a[1])) if horiz else (lambda u: (a[0], u))
    cuts = sorted({lo, hi} | set(range(lo - (lo - phase) % DEPOT_BAY + DEPOT_BAY, hi, DEPOT_BAY)))
    for u, v in zip(cuts, cuts[1:]):
        m.cut(at(u), at(v))
        k = (u - phase) // DEPOT_BAY
        name, whole = f"AJBD{'ABC'[k % 3]}{t}", (at(phase + DEPOT_BAY * k), at(phase + DEPOT_BAY * (k + 1)))
        if part == "mid":
            m.line(at(u), at(v), mid=name, whole=whole)
        else:
            m.line(at(u), at(v), upper=name, dontpegtop=True, whole=whole)


def rect4(x1, y1, x2, y2):
    return [(x1, y1), (x1, y2), (x2, y2), (x2, y1)]


def route_board(m, a, lamps, *, step=(0, 16)):
    """The route board of a bus stop (MAP10): a row of lamps on a wall, one
    for each door of the bus, starting at `a` and going on by `step` (16
    along the wall) for each. A lamp is (number, what): what is a frame's
    line id (the lamp shows the colour of the door that hangs there), a
    colour whose far side is that door of the bus (lit while that door
    hangs somewhere), or None for a line that always runs. The wall must be
    128 high there (a porch). AjarHandler.BoardTick lights them. A lamp
    is one picture (exact): where a room's corner cuts its 16 of wall, each
    piece shows its part (MAP22's lamp 6 was its left half twice)."""
    for i, (n, what) in enumerate(lamps):
        p = (a[0] + step[0] * i, a[1] + step[1] * i)
        q = (p[0] + step[0], p[1] + step[1])
        m.cut(p, q)
        if what is None:
            m.line(p, q, mid=f"AJR{n}7", exact=True)
        else:
            m.line(p, q, mid=f"AJR{n}0", id=600 + what if what >= 100 else 800 + what, exact=True)


STRAY_ID = 270      # line ids 270..289: the places Stray doors may open onto


def stray_place(m, k, m1, m2, out, floor, *, color=None, target=101, stub=None):
    """Place number k (0..19) of the level's pool for Stray doors: a recess
    like a far side, with mouth m1-m2, showing a shut Stray door until one
    opens onto it. Which place a Stray door opens onto is drawn from the
    pool when it is hung; it stays open for a few seconds and is then gone.
    The far side of every coloured door that hangs nowhere at that moment
    is in the pool too, by itself: a stray place is for somewhere no
    coloured door leads (a secret, a nasty spot).
    Rules (PLAN.md, "Stray door"): every place needs a way out on foot, and
    a secret one also an ordinary way in. In a PUZZLE graph: `pool`.
    `target` is any frame's line id in the level (see recess). `stub`: the
    stub behind it that deep, not STUB (as recess; MAP29's call office, whose
    recess ends 20 short of the yard's balcony: its stub is 18)."""
    recess(m, m1, m2, out, floor, STRAY_ID + k, target, far_colour=STRAY, color=color, stub=stub)


def stray(m, x, y, *, angle=0):
    """A Stray door leaning at x, y. A level can have several."""
    m.thing(x, y, DOOR_T, angle=angle, args=(far_id(STRAY), STRAY, 0))


PLAIN = {}          # a room door's face -> the same door with no lock plates (roomdoor fills it; excerpt reads it)


def roomdoor(m, a, b, out, floor, *, thick=16, keys="", line_id=0, look="", skin="", free_inside=False):
    """An ordinary door, as in any Doom level: opened with USE, shuts by
    itself, and monsters can open it too. It fills the wall between two
    rooms that are `thick` apart; a-b is its 64-wide mouth on one side and
    `out` points to the other. It is plain wood and nobody can carry it.
    The door is at the back of both its lines whichever order it and the two
    rooms are declared in (back=: a line is used from its front only. Until
    2026-11-28 the rooms had to come first, and MAP23's and MAP24's brass
    doors, declared before their passages, did not open from inside).
    The rooms should be no more than 256 high where it stands (see gfx.py).

    With `keys` ("1", "23"...) it is locked and needs every one of those
    room keys (see key()); its lock plates show their numbers, and monsters
    cannot open it. In a PUZZLE graph that is a walk link with keys.
    `line_id` names the mouth line a-b, for tests. `look` picks one of
    MAP02's candidate doors (gfx_hotel.py); `skin` is the name of another
    door texture, to which the keys of a locked door are added.
    `free_inside`: a locked door needs no key from the side `out` points to
    (MAP09's east wing, which can be come into another way: nobody is locked
    in). In a PUZZLE graph the walk link out of there has no key."""
    c = (a[0] + out[0] * thick, a[1] + out[1] * thick)
    d = (b[0] + out[0] * thick, b[1] + out[1] * thick)
    plain = skin or (f"AJ2D{look}" if look else "AJHDOR")
    face = (skin + keys if skin else f"AJ2K{look}{keys}" if look else f"AJHK{keys}") if keys else plain
    PLAIN[face] = plain
    leaf = m.sector([a, b, d, c], floor=floor, ceil=floor, light=160, wall=face, ftex="AJTRIMF", ctex="AJTRIMF")
    for p, q in ((a, b), (c, d)):
        if keys and not (free_inside and p == c):
            m.line(p, q, special=13, args=(0, 24, 150, LOCK[keys]), playeruse=True, repeatspecial=True,
                   exact=True, back=leaf)
        else:
            m.line(p, q, special=12, args=(0, 24, 150), playeruse=True, monsteruse=True,
                   repeatspecial=True, exact=True, back=leaf)  # one leaf, even where the room's floor cuts its line
    if line_id:
        m.line(a, b, id=line_id)
    for p, q in ((a, c), (b, d)):
        m.line(p, q, mid="AJTRIM", dontpegbottom=True)


def key(m, number, x, y):
    """A numbered room key lying at x, y."""
    m.thing(x, y, KEY_T[str(number)])


def room(m, xs, ys, runner, *, ceil, light, rug="AJRUG", lite="AJLITE", lift=16, strip=None, **base):
    """A flat rectangular room cut into a grid by the lists xs and ys. Cells
    for which runner(i, j) is true (column i, row j) are a strip of carpet
    under a raised row of ceiling lights; use it to lead from door to door.
    `rug` is the carpet's flat; `strip`, more sector properties for the
    carpet's cells only (a secret: special=1024)."""
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            cell = [(xs[i], ys[j]), (xs[i], ys[j + 1]), (xs[i + 1], ys[j + 1]), (xs[i + 1], ys[j])]
            if runner(i, j):
                m.sector(cell, ceil=ceil + lift, lift=lift, light=min(255, light + 30),
                         **dict(base, ftex=rug, ctex=lite, **(strip or {})))
            else:
                m.sector(cell, ceil=ceil, light=light, **base)


def picture(m, a, b, colour, height, tex=None):
    """Hangs a framed picture of a door on the 64-long wall piece a-b.
    `height` is the wall's height there (336 or 176: see gfx.py); `tex` is
    the picture on another wall than the plain one."""
    m.cut(a, b)
    m.line(a, b, mid=tex or f"AJP{'A' if height == 336 else 'B'}{colour}", exact=True)


RUNNER = dict(runner=True)      # for fitted(): carpet under a raised row of lights


def fitted(m, box, features, rug="AJRUG", lite="AJLITE", lift=16, **base):
    """A flat rectangular room (x1, y1, x2, y2) with furniture. `features` is
    a list of ((x1, y1, x2, y2), changes): each rectangle inside the room gets
    those sector properties instead of the room's (later ones win), or, for
    RUNNER, the carpet and lights of room(). The room is cut into a grid
    along every rectangle's edges, so a wall piece that needs its own texture
    must not have such an edge crossing it. `rug` is the carpet's flat, `lite`
    the ceiling over it and `lift` how far that ceiling is raised."""
    xs = sorted({box[0], box[2]} | {v for r, _ in features for v in (r[0], r[2])})
    ys = sorted({box[1], box[3]} | {v for r, _ in features for v in (r[1], r[3])})
    for x1, x2 in zip(xs, xs[1:]):
        for y1, y2 in zip(ys, ys[1:]):
            props = dict(base)
            for (a, b, c, d), change in features:
                if a <= x1 and x2 <= c and b <= y1 and y2 <= d:
                    if change.get("runner"):
                        props.update(ceil=base["ceil"] + lift, light=min(255, base["light"] + 30),
                                     ftex=rug, ctex=lite, lift=lift)
                    else:
                        props.update(change)
            m.sector([(x1, y1), (x1, y2), (x2, y2), (x2, y1)], **props)


def window(m, a, b, out, floor, *, sill=40, top=96, wall="AJWALL", color=None):
    """A window in the wall piece a-b (64 long), looking `out` at the sky:
    glazing bars nobody can pass, a sill, and beyond it a horizon line."""
    def off(p, d):
        return (p[0] + out[0] * d, p[1] + out[1] * d)
    m.sector([a, b, off(b, 8), off(a, 8)], floor=floor + sill, ceil=floor + top, light=255,
             wall=wall, ftex="AJTRIMF", ctex="AJTRIMF", color=color)
    m.sector([off(a, 8), off(b, 8), off(b, 12), off(a, 12)], floor=floor + sill, ceil=floor + top,
             light=255, wall=wall, ftex="F_SKY1", ctex="F_SKY1")
    m.line(off(a, 12), off(b, 12), special=9)                     # Line_Horizon
    m.line(a, b, mid="AJWIN", midboth=True, blocking=True)


def cut_behind(m, i, mouth, out):
    """Sector `i` (a window, a yard) cut in two 1 behind the portal line of the door beside it: `mouth` a point of the
    mouth of that door's recess() and `out` its way, axis-parallel. Both halves are the same in everything; the line
    between them shows nothing and stops nothing. Call it right after the sector is made. Returns the number of the
    half behind (the half before the line keeps `i`).

    Why: the GLES renderer (Vadim's) has no clip plane at a door's far side, it only leaves out what has no corner on
    the seen side of the portal line. A window in the door's own wall, one sector from before that line to behind it,
    was so drawn whole, its sill a slab across the room seen through the door (PLAN.md, "The GLES doors viewed")."""
    from udmf import _clockwise
    at = mouth[0] * out[0] + mouth[1] * out[1] + DEPTH + 1
    a = (at * out[0], at * out[1])
    b = (a[0] - out[1], a[1] + out[0])
    poly, s = m.polys[i], m.sectors[i]
    halves = [[tuple(int(c) if c == int(c) else float(c) for c in p) for p in h] for h in _halves(poly, a, b)]
    assert len(halves) == 2, f"sector {i} does not cross the line {at} {out}"
    behind, before = sorted(halves, key=lambda h: -max(p[0] * out[0] + p[1] * out[1] for p in h))
    new = [p for p in behind if p in before]
    assert len(new) == 2, new
    if s["wall"] not in m.align:             # a wall laid from its own start: its second piece goes on where the first ends
        for p, q in zip(poly, poly[1:] + poly[:1]):
            if any(v not in (p, q) and _on((p, q), v, v) for v in new):
                assert frozenset((p, q)) not in m.lineprops, (p, q)
                m.line(p, q, exact=True)
    m.polys[i] = _clockwise(before)
    notes = {k: v for k, v in s.items() if k.startswith("d_")}
    j = m.sector(behind, **{k: s[k] for k in ("floor", "ceil", "light", "wall", "ftex", "ctex", "color", "side", "id",
                                              "special", "lift")}, raw=dict(s["raw"]), **notes)
    m.line(*new, upper="-", lower="-")
    return j


def opening(m, a, b, out, floor, *, thick=16, color=None):
    """A plain open way through a wall `thick` deep, a-b its 64-wide mouth."""
    c = (a[0] + out[0] * thick, a[1] + out[1] * thick)
    d = (b[0] + out[0] * thick, b[1] + out[1] * thick)
    m.sector([a, b, d, c], floor=floor, ceil=floor + DOOR_H, light=170, wall="AJTRIM",
             ftex="AJTRIMF", ctex="AJTRIMF", color=color)


def oneside(m, a, b, out, floor, line_id, target, *, thick=16, mouth_id=0, blind=False, color=None,
            wall="AJTRIM", flat="AJTRIMF", height=DOOR_H):
    """A one-sided doorway (PLAN.md, "The one-sided doorway lab"): an opening
    through a wall `thick` deep that is ordinary from one side and leads
    elsewhere from the other. a-b is its mouth on the plain side, `out` the
    way from there through the wall. Walking `out` through it is a plain
    walk into the room beyond; from that room the doorway shows, and leads
    to, the portal line `target` (a gate elsewhere, whose own portal names
    line_id back: what comes out of it comes out of this doorway into the
    room beyond, as if it had come through from the plain side).

    Underneath: the far edge of the opening (the odd face) is a two-sided
    line with Line_SetPortal (type 1, aligned to the floor), its front side
    to the room beyond and the opening's sector behind it, and a line portal
    acts for its front side only. Things cross from the back without it.
    `mouth_id`: an id for the plain mouth a-b (front side to the plain room),
    so that a portal elsewhere can name it and put what comes through into
    the plain room as if it had walked out through the doorway backwards
    (the longer way back). `blind`: the odd face blocks monsters' sight
    (blocksight), both ways; the player still sees through the plain face.
    Returns the opening's sector."""
    c = (a[0] + out[0] * thick, a[1] + out[1] * thick)
    d = (b[0] + out[0] * thick, b[1] + out[1] * thick)
    s = m.sector([a, b, d, c], floor=floor, ceil=floor + height, light=170, wall=wall,
                 ftex=flat, ctex=flat, color=color)
    m.line(c, d, id=line_id, special=156, args=(target, 0, 1, 1), back=s, **({"blocksight": True} if blind else {}))
    if mouth_id:
        m.line(a, b, id=mouth_id, back=s)
    return s


BELT_W, CURB_W, CURB_H = 64, 16, 16     # a belt is a door wide; its curbs
BELT_SPEED = 8      # Scroll_Floor's speed in units a tic (what rides it goes a little slower: PLAN.md, "The belt lab")
BELT_TAG = 900      # 900 + n: the sectors of one belt (one direction), see belt()


def belt(m, a, b, tag, *, floor=0, speed=BELT_SPEED, scroll=True, curbs=(True, True), light=200, color=None):
    """A straight run of conveyor belt (a scrolling floor that carries what
    stands on it) from a to b, the middles of its two ends; a-b runs along x
    or y and the belt carries from a towards b. It is BELT_W wide, with a
    curb CURB_W wide and CURB_H high on either side (`curbs`: left, right,
    looking from a to b) that a carried crate cannot climb and the player
    steps over. Every sector with `tag` carries the same way: give the
    recesses at its ends the tag too (recess(tag=)), so that the belt runs
    right up to a portal line and starts right at one. `scroll`: this call
    puts the Scroll_Floor line for the tag (one per tag, or it carries twice
    as fast); further runs in the same direction pass scroll=False."""
    d = ((b[0] > a[0]) - (b[0] < a[0]), (b[1] > a[1]) - (b[1] < a[1]))
    assert abs(d[0]) + abs(d[1]) == 1, "a belt runs along x or y"
    n = (-d[1], d[0])                                          # to the left
    def at(p, s):
        return (p[0] + n[0] * s, p[1] + n[1] * s)
    h = BELT_W // 2
    m.sector([at(a, h), at(b, h), at(b, -h), at(a, -h)], floor=floor, ftex="FLAT20", light=light, color=color, id=tag)
    for side, s in ((0, 1), (1, -1)):
        if curbs[side]:
            m.sector([at(a, s * h), at(b, s * h), at(b, s * (h + CURB_W)), at(a, s * (h + CURB_W))],
                     floor=floor + CURB_H, ftex="STEP1", side="METAL", light=light, color=color)
    if scroll:
        # Scroll_Floor(tag, no control sector, the texture and what stands on it, x, y): speeds are 128 + 32 a unit
        p, q = at(a, h), at((a[0] + d[0] * 8, a[1] + d[1] * 8), h)
        m.cut(p, q)
        m.line(p, q, special=223, args=(tag, 0, 2, 128 + 32 * speed * d[0], 128 + 32 * speed * d[1]), exact=True)


def bolted(m, a, b, out, floor, tag, *, thick=16, line_id=0, face=None):
    """A steel door bolted on its far side: a-b is its mouth on the side it
    cannot be opened from (one of BOLT_WIDTHS wide, its leaf drawn so; `face`:
    another picture as wide as the mouth), `out` points to the side with the bolt. It opens
    for good when something crosses a line given to unbolt(tag), or with
    USE from the bolt side. In a PUZZLE graph: a walk link each way that
    needs a key (a letter) lying on the bolt side and listed in `auto`.
    Every way of arriving on the bolt side has to cross an unbolt() line."""
    c = (a[0] + out[0] * thick, a[1] + out[1] * thick)
    d = (b[0] + out[0] * thick, b[1] + out[1] * thick)
    m.sector([a, b, d, c], floor=floor, ceil=floor, light=160, wall=face or bolt_face(mouth(a, b)),
             ftex="AJTRIMF", ctex="AJTRIMF", id=tag)
    m.line(c, d, special=11, args=(tag, 32), playeruse=True, id=line_id, exact=True)
    m.line(a, b, exact=True)                  # one leaf, even where the room's floor cuts its line
    for p, q in ((a, c), (b, d)):
        m.line(p, q, mid="AJTRIM", dontpegbottom=True)


def unbolt(m, a, b, tag, special=11):
    """Crossing the two-sided line a-b draws the bolt of door `tag`."""
    m.line(a, b, special=special, args=(tag, 32), playercross=True)


SHUTTER = 600       # sector tag of a level's timed shutter (AjarHandler.ShutterTick)
GRILLE = 603        # ... and of a second one in the same level (MAP08's grille; 601 and 602 are MAP34's and PDOX's gates)


def squeeze(m, a, b, out, floor, *, thick=16, unbolt=None):
    """A hole through a wall, too small for a door: a-b is its mouth (48
    wide), `out` points to the other side. The player passes with empty
    hands only, and monsters not at all. In a PUZZLE graph: a walk link
    (from, to, "", "squeeze") each way, or one way if the far side is a drop.
    `unbolt` is the tag of a bolted door that coming out of it draws."""
    c = (a[0] + out[0] * thick, a[1] + out[1] * thick)
    d = (b[0] + out[0] * thick, b[1] + out[1] * thick)
    m.sector([a, b, d, c], floor=floor, ceil=floor + 64, light=110, wall="AJTRIM",
             ftex="AJTRIMF", ctex="AJTRIMF")
    m.line(a, b, id=SQUEEZE, blockmonsters=True)
    if unbolt:
        m.line(c, d, special=11, args=(unbolt, 32), playercross=True)


def stairs(m, a, b, out, floor, rise, *, steps=8, depth=32, ceil=None, **k):
    """A flight of steps from the edge a-b at `floor`, going `out` and up by
    `rise` in all (negative: down)."""
    for i in range(steps):
        p1 = (a[0] + out[0] * depth * i, a[1] + out[1] * depth * i)
        p2 = (b[0] + out[0] * depth * i, b[1] + out[1] * depth * i)
        p3 = (b[0] + out[0] * depth * (i + 1), b[1] + out[1] * depth * (i + 1))
        p4 = (a[0] + out[0] * depth * (i + 1), a[1] + out[1] * depth * (i + 1))
        m.sector([p1, p2, p3, p4], floor=floor + rise * (i + 1) // steps,
                 ceil=ceil if ceil is not None else floor + 128, **k)


def shutter(m, a, b, out, floor, *, thick=16, line_id=0, tag=SHUTTER):
    """A rolling shutter that a lever() somewhere else sends up, and that
    comes down again by itself a few seconds later (Vadim's idea,
    2026-11-15): a-b is its mouth on the side the lever serves, `out`
    points to the other. From that other side it can be pushed up with USE,
    but only for a moment: enough to walk out, not to fetch anything.
    Declare the rooms on both sides first. Its sector tag is `tag`: SHUTTER
    (600), a level's shutter, or GRILLE (603), a second one in the same level
    (MAP08's grille in the fitting shop); AjarHandler.ShutterTick knows the
    two apart. The time left is on the HUD while it is up. Keep monsters
    from standing under it: a shutter that meets something goes up again.
    In a PUZZLE graph: `dash`, and a walk link from the far side back."""
    c = (a[0] + out[0] * thick, a[1] + out[1] * thick)
    d = (b[0] + out[0] * thick, b[1] + out[1] * thick)
    m.sector([a, b, d, c], floor=floor, ceil=floor, light=160, wall="AJSHUT",
             ftex="AJTRIMF", ctex="AJTRIMF", id=tag)
    m.line(c, d, special=12, args=(tag, 64, 35), playeruse=True, repeatspecial=True)
    if line_id:
        m.line(a, b, id=line_id)
    for p, q in ((a, c), (b, d)):
        m.line(p, q, mid="AJTRIM", dontpegbottom=True)


# PINK's store (PLAN.md, "PINK's store THEN, a rough version to play"): the room PINK opens onto in MAP03 to MAP06 is
# the Institute's issue store no. 6, off MAP25's trials room; there THEN it is walked into through an opening in its west
# wall (map_opendoor_theatre.py, issue_store), here NOW that opening is shut by its roll shutter.
STORE_SIZE = (448, 384, 160)        # the store: its width, depth, height; its south-west corner is its (0, 0)
STORE_WAY = (32, 128)               # the opening in the west wall, y from its corner (PINK's far side is at 160..224)
STORE_WAY_H = 112                   # ... how high
STORE_BACK = 8                      # ... how far back from the store's face its shutter hangs
STORE_SIX, STORE_STEEL = "AJSTOR6", "AJSTORS"    # the wall over it with the stencilled number; the shutter NOW (gfx_theatre25)
# Its furniture (PLAN.md, "PINK's store fitted out"), the same pieces at the same places THEN and NOW, in its own coordinates;
# its pictures and models: gfx_storefit.py. Bodies: (box, height, its top's flat, {side: picture}), NOW's names with an N.
STORE_BODIES = [
    ((400, 96, 448, 288), 32, "AJSFBT", dict(w="AJSFBF", n="AJSFBE", s="AJSFBE")),                 # the issue bench
    ((400, 336, 448, 384), 24, "AJSFLA", dict(s="AJSFCA")), ((352, 336, 400, 384), 24, "AJSFLB", dict(s="AJSFCA", w="AJSFCA")),
    ((400, 0, 448, 48), 24, "AJSFLB", dict(n="AJSFCB")), ((352, 0, 400, 48), 24, "AJSFLA", dict(n="AJSFCB", w="AJSFCB"))]
STORE_LAMPS = [(128, 160, 192, 224), (256, 160, 320, 224)]          # its ceiling's fittings, NOW dead
STORE_LAMP = ("AJLITE", "AJ28BLD")
STORE_PART_T, STORE_SOLID_T = 20922, 20302                          # AjarStorePart (theatre25.zs), AjarEve27Solid's unseen block
# models: x, y, angle, the part THEN and NOW, the unseen blocks under it (x, y), their radius and height
STORE_MODELS = [
    (256, 383, 270, 0, 3, [(200 + 16 * k, 376) for k in range(8)], 8, 88),                          # the goods racks
    (256, 1, 90, 0, 3, [(200 + 16 * k, 8) for k in range(8)], 8, 88),
    (1, 272, 0, 1, 4, [(11, 250 + 22 * k) for k in range(3)], 10, 74),                              # the lockers, two by three
    (1, 336, 0, 2, 5, [(11, 314 + 22 * k) for k in range(3)], 10, 74)]


def store_fit(m, x0, y0, now, **room):
    """The store with all that stands in it, its south-west corner at (x0, y0): the room's sectors (`room`: light,
    color), the bench, the crates, the ceiling's fittings, the racks and lockers. `now`: forty years on, a counted secret
    (the one piece of floor before PINK's far side). Not its goods, nor the openings in its west wall."""
    w, d, h = STORE_SIZE
    n = "N" if now else ""
    box = lambda r: (x0 + r[0], y0 + r[1], x0 + r[2], y0 + r[3])
    lamp = {} if now else dict(lightceiling=255, lightceilingabsolute=True)
    feats = [(box(r), dict(ceil=h - 4, wall="AJTRIM", ctex=STORE_LAMP[now],
                           raw=dict(lamp, xpanningceiling=float(-(x0 + r[0]) % 64), ypanningceiling=float((y0 + r[3]) % 64))))
             for r in STORE_LAMPS]
    for r, high, top, faces in STORE_BODIES:                         # (each top's picture laid from its own corner)
        a, b, c, e = box(r)
        feats.append(((a, b, c, e), dict(floor=high, ftex=top + n, raw=dict(xpanningfloor=float(-a % (c - a)),
                                                                             ypanningfloor=float(e % (e - b))))))
    if now:
        feats.append((box((0, 160, 64, 224)), dict(special=1024)))
    shaped(m, box((0, 0, w, d)), feats, floor=0, ceil=h, wall="AJSAFE", **room)
    corner = lambda x, y: (x0 + x, y0 + y)
    (s1, s2), (p1, p2) = STORE_WAY, (160, 224)                       # (the opening, PINK's far side)
    for a, b in (((0, d), (w, d)), ((w, 0), (w, d)), ((0, 0), (w, 0)),               # (its walls run on behind what cuts them)
                 ((0, 0), (0, s1)), ((0, s2), (0, p1)), ((0, p2), (0, d))):
        m.line(corner(*a), corner(*b), mid="AJSAFE", exact=True)
    for r, _, _, faces in STORE_BODIES:
        a, b, c, e = box(r)
        for k, p, q in (("w", (a, b), (a, e)), ("n", (a, e), (c, e)), ("s", (a, b), (c, b))):
            if k in faces:
                m.line(p, q, lower=faces[k] + n, exact="lower")
    for x, y, angle, then_part, now_part, solids, radius, height in STORE_MODELS:
        m.thing(x0 + x, y0 + y, STORE_PART_T, angle=angle, args=(now_part if now else then_part,))
        for sx, sy in solids:
            m.thing(x0 + sx, y0 + sy, STORE_SOLID_T, args=(-1, 0, radius, height))


def store_shutter(m, *, color=None):
    """The store's shutter NOW, down, in its west wall (MAP03 to MAP06: the store's corner at (4000, 0)). It does
    nothing and says nothing. Call it after the map's other sectors, so that none of their numbers move."""
    x, y1, y2 = 4000, STORE_WAY[0], STORE_WAY[1]
    m.sector(rect4(x - STORE_BACK, y1, x, y2), ceil=STORE_WAY_H, light=150, color=color, wall="AJTRIM", ftex="AJTRIMF",
             ctex="AJTRIMF")
    m.line((x - STORE_BACK, y1), (x - STORE_BACK, y2), mid=STORE_STEEL, dontpegbottom=True)
    m.line((x, y1), (x, y2), upper=STORE_SIX, dontpegtop=True, exact=True)       # (store_fit's floor cuts it)


def lever(m, a, b, seconds, *, line_id=0, tex="AJLEVR", tag=SHUTTER):
    """The lever of the level's shutter() of sector tag `tag`, on the 64-long
    wall piece a-b: USE sends the shutter up for `seconds`."""
    m.cut(a, b)
    m.line(a, b, special=12, args=(tag, 64, seconds * 35), playeruse=True, repeatspecial=True,
           mid=tex, exact=True, id=line_id)


# --- rooms that are not rectangles ---------------------------------------------
def octagon(x1, y1, x2, y2, c):
    """The rectangle with its corners cut off c along each wall."""
    return [(x1 + c, y1), (x2 - c, y1), (x2, y1 + c), (x2, y2 - c), (x2 - c, y2), (x1 + c, y2), (x1, y2 - c),
            (x1, y1 + c)]


def _inside(p, shape):
    if len(shape) == 4 and not isinstance(shape[0], (tuple, list)):
        return shape[0] < p[0] < shape[2] and shape[1] < p[1] < shape[3]
    signs = [(b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
             for a, b in zip(shape, list(shape[1:]) + [shape[0]])]
    return all(s > 0 for s in signs) or all(s < 0 for s in signs)


def _halves(poly, a, b):
    """The convex polygon `poly` cut along the line through a and b."""
    from fractions import Fraction
    def s(p):
        return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
    left, right = [], []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        sp, sq = s(p), s(q)
        if sp >= 0:
            left.append(p)
        if sp <= 0:
            right.append(p)
        if sp * sq < 0:
            t = Fraction(sp, sp - sq)
            x = (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
            left.append(x)
            right.append(x)
    return [h for h in (left, right) if len(h) > 2 and any(s(p) != 0 for p in h)]


def _regions(cells):
    """`cells` [(convex polygon, props)] of one grid (two that meet share whole edges): those that are alike and touch
    joined, each piece one simple outline (corners only where it turns): [(outline, props)]. A piece that would run
    round another is halved at a grid line through what it runs round."""
    def clockwise(poly):
        return poly if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, poly[1:] + poly[:1])) < 0 else poly[::-1]

    cells = [(clockwise(poly), props) for poly, props in cells]
    key = [repr(sorted(props.items(), key=repr)) for _, props in cells]
    owner = {(a, b): i for i, (poly, _) in enumerate(cells) for a, b in zip(poly, poly[1:] + poly[:1])}
    seen, todo, out = set(), [], []
    for i in range(len(cells)):                                      # the pieces: cells alike, edge to edge
        if i in seen:
            continue
        group, front = [], [i]
        seen.add(i)
        while front:
            j = front.pop()
            group.append(j)
            poly = cells[j][0]
            for a, b in zip(poly, poly[1:] + poly[:1]):
                k = owner.get((b, a))
                if k is not None and k not in seen and key[k] == key[i]:
                    seen.add(k)
                    front.append(k)
        todo.append(group)
    while todo:
        group = todo.pop(0)
        inside = set(group)
        edges = {}
        for j in group:
            poly = cells[j][0]
            for a, b in zip(poly, poly[1:] + poly[:1]):
                if owner.get((b, a)) not in inside:
                    edges.setdefault(a, []).append(b)
        loops, pinched = [], any(len(v) > 1 for v in edges.values())
        while edges and not pinched:
            start = p = next(iter(edges))
            loop = []
            while True:
                loop.append(p)
                p = edges.pop(p)[0]
                if p == start:
                    break
            loops.append(loop)
        if pinched or len(loops) > 1:                                # halved, each half's cells joined again
            mids = {j: sum(p[0] for p in cells[j][0]) / len(cells[j][0]) for j in group}
            if pinched:
                cut = next(a for a, v in edges.items() if len(v) > 1)[0]
            else:                                                    # (a hole is the loop that is not the widest)
                hole = sorted(loops, key=lambda q: max(p[0] for p in q) - min(p[0] for p in q))[0]
                mid = (min(p[0] for p in hole) + max(p[0] for p in hole)) / 2
                cut = min((p[0] for j in group for p in cells[j][0]), key=lambda x: abs(x - mid))
            halves = [[j for j in group if mids[j] < cut], [j for j in group if mids[j] > cut]]
            if not all(halves):                                      # (cannot be parted there: each cell by itself)
                out += [(cells[j][0], cells[j][1]) for j in group]
                continue
            for half in halves:
                left = set(half)
                while left:
                    front = [left.pop()]
                    part = []
                    while front:
                        j = front.pop()
                        part.append(j)
                        poly = cells[j][0]
                        for a, b in zip(poly, poly[1:] + poly[:1]):
                            k = owner.get((b, a))
                            if k in left:
                                left.discard(k)
                                front.append(k)
                    todo.append(part)
            continue
        loop = loops[0]
        loop = [q for p, q, r in zip(loop[-1:] + loop[:-1], loop, loop[1:] + loop[:1])
                if (q[0] - p[0]) * (r[1] - q[1]) != (q[1] - p[1]) * (r[0] - q[0])]
        out.append((loop, cells[group[0]][1]))
    return out


def shaped(m, box, features, outline=None, settle=None, **base):
    """fitted() for rooms with slanting walls and many small changes. `outline`
    is the room, a convex polygon inside `box` (default: the box). A feature's
    place is a rectangle (x1, y1, x2, y2) or a convex polygon; later ones win.
    Rectangles reaching past the box are cut off at it. No RUNNER. Pieces
    alike are joined, so that a room with a pool of light at every lamp does
    not become a thousand sectors.
    `settle` (a function of a piece's properties that returns them as they are to be, e.g. dress28.brightest): with it
    all that is alike and touches is joined to one sector of any outline, the slanting pieces too (_regions), so that
    pools of eight sides in many small steps cost two sectors a step."""
    def is_rect(s):
        return len(s) == 4 and not isinstance(s[0], (tuple, list))

    feats = []
    for shape, change in features:
        if is_rect(shape):
            shape = (max(shape[0], box[0]), max(shape[1], box[1]), min(shape[2], box[2]), min(shape[3], box[3]))
            if shape[0] >= shape[2] or shape[1] >= shape[3]:
                continue
        feats.append((shape, change))
    polys = [s for s, _ in feats if not is_rect(s)] + ([outline] if outline else [])
    slants = [(a, b) for poly in polys for a, b in zip(poly, list(poly[1:]) + [poly[0]]) if a[0] != b[0] and a[1] != b[1]]
    xs = sorted({box[0], box[2]} | {v for s, _ in feats if is_rect(s) for v in (s[0], s[2])} | {p[0] for poly in polys for p in poly})
    ys = sorted({box[1], box[3]} | {v for s, _ in feats if is_rect(s) for v in (s[1], s[3])} | {p[1] for poly in polys for p in poly})

    def props_at(piece):
        c = (sum(p[0] for p in piece) / len(piece), sum(p[1] for p in piece) / len(piece))
        if outline and not _inside(c, outline):
            return None
        props = dict(base)
        for shape, change in feats:
            if _inside(c, shape):
                props.update(change)
        return props

    def num(v):
        return int(v) if v == int(v) else float(v)

    whole, cut = {}, []                                              # (i, j) -> props of an uncut cell; the cut ones
    for i, (x1, x2) in enumerate(zip(xs, xs[1:])):
        for j, (y1, y2) in enumerate(zip(ys, ys[1:])):
            pieces = [[(x1, y1), (x1, y2), (x2, y2), (x2, y1)]]
            for a, b in slants:
                if min(a[0], b[0]) <= x1 and x2 <= max(a[0], b[0]) and min(a[1], b[1]) <= y1 and y2 <= max(a[1], b[1]):
                    pieces = [h for piece in pieces for h in _halves(piece, a, b)]
            if len(pieces) == 1:
                whole[i, j] = props_at(pieces[0])
                continue
            for piece in pieces:
                props = props_at(piece)
                if props is not None and settle:
                    cut.append((piece, props))
                elif props is not None:
                    m.sector([(num(x), num(y)) for x, y in piece], **props)
    if settle:
        cells = [([(xs[i], ys[j]), (xs[i], ys[j + 1]), (xs[i + 1], ys[j + 1]), (xs[i + 1], ys[j])], settle(p))
                 for (i, j), p in whole.items() if p is not None] + [(piece, settle(p)) for piece, p in cut]
        for poly, props in _regions(cells):
            m.sector([(num(x), num(y)) for x, y in poly], **props)
        return
    # join uncut cells that are alike: along x, then rows of the same run along y
    runs = {}                                                        # (i1, i2, key) -> [j1, j2, props]
    for j in range(len(ys) - 1):
        i, row = 0, []
        while i < len(xs) - 1:
            props = whole.get((i, j))
            if props is None:
                i += 1
                continue
            k = i
            while whole.get((k + 1, j)) == props:
                k += 1
            row.append((i, k + 1, props))
            i = k + 1
        for i1, i2, props in row:
            key = (i1, i2, repr(sorted(props.items(), key=repr)))
            if key in runs and runs[key][-1][1] == j:
                runs[key][-1][1] = j + 1
            else:
                runs.setdefault(key, []).append([j, j + 1, props])
    for (i1, i2, _), spans in runs.items():
        for j1, j2, props in spans:
            m.sector([(xs[i1], ys[j1]), (xs[i1], ys[j2]), (xs[i2], ys[j2]), (xs[i2], ys[j1])], **props)


def beyond(m, path, steps, *, start=None, end=None):
    """Strips of ground along the outside of a place's edge. `path` is the
    edge, a list of points with the outside on the right hand, turning only
    by right angles; `steps` is [(distance out, sector properties), ...], each
    strip reaching from the one before (or the edge) to its distance. At the
    path's two ends the strips are cut square, or, given the direction
    (dx, dy) the edge would go on in (`end`) or came from (`start`), mitred
    as at a corner. Returns (ends, lines): the strips' end edges, [[(a, b),
    ...] at the start, the same at the end], one per strip; and each strip's
    far edge, piece by piece."""
    def right(a, b):
        dx, dy = (b[0] > a[0]) - (b[0] < a[0]), (b[1] > a[1]) - (b[1] < a[1])
        return (dy, -dx)

    n = len(path)
    norms = [right(path[i], path[i + 1]) for i in range(n - 1)]
    first = right((0, 0), start) if start else norms[0]
    last = right((0, 0), end) if end else norms[-1]
    pairs = [(first, norms[0])] + [(norms[i - 1], norms[i]) for i in range(1, n - 1)] + [(norms[-1], last)]

    def off(i, d):
        (ax, ay), (bx, by) = pairs[i]
        nx, ny = (ax, ay) if (ax, ay) == (bx, by) else (ax + bx, ay + by)
        return (path[i][0] + nx * d, path[i][1] + ny * d)

    caps, lines, d0 = [[], []], [], 0
    for d1, props in steps:
        for i in range(n - 1):
            m.sector([off(i, d0), off(i + 1, d0), off(i + 1, d1), off(i, d1)], **props)
        caps[0].append((off(0, d0), off(0, d1)))
        caps[1].append((off(n - 1, d0), off(n - 1, d1)))
        lines.append([(off(i, d1), off(i + 1, d1)) for i in range(n - 1)])
        d0 = d1
    return caps, lines


def _on(key, a, b):
    """Whether the edge a-b lies on the line `key` (a frozenset of two points)."""
    p1, p2 = tuple(key)
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    for v in (a, b):
        px, py = v[0] - p1[0], v[1] - p1[1]
        if dx * py - dy * px != 0 or not 0 <= (px * dx + py * dy) / (dx * dx + dy * dy) <= 1:
            return False
    return True


BOARDED = {}        # a door's face -> the same nailed up (gfx.boarded), wherever an excerpt() ends at a door
SCENERY_T = {34, 35, 2028, 85, 86, 44, 45, 46, 55, 56, 57, 48, 70} | set(range(20021, 20030))   # what only stands there
SCENERY_T |= {20098}  # MAP17's checker lamps (map17.zs)


def boarded(face):
    """The name of the door texture `face` with boards nailed across it."""
    return BOARDED.setdefault(face, "AJNB%02d" % len(BOARDED))


def excerpt(m, src, at, dx, dy, *, things=True, small=100000, without=(), nailed=True, bones=False, emblems=None):
    """A piece of another level, as it stands there (Vadim, 2026-11-17: the
    places MAP10's bus goes to are the earlier levels, and should read so):
    everything of the Map `src` that can be walked to and back from the
    point `at` without a door that is carried, moved by dx, dy (multiples
    of 64: wall textures are laid by where they are), with its furniture,
    its windows, its ordinary doors, its monsters and what lies about.

    What is left behind: every frame and far side (their recesses are plain
    wall again), locked and bolted doors, exits, keys, Ajar's own monsters,
    secrets, and whatever is only dropped into or come to through a door;
    and old bones (BONES_T: MAP22's key-keepers, dead forty years) unless
    `bones` is True: MAP10's copies, forty years on, have them; MAP22's and
    MAP25's do not (there the keepers are alive, or the game lays them).
    Old bones come along also where they lie on what comes as scenery (MAP02's
    baron on its gallery).
    What comes along as scenery (Vadim, 2026-11-17: the pieces are to look
    as they do in their levels): whatever is seen from there and stands
    higher than anybody climbs (a balcony, a gallery, a stage, a bridge),
    and on from it for as long as the floor does not go down (and one
    small piece further where it does: a trap in a stage), with the lamps
    and such that stand on it. Nobody gets there: every step from
    the ground to a piece of scenery is more than 24. `without` is boxes
    (x1, y1, x2, y2) of the new map that the caller builds in: scenery
    that reaches into one stays behind.

    Where the excerpt ends at a door that does not come along (locked,
    bolted), the wall shows that door nailed up (boarded()); where it ends
    at anything else, the room's own wall. With `nailed` False the door is
    its own face, shut and whole (MAP22 THEN: the town at peace, where
    nothing is nailed up yet). Either way a door that was locked is shown
    without its lock plates (PLAIN): it does not open here with any key,
    and the player may hold the key its plate names.

    The site's plate by its first frame (site_plate()) comes along where
    the copy is NOW's, which is where doors are nailed up; not THEN, before
    the frames were fitted (`nailed` False): the wall's own there. `emblems`
    True or False says it outright (False: MAP30's copies AFTER, whose walls
    have another look).

    Returns the places where a recess was, [(m1, m2, out, floor), ...] in
    the new map, in the order `src` made them: the caller may make recesses
    of its own in them (the far end of a doorway(), a stray_place())."""
    polys, S = src._split(), src.sectors

    def props(a, b):
        p = src.lineprops.get(frozenset((a, b)))
        if p is None:
            p = next((v for k, v in src.lineprops.items() if _on(k, a, b)), {})
        return p

    def area(p):
        return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1]))) / 2

    def inside(x, y, p):
        hit = False
        for a, b in zip(p, p[1:] + p[:1]):
            if (a[1] > y) != (b[1] > y) and x < a[0] + (y - a[1]) * (b[0] - a[0]) / (b[1] - a[1]):
                hit = not hit
        return hit

    edge = {(a, b): si for si, p in enumerate(polys) for a, b in zip(p, p[1:] + p[:1])}
    portal, doors, order = set(), set(), []
    for (a, b), si in edge.items():
        special = props(a, b).get("special")
        if special == 156 and si not in portal:
            order.append(si)
        if special == 156:
            portal |= {si, edge.get((b, a), si)}
        if special == 12 and S[si]["floor"] == S[si]["ceil"]:
            doors.add(si)
    walk = {i: set() for i in range(len(S))}       # both ways on foot
    near = {i: set() for i in range(len(S))}       # sharing a line
    see = {i: set() for i in range(len(S))}        # sharing a line with a gap over it
    for (a, b), si in edge.items():
        sj = edge.get((b, a))
        if sj is None or si in portal or sj in portal:
            continue
        near[si].add(sj)
        s, o = S[si], S[sj]
        if min(s["ceil"], o["ceil"]) > max(s["floor"], o["floor"]):
            see[si].add(sj)
        top = lambda x, i: x["floor"] + DOOR_H if i in doors else x["ceil"]
        if (not props(a, b).get("blocking") and abs(o["floor"] - s["floor"]) <= 24
                and min(top(s, si), top(o, sj)) - max(s["floor"], o["floor"]) >= 56):
            walk[si].add(sj)

    def spread(start, links, ok=lambda i: True):
        seen, todo = set(start), list(start)
        while todo:
            for j in links[todo.pop()]:
                if j not in seen and ok(j):
                    seen.add(j)
                    todo.append(j)
        return seen

    first = next(i for i, p in enumerate(polys) if i not in portal and inside(at[0], at[1], p))
    ground = spread([first], walk)
    # furniture, sills, what is seen through a window: whatever touches the
    # ground and is not somewhere to fall into, or a room of its own
    size = {}
    def fits(j):
        if j in portal or (S[j]["floor"] == S[j]["ceil"] and j not in doors):
            return False
        if j not in size:
            whole = spread([j], walk)
            size.update((k, sum(area(polys[k]) for k in whole)) for k in whole)
        low = min(S[k]["floor"] for k in near[j] if k in keep) if any(k in keep for k in near[j]) else S[j]["floor"]
        return size[j] < small and (S[j]["floor"] >= low or S[j]["ceil"] - S[j]["floor"] < 56)
    keep = set(ground)
    keep = spread(list(keep), near, fits)

    move = lambda v: (v[0] + dx, v[1] + dy)

    def clear(j):                                  # of the caller's own building
        xs, ys = [v[0] + dx for v in polys[j]], [v[1] + dy for v in polys[j]]
        return not any(min(xs) < x2 and max(xs) > x1 and min(ys) < y2 and max(ys) > y1 for x1, y1, x2, y2 in without)

    # scenery: seen from the ground and out of reach. A rectangle of it that
    # reaches into a `without` box comes along with that box cut out of it.
    # A piece that goes on from any piece next to it goes on, whatever piece the search came to it from first:
    # until 2026-12-10 a piece first come to as a hole stayed one, so what came along hung on the order of a
    # set, which is the interpreter's (CPython's hashes, PyPy's insertion), not the level's.
    scenery, holes, part, todo = set(), set(), set(), list(keep)
    while todo:
        i = todo.pop()
        for j in see[i]:
            if j in keep or j in scenery or j in portal:
                continue
            if not clear(j) and (len(src.polys[j]) != 4 or len({v[0] for v in src.polys[j]}) != 2):
                continue
            if S[j]["floor"] > S[i]["floor"] + 24 if i in keep else S[j]["floor"] >= S[i]["floor"]:
                scenery.add(j)
                todo.append(j)
            elif i not in keep and area(polys[j]) < small:     # a hole in it (a trap in a stage): no further
                holes.add(j)
    scenery |= holes
    while True:                                  # ... and nowhere a step or a drop away from it
        low = {j for j in scenery if any(g in ground and S[j]["floor"] <= S[g]["floor"] + 24 for g in near[j])}
        if not low:
            break
        scenery -= low
    part = {j for j in scenery if not clear(j)}
    scenery -= part
    keep |= scenery

    index = {}                                     # a sector of `src` that came along -> the same in m
    for i in sorted(keep):
        index[i] = len(m.sectors)
        m.polys.append([move(v) for v in polys[i]])
        m.sectors.append(dict(S[i], id=0, special=0))
    for j in sorted(part):
        xs, ys = [v[0] + dx for v in src.polys[j]], [v[1] + dy for v in src.polys[j]]
        rects = [(min(xs), min(ys), max(xs), max(ys))]
        for x1, y1, x2, y2 in without:
            cut = []
            for a1, b1, a2, b2 in rects:
                if not (a1 < x2 and a2 > x1 and b1 < y2 and b2 > y1):
                    cut.append((a1, b1, a2, b2))
                    continue
                lo, hi = max(b1, y1), min(b2, y2)
                cut += [(a1, b1, a2, lo), (a1, hi, a2, b2), (a1, lo, max(a1, x1), hi), (min(a2, x2), lo, a2, hi)]
            rects = [r for r in cut if r[0] < r[2] and r[1] < r[3]]
        for r in rects:
            m.polys.append(rect4(*r))
            m.sectors.append(dict(S[j], id=0, special=0))
    for key, val in src.lineprops.items():
        p = dict(val)
        p.pop("id", None)
        if p.get("mid") in SITE_PICTURES and not (nailed if emblems is None else emblems):
            continue
        if p.get("special") not in (None, 9, 12):
            p = {k: p[k] for k in ("blocking", "mid", "midboth") if p.get("blocking") and k in p}
        if "fit" in p:
            p["fit"] = (move(p["fit"][0]), p["fit"][1])
        # back=, the sector at a door line's back, is a number of `src`'s: the same sector's number in m. None when that
        # sector stays behind, or when the number is not the line's (a `src` made of some of a level's sectors, its lines
        # copied with the level's numbers: MAP25's and MAP28's theatre). Until 2026-12-24 src's number was left standing,
        # some other sector of m's
        back = p.pop("back", None)
        if back in index and any(_on(key, a, b) for a, b in zip(polys[back], polys[back][1:] + polys[back][:1])):
            p["back"] = index[back]
        if p:
            m.lineprops[frozenset(move(v) for v in key)] = p
    m.cuts |= {move(v) for v in src.cuts}
    m.align |= src.align
    # Where the excerpt ends. A door that stays behind is seen shut: nailed up
    # where anybody can come to it, as it is where nobody can. Anywhere else
    # the room's own wall, not what hung on the line (a railing).
    shut = set()
    for sj, P in enumerate(src.polys):
        if sj in keep or sj in part or sj in portal or S[sj]["floor"] != S[sj]["ceil"]:
            continue
        for A, B in zip(P, P[1:] + P[:1]):
            pieces = [(a, b) for a, b in zip(polys[sj], polys[sj][1:] + polys[sj][:1]) if _on(frozenset((A, B)), a, b)]
            rooms = {edge.get((b, a)) for a, b in pieces}
            if abs(A[0] - B[0]) + abs(A[1] - B[1]) != 64 or not rooms <= keep or any(S[k]["floor"] != S[sj]["floor"] for k in rooms):
                continue
            # no lock plate on it: a plate with a 1 says that key 1 opens the door, and this one is only a face
            # (Vadim, 2026-11-27: "Door with key should either open, or don't claim the key")
            face = props(A, B).get("upper") or S[sj]["wall"]
            face = PLAIN.get(face, face)
            m.cut(move(A), move(B))
            m.lineprops[frozenset((move(A), move(B)))] = dict(mid=boarded(face) if nailed and rooms & ground else face,
                                                              dontpegbottom=True, exact=True)
            shut |= {(b, a) for a, b in pieces}
    for i in sorted(keep):
        for a, b in zip(polys[i], polys[i][1:] + polys[i][:1]):
            sj = edge.get((b, a))
            if sj is None or sj in keep or sj in part or (a, b) in shut:
                continue
            m.cut(move(a), move(b))
            m.lineprops[frozenset((move(a), move(b)))] = {}
    if things:
        for t in src.things:
            if t["type"] in (1, 2, 3, 4, 11) or 20001 <= t["type"] <= 20014 or t["type"] == AMBUSH_T:
                continue
            if t["type"] == BONES_T and not bones:
                continue
            if any(inside(t["x"], t["y"], polys[i]) for i in ground) or (
                    (t["type"] in SCENERY_T or t["type"] == BONES_T) and any(inside(t["x"], t["y"], polys[i])
                                                                         for i in keep - ground)):
                m.things.append(dict(t, x=t["x"] + dx, y=t["y"] + dy))
    places = []
    for si in order:                               # a recess: the sector on the room's side of a portal line
        for a, b in zip(polys[si], polys[si][1:] + polys[si][:1]):
            sj = edge.get((b, a))
            if sj in ground:
                mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
                cx = sum(v[0] for v in polys[si]) / len(polys[si])
                cy = sum(v[1] for v in polys[si]) / len(polys[si])
                out = ((cx > mx) - (cx < mx), (cy > my) - (cy < my))
                places.append((move(a), move(b), out, S[si]["floor"]))
    return places


# --- the fitter's rules (MAP29; the fitter's lab, tools/map_fitter.py, src/zscript/fitter.zs) -------------------------
BLANKS = (14, 15, 17)       # a blank door's args[1]: BLANK I, BLANK II, BLANK III (blank.zs AjarBlank.BLANK1..3)
PLAIN_DOOR = "plain"        # bay()'s colour for a bay fitted for a plain door (a blank cut at a pattern of no colour); the
                            # same token in a PUZZLE's `only` (solve.py)
BAY = 12                    # a frame's args[4] (recess only=): a bay, args[1] its colour, 0 plain (fitter.zs)
PATTERN_T = 20560           # AjarPattern (fitter.zs): args[0] the pattern's line id, args[1] its colour (0: none)
STAND_T = 20561             # AjarFitterStand (fitter.zs): a door stand, its tid the rail's Thing_Activate
PATTERN_DEPTH = 8           # a pattern's recess: a slate board set into the wall, not a frame's 16 of trim
STAND_W, STAND_NOTCH = 128, 24      # a stand's rail (gfx_night AJNSTR) and the notch behind it


def _plate(m, a, b, side, tex):
    """A strip of wall 32 wide, 16 past the end b (side 1) or before a (side -1) of the mouth a-b, showing `tex` (a
    plate on plain STONE2, laid from the floor: gfx_fitter)."""
    L = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
    u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
    o, k = (b, 1) if side > 0 else (a, -1)
    p = (round(o[0] + u[0] * 16 * k), round(o[1] + u[1] * 16 * k))
    q = (round(o[0] + u[0] * 48 * k), round(o[1] + u[1] * 48 * k))
    p, q = (p, q) if side > 0 else (q, p)
    m.cut(p, q)
    m.line(p, q, mid=tex, dontpegbottom=True)


def pattern(m, a, b, out, floor, line_id, colour=None, *, target=HOME, wall=None, plate=1, plate_tex=None, stub=STUB):
    """A fitter's pattern (MAP29): a marked place on a wall where a blank door is cut and where nothing ever hangs.
    a-b is its 64-wide mouth on the room's wall, `out` points into the wall. A slate board set PATTERN_DEPTH into the
    wall, a door's outline chalked on it (gfx_fitter AJPN<c>: its portal line, as a frame's; the stub behind it as
    any recess's), and beside it a plate (AJPNP<c>, `plate` 1: past b, -1: before a) with the colour a blank cut
    here takes, or a bare one (colour None: the blank stays plain). An AjarPattern thing (fitter.zs) with the line's
    id as its tid; the mouth's USE activates it. Cut, it is the blank's far side, as a frame where a blank is cut.
    `target`: any line id the map has (the portal is emptied at load; the night room's brass frame by default).
    `wall`: the room's wall texture, for the lintel over it (else the slate's). `plate_tex`: the plate's texture
    instead of AJPNP<c> (a level's own wall with the same tag on it: MAP29, gfx_secondfix); `stub`: the stub that deep,
    not STUB (MAP29: where the wall's far face is near). In a PUZZLE graph: the id in `frames` (its region) and in
    `patterns` ({id: colour or None})."""
    c = 0 if colour is None else colour
    assert c in range(7), colour
    d = PATTERN_DEPTH
    b1 = (a[0] + out[0] * d, a[1] + out[1] * d)
    b2 = (b[0] + out[0] * d, b[1] + out[1] * d)
    slate = dict(wall="AJPNE", ftex="AJPNE", ctex="AJPNE")
    m.sector([a, b, b2, b1], floor=floor, ceil=floor + DOOR_H, light=176, **slate)
    m.sector([b1, b2, (b2[0] + out[0] * stub, b2[1] + out[1] * stub), (b1[0] + out[0] * stub, b1[1] + out[1] * stub)],
             floor=floor, ceil=floor + DOOR_H, light=96, **slate)
    m.line(b1, b2, id=line_id, special=156, args=(target, 0, 1, 1), mid=f"AJPN{c}")
    m.line(a, b, special=130, args=(line_id,), playeruse=True, repeatspecial=True, **({"upper": wall} if wall else {}))
    m.thing((b1[0] + b2[0]) / 2 - out[0] * 4, (b1[1] + b2[1]) / 2 - out[1] * 4, PATTERN_T, id=line_id, height=0,
            args=(line_id, c))
    _plate(m, a, b, plate, plate_tex or f"AJPNP{c}")


def bay(m, a, b, out, floor, line_id, colour, *, target=HOME, plate=1, plate_tex=None, stub=None):
    """A bay (MAP29): a frame like any other (recess()) that takes only its own door: the door of `colour` (a colour
    door, or a blank cut at a pattern of that colour), or with PLAIN_DOOR a blank cut at a pattern of no colour; and
    the level's way-out door (the one whose far side the brass frame HOME names), so that the level is never stuck.
    No blank is cut in it. Its frame's args[4] is BAY, args[1] the colour (0 plain); beside it a brass plate
    (gfx_fitter AJBAY<c>, `plate`, `plate_tex` and `stub` as pattern()). In a PUZZLE graph: `only={id: (colour or
    "plain", the way-out door)}`."""
    c = 0 if colour == PLAIN_DOOR else colour
    assert c in range(7) and (c or colour == PLAIN_DOOR), colour
    recess(m, a, b, out, floor, line_id, target, home=c, only=BAY, stub=stub)
    if plate:                   # (0: the caller lays the plate: MAP29's frame b, its mouth behind a reveal)
        _plate(m, a, b, plate, plate_tex or f"AJBAY{c}")


def stand(m, a, b, out, floor, tid, *, ceil, **look):
    """A door stand (the fitters' rack, MAP29; as night.zs's NightStand, MAP28's door rest): a-b is its rail, STAND_W
    long, on the room's wall, `out` points into the wall, where a notch STAND_NOTCH deep is made (a sector with
    `ceil` and `look`, the room's textures). USE at the rail, or at the door on it, puts the door carried there, takes
    it, or swaps the two (fitter.zs AjarFitterStand). In a PUZZLE graph: `stands={tid: region}`."""
    n1 = (a[0] + out[0] * STAND_NOTCH, a[1] + out[1] * STAND_NOTCH)
    n2 = (b[0] + out[0] * STAND_NOTCH, b[1] + out[1] * STAND_NOTCH)
    m.sector([a, b, n2, n1], floor=floor, ceil=ceil, **look)
    m.line(a, b, mid="AJNSTR", blocking=True, dontpegbottom=True, midboth=True, special=130, args=(tid,),
           playeruse=True, repeatspecial=True)
    import math
    m.thing((a[0] + b[0]) / 2 - out[0] * 6, (a[1] + b[1]) / 2 - out[1] * 6, STAND_T, id=tid,
            angle=int(math.degrees(math.atan2(-out[1], -out[0]))) % 360)


def rack(m, a, b, out, floor, tids, *, ceil, **look):
    """A rack of stands side by side along the wall a-b, as many as `tids`, evenly spaced (stand())."""
    L = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
    n = len(tids)
    gap = (L - STAND_W * n) / (n + 1)
    assert gap >= 16, "the wall is too short for the rack"
    u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
    for i, tid in enumerate(tids):
        s = gap + i * (STAND_W + gap)
        p = (round(a[0] + u[0] * s), round(a[1] + u[1] * s))
        q = (round(p[0] + u[0] * STAND_W), round(p[1] + u[1] * STAND_W))
        stand(m, p, q, out, floor, tid, ceil=ceil, **look)


# --- the building site (MAP29; the fitter's lab, tools/map_fitter.py, src/zscript/site.zs) ----------------------------
BLANK4 = 19                 # a blank door's args[1]: BLANK IV (blank.zs AjarBlank.BLANK4), the site's own blank
BLANK5 = 21                 # ... BLANK V (AjarBlank.BLANK5): MAP29's second blank at the site (20 is the Flip's)
SITE = 19                   # a frame's args[4]: a site frame (site()): no room behind it (site.zs AjarSite.SITE)
SITE_PLATE = "AJSITEP"      # its plate: ROOM 14 / NOT BUILT in brass on a strip of STONE2 64 wide (gfx_fitter)
PLACES_ONLY_T = 20562       # AjarStrayPlacesOnly (site.zs): the level's Stray pool is its stray places alone


def site(m, a, b, out, floor, line_id, *, target=HOME, wall=None, plate=1, plate_tex=SITE_PLATE, ground=None):
    """A site frame (MAP29's building site): a plain door frame set in a wall with no room behind it. a-b is its
    64-wide mouth on the wall's front face, `out` points through the wall to the ground behind. The recess is DEPTH
    deep in the frame's trim (as recess()), its line a portal like any frame's; but behind it is no stub and no room:
    the ground goes on (`ground`: the sector properties of a strip of it, STUB deep behind the line, made here so that
    the portal's front faces the recess; the map lays the rest of the ground round it). While nothing hangs in it the
    line is open: no wall, no picture, and nothing blocks (site.zs AjarSite.Bare): the ground behind is seen through
    the frame, and walked to. The jambs either side and the wall round it are the map's (void, or bodies).
    The rule (site.zs): an uncut blank hung there is cut onto nothing and is a Stray door from then on, open at once
    onto a place drawn from the level's pool; any other door is refused. The frame's args[4] is SITE.
    `wall`: the texture over the opening, both faces (the lintel). Beside it a plate 64 wide, 16 past b (`plate` 1)
    or before a (-1), `plate_tex` (a strip 64 by 160 laid from the floor, the plate on it at 64 to 100 up).
    In a PUZZLE graph: `sites={line_id: region}` (not in `frames`), with `pool` and, for a level that sets
    places_only(), `pool_only=True`."""
    b1 = (a[0] + out[0] * DEPTH, a[1] + out[1] * DEPTH)
    b2 = (b[0] + out[0] * DEPTH, b[1] + out[1] * DEPTH)
    rec = m.sector([a, b, b2, b1], floor=floor, ceil=floor + DOOR_H, light=176, wall="AJTRIM", ftex="AJTRIMF",
                   ctex="AJTRIMF")
    g = dict(ground or {}, floor=floor)
    m.sector([b1, b2, (b2[0] + out[0] * STUB, b2[1] + out[1] * STUB), (b1[0] + out[0] * STUB, b1[1] + out[1] * STUB)], **g)
    up = {"upper": wall} if wall else {}
    m.line(b1, b2, id=line_id, special=156, args=(target, 0, 1, 1), mid="AJFRAME", **up)
    m.line(a, b, special=130, args=(line_id,), playeruse=True, repeatspecial=True, back=rec, **up)
    m.thing((b1[0] + b2[0]) / 2 - out[0] * 8, (b1[1] + b2[1]) / 2 - out[1] * 8,
            FRAME_T, id=line_id, height=0, args=(line_id, 0, 0, 0, SITE))
    L = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
    u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
    o, k = (b, 1) if plate > 0 else (a, -1)
    p = (round(o[0] + u[0] * 16 * k), round(o[1] + u[1] * 16 * k))
    q = (round(o[0] + u[0] * 80 * k), round(o[1] + u[1] * 80 * k))
    p, q = (p, q) if plate > 0 else (q, p)
    m.cut(p, q)
    m.line(p, q, mid=plate_tex, dontpegbottom=True)


def places_only(m, x, y):
    """The level's Stray pool is its stray places alone (stray_place): not the far side of a door that hangs nowhere
    (site.zs, AjarHandler.StrayPool). An AjarStrayPlacesOnly thing anywhere in the map. In a PUZZLE graph:
    `pool_only=True`."""
    m.thing(x, y, PLACES_ONLY_T)
