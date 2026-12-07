"""The night lab (map NIGHT, tools/map_night.py): a small model of its ways, its doors, the stop's clock, the
bridge and the stand, in the manner of tools/puzzle22.py and puzzle24.py but standalone: tools/solve.py has no clock,
no cause that only goes one way and no place that holds a door and makes no link, so the model does not use it.
(PLAN.md, "The night lab (built 2026-12-06)", says what solve.py would need.)

    python3 tools/puzzle_night.py          PUZZLE NIGHT: the shortest way, states, stuck, lost
    python3 tools/puzzle_night.py all      that, and each of the lab's facts by a variant

Regions (T THEN, N NOW):
  street    the stop and the dispatcher's: the stop's clock, its winder and switch (THEN), frame 101 / 121 behind
            THE DOOR's shutter (THEN by the clock's hour, NOW by what the clock shows NOW: 11.45 if it goes THEN,
            else the hour it was stopped at); the start (THEN), the clocked door leaning (THEN)
  night     the night end, behind LINE N4 (a fixed doorway, open while LINE N4 runs at that time's hour)
  near      the near bank and the near tower, behind LINE 4: frames 103 / 123 and 104 / 124, BLUE's far side
            (202 / 222); RED leaning (THEN). THEN its gate onto the deck is locked for the night
  far       the far tower, the far bank and the yard: frames 102 / 122 and 105 / 125, RED's far side (201 / 221);
            THEN the lever that fells the bridge and the stand (BLUE on it at the start). NOW, while the bridge
            stands, near and far are one walk; THEN never. From far to near at either time by the ravine (down off
            the bank or the felled deck, out by the culvert's teleport onto the near bank): one way
  end       behind the chained wicket (a squeeze: empty hands only, both ways)
The master clock's row (LINE 7, LINE 9, LINE N2 and their closets) leads nowhere and is not modelled.

Doors: the clocked door (C), RED (R), BLUE (B). A door is taken only where it leans or hangs, or from the stand;
there is no putting a door down anywhere else. The clocked door hung in a frame fills it and its twin and joins the
frame to itself at the other time; it comes down from either. A colour door joins its frame to its far side at the
frame's time; hung THEN, its old self fills the NOW twin too (Times(old=True)), joins it to the far side NOW, and is
rusted there (it comes down with the door THEN). A frame behind a shutter that is down is not reached, from either
side. The goal is the end THEN (`endT`).
"""
import sys
from collections import deque

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import map_night as M

STOP = [v for v, _ in M.row(M.STOP_CLOCK)]           # the stop's clock's hours from the start, one USE to the next
CHANGES = sorted(STOP[1:])                            # the winder's round: 0.40, the start, is no line's hour


def wound(i):
    """The index in STOP of the hour one USE of the winder puts the clock on to from STOP[i]."""
    v = STOP[i]
    return STOP.index(next((c for c in CHANGES if c > v), CHANGES[0]))
L4, N4, DOOR = (M.LINES[k] for k in range(3))
FRAME_AT = {101: "street", 102: "far", 103: "near", 104: "near", 105: "far"}
FAR_SIDE = {"R": "far", "B": "near"}
DOORS = ("C", "R", "B")
START = dict(region="streetT", hand=None, C=("lean", "streetT"), R=("lean", "nearT"), B=("stand",),
             clock=0, going=True, felled=False)
GOAL = "endT"


def open_at(line, hour):
    _, _, first, last, _ = line
    return M.in_service(hour, first, last)


