"""MAP27, The Chasm's door: the Institute's tests of it, the board (tools/eve27.py doortests, AJAR_DOORTEST27; PLAN.md,
"MAP27: the door's tests, the board (built 2026-12-06)"). tools/board27_shots.sh takes the photographs (PAGE=this file:
`shots` keeps views 104 to 122 of MAP=MAP27 MODE=9).

    python3 board27d_page.py artpng <dir>            (ajar-tools: the things' pictures and the gauges' patch as PNGs)
    python3 board27d_page.py art <dir> <board>       (ajar-pil, the IWAD at /iwad/doom2.wad: <board>/art/*.png, each 4
                                                     times its size, nearest neighbour; the gauges on id's BIGDOOR3)
    python3 board27d_page.py shots <raw dir> <out dir>
        raw's screenshots of MODE 9 (view n the n-th) -> out/view_NNN.jpg for VIEWS, the test's text lines (40 px)
        cropped off the top, 819 wide; every raw PNG deleted
    python3 board27d_page.py page <board>
        <board>/index.html from <board>/off, <board>/log1, <board>/log2 (view_NNN.jpg each) and <board>/art: a row a
        camera, "as it is" beside "with" (and the log's second text beside its first); the log's texts in full; three
        picks; the picks as one line at the foot. Self-contained: relative paths, nothing from outside
    python3 board27d_page.py sheet <board> <out.jpg>
        one contact sheet of the same rows
"""
import glob
import html
import os
import sys

# the log's two texts (src/zscript/eve27.zs AjarEve27Log: the same words, there broken into lines for the screen)
LOG1 = ["Door 5. Test 1. Two clocks set together. One carried through and kept there an hour. Brought back, they agree.",
        "Test 2. The ten-year door moves the clock ten years. This door does not move it at all.",
        "Test 3. Four hundred yards of line paid out through it. The line is not in the house, nor under it.",
        "So: not another year. Another place. It has no date of ours."]
LOG2 = ["Door 5. We carried a clock through and back: it kept our time. This door goes to no other year. It goes "
        "somewhere else."]

# (part, title, what it is, [(view, caption, sides)]): sides, the runs shown side by side
OFF, ON, ON2 = ("off", "as it is"), ("log1", "with"), ("log2", "with (log 2)")
PARTS = [
    ("A", "The test station, with its log",
     "In the cave where The Chasm's door leans (on the eve the Institute's cellar), against its east wall: a small table "
     "with two identical bracket clocks showing the same time, the right one with a carrying strap and a luggage label; "
     "beside it a surveyor's line reel, its line run out along the floor to the door's foot and coiled there; the log "
     "page pinned over the table. USE on the page shows the log, one entry a press.",
     [(104, "the first sight, coming into the cave by door 174's arch", (OFF, ON)),
      (105, "square on, from 160", (OFF, ON)),
      (106, "the table and its two clocks, close", (OFF, ON)),
      (107, "the reel and its line to the door's foot", (OFF, ON)),
      (108, "the log page, close", (OFF, ON)),
      (109, "USE on the page: log 1's first entry; log 2's one entry", (ON, ON2)),
      (110, "USE again: log 1's second entry", (ON,)),
      (111, "USE again: log 1's third entry", (ON,)),
      (112, "USE again: log 1's fourth entry", (ON,))]),
    ("B", "Two gauges clamped on the door",
     "On The Chasm's door itself, on the eve (leaning, hung, in the hand): a brass clamp across the leaf carrying two "
     "dials of the Institute's make. Left: a clock over it, years 0, 5, 10, its needle on 0. Right: a ruler and an "
     "arrow over it, a scale of distance, its needle hard over past the end, against the stop. No word.",
     [(113, "the door leaning, from 200 (through door 174's arch)", (OFF, ON)),
      (114, "the door leaning, from 80", (OFF, ON)),
      (115, "the two dials, close", (OFF, ON)),
      (116, "the door hung in doorway 2, from the yard", (OFF, ON)),
      (117, "the same, nearer", (OFF, ON)),
      (118, "for comparison: the ten-year door's own clock (AFTER, by its frame)", (OFF,))]),
    ("C", "The time ruler",
     "On the eve, on the start room's west wall at the ten-year frame's corner: a board with a ruler of years, 0 to "
     "10, the same outline of this house standing on each mark, the ten-year door's clock between them with an arrow "
     "from 0 to 10. Above it, off the ruler, a black card in Doom's automap's hand (a jagged cave in red) pinned to "
     "the wall, a red thread from it to each house. No word.",
     [(119, "the first sight, out of the ten-year frame", (OFF, ON)),
      (120, "square on, from 160", (OFF, ON)),
      (121, "close", (OFF, ON)),
      (122, "beside the ten-year frame's corner", (OFF, ON))]),
]
VIEWS = sorted({v for _, _, _, vs in PARTS for v, _, _ in vs})
PICKS = {"A": ("with log 1", "with log 2", "without"), "B": ("with", "without"), "C": ("with", "without")}
PRESET = {"A": "with log 1", "B": "without", "C": "without"}
ART = [("dt_table", "A: the table and its two clocks (solid, 40 by 40)"), ("dt_log", "A: the log page (40 by 52)"),
       ("dt_reel", "A: the line reel on its stand"), ("dt_coil", "A: the line's end, coiled (flat)"),
       ("dt_line", "A: the line on the floor (flat, 100 long)"),
       ("gauged", "B: The Chasm's door (id's BIGDOOR3) with the gauges (AJEVGA)"), ("dt_ruler", "C: the time ruler")]


