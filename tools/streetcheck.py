#!/usr/bin/env python3
"""The High Street, one place in two maps on one day (task same-town, 2026-12-28): MAP29 by day (11.45) against MAP30
THEN (15.30), the 14th. tools/squarecheck.py's comparison (its rules, its words) on another ground: MAP29's own
coordinates are the frame, MAP30 THEN is 8192 north of it, and there is no bus. What a script changes with the morning
in MAP29 (light, the blinds, the leaves of the ways by the hour) is not in its map: light is not compared, the ways by
the hour are OWN below.

  python3 tools/streetcheck.py [package] [--strict] [--all]     --strict: exit 1 on any difference that is not OWN"""
import os
import sys

import squarecheck as Q

Q.REACH = (1900, -4200, 2900, 60)
Q.BUS = (90000, 90000, 90001, 90001)                    # (none here)
# the forecourt and the street between the fronts, the safe deposit's wider pavement and its porch, the archway as far as
# both maps have it built and the store's dock's doorway to its gate
AREA = Q.AREA = [(2048, -3900, 2400, 48), (2400, -2944, 2480, -2048), (2400, -1280, 2768, -1184), (2036, -688, 2048, -560),
                 (2032, -2304, 2048, -1792)]
Q.PARTS = [("west front", [(1900, -4200, 2064, 60)]), ("east front", [(2384, -4200, 2900, 60)]),
           ("ground and pools", [(1900, -4200, 2900, 60)])]
Q.PART_ORDER = ["west front", "east front", "ground and pools", "bus body", "dressing"]
Q.OWED = {}
PLACES = [("MAP29", "THEN", (0, 0), False, "the morning after, 11.45"), ("MAP30", "THEN", (0, 8192), False, "15.30")]
Q.PIECE = 2                                             # (the porch's and the lamps' cuts lie 2 apart in the two maps)
# plain courses, the same whichever column they start at: the kerb's stones, the yard's brick, the archway's tiles, the
# safe deposit's piers' ashlar
PLAIN = ("AJ28DKB", "AJ4Y1W", "AJ4A1", "AJ29PR")
# what one of them has for its own (box in the frame, why)
OWN = [
    ((2024, -2312, 2047, -1784), "behind the hoarding: MAP29's building site, open ground entered by the gap (its secrets); "
                                 "MAP30's gap boarded up, the houses' front behind the hoarding"),
    ((2046, -2280, 2053, -2152), "the scaffold board: leaning beside the gap in MAP29, nailed across it in MAP30"),
    ((2030, -696, 2049, -552), "the store's dock's gate: its leaves folded back in MAP29 (the way in), shut in MAP30: its "
                               "board's hours"),
    ((2447, -1281, 2449, -1183), "the archway's iron gate: MAP29's stands open at night and is shut by Map29.Hours by day"),
    ((2760, -1288, 2776, -1176), "the archway's alley's end: MAP29's runs on to the yard, MAP30's stops before X2's chain"),
    ((2384, -1348, 2408, -1324), "MAP29's sign DOORS / BY THE ROOF, a clue to its night ways"),
    ((2464, -2764, 2488, -2740), "MAP29's sign DOORS / BY THE ROOF, the same"),
    ((2448, -2600, 2500, -2520), "MAP29's RED pattern in the hollow of the porch's pier (its puzzle's; seen from inside)"),
    ((2320, -4, 2352, 32), "the street clock by the gate: MAP29's on a steel post, the first of its wait's clocks "
                           "(squarecheck's OWN)"),
    ((2390, -2556, 2408, -2532), "the porch's clock: one picture, each map's own class (Map30PorchClock)"),
    ((2216, 40, 2360, 56), "the square's gateway: MAP29's bars, shut until the turn; MAP30's open (squarecheck's OWN)"),
]
# one thing under each map's own class
TWINS = {"Map29Signal": "Map30SignalOut", "Map29Board": "Map30Board"}


def seen(faces):
    """squarecheck's views less what is no difference here: which lines block (play), bands of no height, a plain
    course's columns; a line that shows nothing is no wall."""
    out = {}
    for key, (one, block, bands) in faces.items():
        bands = tuple((b[0], b[1], b[2], b[3], None, b[5]) if b[1] in PLAIN else b for b in bands if b[3] > b[2])
        if bands:
            out[key] = (one, False, bands)
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    pk3 = args[0] if args else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build", "ajar.pk3")
    Q.PLACES = PLACES
    Q.OWN = [("MAP30", "THEN", b, why) for b, why in OWN]
    Q.REFS = {"THEN": "MAP29"}
    z, pics, names, levels = Q.load(pk3)
    print("streetcheck: a map's own, set aside:")
    for b, why in OWN:
        print(f"  x {b[0]}..{b[2]}, y {b[1]}..{b[3]}: {why}")
    data = {lv.name: Q.analyse(lv, pics, names) for lv in levels}
    for d in data.values():
        d["faces"] = seen(d["faces"])
        d["dressing"] = [(TWINS.get(t[0], t[0]), *t[1:]) for t in d["dressing"]]
    ref, oth = levels
    entries = Q.compare(ref, oth, pics, names, data)
    unowed = Q.report([(ref, oth, entries)], show_all="--all" in sys.argv)
    n = sum(len(v) for v in Q.group(entries).values())
    print(f"streetcheck: MAP30 THEN's High Street against MAP29's by day: {n} differences that are not a map's own")
    return 1 if "--strict" in sys.argv and (n or unowed) else 0


if __name__ == "__main__":
    sys.exit(main())
