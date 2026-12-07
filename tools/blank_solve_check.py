"""The solver's rule for the blank door, checked by hand (PLAN.md, "The blank door lab"; tools/solve.py, "The blank door").

    docker run --rm -u "$(id -u):$(id -g)" -e PYTHONDONTWRITEBYTECODE=1 -v "$PWD":/work ajar-tools \
        python3 tools/blank_solve_check.py

One line per case, then `blankSolve checks=N failed=0`:
  (a) the lab's PUZZLE (tools/map_blank.py): solvable in 5 door actions, nothing stuck, nothing lost
  (a3) the same with the pit's three frames as first drawn (105..107): what the solver says of it (not a check)
  (b) one frame in the pit and one blank: stuck (the blank cut in the pit)
  (c) the Stray pool: a cut blank's far side is a place a Stray door may open onto only while it hangs nowhere
  (d) the refusals: a blank with times, a lift, a thief, a nailer, or starting hung
  (e) the dash: a hung cut blank joins its frame and the frame it was cut at
  (f) MAP08's fitting shop: a list of dashes, each by its own lever; no_stray (no Stray door's draw from there)
"""
import copy
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import solve
import map_blank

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


B1, B2 = map_blank.BLANK1, map_blank.BLANK2

# (a) the lab
P = copy.deepcopy(map_blank.PUZZLE)
actions, steps, seen, stuck, gone = proof(P)
check("labSolvableIn5", actions == 5, f"{actions} actions, {seen} states: " + "; ".join(steps))
check("labNoneStuck", not stuck, f"{len(stuck)} stuck" + (f", e.g. {stuck[0]}" if stuck else ""))
check("labNothingLost", not gone, ", ".join(w for w, _ in gone) or "nothing")
check("labCutsOnTheWay", any(s.startswith("cut ") for s in steps), "; ".join(steps))
#     the long way, after the "bad" cut: BLANK I cut at 105 in the pit, in hand
bad = ("pit", B1, (("lean", "pit"), ("carried",), ("lean", "shop")), (), 0, 0, 0, (), (), (105, None))
reached = bad in solve.solve.dist
dist, prev, _ = solve._search(P, bad, False)
wins = [s for s in dist if solve._won(P, s)]
best = min(wins, key=dist.get) if wins else None
way, s = [], best
while s in prev:
    s, what = prev[s]
    way.append(what)
check("labLongWayAfterABadCut", reached and best is not None, f"{dist.get(best)} more door actions: " + "; ".join(way[::-1]))

# (a3) the pit with three frames, as the brief drew it
P3 = copy.deepcopy(map_blank.PUZZLE)
for f in [f for f, r in P3["frames"].items() if r == "pit" and f > 107]:
    del P3["frames"][f]
a3, s3, n3, st3, g3 = proof(P3)
print(f"info threePitFrames: {a3} actions, {n3} states, {len(st3)} stuck" + (f", e.g. {st3[0]}" if st3 else "")
      + f"; lost: {', '.join(w for w, _ in g3) or 'nothing'}")

# (b) one frame in the pit, one blank
P1 = copy.deepcopy(map_blank.PUZZLE)
for f in [f for f, r in P1["frames"].items() if r == "pit" and f != 105]:
    del P1["frames"][f]
del P1["doors"][B2]
a1, s1, n1, st1, g1 = proof(P1)
cutInPit = [s for s in st1 if s[-1] == (105,)]
check("onePitFrameSolvable", a1 == 5, f"{a1} actions")
check("onePitFrameStuck", bool(st1) and bool(cutInPit), f"{len(st1)} stuck, {len(cutInPit)} with the blank cut at 105, e.g. "
      f"{cutInPit[0] if cutInPit else st1[:1]}")
check("onePitFrameLosable", any(w == "night" for w, _ in g1) or bool(st1), ", ".join(w for w, _ in g1) or "nothing")

# (c) the Stray pool
PC = dict(start="hall", goal="exit", walk=[("hall", "room"), ("room", "hall")], frames={101: "hall", 102: "room", 103: "hall"},
          doors={B1: dict(blank=True, lean="hall")}, pool=["yard"], names=map_blank.PUZZLE["names"])
