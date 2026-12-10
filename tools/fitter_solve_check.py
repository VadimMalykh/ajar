"""The fitter's lab's model, checked (tools/map_fitter.py PUZZLE; tools/solve.py, "The fitter's rules").

    docker run --rm -u "$(id -u):$(id -g)" -e PYTHONDONTWRITEBYTECODE=1 -v "$PWD":/work -w /work ajar-tools \
        python3 tools/fitter_solve_check.py

One line per case, then `fitterSolve checks=N failed=0`:
  (1) the lab: solvable, the shortest solution printed (11 door actions)
  (2) nothing stuck, nothing lost
  (3) each line necessary: no solution with any one pattern gone (and its frame), none with two blanks
  (4) the way-out door in the bays: without VIOLET in the three `only` tuples, how many states are stuck (many: why
      the exception is there)
  (5) the rack has three stands: with two, how many are stuck (some)
  (6) the plates: with the bays taking any door (no `only`), how short the solution is (about 5)
  and the rules' own cases: a pattern takes no door; `only` by a cut blank's colour; a stand holds any door.
"""
import copy
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import solve
import map_fitter
from ajarmap import RED, BLUE, VIOLET

checks = failed = 0


def check(name, ok, info=""):
    global checks, failed
    checks += 1
    failed += not ok
    print(f"{name}={int(bool(ok))}" + (f"  {info}" if info else ""))


def proof(p):
    actions, steps, seen, stuck = solve.solve(p)
    gone = solve.lost(p) if actions is not None else []
    return actions, steps, seen, stuck, gone


B1, B2, B3 = map_fitter.BLANK1, map_fitter.BLANK2, map_fitter.BLANK3
P = map_fitter.PUZZLE

# (1), (2) the lab
actions, steps, seen, stuck, gone = proof(copy.deepcopy(P))
check("labSolvableIn11", actions == 11, f"{actions} door actions, {seen} states")
for s in steps:
    print("    " + s)
check("labNoneStuck", not stuck, f"{len(stuck)} stuck" + (f", e.g. {stuck[0]}" if stuck else ""))
check("labNothingLost", not gone, ", ".join(w for w, _ in gone) or "nothing")
check("labRedGoesDown", any(s == "cut BLANK III at 151" for s in steps) and steps.index("walk to lobby") > steps.index("cut BLANK III at 151"),
      "RED cut in the hall, then down into the lobby")

# (3) each line necessary
for f in sorted(P["patterns"]):
    q = copy.deepcopy(P)
    del q["patterns"][f], q["frames"][f]
    a, *_ = solve.solve(q)
    check(f"needsPattern{f}", a is None, f"without pattern {f}: {a}")
for gone_blank in (B1, B2, B3):
    q = copy.deepcopy(P)
    del q["doors"][gone_blank]
    a, *_ = solve.solve(q)
    check(f"needsThreeBlanks_no{q['names'][gone_blank].replace(' ', '')}", a is None, f"two blanks: {a}")

# (4) the way-out door in the bays
q = copy.deepcopy(P)
q["only"] = {f: tuple(x for x in t if x != VIOLET) for f, t in q["only"].items()}
a, s4, n4, st4, g4 = proof(q)
check("withoutVioletInTheBaysStuck", bool(st4), f"{a} actions, {n4} states, {len(st4)} stuck" + (f", e.g. {st4[0]}" if st4 else "")
      + f"; lost: {', '.join(w for w, _ in g4) or 'nothing'}")

# (5) three stands
q = copy.deepcopy(P)
del q["stands"][303]
a, s5, n5, st5, g5 = proof(q)
check("twoStandsStuck", bool(st5), f"{a} actions, {n5} states, {len(st5)} stuck" + (f", e.g. {st5[0]}" if st5 else ""))

# (6) the plates
q = copy.deepcopy(P)
del q["only"]
a, s6, n6, st6, g6 = proof(q)
check("anyDoorInTheBaysShorter", a is not None and a < actions, f"{a} door actions, {n6} states, {len(st6)} stuck: " + "; ".join(s6))

