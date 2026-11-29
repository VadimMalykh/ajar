"""MAP25's Doom look 1, "Entryway Spreads": what a region wears while it is taken, as data (tools/look25.py and
tools/gfx_look25.py read it; nothing here is drawn: every name is the IWAD's own, checked against doom2.wad by the
build's second step, tools/classic.py, and precached with MAP25).

The palette is doom2.wad's MAP01 ("Entryway", the source of the leak), by how often and where id used each
texture there: its start room (BRONZE1, BRONZE2, PIPE4 pieces, FLOOR0_1, FLOOR4_1), its green corridor (TEKGREN2
with TEKGREN5 light panels and SUPPORT2 jambs, TEKGREN3/4 accents, FLOOR3_3, GRNLITE1), its cave (ASHWALL3, BROWN1
supports, RROCK09, CEIL3_1, CEIL1_3), its brown passages (BROWN96, BROWNGRN, RROCK09, FLOOR7_1, CEIL5_1), the
TEKWALL6 room (BRONZE2 jambs, CEIL3_3), the TEKGREN1 room (COMPWERD), the exit room (SPACEW4, SPACEW3, FLAT18, FLAT2;
not its blue FLOOR1_1) and the exit corridor (BROVINE2). The spine wears the green corridor, each wing one of the
other places; Doom's things are few (MAP01 has none): tech lamps, tech columns, floor lamps.

HOW TO WRITE ANOTHER LOOK (tools/gfx_look25_2.py, _3.py; no other file changes): copy this file, keep its two
tables' shape, change the names. Build it with AJAR_QUICK=1 AJAR_LOOK25=<n> AJAR_OUT=build/look<n>.pk3 ./build.sh
and shoot it with tools/board25_shots.sh <n> build/look<n>.pk3 (tools/look25_compare.py checks nothing moved).
  REGIONS   region name -> its look; the names (look25.NAME): hall, lodge, A..H (the spine's stretches), src (the
            vestibule, the throat, the passage to the night room), W1, E1, E2 (with its strongroom), W3, E3, W4, E4,
            ST (the stores and their closet), NS (the north stair), U1..U4 (the floor above), duct.
  DEFAULT   what a region leaves out.
  A look's keys (any left out: the one after the arrow):
    wall    the walls (one-sided and the faces over and under openings)
    trim    16 wide at each corner of a room                                  -> wall
    jamb    64 wide (32 where the wall is short) beside each door and frame    -> trim
    panel   64 wide at 96..160 of every 256 (world position) along each wall  -> wall
    step    a step's face (the side of a floor up to 24 higher)                -> wall
    floor, ceil   the flats; lamp   the ceiling of the lit cells (every other cell of every other row) -> ceil
    notice  the fire doors' notices (64 wide, beside each door)                -> jamb
    pic64, pic128   what stands where a picture hangs, by its width           -> panel, wall
    pipe, pipeflat  the duct's two pipe runs: their faces (24 and 16 high) and their flats (the main's underside,
            the small bore's top)                                              -> trim, ceil
    pics    {picture kind: texture}: one kind in its own (look25.places' kinds: letter, direction, newspaper ...)
    things  [(sprite, where, every)]: Doom's own decorations (src/zscript/decor25.zs KINDS: add one at the end of
            its four tables if it is not there), at the region's spots `where` (corners: 40 in from each corner of
            its rooms; walls: every 256, 32 out; jambs: beside each door and frame; centre), every `every`-th one
  Every texture is laid by world position (Doom's 64, 128 and 256 wide ones alike run on along a wall); a trim, a
  jamb, a panel and a picture's place start at their own left edge. Each region may differ in everything (look 2:
  a different episode each stretch; look 3: rooms by their old jobs).
"""

DEFAULT = dict(step="STEP2")

SPINE = dict(wall="TEKGREN2", trim="SUPPORT2", jamb="TEKGREN4", panel="TEKGREN5", floor="FLOOR3_3", ceil="CEIL3_3",
             lamp="GRNLITE1", pic128="COMPSTA2", pic64="TEKGREN3",
             things=[("TLP2", "jambs", 2), ("ELEC", "corners", 3)])
