"""MAP25 "Open Door Policy": the leak as a graph, and the check the build runs (PLAN.md, "MAP25 "Open Door Policy":
the first version, as decided", "Nothing can be lost; how it is proved"; tools/map_opendoor.py builds the level
from the numbers here, src/zscript/leak.zs is the engine's rule).

    python3 tools/puzzle25.py            the check, its figures
    python3 tools/puzzle25.py steps      ... and the seven steps, played in the model, line by line

The level NOW is cut into regions (REGIONS); a region is taken while a chain of open edges joins it to the source
(SRC). An edge is a fire door left open THEN (FIRE: its cause's tid, the two regions, its setting at the start), or
a colour door left hanging THEN: its old self NOW in a frame of a region (FRAMES) joins that region to the region of
its far side (FAR). D9 cannot be shut (the cables hold it open THEN), so H is always taken, as the source is. D1
cannot be left open (SHUT, 2026-11-29: its closer shuts it THEN a few seconds after it is opened; PLAN.md "MAP25: RED
is needed: D1 shuts itself"), so the hall is never joined to A through it: its setting is always 0.

The player walks NOW between places (PLACES, a region each, some regions cut in two by something that is there
only taken or only untaken: W3's stair, the strongroom's Doom door ...) by the links in walks_now(), and THEN
between the places THEN by walks_then() (a fire door THEN is gone through by opening it and shutting it again
behind: THEN is one piece). A hung door joins places: the clocked door its frame NOW and THEN; a colour door its
frame's place and its far side's place at the frame's time; an old door NOW (a colour door hung THEN) its frame's
place NOW and its far side's place NOW. A Doom key (KEYS) lies in its region and is there only while that region
is taken; picked up it is the player's for good. The source is one place on foot (SRC): Entryway's ledge behind its
start, where the throat comes in, is a lift (classic.py, Piece.lift, 2026-11-29), so the way back south from
Entryway's room to the throat is there (before, a drop of 48 into the room was one way).

What the check shows (check(), the build stops on the first thing that does not hold):
  * for every setting of the fire doors the way through sets (WAY_DOORS; every other one open, D1 shut) and every place
    RED and GREEN can be (leaning at home, or hung in any frame NOW or THEN), with the clocked door in the hall's
    frame 101 and BLUE leaning in its closet: every place NOW is reached on foot from the hall but those that only
    a door leads to (E1, entered through a door that hangs there) and the upper spine while W3 is taken (its stair
    a pit); every place THEN is reached; and each of the four doors can be fetched from where it is;
  * the seven steps, played (steps()): each key and door is where the step needs it, and the step is needed (what
    it gets is not to be had in the state before it);
  * no shorter way (no_shorter()): the upper spine has no way up NOW but W3's stair, which is there only while W3
    is not taken, and no frame; E1 has no fire door, and is never taken in any setting of the fire doors without
    a door left hanging in one of its frames; the brass frame is covered in every setting with DN open;
  * RED is needed (red_needed()): while RED and BLUE are at home, in every setting of the fire doors, wherever GREEN
    hangs or leans and wherever the clocked door hangs, E1 is not taken (so the red skull is not there), no way leads
    into the strongroom without the blue card (so RED stays at home) nor into the machine hall's closet without the
    red skull (so BLUE does): no red skull without the blue card. "Every setting" is proved by the leak's being
    monotone: an edge more open takes no region less, so a region not taken with every fire door open (D1 shut: it
    cannot be open) is taken in no setting; the settings of WAY_DOORS are walked besides.
The second version (PLAN.md, "MAP25, second version, part A", "part B" and "the two parts joined", 2026-11-30):
  * the trip to the theatre (theatre_check, step 5b; PLAN.md "MAP25: the field trials room and the crew's job"): the
    theatre a graph of its own beside THEN's hall, joined to it at THEN's porter's lodge by the turnstile (empty hands
    only) and the Institute's field trials room; the test portal A one way into the lighting booth, where YELLOW leans
    and the only frame is (145): YELLOW hung there is the booth's only way out; the machine hall's key lies there too,
    on the fitting crew's toolbox (State.hallkey, had for good once taken), so it is not brought out of the booth
    before YELLOW hangs in 145; home by portal B, one way, from the office room to the trials room;
  * the experiment (MACHINE, step E, machine_lines): the clocked door into the machine hall's frame, for good; the
    machine hall's doors THEN open only with the machine hall's key (State.gate);
  * the two joined (joined_lines): over the check's states before and after the experiment, with the key and without
    it, the level is still finished from each, the machine hall is not reached while its doors are locked; no
    experiment without the trip; RED still needed.
BLUE behind the machine (PLAN.md, "MAP25: BLUE behind the machine (2026-11-30)"): BLUE leans in the machine hall's
closet NOW (MH_CL, behind a Doom door with the red skull's lock in the hall's east wall), and the hall NOW is reached
only through the clocked door hung in the machine (its own door is bolted on its side): so BLUE is never had before
the experiment (blue_gate_lines), and the brass frame needs no ledger. The stores' closet keeps its Doom door and holds
Doom's supplies.
"""
import itertools
import sys

# --- the regions (leak.zs: a bit each, 1..30) ---------------------------------------------------------------------
HALL, A, B, C, D, E, F, G, H = range(1, 10)          # the hall; the spine's stretches A (by the hall) to H (by the source)
W1, E1, E2, W3, E3, W4, E4, ST, NS = range(10, 19)   # the wings, E1 the sealed specimen room; ST the stores, NS the north stair
U1, U2, U3, U4 = range(19, 23)                       # the upper spine
DUCT, NIGHT, SRC, LODGE = range(23, 27)              # the duct; the night room; the source (the throat, Entryway); the porter's lodge
STRETCHES = (A, B, C, D, E, F, G, H)
REGIONS = {HALL: "the hall", A: "A", B: "B", C: "C", D: "D", E: "E", F: "F", G: "G", H: "H",
           W1: "W1 the dispensary", E1: "E1 the specimen room", E2: "E2 the strongroom wing", W3: "W3 the stair wing",
           E3: "E3 the reading rooms", W4: "W4 the laboratories", E4: "E4 the canteen", ST: "the stores",
           NS: "the north stair", U1: "U1", U2: "U2", U3: "U3", U4: "U4", DUCT: "the duct", NIGHT: "the night room",
           SRC: "the source (the throat, Entryway)", LODGE: "the porter's lodge"}
SOURCES = {SRC}

# --- the fire doors: name -> (the cause's tid, region, region, start setting THEN: 0 shut, 1 open) --------------------
FIRE = {
    "D1": (61, HALL, A, 0), "D2": (62, A, B, 1), "D3": (63, B, C, 1), "D4": (64, C, D, 1), "D5": (65, D, E, 1),
    "D6": (66, E, F, 1), "D7": (67, F, G, 1), "D8": (68, G, H, 1), "D9": (69, H, SRC, 1),
    "FW1": (71, A, W1, 1), "FE2": (72, C, E2, 1), "FW3": (73, D, W3, 1), "FE3": (74, D, E3, 1), "FW4": (75, E, W4, 1),
    "FE4": (76, F, E4, 1), "FST": (77, G, ST, 1), "FNS": (78, G, NS, 1),
    "DU1": (81, W3, U1, 1), "DUa": (82, U1, U2, 1), "DUb": (83, U2, U3, 1), "DUc": (84, U3, U4, 1), "DU2": (85, NS, U4, 1),
    "HS": (86, E3, DUCT, 1), "HN": (87, DUCT, E4, 1),
    "DN": (88, SRC, NIGHT, 1),
}
HELD = {"D9"}                        # cannot be shut: THEN the machine's cables run through it
SHUT = {"D1"}                        # cannot be left open: THEN its closer shuts it a few seconds after it is opened
WAY_DOORS = ("FW3", "DU1", "DN")     # the fire doors the way through sets (the check's states)

# --- frames (NOW line id -> region; THEN's is + 20) and far sides (colour -> region NOW) ---------------------------------
THEN_ID = 20
FRAMES = {101: HALL, 102: HALL, 103: B, 104: D, 105: F, 106: H, 107: W1, 108: E2, 109: W3, 110: E3, 111: W4, 112: E4,
          113: ST, 114: NS, 115: E1, 116: E1, 118: LODGE}
