"""MAP28's dressing of parts 1 to 3 (2026-12-11; tools/dress28.py, PLAN.md "MAP28: the dressing of parts 1 to 3"): its
pictures, AJ28A.... Called from gfx_return.make.
  AJ28ALU                    (flat) the hall's ceiling fitting unlit, the 15th's (the 13th's is AJLITE): the same frame,
                             its diffuser grey glass, the tube dark behind it
THE EAST STEPS NOW (map_return_hill.east_steps_now): a worn path up the rock
  AJ28AEP                    (flat) the treads: trodden earth, pebbles, the grass growing in from the sides in tufts
  AJ28AWR                    (flat) MAP07's rock (AJ7XR) with weeds in its cracks, round the boulders' feet
  AJ28ARK                    (texture and flat) the rock itself, worn: no courses, blotched grey (AJ7XR's tone), cracks
                             running every way, lichen; the risers' faces and the boulders all over
THE WRECK (map_return_hill.deck_pieces, wreck_beside): the footbridge down in three lengths, THEN fresh, NOW forty years on
  AJ28ASP, AJ28ASQ           the breaks' faces (the lengths' sides, 64 by 16, laid from the top): the planks' ends
                             snapped, splinters standing out, the joist's end under them; THEN pale new wood, NOW grey
                             and mossed
  AJ28ASC                    (flat) THEN: the planks where a charge sat, scorched black from the middle, charred cracks
  AJ28APT, AJ28APN           a snapped trestle post's sides (16 by 64, from its top): the break splintered pale at the
                             top, the sawn post under it, a bolt hole; NOW grey, moss at the foot
THE DOOR REST (dress28.rest: MAP28's door rests and MAP22's under the fitters' tag; two trestles and a rail, timber):
  AJ28ART                    the rail's face and the trestles' heads (a 3D floor's sides, 8 high): planed timber, the
                             felt pad along its top, on which a door leans, its lower arris in shadow
  AJ28ARS                    the stretchers' faces (6 high): rough sawn timber, no pad
  AJ28ALG                    a leg's sides (8 by 64, the top at the rail's top): sawn timber, the grain along it, the
                             foot darker where the floor's dirt has got at it, a bolt where the stretcher meets it
  AJ28ARF                    (flat) the rail's underside and top, the legs' ends: planks
"""
import random

from gfx import Img, shade, unpng


def fitting_unlit():
    """AJLITE (gfx.py) switched off: the frame and the bar the same, the diffuser milky grey, darker toward the edges."""
    im = Img(64, 64, (96, 98, 104))
    im.noise(4, 34)
    for y in range(8, 56):
        for x in range(8, 56):
            d = min(x - 8, 55 - x, y - 8, 55 - y)
            im.set(x, y, shade((150, 152, 156), 0.78 + 0.012 * min(d, 16)))
    im.rect(14, 12, 18, 52, (128, 130, 134))                    # the tube's shadow through the glass
    im.rect(46, 12, 50, 52, (128, 130, 134))
    im.frame(8, 8, 56, 56, (60, 62, 68), 2)
    im.rect(31, 8, 33, 56, (110, 110, 112))
    return im


WOOD, PAD = (140, 96, 56), (60, 70, 52)        # gfx_night's: the night lab's stand


