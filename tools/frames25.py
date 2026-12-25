"""MAP27 MODE 25's screenshots named by the tic each shows (src/zscript/map27test.zs, Door25).

    python3 tools/frames25.py <the run's folder>

Run the mode with EXTRA="+set con_notifylines 0": the console's lines on the screen cover the tic drawn into the frame
otherwise, no shot can be read, and this deletes them all.

The renderer of the smoke tests falls behind the game now and then (a shot may show a frame some tics old), so each
frame carries its tic at its top left (Map27Test.RenderOverlay: a white square, then 12 squares, white for a 1, the
lowest bit first). Each shot is read, renamed MODE25_<part>_t<tic>.png by the log's "frame" line of that tic (part A,
the yard; B, the night room), and one line printed: its name, the door's opening, the frame face's portal, the slave's
opening. Shots of a tic already had, shots outside A and B and those in the door's wait at the top (but the first) are
deleted. No libraries: a PNG's first rows are enough (8-bit RGB or RGBA, as GZDoom writes them).
"""
import os
import re
import struct
import sys
import zlib


def top_rows(path, rows=10):
    data = open(path, "rb").read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", path
    i, idat, w = 8, b"", 0
    while i < len(data):
        n, kind = struct.unpack(">I4s", data[i:i + 8])
        body = data[i + 8:i + 8 + n]
        if kind == b"IHDR":
            w, h, depth, ctype = struct.unpack(">IIBB", body[:10])
            assert depth == 8 and ctype in (2, 6), (path, depth, ctype)
            bpp = 3 if ctype == 2 else 4
        elif kind == b"IDAT":
            idat += body
            if len(idat) > 1 << 16:
                break                      # (the first rows are in the first bytes)
        i += 12 + n
    raw = zlib.decompressobj().decompress(idat, (w * bpp + 1) * rows)
    stride, prev, out = w * bpp, bytearray(w * bpp), []
    for r in range(rows):
        f, line = raw[r * (stride + 1)], bytearray(raw[r * (stride + 1) + 1:(r + 1) * (stride + 1)])
        for x in range(stride):
            a = line[x - bpp] if x >= bpp else 0
            b, c = prev[x], prev[x - bpp] if x >= bpp else 0
            if f == 1: line[x] = (line[x] + a) & 255
            elif f == 2: line[x] = (line[x] + b) & 255
            elif f == 3: line[x] = (line[x] + (a + b) // 2) & 255
            elif f == 4:
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                line[x] = (line[x] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        out.append(line)
        prev = line
    return out, bpp


def stamp(path):
    rows, bpp = top_rows(path)
    lit = lambda x, y: sum(rows[y][x * bpp:x * bpp + 3]) > 600
    if not lit(5, 5):
        return None
    return sum(1 << b for b in range(12) if lit(13 + 8 * b, 5))


def main(d):
    state, shots = {}, []
    for line in open(os.path.join(d, "log.txt"), errors="replace"):
        m = re.search(r"AJARTEST info frame (\S+) tic=(\d+) open=([\d.-]+) portal131=(\S+) slave=([\d.-]+)", line)
        if m:
            state[int(m.group(2))] = (m.group(1), float(m.group(3)), m.group(4), float(m.group(5)))
            continue
        m = re.search(r"Captured (\S+)", line)
        if m:
            shots.append(os.path.join(d, os.path.basename(m.group(1))))
    seen, top = set(), set()
    for src in shots:
        if not os.path.exists(src):
            continue
        t = stamp(src)
        part, op, portal, slave = state.get(t, ("?", -1, "?", -1))
        if t in seen or part not in ("A", "B") or (op > 107 and part in top):
            os.remove(src)
            continue
        seen.add(t)
        if op > 107:
            top.add(part)
        dst = os.path.join(d, "MODE25_%s_t%03d.png" % (part, t))
        os.rename(src, dst)
        print("%s open %.0f, the frame face's portal %s, the slave %.0f" % (os.path.basename(dst), op, portal, slave))


if __name__ == "__main__":
    main(sys.argv[1])
