"""MAP21 "In the Long Run": the door puzzle as designed (PLAN.md, "Levels 21
to 30"), checked before any map is built. PUZZLE21 is the design as given;
the variant_* functions beside it are changes tried against its stuck
states, and frozen() is the test that each long cause is needed.

    python3 tools/puzzle21.py              PUZZLE21: solution, states, stuck, lost
    python3 tools/puzzle21.py all          that, then every variant and the tests
    python3 tools/puzzle21.py frozen variant_pocket_now_clock_only    some of them

Each takes a few minutes (PUZZLE21: two million states). The solution printed
has the solver's number of door actions; its steps are a tidy one of that
length (the fewest steps too), since setting a cause costs no action.

First round (2026-11-26), the graph now kept as OPEN_THEN: solvable in 9;
2656 stuck states, all one way: a plain door hung in 103 now while the
clocked door is carried down the drop into the pocket c1T, where it can hang
nowhere (1103's twin is full) and cannot go back up the squeeze.
pocket_now_clock_only removed them. And spineT was one region with all three
fixtures in it, so one hanging gave them all on foot.

Second round, PUZZLE21 now: then, each room is locked for the night (spineT
split in four rooms with no way between them), and the pocket's fix is in.
Solvable in 12 door actions, 1494528 states, 0 stuck, nothing lost; the
valve, belt, beam and vestibule each needed. Each of 102, 104 (c2T), 106 or
107, 110 and 111 is spare: left out alone, or 102, 104, 107, 110 and 111 all
together (SPARE), the answer is the same 12 actions, 0 stuck, nothing lost.

Regions NOW end in N (and the closets A, B, C), THEN in T; `exit` is the goal.

Frame ids: a then frame is its now twin + ajarthen.THEN_ID (20), as the map
and the lab have them (the two rounds above used + 1000; the numbers in
their text are those). BUILT is the graph as the map is built
(tools/map_longrun.py, its PUZZLE): frames 101, 103, 105, 106, 108 and 110
only, and so no c2T.
"""
import copy
import sys

import solve
from ajarmap import RED, BLUE, NAMES
from ajarthen import THEN_ID

CLOCK = 10                                      # the clocked door's key
NOW = (101, 102, 103, 104, 105, 106, 107, 108, 110, 111)     # the frames' now ids; then = now + THEN_ID

OPEN_THEN = dict(                              # the first round's graph, for the record
    start="hallN", goal="exit", names={**NAMES, CLOCK: "the clocked door"},
    frames={101: "hallN", 102: "hallN", 103: "spineN", 104: "spineN", 105: "spineN", 106: "spineN",
            107: "spineN", 108: "spineN", 110: "lobbyN", 111: "lobbyN",
            121: "hallT", 122: "hallT", 123: "c1T", 124: "spineT", 125: "spineT", 126: "spineT",
            127: "spineT", 128: "spineT", 130: "lobbyT", 131: "lobbyT"},
    twins={f: f + THEN_ID for f in NOW},
    only={101: CLOCK},                          # the machine's frame
    walk=[
        ("hallT", "c1T"),                                       # a drop: anything carried goes
        ("c1T", "hallT", "", "squeeze"), ("hallT", "c1T", "", "squeeze"),
        ("vestN", "hallN", "u"), ("hallN", "vestN", "u"),       # bolted from inside
        ("vestN", "spineN", "u"), ("spineN", "vestN", "u"),
        ("spineN", "vstoreN", "", None, {"valve": "shut"}), ("vstoreN", "spineN", "", None, {"valve": "shut"}),
        ("spineN", "vledgeN", "", None, {"valve": "open"}), ("vledgeN", "spineN", "", None, {"valve": "open"}),
        ("spineN", "bgalN", "", None, {"belt": "run"}), ("bgalN", "spineN"),       # up the heap; down is a drop
        ("spineN", "bcelN", "", None, {"belt": "stop"}), ("bcelN", "spineN", "", None, {"belt": "stop"}),
        ("spineN", "closetA", "", None, {"beam": "A"}), ("closetA", "spineN", "", None, {"beam": "A"}),
        ("spineN", "closetB", "", None, {"beam": "B"}), ("closetB", "spineN", "", None, {"beam": "B"}),
        ("spineN", "closetC", "", None, {"beam": "C"}), ("closetC", "spineN", "", None, {"beam": "C"}),
        ("hallT", "exit", "12", None, {"hung": (CLOCK, 101)}),
    ],
    causes=dict(
        valve=dict(states=("open", "shut"), start="open", at=["spineT"], via={105: "spineN"}),
        belt=dict(states=("stop", "run"), start="stop", at=["spineT"], via={108: "spineN"}),
        beam=dict(states=("off", "A", "B", "C"), start="C", at=["spineT"], via={106: "spineN", 107: "spineN"}),
    ),
    keys={"1": "lobbyT", "2": "vstoreN", "u": "vestN"},
    auto="u",                                   # the bolts are drawn on first arriving in the vestibule
    doors={
        CLOCK: dict(clock=True, frame=101),
        RED: dict(home="lobbyT", lean="bgalN"),
        BLUE: dict(home="vestN", lean="closetA"),
    },
)



