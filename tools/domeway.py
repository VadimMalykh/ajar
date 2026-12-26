"""The way round the dome's door in the observatory of MAP10 (NOW) and MAP22 (NOW and THEN): the mouth in the library's
west wall, x 1584..1600, y 1320..1384, of the passage from the top of the dome's stair (PLAN.md, "MAP22: key 2 is needed:
the way round the dome's door is bolted on the dome's side"). It was a plain opening until 2026-12-25, and the dome was
come into by it without key 2.

Now a steel door stands in it, bolted at its foot on the passage's side: the way out of the dome, never the way in. One
place, so built once, for both maps:

  MAP22   shut at both times (the bolt shot); map22.zs, AjarRoundBolt, answers every USE at it and moves it
  MAP10   shut, as MAP22's NOW at its start, by the same thing (one time only; PLAN.md, "MAP10: key 2 is needed: the same
          door shut and bolted in the way round the dome's"). From 2026-12-25 to 2026-12-26 it stood open there

Up, the leaf hangs at the opening's head, TOP over the floor (the plain opening's height, ajarmap.DOOR_H), under the
passage's and the library's porch's 128, so that its foot with the bolt drawn is seen over the way. The pictures:
gfx_domeway.py. In the plain level (AJAR_OBSERVATORY=0) the leaf is ajarmap's."""
import ajarmap

A, B, OUT, THICK = (1600, 1320), (1600, 1384), (-1, 0), 16      # its mouth in the library; out, into the passage
TOP = ajarmap.DOOR_H
TID = 2216                              # the bolt (a long cause; MAP22's stands THEN), which moves the leaf, or both, itself
BOLT_T = 20673                          # AjarRoundBolt (map22.zs)


def tex(then, what):
    """Its faces: "L" towards the library, "S" towards the passage with the bolt shot, "D" with it drawn."""
    return f"AJ22V{'T' if then else 'N'}{what}"


def leaf(S, *, then, look, light=170):
    """The door in map (or copy) S: shut with its bolt shot, moved by AjarRoundBolt (bolt(), below). `look`: the
    observatory's pictures are on."""
    a, b = A, B
    c, d = ((p[0] + OUT[0] * THICK, p[1] + OUT[1] * THICK) for p in (a, b))
    S.sector([a, b, d, c], floor=0, ceil=0, light=light, wall=ajarmap.bolt_face(64), ftex="AJTRIMF",
             ctex="AJTRIMF")
    use = dict(special=130, args=(TID,), playeruse=True, repeatspecial=True)
    S.line(a, b, exact=True, **use, **(dict(upper=tex(then, "L")) if look else {}))
    S.line(c, d, exact=True, **use, **(dict(upper=tex(then, "S"), user_drawn=tex(then, "D")) if look else {}))
    for p, q in ((a, c), (b, d)):
        S.line(p, q, mid="AJTRIM", dontpegbottom=True)


def bolt(St):
    """The bolt, one thing, in the middle of the leaf: MAP22's St is its THEN, and the thing moves both leaves; MAP10's the
    level itself."""
    St.thing(A[0] + OUT[0] * THICK / 2, (A[1] + B[1]) / 2, BOLT_T, id=TID, args=(2, 0, 0, 0, 0))
