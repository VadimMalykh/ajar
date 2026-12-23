"""MAP24's looks, the art's shared part (PLAN.md, "Look: MAP24, the endurance wing"; the map's side is
tools/look24.py). Three answers to "what wears a door out", so what the wing is for:

  1 "The Proving House"     machines open and shut the doors and count (tools/gfx_look24_1.py)
  2 "The Long Watch"        years: nobody touches the doors; clerks watch and write (tools/gfx_look24_2.py)
  3 "The Exposure Station"  weather: rain, frost, sun and salt on a timetable (tools/gfx_look24_3.py)
  4 "The Institute"         THEN and NOW only: the plain level's (MAP11's) walls not repainted, MAP21's apparatus
                            look 1 "Lamps and Reels" on them (tools/gfx_look24_4.py; WALLS and FLATS empty)

The wing at three times: BEFORE (the 1950s: its ground an open site, a courtyard inside the Institute, the frames
standing in the open in their piers), THEN (ten years later: the wing built round them and working), NOW (forty
years after THEN: the ruin of the same rooms). A look is one module, art only, that fills every slot named here:

  WALLS    {slot: painter(w, time, **params)}  w a Wall (gfx_power.Wall: row r at the absolute height z0 - r, column
           c at x = (shift + c) % W along the wall); paint by absolute height, so that a course stands at one height
           on every wall of a place. Parameters: SLOTS[slot]["params"].
  FLATS    {slot: painter(time) -> Img}        64 square, or FLATS[slot]["size"].
  PICTURES {kind: painter(w, spec, time)}      w is the wall it hangs on, already painted (in the look of the place
           it hangs in, or the plain level's wall there where the place keeps it); the painter draws the picture
           over it. w.canvas(ztop, H, clean=False) gives the same wall at other heights (an Img, row y at the height
           ztop - y; clean: MAP11's wall without its wear, for a ghost). spec: the picture's parameters (PICTURES[kind]),
           "w" its width, "z" the height its place gives (a frame's head, a floor), z0 and H as walls'.
  SPRITES  {kind: painter(time) -> (Img, grab)} the decor things (transparent ground; grab: the foot's middle).

`time` is BEFORE ("B": light 240, a site under the sky, new), THEN ("T": light about 216, whole and working) or NOW
("N": light about 120, the same surface forty years on: paint it so that it still reads at 120). Names: walls
AJ4<look><slot><time><v>, flats AJ4<look><slot><time>, pictures AJ4<look>P<nn><time>, sprites AJ47 (watcher),
AJ48 (heap), AJ49 (barrow), frame A..L = look 1 BEFORE, THEN, NOW, look 2 BEFORE, ... (NO_THING: a kind a look
leaves out at a time). A look missing (no
gfx_look24_<n>.py yet) is drawn with look 1's art under its own names (said in the build). To add a look: write
tools/gfx_look24_<n>.py with the four tables (gfx_look24_1.py is the model), build it with
AJAR_QUICK=1 AJAR_LOOK24=<n> AJAR_OUT=build/look<n>.pk3 ./build.sh and shoot it with
tools/board24_shots.sh <n> build/look<n>.pk3.

Rules for every look: no large field of saturated green or blue (GREEN and BLUE are the level's doors and must
stand out from every wall); nothing that reads as a door where there is none, nothing that reads as blood.
"""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(__file__))
from gfx import Img                                         # noqa: E402
from gfx_power import Wall, flat, h32, jit, mix, shade, text_width     # noqa: E402,F401  (the letters too)

NAMES = {1: "The Proving House", 2: "The Long Watch", 3: "The Exposure Station", 4: "The Institute"}
LOOKS = (1, 2, 3, 4)
BEFORE, THEN, NOW = "B", "T", "N"
TIMES = (BEFORE, THEN, NOW)
WHEN = {0: NOW, 1: THEN, 2: BEFORE}         # ajarthen's numbers (NOW 0, THEN 1, BEFORE 2) to these
FRAME_OF_TIME = {BEFORE: 0, THEN: 1, NOW: 2}
NO_THING = {4: {("heap", NOW), ("barrow", NOW)}}      # look 4 NOW: MAP21's rule, a sprite leaves nothing

