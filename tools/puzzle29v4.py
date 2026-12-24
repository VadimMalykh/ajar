"""MAP29's fourth version (task map29-v4, stage 0): the door puzzle in tools/solve.py's terms, before any map is built,
proved, and checked against the throwaway model tools/m29v4/m29v4.py variant by variant. The design is PLAN.md's "MAP29:
the fourth version: the reading, the model, and the design as put to Vadim", with "His answers (2026-12-13)": P (no
stand, no home rule; RED was to go home in his hands, and since 2026-12-23 stays hung), no bench, the morning comes by itself (solve.py's `daybreak`), the ways by the hour (a walk
link's "hour").

    python3 tools/puzzle29v4.py            the proof as the build prints it, the kinds of end, then the table of
                                           variants: model against solver
    python3 tools/puzzle29v4.py proof      the proof and the ends only

The town: the street, the fitting shop (two blanks lean there), the yard and roofs, the bank's gallery, hall, lobby and
vault (VIOLET leans there), the market, the three back rooms X3, X2, X1, the Palace (frame b, the night room's brass
frame). PINK hangs in frame c (the market's east wall) from the start, ten years rusted (`stays`), onto X3. RED is a
blank cut at pattern 201 in the hall, YELLOW one cut at pattern 204 in X2. The night begins; the moment he stands in
the street with RED in the brass frame and YELLOW in b, it is day. The level is won NOW: VIOLET is carried by RED,
YELLOW, the street and door 4 (open from the turn on) to NOW's square, on foot into the night room over the shelter (its
brass door stands open; VIOLET's far side is in it) and hung there from inside in frame 128. RED and YELLOW stay hung THEN;
he leaves with empty hands. The Palace's brass frame, 190, takes RED alone.
(Until 2026-12-23 the end was in the Palace: VIOLET swapped into 190 for RED, he left with RED in his hands. Vadim: "Yes go
with 1 for map29 end". The table of variants and m29v4.py followed on 2026-12-24.)

Frame ids: b 106, c 107, X2's 109, the brass frame ajarmap.HOME (190); the patterns' ids are RED's and YELLOW's far
sides, ajarmap.far_id: 201, 204 (ajarmap.pattern takes any line id; a blank cut there takes the pattern's id as its
far side, blank.zs B4, and its colour, so it IS the RED or YELLOW door with the usual far side).

As of stage 0 (2026-12-13, the old end): 8 door actions, 449 states, 0 stuck, nothing lost, one end; the model stopped at the hang
agreed in every variant. The end NOW (2026-12-24): 8 door actions, 503 states, 0 stuck, nothing lost. (With both lines hung the drop from X2 into X1 leads only out into the street, where the
morning comes: the night's places are gone then, as by any other way out; lost() counts such a state as the morning
already. That the rule still catches a real loss: tools/daybreak_solve_check.py.) PLAN.md, "Stage 0 as built".
"""
import contextlib
import io
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
import ajarmap                                   # noqa: E402
import solve                                     # noqa: E402
from ajarmap import RED, YELLOW, VIOLET, PINK    # noqa: E402

B, C, X2F, BRASS = 106, 107, 109, ajarmap.HOME      # (BRASS: since 2026-12-23 RED's plain frame, no way out)
WAYOUT = 128                                     # the brass frame in NOW's night room (map_secondfix NOW_FRAME)
PAT_RED, PAT_YELLOW = ajarmap.far_id(RED), ajarmap.far_id(YELLOW)       # 201, 204
BLANK1, BLANK2 = ajarmap.BLANKS[:2]
NIGHT, DAY = "night", "day"
COLOUR = {RED: "RED", YELLOW: "YELLOW", VIOLET: "VIOLET", PINK: "PINK"}

