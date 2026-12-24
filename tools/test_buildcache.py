"""tools/buildcache.py against sources that change under a running build (2026-12-24: a `git merge` during a build
left MAP22 made by the old generator in build/cache-gen-*.zip under the new generator's key, and the next build took
it with exit 0). No build is run: a small game's folder is made in /tmp, with a build_gen.py that imports two maps and
reads a picture, a list of a folder and so on, and buildcache.run() is called on it as tools/build.py does. While
the part is made a file changes under it. The build after it must give what a build without a cache gives.

    docker run --rm -u "$(id -u):$(id -g)" -e PYTHONDONTWRITEBYTECODE=1 -v "$PWD":/work ajar-build:2 \\
        pypy3 tools/test_buildcache.py [another buildcache.py]

(python3 in ajar-tools does as well.) Exit 1 when a case fails; half a minute, more on a loaded machine.
"""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

GEN = '''
import os, sys, zipfile
import ajarmap, map_a
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
if sys.argv[3] == "early":
    __import__("change").now()
import map_b
with open(os.path.join(ROOT, "assets", "p.txt")) as f:
    pic = f.read()
names = sorted(os.listdir(os.path.join(ROOT, "assets")))
there = os.path.exists(os.path.join(ROOT, "assets", "more.txt"))
size = os.stat(os.path.join(ROOT, "assets", "s.txt")).st_size
with zipfile.ZipFile(os.path.join(ROOT, "assets", "z.zip")) as z:
    entry = z.read("e.txt").decode()
try:
    import extra
    extra = extra.X
except ImportError:
    extra = None
text = repr((ajarmap.X, map_a.X, map_b.X, pic, names, there, size, entry, extra))
if sys.argv[3] == "late":
    __import__("change").now()
out = os.path.join(ROOT, "build", "out.txt")
with open(out, "w") as f:
    f.write(text)
RESULT = dict(files={"wads": {"A": text}}, data=None)
'''

# one build of the small game, in a process of its own (as every build is)
BUILD = '''
import importlib.util, os, sys
at, root = sys.argv[1:3]
sys.path.insert(0, os.path.join(root, "tools"))
spec = importlib.util.spec_from_file_location("buildcache", at)
bc = sys.modules["buildcache"] = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bc)
bc.ROOT = root
bc._SYSTEM = tuple(p for p in bc._SYSTEM if p != "/tmp/")      # the small game is in /tmp: seen all the same
made = bc.run("gen", lambda: __import__("build_gen").RESULT, "the small game", outputs=[root + "/build/out.txt"])
with open(root + "/build/out.txt") as f:
    assert f.read() == made["files"]["wads"]["A"], "the output is not the result"
print("RESULT " + made["files"]["wads"]["A"])
'''


def write(root, name, text):
    with open(os.path.join(root, name), "w") as f:
        f.write(text)


def zipped(root, text):
    import zipfile
    with zipfile.ZipFile(os.path.join(root, "assets", "z.zip"), "w") as z:
        z.writestr("e.txt", text)


def game(root):
    for d in ("tools", "assets", "build"):
        os.makedirs(os.path.join(root, d))
    write(root, "tools/build_gen.py", GEN)
    for m in ("ajarmap", "map_a", "map_b"):
        write(root, f"tools/{m}.py", f"X = '{m} old'\n")
    write(root, "assets/p.txt", "old")
    write(root, "assets/s.txt", "old")
    zipped(root, "old")