BRASS = 117                          # the night room's brass frame: NOW only, BLUE's alone, covered while the room is taken
RED, BLUE, GREEN = 1, 2, 3           # (ajarmap's colours)
CLOCKED = 10
FAR = {RED: H, BLUE: NIGHT, GREEN: HALL}
# the machine hall (tools/map_opendoor_machine.py; PLAN.md, "MAP25, second version, part B" and "MAP25: BLUE behind the
# machine"): its frame MACHINE NOW,
# + 20 THEN, takes the clocked door only and is not one of the leak's frames (no region join); hung there the clocked
# door stays for good (the machine holds it) and joins the hall NOW (MH, of the source) to the hall THEN (T_MH). THEN
# the hall's doors onto the passage south of the yellow door are locked: the machine hall's key opens them, for good
# (State.hallkey: taken from the toolbox in the theatre's booth, theatre_trip; State.gate); NOW its door there is bolted on
# the hall's side (`bolt`: drawn, for good, by anyone in MH NOW). In the hall's east wall NOW a Doom door with the red
# skull's lock (the source's: always there) to its closet MH_CL, where BLUE leans
MACHINE = 150
NAMES = {RED: "RED", BLUE: "BLUE", GREEN: "GREEN", CLOCKED: "the clocked door"}

# --- places NOW (a region each) and what joins them ---------------------------------------------------------------------
PLACES = {"HALL": HALL, "LODGE": LODGE, "LODGE_CL": LODGE, "W1": W1, "E1": E1, "E2": E2, "E2_ST": E2, "W3": W3,
          "W3_HEAD": W3, "E3": E3, "W4": W4, "E4": E4, "ST": ST, "ST_CL": ST, "NS": NS, "NS_HEAD": NS,
          "U1": U1, "U2": U2, "U3": U3, "U4": U4, "DUCT": DUCT, "NIGHT": NIGHT, "SRC": SRC, "SRC_P2": SRC, "MH": SRC,
          "MH_CL": SRC,
          **{n: r for n, r in zip("ABCDEFGH", STRETCHES)}}
PLACE_OF = {HALL: "HALL", LODGE: "LODGE", W3: "W3", NS: "NS", E2: "E2", ST: "ST", SRC: "SRC"}     # a region's main place
for _n, _r in PLACES.items():
    PLACE_OF.setdefault(_r, _n)
FRAME_PLACE = {n: PLACE_OF[r] for n, r in FRAMES.items()}
FRAME_PLACE[BRASS] = "NIGHT"
FRAME_PLACE[MACHINE] = "MH"
FAR_PLACE = {RED: "H", BLUE: "NIGHT", GREEN: "HALL"}
# where a fire door is walked through NOW (its two places), where it is not a region's main place
FIRE_PLACES = {"DU1": ("W3_HEAD", "U1"), "DU2": ("NS_HEAD", "U4"), "DN": ("SRC_P2", "NIGHT")}
# Doom's keys: name -> (editor number, the place it lies in); there only while that place's region is taken
KEYS = {"blue card": (5, "W1"), "yellow card": (6, "U3"), "red skull": (38, "E1")}
# the doors at the start: (leaning, place) or (hung, frame id NOW / THEN)
START_DOORS = {CLOCKED: ("lean", "HALL"), GREEN: ("lean", "HALL"), RED: ("lean", "E2_ST"), BLUE: ("lean", "MH_CL")}
UPPER = {"U1", "U2", "U3", "U4"}


def place_doors():
    for name, (tid, a, b, start) in FIRE.items():
        yield name, FIRE_PLACES.get(name, (PLACE_OF[a], PLACE_OF[b]))


_MEMO = {}                           # (the checks look at many states alike: walks_now, walks_then and taken remembered)


def walks_now(taken, keys):
    """The links on foot NOW, (from, to), in a state of the leak (`taken`, a bit per region) with `keys` in hand."""
    k = ("now", taken, frozenset(keys))
    if k not in _MEMO:
        _MEMO[k] = _walks_now(taken, keys)
    return list(_MEMO[k])


def _walks_now(taken, keys):
    t = lambda r: bool(taken >> r & 1)
    out = []
    for name, (p, q) in place_doors():
        out += [(p, q), (q, p)]                                   # shut THEN: a Doom door by USE; open: open
    if t(LODGE):
        out += [("LODGE", "LODGE_CL"), ("LODGE_CL", "LODGE")]      # the lodge's closet: a Doom door, no lock
    if t(E2):
        out += [("E2_ST", "E2")] + ([("E2", "E2_ST")] if "blue card" in keys else [])
    if t(ST):
        out += [("ST_CL", "ST")] + ([("ST", "ST_CL")] if "red skull" in keys else [])    # (Doom's supplies)
    out += [("MH_CL", "MH")] + ([("MH", "MH_CL")] if "red skull" in keys else [])   # the machine hall's closet, BLUE's
                                                                    # (its Doom door the source's: always there)
    if not t(W3):
        out.append(("W3", "W3_HEAD"))                              # W3's stair: whole only while W3 is not taken
    out.append(("W3_HEAD", "W3"))                                  # (down: the stair, or a drop into the pit)
    out.append(("NS_HEAD", "NS"))                                  # the north stair's upper flight and a drop: down only
    if "yellow card" in keys:
        out.append(("SRC", "SRC_P2"))                              # the yellow door (from inside, no key)
    out.append(("SRC_P2", "SRC"))
    return out


def walks_then():
    """THEN on foot: every fire door (opened, gone through, shut again), the stairs whole, E1's and the lodge's
    ordinary doorways (NOW walled up)."""
    if "then" in _MEMO:
        return list(_MEMO["then"])
    out = []
    for name, (p, q) in place_doors():
        out += [(p, q), (q, p)]
    for p, q in (("HALL", "LODGE"), ("A", "E1"), ("W3", "W3_HEAD"), ("NS", "NS_HEAD"), ("SRC", "SRC_P2")):
        out += [(p, q), (q, p)]
    _MEMO["then"] = [("T_" + p, "T_" + q) for p, q in out]
    return list(_MEMO["then"])


THEN_PLACES = {"T_" + p for p in PLACES if p not in ("LODGE_CL", "E2_ST", "ST_CL", "MH_CL")}    # (the closets: NOW only)


# --- the law ------------------------------------------------------------------------------------------------------------
def taken(fire, olds=()):
    """The regions taken (a bit each): `fire` {name: setting THEN}, `olds` [(region, region)] joined by old doors."""
    k = ("taken", tuple(sorted(fire.items())), tuple(olds))
    if k not in _MEMO:
        _MEMO[k] = _taken(fire, olds)
    return _MEMO[k]


def _taken(fire, olds=()):
    edges = [(a, b) for n, (tid, a, b, s) in FIRE.items() if fire.get(n, s) == 1 and n not in SHUT] + list(olds)
    t = sum(1 << s for s in SOURCES)
    grew = True
    while grew:
        grew = False
        for a, b in edges:
            ia, ib = t >> a & 1, t >> b & 1
            if ia != ib:
                t |= (1 << a) | (1 << b)
                grew = True
    return t


def regions_of(t):
    return [REGIONS[r] for r in sorted(REGIONS) if t >> r & 1]


