"""MAP28 "Return to Depot": a standalone model of the level as PLAN.md's outline has it ("MAP28 'Return to Depot': the
labs accepted; the outline of the first version", 2026-12-07), before any map is built. In the manner of
tools/puzzle_night.py: a breadth-first search over every state the player can bring about, with variants.

    python3 tools/puzzle28.py               the whole report: claims 1 to 8 on the mended design, on the mended
                                            design with B as a plug, the tries; then the design as given
    python3 tools/puzzle28.py mended plug mended-tries abc abc-tries given given-tries   only those parts
    python3 tools/puzzle28.py way mended    the shortest way, as sentences (`way` alone: the design as given)
    python3 tools/puzzle28.py way <variant>...   the same for a variant (e.g. `way mended no_restT`)

Two designs. As given: the outline of 2026-12-07 (RED of the 13th hanging in a hall frame, the low road both ways).
Mended (`mended`, the session's decisions after the first run): A, no colour door on the 13th, its hall frames
dressing, and the goods door between the wing and the hall, bolted on the hall's side on the 13th (drawn once, for
good), sealed on the 15th; B, RED and BLUE open on the 15th only, and a frame at any other time refuses them
(`plug`: they hang there and open onto nothing); C, the low road a drop down to the works halt, back up with empty
hands only; E, the rig's room a region of its own on each day, its one door to the wing's corridor held shut on both
days while a door hangs in the rig (`no_interlock`: A, B, C alone, the rig standing open; kept as history).

Times: A AFTER, S the 15th (SIDE), T THEN (the 13th, from 23.45), N NOW (11.45). A region's last letter is its time.
Doors: C the clocked door; R15, B15 RED and BLUE of the 15th; R13 RED of the 13th (a door of its own); Y YELLOW.
The rules are the code's (src/zscript/ajar.zs, then.zs, night.zs, reach.zs), as read on 2026-12-07:
  - one door carried at most; a door is put down only into a frame or onto a stand (night.zs UseStand);
  - a hung door is taken down, or swapped, only from the frame's own side (reach.zs 3-8, 47-58: hands do not reach
    through an opening); the clocked door has two leaves (then.zs ClockedHang 1347) and comes down from either
    (ClockedUnhang 1356), never from the machine's far end AFTER (MachineRefuses 1311); the bare rig takes nothing
    (ClockedRefuses 1373) and its leaf comes down as any;
  - the clocked door hangs only where its other leaf has a free frame at the other time (ClockedTwin 1254,
    ClockedRefuses 1383-1411): at SIDE only in the machine and the rig (ClockReaches 1243); frames with no twin
    (`only=`) refuse it; frames that take it only refuse colour doors (1378);
  - a colour door opens onto its colour's far side at the frame's time (then.zs FarAt 1199): RED hung on the 13th
    opens into the 13th's wing whichever RED it is; where its colour has no far side at that time, the model says
    onto nothing (the code today: FarAt 1201-1206 falls back on ownFar, the door's own NOW line id, and Hang links
    the frame to it, ajar.zs 1037 and 1063-1064, Link 323-345: onto the NOW copy if one is built, else a portal set
    to a line that does not exist; nothing refuses. The mended design's B, refused, needs new code);
  - no `old` doors (ajarthen.Times(old=False)): a colour door hung THEN leaves nothing NOW (then.zs OldHang 1426), and
    keeps only the clocked door out of the twin (ClockedRefuses 1406);
  - a carried door used at a hung door is a swap (ajar.zs UseFrame 1341-1349); a carried colour door at a frame the
    clocked door hangs in takes its place, both leaves come down (then.zs 1413-1416).
Two reductions, both exact: the three hall frames of a day are the same to the model (same room, same kind, no twin),
so which door is in which is not told apart ("a hall frame"); and the cave's door is open from the start (the cave is
a dead end joined both ways to the ravine with nothing in it to use, so a state with it shut can do all that the same
state with it open can, less the detour: the lever is modelled in the variant `cave_lever`, for claim 7).
"""
import resource
import sys
import time
from array import array
from collections import Counter, deque

# --- the places -------------------------------------------------------------------------------------------------------
NAME = {
    "hallA": "the hall AFTER", "hallS": "the hall on the 15th", "wingS": "the wing on the 15th",
    "hallT": "the hall on the 13th", "wingT": "the wing on the 13th", "transitT": "the transit house THEN",
    "hillT": "the hillside THEN", "ravWT": "the ravine's west half THEN", "ravET": "the ravine's east half THEN",
    "caveT": "the cave THEN", "haltT": "the works halt THEN", "stop4T": "LINE 4's dead-end stop THEN",
    "shelterT": "the night shelter THEN", "shopT": "the fitters' shop THEN", "yardT": "the yard THEN",
    "laneT": "the lane (the last part begins: LastPart; the level's end is VIOLET in the brass frame)",
    "transitN": "the transit house NOW", "knollN": "the knoll NOW", "deckN": "the deck NOW",
    "pitN": "the pit east of the deck NOW", "ravWN": "the ravine's west half NOW", "hillN": "the hillside NOW",
    "caveN": "the cave NOW", "haltN": "the works halt NOW", "denN": "the den NOW", "shopN": "the shop's ruin NOW",
    "recessN": "YELLOW's choked recess NOW", "shelterN": "the night shelter NOW (the try with a frame there)",
    "rigS": "the rig's room on the 15th", "rigT": "the rig's room on the 13th",     # (E: the mended design's)
}
REGIONS = list(NAME)
NORTH = {"hallA", "hallS", "wingS", "rigS", "hallT", "wingT", "rigT", "transitT", "transitN", "knollN", "deckN"}
DEPOT = {"haltT", "stop4T", "shelterT", "shopT", "yardT", "laneT", "haltN", "denN", "shopN", "recessN", "shelterN"}
GOAL = "laneT"             # (the main graph's goal: past the wicket; the level ends in the last part, LastPart below)

# Links that are always there: (a, b, both ways)
WALKS = [
    ("hallT", "transitT", True),        # the Institute's corridor, the back door, the covered way (THEN only)
    ("transitN", "knollN", True),       # NOW the house's door opens to the knoll (THEN it is locked)
    ("hillT", "ravWT", True),           # the west steps THEN (both banks railed, the gate locked)
    ("hillN", "ravWN", True),           # the west steps NOW
    ("knollN", "ravWN", False), ("knollN", "pitN", False), ("hillN", "pitN", False),     # drops NOW
    ("ravET", "haltT", True),           # the low road (THEN only; NOW the rock)
    ("haltN", "shopN", True),           # the ruin, open at the back
]
STANDING = [("knollN", "deckN", True), ("deckN", "hillN", True), ("deckN", "ravWN", False), ("deckN", "pitN", False),
            ("pitN", "deckN", False)]   # the bridge NOW while it stands; the timber stair from the pit onto the deck
FELLED = [("ravWT", "ravET", True), ("pitN", "ravWN", True)]   # over the wreck THEN; NOW the ravine one piece
CAVE = [("ravWT", "caveT", True), ("ravWN", "caveN", True)]    # the cave's door, once its lever is pulled THEN
SQUEEZE = [("hallS", "wingS", True), ("hallT", "wingT", True), ("yardT", "laneT", False)]  # empty hands only

