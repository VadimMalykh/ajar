"""MAP27 "Vacant Possession" on Refueling Base (Doom II's MAP10): the level as built, as a model (PLAN.md, "MAP27:
another house, Refueling Base"; "MAP27 on Refueling Base: stage 1 as built (2026-12-05)"; the second version's stage
(a), the Flip and doorway 2 walled, and stages (b) and (c), the gate, the tenant and the secret behind the burst wall,
all 2026-12-07; the secret night room behind the gate, its own door hung in its brass frame, 2026-12-16).

    python3 tools/puzzle27.py            the check, its lines (tools/build.py runs build_lines() every build): the
                                         level, then the same with no kills ("noKills: ")
    python3 tools/puzzle27.py way        ... and the shortest ways (by door moves, and by the fewest journeys through
                                         the ten-year door), step by step
    python3 tools/puzzle27.py report     ... and tools/puzzle27v2.py's report lines for the level (the cards, The Chasm
                                         AFTER, the ledges, the journeys, the Flip's cost)

Since stage (b) the model is tools/puzzle27v2.py's, its variant B (readings 1 to 14 there): the level as built has grown
past what this file's own search (every walk a state of its own) holds under 3 GB, and v2 folds the walks into the
states (its reading 13: exact for door moves, journeys, what is lost and who is shut in; the ways written out with
their walks found again). Stage (a)'s own search is in git (this file before 2026-12-07's stage (b)); stage (b) alone
(variant SB, reading 16: no tenant, the found door in CV) lost 816 states and was never built (PLAN.md, "stage (b): the
gate: the model says no").

The level in v2's words: two times, the EVE and AFTER. Places W (the west), ST (the store, yellow card AFTER), HL (the
south-east hall, blue card AFTER), XA, XB (the exit's rooms), NR (the night room), CV (the cyberdemon's cave), CC (The
Chasm's corridor), CP (its far platform), GH (the gatehouse, opening into CC), PK (the pocket behind the burst wall in
HL's east wall), FR (the found room, behind PK). Wide doors: F the Flip (its far side ST or HL by its side), X the
exit's (YELLOW: XA), NIGHT (VIOLET: NR), and The Chasm's three leaves (each GH, by its own third of the gatehouse's
wall). Frames: D1 and D3 in W (D3 the yellow card's AFTER; id's doorway 2 walled), the far doorway FAR on CP, the brass
frame BRASS in NR, and the row K1 K2 K3 in HL's east wall. On the eve VIOLET hangs in D1; the Flip leans in XA, YELLOW
on CP, the leaves in W (the left: the study, the console room behind id's door 69; until 2026-12-07 in CV), ST and
CP. The ten-year frame TF in W, the found door's frame G in PK. The tenant by rule T
(reading 14): the three leaves in the row in order and no tenant alive, a spider mastermind comes into HL and stays
there for good; another only after the gate has been seen not whole after that death and whole again. AFTER the burst
wall is a hole into PK exactly while a tenant lives in HL on the eve; otherwise PK is shut AFTER. Kills are allowed
(the tenant can be killed); the check runs with and without them, and both must be ok=1.
"""
import sys

import puzzle27v2 as V


VARIANT = "OUTBLUE" # Doom's part follows its door (2026-12-21, v2's reading 23: OUTANY) with BLUE on its rack on The Chasm's far
                    # platform AFTER (2026-12-22, reading 24; PLAN.md "MAP27: Doom's part follows its door, the full version,
                    # part 2"); `python3 tools/puzzle27.py way LOOPT` and the others: the shapes before it
for _v in ("LOOP", "LOOPR", "LOOPS", "LOOPE", "BSR", "SPREAD1", "SPREAD3", "SPREAD1X", "SPREAD3X",
           "SPREAD1K", "SPREAD3K", "LOOPT", "OUT1", "OUT1P", "OUT3", "OUTANY", "OUT1U", "OUTBLUE", "OUTBLUEO", "OUTBLUE2"):
    if __name__ == "__main__" and _v in sys.argv:
        VARIANT = _v
# VARIANT = "BSR" # the level as built since 2026-12-16: BS (stages (b) and (c), with the study: B, v2's readings 1 to
                  # 14, with the left leaf in W, reading 17; until 2026-12-16 the level's) and the secret night room
                  # behind the gate with its own door, which the gate (64) does not let through (reading 18: PLAN.md
                  # "MAP27: the secret night room, as built"); SB, reading 16, was stage (b) alone, never built: its
                  # lost states, PLAN.md "stage (b): the gate: the model says no"


