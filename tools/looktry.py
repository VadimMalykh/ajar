"""A try-out, not a level of the game: other Doom II maps, whole, in the Institute's look, to be photographed beside
the same views in id's look (Vadim, 2026-12-05, on MAP27: Monster Condo is too obviously Doom and strange as an
Institute; the candidates in its place are Refueling Base, Doom II's MAP10, and The Focus, MAP04: "Could you add some
3D examples of proposed maps in institute looks?").

Nothing here is built unless AJAR_LOOKTRY=1: tools/classic.py's levels() then adds the try-out maps (LEVELS) to what it
builds; unset, classic.py does not import this file, and its packages are what they were. The maps are made from the
player's own doom2.wad like every joined level (nothing of id's is in this file: indices, checksums, names of id's
textures). Each candidate is built twice, as two maps with the same coordinates:
  TRY10D, TRY04D   id's look as it comes (id's textures, light and things; the tour runs with -nomonsters)
  TRY10I, TRY04I   the Institute's look: MAP11's look 3, "Post Box", room kind by room kind (tools/look27.py's way,
                   called with this file's table of places), the city's sky (SKY2, as MAP19's courts) over open sectors
In both every door sector of id's (shut, and opened by a door special) stands open as an arch (map_hinge.arches: its
ceiling at the lowest neighbouring ceiling less 4, the specials of its lines off), so the views show room after room.
The Institute's look, as on MAP27's eve: id's things out but the start and the teleporters' destinations (monsters,
items, keys, corpses, Hell's dressing, candles, torches, lamps, barrels: the Institute's lamps are in its ceilings),
light id's + 64 (at most 240) and no room under 110, liquid floors the pump room's wet floor FP with the damage off.

The places (look27.PLACES, made here for each map): rooms are the parts of the map between its doors (door sectors
shut); a door sector goes with its smaller neighbouring room. Each room's kind, first match:
  the room of the player's start                                    lobby
  a closet (its box no bigger than CLOSET each way)                 cloakroom
  a floor mostly liquid (LIQUID, over half its area)                pump
  crates (CRATES textures or CRATOP flats, 2 or more)               archive (the Institute's store)
  narrow (as wide as a rectangle of its area and outline: <= NARROW, and at least ELONGATE times as long)  corridor
  id's computer walls (COMPUTER textures, 2 or more sides)          lab
  a ceiling over HIGH (its roofed floor's mean height)              hall
  the others                                                        canteen or lobby by turns, so that neighbours differ
Read so, the parts between doors are few and huge (these maps have long open runs with few doors: MAP10's start, its
round hall, the caves, the yard and the octagon came out one "lobby" of 49 sectors), so the places are set by hand
first (HAND[map]: (kind, sectors), each a place of its own, from the plans and the shots); only what no place by hand
holds is read as above (`rooms MAP10` prints both readings).
Crates wear the archive's stacks SK (look27's way with id's books), and what STACKS names.

python3 tools/looktry.py build <out.pk3>   the try-out package (the four maps, their MAPINFO, the tour's ZScript) and,
                                           beside it, one tour cfg per map (<out dir>/TRYnnX.cfg)
python3 tools/looktry.py rooms [MAP10 ...]  the rooms as read, their kinds (and the views' sectors)
python3 tools/looktry.py plan <dir>         a plan per candidate (PIL): rooms coloured by kind, sector numbers, cameras
python3 tools/looktry.py sheets <raw dir> <out dir>   raw screenshots -> doom_NN.jpg / inst_NN.jpg, views.txt, sheets
tools/looktry_shots.sh <scratch dir> builds, shoots and makes the sheets (off the /data disk).
The tour (LookTryTour, the ZScript below): with ajar_autotest set, the player is put at view n at tic 20 + 70 n (level,
at the floor: the eye 41 over it), the cfg takes a screenshot 35 tics later.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import classic as C
import look27
import map_hinge as H

# map: (its name, GZDoom's checksum of the map these indices were taken from, id's look level, the Institute's)
CANDIDATES = {"MAP10": ("Refueling Base", "6C620F43705BEC0ABBABBF46AC3E62D2", "TRY10D", "TRY10I"),
              "MAP04": ("The Focus", "CEC791136A83EEC4B91D39718BDF9D82", "TRY04D", "TRY04I")}
LEVELS = {lv: (m, inst) for m, (_, _, d, i) in CANDIDATES.items() for lv, inst in ((d, False), (i, True))}
NUMBER = 1                     # the piece's number (each try-out map is one piece: tags 10000 +)
# Doom's door types: by hand (the sector behind the line), by tag
MANUAL_DOORS = {1, 26, 27, 28, 31, 32, 33, 34, 117, 118}
TAG_DOORS = {2, 3, 4, 16, 29, 42, 46, 50, 61, 63, 75, 76, 86, 90, 99, 103, 105, 106, 107, 108, 109, 110, 111, 112, 113,
             114, 115, 116, 133, 134, 135, 136, 137}
LIQUID = ("NUKAGE", "FWATER", "BLOOD", "SLIME0", "LAVA")     # (SLIME09 to 16 are rock and metal, not liquid)
CRATES = ("CRATE1", "CRATE2", "CRATE3", "CRATWIDE", "CRATINY", "CRATELIT")
CRATE_FLATS = ("CRATOP",)
COMPUTER = ("COMP", "SPACEW", "TEKWALL")
CLOSET, NARROW, ELONGATE, HIGH = 160, 192, 2.5, 160
# by hand (step 2b): id's textures that wear the archive's stacks besides crates and books (MAP10: the back walls of the
# store's bays, which only the bays wear: empty bays did not read as a store)
STACKS = {"MAP10": ("SHAWN3",)}
KEEP_THINGS = {1, 14}          # the Institute's look: the player's start and the teleporters' destinations stay
SKY = ("SKY1", "SKY2")         # id's look, the Institute's (MAP19's: the city)
# by hand (step 2b): map -> [(kind, sectors)], each a place of its own; what no place by hand holds is read as above
HAND = {
    "MAP10": [
        ("lobby", (134, 135, 136, 133, 132, 131, 130, 129, 126, 125)),      # the start's room and its stair east
        ("corridor", (137, 138)),                                           # the side way from the start's room
        ("lab", (128,)),                                                    # its octagonal closet (id's TEKWALL6)
        ("corridor", (123, 124)),                                           # from the stair south to the round hall
        ("canteen", (24, 25, 46)),                                          # the grey room east of it
        ("pump", (139, 127, 119, 140, 120, 121, 122)),                      # the nukage by the start, its channel, the pad
        ("corridor", (117,)),                                               # the cave way south-west of the round hall
        ("hall", (118, 109)),                                               # the round cave
        ("corridor", (156, 150, 155, 154, 153)),                            # from it to the octagon
        ("hall", (96, 47, 95)),                                             # the round hall, its opening to the sky
        ("pump", (98, 112, 110, 111, 113, 114, 115, 116)),                  # its four pods of nukage
        ("corridor", (99, 97)),                                             # from the round hall east to the yard
        ("corridor", (107, 108, 159)),                                      # the neck from the round hall to the octagon
        ("hall", (40, 41, 48, 102, 103, 104, 105, 106, 42, 43, 44, 63, 64, 65)),    # the yard (sky), its two doors
        ("archive", (0, 1, 2, 3, 4, 7, 8, 9, 10, 11, 13, 14, 16, 17, 18, 19, 20, 21, 22, 23, 31, 32, 33, 35, 36, 38, 39,
                     45, 50, 51, 53, 77, 82, 83)),                          # the store and its bays
        ("cloakroom", (5, 6)), ("cloakroom", (12, 15)), ("cloakroom", (34, 37)), ("cloakroom", (49, 52)),
        ("lab", (26, 27, 28, 29, 30)),                                      # the store's east room behind its doors
        ("corridor", (78, 79, 80, 81, 85)),                                 # from the store south to the hall
        ("hall", (62, 73, 84, 90, 91, 92)),                                 # the big hall south-east
        ("cloakroom", (86, 87)), ("cloakroom", (88, 89)), ("cloakroom", (93, 94)),
        ("corridor", (74, 75, 76)),                                         # the curved way
        ("canteen", (70,)), ("cloakroom", (71, 72)),
        ("hall", (58,)),                                                    # the cross-shaped hall south
        ("lobby", (60, 61)),
        ("corridor", (175, 176, 177, 178)),                                 # the lift down from it
        ("corridor", (66, 67, 68, 69)),
        ("lab", (54, 55, 56, 57, 59, 100, 101)),                            # the tall room with the steps and the console
        ("canteen", (157, 158, 163, 160, 161, 162, 164, 165, 166)),         # the octagon
        ("corridor", (167, 168, 169, 170, 171, 184, 185, 172, 173, 174)),   # the stair south-west of the octagon
        ("hall", (179, 183, 180, 181, 182)),                                # the cave room south-west
        ("lobby", (141, 142, 143, 146, 147, 148)), ("canteen", (144, 145)), # the two narrow rooms west
        ("cloakroom", (149, 151, 152)),                                     # id's exit closet
    ],
    "MAP04": [
        ("lobby", (62, 63, 64, 61)),                                        # the start's room
        ("corridor", (59, 60)),                                             # south from it
        ("archive", (37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 49, 57, 50, 78, 77)),     # the crates (the store)
        ("canteen", (48, 51, 52, 55, 56, 79)),
        ("lab", (0, 1, 2, 3, 4, 53, 54, 58)),
        ("corridor", (5, 6)),
        ("corridor", (7, 8, 9, 10, 12, 16)),
        ("corridor", (11, 86, 87, 88, 90, 91)),                             # and the stair south to the console room
        ("canteen", (15,)), ("corridor", (69, 70, 71, 72, 73)), ("corridor", (74, 75, 76)),
        ("corridor", (13, 14, 21, 22, 89)),                                 # the steps down to the pool
        ("pump", (24, 25, 26)),                                             # the pool
        ("canteen", (17, 18, 19, 20, 23, 27, 28, 29, 30, 33, 34)),          # the room by the pool
        ("cloakroom", (35, 36)),
        ("corridor", (31, 32, 84)),
        ("lab", (80, 81, 82, 83, 85)),                                      # the console room (computer walls)
        ("lobby", (65, 66, 67, 68)),                                        # the room before the trenches
        ("hall", (92, 110, 98, 106, 95, 96, 120, 121)),                     # the two trenches, the focus
        ("lab", (107, 100, 108, 109, 101, 102, 103, 104, 105)),
        ("lab", (111, 114, 112, 113, 115, 116, 117, 118, 119)),
        ("cloakroom", (93, 94, 97, 99)),                                    # id's exit room
    ],
}
# the views: map -> [(x, y, angle, what it shows)], id's coordinates; the first is id's start at id's angle
VIEWS = {
    "MAP10": [
        (-1312, 2080, 0, "id's start, as the player first sees it: the start's room, its stair east"),
        (900, -700, 45, "the biggest room, the hall south-east, from its south-west corner"),
        (-640, 2040, 270, "a corridor along its length: the way south from the start's stair to the round hall"),
        (544, -100, 90, "open to the sky: the yard between the two wings, north along it"),
        (-608, 780, 90, "open to the sky: the round hall's opening, north from between its pods"),
        (-1200, 1300, 100, "liquid: the nukage by the start, from the floor of its cave"),
        (-400, 450, 165, "liquid: the round hall's west pods, from its middle"),
        (-608, 40, 270, "through a 128 doorway: from the round hall south through the neck into the octagon"),
        (-330, -1120, 0, "through a 128 doorway: from the octagon east into the cross-shaped hall"),
        (1800, 1080, 135, "the store (the bays, top right of the plan) from its south-east corner"),
        (-540, -1600, 180, "a stair: up west from below the octagon into the cave room"),
        (1500, -1400, 45, "a plain small room (the grey room south-east, 70)"),
        (96, -700, 90, "a change of level: the tall room's steps up to the console"),
    ],
    "MAP04": [
        (-864, 1648, 225, "id's start, as the player first sees it"),
        (-1250, 1440, 180, "the biggest place: the two trenches (the focus) from the room east of them"),
        (-440, 336, 180, "a corridor along its length: the long lit way south (32), west"),
        (-200, 700, 180, "liquid: the pool, from the room east of it"),
        (-544, 980, 270, "through a doorway (64): from the corridor south down the steps to the pool"),
        (-420, 992, 0, "through a doorway (64): east from the corridor into the blue door's hall"),
        (-380, 1780, 0, "the store with the crates, east across it"),
        (-800, 940, 270, "a stair: up south to the console room"),
        (-560, 1420, 45, "a plain room (the dark room west of the store)"),
        (-700, 560, 180, "the console room (id's computer walls), west"),
        (-1440, 1560, 270, "the trenches from the room north of them, south"),
    ],
}
NOTES = []


# --- reading the map ----------------------------------------------------------------------------------------------
def piece(wadf, xl, m):
    p = C.Piece(wadf, xl, m, NUMBER, 0, 0, start=True)
    if p.sum != CANDIDATES[m][1]:
        raise ValueError(f"{m} in this doom2.wad is not the one the try-out's indices were taken from ({p.sum})")
    return p


def doors(p):
    """id's door sectors that stand shut: behind a door line, or tagged by one."""
    D = p.doom
    out, tags = set(), set()
    for l in D["lines"]:
        if l["special"] in MANUAL_DOORS and l["back"] != 0xFFFF:
            out.add(D["sides"][l["back"]]["sector"])
        if l["special"] in TAG_DOORS and l["tag"]:
            tags.add(l["tag"])
    out |= {i for i, s in enumerate(D["sectors"]) if s["tag"] in tags}
    return sorted(s for s in out if D["sectors"][s]["ceil"] <= D["sectors"][s]["floor"])