# Frames: name -> (region, kind, twin, shutter). Kinds: machine (the clocked door only; its leaf AFTER), farend (the
# machine's far end: takes nothing, its leaf not taken down there), clock (the clocked door only), bare (the rig on the
# 13th: takes nothing, its leaf comes down), colour (colour doors only, no twin), plain (any door).
FRAMES = {
    "MACH": ("hallS", "machine", "MACHA", None), "MACHA": ("hallA", "farend", "MACH", None),
    "RIGS": ("wingS", "clock", "RIGT", None), "RIGT": ("wingT", "bare", "RIGS", None),
    "f1S": ("hallS", "colour", None, None), "f2S": ("hallS", "colour", None, None), "f3S": ("hallS", "colour", None, None),
    "f1T": ("hallT", "colour", None, None), "f2T": ("hallT", "colour", None, None), "f3T": ("hallT", "colour", None, None),
    "PORT_T": ("transitT", "clock", "PORT_N", "PORTERS"), "PORT_N": ("transitN", "clock", "PORT_T", "PORTERS"),
    "F104T": ("hillT", "plain", "F104N", None), "F104N": ("hillN", "plain", "F104T", None),
    "FIT_T": ("haltT", "plain", "FIT_N", "FITTERS"), "FIT_N": ("haltN", "plain", "FIT_T", "FITTERS"),
    "F_T": ("shopT", "plain", "F_N", None), "F_N": ("shopN", "plain", "F_T", None),
}
SHELTER_FRAMES = {"SH_T": ("shelterT", "plain", "SH_N", "N4"), "SH_N": ("shelterN", "plain", "SH_T", "N4")}
SAME = (("f1S", "f2S", "f3S"), ("f1T", "f2T", "f3T"))      # frames the model does not tell apart
FNAME = {"MACH": "the machine's frame", "MACHA": "the machine's far end", "RIGS": "the rig", "RIGT": "the bare rig",
         "f1S": "a hall frame on the 15th", "f2S": "a hall frame on the 15th", "f3S": "a hall frame on the 15th",
         "f1T": "a hall frame on the 13th", "f2T": "a hall frame on the 13th", "f3T": "a hall frame on the 13th",
         "PORT_T": "the porters' bay THEN", "PORT_N": "the porters' bay NOW", "F104T": "frame 104 THEN (124)",
         "F104N": "frame 104 NOW", "FIT_T": "the fitters' bay THEN", "FIT_N": "the fitters' bay NOW",
         "F_T": "F THEN", "F_N": "F NOW", "SH_T": "the night shelter's frame THEN", "SH_N": "the shelter's frame NOW"}
STANDS = {"restS": "wingS", "restT": "wingT", "stand": "yardT", "restT2": "wingT"}     # restT2: the option two_rests
SNAME = {"restS": "the door rest on the 15th", "restT": "the door rest on the 13th", "stand": "the yard's stand",
         "restT2": "the second door rest on the 13th"}

# Doors. Far sides: (colour, time) -> region.
DOORS = ("C", "R15", "B15", "R13", "Y")
DNAME = {"C": "the clocked door", "R15": "RED of the 15th", "B15": "BLUE", "R13": "RED of the 13th", "Y": "YELLOW"}
COLOUR = {"C": None, "R15": "R", "B15": "B", "R13": "R", "Y": "Y"}
LEANS = {"R15": "hallS", "B15": "hallS", "Y": "shopT"}          # where a door leans at the start (taken from there only)
START = {"C": "f:MACH", "R15": "l", "B15": "l", "R13": "f:f3T", "Y": "l"}
FAR = {("R", "S"): "wingS", ("R", "T"): "wingT", ("B", "S"): "hallS", ("Y", "T"): "yardT", ("Y", "N"): "recessN"}
INSTITUTE = {"R15": {"hallA", "hallS", "wingS", "rigS"}, "B15": {"hallA", "hallS", "wingS", "rigS"},
             "R13": {"hallT", "wingT", "rigT"}}


# --- the clocks -------------------------------------------------------------------------------------------------------
def mins(s):
    h, m = s.split(".")
    return int(h) * 60 + int(m)


def hm(v):
    return f"{v // 60}.{v % 60:02d}"


NOON = mins("11.45")
START_HOUR = mins("23.45")
LINES = {   # name: (clock, first, last); tools/map_night.py in_service: first <= v < last, wrapping past midnight
    "PORTERS": ("transit", mins("22.00"), mins("5.00")),
    "FITTERS": ("halt", mins("5.00"), mins("18.00")),
    "LINE4": ("halt", mins("5.30"), mins("23.10")),
    "N4": ("halt", mins("23.30"), mins("4.30")),
}


def in_service(v, first, last):
    return first <= v < last if first < last else (v >= first or v < last)


def clock_row(clock):
    """The clock's hours: the start, then the hours at which one of its lines changes (tools/map_night.py row)."""
    changes = sorted({v for c, f, l in LINES.values() if c == clock for v in (f, l)})
    return [START_HOUR] + changes


ROW = {c: clock_row(c) for c in ("transit", "halt")}


def wound(clock, i):
    """The index of the hour one turn of the winder puts the clock on to (the next change; the start is not met
    again)."""
    row = ROW[clock]
    v = row[i]
    return row.index(next((c for c in row[1:] if c > v), row[1]))


# --- the state, packed in an int --------------------------------------------------------------------------------------
PLACES = [None, "h", "l"] + ["f:" + f for f in list(FRAMES) + list(SHELTER_FRAMES)] + ["s:" + s for s in STANDS]
PI = {p: i for i, p in enumerate(PLACES)}
RI = {r: i for i, r in enumerate(REGIONS)}
assert len(PLACES) <= 32 and len(REGIONS) <= 32
# bits: region 5, five doors 5 each, transit clock 2 + going 1, halt clock 3 + going 1, felled 1, cave 1, the goods
# door's bolt 1 (the mended design)
_SHIFT = {"region": 0, "C": 5, "R15": 10, "B15": 15, "R13": 20, "Y": 25}


def pack(s):
    # the three hall frames of a day are not told apart: the doors in them take the first frames in the doors' order
    for group in SAME:
        inside = [d for d in DOORS if s[d] and s[d][2:] in group]
        for d, f in zip(inside, group):
            s[d] = "f:" + f
    n = RI[s["region"]]
    for d in DOORS:
        n |= PI[s[d]] << _SHIFT[d]
    return (n | s["tc"] << 30 | int(s["tgo"]) << 32 | s["hc"] << 33 | int(s["hgo"]) << 36 | int(s["felled"]) << 37
            | int(s["cave"]) << 38 | int(s["bolt"]) << 39)


def unpack(t):
    s = {"region": REGIONS[t & 31], "hand": None}
    for d in DOORS:
        p = PLACES[(t >> _SHIFT[d]) & 31]
        s[d] = p
        if p == "h":
            s["hand"] = d
    s["tc"] = (t >> 30) & 3
    s["tgo"] = bool((t >> 32) & 1)
    s["hc"] = (t >> 33) & 7
    s["hgo"] = bool((t >> 36) & 1)
    s["felled"] = bool((t >> 37) & 1)
    s["cave"] = bool((t >> 38) & 1)
    s["bolt"] = bool((t >> 39) & 1)
    return s


def region_of(t):
    return REGIONS[t & 31]


