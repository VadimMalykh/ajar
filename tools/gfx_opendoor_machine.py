"""MAP25's machine hall's art (tools/map_opendoor_machine.py names them; PLAN.md, "MAP25, second version, part B" and
"MAP25: BLUE and the way out behind the machine"): the notice (EXPERIMENT 1 TODAY at a quarter to) and the calendar
(the 15th) by the hall's doorway THEN, on MAP11's experiment hall wall (EX, look 2, shift 0); the hall's doors THEN in
the passage (MACHINE HALL on them; they stand open); the desk's panel THEN, its two key switches (both empty, as at the
start since 2026-12-02; the first key in, the second switch empty; the second in, the first empty; both turned, the
lamp lit: MAP21's AJTHK2 is not touched); the steel safety shutter over the machine's frame THEN."""
import gfx_institute as GI
import gfx_longrun as LR
import map_opendoor_machine as MM
from gfx import Img, shade
from gfx_lefthanging import words

ALU, INK, RED = (196, 200, 204), (36, 52, 96), (186, 40, 32)


def gate_face():
    """64 by 128: the institute's double doors, painted, an aluminium edge, a small window and a push plate each,
    MACHINE HALL on a plate across them."""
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
    return im


def desk_panel(first, second, turned=False):
    """64 by 40, the desk's lower face THEN (MAP21's gfx_then.desk_panel(True), drawn again here): two key switches,
    1 and 2, and a lamp between them. `first`, `second`: that key is in its switch, upright, its bow in its tag's
    colour (the first's red, the second's the Institute's blue: tools/gfx_theatre25.py, first_key and hall_key); an
    empty switch shows its slot; `turned`: both keys turned a quarter to the right, the lamp lit."""
    import gfx_theatre25 as GT
    im = Img(64, 40, (150, 156, 160))
    im.noise(5, 2121)
    im.frame(0, 0, 64, 40, (84, 86, 90), 2)
    steel = (176, 180, 186)
    for cx, n, there, bow in ((16, 1, first, GT.FIRST_TAG), (48, 2, second, GT.TAG)):
        im.disc(cx, 22, 7, (60, 62, 66))
        im.disc(cx, 22, 5, (200, 196, 170))
        for k in range(n):                                          # its number as dots
            im.disc(cx - 3 * (n - 1) + 6 * k, 7, 1, INK)
        if not there:
            im.rect(cx - 1, 16, cx + 1, 28, (40, 40, 44))          # the empty slot
            continue
        if turned:                                                  # the key across, its bow to the right
            im.rect(cx - 5, 21, cx + 3, 23, steel)
            im.rect(cx + 3, 18, cx + 9, 26, bow)
            im.frame(cx + 3, 18, cx + 9, 26, shade(bow, 0.55), 1)
        else:                                                       # the key upright, its bow over the switch
            im.rect(cx - 1, 17, cx + 1, 26, steel)
            im.rect(cx - 4, 9, cx + 4, 17, bow)
            im.frame(cx - 4, 9, cx + 4, 17, shade(bow, 0.55), 1)
    if turned:
        im.disc(32, 22, 4, (120, 30, 20))
        im.disc(32, 22, 3, (255, 90, 60))                           # the lamp, lit
        im.disc(31, 21, 1, (255, 220, 200))
    else:
        im.disc(32, 22, 3, (110, 40, 30))                           # the lamp, dark
    return im


def shutter():
    """64 by 128: a steel safety shutter, grey slats with a darker joint every 8, a red and white warning band near
    its foot, two bolt heads at its sides."""
    im = Img(64, 128, (128, 132, 136))
    for y in range(0, 128, 8):
        im.rect(0, y, 64, y + 1, (84, 88, 92))
        im.rect(0, y + 1, 64, y + 2, (160, 164, 168))
    for x in range(0, 64, 16):                                      # the band: red and white stripes
        im.rect(x, 108, x + 8, 116, (190, 40, 32))
        im.rect(x + 8, 108, x + 16, 116, (230, 228, 220))
    for x in (4, 58):
        for y in (20, 84):
            im.disc(x + 1, y, 2, (70, 72, 76))
    im.noise(4, 2613)
    return im


