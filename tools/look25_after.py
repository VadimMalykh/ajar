"""MAP25's AFTER, its looks (PLAN.md, "Look: MAP25's AFTER, the board (2026-12-03; chosen 2026-12-04: sky 1, the base
alone in every group)"): the map's side.
tools/map_opendoor.py calls before_dress(lv) just before tools/map_opendoor_after.py's dress() (AFTER in the Doom
textures its NOW twin shows taken) and dress(lv) just after it, in both versions of the map (ajar.pk3's and the one
tools/classic.py sews to Entryway). The art: tools/gfx_look25_after.py (the base's), tools/gfx_look25_after_<n>.py
(a look's own, if it has any).

THE SWITCH, AJAR_AFTER25 (map_opendoor reads it):
  0        AFTER as it was built (map_opendoor_after.dress alone): this file is not even imported
  b        the base alone, in every group (the walls as today's)
  1, 2, 3  the base and look n in every group (tools/look25_after_<n>.py)
  unset    the table MIX_AFTER below, group by group, and its sky: Vadim's pick (2026-12-04), sky 1 and the base alone
           in every group (until then "as today" everywhere, an unset build byte for byte the AJAR_AFTER25=0 build)
AJAR_AFTER25_SKY: 1, 2 or 3 (default 1), the sky of `b`, `1`, `2`, `3` (SKIES).
GROUPS, the board's rows: arrival (the machine hall, the post, the corridor, the passage, the night room, the
vestibule, the throat, the stand-in source room), spine (H to A, their offices and fire doors), hall (the hall, the
breach), wings (W1, E1, E2 and its strongroom, W3, E3, W4, E4, the stores and closet, the north stair's room),
outside (the court, the light wells, the yards). A group set to 0 is today's AFTER; a group set to "b" or a look has
the base and that look. The sky is the level's: whenever any group is not 0, every sector AFTER under F_SKY1 shows
the sky chosen (0: the level's own, SKY1), NOW and THEN keep the level's SKY1 (a sky transfer, as MAP22's THEN).

THE BASE (every group not 0):
  * the sky: AFTER's sky sectors tagged SKY_TAG (moreids where they have an id), one line AFTER (two cells of the
    hall alike, its upper never drawn) Static_Init(SKY_TAG, 255) with the sky's texture as its upper (SKIES); in the
    classic package Entryway AFTER's sky sectors too (piece_hooks, run by tools/classic.py); with each sky its air,
    every sector of the group tinted (`color`: surfaces only, never sprites, so a colour door keeps its colour) AIR,
    and under the open sky the light SKY_LIGHT (roofed places keep today's light unless the look says otherwise);
  * the machine hall's roof gone (its ceiling sectors F_SKY1, the walls to their height; the machine's top and the
    recess of its frame AFTER, 210, kept: the clocked door's other leaf hangs there, a working door, neither aged nor
    repainted, its empty face as the machine task left them; its trim, AJCKTR and AJCKTF, eighty years old since
    2026-12-05: AJ0CKTR, AJ0CKTF, OLD_CLOCK);
  * the machine dead: its textures AFTER (DEAD: the sides and flats; DEAD_LINES: the faces' lower textures) in
    eighty-year variants (gfx_look25_after draws them from Ajar's own);
  * what survives of the Institute: AFTER at every letter plate (A to H) and direction plate NOW, at every fire
    door's notice NOW of a door built AFTER, and at the clocks (the hall's, the canteen's), the same plate, notice or
    clock eighty years old: a wall sprite (AjarDecorAfter25, 20252, src/zscript/after25look.zs: non-solid, no tid)
    2 off the wall, its top where NOW's picture's top is (PICTURES; drawn by gfx_look25_after from Ajar's own pictures:
    the wall round it is the look's, never painted);
  * the doors a third age older (gfx_look25_after: eighty years, beside gfx_olddoor's AJO and AJQ): the far sides'
    surrounds AFTER (261, 262, 263: AJ0TR<n>, AJ0TF<n>), the frames AFTER 161, 162, 164 (their recess AJ0TRIM, AJ0TRIF;
    their empty face AJ0FRAME, by a marker: after25look.zs, AjarHandler.Link), the brass frame AFTER 177 (AJ0XA2,
    AJ0XF2, its face AJ0FRAME), the fire doors' third leaves AFTER (AJ0BOLT, their jambs AJ0TRIM, AJ0TRIF), and BLUE
    (a marker: AjarDoor.Show wears after25look.zs DoorSprite's table for it wherever it is, gfx_olddoor's eighty-year
    leaf AJE2; by rule an ordinary colour door); since 2026-12-05 (PLAN.md, "MAP25: the yellow door NOW, the
    cloakroom's backpack, AFTER one storey and its frames old") also the far sides' shut faces AFTER (261, 262, 263:
    the colour door's AJDRn, shown while its door hangs nowhere, is AJDEn, gfx_olddoor's eighty-year leaf, by the
    frames' marker, after25look.zs Blank; FAR_IDS_AFTER). THE DOORS' AGES AFTER, one rule: the frame is the base's (its recess,
    trim and empty face eighty years old); what hangs in it is the engine's. An old self AFTER (then.zs OldHangAfter: a
    colour door left hanging NOW or THEN, forty or eighty years, shut) is drawn on the frame's line as its own face,
    AJDQn or AJDEn, and the empty-face marker changes only AJFRAME, so the old self shows in the aged frame as the
    machine task draws it; when it goes the face is AJ0FRAME again. A colour door hung AFTER is itself (BLUE's look
    alone is aged); the clocked door's leaf in 210 is untouched.

A LOOK (tools/look25_after_<n>.py; HOW TO WRITE ANOTHER AFTER LOOK: in tools/look25_after_1.py) is data and hooks,
read by Look below, applied to every sector of a group set to it after the base, before the sky's tagging:
  REGIONS / DEFAULT   roles by region name (region_name(): look25.NAME's, "machine", "court", "wells", "yards")
  AJAR                Ajar's names to new names (before the dressing: what NOW untaken shows), per region "ajar"
  dress(A)            anything else, through A (an AfterLook: open, flat, wall, light, color, decor, pieces ...)
  gfx_look25_after_<n>.make(out, S)   its own art (S: lv.AFTERSPEC)
tools/look25_after_compare.py checks that nothing moved; tools/board25a_shots.sh photographs the board (MODE=30).
"""
import math
import os

