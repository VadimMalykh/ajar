"""The levels' kept proofs (build/proofs.json, not in git): their key and the file. tools/build.py keeps and finds
them; tools/map_parts.py (proof_kept) and tools/frame_survey.py (kept) look them up.

A proof depends on the solver's source (tools/solve.py) and on the puzzle as the solver is given it. The puzzle's
`names` (ajarmap.NAMES, the same in every level) are cut to the doors the puzzle has: the solver prints a name only
for a door of the puzzle (tools/solve.py, _moves: nm(c), c a door of p["doors"], a thief's loot or a lure's door,
which are doors of the puzzle too), so a colour added to or taken from NAMES keeps the proofs of the levels without it
(2026-12-21: BROWN added changed every key, and 30 proofs, 29 minutes, were made again). Each level keeps its last
KEEP proofs, so that going back to an earlier state of a level, or of the solver, finds its proof again.

build/proofs.json: {name: dict(key, lines, more=[dict(key, lines), ...])}, the newest first. A file of before
2026-12-21, {name: dict(key, lines)}, keyed by the SHA-1 of the solver and repr() of the whole puzzle, is read as it
is: a proof kept under that old key is taken for the new one when no name cut from the puzzle is in its lines (a cut
name would be printed there if the solver had used it; with the names cut, its lines are the same).
"""
import hashlib
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEPT = os.path.join(ROOT, "build", "proofs.json")
SOLVER = os.path.join(ROOT, "tools", "solve.py")
KEEP = 4


def solver():
    with open(SOLVER, "rb") as f:
        return f.read()


def given(puzzle):
    """The puzzle as the solver is given it: its names cut to its doors."""
    if isinstance(puzzle, dict) and isinstance(puzzle.get("names"), dict):
        return dict(puzzle, names={c: n for c, n in puzzle["names"].items() if c in puzzle.get("doors", {})})
    return puzzle


def key(source, puzzle):
    """(the key, the key as it was until 2026-12-21)."""
    return (hashlib.sha1(source + repr(given(puzzle)).encode()).hexdigest(),
            hashlib.sha1(source + repr(puzzle).encode()).hexdigest())


def load():
    try:
        with open(KEPT) as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def save(kept):
    tmp = KEPT + ".new"
    with open(tmp, "w") as f:
        json.dump(kept, f)
    os.replace(tmp, KEPT)


def entries(kept, name):
    was = kept.get(name) or {}
    return ([dict(key=was["key"], lines=was["lines"])] if "key" in was else []) + list(was.get("more", []))


def keep(kept, name, k, lines):
    """`name`'s proof for key k as its newest, with at most KEEP - 1 older ones behind it."""
    older = [e for e in entries(kept, name) if e["key"] != k]
    kept[name] = dict(key=k, lines=lines, more=older[:KEEP - 1])


def find(kept, name, source, puzzle):
    """(the kept lines of `name` for this puzzle, or None; the key)."""
    k, old = key(source, puzzle)
    es = entries(kept, name)
    for e in es:
        if e["key"] == k:
            return e["lines"], k
    cut = [n for c, n in (puzzle.get("names") or {}).items() if c not in puzzle.get("doors", {})] \
        if isinstance(puzzle, dict) and isinstance(puzzle.get("names"), dict) else []
    for e in es:
        if e["key"] == old and not any(n in line for n in cut for line in e["lines"]):
            return e["lines"], k
    return None, k
