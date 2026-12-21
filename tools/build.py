"""Builds build/ajar.pk3 from src/ plus generated textures and maps."""
import hashlib
import json
import os
import sys
import zipfile

sys.path.insert(0, os.path.dirname(__file__))
import time                                     # noqa: E402
# Each step's seconds (AJAR build-cache, 2026-12-21): a line "time: <step>: <s> s" when it ends, and a table at the end
_T0, TIMES = time.time(), []


def timed(what, since):
    TIMES.append((what, time.time() - since))
    print(f"time: {what}: {TIMES[-1][1]:.1f} s", flush=True)


def time_table():
    print(f"build times (s), {time.time() - _T0:.0f} in all:")
    for what, s in sorted(TIMES, key=lambda w: -w[1]):
        if s >= 1 or what in ("maps", "pictures", "sounds", "music", "title", "zip", "squarecheck", "doorfacecheck"):
            print(f"  {s:8.1f}  {what}")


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
# door of the puzzle, "_moves", nm). Each level keeps its last proofkeys.KEEP proofs, so that going back to an earlier state of a
# level, or of the solver, finds its proof again (2026-12-21: a door colour added to ajarmap.NAMES changed every key,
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
# it is proved under CPython as well (2026-12-12).
CPYTHON_PROOFS = {"MAP15", "MAP21"}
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

# the imports of the maps are where most of them are made: each top-level import is timed
import builtins                                 # noqa: E402
_import, _depth, _t_imports = builtins.__import__, [0], time.time()


def _timed_import(name, globals=None, locals=None, fromlist=(), level=0):
    if _depth[0] or (globals or {}).get("__name__") != "__main__" or name in sys.modules:
        return _import(name, globals, locals, fromlist, level)
    _depth[0] += 1
    t = time.time()
    try:
        return _import(name, globals, locals, fromlist, level)
    finally:
        _depth[0] -= 1
        timed(f"import {name}", t)


builtins.__import__ = _timed_import
import gfx
import map_hinges1
import map_hinges2
import map_hinges3
import map_hinges4
import map_hinges5
import map_hinges6
import map_hinges7
import map_hinges8
import map_hinges9
import map_hinges10
import map_institute1
import map_institute2
import map_institute3
import map_institute4
import map_institute5
import map_institute6
import map_dispatch
import map_clockdept
import map_paper
import map_highwater
import map_test
import map_lab
import map_eng
import map_lift
import map_belt
import map_clock
import map_oneside
import map_pass
import map_water
import map_optics
import map_mirror
import map_time
import map_timedoor
import map_plate
import map_press
import map_twokey
import map_shut
import map_third
import map_secret1
import map_secret2
import map_shift
import map_soundlab
import map_lefthand
import gfx_title                                # the title, the menus and the help page (AJAR_TITLE; unset: look 1; 0: none, Doom II's)
import music
import music_trial
import sfx

MAPS = {"MAP01": map_hinges1, "MAP02": map_hinges2, "MAP03": map_hinges3, "MAP04": map_hinges4, "MAP05": map_hinges5, "MAP06": map_hinges6, "MAP07": map_hinges7, "MAP08": map_hinges8, "MAP09": map_hinges9, "MAP10": map_hinges10, "MAP11": map_institute1, "MAP12": map_institute2, "MAP13": map_institute3, "MAP14": map_institute4, "MAP15": map_institute5, "MAP16": map_institute6, "MAP17": map_dispatch, "MAP18": map_clockdept, "MAP19": map_paper, "MAP20": map_highwater, "TEST": map_test, "LAB": map_lab, "ENG": map_eng, "LIFT": map_lift, "BELT": map_belt, "CLOCK": map_clock, "ONESIDE": map_oneside, "PASS": map_pass, "WATER": map_water, "OPT": map_optics, "MIR": map_mirror, "TIME": map_time, "TDOOR": map_timedoor, "PLATE": map_plate, "PRESS": map_press, "TWOKEY": map_twokey, "SHUT": map_shut, "THIRD": map_third, "SHIFT": map_shift, "SOUND": map_soundlab, "LEFT": map_lefthand, "MAP31": map_secret1, "MAP32": map_secret2}

