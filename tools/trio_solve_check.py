"""The solver's rule for the Trio, checked by hand (PLAN.md, "The Trio lab"; tools/solve.py, "The Trio").

    docker run --rm -u "$(id -u):$(id -g)" -e PYTHONDONTWRITEBYTECODE=1 -v "$PWD":/work -w /work ajar-tools \
        python3 tools/trio_solve_check.py

One line per case, then `trioSolve checks=N failed=0`. Small worlds of three rooms a, b, c with frames 1 (in a), 2 (in
b), 3 (in c), and the lab's own PUZZLE (tools/map_trio.py):
  (a) rule A ("ring"), I and II hung: through I from a to b; not back through II (shut); no link from b at all
  (b) rule B ("next"), I and II hung: a Pair, each way
  (c) all three hung, either rule: the ring one way, a to b to c to a, and never back
  (d) rule B, the third taken down again: the Pair is back (the moves out of the state with two hung)
  (e) a lure (a monster that follows through doors) follows one way only
  (f) a dash does not run through a leaf (not modelled)
  (g) the lab under rule A and rule B: the numbers, the solution, nothing stuck, nothing lost; the level's own PUZZLE
      in rule B (the game's rule, Vadim 2026-12-09); without the Trio no solution; the trap of rule A (II alone, up to the loft, III shut: off by the squeeze with empty hands, and never
      with RED in hand)
  (h) the refusals: times, old, a lift, a thief, a nailer; a leaf that is a clocked door, a Pair's leaf, a blank, a
      hatch door, or has a home; two leaves only; no trio_rule
"""
import copy
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import ajarmap
import map_trio
import solve

checks = failed = 0
I, II, III = (ajarmap.trio_key(1, i) for i in (1, 2, 3))
RED = ajarmap.RED


def check(name, ok, info=""):
    global checks, failed
    checks += 1
    failed += not ok
    print(f"{name}={int(bool(ok))}" + (f"  {info}" if info else ""))


def world(rule, where, **more):
    """Three rooms a, b, c with frames 1, 2, 3 and the trio's leaves where `where` says (frame ids or regions)."""
    return dict(start="a", goal="exit", walk=[], frames={1: "a", 2: "b", 3: "c"}, trio_rule=rule,
                doors=ajarmap.trio_leaves(1, *where), names=ajarmap.trio_names(1), **more)


def walks(p, here, locs):
    """The places a walk through a hung door takes the player to from `here`, the doors as `locs` (by key order)."""
    s = (here, None, tuple(locs), (), 0, 0, 0, (), (), ())
    return sorted(n[0] for cost, what, n in solve._moves(p, s) if what.startswith("through"))


F = lambda f: ("frame", f)
L = lambda r: ("lean", r)

# (a) rule A, I in 1 (a) and II in 2 (b), III leaning in c
P = world("ring", (1, 2, "c"))
check("ringTwoOneWay", walks(P, "a", (F(1), F(2), L("c"))) == ["b"] and walks(P, "b", (F(1), F(2), L("c"))) == [],
      f"from a {walks(P, 'a', (F(1), F(2), L('c')))}, from b {walks(P, 'b', (F(1), F(2), L('c')))}")
check("ringTwoOtherWay", walks(P, "b", (L("a"), F(2), F(3))) == ["c"] and walks(P, "c", (L("a"), F(2), F(3))) == [],
      f"II in 2, III in 3: from b {walks(P, 'b', (L('a'), F(2), F(3)))}, from c {walks(P, 'c', (L('a'), F(2), F(3)))}")
check("ringIAndIIIOnlyIIItoI", walks(P, "c", (F(1), L("b"), F(3))) == ["a"] and walks(P, "a", (F(1), L("b"), F(3))) == [],
      f"I in 1, III in 3: from c {walks(P, 'c', (F(1), L('b'), F(3)))}, from a {walks(P, 'a', (F(1), L('b'), F(3)))}")
check("ringOneAloneShut", all(walks(P, r, (F(1), L("b"), L("c"))) == [] for r in "abc"), "I alone in 1: no walk")