import ajarmap
import puzzle25 as P

GROUPS = ("arrival", "spine", "hall", "wings", "outside")
# The choice: group -> 0 (AFTER as it was), "b" (the base alone) or a look 1..3 (the base and that look);
# "sky" -> 0 (the level's own) or 1..3 (SKIES). Vadim's pick, 2026-12-04, from the board with today's AFTER, the base
# and look 1 on it (looks 2 and 3 were never shown): sky 1, the base alone in every group.
MIX_AFTER = {
    "sky":     1,
    "arrival": "b",
    "spine":   "b",
    "hall":    "b",
    "wings":   "b",
    "outside": "b",
}
DX = -6144                                  # AFTER = NOW + (DX, 0)
AFTER_X = -3168
SKY = "F_SKY1"
SKIES = {1: "SKY2", 2: "SKY3", 3: "AJ0SKY3"}    # Doom II's town, Doom II's hell (the IWAD's, by name); Ajar's evening
AIR = {0: None, 1: 0xFFD8B0, 2: 0xFFC0B0, 3: 0xD0DCEC}   # the air with each sky (surfaces only)
SKY_LIGHT = {0: 176, 1: 176, 2: 160, 3: 176}    # the light under the open sky
HAZE = {0: None, 1: None, 2: None, 3: None}     # (fadecolor, fogdensity) under the open sky: tried, left out (PLAN.md)
TRIED_HAZE = {1: (0xB8A890, 48), 2: (0x906058, 48), 3: (0x8890A0, 48)}   # AJAR_AFTER25_HAZE=1: the haze tried
SKY_TAG = 2590                              # AFTER's sky sectors (moreids where they have an id)
DECOR_T = 20252                             # AjarDecorAfter25 (after25look.zs)
PIC, AGED, FACE = 0, 1, 2                   # its args[1]: a picture on a wall; a colour door's eighty-year look; a frame's
                                            # empty face aged (args[0] the frame's line id)
FRAME_IDS_AFTER = {161: "hall", 162: "hall", 164: "spine", 177: "arrival"}
# the machine's own textures AFTER (map_opendoor_machine: MAP11's MC, B4, DS, DT parts in NOW's look, the ducts' flat,
# the desk's panel, the dead faces gfx_longrun.mach_name(face, True)) -> their eighty-year names
DEAD = {"AJIMC3": "AJ0MC", "AJIB43": "AJ0B4", "AJIDS3": "AJ0DS", "AJIDT3": "AJ0DT", "AJUDU3": "AJ0DU"}
DEAD_LINES = {"AJTHK3": "AJ0HK", **{f"AJUX{f}1": f"AJ0X{f}" for f in "NWEABIJKLO"}}
# the doors' third age: far sides' surrounds, frames' trim, the brass, the fire doors' leaves
OLD_TRIM = {"AJTRIM": "AJ0TRIM", "AJTRIMF": "AJ0TRIF"}
OLD_FAR = {**{f"AJTR{c}": f"AJ0TR{c}" for c in range(1, 7)}, **{f"AJTF{c}": f"AJ0TF{c}" for c in range(1, 7)}}
OLD_BRASS = {"AJXA2": "AJ0XA2", "AJXF2": "AJ0XF2"}
def aged_bolt(w):
    """A fire door's leaf `w` wide (not 64) eighty years on: AJ0B0128 ..."""
    return f"AJ0B{w:04d}"


# (a fire door's leaf of each width: ajarmap.bolt_face, gfx_look25_after.make ages each)
OLD_LEAF = {"AJBOLT": "AJ0BOLT", **{ajarmap.bolt_face(w): aged_bolt(w) for w in ajarmap.BOLT_WIDTHS if w != 64},
            **OLD_TRIM}
OLD_CLOCK = {"AJCKTR": "AJ0CKTR", "AJCKTF": "AJ0CKTF"}     # the machine's frame AFTER (210): its trim (2026-12-05)
# a far side's shut face AFTER: the colour door's own (AJDRn) -> its eighty years (gfx_olddoor's AJDEn)
OLD_FACE = {f"AJDR{c}": f"AJDE{c}" for c in range(1, 7)}
FAR_IDS_AFTER = (261, 262, 263)             # the far sides AFTER (RED's in H, BLUE's in the night room, GREEN's in the
                                            # hall): their shut face aged by the frames' marker (FACE)
PIC_SPRITES = ("AJ0P", "AJ0Q", "AJ0R", "AJ0S")  # the pictures' sprites, 26 frames each (after25look.zs SPRS)
BLUE = 2
NOTES = []


def setting():
    """(groups {group: 0 | "b" | n}, sky 0..3) from AJAR_AFTER25 and AJAR_AFTER25_SKY."""
    v = (os.environ.get("AJAR_AFTER25") or "mix").strip()
    sky = (os.environ.get("AJAR_AFTER25_SKY") or "1").strip()
    assert sky in ("1", "2", "3"), f"AJAR_AFTER25_SKY={sky}: 1, 2 or 3"
    if v == "mix":
        groups = {g: MIX_AFTER[g] for g in GROUPS}
        for g, n in groups.items():
            assert n in (0, "b", 1, 2, 3), (g, n)
        assert MIX_AFTER["sky"] in (0, 1, 2, 3)
        return groups, MIX_AFTER["sky"]
    assert v in ("b", "1", "2", "3"), f"AJAR_AFTER25={v}: unset, 0, b, 1, 2 or 3"
    return {g: v if v == "b" else int(v) for g in GROUPS}, int(sky)


# =============================================================================================================
# WHERE: each sector AFTER's group and region (by its NOW twin's region, or its place)
# =============================================================================================================
def boxes():
    import map_opendoor as M
    wings = [M.W1_BOX, M.E1_BOX, M.E2_BOX, M.STRONG_BOX, *M.W3_BOXES, M.E3_BOX, M.W4_BOX, M.E4_BOX, M.ST_BOX,
             M.ST_CLOSET, *M.NS_BOXES]
    outside = [M.COURT, *M.WELLS.values(), *(b for b, sides in M.YARDS.values())]
    spine = list(M.STRETCH_BOX.values()) + [b for rooms in M.OFFICES.values() for b, d, o in rooms]
    return wings, outside, spine


