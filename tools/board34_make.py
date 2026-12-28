"""MAP34 alone, by AJAR_LOOK34 (tools/look34.py), put into a package that is there already: no build of the whole game.
  python3 tools/board34_make.py <base.pk3> <out.pk3> [<git's src/zscript.zs of the base> <its src/mapinfo.txt>]
In the image (PyPy: about ten seconds and the pictures' time), the package a build of the code this branch began from:
  docker run --rm -u "$(id -u):$(id -g)" -e PYTHONDONTWRITEBYTECODE=1 -e AJAR_LOOK34=1 --memory 3g --memory-swap 3g \\
    -v "$PWD":/work:ro -v "$S":/s -w /work ajar-build:2 pypy3 tools/board34_make.py /s/pk/base.pk3 /s/pk/look1.pk3
AJAR_LOOK34 unset: the level as the game builds it (look 2); 0: the plain level, the board's column "as it is".
What it puts in: maps/MAP34.wad, the look's pictures and models, its stairs' caps, its switches, and every file of
src/zscript/ as it is here; the lines src/zscript.zs and src/mapinfo.txt have more than the base's (the build appends to
both, so neither may be put in as it is). (A line the build itself rewrites comes in twice so, without the
last two arguments: one map's sky1 and one PrecacheTextures, on 2026-12-27. For pictures of MAP34 it is nothing; a package
to play or to check another map with is a real build.) MAP34 and the labs SPEC, RIG, END are compared with the base's and it is said
which are the same byte for byte. The build's own check of switch walls is run for MAP34 (build_gen.switch_walls's rule)."""
import os
import re
import struct
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src, dst = sys.argv[1:3]

import gfx                                      # noqa: E402
import map_borrowed                             # noqa: E402
import map_end                                  # noqa: E402
import map_rig                                  # noqa: E402
import map_spec                                 # noqa: E402
import stairside                                # noqa: E402

base = zipfile.ZipFile(src)
wads = {}
for name, mod in (("SPEC", map_spec), ("RIG", map_rig), ("END", map_end), ("MAP34", map_borrowed)):
    wads[name] = mod.m.wad(name)
    print(f"{name}: {'the same, byte for byte' if wads[name] == base.read(f'maps/{name}.wad') else 'CHANGED'}")


class Out(dict):
    """The pictures: the base's read as they are asked for, the look's own written over them."""
    def __missing__(self, k):
        try:
            return base.read(k)
        except KeyError:
            raise KeyError(k)

    def get(self, k, d=None):
        try:
            return self[k]
        except KeyError:
            return d

    def __contains__(self, k):
        return dict.__contains__(self, k) or k in base.namelist()


out = Out()
look = getattr(map_borrowed, "LOOK34", None)
if look:
    look.jobs = 6
    look.make(out)
for n in stairside.cap_names(wads["MAP34"]):
    if f"textures/{n}.png" not in out:
        for k, im in stairside.cap_pictures({n}, lambda tex: gfx.unpng(out[f"textures/{tex}.png"])).items():
            dict.__setitem__(out, f"textures/{k}.png", im.png())
new = {}
for k, v in dict.items(out):
    v = v if isinstance(v, bytes) else v.encode()
    if k.endswith("+"):
        new[k[:-1]] = base.read(k[:-1]) + v
    else:
        new[k] = v
new["maps/MAP34.wad"] = wads["MAP34"]
for d, _, files in os.walk(os.path.join(ROOT, "src", "zscript")):
    for f in files:
        with open(os.path.join(d, f), "rb") as fh:
            new[f"zscript/{f}"] = fh.read()


def merged(name):
    """The base's file with the lines this src/<name> has and it has not, each after the line it follows here."""
    have = base.read(name).decode().split("\n")
    here = open(os.path.join(ROOT, "src", name)).read().split("\n")
    known, at = set(have), 0
    for i, line in enumerate(here):
        if line in known:
            try:
                at = have.index(line, at) + 1
            except ValueError:
                pass
        elif line.strip():
            have.insert(at, line)
            at += 1
    return "\n".join(have).encode()


for name in ("zscript.zs", "mapinfo.txt"):
    new[name] = merged(name)

# the switches' pictures as high as their walls (tools/build_gen.py, switch_walls)
anim = new.get("animdefs.txt", base.read("animdefs.txt")).decode()
names = {n.upper() for pair in re.findall(r"switch\s+(\S+)\s+on\s+pic\s+(\S+)", anim, re.I) for n in pair}
names |= {n.upper() for n in gfx.PICTURE_SWITCHES}
t = wads["MAP34"].decode("latin1")
rec = {"vertex": [], "linedef": [], "sidedef": [], "sector": []}
for kind, body in re.findall(r"(\w+)\{([^}]*)\}", t):
    if kind in rec:
        rec[kind].append(dict(f.split("=", 1) for f in body.split(";") if f))
for ld in rec["linedef"]:
    sd = rec["sidedef"][int(ld["sidefront"])]
    tex = sd.get("texturemiddle", "").strip('"').upper()
    if "sideback" in ld or tex not in names:
        continue
    sec = rec["sector"][int(sd["sector"])]
    wall = float(sec["heightceiling"]) - float(sec["heightfloor"])
    pic = new.get(f"textures/{tex}.png") or base.read(f"textures/{tex}.png")
    high = struct.unpack(">I", pic[20:24])[0]
    if wall > high:
        sys.exit(f"MAP34: the switch {tex}, {high} high, on a wall {wall:g} high")

with zipfile.ZipFile(dst + ".new", "w") as z:
    for i in base.infolist():
        if i.filename not in new:
            z.writestr(i, base.read(i.filename), compress_type=zipfile.ZIP_STORED)
    for k, v in sorted(new.items()):
        z.writestr(zipfile.ZipInfo(k), v, compress_type=zipfile.ZIP_DEFLATED)
os.replace(dst + ".new", dst)
print(f"{dst}: {len(new)} entries put in" + (f", look {look.groups}" if look else ", no look (the plain level)"))