class State:
    """Where things stand: the fire doors THEN, the doors (colour -> ("lean", place) | ("now", frame) | ("then",
    frame NOW id) | ("carried",)), the keys in hand, the player's place ("T_..." THEN)."""

    def __init__(self, fire=None, doors=None, keys=(), at="HALL", bolt=False, hallkey=False):
        self.fire = {n: s for n, (tid, a, b, s) in FIRE.items()}
        self.fire.update(fire or {})
        self.doors = {**START_DOORS, **(doors or {})}
        self.keys = set(keys)
        self.at = at
        self.bolt = bolt                 # the machine hall's door NOW drawn (from inside, for good)
        self.hallkey = hallkey           # the machine hall's key, from the toolbox in the theatre's booth (theatre_trip)

    def copy(self):
        return State(dict(self.fire), dict(self.doors), set(self.keys), self.at, self.bolt, self.hallkey)

    def olds(self):
        """The old doors NOW: (frame, colour) of every colour door hung THEN."""
        return [(w[1], c) for c, w in self.doors.items() if c != CLOCKED and w[0] == "then"]

    def taken(self):
        return taken(self.fire, [(FRAMES[f], FAR[c]) for f, c in self.olds()])

    def links(self):
        """Every link the player can walk now (both times), the hung doors' too."""
        t = self.taken()
        out = walks_now(t, self.keys) + walks_then()
        if self.bolt:                                              # the machine hall's door, drawn from inside
            out += [("MH", "SRC"), ("SRC", "MH")]                  # (reach(): by anyone who gets into MH)
        if self.gate():                                            # the machine hall's doors THEN
            out += [("T_SRC", "T_MH"), ("T_MH", "T_SRC")]
        for c, w in self.doors.items():
            if w[0] == "now":
                p = FRAME_PLACE[w[1]]
                out += [(p, "T_" + p), ("T_" + p, p)] if c == CLOCKED else [(p, FAR_PLACE[c]), (FAR_PLACE[c], p)]
            elif w[0] == "then" and c != CLOCKED:
                p = FRAME_PLACE[w[1]]
                out += [(p, FAR_PLACE[c]), (FAR_PLACE[c], p)]     # the old door NOW (THEN it opens onto THEN's far side)
                out += [("T_" + p, "T_" + FAR_PLACE[c]), ("T_" + FAR_PLACE[c], "T_" + p)]
        return out

    def reach(self, frm=None):
        """The places reached; on the way the machine hall's door is drawn if the hall NOW is (it stays open)."""
        seen = self._reach(frm)
        if "MH" in seen and not self.bolt:
            o = self.copy()
            o.bolt = True
            seen = o._reach(frm)
        return seen

    def _reach(self, frm=None):
        frm = frm or self.at
        nxt = {}
        for p, q in self.links():
            nxt.setdefault(p, set()).add(q)
        seen, todo = {frm}, [frm]
        while todo:
            p = todo.pop()
            for q in nxt.get(p, ()):
                if q not in seen:
                    seen.add(q)
                    todo.append(q)
        return seen

    def where(self, c):
        """The places from which door c is taken down or picked up."""
        w = self.doors[c]
        if w[0] == "lean":
            return {w[1]}
        if w[0] == "carried":
            return {self.at}
        p = FRAME_PLACE[w[1]]
        if c == CLOCKED:
            return {p, "T_" + p}
        return {p} if w[0] == "now" else {"T_" + p}

    def frame_free(self, f, when):
        """Frame f (NOW id) at `when` ("now", "then") is free: nothing hangs in it, nor an old door NOW."""
        for c, w in self.doors.items():
            if w[0] in ("now", "then") and w[1] == f:
                if c == CLOCKED or w[0] == when or (w[0] == "then" and when == "now"):
                    return False
        return True

    def brass_clear(self):
        return not self.taken() >> NIGHT & 1

    def held(self):
        """The clocked door hangs in the machine: the machine holds it."""
        return self.doors[CLOCKED] == ("now", MACHINE)

    def gate(self):
        """The machine hall's doors THEN open (ledger25.zs AjarLedgerSay 2): the machine hall's key opens them, and
        they stay open (the key, once taken, is kept: room keys are not spent)."""
        return self.hallkey


# --- the actions of the seven steps (each checks what it needs) -------------------------------------------------------------
class Stuck(Exception):
    pass


def go(s, to, why=""):
    if to not in s.reach():
        raise Stuck(f"{to} is not reached from {s.at}{': ' + why if why else ''}")
    if not s.bolt and to not in s._reach():
        s.bolt = True                                              # (drawn on the way, from the machine hall NOW)
    s.at = to


def take(s, c):
    if s.at not in s.where(c):
        raise Stuck(f"{NAMES[c]} is not at {s.at} ({s.doors[c]})")
    if any(w[0] == "carried" for w in s.doors.values()):
        raise Stuck("hands full")
    if c == CLOCKED and s.held():
        raise Stuck("the machine holds it")
    s.doors[c] = ("carried",)


def hang(s, c, f, when):
    if s.doors[c] != ("carried",):
        raise Stuck(f"{NAMES[c]} is not in hand")
    p = FRAME_PLACE[f] if when == "now" else "T_" + FRAME_PLACE[f]
    if s.at != p:
        raise Stuck(f"the player is at {s.at}, frame {f} {when} is at {p}")
    if f == BRASS and (c != BLUE or when != "now" or not s.brass_clear()):
        raise Stuck("the brass frame refuses (covered, or not BLUE)")
    if f == MACHINE and c != CLOCKED:
        raise Stuck("the machine's frame takes only the clocked door")
    if not s.frame_free(f, when) or (c == CLOCKED and not s.frame_free(f, "then" if when == "now" else "now")):
        raise Stuck(f"frame {f} is not free")
    s.doors[c] = ("now", f) if c == CLOCKED else (when, f)       # (the clocked door hangs at both times)


def key(s, name):
    num, p = KEYS[name]
    if s.at != p:
        raise Stuck(f"the {name} lies in {p}, the player is at {s.at}")
    if not s.taken() >> PLACES[p] & 1:
        raise Stuck(f"the {name} is not there: {REGIONS[PLACES[p]]} is not taken")
    s.keys.add(name)


def setfire(s, name, v):
    if not s.at.startswith("T_"):
        raise Stuck(f"{name} is set THEN, the player is at {s.at}")
    if name in HELD:
        raise Stuck(f"{name} cannot be shut")
    if name in SHUT and v:
        raise Stuck(f"{name} cannot be left open: its closer shuts it")
    s.fire[name] = v


def has_key_now(s, name):
    """The key can be picked up from here in this state (its place reached, its region taken)."""
    num, p = KEYS[name]
    return p in s.reach() and bool(s.taken() >> PLACES[p] & 1)