def grown(b, k):
    return (b[0] - k, b[1] - k, b[2] + k, b[3] + k)


def inside(p, b):
    return b[0] <= p[0] <= b[2] and b[1] <= p[1] <= b[3]


WING_REGIONS = {P.W1, P.E1, P.E2, P.W3, P.E3, P.W4, P.E4, P.ST, P.NS}


def group_of(c, region):
    """The group of a sector AFTER whose centre is c (NOW's coordinates); `region` its NOW twin's, or None."""
    import map_opendoor as M
    if c[1] > 320 or region in (P.SRC, P.NIGHT):
        return "arrival"
    if region in (P.HALL, P.LODGE):
        return "hall"
    if region in P.STRETCHES:
        return "spine"
    if region in WING_REGIONS:
        return "wings"
    wings, outside, spine = boxes()
    if inside(c, grown(M.HALL_BOX, 16)) or c[1] < M.HALL_BOX[1]:
        return "hall"
    if any(inside(c, grown(b, 16)) for b in wings):
        return "wings"
    if any(inside(c, grown(b, 32)) for b in outside):
        return "outside"
    return "spine"


def region_name(c, region, group):
    """A region's name for a look (look25.NAME's; the machine hall and what is round it "machine"; "court", "wells",
    "yards" outside; a sector of no region of its group's: the stretch or wing its centre is in)."""
    import look25
    import map_opendoor as M
    if group == "arrival" and c[0] >= 600 and c[1] >= 1300:
        return "machine"
    if region in look25.NAME:
        return look25.NAME[region]
    if group == "outside":
        if any(inside(c, grown(b, 32)) for b in M.WELLS.values()):
            return "wells"
        if any(inside(c, grown(b, 32)) for b, s in M.YARDS.values()):
            return "yards"
        return "court"
    if group == "hall":
        return "hall"
    if group == "arrival":
        return "night" if c[1] >= M.NIGHT[1] and c[0] < 600 else "src"
    for r in P.STRETCHES + tuple(sorted(WING_REGIONS)):
        if any(inside(c, grown(b, 16)) for b in M.rooms_of(r)):
            return look25.NAME[r]
    return "spine" if group == "spine" else "wings"


def box_of(poly):
    xs, ys = [p[0] for p in poly], [p[1] for p in poly]
    return min(xs), min(ys), max(xs), max(ys)


def point_in(poly, x, y):
    n = False
    for a, b in zip(poly, poly[1:] + poly[:1]):
        if (a[1] > y) != (b[1] > y) and x < a[0] + (y - a[1]) * (b[0] - a[0]) / (b[1] - a[1]):
            n = not n
    return n


def is_after(poly):
    return all(p[0] < AFTER_X for p in poly)


# =============================================================================================================
# THE PICTURES THAT SURVIVE (the base): wall sprites, their spec for the art, their place for the map
# =============================================================================================================
BUTTON_Z = 48               # map_opendoor.BUTTON_Z


def notice_rows(label, h, lamp):
    """gfx_opendoor.notice's numbers: (the card's top row, its bottom row, the button box's top row or None), rows from
    the ceiling of a wall h high."""
    lines = 2 + (2 if label else 0)
    ch = 8 + 10 * lines - (3 if label else 0)
    y1 = 72
    by = None
    if lamp:
        by = h - BUTTON_Z - 16
        y1 = max(4, min(y1, by - 6 - ch))
    return y1, y1 + ch, by


def clock_top(F, C):
    return min(C - 34, F + 172) + 21            # gfx_look25.p_clock: its centre, the rim's radius 18, a margin


def notice_crop(label, h, lamp):
    """The rows of the notice's texture its sprite AFTER shows: the card, its nail and its shadow (not the button)."""
    y1, y2, by = notice_rows(label, h, lamp)
    return y1 - 2, y2 + 2


