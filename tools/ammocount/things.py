exec(open("/tmp/doomer-scratch/ajar/map30-ammo-count/count.py").read())
HP={3004:20,9:30,3001:60,3002:150,58:150,65:70,69:500,3003:1000,66:300,3006:100,3005:400,67:600}
NM={3004:'zombie',9:'sergeant',3001:'imp',3002:'demon',58:'spectre',65:'chaingunner',69:'hell knight',3003:'baron',66:'revenant',3005:'cacodemon',67:'mancubus'}
IT={2001:'SHOTGUN',82:'SSG',2002:'CHAINGUN',2003:'LAUNCHER',2008:'shells4',2049:'shells20',2007:'clip10',2048:'bullets50',2010:'rocket1',2046:'rockets5',8:'BACKPACK',2023:'BERSERK',2004:'PLASMA',17:'cells100',2047:'cells20',2006:'BFG',2005:'CHAINSAW'}
print(Counter(k for th in TH for k in th).most_common(30))
print([th for th in TH if th['type']==20030][:1])
g=defaultdict(lambda:defaultdict(Counter)); it=defaultdict(list)
for th in TH:
    ty=th['type']; a=area(th['x'],th['y'])
    if ty in (20030,): ty=th.get('arg1',0); amb='*'
    else: amb=''
    if ty in HP:
        for s in (1,2,3,4):
            pass
            if th.get('skill%d'%s): g[a][s][NM[ty]+amb]+=1
    if ty in IT: it[a].append((IT[ty],th['x'],th['y'],[k for k in th if k.startswith('skill')].__len__()))
for a in sorted(g):
    print(a,{s:sum(v.values()) for s,v in g[a].items()},dict(g[a][3]) if 3 in g[a] else '')
print()
for a in sorted(it): print(a,it[a])