def _second_round():
    """PUZZLE21: OPEN_THEN with each room then locked for the night, and the
    pocket's frame 103 the clocked door's alone (123 takes any door)."""
    q = copy.deepcopy(OPEN_THEN)
    rooms = {124: "c2T", 125: "vT", 128: "bT", 126: "oT", 127: "oT"}   # spineT, split
    q["frames"].update(rooms)
    q["only"] = {101: CLOCK, 103: CLOCK, 103 + THEN_ID: tuple(sorted(q["doors"]))}
    q["causes"]["valve"]["at"] = ["vT"]
    q["causes"]["belt"]["at"] = ["bT"]
    q["causes"]["beam"]["at"] = ["oT"]
    return q


PUZZLE21 = _second_round()


# -- variants: each the smallest change tried against a family of stuck states

def frozen(name, p=PUZZLE21):
    """The puzzle with one long cause fixed at its start state."""
    q = copy.deepcopy(p)
    cz = q["causes"][name]
    cz["states"] = (cz["start"],)
    return q


def without_vestibule(p=PUZZLE21):
    """No way into the vestibule's bolted doors at all (BLUE's far side
    still opens into it): is the vestibule stage skippable?"""
    q = copy.deepcopy(p)
    q["walk"] = [w for w in q["walk"] if "vestN" not in w[:2]]
    return q


VARIANTS = {}                                   # tried against PUZZLE21
RECORD = {}                                     # the first round's, against OPEN_THEN


def variant(f):
    VARIANTS[f.__name__] = f
    return f


def record(f):
    RECORD[f.__name__] = f
    return f


@variant
def variant_open_then():
    """The first round's graph (OPEN_THEN), for the record.

    spineT one region, every fixture in it; no pocket fix."""
    return copy.deepcopy(OPEN_THEN)


def without_frame(*fs, p=PUZZLE21):
    """p without the frames fs (now ids) and their twins: are they needed?"""
    q = copy.deepcopy(p)
    for f in fs:
        t = q["twins"].pop(f)
        for x in (f, t):
            q["frames"].pop(x)
            q["only"].pop(x, None)
    return q


SPARE = (102, 104, 107, 110, 111)               # each left out alone: still 12 actions, 0 stuck


def as_built(p=PUZZLE21):
    """The graph of the map as built (tools/map_longrun.py): without the
    spare frames 102, 104, 107 and 111 (110 is built: the lobby now, a
    secret), and the beam no longer set through 107."""
    q = without_frame(102, 104, 107, 111, p=p)
    for cz in q["causes"].values():
        cz["via"] = {f: r for f, r in cz["via"].items() if f in q["frames"]}
    q["complete"] = True                        # nothing may be lost for good: the build stops if it can be
    return q


BUILT = as_built()


def spatial(p=BUILT, booth=True, lobby_frame=True):
    """Colour doors join places, never times (Vadim, 2026-11-26): each far
    side is there at both times, and a door hung then leads to it then. RED's
    is the lobby (now lobbyN, then lobbyT); BLUE's is in the vestibule: now
    vestN; then, with `booth`, the porter's pass office (boothT, locked for
    the night: no way out of it but back), without it the vestibule then,
    which is open to the hall (hallT)."""
    q = copy.deepcopy(p)
    q["doors"][RED] = dict(home="lobbyN", home_then="lobbyT", lean="bgalN")
    q["doors"][BLUE] = dict(home="vestN", home_then="boothT" if booth else "hallT", lean="closetA")
    if not lobby_frame:
        q = without_frame(110, p=q)
    return q


