"""MAP17's and MAP18's looks (tools/look17.py): the slots a look fills, the names, and the drawing of
what is made of the look's wall (names over ways, door faces, MAP17's notes, MAP18's signs and levers).

Names: AJ17<kind><look><nn> (nn in base 36), so that a look's graphics never share a name with another
look's or with anything else in the package; built only when a build uses that look.
  W  a wall or a piece of furniture from the side (64 wide, laid by world position as MAP11's are)
  F  a flat (floor, ceiling, a top)
  P  a picture on a piece of wall (the place's wall behind it; a keeping look's: the wall as built)
  S  a name over a way (MAP11's named(): map_institute1.SIGNS), on the place's wall
  D  a door's face (map_institute1.FACES: MAP17's steel doors), on the place's wall
  N  a note of MAP17 (map_dispatch.NOTES), on the place's wall
  Y  a sign of a one-sided doorway (map_clockdept.SIGNPLATES), on the place's wall
  L  a lever of MAP18 (AJ17L<look><n> and its pulled state ...N), on the place's wall

A look is the module gfx_look17_<n>.py, and all of it is there (look 1 is the example; look 4 of a keeping look):
  NAME      its name on the board
  KEEP      True: a keeping look (look 4). What a spec does not give stays MAP11's Post Box as built: walls, floors
            and ceilings without `wall`, `floor`, `ceil`, every furniture side and top whose code is not in `sides`,
            `tops`, and always the names over ways, the door faces, the notes, the pictogram plates, the levers and
            MAP11's pictures (no DEFAULT is looked at). HANG's pictures are drawn on the wall that is cut, as built
            (look17._as_built): picture(pid, bg) gets bg that wall, from its ceiling to its floor
  PLACES    {place: spec}: every place of both maps (look17.GROUPS). A spec:
              wall   the style of its walls (and of a wall's continuation under a raised floor)
              floor, ceil   the styles of its floor and ceiling flats
              step   the style of a step's face (default: the wall's)
              sides  {MAP11's furniture code: style or (style, height)}: a bench, a desk, a stack ... from the side
              tops   {MAP11's top code: flat style}
              flats  {MAP11's floor or ceiling code: flat style}: where one place has two (MAP18's court)
              pics   {MAP11's picture code: picture id}: what hangs where Post Box hangs a picture
              rug, lite   the styles for MAP11's carpet strip under lights (AJRUG) and its lights (AJLITE)
  DEFAULT   dict(sides=..., tops=..., pics=...): for every place, under its own
  HANG      {"MAP17": [(a, b, picture id, place)], "MAP18": [...]}: its own pictures, on a free piece of wall
            (a multiple of 64 long; a-b as the wall is seen: the picture's left at a)
  wall(style, h)    -> Img 64 x h (seamless left to right: walls are laid by world position)
  flat(style)       -> Img 64 x 64
  picture(pid, bg)  -> Img of bg's size: the picture drawn over bg, the place's wall behind it
  plate(im, words, cx, y)   draws a name plate on im, centred at cx, its top at y
  SIGN      (ground, ink, rim, dark): the colours of MAP18's pictogram plate
"""
import importlib
import re

import gfx_dispatch as GD
import gfx_institute as GI
from gfx import Img, shade
from gfx_cinema import paste

WALLS = ("LB", "CK", "CO", "LA", "CA", "AR", "PU", "EX", "EV")
SIDES = {"DS": 40, "US": 48, "B4": 48, "B6": 64, "B9": 96, "TS": 32, "GF": 128, "SK": 256, "TK": 64, "PS": 64,
         "PI": 256, "MC": 256, "SR": 64}
PICS = {"ST": 128, "MO": 256, "NB": 128, "FD": 128, "CT": 64, "BB": 128, "CB": 128, "MN": 128, "CI": 128, "GA": 128,
        "CP": 128, "WS": 64, "SD": 128}
FLOORS = ("FL", "FC", "FA", "FN", "FR", "FP", "FE")
CEILS = ("KL", "KC", "KA", "KP", "KE", "KQ")
TOPS = ("DT", "UT", "BT", "TT", "PT", "GT")
B36 = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