import map_station                              # MAP33 "Third Person" (third.zs)
MAPS["MAP33"] = map_station

import map_last                                 # the last fight lab (third.zs, last.zs)
MAPS["LAST"] = map_last

import map_yard                                 # the yard lab: a common place (third.zs, common.zs)
MAPS["YARD"] = map_yard

import map_then                                 # the then and now lab: a place built twice (then.zs)
MAPS["THEN"] = map_then

import map_longrun                              # MAP21 "In the Long Run" (then.zs, map21.zs); last: its signs and door faces
MAPS["MAP21"] = map_longrun                     # are numbered after MAP11's to 16's (map_institute1.SIGNS, FACES)

import map_dayreturn                            # MAP22 "Day Return" (then.zs, map22.zs): after MAP21, so that no earlier
MAPS["MAP22"] = map_dayreturn                   # map's numbering moves

import map_kennel                               # the kennel lab: bones as a tool (then.zs, kennel.zs); last, so that no
MAPS["KENNEL"] = map_kennel                     # other map's numbering moves
import map_sleepingdogs                         # MAP23 "Sleeping Dogs" (then.zs, kennel.zs, map23.zs): after the kennel
MAPS["MAP23"] = map_sleepingdogs                # lab, so that no other map's numbering moves
import map_before                               # the three times lab (then.zs): last, so that no other map's numbering
MAPS["BEFORE"] = map_before                     # moves
import map_lefthanging                          # MAP24 "Left Hanging" (then.zs, water.zs, map24.zs): after BEFORE, so
MAPS["MAP24"] = map_lefthanging                 # that no other map's numbering moves
import map_leak                                 # the leak lab (then.zs, leak.zs): last, so that no other map's numbering
MAPS["LEAK"] = map_leak                         # moves
import map_opendoor                              # MAP25 (the leak, Entryway: tools/classic.py joins them)
MAPS["MAP25"] = map_opendoor
import map_pdox                                  # the paradox lab (pdox.zs): last, so that no other map's numbering
MAPS["PDOX"] = map_pdox                         # moves
import map_borrowed                              # MAP34 "Borrowed Time" (pdox.zs, map34.zs): last, so that no other map's
MAPS["MAP34"] = map_borrowed                    # numbering moves
import map_found                                 # the found door lab (found.zs): last, so that no other map's numbering
MAPS["FOUND"] = map_found                       # moves
import map_after                                 # the after lab (then.zs, leak.zs, after.zs): last, so that no other map's
MAPS["AFTER"] = map_after                       # numbering moves
import map_jigsaw                                # the jigsaw wall lab (jigsaw.zs, jigsawtest.zs): last, so that no other
MAPS["JIGSAW"] = map_jigsaw                     # map's numbering moves
import map_blank                                 # the blank door lab (blank.zs, blanktest.zs): last, so that no other
MAPS["BLANK"] = map_blank                       # map's numbering moves
import map_night                                 # the night lab (then.zs, night.zs, nighttest.zs): last, so that no other
MAPS["NIGHT"] = map_night                       # map's numbering moves
import map_quarter                               # the quarter lab (then.zs's SIDE, quarter.zs, quartertest.zs): last, so
MAPS["QUARTER"] = map_quarter                   # that no other map's numbering moves
import map_return                                # MAP28 "Return to Depot" (then.zs, quarter.zs, night.zs, map28.zs): last,
MAPS["MAP28"] = map_return                      # so that no other map's numbering moves
import map_spec                                  # the specimen lab (pdox.zs, spec.zs, spectest.zs): last, so that no
MAPS["SPEC"] = map_spec                         # other map's numbering moves
import map_slow                                  # the slow hall lab (slow.zs, slowtest.zs): last, so that no other map's
MAPS["SLOW"] = map_slow                         # numbering moves
import map_crew                                  # the manned room lab (crew.zs, crewtest.zs): last, so that no other map's
MAPS["CREW"] = map_crew                         # numbering moves
import map_hatch                                 # the hatch door lab (hatch.zs, hatchtest.zs): last, so that no other
MAPS["HATCH"] = map_hatch                       # map's numbering moves
import map_rig                                   # the rig lab (crew.zs, rig.zs, rigtest.zs; the model puzzle34): last,
MAPS["RIG"] = map_rig                           # so that no other map's numbering moves
import map_end                                   # the end room lab (slow.zs, spec.zs, end.zs, endtest.zs): last, so that no
MAPS["END"] = map_end                           # other map's numbering moves
import map_secondfix                             # MAP29 "Second Fix" (stage 0: the ground): last, so that no other map's
MAPS["MAP29"] = map_secondfix                   # numbering moves
import map_fitter                                # the fitter's lab (blank.zs, fitter.zs, fittertest.zs): last, so that no
MAPS["FITTER"] = map_fitter                     # other map's numbering moves
import map_uturn                                 # the return wall lab (uturn.zs, uturntest.zs): last, so that no other map's
MAPS["UTURN"] = map_uturn                       # numbering moves
import map_trio                                  # the Trio lab (trio.zs, triotest.zs): last, so that no other map's
MAPS["TRIO"] = map_trio                         # numbering moves
import map_booth                                 # the control booth trial (booth.zs, boothtest.zs): last, so that no
MAPS["BOOTH"] = map_booth                       # other map's numbering moves
import map_loop                                  # the loop lab (loop.zs, looptest.zs; MAP30's end): last, so that no other
MAPS["LOOP"] = map_loop                         # map's numbering moves
import map_round                                 # the four-times lab (then.zs AfterOpen, leak.zs AFTER, roundtest.zs): last,
MAPS["ROUND"] = map_round                       # so that no other map's numbering moves
import map_flood; MAPS["FLOOD"] = map_flood    # the flood's lab (flood.zs, floodtest.zs): last, so that no other map's numbering moves
import map_flip                                  # the 64 Flip's lab (flip.zs, fliptest.zs): last, so that no other map's
MAPS["FLIP"] = map_flip                         # numbering moves
import map_asyouwere                             # MAP30 "As You Were" (then.zs, leak.zs AFTER, map30test.zs): last,
MAPS["MAP30"] = map_asyouwere                   # so that no other map's numbering moves
import map_side                                  # the side lab (onside.py the turned copy, onside.zs, onsidetest.zs): last, so
MAPS["SIDE"] = map_side                         # that no other map's numbering moves
import map_side2                                 # the side lab, step 2: MAP02's guest room turned and rolled: last, so
MAPS["SIDE2"] = map_side2                       # that no other map's numbering moves
builtins.__import__ = _import
timed("imports (the maps made, and what they import)", _t_imports)


