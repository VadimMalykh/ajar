"""MAP22's looks, the art's shared part (the map's side is tools/look22.py). MAP22 is one town at two times: NOW
(MAP10's square at night, a ruin) and THEN (the same plan 12288 north, forty years earlier, by day). Plain, THEN
wears NOW's aged textures by day; a look gives THEN its own surfaces: the same objects as NOW, forty years younger.
Three looks are three answers to "what day was it":

  1 "Working Day"  sober, real, in use (tools/gfx_look22_1.py)
  2 "Holiday"      (tools/gfx_look22_2.py, to be painted)
  3 "New Town"     a town just built (tools/gfx_look22_3.py, to be painted)

A look is one module, art only, that fills these tables (gfx_look22_1.py is the model):

  WALLS    {slot: painter(w, **params)}  for every slot of kind "laid" (below): w is a gfx_power.Wall, row r at the
           absolute height z0 - r, column c at x = (shift + c) % 64 along the wall: paint by absolute height and
           world position. The only parameter is F (the depot's brick: the floor of the place it stands over).
  EDGES    {slot: painter() -> Img}       the canopies' edges (kind "edge"): 64 x 16, the word as the slot says.
  FLATS    {slot: painter() -> Img}       64 square.
  PICTURES {kind: painter(p, spec)}       p is the wall the picture hangs on, already painted (in the look of the
           place it hangs in) and doubled: a picture is drawn at twice the resolution (p.w = 2 * its width, p.z0
           = 2 * the height of its top, every height in half units; TEXTURES scales it back: 64 wide on the wall).
           spec: "w" its width, "words" (WORDS[kind]); draw the words given, in the look's hand.
  SPRITES  {kind: painter() -> (Img, grab)}  the decor things THEN (transparent ground; grab: the foot's middle).
  SKY      painter(base) -> Img            THEN's sky, 1024 x 256; base is AJ22SKY (gfx_dayreturn.sky_image()).
  BUS      None, or painter(im, livery, part, seed) over each piece of the new buses as gfx_dayreturn draws them
           (livery "E" the 10, "F" the 20; part "side", "end", "front", "back", or "top": the piece over a door,
           before its route plate goes on, so that the plates keep their words). None: the buses as built.

Some slots are drawn here from a look's walls (kind "on"): the timetable, the brass door's skin and the fitters'
tag keep what gfx_dayreturn draws on them; only the wall under them is the look's.

Names: walls AJJ<look><slot><v> (v: the slot's variant, by its parameters), flats AJJ<look><slot>, pictures
AJJ<look>P<nn> (the image itself is patches/AJJ<look>P<nn>H.png, twice the size, scaled by textures.txt), the sky
AJJ<look>SKY, the buses' pieces AJJ<look> + their names less AJ (AJJ2EUS1: look 2's AJEUS1), decor sprites AJJT
(tub), AJJB (bin), AJJS (stand), AJJK (kit), frame A, B, C for looks 1, 2, 3. Only what the build uses is painted.
A look missing (no gfx_look22_<n>.py yet) is drawn with look 1's art under its own names (said in the build).

To add a look: write tools/gfx_look22_<n>.py with the tables above, then
    AJAR_QUICK=1 AJAR_TOWN=<n> AJAR_OUT=build/look<n>.pk3 ./build.sh
    tools/look22_compare.py build/plain.pk3 build/look<n>.pk3
    tools/board22_shots.sh <n> build/look<n>.pk3
Nothing in the map's side (tools/look22.py) changes.

Rules for every look: THEN is the same objects as NOW, younger: the fence's panels, the museum's bricks, the
shelter's ribbed sheet stay what they are (gfx_square's drawing is there to be reused with its ageing off); nothing
in the doors' colours where it could be taken for a door; English capitals on every sign (Russian stays on the bus).
"""
import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from gfx import Img                                                     # noqa: E402
from gfx_power import Wall, h32, mix, shade, text_width                  # noqa: E402,F401  (and the letters)

NAMES = {1: "Working Day", 2: "Holiday", 3: "New Town"}
LOOKS = (1, 2, 3)