def rail_face(pad):
    """The rail's face (64 by 8; pad) or a stretcher's (64 by 6): the grain along it, knots, the arrises."""
    r = random.Random(2860 + pad)
    h = 8 if pad else 6
    im = Img(64, h, WOOD)
    streak = [r.uniform(0.9, 1.08) for _ in range(h)]
    for y in range(h):
        for x in range(64):
            im.set(x, y, shade(WOOD, streak[y] * r.uniform(0.95, 1.04) * (1.08 if pad else 0.95)))
    for kx in (r.randrange(6, 26), r.randrange(36, 58)):                 # knots
        im.set(kx, h // 2, shade(WOOD, 0.55))
        im.set(kx + 1, h // 2, shade(WOOD, 0.62))
    if pad:
        im.rect(0, 0, 64, 2, PAD)                                       # the felt pad on its top
        im.rect(0, 1, 64, 2, shade(PAD, 0.8))
    else:
        im.rect(0, 0, 64, 1, shade(WOOD, 1.15))                         # the top arris, catching the light
    im.rect(0, h - 1, 64, h, shade(WOOD, 0.55))                         # the lower arris, in shadow
    return im


def leg_side():
    """A leg's side, 8 by 64: sawn timber, the grain down it; the bolt where the stretcher meets it (rows 32..38, the
    stretcher 22..28 over the floor: the rail's top at row 0, 60 over it), its foot darkened by the floor."""
    r = random.Random(2863)
    im = Img(8, 64, WOOD)
    streak = [r.uniform(0.86, 1.04) for _ in range(8)]
    for y in range(64):
        for x in range(8):
            f = streak[x] * r.uniform(0.95, 1.04) * (0.9 - 0.25 * max(0, y - 50) / 10)
            im.set(x, y, shade(WOOD, f))
    im.rect(0, 0, 8, 1, shade(WOOD, 0.6))                               # under the rail
    im.disc(4, 35, 1, (70, 70, 74))                                     # the stretcher's bolt
    im.set(4, 35, (150, 150, 156))
    return im


def wood_flat():
    """The rail's underside, the legs' ends (64 by 64): planks along x, their joints dark."""
    r = random.Random(2864)
    im = Img(64, 64, WOOD)
    for k in range(8):
        base = shade(WOOD, r.uniform(0.82, 1.0))
        for y in range(8 * k, 8 * k + 8):
            for x in range(64):
                im.set(x, y, shade(base, r.uniform(0.94, 1.05)))
        im.rect(0, 8 * k + 7, 64, 8 * k + 8, shade(WOOD, 0.5))
        j = r.randrange(64)
        im.rect(j, 8 * k, j + 1, 8 * k + 7, shade(WOOD, 0.5))
    return im


GRASS = (78, 112, 52)
EARTH = (104, 84, 60)


def tuft(im, r, x, y, n, c=GRASS, h=4):
    """A tuft of grass or weeds about (x, y): n blades, each a short stroke up to h long, the flat wrapping."""
    for _ in range(n):
        bx, by = x + r.randint(-3, 3), y + r.randint(-3, 3)
        d = r.choice((-1, 0, 1))
        for k in range(r.randint(2, h)):
            im.set((bx + d * k // 2) % im.w, (by - k) % im.h, shade(c, r.uniform(0.7, 1.25)))


def path_flat():
    """The treads (64 by 64): trodden earth, darker in the middle where the feet go, pebbles, tufts at the edges."""
    r = random.Random(2866)
    im = Img(64, 64, EARTH)
    for y in range(64):
        for x in range(64):
            im.set(x, y, shade(EARTH, r.uniform(0.85, 1.08)))
    for _ in range(40):                                                 # pebbles
        x, y = r.randrange(64), r.randrange(64)
        c = shade((128, 122, 112), r.uniform(0.8, 1.15))
        im.set(x, y, c)
        im.set((x + 1) % 64, y, shade(c, 0.8))
        im.set(x, (y + 1) % 64, shade(c, 0.6))
    for _ in range(9):                                                  # grass come in
        tuft(im, r, r.randrange(64), r.randrange(64), r.randint(5, 9))
    return im


def rock():
    """Worn natural rock, 64 by 64, wrapping: three scales of blotches about AJ7XR's grey (68, 68, 70), a few cracks
    wandering across, lichen in spots."""
    r = random.Random(2868)

    def layer(n, amp):
        g = [[r.uniform(-amp, amp) for _ in range(n)] for _ in range(n)]

        def at(x, y):
            fx, fy = x * n / 64, y * n / 64
            i, j = int(fx), int(fy)
            u, v = fx - i, fy - j
            u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v)
            a, b = g[j % n][i % n], g[j % n][(i + 1) % n]
            c, d = g[(j + 1) % n][i % n], g[(j + 1) % n][(i + 1) % n]
            return (a * (1 - u) + b * u) * (1 - v) + (c * (1 - u) + d * u) * v
        return at

    ls = [layer(4, 0.22), layer(8, 0.14), layer(16, 0.08)]
    im = Img(64, 64, (74, 74, 76))
    for y in range(64):
        for x in range(64):
            f = 1.0 + sum(l(x, y) for l in ls) + r.uniform(-0.05, 0.05)
            im.set(x, y, shade((70, 70, 71), f))
    for _ in range(4):                                              # cracks: thin, wandering, fading out
        x, y = r.randrange(64), r.randrange(64)
        dx = r.choice((-1, 1))
        n = r.randint(10, 26)
        for k in range(n):
            f = 0.62 + 0.25 * abs(k - n / 2) / (n / 2)
            px, py = x % 64, y % 64
            c = im.px[py * 64 + px]
            im.set(px, py, shade((c[0], c[1], c[2]), f))
            x += dx if r.random() < 0.75 else 0
            y += r.choice((-1, 0, 0, 1))
    for _ in range(10):                                             # lichen
        x, y = r.randrange(64), r.randrange(64)
        for _ in range(r.randint(4, 10)):
            im.set((x + r.randint(-2, 2)) % 64, (y + r.randint(-2, 2)) % 64, shade((112, 118, 84), r.uniform(0.8, 1.1)))
    return im


def weeds_flat(out):
    """MAP07's rock flat (AJ7XR, 128 by 128) with weeds in it: the same pixels under them, so that it meets the rock
    floor round it without a seam."""
    r = random.Random(2867)
    im = unpng(out["flats/AJ7XR.png"])
    for _ in range(26):
        x, y = r.randrange(128), r.randrange(128)
        tuft(im, r, x, y, r.randint(6, 12), GRASS if r.random() < 0.7 else (96, 104, 46), 5)
    return im


FRESH, OLD = (170, 128, 82), (126, 122, 112)        # the deck's timber THEN (new) and NOW (forty years grey)
SPLIT, SPLIT_OLD = (226, 196, 150), (150, 146, 134)  # its broken wood, inside: pale THEN, gone grey NOW
MOSS = (70, 96, 50)


def splinters(now):
    """A break's face, 64 by 16: three planks' ends (rows 0..5) over the dark under the deck, the joist's end (a beam
    16 wide, rows 6..16) at x 24..40; splinters standing up and hanging down from the planks, pale inside."""
    r = random.Random(2870 + now)
    wood, split = (OLD, SPLIT_OLD) if now else (FRESH, SPLIT)
    im = Img(64, 16, (26, 26, 24) if now else (22, 20, 18))
    for x in range(64):
        for y in range(6, 16):
            if r.random() < 0.2:
                im.set(x, y, shade((50, 50, 46), r.uniform(0.7, 1.1)))
    for x0 in range(0, 64, 13):                                     # the planks' ends, a gap between
        for x in range(x0, min(64, x0 + 12)):
            top = r.choice((0, 0, 1, 1, 2))
            bot = 5 + r.choice((0, 0, 1, 2, 3))                     # splinters hanging under the break
            for y in range(top, bot):
                c = split if r.random() < 0.55 else wood
                im.set(x, y, shade(c, r.uniform(0.8, 1.1) * (0.8 if y >= 5 else 1.0)))
        im.set(x0 + r.randrange(12), 0, shade(split, 1.05))
    for y in range(6, 16):                                          # the joist's end, its grain's rings
        for x in range(24, 40):
            d = abs(x - 32) + abs(y - 11)
            im.set(x, y, shade(split if d % 4 else wood, r.uniform(0.85, 1.05)))
    im.frame(24, 6, 40, 16, shade(wood, 0.6), 1)
    if now:
        for _ in range(60):
            im.set(r.randrange(64), r.randrange(16), shade(MOSS, r.uniform(0.6, 1.2)))
    return im


def scorch():
    """The new planks scorched where a charge sat (64 by 64): boards along y as the deck's, black in the middle going
    brown outward, the grain cracked across in the char, soot fanned out."""
    r = random.Random(2872)
    im = Img(64, 64, FRESH)
    for x0 in range(0, 64, 13):
        base = shade(FRESH, r.uniform(0.85, 1.05))
        for x in range(x0, min(64, x0 + 12)):
            for y in range(64):
                im.set(x, y, shade(base, r.uniform(0.93, 1.06)))
        im.rect(x0 + 12, 0, x0 + 13, 64, shade(FRESH, 0.4))
    for y in range(64):
        for x in range(64):
            d = ((x - 30) ** 2 + (y - 34) ** 2) ** 0.5 + r.uniform(-4, 4)
            if d < 30:
                f = max(0.08, d / 30) ** 1.4
                c = im.px[y * 64 + x]
                im.set(x, y, shade((c[0], c[1], c[2]), f))
    for _ in range(16):                                             # cracks in the char, across the grain
        x, y = r.randrange(14, 46), r.randrange(18, 50)
        for k in range(r.randint(3, 7)):
            im.set(x + k, y + r.choice((0, 0, 1)), (8, 6, 6))
    return im


def post_side(now):
    """A snapped trestle post's side, 16 by 64 from its top: the break (rows 0..8) a jag of pale splinters, the sawn
    timber under it, the bolt hole where the brace was, the cable's rusted clip; NOW grey, moss rising from the foot."""
    r = random.Random(2874 + now)
    wood, split = (OLD, SPLIT_OLD) if now else (FRESH, SPLIT)
    im = Img(16, 64, wood)
    streak = [r.uniform(0.86, 1.06) for _ in range(16)]
    for y in range(64):
        for x in range(16):
            im.set(x, y, shade(wood, streak[x] * r.uniform(0.94, 1.05)))
    for x in range(16):                                             # the break: splinters, the sky's dark between
        top = r.choice((0, 1, 2, 3, 5, 7))
        for y in range(0, top):
            im.set(x, y, (24, 24, 22))
        for y in range(top, min(64, top + r.randint(3, 7))):
            im.set(x, y, shade(split, r.uniform(0.85, 1.1)))
    im.disc(8, 24, 2, (30, 26, 22))                                 # the brace's bolt hole
    im.rect(0, 15, 16, 16, shade(wood, 0.6))
    if now:
        for _ in range(120):
            y = 63 - int(r.random() ** 2 * 40)
            im.set(r.randrange(16), y, shade(MOSS, r.uniform(0.6, 1.2)))
    return im


def make(out):
    out["flats/AJ28ALU.png"] = fitting_unlit().png()
    out["flats/AJ28AEP.png"] = path_flat().png()
    out["flats/AJ28AWR.png"] = weeds_flat(out).png()
    out["textures/AJ28ARK.png"] = out["flats/AJ28ARK.png"] = rock().png()
    out["textures/AJ28ASP.png"] = splinters(False).png()
    out["textures/AJ28ASQ.png"] = splinters(True).png()
    out["flats/AJ28ASC.png"] = scorch().png()
    out["textures/AJ28APT.png"] = post_side(False).png()
    out["textures/AJ28APN.png"] = post_side(True).png()
    out["textures/AJ28ART.png"] = rail_face(True).png()
    out["textures/AJ28ARS.png"] = rail_face(False).png()
    out["textures/AJ28ALG.png"] = leg_side().png()
    out["flats/AJ28ARF.png"] = wood_flat().png()
