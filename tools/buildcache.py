"""What the build keeps from one build to the next (task build-cache, 2026-12-21; PLAN.md, "The build keeps what did
not change").

A part of the build that is kept (a `unit`: tools/build.py's maps, pictures, sounds and music; tools/classic.py's
package) is run the first time with everything it reads written down: each file it opens (the tools it imports among
them), each folder it lists, each path it asks after (os.stat: there or not, a folder or not, a file's size), each
variable of the environment it reads, the modules it tries to import and does not find. Its result is kept in
build/cache-<unit>-<n>.zip with that list and what each of those was (a file by the SHA-1 of its bytes). The next
build takes the kept result when every one of them is still the same, the image (BUILD_IMAGE, set by build.sh) and
the AJAR_* settings too; else it runs the part again and keeps that in the slot least recently used (SLOTS of them,
so that going back to an earlier state finds it again).

The key is taken before the part reads, and again when it is made (2026-12-24). Which files a part reads is known
only as it reads them, so each of the things above is written down as it was just before the part first read it
(Trace.note), and all are looked at again after make(). The part is kept only when the two are the same; else a line
on stderr says "sources changed during the build, not cached". Until then they were looked at after make() alone: a
`git merge` under a running build left the old generators' maps kept under the new generators' key
(tools/test_buildcache.py makes that happen).
A module the process had loaded before the part imports it (tools/build.py's own imports: buildtime.py) is not read
again: its code is the file's as it was then. So each module's source is hashed as it is loaded (_loaded), and that
is the "before" of a part that imports it, and of the modules it imports itself in turn (Trace.uses).

What makes it right is that a part reads nothing but what is written down, and is made the same each time from it
(the same bytes: tools/pkgdiff.py, a build with the cache against one without). So a part is not kept when:
  - it starts another process (subprocess, os.system, exec, spawn): what that reads is not seen here;
  - it writes a file of the game's folder (other than under /tmp): that file would be missing after a kept build;
  - it lists the whole environment.
Each says why in the log ("not kept: ..."). Reads that do not pass Python's open are made seen by the code that does
them (tools/sfx.py, decode: libsndfile opens the recordings itself). A file read through zipfile is written down by
the entries read (their CRC and size), not as a whole: tools/classic.py reads three maps of the plain package just
built (map_parts.same_as_plain), which is written again by every build. A part may name files it writes (`outputs`:
tools/classic.py's package): they are kept with it and written again when it is taken.
Files of the interpreter (the image) and /tmp, /proc, /dev are not written down: the image is in the key as a whole.

AJAR_NOCACHE=1 ./build.sh: nothing taken from the cache, and nothing kept.
"""
import ast
import builtins
import hashlib
import importlib
import importlib.machinery
import io
import json
import os
import pickle
import sys
import time
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLOTS = 2
# the settings that name where the packages are written (not what is in them), the switch itself and the proof pass:
# not in the key, unless a part reads them (tools/classic.py reads AJAR_OUT: where the plain package is); the classic
# package's own name, a part's output, not even then
NOT_KEY = {"AJAR_OUT", "AJAR_CLASSIC_OUT", "AJAR_NOCACHE", "AJAR_PROOFS_PASS"}
NOT_READ = {"AJAR_CLASSIC_OUT", "AJAR_NOCACHE", "AJAR_PROOFS_PASS"}
_SYSTEM = tuple(sorted({p.rstrip("/") + "/" for p in (sys.prefix, sys.base_prefix, sys.exec_prefix, "/usr/lib/",
                                                         "/usr/local/lib/", "/lib/", "/tmp/", "/proc/", "/dev/",
                                                         "/sys/", "/etc/")}))
_active = []                                    # the traces now recording
_noting = []                                    # what Trace.note is looking at just now


def off():
    """Why the cache is not used in this run, or None."""
    if os.environ.get("AJAR_NOCACHE"):
        return "AJAR_NOCACHE is set"
    if not os.environ.get("BUILD_IMAGE"):
        return "no BUILD_IMAGE (not run in the image by build.sh)"
    return None


def _path(p):
    if isinstance(p, os.PathLike):
        p = os.fspath(p)
    if isinstance(p, bytes):
        p = os.fsdecode(p)
    if not isinstance(p, str):
        return None                             # a file descriptor
    p = os.path.abspath(p)
    if p.startswith(_SYSTEM) or "/__pycache__/" in p:
        return None
    return p


