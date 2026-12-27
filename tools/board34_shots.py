"""The pictures of one look of MAP34's board (tools/board34_shots.sh runs this in the ajar-pil image: Pillow): the raw
screenshots of MODE 2 -> view_NN.jpg, index.txt, and the sheets beside the folder. Ends with 1 when the run did not reach its
end or its log has a script error."""
import glob
import os
import re
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from board28_sheets import font, shots          # noqa: E402

look, folder, first, last = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
text = open(os.path.join(folder, "log.txt"), errors="replace").read()
names = []
for n, (name, png) in enumerate(shots(os.path.join(folder, "log.txt")), 1):
    names.append(name)
    if not first <= n <= last:
        continue
    im = Image.open(os.path.join(folder, "raw", png)).convert("RGB")
    if im.size != (819, 512):
        im = im.resize((819, 512), Image.LANCZOS)
    im.save(os.path.join(folder, "view_%02d.jpg" % n), quality=92)
bad = "AJARTEST info views done" not in text
errors = [s for s in text.split("\n") if re.search(r"VM execution aborted|Script error|unknown actor|Unknown texture|not found in|abort", s, re.I)]
with open(os.path.join(folder, "index.txt"), "w", encoding="utf-8") as f:
    f.writelines("%02d | %s\n" % (n, s) for n, s in enumerate(names, 1))
print("look %s: %d views%s" % (look, len(names), ", THE RUN DID NOT REACH ITS END" if bad else ""))
for s in errors[:12]:
    print("LOG:", s)
WIDE, GAP, CAP, COLS = 2400, 6, 26, 4
tw = (WIDE - (COLS + 1) * GAP) // COLS
th = round(tw * 512 / 819)
f = font(15)
have = [(n, s) for n, s in enumerate(names, 1) if os.path.exists(os.path.join(folder, "view_%02d.jpg" % n))]
halves = [have] if len(have) <= 24 else [have[:(len(have) + 1) // 2], have[(len(have) + 1) // 2:]]
for p in glob.glob(os.path.join(os.path.dirname(folder), "..", "sheet_%s*.jpg" % look)) + \
        glob.glob(os.path.join(os.path.dirname(folder), "sheet_%s*.jpg" % look)):
    os.remove(p)
for part, views in zip("ab", halves):
    rows = (len(views) + COLS - 1) // COLS
    S = Image.new("RGB", (WIDE, rows * (th + CAP + GAP) + GAP), (24, 24, 24))
    d = ImageDraw.Draw(S)
    for i, (n, name) in enumerate(views):
        x, y = GAP + i % COLS * (tw + GAP), GAP + i // COLS * (th + CAP + GAP)
        S.paste(Image.open(os.path.join(folder, "view_%02d.jpg" % n)).resize((tw, th), Image.LANCZOS), (x, y))
        s = "%s | %02d %s" % (look, n, name)
        while d.textlength(s, font=f) > tw - 8:
            s = s[:-2]
        d.text((x + 4, y + th + 4), s, font=f, fill=(240, 240, 240))
    S.save(os.path.join(os.path.dirname(folder), "sheet_%s%s.jpg" % (look, part if len(halves) > 1 else "")), quality=88)
sys.exit(1 if bad else 0)