def built_exit(p=None, lean="bcelN", second=None, brass_any=True):
    """The way out is built by the player (Vadim, 2026-11-26: "I also don't
    like that exit is ready again. Let's make me build it"), as MAP05 on
    (ajarmap.way_home). The night room behind the brass shutter then has
    GREEN's far side in its west end and an empty brass frame (HOME) in its
    east end; the machine running (keys 1 and 2, the clocked door in 101)
    holds the shutter open. Now, the same room behind Doom's stone is dead:
    GREEN's far side, no frame, no way but back. GREEN leans in `lean`.
    `brass_any`: the brass frame takes any door, only GREEN makes the way out
    (since 2026-12-10, PLAN.md, "The way out's brass frame takes any door");
    off, GREEN's alone, as until then."""
    from ajarmap import GREEN, HOME
    q = copy.deepcopy(p or spatial(FIRST_BUILT))
    q["walk"] = [w for w in q["walk"] if w[1] != "exit"]
    run = {"hung": (CLOCK, 101)}
    q["walk"] += [("hallT", "nightT", "12", None, run), ("nightT", "hallT", "12", None, run)]
    q["frames"][HOME] = "nightT"
    q["then_frames"] = (HOME,)
    if not brass_any:
        q["only"][HOME] = GREEN
    q["home_frame"] = HOME
    q["doors"][GREEN] = dict(home="nightN", home_then="nightT", lean=lean)
    q["only"][103 + THEN_ID] = tuple(sorted(q["doors"]))     # the pocket's frame then takes any door: GREEN too
    if second:                                  # a second frame in the corridor's first stretch (104) / the pocket (124)
        q["frames"][104], q["frames"][104 + THEN_ID] = "spineN", "c1T"
        q["twins"][104] = 104 + THEN_ID
        if second == "clock":                   # now the clocked door's alone, as 103
            q["only"][104], q["only"][104 + THEN_ID] = CLOCK, tuple(sorted(q["doors"]))
    return q




@record
def variant_pocket_clock_only(p=OPEN_THEN):
    """The pocket's frame (103, and so 1103) takes only the clocked door.

    Against the one family of stuck states: a plain door hung in 103 now
    fills that frame, so the clocked door brought down the drop into c1T
    can be hung nowhere there and cannot go back up the squeeze."""
    q = copy.deepcopy(p)
    q["only"] = {**q["only"], 103: CLOCK}
    return q


@record
def variant_pocket_now_clock_only(p=OPEN_THEN):
    """Only the now side of the pocket's frame (103) is the clocked door's.

    103 takes only the clocked door, 1103 (then, in the pocket) any door.
    variant_pocket_clock_only shuts in the pocket a plain door carried down
    the drop (it can hang nowhere there); here it hangs in 1103 and leads
    to its home. A plain door in 1103 does not shut the clocked door in
    either: it is carried through it, or swapped for it."""
    q = copy.deepcopy(p)
    q["only"] = {**q["only"], 103: CLOCK, 103 + THEN_ID: tuple(sorted(q["doors"]))}
    return q


@record
def variant_pocket_stair(p=OPEN_THEN):
    """The pocket c1T gets back up to the hall then on foot, door in hand.

    The other way to the same end: the squeeze c1T -> hallT made a plain
    way (a stair), so the clocked door is never shut in the pocket; the
    hall then always has 1101, which takes only the clocked door."""
    q = copy.deepcopy(p)
    q["walk"] = [w for w in q["walk"] if w[:2] not in (("c1T", "hallT"), ("hallT", "c1T"))]
    q["walk"] += [("hallT", "c1T"), ("c1T", "hallT")]
    return q


@record
def variant_shots_only(p=OPEN_THEN):
    """Not a fix: the fixtures can be set only by a shot through the door.

    The causes lose `at`: in spineT the player can no longer walk up to the
    valve, the belt and the beam, so each has to be shot from now through
    the clocked door hung in its own frame (105, 108, 106 or 107), as in
    the expected solution. With the pocket's fix (variant_pocket_now_clock_only)."""
    q = variant_pocket_now_clock_only(p)
    for cz in q["causes"].values():
        cz["at"] = []
    return q


