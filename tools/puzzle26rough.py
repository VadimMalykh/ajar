"""MAP26, the rough version with the Pair's two leaves loose (PLAN.md, "MAP26: the Pair's two leaves loose, rough"):
its model. A variant of tools/puzzle26.py, which stays the built level's; the build does not run this one. The first design had a skip and was not built; V2 is built rough, with three of V2F's five frames.

    pypy3 tools/puzzle26rough.py skips     the searches for the shortest way, and the ways that leave a part out
    pypy3 tools/puzzle26rough.py full      every state reached, and those from which the end is not
    pypy3 tools/puzzle26rough.py full V2   ... of a variant (VARIANTS); ways V2: its ways with and without the Pair

What differs from puzzle26.py: the night room is one place, NR (BLUE's far side, the brass frame and frame 109 in it);
TEAL is two leaves, TEAL1 at the arena's stair (DT) and TEAL2 in The Citadel (T), and a way only when both hang;
no skulls and no bars. The rest (places, ways, gates, the merging of equal frames) is puzzle26.py's. A state is one
integer: the player's place (the first of those from which the same places are reached), the doors, the keys, the flags.
"""
import functools
import sys
import time
from array import array
from collections import deque

PLACES = ["A", "CL", "AR", "J1", "H", "aN", "NE", "aE", "SC", "SP", "aSW", "aW", "NW", "DA", "DY", "DT", "CB", "CH",
          "CP", "CN", "K", "CR", "R36", "ON", "T", "NR"]
PI = {p: n for n, p in enumerate(PLACES)}
GATES = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
BEHIND = dict(N="aN", NE="NE", E="aE", SE="SC", S="J1", SW="aSW", W="aW", NW="NW")
FRAMES = {g: "H" for g in GATES}
FRAMES.update(FA="A", C1="CH", C2="CH", DN="DA", DYN="DY", DYS="DY", PIT="SC", O108="R36", N109="NR", BRASS="NR")
if "V2F" in sys.argv:                    # V2 with five frames more: The Citadel's three, the exit room's, the east court's
    FRAMES.update(TA="T", TB="T", TC="T", OD="ON", CE="CR")
FL = list(FRAMES)
FPLACE = [PI[FRAMES[f]] for f in FL]
DOORS = ["GREEN", "RED", "YELLOW", "BLUE", "VIOLET", "TEAL1", "TEAL2"]
FAR = dict(GREEN="CL", RED="CB", YELLOW="K", BLUE="NR", VIOLET="AR")
HOME = dict(GREEN="A", RED="aN", YELLOW="aW", BLUE="NW", VIOLET="CN", TEAL1="DT", TEAL2="T")
# V2F: V2 and five frames more (FRAMES). V2: BLUE at the arena's stair (after 667), both leaves where BLUE leaned; V2T: both leaves in The Citadel
VARIANTS = {"V2": dict(BLUE="DT", TEAL1="NW", TEAL2="NW"), "V2F": dict(BLUE="DT", TEAL1="NW", TEAL2="NW"), "V2T": dict(BLUE="DT", TEAL1="T", TEAL2="T")}
GATE_KEY = dict(W="red", NW="yellow", SE="blue")
BRASS = FL.index("BRASS")
HOMEPOS, CARRIED = 30, 31                # a door's position: a frame's number, or one of these
FLAGS = ["red", "yellow", "blue", "pen", "666", "667"]       # the trap springs with the red card
BIT = {f: 1 << n for n, f in enumerate(FLAGS)}
CUT = set()                              # ways taken out for a search ("SP-CR" ...)


