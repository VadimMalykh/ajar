"""MAP26 "Any Door Will Do": the level as a model, and the check the build runs (PLAN.md, "MAP26 "Any Door Will Do":
the first version, as decided", "The model", "... the second version, as decided", "The model", and "... the third
version, as decided", "The model"; tools/map_anydoor.py builds the level, src/zscript/map26.zs is its code).

    python3 tools/puzzle26.py            the check, its lines (as the build prints them)
    python3 tools/puzzle26.py way        ... and one shortest way through, step by step

Places (PLACES): A (Underhalls' opening, the start, the red card), CL (the trap's closet with its bay, GREEN's far
side), AR (Underhalls' blue armour room, the secret, with its bay: VIOLET's far side), J1, H (the hub's floor) and what
is behind the hub's doors: aN (RED leans there), NE (the rocket launcher's hall, id's), aE (the tenants' room), SC (SE:
the corridor, id's, with frame 107) and SP (the pit), aSW, aW (YELLOW), NW (the room of the imps on the ledges, id's:
BLUE in the red skull's niche); S's is J1. D's arena (DA), its yard behind the 666 walls (DY) and the stair's top
(DT), C's box (CB, RED's far side), hall (CH), pen (CP) and the nook at the river's end (CN, The Crusher's secret:
VIOLET leans there), K (YELLOW's far side); the third version's: the Circle of Death (CR: its ring, porch and nukage),
the room behind its blue door (R36, frame 108), the night room (NR, BLUE's far side and the brass frame) and its
vestibule (VS). On foot (walks()): A-J1 by the red door (red card),
A-CL once the trap has sprung (the red card taken: the tag-1 closets open), AR to A only (id's ledge down to the yard,
id's teleporter to the start; the door from the red card's building is a slit), J1-H through S, H and what is behind a
gate through it (W wants the red card, NW the yellow, SE the blue), SC-SP (down into the pit; up by id's teleporter),
SP-CR by the first doorway (always), CR-R36 by id's blue door (the blue card, from either side), R36-DA by the second
doorway (always), DA-DY once the mancubi are dead (666), DA-DT once the arachnotrons are (667), DT-VS by the third
doorway (always), VS-NR by the door between them once the stair has risen (667: map26.zs opens it), CB-CH always,
CH-CP and CH-CN once the switch is used (the pen open, the nook open; out of the nook by id's teleporter to the
stairs). id's traps behind NE (the door shuts behind; id's switch in the demons' closet opens it) and NW (the
platform goes down into the nukage; id's switch in the room raises it) are no way lost: each place is both ways.

A gate with a door hung in it is not walked through from the hub to what is behind it (the door leads to the far side),
but from behind it is a plain Doom door, held open while the door hangs (the Doom door lab: "plainFromBehind"; MAP26:
map26.zs MODE=2, "...FromBehind"): the way to the hub is one way then (one way ways: walks() gives pairs (from, to,
both)). A key gate (W, NW, SE) is Doom's key door that shuts again (the leash, the second version: doomlab.zs): it is
opened by the player with its key, from either side, a door hung in it or not, and its far side leads nowhere without
the key. The five doors (one carried at a time) are at home, carried, or hung in a frame (FRAMES: the eight gates,
A's frame, C's two, D's three, frame 107 in SE's corridor, frame 108 in R36, the brass frame in NR, which takes BLUE
only). Hung, a
door joins its frame's place to its far side's place, both ways. What the player reaches from his place on
foot and through hung doors is his stretch (comp()); the moves are: take a door (from home or from a frame
there), hang the carried one, pick up a key there, use the switch (pen), kill the mancubi (666), then the arachnotrons
(667; they are behind the 666 walls). The end: BLUE hung in the brass frame, the player in NR.

The check (check(), the build stops when a line does not hold): every state reached from the start, and from each of
them the end is reached (nothing is lost: a door hung anywhere can be fetched again); the forced orders hold in every
state reached (no YELLOW moved without the red card, no BLUE without the yellow, no arena and no Circle without the
blue, the night room's door only after 667, no way from the night room into the arena before 667, no end without BLUE
and 667); the free orders: the end is reached both ways (C before K and K before C, which is RED before
or after YELLOW; the trap before the closet, and the closet by GREEN before the trap).
"""
import functools
import sys
from collections import deque

PLACES = ["A", "CL", "AR", "J1", "H", "aN", "NE", "aE", "SC", "SP", "aSW", "aW", "NW", "DA", "DY", "DT", "CB", "CH",
          "CP", "CN", "K", "CR", "R36", "VS", "NR"]