def canvas(spec):
    """(w, h) of a picture's sprite AFTER (gfx_look25_after draws it at the canvas's top; the thing stands at its foot)."""
    kind = spec[0]
    if kind == "letter":
        return 80, 56
    if kind == "direction":
        return max(32, (len(spec[1]) * 6 - 1 + 14 + 1) // 2 * 2), 36
    if kind == "clock":
        return 40, 44
    if kind == "notice":
        r0, r1 = notice_crop(spec[1], spec[2], spec[3])
        return 64, r1 - r0
    raise AssertionError(spec)


class Pictures:
    """The surviving pictures AFTER: specs (each a tuple, drawn once: its index is its sprite and frame) and the
    things that show them."""

    def __init__(self):
        self.specs = []
        self.things = []                        # (x, y, angle, z over the floor, index)

    def index(self, spec):
        if spec not in self.specs:
            self.specs.append(spec)
        k = self.specs.index(spec)
        assert k < 26 * len(PIC_SPRITES), "too many pictures AFTER for PIC_SPRITES"
        return k

    def put(self, spec, at, angle, z):
        self.things.append((at[0], at[1], angle, z, self.index(spec)))


# =============================================================================================================
# THE CONTEXT a look works through
# =============================================================================================================
class AfterLook:
    """Everything a look may touch AFTER, and the record of it (lv.AFTERSPEC is built from it)."""

    def __init__(self, lv, groups, sky):
        import map_opendoor as M
        self.lv, self.m, self.M = lv, lv.m, M
        self.groups, self.sky = groups, sky
        m = self.m
        self.secs, self.polys = m.sectors, m.polys
        self.after = [i for i, poly in enumerate(self.polys) if is_after(poly)]
        now = {frozenset(poly): i for i, poly in enumerate(self.polys) if all(AFTER_X < p[0] < 2976 for p in poly)}
        self.twin = {}
        for i in self.after:
            j = now.get(frozenset((x - DX, y) for x, y in self.polys[i]))
            if j is not None:
                self.twin[i] = j
        self.group, self.region, self.rname, self.centre = {}, {}, {}, {}
        for i in self.after:
            b = box_of(self.polys[i])
            c = ((b[0] + b[2]) / 2 - DX, (b[1] + b[3]) / 2)
            j = self.twin.get(i)
            r = (self.secs[j].get("raw") or {}).get("user_leak") if j is not None else None
            self.centre[i] = c
            self.region[i] = r
            self.group[i] = group_of(c, r)
            self.rname[i] = region_name(c, r, self.group[i])
        self.active = {i for i in self.after if self.groups[self.group[i]] != 0}
        self.snap = getattr(lv, "after_snapshot", {})        # (before_dress: each sector AFTER's own names)
        self.opened = set()                     # sectors whose ceiling a look or the base opened to the sky
        self.doom = set()                       # IWAD names used (checked, precached)
        self.line_rename = {}                   # name -> new, on every side of an active sector AFTER
        self.owner_rename = {}                  # sector -> {name: new}, on the parts of lines it owns
        self.pieces = {}                        # frozenset(p, q) -> texture: a one-sided piece AFTER (cut)
        self.piece_from = {}                    # frozenset(p, q) -> the start of the wall it was cut from (offsets)
        self.given = {}                         # sector -> {Ajar name: new} for given (explicit) line textures
        self.things = []                        # (x, y, type, angle, args, height)
        self.pictures = Pictures()
        self.counts = {}
        self._adj = None
        self.looks = {}

    # --- what is where ----------------------------------------------------------------------------------------
    def sectors(self, group=None, region=None, active=True):
        return [i for i in self.after if (not active or i in self.active) and (group is None or self.group[i] == group)
                and (region is None or self.rname[i] == region)]

    def box(self, i):
        return box_of(self.polys[i])

    def area(self, i):
        b = self.box(i)
        return (b[2] - b[0]) * (b[3] - b[1])

    def mid(self, i):
        """The centre of sector i in AFTER's own coordinates."""
        b = self.box(i)
        return ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)

    def height(self, i):
        return self.secs[i]["ceil"] - self.secs[i]["floor"]

    def raw(self, i):
        return self.secs[i].get("raw") or {}

    def is_leaf(self, i):
        return bool(self.raw(i).get("user_fire"))

    def is_lamp(self, i):
        """A lamp cell (its NOW twin lit as one)."""
        j = self.twin.get(i)
        return j is not None and self.secs[j]["light"] >= self.M.LIGHT["now"] + 24

    def wide(self, i, least=48):
        """Whether sector i is at least `least` across both ways (not a strip: a jamb, a lintel, a step's edge)."""
        b = self.box(i)
        return b[2] - b[0] >= least and b[3] - b[1] >= least

    def can_dress_wall(self, i):
        """Whether sector i's own wall is a room's (not a frame's or a door's, not the base's, not a look's own)."""
        w = self.secs[i]["wall"]
        return isinstance(w, str) and not w.startswith(("AJ", "DOOR")) and not self.is_leaf(i)

    def under_sky(self, i):
        return self.secs[i]["ctex"] == SKY

    def sector_at(self, x, y):
        for i in self.after:
            b = self.box(i)
            if b[0] <= x <= b[2] and b[1] <= y <= b[3] and point_in(self.polys[i], x + 0.25, y + 0.25):
                return i
        return None

    def neighbours(self, i):
        """The sectors AFTER sharing an edge with i (two-sided lines)."""
        if self._adj is None:
            edges = {}
            for k in self.after:
                poly = self.polys[k]
                for a, b in zip(poly, poly[1:] + poly[:1]):
                    edges[(a, b)] = k
            self._adj = {k: set() for k in self.after}
            for (a, b), k in edges.items():
                o = edges.get((b, a))
                if o is not None:
                    self._adj[k].add(o)
            # (edges split by a vertex of the other side: collinear overlaps)
            segs = {}
            for (a, b), k in edges.items():
                if a[0] == b[0]:
                    segs.setdefault(("v", a[0]), []).append((min(a[1], b[1]), max(a[1], b[1]), k))
                elif a[1] == b[1]:
                    segs.setdefault(("h", a[1]), []).append((min(a[0], b[0]), max(a[0], b[0]), k))
            for key, ss in segs.items():
                ss.sort()
                for n, (lo, hi, k) in enumerate(ss):
                    for lo2, hi2, k2 in ss[n + 1:]:
                        if lo2 >= hi:
                            break
                        if k2 != k and min(hi, hi2) - max(lo, lo2) > 0:
                            self._adj[k].add(k2)
                            self._adj[k2].add(k)
        return self._adj[i]

    @staticmethod
    def rnd(*key):
        """A number in [0, 1) that hangs on `key` alone (deterministic)."""
        h = 2166136261
        for ch in repr(key).encode():
            h = ((h ^ ch) * 16777619) & 0xFFFFFFFF
        return h / 2 ** 32

    def noise(self, x, y, scale=256, seed=0):
        """Smooth value noise in [0, 1) over the level (cells of `scale`), deterministic."""
        fx, fy = x / scale, y / scale
        ix, iy = math.floor(fx), math.floor(fy)
        tx, ty = fx - ix, fy - iy
        tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
        g = lambda a, b: self.rnd("noise", seed, a, b)
        return (g(ix, iy) * (1 - tx) * (1 - ty) + g(ix + 1, iy) * tx * (1 - ty) + g(ix, iy + 1) * (1 - tx) * ty
                + g(ix + 1, iy + 1) * tx * ty)

    # --- what may change ------------------------------------------------------------------------------------------
    def _name(self, v):
        if isinstance(v, str) and not v.startswith("AJ") and v not in ("-", SKY):
            self.doom.add(v)
        return v

    def can_open(self, i):
        """A ceiling that may go to the sky: a room's (not a fire door's leaf or lintel, a frame's recess, a door's
        alcove, the night room's cover, a lamp's strip), with room under it."""
        s = self.secs[i]
        if s["ceil"] <= s["floor"] or self.is_leaf(i) or s.get("id") or (s.get("raw") or {}).get("user_ceils"):
            return False
        if isinstance(s["wall"], str) and s["wall"].startswith(("AJTR", "AJXA", "AJARCH", "DOORTRAK", "AJ0T",
                                                                "AJ0X", "AJXW", "DOORRED", "DOORBLU", "DOORYEL")):
            return False
        if s.get("lift") or s.get("special"):
            return False
        return s["ctex"] != SKY

    def open(self, i):
        """The ceiling of sector i goes to the sky (its height unchanged)."""
        assert self.can_open(i), (i, self.secs[i])
        self.secs[i]["ctex"] = SKY
        self.opened.add(i)

    def flat(self, i, floor=None, ceil=None):
        if floor:
            self.secs[i]["ftex"] = self._name(floor)
        if ceil:
            assert self.secs[i]["ctex"] != SKY or ceil == SKY, "a sky stays sky"
            self.secs[i]["ctex"] = self._name(ceil)

    def wall(self, i, tex):
        """Sector i's own walls (its one-sided lines and the faces over and under openings it owns) wear `tex`."""
        old = self.secs[i]["wall"]
        self.secs[i]["wall"] = self._name(tex)
        if self.secs[i]["side"] == old:
            self.secs[i]["side"] = tex

    def side(self, i, tex):
        """The face of a step up to sector i."""
        self.secs[i]["side"] = self._name(tex)

    def light(self, i, v):
        self.secs[i]["light"] = int(v)

    def color(self, i, rgb):
        self.secs[i]["color"] = rgb

    def rename_owned(self, i, old, new):
        """On the lines' parts sector i owns, `old` (as the map has it after today's dressing) wears `new`."""
        self.owner_rename.setdefault(i, {})[old] = self._name(new)

    def piece(self, p, q, tex):
        """A piece p-q (AFTER's coordinates) of a one-sided wall wears `tex`; the wall is cut there, and the rest of it
        laid on as before (its offsets go on from where the wall began)."""
        self.m.cut(p, q)
        self.pieces[frozenset((p, q))] = self._name(tex)

    def decor(self, x, y, sprite, angle=0):
        """One of Doom's decorations (decor25.zs KINDS, by sprite name) at x, y AFTER, always there (non-solid)."""
        import gfx_look25
        import look25
        kinds = gfx_look25.doom_kinds()
        assert sprite in kinds, f"{sprite}: not in decor25.zs KINDS"
        assert x < AFTER_X
        self.things.append((x, y, look25.DOOM_T, angle, (kinds.index(sprite), look25.ALWAYS), None))
        self.doom_sprites = getattr(self, "doom_sprites", set()) | {sprite}

    def remove_decor(self, sprites):
        """Doom's decorations AFTER (today's: those of a region taken NOW) of these sprites go, where active."""
        import gfx_look25
        import look25
        kinds = gfx_look25.doom_kinds()
        gone = {kinds.index(s) for s in sprites}
        keep, n = [], 0
        for th in self.m.things:
            if (th["type"] == look25.DOOM_T and th["x"] < AFTER_X and th["args"][1] == look25.ALWAYS
                    and th["args"][0] in gone):
                k = self.sector_at(th["x"], th["y"])
                if k is not None and k in self.active:
                    n += 1
                    continue
            keep.append(th)
        self.m.things[:] = keep
        return n