def geometry(p):
    """sector -> area, box (x1, y1, x2, y2); line lengths; neighbours by two-sided lines."""
    area, box, nb = {}, {}, {}
    for i, l in enumerate(p.lines):
        a, b = p.verts[l["v1"]], p.verts[l["v2"]]
        cr = (a[0] * b[1] - b[0] * a[1]) / 2
        f = p.sides[l["sidefront"]]["sector"]
        k = p.sides[l["sideback"]]["sector"] if "sideback" in l else None
        area[f] = area.get(f, 0) - cr
        if k is not None:
            area[k] = area.get(k, 0) + cr
            if k != f:
                nb.setdefault(f, set()).add(k)
                nb.setdefault(k, set()).add(f)
        for s in (f, k):
            if s is None:
                continue
            x1, y1, x2, y2 = box.get(s, (1e9, 1e9, -1e9, -1e9))
            box[s] = (min(x1, a[0], b[0]), min(y1, a[1], b[1]), max(x2, a[0], b[0]), max(y2, a[1], b[1]))
    return {s: abs(v) for s, v in area.items()}, box, nb


def rooms(p, m, hand=True):
    """[(kind, [sectors], why)]: the map's places (see the docstring); hand=False: the automatic pass alone."""
    D = p.doom
    shut = set(doors(p))
    area, box, nb = geometry(p)
    secs = [i for i, s in enumerate(p.sectors) if s is not None]
    places = [(kind, list(q)) for kind, q in (HAND.get(m, ()) if hand else ())]
    of = {}
    for k, (_, q) in enumerate(places):
        for s in q:
            assert s not in of, f"{m}: sector {s} in two places by hand"
            of[s] = k
    nhand = len(places)
    parts = [q for _, q in places]
    for s in secs:                               # the rest: parts between doors
        if s in shut or s in of:
            continue
        parts.append([s])
        of[s] = len(parts) - 1
        st = [s]
        while st:
            u = st.pop()
            for w in nb.get(u, ()):
                if w not in shut and w not in of:
                    of[w] = of[s]
                    parts[of[s]].append(w)
                    st.append(w)
    size = [sum(area[s] for s in q) for q in parts]
    for s in sorted(shut - set(of)):             # a door goes with its smaller neighbour
        near = sorted({of[w] for w in nb.get(s, ()) if w in of}, key=lambda k: size[k])
        k = near[0] if near else None
        if k is None:
            parts.append([])
            size.append(0)
            k = len(parts) - 1
        of[s] = k
        parts[k].append(s)
        size[k] += area[s]
    start = next(t for t in D["things"] if t["type"] == 1)
    ssec = p.sector_at((start["x"], start["y"]))
    lines_of = {}
    for i, l in enumerate(p.lines):
        a, b = p.verts[l["v1"]], p.verts[l["v2"]]
        n = math.hypot(b[0] - a[0], b[1] - a[1])
        f = of[p.sides[l["sidefront"]]["sector"]]
        k = of[p.sides[l["sideback"]]["sector"]] if "sideback" in l else None
        if f != k:
            lines_of.setdefault(f, []).append(n)
            if k is not None:
                lines_of.setdefault(k, []).append(n)
    nbp = {}
    for s, ws in nb.items():
        for w in ws:
            if of[s] != of[w]:
                nbp.setdefault(of[s], set()).add(of[w])
    side_tex = {}
    for sd in p.sides:
        for q in ("texturetop", "texturemiddle", "texturebottom"):
            if sd.get(q):
                side_tex.setdefault(of[sd["sector"]], []).append(sd[q])
    kinds, why = [None] * len(parts), [""] * len(parts)
    for k, q in enumerate(parts):
        A = size[k]
        P = sum(lines_of.get(k, ()))
        h = P / 2
        w = (h - math.sqrt(max(0.0, h * h - 4 * A))) / 2 if A else 0
        L = A / w if w else 0
        x1 = min(box[s][0] for s in q); y1 = min(box[s][1] for s in q)
        x2 = max(box[s][2] for s in q); y2 = max(box[s][3] for s in q)
        liquid = sum(area[s] for s in q if D["sectors"][s]["ftex"].startswith(LIQUID))
        tex = side_tex.get(k, [])
        crates = sum(1 for t in tex if t in CRATES) + sum(1 for s in q if D["sectors"][s]["ftex"].startswith(CRATE_FLATS))
        comp = sum(1 for t in tex if t.startswith(COMPUTER))
        roofed = [s for s in q if D["sectors"][s]["ctex"] != "F_SKY1" and s not in shut]
        ra = sum(area[s] for s in roofed)
        hm = sum(area[s] * (D["sectors"][s]["ceil"] - D["sectors"][s]["floor"]) for s in roofed) / ra if ra else 0
        m_ = f"{len(q)} sectors, area {A:.0f}, box {x2 - x1}x{y2 - y1}, as wide as {w:.0f} by {L:.0f}, liquid " \
             f"{liquid / A if A else 0:.0%}, crates {crates}, computer walls {comp}, mean height {hm:.0f}"
        if k < nhand:
            kinds[k], why[k] = places[k][0], "by hand; " + m_
        elif ssec in q:
            kinds[k], why[k] = "lobby", "the start's room; " + m_
        elif x2 - x1 <= CLOSET and y2 - y1 <= CLOSET:
            kinds[k], why[k] = "cloakroom", "a closet; " + m_
        elif A and liquid / A > 0.5:
            kinds[k], why[k] = "pump", "liquid; " + m_
        elif crates >= 2:
            kinds[k], why[k] = "archive", "crates; " + m_
        elif w <= NARROW and L >= ELONGATE * w:
            kinds[k], why[k] = "corridor", "narrow; " + m_
        elif comp >= 2:
            kinds[k], why[k] = "lab", "computer walls; " + m_
        elif hm > HIGH:
            kinds[k], why[k] = "hall", "high; " + m_
        else:
            why[k] = m_
    for k in sorted(range(len(parts)), key=lambda k: -size[k]):     # the rest by turns
        if kinds[k] is None:
            near = {kinds[j] for j in nbp.get(k, ())}
            kinds[k] = "canteen" if "canteen" not in near else "lobby" if "lobby" not in near else "canteen"
            why[k] = "by turns; " + why[k]
    return [(kinds[k], sorted(q), why[k]) for k, q in enumerate(parts) if q]


