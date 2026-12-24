import sys; sys.argv=['x']
exec(open("/tmp/doomer-scratch/ajar/map30-ammo-count/runs.py").read().split("if __name__")[0])
G=[('AFTER sq',['AFTER, the square']),('NOW sq',['NOW, the square']),('NOW HSN',['NOW, the High Street']),('NOW street+market',['NOW, the street before','NOW, the market']),('NOW front',["NOW, the picture house's front"]),('NOW aud',["NOW, the picture house's aud"]),('NOW X',['NOW, X']),('THEN st',['THEN, the street','THEN, the square','THEN, the High']),('THEN ph',['THEN, the picture']),('THEN mkt',['THEN, the market','THEN, X']),('A corr',["AFTER, the theatre's corridor"]),('A stage',["AFTER, the theatre's stage"]),('A foyer',['AFTER, the foyer']),('A hall',["AFTER, the hotel's hall"]),('A kit',["AFTER, the hotel's din"]),('A rest',['AFTER, the breach','AFTER, the High','AFTER, the street'])]
def g(a):
    for n,ps in G:
        if any(a.startswith(p) for p in ps): return n
    return '?'+a
res={}
for i,p in enumerate(sorted(glob.glob(S+'/run*/log.txt'))):
    rows,rest=parse(p); last=(0,50,0,0)
    names=[n for n,_ in G]; by=OrderedDict((n,[]) for n in names)
    for r in rows: by.setdefault(g(r['area']),[]).append(r)
    for n,rs in by.items():
        if not rs: res.setdefault(n,[]).append('none'); continue
        f=rs[0]; sp=[sum(r['sp'][k] for r in rs) for k in range(3)]; k=Counter()
        for r in rs: k+=r['k']
        st=rs[-1]['still']; hpk=hp(k)
        res.setdefault(n,[]).append(f"in {f['still'][0]+f['sp'][0]}/{f['still'][1]+f['sp'][1]}/{f['still'][2]} spent {sp[0]}/{sp[1]} left {st[0]}/{st[1]}/{st[2]} D{sum('DIED' in r['flags'] for r in rs)} dry{sum('DRY' in r['flags'] for r in rs)} no{sum('NOTHING' in r['flags'] for r in rs)} hp{hpk} dmg/hp {(70*sp[0]+10*sp[1])/max(hpk,1):.2f}")
    k=Counter(); o=Counter()
    for r in rows:
        if 'NOW' in r['area'][:4]: 
            k+=r['k']
            for z in re.findall(r'OUT\(([^)]*)\)',r['flags']): o+=kinds(z)
    print(p[-12:],'NOW killed',dict(k),'out',dict(o))
    dn=[l for l in open(p,errors='replace') if ': DIED of' in l]; print('   deaths',len(dn),'with nothing left',sum(('sh 0 bu 0' in l) for l in dn),'fist',sum('weapon Fist' in l for l in dn))
for n,v in res.items(): print(n); [print('    ',x) for x in v]
