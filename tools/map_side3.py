"""The side lab, the lobby (map SIDE3): MAP02's lobby and gallery on their side, as MAP22 has them THEN. MAP=SIDE3
./run.sh; MAP=SIDE3 MODE=n tools/smoke.sh. PLAN.md, "The lobby on its side: the design agreed, and the lab".

The lobby is MAP22's THEN: ajarmap.excerpt of MAP02 (map_hinges2) at MAP02's own place (dx = dy = 0), at peace and lit
by day as map_dayreturn.peaceful makes it, its front doors' glass with the day in it (AJ2X1N) and its clock new
(AJ2Z1N), MAP10's candle by the west hall's mouth taken away, its pegging MAP22's (side22.pegged, map_dayreturn's
carried). South of its doorway (x 224..288, 96 high: in MAP22 the doorway from the square) the lab's corridor, the start
at its south end, a door (RED) leaning in it for the tests to carry.

The frames, T, the pits and copy B: tools/onside_lobby.py. In play: an imp on the lobby's floor, an imp's body, a
stimpack on the gallery 24 from its back wall.

  U        x 0..512, y 0..576 (MAP02's)
  T        x as U's (tdx 0), U's floor its wall at y TOY; y TOY - 500 .. TOY + 500 with the copy behind A
  pit A    under A's hole moved DPIT_A;  pit B under T's B moved DPIT_B;  copy B behind the back wall, y 633.6 on
  controls x 6000.., y 8000..
"""
import ajarmap
import map_hinges2 as mh2
import onside_lobby as ol
import side22
from ajarmap import RED
from udmf import Map, MONSTERS, rect
import budget

DAYLIGHT = 40               # map_dayreturn.DAYLIGHT
TOY = 3600                  # T: U's floor is its wall at this y
TDX = 0
DPIT_A = (0, 5000)          # pit A: y 5033 .. 6134 (U turned half about x under A's hole moved this)
DPIT_B = (0, 3200)          # pit B: y 6820 .. 7300
CONTROL = (6000, 8000)
ANCHORS = (6000, 7000)
CORRIDOR = (128, -448, 384, -16)                # the lab's corridor south of the doorway
DOORWAY = (224, -16, 288, 0)                    # the doorway (MAP22's from the square), 96 high
IMP, DEAD_IMP, STIM = 3001, 20, 2011
PICKUPS = (set(budget.AMMO) | set(budget.HEAL) | set(budget.ARM) | set(budget.WEAP)
           | {83, 2022, 2024, 2025, 2026, 2045, 5, 6, 13, 38, 39, 40})
GORE = {10, 12, 15, 18, 19, 20, 21, 22, 23, 24, 79, 80, 81}

m = Map()
m.line_hook = side22.pegged(m)
# --- the lobby THEN (map_dayreturn's hotel THEN, at MAP02's place) -------------------------------------------------------
ft, fs = len(m.things), len(m.sectors)
hotel = ajarmap.excerpt(m, mh2.THEN, (256, 96), 0, 0, nailed=False)
m.things[ft:] = [th for th in m.things[ft:] if th["type"] not in MONSTERS | PICKUPS | GORE]
for s in m.sectors[fs:]:
    s["light"] = min(255, s["light"] + DAYLIGHT)
for p in m.lineprops.values():
    if mh2.LOOK and p.get("mid") == f"AJ2X{mh2.LOOK}":
        p["mid"] = f"AJ2X{mh2.LOOK}N"
    if mh2.LOOK and p.get("mid") == f"AJ2Z{mh2.LOOK}":
        p["mid"] = f"AJ2Z{mh2.LOOK}N"
m.things = [th for th in m.things if (th["x"], th["y"]) != (-16, 272)]           # (MAP10's candle)
# the doorway and the lab's corridor (MAP22: the doorway onto the square)
assert hotel[0][:2] == ((224, 0), (288, 0)) or set(hotel[0][:2]) == {(224, 0), (288, 0)}, hotel[0]
m.sector(rect(*DOORWAY), floor=0, ceil=96, light=230, wall=mh2.LOBBY.get("wall", "AJWALL"),
         ftex=mh2.LOBBY.get("ftex", "AJFLOOR"), ctex="AJTRIMF")
m.sector(rect(*CORRIDOR), floor=0, ceil=128, light=205, **mh2.HALLS, ctex="AJCEIL")
m.line((224, 0), (288, 0), upper=mh2.LOBBY.get("wall", "AJWALL"))
m.thing(256, -420, 1, angle=90)
ajarmap.door(m, RED, 176, -200, angle=0)

# --- the frames, T, the pits, copy B ----------------------------------------------------------------------------------
lb = ol.Lobby(0, 0, TDX, TOY)
base = ol.clip(m, lb, [DOORWAY, CORRIDOR])
INFO = ol.build(m, base, lb, prefix="AJSB", control=CONTROL, tags=3000, dpit_a=DPIT_A, dpit_b=DPIT_B,
                anchors=ANCHORS, numbers_at=(256, -300))
# the lobby's own walls lit evenly, as T's and the copies' are (side22._even: MAP22's room 106 has the same)
side22._even(m, [i for i, p in enumerate(m.polys) if min(q[0] for q in p) >= 0 and max(q[0] for q in p) <= 512
                 and min(q[1] for q in p) >= -16 and max(q[1] for q in p) <= 640])
# --- in play ----------------------------------------------------------------------------------------------------------
m.thing(400, 150, IMP, angle=180)
m.thing(130, 330, DEAD_IMP, angle=45)
m.thing(400, 552, STIM)

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
