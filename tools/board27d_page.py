"""MAP27, the study: Doom's own things before The Chasm's door, the board (tools/eve27.py study27, AJAR_DOORTEST27;
src/zscript/study27.zs; PLAN.md, "MAP27: the study, Doom's own things (Vadim, 2026-12-07; a board, nothing merged)").
tools/board27_shots.sh takes the photographs (MODE=17 PAGE=this file: `shots` keeps MODE 17's views, 0 to 17).

    python3 board27d_page.py artpng <dir>            (ajar-tools: the drawn parts as PNGs, gfx_study27.board_art)
    python3 board27d_page.py art <dir> <board>       (ajar-pil, the IWAD at /iwad/doom2.wad: <board>/art/*.png, id's
                                                     things and switches from the IWAD, the drawn parts; 4 times their
                                                     size, nearest neighbour)
    python3 board27d_page.py shots <raw dir> <out dir>
        raw's screenshots of MODE 17 (view n the n-th) -> out/view_NNN.jpg, the test's text lines (40 px) cropped off
        the top, 819 wide; every raw PNG deleted
    python3 board27d_page.py page <board>
        <board>/index.html from <board>/off (built without the study: as it is), <board>/d (D: log 1), <board>/d2 (D2:
        log 2) and <board>/art: a card a thing with its keep / leave-out pick, the views "as it is" beside "with", the
        log's pick and texts, the switch's face pick, the picks as one line at the foot. Self-contained: relative paths
    python3 board27d_page.py sheet <board> <out.jpg>
        one contact sheet of the views
"""
import glob
import html
import os
import sys

WORDS = ("No, we discussed that this should be some doom artefacts. Pillar, standard doom switch, something like "
         "that. Not clocks or something that never appeared in doom.")
WORDS2 = ("I liked Lost Soul and some doom signs from the last version though. We can leave them. So they're on the "
          "table, and some bigger ones (like pillars, or fragments of walls) nearby in the study room.")

# the log's two texts (src/zscript/study27.zs AjarStudy27Log: the same words, there broken into lines for the screen)
LOG1 = ["Door 5. Test 1. Two clocks set together. One carried through and kept there an hour. Brought back, they agree.",
        "Test 2. The ten-year door moves the clock ten years. This door does not move it at all.",
        "Test 3. Four hundred yards of line paid out through it. The line is not in the house, nor under it.",
        "So: not another year. Another place. It has no date of ours."]
LOG2 = ["Door 5. We carried a clock through and back: it kept our time. This door goes to no other year. It goes "
        "somewhere else."]

# the things by their tags (gfx_study27.THINGS' order, the switch 7th): (tag, key, id's picture, what it is in Doom,
# its editor number, where it comes from, its close view)
THINGS = [
    (1, "lamp", "TLMPA0", "Tall techno floor lamp (TechLamp)", 85, "Doom II's; it is the light on the door", 3),
    (2, "barrel", "BAR1A0", "Explosive barrel (ExplosiveBarrel)", 2035,
     "Refueling Base's and The Chasm's; here a copy that takes shots and does not explode", 4),
    (3, "skullcol", "COL6A0", "Short red pillar with skull (SkullColumn)", 37, "Doom's", 5),
    (4, "greentorch", "TGRNA0", "Tall green firestick (GreenTorch)", 45, "The Chasm's own (two in MAP24)", 6),
    (5, "greencol", "COL1A0", "Tall green pillar (TallGreenColumn)", 30, "Refueling Base's own (four in MAP10)", 7),
    (6, "bluetorch", "SMBTA0", "Short blue firestick (ShortBlueTorch)", 55, "The Chasm's own (one in MAP24)", 8),
    (7, "switch", "SW1BLUE", "A switch (SW1BLUE), sawn out of its wall with the wall round it, on a pallet", None,
     "The Chasm's own (seven in MAP24); USE throws it (SW2BLUE) with Doom's switch sound, USE again back; it does "
     "nothing else", 9),
    (8, "marble", "MARBFACE", "A block sawn out of a marble wall with its face (MARBFACE; back, ends, top MARBLE1), on "
     "a pallet", None, "Doom II's hell's own; on the dais's west side", 22),
]
# the finds on the table: (card, key, id's picture, what it is, where it comes from, its close view)
FINDS = [
    (9, "poison", "BRNPOIS", "The POISON sign, sawn out of its wall, on an easel", "The Chasm's own (BRNPOIS: eleven in "
     "MAP24); as on the last board", 19),
    (10, "screen", "COMPSTA1", "A computer screen, sawn out of its panel, on an easel", "Doom's computer station "
     "(COMPSTA1), its blue screen", 20),
    (11, "lostsoul", "SKULA1", "The lost soul's horned skull, burnt out, under a glass bell", "as on the last board, "
     "bell and all", 21),
]
FACES = [("MARBFACE", "built"), ("MARBFAC2", "the skull face"), ("SLADSKUL", "The Chasm's skull in slime (MAP24)"),
         ("SILVER3", "The Chasm's control rack (MAP24)")]
