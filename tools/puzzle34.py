"""MAP34's rig, the model (PLAN.md, "The rig: six posts, a crew of four" and "The rig, as to be built (map RIG ...)";
the room is tools/map_rig.py, rig_room(); the rules src/zscript/crew.zs and rig.zs).

Places and walks. A self is a walk from N's START lever (NS: the first self, who comes into the room on N and throws
START there, at 0:00) or from F's START lever (FS: every later self, who comes out of the box into F and throws START
there, at 0:00; PLAN.md, "MAP34: the rig's minute waits for START"): nothing in the rig runs until START is thrown,
so a self's 0:00 is at a START lever, not where it came into the room or out of the box. It stands on posts for their whole time (on the spot at the post's first tic, there to
its last) and ends at a time door or at the way on W. A way is open in its window: a bridge or the stair from the
tic its lever is thrown plus the rise, a shutter while its plate's post is held; a walk is begun once the way is
open and must be over before it shuts. Times are seconds of the go's clock, walks seconds at a walk (8 a tic, 280 a
second); at a run (16 a tic) every walk takes half as long and the windows stay.

    python3 tools/puzzle34.py          # the model on the specification's walks (WALKS)

map_rig.py runs check() on the walks it measures from the built map, at a walk and at a run.
"""
import itertools

INF = float("inf")
RISE = 64 / 35                  # a cause's sectors move over 64 tics (then.zs MOVE_TICS): a bridge, the stair, the span
SHUT = 12 / 35                  # a shutter opens over 12 tics (shut.zs)

# the posts (the specification's table): place, first second, last second (the first tic after it), act (second, what)
POSTS = {
    "E": ("N", 3, 7, 5, "stair"),       # lever a: the stair from F to the north gallery rises
    "P1": ("P1", 12, 16, 14, "b2"),     # lever c: b2 rises (the far bridge)
    "P5": ("P5", 24, 30, 26, "b1"),     # lever b: b1 rises (before the player)
    "P4": ("P4", 28, 36, 32, "span"),   # lever d, THEN: the south gallery's middle span stands
    "P2": ("P2", 32, 50, None, "s"),    # holds the shutter s open
    "P3": ("P3", 54, 62, None, "x"),    # holds the booth's shutter x open
}
ORDER = ("E", "P1", "P5", "P4", "P2", "P3")     # by time (the crew board's rows)
# the name each post is shown by, on the crew board and on its plate, by what it works (the keys above are the design
# notes' labels, which nothing in the room carries: Vadim, 2026-12-09, "what E, P1, P2 ... means?"). b1, the bridge
# before the player, is BRIDGE 1; b2, the far one, BRIDGE 2
NAMES = {"E": "STAIR", "P1": "BRIDGE 2", "P5": "BRIDGE 1", "P4": "SPAN", "P2": "SHUTTER", "P3": "BOOTH DOOR"}
assert set(NAMES) == set(POSTS) and len(set(NAMES.values())) == len(NAMES)
LIMIT = 4

# the specification's walks, seconds at a walk. NS_N: from N's START lever to E's spot (N's walks are reckoned from
# E); FS_F: from F's START lever to F's reference point before time door 1 (until 2026-12-10 BOX_F, out of the box)
WALKS = {"NS_N": 1, "FS_F": 1, "F_P1": 3, "P1_cdN": 5, "cdN_Tm": 3, "Tm_cdS": 3, "Tm_P4": 1, "cdS_P5": 1, "P5_P3": 5,
         "P3_F": 1, "F_P2": 2, "P2_F": 2, "F_W": 3, "N_M": 3, "M_Q": 2, "Q_F": 3, "drop": 0.5}

# the ways: from, to, walk, window (None: always open), both ways
WAYS = [
    ("N", "M", "N_M", "b1", True),          # over b1
    ("M", "Q", "M_Q", "s", True),           # through s
    ("Q", "F", "Q_F", "b2", True),          # over b2
    ("NS", "N", "NS_N", None, False),       # the first self: from N's START lever to E's spot
    ("FS", "F", "FS_F", None, False),       # every later self: from F's START lever to F's reference point
    ("F", "P1", "F_P1", "stair", True),     # up the stair to its head, P1
    ("P1", "cdN", "P1_cdN", None, True),    # the north gallery
    ("cdN", "Tm", "cdN_Tm", None, True),    # through the clocked doorway cdN, THEN down the cross-walk to its middle
    ("Tm", "P4", "Tm_P4", None, True),      # the balcony, THEN
    ("Tm", "cdS", "Tm_cdS", None, True),    # on down the cross-walk, through cdS
    ("cdS", "P5", "cdS_P5", None, True),    # the south gallery, west
    ("P5", "P3", "P5_P3", "span", True),    # over the span, round the south-east corner
    ("P3", "F", "P3_F", None, False),       # the drop into F
    ("F", "P2", "F_P2", None, False),       # into the booth (the step down is one way)
    ("P2", "F", "P2_F", "x", False),        # out of the booth through x, up the steps
    ("F", "W", "F_W", None, True),          # the way on (it opens once every post is paid: an end)
    ("N", "PIT", "drop", None, False),      # a drop into the trenches and the gap (their time doors)
    ("M", "PIT", "drop", None, False),
    ("Q", "PIT", "drop", None, False),
    ("F", "PIT", "drop", None, False),
]
# where a time door is (a place in which one stands, or a step from it): the trenches, M, Q, F, the booth, the north
# gallery, THEN, both parts of the south gallery. N has none of its own (the trench's).
DOORS = {"PIT", "M", "Q", "F", "P2", "P1", "cdN", "Tm", "P4", "cdS", "P5", "P3"}
PLACES = sorted({w[0] for w in WAYS} | {w[1] for w in WAYS})