# --- the wall slots. kind "laid": a look's painter, laid by world position at absolute heights (H and z0 found by
# the map from where the texture is shown); "edge": a canopy's edge, 64 x 16, laid as the plain one was (exact, its
# row 0 at 144); "on": drawn here (`on`, gfx_dayreturn) on the look's wall `base` painted at `size`, its row 0 at z0
# (laid as the plain one was). `was`: the plain textures the slot takes the place of, THEN. ------------------------
SLOTS = {
    # square
    "QF": dict(group="square", kind="laid", was=("AJQF", "AJQFA", "AJQFB"),
               what="the fence: cast concrete panels with lozenges, on their blocks, 0..144 (THEN every panel whole)"),
    "MS": dict(group="square", kind="laid", was=("AJQM", "AJQMP"),
               what="the museum's side of the square: terracotta between a stone cornice and foot, 0..144 (its "
                    "porch's part too)"),
    "MW": dict(group="square", kind="laid", was=("AJQMA",),
               what="the museum's side with a window in it, columns 14..50 (laid from a multiple of 64)"),
    "BE": dict(group="square", kind="laid", was=("AJQBE",), what="a bench's side, 0..16"),
    "MF": dict(group="square", kind="edge", was=("AJQMF",), word="MUSEUM", what="the museum's canopy's edge"),
    # stop
    "SS": dict(group="stop", kind="laid", was=("AJQS",), what="the shelter: ribbed sheet steel, 0..128"),
    "KS": dict(group="stop", kind="laid", was=("AJQK",),
               what="the kiosk's front, 0..128: sheet steel, the counter 36..94 shut (THEN shut: a shutter down)"),
    "SF": dict(group="stop", kind="edge", was=("AJQSF",), word="BUS STOP", what="the shelter's canopy's edge, with "
                                                                                "the stop's sign"),
    "KF": dict(group="stop", kind="edge", was=("AJQKF",), word="PRESS", what="the kiosk's canopy's edge"),
    "TT": dict(group="stop", kind="on", was=("AJ22TT",), base="SS", size=(64, 128), z0=128, on="timetable_on",
               what="the shelter's piece with the stop's sign and the timetable (gfx_dayreturn's, on the look's steel)"),
    "SD": dict(group="stop", kind="on", was=("AJ22D34",), base="SS", size=(64, 128), z0=128, on="brass_door_on",
               what="the shelter's brass door (gfx_dayreturn's leaf, locks and LINE 6 plate on the look's steel)"),
    # depot
    "DB": dict(group="depot", kind="laid", was=("AJQB",), F=True,
               what="the depot's brick (F: the floor of the place: 48 in the depot, 0 the lane's side), 0..512"),
    "BW": dict(group="depot", kind="laid", was=("AJWOOD",), what="the fitters' bench's (and the depot's other "
                                                                  "bench's) front, 40 or 48 high"),
    "DF": dict(group="depot", kind="edge", was=("AJQDF",), word="DEPOT", what="the depot's gate's canopy's edge"),
    "DP": dict(group="depot", kind="on", was=("AJ22P4",), base="DB", params=dict(F=48), size=(128, 512), z0=560,
               on="fitters_tag_on", what="the fitters' tag over the clocked door (gfx_dayreturn's card, on the "
                                         "look's brick; laid from the floor)"),
    # the peace's long causes (PLAN.md, "MAP22: the second version of the peace"): gfx_dayreturn's drawings on the
    # look's fence (the posts at the stops) and brick (the depot's post, the bus gate's lever), laid from the top
    "FQ": dict(group="square", kind="on", was=("AJ22FQ",), base="QF", size=(64, 144), z0=144, on="first_aid_fence_on",
               what="a first-aid post's shutter box and its plate FIRST AID, on the fence"),
    "HQ": dict(group="square", kind="on", was=("AJ22HQ",), base="QF", size=(64, 144), z0=144, on="handle_fence_on",
               what="a first-aid post's handle, on the fence"),
    "FD": dict(group="depot", kind="on", was=("AJ22FD",), base="DB", params=dict(F=48), size=(64, 512), z0=512,
               on="first_aid_brick_on", what="the depot's first-aid post's shutter box and plate, on the brick"),
    "HD": dict(group="depot", kind="on", was=("AJ22HD",), base="DB", params=dict(F=48), size=(64, 512), z0=512,
               on="handle_brick_on", what="the depot's first-aid post's handle, on the brick"),
    "GL": dict(group="depot", kind="on", was=("AJ22GL",), base="DB", params=dict(F=48), size=(64, 512), z0=512,
               on="gate_lever_on", what="the bus gate's lever, on the brick"),
    # the kiosk's shutter (PLAN.md, "MAP22: the kiosk's shutter, a long cause that opens a secret"): its handle, the
    # gate's lever with the plate KIOSK, on the fence beside the canopy
    "KL": dict(group="square", kind="on", was=("AJ22KL",), base="QF", size=(64, 144), z0=144, on="kiosk_lever_fence_on",
               what="the kiosk's shutter's handle (the gate's lever, the plate KIOSK), on the fence"),
}

