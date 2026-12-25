exec(open("/tmp/doomer-scratch/ajar/map30-ammo-count/route.py").read())
IT={2001:'SHOTGUN+8',82:'SSG+8',2002:'CHAINGUN+20',2003:'LAUNCHER+2',2008:'shells4',2049:'shells20',2007:'clip10',2048:'bullets50',2010:'rocket1',2046:'rockets5',8:'BACKPACK',2023:'BERSERK',2004:'PLASMA',17:'cells100',2047:'cells20',2006:'BFG',2005:'CHAINSAW',2011:'stim',2012:'medikit',2018:'green armour',2019:'blue armour',2013:'soulsphere',83:'megasphere'}
for i,th in enumerate(TH):
    if th['type'] in IT:
        x,y=th['x'],th['y']; s,a,tk,le=look(x,y)
        print(area(x,y),IT[th['type']],(round(x),round(y)),'seen',s,'ahead',a,'handway',tk,'least',le, sep=' | ')