# --- the two looks ------------------------------------------------------------------------------------------------
def open_doors(p):
    shut = doors(p)
    H.arches(p, shut, {0: dict(sector=-1)})
    p.notes.append(f"{len(shut)} door sectors open as arches: {shut}")
    return shut


class _Patched:
    """look27's module tables for one call of look27.apply on another map (restored after)."""

    def __init__(self, **kw):
        self.kw, self.old = kw, {}

    def __enter__(self):
        for k, v in self.kw.items():
            self.old[k] = getattr(look27, k)
            setattr(look27, k, v)

    def __exit__(self, *a):
        for k, v in self.old.items():
            setattr(look27, k, v)


def institute(p, m):
    """The Institute's look on the whole map p (its doors already open)."""
    gone = 0
    for i, t in enumerate(p.things):
        if t is not None and t["type"] not in KEEP_THINGS:
            p.things[i] = None
            gone += 1
    for s in p.sectors:
        if s is not None:
            s["lightlevel"] = min(240, s["lightlevel"] + H.EVE_LIGHT)
    rs = rooms(p, m)
    places = {f"R{k}": (kind, tuple(q)) for k, (kind, q, _) in enumerate(rs)}
    # the pump room's caged lamp (KQ) on the biggest roofed sector of the first pump room, if there is one
    area, _, _ = geometry(p)
    pumps = [s for kind, q, _ in rs if kind == "pump" for s in q if p.sectors[s]["textureceiling"] != look27.SKY]
    lamp = max(pumps, key=lambda s: area[s]) if pumps else None
    keep = None if lamp is not None else rs[0][1][0]
    ls = lamp if lamp is not None else keep
    with _Patched(PLACES=places, PICTURES=(), LAMP_SECTOR=(ls, 32), LOOK_SECTOR=ls, LIQUID=LIQUID,
                  BOOKS=look27.BOOKS + CRATES + STACKS.get(m, ())):
        look27.apply(p, {}, 1)
        notes = list(look27.NOTES)
    p.sectors[ls].pop("user_look27", None)
    if lamp is None:                     # (no pump room: the lamp's sector back to its row's ceiling, unpanned)
        s = p.sectors[keep]
        kind = next(kind for kind, q, _ in rs if keep in q)
        s["textureceiling"] = look27.T(look27.ROWS[kind][2])
        for q in ("xpanningceiling", "ypanningceiling"):
            s[q] = float((s.get(q, 0) - 32) % 64)
            if not s[q]:
                del s[q]
    count = {}
    for kind, q, _ in rs:
        count[kind] = count.get(kind, 0) + len(q)
    NOTES.append(f"{m} in the Institute's look: {gone} things out; sectors by kind: "
                 + ", ".join(f"{k} {n}" for k, n in sorted(count.items())))
    NOTES.extend(n.replace("MAP27 the eve's look", m) for n in notes[1:])