def configure(no_kill=False):
    V.configure(SECRET_ROOM=None, TY_IN_SB=False, OWN_AT=None, OWN_FRAME=False, OWN_ANY=False, GATE_NARROW=False)
    V.configure(FOUND_GATE=False, ROW_BOUND=False, BURST_KEEP=False, BLUE_AT=V.HL, FL0=None, ROW_LEAVES_ONLY=False,
                LEAF_NO_OLD=False, LEAF_STAND=False, TY_TF_ONLY=False, STUDY_FRAME=False, SPREAD=0,
                EXIT_NEEDS_DOOM=False, ROW_KEEPS=False, DOOM_OUT=0, OUT_HOLE=False,
                OUT_ANY=False, OUT_SEAL=True, OWN_X=False, OWN_T=V.AFT, OWN_T_STRICT=False, ORDERED=False,
                OWN_STAND=False, OWN_NARROW=False, OWN_64="game", OWN_EVE_HANG=True, OWN_STAND_ONLY=False,
                GATE_LETS_OWN=False, G_NARROW=False, FD_FOUND_WAY=False, FD_BACK=False)
    V.configure(VARIANT=VARIANT, **V.VARIANTS[VARIANT])
    V.configure(NO_KILL=no_kill)
    V.EVE_PART.clear()
    V.AFTER_NODE.clear()


def check(way=False, no_kill=False):
    """The level as built: its lines, and with `way` the shortest ways. no_kill: the tenant never killed (its lines
    say "noKills")."""
    configure(no_kill)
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
    lines = ["puzzle27: model=Refueling Base, id's back passages shut; the second version: the Flip, doorway 2 walled, "
             "the gate's three leaves (W: hung in the frame S, ST, CP), the row in HL, the gatehouse, the tenant by rule T, the found door "
             "behind the burst wall, Doom's part follows its door, the secret night room and its own door (tools/puzzle27v2.py VARIANT=" + VARIANT + ", the walks folded)",
             f"puzzle27: states={n}",
             f"puzzle27: wayOut={'yes' if ends else 'NO'} moves={dist[be][0] if ends else '-'}",
             f"puzzle27: secretWayOut={'yes' if secs else 'NO'} moves={dist[bs][0] - 1 if secs else '-'}+lever",
             f"puzzle27: journeys: way out {fe['journeys'] if fe else '-'} (fewest {j1[0] if j1 else '-'} with "
             f"{j1[1] if j1 else '-'} moves), secret {fs['journeys'] if fs else '-'} (fewest {j2[0] if j2 else '-'} with "
             f"{j2[1] - 1 if j2 else '-'}+lever)",
             f"puzzle27: wayOutWithoutTheGate={sum(1 for i in ends if states[i][7] == V.TN_GH)}",
             f"puzzle27: wayOutWithoutDoomOut={sum(1 for i in ends if not states[i][8] & V.DOUT)}",
             f"puzzle27: secretWithoutTheGate={sum(1 for i in secs if states[i][7] == V.TN_GH)}",
             f"puzzle27: lostFromTheWayOut={len(lost1)}",
             f"puzzle27: lostFromTheSecret={len(lost2)}",
             f"puzzle27: shutIn={len(shut)}",
             f"puzzle27: noWayBackToTheEve={len(noback)}",
             f"puzzle27: layoutsAtTheEnd={len(lays)}",
             f"puzzle27: the shortest way out: {V.facts_s(fe) if fe else '-'}",
             f"puzzle27: the shortest secret way: {V.facts_s(fs) if fs else '-'}",
             "puzzle27: ok=" + ("1" if ends and secs and not lost1 and not lost2 and not shut and not noback else "0")]
    if no_kill:
        lines = [l.replace("puzzle27: ", "puzzle27: noKills: ", 1) for l in lines[1:]]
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
# Stages (b) and (c) (2026-12-07; the gate's three leaves, the row, the gatehouse, the tenant, the found door behind the
# burst wall): v2's search, the walks folded; with kills and without; the secret way 14 door moves and the lever. With
# the secret night room (2026-12-16): its own door taken and hung in its brass frame, 16 and the lever.
# The gate as a loop, the rough version (2026-12-21, VARIANT LOOPT): the way out 14 door moves (2 journeys), never without
# the gate whole (the tenant come: the blue card in the burst pocket); the secret way 16 and the lever (4 journeys).
# Doom's part follows its door (2026-12-21, VARIANT OUTANY): the way out 8 door moves (2 journeys), never without Doom let
# out (a leaf hung on the eve in another frame than S), the gate not needed; the secret way needs the whole gate.
# BLUE on its rack (2026-12-22, VARIANT OUTBLUE): the same numbers; the secret way's listing in
# design/map27-spread/secretway_OUTANY.txt, walked by map27test.zs's MODE 7. The gate whole only in order, as hinge.zs has it
# (OUTBLUEO), says the same: tools/puzzle27_order.py.
WANT = ("puzzle27: states=", "puzzle27: wayOut=yes moves=8", "puzzle27: secretWayOut=yes moves=16+lever",
        "puzzle27: wayOutWithoutDoomOut=0", "puzzle27: noKills: wayOutWithoutDoomOut=0",
        "puzzle27: secretWithoutTheGate=0", "puzzle27: noKills: secretWithoutTheGate=0",
        "puzzle27: lostFromTheWayOut=0", "puzzle27: lostFromTheSecret=0", "puzzle27: shutIn=0",
        "puzzle27: noWayBackToTheEve=0", "puzzle27: ok=1",
        "puzzle27: noKills: states=", "puzzle27: noKills: lostFromTheWayOut=0", "puzzle27: noKills: lostFromTheSecret=0",
        "puzzle27: noKills: shutIn=0", "puzzle27: noKills: noWayBackToTheEve=0", "puzzle27: noKills: ok=1")


