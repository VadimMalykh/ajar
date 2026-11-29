"""MAP25 "Open Door Policy": its notices (tools/map_opendoor.py hangs them). Beside every fire door, on each face, a
card on the wall: FIRE DOOR / KEEP SHUT, with the name of what lies beyond where the door leads off the corridor
(as MAP24's notice, gfx_lefthanging: a card pinned to the wall of the look and part it hangs on, the wall laid from
where the piece starts in its 64). NOW in look 3, THEN in look 2; NOW taken, the card goes with the wall (the
region's look names Doom's wall for it).

The duct's own (map_opendoor.Level.duct, which wears MAP11's pump room): its stairwells' wall, 256 high (DUCT_TALL,
duct_tall), and NOW a dead lamp (DUCT_DEAD, duct_dead_lamp). The pipes' paint is the look's (tools/gfx_look25.py)."""
import gfx_institute as GI
from gfx_lefthanging import words


def notice(look, part, shift, label):
    im = GI.on_wall(look, part, 64, shift)
    red, ink, card = (186, 40, 32), (40, 52, 96), (240, 238, 228) if look == 2 else (222, 218, 200)
    lines = ([(label, ink), ("-", red)] if label else []) + [("FIRE DOOR", red), ("KEEP SHUT", red)]
    h = 8 + 10 * len(lines) - (3 if label else 0)
    x1, y1, x2 = 3, 72, 61
    y2 = y1 + h
    im.rect(x1 + 1, y1 + 1, x2 + 1, y2 + 1, (40, 40, 40))
    im.rect(x1, y1, x2, y2, card)
    im.frame(x1, y1, x2, y2, red, 1)
    y = y1 + 5
    for s, c in lines:
        if s == "-":
            im.rect(12, y - 2, 52, y - 1, red)
            y += 3
            continue
        w = len(s) * 6 - 1
        words(im, s, 32 - w // 2, y, c)
        y += 10
    im.disc(32, y1 - 0.5, 1.5, (80, 80, 84))
    return im


def duct_tall(look):
    """The duct's stairwells' wall (map_opendoor.DUCT_TALL), 256 high: MAP11's pump room wall (AJIPU<look>, 192) laid
    from the stairwell's ceiling as it is, its lower band going on down past row 164 (row r shows the wall's r - 64:
    the concrete's lines and ties and the tar's courses repeat every 32 and 64), so that the steps' walls, up to 240
    high, do not show it twice. MAP11's own wall is not changed."""
    from gfx import Img
    base = GI.wall(look, "PU")
    im = Img(64, 256)
    for r in range(256):
        src = r if r < 164 else r - 64
        im.px[r * 64:(r + 1) * 64] = [list(p) for p in base.px[src * 64:(src + 1) * 64]]
    return im


def duct_dead_lamp():
    """NOW, a dead lamp of the duct (map_opendoor.DUCT_DEAD): MAP11's pump room lamp (AJIKQ3), its glass dark."""
    im = GI.pump_lamp(3)
    glass, dark = [255, 232, 170, 255], (58, 54, 46)
    for i, p in enumerate(im.px):
        if p == glass:
            x, y = i % 64, i // 64
            im.px[i] = [v + (14 if (x + 2 * y) % 9 == 0 else 0) for v in dark] + [255]
    im.noise(3, 2531)
    return im


def make(out):
    import map_opendoor
    for name, (look, part, shift, label) in map_opendoor.NOTICES.items():
        out[f"textures/{name}.png"] = notice(look, part, shift, label).png()
    for look, name in map_opendoor.DUCT_TALL.items():
        out[f"textures/{name}.png"] = duct_tall(look).png()
    out[f"flats/{map_opendoor.DUCT_DEAD}.png"] = duct_dead_lamp().png()
