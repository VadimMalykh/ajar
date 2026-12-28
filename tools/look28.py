"""MAP28's looks (PLAN.md "Look: MAP28 (started 2026-12-26)"): five places of "Return to Depot" that a look board offers in
three looks, group by group. Nothing of the puzzle: no door, frame, switch, monster or pick-up moves, no way is narrower
than 48 where he walks.

AJAR_LOOK28: unset or "mix" the table MIX below; a digit that look in every group (0: the level as it is); or by group,
"road=1,cellar=2" (what is not named: 0). With every group 0 chosen() is None, no look's module is imported and the
level is byte for byte as without this file. Asked by MAP28's own generator alone (tools/map_return.py), which hands
the Look down as an argument (map_return_hill.build / piece / cellar / low_road, map_return_depot.build): MAP07 and MAP29
import those files and never ask.

A look is one module, tools/gfx_look28_<n>.py: data (which picture where, which body where) and the pictures' painters.
  NAME                          for the board
  PICS = {name: (kind, w, h, fn)}
      kind "tile": a wall 64 wide laid by its place in the world (a sector's wall or side); "wall": any other wall picture
      (a piece of its own, a body's side, a masked plane); "flat". w, h in map units; fn(out) returns the picture, an
      object with w, h and png(), at any whole scale (2 is right: twice the size, put together in textures.txt).
      Names: "AJ28" + the look's digit + three letters. Only what the map wears is drawn.
  ROAD, CELLAR, LANE, WAY, STORE  the groups' slots; those with two times are {THEN: slots, NOW: slots}
The slots (the functions below that read them say more):
  ROAD    wall (tile, 96 high from the ceiling; at a band the ceiling is lower and so is the picture), floor, kerb (flat, 8
          wide at the channel), kerbside (tile, 8 high), ceil (flat, its courses along x), step (tile, the bands' faces,
          its foot at the band's edge); bands [(width from the wall, how much lower, flat)], the inner first; fitting (None,
          or the flat of a lamp in the ceiling over the walkway: AJLITE as it is); floats [(from s, to s, out1, out2, z1, z2,
          side, flat)] things on the walkway's wall, s along it from the ravine (0..1664), out from the wall, z over the
          floor; pictures [(s, width, name)] pieces of that wall; ribs [(s, width, lower, flat)] across the whole road;
          stair dict(wall, side, floor, ceil) of the squeeze stair at its lower end
  CELLAR  wall (64 by 144: the cellar's bay, laid from the corner's middle so that each wall has whole bays), raw (tile,
          96: landing, ramp), plain (tile, 96, repeats: under the landing, the way under the sill), shaft (tile, 96,
          repeats), riser (tile, the ramp's rises), floor, landfloor (flat, the hoist's bay), ceil, rampceil (flats);
          bodies; NOW also hole (tile, 176: the fallen bay's edge), heap dict(B, E: 64 square faces; T, W: flats), fallside (tile, 96: the
          fallen landing's broken sides and the sill's stub's), light (how dark it gets away from the hole: 116 as it is); THEN also button (32 by 96), notice (48 by 96): the hoist's call button
          and its notice on the landing's wall
          both, if wanted: pictures [(p, q, name, part, top)] pieces of any wall of the cellar, the landing or the ramp in
          map_return_hill's numbers, p on the left as one faces it (part "mid" if left out, or "top" / "bottom"; top the
          height of the picture's first row, the room's ceiling if left out)
          THEN also landing, bodies in the hoist's landing and over its sill, from the landing's floor (hung ones: nothing solid)
  LANE    wall (tile, 256: the whole height, the sky to the ground), ground (flat), rails (96 by 256: the hoist's rails on
          this wall; THEN the low road's mouth is open in it 64..160 down from the top), THEN shopdoor
          (96 by 256: the shop's locked door in this wall, the leaf its lowest 96), north, south, west [(from, to,
          name)] pieces of those walls (x or y in map_return_depot's numbers), bodies, planes; NOW broken (16 by 256), if
          wanted: the wall's thickness at the two ends of the shop's breach, and inner [(p, q, name, part, top)] the walls inside it,
          the ruin's: p on the left as one faces it, part and top as Place.wall's (top the first row's height),
          and halt (384 by 256): the halt's wall at the lane's east end, its left the lane's north end (left out: the level's brick)
  WAY     windows dict(at [(side, y1, y2)], sill, head, deep, frame, night, side, flat), pictures [(side, y1, y2, name)],
          bodies, planes; side "w" or "e"; windows may name `under`, a picture for the wall under them (a dado that runs on)
  STORE   niche dict(box, floor, flat, side, layers [(y, name)], back, cheek) behind the counter, pictures [(wall, from, to,
          name)] (112 high; wall "n", "s", "w", "e"), counter (side, flat) or None (as it is), light (120
          NOW, 144 THEN as it is), bodies, planes, models [(x, y, frame)]: a Wavefront model of the look's GOODS module
          (tools/gfx_look28_goods.py) drawn there, its numbers from the store's floor; it stops nobody: a low body inside it does
bodies   [(box, height, side, flat)]: solid, from the floor; [(box, (z1, z2), side, flat)]: hung in the air, not solid
         [(box, dict(z=, rise=), side, flat)]: solid, its top sloped, z high at the box's south edge, rising to the north (and with `east=` to the east, z at its south-west corner)
         (0.42: by 0.42 a unit; the player walks up to 1); the store's niche takes a rise too
planes   [(box, "n" / "s" / "e" / "w", name, z)]: a masked picture standing on that edge of the box, its foot z over the floor
Every box and place is in NOW's numbers of the generator that lays the group, at both times.
"""
import importlib
import math
import os

