"""The flood's lab (map FLOOD, "Ajar: the flood's lab"): MAP=FLOOD ./run.sh; MAP=FLOOD MODE=n tools/smoke.sh.

What a flood of Doom's monsters through hung doors gives, measured for MAP30 (PLAN.md, "The flood (question 4)"). The
rules are src/zscript/flood.zs (AjarFlood: the spawner, the leading), the tests src/zscript/floodtest.zs (FloodTest).
Everything is MAP01's own, by MAP01's code, at MAP01's own place (map_hinges1.cell and .borrowed):

  the cell   MAP01's cell (x 0..256, y -1500..-1244), RED hung in its frame 101 from the start: open onto RED's far side
             in the hall's west wall (201, x 0, y 288..352).
  the hall   MAP01's hall with its pit, ledge and gallery (borrowed(whole=False, vault=True, company=False,
             doors=False): no company, no way out, no player start, none of MAP01's loose doors). GREEN hangs in the
             hall's frame 102 (its south wall, x 352..416) from the start, as MAP01's solution hangs it to reach the
             vault: the vault's line into the hall. It is not to be taken down here (flood.zs: rusted).
             The player starts near its middle; a shotgun, a chaingun and ammunition on the floor as the loop lab's
             hall A has them (y less 2000: the hall is hall A's size). In the west wall north of RED's far side a lever
             bay (y 480..544) whose lever (THE FLOOD, as the loop lab's) starts the spawner (flood.zs, by its line id
             LEVER; the Door_Open on it has no sector to open).
  the vault  MAP01's vault (x 2000..2320, y 0..320, walls of small locked doors), GREEN's far side (203) in its west
             wall: the source. The spawn spots are flood.zs's, on its floor in front of the other three walls.
"""
import ajarmap
import map_hinges1 as H1
from ajarmap import RED, GREEN
from udmf import Map, rect

LEVER = 2781                # the lever's line (flood.zs AjarFlood.LEVER)
NO_SECTOR = 2782            # the tag its Door_Open names: no sector has it

m = Map()

# --- the cell and MAP01's hall, pit, ledge, gallery and vault, as MAP01's code builds them -----------------------------
H1.cell(m)
H1.borrowed(m, whole=False, vault=True, company=False, doors=False)

# --- the lever bay in the hall's west wall (as the loop lab's: AJLEVR is 128 high) -------------------------------------
m.sector(rect(-16, 480, 0, 544), ceil=128, light=190)
m.line((-16, 480), (-16, 544), special=11, args=(NO_SECTOR, 16), playeruse=True, mid="AJLEVR", exact=True, id=LEVER)

# --- the doors: RED in the cell's frame, GREEN in the hall's -------------------------------------------------------------
ajarmap.door(m, RED, 128, -1300, frame=101)
ajarmap.door(m, GREEN, 384, 64, frame=102)

# --- the player and the arms (the loop lab's hall A, y less 2000) ---------------------------------------------------------
m.thing(384, 352, 1, angle=270)                                         # the player start, facing GREEN
for (x, y), kind in (((256, 160), 2001), ((300, 160), 2008), ((340, 160), 2008), ((256, 480), 2002),
                     ((300, 480), 2007), ((340, 480), 2007), ((200, 400), 2048), ((520, 160), 2049)):
    m.thing(x, y, kind)                                                 # shotgun, shells, chaingun, clips, ammo boxes

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
