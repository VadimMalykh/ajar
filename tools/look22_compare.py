"""MAP22's look against the plain level: nothing moved, NOW not touched (tools/look22.py; the model is
tools/dogs_compare.py).

    python3 tools/look22_compare.py build/plain.pk3 build/look1.pk3

1. Every map but MAP22 is the same, byte for byte, in the two builds.
2. MAP22 with the look against the plain one:
   - the things the same (every field, in order), and after them only the decor (town.zs: 20220 to 20223), each
     with no tid, no special, args (look 1..3), THEN;
   - the sectors the same (count and every field but their two flats: heights, light, tags, specials, user fields);
   - the line specials the same (as a multiset: special and arguments);
   - the lines the same once the pieces the look cut out of a line are joined again (each plain line covered
     exactly by lines of the look on it, every one with the plain line's flags, special, arguments and id, and its
     sides' sectors);
   - NOW's half identical: every line (its ends, its fields) and both its sides (texture, offsets, every field),
     every sector with its flats;
   - THEN's untouched places identical the same way (the hotel, the station, the theatre, the museum's rooms, the
     observatory, the night room and its stair);
   - what changed THEN: sides, flats, and the sky transfer's texture, counted.
"""
import collections
import sys

from dogs_compare import lumps, maps, parse

OFF = 12288
HALF = -200 + OFF / 2                    # map_dayreturn.THEN_HALF: NOW below it, THEN above
DECOR = {"20220", "20221", "20222", "20223"}
# THEN's places the look leaves as they are, in NOW's coordinates (x1, y1, x2, y2)
UNTOUCHED = {
    "the hotel": [(-9000, -1000, -2000, 2600)],
    "the station": [(2500, -1000, 6000, 2600)],
    "the theatre": [(-2600, -6000, 3000, -2400)],
    "the museum's rooms": [(-1700, -700, -528, -112), (-1700, -112, -700, 700)],   # (the hall; the gallery, cellar)
    "the observatory": [(1400, 990, 2120, 1800)],
    "the night room and its stair": [(288, -624, 688, -224)],
}
SECTOR_FLATS = {"texturefloor", "textureceiling"}


def geometry(m):
    V = [(float(v["x"]), float(v["y"])) for v in m["vertex"]]
    S = m["sidedef"]
    lines = []
    sec_pts = collections.defaultdict(list)
    for ld in m["linedef"]:
        a, b = V[int(ld["v1"])], V[int(ld["v2"])]
        front = S[int(ld["sidefront"])]
        back = S[int(ld["sideback"])] if "sideback" in ld else None
        props = tuple(sorted((k, v) for k, v in ld.items() if k not in ("v1", "v2", "sidefront", "sideback")))
        lines.append((a, b, props, tuple(sorted(front.items())), tuple(sorted(back.items())) if back else None))
        for sd in (front, back):
            if sd:
                sec_pts[int(sd["sector"])] += [a, b]
    return lines, sec_pts


