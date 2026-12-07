"""MAP27 "Vacant Possession" on Refueling Base (Doom II's MAP10): the level as a model (PLAN.md, "MAP27: another
house, Refueling Base", the outline and its check; "MAP27 on Refueling Base: stage 1 as built (2026-12-05)"; the
second version's stage (a), the Flip and doorway 2 walled, 2026-12-07).

    python3 tools/puzzle27.py            the check, its lines (tools/build.py runs build_lines() every build: about ten
                                         seconds; the report's per-layout analyses below make up the rest of its two
                                         minutes)
    python3 tools/puzzle27.py way        ... and the shortest way out and the shortest secret way, step by step
    python3 tools/puzzle27.py report     the whole report of the design (lines 1 to 9: the layouts, the cards each
                                         needs, id's back passages open, what the rules make impossible)

Two times: the EVE (0) and AFTER (1). Places (the same at both times; tools/map_vacant.py's parts check proves the
house's parts on foot):
  W   the west (id's start, round hall, octagon, yard, cross-shaped hall, console room)
  ST  the store (yellow card AFTER)          HL  the south-east hall (blue card AFTER)
  XA  the exit's outer room                  XB  the exit's inner room (beyond the blue door 148)
  NR  the night room                         CV  the cyberdemon's cave (behind the blue door 174)
  CC  The Chasm's corridor                   CP  The Chasm's far platform
  FR  the found door's room (off CV: stage 2; the model keeps it, the level does not build it yet)

The second version, stage (a) (PLAN.md, "MAP27, the second version, stage (a): the Flip door, doorway 2 walled";
until then GREEN and PINK, N and E here, were two doors and doorway 2 was a frame: the old model is in git):
Four wide doors: F the Flip (its far side ST or HL, by its side), X (the exit's, D3's: XA), NIGHT (the night room's:
NR), CH (The Chasm's: CC). Doorways D1 and D3 in W (D3 asks the yellow card AFTER; id's doorway 2 is walled at both
times), the far doorway FAR on CP, the brass frame BRASS in NR. On the eve NIGHT hangs in D1; F leans in XA, X on CP,
CH in W (the study, the console room behind door 69; until 2026-12-07 in CV). The ten-year frame TF in W; G, the found
door's frame, in CV.

The Flip (hinge.zs, AjarHinge.FLIP; the flip lab's rule): hung, by a hang or a swap, it opens onto the side that is
next (FLIP_FIRST, the store, before its first hang) and the other side becomes next; taken down, nothing changes.
AFTER its old self opens onto the side it was left on (it is hung on the eve only, as every wide door). The side it
does not open onto is a wall at both times. A state carries the Flip's side `fl` (None: never hung; ST or HL).
"""
import sys
import heapq
from collections import deque

EVE, AFT = 0, 1
TNAME = {EVE: "EVE", AFT: "AFTER"}
WIDE = ["F", "X", "NIGHT", "CH"]
FAR = {"X": "XA", "NIGHT": "NR", "CH": "CC"}      # F: by its side (far_of)
LEAN = {"F": "XA", "X": "CP", "CH": "W"}           # CH: in the study (the console room, W), not the cave (2026-12-07)
DOORWAYS = {"D1": "W", "D3": "W", "BRASS": "NR", "FAR": "CP"}
DWORDER = ["D1", "D3", "FAR", "BRASS"]
LOCK = {"D3": "Y"}
HUNG0 = {"NIGHT": "D1"}
FLIP_FIRST = "ST"
TFRAMES = {"TF": "W", "G": "CV"}          # the ten-year frame (twin at W) and the found door's frame (as puzzle27.py)
FDPLACE, FDROOM = "CV", "FR"
START = ("W", AFT)
SWAPS = {1, 2, 3, 4}
PLACES = ["W", "ST", "HL", "XA", "XB", "NR", "CV", "CC", "CP", "FR"]

# switches
BACK = False                # id's two back passages ST-HL, HL-W at both times
ALLOWED = {"Y", "B"}        # cards that may be picked up (the others are withheld: "is the card needed")
NO_TIME = False             # no crossing of the ten-year door (AFTER-only analyses)
NO_WIDE = False             # no move of a wide door (the layout stands)
NO_MOVES = False            # no move of any door, no lever (the first walk)


OTHER = {"ST": "HL", "HL": "ST"}


