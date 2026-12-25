"""MAP29's ammunition against its monsters, as MAP30's (count.py, route.py, bal.py, sim.py), in one file: python3 map29.py <what>
  <textmap> is TEXTMAP out of the package's maps/MAP29.wad (TM=<path>; `map29.py extract <ajar.pk3> <textmap>` writes it).
  table      each part of the way in its order: what lies there, what its dead leave, what it asks
  items      every pick-up: which visit passes it, seen before him, aside, or hidden
  monsters   every monster by its company, and how far his way comes to it
  sim        the way reckoned for a player of a given aim (1.25, 1.6)
  walk       the same, visit by visit (AIM=1.25, ASIDE=1, TURN=bank|market|street|never, SKILL=3, START=sh,bu)
  mend       two boxes of shells more by X2's way out; and the arch-vile's raised of run 2, their drops taken or left
  edge       the worst aim with which he is never short, by where the turn's company meets him; the same by skill
A shell is 70 of health, a bullet 10, a rocket 100 (budget.py). The geometry is count.py's, copied: that file is MAP30's."""
import re, sys, os, math, zipfile, struct
from collections import Counter, defaultdict

HP = {3004: 20, 9: 30, 3001: 60, 3002: 150, 58: 150, 65: 70, 69: 500, 3003: 1000, 66: 300, 3006: 100, 3005: 400, 67: 600, 64: 700}
NM = {3004: 'zombie', 9: 'sergeant', 3001: 'imp', 3002: 'demon', 58: 'spectre', 65: 'chaingunner', 69: 'hell knight', 3003: 'baron',
      66: 'revenant', 3005: 'cacodemon', 67: 'mancubus', 64: 'arch-vile'}
AM = {2001: ('sh', 8), 82: ('sh', 8), 2008: ('sh', 4), 2049: ('sh', 20), 2002: ('bu', 20), 2007: ('bu', 10), 2048: ('bu', 50),
      2003: ('ro', 2), 2010: ('ro', 1), 2046: ('ro', 5)}
IT = {2001: 'SHOTGUN+8', 82: 'SSG+8', 2002: 'CHAINGUN+20', 2003: 'LAUNCHER+2', 2008: 'shells 4', 2049: 'shells 20', 2007: 'clip 10',
      2048: 'bullets 50', 2010: 'rocket', 2046: 'rockets 5', 8: 'BACKPACK', 2023: 'BERSERK', 2011: 'stimpack', 2012: 'medikit',
      2018: 'green armour', 2019: 'blue armour', 2013: 'soulsphere', 83: 'megasphere'}
DR = {3004: ('bu', 5), 9: ('sh', 4), 65: ('bu', 10)}
D = dict(sh=70, bu=10, ro=100)

# --- the map -------------------------------------------------------------------------------------------------------
def extract(pk3, out):
    d = zipfile.ZipFile(pk3).read('maps/MAP29.wad'); n, o = struct.unpack('<ii', d[4:12])
    for i in range(n):
        p, s, nm = struct.unpack('<ii8s', d[o + 16 * i:o + 16 * i + 16])
        if nm.rstrip(b'\0') == b'TEXTMAP': open(out, 'wb').write(d[p:p + s])
def props(b):
    d = {}
    for p in b.split(';'):
        if '=' in p:
            k, v = p.split('=', 1); v = v.strip()
            d[k.strip()] = v[1:-1] if v[:1] == '"' else True if v == 'true' else False if v == 'false' else float(v) if '.' in v else int(v)
    return d