def compare(plain, look):
    P, L = parse(plain), parse(look)
    res, ok = [], True

    # things
    n = len(P["thing"])
    extra = L["thing"][n:]
    bad_extra = [t for t in extra if t.get("type") not in DECOR or "id" in t or "special" in t
                 or t.get("arg0") not in ("1", "2", "3") or float(t["y"]) < HALF]
    if P["thing"] != L["thing"][:n] or bad_extra:
        ok = False
        res.append(f"THINGS DIFFER ({n} plain, {len(L['thing'])} look; {len(bad_extra)} added that are not decor THEN)")
    else:
        kinds = collections.Counter(t["type"] for t in extra)
        res.append(f"things the same: {n}, and {len(extra)} decor after them, all THEN ({dict(sorted(kinds.items()))})")

    # sectors
    strip = lambda s: {k: v for k, v in s.items() if k not in SECTOR_FLATS}
    if len(P["sector"]) != len(L["sector"]):
        ok = False
        res.append(f"SECTOR COUNT DIFFERS: {len(P['sector'])} plain, {len(L['sector'])} look")
    else:
        bad = [i for i, (a, b) in enumerate(zip(P["sector"], L["sector"])) if strip(a) != strip(b)]
        flats = sum(a != b for a, b in zip(P["sector"], L["sector"]))
        if bad:
            ok = False
            res.append(f"SECTORS DIFFER: {len(bad)}, e.g. {bad[0]}: {P['sector'][bad[0]]} / {L['sector'][bad[0]]}")
        else:
            res.append(f"sectors the same but for flats: {len(P['sector'])}; {flats} of them with a flat of the look")

    # line specials
    spec = lambda m: collections.Counter(
        tuple((k, v) for k, v in sorted(ld.items()) if k == "special" or k.startswith("arg"))
        for ld in m["linedef"] if "special" in ld)
    sp, sl = spec(P), spec(L)
    if sp != sl:
        ok = False
        res.append(f"LINE SPECIALS DIFFER: {sum(sp.values())} plain, {sum(sl.values())} look")
    else:
        res.append(f"line specials the same: {sum(sp.values())} lines with a special, {len(sp)} kinds")

    # lines once joined (dogs_compare's way)
    from dogs_compare import lines as joined_lines
    lp, ll = joined_lines(P), joined_lines(L)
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

    # NOW's half, and THEN's untouched places: every line, side and sector as it was
    gp, sp_ = geometry(P)
    gl, sl_ = geometry(L)

    def region(lines, pts, test):
        ls = {(a, b): (props, f, k) for a, b, props, f, k in lines if test(a) and test(b)}
        secs = {i for i, q in pts.items() if all(test(p) for p in q)}
        return ls, secs

    def check(what, test):
        nonlocal ok
        lp_, secp = region(gp, sp_, test)
        ll_, secl = region(gl, sl_, test)
        diff = [k for k in set(lp_) | set(ll_) if lp_.get(k) != ll_.get(k)]
        sdiff = [i for i in secp | secl if i not in secp or i not in secl or P["sector"][i] != L["sector"][i]]
        if diff or sdiff:
            ok = False
            res.append(f"{what.upper()} DIFFERS: {len(diff)} lines (e.g. {sorted(diff)[:2]}), {len(sdiff)} sectors")
        else:
            res.append(f"{what} identical: {len(lp_)} lines with both sides, {len(secp)} sectors with their flats")
    check("NOW's half", lambda p: p[1] < HALF)
    for name, boxes in UNTOUCHED.items():
        check(f"THEN, {name}", lambda p, bs=boxes: any(x1 <= p[0] <= x2 and y1 + OFF <= p[1] <= y2 + OFF
                                                       for x1, y1, x2, y2 in bs))

    # what the look changed THEN
    then_p = collections.Counter(f for a, b, props, f, k in gp if a[1] > HALF for f in (f, k) if f)
    then_l = collections.Counter(f for a, b, props, f, k in gl if a[1] > HALF for f in (f, k) if f)
    tex = lambda c: collections.Counter(dict(f).get(k) for f, n in c.items() for k in ("texturetop", "texturemiddle",
                                                                                         "texturebottom") for _ in range(n))
    looks = sorted(k for k in tex(then_l) if k and k.startswith('"AJJ'))
    sky = [dict(f).get("texturetop") for a, b, props, f, k in gl if dict(props).get("special") == "190"]
    res.append(f"THEN: {sum(then_l.values())} sides ({sum(then_p.values())} plain); the look's textures on them: "
               f"{len(looks)} ({', '.join(x.strip(chr(34)) for x in looks)}); the sky transfer's: {sky}")
    return ok, res


def main():
    a, b = maps(sys.argv[1]), maps(sys.argv[2])
    ok = True
    others = [n for n in a if n != "MAP22"]
    same = [n for n in others if a[n] == b.get(n)]
    if len(same) != len(others) or set(a) != set(b):
        ok = False
        print("OTHER MAPS DIFFER:", sorted(set(others) - set(same)), sorted(set(a) ^ set(b)))
    else:
        print(f"every other map the same, byte for byte: {len(others)}")
    pa, pb = lumps(a["MAP22"])["TEXTMAP"], lumps(b["MAP22"])["TEXTMAP"]
    good, res = compare(pa, pb)
    print("MAP22, the look against the plain level:")
    print("\n".join("    " + r for r in res))
    ok = ok and good
    print("all the same" if ok else "DIFFERENCES")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
