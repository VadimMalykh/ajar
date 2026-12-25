"""MAP24's ammunition against its monsters, as MAP17's: python3 map24.py <what>. The reckoning is map22.py's own sim() (weapons count), the
geometry map29.py's, the walking on foot map27.py's, all imported; here are only MAP24's way, its places and its monsters' causes.
  extract <ajar.pk3> <textmap>   TEXTMAP out of the package's maps/MAP24.wad (the classic package has no MAP24). The rest reads it from TM=<path>
  route      his way leg by leg, its length on foot (a join that cannot be walked stops it with "no way on foot")
  table      place by place: what lies there, its monsters, what its dead leave
  items      every pick-up of ammunition: which leg passes it, or which place off the way it lies in
  monsters   each company, whether the way meets it and where; the numbers by skill
  walk       the way reckoned leg by leg (ORDER=walk|best|worst, HALL=way|first|come, AIM=1.25, MORE=0|1, SKILL=3, START=sh,bu, FIRST=full|shells)
  sim        short by, at 1, 1.25, 1.6, 2: the walk's order and the least and most over all orders; the worst aim never short
  orders     every order: how many are short, the least and the most
  needs      are the orders really open? each asked of the door model (tools/puzzle24.py; wants tools/ mounted at /tools; about a minute or two)
  strict     the strict cases, a row each
  off        what lies off the way, and the shorts with it
             (KNOWN=1, FAR=320, SOULS=1, BARS=0: the same one by one for the other commands)
  places     what he holds coming into each place that asks something
  skills     the same shorts on the other skills
HALL: where the hall NOW is met. way: as the way first goes there; first: gone round before he ever goes THEN; come: at the first shot in the lobby all who can walk
to him come (no line of MAP24 stops sound), and he has only what lies in the lobby. A shell is 70 of health, a bullet 10, a rocket 100, a cell 22 (budget.py)."""
import sys, os, math, zipfile, struct, itertools
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map29 as g
import map22 as w
import map27 as r7

O = 8192                                          # THEN is NOW + (0, 8192), BEFORE NOW + (0, 16384)
w.HP[71] = 400; w.NM[71] = 'pain elemental'; w.IT[2047] = 'cells 20'
from map22 import HP, NM, AM, IT, DR, KINDS, worth
NOW, THEN, BEF = 0, 1, 2
TIME = ('NOW', 'THEN', 'BEFORE')

def extract(pk3, out):
    d = zipfile.ZipFile(pk3).read('maps/MAP24.wad'); n, o = struct.unpack('<ii', d[4:12])
    for i in range(n):
        p, s, nm = struct.unpack('<ii8s', d[o + 16 * i:o + 16 * i + 16])
        if nm.rstrip(b'\0') == b'TEXTMAP': open(out, 'wb').write(d[p:p + s])

