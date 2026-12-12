"""MAP30 AFTER's own look (the look board of task map30-after-look, 2026-12-12; Vadim playing the High Street AFTER:
"Also I think we'd discussed that AFTER it should be (at least partly) in doom wear? Now it's just city as in any other
time"). As built AFTER wears NOW's walls at AFTER's light, and only a taken stretch (map_asyouwere.TAKEN) Doom's. Here
AFTER gets a look of its own that holds everywhere AFTER in the town, taken or not, the square too; taken stays a second
state on top of it. The principle is the old hall's (tools/ajarend.py ruin(), tools/gfx_oldhall.py): at the first look
Doom's, at the second the town.

THE SWITCH, AJAR_AFTER30 (read here; map_asyouwere calls apply() at its end, gfx.make_all calls gfx_after30.make):
  unset or 0   AFTER as built: nothing here is applied, nothing drawn (the package byte for byte main's)
  1 "Left standing"   the town's own pictures eighty years abandoned under Doom (AJ30A*: each made from the town's own
               picture, tools/gfx_after30.py): fronts dulled, soot, damp streaks with tide lines down from sills and
               cornices, panes dark, broken or boarded, plaster fallen to the brick, cracks, signs faded; at some bays an
               irregular break into Doom's stone (a composite over STONE2, as the old hall's AJ30HX), the roadway and
               pavements broken into Doom's rock (RROCK09) in patches. Taken: the stretch's table as built.
  2 "Half taken"   the ground and every ground storey Doom's (AJ30B*: the roadway, pavements and kerbs in Doom's flats;
               the fronts' ground storeys Doom's stone, metal and wood with Doom's doors and lights, joined to look 1's
               upper storeys along a ragged line; the fence round the square Doom's), the upper storeys look 1's. Taken:
               the stretch's table as built.
  3 "Doom's town"   every building its own Doom front (AJ30C*: composites of the IWAD's textures the size of the town's
               picture, Doom's windows and doors where the town's stood; BUILDING3, by the town's names), the town's own
               only in what names the place (the bus, the shelter, its plan and route board, the Palace's sign and
               canopy, the market's clock, the frames and doors). Taken: hell's wear by part (HELL), so that a taken
               stretch still differs at a glance.

HOW IT IS APPLIED (apply(), by name, after the whole map is made: no geometry code is touched):
  * the sectors of the town AFTER (town_sectors(): every sector of the copy AFTER in the town's box, not the old hall,
    the rooms X1..X3, limbo or LOOP's places) wear the look's names: their flats renamed in place; every face of a line
    renamed by a line hook by the sector that face belongs to (a middle by its own side's sector, an upper or lower by
    the other side's, as leak.zs swaps them);
  * a picture made wider than the town's (64 wide: a front 512, a wall 256: no damage repeats every 64) is laid by its
    place on the wall (its column from the world coordinate along the wall, keeping the town picture's own phase), so
    that it runs on unbroken from one piece of wall to the next;
  * the taken looks (user_look "name=Doom's name", leak.zs) are rewritten by the names AFTER now wears: look 1 and 2
    each pair "town name=Doom's" becomes "AFTER's name=Doom's" (the stretch's table as built); look 3 "AFTER's
    name=hell's" by the town name's part (PARTS: map_asyouwere.TOWN_PARTS and the street's parts of taken()). The check
    that every name of the south ground has a part (map_asyouwere.doom_name) runs on the town's names before, and
    check_looks() here: every name a sector of a region wears that its look swapped is still swapped, by its new name,
    and no new name is swapped two ways;
  * Doom's things AFTER (DECOR: the IWAD's own actors): its torches where the town's lamps stood, and a few of its dead
    where a street has a wall, a roof or a post for them (hanging bodies under the arcade's, the archway's, the foyer's
    and the market hall's roofs, an impaled body, a head on a stick, a pile of skulls, pools of blood);
  * the IWAD's names the map now shows by name added to MAP30's PrecacheTextures (MAPINFO, build.py's edit).
"""
import os

LOOK = int(os.environ.get("AJAR_AFTER30") or 0)
assert LOOK in (0, 1, 2, 3), f"AJAR_AFTER30={LOOK}: 0 (as built), 1, 2 or 3"

