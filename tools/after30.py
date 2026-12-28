"""MAP30 AFTER's own look (the look board of task map30-after-look, 2026-12-12; Vadim playing the High Street AFTER:
"Also I think we'd discussed that AFTER it should be (at least partly) in doom wear? Now it's just city as in any other
time"). As built AFTER wears NOW's walls at AFTER's light, and only a taken stretch (map_asyouwere.TAKEN) Doom's. Here
AFTER gets a look of its own that holds everywhere AFTER in the town, taken or not, the square too; taken stays a second
state on top of it. The principle is the old hall's (tools/ajarend.py ruin(), tools/gfx_oldhall.py): at the first look
Doom's, at the second the town.

Vadim chose look 1 of the board, "Left standing", for every part of the town (2026-12-12: "for after - option 1");
looks 2 ("Half taken") and 3 ("Doom's town") were taken out again (PLAN.md, MAP30: AFTER's own look).

THE SWITCH, AJAR_AFTER30 (read here; map_asyouwere calls apply() at its end, gfx.make_all calls gfx_after30.make):
  unset or 1   "Left standing": the town's own pictures eighty years abandoned under Doom (AJ30A*: each made from the
               town's own picture, tools/gfx_after30.py): fronts dulled, soot, damp streaks with tide lines down from sills
               and cornices, panes dark, broken or boarded, plaster fallen to the brick, cracks, signs faded; on each long
               front one or two large wounds (WOUNDS: a bay fallen in to Doom's stone, a row of windows burnt out, a shop
               floor broken open) laid by place; the roadway broken and sunk into Doom's rock in places (sunk()); the
               foyer, the auditorium and the market hall abandoned with them (rooms()). Taken: the stretch's table as built.
  0            AFTER as built: nothing here is applied, nothing drawn (for comparison)

HOW IT IS APPLIED (apply(), by name, after the whole map is made: no geometry code is touched):
  * the sectors of the town AFTER (town_sectors(): every sector of the copy AFTER in the town's box, not the old hall,
    the rooms X1..X3, limbo or LOOP's places) wear the look's names: their flats renamed in place; every face of a line
    renamed by a line hook by the sector that face belongs to (a middle by its own side's sector, an upper or lower by
    the other side's, as leak.zs swaps them);
  * a picture made wider than the town's (64 wide: a front 512, a wall 256: no damage repeats every 64) is laid by its
    place on the wall (its column from the world coordinate along the wall, keeping the town picture's own phase), so
    that it runs on unbroken from one piece of wall to the next;
  * the taken looks (user_look "name=Doom's name", leak.zs) are rewritten by the names AFTER now wears: look 1 and 2
    each pair "town name=Doom's" becomes "AFTER's name=Doom's" (the stretch's table as built); no new name is swapped
    two ways;
  * Doom's things AFTER (DECOR: the IWAD's own actors): its torches where the town's lamps stood, and a few of its dead
    where a street has a wall, a roof or a post for them (hanging bodies under the arcade's, the archway's, the foyer's
    and the market hall's roofs, an impaled body, a head on a stick, a pile of skulls, pools of blood);
  * the IWAD's names the map now shows by name added to MAP30's PrecacheTextures (MAPINFO, build.py's edit).
"""
import os

from udmf import _clockwise

LOOK = int(os.environ.get("AJAR_AFTER30") or 1)
assert LOOK in (0, 1), f"AJAR_AFTER30={LOOK}: 1 (unset: Left standing) or 0 (as built)"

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
             "AJYR03 AJYBO3 AJ29RA AJ29MA AJ29CQ",
        trim="AJ28DKB AJ29BK AJ29FT AJ29HC AJ29IC AJ29KC AJ29PJ AJ29PK AJ29PN AJ29TB AJ29TS AJ29TT AJ29WS AJYCS3 "
             "AJYSB3 AJYSP3 AJYSS3 AJ28DBN AJ29FB AJ29FG AJ29FS AJQDF",
        masked="AJ8XG AJ29VG AJ29GL AJ29MG AJ22GSN",
        flat="AJ29GF AJ29RF AJ29BJ AJ29FU AJ29HD AJ29TP AJ29TQ AJ29WT AJYBC3 AJYBF3 AJYFC3 AJYFF3 AJYFL3 AJYHC3 "
             "AJYHF3 AJYRG3 AJYSF3 AJYTT3 AJQSC AJQBE AJ28DBL AJXG2 AJXC2 AJ29SM",
        street="AJQPV AJQAS AJ4F1").items():
    for _n in _names.split():
        assert _n not in KIND, _n
        KIND[_n] = _k
# the bus depot's range on the lane's north side (task map30-depot, 2026-12-13: tools/gfx_depot.py, NOW's names), as
# the square's other fronts: its bays (128 wide, drawn 512 wide: TILED) and the porch's bay's front fronts, the porch's
# bay's side stone, the three bays with the name a front at its own width. Drawn after the names above (make1: each
# of those keeps its seed)
KIND_LATER = dict(AJBDA="front", AJBDB="front", AJBDC="front")
KIND_LATER_GONE = ("AJBDP", "AJBDQ", "AJBDS")   # (the name's three bays and the porch's bay, gone with the range in task
                                                # depot-fence: their places in make1's order kept, so that every other
                                                # picture keeps its seed)
for _n, _k in KIND_LATER.items():
    assert _n not in KIND, _n
    KIND[_n] = _k
# the square's dressing as MAP22's (task square-30, 2026-12-13; map_asyouwere.square()): the kiosk's front and its
# canopy's edge, the museum's side, its window, its porch's wall and edge, its storeys NOW by the bay, the first-aid
# post's box and handle, the roll shutters NOW. Drawn after all the names above (make1: each of those keeps its seed)
KIND_SQUARE = dict(AJQK="wall", AJQKF="trim", AJQM="stone", AJQMA="stone", AJQMP="wall", AJQMF="trim",
                   AJ29QMN="front", AJ29QMB="front", AJ29QMC="front", AJ22FQN="sign", AJ22HQN="trim", AJ22FSN="sign")
for _n, _k in KIND_SQUARE.items():
    assert _n not in KIND, _n
    KIND[_n] = _k