# --- the wall slots: what each one is, where, its period along the wall, its parameters; `force`: heights it
# must cover (a surface that moves) ----------------------------------------------------------------------------
SLOTS = {
    # site (BEFORE)
    "SB": dict(w=64, group="site", what="the yards' boundary: the faces of the neighbouring Institute buildings "
                                         "round the courtyard (0..256, under the sky), and the block west of the "
                                         "trial pit; over z 0 on the dig's south wall and the pit's north and west"),
    "SO": dict(w=64, group="site", what="the old building's faces: west to yard A (x 1024), east to yard B (x 1600), "
                                         "its south face over the dig above z 0; the site boards hang on it"),
    "SP": dict(w=64, group="site", what="a frame's pier (141, 142, 143, 144): its sides, back, the face beside "
                                         "and over its mouth (96..256), 0..256. params: n, the frame's number "
                                         "(141..144), for a stencil"),
    "SH": dict(w=64, group="site", what="the brass pier of frame 146 in yard A: a pier with brass on it, so that "
                                         "it is plainly the special one"),
    "SD": dict(w=64, group="site", what="the faces of the dig (-160..0) and the trial pit (-160..0): shoring. "
                                         "params: above (SB or SO): on a one-sided wall the slot painted over z 0"),
    # lobby
    "LW": dict(w=128, group="lobby", what="the lobby's walls (0..256), the jambs and head of the test room's mouth"),
    "TW": dict(w=128, group="lobby", what="the test room's walls (0..256)"),
    # hall
    "HW": dict(w=256, group="hall", what="the hall's walls (0..256), the uppers over the wet bay's mouth and the "
                                          "sump's landing (160..256, 192..256). params: n, the stanchion in this "
                                          "piece (at world x 256 n + 100..112; None: none), post (False on an "
                                          "upper: no stanchion drawn), dir (1: the north wall, the painter's x is "
                                          "world x mod 256; -1: the south wall, laid westward, world x = -x - 1 "
                                          "mod 256)"),
    "BW": dict(w=128, group="hall", what="bay C's walls (0..256), the hoist bay's (0..320), the stair top's (80..320) "
                                         "and the gallery's (128..320). params: F the place's floor (the steel "
                                         "sheet to F + 128), riser True: a step's side (the stair's, the stair "
                                         "top's, the gallery's edge, 0..128)"),
    "HS": dict(w=128, group="hall", what="the strongroom's blank wall seen from the hall: the hall's south wall x "
                                         "1536..2048 (0..256)"),
    # water
    "WW": dict(w=128, group="water", what="the wet bay's walls (-120..160) and its steps' sides (each 24, the top "
                                          "one the hall's edge); NOW a tide line at -24 (the full cistern)"),
    # stores
    "UW": dict(w=128, group="stores", what="the store THEN (0..192), the sump NOW (the same walls, -128..192; below z "
                                           "0 the footings laid bare), the sealed store THEN (0..128)"),
    "QS": dict(w=64, group="stores", what="a shelf's face in the sealed store THEN (0..40)"),
    "RW": dict(w=128, group="stores", what="the strongroom inside (0..192), THEN and NOW"),
    "CW": dict(w=64, group="stores", what="the old building's cellar BEFORE (-64..64)"),
}
RISER_FORCE = (0, 128)          # a riser by the hoist's deck: the deck goes from 16 to 104

# --- the flats --------------------------------------------------------------------------------------------------
FLATS = {
    "SG": dict(group="site", what="the yards' ground"),
    "LF": dict(group="lobby", what="the lobby's and the test room's floor (and the mouth's)"),
    "LC": dict(group="lobby", what="the lobby's and the test room's ceiling (and the mouth's head)"),
    "HF": dict(group="hall", what="the hall's floor, and its bays' (bay C, the hoist bay, the stair, the gallery)"),
    "HC": dict(group="hall", what="the hall's and its bays' ceiling"),
    "WF": dict(group="water", what="the wet bay's floor and its steps"),
    "WC": dict(group="water", what="the wet bay's ceiling"),
    "UF": dict(group="stores", what="the stores' floor (the store THEN, the landing and the stair NOW, the sealed "
                                    "store THEN), the cellar's floor BEFORE"),
    "UC": dict(group="stores", what="the stores', the strongroom's and the cellar's ceiling"),
    "QT": dict(group="stores", what="a shelf's top (the sealed store THEN)"),
    "RF": dict(group="stores", what="the strongroom's floor"),
}

