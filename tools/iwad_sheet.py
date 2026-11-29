"""IWAD textures, flats and sprites by name on one sheet (tools/board25_shots.sh: the Doom look's own names). In the
ajar-pil image, the IWAD mounted: python3 tools/iwad_sheet.py /iwad/doom2.wad out.jpg NAME ... or --look n (every
name tools/gfx_look25_<n>.py uses: its walls, flats and pictures' stand-ins, and its things' sprites)."""
import struct, sys
from PIL import Image, ImageDraw
def load(path):
    d = open(path, "rb").read()
    k, n, at = struct.unpack_from("<4sii", d, 0)
    dir_ = []
    for i in range(n):
        p, s, nm = struct.unpack_from("<ii8s", d, at + 16 * i)
        dir_.append((nm.rstrip(b"\0").decode("latin1").upper(), p, s))
    return d, dir_
class W:
    def __init__(self, path):
        self.d, self.dir = load(path)
        self.lump = {}
        for nm, p, s in self.dir:
            self.lump.setdefault(nm, (p, s))
        p, s = self.lump["PLAYPAL"]
        self.pal = [tuple(self.d[p + 3 * i:p + 3 * i + 3]) for i in range(256)]
        p, s = self.lump["PNAMES"]
        n = struct.unpack_from("<i", self.d, p)[0]
        self.pnames = [self.d[p + 4 + 8 * i:p + 12 + 8 * i].rstrip(b"\0").decode().upper() for i in range(n)]
        self.tex = {}
        for tl in ("TEXTURE1", "TEXTURE2"):
            if tl not in self.lump: continue
            p, s = self.lump[tl]
            n = struct.unpack_from("<i", self.d, p)[0]
            offs = struct.unpack_from(f"<{n}i", self.d, p + 4)
            for o in offs:
                q = p + o
                nm = self.d[q:q + 8].rstrip(b"\0").decode().upper()
                w, h = struct.unpack_from("<hh", self.d, q + 12)
                pc = struct.unpack_from("<h", self.d, q + 20)[0]
                patches = [struct.unpack_from("<hhhhh", self.d, q + 22 + 10 * j)[:3] for j in range(pc)]
                self.tex[nm] = (w, h, patches)
        self.flats, self.sprites = set(), set()
        mode = None
        for nm, p, s in self.dir:
            if nm in ("F_START", "FF_START"): mode = "f"; continue
            if nm in ("F_END", "FF_END"): mode = None; continue
            if nm in ("S_START", "SS_START"): mode = "s"; continue
            if nm in ("S_END", "SS_END"): mode = None; continue
            if mode == "f" and s == 4096: self.flats.add(nm)
            if mode == "s": self.sprites.add(nm)
    def pic(self, nm):
        p, s = self.lump[nm]
        w, h, lo, to = struct.unpack_from("<hhhh", self.d, p)
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        px = im.load()
        cols = struct.unpack_from(f"<{w}I", self.d, p + 8)
        for x, c in enumerate(cols):
            q = p + c
            while self.d[q] != 255:
                top, ln = self.d[q], self.d[q + 1]
                for i in range(ln):
                    if 0 <= top + i < h:
                        px[x, top + i] = self.pal[self.d[q + 3 + i]] + (255,)
                q += ln + 4
        return im, (lo, to)
    def texture(self, nm):
        if nm in self.tex:
            w, h, patches = self.tex[nm]
            im = Image.new("RGBA", (w, h), (0, 0, 0, 255))
            for ox, oy, pi in patches:
                pim, _ = self.pic(self.pnames[pi])
                im.alpha_composite(pim, (max(ox, 0), max(oy, 0))) if ox >= 0 and oy >= 0 else im.paste(pim, (ox, oy), pim)
            return im
        if nm in self.flats:
            p, s = self.lump[nm]
            im = Image.new("RGBA", (64, 64))
            im.putdata([self.pal[b] + (255,) for b in self.d[p:p + 4096]])
            return im
        cand = sorted(s for s in self.sprites if s.startswith(nm))
        if cand:
            return self.pic(cand[0])[0]
        return None
def look_names(n):
    import importlib.util, os
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"gfx_look25_{n}.py")
    spec = importlib.util.spec_from_file_location("lk", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    names = set()
    for d in list(mod.REGIONS.values()) + [getattr(mod, "DEFAULT", {})]:
        for k, v in d.items():
            if isinstance(v, str):
                names.add(v)
            elif k == "pics":
                names |= set(v.values())
            elif k == "things":
                names |= {t[0] for t in v}
    return sorted(names)


if __name__ == "__main__":
    w = W(sys.argv[1])
    out = sys.argv[2]
    names = sys.argv[3:]
    if names[:1] == ["--look"]:
        names = look_names(names[1])
    ims = [(n, w.texture(n)) for n in names]
    cell = []
    for n, im in ims:
        if im is None:
            print("MISSING", n)
            continue
        sc = 2 if max(im.size) <= 128 else 1
        cell.append((n, im.resize((im.width * sc, im.height * sc), Image.NEAREST)))
    W_ = 1600
    x = y = 0
    rowh = 0
    pos = []
    for n, im in cell:
        if x + im.width > W_:
            x = 0
            y += rowh + 16
            rowh = 0
        pos.append((n, im, x, y))
        x += im.width + 8
        rowh = max(rowh, im.height)
    sheet = Image.new("RGB", (W_, y + rowh + 16), (40, 40, 40))
    dr = ImageDraw.Draw(sheet)
    for n, im, x, y in pos:
        sheet.paste(im, (x, y + 14), im)
        dr.text((x, y), n, fill=(255, 255, 0))
    sheet.save(out, quality=88)
    print(f"{out}: {len(cell)} of {len(names)}")