# -- printing

def nm(p, c):
    return p.get("names", {}).get(c, c)


def describe(p, s):
    here, carried, locs, keys, _, _, _, _, cs, _ = s
    parts = [f"in {here}"]
    parts.append(f"holding {nm(p, carried)}" if carried is not None else "empty hands")
    tw = solve._twins(p)
    for c, loc in zip(sorted(p["doors"]), locs):
        if c == carried:
            continue
        if loc[0] == "frame":
            f = loc[1]
            where = f"{f}/{tw[f]}" if p["doors"][c].get("clock") else f"{f}"
            far = (f"{p['frames'][f]}<->{p['frames'][tw[f]]}" if p["doors"][c].get("clock")
                   else f"{p['frames'][f]}<->{solve._home(p, c, f)}")
            parts.append(f"{nm(p, c)} hung in {where} ({far})")
        else:
            parts.append(f"{nm(p, c)} leans in {loc[1]}")
    parts.append("keys " + ("".join(k for k in keys) or "none"))
    parts.append(", ".join(f"{n} {v}" for n, v in zip(sorted(p.get("causes", {})), cs)))
    return "; ".join(parts)


def tidy(p, targets):
    """{target: (steps, states)}: for each target state, a way there with the
    fewest door actions and, among those, the fewest steps (the solver's own
    shortest solution has the fewest actions but may wander at no cost).
    The target "won" is the first win found: any won state will do."""
    import heapq
    start = next(iter(solve.solve.plain[0]))     # the search's first state
    best, prev, todo, left = {start: (0, 0)}, {}, [((0, 0), 0, start)], set(targets)
    found = None
    n = 0
    while todo and left:
        d, _, s = heapq.heappop(todo)
        if best[s] < d:
            continue
        left.discard(s)
        if solve._won(p, s):
            if "won" in left:
                left.discard("won")
                found = s
            if s not in targets:
                continue
        for cost, what, m in solve._moves(p, s):
            e = (d[0] + cost, d[1] + 1)
            if m not in best or e < best[m]:
                best[m] = e
                prev[m] = (s, what)
                n += 1
                heapq.heappush(todo, (e, n, m))
    out = {}
    for t in targets:
        if t == "won":
            t = found
        steps, s = [], t
        while s in prev:
            s, what = prev[s]
            steps.append(what)
        out["won" if t is found else t] = (steps[::-1], [t] + [x for x in _back(prev, t)])
    return out


def _back(prev, s):
    while s in prev:
        s = prev[s][0]
        yield s


def family(p, s):
    """What a stuck state is, roughly: what fills the pocket's frame now
    (103) and then (123), and where the clocked door is."""
    where = dict(zip(sorted(p["doors"]), s[2]))
    hung = solve._hung(p, where)
    clock = next(c for c in p["doors"] if p["doors"][c].get("clock"))
    plain = lambda f: nm(p, hung[f]) if f in hung and hung[f] != clock else "-"
    loc = where[clock]
    at = (f"carried, player in {s[0]}" if loc == ("carried",) else
          f"hung in {loc[1]}/{loc[1] + THEN_ID}" if loc[0] == "frame" else f"leans in {loc[1]}")
    return f"103: {plain(103)}, {103 + THEN_ID}: {plain(103 + THEN_ID)}, the clocked door {at}"


def stages(p, steps_states):
    """Which of the five stages a run of states goes through."""
    seen = {s[0] for s in steps_states}
    keys = set().union(*(set(s[3]) for s in steps_states))
    out = []
    out.append("cellar" if "vstoreN" in seen else "NO cellar")
    out.append("belt" if "bgalN" in seen else "NO belt")
    out.append("beam" if {"closetA", "closetB", "closetC"} & seen else "NO beam")
    out.append("lobby" if "lobbyT" in seen else "NO lobby")
    if "nightN" in seen:
        out.append("the dead night room")
    out.append("vestibule" if "u" in keys else "NO vestibule")
    return out