# --- the pictures: what each kind is; their parameters (look24.py hangs them) ---------------------------------
PICTURES = {
    "letter": "the frame's letter over its mouth (letter: A..E; z: the frame's head; the word FRAME small)",
    "notice": "ON TEST. / DO NOT / REMOVE. over frame 121 THEN and 101 NOW (lines: NOTICE; z: the head; a small "
              "A in its corner)",
    "record": "the board that keeps a frame's count, beside it (lines: RECORD[letter][time]; letter)",
    "plan": "the wing's plan with its five frames lettered (title: PLAN_TITLE[time]; plan: look24.plan(); 128 wide)",
    "name": "THE INSTITUTE / ENDURANCE WING (lines: NAME)",
    "sign": "a room's name (lines: one line; PUMP BAY, STRONGROOM, STORE, BAY C)",
    "pump": "a gauge panel, KEEP DRY (lines: PUMP; z: the bay's floor)",
    "valve": "CISTERN VALVE beside its lever (lines: VALVE; z: the gallery's floor)",
    "hoist": "HOIST / LOAD 500 KG (lines: HOIST; z: the stair top's floor)",
    "chart": "the look's own wall chart (free drawing by look; n: 1 or 2)",
    # THE FIRST DOOR (PLAN.md, "The first door's loop made readable"): one painter for every look (SHARED)
    "painting": "THE FIRST DOOR, the lobby's west wall (colour: the leaf's, 3 GREEN; THEN fresh, NOW aged; from the "
                "first tic: one history, 2026-12-23)",
    "specimen": "the plate beside frame A: SPECIMEN (THEN; NOW tarnished, still legible); with pattern (lines), the "
                "pattern plate over it (PATTERN, 2026-12-20)",
    # (2026-12-20, PLAN.md "BEFORE's frames are builders' doorways, the pattern plate, the maker's plate")
    "maker": "the clock department's plate of the ten-year door, bay C east of 122 (lines: MAKER; NOW where the rig "
             "was, dulled); THEN the rig's second notice carries it under its card (its parameter maker)",
}
SHARED = ("painting", "specimen", "maker")     # painted by tools/gfx_firstdoor.py in every look (p_<kind>); and
                                      # a picture with the parameter tag (pier A's letter BEFORE) gets the fitters'
                                      # tag under its letter (gfx_firstdoor.tag)

# the words (every look writes the same)
NOTICE = ("ON TEST.", "DO NOT", "REMOVE.")
FRAME_WORD = "FRAME"
RECORD = {                       # the count kept beside a frame: THEN ten years on test; NOW each look's own answer
    "A": ("FRAME A", "DAYS ON TEST", "3 652"),
    "C": ("FRAME C", "DAYS ON TEST", "3 652"),
}
FIFTY_YEARS = "18 262"           # the days NOW, if the count still runs
PLAN_TITLE = {BEFORE: ("SITE OF THE", "ENDURANCE WING", "THE INSTITUTE"), THEN: ("ENDURANCE WING",),
              NOW: ("ENDURANCE WING",)}
NAME = ("THE INSTITUTE", "ENDURANCE WING")
PUMP = ("KEEP DRY",)
VALVE = ("CISTERN", "VALVE")
HOIST = ("HOIST", "LOAD 500 KG")
SPECIMEN = ("THE FIRST DOOR", "FOUND HANGING", "ON THIS SITE.", "NOT OURS.")
TAG = ("FOUND", "HANGING.", "NOT OURS.")     # (gfx_firstdoor.TAG: the fitters' tag on pier A BEFORE)
# (2026-12-20, PLAN.md "BEFORE's frames are builders' doorways, the pattern plate, the maker's plate") the pattern
# plate over the specimen beside frame A (the frame the door was found in is the one every frame of the Institute is copied
# from; it hangs from the first tic, the specimen under it only with the door in 141: 2026-12-23), and the maker's plate of
# the ten-year door at frame 122 THEN, NOW where the rig was. The door's name as MAP21's, MAP25's and MAP28's card at the
# machine gives it (task story-experiment): DOOR No. 1, TEN-YEAR
PATTERN = ("FRAME A", "THE PATTERN", "EVERY FRAME OF", "THE INSTITUTE", "IS CUT TO IT")
MAKER = ("THE CLOCK", "DEPARTMENT", "DOOR No. 1", "FROM THE STUDY", "OF THE FIRST DOOR", "REACH TEN YEARS", "BOOKED:",
         "EXPERIMENT 1", "THE 15TH")        # (the comma after 1 left to the line's end: the narrow face's comma reads as
# a stroke). The fourth and fifth lines since 2026-12-23 (PLAN.md, "MAP24 and the story: one history", item 4): the green
# door, THE FIRST DOOR of the lobby's painting, is what the clock department's door came of

SPRITES = {
    "watcher": dict(letters="AJ47", what="the instrument that watches a frame, about 40 x 72: set up in the open "
                                         "BEFORE, at work THEN, a wreck NOW"),
    "heap": dict(letters="AJ48", what="a heap, about 48 x 40: materials BEFORE, stores THEN, what is left NOW"),
    "barrow": dict(letters="AJ49", what="something on wheels, about 48 x 48"),
}