def build_lines():
    """tools/build.py: the check's lines; SystemExit when one of WANT does not hold."""
    lines = check() + check(no_kill=True)
    if any(not any(l.startswith(w) if w.endswith("=") else l == w for l in lines) for w in WANT):
        print("\n".join(lines))
        raise SystemExit("MAP27's model: a line does not hold")
    return lines


# tools/puzzle27v2.py's reading 18 (2026-12-16, PLAN.md "MAP27: the secret night room, the model"): the short passage
# behind the found room's gate replaced by a secret night room SR, its brass frame SB; the secret goal a door in SB and
# the player in SR AFTER. `python3 tools/puzzle27.py sr [name ...]` runs this check under each (with and without kills),
# each on BS (the level before the room). "ownAnywhere" (v2's VARIANT BSR) is the room with its own door as the game's rules have
# it: the door carried out of SR and hung in any empty 128 frame AFTER (2026-12-16: lost states with kills).
SR_READINGS = {
    "ownAnywhere": dict(SECRET_ROOM="after", OWN_AT=V.SR, OWN_ANY=True),  # its own door in SR, any empty frame AFTER
    "after": dict(SECRET_ROOM="after"),                                 # as the outline has it: SR AFTER only
    "after+ownInSR": dict(SECRET_ROOM="after", OWN_AT=V.SR),            # ... and a door of its own leaning in SR
    "after+ownFrameInSR": dict(SECRET_ROOM="after", OWN_FRAME=True),    # ... or hung in a frame of its own in SR
    "after+ownInFR": dict(SECRET_ROOM="after", OWN_AT=V.FR),            # ... or leaning in the found room
    "after+tyInSB": dict(SECRET_ROOM="after", TY_IN_SB=True),           # ... or the ten-year door let into SB
    "both": dict(SECRET_ROOM="both"),                                   # SR at both times, SB's twin on the eve
}


def sr_lines(names, way=False):
    global configure
    plain = configure
    out = []
    try:
        for name in names:
            def configure(no_kill=False, kw=SR_READINGS[name]):
                plain(no_kill)
                V.configure(**V.VARIANTS["BS"])
                V.configure(SECRET_ROOM=None, TY_IN_SB=False, OWN_AT=None, OWN_FRAME=False, OWN_ANY=False, GATE_NARROW=False)
                V.configure(**kw)
            out += [f"== reading 18: {name}"] + check(way=way) + check(way=way, no_kill=True)
    finally:
        configure = plain
        configure()
    return out