import ajarmap
from ajarthen import NOW, THEN
from gfx import Img
from udmf import rect

GROUPS = ("road", "cellar", "lane", "way", "store")
LOOKS = (0, 1, 2, 3)
# The choice, group by group (0: as it is). A change of mind is a change of this table.
MIX = dict(road=1, cellar=1, lane=2, way=1, store=3)        # (Vadim, 2026-12-26: brick, brick, paint and tile, brick, timber)

CONTROLS = (7936, 0)                    # the 3D floors' control sectors: from here north, 96 apart, east of everything
GOODS_T = 20404                         # Map28Goods (map28dress.zs): args[0] the model, args[1] the floor it is measured from
TAGS = (7800, 7999)                     # their tags (none of the level's own: finish() looks)


def setting():
    """The look of every group, by AJAR_LOOK28."""
    v = (os.environ.get("AJAR_LOOK28") or "mix").strip()
    if v == "mix":
        g = dict(MIX)
    elif v.isdigit():
        g = {k: int(v) for k in GROUPS}
    else:
        g = {k: 0 for k in GROUPS}
        for part in v.split(","):
            k, n = part.split("=")
            assert k.strip() in g, f"AJAR_LOOK28={v}: no group {k}; there are {', '.join(GROUPS)}"
            g[k.strip()] = int(n)
    assert set(g) == set(GROUPS) and all(n in LOOKS for n in g.values()), f"AJAR_LOOK28={v}: {g}"
    return g


def chosen():
    """The build's Look, or None when every group is as it is."""
    g = setting()
    return Look(g) if any(g.values()) else None