# the place's benches (task square-now's join, 2026-12-13: square22.lay_bench, gfx_secondfix.bench_faces' NOW names):
# every face one picture at its own size, the planks and the iron flats. Drawn after all the names above (make1)
KIND_BENCH = dict(AJ22BRN="trim", AJ22BFN="trim", AJ22BSN="trim",
                  AJ22BEN="trim", AJ22BLN="trim", AJ22BIN="trim", AJ22BTN="flat", AJ22BKN="flat")
KIND_BENCH_GONE = ("AJ22CFN", "AJ22CRN", "AJ22CSN")     # (the forecourt's bench, gone 2026-12-16: their places in
                                                        # make1's order kept, so that every other picture keeps its seed)
for _n, _k in KIND_BENCH.items():
    assert _n not in KIND, _n
    KIND[_n] = _k
# the depot's garage and its wings round the yard, seen over the fence (task depot-fence, 2026-12-13: tools/gfx_depot.py
# garage, NOW's names; square22.standin_yard): fronts at their own width. Drawn after all the names above (make1)
KIND_DEPOT = dict(AJBGN="front", AJBGW="front", AJBGE="front")
for _n, _k in KIND_DEPOT.items():
    assert _n not in KIND, _n
    KIND[_n] = _k
# the foyer stair's side and the landing's end as one piece of joinery (2026-12-16: gfx_secondfix_town.stair_joinery,
# look 3's names), trim as the counter's side was. Drawn after all the names above (make1)
KIND_STAIR = dict(AJYSD3="trim", AJYSE3="trim")
for _n, _k in KIND_STAIR.items():
    assert _n not in KIND, _n
    KIND[_n] = _k
# the depot's porch's posts on the lane (task notes-porch-30, 2026-12-18: square22.porch_posts, NOW's AJQPD, 8 by 128),
# trim as the porch's edge: the steel dulled and rusted. Drawn after all the names above (make1)
KIND_POST = dict(AJQPD="trim")
for _n, _k in KIND_POST.items():
    assert _n not in KIND, _n
    KIND[_n] = _k
# the foyer stair's rails (map_secondfix_town's joinery: AJRAIL, the game's brass railing, 64 by 32), masked as the
# iron gates: the brass dulled and tarnished, the see-through kept (task map30-end: AFTER untaken they were polished
# brass). Drawn after all the names above (make1)
KIND_RAIL = dict(AJRAIL="masked")
for _n, _k in KIND_RAIL.items():
    assert _n not in KIND, _n
    KIND[_n] = _k
# the store's arcade's gate shut (task other-one, 2026-12-20: gfx_otherone, AJ30GB 128 by 160): its board doors aged as
# a sign at their own size. Drawn after all the names above (make1)
KIND_OTHER = dict(AJ30GB="sign")
for _n, _k in KIND_OTHER.items():
    assert _n not in KIND, _n
    KIND[_n] = _k
# the shelter's brass doorway stopped with Doom's stone (task same-town, 2026-12-28: map_asyouwere BRASS_AFTER, the
# game's brass AJXA under a name of the town's own, so that the bus's places and the frames keep theirs), and the store's
# dock's gate (gfx_sametown: AJ30GKN, NOW's, 128 by 192). Drawn after all the names above (make1)
KIND_TOWN = dict(AJ30XA="trim", AJ30GKN="sign", AJ4A1="wall", AJ4E1="flat")     # (AJ4*1: the archway's passage)
for _n, _k in KIND_TOWN.items():
    assert _n not in KIND, _n
    KIND[_n] = _k
# the shelter's route board, the eight lines' as in the other maps (task map30-route-board, 2026-12-28:
# map_asyouwere.LINES_LIT; gfx_bus's lamps, 16 by 128): line 3's lamp lit, the others dark, each aged as a sign, the lit
# one's lens and glow over it again (gfx_after30.board_lamp). Drawn after all the names above (make1)
KIND_BOARD = {f"AJR{n}{7 if n == 3 else 0}": "sign" for n in range(1, 9)}
for _n, _k in KIND_BOARD.items():
    assert _n not in KIND, _n
    KIND[_n] = _k
TILED = {"AJBDA": 128, "AJBDB": 128, "AJBDC": 128}      # pictures wider than 64 drawn at their kind's width all the same
# pictures not 64 wide (kept at their own width; tools/gfx_after30.py checks this list against the pictures)
NOT64 = {"AJ29MF": 672, "AJ29CN": 256, "AJ29RA": 128, "AJ29RN": 128, "AJ29VG": 192, "AJ29NB": 80, "AJ29IC": 16,
         "AJ29FB": 48, "AJ29FG": 48, "AJ29FS": 28, "AJYBO3": 128, "AJYR03": 256, "AJYHC3": 128, "AJYHF3": 128,
         "AJBGN": 1024, "AJBGW": 448, "AJBGE": 448,
         "AJ22BRN": 128, "AJ22BFN": 128, "AJ22BSN": 128,
         "AJ22BEN": 32, "AJ22BLN": 32, "AJ22BIN": 24, "AJYSD3": 96, "AJYSE3": 80,
         "AJQDF": 96,           # (the depot's porch's edge: its 96 front, gfx_square.DEPOT_FASCIA_W)
         "AJQPD": 8,
         "AJ30GKN": 128, **{n: 16 for n in KIND_BOARD},
         "AJ30GB": 128}            # (the depot's porch's posts: 8 by 128, gfx_squarefix.post)
FLATS = {n for n, k in KIND.items() if k in ("flat", "street")}
WIDTH1 = {"front": 512, "stone": 512, "render": 512, "back": 512, "wall": 256, "fence": 256, "flat": 256, "street": 256}
CODES = {"AJ9YB1": "9YB", "AJ9YP1": "9YP", "AJ4Y1W": "4YW", "AJ28DKB": "DKB", "AJ28DBN": "DBN", "AJ28DBL": "DBL",
         "AJ22GPN": "GPN", "AJ22GSN": "GSN", "AJ22FS": "2FS", "AJHDOR": "HDR",
         "AJ22FQN": "FQN", "AJ22HQN": "HQN", "AJ22FSN": "FSN",
         "AJ22BRN": "1BR", "AJ22BFN": "1BF", "AJ22BSN": "1BS",
         "AJ22BEN": "1BE", "AJ22BLN": "1BL", "AJ22BIN": "1BI", "AJ22BTN": "1BT", "AJ22BKN": "1BK",
         "AJRAIL": "RAL", "AJ30GB": "OGB", "AJ30XA": "BXA", "AJ30GKN": "GKN"}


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
          "AJ29MF": "STONE2", "AJ29VD": "STONE2", "AJ8K3": "STONE2", "AJYR03": "STONE2"}