# (name, from, to, hour or None: always, squeeze). Stage 3 (2026-12-16): the dock open at both hours (the level had it so
# all along; the model's result is the same), and the safe deposit's roof stair, a squeeze from the lobby up to the
# roofs, both ways at both hours (so that the light well can be had by day as well as at night).
WAYS = [
    ("dock", "street", "shop", None, False), ("dock", "shop", "street", None, False),
    ("archway", "street", "roofs", NIGHT, False), ("archway", "roofs", "street", NIGHT, False),
    ("lantern", "roofs", "gallery", None, False),                   # a drop
    ("lantern stair", "gallery", "roofs", None, True),
    ("roof stair", "lobby", "roofs", None, True), ("roof stair", "roofs", "lobby", None, True),
    ("gallery gap", "gallery", "hall", None, False),               # a drop
    ("hall gap", "hall", "lobby", None, False),                    # a drop
    ("wicket", "street", "hall", NIGHT, True), ("wicket", "hall", "street", NIGHT, True),
    ("night door", "lobby", "market", NIGHT, False),               # one way
    ("gangway", "lobby", "hall", DAY, False), ("gangway", "hall", "lobby", DAY, False),     # the stair's grille
    ("strongroom", "lobby", "vault", DAY, False), ("strongroom", "vault", "lobby", DAY, False),
    ("gateways", "street", "market", DAY, False), ("gateways", "market", "street", DAY, False),
    ("x3x2", "X3", "X2", None, False), ("x2x1", "X2", "X1", None, False),
    ("x3out", "X3", "street", None, False), ("x2out", "X2", "street", None, False), ("x1out", "X1", "street", None, False),
    ("palace front", "street", "palace", NIGHT, False), ("palace front", "palace", "street", NIGHT, False),
    # the end NOW (2026-12-23): the turn's gate and door 4, both ways, once the morning has come
    ("door 4", "street", "now", DAY, False), ("door 4", "now", "street", DAY, False),
    ("shelter", "now", "nightroom", None, False), ("shelter", "nightroom", "now", None, False),     # its open doorway, the stair
]


# What the level may lose all the same (prove.py's `optional`): the roofs (with the light well) and the gallery are had
# by day by the roof stair with empty hands; once VIOLET is taken his hands are never empty again (VIOLET and RED go
# only into frames, and every frame he can reach then holds one of them), so they are lost from then on. Before the
# roof stair they were the night's alone and lost for every play when the morning came.
OPTIONAL = ("gallery", "roofs")


def puzzle(drop=(), always=(), dawn_hung=None, dawn_at=("street",), brass_only=None, b_takes=(YELLOW,),
           x2_takes=(YELLOW,)):
    """MAP29's PUZZLE; with no options, the design as decided. `drop`: ways (by name), "PINK", "201" or "204" left
    out. `always`: ways open at both hours. `dawn_hung`: daybreak's `hung` instead of {brass: RED, b: YELLOW};
    `dawn_at`: where the morning comes. `brass_only`: the brass frame takes only those doors. `b_takes`, `x2_takes`:
    what b and 109 take."""
    walk = []
    for name, a, b, hour, squeeze in WAYS:
        if name in drop:
            continue
        hour = None if name in always else hour
        walk.append((a, b, "", "squeeze" if squeeze else "", {"hour": hour} if hour else {}))
    frames = {B: "palace", BRASS: "palace", WAYOUT: "nightroom", X2F: "X2", C: "market", PAT_RED: "hall", PAT_YELLOW: "X2"}
    patterns = {PAT_RED: RED, PAT_YELLOW: YELLOW}
    doors = {VIOLET: dict(home="nightroom", lean="vault"), PINK: dict(home="X3", frame=C),
             BLANK1: dict(blank=True, lean="shop"), BLANK2: dict(blank=True, lean="shop")}
    stays = {C: PINK}
    if "PINK" in drop:
        del doors[PINK], frames[C], stays[C]
    for f, k in ((PAT_RED, "201"), (PAT_YELLOW, "204")):
        if k in drop:
            del patterns[f], frames[f]
    only = {B: tuple(b_takes), X2F: tuple(x2_takes), BRASS: tuple(brass_only or (RED,))}
    return dict(
        start="street", goal="exit", complete=True, home_frame=WAYOUT, home_door=VIOLET,
        names={**ajarmap.NAMES, BLANK1: "BLANK I", BLANK2: "BLANK II"},
        walk=walk, frames=frames, patterns=patterns, only=only, stays=stays, doors=doors, optional=OPTIONAL,
        daybreak=dict(hours=(NIGHT, DAY), at=tuple(dawn_at), hung=dawn_hung or {BRASS: RED, B: YELLOW},
                      say="the morning comes"),
    )


