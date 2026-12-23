"""MAP24's look against the plain level: nothing moved (tools/look24.py; the model is tools/dogs_compare.py).

    python3 tools/look24_compare.py build/plain.pk3 build/look1.pk3 [build/base.pk3]

1. Every map but MAP24 is the same, byte for byte, in the two builds.
2. MAP24 with the look against the plain one, textures, offsets, scales and line splits set aside:
   - the things the same (every field, in order), but for the decor appended after them: each of those one of
     hanging.zs's three (20210, 20211, 20212), with no tid, no special, args (look 1..4, time 0..2, 1 if it follows a door BEFORE, the frames it follows 0..63);
   - the sectors the same (count and every field but their flats, panning, scales and colours: heights, light,
     tags, specials, user fields);
   - the lines the same once the pieces the look cut out of a line are joined again (each plain line covered
     exactly by lines of the look on it, every one with the plain line's flags, special, arguments, id and its
     sides' sectors);
   - the multiset of line specials the same.
3. Where the look is 4 (a picture AJ44P.. in the map): THEN and NOW are the plain level's, every flat and every
   side's textures and offsets, but the parts that are pictures (look4_rule). A side's two textures
   where it follows a door left BEFORE (user_h1<part> without it, user_h2<part> with it, 2026-12-04) count as
   textures: the plain level's, or pictures and their twins without the door (AJ4<n>Q..); the frames a picture's two textures follow (user_hby<part>, a mask
   of BEFORE's frames, 2026-12-05) as the plain level's, or a mask (1 to 63) on a side the look gave its pictures.
With a third build (main's package): the first build's MAP24 TEXTMAP and every other map are main's, byte for
byte, and the other files of the package that differ are listed (AJAR_LOOK24 unset or 0 changes no map).
"""
import collections
import re
import struct
import sys
import zipfile

from dogs_compare import SECTOR_LOOK, lines, lumps, maps, parse

MAP = "MAP24"
DECOR = {"20210", "20211", "20212"}


def compare(plain, look):
    P, L = parse(plain), parse(look)
    res, ok = [], True
    n = len(P["thing"])
    extra = L["thing"][n:]
    bad_extra = [t for t in extra if t.get("type") not in DECOR or "id" in t or "special" in t
                 or t.get("arg0") not in ("1", "2", "3", "4") or t.get("arg1", "0") not in ("0", "1", "2")
                 or t.get("arg2", "0") not in ("0", "1")                 # (arg2: it follows a door, 2026-12-04)
                 or not (t.get("arg3", "0").isdigit() and int(t.get("arg3", "0")) <= 63)]  # (arg3: its frames, 12-05)
    if P["thing"] != L["thing"][:n] or bad_extra:
        ok = False
        res.append(f"THINGS DIFFER ({n} plain, {len(L['thing'])} look; {len(bad_extra)} added that are not decor)")
    else:
        kinds = collections.Counter(t["type"] for t in extra)
        res.append(f"things the same: {n}, and {len(extra)} decor after them ({dict(sorted(kinds.items()))})")
    strip = lambda s: {k: v for k, v in s.items() if not SECTOR_LOOK.match(k)}
    if len(P["sector"]) != len(L["sector"]):
        ok = False
        res.append(f"SECTOR COUNT DIFFERS: {len(P['sector'])} plain, {len(L['sector'])} look")
    else:
        bad = [i for i, (a, b) in enumerate(zip(P["sector"], L["sector"])) if strip(a) != strip(b)]
        flats = sum(a != b for a, b in zip(P["sector"], L["sector"]))
        if bad:
            ok = False
            res.append(f"SECTORS DIFFER: {len(bad)}, e.g. {bad[0]}: {strip(P['sector'][bad[0]])} / "
                       f"{strip(L['sector'][bad[0]])}")
        else:
            res.append(f"sectors the same (heights, light, tags, specials, user fields): {len(P['sector'])}; "
                       f"{flats} with other flats")
    spec = lambda m: collections.Counter(
        tuple((k, v) for k, v in sorted(ld.items()) if k == "special" or k.startswith("arg"))
        for ld in m["linedef"] if "special" in ld)
    sp, sl = spec(P), spec(L)
    if sp != sl:
        ok = False
        res.append(f"LINE SPECIALS DIFFER: {sum(sp.values())} plain, {sum(sl.values())} look")
    else:
        res.append(f"line specials the same: {sum(sp.values())} lines with a special, {len(sp)} kinds")
    lp, ll = lines(P), lines(L)
    index = collections.defaultdict(list)
    for ln in ll:
        index[(ln[2], ln[3])].append(ln)
    bad, split, used = [], 0, 0
    for a, b, fs, bs, props in lp:
        dx, dy = b[0] - a[0], b[1] - a[1]
        n2 = dx * dx + dy * dy
        cover = []
        for c, d, fs2, bs2, props2 in index[(fs, bs)]:
            if any(abs(dx * (v[1] - a[1]) - dy * (v[0] - a[0])) > 1e-6 * n2 ** 0.5 for v in (c, d)):
                continue
            t1 = ((c[0] - a[0]) * dx + (c[1] - a[1]) * dy) / n2
            t2 = ((d[0] - a[0]) * dx + (d[1] - a[1]) * dy) / n2
            if t2 <= t1 or t2 <= 1e-9 or t1 >= 1 - 1e-9:
                continue
            cover.append((t1, t2, props2))
        cover.sort()
        pos, good = 0.0, True
        for t1, t2, props2 in cover:
            if abs(t1 - pos) > 1e-9 or props2 != props:
                good = False
            pos = t2
        if not good or abs(pos - 1) > 1e-9:
            bad.append((a, b))
        else:
            used += len(cover)
            split += len(cover) > 1
    if bad or used != len(ll):
        ok = False
        res.append(f"LINES DIFFER: {len(bad)} plain lines not matched (e.g. {bad[:3]}); {used} of the look's "
                   f"{len(ll)} lines on plain lines")
    else:
        res.append(f"lines the same once joined: {len(lp)} plain lines, {len(ll)} in the look ({split} cut into "
                   f"pieces, {len(ll) - len(lp)} pieces more), flags, specials, arguments, ids, sides' sectors")
    return ok, res

