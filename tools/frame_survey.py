"""The way out's brass frame takes any door: the survey (PLAN.md, "The way out's brass frame takes any door: the survey
and what was built (2026-12-10)"; the Owed item "B: the way out's brass frame takes any door, in the other maps").

    python3 tools/frame_survey.py CACHE.json [MAP ...]     survey those maps (every map below if none named)
    python3 tools/frame_survey.py CACHE.json table         the table, from what CACHE.json keeps

Each level whose night room is ajarmap.way_home(..., only=True) (and MAP22's, the same frame built by ajarmap.recess)
is taken from its own proof, and three variants of it are measured:
  A  as built: the brass frame takes the way out's door H only;
  B  the brass frame open: it takes what a plain frame of that level takes (any door), and any door hung there is a
     doorway between the night room and that door's far side; only H hung there makes the way out;
  C  open, and H's far side in the night room behind a pane of glass (way_home(grille="glass"), MAP26's): the far
     side is a region of its own with no way into the room, so nobody comes into the night room through H; hung in
     the brass frame H still makes the way out (in a PUZZLE: `home_door`).
For each: solvable or not, the shortest solution (door actions and steps), the states, the stuck states, what can be
lost for good (solve.solve and solve.lost, as tools/build.py's proof() calls them), the secret way out's figures
where the level has one (MAP15), and the necessity set: every door, key, sight, lure, dash, cause, frame and Stray
pool of the PUZZLE whose removal alone leaves the variant with no solution. A removal is first tried by replaying a
known solution (the variant's own, then A's) in the reduced puzzle: if one still plays, the part is not needed;
otherwise a search (solve._moves, stopping at the first win) decides. H itself is needed by definition and is not
searched. A's figures are the build's kept proof (build/proofs.json) where its key still matches, else solved here.

A map is clean under B when, against A: solvable with the same number of door actions, no stuck state, nothing more
lost, the necessity set the same or larger, and (MAP15) the secret way's figures the same.

MAP28 is proved by tools/puzzle28.py, whose last part (LastPart) holds the night room: the variants are written in its
own terms (its moves, its lost states, its L3 parts for the necessity set). MAP25 is proved by tools/puzzle25.py, a
proof by assertions with no search: only a reachability test in its terms is made. MAP18 is proved by a measure with
no notion of the frame: not surveyed.
Run in the build image, memory capped: docker run ... --memory 3g --memory-swap 3g ajar-build:2 pypy3 tools/frame_survey.py
"""
import copy
import gc
import hashlib
import importlib
import json
import os
import re
import sys
import time
from collections import deque

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import solve                                    # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# map: (module, the PUZZLE's name, the brass frame's id, H, what a plain frame of the level takes (None: any door))
from ajarmap import HOME, SECRET_HOME, BLUE, GREEN, VIOLET, PINK          # noqa: E402
PUZZLE_MAPS = {
    "MAP08": ("map_hinges8", "PUZZLE", HOME, BLUE, None),
    "MAP11": ("map_institute1", "PUZZLE", HOME, VIOLET, None),
    "MAP12": ("map_institute2", "PUZZLE", HOME, VIOLET, None),
    "MAP13": ("map_institute3", "PUZZLE", HOME, VIOLET, "NOT_LEAVES"),
    "MAP15": ("map_institute5", "PUZZLE", HOME, VIOLET, None),
    "MAP16": ("map_institute6", "PUZZLE", HOME, VIOLET, None),
    "MAP21": ("puzzle21", "BUILT", HOME, GREEN, None),
    "MAP22": ("puzzle22", "PUZZLE22", HOME, BLUE, None),
    "MAP23": ("puzzle23", "PUZZLE23", 109, BLUE, None),         # puzzle23.HOME23
    "MAP24": ("puzzle24", "PUZZLE24", 106, BLUE, None),         # puzzle24.HOME
}
SECRET = {"MAP15": (SECRET_HOME, PINK)}         # the secret way out the player builds


def _map24_clock(q):
    """MAP24's 106 open: the game looks at the frame's own args alone (ajar.zs UseFrame, then.zs ClockedRefuses), so
    the clocked door hangs NOW in a plain 106 and fills its twin 126 THEN, though 126 takes BLUE alone. The solver's
    twin rule would refuse it (126's `only`): 126 is given (BLUE, the clocked door), and the moves that hang it, or
    swap it in, from 126's side (which the game refuses: args[4] 5 there) are taken out of solve._moves while this map
    is surveyed (twin_clock_moves). Taking it down from 126's side the game allows (the refusal needs a door in hand)."""
    import ajarthen
    q["only"][126] = (BLUE, ajarthen.CLOCKED)


