"""MAP27, The Chasm's door: the Institute's tests of it, the board (tools/eve27.py doortests, AJAR_DOORTEST27; PLAN.md,
"MAP27: the door's tests, the board (built 2026-12-06)"). tools/board27_shots.sh takes the photographs (PAGE=this file:
`shots` keeps views 111 to 143 of MAP=MAP27 MODE=9).

    python3 board27d_page.py artpng <dir>            (ajar-tools: the things' pictures and the gauges' patch as PNGs)
    python3 board27d_page.py art <dir> <board>       (ajar-pil, the IWAD at /iwad/doom2.wad: <board>/art/*.png, each 4
                                                     times its size, nearest neighbour; the gauges on id's BIGDOOR3)
    python3 board27d_page.py shots <raw dir> <out dir>
        raw's screenshots of MODE 9 (view n the n-th) -> out/view_NNN.jpg for VIEWS, the test's text lines (40 px)
        cropped off the top, 819 wide; every raw PNG deleted
    python3 board27d_page.py page <board>
        <board>/index.html from <board>/off, <board>/log1, <board>/log2 (A, B, C: view_NNN.jpg each), <board>/dlog1,
        <board>/dlog2 (D) and <board>/art: a row a camera, "as it is" beside "with" (and the log's second text beside
        its first); the log's texts in full; four picks; the picks as one line at the foot. Self-contained: relative
        paths, nothing from outside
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
DON, DON2 = ("dlog1", "with"), ("dlog2", "with (log 2)")
PARTS = [
    ("A", "The test station, with its log",
     "In the cave where The Chasm's door leans (on the eve the Institute's cellar), against its east wall: a small table "
     "with two identical bracket clocks showing the same time, the right one with a carrying strap and a luggage label; "
     "beside it a surveyor's line reel, its line run out along the floor to the door's foot and coiled there; the log "
     "page pinned over the table. USE on the page shows the log, one entry a press.",
     [(111, "the first sight, coming into the cave by door 174's arch", (OFF, ON)),
      (112, "square on, from 160", (OFF, ON)),
      (113, "the table and its two clocks, close", (OFF, ON)),
      (114, "the reel and its line to the door's foot", (OFF, ON)),
      (115, "the log page, close", (OFF, ON)),
      (116, "USE on the page: log 1's first entry; log 2's one entry", (ON, ON2)),
      (117, "USE again: log 1's second entry", (ON,)),
      (118, "USE again: log 1's third entry", (ON,)),
      (119, "USE again: log 1's fourth entry", (ON,))]),
    ("B", "Two gauges clamped on the door",
     "On The Chasm's door itself, on the eve (leaning, hung, in the hand): a brass clamp across the leaf carrying two "
     "dials of the Institute's make. Left: a clock over it, years 0, 5, 10, its needle on 0. Right: a ruler and an "
     "arrow over it, a scale of distance, its needle hard over past the end, against the stop. No word.",
     [(120, "the door leaning, from 200 (through door 174's arch)", (OFF, ON)),
      (121, "the door leaning, from 80", (OFF, ON)),
      (122, "the two dials, close", (OFF, ON)),
      (123, "the door hung in doorway 2, from the yard", (OFF, ON)),
      (124, "the same, nearer", (OFF, ON)),
      (125, "for comparison: the ten-year door's own clock (AFTER, by its frame)", (OFF,))]),
    ("C", "The time ruler",
     "On the eve, on the start room's west wall at the ten-year frame's corner: a board with a ruler of years, 0 to "
     "10, the same outline of this house standing on each mark, the ten-year door's clock between them with an arrow "
     "from 0 to 10. Above it, off the ruler, a black card in Doom's automap's hand (a jagged cave in red) pinned to "
     "the wall, a red thread from it to each house. No word.",
     [(126, "the first sight, out of the ten-year frame", (OFF, ON)),
      (127, "square on, from 160", (OFF, ON)),
      (128, "close", (OFF, ON)),
      (129, "beside the ten-year frame's corner", (OFF, ON))]),
    ("D", "The study",
     "The Chasm's door in a room of its own, the Institute examining what lies behind it: the console room behind id's "
     "door 69 (an arch on the eve) off the cross-shaped hall, its walls, switchboard, recorder and cabinets as they "
     "are. The door leans against the west wall facing the way in, two work lamps on stands turned on it, a cable "
     "from the chart recorder to its foot, A's station beside it (the table under the recorder, the log page on the "
     "recorder's case, the reel and its line to the door). Along the dais's east wall a trestle table of five things "
     "brought back from The Chasm, each on a white card with its figure: a slab of its brown rock, a jar of its green "
     "slime (glowing), a panel sawn from its POISON pillar on an easel, its red torch put out, a horned skull burnt "
     "out under a glass bell (the last three id's own pictures); over it four field sketches; by the way in the "
     "expedition's rack. Instead of A (one station): A's place in the cave is then bare.",
     [(130, "the first sight, from the way in (the arch)", (OFF, DON)),
      (131, "The Chasm's door under its lamps, the station beside it", (OFF, DON)),
      (132, "the station: the table under the recorder, the reel and its line, the cable", (OFF, DON)),
      (133, "USE on the page: log 1's first entry; log 2's one entry", (DON, DON2)),
      (134, "USE again: log 1's second entry", (DON,)),
      (135, "the finds' trestle table and the sketches over it", (OFF, DON)),
      (136, "find 1: the slab of The Chasm's rock", (DON,)),
      (137, "find 2: the jar of its slime, glowing", (DON,)),
      (138, "find 3: the panel sawn from the POISON pillar, on its easel", (DON,)),
      (139, "find 4: the red torch, put out", (DON,)),
      (140, "find 5: the horned skull under a glass bell", (DON,)),
      (141, "the four field sketches", (OFF, DON)),
      (142, "the expedition's rack by the way in", (OFF, DON)),
      (143, "from the cross-shaped hall, looking in through the arch", (OFF, DON))]),
]
VIEWS = sorted({v for _, _, _, vs in PARTS for v, _, _ in vs})
PICKS = {"A": ("with log 1", "with log 2", "without"), "B": ("with", "without"), "C": ("with", "without"),
         "D": ("with log 1", "with log 2", "without")}
PRESET = {"A": "without", "B": "without", "C": "without", "D": "with log 1"}
ART = [("dt_st_top", "A: the table, a body (48 by 28, 30 high): its top, lying flat"),
       ("dt_st_front", "A: the table's front (its back and ends the same make)"), ("dt_st_end", "A: the table's end"),
       ("dt_clock", "A: a clock on the table (twice life size)"), ("dt_clock2", "A: the other, with the strap and label"),
       ("dt_log", "A: the log page (40 by 52)"),
       ("dt_reel", "A: the line reel on its stand"), ("dt_coil", "A: the line's end, coiled (flat)"),
       ("dt_line", "A: the line on the floor (flat, 100 long)"),
       ("gauged", "B: The Chasm's door (id's BIGDOOR3) with the gauges (AJEVGA)"), ("dt_ruler", "C: the time ruler"),
       ("dt_lamp", "D: a work lamp, from behind"), ("dt_cable", "D: the recorder's cable (flat)"),
       ("dt_ft_top", "D: the finds' trestle table, a body (132 by 32, 30 high): its top with the five cards, as seen "
                     "from the front"),
       ("dt_ft_front", "D: the trestle table's front"), ("dt_ft_end", "D: the trestle table's end"),
       ("dt_rock", "D: find 1, The Chasm's rock"),
       ("dt_jar", "D: find 2, its slime"), ("dt_panel", "D: find 3, id's BRNPOIS sawn, on an easel (shown at 60%)"),
       ("dt_torch", "D: find 4, id's red torch put out (60%)"), ("dt_skull", "D: find 5, id's lost soul burnt out (62%)"),
       ("dt_sketch1", "D: sketch 1, the ledges from the door"), ("dt_sketch2", "D: sketch 2, the pillar"),
       ("dt_sketch3", "D: sketch 3, the line's way"), ("dt_sketch4", "D: sketch 4, the flying thing"),
       ("dt_rack", "D: the expedition's rack")]
LAID = ("dt_st_top", "dt_ft_top")                   # the tables' tops: drawn as seen, laid the other way (as_laid)
COMPOSED = ("dt_panel", "dt_torch", "dt_skull")      # (gfx_eve27.TEX_FINDS: id's picture between a back and a front)


def artpng(d):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import gfx_eve27 as A
    os.makedirs(d, exist_ok=True)
    for k, _ in ART:
        if k != "gauged":
            im = A.painted(k)[0]
            if k in LAID:                                       # (shown as seen from the front: its rows back again)
                c = A.Img(im.w, im.h)
                c.px = [list(q) for q in im.px]
                im = A.as_laid(c)
            with open(os.path.join(d, f"{k}.png"), "wb") as f:
                f.write(im.png())
        if k in A.FRONTS:
            with open(os.path.join(d, f"{k}_front.png"), "wb") as f:
                f.write(A.FRONTS[k]().png())
    with open(os.path.join(d, "composed.txt"), "w") as f:      # where id's picture goes: its cut, where it stands
        f.write(repr(dict(dt_panel=(A.PANEL, A.PANEL_AT), dt_torch=(A.TORCH, A.TORCH_AT), dt_skull=(A.SKULL, A.SKULL_AT))))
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
            if k in COMPOSED:
                im = composed(d, k, im)
            bg = Image.new("RGBA", im.size, (122, 116, 102, 255))        # a wall's grey behind a thing
            bg.alpha_composite(im)
            im = bg
        im.convert("RGB").resize((im.width * 4, im.height * 4), Image.NEAREST).save(os.path.join(out, f"{k}.png"))
    print(f"{out}: {len(ART)} pictures at 4x")


def composed(d, k, back):
    """D's finds that are id's pictures, put together as TEXTURES does (gfx_eve27.id_textures)."""
    from PIL import Image
    import iwad_sheet
    w = iwad_sheet.W("/iwad/doom2.wad")
    cut, at = eval(open(os.path.join(d, "composed.txt")).read())[k]

    def darken(im, c, a):
        dark = Image.new("RGBA", im.size, c + (255,))
        out = Image.blend(im, dark, a)
        out.putalpha(im.getchannel("A"))
        return out
    if k == "dt_panel":
        pw, ph, sx, sy = cut
        mid = w.texture("BRNPOIS").convert("RGBA").crop((sx, sy, sx + pw, sy + ph))
    elif k == "dt_torch":
        tw, th, ty = cut
        mid = darken(w.pic("TREDA0")[0].convert("RGBA").crop((0, ty, tw, ty + th)), (20, 16, 14), 0.62).rotate(90, expand=True)
    else:
        kw, kh, ky = cut
        mid = darken(w.pic("SKULA1")[0].convert("RGBA").crop((0, ky, kw, ky + kh)), (36, 30, 26), 0.66)
    out = back.copy()
    out.alpha_composite(mid, at)
    f = os.path.join(d, f"{k}_front.png")
    if os.path.exists(f):
        out.alpha_composite(Image.open(f).convert("RGBA"))
    return out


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
        if part == "D":
            extra = '<div class="log"><h3>The log on the recorder: A\'s, the same two texts</h3></div>'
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
another Doom map. It has to read as another world, not as another time and not as a room of this house. Four ways to
say so, all on the eve and nothing of play changed but where D puts the door: the Institute's test station by the door
with its log (read by USE), two gauges clamped on the door itself, a time ruler by the ten-year door's frame, and the
study, the door in a room of its own with what was brought back through it. A and D are one or the other (one
station). Each camera is shown as it is and with the thing; the log's two texts are printed under A. The things
themselves, drawn at 4 times their size:</p>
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
  if (v("D") === "with log 1") on.push("D");
  if (v("D") === "with log 2") on.push("D2");
  const a = v("A").replace("with ", ""), d = v("D").replace("with ", "");
  const both = v("A") !== "without" && v("D") !== "without" ? " [A and D are one or the other: pick one]" : "";
  return `MAP27 the door's tests: A ${a}, B ${v("B")}, C ${v("C")}, D ${d} (AJAR_DOORTEST27=${on.length ? on.join(",") : "0"})${both}`;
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
