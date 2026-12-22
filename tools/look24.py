"""MAP24's looks, the map's side (PLAN.md, "Look: MAP24, the endurance wing"). tools/map_lefthanging.py calls
dress() at its end, once every thing of the map is placed: AJAR_LOOK24 unset (or "mix") the table MIX below
(Vadim's choice, group by group and time by time); 1, 2, 3 one look for every group at every time (the look board's
builds); 4 look 4 for every group THEN and NOW, BEFORE the plain level; 0 the plain level, and this file is not
imported.

The art is tools/gfx_look24.py (the slots, shared) and tools/gfx_look24_<n>.py (each look's painters). This file
says which slot each surface of the map wears, where the pictures hang and where the decor things stand: the same
for every look. A look goes by place and time: each sector belongs to a group by its box (NOW's coordinates) and
its time (NOW, THEN = NOW + (0, 8192), BEFORE = NOW + (0, 16384)) and wears that group's look at that time.

Two looks paint no walls: 0 (the group at that time exactly as the plain level has it: no walls, no pictures, no
things) and 4, "The Institute" (THEN and NOW only: the walls and flats stay the plain level's, MAP11's; pictures and
things are look 4's). A picture whose place keeps the plain wall is painted over that wall as the plain level lays
it there (the hook finds its texture, its column and its rows: `plain_under`).

The rule: nothing moves. A look changes wall textures and offsets, flats, hangs pictures on pieces cut out of walls
(a line split, never a new sector; the uppers over frames and mouths count as walls), and appends decor things
after every other thing of the map. tools/look24_compare.py checks it.

Untouched in every look: frames and their trim (the brass ones too), far sides and their surrounds (their uppers
too; but BEFORE's 242, raw timber in the pit's own wall, 2026-12-22), the door leaves, the clocked door and the ten-year door (things), the levers, the grates (AJGRATE), the
railings (AJRAIL), the brass door, the passage behind it and the night room NOW (way_home: AJXW2, AJXG2, AJXC2),
the water, and Doom's share: TANROCK2 where it is a side (the sump's stair and ledge), the RROCK09 floors,
FLAT23 and SUPPORT3 (the hoist's deck, posts, beam, the lever's post), MIDBARS3, the TLITE6_4 lamp strips, F_SKY1.
The one piece of Doom's rock a look replaces: the dig's and the trial pit's own walls (TANROCK2 as a wall), which
are the slot SD (shoring) under z 0 and the thing standing there over it.

Groups: site (BEFORE: the yards and what stands in them), lobby (the lobby and the test room), hall (the hall,
bay C, the hoist bay, the stair, the gallery), water (the wet bay), stores (the store THEN and the sump NOW, the
strongroom, the sealed store THEN, the cellar BEFORE), plates (every picture), things (the decor sprites). Walls are
laid by world position along the wall, each texture's row 0 at its z0 (found from where it is shown: power33's
way).
"""
import math
import os

import gfx_look24 as G
from power33 import _dot, _line_key, oriented

GROUPS = ("site", "lobby", "hall", "water", "stores", "plates", "things")
TIMES = (G.BEFORE, G.THEN, G.NOW)
PAINTED = (1, 2, 3)                          # the looks that paint walls and flats
# MAP24's look as Vadim chose it (2026-11-28, PLAN.md "Look: MAP24, the endurance wing"): for each group the look it
# wears BEFORE, THEN and NOW. 1 The Proving House, 2 The Long Watch, 3 The Exposure Station, 4 The Institute (THEN
# and NOW only: the plain level's MAP11 walls with MAP21's Lamps and Reels on them), 0 the group at that time as the
# plain level has it. A change of mind is a change of this table. The site is there only BEFORE; the lobby, the hall
# and the water only THEN and NOW; the stores (the cellar BEFORE), the plates and the things at all three times. A
# number at a time a group is not there is not used.
MIX = {           # BEFORE  THEN  NOW
    "site":         (2,      4,    4),
    "lobby":        (2,      4,    4),
    "hall":         (2,      4,    4),
    "water":        (2,      4,    4),
    "stores":       (2,      4,    4),
    "plates":       (2,      4,    4),
    "things":       (2,      4,    4),
}

DECOR_T = dict(watcher=20210, heap=20211, barrow=20212)      # hanging.zs: AjarHangingWatcher, ...Heap, ...Barrow
TCODE = {G.NOW: 0, G.THEN: 1, G.BEFORE: 2}                   # a decor thing's args[1] (ajarthen's NOW, THEN, BEFORE)
B36 = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
NOTES = []                                   # where each picture and thing is (the build prints them)
STANCHION = (256, 100, 12)                   # the hall's stanchions: every 256 from x 100 (mod 256), 12 wide
HS_X = 1536                                  # the hall's south wall from here east is the strongroom's (HS)


def setting():
    """AJAR_LOOK24: "mix" (unset or mix: the table MIX), 0, 1, 2, 3 or 4."""
    v = (os.environ.get("AJAR_LOOK24") or "mix").strip()
    if v == "0":
        return 0
    if v == "mix":
        return "mix"
    assert v in ("1", "2", "3", "4"), f"AJAR_LOOK24={v}: unset, mix, 0, 1, 2, 3 or 4"
    return int(v)


def dress(S):
    """map_lefthanging's last step: the look the build asks for, or nothing (the plain level)."""
    n = setting()
    if n == 0 or (n == "mix" and MIX is None):
        return None
    apply(S, n)
    return n


