"""MAP20, the blank door in a sealed filter house: a throwaway model (the level's rule of flow, map_highwater.Flow).
Basins: W the intake (one water with a chamber in the lower yard: frame 161 outside, frame 162 inside),
F the clear-water tank (frame 163, found full, a cell in its floor behind a pressure door: the key),
G the wash-water tower (frame 164, a float at MARK: the cabinet). R BLUE's far side, O GREEN's."""
import itertools, sys
K, FREE, TIC, HOLD = 1000, 6, 35, 16
P = dict(aW=60000, aF=122880, aG=184320, Wf=-96, Ff=-64, Fbrim=0, Gf=0, Gbrim=112, MARK=80)
for a in sys.argv[1:]:
    k, v = a.split("="); P[k] = float(v)
B = {"W": dict(area=P["aW"], floor=P["Wf"], brim=0), "F": dict(area=P["aF"], floor=P["Ff"], brim=P["Fbrim"]),
     "G": dict(area=P["aG"], floor=P["Gf"], brim=P["Gbrim"]), "R": dict(fixed=96), "O": dict(fixed=-32)}
SILL = {161: ("W", P["Wf"]), 162: ("W", P["Wf"]), 163: ("F", P["Ff"]), 164: ("G", P["Gf"])}
FAR = {"BLUE": ("R", 0), "GREEN": ("O", 0)}

def fixed(t): return "fixed" in B[t]

def q(w, a, sa, b, sb):
    sign = 1
    ha, hb = w[a] - sa, w[b] - sb
    if ha < hb: a, b, sa, sb, ha, hb, sign = b, a, sb, sa, hb, ha, -1
    if ha <= 0: return 0
    x = (K * FREE if hb <= 0 else K) * (ha - max(hb, 0))
    ia = 0 if fixed(a) else 1 / B[a]["area"]; ib = 0 if fixed(b) else 1 / B[b]["area"]
    if ia + ib > 0: x = min(x, (ha - hb) / (ia + ib))
    if not fixed(a): x = min(x, ha * B[a]["area"])
    return max(x, 0) * sign

def rest(levels, links, seconds=180):
    w = dict(levels); w["R"], w["O"] = 96, -32
    top, t_end, over = w["G"], 0, 0
    held = False
    for t in range(seconds * TIC):
        qs = [(a, b, q(w, a, sa, b, sb)) for a, sa, b, sb in links]
        moved = 0
        for a, b, x in qs:
            for u, d in ((a, -x), (b, x)):
                if not fixed(u):
                    n = min(max(w[u] + d / B[u]["area"], B[u]["floor"]), B[u]["brim"])
                    moved = max(moved, abs(n - w[u])); w[u] = n
        over = over + 1 if w["G"] >= P["Gf"] + P["MARK"] else 0
        held = held or over >= 2 * TIC
        if moved > 0.02: t_end = t
        elif t - t_end > 3 * TIC and not (0 < over < 2 * TIC): break
    return {k: float(round(w[k])) for k in "WFG"}, held, t_end / TIC

def links(out, cut, hung):
    l = []
    if out: l.append((FAR[out][0], FAR[out][1], *SILL[161]))
    if cut and hung: l.append((*SILL[cut], *SILL[hung]))
    return l

START = (None, None, None, P["Wf"], P["Fbrim"], P["Gf"], False, False)   # out161, cut, hung, W, F, G, key, cabinet
def moves(s):
    out, cut, hung, W, F, G, key, cab = s
    lv = dict(W=W, F=F, G=G)
    res = []
    for o in (None, "BLUE", "GREEN"):
        if o != out: res.append((f"161:{o}", (o, cut, hung)))
    if cut is None:
        for f in (162, 163, 164): res.append((f"cut {f}", (out, f, None)))
    else:
        for f in (162, 163, 164):
            if f != cut and f != hung: res.append((f"hang {f}", (out, cut, f)))
        if hung: res.append(("take", (out, cut, None)))
    for name, (o, c, h) in res:
        r, held, t = rest(lv, links(o, c, h))
        k2 = key or r["F"] < P["Ff"] + HOLD
        yield name, t, (o, c, h, r["W"], r["F"], r["G"], k2, cab or held)

seen, todo, edges = {START: None}, [START], {}
while todo:
    nxt = []
    for s in todo:
        for name, t, n in moves(s):
            edges.setdefault(s, []).append((name, t, n))
            if n not in seen: seen[n] = (s, name, t); nxt.append(n)
    todo = nxt
    if len(seen) > 2500: print("STOPPED at", len(seen), "states"); todo = []
def path(s):
    out = []
    while seen[s]: p, name, t = seen[s]; out.append(f"{name} ({t:.0f} s)"); s = p
    return list(reversed(out))
def can(goal):
    good = {s for s in seen if goal(s)}
    ch = True
    while ch:
        ch = False
        for s in seen:
            if s not in good and any(n in good for _, _, n in edges.get(s, [])): good.add(s); ch = True
    return good
print("parameters:", P)
print("states", len(seen), "longest wait", max(t for v in edges.values() for _, t, _ in v))
kk, cc = can(lambda s: s[6]), can(lambda s: s[7])
for cut in (None, 162, 163, 164):
    ss = [s for s in seen if s[1] == cut]
    print(f"cut {cut}: {len(ss)} states; key lost in {sum(s not in kk for s in ss)}; cabinet lost in {sum(s not in cc for s in ss)}")
for goal, name in ((lambda s: s[6], "key"), (lambda s: s[7], "cabinet"), (lambda s: s[6] and s[7], "both")):
    for cut in (162, 163, 164):
        best = [s for s in seen if goal(s) and s[1] == cut]
        if best:
            b = min(best, key=lambda s: len(path(s)))
            print(f"  {name}, cut {cut}: {len(path(b))} actions: " + ", ".join(path(b)))
        else: print(f"  {name}, cut {cut}: never")
# without BLUE, without GREEN
for drop in ("BLUE", "GREEN"):
    sub, td = {START}, [START]
    while td:
        s = td.pop()
        for name, t, n in edges.get(s, []):
            if name == f"161:{drop}" or n in sub: continue
            sub.add(n); td.append(n)
    print(f"without {drop}: key {'yes' if any(s[6] for s in sub) else 'no'}, cabinet {'yes' if any(s[7] for s in sub) else 'no'}")
print("G highest by cut:", {c: max(s[5] for s in seen if s[1] == c) for c in (162, 163, 164)})

# From every state seen, by a fixed recipe: the key (every cut), the cabinet (cut 162 or 164).
def do(s, acts):
    out, cut, hung, W, F, G, key, cab = s
    n = 0
    for a in acts:
        if a in ("BLUE", "GREEN"):
            if out == a: continue
            out = a
        else:
            if hung == a: continue
            hung = a
        r, held, t = rest(dict(W=W, F=F, G=G), links(out, cut, hung)); n += 1
        W, F, G = r["W"], r["F"], r["G"]
        key, cab = key or F < P["Ff"] + HOLD, cab or held
    return key, cab, n
KEY = {162: ["GREEN", 163], 163: ["GREEN", 162], 164: ["GREEN", 163, 162, 163, 162, 163, 162, 163]}
CAB = {162: ["BLUE", 164], 164: ["BLUE", 162]}
for cut in (162, 163, 164):
    ss = [s for s in seen if s[1] == cut]
    kbad = sum(not do(s, KEY[cut])[0] for s in ss)
    line = f"recipes from each of {len(ss)} states, cut {cut}: the key not got in {kbad}"
    if cut in CAB: line += f"; the cabinet not got in {sum(not do(s, CAB[cut])[1] for s in ss)}"
    print(line)