class Lab:
    def __init__(self, **change):
        self.change = change          # the variants: no_stand, no_lever, no_winder, no_switch, gate_open, ...

    # --- the state: (region, hand, C, R, B, clock, going, felled) ---------------------------------------------------
    def start(self):
        s = dict(START)
        if self.change.get("no_stand"):
            s["B"] = ("lean", "farT")
        return self.pack(s)

    @staticmethod
    def pack(s):
        return (s["region"], s["hand"], s["C"], s["R"], s["B"], s["clock"], s["going"], s["felled"])

    @staticmethod
    def unpack(t):
        return dict(zip(("region", "hand", "C", "R", "B", "clock", "going", "felled"), t))

    def hour(self, s, when):
        v = STOP[s["clock"]]
        return v if when == "T" or not s["going"] else M.NOON

    def frame_open(self, s, f):
        if f % 100 % 20 != 1:                 # 101 / 121 only stand behind a shutter
            return True
        return open_at(DOOR, self.hour(s, "T" if f > 120 else "N"))

    @staticmethod
    def frame_region(f):
        return FRAME_AT[f - 20 if f > 120 else f] + ("T" if f > 120 else "N")

    @staticmethod
    def twin(f):
        return f - 20 if f > 120 else f + 20

    def fills(self, s):
        """{frame: (door, real)}: real False for the clocked door's other leaf and a colour door's old self."""
        out = {}
        for d in DOORS:
            if s[d][0] != "frame":
                continue
            f = s[d][1]
            out[f] = (d, True)
            if d == "C" or f > 120:
                out[self.twin(f)] = (d, d == "C")
        return out

    def links(self, s):
        """The walking links from each region, as a dict of sets."""
        g = {}

        def link(a, b, both=True):
            g.setdefault(a, set()).add(b)
            if both:
                g.setdefault(b, set()).add(a)

        for X in "TN":
            if open_at(L4, self.hour(s, X)):
                link("street" + X, "near" + X)
            if open_at(N4, self.hour(s, X)):
                link("street" + X, "night" + X)
            link("far" + X, "near" + X, both=False)                       # the ravine and its culvert
            if s["hand"] is None:
                link("far" + X, "end" + X)                                 # the chained wicket
        if (not s["felled"] and not self.change.get("no_bridge_now")) :
            link("nearN", "farN")
        if self.change.get("gate_open") and not s["felled"]:
            link("nearT", "farT")
        for f, (d, real) in self.fills(s).items():
            if not self.frame_open(s, f):
                continue
            here = self.frame_region(f)
            if d == "C":
                if self.frame_open(s, self.twin(f)):
                    link(here, self.frame_region(self.twin(f)))
            else:
                link(here, FAR_SIDE[d] + here[-1])
        return g

    def moves(self, t):
        """(what, next state) from state t."""
        s = self.unpack(t)
        r, X = s["region"], s["region"][-1]
        out = []

        def to(what, **ch):
            n = dict(s, **ch)
            out.append((what, self.pack(n)))

        for b in sorted(self.links(s).get(r, ())):
            to(f"walk to {b}", region=b)
        fills = self.fills(s)
        hand = s["hand"]
        # a door leaning here
        for d in DOORS:
            if s[d] == ("lean", r) and hand is None:
                to(f"take {d} in {r}", hand=d, **{d: ("hand",)})
        # frames here
        for base, place in FRAME_AT.items():
            f = base + (20 if X == "T" else 0)
            if place + X != r or not self.frame_open(s, f):
                continue
            have = fills.get(f)
            if have and have[0] == "C" or have and have[1]:
                d = have[0]
                if hand is None:
                    to(f"take {d} from {f}", hand=d, **{d: ("hand",)})
                elif self.can_hang(s, hand, f, without=d):
                    to(f"swap {hand} for {d} in {f}", hand=d, **{d: ("hand",), hand: ("frame", f)})
            elif not have and hand and self.can_hang(s, hand, f):
                to(f"hang {hand} in {f}", hand=None, **{hand: ("frame", f)})
        # the stand (the yard THEN)
        if r == "farT" and not self.change.get("no_stand"):
            on = next((d for d in DOORS if s[d] == ("stand",)), None)
            if hand and not on:
                to(f"lean {hand} on the stand", hand=None, **{hand: ("stand",)})
            elif hand and on:
                to(f"swap {hand} for {on} on the stand", hand=on, **{on: ("hand",), hand: ("stand",)})
            elif on:
                to(f"take {on} off the stand", hand=on, **{on: ("hand",)})
        # the clock (the stop THEN)
        if r == "streetT":
            if not self.change.get("no_winder"):
                to(f"put the clock on to {M.hm(STOP[wound(s['clock'])])}", clock=wound(s["clock"]))
            if not self.change.get("no_switch"):
                to("stop the clock" if s["going"] else "start the clock", going=not s["going"])
        # the lever (the far tower THEN): down only
        if r == "farT" and not s["felled"] and not self.change.get("no_lever"):
            to("fell the bridge", felled=True)
        return out

    def can_hang(self, s, d, f, without=None):
        fills = {k: v for k, v in self.fills(s).items() if v[0] != without}
        if f in fills:
            return False
        if d == "C":
            return self.twin(f) not in fills                 # both leaves
        if f > 120:
            return self.twin(f) not in fills                 # the old self NOW
        return True