class Look:
    """The textures a look (or the mix) asks for, by group: walls (a slot at a time, with parameters), pictures,
    flats, sprites; and the faces of the map that wear a picture."""

    def __init__(self, n):
        self.n = n
        if n == "mix":
            self.looks = {g: dict(zip(TIMES, MIX[g])) for g in GROUPS}
        elif n == 4:
            self.looks = {g: {G.BEFORE: 0, G.THEN: 4, G.NOW: 4} for g in GROUPS}
        else:
            self.looks = {g: {t: n for t in TIMES} for g in GROUPS}
        for g, by in self.looks.items():
            assert set(by) == set(TIMES) and all(k in (0, 1, 2, 3, 4) for k in by.values()), (g, by)
            assert by[G.BEFORE] != 4, f"{g}: look 4 has no BEFORE"
        self.tex = {}                 # name -> spec
        self.keys = {}
        self.count = {}
        self.flats = {}               # name -> (look, slot, time)
        self.sprites = set()          # (kind, look, time)
        self.faces = []
        self.twins = {}               # a texture of the second history -> its twin of the first (2026-12-04)
        self.by = {}                  # ... -> the frames whose door it follows, where not frame A's (2026-12-05)
        self.problems = []
        self.collect = False

    def at(self, group, time):
        return self.looks[group][time]

    def wall(self, group, slot, time, **params):
        """The look's texture for the slot; None where the group keeps the plain level's walls at that time."""
        lk = self.at(group, time)
        if lk not in PAINTED:
            return None
        key = ("wall", lk, slot, time, tuple(sorted(params.items())))
        if key not in self.keys:
            assert slot in G.SLOTS, slot
            assert G.SLOTS[slot]["group"] == group, (slot, group)
            i = self.count[(lk, slot, time)] = self.count.get((lk, slot, time), -1) + 1
            name = f"AJ4{lk}{slot}{time}{B36[i]}"
            self.keys[key] = name
            force = G.RISER_FORCE if params.get("riser") else None
            self.tex[name] = dict(kind="wall", look=lk, slot=slot, time=time, W=G.SLOTS[slot]["w"],
                                  params=params, lo=1e9, hi=-1e9, force=force)
        return self.keys[key]

    def flat(self, group, slot, time):
        assert slot in G.FLATS and G.FLATS[slot]["group"] == group, (slot, group)
        lk = self.at(group, time)
        if lk not in PAINTED:
            return None
        name = f"AJ4{lk}{slot}{time}"
        self.flats[name] = (lk, slot, time)
        return name

    def pic(self, kind, time, w, base, fixed=None, **params):
        """A picture of the plates' look at that time (None for look 0) over the wall `base` (a look's texture, or
        None: the plain level's wall there, found by the hook). `fixed`: two letters for a name of its own,
        AJ4<look>P<fixed><time>, in place of the next number (a script finds it by that name)."""
        assert kind in G.PICTURES, kind
        lk = self.at("plates", time)
        if lk == 0:
            return None
        if fixed:
            name = f"AJ4{lk}P{fixed}{time}"
            assert name not in self.tex and fixed[0] not in "0123", name     # (the numbers stay under 36 * 4)
        else:
            i = self.count[(lk, "P", time)] = self.count.get((lk, "P", time), -1) + 1
            name = f"AJ4{lk}P{B36[i // 36]}{B36[i % 36]}{time}"
        self.tex[name] = dict(kind="pic", look=lk, pic=kind, time=time, w=w, base=base, params=params, lo=1e9,
                              hi=-1e9, shift=0, force=self.tex[base].get("force") if base else None)
        return name

    def variant(self, of, fixed, **params):
        """Another texture for the place of the picture `of` (None: none), named as pic's `fixed`: the same wall
        under it, other parameters; nothing hangs it (map24.zs swaps it in). Its heights, its wall and its column
        are `of`'s (apply copies them once they are found)."""
        if of is None:
            return None
        tx = self.tex[of]
        name = f"AJ4{tx['look']}P{fixed}{tx['time']}"
        assert name not in self.tex, name
        self.tex[name] = dict(tx, params=dict(tx["params"], **params), same=of)
        return name


    def twin(self, of, by=None, **params):
        """The first history's twin of the picture `of` (PLAN.md, "MAP24: the first door is found NOW and left
        BEFORE", 2026-12-04): its name with Q for P (AJ4<look>Q<nn><time>), the same wall under it, other parameters
        (bare=True: the wall alone). Nothing hangs it: the hook writes both names on the sides `of` is on
        (user_h1<part>, user_h2<part>) and map24.zs swaps them. None for None (look 0). `by` (2026-12-05, PLAN.md
        "MAP24: found in any pier, the string moved by hand, a clean night room"): the mask of BEFORE's frames whose
        colour door the picture follows (map_lefthanging.BY, STUDIED; the hook writes it as user_hby<part>); None:
        frame A's, 141 (the cause 11)."""
        if of is None:
            return None
        name = of[:4] + "Q" + of[5:]
        assert of[4] == "P" and name not in self.tex, (of, name)
        self.tex[name] = dict(self.tex[of], params=dict(self.tex[of]["params"], **params), same=of)
        self.twins[of] = name
        if by:
            self.by[of] = by
        return name

    def wall_twin(self, of, group, slot, time, **params):
        """A wall of the second history (`of`, a wall texture) and its first history's twin: the slot `slot`
        with `params`, laid as `of` is (its heights copied once found)."""
        if of is None:
            return None
        name = self.wall(group, slot, time, **params)
        self.twins[of] = name
        self.tex[name]["wall_of"] = of
        return name


# =============================================================================================================
# THE PLACES (NOW's coordinates; map_lefthanging's boxes)
# =============================================================================================================
def boxes(S):
    return dict(LOBBY=S.LOBBY, MOUTH=S.MOUTH_BOX, TEST=S.TEST, NIGHT=S.NIGHT_BOX, HALL=S.HALL, BAY_C=S.BAY_C,
                WET=S.WET, STRONG=S.STRONG, SUMP=S.SUMP_BOX, HOIST=(S.BAY[0], S.BAY[1], S.GALLERY[2], S.GALLERY[3]),
                YARD_A=S.YARD_A, YARD_B=S.YARD_B, OLD=S.OLD, CELLAR=S.CELLAR, DIG=S.DIG, PIT=S.PIT, BEAM=S.BEAM,
                SHAFT=S.SHAFT)


def within(b, box):
    return box[0] <= b[0] and b[2] <= box[2] and box[1] <= b[1] and b[3] <= box[3]


def inside(p, box):
    return box[0] <= p[0] <= box[2] and box[1] <= p[1] <= box[3]