# (b) rule B, the same two: a Pair
Q = world("next", (1, 2, "c"))
check("nextTwoAPair", walks(Q, "a", (F(1), F(2), L("c"))) == ["b"] and walks(Q, "b", (F(1), F(2), L("c"))) == ["a"],
      f"from a {walks(Q, 'a', (F(1), F(2), L('c')))}, from b {walks(Q, 'b', (F(1), F(2), L('c')))}")
check("nextIAndIIIAPair", walks(Q, "a", (F(1), L("b"), F(3))) == ["c"] and walks(Q, "c", (F(1), L("b"), F(3))) == ["a"],
      f"I in 1, III in 3: from a {walks(Q, 'a', (F(1), L('b'), F(3)))}, from c {walks(Q, 'c', (F(1), L('b'), F(3)))}")
check("nextOneAloneShut", all(walks(Q, r, (L("a"), F(2), L("c"))) == [] for r in "abc"), "II alone in 2: no walk")

# (c) all three hung: the ring one way, either rule
for rule in ("ring", "next"):
    R = world(rule, (1, 2, 3))
    got = {r: walks(R, r, (F(1), F(2), F(3))) for r in "abc"}
    check(f"{rule}ThreeTheRing", got == {"a": ["b"], "b": ["c"], "c": ["a"]}, str(got))
    got = {r: walks(R, r, (F(2), F(3), F(1))) for r in "abc"}     # I in 2, II in 3, III in 1
    check(f"{rule}ThreeTheRingMoved", got == {"b": ["c"], "c": ["a"], "a": ["b"]}, str(got))

# (d) rule B: all three hung, then one taken down (in the hand): the other two a Pair; the moves from the state
Q = world("next", (1, 2, 3))
s = ("c", None, (F(1), F(2), F(3)), (), 0, 0, 0, (), (), ())
down = [n for cost, what, n in solve._moves(Q, s) if what == f"unhinge BLACK III from 3"]
check("nextTakeDownGivesThePairBack", down and walks(Q, "a", down[0][2]) == ["b"] and walks(Q, "b", down[0][2]) == ["a"],
      f"after unhinging III: from a {walks(Q, 'a', down[0][2]) if down else '-'}, from b {walks(Q, 'b', down[0][2]) if down else '-'}")

# (e) a lure: a monster in a that, brought to b, gives key k, which the way out (from a) needs; I in 1, II in 2
lure = dict(home="a", to="b", key="k")
W = world("ring", (1, 2, "c"), lures=[lure])
W["walk"] = [("a", "exit", "k")]
actions, steps, seen, stuck = solve.solve(W)
check("lureCannotComeBackOneWay", actions is None, f"{actions} actions, {seen} states (into b with it, no way back)")
W2 = copy.deepcopy(W)
W2["doors"][III]["lean"] = "a"
W2["walk"] += [("b", "a")]
actions, steps, seen, stuck = solve.solve(W2)
check("lureFollowsOneWay", actions == 0 and any("the monster behind (key k)" in s for s in steps), f"{actions} actions: " + "; ".join(steps))
W3 = world("ring", (2, 1, "c"), lures=[lure], stays={1: II, 2: I})     # I in 2 (b), II in 1 (a), for good: b to a only
W3["walk"] = [("a", "exit", "k"), ("a", "b"), ("b", "a")]
actions, steps, seen, stuck = solve.solve(W3)
check("lureNotAgainstTheLink", actions is None, f"{actions} actions, {seen} states (the link b to a only: the lure never reaches b)")
W4 = world("ring", (1, 2, "c"), lures=[lure], stays={1: I, 2: II})     # the control: I in 1 (a), II in 2 (b): a to b
W4["walk"] = [("a", "exit", "k"), ("b", "a")]
actions, steps, seen, stuck = solve.solve(W4)
check("lureWithTheLink", actions == 0, f"{actions} actions: " + "; ".join(steps))

# (f) a dash: the lever in a, the shutter in b; 10 + 64 + 10 through a hung leaf if it were a run
D = world("next", (1, 2, "c"), dash=dict(at="a", to="yard", limit=100, legs={("lever", 1): 10, (2, "shutter"): 10}))
s = ("a", None, (F(1), F(2), L("c")), (), 0, 0, 0, (), (), ())
check("dashNotThroughALeaf", not any(w.startswith("pull the lever") for c, w, n in solve._moves(D, s)), "not modelled")

