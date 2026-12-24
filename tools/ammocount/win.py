exec(open("/tmp/doomer-scratch/ajar/map30-ammo-count/route.py").read())
def body(p,q):
    d=math.dist(p,q); n=((q[1]-p[1])/d*17,-(q[0]-p[0])/d*17)
    return all(walkable((p[0]+k*n[0],p[1]+k*n[1]),(q[0]+k*n[0],q[1]+k*n[1])) for k in (-1,0,1))
def win(name,q,xs,y,vert=False):
    ok=[x for x in xs if body((x,y) if not vert else (y,x),q) and math.dist((x,y) if not vert else (y,x),q)<=512]
    print(name,'window of the walk line:',(ok[0],ok[-1],len(ok)*4) if ok else None)
for n,q in {'launcher':(-640,-9688),'rockets5 star':(-570,-9688),'rocket1a':(-744,-9788),'rocket1b':(-744,-9828),'bullets50 dr2':(-960,-9688),'medikit star':(-680,-9708)}.items():
    win(n,q,range(-1000,-300,4),-9984)
for th in TH:
    a=area(th['x'],th['y'])
    if th['type'] in (2008,2007,2010,2046,2048) and -4400<th['x']<-3200 and -9400<th['y']<-8700: win(str((th['type'],th['x'],th['y'])),(th['x'],th['y']),range(-4640,-3200,4),-9056)
