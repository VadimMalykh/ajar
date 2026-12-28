"""MAP34's look board, the page: every view of the tour (map34looktest.zs) as it is and in the three looks, side by side,
a pick for each of the four groups, the picks as one line to copy. Standard library only.

    python3 tools/board34_page.py <board> <out dir>
        <board>/0..3/view_NN.jpg (tools/board34_shots.sh) are copied to <out>/0..3/, <out>/index.html is written
        (0, "as it is": a package made with AJAR_LOOK34=0, the plain level; unset is look 2, picked from this page 2026-12-28)

One file with its own style and script, pictures by relative path, nothing kept in the browser (a reload forgets the
picks: the page says so). A new view: a caption here, in its group."""
import html
import os
import shutil
import sys

from board28_page import jpeg_size

LOOKS = (("0", "As it is", "as it is"), ("1", "1, the proving ground", "1"), ("2", "2, the animal house", "2"),
         ("3", "3, the recording room", "3"))
BASE = (
    "The tank in the specimen room is a steel and glass tank with the figure standing in it; forty years on, its base and shards.",
    "The dead specimen is a heap of its own bones on the floor: horned skull, ribs, the gun arm and the metal leg rusted.",
    "The feed valve is an iron hand wheel on a pipe that runs to the tank, and it turns.",
    "Where to stand as bait is a lit yellow and black patch under a hanging sign, STAND HERE.",
    "The slow hall shows that it is slow: something falls there, and hangs in the air as it falls.",
    "The rig's far board is more than twice as wide, and its six rows can be read from the START lever.",
    "Over every post of the rig hangs a lamp with the post's name; the figure on SPAN stands lit before a dark screen.",
    "Round every post's mark on the floor is a painted square with the post's name.",
    "The arms hatch is a counter window with a steel frame and mesh, in the room's own wall.",
    "The weapons in the hatch and on the rack are full size and lit, none hidden behind another.",
)
ABOUT = (
    ("1", "The proving ground", "Machine green, cream and brass plates; gauges, banded pipes, hazard stripes at every edge and cage.",
     "The slow hall's sign: a leaking pipe, its drops hanging in a string over a puddle."),
    ("2", "The animal house", "As the keepers ran it: feed trolleys, feeding cards, catch poles, hose reels, clawed steel and old straw in the pit.",
     "The slow hall's sign: a torn feed sack, its grain hanging over a heap."),
    ("3", "The recording room", "Everything is filmed and taped: cameras on the posts and cages, tape reels, lamp boards, trunking along the walls.",
     "The slow hall's sign: a broken lamp hanging by one chain, its sparks slow in the air."),
)
# (id, the words in the line he copies, title, what is in it, ((view, caption), ..))
GROUPS = (
    ("joins", "hatch and passages", "The hatch, the passages and the way out",
     "Where the arms are left at the start, the passages between the rooms, and where the arms are given back.", (
         (1, "The arms hatch behind the start, from the middle of the room"),
         (2, "The hatch close, with what was carried in"),
         (3, "The hatch from the side"),
         (42, "The passage between the specimen room and the rig"),
         (43, "The passage behind the rig"),
         (44, "The same passage round the corner, toward the slow hall"),
         (45, "The small room before the slow hall"),
         (46, "The way out, with the rack of arms"),
         (47, "The rack close"),
         (48, "The exit door"))),
    ("spec", "specimen room", "The specimen room",
     "The hall with the bait's places, the creature's cell, and the valve room now and forty years back.", (
         (4, "The hall as one comes in, looking to the first bait's place"),
         (5, "The hall as one comes in, looking along its side"),
         (6, "The first bait's place, with the blast shutter beside it"),
         (7, "The cell from the hall, the creature in it"),
         (8, "The corner of the hall by the way in"),
         (9, "The cell with the creature starved: its bones, from the hall"),
         (10, "The same bones from the other side"),
         (11, "The far hall from the cell's mouth, the second bait's place"),
         (12, "The far hall: the second blast shutter and the way to the valve room"),
         (13, "The valve room now: the valve, the pipe, what is left of the tank"),
         (14, "The valve now, close"),
         (15, "The valve room forty years back: the tank, from the doorway"),
         (16, "The tank forty years back, from across the room"),
         (17, "Forty years back: the valve and its pipe to the tank"),
         (18, "The valve forty years back, close"))),
    ("rig", "rig", "The rig",
     "The test hall with six posts, the pit, the galleries and the booth, now and forty years back.", (
         (19, "From the START lever toward the far board"),
         (20, "Post STAIR: its lever, sign and mark, the crew board beside it"),
         (21, "Over the pit from the start side"),
         (22, "From under the far board, back to the start side"),
         (23, "The far board from below"),
         (24, "Along the gallery to post BRIDGE 2"),
         (25, "Post BRIDGE 2 close"),
         (26, "The booth from its way in, post SHUTTER"),
         (27, "The booth from across the gap"),
         (28, "Post BRIDGE 1 on its gallery"),
         (29, "Post BOOTH DOOR at the end of its gallery"),
         (30, "Post SPAN with a figure on it, seen through a clocked doorway"),
         (31, "Post SPAN through the other clocked doorway"),
         (32, "The hall forty years back"),
         (33, "Post SPAN forty years back, close"))),
    ("end", "end hall", "The end hall",
     "The slow hall with the two cages, the sealed room and the way out.", (
         (34, "The hall as one drops in"),
         (35, "Near what falls slowly in it (as it is, nothing does)"),
         (36, "The wall with latch A and the glass, seen across the hall"),
         (37, "The Cyberdemon's cage"),
         (38, "The Revenant's cage"),
         (39, "The sealed room through the glass"),
         (40, "The way out and its three lamps"),
         (41, "The last turn of the passage, latch B"))),
)
esc = html.escape


