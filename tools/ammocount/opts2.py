exec(open("/tmp/doomer-scratch/ajar/map30-ammo-count/opts.py").read().split("show('as is')")[0])
# the market entered after the street's fight: its supplies and backpack taken in the foyer's row (before its fight), X3's four fought there
ORIG=table
def table(sk):
    mon,sup=ORIG(sk); mon['NOW','front and foyer']=mon['NOW','front and foyer']+mon['NOW','X3']; return mon,sup
FYX={('NOW','front and foyer'):dict(sh=44,bu=60,ro=13,rl=1)}
show('D he goes into the market after the fight',extra=FYX,back=True)
sim(3,1.25,True,False,extra=FYX,back=True,chat=True)
