"""MAP17's line simulated over every arrangement of doors, against the orders' lines in its PUZZLE (tools/map_dispatch.py;
PLAN.md, "MAP17: the returns room, as built").

    docker run --rm -u "$(id -u):$(id -g)" -e PYTHONDONTWRITEBYTECODE=1 -v "$PWD":/work -w /work ajar-tools \
        python3 tools/dispatch_lines.py

The line as map17.zs and belt.zs run it, reduced to its topology: a crate is issued by a hopper onto its belt (the
hall's to frame 101, the returns room's to 106); where a belt ends at a frame it goes through what hangs there and rides
on from that door's far side: RED's onto the press's belt (stamped RED, then read by the press's checker, then to 102),
GREEN's onto the kiln's (GREEN, the kiln's scale, 103), BLUE's onto labelling's (BLUE, 104), a TEAL leaf's to the
frame its twin hangs in (only 105 is the start of a belt: the bay's, to its scale, a dead end; a twin in another frame
sends the crate back against its belt, rocking, and it is taken back), VIOLET's into the night room (off the line). A
cut BLANK joins its frame and the frame it was cut at: from 106 out of 107 onto the press's chute (it joins the press's
belt before the press) or out of 108 onto the kiln's (before the tunnel). An empty frame, a far side with nothing open
onto it: the crate waits and is taken back. More than six stamps: taken back at once (AjarHopper.MOST), before the next
checker. A checker reads a crate each time it comes onto it (since the returns room: belt.zs, AjarCrate.Tick).

Every arrangement of the doors in frames 101 to 105 (each frame one door or none, each door in one frame or none, 105
the TEAL leaves only) and of the BLANK (uncut; cut at 106, 107 or 108 and hung in one of the other two or nowhere) is
run from both hoppers, and the orders filled are compared with the PUZZLE's: for each order, the arrangements in which
some line of its `sights` holds must be exactly those in which a crate fills it. Prints, for each order, the ways a
crate comes to fill it (the doors it passes, in order), then `dispatchLines checks=N failed=0`.
"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ajarmap import RED, GREEN, BLUE, VIOLET, TEAL, LEAVES     # noqa: E402

LA, LB = LEAVES[TEAL]
BLANK = 14
HALL_F, PRESS_F, KILN_F, LABEL_F, BAY_F = 101, 102, 103, 104, 105
RET_F, PCHUTE_F, KCHUTE_F = 106, 107, 108
OUTLETS = (HALL_F, PRESS_F, KILN_F, LABEL_F)
# a station: (its stamp, its checker (None: none), its outlet)
STATION = {"press": (RED, 1, PRESS_F), "kiln": (GREEN, 2, KILN_F), "label": (BLUE, None, LABEL_F)}
FAR = {RED: "press", GREEN: "kiln", BLUE: "label"}          # a colour door's far side: the start of a station's belt
CHUTE = {PCHUTE_F: "press", KCHUTE_F: "kiln"}                # a chute joins that station's belt before its machine
MOST = 6
# the orders: (checker, stamps wanted); () an unstamped crate
ORDERS = {"a": (1, (RED,)), "r": (1, (RED, GREEN, RED)),
          "b": (2, (RED, GREEN)), "k": (2, (GREEN, RED, GREEN)),
          "x": (3, (GREEN, BLUE, RED)), "s": (3, (BLUE, RED, GREEN)), "t": (3, ())}
NAME = {RED: "RED", GREEN: "GREEN", BLUE: "BLUE", VIOLET: "VIOLET", LA: "a TEAL leaf", LB: "the other TEAL leaf",
        BLANK: "BLANK"}


def run(hung, cut, source):
    """The reads of one crate from `source` ("hall" or "returns"): [(checker, stamps, how many steps of its way came
    before)], and the way it went [(door, frame)]. `hung` {frame: door}; `cut` the BLANK's cut frame or None."""
    at = {d: f for f, d in hung.items()}
    stamps, reads, way = (), [], []
    frame = HALL_F if source == "hall" else RET_F
    for _ in range(40):
        door = hung.get(frame)
        if frame == cut:                         # the BLANK's far side: open onto where the BLANK hangs
            if BLANK not in at:
                return reads, way
            way.append((BLANK, at[BLANK]))
            nxt = at[BLANK]
        elif door is None or door == VIOLET:
            return reads, way
        elif door == BLANK:
            if cut is None:
                return reads, way                # (an uncut blank hangs nowhere: never so)
            way.append((BLANK, frame))
            nxt = cut
        elif door in (LA, LB):
            twin = LB if door == LA else LA
            way.append((door, frame))
            if at.get(twin) != BAY_F:
                return reads, way                # shut, or rocking between two belts' ends
            way.append((twin, BAY_F))
            reads.append((3, stamps, len(way)))
            return reads, way
        else:
            way.append((door, frame))
            nxt = None
        station = FAR[door] if nxt is None else CHUTE.get(nxt)
        if station is None:
            return reads, way                    # out onto a frame that is no belt's start (a chute's, or 106)
        colour, checker, outlet = STATION[station]
        stamps += (colour,)
        if len(stamps) > MOST:
            return reads, way
        if checker:
            reads.append((checker, stamps, len(way)))
        frame = outlet
    raise RuntimeError("no end")


