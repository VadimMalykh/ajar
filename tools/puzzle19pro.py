"""MAP19's prologue (the visitors' waiting room): a small model of its round, the porter's two stops, in the manner of
tools/puzzle_night.py: standalone, since tools/solve.py has no scripted porter (a thief that hangs a door in a frame
other than its own, waits for the player, and comes again 30 s after it is killed).

    python3 tools/puzzle19pro.py          the design: the five facts, each "OK ..." or "FAIL ..."
    python3 tools/puzzle19pro.py all      that, and each rule broken in turn (each must print its FAIL)

The design (decided by the session, 2026-12-20): the player starts in the sealed waiting room, four walls and one far
side recess of a leaf that hangs nowhere; empty hands. The porter carries that leaf.
  Stop I, "inspection": the porter hangs the leaf in frame I, in a small glass cell beside the pass hall; the player
    may step out into the cell (he sees the hall through glass and cannot leave the cell). The porter stands behind a
    staff rail.
  When the player is back in the room, well inside (64 from the doorway: `deep`), the porter takes the leaf down (at
    the hinges for a moment: `work`, and the script looks again at the instant the leaf comes off) and walks to
    frame II with it.
  Stop II, "issue": frame II is the porter's own frame (MAP16's den frame): hung there, the leaf is never taken down
    again. It stands in a booth from which the player leaves into the pass hall by a drop of 48: one way (nojump, a
    step is 24 at most). The hall is the goal.
  The porter killed: another comes 30 s later (DEAD steps of the world). Killed with the leaf on its back, the leaf is
    hung in its own frame, II (MAP16's rule: enemies.zs, AjarThief.A_ThiefDrop).
  Line of fire to the porter: from the cell, the booth and the hall always; from the room only while the leaf hangs
    (in I or in II).

Places of the player: `deep` and `door` (the room: well inside / within 64 of its far side), `cell` (I), `booth` (II),
`hall`. The leaf: `back` (on the porter), `I`, `II`. The porter: `toI` (walking to I with the leaf, at the start), `atI`
(waiting at stop I), `work` (taking it down), `toII` (walking to II with it), `atII`, `dead` (n steps until the next).
`been`: the player has stood in the cell (the porter's "back inside" means after that).

Time is coarse: a world step ("wait") is the porter's next move, deterministic; the player's moves are instant and
may come any number of times between two world steps, so every interleaving is in the graph.
"""
import heapq
import sys
from collections import deque

WALK = 2                 # world steps for the porter's walk, I to II (and at the start, to I)
DEAD = 3                 # world steps until the next porter comes (30 s)
ROOM = ("deep", "door")
NAMES = dict(deep="the room, well inside", door="the room, at its far side", cell="cell I", booth="booth II",
             hall="the pass hall")


