"""MAP21's goods lift alone (tools/map_longrun.py, section 7b): a small model of the room beside the main chain, in the
manner of tools/puzzle_night.py. tools/puzzle21.py does not have the room (its proof is at its limit): this shows that
the room needs nothing of it, since whoever goes in comes out again, at both times, with what he carries.

    python3 tools/puzzle21_lift.py          the model as built: states, stuck, lost
    python3 tools/puzzle21_lift.py all      that, and variants: which part keeps him from being shut in
    python3 tools/puzzle21_lift.py map      that, held to the map as built (it imports tools/map_longrun.py)

It takes under a second (`map`: as long as MAP21 takes to make). Exit 1 when a line fails.

Regions, N NOW and T THEN:
  corridor  N the corridor, T its pocket before the night grille: frames 103 / 123 and 104 / 124, and the only way in
  landing   level with the corridor
  car       on the car, at whichever end it stands; the car down, that is the shaft's floor
  office    level with the landing, over the shaft
  stores    at the shaft's foot, open to it while the car is down
  stair     NOW only: between the stores' back door and the corridor's wall; both its doors open from inside

The cause "lift" (0 down, found; 1 up) is one floor at both times. THEN a lever on the landing, in the office, in the
stores and on the car's own post turns it over, and so does the target on the landing's north wall: hit THEN, or from
the corridor NOW through the clocked door hung in 104. NOW the levers are dead. A shot may still be on its way when the
player has walked on, so with the door in 104 the car may turn over while he is anywhere NOW.

Doors: the clocked door (C), in hand or hung in 103 or 104, where it joins the corridor to its pocket; and D, any other
door. A door is put down only into a frame or onto a stand, and the room has neither (`map` looks), so inside it the
hand never changes; D is taken up and left only in the corridor NOW, where the main chain's proof has it.

A way that is not always there (a Doom door still open behind him, a shot under way) is a "may": it counts for where
the player can get to, never for how he gets out.
"""
import sys
from collections import deque

ROOM = ("landing", "car", "office", "stores", "stair")
LEVERS = ("landing", "office", "stores", "car")
DOOR_THINGS = {20001, 20002, 20561, 20384}      # a frame, a door, the stands (ajarmap FRAME_T, DOOR_T, STAND_T; night.zs)
START = ("corridorN", "C", None, 0)             # the region, the hand (None, C, D), the frame C hangs in, the car


class Lift:
    def __init__(self, levers=LEVERS, back_door=True, stair_top=True, target=True):
        self.levers, self.back_door, self.stair_top, self.target = levers, back_door, stair_top, target

    def moves(self, s):
        """(what, the next state, sure) from the state s."""
        region, hand, hung, car = s
        r, X = region[:-1], region[-1]
        out = []

        def to(what, sure=True, **ch):
            n = dict(dict(region=region, hand=hand, hung=hung, car=car), **ch)
            out.append((what, (n["region"], n["hand"], n["hung"], n["car"]), sure))

        def walk(b, sure=True):
            to(f"walk to {b}{X}", sure, region=b + X)

        # --- on foot, the same with a door in hand: every way is 64 wide or more
        if r == "corridor":
            walk("landing")
        elif r == "landing":
            walk("corridor")
            walk("car")                                         # level, or a drop of 160 onto it
        elif r == "office":
            walk("car")
        elif r == "car":
            for b in ("landing", "office") if car else ("stores",):
                walk(b)
        elif r == "stores":
            if not car:
                walk("car")
            if X == "N" and self.back_door:
                walk("stair")                                   # THEN it is locked for the night
        elif r == "stair":
            if self.stair_top:
                walk("corridor")
            walk("stores", sure=False)                          # the back door, while it still stands open
        # --- the car
        if X == "T" and r in self.levers:
            to(f"the lever, {region}", car=1 - car)
        if self.target:
            if X == "T" and r in ("corridor", "landing"):
                to("hit the target THEN", car=1 - car)
            if X == "N" and hung == 104:
                to("a shot through 104", sure=r == "corridor", car=1 - car)
        # --- the corridor and its pocket: the clocked door's frames, another door taken up and left
        if r == "corridor":
            if hung:
                to(f"through the clocked door in {hung}", region="corridor" + ("T" if X == "N" else "N"))
                if hand is None:
                    to("take C down", hand="C", hung=None)
            if hand == "C":
                for f in (103, 104):
                    to(f"hang C in {f}", hand=None, hung=f)
            if X == "N" and hand in (None, "D"):
                to("take D up" if hand is None else "leave D", hand="D" if hand is None else None)
        return out


def explore(lift):
    prev, edges, todo = {START: None}, {}, deque([START])
    while todo:
        s = todo.popleft()
        edges[s] = lift.moves(s)
        for what, n, _ in edges[s]:
            if n not in prev:
                prev[n] = (s, what)
                todo.append(n)
    return prev, edges


def reach_back(edges, goals, keep_hand=False):
    """The states from which one of `goals` is reached by sure moves alone (`keep_hand`: the hand never changing)."""
    back = {}
    for s, nx in edges.items():
        for _, n, sure in nx:
            if sure and not (keep_hand and n[1] != s[1]):
                back.setdefault(n, []).append(s)
    good, todo = set(goals), deque(goals)
    while todo:
        for p in back.get(todo.popleft(), ()):
            if p not in good:
                good.add(p)
                todo.append(p)
    return good


