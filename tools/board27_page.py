"""MAP27's eve, its own things: the board (tools/eve27.py; PLAN.md, "MAP27: the eve's own things, the board (built
2026-12-06)"). Runs in the ajar-pil image (Pillow); tools/board27_shots.sh calls `shots`.

    python3 board27_page.py shots <raw dir> <out dir>
        raw's screenshots of MAP=MAP27 MODE=9 (one a view, in order: view n is the n-th) -> out/view_NNN.jpg for the
        board's views (VIEWS), the test's text lines (40 px) cropped off the top, 819 wide; every raw PNG deleted
    python3 board27_page.py page <board dir>
        <board>/index.html from <board>/off, <board>/groups, <board>/all (each view_NNN.jpg): a row a group or memorable
        thing, its pictures side by side (G rows: off | groups; M rows: groups | all), a pick each (preset to the
        right-hand one), the picks in one line at the foot. Self-contained: the pictures by relative path, no outside
        resource
    python3 board27_page.py sheets <board dir> <groups.jpg> <memorable.jpg>
        contact sheets of the same pairs, a row of the board a line, named
"""
import glob
import html
import os
import sys

# the board's rows: (row, title, one line, views)        (src/zscript/map27test.zs Views27, 76 to 103)
ROWS = [
    ("G1", "The porter's lodge", "the start room and its corridors: the porter's desk and key board, a notice board "
     "and bench, a fire point, the Institute's notices", (76, 77)),
    ("G2", "The canteen", "the tall room: tables with their benches in two rows clear of the hoist, the serving "
     "counter with its urn, the menu, pans, the rota", (78,)),
    ("G3", "The cistern", "the pool cave: the pump set, its pipes and the gauge board on the dry walk (the water as "
     "it is: FWATER1)", (80,)),
    ("G4", "The cloakroom", "the round hall and its pods: a coat rail on each pod's back wall, a short counter in "
     "each, benches on the outer wall, the roof-light one pane in an iron frame", (82, 83)),
    ("G5", "The gallery", "the yard: benches at long intervals, nothing in its middle", (84,)),
    ("G6", "The store", "a number stencilled over each bay, the card index cabinet, the library ladder, a trolley "
     "of box files", (86, 88)),
    ("G7", "The reading room", "the store's east room: the reading table and its lamp, two card cabinets, box "
     "files", (89,)),
    ("G8", "The trials hall", "the south-east hall: instruments on their stands along the south wall, a bench, the "
     "blackboard, CAUTION TESTS IN PROGRESS", (90,)),
    ("G9", "The museum's way", "the cross hall, its lobby and small room: benches, a glass display case", (94, 95)),
    ("G10", "The control room", "the console room: the switchboard, the chart recorder, instrument cabinets, a "
     "desk by the console", (97, 98)),
    ("G11", "The waiting hall", "the octagon: a bench on two walls, the floor open", (99,)),
    ("G12", "The boiler house", "the cellars: two boilers, the coal heap, drums, pipes, the workbench, the boiler "
     "house's notices", (101, 102)),
    ("G13", "The offices", "the exit's rooms: a desk, a coat stand, filing, the output chart", (103,)),
    ("M1", "The kitchen hoist", "block 25: HOIST stencilled on its faces, yellow and black edging at its foot", (79,)),
    ("M2", "Depth marks", "the pool's piers: a scale with its figures, one red line at the same height on all", (81,)),
    ("M3", "The gallery's scale", "the yard's east wall: a tick every 64, a figure every 128, 0 at its north end",
     (85,)),
    ("M4", "SEALED BY ORDER", "the store's bay 18 boarded across", (87,)),
    ("M5", "Booths A and B", "closets 88 and 86: a large A and B, the same instrument on its stand in each "
     "(from the hall's south; each close)", (91, 92, 93)),
    ("M6", "Four columns", "room 70: a brass plate beside id's four green pillars, FOUR COLUMNS. FOUND ON THE "
     "SITE.", (96,)),
    ("M7", "Palms", "the octagon: a palm in a tub under each lit square", (100,)),
]
VIEWS = sorted({v for r in ROWS for v in r[3]})
PICKS = {"G": ("as it is", "its things"), "M": ("without", "with")}
SIDES = {"G": ("off", "groups"), "M": ("groups", "all")}
CAPTIONS = {"G": ("as it is", "its things"), "M": ("its group's things, without", "with")}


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
    body = []
    for row, title, what, views in ROWS:
        k = row[0]
        left, right = SIDES[k]
        figs = []
        for v in views:
            pair = []
            for side, cap in zip((left, right), CAPTIONS[k]):
                rel = f"{side}/view_{v:03d}.jpg"
                if os.path.exists(os.path.join(board, rel)):
                    pair.append(f'<figure><a href="{rel}"><img src="{rel}" alt="{html.escape(title)}, {cap}" '
                                f'loading="lazy"></a><figcaption>{html.escape(cap)} <span>view {v}</span>'
                                f'</figcaption></figure>')
            figs.append(f'<div class="pair">{"".join(pair)}</div>')
        a, b = PICKS[k]
        pick = (f'<fieldset class="pick"><legend>pick</legend>'
                f'<label><input type="radio" name="{row}" value="{html.escape(a)}"> {html.escape(a)}</label>'
                f'<label><input type="radio" name="{row}" value="{html.escape(b)}" checked> {html.escape(b)}</label>'
                f'</fieldset>')
        body.append(f'<section class="row"><div class="side"><h2><span>{row}</span> {html.escape(title)}</h2>'
                    f'<p class="muted">{html.escape(what)}</p>{pick}</div><div class="pics">{"".join(figs)}</div>'
                    f'</section>')
    rows = ", ".join(f'"{r[0]}"' for r in ROWS)
    with open(os.path.join(board, "index.html"), "w") as f:
        f.write(PAGE.replace("%BODY%", "\n".join(body)).replace("%ROWS%", rows))
    n = sum(len(fs) for _, _, fs in os.walk(board))
    print(f"{board}/index.html: {len(ROWS)} rows; {n} files in the folder")


