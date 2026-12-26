"""MAP27's ammunition against its monsters, as MAP30's and MAP29's: python3 map27.py <what>. The geometry, the kinds and the reckoning's
numbers are map29.py's, imported. MAP27 is in the classic package only.
  extract <ajar-classic.pk3> <textmap>   TEXTMAP out of the package's maps/MAP27.wad; the rest reads it from TM=<path>
  route      his way, part by part, its length
  items      every pick-up: on his way (and in which parts), or off it: which stop of STOPS, The Chasm's floor ('pit'), the store
  monsters   every company, by the part of the way that first has it in sight within 1024; then with whoever only hears him
  stops      what each place off the way gives and asks
  table      each part of the way in its order: what lies there, its health, what its monsters ask, what their dead leave
  walk       the way reckoned part by part (AIM=1.25, SKILL=3, START=sh,bu,ro,ce, ROOMS=0|1|2, HEAR=0|1, TOUR=0|1: the first hall gone round)
  sim        short by, at the aims 1, 1.25, 1.6, 2, on the ways of going it; who hears him; the skills
  start      what he must bring for never being short, on the way alone
  mend       the options (1b lay in the map from 2026-12-25 to 12-26); at SKILL=4 (Night shift) what its own boxes would do on top of 1b
A shell is 70 of health, a bullet 10, a rocket 100, a cell 22 (budget.py)."""
import sys, os, math, heapq, zipfile, struct
from collections import Counter, defaultdict
import map29 as g
from map29 import sees, sect, F, C, L, LN, SE, TH, cross

SHIFT = 5120                                  # AFTER is MAP10 + (SHIFT, 0), the eve + (2 SHIFT, 0) (map_vacant.py)
HP = dict(g.HP); HP.update({68: 500, 71: 400, 16: 4000, 7: 3000})
NM = dict(g.NM); NM.update({3006: 'lost soul', 68: 'arachnotron', 71: 'pain elemental', 16: 'cyberdemon', 7: 'mastermind'})
AM = dict(g.AM); AM.update({2047: ('ce', 20), 17: ('ce', 100), 2004: ('ce', 40), 2006: ('ce', 40)})
IT = dict(g.IT); IT.update({2047: 'cells 20', 17: 'cells 100', 2004: 'PLASMA+40', 2006: 'BFG+40', 2005: 'CHAINSAW', 2022: 'invulnerability',
                            2024: 'invisibility', 2045: 'light', 5: 'blue card', 6: 'yellow card'})
D = dict(sh=70, bu=10, ro=100, ce=22)

def extract(pk3, out):
    d = zipfile.ZipFile(pk3).read('maps/MAP27.wad'); n, o = struct.unpack('<ii', d[4:12])
    for i in range(n):
        p, s, nm = struct.unpack('<ii8s', d[o + 16 * i:o + 16 * i + 16])
        if nm.rstrip(b'\0') == b'TEXTMAP': open(out, 'wb').write(d[p:p + s])

# --- his way: map27test.zs MODE 1 / 56 (TheWay), its own points; between them, where the script puts him down, the shortest way on foot
def P(s, t, k=False):
    """a path of map27test.zs, 'x,y;x,y', in the map's coordinates (t 1 AFTER, 2 the eve; k: The Chasm's numbers)"""
    return [(float(a) + t * SHIFT + (2048 if k else 0), float(b) + (4992 if k else 0)) for a, b in (q.split(',') for q in s.split(';'))]
