"""MAP28's pictures (tools/map_return.py names them; PLAN.md, "MAP28, stage 1: the hall, as built"): what the quarter
lab (tools/gfx_quarter.py) and MAP25's hall (tools/gfx_opendoor_machine.py) do not already have, in the Institute's
manner (MAP11's walls of look 2, gfx_institute.on_wall; the plate's white enamel and blue ink, gfx_quarter's).
  AJ28RC3  32 wide   the hall's tear-off calendar on the 13th (MAP25's AJMHCL2 shows the 15th): EX, shift 0
  AJ28RSG  64 wide   the hall's east wall over the wing's doorway (its head at 96, the hall 256 high): CALIBRATION on the
                     Institute's plate, in the narrow face (gfx_quarter's sign, over the rig's room, is the corridor's)
  AJ28RGD  96 wide   the goods door on the 13th, bolted (ajarmap.bolted(face=)): the bolted door's steel (AJBOLT) as two
                     leaves, their seam in the middle (one picture for the door's width: tools/doorfacecheck.py)
  AJ28RSE  96 wide   the goods door on the 15th: AJ28RGD with a paper strip pasted
                     across their seam with the Institute's stamp, a small notice SEALED at eye height
  AJ28RDR  64 by 160 the check frame's room's door, laid from the corridor's ceiling (upper unpegged): over the head (48) the
                     lab's CALIBRATION sign (gfx_quarter's AJ28SGN), below it the rising leaf (112) with its enamel plate
                     DOOR HELD / WHILE FRAME / IS LIVE at eye height
  AJ28RSO  64 wide   (2026-12-20) AJ28RSG forty years on: MAP21's hall NOW over the same doorway, shut
  AJ28RCD  64 by 96  (2026-12-20) the same doorway shut, as MAP21 (the 14th) and MAP25 (the 15th) show it: the Institute's
                     double doors, no word; AJ28RCO the same forty years on (MAP21 NOW)
  AJ28RGN  80 by 112 (2026-12-24) the goods lift's doorway of MAP21 shut, on the 13th: its two leaves (on the 15th MAP25's
                     AJMHGL, sealed: both gfx_opendoor_machine.lift_shut)
  AJ28RGL  80 by 160 the wall over it, hung from the corridor's ceiling (CO, shift 48): GOODS LIFT, as MAP21's sign is
  AJ28RGP, AJ28RSP   (2026-12-28) those two as the post shows them, 276 high: to its ceiling, its floor 20 over the leaves' feet
  AJ28RSC  96 wide   (2026-12-28) AJ28RSE as MAP25's corridor (256 high) shows it: up to 160, MAP28's ceiling, the same; over
                     it the corridor's wall with MAP21's sign NO DOORS BEYOND THIS POINT
  AJ28RNB  96 wide   (2026-12-28) that wall and sign by themselves, over MAP21's open goods way THEN
  AJ28RDS  64 by 256 (2026-12-28) AJ28RDR shut in MAP21's and MAP25's corridor: the leaf and CALIBRATION at the same heights
  AJ28RWD  64 by 160 (2026-12-28) MAP25's white shut door (gfx_institute.face) in MAP28's corridor, where MAP21 has frame 103
  AJ28RCW  64 by 160 (2026-12-28) the corridor's wall in MAP28 (160 high): CO's lowest 160 under its cornice, blue to 120 over
                     the floor as in MAP21 and MAP25; AJ28RCQ 128 wide, AJINQ2 (the clock, the notice) there; AJ28RDC, the
                     corridor's side of AJ28RDR there; AJ28RGL, AJ28RWD and AJ28RNP stand on the same wall
  AJ28RNP  128 wide  NO DOORS / PAST THIS POINT, the plate on the corridor's west wall by the turnstile, on the wing's
                     side (CO, the corridor 160 high, hung from its ceiling; shift 32)
"""
import gfx_institute as GI
import gfx_longrun as LR
from gfx import Img, unpng, shade
from gfx_lefthanging import words
from gfx_quarter import narrow, narrow_width, BLUE_INK

ENAMEL = (244, 244, 238)