class Round:
    """The rules; each keyword breaks one of them (the variants)."""

    def __init__(self, take_in_cell=False, unhang_II=False, no_return=False, no_recheck=False, climb_back=False):
        self.take_in_cell = take_in_cell      # the porter takes the leaf from I wherever the player is (in the cell too)
        self.unhang_II = unhang_II            # frame II's leaf is taken down again (and carried back to I)
        self.no_return = no_return            # no new porter comes
        self.no_recheck = no_recheck          # the script looks only when the work starts, not when the leaf comes off
        self.climb_back = climb_back          # the booth's drop is a step: the hall leads back up into the booth

    @staticmethod
    def start():
        return ("deep", "back", "toI", WALK, False)

    # --- the world: one step of time ------------------------------------------------------------------------------
    def world(self, s):
        pl, leaf, por, t, been = s
        if por == "toI":
            return (pl, leaf, "toI", t - 1, been) if t > 1 else (pl, "I", "atI", 0, been)
        if por == "atI":
            if self.take_in_cell or (been and pl == "deep"):
                return (pl, leaf, "work", 0, been)
            return s
        if por == "work":
            if self.take_in_cell or self.no_recheck or pl == "deep":
                return (pl, "back", "toII", WALK, been)
            return (pl, leaf, "atI", 0, been)                 # he is not well inside now: it waits again
        if por == "toII":
            return (pl, leaf, "toII", t - 1, been) if t > 1 else (pl, "II", "atII", 0, been)
        if por == "atII":
            if self.unhang_II:
                return (pl, "back", "toI", WALK, been)
            return s
        if por == "dead":
            if t > 1:
                return (pl, leaf, "dead", t - 1, been)
            if self.no_return:
                return (pl, leaf, "dead", 0, been) if t == 1 else s
            return (pl, leaf, "atI" if leaf == "I" else "atII", 0, been)
        raise ValueError(s)

    # --- the player -----------------------------------------------------------------------------------------------
    @staticmethod
    def fire(pl, leaf):
        return pl in ("cell", "booth", "hall") or (pl in ROOM and leaf in ("I", "II"))

    def player(self, s):
        pl, leaf, por, t, been = s
        out = []

        def to(p, what, been_=been):
            out.append((what, (p, leaf, por, t, been_)))
        if pl == "deep":
            to("door", "to the far side")
        if pl == "door":
            to("deep", "well inside the room")
            if leaf == "I":
                to("cell", "through the leaf into cell I", True)
            if leaf == "II":
                to("booth", "through the leaf into booth II")
        if pl == "cell" and leaf == "I":
            to("door", "back through the leaf into the room")
        if pl == "booth":
            if leaf == "II":
                to("door", "back through the leaf into the room")
            to("hall", "drops into the pass hall")
        if pl == "hall" and self.climb_back:
            to("booth", "climbs back up into the booth")
        if por != "dead" and self.fire(pl, leaf):
            # killed with the leaf on its back, the leaf is hung in its own frame (II)
            out.append(("kills the porter" + (" (the leaf it carried is hung in II)" if leaf == "back" else ""),
                        (pl, "II" if leaf == "back" else leaf, "dead", DEAD, been)))
        return out

    def moves(self, s):
        w = self.world(s)
        return [(m, n, 1) for m, n in self.player(s)] + ([("waits", w, 0)] if w != s else [])


def explore(r):
    start = r.start()
    seen = {start: None}
    edges = {}
    q = deque([start])
    while q:
        s = q.popleft()
        edges[s] = r.moves(s)
        for what, n, _ in edges[s]:
            if n not in seen:
                seen[n] = (s, what)
                q.append(n)
    return start, seen, edges


def path(seen, s):
    out = []
    while seen[s]:
        s, what = seen[s]
        out.append(what)
    return out[::-1]


def show(s):
    pl, leaf, por, t, been = s
    p = {"toI": f"walking to I ({t})", "atI": "at I", "work": "taking it down at I", "toII": f"walking to II ({t})",
         "atII": "at II", "dead": f"dead ({t} to the next)" if t else "dead, none comes"}[por]
    return f"{NAMES[pl]}; the leaf {'on its back' if leaf == 'back' else 'in ' + leaf}; the porter {p}"