# the row of each front's foot in its picture (the street's fronts top-pegged at the sky's 512: row 512 is the roadway,
# 504 the pavement): the ground storey's panes are boarded more often, the render falls only above it
FOOT1 = {"AJ8XS": 504, "AJ9XS": 504, "AJ8Y3": 504, "AJ9Y1": 504, "AJ9YB1": 504, "AJ8K3": 504, "AJ29W1": 504,
         "AJ29W2": 504, "AJ29SF": 504, "AJ4Y1W": 504, "AJ29LB": 512, "AJ29LC": 512, "AJ29LD": 512, "AJ29LW": 512,
         "AJ29LX": 512, "AJ29LY": 512, "AJ29CF": 504, "AJ29CN": 504, "AJ29MF": 504, "AJ29VD": 384, "AJ29VP": 384,
         "AJ29VB": 384, "AJ29MW": 256, "AJ29CB": 256, "AJYG3": 288}
NAMES = NAMES1 if LOOK else {}

# the long fronts' large wounds (Vadim on the board: the street "too little changed from afar"; small spalls do not
# carry). Each is one 512 of a front at one place, (front, the wall's x, the 512's south end y): its own picture,
# AJ3W<code><k> (the front's aged picture with the wound: tools/gfx_after30.py wound()), laid on the faces of that 512
# (cut at its ends) and swapped taken as the front's (inside: a wall's, 256 or 512 wide). Its parts: (kind, column from, to, row from, to) of the picture
# (512 wide, rows from its top: the pavement at 504; a front on the street's west side (x 2048) reads from south to
# north, the east side's (2400, 2480) from north to south)
WOUNDS = {
    ("AJ8Y3", 2048, -1536): [("fall", 392, 504, 20, 340)],                         # the store: a bay fallen in, roof down
    ("AJ9XS", 2400, -2048): [("fall", 290, 480, -40, 300), ("burn", 20, 270, 225, 260),    # the houses: a storey fallen,
                             ("opening", 348, 412, 376, 468)],                     # the next row of windows burnt;
                                                                                    # the opening at the heap's top
                                                                                    # (HOLE: its edge broken round it)
    ("AJ8XS", 2048, -3072): [("shop", 90, 330, 362, 500), ("burn", 60, 360, 210, 245)],    # a shop broken open, the rooms
                                                                                    # over it burnt out
    ("AJ8XS", 2048, -4096): [("fall", 290, 480, -40, 330)],                         # the street's south end: a bay down
    ("AJ29SF", 2480, -3072): [("fall", 110, 330, -30, 270)],                        # the safe deposit: its top fallen in
    ("AJ9XS", 2400, -512): [("burn", 10, 270, 85, 125), ("shop", 380, 500, 384, 500)],     # the north end: windows burnt,
                                                                                    # a door broken in
    # inside (a wall's own width, 256 or 512; a west wall reads from south to north, an east wall from north to south)
    ("AJYF3", 1808, -3328): [("fall", 2, 94, 6, 150)],          # the foyer: the wall behind the stair broken through
    ("AJ29MW", 3216, -3584): [("fall", 120, 270, 10, 236)],     # the market hall: its east wall broken open by the clock
}
WOUND_LIGHT = 40          # a wound's faces lit over their sector's (the sidedef's light): the street is dark, and under
                          # Doom's fading with distance a wound at the far end read as nothing (the board's views 4, 5)
WOUND_NAMES = {}
for _k, (_n, _x, _y) in enumerate(sorted(WOUNDS, key=lambda k: (k[0], k[2]))):
    WOUND_NAMES[(_n, _x, _y)] = f"AJ3W{code(_n)}{sum(1 for k in WOUND_NAMES if k[0] == _n) + 1}"
    assert len(WOUND_NAMES[(_n, _x, _y)]) <= 8


def wounds_of(n):
    """[(picture name, its parts)] of the wounds of town name n."""
    return [(WOUND_NAMES[k], WOUNDS[k]) for k in sorted(WOUNDS, key=lambda k: (k[0], k[2])) if k[0] == n] if LOOK else []


# the roadway broken open and sunk into Doom's rock (Vadim's board: the rock patches drawn in the flat read as brown
# puddles): (the road's sector by a point of it, NOW's coordinates; the patch's box) each an irregular piece SUNK lower
# than the road, RROCK09 its floor, its broken edge (EDGE: the asphalt's crust over Doom's rock) its side
SUNK = ((2240, -440, (2160, -560, 2290, -330)),
        (2210, -1680, (2150, -1760, 2270, -1600)),
        (2200, -2150, (2150, -2280, 2280, -2030)),
        (2250, -2720, (2160, -2860, 2300, -2600)),
        (2210, -3230, (2150, -3290, 2290, -3170)),
        (2128, 200, (2070, 152, 2185, 248)),            # the square (task map30-after-far; its ground main's since
        (1825, 518, (1760, 428, 1890, 608)))            # map30-square2): west of the gateway's way in, south of the bus
                                                        # (task square-30: the first 74 shorter, off the west bench and the
                                                        # kiosk's foot; the second moved 228 north and 40 east, off the
                                                        # museum's porch and the bench's row: each in one sector of ground)
SUNK_DEPTH, SUNK_FLOOR, SUNK_DARK, EDGE = 8, "RROCK09", 40, "AJ3WEDGE"   # (its light the road's less SUNK_DARK)


