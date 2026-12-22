"""Door leaves whose picture is not as wide as the leaf: python3 tools/doorfacecheck.py PK3 [PK3 ...] all|MAPxx ...

The rule (Vadim, MAP20's back stair, 2026-12-18: "should this door look this way?"): a door leaf's face is ONE
picture, exactly as wide as the leaf: never a picture begun again (the face wider than it: GZDoom tiles it) nor one
cut at the opening's edge (narrower), nor one laid from elsewhere than its own left edge.

Reads every map of each package (or those named), and the width of every wall picture: textures/, patches/ and
flats/ (their PNG headers) and textures.txt (its size and XScale). The pictures of all the packages given are pooled,
so `doorfacecheck.py build/ajar.pk3 build/ajar-classic.pk3 all` checks the classic maps against Ajar's pictures.

A leaf is a sector that is a door, found from the map alone:
  - shut at the start (floor = ceiling), or the target of a door special (Door_Open, Door_Raise, Door_LockedRaise and
    the like: by its tag, or the line's back sector), or the target of a 3D floor (Sector_Set3dFloor) whose control
    sector has a tag (something moves it: MAP28's cave door, its faces the lines' upper textures, flag 16; the square's
    plates and piers, slabs nothing moves, are no leaves), or a sector open at the start with a tag that only passages
    carry (not a zone's tag: END's and MAP34's cages) whose face shows a picture that is a leaf elsewhere in the
    package (a door that stands open at the start and is shut by a script);
  - and a passage: the lines it shares with rooms lie on one straight line, or on two parallel ones (a 3D floor's
    leaf: its reveals beside open ground aside), no deeper than DEEP, so that it is a piece of a wall between rooms
    (a block standing free in a room shows four faces and is not a door).
A face whose picture is wall in its own map (the middle of a one-sided line there: a secret panel laid as the wall
round it, a way walled up) is a leaf only if that picture is a leaf's elsewhere; a face whose picture carries on
from the wall beside it on the same line is no leaf at all (-v lists both as "wall").
Its faces: each of those straight runs, as the room beyond sees it (the room side's upper texture, which shows over
the leaf when shut; where the leaf's floor stands over the room's, its lower one too). The pieces of one run that a
neighbouring room's lines cut apart count as one face where their offsets carry on; where they do not, the picture
is begun again there.

Only Ajar's own pictures (names AJ...) are checked: in the classic maps id's own doors are id's business. A picture
that is right wider or narrower than its face (a shutter's slats) is listed in BY_DESIGN with the reason.

Output: one line per face that is wrong (map, the face's ends, its length, the picture, its width, what is wrong)
and a last line with the count. Exit 1 when there is a hit. -v also lists the faces that are right.
In docker: docker run --rm -u "$(id -u):$(id -g)" -e PYTHONDONTWRITEBYTECODE=1 -v "$PWD":/work -w /work
ajar-tools python3 tools/doorfacecheck.py build/ajar.pk3 build/ajar-classic.pk3 all
"""
import collections
import math
import re
import struct
import sys
import zipfile

DOOR_SPECIALS = {10, 11, 12, 13, 14, 105, 106, 202, 249}       # Door_Close .. Door_CloseWaitOpen
SET3DFLOOR = 160
EPS = 0.5
DEEP = 64           # a door is a piece of a wall: no deeper than this

# Pictures meant to be laid over a face of any width (each with its reason). Kept short: a door's own picture is
# drawn for its width.
BY_DESIGN = {
    "AJSHUT": "a rolling shutter's slats run across it: any width shows whole slats (ajarmap.shutter)",
    "AJ22FS": "a post's roll shutter, slats laid from its edge (gfx_dayreturn: the kiosk's posts)",
    "AJ22FSN": "the same roll shutter NOW (gfx_dayreturn)",
    "AJ30AFSN": "the same roll shutter in MAP30's AFTER (after30.py ages AJ22FSN)",
    "AJ30A2FS": "the same roll shutter in MAP30's AFTER (after30.py ages AJ22FS)",
    "AJGBRK27": "MAP27's bricked-up mouth: id's wall laid as the wall round it lies, its seam drawn where the mouth's "
                "edges fall (gfx_hinge.BRICK27, map_vacant.burst_wall checks the offset)",
    "AJGBRK2E": "the same on the eve, its mortar fresh (gfx_hinge.BRICK27E, map_vacant.eve_mouth checks the offset)",
    "AJGBRK2S": "the same AFTER in the still house, its mortar old (gfx_hinge.BRICK27S; map27.zs Still)",
}


