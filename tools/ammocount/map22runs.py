"""MAP22's fought runs (tools/fought.sh MAP22 58 <out>) read for the count, as map29runs.py reads MAP29's (its parse() is used): python3 map22runs.py <out>
Per run, fight by fight in time: where, what he held as it began (what he had left before and picked up since), spent, held after, killed, taken out, deaths. `areas`
as the second word: by area. At the end what was killed and taken out by kind, his aim, and what he picked up."""
import re, sys, glob, os
from collections import Counter, OrderedDict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from map29runs import parse, kinds, HP
HP = dict(HP, Arachnotron=500, AjarLodger=60)
hp = lambda c: sum(HP.get(k, 0) * n for k, n in c.items())
f = lambda t: '/'.join(map(str, t))
def out(r):
    c = Counter()
    for z in re.findall(r'OUT\(([^)]*)\)', r['flags']): c += kinds(z)
    return c
if __name__ == '__main__':
    by = sys.argv[2:] == ['areas']
    for p in sorted(glob.glob(sys.argv[1] + '/run*/log.txt')):
        rows, rest = parse(p); print('=====', p, len(rows), 'fights')
        if by:
            ar = OrderedDict()
            for r in rows: ar.setdefault(r['area'], []).append(r)
            for a, rs in ar.items():
                k = sum((r['k'] for r in rs), Counter()); o = sum((out(r) for r in rs), Counter())
                print(f"{a}: {len(rs)}f d{sum('DIED' in r['flags'] for r in rs)}; got {f(sum(r['gain'][i] for r in rs) for i in range(4))}; spent {f(sum(r['sp'][i] for r in rs) for i in range(4))}; "
                      f"killed {sum(k.values())} of {hp(k)} {dict(k)}; out {hp(o)} {dict(o)}")
        else:
            for r in rows:
                print(f"{r['n']:3} {r['at']:6} {r['place']} | {r['area']} | in {f(r['prev'][i] + r['gain'][i] for i in range(4))} spent {f(r['sp'])} out {f(r['still'])} | killed {dict(r['k'])} ({r['others']} by others) | {r['flags']}")
        k = sum((r['k'] for r in rows), Counter()); o = sum((out(r) for r in rows), Counter()); s = [r for r in rows if r['k'] and not r['others'] and not out(r)]
        d = lambda rs: sum(70 * r['sp'][0] + 10 * r['sp'][1] + 100 * r['sp'][2] + 22 * r['sp'][3] for r in rs)
        print(f"TOTAL killed {sum(k.values())} of {hp(k)} {dict(k)}; taken out {sum(o.values())} of {hp(o)} {dict(o)}; fired {d(rows)}; where nobody else killed {d(s)} for {hp(sum((r['k'] for r in s), Counter()))}")
        for l in open(p, errors='replace'):
            if l.startswith('FOUGHTEND'): print(l.strip()[:600])