LEDGE = '-1170,-772;-1476,-772;-1476,-516;-2936,-516;-2936,-136;-3232,-136;-3232,448;-3150,448;-2944,448'
BACK = '-3150,448;-3232,448;-3232,-136;-2936,-136;-2936,-516;-1476,-516;-1476,-772;-1170,-772;-1110,-772'
G2C = lambda n: '-860,%d;-860,-768;-1000,-768;-1110,-772' % (-960 - 128 * (n - 8))
C2G = lambda n: '-1000,-768;-860,-768;-860,%d' % (-960 - 128 * (n - 8))
WING_IN = '-40,-1120;300,-1160;500,-1170;650,-1300;650,-1600;672,-1840'            # door 166 to the frame S
WING_OUT = ';'.join(reversed(WING_IN.split(';')))
XAB = '-1300,-1120;-1420,-1000;-1450,-864;-1560,-864;-1568,-864;-1568,-1190;-1660,-1190;-1690,-1000;-1632,-800;-1632,-776'
NR = '-1632,-700;-1632,-648;-2096,-648;-2096,-500'
TEN = '-1328,1960'; FIRE = '-160,-1120'; D1 = '544,1376'; D3 = '-1190,-1120'; ROWF = '1900,0'
# (part, hour: 1 AFTER, 2 the eve; 0 before / 1 after Doom is out; legs: a path, or two points to go between on foot ('~'))
WAY = [
    ("AFTER, Doom's part, the start", 1, 0, [('320,-1168;200,-1120;-40,-1120', 0)]),
    ('AFTER, the still house', 1, 0, [('-160,-1120~' + TEN, 0)]),
    ('the eve, to the fire door', 2, 0, [(TEN + '~' + FIRE, 0)]),
    ("the eve, Doom's part (the six)", 2, 0, [(FIRE + ';' + WING_IN, 0)]),
    ('the eve, the gatehouse and the ledges, out', 2, 0, [(G2C(8) + ';' + LEDGE, 1)]),
    ('the eve, the ledges, back', 2, 0, [(BACK + ';' + C2G(8), 1)]),
    ('the eve, to doorway 1', 2, 0, [(WING_OUT, 0), (FIRE + '~' + D1, 0)]),
    ('the eve, the south-east hall (the leaf\'s four)', 2, 1, [('600,-290;850,-290;' + ROWF, 0)]),
    ('the eve, the ledges again, out and back', 2, 1, [(G2C(10) + ';' + LEDGE, 1), (BACK + ';' + C2G(8), 1)]),
    ('the eve, out by the burst door (the knight)', 2, 1, [(WING_OUT, 0), (FIRE + '~' + D1, 0)]),
    ('the eve, XA, XB, the night room and back', 2, 1, [(XAB + ';' + NR, 0)]),
    ('the eve, to doorway 3 and the ten-year door', 2, 1, [(D1 + '~' + D3, 0), (D3 + '~' + TEN, 0)]),
    ('AFTER, from the ten-year door to the round hall', 1, 1, [(TEN + '~-608,-96', 0)]),
    ('AFTER, the octagon', 1, 1, [('-608,-96~' + FIRE, 0)]),
    ("AFTER, Doom's part, to S", 1, 1, [(FIRE + ';' + WING_IN, 0)]),
    ('AFTER, the gatehouse', 1, 1, [(G2C(8), 1)]),
    ('AFTER, the south-east hall (the blue card)', 1, 1, [(ROWF + '~1376,600', 0), ('1376,600;1376,496;1376,464;1376,420;1440,420;1440,352', 0), ('1376,496~' + ROWF, 0)]),
    ("AFTER, out by Doom's part to doorway 1", 1, 1, [(WING_OUT, 0), (FIRE + '~' + D1, 0)]),
    ('AFTER, XA and XB', 1, 1, [(XAB, 0)]),
    ('AFTER, the night room', 1, 1, [(NR + ';-2096,-488;-1980,-488', 0)]),
]
def blocked(p, q, rise=24):
    """may he not step from p to q? A wall, a step up of more than 24, a gap lower than he is (a shut door opens: id's doors on his way
    he opens by USE)"""
    for s, l in cross(p, q):
        i = (l[2] - l[0]) * (p[1] - l[1]) - (l[3] - l[1]) * (p[0] - l[0]); a, b = (l[4], l[5]) if i < 0 else (l[5], l[4])
        if l[6] or l[5] < 0 or {a, b} & HINGED: return True
        if F[b] - F[a] > rise: return True
        if min(C[a], C[b]) - max(F[a], F[b]) < 56 and not (DOORS & {a, b}): return True
    return False