def arrangements():
    """Every arrangement: ({frame: door}, the BLANK's cut frame or None)."""
    doors = (RED, GREEN, BLUE, VIOLET, LA, LB)
    for bay in (None, LA, LB):
        rest = [d for d in doors if d != bay]
        for outs in itertools.product([None] + rest, repeat=len(OUTLETS)):
            used = [d for d in outs if d is not None]
            if len(used) != len(set(used)):
                continue
            hung = {f: d for f, d in zip(OUTLETS, outs) if d is not None}
            if bay is not None:
                hung[BAY_F] = bay
            yield dict(hung), None
            for c in (RET_F, PCHUTE_F, KCHUTE_F):
                yield dict(hung), c
                for h in (RET_F, PCHUTE_F, KCHUTE_F):
                    if h != c:
                        yield {**hung, h: BLANK}, c


def filled(hung, cut):
    """{order: the way of the first crate that fills it}, from either hopper."""
    out = {}
    for source in ("hall", "returns"):
        reads, way = run(hung, cut, source)
        for key, (checker, want) in ORDERS.items():
            n = next((n for k, st, n in reads if (k, st) == (checker, want)), None)
            if key not in out and n is not None:
                out[key] = (source, way[:n])
    return out


def holds(line, hung, cut):
    for c, fs in line.items():
        if c == "cut":
            if any((cut if b == BLANK else None) not in gs for b, gs in fs.items()):
                return False
        elif not any(d == c and f in fs for f, d in hung.items()):
            return False
    return True


def main():
    import map_dispatch
    sights = map_dispatch.PUZZLE["sights"]
    checks = failed = 0
    ways = {k: set() for k in ORDERS}
    bad = {k: [] for k in ORDERS}
    n = 0
    for hung, cut in arrangements():
        n += 1
        got = filled(hung, cut)
        for key in ORDERS:
            if key in got:
                src, way = got[key]
                ways[key].add((src, tuple(way), cut if src == "returns" else None))
            said = any(holds(line, hung, cut) for line in sights[key]["lines"])
            if said != (key in got):
                bad[key].append((hung, cut, said))
    print(f"{n} arrangements of the doors in 101..108")
    for key in ORDERS:
        checker, want = ORDERS[key]
        print(f"order {key}: checker {checker} wants {', '.join(NAME[c] for c in want) or 'unstamped'}")
        seen = set()
        for src, way, cut in sorted(ways[key], key=repr):
            text = f"    from the {src}'s hopper: " + ", ".join(f"{NAME[d]} in {f}" for d, f in way) + (
                f" (BLANK cut at {cut})" if cut else "")
            if text not in seen:
                seen.add(text)
                print(text)
        checks += 1
        ok = not bad[key]
        failed += not ok
        print(f"lines_{key}={int(ok)}" + ("" if ok else f"  {len(bad[key])} differ, e.g. {bad[key][0]}"))
    # no crate of the hall's hopper fills a returns order, the TEAL leaves or not
    hall = [(h, c) for h, c in arrangements() if {"r", "k"} & {k for k, (s, _) in filled(h, c).items() if s == "hall"}]
    checks += 1
    failed += bool(hall)
    print(f"noHallCrateFillsAReturn={int(not hall)}" + (f"  e.g. {hall[0]}" if hall else ""))
    print(f"dispatchLines checks={checks} failed={failed}")
    return failed


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
