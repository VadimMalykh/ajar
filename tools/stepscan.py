"""Bones as steps: what a step could wrongly give in a built map (PLAN.md, "The
two laws in MAP21, MAP22 and MAP24").

    python3 tools/stepscan.py build/lab.pk3 MAP21 [MAP22 MAP24 ...]

With AjarKennel on (kennel.zs), the bones of a monster of Mass 1000 or more
that died at an earlier time (or stands there alive while the times are apart)
are a solid step 24 high at the same spot at every later time. The player can
climb 24 from the step, so a rise of more than 24 and no more than 48 beside a
floor where such bones can lie is a way up that the level did not have.

The scan reads the map's TEXTMAP from the package (as the engine gets it):
  1. the big monsters at every time but NOW, by skill: placed ones and
     ambushers (AjarAmbush, 20030: args[1] the kind), with their Mass;
  2. where each can walk at its time, from where it stands: two-sided lines
     that block neither monsters nor everything, a rise of 24 at most, any
     drop, its height of headroom; a door's sector counts as open if a line
     of it is one a monster sets off (monsteractivate, or crossed); the width
     of a way is not looked at (a squeeze counts as a way); every frame and far side at that time is joined to every
     other (the player can hang any door there and lead it through);
  3. the floors at each later time under those places (the bones' places);
  4. every line there with a rise of more than 24 and at most 48 to the other
     side, at any setting of a moving floor (user_f0..): its coordinates, the
     floors, the headroom, whether the line blocks the player, and whether the
     upper side is reached from the lower on foot anyway, at the same time,
     without a door, a frame or a moving floor ("on foot: yes"), and what
     the upper side leads to on foot that the lower does not: its sectors,
     the things in them (editor numbers), its frames and specials, secrets.
A rise found is for a person to judge: harmless, or to be shut (the rise made
more than 48, or the big ones kept off that floor).
"""
import math
import re
import struct
import sys
import zipfile
from collections import defaultdict

STEP, BONES = 24, 24
PLAYER_H = 56
# Doom's monsters by editor number: name, Mass, radius, height
DOOM = {3004: ("ZombieMan", 100, 20, 56), 9: ("ShotgunGuy", 100, 20, 56), 65: ("ChaingunGuy", 100, 20, 56),
        3001: ("DoomImp", 100, 20, 56), 3002: ("Demon", 400, 30, 56), 58: ("Spectre", 400, 30, 56),
        3006: ("LostSoul", 50, 16, 56), 3005: ("Cacodemon", 400, 31, 56), 69: ("HellKnight", 1000, 24, 64),
        3003: ("BaronOfHell", 1000, 24, 64), 68: ("Arachnotron", 600, 64, 64), 71: ("PainElemental", 400, 31, 56),
        66: ("Revenant", 500, 20, 56), 67: ("Fatso", 1000, 48, 64), 64: ("Archvile", 500, 20, 56),
        7: ("SpiderMastermind", 1000, 128, 100), 16: ("Cyberdemon", 1000, 40, 110), 84: ("WolfensteinSS", 100, 20, 56),
        72: ("CommanderKeen", 10000000, 16, 72), 88: ("BossBrain", 10000000, 16, 16)}
# Ajar's own monsters (enemies.zs: AjarThief Mass 80, AjarNailer 200, AjarLodger 100)
AJAR = {20003: ("AjarThief", 80, 20, 56), 20004: ("AjarNailer", 200, 20, 56), 20005: ("AjarLodger", 100, 20, 56)}
AMBUSH_T, THEN_T = 20030, 20180
BIG = 1000


def textmap(pk3, name):
    with zipfile.ZipFile(pk3) as z:
        wad = z.read(f"maps/{name}.wad")
    n, at = struct.unpack("<ii", wad[4:12])
    for i in range(n):
        pos, size, lump = struct.unpack("<ii8s", wad[at + 16 * i: at + 16 * i + 16])
        if lump.rstrip(b"\0") == b"TEXTMAP":
            return wad[pos:pos + size].decode()
    raise SystemExit(f"{name}: no TEXTMAP")


def parse(text):
    out = defaultdict(list)
    for kind, body in re.findall(r"(\w+)\s*\{([^}]*)\}", text):
        d = {}
        for k, v in re.findall(r"(\w+)\s*=\s*(\"[^\"]*\"|[^;]+);", body):
            v = v.strip()
            if v.startswith('"'):
                d[k] = v[1:-1]
            elif v in ("true", "false"):
                d[k] = v == "true"
            else:
                d[k] = float(v) if "." in v else int(v)
        out[kind].append(d)
    return out


