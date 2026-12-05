"""MAP27 "Vacant Possession": the level as a model (PLAN.md, "MAP27 "Vacant Possession": the version as decided",
"The model").

    python3 tools/puzzle27.py            the check, its lines: the whole level as built (The Chasm: its door C, its
                                         far doorway DK, K1, K2, door 3 leaning on its far platform; the found door,
                                         its room and the secret way out); tools/build.py runs this one
    python3 tools/puzzle27.py way        ... and one shortest way through, step by step
    python3 tools/puzzle27.py nobreach   the same check with no breach AFTER (it must fail: the breach is what
                                         keeps the central hall from being a trap)
    python3 tools/puzzle27.py stage1     stage 1's part alone (the house): four wide doors (1, 2, 3, H) and four
                                         doorways (D1, D2, D3, BF), door 3 leaning in U, no found door and no secret
                                         way out

Two times: the EVE (0) and AFTER (1). Places (the same names at both times; K1, K2 and SR are stage 2's):
  SH  the south hall (id's start, the yellow skull's vault)      SW  the way round the south-west (96, 98, 141, 139)
  TW  the twin hall (115), with the secret closet 129            CH  the central hall (the red skull, the blue door)
  R8  room 8                                                     U   the closet under the octagon (30)
  NW  the north-west hall (31), the blue skull                   NE  the north-east rooms (behind doorway 2)
  CE  the north cellar                                           XC  the corridor behind the red skull's door
  NR  the night room                                             K1  The Chasm: the corridor at the ledges' start
  K2  The Chasm: the platform at the ledges' far end             SR  the found door's room

The player stands in one place at one time. On foot (walks(): one way each), the eve: SH-SW-TW, CH-R8-U, NE-CE-XC-NR,
K1-K2, all both ways (no teleporter works on the eve; CH-R8 by arch 18 and the stairs standing built, R8-U by arch
24, NE-CE by the lift 70). AFTER: SH-CH by the breach; SH-SW once block 97 is down (its switch is in SW); SW-TW by
id's yellow door (the yellow skull, or once opened from inside); CH to U (the octagon: its switch lowers it for good,
a drop into the closet under it) and R8 to CH (id's stairs, built by its switch, and door 18 opened from the stairs'
side); R8-U (id's door 24, both ways); NW to TW (id's pit); NE to CE (id's drop); CE to CH (id's teleporter); CE to
XC with the red skull, XC to CE always; XC-NR; K1-K2.

Doors. Five wide ones (128), hung and taken on the eve only: "1" (far side CH), "2" (NE), "3" (NW), H (the night
room's door: NR) and C (The Chasm's: K1). A carried door is never put down: it is hung, or swapped for a hung one.
Five doorways take them: D1 (in SH), D2 (in CH), D3 (in R8; AFTER it asks the yellow skull, from either side), DK (in
K2) and the brass frame BF (in NR). A door hung in a doorway joins the doorway's place to the door's far side, both
ways, at both times (AFTER as its old self). H in BF joins nothing (the room opens onto itself); AFTER that is the way
out. Two narrow doors (64): the ten-year door TY, which hangs in a frame with a twin (TF in SH; G in TW's closet once
the found door is out of it) at either time and joins that place's two times, for empty hands and for a narrow door
in hand (a wide door does not go through it); and the found door FD, which hangs AFTER in G as the level begins, is
taken there, and hangs nowhere but in G on the eve; hung there it joins TW and SR at both times. The lever in SR on
the eve opens the gate in SR AFTER: the secret way out.

The check: every state reached from the start; from each of them the way out is reached, and the secret way out too.
"""
import sys
from collections import deque

