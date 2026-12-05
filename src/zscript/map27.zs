// MAP27 "Vacant Possession" (tools/map_vacant.py, built by tools/classic.py into build/ajar-classic.pk3; its model
// tools/puzzle27.py; its tests map27test.zs). Monster Condo twice, AFTER (Doom's time, then.zs's THEN) and the eve ten
// years earlier (then.zs's BEFORE); the doors and their rules are the hinge lab's (hinge.zs: AjarHinge tells this map
// by its name, AjarHinge.Vacant()). What is the level's own is here:
//   * switch 727 AFTER (id's: the red skull's block 50 lowered to the highest floor beside it, + 8): the four blocks
//     beside it, 58, 52, 51 and 60 (tags 28 to 31, AFTER 10028 to 10031), are first lowered to 0 where they still
//     stand up, so that block 50 always comes down to 8: the red skull cannot be spoiled by the order things are done.
//   * switch 804 AFTER (id's: door 27, doorway 3, opened from inside sector 47): it does nothing unless door 3 hangs in
//     doorway 3 (its own doorway, AFTER id's door as it stands: AjarHinge.S_DOOM_OWN).
//   * The Chasm AFTER (MAP24's cavern, piece 3): id's lines raise its lava pits (63 by 32 a USE, or to the next floor
//     up; 25 and 54 to the ledges); each pit has a pad of id's kind in it (tools/map_vacant.py PIT_PADS) and a ring
//     round the pad. A pit that rises takes its ring and pad with it (flush with its floor, never lower than the
//     pad was; the ring wears the pit's flat and special); once its floor is within a step of the ledges (-24) the pad no longer teleports: the way is on foot.
//     On the eve the pits and their lines are inert.
// On the eve both lines are inert (no special there: tools/map_vacant.py eve_house).
// Music: AFTER by place (classic.zs): the house D_ROMER2 (hinge.zs SetThenMusic, and its pieces' own), The Chasm
// D_THEDA3 (MAP24's own), with the usual wait; the eve AJM_EMY3 everywhere (then.zs BEFORE_MUSIC).

class Map27 : EventHandler
{
	const RED_SWITCH_TAG = 10032;       // 727's special's tag AFTER (classic.py: piece 1, tags 10000 + id's)
	const RED_BLOCKS = 10028;           // .. 10031: blocks 58, 52, 51, 60 AFTER
	const DOOR27_TAG = 10035;           // 804's special's tag AFTER (door 27's sector)
	const SHIFT = 5120;                 // AFTER is MAP27 + (SHIFT, 0) (map_vacant.SHIFT); the eve + 2 SHIFT
	static const int PIT_TAG[] = { 30014, 30030, 30031 };    // pits 63, 25, 54 AFTER (tags 14, 30, 31)
	const PAD_RING = 30600;             // + k: the pits' pads' rings AFTER (map_vacant.PAD_RING), the pads 30610 + k
	const PAD_SEC = 30610;
	const PAD_OFF = -24;                // a pit up to here: its pad is done
	Line redSwitch, insideSwitch;
	bool padOff[3];
	int padsOff;                        // (the tests)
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

	Sector Tagged(int tag) { let it = level.CreateSectorTagIterator(tag); int i = it.Next(); if (i < 0) return null; return level.sectors[i]; }
	static void FloorTo(Sector s, double z) { s.MoveFloor(4096, s.floorplane.PointToDist(s.centerspot, z), -1, 1, false, true); }
	override void WorldTick()
	{
		for (int k = 0; k < 3; k++)
		{
			Sector pit = Tagged(PIT_TAG[k]), ring = Tagged(PAD_RING + k), pad = Tagged(PAD_SEC + k);
			if (!pit || !ring || !pad) continue;
			double z = pit.floorplane.ZAtPoint(pit.centerspot);
			if (ring.floorplane.ZAtPoint(ring.centerspot) < z - 0.01) FloorTo(ring, z);
			if (pad.floorplane.ZAtPoint(pad.centerspot) < z - 0.01) FloorTo(pad, z);
			if (ring.GetTexture(Sector.floor) != pit.GetTexture(Sector.floor)) ring.SetTexture(Sector.floor, pit.GetTexture(Sector.floor));
			ring.special = pit.special;      // (Plat_RaiseAndStayTx0 changes the pit's flat and takes off its damage)
			if (!padOff[k] && z >= PAD_OFF)
			{
				padOff[k] = true;
				padsOff++;
				for (int i = 0; i < pad.lines.Size(); i++) if (pad.lines[i].special == 70) pad.lines[i].special = 0;
				pad.SetTexture(Sector.floor, pit.GetTexture(Sector.floor));
			}
		}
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