OFF = 8192
PICTURE = re.compile(r"^AJ4\dP")
FOLLOWS = re.compile(r"^AJ4\d[PQ]")           # a texture that follows a door, in a look: a picture or its twin without it
DOOM_WIDTHS = {"MIDBARS3": 64}               # Doom 2's textures on cut lines (not in the package): their widths
PARTS = (("top", "texturetop"), ("mid", "texturemiddle"), ("bottom", "texturebottom"))


def widths(pk3):
    """The width of every texture the package paints (textures/<name>.png), from its PNG header."""
    out = {}
    with zipfile.ZipFile(pk3) as z:
        for n in z.namelist():
            if n.startswith("textures/") and n.endswith(".png"):
                head = z.open(n).read(24)
                out[n[9:-4].upper()] = struct.unpack(">I", head[16:20])[0]
    return out


def sector_times(m):
    """Each sector's time by its lowest y: NOW under 0.5 OFF, THEN under 1.5 OFF, BEFORE over."""
    V = [(float(v["x"]), float(v["y"])) for v in m["vertex"]]
    low = {}
    for ld in m["linedef"]:
        for k in ("sidefront", "sideback"):
            if k in ld:
                s = int(m["sidedef"][int(ld[k])]["sector"])
                low[s] = min(low.get(s, 1e9), V[int(ld["v1"])][1], V[int(ld["v2"])][1])
    return {s: "B" if y >= 1.5 * OFF else "T" if y >= 0.5 * OFF else "N" for s, y in low.items()}