def walks(hung, fl, links=True):
    """hung: {frame number: door number}. The ways (from, to, both ways)."""
    has = lambda k: fl & BIT[k]
    w = []
    if has("red"): w += [("A", "J1", 1), ("A", "CL", 1), ("CR", "ON", 1)]
    for g in GATES:
        if g in GATE_KEY and not has(GATE_KEY[g]): continue
        w.append((BEHIND[g], "H", FL.index(g) not in hung))
    w += [("SC", "SP", 1), ("SP", "CR", 1), ("ON", "T", 1), ("T", "DA", 1), ("CB", "CH", 1)]
    if has("blue"): w.append(("CR", "R36", 1))
    if has("666"): w.append(("DA", "DY", 1))
    if has("667"): w.append(("DA", "DT", 1))
    if has("pen"): w += [("CH", "CP", 1), ("CH", "CN", 1)]
    w = [x for x in w if f"{x[0]}-{x[1]}" not in CUT]
    if not links: return w
    leaves = []
    for f, c in hung.items():
        if FL[f] in GATE_KEY and not has(GATE_KEY[FL[f]]): continue
        c = DOORS[c]
        if c.startswith("TEAL"):
            leaves.append(FRAMES[FL[f]])
        elif not (f == BRASS and c == "BLUE"):               # BLUE there: the way out
            w.append((FRAMES[FL[f]], FAR[c], 1))
    if len(leaves) == 2: w.append((leaves[0], leaves[1], 1))
    return w


@functools.lru_cache(maxsize=400000)
def reach(pos, fl):
    """For each place: the places reached from it, as bits; and its first equal."""
    adj = [[] for _ in PLACES]
    for a, b, both in walks({p: c for c, p in enumerate(pos) if p < HOMEPOS}, fl):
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
    return tuple(masks), tuple(masks.index(m) for m in masks)


@functools.lru_cache(maxsize=None)
def groups(fl, n_home, y_home, nw_home):
    """The frames that are one another's equal (puzzle26.canon), every gate taken as hung."""
    free = {"NE", "E", "SW"}
    if not n_home: free.add("N")
    if not y_home and fl & BIT["red"]: free.add("W")
    if not nw_home and fl & BIT["yellow"]: free.add("NW")
    par = list(range(len(PLACES)))

    def find(p):
        while par[p] != p: p = par[p]
        return p
    for a, b, both in walks({FL.index(g): 0 for g in GATES}, fl, links=False):
        if both: par[find(PI[a])] = find(PI[b])
    by = {}
    for n, f in enumerate(FL):
        if f == "BRASS" or (f in GATES and f not in free): continue
        by.setdefault(find(FPLACE[n]), []).append(n)
    return [g for g in by.values() if len(g) > 1]


@functools.lru_cache(maxsize=400000)
def canon(pos, fl):
    d = list(pos)
    alike = HOME["TEAL1"] == HOME["TEAL2"]
    nw_home = any(d[c] == HOMEPOS and HOME[DOORS[c]] == "NW" for c in range(7))
    for _ in range(2):
        if (alike or HOMEPOS not in (d[5], d[6])) and d[5] > d[6]: d[5], d[6] = d[6], d[5]     # the leaves are alike
        for g in groups(fl, d[1] == HOMEPOS, d[2] == HOMEPOS, nw_home):
            for c, f in zip([c for c in range(7) if d[c] in g], g): d[c] = f
    return tuple(d)


def pack(at, pos, fl):
    pos = canon(pos, fl)
    s = reach(pos, fl)[1][at]
    for p in pos: s = s << 5 | p
    return s << 6 | fl


def unpack(s):
    fl = s & 63
    s >>= 6
    pos = []
    for _ in range(7):
        pos.append(s & 31)
        s >>= 5
    return s, tuple(pos[::-1]), fl


END = -1
START = None