UPPER = dict(wall="SPACEW4", trim="SUPPORT2", jamb="SPACEW3", panel="SPACEW3", floor="FLAT5_5", ceil="FLAT18",
             lamp="FLAT2", pic128="COMPSTA1", pic64="SPACEW3", things=[("TLP2", "corners", 2)])

REGIONS = {
    "hall": dict(wall="BRONZE1", trim="BRONZE2", jamb="PIPE4", panel="BRONZE2", floor="FLOOR0_1", ceil="FLOOR4_1",
                 lamp="CEIL1_3", pic128="BROWN96", pic64="BRONZE2", things=[("COLU", "corners", 1)]),
    "lodge": dict(wall="BRONZE2", trim="BRONZE1", jamb="PIPE4", panel="BRONZE1", floor="FLOOR0_1", ceil="FLOOR4_1",
                  lamp="CEIL1_3", pic128="COMPSTA1", pic64="COMPWERD", things=[("TLMP", "corners", 2)]),
    **{s: SPINE for s in "ABCDEFGH"},
    "src": dict(SPINE, things=[("TLP2", "jambs", 1)]),
    **{u: UPPER for u in ("U1", "U2", "U3", "U4")},
    "W1": dict(wall="PIPE4", trim="BRONZE2", jamb="BRONZE2", panel="BRONZE1", floor="FLOOR0_1", ceil="FLOOR4_1",
               lamp="TLITE6_4", pic128="COMPSTA2", pic64="BRONZE2", things=[("TLMP", "corners", 1)]),
    "E1": dict(wall="TEKGREN1", trim="SUPPORT2", jamb="TEKGREN4", panel="TEKGREN3", floor="FLOOR3_3", ceil="CEIL3_3",
               lamp="TLITE6_4", pic128="COMPSTA1", pic64="COMPWERD", things=[("ELEC", "walls", 2)]),
    "E2": dict(wall="BROWNGRN", trim="BROWN1", jamb="SUPPORT3", panel="MODWALL2", floor="FLOOR7_1", ceil="CEIL5_1",
               lamp="TLITE6_4", pic128="BROWN96", pic64="MODWALL2", things=[("COLU", "corners", 2)]),
    "W3": dict(wall="ASHWALL3", trim="BROWN1", jamb="BROWN1", floor="RROCK09", ceil="CEIL3_1", lamp="CEIL1_3",
               pic128="BROWN1", pic64="BROWNGRN", things=[("TLMP", "corners", 2)]),
    "NS": dict(wall="BROWNHUG", trim="BROWN1", jamb="SUPPORT3", floor="RROCK09", ceil="CEIL5_1", lamp="CEIL1_3",
               pic128="BROWN96", pic64="BROWNGRN", things=[("TLMP", "corners", 2)]),
    "E3": dict(wall="BROWN1", trim="LITE5", jamb="SUPPORT3", panel="BROWNGRN", floor="FLAT5", ceil="CEIL3_1",
               lamp="FLAT2", pic128="BROWN144", pic64="BROWNGRN", things=[("COLU", "corners", 1)]),
    "W4": dict(wall="TEKWALL6", trim="BRONZE2", jamb="SUPPORT2", panel="TEKBRON2", floor="FLOOR3_3", ceil="CEIL3_3",
               lamp="TLITE6_4", pic128="COMPSTA2", pic64="COMPWERD",
               things=[("TLMP", "corners", 1), ("ELEC", "walls", 4)]),
    "E4": dict(wall="BROVINE2", trim="BROWN96", jamb="BROWNGRN", panel="BROWNGRN", floor="RROCK09", ceil="CEIL5_1",
               lamp="CEIL1_3", pic128="BROWN96", pic64="BROWNGRN", things=[("COLU", "corners", 1)]),
    "ST": dict(wall="BROWN96", trim="PIPE4", jamb="SUPPORT3", panel="PIPES", floor="RROCK09", ceil="FLOOR7_1",
               lamp="CEIL1_3", pic128="BROWNPIP", pic64="PIPES", things=[("TLP2", "corners", 2)]),
    "duct": dict(wall="BROWN96", trim="PIPE2", jamb="SUPPORT3", panel="PIPES", floor="RROCK09", ceil="CEIL5_1",
                 lamp="CEIL1_3", pic128="BROWNPIP", pic64="PIPES", pipe="PIPE2", pipeflat="FLAT23"),
}
