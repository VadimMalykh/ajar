"""The fought walk's tables out of its logs (tools/fought.sh; src/zscript/foughtwalk.zs writes the FOUGHT lines):
python3 tools/foughttable.py <out>, <out>/run1 .. runN each with a log.txt. Writes runN/fights.txt and <out>/fights.txt."""
import glob
import os
import re
import sys

HEAD = ["#", "place", "at", "tic", "tics", "health", "armour", "sh", "bu", "ro", "ce", "killed", "left alive", "hurt by", "flags"]


def table(rows):
    w = [max(len(r[i]) for r in rows) for i in range(len(rows[0]))]
    return ["  ".join(c.ljust(n) for c, n in zip(r, w)).rstrip() for r in rows]


def run(path):
    rows, notes, ends, failed = [], [], [], []
    for l in open(path, errors="replace"):
        l = l.rstrip("\n")
        if l.startswith("FOUGHT|"):
            rows.append((l.split("|")[1:] + [""] * 15)[:15])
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
    places.sort(key=lambda s: int(re.search(r"\d+", s).group(0)) if re.search(r"\d+", s) else 0)
    comp = [["place"] + [f"run {i + 1}: least health, ammunition sh/bu/ro/ce, flags" for i in range(len(runs))]]
    for pl in places:
        line = [pl]
        for rows in runs:
            mine = [r for r in rows if r[1] == pl]
            if not mine:
                line.append("no fight")
                continue
            least = min(int(re.search(r"\((-?\d+)\)", r[5]).group(1)) for r in mine)
            am = "/".join(str(sum(int(r[k]) for r in mine)) for k in (7, 8, 9, 10))
            fl = "".join(sorted({f.split("(")[0][:4] + " " for r in mine for f in re.findall(r"[A-Z]+(?:\([^)]*\))?", r[14])}))
            died = sum("DIED" in r[14] for r in mine)
            line.append(f"{least:3d}  {am}  {fl.strip()}{f' x{died}' if died > 1 else ''}")
        comp.append(line)
    text += ["=== the runs, place by place ==="] + (table(comp) if places else ["no fight"])
    open(os.path.join(root, "fights.txt"), "w").write("\n".join(text) + "\n")
    print("\n".join(text[-len(comp) - 1:]))
    print("written:", "fights.txt, run*/fights.txt")


main(sys.argv[1])