def steps(say=print, experiment=5, trip=True):
    """The way through, in the model; each step says what it needs and that it is needed. The trip to the theatre
    (step 5b) comes after step 5, with empty hands; the experiment (step E) after step `experiment` (5: as played,
    after the trip, hands empty; 1..4: the check that it can come at any point of the way before BLUE,
    experiment_anywhere(): then the trip is made just before it); BLUE (step 6) only after it, from the machine hall's
    closet. `trip` False: no trip at all (the check that the experiment is not had without it: step E is
    Stuck at the machine hall's doors THEN). Returns the state at the end (the way out built) and the lines."""
    s = State()
    out = []

    def note(line):
        out.append(line)
        say(line)

    t = s.taken()
    assert not t >> HALL & 1 and all(t >> r & 1 for r in STRETCHES) and not t >> E1 & 1 and t >> NIGHT & 1, regions_of(t)
    note(f"start: D1 shut THEN, the rest open: taken {len(regions_of(t))} of {len(REGIONS)} (not the hall, the "
         "lodge, E1); the brass frame covered")
    # 1. See it: the clocked door into the hall's frame 101; THEN the white corridor to its far end
    take(s, CLOCKED)
    hang(s, CLOCKED, 101, "now")
    go(s, "T_HALL")
    assert {"T_" + p for p in "ABCDEFGH"} <= s.reach()
    go(s, "HALL")
    note("1  the clocked door in 101: THEN the corridor to its far end, every door of it walked")
    if experiment == 1:
        step_e(s, note, trip)
    # 2. Doom's things are in Doom's rooms: the blue card in W1, taken
    before = has_key_now(s, "blue card")
    off = s.copy()
    off.fire["FW1"] = 0
    assert not has_key_now(off, "blue card"), "the blue card is there with W1 kept shut"
    go(s, "W1", "through D1 by USE, A")
    key(s, "blue card")
    note(f"2  the blue card in W1 (taken: {before}; with FW1 shut THEN it is not there)")
    if experiment == 2:
        step_e(s, note, trip)
    # 3. A Doom door is there only while its room is Doom's: E2's strongroom, RED
    off = s.copy()
    off.fire["FE2"] = 0
    assert "E2_ST" not in off.reach(), "the strongroom is reached with E2 kept shut"
    nokey = s.copy()
    nokey.keys.discard("blue card")
    assert "E2_ST" not in nokey.reach(), "the strongroom is reached without the blue card"
    go(s, "E2_ST")
    take(s, RED)
    note("3  E2 taken: its Doom door (blue card), the strongroom, RED (not reached with FE2 shut, nor without the card)")
    if experiment == 3:
        step_e(s, note, trip)
    # 4. The leak goes round by the floor above: the yellow card in U3, W3's stair
    assert not has_key_now(s, "yellow card"), "the yellow card is to be had before W3 and DU1 are shut"
    go(s, "HALL")
    go(s, "T_HALL", "through the clocked door with RED")
    go(s, "T_W3")
    setfire(s, "FW3", 0)
    go(s, "T_W3_HEAD")
    setfire(s, "DU1", 0)
    go(s, "T_HALL")
    go(s, "HALL")
    t = s.taken()
    assert not t >> W3 & 1 and t >> U3 & 1, regions_of(t)
    go(s, "W3_HEAD", "W3's stair, whole")
    go(s, "U3", "DU1 by USE, U1, U2")
    key(s, "yellow card")
    note("4  THEN FW3 and DU1 shut: W3 Post Box, its stair whole; NOW up it, DU1 by USE, the yellow card in U3 (Doom's)")
    if experiment == 4:
        step_e(s, note, trip)
    # 5. A door left hanging carries the leak: RED hung THEN in E1's frame 115; the red skull through RED's far side in H
    assert not has_key_now(s, "red skull"), "the red skull is to be had before RED hangs THEN in E1"
    go(s, "NS", "U4, DU2 by USE, the north stair's upper flight, the drop")
    go(s, "HALL")
    go(s, "T_HALL")
    go(s, "T_E1", "E1's ordinary door THEN")
    hang(s, RED, 115, "then")
    t = s.taken()
    assert t >> E1 & 1, regions_of(t)
    go(s, "T_HALL")
    go(s, "HALL")
    go(s, "H")
    go(s, "E1", "RED's far side in H, onto old RED in 115")
    key(s, "red skull")
    go(s, "H")
    note("5  RED hung THEN in E1's 115: old RED NOW onto its far side in H, E1 taken; in from H: the red skull")
    # 5b. the theatre THEN (hands empty); before it the machine hall's doors THEN are locked, after it the machine
    # hall's key opens them. BLUE is not to be had either way: the machine hall NOW is sealed until the experiment
    if trip and not s.hallkey:
        assert "T_MH" not in s.reach(), "the machine hall THEN"
        note(theatre_trip(s))
        assert "T_MH" in s.reach(), "the machine hall THEN, with its key"
    assert s.held() or not {"MH", "MH_CL"} & s.reach(), "the machine hall NOW (BLUE's closet) before the experiment"
    if experiment == 5:
        step_e(s, note, trip)
    # 6. BLUE: the machine hall NOW (only through the clocked door in the machine), its Doom door (red skull), the
    # closet; the hall's door to the passage drawn from inside
    assert s.held(), "the experiment is not done"
    nokey = s.copy()
    nokey.keys.discard("red skull")
    assert "MH_CL" not in nokey.reach(), "BLUE's closet without the red skull"
    go(s, "MH_CL", "the machine hall NOW, its Doom door (red skull)")
    take(s, BLUE)
    bolted = not s.bolt
    go(s, "SRC", "the machine hall's door to the passage, drawn from inside")
    note("6  the machine hall NOW (through the clocked door in the machine; sealed before the experiment): its Doom "
         "door in the east wall (red skull), the closet, BLUE" + ("; the hall's door to the passage drawn from inside"
                                                                  if bolted else ""))
    # 7. The way out is built: DN shut THEN; NOW through Entryway, the yellow door, BLUE in the brass frame
    assert not s.brass_clear(), "the brass frame is clear with DN open"
    go(s, "T_SRC_P2", "THEN: the machine hall's door NOW, the clocked door in the machine, its doors THEN, the passage")
    setfire(s, "DN", 0)
    go(s, "SRC", "back through the machine")
    assert s.brass_clear()
    nokey = s.copy()
    nokey.keys.discard("yellow card")
    assert "NIGHT" not in nokey.reach() or nokey.doors[BLUE][0] != "carried", "the night room on foot without the card"
    go(s, "NIGHT", "the yellow door, DN by USE")
    hang(s, BLUE, BRASS, "now")
    note("7  DN shut THEN (through the machine, BLUE in hand): the night room Post Box, the brass frame clear; NOW BLUE "
         "carried through the yellow door, hung in the brass frame: the way out")
    return s, out


PARK = 106                          # H's frame: a door in hand waits there NOW while the clocked door is carried


def step_e(s, note, trip=True):
    """E. The experiment: with a door in hand (RED, after step 3 or 4) it waits in H's frame PARK NOW (a door is put
    down only by hanging it); the trip to the theatre first if it is not made yet (`trip`; experiment_anywhere); THEN
    the clocked door down from 101, along the spine THEN, H, D9, the anteroom, the passage, the machine hall's doors
    (opened with the machine hall's key; locked and Stuck without it), hung in the machine (170); NOW through it: the
    hall, the last fight; the door in hand taken down again (the hall's door to the passage drawn from inside on the
    way). As played (after 5b) the hands are empty: BLUE is in the machine hall's closet, not to be had before."""
    assert not s.held() and s.doors[CLOCKED] == ("now", 101)
    assert not {"MH", "MH_CL"} & s.reach(), "the machine hall NOW (BLUE's closet) is reached before the experiment"
    assert s.doors[BLUE] == START_DOORS[BLUE], "BLUE had before the experiment"
    carried = [c for c, w in s.doors.items() if w == ("carried",)]
    for c in carried:
        go(s, FRAME_PLACE[PARK])
        hang(s, c, PARK, "now")
    if trip and not s.hallkey:
        theatre_trip(s)
    go(s, "T_HALL", "the clocked door in 101")
    take(s, CLOCKED)
    assert not {"MH", "MH_CL", "HALL"} & s.reach(), "a way NOW with the clocked door in hand THEN"
    go(s, "T_MH", "THEN: the spine, H, D9, the anteroom, the passage, the machine hall's doors")
    hang(s, CLOCKED, MACHINE, "then")
    assert s.held()
    go(s, "MH", "through the clocked door: the machine hall NOW, the last fight")
    for c in carried:
        go(s, FRAME_PLACE[PARK], "the machine hall's door, drawn from inside")
        take(s, c)
    try:
        take(s.copy(), CLOCKED)
        raise AssertionError("the clocked door is taken out of the machine")
    except Stuck:
        pass
    note("E  the experiment: " + (f"{NAMES[carried[0]]} hung NOW in H's {PARK} (hands needed); " if carried
                                  else "hands empty; ")
         + f"THEN the clocked door down from 101, along the spine THEN to the machine hall, hung in the machine "
         f"({MACHINE + THEN_ID}): it runs; NOW through it ({MACHINE}), the machine hall, the last fight"
         + (f"; the hall's door drawn from inside, {NAMES[carried[0]]} taken down again" if carried else "")
         + "; the clocked door is the machine's now")


# --- nothing can be lost ------------------------------------------------------------------------------------------------
def positions(c):
    """Every place door c can be: leaning at home, hung NOW or THEN in a frame that takes it."""
    yield START_DOORS[c]
    for f in FRAMES:
        yield ("now", f)
        yield ("then", f)
    if c == BLUE:
        yield ("now", BRASS)


def the_states(machine=False, hallkey=False):
    """The check's states, (state, where from, what): the way doors' settings x RED x GREEN (check_states); `machine`
    the clocked door in the machine, each from the hall NOW (its door drawn) and from the machine hall THEN (bolted);
    `hallkey` the machine hall's key had (from the toolbox in the theatre's booth)."""
    for bits in itertools.product((0, 1), repeat=len(WAY_DOORS)):
        fire = dict(zip(WAY_DOORS, bits))
        for red in positions(RED):
            for green in positions(GREEN):
                if red[0] != "lean" and green[0] != "lean" and red[1] == green[1]:
                    continue                                   # one door to a frame
                if 101 in (red[1], green[1]) and not machine:
                    continue                                   # (the clocked door fills 101 and its twin)
                # an old door NOW fills its frame NOW: no colour door hangs there NOW as well
                bad = False
                for c1, w1 in ((RED, red), (GREEN, green)):
                    for c2, w2 in ((RED, red), (GREEN, green)):
                        if c1 != c2 and w1[0] == "then" and w2[0] == "now" and w1[1] == w2[1]:
                            bad = True
                if bad:
                    continue
                clocked = ("now", MACHINE) if machine else ("now", 101)
                for frm, bolt in ((("HALL", True), ("T_MH", False)) if machine else (("HALL", False),)):
                    s = State(fire, {CLOCKED: clocked, RED: red, GREEN: green}, keys=KEYS, bolt=bolt, hallkey=hallkey)
                    what = (f"{fire} RED {red} GREEN {green}" + (f" the clocked door in the machine, from {frm}" if machine else "")
                            + f" the machine hall's key {'had' if hallkey else 'not had'}")
                    yield s, frm, what


