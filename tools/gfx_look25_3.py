"""MAP25's Doom look 3, "Doom Moves In": what a region of the Institute wears NOW while Doom has taken it, as data
(tools/look25.py and tools/gfx_look25.py read it; the format is tools/gfx_look25_1.py's docstring, "HOW TO WRITE
ANOTHER LOOK"; every name is doom2.wad's own, checked by the build's second step, tools/classic.py).

Each room keeps its old job, said in Doom's words, so that a player standing in a taken room can still tell which
room of the Institute it was (the puzzle is which rooms to give away, and the same room is seen untaken and taken
many times). Where the Institute hung a picture, Doom hangs its own counterpart of that very thing (`pics`):
  the hall and lodge   a base's entrance (STARTAN3, LITE5, SUPPORT2), the directory a computer bank; the lodge a
                       wood-panelled guard room, its key board a COMPWERD
  the spine A to H     the base's corridor, changing northwards: A, B STARTAN2; C, D STARGR1 with blue light; E, F
                       BROWN1 with TEKLITE; G, H and the source Entryway's own green (look 1's); light strips as
                       panels; each stretch's letter plate a different lit panel
  W1 the dispensary    a med bay: SILVER1, SILVER2 lights, COMPBLUE, white lamp cells
  E1 the specimens     flesh: SKINMET2, SKSNAKE, the jar shelves a wall of faces (SP_FACE1), the label drawers
                       SKINSYMB; hanging bodies, skulls, an evil eye
  E2 the records       a computer centre: TEKWALL1, the card-index banks SPACEW3, the strongroom's side METAL2
  E3 the reading rooms Doom II's library: PANEL4, PANBOOK shelves, PANEL1 every 256, a banner where SILENCE
                       hung, a wood floor; candelabra and candles
  W4 the laboratories  TEKWALL4, PIPEWAL1, slime behind grates (SLADWALL), the cabinets TEKLITE2, the fume
                       cupboard ICKWALL4
  E4 the canteen       Doom's larder: WOODMET1 and brick, the serving hatch a barred window (BRWINDOW), the menu
                       a column of skulls in wood (WOOD4), the clock a gargoyle in wood (WOODGARG); carcasses, a
                       burning barrel
  No COMPSTA1/2 at a picture's place: Doom II's textures are 128 high, the walls 192 or more, and their screens
  stand twice with a bare band between; COMPTALL, SPACEW3, COMPWERD, SILVER2/3, TEKLITE2 tile up the wall instead
  the stores           crates (CRATWIDE racks, CRATE1 panels, CRATINY jambs) on METAL
  W3, the north stair  a service stair: STONE2 / STONE3, SUPPORT3, LITE3 strips, metal steps
  the floor above      a command deck: GRAY5, COMPBLUE trims, ICKWALL2, blue carpet, the office doors COMPWERD
  the duct             PIPEWAL2, PIPES, TEKWALL1, a metal floor
"""

DEFAULT = dict(step="STEP4")

STAR_AB = dict(wall="STARTAN2", trim="LITE5", jamb="SUPPORT2", panel="LITE3", floor="FLOOR4_8", ceil="FLAT20",
               lamp="TLITE6_1", pic128="COMPTALL", pic64="COMPWERD", things=[("TLP2", "jambs", 2)])
STAR_CD = dict(wall="STARGR1", trim="LITEBLU4", jamb="SUPPORT3", panel="SILVER2", floor="FLOOR0_5", ceil="FLAT18",
               lamp="FLAT17", pic128="COMPTALL", pic64="COMPWERD", things=[("TLMP", "jambs", 2)])
BROWN_EF = dict(wall="BROWN1", trim="LITE5", jamb="SUPPORT3", panel="TEKLITE", floor="FLOOR7_1", ceil="CEIL5_2",
                lamp="TLITE6_6", pic128="COMPTALL", pic64="COMPWERD", things=[("COLU", "jambs", 3)])
GREEN_GH = dict(wall="TEKGREN2", trim="SUPPORT2", jamb="TEKGREN4", panel="TEKGREN5", floor="FLOOR3_3",
                ceil="CEIL3_3", lamp="GRNLITE1", pic128="COMPTALL", pic64="TEKGREN3", things=[("TLP2", "jambs", 2)])
UPPER = dict(wall="GRAY5", trim="COMPBLUE", jamb="SUPPORT2", panel="ICKWALL2", floor="FLAT14", ceil="FLAT19",
             lamp="FLAT17", pic128="COMPTALL", pic64="COMPWERD", pics={"office": "COMPWERD", "noticeboard": "COMPTALL"},
             things=[("TLP2", "corners", 2)])