def check(lift):
    """The model's facts: (the states, those in the room, {what fails: the states})."""
    prev, edges = explore(lift)
    states = set(edges)
    bad = {}
    for where in ("corridorN", "corridorT"):
        bad[f"no way back to {where}"] = states - reach_back(edges, [s for s in states if s[0] == where])
    for X in "NT":              # out of the room at his own time, what he holds still in his hand
        good = reach_back(edges, [s for s in states if s[0] == "corridor" + X], keep_hand=True)
        bad[f"not out {'NOW' if X == 'N' else 'THEN'} with what he carries"] = {
            s for s in states if s[0][-1] == X and s[0][:-1] in ROOM} - good
    bad["a door taken or left in the room"] = {
        s for s, nx in edges.items() for _, n, _ in nx if s[0][:-1] in ROOM and n[1:3] != s[1:3]}
    return prev, states, {k: v for k, v in bad.items() if v}


def report(title, lift, examples=0):
    prev, states, bad = check(lift)
    room = [s for s in states if s[0][:-1] in ROOM]
    lost = set().union(*bad.values()) if bad else set()
    print(f"== {title}: {len(states)} states, {len(room)} of them in the room, {sum(1 for s in room if s[1])} with a "
          f"door in hand; {len(lost)} stuck or lost")
    for k, v in sorted(bad.items()):
        print(f"    {k}: {len(v)}, in {', '.join(sorted({s[0] for s in v}))}")
        for s in sorted(v, key=str)[:examples]:
            way = []
            while prev[s]:
                s, what = prev[s]
                way.append(what)
            print("      e.g. " + "; ".join(way[::-1]))
    return not bad


def held_to_the_map():
    """What the model takes for granted, read from the map as built."""
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()):
        import map_longrun as M
    m, OFF = M.m, M.t.off
    boxes = dict(landing=M.LANDING, car=(M.LANDING[2], 520, M.OFFICE[0], 728), office=M.OFFICE, stores=M.STORES,
                 stair=(1504, 752, 1808, 816))

    def where(x, y):
        """(region, the time's letter) of a point, None outside the room."""
        for X, (dx, dy) in (("N", (0, 0)), ("T", OFF)):
            for r, (x1, y1, x2, y2) in boxes.items():
                if x1 <= x - dx <= x2 and y1 <= y - dy <= y2:
                    return r, X
    ok = True

    def fact(what, true, info=""):
        nonlocal ok
        ok = ok and bool(true)
        print(f"    {'ok  ' if true else 'FAIL'} {what}{': ' + str(info) if info != '' else ''}")
    kinds = {t["type"] for t in m.things if where(t["x"], t["y"])}
    fact("no frame, no stand and no door in the room, at either time", kinds and not kinds & DOOR_THINGS,
         "its things' kinds " + " ".join(map(str, sorted(kinds))))
    levers, uses = {}, {}
    for ends, props in m.lineprops.items():
        (x1, y1), (x2, y2) = sorted(ends)
        at = where((x1 + x2) / 2, (y1 + y2) / 2)
        if at and props.get("special") == 130 and props.get("args", (0,))[0] == M.CAR_CAUSE:
            levers.setdefault(at[1], set()).add(at[0])
        if at and props.get("special") == 12:
            uses.setdefault(at[1], []).append(x1 if x1 == x2 else None)
    fact("THEN a lever on the landing, in the office, in the stores and on the car", levers.get("T") == set(LEVERS),
         " ".join(sorted(levers.get("T", ()))))
    fact("NOW no lever works", not levers.get("N"))
    # (the leaves are x 1504..1520 and 1776..1792: the lines on their east sides alone, the ones a man inside faces)
    fact("NOW the stair's two doors are used from their east sides alone, THEN there are none",
         sorted(uses.get("N", ())) == [1520, 1792] and "T" not in uses, uses)
    fact("landing, office and corridor level with the car up; the stores with it down",
         M.CAR_UP == M.LOW and M.CAR_DOWN == M.STORE_ROOM["floor"], (M.CAR_UP, M.CAR_DOWN))
    ways = dict(doorway=M.LIFT_WAY[3] - M.LIFT_WAY[1], stores_way=M.STORES_WAY[2] - M.STORES_WAY[0],
                back_door=M.BACK_DOOR[1][1] - M.BACK_DOOR[0][1])
    fact("every way 64 wide or more, for a door in hand", min(ways.values()) >= 64, ways)
    fact("the shaft is 256 across: no run crosses it", M.OFFICE[0] - M.LANDING[2] >= 256, M.OFFICE[0] - M.LANDING[2])
    return ok


def main(args):
    print("MAP21's goods lift: from every state back to the corridor at both times, what is carried still in hand")
    ok = report("as built", Lift(), examples=2)
    if "map" in args:
        ok = held_to_the_map() and ok
    if "all" in args:
        print("-- variants: what keeps him from being shut in (stuck states are what is looked for here)")
        for r in LEVERS:
            report(f"no lever THEN, {r}", Lift(levers=tuple(x for x in LEVERS if x != r)))
        report("the stores' back door shut from inside too", Lift(back_door=False))
        report("the stair's top shut from inside too", Lift(stair_top=False))
        report("no target", Lift(target=False))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
