"""A level's proof: what the solver (tools/solve.py) has to say about its puzzle, as the lines the build prints.

tools/build.py proves a puzzle whose proof is not kept in build/proofs.json by running this file in a process of its
own, before it makes any map (2026-12-11: PyPy gives no heap back, so a big proof in the build's own process, MAP15's
or MAP21's with their open frames, or every level again after a change to tools/solve.py, came on top of the 1.9 GB
the maps hold and was killed at the container's 3 GB). So this file imports the solver and nothing of the build:
never a map module, never build.py.

    pypy3 tools/prove.py <todo.pickle> <index> <out.json>

<todo.pickle>: a list of (name, key, puzzle); the puzzle at <index> is proved and its lines written to <out.json>
as a JSON list, exit 0. A level that fails (no solution, can get stuck, loses a thing on a `complete` level, no way
to the secret way out) prints what the build prints and exits non-zero, writing nothing.
"""
import json
import os
import pickle
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import solve                                     # noqa: E402


def proof(name, puzzle):
    """What the solver has to say about a level, as lines to print; a level
    that fails stops the build."""
    out = []
    actions, steps, seen, stuck = solve.solve(puzzle)
    if actions is None:
        sys.exit(f"{name}: no solution")
    out.append(f"{name}: solvable in {actions} door actions, {seen} states, {len(stuck)} stuck")
    out += ["    " + s for s in steps]
    if puzzle.get("home_chain", {}).get("secret"):
        n, more = solve.secret(puzzle)
        if n is None:
            sys.exit(f"{name}: no way to the secret way out")
        out.append(f"    the secret way out: {n} door actions")
        out += ["        " + s for s in more]
    if stuck:
        print("\n".join(out))
        sys.exit(f"{name}: the player can get stuck, e.g. {stuck[0]}")
    gone = solve.lost(puzzle)
    out.append(f"    can be lost for good: {', '.join(w for w, _ in gone) or 'nothing'}")
    # `optional`: what a `complete` level may lose all the same (a secret behind a Stray door that stays open five
    # seconds: MAP29's call office, the fitter's lab's call box); printed above, not a failure
    gone = [(w, at) for w, at in gone if w not in puzzle.get("optional", ())]
    if gone and puzzle.get("complete"):
        print("\n".join(out))
        sys.exit(f"{name}: {gone[0][0]} can be lost, e.g. from {gone[0][1]}")
    return out


class _Plain(pickle.Unpickler):
    """A puzzle is plain data (dicts, lists, tuples, strings, numbers). Anything else in the pickle would be loaded
    by importing the module it came from, a map module among them: refused, so that this process stays small."""

    def find_class(self, module, name):
        if module == "builtins" and name in ("set", "frozenset", "tuple", "list", "dict"):
            return super().find_class(module, name)
        raise pickle.UnpicklingError(f"not plain data in a puzzle: {module}.{name}")


def main(argv):
    todo, index, out = argv
    with open(todo, "rb") as f:
        name, _key, puzzle = _Plain(f).load()[int(index)]
    lines = proof(name, puzzle)
    sys.stdout.flush()
    with open(out, "w") as f:
        json.dump(lines, f)


if __name__ == "__main__":
    main(sys.argv[1:])
