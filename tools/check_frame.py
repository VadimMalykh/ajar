"""MAP28's calibration room dressed (PLAN.md, "MAP28: the check frame and rig 2, as built"; STORY.md, "How a time door
reaches"): the clock department's CHECK FRAME round the frame the clocked door is hung in, its check trays, its two
calendars; and rig 2, the bench machine stood down, with its cage. One function for MAP28 (tools/map_return.py) and the lab
QUARTER (tools/map_quarter.py): the room is the same, 256 square and 160 high.

  dress(c, R, room, floor, light)    the room R in copy c (SIDE, the 15th; THEN, the 13th), its two bodies, their things
                                     (called before the frame in the east wall is made: a line faces the sector that is
                                     there first, and a frame is used from its front only; asserted)

Places, from the room's south-west corner (its door in the west wall at y 96..160, the frame in the east wall likewise):
  the check frame   on the east wall (rig_body size "C"): two posts 32 wide, 24 deep, 128 high at y 56..88 and 168..200, the
                    head between them 16 deep with the plate; the doorway's 64 keeps 8 of wall each side, so that a
                    hung leaf stands open past square
  the check trays   south of it, y 8..56: a cabinet 24 deep and 36 high, on it the rack, IN over OUT
  the calendars     north of it, y 200..256, and on the west wall, y 160..192 (seen through the leaf from the door)
  rig 2             on the south wall by the door, x 16..144 (rig_body size "H"; 16 off the west wall, so that the nook
                    beside its cage is 48 wide and not 32): wings 56 deep and 128 high, the hatch 64 by 56 over a plinth 24 high; the cage before it to y 80. There it stands beside the
                    line from the door to the trays, and south of the line through the leaf to the west calendar; the
                    way from the door to the frame (y 112..144) keeps 32 from it
  glows             (MAP28, the 13th) a lamp's pool on the room's floor: dress28.glow's features
  the catch pole    on the south wall between rig 2 and the trays, 62 over the floor
"""
import ajarmap
import dress28
import gfx_quarter as GQ
import rig_body

PART_T = 20920                              # AjarBenchPart (src/zscript/checkframe.zs), args[0] its frame
CAGE, POLE, TRAYS_IN, TRAYS_OUT, FITTINGS, UNWIRED, LAMP = range(7)
CABINET = 36                                # the trays' cabinet, high
CAGE_FRONT = 80                             # the cage's front from the wall
POLE_UP = 62
BARE = 20                                   # the 13th: the open posts' base


def part(c, p, facing, k, z=0):
    c.thing(*p, PART_T, angle=facing, args=(k,) if k else (), **({"height": z} if z else {}))


def dress(c, R, room, floor, light, glows=()):
    m, first = c.m, len(c.m.sectors)
    x1, y1, x2, y2 = R
    px, py = c.P((x2, y1 + 128))
    assert not any(min(x for x, _ in p) == px and min(y for _, y in p) < py < max(y for _, y in p) for p in m.polys), \
        "the check frame's room is dressed before its frame is made"
    day = 5 if c.side else 3
    frame = rig_body.body(c, (x2, y1 + 128), (-1, 0), "C", size="C", floor=floor, light=light, lit=224 if c.side else None,
                          state=str(day), bare=0 if c.side else BARE)
    rig = rig_body.body(c, (x1 + 16 + 64, y1), (0, 1), 2, size="H", floor=floor, light=max(96, light - 32), state="O", shut=True)
    feats = [(b, dict(d_hole=1) if change is None else change) for b, change in frame.features + rig.features]
    cage = rig.box(-32, rig.back, 32, CAGE_FRONT)
    trays = frame.box(frame.wide, 0, frame.wide + 48, 24)
    feats += [(cage, dict(floor=floor + 24, ftex="AJTRIMF")), (trays, dict(floor=floor + CABINET, ftex="AJTRIMF"))]
    n = len(m.sectors)
    ajarmap.shaped(c, R, list(glows) + feats, floor=floor, ceil=floor + 160, light=light, settle=dress28.brightest if glows else None, **room)
    for i in range(len(m.sectors) - 1, n - 1, -1):          # the mouths' places: rig_body's own sectors
        if m.sectors[i].get("d_hole"):
            del m.sectors[i], m.polys[i]
    assert len(m.sectors) > first
    dress28.lit(m, n)
    # the cage: its plinth's faces; nothing walks in (its bars are the model's)
    P = rig.P
    c.line(P(-32, CAGE_FRONT), P(32, CAGE_FRONT), lower="AJRGF2O", exact="lower", blocking=True)
    for u in (-32, 32):
        c.line(P(u, rig.wing), P(u, CAGE_FRONT), lower="AJRGF2O", exact="lower", blocking=True)
    # the trays' cabinet
    Q, w = frame.P, frame.wide
    c.line(Q(w, 24), Q(w + 48, 24), lower="AJRGKCF", exact="lower")
    c.line(Q(w + 48, 0), Q(w + 48, 24), lower="AJRGKCE", exact="lower")
    # the calendars
    for a, b, tex in (((x2, y2), (x2, y2 - 56), GQ.CAL_A), ((x1, y1 + 160), (x1, y1 + 192), GQ.CAL_B)):
        c.cut(a, b)
        c.line(a, b, mid=f"{tex}{day}", exact=True)
    # the models (each stands so far out of its wall as gfx_bench.OFF has it)
    part(c, P(0, 52), 90, CAGE)
    part(c, (x1 + 188, y1 + 1), 90, POLE, POLE_UP)
    part(c, Q(w + 24, 1), 180, TRAYS_IN if c.side else TRAYS_OUT)
    part(c, Q(0, 20), 180, FITTINGS if c.side else UNWIRED)
    if c.side:
        part(c, Q(-64, 12), 180, LAMP, 2)