def piers(S):
    """BEFORE: the frames' piers (SP) and the brass pier (SH), each the box of S.PIERS its mouth lies on."""
    mouths = [((S.FIRST[0], 912), (S.FIRST[1], 912)), ((800, 576), (864, 576)), ((1760, 768), (1824, 768)),
              ((1760, -512), (1824, -512))]
    def box_of(a, b):
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        found = [p for p in S.PIERS if inside(mid, p) and (p[2] - p[0]) * (p[3] - p[1]) == 96 * 80]
        assert len(found) == 1, (a, b, found)
        return found[0]
    return [(box_of(a, b), n) for (a, b), n in zip(mouths, (141, 142, 143, 144))], box_of(*S.HOME_AB)


def stanchion_in(x1, x2):
    """The hall's stanchion in the wall piece x1..x2 (its number n: at x = 256 n + 100), None if none."""
    P, s0, sw = STANCHION
    ks = [k for k in range(-2, 12) if x1 <= P * k + s0 and P * k + s0 + sw <= x2]
    part = [k for k in range(-2, 12) if x1 < P * k + s0 + sw and P * k + s0 < x2 and k not in ks]
    return ks, part


def plan(S):
    """The wing's plan, from the generator's own boxes (gfx_look24.draw_plan): rooms, the five frames lettered."""
    rooms = [(S.LOBBY, "LOBBY"), (S.TEST, ""), (S.HALL, "HALL"), (S.BAY_C, ""), (S.WET, ""), (S.STRONG, ""),
             ((1024, 400, 1600, 1024), "STORE"), (S.BAY, ""), (S.STAIR_TOP, ""), (S.SHAFT, ""),
             (S.GALLERY, ""), (S.NIGHT_BOX, "")]
    frames = [((S.FIRST[0] + S.FIRST[1]) / 2, 912, "A"), (0, 256, "B"), (832, 576, "C"), (1792, -512, "D"),
              (1792, 768, "E")]
    xs = [b[0] for b, _ in rooms] + [b[2] for b, _ in rooms]
    ys = [b[1] for b, _ in rooms] + [b[3] for b, _ in rooms]
    return dict(box=(min(xs) - 16, min(ys) - 16, max(xs) + 16, max(ys) + 16), rooms=rooms, frames=frames, here=None)