def flip_next(fl):
    """the side the Flip opens onto when next hung"""
    return FLIP_FIRST if fl is None else OTHER[fl]


def far_of(d, fl):
    return fl if d == "F" else FAR[d]


def walks(t, flags):
    """(a, b, flag set on passing, label) for each plain way, one way each."""
    out = []

    def two(a, b, lab=""):
        out.append((a, b, None, lab)); out.append((b, a, None, lab))

    if t == EVE:
        two("W", "CV"); two("XA", "XB"); two("XB", "NR"); two("CC", "CP")
    else:
        two("XB", "NR"); two("CC", "CP", "ledges")
        out.append(("ST", "CV", None, "id's teleporter"))
        # door 174: from inside (id's line 750) a door that shuts again behind him, from the octagon (line 751) the
        # blue card's; the card is kept, so no flag (2026-12-06: the first model kept it open once opened from inside)
        out.append(("CV", "W", None, "door 174 from inside"))
        if "B" in flags:
            out.append(("W", "CV", None, "blue door 174"))
        if "B" in flags or "d148" in flags:
            out.append(("XA", "XB", "d148", "blue door 148"))
        if "d148" in flags:
            out.append(("XB", "XA", None, "blue door 148"))
    if BACK:
        two("ST", "HL", "back passage"); two("HL", "W", "back passage")
    return out


def arrive(state):
    (pl, t), hand, pos, ty, fd, flags, fl = state
    if t == AFT:
        c = {"ST": "Y", "HL": "B"}.get(pl)
        if c and c in ALLOWED and c not in flags:
            flags = flags | {c}
    return ((pl, t), hand, pos, ty, fd, frozenset(flags), fl)


def steps(state):
    """Every walk of one step: (label, ledge crossing AFTER?, new state)."""
    (pl, t), hand, pos, ty, fd, flags, fl = state
    out = []
    for a, b, setf, lab in walks(t, flags):
        if a == pl:
            f = flags | {setf} if setf else flags
            out.append((f"walk {a} -> {b}" + (f" ({lab})" if lab else ""), lab == "ledges",
                        ((b, t), hand, pos, ty, fd, f, fl)))
    for d, f in zip(WIDE, pos):
        if f not in DOORWAYS or DOORWAYS[f] == far_of(d, fl):
            continue                                         # not hung, or joins its place to itself
        if t == AFT and f in LOCK and LOCK[f] not in flags:
            continue
        fa = far_of(d, fl)
        for a, b in ((DOORWAYS[f], fa), (fa, DOORWAYS[f])):
            if a == pl:
                out.append((f"walk {a} -> {b} (through {d} in {f})", False, ((b, t), hand, pos, ty, fd, flags, fl)))
    if not NO_TIME and ty in TFRAMES and TFRAMES[ty] == pl and hand in (None, "FD"):
        out.append((f"through the ten-year door (in {ty}) to {TNAME[1 - t]}", False,
                    ((pl, 1 - t), hand, pos, ty, fd, flags, fl)))
    if fd == "hung":                                         # as puzzle27.py: no limit on what is carried
        if pl == FDPLACE:
            out.append((f"walk {FDPLACE} -> {FDROOM} (through the found door)", False,
                        ((FDROOM, t), hand, pos, ty, fd, flags, fl)))
        if pl == FDROOM:
            out.append((f"walk {FDROOM} -> {FDPLACE} (through the found door)", False,
                        ((FDPLACE, t), hand, pos, ty, fd, flags, fl)))
    return [(w, l, arrive(n)) for w, l, n in out]


