"""The numbers of the seen-early props (tools/gfx_seenearly.py draws them; PLAN.md, "The seen-early props"), for the maps
that place them: map_hinges3.py, map_hinges5.py, map_hinges10.py, map_dayreturn.py. Apart from the painters, so that a map does not import them (their letters
go into gfx.DIGITS in the order the modules are loaded)."""
PROP_T = 20238                          # AjarTrialsProp (theatre25.zs), scenery, not solid: args[0] the frame of AJQT
RUSTBOX, HATBOX, KITBAG, HANDLAMP = 15, 16, 17, 18      # (0 to 14: MAP25's, map_opendoor_theatre.PROPS)
RUSTBOX_AT = (-520, 400)               # in MAP03's booth, MAP25's toolbox's spot (map_opendoor_theatre.CREW)
W, D, H = 96, 32, 64                    # a block of MAP05's shelves
DOTS = 4                                # of their pictures, to the unit
TOP_SCALE = 1 / DOTS                    # the things on their tops: the thing's own scale
