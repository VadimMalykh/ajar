"""MAP25's AFTER look board page (tools/board25a_page.sh runs it): writes the page and copies its pictures.
    python3 tools/board25a_page.py <board folder> <outdir> [<copy of the page>]
From the board folder (build/board25a: tools/board25a_shots.sh): 0/ (AFTER as today, its NOW twins in 0/now/, the
arrival's THEN twins in 0/then/: the arrival's first column, since the player comes into AFTER from THEN),
b1/ b2/ b3/ (the base with each sky), 1/ 2/ 3/ (each look, sky 1). A look not shot is left out (no empty tile). The page
has no outside resource: its pictures by relative path, its style and its few lines of script in the page."""
import html
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from board25a_views import VIEWS                                  # noqa: E402

GROUPS = [("arrival", "The arrival", "the machine hall, its post, the passage and the yellow door, the night room, "
           "the vestibule, the source's spot"),
          ("spine", "The spine", "H to A: the corridor, its fire doors, letters and direction plates"),
          ("hall", "The hall", "the hall, its frames, the breach"),
          ("wings", "The wings", "the rooms behind the corridor's fire doors, and their heaps"),
          ("outside", "Outside", "the court, the light wells, the yards")]
COLUMNS = [("then", "0/then", "THEN, where you come from"), ("now", "0/now", "NOW, taken"), ("today", "0", "AFTER today"), ("base", "b1", "the base"),
           ("1", "1", "look 1: left to the weather"), ("2", "2", "look 2: Doom for good"),
           ("3", "3", "look 3: the Institute, forty years dead")]
SKIES = [("b1", "1", "Doom II's town (SKY2)"), ("b2", "2", "Doom II's hell (SKY3)"), ("b3", "3", "an overcast evening (Ajar's own)")]


def main(board, out, copy=None):
    os.makedirs(out, exist_ok=True)
    have = {}
    for key, folder, label in COLUMNS:
        if os.path.isdir(os.path.join(board, folder)):
            have[key] = folder
    skies = [s for s in SKIES if os.path.isdir(os.path.join(board, s[0]))]
    used = set()

    def img(folder, k, alt):
        src = os.path.join(board, folder, f"view_{k:02d}.jpg")
        if not os.path.exists(src):
            return None
        rel = f"{folder}/view_{k:02d}.jpg"
        used.add((src, rel))
        return f'<img src="{html.escape(rel)}" alt="{html.escape(alt)}" loading="lazy">'

    cols = [c for c in COLUMNS if c[0] in have]
    picks = [("sky", "the sky", [(s[1], f"{s[1]}: {s[2]}") for s in skies] + [("0", "0: the level's own (SKY1)")])]
    looks = [("0", "0: today")] + ([("b", "b: the base alone")] if "base" in have else []) + \
        [(c[0], f"{c[0]}: {c[2].split(': ')[1]}") for c in cols if c[0] in ("1", "2", "3")]
    body = []
    # the sky block
    if skies:
        rows = []
        for k, (name, group, sky) in enumerate(VIEWS):
            if not sky:
                continue
            tiles = "".join(f'<figure>{t}<figcaption>sky {s[1]}</figcaption></figure>'
                            for s in skies for t in [img(s[0], k, f"{name}, sky {s[1]}")] if t)
            rows.append(f'<div class="row"><h4><span>{k:02d}</span>{html.escape(name)}</h4>'
                        f'<div class="tiles" style="--n:{len(skies)}">{tiles}</div></div>')
        body.append(f'<section class="part"><div class="side"><h2>The sky</h2><p class="muted">The base\'s three skies '
                    f'(each with its air: a tint on every surface AFTER, never on the doors), the walls as today\'s.</p>'
                    f'<ul class="sky">' + "".join(f"<li><b>{s[1]}</b> {html.escape(s[2])}</li>" for s in skies) +
                    f'</ul>{pick_html(picks[0])}</div><div class="rows">{"".join(rows)}</div></section>')
    for g, title, what in GROUPS:
        rows = []
        for k, (name, group, sky) in enumerate(VIEWS):
            if group != g:
                continue
            tiles = []
            for key, folder, label in cols:
                if key == "then" and g != "arrival":         # (the arrival is come to from THEN; the rest from NOW)
                    continue
                t = img(have[key], k, f"{name}: {label}")
                if t:
                    tiles.append(f"<figure>{t}<figcaption>{html.escape(label)}</figcaption></figure>")
            rows.append(f'<div class="row"><h4><span>{k:02d}</span>{html.escape(name)}</h4>'
                        f'<div class="tiles" style="--n:{len(tiles)}">{"".join(tiles)}</div></div>')
        body.append(f'<section class="part"><div class="side"><h2>{html.escape(title)}</h2>'
                    f'<p class="muted">{html.escape(what)}</p>{pick_html((g, title, looks))}</div>'
                    f'<div class="rows">{"".join(rows)}</div></section>')
    page = PAGE.replace("%BODY%", "\n".join(body)).replace("%GROUPS%", ", ".join(f'"{g}"' for g, t, w in GROUPS))
    with open(os.path.join(out, "index.html"), "w") as f:
        f.write(page)
    if copy:
        with open(copy, "w") as f:
            f.write(page)
    for src, rel in sorted(used):
        os.makedirs(os.path.dirname(os.path.join(out, rel)), exist_ok=True)
        shutil.copyfile(src, os.path.join(out, rel))
    n = sum(len(fs) for _, _, fs in os.walk(out))
    print(f"{out}: {n} files ({len(used)} pictures; columns {', '.join(c[2] for c in cols)}; skies "
          f"{', '.join(s[1] for s in skies) or 'none'})")
    if n >= 250:
        print(f"OVER 250 FILES: {n}")


