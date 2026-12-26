"""The pictures of one look of MAP28's board (tools/board28_shots.sh runs this in the ajar-pil image: Pillow): the raw
screenshots of MODE 18 -> view_NN.jpg, sheet_<group>.jpg, index.txt. Ends with 1 when the run did not reach its end."""
import glob
import os
import re
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from board28_sheets import BACK, font, shots, wrap  # noqa: E402

look, folder = sys.argv[1:]
log = os.path.join(folder, "raw", "log.txt")
bad = 0
if os.path.exists(log):
    names = []
    for n, (name, png) in enumerate(shots(log), 1):
        im = Image.open(os.path.join(folder, "raw", png)).convert("RGB")
        if im.size != (819, 512):
            im = im.resize((819, 512), Image.LANCZOS)
        im.save(os.path.join(folder, "view_%02d.jpg" % n), quality=92)
        names.append(name)
    text = open(log, errors="replace").read()
    bad = "AJARTEST info views done" not in text
    with open(os.path.join(folder, "index.txt"), "w", encoding="utf-8") as f:
        f.writelines("%02d | %s\n" % (n, s) for n, s in enumerate(names, 1))
    print("look %s: %d views%s" % (look, len(names), ", THE RUN DID NOT REACH ITS END" if bad else ""))
views = [line.rstrip("\n").split(" | ", 1) for line in open(os.path.join(folder, "index.txt"), encoding="utf-8")]
groups = {}
for n, name in views:
    group, when, k = re.match(r"(\w+) (THEN|NOW) (\d+)", name).groups()
    groups.setdefault(group, []).append((int(k), when != "THEN", n, name))
for p in glob.glob(os.path.join(folder, "sheet_*.jpg")):
    os.remove(p)
WIDE, GAP, CAP = 1568, 6, 28
tw = (WIDE - 3 * GAP) // 2
th = round(tw * 512 / 819)
f = font(16)
for group, rows in groups.items():
    both = len({r[1] for r in rows}) == 2
    cells, row, col = [], -1, 1
    for k, now, n, name in sorted(rows):
        if not both:
            row, col = (row + 1, 0) if col else (row, 1)
        else:                                                    # (THEN on the left, NOW on the right, a spot a row)
            if not now or not cells or cells[-1][4] != k:
                row += 1
            col = int(now)
        cells.append((row, col, n, name, k))
    S = Image.new("RGB", (WIDE, (row + 1) * (th + CAP + GAP) + GAP), (24, 24, 24))
    d = ImageDraw.Draw(S)
    for r, c, n, name, _ in cells:
        x, y = GAP + c * (tw + GAP), GAP + r * (th + CAP + GAP)
        S.paste(Image.open(os.path.join(folder, "view_%s.jpg" % n)).resize((tw, th), Image.LANCZOS), (x, y))
        d.rectangle((x, y + th, x + tw - 1, y + th + CAP - 1), fill=BACK["13th" if " THEN " in name else "NOW"])
        d.text((x + 6, y + th + 4), wrap(d, "look %s | %s | %s" % (look, n, name), f, tw - 12, 1)[0], font=f, fill=(240, 240, 240))
    S.save(os.path.join(folder, "sheet_%s.jpg" % group), quality=88)
sys.exit(1 if bad else 0)