def check_states(machine=False, hallkey=None):
    """The check's states: the way doors' settings x RED x GREEN; returns (states, the exceptions seen). `machine`:
    the clocked door hung in the machine instead of 101 (the experiment done: RED and GREEN may hang in 101 then),
    each state looked at twice, from the hall NOW with the machine hall's door drawn and from the machine hall THEN
    with it still bolted; every door fetched but the clocked door (the machine holds it), and the level finishable
    (finishable()). Without it, the machine hall NOW and its closet are never reached (the hall bolted on its own side),
    and BLUE, leaning in the closet, is not fetched: it is not to be had before the experiment. `hallkey`: the machine
    hall's key (default: not had before the experiment, as at the start, and had after it, which needs it); without it
    the machine hall's doors THEN are locked, and the hall THEN is not reached."""
    n, seen = 0, {}
    if hallkey is None:
        hallkey = machine
    for s, frm, what in the_states(machine, hallkey):
        n += 1
        t = s.taken()
        r = s.reach(frm)
        missing = sorted(set(PLACES) - r)
        allowed = set()
        if t >> W3 & 1:
            allowed |= UPPER | {"W3_HEAD", "NS_HEAD"}  # the floor above NOW: W3's stair is a pit
        allowed |= {"E1", "LODGE"}                     # (only a door leads into E1 NOW, or the lodge)
        if not t >> LODGE & 1:
            allowed.add("LODGE_CL")                    # (the lodge's closet: Doom's only)
        if not t >> E2 & 1:
            allowed.add("E2_ST")
        if not t >> ST & 1:
            allowed.add("ST_CL")
        if not machine:
            assert not {"MH", "MH_CL"} & r, f"{what}: the machine hall NOW reached before the experiment"
            allowed |= {"MH", "MH_CL"}                 # (sealed NOW until the clocked door is in the machine)
        extra = set(missing) - allowed
        assert not extra, f"{what}: NOW not reached: {sorted(extra)}"
        then = THEN_PLACES if s.gate() else THEN_PLACES - {"T_MH"}
        assert s.gate() or "T_MH" not in r, f"{what}: the machine hall THEN reached, its doors locked"
        assert then <= r, f"{what}: THEN not reached: {sorted(then - r)}"
        for c in (CLOCKED, RED, GREEN, BLUE):
            if c == CLOCKED and s.held():
                continue                               # the machine holds it: not to be fetched
            if c == BLUE and not machine:
                assert not s.where(BLUE) & r, f"{what}: BLUE had before the experiment"
                continue                               # behind the machine: not before the experiment
            if not s.where(c) & r:
                # a door in a closet that is Doom's only, or in E1 NOW: fetched once the region is taken
                # again (its fire door opened THEN), or (E1) through the door itself
                if fetch_after(s, c, frm):
                    seen.setdefault(f"{NAMES[c]} fetched after a change THEN", 0)
                    seen[f"{NAMES[c]} fetched after a change THEN"] += 1
                    continue
                raise AssertionError(f"{what}: {NAMES[c]} at {s.doors[c]} cannot be fetched")
        if machine:
            finishable(s, frm, what)
        for p in missing:
            seen[p] = seen.get(p, 0) + 1
    return n, seen


def fetch_after(s, c, frm="HALL"):
    """Door c is fetched once every fire door is opened again THEN (the player can reach THEN in every state)."""
    o = s.copy()
    o.fire = {k: 1 for k in FIRE}
    return bool(o.where(c) & o.reach(frm))


def finishable(s, frm, what):
    """With the experiment done, the level is finished from s, played to its end in the model (finish_after)."""
    finish_after(s, frm, what)


def finish_after(s, frm, what):
    """The level played to its end from s, the experiment done (the clocked door in the machine; the player at `frm`,
    hands empty): the keys not had are got (the blue card in W1; the red skull: RED fetched, from the strongroom or
    wherever it hangs, hung THEN in E1's 115 or 116, whichever GREEN is not in, and E1 entered NOW by RED's far side in
    H; NOW to THEN and back only through the machine, the hall's door to the passage drawn from inside on the way); BLUE
    fetched from the machine hall's closet (its Doom door: the red skull); DN shut THEN; NOW BLUE carried on foot to the
    night room and hung in the brass frame. The yellow card is had in every state this is asked of (the check's states
    with every key, or without the red skull alone). Returns the final state."""
    o = s.copy()
    o.at = frm
    assert o.held() and not any(w[0] == "carried" for w in o.doors.values()), what
    assert "yellow card" in o.keys, what
    if "blue card" not in o.keys:
        go(o, "W1", what)
        key(o, "blue card")
    if "red skull" not in o.keys:
        if not has_key_now(o, "red skull"):
            if not o.where(RED) & o.reach():           # a door kept from the player by a fire door shut THEN: opened
                for name in WAY_DOORS:
                    if o.fire[name] == 0:
                        p = FIRE_PLACES.get(name, (PLACE_OF[FIRE[name][1]], PLACE_OF[FIRE[name][2]]))[0]
                        go(o, "T_" + p, what)
                        setfire(o, name, 1)
            go(o, next(iter(o.where(RED) & o.reach())), what)
            take(o, RED)
            f = next(f for f in (115, 116) if o.doors[GREEN][0] not in ("now", "then") or o.doors[GREEN][1] != f)
            go(o, "T_E1", what)
            hang(o, RED, f, "then")
        assert has_key_now(o, "red skull"), f"{what}: the red skull is not there"
        go(o, "E1", what)
        key(o, "red skull")
    if not o.where(BLUE) & o.reach():
        raise AssertionError(f"{what}: BLUE cannot be fetched")
    go(o, "MH_CL", what)
    take(o, BLUE)
    if o.fire["DN"]:
        go(o, "T_SRC_P2", what)
        setfire(o, "DN", 0)
    assert o.brass_clear(), f"{what}: the brass frame covered with DN shut"
    go(o, "NIGHT", f"{what}: BLUE on foot to the night room")
    hang(o, BLUE, BRASS, "now")
    return o


def no_shorter():
    """Steps 4, 5 and 7 have no shorter way. Returns lines to print."""
    out = []
    # 4: the only link NOW onto the upper floor from below is W3's stair, and it is there only while W3 is untaken
    ups = set()
    for tk in (0, (1 << 31) - 2):                                       # nothing taken; everything taken
        for p, q in walks_now(tk, set(KEYS)):
            if q in UPPER | {"W3_HEAD", "NS_HEAD"} and p not in UPPER | {"W3_HEAD", "NS_HEAD"}:
                ups.add((p, q, tk))
    assert {(p, q) for p, q, tk in ups} == {("W3", "W3_HEAD")} and all(tk == 0 for p, q, tk in ups), ups
    assert not [f for f, r in FRAMES.items() if r in (U1, U2, U3, U4)], "a frame in the upper spine"
    assert PLACES[KEYS["yellow card"][1]] in (U1, U2, U3, U4)
    out.append("step 4: the one way up NOW is W3's stair, there only while W3 is not taken (E5's has lost its lower "
               "flight); the upper spine has no frame; the yellow card is Doom's, in U3")
    # ... and with W3 not taken and U3 taken, over every setting of the doors round them (the rest open)
    round_ = ("FW3", "DU1", "DUa", "DUb", "DUc", "DU2", "FNS", "D4", "D5", "D6", "D7", "D8", "FW1", "D2", "D3")
    ways, best = 0, None
    for bits in itertools.product((0, 1), repeat=len(round_)):
        fire = dict(zip(round_, bits))
        t = taken(fire)
        if not t >> W3 & 1 and t >> U3 & 1:
            ways += 1
            changed = tuple(n for n in round_ if fire[n] != FIRE[n][3])
            if best is None or len(changed) < len(best[0]):
                best = [changed]
            elif len(changed) == len(best[0]):
                best.append(changed)
    assert best and min(len(b) for b in best) == 2 and ("FW3", "DU1") in best, best
    out.append(f"   of {2 ** len(round_)} settings of {len(round_)} doors round W3 and the floor above, {ways} have "
               f"W3 untaken and U3 taken; the fewest changes from the start: {len(best[0])}, "
               + " or ".join("+".join(b) for b in best))
    # 5: E1 has no fire door; never taken without a door left hanging in its frames
    assert not [n for n, (tid, a, b, s) in FIRE.items() if E1 in (a, b)]
    names = [n for n in FIRE if n not in HELD | SHUT]
    every = [taken({n: v for n in names}) for v in (0, 1)]
    olds = [taken({n: 1 for n in names}, [(FRAMES[f], FAR[c])]) for f in FRAMES if FRAMES[f] != E1 for c in FAR]
    assert not any(t >> E1 & 1 for t in every + olds)
    out.append("step 5: E1 has no fire door, so no setting of the fire doors takes it (every door open, every door "
               "shut, and every other frame with a door left hanging in it, looked at); only an old door in 115 or 116")
    # 7: DN open: the night room is taken whatever else stands
    for bits in itertools.product((0, 1), repeat=12):
        fire = dict(zip(names[:12], bits), DN=1)
        assert taken(fire) >> NIGHT & 1
    for c in (RED, GREEN, BLUE):
        for f in FRAMES:
            assert taken({"DN": 1}, [(FRAMES[f], FAR[c])]) >> NIGHT & 1
    out.append("step 7: with DN open the night room is taken in every setting looked at (4096, and each door left "
               "hanging in each frame): the brass frame is covered")
    return out