# id's switches for the face's pick (the first is the one built)
SWITCHES = [("SW1BLUE", "SW2BLUE", "The Chasm's own (MAP24: seven); built"),
            ("SW1COMP", "SW2COMP", "the grey computer panel's (MAP24: one)"),
            ("SW1COMM", "SW2COMM", "Refueling Base's (MAP10)")]
DRAWN = [("plinth_top", "a plinth's top (40 square), from above"), ("plinth_side", "a plinth's side (12 high)"),
         ("pallet_top", "the switch's pallet, from above"), ("pallet_side", "the pallet's side"),
         ("tag1", "a tag (16 by 13 on its foot)"), ("tag8", "the marble block's tag"),
         ("ft_top", "the finds' table's top (132 by 32), its cards 9 to 11 (as seen from above, the front edge below)"),
         ("ft_front", "the table's front"), ("ft_end", "the table's end"),
         ("page", "the log page on the desk (words only, by USE)")]

# (view, caption, sides): sides, the runs shown side by side
OFF, D, D2 = ("off", "as it is"), ("d", "with"), ("d2", "with (log 2)")
VIEWS = [
    (0, "the first sight, from the way in (id's door 69, an arch on the eve)", (OFF, D)),
    (1, "The Chasm's door and the rows of things beside it, from the way in", (OFF, D)),
    (2, "The Chasm's door from 96 before it, in the techno lamp's light", (OFF, D)),
    (12, "the rows from before The Chasm's door", (OFF, D)),
    (11, "a tag close (thing 2's, the barrel's)", (OFF, D)),
    (9, "thing 7: the switch on its pallet", (OFF, D)),
    (10, "thing 7: the switch thrown by USE (SW2BLUE)", (D,)),
    (13, "the log page on the room's desk", (OFF, D)),
    (14, "USE on the page: log 1's first entry; log 2's one entry", (D, D2)),
    (15, "USE again: log 1's second entry; log 2's one entry again", (D, D2)),
    (16, "from the cross-shaped hall, looking in through the arch", (OFF, D)),
    (17, "the cave, where The Chasm's door leans as it is; with the study, bare", (OFF, D)),
    (23, "from the way in, looking to the dais: the rows, the marble block behind them (the table is out of sight "
         "from here, behind the lamp)", (OFF, D)),
    (18, "the finds' table, from before it", (OFF, D)),
]
SHOTS = sorted({v for v, _, _ in VIEWS} | {t[6] for t in THINGS} | {f[5] for f in FINDS})


def artpng(d):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import gfx_study27 as S
    S.board_art(d)
    print(f"{d}: {len(S.PARTS)} drawn parts")


