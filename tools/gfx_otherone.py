"""The store's arcade's gate shut (task other-one, 2026-12-20; PLAN.md, "The other one in the town"): AJ30GB, a pair of
board doors 128 by 160 in the High Street's west front between the store's corner and THE ARCADE's mouth
(tools/map_secondfix_town.other_gate). Every time but MAP30 NOW shows them there, MAP29's THEN too; NOW has MAP08's
iron gate in the same opening (tools/other30.py). AFTER ages them as a sign (tools/after30.py KIND_OTHER).

Two leaves of upright tongued boards, each held by three ledges and two braces (the braces rising to the hinge side, as
a carpenter hangs them), black strap hinges on the jambs' side, a hasp and a padlock where the leaves meet, the paint
the yard gates' brown gone dull and the boards' feet darkened by the street's wet."""
import random

from gfx import Img, shade

W, H = 128, 160
PAINT = (88, 66, 46)                    # (gfx_secondfix_town.lane_door's yard gate's brown, a shade duller)
IRON = (34, 33, 32)


def leaf(im, x1, x2, hinge_left, seed):
    """One leaf x1..x2 (the full height): boards, ledges, braces, the strap hinges on its hinge side."""
    rnd = random.Random(seed)
    for x in range(x1, x2, 8):                                         # the boards, each its own shade
        c = shade(PAINT, rnd.uniform(0.9, 1.08))
        im.rect(x, 0, min(x + 8, x2), H, c)
        im.rect(x, 0, x + 1, H, shade(PAINT, 0.55))                   # the joint
        im.rect(min(x + 7, x2 - 1), 0, min(x + 8, x2), H, shade(PAINT, 0.8))
    ledges = (14, 74, 134)
    for y in ledges:                                                   # the ledges, lit on top, shadowed under
        im.rect(x1 + 2, y, x2 - 2, y + 10, shade(PAINT, 1.12))
        im.rect(x1 + 2, y, x2 - 2, y + 1, shade(PAINT, 1.3))
        im.rect(x1 + 2, y + 10, x2 - 2, y + 12, shade(PAINT, 0.5))
    for ya, yb in ((ledges[0] + 10, ledges[1]), (ledges[1] + 10, ledges[2])):   # the braces between them
        for y in range(ya, yb):
            f = (y - ya) / (yb - ya)
            # rising towards the hinge side: low at the meeting edge, high at the hinges
            xc = x1 + 6 + f * (x2 - x1 - 18) if not hinge_left else x2 - 12 - f * (x2 - x1 - 18)
            xc = int(xc)
            im.rect(xc, y, xc + 9, y + 1, shade(PAINT, 1.06))
            im.rect(xc + 9, y, xc + 10, y + 1, shade(PAINT, 0.55))
    for y in (ledges[0] + 3, ledges[2] + 3):                          # the strap hinges over the top and foot ledges
        xs, xe = (x1, x1 + 34) if hinge_left else (x2 - 34, x2)
        im.rect(xs, y, xe, y + 5, IRON)
        tip = xe - 3 if hinge_left else xs
        im.rect(tip, y - 1, tip + 3, y + 6, IRON)
        for xb in range(xs + 5, xe - 3, 9):
            im.set(xb, y + 2, (78, 76, 72))                            # the bolts' heads
        knuckle = x1 if hinge_left else x2 - 3
        im.rect(knuckle, y - 3, knuckle + 3, y + 8, shade(IRON, 1.3))


def boards():
    im = Img(W, H, PAINT)
    leaf(im, 0, 64, True, 3101)
    leaf(im, 64, 128, False, 3102)
    im.rect(63, 0, 65, H, (20, 16, 12))                               # where the leaves meet: a dark seam
    im.rect(56, 82, 72, 88, IRON)                                     # the hasp over the seam, the staple
    im.rect(60, 80, 68, 82, IRON)
    im.rect(61, 89, 67, 98, (58, 56, 52))                             # the padlock hanging from it
    im.rect(62, 86, 66, 89, (58, 56, 52))
    im.set(64, 94, (20, 20, 20))
    rnd = random.Random(3103)
    for _ in range(160):                                              # the paint worn to grey wood here and there
        x, y = rnd.randrange(0, W), rnd.randrange(0, H)
        im.rect(x, y, x + rnd.randint(1, 3), y + 1, shade((120, 112, 98), rnd.uniform(0.85, 1.05)))
    for y in range(H - 22, H):                                        # the feet darkened by the street's wet
        f = 1.0 - 0.3 * (y - (H - 22)) / 22
        for x in range(W):
            p = im.px[y * W + x]
            im.px[y * W + x] = list(shade(p[:3], f)) + [255]
    im.rect(0, 0, W, 2, shade(PAINT, 0.45))                           # the head's shadow under the trim
    im.noise(4, 3104)
    return im


def make(out):
    out["textures/AJ30GB.png"] = boards().png()