# =============================================================================================================
# APPLY
# =============================================================================================================
def apply(S, n):
    """Dress the map of tools/map_lefthanging.py (the module S) in look n (1, 2, 3, or "mix": MIX)."""
    m = S.m
    L = Look(n)
    S.LOOKSPEC = L
    secs, polys = m.sectors, m.polys
    OFF = S.OFF[1]
    B = boxes(S)

    def time_of(i):
        y = min(p[1] for p in polys[i])
        return G.BEFORE if y >= 1.5 * OFF else G.THEN if y >= 0.5 * OFF else G.NOW

    def nbox(i):
        d = {G.NOW: 0, G.THEN: OFF, G.BEFORE: 2 * OFF}[time_of(i)]
        p = polys[i]
        return (min(q[0] for q in p), min(q[1] for q in p) - d, max(q[0] for q in p), max(q[1] for q in p) - d)

    D = dict(info={}, walls=set(), plain=set())

    def look_tex(v):
        return isinstance(v, str) and v.startswith("AJI")

    def dress_sec(i, group, wall=None, kind="plain", side=None, ftex=None, ctex=None, rock=False, **params):
        """Sector i wears `group`'s look: its walls the slot `wall` (refined by the hook for kind yard, rock,
        hall), its sides (a step up to it) `side` ((group, slot, params) or a slot of its own group), its floor and
        ceiling the flats `ftex`, `ctex`; only where it wears MAP11's look (or FLAT10, or TANROCK2 with `rock`)."""
        t = time_of(i)
        s = secs[i]
        if L.at(group, t) not in PAINTED:                               # the plain level's walls and flats
            D["plain"].add(i)
            return
        if wall and (look_tex(s["wall"]) or (rock and s["wall"] == "TANROCK2")):
            if kind == "plain":                                         # (the others: the hook, side by side)
                s["wall"] = L.wall(group, wall, t, **params)
            D["walls"].add(i)
        if side and look_tex(s["side"]):
            g, sl, pr = side if isinstance(side, tuple) else (group, side, params)
            s["side"] = L.wall(g, sl, t, **pr) or s["side"]
        if ftex and (look_tex(s["ftex"]) or s["ftex"] == "FLAT10"):
            s["ftex"] = L.flat(group, ftex, t)
        if ctex and look_tex(s["ctex"]):
            s["ctex"] = L.flat(group, ctex, t)
        D["info"][i] = dict(group=group, time=t, kind=kind, slot=wall, params=params)

    for i, s in enumerate(secs):
        b, t = nbox(i), time_of(i)
        if t in (G.NOW, G.THEN):
            if b == B["MOUTH"]:
                dress_sec(i, "lobby", "LW", side="LW", ftex="LF", ctex="LC")
            elif within(b, B["LOBBY"]):
                dress_sec(i, "lobby", "LW", side="LW", ftex="LF", ctex="LC")
            elif within(b, B["TEST"]) or (t == G.NOW and b == S.PLUG):   # (the plug before the brass door: the room's)
                dress_sec(i, "lobby", "TW", side="TW", ftex="LF", ctex="LC")
            elif t == G.THEN and within(b, B["NIGHT"]):                    # the sealed store THEN: shelves
                shelf = s["floor"] > 0
                dress_sec(i, "stores", "UW", side="QS", ftex="QT" if shelf else "UF", ctex="UC")
            elif within(b, B["HALL"]):
                dress_sec(i, "hall", "HW", kind="hall", side=("water", "WW", {}), ftex="HF", ctex="HC")
            elif within(b, (S.FIT[0], S.FIT[1], S.FIT[2], 0)):              # the fitters' room (second version)
                dress_sec(i, "hall", "BW", side=("hall", "BW", dict(F=0, riser=True)), ftex="HF", ctex="HC", F=0)
            elif within(b, B["BAY_C"]):
                dress_sec(i, "hall", "BW", side=("hall", "BW", dict(F=0, riser=True)), ftex="HF", ctex="HC", F=0)
            elif within(b, B["WET"]):
                dress_sec(i, "water", "WW", side="WW", ftex="WF", ctex="WC")
            elif within(b, B["STRONG"]):
                dress_sec(i, "stores", "RW", side="RW", ftex="RF", ctex="UC")
            elif within(b, B["SUMP"]):
                dress_sec(i, "stores", "UW", side="UW", ftex="UF", ctex="UC")
            elif t == G.NOW and within(b, S.ALCOVE_BOX):                     # the alcove off the sump (the second
                dress_sec(i, "stores", "UW", side="UW", ftex="UF", ctex="UC")   # version's third secret): as the sump
            elif within(b, B["HOIST"]):
                F = 128 if b[0] >= S.GALLERY[0] else 80 if b[1] >= S.STAIR_TOP[1] else 0
                dress_sec(i, "hall", "BW", side=("hall", "BW", dict(F=0, riser=True)), ftex="HF", ctex="HC", F=F)
        else:
            sky = s["ctex"] == "F_SKY1"
            if b == B["BEAM"]:
                dress_sec(i, "site", None, ftex="SG")
            elif b in (B["DIG"], B["PIT"]):
                dress_sec(i, "site", "SD", kind="rock", rock=True)
            elif b == B["SHAFT"]:
                pass                                                        # the hoist's deck: Doom's
            elif sky and (within(b, B["YARD_A"]) or within(b, B["YARD_B"])):
                dress_sec(i, "site", "SB", kind="yard", side=("site", "SD", {}), ftex="SG")
            elif within(b, B["CELLAR"]):
                dress_sec(i, "stores", "CW", side="CW", ftex="UF", ctex="UC")

    # the hall's walls cut so that each piece holds at most one stanchion; the strongroom's wall from HS_X east
    P, s0, sw = STANCHION
    for dy in (0, OFF):
        if L.at("hall", G.NOW if dy == 0 else G.THEN) not in PAINTED:
            continue
        for y in (S.HALL[1], S.HALL[3]):
            for k in range(-2, 12):
                x = P * k + s0 - 2
                if S.HALL[0] < x < S.HALL[2]:
                    m.cut((x, y + dy))
        m.cut((HS_X, S.HALL[1] + dy))

    # --- the pictures and plates; the decor things -----------------------------------------------------------
    hang(S, L, D)
    decor(S, L)

    # --- the hook: every side's last texture and offsets; laid once to find each texture's heights ------------
    m.line_hook = make_hook(S, L, D)
    L.collect = True
    m.parts()
    L.collect = False
    for tx in L.tex.values():               # a wall's twin (Look.wall_twin): laid as the wall it stands for
        if tx.get("wall_of"):
            o = L.tex[tx["wall_of"]]
            tx.update(lo=min(tx["lo"], o["lo"]), hi=max(tx["hi"], o["hi"]))
    for tx in L.tex.values():               # a picture's variant (Look.variant): its heights and wall are the picture's
        if tx.get("same"):
            o = L.tex[tx["same"]]
            tx.update(lo=o["lo"], hi=o["hi"], shift=o["shift"])
            if "plain" in o:
                tx["plain"] = o["plain"]
    for name, tx in L.tex.items():
        if tx["hi"] < tx["lo"]:
            tx["lo"], tx["hi"] = 0, 16
        if tx.get("force"):
            tx["lo"], tx["hi"] = min(tx["lo"], tx["force"][0]), max(tx["hi"], tx["force"][1])
        tx["z0"], tx["H"] = int(math.ceil(tx["hi"])), int(math.ceil(tx["hi"]) - math.floor(tx["lo"]))
    for name, tx in L.tex.items():          # a picture is painted on its wall's texture: that texture's heights
        if tx["kind"] == "pic" and tx["base"] is None:                  # or the plain level's wall where it hangs
            if not tx.get("plain"):
                L.problems.append(f"{name}: no plain wall found under it")
                continue
            tx["basespec"] = dict(plain=True, **tx["plain"])
        elif tx["kind"] == "pic":
            b = L.tex[tx["base"]]
            tx["basespec"] = dict(slot=b["slot"], W=b["W"], params=b["params"], look=b["look"], time=b["time"])
    m.parts()                               # once more as the build lays it: the heights and MAP11's walls checked
    L.problems += [f"the face {fc['name']} on {fc['P0']}-{fc['P1']} ({fc['part']}) is on no line"
                   for fc in L.faces if not fc.get("used")]
    assert not L.problems, L.problems[:8]
    what = (f"the mix ({', '.join(f'{g} ' + '/'.join(str(by[t]) for t in TIMES) for g, by in L.looks.items())}, "
            f"BEFORE/THEN/NOW)" if n == "mix" else f"the look {n} ({G.NAMES.get(n, '?')})")
    S.MEASURE = getattr(S, "MEASURE", []) + [
        f"MAP24: {what}: {sum(1 for t in L.tex.values() if t['kind'] == 'wall')} wall textures, "
        f"{sum(1 for t in L.tex.values() if t['kind'] == 'pic')} pictures and plates, {len(L.flats)} flats, "
        f"{len(L.sprites)} sprite frames; {len(L.faces)} faces"] + ["    " + x for x in NOTES]


# =============================================================================================================
# THE PICTURES (group plates; each painted over the wall of its own place's look). Places in NOW's coordinates;
# `out` the way the viewer looks at it.
# =============================================================================================================
# THE FIRST DOOR's variants (2026-12-05): (colour, the BEFORE frame the door hangs in) -> v of AJ4<look>PF<v><time>
# (map24.zs ShowPainting asks for the same); G and B the first two (frame A's, as before 2026-12-05), W the bare wall
PAINT_V = {(3, 141): "G", (3, 142): "C", (3, 144): "D", (3, 143): "E", (3, 146): "H",
           (2, 141): "B", (2, 142): "1", (2, 144): "2", (2, 143): "3", (2, 146): "4"}
