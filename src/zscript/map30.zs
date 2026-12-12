// MAP30 "As You Were" (tools/map_asyouwere.py): what the level has of its own beside the times' rules (then.zs, leak.zs)
// and the end's (loop.zs, flood.zs).
//   * Map30SignalOut (20700): the viaduct's signal lamp by day (THEN, BEFORE), out: MAP29's Map29Signal in its "Out"
//     state from the start (MAP29 puts it out by its own night and day; MAP30 has none: each time one light).

class Map30SignalOut : Map29Signal
{
	States
	{
	Spawn:
		AJ2Q B -1;
		Stop;
	}
	override void PostBeginPlay() { Super.PostBeginPlay(); unlit = true; }
}