# --- the names ---------------------------------------------------------------------------------------------------------
# what AFTER's town shows (task map30-after-look's inventory of the copy AFTER) and what each is, for the pictures
# (tools/gfx_after30.py): kind by name. front: a building's front with panes (64 wide: drawn 512 wide); stone: a front
# of stone or brick with no panes (512); render: a rendered or painted front (512); back: the lane's house backs (512);
# wall: a room's wall (64 wide: 256); fence: the square's fence and its bills (256); sign: a name or sign (faded, its
# own size); trim: a small piece (its own size); masked: an iron gate or grille (alpha kept, rusted); flat: a floor or
# ceiling (64: drawn 256); street: the open ground's flats (256, broken into Doom's rock in patches)
KIND = {}
for _k, _names in dict(
        front="AJ8XS AJ9XS AJ8Y3 AJ9Y1 AJ9YB1 AJ8K3 AJ29W1 AJ29W2 AJ29QW AJ29LB",
        stone="AJ29SF AJ4Y1W AJ29VD AJ29VP AJ29VB AJ22GPN AJ29LC AJ29MW AJ29CB",
        render="AJ29CF AJ29LW",
        back="AJ29LD AJ29LX AJ29LY",
        wall="AJYB3 AJYF3 AJYG3 AJYW3 AJXW2 AJ4G1 AJ29R3 AJ9YP1 AJQB",
        fence="AJQF AJQFA AJQFB",
        sign="AJ29CN AJ29RN AJ29MF AJ29S2 AJ29NB AJ29BL AJ29R1 AJ29R2 AJ29CD AJHDOR AJ22FS AJ29EX AJYPB3 AJYPD3 "
             "AJYR03 AJYBO3 AJ29RA AJ29MA",
        trim="AJ28DKB AJ29BK AJ29FT AJ29HC AJ29IC AJ29KC AJ29PJ AJ29PK AJ29PN AJ29TB AJ29TS AJ29TT AJ29WS AJYCS3 "
             "AJYSB3 AJYSP3 AJYSS3 AJ28DBN AJ29FB AJ29FG AJ29FS AJQDF",
        masked="AJ8XG AJ29VG AJ29GL AJ29MG AJ22GSN",
        flat="AJ29GF AJ29RF AJ29BJ AJ29FU AJ29HD AJ29TP AJ29TQ AJ29WT AJYBC3 AJYBF3 AJYFC3 AJYFF3 AJYFL3 AJYHC3 "
             "AJYHF3 AJYRG3 AJYSF3 AJYTT3 AJQSC AJQBE AJ28DBL AJXG2 AJXC2",
        street="AJQPV AJQAS AJ4F1").items():
    for _n in _names.split():
        assert _n not in KIND, _n
        KIND[_n] = _k
# pictures not 64 wide (kept at their own width; tools/gfx_after30.py checks this list against the pictures)
NOT64 = {"AJ29MF": 672, "AJ29CN": 256, "AJ29RA": 128, "AJ29RN": 128, "AJ29VG": 192, "AJ29NB": 80, "AJ29IC": 16,
         "AJ29FB": 48, "AJ29FG": 48, "AJ29FS": 28, "AJYBO3": 128, "AJYR03": 256, "AJYHC3": 128, "AJYHF3": 128}
FLATS = {n for n, k in KIND.items() if k in ("flat", "street")}
WIDTH1 = {"front": 512, "stone": 512, "render": 512, "back": 512, "wall": 256, "fence": 256, "flat": 256, "street": 256}
CODES = {"AJ9YB1": "9YB", "AJ9YP1": "9YP", "AJ4Y1W": "4YW", "AJ28DKB": "DKB", "AJ28DBN": "DBN", "AJ28DBL": "DBL",
         "AJ22GPN": "GPN", "AJ22GSN": "GSN", "AJ22FS": "2FS", "AJHDOR": "HDR"}


def code(n):
    """The three letters of a town name in AFTER's new names (AJ30A<code> look 1, ...)."""
    if n in CODES:
        c = CODES[n]
    elif n.startswith("AJ29"):
        c = n[4:]
    elif n.startswith("AJY") and n.endswith("3"):
        c = "Y" + n[3:-1]
    else:
        c = n[2:]
    assert 1 <= len(c) <= 3, (n, c)
    return c


