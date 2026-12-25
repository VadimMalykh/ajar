"""MAP17's ammunition against its monsters, as MAP21's: python3 map17.py <what>. The reckoning is map22.py's own sim() (weapons count), the
geometry map29.py's, both imported; here are only MAP17's way, its places and its monsters' causes.
  extract <package> <textmap>   TEXTMAP out of the package's maps/MAP17.wad (ajar-classic.pk3: with the gallery and the canteen, the level as he plays it;
             ajar.pk3: the plain one, BLUE in the dispatch wing). The rest reads it from TM=<path> and sees by itself which of the two it is
  table      place by place in the walk's order: what lies there, its monsters, what its dead leave
  items      every pick-up of ammunition: which leg passes it, or which place off the way it lies in
  monsters   each company, whether the way meets it; the numbers by skill
  walk       the way reckoned leg by leg (ORDER=walk|best|worst, RING=kiln|labelling|both, AIM=1.25, MORE=0|1, SKILL=3, START=sh,bu, LEVER=)
  sim        short by, at 1, 1.25, 1.6, 2: the walk's order and the most over all orders and rings; the worst aim never short
  orders     every order of the parts and every ring: how many are short, the least and the most
  lever      the STORES lever, pulled or not, by what hangs in 101; and what lies off the way
  places     what he holds coming into each place that asks something (the fought walk's losing places among them)
  skills     the same shorts on the other skills
  without    the same shorts with one thing on the way left lying: what the result hangs on
             (COME=1: the dispatch wing's company comes out to the press hall as steel door B opens; FIRST=shells: shells first, then bullets)
A shell is 70 of health, a bullet 10, a rocket 100, a cell 22 (budget.py)."""
import sys, os, math, zipfile, struct, itertools
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map29 as g
import map22 as w

w.IT[2047] = 'cells 20'
HP, NM, AM, IT, DR, KINDS, worth = w.HP, w.NM, w.AM, w.IT, w.DR, w.KINDS, w.worth

def extract(pk3, out):
    d = zipfile.ZipFile(pk3).read('maps/MAP17.wad'); n, o = struct.unpack('<ii', d[4:12])
    for i in range(n):
        p, s, nm = struct.unpack('<ii8s', d[o + 16 * i:o + 16 * i + 16])
        if nm.rstrip(b'\0') == b'TEXTMAP': open(out, 'wb').write(d[p:p + s])

def area(x, y):
    """the place of a point (map17.zs, MtoArea; the places off the way by name)"""
    if x < 0 and y > 0: return 'the store behind the hopper (secret)'
    if x < 640 and y > 0: return 'the hall'
    if y < 0 and x < 625: return 'the returns room'
    if x < 700 and y < 0: return 'the returns room, its cabinet'
    if x > 2176: return 'the closet south of the shutter (secret)' if y < 0 else 'the night room' if x > 2330 else 'the closet north of the shutter (secret)'
    if y > 960: return 'the gallery' if x > 1728 else 'the canteen'
    if x > 1700: return 'the dispatch wing'
    return 'the kiln' if y < -64 else 'labelling' if y > 570 else 'the press hall'
SECRETS = ('the store behind the hopper (secret)', 'the closet south of the shutter (secret)', 'the closet north of the shutter (secret)', 'the returns room, its cabinet')

