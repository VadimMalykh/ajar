"""MAP22's looks, the map's side. tools/map_dayreturn.py calls apply() once the map is built and checked:
AJAR_TOWN 0 is the plain level as it was (this file is not imported), 1, 2, 3 one look for every group (the look
board's builds), unset or "mix" the table MIX below: Vadim's picks, and the level in the game, since
map_dayreturn.TOWN_DEFAULT is "mix" (chosen 2026-11-29).

The art is tools/gfx_look22.py (the slots, shared) and tools/gfx_look22_<n>.py (each look's painters). This file says
which slot each surface of THEN wears, where the pictures hang and where the decor things stand: the same for every
look. A surface's group goes by what it is (the plain texture it wears THEN) and where it is.

The rule: nothing moves. A look changes THEN's wall textures and their offsets, its flats, hangs pictures on pieces
cut out of one-sided walls (a line split, never a new sector), swaps the texture of THEN's sky transfer line and
adds decor things after every other thing of the map. Sectors, heights, lights, tags, specials, line flags, every
other thing: the same. NOW is not touched at all; nor are THEN's indoor places (the hotel, the station, the theatre,
the museum's rooms, the observatory, the night room and its stair; the shut kiosk's bare room, seen only through
its window, is: it wears the shelter's steel), the frames and their trim, far sides, door
leaves, the clocked door, the colour doors, the route board, the museum's door's face (AJQMD1), the bus's route
plates' words, Doom's stone. tools/look22_compare.py checks it.

Groups (Vadim picks a look per group): square (the open ground of both stops and the lane: the fence, the museum's
side and canopy edge, asphalt, slabs, the benches), stop (the shelter, its edge, the timetable, the brass door's
skin, the kiosk's front and edge, the soffits), depot (its brick, the gate's edge, floor, the parked buses' roofs,
the benches' wood, the fitters' tag's wall), buses (the new 10 and 20, everywhere THEN: a look's BUS), sky (THEN's
sky transfer's texture), pictures (what hangs THEN), things (the decor sprites THEN).

Walls are laid by world position along the wall, each texture's row 0 at its z0 (found from where it is shown, as
tools/dogs23.py does), pegged by Doom's rules on the lines' own flags (which the look does not change).
"""
import math
import os

import gfx_look22
from power33 import _dot, _line_key, oriented

GROUPS = ("square", "stop", "depot", "buses", "sky", "pictures", "things")
# MAP22's look as Vadim picked it from the look board, group -> look (1 Working Day, 2 Holiday, 3 New Town).
# 2026-11-29: "1 Working day is good, let's go": Working Day for every group. A change of mind is a change of this
# line (a group left plain, 0, is not built: every group wears a look).
MIX = dict(square=1, stop=1, depot=1, buses=1, sky=1, pictures=1, things=1)

DECOR_T = {k: v["ednum"] for k, v in gfx_look22.SPRITES.items()}         # town.zs: AjarTownTub, ... Bin, Stand, Kit
B36 = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
NOTES = []                                   # where each picture and thing is (the build prints them)

# THEN's places a look dresses (NOW's coordinates): the square with the shelter and the lane, the depot, the other
# stop; a sector there is dressed if it is one of the town's own (its wall one of these), not a frame, a door, the
# night room or the museum's rooms
BY = 3168                                    # the 20's south face (map_dayreturn.BY)
PLACES = {"square": (-640, -640, 640, 448), "depot": (-512, 448, 512, 992), "stop2": (-640, BY - 288, 640, BY + 432),
          "kiosk": (-464, -848, -240, -656)}     # the shut kiosk's room behind its window (PLAN.md, "MAP22: the kiosk's
                                                 # shutter"): the shelter's steel
TOWN_WALLS = {"AJQF", "AJQMP", "AJQK", "AJQS", "AJQB", "AJEUS", "AJFUS"}
DEPOT_FLOOR = 544                            # NOW's y from which a sector is the depot's (its floor D = 48)
BUS_LIVERIES = ("E", "F")                    # THEN's buses (gfx_dayreturn.LIVERIES)