def artpng(d):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import gfx_eve27 as A
    os.makedirs(d, exist_ok=True)
    for k, _ in ART:
        if k != "gauged":
            with open(os.path.join(d, f"{k}.png"), "wb") as f:
                f.write(A.painted(k)[0].png())
    with open(os.path.join(d, "gauges.png"), "wb") as f:
        f.write(A.gauges().png())
    with open(os.path.join(d, "gauge_y.txt"), "w") as f:
        f.write(str(A.GAUGE_Y))
    print(f"{d}: {len(ART)} pictures")


def art(d, board):
    from PIL import Image
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import iwad_sheet
    out = os.path.join(board, "art")
    os.makedirs(out, exist_ok=True)
    for k, _ in ART:
        if k == "gauged":
            im = iwad_sheet.W("/iwad/doom2.wad").texture("BIGDOOR3").convert("RGBA")
            im.alpha_composite(Image.open(os.path.join(d, "gauges.png")).convert("RGBA"),
                               (0, int(open(os.path.join(d, "gauge_y.txt")).read())))
        else:
            im = Image.open(os.path.join(d, f"{k}.png")).convert("RGBA")
            bg = Image.new("RGBA", im.size, (122, 116, 102, 255))        # a wall's grey behind a thing
            bg.alpha_composite(im)
            im = bg
        im.convert("RGB").resize((im.width * 4, im.height * 4), Image.NEAREST).save(os.path.join(out, f"{k}.png"))
    print(f"{out}: {len(ART)} pictures at 4x")


def shots(raw, out):
    from PIL import Image
    os.makedirs(out, exist_ok=True)
    names = sorted(glob.glob(os.path.join(raw, "Screenshot_*.png")))
    for v in VIEWS:
        if v >= len(names):
            continue
        im = Image.open(names[v]).convert("RGB")
        im = im.crop((0, 40, im.width, im.height))
        im = im.resize((819, round(im.height * 819 / im.width)), Image.LANCZOS)
        im.save(os.path.join(out, f"view_{v:03d}.jpg"), quality=86)
    for p in glob.glob(os.path.join(raw, "*.png")):
        os.remove(p)
    print(f"{out}: {len(glob.glob(os.path.join(out, 'view_*.jpg')))} views of {len(names)} shots")