class Level:
    """The level; each keyword is a variant: no_R15, no_restT, no_restS, no_switch (the transit house's), no_lever,
    no_winder (the works halt's), no_Y, no_stand, cave_lever (the cave's door shut until its lever is pulled),
    shelter_frame (a plain frame in the night shelter), lowroad_down (the low road one way, down only), far_take (a hung
    colour door taken down, or swapped, from its far side too: not the code's rule). Options that would close what
    fails (not the design): R13_nailed (RED of the 13th a fixed doorway, not to be taken), fitbay_clock (the
    fitters' bay takes the clocked door only)."""

    def __init__(self, **v):
        self.v = v
        self.frames = dict(FRAMES)
        if v.get("shelter_frame"):
            self.frames.update(SHELTER_FRAMES)
        if v.get("fitbay_clock"):         # an option: the fitters' bay takes the clocked door only, as the porters'
            for f in ("FIT_T", "FIT_N"):
                r, _, tw, sh = self.frames[f]
                self.frames[f] = (r, "clock", tw, sh)
        self.stands = {k: r for k, r in STANDS.items() if not v.get("no_" + k)}
        if not v.get("two_rests"):
            del self.stands["restT2"]
        self.walks = list(WALKS)
        self.squeeze = list(SQUEEZE)
        self.far_sides = dict(FAR)
        self.mended = v.get("mended")
        if v.get("lowroad_down") or self.mended:
            self.walks.remove(("ravET", "haltT", True))
            self.walks.append(("ravET", "haltT", False))
        if self.mended:
            # A: no colour door on the 13th; its hall frames are dressing (nothing hangs in them); the goods door
            for f in ("f1T", "f2T", "f3T"):
                del self.frames[f]
            # B: RED and BLUE open on the 15th only
            del self.far_sides[("R", "T")]
            # C: back up the low road with empty hands only
            if not v.get("lowroad_free_up"):
                self.squeeze.append(("haltT", "ravET", False))
            else:
                self.walks.append(("haltT", "ravET", False))
        # E: the rig's room, a region of its own on each day, its one door held shut while a door hangs in the rig
        self.interlock = self.mended and not v.get("no_interlock")
        if self.interlock:
            for f, room in (("RIGS", "rigS"), ("RIGT", "rigT")):
                _, kind, tw, sh = self.frames[f]
                self.frames[f] = (room, kind, tw, sh)
        self.at = {}                      # region -> frames used from there
        for f, (r, *_) in self.frames.items():
            self.at.setdefault(r, []).append(f)
        self.cache = {}

    def start(self):
        s = dict(region="hallA", hand=None, tc=0, tgo=True, hc=0, hgo=True, felled=False,
                 cave=not self.v.get("cave_lever"), bolt=False, **START)
        for d, k in (("R15", "no_R15"), ("Y", "no_Y"), ("B15", "no_B15")):
            if self.v.get(k):
                s[d] = None
        if self.mended:
            s["R13"] = None
        return pack(s)

    # the hours
    def hour(self, s, clock, when):
        i, go = (s["tc"], s["tgo"]) if clock == "transit" else (s["hc"], s["hgo"])
        v = ROW[clock][i]
        return v if when == "T" or not go else NOON

    def up(self, s, line, when):
        clock, first, last = LINES[line]
        return in_service(self.hour(s, clock, when), first, last)

    def reached(self, s, f):
        """Is frame f reached from its own side (its shutter, if any, up at its time)?"""
        r, _, _, shutter = self.frames[f]
        return shutter is None or self.up(s, shutter, r[-1])

    def fills(self, s):
        """{frame: (door, real)}: real False for the clocked door's other leaf."""
        out = {}
        for d in DOORS:
            p = s[d]
            if p and p[0] == "f":
                f = p[2:]
                out[f] = (d, True)
                if d == "C":
                    out[self.frames[f][2]] = ("C", False)
        return out

    def far(self, d, f):
        """Where colour door d hung in f opens: its colour's far side at f's time, or None."""
        return self.far_sides.get((COLOUR[d], self.frames[f][0][-1]))

    def links(self, s, t):
        key = (t >> 5) | ((s["hand"] is None) << 40)
        if len(self.cache) > 300000:
            self.cache.clear()
        g = self.cache.get(key)
        if g is not None:
            return g
        g = {}

        def add(lst):
            for a, b, both in lst:
                g.setdefault(a, set()).add(b)
                if both:
                    g.setdefault(b, set()).add(a)

        add(self.walks)
        add(FELLED if s["felled"] else STANDING)
        if s["cave"]:
            add(CAVE)
        if s["hand"] is None:
            add(self.squeeze)
        if self.interlock and s["C"] != "f:RIGS":
            add([("wingS", "rigS", True), ("wingT", "rigT", True)])     # the room's door, open while the rig is empty
        if s["bolt"] and not self.v.get("no_goods"):
            add([("hallT", "wingT", True)])          # the goods door, its bolt drawn: wide enough for a carried door
        if self.up(s, "LINE4", "T"):
            add([("haltT", "stop4T", True)])
        if self.up(s, "LINE4", "N"):
            add([("haltN", "denN", True)])
        if self.up(s, "N4", "T"):
            add([("haltT", "shelterT", True)])
        if self.up(s, "N4", "N") and "SH_N" in self.frames:
            pass                          # NOW nothing is behind N4 (the shelter NOW is reached through its frame only)
        for f, (d, real) in self.fills(s).items():
            if not real or not self.reached(s, f):
                continue
            here = self.frames[f][0]
            if d == "C":
                tw = self.frames[f][2]
                if self.reached(s, tw):
                    add([(here, self.frames[tw][0], True)])
            else:
                there = self.far(d, f)
                if there:
                    add([(here, there, True)])
        self.cache[key] = g
        return g

    def takes(self, s, d, f, fills, gone=None):
        """Does frame f take door d (carried), the door `gone` being swapped out of it?"""
        _, kind, twin, _ = self.frames[f]
        if d == "C":
            if kind not in ("machine", "clock", "plain") or twin is None:
                return False
            have = fills.get(twin)
            return have is None or have[0] == gone
        if d == "R13" and self.v.get("R13_nailed"):
            return False
        if (self.mended and not self.v.get("plug") and COLOUR[d] in ("R", "B")
                and self.frames[f][0][-1] != "S"):
            return False                  # B: RED and BLUE of the 15th refused by a frame at any other time
        return kind in ("colour", "plain")

    def moves(self, t):
        """[(what, next state)]; what is a tuple, said() makes it a sentence."""
        s = unpack(t)
        r = s["region"]
        if r == GOAL:
            return []                     # the end: the level is over
        out = []
        hand = s["hand"]

        def to(what, **ch):
            n = dict(s)
            n.update(ch)
            out.append((what, pack(n)))

        for b in sorted(self.links(s, t).get(r, ())):
            to(("walk", b), region=b)
        for d, place in LEANS.items():
            if s[d] == "l" and place == r and hand is None:
                to(("take", d), **{d: "h"})
        fills = self.fills(s)
        for f in self.at.get(r, ()):
            if not self.reached(s, f):
                continue
            kind = self.frames[f][1]
            have = fills.get(f)
            if have:
                d = have[0]
                if kind == "farend" or (d == "R13" and self.v.get("R13_nailed")):
                    continue              # the machine holds it: it comes down only on the 15th
                if hand is None:
                    to(("down", d, f), **{d: "h"})
                elif self.takes(s, hand, f, fills, gone=d):
                    to(("swap", hand, d, f), **{d: "h", hand: "f:" + f})
            elif hand and self.takes(s, hand, f, fills):
                to(("hang", hand, f), **{hand: "f:" + f})
        if self.v.get("far_take"):        # not the code's rule (reach.zs): only in this variant
            for d in DOORS:
                p = s[d]
                if p and p[0] == "f" and d != "C" and self.far(d, p[2:]) == r and self.reached(s, p[2:]):
                    f = p[2:]
                    if hand is None:
                        to(("fardown", d, f), **{d: "h"})
                    elif self.takes(s, hand, f, fills, gone=d):
                        to(("farswap", hand, d, f), **{d: "h", hand: "f:" + f})
        for st, place in self.stands.items():
            if place != r:
                continue
            on = next((d for d in DOORS if s[d] == "s:" + st), None)
            if hand and not on:
                to(("lean", hand, st), **{hand: "s:" + st})
            elif hand and on:
                to(("standswap", hand, on, st), **{on: "h", hand: "s:" + st})
            elif on:
                to(("off", on, st), **{on: "h"})
        for clock, place, ci, gi in (("transit", "transitT", "tc", "tgo"), ("halt", "haltT", "hc", "hgo")):
            if r != place:
                continue
            if not (clock == "halt" and self.v.get("no_winder")) and not (clock == "transit" and self.mended):
                # (the mended design: no winder at the transit house since 2026-12-08, Vadim's play note; the switch
                # alone there. The design as given keeps it, as history)
                to(("wind", clock, wound(clock, s[ci])), **{ci: wound(clock, s[ci])})
            if not (clock == "transit" and self.v.get("no_switch")):
                to(("switch", clock, s[ci], s[gi]), **{gi: not s[gi]})
        if r == "transitT" and not s["cave"]:
            to(("cave",), cave=True)
        if r == "hallT" and self.mended and not s["bolt"] and not self.v.get("no_goods"):
            to(("bolt",), bolt=True)      # the goods door's bolt, drawn from the hall, for good
        if r == "hillT" and not s["felled"] and not self.v.get("no_lever"):
            to(("fell",), felled=True)
        return out