V = []; L = []; SD = []; SE = []; TH = []; LN = []; GRID = defaultdict(list); G = 256; F = []; C = []
def load(path):
    for m in re.finditer(r'(vertex|linedef|sidedef|sector|thing)\s*\{([^}]*)\}', open(path).read()):
        {'vertex': V, 'linedef': L, 'sidedef': SD, 'sector': SE, 'thing': TH}[m[1]].append(props(m[2]))
    F.extend(s.get('heightfloor', 0) for s in SE); C.extend(s.get('heightceiling', 0) for s in SE)
    sec = lambda l, k: SD[l[k]]['sector'] if l.get(k, -1) >= 0 else -1
    for i, l in enumerate(L):
        a, b = V[l['v1']], V[l['v2']]; f, k = sec(l, 'sidefront'), sec(l, 'sideback')
        one = not l.get('twosided') or k < 0 or bool(l.get('blocksight'))
        lo, hi = (max(F[f], F[k]), min(C[f], C[k])) if k >= 0 else (0, 0)
        LN.append((a['x'], a['y'], b['x'], b['y'], f, k, one, lo, hi))
        for gx in range(int(min(a['x'], b['x']) // G), int(max(a['x'], b['x']) // G) + 1):
            for gy in range(int(min(a['y'], b['y']) // G), int(max(a['y'], b['y']) // G) + 1): GRID[gx, gy].append(i)
def cross(p, q):
    dx, dy = q[0] - p[0], q[1] - p[1]; out = []; seen = set()
    for gx in range(int(min(p[0], q[0]) // G), int(max(p[0], q[0]) // G) + 1):
        for gy in range(int(min(p[1], q[1]) // G), int(max(p[1], q[1]) // G) + 1):
            for i in GRID.get((gx, gy), ()):
                if i in seen: continue
                seen.add(i); l = LN[i]; ex, ey = l[2] - l[0], l[3] - l[1]; den = dx * ey - dy * ex
                if not den: continue
                wx, wy = l[0] - p[0], l[1] - p[1]; s = (wx * ey - wy * ex) / den
                if s <= 1e-6 or s >= 1 - 1e-6: continue
                u = (wx * dy - wy * dx) / den
                if 0 <= u <= 1: out.append((s, l))
    return out
def sect(p):
    q = (p[0] + 0.013, p[1] + 0.017); c = cross(q, (q[0] + 1500, q[1] + 0.011))
    if not c: return -1
    s, l = min(c, key=lambda t: t[0]); return l[5] if l[3] > l[1] else l[4]
def sees(p, zp, q, zq):
    for s, l in cross(p, q):
        z = zp + (zq - zp) * s
        if l[6] or not l[7] < z < l[8]: return False
    return True

# --- his way: map29test.zs MODE 6 (Night, Play6, HomeFromTheBackRoom), its own points, cut into visits in their order -----
M = lambda *p: list(p)
S = lambda *p: [(x + 2496, y - 2880) for x, y in p]          # the safe deposit's coordinates
B = lambda *p: [(x + 1536, y - 2816) for x, y in p]          # the back rooms' (X2, X3 where they really stand)
SHOP = M((2372, -120), (2372, -250), (2300, -400), (2200, -600), (2040, -624), (1760, -544), (1580, -544), (1150, -576), (1000, -576), (1040, -1000))
PAL = M((2224, -3344), (2100, -3344), (1990, -3344), (1920, -3344), (1860, -3200), (1730, -3184), (1610, -3184), (1610, -3450), (1600, -3540), (1584, -3640), (1584, -3760))
LOB = S((700, 320), (860, 320), (992, 100), (992, 464), (1140, 464), (1148, 300), (1148, 40))
STAFF = M((3648, -2930), (3648, -3184), (3300, -3184), (3262, -3184))
MKT = M((3100, -3184), (3160, -3200), (3160, -3424))
DOWN = S((720, 60), (720, -64), (940, -64), (992, -64), (992, 100), (992, 464), (1140, 464))
VISITS = [
    # the night: nobody, but he picks up what he passes while he can hold more
    ('night', 'the dock and the shop', SHOP + SHOP[:-1][::-1][:7]),
    ('night', 'the yard and the roofs', M((2200, -620), (2200, -1232), (2380, -1232), (2900, -1232), (3456, -1300), (3456, -1408), (2848, -1408), (2848, -1540), (3064, -1700), (3064, -1940))),
    ('night', "the bank's hall", S((384, 720), (384, 560), (100, 320), (700, 320))),
    ('night', "the bank's lobby", LOB),
    ('night', 'the market', STAFF + MKT),
    ('night', 'X3 and the street', B((2816, -1616), (2700, -1616), (2560, -1616)) + M((2380, -1616), (2224, -1700), (2224, -3300))),
    ('night', 'the Palace', PAL),
    ('night', 'the street and the dock again', PAL[::-1] + M((2224, -700)) + SHOP[2:] + SHOP[:-1][::-1][:6] + M((2200, -620), (2224, -3300))),
    ('night', "the bank's hall", S((16, 320), (700, 320))),
    ('night', "the bank's lobby", LOB),
    ('night', 'X2', B((2816, -1500), (2816, -1100), (2816, -960), (2560, -880), (2700, -976), (2460, -976))),
    ('night', "the street at X2's way out", M((2380, -976), (2224, -1050), (2224, -3300))),
    # the day
    ('day', 'the market', M((2300, -3344), (2300, -3296), (2500, -3296), (3100, -3296), (3160, -3200), (3160, -3424))),
    ('day', 'X3 and X2', B((2816, -1616), (2816, -1500), (2816, -1100), (2816, -960), (2560, -880))),
    ('day', 'the Palace', M((1216, -3553), (1300, -3344), (1610, -3344), (1610, -3450), (1600, -3540), (1584, -3640), (1584, -3760))),
    ('day', "the bank, before VIOLET", S((16, 320), (720, 60)) + DOWN + S((1200, 320), (1480, 320), (1568, 320))),
    ('day', "the bank's vault and lobby, VIOLET", S((1568, 320), (1200, 320), (1140, 464), (992, 464), (992, 100), (992, -64))),
    ('day', "the bank's hall, VIOLET", S((992, -64), (940, -64), (720, -64), (720, 60), (16, 320))),
    ('day', 'the Palace again and X2', M((1744, -3808), (1584, -3760), (1584, -3640), (1600, -3540), (1610, -3344), (1300, -3344), (1216, -3553))
     + B((2560, -880), (2700, -976), (2460, -976))),
    ('day', 'the street before the gate', M((2380, -976), (2224, -850), (2224, -300), (2288, -60), (2288, 40))),
    ('day', 'the square', M((2288, 110), (2218, 200), (2218, 480), (2240, 600))),
]
PTS = []
def route():
    for k, (w, n, ps) in enumerate(VISITS):
        g = 0
        for p, q in zip(ps, ps[1:]):
            d = math.dist(p, q)
            if p[0] < 4500 and (q[0] > 3900 and q[1] < -3600) != (p[0] > 3900 and p[1] < -3600): continue      # through a door, into the back rooms or out
            if d: g = math.atan2(q[1] - p[1], q[0] - p[0])
            for i in range(max(1, int(d // 32))):
                t = i / max(1, int(d // 32)); PTS.append((k, (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t), g))
        PTS.append((k, ps[-1], g))
    PTS[:] = [(k, p, g, F[sect(p)]) for k, p, g in PTS]
def look(x, y, zq, reach=1024):
    """per visit: [seen before him (within 45 degrees), seen at all, the least distance at which it is seen, when]"""
    r = {}
    for i, (k, p, g, f) in enumerate(PTS):
        d = math.dist(p, (x, y))
        if d > reach or not sees(p, f + 41, (x, y), zq): continue
        a = abs((math.atan2(y - p[1], x - p[0]) - g + math.pi) % (2 * math.pi) - math.pi) if d > 1 else 0
        e = r.setdefault(k, [False, True, 1e9, i])
        e[0] = e[0] or a < math.radians(45)
        if d < e[2]: e[2] = d; e[3] = i
    return r

# --- the monsters: all of them ambushers (20030: cause, kind, seconds after, near, place) ------------------------------
def company(th):
    c, p = th['arg0'], th.get('arg4', 0)
    x, y = th['x'], th['y']
    if c == 15:
        return 'VIOLET, the hall' if x - 2496 <= 768 else 'VIOLET, the lobby and the well'
    if p: return {1: 'the audience', 2: 'the market', 3: 'the lane', 4: 'the viaduct', 5: 'the market', 6: 'the street home', 7: 'the street home', 8: 'the square'}[p]
    return 'the turn' if y > 5000 else 'the roofs and the yard'
OFF = ('the lane', 'the viaduct', 'the roofs and the yard')
FIGHT = {'the market': ('day', 'the market'), 'the audience': ('day', 'the Palace'), 'VIOLET, the lobby and the well': ('day', "the bank's vault and lobby, VIOLET"),
         'VIOLET, the hall': ('day', "the bank's hall, VIOLET"), 'the street home': ('day', 'the street before the gate'), 'the square': ('day', 'the square')}
# the turn's company comes after him by the doors he went through: the fought runs met it in the bank's hall before VIOLET (he had left the
# market in seconds); one who stands and fights in the market has its first there about 52 s after the turn (PLAN.md, "Stage 3 as built")
TURN_AT = {'market': ('day', 'the market'), 'bank': ('day', "the bank, before VIOLET"), 'street': ('day', 'the street before the gate')}
def monsters(sk):
    c = defaultdict(list)
    for th in TH:
        if th['type'] == 20030 and th.get('skill%d' % sk): c[company(th)].append(th['arg1'])
    return c
SECRET = {'call office': (2436, -1088, 2604, -672), 'light well': (3400, -1620, 3570, -1470)}
ASIDE_FOR = 320      # he steps this far off his line for what he sees (the hall is 640 wide; the dock from the street is 320 and more off)
def things():
    """(kind, x, y, class, {visit in which he takes it: when}, look) of every pick-up of play: `way` seen before him within 1024 or passed within 200 of it in sight,
    `aside` seen only by turning his head, `hid` else, `secret` in one of the two secrets that hold ammunition"""
    out = []
    for th in TH:
        if th['type'] not in IT or th['y'] > 5000: continue
        x, y = th['x'], th['y']; r = look(x, y, F[sect((x, y))] + 8)
        way = {k: e[3] for k, e in r.items() if e[0] or e[2] <= 200}
        near = {k: e[3] for k, e in r.items() if k in way and e[2] <= ASIDE_FOR} or way
        sc = [n for n, (a, b, c, d) in SECRET.items() if a <= x <= c and b <= y <= d]
        out.append((th['type'], x, y, 'secret' if sc else 'way' if way else 'aside' if r else 'hid', near or {k: e[3] for k, e in r.items()}, r))
    return out

# --- the way reckoned: item by item, since he passes most of them twice, at night with nobody to fire at -------------------
def sim(sk=3, aim=1.25, aside=False, turn='bank', start=(0, 50), extra=(), less=None, secrets=False, chat=False, factor=1, night=True, drops=True, cap=(50, 200, 50)):
    """he goes the way in order; in each visit he takes what he passes and can hold any of (a box taken with room for 2 is gone, as Doom's
    is), half of it before the fight and the rest with what the dead drop after half of it, as sim.py; he pays `aim` of damage for a point
    of health, shells first, then bullets. `extra`: (visit's index, kind, number) laid there. Short: the health left unpaid."""
    comp = monsters(sk); less = less or {}
    comp = {k: list(v) for k, v in comp.items()}
    for k, ts in less.items():
        for t in ts: comp[k].remove(t)
    items = [(ty, way) for ty, x, y, cl, way, r in ITEMS if ty in AM and (cl == 'way' or (aside and cl in ('aside', 'hid') and way) or (secrets and cl == 'secret'))]
    if secrets: items = [(ty, way or {0: 0}) for ty, way in items]
    items += [(ty, {k: -1}) for k, ty in extra]
    left = list(range(len(items))); have = dict(sh=start[0], bu=start[1], ro=0); caps = dict(sh=cap[0], bu=cap[1], ro=cap[2]); rl = False
    out = []; short = 0; got = Counter(); waste = Counter()
    for k, (w, n, ps) in enumerate(VISITS):
        if w == 'night' and not night: continue
        ms = [t for c, v in FIGHT.items() if v == (w, n) for t in comp.get(c, ())]
        if turn in TURN_AT and TURN_AT[turn] == (w, n): ms += comp['the turn']
        here = sorted((i for i in left if k in items[i][1]), key=lambda i: items[i][1][k])
        hp = sum(HP[t] for t in ms); need = hp * aim; came = dict(have); dr = Counter(); g = Counter(); heavy = sum(HP[t] for t in ms if HP[t] >= 300) * aim
        if drops:
            for t in ms:
                if t in DR: dr[DR[t][0]] += DR[t][1]
        for part in (0, 1):
            for i in (here[:(len(here) + 1) // 2] if part == 0 else list(here)):
                ty = items[i][0]; kd, q = AM[ty]; q = int(q * factor)
                if ty == 2003: rl = True
                if have[kd] >= caps[kd]: continue
                u = min(q, caps[kd] - have[kd]); have[kd] += u; g[kd] += u; waste[kd] += q - u; left.remove(i); here.remove(i)
            if part:
                for kd, q in dr.items():
                    u = min(int(q * factor), caps[kd] - have[kd]); have[kd] += u; g[kd] += u; waste[kd] += int(q * factor) - u
            if need > 0 and rl:
                u = min(have['ro'], int(min(need, heavy) / 100)); have['ro'] -= u; need -= 100 * u; heavy -= 100 * u
            for kd in ('sh', 'bu'):
                u = min(have[kd], int(need / D[kd] + .99)) if need > 0 else 0; have[kd] -= u; need -= u * D[kd]
        # what still lies there he takes as he goes on, while he can hold more
        for i in list(here):
            kd, q = AM[items[i][0]]; q = int(q * factor)
            if have[kd] < caps[kd]:
                u = min(q, caps[kd] - have[kd]); have[kd] += u; g[kd] += u; waste[kd] += q - u; left.remove(i)
        s = max(0, need); short += s; got += g
        out.append((w, n, came, hp, len(ms), g, dict(have), s))
    lie = Counter()
    for i in left: lie[AM[items[i][0]][0]] += AM[items[i][0]][1]
    if chat:
        for w, n, c, hp, nm, g, h, s in out:
            print(f"  {w:5} {n:36} in {c['sh']:2}/{c['bu']:3}/{c['ro']} got {g['sh']:3}/{g['bu']:3}  asks {nm:2}: {hp:5} = {hp / 70:4.0f} sh  out {h['sh']:2}/{h['bu']:3}/{h['ro']}  short {s / 70:.0f}")
        print('  got', dict(got), 'spilt over the cap', dict(waste), 'left lying', dict(lie), 'short in all', round(short / 70), 'sh')
    return short / 70, [(n, round(s / 70)) for w, n, c, hp, nm, g, h, s in out if s > 0], have, lie

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'table'
    if what == 'extract': extract(sys.argv[2], sys.argv[3]); sys.exit()
    load(os.environ.get('TM', 'textmap')); route(); ITEMS = things()
    SK = int(os.environ.get('SKILL', 3)); AIM = float(os.environ.get('AIM', 1.25)); ST = tuple(map(int, os.environ.get('START', '0,50').split(',')))
    if what == 'table':
        PLACE = [('the dock (night)', lambda x, y: x < 2000 and y > -800), ("the roofs, by the lantern (night)", lambda x, y: y > -1744 and y < -1700 and x > 3000),
                 ("X2", lambda x, y: x > 4100 and y < -3600), ("the bank's hall", lambda x, y: 2496 <= x <= 3264 and -2880 <= y <= -2240),
                 ("the bank's lobby", lambda x, y: 3264 < x <= 3792 and y > -2900 and y < -2200), ("the bank's vault", lambda x, y: 3792 < x < 4130 and -2720 <= y <= -2400),
                 ("the street at X2's way out", lambda x, y: 2300 < x < 2400 and -1100 < y < -880), ('the call office (secret)', lambda x, y: 2436 < x < 2604 and -1088 < y < -672),
                 ('the light well (secret)', lambda x, y: 3400 < x < 3570 and -1620 < y < -1470)]
        n = 0
        for nm, f in PLACE:
            g = Counter()
            for ty, x, y, cl, w, r in ITEMS:
                if ty in AM and f(x, y): g[AM[ty][0]] += AM[ty][1]; n += 1
            print(f"{nm:36} {g['sh']:3} shells {g['bu']:3} bullets {g['ro']:2} rockets = {sum(D[k] * v for k, v in g.items() if k != 'ro') / 70:3.0f} sh")
        assert n == sum(ty in AM for ty, *_ in ITEMS), 'a pick-up in no place'
        ask = give = 0
        for k, v in monsters(SK).items():
            dr = Counter()
            for t in v:
                if t in DR: dr[DR[t][0]] += DR[t][1]
            if k not in OFF: ask += sum(HP[t] for t in v); give += sum(D[a] * b for a, b in dr.items())
            print(f"{k:36} asks {len(v):2}: {sum(HP[t] for t in v):5} = {sum(HP[t] for t in v) / 70:3.0f} sh; its dead leave {dr['sh']}/{dr['bu']}{'   (a choice)' if k in OFF else ''}")
        lie = {c: sum(D[AM[ty][0]] * AM[ty][1] for ty, x, y, cl, w, r in ITEMS if ty in AM and AM[ty][0] != 'ro' and cl == c) for c in ('way', 'aside', 'hid', 'secret')}
        print('on the way asked', ask, 'lying', lie, 'the dead', give, 'his start 500:', f"x{(lie['way'] + give + 500) / ask:.2f}")
    if what == 'edge':
        for turn in ('never', 'bank', 'market', 'street'):
            r = []
            for sec in (False, True):
                a = 1.0
                while sim(SK, a, False, turn, ST, secrets=sec)[0] < 1: a += .01
                r.append(f"{a - .01:.2f} (then {sim(SK, a, False, turn, ST, secrets=sec)[1]})")
            print(f'{turn:7} never short up to {r[0]}; with the two secrets {r[1]}')
        for sk, fac in ((1, 1.5), (2, 1.25), (3, 1), (4, 1)):
            print('skill', sk, [(a, t, round(sim(sk, a, False, t, ST, factor=fac)[0])) for a in (1.25, 1.6) for t in ('bank', 'market', 'street')])
    if what == 'mend':
        ks = [i for i, v in enumerate(VISITS) if v[:2] == FIGHT['the street home']][0]; base = monsters
        def show(n, **k): print(n, [(a, t, round(sim(SK, a, False, t, ST, **k)[0])) for a in (1.25, 1.6) for t in ('bank', 'market', 'street')])
        show('two boxes of shells more', extra=((ks, 2049), (ks, 2049)))
        for n, more in (('raised, their drops taken', [3001] * 4 + [9] * 16 + [3004] * 8 + [67] * 2), ('raised, their drops left', [69] * 4 + [58])):
            def monsters(sk):
                c = base(sk); c['VIOLET, the hall'] += more; return c
            show(n)
        monsters = base
    if what == 'items':
        for ty, x, y, cl, way, r in sorted(ITEMS, key=lambda t: (t[3], t[0])):
            print(f"{cl:6} {IT[ty]:12} ({x:.0f}, {y:.0f})", '; '.join(f"{VISITS[k][0]} {VISITS[k][1]} {e[2]:.0f}{' before him' if e[0] else ''}" for k, e in r.items()))
    if what == 'monsters':
        for sk in (1, 2, 3, 4):
            c = monsters(sk); print(sk, sum(map(len, c.values())), {k: (len(v), sum(HP[t] for t in v)) for k, v in c.items()})
        for k, v in monsters(SK).items(): print(f"{k:32} {len(v):3} {sum(HP[t] for t in v):5} = {sum(HP[t] for t in v) / 70:4.0f} sh", dict(Counter(NM[t] for t in v)), '(a choice)' if k in OFF else '')
        for th in TH:
            if th['type'] == 20030 and th.get('skill%d' % SK) and company(th) in OFF:
                r = look(th['x'], th['y'], F[sect((th['x'], th['y']))] + 40)
                print(company(th), NM[th['arg1']], (round(th['x']), round(th['y'])), 'near', th.get('arg3', 0), {VISITS[k][1]: round(e[2]) for k, e in r.items() if VISITS[k][0] == 'day'})
    if what == 'walk':
        sim(SK, AIM, bool(int(os.environ.get('ASIDE', 0))), os.environ.get('TURN', 'bank'), ST, secrets=bool(int(os.environ.get('SECRETS', 0))), chat=True)
    if what == 'sim':
        for aim in (1.0, 1.25, 1.6, 2.0):
            for turn in ('never', 'bank', 'market', 'street'):
                print(aim, f'{turn:7}', ' || '.join(f"{nm}: {s[0]:.0f} {s[1]} ends {s[2]['sh']}/{s[2]['bu']}" for nm, s in
                      (('way', sim(SK, aim, False, turn, ST)), ('aside', sim(SK, aim, True, turn, ST)), ('secrets', sim(SK, aim, True, turn, ST, secrets=True)))))
