"""MAP27's gate: the look board (task map27-gate-look, 2026-12-21; the four looks and two ages
of commit aac4cd34's tools/gfx_gate27.py, AJAR_GATE27 0..3 and AJAR_GATE27_AGE; Vadim picked 2, brown tech, which
tools/gfx_gate27.py now builds by default). Runs in the ajar-pil image (Pillow).

    python3 board27gate_page.py shots <raw dir> <board dir> <look> <age>
        raw's screenshots of MAP=MAP27 MODE=28 (one a view, in order) -> board/<look><age>/view_N.jpg, the test's text
        lines (40 px) cropped off the top, 819 wide; icon.jpg: the status bar's corner with the leaf in the hand, at 3x;
        every raw PNG deleted
    python3 board27gate_page.py flat <leaves.png> <board dir> <look> <age>
        the three leaves side by side as hung, flat, at 4x (a preview of TEXTURES put together from the IWAD) -> flat.jpg
    python3 board27gate_page.py page <board dir>
        board/index.html: a row a view, the four looks side by side, each new above old; a pick of the look and a note,
        the line at the foot. Self-contained: the pictures by relative path
"""
import glob
import html
import os
import sys

LOOKS = [(0, "0 as it is", "id's BIGDOOR5 (timber and iron) three times, Ajar's iron arch, straps and boss over the three"),
         (1, "1 UAC steel", "Doom's silver base door made wide: BIGDOOR2's top band, edges and hazard foot, BIGDOOR1's "
             "brushed plate and its UAC band across the three, the emblem on the middle leaf"),
         (2, "2 brown tech", "Doom's brown door (BIGDOOR4, its red light strips) made wide and mirrored about the middle "
             "leaf: the ends on the outer leaves, the hazard stripes meeting in a chevron at the axis"),
         (3, "3 Doom's hell", "the Icon of Sin's face (ZZZFACE4) across the three: left eye, nose and fangs, right eye; "
             "green marble at the ends, dark riveted iron bands and posts")]
AGES = [("new", "new (the eve)"), ("old", "old: ten years on, rusted")]
ROWS = [("flat", "The leaves, flat", "the three leaves side by side as hung, at 4x (put together as the game does from "
         "your IWAD's textures)"),
        ("view_0", "The study", "the left leaf leaning in the study, from the arch"),
        ("view_1", "The study, close", "the left leaf leaning, close at a slant"),
        ("view_2", "The store", "the middle leaf leaning at the store's aisle cross"),
        ("view_3", "The row, from the hall", "STAGED: the gate shut in the row of the south-east hall, from the hall's "
         "middle (the level today hangs no leaf drawn in the row: a hung leaf is an opening)"),
        ("view_4", "The row, close", "STAGED: the gate shut in the row, close"),
        ("view_5", "The row, at a slant", "STAGED: the gate shut in the row, from the hall's south"),
        ("view_6", "One leaf missing", "STAGED: the middle leaf missing from the row (two hung), the empty frame between"),
        ("view_7", "The gatehouse", "the gate's far sides, no leaf hung (the level's own: the whole picture seen shut)"),
        ("icon", "In the hand", "the middle leaf carried: the status bar's picture, at 3x (the screen's foot cuts it, as in the game at this size)")]
SHOT_VIEWS = 9          # MODE 28's views 0..8 (8: the leaf in the hand)


def shots(raw, board, look, age):
    from PIL import Image
    out = os.path.join(board, f"{look}{age}")
    os.makedirs(out, exist_ok=True)
    names = sorted(glob.glob(os.path.join(raw, "Screenshot_*.png")))
    for v in range(min(SHOT_VIEWS, len(names))):
        im = Image.open(names[v]).convert("RGB")
        if v == SHOT_VIEWS - 1:
            w, h = im.size
            ic = im.crop((w - 124, h - 152, w, h))
            ic.resize((ic.width * 3, ic.height * 3), Image.NEAREST).save(os.path.join(out, "icon.jpg"), quality=90)
            continue
        im = im.crop((0, 40, im.width, im.height))
        im = im.resize((819, round(im.height * 819 / im.width)), Image.LANCZOS)
        im.save(os.path.join(out, f"view_{v}.jpg"), quality=86)
    for p in glob.glob(os.path.join(raw, "*.png")):
        os.remove(p)
    print(f"{out}: {len(glob.glob(os.path.join(out, '*.jpg')))} pictures of {len(names)} shots")


def flat(src, board, look, age):
    from PIL import Image
    out = os.path.join(board, f"{look}{age}")
    os.makedirs(out, exist_ok=True)
    Image.open(src).convert("RGB").save(os.path.join(out, "flat.jpg"), quality=90)