def tile(board, out, view, look, caption):
    n, label, _ = look
    src = f"{n}/view_{view:02d}.jpg"
    os.makedirs(os.path.join(out, n), exist_ok=True)
    w, h = jpeg_size(os.path.join(board, src))
    shutil.copyfile(os.path.join(board, src), os.path.join(out, src))
    return (f'<figure><button type="button" class="pic" data-cap="{esc(caption)}" data-look="{esc(label)}">'
            f'<img src="{src}" width="{w}" height="{h}" loading="lazy" alt="{esc(caption)}: {esc(label.lower())}"></button>'
            f'<figcaption>{esc(label)}</figcaption></figure>')


def section(board, out, g):
    gid, word, title, text, views = g
    picks = "".join(f'<label for="pick-{gid}-{n}"><input type="radio" id="pick-{gid}-{n}" name="{gid}" value="{esc(value)}" '
                    f'data-word="{esc(word)}">{esc(label)}</label>' for n, label, value in LOOKS)
    rows = "".join(f'<h3>{esc(c)}</h3><div class="row">{"".join(tile(board, out, v, k, c) for k in LOOKS)}</div>' for v, c in views)
    return (f'<section id="{gid}"><h2>{esc(title)}</h2><p>{esc(text)}</p>'
            f'<fieldset><legend>Your pick for: {esc(word)}</legend>{picks}</fieldset>{rows}</section>')


def main(board, out):
    seen = sorted(v for g in GROUPS for v, _ in g[4])
    assert seen == list(range(1, 49)), "a view without a caption, or twice"
    if os.path.exists(out):
        for n, *_ in LOOKS:
            shutil.rmtree(os.path.join(out, n), ignore_errors=True)
    os.makedirs(out, exist_ok=True)
    page = PAGE
    for k, v in (("%BASE%", "".join(f"<li>{esc(s)}</li>" for s in BASE)),
                 ("%LOOKS%", "".join(f"<div><h3>{n}. {esc(name)}</h3><p>{esc(a)}<br>{esc(b)}</p></div>" for n, name, a, b in ABOUT)),
                 ("%BODY%", "\n".join(section(board, out, g) for g in GROUPS)),
                 ("%LINE%", ", ".join(f"{g[1]}: ?" for g in GROUPS))):
        page = page.replace(k, v)
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
        f.write(page)
    n = sum(len(fs) for _, _, fs in os.walk(out))
    print(f"{out}/index.html: {n} files in all")
    assert n < 250


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Ajar: MAP34's look</title>
<meta name="claude:search" content="A board of screenshots of one level of the game Ajar, MAP34, in three dressings and as it is now. The same 48 places are shown four times side by side, in four parts of the level. One compares them, picks a dressing for each part, and copies the line of picks at the foot of the page.">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
:root { --bg: #eceef1; --panel: #f8f9fb; --fg: #1a1f27; --muted: #566070; --line: #cfd4dc; --pick: #1f6f5c;
  color-scheme: light; }
