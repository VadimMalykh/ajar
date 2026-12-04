"""MAP25's AFTER look against AFTER as built: nothing moved, NOW and THEN untouched (tools/look25_after.py; the model is
tools/look25_compare.py).

    python3 tools/look25_after_compare.py build/before.pk3 build/a1.pk3                 (ajar.pk3's MAP25)
    python3 tools/look25_after_compare.py build/classic-before.pk3 build/classic-1.pk3  (the classic MAP25)

1. Every map but MAP25 is the same, byte for byte, in the two packages.
2. MAP25 with AFTER's look against the one without:
   - things: the plain level's, in order, but for Doom's decorations AFTER the look took away (20234, AFTER, always
     shown); after them only things AFTER of AjarDecorAfter25 (20252) or Doom's decorations (20234, args (kind, 0)),
     with no tid and no special;
   - sectors: as many; NOW's and THEN's the same, every field; AFTER's the same but for their flats (a ceiling may go
     to F_SKY1, its height as it was), light, sector colour (color_*), fog (fadecolor, fogdensity) and the sky's tag
     added in moreids; no lightcolor anywhere; every difference counted by kind;
   - lines: the same once the pieces a look cut out of a line AFTER are joined again (flags, special, arguments, id,
     sides' sectors), but one line AFTER that has the sky transfer (190, the sky's tag, 255) added;
   - sides: NOW's and THEN's every part the same (texture and offsets); AFTER's the same but their textures and
     offsets (counted by what they became); every other field of a side the same.
"""
import collections
import sys

from dogs_compare import lumps, maps, parse

MAP = "MAP25"
AFTER_X = -3168
SKY_TAG = "2590"
DECOR_AFTER = "20252"
DOOM_DECOR = "20234"
SKY = "F_SKY1"
SECTOR_AFTER = ("texturefloor", "textureceiling", "lightlevel", "color_floor", "color_ceiling", "color_walltop",
                "color_wallbottom", "color_sprites", "fadecolor", "fogdensity", "moreids")
PARTS = (("top", "texturetop"), ("mid", "texturemiddle"), ("bottom", "texturebottom"))
LINE_GEOM = {"v1", "v2", "sidefront", "sideback"}


def verts(m):
    return [(float(v["x"]), float(v["y"])) for v in m["vertex"]]


def sector_after(m):
    """Each sector's time by its lines: AFTER if every vertex of it is west of AFTER_X."""
    V = verts(m)
    xs = collections.defaultdict(list)
    for ld in m["linedef"]:
        for k in ("sidefront", "sideback"):
            if k in ld:
                s = int(m["sidedef"][int(ld[k])]["sector"])
                xs[s] += [V[int(ld["v1"])][0], V[int(ld["v2"])][0]]
    return {s: max(v) < AFTER_X for s, v in xs.items()}


def kind_of(name):
    n = name.strip('"')
    if n.startswith("AJ0X") or n in ("AJ0MC", "AJ0B4", "AJ0DS", "AJ0DT", "AJ0DU", "AJ0HK"):
        return "the machine dead"
    if n.startswith(("AJ0T", "AJ0BOLT", "AJ0FRAME")) or n in ("AJ0XA2", "AJ0XF2"):
        return "doors' third age"
    if n.startswith("AJ0"):
        return "the base's own"
    if n.startswith("AJ"):
        return "Ajar's (a look's)"
    if n == SKY:
        return "sky"
    return "the IWAD's"


