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
// The Chasm announces itself as Doom does (PLAN.md, "MAP27: The Chasm's card and music", a try-out, 2026-12-06), unless
// the cvar ajar_chasm_card is 0 (then all is as above):
//   * the card: coming into The Chasm's piece from outside it (any way in, at either time: through The Chasm's door
//     hung anywhere, its old self AFTER, a door hung in the far doorway walked back through, or put there by script),
//     id's intermission pictures come up over the view, "Entering" (WIENTER) and under it "The Chasm" (CWILV23, Doom
//     II's MAP24's name), laid out as on Doom's intermission screen in its 320 by 200 frame (RenderOverlay): fading in
//     CARD_IN tics, standing CARD_HOLD, fading out CARD_OUT (4 s in all); not again within CARD_GAP (20 s) of the last;
//     nothing on going out. A save keeps where the player was (no coming in at a load) but not the card itself
//     (cardAt transient: a save made while it stands loads without it).
//   * the music: in The Chasm MAP24's own (its sectors' user_music) at both times, and the step in or out is an event
//     for AjarClassic.WorldTick (made at once, as a door to another time), both ways (classic.zs: ChasmMusic,
//     InChasm). The music lever (then.zs musicOff) turns this off with the rest of the music by time.
// The Chasm's piece is told by place: the boxes round its sectors (user_piece 3 AFTER, 4 the eve; map_vacant.AFTER_C,
// EVE_C) and CHASM_EDGE more (Ajar's recesses at its two doorways have no user_piece); the house ends at y 2304, the
// cavern begins at 2600.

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

	// --- The Chasm's card and music (above) -------------------------------------------------------------------------
	const CHASM_AFTER = 3;              // user_piece of The Chasm's sectors AFTER (map_vacant.AFTER_C), on the eve 4
	const CHASM_EDGE = 64;
	const CARD_IN = 10;                 // tics: fading in,
	const CARD_HOLD = 88;               // ... standing (2.5 s),
	const CARD_OUT = 42;                // ... fading out (140 in all: 4 s)
	const CARD_GAP = 700;               // tics: no card within 20 s of the last
	const CARD_Y = 30;                  // "Entering" at this y of the 320 by 200 frame (Doom's is 2, WI_TITLEY: here lower,
	                                    // under the lines of messages at the top), the name 5/4 of its height under it
	                                    // (WI_drawEL); both centred
	double boxX0[2], boxY0[2], boxX1[2], boxY1[2];
	string chasmTrack;
	bool chasmWas, chasmKnown;          // the player in The Chasm on the last tic (kept in a save: a load is no coming in)
	transient int cardAt;               // level.maptime the card came up (0: none; not in a save)
	int cardLast;                       // ... and the last one's, kept (0: none yet)
	int cards;                          // (the tests) cards shown

	clearscope static bool CardOn() { return CVar.GetCVar("ajar_chasm_card").GetInt() != 0; }
	bool InChasm(Vector2 p)
	{
		for (int k = 0; k < 2; k++)
			if (boxX1[k] > boxX0[k] && p.x > boxX0[k] - CHASM_EDGE && p.x < boxX1[k] + CHASM_EDGE && p.y > boxY0[k] - CHASM_EDGE && p.y < boxY1[k] + CHASM_EDGE)
				return true;
		return false;
	}
	// the music The Chasm plays over AjarClassic's ("": none, play as before): MAP24's own, in The Chasm, the cvar on
	string ChasmMusic(Vector2 p) { return CardOn() && InChasm(p) ? chasmTrack : ""; }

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

	void CardTick()
	{
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		bool inside = InChasm(mo.pos.xy);
		bool cameIn = chasmKnown && inside && !chasmWas;
		chasmWas = inside;
		chasmKnown = true;
		if (!CardOn()) { cardAt = 0; return; }
		if (!cameIn || cardLast > 0 && level.maptime - cardLast < CARD_GAP) return;
		cardAt = cardLast = max(level.maptime, 1);
		cards++;
	}
	clearscope bool CardUp() { return cardAt > 0 && level.maptime - cardAt < CARD_IN + CARD_HOLD + CARD_OUT; }
	clearscope double CardAlpha(double frac = 0)
	{
		if (!CardUp()) return 0;
		double t = level.maptime - cardAt + frac;
		if (t < CARD_IN) return clamp(t / CARD_IN, 0., 1.);
		if (t < CARD_IN + CARD_HOLD) return 1;
		return clamp(1 - (t - CARD_IN - CARD_HOLD) / CARD_OUT, 0., 1.);
	}
	override void RenderOverlay(RenderEvent e)
	{
		if (automapactive || !CardOn()) return;
		double a = CardAlpha(e.FracTic);
		if (a <= 0) return;
		TextureID enter = TexMan.CheckForTexture("WIENTER", TexMan.Type_MiscPatch);
		TextureID name = TexMan.CheckForTexture("CWILV23", TexMan.Type_MiscPatch);
		if (!enter.IsValid() || !name.IsValid()) return;
		Vector2 se = TexMan.GetScaledSize(enter), sn = TexMan.GetScaledSize(name);
		double y = CARD_Y;
		Screen.DrawTexture(enter, false, (320 - se.x) / 2, y, DTA_VirtualWidth, 320, DTA_VirtualHeight, 200, DTA_KeepRatio, true, DTA_Alpha, a);
		y += 5 * sn.y / 4;
		Screen.DrawTexture(name, false, (320 - sn.x) / 2, y, DTA_VirtualWidth, 320, DTA_VirtualHeight, 200, DTA_KeepRatio, true, DTA_Alpha, a);
	}


	Sector Tagged(int tag) { let it = level.CreateSectorTagIterator(tag); int i = it.Next(); if (i < 0) return null; return level.sectors[i]; }
	static void FloorTo(Sector s, double z) { s.MoveFloor(4096, s.floorplane.PointToDist(s.centerspot, z), -1, 1, false, true); }
	override void WorldTick()
	{
		CardTick();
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