def twin_clock_moves():
    """solve._moves without "hang the clocked door in 126" and "swap ... for the clocked door in 126" (MAP24)."""
    plain = solve._moves
    if getattr(plain, "twin_clock", False):
        return

    def moves(p, state, nailed=False):
        for m in plain(p, state, nailed):
            if not re.search(r"(^hang|for) the clocked door in 126$", m[1]):
                yield m
    moves.twin_clock = True
    solve._moves = moves


TWIN_CLOCK = {"MAP24": _map24_clock}            # B as the game has it, where the brass frame has a twin
ORDER = ["MAP08", "MAP11", "MAP12", "MAP13", "MAP15", "MAP16", "MAP18", "MAP21", "MAP22", "MAP23", "MAP24", "MAP25", "MAP28"]


def check_ids():
    import puzzle23
    import puzzle24
    assert puzzle23.HOME23 == PUZZLE_MAPS["MAP23"][2] and puzzle24.HOME == PUZZLE_MAPS["MAP24"][2]


# --- the variants ------------------------------------------------------------------------------------------------------
def _twinned(p, f):
    return any(f in solve._twins(p, i) for i in range(len(solve.SPANS)))


def closed(p, f, h):
    """p with frame f taking H only (A): as the maps were built until 2026-12-10, whatever their PUZZLE now says."""
    q = copy.deepcopy(p)
    q["only"][f] = h
    return q


def opened(p, f, plain):
    """p with frame f taking what a plain frame takes (B). A frame with a twin keeps an `only` of its own (every door),
    or its twin's would hold for it too."""
    q = copy.deepcopy(p)
    if plain is not None:
        q["only"][f] = tuple(plain)
    elif _twinned(q, f):
        q["only"][f] = tuple(sorted(q["doors"]))
    else:
        q["only"].pop(f, None)
    return q


def paned(p, f, h):
    """p with H's far side at frame f's time a region of its own, behind glass (C); with home_door where the level is
    won by home_frame."""
    q = copy.deepcopy(p)
    d = q["doors"][h]
    if "home_before" in d and (f in q.get("befores", {}).values() or f in q.get("before_frames", ())):
        key = "home_before"
    elif "home_then" in d and (f in q.get("twins", {}).values() or f in q.get("then_frames", ()) or f in q.get("befores", {})):
        key = "home_then"
    else:
        key = "home"
    d[key] = d[key] + "|pane"
    if q.get("home_frame") == f:
        q["home_door"] = h
    return q


# --- the figures --------------------------------------------------------------------------------------------------------
def start_state(p):
    """solve.solve's start state (kept in step with solve.py)."""
    colours = sorted(p["doors"])
    blanks = solve._blanks(p)
    return (p["start"], None, tuple(
        ("frame", solve._now(p, d["frame"], d.get("span", 0)) if d.get("clock") else d["frame"]) if "frame" in d
        else ("thief",) if d.get("thief") else ("lean", d["lean"])
        for d in (p["doors"][c] for c in colours)), (), 1 if p.get("thief") else 0,
        0, p.get("lift", {}).get("at", 0), tuple(lu.get("home") for lu in p.get("lures", ())),
        tuple(p["causes"][n]["start"] for n in sorted(p.get("causes", {}))), tuple(None for _ in blanks))


def secret_figures(p, sec):
    """After solve.solve(p): the shortest way (door actions) to `sec` = (frame, door) hung, and whether it can be lost
    for good (a state not won from which it is never reached)."""
    f, c = sec
    i = sorted(p["doors"]).index(c)
    there = lambda s: s[2][i] == ("frame", f)
    dist, prev = solve.solve.plain
    ends = [s for s in dist if there(s)]
    if not ends:
        return dict(secret=None, secret_lost=None)
    best = min(ends, key=dist.get)
    back, dist2 = solve.solve.back, solve.solve.dist
    ok = {s for s in dist2 if there(s)}
    todo = list(ok)
    while todo:
        for s in back.get(todo.pop(), ()):
            if s not in ok:
                ok.add(s)
                todo.append(s)
    bad = [s for s in dist2 if s not in ok and not solve._won(p, s)]
    return dict(secret=dist[best], secret_lost=len(bad))


