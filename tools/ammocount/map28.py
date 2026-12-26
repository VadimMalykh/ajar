"""MAP28's ammunition against its monsters, as MAP29's, MAP27's and MAP22's (map29.py's geometry, imported): python3 map28.py <what>
  extract <ajar.pk3> <textmap>   TEXTMAP out of the package's maps/MAP28.wad; the rest reads it from TM=<path>
  table      each place of the way in its order: what lies there, what its dead leave, what it asks, by skill
  items      every pick-up: which visit passes it, seen before him, aside, out of his reach, or in a secret
  monsters   every company; the numbers by skill; how near his way comes to those that stand
  walk       the way reckoned place by place (AIM=1.25, SKILL=3, ORDER=walk|green|violet, START=sh,bu,ro,ce, HALL=1 the start's hall gone round,
             ASIDE=1, SECRETS=1, STAND=1, FIRST=ro|full)
  sim        short by, at the aims 1, 1.25, 1.6, 2: the orders, what lies aside, the secrets, the other ways of going it; the skills
  places     what he holds coming into the places the fought walk loses
  start      short by, for one who brings 50 shells, 200 bullets and 0, 20 or 50 rockets
  edge       the worst aim with which he is never short
  mend       the level as it is; with the five things of the second of PLAN.md's two options (the plasma rifle and its cells), which lay in it from 2026-12-25 to
             12-26; without the box of shells laid for the arrival (task map28-night-company, 2026-12-25); and without that and the four, as it was counted first
  needs      the last part's model (tools/puzzle28.py, tools/ mounted at /tools): which of its three fights a way out must meet
NOW's coordinates throughout: AFTER is 4096 south, THEN (the 13th) 4096 north, the 15th 8192 north (map_return.py).
A shell is 70 of health, a bullet 10, a rocket 100, a cell 22 (budget.py)."""
import sys, os, math, zipfile, struct
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map29 as g

HP = dict(g.HP); HP.update({68: 500, 20005: 60})
NM = dict(g.NM); NM.update({68: 'arachnotron', 3006: 'lost soul', 20005: 'lodger'})
AM = dict(g.AM); AM.update({17: ('ce', 100), 2004: ('ce', 40)})
IT = dict(g.IT); IT.update({17: 'cells 100', 2004: 'PLASMA+40'})
DR, D = g.DR, dict(sh=70, bu=10, ro=100, ce=22)
KINDS = ('sh', 'bu', 'ro', 'ce')                  # (cells are counted since the rifle lies AFTER, on his way before any of them; until 2026-12-25 the level had none, and worth() left them out)
GUN = {2001: 'sh', 82: 'sh', 2002: 'bu', 2003: 'ro', 2004: 'ce'}
A, N, T, S = -4096, 0, 4096, 8192
TIME = {A: 'AFTER', N: 'NOW', T: 'THEN', S: 'the 15th'}
s4 = lambda c: '/'.join(str(c.get(k, 0)) for k in KINDS)
worth = lambda c: sum(D[k] * c.get(k, 0) for k in KINDS) / 70

def extract(pk3, out):
    d = zipfile.ZipFile(pk3).read('maps/MAP28.wad'); n, o = struct.unpack('<ii', d[4:12])
    for i in range(n):
        p, s, nm = struct.unpack('<ii8s', d[o + 16 * i:o + 16 * i + 16])
        if nm.rstrip(b'\0') == b'TEXTMAP': open(out, 'wb').write(d[p:p + s])
def when(y): return A if y < 600 else N if y < 4900 else T if y < 9100 else S