_looks = {}
KEYS = {}           # (look, kind, key) -> name: what the maps of this build ask for
DRAW = {}           # name -> (look, kind, key)


def look(n):
    if n not in _looks:
        try:
            _looks[n] = importlib.import_module(f"gfx_look17_{n}")
        except ModuleNotFoundError:
            raise SystemExit(f"MAP17's and MAP18's look {n}: not built yet (tools/gfx_look17_{n}.py)")
    return _looks[n]


def code(tex, n, kind=None):
    """MAP11's part code of a texture of look n (AJI<code><n>), or None; `kind`: its first letter."""
    m = re.fullmatch(r"AJI([A-Z][A-Z0-9])" + str(n), tex or "")
    if m and (kind is None or m.group(1)[0] == kind):
        return m.group(1)
    return None


def _name(n, kind, key, one=False):
    k = (n, kind, key)
    if k not in KEYS:
        i = sum(1 for kk in KEYS if kk[0] == n and kk[1] == kind)
        num = B36[i] if one else B36[i // 36] + B36[i % 36]
        assert one and i < 36 or not one and i < 36 * 36, k
        KEYS[k] = f"AJ17{kind}{n}{num}"
        DRAW[KEYS[k]] = k
    return KEYS[k]


def _spec(mod, place):
    if place not in mod.PLACES:
        raise SystemExit(f"look {mod.__name__}: no place {place!r} in PLACES")
    return mod.PLACES[place]


def _get(mod, place, table, c):
    s = _spec(mod, place).get(table, {})
    if c in s:
        return s[c]
    d = mod.DEFAULT.get(table, {})
    if c not in d:
        raise SystemExit(f"look {mod.__name__}: no {table} {c!r} for {place!r}")
    return d[c]


class Names:
    """What one map asks for, each texture of Post Box given its place's in the look."""

    def __init__(self, mapname, n0, notes, plates):
        import map_institute1 as I1
        self.mapname, self.n0 = mapname, n0
        self.signs = {v: k for k, v in I1.SIGNS.items()}
        self.faces = {v: k for k, v in I1.FACES.items()}
        self.notes, self.plates = notes, {v: k for k, v in plates.items()}
        self.unknown = set()

    def wall(self, n, mod, place, h):
        return _name(n, "W", (_spec(mod, place)["wall"], h))

    def flat(self, n, mod, place, tex, ceiling=False):
        c = code(tex, self.n0)
        sp = _spec(mod, place)
        keep = getattr(mod, "KEEP", False)
        if c is None:
            if tex == "AJRUG" and "rug" in sp:
                return _name(n, "F", (sp["rug"],))
            if tex == "AJLITE" and "lite" in sp:
                return _name(n, "F", (sp["lite"],))
            return None
        if c in sp.get("flats", {}):
            return _name(n, "F", (sp["flats"][c],))
        if c in FLOORS:
            return _name(n, "F", (sp["floor"],)) if not keep or "floor" in sp else None
        if c in CEILS:
            return _name(n, "F", (sp["ceil"],)) if not keep or "ceil" in sp else None
        if c in TOPS:
            if keep:
                return _name(n, "F", (sp["tops"][c],)) if c in sp.get("tops", {}) else None
            return _name(n, "F", (_get(mod, place, "tops", c),))
        self.unknown.add(tex)
        return None

    def picture(self, n, mod, place, h, pid, w, shift=0):
        return _name(n, "P", (pid, _spec(mod, place)["wall"], h, w, shift))

    def picture_on(self, n, pid, w, tex, h, shift, top, high):
        """A keeping look's picture: on the wall as built (look17._as_built), `tex` over and over to h."""
        return _name(n, "P", (pid, ("as built", tex), h, w, shift, top, high))

    def side(self, n, mod, place, h, tex, part, unpegged=False):
        """(new name or None, whether it is the place's wall)."""
        sp = _spec(mod, place)
        c = code(tex, self.n0)
        if getattr(mod, "KEEP", False):                 # a keeping look: its walls and furniture where it says, else as built
            if c in WALLS and "wall" in sp:
                if part == "bottom" and not unpegged:
                    return _name(n, "W", (sp.get("step") or sp["wall"], 64)), False
                return self.wall(n, mod, place, h), True
            if c in SIDES and c in sp.get("sides", {}):
                st = sp["sides"][c]
                style, sh = st if isinstance(st, tuple) else (st, SIDES[c])
                return _name(n, "W", (style, sh)), False
            return None, False
        if c in WALLS:
            if part == "bottom" and not unpegged:
                return _name(n, "W", (sp.get("step") or mod.DEFAULT.get("step") or sp["wall"], 64)), False
            return self.wall(n, mod, place, h), True
        if c in SIDES:
            st = _get(mod, place, "sides", c)
            style, sh = st if isinstance(st, tuple) else (st, SIDES[c])
            return _name(n, "W", (style, sh)), False
        if c in PICS:
            return self.picture(n, mod, place, h, _get(mod, place, "pics", c), PICS[c]), False
        if c == "CL":                                   # MAP18's lever (gfx.levers on MAP11's wall)
            return _name(n, "L", (sp["wall"], h), one=True), False
        if tex in self.signs:
            _, part_, words, shift, w, oh = self.signs[tex]
            return _name(n, "S", (sp["wall"], h, words, shift, w, oh)), False
        if tex in self.faces:
            _, part_, shift, keys, words = self.faces[tex]
            return _name(n, "D", (sp["wall"], h, shift, keys, words)), False
        if tex in self.notes:
            part_, shift, what = self.notes[tex]
            return _name(n, "N", (sp["wall"], h, shift, what)), False
        if tex in self.plates:
            _, part_, shift, top, reps = self.plates[tex]
            return _name(n, "Y", (sp["wall"], h, shift, top, reps * GI.HEIGHT.get(part_, 256))), False
        if tex.startswith("AJI") and tex.endswith(str(self.n0)) or tex.startswith(("AJIS", "AJID", "AJIY")):
            self.unknown.add(tex)                       # (the checkers' boards AJDNP1, AJDNK2 are not MAP11's: untouched)
        return None, False

    def check(self):
        if self.unknown:
            raise SystemExit(f"{self.mapname}'s look: Post Box's {sorted(self.unknown)} have no slot")


# === drawing ========================================================================================
def tiled(im, w, h, shift=0):
    """im (64 wide) over w by h, starting `shift` into its 64, from its top down."""
    out = Img(w, h)
    for y in range(h):
        for x in range(w):
            out.px[y * w + x] = list(im.px[(y % im.h) * im.w + (x + shift) % im.w])
    return out


def as_built(tex, cache={}):
    """MAP11's wall `tex` (AJI<part><look>) as gfx_institute draws it into the package."""
    if tex not in cache:
        m = re.fullmatch(r"AJI([A-Z][A-Z0-9])([1-3])", tex)
        assert m and m.group(1) in WALLS, tex
        cache[tex] = GI.wall(int(m.group(2)), m.group(1))
    return cache[tex]


def wall_of(mod, style, h, cache={}):
    k = (mod.__name__, style, h)
    if k not in cache:
        im = mod.wall(style, h)
        assert (im.w, im.h) == (64, h), (k, im.w, im.h)
        cache[k] = im
    return cache[k]


def note_on(bg, seq, seed, torn=0, piece=None, top=120):
    p = GD.paper(seq, 36, 50, seed, tilt=1, torn=torn, part=piece)
    paste(bg, p, 12, bg.h - top)
    return bg


def draw(name):
    n, kind, key = DRAW[name]
    mod = look(n)
    if kind == "W":
        style, h = key
        return wall_of(mod, style, h)
    if kind == "F":
        im = mod.flat(key[0])
        assert (im.w, im.h) == (64, 64), key
        return im
    if kind == "P":
        pid, style, h, w, shift, *rows = key
        if isinstance(style, tuple):                    # a keeping look's: on the wall as built, from its ceiling to its floor
            top, high = rows
            im = tiled(as_built(style[1]), w, h, shift)
            sub = Img(w, high)
            sub.px = [list(p) for p in im.px[top * w:(top + high) * w]]
            sub = mod.picture(pid, sub)
            assert (sub.w, sub.h) == (w, high), (name, sub.w, sub.h)
            im.px[top * w:(top + high) * w] = [list(p) for p in sub.px]
            return im
        return mod.picture(pid, tiled(wall_of(mod, style, h), w, h, shift))
    if kind == "S":
        style, h, words, shift, w, oh = key
        im = tiled(wall_of(mod, style, h), w, h, shift)
        mod.plate(im, words, w // 2, h - oh - 15)
        return im
    if kind == "D":                                     # the wall, the leaf at its foot (Post Box's: a door is not dressed)
        style, h, shift, keys, words = key
        im = tiled(wall_of(mod, style, h), 64, h, shift)
        im.rect(0, h - 100, 64, h - 96, (40, 38, 36))
        paste(im, GI.leaf(3, keys), 0, h - 96)
        if words:
            mod.plate(im, words, 32, h - 96 - 19)
        return im
    if kind == "N":
        style, h, shift, what = key
        bg = tiled(wall_of(mod, style, h), 64, h, shift)
        if what == "shutter":                           # the bay's shutter (gfx_dispatch.shutter_note on this wall)
            steel = (132, 138, 148)
            bg.rect(0, h - 96, 64, h, steel)
            for y in range(h - 96, h, 8):
                bg.rect(0, y, 64, y + 1, shade(steel, 0.5))
                bg.rect(0, y + 1, 64, y + 2, (176, 182, 192))
            bg.rect(0, h - 8, 64, h, shade(steel, 0.6))
            bg.rect(24, h - 6, 40, h - 2, (200, 204, 210))
            paste(bg, GD.paper(GD.ORDERS["bay"], 44, 60, 9), 10, h - 80)
            mod.plate(bg, "BAY", 32, h - 114)
            return bg
        if what.startswith("stub:"):
            w = what[5:]
            return note_on(bg, GD.ORDERS[w], 4, GD.TORN[w], "stub", top=80)
        t = GD.TORN.get(what, 0)
        return note_on(bg, GD.ORDERS[what], 4, t, "rest" if t else None)
    if kind == "Y":                                     # gfx_clockdept.plate_sign on this wall
        style, h, shift, top, total = key
        im = tiled(wall_of(mod, style, h), 64, total, shift)
        ground, ink, rim, dark = mod.SIGN
        import gfx_clockdept as GC
        x0, y0 = 16, top
        im.rect(x0 + 1, y0 + 1, x0 + 33, y0 + 33, (40, 38, 36))
        im.rect(x0, y0, x0 + 32, y0 + 32, ground)
        im.frame(x0, y0, x0 + 32, y0 + 32, rim, 1)
        for y, row in enumerate(GC.PICTO):
            for x, ch in enumerate(row):
                if ch == "#":
                    im.set(x0 + 2 + x, y0 + 2 + y, ink)
                elif ch == "+":
                    im.set(x0 + 2 + x, y0 + 2 + y, dark)
        for sx, sy in ((x0 + 2, y0 + 2), (x0 + 29, y0 + 2), (x0 + 2, y0 + 29), (x0 + 29, y0 + 29)):
            im.set(sx, sy, rim)
        return im
    raise AssertionError(name)


def make(out):
    """Draws what this build's maps asked for (nothing when both maps are as built)."""
    import gfx
    levers = []
    for name in sorted(DRAW):
        n, kind, key = DRAW[name]
        if kind == "L":
            style, h = key
            wall = wall_of(look(n), style, h)
            out[f"textures/{name}.png"] = gfx.lever(wall, False, h).png()
            out[f"textures/{name}N.png"] = gfx.lever(wall, True, h).png()
            levers.append(name)
            continue
        k = f"{'flats' if kind == 'F' else 'textures'}/{name}.png"
        assert k not in out, k
        out[k] = draw(name).png()
    if levers:                                          # they work as MAP11's do: a switch each (ANIMDEFS)
        out["animdefs.txt"] = out["animdefs.txt"] + "".join(f"switch {n} on pic {n}N tics 0\n" for n in levers).encode()
