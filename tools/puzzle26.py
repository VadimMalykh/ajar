"""MAP26 "Any Door Will Do": the level as a model, and the check the build runs (PLAN.md, "MAP26 "Any Door Will Do":
the first version, as decided", "The model", "... the second version, as decided", "The model", "... the third
version, as decided", "The model", and "... the fourth version, as decided", "The model"; tools/map_anydoor.py builds
the level, src/zscript/map26.zs is its code).

    python3 tools/puzzle26.py            the check, its lines (as the build prints them)
    python3 tools/puzzle26.py way        ... and one shortest way through, step by step

The build (tools/build.py) keeps the lines it printed beside the hash of this file, in build/puzzle26.json (not in
git), and prints the kept lines while this file is unchanged: the model takes about a quarter of an hour.

Places (PLACES): A (Underhalls' opening, the start, the red card), CL (the trap's closet with its bay, GREEN's far
side), AR (Underhalls' blue armour room, the secret, with its bay: VIOLET's far side), J1, H (the hub's floor) and what
is behind the hub's doors: aN (RED leans there), NE (the rocket launcher's hall, id's), aE (the tenants' room), SC (SE:
the corridor, id's, with frame 107) and SP (the pit), aSW, aW (YELLOW), NW (the room of the imps on the ledges, id's:
BLUE in the red skull's niche); S's is J1. D's arena (DA), its yard behind the 666 walls (DY) and the stair's top
(DT, where a TEAL leaf leans), C's box (CB, RED's far side), hall (CH), pen (CP) and the nook at the river's end (CN,
The Crusher's secret: VIOLET leans there), K (YELLOW's far side); the Circle of Death, whole since the fourth version:
CR (its ring, porch, nukage, the east court and yard, the south: all but what its two key doors shut off), R36 (behind
id's blue door, frame 108), ON (behind id's red door: the north-west building, the north tunnel, the big hall, id's
exit room); T (The Citadel: its yard, the castle, the courtyard, the forecourt of its exit building); NRW and NRE (the
night room's two parts, a pane of glass between (since 2026-12-05; a grille with no gap until then): NRW is BLUE's far
side, its recess behind the pane in the room's west mouth, a look into the room and no way; NRE the room itself, with
the brass frame and the second TEAL leaf, hung and rusted in its frame).

On foot (walks()): A-J1 by the red door (red card), A-CL once the trap has sprung (the red card taken: the tag-1 closets
open); AR has no way on foot (the fourth version, point 6: id's ledge and teleporter out of it are shut; it is left by
VIOLET's far side alone, as K by YELLOW's); J1-H through S, H and what is behind a gate through it (W wants the red
card, NW the yellow, SE the blue), SC-SP (down into the pit; up by id's teleporter), SP-CR by the first doorway
(always), CR-R36 by id's blue door (the blue card, from either side), CR-ON by id's red door (the red card), ON-T by
the doorway at id's exit (always), T-DA by the doorway in the courtyard (always), T-NRE through id's three bars once
they are open (the skulls, which lie in NRE, open them from either side, for good), DA-DY once the mancubi are dead
(666), DA-DT once the arachnotrons are (667), CB-CH always, CH-CP and CH-CN once the switch is used (the pen open, the
nook open; out of the nook by id's teleporter to the stairs). id's traps behind NE (the door shuts behind; id's switch
in the demons' closet opens it) and NW (the platform goes down into the nukage; id's switch in the room raises it) are
no way lost: each place is both ways.

A gate with a door hung in it is not walked through from the hub to what is behind it (the door leads to the far side),
but from behind it is a plain Doom door, held open while the door hangs (the Doom door lab: "plainFromBehind"; MAP26:
map26.zs MODE=2, "...FromBehind"): the way to the hub is one way then (one way ways: walks() gives pairs (from, to,
both)). A key gate (W, NW, SE) is Doom's key door that shuts again (the leash, the second version: doomlab.zs): it is
opened by the player with its key, from either side, a door hung in it or not, and its far side leads nowhere without
the key. The six doors (one carried at a time) are at home, carried, or hung in a frame (FRAMES: the eight gates,
A's frame, C's two, D's three, frame 107 in SE's corridor, frame 108 in R36, the brass frame in NRE, which takes any
door). TEAL is the loose leaf of the Pair: its twin hangs rusted in NRE's north wall for the whole level, so the loose
leaf, hung, opens onto NRE (its "far side"). Hung, a door joins its frame's place to its far side's place, both ways;
in the brass frame BLUE is the way out, and TEAL opens onto its own room. A door carried to a frame that holds one is
swapped for it (one move, as the game has it). What the player reaches from his place on foot and through hung doors
is his stretch (comp()); the moves are: take a door (from home or from a frame there), hang the carried one or swap
it, pick up a key there, take the skulls (the bars open), use the switch (pen), kill the mancubi (666), then the
arachnotrons (667; they are behind the 666 walls). The end: BLUE hung in the brass frame, the player in the night room.

Frames that are one another's equal are merged (canon()): two frames are equal when their places are joined on foot,
both ways, with the state's keys and flags and every gate taken as hung (so that no later move parts them): a door in
either can then be carried to the other, and which of them holds it does not matter. A gate whose alcove still holds
its door, a key gate whose key is not had, S, SE and the brass frame stay apart.

The check (check(), the build stops when a line does not hold): every state reached from the start, and from each of
them the end is reached (nothing is lost: a door hung anywhere can be fetched again); the forced orders hold in every
state reached; the free orders: the end is reached both ways (C before K and K before C, which is RED before or after
YELLOW; the trap before the closet, and the closet by GREEN before the trap), each search stopping at the first end
it finds.
"""
import functools
import sys
from collections import deque