def calibration(old=False):
    """64 by 256: the hall's wall (EX, look 2) with the plate just over the doorway's head (96 over the floor).
    `old` (AJ28RSO, 2026-12-20: MAP21's hall NOW, the shut doorway's aged twin): the wall of look 3 (NOW's), the
    enamel yellowed, the ink faded, a screw gone and the plate hanging a dot low at that end, rust from its edge."""
    im = GI.on_wall(3 if old else 2, "EX", 64, 0)
    s = "CALIBRATION"
    w = narrow_width(s)
    x0 = 32 - w // 2
    y = im.h - 96 - 16
    ground, ink = ((214, 204, 170), (96, 104, 120)) if old else (ENAMEL, BLUE_INK)
    im.rect(x0 - 3, y + 1, x0 + w + 5, y + 13, (60, 60, 64))           # its shadow
    im.rect(x0 - 4, y, x0 + w + 4, y + 12, ground)
    im.frame(x0 - 4, y, x0 + w + 4, y + 12, ink, 1)
    narrow(im, s, x0, y + 4, ink)
    if old:
        for k in range(6):                                              # rust run from its lower edge
            im.set(x0 + w - 6, y + 12 + k, (120, 76, 44) if k < 4 else (100, 70, 48))
        im.rect(x0 + w + 2, y + 12, x0 + w + 5, y + 13, (52, 50, 46))   # the end hangs a dot low
        im.noise(3, 2861)
    return im


def shut_calibration(old=False):
    """64 by 96, AJ28RCD (THEN) and AJ28RCO (MAP21 NOW): the CALIBRATION doorway of MAP28's hall as MAP21 and MAP25 show
    it (2026-12-20): the Institute's double doors shut in it (MAP25's gate_face drawn 96 high, no plate: the sign is
    over the doorway), a small window and a push plate each, the meeting stiles, a kick plate. Old: the paint gone to
    khaki and flaking, the windows black and one cracked, rust from the push plates, dust in the panels."""
    alu = (196, 200, 204) if not old else (150, 146, 132)
    paint = (132, 154, 168) if not old else (128, 124, 100)
    im = Img(64, 96, alu)
    for k in range(2):
        a, b = 2 + 31 * k, 31 + 31 * k
        im.rect(a, 2, b, 96, paint)
        im.rect(a, 2, b, 3, shade(paint, 1.15))
        im.rect(b - 1, 2, b, 96, shade(paint, 0.8))
        im.rect(a + 7, 20, b - 7, 40, (40, 52, 62) if not old else (18, 18, 20))   # a small window each
        im.frame(a + 6, 19, b - 6, 41, alu, 1)
        px = a + 3 if k else b - 7
        im.rect(px, 50, px + 4, 68, alu)                                # push plates
        if old:
            for j in range(10):
                im.set(px + 1 + j % 2, 68 + j, (122, 74, 40))             # rust under them
    im.rect(31, 2, 33, 96, (40, 40, 44))                                # the meeting stiles
    im.rect(0, 84, 64, 92, shade(alu, 0.85))                            # kick plates
    im.rect(0, 92, 64, 96, (60, 62, 66))
    if old:
        import random
        rnd = random.Random(2862)
        for x, y in ((10, 21), (11, 23), (12, 24), (14, 27), (13, 30), (15, 33)):   # a crack across the west window
            im.set(x, y, (120, 124, 120))
        for _ in range(70):                                             # flaking paint
            x, y = rnd.randrange(3, 61), rnd.randrange(4, 84)
            if not (31 <= x <= 33):
                im.rect(x, y, x + rnd.randrange(1, 4), y + 1, (170, 164, 140))
        GI.grime(im, rnd, 10)
    im.noise(2, 2863 + old)
    return im


LOW = 160                                           # MAP28's corridor: its ceiling over its floor (MAP21's and MAP25's: 256)
CORNICE = 6                                         # the rows of a wall's cornice under the ceiling