def full(p, sec=None):
    t = time.time()
    actions, steps, seen, stuck = solve.solve(p)
    out = dict(solvable=actions is not None, actions=actions, steps=steps, states=seen, stuck=len(stuck),
               stuck_example=str(stuck[0]) if stuck else None)
    if actions is not None:
        out["lost"] = [w for w, _ in solve.lost(p)]
        if sec:
            out.update(secret_figures(p, sec))
    out["seconds"] = round(time.time() - t)
    solve.solve.back = solve.solve.dist = solve.solve.plain = None     # (solve() keeps them on itself)
    gc.collect()
    return out


def stuck_path(p):
    """The fewest door actions into a stuck state (one from which the level can no longer be won), and the steps."""
    actions, steps, seen, stuck = solve.solve(p)
    dist, prev = solve.solve.plain
    stuck = [s for s in stuck if s in dist]
    out = None
    if stuck:
        s = min(stuck, key=dist.get)
        out, n = [], dist[s]
        while s in prev:
            s, what = prev[s]
            out.append(what)
        out = dict(actions=n, steps=out[::-1])
    solve.solve.back = solve.solve.dist = solve.solve.plain = None
    gc.collect()
    return out or ("not found: the stuck states are those of solve's second search (a dash, a thief, a pool: run from "
                   "another start), which keeps no way into them")


def kept(name, p):
    """A's figures from the build's kept proof, where its key still matches (tools/build.py)."""
    try:
        with open(os.path.join(ROOT, "build", "proofs.json")) as fh:
            k = json.load(fh).get(name)
        with open(solve.__file__, "rb") as fh:
            key = hashlib.sha1(fh.read() + repr(p).encode()).hexdigest()
    except (OSError, ValueError):
        return None
    if not k or k.get("key") != key:
        return None
    lines = k["lines"]
    m = re.match(r".*: solvable in (\d+) door actions, (\d+) states, (\d+) stuck", lines[0])
    if not m:
        return None
    steps = [x[4:] for x in lines[1:] if x.startswith("    ") and not x.startswith("        ")
             and not x.startswith("    can be lost") and not x.startswith("    the secret way out")]
    lost = next(x for x in lines if x.startswith("    can be lost for good: "))[len("    can be lost for good: "):]
    return dict(solvable=True, actions=int(m[1]), steps=steps, states=int(m[2]), stuck=int(m[3]), stuck_example=None,
                lost=[] if lost == "nothing" else lost.split(", "), kept=True)


def replay(q, steps):
    s = start_state(q)
    for st in steps:
        for _, what, n in solve._moves(q, s):
            if what == st:
                s = n
                break
        else:
            return False
    return solve._won(q, s)


def solvable(q):
    """Whether q is won by the player's moves alone (a search that stops at the first win); and the states seen."""
    s0 = start_state(q)
    seen, todo = {s0}, deque([s0])
    while todo:
        s = todo.popleft()
        if solve._won(q, s):
            return True, len(seen)
        for _, _, n in solve._moves(q, s):
            if n not in seen:
                seen.add(n)
                todo.append(n)
    return False, len(seen)


# --- the parts: each removal ------------------------------------------------------------------------------------------
def _drop_door(q, cs):
    for c in cs:
        q["doors"].pop(c)
    for f, v in list(q.get("only", {}).items()):
        if isinstance(v, tuple):
            q["only"][f] = tuple(x for x in v if x not in cs)
        elif v in cs:
            q["only"][f] = ()
    for k, sg in list(q.get("sights", {}).items()):
        if sg.get("through") in cs:
            q["sights"].pop(k)
        elif "lines" in sg:
            sg["lines"] = [ln for ln in sg["lines"] if not set(ln) & set(cs)]
    if q.get("thief", {}).get("takes"):
        q["thief"]["takes"] = tuple(x for x in q["thief"]["takes"] if x not in cs)
    for cz in q.get("causes", {}).values():
        if cz.get("door") in cs:
            cz["via"] = {}
    return q


def _drop_frames(q, fs):
    for f in fs:
        q["frames"].pop(f, None)
        q.get("only", {}).pop(f, None)
    for k in ("twins", "befores"):
        if k in q:
            q[k] = {a: b for a, b in q[k].items() if a not in fs and b not in fs}
    for k in ("then_frames", "before_frames"):
        if k in q:
            q[k] = tuple(x for x in q[k] if x not in fs)
    for sg in q.get("sights", {}).values():
        if "lines" in sg:
            lines = []
            for ln in sg["lines"]:
                ln = {c: tuple(x for x in v if x not in fs) for c, v in ln.items()}
                if all(ln.values()):
                    lines.append(ln)
            sg["lines"] = lines
    for cz in q.get("causes", {}).values():
        cz["via"] = {g: r for g, r in cz.get("via", {}).items() if g not in fs}
    return q