# --- his way: map28test.zs Whole and Hill, map28depottest.zs Walk, StoreWalk and LastWalk (MODE 3, and the fought MODE 54),
# their own points, cut into visits; each visit a list of legs (time, points), a door between two legs --------------------------
HL = lambda *p: [(x - 128, y + 3584) for x, y in p]              # the machine hall's local points
S5 = lambda *p: [(x + 5376, y + 1728) for x, y in p]             # MAP05's station
TH3 = lambda *p: [(x + 4224, y + 832) for x, y in p]             # MAP03's foyer and the property store
D2, D4, D5 = 1984, 2240, 2368                                     # the bus's doors 2, 4, 5 (map28depottest.zs D2X, D4X, D5X)
UP = [(2520, 1296), (2560, 1380), (2560, 1456), (2660, 1472), (2760, 1500), (2816, 1570)]      # the night room's west end to the winder
OFFICE = UP + [(2760, 1500), (2900, 1520)]                        # and out by GREEN's far side
STRIP = [(D4, 1700), (D5, 1700)]
FOYER = TH3((128, 1980), (128, 1730), (128, 1640), (128, 1350), (-224, 1350), (-224, 1100))
STATION = S5((352, 20), (384, 90), (256, 90), (256, 40))
VISITS = {
    'AFTER, the machine hall: the start': [(A, [(-160, 3968)] + HL((30, 304), (210, 304), (300, 230), (512, 230), (512, 300)))],
    'the 15th, the hall: the cast let go': [(S, HL((512, 290), (590, 186), (800, 300), (900, 736)) + [(1040, 4300), (1240, 4408), (1040, 4300)] + HL((900, 736), (700, 560), (700, 200), (440, 200),
        (150, 300), (150, 480), (256, 700), (256, 560), (150, 300), (512, 290), (984, 192), (800, 450), (400, 560), (256, 720))), (S, [(1280, 4130), (1280, 4250), (1330, 4352), (1600, 4352)])],
    # (its own stop: the four of the arrival come here about a second after him, before anything that lies further on)
    "THEN, the check frame's room: the arrival": [(T, [(1600, 4352), (1420, 4352)])],
    'THEN, the post, the hall, the way out': [(T, [(1420, 4352), (1220, 4408), (1280, 4530), (1140, 4408), (1140, 4272), (1280, 4530), (1100, 4272)] + HL((900, 736), (600, 620), (256, 600),
        (40, 192), (512, 236), (200, 384)) + [(-170, 3968), (-300, 3968), (-300, 3720), (-256, 3330)])],
    "the transit house, PORTERS' bay": [(T, [(-256, 3312), (-256, 3240), (-96, 3152), (-96, 3072), (-96, 3152)]), (N, [(-80, 3152), (-120, 3152), (-256, 2990)])],
    'NOW, the knoll and the footbridge': [(N, [(-256, 2990), (-256, 2880), (160, 2680), (160, 2376), (64, 2336)])],
    'THEN, the hillside and the ravine': [(T, [(72, 2336), (100, 2180), (130, 2200), (-450, 2200), (-976, 2360), (-976, 2432), (-700, 2440), (-300, 2470), (60, 2490), (300, 2496), (1020, 2496)])],
    'THEN, the low road and the hoist': [(T, [(1020, 2496), (1120, 2480), (1120, 3150), (1000, 3100), (920, 3072)])],
    'NOW, the goods cellar': [(N, [(920, 3072), (1000, 3060), (1000, 3240), (960, 3290), (912, 3220), (912, 3072)])],
    'THEN, the back lane': [(T, [(912, 3072), (912, 3170), (992, 3170), (992, 3400), (1120, 3410), (1120, 3504), (1300, 3520), (1530, 3520), (2200, 3456), (2234, 3376)])],
    'NOW, the back lane and the ruin': [(N, [(2234, 3376), (2000, 3324), (1900, 3264), (1900, 3174), (2000, 3124), (1990, 2984), (1888, 2936)])],
    'THEN, the shop and the leaf store': [(T, [(1888, 2900), (1740, 2960), (1760, 3136), (1740, 2960), (1888, 2936)]), (T, [(2088, 2900), (2064, 3100), (2064, 3192), (2064, 3136), (1990, 3136), (1888, 2936), (1990, 3136),
        (2088, 3136), (2096, 2960), (2096, 3136), (1990, 3136), (1888, 2936)])],
    'THEN, the yard, the lane, the square (nobody yet)': [(T, [(2176, 2290), (2272, 2474), (2272, 2688), (2432, 2688), (2272, 2474), (2640, 2424), (2640, 2124), (2700, 2000), (1580, 2000), (2700, 2000), (2700, 1700),
        (D2, 1700), (D5, 1700), (2500, 1640), (2576, 1545), (2496, 1700), (D4, 1700)])],
    'THEN, the night room and the line office': [(T, OFFICE)],
    'THEN, the square: VIOLET taken': [(T, STRIP)],
    'THEN, the station, VIOLET hung': [(T, STATION)],
    'THEN, the property store, GREEN left in its frame': [(T, FOYER[:2])],
    'THEN, the property store and the theatre: GREEN taken': [(T, FOYER)],
    'THEN, the station: the swap': [(T, STATION)],
}
AFT, CAST, COME, HOUSE, KNOLL, CELL, LANE, RUIN, SHOP, YARD, OFF, SQ, ST1, STORE, TH, ST2 = (next(v for v in VISITS if v.startswith(p)) for p in (
    'AFTER', 'the 15th', 'THEN, the check', 'the transit', 'NOW, the knoll', 'NOW, the goods', 'THEN, the back', 'NOW, the back', 'THEN, the shop', 'THEN, the yard', 'THEN, the night', 'THEN, the square', 'THEN, the station, V',
    'THEN, the property store, ', 'THEN, the property store and', 'THEN, the station: '))
