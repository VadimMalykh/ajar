"""MAP17's and MAP18's looks against the built level: nothing but textures (tools/look17.py).

    python3 tools/look17_compare.py same build/base.pk3 build/unset.pk3 [entry ...]
        every entry of the two packages the same, byte for byte, but the entries named (the tours' zscript)
    python3 tools/look17_compare.py look build/plain.pk3 build/look1.pk3
        every entry the same but MAP17's and MAP18's maps, the looks' own new textures and flats (AJ17*.png) and,
        when the regulator room is dressed, animdefs.txt (its lever's switch, added at the end); in MAP17 and
        MAP18 (tools/look24_compare.py's rule) the things, the sectors (count, heights, light, tags, specials) and
        the line specials the same, the lines the same once the pieces a picture cut out of a line are joined
        (every flag, special, argument and side's sector but dontpegtop, which the look sets on walls over a
        lower ceiling: counted); and for a keeping look (look 4: its names AJ17<kind>4..) every wall, floor and
        ceiling texture the plain level's but the pieces cut for its pictures and the furniture it redraws: each
        side's every part the plain texture at its place along the wall (offsets), or a picture (AJ17P4..), or a
        furniture side of MAP11's (AJI<DS US B4 B6 B9 TS GF SK TK PS PI MC SR><n>) become the look's (AJ17W4..);
        each sector's flats the plain ones, or a furniture top (AJI<DT UT BT TT PT GT><n>) become the look's;
        no dontpegtop set; counted by kind
Prints one line per finding and "OK" or "DIFFERENT" last; exits 1 when different.
"""
import collections
import sys
import zipfile

import re

from dogs_compare import SECTOR_LOOK, lumps, maps, parse
from look24_compare import PARTS, compare, widths

KEEPING = re.compile(rb"AJ17[A-Z]4[0-9A-Z]")              # the names of look 4, a keeping look
SIDE_CODES = ("DS", "US", "B4", "B6", "B9", "TS", "GF", "SK", "TK", "PS", "PI", "MC", "SR")
TOP_CODES = ("DT", "UT", "BT", "TT", "PT", "GT")
MAP11 = re.compile(r"^AJI([A-Z][A-Z0-9])[1-3]$")


def keep_rule(P, L, wd):
    """A keeping look against the plain level: what differs, by kind; anything but its pictures and its furniture
    is a finding."""
    res, ok = [], True
    VP = [(float(v["x"]), float(v["y"])) for v in P["vertex"]]
    VL = [(float(v["x"]), float(v["y"])) for v in L["vertex"]]
    plain = collections.defaultdict(list)
    for ld in P["linedef"]:
        plain[(P["sidedef"][int(ld["sidefront"])]["sector"],
               P["sidedef"][int(ld["sideback"])]["sector"] if "sideback" in ld else None)].append(ld)
    sides = parts_same = pics = pic_sides = 0
    furn, bad = collections.Counter(), []
    for ld in L["linedef"]:
        a, b = VL[int(ld["v1"])], VL[int(ld["v2"])]
        fs = L["sidedef"][int(ld["sidefront"])]["sector"]
        bs = L["sidedef"][int(ld["sideback"])]["sector"] if "sideback" in ld else None
        host = None
        for pl in plain[(fs, bs)]:
            c, d = VP[int(pl["v1"])], VP[int(pl["v2"])]
            dx, dy = d[0] - c[0], d[1] - c[1]
            n2 = dx * dx + dy * dy
            if any(abs(dx * (v[1] - c[1]) - dy * (v[0] - c[0])) > 1e-6 * n2 ** 0.5 for v in (a, b)):
                continue
            t1 = ((a[0] - c[0]) * dx + (a[1] - c[1]) * dy) / n2
            t2 = ((b[0] - c[0]) * dx + (b[1] - c[1]) * dy) / n2
            if -1e-9 <= t1 < t2 <= 1 + 1e-9:
                host = (pl, t1 * n2 ** 0.5, (1 - t2) * n2 ** 0.5)
                break
        if host is None:
            bad.append(f"no plain line under {a}-{b}")
            continue
        pl, from_v1, from_v2 = host
        for k, dist in (("sidefront", from_v1), ("sideback", from_v2)):
            if k not in ld:
                continue
            sl, sp = L["sidedef"][int(ld[k])], P["sidedef"][int(pl[k])]
            sides += 1
            got_pic = False
            for part, key in PARTS:
                tl, tp = sl.get(key, '"-"').strip('"'), sp.get(key, '"-"').strip('"')
                if tl.startswith("AJ17P4"):
                    pics += 1
                    got_pic = True
                    continue
                if tl != tp:
                    c = MAP11.match(tp)
                    if c and c.group(1) in SIDE_CODES and tl.startswith("AJ17W4"):
                        furn["side " + c.group(1)] += 1
                    else:
                        bad.append(f"{a}-{b} {k} {part}: {tp} became {tl}")
                    continue
                if tl == "-":
                    parts_same += 1
                    continue
                oy = lambda s: float(s.get("offsety", 0)) + float(s.get("offsety_" + part, 0))
                ox = lambda s: float(s.get("offsetx", 0)) + float(s.get("offsetx_" + part, 0))
                W = wd.get(tl.upper())
                ddx = ox(sl) - ox(sp) - dist
                if oy(sl) != oy(sp) or (abs(ddx) > 1e-3 if W is None else abs((ddx + W / 2) % W - W / 2) > 1e-3):
                    bad.append(f"{a}-{b} {k} {part} {tl}: offsets ({ox(sp)}, {oy(sp)}) became ({ox(sl)}, {oy(sl)})")
                    continue
                parts_same += 1
            pic_sides += got_pic
            rest = lambda s: {x: v for x, v in s.items() if not x.startswith(("texture", "offset"))}
            if rest(sl) != rest(sp):
                bad.append(f"{a}-{b} {k}: {rest(sp)} became {rest(sl)}")
    flats, fbad = collections.Counter(), []
    for i, (sp, sl) in enumerate(zip(P["sector"], L["sector"])):
        for key in ("texturefloor", "textureceiling"):
            tp, tl = sp.get(key, "").strip('"'), sl.get(key, "").strip('"')
            if tp == tl:
                continue
            c = MAP11.match(tp)
            if c and c.group(1) in TOP_CODES and tl.startswith("AJ17F4"):
                flats["top " + c.group(1)] += 1
            else:
                fbad.append(f"sector {i} {key}: {tp} became {tl}")
        look = lambda s: {k: v for k, v in s.items() if SECTOR_LOOK.match(k) and not k.startswith("texture")}
        if look(sp) != look(sl):
            fbad.append(f"sector {i}: {look(sp)} became {look(sl)}")
    if bad or fbad:
        ok = False
        res.append(f"KEEPING LOOK: {len(bad)} sides or parts and {len(fbad)} flats not the plain level's nor the "
                   f"look's own, e.g. {(bad + fbad)[:4]}")
    else:
        res.append(f"keeping look: {sides} sides: {parts_same} parts the plain level's texture at its place, {pics} "
                   f"parts on {pic_sides} sides its pictures, furniture sides redrawn {dict(sorted(furn.items()))} "
                   f"({sum(furn.values())}); flats: {len(P['sector'])} sectors, the plain level's but furniture tops "
                   f"{dict(sorted(flats.items()))} ({sum(flats.values())}); walls, floors, ceilings, names, door "
                   f"faces, notes, plates, levers, MAP11's pictures: none other")
    return ok, res