def art(d, board):
    from PIL import Image
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import iwad_sheet
    w = iwad_sheet.W("/iwad/doom2.wad")
    out = os.path.join(board, "art")
    os.makedirs(out, exist_ok=True)

    def save(im, name, k=4):
        bg = Image.new("RGBA", im.size, (122, 116, 102, 255))          # a wall's grey behind a thing
        bg.alpha_composite(im.convert("RGBA"))
        bg.convert("RGB").resize((im.width * k, im.height * k), Image.NEAREST).save(os.path.join(out, f"{name}.png"))
    for _, key, pic, *_r in THINGS:
        if key not in ("switch", "marble"):          # (their faces are textures: SWITCHES, FACES)
            save(w.pic(pic)[0], key)
    for a, b, _ in SWITCHES:
        save(w.texture(a), a, 2)
        save(w.texture(b), b, 2)
    for a, _ in FACES:
        save(w.texture(a), a, 2)
    # the finds as the game composes them (gfx_study27 SLAB: the back, id's cut, the front)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import gfx_study27 as S

    def cut(name, x, y, cw, ch, blend=None):
        im = (w.texture(name) or w.pic(name)[0]).convert("RGBA").crop((x, y, x + cw, y + ch))
        if blend:
            c, a = blend
            dark = Image.blend(im, Image.new("RGBA", im.size, c + (255,)), a)
            dark.putalpha(im.getchannel("A"))
            im = dark
        return im
    pw, ph, sx, sy = S.POISON
    qw, qh, qx, qy = S.SCREEN
    kw, kh, ky = S.SKULL
    for key, back, inner, at, front in (
            ("poison", "AJYPE", cut("BRNPOIS", sx, sy, pw, ph), S.POISON_AT, "AJYPP"),
            ("screen", "AJYPE", cut("COMPSTA1", qx, qy, qw, qh), S.SCREEN_AT, "AJYPS"),
            ("lostsoul", "AJYSB", cut("SKULA1", 0, ky, kw, kh, ((36, 30, 26), 0.66)), S.SKULL_AT, "AJYSF")):
        im = Image.open(os.path.join(d, f"{back}.png")).convert("RGBA")
        im.alpha_composite(inner, at)
        im.alpha_composite(Image.open(os.path.join(d, f"{front}.png")).convert("RGBA"))
        save(im, key)
    for key, _ in DRAWN:
        save(Image.open(os.path.join(d, f"{key}.png")), key)
    print(f"{out}: {len(os.listdir(out))} pictures")


def shots(raw, out):
    from PIL import Image
    os.makedirs(out, exist_ok=True)
    names = sorted(glob.glob(os.path.join(raw, "Screenshot_*.png")))
    for v in SHOTS:
        if v >= len(names):
            continue
        im = Image.open(names[v]).convert("RGB")
        im = im.crop((0, 40, im.width, im.height))
        im = im.resize((819, round(im.height * 819 / im.width)), Image.LANCZOS)
        im.save(os.path.join(out, f"view_{v:03d}.jpg"), quality=86)
    for p in glob.glob(os.path.join(raw, "*.png")):
        os.remove(p)
    print(f"{out}: {len(glob.glob(os.path.join(out, 'view_*.jpg')))} views of {len(names)} shots")


def fig(board, side, label, v, cap):
    e = html.escape
    rel = f"{side}/view_{v:03d}.jpg"
    if not os.path.exists(os.path.join(board, rel)):
        return ""
    return (f'<figure><a href="{rel}"><img src="{rel}" alt="{e(cap)}, {e(label)}" loading="lazy"></a>'
            f'<figcaption>{e(label)} <span>view {v}</span></figcaption></figure>')


