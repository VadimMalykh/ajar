"""The pictures of the bus's doorways (tools/busdoor_shots.sh runs this in the ajar-pil image: Pillow).

    python3 tools/busdoor_shots.py <dir> <map>...
        the raw screenshots of MODE 61 (<dir>/raw/<map>/) -> <dir>/view_NN.jpg (819 by 512) and index.txt; ends with 1
        when a map's run did not reach its end
    python3 tools/busdoor_shots.py sheets <board dir> <sheets dir> <look>...
        a sheet a doorway, door_<map>_<n>.jpg: a column a look (<board dir>/l<look>/), the two views under each other
"""
import os
import re
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from board28_sheets import font, shots  # noqa: E402

LOOKS = {"0": "0 as it is", "1": "1 the bus's own door", "2": "2 dark well", "3": "3 the line's frame"}


def views(folder, maps):
    lines, bad = [], []
    for m in maps:
        raw = os.path.join(folder, "raw", m)
        log = os.path.join(raw, "log.txt")
        for name, png in shots(log):
            im = Image.open(os.path.join(raw, png)).convert("RGB")
            if im.size != (819, 512):
                im = im.resize((819, 512), Image.LANCZOS)
            lines.append(name)
            im.save(os.path.join(folder, "view_%02d.jpg" % len(lines)), quality=92)
        text = open(log, errors="replace").read()
        if "AJARTEST info views done" not in text or "NO LINE" in text:
            bad.append(m)
    with open(os.path.join(folder, "index.txt"), "w", encoding="utf-8") as f:
        f.writelines("%02d | %s\n" % (n, s) for n, s in enumerate(lines, 1))
    print("%s: %d views%s" % (folder, len(lines), "; NOT AT THE END: " + " ".join(bad) if bad else ""))
    return 1 if bad else 0


def sheets(board, out, looks):
    os.makedirs(out, exist_ok=True)
    names = [line.rstrip("\n").split(" | ", 1)[1] for line in open(os.path.join(board, "l" + looks[0], "index.txt"), encoding="utf-8")]
    count, w, h, gap, cap = {}, 819, 512, 6, 30
    f = font(20)
    for i in range(0, len(names), 2):
        m = names[i][:5]
        count[m] = count.get(m, 0) + 1
        sheet = Image.new("RGB", (len(looks) * (w + gap) - gap, 2 * (h + gap) + 2 * cap), (24, 24, 24))
        d = ImageDraw.Draw(sheet)
        d.text((8, 4), names[i].rsplit(", straight", 1)[0], font=f, fill=(250, 220, 120))
        for c, look in enumerate(looks):
            x = c * (w + gap)
            d.text((x + 8, cap + 4), LOOKS.get(look, look), font=f, fill=(240, 240, 240))
            for k in range(2):
                p = os.path.join(board, "l" + look, "view_%02d.jpg" % (i + k + 1))
                if os.path.exists(p):
                    sheet.paste(Image.open(p), (x, 2 * cap + k * (h + gap)))
        sheet.save(os.path.join(out, "door_%s_%d.jpg" % (m, count[m])), quality=88)
    print("%s: %d sheets" % (out, sum(count.values())))
    return 0


if __name__ == "__main__":
    if sys.argv[1] == "sheets":
        sys.exit(sheets(sys.argv[2], sys.argv[3], sys.argv[4:]))
    sys.exit(views(sys.argv[1], sys.argv[2:]))