PLACES = ["A", "CL", "AR", "J1", "H", "aN", "NE", "aE", "SC", "SP", "aSW", "aW", "NW", "DA", "DY", "DT", "CB", "CH",
          "CP", "CN", "K", "CR", "R36", "ON", "T", "NRW", "NRE"]
GATES = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
BEHIND = dict(N="aN", NE="NE", E="aE", SE="SC", S="J1", SW="aSW", W="aW", NW="NW")
FRAMES = {g: "H" for g in GATES}
FRAMES.update(FA="A", C1="CH", C2="CH", DN="DA", DYN="DY", DYS="DY", PIT="SC", O108="R36", BRASS="NRE")
FRAME_LIST = list(FRAMES)
DOORS = ["GREEN", "RED", "YELLOW", "BLUE", "VIOLET", "TEAL"]
FAR = dict(GREEN="CL", RED="CB", YELLOW="K", BLUE="NRW", VIOLET="AR", TEAL="NRE")
HOME = dict(GREEN="A", RED="aN", YELLOW="aW", BLUE="NW", VIOLET="CN", TEAL="DT")
KEYS = dict(red="A", yellow="CP", blue="K")
GATE_KEY = dict(W="red", NW="yellow", SE="blue")

HOMEPOS, CARRIED = "home", "carried"


def walks(doors, keys, flags, through_blue=True, links=True):
    """The ways on foot and through hung doors: (from, to, both ways). `through_blue` False: without the way BLUE hung
    makes to its far side. `links` False: the ways on foot alone (no hung door's link)."""
    hung = {pos: c for c, pos in doors.items() if pos not in (HOMEPOS, CARRIED)}
    w = []
    if "red" in keys: w.append(("A", "J1"))
    if "trap" in flags: w.append(("A", "CL"))
    # (AR: no way on foot. The blue armour room is left by VIOLET's far side alone: id's ledge and teleporter are shut)
    for g in GATES:
        if g in GATE_KEY and GATE_KEY[g] not in keys: continue
        w.append((BEHIND[g], "H", g not in hung))
    w.append(("SC", "SP"))
    w.append(("SP", "CR"))
    if "blue" in keys: w.append(("CR", "R36"))
    if "red" in keys: w.append(("CR", "ON"))
    w.append(("ON", "T"))
    w.append(("T", "DA"))
    if "bars" in flags: w.append(("T", "NRE"))
    if "666" in flags: w.append(("DA", "DY"))
    if "667" in flags: w.append(("DA", "DT"))
    w.append(("CB", "CH"))
    if "pen" in flags: w.append(("CH", "CP"))
    if "pen" in flags: w.append(("CH", "CN"))
    if not links: return w
    for f, c in hung.items():
        if f == "BRASS" and c in ("BLUE", "TEAL"): continue     # BLUE there: the way out; TEAL there: onto its own room
        if f in GATE_KEY and GATE_KEY[f] not in keys: continue
        if c == "BLUE" and not through_blue: continue
        w.append((FRAMES[f], FAR[c]))
    return w