# --- AFTER read from afar (task map30-after-far, 2026-12-12; Vadim at the High Street's south end AFTER: "Now it's just
# city as in any other time"): geometry where the pictures fade with distance
# a broken roofline at each wound that reaches the roof: the front's top lower there against the sky. (the front's line
# x, the side its street is on (+1: east of the line, a west front), its town name, [(y from, y to, how far down from
# the sky's 512)], NOW's y): a gap of three pieces, each its own height, three of the front's 64s long at most. Each
# piece a closed sector behind the front's line (in the void behind it, GAP_DEEP deep: floor and ceiling at the wall's
# new top, its ceiling the sky), so that the front's line is two-sided there: its lower face the front (lower
# unpegged: laid from the street's sky as the one-sided front was), over it two skies and no upper drawn: the sky.
# A closed piece at the sky's height caps each end (the wall's thickness seen across the gap). The lab's variants
# (PLAN.md, "MAP30: AFTER read from afar"): this (A); B, a sector on the pavement in front of the line with its sky
# lower; C, A with six narrow pieces: all three clean, B moves the front's picture, C's steps blur from afar
GAP_DEEP = 8
GAPS = [(2048, 1, "AJ8Y3", [(-1112, -1088, 112), (-1088, -1060, 160), (-1060, -1036, 88)]),     # the store's bay
        (2400, -1, "AJ9XS", [(-2012, -1948, 104), (-1948, -1884, 160), (-1884, -1828, 80)]),    # the east houses
        (2048, 1, "AJ8XS", [(-3800, -3740, 88), (-3740, -3676, 152), (-3676, -3620, 112)]),     # the west houses
        (2480, -1, "AJ29SF", [(-2884, -2820, 96), (-2820, -2748, 160), (-2748, -2676, 112)])]  # the safe deposit
SKY = 512
# rubble under the wounds: (the wall's x, its street side, y from, y to, seed); three levels of the fallen front
# (outer, middle, inner: 12, 24 and 40 over the pavement), each running out from the wall an uneven way, widest in the
# middle (no recess: no slot), the outer one a little into the road
HEAPS = [(2048, 1, -1104, -1036, 1),           # (the wall's x, its street side, NOW's y from, to, seed): the store
         (2400, -1, -1984, -1836, 2),           # the east houses (the torch at y -2000 south of it)
         (2048, 1, -3800, -3632, 3),            # the west houses
         (2480, -1, -2884, -2680, 4)]           # the safe deposit (on its pavement, toward the street's)
HEAP_LEVELS = ((12, 76, 104), (24, 44, 64), (40, 16, 36))     # (height over the pavement's 8, reach from, to)
HEAP_HEIGHTS = ((8, 12, 16), (16, 20, 24, 28), (28, 32, 36, 40))   # each row's: outer, middle, inner
HEAP_LIGHT = 16                 # a heap's cells over their ground: the broken masonry catches the light
HEAP_LOOSE = 4
RUBBLE_FLAT, RUBBLE_FACE = "AJ3WRBF", "AJ3WRBW"
RUBBLE_TAKEN = {RUBBLE_FLAT: "RROCK09", RUBBLE_FACE: "STONE2"}        # taken: Doom's


def wide():
    """{AFTER's name: its width} for the names laid by their place (drawn wider than the town's 64)."""
    if not LOOK:
        return {}
    return {NAMES1[n]: width1(n) for n in KIND if n not in NOT64 and width1(n) > 64 and n not in FLATS}


def iwad_names():
    """The IWAD's names AFTER's look shows by name (PrecacheTextures)."""
    return {v for v in NAMES.values() if not v.startswith("AJ")}


# the room behind the east houses' fallen front (task map30-secrets, 2026-12-19; PLAN.md, "MAP30: the secrets, as
# designed"): at the top of the heap under the wound (HEAPS' east houses) a real opening 64 wide through the front, where
# the broken roofline's middle piece was (GAPS: that piece not made, the front's top kept there by the heap's cells
# along the wall, their sky at the piece's height); its sill the heap's inner level, its top HOLE_TOP; its edge broken
# round it in the wound's picture (WOUNDS: "opening"); a short reveal of Doom's stone, and behind it on free ground a
# room of Doom's (STONE2, the IWAD's floor and ceiling) round a corner: a passage as wide as the opening straight in
# (HOLE_HALL, dark), then the room across its end and running north (HOLE_ROOM, an L with the passage), a red torch in
# its south-east corner, seen through the opening, whose light shows in the hole from the street, and the megasphere at its north
# end, out of every line through the opening (seen only from the passage's end, turned north); the room the level's
# fourth counted secret (AFTER only; no region of the leak). NOW's coordinates. (The coordinator's look, 2026-12-19:
# the first room, x 2416..2576 straight behind the opening, showed the megasphere to the pavement over the heap)
HOLE = (2400, -1948, -1884)             # the front's x, the opening's y (the gap's middle piece's)
HOLE_SILL, HOLE_TOP = 44, 136
HOLE_REVEAL = (2400, -1948, 2416, -1884)
HOLE_STRIP = (2392, -1948, 2400, -1884)     # the heap's cells along the wall: their sky at the gap's height
HOLE_HALL = (2416, -1948, 2512, -1884)      # the passage. A line through the opening (x 2400) and the passage's end
HOLE_ROOM = (2512, -1948, 2592, -1800)      # (x 2512) rises at most 64 over 112: north of y -1884 it reaches no point
#                                             of the room north of y -1838 (on free ground, others from x 2592 east;
#                                             its north wall south of y -1792: the far side 266 AFTER at y -1792,
#                                             x 2688..2752, sees every sector with a vertex north of its line, so a
#                                             room reaching north of it is drawn through that door on GLES)
HOLE_ROOM_Z = (40, 160)
HOLE_ROOM_LOOK = dict(wall="STONE2", ftex="FLOOR4_8", ctex="CEIL3_5", light=160)
HOLE_DARK = 104                         # the reveal's and the passage's light
HOLE_TORCH = (2574, -1930)              # in the room's south-east corner, 2 off both walls (mapcheck: WALL when its
#                                         radius 16 reaches them), seen through the opening; 46 between it and the
#                                         passage's end (a room 64 wide left 30: no way past it into the room)
HOLE_PRIZE = (2544, -1822, 83)          # the megasphere (its radius 20: south to y -1842; at its east edge, x 2564,
#                                         the lines in reach y -1854)