def parse(text):
    out = collections.defaultdict(list)
    for kind, body in re.findall(r"(\w+)\s*\{([^}]*)\}", text):
        d = {}
        for k, v in re.findall(r"(\w+)\s*=\s*([^;]*);", body):
            v = v.strip()
            d[k] = v.strip('"') if v.startswith('"') else True if v == "true" else False if v == "false" else float(v)
        out[kind].append(d)
    return out


def textmap(wad):
    n, at = struct.unpack("<ii", wad[4:12])
    for i in range(n):
        pos, size, name = struct.unpack("<ii8s", wad[at + 16 * i:at + 16 * i + 16])
        if name.rstrip(b"\0") == b"TEXTMAP":
            return wad[pos:pos + size].decode("latin-1")
    raise ValueError("no TEXTMAP")


def widths(zips):
    """{picture name: its width in the world} from the packages (the later win, as GZDoom loads them)."""
    out = {}
    for z in zips:
        names = z.namelist()
        for prio in ("flats/", "patches/", "textures/"):              # a texture wins over a flat of the same name
            for n in names:
                if n.lower().startswith(prio) and n.lower().endswith(".png"):
                    head = z.open(n).read(24)
                    out[n.split("/")[-1][:-4].upper()] = float(struct.unpack(">I", head[16:20])[0])
        for n in names:
            if n.split("/")[-1].lower().startswith("textures") and n.lower().endswith(".txt"):
                text = z.read(n).decode("latin-1")
                for m in re.finditer(r'(?im)^\s*(?:WallTexture|Texture)\s+"?([^",\s]+)"?\s*,\s*(\d+)\s*,\s*(\d+)\s*'
                                     r'(\{(?:[^{}]|\{[^{}]*\})*\})?', text):
                    sx = re.search(r"(?im)^\s*XScale\s+([\d.]+)", m.group(4) or "")
                    out[m.group(1).upper()] = float(m.group(2)) / (float(sx.group(1)) if sx else 1.0)
    return out


