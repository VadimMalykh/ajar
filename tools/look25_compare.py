"""MAP25's look against the plain level: nothing moved (tools/look25.py; the model is tools/look24_compare.py).

    python3 tools/look25_compare.py build/plain.pk3 build/look1.pk3            (ajar.pk3's MAP25)
    python3 tools/look25_compare.py build/classic0.pk3 build/classic1.pk3      (the classic MAP25, Entryway sewn in)

1. Every map but MAP25 is the same, byte for byte, in the two packages.
2. MAP25 with the look against the plain one:
   - the things the same (every field, in order), but for the decor appended after them: each 20233 (the
     Institute's, args (frame, 0 or 1)) or 20234 (Doom's, args (kind, 2)), with no tid and no special;
   - the sectors the same, every field (heights, light, flats, tags, specials, user fields) but user_look (the
     names the leak swaps in while a region is taken: the look's), and but the duct's pipes' flats: a floor of
     MAP11's pump room (AJIFP<n>) may be the small bore's top (AJDUFB<T|N>), a ceiling (AJIKP<n>) the main's
     underside (AJDUFM<T|N>);
   - the lines the same once the pieces the look cut out of a line are joined again (each plain line covered
     exactly by lines of the look on it, every one with the plain line's flags, special, arguments, id and its
     sides' sectors); the multiset of line specials the same;
   - every side's part: the plain level's texture where that is not one of MAP11's walls (AJI..: frames, trims,
     far sides, leaves, notices, the night room, Entryway, the stand-in: untouched), with its offsets; where it
     is MAP11's wall, that wall (its x offset the same modulo 64, its y offset the same), a piece's alias (AJ5U,
     NOW only), a picture (AJ5Q) or, on an upper or lower part where it is the pump room's wall (AJIPU<n>), a face
     of the duct's pipes (AJDUM, AJDUB + T or N; its offsets as the wall's).
"""
import collections
import re
import sys

from dogs_compare import lines, lumps, maps, parse

MAP = "MAP25"
DECOR = {"20233": ("0", "1"), "20234": ("2",)}
OFF = 6144
MAP11 = re.compile(r"^AJI(LB|CK|CO|LA|CA|AR|PU|EX|EV)[123]$")
PIPE_FACE = re.compile(r"^AJDU[MB][TN]$")                       # look25.PIPE_FACE
PIPE_FLAT = {"texturefloor": (re.compile(r"^AJIFP[123]$"), re.compile(r"^AJDUFB[TN]$")),     # look25.PIPE_FLAT
             "textureceiling": (re.compile(r"^AJIKP[123]$"), re.compile(r"^AJDUFM[TN]$"))}


def pipe_flats(a, b):
    """The plain sector a and the look's b: b's flats, but for a pipe's own (the plain level's under it)."""
    out = dict(b)
    for k, (plain, pipe) in PIPE_FLAT.items():
        if pipe.match(b.get(k, "").strip('"')) and plain.match(a.get(k, "").strip('"')):
            out[k] = a[k]
    return out
PARTS = (("top", "texturetop"), ("mid", "texturemiddle"), ("bottom", "texturebottom"))


def compare(plain, look):
    P, L = parse(plain), parse(look)
    res, ok = [], True
    n = len(P["thing"])
    extra = L["thing"][n:]
    bad_extra = [t for t in extra if t.get("type") not in DECOR or "id" in t or "special" in t
                 or t.get("arg1", "0") not in DECOR[t["type"]]]
    if P["thing"] != L["thing"][:n] or bad_extra:
        ok = False
        res.append(f"THINGS DIFFER ({n} plain, {len(L['thing'])} look; {len(bad_extra)} added that are not decor)")
    else:
        kinds = collections.Counter((t["type"], t.get("arg1", "0")) for t in extra)
        res.append(f"things the same: {n}, and {len(extra)} decor after them (type, when: {dict(sorted(kinds.items()))})")
    strip = lambda s: {k: v for k, v in s.items() if k != "user_look"}
    if len(P["sector"]) != len(L["sector"]):
        ok = False
        res.append(f"SECTOR COUNT DIFFERS: {len(P['sector'])} plain, {len(L['sector'])} look")
    else:
        bad = [i for i, (a, b) in enumerate(zip(P["sector"], L["sector"])) if strip(a) != strip(pipe_flats(a, b))]
        pipes = sum(pipe_flats(a, b) != b for a, b in zip(P["sector"], L["sector"]))
        looks = sum(a.get("user_look") != b.get("user_look") for a, b in zip(P["sector"], L["sector"]))
        if bad:
            ok = False
            res.append(f"SECTORS DIFFER: {len(bad)}, e.g. {bad[0]}: {strip(P['sector'][bad[0]])} / "
                       f"{strip(L['sector'][bad[0]])}")
        else:
            res.append(f"sectors the same (heights, light, flats, tags, specials, user fields): {len(P['sector'])}; "
                       f"{looks} with another user_look (Doom's names taken), {pipes} with a pipe's flat (the duct)")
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
    good, r2 = sides_rule(P, L)
    return ok and good, res + r2


