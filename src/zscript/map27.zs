// MAP27 "Vacant Possession" (tools/map_vacant.py, built by tools/classic.py into build/ajar-classic.pk3; its model
// tools/puzzle27.py; its tests map27test.zs). Monster Condo twice, AFTER (Doom's time, then.zs's THEN) and the eve ten
// years earlier (then.zs's BEFORE); the doors and their rules are the hinge lab's (hinge.zs: AjarHinge tells this map
// by its name, AjarHinge.Vacant()). What is the level's own is here:
//   * switch 727 AFTER (id's: the red skull's block 50 lowered to the highest floor beside it, + 8): the four blocks
//     beside it, 58, 52, 51 and 60 (tags 28 to 31, AFTER 10028 to 10031), are first lowered to 0 where they still
//     stand up, so that block 50 always comes down to 8: the red skull cannot be spoiled by the order things are done.
//   * switch 804 AFTER (id's: door 27, doorway 3, opened from inside sector 47): it does nothing unless door 3 hangs in
//     doorway 3 (its own doorway, AFTER id's door as it stands: AjarHinge.S_DOOM_OWN).
// On the eve both lines are inert or harmless (727 has no special there; 804 opens a door sector the eve holds open).
// Music: AFTER D_ROMER2 (hinge.zs SetThenMusic), the eve AJM_EMY3 (then.zs BEFORE_MUSIC).

class Map27 : EventHandler
{
	const RED_SWITCH_TAG = 10032;       // 727's special's tag AFTER (classic.py: piece 1, tags 10000 + id's)
	const RED_BLOCKS = 10028;           // .. 10031: blocks 58, 52, 51, 60 AFTER
	const DOOR27_TAG = 10035;           // 804's special's tag AFTER (door 27's sector)
	const SHIFT = 5120;                 // AFTER is MAP27 + (SHIFT, 0) (map_vacant.SHIFT); the eve + 2 SHIFT
	Line redSwitch, insideSwitch;
	int redGuards, redLowered, insideRefused, insideLet;     // (the tests)

	static Map27 Get() { return Map27(EventHandler.Find("Map27")); }

	override void WorldLoaded(WorldEvent e)
	{
		if (e.IsSaveGame) return;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			bool after = l.v1.p.x < 1.5 * SHIFT;
			if (!after) continue;
			if (l.special == 242 /* Floor_LowerToHighest */ && l.args[0] == RED_SWITCH_TAG) redSwitch = l;
			if (l.special == 11 /* Door_Open */ && l.args[0] == DOOR27_TAG) insideSwitch = l;
		}
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info map27: switch 727 AFTER line %d, switch 804 AFTER line %d", redSwitch ? redSwitch.Index() : -1, insideSwitch ? insideSwitch.Index() : -1);
	}

	override void WorldLinePreActivated(WorldEvent e)
	{
		Line l = e.ActivatedLine;
		if (!l) return;
		if (l == redSwitch)
		{
			// the four blocks beside block 50 down first (at once), so that id's special finds 0 the highest floor
			redGuards++;
			for (int t = RED_BLOCKS; t < RED_BLOCKS + 4; t++)
			{
				let it = level.CreateSectorTagIterator(t);
				int k;
				while ((k = it.Next()) >= 0)
				{
					Sector s = level.sectors[k];
					if (s.floorplane.ZAtPoint(s.centerspot) <= 0.01) continue;
					if (s.floordata) s.floordata.Destroy();
					s.MoveFloor(4096, s.floorplane.PointToDist(s.centerspot, 0), -1, -1, false, true);     // (a plane distance)
					redLowered++;
				}
			}
		}
		else if (l == insideSwitch)
		{
			let hg = AjarHinge.Get();
			if (!hg || hg.afterState.Size() <= 3 || hg.afterState[3] != AjarHinge.S_DOOM_OWN)
			{
				e.ShouldActivate = false;
				insideRefused++;
			}
			else insideLet++;
		}
	}
}
