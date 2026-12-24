exec(open("/tmp/doomer-scratch/ajar/map30-ammo-count/route.py").read())
HP={3004:20,9:30,3001:60,3002:150,58:150,65:70,69:500,3003:1000,66:300,3006:100,3005:400,67:600}
AM={2001:('sh',8),82:('sh',8),2008:('sh',4),2049:('sh',20),2002:('bu',20),2007:('bu',10),2048:('bu',50),2003:('ro',2),2010:('ro',1),2046:('ro',5)}
DR={3004:('bu',5),9:('sh',4),65:('bu',10)}
D=dict(sh=70,bu=10,ro=100)
ORDER=[('AFTER','square'),('NOW','square'),('NOW','High Street N'),('NOW','street before p.h.'),('NOW','front and foyer'),('NOW','auditorium'),('NOW','X2'),('NOW','X1'),('THEN','High Street N'),('THEN','front and foyer'),('THEN','X3'),('THEN','market'),('AFTER','corridor and wings'),('AFTER','stage and stalls'),('AFTER','foyer, tunnel 2, lobby'),('AFTER','hotel hall'),('AFTER','dining, kitchen')]
OPT=[('NOW','market'),('NOW','X3'),('NOW','lane, arcade')]
def table(sk):
    mon=defaultdict(list); sup=defaultdict(lambda:defaultdict(Counter))
    for th in TH:
        if not th.get('skill%d'%sk): continue
        ty=th['type']; x,y=th['x'],th['y']; a=area(x,y)
        if ty==20030: ty=th['arg1']
        if a==('AFTER','elsewhere') and -4000<x<-900 and ty==3005: a=('AFTER','stage and stalls')      # the pocket's
        if a==('NOW','elsewhere') and y<-3000: a=('NOW','lane, arcade') 
        if ty in HP: mon[a].append(ty)
        if ty in AM:
            s,ah,tk,le=look(x,y)
            cl='way' if ah or (s and s[2]<=200) or (tk and a[0]!='AFTER') else 'aside' if s else 'hid'
            if a in OPT: cl='off'
            sup[a][cl][AM[ty][0]]+=AM[ty][1]
    return mon,sup
if __name__=='__main__':
    for sk in (3,2,1,4):
        mon,sup=table(sk); print('SKILL',sk)
        cg=500; ch=0
        for a in ORDER+OPT:
            hp=sum(HP[t] for t in mon[a]); dr=Counter()
            for t in mon[a]:
                if t in DR: dr[DR[t][0]]+=DR[t][1]
            w=sup[a]['way']; dm=sum(D[k]*v for k,v in (w+dr).items() if k!='ro'); asd=sup[a]['aside']; 
            cg+=dm; ch+=hp
            print(f"{a[0]:6}{a[1]:24} n{len(mon[a]):3} hp{hp:5} = {hp/70:5.0f} sh | way {dict(w)} drops {dict(dr)} dmg {dm} | aside {dict(asd)} hid {dict(sup[a]['hid'])} off {dict(sup[a]['off'])} | cum {cg}/{ch} x{cg/max(ch,1):.2f}")