def said(what):
    k = what[0]
    if k == "walk":
        return f"walk to {NAME[what[1]]}"
    if k == "take":
        return f"take {DNAME[what[1]]} where it leans"
    if k == "down":
        return f"take {DNAME[what[1]]} down from {FNAME[what[2]]}"
    if k == "fardown":
        return f"take {DNAME[what[1]]} down from its far side ({FNAME[what[2]]})"
    if k in ("swap", "farswap"):
        return (f"swap {DNAME[what[1]]} for {DNAME[what[2]]} in {FNAME[what[3]]}"
                + (" from its far side" if k == "farswap" else ""))
    if k == "hang":
        return f"hang {DNAME[what[1]]} in {FNAME[what[2]]}"
    if k == "lean":
        return f"lean {DNAME[what[1]]} on {SNAME[what[2]]}"
    if k == "standswap":
        return f"leave {DNAME[what[1]]} on {SNAME[what[3]]} and take {DNAME[what[2]]}"
    if k == "off":
        return f"take {DNAME[what[1]]} off {SNAME[what[2]]}"
    if k == "wind":
        return f"put the {what[1]} clock on to {hm(ROW[what[1]][what[2]])}"
    if k == "switch":
        return f"{'stop' if what[3] else 'start'} the {what[1]} clock (at {hm(ROW[what[1]][what[2]])})"
    if k == "cave":
        return "pull the cave's lever"
    if k == "fell":
        return "pull the bridge's lever: both decks go"
    if k == "bolt":
        return "draw the goods door's bolt"
    return str(what)


def kind_of(what):
    """A move without its place in the search: for grouping the moves that lose."""
    return said(what)


# --- the search -------------------------------------------------------------------------------------------------------
CAP = 12_000_000          # states: past this a search stops and says it is too large (the 3 GB container's bound)

class Search:
    """Every state from the start, breadth first: states[i] (packed), parent[i], the moves as index lists (CSR).
    good[i]: the goal can still be reached from state i."""

    def __init__(self, level, goal=GOAL, backward=True, stop_at_goal=False, cap=CAP):
        t0 = time.time()
        self.level = level
        start = level.start()
        index = {start: 0}
        states, parent = array("Q", [start]), array("i", [-1])
        succ, offs = array("I"), array("Q", [0])
        self.first_goal = None
        i = 0
        while i < len(states):
            t = states[i]
            if len(states) > cap:
                break                     # too large: self.complete is False
            if t & 31 == RI[goal] and self.first_goal is None:
                self.first_goal = i
                if stop_at_goal:
                    break
            for _, n in level.moves(t):
                j = index.get(n)
                if j is None:
                    j = len(states)
                    index[n] = j
                    states.append(n)
                    parent.append(i)
                succ.append(j)
            offs.append(len(succ))
            i += 1
        del index
        level.cache.clear()
        self.states, self.parent, self.succ, self.offs = states, parent, succ, offs
        self.n = len(states)
        self.complete = i == self.n
        self.goals = [k for k in range(self.n) if states[k] & 31 == RI[goal]]
        self.good = None
        if backward and self.complete:
            self.backward()
        self.secs = time.time() - t0

    def backward(self):
        n, succ, offs = self.n, self.succ, self.offs
        indeg = array("I", bytes(4 * (n + 1)))
        for j in succ:
            indeg[j] += 1
        roffs = array("Q", bytes(8 * (n + 1)))
        acc = 0
        for k in range(n):
            roffs[k] = acc
            acc += indeg[k]
        roffs[n] = acc
        del indeg
        fill = array("Q", roffs)
        pred = array("I", bytes(4 * len(succ)))
        for i in range(n):
            for e in range(offs[i], offs[i + 1]):
                j = succ[e]
                pred[fill[j]] = i
                fill[j] += 1
        del fill
        good = bytearray(n)
        q = deque(self.goals)
        for g in self.goals:
            good[g] = 1
        while q:
            j = q.popleft()
            for e in range(roffs[j], roffs[j + 1]):
                p = pred[e]
                if not good[p]:
                    good[p] = 1
                    q.append(p)
        self.good = good

    def way(self, i):
        """The moves from the start to state i, as what-tuples (the shortest: breadth first)."""
        chain = []
        while i > 0:
            chain.append(i)
            i = self.parent[i]
        out, prev = [], 0
        for c in reversed(chain):
            t = self.states[c]
            out.append(next(w for w, n in self.level.moves(self.states[prev]) if n == t))
            prev = c
        return out

    def depth(self, i):
        d = 0
        while i > 0:
            i = self.parent[i]
            d += 1
        return d

    def lost(self):
        return [k for k in range(self.n) if not self.good[k]]

    def losing(self):
        """{kind of move: [count, the first state (nearest the start) it is made from]} for moves from a state that can
        still end into one that cannot."""
        out = {}
        good, succ, offs, states = self.good, self.succ, self.offs, self.states
        for i in range(self.n):
            if not good[i]:
                continue
            if all(good[succ[e]] for e in range(offs[i], offs[i + 1])):
                continue
            moves = self.level.moves(states[i])
            for e, (w, n) in zip(range(offs[i], offs[i + 1]), moves):
                if not good[succ[e]]:
                    k = kind_of(w)
                    if k not in out:
                        out[k] = [0, i, w]
                    out[k][0] += 1
        return out


def describe(t, level=None):
    s = unpack(t)
    where = []
    for d in DOORS:
        p = s[d]
        if p is None:
            continue
        w = {"h": "in hand", "l": "leaning"}.get(p) or (("in " + FNAME[p[2:]]) if p[0] == "f" else "on " + SNAME[p[2:]])
        where.append(f"{d} {w}")
    return (f"at {NAME[s['region']]}; " + ", ".join(where) + f"; the transit clock {hm(ROW['transit'][s['tc']])} "
            f"{'going' if s['tgo'] else 'stopped'}, the halt's {hm(ROW['halt'][s['hc']])} "
            f"{'going' if s['hgo'] else 'stopped'}; the bridge {'felled' if s['felled'] else 'standing'}")


def verdict(claim, ok, text):
    print(f"[{'PASS' if ok else 'FAIL'}] {claim}: {text}")


def show(moves, indent="      ", first=1):
    for k, w in enumerate(moves, first):
        st = said(w) if isinstance(w, tuple) else w
        print(f"{indent}{k:3}. {st[0].upper() + st[1:]}.")


def show_short(moves, indent="      "):
    """A way with its walks folded: 'walk to A; walk to B' is said once, as 'walk to B (over A)'."""
    out, walks = [], []
    for w in moves:
        if w[0] == "walk":
            walks.append(NAME[w[1]])
            continue
        if walks:
            out.append("walk to " + walks[-1] + (f" (by {', '.join(walks[:-1])})" if len(walks) > 1 else ""))
            walks = []
        out.append(said(w))
    if walks:
        out.append("walk to " + walks[-1] + (f" (by {', '.join(walks[:-1])})" if len(walks) > 1 else ""))
    show(out, indent)


def place_region(level, s, d):
    p = s[d]
    if p == "h":
        return s["region"]
    if p[0] == "f":
        return level.frames[p[2:]][0]
    if p[0] == "s":
        return level.stands[p[2:]]
    return LEANS[d]


def phase(s):
    r = s["region"]
    if r in DEPOT:
        return "the depot"
    if r in ("hallA", "hallS", "wingS", "rigS"):
        return "before the rig (AFTER, the 15th)"
    if r in ("hallT", "wingT", "rigT"):
        return "the 13th's Institute"
    if not s["felled"]:
        return "the transit house and the hill, the bridge standing"
    return "the hill after the felling"


PHASES = ("before the rig (AFTER, the 15th)", "the 13th's Institute", "the transit house and the hill, the bridge "
          "standing", "the hill after the felling", "the depot")


def mb():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024


# --- the report -------------------------------------------------------------------------------------------------------
def claim_ends(S, label):
    """Claim 2 on a search: (ok, text), and the nearest end without the clocked door on the stand."""
    bad = [g for g in S.goals if unpack(S.states[g])["C"] != "s:stand"]
    return bad, f"{len(S.goals) - len(bad)} of {len(S.goals)} end states"