def page(board):
    e = html.escape
    arts = "".join(f'<figure class="art"><img src="art/{k}.png" alt="{e(c)}"><figcaption>{e(c)}</figcaption></figure>'
                   for k, c in ART if os.path.exists(os.path.join(board, "art", f"{k}.png")))
    body = []
    for part, title, what, views in PARTS:
        rows = []
        for v, cap, sides in views:
            figs = []
            for side, label in sides:
                rel = f"{side}/view_{v:03d}.jpg"
                if os.path.exists(os.path.join(board, rel)):
                    figs.append(f'<figure><a href="{rel}"><img src="{rel}" alt="{e(cap)}, {e(label)}" loading="lazy">'
                                f'</a><figcaption>{e(label)} <span>view {v}</span></figcaption></figure>')
            rows.append(f'<div class="cam"><p class="cap">{e(cap)}</p><div class="pair">{"".join(figs)}</div></div>')
        extra = ""
        if part == "A":
            extra = ('<div class="log"><h3>Log 1 (four entries, one a press; the fifth press the first again)</h3><ol>'
                     + "".join(f"<li>{e(t)}</li>" for t in LOG1) + '</ol><h3>Log 2 (one entry, every press)</h3><ol>'
                     + "".join(f"<li>{e(t)}</li>" for t in LOG2) + "</ol></div>")
        pick = "".join(f'<label><input type="radio" name="{part}" value="{e(p)}"{" checked" if p == PRESET[part] else ""}>'
                       f' {e(p)}</label>' for p in PICKS[part])
        body.append(f'<section class="row"><div class="side"><h2><span>{part}</span> {e(title)}</h2>'
                    f'<p class="muted">{e(what)}</p><fieldset class="pick"><legend>pick</legend>{pick}</fieldset>'
                    f'{extra}</div><div class="pics">{"".join(rows)}</div></section>')
    with open(os.path.join(board, "index.html"), "w") as f:
        f.write(PAGE.replace("%ART%", arts).replace("%BODY%", "\n".join(body)))
    n = sum(len(fs) for _, _, fs in os.walk(board))
    print(f"{board}/index.html: {len(PARTS)} parts, {len(VIEWS)} cameras; {n} files in the folder")


def sheet(board, out):
    from PIL import Image, ImageDraw
    lines = []
    for part, title, _, views in PARTS:
        for v, cap, sides in views:
            ims = []
            for side, label in sides:
                p = os.path.join(board, side, f"view_{v:03d}.jpg")
                ims.append(Image.open(p) if os.path.exists(p) else None)
            lines.append((f"{part} {title}, view {v}: {cap} ({' | '.join(l for _, l in sides)})", ims))
    tw, lh = 400, 18
    th = 250
    S = Image.new("RGB", (2 * tw + 12, len(lines) * (th + lh + 6) + 4), (34, 34, 34))
    d = ImageDraw.Draw(S)
    for k, (label, ims) in enumerate(lines):
        y = 4 + k * (th + lh + 6)
        d.text((4, y + 2), label, fill=(255, 255, 0))
        for j, im in enumerate(ims):
            if im:
                S.paste(im.resize((tw, round(im.height * tw / im.width))), (4 + j * (tw + 4), y + lh))
    S.save(out, quality=85)
    print(f"{out}: {len(lines)} rows")


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MAP27: the door that is not a time door</title>
<style>
:root { --bg: #eceef1; --panel: #f8f9fb; --fg: #1a1f27; --muted: #5b6573; --line: #cfd4dc; --accent: #b3402e;
  --chip: #dfe3e9; --pick: #1f6f5c; --body: system-ui, -apple-system, "Segoe UI", sans-serif;
  --mono: ui-monospace, Menlo, Consolas, monospace; }