PEG = re.compile(rb"\s*dontpegtop\s*=\s*true;")


def unpeg(textmap):
    """The map without its lines' dontpegtop (a look lays a room's wall over a lower ceiling from that ceiling),
    and how many lines had it."""
    return PEG.sub(b"", textmap), len(PEG.findall(textmap))


def entries(pk3):
    with zipfile.ZipFile(pk3) as z:
        return {n: z.read(n) for n in z.namelist()}


def main():
    how, a, b, *allowed = sys.argv[1:]
    A, B = entries(a), entries(b)
    ok = True
    only_a, only_b = sorted(set(A) - set(B)), sorted(set(B) - set(A))
    diff = sorted(n for n in set(A) & set(B) if A[n] != B[n])
    if how == "same":
        bad = [n for n in diff if n not in allowed] + only_a + only_b
        print(f"{len(A)} entries and {len(B)}; differ: {diff or 'none'}; only in one: {only_a + only_b or 'none'}")
        ok = not bad
        for n in allowed:
            if n not in diff:
                print(f"  ({n} is the same)")
    else:
        new = [n for n in only_b if n.startswith(("textures/AJ17", "flats/AJ17")) and n.endswith(".png")]
        allowed = {"maps/MAP17.wad", "maps/MAP18.wad", "animdefs.txt"}
        bad = [n for n in diff if n not in allowed] + only_a + [n for n in only_b if n not in new]
        print(f"{len(new)} new textures of the looks; differ: {diff}; else: {bad or 'nothing'}")
        if "animdefs.txt" in diff:
            pa, pb = A["animdefs.txt"], B["animdefs.txt"]
            tail_only = pb.startswith(pa)
            print(f"  animdefs.txt: {'the plain one and, after it: ' + repr(pb[len(pa):].decode().strip()) if tail_only else 'CHANGED'}")
            ok &= tail_only
        ok &= not bad
        MA, MB = maps(a), maps(b)
        for name in ("MAP17", "MAP18"):
            if MA[name] == MB[name]:
                print(f"{name}: the same, byte for byte")
                continue
            (pa, na), (pb, nb) = unpeg(lumps(MA[name])["TEXTMAP"]), unpeg(lumps(MB[name])["TEXTMAP"])
            print(f"{name}: lines with dontpegtop: {na} plain, {nb} in the look (the only flag a look sets)")
            good, res = compare(pa, pb)
            if KEEPING.search(pb):
                if na != nb:
                    good = False
                    res.append(f"KEEPING LOOK: dontpegtop on {na} lines plain, {nb} in the look")
                g2, r2 = keep_rule(parse(pa), parse(pb), widths(b))
                good, res = good and g2, res + r2
            for r in res:
                print(f"{name}: {r}")
            ok &= good
    print("OK" if ok else "DIFFERENT")
    sys.exit(0 if ok else 1)


main()