def compare(plain, look):
    P, L = parse(plain), parse(look)
    res, ok = [], True
    VP, VL = verts(P), verts(L)
    # --- things
    x_of = lambda t: float(t["x"])
    removed = [t for t in P["thing"] if t["type"] == DOOM_DECOR and x_of(t) < AFTER_X and t.get("arg1", "0") == "0"]
    keep = list(P["thing"])
    lt = L["thing"]
    k, j, gone = 0, 0, collections.Counter()
    out = []
    while k < len(keep):
        if j < len(lt) and lt[j] == keep[k]:
            out.append(keep[k]); k += 1; j += 1
        elif keep[k] in removed:
            gone[keep[k].get("arg0", "0")] += 1; k += 1
        else:
            break
    extra = lt[j:]
    bad_extra = [t for t in extra if t["type"] not in (DECOR_AFTER, DOOM_DECOR) or "id" in t or "special" in t
                 or x_of(t) >= AFTER_X or (t["type"] == DOOM_DECOR and t.get("arg1", "0") != "0")]
    if k != len(keep) or bad_extra:
        ok = False
        res.append(f"THINGS DIFFER: {k} of the plain level's {len(keep)} matched in order; {len(bad_extra)} added that "
                   f"are not AFTER's decor")
    else:
        add = collections.Counter((t["type"], t.get("arg1", "0")) for t in extra)
        res.append(f"things the same: {len(out)} of {len(keep)}, {sum(gone.values())} of Doom's decorations AFTER "
                   f"taken away (by kind: {dict(gone)}); {len(extra)} added AFTER (type, arg1: {dict(sorted(add.items()))})")
    # --- sectors
    when = sector_after(P)
    if len(P["sector"]) != len(L["sector"]):
        ok = False
        res.append(f"SECTOR COUNT DIFFERS: {len(P['sector'])}, {len(L['sector'])}")
    else:
        kinds, bad = collections.Counter(), []
        for i, (a, b) in enumerate(zip(P["sector"], L["sector"])):
            if a == b:
                continue
            if not when.get(i):
                bad.append((i, "NOW or THEN"))
                continue
            keys = set(a) | set(b)
            other = [x for x in keys if x not in SECTOR_AFTER and a.get(x) != b.get(x)]
            if other:
                bad.append((i, other))
                continue
            for x in sorted(keys):
                if a.get(x) == b.get(x):
                    continue
                if x == "textureceiling":
                    kinds["ceiling to the sky" if b[x].strip('"') == SKY else "ceiling flat"] += 1
                elif x == "moreids":
                    ids = b[x].strip('"').split()
                    if ids[-1:] != [SKY_TAG] or ids[:-1] != a.get(x, '""').strip('"').split():
                        bad.append((i, "moreids " + b[x]))
                    kinds["sky's tag added"] += 1
                elif x.startswith("color_"):
                    kinds["colour"] += x == "color_floor"
                else:
                    kinds[{"texturefloor": "floor flat", "lightlevel": "light"}.get(x, x)] += 1
        if any("lightcolor" in s for s in L["sector"]):
            bad.append(("lightcolor", "used"))
        if bad:
            ok = False
            res.append(f"SECTORS DIFFER: {len(bad)} not as allowed, e.g. {bad[:3]}")
        else:
            res.append(f"sectors: {len(P['sector'])}, NOW and THEN the same, {sum(when.values())} AFTER; AFTER's "
                       f"changes by kind: {dict(sorted(kinds.items()))}")
    # --- lines
    sky_lines = []

    def lines(m, V, drop):
        o = []
        for ld in m["linedef"]:
            a, b = V[int(ld["v1"])], V[int(ld["v2"])]
            fs = m["sidedef"][int(ld["sidefront"])]["sector"]
            bs = m["sidedef"][int(ld["sideback"])]["sector"] if "sideback" in ld else None
            props = {x: v for x, v in ld.items() if x not in LINE_GEOM}
            if drop and props.get("special") == "190" and props.get("arg0") == SKY_TAG:
                sky_lines.append((a, b))
                for x in ("special", "arg0", "arg1"):
                    props.pop(x, None)
            o.append((a, b, fs, bs, tuple(sorted(props.items()))))
        return o
    lp, ll = lines(P, VP, False), lines(L, VL, True)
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
            if len(cover) > 1 and max(a[0], b[0]) >= AFTER_X:
                bad.append(("cut NOW or THEN", a, b))
    if bad or used != len(ll) or len(sky_lines) > 1 or any(max(a[0], b[0]) >= AFTER_X for a, b in sky_lines):
        ok = False
        res.append(f"LINES DIFFER: {len(bad)} plain lines not matched (e.g. {bad[:3]}); {used} of {len(ll)} on plain "
                   f"lines; sky lines {sky_lines}")
    else:
        res.append(f"lines the same once joined: {len(lp)} plain, {len(ll)} with the look ({split} cut AFTER, "
                   f"{len(ll) - len(lp)} pieces more); the sky transfer on {len(sky_lines)} line AFTER {sky_lines}")
    # --- sides
    plain = collections.defaultdict(list)
    for ld in P["linedef"]:
        plain[(P["sidedef"][int(ld["sidefront"])]["sector"],
               P["sidedef"][int(ld["sideback"])]["sector"] if "sideback" in ld else None)].append(ld)
    count, became, bad = collections.Counter(), collections.Counter(), []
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
        after = max(a[0], b[0]) < AFTER_X
        for k, dist in (("sidefront", from_v1), ("sideback", from_v2)):
            if k not in ld:
                continue
            sl, sp = L["sidedef"][int(ld[k])], P["sidedef"][int(pl[k])]
            rest = lambda s: {x: v for x, v in s.items() if not x.startswith(("texture", "offset"))}
            if rest(sl) != rest(sp):
                bad.append(f"{a}-{b} {k}: {rest(sp)} became {rest(sl)}")
            for part, key in PARTS:
                tl, tp = sl.get(key, '"-"'), sp.get(key, '"-"')
                ox = lambda s: float(s.get("offsetx", 0)) + float(s.get("offsetx_" + part, 0))
                oy = lambda s: float(s.get("offsety", 0)) + float(s.get("offsety_" + part, 0))
                same_off = abs(ox(sl) - ox(sp) - dist) < 1e-3 and oy(sl) == oy(sp)
                if tl == tp and (tl == '"-"' or same_off):
                    count["the same"] += 1
                    continue
                if not after:
                    bad.append(f"{a}-{b} {k} {part}: NOW or THEN {tp} became {tl}")
                    continue
                if tl == tp:
                    count["AFTER, offsets only"] += 1
                else:
                    became[kind_of(tl)] += 1
    if bad:
        ok = False
        res.append(f"SIDES: {len(bad)} not as allowed, e.g. {bad[:4]}")
    else:
        res.append(f"sides: {count['the same']} parts the same, {count['AFTER, offsets only']} AFTER with other "
                   f"offsets only; AFTER's parts that became another texture, by what they became: "
                   f"{dict(sorted(became.items()))}")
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
    if a.get(MAP) == b.get(MAP):
        print(f"{MAP} the same, byte for byte")
    else:
        good, res = compare(lumps(a[MAP])["TEXTMAP"], lumps(b[MAP])["TEXTMAP"])
        print(f"{MAP}, AFTER's look against AFTER as built:")
        print("\n".join("    " + r for r in res))
        ok = ok and good
    print("all as allowed" if ok else "DIFFERENCES")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