# =============================================================================================================
# APPLY
# =============================================================================================================
def before_dress(lv):
    """Before map_opendoor_after.dress (which puts Doom's names over them): each sector AFTER's own names."""
    lv.after_snapshot = {i: {k: s[k] for k in ("wall", "side", "ftex", "ctex")}
                         for i, (s, poly) in enumerate(zip(lv.m.sectors, lv.m.polys)) if is_after(poly)}


def dress(lv):
    """After map_opendoor_after.dress: the switch's AFTER, or nothing. Returns a line for the build's figures, or None."""
    groups, sky = setting()
    if all(v == 0 for v in groups.values()):
        return None
    A = AfterLook(lv, groups, sky)
    lv.AFTERLOOK = A
    base(A)
    for n in sorted({v for v in groups.values() if v not in (0, "b")}):
        look = Look(n)
        A.looks[n] = look
        look.apply(A, [g for g, v in groups.items() if v == n])
    the_sky(A)
    put_things(A)
    install_hook(A)
    check_iwad(A)
    lv.AFTERSPEC = spec(A)
    used = sorted({g: v for g, v in groups.items()}.items())
    return (f"    MAP25 AFTER's look: {', '.join(f'{g} {v}' for g, v in used)}, sky {sky} ({SKIES.get(sky, 'SKY1')}): "
            f"{len(A.active)} of {len(A.after)} sectors AFTER dressed; {A.counts.get('machine_sky', 0)} of the machine "
            f"hall's under the sky, {len(A.opened)} ceilings opened in all, {A.counts.get('sky', 0)} sectors tagged "
            f"{SKY_TAG} for the sky; {len(A.pictures.things)} pictures that survive ({len(A.pictures.specs)} drawn); "
            f"{A.counts.get('aged', 0)} sectors of doors aged; {len(A.doom)} IWAD names; "
            + "; ".join(f"look {n}: {A.counts.get(('look', n), '')}" for n in A.looks))