def lift_leaf(pull):
    """36 by 108: one of the goods lift's two leaves (its doorway: tools/post21.py LIFT_WAY), the corridor's face of it,
    in the manner of MAP28's goods door (gfx_return.goods): steel, three ribs with their rivets, a slit of wired glass,
    the pull at the edge where the leaves meet (`pull`: "L" or "R", that edge in the picture). MAP25 and MAP28 show the
    two shut (lift_shut()); in MAP21 they stand open on the landing (gfx_then.lift_leaves)."""
    im = Img(36, 108, (70, 74, 80))
    steel, edge = (132, 140, 150), (70, 74, 80)
    im.rect(1, 1, 35, 107, steel)
    im.rect(1, 1, 35, 2, shade(steel, 1.2))
    im.rect(1, 1, 2, 107, shade(steel, 1.12))
    im.rect(34, 1, 35, 107, shade(steel, 0.8))
    for y in (10, 54, 94):                                         # the ribs, riveted
        im.rect(2, y, 34, y + 3, shade(steel, 0.78))
        im.rect(2, y, 34, y + 1, shade(steel, 1.1))
        for x in (6, 18, 30):
            im.disc(x, y + 1, 1.2, (206, 212, 220))
    im.rect(13, 21, 23, 47, edge)                                  # the glass, its wires
    im.rect(14, 22, 22, 46, (40, 52, 62))
    for y in range(26, 46, 5):
        im.rect(14, y, 22, y + 1, (72, 86, 96))
    im.rect(17, 22, 18, 46, (72, 86, 96))
    px = 24 if pull == "R" else 9                                  # the pull (clear of the seal's strip when shut)
    im.rect(px, 64, px + 3, 82, ALU)
    im.rect(px + 3, 65, px + 4, 83, shade(steel, 0.6))
    im.noise(1, 2621)
    return im


def lift_shut(sealed):
    """80 by 112: the goods lift's doorway filled, its two leaves shut between their stops, as MAP25 and MAP28 show it at
    the back of its reveal (post21.lift_shut). `sealed` (the 15th, in both maps): MAP28's goods door's paper strip across
    the seam with its stamp, and its notice SEALED / EXPERIMENT 1. The 14th's evening it was still in use (MAP21)."""
    from gfx_quarter import narrow, narrow_width
    im = Img(80, 112, (54, 57, 62))
    for x0, pull in ((4, "R"), (40, "L")):
        leaf = lift_leaf(pull)
        for y in range(108):
            for x in range(36):
                im.px[(y + 4) * 80 + x0 + x] = list(leaf.px[y * 36 + x])
    im.rect(39, 4, 41, 112, (40, 44, 50))                          # the seam
    if sealed:
        paper, enamel, blue = (226, 220, 196), (244, 244, 238), (36, 64, 140)
        im.rect(33, 10, 47, 104, paper)
        im.frame(33, 10, 47, 104, (190, 182, 160), 1)
        im.disc(40, 86, 5, (150, 40, 34))                          # the stamp, sealing wax red
        im.disc(40, 86, 2.5, (186, 70, 58))
        im.rect(14, 37, 67, 55, (60, 60, 64))                      # the notice: z 76..58, eye height (as MAP28's)
        im.rect(13, 36, 66, 54, enamel)
        im.frame(13, 36, 66, 54, blue, 1)
        words(im, "SEALED", 40 - 17, 39, (150, 40, 34))
        narrow(im, "EXPERIMENT 1", 40 - narrow_width("EXPERIMENT 1") // 2, 47, blue)
        im.noise(1, 2622)
    return im


def make(out):
    out[f"textures/{MM.NOTICE}.png"] = LR.notice("EX", 2, 0, words=LR.TODAY).png()
    out[f"textures/{MM.CALENDAR}.png"] = LR.calendar("EX", 2, 0, w=32, day="15").png()
    out[f"textures/{MM.GATE_FACE}.png"] = gate_face().png()
    out[f"textures/{MM.PANEL_NONE}.png"] = desk_panel(False, False).png()
    out[f"textures/{MM.PANEL}.png"] = desk_panel(True, False).png()
    out[f"textures/{MM.PANEL_SECOND}.png"] = desk_panel(False, True).png()
    out[f"textures/{MM.PANEL_ON}.png"] = desk_panel(True, True, turned=True).png()
    out[f"textures/{MM.SHUTTER_TEX}.png"] = shutter().png()
    # MAP21's security post and the corridor's first stretch THEN (PLAN.md, "MAP25: the machine hall's surroundings as
    # MAP21's"): its signs, the notice by the turnstile, the shut doors, drawn as MAP21's are, in MAP25's own names
    for nm, (n, part, words, sh, w, head) in MM.SIGNS.items():
        out[f"textures/{nm}.png"] = GI.sign(n, part, words, sh, w, head).png()
    out[f"textures/{MM.POST_NOTICE}.png"] = LR.notice("AR", 2, 8, words=LR.TODAY).png()     # (the day: as the hall's)
    out[f"textures/{MM.LIFT_FACE}.png"] = lift_shut(True).png()                    # the goods lift's leaves, sealed
    for sh, nm in MM.FACES.items():
        out[f"textures/{nm}.png"] = GI.face(2, "CO", sh, "").png()