EVE, AFT = 0, 1
WIDE = ["1", "2", "3", "H", "C"]
FAR = {"1": "CH", "2": "NE", "3": "NW", "H": "NR", "C": "K1"}
LEAN = {"1": "CE", "2": "CH", "3": "K2", "C": "U"}            # where each leans on the eve as the level begins
DOORWAYS = {"D1": "SH", "D2": "CH", "D3": "R8", "DK": "K2", "BF": "NR"}
LOCK = {"D3": "Y"}
HUNG0 = {"H": "D1"}
TFRAMES = {"TF": "SH", "G": "TW"}
START = ("SH", AFT)
BREACH = True
# The two narrow doors swapped at the found door's frame (moves(): 1 the ten-year door for the found door AFTER, 2
# back again AFTER, 3 the found door for the ten-year door on the eve, 4 the ten-year door for the found door hung on
# the eve). The game does all four, by its general swap rule (Map27Test MODE 7, tested 2026-12-05: 1 the found door comes
# into hand with FOUND's first line; 2 back; 4 the found door's old self AFTER goes with it, the ten-year
# door then spans the frame's two times; 3 both after 4 and after 1, the found door then hangs on the eve with its old
# self AFTER), each coherent: no door lost or in two places. AFTER the ten-year door at the found door's old self is
# refused ("Rusted to its frame."): no move. The session tried every set of them on 2026-12-05 (none; 1, 2; 1, 2, 3;
# 1, 2, 4; all four): the lines are the same and nothing is lost with any. Keep this set to what the game does.
SWAPS = {1, 2, 3, 4}
STAGE2 = False                   # stage(): the whole level as decided (The Chasm, the found door) or stage 1's part


def stage(whole):
    """The model of the whole level as decided (whole: The Chasm's door C and its far doorway DK, the found door FD,
    its room SR and the secret way out) or of stage 1 (the house alone: no C, no DK, door 3 leaning in the closet
    under the octagon, U; no found door: the twin closet's frame G is not there either)."""
    global STAGE2, WIDE, FAR, LEAN, DOORWAYS, TFRAMES
    STAGE2 = whole
    if whole:
        WIDE = ["1", "2", "3", "H", "C"]
        FAR = {"1": "CH", "2": "NE", "3": "NW", "H": "NR", "C": "K1"}
        LEAN = {"1": "CE", "2": "CH", "3": "K2", "C": "U"}
        DOORWAYS = {"D1": "SH", "D2": "CH", "D3": "R8", "DK": "K2", "BF": "NR"}
        TFRAMES = {"TF": "SH", "G": "TW"}
    else:
        WIDE = ["1", "2", "3", "H"]
        FAR = {"1": "CH", "2": "NE", "3": "NW", "H": "NR"}
        LEAN = {"1": "CE", "2": "CH", "3": "U"}
        DOORWAYS = {"D1": "SH", "D2": "CH", "D3": "R8", "BF": "NR"}
        TFRAMES = {"TF": "SH"}


stage(False)


def walks(t, flags):
    two = [("XC", "NR"), ("R8", "U")] + ([("K1", "K2")] if STAGE2 else [])
    one = []
    if t == EVE:
        two += [("SH", "SW"), ("SW", "TW"), ("CH", "R8"), ("NE", "CE"), ("CE", "XC")]
    else:
        if BREACH:
            two.append(("SH", "CH"))
        if "sw97" in flags:
            two.append(("SH", "SW"))
        if "Y" in flags or "d140" in flags:
            two.append(("SW", "TW"))
        one += [("CH", "U"), ("R8", "CH")]                    # down by the octagon, up by id's stairs and door 18
        one += [("NW", "TW"), ("NE", "CE"), ("CE", "CH"), ("XC", "CE")]
        if "R" in flags:
            one.append(("CE", "XC"))
    return one + two + [(b, a) for a, b in two]


def steps(state):
    """Every place the player walks to in one step, as states (no move of a door)."""
    (pl, t), hand, pos, ty, fd, flags = state
    out = [b for a, b in walks(t, flags) if a == pl]
    out = [(b, t) for b in out]
    for d, f in zip(WIDE, pos):
        if f not in DOORWAYS or (f == "BF" and d == "H"):
            continue
        if t == AFT and f in LOCK and LOCK[f] not in flags:
            continue
        if DOORWAYS[f] == pl:
            out.append((FAR[d], t))
        if FAR[d] == pl:
            out.append((DOORWAYS[f], t))
    if ty in TFRAMES and TFRAMES[ty] == pl and hand in (None, "FD"):
        out.append((pl, 1 - t))
    if STAGE2 and fd == "hung":
        if pl == "TW":
            out.append(("SR", t))
        if pl == "SR":
            out.append(("TW", t))
    return [arrive((n, hand, pos, ty, fd, flags)) for n in out]