WALL_OF = {}                                 # a plain texture THEN -> the slot that takes its place
for _slot, _s in gfx_look22.SLOTS.items():
    for _was in _s["was"]:
        WALL_OF[_was] = _slot
FLAT_OF = {s["was"]: k for k, s in gfx_look22.FLATS.items()}


def setting(default="0"):
    """AJAR_TOWN: 0 (the plain level), 1, 2 or 3 (that look for every group), mix (MIX)."""
    v = (os.environ.get("AJAR_TOWN") or default).strip()
    if v == "0":
        return 0
    if v == "mix":
        assert MIX, "AJAR_TOWN=mix: no look has been chosen yet (look22.MIX)"
        return "mix"
    assert v in ("1", "2", "3"), f"AJAR_TOWN={v}: unset, 0, 1, 2, 3 or mix"
    return int(v)


class Look:
    """The textures a look (or the mix) asks for: walls (a slot at a time, with parameters), pictures, flats, the
    sky, the buses' pieces, sprites; and the faces of the map that wear a picture."""

    def __init__(self, n):
        self.n = n
        self.looks = dict(MIX) if n == "mix" else {g: n for g in GROUPS}
        self.tex = {}                 # name -> spec
        self.keys = {}
        self.count = {}
        self.flats = {}               # name -> (look, slot)
        self.sprites = set()          # kinds
        self.faces = []
        self.problems = []
        self.collect = False
        self.bus = gfx_look22.has_bus(self.looks["buses"])
        self.bus_names = set()
        self.sky_name = f"AJJ{self.looks['sky']}SKY"

    def wall(self, slot, **params):
        s = gfx_look22.SLOTS[slot]
        lk = self.looks[s["group"]]
        key = ("wall", lk, slot, tuple(sorted(params.items())))
        if key not in self.keys:
            i = self.count[(lk, slot)] = self.count.get((lk, slot), -1) + 1
            name = f"AJJ{lk}{slot}{B36[i]}"
            self.keys[key] = name
            self.tex[name] = dict(kind=s["kind"], look=lk, slot=slot, W=64, params=params, lo=1e9, hi=-1e9)
        return self.keys[key]

    def flat(self, slot):
        lk = self.looks[gfx_look22.FLATS[slot]["group"]]
        name = f"AJJ{lk}{slot}"
        self.flats[name] = (lk, slot)
        return name

    def pic(self, kind, w, base, **params):
        assert kind in gfx_look22.PICTURES, kind
        lk = self.looks["pictures"]
        i = self.count[(lk, "P")] = self.count.get((lk, "P"), -1) + 1
        name = f"AJJ{lk}P{B36[i // 36]}{B36[i % 36]}"
        self.tex[name] = dict(kind="pic", look=lk, pic=kind, w=w, base=base, params=params, lo=1e9, hi=-1e9,
                              shift=0)
        return name

    def bus_piece(self, name):
        """THEN's name for a new bus's piece (AJEUS1 -> AJJ<look>EUS1), when the look paints the buses."""
        nm = f"AJJ{self.looks['buses']}{name[2:]}"
        self.bus_names.add(nm)
        return nm


def is_bus(name):
    return name[:2] == "AJ" and name[2:3] in BUS_LIVERIES and (name[3:5] == "US" or (name[3:4] == "N" and
                                                                                    len(name) == 5))


