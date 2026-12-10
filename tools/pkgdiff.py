"""Compares two packages entry by entry: python3 tools/pkgdiff.py a.pk3 b.pk3 (standard library only; CPython or
PyPy). Exit 0 when every entry is there in both and identical (name, size, CRC), 1 otherwise.

For an entry that differs it says more:
  - a PNG: its size in pixels, how many pixels differ and by how much at most (in levels, 0 to 255, of any channel);
  - a map (maps/*.wad): the TEXTMAP compared as geometry, without numbering: the multisets of sectors (all their
    fields), of sidedefs (their fields, the sector replaced by the sector's fields), of linedefs (their fields, the
    end points as coordinates, the sides replaced by their content) and of things. "same geometry, other numbering"
    when those are equal; otherwise what is only in one of them, by kind. The other lumps byte for byte.
(PLAN.md, "The build under PyPy", 2026-12-10.)
"""
import collections
import re
import struct
import sys
import zipfile
import zlib


# --- PNG -----------------------------------------------------------------------------------------------------------
def png_pixels(data):
    """(width, height, rows): each row a list of RGBA tuples. 8-bit (and palette or grey below 8) only, no interlace."""
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    pos, idat, pal, trns = 8, [], None, None
    while pos < len(data):
        n, tag = struct.unpack(">I4s", data[pos:pos + 8])
        body = data[pos + 8:pos + 8 + n]
        pos += 12 + n
        if tag == b"IHDR":
            w, h, depth, ctype, _, _, inter = struct.unpack(">IIBBBBB", body)
        elif tag == b"PLTE":
            pal = [tuple(body[i:i + 3]) for i in range(0, len(body), 3)]
        elif tag == b"tRNS":
            trns = body
        elif tag == b"IDAT":
            idat.append(body)
        elif tag == b"IEND":
            break
    if inter or depth == 16:
        raise ValueError(f"PNG not read here (depth {depth}, interlace {inter})")
    chans = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[ctype]
    bpp = max(1, chans * depth // 8)                  # bytes per pixel, for the filters
    stride = (w * chans * depth + 7) // 8
    raw = zlib.decompress(b"".join(idat))
    prev, rows, at = bytearray(stride), [], 0
    for _ in range(h):
        kind, line = raw[at], bytearray(raw[at + 1:at + 1 + stride])
        at += 1 + stride
        for i in range(stride):
            a = line[i - bpp] if i >= bpp else 0
            b = prev[i]
            c = prev[i - bpp] if i >= bpp else 0
            if kind == 1:
                line[i] = (line[i] + a) & 255
            elif kind == 2:
                line[i] = (line[i] + b) & 255
            elif kind == 3:
                line[i] = (line[i] + (a + b) // 2) & 255
            elif kind == 4:
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                line[i] = (line[i] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        prev = line
        if depth < 8:
            per = 8 // depth
            vals = [(line[x // per] >> (8 - depth * (x % per + 1))) & ((1 << depth) - 1) for x in range(w)]
        else:
            vals = list(line)
        if ctype == 3:
            row = [pal[v] + ((trns[v] if trns and v < len(trns) else 255),) for v in vals]
        elif ctype == 0:
            scale = 255 // ((1 << depth) - 1)
            row = [(v * scale,) * 3 + (255,) for v in vals]
        elif ctype == 4:
            row = [(vals[i],) * 3 + (vals[i + 1],) for i in range(0, len(vals), 2)]
        elif ctype == 2:
            row = [tuple(vals[i:i + 3]) + (255,) for i in range(0, len(vals), 3)]
        else:
            row = [tuple(vals[i:i + 4]) for i in range(0, len(vals), 4)]
        rows.append(row)
    return w, h, rows


def png_diff(a, b):
    try:
        wa, ha, ra = png_pixels(a)
        wb, hb, rb = png_pixels(b)
    except Exception as e:                            # noqa: BLE001 (any PNG this does not read: say so)
        return f"PNG not compared ({e})"
    if (wa, ha) != (wb, hb):
        return f"PNG {wa}x{ha} against {wb}x{hb}"
    n = most = 0
    for row_a, row_b in zip(ra, rb):
        for p, q in zip(row_a, row_b):
            if p != q:
                n += 1
                most = max(most, max(abs(x - y) for x, y in zip(p, q)))
    if not n:
        return f"PNG {wa}x{ha}: same pixels, other bytes"
    return f"PNG {wa}x{ha}: {n} of {wa * ha} pixels differ, by {most} at most"


# --- maps ----------------------------------------------------------------------------------------------------------
def lumps(wad):
    count, at = struct.unpack("<ii", wad[4:12])
    out = []
    for i in range(count):
        pos, size, name = struct.unpack("<ii8s", wad[at + 16 * i:at + 16 * i + 16])
        out.append((name.rstrip(b"\0").decode("latin-1"), wad[pos:pos + size]))
    return out


BLOCK = re.compile(r'(\w+)\s*\{((?:[^"}]|"(?:[^"\\]|\\.)*")*)\}')
FIELD = re.compile(r'(\w+)\s*=\s*("(?:[^"\\]|\\.)*"|[^;]*?)\s*;')


def records(text):
    """{kind: [dict of fields]} in the file's order, and the fields outside any record (namespace)."""
    out = collections.defaultdict(list)
    for kind, body in BLOCK.findall(text):
        out[kind.lower()].append(dict(FIELD.findall(body)))
    top = dict(FIELD.findall(BLOCK.sub("", text)))
    return out, top


def geometry(text):
    """The map as multisets without numbering: {kind: Counter of canonical records}, and the global fields."""
    rec, top = records(text)
    verts = [(d.get("x"), d.get("y")) for d in rec["vertex"]]
    sectors = [tuple(sorted(d.items())) for d in rec["sector"]]

    def side(i):
        d = dict(rec["sidedef"][int(i)])
        sec = sectors[int(d.pop("sector"))]
        return tuple(sorted(d.items())) + (("sector", sec),)

    def line(d):
        d = dict(d)
        out = [("v1", verts[int(d.pop("v1"))]), ("v2", verts[int(d.pop("v2"))])]
        for k in ("sidefront", "sideback"):
            if k in d:
                out.append((k, side(d.pop(k))))
        return tuple(sorted(d.items())) + tuple(out)

    used = {int(d[k]) for d in rec["linedef"] for k in ("sidefront", "sideback") if k in d}
    return {
        "sector": collections.Counter(sectors),
        "sidedef": collections.Counter(side(i) for i in range(len(rec["sidedef"]))),
        "linedef": collections.Counter(line(d) for d in rec["linedef"]),
        "thing": collections.Counter(tuple(sorted(d.items())) for d in rec["thing"]),
        "vertex": collections.Counter(verts),
        "sidedef not on any line": collections.Counter(side(i) for i in range(len(rec["sidedef"])) if i not in used),
        "kinds": collections.Counter({k: len(v) for k, v in rec.items()}),
    }, top


def short(r, width=200):
    s = repr(r)
    return s if len(s) <= width else s[:width] + "..."


def wad_diff(a, b, most=6):
    la, lb = lumps(a), lumps(b)
    if [n for n, _ in la] != [n for n, _ in lb]:
        return [f"lumps {[n for n, _ in la]} against {[n for n, _ in lb]}"]
    out = []
    for (name, da), (_, db) in zip(la, lb):
        if da == db:
            continue
        if name != "TEXTMAP":
            out.append(f"lump {name} differs ({len(da)} against {len(db)} bytes)")
            continue
        (ga, ta), (gb, tb) = geometry(da.decode("latin-1")), geometry(db.decode("latin-1"))
        before = len(out)
        if ta != tb:
            out.append(f"TEXTMAP's global fields: {ta} against {tb}")
        for kind in ga:
            only_a, only_b = ga[kind] - gb[kind], gb[kind] - ga[kind]
            if kind == "kinds":
                if only_a or only_b:
                    out.append(f"records: {dict(ga[kind])} against {dict(gb[kind])}")
                continue
            if only_a or only_b:
                out.append(f"{kind}: {sum(only_a.values())} only in the first, {sum(only_b.values())} only in the second")
                for tag, only in (("first", only_a), ("second", only_b)):
                    for r in list(only.elements())[:most]:
                        out.append(f"    only in the {tag}: {short(r)}")
        if len(out) == before:
            out.append("same geometry, other numbering")
    return out or ["same lumps, other bytes?"]


# --- packages ------------------------------------------------------------------------------------------------------
def main(path_a, path_b):
    za, zb = zipfile.ZipFile(path_a), zipfile.ZipFile(path_b)
    ia = {i.filename: i for i in za.infolist()}
    ib = {i.filename: i for i in zb.infolist()}
    only_a, only_b = sorted(set(ia) - set(ib)), sorted(set(ib) - set(ia))
    differ = sorted(n for n in set(ia) & set(ib)
                    if (ia[n].file_size, ia[n].CRC) != (ib[n].file_size, ib[n].CRC))
    for n in only_a:
        print(f"only in {path_a}: {n}")
    for n in only_b:
        print(f"only in {path_b}: {n}")
    for n in differ:
        a, b = za.read(n), zb.read(n)
        head = f"{n}: {len(a)} against {len(b)} bytes"
        if n.lower().endswith(".png"):
            print(f"{head}; {png_diff(a, b)}")
        elif n.lower().startswith("maps/") and n.lower().endswith(".wad"):
            print(f"{head}; " + "\n    ".join(wad_diff(a, b)))
        else:
            print(head)
    same = len(set(ia) & set(ib)) - len(differ)
    print(f"{len(ia)} and {len(ib)} entries: {same} identical, {len(differ)} differ, "
          f"{len(only_a)} only in the first, {len(only_b)} only in the second")
    return 0 if not (only_a or only_b or differ) else 1


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