# the rules' own cases, on a small graph: a blank, a pattern, a bay, a stand
SMALL = dict(start="a", goal="exit", walk=[("a", "b"), ("b", "a")], frames={150: "a", 151: "a", 102: "b", 103: "b"},
             patterns={150: BLUE, 151: None}, only={102: (BLUE,)}, stands={301: "b"},
             doors={B1: dict(blank=True, lean="a"), RED: dict(home="b", lean="a")}, names=P["names"])
start = ("a", B1, (("lean", "a"), ("carried",)), (), 0, 0, 0, (), (), (None,))
moves = [w for _, w, _ in solve._moves(SMALL, start)]
check("patternCutsUncut", "cut BLANK I at 150" in moves and "cut BLANK I at 151" in moves, "; ".join(moves))
redHeld = ("a", RED, (("carried",), ("lean", "a")), (), 0, 0, 0, (), (), (None,))
moves = [w for _, w, _ in solve._moves(SMALL, redHeld)]
check("patternTakesNoDoor", not any(w.endswith(" 150") or w.endswith(" 151") for w in moves), "; ".join(moves))
cutBlue = ("b", B1, (("lean", "a"), ("carried",)), (), 0, 0, 0, (), (), (150,))
cutPlain = ("b", B1, (("lean", "a"), ("carried",)), (), 0, 0, 0, (), (), (151,))
cutFrame = ("b", B1, (("lean", "a"), ("carried",)), (), 0, 0, 0, (), (), (103,))
inBay = lambda s: "hang BLANK I in 102" in [w for _, w, _ in solve._moves(SMALL, s)]
check("onlyByColour", inBay(cutBlue) and not inBay(cutPlain) and not inBay(cutFrame),
      f"cut at the BLUE pattern {inBay(cutBlue)}, at the plain one {inBay(cutPlain)}, at a plain frame {inBay(cutFrame)}")
plainBay = dict(SMALL, only={102: ("plain",)})
check("onlyPlain", "hang BLANK I in 102" in [w for _, w, _ in solve._moves(plainBay, cutPlain)]
      and "hang BLANK I in 102" not in [w for _, w, _ in solve._moves(plainBay, cutBlue)]
      and "hang BLANK I in 102" not in [w for _, w, _ in solve._moves(plainBay, cutFrame)], "")
uncutAtStand = ("b", B1, (("lean", "a"), ("carried",)), (), 0, 0, 0, (), (), (None,))
moves = {w: n for _, w, n in solve._moves(SMALL, uncutAtStand)}
put = moves.get("put BLANK I on stand 301")
check("standTakesAnUncutBlank", put is not None and put[1] is None and put[2][1] == ("stand", 301), str(put))
moves = {w: n for _, w, n in solve._moves(SMALL, put)}
take = moves.get("take BLANK I off stand 301")
check("standGivesItBack", take is not None and take[1] == B1 and take[2][1] == ("carried",), str(take))
blankOn = ("b", RED, (("carried",), ("stand", 301)), (), 0, 0, 0, (), (), (None,))     # (doors in key order: RED, BLANK I)
moves = {w: n for _, w, n in solve._moves(SMALL, blankOn)}
swap = moves.get("swap BLANK I for RED on stand 301")
check("standSwaps", swap is not None and swap[1] == B1 and swap[2] == (("stand", 301), ("carried",)), str(swap))
for name, extra in (("thief", dict(thief=dict(zone="a"))), ("lift", dict(lift=dict(car="b", floors=["a"], buttons={})))):
    try:
        solve.solve(dict(SMALL, doors={RED: dict(home="b", lean="a")}, patterns={}, **extra))
        check(f"standRefuses_{name}", False, "solved")
    except ValueError as e:
        check(f"standRefuses_{name}", "stand" in str(e), str(e))

print(f"fitterSolve checks={checks} failed={failed}")
