"""The pictures of MAP28's look board (tools/board28_sheets.sh runs this in the ajar-pil image: Pillow).

    python3 board28_sheets.py views <mode> <raw dir> <out dir>
        the raw screenshots -> out/view_NNN.jpg (819 by 512: the engine shoots at that size and the cfg writes no
        text on it, so nothing is cropped), the log beside them; says how many there are, how many there should be
        and the run's end line, and ends with 1 when the numbers differ or the run did not reach its end
    python3 board28_sheets.py sheets <views dir> <sheets dir>
        sheet_NN.jpg and index.txt

A view's name is the tour's own (the log's "view N: ..." before the shot). Its time is read from the tour's code: the
camera's y is NOW's, with 4096 (OFF, T) on the 13th and 8192 (SY) on the 15th; MODE 29's names begin with the day.
"""
import glob
import os
import re
import sys

from PIL import Image, ImageDraw, ImageFont

# mode: the views it has, the tour's file; in the sheets' order
MODES = {6: (27, "map28test.zs"), 29: (34, "map28test.zs"), 8: (130, "map28hilltest.zs"),
         11: (52, "map28depottest.zs"), 12: (64, "map28depottest.zs"), 17: (53, "map28dresstest.zs"),
         28: (57, "map28dressbtest.zs")}
WIDE, COLS, ROWS, GAP, CAPTION = 1568, 4, 4, 4, 50
BACK = {"AFTER": (90, 60, 110), "NOW": (40, 90, 50), "13th": (40, 60, 120), "15th": (125, 70, 25), "?": (120, 0, 0)}


def shots(log):
    """The (name, file) of each view of a run, in order, so that view_NNN is the log's "view NNN - 1". A shot with no
    new view before it is left out, and the cfgs of four modes have such: MODE 12 65 shots for 64 views and MODE 28 60
    for 57 (one before the first view, MODE 28 two while the hoist runs), MODE 17 54 for 53 and MODE 29 35 for 34 (the
    last view again)."""
    out, name = [], None
    for line in open(log, errors="replace"):
        m = re.search(r"AJARTEST info view \d+(?: @\d+)?: (.*)", line)
        if m:
            name = m.group(1).strip()
        elif line.startswith("Captured ") and name:
            out.append((name, line.split()[1]))
            name = None
    return out


def times(mode):
    """The tour's view names -> the time the camera stands in."""
    out = {}
    for line in open(os.path.join("src/zscript", MODES[mode][1]), encoding="utf-8"):
        for m in re.finditer(r'(?:View\(mo, |viewN\+\+, )"([^"]+)"', line):
            code = re.sub(r'"[^"]*"', '""', line)
            code = re.sub(r"//.*", "", code)
            if "AFTER" in m.group(1):
                t = "AFTER"
            elif re.search(r"\bSY\b", code):
                t = "15th"
            elif re.search(r"\b(OFF|T)\b|\bS\(|\bThr\(", code):
                t = "13th"
            else:
                t = "NOW"
            out[m.group(1)] = t
    return out


def views(mode, raw, out):
    log = os.path.join(raw, "log.txt")
    text = open(log, errors="replace").read()
    n = 0
    for n, (_, png) in enumerate(shots(log), 1):
        im = Image.open(os.path.join(raw, png)).convert("RGB")
        if im.size != (819, 512):
            im = im.resize((819, 512), Image.LANCZOS)
        im.save(os.path.join(out, "view_%03d.jpg" % n), quality=90)
    with open(os.path.join(out, "log.txt"), "w") as f:
        f.write(text)
    end = re.findall(r"AJARTEST (?:info .*views done|\w+=1 checks=.*)", text)
    files = len(glob.glob(os.path.join(raw, "*.png")))
    want = MODES[mode][0]
    print("MODE %d: %d views of %d (%d files), end: %s" % (mode, n, want, files, "; ".join(end) or "no line of it" + (" (its tour writes none)" if mode == 17 else "")))
    return 0 if n == want and (end or mode == 17) else 1


