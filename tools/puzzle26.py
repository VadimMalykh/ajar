"""MAP26 "Any Door Will Do": the level as a model, and the check the build runs (PLAN.md, "MAP26 "Any Door Will Do": the
fifth version"; the versions before it: "... the fourth version, as decided", "The model", and the sections it names).
tools/map_anydoor.py builds the level, src/zscript/map26.zs is its code.

    python3 tools/puzzle26.py            the check, its lines (as the build prints them)
    python3 tools/puzzle26.py ways       the shortest ways, step by step: any; with no leaf; the Pair's

The build (tools/build.py) keeps the lines it printed beside the hash of this file, in build/puzzle26.json (not in
git), and prints the kept lines while this file is unchanged.

Places (PLACES): A (Underhalls' opening, the start, the red card), CL (the trap's closet with its bay, GREEN's far
side), AR (Underhalls' blue armour room, the secret, with its bay: VIOLET's far side), J1, H (the hub's floor) and what
is behind the hub's doors: aN (RED leans there), NE (the rocket launcher's hall, id's), aE (the tenants' room), SC (SE:
the corridor, id's, with frame 107) and SP (the pit), aSW, aW (YELLOW), NW (the room of the imps on the ledges, id's:
both TEAL leaves); S's is J1. D's arena (DA), its yard behind the 666 walls (DY) and the stair's top (DT, where BLUE
leans), C's box (CB, RED's far side), hall (CH), pen (CP) and the nook at the river's end (CN, The Crusher's secret:
VIOLET leans there), K (YELLOW's far side); the Circle of Death: CR (its ring, porch, nukage, the east court and yard,
the south: all but what its two key doors shut off), R36 (behind id's blue door, frame 108), ON (behind id's red door:
the north-west building, the north tunnel, the big hall, id's exit room); T (The Citadel: its yard, the castle, the
courtyard, the forecourt of its exit building); NR (the night room: BLUE's far side, the brass frame and frame 109).

On foot (foot()): A-J1 by the red door (red card), A-CL once the trap has sprung (the red card taken: the tag-1 closets
open); AR has no way on foot (it is left by VIOLET's far side alone, as K by YELLOW's); J1-H through S, H and what is
behind a gate through it (W wants the red card, NW the yellow, SE the blue), SC-SP (down into the pit; up by id's
teleporter), SP-CR by the first doorway (always), CR-R36 by id's blue door (the blue card, from either side), CR-ON by
id's red door (the red card), ON-T by the doorway at id's exit (always), T-DA by the doorway in the courtyard (always),
DA-DY once the mancubi are dead (666), DA-DT once the arachnotrons are (667), CB-CH always, CH-CP and CH-CN once the
switch is used (the pen open, the nook open; out of the nook by id's teleporter to the stairs). NR has no way on foot:
id's three bars are shut for good. id's traps behind NE (the door shuts behind; id's switch in the demons' closet opens
it) and NW (the platform goes down into the nukage; id's switch in the room raises it) are no way lost: each place is
both ways.

A gate with a door hung in it is not walked through from the hub to what is behind it (the door leads to the far side),
but from behind it is a plain Doom door, held open while the door hangs (map26.zs MODE=2, "...FromBehind"): the way to
the hub is one way then. A key gate (W, NW, SE) is Doom's key door that shuts again (the leash: doomlab.zs): it is
opened by the player with its key, from either side, a door hung in it or not, and its far side leads nowhere without
the key. The seven doors (one carried at a time) are at home, carried, or hung in a frame (FRAMES: the eight gates, A's
frame, C's two, D's three, 107 in SE's corridor, 108 in R36, 109 and the brass frame 190 in NR, 110 in The Citadel's
courtyard, 111 in its forecourt, 112 in the Circle's exit room, 113 in the Circle's east yard); every frame takes any
door. Hung, a colour joins its frame's place to its far side's place, both ways; the two leaves of the Pair (TEAL1,
TEAL2) join their two frames' places once both hang. In the brass frame BLUE is the way out. A door carried to a frame
that holds one is swapped for it (one move, as the game has it). The moves are: take a door (from home or from a frame
the player reaches), hang the carried one or swap it, pick up a card, use the switch (pen), kill the mancubi (666), then
the arachnotrons (667; behind the 666 walls). The end: BLUE hung in the brass frame, the player in the night room.

A state is one integer (pack()): the player's stretch (the places he reaches from where he is, by its number), the doors'
positions, the marks of an order's search, the cards and flags. Frames that are one another's equal are
merged (canon()): two frames are equal when their places are joined on foot, both ways, with the state's cards and flags
and every gate taken as hung (so that no later move parts them): a door in either can then be carried to the other, and
which of them holds it does not matter. A gate whose alcove still holds its door, a key gate whose card is not had, S,
SE and the brass frame stay apart. The two leaves are one another's equal as well.

The engine is new with the fifth version (integers, for a seventh door). Set to the fourth version's level it gives that
version's own numbers, 935973 states, 7527272 moves, 42657 states the end is a move from, 15 moves (2026-12-22), when
the player's stretch is kept as it was before equal frames were put in one order, as that model kept it. Here it is
taken after: the places it then forgets are only the empty ones behind the hub's gates (377364 states for the same
level, all finished, 15 moves).

The check (check(), the build stops when a line does not hold): every state reached from the start, and from each of
them the end is reached (nothing is lost); what holds in every state reached; what is forced (with a place's one way shut,
or a move left out, everything is searched and there is no end); what is free (a way to the end without it, each search
stopping at the first end it finds).
"""
import functools
import sys
from array import array
from collections import deque