def page(board):
    e = html.escape
    things = []
    for tag, key, pic, what, ed, where, v in THINGS + [(n, k, p, wh, None, fr, v) for n, k, p, wh, fr, v in FINDS]:
        if tag == 9:
            things.append('</section><section class="part"><h2>On the finds\' table, each behind its card</h2>')
        img = f"art/{'SW1BLUE' if key == 'switch' else 'MARBFACE' if key == 'marble' else key}.png"
        ed_s = f", editor number {ed}" if ed else ""
        pick = "".join(f'<label><input type="radio" name="t{tag}" value="{p}"{" checked" if p == "keep" else ""}> {p}'
                       f'</label>' for p in ("keep", "leave out"))
        things.append(f'<section class="thing"><div class="id"><span class="tag">{tag}</span>'
                      f'<img class="spr" src="{img}" alt="{e(what)}"></div><div class="txt"><h3>{e(what)}</h3>'
                      f'<p class="muted">id\'s {e(pic)}{e(ed_s)}. {e(where)}.</p>'
                      f'<fieldset class="pick" data-key="{key}"><legend>thing {tag}</legend>{pick}</fieldset></div>'
                      f'<div class="pair">{fig(board, "off", "as it is", v, what)}{fig(board, "d", "with", v, what)}'
                      f'</div></section>')
    rows = []
    for v, cap, sides in VIEWS:
        rows.append(f'<div class="cam"><p class="cap">{e(cap)}</p><div class="pair">'
                    f'{"".join(fig(board, s, l, v, cap) for s, l in sides)}</div></div>')
    drawn = "".join(f'<figure class="art"><img src="art/{k}.png" alt="{e(c)}"><figcaption>{e(c)}</figcaption></figure>'
                    for k, c in DRAWN)
    sw = "".join(f'<figure class="art"><div class="two"><img src="art/{a}.png" alt="{a}"><img src="art/{b}.png" '
                 f'alt="{b}"></div><figcaption><label><input type="radio" name="face" value="{a}"'
                 f'{" checked" if i == 0 else ""}> {a} / {b}: {e(c)}</label></figcaption></figure>'
                 for i, (a, b, c) in enumerate(SWITCHES))
    faces = "".join(f'<figure class="art"><img src="art/{a}.png" alt="{a}"><figcaption><label><input type="radio" '
                    f'name="mface" value="{a}"{" checked" if i == 0 else ""}> {a}: {e(c)}</label></figcaption></figure>'
                    for i, (a, c) in enumerate(FACES))
    logpick = "".join(f'<label><input type="radio" name="log" value="{v}"{" checked" if v == "log 1" else ""}> {v}'
                      f'</label>' for v in ("log 1", "log 2", "none"))
    body = PAGE.replace("%WORDS%", e(WORDS)).replace("%WORDS2%", e(WORDS2)).replace("%FACES%", faces).replace("%THINGS%", "\n".join(things)).replace("%VIEWS%", "\n".join(rows))
    body = body.replace("%DRAWN%", drawn).replace("%SWITCHES%", sw).replace("%LOGPICK%", logpick)
    body = body.replace("%LOG1%", "".join(f"<li>{e(t)}</li>" for t in LOG1))
    body = body.replace("%LOG2%", "".join(f"<li>{e(t)}</li>" for t in LOG2))
    with open(os.path.join(board, "index.html"), "w") as f:
        f.write(body)
    n = sum(len(fs) for _, _, fs in os.walk(board))
    print(f"{board}/index.html: {len(THINGS)} things, {len(VIEWS)} cameras; {n} files in the folder")


def sheet(board, out):
    from PIL import Image, ImageDraw
    lines = []
    for tag, key, pic, what, _, _, v in THINGS + [(n, k, p, wh, None, fr, v) for n, k, p, wh, fr, v in FINDS]:
        lines.append((f"{tag}: {what}, view {v} (as it is | with)", [("off", v), ("d", v)]))
    for v, cap, sides in VIEWS:
        lines.append((f"view {v}: {cap} ({' | '.join(l for _, l in sides)})", [(s, v) for s, _ in sides]))
    tw, lh, th = 400, 18, 250
    S = Image.new("RGB", (2 * tw + 12, len(lines) * (th + lh + 6) + 4), (34, 34, 34))
    d = ImageDraw.Draw(S)
    for k, (label, ims) in enumerate(lines):
        y = 4 + k * (th + lh + 6)
        d.text((4, y + 2), label, fill=(255, 255, 0))
        for j, (side, v) in enumerate(ims):
            p = os.path.join(board, side, f"view_{v:03d}.jpg")
            if os.path.exists(p):
                im = Image.open(p)
                S.paste(im.resize((tw, round(im.height * tw / im.width))), (4 + j * (tw + 4), y + lh))
    S.save(out, quality=85)
    print(f"{out}: {len(lines)} rows")


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MAP27: the study, Doom's own things</title>
<style>
:root { --bg: #eceef1; --panel: #f8f9fb; --fg: #1a1f27; --muted: #5b6573; --line: #cfd4dc; --accent: #b3402e;
  --chip: #dfe3e9; --pick: #1f6f5c; --body: system-ui, -apple-system, "Segoe UI", sans-serif;
  --mono: ui-monospace, Menlo, Consolas, monospace; }
