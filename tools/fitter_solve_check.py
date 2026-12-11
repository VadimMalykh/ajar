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
These run on the first graph (the lab before the building site: FIRST below, the PUZZLE without the site, BLANK IV
and the call box). Then the building site (PLAN.md, "The fitter's lab: the building site, a blank becomes a Stray
door"), on the PUZZLE as it is:
  (7) the same answer and the same count of door actions as the first graph; nothing stuck
  (8) what can be lost: the call box alone, and only where BLANK IV is gone (hung, and he did not step through)
  (9) BLANK IV never leaves the site (it leans there, is carried there, or is gone); no other door is ever there
  (10) without the squeeze (the hoarding's gap open to doors): how many states are stuck (the reason for the squeeze)
  and the site's own cases: only an uncut blank is hung there; one place to open onto is the player's move, two a
  draw; no other draw in a level with a site; pool_only leaves the far sides out of the pool.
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


B1, B2, B3, B4 = map_fitter.BLANK1, map_fitter.BLANK2, map_fitter.BLANK3, map_fitter.BLANK4
LAB = map_fitter.PUZZLE


def first_graph(p):
    """The lab before the building site: no site frame, no BLANK IV, no call box, nothing lost (complete)."""
    q = copy.deepcopy(p)
    for k in ("sites", "pool", "pool_only"):
        q.pop(k)
    del q["doors"][B4], q["names"][B4]
    q["walk"] = [w for w in q["walk"] if not {"site", "callbox"} & set(w[:2])]
    q["complete"] = True
    return q


P = first_graph(LAB)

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

# === the building site ================================================================================================
first = (actions, steps, seen)
actions, steps, seen, stuck = solve.solve(copy.deepcopy(LAB))
dist, back = solve.solve.dist, solve.solve.back
gone = solve.lost(LAB)
check("siteFirstGraphAsMain", first[0] == 11 and first[2] == 125902, f"the first graph: {first[0]} door actions, {first[2]} states")
# (7)
check("siteSameAnswer", actions == first[0] and steps == first[1], f"{actions} door actions, {seen} states")
check("siteNoneStuck", not stuck, f"{len(stuck)} stuck" + (f", e.g. {stuck[0]}" if stuck else ""))
# (8)
colours = sorted(LAB["doors"])
i4 = colours.index(B4)
live = [s for s in dist if not solve._won(LAB, s)]
ok = {s for s in dist if s[0] == "callbox"}
todo = list(ok)
while todo:
    for s in back.get(todo.pop(), ()):
        if s not in ok:
            ok.add(s)
            todo.append(s)
bad = [s for s in live if s not in ok]
check("siteLostOnlyTheCallBox", [w for w, _ in gone] == ["callbox"], ", ".join(w for w, _ in gone) or "nothing")
check("siteCallBoxLostOnlyWithBlankIVGone", bad and all(s[2][i4] == ("gone",) for s in bad),
      f"{len(bad)} of {len(live)} states not won cannot reach the call box; BLANK IV gone in all of them: "
      f"{all(s[2][i4] == ('gone',) for s in bad)}")
check("siteCallBoxReached", any(s[0] == "callbox" for s in dist) and not any(s[0] == "callbox" and s[2][i4] != ("gone",) for s in dist),
      "the call box only with BLANK IV gone (made a STRAY door and walked through)")
# (9)
where4 = {(s[2][i4], s[0] if s[2][i4] == ("carried",) else "") for s in dist}
check("siteBlankIVStaysInSite", where4 <= {(("lean", "site"), ""), (("carried",), "site"), (("gone",), "")}, str(sorted(where4)))
others = [s for s in dist if (s[0] == "site" and s[1] not in (None, B4))
          or any(loc == ("lean", "site") for c, loc in zip(colours, s[2]) if c != B4)]
check("siteNoOtherDoorInSite", not others, f"{len(others)} states" + (f", e.g. {others[0]}" if others else ""))
# (10)
q = copy.deepcopy(LAB)
q["walk"] = [w if not ({"site"} & set(w[:2]) and len(w) > 3) else w[:2] for w in q["walk"]]
a10, s10, n10, st10 = solve.solve(q)
check("siteWithoutSqueezeStuck", bool(st10), f"{a10} door actions, {n10} states, {len(st10)} stuck" + (f", e.g. {st10[0]}" if st10 else ""))

# the site's own cases, on a small graph: a shop and a site, a site frame, a stray place
SITE_G = dict(start="a", goal="exit", walk=[("a", "s"), ("s", "a"), ("c", "a")], frames={150: "a"}, sites={160: "s"},
              pool=["c"], pool_only=True, doors={B1: dict(blank=True, lean="s"), RED: dict(home="b", lean="a")},
              names=LAB["names"])
uncut = ("s", B1, (("lean", "a"), ("carried",)), (), 0, 0, 0, (), (), (None,))
moves = {w: n for _, w, n in solve._moves(SITE_G, uncut)}
made = moves.get("hang BLANK I in site 160: a STRAY door, gone")
through = moves.get("hang BLANK I in site 160: a STRAY door, through it to c")
check("siteTakesAnUncutBlank", made is not None and made[1] is None and made[2][1] == ("gone",) and made[0] == "s", str(made))
check("siteOnePlaceIsAMove", through is not None and through[0] == "c" and through[2][1] == ("gone",), str(through))
cutB = ("s", B1, (("lean", "a"), ("carried",)), (), 0, 0, 0, (), (), (150,))
redS = ("s", RED, (("carried",), ("lean", "s")), (), 0, 0, 0, (), (), (None,))
check("siteRefusesOtherDoors", not any("site" in w for _, w, _ in solve._moves(SITE_G, cutB))
      and not any("site" in w for _, w, _ in solve._moves(SITE_G, redS)), "a cut blank, RED: no move at the site")
two = dict(SITE_G, pool=["c", "d"], walk=SITE_G["walk"] + [("d", "a")])
check("siteTwoPlacesADraw", not any("through" in w for _, w, _ in solve._moves(two, uncut))
      and sorted(n[0] for n in solve._luck(two, uncut)) == ["c", "d"], str(sorted(n[0] for n in solve._luck(two, uncut))))
empty = ("a", None, (("lean", "a"), ("lean", "s")), (), 0, 0, 0, (), (), (None,))
check("siteNoOtherDraw", not list(solve._luck(SITE_G, empty)) and not list(solve._luck(SITE_G, uncut)), "")
notOnly = dict(two, pool_only=False)
check("sitePoolOnlyLeavesFarSidesOut", sorted(n[0] for n in solve._luck(notOnly, uncut)) == ["b", "c", "d"]
      and solve._places(SITE_G, dict(zip(sorted(SITE_G["doors"]), uncut[2])), {B1: None}, sorted(SITE_G["doors"])) == ["c"],
      f"without pool_only: {sorted(n[0] for n in solve._luck(notOnly, uncut))}")

print(f"fitterSolve checks={checks} failed={failed}")
