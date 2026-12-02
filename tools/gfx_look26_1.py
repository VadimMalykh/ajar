"""MAP26's look 1, "Seamless": Doom all through. Each of Ajar's rooms wears the textures of the id room it touches, so
that a join cannot be told (tools/look26.py applies it; every name is doom2.wad's own, checked by the build).

The names are written down here, read from the pieces with tools/classic.py's Piece (2026-12-02):
  Underhalls (MAP02) sector 11, the entry hall where the red door is cut (lines 31, 33, 32): floor -24 FWATER1,
    ceiling FLAT5_4, light 128, walls STONE4 (and PIPEWAL2 at the red door's wall); its dry sectors 10 and 12 beside
    the water: FLAT5_4 floor and ceiling, light 144.
  Tricks and Traps (MAP08): the hub (30) BROWNGRN, FLAT14, CEIL4_3, light 144 (192 high: id's BROWNGRN bears the
    repeat); behind the S door the step 28 (PIPE2) and what id had behind line 67, sector 27, where J1's corridor to S
    now runs: PIPE2, FLOOR5_2, FLOOR4_1, light 128, its step face STEP6; the alcoves beside Ajar's three: N 77 BROWN1,
    FLAT14, CEIL4_3; SW 44 SUPPORT3, FLOOR0_3, CEIL4_3; W 39 STONE2, FLAT14, CEIL4_3; all light 144.
J1: the corridor and its two steps are the entry hall's (the water runs on under the red door, the steps are the
hall's dry stone); the change falls at the top of the steps: the last step's face is Tricks and Traps' STEP6, the
landing and the room the hub's own wall over 27's floor and ceiling, the corridor on to S 27's PIPE2. (BLUE's room,
the hub's own, went with MAP26's third version.) The far group as it is (the bays, D's block and the night room's
vestibule wear their neighbours' textures already). The red door's track and face are untouched.
"""
NAME = "Seamless"
HALL_A = dict(wall="STONE4", ceil="FLAT5_4")
HUB = dict(wall="BROWNGRN", floor="FLAT14", ceil="CEIL4_3", light=144)
BEHIND_S = dict(floor="FLOOR5_2", ceil="FLOOR4_1")

PLACES = {
    "j1_door": dict(wall="DOORTRAK"),
    "j1_corridor": dict(HALL_A, floor="FWATER1", light=128),
    "j1_step": dict(HALL_A, floor="FLAT5_4", side="STEP4", light=128),
    "j1_landing": dict(BEHIND_S, wall="BROWNGRN", side="STEP6", light=144),
    "j1_room": dict(BEHIND_S, wall="BROWNGRN", light=144),
    "j1_s": dict(BEHIND_S, wall="PIPE2", light=128),
    "n": dict(wall="BROWN1", floor="FLAT14", ceil="CEIL4_3", light=144),
    "sw": dict(wall="SUPPORT3", floor="FLOOR0_3", ceil="CEIL4_3", light=144),
    "w": dict(wall="STONE2", floor="FLAT14", ceil="CEIL4_3", light=144),
    # far: as it is (A's closet bay STONE4 / FLAT5_4, the blue armour bay BIGBRIK1 / CRATOP2 / FLAT5_5, D's block
    # BRICK4 / STEP1 / RROCK19, RROCK20 under the sky, the vestibule BRICK4 / RROCK20 under the sky)
}