@media (prefers-color-scheme: dark) { :root { --bg: #14171c; --panel: #1c2027; --fg: #e6e9ee; --muted: #98a2b0;
  --line: #313844; --accent: #e8735e; --chip: #2a303a; --pick: #5fc7ad; color-scheme: dark } }
body { background: var(--bg); color: var(--fg); font: 15px/1.5 var(--body); margin: 0; padding: 24px 16px 64px; }
.wrap { max-width: 1680px; margin: 0 auto; display: flex; flex-direction: column; gap: 30px; }
h1, h2, h3 { margin: 0; font-weight: 600; }
h1 { font-size: 28px; } h2 { font-size: 19px; } h3 { font-size: 14px; }
h2 span { color: var(--accent); margin-right: 6px; }
p { margin: 0; max-width: 80ch; }
.muted { color: var(--muted); }
header { display: flex; flex-direction: column; gap: 10px; }
.arts { display: flex; flex-wrap: wrap; gap: 14px; align-items: flex-end; }
.art img { image-rendering: pixelated; max-width: 100%; border: 1px solid var(--line); display: block; }
.row { display: grid; grid-template-columns: 300px minmax(0, 1fr); gap: 20px; border-top: 1px solid var(--line);
  padding-top: 18px; }
.side { display: flex; flex-direction: column; gap: 10px; }
.pics { display: flex; flex-direction: column; gap: 14px; min-width: 0; }
.cam .cap { font-size: 13px; margin-bottom: 3px; }
.pair { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 6px; }
figure { margin: 0; display: flex; flex-direction: column; gap: 3px; min-width: 0; }
figure img { width: 100%; height: auto; display: block; border: 1px solid var(--line); background: var(--chip);
  cursor: zoom-in; }
.art img { width: auto; cursor: default; }
figcaption { font-size: 12px; color: var(--muted); }
figcaption span { float: right; }
.pick { border: 1px solid var(--line); padding: 8px 10px; display: flex; flex-direction: column; gap: 4px;
  font-size: 13.5px; }
.pick legend { color: var(--pick); font-weight: 600; }
.log { background: var(--panel); border: 1px solid var(--line); padding: 10px 12px; font-size: 13.5px; }
.log ol { margin: 4px 0 10px; padding-left: 20px; }
.foot { border-top: 1px solid var(--line); padding-top: 18px; display: flex; flex-direction: column; gap: 8px; }
.foot textarea { font: 14px var(--mono); width: 100%; box-sizing: border-box; padding: 8px; background: var(--panel);
  color: var(--fg); border: 1px solid var(--line); resize: vertical; }
#zoom { position: fixed; inset: 0; background: rgba(0,0,0,.88); display: none; align-items: center;
  justify-content: center; z-index: 5; cursor: zoom-out; }
#zoom img { max-width: 96vw; max-height: 92vh; }
@media (max-width: 900px) { .row { grid-template-columns: 1fr; } }
</style>
</head>
<body>
<div class="wrap">
<header>
<h1>MAP27: the door that is not a time door</h1>
<p>One door of the house on the eve is not the Institute's: Doom's own BIGDOOR3, and through it The Chasm, a piece of
another Doom map. It has to read as another world, not as another time and not as a room of this house. Three ways to
say so, all on the eve and nothing of play changed: the Institute's test station by the door with its log (read by
USE), two gauges clamped on the door itself, and a time ruler by the ten-year door's frame. Each camera is shown as it
is and with the thing; the log's two texts are printed under A. The things themselves, drawn at 4 times their size:</p>
<div class="arts">%ART%</div>
</header>
%BODY%
<div class="foot"><h2>The picks</h2><textarea id="line" rows="2" readonly></textarea></div>
</div>
<div id="zoom"><img alt=""></div>
<script>
function line() {
  const v = k => (document.querySelector(`input[name="${k}"]:checked`) || {}).value || "";
  const on = [];
  if (v("A") === "with log 1") on.push("A");
  if (v("A") === "with log 2") on.push("A2");
  if (v("B") === "with") on.push("B");
  if (v("C") === "with") on.push("C");
  const a = v("A").replace("with ", "");
  return `MAP27 the door's tests: A ${a}, B ${v("B")}, C ${v("C")} (AJAR_DOORTEST27=${on.length ? on.join(",") : "0"})`;
}
function show() { document.getElementById("line").value = line(); }
document.addEventListener("change", show);
const zoom = document.getElementById("zoom");
document.addEventListener("click", e => {
  const img = e.target.closest(".pair figure img");
  if (img) { e.preventDefault(); zoom.querySelector("img").src = img.src; zoom.style.display = "flex"; }
  else if (e.target.closest("#zoom")) zoom.style.display = "none";
});
show();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    cmd = sys.argv[1]
    {"artpng": artpng, "art": art, "shots": shots, "page": page, "sheet": sheet}[cmd](*sys.argv[2:])
