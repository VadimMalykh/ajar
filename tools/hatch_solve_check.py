"""The solver's rule for the hatch door, checked by hand (PLAN.md, "The hatch door lab"; tools/solve.py, "The hatch door").

    docker run --rm -u "$(id -u):$(id -g)" -e PYTHONDONTWRITEBYTECODE=1 -v "$PWD":/work -w /work ajar-tools \
        python3 tools/hatch_solve_check.py

One line per case, then `hatchSolve checks=N failed=0`:
  (a) the lab's PUZZLE (tools/map_hatch.py): solvable in 4 door actions, the sight on the way, nothing stuck, nothing
      lost; the cell is reached in no state that lacks the key "a"
  (b) without the sight: no solution
  (c) with `hatch` taken off the door (a colour door): the cell is reached without "a" (walked into through it); the
      numbers
  (d) a lure (a monster that follows the player through doors) does not follow through it; the old form of a lure
      (a move through a named door) is not offered through it
  (e) a dash does not run through it (with a colour door it does)
  (f) the thief: it takes the hatch door, carries it and hangs it as any door, and its zone does not pass it
  (g) the Stray pool: its far side is a place a Stray door may open onto only while it hangs nowhere
  (h) the refusals: a hatch door with times, a lift, `old`, or one that is also a clocked door, a Pair's leaf or a blank
"""
import copy
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import solve
import map_hatch

checks = failed = 0
H, RED = map_hatch.HATCH, 1


def check(name, ok, info=""):
    global checks, failed
    checks += 1
    failed += not ok
    print(f"{name}={int(bool(ok))}" + (f"  {info}" if info else ""))


def proof(p):
    actions, steps, seen, stuck = solve.solve(p)
    gone = solve.lost(p) if actions is not None else []
    return actions, steps, seen, stuck, gone


# (a) the lab
P = copy.deepcopy(map_hatch.PUZZLE)
actions, steps, seen, stuck, gone = proof(P)
check("labSolvableIn4", actions == 4, f"{actions} actions, {seen} states: " + "; ".join(steps))
check("labNoneStuck", not stuck, f"{len(stuck)} stuck" + (f", e.g. {stuck[0]}" if stuck else ""))
check("labNothingLost", not gone, ", ".join(w for w, _ in gone) or "nothing")
check("labShootsThroughTheHatch", any(s.startswith("shoot the target") for s in steps)
      and steps.index("hang HATCH in 101") < next(i for i, s in enumerate(steps) if s.startswith("shoot")), "; ".join(steps))
dist = solve.solve.dist
inCell = [s for s in dist if s[0] == "cell"]
check("labCellOnlyWithTheKey", inCell and all("a" in s[3] for s in inCell),
      f"{len(inCell)} states in the cell, {sum('a' not in s[3] for s in inCell)} of them without the key a")

# (b) without the sight
Q = copy.deepcopy(P)
del Q["sights"]
actions, steps, seen, stuck = solve.solve(Q)
check("noSightNoSolution", actions is None, f"{actions} actions, {seen} states")

# (c) a colour door instead (hatch taken off)
Q = copy.deepcopy(P)
Q["doors"][H] = dict(home="cell", lean="hall")
actions, steps, seen, stuck, gone = proof(Q)
noKey = [s for s in solve.solve.dist if s[0] == "cell" and "a" not in s[3]]
check("colourDoorWalksIntoTheCell", noKey and any(s.startswith("through HATCH to cell") for s in steps),
      f"{actions} actions, {seen} states, {len(stuck)} stuck, {len(noKey)} states in the cell without a: " + "; ".join(steps))

# (d) a lure: a monster in the hall that, brought to the cell, gives key b, which the way out needs
L = dict(start="hall", goal="exit", walk=[("hall", "exit", "b"), ("cell", "hall")], frames={101: "hall"},
         doors={H: dict(hatch=True, home="cell", lean="hall")}, lures=[dict(home="hall", to="cell", key="b")])
actions, steps, seen, stuck = solve.solve(L)
check("lureDoesNotFollow", actions is None, f"{actions} actions, {seen} states")
L2 = copy.deepcopy(L)
L2["doors"][H] = dict(home="cell", lean="hall")
actions, steps, seen, stuck = solve.solve(L2)
check("lureFollowsAColourDoor", actions == 2, f"{actions} actions: " + "; ".join(steps))
L3 = dict(start="hall", goal="exit", walk=[("cell", "exit", "b")], frames={101: "hall"},
          doors={H: dict(hatch=True, home="cell", frame=101)},
          lures=[dict(at="hall", door=H, frame=101, to="cell", key="b")])