class Look:
    def __init__(self, groups):
        self.groups = groups
        self.mods = {k: importlib.import_module(f"gfx_look28_{k}") for k in sorted(set(groups.values())) if k}
        self.pics = {}
        for k, mod in self.mods.items():
            for name, pic in mod.PICS.items():
                assert name.startswith(f"AJ28{k}") and len(name) <= 8 and pic[0] in ("tile", "wall", "flat"), (k, name)
                assert pic[0] != "tile" or pic[1] == 64, (name, "a tile is 64 wide")
                self.pics[name] = pic
        self.models = set()                                             # the frames of GOODS_T that stand in the level
        self.runs, self.slabs, self.swap, self.used = {}, {}, {}, set()
        self.notes = 0

    def spec(self, group, when=None):
        """The group's slots, or None where it stays as it is."""
        k = self.groups[group]
        if not k:
            return None
        s = getattr(self.mods[k], group.upper())
        return s if when is None else s[when]

    def place(self, dy):
        return Place(self, dy)

    def slab(self, z1, z2, side, flat, light):
        """The tag of a 3D floor from z1 to z2 (absolute), one for all that are alike."""
        key = (z1, z2, side, flat, light)
        if key not in self.slabs:
            self.slabs[key] = TAGS[0] + len(self.slabs)
            assert self.slabs[key] <= TAGS[1]
        return self.slabs[key]

    def note(self):
        """A note of its own for a feature, so that the cells under it are joined to no other."""
        self.notes += 1
        return {f"d_lk{self.notes}": 1}

    def bodies(self, items, floor, light, dy=0):
        """Features for ajarmap.fitted / shaped: the look's bodies in a room of this floor (the docstring's form); dy: how
        far the piece is moved when it is laid (a slope is written in the level's own y)."""
        out = []
        for box, z, side, flat in items:
            if isinstance(z, tuple):
                out.append((box, {f"d_t{self.slab(floor + z[0], floor + z[1], side, flat, light)}": 1}))
            elif isinstance(z, dict):
                out.append((box, dict(floor=floor + z["z"], side=side, ftex=flat, raw=slope(floor + z["z"], z["rise"], box[1] + dy, z.get("east", 0), box[0]))))
            else:
                out.append((box, dict(floor=floor + z, side=side, ftex=flat)))
        return out

    def planes(self, items, m):
        """The features of masked planes, their lines given to `m` (a map, or a copy of ajarthen's)."""
        out = []
        for box, edge, name, z in items:
            x1, y1, x2, y2 = box
            a, b = {"s": ((x1, y1), (x2, y1)), "n": ((x1, y2), (x2, y2)), "w": ((x1, y1), (x1, y2)),
                    "e": ((x2, y1), (x2, y2))}[edge]
            out.append((box, self.note()))
            m.line(a, b, mid=name, midboth=True, dontpegbottom=True, exact=True, **({"midraise": z} if z else {}))
        return out

    # --- the last step: map_return.py, once the level is laid ----------------------------------------------------------
    def finish(self, m):
        ids = {s["id"] for s in m.sectors}
        for s in m.sectors:
            tags = sorted(int(k[3:]) for k in s if k.startswith("d_t") and k[3:].isdigit())
            if tags and not s["id"]:
                s["id"] = tags.pop(0)
            if tags:
                have = str(s["raw"].get("moreids", "")).split()
                s["raw"] = dict(s["raw"], moreids=" ".join(have + [str(t) for t in tags]))
        assert not ids & set(range(TAGS[0], TAGS[1] + 1)), "a tag of the looks' is the level's own"
        for k, ((z1, z2, side, flat, light), tag) in enumerate(self.slabs.items()):
            x, y = CONTROLS[0], CONTROLS[1] + 96 * k
            m.sector(rect(x, y, x + 64, y + 64), floor=z1, ceil=z2, light=light, wall=side, ftex=flat, ctex=flat)
            m.line((x, y), (x, y + 64), special=160, args=(tag, 3, 1, 255), dontdraw=True)    # (3: not solid)
            for p, q in (((x, y + 64), (x + 64, y + 64)), ((x + 64, y + 64), (x + 64, y)), ((x + 64, y), (x, y))):
                m.line(p, q, dontdraw=True)
        m.align |= {n for n, p in self.pics.items() if p[0] == "tile"}
        self.m, before = m, m.line_hook

        def hook(ld, sides, a, b, si, other, tex):
            if before:
                before(ld, sides, a, b, si, other, tex)
            self.hook(ld, sides, a, b, si, other, tex)
        m.line_hook = hook
        for s in m.sectors:
            self.used |= {s[k] for k in ("wall", "side", "ftex", "ctex")}
        for p in m.lineprops.values():
            self.used |= {p.get(k) for k in ("mid", "upper", "lower")}
        for runs in self.runs.values():
            self.used |= {r["tex"] for r in runs}
        self.used |= set(self.swap.values())
        mine = {n for n in self.used if n and len(n) == 8 and n[:4] == "AJ28" and n[4].isdigit()}
        assert mine <= set(self.pics), f"MAP28's look: no such picture: {sorted(mine - set(self.pics))}"
        self.used = mine

    def hook(self, ld, sides, a, b, si, other, tex):
        """udmf.Map.line_hook: the pieces of wall that wear a picture of the look (Place.wall), laid by where they are."""
        for left, right, own, far, key in ((a, b, si, other, "sidefront"), (b, a, other, si, "sideback")):
            if key not in ld:
                continue
            sd = sides[ld[key]]
            for part in ("top", "bottom"):
                new = self.swap.get((part, sd.get("texture" + part)))
                if new:
                    sd["texture" + part] = new
            axis = 0 if left[0] == right[0] else 1 if left[1] == right[1] else None
            if axis is None:
                continue
            done = set()
            for r in self.runs.get((axis, left[axis]), ()):
                p, q = r["p"][1 - axis], r["q"][1 - axis]
                way = 1 if q > p else -1
                u1, u2 = (left[1 - axis] - p) * way, (right[1 - axis] - p) * way
                if not 0 <= u1 < u2 <= abs(q - p):
                    continue
                part, h = r["part"], r["h"] or self.pics[r["tex"]][2]
                if part in done:
                    continue
                me = self.m.sectors[own]
                if part == "mid":
                    if far is not None or (tex["mid"] and not r["force"]):
                        continue
                    row0 = me["floor"] + h if ld.get("dontpegbottom") else me["ceil"]
                elif far is None:
                    continue
                elif part == "top":
                    row0 = me["ceil"] if ld.get("dontpegtop") else self.m.sectors[far]["ceil"] + h
                else:
                    row0 = me["ceil"] if ld.get("dontpegbottom") else self.m.sectors[far]["floor"]
                sd["texture" + ("middle" if part == "mid" else part)] = r["tex"]
                w = r["w"] or self.pics[r["tex"]][1]
                for o, v in (("offsetx_", (u1 + r["u0"]) % w), ("offsety_", ((me["ceil"] if r["top"] is None else r["top"]) - row0) % h)):
                    sd.pop(o + part, None)
                    if v:
                        sd[o + part] = float(v)
                done.add(part)

    def make(self, out):
        """The pictures the map wears (gfx.py, once textures.txt is there)."""
        entries = []
        for name in sorted(self.used):
            kind, w, h, fn = self.pics[name]
            im = fn(out)
            k = im.w // w
            assert k >= 1 and (im.w, im.h) == (w * k, h * k), (name, im.w, im.h, w, h)
            patch = "AP28" + name[4:]
            out[f"patches/{patch}.png"] = im.png()
            entries.append(f'{"Flat" if kind == "flat" else "WallTexture"} "{name}", {im.w}, {im.h}\n{{\n\tXScale {k}.0\n'
                           f'\tYScale {k}.0\n\tWorldPanning\n\tPatch "{patch}", 0, 0\n}}\n')
        if self.models:                                                   # (MODELDEF in a lump of its own: src/modeldef.txt)
            goods = importlib.import_module("gfx_look28_goods")
            defs = ["// the goods in MAP28's store (tools/look28.py, tools/gfx_look28_goods.py; map28dress.zs)\n"]
            for frame in sorted(self.models):
                name = f"ajgoods{frame.lower()}"
                obj, skin = goods.make(frame)
                out[f"models/{name}.obj"], out[f"models/{name}.png"] = obj, skin.png()
                defs.append(f'Model Map28Goods\n{{\n\tPath "models"\n\tModel 0 "{name}.obj"\n\tSkin 0 "{name}.png"\n'
                            f'\tScale 1.0 1.0 1.2\n\tFrameIndex AJ8Q {frame} 0 0\n}}\n')
            out["modeldef.look28"] = "".join(defs).encode()
            for frame in "ABCDEFGHI":                                       # (without a sprite the engine puts its "unknown" there: never seen)
                out[f"sprites/AJ8Q{frame}0.png"] = Img(4, 4, (120, 90, 60)).png()
        old = out.get("textures.txt", b"")
        old = old if isinstance(old, bytes) else old.encode()
        out["textures.txt"] = old + ("\n// MAP28's look (tools/look28.py)\n" + "".join(entries)).encode()