#     the blank cut at 102 (the room) and hung at 103 (the hall); the player in the hall, empty hands
hungState = ("hall", None, (("frame", 103),), (), 0, 0, 0, (), (), (102,))
draws = list(solve._luck(PC, hungState))
emptyHanded = sorted({s[0] for s in draws if s[1] is None})
swappedOut = sorted({s[0] for s in draws if s[1] == B1})
check("poolNotWhileHung", "room" not in emptyHanded and "yard" in emptyHanded, f"drawn from the empty frame 101: {emptyHanded}")
check("poolWhileHangingNowhere", "room" in swappedOut, f"the Stray swapped in at 103, the blank in hand: {swappedOut}")
uncutState = ("hall", None, (("lean", "hall"),), (), 0, 0, 0, (), (), (None,))
check("poolNotUncut", all(s[0] == "yard" for s in solve._luck(PC, uncutState)),
      f"uncut: {sorted({s[0] for s in solve._luck(PC, uncutState)})}")
spentFrame = [s for s in solve._luck(PC, ("room", None, (("frame", 103),), (), 0, 0, 0, (), (), (102,)))]
check("poolNoStrayInTheSpentFrame", not spentFrame, f"{len(spentFrame)} draws from the room, whose only frame is spent")
a, st, n, stuck, gone = proof(PC)
print(f"info poolGraph: {n} states, {len(stuck)} stuck (no goal: a graph for the draws only)")

# (d) the refusals
for name, extra in (("times", dict(twins={101: 121}, frames={**PC["frames"], 121: "room"})),
                    ("befores", dict(befores={101: 141}, frames={**PC["frames"], 141: "room"})),
                    ("lift", dict(lift=dict(car="room", floors=["hall"], buttons={}))),
                    ("thief", dict(thief=dict(zone="hall"))),
                    ("nailer", dict(nailer=dict(zone="hall"))),
                    ("startsHung", dict(doors={B1: dict(blank=True, frame=101)}))):
    q = dict(PC, **extra)
    q.pop("pool", None)
    try:
        solve.solve(q)
        check(f"refuses_{name}", False, "solved")
    except ValueError as e:
        check(f"refuses_{name}", "blank" in str(e), str(e))

# (e) the dash: a lever, a shutter, the blank cut at 106 and hung at 105: lever -> 105 -> (the door) 106 -> shutter
dash = dict(at="hall", to="room", limit=300, legs={("lever", 105): 100, (106, "shutter"): 100})
check("dashByTheCutFrame", solve._run(dash, {105: B1}, {B1: 106}) == 264, f"run {solve._run(dash, {105: B1}, {B1: 106})}")
check("dashNotByColour", solve._run(dash, {105: B1}) > 300, f"without the cut frame: {solve._run(dash, {105: B1})}")

# (f) MAP08's fitting shop (tools/map_hinges8.py): a list of dashes, each with its own lever, and no_stray
office = dict(at="hall", to="yard", limit=300, legs={("lever", "shutter"): 900})          # never on foot
shop = dict(at="room", to="cage", limit=300, legs={("lever", 102): 100, (103, "shutter"): 100})
PF = dict(PC, dash=[office, shop], frames={101: "hall", 102: "room", 103: "room"})
check("dashListBoth", solve._dashes(PF) == (office, shop) and solve._dashes(dict(PC, dash=shop)) == (shop,))
#     the blank cut at 103 and hung at 102, the player in the room: the shop's dash runs (its lever, through the
#     blank) and the office's does not, from the hall neither (no door on its way)
inRoom = ("room", None, (("frame", 102),), (), 0, 0, 0, (), (), (103,))
inHall = ("hall",) + inRoom[1:]
runs = [w for _, w, _ in solve._moves(PF, inRoom) if w.startswith("pull the lever")]
runsHall = [w for _, w, _ in solve._moves(PF, inHall) if w.startswith("pull the lever")]
check("dashListEachItsOwn", runs == ["pull the lever and run to cage"] and not runsHall, f"from the room {runs}, from the hall {runsHall}")
#     no_stray: no draw from a frame in such a region; from the others as before
PN = dict(PC, frames={101: "hall", 102: "room", 103: "room"}, no_stray=["room"])
roomEmpty = ("room", None, (("lean", "hall"),), (), 0, 0, 0, (), (), (None,))
hallEmpty = ("hall",) + roomEmpty[1:]
check("noStrayNoDrawThere", not list(solve._luck(PN, roomEmpty)) and list(solve._luck(dict(PN, no_stray=[]), roomEmpty))
      and list(solve._luck(PN, hallEmpty)), f"from the room {len(list(solve._luck(PN, roomEmpty)))} draws, "
      f"without no_stray {len(list(solve._luck(dict(PN, no_stray=[]), roomEmpty)))}, from the hall {len(list(solve._luck(PN, hallEmpty)))}")

print(f"blankSolve checks={checks} failed={failed}")