def moves(state):
    """Every move of a door (and the lever): (words, new state). Rule code as puzzle27.py's moves()."""
    if NO_MOVES:
        return []
    (pl, t), hand, pos, ty, fd, flags, fl = state
    out = []
    if t == EVE and not NO_WIDE:
        for f, where in DOORWAYS.items():
            if where != pl:
                continue
            d = next((x for x, p in zip(WIDE, pos) if p == f), None)
            if hand is None and d:
                q = list(pos); q[WIDE.index(d)] = "hand"
                out.append((f"take {d} from {f}", ((pl, t), d, tuple(q), ty, fd, flags, fl)))
            elif hand in WIDE:
                q = list(pos); q[WIDE.index(hand)] = f
                if d:
                    q[WIDE.index(d)] = "hand"
                nfl = flip_next(fl) if hand == "F" else fl      # the Flip turns at every hang, a swap's too
                out.append((f"hang {hand} in {f}" + (f", taking {d}" if d else "")
                            + (f" (the Flip onto {nfl})" if hand == "F" else ""),
                            ((pl, t), d, tuple(q), ty, fd, flags, nfl)))
        if hand is None:
            for d, p in zip(WIDE, pos):
                if p == "lean" and LEAN[d] == pl:
                    q = list(pos); q[WIDE.index(d)] = "hand"
                    out.append((f"pick up {d} in {pl}", ((pl, t), d, tuple(q), ty, fd, flags, fl)))
    # the ten-year door
    if hand is None and ((ty == "lean" and (pl, t) == START) or (ty in TFRAMES and TFRAMES[ty] == pl)):
        out.append(("take the ten-year door", ((pl, t), "TY", pos, "hand", fd, flags, fl)))
    if hand == "TY":
        for f, where in TFRAMES.items():
            if where == pl and not (f == "G" and fd in ("found", "hung")):
                out.append((f"hang the ten-year door in {f}", ((pl, t), None, pos, f, fd, flags, fl)))
    # the found door
    if hand is None and pl == FDPLACE and ((fd == "found" and t == AFT) or (fd == "hung" and t == EVE)):
        out.append(("take the found door", ((pl, t), "FD", pos, ty, "hand", flags, fl)))
    if hand == "FD" and pl == FDPLACE and t == EVE and ty != "G":
        out.append(("hang the found door in G", ((pl, t), None, pos, ty, "hung", flags, fl)))
    if pl == FDPLACE:
        if 1 in SWAPS and hand == "TY" and fd == "found" and t == AFT:
            out.append(("swap the ten-year door for the found door", ((pl, t), "FD", pos, "G", "hand", flags, fl)))
        if 2 in SWAPS and hand == "FD" and ty == "G" and t == AFT:
            out.append(("swap the found door back for the ten-year door", ((pl, t), "TY", pos, "hand", "found", flags, fl)))
        if 3 in SWAPS and hand == "FD" and ty == "G" and t == EVE:
            out.append(("swap the found door for the ten-year door", ((pl, t), "TY", pos, "hand", "hung", flags, fl)))
        if 4 in SWAPS and hand == "TY" and fd == "hung" and t == EVE:
            out.append(("swap the ten-year door for the found door", ((pl, t), "FD", pos, "G", "hand", flags, fl)))
    # the lever (a move of its own, by the brief)
    if t == EVE and pl == FDROOM and "lever" not in flags:
        out.append(("pull the lever", ((pl, t), hand, pos, ty, fd, flags | {"lever"}, fl)))
    return out


def transitions(state):
    """(kind, words, ledge, new state): kind 0 a walk, 1 a move."""
    return [(0, w, l, n) for w, l, n in steps(state)] + [(1, w, False, n) for w, n in moves(state)]


def start():
    pos = tuple(HUNG0.get(d, "lean") for d in WIDE)
    return arrive((START, None, pos, "lean", "found", frozenset(), None))


def out_built(state):
    (pl, t), hand, pos, ty, fd, flags, fl = state
    return (pl, t) == ("NR", AFT) and pos[WIDE.index("NIGHT")] == "BRASS"


def secret(state):
    (pl, t), hand, pos, ty, fd, flags, fl = state
    return (pl, t) == (FDROOM, AFT) and "lever" in flags and fd == "hung"


def layout(state):
    """the door in each doorway (DWORDER); the Flip with its side, as F>ST or F>HL"""
    pos, fl = state[2], state[6]
    return tuple(next(((f"F>{fl}" if d == "F" else d) for d, f in zip(WIDE, pos) if f == dw), "-") for dw in DWORDER)


def lay_pos(lay):
    """a layout's pos (the doors not in a doorway lean) and the Flip's side"""
    names = [d.split(">")[0] for d in lay]
    pos = tuple(DWORDER[names.index(d)] if d in names else "lean" for d in WIDE)
    fl = next((d.split(">")[1] for d in lay if d.startswith("F>")), None)
    return pos, fl


def lay_s(lay):
    return " ".join(f"{dw}:{d}" for dw, d in zip(DWORDER, lay))