class Trace:
    def __init__(self, outputs=()):
        self.read, self.listed, self.stat, self.env = set(), set(), set(), set()
        self.imported, self.zipped, self.ziplists, self.there, self.not_kept = set(), set(), set(), set(), []
        self.outputs = {_path(p) for p in outputs}
        self.before, self.seconds = {}, 0.0     # {(kind, what): how it was just before it was first read}
        self.used = set()                       # the files of modules loaded before the part imported them

    def note(self, kind, what, how):
        """Called before the part gets at `what`: how() is what it is now, asked the first time only."""
        if (kind, what) in self.before:
            return
        t = time.time()
        _noting.append(what)                    # how() opens files itself: not the part's reads
        try:
            self.before[kind, what] = how()
        finally:
            _noting.pop()
        self.seconds += time.time() - t

    def uses(self, name):
        """The part imports `name`. Where the process has it loaded already, nothing is read: its file goes into the
        key all the same, and its "before" is the source the loaded code was made from."""
        for m, module in list(sys.modules.items()):
            p = _path(getattr(module, "__file__", None)) if (m + ".").startswith(name + ".") else None
            if p is None or p in self.used or not p.endswith(".py"):
                continue
            self.used.add(p)
            self.note("loaded", p, lambda: _loaded.get(p) or _sha1(p))
            self.read.add(p)
            _noting.append(p)
            try:
                with open(p, "rb") as f:
                    nodes = list(ast.walk(ast.parse(f.read())))
            except (OSError, SyntaxError, ValueError):
                nodes = []                      # no longer as it was loaded: seen by changed()
            finally:
                _noting.pop()
            for n in nodes:
                for name_ in ([a.name for a in n.names] if isinstance(n, ast.Import) else
                              [n.module] if isinstance(n, ast.ImportFrom) and n.module and not n.level else []):
                    self.uses(name_.split(".")[0])

    def changed(self):
        """What is no longer as it was before the part read it. The part's own outputs are its own to change."""
        out = []
        for (kind, what), was in self.before.items():
            if kind == "module":                # looked for on sys.path as it was at the import
                name, path = what
                now = _found(name, list(path))
            elif kind == "zip":
                now = _zipentry(*what)
            else:
                now = {"file": _file, "loaded": _file, "list": _listing, "stat": _statof, "there": _there,
                       "ziplist": _ziplist}[kind](what)
            if now != was and what not in self.outputs:
                what = what[0] if kind == "module" else " ".join(what) if kind == "zip" else what
                out.append(os.path.relpath(what, ROOT) if what.startswith(ROOT) else what)
        return sorted(set(out))

    def why_not(self, why):
        if why not in self.not_kept:
            self.not_kept.append(why)


def _audit(event, args):
    if not _active or _noting:
        return
    t = _active[-1]
    if event == "open":
        path, mode, flags = (list(args) + [None, None, None])[:3]
        p = _path(path)
        if p is None or (_opening and _opening[-1] == p):
            return
        writes = (isinstance(mode, str) and any(c in mode for c in "wax+")) or \
                 (mode is None and isinstance(flags, int) and flags & (os.O_WRONLY | os.O_RDWR))
        if writes and p in t.outputs:
            pass
        elif writes:
            t.why_not(f"it writes {os.path.relpath(p, ROOT) if p.startswith(ROOT) else p}")
        else:
            t.note("file", p, lambda: _sha1(p))
            t.read.add(p)
    elif event in ("subprocess.Popen", "os.system", "os.exec", "os.posix_spawn", "os.spawn", "os.fork",
                   "os.forkpty", "pty.spawn"):
        t.why_not(f"it starts another process ({event}: {str(args[:2])[:200]})")


sys.addaudithook(_audit)

# what PyPy gives no audit event for (os.listdir, os.scandir) and what has none anywhere (os.stat, the environment,
# an import that is not found): written down here while a trace is on
_listdir, _scandir, _stat, _import, _import_module = os.listdir, os.scandir, os.stat, builtins.__import__, \
    importlib.import_module


def _listdir_t(path="."):
    if _active and not _noting and _path(path):
        _active[-1].note("list", _path(path), lambda: _listing(_path(path)))
        _active[-1].listed.add(_path(path))
    return _listdir(path)


def _scandir_t(path="."):
    if _active and not _noting and _path(path):
        _active[-1].note("list", _path(path), lambda: _listing(_path(path)))
        _active[-1].listed.add(_path(path))
    return _scandir(path)


def _stat_t(path, *a, **k):
    if _active and not _noting and not _asking[0] and not a and not k and _path(path):
        _active[-1].note("stat", _path(path), lambda: _statof(_path(path)))
        _active[-1].stat.add(_path(path))
    return _stat(path, *a, **k)


# os.path.exists, isfile, isdir: only whether the path is there, and as what (not its size, as os.stat is taken)
_asking = [0]