def hole(A, T):
    """The opening, its reveal, the room (HOLE). Returns the reveal (of the town: the front's faces over and under the
    opening named as the front's, by the hook) and the room's sectors."""
    m, dy = A.m, A.t.after.dy
    x, ya, yb = HOLE
    gap = [d for gx, sgn, name, pieces in GAPS if gx == x for y1, y2, d in pieces if (y1, y2) == (ya, yb)]
    assert len(gap) == 1, gap
    top = SKY - gap[0]
    street = [i for i in T if m.sectors[i]["ctex"] == "F_SKY1" and m.sectors[i]["ceil"] == SKY and
              (lambda b: b[2] == x and b[1] < ya + dy < b[3])(box_of(m.polys[i]))]
    assert street, "MAP30 AFTER's hole: no street sector along it"
    raw = dict(m.sectors[street[0]]["raw"])
    sx1, sy1, sx2, sy2 = HOLE_STRIP
    new = carve(A, T, [((sx1, sy1 + dy, sx2, sy2 + dy), dict(ceil=top))], "MAP30 AFTER's hole: the heap along the wall")
    strip = sorted({v[1] for i in T | new for v in m.polys[i]
                    if (lambda b: b[2] == x and ya + dy <= b[1] and b[3] <= yb + dy)(box_of(m.polys[i]))} | {ya + dy, yb + dy})
    assert m.sectors[[i for i in T | new if box_of(m.polys[i])[2] == x and box_of(m.polys[i])[1] == ya + dy][0]]["ceil"] == top
    rx1, ry1, rx2, ry2 = HOLE_REVEAL
    reveal = m.sector(_clockwise([(rx1, ry1 + dy), (rx2, ry1 + dy), (rx2, ry2 + dy), (rx1, ry2 + dy)]), floor=HOLE_SILL,
                      ceil=HOLE_TOP, light=HOLE_DARK, wall="STONE2", side="STONE2", ftex=RUBBLE_FLAT,
                      ctex="FLAT5_4", raw=raw)
    front = HOUSES_E
    for a, b in zip(strip, strip[1:]):                  # the front over and under the opening (laid from the sky's 512)
        m.line((x, a), (x, b), upper=front, lower=front, dontpegtop=True, dontpegbottom=True,
               sideuser=dict(offsety_top=float(SKY - top), offsety_bottom=float(SKY - top)))
    hx1, hy1, hx2, hy2 = HOLE_HALL
    hall = m.sector(_clockwise([(hx1, hy1 + dy), (hx2, hy1 + dy), (hx2, hy2 + dy), (hx1, hy2 + dy)]),
                    floor=HOLE_ROOM_Z[0], ceil=HOLE_ROOM_Z[1], side="STONE2", **dict(HOLE_ROOM_LOOK, light=HOLE_DARK))
    hx1, hy1, hx2, hy2 = HOLE_ROOM
    room = m.sector(_clockwise([(hx1, hy1 + dy), (hx2, hy1 + dy), (hx2, hy2 + dy), (hx1, hy2 + dy)]),
                    floor=HOLE_ROOM_Z[0], ceil=HOLE_ROOM_Z[1], special=1024, side="STONE2", **HOLE_ROOM_LOOK)
    A.t.after.thing(*HOLE_TORCH, RED_TORCH)
    A.t.after.thing(HOLE_PRIZE[0], HOLE_PRIZE[1], HOLE_PRIZE[2])
    return {reveal} | new, {hall, room}


HOUSES_E = "AJ9XS"                      # (map_asyouwere.HOUSES_E: the east houses' front)


# --- Doom's things AFTER (NOW's coordinates; tools: editor numbers of the IWAD's actors) -------------------------------
STREET_LAMPS = ((2072, -420), (2072, -880), (2072, -1360), (2072, -1840), (2072, -2320), (2072, -2800),
                (2376, -640), (2376, -1200), (2376, -1440), (2376, -2000), (2376, -2462))     # map_asyouwere.street()'s
RED_TORCH, BLUE_TORCH, SHORT_RED = 46, 44, 57
SQUARE_TORCHES = ((2368, 96), (2368, 624), (2656, 624))     # the square's three more lamps (task square-30:
                                                            # map_asyouwere.SQUARE_LAMPS)