# === shared helpers ==========================================================================================
def frame_of(look, time):
    """The sprite frame of a look at a time (hanging.zs: AjarHangingDecor)."""
    return "ABCDEFGHIJKL"[(look - 1) * 3 + FRAME_OF_TIME[time]]


def lines_height(scales, gap=3):
    return sum(5 * s for s in scales) + gap * (len(scales) - 1)


def write_lines(w, lines, cx, ztop, col, scales=None, gap=3, left=None):
    """Lines of capitals from ztop down, each centred on cx (or from column `left`); the height below them."""
    scales = scales or [1] * len(lines)
    z = ztop
    for s, sc in zip(lines, scales):
        if left is None:
            w.centre(s, cx, z, col, sc)
        else:
            w.text(s, left, z, col, sc)
        z -= 5 * sc + gap
    return z


def chips(w, c1, ztop, c2, zbot, col, n, seed, rad=(1, 3)):
    """Chips knocked out of a board (NOW): small irregular spots of `col` inside the box."""
    r = random.Random(seed)
    for _ in range(n):
        w.disc(r.uniform(c1 + 1, c2 - 1), r.uniform(zbot + 1, ztop - 1), r.uniform(*rad), col)


def rust_run(w, c, ztop, length, col, a=0.55, width=2):
    """A rust run down from a fixing at column c, height ztop."""
    for i in range(int(length)):
        f = a * (1 - i / length)
        for dc in range(width):
            w.at(c + dc, ztop - i, col, f)


def draw_plan(w, plan, c1, ztop, c2, zbot, ink, ground=None, faint=None, letters=None, scale=1):
    """The wing's plan in the box (c1, ztop)-(c2, zbot) of the wall, the map's north up. `plan` from
    look24.plan(): box (the whole, in the map's units), rooms [(box, name)], thin [(box)] (walls drawn only),
    frames [(x, y, letter)] (the five frames' spots), here (x, y) or None. `letters`: the colour of the frames'
    letters (default ink)."""
    if ground:
        w.rect(c1, ztop, c2, zbot, ground)
    X1, Y1, X2, Y2 = plan["box"]
    pad = 2
    s = min((c2 - c1 - 2 * pad) / (X2 - X1), (ztop - zbot - 2 * pad) / (Y2 - Y1))
    ox = c1 + pad + ((c2 - c1 - 2 * pad) - s * (X2 - X1)) / 2
    oz = zbot + pad + ((ztop - zbot - 2 * pad) - s * (Y2 - Y1)) / 2

    def P(x, y):
        return ox + (x - X1) * s, oz + (y - Y1) * s
    for (x1, y1, x2, y2), name in plan["rooms"]:
        a, b = P(x1, y1), P(x2, y2)
        w.frame(int(a[0]), int(b[1]) + 1, int(b[0]) + 1, int(a[1]), faint or ink, 1)
    for (x1, y1, x2, y2), name in plan["rooms"]:
        if not name:
            continue
        a, b = P(x1, y1), P(x2, y2)
        if b[0] - a[0] < text_width(name) + 2:
            continue
        cx, cz = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        w.centre(name, int(cx), int(cz) + 2, faint or ink, 1)
    for x, y, letter in plan["frames"]:
        hx, hz = P(x, y)
        w.rect(int(hx) - 3, int(hz) + 4, int(hx) + 4, int(hz) - 3, ink)
        w.centre(letter, int(hx) + 1, int(hz) + 2, letters or ground or (255, 255, 255), 1)
    if plan.get("here"):
        hx, hz = P(*plan["here"])
        w.disc(hx, hz, 2.2, (200, 40, 30))


def sprite_img(wd, ht):
    return Img(wd, ht, (0, 0, 0, 0))


# === the dispatcher ===========================================================================================
def module(n):
    """The look's painters: gfx_look24_<n>; a look not yet painted falls back to look 1's (said in the build)."""
    import importlib
    try:
        return importlib.import_module(f"gfx_look24_{n}")
    except ImportError:
        print(f"MAP24's look {n} ({NAMES.get(n, '?')}) is not painted yet: look 1's art under its names")
        return importlib.import_module("gfx_look24_1")


def paint_wall(look, slot, w, time, params):
    """Paint the slot into w; a stacked wall (params `above`: SD under z 0, another slot over it) in two passes."""
    params = dict(params)
    above = params.pop("above", None)
    look.WALLS[slot](w, time, **params)
    if above:
        top = Wall(w.w, w.H, w.z0, w.shift, w.period)
        look.WALLS[above](top, time)
        for r in range(w.H):
            if w.z0 - r > 0:                                       # the row whose top edge is over z 0
                w.im.px[r * w.w:(r + 1) * w.w] = top.im.px[r * w.w:(r + 1) * w.w]