def leaves(t, W):
    """Every face of every door leaf of the map: dict(tex, a, b, length, width, pieces, sector, wrong)."""
    V = [(v["x"], v["y"]) for v in t["vertex"]]
    L, SD, S = t["linedef"], t["sidedef"], t["sector"]
    tags = collections.defaultdict(set)
    for i, s in enumerate(S):
        for tg in [s.get("id", 0)] + [float(x) for x in str(s.get("moreids", "")).split()]:
            if tg:
                tags[int(tg)].add(i)
    by_sector = collections.defaultdict(list)          # sector -> [(line, its side there, the other side)]
    for li, ld in enumerate(L):
        if "sideback" not in ld:
            continue
        f, b = SD[int(ld["sidefront"])], SD[int(ld["sideback"])]
        by_sector[int(f["sector"])].append((li, "sidefront", "sideback"))
        by_sector[int(b["sector"])].append((li, "sideback", "sidefront"))

    doors, ff = set(), {}                              # ff: 3D-floor target -> the part of the side it shows
    for li, ld in enumerate(L):
        sp = int(ld.get("special", 0))
        if sp in DOOR_SPECIALS:
            tg = int(ld.get("arg0", 0))
            if tg:
                doors |= tags.get(tg, set())
            elif "sideback" in ld:
                doors.add(int(SD[int(ld["sideback"])]["sector"]))
        elif sp == SET3DFLOOR:
            control = S[int(SD[int(ld["sidefront"])]["sector"])]
            if not (control.get("id") or control.get("moreids")):
                continue                       # a slab that nothing moves (the square's plates and piers): no leaf
            flags = int(ld.get("arg2", 0))
            part = "top" if flags & 16 else "bottom" if flags & 32 else "mid:" + SD[int(ld["sidefront"])].get(
                "texturemiddle", "-")
            for s in tags.get(int(ld.get("arg0", 0)), ()):
                ff[s] = part
    def sector_points(si):
        return {V[int(L[li][k])] for li, _, _ in by_sector[si] for k in ("v1", "v2")} | \
               {V[int(ld[k])] for ld in one_sided[si] for k in ("v1", "v2")}
    one_sided = collections.defaultdict(list)
    plain = set()                               # what is wall in this map (the middle of a one-sided line)
    walls = collections.defaultdict(list)       # (x, y) where a piece of wall ends -> [(direction, texture)]
    starts = collections.defaultdict(list)      # ... and where one starts
    for ld in L:
        for mine, other in (("sidefront", "sideback"), ("sideback", "sidefront")):
            if mine not in ld:
                continue
            sd = SD[int(ld[mine])]
            if other not in ld:
                one_sided[int(sd["sector"])].append(ld)
                plain.add(sd.get("texturemiddle", "-"))
            a, b = (V[int(ld["v1"])], V[int(ld["v2"])]) if mine == "sidefront" else (V[int(ld["v2"])], V[int(ld["v1"])])
            n = math.hypot(b[0] - a[0], b[1] - a[1]) or 1.0
            d = (round((b[0] - a[0]) / n, 4), round((b[1] - a[1]) / n, 4))
            texs = {sd.get("texturemiddle", "-")} if other not in ld else {sd.get("texturetop", "-"),
                                                                             sd.get("texturebottom", "-")}
            for tx in texs - {"-"}:
                walls[b].append((d, tx))
                starts[a].append((d, tx))
    for thing in t.get("thing", []):
        if int(thing.get("special", 0)) in DOOR_SPECIALS and int(thing.get("arg0", 0)):
            doors |= tags.get(int(thing["arg0"]), set())

    out, passages = [], set()
    for si, s in enumerate(S):
        f, c = s.get("heightfloor", 0.0), s.get("heightceiling", 0.0)
        shut = f == c
        tagged = bool(s.get("id") or s.get("moreids"))
        if not (shut or si in doors or si in ff or tagged):
            continue
        # the straight runs of lines it shares with other sectors, as those sectors see them
        runs = collections.defaultdict(list)
        for li, mine, other in by_sector.get(si, ()):
            ld = L[li]
            osd = SD[int(ld[other])]
            o = S[int(osd["sector"])]
            # the other side, seen from its own room: its line runs from its own v1 (front) or v2 (back)
            a, b = (V[int(ld["v1"])], V[int(ld["v2"])]) if other == "sidefront" else (V[int(ld["v2"])], V[int(ld["v1"])])
            dx, dy = b[0] - a[0], b[1] - a[1]
            n = math.hypot(dx, dy)
            if n < 0.01:
                continue
            ux, uy = dx / n, dy / n
            key = (round(ux, 4), round(uy, 4), round(a[0] * uy - a[1] * ux, 2))   # direction, distance off the origin
            runs[key].append((li, osd, o, a, b, n))
        if not runs:
            continue
        keys = list(runs)
        if si in ff and len(keys) > 2:     # a 3D floor's leaf: its reveals beside open ground show too (MAP28's cave)
            longest = max(keys, key=lambda k: sum(p[5] for p in runs[k]))
            keys = [k for k in keys if abs(k[0] * longest[0] + k[1] * longest[1]) > 0.99]
        # a passage: one run, or two on parallel lines (facing each other's way), no deeper than DEEP
        if len(keys) > 2 or (len(keys) == 2 and not (keys[0][0] == -keys[1][0] and keys[0][1] == -keys[1][1])):
            continue
        ux, uy = keys[0][0], keys[0][1]
        across = [x * uy - y * ux for x, y in sector_points(si)]
        if max(across) - min(across) > DEEP:
            continue
        passages.add(si)
        for key in keys:
            pieces = sorted(runs[key], key=lambda p: p[3][0] * key[0] + p[3][1] * key[1])
            for part in ("top", "bottom"):
                faces = []
                for li, osd, o, a, b, n in pieces:
                    of, oc = o.get("heightfloor", 0.0), o.get("heightceiling", 0.0)
                    if si in ff:
                        if ff[si] != part:
                            continue
                        visible = True
                        tex = osd.get("texture" + part, "-")
                    elif part == "top":
                        visible = oc > c or (not shut and (si in doors or tagged))
                        tex = osd.get("texturetop", "-")
                    else:
                        visible = f > of
                        tex = osd.get("texturebottom", "-")
                    if not visible or tex == "-" or (part == "bottom" and not (shut or si in doors)):
                        continue
                    faces.append((li, osd, a, b, n, tex))
                # join the pieces of one picture: next to each other, the same picture
                groups = []
                for p in faces:
                    if groups and groups[-1][-1][5] == p[5] and math.dist(groups[-1][-1][3], p[2]) <= 0.01:
                        groups[-1].append(p)
                    else:
                        groups.append([p])
                for g in groups:
                    # the wall carries on over it (a way walled up, a wall of the same picture either side): no leaf
                    d = (key[0], key[1])
                    if (d, g[0][5]) in walls[g[0][2]] or (d, g[0][5]) in starts[g[-1][3]]:
                        continue
                    r = face(si, part, g, W, shut, si in doors or si in ff, tagged)
                    r["plain"] = r["tex"] in plain
                    out.append(r)
    # a sector open at the start and only tagged is a leaf where its tag is a door's: every sector that carries it is
    # a passage (not a zone's tag, which the rooms round it carry too: MAP34's cages, END's)
    def door_tag(si):
        s = S[si]
        ids = [s.get("id", 0)] + [float(x) for x in str(s.get("moreids", "")).split()]
        return all(o in passages for tg in ids if tg for o in tags[int(tg)])
    return [r for r in out if r["kind"] != "tagged" or door_tag(r["sector"])]