def base(A):
    import map_opendoor as M
    import map_opendoor_machine as MM
    secs = A.secs
    # the machine hall's roof gone: its rooms' ceilings (not the machine's body, nor the recess of its frame AFTER, 210,
    # in its south face: the clocked door's other leaf hangs there under the machine's top)
    hall = MM.LB((0, 0) + MM.SIZE)
    recess, = [MM.LB(r) for r, change in MM.MACHINE if change is None]
    n = 0
    for i in A.sectors("arrival"):
        c = A.centre[i]
        if inside(c, hall) and not inside(c, recess) and A.can_open(i):
            A.open(i)
            n += 1
    A.counts["machine_sky"] = n
    # the machine dead; the doors a third age older
    aged = 0
    frames = []
    for n_ in (101, 102, 104):
        a, b, out = {101: ((-1584, M.HALL_BOX[1]), (-1520, M.HALL_BOX[1]), (0, -1)),
                     102: ((M.HALL_BOX[0], -7088), (M.HALL_BOX[0], -7024), (-1, 0)),
                     104: ((720, -4336), (784, -4336), (0, -1))}[n_]
        frames.append(M.recess_box(a, b, out))
    for i in sorted(A.active):
        s = secs[i]
        for k in ("wall", "side", "ftex", "ctex"):
            v = s[k]
            new = DEAD.get(v)
            if A.is_leaf(i):
                new = OLD_LEAF.get(v, new)
            elif v in OLD_FAR or v in OLD_BRASS or v in OLD_CLOCK:
                new = OLD_FAR.get(v) or OLD_BRASS.get(v) or OLD_CLOCK.get(v)
            elif v in OLD_TRIM and any(inside(A.centre[i], grown(f, 1)) for f in frames):
                new = OLD_TRIM[v]
            if new:
                s[k] = new
                aged += k == "wall"
    A.counts["aged"] = aged
    A.line_rename.update(DEAD_LINES)
    A.line_rename.update(OLD_FACE)              # (the far sides' faces as the map has them; the engine's: the marker)
    A.line_rename.update(OLD_CLOCK)
    A.leaf_rename = dict(OLD_TRIM)              # a leaf's jambs (lines with AJTRIM given)
    # the markers: BLUE's eighty years, the frames' empty faces
    if A.groups["hall"] != 0:                   # (where it stands makes no difference: by BLUE AFTER)
        x, y = M.BLUE_AT
        A.things.append((x + DX, y + 64, DECOR_T, 0, (BLUE, AGED), None))
    for fid, g in FRAME_IDS_AFTER.items():
        if A.groups[g] != 0:
            pt = frame_spot(A, fid)
            if pt:
                A.things.append((pt[0], pt[1], DECOR_T, 0, (fid, FACE), None))
    for fid in FAR_IDS_AFTER:
        pt = frame_spot(A, fid)
        assert pt, f"MAP25: no far side {fid} AFTER"
        near = [A.sector_at(pt[0] + dx, pt[1] + dy) for dx, dy in ((4, 0), (-4, 0), (0, 4), (0, -4))]
        g = next(A.group[i] for i in near if i is not None)
        if A.groups[g] != 0:
            A.things.append((pt[0], pt[1], DECOR_T, 0, (fid, FACE), None))
    pictures(A)


def frame_spot(A, fid):
    """A spot AFTER near frame line fid (its marker: where it stands makes no difference)."""
    for key, props in A.m.lineprops.items():
        if props.get("id") == fid:
            p, q = tuple(key)
            return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    return None


def pictures(A):
    """The letter plates, direction plates, clocks and fire doors' notices that survive AFTER (wall sprites)."""
    import look25
    import map_opendoor as M
    import map_opendoor_after as MA
    pics = A.pictures
    for idx, (region, a, b, out, kind, times, params) in enumerate(look25.places()):
        if "N" not in times or kind not in ("letter", "direction", "clock"):
            continue
        P0, P1 = look25.oriented((a[0] + DX, a[1]), (b[0] + DX, b[1]), out)
        mx, my = (P0[0] + P1[0]) / 2, (P0[1] + P1[1]) / 2
        i = A.sector_at(mx - out[0] * 4, my - out[1] * 4)
        if i is None or i not in A.active:
            continue
        F, C = A.secs[i]["floor"], A.secs[i]["ceil"]
        if kind == "letter":
            spec, top = ("letter", params["letter"]), min(C - 12, F + 168)
        elif kind == "direction":
            spec, top = ("direction", params["label"], params["side"]), F + 150
        else:
            spec, top = ("clock", params["stopped"]), clock_top(F, C)
        pics.put(spec, (mx - out[0] * 2, my - out[1] * 2), angle_of((-out[0], -out[1])), top - F - canvas(spec)[1])
    # the notices: every NOW notice of a fire door built AFTER (lv.buttons names their doors; D1's and D9's plain ones)
    no_after = {(p, q) for name, face, p, q in A.lv.buttons if name in P.NO_AFTER}
    for key, props in A.m.lineprops.items():
        tex = props.get("mid")
        if not (isinstance(tex, str) and tex.startswith("AJ5N")):
            continue
        p, q = sorted(tuple(key))
        if not all(AFTER_X < v[0] < 2976 for v in (p, q)) or (p, q) in no_after or (q, p) in no_after:
            continue
        look, part, shift, label, h, lamp = M.NOTICES[tex]
        if look != 3:
            continue
        P0, P1 = (p[0] + DX, p[1]), (q[0] + DX, q[1])
        mx, my = (P0[0] + P1[0]) / 2, (P0[1] + P1[1]) / 2
        d = (P1[0] - P0[0], P1[1] - P0[1])
        ln = math.hypot(*d)
        nrm = (d[1] / ln, -d[0] / ln)
        for s in (1, -1):
            i = A.sector_at(mx + s * nrm[0] * 4, my + s * nrm[1] * 4)
            if i is not None:
                break
        if i is None or i not in A.active:
            continue
        into = (s * nrm[0], s * nrm[1])
        spec = ("notice", label, h, bool(lamp))
        r0, r1 = notice_crop(label, h, lamp)
        F, C = A.secs[i]["floor"], A.secs[i]["ceil"]
        pics.put(spec, (mx + into[0] * 2, my + into[1] * 2), angle_of(into), (C - F) - r1)
    A.counts["pictures"] = len(pics.things)


def angle_of(v):
    return round(math.degrees(math.atan2(v[1], v[0]))) % 360


class Look:
    """Look n: tools/look25_after_<n>.py (its tables and hooks)."""

    def __init__(self, n):
        import importlib
        self.n = n
        try:
            self.mod = importlib.import_module(f"look25_after_{n}")
        except ImportError:
            raise SystemExit(f"AJAR_AFTER25: look {n} is not written yet (tools/look25_after_{n}.py)")

    def region(self, name):
        """A region's roles (DEFAULT under REGIONS[name]); missing roles: today's."""
        d = dict(getattr(self.mod, "DEFAULT", {}))
        d.update(getattr(self.mod, "REGIONS", {}).get(name, {}))
        return d

    def apply(self, A, groups):
        mine = [i for i in A.after if A.group[i] in groups and i in A.active]
        roles(A, self, mine)
        if hasattr(self.mod, "dress"):
            out = self.mod.dress(A, mine)
            if out:
                A.counts[("look", self.n)] = out


ROLE_PIECE = {"T": "trim", "J": "jamb", "P": "panel"}