FLATS = {
    "AS": dict(group="square", was="AJQAS", what="asphalt (the square, the lane, the other stop)"),
    "PV": dict(group="square", was="AJQPV", what="paving slabs (the stops' strips, the shelter)"),
    "BE": dict(group="square", was="AJQBE", what="a bench's top: slats"),
    "SC": dict(group="stop", was="AJQSC", what="under a canopy (the shelter's, the kiosk's)"),
    "OC": dict(group="depot", was="AJQOC", what="the depot's floor"),
    "RF": dict(group="depot", was="AJQRF", what="a parked bus's roof, from above"),
    "BW": dict(group="depot", was="AJWOOD", what="a bench's top (the depot's)"),
}

# --- the pictures: their words (every look writes these, in its own hand); where they hang is tools/look22.py ---
WORDS = {
    "notice": ("THE INSTITUTE", "NOTICE", "LINE 6 CLOSED", "TOMORROW", "FROM A QUARTER TO"),
    "bill": ("THE OPERA", "TONIGHT AT 7"),
    "museum": ("MUSEUM", "NATURAL HISTORY", "OPEN DAILY", "10 TO 5"),
    "planet": ("PLANETARIUM", "THE NIGHT SKY", "DAILY AT 6"),
    "hotel": ("STAY AT THE", "GRAND HOTEL", "LINE 1", "TO THE DOOR"),   # an advert: the hotel is a ride away
    "paper": ("THE 14TH", "THE INSTITUTE: TOMORROW"),        # the date, the headline (the masthead: bars)
    "nosmoke": ("NO SMOKING",),
    "bays": ("BAY 1", "10", "BAY 2", "20"),                   # two rows (bay, line), and two empty rows under them
}
PICTURES = {
    "notice": "a notice on the fence (paper on the wall, about 44 to 52 wide, 64 to 88 high, its foot about 40 up)",
    "bill": "a playbill on the fence", "museum": "the museum's bill on the fence",
    "planet": "the planetarium's bill on the fence", "hotel": "the hotel's bill on the fence",
    "paper": "on the kiosk's shut front: a glazed board with the day's paper (masthead as bars, THE 14TH readable, "
             "the headline)",
    "nosmoke": "a plate on the depot's brick", "bays": "the depot's bay board (128 wide)",
}
POSTER = dict(foot=40, w=48, h=80)                          # a poster's size and its foot over the ground (units)

# --- the decor things THEN (src/zscript/town.zs; DoomEdNums in mapinfo.txt) --------------------------------------
SPRITES = {
    "tub": dict(letters="AJJT", ednum=20220, what="something planted (between the benches, by the museum's door)"),
    "bin": dict(letters="AJJB", ednum=20221, what="a litter bin (at the benches' outer ends)"),
    "stand": dict(letters="AJJS", ednum=20222, what="a tall thing on a post, one at each stop"),
    "kit": dict(letters="AJJK", ednum=20223, what="the depot's: by the fitters' bench and in the west half"),
}