def report_lost(S, examples=True, limit=12):
    lo = S.losing()
    rows = sorted(lo.items(), key=lambda kv: (S.depth(kv[1][1]), kv[0]))
    print(f"      {len(rows)} moves lose (from a state that can still end into one that cannot); each with its count and "
          f"how near the start the first is:")
    for k, (n, i, w) in rows[:limit]:
        print(f"      - {k}: {n} times; the first after {S.depth(i)} moves")
    if len(rows) > limit:
        print(f"      ... and {len(rows) - limit} more")
    if examples:
        shown = set()
        for k, (n, i, w) in rows:
            head = w[0] + ("" if w[0] in ("fell", "cave", "bolt") else " " + str(w[1]))
            if head in shown or len(shown) >= 4:
                continue
            shown.add(head)
            way = S.way(i) + [w]
            print(f"      the shortest way to a loss by \"{k}\" ({len(way)} moves, walks folded):")
            show_short(way, "        ")
            j = next(S.succ[e] for e, (ww, nn) in zip(range(S.offs[i], S.offs[i + 1]), S.level.moves(S.states[i]))
                     if ww == w)
            print(f"        then: {describe(S.states[j])}")
    return rows


def options_line(S, label):
    """Claims 2, 3, 5c and 5e on a variant, in a few lines."""
    bad, text = claim_ends(S, "")
    lv = S.level
    out = {d: 0 for d in INSTITUTE}
    yel = 0
    for k in range(S.n):
        s = unpack(S.states[k])
        for d, home in INSTITUTE.items():
            if s[d] and place_region(lv, s, d) not in home:
                out[d] += 1
        y = s["Y"]
        yel += bool(y and y[0] == "f" and y != "f:F_T" and lv.frames[y[2:]][0][-1] == "T")
    lost = S.lost()
    print(f"   {label}: {S.n} states; claim 2 {'PASS' if not bad else 'FAIL'} ({text}); claim 3 "
          f"{'PASS' if not lost else 'FAIL'} ({len(lost)} lost); outside the Institute: "
          + ", ".join(f"{d} {n}" for d, n in out.items()) + f"; YELLOW hung THEN not in F: {yel}")
    if bad:
        w = S.way(bad[0])
        print(f"      the nearest end without the clocked door on the stand ({unpack(S.states[bad[0]])['C']}), "
              f"{len(w)} moves (walks folded):")
        show_short(w, "        ")
    if lost:
        report_lost(S, examples=True, limit=8)


NECESSARY_GIVEN = (("without RED of the 15th", "no_R15"), ("without the door rest of the 13th", "no_restT"),
                   ("without the switch at the transit house", "no_switch"), ("without the bridge's lever", "no_lever"),
                   ("without the winder at the works halt", "no_winder"), ("without YELLOW", "no_Y"),
                   ("without the yard's stand", "no_stand"))
NECESSARY_MENDED = NECESSARY_GIVEN[:2] + (("without the goods door (its bolt)", "no_goods"),) + NECESSARY_GIVEN[2:]
FAR_TAKE_CAP = 4_000_000


def report(base, title, necessary, far_take=True):
    """Claims 1 to 8 on the level with the variants `base`."""
    print(f"\n==== {title} ====")
    lv = Level(**base)
    S = Search(lv)
    states, good = S.states, S.good
    print(f"   {S.n} states, {len(S.succ)} moves, {S.secs:.0f} s, {mb()} MB so far")

    # 1
    if S.first_goal is not None:
        w = S.way(S.first_goal)
        acts = [x for x in w if x[0] != "walk"]
        verdict("1. a way to the end", True, f"{len(w)} moves, {len(acts)} of them not a walk")
        show_short(w)
    else:
        verdict("1. a way to the end", False, "NO WAY")

    # 2
    bad, text = claim_ends(S, "")
    verdict("2. at every end the clocked door is on the yard's stand", not bad, text)
    if bad:
        groups = {}
        for g in bad:
            groups.setdefault(unpack(states[g])["C"], []).append(g)
        for c, gs in sorted(groups.items(), key=lambda kv: kv[1][0]):
            w = S.way(gs[0])
            print(f"      the clocked door {c}: {len(gs)} end states; the nearest, {len(w)} moves (walks folded):")
            show_short(w, "        ")

    # 3
    lost = S.lost()
    verdict("3. nobody shut in, nothing needed lost", not lost, f"{len(lost)} lost states of {S.n}")
    if lost:
        report_lost(S)

    # one pass over the states, for 5, 7 and 8
    by = dict.fromkeys(PHASES, 0)
    standing_end = early_depot = 0
    out_of = {d: [0, None, 0] for d in INSTITUTE}           # [states, the first, lost]
    out_hung = {d: {} for d in INSTITUTE}
    reach = {d: {} for d in INSTITUTE}                      # the regions a door of the Institute is in: the first state
    north_lever = []
    yellow = {}                                             # frame: [states, the first]
    entrance = {"shelterT": "haltT", "caveT": "ravWT", "caveN": "ravWN"}
    secret = {r: [0, None, 0, {}] for r in entrance}         # [states, the first, lost, {the same at its door: good}]
    for k in range(S.n):
        s = unpack(states[k])
        by[phase(s)] += 1
        r = s["region"]
        if r == GOAL and not s["felled"]:
            standing_end += 1
        if r in DEPOT and not s["felled"]:
            early_depot += 1
        for d, home in INSTITUTE.items():
            if not s[d]:
                continue
            at = place_region(lv, s, d)
            if at not in reach[d]:
                reach[d][at] = k
            if at not in home:
                o = out_of[d]
                o[0] += 1
                o[2] += not good[k]
                if o[1] is None:
                    o[1] = k
                if s[d][0] == "f":
                    out_hung[d][s[d][2:]] = out_hung[d].get(s[d][2:], 0) + 1
        if r == "hillT" and not s["felled"] and place_region(lv, s, "C") in NORTH:
            north_lever.append(k)
        y = s["Y"]
        if y and y[0] == "f" and y != "f:F_T" and lv.frames[y[2:]][0][-1] == "T":
            yellow.setdefault(y[2:], [0, k])[0] += 1
        if r in secret:
            z = secret[r]
            z[0] += 1
            z[2] += not good[k]
            if z[1] is None:
                z[1] = k
            s["region"] = entrance[r]
            z[3][pack(s)] = good[k]

    # 4
    print("-- 4. each necessary thing: a variant without it (no way is a pass)")
    for label, kw in necessary:
        V = Search(Level(**dict(base, **{kw: True})), backward=False, stop_at_goal=True)
        if V.first_goal is None:
            verdict(f"4. {label}", True, f"no way; {V.n} states")
        else:
            w = V.way(V.first_goal)
            verdict(f"4. {label}", False, f"a way in {len(w)} moves (walks folded):")
            show_short(w, "        ")
            print(f"        at its end: {describe(V.states[V.first_goal])}")
        del V

    # 5
    print("-- 5. no way round")
    verdict("5a. the end with the bridge standing", standing_end == 0, f"{standing_end} end states")
    verdict("5b. the depot before the felling (NOW along the ravine, a line, the bus gate)", early_depot == 0,
            f"{early_depot} states")
    for d, (n_out, first, n_lost) in out_of.items():
        if not reach[d]:
            continue                      # not in this level
        home = ", ".join(NAME[x] for x in sorted(INSTITUTE[d]))
        verdict(f"5c. {DNAME[d]} only in {home}", not n_out, f"{n_out} states outside, {n_lost} of them lost")
        if n_out:
            w = S.way(first)
            print(f"        the nearest, {len(w)} moves (walks folded): {describe(states[first])}")
            show_short(w, "        ")
            far = [x for x in reach[d] if x not in INSTITUTE[d]]
            print("        it is carried, leaned or hung in: " + ", ".join(
                f"{NAME[x]} (first after {S.depth(reach[d][x])} moves)" for x in sorted(far, key=REGIONS.index)))
            hung = out_hung[d]
            print("        hung outside in: " + (", ".join(f"{FNAME[f]} ({n} states; opens onto "
                                                            f"{NAME.get(lv.far(d, f), 'nothing')})"
                                                            for f, n in sorted(hung.items())) or "nothing"))
    pulls = []
    for k in north_lever:
        for e, (w, n) in zip(range(S.offs[k], S.offs[k + 1]), lv.moves(states[k])):
            if w[0] == "fell":
                pulls.append((k, S.succ[e]))
    verdict("5d. the lever never pulled with the clocked door north (Institute, transit house, knoll)", not pulls,
            f"{len(pulls)} such pulls, {sum(1 for _, j in pulls if not good[j])} of them into a lost state")
    if pulls:
        k, j = pulls[0]
        w = S.way(k) + [("fell",)]
        print(f"        the nearest ({len(w)} moves; after it {'LOST' if not good[j] else 'not lost'}): "
              f"{describe(states[j])}")
        show_short(w, "        ")
    verdict("5e. YELLOW never hung THEN but in F", not yellow,
            ", ".join(f"in {FNAME[f]}: {n} states" for f, (n, _) in yellow.items()) or "0 states")
    for f, (_, first) in yellow.items():
        w = S.way(first)
        print(f"        the nearest in {FNAME[f]}, {len(w)} moves (walks folded):")
        show_short(w, "        ")

    # 7
    print("-- 7. the secrets")
    for r, (n_in, first, n_lost, idx) in secret.items():
        diff = sum(1 for k in range(S.n) if states[k] in idx and idx[states[k]] != good[k])
        verdict(f"7. {NAME[r]} reachable and costs nothing", bool(n_in) and diff == 0,
                f"{n_in} states there, the first after {S.depth(first) if n_in else '-'} moves; "
                f"{n_lost} of them lost; {diff} differ from the same state at its door")
    names = set(secret)
    del secret
    C = Search(Level(**dict(base, cave_lever=True)), goal="caveT", backward=False, stop_at_goal=True)
    verdict("7. the cave THEN with its lever (variant cave_lever)", C.first_goal is not None,
            f"first after {C.depth(C.first_goal) if C.first_goal is not None else '-'} moves")
    del C
    w = S.way(S.first_goal) if S.first_goal is not None else []
    passes = [said(x) for x in w if x[0] == "walk" and x[1] in names]
    verdict("7. optional (the shortest way visits none)", not passes, ", ".join(passes) or "none visited")

    # 8
    print("-- 8. the state space")
    for p in PHASES:
        print(f"      {p:52} {by[p]:10}")
    print(f"      {'all':52} {S.n:10}  ({len(lost)} lost); {len(S.succ)} moves; the search {S.secs:.0f} s")
    del S, states, good
    lv.cache.clear()

    # 6 (last: one search in memory at a time)
    if not far_take:
        return
    print("-- 6. a hung colour door from its far side: the code refuses (reach.zs 3-8, 47-58); modelled so. "
          "If it could (variant far_take):")
    F = Search(Level(**dict(base, far_take=True)), cap=FAR_TAKE_CAP)
    badf, text = claim_ends(F, "")
    print(f"   far_take: {F.n} states" + ("" if F.complete else
                                         f" (TOO LARGE: stopped at {FAR_TAKE_CAP}; what follows is of the part searched)"))
    verdict("6. (far_take) claim 2", not badf, text)
    if badf:
        w = F.way(badf[0])
        print(f"        the nearest end without the clocked door on the stand ({unpack(F.states[badf[0]])['C']}), "
              f"{len(w)} moves (walks folded):")
        show_short(w, "        ")
    if F.complete:
        verdict("6. (far_take) claim 3", not F.lost(), f"{len(F.lost())} lost of {F.n}")
    yard_y = [k for k in range(F.n) if region_of(F.states[k]) == "yardT" and unpack(F.states[k])["hand"] == "Y"]
    print(f"        YELLOW in his hands in the yard: {len(yard_y)} states"
          + (f", {sum(1 for k in yard_y if not F.good[k])} lost" if F.complete else ""))
    if yard_y:
        w = F.way(yard_y[0])
        print(f"        the nearest ({len(w)} moves, walks folded): {describe(F.states[yard_y[0]])}")
        show_short(w, "        ")
    del F, yard_y