# ---------------------------------------------------------------- the whole graph
def build(s0):
    idx = {s0: 0}; states = [s0]; succ = []
    i = 0
    while i < len(states):
        x = states[i]; e = []
        for kind, w, l, n in transitions(x):
            j = idx.get(n)
            if j is None:
                j = idx[n] = len(states); states.append(n)
            e.append((j, kind, l))
        succ.append(e); i += 1
    pred = [[] for _ in states]
    for i, e in enumerate(succ):
        for j, k, l in e:
            pred[j].append(i)
    return states, idx, succ, pred


def dijkstra(succ, src=0, journeys=None):
    """cost = (moves, walk steps); parent kept for the way. With `journeys` (the states): cost = (journeys through the
    ten-year door, moves, walk steps)."""
    if journeys is None:
        INF = (10 ** 9, 0)
        dist = [INF] * len(succ); par = [None] * len(succ)
        dist[src] = (0, 0); h = [(0, 0, src)]
        while h:
            m, s, x = heapq.heappop(h)
            if (m, s) != dist[x]:
                continue
            for j, k, l in succ[x]:
                c = (m + k, s + (1 - k))
                if c < dist[j]:
                    dist[j] = c; par[j] = x; heapq.heappush(h, (c[0], c[1], j))
        return dist, par
    INF = (10 ** 9, 0, 0)
    dist = [INF] * len(succ); par = [None] * len(succ)
    dist[src] = (0, 0, 0); h = [(0, 0, 0, src)]
    while h:
        jn, m, s, x = heapq.heappop(h)
        if (jn, m, s) != dist[x]:
            continue
        for j, k, l in succ[x]:
            c = (jn + (journeys[x][0][1] != journeys[j][0][1]), m + k, s + (1 - k))
            if c < dist[j]:
                dist[j] = c; par[j] = x; heapq.heappush(h, (c[0], c[1], c[2], j))
    return dist, par


def back_reach(goals, pred):
    ok = set(goals); st = list(goals)
    while st:
        x = st.pop()
        for y in pred[x]:
            if y not in ok:
                ok.add(y); st.append(y)
    return ok


def path_lines(states, par, j):
    chain = []
    while j is not None:
        chain.append(j); j = par[j]
    chain.reverse()
    out = []; walk = None
    for a, b in zip(chain, chain[1:]):
        sa, sb = states[a], states[b]
        best = None
        for kind, w, l, n in transitions(sa):
            if n == sb and (best is None or kind < best[0]):
                best = (kind, w, l)
        kind, w, l = best
        (pl, t) = sa[0]
        if kind == 0 and not w.startswith("through the ten-year"):
            if walk and walk[0] == t and walk[1][-1] == pl:
                walk[1].append(sb[0][0]); walk[2] += l
            else:
                if walk:
                    out.append(fmt_walk(walk))
                walk = [t, [pl, sb[0][0]], int(l), []]
            walk[3].append(w)
            continue
        if walk:
            out.append(fmt_walk(walk)); walk = None
        if kind == 0:
            out.append(f"{TNAME[t]:5} {pl:3} {w}")
        else:
            hand = sb[1]
            out.append(f"{TNAME[t]:5} {pl:3} MOVE: {w}" + (f"   [hand: {hand}]" if hand else ""))
    if walk:
        out.append(fmt_walk(walk))
    return out


def fmt_walk(walk):
    t, pls, led, ws = walk
    via = [w[w.index("(") + 1:-1] for w in ws if "(" in w]
    return (f"{TNAME[t]:5} {pls[0]:3} walk {' -> '.join(pls)}" + (f"  [via {'; '.join(via)}]" if via else "")
            + (f"  ** ledges AFTER x{led}" if led else ""))


def show_state(s):
    (pl, t), hand, pos, ty, fd, flags, fl = s
    where = " ".join(f"{d}@{p}" for d, p in zip(WIDE, pos))
    return (f"{TNAME[t]} {pl} hand={hand} [{where}] flip={fl or 'never hung'} ty={ty} fd={fd} "
            f"flags={{{','.join(sorted(flags))}}}")