assert len({code(n) for n in KIND}) == len(KIND), "two town names with one code"


def width1(n):
    """The width of look 1's picture of town name n."""
    return NOT64.get(n) or WIDTH1.get(KIND[n], 64)


# look 1: every name of KIND aged (AJ30A<code>); composites over Doom's (BREAK1) where a break or the rock shows
NAMES1 = {n: f"AJ30A{code(n)}" for n in KIND}
BREAK1 = {"AJ8XS": "STONE2", "AJ9XS": "STONE2", "AJ8Y3": "STONE2", "AJ9Y1": "STONE2", "AJ4Y1W": "STONE2",
          "AJ29SF": "STONE2", "AJ29QW": "STONE2", "AJ29LB": "STONE2", "AJ29LC": "STONE2", "AJ29CF": "STONE2",
          "AJ29MF": "STONE2", "AJ29VD": "STONE2", "AJ8K3": "STONE2",
          "AJQPV": "RROCK09", "AJQAS": "RROCK09", "AJ4F1": "RROCK09"}

# look 2: the ground Doom's. Flats and small pieces at the ground by the IWAD's names (GROUND2); every picture that
# stands on the ground and reaches higher a composite (AJ30B<code>): Doom's ground storey (BAND2's material, its doors
# and lights) under look 1's picture cut along a ragged line (patch AJ30F<code>); the rest look 1's
GROUND2 = {"AJQPV": "MFLR8_1", "AJQAS": "FLAT10", "AJ4F1": "FLAT5_7", "AJ28DKB": "STEPTOP", "AJQSC": "CEIL5_2",
           "AJ28DBL": "FLAT5_7", "AJ29RF": "FLOOR0_6", "AJYBF3": "FLOOR4_1", "AJYFF3": "FLOOR4_1", "AJYHF3": "FLAT5_5",
           "AJYSF3": "FLOOR4_1", "AJYRG3": "FLAT5_5", "AJYTT3": "FLOOR4_1", "AJ29BJ": "FLOOR0_6", "AJ29FU": "FLOOR0_6",
           "AJ29HD": "FLOOR0_6", "AJ29WT": "FLOOR0_6", "AJXG2": "FLOOR0_6", "AJQBE": "CEIL5_2",
           "AJ29TB": "WOOD9", "AJ29TS": "WOOD9", "AJ29TT": "WOOD9", "AJYSP3": "STEP4", "AJYSS3": "STEP4",
           "AJYSB3": "WOOD12", "AJYCS3": "WOOD12", "AJ29R1": "BRNSMAL2", "AJ29R2": "DOOR3", "AJ29R3": "SUPPORT3",
           "AJ29RA": "MIDGRATE", "AJ9YP1": "METAL2", "AJHDOR": "DOOR1", "AJ29CD": "DOOR3", "AJ29EX": "DOOR3",
           "AJ22FS": "DOOR1", "AJ4G1": "BRONZE1", "AJYW3": "WOODMET1", "AJYF3": "WOOD12", "AJYB3": "WOODMET1",
           "AJYPB3": "WOOD12", "AJYPD3": "DOOR1", "AJYBO3": "BRNSMAL2", "AJ29FB": "METAL", "AJ29FG": "METAL",
           "AJ29FS": "METAL", "AJ29BK": "METAL", "AJ29FT": "METAL", "AJ29KC": "METAL", "AJ29HC": "METAL",
           "AJXW2": "BIGBRIK1", "AJQB": "BIGBRIK2", "AJ29PJ": "METAL2", "AJ29PK": "METAL2", "AJ29PN": "METAL2",
           "AJ29WS": "METAL", "AJ28DBN": "METAL", "AJ29NB": "WOOD12", "AJ29BL": "WOOD12"}
