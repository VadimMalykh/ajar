"""The rooms on their side: pictures compared (PLAN.md, "The side lab, step 1: the box"): each pair a test mode names (a line
"AJARTEST pair <what> <view a> <view b>" in its log; the views are the screenshots in order, one each 70 tics) is
counted pixel by pixel, the way tools/lefthand_compare.py counts the mirror's.

    MAP=MAP22 MODE=19 tools/smoke.sh "$S/m2"    (MAP22 MODE 21 and MAP26 MODE 15 name pairs too)
    docker run --rm -u "$(id -u):$(id -g)" -v "$S/m2":/d -v "$PWD/tools":/t:ro ajar-pil python3 /t/onside_compare.py /d

A pixel differs when one of its channels differs by more than THRESHOLD (24 of 255). The rows of the HUD and of the
console's notices are left out (TOP and BOTTOM rows, 40 each by default: the same in both pictures anyway). Prints,
for each pair, the count, its share of the picture and the box it lies in; writes diff_<n>.png (a | b | where they
differ, red over b dimmed) into the folder."""
import glob
import os
import re
import sys

from PIL import Image, ImageChops

THRESHOLD = int(os.environ.get("THRESHOLD", "24"))
TOP = int(os.environ.get("TOP", "40"))
BOTTOM = int(os.environ.get("BOTTOM", "40"))
d = sys.argv[1]
shots = sorted(s for s in glob.glob(os.path.join(d, "*.png")) if os.path.basename(s).startswith("Screenshot"))
pairs = []
with open(os.path.join(d, "log.txt"), errors="replace") as f:
    for line in f:
        m = re.search(r"AJARTEST pair (.*) (\d+) (\d+)\s*$", line)
        if m:
            pairs.append((m.group(1), int(m.group(2)), int(m.group(3))))
if not pairs:
    sys.exit(f"no pairs named in {d}/log.txt")


def mask_of(a, b):
    diff = ImageChops.difference(a, b)
    r, g, bl = diff.split()
    m = ImageChops.lighter(ImageChops.lighter(r, g), bl).point(lambda v: 255 if v > THRESHOLD else 0)
    w, h = m.size
    m.paste(0, (0, 0, w, TOP))
    m.paste(0, (0, h - BOTTOM, w, h))
    return m


for n, (what, i, j) in enumerate(pairs):
    if max(i, j) >= len(shots):
        print(f"{what}: views {i} and {j}, but only {len(shots)} screenshots")
        continue
    a, b = (Image.open(shots[k]).convert("RGB") for k in (i, j))
    w, h = a.size
    m = mask_of(a, b)
    count = sum(1 for v in m.getdata() if v)
    total = w * (h - TOP - BOTTOM)
    print(f"{what} (views {i}, {j}): {count} pixels differ ({100 * count / total:.3f}%), box {m.getbbox()}")
    out = Image.new("RGB", (w * 3, h))
    out.paste(a, (0, 0))
    out.paste(b, (w, 0))
    dim = b.point(lambda v: v // 3)
    dim.paste(Image.new("RGB", (w, h), (255, 40, 40)), (0, 0), m)
    out.paste(dim, (2 * w, 0))
    out.resize((w * 3 // 2, h // 2)).save(os.path.join(d, f"diff_{n:02d}.png"))