# (g) the lab, under both rules
lab = {}
for rule in ("ring", "next"):
    P = copy.deepcopy(map_trio.PUZZLE)
    P["trio_rule"] = rule
    actions, steps, seen, stuck = solve.solve(P)
    gone = solve.lost(P) if actions is not None else []
    lab[rule] = (actions, steps, seen, stuck, gone)
    print(f"info lab {rule}: solvable in {actions} door actions, {seen} states, {len(stuck)} stuck; can be lost for good: "
          f"{', '.join(w for w, _ in gone) or 'nothing'}")
    for st in steps:
        print("info     " + st)
check("labRingIn6", lab["ring"][0] == 6, f"{lab['ring'][0]} actions")
check("labNextIn4", lab["next"][0] == 4, f"{lab['next'][0]} actions")
check("labNoneStuck", not lab["ring"][3] and not lab["next"][3], f"{len(lab['ring'][3])} and {len(lab['next'][3])} stuck")
check("labNothingLost", not lab["ring"][4] and not lab["next"][4], "nothing, under both rules")
check("labRingUpByIIDownByIII", "through BLACK II to loft" in lab["ring"][1] and "through BLACK III to hall" in lab["ring"][1],
      "; ".join(lab["ring"][1]))
check("labNextOneLeafEnough", sum(s.startswith("hang BLACK") for s in lab["next"][1]) == 1, "; ".join(lab["next"][1]))
check("labStartsInRuleB", map_trio.PUZZLE["trio_rule"] == "next", map_trio.PUZZLE["trio_rule"])
P = copy.deepcopy(map_trio.PUZZLE)
for k in (I, II, III):
    del P["doors"][k]
actions, steps, seen, stuck = solve.solve(P)
check("labNoTrioNoSolution", actions is None, f"{actions} actions, {seen} states")
# the trap of rule A: II alone hung in 101, the player on the loft with empty hands; III in 105 is shut
P = copy.deepcopy(map_trio.PUZZLE)
P["trio_rule"] = "ring"
locs = {RED: L("loft"), I: L("hall"), II: F(101), III: F(105)}
order = sorted(P["doors"])
s = ("loft", None, tuple(locs[c] for c in order), (), 0, 0, 0, (), (), ())
ways = [w for c, w, n in solve._moves(P, s) if w.startswith(("through", "walk"))]
check("trapIIAloneOffBySqueeze", ways == ["walk to hall (squeeze)"], "from the loft: " + "; ".join(ways))
s2 = ("loft", RED, tuple(("carried",) if c == RED else locs[c] for c in order), (), 0, 0, 0, (), (), ())
ways = [w for c, w, n in solve._moves(P, s2) if w.startswith(("through", "walk"))]
check("trapNoWayDownWithRed", ways == [], "with RED in hand: " + ("; ".join(ways) or "none"))
s3 = ("hall", None, tuple(locs[c] for c in order), (), 0, 0, 0, (), (), ())
check("trapUpByII", "loft" in [n[0] for c, w, n in solve._moves(P, s3) if w.startswith("through")], "II in 101 opens onto III's frame")

# (h) the refusals
base = world("ring", (1, 2, "c"))
cases = (("twins", dict(twins={1: 21})), ("befores", dict(befores={21: 41})), ("old", dict(old=True)),
         ("lift", dict(lift=dict(car="a", floors=["a"], buttons={}))), ("thief", dict(thief=dict(zone="a"))),
         ("nailer", dict(nailer=dict(zone="a"))), ("clock", "clock"), ("pair", "pair"), ("blank", "blank"),
         ("hatch", "hatch"), ("home", "home"), ("twoLeaves", "two"), ("noRule", "rule"))
for name, change in cases:
    Q = copy.deepcopy(base)
    if isinstance(change, dict):
        Q.update(change)
    elif change == "two":
        del Q["doors"][III]
    elif change == "rule":
        del Q["trio_rule"]
    else:
        Q["doors"][I][change] = "b" if change == "home" else II if change == "pair" else True
    try:
        solve.solve(Q)
        check(f"refuses_{name}", False, "solved")
    except ValueError as e:
        check(f"refuses_{name}", "Trio" in str(e), str(e))

print(f"trioSolve checks={checks} failed={failed}")