def comp(at, doors, keys, flags):
    """The places the player reaches from `at` on foot and through hung doors."""
    return _comp(at, tuple(doors[c] for c in DOORS), frozenset(keys), frozenset(flags))


@functools.lru_cache(maxsize=300000)
def _comp(at, pos, keys, flags):
    doors = dict(zip(DOORS, pos))
    adj = {}
    for a, b, *both in walks(doors, keys, flags):
        adj.setdefault(a, []).append(b)
        if not both or both[0]: adj.setdefault(b, []).append(a)
    seen = {at}
    todo = [at]
    while todo:
        p = todo.pop()
        for q in adj.get(p, ()):
            if q not in seen:
                seen.add(q)
                todo.append(q)
    return frozenset(seen)


@functools.lru_cache(maxsize=None)
def _foot(keys, flags, hung_gates):
    """Place -> its component on foot, both ways, with no hung door's link, the gates `hung_gates` taken as hung (one
    way: a gate with a door hung is walked through from behind only)."""
    doors = {f"x{n}": g for n, g in enumerate(sorted(hung_gates))}
    par = {p: p for p in PLACES}

    def find(p):
        while par[p] != p:
            par[p] = par[par[p]]
            p = par[p]
        return p
    for a, b, *both in walks(doors, keys, flags, links=False):
        if not both or both[0]: par[find(a)] = find(b)
    return {p: find(p) for p in PLACES}


@functools.lru_cache(maxsize=None)
def _canon(pos, keys, flags):
    """The doors' places with equal frames put in one order (see the module's text)."""
    d = dict(zip(DOORS, pos))
    free = ["NE", "E", "SW"]                             # gates with nothing behind them that counts
    if d["RED"] != HOMEPOS: free.insert(0, "N")          # N's alcove no longer holds RED
    if d["YELLOW"] != HOMEPOS and "red" in keys: free.append("W")
    if d["BLUE"] != HOMEPOS and "yellow" in keys: free.append("NW")
    foot = _foot(keys, flags, frozenset(GATES))          # every gate taken as hung: what is joined so stays joined
    by = {}
    for f in FRAME_LIST:
        if f in GATES and f not in free: continue        # S, SE and a gate that still counts: each its own
        if f == "BRASS": continue                        # the way out's frame is no other's equal
        by.setdefault(foot[FRAMES[f]], []).append(f)
    for group in (tuple(g) for g in by.values() if len(g) > 1):
        held = sorted((c for c in DOORS if d[c] in group), key=DOORS.index)
        for c, f in zip(held, group):
            d[c] = f
    return tuple(d[c] for c in DOORS)


def canon(doors, keys, flags=frozenset()):
    return _canon(tuple(doors[c] for c in DOORS), frozenset(keys), frozenset(flags))


_INTERN = {}


def intern(x):
    """One object for equal sets (the states are many: about a million)."""
    return _INTERN.setdefault(x, x)


def state(at, doors, keys, flags, marks=frozenset()):
    """A state: where the player is, as the places he reaches from there (two places from which the same are reached
    are reached from each other), the doors, keys, flags (and marks, for the searches of an order)."""
    keys = intern(frozenset(keys))
    flags = intern(frozenset(flags))
    return (intern(comp(at, doors, keys, flags)), canon(doors, keys, flags), keys, flags, intern(marks))