# ---------------------------------------------------------------- the layouts AFTER
def layout_play(pos, fl, allowed, eve_trips):
    """From W AFTER, empty hands, no cards, no AFTER door opened, the ten-year door in TF, the found door where it
    began, the layout standing (no wide door moved): the fewest AFTER crossings of the ledges to the way out (None:
    no way out). eve_trips: the ten-year door may be crossed (the layout still stands)."""
    global ALLOWED, NO_TIME, NO_WIDE
    saved = (ALLOWED, NO_TIME, NO_WIDE)
    ALLOWED, NO_TIME, NO_WIDE = set(allowed), not eve_trips, True
    try:
        s0 = arrive((("W", AFT), None, pos, "TF", "found", frozenset(), fl))
        dist = {s0: 0}; dq = deque([s0])
        best = None
        while dq:
            x = dq.popleft()
            if out_built(x):
                best = dist[x]; break
            for kind, w, l, n in transitions(x):
                c = dist[x] + (1 if l else 0)
                if n not in dist or c < dist[n]:
                    dist[n] = c
                    (dq.append if l else dq.appendleft)(n)
        if best is None:
            return None
        # 0-1 BFS popping order is by cost: the first goal popped is the cheapest
        return best
    finally:
        ALLOWED, NO_TIME, NO_WIDE = saved


def cards_needed(pos, fl, eve_trips=False):
    ok = {k: layout_play(pos, fl, k, eve_trips) for k in [(), ("B",), ("Y",), ("Y", "B")]}
    minimal = [k for k, v in ok.items() if v is not None
               and not any(ok[m] is not None and set(m) < set(k) for m in ok)]
    return ok, minimal


def cards_s(k):
    return "none" if not k else " and ".join({"Y": "yellow", "B": "blue"}[c] for c in sorted(k, key="YB".index))


# ---------------------------------------------------------------- shut in: SCCs and what each state still reaches
def reach_masks(states, succ):
    n = len(states)
    pbit = {(p, t): 1 << (PLACES.index(p) * 2 + t) for p in PLACES for t in (EVE, AFT)}
    index = [-1] * n; low = [0] * n; onst = [False] * n; st = []; comp = [-1] * n; ncomp = 0; c = 0
    cmask = []
    for root in range(n):
        if index[root] != -1:
            continue
        work = [(root, 0)]
        index[root] = low[root] = c; c += 1; st.append(root); onst[root] = True
        while work:
            v, k = work[-1]
            if k < len(succ[v]):
                work[-1] = (v, k + 1)
                w = succ[v][k][0]
                if index[w] == -1:
                    index[w] = low[w] = c; c += 1; st.append(w); onst[w] = True
                    work.append((w, 0))
                elif onst[w]:
                    low[v] = min(low[v], index[w])
            else:
                work.pop()
                if work:
                    u = work[-1][0]; low[u] = min(low[u], low[v])
                if low[v] == index[v]:
                    mem = []
                    while True:
                        w = st.pop(); onst[w] = False; comp[w] = ncomp; mem.append(w)
                        if w == v:
                            break
                    m = 0
                    for w in mem:
                        m |= pbit[states[w][0]]
                        for j, _, _ in succ[w]:
                            if comp[j] != ncomp and comp[j] != -1:
                                m |= cmask[comp[j]]
                    cmask.append(m); ncomp += 1
    return [cmask[comp[i]] for i in range(n)], comp, pbit


def mask_s(m, pbit):
    return " ".join(f"{p}/{TNAME[t]}" for (p, t), b in pbit.items() if m & b)