def parts(p, frame, h, sec=None):
    """[(name, a function giving the reduced puzzle)]: every door (a Pair, a Trio as one), key, sight, lure, dash,
    cause, frame (with its twins) and the Stray pool, but H and the brass frame (and the secret way's)."""
    nm = lambda c: p.get("names", {}).get(c, str(c))
    out, done = [], set()
    for c in sorted(p["doors"]):
        d = p["doors"][c]
        if c == h or c in done or (sec and c == sec[1]):
            continue
        if "pair" in d:
            group = (c, d["pair"])
            name = f"the Pair {sorted(nm(x) for x in group)[0].split()[-2]}" if " " in nm(c) else f"the Pair {c}"
        elif "trio" in d:
            group = tuple(x for x in sorted(p["doors"]) if p["doors"][x].get("trio", (None,))[0] == d["trio"][0])
            name = f"the Trio {d['trio'][0]}"
        else:
            group, name = (c,), nm(c)
        done |= set(group)
        out.append((name, lambda q, g=group: _drop_door(q, g)))
    for k in sorted(p.get("keys", {})):
        out.append((f"key {k}", lambda q, k=k: (q["keys"].pop(k), q)[1]))
    for k in sorted(p.get("sights", {})):
        out.append((f"key {k} ({p['sights'][k].get('say', 'a sight')})", lambda q, k=k: (q["sights"].pop(k), q)[1]))
    for i, lu in enumerate(p.get("lures", ())):
        out.append((f"the {lu.get('name', 'monster')} (key {lu['key']})",
                    lambda q, i=i: (q.__setitem__("lures", [x for j, x in enumerate(q["lures"]) if j != i]), q)[1]))
    dashes = p.get("dash")
    if isinstance(dashes, dict):
        out.append((f"the dash from {dashes['at']} to {dashes['to']}", lambda q: (q.pop("dash"), q)[1]))
    elif dashes:
        for i, dz in enumerate(dashes):
            out.append((f"the dash from {dz['at']} to {dz['to']}",
                        lambda q, i=i: (q.__setitem__("dash", [x for j, x in enumerate(q["dash"]) if j != i]), q)[1]))
    for n in sorted(p.get("causes", {})):
        out.append((f"the {n} (left as it starts)",
                    lambda q, n=n: (q["causes"][n].__setitem__("states", (q["causes"][n]["start"],)), q)[1]))
    if p.get("pool"):
        out.append(("the Stray pool", lambda q: (q.pop("pool"), q.pop("no_stray", None), q)[2]))
    if p.get("thief"):
        out.append(("the porter" if p["thief"].get("into") is not None else "the thief",
                    lambda q: (q.pop("thief"), q)[1]))
    fixed = {d["frame"] for d in p["doors"].values() if "frame" in d}
    fixed |= {p.get("thief", {}).get("into")}
    groups, seen = [], set()
    for f in sorted(p["frames"]):
        if f in seen:
            continue
        g, todo = {f}, [f]
        while todo:
            x = todo.pop()
            for i in range(len(solve.SPANS)):
                y = solve._twins(p, i).get(x)
                if y is not None and y not in g:
                    g.add(y)
                    todo.append(y)
        seen |= g
        groups.append(tuple(sorted(g)))
    for g in groups:
        if frame in g or (sec and sec[0] in g) or g[0] in fixed or set(g) & fixed:
            continue
        # a frame a door must fill to open a way (a walk link's "hung") stays a part like any other
        out.append(("frame " + "/".join(map(str, g)), lambda q, g=g: _drop_frames(q, g)))
    return out


# --- the cache ----------------------------------------------------------------------------------------------------------
class Cache:
    def __init__(self, path):
        self.path = path
        try:
            with open(path) as fh:
                self.data = json.load(fh)
        except (OSError, ValueError):
            self.data = {}

    def get(self, *keys):
        d = self.data
        for k in keys:
            if not isinstance(d, dict) or k not in d:
                return None
            d = d[k]
        return d

    def put(self, value, *keys):
        d = self.data
        for k in keys[:-1]:
            d = d.setdefault(k, {})
        d[keys[-1]] = value
        tmp = self.path + ".tmp"
        with open(tmp, "w") as fh:
            json.dump(self.data, fh, indent=1)
        os.replace(tmp, self.path)