# --- his way: map17.zs MODE 1 / 20 (MtoWalkthrough, MtoWayOut), its own points, cut into legs; between the points where the script puts him down, on foot.
# A leg is one or more paths: from one to the next he goes through a door ------------------------------------------------------------------
back = lambda p: p + p[::-1][1:]
KILN = [(800, -256), (890, -140), (1240, -140), (1560, -180)]                  # GREEN's far side, round the tunnel, 103
LABEL = [(800, 768), (890, 890), (1240, 890), (1560, 840)]                     # BLUE's far side, round the gantry, 104
GAL = [(1888, 940), (1888, 2272), (1760, 2272)]
CAN = [(1760, 2272), (1568, 2272), (1400, 2700), (1190, 2860), (1190, 3040), (1190, 2860), (1360, 2840)]      # (round by block 25's west foot, where two boxes show from the opening)
START = 'the hall: RED into 101'
PRESS = 'the press hall: GREEN into 102'
FETCH = 'the hall and the press hall again: RED fetched'
K, L_, R = 'the kiln: RED into 103', 'labelling: RED into 104', 'the returns room: BLANK'
WING, GALL, CANT = 'the dispatch wing', 'the gallery', 'the canteen: BLUE'
BLUEBACK, WINGBACK = 'BLUE taken: out of the canteen, the gallery', 'the dispatch wing, BLUE in hand'
K2, T = 'the kiln again: BLUE into 103', 'the dispatch wing: the TEAL leaves'
BAY, NIGHT, VIO = 'the bay, the shutter up', 'the night room: VIOLET', 'the dispatch wing, VIOLET in hand'
KV, LV = 'the kiln with VIOLET', 'labelling with VIOLET'
RK, RL = 'round the ring: the kiln', 'round the ring: labelling'
LEGS = {
    START: [[(320, 80), (320, 120), (400, 120), (560, 120), (600, 180), (600, 432)]],
    PRESS: [[(600, 432), (800, 432), (1386, 420), (1540, 180)]],
    FETCH: [[(1540, 180), (1480, 432), (600, 432), (600, 200)], [(600, 200), (600, 432), (800, 432), (1540, 256)]],
    K: [back(KILN)], K2: [back(KILN)], KV: [back(KILN)], RK: [KILN],
    R: [[(600, 432), (368, 60), (368, -240), (220, -240), (590, -416), (176, -416), (368, -240), (368, 60)]],
    WING: [[(1480, 432), (1760, 432), (1888, 700), (1888, 940)]],
    GALL: [GAL], CANT: [CAN], BLUEBACK: [[(1360, 2840), (1500, 2600), (1568, 2272), (1760, 2272)], GAL[::-1]],
    WINGBACK: [[(1888, 940), (1888, 700), (1760, 432), (1480, 432)]],
    L_: [back(LABEL)], LV: [back(LABEL)], RL: [LABEL],
    T: [[(1480, 432), (1760, 432), (1800, 700), (1780, 870), (1790, 700), (1760, 160), (1780, 760), (1760, 432)]],
    BAY: [[(1760, 432), (1840, 230), (2120, 64)]],
    NIGHT: [[(2120, 64), (2528, 64), (2528, 330)]],
    VIO: [[(2528, 330), (2528, 64), (2120, 64), (1760, 432), (1480, 432)]],
}
PLAIN = False                                   # (set in route(): the package without the gallery; BLUE leans at (1800, 650))
WHO = {11: "RED's ambush", 41: "order 1's, the press hall", 13: "GREEN's ambush", 42: "order 2's", 12: "BLUE's ambush", 18: "a TEAL leaf's ambush", 15: "VIOLET's ambush", 49: "the ring's company"}
# the parts after steel door B: K before L (labelling is reached from the kiln), W before L (by BLUE), the rest as he likes. The wing's own company is met whenever he first comes in
PARTS = {'kiln': [K], 'returns': [R], 'BLUE': [WING, GALL, CANT, BLUEBACK, WINGBACK], 'labelling': [K2, L_], 'TEAL': [T]}
WALK = ('kiln', 'returns', 'BLUE', 'labelling', 'TEAL')
ORDERS = [o for o in itertools.permutations(WALK) if o.index('labelling') > max(o.index('kiln'), o.index('BLUE'))]
RINGS = {'kiln': [KV, RK], 'labelling': [LV, RL], 'both': [KV, LV, RK, RL]}     # (AjarRing.Closes: which stations the way out runs round by)
def legs(o=WALK, ring='kiln'):
    out = [w.TURN, START, PRESS, FETCH]
    for p in o: out += [n for n in PARTS[p] if not (PLAIN and n in (GALL, CANT, BLUEBACK))]
    return out + [BAY, NIGHT, VIO] + RINGS[ring]