# ---------------------------------------------------------------- the run
def run(label, full):
    P = []
    pr = P.append
    s0 = start()
    states, idx, succ, pred = build(s0)
    dist, par = dijkstra(succ)
    ends = [i for i, s in enumerate(states) if out_built(s)]
    secs = [i for i, s in enumerate(states) if secret(s)]
    pr(f"== {label} ==")
    pr(f"1. states={len(states)}")
    be = min(ends, key=lambda i: dist[i]) if ends else None
    bs = min(secs, key=lambda i: dist[i]) if secs else None
    pr(f"2. wayOut={'yes' if ends else 'NO'} fewestDoorMoves={dist[be][0] if ends else '-'}")
    if full and ends:
        for l in path_lines(states, par, be):
            pr("     " + l)
    if secs:
        # door moves alone: the lever counted once in dist
        pr(f"3. secretWayOut=yes fewestMoves={dist[bs][0]} (door moves {dist[bs][0] - 1} + the lever)")
    else:
        pr("3. secretWayOut=NO")
    if full and secs:
        for l in path_lines(states, par, bs):
            pr("     " + l)
    ok1 = back_reach(ends, pred); ok2 = back_reach(secs, pred)
    lost1 = [i for i in range(len(states)) if i not in ok1]
    lost2 = [i for i in range(len(states)) if i not in ok2 and not out_built(states[i])]
    pr(f"4. lostFromTheWayOut={len(lost1)} lostFromTheSecret={len(lost2)} (states where the way out is built and "
       f"the player stands in it are not counted for the secret, as puzzle27.py)")
    for name, lost in (("way out", lost1), ("secret", lost2)):
        for i in sorted(lost, key=lambda i: dist[i])[:3 if full else 1]:
            pr(f"     lost from the {name}: {show_state(states[i])}  (moves {dist[i][0]})")
            if full:
                for l in path_lines(states, par, i):
                    pr("         " + l)
    lays = sorted({layout(states[i]) for i in ends})
    pr(f"5. layoutsAtTheWayOut={len(lays)}  (doorways {' '.join(DWORDER)}; cards needed and the fewest AFTER "
       f"crossings of the ledges, from W AFTER with no cards, AFTER only)")
    info = {}
    for lay in lays:
        pos, fl = lay_pos(lay)
        ok, minimal = cards_needed(pos, fl)
        okE, minimalE = cards_needed(pos, fl, eve_trips=True)
        info[lay] = (ok, minimal)
        noY = ok[("B",)] if ok[("B",)] is not None else ok[()]
        extra = ""
        if (okE, minimalE) != (ok, minimal):
            extra = f"   [with trips to the eve, layout standing: cards {' or '.join(cards_s(k) for k in minimalE)}, ledges {okE[('Y', 'B')]}]"
        pr(f"     {lay_s(lay):42} cards: {' or '.join(cards_s(k) for k in minimal):16} ledges AFTER min "
           f"{ok[('Y', 'B')]}" + (f", without yellow {noY}" if noY is not None else ", without yellow: no way out")
           + extra)
    ids = [l for l in lays if l[1] == "X"]
    pr(f"     layouts with X in its own doorway D3 among them: {len(ids)}")
    # 6. the claims of step 5
    easy = [l for l in lays if (info[l][0][("B",)] == 0 or info[l][0][()] == 0)]
    pr(f"6. layouts needing no yellow card and no AFTER crossing of the ledges: {len(easy)}"
       + "".join(f"\n     {lay_s(l)}" for l in easy))
    x3 = [l for l in lays if l[1] == "X"]
    x3bad = [l for l in x3 if info[l][1] != [("Y", "B")]]
    pr(f"   every layout with X in D3 needs both cards: {'yes' if not x3bad else 'NO'} ({len(x3)} such layouts"
       + (f"; not: {', '.join(lay_s(l) for l in x3bad)}" if x3bad else "") + ")")
    noblue = [l for l in lays if any("B" not in k for k in info[l][1])]
    pr(f"   every layout needs the blue card: {'yes' if not noblue else 'NO'}"
       + (f" (not: {', '.join(lay_s(l) for l in noblue)})" if noblue else ""))
    # which door is behind the ledges (in FAR) in each layout, with what it costs
    if full:
        pr("   by the door in FAR (behind the ledges):")
        for d in WIDE:
            ls = [l for l in lays if l[2].split(">")[0] == d]
            if ls:
                pr(f"     {d}: {len(ls)} layouts; cards {sorted({' or '.join(cards_s(k) for k in info[l][1]) for l in ls})}; "
                   f"ledges AFTER min {sorted({info[l][0][('Y', 'B')] for l in ls})}")
    return P, (states, succ, dist, par, lost1, lost2, ends)


def first_walk():
    global NO_MOVES, NO_TIME
    NO_MOVES, NO_TIME = True, True
    try:
        s0 = start(); seen = {s0}; dq = deque([s0])
        while dq:
            x = dq.popleft()
            for _, _, _, n in transitions(x):
                if n not in seen:
                    seen.add(n); dq.append(n)
    finally:
        NO_MOVES, NO_TIME = False, False
    places = sorted({s[0][0] for s in seen}, key=PLACES.index)
    cards = sorted(set().union(*(s[5] for s in seen)) & {"Y", "B"})
    opened = sorted(set().union(*(s[5] for s in seen)) - {"Y", "B"})
    return f"7. first AFTER walk (no eve, no door moved): places {', '.join(places)}; cards {cards or 'none'}; doors opened {opened or 'none'}"


