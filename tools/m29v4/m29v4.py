"""Throwaway model of MAP29's fourth version (task map29-v4). Not the level's proof: tools/solve.py is.
Moves are the game's: a door leaves the hands only into a frame that takes it, by a swap, or onto a stand.
Since 2026-12-24 its end is the built one (`end="now"`): the night room NOW over the shelter, reached by door 4 and NOW's
square by day, VIOLET's far side in it and the frame "wayout", where VIOLET is hung from inside; the Palace's brass frame
("cell") takes RED alone. `end="palace"`: the end as it was designed until 2026-12-23 (VIOLET into the Palace's brass
frame for RED, any door hangs there); suite() is of that design's choosing and keeps it.

usage: python3 m29v4.py [variant options as key=value]
"""
import sys
from collections import deque

RED, YELLOW, VIOLET = "RED", "YELLOW", "VIOLET"
ANY = (RED, YELLOW, VIOLET)


def build(gate=True, toggle=False, drop=(), no_pink=False, exit_empty=True, b_only=(YELLOW,), cell_only=(RED,), end="now",
          f109=True, wicket_day=False, p_twoway_day=False, service=True, back_exit_day=False, extra_stand=None,
          palace_day=False, night_door_day=False, brass_any=True, rest=True, win="hands", gate_what="both",
          b1="shop", lantern_doors=True, always=(), dawn=()):
    """The graph. `drop`: names of ways or things left out (for 'no solution without')."""
    N, D, A = "N", "D", "A"                     # when a way is there: night, day, always
    ways = [                                    # (name, from, to, when, squeeze)
        ("dock", "street", "shop", A, False), ("dock", "shop", "street", A, False),
        ("archway", "street", "roofs", N, False), ("archway", "roofs", "street", N, False),
        ("lantern", "roofs", "gallery", A, False), ("lantern stair", "gallery", "roofs", A, True),
        ("roof stair", "lobby", "roofs", A, True), ("roof stair", "roofs", "lobby", A, True),
        ("gallery gap", "gallery", "hall", A, False),
        ("wicket", "street", "hall", A if wicket_day else N, True), ("wicket", "hall", "street", A if wicket_day else N, True),
        ("hall gap", "hall", "lobby", A, False),
        ("night door", "lobby", "market", A if night_door_day else N, False),
        ("gangway", "lobby", "hall", D, False), ("gangway", "hall", "lobby", D, False),
        ("strongroom", "lobby", "vault", D, False), ("strongroom", "vault", "lobby", D, False),
        ("gateways", "street", "market", D, False), ("gateways", "market", "street", D, False),
        ("x3x2", "X3", "X2", A, False), ("x2x1", "X2", "X1", A, False),
        ("x3out", "X3", "street", A, False), ("x2out", "X2", "street", A, False), ("x1out", "X1", "street", A, False),
        ("palace front", "street", "palace", A if palace_day else N, False),
        ("palace front", "palace", "street", A if palace_day else N, False),
    ]
    if end == "now":                            # the fallen gate and door 4; the shelter's open doorway and its stair
        ways += [("door 4", "street", "now", D, False), ("door 4", "now", "street", D, False),
                 ("shelter", "now", "nightroom", A, False), ("shelter", "nightroom", "now", A, False)]
    if service:
        ways.append(("service stair", "lobby", "hall", A, True))
    if p_twoway_day:
        ways.append(("night door", "market", "lobby", D, False))
    if back_exit_day:
        ways.append(("back exit", "palace", "street", A, True))
    ways = [w for w in ways if w[0] not in drop]
    fixed = [] if no_pink or "PINK" in drop else [("market", "X3"), ("X3", "market")]       # PINK's old self in c
    # "cell" = the brass frame in the Palace's back room
    frames = {"b": ("palace", b_only), "cell": ("palace", (VIOLET,) if not brass_any else ANY if end == "palace" else cell_only)}
    if end == "now":
        frames["wayout"] = ("nightroom", ANY)   # (a plain brass frame, any door hangs there: VIOLET makes the way out)
    if f109:
        frames["109"] = ("X2", (YELLOW,))
    patterns = {"201": ("hall", RED), "204": ("X2", YELLOW)}
    patterns = {k: v for k, v in patterns.items() if k not in drop}
    stands = {"rest": "palace"} if rest else {}
    if extra_stand:
        stands["rest2"] = extra_stand
    far = {RED: "hall", YELLOW: "X2"}
    if end == "now":
        far[VIOLET] = "nightroom"               # (hung anywhere else it is a door as the others)
    ways = [(n, a, b, "A" if n in always else w, sq) for (n, a, b, w, sq) in ways]
    if not lantern_doors:
        ways = [(n, a, b, w, True if n == "lantern" else sq) for (n, a, b, w, sq) in ways]
    return dict(ways=ways, fixed=fixed, frames=frames, patterns=patterns, stands=stands, far=far, gate=gate,
                toggle=toggle, exit_empty=exit_empty, home="wayout" if end == "now" else "cell", win=win, gate_what=gate_what, b1=b1, dawn=dawn)