def roles(A, look, mine):
    """A look's roles (REGIONS, DEFAULT) and Ajar's names (AJAR, a region's "ajar") on its sectors: their walls, steps,
    floors, ceilings (a lamp cell's `lamp`), light; and the pieces NOW cuts (trims, jambs, panels, the pictures'
    places), cut AFTER too where the look gives them."""
    import look25
    mineset = set(mine)
    ajar_all = dict(getattr(look.mod, "AJAR", {}))
    for i in mine:
        r = look.region(A.rname[i])
        aj = dict(ajar_all, **r.get("ajar", {}))
        s = A.secs[i]
        own = A.snap.get(i, {})
        tw = A.secs[A.twin[i]] if i in A.twin else own
        # Ajar's names first (look 3's): by the name NOW untaken shows (the twin's), else the sector's own
        for k in ("wall", "side", "ftex", "ctex"):
            v = tw.get(k) if k in tw else None
            if aj and v in aj and not (k == "ctex" and s[k] == SKY):
                s[k] = A._name(aj[v])
        if aj:
            A.given[i] = aj
        wallish = look25.aji3(tw.get("wall")) or str(tw.get("wall", "")).startswith(("AJSW", "AJDUW"))
        if "wall" in r and wallish and not aj.get(tw.get("wall")):
            A.wall(i, r["wall"])
        side = tw.get("side")
        if isinstance(side, str) and side.startswith("AJ5U") and side.endswith("S0") and "step" in r:
            A.side(i, r["step"])
        if isinstance(tw.get("ftex"), str) and tw["ftex"].startswith("AJIF") and "floor" in r:
            A.flat(i, floor=r["floor"])
        if isinstance(tw.get("ctex"), str) and tw["ctex"].startswith(("AJIK", "AJDUK")) and s["ctex"] != SKY:
            want = r.get("lamp", r.get("ceil")) if A.is_lamp(i) else r.get("ceil")
            if want:
                A.flat(i, ceil=want)
        if "light" in r and s["ctex"] != SKY:
            A.light(i, r["light"](s["light"]) if callable(r["light"]) else r["light"])
    # the pieces: where NOW's look cut its walls (look25: trims, jambs, panels, pictures), if the look gives the role
    L = getattr(A.lv, "LOOKSPEC", None)
    if L is None:
        return
    n = 0
    for fc in L.faces:
        P0, P1 = fc["P0"], fc["P1"]
        if not all(AFTER_X < p[0] < 2976 for p in (P0, P1)):
            continue
        p, q = (P0[0] + DX, P0[1]), (P1[0] + DX, P1[1])
        d = (q[0] - p[0], q[1] - p[1])
        ln = math.hypot(*d)
        rx, ry = d[1] / ln, -d[0] / ln                      # the room: on the right of p -> q
        i = A.sector_at((p[0] + q[0]) / 2 + rx * 2, (p[1] + q[1]) / 2 + ry * 2)
        if i is None or i not in mineset or not one_sided(A, i, p, q):
            continue
        r = look.region(A.rname[i])
        if fc["kind"] == "alias":
            role = ROLE_PIECE[fc["name"][6]]
            tex = r.get(role) or (r.get("trim") if role == "jamb" else None)
        else:
            spec = L.pics[fc["name"]]
            tex = r.get("pics", {}).get(spec["pic"]) or r.get(f"pic{spec['w']}")
        if tex:
            A.piece(p, q, tex)
            n += 1
    if n:
        A.counts["pieces"] = A.counts.get("pieces", 0) + n


def one_sided(A, i, p, q):
    """Whether p-q lies on a one-sided edge of sector i (no sector AFTER beyond it)."""
    poly = A.polys[i]
    for a, b in zip(poly, poly[1:] + poly[:1]):
        if (a[0] == b[0] == p[0] == q[0] and min(a[1], b[1]) <= min(p[1], q[1]) and max(p[1], q[1]) <= max(a[1], b[1])) \
                or (a[1] == b[1] == p[1] == q[1] and min(a[0], b[0]) <= min(p[0], q[0]) and max(p[0], q[0]) <= max(a[0], b[0])):
            m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
            d = (q[0] - p[0], q[1] - p[1])
            ln = math.hypot(*d)
            o = A.sector_at(m[0] - d[1] / ln * 2, m[1] + d[0] / ln * 2)
            return o is None
    return False


def the_sky(A):
    """Light and air under the open sky, the tint everywhere active, and the sky transfer."""
    sky_light = SKY_LIGHT[A.sky]
    air = AIR[A.sky]
    haze = TRIED_HAZE.get(A.sky) if os.environ.get("AJAR_AFTER25_HAZE") == "1" else HAZE[A.sky]
    for i in A.active:
        s = A.secs[i]
        look = A.looks.get(A.groups[A.group[i]])
        r = look.region(A.rname[i]) if look else {}
        if s["ctex"] == SKY:
            s["light"] = r.get("sky_light", sky_light)
            if haze:
                s["raw"] = dict(s.get("raw") or {}, fadecolor=haze[0], fogdensity=haze[1])
        if s.get("color") is None:
            s["color"] = r.get("air", air)
    if not A.sky:
        return
    n = 0
    for i in A.after:
        s = A.secs[i]
        if SKY in (s["ctex"], s["ftex"]):
            raw = s.get("raw") or {}
            s["raw"] = dict(raw, moreids=(raw.get("moreids", "") + " " + str(SKY_TAG)).strip())
            n += 1
    A.counts["sky"] = n
    assert not any(s.get("id") == SKY_TAG for s in A.secs), "SKY_TAG is some sector's id"
    # the transfer line: between two cells of the hall AFTER alike (its upper is never drawn)
    import map_opendoor as M
    hb = M.HALL_BOX
    edges = {}
    for i in A.after:
        if not inside(A.centre[i], hb):
            continue
        poly = A.polys[i]
        for a, b in zip(poly, poly[1:] + poly[:1]):
            edges[(a, b)] = i
    for (a, b), i in sorted(edges.items()):
        o = edges.get((b, a))
        if o is None:
            continue
        s, t = A.secs[i], A.secs[o]
        if (s["floor"], s["ceil"], s["ctex"]) == (t["floor"], t["ceil"], t["ctex"]) and s["ceil"] > s["floor"] \
                and frozenset((a, b)) not in A.m.lineprops and not any(c in A.m.cuts for c in (a, b)) \
                and abs(a[0] - b[0]) + abs(a[1] - b[1]) >= 64:
            A.m.line(a, b, special=190, args=(SKY_TAG, 255), upper=SKIES[A.sky])
            A.sky_line = (a, b)
            break
    else:
        raise AssertionError("no line in the hall AFTER for the sky transfer")
    A._name(SKIES[A.sky])
    A.piece_hooks = []
    A.lv.piece_hooks = [lambda pieces: piece_sky(A, pieces)]