GATES = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
BEHIND = dict(N="aN", NE="NE", E="aE", SE="SC", S="J1", SW="aSW", W="aW", NW="NW")
FRAMES = {g: "H" for g in GATES}
FRAMES.update(FA="A", C1="CH", C2="CH", DN="DA", DYN="DY", DYS="DY", PIT="SC", O108="R36", BRASS="NR")
FRAME_LIST = list(FRAMES)
DOORS = ["GREEN", "RED", "YELLOW", "BLUE", "VIOLET"]
FAR = dict(GREEN="CL", RED="CB", YELLOW="K", BLUE="NR", VIOLET="AR")
HOME = dict(GREEN="A", RED="aN", YELLOW="aW", BLUE="NW", VIOLET="CN")
KEYS = dict(red="A", yellow="CP", blue="K")
GATE_KEY = dict(W="red", NW="yellow", SE="blue")
# frames that are one another's equal in the model (the same place, nothing behind them that counts): a state with
# doors in them is kept in one order only (behind NE, E and SW: id's launcher's hall, the tenants, supplies, nothing
# the model has)
SAME = [("NE", "E", "SW"), ("C1", "C2"), ("DYN", "DYS")]

HOMEPOS, CARRIED = "home", "carried"


def walks(doors, keys, flags, through_blue=True):
    """The ways on foot and through hung doors: (from, to, both ways). `through_blue` False: without the way BLUE hung
    makes to its far side (the night room's other ways alone)."""
    hung = {pos: c for c, pos in doors.items() if pos not in (HOMEPOS, CARRIED)}
    w = []
    if "red" in keys: w.append(("A", "J1"))
    if "trap" in flags: w.append(("A", "CL"))
    w.append(("AR", "A", False))
    for g in GATES:
        if g in GATE_KEY and GATE_KEY[g] not in keys: continue
        w.append((BEHIND[g], "H", g not in hung))
    w.append(("SC", "SP"))
    w.append(("SP", "CR"))
    if "blue" in keys: w.append(("CR", "R36"))
    w.append(("R36", "DA"))
    if "666" in flags: w.append(("DA", "DY"))
    if "667" in flags: w.append(("DA", "DT"))
    w.append(("DT", "VS"))
    if "667" in flags: w.append(("VS", "NR"))
    w.append(("CB", "CH"))
    if "pen" in flags: w.append(("CH", "CP"))
    if "pen" in flags: w.append(("CH", "CN"))
    for f, c in hung.items():
        if f == "BRASS": continue           # the way out: through it the level ends
        if f in GATE_KEY and GATE_KEY[f] not in keys: continue
        if c == "BLUE" and not through_blue: continue
        w.append((FRAMES[f], FAR[c]))
    return w


def comp(at, doors, keys, flags):
    """The places the player reaches from `at` on foot and through hung doors."""
    return _comp(at, tuple(doors[c] for c in DOORS), frozenset(keys), frozenset(flags))


@functools.lru_cache(maxsize=None)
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


def canon(doors, keys):
    """The doors' places with equal frames put in one order. A gate whose alcove's door is gone (and whose key is
    had) is the equal of NE, E and SW."""
    d = dict(doors)
    gates = ["NE", "E", "SW"]
    if d["RED"] != HOMEPOS: gates.insert(0, "N")
    if d["YELLOW"] != HOMEPOS and "red" in keys: gates.append("W")
    if d["BLUE"] != HOMEPOS and "yellow" in keys: gates.append("NW")
    for group in [tuple(gates)] + SAME[1:]:
        held = sorted((c for c in DOORS if d[c] in group), key=DOORS.index)
        for c, f in zip(held, group):
            d[c] = f
    return tuple(d[c] for c in DOORS)


def state(at, doors, keys, flags, marks=frozenset()):
    """A state: where the player is, as the places he reaches from there (two places from which the same are reached
    are reached from each other), the doors, keys, flags (and marks, for the searches of an order)."""
    keys = frozenset(keys)
    return (comp(at, doors, keys, flags), canon(doors, keys), keys, frozenset(flags), marks)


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

    if doors["BLUE"] == "BRASS" and "NR" in here:
        out.append(("through the brass frame: the end", "END"))
    for c in DOORS:
        pos = doors[c]
        if carried: break
        if pos == HOMEPOS and HOME[c] in here:
            go(f"take {c} from its place ({HOME[c]})", HOME[c], {**doors, c: CARRIED})
        elif pos in FRAMES and FRAMES[pos] in here:
            go(f"take {c} down from {pos}", FRAMES[pos], {**doors, c: CARRIED})
    if carried:
        taken = {p for p in doors.values()}
        for f in FRAME_LIST:
            if f in taken or FRAMES[f] not in here: continue
            if f == "BRASS" and carried != "BLUE": continue
            go(f"hang {carried} in {f}", FRAMES[f], {**doors, carried: f})
    for k, p in KEYS.items():
        if k not in keys and p in here:
            go(f"the {k} card", p, doors, keys | {k}, flags | ({"trap"} if k == "red" else set()))
    if "pen" not in flags and "CH" in here: go("the crusher's switch: the pen opens", "CH", doors, keys, flags | {"pen"})
    if "666" not in flags and "DA" in here: go("the mancubi killed: 666", "DA", doors, keys, flags | {"666"})
    if "667" not in flags and "666" in flags and "DA" in here: go("the arachnotrons killed: 667", "DA", doors, keys, flags | {"667"})
    return out


