"""The measures of MAP22's fire stair, for the map (tools/pinkroom22.py) and its model (tools/gfx_firestair22.py): x and y
in the yard's NOW coordinates, heights the level's. It swings on the landing's edge as a drawbridge does: down a flight of
three treads, up the same flight laid nearly level, its outer end a little high. The landing stays."""
GROUND = 48
TREADS = [(80, 112, 72, 160), (112, 144, 96, 154), (144, 176, 120, 148)]    # x1, x2, the top down, the top up
TREAD_Y = (932, 988)                    # between the strings
STRINGS = (930, 990)                    # the yard's (it has the handrail), the wall's
WALL = 992
LANDING = (176, 320, 144)               # before the hole (as far as the fitters' door rest reaches: that is not cut)
SHEAVE = 292                            # the arm that carries the cables' sheaves
GIRDER = (18, 116)                      # ... and the girder it stands out from, on the piers beside the window
WEIGHT = 278                            # the counterweight's top while the stair is down
FOOT = (128, 960)                       # where its actor stands