# a picture whose foot is the ground and which reaches over the ground storey: Doom's material under it (BAND2), the
# row of its foot (the street's fronts top-pegged at the sky's 512: row 512 is the roadway, 504 the pavement), what
# else stands in its ground storey (doors, lights: tools/gfx_after30.py)
BAND2 = {"AJ8XS": ("STARTAN3", 504), "AJ9XS": ("BROWN96", 504), "AJ8Y3": ("BRONZE1", 504), "AJ9Y1": ("TEKWALL4", 504),
         "AJ9YB1": ("TEKWALL4", 504), "AJ8K3": ("BIGBRIK2", 504), "AJ29W1": ("BRONZE1", 504),
         "AJ29W2": ("BRONZE1", 504), "AJ29SF": ("BIGBRIK2", 504), "AJ4Y1W": ("BROWN1", 504),
         "AJ29LB": ("BROWN96", 512), "AJ29LC": ("BROWN96", 512), "AJ29LD": ("BROWN96", 512),
         "AJ29LW": ("BROWN96", 512), "AJ29LX": ("BROWN96", 512), "AJ29LY": ("BROWN96", 512),
         "AJ29CF": ("STARTAN3", 504), "AJ29CN": ("STARTAN3", 504), "AJ29MF": ("BIGBRIK1", 504),
         "AJ29VD": ("BIGBRIK2", 384), "AJ29VP": ("BIGBRIK2", 384), "AJ29VB": ("BIGBRIK2", 384),
         "AJ29MW": ("BIGBRIK1", 256), "AJ29CB": ("METAL2", 256), "AJYG3": ("WOOD12", 288)}
# the fence round the square, its bills and the pier: Doom's all over
FENCE2 = {"AJQF": "BROWNHUG", "AJQFA": "BROWNHUG", "AJQFB": "BROWNHUG", "AJ22GPN": "BIGBRIK2", "AJ22GSN": "MIDBARS3",
          "AJ29GL": "MIDBARS3", "AJ29MG": "MIDBARS3", "AJ8XG": "MIDBARS3", "AJ29VG": "MIDGRATE"}
# a piece of the ground storey all Doom's: its material and what stands in it (a door at its foot, or a window)
FULL2 = {"AJ29R1": ("STARTAN3", "window"), "AJ29R2": ("STARTAN3", "door"), "AJHDOR": ("BROWN1", "door"),
         "AJ29CD": ("METAL2", "door"), "AJ29EX": ("BROWN1", "door"), "AJ22FS": ("BROWN1", "door"),
         "AJYPD3": ("WOOD12", "door")}
for _n in FULL2:
    GROUND2.pop(_n, None)
NAMES2 = {n: (f"AJ30B{code(n)}" if n in BAND2 or n in FULL2 else GROUND2.get(n) or FENCE2.get(n) or NAMES1[n])
          for n in KIND}

# look 3: Doom's town, building by building: each building's material, its windows' and doors' Doom textures
# (tools/gfx_after30.py lays them where the town's picture has its panes and doors); flats and pieces by name
BUILDING3 = {
    # town name: (material, window, door)        the buildings
    "AJ8XS": ("BRICK7", "MODWALL3", "DOOR3"),      # the west houses (MAP08's)
    "AJ9XS": ("BSTONE1", "MODWALL3", "DOOR1"),     # the east houses (MAP09's)
    "AJ8Y3": ("BRONZE1", "BRWINDOW", "BIGDOOR2"),  # the department store
    "AJ29W1": ("BRONZE1", "BRWINDOW", "BIGDOOR2"),  # ... its windows
    "AJ29W2": ("BRONZE1", "BRWINDOW", "BIGDOOR2"),
    "AJ9Y1": ("TEKWALL4", "COMPBLUE", "BIGDOOR6"),  # the telephone exchange: Doom's tech
    "AJ9YB1": ("TEKWALL4", "COMPBLUE", "BIGDOOR6"),
    "AJ8K3": ("BIGBRIK2", "MODWALL3", "DOOR3"),
    "AJ4Y1W": ("BROWN1", "MODWALL3", "DOOR3"),     # MAP04's houses
    "AJ29SF": ("MARBLE1", None, None),             # the safe deposit: marble
    "AJ29QW": ("BRICK10", "MODWALL3", None),       # the houses round the square
    "AJ29LB": ("BROWN96", "MODWALL3", None),       # the lane's backs
    "AJ29LC": ("BROWN96", None, None),
    "AJ29LD": ("BROWN96", None, "DOOR1"),
    "AJ29LY": ("BROWN96", None, "WOOD9"),
    "AJ29LX": ("STONE3", None, "WOOD9"),
    "AJ29LW": ("STONE3", None, None),
    "AJ29CF": ("MARBGRAY", None, None),            # the Palace's front round its sign (the sign, AJ29CN, its own)
    "AJ29MF": ("BIGBRIK1", "MODWALL3", None),      # the market hall
    "AJ29MW": ("BIGBRIK1", None, None),
    "AJ29CB": ("METAL2", None, None),
    "AJ29VD": ("STONE", None, None),               # the viaduct
    "AJ29VP": ("STONE", None, None),
    "AJ29VB": ("STONE", None, None),
    "AJYG3": ("WOOD12", None, None),               # the auditorium
}
PIECES3 = {"AJQPV": "FLOOR0_6", "AJQAS": "FLAT10", "AJ4F1": "FLAT1_2", "AJ28DKB": "STEPTOP", "AJQSC": "CEIL3_1",
           "AJ28DBL": "FLOOR0_6", "AJQF": "BROWNHUG", "AJQFA": "BROWNHUG", "AJQFB": "BROWNHUG",
           "AJ22GPN": "BIGBRIK2", "AJ29GF": "CEIL3_1", "AJQBE": "CEIL5_2", "AJQB": "BIGBRIK2"}