def wall_image(look, spec, w=None, H=None, z0=None, shift=0):
    """The wall texture of `spec` (its slot, time and parameters), or a piece of it w wide for a picture."""
    W = spec["W"]
    out = Wall(w or W, H or spec["H"], spec["z0"] if z0 is None else z0, shift, W)
    paint_wall(look, spec["slot"], out, spec["time"], spec["params"])
    return out


_PLAIN = {}


def plain_texture(look, part, clean=False):
    """MAP11's wall (gfx_institute), as the plain level shows it; clean: without what time did to it
    (gfx_longrun.clean_wall, MAP21's ghosts)."""
    key = (look, part, clean)
    if key not in _PLAIN:
        import gfx_institute as GI
        if clean:
            import gfx_longrun
            _PLAIN[key] = gfx_longrun.clean_wall(part, look)
        else:
            _PLAIN[key] = GI.wall(look, part)
    return _PLAIN[key]


def plain_wall(b, w, H, z0, clean=False):
    """The plain level's wall where a picture hangs (b: look24.plain_under's record): row r at z0 - r, column c at
    b["col0"] + c of its 64."""
    img = plain_texture(b["look"], b["part"], clean)
    out = Wall(w, H, z0, b["col0"], 64)
    for r in range(H):
        row = int(b["zp"] - (z0 - r)) % img.h
        src = img.px[row * img.w:(row + 1) * img.w]
        out.im.px[r * w:(r + 1) * w] = [list(src[(b["col0"] + c) % img.w]) for c in range(w)]
    return out


def picture(look, spec, base_look):
    """A picture painted by `look` over its wall (spec["basespec"]) painted by `base_look`, or over the plain
    level's wall there (basespec["plain"])."""
    b = spec.get("basespec")

    def base(wd, H, z0, clean=False):
        if b and b.get("plain"):
            return plain_wall(b, wd, H, z0, clean)
        if b:
            return wall_image(base_look, b, wd, H, z0, spec["shift"])
        return Wall(wd, H, z0)
    w = base(spec["w"], spec["H"], spec["z0"])
    w.canvas = lambda ztop, H=256, clean=False: base(spec["w"], H, ztop, clean).im
    if spec.get("bare"):                    # a twin (look24.Look.twin): the wall alone, without the door it follows
        return w
    if spec["pic"] in SHARED or spec.get("tag"):
        import gfx_firstdoor
    if spec["pic"] in SHARED:
        getattr(gfx_firstdoor, f"p_{spec['pic']}")(w, spec, spec["time"])
    else:
        look.PICTURES[spec["pic"]](w, spec, spec["time"])
    if spec.get("tag"):
        gfx_firstdoor.tag(w, spec)
    if spec.get("maker"):                   # the ten-year door's maker's plate under the rig's notice (bay C THEN)
        import gfx_firstdoor
        gfx_firstdoor.maker(w, spec["maker"], spec["time"])
    return w


def make(out, S):
    """The textures, pictures, flats and sprites MAP24's map (tools/map_lefthanging.py, `S`) asks for in its look
    or its mix (tools/look24.py, Look); nothing when the build has no look."""
    L = getattr(S, "LOOKSPEC", None)
    if L is None:
        return
    mods = {}

    def mod(k):
        if k not in mods:
            mods[k] = module(k)
        return mods[k]

    def put(kind, nm, data):
        key = f"{kind}/{nm}.png"
        assert key not in out, key
        out[key] = data
    for nm, spec in L.tex.items():
        if spec["kind"] == "wall":
            put("textures", nm, wall_image(mod(spec["look"]), spec).im.png())
        else:
            b = spec.get("basespec")
            put("textures", nm, picture(mod(spec["look"]), dict(spec, **spec["params"]),
                                        mod(b["look"]) if b and not b.get("plain") else None).im.png())
    for nm, (lk, slot, time) in sorted(L.flats.items()):
        im = mod(lk).FLATS[slot](time)
        size = FLATS[slot].get("size", 64)
        assert (im.w, im.h) == (size, size), (nm, im.w, im.h)
        put("flats", nm, im.png())
    for kind, lk, time in sorted(L.sprites):
        im, grab = mod(lk).SPRITES[kind](time)
        put("sprites", f"{SPRITES[kind]['letters']}{frame_of(lk, time)}0", im.png(grab=grab))
