exec(open("/tmp/doomer-scratch/ajar/map30-ammo-count/bal.py").read().replace("__name__=='__main__'","False"))
ROWS=[('AFTER, the square (the stop)',[('AFTER','square')]),('NOW, the square and its gateway',[('NOW','square')]),('NOW, the High Street north',[('NOW','High Street N')]),('NOW, the street before the picture house',[('NOW','street before p.h.')]),('NOW, its front and foyer',[('NOW','front and foyer')]),('NOW, the auditorium',[('NOW','auditorium')]),('NOW, X2 and X1',[('NOW','X2'),('NOW','X1')]),('THEN, the street',[('THEN','High Street N')]),('THEN, the picture house',[('THEN','front and foyer')]),('THEN, the market and X3',[('THEN','market'),('THEN','X3')]),('AFTER, the theatre\'s corridor and wings',[('AFTER','corridor and wings')]),('AFTER, its stage and stalls',[('AFTER','stage and stalls')]),('AFTER, the foyer, tunnel 2, the lobby',[('AFTER','foyer, tunnel 2, lobby')]),('AFTER, the hotel\'s hall',[('AFTER','hotel hall')]),('AFTER, the dining room and the kitchen',[('AFTER','dining, kitchen')])]
for sk in (3,2,1):
    mon,sup=table(sk)
    hall=[t for t in TH if t.get('skill%d'%sk) and t['type']==20030 and t['y']<-230 and t['y']>-360 and t['x']>2400]
    for h in hall: mon['NOW','High Street N'].remove(h['arg1']); mon['NOW','square'].append(h['arg1'])
    mon['AFTER','square']=[3001,3004,3001]
    g=500;ask=0;askm=0;gm=500;ga=500
    print(sk)
    for n,as_ in ROWS:
        ms=[t for a in as_ for t in mon[a]]; hp=sum(HP[t] for t in ms); w=Counter();asd=Counter();hid=Counter();dr=Counter()
        for a in as_:
            w+=Counter(sup[a]['way']);asd+=Counter(sup[a]['aside']);hid+=Counter(sup[a]['hid'])
        for t in ms:
            if t in DR: dr[DR[t][0]]+=DR[t][1]
        d=sum(D[k]*v for k,v in (w+dr).items() if k!='ro'); da=d+sum(D[k]*v for k,v in (asd).items())+(100*w['ro'] if n.startswith('AFTER') else 0)
        g+=d;ga+=da;ask+=hp;askm+=hp;gm+=d
        mkt=''
        if 'street before' in n:
            mk=mon['NOW','market']; hm=sum(HP[t] for t in mk); askm+=hm; dd=sum(D[DR[t][0]]*DR[t][1] for t in mk if t in DR); gm+=dd;ga+=dd; mkt=f'+{len(mk)} mkt {hm}'
        f=lambda c:'/'.join(str(c[k]) for k in ('sh','bu','ro'))
        print(f"| {n} | {len(ms)}{mkt} | {hp} | {round(hp/70)} | {f(w)} | {f(dr)} | {f(asd)} | {f(hid)} | {d} | cum {g}/{ask}={g/ask:.2f} | {gm}/{askm}={gm/askm:.2f} | with aside {ga/askm:.2f}")