from prove import proof                         # noqa: E402,F401 (the proof itself: tools/prove.py)

# A level may have more puzzles than its PUZZLE: PUZZLES = {part: a puzzle}, a part of it proved by itself (MAP12's
# test bay, 2026-12-11: a stand and a Trio, which the solver does not model beside the level's lift). Each is proved
# and kept as "<level> <part>"; a failure stops the build. One that is not kept is proved at the end of the build
# (above, AJAR_PROOFS_PASS); proved there and still not kept in the next build, a key differs between two runs.
kept = proofkeys.load()
solver = proofkeys.solver()
proofs, todo, migrated = [], [], False
for level, mod in MAPS.items():
    if os.environ.get("AJAR_QUICK"):            # AJAR_QUICK=1 ./build.sh: no solver
        continue
    puzzles = [(level, mod.PUZZLE)] if hasattr(mod, "PUZZLE") else []
    puzzles += [(f"{level} {part}", p) for part, p in getattr(mod, "PUZZLES", {}).items()]
    # and a level's puzzles of the classic package (map_parts.CLASSIC_PUZZLES: MAP14 with the fitters' store)
    import map_parts
    puzzles += [(f"{level} {part}", p) for part, p in map_parts.CLASSIC_PUZZLES.get(level, {}).items()]
    for name, puzzle in puzzles:
        lines, key = proofkeys.find(kept, name, solver, puzzle)
        if lines is None:
            todo.append((name, key, proofkeys.given(puzzle)))
            continue
        if not any(e["key"] == key for e in proofkeys.entries(kept, name)):
            proofkeys.keep(kept, name, key, lines)      # kept under the old key: under the new one from now on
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
for name, mod in MAPS.items():                  # a level checked another way prints its own figures (MAP18: the stopwatch; MAP19: the measure)
    if hasattr(mod, "MEASURE"):
        print("\n".join(mod.MEASURE))
