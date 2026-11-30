"""MAP25's machine hall's art (tools/map_opendoor_machine.py names them; PLAN.md, "MAP25, second version, part B"):
the notice (EXPERIMENT 1 TODAY at a quarter to) and the calendar (the 15th) by the hall's doorway THEN, on MAP11's
experiment hall wall (EX, look 2, shift 0); the hall's doors THEN in the passage, shut (MACHINE HALL on them, and a
lock plate with the picture of the key that opens them: PLAN.md "MAP25: the theatre without notices"); the LOANS plate
on the night room's wall beside the brass frame (AJXW2, as gfx_opendoor.night_wall draws it)."""
import gfx_longrun as LR
import map_opendoor_machine as MM
from gfx import Img, shade
from gfx_lefthanging import words
from gfx_opendoor import night_wall

ALU, INK, RED = (196, 200, 204), (36, 52, 96), (186, 40, 32)


def gate_face():
    """64 by 128: the institute's double doors, shut, painted, an aluminium edge, a small window and a push plate
    each, MACHINE HALL on a plate across them; below the push plates on the meeting stiles a brass lock plate, as the
    game's locked room doors have theirs (gfx_theatre.locked: a plate and a keyhole), with the picture of its key
    (the machine hall's, gfx_theatre25.hall_key, the HUD's icon) in place of a number."""
    import gfx_theatre25 as GT
    im = Img(64, 128, ALU)
    paint = (132, 154, 168)
    for k in range(2):
        a, b = 2 + 31 * k, 31 + 31 * k
        im.rect(a, 2, b, 128, paint)
        im.rect(a, 2, b, 3, shade(paint, 1.15))
        im.rect(b - 1, 2, b, 128, shade(paint, 0.8))
        im.rect(a + 7, 34, b - 7, 56, (40, 52, 62))               # a small window each
        im.frame(a + 6, 33, b - 6, 57, ALU, 1)
        im.rect(a + 3 if k else b - 7, 70, a + 7 if k else b - 3, 92, ALU)    # push plates
    im.rect(31, 2, 33, 128, (40, 40, 44))                          # the meeting stiles
    im.rect(8, 10, 56, 28, (240, 238, 228))                        # the plate
    im.frame(8, 10, 56, 28, INK, 1)
    words(im, "MACHINE", 32 - 41 // 2, 12, INK)
    words(im, "HALL", 32 - 23 // 2, 20, INK)
    im.rect(0, 124, 64, 128, (60, 62, 66))                         # the kick plate's shadow
    im.noise(2, 2611)
    brass = (206, 180, 96)                                         # gfx.BRASS, as the room doors' lock plates
    im.rect(19, 96, 45, 120, brass)
    im.frame(19, 96, 45, 120, (110, 88, 36), 1)
    GT.blit(im, GT.hall_key(), 21, 98, 22, 15)
    im.rect(31, 114, 33, 118, (30, 22, 10))                        # the keyhole
    return im


LOANS_LINES = [("LOANS", "r"), ("-", "r"), ("@CLOCK", None), ("CLOCKED", "b"), ("DOOR", "b"), ("-", "r"),
               ("TO THE", "b"), ("MACHINE", "b"), ("-", "r"), ("RETURN", "r")]
# what was lent drawn as well as named: the clocked door, to the machine (the ledger's one debt since 2026-11-30, PLAN.md
# "MAP25: the theatre without notices")
PICTURE_H = {"@CLOCK": 30}


def loans(out):
    """64 by 160 on the night room's wall: a card in a brass frame, LOANS, what was lent (drawn and named) and to where."""
    import gfx
    import gfx_theatre25 as GT
    im = Img(64, 160)
    im.px = [list(p) for p in night_wall().px]
    brass, card = (204, 170, 92), (236, 226, 196)
    x1, y1, x2 = 6, 12, 58
    y2 = y1 + 8 + sum(3 if s == "-" else PICTURE_H.get(s, 9) for s, c in LOANS_LINES)
    im.rect(x1 + 1, y1 + 1, x2 + 3, y2 + 3, (10, 10, 16))          # its shadow on the wall
    im.rect(x1 - 2, y1 - 2, x2 + 2, y2 + 2, brass)
    im.frame(x1 - 2, y1 - 2, x2 + 2, y2 + 2, shade(brass, 0.7), 1)
    im.rect(x1, y1, x2, y2, card)
    y = y1 + 5
    for s, c in LOANS_LINES:
        if s == "-":
            im.rect(16, y, 48, y + 1, RED)
            y += 3
            continue
        if s == "@CLOCK":
            GT.blit(im, gfx.clocked_door(), 32 - 9, y + 1, 18, 27)
        else:
            w = len(s) * 6 - 1
            words(im, s, 32 - w // 2, y, RED if c == "r" else INK)
        y += PICTURE_H.get(s, 9)
    im.noise(1, 2612)
    return im


def make(out):
    out[f"textures/{MM.NOTICE}.png"] = LR.notice("EX", 2, 0, words=LR.TODAY).png()
    out[f"textures/{MM.CALENDAR}.png"] = LR.calendar("EX", 2, 0, w=32, day="15").png()
    out[f"textures/{MM.GATE_FACE}.png"] = gate_face().png()
    out[f"textures/{MM.LOANS}.png"] = loans(out).png()