# tools/puzzle27v2.py's reading 19 (2026-12-18, the study "BLUE elsewhere": Vadim's play note "could we put blue door in
# some other place at least?"): the own door BLUE not leaning beside its frame. `python3 tools/puzzle27.py study [name
# ...]` runs each (with and without kills) on the level as built (VARIANT BSR) with v2's OWN_X and the switches below.
# Every variant but the x0 family has the found door as the scripts have it (SCRIPTS): as found it is a way PK <-> FR
# AFTER (FD_FOUND_WAY), and it hangs back in G AFTER (FD_BACK: hinge.zs Refuses lets it into its own frame at either
# time, and nothing else refuses it there). "x0" is the level as built under OWN_X (its figures must be BSR's), "x0fdw",
# "x0b", "x0fb" the same with those two rules one by one and together. Places by v2's names.
STUDY_PLACES = ("W", "ST", "HL", "XA", "XB", "NR", "CV", "CC", "CP", "GH", "PK", "FR", "SR")
SCRIPTS = dict(FD_FOUND_WAY=True, FD_BACK=True)
STUDY = {
    "x0": dict(),
    "x0fdw": dict(FD_FOUND_WAY=True),
    "x0b": dict(FD_BACK=True),
    "x0fb": dict(SCRIPTS),
    # A: BLUE 128 on a stand; the gate's Narrow lets BLUE through; in any empty 128 frame AFTER (the game's rule)
    "A1": dict(SCRIPTS, OWN_AT=V.FR, OWN_STAND=True, GATE_LETS_OWN=True, OWN_ANY=True),
    "A1g": dict(SCRIPTS, OWN_AT=V.FR, OWN_STAND=True, GATE_LETS_OWN=True, OWN_ANY=True, G_NARROW=True),
    "A2": dict(SCRIPTS, OWN_AT=V.PK, OWN_STAND=True, GATE_LETS_OWN=True, OWN_ANY=True),
    "A2g": dict(SCRIPTS, OWN_AT=V.PK, OWN_STAND=True, GATE_LETS_OWN=True, OWN_ANY=True, G_NARROW=True),
}
for _a in ("A1", "A1g", "A2", "A2g"):
    STUDY[_a + "x"] = dict(STUDY[_a], FD_FOUND_WAY=False, FD_BACK=False)    # (the found door as the level's model has it)
    STUDY[_a + "o"] = dict(STUDY[_a], OWN_STAND_ONLY=True)                   # a stand for BLUE alone (a new rule)
    STUDY[_a + "ox"] = dict(STUDY[_a + "o"], FD_FOUND_WAY=False, FD_BACK=False)
for _p in STUDY_PLACES:
    # A3 (C): BLUE 128 far from SR, AFTER (in The Chasm at both times): it passes G (the scripts) and the gate (a new rule);
    # "a" in any empty 128 frame AFTER (the game's rule), else in SB alone (a new rule); "o" on a stand for it alone,
    # "l" leaning (taken once)
    STUDY[f"A3a-{_p}"] = dict(SCRIPTS, OWN_AT=V.P[_p], OWN_STAND=True, OWN_STAND_ONLY=True, GATE_LETS_OWN=True,
                              OWN_ANY=True)
    STUDY[f"A3o-{_p}"] = dict(SCRIPTS, OWN_AT=V.P[_p], OWN_STAND=True, OWN_STAND_ONLY=True, GATE_LETS_OWN=True)
    STUDY[f"A3l-{_p}"] = dict(SCRIPTS, OWN_AT=V.P[_p], GATE_LETS_OWN=True)
    for _k, _kw in (("B1", {}), ("B2", dict(OWN_STAND=True)), ("B3", dict(OWN_T=V.EVE)),
                    ("B3t", dict(OWN_T=V.EVE, OWN_STAND=True)), ("B2o", dict(OWN_STAND=True, OWN_STAND_ONLY=True)),
                    ("B3o", dict(OWN_T=V.EVE, OWN_STAND=True, OWN_STAND_ONLY=True))):
        for _r, _rw in (("", {}), ("s", dict(OWN_64="sb")), ("n", dict(OWN_EVE_HANG=False)),
                        ("g", dict(G_NARROW=True)), ("x", dict(FD_FOUND_WAY=False, FD_BACK=False))):
            STUDY[f"{_k}{_r}-{_p}"] = dict(SCRIPTS, OWN_NARROW=True, OWN_AT=V.P[_p], **_kw, **_rw)
