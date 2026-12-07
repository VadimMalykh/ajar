"""MAP27 "Vacant Possession" on Refueling Base (Doom II's MAP10): the level as built, as a model (PLAN.md, "MAP27:
another house, Refueling Base"; "MAP27 on Refueling Base: stage 1 as built (2026-12-05)"; the second version's stage
(a), the Flip and doorway 2 walled, and stage (b), the gate, both 2026-12-07).

    python3 tools/puzzle27.py            the check, its lines (tools/build.py runs build_lines() every build)
    python3 tools/puzzle27.py way        ... and the shortest ways (by door moves, and by the fewest journeys through
                                         the ten-year door), step by step
    python3 tools/puzzle27.py report     ... and tools/puzzle27v2.py's report lines for the level (the cards, The Chasm
                                         AFTER, the ledges, the journeys, the Flip's cost)

Since stage (b) the model is tools/puzzle27v2.py's, its variant SB (reading 16 there): the level as built has grown
past what this file's own search (every walk a state of its own) holds under 3 GB, and v2 folds the walks into the
states (its reading 13: exact for door moves, journeys, what is lost and who is shut in; the ways written out with
their walks found again). Stage (a)'s own search is in git (this file before 2026-12-07's stage (b)).

The level in v2's words (its readings 1 to 13, 16): two times, the EVE and AFTER. Places W (the west), ST (the store,
yellow card AFTER), HL (the south-east hall, blue card AFTER), XA, XB (the exit's rooms), NR (the night room), CV (the
cyberdemon's cave), CC (The Chasm's corridor), CP (its far platform), GH (the gatehouse, opening into CC), FR (the
found room, off CV). Wide doors: F the Flip (its far side ST or HL by its side), X the exit's (YELLOW: XA), NIGHT
(VIOLET: NR), and The Chasm's three leaves (each GH, by its own third of the gatehouse's wall). Frames: D1 and D3 in W
(D3 the yellow card's AFTER; id's doorway 2 walled), the far doorway FAR on CP, the brass frame BRASS in NR, and the row
K1 K2 K3 in HL's east wall. On the eve VIOLET hangs in D1; the Flip leans in XA, YELLOW on CP, the leaves in CV, ST and
CP. The ten-year frame TF in W, the found door's frame G in CV. No tenant in this stage: the gate's order changes no
way (in the row out of order each leaf is still a way HL <-> GH: the posts keep anybody out of a jamb), so the leaves
are one kind and K1 ~ K2 ~ K3 (v2's reading 12).
"""
import sys

import puzzle27v2 as V


def configure():
    V.configure(VARIANT="SB", **V.VARIANTS["SB"])
    V.EVE_PART.clear()
    V.AFTER_NODE.clear()