# === shared helpers ==========================================================================================
def frame_of(look):
    """The sprite frame of a look (town.zs: AjarTownDecor)."""
    return "ABC"[look - 1]


# a narrow face, 3 x 5, for the small print of a picture (4 to a letter)
NARROW = {
    "A": "010101111101101", "B": "110101110101110", "C": "011100100100011", "D": "110101101101110",
    "E": "111100110100111", "F": "111100110100100", "G": "011100101101011", "H": "101101111101101",
    "I": "111010010010111", "J": "001001001101010", "K": "101101110101101", "L": "100100100100111",
    "M": "101111111101101", "N": "110101101101101", "O": "010101101101010", "P": "110101110100100",
    "Q": "010101101110011", "R": "110101110101101", "S": "011100010001110", "T": "111010010010010",
    "U": "101101101101111", "V": "101101101101010", "W": "101101111111101", "X": "101101010101101",
    "Y": "101101010010010", "Z": "111001010100111", "0": "111101101101111", "1": "010110010010111",
    "2": "110001010100111", "3": "110001010001110", "4": "101101111001001", "5": "111100110001110",
    "6": "011100111101111", "7": "111001010010010", "8": "111101111101111", "9": "111101111001110",
    ".": "000000000000010", ",": "000000000010100", ":": "000010000010000", "/": "001001010100100",
    "-": "000000111000000", "'": "010010000000000", " ": "000000000000000",
}


def narrow_width(s, k=1):
    return len(s) * 4 * k - k


def narrow(w, s, c, ztop, col, k=1):
    """s in the narrow face, its top left at column c, height ztop; each dot k square."""
    for n, ch in enumerate(s):
        g = NARROW[ch]
        for j in range(5):
            for i in range(3):
                if g[j * 3 + i] == "1":
                    w.rect(c + (n * 4 + i) * k, ztop - j * k, c + (n * 4 + i + 1) * k, ztop - (j + 1) * k, col)