def _asks(f):
    def asks(path):
        if _active and not _noting and _path(path):
            _active[-1].note("there", _path(path), lambda: _there(_path(path)))
            _active[-1].there.add(_path(path))
        _asking[0] += 1
        try:
            return f(path)
        finally:
            _asking[0] -= 1
    return asks


os.path.exists, os.path.isfile, os.path.isdir = (_asks(f) for f in (os.path.exists, os.path.isfile, os.path.isdir))


def _note_import(name):
    if name not in _active[-1].imported and name not in sys.builtin_module_names:
        path = tuple(sys.path)
        _active[-1].note("module", (name, path), lambda: _found(name, list(path)))
    if name not in _active[-1].imported:
        _active[-1].uses(name)
    _active[-1].imported.add(name)


def _import_t(name, globals=None, locals=None, fromlist=(), level=0):
    if _active and not _noting and level == 0:
        _note_import(name.split(".")[0])
    return _import(name, globals, locals, fromlist, level)


def _import_module_t(name, package=None):
    if _active and not _noting and not name.startswith("."):
        _note_import(name.split(".")[0])
    return _import_module(name, package)


os.listdir, os.scandir, os.stat = _listdir_t, _scandir_t, _stat_t
builtins.__import__, importlib.import_module = _import_t, _import_module_t


class _Environ(type(os.environ)):
    def __getitem__(self, key):
        if _active and not _noting and key not in NOT_READ:
            _active[-1].env.add(key)
        return super().__getitem__(key)

    def __iter__(self):
        if _active:
            _active[-1].why_not("it lists the whole environment")
        return super().__iter__()


os.environ.__class__ = _Environ

# a file read through zipfile: the entries read, by their CRC and size (and the list of names, where it is asked for)
_opening = []
_zip_init, _zip_open, _zip_namelist, _zip_infolist, _zip_getinfo = (zipfile.ZipFile.__init__, zipfile.ZipFile.open,
                                                                    zipfile.ZipFile.namelist, zipfile.ZipFile.infolist,
                                                                    zipfile.ZipFile.getinfo)


def _zip_init_t(self, file, mode="r", *a, **k):
    p = _path(file) if mode == "r" and isinstance(file, (str, bytes, os.PathLike)) else None
    if p:
        _opening.append(p)
    try:
        _zip_init(self, file, mode, *a, **k)
    finally:
        if p:
            _opening.pop()
    self._traced_path = p


def _entry(z, name):                             # as the part's own open zip has it, not as the file is by now
    try:
        i = _zip_getinfo(z, name)
    except KeyError:
        return None
    return [i.CRC, i.file_size]


def _zip_open_t(self, name, mode="r", *a, **k):
    p = getattr(self, "_traced_path", None)
    if _active and not _noting and p and mode == "r":
        name_ = name.filename if isinstance(name, zipfile.ZipInfo) else name
        _active[-1].note("zip", (p, name_), lambda: _entry(self, name_))
        _active[-1].zipped.add((p, name_))
    return _zip_open(self, name, mode, *a, **k)


def _zip_getinfo_t(self, name):
    p = getattr(self, "_traced_path", None)
    if _active and not _noting and p:
        _active[-1].note("zip", (p, name), lambda: _entry(self, name))
        _active[-1].zipped.add((p, name))
    return _zip_getinfo(self, name)


def _zip_namelist_t(self):
    p = getattr(self, "_traced_path", None)
    if _active and not _noting and p:
        _active[-1].note("ziplist", p, lambda: sorted(_zip_namelist(self)))
        _active[-1].ziplists.add(p)
    return _zip_namelist(self)


def _zip_infolist_t(self):
    p = getattr(self, "_traced_path", None)
    if _active and not _noting and p:
        _active[-1].note("ziplist", p, lambda: sorted(_zip_namelist(self)))
        _active[-1].ziplists.add(p)
    return _zip_infolist(self)


zipfile.ZipFile.__init__, zipfile.ZipFile.open, zipfile.ZipFile.getinfo = _zip_init_t, _zip_open_t, _zip_getinfo_t
zipfile.ZipFile.namelist, zipfile.ZipFile.infolist = _zip_namelist_t, _zip_infolist_t


# --- what a trace wrote down, as it is now -----------------------------------------------------------------------
_sha = {}                                       # each file hashed once for the two slots' lookup, and once after make()


def _sha1(p):
    try:
        with open(p, "rb") as f:
            return hashlib.sha1(f.read()).hexdigest()
    except OSError:
        return None


# {a module's file: the SHA-1 of the source its code in this process was made from}: written down as each is loaded;
# for those loaded before this module, as their files are now (so tools/build.py imports this one first)
_loaded = {}
_source_to_code = importlib.machinery.SourceFileLoader.source_to_code


