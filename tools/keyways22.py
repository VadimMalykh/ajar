"""MAP22's locked doors as built against the model (tools/puzzle22.py), or MAP10's (PUZZLE in tools/map_hinges10.py): what
of the built map can get in behind each door that wants a key, without going through that door.

    python3 tools/keyways22.py build/ajar.pk3 [MAP10]       (in the ajar-tools image, from the project root)

Reads the package's own TEXTMAP. For the doors of keys 1, 2, and 3 and 4, at each time they stand at, it goes backwards
from a place inside over every two-sided line that a player could cross towards it: a step up of 24 at most, any drop,
56 of height; any width at all, every shut leaf without a lock taken as open, every moving sector at its lowest floor and
highest ceiling (so it finds too much rather than too little). A blocking line stops it, the locked leaf in question too,
and the door bolted on one side (tools/domeway.py) lets through from its bolt's side alone. Printed for each: the places
that can get in (none but the inside itself is right), and every portal line in them: the frames, far sides and doorways
by which a hung door or a line could come in, to be compared with the model."""
import re
import struct
import sys
import zipfile
import io

MAP = sys.argv[2] if len(sys.argv) > 2 else "MAP22"
OFF = 12288 if MAP == "MAP22" else 0    # (MAP10: one time only)
BOLTED = (1592, 1352)                   # the leaf bolted on its west side, NOW (THEN + OFF)
# name, the locked leaf's middle, a place inside, the time's shift
KEYED = (
    ("1", "the museum's door on the square", -520, -368, -700, -300, (0, OFF)),
    ("2", "the dome's door", 1856, 1392, 1990, 1700, (0, OFF)),
    ("3 and 4", "the shelter's brass door", 320, -216, 400, -290, (OFF,)))
if MAP == "MAP10":                      # the same places, no THEN, no brass door
    KEYED = tuple(k[:6] + ((0,),) for k in KEYED[:2])
DOORS = [(f"key {k}, {what} {w}", (x, y + d), (ix, iy + d)) for k, what, x, y, ix, iy, whens in KEYED
         for d in whens for w in (("THEN" if d else "NOW"),)]
if MAP == "MAP22":
    DOORS.append(("no key, the night room NOW (Doom's stone where MAP10 has its hole down)", None, (416, -432)))


def textmap(pk3):
    wad = zipfile.ZipFile(pk3).read(f"maps/{MAP}.wad")
    n, at = struct.unpack("<ii", wad[4:12])
    for i in range(n):
        pos, size, name = struct.unpack("<ii8s", wad[at + 16 * i:at + 16 * i + 16])
        if name.rstrip(b"\0") == b"TEXTMAP":
            return wad[pos:pos + size].decode()


def blocks(text):
    out = {}
    for kind, body in re.findall(r"(\w+)\s*(?://[^\n]*)?\s*\{([^}]*)\}", text):
        out.setdefault(kind, []).append({k: v.strip('"') for k, v in re.findall(r"(\w+)\s*=\s*([^;]+);", body)})
    return out


b = blocks(textmap(sys.argv[1]))
V = [(float(v["x"]), float(v["y"])) for v in b["vertex"]]
SEC, SIDE, LINE = b["sector"], b["sidedef"], b["linedef"]
of = lambda s, k, d=0.0: float(s.get(k, d))
floor, ceil, shut = [], [], []
for s in SEC:
    f, c = of(s, "heightfloor"), of(s, "heightceiling")
    shut.append(c - f < 1)
    fs = [of(s, f"user_f{i}") for i in range(4) if f"user_f{i}" in s] if s.get("user_floors") else []
    cs = [of(s, f"user_c{i}") for i in range(4) if f"user_c{i}" in s] if s.get("user_ceils") else []
    floor.append(min([f] + fs))
    ceil.append(max([c] + cs))
edges = [[] for _ in SEC]
lines_of = [[] for _ in SEC]
for i, l in enumerate(LINE):
    a, z = SIDE[int(l["sidefront"])], SIDE[int(l["sideback"])] if int(l.get("sideback", -1)) >= 0 else None
    sa, sb = int(a["sector"]), int(z["sector"]) if z else None
    for s in {sa, sb} - {None}:
        lines_of[s].append(i)
    if sb is not None and sa != sb:
        edges[sa].append((sb, i))
        edges[sb].append((sa, i))


def at(p):
    """The sector round p: the nearest line to the east of it, and which side of it p is on."""
    best = None
    for l in LINE:
        (x1, y1), (x2, y2) = V[int(l["v1"])], V[int(l["v2"])]
        if (y1 > p[1]) == (y2 > p[1]):
            continue
        x = x1 + (p[1] - y1) * (x2 - x1) / (y2 - y1)
        if x > p[0] and (best is None or x < best[0]):
            front = (x2 - x1) * (p[1] - y1) - (y2 - y1) * (p[0] - x1) < 0        # (right of v1-v2)
            side = l["sidefront"] if front else l.get("sideback", "-1")
            best = (x, int(side))
    return int(SIDE[best[1]]["sector"])


def box(s):
    pts = [V[int(LINE[i][k])] for i in lines_of[s] for k in ("v1", "v2")]
    return min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)


BOLT = {s for s in (at((BOLTED[0], BOLTED[1] + d)) for d in (0, OFF)) if any(LINE[i].get("special") == "130" and LINE[i].get("arg0") == "2216"
                                                                         for i in lines_of[s])}      # (domeway.TID)
high = [1e9 if shut[s] and ceil[s] - floor[s] < 1 else ceil[s] for s in range(len(SEC))]     # a leaf: as high as beside it


def crosses(s, t, i):
    """Can a player step from sector s over line i into t?"""
    if LINE[i].get("blocking") == "true" or LINE[i].get("blockplayers") == "true" or LINE[i].get("blockeverything") == "true":
        return False
    if t in BOLT and box(s)[0] >= BOLTED[0]:            # from the library's side
        return False
    return floor[t] - floor[s] <= 24 and min(high[s], high[t]) - max(floor[s], floor[t]) >= 56


bad = 0
for name, leaf, inside in DOORS:
    door, start = at(leaf) if leaf else None, at(inside)
    locks = {LINE[i].get("arg3", "0") for i in lines_of[door] if LINE[i].get("special") == "13"} if leaf else set()
    seen, todo = {start}, [start]
    while todo:
        t = todo.pop()
        for s, i in edges[t]:
            if s not in seen and s != door and crosses(s, t, i):
                seen.add(s)
                todo.append(s)
    bs = [box(s) for s in seen]
    print(f"== {name}: " + (f"leaf sector {door}, lock {sorted(locks)}, shut {shut[door]}; " if leaf else "")
          + f"into it without that door: {len(seen)} sectors, "
          f"x {min(q[0] for q in bs):.0f}..{max(q[2] for q in bs):.0f}, y {min(q[1] for q in bs):.0f}..{max(q[3] for q in bs):.0f}")
    if leaf:
        outer = [s for s, _ in edges[door] if s not in seen]
        print(f"   the door's outer side among them: {'no' if outer else 'YES: A WAY ROUND'}")
        bad += not outer or not locks
    for i in sorted({i for s in seen for i in lines_of[s]}):
        l = LINE[i]
        if l.get("special") in ("156", "301") or (l.get("id") and 100 <= int(float(l["id"])) < 330):
            p, q = V[int(l["v1"])], V[int(l["v2"])]
            print(f"   line id {l.get('id', '-')}, special {l.get('special', '-')}, at ({p[0]:.0f},{p[1]:.0f})-({q[0]:.0f},{q[1]:.0f})")
print("ways round: %d" % bad)