PLACES = ["A", "CL", "AR", "J1", "H", "aN", "NE", "aE", "SC", "SP", "aSW", "aW", "NW", "DA", "DY", "DT", "CB", "CH",
          "CP", "CN", "K", "CR", "R36", "ON", "T", "NR"]
PI = {p: n for n, p in enumerate(PLACES)}
GATES = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
BEHIND = dict(N="aN", NE="NE", E="aE", SE="SC", S="J1", SW="aSW", W="aW", NW="NW")
FRAMES = {g: "H" for g in GATES}
FRAMES.update(FA="A", C1="CH", C2="CH", DN="DA", DYN="DY", DYS="DY", PIT="SC", O108="R36", N109="NR", T110="T", T111="T",
              O112="ON", O113="CR", BRASS="NR")
FL = list(FRAMES)
FPLACE = [PI[FRAMES[f]] for f in FL]
BRASS = FL.index("BRASS")
DOORS = ["GREEN", "RED", "YELLOW", "BLUE", "VIOLET", "TEAL1", "TEAL2"]
LEAVES = ("TEAL1", "TEAL2")
COLOURS = ("GREEN", "RED", "YELLOW", "VIOLET")
FAR = dict(GREEN="CL", RED="CB", YELLOW="K", BLUE="NR", VIOLET="AR")
HOME = dict(GREEN="A", RED="aN", YELLOW="aW", BLUE="DT", VIOLET="CN", TEAL1="NW", TEAL2="NW")
GATE_KEY = dict(W="red", NW="yellow", SE="blue")
NW_HOMES = [c for c, d in enumerate(DOORS) if HOME[d] == "NW"]
FARBIT = [1 << PI[FAR[d]] if d in FAR else None for d in DOORS]
HOMEPOS, CARRIED = 30, 31                # a door's position: a frame's number (FL), or one of these
FLAGS = ["red", "yellow", "blue", "pen", "666", "667"]       # the three cards (the trap springs with the red one), and what is done
AT = dict(red="A", yellow="CP", blue="K", pen="CH")          # where
BIT = {f: 1 << n for n, f in enumerate(FLAGS)}
KEYBIT = [BIT[GATE_KEY[g]] if g in GATE_KEY else 0 for g in GATES]
ALL = (1 << len(FLAGS)) - 1
MARKS = ("CB", "K", "CL")                # an order's search: which of these the player has reached so far (3 bits)
END = -1
CUT = set()                              # ways taken out for a search ("SP-CR" ...)