def _source_to_code_t(self, data, path, *a, **k):
    if _path(path) and isinstance(data, bytes):
        _loaded[_path(path)] = hashlib.sha1(data).hexdigest()
    return _source_to_code(self, data, path, *a, **k)


importlib.machinery.SourceFileLoader.source_to_code = _source_to_code_t
for _m in list(sys.modules.values()):
    _p = _path(getattr(_m, "__file__", None))
    if _p and _p.endswith(".py"):
        _loaded[_p] = _sha1(_p)


def _file(p):
    if p not in _sha:
        _sha[p] = _sha1(p)
    return _sha[p]


def _listing(p):
    try:
        return sorted(_listdir(p))
    except OSError:
        return None


def _statof(p):
    try:
        s = _stat(p)
    except OSError:
        return None
    import stat as st
    return ["dir"] if st.S_ISDIR(s.st_mode) else ["file", s.st_size]


def _there(p):
    s = _statof(p)
    return s and s[0]


def _zipentry(p, name):
    try:
        with zipfile.ZipFile(p) as z:
            return _entry(z, name)
    except (OSError, zipfile.BadZipFile):
        return None


def _ziplist(p):
    try:
        with zipfile.ZipFile(p) as z:
            return sorted(_zip_namelist(z))
    except (OSError, zipfile.BadZipFile):
        return None


def _env():
    return {k: v for k, v in sorted(os.environ.items()) if k.startswith("AJAR_") and k not in NOT_KEY}


def _found(name, path):
    """Where an import of `name` would be found first on `path` (sys.path as the part left it: it may add to it,
    tools/puzzle29v4.py adds tools/m29v4), as things are now (None: nowhere)."""
    import importlib.machinery as m
    spec = m.PathFinder.find_spec(name, path)
    return spec.origin if spec else None


def _state(trace):
    """The trace as a list of [kind, what, how it is now]."""
    out = [["image", None, [os.environ.get("BUILD_IMAGE"), sys.version]], ["env", None, _env()]]
    out += [["var", k, os.environ.get(k)] for k in sorted(trace.env)]
    out += [["file", p, _file(p)] for p in sorted(trace.read)]
    out += [["zip", [p, n], _zipentry(p, n)] for p, n in sorted(trace.zipped)]
    out += [["ziplist", p, _ziplist(p)] for p in sorted(trace.ziplists)]
    out += [["list", p, _listing(p)] for p in sorted(trace.listed)]
    out += [["stat", p, _statof(p)] for p in sorted(trace.stat - trace.read)]
    out += [["there", p, _there(p)] for p in sorted(trace.there - trace.read - trace.stat)]
    # every module imported by name: where it would be found now (a new file in tools/ that a failed import would
    # find, or one that would shadow it)
    out += [["path", None, list(sys.path)]]
    out += [["module", n, _found(n, sys.path)] for n in sorted(trace.imported)
            if n not in sys.builtin_module_names]
    return out


def _now(kind, what):
    if kind == "image":
        return [os.environ.get("BUILD_IMAGE"), sys.version]
    if kind == "zip":
        return _zipentry(*what)
    if kind == "ziplist":
        return _ziplist(what)
    if kind == "env":
        return _env()
    if kind == "var":
        return os.environ.get(what)
    if kind == "file":
        return _file(what)
    if kind == "list":
        return _listing(what)
    if kind == "stat":
        return _statof(what)
    if kind == "there":
        return _there(what)
    if kind == "module":
        return _found(what, _now.path)
    return object()


def _same(state):
    _now.path = sys.path
    for kind, what, was in state:
        if kind == "path":                      # where the modules below are looked for
            _now.path = was
            continue
        now = _now(kind, what)
        if json.loads(json.dumps(now)) != was:
            return f"{kind} {os.path.relpath(what, ROOT) if isinstance(what, str) and what.startswith(ROOT) else what}"
    return None


# --- the slots -----------------------------------------------------------------------------------------------------
def _slots(unit):
    return [os.path.join(ROOT, "build", f"cache-{unit}-{n}.zip") for n in range(1, SLOTS + 1)]


class _Tee(io.TextIOBase):
    def __init__(self, out):
        self.out, self.lines = out, []

    def write(self, s):
        self.lines.append(s)
        return self.out.write(s)

    def flush(self):
        self.out.flush()