def moves(s, ban=()):
    at, pos, fl = unpack(s)
    here = reach(pos, fl)[0][at]
    inn = lambda p: here >> PI[p] & 1
    out = []
    if pos[3] == BRASS and inn("NR"): out.append((("the end",), END))
    held = pos.index(CARRIED) if CARRIED in pos else None

    def put(p, *cs):
        d = list(pos)
        for c, v in cs: d[c] = v
        return pack(p, tuple(d), fl)
    if held is None:
        for c, p in enumerate(pos):
            if DOORS[c] in ban: continue
            if p == HOMEPOS:
                if inn(HOME[DOORS[c]]): out.append((("take", c, HOME[DOORS[c]]), put(PI[HOME[DOORS[c]]], (c, CARRIED))))
            elif here >> FPLACE[p] & 1:
                out.append((("take down", c, FL[p]), put(FPLACE[p], (c, CARRIED))))
    else:
        for f, p in enumerate(FPLACE):
            if not here >> p & 1 or (FL[f], DOORS[held]) in ban: continue
            if f in pos:
                old = pos.index(f)
                out.append((("swap", held, FL[f], old), put(p, (held, f), (old, CARRIED))))
            else:
                out.append((("hang", held, FL[f]), put(p, (held, f))))

    def flag(k, p):
        if not fl & BIT[k] and k not in ban and inn(p): out.append((("do", k), pack(PI[p], pos, fl | BIT[k])))
    flag("red", "A"); flag("yellow", "CP"); flag("blue", "K"); flag("pen", "CH"); flag("666", "DA")
    if fl & BIT["666"]: flag("667", "DA")
    return out


def say(w):
    if w[0] == "the end": return "through the brass frame: the end"
    if w[0] == "do": return {"red": "the red card (the trap)", "yellow": "the yellow card", "blue": "the blue card",
                             "pen": "the crusher's switch: the pen opens", "666": "the mancubi killed: 666",
                             "667": "the arachnotrons killed: 667"}[w[1]]
    if w[0] == "swap": return f"swap {DOORS[w[1]]} for {DOORS[w[3]]} in {w[2]}"
    return f"{w[0]} {DOORS[w[1]]} ({w[2]})"


def clear():
    reach.cache_clear(); groups.cache_clear(); canon.cache_clear()


def way(par, s, last=None):
    steps = [say(last)] if last else []
    while par[s] >= 0:
        p = par[s]
        steps.append(say(next(w for w, t in moves(p) if t == s)))
        s = p
    return steps[::-1]


def first_end(name, cut=(), ban=()):
    """The shortest way to the end with `cut` ways shut and `ban` left out; None: there is none (all searched)."""
    clear(); CUT.clear(); CUT.update(cut)
    t0 = time.time()
    s0 = pack(PI["A"], (HOMEPOS,) * 7, 0)
    par, todo = {s0: -1}, deque([s0])
    while todo:
        s = todo.popleft()
        for w, t in moves(s, ban):
            if t == END:
                steps = way(par, s, w)
                print(f"{name}: YES, {len(steps)} moves ({len(par)} states seen, {time.time() - t0:.0f} s)")
                for n, x in enumerate(steps, 1): print(f"    {n}. {x}")
                sys.stdout.flush()
                return steps
            if t not in par:
                par[t] = s
                todo.append(t)
    print(f"{name}: no ({len(par)} states, all searched, {time.time() - t0:.0f} s)", flush=True)


def where(pos):
    return ", ".join(f"{d} {'home' if p == HOMEPOS else 'carried' if p == CARRIED else FL[p]}" for d, p in zip(DOORS, pos))


def ways():
    """A variant's: what is forced; the ways with no leaf, by the colour that may hang in the night room; the Pair's."""
    colours, leaves = ("GREEN", "RED", "YELLOW", "VIOLET"), ["TEAL1", "TEAL2"]
    no = lambda cs: [(f, c) for f in ("N109", "BRASS") for c in cs]
    first_end("a way that never enters the Circle", cut=["SP-CR"])
    first_end("a way that never enters The Citadel", cut=["ON-T"])
    first_end("a way without 667", ban=["667"])
    first_end("a way with no leaf", ban=leaves)
    for c in colours:
        first_end(f"a way with no leaf, only {c} (and BLUE) hung in the night room", ban=leaves + no(set(colours) - {c}))
    first_end("a way in which only the Pair brings BLUE in (no other colour hung in the night room)", ban=no(colours))