def when(y): return int((y + 1024) // O)
def area(x, y):
    """the place of a point (tools/map_lefthanging.py, "Places"), with its time"""
    t = when(y); y -= t * O
    if t == BEF: return "the old building's cellar BEFORE" if 1024 < x < 1600 and y > 384 else 'the site BEFORE'
    n = ('the night room' if y > 912 and x < 700 else 'the test room' if y > 520 and x < 520 else 'the lobby' if x < 640 and y > 0 else 'the west strip' if x < 670 and y < 0
         else "the fitters' room" if y < -20 and x < 1100 else 'the strongroom' if y < -10 else 'the gallery' if x > 2304 and y > 384 else 'the wet bay' if 1664 < x < 1920 and y > 384
         else ('the alcove' if x < 1024 else 'the sump') if y > 384 and 940 < x < 1600 and not (x < 960 and y < 600) else 'the hall')
    if n == 'the sump' and t == THEN: n = 'the store'
    return n + ' ' + TIME[t]
SECRETS = ('the gallery NOW', 'the alcove NOW', 'the west strip NOW', 'the west strip THEN', 'the strongroom THEN', 'the store THEN', "the old building's cellar BEFORE")

# --- his way: map24.zs MODE 1 (Way), its own points in its order, cut into legs. A leg is one or more paths, each at one time: from one to the next he goes
# through a door. (time, points): from point to point on foot, the shortest way through the map as built; (time, points, z): straight, his feet at z (the swim, the hatch)
N105, T122, T123 = (60, 256), (832, 516), (1792, 708)            # (before the frames, at any time: the script's own spots for Through)
B144, N203, STAIR = (1792, -452), (1184, 964), (1056, 420)
LEDGE, SWIM = (1500, 950), [(1056, 760), (1400, 944), (1500, 950)]
WATER = -128 + 96                                               # the full sump's surface; his eyes a little over it
S, A0 = 'the lobby NOW: the clocked door into 105', 'the hall NOW, gone round first'
T0, H = 'the hall THEN: the ten-year door from 122 into 123', 'yard B: the hoist'
G = 'the test room NOW: GREEN'
KA, KB, KC, KD, KE = 'by THEN to yard B: GREEN into 144', 'the hall NOW, down the sump', 'the strongroom NOW: key 1', 'up the sump, the hall NOW, key 1 in hand', 'to yard B again: GREEN from 144'
VA, VB = 'the hoist and the gallery THEN: the valve', 'the hall THEN, the valve open'
WA, WB, WC = 'the hall NOW, the full sump: key 2', 'out of the sump, key 2 in hand', 'the hall THEN: GREEN from 123'
P = 'yard A, the plot: GREEN into 141'
L, B1, B2, B3, X = 'the lobby NOW: the last fight', 'the test room NOW: BLUE', 'the hall THEN with BLUE', 'yard A: BLUE into 146', 'the lobby NOW, the night room, out'
YARD = [(THEN, [N105, T123]), (BEF, [T123, B144, T123]), (THEN, [T123, N105])]
LEGS = {
    S: [(NOW, [(320, 96), (100, 170), N105])],
    A0: [(NOW, [N105, (700, 300), (1300, 200), (1980, 200), (1300, 200), N105])],
    T0: [(THEN, [N105, T122, T123])],
    H: [(BEF, [T123, (2034, 448), T123]), (THEN, [T123, N105])],
    G: [(NOW, [N105, (320, 852), N105])],
    KA: YARD, KB: [(NOW, [N105, STAIR, N203])], KC: [(NOW, [B144, (1792, -300), B144])], KD: [(NOW, [N203, STAIR, N105])], KE: YARD,
    VA: [(THEN, [N105, (2112, 448), (2400, 448), (2520, 608)])], VB: [(THEN, [(2520, 608), (2112, 448), T123, N105])],
    WA: [(NOW, [N105, (1184, 420), STAIR, (1056, 760)]), (NOW, SWIM, WATER)], WB: [(NOW, SWIM[::-1], WATER), (NOW, [(1056, 760), N105])],
    WC: [(THEN, [N105, T122, T123, T122])],
    P: [(BEF, [T122, (320, 470), (320, 852), (320, 470), T122]), (THEN, [T122, N105])],
    L: [(NOW, [N105, (320, 300), (320, 800)])],
    B1: [(NOW, [(320, 800), (464, 880)]), (NOW, [(464, 880), (464, 960), (464, 1120), (464, 960), (480, 960), (464, 960), (464, 860)], 0), (NOW, [(464, 860), N105])],
    B2: [(THEN, [N105, (760, 300), T122])],
    B3: [(BEF, [T122, (630, 1120), T122]), (THEN, [T122, N105])],
    X: [(NOW, [N105, (320, 800), (464, 880)]), (NOW, [(464, 880), (464, 1040), (580, 1060), (620, 1120)], 0)],
}
# the parts and what each waits for (tools/puzzle24.py; `needs` asks it): the hoist up BEFORE lets him to the valve; the valve and GREEN to key 2; GREEN to key 1; both keys to the plot
PARTS = {'hoist': [H], 'GREEN': [G], 'key 1': [KA, KB, KC, KD, KE], 'valve': [VA, VB], 'key 2': [WA, WB, WC]}
WALK = ('hoist', 'GREEN', 'key 1', 'valve', 'key 2')
AFTER = (('hoist', 'valve'), ('valve', 'key 2'), ('GREEN', 'key 1'), ('GREEN', 'key 2'))
ORDERS = [o for o in itertools.permutations(WALK) if all(o.index(a) < o.index(b) for a, b in AFTER)]
HALL = os.environ.get('HALL', 'way')
def legs(o=WALK):
    out = [w.TURN, S] + ([A0] if HALL == 'first' else []) + [T0]
    for p in o: out += PARTS[p]
    return out + [P, L, B1, B2, B3, X]

DOORS = set(); PTS = {}; OPENS = {}; LONG = {}
def route():
    for i, s in enumerate(g.SE):
        ids = {s.get('id')} | set(map(int, str(s.get('moreids', '0')).split()))
        if 2403 in ids: g.F[i] = s['user_f0']        # the heap: the belt THEN is not run on the way
        if 2402 in ids: g.F[i] = s['user_f1']        # the hoist's landing: up (he needs it only after the hoist)
    skip = {i for i, l in enumerate(g.L) if l.get('id') == 2491}          # the plot's gate: he has its keys
    for i in skip: g.L[i]['blocking'] = False
    r7.HINGED.clear(); r7.DOORS.clear(); r7.WALLS.clear()
    DOORS.update(i for i, s in enumerate(g.SE) if g.C[i] <= g.F[i] and s.get('id') != 2404)
    r7.DOORS.update(DOORS)
    for i, l in enumerate(g.LN):
        lo = min(g.C[l[4]], g.C[l[5]]) - max(g.F[l[4]], g.F[l[5]]) if l[5] >= 0 else 0
        if l[6] or g.L[i].get('blocking') or (lo < 56 and not ({l[4], l[5]} & DOORS)):
            for gx in range(int(min(l[0], l[2]) // 64) - 1, int(max(l[0], l[2]) // 64) + 2):
                for gy in range(int(min(l[1], l[3]) // 64) - 1, int(max(l[1], l[3]) // 64) + 2): r7.WALLS[gx, gy].append(l)
    for n, paths in LEGS.items():
        o = PTS[n] = []; OPENS[n] = set(); LONG[n] = 0
        for t, ps, *z in paths:
            ps = [(x, y + t * O) for x, y in ps]; a = 0
            if not z: ps = [q for p, q in zip(ps, ps[1:]) for q in r7.walk(p, q)]
            for p, q in zip(ps, ps[1:]):
                d = math.dist(p, q); a = math.atan2(q[1] - p[1], q[0] - p[0]) if d else a; k = max(1, int(d // 32)); LONG[n] += d
                for s, l in g.cross(p, q): OPENS[n] |= {l[4], l[5]} & DOORS
                for i in range(k + 1):
                    r = (p[0] + (q[0] - p[0]) * i / k, p[1] + (q[1] - p[1]) * i / k); f = g.F[g.sect(r)]; o.append((r, a, max(f, z[0] - 24) if z and z[0] else f))
def sees(p, zp, q, zq, op):
    for s, l in g.cross(p, q):
        z = zp + (zq - zp) * s; hi = l[8]
        if {l[4], l[5]} & op: hi = max(g.C[l[4]], g.C[l[5]])
        if l[6] or not l[7] < z < hi: return False
    return True
def look(n, x, y, zq, reach=1024):
    """from leg n: [seen before him (within 45 degrees), the least distance at which it is seen, when], or None"""
    e = None
    for i, (p, a, f) in enumerate(PTS[n]):
        d = math.dist(p, (x, y))
        if d > reach or not sees(p, f + 41, (x, y), zq, OPENS[n]): continue
        t = abs((math.atan2(y - p[1], x - p[0]) - a + math.pi) % (2 * math.pi) - math.pi) if d > 1 else 0
        e = e or [False, 1e9, i]; e[0] = e[0] or t < math.radians(45)
        if d < e[1]: e[1:] = [d, i]
    return e

# --- the monsters: 30.. ambushers (20030: cause, kind, seconds after, near, for cause 63 the level's cause * 16 + setting) ------------------
WHO = {1: "key 1's company", 2: "key 2's company", 12: "BLUE's company", 11: 'the last fight', 13: "the valve's company", 14: "the alcove's cacodemon", 18: 'the company THEN'}
CAUSE_LEG = {1: KD, 2: WB, 12: B2, 11: L, 13: VB, 18: T0}
SOULS = bool(int(os.environ.get('SOULS', 0)))      # the pain elemental spits three lost souls before it dies
BARS = bool(int(os.environ.get('BARS', 1)))        # the two imps behind the cistern's bars shot as he sees them (0: left to drown when the valve opens)
MCACHE = {}
def monsters(sk):
    if (sk, SOULS, BARS) in MCACHE: return MCACHE[sk, SOULS, BARS]
    out = MCACHE[sk, SOULS, BARS] = []
    for th in g.TH:
        am = th['type'] == 20030; k = th['arg1'] if am else th['type']
        if k not in HP or not th.get('skill%d' % sk): continue
        m = w.Mon(); m.k = k; m.x, m.y = th['x'], th['y']; m.p = area(m.x, m.y); c = th['arg0'] if am else 0; m.cause = th['arg4'] // 16 if c == 63 else c
        m.after = th.get('arg2', 0) if am else 0; m.who = WHO[m.cause] if am else m.p
        if m.p == 'the wet bay NOW' and not BARS: continue
        out.append(m)
        if k == 71 and SOULS:
            for _ in range(3): q = w.Mon(); q.__dict__.update(m.__dict__); q.k = 3006; out.append(q)
    return out
COMERS = ('the lobby NOW', 'the test room NOW', 'the hall NOW', "the fitters' room NOW", 'the sump NOW')
def meets(n, m):
    """an ambusher at its cause's leg; one that stands where it is first in sight within 1024 (HALL=come: whoever can walk to him, in the lobby at the start)"""
    if n.startswith('off: '): return m.p == n[5:] and not m.cause or n == 'off: the alcove NOW' and m.cause == 14
    if m.cause: return CAUSE_LEG.get(m.cause) == n
    if m.p in SECRETS: return False
    if m.k == 20005: return any(math.dist(p, (m.x, m.y)) < 320 for p, a, f in PTS[n])          # the lodger sleeps till he is within 320
    if HALL == 'come' and m.p in COMERS: return n == S
    key = n, m.x, m.y
    if key not in w.MET: w.MET[key] = bool(look(n, m.x, m.y, g.F[g.sect((m.x, m.y))] + 40))
    return w.MET[key]
FAR = float(os.environ.get('FAR', 1e9))            # what no leg passes nearer than that, and in sight, is left lying
def things():
    out = []
    for th in g.TH:
        ty = th['type']
        if ty not in IT and ty != 8: continue
        x, y = th['x'], th['y']; at = area(x, y); v = {}
        if at in SECRETS: v = {'off: ' + at: ('way', 0, 0)}
        else:
            for n in PTS:
                e = look(n, x, y, g.F[g.sect((x, y))] + 8)
                if e: v[n] = ('way' if (e[0] or e[1] <= 200) else 'aside', e[2], e[1])
        out.append((ty, x, y, at, v))
    return out
def near(items, far):
    """the same with what no leg of the walk's order passes nearer than `far` left lying"""
    return [t for t in items if t[3] in SECRETS or min([q[2] for n, q in t[4].items() if n in legs()] or [1e9]) <= far]
w.monsters, w.meets, w.SQN = monsters, meets, None
OFFLEG = {'the gallery NOW': VB, 'the alcove NOW': WB, 'the west strip NOW': P, 'the west strip THEN': P, 'the strongroom THEN': KE, 'the store THEN': G, "the old building's cellar BEFORE": P}
KNOWN = bool(int(os.environ.get('KNOWN', 0)))      # what he once saw before him and left, being full, he fetches when he passes again (0: only when it is before him again)
def sim(o=WALK, aim=1.25, extra=(), more=(), less=None, **k):
    """`more`: the places off the way he goes into too, after the leg from which he first can"""
    own = legs(o); was = w.ITEMS
    for p in more: own.insert(own.index(OFFLEG[p]) + 1, 'off: ' + p)
    if KNOWN:
        w.ITEMS = []
        for *t, v in was:
            v = dict(v); seen = False
            for n in own:
                if n in v and seen: v[n] = ('way',) + v[n][1:]
                seen = seen or n in v and v[n][0] == 'way'
            w.ITEMS.append((*t, v))
    try: return w.sim(aim=aim, own=own, extra=extra, less=less, **k)
    finally: w.ITEMS = was
def edge(**k):
    a = .3
    while a < 4 and sim(aim=a, **k)[0] < .5: a += .01
    return a - .01
s4 = lambda c: '/'.join(str(c[k]) for k in KINDS)
def rank(aim=1.25, **k):
    """[(short, order)], the most short first"""
    return sorted(((sim(o, aim, **k)[0], o) for o in ORDERS), key=lambda t: -t[0])

def needs():
    """each order of the parts on the door model: from the start, may he bring the parts about in that order, none of the later ones done early?"""
    sys.path.insert(0, '/tools'); import copy, solve, puzzle24 as pz
    q = copy.deepcopy(pz.PUZZLE24); pz.no_secrets(q); pz.no_belt(q); pz.no_line_b(q); q.pop('complete', None)
    cols = sorted(q['doors']); gi = cols.index(pz.GREEN); cn = sorted(q['causes']); hi, vi = cn.index('hoist'), cn.index('valve')
    solve.solve(copy.deepcopy(q)); dist = solve.solve.plain[0]; start = min(dist, key=dist.get)
    start = next(s for s in dist if dist[s] == 0 and s[0] == 'hallN' and not s[3] and s[1] is None)
    def done(s): return {n for n, b in (('hoist', s[8][hi] == 'up'), ('GREEN', s[2][gi] != ('frame', pz.A_NOW)), ('valve', s[8][vi] == 'open'), ('key 1', '1' in s[3]), ('key 2', '2' in s[3])) if b}
    print('states', len(dist), 'start', start, done(start)); mv = {}
    def moves(s):
        if s not in mv: mv[s] = [t for _, _, t in solve._moves(q, s)]
        return mv[s]
    stage = {(): {start}}; open_ = []
    def go(pre):
        if len(pre) == len(WALK): open_.append(pre); return
        want = set(pre); seen = set(stage[pre]); todo = list(seen); nxt = {}
        while todo:
            for t in moves(todo.pop()):
                d = done(t)
                if d == want and t not in seen: seen.add(t); todo.append(t)
                elif d > want and len(d) == len(want) + 1: nxt.setdefault((d - want).pop(), set()).add(t)
        for k, ss in nxt.items(): stage[pre + (k,)] = ss; go(pre + (k,))
    go(())
    print(len(open_), 'orders open in the model;', len(ORDERS), 'counted; the same:', set(open_) == set(ORDERS))
    for o in sorted(set(open_) ^ set(ORDERS)): print('  ', 'only the model' if o in open_ else 'only the count', o)

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'sim'
    if what == 'extract': extract(sys.argv[2], sys.argv[3]); sys.exit()
    if what == 'needs': needs(); sys.exit()
    g.load(os.environ.get('TM', 'textmap')); route(); ITEMS = things()
    w.ITEMS = ITEMS = near(ITEMS, FAR) if FAR < 1e8 else ITEMS
    SK = int(os.environ.get('SKILL', 3)); AIM = float(os.environ.get('AIM', 1.25)); MORE = SECRETS if int(os.environ.get('MORE', 0)) else ()
    ST = tuple(map(int, os.environ.get('START', '0,50').split(','))); FIRST = os.environ.get('FIRST', 'full'); MS = monsters(SK)
    print('the hall NOW:', HALL, '; first:', FIRST, ';', len(ORDERS), 'orders')
    def lie(p):
        c = Counter()
        for ty, x, y, a, v in ITEMS:
            if a == p and (p in SECRETS or any(v.get(n, 'x')[0] == 'way' for n in legs())):
                if ty in AM: c[AM[ty][0]] += AM[ty][1]
                if ty == 8: c += Counter(sh=4, bu=10, ro=1, ce=20)
        return c
    def dead(ms):
        c = Counter()
        for m in ms:
            if m.k in DR: c[DR[m.k][0]] += DR[m.k][1]
        return c
    met = {id(m) for m in MS if any(meets(n, m) for n in legs()[1:])}
    f = lambda s: f"{s[0]:.0f} {s[1] or ''} ends {s4(s[2])}"
    if what == 'route':
        for n in legs()[1:]: print(f'{n:52} {LONG[n]:6.0f}')
        print('in all', round(sum(LONG[n] for n in legs()[1:])))
    if what == 'table':
        T_ = Counter(); GUNS = (2001, 82, 2002, 2003, 2004, 8); order_ = list(dict.fromkeys([m.p for m in MS] + [t[3] for t in ITEMS]))
        for p in [p for p in order_ if p not in SECRETS] + list(SECRETS):
            c = lie(p); ms = [m for m in MS if m.p == p and (id(m) in met or p in SECRETS)]; hp = sum(HP[m.k] for m in ms); d = dead(ms)
            heal = sum({2011: 10, 2012: 25, 2013: 100, 83: 200}.get(t[0], 0) for t in ITEMS if t[3] == p)
            print(f"{p:34} lies {s4(c):14} = {worth(c):3.0f} sh, dead {s4(d):10}; health {heal:3}; {len(ms):2} monsters {hp:5} = {hp / 70:3.0f} sh  {[IT[t[0]] for t in ITEMS if t[3] == p and t[0] in GUNS]} {dict(Counter(m.who for m in ms))}")
            if p not in SECRETS: T_ += c + d; T_['asks'] += hp; T_['n'] += len(ms); T_['heal'] += heal
        a = T_['asks']; print('on the way', s4(T_), f"= {worth(T_):.0f} sh; health {T_['heal']}; {T_['n']} monsters {a} = {a / 70:.0f} sh; with the pistol's 500 x{(worth(T_) * 70 + 500) / a:.2f}; shells and bullets alone x{(T_['sh'] * 70 + T_['bu'] * 10 + 500) / a:.2f}; shells, bullets, cells x{(T_['sh'] * 70 + T_['bu'] * 10 + T_['ce'] * 22 + 500) / a:.2f}")
        print('not met on the walk:', [(NM[m.k], m.who, m.x, m.y) for m in MS if id(m) not in met])
    if what == 'items':
        own = legs()
        for ty, x, y, at, v in sorted(ITEMS, key=lambda t: (t[3], t[0])):
            if ty in AM or ty == 8: print(at, IT[ty], (x, y - O * when(y)), {n: (c, round(d)) for n, (c, i, d) in v.items() if n in own or n.startswith('off')} or 'NOT SEEN FROM THE WAY')
    if what == 'monsters':
        for sk in (1, 2, 3, 4): q = monsters(sk); print('skill', sk, len(q), sum(HP[m.k] for m in q))
        for who in dict.fromkeys(m.who for m in MS):
            q = [m for m in MS if m.who == who]; h = [m for m in q if id(m) in met]
            print(f"{who:28} {len(q):2} {sum(HP[m.k] for m in q):5}; met on the walk {len(h):2} {sum(HP[m.k] for m in h):5}  {dict(Counter(NM[m.k] for m in q))}", dict(Counter(next(n for n in legs()[1:] if meets(n, m)) for m in h)))
    if what == 'walk':
        o = WALK if os.environ.get('ORDER', 'walk') == 'walk' else rank(AIM)[{'worst': 0, 'best': -1}[os.environ['ORDER']]][1]
        print(' > '.join(o)); sim(o, AIM, sk=SK, start=ST, first=FIRST, chat=True, more=MORE)
    if what == 'sim':
        for HALL in ('way', 'first', 'come'):
            for first in ('full', 'shells'):
                q = [(a, sim(aim=a, first=first), rank(a, first=first)) for a in (1.0, 1.25, 1.6, 2.0)]
                print(f"{HALL:5} {first:6}:", ' || '.join(f"{a}: {f(s)} (all orders {k[-1][0]:.0f} to {k[0][0]:.0f})" for a, s, k in q), f'|| never short to {edge(first=first):.2f}, in the worst order {min(edge(o=o, first=first) for o in ORDERS):.2f}', flush=True)
    if what == 'orders':
        for a in (1.25, 1.6, 2.0):
            q = rank(a); print(a, len(q), 'orders, short in', sum(z >= .5 for z, _ in q))
            for z, o in q: print('  ', ' > '.join(o), f(sim(o, a)))
    def row(n, **k): print(f"{n:86}", ' | '.join(f"{a}: {sim(aim=a, **k)[0]:.0f} ({min(z):.0f} to {max(z):.0f})" for a in (1.25, 1.6, 2.0) for z in ([q[0] for q in rank(a, **k)],)), f"| never short to {edge(**k):.2f} ({min(edge(o=o, **k) for o in ORDERS):.2f})", flush=True)
    if what == 'strict':
        def again(n, **k):
            MCACHE.clear(); w.MET.clear(); row(n, **k)
        def without(n, gone, **k):
            w.ITEMS = [t for t in ITEMS if not gone(t)]; again(f'{n} ({len(ITEMS) - len(w.ITEMS)} left)', **k); w.ITEMS = ITEMS
        for HALL in ('way', 'first', 'come'): again('the hall NOW: ' + HALL)
        for HALL in ('way', 'come'):
            print('--', HALL); far = {d: near(ITEMS, d) for d in (320, 200)}
            for d, q in far.items(): w.ITEMS = q; again(f'what lies over {d} off his way left lying ({len(ITEMS) - len(q)} things)'); w.ITEMS = ITEMS
            without('the plasma rifle not taken', lambda t: t[0] == 2004)
            without("the lobby's four things of the last fight's stock left (shells, cells)", lambda t: t[3] == 'the lobby NOW' and t[:3] in ((2049, 600, 64), (17, 64, 480)))
            without('no cells but the rifle and the strongroom pack', lambda t: t[0] in (17, 2047) and t[3] != 'the strongroom NOW')
            without('the super shotgun and the shells in bay C not fetched', lambda t: t[3] == 'the hall NOW' and t[2] > 400)
            KNOWN = True; again('what he saw before him and left, being full, he fetches as he passes again'); KNOWN = False
            SOULS = True; again('the pain elemental spits three souls'); SOULS = False
            BARS = False; again("the cistern's imps left to drown"); BARS = True
            SOULS = True; w.ITEMS = [t for t in far[320] if t[:3] != (17, 64, 480)]; again("together: over 320 left, the three souls, the lobby's cell pack left"); w.ITEMS = ITEMS; SOULS = False
            again('a cell pack more in the lobby NOW, for the last fight', extra=((L, 17),)); again('a box of shells more there', extra=((L, 2049),))
        HALL = 'way'
    if what == 'off':
        for p in SECRETS: print(p, s4(lie(p)), [IT[t[0]] for t in ITEMS if t[3] == p]); row('and ' + p, more=(p,))
        row('and all of them', more=SECRETS)
    if what == 'places':
        for nm, o in (("the walk's order", WALK), ('the order most short at 1.6', rank(1.6)[0][1])):
            for a in (1.25, 1.6):
                print(nm, a, ' > '.join(o))
                for n, came, cg, ft, G_, h, s in sim(o, a)[3]:
                    if ft: hp = sum(HP[m.k] for m in ft); print(f"   {n:46} in {s4(Counter(came)):15} {'+'.join(sorted(cg)):12} = {worth(Counter({k: q for k, q in came.items() if k in cg})):3.0f} sh he can fire; there {s4(G_):14}; asks {len(ft):2} {hp:5} = {hp * a / 70:3.0f} sh; out {s4(Counter(h)):15} short {s / 70:.0f}")
    if what == 'skills':
        for HALL in ('way', 'come'):
            for sk in (1, 2, 3, 4): print(HALL, 'skill', sk, {a: (round(sim(aim=a, sk=sk)[0]), round(rank(a, sk=sk)[0][0])) for a in (1.25, 1.6, 2.0)}, '(the walk\'s order, the most of all)')