def search(start=START, mark=None, keep=None):
    """Every state reached (keep: a test a state must pass to be gone on from); its moves; whether the end is."""
    seen = {start: None}
    graph = {}
    todo = deque([start])
    ended = False
    while todo:
        s = todo.popleft()
        if keep and not keep(s): continue
        graph[s] = []
        for what, t in moves(s, mark):
            if t == "END":
                ended = True
                graph[s].append(t)
                continue
            graph[s].append(t)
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
    lines.append(f"MAP26 model: {len(graph)} states reached from the start (the five doors, keys, the trap, the pen, 666, "
                 f"667, the player's stretch), {sum(len(t) for t in graph.values())} moves")
    lines.append(f"  finished from every state reached: {not lost} ({len(good)} of {len(graph)})")
    if lost: bad.append(f"not finished from {len(lost)} states, e.g. {lost[0]}")

    def every(name, test):
        wrong = [s for s in graph if not test(*unpack(s))]
        lines.append(f"  {name}: {not wrong}")
        if wrong: bad.append(f"{name}: not so in {len(wrong)} states, e.g. {wrong[0]} by {way(seen, wrong[0])}")

    def here(reach, doors, keys, flags):
        return reach
    every("no YELLOW without the red card", lambda r, d, k, f, m: d["YELLOW"] == HOMEPOS or "red" in k)
    every("no BLUE without the yellow card", lambda r, d, k, f, m: d["BLUE"] == HOMEPOS or "yellow" in k)
    every("no arena and no Circle without the blue card", lambda r, d, k, f, m: ("DA" not in r and "CR" not in r) or "blue" in k)
    every("the night room's door only after 667", lambda r, d, k, f, m: "VS" not in r or "667" in f)

    def from_night_room(d, k, f):
        """What is reached from the night room by its own ways (not back through BLUE's far side)."""
        adj = {}
        for a, b, *both in walks(d, k, f, through_blue=False):
            adj.setdefault(a, []).append(b)
            if not both or both[0]: adj.setdefault(b, []).append(a)
        seen, todo = {"NR"}, ["NR"]
        while todo:
            for q in adj.get(todo.pop(), ()):
                if q not in seen:
                    seen.add(q)
                    todo.append(q)
        return seen
    every("no way from the night room into the arena before 667",
          lambda r, d, k, f, m: "667" in f or "NR" not in r or "DA" not in from_night_room(d, k, f))
    every("the blue armour room only with VIOLET", lambda r, d, k, f, m: "AR" not in r or d["VIOLET"] in FRAMES)
    every("VIOLET only after the switch", lambda r, d, k, f, m: d["VIOLET"] == HOMEPOS or "pen" in f)
    every("the pit only with the blue card", lambda r, d, k, f, m: "SP" not in r or "blue" in k)
    ends = [s for s, ts in graph.items() if "END" in ts]
    wrong = [s for s in ends if not (unpack(s)[1]["BLUE"] == "BRASS" and "667" in s[3])]
    lines.append(f"  the end only with BLUE in the brass frame and 667: {not wrong} ({len(ends)} states the end is a move from)")
    if wrong: bad.append(f"an end without BLUE in the brass frame or 667: {wrong[0]}")

    # the free orders: searches that mark when C, K and the closet are first in the player's stretch, and the trap
    def marks(here):
        return frozenset(x for x, p in (("C", "CB"), ("K", "K"), ("CL", "CL")) if p in here)

    def order(name, test):
        _, g, _ = search(mark=marks, keep=lambda s: test(s))
        ok = any("END" in ts for ts in g.values())
        lines.append(f"  {name}: {ok} ({len(g)} states)")
        if not ok: bad.append(f"{name}: no way to the end")
    order("free: RED's C before YELLOW's K", lambda s: "K" not in s[4] or "C" in s[4])
    order("free: YELLOW's K before RED's C", lambda s: "C" not in s[4] or "K" in s[4])
    order("free: the trap (red card) before the closet", lambda s: "CL" not in s[4] or "trap" in s[3])
    order("free: the closet by GREEN before the trap", lambda s: "trap" not in s[3] or "CL" in s[4])

    # the shortest way through
    last = next(s for s in seen if s in graph and "END" in graph[s])
    lines.append(f"  the shortest way through: {len(way(seen, last)) + 1} moves")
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
