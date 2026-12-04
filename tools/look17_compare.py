"""MAP17's and MAP18's looks against the built level: nothing but textures (tools/look17.py).

    python3 tools/look17_compare.py same build/base.pk3 build/unset.pk3 [entry ...]
        every entry of the two packages the same, byte for byte, but the entries named (the tours' zscript)
    python3 tools/look17_compare.py look build/plain.pk3 build/look1.pk3
        every entry the same but MAP17's and MAP18's maps, the looks' own new textures and flats (AJ17*.png) and,
        when the regulator room is dressed, animdefs.txt (its lever's switch, added at the end); in MAP17 and
        MAP18 (tools/look24_compare.py's rule) the things, the sectors (count, heights, light, tags, specials) and
        the line specials the same, the lines the same once the pieces a picture cut out of a line are joined
        (every flag, special, argument and side's sector but dontpegtop, which the look sets on walls over a
        lower ceiling: counted)
Prints one line per finding and "OK" or "DIFFERENT" last; exits 1 when different.
"""
import sys
import zipfile

import re

from dogs_compare import lumps, maps
from look24_compare import compare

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
            for r in res:
                print(f"{name}: {r}")
            ok &= good
    print("OK" if ok else "DIFFERENT")
    sys.exit(0 if ok else 1)


main()