def run(unit, make, what, outputs=()):
    """make() -> dict(files={group: {name: bytes or str}}, data=<anything pickle takes>). Returns it, made or kept;
    what make() printed is printed again when it is kept (its "time:" lines left out). `outputs`: files make() writes,
    kept with it and written again when it is taken."""
    why = off()
    if why is None:
        for at in _slots(unit):
            try:
                with zipfile.ZipFile(at) as z:
                    meta = json.loads(z.read("meta.json"))
                    if meta.get("version") != 1:
                        continue
                    if _same(meta["state"]) is not None:
                        continue
                    t = time.time()
                    files = {}
                    for group, names in meta["files"]:
                        files[group] = {}
                        for i, (name, text) in enumerate(names):
                            data = z.read(f"{group}/{i}")
                            files[group][name] = data.decode() if text else data
                    data = pickle.loads(z.read("data.pickle"))
                    for i, data_ in files.pop("_outputs", {}).items():
                        path = os.path.abspath(outputs[int(i)])
                        os.makedirs(os.path.dirname(path), exist_ok=True)
                        with open(path + ".new", "wb") as f:
                            f.write(data_)
                        os.replace(path + ".new", path)
            except (OSError, KeyError, ValueError, zipfile.BadZipFile, pickle.UnpicklingError, EOFError):
                continue
            os.utime(at)                         # the slot least recently used is the one written over
            print(f"kept: {what}, from {os.path.relpath(at, ROOT)} (made {meta['when']}, {len(meta['state'])} things "
                  f"read, all the same; taken in {time.time() - t:.0f} s). What was printed when it was made:",
                  flush=True)
            sys.stdout.write("".join("    | " + line + "\n" for line in "".join(meta["printed"]).splitlines()
                                     if not line.startswith("time: ")))
            print(f"kept: {what}: end of what was printed", flush=True)
            return dict(files=files, data=data)
    else:
        print(f"the cache is off ({why}): {what} made", flush=True)
        return make()
    trace = Trace(outputs)
    tee = _Tee(sys.stdout)
    _active.append(trace)
    sys.stdout = tee
    try:
        out = make()
    finally:
        sys.stdout = tee.out
        _active.remove(trace)
    if trace.not_kept:
        print(f"not kept: {what}: {'; '.join(trace.not_kept)}", flush=True)
        return out
    kept = dict(out["files"])
    if outputs:
        kept["_outputs"] = {}
        for i, p in enumerate(outputs):
            if os.path.exists(p):
                with open(p, "rb") as f:
                    kept["_outputs"][str(i)] = f.read()
    t = time.time()
    _sha.clear()                                # what the lookup hashed before make() is not how the files are now
    state = _state(trace)
    changed = trace.changed()
    if changed:
        print(f"{what}: sources changed during the build, not cached ({', '.join(changed[:5])}"
              f"{f' and {len(changed) - 5} more' if len(changed) > 5 else ''})", file=sys.stderr, flush=True)
        return out
    t_keys = time.time() - t
    slots = _slots(unit)
    at = min(slots, key=lambda p: os.path.getmtime(p) if os.path.exists(p) else 0)
    tmp = at + ".new"
    try:
        with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED, compresslevel=1) as z:
            files = []
            for group, entries in kept.items():
                names = []
                for i, (name, data) in enumerate(entries.items()):
                    names.append([name, isinstance(data, str)])
                    z.writestr(f"{group}/{i}", data.encode() if isinstance(data, str) else data)
                files.append([group, names])
            z.writestr("data.pickle", pickle.dumps(out["data"], protocol=4))
            z.writestr("meta.json", json.dumps(dict(version=1, when=time.strftime("%Y-%m-%d %H:%M"), state=state,
                                                    files=files, printed=tee.lines)))
        os.replace(tmp, at)
    except OSError as e:
        print(f"not kept: {what}: {e}", flush=True)
        try:
            os.remove(tmp)
        except OSError:
            pass
        return out
    print(f"kept for the next build: {what}, in {os.path.relpath(at, ROOT)} ({len(state)} things read; "
          f"{time.time() - t:.0f} s; the key before {trace.seconds:.1f} s, after {t_keys:.1f} s)", flush=True)
    return out


def main(argv):
    """tools/cached.py <unit> <output> <script> [args]: <script> run as __main__ in this process, kept as `unit`
    with the file <output> it writes (build.sh: tools/classic.py and build/ajar-classic.pk3)."""
    import runpy
    unit, output, script, *args = argv

    def make():
        sys.argv = [script] + args
        try:
            runpy.run_path(script, run_name="__main__")
        except SystemExit as e:
            if e.code not in (None, 0):
                raise
        return dict(files={}, data=None)
    run(unit, make, f"{os.path.relpath(output, ROOT) if output.startswith(ROOT) else output} ({script})",
        outputs=[os.path.abspath(output)])