PAINT_LETTER = {141: "A", 142: "C", 144: "D", 143: "E", 146: None}      # the pier's letter BEFORE (146: none)


def hang(S, L, D):
    m = S.m
    OFF = S.OFF[1]
    DY = {G.NOW: 0, G.THEN: OFF, G.BEFORE: 2 * OFF}
    N, T, Bf = G.NOW, G.THEN, G.BEFORE

    def shift_of(P0, P1, base):
        if base is None:                                                # the plain wall: the hook finds it
            return 0
        d = (P1[0] - P0[0], P1[1] - P0[1])
        ln = math.hypot(*d)
        return int(round((P0[0] * d[0] + P0[1] * d[1]) / ln)) % L.tex[base]["W"]

    def pic(a, b, out, time, kind, base, parts=("mid",), cut=True, note=None, fixed=None, **params):
        dy = DY[time]
        P0, P1 = oriented((a[0], a[1] + dy), (b[0], b[1] + dy), out)
        w = int(round(math.hypot(P1[0] - P0[0], P1[1] - P0[1])))
        name = L.pic(kind, time, w, base, fixed=fixed, **params)
        if name is None:                                                # look 0: nothing hangs
            return None
        L.tex[name]["shift"] = shift_of(P0, P1, base)
        if cut:
            m.cut(P0, P1)
        for part in parts:
            L.faces.append(dict(P0=P0, P1=P1, part=part, name=name, w=w))
        NOTES.append(f"{note or kind} {dict(B='BEFORE', T='THEN', N='NOW')[time]}: {name} on {(a, b)} (NOW's), "
                     f"looking {out}")
        return name

    def hw(x1, x2, then_or_now, d):
        """The hall's wall under a picture on the piece x1..x2 (d 1: the north wall, laid eastward; -1 the south)."""
        ks, part = stanchion_in(x1, x2)
        assert not part and len(ks) <= 1, (x1, x2, ks, part)
        return L.wall("hall", "HW", then_or_now, n=ks[0] if ks else None, post=True, dir=d)

    # 0. the notice over the first frame (121 THEN; 101 NOW, aged), first, so that THEN's is P00 (map24.zs knows)
    for t in (T, N):
        L.twin(pic((S.FIRST[0], 912), (S.FIRST[1], 912), (0, 1), t, "notice", L.wall("lobby", "TW", t),
                   parts=("top",), note="the notice, frame A", lines=G.NOTICE, letter="A", z=96), bare=True)
    # 1. the frames' letters over their mouths (BEFORE on the pier's face over the mouth)
    FR = [("A", (S.FIRST[0], 912), (S.FIRST[1], 912), (0, 1), {Bf: ("site", "SP", dict(n=141))}, 0),
          ("B", (0, 288), (0, 224), (-1, 0), {T: ("lobby", "LW", {}), N: ("lobby", "LW", {})}, 0),
          ("C", (800, 576), (864, 576), (0, 1), {Bf: ("site", "SP", dict(n=142)), T: ("hall", "BW", dict(F=0)),
                                                  N: ("hall", "BW", dict(F=0))}, 0),
          ("D", (1760, -512), (1824, -512), (0, -1), {Bf: ("site", "SP", dict(n=144)), T: ("stores", "RW", {}),
                                                       N: ("stores", "RW", {})}, 0),
          ("E", (1760, 768), (1824, 768), (0, 1), {Bf: ("site", "SP", dict(n=143)), T: ("water", "WW", {}),
                                                    N: ("water", "WW", {})}, S.WET_LOW)]
    for letter, a, b, out, at, floor in FR:
        for t, (g, slot, pr) in at.items():
            z = (0 if t == Bf else floor) + 96
            more = {}
            if t == Bf:                            # 9.: the fitters' tag under a pier's letter, the letter 48 higher
                z, more = z + 48, dict(tag=G.TAG)
            name = pic(a, b, out, t, "letter", L.wall(g, slot, t, **pr), parts=("top",), note=f"letter {letter}",
                       letter=letter, z=z, **more)
            if t != Bf:                            # THEN and NOW the letters are the second history's: bare wall
                L.twin(name, bare=True, by=S.STUDIED)       # (doors studied: a door found in any pier, 2026-12-05)
            elif letter == "A":                    # BEFORE pier A's tag is the second's: the letter alone, as high
                L.twin(name, tag=None)
            else:                                  # piers C, D, E (2026-12-05): the tag while a colour door hangs in
                L.twin(name, tag=None, z=z - 48, by=S.BY[letter])   # it; without, the letter alone as it was
    # 2. the records beside frame A (the test room) and frame C (bay C)
    for t in (T, N):                        # (the first history: no record A; record C the clock department's run)
        L.twin(pic((168, 912), (248, 912), (0, 1), t, "record", L.wall("lobby", "TW", t), note="record A",
                   lines=G.RECORD["A"], letter="A"), bare=True)
        L.twin(pic((712, 576), (792, 576), (0, 1), t, "record", L.wall("hall", "BW", t, F=0), note="record C",
                   lines=G.RECORD["C"], letter="C"), lines=G.RECORD_FIRST["C"], by=S.STUDIED)
    # 3. the plan: the lobby THEN and NOW; BEFORE a site board on each face of the old building
    P = plan(S)
    for t in (T, N):                        # (the first history: the same plan without the frames' letters)
        L.twin(pic((64, 512), (192, 512), (0, 1), t, "plan", L.wall("lobby", "LW", t), note="plan (lobby)", plan=P,
                   title=G.PLAN_TITLE[t]), plan=dict(P, frames=[]), by=S.STUDIED)
    pic((S.OLD[0], 512), (S.OLD[0], 640), (1, 0), Bf, "plan", L.wall("site", "SO", Bf), note="plan (yard A)",
        plan=P, title=G.PLAN_TITLE[Bf])
    pic((S.OLD[2], 640), (S.OLD[2], 512), (-1, 0), Bf, "plan", L.wall("site", "SO", Bf), note="plan (yard B)",
        plan=P, title=G.PLAN_TITLE[Bf])
    # 4. the name, the lobby's north wall east of the mouth
    for t in (T, N):
        pic((448, 512), (576, 512), (0, 1), t, "name", L.wall("lobby", "LW", t), note="name", lines=G.NAME)
    # 5. the signs
    for t in (T, N):
        pic((1728, 384), (1856, 384), (0, 1), t, "sign", L.wall("hall", "HW", t, n=None, post=False),
            parts=("top",), note="sign PUMP BAY (the upper over the wet bay's mouth)", lines=("PUMP BAY",), z=160)
        pic((1728, 0), (1856, 0), (0, -1), t, "sign", L.wall("hall", "HS", t), note="sign STRONGROOM",
            lines=("STRONGROOM",), z=0)
        pic((960, 384), (1024, 384), (0, 1), t, "sign", hw(960, 1024, t, 1), note="sign BAY C", lines=("BAY C",), z=0)
    pic((1248, 384), (1376, 384), (0, 1), T, "sign", hw(1248, 1376, T, 1), note="sign STORE", lines=("STORE",), z=0)
    # 6. the pump's panel (the wet bay's east wall), the valve's plate (the gallery), the hoist's (the stair top)
    for t in (T, N):
        pic((1920, 576), (1920, 704), (1, 0), t, "pump", L.wall("water", "WW", t), note="pump KEEP DRY",
            lines=G.PUMP, z=S.WET_LOW)
        pic((2560, 480), (2560, 544), (1, 0), t, "valve", L.wall("hall", "BW", t, F=S.GALLERY_Z),
            note="valve CISTERN VALVE", lines=G.VALVE, z=S.GALLERY_Z)
        pic((2048, 496), (2048, 400), (-1, 0), t, "hoist", L.wall("hall", "BW", t, F=S.TOP), note="hoist",
            lines=G.HOIST, z=S.TOP)
    # 7. the charts, the hall's south wall (NOW what is left of them)
    for t in (T, N):
        for k, (x1, x2) in enumerate(((896, 1024), (1216, 1344))):
            pic((x1, 0), (x2, 0), (0, -1), t, "chart", hw(x1, x2, t, -1), note=f"chart {k + 1}", n=k + 1)
    # 8. the second version: the rig's second notice THEN, bay C's north wall east of frame 122 (last, so that the
    # pictures before it keep their names)
    L.twin(pic(*S.NOTICE2_AT, (0, 1), T, "notice", L.wall("hall", "BW", T, F=0), note="the notice, bay C",
               lines=[w for w, _ in S.G.LINES2], card=2, letter="C", z=90, maker=G.MAKER),    # (under its card the
           # ten-year door's maker's plate, both histories, since 2026-12-20: gfx_firstdoor.maker)
           lines=[w for w, _ in S.G.LINES2_FIRST], clock=True, by=S.STUDIED)    # (the first history: the clock
                                                                                # department's)
    # 9. THE FIRST DOOR (PLAN.md, "The first door's loop made readable"; tools/gfx_firstdoor.py), last, so that the
    # pictures before it keep their names. The painting on the lobby's west wall north of frame B, THEN fresh and NOW
    # aged, under names of its own (AJ4<look>PF<v><time>; v G the green door, B the blue one, W the bare wall: the
    # painting never painted) that map24.zs swaps as the door hung BEFORE in 141 comes and goes. The plate beside
    # frame A, THEN and NOW, over the watcher before that wall. (BEFORE the tag under pier A's letter: 1. above.)
    # Since 2026-12-05 (PLAN.md, "MAP24: found only once he has been away; the painting shows the pier") the painted
    # pier wears the letter of the pier the door was found in: a variant per colour and pier (PAINT_V; 146 wears no
    # letter BEFORE: its painting has the tag alone)
    for t in (T, N):
        g = pic((0, 480), (0, 352), (-1, 0), t, "painting", L.wall("lobby", "LW", t),
                note="the painting THE FIRST DOOR", fixed="FG", colour=3)
        L.variant(g, "FB", colour=2)
        L.variant(g, "FW", bare=True)
        for (colour, pier), v in PAINT_V.items():
            if v not in "GB":
                L.variant(g, "F" + v, colour=colour, letter=PAINT_LETTER[pier])
        L.twin(pic((356, 912), (428, 912), (0, 1), t, "specimen", L.wall("lobby", "TW", t),
                   note="the plate THE FIRST DOOR", lines=G.SPECIMEN, pattern=G.PATTERN), bare=True)    # (and over it
        # the pattern plate, FRAME A / THE PATTERN, since 2026-12-20: the second history's, as the specimen)
    # 10. (2026-12-05, PLAN.md "MAP24: found in any pier, the string moved by hand, a clean night room") a door found
    # at C, D or E: the card over frame A, ON TEST. DO NOT REMOVE. (THEN, and its state NOW), hangs at that spot too
    # while a colour door hangs BEFORE in its pier, at the height it hangs over frame A (the frame's head). The wall
    # over each of those frames has its letter, so the card hangs beside the frame on the nearest free 64 of wall:
    # C on bay C's east wall by its north-east corner (the north wall holds record C, 122 and the rig's second
    # notice); D on the strongroom's south wall east of 104 / 124; E on the wet bay's north wall east of 103 / 123.
    # Without the door, the bare wall (last, so that the pictures before it keep their names)
    for letter, a, b, out, (g, slot, pr), z in S.SPOT_CARDS:
        for t in (T, N):
            L.twin(pic(a, b, out, t, "notice", L.wall(g, slot, t, **pr), note=f"the notice, spot {letter}",
                       lines=G.NOTICE, letter=letter, z=z), bare=True, by=S.BY[letter])
    # 11. (2026-12-20, PLAN.md "BEFORE's frames are builders' doorways, the pattern plate, the maker's plate") NOW the
    # ten-year door's maker's plate where the rig was, bay C's north wall east of 102 (THEN under the rig's notice, 8.
    # above), dulled, both histories (last, so that the pictures before it keep their names)
    pic(*S.NOTICE2_AT, (0, 1), N, "maker", L.wall("hall", "BW", N, F=0), note="the maker's plate, bay C",
        lines=G.MAKER)