# --- RED is needed (2026-11-29: the owner finished the level without RED, by GREEN and D1 left open) ----------------
RED_SEALED = [0]                     # red_needed's states with the clocked door not in the machine (blue_gate_lines)


def red_needed(clocks=None, hallkey=False):
    """No red skull without the blue card. Returns (the states, lines to print). While RED leans in the strongroom
    and BLUE in the machine hall's closet: E1 is never taken, the strongroom is not entered without the blue card,
    BLUE's closet (nor the stores') not without the red skull; so neither door leaves home and E1 stays untaken until
    the blue card is had. `clocks`: where the clocked door is (default: leaning at home, or in any of the leak's
    frames); `hallkey`: the machine hall's key had (its doors THEN open). With the clocked door anywhere but in the
    machine, the machine hall NOW and its closet are not reached either (counted in self-check: RED_SEALED)."""
    greens = list(positions(GREEN))
    clocks = clocks or [START_DOORS[CLOCKED]] + [("now", f) for f in FRAMES]
    n, e2_in, st_in = 0, set(), set()
    for bits in itertools.product((0, 1), repeat=len(WAY_DOORS)):
        fire = dict(zip(WAY_DOORS, bits))
        for g in greens:
            for c in clocks:
                if c[0] == "now" and g[0] != "lean" and g[1] == c[1]:
                    continue                                   # (the clocked door fills its frame at both times)
                s = State(fire, {CLOCKED: c, GREEN: g}, keys={"yellow card"}, hallkey=hallkey)
                n += 1
                t = s.taken()
                assert not t >> E1 & 1, f"RED is not needed: {fire} GREEN {g} the clocked door {c}: E1 taken, " \
                                        f"{regions_of(t)}"
                for p, q in s.links():
                    assert q != "E2_ST", f"{fire} GREEN {g} the clocked door {c}: into the strongroom from {p} " \
                                         "without the blue card"
                    assert q not in ("MH_CL", "ST_CL"), f"{fire} GREEN {g} the clocked door {c}: into {q} from " \
                                                        f"{p} without the red skull"
                if c != ("now", MACHINE):
                    assert not {"MH", "MH_CL"} & s.reach(), f"{fire} GREEN {g} the clocked door {c}: the machine hall"
                    RED_SEALED[0] += 1
                e2_in.add(bool(t >> E2 & 1))
                st_in.add(bool(t >> ST & 1))
    # every setting of every fire door: the leak is monotone in the open edges, so every door open (D1 shut) is the most
    most = {k: 1 for k in FIRE}
    for g in greens:
        t = State(most, {GREEN: g}).taken()
        assert not t >> E1 & 1, f"RED is not needed: every fire door open, GREEN {g}: E1 taken"
    for tk in (0, (1 << 31) - 2):
        assert not [p for p, q in walks_now(tk, {"yellow card"}) if q in ("E2_ST", "ST_CL", "MH_CL")]
    # (with RED out of the strongroom, E1 is taken in other ways too: RED hung THEN in the hall's 102 or the lodge's
    # 118 and GREEN THEN in 115 or 116, and so on; each has had the blue card)
    other = sorted({f"RED THEN in {fr} + GREEN THEN in {fg}" for fr in FRAMES if FRAMES[fr] != E1 and fr != 101
                    for fg in (115, 116)
                    if State({}, {CLOCKED: ("now", 101), RED: ("then", fr), GREEN: ("then", fg)}).taken() >> E1 & 1})
    line = (f"RED is needed: in {n} states ({len(WAY_DOORS)} way doors' {2 ** len(WAY_DOORS)} settings, D1 shut: its "
            f"closer, x GREEN in {len(greens)} places x the clocked door in {len(clocks)}; RED and BLUE at home) and "
            f"with every fire door open, E1 is never taken: the red skull is not there; no way into the strongroom "
            f"without the blue card, nor into the machine hall's closet (BLUE's) without the red skull: no red skull "
            f"without the blue card, no BLUE without the red skull")
    return n, [line, "   with RED fetched, E1 is taken also by " + (", ".join(other) or "nothing else")
               + " (each after the blue card)"]


# --- the trip to the theatre (2026-11-30; tools/map_opendoor_theatre.py, PLAN.md "MAP25: the theatre without notices"
# and "MAP25: the field trials room and the crew's job")
# THEN only, and a world of its own: no door but YELLOW is ever there (the porter's turnstile takes empty hands alone,
# both ways), and YELLOW never leaves the booth (a door does not go through its own far side, and the booth has no
# other way out). So the theatre is a small graph beside the Institute's, joined to it at T_LODGE (the porter's lodge
# THEN) by the turnstile. Places: INST (the Institute THEN), TRIALS (the field trials room: its row of test doorways,
# portal A among them, the others shut; portal B's end), BOOTH (the lighting booth), GODS (YELLOW's far side), FRONT
# (the foyer, the office room, the stalls, the pit, the stage). Portal A, TRIALS to BOOTH, one way (its end in the
# booth a sill 64 over the floor); the booth's door to the gods never opens THEN; the gods' drop to the stalls, down
# only; portal B, FRONT to TRIALS, one way too (its end in the trials room a sill: else the theatre's ground would be
# walked to from the room without YELLOW ever hung). YELLOW: "lean" (in the booth, beside its frame, as at the start),
# "carried", or hung in the theatre's one frame (TH_FRAMES); the machine hall's key: taken or not (it lies on the
# fitting crew's toolbox in the booth, TH_KEY_AT; once taken, kept). A state is (the player's place, YELLOW, the key).
TH_FRAMES = {145: "BOOTH"}                                   # the booth's: the only frame of the theatre THEN
TH_BOOTH = 145
TH_KEY_AT = "BOOTH"                                          # the machine hall's key, on the crew's toolbox
TH_WALKS = [("TRIALS", "BOOTH", "portal A (one way: its sill)"), ("GODS", "FRONT", "the gods' drop to the stalls"),
            ("FRONT", "TRIALS", "portal B (one way: its sill)")]
TH_START, TH_GOAL = ("INST", "lean", False), ("INST", TH_BOOTH, True)


def th_moves(st, hang=True):
    """(next state, what is done) from state st (`hang` False: YELLOW is never hung)."""
    at, y, k = st
    out = [((q, y, k), why) for p, q, why in TH_WALKS if p == at]
    if y != "carried" and at in ("INST", "TRIALS"):              # the turnstile: empty hands only
        out.append((({"INST": "TRIALS", "TRIALS": "INST"}[at], y, k), "the porter's turnstile"))
    if isinstance(y, int):                                       # through YELLOW hung, both ways
        if at == TH_FRAMES[y]:
            out += [(("GODS", y, k), "through YELLOW"), ((at, "carried", k), "YELLOW taken down")]
        if at == "GODS":
            out.append(((TH_FRAMES[y], y, k), "back through YELLOW"))
    if y == "lean" and at == "BOOTH":
        out.append(((at, "carried", k), "YELLOW taken"))
    if y == "carried" and hang:
        out += [((at, f, k), f"YELLOW hung in {f}") for f, p in TH_FRAMES.items() if p == at]
    if at == TH_KEY_AT and not k:
        out.append(((at, y, True), "the machine hall's key taken from the toolbox"))
    return out