# what changes while the build runs: code run in the build's process at the "early" or "late" place, outside the trace
CHANGES = {
    "a map's generator": "w('tools/map_b.py', \"X = 'map_b new, longer'\\n\")",
    "a picture": "w('assets/p.txt', 'new')",
    "a file added to a listed folder": "w('assets/q.txt', '')",
    "a path asked after, now there": "w('assets/more.txt', '')",
    "a file's size": "w('assets/s.txt', 'longer')",
    "an entry of a zip": "z('new')",
    "a module that was not found": "w('tools/extra.py', \"X = 'new'\\n\")",
}
CHANGE = '''
def now():
    import buildcache
    held, buildcache._active[:] = buildcache._active[:], []     # another process's doing: not the part's own writes
    try:
        def w(name, text):
            with open(%r + "/" + name, "w") as f:
                f.write(text)
        def z(text):
            import zipfile
            with zipfile.ZipFile(%r + "/assets/z.zip", "w") as f:
                f.writestr("e.txt", text)
        %s
    finally:
        buildcache._active[:] = held
'''


def build(at, root, change="", **env):
    """`change`: when the source changes ("early", "late", never). On the command line, which is not in the key: the
    build after it must be able to take what this one keeps."""
    env = {k: v for k, v in {**os.environ, "BUILD_IMAGE": "test", "PYTHONDONTWRITEBYTECODE": "1", **env}.items()
           if v is not None and (not k.startswith("AJAR_") or k in env)}
    run = subprocess.run([sys.executable, "-c", BUILD, at, root, change], env=env, stdout=subprocess.PIPE,
                         stderr=subprocess.PIPE, text=True)
    if run.returncode:
        sys.exit(f"the small build failed:\n{run.stdout}{run.stderr}")
    result = [line[7:] for line in run.stdout.splitlines() if line.startswith("RESULT ")][0]
    took = "taken" if run.stdout.startswith("kept: ") else "made"
    kept = "kept for the next build: " in run.stdout
    return result, took, kept, run.stderr


def main(at):
    failed = 0

    def check(what, ok, more=""):
        nonlocal failed
        failed += not ok
        print(f"{'ok  ' if ok else 'FAIL'} {what}{'' if ok else ': ' + more}", flush=True)

    top = tempfile.mkdtemp(prefix="buildcache-test-")
    try:
        # nothing changes: made and kept, then taken, the same; a change between two builds is seen
        root = os.path.join(top, "still")
        game(root)
        first, second = build(at, root), build(at, root)
        check("nothing changed: made and kept, then taken, the same result",
              first[1:3] == ("made", True) and second[1] == "taken" and first[0] == second[0] and not first[3],
              f"{first} {second}")
        write(root, "tools/map_b.py", "X = 'map_b new'\n")
        third = build(at, root)
        check("changed between two builds: made again, kept", third[1:3] == ("made", True) and "map_b new" in third[0],
              str(third))
        for primed in (False, True):
            for n, (what, change) in enumerate(CHANGES.items()):
                for when in ("late",) if primed else ("late", "early"):
                    root = os.path.join(top, f"{n}{when}{primed}")
                    game(root)
                    write(root, "tools/change.py", CHANGE % (root, root, change))
                    if primed:                  # a kept result of before, whose lookup hashes files of this build
                        build(at, root)
                        write(root, "tools/map_a.py", "X = 'map_a new'\n")
                    ran = build(at, root, when)
                    after = build(at, root)
                    true = build(at, root, AJAR_NOCACHE="1")
                    said = "sources changed during the build, not cached" in ran[3]
                    # late: read before the change, so not kept, and said. early: read after it, so either is right
                    # (but the build after it must be)
                    ok = after[0] == true[0] and (when == "early" or (not ran[2] and said and ran[0] != true[0]))
                    check(f"{what}, changed {'after' if when == 'late' else 'before'} the part read it"
                          f"{', an older result kept' if primed else ''}", ok,
                          f"the next build {after[1]} {after[0]}, without a cache {true[0]}; the build it changed "
                          f"under: {'kept' if ran[2] else 'not kept'}, {'said so' if said else 'said nothing'}")
    finally:
        shutil.rmtree(top)
    print(f"{failed} failed" if failed else "all passed")
    return bool(failed)


if __name__ == "__main__":
    sys.exit(main(os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, "buildcache.py")))
