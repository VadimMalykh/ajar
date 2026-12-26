"""The paired pictures of tools/board28_pairs.sh (run by it in the ajar-pil image): <dir>/raw_MAPnn's screenshots ->
<dir>/pairs/<thing>_<n>_<map>.jpg (819 by 512), and a sheet a thing, MAP07 on the left, MAP28 beside it. The raw
screenshots go once they are converted."""
import os
import re
import shutil
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = sys.argv[1]
OUT = os.path.join(ROOT, "pairs")
WIDE, GAP, BAR, HEAD = 1568, 4, 26, 34
SHEETS = {
    "court": ("The court's west wall, the night of the 13th", [("map07", "MAP07"), ("map28", "MAP28")], [
        "from the hillside into the court", "inside the court, to its west wall", "from the foot of the steps",
        "from the top step, west", "from the top step, south-west"]),
    "knoll": ("The building behind the knoll", [("map07", "MAP07, the 13th"), ("map28", "MAP28, the 13th"), ("map28day", "MAP28 by day")], [
        "from the knoll, north-west", "from the hillside's west", "from the hillside's middle",
        "from the bridge's south end", "from the court"]),
}


def font(n):
    try:
        return ImageFont.truetype("/fonts/DejaVuSans.ttf", n)
    except OSError:
        return ImageFont.load_default()


for d in sorted(os.listdir(ROOT)):
    if not d.startswith("raw_"):
        continue
    name, n = None, 0
    for line in open(os.path.join(ROOT, d, "log.txt"), errors="replace"):
        m = re.search(r"AJARTEST info view \d+: pair (\S+) (\S+)", line)
        if m:
            name = m.group(1) + "_" + m.group(2)
        elif line.startswith("Captured ") and name:
            im = Image.open(os.path.join(ROOT, d, line.split()[1])).convert("RGB")
            if im.size != (819, 512):
                im = im.resize((819, 512), Image.LANCZOS)
            im.save(os.path.join(OUT, name + ".jpg"), quality=90)
            name, n = None, n + 1
    print(d, n, "pictures")
    if n:
        shutil.rmtree(os.path.join(ROOT, d))

bad = 0
for thing, (title, cols, spots) in SHEETS.items():
    w = (WIDE - GAP * (len(cols) + 1)) // len(cols)
    h = round(w * 512 / 819)
    sheet = Image.new("RGB", (WIDE, HEAD + len(spots) * (h + BAR + GAP)), (24, 24, 28))
    dr = ImageDraw.Draw(sheet)
    dr.text((GAP + 4, 6), title, font=font(20), fill=(255, 255, 255))
    for r, spot in enumerate(spots):
        for c, (key, label) in enumerate(cols):
            x, y = GAP + c * (w + GAP), HEAD + r * (h + BAR + GAP)
            dr.text((x + 4, y + 4), "%s   %d: %s" % (label, r + 1, spot), font=font(15), fill=(255, 220, 120))
            path = os.path.join(OUT, "%s_%d_%s.jpg" % (thing, r + 1, key))
            if os.path.exists(path):
                sheet.paste(Image.open(path).resize((w, h), Image.LANCZOS), (x, y + BAR))
            else:
                print("missing", path)
                bad = 1
    sheet.save(os.path.join(OUT, "sheet_%s.jpg" % thing), quality=90)
sys.exit(bad)
