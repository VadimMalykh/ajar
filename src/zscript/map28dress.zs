// MAP28: the dressing of the goods cellar and the exit (task map28-dress-b, 2026-12-11; PLAN.md, "MAP28: the dressing of
// the goods cellar and the exit"; tools/map_return_square.py office_furniture). Things of the dressing alone.

// THEN, the line office: the night clerk's desk lamp on the desk's pedestal (a brass stem, its green shade lit), its
// pool of light the office's sectors' (sprite AJ8L, drawn at twice the size: tools/gfx_return_dressb.py desk_lamp)
class Map28DeskLamp : Actor
{
	Default { Radius 6; Height 16; Scale 0.5; +NOBLOCKMAP +NOINTERACTION +DONTSPLASH }
	States { Spawn: AJ8L A -1 Bright; Stop; }
}