def unpack(s):
    rep, pos, keys, flags, marks = s
    return rep, dict(zip(DOORS, pos)), keys, flags, marks


START = state("A", {c: HOMEPOS for c in DOORS}, (), ())


def moves(s, mark=None):
    """(what, next state) for each move from state s; 'END' when the level ends."""
    here, doors, keys, flags, marks = unpack(s)
    if mark: marks = marks | mark(here)
    carried = next((c for c in DOORS if doors[c] == CARRIED), None)
    out = []

    def go(what, at, d=doors, k=keys, f=flags):
        out.append((what, state(at, d, k, f, marks)))

    if doors["BLUE"] == "BRASS" and ("NRE" in here or "NRW" in here):
        out.append(("through the brass frame: the end", "END"))
    for c in DOORS:
        pos = doors[c]
        if carried: break
        if pos == HOMEPOS and HOME[c] in here:
            go(f"take {c} from its place ({HOME[c]})", HOME[c], {**doors, c: CARRIED})
        elif pos in FRAMES and FRAMES[pos] in here:
            go(f"take {c} down from {pos}", FRAMES[pos], {**doors, c: CARRIED})
    if carried:
        taken = set(doors.values())
        for f in FRAME_LIST:
            if FRAMES[f] not in here: continue
            if f in taken:
                old = next(c for c in DOORS if doors[c] == f)
                go(f"swap {carried} for {old} in {f}", FRAMES[f], {**doors, carried: f, old: CARRIED})
            else:
                go(f"hang {carried} in {f}", FRAMES[f], {**doors, carried: f})
    for k, p in KEYS.items():
        if k not in keys and p in here:
            go(f"the {k} card", p, doors, keys | {k}, flags | ({"trap"} if k == "red" else set()))
    if "bars" not in flags and "NRE" in here: go("the skulls taken: the bars open", "NRE", doors, keys, flags | {"bars"})
    if "pen" not in flags and "CH" in here: go("the crusher's switch: the pen opens", "CH", doors, keys, flags | {"pen"})
    if "666" not in flags and "DA" in here: go("the mancubi killed: 666", "DA", doors, keys, flags | {"666"})
    if "667" not in flags and "666" in flags and "DA" in here: go("the arachnotrons killed: 667", "DA", doors, keys, flags | {"667"})
    return out


def search(start=START, mark=None, keep=None, first_end=False):
    """Every state reached (keep: a test a state must pass to be gone on from); its moves; whether the end is.
    `first_end`: stop at the first end found (the free orders ask only whether there is one)."""
    seen = {start: None}
    graph = {}
    todo = deque([start])
    ended = False
    while todo:
        s = todo.popleft()
        if keep and not keep(s): continue
        graph[s] = []
        if len(graph) % 250000 == 0:
            print(f"  ... {len(graph)} states gone on from, {len(seen)} seen, {len(todo)} waiting", file=sys.stderr, flush=True)
        for what, t in moves(s, mark):
            graph[s].append(t)
            if t == "END":
                ended = True
                if first_end: return seen, graph, ended
                continue
            if t not in seen:
                seen[t] = (s, what)
                todo.append(t)
    return seen, graph, ended


def finishable(graph):
    """The states from which the end is reached."""
    back = {}
    for s, ts in graph.items():
        for t in ts: back.setdefault(t, []).append(s)
    good = set()
    todo = ["END"]
    while todo:
        t = todo.pop()
        for s in back.get(t, ()):
            if s not in good:
                good.add(s)
                todo.append(s)
    return good


def way(seen, last):
    steps = []
    s = last
    while seen.get(s):
        s, what = seen[s]
        steps.append(what)
    return steps[::-1]


