"""MAP22's rooms on their side (tools/side22.py): the lamp on the table by room 106's bed, as a body, and the turned
copies' baked faces (tools/onside.py, bake: textures/AJSM0000, AJSV0000 on), one per face of a turned place.

  textures/AJSDLS flats/AJSDLB        the lamp: its sides, 16 x 24, and its underside

(The side labs' own pictures, AJSD.. and AJSLA0, went with the labs on 2026-12-22: PLAN.md, "The side labs taken out".)"""
from gfx import Img
import onside


def make(out):
    ls = Img(16, 24, (255, 240, 170))
    ls.frame(0, 0, 16, 24, (120, 100, 50), 2)
    ls.rect(6, 4, 10, 20, (255, 255, 235))
    out["textures/AJSDLS.png"] = ls.png()
    lb = Img(16, 16, (255, 250, 210))
    lb.frame(0, 0, 16, 16, (120, 100, 50), 2)
    out["flats/AJSDLB.png"] = lb.png()
    onside.bake(out)