DOORS = set(); HINGED = set(); WALLS = defaultdict(list)
def prepare():
    HINGED.update(sect((x + t * SHIFT, y)) for t in (1, 2) for x, y in ((544, 1448), (-1256, -1120)))      # doorways 1 and 3: what hangs there leads elsewhere
    DOORS.update(i for i in range(len(SE)) if C[i] <= F[i] and i not in HINGED)
    for i, l in enumerate(LN):
        lo = min(C[l[4]], C[l[5]]) - max(F[l[4]], F[l[5]]) if l[5] >= 0 else 0
        if l[6] or L[i].get('blocking') or (lo < 56 and not ({l[4], l[5]} & DOORS)):
            for gx in range(int(min(l[0], l[2]) // 64) - 1, int(max(l[0], l[2]) // 64) + 2):
                for gy in range(int(min(l[1], l[3]) // 64) - 1, int(max(l[1], l[3]) // 64) + 2): WALLS[gx, gy].append(l)
def tight(p, r=18):
    for l in WALLS.get((int(p[0] // 64), int(p[1] // 64)), ()):
        dx, dy = l[2] - l[0], l[3] - l[1]; k = max(0, min(1, ((p[0] - l[0]) * dx + (p[1] - l[1]) * dy) / (dx * dx + dy * dy)))
        if math.hypot(l[0] + k * dx - p[0], l[1] + k * dy - p[1]) < r: return True
    return False
GR = 32
def walk(p, q=None, far=1e9, back=False):
    """the shortest way on foot from p to q on a grid of 32; without q: {grid point: distance} of all he can reach within `far`"""
    key = lambda v: (round(v[0] / GR), round(v[1] / GR)); a = key(p); z = key(q) if q else None
    dist = {a: 0.0}; came = {}; heap = [(0.0, a)]; done = set(); ok = {}
    while heap:
        d, u = heapq.heappop(heap)
        if u in done: continue
        done.add(u)
        if u == z: break
        if d > far: break
        x, y = u[0] * GR, u[1] * GR
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                v = (u[0] + i, u[1] + j)
                if v == u or v in done: continue
                w = (v[0] * GR + .4, v[1] * GR + .3)
                if v not in ok: ok[v] = v == z or not tight(w)
                if not ok[v]: continue
                n = d + GR * math.hypot(i, j)
                if n >= dist.get(v, 1e9): continue
                h = (x + .4, y + .3)
                if blocked(w, h) if back else blocked(h, w): continue
                dist[v] = n; came[v] = u; heapq.heappush(heap, (n, v))
    if not q: return dist
    if z not in done: raise SystemExit(f'no way on foot {p} {q}')
    r = [z]
    while r[-1] != a: r.append(came[r[-1]])
    return [p] + [(x * GR + .4, y * GR + .3) for x, y in r[::-1][1:-1]] + [q]
PTS = []        # (part, point, heading, floor)
def route():
    for k, (n, t, out, legs) in enumerate(WAY):
        for s, chasm in legs:
            if '~' in s:
                p, q = (P(a, t)[0] for a in s.split('~')); ps = walk(p, q)
            else: ps = P(s, t, chasm)
            h = 0
            for p, q in zip(ps, ps[1:]):
                d = math.dist(p, q)
                if d: h = math.atan2(q[1] - p[1], q[0] - p[0])
                for i in range(max(1, int(d // 32))): u = i / max(1, int(d // 32)); v = (p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u); PTS.append((k, v, h, F[sect(v)]))
            PTS.append((k, ps[-1], h, F[sect(ps[-1])]))
hour = lambda x, y: 1 if x < 1.5 * SHIFT else 2
OPENS = defaultdict(set)      # part: the shut sectors he opens in it: walked through (USE), or by a line he walks over
def opens():
    tag = defaultdict(list)
    for i, s in enumerate(SE):
        if s.get('id'): tag[s['id']].append(i)
    for (k, p, *_), (j, q, *_) in zip(PTS, PTS[1:]):
        if j != k or math.dist(p, q) > 100: continue
        for s, l in cross(p, q):
            OPENS[k] |= {l[4], l[5]} & DOORS
            o = L[LN.index(l)]
            if o.get('special') in (11, 12) and o.get('playercross'): OPENS[k] |= set(tag[o['arg0']]) & DOORS
def sees_(p, zp, q, zq, op):
    for s, l in cross(p, q):
        z = zp + (zq - zp) * s; hi = l[8]
        if {l[4], l[5]} & op: hi = max(C[l[4]], C[l[5]])
        if l[6] or not l[7] < z < hi: return False
    return True
def there(k, x, y):
    """is what stands at (x, y) there in part k of the way? The house AFTER outside Doom's part is still, and empty, until Doom is out"""
    n, t, out, _ = WAY[k]
    return hour(x, y) == t and (out or t == 2 or SE[sect((x, y))].get('user_doom27') == 1 or y > 2600)
def look(x, y, zq, reach=1024):
    r = {}; ks = [k for k in range(len(WAY)) if there(k, x, y)]
    for i, (k, p, h, f) in enumerate(PTS):
        d = math.dist(p, (x, y))
        if d > reach or k not in ks or not sees_(p, f + 41, (x, y), zq, OPENS[k]): continue
        a = abs((math.atan2(y - p[1], x - p[0]) - h + math.pi) % (2 * math.pi) - math.pi) if d > 1 else 0
        e = r.setdefault(k, [False, True, 1e9, i]); e[0] = e[0] or a < math.radians(45)
        if d < e[2]: e[2] = d; e[3] = i
    return r
def hears(k):
    """the sectors a shot fired on part k of the way is heard in: Doom's own flood, through everything open, over one sound-blocking line and not two"""
    st = {}; todo = [(sect(p), 0) for j, p, *_ in PTS if j == k]
    adj = ADJ
    while todo:
        s, b = todo.pop()
        if s < 0 or st.get(s, 9) <= b: continue
        st[s] = b
        for t, sb in adj[s]:
            if min(C[s], C[t]) <= max(F[s], F[t]) and not ({s, t} & OPENS[k]): continue
            if b + sb < 2: todo.append((t, b + sb))
    return st
ADJ = defaultdict(set)
def adjacent():
    for i, l in enumerate(LN):
        if l[5] >= 0: b = 1 if L[i].get('blocksound') else 0; ADJ[l[4]].add((l[5], b)); ADJ[l[5]].add((l[4], b))
# --- who meets him where, and what lies where --------------------------------------------------------------------------
KNIGHT, LEAF4 = 9, 7          # the parts where the break's own come at him: the knight at the burst door, the leaf's four in the hall
def companies(hear=False, cyber=False):
    """{part: [kinds]}: each monster where it is first in sight within 1024. Doom's part (its hall is one room, and the first shot wakes it; the
    fought runs met all of it in the first seconds) at the start. hear: and whoever only hears him (awake, and no shut door between)"""
    c = defaultdict(list); left = []; eve = 0
    ks = {k: hears(k) for k in range(len(WAY)) if WAY[k][2] or not k} if hear else {}
    for th in TH:
        if th['type'] not in HP or not th.get('skill%d' % SK) or not th.get('single', True): continue
        x, y = th['x'], th['y']; s = sect((x, y)); ty = th['type']
        if hour(x, y) not in (1, 2): continue
        if hour(x, y) == 1 and y > 2600: continue            # (The Chasm's AFTER: below)
        r = [k for k in LOOK[id(th)] if not (hour(x, y) == 1 and k == 0)]
        if ty == 16:
            if cyber: c[18].append(ty)
        elif hour(x, y) == 1 and SE[s].get('user_doom27') == 1:
            if LOOK[id(th)]: c[0].append(ty)
            else: left.append((s, ty))
        elif r: c[min(r)].append(ty); eve += hour(x, y) == 2 and y > 2600
        elif hour(x, y) == 2: c[15].append(ty)               # one of The Chasm's he never sees on the eve lives: its twin AFTER is of the gate's company
        else:
            h = [k for k in ks if s in ks[k] and WAY[k][2]] if not th.get('ambush') else []
            if h: c[min(h)].append(ty)
            else: left.append((s, ty))
    c[KNIGHT].append(69); c[LEAF4] += [3001, 3002, 3001, 3002]      # (map27.zs BreakBegins, hinge.zs EveKind: at every skill)
    return c, left
# the places off his way: (name, part, sectors of the things (AFTER's; None: The Chasm on the eve), things if not all, sectors of its monsters, 1 a room
# he can look into, 2 a secret or shut off by a trick)
STOPS = [
    ('the hall he starts in, gone round at once', 0, {58}, None, (), 1),
    ('the room of four columns and its clip', 0, {61, 69}, None, (69,), 1),
    ('the console room, by its door: the launcher', 0, {91}, None, (55,), 1),
    ('its two secrets', 0, {59, 92}, None, (59, 92), 2),
    ('the secret behind the columns', 0, {70}, None, (), 2),
    ('the lift\'s pit: a plasma rifle', 0, {166}, None, (), 2),
    ('The Chasm\'s side ledges on the eve: a plasma rifle, a backpack', 4, None, {(912, 3376), (96, 3744), (0, 5120), (-64, 5120), (0, 5184), (-64, 5184)}, (), 1),
    ('The Chasm\'s cross-shaped island on the eve, over a gap of 64', 4, None, {(-1184, 5792), (-1312, 5792), (-1056, 5792), (-1184, 5664)}, (), 1),
    ('the round hall\'s pods', 12, {89, 101, 104}, None, (101, 104), 1),
    ('the north pod and the start\'s side room', 12, {114, 119}, None, (47,), 1),
    ('the fourth pod', 17, {106}, None, (), 1),
    ('the canteen, the chaingun on its block', 17, {24, 25}, None, (24, 25), 1),
    ('the south-east hall\'s two closets: the BFG', 16, {77, 79}, None, (77, 79), 2),
    ('the cyberdemon\'s cave, by the blue card', 17, {170, 173}, None, (173,), 2),
]
BESIDE = 96
def lying():
    """[(kind, x, y, class, {part: when})]: way, or its stop's number in STOPS, 'pit' (The Chasm's floor), 'store', 'else'"""
    out = []
    ths = [t for t in TH if t['type'] in IT and t.get('skill%d' % SK) and t.get('single', True) and hour(t['x'], t['y']) in (1, 2)]
    on = lambda r: {k: e[3] for k, e in r.items() if (e[0] or e[2] <= 200) and (e[2] <= REACH)}
    for th in ths:
        x, y = th['x'], th['y']; h = hour(x, y); s = sect((x, y)); q = (round(x - SHIFT * h), round(y)); w = on(LOOK[id(th)])
        if F[s] < -100: c = 'pit'; w = {}
        elif q[1] > 2600 and h == 1: c = 'twin'; w = {}
        else:
            st = [i for i, t in enumerate(STOPS) if (h == 1 and t[2] and s in t[2]) or (h == 2 and not t[2] and q in t[3])]
            if not w:
                for o in ths:
                    if math.dist((o['x'], o['y']), (x, y)) <= BESIDE and on(LOOK[id(o)]) and sect((o['x'], o['y'])) == s: w = on(LOOK[id(o)])
            if h == 2 and st: w = {}
            c = 'way' if w else st[0] if st else 'store' if s < 54 and s not in (24, 25, 40, 41, 42, 46, 47) else 'else'
            if st and w: c = ('way', st[0])
        out.append((th['type'], x, y, c, w))
    return out
REACH = 420       # so far off his line he goes for what he sees (the octagon is 1150 wide, the round hall 1400)

def sim(aim=1.25, stops=(), start=(0, 50, 0, 0), hear=False, cyber=False, factor=1, chat=False, extra=(), skip=(), less=(), drops=True):
    """part by part: half of what lies there before the fight, the rest and half of what the dead drop with it, as map29.py's; he pays `aim` of damage for a
    point of health. Rockets (with a launcher) and cells (with a plasma rifle) go to what has 300 of health and more, then shells, bullets, then what
    cells are left. At most 50/200/50/300, twice with a backpack. extra: (part, kind) laid there. skip: parts whose company he runs past. less: (part, kind) of monsters
    taken away"""
    comp, _ = companies(hear, cyber); comp = {k: list(v) for k, v in comp.items()}
    for k, a in less: comp[k].remove(a)
    items = []
    for ty, x, y, c, w in LYING:
        if ty not in AM and ty not in (8,): continue
        if isinstance(c, tuple): w = {STOPS[c[1]][1]: 0, **w} if c[1] in stops else w
        elif isinstance(c, int): w = {STOPS[c][1]: 1e8} if c in stops else {}
        if w: items.append((ty, w))
    items += [(ty, {k: -1}) for k, ty in extra]
    bysec = defaultdict(list)
    for th in TH:
        if th['type'] in HP and th['type'] != 16 and th.get('skill%d' % SK) and th.get('single', True) and hour(th['x'], th['y']) == 1 and not LOOK[id(th)]: bysec[sect((th['x'], th['y']))].append(th['type'])
    heard = hear and {s for k in range(len(WAY)) if WAY[k][2] for s in hears(k)} or ()
    for i in stops:
        for s in STOPS[i][4]:
            if s not in heard: comp.setdefault(STOPS[i][1], []).extend(bysec[s])
            if s == 173 and not cyber: comp[STOPS[i][1]].append(16)
    have = dict(sh=start[0], bu=start[1], ro=start[2], ce=start[3]); gun = set(); mul = 1; left = list(range(len(items))); short = 0; out = []
    cap = dict(sh=50, bu=200, ro=50, ce=300); first = {}
    if start[2]: gun.add('ro')
    if start[3]: gun.add('ce')
    for k, (n, t, o, _) in enumerate(WAY):
        ms = [] if k in skip else comp.get(k, []); hp = sum(HP[a] for a in ms); need = hp * aim; heavy = sum(HP[a] for a in ms if HP[a] >= 300) * aim
        came = dict(have); got = Counter(); spent = Counter()
        def take(kd, q):
            nonlocal have
            u = max(0, min(int(q * factor), cap[kd] * mul - have[kd])); have[kd] += u; got[kd] += u
            return u
        here = sorted((i for i in left if k in items[i][1]), key=lambda i: items[i][1][k])
        dr = Counter()
        if drops:
            for a in ms:
                if a in g.DR: dr[g.DR[a][0]] += g.DR[a][1]
        for part in (0, 1):
            for i in (here[:(len(here) + 1) // 2] if not part else list(here)):
                ty = items[i][0]
                if ty == 8: mul = 2; [take(*z) for z in (('sh', 4), ('bu', 10), ('ro', 1), ('ce', 20))]; left.remove(i); here.remove(i); first.setdefault('BACKPACK', n); continue
                if ty in (2003, 2004, 2006): gun.add('ro' if ty == 2003 else 'ce')
                if ty in (2001, 82, 2002, 2003, 2004, 2006): first.setdefault(IT[ty], n)
                if take(*AM[ty]) or ty in (2003, 2004): left.remove(i); here.remove(i)
            if part:
                for kd, q in dr.items(): take(kd, q)
            for kd, big in (('ro', True), ('ce', True), ('sh', False), ('bu', False), ('ce', False)):
                if kd in ('ro', 'ce') and kd not in gun: continue
                w = min(need, heavy) if big else need
                u = min(have[kd], int(max(0, w) / D[kd] + .99)); have[kd] -= u; spent[kd] += u; need -= u * D[kd]
                if big: heavy -= u * D[kd]
        for i in list(here):
            if AM.get(items[i][0]) and take(*AM[items[i][0]]): left.remove(i)
        sh = max(0, need) if need > 1 else 0; short += sh; out.append((n, came, len(ms), hp, dict(got), dict(have), sh))
    if chat:
        f = lambda h: '/'.join(str(h.get(z, 0)) for z in ('sh', 'bu', 'ro', 'ce'))
        for k, (n, came, nm, hp, got, h, sh) in enumerate(out): print(f"{k:2} {n:48} in {f(came):13} got {f(got):13} asks {nm:2}: {hp:5} = {hp / 70:3.0f} sh, at the aim {hp * aim / 70:3.0f}  out {f(h):13} short {sh / 70:3.0f}  {dict(Counter(NM[a] for a in comp.get(k, [])))}")
        print('first has', first)
    return short / 70, [(k, n, round(sh / 70)) for k, (n, *_, sh) in enumerate(out) if sh > 35], have, out
ROOMS1 = tuple(i for i, t in enumerate(STOPS) if t[5] == 1); ALL = tuple(i for i in range(len(STOPS)))

if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'extract': extract(sys.argv[2], sys.argv[3]); sys.exit()
    g.load(os.environ['TM']); prepare(); route(); opens(); adjacent()
    SK = int(os.environ.get('SKILL', 3)); AIM = float(os.environ.get('AIM', 1.25)); ST = (tuple(map(int, os.environ.get('START', '0,50').split(','))) + (0, 0))[:4]
    LOOK = {id(t): look(t['x'], t['y'], F[sect((t['x'], t['y']))] + (8 if t['type'] in IT else 40)) for t in TH if (t['type'] in IT or t['type'] in HP) and hour(t['x'], t['y']) in (1, 2)}
    LYING = lying(); env = lambda n: bool(int(os.environ.get(n, 0)))
    at = lambda x, y: (round(x - SHIFT * hour(x, y)), round(y))
    if what == 'items':
        for ty, x, y, c, w in sorted(LYING, key=lambda t: (str(t[3]), hour(t[1], t[2]), t[0])):
            print(f"{'AFTER' if hour(x, y) == 1 else 'eve':5} {IT[ty]:14} {str(at(x, y)):15} sector {sect((x, y)):3} {'secret' if SE[sect((x, y))].get('special', 0) & 1024 else '':6} {STOPS[c][0] if isinstance(c, int) else c}", sorted(w))
    if what == 'monsters':
        for hear in (False, True):
            c, left = companies(hear); print('and who only hears him' if hear else 'in sight on his way')
            for k in sorted(c): print(f"  {k:2} {WAY[k][0]:48} {len(c[k]):3}: {sum(HP[a] for a in c[k]):5} = {sum(HP[a] for a in c[k]) / 70:3.0f} sh", dict(Counter(NM[a] for a in c[k])))
            print('  never met', len(left), sum(HP[a] for _, a in left), dict(Counter(NM[a] for _, a in left)))
    if what == 'stops':
        for i, t in enumerate(STOPS):
            g_ = Counter(); o = Counter(); ms = Counter()
            for ty, x, y, c, w in LYING:
                if c == i or (isinstance(c, tuple) and c[1] == i):
                    if ty in AM: g_[AM[ty][0]] += AM[ty][1]
                    if ty not in AM or ty in (2003, 2004, 2006, 2001, 2002): o[IT[ty]] += 1
            for th in TH:
                if th['type'] in HP and th.get('skill%d' % SK) and th.get('single', True) and hour(th['x'], th['y']) == 1 and not LOOK[id(th)] and sect((th['x'], th['y'])) in t[4]: ms[th['type']] += 1
            hp = sum(HP[a] * n for a, n in ms.items())
            print(f"{i:2} {t[0]:62} part {t[1]:2} {'room' if t[5] == 1 else 'secret':6} {g_['sh']}/{g_['bu']}/{g_['ro']}/{g_['ce']} = {sum(D[k] * n for k, n in g_.items() if k in ('sh', 'bu')) / 70:.0f} sh and {(g_['ro'] * 100 + g_['ce'] * 22) / 70:.0f}; {dict(o)}; asks {hp} = {hp / 70:.0f} sh {dict((NM[a], n) for a, n in ms.items())}")
    if what == 'walk':
        s = sim(AIM, {0: (), 1: ROOMS1, 2: ALL}[int(os.environ.get('ROOMS', 0))] + ((0,) if env('TOUR') else ()), ST, env('HEAR'), env('CYBER'), chat=True); print('short', round(s[0]), s[1])
    HALL = (0,)
    if what == 'table':
        c, _ = companies(); tot = Counter()
        for k, w in enumerate(WAY):
            g_ = Counter(); heal = 0; wp = []
            for ty, x, y, cl, w_ in LYING:
                if not w_ or min(w_) != k and not (cl == ('way', 0) and k == 0 and ty == 2001): continue
                if cl == ('way', 0) and ty == 2001 and k: continue
                if ty in AM: g_[AM[ty][0]] += AM[ty][1]
                heal += {2011: 10, 2012: 25}.get(ty, 0); wp += [IT[ty]] if ty in (2001, 2002, 2003, 2004, 2006, 2018) else []
            dr = Counter()
            for a in c.get(k, []):
                if a in g.DR: dr[g.DR[a][0]] += g.DR[a][1]
            hp = sum(HP[a] for a in c.get(k, []))
            print(f"{k:2} {w[0]:48} gives {g_['sh']}/{g_['bu']}/{g_['ro']}/{g_['ce']} dead {dr['sh']}/{dr['bu']} = {(70 * (g_['sh'] + dr['sh']) + 10 * (g_['bu'] + dr['bu'])) / 70:3.0f} sh; health {heal} {wp}; asks {len(c.get(k, []))}: {hp} = {hp / 70:.0f} sh")
            for z, n in ((0, 70), (1, 10)): tot['gives'] += n * (g_[('sh', 'bu')[z]] + dr[('sh', 'bu')[z]])
            tot['asks'] += hp; tot['monsters'] += len(c.get(k, []))
        print(dict(tot), f"and the pistol's 500: x{(tot['gives'] + 500) / tot['asks']:.2f}")
    def show(n, **k):
        f = k.pop('stops', ()); r = [sim(a, f, k.get('start', ST), **{q: v for q, v in k.items() if q != 'start'}) for a in (1.0, 1.25, 1.6, 2.0)]
        print(f"{n:44} short {' / '.join('%3.0f' % x[0] for x in r)}   at 1.25 {[(WAY[k_][0], v) for k_, _, v in r[1][1]]}, ends {r[1][2]}   at 1.6 {[(k_, v) for k_, _, v in r[2][1]]}")
    if what == 'sim':
        show('the way only'); show('and the first hall gone round', stops=HALL); show('and The Chasm\'s side ledges', stops=(0, 6)); show('and all the rooms', stops=ROOMS1)
        show('and the secrets, not the cave', stops=ALL[:-1]); show('and the secrets, the cave with it', stops=ALL)
        show('the way, who hears him too', hear=True); show('the way, the cyberdemon killed', cyber=True); show('the way, no drops', drops=False)
        for i, t in enumerate(STOPS): show('the first hall and ' + t[0], stops=(0, i))
        for sk, fac in ((1, 1.5), (2, 1.25), (4, 1)):
            SK = sk; show(f'skill {sk}: the way only', factor=fac); show(f'skill {sk}: the way, first hall', stops=HALL, factor=fac); show(f'skill {sk}: the rooms', stops=ROOMS1, factor=fac)
    if what == 'start':
        for a in (1.25, 1.6):
            for bu in (50, 100, 200):
                for sh in range(0, 51):
                    if sim(a, HALL if env('TOUR') else (), (sh, bu, 0, 0))[0] < 1: print(f'aim {a}: never short with {sh} shells and {bu} bullets brought'); break
                else: print(f'aim {a}: 50 shells and {bu} bullets do not do: short', round(sim(a, HALL if env("TOUR") else (), (50, bu, 0, 0))[0]))
        show('brings 50 shells, 200 bullets', start=(50, 200, 0, 0)); show('and 20 rockets, 100 cells', start=(50, 200, 20, 100))
        show('killing the cyberdemon as well', start=(50, 200, 20, 100), cyber=True)
    if what == 'mend':
        SH, BU, PL = 2049, 2048, 2004
        def opt(n, ex, less=()): print(f"{n:86}", ' | '.join(f"{w} {sim(1.25, f, ST, extra=ex, less=less)[0]:3.0f} ({sim(1.6, f, ST, extra=ex, less=less)[0]:3.0f})" for w, f in (('the way', ()), ('the first hall round', HALL), ('the rooms', ROOMS1))))
        opt('as it is', ())
        opt('1a a box of shells by the shotgun, in the hall he starts in', ((0, SH),))
        opt('1b that, and two boxes of shells in the gatehouse on the eve', ((0, SH), (4, SH), (4, SH)))
        opt('1c that, and a third by the ten-year door AFTER', ((0, SH), (4, SH), (4, SH), (12, SH)))
        opt('2a the plasma rifle in the gatehouse passage on the eve, off its side ledge', ((4, PL),))
        opt('2b that, and a box of shells by the shotgun', ((0, SH), (4, PL)))
        opt('2c that, and the cells of corridor 50\'s north end beside it', ((0, SH), (4, PL), (4, 2047)))
        opt('2d that, and a box of shells by the ten-year door AFTER', ((0, SH), (4, PL), (4, 2047), (12, SH)))
        opt('3a the six behind the fire door without their cacodemon', (), ((3, 3005),))
        opt('3b that, and 1a', ((0, SH),), ((3, 3005),))
        if SK == 4:
            box = lambda *ks: tuple((k, SH) for k in (0, 4, 4) + ks)          # (parts of WAY: 0 the start, 3 the six, 12 to the round hall, 13 the octagon, 15 the gatehouse, 16 the hall)
            opt('Night shift: 1b and 7 boxes more: the six 1, to the round hall 2, the octagon 2, the south-east hall 2', box(3, 12, 12, 13, 13, 16, 16))
            opt('and 1 more by the shotgun', box(0, 3, 12, 12, 13, 13, 16, 16))
            opt('and 1 in the gatehouse AFTER', box(0, 3, 12, 12, 13, 13, 15, 16, 16))
        for n, sk in (('the six behind the fire door let be (he runs past them)', (3,)), ('the ledges\' lost souls and cacodemon let be', (4,)), ('both', (3, 4)), ('the whole eve let be', (3, 4, 7, 9))):
            print(f"{n:86}", ' '.join(f"{a}: {sim(a, (), ST, skip=sk)[0]:.0f}" for a in (1.25, 1.6)))