def arrive(state):
    (pl, t), hand, pos, ty, fd, flags = state
    f = set(flags)
    if t == AFT:
        if pl == "SH": f.add("Y")
        if pl == "NW": f.add("Bk")
        if pl == "CH" and "Bk" in f: f.add("R")
        if pl == "SW": f.add("sw97")
        if pl == "TW": f.add("d140")
    elif pl == "SR":
        f.add("lever")
    return ((pl, t), hand, pos, ty, fd, frozenset(f))


def moves(state):
    """Every move of a door from where the player stands: (words, state)."""
    (pl, t), hand, pos, ty, fd, flags = state
    out = []
    if t == EVE:
        for f, where in DOORWAYS.items():
            if where != pl:
                continue
            d = next((x for x, p in zip(WIDE, pos) if p == f), None)
            if hand is None and d:
                q = list(pos); q[WIDE.index(d)] = "hand"
                out.append((f"take {d} from {f}", ((pl, t), d, tuple(q), ty, fd, flags)))
            elif hand in WIDE:
                q = list(pos); q[WIDE.index(hand)] = f
                if d:
                    q[WIDE.index(d)] = "hand"
                out.append((f"hang {hand} in {f}" + (f", taking {d}" if d else ""), ((pl, t), d, tuple(q), ty, fd, flags)))
        if hand is None:
            for d, p in zip(WIDE, pos):
                if p == "lean" and LEAN[d] == pl:
                    q = list(pos); q[WIDE.index(d)] = "hand"
                    out.append((f"pick up {d} in {pl}", ((pl, t), d, tuple(q), ty, fd, flags)))
    when = "on the eve" if t == EVE else "AFTER"
    # the ten-year door
    if hand is None and ((ty == "lean" and (pl, t) == START) or (ty in TFRAMES and TFRAMES[ty] == pl)):
        out.append((f"take the ten-year door in {pl} {when}", ((pl, t), "TY", pos, "hand", fd, flags)))
    if hand == "TY":
        for f, where in TFRAMES.items():
            if where == pl and not (f == "G" and fd in ("found", "hung")):
                out.append((f"hang the ten-year door in {f} {when}", ((pl, t), None, pos, f, fd, flags)))
    # the found door (stage 2's)
    if STAGE2 and hand is None and pl == "TW" and ((fd == "found" and t == AFT) or (fd == "hung" and t == EVE)):
        out.append((f"take the found door {when}", ((pl, t), "FD", pos, ty, "hand", flags)))
    if STAGE2 and hand == "FD" and pl == "TW" and t == EVE and ty != "G":
        out.append(("hang the found door in G on the eve", ((pl, t), None, pos, ty, "hung", flags)))
    # the two narrow doors swapped at the found door's frame (SWAPS: which of the four the game allows)
    if STAGE2 and pl == "TW":
        if 1 in SWAPS and hand == "TY" and fd == "found" and t == AFT:
            out.append(("swap the ten-year door for the found door AFTER", ((pl, t), "FD", pos, "G", "hand", flags)))
        if 2 in SWAPS and hand == "FD" and ty == "G" and t == AFT:
            out.append(("swap the found door back for the ten-year door AFTER", ((pl, t), "TY", pos, "hand", "found", flags)))
        if 3 in SWAPS and hand == "FD" and ty == "G" and t == EVE:
            out.append(("swap the found door for the ten-year door on the eve", ((pl, t), "TY", pos, "hand", "hung", flags)))
        if 4 in SWAPS and hand == "TY" and fd == "hung" and t == EVE:
            out.append(("swap the ten-year door for the found door on the eve", ((pl, t), "FD", pos, "G", "hand", flags)))
    return out


def start():
    pos = tuple(HUNG0.get(d, "lean") for d in WIDE)
    return arrive((START, None, pos, "lean", "found", frozenset()))


def out_built(state):
    (pl, t), hand, pos, ty, fd, flags = state
    return (pl, t) == ("NR", AFT) and pos[WIDE.index("H")] == "BF"


def secret(state):
    (pl, t), hand, pos, ty, fd, flags = state
    return (pl, t) == ("SR", AFT) and "lever" in flags