def face(si, part, group, W, shut, door, tagged):
    tex = group[0][5]
    length = sum(p[4] for p in group)
    width = W.get(tex.upper())
    wrong = []
    if width:
        s = 0.0
        starts = []
        for li, osd, a, b, n, _ in group:
            scale = osd.get("scalex_" + part, 1.0) or 1.0
            u = osd.get("offsetx", 0.0) + osd.get("offsetx_" + part, 0.0)
            starts.append(((u - s) * scale) % width)                  # where the face's left edge falls in the picture
            s += n * 1.0
        scale = group[0][1].get("scalex_" + part, 1.0) or 1.0
        seen = length * scale
        if any(abs((x - starts[0] + width / 2) % width - width / 2) > EPS for x in starts[1:]):
            wrong.append("begun again where its line is cut")
        if seen > width + EPS:
            wrong.append(f"repeats ({seen / width:.2f} pictures)")
        elif seen < width - EPS:
            wrong.append(f"cut ({seen / width:.2f} of the picture)")
        if min(starts[0], width - starts[0]) > EPS:
            wrong.append(f"laid from {starts[0]:g} into the picture")
    return dict(sector=si, part=part, tex=tex, a=group[0][2], b=group[-1][3], length=length, width=width,
                lines=[p[0] for p in group], wrong=wrong,
                kind="shut" if shut else "door" if door else "tagged")


def main():
    args = sys.argv[1:]
    verbose = "-v" in args
    args = [a for a in args if a != "-v"]
    pk3s = [a for a in args if a.lower().endswith(".pk3")]
    wanted = [a.upper() for a in args if not a.lower().endswith(".pk3")] or ["ALL"]
    zips = [zipfile.ZipFile(p) for p in pk3s]
    W = widths(zips)
    found = []
    for p, z in zip(pk3s, zips):
        label = "classic:" if "classic" in p.lower() else ""
        for n in z.namelist():
            name = n[5:-4]
            if n.startswith("maps/") and n.endswith(".wad") and ("ALL" in wanted or name.upper() in wanted):
                found.append((label + name, leaves(parse(textmap(z.read(n))), W)))
    # the pictures that are leaves: shown on a door's face where they are no wall of the map. A face that shows a
    # picture that is wall in its own map (a secret panel in line with the wall, a way walled up) is a leaf only if
    # that picture is a leaf elsewhere; a sector that is only tagged, only if its picture is a leaf elsewhere.
    leafpics = {r["tex"] for _, rs in found for r in rs if not r["plain"] and r["kind"] != "tagged"}
    hits = total = 0
    for name, rs in found:
        for r in rs:
            if not r["tex"].upper().startswith("AJ"):
                continue
            if (r["plain"] or r["kind"] == "tagged") and r["tex"] not in leafpics:
                if verbose:
                    print(f"wall {name:14} ({r['a'][0]:g}, {r['a'][1]:g})-({r['b'][0]:g}, {r['b'][1]:g}) {r['tex']}: "
                          f"not a leaf's picture [sector {r['sector']} {r['kind']}]")
                continue
            total += 1
            bad = bool(r["wrong"]) and r["tex"].upper() not in BY_DESIGN
            if r["width"] is None:
                bad, r["wrong"] = False, ["(picture not in the packages)"]
            if bad or verbose:
                hits += bad
                a, b = r["a"], r["b"]
                why = "; ".join(r["wrong"]) or "right"
                if r["wrong"] and r["tex"].upper() in BY_DESIGN:
                    why += " -- by design: " + BY_DESIGN[r["tex"].upper()]
                print(f"{'FACE' if bad else 'ok  '} {name:14} ({a[0]:g}, {a[1]:g})-({b[0]:g}, {b[1]:g}) "
                      f"{r['length']:g} long, {r['part']}, {r['tex']} {r['width'] or 0:g} wide: {why} "
                      f"[sector {r['sector']} {r['kind']}, lines {','.join(map(str, r['lines']))}]")
    print(f"doorfacecheck: {hits} door faces whose picture is not as wide as the leaf, of {total} faces"
          f" in {len(found)} maps")
    sys.exit(1 if hits else 0)


if __name__ == "__main__":
    main()
