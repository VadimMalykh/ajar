"""The fought walk's tables out of its logs (tools/fought.sh; src/zscript/foughtwalk.zs writes the FOUGHT lines):
python3 tools/foughttable.py <out>, <out>/run1 .. runN each with a log.txt. Writes runN/fights.txt and <out>/fights.txt: in the
second first what the runs have in common (the areas lost in every run, then those where a weapon ran dry in every run), then
the runs area by area, each run's rows, and last place by place (a place is a step of the walk, an area a part of the map)."""
import collections
import glob
import os
import re
import sys

HEAD = ["#", "place", "at", "tic", "tics", "health", "armour", "sh", "bu", "ro", "ce", "killed", "left alive", "hurt by", "flags", "area", "still sh/bu/ro/ce, can fire"]
FLAG = re.compile(r"[A-Z]+(?:\([^)]*\))?")


def table(rows):
    w = [max(len(r[i]) for r in rows) for i in range(len(rows[0]))]
    return ["  ".join(c.ljust(n) for c, n in zip(r, w)).rstrip() for r in rows]


def run(path):
    rows, notes, ends, failed = [], [], [], []
    for l in open(path, errors="replace"):
        l = l.rstrip("\n")
        if l.startswith("FOUGHT|"):
            rows.append((l.split("|")[1:] + [""] * 17)[:17])
        elif l.startswith("FOUGHTNOTE"):
            notes.append(l[11:])
        elif l.startswith("Captured ") and notes:      # (the picture the last note asked for)
            notes[-1] += f"  [{l[9:]}]"
        elif l.startswith(("FOUGHTSTART", "FOUGHTEND")):
            ends.append(l.split(" ", 1)[1])
        elif re.match(r"AJARTEST (?!t=)\w+=0( |$)", l):
            failed.append(l[9:])
    out = ends[:1] + [""] + (table([HEAD] + rows) if rows else ["no fight"]) + [""] + ends[1:]
    if notes:
        out += ["", "Notes:"] + ["  " + n for n in notes]
    if failed:
        out += ["", "The walk's own checks that failed:"] + ["  " + f for f in failed]
    return rows, out


def flag(row, name):
    """what the row's flag `name` says in its brackets; "" when it has none; None when the row does not have the flag"""
    for f in FLAG.findall(row[14]):
        if f.split("(")[0] == name:
            return f[len(name) + 1:-1]
    return None


def tally(words):
    return ", ".join(f"{n} {w}" if n > 1 else w for w, n in collections.Counter(words).most_common())


def least(rows):
    return min(int(re.search(r"\((-?\d+)\)", r[5]).group(1)) for r in rows)