KEEP3 = {"AJ29CN", "AJ29RN", "AJ29MA"}        # what names the place: the Palace's sign, the arcade's name (and its clock
                                              # and the frames, the bus and the shelter, which are not in KIND at all)


def names3():
    out = {}
    for n in KIND:
        if n in KEEP3:
            out[n] = n
        elif n in PIECES3:
            out[n] = PIECES3[n]
        elif n in BUILDING3 or n in FULL2:
            out[n] = f"AJ30C{code(n)}"
        elif n in GROUND2:
            out[n] = GROUND2[n]
        elif n in FENCE2:
            out[n] = FENCE2[n]
        elif KIND[n] in ("flat", "street"):
            out[n] = "FLOOR4_1"
        else:
            out[n] = "METAL"
    return out


NAMES3 = names3()
# taken in look 3: hell's wear by part (map_asyouwere's parts)
HELL = dict(wall="SP_ROCK1", window="MARBFACE", door="SKINEDGE", facade="MARBLOD1", bars="MIDGRATE", trim="SKSNAKE2",
            slabs="RROCK05", ground="LAVA1", soffit="RROCK03", fence="SKINSCAB", sign="FIREBLU1")

NAMES = {1: NAMES1, 2: NAMES2, 3: NAMES3}.get(LOOK, {})


def wide():
    """{AFTER's name: its width} for the names laid by their place (drawn wider than the town's 64)."""
    if LOOK == 1:
        return {NAMES1[n]: width1(n) for n in KIND if n not in NOT64 and width1(n) > 64 and n not in FLATS}
    if LOOK == 2:
        return {NAMES2[n]: width1(n) for n in KIND if NAMES2[n].startswith("AJ30") and n not in NOT64
                and width1(n) > 64 and n not in FLATS}
    return {}


def iwad_names():
    """The IWAD's names AFTER's look shows by name (PrecacheTextures)."""
    out = {v for v in NAMES.values() if not v.startswith("AJ")}
    if LOOK == 3:
        out |= set(HELL.values())
    return out


# --- Doom's things AFTER (NOW's coordinates; tools: editor numbers of the IWAD's actors) -------------------------------
STREET_LAMPS = ((2072, -420), (2072, -880), (2072, -1360), (2072, -1840), (2072, -2320), (2072, -2800),
                (2376, -640), (2376, -1200), (2376, -1440), (2376, -2000), (2376, -2462))     # map_asyouwere.street()'s