def foot(hung, fl):
    """The ways on foot: (from, to, both ways). `hung`: the gates that hold a door, as bits (GATES' order)."""
    has = lambda k: fl & BIT[k]
    w = []
    if has("red"): w += [("A", "J1", 1), ("A", "CL", 1), ("CR", "ON", 1)]
    for n, g in enumerate(GATES):
        if g in GATE_KEY and not has(GATE_KEY[g]): continue
        w.append((BEHIND[g], "H", not hung >> n & 1))
    w += [("SC", "SP", 1), ("SP", "CR", 1), ("ON", "T", 1), ("T", "DA", 1), ("CB", "CH", 1)]
    if has("blue"): w.append(("CR", "R36", 1))
    if has("666"): w.append(("DA", "DY", 1))
    if has("667"): w.append(("DA", "DT", 1))
    if has("pen"): w += [("CH", "CP", 1), ("CH", "CN", 1)]
    return [x for x in w if f"{x[0]}-{x[1]}" not in CUT]


@functools.lru_cache(maxsize=None)
def foot_reach(hung, fl):
    """For each place the places reached from it on foot, as bits."""
    adj = [[] for _ in PLACES]
    for a, b, both in foot(hung, fl):
        adj[PI[a]].append(PI[b])
        if both: adj[PI[b]].append(PI[a])
    masks = []
    for p in range(len(PLACES)):
        m, todo = 1 << p, [p]
        while todo:
            for q in adj[todo.pop()]:
                if not m >> q & 1:
                    m |= 1 << q
                    todo.append(q)
        masks.append(m)
    return tuple(masks)


def reach(at, pos, fl):
    """The places reached from place number `at` on foot and through hung doors, as bits."""
    links, leaves, hung = [], [], 0                      # the hung doors' ways, each both ways: pairs of places, as bits
    for c, f in enumerate(pos):
        if f >= HOMEPOS: continue
        if f < len(GATES):
            hung |= 1 << f
            if KEYBIT[f] & ~fl: continue
        if FARBIT[c] is None:
            leaves.append(1 << FPLACE[f])
        elif not (f == BRASS and c == 3):                # BLUE there: the way out
            links.append(1 << FPLACE[f] | FARBIT[c])
    if len(leaves) == 2: links.append(leaves[0] | leaves[1])
    m = foot_reach(hung, fl)
    here, more = m[at], True
    while more:
        more = False
        for ends in links:
            if here & ends and here & ends != ends:
                for p in range(len(PLACES)):
                    if ends >> p & 1: here |= m[p]
                more = True
    return here


@functools.lru_cache(maxsize=None)
def groups(fl, n_home, y_home, nw_home):
    """For each frame: the frames that are its equals (see the module's text), itself among them, every gate taken as
    hung; None: it has none."""
    free = {"NE", "E", "SW"}                             # gates with nothing behind them that counts
    if not n_home: free.add("N")
    if not y_home and fl & BIT["red"]: free.add("W")
    if not nw_home and fl & BIT["yellow"]: free.add("NW")
    par = list(range(len(PLACES)))

    def find(p):
        while par[p] != p: p = par[p]
        return p
    for a, b, both in foot((1 << len(GATES)) - 1, fl):
        if both: par[find(PI[a])] = find(PI[b])
    by = {}
    for n, f in enumerate(FL):
        if f == "BRASS" or (f in GATES and f not in free): continue
        by.setdefault(find(FPLACE[n]), []).append(n)
    return [next((g for g in by.values() if n in g and len(g) > 1), None) for n in range(len(FL))]