# =============================================================================================================
# THE DECOR THINGS (group things): not solid, args (look, time: 0 NOW, 1 THEN, 2 BEFORE); appended last
# =============================================================================================================
SPOTS = [  # kind, x, y (NOW's), times[, history: 1 the second only, 2 the first only (args[2]); 0 or none both]
    ("watcher", 232, 880, "BTN", 1), ("watcher", 400, 880, "BTN", 1),    # (frame A's: the second history's)
    ("watcher", 752, 548, "BTN"),
    # BEFORE: materials by the piers, the old building and the dig's railings
    ("heap", 200, 960, "B"), ("heap", 910, 640, "B"), ("heap", 980, 160, "B"), ("heap", 980, 1000, "B"),
    ("heap", 1640, 1000, "B"), ("heap", 1640, 200, "B"), ("heap", 1880, 900, "B"), ("heap", 1700, -620, "B"),
    # THEN stores (NOW what is left, where the floor still is): the hall, the store, the gallery, the hoist bay
    ("heap", 1000, 352, "TN"), ("heap", 1620, 352, "TN"), ("heap", 1560, 980, "T"), ("heap", 2540, 690, "TN"),
    ("heap", 2400, 32, "TN"),
    ("barrow", 600, 300, "B"), ("barrow", 1900, 300, "B"), ("barrow", 1200, 340, "TN"), ("barrow", 2380, 300, "TN"),
]