def sheets(board, out_g, out_m):
    from PIL import Image, ImageDraw
    for kind, out in (("G", out_g), ("M", out_m)):
        lines = []
        for row, title, what, views in ROWS:
            if row[0] != kind:
                continue
            for v in views:
                pair = []
                for side in SIDES[kind]:
                    p = os.path.join(board, side, f"view_{v:03d}.jpg")
                    pair.append(Image.open(p) if os.path.exists(p) else None)
                lines.append((f"{row} {title} (view {v}): {' | '.join(CAPTIONS[kind])}", pair))
        tw, th, lh = 480, 0, 18
        for _, pair in lines:
            for im in pair:
                if im:
                    th = max(th, round(im.height * tw / im.width))
        S = Image.new("RGB", (2 * tw + 12, len(lines) * (th + lh + 6) + 4), (34, 34, 34))
        d = ImageDraw.Draw(S)
        for k, (label, pair) in enumerate(lines):
            y = 4 + k * (th + lh + 6)
            d.text((4, y + 2), label, fill=(255, 255, 0))
            for j, im in enumerate(pair):
                if im:
                    S.paste(im.resize((tw, round(im.height * tw / im.width))), (4 + j * (tw + 4), y + lh))
        S.save(out, quality=85)
        print(f"{out}: {len(lines)} pairs")


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MAP27, the eve: things of its own</title>
<style>
:root { --bg: #eceef1; --panel: #f8f9fb; --fg: #1a1f27; --muted: #5b6573; --line: #cfd4dc; --accent: #b3402e;
  --chip: #dfe3e9; --pick: #1f6f5c; --body: system-ui, -apple-system, "Segoe UI", sans-serif;
  --mono: ui-monospace, Menlo, Consolas, monospace; }
@media (prefers-color-scheme: dark) { :root { --bg: #14171c; --panel: #1c2027; --fg: #e6e9ee; --muted: #98a2b0;
  --line: #313844; --accent: #e8735e; --chip: #2a303a; --pick: #5fc7ad; color-scheme: dark } }
body { background: var(--bg); color: var(--fg); font: 15px/1.5 var(--body); margin: 0; padding: 24px 16px 64px; }
.wrap { max-width: 1680px; margin: 0 auto; display: flex; flex-direction: column; gap: 30px; }
h1, h2 { margin: 0; font-weight: 600; }
h1 { font-size: 28px; } h2 { font-size: 19px; }
h2 span { color: var(--accent); margin-right: 6px; font-variant-numeric: tabular-nums; }
p { margin: 0; max-width: 80ch; }
.muted { color: var(--muted); }
header { display: flex; flex-direction: column; gap: 10px; }
.row { display: grid; grid-template-columns: 240px minmax(0, 1fr); gap: 20px; border-top: 1px solid var(--line);
  padding-top: 18px; }
.side { display: flex; flex-direction: column; gap: 10px; }
.pics { display: flex; flex-direction: column; gap: 12px; min-width: 0; }
.pair { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 6px; }
figure { margin: 0; display: flex; flex-direction: column; gap: 3px; min-width: 0; }
figure img { width: 100%; height: auto; display: block; border: 1px solid var(--line); background: var(--chip);
  cursor: zoom-in; }
figcaption { font-size: 12px; color: var(--muted); }
figcaption span { float: right; }
.pick { border: 1px solid var(--line); padding: 8px 10px; display: flex; flex-direction: column; gap: 4px;
  font-size: 13.5px; }
.pick legend { color: var(--pick); font-weight: 600; }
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
<h1>MAP27, the eve: things of its own</h1>
<p>The eve (Refueling Base as the Institute) had the Institute's walls and nothing else. Each row is a room or group
of rooms, or one memorable thing; its pictures are the same camera without and with what it would get. For a room:
as it is, and with its things. For a memorable thing: its room with its things, and with the memorable thing too.
Nothing of play moves in any of them. Pick each row; the line at the foot is the choice to hand back. Click a picture
to see it large.</p>
</header>
%BODY%
<div class="foot"><h2>The picks</h2><textarea id="line" rows="3" readonly></textarea></div>
</div>
<div id="zoom"><img alt=""></div>
<script>
const rows = [%ROWS%];
function line() {
  const v = k => (document.querySelector(`input[name="${k}"]:checked`) || {}).value || "";
  const on = rows.filter(k => ["its things", "with"].includes(v(k)));
  return "MAP27 the eve's things: " + rows.map(k => `${k} ${v(k)}`).join(", ") +
    ` (AJAR_THINGS27=${on.length ? on.join(",") : "0"})`;
}
function show() { document.getElementById("line").value = line(); }
document.addEventListener("change", show);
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
    {"shots": shots, "page": page, "sheets": sheets}[cmd](*sys.argv[2:])
