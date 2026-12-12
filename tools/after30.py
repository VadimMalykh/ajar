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
    ("AJ9XS", 2400, -2048): [("fall", 290, 480, -40, 300), ("burn", 20, 270, 225, 260)],   # the houses: a storey fallen,
                                                                                    # the next row of windows burnt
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
        (2210, -3230, (2150, -3290, 2290, -3170)))
SUNK_DEPTH, SUNK_FLOOR, SUNK_DARK, EDGE = 8, "RROCK09", 40, "AJ3WEDGE"   # (its light the road's less SUNK_DARK)


def wide():
    """{AFTER's name: its width} for the names laid by their place (drawn wider than the town's 64)."""
    if not LOOK:
        return {}
    return {NAMES1[n]: width1(n) for n in KIND if n not in NOT64 and width1(n) > 64 and n not in FLATS}


def iwad_names():
    """The IWAD's names AFTER's look shows by name (PrecacheTextures)."""
    return {v for v in NAMES.values() if not v.startswith("AJ")}


# --- Doom's things AFTER (NOW's coordinates; tools: editor numbers of the IWAD's actors) -------------------------------
STREET_LAMPS = ((2072, -420), (2072, -880), (2072, -1360), (2072, -1840), (2072, -2320), (2072, -2800),
                (2376, -640), (2376, -1200), (2376, -1440), (2376, -2000), (2376, -2462))     # map_asyouwere.street()'s
RED_TORCH, BLUE_TORCH, SHORT_RED = 46, 44, 57
DEAD = (                                        # (x, y, editor number): where a wall, a roof or a post holds them
    (1792, -1536, 59), (1680, -1504, 62),       # the arcade (roof 200): two hanging, arms out and one-legged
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
    W = wide()
    old = m.line_hook
    WX = {}
    for (n, x, y0), w in WOUND_NAMES.items():
        WX.setdefault((NAMES1[n], x), []).append((y0, w))
        m.cut((x, y0 + dy), (x, y0 + width1(n) + dy))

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