def levels(wadf, xl, want=lambda name: True):
    """The try-out levels (classic.levels() adds them when AJAR_LOOKTRY=1): name -> ([piece], None)."""
    out = {}
    NOTES.clear()
    for lv, (m, inst) in LEVELS.items():
        if not want(lv):
            continue
        p = piece(wadf, xl, m)
        open_doors(p)
        if inst:
            institute(p, m)
        out[lv] = ([p], None)
    for n in NOTES:
        print("    looktry: " + n)
    return out


# --- the package: MAPINFO and the tour ----------------------------------------------------------------------------
MAPINFO = """// tools/looktry.py: try-out maps, not levels of the game (AJAR_LOOKTRY=1)
"""
TOUR = """version "4.10"
// tools/looktry.py's tour (a try-out): with ajar_autotest set, view n at tic 20 + 70 n, level, at the floor
class LookTryTour : EventHandler
{
	int tic;
	Array<double> cx, cy, ca;
	override void WorldLoaded(WorldEvent e)
	{
		string all = "";
%(cases)s
		Array<string> v;
		all.Split(v, ";");
		for (int i = 0; i < v.Size(); i++)
		{
			Array<string> q;
			v[i].Split(q, ",");
			if (q.Size() < 3) continue;
			cx.Push(q[0].ToDouble()); cy.Push(q[1].ToDouble()); ca.Push(q[2].ToDouble());
		}
	}
	override void WorldTick()
	{
		if (CVar.GetCVar("ajar_autotest").GetInt() == 0) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		tic++;
		if (tic == 1) mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		if (tic < 20 || (tic - 20) %% 70) return;
		int n = (tic - 20) / 70;
		if (n >= cx.Size())
		{
			if (n == cx.Size()) Console.Printf("AJARTEST info looktry %%s: %%d views done", level.mapname, n);
			return;
		}
		Vector2 p = (cx[n], cy[n]);
		Sector s = level.PointInSector(p);
		double z = s.floorplane.ZatPoint(p);
		mo.SetOrigin((p.x, p.y, z), false);
		mo.angle = ca[n];
		mo.pitch = 0;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		FLineTraceData d;
		mo.LineTrace(ca[n], 8192, 0, TRF_THRUACTORS, mo.player.viewheight, data: d);
		Console.Printf("AJARTEST info looktry %%s view %%d: (%%.0f,%%.0f) angle %%.0f, sector %%d, floor %%.0f, ceiling %%.0f, eye %%.0f over the floor, ahead %%.0f to %%s",
			level.mapname, n + 1, p.x, p.y, ca[n], s.Index(), z, s.ceilingplane.ZatPoint(p), mo.player.viewheight, d.Distance,
			d.HitLine ? String.Format("line %%d (%%s)", d.HitLine.Index(), TexMan.GetName(d.HitTexture)) : String.Format("a plane (%%d)", d.HitType));
	}
}
"""
SHOT_WAIT, VIEW_TICS = 55, 70      # the cfg's first screenshot 55 tics in (the view is posed at 20), then every 70