DEAD = (                                        # (x, y, editor number): where a wall, a roof or a post holds them
    (1792, -1712, 59), (1680, -1680, 62),       # the arcade (roof 200): two hanging, arms out and one-legged
    (2424, -1232, 63),                          # the archway (160), before its gate
    (1940, -3250, 61), (2820, -3420, 60),       # the foyer (208), the market hall (264): hanging
    (2072, -300, 25),                           # the west pavement south of the forecourt: impaled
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
    for p in ((1696, 528), (1696, 96), TOWN.LANE_LAMPS[0], TOWN.LANE_LAMPS[2]) + SQUARE_TORCHES:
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


def relook(look, problems):
    """A sector's look taken (its user_look) by the names AFTER now wears."""
    out, seen = [], {}
    for pair in look.split():
        a, b = pair.split("=")
        n = NAMES.get(a, a)
        if n in seen:
            if seen[n] != b:
                problems.append(f"{n} ({a}) swapped two ways: {seen[n]} and {b}")
            continue
        seen[n] = b
        out.append(f"{n}={b}")
        for k, w in WOUND_NAMES.items():                # a wound's picture is swapped as its front's
            if k[0] == a and w not in seen:
                seen[w] = b
                out.append(f"{w}={b}")
    return " ".join(out)


def inside(p, poly):
    """p strictly inside the polygon poly (even-odd)."""
    x, y, c = p[0], p[1], False
    for (ax, ay), (bx, by) in zip(poly, poly[1:] + poly[:1]):
        if (ay > y) != (by > y) and x < ax + (y - ay) * (bx - ax) / (by - ay):
            c = not c
    return c


def sunk(A, T):
    """The roadway broken open (SUNK): each patch's road sector (a box) cut in five, the patch an irregular piece of its
    own SUNK_DEPTH under the road, the four round it the road's as before (the road's `side`, what a step down from it
    shows, its broken edge EDGE). Returns the new sectors' indices."""
    import random
    m, dy, new = A.m, A.t.after.dy, set()
    for k, (px, py, (x1, y1, x2, y2)) in enumerate(SUNK):
        si = [i for i in T if inside((px, py + dy), m.polys[i])]
        assert len(si) == 1, (px, py, si)
        i = si[0]
        poly, s = m.polys[i], m.sectors[i]
        xs, ys = [v[0] for v in poly], [v[1] for v in poly]
        X1, Y1, X2, Y2 = min(xs), min(ys), max(xs), max(ys)
        assert len(poly) == 4 and s["id"] == 0 and not s["special"], (px, py, poly, s["id"])
        y1, y2 = y1 + dy, y2 + dy
        assert X1 + 16 <= x1 < x2 <= X2 - 16 and Y1 + 16 <= y1 < y2 <= Y2 - 16, (px, py, (X1, Y1, X2, Y2))
        rnd = random.Random(3000 + k)
        n = 7
        cx = (x1 + x2) / 2
        rows = [round(y1 + (y2 - y1) * j / (n + 1) + rnd.uniform(-6, 6)) for j in range(1, n + 1)]
        left = [(round(x1 + (cx - x1) * (0.3 * abs(j - (n + 1) / 2) / ((n + 1) / 2) + rnd.uniform(0, 0.35))), y)
                for j, y in enumerate(rows, 1)]
        right = [(round(x2 - (x2 - cx) * (0.3 * abs(j - (n + 1) / 2) / ((n + 1) / 2) + rnd.uniform(0, 0.35))), y)
                 for j, y in enumerate(rows, 1)]
        bot, top = (round(cx + rnd.uniform(-20, 20)), y1), (round(cx + rnd.uniform(-20, 20)), y2)
        pieces = [[(X1, Y1), (X2, Y1), (X2, y1), (X1, y1)],                                  # south of it
                  [(X1, y2), (X2, y2), (X2, Y2), (X1, Y2)],                                  # north of it
                  [(X1, y1), bot] + left + [top, (X1, y2)],                                   # west of it
                  [bot, (X2, y1), (X2, y2), top] + right[::-1]]                               # east of it
        m.polys[i] = _clockwise(pieces[0])
        s["side"] = EDGE
        for pc in pieces[1:]:
            new.add(m.sector(pc, **{k2: v for k2, v in s.items() if k2 in ("floor", "ceil", "light", "wall", "ftex",
                                                                               "ctex", "color", "side", "id",
                                                                               "special", "lift")},
                             raw=dict(s["raw"])))
        new.add(m.sector([bot] + right + [top] + left[::-1], floor=s["floor"] - SUNK_DEPTH, ceil=s["ceil"],
                         light=s["light"] - SUNK_DARK, wall=s["wall"], ftex=SUNK_FLOOR, ctex=s["ctex"], color=s["color"],
                         side=EDGE, raw=dict(s["raw"])))
    return new


def box_of(poly):
    xs, ys = [v[0] for v in poly], [v[1] for v in poly]
    return min(xs), min(ys), max(xs), max(ys)


def is_box(poly):
    x1, y1, x2, y2 = box_of(poly)
    return len(poly) == 4 and all(v[0] in (x1, x2) and v[1] in (y1, y2) for v in poly)


PROPS = ("floor", "ceil", "light", "wall", "ftex", "ctex", "color", "side", "id", "special", "lift")


def carve(A, T, cells, why):
    """Lay the boxes `cells` [((x1, y1, x2, y2), props or None)] (AFTER's coordinates, together one box) into the town's
    sectors under them: each a box with no tag and no special, cut into its pieces outside the cells' box and its piece
    of each cell (None: as it was, else the props over its own). Returns the new sectors."""
    m, new = A.m, set()
    X1, Y1 = min(c[0][0] for c in cells), min(c[0][1] for c in cells)
    X2, Y2 = max(c[0][2] for c in cells), max(c[0][3] for c in cells)
    assert sum((c[0][2] - c[0][0]) * (c[0][3] - c[0][1]) for c in cells) == (X2 - X1) * (Y2 - Y1), why
    under = [i for i in T if (lambda b: b[0] < X2 and X1 < b[2] and b[1] < Y2 and Y1 < b[3])(box_of(m.polys[i]))]
    covered = 0
    for i in under:
        poly, s = m.polys[i], m.sectors[i]
        assert is_box(poly) and not s["id"] and not s["special"], f"{why}: not a plain box under it: {box_of(poly)} {s['id']}"
        x1, y1, x2, y2 = box_of(poly)
        bx1, by1, bx2, by2 = max(x1, X1), max(y1, Y1), min(x2, X2), min(y2, Y2)
        covered += (bx2 - bx1) * (by2 - by1)
        base = {k: s[k] for k in PROPS}
        pieces = [((x1, y1, x2, by1), None), ((x1, by2, x2, y2), None), ((x1, by1, bx1, by2), None),
                  ((bx2, by1, x2, by2), None)]
        for (cx1, cy1, cx2, cy2), props in cells:
            pieces.append(((max(cx1, bx1), max(cy1, by1), min(cx2, bx2), min(cy2, by2)), props))
        first = True
        for (px1, py1, px2, py2), props in pieces:
            if px2 <= px1 or py2 <= py1:
                continue
            d = dict(base, **(props or {}))
            if "brighter" in d:
                d["light"] = base["light"] + d.pop("brighter")
            raw = dict(s["raw"])
            if props and props.get("look"):
                d.pop("look")
                if raw.get("user_look"):
                    raw["user_look"] += " " + props["look"]
            poly2 = _clockwise([(px1, py1), (px2, py1), (px2, py2), (px1, py2)])
            if first:
                m.polys[i] = poly2
                s.update({k: v for k, v in d.items() if k in PROPS})
                s["raw"] = raw
                first = False
            else:
                new.add(m.sector(poly2, **{k: v for k, v in d.items() if k in PROPS}, raw=raw))
    assert covered == (X2 - X1) * (Y2 - Y1), f"{why}: the town's sectors do not cover {(X1, Y1, X2, Y2)}"
    return new


def heaps(A, T):
    """The fallen front at the foot of each street wound (HEAPS): rows 8 to 16 deep along the wall, in each the levels
    HEAP_LEVELS out from the wall (the outer one a little into the road), their reaches growing to the heap's middle
    and wandering, each row's heights its own; a level's next row never reaches past the level under it (no step of
    more than 24 but up the wall); a few loose pieces (HEAP_LOOSE) lying in front of it."""
    import math
    import random
    dy, new = A.t.after.dy, set()
    look = " ".join(f"{k}={v}" for k, v in RUBBLE_TAKEN.items())
    for x, sgn, ya, yb, seed in HEAPS:
        rnd = random.Random(5000 + seed)
        ys = [ya]
        while yb - ys[-1] > 24:
            ys.append(ys[-1] + rnd.randint(8, 16))
        ys.append(yb)
        n = len(ys) - 1
        rows = []
        for j in range(n):
            f = (j + 0.5) / n
            e = math.sin(math.pi * f) ** 0.6
            r = []
            for k, (h, lo, hi) in enumerate(HEAP_LEVELS):
                v = round((e * rnd.uniform(lo, hi) + rnd.uniform(-10, 10)) / 4) * 4
                if j in (0, n - 1) and k:              # the ends: the outer level only
                    v = 0
                r.append(max(0, v))
            rows.append(r)
        for _ in range(4):                                # each level within the one under it, in its row and the next
            for j in range(n):
                for k in (1, 2):
                    lim = min(rows[jj][k - 1] for jj in (j - 1, j, j + 1) if 0 <= jj < n) - 8
                    v = max(0, min(rows[j][k], lim))
                    rows[j][k] = v if v >= 8 else 0
        W = max(r[0] for r in rows) + 8
        cells = []
        for j, r in enumerate(rows):
            y1, y2 = ys[j] + dy, ys[j + 1] + dy
            edges = [0] + [v for v in r[::-1]] + [W]          # inner, middle, outer reach, the box's edge
            props = [dict(floor=8 + rnd.choice(HEAP_HEIGHTS[k]), ftex=RUBBLE_FLAT, side=RUBBLE_FACE, look=look,
                          brighter=HEAP_LIGHT) for k in (2, 1, 0)] + [None]
            for a, b, p in zip(edges, edges[1:], props):
                if b > a:
                    x1, x2 = (x + a, x + b) if sgn > 0 else (x - b, x - a)
                    cells.append(((x1, y1, x2, y2), p))
        new |= carve(A, T | new, cells, f"MAP30 AFTER's heap at {x}, {ya}")
        for k in range(HEAP_LOOSE):                       # loose pieces in front of it, on the ground
            w, d = rnd.randrange(12, 24, 4), rnd.randrange(12, 24, 4)
            yy = rnd.randrange(ya + 8, yb - 8 - d, 4)
            out = W + rnd.randrange(4, 36, 4)
            x1 = x + out if sgn > 0 else x - out - w
            p = dict(floor=None, ftex=RUBBLE_FLAT, side=RUBBLE_FACE, look=look, brighter=HEAP_LIGHT)
            box = (x1, yy + dy, x1 + w, yy + d + dy)
            under = [i for i in T | new if inside(((box[0] + box[2]) / 2, (box[1] + box[3]) / 2), A.m.polys[i])]
            p["floor"] = A.m.sectors[under[0]]["floor"] + rnd.choice((8, 12))
            new |= carve(A, T | new, [(box, p)], f"MAP30 AFTER's loose piece at {box}")
    return new


def gaps(A, T):
    """The broken roofline (GAPS). Returns (the new sectors, {a gap sector: (the front's name, its x)}) for the hook."""
    m, dy = A.m, A.t.after.dy
    new, front = set(), {}
    for x, sgn, name, pieces in GAPS:
        ref = [i for i in T if m.sectors[i]["ctex"] == "F_SKY1" and m.sectors[i]["ceil"] == SKY and
               (lambda b: (b[0] == x if sgn > 0 else b[2] == x) and b[1] < pieces[1][0] + dy < b[3])(box_of(m.polys[i]))]
        assert ref, f"MAP30 AFTER's gap at {x}: no street sector along it"
        s = m.sectors[ref[0]]
        bx1, bx2 = (x - GAP_DEEP, x) if sgn > 0 else (x, x + GAP_DEEP)
        ends = [(pieces[0][0] - GAP_DEEP, pieces[0][0], 0), (pieces[-1][1], pieces[-1][1] + GAP_DEEP, 0)]
        for y1, y2, d in pieces + ends:
            if (x, y1, y2) == HOLE:             # (the hole's: the front's top there kept by the heap's cells, hole())
                continue
            h = SKY - d
            i = m.sector(_clockwise([(bx1, y1 + dy), (bx2, y1 + dy), (bx2, y2 + dy), (bx1, y2 + dy)]), floor=h, ceil=h,
                         light=s["light"], wall="STONE2", side="STONE2", ftex=s["ftex"], ctex="F_SKY1",
                         raw=dict(s["raw"]))
            new.add(i)
            front[i] = (name, x)
    return new, front


# the picture house and the market hall eighty years abandoned (Vadim's board: "inside, almost nothing has changed"):
# by place, NOW's coordinates (map_secondfix_town's FOYER, AUD, ROWS, BANKS, SCREEN, STALLS)
ROOM_LIGHT = dict(foyer=128, aud=104, screen=112)    # the lamps dead: the foyer's 168 (its lamps' pools 176, 184), the
                                                     # auditorium's 120 (the screen and its glow 144)
SEATS_GONE = ((1440, 0, (-3456, -3424)),            # (row's x, bank, (y from, to)): seat and back gone to the tier
              (1536, 1, (-3280, -3216)), (1536, 0, (-3504, -3472)))
BACKS_DOWN = ((1344, 1, (-3312, -3248)),)            # a back fallen onto its seat
STALLS_GONE, STALLS_DOWN = (1, 7), (4, 9)           # (STALLS' indices) a stall gone (the floor bare), one fallen in
ROOM_TORCHES = ((2012, -3216), (1170, -3170), (2440, -3130))    # the foyer's, the auditorium's, the market hall's


def rooms(A, T):
    """The foyer, the auditorium and the market hall abandoned: their lamps dead, seats gone and fallen (the rows'
    sectors cut and lowered), stalls gone or fallen in, a torch of Doom's in each (their walls, bills, the screen and
    the floors are pictures: tools/gfx_after30.py). Every way through as wide as it was or wider."""
    m, dy, TW = A.m, A.t.after.dy, A.TOWN
    new = set()

    def box_of(i):
        xs, ys = [v[0] for v in m.polys[i]], [v[1] - dy for v in m.polys[i]]
        return min(xs), min(ys), max(xs), max(ys)

    def find(box):
        f = [i for i in T if len(m.polys[i]) == 4 and box_of(i) == tuple(box)]
        assert len(f) == 1, ("MAP30 AFTER's rooms: no one sector", box, f)
        return f[0]

    def cut_y(i, ys):
        """The box sector i cut across at the y's (NOW's): [its pieces' indices] from south to north."""
        x1, y1, x2, y2 = box_of(i)
        edges = [y1] + list(ys) + [y2]
        out = []
        for k, (a, b) in enumerate(zip(edges, edges[1:])):
            poly = _clockwise([(x1, a + dy), (x2, a + dy), (x2, b + dy), (x1, b + dy)])
            if k == 0:
                m.polys[i] = poly
                out.append(i)
            else:
                s = m.sectors[i]
                j = m.sector(poly, **{k2: v for k2, v in s.items() if k2 in ("floor", "ceil", "light", "wall", "ftex",
                                                                           "ctex", "color", "side", "id", "special",
                                                                           "lift")}, raw=dict(s["raw"]))
                new.add(j)
                out.append(j)
        return out

    def centre_in(i, box):
        x1, y1, x2, y2 = box_of(i)
        return box[0] <= (x1 + x2) / 2 <= box[2] and box[1] <= (y1 + y2) / 2 <= box[3]
    # the lamps dead
    for i in T:
        s = m.sectors[i]
        if centre_in(i, TW.FOYER) or centre_in(i, TW.ENTRY):
            s["light"] = min(s["light"], ROOM_LIGHT["foyer"])
        elif centre_in(i, TW.AUD):
            s["light"] = min(s["light"], ROOM_LIGHT["aud"])
    m.sectors[find(TW.SCREEN)]["light"] = ROOM_LIGHT["screen"]
    floor_of = {rx: fl for rx, fl in TW.ROWS}
    hf = A.CINEMA_NOW.get(TW.CIN["HF"], TW.CIN["HF"])        # the auditorium's floor AFTER (MAP31's cinema, look 3)
    hall_floor = NAMES.get(hf, hf)
    # seats gone, a back fallen
    for rx, bank, (ya, yb) in SEATS_GONE + BACKS_DOWN:
        b1, b2 = TW.BANKS[bank]
        gone = (rx, bank, (ya, yb)) in SEATS_GONE
        for x1, x2 in ((rx, rx + 20), (rx + 20, rx + 32)):
            i = find((x1, b1, x2, b2))
            cuts = [y for y in (ya, yb) if b1 < y < b2]
            pieces = cut_y(i, cuts)
            k = 0 if ya == b1 else 1
            s = m.sectors[pieces[k]]
            if gone:
                s["floor"], s["ftex"] = floor_of[rx], hall_floor
            elif x1 == rx + 20:
                s["floor"] = floor_of[rx] + TW.SEAT
    # stalls gone, fallen in
    slabs = NAMES.get(A.LOOKS[A.AFTER]["slabs"], A.LOOKS[A.AFTER]["slabs"])
    for k in STALLS_GONE + STALLS_DOWN:            # (a stall is cut by the columns into pieces: all its pieces)
        got = [i for i in T if centre_in(i, TW.STALLS[k]) and m.sectors[i]["floor"] == TW.HALL_FLOOR + 40]
        assert got, ("MAP30 AFTER's rooms: stall", k)
        for i in got:
            s = m.sectors[i]
            if k in STALLS_GONE:
                s["floor"], s["ftex"] = TW.HALL_FLOOR, slabs
            else:
                s["floor"] = TW.HALL_FLOOR + 16
    for p in ROOM_TORCHES:
        A.t.after.thing(*p, SHORT_RED)
    return new


def apply(A):
    """AFTER's look LOOK on the map A (map_asyouwere, all of it made). Returns build.py's MAPINFO edit."""
    m = A.m
    dy = A.t.after.dy
    T = town_sectors(A)
    T |= {i for i, poly in enumerate(m.polys)                       # the Palace canopy's 3D floor (its control sector)
          if A.inbox(A.middle([(x, y - dy) for x, y in poly]), A.CANOPY_CONTROL)}
    problems = []
    for i in T:
        s = m.sectors[i]
        for k in ("ftex", "ctex"):
            s[k] = NAMES.get(s[k], s[k])
        if s["raw"].get("user_look"):
            s["raw"] = dict(s["raw"], user_look=relook(s["raw"]["user_look"], problems))
    assert not problems, "MAP30 AFTER's look: " + "; ".join(problems)
    T |= sunk(A, T)
    T |= rooms(A, T)
    G, GAPSEC = gaps(A, T)                          # (task map30-after-far)
    T |= G
    T |= heaps(A, T)
    H, _ = hole(A, T)                               # (task map30-secrets: the room behind the fallen front)
    T |= H
    FRONT_X = {x for x, sgn, name, pieces in GAPS}
    W = wide()
    old = m.line_hook
    WX = {}
    for (n, x, y0), w in WOUND_NAMES.items():
        WX.setdefault((NAMES1[n], x), []).append((y0, w))
        m.cut((x, y0 + dy), (x, y0 + width1(n) + dy))

    def hook(ld, sides, a, b, si, other, given):
        if old:
            old(ld, sides, a, b, si, other, given)
        if a[0] == b[0] and a[0] in FRONT_X:            # the broken roofline (gaps): the front's line where it is broken
            for key, own, far, (p, q) in (("sidefront", si, other, (a, b)), ("sideback", other, si, (b, a))):
                if key not in ld or own not in T:
                    continue
                sd, s = sides[ld[key]], m.sectors[own]
                if own in GAPSEC:
                    sd.pop("texturemiddle", None)
                if far in GAPSEC and own not in GAPSEC:  # the front a lower face up to the gap's floor, laid
                    name = given.get("mid") or s["wall"]  # from the street's sky as the one-sided front was
                    sd.pop("texturemiddle", None)
                    sd["texturebottom"] = sd["texturetop"] = name
                    u = p[1] if q[1] > p[1] else -p[1]
                    sd.pop("offsetx_bottom", None)
                    if u % 64:
                        sd["offsetx_bottom"] = float(u % 64)
                    ld["dontpegbottom"] = True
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
                if p[0] == q[0] and (v, p[0]) in WX:          # a wound's 512: its own picture
                    y1, y2 = sorted((p[1] - dy, q[1] - dy))
                    for y0, wn in WX[(v, p[0])]:
                        if y0 <= y1 and y2 <= y0 + w:
                            assert new + (y2 - y1) <= w, (wn, p, q, new)      # the face within one 512 of it
                            sd[field] = wn
                            sd["light"] = WOUND_LIGHT
                        elif y1 < y0 + w and y0 < y2:
                            raise AssertionError(f"MAP30 AFTER's wound {wn}: the face {p}-{q} runs past its 512")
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
