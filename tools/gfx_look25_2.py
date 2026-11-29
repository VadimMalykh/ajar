"""MAP25's Doom look 2, "Doom II, Backwards": what a region wears while it is taken, as data (the format: the
docstring of tools/gfx_look25_1.py, "HOW TO WRITE ANOTHER LOOK"; every name is doom2.wad's own).

The building walked from the hall in the south to Entryway in the north is Doom II played backwards: hell at the
south end (the hall, the lodge, A, B, W1, E1), the city in the middle (C, D, E, E2 and its strongroom, W3, E3, W4,
the floor above), the starbase in the north (F, G, H, the source, E4, the stores, the north stair, the duct),
arriving at the game's first room: H and the source wear Entryway's green corridor as look 1 has it, G comes close
to it, F is plainly base. Every third changes at a fire door (D3 between B and C, D6 between E and F; the wings
and the floor above are fire doors away from their neighbours). Within a third no two neighbouring stretches share
a wall and no wing wears its stretch's wall; the floor above alternates its walls U1/U3 and U2/U4.

Walls are 192 high (the hall 256, the lodge and the floor above 160, the stores 128, the duct about 112) and laid
from the ceiling down (the floor above not so: its walls start elsewhere in the texture, so BRICKLIT's lamp
stood at its foot): a texture 128 high shows whole once and then its top again under it. So panels and pictures
here either tile up the wall (marble, brick, windows, cases, crates) or carry their feature in their
lower half (WOODGARG's gargoyle) or a small one in their upper half that shows whole twice (GSTLION, GSTGARG,
GSTSATYR) or are short (SP_FACE1 is 96: twice on 192). Flesh (SKIN*, SKSNAKE, SKSPINE, SFLR6) is E1's alone.

Floors never look like a liquid that hurts (no LAVA, BLOOD, NUKAGE, nor RROCK01/02/05/06's glowing veins).
"""

DEFAULT = dict(step="STEP2")

# --- hell: the game's last third -----------------------------------------------------------------------------
HALL = dict(wall="MARBLE1", trim="SUPPORT3", jamb="MARBGRAY", panel="REDWALL", floor="DEM1_6", ceil="FLOOR7_2",
            lamp="TLITE6_5", pic128="MARBFACE", pic64="MARBFAC4",
            things=[("COL1", "corners", 1), ("TRED", "jambs", 2)])
LODGE = dict(wall="WOOD1", trim="METAL", jamb="WOODMET1", panel="WOODGARG", floor="FLAT5_2", ceil="CEIL1_1",
             lamp="TLITE6_6", pic128="WOODGARG", pic64="WOODGARG", things=[("CAND", "corners", 1)])
A = dict(wall="GSTONE1", trim="METAL", jamb="SUPPORT3", panel="GSTLION", floor="FLOOR7_2", ceil="RROCK03",
         lamp="TLITE6_6", pic128="MARBLE3", pic64="GSTSATYR",
         things=[("SMRT", "jambs", 1), ("POL4", "walls", 5)])
B = dict(wall="ROCKRED1", trim="SUPPORT3", jamb="MARBGRAY", panel="WOODGARG", floor="RROCK04", ceil="FLOOR6_2",
         lamp="FLOOR1_7", pic128="SP_FACE1", pic64="WOODGARG",
         things=[("TRED", "jambs", 1), ("COL6", "walls", 5)])
W1 = dict(wall="MARBLE2", trim="METAL", jamb="MARBGRAY", panel="GSTGARG", floor="DEM1_5", ceil="CEIL5_2",
          lamp="TLITE6_5", pic128="SP_FACE1", pic64="GSTLION", things=[("CBRA", "corners", 1)])
E1 = dict(wall="SKINMET2", trim="METAL", jamb="SKSNAKE1", panel="SKSNAKE2", floor="SFLR6_1", ceil="SFLR6_4",
          lamp="TLITE6_5", pic128="SKINFACE", pic64="SP_FACE2",
          things=[("HDB1", "corners", 1), ("GOR2", "walls", 3), ("CEYE", "jambs", 1)])

# --- the city: the middle third ------------------------------------------------------------------------------
C = dict(wall="BRICK7", trim="WOODVERT", jamb="BRONZE3", panel="MODWALL3", floor="FLOOR5_4", ceil="CEIL3_1",
         lamp="TLITE6_1", pic128="BIGBRIK3", pic64="MODWALL3", things=[("FCAN", "walls", 4)])
D = dict(wall="BIGBRIK1", trim="METAL2", jamb="BIGBRIK3", panel="MODWALL4", floor="SLIME16", ceil="CEIL3_2",
         lamp="CEIL1_3", pic128="MODWALL3", pic64="MODWALL4", things=[("TBLU", "jambs", 2)])
E = dict(wall="BRICK12", trim="WOODVERT", jamb="BRICK11", panel="BLAKWAL2", floor="SLIME14", ceil="CEIL3_1",
         lamp="TLITE6_1", pic128="BLAKWAL1", pic64="BLAKWAL2",
         things=[("FCAN", "walls", 5), ("SMBT", "jambs", 2)])