# MAP26's and MAP27's models: run (or their kept lines read) at the top, before the maps are made (kept_model)
print("\n".join(lines26))
print("\n".join(lines27))

# AJAR_OUT=build/mine.pk3 ./build.sh: another file, so that two sessions building at once do not write over each other
out = os.path.join(root, os.environ.get("AJAR_OUT") or os.path.join("build", "ajar.pk3"))
# AJAR_TITLE=n: Ajar's own title, menus and help page, look n (tools/gfx_title.py). Its files go in as they
# are; a name ending in "+" is text to add to the end of that file (mapinfo.txt, language.txt, textures.txt).
# With AJAR_TITLE=0 there is none of either, and every file goes in as it is.
_t = time.time()
title = gfx_title.make()
timed("title", _t)
_t = time.time()
more = {name[:-1]: title.pop(name) for name in list(title) if name.endswith("+")}
# the art may add text to a file the same way (MAP27's store, tools/gfx_eve27.py: its own zscript and editor numbers,
# only when its idea asks for them)
drawn = gfx.make_all()
timed("pictures", _t)
for name in [n for n in drawn if n.endswith("+")]:
    data = drawn.pop(name)
    more[name[:-1]] = more.get(name[:-1], b"") + (data if isinstance(data, bytes) else data.encode())


def switch_walls(wads, drawn):
    """A switch's picture (both states of every switch ANIMDEFS names) on a one-sided line whose wall, ceiling less
    floor as built, is higher than the picture: the picture begins again over the switch (Vadim, 2026-12-09, of
    MAP34's lever E: "on the top there's another switch (near the ceiling)"). Stops the build, naming each."""
    import re
    import struct
    pics = {n[9:-4].upper(): d for n, d in drawn.items() if n.startswith("textures/") and n.endswith(".png")}
    anim = drawn["animdefs.txt"]
    names = {n.upper() for pair in re.findall(r"switch\s+(\S+)\s+on\s+pic\s+(\S+)", anim.decode(), re.I) for n in pair}
    names |= {n.upper() for n in gfx.PICTURE_SWITCHES}     # and those the game's code sets (gfx_rig: START)
    high = {n: struct.unpack(">I", pics[n][20:24])[0] for n in names if n in pics}
    bad = []
    for name, wad in wads.items():
        count, at = struct.unpack("<ii", wad[4:12])
        lumps = {struct.unpack("<ii8s", wad[at + 16 * i:at + 16 * i + 16])[2].rstrip(b"\0"):
                 struct.unpack("<ii8s", wad[at + 16 * i:at + 16 * i + 16])[:2] for i in range(count)}
        pos, size = lumps[b"TEXTMAP"]
        rec = {"vertex": [], "linedef": [], "sidedef": [], "sector": []}
        for kind, body in re.findall(r"(\w+)\{([^}]*)\}", wad[pos:pos + size].decode()):
            if kind in rec:
                rec[kind].append(dict(f.split("=", 1) for f in body.split(";") if f))
        verts, lines, sides, sectors = rec.values()
        for ld in lines:
            sd = sides[int(ld["sidefront"])]
            tex = sd.get("texturemiddle", "").strip('"').upper()
            if "sideback" in ld or tex not in high:
                continue
            sec = sectors[int(sd["sector"])]
            wall = float(sec["heightceiling"]) - float(sec["heightfloor"])
            pic = high[tex] / float(sd.get("scaley_mid", 1))
            if wall > pic:
                a, b = (verts[int(ld[k])] for k in ("v1", "v2"))
                bad.append(f"{name}: the switch {tex}, {pic:g} high, on a wall {wall:g} high: the line "
                           f"({float(a['x']):g}, {float(a['y']):g})-({float(b['x']):g}, {float(b['y']):g})")
    if bad:
        sys.exit("a switch's picture lower than its wall (it begins again over the switch):\n  " + "\n  ".join(bad))
    print(f"switches: {len(names)} pictures, none lower than its wall in {len(wads)} maps")