class Level:
    def __init__(self, pk3, name):
        self.name = name
        u = parse(textmap(pk3, name))
        self.v = [(d["x"], d["y"]) for d in u["vertex"]]
        self.lines, self.sides, self.secs, self.things = u["linedef"], u["sidedef"], u["sector"], u["thing"]
        self.sec_lines = defaultdict(list)
        for i, l in enumerate(self.lines):
            for s in self.line_secs(l):
                if s is not None:
                    self.sec_lines[s].append(i)
        # a door's sector: a two-sided line of it has a special a monster can set off (monsteractivate) or that is
        # walked over; the institute's doors THEN (locked for the night, Thing_Activate on USE) are not
        self.door = set()
        for s, ls in self.sec_lines.items():
            for i in ls:
                l = self.lines[i]
                if (l.get("special") and l.get("special") != 156 and l.get("sideback", -1) >= 0
                        and (l.get("monsteractivate") or l.get("playercross") or l.get("monstercross"))):
                    self.door.add(s)
        t = next((d for d in self.things if d["type"] == THEN_T), None)
        if t is None:
            raise SystemExit(f"{name}: no AjarThen thing")
        self.at = (t["x"], t["y"])
        self.off = (t.get("arg0", 0), t.get("arg1", 0))
        self.times = 3 if t.get("arg2") == 3 else 2
        self.old = t.get("arg3") == 1
        # the lines by bands of y, for finding the sector at a point
        self.band = defaultdict(list)
        for i, l in enumerate(self.lines):
            (x1, y1), (x2, y2) = self.v[l["v1"]], self.v[l["v2"]]
            for b in range(int(min(y1, y2) // 64), int(max(y1, y2) // 64) + 1):
                self.band[b].append(i)

    def line_secs(self, l):
        f = self.sides[l["sidefront"]]["sector"] if "sidefront" in l else None
        b = self.sides[l["sideback"]]["sector"] if l.get("sideback", -1) >= 0 else None
        return f, b

    def floors(self, s):
        d = self.secs[s]
        if d.get("user_floors"):
            return sorted({d.get(f"user_f{i}", d.get("heightfloor", 0)) for i in range(3) if f"user_f{i}" in d}
                          | {d.get("heightfloor", 0)})
        return [d.get("heightfloor", 0)]

    def ceils(self, s):
        d = self.secs[s]
        if d.get("user_ceils"):
            return sorted({d.get(f"user_c{i}", d.get("heightceiling", 0)) for i in range(3) if f"user_c{i}" in d}
                          | {d.get("heightceiling", 0)})
        return [d.get("heightceiling", 0)]

    def time_of(self, p):
        ox, oy = self.off
        d = ((p[0] - self.at[0]) * ox + (p[1] - self.at[1]) * oy) / (ox * ox + oy * oy)
        return 2 if self.times == 3 and d > 1.5 else 1 if d > 0.5 else 0

    def sector_at(self, x, y):
        """The sector at a point: the nearest line to the east, and its side."""
        best, side = None, None
        for i in self.band.get(int(y // 64), ()):
            l = self.lines[i]
            (x1, y1), (x2, y2) = self.v[l["v1"]], self.v[l["v2"]]
            if (y1 > y) == (y2 > y):
                continue
            xi = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
            if xi < x or (best is not None and xi >= best):
                continue
            best = xi
            right = (x2 - x1) * (y - y1) - (y2 - y1) * (x - x1) < 0     # the front side is on the right of v1 -> v2
            f, b = self.line_secs(l)
            side = f if right else b
        return side

    def inside(self, s, x, y):
        n = False
        for i in self.sec_lines[s]:
            l = self.lines[i]
            f, b = self.line_secs(l)
            if f == b:
                continue
            (x1, y1), (x2, y2) = self.v[l["v1"]], self.v[l["v2"]]
            if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
                n = not n
        return n

    def points(self, s, grid=16):
        xs = [self.v[self.lines[i][k]][0] for i in self.sec_lines[s] for k in ("v1", "v2")]
        ys = [self.v[self.lines[i][k]][1] for i in self.sec_lines[s] for k in ("v1", "v2")]
        if not xs:
            return []
        out = []
        x = math.floor(min(xs) / grid) * grid + grid / 2
        while x < max(xs):
            y = math.floor(min(ys) / grid) * grid + grid / 2
            while y < max(ys):
                if self.inside(s, x, y):
                    out.append((x, y))
                y += grid
            x += grid
        if not out:                                 # a sliver: its middle
            out.append(((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2))
        return out

    def sec_time(self, s):
        ls = self.sec_lines[s]
        if not ls:
            return None
        return self.time_of(self.v[self.lines[ls[0]]["v1"]])

    def blocks(self, l, who):
        if l.get("blockeverything") or l.get("blocking"):
            return True
        if who == "monster" and (l.get("blockmonsters") or l.get("blocklandmonsters")):
            return True
        if who == "player" and l.get("blockplayers"):
            return True
        return False

    def passable(self, a, b, height, doors=True, moving=True):
        """Can a walker of `height` go from sector a into b over one line?"""
        fa = self.floors(a) if moving else [self.secs[a].get("heightfloor", 0)]
        fb = self.floors(b) if moving else [self.secs[b].get("heightfloor", 0)]
        ca = self.ceils(a) if moving else [self.secs[a].get("heightceiling", 0)]
        cb = self.ceils(b) if moving else [self.secs[b].get("heightceiling", 0)]
        door_open = doors and b in self.door
        for x in fa:
            for y in fb:
                if y - x > STEP:
                    continue
                room = min(max(ca), max(cb)) - max(x, y)
                if room >= height or door_open:
                    return True
        return False

    def walk(self, start, height, who="monster", portals=True, doors=True, moving=True):
        """The sectors reached from `start` at its own time."""
        t = self.sec_time(start)
        portal = defaultdict(set)                   # at each time: the sectors in front of its frames and far sides
        if portals:
            for l in self.lines:
                if l.get("special") == 156:
                    f, b = self.line_secs(l)
                    for s in (f, b):
                        if s is not None:
                            portal[self.sec_time(s)].add(s)
        seen, todo = {start}, [start]
        while todo:
            a = todo.pop()
            nxt = []
            for i in self.sec_lines[a]:
                l = self.lines[i]
                f, b = self.line_secs(l)
                if f is None or b is None or f == b or self.blocks(l, who):
                    continue
                o = b if f == a else f
                if o not in seen and self.passable(a, o, height, doors, moving):
                    nxt.append(o)
            if portals and a in portal[t]:
                nxt += [s for s in portal[t] if s not in seen]
            for o in nxt:
                if o not in seen and self.sec_time(o) == t:
                    seen.add(o)
                    todo.append(o)
        return seen

    def region(self, secs):
        """What a set of sectors holds: its size, the things in it (by editor number), frames, far sides and doors
        on its edge, secrets in it."""
        xs, ys, kinds, ways, secret = [], [], defaultdict(int), set(), 0
        for s in secs:
            for i in self.sec_lines[s]:
                l = self.lines[i]
                for k in ("v1", "v2"):
                    xs.append(self.v[l[k]][0]); ys.append(self.v[l[k]][1])
                if l.get("special") == 156:
                    ways.add(f"portal {l.get('id', 0)}")
                elif l.get("special"):
                    ways.add(f"special {l['special']}")
            if self.secs[s].get("special", 0) & 1024:
                secret += 1
        for d in self.things:
            if d["type"] in (THEN_T,) or d["type"] == AMBUSH_T:
                continue
            o = self.sector_at(d["x"], d["y"])
            if o in secs:
                kinds[d["type"]] += 1
        return (f"{len(secs)} sectors x {min(xs):.0f}..{max(xs):.0f} y {min(ys):.0f}..{max(ys):.0f}"
                f"{f', {secret} secret' if secret else ''}; things {dict(kinds) or 'none'}; ways {sorted(ways) or 'none'}")

    def skills(self, d):
        return [n for n in range(1, 6) if d.get(f"skill{n}")]


def kind_of(d):
    if d["type"] == AMBUSH_T:
        return d.get("arg1", 0), f"ambush (cause {d.get('arg0', 0)})"
    return d["type"], "placed"


def scan(L):
    names = ("NOW", "THEN", "BEFORE")
    print(f"== {L.name}: {L.times} times, offset {L.off}, old door rule {'on' if L.old else 'off'}")
    big, other = [], defaultdict(int)
    for d in L.things:
        k, how = kind_of(d)
        info = DOOM.get(k) or AJAR.get(k)
        if not info:
            continue
        t = L.time_of((d["x"], d["y"]))
        if t == 0:
            continue
        if info[1] >= BIG:
            big.append((d, k, how, info, t))
        else:
            other[(names[t], info[0], info[1])] += 1
    print(f"  monsters at an earlier time under Mass {BIG}: "
          + (", ".join(f"{n} {name} ({mass}) x{c}" for (n, name, mass), c in sorted(other.items())) or "none"))
    if not big:
        print("  no monster of Mass 1000 or more at an earlier time: the law is on and silent")
        return
    print(f"  big monsters at an earlier time ({len(big)}):")
    for d, k, how, info, t in big:
        sk = L.skills(d)
        print(f"    {names[t]} {info[0]} (Mass {info[1]}) at ({d['x']:.0f},{d['y']:.0f}), {how}, skills "
              f"{','.join(map(str, sk)) or 'none'}")
    for n in range(1, 6):
        c = sum(1 for d, *_ in big if d.get(f"skill{n}"))
        print(f"    skill {n}: {c}")
    # where each walks, and the floors under those places at every later time
    bone = defaultdict(lambda: defaultdict(set))   # later sector -> (who) -> sample points
    reach_all = defaultdict(set)
    whose = defaultdict(set)                        # (sector, its time) -> the big ones that get there
    for d, k, how, info, t in big:
        s = L.sector_at(d["x"], d["y"])
        if s is None:
            print(f"    (no sector under {info[0]} at ({d['x']:.0f},{d['y']:.0f}))")
            continue
        reach = L.walk(s, info[3])
        reach_all[t] |= reach
        for r in reach:
            whose[(r, t)].add(f"{info[0]}@({d['x']:.0f},{d['y']:.0f})")
    for (r, t), tags in whose.items():
        for p in L.points(r):
            for u in range(t):
                q = (p[0] - L.off[0] * (t - u), p[1] - L.off[1] * (t - u))
                o = L.sector_at(*q)
                if o is not None and L.sec_time(o) == u:
                    for tag in tags:
                        bone[o][tag].add(q)
    for t, reach in sorted(reach_all.items()):
        print(f"  {names[t]}: the big ones walk or are led over {len(reach)} sectors")
    print(f"  floors under the bones' places: {len(bone)} sectors at later times")
    found = []
    for a in sorted(bone):
        pts = set().union(*bone[a].values())
        for i in L.sec_lines[a]:
            l = L.lines[i]
            f, b = L.line_secs(l)
            if f is None or b is None or f == b:
                continue
            o = b if f == a else f
            rises = sorted({y - x for x in L.floors(a) for y in L.floors(o) if STEP < y - x <= STEP + BONES})
            if not rises:
                continue
            (x1, y1), (x2, y2) = L.v[l["v1"]], L.v[l["v2"]]
            near = min(_dist(p, (x1, y1), (x2, y2)) for p in pts)
            found.append((a, o, i, rises, near))
    if not found:
        print("  rises of more than 24 and at most 48 beside them: none")
        return
    by_pair = defaultdict(list)
    for a, o, i, rises, near in found:
        by_pair[(a, o)].append((i, rises, near))
    print(f"  rises of more than 24 and at most 48 beside them ({len(by_pair)}):")
    for (a, o), ls in sorted(by_pair.items()):
        xs = [L.v[L.lines[i][k]][0] for i, *_ in ls for k in ("v1", "v2")]
        ys = [L.v[L.lines[i][k]][1] for i, *_ in ls for k in ("v1", "v2")]
        rises = sorted({r for _, rs, _ in ls for r in rs})
        near = min(n for *_, n in ls)
        head_a = max(L.ceils(a)) - min(L.floors(a)) - BONES
        head_o = max(L.ceils(o)) - min(L.floors(o))
        block = any(L.blocks(L.lines[i], "player") for i, *_ in ls)
        foot = o in L.walk(a, PLAYER_H, who="player", portals=False, doors=False, moving=False)
        who = sorted(bone[a])
        low = L.walk(a, PLAYER_H, who="player", portals=False, doors=False, moving=False)
        up = L.walk(o, PLAYER_H, who="player", portals=False, doors=False, moving=False) - low
        print(f"    {names[L.sec_time(a)]} sector {a} (floor {'/'.join(map(str, L.floors(a)))}) -> {o} "
              f"(floor {'/'.join(map(str, L.floors(o)))}{', a door' if o in L.door else ''}): rise "
              f"{'/'.join(map(str, rises))}, lines x {min(xs):.0f}..{max(xs):.0f} y {min(ys):.0f}..{max(ys):.0f}; "
              f"headroom on the bones {head_a:.0f}, over the upper floor {head_o:.0f}; "
              f"{'blocks the player; ' if block else ''}on foot: {'yes' if foot else 'no'}; "
              f"nearest bones {near:.0f}; of {', '.join(who[:4])}{' ...' if len(who) > 4 else ''}")
        print(f"        new on foot from the upper side: {L.region(up) if up else 'nothing'}")


def _dist(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    l2 = dx * dx + dy * dy
    t = 0 if l2 == 0 else max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / l2))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


if __name__ == "__main__":
    pk3, *maps = sys.argv[1:]
    for name in maps:
        scan(Level(pk3, name))