def decor(S, L):
    m = S.m
    OFF = S.OFF[1]
    DY = {G.NOW: 0, G.THEN: OFF, G.BEFORE: 2 * OFF}
    for kind, x, y, times, *hist in SPOTS:
        for t in times:
            lk = L.at("things", t)
            if lk == 0 or (kind, t) in G.NO_THING.get(lk, ()):            # (look 4 NOW: MAP21's sprites leave nothing)
                continue
            L.sprites.add((kind, lk, t))
            m.thing(x, y + DY[t], DECOR_T[kind], angle=0, args=(lk, TCODE[t]) + tuple(hist))
            NOTES.append(f"thing {kind} {dict(B='BEFORE', T='THEN', N='NOW')[t]} at {(x, y)} (NOW's)")


# =============================================================================================================
# THE HOOK
# =============================================================================================================
def plain_under(sd, key, part, ld, F, Bk, t1):
    """The plain level's wall on the side sd's part (before a picture takes it), as a picture painted over it needs
    it: its texture (MAP11's AJI<part><look>; the level's notice AJLHN0 is MAP11's LA of look 2 under a card), the
    column of that 64 at the face's start (t1 back from this side's start) and the height of its row 0 (Doom's
    pegging, the side's offsets)."""
    import gfx_institute as GI
    import gfx_lefthanging as LH
    nm, extra = sd.get(key), 0
    if nm == LH.NOTICE:
        nm, extra = f"AJI{LH.PART}{LH.LOOK}", LH.SHIFT
    elif nm == LH.NOTICE2:
        nm, extra = f"AJI{LH.PART}{LH.LOOK}", LH.SHIFT2
    if not (isinstance(nm, str) and len(nm) == 6 and nm.startswith("AJI") and nm[5] in "123" and nm[3:5] in GI.WALLS):
        return dict(bad=nm)
    if any(k.startswith("scale") for k in sd):
        return dict(bad=f"{nm} scaled")
    pt, look = nm[3:5], int(nm[5])
    Hp = GI.HEIGHT.get(pt, 256)
    offx = float(sd.get("offsetx", 0)) + float(sd.get("offsetx_" + part, 0))
    offy = float(sd.get("offsety", 0)) + float(sd.get("offsety_" + part, 0))
    if part == "mid":
        anchor = F["floor"] + Hp if ld.get("dontpegbottom") else F["ceil"]
    elif part == "top":
        anchor = F["ceil"] if ld.get("dontpegtop") else Bk["ceil"] + Hp
    else:
        anchor = F["ceil"] if ld.get("dontpegbottom") else Bk["floor"]
    return dict(tex=nm, part=pt, look=look, Hp=Hp, zp=anchor + offy, col0=int(round(extra + offx - t1)) % 64)


