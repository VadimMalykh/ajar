"""MAP27 stage (b)'s model: what the lost states are, by kind (tools/puzzle27.py, v2's variant SB).

    python3 tools/puzzle27lost.py [ROW_LEAVES_ONLY] [OPEN174] [NO_SWAP4]

The switches are diagnostics, not the level (tools/puzzle27v2.py): the row takes the leaves only; door 174 opens
from the west AFTER without the blue card; on the eve the ten-year door is not swapped into G for the found door.
"""
import collections
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import puzzle27 as P, puzzle27v2 as V
P.configure()
for k in ("ROW_LEAVES_ONLY", "OPEN174", "NO_SWAP4"):
    if k in sys.argv: V.configure(**{k: True})
states, idx, off, dst, kind = V.build(V.start()); n = len(states)
ends = [i for i in range(n) if V.out_built(states[i])]; secs = [i for i in range(n) if V.secret(states[i])]
poff, src = V.preds(n, off, dst)
ok1 = V.back_reach(ends, poff, src, n); ok2 = V.back_reach(secs, poff, src, n)
okev = V.back_reach([i for i in range(n) if states[i][1] == V.EVE], poff, src, n)
lost = [i for i in range(n) if not ok1[i]]
lost2 = [i for i in range(n) if not ok2[i] and not V.out_built(states[i])]
nb = [i for i in range(n) if not okev[i] and not V.out_built(states[i]) and not V.secret(states[i])]
print(" ".join(sys.argv[1:]) or "the level", "states", n, "lost1", len(lost), "lost2", len(lost2), "noWayBack", len(nb), "shut", len(V.shut_in(states, off, dst, n)))
c = collections.Counter()
for i in lost:
    pl, t, hand, pos, ty, fd, fl, tn, flags = states[i]
    inrow = tuple(sorted(V.DOORS[d] for d in range(6) if pos[d] in V.ROW))
    c[(V.TNAME[t], V.PLACES[pl], {V.TYH: "TY", V.FDH: "FD", V.NONE: "-"}.get(hand, V.DOORS[hand] if hand < 6 else "?"),
       ["lean", "hand", "TF", "G"][ty], ["found", "hand", "hung"][fd], "NIGHT@" + V.FRAMES[pos[V.NIGHT] - 2] if 2 <= pos[V.NIGHT] <= 9 else "NIGHT@hand", "row " + ",".join(inrow))] += 1
for k, v in c.most_common(25): print(v, k)