def report(p, title, examples=10, quiet=False, lose=True):
    """Solves p and prints: the solution (the solver's length; the steps of
    a tidy one of the same length), states, stuck states by family with an
    example of each, nearest first, and what lost() says."""
    from collections import defaultdict
    actions, steps, seen, stuck = solve.solve(p)
    dist_plain, _ = solve.solve.plain
    print(f"== {title}: " + (f"solvable in {actions} door actions" if actions is not None else "NO SOLUTION")
          + f", {seen} states, {len(stuck)} stuck", flush=True)
    if actions is None:
        return actions, seen, stuck
    fams = defaultdict(list)
    for s in stuck:
        fams[family(p, s)].append(s)
    eg = {f: min(ss, key=lambda s: (dist_plain.get(s, 10 ** 6), repr(s))) for f, ss in fams.items()}
    order = sorted(fams, key=lambda f: (dist_plain.get(eg[f], 10 ** 6), f))[:examples]
    ways = tidy(p, ["won"] + [eg[f] for f in order if eg[f] in dist_plain])
    best = "won"
    if not quiet:
        for st in ways[best][0]:
            print("    " + st)
    print("    stages: " + ", ".join(stages(p, ways[best][1])))
    if lose:
        gone = solve.lost(p)
        print(f"    can be lost for good: {', '.join(w for w, _ in gone) or 'nothing'}"
              + (" (every stuck state loses them)" if stuck else ""))
    if stuck:
        print(f"    {len(fams)} families of stuck states; the {len(order)} nearest, each with its nearest state:")
        for f in order:
            s = eg[f]
            print(f"      {f}: {len(fams[f])} states")
            print(f"        e.g. [{dist_plain.get(s)} actions] {describe(p, s)}")
            if s in ways:
                print("        by: " + "; ".join(ways[s][0]))
    sys.stdout.flush()
    return actions, seen, stuck


FIRST_BUILT = BUILT                             # the first playable version: a far side in one time only
SPATIAL = spatial()                             # colour doors by time: 13 door actions, 150165 states, 0 stuck,
                                                # nothing lost; without the booth 33360 stuck and the vestibule can
                                                # be skipped; without frame 110, 256 stuck
# ... and the way out built by the player: 16 door actions, 2657941 states, 0 stuck, nothing lost, each cause and
# the vestibule needed (about a quarter of an hour to solve). Without the second pocket frame (104/124) 1024
# stuck: two colour doors down in the pocket then, one in 123 and one in hand, and no way up with a door.
BUILT_ANY = built_exit(second="any", brass_any=False)    # (as built until 2026-11-28, the rule off)
BUILT_ANY["complete"] = True
# The two laws (2026-11-28; PLAN.md, "The two laws in MAP21, MAP22 and MAP24"): the old door rule on, and 104 NOW
# the clocked door's alone, as 103 (124 THEN any door's, as 123). With the rule alone (second="any") 192 stuck of
# 3,226,213 states: two colour doors down in the pocket THEN (one in 123, one in hand) while a third hangs NOW in
# 104, so 124 refuses the door in hand. Mended: 16 door actions, 2,377,061 states, 0 stuck, nothing lost.
# The brass frame takes any door since 2026-12-10 (tools/frame_survey.py; PLAN.md, "The way out's brass frame takes
# any door"): 16 door actions, 3,230,497 states, 0 stuck, nothing lost, the same parts needed as with GREEN's alone.
MACHINE_BUILT = built_exit(second="clock")       # (as built until 2026-12-23)
MACHINE_BUILT["old"] = True
MACHINE_BUILT["complete"] = True


def test_frame(p=MACHINE_BUILT):
    """The clocked door in a frame of its own (Vadim, 2026-12-23; PLAN.md, "MAP21: the forty-year door in a test
    frame, a rough version"). It hangs at the start in 102/122, the test frame on the hall's floor, the clocked
    door's alone at both times as the machine's frame was. The machine's frame (101/121) takes no door in this
    level: no frame here. The brass shutter onto the night room THEN goes up for good once keys 1 and 2 are turned
    at the key box beside it, in the hall THEN; the doors have nothing to do with it. The turning is a key of its
    own ("t"), taken on arriving at the box (`boxT`) with both keys."""
    q = without_frame(101, p=p)
    f, t = TEST_FRAME, TEST_FRAME + THEN_ID
    q["frames"][f], q["frames"][t] = "hallN", "hallT"
    q["twins"][f] = t
    q["only"][f] = CLOCK
    q["doors"][CLOCK]["frame"] = f
    q["walk"] = [w for w in q["walk"] if set(w[:2]) != {"hallT", "nightT"}]
    q["walk"] += [("hallT", "boxT", "12"), ("boxT", "hallT"), ("hallT", "nightT", "t"), ("nightT", "hallT", "t")]
    q["keys"]["t"] = "boxT"
    q["auto"] = "ut"
    assert not {101, 121} & (set(q["frames"]) | set(q["only"]) | set(q["twins"])), q
    return q