def explore(lab):
    start = lab.start()
    seen = {start: None}
    q = deque([start])
    edges = {}
    while q:
        t = q.popleft()
        nxt = lab.moves(t)
        edges[t] = nxt
        for what, n in nxt:
            if n not in seen:
                seen[n] = (t, what)
                q.append(n)
    return start, seen, edges


def path(seen, t):
    out = []
    while seen[t]:
        t, what = seen[t]
        out.append(what)
    return out[::-1]


def solve(lab, goal=lambda s: s["region"] == GOAL):
    start, seen, edges = explore(lab)
    goals = [t for t in seen if goal(Lab.unpack(t))]
    # backwards: every state from which a goal is reached
    back = {}
    for t, nx in edges.items():
        for _, n in nx:
            back.setdefault(n, []).append(t)
    good = set(goals)
    q = deque(goals)
    while q:
        t = q.popleft()
        for p in back.get(t, ()):
            if p not in good:
                good.add(p)
                q.append(p)
    lost = [t for t in seen if t not in good]
    stuck = [t for t in seen if not edges[t]]
    # the moves that lose: from a state the goal is reached from into one it is not, by kind of move
    losing = {}
    for t in good:
        for what, n in edges.get(t, ()):
            if n not in good:
                kind = " ".join(w for w in what.split() if not w[0].isdigit() and w not in DOORS)
                losing[kind] = losing.get(kind, 0) + 1
    best = min(goals, key=lambda t: len(path(seen, t))) if goals else None
    return dict(states=len(seen), goals=goals, lost=lost, stuck=stuck, best=best, seen=seen, losing=losing)


def describe(t):
    s = Lab.unpack(t)
    where = {d: s[d][0] + ("" if len(s[d]) == 1 else " " + str(s[d][1])) for d in DOORS}
    return (f"at {s['region']}, hands {s['hand'] or 'empty'}; C {where['C']}, R {where['R']}, B {where['B']}; "
            f"the clock {M.hm(STOP[s['clock']])} {'going' if s['going'] else 'stopped'}; "
            f"the bridge {'felled' if s['felled'] else 'standing'}")


def report(title, lab, goal=None, quiet=False):
    r = solve(lab, goal) if goal else solve(lab)
    steps = path(r["seen"], r["best"]) if r["best"] else None
    print(f"== {title}: " + (f"the goal in {len(steps)} steps" if steps is not None else "NO WAY TO THE GOAL")
          + f"; {r['states']} states, {len(r['stuck'])} stuck, {len(r['lost'])} lost")
    if steps and not quiet:
        for st in steps:
            print("    " + st)
    for t in r["lost"][:3]:
        print("    lost e.g.: " + describe(t))
    if r["lost"] and r["goals"]:
        print("    the moves that lose (from a state that wins, by kind): "
              + "; ".join(f"{k} {n}" for k, n in sorted(r["losing"].items(), key=lambda kv: -kv[1])))
    return r


def main(args):
    print("PUZZLE NIGHT: the stop's clock from " + M.hm(STOP[0]) + ", round " + " ".join(M.hm(v) for v in CHANGES)
          + "; NOW, going, 11.45")
    r = report("the lab as built (the end THEN)", Lab())
    on_stand = lambda s: s["region"] == GOAL and s["C"] == ("stand",)
    report("the end THEN, the clocked door left on the stand", Lab(), on_stand)
    report("the end NOW", Lab(), lambda s: s["region"] == "endN")
    report("the night end THEN", Lab(), lambda s: s["region"] == "nightT")
    report("the night end NOW (LINE N4 runs NOW only with the clock stopped in its hours)", Lab(),
           lambda s: s["region"] == "nightN")
    report("the far side NOW after the bridge is felled", Lab(), lambda s: s["region"] == "farN" and s["felled"])
    if "all" in args:
        print("-- variants: what each part does")
        report("no winder", Lab(no_winder=True), quiet=True)
        report("no switch (the night end NOW)", Lab(no_switch=True), lambda s: s["region"] == "nightN", quiet=True)
        report("no stand (BLUE leans in the yard instead)", Lab(no_stand=True), quiet=True)
        report("no lever", Lab(no_lever=True), quiet=True)
        report("no bridge NOW", Lab(no_bridge_now=True), lambda s: s["region"] == "farN", quiet=True)
        report("the clocked door on the stand, no stand", Lab(no_stand=True), on_stand, quiet=True)
    return 0 if not r["lost"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