class Place:
    """The look at one copy of a place: NOW's coordinates, `dy` north of them in the map."""
    def __init__(self, look, dy):
        self.look, self.dy = look, dy

    def wall(self, p, q, tex, part="mid", top=None, u0=None, w=None, h=None, force=False):
        """The wall p-q (axis-parallel, p on the left as one faces it) wears `tex` from p on, its column `u0` there (None: 0,
        a tile's the one it has there by its place in the world), its top row at `top` (None: the room's ceiling): every piece of it, whatever cuts it, but those that have a picture
        of their own (`force`: those too). `part`: "mid" a one-sided wall, "top" / "bottom" the wall over / under an
        opening. A picture of the level's own: give w and h."""
        p, q = (p[0], p[1] + self.dy), (q[0], q[1] + self.dy)
        axis = 0 if p[0] == q[0] else 1
        assert p[axis] == q[axis] and p != q, (p, q)
        if u0 is None:
            c = p[1 - axis]
            u0 = (c if q[1 - axis] > c else -c) % 64 if w or self.look.pics[tex][0] == "tile" else 0
        self.look.runs.setdefault((axis, p[axis]), []).insert(
            0, dict(p=p, q=q, tex=tex, part=part, top=top, u0=u0, w=w, h=h, force=force))     # (the last given wins)

    def bays(self, p, q, tex, top=None):
        """`tex` along p-q in whole bays: it begins so that both ends show the same part of one."""
        n = abs(p[0] - q[0]) + abs(p[1] - q[1])
        w = self.look.pics[tex][1]
        self.wall(p, q, tex, top=top, u0=(w - (n % w) // 2) % w)


# =====================================================================================================================
# THE ROAD (THEN only; tools/map_return_hill.py low_road)
# =====================================================================================================================
def road(look, tmp, H, dy):
    """The low road in its look: the walkway, the channel and the lights as stretch() lays them, the light under a
    fitting on the wall's side when the look has none in the ceiling. All of it one grid, joined (ajarmap._regions), so
    that what runs along the walls turns the corners. Nothing of it is cut where the walkway's wall is (each thing on it
    begins 1 out), so that the squeeze's mouth and the pictures stay whole."""
    R = look.spec("road")
    x1, y1, x2, y2 = H.TUNNEL
    nx1, nx2 = H.BEND_X
    ny1, ny2 = H.BEND_Y
    f, c = H.PIT, H.PIT + 96
    cx = nx1 + 32                                                      # the north leg: the channel nx1..cx
    walk = [(x1, y1, nx2, y1 + 64), (cx, y1, nx2, ny1 + 64), (cx, ny1, x2, ny1 + 64)]
    chan = [((nx1, y1 + 64, cx, ny2), H.BEND_TAG), ((x1, y1 + 64, nx1, y2), H.STREAM_TAG), ((cx, ny1 + 64, x2, ny2), H.STREAM_TAG)]
    feats = [((nx1, y1, nx2, H.GATE_Y), dict(d_gate=1))]                 # (the cellar's gate stands on the line there)
    leg = (nx1, y1 + 64, nx2, ny1 + 64)
    # the light: as stretch(): a pool 80 long round each fitting; under it, 32 square
    L = H.LOW_LIGHT
    spots = [("x", v, (y1, y2)) for v in H.LOW_FITTINGS[:2]] + [("y", v, (nx1, nx2)) for v in H.BEND_FITTINGS] + \
            [("x", v, (ny1, ny2)) for v in H.LOW_FITTINGS[3:]]
    pool, under = [], []
    for axis, v, (a, b) in spots:
        d1, d2 = (16, 48) if R.get("fitting") else (8, 40)               # (from the walkway's wall)
        if axis == "x":
            pool.append(((v - 40, a, v + 40, b), dict(light=L["pool"])))
            under.append((v - 16, a + d1, v + 16, a + d2))
        else:
            pool.append(((a, v - 40, b, v + 40), dict(light=L["pool"])))
            under.append((b - d2, v - 16, b - d1, v + 16))
    feats += pool
    feats += [(r, dict(light=L["lamp"], **(dict(ctex=R["fitting"], ceil=c + 8) if R.get("fitting") else {}))) for r in under]
    # the walls: (axis of the wall, its place, from, to, the way in); a band turns an outer corner by its own width
    e1, e2 = x1 + 8, x2 - 8                                               # (none at the two mouths: their faces are pictures)

    def along(w1, w2):
        """The strip w1..w2 in from every wall."""
        return [(e1, y1 + w1, nx2 - w1, y1 + w2), (nx2 - w2, y1 + w1, nx2 - w1, ny1 + w2), (nx2 - w2, ny1 + w1, e2, ny1 + w2),
                (e1, y2 - w2, nx1 + w2, y2 - w1), (nx1 + w1, y2 - w2, nx1 + w2, ny2 - w1), (nx1 + w1, ny2 - w2, e2, ny2 - w1)]
    at = 0
    strips = []
    for width, lower, flat in reversed(R.get("bands", ())):               # the outermost last in the list: at the wall
        strips.append((at, at + width, lower, flat))
        at += width
    for w1, w2, lower, flat in reversed(strips):
        feats += [(r, dict(ceil=c - lower, ctex=flat)) for r in along(w1, w2)]
    for s, width, lower, flat in R.get("ribs", ()):
        feats.append((road_box(H, s, s + width, 0, 96), dict(ceil=c - lower, ctex=flat)))
    k8 = [(x1, y1 + 56, cx + 8, y1 + 64), (cx, y1 + 56, cx + 8, ny1 + 64), (cx, ny1 + 56, x2, ny1 + 64)]
    feats += [(r, dict(ftex=R["kerb"])) for r in k8]
    for s1, s2, o1, o2, z1, z2, side, flat in R.get("floats", ()):
        assert o1 >= 1, "a thing on the wall begins 1 out of it"
        tag = {f"d_t{look.slab(f + z1, f + z2, side, flat, L['pool'])}": 1}
        feats += [(r, tag) for r in road_boxes(H, s1, s2, o1, o2)]
    # the cells
    boxes = [(b, None) for b in walk] + chan
    xs = sorted({v for b, _ in boxes for v in (b[0], b[2])} | {v for b, _ in feats for v in (b[0], b[2]) if x1 < v < x2})
    ys = sorted({v for b, _ in boxes for v in (b[1], b[3])} | {v for b, _ in feats for v in (b[1], b[3]) if y1 < v < ny2})
    cells = []
    inside = lambda px, py, b: b[0] < px < b[2] and b[1] < py < b[3]      # noqa: E731
    for u1, u2 in zip(xs, xs[1:]):
        for v1, v2 in zip(ys, ys[1:]):
            px, py = (u1 + u2) / 2, (v1 + v2) / 2
            tag = next((t for b, t in chan if inside(px, py, b)), None)
            if tag is None and not any(inside(px, py, b) for b in walk):
                continue
            props = dict(floor=f, ceil=c, light=L["base"], wall=R["wall"], side=R["kerbside"], ftex=R["floor"], ctex=R["ceil"])
            for b, ch in feats:
                if inside(px, py, b):
                    props.update(ch)
            if inside(px, py, leg):
                props["raw"] = dict(rotationceiling=90.0)
            if tag is not None:
                props.update(floor=H.STREAM_F, ftex=R.get("water", "AJWATER"), id=tag)
            cells.append((rect(u1, v1, u2, v2), props))
    for poly, props in ajarmap._regions(cells):
        tmp.sector(poly, **props)
    look.swap["top", R["wall"]] = R["step"]
    P = look.place(dy)
    for s, width, name in R.get("pictures", ()):
        p, q = road_wall(H, s), road_wall(H, s + width)
        tmp.cut(p, q)
        P.wall(q, p, name)                                                # (faced from the walkway the ravine is on the right)


def road_wall(H, s):
    """The point `s` along the walkway's wall from the ravine (x 800): east 352, north 1024, east 288."""
    x1, y1, x2, _ = H.TUNNEL
    nx2, ny1 = H.BEND_X[1], H.BEND_Y[0]
    a, b = nx2 - x1, ny1 - y1
    if s <= a:
        return (x1 + s, y1)
    if s <= a + b:
        return (nx2, y1 + s - a)
    return (nx2 + s - a - b, ny1)


def road_boxes(H, s1, s2, o1, o2):
    """The strip o1..o2 out from the walkway's wall between s1 and s2, in its pieces, turning the corners."""
    x1, y1, x2, _ = H.TUNNEL
    nx2, ny1 = H.BEND_X[1], H.BEND_Y[0]
    a, b = nx2 - x1, ny1 - y1
    out = []
    if s1 < a:
        out.append((x1 + s1, y1 + o1, min(x1 + s2, nx2 - o1), y1 + o2))
    if s1 < a + b and s2 > a:
        lo = y1 + (o1 if s1 <= a else s1 - a)
        out.append((nx2 - o2, lo, nx2 - o1, ny1 + o2 if s2 >= a + b else y1 + s2 - a))
    if s2 > a + b:
        out.append((nx2 - o2 if s1 <= a + b else nx2 + s1 - a - b, ny1 + o1, nx2 + s2 - a - b, ny1 + o2))
    return out


def road_box(H, s1, s2, o1, o2):
    boxes = road_boxes(H, s1, s2, o1, o2)
    assert len(boxes) == 1, (s1, s2, "over a corner")
    return boxes[0]


# =====================================================================================================================
# THE LANE (both times; tools/map_return_depot.py _build)
# =====================================================================================================================
def lane(look, c, D, when, picture="AJQB"):
    """The back lane's walls in the look's pictures. The works halt's wall (x HALT_X) keeps the level's own brick THEN; NOW
    it wears the look's `halt`, one picture the length of it, over its mouths too (2026-12-28; until then it was clean)."""
    S = look.spec("lane", when)
    x1, y1, x2, y2 = D.BACK
    P = look.place(c.dy)
    if S.get("halt"):
        for part in ("mid", "top"):                                       # (the lantern's bracket is in it: over its strip's own)
            P.wall((x2, y2), (x2, y1), S["halt"], part, top=D.BL + D.SKY_H, force=True)
    else:
        P.wall((x2, y2), (x2, y1), picture, w=64, h=64)
    for a, b, name in S.get("north", ()):                                 # faced northward: left is west
        c.cut((a, y2), (b, y2))
        P.wall((a, y2), (b, y2), name)
    for a, b, name in S.get("south", ()):                                 # faced southward: left is east
        c.cut((a, y1), (b, y1))
        P.wall((b, y1), (a, y1), name)
    for a, b, name in S.get("west", ()):                                  # faced westward: left is south
        c.cut((x1, a), (x1, b))
        P.wall((x1, a), (x1, b), name)
    for p, q, name, part, top in S.get("inner", ()):                      # the ruin's walls: their boards are in the pictures
        P.wall(p, q, name, part, top, force=True)
    a, b = (x1, D.TUNNEL[1]), (x1, D.TUNNEL[3])
    for part in ("mid",) if when == NOW else ("top", "bottom"):             # the hoist's rails; THEN round the road's mouth
        P.wall(a, b, S["rails"], part, force=True)
    if when == THEN:                                                       # over the squeeze stair's foot; the shop's door
        P.wall((x1, D.STAIR_Y[0]), (x1, D.STAIR_Y[1]), S["wall"], "top")
        P.wall((D.SHOP_DOOR[1], y1), (D.SHOP_DOOR[0], y1), S["shopdoor"], "top")


# =====================================================================================================================
# THE COVERED WAY (the 13th; tools/map_return.py)
# =====================================================================================================================
def way(look, c, box, wall, wall_h, light):
    """The covered way's windows (a niche `deep` behind the wall: the glazing in the wall's plane, the night behind it)
    and pictures; returns the features of its bodies and planes for lit_way. The Institute's wall runs on over and under."""
    S = look.spec("way")
    x1, _, x2, _ = box
    W = S.get("windows")
    P = look.place(c.dy)
    for side, a, b in W["at"] if W else ():
        x, d = (x1, -W["deep"]) if side == "w" else (x2, W["deep"])
        c.room((min(x, x + d), a, max(x, x + d), b), floor=W["sill"], ceil=W["head"], wall=W["night"], side=wall,
               ftex=W["flat"], ctex=W.get("top", W["flat"]), light=W.get("light", light))
        c.line((x, a), (x, b), upper=wall, lower=wall, mid=W["frame"], midboth=True, dontpegtop=True, dontpegbottom=True,
               blocking=True, exact=True)
        p, q = ((x, a), (x, b)) if side == "w" else ((x, b), (x, a))
        for part in ("top", "bottom"):                                    # the wall over and under it, unbroken
            P.wall(p, q, c.tex(wall), part, w=64, h=wall_h)
        if W.get("under"):                                                # (a dado that runs on under them)
            P.wall(p, q, W["under"], "bottom")
        if W.get("side"):                                                 # the reveals
            u, v = min(x, x + d), max(x, x + d)
            P.wall((v, a), (u, a), W["side"])
            P.wall((u, b), (v, b), W["side"])
    for side, a, b, name in S.get("pictures", ()):
        x = x1 if side == "w" else x2
        c.cut((x, a), (x, b))
        P.wall(*(((x, a), (x, b)) if side == "w" else ((x, b), (x, a))), name)
    for (bx1, by1, bx2, by2), z, pic, _ in S.get("bodies", ()):           # a body's front is one picture, whatever pool of
        if not isinstance(z, (tuple, dict)) and look.pics[pic][0] == "wall":        # light cuts it (a radiator's feet)
            x = bx2 if bx1 == x1 else bx1
            c.line((x, by1), (x, by2), exact="lower")
    return look.bodies(S.get("bodies", ()), 0, light) + look.planes(S.get("planes", ()), c)


# =====================================================================================================================
# THE STORE IN THE CAVE (both times; tools/map_return_hill.py piece)
# =====================================================================================================================
def store(look, tmp, H, when, cave, counter, dy):
    """The porters' store (CAVE1, CAVE2, the counter SHELF_BOX THEN) in its look; returns the box of its niche for
    far_bank (the bank's ground is cut away there), or None. The secret stays one sector (CAVE2's middle, whatever stands
    in the room): what stands in CAVE2 is cut out of it."""
    S = look.spec("store", when)
    f = H.PIT
    light = S.get("light", H.LIGHT[when]["cave"])
    x1, y1, x2, y2 = H.CAVE_BOX
    split, shelf = H.CAVE1[3], H.SHELF_BOX[1]
    feats = look.bodies(S.get("bodies", ()), f, light, dy) + look.planes(S.get("planes", ()), tmp)
    _joined(tmp, (x1, y1, x2, split), feats, cave)
    if when == THEN:
        first = len(tmp.sectors)
        _joined(tmp, (x1, split, x2, shelf), feats, dict(cave, special=1024), plain=("special",))
        assert sum(s["special"] == 1024 for s in tmp.sectors[first:]) == 1, "the store's secret is not one sector"
        own = {k: v for k, v in zip(("side", "ftex"), S.get("counter") or ())}
        _joined(tmp, H.SHELF_BOX, feats, {**cave, **counter, **own})
    else:
        _joined(tmp, (x1, split, x2, y2), feats, cave)
    for x, y, frame in S.get("models", ()):
        look.models.add(frame)
        tmp.thing(x, y, GOODS_T, angle=0, args=("ABCDEFGHI".index(frame), H.PIT))
    P = look.place(dy)
    ends = {"n": lambda a, b: ((a, y2), (b, y2)), "s": lambda a, b: ((b, y1), (a, y1)),
            "w": lambda a, b: ((x1, a), (x1, b)), "e": lambda a, b: ((x2, b), (x2, a))}
    for wall, a, b, name in S.get("pictures", ()):                          # (the walls are the bank's lower faces)
        p, q = ends[wall](a, b)
        tmp.cut(p, q)
        P.wall(p, q, name, "bottom", top=f + 112)
    N = S.get("niche")
    if not N:
        return None
    nx1, ny1, nx2, ny2 = N["box"]
    assert ny1 == y2 and x1 <= nx1 and nx2 <= x2, N
    ys = [ny1] + [y for y, _ in N["layers"] if y > ny1] + [ny2]
    lie = dict(raw=slope(f + N["floor"], N["rise"], ny1 + dy)) if N.get("rise") else {}
    for k, (a, b) in enumerate(zip(ys, ys[1:])):
        tmp.sector(rect(nx1, a, nx2, b), **lie, **dict(cave, floor=f + N["floor"], ftex=N["flat"], side=N["side"], **{f"d_nl{k}": 1}))
    for y, name in N["layers"]:
        tmp.cut((nx1, y), (nx2, y))
        tmp.line((nx1, y), (nx2, y), mid=name, midboth=True, dontpegbottom=True, exact=True)
    P.wall((nx1, ny2), (nx2, ny2), N["back"], "bottom", top=f + 112)
    for x, (a, b) in ((nx1, (ny1, ny2)), (nx2, (ny2, ny1))):
        P.wall((x, a), (x, b), N["cheek"], "bottom", top=f + 112)
    return N["box"]


def slope(z, rise, y, east=0, x=0):
    """A sector's raw properties for a floor that is z high at y (and x) and rises to the north (and, with `east`, to the
    east)."""
    u = math.hypot(1, rise, east)
    return dict(floorplane_a=-east / u if east else 0.0, floorplane_b=-rise / u, floorplane_c=1 / u, floorplane_d=(rise * y + east * x - z) / u)


def _joined(tmp, box, feats, base, plain=()):
    """ajarmap.fitted with the cells that are alike joined; a body's cells lose the base's `plain` properties."""
    feats = [(tuple(max(a, b) if k < 2 else min(a, b) for k, (a, b) in enumerate(zip(r, box))), ch) for r, ch in feats]
    feats = [(r, ch) for r, ch in feats if r[0] < r[2] and r[1] < r[3]]
    xs = sorted({box[0], box[2]} | {v for r, _ in feats for v in (r[0], r[2])})
    ys = sorted({box[1], box[3]} | {v for r, _ in feats for v in (r[1], r[3])})
    cells = []
    for u1, u2 in zip(xs, xs[1:]):
        for v1, v2 in zip(ys, ys[1:]):
            props = dict(base)
            for r, ch in feats:
                if r[0] <= u1 and u2 <= r[2] and r[1] <= v1 and v2 <= r[3]:
                    props.update(ch)
                    for k in plain:
                        props.pop(k, None)
            cells.append((rect(u1, v1, u2, v2), props))
    for poly, props in ajarmap._regions(cells):
        tmp.sector(poly, **props)