def apply(S, n):
    """Dress THEN in the map of tools/map_dayreturn.py (the module S) in look n (1, 2, 3, or "mix": MIX)."""
    m = S.m
    L = Look(n)
    S.LOOKSPEC = L
    secs, polys = m.sectors, m.polys
    OFF = S.OFF[1]
    HALF = S.THEN_HALF

    def is_then(i):
        return min(p[1] for p in polys[i]) > HALF

    def nbox(i):
        p = polys[i]
        return (min(q[0] for q in p), min(q[1] for q in p) - OFF, max(q[0] for q in p), max(q[1] for q in p) - OFF)

    def within(b, box):
        return box[0] <= b[0] and b[2] <= box[2] and box[1] <= b[1] and b[3] <= box[3]

    # --- which sectors are the town's THEN, and their floor (the place's: the depot's brick dado stands over it)
    dressed = {}
    for i, s in enumerate(secs):
        if not is_then(i) or s["wall"] not in TOWN_WALLS:
            continue
        b = nbox(i)
        place = next((k for k, box in PLACES.items() if within(b, box)), None)
        if place is None:
            continue
        dressed[i] = dict(place=place, F=48 if b[1] >= DEPOT_FLOOR else 0)
    # --- the flats
    for i in dressed:
        s = secs[i]
        for key in ("ftex", "ctex"):
            slot = FLAT_OF.get(s[key])
            if slot == "BW" and dressed[i]["place"] != "depot":
                continue
            if slot:
                s[key] = L.flat(slot)

    # --- the sky: the transfer line's texture (its sectors and tags as they are)
    key = frozenset(((-256, -432 + OFF), (-256, -400 + OFF)))
    sky = m.lineprops[key]
    assert sky.get("special") == 190 and sky.get("upper") == "AJ22SKY", sky
    sky["upper"] = L.sky_name

    hang(S, L)
    decor(S, L)

    # --- the hook (after the map's own, `carried`, which sets the lines' flags): laid once to find the heights
    m.line_hook = make_hook(S, L, dressed, m.line_hook)
    L.collect = True
    m.parts()
    L.collect = False
    for name, t in L.tex.items():
        if t["hi"] < t["lo"]:
            t["lo"], t["hi"] = 0, 16
        t["z0"], t["H"] = int(math.ceil(t["hi"])), int(math.ceil(t["hi"]) - math.floor(t["lo"]))
    for name, t in L.tex.items():           # a picture is painted on its wall's texture: that texture's heights
        if t["kind"] == "pic":
            b = L.tex[t["base"]]
            t["basespec"] = dict(slot=b["slot"], W=b["W"], params=b["params"], look=b["look"])
            if (t["z0"], t["H"]) != (b["z0"], b["H"]):
                L.problems.append(f"{name} ({t['pic']}) shown {t['z0'] - t['H']}..{t['z0']}, its wall "
                                  f"{b['z0'] - b['H']}..{b['z0']}")
    assert not L.problems, L.problems[:8]
    what = (f"the mix ({', '.join(f'{g} {k}' for g, k in L.looks.items())})" if n == "mix"
            else f"the look {n} ({gfx_look22.NAMES.get(n, '?')})")
    kinds = {}
    for t in L.tex.values():
        kinds[t["kind"]] = kinds.get(t["kind"], 0) + 1
    S.MEASURE = getattr(S, "MEASURE", []) + [
        f"MAP22: {what}: {kinds.get('laid', 0)} walls, {kinds.get('edge', 0)} edges, {kinds.get('on', 0)} drawn on "
        f"walls, {kinds.get('pic', 0)} pictures, {len(L.flats)} flats, {len(L.sprites)} kinds of decor, "
        f"{len(L.bus_names)} pieces of the buses; {len(dressed)} sectors dressed, {len(L.faces)} faces"] + \
        ["    " + x for x in NOTES]


# =============================================================================================================
# THE PICTURES (group pictures; each painted over the wall it hangs on, in that place's look). Places in NOW's
# coordinates; `out` the way the viewer looks at it. All THEN.
# =============================================================================================================
POSTERS = [   # where the fence's poster pieces are (AJQFA today: NOW what is left of a poster; THEN the whole one)
    ((-192, -640), (-128, -640), (0, -1), "notice", "the square's south fence"),
    ((-448, 448), (-384, 448), (0, 1), "bill", "the lane's north fence, west"),
    ((256, 448), (320, 448), (0, 1), "hotel", "the lane's north fence, east"),
    ((640, 64), (640, 128), (1, 0), "museum", "the square's east fence"),
    ((-320, BY - 288), (-256, BY - 288), (0, -1), "planet", "the other stop's south fence, west"),
    ((384, BY - 288), (448, BY - 288), (0, -1), "notice", "the other stop's south fence, east"),
    ((-512, BY + 432), (-448, BY + 432), (0, 1), "bill", "the other stop's north fence"),
]
KIOSK_PAPER = ((-384, -640), (-320, -640), (0, -1))            # the kiosk's shut front, its middle piece
# (the depot's NO SMOKING on its east wall and the bay board on its west wall: since task depot-fence on the garage's
# wings' ground storey, drawn with the wings' faces, tools/gfx_depot.garage, square22.DRESSED)