E2 = dict(wall="STUCCO1", trim="WOODVERT", jamb="PANEL4", panel="PANEL1", floor="FLAT5_2", ceil="CEIL3_1",
          lamp="CEIL1_2", pic128="PANCASE1", pic64="PANCASE2", things=[("COLU", "corners", 2)])
W3 = dict(wall="STONE2", trim="METAL", jamb="ZIMMER8", panel="STONE4", floor="FLAT1", ceil="CEIL5_1",
          lamp="TLITE6_1", pic128="ZIMMER8", pic64="ZIMMER8", things=[("TBLU", "corners", 2)])
E3 = dict(wall="PANEL2", trim="PANBORD2", jamb="PANCASE2", panel="PANBOOK", floor="FLAT5_1", ceil="CEIL3_1",
          lamp="CEIL1_3", pic128="PANBOOK", pic64="PANBOOK", pics={"periodicals": "PANCASE1"},
          things=[("COLU", "corners", 1)])
W4 = dict(wall="CEMENT9", trim="METAL2", jamb="CEMENT8", panel="MODWALL3", floor="SLIME15", ceil="FLAT1",
          lamp="TLITE6_1", pic128="CEMENT4", pic64="CEMENT8", pics={"labcab": "CEMENT2"},
          things=[("COLU", "corners", 2)])
U13 = dict(wall="STUCCO3", trim="WOODVERT", jamb="PANEL4", panel="MODWALL3", floor="FLOOR5_4", ceil="CEIL3_1",
           lamp="CEIL1_3", pic128="PANEL1", pic64="MODWALL3", things=[("COLU", "corners", 2)])
U24 = dict(wall="BRICK1", trim="WOODVERT", jamb="PANEL4", panel="MODWALL4", floor="FLAT8", ceil="CEIL3_1",
           lamp="CEIL1_3", pic128="PANEL1", pic64="MODWALL4", things=[("COLU", "corners", 2)])

# --- the starbase: the first third, into Entryway ------------------------------------------------------------
H = dict(wall="TEKGREN2", trim="SUPPORT2", jamb="TEKGREN4", panel="TEKGREN5", floor="FLOOR3_3", ceil="CEIL3_3",
         lamp="GRNLITE1", pic128="COMPSTA2", pic64="TEKGREN3",
         things=[("TLP2", "jambs", 2), ("ELEC", "corners", 3)])            # look 1's spine: Entryway's corridor
G = dict(wall="STARG3", trim="SUPPORT2", jamb="TEKGREN4", panel="TEKGREN5", floor="FLOOR4_8", ceil="CEIL3_5",
         lamp="TLITE6_4", pic128="COMPSTA1", pic64="COMPWERD", things=[("TLP2", "jambs", 2)])
F = dict(wall="STARTAN3", trim="LITE5", jamb="SHAWN2", panel="SILVER2", floor="FLOOR0_6", ceil="CEIL5_1",
         lamp="TLITE6_1", pic128="COMPSTA1", pic64="SILVER3", things=[("TLMP", "walls", 4)])
E4 = dict(wall="STARBR2", trim="LITE5", jamb="SUPPORT2", panel="SPACEW3", floor="FLOOR0_3", ceil="CEIL3_3",
          lamp="TLITE6_4", pic128="COMPTALL", pic64="SPACEW3", things=[("TLMP", "corners", 2)])
ST = dict(wall="STARGR1", trim="SUPPORT2", jamb="SUPPORT2", panel="CRATE2", floor="FLAT20", ceil="CEIL5_1",
          lamp="TLITE6_4", pic128="CRATWIDE", pic64="CRATE1", things=[("TLP2", "corners", 2)])
NS = dict(wall="TEKWALL4", trim="LITE5", jamb="SUPPORT2", panel="METAL1", floor="FLOOR5_2", ceil="CEIL5_1",
          lamp="TLITE6_4", pic128="SPACEW2", pic64="METAL1", things=[("TLMP", "corners", 2)])
DUCT = dict(wall="PIPEWAL2", trim="SUPPORT2", jamb="PIPEWAL1", panel="PIPES", floor="FLOOR0_7", ceil="CEIL5_1",
            lamp="TLITE6_4", pic128="PIPEWAL1", pic64="PIPES", pipe="PIPE4", pipeflat="CEIL5_2")

REGIONS = {
    "hall": HALL, "lodge": LODGE, "A": A, "B": B, "W1": W1, "E1": E1,
    "C": C, "D": D, "E": E, "E2": E2, "W3": W3, "E3": E3, "W4": W4,
    "U1": U13, "U2": U24, "U3": U13, "U4": U24,
    "F": F, "G": G, "H": H, "src": dict(H, things=[("TLP2", "jambs", 1)]),
    "E4": E4, "ST": ST, "NS": NS, "duct": DUCT,
}
