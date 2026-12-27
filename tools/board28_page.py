"""MAP28's look board, the page: rows of pictures side by side, one pick a row, the picks as one line to copy. The rows
are data (tools/board28_rows.json); a new row, option or view is added there and nowhere else. Standard library only.

    python3 tools/board28_page.py <rows.json> <picture root> <out dir>
        <out>/index.html, and every picture the rows name copied from <picture root>/<path> to <out>/<path>
A picture that is not below <picture root> is named and left out of <out>, its place on the page kept (SIZE, which every
picture of the board has): the published page holds the earlier rows' pictures, and a republish sends only what is new or
changed. So a new row is made with its own pictures alone on the disk.

rows.json: {"heading", "intro", "rows": [row, ...]}
    row     {"id", "title", "text", "options": [option, ...], "views": [view, ...]}
            and, if wanted, "part": a heading above this row and those after it; "preset": an option id, the pick already
            made: it stands in the line until the viewer picks another, and comes back when that pick is cleared
            ("preset_mark" is said at it)
    option  {"id", "label", "note", "shows", "recommended": true, "as_is": true}      (all but id and label may be left
            out; "shows": what the column's pictures are, said in its head and under each picture without a label)
    view    {"caption", "pics": {option id: picture}}                            (an option may be missing)
    picture "path.jpg", or {"src": "path.jpg", "label": "what it shows"}, or {"note": "why there is none"}, or a list
            of them (one under the other)
An option with a picture in the row is a column; its head stays at the top of the window while the row is on screen.
One with none is a pick on a line of its own above the columns.
Ids are the words of the line he copies ("MAP28 board: court=map07 ..."): a-z, 0-9, _ and -. An id that changes loses
the pick made under it. A row with neither a pick nor a preset is not in the line and is named under it.
The page is published as an artifact: one file with its own style and script, pictures by relative path, JPEG only.
"""
import html
import json
import os
import re
import shutil
import struct
import sys

SIZE = (819, 512)
ID = re.compile(r"[a-z0-9_-]+\Z")
esc = html.escape


def jpeg_size(path):
    """(width, height) of a JPEG; the page gives them to the browser so that nothing jumps as pictures load."""
    with open(path, "rb") as f:
        data = f.read()
    if data[:2] != b"\xff\xd8":
        sys.exit(f"{path}: not a JPEG")
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            break
        m = data[i + 1]
        if m == 0xFF:                                       # (a fill byte)
            i += 1
            continue
        if 0xC0 <= m <= 0xCF and m not in (0xC4, 0xC8, 0xCC):
            h, w = struct.unpack(">HH", data[i + 5:i + 9])
            return w, h
        i += 2 + struct.unpack(">H", data[i + 2:i + 4])[0]
    sys.exit(f"{path}: no size found in the JPEG")


def check_ids(what, things):
    ids = [t["id"] for t in things]
    for i in ids:
        if not ID.match(i):
            sys.exit(f"{what}: bad id {i!r}")
    if len(set(ids)) != len(ids):
        sys.exit(f"{what}: an id twice in {ids}")
    return ids


def pictures(view, option):
    p = view["pics"].get(option, [])
    return [{"src": q} if isinstance(q, str) else q for q in (p if isinstance(p, list) else [p])]


def is_column(row, option):
    return any("src" in p for v in row["views"] for p in pictures(v, option["id"]))


def head(row, o, kind=""):
    preset = row.get("preset")
    marks = (f'<span class="mark rec">{esc(row.get("preset_mark", "picked"))}</span>' if o["id"] == preset else "") + \
            ('<span class="mark rec">recommended</span>' if o.get("recommended") and not preset else "") + \
            ('<span class="mark">as it is</span>' if o.get("as_is") else "")
    note = f'<span class="note">{esc(o["note"])}</span>' if o.get("note") else ""
    if o.get("shows"):
        note += f'<span class="note">{esc(o["shows"])}</span>'
    return (f'<label class="opt{kind}"><input type="radio" name="{row["id"]}" value="{o["id"]}"'
            f'{" data-preset" if o["id"] == preset else ""}>'
            f'<span class="name">{esc(o["label"])}</span>{marks}{note}</label>')