def check(way=False):
    """The level as built: its lines, and with `way` the shortest ways."""
    configure()
    s0 = V.start()
    states, idx, off, dst, kind = V.build(s0)
    n = len(states)
    dist, par = V.dijkstra(off, dst, kind, n)
    ends = [i for i in range(n) if V.out_built(states[i])]
    secs = [i for i in range(n) if V.secret(states[i])]
    be = min(ends, key=lambda i: dist[i]) if ends else None
    bs = min(secs, key=lambda i: dist[i]) if secs else None
    poff, src = V.preds(n, off, dst)
    ok1, ok2 = V.back_reach(ends, poff, src, n), V.back_reach(secs, poff, src, n)
    lost1 = [i for i in range(n) if not ok1[i]]
    lost2 = [i for i in range(n) if not ok2[i] and not V.out_built(states[i])]
    shut = V.shut_in(states, off, dst, n)
    okev = V.back_reach([i for i in range(n) if states[i][1] == V.EVE], poff, src, n)
    noback = [i for i in range(n) if not okev[i] and not V.out_built(states[i]) and not V.secret(states[i])]
    lays = {(V.layout(states[i]), states[i][6]) for i in ends}
    fe = V.way_facts(states, par, be) if ends else None
    fs = V.way_facts(states, par, bs) if secs else None
    j1, j2 = V.min_journeys(V.out_built), V.min_journeys(V.secret)
    lines = ["puzzle27: model=Refueling Base, id's back passages shut; the second version, stage (b): the Flip, doorway 2 "
             "walled, the gate's three leaves (CV, ST, CP), the row in HL, the gatehouse; no tenant (tools/puzzle27v2.py "
             "VARIANT=SB, the walks folded)",
             f"puzzle27: states={n}",
             f"puzzle27: wayOut={'yes' if ends else 'NO'} moves={dist[be][0] if ends else '-'}",
             f"puzzle27: secretWayOut={'yes' if secs else 'NO'} moves={dist[bs][0] - 1 if secs else '-'}+lever",
             f"puzzle27: journeys: way out {fe['journeys'] if fe else '-'} (fewest {j1[0] if j1 else '-'} with "
             f"{j1[1] if j1 else '-'} moves), secret {fs['journeys'] if fs else '-'} (fewest {j2[0] if j2 else '-'} with "
             f"{j2[1] - 1 if j2 else '-'}+lever)",
             f"puzzle27: lostFromTheWayOut={len(lost1)}",
             f"puzzle27: lostFromTheSecret={len(lost2)}",
             f"puzzle27: shutIn={len(shut)}",
             f"puzzle27: noWayBackToTheEve={len(noback)}",
             f"puzzle27: layoutsAtTheEnd={len(lays)}",
             f"puzzle27: the shortest way out: {V.facts_s(fe) if fe else '-'}",
             f"puzzle27: the shortest secret way: {V.facts_s(fs) if fs else '-'}",
             "puzzle27: ok=" + ("1" if ends and secs and not lost1 and not lost2 and not shut and not noback else "0")]
    if way:
        lines.append("one shortest way out:")
        lines += ["    " + l for l in V.path_lines(states, par, be)] if ends else []
        lines.append("one shortest secret way out:")
        lines += ["    " + l for l in V.path_lines(states, par, bs)] if secs else []
        V.configure(JFIRST=True)
        try:
            jd, jp = V.dijkstra(off, dst, kind, n)
            if ends:
                lines.append("one way out with the fewest journeys:")
                lines += ["    " + l for l in V.path_lines(states, jp, min(ends, key=lambda i: jd[i]))]
            if secs:
                lines.append("one secret way out with the fewest journeys:")
                lines += ["    " + l for l in V.path_lines(states, jp, min(secs, key=lambda i: jd[i]))]
        finally:
            V.configure(JFIRST=False)
        for name, lost in (("way out", lost1), ("secret", lost2)):
            for i in sorted(lost, key=lambda i: dist[i])[:1]:
                lines.append(f"the first state lost from the {name}: " + V.show_state(states[i]))
                lines += ["    " + l for l in V.path_lines(states, par, i)]
        for i in noback[:1]:
            lines.append("the first state with no way back to the eve: " + V.show_state(states[i]))
            lines += ["    " + l for l in V.path_lines(states, par, i)]
    return lines


# the first version (stage 1, 2026-12-05; GREEN and PINK, doorway 2): states 300652 (this file's own search, every walk
# a state), the way out in 11 door moves, the secret way in 6 and the lever, nothing lost, 18 layouts at the end.
# The second version, stage (a) (2026-12-07; the Flip, doorway 2 walled, VIOLET in D1): states 77761 (the same search),
# the way out in 10 door moves (4 journeys), the secret way in 6 and the lever (4 journeys), nothing lost, nobody shut
# in, never AFTER without a way back to the eve, 8 layouts at the end.
# Stage (b) (2026-12-07; the gate's three leaves, the row, the gatehouse; no tenant): v2's search, the walks folded.
WANT = ("puzzle27: states=", "puzzle27: wayOut=yes moves=10", "puzzle27: secretWayOut=yes moves=6+lever",
        "puzzle27: lostFromTheWayOut=0", "puzzle27: lostFromTheSecret=0", "puzzle27: shutIn=0",
        "puzzle27: noWayBackToTheEve=0", "puzzle27: ok=1")


def build_lines():
    """tools/build.py: the check's lines; SystemExit when one of WANT does not hold."""
    lines = check()
    if any(not any(l.startswith(w) if w.endswith("=") else l == w for l in lines) for w in WANT):
        print("\n".join(lines))
        raise SystemExit("MAP27's model: a line does not hold")
    return lines


if __name__ == "__main__":
    out = check(way="way" in sys.argv)
    if "report" in sys.argv:
        configure()
        out += V.extras()
    print("\n".join(out))
