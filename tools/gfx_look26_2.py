"""MAP26's look 2, "As MAP25": Ajar's rooms here as more of the same world as MAP25's block taken by Doom, the look
Vadim chose there (tools/gfx_look25_1.py, "Entryway Spreads": doom2.wad's MAP01 palette; tools/look26.py applies it;
every name is doom2.wad's own, checked by the build).

MAP25's rooms' jobs mapped to these (its region -> here):
  spine (A..H: TEKGREN2, FLOOR3_3, CEIL3_3, steps STEP2)   J1's corridor, steps, landing and the corridor on to S
  hall (BRONZE1, FLOOR0_1, FLOOR4_1)                        J1's room
  small rooms: lodge (BRONZE2), W1 (PIPE4), E1 (TEKGREN1)  the alcoves N, SW, W (one each)
  end (src: the spine's, its lamp GRNLITE1)                 BLUE's room (TEKGREN2 under a GRNLITE1 ceiling)
  ways: W3 (ASHWALL3, RROCK09, CEIL3_1), the duct (BROWN96, RROCK09, CEIL5_1), the north stair (BROWNHUG, RROCK09)
                                                            A's closet bay, the blue armour bay, D's block (its
                                                            ceiling stays the sky; its steps STEP2)
Light: MAP25's taken light, 176 (BLUE's room under its lamp 192; the bays 144 and 128 as now). The red door's track
and face are untouched.
(MAP26's third version: BLUE's room is gone, its line above stays as the board had it; the night room's vestibule,
d_vest, wears what D's block wears.)
"""
NAME = "As MAP25"
SPINE = dict(wall="TEKGREN2", floor="FLOOR3_3", ceil="CEIL3_3", light=176)

PLACES = {
    "j1_door": dict(wall="DOORTRAK"),
    "j1_corridor": dict(SPINE),
    "j1_step": dict(SPINE, side="STEP2"),
    "j1_landing": dict(SPINE, side="STEP2"),
    "j1_room": dict(wall="BRONZE1", floor="FLOOR0_1", ceil="FLOOR4_1", light=176),
    "j1_s": dict(SPINE),
    "n": dict(wall="BRONZE2", floor="FLOOR0_1", ceil="FLOOR4_1", light=176),
    "sw": dict(wall="PIPE4", floor="FLOOR0_1", ceil="FLOOR4_1", light=176),
    "w": dict(wall="TEKGREN1", floor="FLOOR3_3", ceil="CEIL3_3", light=176),
    "bay_green": dict(wall="ASHWALL3", floor="RROCK09", ceil="CEIL3_1", light=144),
    "bay_violet": dict(wall="BROWN96", floor="RROCK09", ceil="CEIL5_1", light=128),
    "d_step": dict(wall="BROWNHUG", floor="RROCK09", side="STEP2"),
    "d_top": dict(wall="BROWNHUG", floor="RROCK09", side="STEP2"),
    "d_vest": dict(wall="BROWNHUG", floor="RROCK09"),
}