def cell(root, used, row, view, o):
    figs = []
    for p in pictures(view, o["id"]):
        if "src" not in p:
            figs.append(f'<p class="none">{esc(p["note"])}</p>')
            continue
        src = p["src"]
        if os.path.isabs(src) or ".." in src.split("/") or not re.match(r"[\w./-]+\.jpe?g\Z", src):
            sys.exit(f"{row['id']}: {src!r} must be a .jpg path below the picture root")
        there = os.path.isfile(os.path.join(root, src))
        w, h = jpeg_size(os.path.join(root, src)) if there else SIZE
        used.add(src)
        label = p.get("label") or o.get("shows") or o["label"]
        figs.append(f'<figure><button type="button" class="pic" data-row="{row["id"]}" data-opt="{o["id"]}" '
                    f'data-cap="{esc(view["caption"])}: {esc(label)}"><img src="{src}" width="{w}" height="{h}" '
                    f'loading="lazy" alt="{esc(view["caption"])}: {esc(label)}"></button>'
                    f'<figcaption>{esc(label)}</figcaption></figure>')
    return f'<div class="cell">{"".join(figs)}</div>'


def section(root, used, n, row):
    opts, views = row["options"], row["views"]
    ids = check_ids(f"row {row['id']}", opts)
    if row.get("preset", ids[0]) not in ids:
        sys.exit(f"row {row['id']}: no option {row['preset']!r} to preset")
    for v in views:
        for k in v["pics"]:
            if k not in ids:
                sys.exit(f"row {row['id']}, {v['caption']!r}: no option {k!r}")
    cols = [o for o in opts if is_column(row, o)]
    grid = f'<div class="grid" style="--n: {len(cols)}">'
    out = [f'<h2 class="part">{esc(row["part"])}</h2>' if row.get("part") else "",
           f'<section id="row-{row["id"]}"><h2><span>{n}</span>{esc(row["title"])}</h2><p>{esc(row["text"])}</p>',
           "".join(head(row, o, " alone") for o in opts if o not in cols),
           f'<div class="heads">{grid}{"".join(head(row, o) for o in cols)}</div></div>',
           f'<div class="scroll">{grid}']
    for v in views:
        out.append(f'<h3><span>{esc(v["caption"])}</span></h3>' + "".join(cell(root, used, row, v, o) for o in cols))
    out.append("</div></div></section>")
    return "\n".join(out)


def main(rows_json, root, out):
    with open(rows_json, encoding="utf-8") as f:
        data = json.load(f)
    check_ids("rows", data["rows"])
    used = set()
    body = "\n".join(section(root, used, n, r) for n, r in enumerate(data["rows"], 1))
    page = PAGE
    for k, v in (("%HEADING%", esc(data["heading"])), ("%INTRO%", esc(data["intro"])), ("%BODY%", body)):
        page = page.replace(k, v)
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
        f.write(page)
    missing = sorted(src for src in used if not os.path.isfile(os.path.join(root, src)))
    for src in sorted(used - set(missing)):
        a, b = os.path.join(root, src), os.path.join(out, src)
        os.makedirs(os.path.dirname(b), exist_ok=True)
        if os.path.realpath(a) != os.path.realpath(b):
            shutil.copyfile(a, b)
    there = {os.path.relpath(os.path.join(d, f), out) for d, _, fs in os.walk(out) for f in fs}
    print(f"{out}/index.html: {len(data['rows'])} rows, {len(used)} pictures")
    if there - used - {"index.html"}:
        print("not used by the page any more:", " ".join(sorted(there - used - {"index.html"})))
    if missing:
        rows = {}
        for src in missing:
            rows[os.path.dirname(src)] = rows.get(os.path.dirname(src), 0) + 1
        print(f"not on the disk, only the published page has them: {len(missing)} pictures (" +
              ", ".join(f"{k}/ {n}" for k, n in sorted(rows.items())) + ")")
    if len(used) - len(missing) >= 250:
        print("OVER 250 PICTURES: one publish takes 256 files")


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>MAP28 look board</title>
<meta name="claude:search" content="A board of game screenshots for choosing how MAP28 of the game Ajar should look. Each row shows the same places in two or more versions side by side. One picks an option in each row, may add notes, and copies the line of picks at the foot of the page.">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
:root { --bg: #eceef1; --panel: #f8f9fb; --fg: #1a1f27; --muted: #5b6573; --line: #cfd4dc; --accent: #b3402e;
  --chip: #dfe3e9; --pick: #1f6f5c; --body: system-ui, -apple-system, "Segoe UI", sans-serif;
  --mono: ui-monospace, Menlo, Consolas, monospace;
  color-scheme: light; }