def narrow_centre(w, s, cx, ztop, col, k=1):
    narrow(w, s, cx - narrow_width(s, k) // 2, ztop, col, k)


def wide_centre(w, s, cx, ztop, col, k=1):
    """s in the game's 5 x 5 face, centred on column cx."""
    w.centre(s, cx, ztop, col, k)


def from_img(w, im, ztop):
    """Lay the image `im` (64 wide or its period) on the wall, its row 0 at the height ztop and repeating down."""
    def fn(x, z):
        r = int(ztop - z) % im.h
        p = im.px[r * im.w + x % im.w]
        return (p[0], p[1], p[2])
    w.fill(w.z0, w.bot, fn)


def sprite_img(wd, ht):
    return Img(wd, ht, (0, 0, 0, 0))


# === the dispatcher ===========================================================================================
def module(n):
    """The look's painters: gfx_look22_<n>; a look not yet painted falls back to look 1's (said in the build)."""
    try:
        return importlib.import_module(f"gfx_look22_{n}")
    except ImportError:
        print(f"MAP22's look {n} ({NAMES.get(n, '?')}) is not painted yet: look 1's art under its names")
        return importlib.import_module("gfx_look22_1")


def has_bus(n):
    """True if look n paints over the new buses (its BUS)."""
    return getattr(module(n), "BUS", None) is not None


def wall_image(look, spec, w=None, H=None, z0=None, shift=0):
    """The wall texture of `spec` (a "laid" slot and its parameters), or a piece of it w wide (a picture's wall)."""
    out = Wall(w or 64, H or spec["H"], spec["z0"] if z0 is None else z0, shift, 64)
    look.WALLS[spec["slot"]](out, **spec["params"])
    return out


def on_image(look, slot, up=False):
    """A slot of kind "on": gfx_dayreturn's drawing on the look's wall. `up`: a handle's twin, thrown
    (gfx_dayreturn.THROWN)."""
    import gfx_dayreturn
    s = SLOTS[slot]
    wd, ht = s["size"]
    w = Wall(wd, ht, s["z0"], 0, 64)
    look.WALLS[s["base"]](w, **s.get("params", {}))
    return (gfx_dayreturn.THROWN[s["on"]] if up else getattr(gfx_dayreturn, s["on"]))(w.im)


def double(w):
    """A Wall twice the size of `w`, its pixels doubled; heights in half units."""
    d = Wall(w.w * 2, w.H * 2, w.z0 * 2, w.shift * 2, w.period * 2)
    for r in range(d.H):
        src = w.im.px[(r // 2) * w.w:(r // 2 + 1) * w.w]
        d.im.px[r * d.w:(r + 1) * d.w] = [list(src[c // 2]) for c in range(d.w)]
    return d


def picture(look, spec, base_look):
    """A picture painted by `look` over its wall (spec["basespec"]) painted by `base_look`, at twice the size."""
    b = spec["basespec"]
    w = wall_image(base_look, b, spec["w"], spec["H"], spec["z0"], spec["shift"])
    p = double(w)
    look.PICTURES[spec["pic"]](p, dict(spec, words=WORDS[spec["pic"]]))
    return p


def make(out, S):
    """The textures, pictures, flats, sky and sprites MAP22's map (tools/map_dayreturn.py, `S`) asks for in its look
    (tools/look22.py, Look); nothing when the build has no look."""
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
    defs = []
    for nm, spec in L.tex.items():
        lk = mod(spec["look"])
        if spec["kind"] == "laid":
            put("textures", nm, wall_image(lk, spec).im.png())
        elif spec["kind"] == "edge":
            im = lk.EDGES[spec["slot"]]()
            assert (im.w, im.h) == (64, 16), (nm, im.w, im.h)
            put("textures", nm, im.png())
        elif spec["kind"] == "on":
            put("textures", nm, on_image(lk, spec["slot"]).png())
            import gfx_dayreturn
            if SLOTS[spec["slot"]]["on"] in gfx_dayreturn.THROWN:      # a handle: its twin thrown, NAME + U (then.zs)
                put("textures", nm + "U", on_image(lk, spec["slot"], up=True).png())
                gfx_dayreturn.thrown(nm)
        else:                                               # a picture: twice the size, scaled back by textures.txt
            p = picture(lk, dict(spec, **spec["params"]), mod(spec["basespec"]["look"]))
            put("patches", nm + "H", p.im.png())
            defs.append(f'WallTexture "{nm}", {p.w}, {p.H}\n{{\n\tXScale 2.0\n\tYScale 2.0\n\tPatch "{nm}H", 0, 0\n}}\n')
    for nm, (k, slot) in sorted(L.flats.items()):
        im = mod(k).FLATS[slot]()
        assert (im.w, im.h) == (64, 64), (nm, im.w, im.h)
        put("flats", nm, im.png())
    if L.sky_name:
        import gfx_dayreturn
        im = mod(L.looks["sky"]).SKY(gfx_dayreturn.sky_image())
        assert (im.w, im.h) == (1024, 256), (im.w, im.h)
        put("textures", L.sky_name, im.png())
    if L.bus_names:
        import gfx_dayreturn
        k = L.looks["buses"]
        made = {}
        for livery in gfx_dayreturn.LIVERIES:
            gfx_dayreturn.bus(made, *livery, hook=mod(k).BUS, prefix=f"AJJ{k}")
        for nm in sorted(L.bus_names):
            out[f"textures/{nm}.png"] = made[f"textures/{nm}.png"]
    for kind in sorted(L.sprites):
        k = L.looks["things"]
        im, grab = mod(k).SPRITES[kind]()
        put("sprites", f"{SPRITES[kind]['letters']}{frame_of(k)}0", im.png(grab=grab))
    if defs:
        old = out.get("textures.txt", b"")
        old = old if isinstance(old, bytes) else old.encode()
        out["textures.txt"] = old + ("\n// MAP22's look (tools/gfx_look22.py): its pictures, drawn at twice the size\n"
                                     + "\n".join(defs)).encode()