PUZZLE = puzzle()


def _where(p, s):
    """{door: where it is} in state s, a cut blank named by its pattern's colour."""
    cutat = dict(zip(solve._blanks(p), s[9]))
    out = {}
    for c, loc in zip(sorted(p["doors"]), s[2]):
        name = COLOUR.get(c) or COLOUR.get(p["patterns"].get(cutat.get(c)), f"uncut B{(BLANK1, BLANK2).index(c) + 1}")
        out[name] = {("frame", B): "b", ("frame", BRASS): "brass", ("frame", WAYOUT): "night room", ("frame", X2F): "109", ("frame", C): "c",
                     ("carried",): "hands"}.get(loc, loc)
    return out


def ends(p):
    """After solve.solve(p): the kinds of end, {(hour, (door, where), ...): count}; PINK left out (always in c)."""
    dawn = solve._dawn(p)
    kinds = {}
    for s in solve.solve.dist:
        if solve._won(p, s):
            w = _where(p, s)
            w.pop("PINK", None)
            key = (DAY if dawn in s[3] else NIGHT,) + tuple(sorted(w.items(), key=str))
            kinds[key] = kinds.get(key, 0) + 1
    return kinds


def run(p):
    """(actions or None, states, stuck, kinds of end, by colour) of the solver on p."""
    actions, steps, seen, stuck = solve.solve(p)
    if actions is None:
        return None, seen, None, set()
    return actions, seen, len(stuck), set(ends(p))


# --- the model's side (tools/m29v4/m29v4.py), for the same variant -------------------------------------------------
sys.path.insert(0, os.path.join(here, "m29v4"))
import m29v4                                     # noqa: E402

MODEL = dict(end="now", rest=False, win="any", dawn=("street",), service=False)    # P, the morning by itself, no service stair


def model(as_solver=False, **kw):
    """(actions or None, states, stuck, kinds of end, by colour) of the throwaway model. With `as_solver` its states are
    counted as solve.py counts them: the level is won the moment VIOLET hangs in the way out's frame, and he may go on
    from there (solve.py's home_frame with a home_door: he can still take a line down THEN, so there are more kinds of
    end); the model as it is wins, and stops, only when he walks through VIOLET."""
    from collections import deque
    g = m29v4.build(**{**MODEL, **kw})
    HOME = ("frame", g["home"])
    if as_solver:
        s0 = m29v4.start(g)
        dist, succ, todo = {s0: 0}, {}, deque([s0])
        while todo:                                  # 0-1 BFS as m29v4.explore, the way out not walked through
            s = todo.popleft()
            succ[s] = []
            for c, _, t in m29v4.moves(g, s):
                if t[6]:
                    continue
                succ[s].append(t)
                if t not in dist or dist[s] + c < dist[t]:
                    dist[t] = dist[s] + c
                    (todo.appendleft if c == 0 else todo.append)(t)
        won = lambda s: s[5] == HOME
    else:
        dist, prev, succ = m29v4.explore(g)
        won = lambda s: s[6]
    wins = [s for s in dist if won(s)]
    rev = {}
    for s, ts in succ.items():
        for t in ts:
            rev.setdefault(t, []).append(s)
    good, todo = set(wins), deque(wins)
    while todo:
        for s in rev.get(todo.popleft(), ()):
            if s not in good:
                good.add(s)
                todo.append(s)
    stuck = sum(1 for s in dist if s not in good)
    if not wins:
        return None, len(dist), None, set()
    def place(loc):
        if loc[0] == "frame":
            return {"cell": "brass", "wayout": "night room"}.get(loc[1], loc[1])
        return "hands" if loc[0] == "hand" else loc

    kinds = set()
    for pos, time, hand, d1, d2, v, _ in wins:
        w = {(col or f"uncut {k}"): place(loc) for k, (col, loc) in (("B1", d1), ("B2", d2))}
        w["VIOLET"] = place(v)
        kinds.add(({"N": NIGHT, "D": DAY}[time],) + tuple(sorted(w.items(), key=str)))
    return min(dist[s] for s in wins), len(dist), stuck, kinds