# state: (pos, time, hand, d1, d2, v, won)   d = (colour or None, where)   where: ("lean", region) ("hand",)
# ("frame", id) ("stand", id)
def start(g=None):
    return ("street", "N", None, (None, ("lean", g["b1"] if g else "shop")), (None, ("lean", "shop")), ("lean", "vault"), False)


def moves(g, s):
    pos, time, hand, d1, d2, v, won = s
    if won:
        return
    doors = {"B1": d1, "B2": d2}

    def colour(k):
        return VIOLET if k == "V" else doors[k][0]

    def where(k):
        return v if k == "V" else doors[k][1]

    def put(k, w, col=None, **ch):
        nd = dict(doors)
        nv = v
        if k == "V":
            nv = w
        else:
            nd[k] = (col if col is not None else nd[k][0], w)
        return (ch.get("pos", pos), ch.get("time", time), ch.get("hand", hand), nd["B1"], nd["B2"], nv, False)

    keys = ("B1", "B2", "V")
    hung = {where(k)[1]: k for k in keys if where(k)[0] == "frame"}
    stood = {where(k)[1]: k for k in keys if where(k)[0] == "stand"}
    # the morning comes by itself (no bench): under the open sky with both lines hung, nothing else happens first
    if g["dawn"] and time == "N" and pos in g["dawn"]:
        yb = hung.get("b") and colour(hung["b"]) == YELLOW
        rb = hung.get("cell") and colour(hung["cell"]) == RED
        if (yb and rb) if g["gate_what"] == "both" else yb:
            yield 0, "the morning comes", (pos, "D", hand, d1, d2, v, False)
            return
    # walking
    links = [(n, a, b, w, sq) for (n, a, b, w, sq) in g["ways"] if a == pos and (w == "A" or w == time)]
    for n, a, b, w, sq in links:
        if sq and hand:
            continue
        yield 0, f"{n} to {b}", (b, time, hand, d1, d2, v, False)
    for a, b in g["fixed"]:
        if a == pos:
            yield 0, f"PINK to {b}", (b, time, hand, d1, d2, v, False)
    for f, k in hung.items():
        c = colour(k)
        if c not in g["far"]:
            continue
        freg = g["frames"][f][0]
        home = g["far"][c]
        if freg == pos and home != pos:
            yield 0, f"through {c} to {home}", (home, time, hand, d1, d2, v, False)
        if home == pos and freg != pos:
            yield 0, f"through {c} to {freg}", (freg, time, hand, d1, d2, v, False)
    # the bench
    if pos == "street" and hand is None and not g["dawn"]:
        yb = hung.get("b") and colour(hung["b"]) == YELLOW
        rb = hung.get("cell") and colour(hung["cell"]) == RED
        ok = (not g["gate"]) or (yb and rb if g["gate_what"] == "both" else yb)
        if time == "N" and ok:
            yield 0, "wait for the morning", (pos, "D", hand, d1, d2, v, False)
        if time == "D" and g["toggle"]:
            yield 0, "wait for the night", (pos, "N", hand, d1, d2, v, False)
    # take a leaning door
    if hand is None:
        for k in keys:
            if where(k) == ("lean", pos):
                yield 1, f"take {k}", put(k, ("hand",), hand=k)
    # cut
    if hand in ("B1", "B2") and colour(hand) is None:
        used = {doors[k][0] for k in doors}
        for pid, (reg, col) in g["patterns"].items():
            if reg == pos and col not in used:
                yield 1, f"cut {hand} {col}", put(hand, ("hand",), col=col)
    # frames
    for f, (reg, only) in g["frames"].items():
        if reg != pos:
            continue
        there = hung.get(f)
        if hand and colour(hand) in only:
            if there is None:
                yield 1, f"hang {colour(hand)} in {f}", put(hand, ("frame", f), hand=None)
            else:
                s2 = put(hand, ("frame", f), hand=there)
                p2, t2, h2, e1, e2, v2, _ = s2
                dd = {"B1": e1, "B2": e2}
                if there == "V":
                    v2 = ("hand",)
                else:
                    dd[there] = (dd[there][0], ("hand",))
                yield 1, f"swap {colour(hand)} into {f}", (p2, t2, there, dd["B1"], dd["B2"], v2, False)
        if hand is None and there is not None:
            yield 1, f"unhinge {colour(there)} from {f}", put(there, ("hand",), hand=there)
    # stands
    for sid, reg in g["stands"].items():
        if reg != pos:
            continue
        there = stood.get(sid)
        if hand and there is None:
            yield 1, f"stand {colour(hand) or hand} on {sid}", put(hand, ("stand", sid), hand=None)
        elif hand is None and there is not None:
            yield 1, f"take {colour(there) or there} from {sid}", put(there, ("hand",), hand=there)
        elif hand and there is not None:
            s2 = put(hand, ("stand", sid), hand=there)
            p2, t2, h2, e1, e2, v2, _ = s2
            dd = {"B1": e1, "B2": e2}
            if there == "V":
                v2 = ("hand",)
            else:
                dd[there] = (dd[there][0], ("hand",))
            yield 1, f"swap onto {sid}", (p2, t2, there, dd["B1"], dd["B2"], v2, False)
    # the way home: VIOLET in the way out's frame, he in its room
    if hung.get(g["home"]) == "V" and pos == g["frames"][g["home"]][0]:
        if g["win"] == "hang" or g["win"] == "any" or hand is None:
            yield 0, "through VIOLET: the end", (pos, time, hand, d1, d2, v, True)