def check():
    """The lines the build prints; raises SystemExit when one does not hold."""
    lines, bad = [], []
    seen, graph, ended = search()
    good = finishable(graph)
    lost = [s for s in graph if s not in good]
    lines.append(f"MAP26 model: {len(graph)} states reached from the start (the six doors, keys, the trap, the pen, the "
                 f"bars, 666, 667, the player's stretch), {sum(len(t) for t in graph.values())} moves")
    lines.append(f"  finished from every state reached: {not lost} ({len(good)} of {len(graph)})")
    if lost:
        bad.append(f"not finished from {len(lost)} states, e.g. {lost[0]} by {way(seen, lost[0])}")

    def every(name, test):
        wrong = [s for s in graph if not test(*unpack(s))]
        lines.append(f"  {name}: {not wrong}")
        if wrong: bad.append(f"{name}: not so in {len(wrong)} states, e.g. {wrong[0]} by {way(seen, wrong[0])}")

    every("no YELLOW without the red card", lambda r, d, k, f, m: d["YELLOW"] == HOMEPOS or "red" in k)
    every("no BLUE without the yellow card", lambda r, d, k, f, m: d["BLUE"] == HOMEPOS or "yellow" in k)
    every("no arena and no Circle without the blue card", lambda r, d, k, f, m: ("DA" not in r and "CR" not in r) or "blue" in k)
    every("the brass frame's half only after 667", lambda r, d, k, f, m: "NRE" not in r or "667" in f)
    every("the Citadel only with the red and the blue card", lambda r, d, k, f, m: "T" not in r or ("red" in k and "blue" in k))
    every("the arena only by the Citadel", lambda r, d, k, f, m: "DA" not in r or "T" in r
          or any(FRAMES.get(p) in ("DA", "DY") for p in d.values()))
    every("the blue armour room only with VIOLET", lambda r, d, k, f, m: "AR" not in r or d["VIOLET"] in FRAMES)
    every("VIOLET only after the switch", lambda r, d, k, f, m: d["VIOLET"] == HOMEPOS or "pen" in f)
    every("the pit only with the blue card", lambda r, d, k, f, m: "SP" not in r or "blue" in k)
    ends = [s for s, ts in graph.items() if "END" in ts]
    wrong = [s for s in ends if not (unpack(s)[1]["BLUE"] == "BRASS" and "667" in s[3])]
    lines.append(f"  the end only with BLUE in the brass frame and 667: {not wrong} ({len(ends)} states the end is a move from)")
    if wrong: bad.append(f"an end without BLUE in the brass frame or 667: {wrong[0]}")
    last = next((s for s in seen if s in graph and "END" in graph[s]), None)
    shortest = len(way(seen, last)) + 1 if last is not None else None
    del seen, graph, good

    # the free orders: searches that mark when C, K and the closet are first in the player's stretch, and the trap;
    # each stops at the first end it finds
    def marks(here):
        return frozenset(x for x, p in (("C", "CB"), ("K", "K"), ("CL", "CL")) if p in here)

    def order(name, test):
        _, g, ok = search(mark=marks, keep=test, first_end=True)
        lines.append(f"  {name}: {ok} ({len(g)} states gone on from to the first end)")
        if not ok: bad.append(f"{name}: no way to the end")
    order("free: RED's C before YELLOW's K", lambda s: "K" not in s[4] or "C" in s[4])
    order("free: YELLOW's K before RED's C", lambda s: "C" not in s[4] or "K" in s[4])
    order("free: the trap (red card) before the closet", lambda s: "CL" not in s[4] or "trap" in s[3])
    order("free: the closet by GREEN before the trap", lambda s: "trap" not in s[3] or "CL" in s[4])

    if shortest is None:
        bad.append("no end reached")
    else:
        lines.append(f"  the shortest way through: {shortest} moves")
    if bad:
        print("\n".join(lines))
        print("MAP26 model: NOT SO:\n  " + "\n  ".join(bad))
        raise SystemExit(1)
    return lines


if __name__ == "__main__":
    print("\n".join(check()))
    if sys.argv[1:] == ["way"]:
        seen, graph, _ = search()
        last = next(s for s in seen if s in graph and "END" in graph[s])
        for n, what in enumerate(way(seen, last) + ["through the brass frame: the end"], 1):
            print(f"  {n}. {what}")