def guarded(cache, compute, *keys):
    """compute(), kept at keys; a run that died in it (killed by the memory cap) is marked too large, not rerun."""
    have = cache.get(*keys)
    if have == "running":
        cache.put("too large (the run was killed)", *keys)
        return cache.get(*keys)
    if have is not None:
        return have
    cache.put("running", *keys)
    try:
        v = compute()
    except MemoryError:
        v = "too large (MemoryError)"
    cache.put(v, *keys)
    return v


def say(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


# --- a level with a PUZZLE ----------------------------------------------------------------------------------------------
def survey_puzzle(name, cache):
    modname, attr, frame, h, plain = PUZZLE_MAPS[name]
    mod = importlib.import_module(modname)
    base = getattr(mod, attr)
    plain = getattr(mod, plain) if plain else None
    sec = SECRET.get(name)
    a = closed(base, frame, h)
    if sec:
        a = closed(a, *sec)
    variants = {"A": a, "B": opened(a, frame, plain)}
    if name in TWIN_CLOCK:
        TWIN_CLOCK[name](variants["B"])
        twin_clock_moves()                      # (A is not touched by it: there 106 and 126 take BLUE alone)
    if sec:                                     # MAP15: the secret one alone, and both together
        variants["Bs"] = opened(a, sec[0], plain)
        variants["Bb"] = opened(variants["B"], sec[0], plain)
    pane = {"B": ("C", lambda q: paned(q, frame, h)),
            "Bs": ("Cs", lambda q: paned(q, sec[0], sec[1])),
            "Bb": ("Cb", lambda q: paned(paned(q, frame, h), sec[0], sec[1]))}

    def figures(v, p):
        def compute():
            if v == "A" and not sec:
                k = kept(name, p)
                if k:
                    say(name, v, "from the kept proof")
                    return k
            say(name, v, "solving")
            return full(p, sec)
        f = guarded(cache, compute, name, v, "fig")
        say(name, v, summary(f))
        return f

    def necessity(v, p, witnesses):
        res = {}
        for pname, cut in parts(p, frame, h, sec):
            def compute(cut=cut):
                q = cut(copy.deepcopy(p))
                for w in witnesses:
                    if w and replay(q, w):
                        return dict(needed=False, by="replay")
                try:
                    ok, n = solvable(q)
                except ValueError as e:
                    return dict(needed=None, by=f"not modelled: {e}")
                gc.collect()
                return dict(needed=not ok, by="search", states=n)
            r = guarded(cache, compute, name, v, "nec", pname)
            res[pname] = r
            if isinstance(r, dict) and r.get("by") == "search":
                say(name, v, "without", pname, "needed" if r["needed"] else "not needed", r.get("states"))
        return res

    todo = ["B"] + (["Bs", "Bb"] if sec else [])
    if PHASE == "stuck":                        # the way into a stuck state, where a variant has one
        for v, p in [(v, variants[v]) for v in todo] + [(pane[v][0], pane[v][1](variants[v])) for v in todo]:
            f = cache.get(name, v, "fig")
            if isinstance(f, dict) and f.get("stuck") and cache.get(name, v, "stuck_path") is None:
                say(name, v, "the way into a stuck state")
                cache.put(guarded(cache, lambda: stuck_path(p), name, v, "stuck_path_run"), name, v, "stuck_path")
            gone = sorted(needed(cache, name, "A")[0] - needed(cache, name, v)[0],
                          key=lambda k: (not k.startswith("key"), k))
            if gone and isinstance(f, dict) and cache.get(name, v, "route") is None:     # (not where B was too large)
                cut = dict(parts(p, frame, h, sec))[gone[0]]
                say(name, v, "a solution without", gone[0])

                def route(q=cut(copy.deepcopy(p)), part=gone[0]):
                    actions, steps, seen, stuck = solve.solve(q)
                    solve.solve.back = solve.solve.dist = solve.solve.plain = None
                    gc.collect()
                    return dict(part=part, actions=actions, steps=steps)
                cache.put(guarded(cache, route, name, v, "route_run"), name, v, "route")
        return
    if PHASE == "fig":                          # the full solves alone, C's too, one to a process (see main)
        for v, p in [("A", variants["A"])] + [x for v in todo for x in ((v, variants[v]), (pane[v][0], pane[v][1](variants[v])))]:
            if cache.get(name, v, "fig") is None:
                figures(v, p)
                return
        say(name, "all figures kept")
        return
    fa = figures("A", variants["A"])
    if not isinstance(fa, dict):
        return
    necessity("A", variants["A"], [fa.get("steps")])
    for v in todo:
        fb = figures(v, variants[v])
        necessity(v, variants[v], [fb.get("steps"), fa.get("steps")] if isinstance(fb, dict) else [fa.get("steps")])
        if not clean(cache, name, v)[0]:
            c, make = pane[v]
            pc = make(variants[v])
            fc = figures(c, pc)
            necessity(c, pc, ([fc.get("steps")] if isinstance(fc, dict) else []) + [fa.get("steps")])


def summary(f):
    if not isinstance(f, dict):
        return str(f)
    if not f["solvable"]:
        return f"no solution ({f['states']} states)"
    s = f"{f['actions']} door actions, {len(f['steps'])} steps, {f['states']} states, {f['stuck']} stuck, " \
        f"lost: {', '.join(f.get('lost') or []) or 'nothing'}"
    if "secret" in f:
        s += f"; the secret way out: {f['secret']} door actions, lost from {f['secret_lost']} states"
    return s


def needed(cache, name, v):
    nec = cache.get(name, v, "nec") or {}
    out, odd = set(), []
    for k, r in nec.items():
        if isinstance(r, dict) and r.get("needed"):
            out.add(k)
        elif not isinstance(r, dict) or r.get("needed") is None:
            odd.append(f"{k}: {r if not isinstance(r, dict) else r.get('by')}")
    return out, odd


def clean(cache, name, v, against="A"):
    """The brief's test of variant v against A (see the module's docstring). Returns (bool, [the reasons it is not])."""
    a, b = cache.get(name, against, "fig"), cache.get(name, v, "fig")
    why = []
    if not isinstance(a, dict) or not isinstance(b, dict):
        return False, ["not measured: " + str(b if not isinstance(b, dict) else a)]
    if not b["solvable"]:
        why.append("no solution")
    else:
        if b["actions"] != a["actions"]:
            why.append(f"{b['actions']} door actions against {a['actions']}")
        if b["stuck"]:
            why.append(f"{b['stuck']} stuck states")
        more = set(b.get("lost") or []) - set(a.get("lost") or [])
        if more:
            why.append("more can be lost: " + ", ".join(sorted(more)))
        if "secret" in a and (b.get("secret"), b.get("secret_lost")) != (a.get("secret"), a.get("secret_lost")):
            why.append(f"the secret way out {b.get('secret')} door actions (lost from {b.get('secret_lost')} states) "
                       f"against {a.get('secret')} ({a.get('secret_lost')})")
    na, odd_a = needed(cache, name, against)
    nb, odd_b = needed(cache, name, v)
    if na - nb:
        why.append("no longer needed: " + ", ".join(sorted(na - nb)))
    if odd_a or odd_b:
        why.append("necessity not settled: " + "; ".join(odd_a + odd_b))
    return not why, why


# --- MAP28: puzzle28.LastPart -------------------------------------------------------------------------------------------
def last_part_class(variant):
    """LastPart for a variant. Since 2026-12-10 puzzle28.LastPart is B itself (BRASS_ANY: GREEN hangs in the brass
    frame, which opens the inside onto GREEN's far side in the line office, the inside again; it is taken down again,
    or VIOLET swapped in for it). A: BRASS_ANY off, the frame VIOLET's alone. C: B, and VIOLET's far side behind a pane:
    through VIOLET from a frame the player stands in its recess ("pane") and goes no further; out of it only back
    through VIOLET, and nobody leaves the room by VIOLET's far side."""
    import puzzle28 as P

    class Closed(P.LastPart):
        BRASS_ANY = False

    class Paned(P.LastPart):
        BRASS_ANY = True

        def moves(self, st):
            r, v, vi, gr, op = st
            out = []
            if r == "pane":
                if vi in P.LAST_FRAMES and self.passable(vi, v):
                    carry = " with GREEN in hand" if gr == "hand" else ", empty-handed"
                    out.append((("through", f"back out through VIOLET onto {P.LAST_FRAME_NAME[vi]}{carry}"),
                                (P.LAST_FRAMES[vi], v, vi, gr, op)))
                return out
            for w, nx in super().moves(st):
                if w[0] == "through" and nx[0] == "inside" and "through VIOLET in" in w[1]:
                    nx = ("pane",) + nx[1:]
                    w = (w[0], w[1].replace("into the night room's west end", "into its recess behind the pane"))
                if r == "inside" and w[0] == "through" and w[1].startswith("out through VIOLET's far side"):
                    continue
                out.append((w, nx))
            return out
    assert P.LastPart.BRASS_ANY
    return {"A": Closed, "B": P.LastPart, "C": Paned}[variant]


def survey_last28(cache):
    import puzzle28 as P
    flags = ("no_winder", "no_f131", "no_line2", "no_line5", "no_store_door", "no_green")
    names = {"no_winder": "the winder", "no_f131": "the station's frame (131)", "no_line2": "LINE 2",
             "no_line5": "LINE 5", "no_store_door": "the store's door", "no_green": "GREEN"}
    for v in ("A", "B", "C"):
        def compute(v=v):
            lp = last_part_class(v)()
            seen, good, first = lp.search()
            w = P.LastPart.way(seen, first) if first else []
            out = dict(solvable=first is not None, moves=len(w),
                       actions=sum(1 for x in w if x[0] in ("hang", "take", "swap")),
                       steps=[x[1] for x in w], states=len(seen), stuck=len([s for s in seen if s not in good]),
                       lost=[], kept=False)
            nec = {}
            for fl in flags:
                lq = last_part_class(v)(**{fl: True})
                s2, g2, f2 = lq.search()
                nec[names[fl]] = dict(needed=f2 is None, by="search", states=len(s2))
            out["nec"] = nec
            return out
        if v == "C" and clean(cache, "MAP28", "B")[0]:
            continue
        f = guarded(cache, compute, "MAP28", v, "all")
        if isinstance(f, dict):
            cache.put({k: x for k, x in f.items() if k != "nec"}, "MAP28", v, "fig")
            cache.put(f["nec"], "MAP28", v, "nec")
        say("MAP28", v, summary(cache.get("MAP28", v, "fig")))


# --- MAP25: puzzle25, in its own terms ----------------------------------------------------------------------------------
def survey25(cache):
    """puzzle25 proves by assertions (no search, no door actions): what an open brass frame AFTER could add is tested
    as reachability. For every set of Doom's keys with which the night room AFTER is reached on foot from the hall AFTER
    (where BLUE leans), with RED or GREEN hung AFTER in the brass frame (door_links: the night room AFTER to that door's
    far side AFTER), the places reached from every place AFTER are compared with the same keys and no door there."""
    import itertools
    import puzzle25 as P

    def compute():
        diffs, tried, keysets = [], 0, 0
        for n in range(len(P.KEYS) + 1):
            for ks in itertools.combinations(sorted(P.KEYS), n):
                foot = P.State(doors={P.CLOCKED: ("now", P.MACHINE)}, keys=ks, at="A_HALL", shutter=True)
                if "A_NIGHT" not in foot.reach():
                    continue
                keysets += 1
                for d in (P.RED, P.GREEN):
                    hung = P.State(doors={P.CLOCKED: ("now", P.MACHINE), d: ("after", P.BRASS)}, keys=ks, shutter=True)
                    for frm in sorted(P.AFTER_PLACES):
                        tried += 1
                        a, b = foot.reach(frm), hung.reach(frm)
                        if a != b:
                            diffs.append(f"{P.NAMES[d]} in the brass frame AFTER, keys {', '.join(ks) or 'none'}: from "
                                         f"{frm} also {', '.join(sorted(b - a))}")
        return dict(keysets=keysets, tried=tried, diffs=diffs, far={P.NAMES[c]: "A_" + P.FAR_PLACE[c] for c in P.FAR_PLACE})
    f = guarded(cache, compute, "MAP25", "reach")
    say("MAP25", f if not isinstance(f, dict) else f"{f['keysets']} key sets, {f['tried']} comparisons, "
                                                  f"{len(f['diffs'])} differ")


# --- the table ------------------------------------------------------------------------------------------------------------
NOT_SURVEYED = {
    "MAP18": "proved by a measure of its own (map_clockdept.measure: one piece on foot, the run's clock and ways), "
             "which has no notion of the brass frame or of which door it takes: BLUE is left out of the track by "
             "design and the night room is behind the shutter. Not surveyed.",
}
NAMES_H = {"MAP08": "BLUE", "MAP11": "VIOLET", "MAP12": "VIOLET", "MAP13": "VIOLET", "MAP15": "VIOLET (secret: PINK)", "MAP16": "VIOLET",
           "MAP18": "BLUE", "MAP21": "GREEN", "MAP22": "BLUE", "MAP23": "BLUE", "MAP24": "BLUE", "MAP25": "BLUE",
           "MAP28": "VIOLET"}
LABEL = {"A": "A", "B": "B", "C": "C", "Bs": "B, the secret frame alone open", "Cs": "C, the secret frame",
         "Bb": "B, both frames open", "Cb": "C, both frames"}


def table(cache):
    out = []
    for name in ORDER:
        out.append(f"{name} (H = {NAMES_H[name]})")
        if name in NOT_SURVEYED:
            out.append("    " + NOT_SURVEYED[name])
            out.append("")
            continue
        if name == "MAP25":
            f = cache.get("MAP25", "reach")
            if isinstance(f, dict):
                skull = [d for d in f["diffs"] if "red skull" in d.split(":")[0]]
                out.append(f"    reachability in puzzle25's terms: {f['keysets']} sets of Doom's keys reach the night room "
                           f"AFTER on foot from the hall AFTER; with RED or GREEN hung AFTER in the brass frame "
                           f"(far sides AFTER: {f['far']}), {f['tried']} comparisons, {len(f['diffs'])} differ, "
                           f"{len(skull)} of them with the red skull in hand (without it there is no experiment, so "
                           f"no AFTER: red_lines)")
                for d in f["diffs"][:4] + skull[:8]:
                    out.append("        " + d)
            else:
                out.append(f"    {f}")
            out.append("    verdict: not surveyed by the test (no door actions, stuck states or losses in this model)")
            out.append("")
            continue
        a_nec, _ = needed(cache, name, "A")
        for v in ("A", "B", "C", "Bs", "Cs", "Bb", "Cb"):
            f = cache.get(name, v, "fig")
            if f is None:
                continue
            line = f"    {LABEL[v]}: {summary(f)}" + (" (the kept proof)" if isinstance(f, dict) and f.get("kept") else "")
            out.append(line)
            if v != "A" and not cache.get(name, v, "nec"):
                out.append("        (its figures alone: measured with the others in one run, but B is clean, so C is "
                           "not asked for and its necessity set was not measured)" if v.startswith("C") else
                           "        its necessity set was not measured")
                continue
            nec, odd = needed(cache, name, v)
            if v == "A":
                out.append(f"        needed: {', '.join(sorted(nec)) or 'nothing'} (and H)")
            else:
                gone, more = a_nec - nec, nec - a_nec
                if gone or more:
                    out.append("        needed against A: " + "; ".join(
                        x for x in ((("no longer: " + ", ".join(sorted(gone))) if gone else ""),
                                    (("now also: " + ", ".join(sorted(more))) if more else "")) if x))
                else:
                    out.append("        needed: the same as A")
            if odd:
                out.append("        not settled: " + "; ".join(odd))
            if v != "A":
                ok, why = clean(cache, name, v)
                out.append(f"        verdict: {'clean' if ok else 'not clean: ' + '; '.join(why)}")
                if not ok and isinstance(f, dict) and f.get("solvable"):
                    out.append("        its shortest solution:")
                    out += ["            " + s for s in f["steps"]]
                sp = cache.get(name, v, "stuck_path")
                if isinstance(sp, dict):
                    out.append(f"        the fewest door actions into a stuck state ({sp['actions']}):")
                    out += ["            " + s for s in sp["steps"]]
                elif sp is not None:
                    out.append(f"        the way into a stuck state: {sp}")
                r = cache.get(name, v, "route")
                if isinstance(r, dict):
                    out.append(f"        a shortest solution without {r['part']} ({r['actions']} door actions):")
                    out += ["            " + s for s in r["steps"]]
                elif r is not None:
                    out.append(f"        a solution without what is no longer needed: {r}")
        out.append("")
    return out


PHASE = os.environ.get("FRAME_SURVEY", "")      # "fig": the full solves alone; else both (the kept ones are not redone)


def main(argv):
    """MAP15's and MAP21's full solves of B and C do not fit PyPy's 3 GB (killed, 2026-12-10): they were run with
    FRAME_SURVEY=fig under CPython (the ajar-tools image, the same cap), each map in a process of its own, and their
    necessity sets afterwards under PyPy (the searches for them keep a set of states only)."""
    if len(argv) < 1:
        sys.exit(__doc__)
    cache = Cache(argv[0])
    rest = argv[1:]
    if rest == ["table"]:
        print("\n".join(table(cache)))
        return
    check_ids()
    for name in rest or ORDER:
        if name in PUZZLE_MAPS:
            survey_puzzle(name, cache)
        elif name == "MAP28":
            survey_last28(cache)
        elif name == "MAP25":
            survey25(cache)
        elif name in NOT_SURVEYED:
            say(name, "not surveyed")
        else:
            sys.exit(f"no such map in the survey: {name}")


if __name__ == "__main__":
    main(sys.argv[1:])