def make_hook(S, L, D):
    """udmf's line hook: each side's texture by its room (the yards' faces by what stands behind them, the dig's
    and the pit's by what stands over them, the hall's by its stanchions), the uppers over frames, mouths and
    openings the room's own wall, BEFORE the pier's face over a frame's mouth; the faces; every look texture laid
    by world position along the wall and pegged so that its row 0 stands at its z0 (Doom's pegging rules, as
    power33's hook)."""
    m = S.m
    secs = m.sectors
    OFF = S.OFF[1]
    DY = {G.NOW: 0, G.THEN: OFF, G.BEFORE: 2 * OFF}
    SKY = "F_SKY1"
    index = {}
    for fc in L.faces:
        index.setdefault(_line_key(fc["P0"], fc["P1"]), []).append(fc)
    info, walls, plain = D["info"], D["walls"], D["plain"]
    frame_piers, brass_pier = piers(S)

    def find(p, q, part):
        for fc in index.get(_line_key(p, q), ()):
            if fc["part"] != part:
                continue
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

    def beyond(p, q, t):
        """A point just behind the wall p-q (the void, or the sector behind it), in NOW's coordinates."""
        dx, dy = q[0] - p[0], q[1] - p[1]
        ln = math.hypot(dx, dy)
        return ((p[0] + q[0]) / 2 - dy / ln * 2, (p[1] + q[1]) / 2 + dx / ln * 2 - DY[t])

    def what_stands(p, q, t):
        """The slot and its parameters of what stands behind the wall p-q (BEFORE)."""
        v = beyond(p, q, t)
        for bx, n in frame_piers:
            if inside(v, bx):
                return "SP", dict(n=n)
        if inside(v, brass_pier):
            return "SH", {}
        if inside(v, S.OLD):
            return "SO", {}
        return "SB", {}

    def own(f, p, q, upper=False):
        """The wall of sector f's room on its side of p-q."""
        it = info[f]
        g, t, kind = it["group"], it["time"], it["kind"]
        if kind == "yard":
            slot, pr = what_stands(p, q, t)
            name = L.wall("site", slot, t, **pr)
            if slot == "SH" and name and name not in L.twins:     # the brass pier: the second history's; the
                L.wall_twin(name, "site", "SP", t, n=None)        # first's a plain pier (2026-12-04)
            return name
        if kind == "rock":
            return L.wall("site", "SD", t, above=what_stands(p, q, t)[0])
        if kind == "hall":
            if upper:
                return L.wall("hall", "HW", t, n=None, post=False)
            x1, x2 = sorted((p[0], q[0]))
            if p[1] == q[1] == S.HALL[1] + DY[t] and x1 >= HS_X:
                return L.wall("hall", "HS", t)
            if p[1] == q[1]:
                ks, part = stanchion_in(x1, x2)
                if part or len(ks) > 1:
                    L.problems.append(f"the hall's wall {p}-{q}: stanchions {ks} {part}")
                return L.wall("hall", "HW", t, n=ks[0] if ks else None, post=True, dir=1 if q[0] > p[0] else -1)
            return L.wall("hall", "HW", t, n=None, post=True, dir=1)
        return L.wall(g, it["slot"], t, **it["params"])

    def frame_recess(o):
        w = secs[o]["wall"]
        return w in ("AJTRIM", S.ajarmap.RAW_TRIM[0]) or w.startswith("AJXA")     # (BEFORE: the builders' doorway)

    def hook(ld, sides, a, b, si, other, given):
        both = [(sides[ld["sidefront"]], si, other, a, b)]
        if other is not None:
            both.append((sides[ld["sideback"]], other, si, b, a))
        for sd, f, o, p, q in both:
            F, Bk = secs[f], (secs[o] if o is not None else None)
            if f in info:
                if Bk is None:
                    gm = given["mid"]
                    if f in walls and (gm is None or gm.startswith("AJI")):
                        sd["texturemiddle"] = own(f, p, q)
                elif F["ceil"] > Bk["ceil"]:
                    gu = given["upper"]
                    if f in walls and ((gu is not None and gu.startswith("AJI")) or
                                       (gu is None and o in walls) or
                                       (gu is None and info[f]["time"] == G.BEFORE and frame_recess(o))):
                        sd["texturetop"] = own(f, p, q, upper=True)
            for part, key in (("top", "texturetop"), ("mid", "texturemiddle"), ("bottom", "texturebottom")):
                name = sd.get(key)
                fc, t1 = find(p, q, part)
                if fc is not None and (Bk is None) == (part == "mid"):
                    pt = L.tex[fc["name"]]
                    if pt["base"] is None:                              # painted over the plain wall: which, where
                        rec = plain_under(sd, key, part, ld, F, Bk, t1)
                        if "bad" in rec:
                            L.problems.append(f"{fc['name']} hangs on {rec['bad']} at {p}-{q}: no plain wall to paint")
                        elif pt.get("plain") is None and L.collect:
                            pt["plain"] = rec
                        elif pt.get("plain") != rec:
                            L.problems.append(f"{fc['name']}: its pieces' walls differ: {pt.get('plain')} / {rec}")
                    name = sd[key] = fc["name"]
                    fc["used"] = True
                    u = t1 % fc["w"]
                    if 0.01 < u < fc["w"] - 0.01:
                        sd["offsetx_" + part] = round(u, 3)
                    else:
                        sd.pop("offsetx_" + part, None)
                hp = "bot" if part == "bottom" else part     # the two histories' textures on the side (map24.zs)
                if name in L.twins:
                    sd["user_h2" + hp], sd["user_h1" + hp] = name, L.twins[name]
                    if name in L.by:                            # (the frames it follows, where not frame A's)
                        sd["user_hby" + hp] = L.by[name]
                tx = L.tex.get(name) if name else None
                if part == "mid":
                    if Bk is not None:
                        continue
                    lo, hi = F["floor"], F["ceil"]
                elif part == "top":
                    if Bk is None or F["ceil"] <= Bk["ceil"] or F["ctex"] == Bk["ctex"] == SKY:
                        continue
                    lo, hi = Bk["ceil"], F["ceil"]
                else:
                    if Bk is None or F["floor"] >= Bk["floor"]:
                        continue
                    lo, hi = F["floor"], Bk["floor"]
                if tx is None:
                    if name and name.startswith("AJI") and not L.collect and f not in plain:
                        L.problems.append(f"MAP11's {name} left on {p}-{q} ({part})")
                    continue
                d = (q[0] - p[0], q[1] - p[1])
                ln = math.hypot(*d)
                if fc is None:
                    Wd = tx["W"] if tx["kind"] == "wall" else tx["w"]
                    u = _dot(p, (d[0] / ln, d[1] / ln)) % Wd
                    if 0.01 < u < Wd - 0.01:
                        sd["offsetx_" + part] = round(u, 3)
                    else:
                        sd.pop("offsetx_" + part, None)
                if L.collect:
                    tx["lo"] = min(tx["lo"], lo)
                    tx["hi"] = max(tx["hi"], hi)
                    continue
                H, z0 = tx["H"], tx["z0"]
                if part == "mid":
                    anchor = F["floor"] + H if ld.get("dontpegbottom") else F["ceil"]
                elif part == "top":
                    anchor = F["ceil"] if ld.get("dontpegtop") else Bk["ceil"] + H
                else:
                    anchor = F["ceil"] if ld.get("dontpegbottom") else Bk["floor"]
                off = (z0 - anchor) % H
                if off:
                    sd["offsety_" + part] = float(off)
                else:
                    sd.pop("offsety_" + part, None)
                if lo < z0 - H or hi > z0:
                    L.problems.append(f"{name} (rows {z0 - H}..{z0}) shown {lo}..{hi} at {p}-{q}")
    return hook
