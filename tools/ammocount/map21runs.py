"""MAP21's fought runs (tools/fought.sh MAP21 50 <out>) read for the count, as map27runs.py reads MAP27's: python3 map21runs.py <out> [fights]
parse() is map29runs.py's. Per run and place (FoughtArea's names), in the order he first fights there: what he held at its first fight
(shells/bullets/rockets/cells), got, spent, deaths, what died and what he paid, what a second death took out unfought; then each death with what he
held, and when he picked up each gun. `fights`: fight by fight. The head of map21.py says the numbers."""
import re, sys, glob
from collections import Counter, OrderedDict
import map29runs as r
r.HP.update({'Arachnotron': 500, 'Cyberdemon': 4000, 'AjarLodger': 60})
f = lambda t: '/'.join(map(str, t))
def out(q):
    c = Counter()
    for z in re.findall(r'OUT\(([^)]*)\)', q['flags']): c += r.kinds(z)
    return c
paid = lambda sp: 70 * sp[0] + 10 * sp[1] + 100 * sp[2] + 22 * sp[3]
for p in sorted(glob.glob(sys.argv[1] + '/run*/log.txt')):
    rows, rest = r.parse(p); print('=====', p, len(rows), 'fights'); ar = OrderedDict()
    for q in rows: ar.setdefault(q['area'], []).append(q)
    if sys.argv[2:] == ['fights']:
        for q in rows: print(f"{q['n']:3} {q['at']:6} {q['place']} | in {f(q['prev'][i] + q['gain'][i] for i in range(4))} spent {f(q['sp'])} out {f(q['still'])} | {dict(q['k'])} ({q['others']} by others) | {q['flags'][:140]}")
    for a, rs in ar.items():
        s = rs[0]; sp = [sum(q['sp'][i] for q in rs) for i in range(4)]; k = sum((q['k'] for q in rs), Counter()); o = sum((out(q) for q in rs), Counter())
        print(f"{a:46} {len(rs)}f d{sum('DIED' in q['flags'] for q in rs)} dry{sum('DRY' in q['flags'] for q in rs)}  in {f(s['prev'][i] + s['gain'][i] for i in range(4)):14} got {f(sum(q['gain'][i] for q in rs) for i in range(4)):14} "
              f"spent {f(sp):14} killed {r.hp(k)} ({sum(q['others'] for q in rs)} by others) for {paid(sp)} {dict(k)}  out {r.hp(o)} {dict(o)}")
    k = sum((q['k'] for q in rows), Counter()); o = sum((out(q) for q in rows), Counter()); s = [q for q in rows if q['k'] and not q['others'] and not out(q)]
    print('in all killed', sum(k.values()), r.hp(k), 'taken out', sum(o.values()), r.hp(o), 'got', f(sum(q['gain'][i] for q in rows) for i in range(4)), 'spent', f(sum(q['sp'][i] for q in rows) for i in range(4)),
          '; where nobody else killed he paid', sum(paid(q['sp']) for q in s), 'for', r.hp(sum((q['k'] for q in s), Counter())))
    for q in rows:
        if 'DIED' in q['flags']: print('   died:', q['area'], 'with', f(q['still']), q['flags'][:110])
        for z, at in q['pick']:
            if re.search('launcher|plasma|chaingun|super|backpack|shotgun!', z, re.I) and 'shotgun!' not in z: print('   ', z, at, 'before', q['place'])