def low_wall(part, w, shift=0):
    """w by 160: the Institute's wall `part` (look 2) in a corridor 160 high as it stands in one 256 high, on the floor: its
    lowest 160, so that CO turns blue at 120 over the floor as in MAP21 and MAP25 (2026-12-28; until then the 256 were
    hung from the ceiling and it turned blue at 24); the wall's cornice under the ceiling."""
    base = GI.on_wall(2, part, w, shift)
    im = Img(w, LOW)
    im.px = [list(p) for p in base.px[(base.h - LOW) * w:]]
    for i in range(CORNICE * w):
        im.px[i] = list(base.px[i])
    return im


def low_notices():
    """128 by 160: MAP11's clock and notice (gfx_institute.notices, look 2, a quarter to: AJINQ2) in that corridor: the wood
    as high as there (106), clock and notice between it and the cornice, the notice's lines 9 apart, not 10."""
    import gfx_clock
    im = low_wall("LB", 128)
    src = GI.notices(2, (11, 45))
    cy = 30                                                             # the middle of what is free over the wood
    for y in range(-17, 18):                                            # the clock, as it is
        for x in range(12, 49):
            if (x - 30) ** 2 + y * y <= 17.5 ** 2:
                im.px[(cy + y) * 128 + x] = list(src.px[(70 + y) * 128 + x])
    ground, ink = GI.PLATE[2]
    im.rect(56, cy - 20, 122, cy + 21, ground)
    im.frame(56, cy - 20, 122, cy + 21, GI.METAL[2], 1)
    for k, s in enumerate(("VISITORS", "BY", "APPOINTMENT", "ONLY")):
        GI.text(im, s, 89 - (len(s) * 6 - 1) // 2, cy - 16 + k * 9, ink, 1)
    return im


def no_doors():
    """128 by 160: the corridor's wall (CO, low_wall) with an enamel plate at eye height:
    NO DOORS / PAST THIS POINT, read from the corridor (from the door rest, the rig's doorway, RED's far side)."""
    im = low_wall("CO", 128, 32)
    top, bot = 160 - 104, 160 - 64                                      # z 64..104 over the floor
    im.rect(13, top + 1, 117, bot + 1, (60, 60, 64))
    im.rect(12, top, 116, bot, ENAMEL)
    im.frame(12, top, 116, bot, BLUE_INK, 1)
    im.rect(15, top + 3, 113, top + 4, BLUE_INK)                        # the blue rule
    for k, s in enumerate(("NO DOORS", "PAST THIS POINT.")):
        w = len(s) * 6 - 1
        words(im, s, 64 - w // 2, top + 9 + k * 14, BLUE_INK if k == 0 else (30, 30, 34))
    im.rect(15, bot - 4, 113, bot - 3, BLUE_INK)
    im.noise(1, 2851)
    return im


def lift_sign():
    """80 by 160: the corridor's wall (CO, low_wall) over the goods lift's doorway, MAP21's sign."""
    import post21
    im = low_wall(post21.LIFT_WAY_PART, 80, 48)
    GI.plate(im, post21.LIFT_WORDS, 40, 160 - post21.LIFT_HEAD - 15, 2)
    return im


def goods(out):
    """The goods door, 96 wide, as AJBOLT is high (its steel the lowest 96, laid from the door sector's ceiling, the
    floor when shut): AJBOLT's steel as two leaves, their seam in the middle. AJ28RGD (the 13th) as it is."""
    b = unpng(out["textures/AJBOLT.png"])
    im = Img(96, b.h)
    for y in range(b.h):
        for x in range(96):
            sx = x if x < 48 else x - 32               # two leaves: AJBOLT's left half, then its right
            im.px[y * 96 + x] = list(b.px[y * 64 + sx])
    top = b.h - 96                                    # the steel's top row
    im.rect(47, top + 3, 49, b.h - 3, (70, 74, 80))  # the seam
    return im


def sealed(out):
    """The goods door (goods()) sealed for the experiment on the 15th."""
    im = goods(out)
    top = im.h - 96
    paper = (226, 220, 196)
    im.rect(40, top + 10, 56, im.h - 10, paper)         # the strip pasted across it
    im.frame(40, top + 10, 56, im.h - 10, (190, 182, 160), 1)
    im.disc(48, top + 30, 6, (150, 40, 34))            # the stamp, sealing wax red
    im.disc(48, top + 30, 3, (186, 70, 58))
    ny = im.h - 76                                     # the notice: z 76..58, eye height
    im.rect(22, ny + 1, 75, ny + 19, (60, 60, 64))
    im.rect(21, ny, 74, ny + 18, ENAMEL)
    im.frame(21, ny, 74, ny + 18, BLUE_INK, 1)
    words(im, "SEALED", 48 - 17, ny + 3, (150, 40, 34))
    narrow(im, "EXPERIMENT 1", 48 - narrow_width("EXPERIMENT 1") // 2, ny + 11, BLUE_INK)
    im.noise(1, 2852)
    return im


def under(low, im, z):
    """`im` with its lowest `z` rows `low`'s lowest: two pictures of one width that both stand on the floor."""
    for i in range(z * im.w):
        im.px[(im.h - z) * im.w + i] = list(low.px[(low.h - z) * low.w + i])
    return im


def no_doors_beyond():
    """96 by 256: the corridor's wall (CO, shift 16) over the goods way with MAP21's sign NO DOORS BEYOND THIS POINT, on two
    lines: on one (gfx_institute.sign) it was 161 wide and the way's 96 cut it to "ORS BEYOND THIS" (seen 2026-12-28)."""
    import post21
    im = GI.on_wall(2, post21.NO_DOORS[3], 96, 16)
    ground, ink = GI.PLATE[2]
    y = im.h - post21.NO_DOORS[5] - 24                                # its foot where the one line's was
    im.rect(1, y, 95, y + 20, ground)
    im.frame(1, y, 95, y + 20, shade(ink, 0.8), 1)
    for k, s in enumerate(("NO DOORS BEYOND", "THIS POINT")):
        GI.text(im, s, 47 - (len(s) * 6 - 1) // 2, y + 3 + 9 * k, ink, 1)
    return im


def sealed_corridor(out):
    """MAP25's corridor wall over the sealed goods door: the sign's wall (no_doors_beyond), and up to 160 AJ28RSE as MAP28's
    corridor shows it under its ceiling."""
    im = under(unpng(out["textures/AJ28RSE.png"]), no_doors_beyond(), 160)
    im.rect(0, im.h - 160, 96, im.h - 158, (96, 92, 86))         # the panel's top edge, where MAP28's ceiling cuts it
    return im


def post_face(im):
    """The goods door's picture `im` as the post shows it, 276 high: the post's floor is 20 over the leaves' feet, its
    ceiling 256 over that; `im` with 20 more of its concrete under its top edge."""
    new = Img(96, 276)
    for y in range(276):
        src = y - 20 if y >= 24 else y if y < 4 else y + 4         # (the panel's top edge; more of its concrete; the rest)
        for x in range(96):
            new.px[y * 96 + x] = list(im.px[src * 96 + x])
    return new


def room_door_shut(out):
    """The check frame's room's door shut in a corridor 256 high (MAP21 THEN, MAP25): AJ28RDR's sign and leaf, their wall
    the corridor's of that height."""
    rd = unpng(out["textures/AJ28RDR.png"])
    return calibration_plate(rd, under(rd, GI.on_wall(2, "CO", 64, 0), 112))


def room_door_low(out):
    """AJ28RDR as MAP28's corridor shows it: the same leaf and sign, the wall over the doorway's head low_wall's."""
    rd = unpng(out["textures/AJ28RDR.png"])
    return calibration_plate(rd, under(rd, low_wall("CO", 64), 112))


def calibration_plate(rd, im):
    """AJ28RDR's (`rd`) plate CALIBRATION at its height over the floor on `im` (gfx_quarter.sign's rows)."""
    for y in range(33, 45):
        for x in range(*PLATE_X):
            im.px[(im.h - 160 + y) * 64 + x] = list(rd.px[y * 64 + x])
    return im


PLATE_X = (32 - narrow_width("CALIBRATION") // 2 - 4, 32 - narrow_width("CALIBRATION") // 2 + narrow_width("CALIBRATION") + 4)


def white_door():
    """MAP25's white shut door (gfx_institute.face on CO, its leaf 96 and the lintel over it) in MAP28's corridor, 160 high."""
    return under(GI.face(2, "CO", 32, ""), low_wall("CO", 64, 32), 100)


def room_door(out):
    sg = unpng(out["textures/AJ28SGN.png"])
    im = Img(64, 160)
    for y in range(48):
        for x in range(64):
            im.px[y * 64 + x] = list(sg.px[y * 64 + x])
    leaf, edge = (178, 186, 182), (120, 128, 126)
    im.rect(0, 48, 64, 160, leaf)
    for y in range(56, 160, 16):                       # the leaf's ribs: it rises into the head
        im.rect(2, y, 62, y + 1, edge)
    im.frame(0, 48, 64, 160, (90, 96, 96), 2)
    im.rect(0, 48, 64, 51, (70, 74, 76))               # the head's edge
    top = 160 - 64                                    # the plate: z 64 .. 36 over the floor
    im.rect(4, top + 1, 61, top + 25, (60, 60, 64))
    im.rect(3, top, 60, top + 24, ENAMEL)
    im.frame(3, top, 60, top + 24, BLUE_INK, 1)
    for k, s_ in enumerate(("DOOR HELD", "WHILE FRAME", "IS LIVE")):
        narrow(im, s_, 32 - narrow_width(s_) // 2, top + 3 + k * 7, BLUE_INK if k != 2 else (150, 40, 34))
    im.noise(1, 2853)
    return im


def make(out):
    out["textures/AJ28RDR.png"] = room_door(out).png()
    out["textures/AJ28RSE.png"] = sealed(out).png()
    out["textures/AJ28RNB.png"] = no_doors_beyond().png()
    out["textures/AJ28RSC.png"] = sealed_corridor(out).png()
    out["textures/AJ28RDS.png"] = room_door_shut(out).png()
    out["textures/AJ28RWD.png"] = white_door().png()
    out["textures/AJ28RCW.png"] = low_wall("CO", 64).png()
    out["textures/AJ28RCQ.png"] = low_notices().png()
    out["textures/AJ28RDC.png"] = room_door_low(out).png()
    gd = goods(out)
    gd.noise(1, 2854)
    out["textures/AJ28RGD.png"] = gd.png()
    out["textures/AJ28RGP.png"] = post_face(gd).png()
    out["textures/AJ28RSP.png"] = post_face(unpng(out["textures/AJ28RSE.png"])).png()
    out["textures/AJ28RC3.png"] = LR.calendar("EX", 2, 0, w=32, day="13").png()
    out["textures/AJ28RSG.png"] = calibration().png()
    out["textures/AJ28RSO.png"] = calibration(True).png()                  # (2026-12-20: MAP21 and MAP25's shut doorway)
    out["textures/AJ28RCD.png"] = shut_calibration().png()
    out["textures/AJ28RCO.png"] = shut_calibration(True).png()
    out["textures/AJ28RNP.png"] = no_doors().png()
    from gfx_opendoor_machine import lift_shut                             # MAP21's goods lift's doorway, shut
    out["textures/AJ28RGN.png"] = lift_shut(False).png()
    out["textures/AJ28RGL.png"] = lift_sign().png()
    # --- stage 2, the hill (tools/gfx_return_hill.py) ---
    import gfx_return_hill
    gfx_return_hill.make(out)
    # --- end of stage 2 ---
    import gfx_return_depot                     # STAGE 3: the depot's clock faces, the FITTERS plate, shelves, the rack
    gfx_return_depot.make(out)
    import gfx_return_dress                     # the dressing of parts 1 to 3 (2026-12-11): AJ28A...
    gfx_return_dress.make(out)
    import gfx_return_dressb                    # the dressing of the goods cellar and the exit (task map28-dress-b)
    gfx_return_dressb.make(out)
    import gfx_return_mends                     # the walk's mends (2026-12-26): the back lane's goods, the rubble, the lamps
    gfx_return_mends.make(out)


if __name__ == "__main__":
    o = {}
    make(o)
    print(sorted(o))