def look4_rule(P, L, wd, times=("T", "N")):
    """THEN and NOW in look 4: every flat and every side's textures and offsets the plain level's, but the parts
    that are pictures (AJ4<n>P..). A side cut into pieces is compared by where its texture stands along the wall:
    a piece's x offset is the plain side's plus the piece's distance from its start (modulo the texture's width)."""
    res, ok = [], True
    st = sector_times(P)
    secs = [i for i in range(len(P["sector"])) if st.get(i) in times]
    look = lambda s: {k: v for k, v in s.items() if SECTOR_LOOK.match(k)}
    bad_s = [i for i in secs if look(P["sector"][i]) != look(L["sector"][i])]
    if bad_s:
        ok = False
        res.append(f"LOOK 4: {len(bad_s)} sectors of THEN and NOW with other flats, e.g. {bad_s[0]}")
    else:
        res.append(f"look 4: {len(secs)} sectors of THEN and NOW, every flat (and panning, colour) the plain level's")
    VP = [(float(v["x"]), float(v["y"])) for v in P["vertex"]]
    VL = [(float(v["x"]), float(v["y"])) for v in L["vertex"]]
    plain = collections.defaultdict(list)
    for ld in P["linedef"]:
        plain[(ld["sidefront"] and P["sidedef"][int(ld["sidefront"])]["sector"],
               P["sidedef"][int(ld["sideback"])]["sector"] if "sideback" in ld else None)].append(ld)
    sides = parts_same = pics = pic_sides = 0
    bad = []
    for ld in L["linedef"]:
        a, b = VL[int(ld["v1"])], VL[int(ld["v2"])]
        fs = L["sidedef"][int(ld["sidefront"])]["sector"]
        bs = L["sidedef"][int(ld["sideback"])]["sector"] if "sideback" in ld else None
        if st.get(int(fs)) not in times:
            continue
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
            ok = False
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
                tl, tp = sl.get(key, '"-"'), sp.get(key, '"-"')
                if PICTURE.match(tl.strip('"')):
                    pics += 1
                    got_pic = True
                    continue
                if tl != tp:
                    bad.append(f"{a}-{b} {k} {part}: {tp} became {tl}")
                    continue
                oy = lambda s: float(s.get("offsety", 0)) + float(s.get("offsety_" + part, 0))
                ox = lambda s: float(s.get("offsetx", 0)) + float(s.get("offsetx_" + part, 0))
                if tl.strip('"') == "-":
                    parts_same += 1
                    continue
                W = wd.get(tl.strip('"').upper()) or DOOM_WIDTHS.get(tl.strip('"').upper())
                dx = ox(sl) - ox(sp) - dist
                if oy(sl) != oy(sp) or (abs(dx) > 1e-3 if W is None else abs((dx + W / 2) % W - W / 2) > 1e-3):
                    bad.append(f"{a}-{b} {k} {part} {tl}: offsets ({ox(sp)}, {oy(sp)}) became ({ox(sl)}, {oy(sl)}) "
                               f"{dist} along")
                    continue
                parts_same += 1
            pic_sides += got_pic
            rest = lambda s: {x: v for x, v in s.items() if not x.startswith(("texture", "offset", "user_h"))}
            if rest(sl) != rest(sp):
                bad.append(f"{a}-{b} {k}: {rest(sp)} became {rest(sl)}")
            for x in sorted(set(sl) | set(sp)):
                if x.startswith("user_hby"):            # (the frames followed: by the look's pictures on this side)
                    if sl.get(x) != sp.get(x) and not (sl.get(x, "").isdigit() and 1 <= int(sl[x]) <= 63
                                                       and FOLLOWS.match(sl.get("user_h2" + x[8:], "").strip('"'))):
                        bad.append(f"{a}-{b} {k} {x}: {sp.get(x)} became {sl.get(x)}")
                elif x.startswith("user_h") and sl.get(x) != sp.get(x) and not FOLLOWS.match(sl.get(x, "").strip('"')):
                    bad.append(f"{a}-{b} {k} {x}: {sp.get(x)} became {sl.get(x)}")
    if bad:
        ok = False
        res.append(f"LOOK 4: {len(bad)} sides or parts of THEN and NOW not the plain level's, e.g. {bad[:3]}")
    else:
        res.append(f"look 4: {sides} sides of THEN and NOW: {parts_same} of their parts the plain level's texture "
                   f"at its place (offsets along the wall and up it), {pics} parts on {pic_sides} sides pictures, "
                   f"nothing else changed")
    return ok, res


def main():
    a, b = maps(sys.argv[1]), maps(sys.argv[2])
    ok = True
    others = [n for n in a if n != MAP]
    same = [n for n in others if a[n] == b.get(n)]
    if len(same) != len(others) or set(a) != set(b):
        ok = False
        print("OTHER MAPS DIFFER:", sorted(set(others) - set(same)), sorted(set(a) ^ set(b)))
    else:
        print(f"every other map the same, byte for byte: {len(others)}")
    pa, pb = lumps(a[MAP])["TEXTMAP"], lumps(b[MAP])["TEXTMAP"]
    if len(sys.argv) > 3:
        base = maps(sys.argv[3])
        if lumps(base[MAP])["TEXTMAP"] == pa:
            print(f"{MAP} plain: its TEXTMAP is main's, byte for byte ({len(pa)} bytes)")
        else:
            ok = False
            print(f"{MAP} PLAIN DIFFERS FROM MAIN'S")
        mo = [n for n in base if base[n] != a.get(n)]
        print(f"the plain build's maps against main's: {len(base) - len(mo)} of {len(base)} byte for byte"
              + (f"; DIFFER: {mo}" if mo else ""))
        ok = ok and not mo and set(base) == set(a)
        with zipfile.ZipFile(sys.argv[1]) as z1, zipfile.ZipFile(sys.argv[3]) as z3:
            n1, n3 = set(z1.namelist()), set(z3.namelist())
            diff = sorted(n for n in n1 & n3 if z1.read(n) != z3.read(n))
            print(f"the plain package against main's: {len(n1 & n3) - len(diff)} files the same; differ: {diff}; "
                  f"only in the plain build: {sorted(n1 - n3)}; only in main's: {sorted(n3 - n1)}")
    good, res = compare(pa, pb)
    if b"AJ44P" in pb:
        good4, res4 = look4_rule(parse(pa), parse(pb), widths(sys.argv[2]))
        good, res = good and good4, res + res4
    print(f"{MAP}, the look against the plain level:")
    print("\n".join("    " + r for r in res))
    ok = ok and good
    print("all the same" if ok else "DIFFERENCES")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
