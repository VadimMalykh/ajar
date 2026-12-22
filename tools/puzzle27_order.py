"""MAP27's model with the gate whole only in order (puzzle27v2.py's reading 24, ORDERED; hinge.zs rule T): the leaves and the
row's frames told apart, so some eight times the states of the level's model, which takes any order (reading 12). The check
that both say the same: the shortest ways' door moves, nothing lost, nobody shut in, always a way back to the eve. The
states are packed (bytes) and nothing but numbers is kept of a path, or the search does not fit in 3 GB.
`python3 tools/puzzle27_order.py [VARIANT]` (default OUTBLUEO), with kills and without; several minutes under PyPy."""
import sys
from array import array
from collections import deque

import puzzle27
import puzzle27v2 as V


def pack(s):
    pl, t, hand, pos, ty, fd, fl, tn, flags = s
    return bytes((pl, t, hand, *pos, ty, fd, fl, tn)) + flags.to_bytes(4, "little")


def unpack(b):
    return (b[0], b[1], b[2], tuple(b[3:9]), b[9], b[10], b[11], b[12], int.from_bytes(b[13:17], "little"))


def check(no_kill):
    puzzle27.configure(no_kill)
    b0 = pack(V.start())
    assert unpack(b0) == V.start()
    idx, states = {b0: 0}, [b0]
    off, dst, cost = array("I", [0]), array("I"), array("B")
    ends, secs, eve = [], [], []
    i = 0
    while i < len(states):
        x = unpack(states[i])
        if V.out_built(x):
            ends.append(i)
        if V.secret(x):
            secs.append(i)
        if x[1] == V.EVE:
            eve.append(i)
        for n, c in [(n, 0) for _, _, n in V.walks(x)] + [(n, k == 1) for k, _, n in V.moves(x)]:
            b = pack(n)
            j = idx.get(b)
            if j is None:
                j = idx[b] = len(states)
                states.append(b)
            dst.append(j)
            cost.append(c)
        off.append(len(dst))
        i += 1
        if len(V.EVE_PART) > 200000:
            V.EVE_PART.clear()
        if len(V.AFTER_NODE) > 200000:
            V.AFTER_NODE.clear()
        if i % 100000 == 0:
            print(f"  {i} of {len(states)} so far", flush=True)
    n = len(states)
    idx.clear()
    dist = array("i", [-1]) * n                          # the door moves (and the lever) to each state: 0-1 search
    best = array("i", [1 << 30]) * n
    best[0] = 0
    q = deque([0])
    while q:
        x = q.popleft()
        if dist[x] >= 0:
            continue
        dist[x] = best[x]
        for e in range(off[x], off[x + 1]):
            j, d = dst[e], dist[x] + cost[e]
            if d < best[j]:
                best[j] = d
                (q.append if cost[e] else q.appendleft)(j)
    poff, src = V.preds(n, off, dst)
    ok1, ok2, oke = (V.back_reach(g, poff, src, n) for g in (ends, secs, eve))
    out = lambda i: V.out_built(unpack(states[i]))
    lost1 = sum(1 for i in range(n) if not ok1[i])
    lost2 = sum(1 for i in range(n) if not ok2[i] and not out(i))
    noback = sum(1 for i in range(n) if not oke[i] and not out(i) and not V.secret(unpack(states[i])))

    class View:                                          # (shut_in reads states[i])
        def __getitem__(self, i):
            return unpack(states[i])
    del poff, src
    shut = len(V.shut_in(View(), off, dst, n))
    m1, m2 = min(dist[i] for i in ends) if ends else None, min(dist[i] for i in secs) if secs else None
    ok = bool(ends and secs and not (lost1 or lost2 or noback or shut))
    print(f"puzzle27 order ({puzzle27.VARIANT}{', noKills' if no_kill else ''}): states={n} wayOut moves={m1} secretWayOut "
          f"moves={m2 - 1 if m2 else m2}+lever lostFromTheWayOut={lost1} lostFromTheSecret={lost2} shutIn={shut} "
          f"noWayBackToTheEve={noback} ok={int(ok)}", flush=True)
    return ok


if __name__ == "__main__":
    puzzle27.VARIANT = sys.argv[1] if len(sys.argv) > 1 else "OUTBLUEO"
    # (each run alone when asked, "kills" or "nokills": some 2 million states, the two in one process pass 3 GB)
    only = sys.argv[2] if len(sys.argv) > 2 else ""
    good = [check(k) for k in (False, True) if only in ("", "nokills" if k else "kills")]
    sys.exit(0 if all(good) else 1)