def mapinfo():
    out = [MAPINFO]
    for lv, (m, inst) in LEVELS.items():
        name = CANDIDATES[m][0]
        out.append(f'map {lv} "Try-out: {name} ({m}), {"the Institute" if inst else "id"}\'s look"\n{{\n'
                   f'\tnext = "{lv}"\n\tsky1 = "{SKY[inst]}", 0\n\tnointermission\n\tEventHandlers = "LookTryTour"\n}}\n')
    return "\n".join(out)


def tour():
    cases = []
    for m, views in VIEWS.items():
        d, i = CANDIDATES[m][2], CANDIDATES[m][3]
        s = ";".join(f"{x},{y},{a}" for x, y, a, _ in views)
        cases.append(f'\t\tif (level.mapname ~== "{d}" || level.mapname ~== "{i}") all = "{s}";')
    return TOUR % dict(cases="\n".join(cases))


def cfg(m):
    n = len(VIEWS[m])
    return ("con_notifylines 0; con_notifytime 0; screenblocks 12; togglehud; r_drawplayersprites 0; crosshair 0; "
            f"wait {SHOT_WAIT}; screenshot; " + f"wait {VIEW_TICS}; screenshot; " * (n - 1) + "wait 40; quit\n")


def build(out):
    os.environ["AJAR_LOOKTRY"] = "1"
    os.environ["AJAR_CLASSIC_ONLY"] = ",".join(LEVELS)
    C.build(out)
    import zipfile
    with zipfile.ZipFile(out, "a", zipfile.ZIP_DEFLATED) as z:
        z.writestr("mapinfo.txt", mapinfo())
        z.writestr("zscript.zs", tour())
    d = os.path.dirname(os.path.abspath(out))
    for lv, (m, _) in LEVELS.items():
        with open(os.path.join(d, f"{lv}.cfg"), "w") as f:
            f.write(cfg(m))
    print(f"looktry: {out}, the tour's cfgs beside it")