# (title, solver's options, model's options)
VARIANTS = [
    ("the design as decided", {}, {}),
    ("the morning also on the roofs and in the market", dict(dawn_at=("street", "roofs", "market")),
     dict(dawn=("street", "roofs", "market"))),
    ("the morning when only YELLOW hangs in b", dict(dawn_hung={B: YELLOW}), dict(gate_what="yellow")),
    ("the brass frame takes VIOLET only", dict(brass_only=(VIOLET,)), dict(brass_any=False)),
    ("the brass frame takes RED and VIOLET", dict(brass_only=(RED, VIOLET)), dict(cell_only=(m29v4.RED, m29v4.VIOLET))),
    ("the brass frame takes any door", dict(brass_only=(RED, YELLOW, VIOLET)), dict(cell_only=m29v4.ANY)),
    ("door 4 at night too", dict(always=("door 4",)), dict(always=("door 4",))),
    ("b takes any door", dict(b_takes=(RED, YELLOW, VIOLET)), dict(b_only=m29v4.ANY)),
    ("b a bay: YELLOW and the way-out door VIOLET", dict(b_takes=(YELLOW, VIOLET)), dict(b_only=(m29v4.YELLOW, m29v4.VIOLET))),
    ("the night door by day too", dict(always=("night door",)), dict(night_door_day=True)),
    ("the archway by day too", dict(always=("archway",)), dict(always=("archway",))),
    ("the strongroom at night too", dict(always=("strongroom",)), dict(always=("strongroom",))),
    ("the palace front by day too", dict(always=("palace front",)), dict(palace_day=True)),
    ("the wicket by day too", dict(always=("wicket",)), dict(wicket_day=True)),
] + [(f"without {d}", dict(drop=(d,)), dict(drop=(d,))) for d in (
    "PINK", "201", "204", "archway", "dock", "lantern", "gallery gap", "hall gap", "night door", "gangway",
    "strongroom", "gateways", "x3x2", "palace front", "wicket", "lantern stair", "roof stair", "x1out", "x2out", "x3out", "door 4", "shelter")]


def say(r):
    actions, states, stuck, kinds = r
    if actions is None:
        return f"no solution ({states} states)"
    return f"{actions} door actions, {states} states, {stuck} stuck, {len(kinds)} kinds of end"


def table():
    """Each variant: the model as it is, the model counted as the solver counts, the solver; True if every solver's
    result is the same as the model's so counted in everything (door actions or no solution, states, stuck, the kinds of end
    by colour), and agrees with the model as it is on solution or not, door actions and stuck or not."""
    print(f"{'variant':<48} | {'model (m29v4.py as it is)':<54} | {'model, counted as the solver':<54} | solver")
    agree = True
    for title, mine, theirs in VARIANTS:
        with contextlib.redirect_stdout(io.StringIO()):
            m, h = model(**theirs), model(as_solver=True, **theirs)
        s = run(puzzle(**mine))
        same = s == h and m[0] == s[0] and bool(m[2]) == bool(s[2])     # (stuck None: no solution)
        agree &= same
        print(f"{title:<48} | {say(m):<54} | {say(h):<54} | {say(s)}" + ("" if same else "   <-- DIFFERS"))
    return agree


def main(argv):
    import prove
    try:
        print("\n".join(prove.proof("MAP29 v4", PUZZLE)))
    except SystemExit as e:                      # what stops the build: said, and the rest still shown
        print(f"PROOF FAILS: {e}")
        solve.solve(PUZZLE)
    print("    kinds of end (PINK always in c), by which blank became which:")
    for key, n in sorted(ends(PUZZLE).items(), key=str):
        print(f"        {key}   ({n} state{'s' if n > 1 else ''})")
    if argv[:1] == ["proof"]:
        return
    print()
    ok = table()
    print("\nmodel and solver agree on every variant" if ok else "\nMODEL AND SOLVER DISAGREE: see DIFFERS")


if __name__ == "__main__":
    main(sys.argv[1:])
