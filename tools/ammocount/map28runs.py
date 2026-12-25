"""MAP28's fought runs (tools/fought.sh MAP28 54 <out>) read for the count: python3 map28runs.py <out>. parse() is map29runs.py's. Per run and part of
the walk (Map28Fought.Area's names): what he held at its first fight (shells/bullets/rockets), got, spent, deaths, fights with nothing left, what died and what
he paid, what a second death took out unfought; then each death with what he held, and his aim where nobody else killed. The head of map28.py says the numbers."""
import re, sys, glob, os
from collections import Counter, OrderedDict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map29runs as r
r.HP.update({'Arachnotron': 500, 'AjarLodger': 60})
paid = lambda s: 70 * s[0] + 10 * s[1] + 100 * s[2]
f = lambda t: '/'.join(map(str, t))
for p in sorted(glob.glob(sys.argv[1] + '/run*/log.txt')):
    rows, rest = r.parse(p); print('=====', p, len(rows), 'fights'); ar = OrderedDict()
    for q in rows:
        q['out'] = sum((r.kinds(z) for z in re.findall(r'OUT\(([^)]*)\)', q['flags'])), Counter()); ar.setdefault(q['area'], []).append(q)
    for a, rs in ar.items():
        sp = [sum(q['sp'][i] for q in rs) for i in range(3)]; k = sum((q['k'] for q in rs), Counter()); o = sum((q['out'] for q in rs), Counter())
        print(f"{a:36} {len(rs):2}f d{sum('DIED' in q['flags'] for q in rs)} n{sum('NOTHING' in q['flags'] for q in rs)}  in {f(rs[0]['prev'][i] + rs[0]['gain'][i] for i in range(3)):9} got {f(sum(q['gain'][i] for q in rs) for i in range(3)):9} "
              f"spent {f(sp):9} = {paid(sp):4}, left {f(rs[-1]['still'][:3]):9} killed {sum(k.values())} of {r.hp(k)} ({sum(q['others'] for q in rs)} by others) {dict(k)}  out {r.hp(o)} {dict(o)}")
    k = sum((q['k'] for q in rows), Counter()); o = sum((q['out'] for q in rows), Counter()); s = [q for q in rows if q['k'] and not q['others'] and not q['out']]
    print(f"in all killed {sum(k.values())} of {r.hp(k)}, taken out {sum(o.values())} of {r.hp(o)}; got {f(sum(q['gain'][i] for q in rows) for i in range(4))} spent {f(sum(q['sp'][i] for q in rows) for i in range(4))}; "
          f"his aim where nobody else killed {sum(paid(q['sp']) for q in s) / max(1, r.hp(sum((q['k'] for q in s), Counter()))):.2f} over {len(s)} fights")
    for q in rows:
        if 'DIED' in q['flags']: print('   died:', q['area'], 'with', f(q['still']), q['flags'][:120])
    for l in open(p, errors='replace'):
        if l.startswith('FOUGHTEND'): print(l.strip()[:600])
