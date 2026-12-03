"""MAP25's AFTER, look 1's own art (tools/gfx_look25_after.py calls make(out, S) after the base's): none. Look 1 wears
the IWAD's names only (tools/look25_after_1.py). This file is the hook's example for looks 2 and 3: copy it to
tools/gfx_look25_after_<n>.py and draw here what the look names, from Ajar's own pictures, e.g.

    from gfx import unpng
    from gfx_look25_after import rusted          # (dead, tarnished, age80, field, runs: the base's agers)

    def make(out, S):
        im = unpng(out["textures/AJICO3.png"])   # MAP11's corridor wall NOW (Ajar's own)
        out["textures/AJ1CO.png"] = rusted(im, 9001).png()

S is lv.AFTERSPEC: S["A"] (look25_after.AfterLook: what the look did), S["sky"], S["looks"]. Names: at most 8
letters, a prefix of the look's own (AJ1 is free; AJ0 is the base's). Never copy, filter or ship the IWAD's art.
"""


def make(out, S):
    pass
