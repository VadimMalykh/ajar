"""The maps, the pictures, the title, the sounds and the music of build/ajar.pk3: what tools/build.py puts into the
package beside src/, made here (2026-12-21, task build-cache: moved out of tools/build.py, as they were, so that
tools/build.py can keep them, tools/buildcache.py, and make them again only when something they read changed).
Imported by tools/build.py in the build's process; RESULT is what it takes from here."""
import os
import sys
import time

from buildtime import timed

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# the imports of the maps are where most of them are made: each top-level import is timed
import builtins                                 # noqa: E402
_import, _depth, _t_imports = builtins.__import__, [0], time.time()


def _timed_import(name, globals=None, locals=None, fromlist=(), level=0):
    if _depth[0] or (globals or {}).get("__name__") != __name__ or name in sys.modules:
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
builtins.__import__ = _import
timed("imports (the maps made, and what they import)", _t_imports)

# the levels' puzzles (tools/build.py proves them, or takes their kept proofs): a level may have more than its PUZZLE,
# PUZZLES = {part: a puzzle}, a part of it proved by itself (MAP12's test bay, 2026-12-11: a stand and a Trio, which
# the solver does not model beside the level's lift), each kept as "<level> <part>"; and a level's puzzles of the
# classic package (map_parts.CLASSIC_PUZZLES: MAP14 with the fitters' store)
import map_parts                                # noqa: E402
puzzles = []
for level, mod in MAPS.items():
    puzzles += [(level, mod.PUZZLE)] if hasattr(mod, "PUZZLE") else []
    puzzles += [(f"{level} {part}", p) for part, p in getattr(mod, "PUZZLES", {}).items()]
    puzzles += [(f"{level} {part}", p) for part, p in map_parts.CLASSIC_PUZZLES.get(level, {}).items()]
# a level checked another way prints its own figures (MAP18: the stopwatch; MAP19: the measure)
measure = [line for mod in MAPS.values() if hasattr(mod, "MEASURE") for line in mod.MEASURE]
# a map may ask for lines of its mapinfo.txt block to be changed (MAPINFO: {old line: new line}; MAP33's look,
# AJAR_POWER, its sky)
edits = {name: mod.MAPINFO for name, mod in MAPS.items() if getattr(mod, "MAPINFO", None)}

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
# the sides of stairs whose picture has a cap: a picture for each step's depth, those the maps written above name
_t = time.time()
import stairside                                # noqa: E402
caps = {n: stairside.cap_names(w) for n, w in wads.items()}
made_caps = stairside.cap_pictures(set().union(*caps.values()), lambda tex: gfx.unpng(drawn[f"textures/{tex}.png"]))
for name, im in made_caps.items():
    assert f"textures/{name}.png" not in drawn, name
    drawn[f"textures/{name}.png"] = im.png()
print(f"stairs' caps (tools/stairside.py): {len(made_caps)} pictures made; by map: "
      + ", ".join(f"{n} {len(c)}" for n, c in caps.items() if c))
timed("stairs' caps", _t)
_t = time.time()
switch_walls(wads, drawn)
timed("switch_walls", _t)
_t = time.time()
sounds = sfx.make_all()                         # the door sounds, their sndinfo.txt and ajsounds.txt
timed("sounds", _t)
# the music on trial, one list (ajmusic.txt) for the lab: the pieces written by tools/music.py, then any recorded file
# put into trial/music/ (local to a worktree, never committed)
_t = time.time()
tunes, own = music.make_all(), music_trial.make_all(root)
tunes["ajmusic.txt"] += own.pop("ajmusic.txt")
timed("music", _t)

RESULT = dict(files=dict(wads=wads, drawn=drawn, title=title, more=more, sounds=sounds, tunes=tunes, own=own),
              data=dict(puzzles=puzzles, measure=measure, edits=edits))