DOORS = set(); PTS = {}; OPENS = {}
def route():
    global PLAIN
    PLAIN = not any(v['y'] > 1100 for v in g.V)
    for i, l in enumerate(g.L):                 # glass: he sees through it, but no shot and no hand goes through
        if any(str(g.SD[l[k]].get('texturemiddle', '')).startswith('AJGLAS') for k in ('sidefront', 'sideback') if l.get(k, -1) >= 0): g.LN[i] = g.LN[i][:6] + (True,) + g.LN[i][7:]
    if PLAIN: LEGS[WING] = [[(1480, 432), (1760, 432), (1840, 650)]]; LEGS[WINGBACK] = [LEGS[WING][0][::-1]]
    DOORS.update(i for i in range(len(g.SE)) if g.C[i] <= g.F[i])
    for n, paths in LEGS.items():
        if PLAIN and n in (GALL, CANT, BLUEBACK): continue
        o = PTS[n] = []; OPENS[n] = set()
        for ps in paths:
            a = 0
            for p, q in zip(ps, ps[1:]):
                d = math.dist(p, q); a = math.atan2(q[1] - p[1], q[0] - p[0]) if d else a; k = max(1, int(d // 32))
                for s, l in g.cross(p, q): OPENS[n] |= {l[4], l[5]} & DOORS
                for i in range(k + 1):
                    r = (p[0] + (q[0] - p[0]) * i / k, p[1] + (q[1] - p[1]) * i / k); o.append((r, a, g.F[g.sect(r)]))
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

# --- the STORES lever (map17.zs, AjarHopper.STORES): once, ten things down the line. Nothing on the way asks for it ---------------------------
STORES = dict(goods=(2049, 2046, 2048), monsters=(3001, 9, 3002, 3001))       # (and a medikit, a stimpack, a barrel)
# LEVER: '' not pulled; 'red' with RED in 101, nothing in 102 yet: the press kills the four asleep, the goods and the sergeant's shells stop before 102 in the
# press hall; 'none' before RED hangs: all ten stop before 101 in the hall, he fights the four there; 'late' with RED gone from 101 and nothing in it, before he goes to BLUE
LEVER = os.environ.get('LEVER', '')
LEVER_AT = {'red': PRESS, 'none': START, 'late': FETCH}
CUR = []
def monsters(sk):
    out = []
    for th in g.TH:
        am = th['type'] == 20030; k = th['arg1'] if am else th['type']
        if k not in HP or not th.get('skill%d' % sk): continue
        m = w.Mon(); m.k = k; m.x, m.y = th['x'], th['y']; m.p = area(m.x, m.y); m.cause = th['arg0'] if am else 0; m.after = th.get('arg2', 0) if am else 0; m.leg = None
        m.who = WHO[m.cause] + (', ' + m.p if m.cause in (42, 12, 18, 49) else '') if am else m.p; out.append(m)
    if LEVER in ('none', 'late'):
        for k in STORES['monsters']: m = w.Mon(); m.k = k; m.x = m.y = 0; m.p = 'the hall'; m.cause = -1; m.after = 0; m.leg = LEVER_AT[LEVER]; m.who = "the stores' four"; out.append(m)
    return out
COME = bool(int(os.environ.get('COME', 0)))
def meets(n, m):
    """an ambusher at its cause's leg; one that stands where it is first in sight within 1024 (not through glass)"""
    if m.leg: return n == m.leg
    if COME and m.p == 'the dispatch wing' and m.cause in (0, 42): return n == FETCH
    if m.cause == 11: return n == START
    if m.cause in (41, 13): return n == PRESS
    if m.cause == 42: return n == R if m.p == 'the returns room' else n in (WING, T)
    if m.cause == 12: return n == (WINGBACK if m.p == 'the dispatch wing' else BLUEBACK)
    if m.cause == 18: return n == T if m.p == 'the dispatch wing' else n in (L_, LV) and T in CUR[:CUR.index(n)]
    if m.cause == 15: return n == VIO
    if m.cause == 49: return n == (RK if m.p == 'the kiln' else RL)
    key = n, m.x, m.y
    if key not in w.MET: w.MET[key] = n in PTS and bool(look(n, m.x, m.y, g.F[g.sect((m.x, m.y))] + 40))
    return w.MET[key]
BESIDE = float(os.environ.get('BESIDE', 96))                                     # what lies this near to something he takes from the same leg he sees as he takes it (the launcher in the kiln, 50 from the
FAR = float(os.environ.get('FAR', 1e9))         # rocket he fetches; else seen only by turning his head). FAR=320: what no leg passes nearer than that, and in sight, is left lying
def things():
    out = []
    for th in g.TH:
        ty = th['type']
        if ty not in IT and ty != 8: continue
        x, y = th['x'], th['y']; at = area(x, y); v = {}
        if at not in SECRETS:
            for n in PTS:
                e = look(n, x, y, g.F[g.sect((x, y))] + 8)
                if e: v[n] = ('way' if (e[0] or e[1] <= 200) else 'aside', e[2], e[1])
        else: v = {'off: ' + at: ('way', 0, 0)}
        out.append((ty, x, y, at, v))
    for ty, x, y, at, v in out:
        for n, q in v.items():
            if q[0] == 'aside' and any(z[3] == at and z[4].get(n, 'x')[0] == 'way' and math.dist((x, y), z[1:3]) <= BESIDE for z in out): v[n] = ('way',) + q[1:]
        if v and min(q[2] for q in v.values()) > FAR: v.clear()
    return out
w.monsters, w.meets, w.SQN = monsters, meets, None
def sim(o=WALK, ring='kiln', aim=1.25, extra=(), more=(), less=None, **k):
    """`more`: the places off the way he goes into too, at the leg he can first do it"""
    global CUR
    own = legs(o, ring)
    for p in more:
        after = {SECRETS[0]: START, SECRETS[1]: BAY, SECRETS[2]: BAY, SECRETS[3]: R}[p]; own.insert(own.index(after) + 1, 'off: ' + p)
    CUR = own
    if LEVER: extra = tuple(extra) + tuple((LEVER_AT[LEVER], t) for t in STORES['goods'] + ((2008,) if LEVER == 'red' else ()))
    return w.sim(aim=aim, own=own, extra=extra, less=less, **k)
def edge(**k):
    a = .3
    while a < 4 and sim(aim=a, **k)[0] < .5: a += .01
    return a - .01
s4 = lambda c: '/'.join(str(c[k]) for k in KINDS)
def rank(aim=1.25, **k):
    """[(short, order, ring)], the most short first"""
    return sorted(((sim(o, r, aim, **k)[0], o, r) for o in ORDERS for r in RINGS), key=lambda t: -t[0])

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'sim'
    if what == 'extract': extract(sys.argv[2], sys.argv[3]); sys.exit()
    g.load(os.environ.get('TM', 'textmap')); route(); w.ITEMS = ITEMS = things()
    SK = int(os.environ.get('SKILL', 3)); AIM = float(os.environ.get('AIM', 1.25)); RING = os.environ.get('RING', 'kiln'); MORE = SECRETS if int(os.environ.get('MORE', 0)) else ()
    ST = tuple(map(int, os.environ.get('START', '0,50').split(','))); FIRST = os.environ.get('FIRST', 'full'); MS = monsters(SK)
    print('the plain package' if PLAIN else 'with the gallery and the canteen (classic)', '; lever:', LEVER or 'not pulled', '; first:', FIRST, '; come:', COME)
    def lie(p, way=None):
        c = Counter()
        for ty, x, y, a, v in ITEMS:
            on = any(q[0] == 'way' for q in v.values())
            if a == p and (way is None or on == way):
                if ty in AM: c[AM[ty][0]] += AM[ty][1]
                if ty == 8: c += Counter(sh=4, bu=10, ro=1, ce=20)
        return c
    def dead(ms):
        c = Counter()
        for m in ms:
            if m.k in DR: c[DR[m.k][0]] += DR[m.k][1]
        return c
    CUR = legs(); met = {id(m) for m in MS if any(meets(n, m) for n in CUR)}
    f = lambda s: f"{s[0]:.0f} {s[1] or ''} ends {s4(s[2])}"
    if what == 'table':
        T_ = Counter(); order_ = ['the hall', 'the press hall', 'the kiln', 'the returns room', 'the dispatch wing', 'the gallery', 'the canteen', 'labelling', 'the night room']; GUNS = (2001, 82, 2002, 2003, 2004, 8)
        for p in order_ + list(SECRETS):
            c = lie(p); ms = [m for m in MS if m.p == p and (id(m) in met or p in SECRETS)]; hp = sum(HP[m.k] for m in ms); d = dead(ms)
            heal = sum({2011: 10, 2012: 25, 2013: 100, 83: 200}.get(t[0], 0) for t in ITEMS if t[3] == p)
            print(f"{p:42} lies {s4(c):14} = {worth(c):3.0f} sh, dead {s4(d):10}; health {heal:3}; {len(ms):2} monsters {hp:5} = {hp / 70:3.0f} sh  {[IT[t[0]] for t in ITEMS if t[3] == p and t[0] in GUNS]} {dict(Counter(m.who for m in ms))}")
            if p in order_: T_ += c + d; T_['asks'] += hp; T_['n'] += len(ms); T_['heal'] += heal
        a = T_['asks']; print('on the way', s4(T_), f"= {worth(T_):.0f} sh; health {T_['heal']}; {T_['n']} monsters {a} = {a / 70:.0f} sh; with the pistol's 500 x{(worth(T_) * 70 + 500) / a:.2f}; shells and bullets alone x{(T_['sh'] * 70 + T_['bu'] * 10 + 500) / a:.2f}")
        print('not met on the walk:', [(NM[m.k], m.who, m.x, m.y) for m in MS if id(m) not in met])
    if what == 'items':
        for ty, x, y, at, v in sorted(ITEMS, key=lambda t: (t[3], t[0])):
            if ty in AM or ty == 8: print(at, IT[ty], (x, y), {n: (c, round(d)) for n, (c, i, d) in v.items()})
    if what == 'monsters':
        for sk in (1, 2, 3, 4): q = monsters(sk); print('skill', sk, len(q), sum(HP[m.k] for m in q))
        for who in dict.fromkeys(m.who for m in MS):
            q = [m for m in MS if m.who == who]; h = [m for m in q if id(m) in met]
            print(f"{who:44} {len(q):2} {sum(HP[m.k] for m in q):5}; met on the walk {len(h):2} {sum(HP[m.k] for m in h):5}  {dict(Counter(NM[m.k] for m in q))}", dict(Counter(next(n for n in legs() if meets(n, m)) for m in h)))
    if what == 'walk':
        o, r = WALK, RING
        if os.environ.get('ORDER', 'walk') != 'walk': _, o, r = rank(AIM)[{'worst': 0, 'best': -1}[os.environ['ORDER']]]
        print(' > '.join(o), '; ring:', r); sim(o, r, AIM, sk=SK, start=ST, first=FIRST, chat=True, more=MORE)
    if what == 'sim':
        for first in ('full', 'shells'):
            for st in ((0, 50), (50, 200)):
                q = [(a, sim(aim=a, first=first, start=st), rank(a, first=first, start=st)) for a in (1.0, 1.25, 1.6, 2.0)]
                print(f"{first:6} from {st[0]}/{st[1]}:", ' || '.join(f"{a}: {f(s)} (most of all orders {k[0][0]:.0f}, least {k[-1][0]:.0f})" for a, s, k in q), f'|| never short to {edge(first=first, start=st):.2f}')
        lo = min((edge(o=o, ring=r), o, r) for o in ORDERS for r in RINGS); print(f'in the worst order never short to {lo[0]:.2f}', lo[1:])
    if what == 'orders':
        for a in (1.25, 1.6, 2.0):
            q = rank(a); print(a, len(q), 'orders and rings, short in', sum(z >= .5 for z, *_ in q))
            for z, o, r in (q[0], q[-1]): print('  ', ' > '.join(o), '; ring', r, f(sim(o, r, a)))
    def row(n, **k): print(f"{n:78}", ' | '.join(f"{a}: {sim(aim=a, **k)[0]:.0f} ({min(z):.0f} to {max(z):.0f})" for a in (1.25, 1.6, 2.0) for z in ([q[0] for q in rank(a, **k)],)), f"| never short to {edge(**k):.2f}", flush=True)
    if what == 'lever':
        for LEVER, n in (('', 'the lever not pulled'), ('red', 'pulled with RED in 101: the four pressed, the goods before 102'), ('none', 'pulled before RED hangs: the queue in the hall, the four fought'), ('late', 'pulled as he fetches RED, 101 empty: the four fought then')): row(n)
        LEVER = ''
        for p in SECRETS: print(p, s4(lie(p))); row('and ' + p, more=(p,))
        row('and all four', more=SECRETS)
    if what == 'without':
        row('as it is')
        for n, gone in (('without the launcher and its two rockets in the kiln', lambda t: t[0] == 2003), ('without the super shotgun', lambda t: t[0] == 82), ('without the chaingun and its 50 bullets', lambda t: t[3] == 'the hall' and t[0] in (2002, 2048)),
                        ('without the plasma rifle', lambda t: t[0] == 2004), ("without the canteen's two boxes by block 25", lambda t: t[3] == 'the canteen' and t[0] == 2049), ("without the wing's cells and rockets at its far south end", lambda t: t[3] == 'the dispatch wing' and t[2] < -390)):
            w.ITEMS = [t for t in ITEMS if not gone(t)]; assert len(w.ITEMS) < len(ITEMS) or PLAIN; row(n)
        w.ITEMS = ITEMS
        row('with a box of shells more in the press hall by steel door B', extra=((FETCH, 2049),))
    if what == 'places':
        for nm, o, r in (("the walk's order", WALK, 'kiln'),) + tuple((f'the order most short at {a}',) + rank(a)[0][1:] for a in (1.6,)):
            for a in (1.25, 1.6):
                print(nm, a, ' > '.join(o), r)
                for n, came, cg, ft, G, h, s in sim(o, r, a)[3]:
                    if ft: hp = sum(HP[m.k] for m in ft); print(f"   {n:46} in {s4(Counter(came)):15} {'+'.join(sorted(cg)):12} = {worth(Counter({k: q for k, q in came.items() if k in cg})):3.0f} sh he can fire; there {s4(G):14}; asks {len(ft):2} {hp:5} = {hp * a / 70:3.0f} sh; out {s4(Counter(h)):15} short {s / 70:.0f}")
    if what == 'skills':
        for sk in (1, 2, 3, 4): print('skill', sk, {a: (round(sim(aim=a, sk=sk)[0]), round(rank(a, sk=sk)[0][0])) for a in (1.25, 1.6, 2.0)}, '(the walk\'s order, the most of all)')