# The door in the test frame, the shutter by the keys alone (2026-12-23): 16 door actions, 4,299,141 states, 0 stuck,
# nothing lost; without a way in by the vestibule's bolted doors no solution.
TEST_FRAME = 102
BUILT = test_frame()


def main(args):
    """No argument: PUZZLE21. `all`: that, the causes frozen, the vestibule
    test, every frame left out in turn and every variant. Or name any of:
    puzzle, frozen, vestibule, frames, a frame left out (`no104`), the
    variants, and the first round's (RECORD)."""
    every = {"puzzle", "frozen", "vestibule", "frames", *VARIANTS}
    want = set(args) if args and "all" not in args else (every if args else {"puzzle"})
    if "frames" in want:
        want |= {f"no{f}" for f in NOW if f not in (101, 103)} | {"spare"}
    for name, q in (("spatial", lambda: spatial()), ("spatial_nobooth", lambda: spatial(booth=False)),
                    ("spatial_no110", lambda: spatial(lobby_frame=False))):
        if name in args:
            q = q()
            report(q, name, examples=6)
            for c in ("valve", "belt", "beam"):
                report(frozen(c, q), f"{name}, the {c} frozen", examples=1, quiet=True, lose=False)
            report(without_vestibule(q), f"{name}, without a way in by the vestibule's bolted doors", examples=1,
                   quiet=True, lose=False)
    for a in args:
        if a.startswith("exit"):
            q = built_exit(second={"exit2": "any", "exit2c": "clock"}.get(a))
            report(q, a, examples=6)
            for c in ("valve", "belt", "beam"):
                report(frozen(c, q), f"{a}, the {c} frozen", examples=1, quiet=True, lose=False)
            report(without_vestibule(q), f"{a}, without a way in by the vestibule's bolted doors", examples=1,
                   quiet=True, lose=False)
    if "puzzle" in want:
        report(PUZZLE21, "PUZZLE21 (MAP21 as designed)")
    if "frozen" in want:
        for name in ("valve", "belt", "beam"):
            report(frozen(name), f"PUZZLE21, the {name} frozen at {PUZZLE21['causes'][name]['start']}",
                   examples=2, quiet=True, lose=False)
    if "vestibule" in want:
        report(without_vestibule(), "PUZZLE21 without a way in by the vestibule's bolted doors", examples=2, lose=False)
    for f in NOW:
        if f"no{f}" in want:
            report(without_frame(f), f"PUZZLE21 without frame {f}/{f + THEN_ID}", examples=2, quiet=True)
    if "spare" in want:
        report(without_frame(*SPARE), f"PUZZLE21 without all of {', '.join(map(str, SPARE))} (and their twins)",
               examples=3)
        report(without_vestibule(without_frame(*SPARE)), "  that, without a way in by the vestibule's bolted doors",
               examples=1, quiet=True, lose=False)
        for c in ("valve", "belt", "beam"):
            report(frozen(c, without_frame(*SPARE)), f"  that, the {c} frozen", examples=1, quiet=True, lose=False)
    for name, f in {**VARIANTS, **RECORD}.items():
        if name not in want:
            continue
        print()
        q = f()
        report(q, f"{name}: {f.__doc__.strip().splitlines()[0]}", examples=5)
        for c in ("valve", "belt", "beam"):
            report(frozen(c, q), f"{name}, the {c} frozen", examples=1, quiet=True, lose=False)
        report(without_vestibule(q), f"{name}, without a way in by the vestibule's bolted doors",
               examples=1, quiet=True, lose=False)


if __name__ == "__main__":
    main(sys.argv[1:])