@media (prefers-color-scheme: dark) { :root:not([data-theme=light]) { --bg: #14171c; --panel: #1c2027; --fg: #e6e9ee;
  --muted: #98a2b0; --line: #313844; --pick: #5fc7ad; color-scheme: dark; } }
:root[data-theme=dark] { --bg: #14171c; --panel: #1c2027; --fg: #e6e9ee; --muted: #98a2b0; --line: #313844;
  --pick: #5fc7ad; color-scheme: dark; }
* { box-sizing: border-box; }
body { margin: 0; padding: 24px 16px 64px; background: var(--bg); color: var(--fg);
  font: 15px/1.5 system-ui, -apple-system, "Segoe UI", sans-serif; }
main { max-width: 1760px; margin: 0 auto; }
h1, h2, h3, p, ol { margin: 0; }
h1 { font-size: 28px; } h2 { font-size: 22px; } h3 { font-size: 15px; }
h1, h2, h3 { font-weight: 600; text-wrap: balance; }
p, li { max-width: 84ch; }
header { display: grid; gap: 14px; }
ol { padding-left: 24px; }
.looks { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(320px, 100%), 1fr)); gap: 14px 28px; }
section, footer { border-top: 1px solid var(--line); margin-top: 36px; padding-top: 20px; }
/* the pick stays at the top of the window while its part is on screen */
fieldset { position: sticky; top: 0; z-index: 1; display: flex; flex-wrap: wrap; gap: 4px 22px; margin: 12px 0 0;
  padding: 8px 0; border: 0; border-bottom: 1px solid var(--line); background: var(--bg); min-width: 0; }
legend { float: left; padding: 0; font-weight: 600; }
fieldset label { cursor: pointer; }
fieldset label:has(input:checked) { color: var(--pick); font-weight: 600; }
input { accent-color: var(--pick); margin: 0 7px 0 0; }
section h3 { margin: 20px 0 6px; }
.row { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 8px; }
@media (max-width: 900px) { .row { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
figure { margin: 0; min-width: 0; }
.pic { display: block; width: 100%; padding: 0; border: 1px solid var(--line); background: var(--panel); cursor: zoom-in; }
.pic img { display: block; width: 100%; height: auto; }
figcaption, .muted { font-size: 13px; color: var(--muted); }
button:focus-visible, input:focus-visible { outline: 2px solid var(--pick); outline-offset: 2px; }
footer { display: grid; gap: 12px; justify-items: start; }
#line { padding: 10px 12px; background: var(--panel); border: 1px solid var(--line); user-select: text;
  font: 14px/1.5 ui-monospace, Menlo, Consolas, monospace; overflow-wrap: anywhere; }
#copy { font: inherit; padding: 6px 18px; border: 0; background: var(--pick); color: var(--bg); cursor: pointer; }
dialog { width: 100vw; height: 100dvh; max-width: none; max-height: none; margin: 0; padding: 12px; border: 0;
  background: #0b0d10; color: #e6e9ee; cursor: zoom-out; }
dialog[open] { display: grid; grid-template-rows: minmax(0, 1fr) auto; gap: 8px; }
dialog img { width: 100%; height: 100%; min-height: 0; object-fit: contain; }
dialog p { justify-self: center; text-align: center; }
</style>
</head>
<body>
<main>
<header>
<h1>Ajar: MAP34's look</h1>
<p>MAP34, Borrowed Time, in three dressings. The same 48 places are shown as they are now and in each look. Pick one for
each of the four parts; they can be mixed. Nothing of how the level plays is changed.</p>
<h2>What every look has</h2>
<p>The Institute's walls, floors and ceilings in place of the plain ones: new forty years back, worn now. And ten mends:</p>
<ol>%BASE%</ol>
<h2>The three looks</h2>
<div class="looks">%LOOKS%</div>
<p class="muted">A click on a picture shows it large. The left and right arrow keys then go through the same place in the
four versions; Escape or a click closes it.</p>
</header>
%BODY%
<footer>
<h2>Your picks</h2>
<p id="line">%LINE%</p>
<button type="button" id="copy">Copy</button>
<p id="said" class="muted" role="status">The page does not keep the picks: copy the line before you close it.</p>
<p>Known not to work in any look: the figure on post SPAN, seen through the clocked doorway, stays small.</p>
</footer>
</main>
<dialog id="large" aria-label="Picture, large"><img id="big" alt=""><p id="cap"></p></dialog>
<script>
const $ = id => document.getElementById(id);
const radios = [...document.querySelectorAll("fieldset input")];
const groups = [...new Set(radios.map(r => r.name))];

function show() {
  $("line").textContent = groups.map(g => {
    const own = radios.filter(r => r.name === g);
    return `${own[0].dataset.word}: ${(own.find(r => r.checked) || { value: "?" }).value}`;
  }).join(", ");
}
for (const r of radios) r.addEventListener("change", show);
show();

$("copy").addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText($("line").textContent);
    $("said").textContent = "Copied.";
  } catch (e) {
    getSelection().selectAllChildren($("line"));
    $("said").textContent = "The line is selected: press Ctrl+C.";
  }
});

let set = [], at = 0;
function large(i) {
  at = (i + set.length) % set.length;
  const img = set[at].querySelector("img");
  $("big").src = img.getAttribute("src");
  $("big").alt = img.alt;
  $("cap").textContent = `${set[at].dataset.look}: ${set[at].dataset.cap}`;
}
for (const b of document.querySelectorAll(".pic")) b.addEventListener("click", () => {
  set = [...b.closest(".row").querySelectorAll(".pic")];
  large(set.indexOf(b));
  $("large").showModal();
});
$("large").addEventListener("click", () => $("large").close());
$("large").addEventListener("keydown", e => {
  if (e.key === "ArrowLeft") large(at - 1);
  else if (e.key === "ArrowRight") large(at + 1);
  else return;
  e.preventDefault();
});
</script>
</body>
</html>
"""

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