HEAD = list(VISITS)[:list(VISITS).index(OFF)]
# the last part's three fights, by the order he goes it in (`needs`: every one of these is a way out). walk: MODE 3's, all three. green: GREEN first, by LINE 2 to the
# station, round the clock, VIOLET last: no third fight. violet: a look into the store out of the office at once, GREEN left hanging for good, VIOLET through the theatre: no
# second fight (NOTFOUGHT)
ORDERS = {'walk': HEAD + [OFF, SQ, ST1, OFF, TH, ST2, OFF], 'green': HEAD + [OFF, TH, ST1, OFF, SQ, ST1, OFF], 'violet': HEAD + [OFF, STORE, OFF, SQ, ST1, OFF, ST2, TH, OFF]}

PTS = {}
def route():
    for n, legs in VISITS.items():
        o = PTS[n] = []; a = 0
        for t, ps in legs:
            for p, q in zip(ps, ps[1:]):
                d = math.dist(p, q); a = math.atan2(q[1] - p[1], q[0] - p[0]) if d else a; k = max(1, int(d // 32))
                for i in range(k):
                    r = (p[0] + (q[0] - p[0]) * i / k, p[1] + (q[1] - p[1]) * i / k + t); o.append((r, a, g.F[g.sect(r)]))
            r = (ps[-1][0], ps[-1][1] + t); o.append((r, a, g.F[g.sect(r)]))
def look(n, x, y, zq, reach=1024):
    """from visit n: [seen before him (within 45 degrees), the least distance at which it is seen, when, the floor he stands on then], or None"""
    e = None
    for i, (p, a, f) in enumerate(PTS[n]):
        d = math.dist(p, (x, y))
        if d > reach or not g.sees(p, f + 41, (x, y), zq): continue
        t = abs((math.atan2(y - p[1], x - p[0]) - a + math.pi) % (2 * math.pi) - math.pi) if d > 1 else 0
        e = e or [False, 1e9, i, f]; e[0] = e[0] or t < math.radians(45)
        if d < e[1]: e[1:] = [d, i, f]
    return e

# --- the monsters -----------------------------------------------------------------------------------------------------------
CO = ("AFTER's twenty", "the 15th's cast", 'the transit house', 'the knoll and the bridge', 'the goods cellar', "the den's, the back lane", "the den's, the halt", 'the ruin', 'the lodger',
      "the second company, about F", "VIOLET's fight", "GREEN's fight", "the swap's fight", "the arrival on the 13th")
ARRIVAL = 2996 * 16 + 1                           # map_return.py: the four that come after him through the check frame (cause 63 too, on their own long cause)
def company(th):
    if th['type'] == 20030 and th['arg0'] == 63 and th.get('arg4') == ARRIVAL: return CO[13]
    if th['type'] == 20030: return CO[{14: 9, 15: 10, 13: 11, 63: 12}[th['arg0']]]
    x, y = th['x'], th['y']; t = when(y)
    if t == A: return CO[0]
    if t == S: return CO[1]
    assert t == N, th
    if x < 600: return CO[2] if y > 2952 else CO[3]
    if x < 1100: return CO[4]
    if th['type'] == 20005: return CO[8]
    return CO[7] if y < 3220 else CO[5] if x < 2300 else CO[6]
# where each is paid for. The three that come through an open leaf at him THEN, as the fought runs show (PORTERS' bay as soon as the clock is stopped, FITTERS, F while the
# clocked door hangs in it); STAND: each where it stands, NOW
MEET = dict(zip(CO, (AFT, CAST, HOUSE, HOUSE, CELL, LANE, LANE, LANE, RUIN, SHOP, SQ, TH, ST2, COME)))
NOTFOUGHT = {'walk': (), 'green': (CO[12],), 'violet': (CO[11],)}
STAND = dict(MEET, **{CO[3]: KNOLL, CO[5]: RUIN, CO[6]: RUIN, CO[7]: RUIN})
def monsters(sk):
    c = {k: [] for k in CO}
    for th in g.TH:
        k = th['arg1'] if th['type'] == 20030 else th['type']
        if k in HP and th.get('skill%d' % sk) and th.get('single', True): c[company(th)].append(k)
    return c
hp = lambda ms: sum(HP[k] for k in ms)
def dead(ms):
    c = Counter()
    for k in ms:
        if k in DR: c[DR[k][0]] += DR[k][1]
    return c

# --- the pick-ups -----------------------------------------------------------------------------------------------------------
# the five things laid for a pistol start on 2026-12-25 and out of the map again on 12-26 (PLAN.md, "MAP28: the plasma rifle and its cells, as built"): kind, NOW's x and y, time
BUILT = {(2004, 168, 3864, A), (17, 224, 3784, A), (2049, 312, 3816, A), (17, -280, 3360, T), (17, -232, 3360, T)}
BOX = (2049, 1472, 4414, T)                       # the box of shells for the arrival, in the check frame's room (map_return.py, ARRIVAL_SHELLS)
ASIDE_FOR = 320                                   # MAP29's and MAP22's
SECRET = {"the porters' store in the cave": (T, -896, 2608, -672, 2800), 'the night shelter': (T, 2560, 2912, 2816, 3136)}
def things():
    """(kind, x, y, time, class, {visit: when}, look) of each: `way` seen before him within 1024 or passed within 200 in sight; `aside` seen only by turning his head, or not
    at all; `ravine`: at the ravine's foot NOW, 120 under him; `secret`"""
    out = []
    for th in g.TH:
        ty = th['type']
        if ty not in IT and ty != 8 or not th.get('skill%d' % SK) or not th.get('single', True): continue
        x, y = th['x'], th['y']; t = when(y); z = g.F[g.sect((x, y))]; v = {n: e for n in VISITS if any(q == t for q, _ in VISITS[n]) for e in (look(n, x, y, z + 8),) if e}
        w = {n: e for n, e in v.items() if e[0] or e[1] <= 200}
        sc = [n for n, (q, a, b, c, d) in SECRET.items() if q == t and a <= x <= c and b <= y - t <= d]
        cl = 'secret' if sc else 'ravine' if t == N and x < 800 and y < 2600 and z < -100 else 'way' if w else 'aside'
        near = {n: e[2] for n, e in w.items() if e[1] <= ASIDE_FOR} or {n: e[2] for n, e in w.items()} or {n: e[2] for n, e in v.items()}
        out.append((ty, x, y - t, t, cl, near, v))
    return out
# where what is not on the way is taken, when he does go for it
ELSE = {'the porters\' store in the cave': 'THEN, the hillside and the ravine', 'the night shelter': LANE}
def off_at(ty, x, y, t, v):
    if t == A: return AFT
    for n, (q, a, b, c, d) in SECRET.items():
        if q == t and a <= x <= c and b <= y <= d: return ELSE[n]
    if t == N and x < 800: return KNOLL
    if v: return min(v, key=lambda n: v[n][1])
    return TH if x > 3280 and x < 5000 else ST1 if x > 5000 else RUIN if t == N else LANE

# --- the way reckoned --------------------------------------------------------------------------------------------------------
def sim(aim=1.25, sk=3, name='walk', start=(0, 50, 0, 0), hall=False, aside=False, secrets=False, stand=False, first='ro', extra=(), less=(), skip=(), drops=True, chat=False, own=None, built=False, box=True):
    """map27.py's: he goes the visits in order; in each he takes half of what he passes before the fight, the rest and what the dead leave after half of it; he pays `aim` of
    damage for a point of health: rockets (with the launcher) at what has 300 of health or more, then shells, then bullets (first='full': what he has most of for its limit).
    50/200/50/300, twice with a backpack; cells only with a plasma rifle, as rockets, and what is left of them last. `hall`: the start's hall gone round. `extra`: (visit or visits, kind) laid at its far end. `less`: (company, kind) left out. `skip`: companies he runs past. `built`: with BUILT (`mend` lays them); `box`: False, without BOX. Short: the health left unpaid, in shells."""
    fac = {1: 1.5, 2: 1.25}.get(sk, 1); comp = {k: list(v) for k, v in monsters(sk).items()}
    for c, k in less: comp[c].remove(k)
    items = []
    for ty, x, y, t, cl, near, v in ITEMS:
        if ty not in AM and ty != 8 or not built and (ty, x, y, t) in BUILT or not box and (ty, x, y, t) == BOX: continue
        if cl == 'way': items.append((ty, near))
        elif cl == 'secret' and secrets or cl in ('aside', 'ravine') and aside or cl == 'aside' and hall and t == A: items.append((ty, {off_at(ty, x, y, t, v): 0}))
    items += [(ty, {n: 1e9 for n in ([ns] if isinstance(ns, str) else ns)}) for ns, ty in extra]
    vs = own or ORDERS[name]; meet = STAND if stand else MEET; left = list(range(len(items))); have = dict(zip(KINDS, tuple(start) + (0,) * (4 - len(start)))); caps = dict(sh=50, bu=200, ro=50, ce=300)
    guns = {'bu'} | {k for k in KINDS if have[k]}; done = set(skip) | set(NOTFOUGHT[name]); out = []; waste = Counter()
    def take(i, G):
        ty = items[i][0]
        if ty == 8:
            for k in KINDS: caps[k] = dict(sh=100, bu=400, ro=100, ce=600)[k]
            q = dict(sh=4, bu=10, ro=1, ce=20)
        else: q = {AM[ty][0]: AM[ty][1]}
        if ty in GUN: guns.add(GUN[ty])
        elif ty != 8 and all(have[k] >= caps[k] for k in q): return False
        for k, n in q.items():
            n = int(n * fac); u = min(n, caps[k] - have[k]); have[k] += u; G[k] += u; waste[k] += n - u
        return True
    def spend(need, heavy, G2):
        if first == 'full':
            while need > .01:
                use = [k for k in KINDS if k in guns and have[k] > 0 and (k not in ('ro',) or heavy > 0)]
                if not use: break
                k = max(use, key=lambda k: have[k] / caps[k]); n = min(dict(sh=1, bu=7, ro=1, ce=3)[k], have[k]); have[k] -= n; G2[k] += n; need -= n * D[k]
                if k == 'ro': heavy -= 100
            return max(0, need), heavy
        for k, big in (('ro', True), ('ce', True), ('sh', False), ('bu', False), ('ce', False)):
            if k not in guns: continue
            u = min(have[k], int(max(0, min(need, heavy) if big else need) / D[k] + .99)); have[k] -= u; G2[k] += u; need -= u * D[k]
            if big: heavy -= u * D[k]
        return max(0, need), heavy
    for n in vs:
        cs = [c for c in CO if meet[c] == n and c not in done]; done |= set(cs); fight = [k for c in cs for k in comp[c]]
        here = sorted((i for i in left if n in items[i][1]), key=lambda i: items[i][1][n]); came = dict(have); G = Counter(); G2 = Counter()
        need = hp(fight) * aim; heavy = sum(HP[k] for k in fight if HP[k] >= 300) * aim; dr = dead(fight) if drops else {}
        for part in (0, 1):
            for i in here[:(len(here) + 1) // 2] if not part else list(here):
                if take(i, G): left.remove(i); here.remove(i)
            if part:
                for k, q in dr.items():
                    u = min(int(q * fac), caps[k] - have[k]); have[k] += u; G[k] += u; waste[k] += int(q * fac) - u
                if 9 in fight: guns.add('sh')
                need, heavy = spend(need, heavy, G2)
            else: rest, h2 = spend(need / 2, heavy / 2, G2); need = need / 2 + rest; heavy = heavy / 2 + max(0, h2)
        for i in list(here):
            if take(i, G): left.remove(i)
        out.append((n, came, fight, G, G2, dict(have), need if need > 1 else 0, cs))
    lie = Counter()
    for i in left:
        if items[i][0] in AM: lie[AM[items[i][0]][0]] += AM[items[i][0]][1]
    if chat:
        for n, came, ft, G, G2, h, s, cs in out:
            print(f"  {n:54} in {s4(came):13} got {s4(G):13} asks {len(ft):2}: {hp(ft):5} = {hp(ft) * aim / 70:4.0f} sh, spent {s4(G2):12} out {s4(h):13} short {s / 70:3.0f}  {'; '.join(cs)}")
        print('  got', s4(sum((r[3] for r in out), Counter())), 'over his limit', s4(waste), 'left lying', s4(lie), 'asked', sum(hp(r[2]) for r in out), 'of', sum(len(r[2]) for r in out), 'short', round(sum(r[6] for r in out) / 70))
    return sum(r[6] for r in out) / 70, [(r[0], round(r[6] / 70)) for r in out if r[6] > 35], have, out
def edge(**k):
    a = .3
    while a < 4 and sim(aim=a, **k)[0] < .5: a += .01
    return a - .01

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'sim'
    if what == 'extract': extract(sys.argv[2], sys.argv[3]); sys.exit()
    if what == 'needs':
        sys.path.insert(0, '/tools'); from collections import deque; import puzzle28 as pz
        lp = pz.LastPart(); names = {'V': "VIOLET's (door 4)", 'G': "GREEN's (the theatre)", 'S': "the swap's (the station)"}
        s0 = (lp.start, ''); seen = {s0: None}; q = deque([s0]); ends = {}
        while q:
            st, f = u = q.popleft()
            if lp.goal(st): ends.setdefault(f, u); continue
            for w, nx in lp.moves(st):
                h = f; got = lambda i, a: st[i] == a and nx[i] == 'hand'
                if got(2, 'door4'): h += 'V'
                if got(3, 'f132'): h += 'G'
                if got(2, 'f131'): h += 'S'
                h = ''.join(dict.fromkeys(h)); v = (nx, h)
                if v not in seen: seen[v] = (u, w); q.append(v)
        for f, u in sorted(ends.items(), key=lambda t: len(t[0])):
            way = []
            while seen[u]: u, w = seen[u]; way.append(w[1])
            print(f'{len(way)} moves; the fights in the order', ', '.join(names[k] for k in f)); print('   ' + '; '.join(way[::-1]))
        sys.exit()
    SK = int(os.environ.get('SKILL', 3)); AIM = float(os.environ.get('AIM', 1.25)); env = lambda n: bool(int(os.environ.get(n, 0)))
    ST = (tuple(map(int, os.environ.get('START', '0,50').split(','))) + (0, 0, 0))[:4]
    g.load(os.environ.get('TM', 'textmap')); route(); ITEMS = things()
    if what == 'items':
        for ty, x, y, t, cl, near, v in sorted(ITEMS, key=lambda i: (i[4], i[3], i[0])):
            print(f"{cl:6} {TIME[t]:8} {IT.get(ty, ty):12} ({x:.0f}, {y:.0f})", '; '.join(f"{n}{'*' if n in near else ''} {e[1]:.0f}{' before him' if e[0] else ''}" for n, e in v.items()))
    if what == 'monsters':
        for sk in (1, 2, 3, 4): c = monsters(sk); print('skill', sk, sum(map(len, c.values())), sum(map(hp, c.values())), {k: (len(v), hp(v)) for k, v in c.items()})
        for k, v in monsters(SK).items(): print(f"{k:28} {len(v):3} {hp(v):5} = {hp(v) / 70:3.0f} sh, leave {s4(dead(v))}; paid for at: {MEET[k]}", dict(Counter(NM[a] for a in v)))
        for th in g.TH:
            if th['type'] in HP and th.get('skill%d' % SK) and when(th['y']) == N:
                r = {n: round(e[1]) for n in VISITS for e in (look(n, th['x'], th['y'], g.F[g.sect((th['x'], th['y']))] + th.get('height', 0) + 40),) if e}; print('  ', company(th), NM[th['type']], (round(th['x']), round(th['y'])), 'ambush' if th.get('ambush') else '', r)
    if what == 'table':
        for sk in (3, 4, 2, 1):
            c = monsters(sk); tot = Counter(); print('skill', sk)
            for n in VISITS:
                G = Counter(); heal = 0; wp = []
                for ty, x, y, t, cl, near, v in ITEMS:
                    if cl != 'way' or min(near, key=list(VISITS).index) != n: continue
                    if ty in AM: G[AM[ty][0]] += AM[ty][1]
                    heal += {2011: 10, 2012: 25}.get(ty, 0); wp += [IT.get(ty, 'BACKPACK')] if ty in GUN or ty in (8, 83, 2018) else []
                ms = [k for q in CO if MEET[q] == n for k in c[q]]; dr = dead(ms)
                print(f"{n:54} lies {s4(G):13} dead {dr['sh']}/{dr['bu']} = {worth(G) + worth(dr):3.0f} sh; health {heal} {wp}; asks {len(ms)}: {hp(ms)} = {hp(ms) / 70:.0f} sh, at 1.25 {hp(ms) / 56:.0f} {dict(Counter(NM[a] for a in ms))}")
                tot['gives'] += 70 * (worth(G) + worth(dr)); tot['asks'] += hp(ms); tot['monsters'] += len(ms); tot.update({'lies ' + k: v for k, v in G.items()}); tot.update({'dead ' + k: v for k, v in dr.items()}); tot['health'] += heal
            print('  in all', {k: round(v) for k, v in tot.items()}, f"with the pistol's 500: x{(tot['gives'] + 500) / tot['asks']:.2f}")
        for cl in ('aside', 'ravine', 'secret'):
            print(cl, [(TIME[t], IT.get(ty, 'BACKPACK'), (round(x), round(y))) for ty, x, y, t, c_, near, v in ITEMS if c_ == cl])
    kw = dict(name=os.environ.get('ORDER', 'walk'), start=ST, hall=env('HALL'), aside=env('ASIDE'), secrets=env('SECRETS'), stand=env('STAND'), first=os.environ.get('FIRST', 'ro'))
    if what == 'walk': sim(AIM, SK, chat=True, **kw)
    def show(n, **k):
        r = [sim(a, k.get('sk', SK), **{'start': ST, **{q: v for q, v in k.items() if q != 'sk'}}) for a in (1.0, 1.25, 1.6, 2.0)]
        print(f"{n:58} {' / '.join('%3.0f' % x[0] for x in r)}   at 1.25 {[(a.split(': ')[0], b) for a, b in r[1][1]]}, ends {s4(r[1][2])}   at 1.6 {[(a.split(': ')[0], b) for a, b in r[2][1]]}")
    if what == 'sim':
        for o in ORDERS:
            show(f'{o}: the way only', name=o); show(f"{o}: and the start's hall gone round", name=o, hall=True); show(f'{o}: and what lies aside', name=o, aside=True); show(f'{o}: and the two secrets', name=o, aside=True, secrets=True)
            show(f'{o}: each met where it stands', name=o, stand=True); show(f'{o}: what he has most of first', name=o, first='full'); show(f'{o}: no drops', name=o, drops=False)
        show('walk: he runs from the cast', skip=(CO[1],)); show('walk: the second company left NOW', skip=(CO[9],)); show('walk: both', skip=(CO[1], CO[9]))
        for sk in (4, 2, 1):
            for o in ORDERS: show(f'skill {sk}, {o}: the way only', sk=sk, name=o); show(f"skill {sk}, {o}: the start's hall gone round", sk=sk, name=o, hall=True)
    if what == 'places':
        for o in ORDERS:
            for a in (1.25, 1.6):
                for n, came, ft, G, G2, h, s, cs in sim(a, SK, name=o)[3]:
                    if ft: print(f"{o:5} {a} {n:54} in {s4(came):10} = {worth(came):3.0f} sh; there {s4(G):9}; asks {hp(ft) * a / 70:3.0f}; out {s4(h):10} short {s / 70:.0f}")
    if what == 'start':
        for o in ORDERS:
            for a in (1.25, 1.6):
                for ro in (0, 20, 50): print(o, a, f'brings 50 shells, 200 bullets, {ro} rockets: short', round(sim(a, SK, o, (50, 200, ro))[0]), sim(a, SK, o, (50, 200, ro))[1])
    if what == 'edge':
        for o in ORDERS: print(o, f"never short up to {edge(name=o):.2f}; with what lies aside {edge(name=o, aside=True):.2f}; with the secrets {edge(name=o, aside=True, secrets=True):.2f}")
    if what == 'mend':
        AT = {(ty, x, y, t) for ty, x, y, t, *_ in ITEMS}; assert BOX in AT and not BUILT & AT, 'the box is not where BOX says, or the five things lie in this TEXTMAP'
        g.TH += [{'type': ty, 'x': x, 'y': y + t, f'skill{SK}': True} for ty, x, y, t in BUILT]; ITEMS = things()
        for n, b, bx, no in (('as it is', False, True, ()), ('with the five things', True, True, ()), ("without the arrival's box", False, False, ()), ('without the arrival and its box', False, False, (CO[13],))):
            f = lambda aim=1.25, sk=SK, o='walk', **k: sim(aim, sk, o, ST, built=b, box=bx, skip=no, **k)
            print(f"{n:34}", ' | '.join(f"{o} {' '.join('%3.0f' % f(a, o=o)[0] for a in (1.25, 1.6))} never to {edge(name=o, built=b, box=bx, skip=no):.2f}" for o in ORDERS))
            for a in (1.25, 1.6): print(f'      {a} walk:', [(q.split(': ')[0], c) for q, c in f(a)[1]], 'ends', s4(f(a)[2]))
            print('      each met where it stands', round(f(stand=True)[0]), '; what he has most of first', round(f(first='full')[0]), "; the start's hall gone round, 1.6", round(f(1.6, hall=True)[0]))
            for sk in (1, 2, 4): print(f'      skill {sk}:', ' | '.join(f"{o} {' '.join('%3.0f' % f(a, sk, o)[0] for a in (1.25, 1.6))}" for o in ORDERS))
