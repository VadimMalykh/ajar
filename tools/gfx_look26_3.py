"""MAP26's look 3, "What Came Through": a scrap of the Institute came through the machine with each door. Ajar's rooms
wear the Institute's own walls, floors and ceilings as MAP25 wears them NOW in a region not taken (forty years on:
MAP11's look 3, "Post Box", AJI<part>3; tools/map_opendoor.py STYLE; the night room's AJX*2, ajarmap.way_home), lit
lower and unevenly. The names are ajar.pk3's (tools/gfx_institute.py, tools/gfx_opendoor.py), which is always
loaded with ajar-classic.pk3. tools/look26.py applies it.

  J1's corridor, steps, landing, the corridor on to S   MAP25's corridor (CO: AJICO3, AJIFC3, AJIKC3), the steps'
                                                         faces MAP11's step front AJISR3
  J1's room                                              a laboratory wing (LA: AJILA3, AJIFA3, AJIKA3)
  the alcoves N, SW, W                                   the lobby (LB), the archive (AR), a laboratory (LA)
  BLUE's room                                            MAP25's brass frame room NOW (the night room: AJXW2,
                                                         AJXG2, AJXC2; 320 by 256 and 160 high, as BLUE's room is)
  A's closet bay, the blue armour bay                    the pump room (PU), the archive (AR)
  D's block                                              the court NOW (AJ5CW3, AJ5CF3), under the sky
MAP11's walls are 256 high (the pump room's 192), drawn from the ceiling: `bottom` 192 lowers them in a room under
192 so that their row 192 stands at the floor, as MAP25's 192 high rooms show them (the dado at the same height in
every room, down the steps too). Light: 112 to 128 in most, the room 136, BLUE's room 150 (the night room's), D's
block 160 (the court NOW 168). The red door's track and face are untouched.
(MAP26's third version: BLUE's room is gone, its line above stays as the board had it; the night room's vestibule,
d_vest, wears what D's block wears.)
"""
NAME = "What Came Through"
ALIGN = ("AJICO3", "AJILA3", "AJILB3", "AJIAR3", "AJIPU3")        # laid by world position, as MAP25 lays them
CO = dict(wall="AJICO3", floor="AJIFC3", ceil="AJIKC3", bottom=192)
LA = dict(wall="AJILA3", floor="AJIFA3", ceil="AJIKA3", bottom=192)
LB = dict(wall="AJILB3", floor="AJIFL3", ceil="AJIKL3", bottom=192)
AR = dict(wall="AJIAR3", floor="AJIFR3", ceil="AJIKA3", bottom=192)
PU = dict(wall="AJIPU3", floor="AJIFP3", ceil="AJIKP3", bottom=192)
STEP = "AJISR3"

PLACES = {
    "j1_door": dict(wall="DOORTRAK"),
    "j1_corridor": dict(CO, light=120),
    "j1_step": dict(CO, side=STEP, light=120),
    "j1_landing": dict(CO, side=STEP, light=128),
    "j1_room": dict(LA, light=136),
    "j1_s": dict(CO, light=112),
    "n": dict(LB, light=112),
    "sw": dict(AR, light=128),
    "w": dict(LA, light=128),
    "bay_green": dict(PU, light=112),
    "bay_violet": dict(AR, light=120),
    "d_step": dict(wall="AJ5CW3", floor="AJ5CF3", side=STEP, light=160),
    "d_top": dict(wall="AJ5CW3", floor="AJ5CF3", side=STEP, light=160),
    "d_vest": dict(wall="AJ5CW3", floor="AJ5CF3", light=160),
}