/* the system's setting, or the viewer's own (data-theme on the root) */
@media (prefers-color-scheme: dark) { :root:not([data-theme=light]) { --bg: #14171c; --panel: #1c2027; --fg: #e6e9ee; --muted: #98a2b0;
  --line: #313844; --accent: #e8735e; --chip: #2a303a; --pick: #5fc7ad; color-scheme: dark; } }
:root[data-theme=dark] { --bg: #14171c; --panel: #1c2027; --fg: #e6e9ee; --muted: #98a2b0;
  --line: #313844; --accent: #e8735e; --chip: #2a303a; --pick: #5fc7ad; color-scheme: dark; }
* { box-sizing: border-box; }
body { background: var(--bg); color: var(--fg); font: 15px/1.5 var(--body); margin: 0; padding: 24px 16px 64px; }
.wrap { max-width: 1680px; margin: 0 auto; display: grid; grid-template-columns: minmax(0, 1fr); gap: 40px; }
h1, h2, h3, p { margin: 0; }
h1, h2, h3 { font-weight: 600; text-wrap: balance; }
h1 { font-size: 28px; } h2 { font-size: 20px; } h3 { font-size: 14px; }
h2.part { font-size: 24px; margin-top: 16px; }
h2 span { color: var(--accent); margin-right: 8px; font-variant-numeric: tabular-nums; }
p { max-width: 80ch; }
/* a flex column, not a grid: a sticky child of a grid stays in its own cell and would not stick */
header, section, .foot { display: flex; flex-direction: column; gap: 12px; min-width: 0; }
section, .foot { border-top: 1px solid var(--line); padding-top: 20px; }
/* the heads are a scroller of their own beside the pictures' (the script keeps the two together): inside the pictures'
   scroller they could not stick to the window */
.heads { position: sticky; top: 0; z-index: 2; background: var(--bg); overflow-x: auto; scrollbar-width: none; }
.heads::-webkit-scrollbar { display: none; }
.scroll { overflow-x: auto; min-width: 0; padding-bottom: 6px; }
.grid { display: grid; grid-template-columns: repeat(var(--n), minmax(min(300px, 78vw), 1fr)); gap: 8px 10px;
  align-items: start; }
.grid > * { min-width: 0; }
.opt { align-self: stretch; display: grid; grid-template-columns: auto minmax(0, 1fr); gap: 3px 8px;
  align-content: start; padding: 10px 12px; background: var(--panel); border: 1px solid var(--line);
  border-top: 3px solid var(--line); cursor: pointer; }
.opt.alone { align-self: flex-start; border-top-width: 1px; }
.opt > * { grid-column: 2; justify-self: start; }
.opt input { grid-column: 1; grid-row: 1; margin: 4px 0 0; accent-color: var(--pick); }
.opt:has(input:checked) { border-color: var(--pick); }
button:focus-visible, textarea:focus-visible { outline: 2px solid var(--pick); outline-offset: 2px; }
.opt:has(input:focus-visible) { outline: 2px solid var(--pick); outline-offset: -2px; }
.name { font-weight: 600; }
.mark { font-size: 12px; color: var(--muted); }
.mark.rec { color: var(--pick); font-weight: 600; }
.note { font-size: 13.5px; color: var(--muted); }
h3 { grid-column: 1 / -1; margin-top: 12px; }
h3 span { position: sticky; left: 0; display: inline-block; max-width: calc(100vw - 32px); }
.none { font-size: 12.5px; color: var(--muted); }
.cell { display: grid; grid-template-columns: minmax(0, 1fr); gap: 8px; }
figure { margin: 0; min-width: 0; }
.pic { display: block; width: 100%; padding: 0; border: 1px solid var(--line); background: var(--chip);
  cursor: zoom-in; }
.pic img { display: block; width: 100%; height: auto; }
figcaption { font-size: 12.5px; color: var(--muted); padding-top: 2px; }
#line { font: 14px/1.5 var(--mono); padding: 10px 12px; background: var(--panel); border: 1px solid var(--line);
  overflow-wrap: anywhere; user-select: text; max-width: none; }
.foot label { font-weight: 600; }
.foot textarea { font: 16px/1.5 var(--body); width: 100%; padding: 8px 10px; background: var(--panel); color: var(--fg);
  border: 1px solid var(--line); resize: vertical; }
.act { display: flex; flex-wrap: wrap; gap: 8px 14px; align-items: center; }
.act button { font: inherit; padding: 6px 18px; border: 1px solid var(--pick); background: var(--pick);
  color: var(--bg); cursor: pointer; }
.act #clear { font-size: 13px; padding: 4px 12px; border-color: var(--line); background: var(--chip); color: var(--fg); }
.muted { color: var(--muted); }
#zoom { position: fixed; inset: 0; z-index: 5; background: rgba(0, 0, 0, .92); color: #e6e9ee; display: grid;
  grid-template: minmax(0, 1fr) auto / minmax(0, 1fr); gap: 8px; padding: 12px; cursor: zoom-out; }
#zoom[hidden] { display: none; }
#zoom img { width: 100%; height: 100%; object-fit: contain; min-height: 0; }
#zoom div { display: flex; gap: 12px; align-items: center; justify-content: center; text-align: center; }
#zoom button { font: inherit; padding: 4px 14px; border: 1px solid #5b6573; background: #1c2027; color: #e6e9ee;
  cursor: pointer; }
