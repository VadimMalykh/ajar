"""MAP25 "Open Door Policy": its notices (tools/map_opendoor.py hangs them). Beside every fire door, on each face, a
card on the wall: FIRE DOOR / KEEP SHUT, with the name of what lies beyond where the door leads off the corridor
(as MAP24's notice, gfx_lefthanging: a card pinned to the wall of the look and part it hangs on, the wall laid from
where the piece starts in its 64). NOW in look 3, THEN in look 2; NOW taken, the card goes with the wall (the
region's look names Doom's wall for it)."""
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


def make(out):
    import map_opendoor
    for name, (look, part, shift, label) in map_opendoor.NOTICES.items():
        out[f"textures/{name}.png"] = notice(look, part, shift, label).png()