def check(title, r):
    start, seen, edges = explore(r)
    print(f"== {title}")
    good = True

    def say(ok, text):
        nonlocal good
        good &= ok
        print(("OK " if ok else "FAIL ") + text)

    def where(s):
        return f"{show(s)}; by: {', '.join(path(seen, s)) or 'the start'}"
    # (1) the hall from everywhere; and where waiting is all he can do, waiting alone gives him a way
    back = {}
    for s, nx in edges.items():
        for _, n, _ in nx:
            back.setdefault(n, []).append(s)
    win = {s for s in seen if s[0] == "hall"}
    q = deque(win)
    while q:
        s = q.popleft()
        for p in back.get(s, ()):
            if p not in win:
                win.add(p)
                q.append(p)
    lost = sorted((s for s in seen if s not in win), key=lambda s: len(path(seen, s)))
    say(not lost, "(1) the pass hall is reachable from every reachable state" if not lost else
        f"(1) shut in for good in {len(lost)} states, e.g. {where(lost[0])}")
    def exit_(u):                                 # a way out of where he is (the room's two spots are one place)
        pl, leaf = u[0], u[1]
        return pl == "hall" or pl == "booth" or (pl == "cell" and leaf == "I") or (pl in ROOM and leaf in ("I", "II"))
    idle, bad_idle = 0, []
    for s in seen:
        if exit_(s):
            continue
        idle += 1
        u, k = s, 0
        while k < 50 and not exit_(u):
            w = r.world(u)
            if w == u:
                break
            u, k = w, k + 1
        if not exit_(u):
            bad_idle.append(s)
    say(not bad_idle, f"(1) waiting only: in each of the {idle} states where waiting is all he can do, waiting alone "
                      "opens a way" if not bad_idle else
        f"(1) waiting only: {len(bad_idle)} states where waiting is all he can do and waiting opens nothing, "
        f"e.g. {where(bad_idle[0])}")
    # (2) never outside the room with the leaf gone from his frame
    strand = sorted((s for s in seen if (s[0] == "cell" and s[1] != "I") or (s[0] == "booth" and s[1] != "II")),
                    key=lambda s: len(path(seen, s)))
    say(not strand, "(2) never in cell I or booth II with the leaf not hanging there" if not strand else
        f"(2) stranded outside the room in {len(strand)} states, e.g. {where(strand[0])}")
    # (3) the hall keeps him
    out = [(s, m, n) for s in seen if s[0] == "hall" for m, n, _ in edges[s] if n[0] != "hall"]
    say(not out, "(3) once in the pass hall, no move leads back to the booth, the cell or the room" if not out else
        f"(3) out of the hall again: {out[0][1]}, from {where(out[0][0])}")
    # (4) the fewest moves of the player (waits cost nothing; fewer waits second)
    dist = {start: (0, 0)}
    prev = {start: None}
    h = [((0, 0), start)]
    while h:
        d, s = heapq.heappop(h)
        if d > dist[s]:
            continue
        for what, n, mv in edges[s]:
            nd = (d[0] + mv, d[1] + (1 - mv))
            if n not in dist or nd < dist[n]:
                dist[n], prev[n] = nd, (s, what)
                heapq.heappush(h, (nd, n))
    goals = [s for s in dist if s[0] == "hall"]
    if goals:
        g = min(goals, key=lambda s: dist[s])
        walk, s = [], g
        while prev[s]:
            s, what = prev[s]
            walk.append(what)
        walk = walk[::-1]
        words, k = [], 0
        while k < len(walk):                      # "waits x n"
            n = 1
            while k + n < len(walk) and walk[k + n] == walk[k] == "waits":
                n += 1
            words.append(walk[k] + (f" x{n}" if n > 1 else ""))
            k += n
        say(True, f"(4) the hall in {dist[g][0]} moves of the player and {dist[g][1]} waits: " + "; ".join(words))
    else:
        say(False, "(4) the hall is never reached")
    print(f"OK (5) {len(seen)} states")
    return good


VARIANTS = [
    ("the porter takes the leaf while he is in cell I", dict(take_in_cell=True), "(1) and (2)"),
    ("frame II's leaf is taken down again", dict(unhang_II=True), "(2)"),
    ("no new porter comes", dict(no_return=True), "(1)"),
    ("the script looks only when the work starts, not when the leaf comes off", dict(no_recheck=True), "(1) and (2)"),
    ("the booth's drop is a step he climbs (24, not 48)", dict(climb_back=True), "(3)"),
]


def main(args):
    ok = check("the design", Round())
    if "all" in args:
        for title, kw, want in VARIANTS:
            print()
            bad = not check(f"broken: {title} (must FAIL {want})", Round(**kw))
            print(("OK " if bad else "FAIL ") + f"the variant fails as it should ({want})")
            ok &= bad
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