def windows(posts=POSTS):
    """Each window by the posts' acts: from the act plus the rise; a shutter while its post is held."""
    act = {p[4]: p for p in posts.values()}
    out = {}
    for what in ("stair", "b1", "b2", "span"):
        out[what] = (act[what][3] + RISE, INF)
    for what in ("s", "x"):
        _, a, b, _, _ = act[what]
        out[what] = (a + SHUT, b)
    return out


def earliest(start, t0, walks, win, closed=False):
    """The earliest arrival at every place from `start` at `t0` (waiting is allowed anywhere). `closed`: only the
    ways that are always open."""
    best = {start: t0}
    todo = [start]
    while todo:
        todo.sort(key=lambda p: -best[p])
        u = todo.pop()
        for a, b, w, key, both in WAYS:
            for x, y in ((a, b), (b, a)) if both else ((a, b),):
                if x != u:
                    continue
                if key and closed:
                    continue
                lo, hi = win[key] if key else (0, INF)
                t = max(best[u], lo) + walks[w]
                if t > hi:
                    continue
                if t < best.get(y, INF):
                    best[y] = t
                    todo.append(y)
    return best


def holdings(start, walks, posts=POSTS):
    """Every set of posts one self from `start` at 0:00 can hold, and still end at a time door or at W."""
    win = windows(posts)
    out = set()

    def go(place, t, held):
        e = earliest(place, t, walks, win)
        if any(p in e for p in DOORS | {"W"}):
            out.add(held)
        for name, (where, a, b, _, _) in posts.items():
            if name not in held and e.get(where, INF) <= a:
                go(where, b, held | {name})

    go(start, 0, frozenset())
    return out


def answers(walks, posts=POSTS, most=LIMIT):
    """The least number of selves that hold every post, and every way to do it with that number: (the first self's
    posts, the other selves' posts each), each post held by one self. The first self begins at N's START, every
    later one at F's."""
    first, box = holdings("NS", walks, posts), holdings("FS", walks, posts)
    allp = frozenset(posts)
    boxes = sorted((s for s in box if s), key=sorted)
    for k in range(0, most + 3):
        found = set()
        for f in first:
            for combo in itertools.combinations(boxes, k):
                if frozenset().union(f, *combo) == allp and len(f) + sum(map(len, combo)) == len(allp):
                    found.add((tuple(sorted(f)), tuple(sorted(tuple(sorted(c)) for c in combo))))
        if found:
            return k + 1, sorted(found), first, box
    return None, [], first, box


def largest(sets):
    return sorted({tuple(sorted(x)) for x in sets if not any(x < y for y in sets)})


def check(walks, posts=POSTS, say=print, name="the rig"):
    """The model on `walks` (seconds at a walk): asserts what PLAN.md asks of it. Returns its lines."""
    lines = []
    win = windows(posts)
    n, sols, first, box = answers(walks, posts)
    lines.append(f"{name}, at a walk: least number of selves {n}")
    lines.append(f"  the first self (from N's START) can hold at most: {largest(first)}")
    lines.append(f"  a later self (from F's START) can hold at most: {largest(box)}")
    for s in sols:
        lines.append(f"  answer: first self {s[0]}; from F's START {s[1]}")
    assert n == LIMIT, f"{name}: the least number of selves is {n}, not {LIMIT}"
    assert all(s[0] == ("E",) for s in sols), f"{name}: the first self holds more than E in an answer"
    assert not any({"P1", "P5"} <= set(c) for s in sols for c in (s[0],) + s[1]), f"{name}: one self on P1 and P5"
    lines.append("  the first self holds E alone in every answer; no answer has one self on P1 and P5")
    run = {k: v / 2 for k, v in walks.items()}
    nr, solr, firstr, boxr = answers(run, posts)
    lines.append(f"{name}, at a run: least number of selves {nr} ({len(solr)} answers; the first self can hold "
                 f"{largest(firstr)}, a later self {largest(boxr)})")
    assert nr == LIMIT, f"{name}: at a run the least number of selves is {nr}"
    for closed in (True, False):
        for p in PLACES:
            if p == "W":
                continue
            e = earliest(p, 0, walks, win, closed=closed)
            assert DOORS & set(e), f"{name}: no time door on foot from {p} ({'every way shut' if closed else 'open'})"
    lines.append("  every place reaches a time door on foot, with every bridge down and shutter shut and with all up")
    eb = earliest("FS", 0, walks, win)
    e_to = posts["E"][2]
    assert eb.get("N", INF) > e_to, f"{name}: from F's START N is reached at {eb.get('N'):.1f}s, before E's time is over"
    lines.append(f"  from F's START N is reached at {eb.get('N', INF):.1f}s at the earliest (E's time is over at {e_to}s); "
                 f"at a run {earliest('FS', 0, run, win).get('N', INF):.1f}s")
    for line in lines:
        say(line)
    return lines


if __name__ == "__main__":
    check(WALKS, name="the specification's walks")