def full():
    clear(); CUT.clear()
    t0 = time.time()
    s0 = pack(PI["A"], (HOMEPOS,) * 7, 0)
    num, states, par = {s0: 0}, array("q", [s0]), array("i", [-1])
    src, dst, ends, n = array("i"), array("i"), array("i"), 0
    while n < len(states):
        for w, t in moves(states[n]):
            if t == END:
                ends.append(n)
                continue
            k = num.get(t)
            if k is None:
                k = num[t] = len(states)
                states.append(t)
                par.append(n)
            src.append(n); dst.append(k)
        n += 1
        if n % 500000 == 0: print(f"  ... {n} gone on from, {len(states)} seen, {time.time() - t0:.0f} s", flush=True)
    N = len(states)
    print(f"states reached: {N}, moves {len(src) + len(ends)}, {time.time() - t0:.0f} s", flush=True)
    del num
    off = array("i", bytes(4 * (N + 2)))
    for k in dst: off[k + 2] += 1
    for k in range(2, N + 2): off[k] += off[k - 1]
    rev = array("i", bytes(4 * len(src)))
    for a, b in zip(src, dst):
        rev[off[b + 1]] = a
        off[b + 1] += 1
    good, todo = bytearray(N), deque(ends)
    for k in ends: good[k] = 1
    while todo:
        k = todo.popleft()
        for j in range(off[k], off[k + 1]):
            if not good[rev[j]]:
                good[rev[j]] = 1
                todo.append(rev[j])
    lost = [k for k in range(N) if not good[k]]
    steps, j = ["through the brass frame: the end"], ends[0]
    while par[j] >= 0:
        steps.append(say(next(w for w, t in moves(states[par[j]]) if t == states[j])))
        j = par[j]
    print(f"the shortest way through: {len(steps)} moves")
    for n, x in enumerate(steps[::-1], 1): print(f"    {n}. {x}")
    print(f"the end reached from every state: {not lost} ({N - len(lost)} of {N}; {len(lost)} stuck)")
    print(f"states the end is a move from: {len(ends)}; without 667 among them: "
          f"{sum(1 for k in ends if not states[k] & BIT['667'])}")
    for k in lost[:5]:
        steps, j = [], k
        while par[j] >= 0:
            steps.append(say(next(w for w, t in moves(states[par[j]]) if t == states[j])))
            j = par[j]
        at, pos, fl = unpack(states[k])
        print(f"  stuck after {len(steps)} moves, at {PLACES[at]}: " + "; ".join(steps[::-1]))
        print("    doors: " + where(pos) + "; reached: " + " ".join(
            p for p in PLACES if reach(pos, fl)[0][at] >> PI[p] & 1))
    kinds = {}
    for k in lost:
        at, pos, fl = unpack(states[k])
        kind = (PLACES[at], "BLUE " + where(pos).split("BLUE ")[1].split(",")[0])
        kinds[kind] = kinds.get(kind, 0) + 1
    for kind, n in sorted(kinds.items(), key=lambda x: -x[1])[:12]: print("  stuck, by place and BLUE:", n, *kind)
    print(f"done, {time.time() - t0:.0f} s", flush=True)


if __name__ == "__main__":
    if sys.argv[2:]: HOME.update(VARIANTS[sys.argv[2]])
    if sys.argv[1:2] == ["full"]:
        full()
    elif sys.argv[1:2] == ["ways"]:
        ways()
    else:
        first_end("the shortest way through")
        first_end("a way that never enters the Circle", cut=["SP-CR"])
        first_end("a way that never enters The Citadel", cut=["ON-T"])
        first_end("a way that never enters the arena", cut=["T-DA"])
        first_end("a way without 667", ban=["667"])
        first_end("a way without the arena's leaf", ban=["TEAL1"])
        first_end("a way without The Citadel's leaf", ban=["TEAL2"])
        # which door makes the skip: the same with one door never taken (all leaves left out)
        for c in ("GREEN", "RED", "YELLOW", "VIOLET"):
            first_end(f"a way that never enters the Circle, {c} never taken", cut=["SP-CR"], ban=[c])
        first_end("a way that never enters the Circle, GREEN never hung in the night room", cut=["SP-CR"],
                  ban=[("N109", "GREEN"), ("BRASS", "GREEN")])
    print("END OF RUN", flush=True)