REGIONS = {
    "hall": dict(wall="STARTAN3", trim="LITE5", jamb="SUPPORT2", panel="STARG3", floor="FLOOR0_6", ceil="CEIL3_5",
                 lamp="CEIL3_6", pic128="COMPTALL", pic64="COMPWERD",
                 pics={"directory": "COMPTALL", "clock": "SPACEW3", "plate": "SILVER3"},
                 things=[("TLP2", "corners", 1)]),
    "lodge": dict(wall="WOOD1", trim="PANBORD2", jamb="PANEL4", panel="PANEL3", step="STEP2", floor="FLAT5_2",
                  ceil="CEIL3_1", lamp="CEIL1_3", pic128="COMPWERD", pic64="COMPWERD",
                  pics={"passboard": "COMPWERD"}, things=[("COLU", "corners", 2)]),
    "A": dict(STAR_AB, pics={"letter": "SPACEW3"}),
    "B": dict(STAR_AB, pics={"letter": "SILVER3", "newspaper": "COMPTALL"}),
    "C": dict(STAR_CD, pics={"letter": "COMPWERD", "direction": "SPACEW3"}),
    "D": dict(STAR_CD, pics={"letter": "TEKLITE2", "schematic": "COMPTALL", "direction": "SPACEW3"}),
    "E": dict(BROWN_EF, pics={"letter": "SILVER2"}),
    "F": dict(BROWN_EF, pics={"letter": "COMPBLUE", "newspaper": "COMPTALL"}),
    "G": dict(GREEN_GH, pics={"letter": "COMPWERD"}),
    "H": dict(GREEN_GH, pics={"letter": "SPACEW3", "schematic": "COMPTALL"}),
    "src": dict(GREEN_GH, things=[("TLP2", "jambs", 1)]),
    "W1": dict(wall="SILVER1", trim="LITEBLU4", jamb="SUPPORT2", panel="SILVER2", floor="FLAT19", ceil="FLAT23",
               lamp="FLAT2", pic128="SILVER3", pic64="COMPBLUE",
               pics={"medicine": "SILVER3", "hatch": "COMPTALL", "cross": "COMPBLUE"},
               things=[("TLMP", "corners", 1)]),
    "E1": dict(wall="SKINMET2", trim="SUPPORT3", jamb="SKSNAKE2", panel="SKSNAKE1", floor="FLAT5_8", ceil="CEIL5_2",
               lamp="TLITE6_5", pic128="SP_FACE1", pic64="SKSNAKE2",
               pics={"jars": "SP_FACE1", "drawers": "SKINSYMB"},
               things=[("HDB1", "corners", 2), ("POL3", "jambs", 2), ("CEYE", "centre", 1)]),
    "E2": dict(wall="TEKWALL1", trim="COMPSPAN", jamb="SUPPORT3", panel="COMPWERD", floor="FLAT20", ceil="CEIL3_5",
               lamp="CEIL3_6", pic128="COMPTALL", pic64="COMPWERD",
               pics={"cardindex": "SPACEW3", "plate": "COMPTALL", "strongroom": "METAL2"},
               things=[("ELEC", "corners", 1)]),
    "E3": dict(wall="PANEL4", trim="PANBORD2", jamb="PANBORD1", panel="PANEL1", step="STEP2", floor="FLAT5_1",
               ceil="CEIL1_1", lamp="CEIL3_4", pic128="PANBOOK", pic64="PANBOOK",
               pics={"bookcase": "PANBOOK", "periodicals": "PANCASE2", "plate": "PANBLACK"},
               things=[("CBRA", "corners", 2), ("COLU", "jambs", 2), ("CAND", "centre", 1)]),
    "W4": dict(wall="TEKWALL4", trim="LITE5", jamb="PIPEWAL1", panel="SLADWALL", floor="FLOOR0_7", ceil="FLAT18",
               lamp="TLITE6_1", pic128="TEKLITE2", pic64="COMPWERD",
               pics={"labcab": "TEKLITE2", "console": "COMPTALL", "fume": "ICKWALL4"},
               things=[("ELEC", "corners", 1), ("TLP2", "jambs", 2)]),
    "E4": dict(wall="WOODMET1", trim="SUPPORT3", jamb="BIGBRIK1", panel="BRICKLIT", step="STEP2", floor="FLOOR4_6",
               ceil="CEIL3_2", lamp="TLITE6_6", pic128="BRWINDOW", pic64="WOOD4",
               pics={"serving": "BRWINDOW", "menu": "WOOD4", "clock": "WOODGARG"},
               things=[("HDB3", "corners", 2), ("FCAN", "centre", 1), ("CAND", "jambs", 2)]),
    "ST": dict(wall="METAL", trim="SUPPORT3", jamb="CRATINY", panel="CRATE1", floor="FLOOR7_1", ceil="CEIL5_2",
               lamp="TLITE6_4", pic128="CRATWIDE", pic64="CRATE2",
               pics={"rack": "CRATWIDE", "plate": "CRATELIT"}, things=[("TLMP", "corners", 3)]),
    "W3": dict(wall="STONE2", trim="LITE5", jamb="SUPPORT3", panel="LITE3", floor="FLOOR0_6", ceil="FLAT18",
               lamp="FLAT17", pic128="COMPWERD", pic64="COMPWERD", pics={"floorplate": "COMPWERD"},
               things=[("TLP2", "corners", 2)]),
    "NS": dict(wall="STONE3", trim="LITE5", jamb="SUPPORT3", panel="LITE3", floor="FLOOR0_7", ceil="CEIL5_1",
               lamp="TLITE6_1", pic128="COMPWERD", pic64="COMPWERD", pics={"floorplate": "COMPWERD"},
               things=[("TLP2", "corners", 2)]),
    **{u: UPPER for u in ("U1", "U2", "U3", "U4")},
    "duct": dict(wall="PIPEWAL2", trim="SUPPORT3", jamb="PIPES", panel="TEKWALL1", floor="FLOOR4_8", ceil="CEIL5_1",
                 lamp="TLITE6_1", pic128="TEKWALL1", pic64="PIPEWAL1",
                 pics={"stencil": "TEKWALL1", "pipes": "PIPES", "valve": "PIPEWAL1"}, pipe="PIPE2", pipeflat="FLAT19"),
}
