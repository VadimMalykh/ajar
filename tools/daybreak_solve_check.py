"""The solver's rule for one day passing, checked by hand (tools/solve.py, "One day passing"; MAP29's fourth version).

    python3 tools/daybreak_solve_check.py

One line per case, then `daybreakSolve checks=N failed=0`:
  (a) a night place lost BEFORE the night's work is done (a drop out of the night's rooms, nothing hung): reported
  (b) a day place lost by day (a drop away from it, by day): reported
  (c) a night place lost only once the night's work is done (a drop that opens only with the door hung, as MAP29's X1
      with both lines hung): not reported, though the morning is not due yet where he lands
  (d) the morning forced: where it is due it is the only move, costs no action and is printed as its own line
  (e) the refusals
"""
import copy
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import solve                                     # noqa: E402

checks = failed = 0
D = 1                                            # the one door, and its frame's id
NIGHT, DAY = {"hour": "night"}, {"hour": "day"}


def check(name, ok, info=""):
    global checks, failed
    checks += 1
    failed += not ok
    print(f"{name}={int(bool(ok))}" + (f"  {info}" if info else ""))


def proof(p):
    actions, steps, seen, stuck = solve.solve(p)
    gone = sorted(w for w, _ in solve.lost(p)) if actions is not None else None
    return actions, steps, len(stuck), gone


def level(walk, at, frame_in, lean):
    return dict(start="A", goal="G", walk=walk, frames={D: frame_in}, doors={D: dict(home="C", lean=lean)},
                daybreak=dict(hours=("night", "day"), at=at, hung={D: D}))


# (a) A, with the side room S open at night; a drop into B, where the door leans and hangs; by day B out to G
PA = level([("A", "S", "", "", NIGHT), ("S", "A", "", "", NIGHT), ("A", "B"), ("B", "G", "", "", DAY)],
           ("B",), "B", "B")
a = proof(PA)
check("nightLostBeforeTheWork", a[0] == 2 and a[2] == 0 and a[3] == ["A", "S"], f"{a[0]} actions, {a[2]} stuck, lost {a[3]}")

# (b) the morning in A once the door hangs there; by day the side room Q, and a drop to R, which leads out
PB = level([("A", "Q", "", "", DAY), ("Q", "A", "", "", DAY), ("A", "R", "", "", DAY), ("R", "G")], ("A",), "A", "A")
b = proof(PB)
check("dayLostByDay", b[0] == 2 and b[2] == 0 and "Q" in b[3], f"{b[0]} actions, {b[2]} stuck, lost {b[3]}")

# (c) as (a), but the drop opens only with the door hung (in A); he lands in X, the morning comes in B, next to it
PC = level([("A", "S", "", "", NIGHT), ("S", "A", "", "", NIGHT), ("A", "X", "", "", {"hung": (D, D)}), ("X", "B"),
            ("B", "G", "", "", DAY)], ("B",), "A", "A")
c = proof(PC)
check("nightGoneAfterTheWork", c[0] == 2 and c[2] == 0 and c[3] == [], f"{c[0]} actions, {c[2]} stuck, lost {c[3]}")
#     ... though S cannot be reached from X, a night state where the morning is not due: the rule keeps it out of
#     lost(), not the graph
inX = ("X", None, (("frame", D),), (), 0, 0, 0, (), (), ())
seen, todo = {inX}, [inX]
while todo:
    for _, _, n in solve._moves(PC, todo.pop()):
        if n not in seen:
            seen.add(n)
            todo.append(n)
check("nightGoneAfterTheWorkByTheRule", inX in solve.solve.dist and not any(s[0] == "S" for s in seen),
      f"from X: {sorted({s[0] for s in seen})}")

# (d) the morning: in B with the door hung at night, the one move; printed as its own line
dueB = ("B", None, (("frame", D),), (), 0, 0, 0, (), (), ())
moves = list(solve._moves(PA, dueB))
check("morningForced", [(m[0], m[1]) for m in moves] == [(0, "the day comes")] and "@day" in moves[0][2][3],
      f"{[(m[0], m[1]) for m in moves]}")
check("morningPrinted", "the day comes" in a[1] and a[1].index("the day comes") == a[1].index("hang 1 in 1") + 1,
      "; ".join(a[1]))
check("wayByHour", not any(w.startswith("walk to S") for _, w, _ in solve._moves(PA, ("A",) + dueB[1:3] + (("@day",),) + dueB[4:])),
      "S shut by day")

# (e) refusals
for name, change in (("thief", dict(thief=dict(zone="A"))), ("nailer", dict(nailer=dict(zone="A"))),
                     ("pool", dict(pool=["A"])), ("old", dict(old=True)), ("twins", dict(twins={D: 21})),
                     ("hourWithoutDaybreak", dict(daybreak=None)), ("keyAt", dict(keys={"@x": "A"}))):
    p = copy.deepcopy(PA)
    p.update(change)
    if p.get("daybreak") is None:
        del p["daybreak"]
    try:
        solve.solve(p)
        check(f"refused_{name}", False, "not refused")
    except ValueError as e:
        check(f"refused_{name}", True, str(e))

print(f"daybreakSolve checks={checks} failed={failed}")