def explore():
    s0 = start()
    dist = {s0: 0}; par = {s0: None}; back = {}
    dq = deque([s0])
    while dq:
        x = dq.popleft()
        nxt = [("", n, 0) for n in steps(x)] + [(w, n, 1) for w, n in moves(x)]
        for w, n, c in nxt:
            back.setdefault(n, []).append(x)
            if n not in dist or dist[x] + c < dist[n]:
                dist[n] = dist[x] + c; par[n] = (x, w)
                (dq.append if c else dq.appendleft)(n)
    return s0, dist, par, back


def reaches(goal_states, back):
    ok = set(goal_states); st = list(goal_states)
    while st:
        x = st.pop()
        for y in back.get(x, ()):
            if y not in ok:
                ok.add(y); st.append(y)
    return ok


def way(par, x):
    out = []
    while par[x]:
        x, w = par[x][0], par[x][1]
        if w:
            out.append(w)
    return out[::-1]


def check(verbose=False):
    s0, dist, par, back = explore()
    ends = [x for x in dist if out_built(x)]
    secrets = [x for x in dist if secret(x)]
    ok1 = reaches(ends, back); ok2 = reaches(secrets, back)
    lost1 = [x for x in dist if x not in ok1]
    lost2 = [x for x in dist if x not in ok2 and not out_built(x)] if STAGE2 else []
    best = min(ends, key=dist.get) if ends else None
    bsec = min(secrets, key=dist.get) if secrets else None
    lines = [f"puzzle27: model={'the whole level (The Chasm, the found door)' if STAGE2 else 'stage 1 (the house alone)'}",
             f"puzzle27: states={len(dist)}",
             f"puzzle27: wayOut={'yes' if ends else 'NO'} moves={dist[best] if best else '-'}",
             (f"puzzle27: secretWayOut={'yes' if secrets else 'NO'} moves={dist[bsec] if bsec else '-'}" if STAGE2
              else "puzzle27: secretWayOut=not in stage 1"),
             f"puzzle27: lostFromTheWayOut={len(lost1)}",
             f"puzzle27: lostFromTheSecret={len(lost2)}"]
    layouts = sorted({tuple(sorted((f, d) for d, f in zip(WIDE, x[2]) if f in DOORWAYS)) for x in ends})
    lines.append(f"puzzle27: layoutsAtTheEnd={len(layouts)}")
    noy = [x for x in ends if "Y" in x[5]]
    lines.append("puzzle27: ok=" + ("1" if ends and (secrets or not STAGE2) and not lost1 and not lost2 else "0"))
    return lines, (par, best, bsec, lost1, lost2, layouts)


WANT = ("puzzle27: wayOut=yes moves=12", "puzzle27: secretWayOut=yes moves=10", "puzzle27: lostFromTheWayOut=0",
        "puzzle27: lostFromTheSecret=0", "puzzle27: layoutsAtTheEnd=6", "puzzle27: ok=1")


def build_lines():
    """tools/build.py: the whole level's model (what is built), and the same with no breach, which must fail;
    SystemExit when a line does not hold (each of WANT, the session's numbers, 2026-12-05)."""
    global BREACH
    stage(True)
    lines, _ = check()
    BREACH = False
    nob, _ = check()
    BREACH = True
    lines.append("puzzle27: noBreachFails=" + ("1" if nob[-1].endswith("ok=0") else "0"))
    if any(w not in lines for w in WANT) or not lines[-1].endswith("=1"):
        print("\n".join(lines))
        raise SystemExit("MAP27's model: a line does not hold")
    return lines


if __name__ == "__main__":
    stage("stage1" not in sys.argv)
    if "nobreach" in sys.argv:
        BREACH = False
    lines, (par, best, bsec, lost1, lost2, layouts) = check()
    print("\n".join(lines))
    if "way" in sys.argv:
        print("one shortest way out:")
        for w in way(par, best): print("   ", w)
        if bsec:
            print("one shortest way to the secret way out:")
            for w in way(par, bsec): print("   ", w)
        print("the layouts the level is finished with:")
        for k in layouts: print("   ", "  ".join(f"{f}:{d}" for f, d in k))
    for x in lost1[:5]: print("   lost:", x)
    for x in lost2[:5]: print("   lost from the secret:", x)