</style>
</head>
<body>
<div class="wrap">
<header>
<h1>%HEADING%</h1>
<p>%INTRO%</p>
<p class="muted">A click on a picture shows it large; the left and right arrows then go through that option's pictures
in the row, Escape or a click closes it. A click on the option you picked clears that pick; a row
that was picked earlier goes back to its earlier pick.</p>
</header>
%BODY%
<div class="foot">
<h2>Your picks</h2>
<label for="notes">Notes</label>
<textarea id="notes" rows="3" placeholder="Anything to add; it goes at the end of the line"></textarea>
<p id="line"></p>
<div class="act"><button type="button" id="copy">Copy</button><button type="button" id="clear">Clear
all picks</button><span id="said" role="status"></span></div>
<p id="owed" class="muted"></p>
</div>
</div>
<div id="zoom" role="dialog" aria-modal="true" aria-label="Picture, large" tabindex="-1" hidden>
<img id="big" alt="">
<div><button type="button" id="prev" aria-label="Previous picture">&larr;</button><span id="cap"></span><button
type="button" id="next" aria-label="Next picture">&rarr;</button></div>
</div>
<script>
const KEY = "board28b";                     // the store's key and the state's own mark: a state without it is not read
const $ = id => document.getElementById(id);
const radios = [...document.querySelectorAll(".opt input")];
const rows = [...new Set(radios.map(r => r.name))];
let state = { v: KEY, picks: {}, notes: "" };