def explore(g):
    s0 = start(g)
    dist = {s0: 0}
    prev = {s0: None}
    dq = deque([s0])
    succ = {}
    while dq:
        s = dq.popleft()
        out = list(moves(g, s))
        succ[s] = [t for _, _, t in out]
        for c, name, t in out:
            nd = dist[s] + c
            if t not in dist or nd < dist[t]:
                dist[t] = nd
                prev[t] = (s, name, c)
                (dq.appendleft if c == 0 else dq.append)(t)
    return dist, prev, succ


def report(g, title, show=False):
    dist, prev, succ = explore(g)
    wins = [s for s in dist if s[6]]
    # states that can still win
    rev = {}
    for s, ts in succ.items():
        for t in ts:
            rev.setdefault(t, []).append(s)
    good = set(wins)
    dq = deque(wins)
    while dq:
        t = dq.popleft()
        for s in rev.get(t, ()):
            if s not in good:
                good.add(s)
                dq.append(s)
    stuck = [s for s in dist if s not in good]
    if not wins:
        print(f"{title}: NO SOLUTION ({len(dist)} states)")
        return None
    best = min(wins, key=lambda s: dist[s])
    ends = {}
    for s in wins:
        pos, time, hand, d1, d2, v, _ = s
        key = (time, hand, d1, d2, v)
        ends[key] = ends.get(key, 0) + 1
    print(f"{title}: solvable in {dist[best]} door actions, {len(dist)} states, {len(stuck)} stuck, {len(ends)} kinds of end")
    for key in sorted(ends, key=str):
        print("   end:", key)
    if stuck:
        first = min(stuck, key=lambda s: dist[s])
        print("   first stuck after", dist[first], "actions:", first)
        path = []
        s = first
        while prev[s]:
            s, name, c = prev[s]
            path.append(name)
        print("     ", "; ".join(reversed(path)))
    if show:
        path = []
        s = best
        while prev[s]:
            s, name, c = prev[s]
            path.append(("* " if c else "  ") + name)
        print("\n".join(reversed(path)))
    return dist[best], len(stuck), ends


def suite():
    for title, kw in [("P: no stand, he leaves as he is", dict(rest=False, win="any")),
                      ("Q: the rest, home for empty hands", dict(rest=True, win="hands")),
                      ("Q without the home rule", dict(rest=True, win="any")),
                      ("Q, brass takes VIOLET only", dict(rest=True, win="hands", brass_any=False)),
                      ("Q, the bench asks only YELLOW in b", dict(gate_what="yellow")),
                      ("Q, the wait free", dict(gate=False)),
                      ("Q, B1 leans in the hall, the lantern on foot only", dict(b1="hall", lantern_doors=False)),
                      ("Q, the cell's frame b takes any door", dict(b_only=ANY)),
                      ("Q, no frame 109", dict(f109=False)),
                      ]:
        report(build(end="palace", **kw), title, show=title.startswith("Q: "))
        print()
    for d in ["PINK", "201", "204", "archway", "dock", "lantern", "gallery gap", "hall gap", "night door", "gangway",
              "strongroom", "gateways", "x3x2", "palace front", "wicket", "service stair", "x1out", "x2out", "x3out",
              "lantern stair", "roof stair"]:
        report(build(end="palace", drop=(d,)), "Q without " + d)


if __name__ == "__main__":
    opts = {}
    for a in sys.argv[1:]:
        k, _, val = a.partition("=")
        opts[k] = eval(val)
    if opts.pop("suite", False):
        suite()
        sys.exit()
    show = opts.pop("show", False)
    report(build(**opts), "v4 " + str(opts), show=show)