def pick_html(p):
    key, title, options = p
    opts = "".join(f'<label><input type="radio" name="{key}" value="{v}"{" checked" if i == 0 else ""}> '
                   f'{html.escape(t)}</label>' for i, (v, t) in enumerate(options))
    return f'<fieldset class="pick"><legend>pick</legend>{opts}</fieldset>'


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ajar MAP25 AFTER looks</title>
<style>
:root { --bg: #eceef1; --panel: #f8f9fb; --fg: #1a1f27; --muted: #5b6573; --line: #cfd4dc; --accent: #b3402e;
  --chip: #dfe3e9; --pick: #1f6f5c; --body: system-ui, -apple-system, "Segoe UI", sans-serif;
  --mono: ui-monospace, Menlo, Consolas, monospace; }
@media (prefers-color-scheme: dark) { :root { --bg: #14171c; --panel: #1c2027; --fg: #e6e9ee; --muted: #98a2b0;
  --line: #313844; --accent: #e8735e; --chip: #2a303a; --pick: #5fc7ad; color-scheme: dark } }
body { background: var(--bg); color: var(--fg); font: 15px/1.5 var(--body); margin: 0; padding: 24px 16px 64px; }
.wrap { max-width: 1600px; margin: 0 auto; display: flex; flex-direction: column; gap: 36px; }
h1, h2, h4 { margin: 0; font-weight: 600; }
h1 { font-size: 28px; } h2 { font-size: 20px; } h4 { font-size: 14px; }
h4 span { color: var(--accent); margin-right: 8px; font-variant-numeric: tabular-nums; }
p { margin: 0; max-width: 80ch; }
.muted { color: var(--muted); }
header { display: flex; flex-direction: column; gap: 10px; }
.choice { position: sticky; top: 0; z-index: 2; background: var(--panel); border: 1px solid var(--line);
  padding: 10px 14px; display: flex; gap: 12px; align-items: center; flex-wrap: wrap; }
.choice code { font: 14px var(--mono); user-select: all; }
.choice button { font: inherit; padding: 4px 12px; border: 1px solid var(--line); background: var(--chip);
  color: var(--fg); cursor: pointer; }
.part { display: grid; grid-template-columns: 230px minmax(0, 1fr); gap: 22px; border-top: 1px solid var(--line);
  padding-top: 20px; }
.side { display: flex; flex-direction: column; gap: 12px; }
.side ul { margin: 0; padding-left: 18px; font-size: 13.5px; }
.rows { display: flex; flex-direction: column; gap: 22px; min-width: 0; }
.row { display: flex; flex-direction: column; gap: 6px; }
.tiles { display: grid; grid-template-columns: repeat(var(--n), minmax(0, 1fr)); gap: 6px; }
figure { margin: 0; display: flex; flex-direction: column; gap: 3px; min-width: 0; }
figure img { width: 100%; height: auto; aspect-ratio: 819 / 480; display: block; border: 1px solid var(--line);
  background: var(--chip); cursor: zoom-in; }
figcaption { font-size: 12px; color: var(--muted); }
.pick { border: 1px solid var(--line); padding: 8px 10px; display: flex; flex-direction: column; gap: 4px;
  font-size: 13.5px; }
.pick legend { color: var(--pick); font-weight: 600; }
#zoom { position: fixed; inset: 0; background: rgba(0,0,0,.88); display: none; align-items: center;
  justify-content: center; z-index: 5; cursor: zoom-out; }
#zoom img { max-width: 96vw; max-height: 92vh; }
@media (max-width: 900px) { .part { grid-template-columns: 1fr; } }
</style>
</head>
<body>
<div class="wrap">
<header>
<h1>MAP25: AFTER, a look to pick</h1>
<p>AFTER looked exactly like NOW. Each row is one camera; the columns are the same place NOW (every region taken),
AFTER as it is today (the arrival's rows also THEN first: the player comes into AFTER from THEN, out of the machine's
south frame), the base (in every look: AFTER's own sky and its air, the machine hall roofless and dead, the
Institute's plates, notices and clocks eighty years old, the doors a third age older), and each look over the base.
Pick a sky and, for each group of rows, a look; the line below is the choice to hand back (tools/look25_after.py,
MIX_AFTER). Click a picture to see it large.</p>
</header>
<div class="choice"><span>the choice:</span><code id="line"></code><button id="copy" type="button">copy</button></div>
%BODY%
</div>
<div id="zoom"><img alt=""></div>
<script>
const groups = [%GROUPS%];
function line() {
  const v = k => (document.querySelector(`input[name="${k}"]:checked`) || {}).value || "0";
  return `MAP25 AFTER: sky ${v("sky")}; ` + groups.map(g => `${g} ${v(g)}`).join("; ");
}
function show() { document.getElementById("line").textContent = line(); }
document.addEventListener("change", show);
document.getElementById("copy").addEventListener("click", () => {
  const t = line();
  if (navigator.clipboard) navigator.clipboard.writeText(t).catch(() => {});
});
const zoom = document.getElementById("zoom");
document.addEventListener("click", e => {
  if (e.target.matches("figure img")) { zoom.querySelector("img").src = e.target.src; zoom.style.display = "flex"; }
  else if (e.target.closest("#zoom")) zoom.style.display = "none";
});
show();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    main(*sys.argv[1:])