def th_reach(st, hang=True):
    seen, todo = {st}, [st]
    while todo:
        for nxt, why in th_moves(todo.pop(), hang):
            if nxt not in seen:
                seen.add(nxt)
                todo.append(nxt)
    return seen


def th_shortest():
    prev, todo = {TH_START: None}, [TH_START]
    while todo:
        st = todo.pop(0)
        if st == TH_GOAL:
            break
        for nxt, why in th_moves(st):
            if nxt not in prev:
                prev[nxt] = (st, why)
                todo.append(nxt)
    path, st = [], TH_GOAL
    while prev[st]:
        st, why = prev[st]
        path.append(why)
    return path[::-1]


def theatre_trip(s):
    """Step 5b of the way through: the Institute's side of the trip (the hands empty, the porter's lodge THEN
    reached), and the trip in the theatre's graph: the machine hall's key taken (s.hallkey), YELLOW left in 145, the
    player home in the lodge THEN; the line for steps()."""
    assert not any(w[0] == "carried" for w in s.doors.values()), "a door in hand: the turnstile does not take it"
    assert "T_LODGE" in s.reach(), "THEN's porter's lodge (the porter's door) is not reached"
    path = th_shortest()
    assert path and TH_GOAL in th_reach(TH_START)
    assert not any("stage" in why for why in path)
    s.hallkey, s.at = True, "T_LODGE"
    return (f"5b the theatre THEN, hands empty: the porter's door, the trials room, portal A (its row's theatre "
            f"doorway) down into the lighting booth (no way back), the machine hall's key from the fitting crew's "
            f"toolbox, YELLOW taken, hung in {TH_BOOTH}, through it into the gods, their drop to the stalls, the "
            f"foyer, the office's door, portal B into the trials room, the porter's door home ({len(path)} moves; the "
            f"stage not on the way; the Institute as it was)")


def theatre_check():
    """Every state of the theatre's graph reached from the start: the player gets home, and the trip is finished from
    each (YELLOW in the booth's frame, the key taken, the player at the Institute); no state is stuck: the booth is
    always left (through YELLOW: from every state in it with YELLOW in hand it is hung in 145), and only through
    YELLOW in 145 (never back by portal A, never by its door); YELLOW never leaves the booth; once it has hung there,
    it hangs in 145 whenever the player is anywhere but the booth (so MAP03's door is there for good); the key is not
    brought out of the booth before YELLOW hangs in 145 (every state with the key and the player outside the booth has
    YELLOW in 145; without hanging it, the key is had in the booth alone); the booth and the gods are not reached from
    the ground but by portal A."""
    states = th_reach(TH_START)
    for st in states:
        reach = th_reach(st)
        assert any(p == "INST" for p, y, k in reach), f"{st}: the Institute is not got back to"
        assert TH_GOAL in reach, f"{st}: the trip is never finished with the player home"
        if st[0] == "BOOTH":
            assert any(p == "GODS" for p, y, k in reach), f"{st}: the booth is not left"
            for (q, y, k), why in th_moves(st):
                assert q in ("BOOTH", "GODS"), f"{st}: out of the booth to {q}"
                assert q == "BOOTH" or st[1] == TH_BOOTH and why == "through YELLOW", f"{st}: out of the booth by {why}"
        if st[1] == "carried":
            assert st[0] == "BOOTH", f"{st}: YELLOW out of the booth"
            assert any(y == TH_BOOTH for p, y, k in reach), f"{st}: YELLOW in hand, no way to {TH_BOOTH}"
        if st[0] != "BOOTH":
            assert st[1] == TH_BOOTH or (st[1] == "lean" and st[0] in ("INST", "TRIALS") and not st[2]), st
        if st[2] and st[0] != "BOOTH":
            assert st[1] == TH_BOOTH, f"{st}: the key out of the booth, YELLOW not in {TH_BOOTH}"
    for (p, y, k) in states:            # into the booth and the gods only by portal A; onto the ground only from the gods
        for (q, y2, k2), why in th_moves((p, y, k)):
            if q in ("BOOTH", "GODS") and p not in ("BOOTH", "GODS"):
                assert why.startswith("portal A"), (p, q, why)
            if q == "FRONT" and p != "FRONT":
                assert p == "GODS", (p, q, why)
    nohang = th_reach(TH_START, hang=False)
    assert all(st[0] == "BOOTH" for st in nohang if st[2]), "the key out of the booth without YELLOW hung"
    booth = [st for st in states if st[0] == "BOOTH"]
    carried = [st for st in states if st[1] == "carried"]
    away = [st for st in states if st[0] != "BOOTH" and st[1] != "lean"]
    keyout = [st for st in states if st[2] and st[0] != "BOOTH"]
    hung = sorted({y for p, y, k in states if isinstance(y, int)})
    return [f"the trip to the theatre (THEN; the theatre a graph of its own, joined to THEN's porter's lodge by the "
            f"turnstile, empty hands only, and the trials room; portal A one way into the booth, YELLOW leaning there, "
            f"the booth's {TH_BOOTH} the only frame, the booth's door shut for good, the machine hall's key on the "
            f"crew's toolbox in the booth, portal B from the office room to the trials room, one way too): "
            f"{len(states)} states from the start; from each the Institute is got back to and the trip finished (YELLOW "
            f"in {TH_BOOTH}, the key taken, the player home); no state stuck: the booth is left from each of the "
            f"{len(booth)} in it, only through YELLOW in {TH_BOOTH} (never back by portal A, never by its door), "
            f"YELLOW in hand is hung in {TH_BOOTH} from each of the {len(carried)} with it in hand, all in the booth; "
            f"once hung, YELLOW hangs in {TH_BOOTH} in each of the {len(away)} states with the player outside the "
            f"booth; the key comes out of the booth only with YELLOW hung there (in each of the {len(keyout)} states "
            f"with the key outside it; without hanging, {len(nohang)} states, the key had in the booth alone); the "
            f"booth and the gods are reached from outside only by portal A, the theatre's ground only by the gods' "
            f"drop; YELLOW hangs in "
            + ", ".join(map(str, hung)) + f" only; the shortest trip {len(th_shortest())} moves"]


def experiment_anywhere():
    """The experiment after any of steps 1 to 5 (it needs THEN, which the clocked door in 101 first gives, and the
    machine hall's key: the trip is made just before it where it is not made yet; BLUE, step 6, only after it): the
    rest of the way, played as it is (the keys not had yet got after it, NOW to THEN and back only through the
    machine), still ends with BLUE in the brass frame. Returns the steps tried."""
    done = []
    for k in range(1, 6):
        s, lines = steps(lambda line: None, experiment=k)
        assert s.doors[BLUE] == ("now", BRASS) and s.held(), k
        done.append(k)
    return done


def experiment_needs_trip():
    """Without the trip the experiment comes after none of steps 1 to 5: the clocked door carried THEN stops at the
    machine hall's locked doors. Returns the steps tried."""
    done = []
    for k in range(1, 6):
        try:
            steps(lambda line: None, experiment=k, trip=False)
            raise AssertionError(f"the experiment after step {k} without the trip")
        except Stuck as e:
            assert "T_MH is not reached" in str(e), (k, e)
        done.append(k)
    return done