actions, steps, seen, stuck = solve.solve(L3)
check("oldLureNotThroughIt", actions is None, f"{actions} actions, {seen} states")
L3["doors"][H] = dict(home="cell", frame=101)
actions, steps, seen, stuck = solve.solve(L3)
check("oldLureThroughAColourDoor", actions == 0, f"{actions} actions: " + "; ".join(steps))

# (e) a dash: the lever in the hall, the shutter beyond the hatch door's far side; 10 + 64 + 10 by the door
D = dict(start="hall", goal="yard", walk=[], frames={101: "hall"},
         doors={H: dict(hatch=True, home="cell", frame=101)},
         dash=dict(at="hall", to="yard", limit=100, legs={("lever", 101): 10, (200 + H, "shutter"): 10}))
actions, steps, seen, stuck = solve.solve(D)
check("dashNotThroughIt", actions is None, f"{actions} actions, {seen} states")
D["doors"][H] = dict(home="cell", frame=101)
actions, steps, seen, stuck = solve.solve(D)
check("dashThroughAColourDoor", actions == 0, f"{actions} actions: " + "; ".join(steps))

# (f) the thief, its zone the hall, seeing the cell: the hatch door hung in 101 by the map
T = dict(start="cell", goal="exit", walk=[("cell", "hall", "a"), ("hall", "cell", "a"), ("hall", "exit")],
         frames={101: "hall", 102: "hall"}, doors={H: dict(hatch=True, home="cell", frame=101)},
         thief=dict(zone="hall", sees=("cell",)))
start = ("cell", None, (("frame", 101),), (), 1, 0, 0, (), (), ())
dist, prev, back = solve._search(T, start, True)
took = any(s[2][0] == ("thief",) for s in dist)
hung = any(s[2][0] == ("frame", 102) for s in dist)
crossed = any(s[0] == "hall" for s in dist)
check("thiefTakesAndHangsIt", took and hung, f"taken {took}, hung in 102 {hung}, {len(dist)} states")
check("noBodyThroughIt", not crossed, f"the player in the hall in {sum(s[0] == 'hall' for s in dist)} states (no key a)")

# (g) the Stray pool: from the hall with empty hands; the far side ("cell") only while the hatch door hangs nowhere
# (frame 101 is in the porch: a draw from 102 in the hall; one from the frame the hatch door hangs in swaps it out, and
# then it hangs nowhere)
G = dict(start="hall", goal="exit", walk=[], frames={101: "porch", 102: "hall"}, pool=["yard"],
         doors={H: dict(hatch=True, home="cell", lean="night")})
leaning = ("hall", None, (("lean", "night"),), (), 0, 0, 0, (), (), ())
hanging = ("hall", None, (("frame", 101),), (), 0, 0, 0, (), (), ())
drawn = {s[0] for s in solve._luck(G, leaning)}
drawnHung = {s[0] for s in solve._luck(G, hanging)}
check("strayOntoItsFarSideWhileItHangsNowhere", "cell" in drawn and "yard" in drawn, f"drawn {sorted(drawn)}")
check("strayNotWhileItHangs", "cell" not in drawnHung and "yard" in drawnHung, f"drawn {sorted(drawnHung)}")

# (h) the refusals
base = copy.deepcopy(P)
for name, change in (("twins", dict(twins={101: 121})), ("befores", dict(befores={121: 141})), ("old", dict(old=True)),
                     ("lift", dict(lift=dict(car="hall", floors=["hall"], buttons={}))),
                     ("clock", "clock"), ("pair", "pair"), ("blank", "blank")):
    Q = copy.deepcopy(base)
    if isinstance(change, dict):
        Q.update(change)
    else:
        Q["doors"][H][change] = 1 if change == "pair" else True
    try:
        solve.solve(Q)
        check(f"refuses_{name}", False, "solved")
    except ValueError as e:
        check(f"refuses_{name}", "hatch" in str(e), str(e))

print(f"hatchSolve checks={checks} failed={failed}")
