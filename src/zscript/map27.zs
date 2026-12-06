// MAP27 "Vacant Possession" (tools/map_vacant.py, built by tools/classic.py into build/ajar-classic.pk3; its model
// tools/puzzle27.py; its tests map27test.zs). Refueling Base (Doom II's MAP10) twice, AFTER (Doom's time, then.zs's THEN)
// and the eve ten years earlier (then.zs's BEFORE); the doors and their rules are the hinge lab's (hinge.zs: AjarHinge
// tells this map by its name, AjarHinge.Vacant()). What is the level's own is here:
//   * The Chasm AFTER (MAP24's cavern, piece 3): id's lines raise its lava pits (63 by 32 a USE, or to the next floor
//     up; 25 and 54 to the ledges); each pit has a pad of id's kind in it (tools/map_vacant.py PIT_PADS) and a ring
//     round the pad. A pit that rises takes its ring and pad with it (flush with its floor, never lower than the
//     pad was; the ring wears the pit's flat and special); once its floor is within a step of the ledges (-24) the pad no longer teleports: the way is on foot.
//     On the eve the pits and their lines are inert.
// (Monster Condo's two guarded switches, 727 and 804, went with that house, 2026-12-05.)
// Music: AFTER by place (classic.zs): the house D_ROMER2 (hinge.zs SetThenMusic, and its pieces' own: map_vacant.MUSIC),
// The Chasm D_THEDA3 (MAP24's own), with the usual wait; the eve AJM_EMY3 everywhere (then.zs BEFORE_MUSIC).
// The Chasm's own music at both hours (PLAN.md, "MAP27: The Chasm's own music at both hours", 2026-12-06), unless the
// cvar ajar_chasm_music is 0 (then all is as above): in The Chasm MAP24's own (its sectors' user_music) at both times,
// and the step in or out is an event for AjarClassic.WorldTick (made at once, as a door to another time), both ways
// (classic.zs: ChasmMusic, InChasm). The music lever (then.zs musicOff) turns this off with the rest of the music by
// time. The Chasm's piece is told by place: the boxes round its sectors (user_piece 3 AFTER, 4 the eve;
// map_vacant.AFTER_C, EVE_C) and CHASM_EDGE more (Ajar's recesses at its two doorways have no user_piece); the house
// ends at y 2304, the cavern begins at 2600.

class Map27 : EventHandler
{
	const SHIFT = 5120;                 // AFTER is MAP10 + (SHIFT, 0) (map_vacant.SHIFT); the eve + 2 SHIFT
	static const int PIT_TAG[] = { 30014, 30030, 30031 };    // pits 63, 25, 54 AFTER (tags 14, 30, 31)
	const PAD_RING = 30600;             // + k: the pits' pads' rings AFTER (map_vacant.PAD_RING), the pads 30610 + k
	const PAD_SEC = 30610;
	const PAD_OFF = -24;                // a pit up to here: its pad is done
	bool padOff[3];
	int padsOff;                        // (the tests)

	static Map27 Get() { return Map27(EventHandler.Find("Map27")); }

	// --- The Chasm's own music (above) ---------------------------------------------------------------------------
	const CHASM_AFTER = 3;              // user_piece of The Chasm's sectors AFTER (map_vacant.AFTER_C), on the eve 4
	const CHASM_EDGE = 64;
	double boxX0[2], boxY0[2], boxX1[2], boxY1[2];
	string chasmTrack;

	clearscope static bool MusicOn() { return CVar.GetCVar("ajar_chasm_music").GetInt() != 0; }
	bool InChasm(Vector2 p)
	{
		for (int k = 0; k < 2; k++)
			if (boxX1[k] > boxX0[k] && p.x > boxX0[k] - CHASM_EDGE && p.x < boxX1[k] + CHASM_EDGE && p.y > boxY0[k] - CHASM_EDGE && p.y < boxY1[k] + CHASM_EDGE)
				return true;
		return false;
	}
	// the music The Chasm plays over AjarClassic's ("": none, play as before): MAP24's own, in The Chasm, the cvar on
	string ChasmMusic(Vector2 p) { return MusicOn() && InChasm(p) ? chasmTrack : ""; }

	override void WorldLoaded(WorldEvent e)
	{
		for (int k = 0; k < 2; k++) { boxX0[k] = boxY0[k] = 1e9; boxX1[k] = boxY1[k] = -1e9; }
		for (int i = 0; i < level.sectors.Size(); i++)
		{
			Sector s = level.sectors[i];
			int k = s.GetUDMFInt('user_piece') - CHASM_AFTER;
			if (k < 0 || k > 1) continue;
			if (chasmTrack == "") chasmTrack = s.GetUDMFString('user_music');
			for (int j = 0; j < s.lines.Size(); j++)
			{
				Line l = s.lines[j];
				boxX0[k] = min(boxX0[k], min(l.v1.p.x, l.v2.p.x)); boxX1[k] = max(boxX1[k], max(l.v1.p.x, l.v2.p.x));
				boxY0[k] = min(boxY0[k], min(l.v1.p.y, l.v2.p.y)); boxY1[k] = max(boxY1[k], max(l.v1.p.y, l.v2.p.y));
			}
		}
		if (chasmTrack == "") chasmTrack = "D_THEDA3";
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
}
