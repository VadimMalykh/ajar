"""MAP34's look board (task map34-look; PLAN.md, "Look: MAP34 (started 2026-12-27)"): how many looks the level's rooms can
wear, by the build's setting AJAR_LOOK34:
  unset or ""          the table BUILT below: what the level is (look 2, "the animal house", in every group: Vadim's pick from
                       the board, 2026-12-28)
  0                    the plain level, as it was before the looks, byte for byte (nothing of this file or of gfx_look34* is used)
  1, 2 or 3            that look for every group
  spec=1,rig=2,end=3,joins=1    a look by group (a group not named: 0)
The groups: "spec" the specimen's rooms (the neck, H, the cell, F, K at both times), "rig" the rig at both times, "end" the
end's hall, cages, passage and sealed room, "joins" the arms hatch and its store, the passages 4-5 and 5-end, the end's
start room, the way out and its rack.

map_borrowed.py makes LOOK34 = look34.chosen(m) and hands each room its part (LOOK34.part("spec")): the rooms' makers
(map_spec.spec_room, map_rig.rig_room, map_end.end_room) call it once their sectors, lines and things stand; the labs hand
them none. A part does three things, in this order:
  the base     (every look) the Institute's walls, floors, ceilings and light in place of the labs' plain colours: sectors at
               once (restyle), walls when the map is written (hook: every AJWALL, AJBOLT, AJSHUT and lever picture of the
               part's sectors, by the height of the room it is seen in), and the ten mends (gfx_look34.BASE's bodies)
  the look     tools/gfx_look34_<n>.py: its function by the group's name, given the part (see that file's head)
  the check    no body where a time door's line is, everything within the rooms
What stands and hangs is a Map34Dress (src/zscript/map34look.zs): a model, no body, nothing of play."""
import importlib
import os
import re

GROUPS = ("spec", "rig", "end", "joins")
LOOKS = (1, 2, 3)
BUILT = dict(spec=2, rig=2, end=2, joins=2)          # the setting unset
DRESS_T, WHEEL_T, BONES_T, FAR_T, LEAK_T, SHOW_T, DRESS_FAR_T, LIGHT_T = 20480, 20481, 20482, 20483, 20484, 20485, 20486, 9800
CLASS = {"wheel": ("Map34Wheel", WHEEL_T), "wheelnow": ("Map34Wheel", WHEEL_T), "bones": ("Map34Bones", BONES_T)}
HOW = {"": 0, "bright": 1, "clear": 2}


def setting(s=None):
    """{group: look} of AJAR_LOOK34."""
    s = (os.environ.get("AJAR_LOOK34", "") if s is None else s).strip()
    if not s:
        return dict(BUILT)
    out = dict.fromkeys(GROUPS, 0)
    if s.isdigit():
        out = dict.fromkeys(GROUPS, int(s))
    else:
        for w in s.split(","):
            g, _, n = w.partition("=")
            if g.strip() not in GROUPS or not n.strip().isdigit():
                raise SystemExit(f"AJAR_LOOK34: {w!r} is not one of {', '.join(GROUPS)} = 0..{LOOKS[-1]}")
            out[g.strip()] = int(n)
    if any(n and n not in LOOKS for n in out.values()):
        raise SystemExit(f"AJAR_LOOK34: a look is 1 to {LOOKS[-1]}: {s!r}")
    return out


def chosen(m):
    """The level's looks, None when every group is 0: the plain level."""
    groups = setting()
    return Look34(m, groups) if any(groups.values()) else None