def canon(pos, fl):
    """The doors' positions with those in equal frames put in one order, and the two leaves in one."""
    nw_home = any(pos[c] == HOMEPOS for c in NW_HOMES)
    g = groups(fl, pos[1] == HOMEPOS, pos[2] == HOMEPOS, nw_home)
    d, used = list(pos), {}
    for c, f in enumerate(pos):
        if f < HOMEPOS and g[f]:
            k = used.get(g[f][0], 0)                     # (a group by its first frame)
            used[g[f][0]] = k + 1
            d[c] = g[f][k]
    if HOME["TEAL1"] == HOME["TEAL2"] and d[5] > d[6]: d[5], d[6] = d[6], d[5]
    return tuple(d)


STRETCHES, NUMBER = [], {}               # the player's stretches met so far (places, as bits), and each one's number


def pack(at, pos, fl, marks=0):
    pos = canon(pos, fl)
    here = reach(at, pos, fl)
    s = NUMBER.get(here)
    if s is None:
        s = NUMBER[here] = len(STRETCHES)
        STRETCHES.append(here)
    for p in pos: s = s << 5 | p
    return (s << 3 | marks) << len(FLAGS) | fl


def unpack(s):
    """The places the player reaches (bits), the doors' positions, the flags, the marks."""
    fl = s & ALL
    s >>= len(FLAGS)
    marks = s & 7
    s >>= 3
    pos = []
    for _ in DOORS:
        pos.append(s & 31)
        s >>= 5
    return STRETCHES[s], tuple(pos[::-1]), fl, marks


def start():
    return pack(PI["A"], (HOMEPOS,) * len(DOORS), 0)


def moves(s, ban=(), mark=False):
    """(what, next state) for each move from state s; END when the level ends. `ban`: doors never taken, (frame, door)
    never hung, flags never had. `mark`: the marks are kept."""
    here, pos, fl, marks = unpack(s)
    if mark: marks |= sum(1 << n for n, p in enumerate(MARKS) if here >> PI[p] & 1)
    out = []
    if pos[3] == BRASS and here >> PI["NR"] & 1: out.append((("the end",), END))

    def put(p, *cs):
        d = list(pos)
        for c, v in cs: d[c] = v
        return pack(p, tuple(d), fl, marks)
    if CARRIED not in pos:
        for c, p in enumerate(pos):
            if DOORS[c] in ban: continue
            home = PI[HOME[DOORS[c]]]
            if p == HOMEPOS:
                if here >> home & 1: out.append((("take", c, PLACES[home]), put(home, (c, CARRIED))))
            elif here >> FPLACE[p] & 1:
                out.append((("take down", c, FL[p]), put(FPLACE[p], (c, CARRIED))))
    else:
        held = pos.index(CARRIED)
        for f, p in enumerate(FPLACE):
            if not here >> p & 1 or (FL[f], DOORS[held]) in ban: continue
            if f in pos:
                old = pos.index(f)
                out.append((("swap", held, FL[f], old), put(p, (held, f), (old, CARRIED))))
            else:
                out.append((("hang", held, FL[f]), put(p, (held, f))))

    def flag(k, p):
        if not fl & BIT[k] and k not in ban and here >> PI[p] & 1:
            out.append((("do", k), pack(PI[p], pos, fl | BIT[k], marks)))
    for k, p in AT.items(): flag(k, p)
    flag("666", "DA")
    if fl & BIT["666"]: flag("667", "DA")
    return out


SAY = {"red": "the red card (the trap)", "yellow": "the yellow card", "blue": "the blue card",
       "pen": "the crusher's switch: the pen opens", "666": "the mancubi killed: 666", "667": "the arachnotrons killed: 667"}


def say(w):
    if w[0] == "the end": return "through the brass frame: the end"
    if w[0] == "do": return SAY.get(w[1], w[1])
    if w[0] == "swap": return f"swap {DOORS[w[1]]} for {DOORS[w[3]]} in {w[2]}"
    return f"{w[0]} {DOORS[w[1]]} ({w[2]})"


def clear(cut=()):
    """Before a search: the ways it leaves out, and nothing kept from another set of ways."""
    for f in (foot_reach, groups): f.cache_clear()
    CUT.clear()
    CUT.update(cut)