@media (prefers-color-scheme: dark) { :root { --bg: #14171c; --panel: #1c2027; --fg: #e6e9ee; --muted: #98a2b0;
  --line: #313844; --accent: #e8735e; --chip: #2a303a; --pick: #5fc7ad; color-scheme: dark } }
body { background: var(--bg); color: var(--fg); font: 15px/1.5 var(--body); margin: 0; padding: 24px 16px 64px; }
.wrap { max-width: 1500px; margin: 0 auto; display: flex; flex-direction: column; gap: 28px; }
h1, h2, h3 { margin: 0; font-weight: 600; }
h1 { font-size: 28px; } h2 { font-size: 20px; } h3 { font-size: 15px; }
p { margin: 0; max-width: 85ch; }
.muted { color: var(--muted); }
header { display: flex; flex-direction: column; gap: 10px; }
blockquote { margin: 0; padding: 10px 14px; border-left: 4px solid var(--accent); background: var(--panel);
  font-size: 17px; max-width: 85ch; }
section.part { display: flex; flex-direction: column; gap: 14px; border-top: 1px solid var(--line); padding-top: 18px; }
.thing { display: grid; grid-template-columns: 170px 260px minmax(0, 1fr); gap: 16px; align-items: start;
  border-top: 1px solid var(--line); padding-top: 12px; }
.id { display: flex; gap: 8px; align-items: flex-end; }
.tag { font: 600 22px var(--mono); color: var(--accent); }
.spr { image-rendering: pixelated; max-height: 260px; max-width: 140px; border: 1px solid var(--line); }
.txt { display: flex; flex-direction: column; gap: 8px; }
.pair { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 6px; }
figure { margin: 0; display: flex; flex-direction: column; gap: 3px; min-width: 0; }
figure img { width: 100%; height: auto; display: block; border: 1px solid var(--line); background: var(--chip);
  cursor: zoom-in; }
figcaption { font-size: 12px; color: var(--muted); }
figcaption span { float: right; }
.cam .cap { font-size: 13.5px; margin-bottom: 3px; }
.arts { display: flex; flex-wrap: wrap; gap: 16px; align-items: flex-end; }
.art img { image-rendering: pixelated; width: auto; max-width: 100%; cursor: default; }
.two { display: flex; gap: 6px; }
.pick { border: 1px solid var(--line); padding: 6px 10px; display: flex; gap: 14px; flex-wrap: wrap; font-size: 13.5px; }
.pick legend { color: var(--pick); font-weight: 600; }
.log { background: var(--panel); border: 1px solid var(--line); padding: 10px 12px; font-size: 13.5px; max-width: 85ch; }
.log ol { margin: 4px 0 10px; padding-left: 20px; }
.foot { border-top: 1px solid var(--line); padding-top: 18px; display: flex; flex-direction: column; gap: 8px; }
.foot textarea { font: 14px var(--mono); width: 100%; box-sizing: border-box; padding: 8px; background: var(--panel);
  color: var(--fg); border: 1px solid var(--line); resize: vertical; }
#zoom { position: fixed; inset: 0; background: rgba(0,0,0,.88); display: none; align-items: center;
  justify-content: center; z-index: 5; cursor: zoom-out; }
#zoom img { max-width: 96vw; max-height: 92vh; }
@media (max-width: 1000px) { .thing { grid-template-columns: 1fr; } }
</style>
</head>
<body>
<div class="wrap">
<header>
<h1>MAP27: the study, Doom's own things</h1>
<blockquote>%WORDS%<br><span class="muted">Vadim, 2026-12-07, on the door's tests A to D</span></blockquote>
<blockquote>%WORDS2%<br><span class="muted">Vadim, the same day, after</span></blockquote>
<p>So the clocks, the station, the reel, the gauges, the time ruler, the sketches, the rack, the work lamps and the
invented finds (the rock, the slime jar, the torch) are gone. What stands is D's idea: The Chasm's door in a room of
its own (the console room behind id's door 69, an arch on the eve, its switchboard, recorder, cabinets and desk as they
are), the Institute examining what lies behind it, and what was brought back through it, all of it Doom's own. On the
floor the big things: id's things as Doom draws them, each on a low plinth of the Institute's khaki steel with a
numbered tag, and two fragments of Doom's walls on pallets (The Chasm's switch, the marble face). They stand in three
short rows north of the way to the door, facing the way in (not an arc before the door: the lift's line is 72 south
of it, and the way in runs east of it), the marble block on the dais. On the last board's trestle table, against the
dais's east wall, the small things behind their cards: the POISON sign and the lost soul under its bell as they were,
and a computer screen sawn out of its panel. The barrel is a copy that takes shots and does not explode; the switch
flips and does nothing else; the lamp lights the door. The log page lies on the desk, words only, read by USE. Each
camera "as it is" beside "with"; a pick for each thing, for the log and for the two fragments' faces; the picks as one
line at the foot.</p>
</header>
<section class="part"><h2>On the floor, each on its plinth or pallet</h2>
%THINGS%
</section>
<section class="part"><h2>The marble block's face</h2>
<p>Built: MARBFACE, the marble wall with the demon's face (at half size, 64 square). Others of id's, as they are in the
IWAD:</p>
<div class="arts">%FACES%</div>
</section>
<section class="part"><h2>The switch's face</h2>
<p>Built: The Chasm's own switch (a skull in a frame on the blue computer wall, its eyes lit red when thrown). If a
plainer, more "standard" Doom switch reads better, two others of id's (both as they are in the IWAD, thrown beside):</p>
<div class="arts">%SWITCHES%</div>
</section>
<section class="part"><h2>The study</h2>
%VIEWS%
</section>
<section class="part"><h2>The log page</h2>
<fieldset class="pick"><legend>the log</legend>%LOGPICK%</fieldset>
<div class="log"><h3>Log 1 (four entries, one a USE; the fifth USE the first again)</h3><ol>%LOG1%</ol>
<h3>Log 2 (one entry, every USE)</h3><ol>%LOG2%</ol></div>
</section>
<section class="part"><h2>The Institute's parts, drawn (4 times their size)</h2>
<div class="arts">%DRAWN%</div>
</section>
<div class="foot"><h2>The picks</h2><textarea id="line" rows="2" readonly></textarea></div>
</div>
<div id="zoom"><img alt=""></div>
<script>
function line() {
  const v = k => (document.querySelector(`input[name="${k}"]:checked`) || {}).value || "";
  const keep = [], out = [];
  document.querySelectorAll("fieldset[data-key]").forEach(f => {
    const n = f.querySelector("legend").textContent.replace("thing ", "");
    ((f.querySelector("input:checked") || {}).value === "leave out" ? out : keep).push(n + " " + f.dataset.key);
  });
  const log = v("log"), sw = {"log 1": "D", "log 2": "D2", "none": "D0"}[log];
  return `MAP27 the study: keep ${keep.join(", ") || "nothing"}; leave out ${out.join(", ") || "nothing"}; ` +
    `${log === "none" ? "no log page" : log}; the switch's face ${v("face")}; the marble block's face ${v("mface")} ` +
    `(AJAR_DOORTEST27=${sw})`;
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