# >>> MAP28's last part (task map28-lines): from here to last_part_report's end ------------------------------------------
# --- the last part, "The last bus" by the clock, third version: line 2 to the theatre (2026-12-10; tools/
# map_return_square.py, tools/map_return_theatre.py) ------------------------------------------------------------------
# A small graph of its own, joined to the main one at the lane: the wicket is one way (a squeeze and a drop of 48) and
# no door passes it, the bus gate is down, and no far side of this part lies before the wicket. So whatever state the
# main graph reaches the lane in (the clocked door on the yard's stand in every one: claim 2), the last part starts
# the same: in the lane with empty hands, at 23.45, VIOLET hanging in door 4 of the bus (frame 127, THEN alone), GREEN
# hanging in the theatre's property store (frame 132, THEN alone), the store's door bolted on the store's side, the
# shelter's brass door locked for the night from both sides.
# (History: the first version, built and merged 2026-12-09, task `map28-square`: VIOLET alone, the brass door bolted
# on the stair's side, no clock: L1 6 moves, L2 0 lost of 9. The second version, task `map28-lastbus`, merged
# 2026-12-10: doors 4 and 5 on the stop's clock, GREEN leaning at the station: L1 9 moves (1 wind), L2 0 lost of 31, L3
# no way without the winder, the half hour N4 and LINE 5 share, GREEN, LINE 5, door 4 taking GREEN. Vadim, 2026-12-10:
# "exit is still too simple. Could we make it bigger and add puzzles?" Replaced here.)
#
# The square is the level's third clock. Three lines of bus 10 hang on the stop's clock (night.zs NightLine, THEN
# alone): door 4, LINE N4, 23.30 - 4.30, a frame (127) behind a blind that is up while N4 runs: any door hangs in it,
# and it is walked through, hung, taken or swapped only while the blind is up; door 5, LINE 5 (the station), 4.00 -
# 23.10, and door 2, LINE 2 (the theatre), 6.00 - 22.30, each a fixed doorway behind a blind (no frame). The master
# clock and its winder are in the line office, inside the brass door; the winder puts the hands on to the next hour at
# which a line changes, round the clock (night.zs NextChange): from 23.45, 4.00 (LINE 5 opens), 4.30 (N4 shuts), 6.00
# (LINE 2 opens), 22.30 (LINE 2 shuts), 23.10 (LINE 5 shuts), 23.30 (N4 opens), 4.00 again.
# Regions: "square" (the lane, the bus's ends, the square, the shelter: one walk); "inside" (the night room, the stair
# and the line office: VIOLET's far side (225) in the room's west end, GREEN's (223) in the office, the brass frame in
# the room's east end, the winder in the office: one walk; the brass door is locked from both sides, so the inside is
# left only through a far side, onto the frame its door hangs in); "station" (MAP05's station THEN: one walk, frame 131
# in its vestibule beside line 5's mouth); "store" (the theatre's property store: frame 132, its door to the foyer
# bolted on the store's side: USE from inside opens it for good); "theatre" (the foyer and the cloakroom: line 2's far
# end; no frame).
# Rules (src/zscript/ajar.zs): one door carried; a door is put down only into a frame (UseFrame); a hung door is taken
# down or swapped only from its frame's side (from the square for door 4, and only while its blind is up; a far side
# takes nothing); going through a hung door with a door in hand brings that door along. The brass frame (128) takes
# VIOLET alone (way_home(only=True)); VIOLET in it ends the level. Frames 131 and 132 are plain, THEN alone: any door.
LAST_NAME = {"square": "the square, the lane and the bus THEN", "inside": "the night room, the stair and the line office THEN",
             "station": "the station THEN", "store": "the theatre's property store THEN", "theatre": "the theatre's foyer THEN"}