// a kept state: only one of this KEY, and of it only what has the right shape
function clean(s) {
  const out = { v: KEY, picks: {}, notes: "" };
  if (s && s.v === KEY) {
    if (typeof s.notes === "string") out.notes = s.notes;
    for (const [k, v] of Object.entries(s.picks || {})) if (typeof v === "string") out.picks[k] = v;
  }
  return out;
}
const empty = s => !s.notes && !Object.keys(s.picks).length;
const presets = Object.fromEntries(radios.filter(r => "preset" in r.dataset).map(r => [r.name, r.value]));
// a pick of a row or an option that the page no longer has is ignored; a preset stands where there is no pick
const picked = row => radios.some(r => r.name === row && r.value === state.picks[row]) ? state.picks[row]
  : presets[row] ?? null;

function line() {
  const notes = state.notes.replace(/\\s+/g, " ").trim();
  const picks = rows.filter(picked).map(r => `${r}=${picked(r)}`);
  return "MAP28 board: " + [...picks, ...(notes ? [`notes: ${notes}`] : [])].join(" ");
}
function show() {
  for (const r of radios) r.checked = picked(r.name) === r.value;
  if ($("notes").value !== state.notes) $("notes").value = state.notes;
  $("line").textContent = line();
  const owed = rows.filter(r => !picked(r));
  $("owed").textContent = owed.length ? `No pick yet: ${owed.join(", ")}` : "Every row has a pick.";
  $("said").textContent = "";
}
function changed() {
  show();
  window.claude?.hot?.snapshot(() => state);
  try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {}
}
function start(data) {
  state = clean(data);
  if (empty(state)) {
    try { state = clean(JSON.parse(localStorage.getItem(KEY))); } catch (e) {}
  }
  show();
  window.claude?.hot?.snapshot(() => state);
}

for (const r of radios) {
  // the click comes before the change: what is picked already at the click is being clicked again. Clearing it can bring
  // a change event too, with the button off by then
  r.addEventListener("click", () => { if (picked(r.name) === r.value) { delete state.picks[r.name]; changed(); } });
  r.addEventListener("change", () => { if (r.checked) { state.picks[r.name] = r.value; changed(); } });
}
$("clear").addEventListener("click", () => { state.picks = {}; changed(); });
for (const h of document.querySelectorAll(".heads")) {
  const s = h.nextElementSibling;
  h.addEventListener("scroll", () => { s.scrollLeft = h.scrollLeft; });
  s.addEventListener("scroll", () => { h.scrollLeft = s.scrollLeft; });
}
$("notes").addEventListener("input", () => { state.notes = $("notes").value; changed(); });
$("copy").addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(line());
    $("said").textContent = "Copied.";
  } catch (e) {
    getSelection().selectAllChildren($("line"));
    $("said").textContent = "The line is selected: press Ctrl+C.";
  }
});

let set = [], at = 0, from = null;
function large(i) {
  at = (i + set.length) % set.length;
  const img = set[at].querySelector("img");
  $("big").src = img.src;
  $("big").alt = img.alt;
  $("cap").textContent = `${set[at].dataset.cap} (${at + 1} of ${set.length})`;
}
function close() {
  $("zoom").hidden = true;
  document.body.style.overflow = "";
  if (from) from.focus({ preventScroll: true });
}
for (const b of document.querySelectorAll(".pic")) b.addEventListener("click", () => {
  from = b;
  set = [...document.querySelectorAll(".pic")].filter(p => p.dataset.row === b.dataset.row && p.dataset.opt === b.dataset.opt);
  large(set.indexOf(b));
  $("zoom").hidden = false;
  document.body.style.overflow = "hidden";
  $("zoom").focus();
});
$("zoom").addEventListener("click", close);
$("prev").addEventListener("click", e => { e.stopPropagation(); large(at - 1); });
$("next").addEventListener("click", e => { e.stopPropagation(); large(at + 1); });
document.addEventListener("keydown", e => {
  if ($("zoom").hidden) return;
  if (e.key === "Escape") close();
  else if (e.key === "ArrowLeft") large(at - 1);
  else if (e.key === "ArrowRight") large(at + 1);
  else return;
  e.preventDefault();
});

window.claude?.hot?.ready ? window.claude.hot.ready(start) : start(window.claude?.hot?.data ?? {});
</script>
</body>
</html>
"""

if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