def absurd(states, succ, dist, par):
    P = []
    pr = P.append
    pr("9. what the rules make impossible or absurd:")
    for d in WIDE:
        ps = {s[2][WIDE.index(d)] for s in states}
        pr(f"     wide door {d}: ever at {sorted(ps)}")
    for dw in DWORDER:
        ds = sorted({layout(s)[DWORDER.index(dw)] for s in states} - {"-"})
        pr(f"     doorway {dw}: ever holds {ds or 'NOTHING'}")
    pr(f"     ten-year door ever: {sorted({s[3] for s in states})}; found door ever: {sorted({s[4] for s in states})}")
    pr(f"     lever ever pulled: {'yes' if any('lever' in s[5] for s in states) else 'NO'}")
    pls = {s[0] for s in states}
    never = [(p, TNAME[t]) for p in PLACES for t in (EVE, AFT) if (p, t) not in pls]
    pr(f"     place/time never stood in: {never or 'none'}")
    masks, comp, pbit = reach_masks(states, succ)
    single = [i for i in range(len(states)) if bin(masks[i]).count("1") == 1]
    pr(f"     states from which only one place at one time is ever reachable (shut in for good): {len(single)}")
    for i in sorted(single, key=lambda i: dist[i])[:3]:
        pr(f"       {show_state(states[i])}")
    oneT = [i for i in range(len(states))
            if not any(masks[i] & pbit[(p, EVE)] for p in PLACES) or not any(masks[i] & pbit[(p, AFT)] for p in PLACES)]
    pr(f"     states shut in one time for good: {len(oneT)}")
    for i in sorted(oneT, key=lambda i: dist[i])[:3]:
        pr(f"       {show_state(states[i])} -> still reaches {mask_s(masks[i], pbit)}")
    # bottom SCCs (no way out of them)
    ncomp = max(comp) + 1
    leaves = set(range(ncomp))
    for i, e in enumerate(succ):
        for j, _, _ in e:
            if comp[j] != comp[i]:
                leaves.discard(comp[i]); break
    sizes = {}
    for i in range(len(states)):
        if comp[i] in leaves:
            sizes.setdefault(comp[i], []).append(i)
    pr(f"     closed groups of states (none leads out of them): {len(leaves)}")
    for cpn, mem in sorted(sizes.items(), key=lambda kv: min(dist[i] for i in kv[1]))[:5]:
        i = min(mem, key=lambda i: dist[i])
        pr(f"       {len(mem)} states, places {mask_s(masks[i], pbit)}; e.g. {show_state(states[i])}")
    return P


def report():
    global BACK
    out = []
    BACK = False
    P, (states, succ, dist, par, lost1, lost2, ends) = run("BACK off (the outline: back passages shut)", True)
    out += P
    out.append(first_walk())
    BACK = True
    P2, _ = run("8. BACK on (id's back passages open at both times)", False)
    out += P2
    out.append(first_walk().replace("7.", "8/7."))
    BACK = False
    out += absurd(states, succ, dist, par)
    print("\n".join(out))


