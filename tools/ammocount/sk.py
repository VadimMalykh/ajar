exec(open("/tmp/doomer-scratch/ajar/map30-ammo-count/opts.py").read().split("def show")[0])
ORIG=table
for sk,fac in ((1,1.5),(2,1.25),(3,1),(4,1)):
    def table(s):
        mon,sup=ORIG(s)
        for a in sup.values():
            for c in a.values():
                for k in c: c[k]=int(c[k]*fac)
        return mon,sup
    for f in (1.25,1.6): print(sk,f,[(round(sim(sk,f,True,asd)[0]/70),[(a,round(v/70)) for a,v in sim(sk,f,True,asd)[1]]) for asd in (False,True)])