LAST_HOURS = {"N4": (mins("23.30"), mins("4.30")), "L5": (mins("4.00"), mins("23.10")), "L2": (mins("6.00"), mins("22.30"))}
LAST_START = mins("23.45")
LAST_LABEL = {"N4": "LINE N4", "L5": "LINE 5", "L2": "LINE 2"}
LAST_FRAMES = {"door4": "square", "f131": "station", "f132": "store"}     # where each frame is walked into from
LAST_FRAME_NAME = {"door4": "door 4 of the bus", "f131": "the station's frame (131)", "f132": "the store's frame (132)"}


class LastPart:
    """The last part's states: (region, the clock's hour, VIOLET's place, GREEN's place, the store's door open). A
    door's place: "door4", "f131", "f132" (hung there), "hand", "home" (VIOLET in the brass frame: the end).
    Variants: `no_winder` (the hands never move), `no_f131` (no frame at the station), `no_line2` / `no_line5` (that
    line never runs), `no_store_door` (the store's door never opens), `no_green` (no GREEN)."""

    def __init__(self, no_winder=False, no_f131=False, no_line2=False, no_line5=False, no_store_door=False,
                 no_green=False):
        self.no_winder, self.no_f131, self.no_store_door = no_winder, no_f131, no_store_door
        self.never = {n for n, off in (("L2", no_line2), ("L5", no_line5)) if off}
        self.hours = dict(LAST_HOURS)
        self.changes = sorted({v for f, l in self.hours.values() for v in (f, l)})
        self.start = ("square", LAST_START, "door4", None if no_green else "f132", False)

    def runs(self, line, v):
        return line not in self.never and in_service(v, *self.hours[line])

    def wind(self, v):
        """night.zs NextChange: the next hour after v at which a line changes, round the clock."""
        return next((c for c in self.changes if c > v), self.changes[0])

    def passable(self, frame, v):
        """A door hung in `frame` can be walked through (either way), taken, hung or swapped at this hour."""
        return frame != "door4" or self.runs("N4", v)

    def moves(self, st):
        r, v, vi, gr, op = st
        doors = {"VIOLET": vi, "GREEN": gr}
        hand = next((d for d, p in doors.items() if p == "hand"), None)
        carry = f" with {hand} in hand" if hand else ", empty-handed"
        out = []

        def put(**k):
            nd = dict(doors, **k)
            return nd["VIOLET"], nd["GREEN"]

        # the frames walked into from this region: through, take, swap, hang
        for f, at in LAST_FRAMES.items():
            if at != r or not self.passable(f, v) or (f == "f131" and self.no_f131):
                continue
            hung = next((d for d, p in doors.items() if p == f), None)
            if hung:
                to = "the night room's west end" if hung == "VIOLET" else "the line office"
                out.append((("through", f"through {hung} in {LAST_FRAME_NAME[f]}{carry}, into {to}"),
                            ("inside", v, vi, gr, op)))
                if not hand:
                    out.append((("take", f"take {hung} down from {LAST_FRAME_NAME[f]}"), (r, v, *put(**{hung: "hand"}), op)))
                else:
                    out.append((("swap", f"swap {hand} into {LAST_FRAME_NAME[f]} for {hung}"),
                                (r, v, *put(**{hand: f, hung: "hand"}), op)))
            elif hand:
                out.append((("hang", f"hang {hand} in {LAST_FRAME_NAME[f]}"), (r, v, *put(**{hand: f}), op)))
        if r == "square":
            if self.runs("L5", v):
                out.append((("line5", f"through door 5, LINE 5, to the station{carry}"), ("station", v, vi, gr, op)))
            if self.runs("L2", v):
                out.append((("line2", f"through door 2, LINE 2, to the theatre{carry}"), ("theatre", v, vi, gr, op)))
        elif r == "inside":
            for d, p in doors.items():          # out through a far side onto the frame its door hangs in
                if p in LAST_FRAMES and self.passable(p, v) and not (p == "f131" and self.no_f131):
                    out.append((("through", f"out through {d}'s far side onto {LAST_FRAME_NAME[p]}{carry}"),
                                (LAST_FRAMES[p], v, vi, gr, op)))
            if not self.no_winder:
                nv = self.wind(v)
                opened = [n for n in LAST_HOURS if self.runs(n, nv) and not self.runs(n, v)]
                shut = [n for n in LAST_HOURS if not self.runs(n, nv) and self.runs(n, v)]
                said_ = ", ".join([f"{LAST_LABEL[n]} opens" for n in opened] + [f"{LAST_LABEL[n]} shuts" for n in shut]) or "nothing changes"
                out.append((("wind", f"the winder in the line office: the clock on to {hm(nv)} ({said_})"), (r, nv, vi, gr, op)))
            if hand == "VIOLET":
                out.append((("hang", "hang VIOLET in the brass frame: the way out"), (r, v, "home", gr, op)))
        elif r == "station":
            if self.runs("L5", v):
                out.append((("line5", f"back through LINE 5 to the bus's door 5{carry}"), ("square", v, vi, gr, op)))
        elif r == "store":
            if not op and not self.no_store_door:
                out.append((("bolt", "draw the store's bolt from inside: its door open for good"), (r, v, vi, gr, True)))
            if op:
                out.append((("walk", f"out of the store into the foyer{carry}"), ("theatre", v, vi, gr, op)))
        else:
            if op:
                out.append((("walk", f"from the foyer into the store{carry}"), ("store", v, vi, gr, op)))
            if self.runs("L2", v):
                out.append((("line2", f"back through LINE 2 to the bus's door 2{carry}"), ("square", v, vi, gr, op)))
        return out

    @staticmethod
    def goal(st):
        return st[2] == "home"

    def search(self):
        seen, order = {self.start: None}, deque([self.start])
        succ = {}
        while order:
            st = order.popleft()
            succ[st] = []
            if self.goal(st):
                continue                                 # (the level ends there)
            for w, nx in self.moves(st):
                succ[st].append(nx)
                if nx not in seen:
                    seen[nx] = (st, w)
                    order.append(nx)
        good = {st for st in seen if self.goal(st)}
        grew = True
        while grew:
            grew = False
            for st in seen:
                if st not in good and any(nx in good for nx in succ[st]):
                    good.add(st)
                    grew = True
        goals = [st for st in seen if self.goal(st)]
        first = min(goals, key=lambda st: self.depth(seen, st)) if goals else None     # (BFS order: the shortest)
        self.succ = succ
        return seen, good, first

    @staticmethod
    def depth(seen, st):
        n = 0
        while seen[st] is not None:
            st = seen[st][0]
            n += 1
        return n

    @staticmethod
    def way(seen, st):
        w = []
        while seen[st] is not None:
            st, mv = seen[st]
            w.append(mv)
        return w[::-1]


def last_state(st):
    r, v, vi, gr, op = st
    return (f"at {LAST_NAME[r]} at {hm(v)}, VIOLET {vi}, GREEN {gr}, the store's door {'open' if op else 'bolted'}")