def page(board):
    body = []
    for key, title, what in ROWS:
        cells = []
        for k, cap, _ in LOOKS:
            figs = []
            for age, acap in AGES:
                rel = f"{k}{age}/{key}.jpg"
                if os.path.exists(os.path.join(board, rel)):
                    figs.append(f'<figure><a href="{rel}"><img src="{rel}" alt="{html.escape(cap)}, {acap}, '
                                f'{html.escape(title)}" loading="lazy"></a><figcaption>{html.escape(acap)}</figcaption></figure>')
            cells.append(f'<div class="cell"><div class="lk">{html.escape(cap)}</div>{"".join(figs)}</div>')
        body.append(f'<section class="row"><div class="side"><h2>{html.escape(title)}</h2>'
                    f'<p class="muted">{html.escape(what)}</p></div><div class="four">{"".join(cells)}</div></section>')
    picks = "".join(f'<label><input type="radio" name="look" value="{k}"> {html.escape(cap)}</label>'
                    for k, cap, _ in LOOKS)
    legend = "".join(f"<li><b>{html.escape(cap)}</b>: {html.escape(what)}</li>" for _, cap, what in LOOKS)
    with open(os.path.join(board, "index.html"), "w") as f:
        f.write(PAGE.replace("%BODY%", "\n".join(body)).replace("%PICKS%", picks).replace("%LEGEND%", legend))
    n = sum(len(fs) for _, _, fs in os.walk(board))
    print(f"{board}/index.html: {len(ROWS)} rows; {n} files in the folder")


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MAP27: the gate's look</title>
<style>
:root { --bg: #eceef1; --panel: #f8f9fb; --fg: #1a1f27; --muted: #5b6573; --line: #cfd4dc; --accent: #b3402e;
  --chip: #dfe3e9; --pick: #1f6f5c; --body: system-ui, -apple-system, "Segoe UI", sans-serif;
  --mono: ui-monospace, Menlo, Consolas, monospace; }
@media (prefers-color-scheme: dark) { :root { --bg: #14171c; --panel: #1c2027; --fg: #e6e9ee; --muted: #98a2b0;
  --line: #313844; --accent: #e8735e; --chip: #2a303a; --pick: #5fc7ad; color-scheme: dark } }
body { background: var(--bg); color: var(--fg); font: 15px/1.5 var(--body); margin: 0; padding: 24px 16px 64px; }
.wrap { max-width: 1800px; margin: 0 auto; display: flex; flex-direction: column; gap: 26px; }
h1, h2 { margin: 0; font-weight: 600; }
h1 { font-size: 28px; } h2 { font-size: 18px; }
p { margin: 0; max-width: 90ch; }
ul { margin: 0; padding-left: 20px; max-width: 110ch; }
.muted { color: var(--muted); }
header { display: flex; flex-direction: column; gap: 10px; }
.row { display: grid; grid-template-columns: 180px minmax(0, 1fr); gap: 18px; border-top: 1px solid var(--line);
  padding-top: 14px; }
.side { display: flex; flex-direction: column; gap: 8px; }
.four { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 8px; }
.cell { display: flex; flex-direction: column; gap: 4px; min-width: 0; }
.lk { font-size: 13px; font-weight: 600; color: var(--accent); }
figure { margin: 0; display: flex; flex-direction: column; gap: 2px; min-width: 0; }
figure img { width: 100%; height: auto; display: block; border: 1px solid var(--line); background: var(--chip);
  cursor: zoom-in; image-rendering: auto; }
figcaption { font-size: 12px; color: var(--muted); }
.pick { border: 1px solid var(--line); padding: 10px 12px; display: flex; flex-wrap: wrap; gap: 8px 22px; }
.pick legend { color: var(--pick); font-weight: 600; }
.foot { border-top: 1px solid var(--line); padding-top: 18px; display: flex; flex-direction: column; gap: 10px; }
.foot textarea { font: 14px var(--mono); width: 100%; box-sizing: border-box; padding: 8px; background: var(--panel);
  color: var(--fg); border: 1px solid var(--line); resize: vertical; }
#zoom { position: fixed; inset: 0; background: rgba(0,0,0,.88); display: none; align-items: center;
  justify-content: center; z-index: 5; cursor: zoom-out; }
#zoom img { max-width: 96vw; max-height: 92vh; image-rendering: pixelated; }
@media (max-width: 1000px) { .row { grid-template-columns: 1fr; } .four { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
</style>
</head>
<body>
<div class="wrap">
<header>
<h1>MAP27: the gate of three leaves, its look</h1>
<p>The gate is Doom's own door, found on the site, a door of space to Doom's world. Today its leaves are id's timber
door with an iron arch: it reads medieval. Four looks, each one picture over the three leaves (so a shuffled gate is
told from a whole one, and each leaf alone says which third it is), each in two ages: new, as it hangs on the eve,
and old, the same door ten years on, rusted to its frames. Everything of id's is cut from your IWAD when the game
loads; the rust is Ajar's own drawing over it. Rows marked STAGED show the gate shut in the row by a script for this
board: the level today draws no leaf hung in the row (a hung leaf is an opening onto the gatehouse). Click a picture
to see it large.</p>
<ul>%LEGEND%</ul>
</header>
%BODY%
<div class="foot"><h2>The pick</h2>
<fieldset class="pick"><legend>the gate's look</legend>%PICKS%</fieldset>
<textarea id="note" rows="4" placeholder="a note: what to keep, what to change, a mix"></textarea>
<textarea id="line" rows="3" readonly></textarea></div>
</div>
<div id="zoom"><img alt=""></div>
<script>
const caps = ["0 as it is", "1 UAC steel", "2 brown tech", "3 Doom's hell"];
function show() {
  const r = document.querySelector('input[name="look"]:checked');
  const note = document.getElementById("note").value.trim();
  document.getElementById("line").value = "MAP27 the gate's look: " + (r ? `${caps[r.value]} (AJAR_GATE27=${r.value})` : "(none picked)")
    + (note ? "\\nnote: " + note : "");
}
document.addEventListener("change", show);
document.addEventListener("input", show);
const zoom = document.getElementById("zoom");
document.addEventListener("click", e => {
  const img = e.target.closest("figure img");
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
    if cmd == "shots":
        shots(*sys.argv[2:6])
    elif cmd == "flat":
        flat(*sys.argv[2:6])
    elif cmd == "page":
        page(sys.argv[2])
