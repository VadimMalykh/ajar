"""The pictures of src/zscript/glesview.zs: which to take, and what differs in them between the two backends (PLAN.md,
"The GLES doors viewed"). tools/glesview.sh calls it; in a container with PIL (ajar-pil) but for `entries`.

  glesview.py entries LIST MAP [N]      portalcheck.py's output for one map (--shown) as ajar_glesview's values, N (8)
                                        portals to a run: a line per run
  glesview.py keep B0DIR B2DIR KEEPDIR  the two runs' pictures compared: a line per stand, and the pair as JPEGs in
                                        KEEPDIR/<MAP>_<P>_s<k>[_<Q>]_{b0,b2}.jpg (the raw pictures may go then)
  glesview.py sheet OUT.png KEEPDIR W NAME...   pairs side by side (OpenGL left, GLES right), each W wide; NAME: MAP_P_sK
  glesview.py tile OUT.png KEEPDIR W COLS NAME...   the GLES pictures alone

The compare: the OpenGL backend (vid_preferbackend 0) clips what lies behind a door's far side, GLES (2) does not; all else
they draw the same to the pixel, but the glow of dynamic lights, a flickering light and what moves by itself. Each stand has
two pictures per backend, 9 tics apart: the difference of a pixel is the least of the four pairs, so an animated flat
falls out mostly. Both are brightened first by the same gain (a dark room counts as a bright one). `blocks`: the 16 by 16
blocks whose mean difference is over 12: a foreign ceiling, floor or wall is a patch of them.
"""
from collections import Counter
import glob
import os
import re
import sys


def entries(path, mp, n=8):
    ids = []
    for l in open(path):
        m = re.match(r"(\S+) portal (\d+) ", l)
        if m and m[1] == mp and m[2] not in ids:
            ids.append(m[2])
    return ["/".join(ids[i:i + n]) for i in range(0, len(ids), n)]


def load(d):
    v = []
    for l in open(d + "/log.txt", errors="replace"):
        m = re.match(r"AJARTEST glesview (\d+) (\S+) (\d+) via (\d+) stand (\d+)", l)
        if m:
            k = (m[2], int(m[3]), int(m[5]), int(m[4]))
            while k in v:                         # the same two again in another entry (P@Q and P@Q=...): stands 100.., 200..
                k = (k[0], k[1], k[2] + 100, k[3])
            v.append(k)
    p = sorted(glob.glob(d + "/Screenshot*.png"), key=lambda f: os.stat(f).st_mtime_ns)
    assert len(p) == 2 * len(v), f"{d}: {len(p)} pictures, {len(v)} stands"
    return {k: p[2 * i:2 * i + 2] for i, k in enumerate(v)}


def differ(a, b):
    from PIL import Image, ImageChops
    least = None
    A, B = [[Image.open(f).convert("RGB") for f in z] for z in (a, b)]
    h = A[0].convert("L").histogram()
    n, c, top = sum(h), 0, 0
    for i, x in enumerate(h):
        c += x
        if c <= 0.95 * n:
            top = i
    gain = max(1.0, min(6.0, 200.0 / max(top, 1)))
    for x in A:
        for y in B:
            r, g, bl = ImageChops.difference(x, y).split()
            m = ImageChops.lighter(ImageChops.lighter(r, g), bl)
            least = m if least is None else ImageChops.darker(least, m)
    least = least.point(lambda v: min(255, int(v * gain)))
    W, H = least.size
    small = least.resize((W // 16, H // 16), Image.BOX)
    box = small.point(lambda v: 255 if v > 12 else 0).getbbox()
    return sum(small.histogram()[13:]), 100 * sum(least.histogram()[25:]) / n, gain, box and tuple(16 * t for t in box)


def main(a):
    if a[0] == "entries":
        print("\n".join(entries(a[1], a[2], *map(int, a[3:]))))
    elif a[0] == "keep":
        from PIL import Image
        A, B = load(a[1]), load(a[2])
        os.makedirs(a[3], exist_ok=True)
        from multiprocessing import Pool
        both = [k for k in A if k in B]
        with Pool(5) as pool:
            found = dict(zip(both, pool.starmap(differ, [(A[k], B[k]) for k in both])))
        through = Counter(k[:3] for k in A)       # (the same stand through more than one opening: P@Q entries)
        for k in A:
            if k not in B:
                print(f"{k[0]}_{k[1]}_s{k[2]} via {k[3]} NOT IN {a[2]}")
                continue
            bl, pc, gain, box = found[k]
            name = f"{k[0]}_{k[1]}_s{k[2]}" + (f"_{k[3]}" if through[k[:3]] > 1 else "")
            print(f"{name} via {k[3]} blocks {bl} over24 {pc:.2f}% gain {gain:.1f} box {box}")
            for z, w in ((A, "b0"), (B, "b2")):
                Image.open(z[k][0]).convert("RGB").save(f"{a[3]}/{name}_{w}.jpg", quality=88)
    else:
        from PIL import Image, ImageDraw
        pairs = a[0] == "sheet"
        W = int(a[3])
        cols = 2 if pairs else int(a[4])
        names = a[4:] if pairs else a[5:]
        ims = []
        for nm in names:
            for w in ("b0", "b2") if pairs else ("b2",):
                x = Image.open(f"{a[2]}/{nm}_{w}.jpg")
                x = x.resize((W, x.size[1] * W // x.size[0]))
                ImageDraw.Draw(x).text((6, 4), f"{nm} {'OpenGL' if w == 'b0' else 'GLES'}", fill=(255, 255, 0))
                ims.append(x)
        H = ims[0].size[1]
        s = Image.new("RGB", (cols * (W + 4), -(-len(ims) // cols) * (H + 4)))
        for i, x in enumerate(ims):
            s.paste(x, (i % cols * (W + 4), i // cols * (H + 4)))
        s.save(a[1])


if __name__ == "__main__":
    main(sys.argv[1:])