def last_part_report():
    """The last part's claims: L1 a way from the lane to the end, L2 nothing lost (and the traps looked at by name),
    L3 the winder, the station's frame, LINE 2, LINE 5, the store's door and GREEN each necessary, L4 nothing in it
    moves the clocked door (every ending keeps claim 2's state)."""
    print("\n==== THE LAST PART, \"The last bus\" by the clock, third version: line 2 to the theatre (from the lane at "
          "23.45: VIOLET in door 4, GREEN in the property store's frame 132, its door bolted inside, the brass door "
          "locked) ====")
    print("    (history: the first version L1 6 moves, L2 0 lost of 9; the second L1 9 moves, L2 0 lost of 31)")
    lp = LastPart()
    seen, good, first = lp.search()
    if first is None:
        verdict("L1. a way from the lane to the end (VIOLET in the brass frame)", False, f"NO WAY ({len(seen)} states)")
    else:
        w = LastPart.way(seen, first)
        verdict("L1. a way from the lane to the end (VIOLET in the brass frame)", True,
                f"{len(w)} moves ({', '.join(f'{n} {k}' for k, n in sorted(Counter(x[0] for x in w).items()))})")
        show([x[1] for x in w])
    ends = {st for st in seen if LastPart.goal(st)}
    print(f"      {len(ends)} endings, VIOLET in the brass frame in each; GREEN at the end: "
          + ", ".join(sorted({str(st[3]) for st in ends})))
    lost = [st for st in seen if st not in good]
    verdict("L2. nobody shut in, nothing needed lost", not lost, f"{len(lost)} lost states of {len(seen)}")
    for st in lost[:6]:
        print(f"      lost: {last_state(st)}")
    traps = (
        ("GREEN taken down in the store while LINE 2 does not run",
         lambda st: st[0] in ("store", "theatre") and st[3] == "hand" and not lp.runs("L2", st[1])),
        ("the hour past 4.30 (N4 shut) with VIOLET still in door 4",
         lambda st: st[2] == "door4" and not lp.runs("N4", st[1])),
        ("at the station while LINE 5 does not run (a wind past 23.10)",
         lambda st: st[0] == "station" and not lp.runs("L5", st[1])),
        ("a door carried into the theatre (the foyer or the store, by line 2 or by the store's frame)",
         lambda st: st[0] in ("theatre", "store") and "hand" in (st[2], st[3]) and st != lp.start),
        ("in the theatre while LINE 2 does not run, the store's frame empty",
         lambda st: st[0] == "theatre" and not lp.runs("L2", st[1]) and "f132" not in (st[2], st[3])),
    )
    for label, test in traps:
        some = [st for st in seen if test(st)]
        bad = [st for st in some if st not in good]
        print(f"      trap looked at: {label}: {len(some)} states, {len(bad)} lost"
              + (f" (e.g. {last_state(some[0])})" if some else ""))
    hours = sorted({st[1] for st in seen})
    print(f"      the clock's hours met: {', '.join(hm(v) for v in hours)}; outside (not inside) at "
          + ", ".join(hm(v) for v in sorted({st[1] for st in seen if st[0] != 'inside'}))
          + "; GREEN carried in " + ", ".join(sorted({LAST_NAME[st[0]] for st in seen if st[3] == 'hand'})))
    ok3 = True
    for label, kw in (("with no winder (the hands stay at 23.45)", dict(no_winder=True)),
                      ("without the station's frame (131)", dict(no_f131=True)),
                      ("with LINE 2 never running", dict(no_line2=True)),
                      ("with LINE 5 never running", dict(no_line5=True)),
                      ("with the store's door never opening", dict(no_store_door=True)),
                      ("without GREEN", dict(no_green=True))):
        vs, vg, vf = LastPart(**kw).search()
        ok3 &= vf is None
        verdict(f"L3. {label}", vf is None, f"no way; {len(vs)} states" if vf is None else
                f"a way in {len(LastPart.way(vs, vf))} moves")
    # L4: the clocked door is not in this graph: the wicket is one way and no door passes it (the main graph's
    # SQUEEZE yardT -> laneT, one way, empty hands), and this part has no frame the clocked door hangs in (door 4, 131,
    # 132 and the brass frame are frames of THEN alone, which refuse it: then.zs ClockedRefuses); no far side of this
    # part lies before the wicket. So the state the main graph arrives in the lane with, the clocked door on the yard's
    # stand (claim 2), is the state at every end of the level
    oneway = all(not both for a, b, both in SQUEEZE if b == GOAL)
    verdict("L4. nothing in the last part changes where the clocked door is at the end", oneway,
            "the wicket one way, empty hands (the main graph's SQUEEZE into the lane); no frame here takes it; so "
            "claim 2 of the main graph holds at every end" if oneway else "the lane can be left back into the yard")
    return first is not None and not lost and ok3
# <<< MAP28's last part (task map28-lines) -----------------------------------------------------------------------------


def variants(title, rows):
    print(f"\n==== {title} ====")
    for label, kw in rows:
        S = Search(Level(**kw))
        options_line(S, label)
        del S


def main(args):
    sys.stdout.reconfigure(line_buffering=True)
    if args and args[0] == "way":
        lv = Level(**{a: True for a in args[1:]})
        S = Search(lv, backward=False, stop_at_goal=True)
        if S.first_goal is None:
            print(f"MAP28 {' '.join(args[1:])}: no way to the end ({S.n} states)")
            return 1
        w = S.way(S.first_goal)
        seen, good, first = LastPart().search()
        tail = [x[1] for x in LastPart.way(seen, first)]
        print(f"MAP28{' ' + ' '.join(args[1:]) if args[1:] else ''}: the shortest way, {len(w)} moves to the lane, "
              f"then {len(tail)} in the last part")
        show(w, "  ")
        show(tail, "  ", first=len(w) + 1)
        return 0
    parts = args or ["last", "mended", "plug", "mended-tries", "abc", "abc-tries", "given", "given-tries"]
    t0 = time.time()
    print("PUZZLE 28 \"Return to Depot\": the transit clock " + " -> ".join(hm(v) for v in ROW["transit"])
          + " (round); the halt's " + " -> ".join(hm(v) for v in ROW["halt"]) + "; NOW, going, 11.45")
    m = dict(mended=True)
    abc = dict(mended=True, no_interlock=True)
    if "last" in parts:
        last_part_report()
    if "mended" in parts:
        report(m, "THE MENDED DESIGN (A: the goods door, no colour door on the 13th; B: RED and BLUE refused off the "
               "15th; C: the low road down free, up empty-handed; E: the rig's room shut while the rig holds a door)",
               NECESSARY_MENDED)
    if "plug" in parts:
        report(dict(m, plug=True), "THE MENDED DESIGN, B as a plug (RED and BLUE hang anywhere, opening onto nothing)",
               NECESSARY_MENDED, far_take=False)
    if "mended-tries" in parts:
        variants("the mended design: tries and options", (
            ("a plain frame in the night shelter", dict(m, shelter_frame=True)),
            ("the low road free both ways (C undone)", dict(m, lowroad_free_up=True)),
            ("no door rest on the 15th", dict(m, no_restS=True)),
            ("no BLUE", dict(m, no_B15=True)),
            ("B as a plug, no door rest on the 15th", dict(m, plug=True, no_restS=True))))
    if "abc" in parts:
        report(abc, "HISTORY: THE MENDED DESIGN BEFORE E (A, B refused, C; the rig standing open)", NECESSARY_MENDED)
        report(dict(abc, plug=True), "HISTORY: A, B as a plug, C", NECESSARY_MENDED, far_take=False)
    if "abc-tries" in parts:
        variants("history: A, B, C without E: tries and options", (
            ("a plain frame in the night shelter", dict(abc, shelter_frame=True)),
            ("the low road free both ways (C undone)", dict(abc, lowroad_free_up=True)),
            ("no door rest on the 15th", dict(abc, no_restS=True)),
            ("the fitters' bay the clocked door's only", dict(abc, fitbay_clock=True)),
            ("no BLUE", dict(abc, no_B15=True)),
            ("no door rest on the 13th", dict(abc, no_restT=True)),
            ("no door rest on either day", dict(abc, no_restT=True, no_restS=True)),
            ("B as a plug, no BLUE", dict(abc, plug=True, no_B15=True)),
            ("two door rests on the 13th", dict(abc, two_rests=True)),
            ("two door rests on the 13th, B as a plug", dict(abc, two_rests=True, plug=True))))
    if "given" in parts:
        report({}, "THE DESIGN AS GIVEN (the outline of 2026-12-07)", NECESSARY_GIVEN)
    if "given-tries" in parts:
        variants("the design as given: tries and options", (
            ("a plain frame in the night shelter", dict(shelter_frame=True)),
            ("the low road one way, down only", dict(lowroad_down=True)),
            ("RED of the 13th nailed", dict(R13_nailed=True)),
            ("RED of the 13th nailed, the low road down only", dict(R13_nailed=True, lowroad_down=True))))
    print(f"-- run time {time.time() - t0:.0f} s, peak memory {mb()} MB")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