def first_end(cut=(), ban=(), keep=None):
    """(the shortest way to the end as its steps, or None; the states seen). `cut`: ways shut; `ban`: moves left out;
    `keep`: a test of (marks, flags) a state must pass to be gone on from."""
    clear(cut)
    s0 = start()
    par, todo = {s0: END}, deque([s0])
    while todo:
        s = todo.popleft()
        if keep and not keep(unpack(s)[3], s & ALL): continue
        for w, t in moves(s, ban, bool(keep)):
            if t == END:
                steps = [say(w)]
                while par[s] != END:
                    p = par[s]
                    steps.append(say(next(w for w, t in moves(p, ban, bool(keep)) if t == s)))
                    s = p
                return steps[::-1], len(par)
            if t not in par:
                par[t] = s
                todo.append(t)
    return None, len(par)


def everything():
    """Every state reached: (the states in the order found, each one's first way in, the moves' two ends, the states the
    end is a move from)."""
    clear()
    s0 = start()
    num, states, par = {s0: 0}, array("q", [s0]), array("i", [-1])
    src, dst, ends, n = array("i"), array("i"), array("i"), 0
    while n < len(states):
        for _, t in moves(states[n]):
            if t == END:
                ends.append(n)
                continue
            k = num.get(t)
            if k is None:
                k = num[t] = len(states)
                states.append(t)
                par.append(n)
            src.append(n)
            dst.append(k)
        n += 1
        if n % 250000 == 0: print(f"  ... {n} states gone on from, {len(states)} seen", file=sys.stderr, flush=True)
    return states, par, src, dst, ends


def finishable(count, src, dst, ends):
    """A byte for each state: whether the end is reached from it."""
    off = array("i", bytes(4 * (count + 2)))
    for k in dst: off[k + 2] += 1
    for k in range(2, count + 2): off[k] += off[k - 1]
    rev = array("i", bytes(4 * len(src)))
    for a, b in zip(src, dst):
        rev[off[b + 1]] = a
        off[b + 1] += 1
    good, todo = bytearray(count), deque(ends)
    for k in ends: good[k] = 1
    while todo:
        k = todo.popleft()
        for j in range(off[k], off[k + 1]):
            if not good[rev[j]]:
                good[rev[j]] = 1
                todo.append(rev[j])
    return good


def way_to(states, par, k):
    """The steps by which state number k was first reached."""
    steps = []
    while par[k] >= 0:
        steps.append(say(next(w for w, t in moves(states[par[k]]) if t == states[k])))
        k = par[k]
    return steps[::-1]


# what holds in every state reached: (its line, the test of (the places reached, as a test of a name; the doors'
# positions by name; the flags, as a test of a name))
HOLDS = [
    ("no YELLOW without the red card", lambda r, d, k: d["YELLOW"] == HOMEPOS or k("red")),
    ("no leaf of the Pair without the yellow card", lambda r, d, k: d["TEAL1"] == d["TEAL2"] == HOMEPOS or k("yellow")),
    ("the pit only with the blue card", lambda r, d, k: not r("SP") or k("blue")),
    ("no arena and no Circle without the blue card", lambda r, d, k: not (r("DA") or r("CR")) or k("blue")),
    ("the Citadel only with the red and the blue card", lambda r, d, k: not r("T") or (k("red") and k("blue"))),
    ("the arena only by the Citadel", lambda r, d, k: not r("DA") or r("T")
        or any(p < HOMEPOS and FRAMES[FL[p]] in ("DA", "DY") for p in d.values())),
    ("the blue armour room only with VIOLET", lambda r, d, k: not r("AR") or d["VIOLET"] < HOMEPOS),
    ("VIOLET only after the switch", lambda r, d, k: d["VIOLET"] == HOMEPOS or k("pen")),
    ("BLUE and the stair's top only after 667", lambda r, d, k: (d["BLUE"] == HOMEPOS and not r("DT")) or k("667")),
]