# ---------------------------------------------------------------- the check (tools/build.py)
def check(way=False):
    """The level as built (id's back passages shut at both times): its lines, and with `way` the shortest ways."""
    s0 = start()
    states, idx, succ, pred = build(s0)
    dist, par = dijkstra(succ)
    ends = [i for i, s in enumerate(states) if out_built(s)]
    secs = [i for i, s in enumerate(states) if secret(s)]
    be = min(ends, key=lambda i: dist[i]) if ends else None
    bs = min(secs, key=lambda i: dist[i]) if secs else None
    ok1, ok2 = back_reach(ends, pred), back_reach(secs, pred)
    lost1 = sum(1 for i in range(len(states)) if i not in ok1)
    lost2 = sum(1 for i in range(len(states)) if i not in ok2 and not out_built(states[i]))
    lays = {layout(states[i]) for i in ends}
    # shut in: from the state only one place at one time can ever be reached; no way back: a state AFTER (neither way
    # out made) from which the eve can never be reached again (the ten-year door out of reach for good)
    masks, comp, pbit = reach_masks(states, succ)
    shut = sum(1 for m in masks if bin(m).count("1") == 1)
    eve = back_reach([i for i, s in enumerate(states) if s[0][1] == EVE], pred)
    noback = [i for i, s in enumerate(states) if i not in eve and not out_built(s) and not secret(s)]
    # journeys through the ten-year door: on the shortest ways, and the fewest at all (then the fewest door moves)
    jdist, jpar = dijkstra(succ, journeys=states)
    jrn = lambda i: sum(1 for x, y in zip(chain(par, i), chain(par, i)[1:]) if states[x][0][1] != states[y][0][1])
    lines = ["puzzle27: model=Refueling Base, id's back passages shut; the second version, stage (a): the Flip, "
             "doorway 2 walled",
             f"puzzle27: states={len(states)}",
             f"puzzle27: wayOut={'yes' if ends else 'NO'} moves={dist[be][0] if ends else '-'}",
             f"puzzle27: secretWayOut={'yes' if secs else 'NO'} moves={dist[bs][0] - 1 if secs else '-'}+lever",
             f"puzzle27: journeys: way out {jrn(be) if ends else '-'} (fewest {jdist[min(ends, key=lambda i: jdist[i])][0] if ends else '-'} "
             f"with {jdist[min(ends, key=lambda i: jdist[i])][1] if ends else '-'} moves), secret {jrn(bs) if secs else '-'} "
             f"(fewest {jdist[min(secs, key=lambda i: jdist[i])][0] if secs else '-'} with "
             f"{jdist[min(secs, key=lambda i: jdist[i])][1] - 1 if secs else '-'}+lever)",
             f"puzzle27: lostFromTheWayOut={lost1}",
             f"puzzle27: lostFromTheSecret={lost2}",
             f"puzzle27: shutIn={shut}",
             f"puzzle27: noWayBackToTheEve={len(noback)}",
             f"puzzle27: layoutsAtTheEnd={len(lays)}",
             "puzzle27: ok=" + ("1" if ends and secs and not lost1 and not lost2 and not shut and not noback else "0")]
    if way:
        lines.append("one shortest way out:")
        lines += ["    " + l for l in path_lines(states, par, be)] if ends else []
        lines.append("one shortest secret way out:")
        lines += ["    " + l for l in path_lines(states, par, bs)] if secs else []
        if ends:
            lines.append("one way out with the fewest journeys:")
            lines += ["    " + l for l in path_lines(states, jpar, min(ends, key=lambda i: jdist[i]))]
        if secs:
            lines.append("one secret way out with the fewest journeys:")
            lines += ["    " + l for l in path_lines(states, jpar, min(secs, key=lambda i: jdist[i]))]
        for i in noback[:1]:
            lines.append("the first state with no way back to the eve: " + show_state(states[i]))
            lines += ["    " + l for l in path_lines(states, par, i)]
    return lines


def chain(par, j):
    out = []
    while j is not None:
        out.append(j); j = par[j]
    return out[::-1]


# the first version (stage 1, 2026-12-05; GREEN and PINK, doorway 2): states 300652, the way out in 11 door moves, the
# secret way in 6 and the lever, nothing lost, 18 layouts at the end.
# The second version, stage (a) (2026-12-07; the Flip, doorway 2 walled, VIOLET in D1): states 77761, the way out in 10
# door moves (4 journeys through the ten-year door, at the fewest too: the yellow card and the blue lie on the Flip's
# two sides), the secret way in 6 and the lever (4 journeys), nothing lost, nobody shut in, never AFTER without a way
# back to the eve, 8 layouts at the end.
WANT = ("puzzle27: states=77761", "puzzle27: wayOut=yes moves=10", "puzzle27: secretWayOut=yes moves=6+lever",
        "puzzle27: lostFromTheWayOut=0", "puzzle27: lostFromTheSecret=0", "puzzle27: shutIn=0",
        "puzzle27: noWayBackToTheEve=0", "puzzle27: layoutsAtTheEnd=8", "puzzle27: ok=1")


def build_lines():
    """tools/build.py: the check's lines; SystemExit when one of WANT does not hold."""
    lines = check()
    if any(w not in lines for w in WANT):
        print("\n".join(lines))
        raise SystemExit("MAP27's model: a line does not hold")
    return lines


if __name__ == "__main__":
    if "report" in sys.argv:
        report()
    else:
        print("\n".join(check(way="way" in sys.argv)))