_V_DEFAULTS = {k: getattr(V, k) for k in ("H", "FAR_EVE_ONLY", "REVIVE", "TENANT", "NO_FRAMES", "NO_LEDGES_EVE", "VARIANT",
                                           "CHASM_D", "JFIRST", "D3_BOTH", "FD_BACK", "NO_LEDGES", "FL0", "ALLOWED",
                                           "NO_CHASM_AFTER", "NO_KILL", "SECRET_ROOM", "TY_IN_SB", "OWN_AT", "OWN_FRAME",
                                           "GATE_NARROW", "OWN_ANY", "OWN_X", "OWN_T", "OWN_STAND", "OWN_NARROW", "OWN_64",
                                           "OWN_EVE_HANG", "GATE_LETS_OWN", "G_NARROW", "FD_FOUND_WAY", "OWN_STAND_ONLY", "FD_PLACE",
                                           "ROW_LEAVES_ONLY", "OPEN174", "NO_SWAP4", "FLIP_MODE", "FLIP_FIRST", "LEAN",
                                           "HUNG0", "FOUND_GATE", "ROW_BOUND", "BURST_KEEP", "BLUE_AT", "LEAF_NO_OLD", "LEAF_STAND", "TY_TF_ONLY")}


def study_lines(name, way=True):
    """one variant of reading 19, with and without kills: the figures, the first lost states and the secret way"""
    out = [f"== study {name}: {', '.join(f'{k}={v}' for k, v in STUDY[name].items())}"]
    for no_kill in (False, True):
        V.configure(**_V_DEFAULTS)
        V.configure(VARIANT="BSR", **V.VARIANTS["BSR"])
        V.configure(OWN_X=True, NO_KILL=no_kill, **STUDY[name])
        V.EVE_PART.clear(); V.AFTER_NODE.clear()
        tag = "noKills: " if no_kill else ""
        states, idx, off, dst, kind = V.build(V.start())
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
        wtg = [i for i in range(n) if states[i][4] == V.TY_G and V.own_wide_hand(states[i][2])
               and V.FD_PLACE in V.part(states[i])] if not V.G_NARROW else []
        ok = bool(ends and secs and not lost1 and not lost2 and not shut and not noback)
        out += [f"study {name}: {tag}states={n} wayOut={'yes' if ends else 'NO'} moves={dist[be][0] if ends else '-'} "
                f"secretWayOut={'yes' if secs else 'NO'} moves={dist[bs][0] - 1 if secs else '-'}+lever "
                f"lostFromTheWayOut={len(lost1)} lostFromTheSecret={len(lost2)} shutIn={len(shut)} "
                f"noWayBackToTheEve={len(noback)} wideAtGWithTheTenYearDoor={len(wtg)} ok={'1' if ok else '0'}"]
        if secs:
            out.append(f"study {name}: {tag}the shortest secret way: {V.facts_s(V.way_facts(states, par, bs))}")
        if not way:
            continue
        if secs and not no_kill:
            out.append(f"study {name}: one shortest secret way out:")
            out += ["    " + l for l in V.path_lines(states, par, bs)]
        for what, lost in (("way out", lost1), ("secret", lost2), ("eve (no way back)", noback), ("shut in", shut),
                           ("wide door at G", wtg)):
            for i in sorted(lost, key=lambda i: dist[i])[:1]:
                dead = sum(1 for j in lost if states[j][7] == V.TN_DEAD)
                out.append(f"study {name}: {tag}the first state lost from the {what} ({dead} of {len(lost)} with the "
                           f"tenant killed): {V.show_state(states[i])}  (door moves {dist[i][0]}, kills {dist[i][1]})")
                out += ["    " + l for l in V.path_lines(states, par, i)]
        del states, idx, off, dst, kind, dist, par, poff, src
    return out


if __name__ == "__main__" and "study" in sys.argv:
    for name in [a for a in sys.argv[1:] if a in STUDY]:
        print("\n".join(study_lines(name, way="brief" not in sys.argv)), flush=True)
    print("study: END", flush=True)
elif __name__ == "__main__" and "sr" in sys.argv:
    print("\n".join(sr_lines([a for a in sys.argv[1:] if a in SR_READINGS] or list(SR_READINGS), way="way" in sys.argv)))
elif __name__ == "__main__":
    out = check(way="way" in sys.argv) + check(way="way" in sys.argv, no_kill=True)
    if "report" in sys.argv:
        configure()
        out += V.extras()
    print("\n".join(out))