def sides_rule(P, L):
    """Every side's part against the plain side under it (see the docstring)."""
    VP = [(float(v["x"]), float(v["y"])) for v in P["vertex"]]
    VL = [(float(v["x"]), float(v["y"])) for v in L["vertex"]]
    plain = collections.defaultdict(list)
    for ld in P["linedef"]:
        plain[(P["sidedef"][int(ld["sidefront"])]["sector"],
               P["sidedef"][int(ld["sideback"])]["sector"] if "sideback" in ld else None)].append(ld)
    count = collections.Counter()
    bad = []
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
        then = min(a[0], b[0]) > OFF / 2
        for k, dist in (("sidefront", from_v1), ("sideback", from_v2)):
            if k not in ld:
                continue
            sl, sp = L["sidedef"][int(ld[k])], P["sidedef"][int(pl[k])]
            for part, key in PARTS:
                tl, tp = sl.get(key, '"-"').strip('"'), sp.get(key, '"-"').strip('"')
                ox = lambda s: float(s.get("offsetx", 0)) + float(s.get("offsetx_" + part, 0))
                oy = lambda s: float(s.get("offsety", 0)) + float(s.get("offsety_" + part, 0))
                if not MAP11.match(tp.upper()):
                    if tl != tp:
                        bad.append(f"{a}-{b} {k} {part}: {tp} (untouched) became {tl}")
                    elif tl != "-" and (abs(ox(sl) - ox(sp) - dist) > 1e-3 or oy(sl) != oy(sp)):
                        bad.append(f"{a}-{b} {k} {part} {tl}: offsets ({ox(sp)}, {oy(sp)}) became ({ox(sl)}, "
                                   f"{oy(sl)}) {dist} along")
                    else:
                        count["untouched"] += 1
                    continue
                if tl.startswith("AJ5Q"):
                    count["picture"] += 1
                    continue
                if PIPE_FACE.match(tl) and tp[3:5] == "PU" and part in ("top", "bottom"):
                    dx = ox(sl) - ox(sp) - dist
                    if oy(sl) != oy(sp) or abs((dx + 32) % 64 - 32) > 1e-3:
                        bad.append(f"{a}-{b} {k} {part} {tl}: offsets ({ox(sp)}, {oy(sp)}) became ({ox(sl)}, "
                                   f"{oy(sl)}) {dist} along")
                    else:
                        count["pipe"] += 1
                    continue
                if tl.startswith("AJ5U"):
                    if then or tl[4:6] != tp[3:5] or tp[5] != "3":
                        bad.append(f"{a}-{b} {k} {part}: {tp} became the alias {tl}")
                    else:
                        count["alias"] += 1
                    continue
                if tl != tp:
                    bad.append(f"{a}-{b} {k} {part}: {tp} became {tl}")
                    continue
                dx = ox(sl) - ox(sp) - dist
                if oy(sl) != oy(sp) or abs((dx + 32) % 64 - 32) > 1e-3:
                    bad.append(f"{a}-{b} {k} {part} {tl}: offsets ({ox(sp)}, {oy(sp)}) became ({ox(sl)}, {oy(sl)}) "
                               f"{dist} along")
                    continue
                count["wall"] += 1
            rest = lambda s: {x: v for x, v in s.items() if not x.startswith(("texture", "offset"))}
            if rest(sl) != rest(sp):
                bad.append(f"{a}-{b} {k}: {rest(sp)} became {rest(sl)}")
    if bad:
        return False, [f"SIDES: {len(bad)} parts not as the rule says, e.g. {bad[:4]}"]
    return True, [f"sides: {count['untouched']} parts untouched (not MAP11's walls: texture and offsets), "
                  f"{count['wall']} of MAP11's walls at their place (x modulo 64), {count['alias']} pieces' aliases "
                  f"(NOW), {count['picture']} pictures, {count['pipe']} faces of the duct's pipes"]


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
    good, res = compare(pa, pb)
    print(f"{MAP}, the look against the plain level:")
    print("\n".join("    " + r for r in res))
    ok = ok and good
    print("all the same" if ok else "DIFFERENCES")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