def together(runs):
    """what tells a thin fight from a lost one, over all the runs"""
    out = []
    head = [["run", "fights", "deaths", "with 1 in sight", "2 or 3", "more", "nobody", "rows a weapon ran dry in", "nothing left to fire"]]
    for i, rows in enumerate(runs):
        n = [int((re.search(r"in sight (\d+)", d) or [0, 0])[1]) for d in (flag(r, "DIED") for r in rows) if d is not None]
        head.append([str(v) for v in (i + 1, len(rows), len(n), n.count(1), sum(k in (2, 3) for k in n), sum(k > 3 for k in n), n.count(0),
                                      sum(flag(r, "DRY") is not None for r in rows), sum(flag(r, "NOTHING") is not None for r in rows))])
    out += table(head)
    areas = []
    for rows in runs:
        areas += [r[15] for r in rows]
    areas = list(dict.fromkeys(areas))
    of = {a: [[r for r in rows if r[15] == a] for rows in runs] for a in areas}
    died = {a: [[flag(r, "DIED") for r in rows if flag(r, "DIED") is not None] for rows in of[a]] for a in areas}
    dry = {a: [[r for r in rows if flag(r, "DRY") is not None or flag(r, "NOTHING") is not None] for rows in of[a]] for a in areas}

    def lost(a):
        out.append(f"  {a}: {' + '.join(str(len(d)) for d in died[a])} deaths")
        for i, d in enumerate(died[a]):
            out.extend(f"      run {i + 1}: {w}" for w in d)
    def ran(a):
        out.append(f"  {a}: {' + '.join(str(len(d)) for d in dry[a])} fights")
        for i, d in enumerate(dry[a]):
            out.extend(f"      run {i + 1}: {flag(r, 'DRY') or '-'}{'; NOTHING left to fire' if flag(r, 'NOTHING') is not None else ''}; had then {r[16]}" for r in d)
    for title, per, say in (("Lost in every run:", died, lost), ("A weapon ran dry in every run:", dry, ran)):
        out += ["", title]
        every = [a for a in areas if all(per[a])]
        for a in sorted(every, key=lambda a: -sum(map(len, per[a]))):
            say(a)
        if not every:
            out.append("  none")
    for title, per in (("Lost in some runs only:", died), ("A weapon ran dry in some runs only:", dry)):
        some = [a for a in areas if any(per[a]) and not all(per[a])]
        out += ["", title + " " + ("; ".join(f"{a} ({' + '.join(str(len(d)) for d in per[a])})" for a in some) or "none")]
    out += ["", "Area by area, each run's fights, deaths, least health, shells/bullets/rockets/cells spent:"]
    comp = [["area"] + [f"run {i + 1}" for i in range(len(runs))] + ["killed by"]]
    for a in areas:
        line = [a]
        for i, rows in enumerate(of[a]):
            line.append("none" if not rows else f"{len(rows)}f" + (f" d{len(died[a][i])}" if died[a][i] else f", {least(rows)}")
                        + ", " + "/".join(str(sum(int(r[k]) for r in rows)) for k in (7, 8, 9, 10)))
        comp.append(line + [tally([d.split(";")[0] for ds in died[a] for d in ds])])
    return out + table(comp)


def main(root):
    paths = sorted(glob.glob(os.path.join(root, "run*", "log.txt")), key=lambda p: int(re.search(r"run(\d+)", p).group(1)))
    runs, text = [], []
    for p in paths:
        rows, out = run(p)
        open(os.path.join(os.path.dirname(p), "fights.txt"), "w").write("\n".join(out) + "\n")
        runs.append(rows)
        text += [f"=== {os.path.basename(os.path.dirname(p))} ==="] + out + [""]
    # place by place: the least health in it, how many killed, the flags, each run's
    places = []
    for rows in runs:
        for r in rows:
            if r[1] not in places:
                places.append(r[1])
    if any(runs):
        text = ["=== the runs together ==="] + together(runs) + [""] + text
    places.sort(key=lambda s: int(re.search(r"\d+", s).group(0)) if re.search(r"\d+", s) else 0)
    comp = [["place"] + [f"run {i + 1}: least health, ammunition sh/bu/ro/ce, flags" for i in range(len(runs))]]
    for pl in places:
        line = [pl]
        for rows in runs:
            mine = [r for r in rows if r[1] == pl]
            if not mine:
                line.append("no fight")
                continue
            am = "/".join(str(sum(int(r[k]) for r in mine)) for k in (7, 8, 9, 10))
            fl = "".join(sorted({f.split("(")[0][:4] + " " for r in mine for f in FLAG.findall(r[14])}))
            died = sum(flag(r, "DIED") is not None for r in mine)
            line.append(f"{least(mine):3d}  {am}  {fl.strip()}{f' x{died}' if died > 1 else ''}")
        comp.append(line)
    text += ["=== the runs, place by place ==="] + (table(comp) if places else ["no fight"])
    open(os.path.join(root, "fights.txt"), "w").write("\n".join(text) + "\n")
    print("\n".join(text[:text.index("=== run1 ===") if "=== run1 ===" in text else 0]))
    print("written:", "fights.txt, run*/fights.txt")


main(sys.argv[1])