def check():
    """The lines the build prints; raises SystemExit when one does not hold."""
    lines, bad = [], []

    def line(name, ok, more=""):
        lines.append(f"  {name}: {bool(ok)}{more}")
        if not ok: bad.append(name)
    states, par, src, dst, ends = everything()
    count = len(states)
    good = finishable(count, src, dst, ends)
    lines.append(f"MAP26 model: {count} states reached from the start (the seven doors, cards, the trap, the pen, 666, 667, "
                 f"the player's stretch), {len(src) + len(ends)} moves")
    line("finished from every state reached", all(good), f" ({sum(good)} of {count})")
    del src, dst
    if not all(good):
        bad.append(f"  e.g. stuck by {way_to(states, par, good.index(0))}")
    wrong = {}
    for n in range(count):
        mask, pos, fl, _ = unpack(states[n])
        d = dict(zip(DOORS, pos))
        for name, test in HOLDS:
            if name not in wrong and not test(lambda p: mask >> PI[p] & 1, d, lambda k: fl & BIT[k]): wrong[name] = n
    for name, _ in HOLDS:
        line(name, name not in wrong)
        if name in wrong: bad.append(f"  e.g. by {way_to(states, par, wrong[name])}")
    line("the night room entered only through BLUE or a door hung in it (no way on foot, whatever is had)",
         all((p == "NR") == bool(m >> PI["NR"] & 1) for p, m in zip(PLACES, foot_reach(0, ALL))))
    line("the end only with BLUE in the brass frame and 667",
         ends and all(states[k] & BIT["667"] and unpack(states[k])[1][3] == BRASS for k in ends),
         f" ({len(ends)} states the end is a move from)")
    shortest = len(way_to(states, par, ends[0])) + 1 if ends else 0
    del states, par, ends, good

    def forced(name, **out):
        steps, n = first_end(**out)
        line(f"forced: {name}", steps is None, f" (without: {n} states, all searched, no end)" if steps is None else f" (NOT: {steps})")

    def free(name, **out):
        steps, n = first_end(**out)
        line(f"free: {name}", steps, f" ({len(steps)} moves)" if steps else "")
    forced("the Circle of Death", cut=["SP-CR"])
    forced("The Citadel", cut=["ON-T"])
    forced("666", ban=["666"])
    forced("667", ban=["667"])
    # the Pair, The Crusher and the yellow card are not needed: GREEN stands in, or RED with GREEN in The Crusher's hall
    free("the Pair (a way with no leaf)", ban=LEAVES)
    free("The Crusher, the yellow card and the Pair (a way with none of them)", ban=LEAVES + ("RED", "pen", "yellow"))
    free("GREEN in the night room (RED there, no leaf)",
         ban=LEAVES + tuple((f, c) for f in ("N109", "BRASS") for c in COLOURS if c != "RED"))
    free("every colour in the night room (the Pair brings BLUE in)",
         ban=tuple((f, c) for f in ("N109", "BRASS") for c in COLOURS))
    c, k, cl = 1, 2, 4                   # MARKS' bits: RED's C, YELLOW's K, the closet
    free("RED's C before YELLOW's K", keep=lambda m, fl: not m & k or m & c)
    free("YELLOW's K before RED's C", keep=lambda m, fl: not m & c or m & k)
    free("the trap (red card) before the closet", keep=lambda m, fl: not m & cl or fl & BIT["red"])
    free("the closet by GREEN before the trap", keep=lambda m, fl: not fl & BIT["red"] or m & cl)
    lines.append(f"  the shortest way through: {shortest} moves")
    if bad:
        print("\n".join(lines))
        print("MAP26 model: NOT SO:\n  " + "\n  ".join(bad))
        raise SystemExit(1)
    return lines


if __name__ == "__main__":
    if sys.argv[1:] == ["ways"]:
        for name, ban in (("the shortest way", ()), ("with no leaf", LEAVES), ("the Pair's (no colour hung in the night room)",
                          tuple((f, c) for f in ("N109", "BRASS") for c in COLOURS))):
            print(name)
            for n, what in enumerate(first_end(ban=ban)[0], 1): print(f"  {n}. {what}")
    else:
        print("\n".join(check()))