def hang(S, L):
    m = S.m
    OFF = S.OFF[1]

    def pic(a, b, out, kind, base, note, cut):
        P0, P1 = oriented((a[0], a[1] + OFF), (b[0], b[1] + OFF), out)
        w = int(round(math.hypot(P1[0] - P0[0], P1[1] - P0[1])))
        name = L.pic(kind, w, base)
        if cut:
            m.cut(P0, P1)
        L.faces.append(dict(P0=P0, P1=P1, part="mid", name=name, w=w))
        NOTES.append(f"{kind} THEN: {name} on {a}-{b} (NOW's), {note}, looking {out}")

    for a, b, out, kind, note in POSTERS:               # (pieces of their own already: pieces() cuts them)
        pic(a, b, out, kind, L.wall("QF"), note, cut=False)
    pic(*KIOSK_PAPER, "paper", L.wall("KS"), "the kiosk's front", cut=True)
    L.wall("DB", F=48)      # (the depot's brick's names stay as other maps lay them: AJJ<n>DB0 the yard's, F 48, named
                            # first here until task depot-fence by the yard's two pictures; DB1 the lane's side, F 0)


# =============================================================================================================
# THE DECOR THINGS (group things): sprites, not solid, no tid, no special; appended after every other thing; THEN
# =============================================================================================================
SPOTS = [
    ("tub", 0, -384), ("tub", 0, 320), ("tub", 0, BY - 192),                      # between each pair of benches
    ("tub", -476, -456), ("tub", -476, -280),                                     # either side of the museum's door
    ("bin", -216, -384), ("bin", 208, -384), ("bin", -216, 320), ("bin", 216, 320),
    ("bin", -216, BY - 192), ("bin", 216, BY - 192),                              # at the benches' outer ends
    ("stand", 208, -232), ("stand", 0, BY - 268),                                 # one at each stop
    ("kit", 472, 916), ("kit", -280, 962),                                        # the depot: by the fitters' bench's
]                                                                                 # east end; in the west half


def decor(S, L):
    m = S.m
    OFF = S.OFF[1]
    lk = L.looks["things"]
    for kind, x, y in SPOTS:
        L.sprites.add(kind)
        m.thing(x, y + OFF, DECOR_T[kind], angle=0, args=(lk,))
        NOTES.append(f"thing {kind} THEN at {(x, y)} (NOW's)")