def piece_sky(A, pieces):
    """tools/classic.py: Entryway AFTER's sky sectors (piece 2) tagged as AFTER's, and (the arrival's group not 0) every
    sector of it in AFTER's air."""
    n = t = 0
    air = AIR[A.sky] if A.groups["arrival"] != 0 else None
    for p in pieces:
        if getattr(p, "number", None) != 2:
            continue
        for d in p.sectors:
            if d is None:
                continue
            if air is not None and not any(k.startswith("color_") for k in d):
                d.update(color_floor=air, color_ceiling=air, color_walltop=air, color_wallbottom=air)
                t += 1
            if SKY not in (d.get("textureceiling"), d.get("texturefloor")):
                continue
            d["moreids"] = (d.get("moreids", "") + " " + str(SKY_TAG)).strip()
            n += 1
    NOTES.append(f"Entryway AFTER (classic): {n} sky sectors tagged {SKY_TAG}, {t} in AFTER's air")


def put_things(A):
    """Every thing AFTER the looks add, after every other thing of the map (none moves in the order)."""
    m = A.m
    for x, y, angle, z, k in A.pictures.things:
        m.thing(x, y, DECOR_T, angle=angle, args=(k, PIC), height=z)
    for x, y, t, angle, args, z in A.things:
        kw = dict(height=z) if z is not None else {}
        m.thing(x, y, t, angle=angle, args=args, **kw)


def install_hook(A):
    """The line hook, last of all: the dead machine's faces, the leaves' jambs, a look's pieces and renames."""
    m = A.m
    old = m.line_hook
    active = A.active
    leaves = {i for i in active if A.is_leaf(i)}
    cut_from = {}
    for key in A.pieces:
        p, q = tuple(key)
        for i in A.after:
            if i in active:
                poly = A.polys[i]
                for a, b in zip(poly, poly[1:] + poly[:1]):
                    if on(a, b, p) and on(a, b, q):
                        cut_from[i] = cut_from.get(i, []) + [(a, b)]

    def hook(ld, sides, a, b, si, other, given):
        if old:
            old(ld, sides, a, b, si, other, given)
        for key, f, o in (("sidefront", si, other), ("sideback", other, si)):
            if key not in ld or f not in active:
                continue
            sd = sides[ld[key]]
            for part, owner in (("texturemiddle", f), ("texturetop", o), ("texturebottom", o)):
                v = sd.get(part)
                if not v:
                    continue
                own = owner if owner is not None else f
                if v in A.line_rename:
                    v = A.line_rename[v]
                if f in leaves and v in A.leaf_rename:
                    v = A.leaf_rename[v]
                v = A.owner_rename.get(own, {}).get(v, v)
                g = given.get({"texturemiddle": "mid", "texturetop": "upper", "texturebottom": "lower"}[part])
                if g and f in A.given and g in A.given[f]:
                    v = A.given[f][g]
                sd[part] = v
            if other is None and key == "sidefront":
                k = frozenset((a, b))
                if k in A.pieces:
                    sd["texturemiddle"] = A.pieces[k]
                for s0, s1 in cut_from.get(si, ()):
                    if on(s0, s1, a) and on(s0, s1, b) and (a, b) != (s0, s1) and "offsetx_mid" not in sd \
                            and "offsetx" not in sd:
                        u = math.hypot(a[0] - s0[0], a[1] - s0[1])
                        if u:
                            sd["offsetx_mid"] = float(u)
    m.line_hook = hook


def on(u, v, w):
    """w on the axis-aligned segment u-v."""
    return (min(u[0], v[0]) <= w[0] <= max(u[0], v[0]) and min(u[1], v[1]) <= w[1] <= max(u[1], v[1])
            and (u[0] == v[0] == w[0] or u[1] == v[1] == w[1]))


def spec(A):
    """lv.AFTERSPEC, what gfx_look25_after draws: the sky, the machine's and the doors' eighty-year names, the
    pictures, the looks' art modules."""
    return dict(sky=A.sky, dead={**DEAD, **DEAD_LINES}, doors={**OLD_FAR, **OLD_TRIM, **OLD_BRASS, **OLD_LEAF, **OLD_CLOCK},
                pictures=list(A.pictures.specs), looks=sorted(A.looks), doom=sorted(A.doom), A=A)


# =============================================================================================================
# THE IWAD and the precache (as look25's)
# =============================================================================================================
def check_iwad(A):
    import look25
    if not os.path.exists(look25.IWAD):
        NOTES.append(f"AFTER's Doom names not checked: no IWAD at {look25.IWAD}")
        return
    tex, flats, sprites = look25.iwad_names(look25.IWAD)
    bad = sorted(nm for nm in A.doom if nm not in tex and nm not in flats)
    bad += sorted(f"sprite {nm}" for nm in getattr(A, "doom_sprites", ()) if nm not in sprites)
    assert not bad, f"MAP25's AFTER names what doom2.wad does not have: {bad}"
    NOTES.append(f"AFTER's Doom names checked against {look25.IWAD}: {len(A.doom)} textures and flats, "
                 f"{len(getattr(A, 'doom_sprites', ()))} sprites")


def precache(mapinfo, lv):
    """map_opendoor's MAPINFO edit ({old line: new line}, look25.mapinfo's): AFTER's IWAD names added to MAP25's
    PrecacheTextures (they are on the map from the start, but a sky by transfer and the looks' flats are loaded with
    the level as the others are)."""
    import re
    S = getattr(lv, "AFTERSPEC", None)
    if not S or not S["doom"]:
        return mapinfo
    (old, new), = mapinfo.items()
    names = sorted(set(re.findall(r'"([^"]+)"', new)) | set(S["doom"]))
    return {old: "PrecacheTextures = " + ", ".join(f'"{n}"' for n in names)}
