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
  AJ28RDR  64 by 160 the rig's room's door, laid from the corridor's ceiling (upper unpegged): over the head (48) the
                     lab's CALIBRATION sign (gfx_quarter's AJ28SGN), below it the rising leaf (112) with its enamel plate
                     DOOR HELD / WHILE RIG / IS LIVE at eye height
  AJ28RNP  128 wide  NO DOORS / PAST THIS POINT, the plate on the corridor's west wall by the turnstile, on the wing's
                     side (CO, the corridor 160 high, hung from its ceiling; shift 32)
"""
import gfx_institute as GI
import gfx_longrun as LR
from gfx import Img, unpng
from gfx_lefthanging import words
from gfx_quarter import narrow, narrow_width, BLUE_INK

ENAMEL = (244, 244, 238)


def calibration():
    """64 by 256: the hall's wall (EX, look 2) with the plate just over the doorway's head (96 over the floor)."""
    im = GI.on_wall(2, "EX", 64, 0)
    s = "CALIBRATION"
    w = narrow_width(s)
    x0 = 32 - w // 2
    y = im.h - 96 - 16
    im.rect(x0 - 3, y + 1, x0 + w + 5, y + 13, (60, 60, 64))           # its shadow
    im.rect(x0 - 4, y, x0 + w + 4, y + 12, ENAMEL)
    im.frame(x0 - 4, y, x0 + w + 4, y + 12, BLUE_INK, 1)
    narrow(im, s, x0, y + 4, BLUE_INK)
    return im


def no_doors():
    """128 by 160: the corridor's wall (CO, look 2, hung from its ceiling at 160) with an enamel plate at eye height:
    NO DOORS / PAST THIS POINT, read from the corridor (from the door rest, the rig's doorway, RED's far side)."""
    base = GI.on_wall(2, "CO", 128, 32)
    im = Img(128, 160)
    for y in range(160):
        for x in range(128):
            im.px[y * 128 + x] = list(base.px[y * 128 + x])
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
    for k, s_ in enumerate(("DOOR HELD", "WHILE RIG", "IS LIVE")):
        narrow(im, s_, 32 - narrow_width(s_) // 2, top + 3 + k * 7, BLUE_INK if k != 2 else (150, 40, 34))
    im.noise(1, 2853)
    return im


def make(out):
    out["textures/AJ28RDR.png"] = room_door(out).png()
    out["textures/AJ28RSE.png"] = sealed(out).png()
    gd = goods(out)
    gd.noise(1, 2854)
    out["textures/AJ28RGD.png"] = gd.png()
    out["textures/AJ28RC3.png"] = LR.calendar("EX", 2, 0, w=32, day="13").png()
    out["textures/AJ28RSG.png"] = calibration().png()
    out["textures/AJ28RNP.png"] = no_doors().png()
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


if __name__ == "__main__":
    o = {}
    make(o)
    print(sorted(o))
