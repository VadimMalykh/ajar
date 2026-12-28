"""Builds build/ajar.pk3 from src/ plus generated textures and maps."""
import hashlib
import json
import os
import sys
import zipfile

sys.path.insert(0, os.path.dirname(__file__))
import buildcache                               # noqa: E402 (first of ours: it hashes what is loaded)
from buildtime import TIMES, timed, table as time_table   # noqa: E402 (each step's seconds in the log)
import time                                     # noqa: E402

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(root, "build"), exist_ok=True)


def kept_model(name, files, call, interpreter, quick_skips):
    """The lines of MAP26's or MAP27's model (`call`: module.function, which returns them; SystemExit when a line
    fails), kept in build/puzzle<NN>.json (not in git) beside the SHA-1 of `files` (tools/, the files it is made
    from) and printed from there while none of them changes. Made again, the model runs in a process of its own
    under `interpreter`, before anything else of the build: what its search held goes with that process (2026-12-10:
    PyPy gives no heap back, and MAP26's model alone takes it to 4.2 GB; under CPython 2.1 GB). A failing model
    stops the build and keeps nothing."""
    at = os.path.join(root, "build", f"puzzle{name[3:]}.json")
    key = hashlib.sha1()
    for name_ in files:
        with open(os.path.join(root, "tools", name_), "rb") as f:
            key.update(f.read())
    key = key.hexdigest()
    try:
        with open(at) as f:
            kept = json.load(f)
    except (OSError, ValueError):
        kept = {}
    if kept.get("key") == key:
        return kept["lines"] + [f"    ({name}'s model: kept lines, {' and '.join('tools/' + f for f in files)} unchanged "
                                f"since {kept.get('when', '?')})"]
    if quick_skips and os.environ.get("AJAR_QUICK"):
        return [f"    {name}'s model: not run (AJAR_QUICK) and none kept for this tools/{files[0]}"]
    import subprocess
    import tempfile
    import time
    module = call.split(".")[0]
    print(f"{name}'s model: running ({call}, {interpreter})", flush=True)
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "lines.json")
        code = (f"import json, sys; sys.path.insert(0, {os.path.join(root, 'tools')!r}); import {module}; "
                f"json.dump({call}(), open({out!r}, 'w'))")
        if subprocess.run([interpreter, "-c", code], env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1")).returncode:
            sys.exit(f"{name}'s model stopped the build (above); nothing kept")
        with open(out) as f:
            lines = json.load(f)
    with open(at, "w") as f:
        json.dump(dict(key=key, lines=lines, when=time.strftime("%Y-%m-%d %H:%M")), f)
    return lines


# MAP26 is made by tools/classic.py (from the player's own doom2.wad, into ajar-classic.pk3 only); its model has no
# id's numbers in it and is checked here, with the other levels' (tools/puzzle26.py: stops the build when a line fails).
# Its fourth version takes about a quarter of an hour; with AJAR_QUICK it is not run (its kept lines are printed, as
# the others'). It runs under CPython where there is one (/usr/bin/python3, in ajar-build as in ajar-tools): under
# PyPy it needs 3 GB and more, under CPython 2.1 (2026-12-10).
# MAP27 (tools/classic.py, tools/map_vacant.py) the same way: its model (tools/puzzle27.py on tools/puzzle27v2.py,
# Refueling Base's house) stops the build when a line fails (puzzle27.WANT); seven minutes under CPython, two under
# PyPy (kept since 2026-12-10), and run even with AJAR_QUICK when none are kept for the two files.
_t = time.time()
lines26 = kept_model("MAP26", ["puzzle26.py"], "puzzle26.check",
                     "/usr/bin/python3" if os.path.exists("/usr/bin/python3") else sys.executable, True)
lines27 = kept_model("MAP27", ["puzzle27.py", "puzzle27v2.py"], "puzzle27.build_lines", sys.executable, False)
timed("MAP26's and MAP27's models", _t)

# The levels' proofs (tools/solve.py, run by tools/prove.py). A proof is kept in build/proofs.json (not in git) for
# as long as what it depends on is the same: the solver's source and the puzzle as the solver is given it, whose
# `names` hold only the names of the doors the puzzle has (tools/proofkeys.py; the solver uses a name only to print a
# door of the puzzle, "_moves", nm). Each level keeps its last proofkeys.KEEP proofs, so that going back to an earlier
# state of a level, or of the solver, finds its proof again (2026-12-21: a door colour added to ajarmap.NAMES changed every key,
# and 30 proofs, 29 minutes, were made again for levels that do not use it).
# The proofs that are not kept are found after the maps are made (the proof loop below) and made at the very end of
# the build, after the package is written and checked: the build writes them to build/proofs-todo.pickle and starts
# this file again in its place (os.execve: the process and the 1.9 GB the maps hold go), with AJAR_PROOFS_PASS=1,
# which proves them here, before anything else, and ends (2026-12-21; until then the build started again before the
# pictures and made every map a second time). A proof that fails fails the build, the package written (as a failed
# squarecheck). Each is proved in a process of its own, one at a time, and kept. 2026-12-11: PyPy gives no heap
# back, so in the build's own process MAP15's proof (1.9 million states) and MAP21's (3.2 million) with their open
# frames, or every level again after a change to tools/solve.py, came on top of the maps and were killed at 3 GB.
# The proofs run under PyPy (sys.executable) but for those in CPYTHON_PROOFS, under CPython where there is one
# (/usr/bin/python3), which holds less for a large search (as MAP26's model above); their lines are the same under
# both. MAP21: its proof (2,377,061 states, the frame still GREEN's alone) was killed under PyPy at 3 GB in a process
# of its own, at 3,046 MB (2026-12-11); under CPython it took 1.5 GB and 25 minutes, on a machine busy with other
# builds (with the brass frame open, 3,230,497 states: 2.2 GB and 21 minutes). MAP15's, 1,295,518 states, took 1.8 GB
# under PyPy; with its brass frame open, 1,869,976 states, 2,682 MB: it passed, with a tenth of the 3 GB to spare, so
# it is proved under CPython as well (2026-12-12). MAP22's, 1,454,656 states, took 2,029 MB under PyPy; with PINK's room
# and the fire stair as a cause, 3,081,648 states: under CPython 2,189 MB and 19 minutes on a busy machine (2026-12-25).
CPYTHON_PROOFS = {"MAP15", "MAP21", "MAP22"}
import proofkeys                                # noqa: E402 (the key and build/proofs.json)
todo_at = os.path.join(root, "build", "proofs-todo.pickle")


if os.path.exists(todo_at) and os.environ.get("AJAR_PROOFS_PASS"):
    import pickle
    import subprocess
    import tempfile
    with open(todo_at, "rb") as f:
        todo = f.read()
    os.remove(todo_at)                          # at once: a build stopped below does not find it again
    kept = proofkeys.load()
    _t_proofs = time.time()
    with tempfile.TemporaryDirectory() as tmp:
        with open(os.path.join(tmp, "todo.pickle"), "wb") as f:
            f.write(todo)
        for i, (name, key, _) in enumerate(pickle.loads(todo)):
            level = name.split()[0]
            python = ("/usr/bin/python3" if level in CPYTHON_PROOFS and os.path.exists("/usr/bin/python3")
                      else sys.executable)
            print(f"{name}: proving ({os.path.basename(python)}, a process of its own)", flush=True)
            t = time.time()
            out = os.path.join(tmp, "lines.json")
            run = subprocess.Popen([python, os.path.join(root, "tools", "prove.py"), os.path.join(tmp, "todo.pickle"),
                                    str(i), out], env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
            _, status, usage = os.wait4(run.pid, 0)     # wait4: the child's own peak memory (ru_maxrss, KB)
            run.returncode = code = os.waitstatus_to_exitcode(status)
            if code < 0 or code == 137:
                sys.exit(f"{name}: its proof was killed (signal {-code if code < 0 else 9}) at "
                         f"{usage.ru_maxrss // 1024} MB: it did not fit the memory. Run it under CPython "
                         f"(CPYTHON_PROOFS in tools/build.py), or give the build more (BUILD_MEM=5g ./build.sh, "
                         f"`free -m` first). The package is written, the build fails")
            if code:
                sys.exit(f"{name}: its proof stopped the build (above). The package is written, the build fails")
            with open(out) as f:
                proofkeys.keep(kept, name, key, json.load(f))
            proofkeys.save(kept)                # after each: a later failure keeps what was proved
            print(f"    ({name}: proved in {time.time() - t:.0f} s, {usage.ru_maxrss // 1024} MB at most)", flush=True)
            TIMES.append((f"proof {name}", time.time() - t))
    timed("proofs", _t_proofs)
    time_table()
    sys.exit(0)
if os.path.exists(todo_at):                     # left by a build stopped before its proofs: made again below
    os.remove(todo_at)
# The maps, the pictures, the title, the sounds and the music (tools/build_gen.py): made, or kept from an earlier build
# when nothing they read has changed since (tools/buildcache.py; AJAR_NOCACHE=1: made)
_t = time.time()
made = buildcache.run("gen", lambda: __import__("build_gen").RESULT, "the maps, pictures, title, sounds and music")
timed("maps, pictures, title, sounds and music" + ("" if "build_gen" in sys.modules else " (kept)"), _t)
wads, drawn, title, more, sounds, tunes, own = (made["files"][k] for k in
                                                ("wads", "drawn", "title", "more", "sounds", "tunes", "own"))
puzzles, measure, edits = made["data"]["puzzles"], made["data"]["measure"], made["data"]["edits"]

from prove import proof                         # noqa: E402,F401 (the proof itself: tools/prove.py)

# A level may have more puzzles than its PUZZLE: PUZZLES = {part: a puzzle}, a part of it proved by itself (MAP12's
# test bay, 2026-12-11: a stand and a Trio, which the solver does not model beside the level's lift). Each is proved
# and kept as "<level> <part>"; a failure stops the build. One that is not kept is proved at the end of the build
# (above, AJAR_PROOFS_PASS); proved there and still not kept in the next build, a key differs between two runs.
kept = proofkeys.load()
solver = proofkeys.solver()
proofs, todo, migrated = [], [], False
for name, puzzle in ([] if os.environ.get("AJAR_QUICK") else puzzles):     # AJAR_QUICK=1 ./build.sh: no solver
    lines, key = proofkeys.find(kept, name, solver, puzzle)
    if lines is None:
        todo.append((name, key, proofkeys.given(puzzle)))
        continue
    if not any(e["key"] == key for e in proofkeys.entries(kept, name)):
        proofkeys.keep(kept, name, key, lines)  # kept under the old key: under the new one from now on
        migrated = True
    proofs.append((name, lines))
if migrated:
    proofkeys.save(kept)
if todo:
    import pickle
    for name, _, puzzle in todo:
        try:
            pickle.dumps(puzzle)
        except Exception as e:
            sys.exit(f"{name}: its puzzle cannot be handed to tools/prove.py ({type(e).__name__}: {e})")
    print(f"proofs not kept: {', '.join(name for name, _, _ in todo)}; made at the end of the build, in processes of "
          f"their own", flush=True)
for name, lines in proofs:
    print("\n".join(lines))
print("\n".join(measure))                       # a level checked another way: its own figures (MAP18, MAP19)
# MAP26's and MAP27's models: run (or their kept lines read) at the top, before the maps are made (kept_model)
print("\n".join(lines26))
print("\n".join(lines27))

# AJAR_OUT=build/mine.pk3 ./build.sh: another file, so that two sessions building at once do not write over each other
out = os.path.join(root, os.environ.get("AJAR_OUT") or os.path.join("build", "ajar.pk3"))
_t = time.time()
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    src = os.path.join(root, "src")
    # a map may ask for lines of its mapinfo.txt block to be changed (edits: tools/build_gen.py); with none asked
    # for, the file goes in as it is
    for d, _, files in os.walk(src):
        for f in files:
            p = os.path.join(d, f)
            if os.path.relpath(p, src) == "mapinfo.txt" and (edits or "mapinfo.txt" in more):
                with open(p) as fh:
                    text = fh.read()
                for name, changes in edits.items():
                    at = text.index(f'\nmap {name} "')
                    end = text.index("\n}", at)
                    block = text[at:end]
                    for old, new in changes.items():
                        assert block.count(old) == 1, (name, old)
                        block = block.replace(old, new)
                    text = text[:at] + block + text[end:]
                z.writestr("mapinfo.txt", text + more.pop("mapinfo.txt", b"").decode())
                continue
            if os.path.relpath(p, src) in more:
                with open(p, "rb") as fh:
                    z.writestr(os.path.relpath(p, src), fh.read() + more.pop(os.path.relpath(p, src)))
                continue
            z.write(p, os.path.relpath(p, src))
    for name, data in drawn.items():
        if name in more:
            data = (data if isinstance(data, bytes) else data.encode()) + more.pop(name)
        z.writestr(name, data)
    assert not more, more                       # text to add to a file that is not there
    for name, data in title.items():
        z.writestr(name, data)
    for name, data in sounds.items():           # the door sounds, their sndinfo.txt and ajsounds.txt
        z.writestr(name, data)
    for name, data in {**tunes, **own}.items():
        z.writestr(name, data, zipfile.ZIP_STORED if name.startswith("music/AJT") else zipfile.ZIP_DEFLATED)
    for name, wad in wads.items():
        z.writestr(f"maps/{name}.wad", wad)
timed("zip", _t)
print("built", out)


def sprite_clashes(path):
    """Sprite names two drawings share (2026-12-16: MAP07's globe, AJGB A1..A8 since November, showed the gate lab's
    leaf 2, AJGB A0 in textures.txt since 2026-12-07; Vadim saw "a wooden door always looking by one side to me").
    A frame drawn both from every side (A0) and from some sides (A1..) is two things under one name; so is a name that
    comes both from sprites/ and from a Sprite in textures.txt."""
    import collections
    import re
    frames, whence = collections.defaultdict(set), collections.defaultdict(set)
    with zipfile.ZipFile(path) as zz:
        for n in zz.namelist():
            f = re.fullmatch(r"sprites/([A-Z0-9_]{4})([A-Z])([0-9])(?:([A-Z])([0-9]))?\.png", n, re.I)
            if f:
                for fr, rot in ((f.group(2), f.group(3)), (f.group(4), f.group(5))):
                    if fr:
                        frames[(f.group(1).upper(), fr.upper())].add(rot)
                whence[f.group(1).upper()].add("sprites/")
            if n.lower().startswith("textures"):
                for f in re.finditer(r'(?im)^\s*Sprite\s+"?([A-Z0-9_]{4})([A-Z])([0-9])', zz.read(n).decode("latin1")):
                    frames[(f.group(1).upper(), f.group(2).upper())].add(f.group(3))
                    whence[f.group(1).upper()].add(n)
    return sorted({k[0] for k, rots in frames.items() if "0" in rots and len(rots) > 1} |
                  {k for k, w in whence.items() if len(w) > 1})


# The checks of the package (sprite_clashes, tools/squarecheck.py, streetcheck.py, doorfacecheck.py) read the package and the
# tools' code alone: a package whose entries (name, CRC, size) are all those of one they passed on, with tools/ and the
# image as they were then, passes again, and their lines are printed as they were (build/cache-checks.json; not with
# AJAR_NOCACHE). The key is taken before the checks run and again after them: they are kept only when it is the same
# (as tools/buildcache.py's parts).
import subprocess                                       # noqa: E402
_checks_at = os.path.join(root, "build", "cache-checks.json")
_t = time.time()


def _checks_key():
    with zipfile.ZipFile(out) as z:
        key = hashlib.sha1(repr(sorted((i.filename, i.CRC, i.file_size) for i in z.infolist())).encode())
    for name in sorted(os.listdir(os.path.join(root, "tools"))):
        if name.endswith(".py"):
            with open(os.path.join(root, "tools", name), "rb") as f:
                key.update(name.encode() + b"\0" + hashlib.sha1(f.read()).digest())
    key.update(os.environ.get("BUILD_IMAGE", "").encode())
    return key.hexdigest()


_key = _checks_key()
try:
    with open(_checks_at) as f:
        _passed = json.load(f)
except (OSError, ValueError):
    _passed = []
_was = None if buildcache.off() else next((e for e in _passed if e["key"] == _key), None)
if _was:
    print(f"kept: the checks of the package (sprite_clashes, squarecheck, streetcheck, doorfacecheck) passed on these entries, with "
          f"these tools, on {_was['when']}; what they printed then:")
    sys.stdout.write("".join("    | " + line + "\n" for line in _was["lines"]))
    timed("the checks (kept)", _t)
else:
    _lines = []
    _clash = sprite_clashes(out)
    timed("sprite_clashes", _t)
    if _clash:
        sys.exit(f"sprites: {', '.join(_clash)} drawn twice under one name (two things, one picture shown): "
                 "the package is written, the build fails")
    print("sprites: no name drawn twice")
    _lines.append("sprites: no name drawn twice")

    def _check(args):
        """A check in a process of its own: its lines printed as they come, and kept."""
        sys.stdout.flush()
        run = subprocess.Popen([sys.executable] + args, env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"),
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        for line in run.stdout:
            sys.stdout.write(line)
            _lines.append(line.rstrip("\n"))
        sys.stdout.flush()
        return run.wait()
    # The square with the bus is one place (PLAN.md, "The square with the bus is one place", and "The squares joined:
    # the benches and the checker in step"): every map's square against the reference at its time
    # (tools/squarecheck.py); a difference that is not the level's own (its OWN) nor listed in its OWED (empty since
    # 2026-12-13) fails the build. The quick package (AJAR_QUICK) has every map too: checked the same.
    _t = time.time()
    _code = _check([os.path.join(root, "tools", "squarecheck.py"), out, "--strict", "--quiet"])
    if _code:
        sys.exit(f"squarecheck: the square with the bus differs from the reference (above; exit {_code}): "
                 "the package is written, the build fails")
    timed("squarecheck", _t)
    # The High Street is one place too, in MAP29 by day and in MAP30 on the 14th (tools/streetcheck.py, the same comparison
    # on the street; PLAN.md, "The same places that differ between maps", 2026-12-28).
    _t = time.time()
    _code = _check([os.path.join(root, "tools", "streetcheck.py"), out, "--strict"])
    if _code:
        sys.exit(f"streetcheck: the High Street differs between MAP29 by day and MAP30 (above; exit {_code}): "
                 "the package is written, the build fails")
    timed("streetcheck", _t)
    # A door leaf's face is one picture as wide as the leaf (Vadim, MAP20's back stair, 2026-12-18: the 64 steel leaf
    # begun again and cut on a 96 door; tools/doorfacecheck.py): a face whose picture repeats, is cut or is laid from
    # elsewhere than its edge fails the build. About 5 seconds.
    _t = time.time()
    _code = _check([os.path.join(root, "tools", "doorfacecheck.py"), out, "all"])
    if _code:
        sys.exit(f"doorfacecheck: door faces whose picture is not as wide as the leaf (above; exit {_code}): "
                 "the package is written, the build fails")
    timed("doorfacecheck", _t)
    if not buildcache.off() and _checks_key() != _key:
        print("the checks of the package: sources changed during the build, not cached", file=sys.stderr, flush=True)
    elif not buildcache.off():
        _passed = [dict(key=_key, when=time.strftime("%Y-%m-%d %H:%M"), lines=_lines)] + \
            [e for e in _passed if e["key"] != _key][:7]
        with open(_checks_at + ".new", "w") as f:
            json.dump(_passed, f)
        os.replace(_checks_at + ".new", _checks_at)
time_table()
if todo:                                        # the proofs not kept: in this file again, the maps' memory gone
    with open(todo_at, "wb") as f:
        pickle.dump(todo, f)
    sys.stdout.flush()
    sys.stderr.flush()
    os.execve(sys.executable, [sys.executable] + sys.argv, dict(os.environ, AJAR_PROOFS_PASS="1"))
