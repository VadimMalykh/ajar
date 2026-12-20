# onside_lean.py <dir>: the side lab's MODE 6 (PLAN.md, "The side lab: the imp on its wall", the tilt): the frozen
# imp's card length in its stencil views, measured in the pictures. For each "AJARTEST lenview" line of <dir>/log.txt,
# shot n (the n-th of <dir>/Screenshot*.png, sorted): the magenta pixels' extent along the card's axis as projected from
# the logged eye, against the length the same card makes face-on at that distance (the reference view's pixels per
# radian times the angle that length makes there). Prints one line a view and "LENGTH worst measured ..." (>= 0.45).
import sys, math, re, os, glob
from PIL import Image
d = sys.argv[1]
shots = sorted(s for s in glob.glob(os.path.join(d, "*.png")) if os.path.basename(s).startswith("Screenshot"))
views = []
for line in open(d + "/log.txt", errors="replace"):
    m = re.search(r"AJARTEST lenview (\d+) ref (\d) eye (\S+) (\S+) (\S+) view (\S+) (\S+) feet (\S+) (\S+) (\S+) head (\S+) (\S+) (\S+) rows (\d+) k (\S+) seen (\S+)", line)
    if m:
        g = m.groups(); views.append(dict(n=int(g[0]), ref=g[1] == "1", eye=tuple(map(float, g[2:5])), va=float(g[5]), vp=float(g[6]),
            feet=tuple(map(float, g[7:10])), head=tuple(map(float, g[10:13])), rows=int(g[13]), k=float(g[14]), seen=float(g[15])))
def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def ln(a): return math.sqrt(dot(a, a))
def proj(v, p, W, H):
    r = list(sub(p, v["eye"])); r[2] *= 1.2
    a, q = math.radians(v["va"]), math.radians(v["vp"])
    fw = (math.cos(a) * math.cos(q), math.sin(a) * math.cos(q), -math.sin(q)); rt = (math.sin(a), -math.cos(a), 0)
    up = (math.cos(a) * math.sin(q), math.sin(a) * math.sin(q), math.cos(q)); F = H * 2 / 3
    z = dot(r, fw); return (W / 2 + F * dot(r, rt) / z, H / 2 - F * dot(r, up) / z)
def full_angle(v):
    f, h = v["feet"], v["head"]; m = tuple((x + y) / 2 for x, y in zip(f, h))
    return 2 * math.atan(ln(sub(h, f)) / 2 / ln(sub(m, v["eye"])))
def measure(v):
    im = Image.open(shots[v["n"]]).convert("RGB"); W, H = im.size; px = im.load()
    pts = [(x, y) for y in range(H) for x in range(W) if px[x, y][0] > 150 and px[x, y][2] > 150 and px[x, y][1] < 100]
    if not pts: return 0, 0, None
    fp, hp = proj(v, v["feet"], W, H), proj(v, v["head"], W, H)
    u = sub(hp, fp); L = ln(u)
    if L < 3: return len(pts), 0, None
    u = (u[0] / L, u[1] / L); s = [p[0] * u[0] + p[1] * u[1] for p in pts]
    return len(pts), max(s) - min(s), (fp, hp)
res = {v["n"]: measure(v) for v in views}
ref = [v for v in views if v["ref"]][0]
F = res[ref["n"]][1] / (ref["seen"] * full_angle(ref))
worst = 9
for v in views:
    cnt, ext, pp = res[v["n"]]
    r = ext / (F * full_angle(v)) if F else 0
    if not v["ref"]: worst = min(worst, r)
    print("v%02d %s pixels %6d extent %6.1f px  measured %.3f  engine %.3f%s" % (v["n"], "ref" if v["ref"] else "   ", cnt, ext, r, v["seen"],
        "" if pp else "  (axis not projected)"))
print("LENGTH worst measured %.3f (>= 0.45: %s)" % (worst, "ok" if worst >= 0.45 else "FAILED"))