# =============================================================================================================
# THE HOOK
# =============================================================================================================
def make_hook(S, L, dressed, before):
    """udmf's line hook, after the map's own (`before`): on every side of a dressed sector THEN, each visible part
    that wears a plain texture of the town wears its slot instead (or a picture, on its face), laid by world
    position along the wall and pegged so that its row 0 stands at its z0 (Doom's pegging rules, as dogs23's hook);
    an edge, a piece drawn on a wall and a bus's piece keep the plain one's offsets."""
    m = S.m
    secs = m.sectors
    SKY = "F_SKY1"
    index = {}
    for fc in L.faces:
        index.setdefault(_line_key(fc["P0"], fc["P1"]), []).append(fc)

    def find(p, q):
        for fc in index.get(_line_key(p, q), ()):
            P0, P1 = fc["P0"], fc["P1"]
            d = (P1[0] - P0[0], P1[1] - P0[1])
            ln = math.hypot(*d)
            u = (d[0] / ln, d[1] / ln)
            if _dot((q[0] - p[0], q[1] - p[1]), u) <= 0:
                continue
            t1 = _dot((p[0] - P0[0], p[1] - P0[1]), u)
            t2 = _dot((q[0] - P0[0], q[1] - P0[1]), u)
            if -0.01 <= t1 and t2 <= ln + 0.01:
                return fc, t1
        return None, 0

    def hook(ld, sides, a, b, si, other, given):
        if before:
            before(ld, sides, a, b, si, other, given)
        both = [(sides[ld["sidefront"]], si, other, a, b)]
        if other is not None:
            both.append((sides[ld["sideback"]], other, si, b, a))
        for sd, f, o, p, q in both:
            if f not in dressed:
                continue
            F, B = secs[f], (secs[o] if o is not None else None)
            for part, key in (("top", "texturetop"), ("mid", "texturemiddle"), ("bottom", "texturebottom")):
                # the heights the part is shown at (none: left as it is)
                if part == "mid":
                    if B is not None:
                        continue
                    lo, hi = F["floor"], F["ceil"]
                elif part == "top":
                    if B is not None and B.get("d_head") and L.bus and is_bus(sd.get(key) or ""):
                        lo, hi = B["d_head"]    # a door of the bus as a block THEN (map_dayreturn.py, bus_body): the
                                                # plate over it is its head's side, the mouth's upper (door 4's)
                    elif B is not None and F["ctex"] == B["ctex"] == SKY and F["ceil"] == B["ceil"] \
                            and sd.get(key) in WALL_OF \
                            and gfx_look22.SLOTS[WALL_OF[sd.get(key)]].get("kind") == "edge":
                        lo, hi = F["ceil"], F["ceil"]   # a roof's edge: the side of a 3D floor under the open sky (the
                                                        # depot's porch since task depot-fence, square22.roof3d)
                    elif B is None or F["ceil"] <= B["ceil"] or F["ctex"] == B["ctex"] == SKY:
                        continue
                    else:
                        lo, hi = B["ceil"], F["ceil"]
                else:
                    if B is None or F["floor"] >= B["floor"]:
                        continue
                    lo, hi = F["floor"], B["floor"]
                plain = sd.get(key)
                fc, t1 = find(p, q) if part in ("mid", "bottom") else (None, 0)     # (a poster on the lane's
                # fence is its lower since task depot-fence: the depot's wall stands behind it at the fence's top)
                if fc is not None:
                    name = fc["name"]
                elif plain in WALL_OF and not (plain == "AJWOOD" and dressed[f]["place"] != "depot"):
                    slot = WALL_OF[plain]
                    s = gfx_look22.SLOTS[slot]
                    name = L.wall(slot, **(dict(F=dressed[f]["F"]) if s.get("F") else {}))
                elif L.bus and plain and is_bus(plain):
                    name = L.bus_piece(plain)
                else:
                    continue
                sd[key] = name
                t = L.tex.get(name)
                if t is None or t["kind"] in ("edge", "on"):
                    continue                                    # (laid as the plain one was: its offsets kept)
                d = (q[0] - p[0], q[1] - p[1])
                ln = math.hypot(*d)
                Wd = t["W"] if t["kind"] == "laid" else t["w"]
                u = (t1 if fc is not None else _dot(p, (d[0] / ln, d[1] / ln))) % Wd
                if 0.01 < u < Wd - 0.01:
                    sd["offsetx_" + part] = round(u, 3)
                else:
                    sd.pop("offsetx_" + part, None)
                if L.collect:
                    t["lo"] = min(t["lo"], lo)
                    t["hi"] = max(t["hi"], hi)
                    continue
                H, z0 = t["H"], t["z0"]
                if part == "mid":
                    anchor = F["floor"] + H if ld.get("dontpegbottom") else F["ceil"]
                elif part == "top":
                    anchor = F["ceil"] if ld.get("dontpegtop") else B["ceil"] + H
                else:
                    anchor = F["ceil"] if ld.get("dontpegbottom") else B["floor"]
                off = (z0 - anchor) % H
                if off:
                    sd["offsety_" + part] = float(off)
                else:
                    sd.pop("offsety_" + part, None)
                if t["kind"] == "pic" and (off or sd.get("offsetx_" + part)):
                    L.problems.append(f"{name} (a picture: scaled, laid with no offset) has offsets at {p}-{q}")
                if lo < z0 - H or hi > z0:
                    L.problems.append(f"{name} (rows {z0 - H}..{z0}) shown {lo}..{hi} at {p}-{q}")
    return hook