class Look34:
    def __init__(self, m, groups):
        import gfx_look34
        self.G = gfx_look34
        self.m, self.groups = m, groups
        self.mods = {n: importlib.import_module(f"gfx_look34_{n}") for n in set(groups.values()) if n}
        self.mine = {}              # sector index -> its Part
        self.tex = {}               # (kind, age, ...) -> (name, how it is drawn)
        self.classes = {}           # ... -> the classes it is put as
        self.jobs = 1               # how many bodies are drawn at once (tools/board34_make.py: more)
        self.used = {}              # (look digit, body's name) -> its place in that digit's list
        self.window = None          # the arms hatch's window: the wall over and under it is another room's (hook)
        self.faced = None           # (that room's sector, the y of its wall the window is in): hook lifts its light
        assert m.line_hook is None
        m.line_hook = self.hook

    def part(self, group):
        n = self.groups[group]
        return Part(self, group, n) if n else None

    # --- the pictures' names: J4<kind><age><nn>, each drawn in make() ----------------------------------------------
    def name(self, kind, t, *key):
        k = (kind, t) + key
        if k not in self.tex:
            n = sum(1 for q in self.tex if q[:2] == (kind, t))
            self.tex[k] = f"J4{kind}{t}{n:02d}"
        return self.tex[k]

    # --- the walls, when the map is written --------------------------------------------------------------------------
    def age(self, i):
        import map_borrowed
        return 2 if min(q[1] for q in self.m.polys[i]) > map_borrowed.HALF else 3

    def own(self, i):
        """The wall of sector i's room, as high as it: the pits' with their lining under the hall's floor."""
        s = self.m.sectors[i]
        up, deep = self.mine[i].pits.get(i, (s["ceil"] - s["floor"], 0))
        return self.name("W", self.age(i), up, deep)

    def hook(self, ld, sides, a, b, si, other, texs):
        for key, i, j, p, q in (("sidefront", si, other, a, b), ("sideback", other, si, b, a)):
            if self.faced and key in ld and i == self.faced[0] and p[1] == q[1] == self.faced[1]:
                # the engine lights a wall along x 16 under its room and one along y 16 over it; in a room of 160 that is
                # dark grey against cream, so the hatch's wall gets the light of the two beside it
                sides[ld[key]]["light"] = 32
            if i is not None and j is not None and j == self.window and i not in self.mine:
                self.hatch_wall(ld, sides[ld[key]], i, p, q)
                continue
            if i is None or i not in self.mine or key not in ld:
                continue
            self.side(ld, sides[ld[key]], i, j, p, q, texs)

    def hatch_wall(self, ld, sd, i, p, q):
        """The wall of sector i's room (room 2, no part of a look) over and under the hatch's window: the room's own, laid as
        beside it, in place of the labs' blue trim."""
        assert p[1] == q[1] and sd["texturetop"] == sd["texturebottom"] == "AJTRIM"
        for where in ("top", "bottom"):
            sd["texture" + where] = self.m.sectors[i]["wall"]
            sd["offsetx_" + where] = float((p[0] if q[0] > p[0] else -p[0]) % 64)
            ld["dontpeg" + where] = True

    def side(self, ld, sd, i, j, p, q, texs):
        s, t, part = self.m.sectors[i], self.age(i), self.mine[i]
        o = self.m.sectors[j] if j is not None else None
        run = (p[0] if q[0] > p[0] else -p[0]) if p[1] == q[1] else (p[1] if q[1] > p[1] else -p[1])
        assert p[0] == q[0] or p[1] == q[1], f"a slanting wall at {p}: MAP34's looks have none"

        def lay(where, name):
            sd["texture" + where] = name
            k = "offsetx_" + {"middle": "mid"}.get(where, where)
            sd.pop(k, None)
            if run % 64:
                sd[k] = float(run % 64)
        mid = sd.get("texturemiddle")
        if mid == "AJWALL" or mid in ("AJTHL2", "AJTHD3"):              # (the valve: its wheel is a body, the wall is the room's)
            lay("middle", self.own(i))
        elif mid == "AJBOLT":
            lay("middle", self.name("B", t, max(96, s["ceil"] - s["floor"])))
        elif mid and re.fullmatch(r"AJK[VS]\d+", mid):
            up, deep = part.pits.get(i, (s["ceil"] - s["floor"], 0))
            assert int(mid[4:]) == up == s["ceil"] - s["floor"] and not deep, f"the lever at {p} is not as high as its wall"
            sd["texturemiddle"] = self.name("L", t, mid[3], up, int(run % 64))
        if o is None:
            return
        top, low = sd.get("texturetop"), sd.get("texturebottom")
        if s["ceil"] > o["ceil"]:
            moves = o["ceil"] == o["floor"]
            if top in ("AJWALL", "AJTRIM") or top == "AJBOLT" and not moves:   # (AJTRIM: the wall over a window or a niche; its reveal keeps it)
                lay("top", self.own(i))
                ld["dontpegtop"] = True
            elif top == "AJSHUT":
                lay("top", self.name("S", t, max(96, s["ceil"] - o["floor"])))
            elif top == "AJBOLT":
                lay("top", self.name("B", t, max(96, s["ceil"] - o["floor"])))
        if low == "AJTRIM" and o["floor"] > s["floor"]:                 # the wall under a window or a niche
            lay("bottom", self.own(i))
            ld["dontpegbottom"] = True
        if low == "AJWALL" and (o["floor"] > s["floor"] or j in part.moving or i in part.moving):
            if texs["lower"]:                                            # a sill in the wall itself: the wall runs on
                lay("bottom", self.own(i))
                ld["dontpegbottom"] = True
            elif j in part.moving:
                sd["texturebottom"] = "AJ34BS3" if t == 3 else "AJISR2"
            else:
                up = int(o["floor"] - s["floor"])                        # (level now, seen when its floor goes down: 128 of it)
                lay("bottom", self.name("F", t, up if up > 0 else 128, part.n if part.lip(t) else 0))
                if up > 0 and ld.get("dontpegbottom"):                   # (a railing's line hangs it from the room's ceiling:
                    sd["offsety_bottom"] = float(o["floor"] - s["ceil"])  # udmf.py's floorpeg: the nosing at the face's top)

    # --- the pictures and models --------------------------------------------------------------------------------------
    def make(self, out):
        """Called by gfx.make_all (and tools/board34_make.py): draws what the map asks for."""
        import gfx
        G = self.G
        self.m.textmap("MAP34")                                          # (the walls' names are asked for as it is written)
        for (kind, t, *k), name in list(self.tex.items()):
            if kind == "W":
                up, deep = k
                rows = G.wall_rows(out, t, up)
                if deep:
                    f = G.face(t, deep)
                    rows = rows + [f.px[y * 64:(y + 1) * 64] for y in range(deep)]
                im = G.picture(rows)
            elif kind == "S":
                im = G.shut(out, t, k[0])
            elif kind == "B":
                im = G.bolted(out, t, k[0])
            elif kind == "F":
                im = G.face(t, k[0], self.mods[k[1]].LIPS[t]() if k[1] else None)
            elif kind == "L":
                self.lever(out, name, t, *k)
                continue
            out[f"textures/{name}.png"] = im.png()
        out["flats/J40BAIT.png"] = G.bait_flat().png()
        for n in self.mods.values():
            for name, fn in getattr(n, "PICS", {}).items():
                out[name] = fn(out)
        self.models(out)

    def lever(self, out, name, t, what, h, shift):
        import gfx
        import gfx_rig
        rows = self.G.wall_rows(out, t, h)
        rows = [r[shift:] + r[:shift] for r in rows]
        w = self.G.picture(rows)
        for on in (False, True):
            im = gfx.lever(w, on, h) if what == "V" else gfx_rig.start_lever(w, on, h, shift=0)
            out[f"textures/{name}{'N' if on else ''}.png"] = im.png()
        if what == "V":
            out["animdefs.txt"] += f"switch {name} on pic {name}N tics 0\n".encode()
            gfx.LEVERS.append(name)
        else:
            gfx.PICTURE_SWITCHES.extend(n for n in (name, name + "N") if n not in gfx.PICTURE_SWITCHES)

    def find(self, n, name):
        """(the digit of the look it is drawn by, (function, how))."""
        mod = self.mods[n]
        if name in getattr(mod, "REPLACE", {}):
            return n, (mod.REPLACE[name], self.G.BASE[name][1])
        if name in mod.MODELS:
            return n, mod.MODELS[name]
        return 0, self.G.BASE[name]

    def frame(self, n, name):
        """The body `name` for look n: (the digit, its place in that digit's list)."""
        d, _ = self.find(n, name)
        k = (d, name)
        if k not in self.used:
            self.used[k] = sum(1 for q in self.used if q[0] == d)
            assert self.used[k] < 26 * (4 if d == 0 else 2), "no more sprite names for bodies (map34look.zs: Map34Dress's states)"
        return d, self.used[k]

    def drawn(self, key):
        """(the model, the skin) of the body `name` as look d draws it (0: the base)."""
        d, name = key
        mod = self.mods.get(d)
        fn = self.G.BASE[name][0] if not d else mod.REPLACE[name] if name in getattr(mod, "REPLACE", {}) else mod.MODELS[name][0]
        return fn().files(name)

    def models(self, out):
        from gfx import Img
        defs = ["// MAP34's looks: made by tools/look34.py (AJAR_LOOK34)\n"]
        dot = Img(4, 4, (0, 0, 0, 0)).png(grab=(2, 4))
        if self.jobs > 1:
            import multiprocessing
            with multiprocessing.get_context("fork").Pool(self.jobs) as pool:
                files = pool.map(self.drawn, list(self.used), chunksize=1)
        else:
            files = [self.drawn(k) for k in self.used]
        for ((d, name), i), (obj, skin) in zip(self.used.items(), files):
            sp, fr = f"J4{d}{'ABCD'[i // 26]}", "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[i % 26]
            f = f"j4{d}{name}".lower()
            out[f"models/{f}.obj"], out[f"models/{f}.png"] = obj, skin
            out[f"sprites/{sp}{fr}0.png"] = dot
            for cls in sorted(self.classes[(d, name)]):
                turn = "\n\tUSEACTORROLL" if cls == "Map34Wheel" else ""
                defs.append(f'Model {cls}\n{{\n\tPath "models"\n\tModel 0 "{f}.obj"\n\tSkin 0 "{f}.png"\n\tScale 1.0 1.0 1.2{turn}\n'
                            f"\tFrameIndex {sp} {fr} 0 0\n}}\n")
        out["modeldef.look34"] = "".join(defs).encode()
        im, k = self.G.far_board()
        out["sprites/J4FBA0.png"] = im.png(grab=(im.w // 2, im.h))
        for fr, im in self.G.drops().items():
            out[f"sprites/J4DR{fr}0.png"] = im.png(grab=(im.w // 2, im.h // 2))


class Part:
    """One group's rooms, being dressed. A look's module is handed it and uses: put(), light(), sector(), n, t."""

    def __init__(self, look, group, n):
        self.look, self.group, self.n, self.m, self.G = look, group, n, look.m, look.G
        self.mod = look.mods[n]
        self.X = self.Y = self.z = 0
        self.OFF = 8192
        self.pits = {}              # a pit's or a sunk bridge's sector: (the hall's height, how deep its floor lies under it)
        self.moving = set()

    def lip(self, t):
        return getattr(self.mod, "LIPS", None)

    # --- placing -------------------------------------------------------------------------------------------------------
    def at(self, x, y):
        """The sector at a point of the map."""
        for i, p in enumerate(self.m.polys):
            if min(q[0] for q in p) < x < max(q[0] for q in p) and min(q[1] for q in p) < y < max(q[1] for q in p):
                n, inside = len(p), False
                for k in range(n):
                    (x1, y1), (x2, y2) = p[k], p[(k + 1) % n]
                    if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
                        inside = not inside
                if inside:
                    return i
        raise AssertionError(f"MAP34's look {self.n}: nothing of the map at {(x, y)}")

    def place(self, type, x, y, z, angle=0, then=False, **k):
        """A thing at (x, y) of the group's rooms, z over their floor (the part's z)."""
        x, y = self.X + x, self.Y + y + (self.OFF if then else 0)
        s = self.m.sectors[self.at(x, y)]
        self.m.thing(x, y, type, angle=angle, height=float(round(self.z + z - s["floor"], 2)), **k)

    def put(self, name, x, y, z=0, angle=0, then=False, reach=0):
        """The body `name` (this look's MODELS or REPLACE, else gfx_look34.BASE) at (x, y) of the group's own coordinates, z
        over its floor, its front to `angle` (0 east, 90 north). `reach`: how far it goes from its place, when more than
        64 (it is drawn while any sector within that is seen)."""
        d, i = self.look.frame(self.n, name)
        how = self.look.find(self.n, name)[1][1]
        cls, type = CLASS.get(name, ("Map34DressFar", DRESS_FAR_T) if reach > 64 else ("Map34Dress", DRESS_T))
        self.look.classes.setdefault((d, name), set()).add(cls)
        self.place(type, x, y, z, angle, then, args=(d, i, HOW[how], 0, int(then)))

    def light(self, x, y, z, radius, colour=(255, 236, 196), then=False):
        """A lamp's light (no body), `radius` far. (The colour is what it adds at the lamp: over 160 a wall 160 bright goes white.)"""
        self.place(LIGHT_T, x, y, z, 0, then, args=tuple(round(c * 0.6) for c in colour) + (radius,))

    def leak(self, x, y, z, what=0):
        """What drips (map34look.zs, Map34Leak): from z over the floor, by the slow hall's own clock. what: 0 water, 1 grain,
        3 sparks."""
        self.place(LEAK_T, x, y, z, **({"args": (what,)} if what else {}))

    def sector(self, x, y, then=False):
        """The sector there, to be dressed (light, flats: nothing else of it)."""
        return self.m.sectors[self.at(self.X + x, self.Y + y + (self.OFF if then else 0))]

    # --- the base: sectors ----------------------------------------------------------------------------------------------
    def restyle(self, first, last, kinds):
        """The sectors first..last wear the Institute's flats and light. kinds: colour -> (kind, light), the labs' own
        colours, which go; a kind "keep" keeps colour and light (it tells something). A colour not named stays wholly."""
        for i in range(first, last):
            s = self.m.sectors[i]
            if s["color"] not in kinds:
                continue
            kind, lit = kinds[s["color"]]
            t = self.look.age(i)
            self.look.mine[i] = self
            if s["raw"].get("user_floors"):
                self.moving.add(i)
            if kind != "keep":
                s["color"] = None
                if s["ftex"] in ("AJFLOOR", "AJKMARK", "AJBOARD") or s["wall"] == "AJWALL":
                    s["light"] = lit
            if s["ftex"] == "AJFLOOR":
                s["ftex"] = {"pit": f"AJIF{'P' if t == 3 else 'E'}{t}", "bridge": "AJ34BR3" if t == 3 else "AJIPT2"}.get(
                    kind, "AJIFA2" if t == 2 else "AJ34ST3" if i % 3 == 1 else "AJIFA3")
            if s["ctex"] == "AJCEIL":
                s["ctex"] = "AJIKA2" if t == 2 else "AJIKA3" if kind == "pit" or i % 4 == 3 else "AJIKC3"

    def done(self):
        fn = getattr(self.mod, self.group, None)
        if fn:
            fn(self)

    # --- the rooms ------------------------------------------------------------------------------------------------------
    def spec(self, first, at, z):
        """The specimen (map_spec.spec_room's end)."""
        import ajarmap
        import ajartime
        import map_spec as S
        self.X, self.Y, self.z = *at, z
        m = self.m
        self.restyle(first, len(m.polys), {S.HALL: ("place", 160), S.FAR: ("place", 160), S.CELL_C: ("place", 152),
                                           S.KNOW: ("place", 160), S.KTHEN: ("place", 224)})
        for (bx, by) in (S.BAIT1, S.BAIT2):                              # 4: the bait's places
            s = self.sector(bx, by)
            assert s["ftex"] == S.SPOT
            s["ftex"], s["light"] = "J40BAIT", 216
            self.put("baitrod", bx, by, 0, reach=100)
            self.put("baitsign", bx, by, 0, 0, reach=100)
            self.light(bx, by, 100, 120)
        tx, ty = 912, 288                                                # 1: the tank
        s = self.sector(tx, ty, True)
        s.update(ceil=z + 160, light=240, color=None, ftex="AJIPT2", ctex="AJIKA2")
        self.look.mine[self.at(self.X + tx, self.Y + ty + self.OFF)] = self
        fig = [th for th in m.things if th["type"] == ajartime.FIGURE_T and (th["x"], th["y"]) == (self.X + tx, self.Y + ty + self.OFF)]
        assert len(fig) == 1
        fig[0]["height"] = fig[0].get("height", 0) + 13.0                # (it stands on the plinth)
        self.put("tank", tx, ty, 0, then=True)
        self.put("tankglass", tx, ty, 0, then=True)
        self.light(tx, ty, 96, 72, (190, 230, 226), then=True)
        self.put("tanknow", tx, ty, 0)
        self.put("shards", tx, ty, 0)
        self.put("bones", *S.HOME, 0)                                    # 2: the bones (seen while the starved are)
        vx, vy = 976, 161                                                # 3: the wheel and its pipe
        self.put("wheel", vx, vy, 52, 90, then=True)
        self.put("pipe", vx, vy, 52, 90, then=True, reach=160)
        self.put("wheelnow", vx, vy, 52, 90)
        self.put("pipenow", vx, vy, 52, 90, reach=100)
        self.done()

    def rig(self, first, at, z):
        """The rig (map_rig.rig_room's end)."""
        import map_rig as R
        G, m = self.G, self.m
        self.X, self.Y, self.z = *at, z
        last = len(m.polys)
        for i in range(first, last):                                     # the pits: the hall's wall runs on over their lining
            s = m.sectors[i]
            if s["color"] == R.PIT or s["color"] == R.BRIDGE and s["floor"] == z - 80:
                self.pits[i] = (320, z - s["floor"])
            elif s["color"] == R.BRIDGE:                                 # the span, sunk under the galleries
                self.pits[i] = (224, z + 96 - s["floor"])
        self.restyle(first, last, {R.HALL_NOW: ("place", 176), R.FAR: ("place", 180), R.PIT: ("pit", 144), R.BRIDGE: ("bridge", 160),
                                   R.GALLERY: ("place", 168), R.BOOTH: ("place", 172), R.HALL_THEN: ("place", 200)})
        posts = [(40, 1120, 0, False), (1376, 1536, 180, False), (320, 40, 90, False), (384, 800, 180, True), (912, 704, 90, False), (1344, 856, 180, False)]
        for i, (x, y, ang, then) in enumerate(posts, 1):                 # 7, 8: a lamp, its name, a painted square at each post
            s = self.sector(x, y, then)
            fl = s["floor"] - z
            if s["ftex"] == R.MARK_FLAT:
                s["light"] = 224 if not then else 255
            self.put(f"mark{i}", x, y, fl, ang, then)
            up = {5: 107.5}.get(i, 128)
            w = G.sign_w(G.POSTS[i - 1])
            wall = {1: 40, 2: 32, 3: 40, 4: 32, 5: 48, 6: 64}[i]
            off = max(0, w / 2 + 3 - wall)
            dx, dy = {0: (1, 0), 180: (-1, 0), 90: (0, 1)}[ang]
            sx, sy = x + dx * off + (5 if i == 5 else 0), y + dy * off
            self.put(f"post{i}", sx, sy, fl + up, ang, then)
            if i != 5:
                self.put("rods_hall" if s["ceil"] - s["floor"] > 300 else "rods_gallery", sx, sy, fl + up + 19, ang, then, reach=40)
            self.light(sx, sy, fl + up - 14, 124, (190, 176, 146), then)
        self.put("screen", 490, 700, 0, 90, then=True, reach=100)         # ... SPAN's figure before a dark board from both doorways
        self.put("screen", 490, 900, 0, 270, then=True, reach=100)
        boards = [th for th in m.things if th["type"] == R.BOARD_T and th["x"] == self.X + 1407]      # 6: the far board
        assert len(boards) == 1
        boards[0].update(type=FAR_T, y=self.Y + 1184, height=120.0)
        lo, hi = 1184 - G.FAR_W / 2 - 7, 1184 + G.FAR_W / 2 + 7
        assert 896 <= lo and hi <= 1472 and 120 + G.FAR_H + 6 <= 320, "the far board leaves F's east wall"
        self.put("boardframe", 1407, 1184, 120, 180, reach=300)
        plate = [th for th in m.things if th["type"] == R.RIG_PLATE_T and th["x"] == self.X + 1407 and not th.get("args", (0,))[0]]
        assert len(plate) == 1
        plate[0]["height"] = 56.0                                        # ... TEST RIG under it, where the small one hung
        self.done()

    def end(self, first, at, z):
        """The end (map_end.end_room's end)."""
        import map_end as E
        self.X, self.Y, self.z = *at, z
        self.restyle(first, len(self.m.polys), {E.ZONE_COLOR: ("keep", 0), E.SEALED_COLOR: ("place", 200), None: ("keep", 0)})
        self.done()

    def join(self, first, last, kinds):
        """A passage, the start room, the way out: their sectors alone (map_borrowed.py)."""
        self.restyle(first, last, kinds)

    def hatch(self, at, store):
        """The arms hatch behind the start: (the window's middle on the wall; the store's box)."""
        import map_borrowed as B
        self.X, self.Y, self.z = 0, 0, 0
        m, x = self.m, at[0]
        self.look.window = self.at(x, at[1] - 8)
        self.look.faced = (self.at(x, at[1] + 8), at[1])
        self.put("hatch", x, 1, 0, 90, reach=130)                        # 9: a counter window
        self.put("hatchmesh", x, 1, 0, 90, reach=130)
        self.put("stand", x, -32, 0, 90, reach=130)
        for i in range(8):                                               # 10: the arms, full size, three steps of them
            row, col = divmod(i, 3)
            self.place(SHOW_T, x + (col - 1) * 64 + (32 if row == 2 else 0), -45 - 26 * row, (41, 64, 87)[row], 90, args=(i,))
        for th in m.things:
            if th["type"] == B.SHELF_T:
                th["renderstyle"] = "none"
        for dx in (-56, 56):
            self.put("tubecase", x + dx, -40, 124, 90)
            self.put("tubelamp", x + dx, -40, 123, 90)
        self.light(x, -30, 108, 140, (255, 250, 230))

    def rack(self, x, y1, y2, z):
        """The rack at the way out: its opening's face x, y1..y2, the way out's floor z."""
        import map_borrowed as B
        self.X, self.Y, self.z = 0, 0, z
        y = (y1 + y2) / 2
        self.put("rack", x - 1, y, 40, 180, reach=130)
        for i in range(8):
            row, col = divmod(i, 3)
            self.place(SHOW_T, x + (5, 17, 30)[row], y + ((col - 1) * 72 + (36 if row == 2 else 0)), 40 + (1, 24, 46)[row], 180, args=(i,))
        for th in self.m.things:
            if th["type"] == B.RACK_T:
                th["renderstyle"] = "none"
        for dy in (-56, 56):
            self.put("tubelamp", x + 7, y + dy, 111.5, 180)
        self.light(x + 2, y, 100, 120, (170, 166, 150))