wads = {}
_t = time.time()
for name, mod in MAPS.items():
    _t1 = time.time()
    wads[name] = mod.m.wad(name)
    timed(f"wad {name}", _t1)
timed("wads", _t)
_t = time.time()
switch_walls(wads, drawn)
timed("switch_walls", _t)
_t, _t_sfx, _t_music = time.time(), 0, 0
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    src = os.path.join(root, "src")
    # a map may ask for lines of its mapinfo.txt block to be changed (MAPINFO: {old line: new line}; MAP33's
    # look, AJAR_POWER, its sky); with none asked for, the file goes in as it is
    edits = {name: mod.MAPINFO for name, mod in MAPS.items() if getattr(mod, "MAPINFO", None)}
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
    _t1 = time.time()
    _sounds = sfx.make_all()
    _t_sfx = time.time() - _t1
    for name, data in _sounds.items():          # the door sounds, their sndinfo.txt and ajsounds.txt
        z.writestr(name, data)
    # the music on trial, one list (ajmusic.txt) for the lab: the pieces written by tools/music.py, then any
    # recorded file put into trial/music/ (local to a worktree, never committed)
    _t1 = time.time()
    tunes, own = music.make_all(), music_trial.make_all(root)
    _t_music = time.time() - _t1
    tunes["ajmusic.txt"] += own.pop("ajmusic.txt")
    for name, data in {**tunes, **own}.items():
        z.writestr(name, data, zipfile.ZIP_STORED if name.startswith("music/AJT") else zipfile.ZIP_DEFLATED)
    for name, wad in wads.items():
        z.writestr(f"maps/{name}.wad", wad)
TIMES += [("sounds", _t_sfx), ("music", _t_music)]
print(f"time: sounds: {_t_sfx:.1f} s\ntime: music: {_t_music:.1f} s", flush=True)
timed("zip (less the sounds and the music)", _t + _t_sfx + _t_music)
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


_t = time.time()
_clash = sprite_clashes(out)
timed("sprite_clashes", _t)
if _clash:
    sys.exit(f"sprites: {', '.join(_clash)} drawn twice under one name (two things, one picture shown): "
             "the package is written, the build fails")
print("sprites: no name drawn twice")
# The square with the bus is one place (PLAN.md, "The square with the bus is one place", and "The squares joined: the
# benches and the checker in step"): every map's square against the reference at its time (tools/squarecheck.py);
# a difference that is not the level's own (its OWN) nor listed in its OWED (empty since 2026-12-13) fails the build.
# The quick package (AJAR_QUICK) has every map too: checked the same.
import subprocess                                       # noqa: E402
sys.stdout.flush()
_t = time.time()
_sq = subprocess.run([sys.executable, os.path.join(root, "tools", "squarecheck.py"), out, "--strict", "--quiet"],
                     env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
if _sq.returncode:
    sys.exit(f"squarecheck: the square with the bus differs from the reference (above; exit {_sq.returncode}): "
             "the package is written, the build fails")
# A door leaf's face is one picture as wide as the leaf (Vadim, MAP20's back stair, 2026-12-18: the 64 steel leaf
# begun again and cut on a 96 door; tools/doorfacecheck.py): a face whose picture repeats, is cut or is laid from
# elsewhere than its edge fails the build. About 5 seconds.
timed("squarecheck", _t)
sys.stdout.flush()
_t = time.time()
_df = subprocess.run([sys.executable, os.path.join(root, "tools", "doorfacecheck.py"), out, "all"],
                     env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
if _df.returncode:
    sys.exit(f"doorfacecheck: door faces whose picture is not as wide as the leaf (above; exit {_df.returncode}): "
             "the package is written, the build fails")
timed("doorfacecheck", _t)
time_table()
if todo:                                        # the proofs not kept: in this file again, the maps' memory gone
    with open(todo_at, "wb") as f:
        pickle.dump(todo, f)
    sys.stdout.flush()
    sys.stderr.flush()
    os.execve(sys.executable, [sys.executable] + sys.argv, dict(os.environ, AJAR_PROOFS_PASS="1"))