RED_TORCH, BLUE_TORCH, SHORT_RED = 46, 44, 57
DEAD = (                                        # (x, y, editor number): where a wall, a roof or a post holds them
    (1792, -1536, 59), (1680, -1504, 62),       # the arcade (roof 200): two hanging, arms out and one-legged
    (2424, -1232, 63),                          # the archway (160), before its gate
    (1940, -3250, 61), (2820, -3420, 60),       # the foyer (208), the market hall (264): hanging
    (2072, -40, 25),                            # the forecourt's west corner: impaled
    (1450, -840, 27),                           # the lane by the dock's gate: a head on a stick
    (2064, -3464, 29),                          # beside the Palace's doors: a pile of skulls and candles
    (2200, -1000, 24), (2256, -1900, 80), (2180, -2700, 79), (2150, 300, 81),   # pools of blood
    (2300, -1620, 15), (1580, -3300, 10))       # a dead marine; one gibbed in the auditorium


def decor(A):
    """Doom's things in the copy AFTER: torches where the lamps stood (the street's, the south ground's, the square's,
    the lane's), its dead."""
    t, TOWN = A.t, A.TOWN
    for k, p in enumerate(STREET_LAMPS + tuple(TOWN.SOUTH_LAMPS)):
        t.after.thing(*p, RED_TORCH if k % 3 else BLUE_TORCH)
    for p in ((1696, 528), (1696, 96), TOWN.LANE_LAMPS[0], TOWN.LANE_LAMPS[2]):
        t.after.thing(*p, SHORT_RED)
    for x, y, n in DEAD:
        t.after.thing(x, y, n, angle=(x * 7 + y) % 360 // 45 * 45)


# --- the pass -------------------------------------------------------------------------------------------------------
def town_sectors(A):
    """The sectors of the town AFTER (indices): the copy AFTER in the town's box, not the old hall, the rooms, limbo or
    LOOP's places."""
    m, dy = A.m, A.t.after.dy
    out = set()
    for i, poly in enumerate(m.polys):
        xs, ys = [p[0] for p in poly], [p[1] - dy for p in poly]
        if not (min(ys) >= -4100 and max(ys) <= 1160 and min(xs) >= 900 and max(xs) <= 3300):
            continue
        cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        if 2544 <= cx <= 3840 and -2880 <= cy <= -2048:         # the old hall and the breach's squeeze
            continue
        if any(b[0] <= cx <= b[2] and b[1] <= cy <= b[3] for b in A.ROOM.values()):
            continue
        out.add(i)
    return out


def parts(A):
    """Every town name AFTER wears (NOW's) by its part, as the taken tables go (taken() and TOWN_PARTS)."""
    a = A.LOOKS[A.AFTER]
    p = dict(A.TOWN_PARTS)
    p.update({A.HOUSES_W: "wall", A.HOUSES_E: "wall", A.STORE: "wall", A.BLIND: "window", A.BLIND_SLOT: "window",
              A.EXCH: "wall", A.EXCH_WIN: "window", A.EXCH_PORCH: "wall", A.SIGN_EX: "wall", A.SHUT_DOOR: "door",
              A.YARD_FRONT: "wall", A.FACADE: "facade", A.KERB: "wall", A.DARK: "wall", a["slabs"]: "slabs",
              a["ground"]: "ground", a["soffit"]: "soffit", a["stone"]: "wall", a["fence"]: "fence",
              A.GATE_BARS: "bars", "AJTRIM": "trim", "AJTRIMF": "slabs", A.NIGHT["wall"]: "wall",
              A.NIGHT["ftex"]: "slabs", A.NIGHT["ctex"]: "soffit"})
    return p


SHARED = set()


def relook(look, P, problems):
    """A sector's look taken (its user_look) by the names AFTER now wears."""
    out, seen = [], {}
    for pair in look.split():
        a, b = pair.split("=")
        n = NAMES.get(a, a)
        if LOOK == 3 and a in NAMES and a != "F_SKY1":
            b = HELL.get(P.get(a, "wall"), HELL["wall"])
        if n in seen:
            if seen[n] != b and n.startswith("AJ"):
                problems.append(f"{n} ({a}) swapped two ways: {seen[n]} and {b}")
            elif seen[n] != b:
                SHARED.add((n, seen[n], b))     # an IWAD name two town names wear (look 2, 3): the first one's swap
            continue
        seen[n] = b
        out.append(f"{n}={b}")
    return " ".join(out)


def apply(A):
    """AFTER's look LOOK on the map A (map_asyouwere, all of it made). Returns build.py's MAPINFO edit."""
    m = A.m
    T = town_sectors(A)
    P = parts(A)
    problems = []
    for i in T:
        s = m.sectors[i]
        for k in ("ftex", "ctex"):
            s[k] = NAMES.get(s[k], s[k])
        if s["raw"].get("user_look"):
            s["raw"] = dict(s["raw"], user_look=relook(s["raw"]["user_look"], P, problems))
    assert not problems, "MAP30 AFTER's look: " + "; ".join(problems)
    W = wide()
    old = m.line_hook

    def hook(ld, sides, a, b, si, other, given):
        if old:
            old(ld, sides, a, b, si, other, given)
        for key, own, far, (p, q) in (("sidefront", si, other, (a, b)), ("sideback", other, si, (b, a))):
            if key not in ld:
                continue
            sd = sides[ld[key]]
            for part, field, owner in (("mid", "texturemiddle", own), ("top", "texturetop", far),
                                       ("bottom", "texturebottom", far)):
                v = sd.get(field)
                if not v or (owner if owner is not None else own) not in T or v not in NAMES:
                    continue
                v = sd[field] = NAMES[v]
                w = W.get(v)
                if not w:
                    continue
                if p[1] == q[1]:
                    u = p[0] if q[0] > p[0] else -p[0]
                elif p[0] == q[0]:
                    u = p[1] if q[1] > p[1] else -p[1]
                else:
                    continue
                o = sd.get("offsetx_" + part, 0.0)
                new = (o + 64 * (((u - o) // 64) % (w // 64))) % w
                sd.pop("offsetx_" + part, None)
                if new:
                    sd["offsetx_" + part] = float(new)
    m.line_hook = hook
    decor(A)
    add = sorted(iwad_names() - set(PRECACHED))
    return {PRECACHE_KEY: PRECACHE_KEY.replace("PrecacheTextures = ", "PrecacheTextures = " +
                                               "".join(f'"{n}", ' for n in add))}


# the start of MAP30's PrecacheTextures line in src/mapinfo.txt (build.py's MAPINFO edit puts the look's names first)
PRECACHE_KEY = 'PrecacheTextures = "BLAKWAL1",'
PRECACHED = ("BLAKWAL1", "BROWN1", "BROWN96", "BROWNHUG", "BRWINDOW", "BSTONE2", "CEIL3_5", "CEIL4_1", "CEIL5_1", "DOOR3",
             "FLAT1", "FLAT1_1", "FLAT5_4", "FLOOR4_8", "FLOOR5_1", "FLOOR5_2", "FLOOR6_2", "GRAY5", "METAL",
             "MIDBARS3", "MIDGRATE", "RROCK09", "SP_ROCK1", "STARTAN3", "STONE2", "STONE3", "STONE4", "TANROCK2")

# the IWAD's textures the composites lay (width, height: doom2.wad's TEXTURE1)
IWAD_SIZE = {"STONE2": (128, 128), "RROCK09": (64, 64), "STARTAN3": (128, 128), "BROWN96": (128, 128),
             "BRONZE1": (64, 128), "TEKWALL4": (128, 128), "BIGBRIK1": (64, 128), "BIGBRIK2": (64, 128),
             "BROWN1": (128, 128), "METAL2": (64, 128), "WOOD12": (64, 128), "DOOR3": (64, 72), "DOOR1": (64, 72),
             "DOORSTOP": (8, 128), "LITE5": (16, 128), "COMPSTA1": (128, 128), "COMPSTA2": (128, 128),
             "BRICK7": (64, 128), "BSTONE1": (64, 128), "MODWALL3": (64, 128), "BRWINDOW": (64, 128),
             "BIGDOOR2": (128, 128), "COMPBLUE": (64, 128), "BIGDOOR6": (128, 112), "MARBLE1": (128, 128),
             "BRICK10": (64, 128), "STONE3": (128, 128), "WOOD9": (64, 128), "MARBGRAY": (64, 128), "STONE": (256, 128),
             "SUPPORT3": (64, 128), "METAL": (64, 128), "PANEL6": (64, 128), "SILVER2": (64, 128)}
