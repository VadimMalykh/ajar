exec(open("/tmp/doomer-scratch/ajar/map30-ammo-count/route.py").read())
NM={3004:'zombie',9:'sergeant',3001:'imp',3002:'demon',58:'spectre',65:'chaingunner',69:'hell knight',3003:'baron',66:'revenant',3005:'cacodemon',67:'mancubus'}
for th in TH:
    ty=th['type']; am=''
    if ty==20030: ty=th['arg1']; am='*'
    if ty in NM and th.get('skill3'):
        a=area(th['x'],th['y']); s,ah,tk,le=look(th['x'],th['y'],h=40)
        print(a,NM[ty]+am,(round(th['x']),round(th['y'])),'deaf' if th.get('ambush') else '','seen',s,'least',le,sep=' | ')