# --- looking at it ------------------------------------------------------------------------------------------------
KIND_COLOUR = {"lobby": (232, 214, 170), "corridor": (200, 200, 200), "canteen": (240, 180, 150),
               "cloakroom": (190, 150, 220), "archive": (150, 190, 240), "lab": (150, 230, 170), "hall": (240, 240, 120),
               "pump": (110, 200, 200), "way": (220, 140, 200)}


def show_rooms(names):
    wadf, xl = C.Wad(C.IWAD), C.Xlat()
    for m in names:
        p = piece(wadf, xl, m)
        print(m, CANDIDATES[m][0], "doors", doors(p))
        rs = rooms(p, m)
        count = {}
        for k, (kind, q, why) in enumerate(rs):
            count[kind] = count.get(kind, 0) + len(q)
            print(f"  R{k} {kind}: {why}\n      sectors {q}")
        print("  sectors by kind:", count)
        for n, (x, y, a, what) in enumerate(VIEWS[m]):
            s = p.sector_at((x, y))
            kind = next((kind for kind, q, _ in rs if s in q), None)
            print(f"  view {n + 1:02d}: ({x}, {y}) {a}: sector {s} ({kind}): {what}")


def plan(d, names=None):
    from PIL import Image, ImageDraw
    wadf, xl = C.Wad(C.IWAD), C.Xlat()
    for m in names or CANDIDATES:
        p = piece(wadf, xl, m)
        rs = rooms(p, m)
        kind_of = {s: (k, kind) for k, (kind, q, _) in enumerate(rs) for s in q}
        x0, y0, x1, y1 = p.bounds()
        PX = 1800
        sc = (PX - 40) / max(x1 - x0, y1 - y0)
        W, Hh = int((x1 - x0) * sc) + 40, int((y1 - y0) * sc) + 40
        P = lambda x, y: ((x - x0) * sc + 20, (y1 - y) * sc + 20)
        im = Image.new("RGB", (W, Hh), (255, 255, 255))
        dr = ImageDraw.Draw(im)
        edges = {}
        for l in p.lines:
            a, b = P(*p.verts[l["v1"]]), P(*p.verts[l["v2"]])
            for k in ("sidefront", "sideback"):
                if k in l:
                    edges.setdefault(p.sides[l[k]]["sector"], []).append((a, b))
        shut = set(doors(p))
        for s, es in edges.items():
            k, kind = kind_of[s]
            col = KIND_COLOUR[kind]
            S = p.doom["sectors"][s]
            if S["ctex"] == "F_SKY1":
                col = tuple(int(c * 0.6 + v * 0.4) for c, v in zip(col, (90, 140, 255)))
            if S["ftex"].startswith(LIQUID):
                col = tuple(int(c * 0.5 + v * 0.5) for c, v in zip(col, (60, 200, 60)))
            if s in shut:
                col = (120, 120, 120)
            ys = [q[1] for e in es for q in e]
            for y in range(int(min(ys)), int(max(ys)) + 1):
                yy = y + 0.5
                xs = sorted(ax + (yy - ay) * (bx - ax) / (by - ay) for (ax, ay), (bx, by) in es
                            if (ay <= yy < by) or (by <= yy < ay))
                for j in range(0, len(xs) - 1, 2):
                    dr.line([(xs[j], y), (xs[j + 1], y)], fill=col)
        for l in p.lines:
            a, b = P(*p.verts[l["v1"]]), P(*p.verts[l["v2"]])
            two = "sideback" in l
            dr.line([a, b], fill=(160, 160, 160) if two else (0, 0, 0), width=1 if two else 2)
        for s, es in edges.items():
            xs = [q[0] for e in es for q in e]
            ys = [q[1] for e in es for q in e]
            dr.text(((min(xs) + max(xs)) / 2 - 6, (min(ys) + max(ys)) / 2 - 5), str(s), fill=(90, 0, 0))
        for k, (kind, q, _) in enumerate(rs):
            biggest = max(q, key=lambda s: len(edges[s]))
            xs = [v[0] for e in edges[biggest] for v in e]
            ys = [v[1] for e in edges[biggest] for v in e]
            dr.text(((min(xs) + max(xs)) / 2 - 20, (min(ys) + max(ys)) / 2 + 6), f"R{k} {kind}", fill=(0, 0, 140))
        # grid every 256 (labels every 512)
        for gx in range(int(x0 // 512 * 512), int(x1) + 1, 512):
            dr.text((P(gx, y1)[0], 2), str(gx), fill=(0, 120, 0))
        for gy in range(int(y0 // 512 * 512), int(y1) + 1, 512):
            dr.text((0, P(x0, gy)[1]), str(gy), fill=(0, 120, 0))
        for n, (x, y, a, _) in enumerate(VIEWS[m]):
            cx, cy = P(x, y)
            r = math.radians(a)
            dr.line([(cx, cy), (cx + 30 * math.cos(r), cy - 30 * math.sin(r))], fill=(255, 0, 0), width=3)
            dr.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(255, 0, 0))
            dr.text((cx + 6, cy + 4), str(n + 1), fill=(200, 0, 0))
        im.save(os.path.join(d, f"plan_{m}.png"))
        print(m, W, Hh)


def sheets(raw, out):
    """raw/<level>/Screenshot_*.png (one a view, in order) -> out/<map>/doom_NN.jpg, inst_NN.jpg, views.txt and
    out/sheet_<map>.jpg (a row a view: id's look left, the Institute's right)."""
    import glob
    from PIL import Image, ImageDraw
    for m, (name, _, d, i) in CANDIDATES.items():
        o = os.path.join(out, m)
        os.makedirs(o, exist_ok=True)
        pics = {}
        for lv, pre in ((d, "doom"), (i, "inst")):
            shots = sorted(glob.glob(os.path.join(raw, lv, "Screenshot_*.png")))
            if len(shots) != len(VIEWS[m]):
                print(f"{lv}: {len(shots)} screenshots for {len(VIEWS[m])} views")
            for n, f in enumerate(shots[:len(VIEWS[m])]):
                im = Image.open(f).convert("RGB")
                im = im.resize((819, round(im.height * 819 / im.width)), Image.LANCZOS)
                q = os.path.join(o, f"{pre}_{n + 1:02d}.jpg")
                im.save(q, quality=88)
                pics[(pre, n)] = im
        with open(os.path.join(o, "views.txt"), "w") as f:
            f.write(f"{m} {name}: the same camera in id's look (doom_NN.jpg) and the Institute's (inst_NN.jpg); "
                    f"id's coordinates, the eye 41 over the floor, level\n")
            for n, (x, y, a, what) in enumerate(VIEWS[m]):
                f.write(f"{n + 1:02d}  {what}  [({x}, {y}), facing {a}]\n")
        tw = 560
        th = round(tw * 512 / 819)
        S = Image.new("RGB", (2 * tw + 12, len(VIEWS[m]) * (th + 4) + 30), (30, 30, 30))
        dr = ImageDraw.Draw(S)
        dr.text((6, 8), f"{m} {name}: id's look (left), the Institute's look (right)", fill=(255, 255, 255))
        for n in range(len(VIEWS[m])):
            y = 30 + n * (th + 4)
            for c, pre in enumerate(("doom", "inst")):
                im = pics.get((pre, n))
                x = 4 + c * (tw + 4)
                if im:
                    S.paste(im.resize((tw, round(tw * im.height / im.width)), Image.LANCZOS), (x, y))
                dr.rectangle((x, y, x + 28, y + 16), fill=(0, 0, 0))
                dr.text((x + 5, y + 2), f"{n + 1:02d}", fill=(255, 255, 0))
        S.save(os.path.join(out, f"sheet_{m}.jpg"), quality=85)
        print(m, len(pics), "pictures")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "build":
        build(a[1])
    elif a[0] == "rooms":
        show_rooms(a[1:] or list(CANDIDATES))
    elif a[0] == "plan":
        plan(a[1], a[2:] or None)
    elif a[0] == "sheets":
        sheets(a[1], a[2])