def font(size):
    try:
        return ImageFont.truetype("/fonts/DejaVuSansCondensed.ttf", size)
    except OSError:
        return ImageFont.load_default(size)


def wrap(d, text, f, width, lines):
    out, cur = [], ""
    for w in text.split():
        if cur and d.textlength(cur + " " + w, font=f) > width:
            out.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    out.append(cur)
    if len(out) > lines:
        out = out[:lines]
        while d.textlength(out[-1] + "...", font=f) > width:
            out[-1] = out[-1][:-1]
        out[-1] += "..."
    return out


def sheets(src, dst):
    os.makedirs(dst, exist_ok=True)
    for p in glob.glob(os.path.join(dst, "sheet_*.jpg")):
        os.remove(p)
    cells = []
    for mode in MODES:
        folder = os.path.join(src, "m%d" % mode)
        if os.path.exists(os.path.join(folder, "log.txt")):
            when = times(mode)
            for n, (name, _) in enumerate(shots(os.path.join(folder, "log.txt")), 1):
                day = re.match(r"the (1[35]th): ", name) if mode == 29 else None
                word = re.search(r"\b(THEN|NOW)\b", name)          # (a name the code puts together: the time it says)
                t = day.group(1) if day else when.get(name) or ({"THEN": "13th", "NOW": "NOW"}[word.group(1)] if word else "?")
                cells.append((mode, n, t, name, os.path.join(folder, "view_%03d.jpg" % n)))
    tw = (WIDE - GAP * (COLS + 1)) // COLS
    th = round(tw * 512 / 819)
    bold, small = font(17), font(14)
    index = []
    for s in range(0, len(cells), COLS * ROWS):
        no = s // (COLS * ROWS) + 1
        page = cells[s:s + COLS * ROWS]
        rows = (len(page) + COLS - 1) // COLS
        S = Image.new("RGB", (WIDE, rows * (th + CAPTION + GAP) + GAP), (24, 24, 24))
        d = ImageDraw.Draw(S)
        for k, (mode, n, t, name, path) in enumerate(page):
            x, y = GAP + (k % COLS) * (tw + GAP), GAP + (k // COLS) * (th + CAPTION + GAP)
            S.paste(Image.open(path).resize((tw, th), Image.LANCZOS), (x, y))
            y += th
            d.rectangle((x, y, x + tw - 1, y + CAPTION - 1), fill=BACK[t])
            d.text((x + 4, y + 4), "m%d v%03d" % (mode, n), font=bold, fill=(255, 240, 120))
            d.text((x + 4, y + 26), t, font=bold, fill=(255, 255, 255))
            for j, line in enumerate(wrap(d, name, small, tw - 100, 3)):
                d.text((x + 94, y + 1 + j * 16), line, font=small, fill=(235, 235, 235))
            index.append("m%-2d v%03d | %-5s | %s | sheet_%02d" % (mode, n, t, name, no))
        S.save(os.path.join(dst, "sheet_%02d.jpg" % no), quality=88)
    with open(os.path.join(dst, "index.txt"), "w", encoding="utf-8") as f:
        f.write("mode, view (its number in its mode, from 1: the log's own + 1) | the time the camera stands in | the tour's name of the view | sheet\n")
        f.write("(13th: THEN, 40 years back, by night; 15th: the day of the experiment; NOW; AFTER: the start)\n")
        f.write("\n".join(index) + "\n")
    print("%d views on %d sheets; no time read: %d" % (len(cells), (len(cells) + 15) // 16, sum(c[2] == "?" for c in cells)))


if __name__ == "__main__":
    if sys.argv[1] == "views":
        sys.exit(views(int(sys.argv[2]), sys.argv[3], sys.argv[4]))
    sheets(sys.argv[2], sys.argv[3])