# --- BLUE behind the machine (PLAN.md, "MAP25: BLUE behind the machine (2026-11-30)") ---------------------------------
def blue_gate_lines():
    """BLUE is never had before the experiment: over the check's states with the clocked door in 101 (the machine
    hall's key had and not; from the hall NOW and from the hall THEN) and red_needed's (the clocked door at home or in
    any of the leak's frames, the key had and not), the machine hall NOW and its closet are not reached, on foot or
    through any hung door, and BLUE is not fetched; the only link into the hall NOW in those states is from its own
    closet (the bolt is drawn only from inside, and the machine's frame takes the clocked door alone)."""
    n = 0
    for hk in (False, True):
        for s, frm, what in the_states(False, hk):
            n += 1
            assert {p for p, q in s.links() if q in ("MH", "MH_CL")} <= {"MH", "MH_CL"}, f"{what}: into the machine hall"
            for p in (frm, "T_HALL"):
                r = s.reach(p)
                assert not {"MH", "MH_CL"} & r and not s.where(BLUE) & r, f"{what}: BLUE from {p}"
    for c in (RED, GREEN, BLUE):
        o = State(doors={c: ("carried",)}, at="T_MH", hallkey=True)
        try:
            hang(o, c, MACHINE, "then")
            raise AssertionError(f"{NAMES[c]} hangs in the machine")
        except Stuck:
            pass
    RED_SEALED[0] = 0
    rn = sum(red_needed(None, hk)[0] for hk in (False, True))
    sealed = RED_SEALED[0]
    assert sealed == rn, (sealed, rn)
    return [f"BLUE is never had before the experiment: it leans in the machine hall's closet NOW (MH_CL; a Doom door in "
            f"the hall's east wall, the red skull's lock), and the hall NOW is joined to nothing but its closet until the "
            f"clocked door hangs in the machine (its door to the passage bolted on its side, drawn only from inside; the "
            f"machine's frame takes no colour door): in {n} states (the check's with the clocked door in 101, the "
            f"machine hall's key had and not, each from the hall NOW and from the hall THEN) and {sealed} more "
            f"(red_needed's: the clocked door at home or in any of the leak's frames, the key had and not) neither the "
            f"machine hall NOW nor its closet is reached, on foot or through any hung door: BLUE is not to be taken"]


# --- the two parts joined (PLAN.md, "MAP25, second version: the two parts joined") ----------------------------------
def finish_joined(s, frm, what):
    """The level is finished from s (a state of the check, nothing in hand): the trip if the machine hall's key is not
    had (THEN's porter's lodge reached, hands empty); the experiment if it is not run (the clocked door from 101 THEN to
    the machine hall THEN, its doors opened with the key, hung in the machine); then finish_after(): the keys not had,
    BLUE from the machine hall's closet, DN shut THEN, BLUE on foot to the brass frame."""
    o = s.copy()
    o.at = frm
    assert not any(w[0] == "carried" for w in o.doors.values()), what
    if not o.hallkey:
        assert "T_LODGE" in o.reach(), f"{what}: THEN's porter's lodge (the porter's door) not reached"
        theatre_trip(o)
    if not o.held():
        assert "T_MH" in o.reach() and not {"MH", "MH_CL"} & o.reach(), f"{what}: the machine hall"
        go(o, "T_HALL")
        take(o, CLOCKED)
        go(o, "T_MH", what)
        hang(o, CLOCKED, MACHINE, "then")
    assert o.held() and o.hallkey, what
    o = finish_after(o, o.at, what)
    assert o.doors[BLUE] == ("now", BRASS), what


def joined_lines():
    """Over the check's states before the experiment (the clocked door in 101), with the machine hall's key and without
    it, and after it (in the machine, from the hall NOW and from the machine hall THEN; the key had: the experiment
    needs it): the level is played to its end from every one; the machine hall is reached at neither time without the
    key. After the experiment also without the red skull: it is still got (RED to E1 THEN, through the machine), and
    the level finished. With the lock real, RED is still needed (red_needed, the key had and not, the clocked door at
    home, in the leak's frames or in the machine)."""
    n, shut = 0, 0
    for machine, hallkey in ((False, False), (False, True), (True, True)):
        for s, frm, what in the_states(machine, hallkey):
            n += 1
            r = s.reach(frm)
            if not s.gate():
                assert "T_MH" not in r and "MH" not in r, f"{what}: the machine hall, its doors locked"
                shut += 1
            finish_joined(s, frm, what)
    m, moved = 0, 0
    for s, frm, what in the_states(True, True):
        s.keys.discard("red skull")
        m += 1
        o = finish_after(s, frm, what + " without the red skull")
        assert o.doors[BLUE] == ("now", BRASS), what
        moved += o.doors[RED] != s.doors[RED]
    rn = sum(red_needed(c, hk)[0] for hk in (False, True) for c in (None, [("now", MACHINE)]))
    ks = experiment_needs_trip()
    return [f"the two parts joined: the machine hall's doors THEN open only with the machine hall's key (from the "
            f"crew's toolbox in the theatre's booth); in {n} states (the check's before the experiment, with the key "
            f"and without it, and after it) the level is played to its end from each (the trip while the key is not "
            f"had, the experiment while it is not run, BLUE from the machine hall's closet, DN shut THEN, BLUE on foot "
            f"to the brass frame); the machine hall is reached at neither time in the {shut} without the key",
            f"after the experiment without the red skull ({m} states: the check's after it, the red skull not had): the "
            f"level is still finished from each, no state stuck: the red skull got (in {moved} RED fetched, from the "
            f"strongroom or where it hangs, and hung THEN in E1's 115 or 116, THEN reached only through the machine, "
            f"the hall's door drawn from inside; in the rest E1 taken already), BLUE from the closet, DN shut THEN, BLUE "
            f"on foot to the brass frame",
            f"without the trip the experiment comes after none of steps {ks[0]}..{ks[-1]} (the clocked door carried "
            f"THEN stops at the machine hall's locked doors); RED is still needed with the lock real ({rn} states: the "
            f"key had and not, the clocked door at home, in the leak's frames or in the machine: no red skull without "
            f"the blue card)"]


def machine_lines(n_old):
    """The experiment's lines (PLAN.md, "MAP25, second version, part B"): the check over the states with the clocked
    door in the machine, the experiment after every step, RED still needed with the clocked door there."""
    n, seen = check_states(machine=True)
    ks = experiment_anywhere()
    rn, _ = red_needed([("now", MACHINE)])
    return [f"the experiment: the machine's frame {MACHINE} (THEN {MACHINE + THEN_ID}) takes the clocked door only and "
            f"holds it for good; it joins the machine hall NOW (bolted on its own side, of the source) to the hall THEN "
            f"(its doors opened with the machine hall's key). In {n} states (the settings of "
            f"{', '.join(WAY_DOORS)} x RED x GREEN, 101 free for them now, each from the hall NOW with the machine "
            f"hall's door drawn and from the hall THEN with it bolted): every place THEN reached, every place NOW but "
            f"those a door alone leads to, every door fetched but the clocked door (the machine's), and the level "
            f"played to its end (BLUE from the machine hall's closet, DN shut THEN, the brass frame clear, BLUE carried "
            f"to it on foot)",
            "    not reached on foot NOW, in how many states: " + ", ".join(f"{k} {v}" for k, v in sorted(seen.items())),
            f"the experiment after any of steps {ks[0]}..{ks[-1]} (the trip just before it where it is not made yet; a "
            f"door in hand waiting in H's {PARK} meanwhile): the rest of the way (the keys not had yet got after it, "
            f"THEN only through the machine) ends with BLUE from the machine hall's closet in the brass frame; before "
            f"it the machine hall NOW and its closet are reached on foot in none of the {n_old} states of the check "
            f"(bolted on its own side)",
            f"RED is still needed with the clocked door in the machine ({rn} states more: E1 never taken, no way into "
            f"the strongroom or BLUE's closet without their keys)"]


def check(say=lambda s: None):
    """The build's check (tools/map_opendoor.py runs it): lines to print. Stops the build if anything fails."""
    s, lines = steps(say)
    n, seen = check_states()
    out = [f"MAP25: the leak: {len(REGIONS)} regions, {len(FIRE)} fire doors ({', '.join(sorted(HELD))} held open, "
           f"{', '.join(sorted(SHUT))} held shut by its closer), "
           f"{len(FRAMES) + 1} frames NOW"]
    out += ["    " + line for line in lines]
    out.append(f"    nothing can be lost: {n} states (the settings of {', '.join(WAY_DOORS)} x RED x GREEN), "
               "every place THEN reached in each (the machine hall but without its key: its doors locked), "
               "every place NOW but those a door alone leads to, every door fetched but BLUE (in the machine hall's "
               "closet: not before the experiment)")
    out.append("        not reached on foot NOW, in how many states: " + ", ".join(f"{k} {v}" for k, v in sorted(seen.items())))
    out += ["    " + line for line in no_shorter()]
    out += ["    " + line for line in red_needed()[1]]
    out += ["    " + line for line in theatre_check()]
    out += ["    " + line for line in machine_lines(n)]
    out += ["    " + line for line in blue_gate_lines()]
    out += ["    " + line for line in joined_lines()]
    return out


if __name__ == "__main__":
    print("\n".join(check(print if sys.argv[1:] == ["steps"] else (lambda s: None))))
