// MAP26 "Any Door Will Do" (PLAN.md, "MAP26 "Any Door Will Do": the first version, as decided", "... the first
// playable version", "... the second version", "... the third version" and "... the fourth version"; tools/map_anydoor.py
// builds it into build/ajar-classic.pk3 from the player's own doom2.wad, tools/puzzle26.py is its model). Underhalls (A,
// piece 3, moved by (624, -400)), Tricks and Traps' room of eight doors, what is behind three of them (NE, NW, SE) and
// its cyberdemon's room (H and K, piece 1, as it is), The Crusher (C, piece 2, moved by (4600, 1500)), Dead Simple (D,
// piece 4, moved by (8000, 2000)), Circle of Death (O, piece 5, moved by (4400, -2200): whole since the fourth version)
// and The Citadel (T, piece 6, moved by (11776, 0): the fourth version), and since 2026-12-22 Entryway's first hall, where the
// level starts (piece 7, moved by (640, -64): tools/entry26.py; its lying frame is onside.zs's, its tests entry26test.zs), joined by Ajar's own corridor (J1) and rooms,
// the night room at the end (in The Citadel's exit building, behind id's three bars). Nothing of id's is here: coordinates of the joined level
// and ids given by map_anydoor.py.
//   MAP=MAP26 ./run.sh                       (by hand)
//   MAP=MAP26 MODE=n tools/smoke.sh          (the tests, Map26Test below)
//
// The level's own code (Map26):
// - The crusher's switch (The Crusher's line 587, marked user_crushswitch): used the first time it starts the crusher
//   (its own special) and raises the river (tag 20090) 56, to the hall's and the pen's floor: the pen is open; and it
//   opens The Crusher's secret nook at the river's end (124, tag 20091: its ceiling, down on its floor until then, goes
//   up 160), where VIOLET leans. Used again it stops the crusher (Ceiling_CrushStop); again, it starts it; and so on.
//   (id's stop line, 303, is off.)
// - The yellow card taken (in C, at the pen's back): the first wave (things 2601 on, waiting in a shut room of Ajar's)
//   comes into the hub, each with Doom's teleport fog. The blue card taken (in K, behind the cyberdemon): the second,
//   barons and knights (things 2641 on).
// - BLUE taken from the niche where id has the red skull (Tricks and Traps' 93): the ledges go down as id's line in
//   the niche's mouth lowers them (tag 10027), if that line has not already.
// - The first step into Dead Simple's piece (the arena): the last fight's flag (classic.zs: the level's own music,
//   Paradox Engine, everywhere from then on).
// - The stair risen (667: its first step at 24), 667 rises no more (2026-12-03, with the lion's cage: an arch-vile in
//   the hub): Keep667. (In the third version the stair's rise also opened the door from the vestibule into the night
//   room; the fourth has neither: the first TEAL leaf leans at the stair's top.)
// - Everything on the Circle's island dead (what stood there at the load, wherever it is now), the strip north of it
//   (id's tag 4: 50004) rises 128 to the ring's floor, in the ring's flat and no longer nukage: the island's bridge, and
//   its prize can be fetched. Since the fourth version id's switch in 58 (line 462: S1 Plat_RaiseAndStayTx0 50004) does
//   it too: whichever comes first, and only once (the other is then refused: WorldLinePreActivated, WorldTick).
// - The night room's bars (tags 6004 to 6006) are id's key doors with skull locks, from either side: nothing here.
// ROUGH, branch map26-pair-loose (PLAN.md, "MAP26: the Pair's two leaves loose, rough"): BLUE leans at the arena stair's
// top, both TEAL leaves in NW (taking either lets the ledges down), the night room is whole, the bars never open, three
// frames more (110 to 112). MODE=16 is its walk; MODES 1, 8, 9 and 10 are still the fourth version's and fail on it.
// The doors' rules for MAP26 alone (AjarSense, enemies.zs: Wide, DoomEyes, LeadsToMonsters, Leashed) are there, and
// the leash of the hub's key gates (doomlab.zs, AjarDoomLab.Leash).

class Map26 : EventHandler
{
	const CRUSH_TAG = 20013;         // the crusher's box (The Crusher's tag 13, piece 2)
	const RIVER_TAG = 20090;         // the river (given tag 90 by map_anydoor.py)
	const RIVER_RISE = 56;
	const NOOK_TAG = 20091;          // The Crusher's secret nook (124, given tag 91), shut until the switch
	const NOOK_RISE = 160;
	const LEDGE_TAG = 10027;         // Tricks and Traps' ledges of imps (tag 27)
	const TID_WAVE = 2601;           // the first wave: 2601 ..; the second: 2641 ..
	const WAVE_N = 21;
	const TID_WAVE2 = 2641;
	const WAVE2_N = 8;
	const OWN_MUSIC = "AJM_ENGN";    // the level's own music (Paradox Engine): Ajar's places and the last fight
	const STAIR_TAG = 667;           // the stair's first step (8, risen 16 by Dead Simple's 667)
	const ISLAND_TAG = 50046;        // the Circle's island (MAP11's 46, given tag 46)
	const BRIDGE_TAG = 50004;        // the strip north of it (MAP11's 48, id's tag 4)
	const BRIDGE_RISE = 128;
	Line crushSwitch;
	int presses;
	bool leadOff;                    // AjarSense.LeadsToMonsters off (set by the test only, MODE=4)
	bool leashLead;                  // AjarSense.Leashed off: monsters led through a key gate (set by the test only, MODE=7)
	bool riverUp, waveIn, wave2In, lastFightSet, ledgesDown, stairUp, bridgeUp, bridgeBySwitch;
	int waveAt, wave2At, lastFightAt, ledgesAt, stairAt, bridgeAt, bridgeRefused;
	int exitLines;                   // lines with an exit special at the load (none: id's exits are off; the way out is built)
	Array<Actor> islanders;          // what stood on the island at the load
	Array<AjarDoor> nwLeaves;        // (rough) the two TEAL leaves leaning in NW
	Actor keeper667;                 // an arachnotron out of the world once 667 has risen (Keep667)
	const KEEP_X = 3400; const KEEP_Y = 1260;     // (in the waves' waiting room; unlinked, it is nowhere)

	static Map26 Get() { return Map26(EventHandler.Find("Map26")); }

	override void WorldLoaded(WorldEvent e)
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			if (level.lines[i].GetUDMFInt('user_crushswitch')) crushSwitch = level.lines[i];
			int sp = level.lines[i].special;
			if (sp == 243 || sp == 244 || sp == 74 || sp == 75) exitLines++;
		}
		// The music at the start is MAPINFO's, which the engine starts before any script runs: Entryway's (the level
		// starts there), so that no change of music is heard at the start. The level's own is named here (OWN_MUSIC)
		// and given to classic.zs in place of MAPINFO's.
		let c = AjarClassic.Get();
		if (c)
		{
			c.ownMusic = OWN_MUSIC;
			if (c.playing == "") c.playing = level.Music;
		}
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next())) if (d.args[1] == 8) nwLeaves.Push(d);
		let ai = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(ai.Next())) if (a.bIsMonster && a.health > 0 && OnIsland(a)) islanders.Push(a);
	}
	bool LeafTaken() { for (int i = 0; i < nwLeaves.Size(); i++) if (nwLeaves[i] && (nwLeaves[i].carried || nwLeaves[i].frame)) return true; return false; }
	static bool OnIsland(Actor a)
	{
		for (int k = 0; k < a.CurSector.CountTags(); k++) if (a.CurSector.GetTag(k) == ISLAND_TAG) return true;
		return false;
	}
	int IslandersAlive() { int n = 0; for (int i = 0; i < islanders.Size(); i++) if (islanders[i] && islanders[i].health > 0) n++; return n; }
	static double StairFloor()
	{
		let it = level.CreateSectorTagIterator(STAIR_TAG);
		int i = it.Next();
		return i < 0 ? -99999 : level.sectors[i].floorplane.ZatPoint(level.sectors[i].centerspot);
	}
	void RaiseBridge()
	{
		bridgeUp = true;
		bridgeAt = level.maptime;
		let it = level.CreateSectorTagIterator(BRIDGE_TAG);
		int i;
		while ((i = it.Next()) >= 0)
		{
			Sector s = level.sectors[i];
			SecSpecial sp;
			s.GetSpecial(sp);
			sp.special = 0; sp.damageamount = 0; sp.damagetype = 'None'; sp.damageinterval = 0; sp.leakydamage = 0;
			s.SetSpecial(sp);
			s.SetTexture(Sector.floor, TexMan.CheckForTexture("FLAT5_4", TexMan.Type_Flat));
		}
		level.ExecuteSpecial(23 /* Floor_RaiseByValue */, null, null, false, BRIDGE_TAG, 16, BRIDGE_RISE);
	}

	// (WorldLinePreActivated: a Doom crusher already running takes no second Ceiling_CrushAndRaise, and a line whose
	// special fails sends no WorldLineActivated; a stopped one, in stasis, is started again by its own special)
	// id's switch for the island's bridge (Circle of Death's line 462): the bridge rises once, by it or by the islanders'
	// deaths, whichever comes first
	static bool BridgeSwitch(Line l) { return l && l.special == 228 /* Plat_RaiseAndStayTx0 */ && l.args[0] == BRIDGE_TAG; }
	override void WorldLinePreActivated(WorldEvent e)
	{
		if (BridgeSwitch(e.ActivatedLine))
		{
			if (bridgeUp) { e.ShouldActivate = false; bridgeRefused++; }
			else { bridgeUp = true; bridgeBySwitch = true; bridgeAt = level.maptime; }
			return;
		}
		if (!crushSwitch || e.ActivatedLine != crushSwitch || e.ActivationType != SPAC_Use) return;
		presses++;
		if (presses == 1)
		{
			riverUp = true;
			level.ExecuteSpecial(23 /* Floor_RaiseByValue */, null, null, false, RIVER_TAG, 8, RIVER_RISE);
			level.ExecuteSpecial(41 /* Ceiling_RaiseByValue */, null, null, false, NOOK_TAG, 16, NOOK_RISE);
		}
		if (presses % 2 == 0)
		{
			level.ExecuteSpecial(44 /* Ceiling_CrushStop */, null, null, false, CRUSH_TAG);
			if (e.Thing) e.Thing.A_StartSound("switches/normbutn", CHAN_AUTO);
			e.ShouldActivate = false;
		}
	}

	override void WorldTick()
	{
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		if (!lastFightSet && mo.CurSector.GetUDMFInt('user_piece') == 4)
		{
			lastFightSet = true;
			lastFightAt = level.maptime;
			let c = AjarClassic.Get();
			if (c) c.lastFight = true;
		}
		if (!waveIn && mo.CountInv("YellowCard"))
		{
			waveIn = true;
			waveAt = level.maptime;
			Wave(TID_WAVE, WAVE_N);
		}
		if (!wave2In && mo.CountInv("BlueCard"))
		{
			wave2In = true;
			wave2At = level.maptime;
			Wave(TID_WAVE2, WAVE2_N);
		}
		if (!ledgesDown && LeafTaken())
		{
			ledgesDown = true;
			ledgesAt = level.maptime;
			level.ExecuteSpecial(21 /* Floor_LowerToLowest */, null, null, false, LEDGE_TAG, 8);
		}
		if (!stairUp && StairFloor() > 23.9)
		{
			stairUp = true;
			stairAt = level.maptime;
			Keep667();
		}
		if (!bridgeUp && islanders.Size() && !IslandersAlive()) RaiseBridge();
	}

	// Dead Simple's 667 is Doom's own (map07special, A_BossDeath): an arachnotron dies and none of its class lives, and
	// the stair's first step rises by its texture, 16. A second time (one raised by an arch-vile and killed again: the
	// lion's cage holds one in the hub, the Circle's island another on skills 4-5) it would rise 16 more, to 40: 32 over
	// the arena, which nobody climbs, and the first TEAL leaf at its top out of reach. So once it has risen, an
	// arachnotron lives on out of the world (in no blockmap and no sector, frozen, not counted, not hurt, not seen):
	// Doom's check finds a living one, and nothing rises again. (666 lowers to the lowest floor: a second time does
	// nothing, and needs no keeper.)
	void Keep667()
	{
		keeper667 = Actor.Spawn("Arachnotron", (KEEP_X, KEEP_Y, 0), NO_REPLACE);
		if (!keeper667) return;
		keeper667.ClearCounters();
		keeper667.bInvulnerable = true;
		keeper667.bShootable = false;
		keeper667.bInvisible = true;
		keeper667.A_ChangeLinkFlags(1, 1);
		keeper667.Deactivate(null);
	}

	// a wave into the hub: each to the first place with room on a grid over the octagon (64 apart), from a place of its
	// own on, so that they spread
	static const double SPOTX[] = { 1856, 1920, 1984, 2048, 2112, 2176 };
	void Wave(int tid, int n)
	{
		Array<double> xs, ys;
		for (int y = 2432; y <= 2752; y += 64)
			for (int k = 0; k < SPOTX.Size(); k++)
			{
				// (the sky square's middle, 1920..2112 by 2496..2688, is the hub's floor too)
				xs.Push(SPOTX[k]); ys.Push(y);
			}
		for (int i = 0; i < n; i++)
		{
			let it = level.CreateActorIterator(tid + i);
			Actor a = it.Next();
			if (!a || a.health <= 0) continue;
			Vector3 was = a.pos;
			for (int k = 0; k < xs.Size(); k++)
			{
				int s = (i * 7 + k) % xs.Size();
				Vector2 p = (xs[s], ys[s]);
				double z = level.PointInSector(p).floorplane.ZatPoint(p);
				a.SetOrigin((p, z), false);
				if (a.TestMobjLocation() && a.CurSector.GetUDMFInt('user_piece') == 1)
				{
					a.angle = a.AngleTo(players[consoleplayer].mo);
					a.Spawn("TeleportFog", a.pos, ALLOW_REPLACE);
					a.ClearInterpolation();
					was = a.pos;
					break;
				}
				a.SetOrigin(was, false);
			}
		}
	}
}

// --- the tests ---------------------------------------------------------------------------------------------------------
// Map26Test (on the eight doors lab's test, EightTest: its helpers, lines by id, walking, hanging):
//   1 the way through, start to the way out, with its fights played: from id's start in Entryway's hall on foot off the
//     ledge, up the stair, through the green corridor and down the passage into Underhalls (2026-12-22); behind the trap with GREEN, the crusher's fight,
//     the secret (the nook, VIOLET, the blue armour room, left by VIOLET alone), the waves, the cyberdemon's fight
//     through YELLOW, the locks, BLUE out of NW's niche (the ledges down), BLUE hung early in E (through it BLUE's far
//     side, behind the pane of glass in the night room's west mouth: walked and run at, nobody passes), the SE gate with the blue card, the pit, the first doorway into the Circle's
//     east court, half-way round the ring to id's blue door, room 36, id's red door with the red card, the third doorway
//     (id's exit) into The Citadel, its courtyard's doorway into the arena, 666 and 667, BLUE left in the yard's frame,
//     up the stair, the first TEAL leaf hung in frame 104, BLUE fetched, through TEAL into the night room's east half,
//     the skulls, the bars opened from inside, out to the forecourt and back, BLUE in the brass frame (levelExited);
//   2 every gate of the hub walked both ways with each of the five doors, and each unhung gate onto what is behind it;
//   3 a mancubus and an arachnotron (and the cyberdemon) through a gate and an arena frame, pushed and led;
//   4 the cyberdemon and a group through YELLOW: does the fight go on across the door, by Doom's rules alone and with
//     MAP26's (LeadsToMonsters);
//   5 the never-woken rule (DoomEyes);
//   6 the music by place (Entryway's from the load, Underhalls' once in it; the Circle's own, The Citadel's own), the last fight's flag;
//   7 the leash: YELLOW in W (a key gate) with the cyberdemon behind it; the gate shuts by itself, nothing is seen,
//     fired or walked through it shut, the cyberdemon does not open it; from K the key opens it; YELLOW in E (a plain
//     gate): the cyberdemon comes out;
//   8 id's traps and the waves: the launcher's hall (the stair, NE shut behind, the demons, id's switch; id's second
//     switch opens the reward closet), the ledges and the platform in NW, the pit's teleporter, the slit of the blue
//     armour room (seen through, not passed), the Circle (its lift out of both nukages, its stair out of the south one,
//     the island: its tenants stay, not reached, the bridge when they are dead, the prize), both waves (as many as the
//     skill has: EXTRA="+skill n");
//     and (2026-12-03) the lion's cage: a shot opens it, the arch-vile comes out, the BFG behind it;
//     and (the fourth version) the blue armour room's other ways shut (the ledge a window, the pad plain floor); the
//     whole Circle's things of id's (the bridge by id's switch or the islanders' deaths, once; the booth to the high
//     ledge and its cells; the shaft's blocks; the three secrets counted); The Citadel's numbers; the night room's
//     rules (the bars refuse the cards, the rusted leaf stays, any door hangs in the brass frame and only BLUE makes
//     the way out) and the second walk (BLUE left in E, seen through; TEAL hung in N; BLUE fetched through it; since
//     2026-12-05 not carried out through the pane; the way out shut and built again; the pane ends the level, built);
//   9 views (tools/smoke_MAP26_9.cfg: a screenshot at 50 + 70 n; 69 since 2026-12-03, 82 since 2026-12-05);
//  10 the look board's tour (tools/smoke_MAP26_10.cfg);
//  11 The Citadel on foot with no key (2026-12-05: PLAN.md, "Owed"): every key taken, the monsters taken out, the
//     player put once in the alcove's mouth behind id's start (the third doorway's far end, 253); from there he only
//     walks, by tools/route26.py's waypoints, and opens id's doors and id's switch by USE as he comes to them: two
//     doors, the switch that lowers the block in the south gate (id's 1205: the way into the castle needs it), back
//     through the second door, a door north and over id's steps to the bank, the south gate's door, the castle's door
//     into the courtyard; at the second doorway (152) and through it into the arena. Each tic his move is checked: no
//     step longer than 40, no jump but the doorway's.
//  12 the barrels (2026-12-10: PLAN.md, "MAP26: barrels where a shot through a door reaches them"): each cluster shot
//     through its door from 200 in front of the other end (the chain, its neighbours hurt, nobody hurt across the
//     door), and views of it (tools/smoke_MAP26_12.cfg). In every mode, at the load: barrelsOnlyInTheClusters.
//  13 every colour's far side (2026-12-16: PLAN.md, "MAP26: the ceiling behind GREEN"): each colour hung in frames 102
//     and 104, five views of each through it, two from its far side's room back, and the place of Vadim's picture
//     (tools/smoke_MAP26_13.cfg; run it with +vid_preferbackend 2, his renderer, GLES); tools/portalcheck.py is the
//     check of the build.
//  14, 15 the start in Entryway's hall, its lying frame, the niche's armour, the passage: entry26test.zs.
class Map26Test : EightTest
{
	const AX = 624; const AY = -400;          // Underhalls' offset
	const EX = 640; const EY = -64;           // Entryway's (the start)
	const CX2 = 4600; const CY2 = 1500;       // The Crusher's
	const DX = 8000; const DY = 2000;         // Dead Simple's
	const FA = 101; const FC1 = 102; const FC2 = 103; const FDN = 104; const FDYN = 105; const FDYS = 106;
	const BRASS = 190; const WAYIN = 151; const WAYOUT = 251; const FPIT = 107; const FVIOLET = 205;
	const OX = 4400; const OY = -2200;        // Circle of Death's
	const TX = 11776; const TY = 0;           // The Citadel's (the fourth version)
	const FO = 108; const WAY2IN = 152; const WAY2OUT = 252; const WAY3IN = 153; const WAY3OUT = 253; const FNR = 109;
	const NX = 11776; const NY = 2384;        // the night room's south-west corner (The Citadel's exit building: TX + 0, TY + 2384)
	const TAG_BRIDGE = 50004; const TAG_CLOSET = 10013; const TAG_SHAFT = 50013; const TAG_BOOTH = 50015;
	const TAG_BAR0 = 6004;                   // id's three bars before the night room: blue 6004, red 6005, yellow 6006
	const TAG_J1DOOR = 6001; const TAG_LEDGES = 10027; const TAG_PLATFORM = 10022; const TAG_STAIRS = 10011; const TAG_NOOK = 20091;
	const TAG_TRAP = 30001; const TAG_CRUSH = 20013; const TAG_RIVER = 20090;

	static const int ids[] = { 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 190, 201, 202, 203, 204, 205, 151, 251, 152, 252, 153, 253 };
	AjarDoor violet, teal, tealRusted, teal2;     // (rough: teal the one in NW's niche, teal2 the one beside it, none rusted)
	const FTC = 110; const FTF = 111; const FOX = 112;     // (rough) The Citadel's courtyard, its forecourt; the Circle's exit room
	bool Testing26()
	{
		int m = CVar.GetCVar("ajar_autotest").GetInt();
		return m != 0 && m != 14 && m != 15 && level.mapname ~== "MAP26";       // (14, 15: AjarEntry26Test)
	}

	override void WorldThingDamaged(WorldEvent e)
	{
		if (!Testing26() || !e.Thing) return;
		hurt.Push(e.Thing); hurtBy.Push(e.DamageSource); hurtAmount.Push(e.Damage); hurtTic.Push(tic);
		string ty = e.DamageType;
		hurtType.Push(ty);
	}
	override void WorldLinePreActivated(WorldEvent e)
	{
		if (Testing26() && e.ActivatedLine && e.Thing && e.Thing.player) { lineUsed = e.ActivatedLine; lineUsedAt = tic; }
	}
	bool exited;
	override void WorldUnloaded(WorldEvent e)
	{
		if (!Testing26()) return;
		if (CVar.GetCVar("ajar_autotest").GetInt() == 11)
		{
			// (the walk sums up itself when it ends; cut short, it is a failure)
			if (!cwDone) Console.Printf("AJARTEST citadelWalkDone=0 checks=%d failed=%d  the walk not ended at tic %d (leg %d)", checks, fails + 1, tic, cwLeg);
			CVar.FindCVar("ajar_autotest").SetInt(0);
			return;
		}
		Console.Printf("AJARTEST info the level ends at tic %d (next %s)", tic, e.NextMap);
		Console.Printf("AJARTEST map26Done=1 checks=%d failed=%d", checks, fails);
		// MAP28 comes next: no test is to start there
		CVar.FindCVar("ajar_autotest").SetInt(0);
	}

	Map26 lv;
	double FloorOf(int tag) { Sector s = Tagged(tag); return s ? FZ(s) : -99999; }
	// the floors of every sector with the tag, added up (a tag that moves more than one)
	double FloorsOf(int tag) { double z = 0; let it = level.CreateSectorTagIterator(tag); int i; while ((i = it.Next()) >= 0) z += FZ(level.sectors[i]); return z; }
	int SecretsOf(int piece) { int n = 0; for (int i = 0; i < level.sectors.Size(); i++) if (level.sectors[i].IsSecret() && level.sectors[i].GetUDMFInt('user_piece') == piece) n++; return n; }
	// how many things of a class lie in a box of the level
	int ThingsIn(class<Actor> cls, double x1, double y1, double x2, double y2)
	{
		int n = 0;
		let it = ThinkerIterator.Create(cls);
		Actor a;
		while (a = Actor(it.Next())) if (a.pos.x >= x1 && a.pos.x <= x2 && a.pos.y >= y1 && a.pos.y <= y2) n++;
		return n;
	}
	double BarOpen(int k) { return Opening(Tagged(TAG_BAR0 + k)); }
	string Bars() { return String.Format("the bars open blue %.0f, red %.0f, yellow %.0f", BarOpen(0), BarOpen(1), BarOpen(2)); }
	void Kill(Actor a, Actor by = null) { if (a && a.health > 0) a.DamageMobj(by, by, a.health + 1000, 'None', DMG_FORCED); }
	int Alive(class<Actor> cls, int piece = -1)
	{
		int n = 0;
		let it = ThinkerIterator.Create(cls);
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && (piece < 0 || PieceOf(a) == piece)) n++;
		return n;
	}
	void KillAll(class<Actor> cls, int piece = -1, Actor by = null, bool spareCage = false)
	{
		let it = ThinkerIterator.Create(cls);
		Actor a;
		Array<Actor> list;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && (piece < 0 || PieceOf(a) == piece) && !(spareCage && InCage(a))) list.Push(a);
		for (int i = 0; i < list.Size(); i++) Kill(list[i], by);
	}
	void Remove(Actor a) { if (a) { a.ClearCounters(); a.Destroy(); } }
	// the closet's imps (MAP02's things 25.., in the closet 68: x 1360..1608, y 904..984 of its own)
	bool InCloset(Actor a) { return a.pos.x > AX + 1360 && a.pos.x < AX + 1608 && a.pos.y > AY + 904 && a.pos.y < AY + 984; }
	Actor cyber;
	Array<Actor> horde, closet, mancubi, arachs, wave, wave2;
	void Census(bool keepFights)
	{
		horde.Clear(); closet.Clear(); mancubi.Clear(); arachs.Clear(); wave.Clear(); wave2.Clear(); cyber = null;
		let ti = ThinkerIterator.Create("Actor");
		Actor a;
		Array<Actor> gone;
		while (a = Actor(ti.Next()))
		{
			if (!a.bIsMonster) continue;
			if (a is "Cyberdemon") cyber = a;
			else if (a is "Fatso") mancubi.Push(a);
			else if (a is "Arachnotron") arachs.Push(a);
			else if (a.tid >= Map26.TID_WAVE && a.tid < Map26.TID_WAVE + Map26.WAVE_N) wave.Push(a);
			else if (a.tid >= Map26.TID_WAVE2 && a.tid < Map26.TID_WAVE2 + Map26.WAVE2_N) wave2.Push(a);
			else if (PieceOf(a) == 2) horde.Push(a);
			else if (PieceOf(a) == 3 && InCloset(a)) closet.Push(a);
			else gone.Push(a);
		}
		if (keepFights) for (int i = 0; i < gone.Size(); i++) Remove(gone[i]);
	}
	string Count() { return String.Format("horde %d, closet %d, cyber %d, mancubi %d, arachnotrons %d, waves %d and %d", horde.Size(), closet.Size(), cyber != null, mancubi.Size(), arachs.Size(), wave.Size(), wave2.Size()); }
	int Living(out Array<Actor> list) { int n = 0; for (int i = 0; i < list.Size(); i++) if (list[i] && list[i].health > 0) n++; return n; }

	override void WorldTick()
	{
		if (!Testing26()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		tic++;
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			c = AjarClassic.Get();
			lv = Map26.Get();
			lastPiece = -1;
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.args[1] == 1) red = d;
				else if (d.args[1] == 2) blue = d;
				else if (d.args[1] == 3) green = d;
				else if (d.args[1] == 4) yellow = d;
				else if (d.args[1] == 5) violet = d;
				else if (d.args[1] == 8 && d.rusted) tealRusted = d;
				else if (d.args[1] == 8 && d.pos.x > 1100) teal = d;
				else if (d.args[1] == 8) teal2 = d;
			}
			mo.player.cheats |= CF_GODMODE;
			if (mode != 1 && mode != 5) mo.player.cheats |= CF_NOTARGET;
			Census(false);
			Info(String.Format("MAP26: %d monsters in the level (%s); doors red %d blue %d green %d yellow %d violet %d teal %d (rusted %d, in %d); start %s; %s; skill %d; secrets %d (the Circle's %d, The Citadel's %d)",
				level.total_monsters, Count(), red != null, blue != null, green != null, yellow != null, violet != null, teal != null, tealRusted != null,
				tealRusted && tealRusted.frame ? tealRusted.frame.args[0] : 0, Where(mo), Music(), G_SkillPropertyInt(SKILLP_ACSReturn), level.total_secrets, SecretsOf(5), SecretsOf(6)));
			for (int id = N; id <= NW; id++)
			{
				Line l = L(id);
				if (!l) { Info(String.Format("gate %d: no line", id)); continue; }
				Info(String.Format("gate %d: line %d, %.2f wide, the room behind its face %.1f deep, door sector %d opens to %.0f", id, l.Index(), l.delta.Length(), Depth(id),
					l.backsector ? l.backsector.Index() : -1, l.backsector ? AjarDoomLab.OpenTop(l.backsector) - FZ(l.backsector) : 0));
			}
			for (int k = 0; k < ids.Size(); k++)
			{
				Line l = L(ids[k]);
				if (!l) { Check("line" .. ids[k] .. "There", false); continue; }
				Vector2 p = Off(ids[k], 32);
				Info(String.Format("line %d: %.0f wide, %.0f high, 32 in front: piece %d (%.0f,%.0f)", ids[k], l.delta.Length(), Opening(l.backsector), level.PointInSector(p).GetUDMFInt('user_piece'), p.x, p.y));
			}
			BarrelCensus();
			if (mode == 1 || mode == 4 || mode == 5 || mode == 16) Census(true);
			else if (mode != 9 && mode != 8 && mode != 10 && mode != 12) ClearMonsters();
			if (mode == 13) FarSidesInfo();
		}
		int pc = PieceOf(mo);
		if (pc != lastPiece) { lastPiece = pc; pieceChangedAt = tic; }
		cur = 2;
		if (mode == 1) Through(mo);
		else if (mode == 2) EveryGate(mo);
		else if (mode == 3) BigOnes(mo);
		else if (mode == 4) CyberFight(mo);
		else if (mode == 5) NeverWoken(mo);
		else if (mode == 6) Musics26(mo);
		else if (mode == 7) Leash26(mo);
		else if (mode == 8) Traps26(mo);
		else if (mode == 9) Views26(mo);
		else if (mode == 10) Tour26(mo);
		else if (mode == 11) CitadelWalk(mo);
		else if (mode == 12) Barrels26(mo);
		else if (mode == 13) FarSides26(mo);
		else if (mode == 16) PairWalk(mo);
		Drive(mo);
		if (mode != 1 && mode != 9 && mode != 10 && mode != 11 && mode != 12 && mode != 13 && mode != 16 && tic == cur + 2) Console.Printf("AJARTEST map26Done=1 checks=%d failed=%d", checks, fails);
	}

	// === MODE=16 (rough): the way with the Pair ==================================================================
	// The three cards given, the arena's monsters alone kept. Put from place to place (id's own ways between are MODE 1's
	// and 11's); every door taken, hung and walked through by the player's own USE and keys.
	void Shot(string what) { Info(String.Format("view at tic %d: %s; ", tic, what) .. Where(players[consoleplayer].mo)); }
	void Walked(Actor mo, string name, int from, int to, int piece, AjarDoor held = null)
	{
		if (At()) Into(mo, from, 60);
		if (Seg(45) && tt == 44) { Keys(); Check(name, CameOut(mo, to, piece) && h.carried == held, OutAt(mo, to)); }
	}
	void HangHere(Actor mo, AjarDoor d, int id, string name)
	{
		if (At()) PoseAt(mo, id, 48);
		if (At()) PressUse(mo);
		if (At()) Check(name, d.frame && d.frame.args[0] == id && !h.carried, h.said);
		if (Seg(10)) {}
	}
	void TakeHere(Actor mo, AjarDoor d, int id, string name)
	{
		if (At()) UseLeaf(mo, d, id);
		if (At()) PressUse(mo);
		if (At()) Check(name, h.carried == d && !d.frame, h.said .. "; " .. Where(mo));
	}
	void PairWalk(Actor mo)
	{
		if (At())
		{
			for (int k = 0; k < horde.Size(); k++) Remove(horde[k]);
			for (int k = 0; k < closet.Size(); k++) Remove(closet[k]);
			for (int k = 0; k < wave.Size(); k++) Remove(wave[k]);
			for (int k = 0; k < wave2.Size(); k++) Remove(wave2[k]);
			Remove(cyber);
			mo.GiveInventory("RedCard", 1); mo.GiveInventory("YellowCard", 1); mo.GiveInventory("BlueCard", 1);
			Check("theDoorsAtHome", teal && teal2 && !tealRusted && !teal.frame && !teal2.frame && !blue.frame && (blue.pos.xy - (DX - 656, DY - 200)).Length() < 1
				&& ThingsIn("BlueSkull", -32768, -32768, 32767, 32767) + ThingsIn("RedSkull", -32768, -32768, 32767, 32767) + ThingsIn("YellowSkull", -32768, -32768, 32767, 32767) == 0,
				"the leaves " .. Where(teal) .. ", " .. Where(teal2) .. "; BLUE " .. Where(blue));
		}
		// 1 hub NW by the yellow card; both leaves; the first out through the gate
		if (At()) PoseAt(mo, NW, 48);
		if (At()) PressUse(mo);
		if (Seg(40) && tt == 39) Check("nwOpensWithTheYellowCard", GateOpen(NW) > 56, String.Format("%.0f open", GateOpen(NW)));
		if (At()) Pose(mo, 1110, 3420, 262);
		if (Seg(80) && tt == 5) Shot("the two leaves in hub NW");
		if (At()) { ledges0 = FloorOf(TAG_LEDGES); Pose(mo, 1120, 3300, 270); }
		if (At()) PressUse(mo);
		if (At()) Check("theNichesLeafTaken", h.carried == teal, h.said .. "; " .. Where(mo));
		if (Seg(60) && tt == 59) Check("theLedgesGoDownWithALeaf", lv.ledgesDown && FloorOf(TAG_LEDGES) < ledges0 - 32, String.Format("the ledges' floor %.0f (from %.0f)", FloorOf(TAG_LEDGES), ledges0));
		if (At()) { Pose(mo, 1808, 2784, 315); PressUse(mo); }
		if (Seg(40)) {}
		if (At()) WalkTo(1900, 2680);
		if (Seg(40) && tt == 39) { walking = false; Keys(); Check("backIntoTheHubWithTheLeaf", PieceOf(mo) == 1 && InHub(mo) && h.carried == teal, Where(mo)); }
		// 2 the Circle's exit room: the leaf hung in the new frame there; the second leaf brought through the doorway into The
		// Citadel, hung in the courtyard's new frame; the Pair walked both ways
		HangHere(mo, teal, FOX, "aLeafHungInTheExitRoom112");
		if (At()) { Vector2 n = (cos(teal2.angle), sin(teal2.angle)); Pose(mo, teal2.pos.x + n.x * 48, teal2.pos.y + n.y * 48, teal2.angle + 180); }
		if (At()) PressUse(mo);
		if (At()) Check("theLeafBesideTheNicheTaken", h.carried == teal2, h.said .. "; " .. Where(mo));
		Walked(mo, "theSecondLeafIntoTheCitadel", WAY3IN, WAY3OUT, 6, teal2);
		HangHere(mo, teal2, FTC, "aLeafHungInTheCourtyard110");
		Walked(mo, "thePairFromTheCourtyardToTheExitRoom", FTC, FOX, 5);
		Walked(mo, "andBack", FOX, FTC, 6);
		// 3 the arena: 666, 667, up the stair, BLUE
		Walked(mo, "intoTheArena", WAY2IN, WAY2OUT, 4);
		if (At()) for (int k = 0; k < mancubi.Size(); k++) Kill(mancubi[k], mo);
		if (Seg(140) && tt == 139) Check("mancubiDead666", FloorOf(666) < 100, String.Format("a 666 sector's floor %.0f", FloorOf(666)));
		if (At()) for (int k = 0; k < arachs.Size(); k++) Kill(arachs[k], mo);
		if (Seg(140) && tt == 139) Check("arachnotronsDead667", FloorOf(667) > 23.9 && lv.stairUp, String.Format("the first step %.1f", FloorOf(667)));
		if (At()) Pose(mo, DX - 656, DY - 400, 90);
		if (Seg(80) && tt == 5) Shot("BLUE at the stair's top");
		if (At()) { Pose(mo, DX - 656, DY - 330, 90); WalkTo(DX - 656, DY - 236); }
		if (Seg(40) && tt == 39) { walking = false; Keys(); Check("upTheStair", abs(mo.pos.z - 40) < 0.1, Where(mo)); }
		if (At()) { Pose(mo, DX - 656, DY - 246, 90); PressUse(mo); }
		if (At()) Check("blueTakenAtTheStairsTop", h.carried == blue, h.said .. "; " .. Where(mo));
		// 4 BLUE in the arena's frame 104: into the night room on foot, across it, back out
		HangHere(mo, blue, FDN, "blueHungInTheArena104");
		Walked(mo, "throughBlueIntoTheNightRoom", FDN, FBLUE, 0);
		if (At()) Pose(mo, NX + 24, NY + 176, 337);
		if (Seg(80) && tt == 5) Shot("the night room entered through BLUE");
		if (At()) WalkTo(NX + 280, NY + 128);
		if (Seg(60) && tt == 59) { walking = false; Keys(); Check("acrossTheWholeRoom", PieceOf(mo) == 0 && mo.pos.x > NX + 200, Where(mo)); }
		if (At()) { Pose(mo, NX + 224, NY + 100, 270); PressUse(mo); }
		if (Seg(40) && tt == 39) Check("theBarsStayShut", BarOpen(0) < 1 && BarOpen(1) < 1 && BarOpen(2) < 1, Bars());
		if (At()) Pose(mo, NX + 224, NY + 170, 270);
		if (Seg(80) && tt == 5) Shot("the bars from inside, the forecourt beyond");
		Walked(mo, "backOutThroughBlue", FBLUE, FDN, 4);
		// 5 the second leaf in through BLUE, into 109; the first into the forecourt's new frame
		TakeHere(mo, teal2, FTC, "theCourtyardsLeafTakenDown");
		Walked(mo, "aLeafCarriedInThroughBlue", FDN, FBLUE, 0, teal2);
		HangHere(mo, teal2, FNR, "aLeafHungIn109");
		Walked(mo, "outAgainThroughBlue", FBLUE, FDN, 4);
		TakeHere(mo, teal, FOX, "theExitRoomsLeafTakenDown");
		HangHere(mo, teal, FTF, "theOtherLeafHungInTheForecourt111");
		// 6 BLUE taken down, carried in through the Pair, hung in the brass frame; through it
		TakeHere(mo, blue, FDN, "blueTakenDown");
		Walked(mo, "blueCarriedInThroughThePair", FTF, FNR, 0, blue);
		HangHere(mo, blue, BRASS, "blueInTheBrassFrame");
		if (At()) Check("theWayOutBuilt", h.wayOutBuilt, h.said);
		if (At()) Into(mo, BRASS, 48);
		if (Seg(60) && tt == 59) { Check("levelNotEnded", false, Where(mo)); Console.Printf("AJARTEST map26Done=1 checks=%d failed=%d", checks, fails); }
	}

	// === MODE=1: the way through ================================================================================
	int crushedN, cameN, intoBoxN, crusherFrom, firstHit, goAt, inBoxAt, secrets0, secrets1, armour0;
	// id's blue armour in Underhalls' secret room (MAP02's thing 116, own (1040, 320)) still lying there
	bool BlueArmourLeft()
	{
		let it = ThinkerIterator.Create("BlueArmor");
		Actor a;
		while (a = Actor(it.Next())) if ((a.pos.xy - (AX + 1040, AY + 320)).Length() < 32) return true;
		return false;
	}
	// from the start into room 7: the ways' corners in turn, walked at (WalkTo); on every tic no step longer than a walk's
	static const double WIX[] = { 544, 560, 576, 576, 576, 992, 992, 1424, 1424, 1520, 1600 };
	static const double WIY[] = { 800, 900, 1160, 1300, 1536, 1536, 1664, 1664, 1616, 1608, 1580 };
	int wiAt, wiDone;
	double wiZ, wiJump;
	Vector3 wiLast;
	void WalkIn(Actor mo)
	{
		if (tt > 0) wiJump = max(wiJump, (mo.pos.xy - wiLast.xy).Length());
		wiLast = mo.pos;
		wiZ = max(wiZ, mo.pos.z);
		if (wiAt < WIX.Size())
		{
			Vector2 g = (WIX[wiAt], WIY[wiAt]);
			if ((mo.pos.xy - g).Length() < 12) { wiAt++; if (wiAt < WIX.Size()) g = (WIX[wiAt], WIY[wiAt]); }
			if (wiAt < WIX.Size()) WalkTo(g.x, g.y);
			else { Keys(); mo.vel = (0, 0, 0); wiDone = tt; }
		}
		if (tt == 499)
		{
			Keys();
			Check("walksFromTheStartIntoUnderhalls", PieceOf(mo) == 3 && wiAt == WIX.Size() && abs(mo.pos.z) < 0.01 && wiJump < 17 && !h.carried,
				String.Format("%d of %d corners, there after %d tics, the longest step %.2f; ", wiAt, WIX.Size(), wiDone, wiJump) .. Where(mo));
		}
	}
	double ledges0;
	Array<Actor> wentInBox, cameThrough, crushedList;
	double ceil0, riverFrom;
	Array<Actor> knights;
	int kHitCyber, cHitKnights, kInK;
	bool hordeWatched;
	int firstCrushAt;
	// the horde, every tic from the switch on: who went into the box, came through RED, was crushed
	void TrackHorde()
	{
		Sector box = Tagged(TAG_CRUSH);
		for (int k = 0; k < horde.Size(); k++)
		{
			Actor a = horde[k];
			if (!a) continue;
			if (a.health > 0 && a.CurSector == box && wentInBox.Find(a) == wentInBox.Size()) wentInBox.Push(a);
			if (a.health > 0 && PieceOf(a) == 1 && cameThrough.Find(a) == cameThrough.Size()) cameThrough.Push(a);
			if (a.health <= 0 && DamageTo(a, "Crush") > 0 && crushedList.Find(a) == crushedList.Size())
			{
				crushedList.Push(a);
				if (!firstCrushAt) firstCrushAt = tic;
			}
		}
	}
	void Through(Actor mo)
	{
		if (hordeWatched) TrackHorde();
		// 1 the start, Entryway's hall, empty hands; on foot off the ledge, by the stair and the green corridor and down the
		// passage into Underhalls' room 7, by his own keys alone (WalkIn)
		if (At())
		{
			Check("startsInEntryway", PieceOf(mo) == 7 && (mo.pos - (EX - 96, EY + 784, 56)).Length() < 0.01 && abs(Actor.DeltaAngle(mo.angle, 90)) < 0.01
				&& !h.carried && !mo.CountInv("RedCard"), Where(mo));
			wiAt = 0; wiZ = 0; wiJump = 0; wiLast = mo.pos;
		}
		if (Seg(500)) WalkIn(mo);
		// the red door refuses without the red card
		if (At())
		{
			Info("kept for the fights: " .. Count());
			imps.Clear(); for (int k = 0; k < closet.Size(); k++) imps.Push(closet[k]);
			Pose(mo, 2016, 1448, 90);
		}
		if (At()) PressUse(mo);
		if (Seg(40) && tt == 39) Check("redDoorRefusesWithoutTheCard", Opening(Tagged(TAG_J1DOOR)) < 1, String.Format("the door %.0f open; the line had the USE %d", Opening(Tagged(TAG_J1DOOR)), lineUsed && lineUsed.special == 13));
		// 2 GREEN, leaning by frame 101, hung there by USE; through it into the closet, behind the imps
		HangByUse(mo, green, FA, "greenHungInA");
		if (At()) Into(mo, FA);
		if (Seg(40))
		{
			// (Near: since 2026-12-16 the start lies in front of GREEN's far side's line too, far off it)
			if (PieceOf(mo) == 3 && Near(mo, FGREEN, 200) && -Past(FGREEN, mo.pos.xy) >= 40 && fwd) { Keys(); mo.vel = (0, 0, 0); }
			if (tt == 39) { Keys(); Check("throughGreenIntoTheCloset", PieceOf(mo) == 3 && Near(mo, FGREEN, 200), OutAt(mo, FGREEN) .. ";" .. ImpsSeen(mo)); }
		}
		if (At()) Pose(mo, AX + 1612, AY + 975, 180);       // round the corner, at the closet's north-east corner
		if (Seg(140))
		{
			if (tt % 35 == 0) Info(String.Format("behind the imps, %d tics: %s;%s", tt, Where(mo), ImpsSeen(mo)));
			if (tt == 139) Check("impsUnawareBehindTheirBacks", AwareOf(closet) == 0 && Living(closet) > 0, String.Format("%d of %d aware;%s", AwareOf(closet), Living(closet), ImpsSeen(mo)));
		}
		// killed from behind, each by shots of the super shotgun (given: the one in the bay is picked up after)
		if (Seg(120))
		{
			if (tt % 12 == 0)
				for (int k = 0; k < closet.Size(); k++)
				{
					Actor a = closet[k];
					if (!a || a.health <= 0) continue;
					mo.angle = mo.AngleTo(a);
					for (int s = 0; s < 7; s++) mo.LineAttack(mo.angle + frandom(-5.6, 5.6), 2048, 0, 5 * random(1, 3), 'Hitscan', "BulletPuff");
					break;
				}
			if (tt == 119)
			{
				int turned = 0;
				for (int k = 0; k < closet.Size(); k++) if (closet[k] && closet[k].health > 0) turned++;
				Check("impsKilledFromBehind", Living(closet) == 0, String.Format("%d alive", Living(closet)));
			}
		}
		if (At()) { Pose(mo, AX + 1696, AY + 1020, 270); WalkTo(AX + 1696, AY + 930); }
		if (Seg(30) && tt == 29) Check("superShotgunInTheBay", mo.CountInv("SuperShotgun") > 0, Where(mo));
		if (At()) Into(mo, FGREEN, 60);
		if (Seg(50) && tt == 49) { Keys(); Check("backThroughGreen", CameOut(mo, FA, 3), OutAt(mo, FA)); }
		// 3 the red card: the trap opens both closets (one already emptied)
		if (At()) Pose(mo, AX + 1176, AY + 476, 90);
		if (At()) Keys(WALKKEY);
		if (Seg(40) && tt == 39)
		{
			Keys();
			int n = 0, open = 0;
			let it = level.CreateSectorTagIterator(TAG_TRAP);
			int i;
			while ((i = it.Next()) >= 0) { n++; if (Opening(level.sectors[i]) > 56) open++; }
			Check("redCardSpringsTheTrap", mo.CountInv("RedCard") > 0 && n == 2 && open == 2, String.Format("red card %d; %d of %d tag-1 doors open", mo.CountInv("RedCard"), open, n));
		}
		// 4 the red door, J1, the hub's S door
		if (At()) Pose(mo, 2016, 1448, 90);
		if (At()) PressUse(mo);
		if (Seg(40) && tt == 39) Check("redDoorOpensWithTheCard", Opening(Tagged(TAG_J1DOOR)) > 56, String.Format("%.0f open", Opening(Tagged(TAG_J1DOOR))));
		if (At()) WalkTo(2016, 1700);
		if (Seg(70)) {}
		if (At()) WalkTo(2016, 2000);
		if (Seg(60)) {}
		if (At()) WalkTo(2016, 2320);
		if (Seg(70) && tt == 69) Info("in J1 before the S door: " .. Where(mo));
		if (At()) { Pose(mo, 2016, 2320, 90); PressUse(mo); }
		if (Seg(30)) {}
		if (At()) WalkTo(2016, 2500);
		if (Seg(60) && tt == 59) { Keys(); Check("j1IntoTheHub", PieceOf(mo) == 1 && mo.pos.y > 2400, Where(mo)); }
		// 5 the locks of the hub and J2 refuse without their keys
		if (At()) PoseAt(mo, NW, 48);
		if (At()) PressUse(mo);
		if (Seg(40) && tt == 39) Check("nwRefusesWithoutTheYellow", GateOpen(NW) < 1, String.Format("%.0f open", GateOpen(NW)));
		if (At()) PoseAt(mo, SE, 48);
		if (At()) PressUse(mo);
		if (Seg(40) && tt == 39) Check("seRefusesWithoutTheBlue", GateOpen(SE) < 1, String.Format("SE %.0f open", GateOpen(SE)));
		// 6 RED from N's alcove into E; through it into the crusher's box
		if (At()) PoseAt(mo, N, 48);
		if (At()) PressUse(mo);
		if (Seg(40) && tt == 39) Info(String.Format("N %.0f open", GateOpen(N)));
		if (At()) { Pose(mo, 2016, 2900, 90); }
		if (At()) { red.Used(mo); if (h.carried != red) Info("RED: taken by script"); if (h.carried != red) { h.carried = red; red.carried = true; red.Hide(); } }
		if (At()) Check("redTakenFromN", h.carried == red, Where(mo));
		if (At()) PoseAt(mo, E, 48);
		if (At()) PressUse(mo);
		if (At()) Check("redHungInE", red.frame && red.frame.args[0] == E && !h.carried, h.said);
		if (Seg(20)) {}
		if (At()) Into(mo, E);
		if (Seg(30) && tt == 29) { Keys(); Check("throughRedIntoTheBox", CameOut(mo, FRED, 2) && mo.CurSector == Tagged(TAG_CRUSH), OutAt(mo, FRED)); }
		// 7 the crusher's fight: the switch, the pen opens; back through the box and RED; what follows comes through the box
		if (At())
		{
			ceil0 = CZ(Tagged(TAG_CRUSH));
			riverFrom = FloorOf(TAG_RIVER);
			mo.player.cheats &= ~CF_NOTARGET;
			Pose(mo, CX2 + 486, CY2 + 800, 0);
		}
		if (At()) { PressUse(mo); crusherFrom = tic; hordeWatched = true; }
		if (Seg(70) && tt == 69)
		{
			Check("switchStartsTheCrusher", CZ(Tagged(TAG_CRUSH)) < ceil0 - 16, String.Format("ceiling %.0f (%.0f at rest)", CZ(Tagged(TAG_CRUSH)), ceil0));
			Check("switchOpensThePen", FloorOf(TAG_RIVER) >= riverFrom + 55.9, String.Format("the river's floor %.1f (from %.1f)", FloorOf(TAG_RIVER), riverFrom));
			// the horde has seen him at the switch
			for (int k = 0; k < horde.Size(); k++) if (horde[k] && horde[k].health > 0 && !horde[k].target) { horde[k].target = mo; horde[k].SetState(horde[k].SeeState); }
		}
		// he runs back across the hall to just south of the box, and waits there for the first of the horde (at most 300 tics);
		// then into the box from the south and into RED's far side in its north wall, they at his heels
		if (Seg(60)) RunTo(mo, CX2 - 60, CY2 + 860);
		if (Seg(420))
		{
			double near = 1e9;
			for (int k = 0; k < horde.Size(); k++) if (horde[k] && horde[k].health > 0) near = min(near, (horde[k].pos.xy - mo.pos.xy).Length());
			if (!goAt && tt % 35 == 0) Info(String.Format("waiting south of the box: the nearest of the horde %.0f away", near));
			if (!goAt && (near < 150 || tt >= 300))
			{
				goAt = tt;
				int awake = 0, inHall = 0;
				for (int k = 0; k < horde.Size(); k++) if (horde[k] && horde[k].health > 0) { if (horde[k].target) awake++; if (horde[k].pos.x > CX2 - 40) inHall++; }
				Info(String.Format("off to the box %d tics after the switch: %s; the nearest of the horde %.0f away; %d of %d awake, %d in the hall's east part", tic - crusherFrom, Where(mo), near, awake, Living(horde), inHall));
			}
			if (!goAt) Keys();
			else if (PieceOf(mo) != 1 && tt == goAt + 70)
			{
				// (the crowd in the box between him and the door: a player would fight his way; the test puts him there)
				Info(String.Format("held up by the horde at %s: put 40 in front of RED's far side", Where(mo)));
				PoseAt(mo, FRED, 40);
				Keys(RUNKEY);
			}
			else if (PieceOf(mo) != 1 && tt > goAt + 70) { mo.angle = InAngle(FRED) + 180; Keys(RUNKEY); }
			else if (PieceOf(mo) != 1)
			{
				if (abs(mo.pos.x - (CX2 - 160)) > 16 && mo.pos.y < CY2 + 1100) RunTo(mo, CX2 - 160, max(mo.pos.y + 40, CY2 + 900));
				else RunTo(mo, CX2 - 160, CY2 + 1400);
			}
			else if (fwd) { Keys(); mo.vel = (0, 0, 0); Info(String.Format("through RED %d tics after the switch", tic - crusherFrom)); }
			if (tt == 419) { Keys(); Check("backIntoTheHub", PieceOf(mo) == 1, Where(mo)); PoseAt(mo, E, 200, false); mo.angle = InAngle(E) + 180; }
		}
		if (Seg(1050))
		{
			Sector box = Tagged(TAG_CRUSH);
			// what comes through is killed in the hub (as the player holding it would), so that more come
			for (int k = 0; k < cameThrough.Size(); k++) if (cameThrough[k] && cameThrough[k].health > 0 && (cameThrough[k].pos.xy - mo.pos.xy).Length() < 400) Kill(cameThrough[k], mo);
			if (tt % 175 == 0)
			{
				// where the horde is: by sector
				Array<int> secs, ns;
				for (int k = 0; k < horde.Size(); k++)
				{
					if (!horde[k] || horde[k].health <= 0) continue;
					int si = horde[k].CurSector.Index();
					int at = secs.Find(si);
					if (at == secs.Size()) { secs.Push(si); ns.Push(1); } else ns[at]++;
				}
				string hs = "";
				for (int k = 0; k < secs.Size(); k++) hs = hs .. String.Format(" s%d:%d", secs[k], ns[k]);
				Info(String.Format("the horde by sector at %d tics:%s; e.g. %s target %s", tt, hs, Where(horde[0]), horde[0] && horde[0].target ? "" .. horde[0].target.GetClassName() : "none"));
			}
			if (tt % 350 == 349) Info(String.Format("the crusher's fight, %d tics: %d of %d into the box, %d crushed, %d through RED; ceiling %.0f", tt + 1, wentInBox.Size(), horde.Size(), crushedList.Size(), cameThrough.Size(), CZ(box)));
			if (tt == 1049)
			{
				Check("followersCrushedInTheBox", crushedList.Size() > 0, String.Format("%d crushed of %d that went into the box (%.0f%%); %d came through RED; %d of the horde (%d) alive", crushedList.Size(), wentInBox.Size(),
					wentInBox.Size() ? 100.0 * crushedList.Size() / wentInBox.Size() : 0, cameThrough.Size(), Living(horde), horde.Size()));
				Check("followersComeThroughRed", cameThrough.Size() > 0, String.Format("%d", cameThrough.Size()));
				Info(String.Format("the crusher's fight: the first crushed %d tics after the switch; %d killed by the crusher (%.0f%% of the horde, %d)", firstCrushAt ? firstCrushAt - crusherFrom : -1,
					crushedList.Size(), 100.0 * crushedList.Size() / max(1, horde.Size()), horde.Size()));
				hordeWatched = false;
			}
		}
		// the rest of the horde killed; the switch stops the crusher
		if (At()) { for (int k = 0; k < horde.Size(); k++) Kill(horde[k], mo); mo.player.cheats |= CF_NOTARGET; TakeDown(red); Pose(mo, CX2 + 486, CY2 + 800, 0); }
		if (At()) PressUse(mo);
		if (At()) ceil0 = CZ(Tagged(TAG_CRUSH));
		if (Seg(35) && tt == 34) Check("switchAgainStopsTheCrusher", abs(CZ(Tagged(TAG_CRUSH)) - ceil0) < 0.01 && lv.presses == 2, String.Format("ceiling %.1f, %.1f when used; presses %d", CZ(Tagged(TAG_CRUSH)), ceil0, lv.presses));
		// 7b the secret: the nook at the river's end, open since the switch; VIOLET; out by id's teleporter; VIOLET in
		// frame 103; through it into Underhalls' blue armour room; out by VIOLET again (the fourth version)
		if (At())
		{
			secrets0 = level.found_secrets;
			Sector nook = Tagged(TAG_NOOK);
			Check("nookOpenAfterTheSwitch", nook && Opening(nook) > 100, String.Format("the nook %.0f high, its floor %.0f; the river's %.0f", nook ? Opening(nook) : -1, nook ? FZ(nook) : 0, FloorOf(TAG_RIVER)));
			Pose(mo, CX2 + 470, CY2 + 352, 0);
			WalkTo(CX2 + 584, CY2 + 352);
		}
		if (Seg(50) && tt == 49) Check("intoTheNookFromTheRiver", mo.CurSector == Tagged(TAG_NOOK), Where(mo) .. String.Format("; secrets %d of %d", level.found_secrets, level.total_secrets));
		if (At()) { mo.angle = 270; violet.Used(mo); if (h.carried != violet) { h.carried = violet; violet.carried = true; violet.Hide(); Info("VIOLET: taken by script"); } }
		if (At()) { Check("violetTaken", h.carried == violet, Where(mo)); WalkTo(CX2 + 608, CY2 + 224); }
		if (Seg(40))
		{
			// (teleported: the walk ends there)
			if (walking && (mo.pos.xy - (CX2 + 608, CY2 + 224)).Length() > 160) { walking = false; Keys(); Info("teleported out of the nook to " .. Where(mo)); }
			if (tt == 39) { Keys(); Check("outOfTheNookByIdsTeleporter", PieceOf(mo) == 2 && mo.CurSector != Tagged(TAG_NOOK) && mo.pos.z > CZFLOOR + 60, Where(mo)); }
		}
		if (At()) PoseAt(mo, FC2, 48);
		if (At()) PressUse(mo);
		if (At()) Check("violetHungInC", violet.frame && violet.frame.args[0] == FC2 && !h.carried, h.said);
		if (Seg(20)) {}
		if (At()) Into(mo, FC2);
		if (Seg(30) && tt == 29) { Keys(); Check("throughVioletIntoTheBay", CameOut(mo, FVIOLET, 3), OutAt(mo, FVIOLET)); }
		if (At()) { secrets1 = level.found_secrets; armour0 = mo.CountInv("BasicArmor") ? BasicArmor(mo.FindInventory("BasicArmor")).Amount : 0; WalkTo(AX + 1040, AY + 320); }
		if (Seg(60) && tt == 59)
		{
			int arm = mo.CountInv("BasicArmor") ? BasicArmor(mo.FindInventory("BasicArmor")).Amount : 0;
			Check("theBlueArmourRoomBySecret", PieceOf(mo) == 3 && level.found_secrets > secrets1 && arm >= 200 && !BlueArmourLeft(), String.Format("%s; secrets %d (%d before the nook, %d in the bay) of %d; armour %d (was %d); id's blue armour there taken %d", Where(mo), level.found_secrets, secrets0, secrets1, level.total_secrets, arm, armour0, !BlueArmourLeft()));
		}
		// (the fourth version: id's teleporter there is plain floor, its ledge a window: out by VIOLET's far side, into C)
		if (At()) Into(mo, FVIOLET, 60);
		if (Seg(40) && tt == 39) { Keys(); Check("outOfTheArmourRoomByViolet", CameOut(mo, FC2, 2), OutAt(mo, FC2)); }
		// 8 the yellow card at the pen's back; the hub's wave
		if (At()) { Pose(mo, CX2 - 784, CY2 + 360, 270); WalkTo(CX2 - 784, CY2 + 304); }
		if (Seg(30) && tt == 29) Check("yellowCardAtThePensBack", mo.CountInv("YellowCard") > 0, Where(mo));
		if (Seg(5) && tt == 4)
		{
			int n = 0;
			for (int k = 0; k < wave.Size(); k++) if (wave[k] && wave[k].health > 0 && PieceOf(wave[k]) == 1 && (wave[k].pos.xy - (2016, 2592)).Length() < 260) n++;
			Check("waveIntoTheHub", lv.waveIn && n == Living(wave) && n > 0, String.Format("%d of %d in the hub", n, Living(wave)));
			for (int k = 0; k < wave.Size(); k++) Kill(wave[k], mo);
		}
		// 9 YELLOW from W (the red card opens it) into C's frame 102 facing a group; the cyberdemon's fight through it
		if (At()) PoseAt(mo, W, 48);
		if (At()) PressUse(mo);
		if (Seg(40) && tt == 39) Check("wOpensWithTheRedCard", GateOpen(W) > 56, String.Format("%.0f open", GateOpen(W)));
		if (At()) { Pose(mo, 1690, 2592, 180); yellow.Used(mo); if (h.carried != yellow) { h.carried = yellow; yellow.carried = true; yellow.Hide(); Info("YELLOW: taken by script"); } }
		if (At()) HangIn(yellow, FC1, mo);
		if (At()) { Check("yellowHungInC", yellow.frame && yellow.frame.args[0] == FC1, h.said); Pose(mo, CX2 + 300, CY2 + 700, 0); }
		CyberRound(mo, "", 700);
		if (At()) Check("theFightGoesOnAcrossTheDoor", firstHit > 0 && cHitKnights > 0 && (kHitCyber > 0 || kInK > 0), String.Format("after the first hit: knights on the cyberdemon %d, the cyberdemon on knights %d; %d knights in K", kHitCyber, cHitKnights, kInK));
		// the blue card behind the cyberdemon; back through YELLOW; YELLOW taken down
		if (At()) { for (int k = 0; k < knights.Size(); k++) Remove(knights[k]); Pose(mo, 1320, 2016, 180); WalkTo(1248, 2016); }
		if (Seg(30) && tt == 29)
		{
			Check("blueCardBehindTheCyberdemon", mo.CountInv("BlueCard") > 0, Where(mo));
			int n = 0;
			for (int k = 0; k < wave2.Size(); k++) if (wave2[k] && wave2[k].health > 0 && PieceOf(wave2[k]) == 1 && (wave2[k].pos.xy - (2016, 2592)).Length() < 260) n++;
			Check("secondWaveIntoTheHub", lv.wave2In && n == Living(wave2) && n > 0, String.Format("%d of %d in the hub", n, Living(wave2)));
			for (int k = 0; k < wave2.Size(); k++) Kill(wave2[k], mo);
		}
		if (At()) { PoseAt(mo, FYELLOW, 80); Keys(WALKKEY); }
		if (Seg(50) && tt == 49) { Keys(); Check("backThroughYellow", CameOut(mo, FC1, 2), OutAt(mo, FC1)); }
		if (At()) { TakeDown(yellow); Info("YELLOW taken down: " .. Where(cyber)); }
		// 10 NW (the yellow card): BLUE out of the red skull's niche, the ledges down; back by NW's far face (the key); SE
		// with the blue card (BLUE in hand: the first USE opens it), the corridor, the pit, the doorway into the arena
		if (At()) PoseAt(mo, NW, 48);
		if (At()) PressUse(mo);
		if (Seg(40) && tt == 39) Check("nwOpensWithTheYellowCard", GateOpen(NW) > 56, String.Format("%.0f open", GateOpen(NW)));
		if (At()) WalkTo(1700, 2900);
		if (Seg(50) && tt == 49) Info("behind NW: " .. Where(mo));
		if (At()) { ledges0 = FloorOf(TAG_LEDGES); Pose(mo, 1120, 3300, 270); blue.Used(mo); if (h.carried != blue) { h.carried = blue; blue.carried = true; blue.Hide(); Info("BLUE: taken by script"); } }
		if (At()) Check("blueTakenFromTheNiche", h.carried == blue, Where(mo));
		if (Seg(60) && tt == 59) Check("theLedgesGoDownWithBlue", lv.ledgesDown && FloorOf(TAG_LEDGES) < ledges0 - 32, String.Format("the ledges' floor %.0f (from %.0f)", FloorOf(TAG_LEDGES), ledges0));
		if (At()) Pose(mo, 1808, 2784, 315);
		if (At()) PressUse(mo);
		if (Seg(40) && tt == 39) Check("nwFromBehindWithTheKey", GateOpen(NW) > 56 && h.carried == blue, String.Format("NW %.0f open; %s", GateOpen(NW), Where(mo)));
		if (At()) WalkTo(1900, 2680);
		if (Seg(40) && tt == 39) Check("backIntoTheHubWithBlue", PieceOf(mo) == 1 && InHub(mo) && h.carried == blue, Where(mo));
		// 10b BLUE hung early in E: through it BLUE's far side, its recess behind the pane of glass in the night room's west
		// mouth (since 2026-12-05; until then a grille across the room's middle): walked at straight and aslant, and run
		// at from the hub, nobody passes; the room is seen through it (the brass frame, the skulls, the rusted leaf), a
		// shot and a rocket do not pass; back through BLUE from where he stands (turned round), BLUE taken down again
		if (At()) PoseAt(mo, E, 48);
		if (At()) PressUse(mo);
		if (At()) Check("blueHungEarlyInE", blue.frame && blue.frame.args[0] == E && !h.carried, h.said);
		if (Seg(20)) {}
		if (At()) { Into(mo, E); paneMax = -99999; }
		if (Seg(30)) { TrackPane(mo); if (tt == 29) { Keys(); Check("throughBlueIntoTheRecessBehindThePane", CameOut(mo, FBLUE, 0) && mo.pos.x < NX, OutAt(mo, FBLUE)); } }
		if (At()) WalkTo(NX + 280, NY + 128);
		if (Seg(60)) { TrackPane(mo); if (tt == 59) { walking = false; Keys(); Check("thePaneStopsAWalk", PieceOf(mo) == 0 && mo.pos.x < NX && paneMax < NX, Where(mo) .. PaneSaid()); } }
		if (At()) WalkTo(NX + 280, NY + 24);
		if (Seg(60)) { TrackPane(mo); if (tt == 59) { walking = false; Keys(); Check("thePaneStopsAWalkAslant", PieceOf(mo) == 0 && mo.pos.x < NX && paneMax < NX, Where(mo) .. PaneSaid()); } }
		if (At()) SeenThroughThePane(mo);
		if (At()) ShotAtThePane(mo);
		if (Seg(40)) { TrackPane(mo); if (tt == 39) ShotsStopped(mo); }
		if (At()) { Pose(mo, mo.pos.x, mo.pos.y, 180); Keys(WALKKEY); }
		if (Seg(40) && tt == 39) { Keys(); Check("backThroughBlueIntoTheHub", CameOut(mo, E, 1), OutAt(mo, E)); }
		if (At()) { PoseAt(mo, E, 160); Keys(RUNKEY); }
		if (Seg(60)) { TrackPane(mo); if (tt == 59) { Keys(); Check("thePaneStopsARun", CameOut(mo, FBLUE, 0) && mo.pos.x < NX && paneMax < NX, OutAt(mo, FBLUE) .. PaneSaid()); } }
		if (At()) { Pose(mo, mo.pos.x, mo.pos.y, 180); Keys(WALKKEY); }
		if (Seg(40) && tt == 39) { Keys(); Check("backThroughBlueIntoTheHubAfterTheRun", CameOut(mo, E, 1), OutAt(mo, E)); }
		if (At()) UseLeaf(mo, blue, E);
		if (At()) Check("blueTakenDownFromE", h.carried == blue && !blue.frame, h.said);
		if (At()) PoseAt(mo, SE, 48);
		if (At()) PressUse(mo);
		if (Seg(40) && tt == 39) Check("seOpensWithTheBlueCardBlueInHand", GateOpen(SE) > 56 && h.carried == blue && !blue.frame, String.Format("SE %.0f open; %s", GateOpen(SE), h.said));
		if (At()) WalkTo(2300, 2200);
		if (Seg(60)) {}
		if (At()) WalkTo(2720, 1920);
		if (Seg(120) && tt == 119) Check("theCorridorBehindSE", PieceOf(mo) == 1 && mo.pos.x > 2600 && mo.pos.y < 2200 && abs(mo.pos.z - 8) < 1, Where(mo));
		if (At()) WalkTo(3040, 1760);
		if (Seg(70) && tt == 69) Check("downIntoThePit", mo.pos.z < -40 && mo.pos.x > 2900, Where(mo));
		if (At()) Into(mo, WAYIN, 60);
		if (Seg(30) && tt == 29) { Keys(); Check("throughTheDoorwayIntoTheCirclesEastCourt", CameOut(mo, WAYOUT, 5) && h.carried == blue, OutAt(mo, WAYOUT)); }
		if (At()) Check("noLastFightInTheCircle", !c.lastFight && !lv.lastFightSet, Music());
		// 10c the Circle (whole since the fourth version): from the east court west through the porch onto the ring, north
		// about half-way round it to id's blue door on its west side (the blue card opens it), the room behind it (frame
		// 108); id's red door (the red card); id's exit room (the way there on foot is id's: the test puts him there),
		// the third doorway where id's exit switch was, into The Citadel's start
		if (At()) WalkTo(OX + 1580, OY + 1450);
		if (Seg(60)) {}
		if (At()) WalkTo(OX + 1560, OY + 1312);
		if (Seg(60) && tt == 59) Check("fromTheEastCourtToThePorch", PieceOf(mo) == 5 && (mo.pos.xy - (OX + 1560, OY + 1312)).Length() < 64 && abs(mo.pos.z - 136) < 0.5, Where(mo));
		for (int k = 0; k < RING.Size(); k += 2)
		{
			if (At()) WalkTo(OX + RING[k], OY + RING[k + 1]);
			if (Seg(80) && tt == 79) Check("roundTheRing" .. k / 2, PieceOf(mo) == 5 && (mo.pos.xy - (OX + RING[k], OY + RING[k + 1])).Length() < 96 && abs(mo.pos.z - 128) < 0.5, Where(mo));   // (the walk runs on past its point)
		}
		if (At()) { Pose(mo, OX - 150, OY + 1344, 180); PressUse(mo); }
		if (Seg(50) && tt == 49) Check("theBlueDoorOpensWithTheCard", CeilingBeyond(mo) > OPEN_BLUE, String.Format("the door's ceiling at %.0f", CeilingBeyond(mo)));
		if (At()) WalkTo(OX - 440, OY + 1344);
		if (Seg(80) && tt == 79) Check("intoRoom36", PieceOf(mo) == 5 && mo.pos.x < OX - 400 && abs(mo.pos.z - 136) < 0.5, Where(mo));
		if (At()) { Pose(mo, OX - 448, OY + 2224, 90); PressUse(mo); }
		if (Seg(60) && tt == 59) Check("idsRedDoorOpensWithTheCard", Opening(level.PointInSector((OX - 448, OY + 2276))) > 56, String.Format("the red door %.0f open", Opening(level.PointInSector((OX - 448, OY + 2276)))));
		if (At()) Pose(mo, OX + 2250, OY + 2592, 0);
		if (At()) Check("idsExitSwitchIsTheThirdDoorway", L(WAY3IN) && L(WAY3IN).delta.Length() == 64 && lv.exitLines == 0, String.Format("%.0f wide; exit specials in the level %d", L(WAY3IN) ? L(WAY3IN).delta.Length() : 0, lv.exitLines));
		if (At()) Into(mo, WAY3IN, 48);
		if (Seg(30) && tt == 29) { Keys(); Check("throughTheThirdDoorwayIntoTheCitadelsStart", CameOut(mo, WAY3OUT, 6) && h.carried == blue, OutAt(mo, WAY3OUT)); }
		// 10d The Citadel (id's way through the castle: the test puts him in its courtyard), the courtyard's doorway (152)
		// into Dead Simple's block (252)
		if (At()) Into(mo, WAY2IN, 48);
		if (Seg(30) && tt == 29) { Keys(); Check("throughTheCourtyardsDoorwayIntoTheArena", CameOut(mo, WAY2OUT, 4) && h.carried == blue, OutAt(mo, WAY2OUT)); }
		if (At()) Check("lastFightOnTheFirstStep", c.lastFight && lv.lastFightSet && c.playing == "AJM_ENGN", Music());
		// 11 666 and 667, as id made them, on the whole level's mancubi and arachnotrons (The Citadel's and the Circle's
		// arachnotrons are hell knights and a baron: Dead Simple's are all the level has)
		if (At()) { Info(String.Format("666's floors before: %.0f; arachnotrons in the level %d (Dead Simple's %d)", FloorOf(666), Alive("Arachnotron"), Alive("Arachnotron", 4))); for (int k = 0; k < mancubi.Size(); k++) Kill(mancubi[k], mo); }
		if (Seg(140) && tt == 139) Check("mancubiDead666", FloorOf(666) < 100, String.Format("a 666 sector's floor %.0f", FloorOf(666)));
		if (At()) { Info(String.Format("the stair's first step before: %.0f", FloorOf(667))); for (int k = 0; k < arachs.Size(); k++) Kill(arachs[k], mo); }
		if (Seg(140) && tt == 139) Check("arachnotronsDead667", FloorOf(667) > 23.9 && lv.stairUp, String.Format("the first step %.1f (risen at %d)", FloorOf(667), lv.stairAt));
		// an arachnotron raised (as an arch-vile would) and killed again: the step stays where 667 put it (Map26.Keep667)
		if (At()) raised = arachs.Size() > 0 && mo.RaiseActor(arachs[0], 2 /* RF_NOCHECKPOSITION */);
		if (Seg(40) && tt == 39) { Info(String.Format("an arachnotron raised %d, its health %d", raised, raised ? arachs[0].health : 0)); Kill(arachs[0], mo); }
		if (Seg(140) && tt == 139) Check("aRaisedArachnotronKilledAgainRaisesNoMore", raised && arachs[0].health <= 0 && FloorOf(667) < 24.1 && lv.keeper667 != null,
			String.Format("the first step %.1f; the keeper %d", FloorOf(667), lv.keeper667 != null));
		// 12 BLUE left in the yard's north frame (105: one door in hand at a time), up the stair, the first TEAL leaf at
		// its top; hung in frame 104 (the block's north face); BLUE fetched; through TEAL with BLUE into the night room's
		// east half; the skulls on the runner; the bars opened from inside; out to the forecourt and back; BLUE in the
		// brass frame; through it: the level ends
		if (At()) PoseAt(mo, FDYN, 48);
		if (At()) PressUse(mo);
		if (At()) Check("blueLeftInTheYardsFrame", blue.frame && blue.frame.args[0] == FDYN && !h.carried, h.said);
		if (At()) { Pose(mo, DX - 656, DY - 330, 90); WalkTo(DX - 656, DY - 236); }
		if (Seg(40) && tt == 39) Check("upTheStair", abs(mo.pos.z - 40) < 0.1, Where(mo));
		if (At()) { mo.angle = 90; teal.Used(mo); }
		if (At()) Check("theFirstTealLeafAtTheStairsTop", h.carried == teal, h.said .. "; " .. Where(mo) .. "; the leaf " .. Where(teal));
		if (At()) PoseAt(mo, FDN, 48);
		if (At()) PressUse(mo);
		if (At()) Check("tealHungInTheBlocksNorthFrame", teal.frame && teal.frame.args[0] == FDN && !h.carried && teal.args[0] == FNR && tealRusted.args[0] == FDN, h.said);
		if (At()) UseLeaf(mo, blue, FDYN);
		if (At()) Check("blueFetchedFromTheYard", h.carried == blue && !blue.frame, h.said);
		if (At()) Into(mo, FDN);
		if (Seg(30) && tt == 29) { Keys(); Check("throughTealIntoTheNightRoomsEastHalf", CameOut(mo, FNR, 0) && mo.pos.x > NX + 160 && h.carried == blue, OutAt(mo, FNR)); }
		if (At()) WalkTo(NX + 256, NY + 90);
		if (Seg(60) && tt == 59) Check("theThreeSkulls", mo.CountInv("BlueSkull") && mo.CountInv("RedSkull") && mo.CountInv("YellowSkull"), String.Format("blue %d red %d yellow %d; %s", mo.CountInv("BlueSkull"), mo.CountInv("RedSkull"), mo.CountInv("YellowSkull"), Where(mo)));
		for (int k = 0; k < 3; k++)
		{
			if (At()) { Pose(mo, NX + BARX[k], NY + 24, 270); PressUse(mo); }
			if (Seg(5)) {}
		}
		if (Seg(60) && tt == 59) Check("theBarsOpenFromInside", BarOpen(0) > 64 && BarOpen(1) > 64 && BarOpen(2) > 64, Bars());
		if (At()) { Pose(mo, NX + 224, NY + 40, 270); WalkTo(NX + 224, NY - 80); }
		if (Seg(60) && tt == 59) Check("outToTheForecourtWithBlue", PieceOf(mo) == 6 && mo.pos.y < NY - 40 && h.carried == blue, Where(mo) .. "; " .. Bars());
		if (At()) WalkTo(NX + 224, NY + 60);
		if (Seg(60) && tt == 59) Check("backIntoTheEastHalfOnFoot", PieceOf(mo) == 0 && mo.pos.y > NY + 20 && mo.pos.x > NX + 160, Where(mo));
		if (At()) PoseAt(mo, BRASS, 48);
		if (At()) PressUse(mo);
		if (At()) Check("blueInTheBrassFrame", blue.frame && blue.frame.args[0] == BRASS && h.wayOutBuilt, h.said);
		if (At()) Into(mo, BRASS, 48);
		if (Seg(60) && tt == 59) Check("levelNotEnded", false, Where(mo));
	}
	// the pane of glass in the night room's west mouth (x NX, y NY + 64..192; BLUE's far side's portal 16 behind it, at
	// NX - 16): the furthest east the player came while behind it, what is seen and what a shot does
	double paneMax;
	Actor paneZombie;
	int paneZombie0;
	string panePuff;
	double panePuffX;
	void TrackPane(Actor mo)
	{
		if (PieceOf(mo) == 0 && mo.pos.x > NX - 200 && mo.pos.x < NX + 400 && abs(mo.pos.y - (NY + 128)) < 200) paneMax = max(paneMax, mo.pos.x);
	}
	string PaneSaid() { return String.Format("; the furthest east behind the pane NX %+.1f (the pane at NX, the far side's portal at NX - 16)", paneMax - NX); }
	Actor First(class<Actor> cls) { let it = ThinkerIterator.Create(cls); return Actor(it.Next()); }
	void SeenThroughThePane(Actor mo)
	{
		AjarFrame f = h.FindFrame(BRASS);
		Actor sk = First("BlueSkull");
		bool fr = f && mo.CheckSight(f, SF_IGNOREVISIBILITY);
		bool skull = sk && mo.CheckSight(sk, SF_IGNOREVISIBILITY);
		bool leaf = tealRusted && mo.CheckSight(tealRusted, SF_IGNOREVISIBILITY);
		Check("theRoomIsSeenThroughThePane", fr && skull && leaf, String.Format("from %s: the brass frame %d (%s), the blue skull %d (%s), the rusted leaf %d (%s)",
			Where(mo), fr, f ? Where(f) : "none", skull, sk ? Where(sk) : "none", leaf, tealRusted ? Where(tealRusted) : "none"));
	}
	// a zombie in the room before the pane, still; the player fires a bullet at it from behind the pane
	void ShotAtThePane(Actor mo)
	{
		paneZombie = Put("ZombieMan", (NX + 200, mo.pos.y), 180);
		paneZombie0 = paneZombie ? paneZombie.health : 0;
		mo.angle = 0; mo.pitch = 0;
		Actor puff = mo.LineAttack(0, 1024, 0, 50, 'Hitscan', "BulletPuff", LAF_NORANDOMPUFFZ);
		panePuff = puff ? Where(puff) : "none (it hit nothing or the zombie)";
		panePuffX = puff ? puff.pos.x : 99999;
	}
	void ShotsStopped(Actor mo)
	{
		bool whole = paneZombie && paneZombie.health == paneZombie0;
		Check("aShotDoesNotPassThePane", whole && panePuffX < NX + 1, String.Format("the zombie at %s, health %d of %d; the bullet's puff at %s",
			paneZombie ? Where(paneZombie) : "gone", paneZombie ? paneZombie.health : 0, paneZombie0, panePuff));
		Remove(paneZombie);
	}
	static const double BARX[] = { 204, 224, 244 };     // the bars' middles (blue 200..208, red 216..232, yellow 240..248)
	const RUNKEY = 0x3200;
	bool raised;
	const CZFLOOR = -512;            // The Crusher's hall floor
	int health0;
	bool ThingNear(class<Actor> cls, Vector2 p, double r = 32)
	{
		let it = ThinkerIterator.Create(cls);
		Actor a;
		while (a = Actor(it.Next())) if ((a.pos.xy - p).Length() < r) return true;
		return false;
	}
	// the way round the Circle's ring from the porch, north about (Circle of Death's own coordinates)
	static const double RING[] = { 1300, 1312, 1056, 1312, 1000, 1700, 800, 1850, 300, 1856, 20, 1700, -100, 1500, -110, 1344 };
	const OPEN_BLUE = 200;           // id's blue door (37): its ceiling over the ring's floor (128) when open
	// the ceiling of the sector just in front of the player (a door he faces)
	double CeilingBeyond(Actor mo)
	{
		Vector2 p = mo.pos.xy + (cos(mo.angle), sin(mo.angle)) * 48;
		Sector s = level.PointInSector(p);
		return s.ceilingplane.ZatPoint(p);
	}
	// running at (x, y) this tic (Drive's walk is a walk; one step in front of a horde is not enough)
	void RunTo(Actor mo, double x, double y)
	{
		walking = false;
		Vector2 d = (x, y) - mo.pos.xy;
		if (d.Length() < 12) { Keys(); return; }
		mo.angle = VectorAngle(d.x, d.y);
		Keys(RUNKEY);
	}
	int AwareOf(out Array<Actor> list) { int n = 0; for (int i = 0; i < list.Size(); i++) if (list[i] && list[i].health > 0 && list[i].target) n++; return n; }

	// the cyberdemon in K, YELLOW hung in C's frame 102; four hell knights in C's hall in front of it. The cyberdemon's
	// first rocket is set off by the test (it fires at a knight seen through the door, every 20 tics until one is hit):
	// Ajar's door rule leads a monster that sees the player through a door to the door, muted, and does not let it shoot
	// through (AjarSense: the eight doors lab, MODE=6, set the first shot off the same way). Then `n` tics of their own.
	Actor lure26;
	// what AjarSense has of a monster (the cyberdemon's round: why a knight stands)
	string SenseOf(Actor a)
	{
		if (!a) return "";
		let s = AjarSense(a.FindInventory("AjarSense"));
		if (!s) return " no sense";
		return String.Format(" speed %.0f held %d muted %d via %d straight %d out %d prey %s lure (%.0f,%.0f) state %s tics %d react %d",
			a.speed, s.held, s.muted, s.via ? s.via.Index() : -1, s.viaStraight, s.outOf ? s.outOf.Index() : -1,
			s.prey ? "" .. s.prey.GetClassName() : "none", s.lure ? s.lure.pos.x : 0, s.lure ? s.lure.pos.y : 0,
			a.InStateSequence(a.CurState, a.SeeState) ? "see" : a.InStateSequence(a.CurState, a.SpawnState) ? "spawn" : "other", a.tics, a.reactiontime);
	}
	void CyberRound(Actor mo, string kind, int n)
	{
		if (At())
		{
			for (int k = 0; k < knights.Size(); k++) Remove(knights[k]);
			knights.Clear();
			// (a block of four 64 apart, in the door's line: a knight's box is 48 wide, and two that start in each other never move)
			for (int k = 0; k < 4; k++) knights.Push(Put("HellKnight", Off(FC1, 180 + 64 * (k / 2), -32 + 64 * (k % 2)), InAngle(FC1), false));
			if (!cyber || cyber.health <= 0) { cyber = Put("Cyberdemon", (1344, 2016), 0, false); }
			cyber.A_SetHealth(4000);
			cyber.SetOrigin((1344, 2016, FloorAt((1344, 2016))), false);
			cyber.angle = 0;
			cyber.target = null;
			cyber.SetState(cyber.SpawnState);
			firstHit = 0; kHitCyber = 0; cHitKnights = 0; kInK = 0;
			if (!lure26) lure26 = Actor.Spawn("AjarLure", cyber.pos);
			Vector2 img = AjarSight.ImageThrough(L(FYELLOW), L(FC1), knights[0].pos.xy);
			lure26.SetOrigin((img.x, img.y, cyber.pos.z), false);
			Info(String.Format("%s cyberdemon at %s; knights at %s ...; knight 0 seen through YELLOW at (%.0f,%.0f); leading to monsters %d", kind, Where(cyber), Where(knights[0]), img.x, img.y, AjarSense.LeadsToMonsters()));
		}
		if (Seg(300))
		{
			bool hit = false;
			for (int k = 0; k < knights.Size(); k++) if (DamageTo(knights[k], "", cyber) > 0) hit = true;
			if (!firstHit && hit) { firstHit = tic; Info(String.Format("%s a knight hit by the cyberdemon after %d tics", kind, tt)); }
			if (!firstHit && tt % 20 == 0 && cyber) { cyber.target = lure26; cyber.SetState(cyber.MissileState); }
			if (firstHit && cyber.target == lure26) { cyber.target = null; cyber.SetState(cyber.SeeState); }
		}
		if (Seg(n))
		{
			if (tt == 0) { hurt.Clear(); hurtBy.Clear(); hurtAmount.Clear(); hurtTic.Clear(); hurtType.Clear(); }
			int inK = 0;
			for (int k = 0; k < knights.Size(); k++) if (knights[k] && knights[k].health > 0 && PieceOf(knights[k]) == 1) inK++;
			kInK = max(kInK, inK);
			if (tt % 175 == 174 || tt == n - 1)
			{
				kHitCyber = 0; cHitKnights = 0;
				for (int k = 0; k < knights.Size(); k++) { kHitCyber += DamageTo(cyber, "", knights[k]); cHitKnights += DamageTo(knights[k], "", cyber); }
				string tg = "";
				for (int k = 0; k < knights.Size(); k++) tg = tg .. String.Format(" [%s health %d target %s%s]", Where(knights[k]), knights[k] ? knights[k].health : 0, knights[k] && knights[k].target ? "" .. knights[k].target.GetClassName() : "none", SenseOf(knights[k]));
				Info(String.Format("%s %d tics after: knights on the cyberdemon %d, it on them %d; knights in K now %d; cyberdemon %s health %d target %s; knights:%s", kind, tt + 1, kHitCyber, cHitKnights, inK,
					Where(cyber), cyber ? cyber.health : 0, cyber && cyber.target ? "" .. cyber.target.GetClassName() : "none", tg));
			}
		}
	}

	// === MODE=2: every gate, both ways, with each door ==========================================================
	// Each of the five doors hung in each gate by script; a key gate (W, NW, SE: the leash) is opened by USE (its key)
	// before it is walked through, and the way back is taken before it shuts (it has shut again by the next door's turn). Then each gate unhung, onto what is behind
	// it (id's places behind NE, NW and SE; Ajar's alcoves behind N, SW, W; E's room; J1 behind S).
	static const string dnames[] = { "red", "blue", "green", "yellow", "violet" };
	bool KeyGate(int id) { return id == W || id == NW || id == SE; }
	void EveryGate(Actor mo)
	{
		if (At()) { mo.GiveInventory("RedCard", 1); mo.GiveInventory("YellowCard", 1); mo.GiveInventory("BlueCard", 1); }
		for (int ci = 0; ci < 5; ci++)
		{
			AjarDoor d = ci == 0 ? red : ci == 1 ? blue : ci == 2 ? green : ci == 3 ? yellow : violet;
			int far = 201 + ci;
			int piece = ci == 0 ? 2 : ci == 1 ? 0 : ci == 2 ? 3 : ci == 3 ? 1 : 3;
			for (int k = 0; k < 8; k++)
			{
				int id = N + k;
				if (At()) HangIn(d, id, mo);
				if (At() && KeyGate(id)) { PoseAt(mo, id, 48); PressUse(mo); }
				if (Seg(25)) {}
				if (At()) Into(mo, id);
				if (Seg(30) && tt == 29) { Keys(); Check(dnames[ci] .. names[k] .. "Through", CameOut(mo, far, piece) && (far != FBLUE || mo.pos.x < NX), OutAt(mo, far)); }
				// back: from 60 in front of the far side; BLUE's (since 2026-12-05 behind the pane, which nobody passes): turned
				// round where he stands in its recess
				if (At()) { if (far == FBLUE) { Pose(mo, mo.pos.x, mo.pos.y, InAngle(far) + 180); Keys(WALKKEY); } else Into(mo, far, 60); }
				if (Seg(40) && tt == 39) { Keys(); Check(dnames[ci] .. names[k] .. "Back", CameOut(mo, id, 1), OutAt(mo, id)); }
			}
			if (At()) TakeDown(d);
		}
		// a hung gate from behind: a plain Doom door, held open while the door hangs (puzzle26.py); S's behind is J1
		if (At()) { HangIn(red, S, mo); Pose(mo, 2016, 2230, 90); WalkTo(2016, 2480); }
		if (Seg(90) && tt == 89) Check("sFromBehindIntoTheHub", PieceOf(mo) == 1 && mo.pos.y > 2400 && h.carried == null, Where(mo));
		if (At()) { TakeDown(red); HangIn(red, E, mo); Pose(mo, 2300, 2592, 180); WalkTo(2100, 2592); }
		if (Seg(90) && tt == 89) Check("eFromBehindIntoTheHub", PieceOf(mo) == 1 && mo.pos.x < 2160 && h.carried == null, Where(mo));
		if (At()) TakeDown(red);
		// each gate unhung: opened (its key), walked through onto what is behind it
		for (int k = 0; k < 8; k++)
		{
			int id = N + k;
			if (At()) { PoseAt(mo, id, 48); PressUse(mo); }
			if (Seg(40)) {}
			if (At()) Into(mo, id, 72);
			if (Seg(40) && tt == 39)
			{
				Keys();
				Check(names[k] .. "UnhungOntoWhatIsBehind", Past(id, mo.pos.xy) > 24 && GateOpen(id) > 56 && L(id).getPortalDestination() == null, String.Format("%.0f past the face; %s; %.0f open", Past(id, mo.pos.xy), Where(mo), GateOpen(id)));
			}
		}
	}

	// === MODE=3: the big ones through a gate and an arena frame ==================================================
	Actor big;
	int bigFrom;
	void Push(Actor mo, string kind, class<Actor> cls, int from, int to, int piece)
	{
		if (At())
		{
			Remove(big);
			big = Put(cls, Off(from, 120), InAngle(from) + 180);
			big.bNoTarget = true;
			Info(String.Format("%s: %s, radius %.0f, height %.0f; fits MAP26's doors (AjarSense.Fits: 64, 112) %d; at %s", kind, big.GetClassName(), big.radius, big.height,
				AjarSense.Wide() && big.radius <= 64 && big.height <= 112, Where(big)));
		}
		if (Seg(60))
		{
			if (big && PieceOf(big) != piece) big.TryMove(big.pos.xy - Inward(from) * 4, 0);
			if (tt == 59) Check(kind .. "PushedThrough", big && PieceOf(big) == piece && Near(big, to, 300), Where(big));
		}
		if (Seg(60))
		{
			if (big && Past(to, big.pos.xy) < 200 && PieceOf(big) == piece) big.TryMove(big.pos.xy - Inward(to) * 4, 0);
			if (tt == 59) Check(kind .. "PushedBack", big && PieceOf(big) == AjarClassic.PieceAt(Off(from, 32)) && Near(big, from, 300), Where(big));
		}
	}
	void Led(Actor mo, string kind, class<Actor> cls, int from, int to, int piece)
	{
		// it sees the player through the door (he stands 200 in front of the far side) and is led through
		if (At())
		{
			Remove(big);
			big = Put(cls, Off(from, 260), InAngle(from) + 180, false);
			mo.player.cheats &= ~CF_NOTARGET;
			Vector2 p = Off(to, 220);
			Pose(mo, p.x, p.y, InAngle(to) + 180);
			big.target = mo;
			big.SetState(big.SeeState);
			bigFrom = tic;
		}
		if (Seg(420))
		{
			if (big && PieceOf(big) == piece && Near(big, to, 260) && !bigFrom) {}
			if (big && PieceOf(big) == piece && bigFrom > 0) { Info(String.Format("%s: through after %d tics: %s", kind, tic - bigFrom, Where(big))); bigFrom = 0; }
			if (tt == 419) { Check(kind .. "LedThrough", big && PieceOf(big) == piece, Where(big)); mo.player.cheats |= CF_NOTARGET; Remove(big); }
		}
	}
	void BigOnes(Actor mo)
	{
		if (At()) HangIn(red, E, mo);
		Push(mo, "mancubusE", "Fatso", E, FRED, 2);
		Push(mo, "arachnotronE", "Arachnotron", E, FRED, 2);
		Push(mo, "cyberdemonE", "Cyberdemon", E, FRED, 2);
		if (At()) { TakeDown(red); HangIn(red, FDN, mo); }
		Push(mo, "mancubusArena", "Fatso", FDN, FRED, 2);
		Push(mo, "arachnotronArena", "Arachnotron", FDN, FRED, 2);
		Push(mo, "cyberdemonArena", "Cyberdemon", FDN, FRED, 2);
		if (At()) { TakeDown(red); HangIn(red, E, mo); }
		Led(mo, "mancubusE", "Fatso", E, FRED, 2);
		Led(mo, "arachnotronE", "Arachnotron", E, FRED, 2);
		if (At()) { TakeDown(red); HangIn(red, FDN, mo); }
		Led(mo, "mancubusArena", "Fatso", FDN, FRED, 2);
	}

	// === MODE=4: the cyberdemon and a group through YELLOW, without and with LeadsToMonsters ==================
	void CyberFight(Actor mo)
	{
		if (At())
		{
			KillAll("Actor", 2); for (int k = 0; k < closet.Size(); k++) Remove(closet[k]);
			HangIn(yellow, FC1, mo);
			Pose(mo, 2016, 2592, 0);
			lv.leadOff = true;
		}
		CyberRound(mo, "Doom's rules alone:", 700);
		if (At())
		{
			Info(String.Format("Doom's rules alone, %d tics after the first hit: knights on the cyberdemon %d, it on them %d; knights in K at most %d", 700, kHitCyber, cHitKnights, kInK));
			lv.leadOff = false;
		}
		CyberRound(mo, "MAP26's rule:", 700);
		if (At()) Check("withTheRuleTheFightGoesOn", firstHit > 0 && kHitCyber > 0 && cHitKnights > 0 && kInK > 0, String.Format("knights on the cyberdemon %d, it on them %d; knights in K at most %d", kHitCyber, cHitKnights, kInK));
	}

	// === MODE=5: the never-woken rule (AjarSense.DoomEyes) ======================================================
	// GREEN hung in E; the player in the hub 160 in front of E, so that through the door he stands 160 in front of
	// GREEN's far side (in A's bay). Imps put in the bay, never woken (ambush, as the closet's): one with its back to the
	// far side, one facing it. The first must stay unaware (he is behind it), the second wakes (in front of it); then a
	// noise in the bay (Doom's P_NoiseAlert, its sound target): the first sees him through the door all round.
	Actor facer, backer;
	void NeverWoken(Actor mo)
	{
		if (At())
		{
			KillAll("Actor", 2);
			HangIn(green, E, mo);
			backer = Put("DoomImp", Off(FGREEN, 100, -30), InAngle(FGREEN), false);
			backer.bAmbush = true;
			PoseAt(mo, E, 160, true, 30);
			Info(String.Format("the imp with its back to GREEN's far side: %s; the player %s", Where(backer), Where(mo)));
		}
		if (Seg(140))
		{
			bool seen;
			Vector2 img;
			Line src;
			if (tt == 70) { [seen, img, src] = AjarSight.DoorImage(backer, mo); Info(String.Format("the player seen by it through the door: %d, at (%.0f,%.0f), %.0f off its facing", seen, img.x, img.y, abs(Actor.DeltaAngle(backer.angle, VectorAngle(img.x - backer.pos.x, img.y - backer.pos.y))))); }
			if (tt == 139) Check("doorSightBehindDoesNotWake", backer && !backer.target, String.Format("target %s", backer && backer.target ? "" .. backer.target.GetClassName() : "none"));
		}
		if (At())
		{
			facer = Put("DoomImp", Off(FGREEN, 100, 40), InAngle(FGREEN) + 180, false);
			facer.bAmbush = true;
		}
		if (Seg(70) && tt == 69)
		{
			Check("doorSightInFrontWakes", facer && facer.target != null, String.Format("%s target %s", Where(facer), facer && facer.target ? "" .. facer.target.GetClassName() : "none"));
			Check("theOtherStillUnaware", backer && !backer.target, String.Format("target %s", backer && backer.target ? "" .. backer.target.GetClassName() : "none"));
			Remove(facer);
		}
		if (At()) { backer.SoundAlert(mo); Info("a noise in the bay (its sound target the player)"); }
		if (Seg(70) && tt == 69)
		{
			let se = AjarSense(backer.FindInventory("AjarSense"));
			Check("heardThenDoorSightAllRound", backer && backer.target != null, String.Format("target %s; it has woken %d", backer && backer.target ? "" .. backer.target.GetClassName() : "none", se && se.everWoken));
		}
		// once woken it is Ajar's monster: led through the door, all round
		if (Seg(210) && tt == 209) Check("wokenItComesThrough", backer && PieceOf(backer) == 1, Where(backer));
	}

	// === MODE=6: the music ======================================================================================
	void Musics26(Actor mo)
	{
		// Entryway's from the load (MAPINFO's music), the level's own named by map26.zs: no change at the start
		if (At()) Check("entrywaysFromTheLoad", level.Music ~== "D_RUNNIN" && c.playing == "D_RUNNIN" && c.ownMusic == "AJM_ENGN" && c.musicChanges == 0
			&& PieceOf(mo) == 7 && (musplaying.name == "" || musplaying.name ~== "D_RUNNIN"), String.Format("mapinfo %s, own %s, playing %s; %s", level.Music, c.ownMusic, musplaying.name, Music()));
		if (Seg(72) && tt == 71) Check("noChangeAtTheStart", c.playing == "D_RUNNIN" && c.musicChanges == 0, Music());
		// in the turned hall, the green corridor and the passage it is Entryway's still; Underhalls' comes in room 7
		if (At()) Pose(mo, EX + 160 - 2048, 1024 + 130, 90);
		if (Seg(80) && tt == 79) Check("theTurnedHallIsEntryways", c.playing == "D_RUNNIN" && c.doomWant == "" && c.musicChanges == 0, Where(mo) .. "; " .. Music());
		if (At()) Pose(mo, 1200, 1664, 0);
		if (Seg(80) && tt == 79) Check("thePassageIsEntryways", c.playing == "D_RUNNIN" && c.doomWant == "" && c.musicChanges == 0, Where(mo) .. "; " .. Music());
		if (At()) Pose(mo, 1504, 1600, 0);
		WaitMusic("underhalls", "D_RUNNIN", "D_STALKS", mo);
		if (At()) Pose(mo, 2016, 1900, 90);
		WaitMusic("j1", "D_STALKS", "AJM_ENGN", mo);
		if (At()) Pose(mo, 2016, 2592, 0);
		WaitMusic("hub", "AJM_ENGN", "D_DDTBLU", mo);
		if (At()) Pose(mo, 1600, 2016, 0);
		if (Seg(80) && tt == 79) Check("kIsTheHubsMap", c.playing == "D_DDTBLU" && PieceOf(mo) == 1, Music());
		if (At()) Pose(mo, CX2 + 300, CY2 + 700, 0);
		WaitMusic("crusher", "D_DDTBLU", "D_THE_DA", mo);
		if (At()) Pose(mo, NX + 240, NY + 128, 0);          // (the night room's east half, in The Citadel's exit building: Ajar's)
		WaitMusic("nightRoom", "D_THE_DA", "AJM_ENGN", mo);
		if (At()) Pose(mo, 2016, 2592, 0);
		WaitMusic("hubAgain", "AJM_ENGN", "D_DDTBLU", mo);
		// the third version: the Circle has its own (Circle of Death's), and is not the last fight
		if (At()) Pose(mo, OX + 480, OY + 1856, 270);
		WaitMusic("circle", "D_DDTBLU", "D_STLKS2", mo);
		if (At()) Check("theCirclesOwnMusicIsCircleOfDeaths", c.playing == "D_STLKS2" && PieceOf(mo) == 5, Music());
		// the fourth version: The Citadel has its own (The Citadel's), its forecourt (Ajar's, in id's walls) too
		if (At()) Pose(mo, TX + 464, TY - 2180, 90);
		WaitMusic("citadel", "D_STLKS2", "D_SHAWN2", mo);
		if (At()) Check("theCitadelsOwnMusicIsTheCitadels", c.playing == "D_SHAWN2" && PieceOf(mo) == 6, Music());
		if (At()) Pose(mo, TX + 224, TY + 2280, 90);
		if (Seg(80) && tt == 79) Check("theForecourtIsTheCitadels", c.playing == "D_SHAWN2" && PieceOf(mo) == 6, Where(mo) .. "; " .. Music());
		if (At()) Check("noLastFightYet", !c.lastFight, Music());
		if (At()) Pose(mo, DX - 300, DY - 200, 0);
		if (Seg(2) && tt == 1) Check("lastFightOnTheFirstStepIntoTheArena", c.lastFight && c.playing == "AJM_ENGN", Music());
		if (At()) Pose(mo, CX2 + 300, CY2 + 700, 0);
		if (Seg(100) && tt == 99) Check("lastFightOwnMusicInDoomsRooms", c.playing == "AJM_ENGN" && PieceOf(mo) == 2, Music());
		if (At()) Pose(mo, AX + 1100, AY + 1800, 0);
		if (Seg(100) && tt == 99) Check("lastFightOwnMusicInUnderhalls", c.playing == "AJM_ENGN" && PieceOf(mo) == 3, Music());
		if (At()) Pose(mo, OX + 480, OY + 1856, 270);
		if (Seg(100) && tt == 99) Check("lastFightOwnMusicInTheCircle", c.playing == "AJM_ENGN" && PieceOf(mo) == 5, Music());
		if (At()) Pose(mo, TX + 464, TY - 2180, 90);
		if (Seg(100) && tt == 99) Check("lastFightOwnMusicInTheCitadel", c.playing == "AJM_ENGN" && PieceOf(mo) == 6, Music());
	}

	// === MODE=7: the leash ======================================================================================
	// YELLOW hung in W (the red key gate, a Doom key door that shuts again: doomlab.zs, Leash), the cyberdemon in K
	// awake, its target the player, who stands in the hub 160 in front of W. Every tic: the gate's door, its portal,
	// whether the cyberdemon sees him through a door (AjarSight.DoorImage, as AjarSense looks), its rockets in the hub,
	// where it is. Rounds: the rule as built (Leashed), the rule off (leashLead: led as through any door, while the
	// player holds it open), YELLOW in E (a plain gate).
	int lOpen, lShut, lSeenOpen, lSeenShut, lRocketsOpen, lRocketsShut, lOutOpen, lOutShut, lOutAt, lShutAt, lOpenedAt, lMaxShutRun, lShutRun;
	Array<Actor> lRockets;
	bool lOn, lDone;
	int lGate;
	void LeashReset(int gate)
	{
		lOpen = lShut = lSeenOpen = lSeenShut = lRocketsOpen = lRocketsShut = lOutOpen = lOutShut = lOutAt = lShutAt = lOpenedAt = lMaxShutRun = lShutRun = 0;
		lRockets.Clear();
		lGate = gate;
		lOn = true;
	}
	bool InHub(Actor a) { return a && a.pos.y > 2300 && a.pos.x > 1700; }
	void LeashWatch(Actor mo)
	{
		if (!lOn) return;
		bool open = GateOpen(lGate) > 0.5;
		bool seen;
		Vector2 img;
		Line src;
		if (cyber && cyber.health > 0) [seen, img, src] = AjarSight.DoorImage(cyber, mo);
		if (open) { lOpen++; if (seen) lSeenOpen++; lShutRun = 0; if (!lOpenedAt) lOpenedAt = tic; }
		else { lShut++; if (seen) lSeenShut++; lShutRun++; lMaxShutRun = max(lMaxShutRun, lShutRun); if (lOpenedAt && !lShutAt) lShutAt = tic; }
		let it = ThinkerIterator.Create("Rocket");
		Actor r;
		while (r = Actor(it.Next()))
			if (r.target == cyber && InHub(r) && lRockets.Find(r) == lRockets.Size()) { lRockets.Push(r); if (open) lRocketsOpen++; else lRocketsShut++; }
		if (InHub(cyber)) { if (!lOutAt) lOutAt = tic; if (open) lOutOpen++; else lOutShut++; }
	}
	string LeashSays()
	{
		return String.Format("door open %d tics (from tic %d), shut %d (from tic %d; longest shut run %d); seen through a door open %d, shut %d; rockets in the hub open %d, shut %d; the cyberdemon in the hub open %d, shut %d (first at tic %d); now %s, opening %.0f, portal %d",
			lOpen, lOpenedAt, lShut, lShutAt, lMaxShutRun, lSeenOpen, lSeenShut, lRocketsOpen, lRocketsShut, lOutOpen, lOutShut, lOutAt, Where(cyber), GateOpen(lGate), L(lGate).getPortalDestination() != null);
	}
	void CyberAwake(Actor mo)
	{
		if (!cyber || cyber.health <= 0) cyber = Put("Cyberdemon", (1344, 2016), 0, false);
		cyber.A_SetHealth(4000);
		cyber.SetOrigin((1344, 2016, FloorAt((1344, 2016))), false);
		cyber.ClearInterpolation();
		cyber.angle = 0;
		cyber.target = mo;
		cyber.SetState(cyber.SeeState);
	}
	void Leash26(Actor mo)
	{
		LeashWatch(mo);
		if (At())
		{
			mo.GiveInventory("RedCard", 1);
			mo.player.cheats &= ~CF_NOTARGET;
			Census(false);
			// YELLOW in hand (taken by script), at W shut: the first USE is Doom's key door, the second hangs YELLOW
			h.carried = yellow; yellow.carried = true; yellow.Hide();
			PoseAt(mo, W, 48);
			PressUse(mo);
		}
		if (Seg(30) && tt == 29) Check("doorInHandTheKeyOpensFirst", GateOpen(W) > 56 && h.carried == yellow && !yellow.frame, String.Format("%.0f open; %s", GateOpen(W), h.said));
		if (At()) PressUse(mo);
		if (At())
		{
			Check("yellowHungInWByUse", yellow.frame && yellow.frame.args[0] == W && !h.carried && L(W).getPortalDestination() != null, String.Format("%s; portal %d", h.said, L(W).getPortalDestination() != null));
			PoseAt(mo, W, 160);
			CyberAwake(mo);
			LeashReset(W);
			lOpenedAt = tic;
			Info("round 1, the rule as built (Leashed): " .. Where(cyber));
		}
		// the door's own wait (150) and its closing; then 420 tics shut, the cyberdemon awake behind it
		if (Seg(700))
		{
			if (tt == 300)
			{
				// a monster at the line: Doom's lock refuses it (a key door is the player's alone)
				bool used = L(W).Activate(cyber, 0, SPAC_Use);
				Info(String.Format("the cyberdemon given W's USE (Line.Activate): %d; W %.0f open", used, GateOpen(W)));
			}
			if (tt % 70 == 0) Info(String.Format("round 1, %d tics: %s", tt, LeashSays()));
			if (tt == 699)
			{
				Info("round 1: " .. LeashSays());
				Check("keyGateShutsByItselfWithADoorHung", lShutAt > 0 && lShutAt - lOpenedAt < 260 && yellow.frame && yellow.frame.args[0] == W, String.Format("shut %d tics after it was opened", lShutAt - lOpenedAt));
				Check("portalOffWhileShut", L(W).getPortalDestination() == null && L(FYELLOW).getPortalDestination() == null, "");
				Check("notSeenThroughItShut", lSeenShut == 0 && lShut > 400, String.Format("seen on %d of %d shut tics", lSeenShut, lShut));
				Check("notFiredThroughItShut", lRocketsShut == 0, String.Format("%d rockets in the hub", lRocketsShut));
				Check("theMonsterDoesNotOpenIt", lMaxShutRun >= 400 && GateOpen(W) < 0.5, String.Format("longest shut run %d tics", lMaxShutRun));
				Check("theCyberdemonStaysInK", lOutAt == 0 && !InHub(cyber), Where(cyber));
			}
		}
		// from K: the player at YELLOW's far side, USE: the key opens W; through YELLOW into the hub; W shuts behind him
		// (a USE as the engine makes it: CheckUse sets usedown; the lab's watcher, which runs at the start of each tic before
		// the player's think, is called once at once, since the test's own USE comes after it and the next think clears it)
		if (At()) { lOn = false; PoseAt(mo, FYELLOW, 48); }
		if (At()) { PressUse(mo); AjarDoomLab(EventHandler.Find("AjarDoomLab")).LeashUse(); }
		if (Seg(40)) { Keys(); if (tt == 39) Check("fromKTheKeyOpensIt", GateOpen(W) > 56 && L(FYELLOW).getPortalDestination() != null, String.Format("W %.0f open; uses at the far side %d", GateOpen(W), AjarDoomLab(EventHandler.Find("AjarDoomLab")).leashUses)); }
		if (At()) Into(mo, FYELLOW, 48);
		if (Seg(40) && tt == 39) { Keys(); Check("backThroughYellowIntoTheHub", CameOut(mo, W, 1), OutAt(mo, W)); PoseAt(mo, W, 160); CyberAwake(mo); LeashReset(W); lOpenedAt = tic; }
		if (Seg(500))
		{
			if (tt == 499)
			{
				Info("round 2 (stepped back through YELLOW): " .. LeashSays());
				Check("itShutsBehindHimAndTheCyberdemonStaysIn", lShutAt > 0 && lOutAt == 0 && !InHub(cyber) && lRocketsShut == 0, LeashSays());
			}
		}
		// with empty hands at W shut: USE opens it (Doom's); USE at YELLOW's leaf takes it down (Ajar's, as at any gate)
		if (At()) { lOn = false; PoseAt(mo, W, 48); PressUse(mo); }
		if (Seg(30) && tt == 29) Check("emptyHandsTheKeyOpensIt", GateOpen(W) > 56 && yellow.frame && !h.carried, String.Format("%.0f open", GateOpen(W)));
		if (At()) UseLeaf(mo, yellow, W);
		if (At()) Check("thenUseAtTheLeafTakesTheDoorDown", h.carried == yellow && !yellow.frame, h.said);
		// the rule off (leashLead): measured, not checked (YELLOW hung again by USE, W open)
		if (At()) { lv.leashLead = true; PoseAt(mo, W, 48); PressUse(mo); }
		if (At()) Info(String.Format("YELLOW hung in W again: %d; W %.0f open", yellow.frame && yellow.frame.args[0] == W, GateOpen(W)));
		if (At()) { PoseAt(mo, W, 160); CyberAwake(mo); LeashReset(W); lOpenedAt = tic; }
		if (Seg(500))
		{
			if (tt % 70 == 0) Info(String.Format("round 3, the rule off, %d tics: %s", tt, LeashSays()));
			if (tt == 499) Info("round 3, the rule off (AjarSense leads through a key gate while it is open): " .. LeashSays());
		}
		// YELLOW in E, a plain gate: the cyberdemon comes out
		if (At()) { lOn = false; lv.leashLead = false; TakeDown(yellow); HangIn(yellow, E, mo); PoseAt(mo, E, 200); CyberAwake(mo); LeashReset(E); lOpenedAt = tic; }
		if (Seg(700))
		{
			if (tt % 70 == 0) Info(String.Format("plain gate E, %d tics: %s", tt, LeashSays()));
			if (!lDone && (InHub(cyber) || tt == 699))
			{
				lDone = true;
				Info("plain gate E: " .. LeashSays());
				Check("behindAPlainGateItComesOut", InHub(cyber), String.Format("out after %d tics; %s", lOutAt ? lOutAt - lOpenedAt : -1, Where(cyber)));
				lOn = false;
			}
		}
	}

	// === MODE=8: id's traps behind the hub's doors, the slit, the waves ================================================
	// (by skill: EXTRA="+skill n"; the counts the build prints for MAP26's places)
	static const int WAVE1BY[] = { 10, 10, 16, 21, 21 };
	static const int WAVE2BY[] = { 4, 4, 6, 8, 8 };
	int CountIn(class<Actor> cls, double x1, double y1, double x2, double y2)
	{
		int n = 0;
		let it = ThinkerIterator.Create(cls);
		Actor a;
		while (a = Actor(it.Next()))
			if (a.bIsMonster && a.health > 0 && PieceOf(a) == 1 && a.pos.x >= x1 && a.pos.x <= x2 && a.pos.y >= y1 && a.pos.y <= y2) n++;
		return n;
	}
	double stairs0, platform0, ledgesAt0, liftZ0;
	int cells0;
	static const int ISLANDBY[] = { 1, 1, 2, 6, 6 };     // on the island by skill: revenants 1 / 2 / 2, on 4-5 an arch-vile and id's three
	int demonsIn21;
	Actor peeker;
	void Traps26(Actor mo)
	{
		int sk = G_SkillPropertyInt(SKILLP_ACSReturn);
		if (At())
		{
			Census(false);
			Info(String.Format("skill %d: the first wave %d, the second %d; NE's demons (the closet 21) %d; NW's imps %d, barons %d; the pit's imps %d (the corridor's %d); the cyberdemon %d",
				sk, wave.Size(), wave2.Size(), CountIn("Demon", 2688, 2432, 3328, 2688), CountIn("DoomImp", 800, 3200, 1650, 3950), CountIn("BaronOfHell", 800, 3200, 1650, 3950),
				CountIn("DoomImp", 2784, 1664, 3296, 2176), CountIn("DoomImp", 2176, 1728, 2783, 2400), cyber != null));
			Check("wavesBySkill", wave.Size() == WAVE1BY[sk] && wave2.Size() == WAVE2BY[sk], String.Format("%d and %d (skill %d: %d and %d)", wave.Size(), wave2.Size(), sk, WAVE1BY[sk], WAVE2BY[sk]));
			Check("wavesWaitOutOfTheHub", CountIn("Actor", 1760, 2336, 2272, 2848) == 0, String.Format("%d in the hub", CountIn("Actor", 1760, 2336, 2272, 2848)));
		}
		// NE: the launcher's hall. id's line 648 shuts NE behind the player; id's 211 builds the stair; the demons of the
		// closet (21) come down it; id's switch in the closet (218) opens NE again
		if (At()) { PoseAt(mo, NE, 48); PressUse(mo); }
		// (id's NE door opens for good, S1; while it is still opening Doom's Door_Close does nothing to it: the walk starts
		// once it is up, as a player's would, 500 into the hall)
		if (Seg(80) && tt == 79) Check("neOpens", GateOpen(NE) > 128, String.Format("%.0f open", GateOpen(NE)));
		if (At()) { Pose(mo, 2600, 3290, 90); Keys(WALKKEY); }
		if (Seg(100))
		{
			if (mo.pos.y > 3360) Keys();
			if (tt == 99) Check("neShutsBehindHim", GateOpen(NE) < 1 && mo.pos.y > 3328, String.Format("NE %.0f open; %s", GateOpen(NE), Where(mo)));
		}
		if (At()) { stairs0 = FloorOf(TAG_STAIRS); demonsIn21 = CountIn("Demon", 2688, 2432, 3328, 2688); Pose(mo, 3008, 3470, 90); Keys(WALKKEY); }
		if (Seg(30) && mo.pos.y > 3560) Keys();
		if (At())
		{
			mo.player.cheats &= ~CF_NOTARGET;
			let it = ThinkerIterator.Create("Demon");
			Actor a;
			while (a = Actor(it.Next())) if (a.health > 0 && PieceOf(a) == 1 && a.pos.y < 2700 && a.pos.x > 2680) { a.target = mo; a.SetState(a.SeeState); }
		}
		if (Seg(600))
		{
			if (tt % 150 == 0) Info(String.Format("the stair, %d tics: its first step's floor %.0f (from %.0f); demons in the closet %d (of %d), in the hall and on the stair %d", tt, FloorOf(TAG_STAIRS), stairs0,
				CountIn("Demon", 2688, 2432, 3328, 2688), demonsIn21, CountIn("Demon", 2432, 2700, 3460, 3700)));
			if (tt == 599)
			{
				Check("idsStairRises", FloorOf(TAG_STAIRS) > stairs0 + 7, String.Format("%.0f (from %.0f)", FloorOf(TAG_STAIRS), stairs0));
				Check("theDemonsComeDown", CountIn("Demon", 2432, 2700, 3460, 3700) > 0, String.Format("%d in the hall or on the stair, %d still in the closet", CountIn("Demon", 2432, 2700, 3460, 3700), CountIn("Demon", 2688, 2432, 3328, 2688)));
				mo.player.cheats |= CF_NOTARGET;
				KillAll("Demon", 1, mo);
			}
		}
		if (At()) Pose(mo, 3232, 2470, 270);
		if (At()) PressUse(mo);
		if (Seg(70) && tt == 69) Check("idsSwitchOpensNEAgain", GateOpen(NE) > 56, String.Format("NE %.0f open", GateOpen(NE)));
		// the third version, point 1: id's second switch (208, S1 Door_Open, tag 13) opens the hall's north door (118) onto
		// the reward closet (119, 120): a soulsphere and a cell pack
		if (At()) { Pose(mo, 2784, 2476, 270); PressUse(mo); }
		if (Seg(60) && tt == 59) Check("idsSecondSwitchOpensTheClosetDoor", Opening(Tagged(TAG_CLOSET)) > 56, String.Format("118 %.0f open", Opening(Tagged(TAG_CLOSET))));
		if (At()) { cells0 = mo.CountInv("Cell"); health0 = mo.health; Pose(mo, 3008, 3560, 90); WalkTo(3008, 3750); }
		if (Seg(80) && tt == 79) Check("theClosetsSoulsphereAndCells", !ThingNear("Soulsphere", (3008, 3744)) && !ThingNear("CellPack", (3008, 3680)) && mo.CountInv("Cell") >= cells0 + 100,
			String.Format("%s; health %d (was %d), cells %d (were %d)", Where(mo), mo.health, health0, mo.CountInv("Cell"), cells0));
		// NW: id's line in the room drops the platform into the nukage; id's switch raises it; the niche's line lowers the
		// ledges (BLUE leaning in the niche)
		if (At()) { mo.GiveInventory("YellowCard", 1); platform0 = FloorOf(TAG_PLATFORM); Pose(mo, 1180, 3440, 90); Keys(WALKKEY); }
		if (Seg(100))
		{
			if (mo.pos.y > 3540) Keys();
			if (tt == 99) Check("platformDropsIntoTheNukage", FloorOf(TAG_PLATFORM) < platform0 - 32, String.Format("%.0f (from %.0f)", FloorOf(TAG_PLATFORM), platform0));
		}
		if (At()) Pose(mo, 864, 3808, 180);
		if (At()) PressUse(mo);
		if (Seg(250) && tt == 249) Check("idsSwitchRaisesThePlatform", FloorOf(TAG_PLATFORM) > platform0 - 1, String.Format("%.0f", FloorOf(TAG_PLATFORM)));
		if (At()) { ledgesAt0 = FloorOf(TAG_LEDGES); Pose(mo, 1120, 3300, 270); Keys(WALKKEY); }
		if (Seg(60))
		{
			if (mo.pos.y < 3250) Keys();
			if (tt == 59) Check("theNichesLineLowersTheLedges", FloorOf(TAG_LEDGES) < ledgesAt0 - 32, String.Format("%.0f (from %.0f); %s", FloorOf(TAG_LEDGES), ledgesAt0, Where(mo)));
		}
		// SE: id's switch in the pit's passage wants the blue card now; id's teleporter takes the player from the pit up
		// to the corridor
		if (At()) Pose(mo, 3336, 1984, 0);
		if (At()) PressUse(mo);
		if (Seg(40) && tt == 39) Check("theSwitchWantsTheBlueCard", GateOpen(SE) < 1, String.Format("SE %.0f open", GateOpen(SE)));
		if (At()) { mo.GiveInventory("BlueCard", 1); Pose(mo, 3336, 1984, 0); PressUse(mo); }
		if (Seg(60) && tt == 59) Check("theSwitchOpensSEWithIt", GateOpen(SE) > 56, String.Format("SE %.0f open", GateOpen(SE)));
		if (At()) { Pose(mo, 2900, 1920, 180); Keys(WALKKEY); }
		if (Seg(30) && tt == 29) { Keys(); Check("thePitsTeleporterUpToTheCorridor", PieceOf(mo) == 1 && (mo.pos.xy - (2256, 2256)).Length() < 96 && abs(mo.pos.z - 8) < 1, Where(mo)); }
		// A: the blue armour room's own door, a slit at eye height: seen through, not passed
		if (At())
		{
			peeker = Put("DoomImp", (AX + 1040, AY + 456), 0);
			Pose(mo, AX + 1128, AY + 456, 180);
		}
		if (At()) Check("theSlitSeenThrough", peeker && mo.CheckSight(peeker), String.Format("%s; the imp %s", Where(mo), Where(peeker)));
		if (At()) Keys(WALKKEY);
		if (Seg(60) && tt == 59) { Keys(); Check("theSlitNotPassed", mo.pos.x > AX + 1096, Where(mo)); Remove(peeker); }
		// the third version, point 2: the Circle. Its tenants by skill; out of the nukage as id made it (the lift 50 by id's
		// switches 49 in the inner nukage and 51 in the north one, the stair 59 to 66 from the south one); the island: not
		// reached from the nukage, its tenants stay on it awake, the bridge (the strip, tag 50004) rises when they are dead,
		// and the prize is fetched across it
		if (At())
		{
			int isl = lv.islanders.Size();
			Check("theIslandersBySkill", isl == ISLANDBY[sk] && lv.IslandersAlive() == isl, String.Format("%d on the island, %d alive (skill %d: %d)", isl, lv.IslandersAlive(), sk + 1, ISLANDBY[sk]));
			Info(String.Format("the Circle on skill %d: %d monsters (cacodemons %d, hell knights %d, revenants %d, arch-viles %d)", sk + 1, Alive("Actor", 5), Alive("Cacodemon", 5), Alive("HellKnight", 5), Alive("Revenant", 5), Alive("Archvile", 5)));
			Pose(mo, OX + 48, OY + 1510, 270);
		}
		if (At()) { PressUse(mo); liftZ0 = FloorAt((OX - 20, OY + 1620)); }
		if (Seg(50) && tt == 49) { Info(String.Format("the lift from %.0f to %.0f", liftZ0, FloorAt((OX - 20, OY + 1620)))); WalkTo(OX - 20, OY + 1620); }
		if (Seg(220) && tt == 219) Check("theLiftOutOfTheInnerNukage", PieceOf(mo) == 5 && abs(mo.pos.z - 128) < 0.5, Where(mo));
		if (At()) Pose(mo, OX - 240, OY + 1640, 270);
		if (At()) PressUse(mo);
		if (Seg(50) && tt == 49) WalkTo(OX - 120, OY + 1680);
		if (Seg(220) && tt == 219) Check("theLiftOutOfTheNorthNukage", PieceOf(mo) == 5 && abs(mo.pos.z - 128) < 0.5, Where(mo));
		if (At()) { Pose(mo, OX + 330, OY + 600, 90); WalkTo(OX + 330, OY + 672); }
		if (Seg(30) && tt == 29) WalkTo(OX + 700, OY + 672);
		if (Seg(80) && tt == 79) Check("theStairOutOfTheSouthNukage", PieceOf(mo) == 5 && abs(mo.pos.z - 128) < 0.5 && mo.pos.x > OX + 640, Where(mo));
		if (At()) { Pose(mo, OX + 480, OY + 1150, 90); Keys(WALKKEY); }
		if (Seg(60) && tt == 59) { Keys(); Check("theIslandNotReachedFromTheNukage", mo.pos.z < 8 && !Map26.OnIsland(mo), Where(mo)); }
		if (At())
		{
			Pose(mo, OX + 480, OY + 1856, 270);
			mo.player.cheats &= ~CF_NOTARGET;
			for (int k = 0; k < lv.islanders.Size(); k++) { Actor a = lv.islanders[k]; if (a && a.health > 0) { a.target = mo; a.SetState(a.SeeState); } }
		}
		if (Seg(350) && tt == 349)
		{
			int on = 0, alive = 0;
			for (int k = 0; k < lv.islanders.Size(); k++) { Actor a = lv.islanders[k]; if (a && a.health > 0) { alive++; if (Map26.OnIsland(a)) on++; } }
			Check("theIslandersStayOnTheIsland", alive > 0 && on == alive, String.Format("%d of %d alive on the island after 350 tics awake; damage to the player %d", on, alive, DamageTo(mo)));
			Check("noBridgeWhileTheyLive", !lv.bridgeUp && FloorOf(TAG_BRIDGE) < 1, String.Format("the strip at %.0f", FloorOf(TAG_BRIDGE)));
			mo.player.cheats |= CF_NOTARGET;
			for (int k = 0; k < lv.islanders.Size(); k++) Kill(lv.islanders[k], mo);
		}
		if (Seg(100) && tt == 99) Check("theBridgeRisesWhenTheyAreDead", lv.bridgeUp && FloorOf(TAG_BRIDGE) > 127.9, String.Format("the strip at %.0f, raised at %d", FloorOf(TAG_BRIDGE), lv.bridgeAt));
		if (At())
		{
			// id's cacodemon over the strip (480, 1472; skills 3 to 5) and the rest of the Circle: shot in play, killed here
			int n = 0;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && PieceOf(a) == 5) { Kill(a, mo); n++; }
			Info(String.Format("the Circle's other tenants killed before the crossing: %d", n));
			cells0 = mo.CountInv("Cell");
			WalkTo(OX + 480, OY + 1250);
		}
		if (Seg(120))
		{
			if (walking && mo.pos.y < OY + 1262) { walking = false; Keys(); mo.vel.xy = (0, 0); }     // (stopped on the island's cells)
			if (tt == 119)
			{
				int arm = mo.CountInv("BasicArmor") ? BasicArmor(mo.FindInventory("BasicArmor")).Amount : 0;
				Check("acrossTheBridgeToThePrize", Map26.OnIsland(mo) && arm >= 200 && !ThingNear("BlueArmor", (OX + 480, OY + 1376)),   // (id's cells are on the high ledge again: below)
					String.Format("%s; armour %d, cells %d (were %d)", Where(mo), arm, mo.CountInv("Cell"), cells0));
			}
		}
		// the fourth version: the whole Circle, id's lines as id's. Crossing onto the island (id's line 127, W1) opened the
		// booth (40, tag 15) in the south nukage; its teleporter takes him to the high ledge (47), where id's two cell packs
		// are again
		if (At())
		{
			Check("theIslandsLineOpensTheBooth", Opening(Tagged(TAG_BOOTH)) > 56, String.Format("the booth %.0f open", Opening(Tagged(TAG_BOOTH))));
			cells0 = ThingsIn("CellPack", OX + 640, OY + 1472, OX + 896, OY + 1728);
			Pose(mo, OX - 288, OY + 1100, 90);
			Keys(WALKKEY);
		}
		if (Seg(60))
		{
			if (mo.pos.z > 270) Keys();
			if (tt == 59) { Keys(); Check("theBoothToTheHighLedgeAndItsCells", PieceOf(mo) == 5 && abs(mo.pos.z - 280) < 1 && mo.pos.x > OX + 640 && mo.pos.x < OX + 896 && mo.pos.y > OY + 1472 && mo.pos.y < OY + 1728 && cells0 == 2,
				String.Format("%s; cell packs on the ledge %d", Where(mo), cells0)); }
		}
		// id's switch in 58 (line 462): refused now that the bridge has risen (once); then (the strip let down by script and
		// the flag cleared, as before anything) it raises the strip itself, as id's did, and nothing raises it again
		if (At()) { bridgeZ = FloorOf(TAG_BRIDGE); Pose(mo, OX + 780, OY + 304, 0); PressUse(mo); }
		if (Seg(100) && tt == 99) Check("idsBridgeSwitchRefusedOnceTheBridgeIsUp", lv.bridgeRefused == 1 && abs(FloorOf(TAG_BRIDGE) - bridgeZ) < 0.1,
			String.Format("refused %d; the strip %.0f (was %.0f); %s", lv.bridgeRefused, FloorOf(TAG_BRIDGE), bridgeZ, Where(mo)));
		if (At()) level.ExecuteSpecial(20 /* Floor_LowerByValue */, null, null, false, TAG_BRIDGE, 64, 128);
		if (Seg(70) && tt == 69) { Info(String.Format("the strip let down to %.0f", FloorOf(TAG_BRIDGE))); lv.bridgeUp = false; lv.bridgeBySwitch = false; Pose(mo, OX + 780, OY + 304, 0); PressUse(mo); }
		if (Seg(300) && tt == 299) Check("idsBridgeSwitchRaisesItOnce",   // (id's raise is slow: 128 in 256 tics) lv.bridgeUp && lv.bridgeBySwitch && FloorOf(TAG_BRIDGE) > 127.9 && FloorOf(TAG_BRIDGE) < 128.1,
			String.Format("by the switch %d at %d; the strip %.1f", lv.bridgeBySwitch, lv.bridgeAt, FloorOf(TAG_BRIDGE)));
		// id's switch in the high room (126, line 777) lowers the shaft's blocks (tag 13)
		if (At()) { shaft0 = FloorsOf(TAG_SHAFT); Pose(mo, OX + 1480, OY + 2470, 90); PressUse(mo); }
		if (Seg(150) && tt == 149) Check("idsSwitchLowersTheShaftsBlocks", FloorsOf(TAG_SHAFT) < shaft0 - 8, String.Format("the tagged floors add up to %.0f (were %.0f); %s", FloorsOf(TAG_SHAFT), shaft0, Where(mo)));
		// id's three secrets (29, 107, 116) count
		if (At()) { secrets0 = level.found_secrets; Pose(mo, OX - 184, OY + 2556, 0); }
		if (Seg(10) && tt == 9) Pose(mo, OX + 1632, OY + 788, 0);
		if (Seg(10) && tt == 9) Pose(mo, OX + 1640, OY + 1700, 0);
		if (Seg(10) && tt == 9) Check("theCirclesThreeSecretsCount", level.found_secrets == secrets0 + 3, String.Format("found %d (were %d) of %d", level.found_secrets, secrets0, level.total_secrets));
		// the waves: the yellow card brings the first into the hub, the blue card (had already: taken again) the second
		if (At()) { Pose(mo, 2016, 2592, 0); mo.GiveInventory("YellowCard", 1); }
		if (Seg(5) && tt == 4)
		{
			int n = 0;
			for (int k = 0; k < wave.Size(); k++) if (wave[k] && wave[k].health > 0 && PieceOf(wave[k]) == 1 && (wave[k].pos.xy - (2016, 2592)).Length() < 260) n++;
			Check("theFirstWaveIntoTheHub", lv.waveIn && n == wave.Size(), String.Format("%d of %d", n, wave.Size()));
		}
		if (At())
		{
			KillAll("Actor", 1, mo, true);
			Info(String.Format("the second wave came with the blue card at tic %d (in %d)", lv.wave2At, lv.wave2In));
			int n = 0;
			for (int k = 0; k < wave2.Size(); k++) if (wave2[k] && PieceOf(wave2[k]) == 1 && (wave2[k].pos.xy - (2016, 2592)).Length() < 260) n++;
			Check("theSecondWaveCameWithTheBlueCard", lv.wave2In && n == wave2.Size(), String.Format("%d of %d (killed since)", n, wave2.Size()));
		}
		// the lion's cage (PLAN.md, "MAP26: three mends and the lion's cage"): behind the hub's E door, in id's teleporter
		// cabin, an arch-vile asleep (every skill) and a BFG9000 behind it. The player shoots the lion (its door, 10001,
		// shut on its floor); it opens for good; the arch-vile comes out after him (into the room, x < 2432); killed, the
		// BFG is fetched through the open door. (The hub's dead lie all round: what it raises meanwhile is counted.)
		if (At())
		{
			vile = null;
			let it = ThinkerIterator.Create("Archvile");
			Actor a;
			while (a = Actor(it.Next())) if (a.health > 0 && InCage(a)) vile = a;
			Check("theArchvileAsleepInTheCage", vile && !vile.target && Opening(Tagged(TAG_CAGE)) < 1 && ThingNear("BFG9000", (2544, 2528)),
				String.Format("%s; the cage's door %.0f open", vile ? Where(vile) : "no arch-vile", Opening(Tagged(TAG_CAGE))));
			Pose(mo, 2300, 2528, 0);
			mo.player.cheats &= ~CF_NOTARGET;
			raisedBy = Alive("Actor", 1);
		}
		if (At()) mo.LineAttack(0, 1024, 0, 5, 'Hitscan', "BulletPuff");
		if (Seg(80) && tt == 79) Check("aShotOpensTheLion", Opening(Tagged(TAG_CAGE)) > 120, String.Format("the cage's door %.0f open", Opening(Tagged(TAG_CAGE))));
		if (Seg(420))
		{
			if (!vileOut && vile && vile.health > 0 && vile.pos.x < 2432) vileOut = tt + 80;
			if (tt == 419)
			{
				Check("theArchvileComesOut", vileOut > 0, String.Format("out within %d tics of the shot; %s; it raised %d (the hub's living %d, %d before)", vileOut, vile ? Where(vile) : "gone",
					Alive("Actor", 1) - raisedBy, Alive("Actor", 1), raisedBy));
				mo.player.cheats |= CF_NOTARGET;
				KillAll("Actor", 1, mo);
				Pose(mo, 2300, 2528, 0);
				WalkTo(2540, 2528);
			}
		}
		if (Seg(120) && tt == 119) Check("theBFGBehindIt", mo.CountInv("BFG9000") > 0, Where(mo));
		// the fourth version: Underhalls' blue armour room is left by VIOLET's far side alone. Its ledge over the yard (85)
		// is a window: walked at, nobody steps off; id's teleporter (94) is plain floor: walked over, nothing happens
		if (At()) { Pose(mo, AX + 1060, AY + 548, 90); Keys(WALKKEY); }
		if (Seg(40) && tt == 39) { Keys(); Check("theArmourRoomsLedgeIsAWindow", PieceOf(mo) == 3 && mo.pos.y < AY + 568 && mo.pos.z > 40, Where(mo)); }
		if (At())
		{
			// (what stands in or before the pad, if anything: Underhalls' tenants are alive in this test; killed here)
			string near = "";
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (a.bSolid && a != mo && (a.pos.xy - (AX + 928, AY + 416)).Length() < 96) near.AppendFormat(" %s at (%.0f, %.0f, %.0f)", a.GetClassName(), a.pos.x, a.pos.y, a.pos.z);
			Info("by the pad:" .. (near == "" ? " nothing" : near));
			KillAll("Actor", 3, mo);
			Pose(mo, AX + 990, AY + 416, 180);
			Keys(WALKKEY);
		}
		if (Seg(40) && tt == 39) { Keys(); Check("theArmourRoomsPadIsPlainFloor", PieceOf(mo) == 3 && mo.pos.x > AX + 896 && mo.pos.x < AX + 960 && abs(mo.pos.y - (AY + 416)) < 40, Where(mo)); }
		// The Citadel: id's skulls out of their places, lying in the night room's east half before the brass frame
		if (At())
		{
			int here = ThingsIn("BlueSkull", NX + 160, NY, NX + 320, NY + 256) + ThingsIn("RedSkull", NX + 160, NY, NX + 320, NY + 256) + ThingsIn("YellowSkull", NX + 160, NY, NX + 320, NY + 256);
			int all = ThingsIn("BlueSkull", -32768, -32768, 32767, 32767) + ThingsIn("RedSkull", -32768, -32768, 32767, 32767) + ThingsIn("YellowSkull", -32768, -32768, 32767, 32767);
			Check("theThreeSkullsBeforeTheBrassFrame", here == 3 && all == 3, String.Format("%d in the east half, %d in the level", here, all));
			Info(String.Format("The Citadel on skill %d: %d monsters (imps %d, demons %d, spectres %d, hell knights %d, arachnotrons %d)", sk + 1, Alive("Actor", 6), Alive("DoomImp", 6), Alive("Demon", 6), Alive("Spectre", 6), Alive("HellKnight", 6), Alive("Arachnotron", 6)));
			mo.GiveInventory("RedCard", 1); mo.GiveInventory("BlueCard", 1); mo.GiveInventory("YellowCard", 1);
		}
		// the bars, from the forecourt with the three cards: refused (the skulls' locks)
		for (int k = 0; k < 3; k++)
		{
			if (At()) { Pose(mo, NX + BARX[k], NY - 24, 90); PressUse(mo); }
			if (Seg(5)) {}
		}
		if (Seg(40) && tt == 39) Check("theBarsRefuseTheCards", BarOpen(0) < 1 && BarOpen(1) < 1 && BarOpen(2) < 1, Bars() .. "; said: " .. h.said);
		// the rusted leaf (the second TEAL leaf, in frame 109): a USE at it with empty hands takes nothing; carrying GREEN,
		// no swap either
		if (At()) { TakeDown(green); UseLeaf(mo, tealRusted, FNR); }
		if (At()) Check("theRustedLeafDoesNotComeDown", tealRusted.frame && tealRusted.frame.args[0] == FNR && !h.carried && h.said.IndexOf("Rusted") >= 0, h.said);
		if (At()) { h.carried = green; green.carried = true; green.Hide(); UseLeaf(mo, tealRusted, FNR); }
		if (At()) Check("theRustedLeafIsNotSwapped", tealRusted.frame && tealRusted.frame.args[0] == FNR && h.carried == green && h.said.IndexOf("Rusted") >= 0, h.said);
		// any door hangs in the brass frame (GREEN; the loose TEAL leaf): no way out; BLUE: the way out
		if (At()) PoseAt(mo, BRASS, 48);
		if (At()) PressUse(mo);
		if (At()) Check("greenHangsInTheBrassFrame", green.frame && green.frame.args[0] == BRASS && !h.wayOutBuilt, h.said);
		if (At()) { TakeDown(green); TakeDown(teal); h.carried = teal; teal.carried = true; teal.Hide(); PoseAt(mo, BRASS, 48); PressUse(mo); }
		if (At()) Check("tealHangsInTheBrassFrame", teal.frame && teal.frame.args[0] == BRASS && !h.wayOutBuilt, h.said);
		if (At()) { TakeDown(teal); TakeDown(blue); }
		// the second walk: BLUE left hanging in E, the west half seen through it; TEAL hung in N; through N with empty
		// hands into the east half and back; BLUE fetched from E and carried through TEAL to the brass frame
		if (At()) { HangIn(blue, E, mo); HangIn(teal, N, mo); }
		if (At()) Check("blueInEShowsTheWestHalf", L(E).getPortalDestination() == L(FBLUE), String.Format("E's portal to %d", L(E).getPortalDestination() ? L(E).getPortalDestination().GetID(0) : 0));
		if (At()) Into(mo, N);
		if (Seg(30) && tt == 29) { Keys(); Check("throughTealInNIntoTheEastHalf", CameOut(mo, FNR, 0) && mo.pos.x > NX + 160, OutAt(mo, FNR)); }
		if (At()) Into(mo, FNR, 60);
		if (Seg(40) && tt == 39) { Keys(); Check("backThroughTheRustedLeafIntoTheHub", CameOut(mo, N, 1), OutAt(mo, N)); }
		if (At()) UseLeaf(mo, blue, E);
		if (At()) Check("blueFetchedFromE", h.carried == blue && !blue.frame, h.said);
		if (At()) Into(mo, N);
		if (Seg(30) && tt == 29) { Keys(); Check("blueCarriedThroughTeal", CameOut(mo, FNR, 0) && h.carried == blue, OutAt(mo, FNR)); }
		// (2026-12-05) BLUE in hand, walked at the pane in the west mouth: it does not go out that way
		if (At()) WalkTo(NX - 100, NY + 128);
		if (Seg(120) && tt == 119) { walking = false; Keys(); Check("blueIsNotCarriedOutThroughThePane", PieceOf(mo) == 0 && mo.pos.x > NX && mo.pos.x < NX + 40 && h.carried == blue, Where(mo)); }
		if (At()) { mouths0 = h.HomeMouths(); PoseAt(mo, BRASS, 48); }
		if (At()) PressUse(mo);
		if (At()) Check("blueInTheBrassFrameMakesTheWayOut", blue.frame && blue.frame.args[0] == BRASS && h.wayOutBuilt, h.said .. "; the mouths " .. h.HomeMouths() .. " (before: " .. mouths0 .. ")");
		// BLUE taken down again: the mouths as before, the pane stops him again; hung again
		if (At()) UseLeaf(mo, blue, BRASS);
		if (At()) Check("blueTakenDownTheMouthsAsBefore", h.carried == blue && !blue.frame && !h.wayOutBuilt && h.HomeMouths() == mouths0, h.said .. "; the mouths " .. h.HomeMouths());
		if (At()) { Pose(mo, NX + 100, NY + 128, 180); Keys(WALKKEY); }
		if (Seg(60) && tt == 59) { Keys(); Check("thePaneStopsHimAgainOnceShut", PieceOf(mo) == 0 && mo.pos.x > NX && mo.pos.x < NX + 40, Where(mo)); }
		if (At()) PoseAt(mo, BRASS, 48);
		if (At()) PressUse(mo);
		if (At()) Check("blueHungAgainInTheBrassFrame", blue.frame && blue.frame.args[0] == BRASS && h.wayOutBuilt, h.said);
		// the way out built: walked into, the pane ends the level as the other mouth does when crossed (ComeHome: a mouth that
		// blocks is an exit by push as well). The test ends here (levelExited=1; the done line from WorldUnloaded)
		if (At()) { Info("the way out's mouths, built: " .. h.HomeMouths()); Pose(mo, NX + 100, NY + 128, 180); Keys(WALKKEY); }
		if (Seg(90) && tt == 89) { Keys(); Check("thePaneEndsTheLevelOnceBuilt", false, Where(mo)); }
	}
	double bridgeZ, shaft0;
	string mouths0;
	Actor vile;
	int vileOut, raisedBy;
	const TAG_CAGE = 10001;          // the lion's door (Tricks and Traps' 20, tag 1)
	bool InCage(Actor a) { return a.pos.x > 2496 && a.pos.x < 2560 && a.pos.y > 2496 && a.pos.y < 2560; }

	// === MODE=9: views ==========================================================================================
	// a gate opened by the player's USE in front of it, and the player put back where he stood: the screenshot of the
	// view before it may come a few tics late (the console's waits and the level's tics drift apart under load)
	void OpenFrom(Actor mo, int id)
	{
		Vector3 p = mo.pos; double a = mo.angle;
		PoseAt(mo, id, 48); PressUse(mo);
		Pose(mo, p.x, p.y, a);
	}
	void Views26(Actor mo)
	{
		View(mo, 0, AX + 1104, AY + 1950, 270, "A: Underhalls' room 7 (id's start there), looking south over the steps into the entry hall");
		View(mo, 1, AX + 720, AY + 1700, 90, "A: the entry hall's north side: frame 101, empty (GREEN leans to its right, out of the picture)");
		View(mo, 2, 2016, 1448, 90, "A: the red door, Ajar's, in the entry hall's north-east wall");
		if (tic == 20 + 70 * 3 - 5) HangIn(green, FA, mo);
		View(mo, 3, AX + 720, AY + 1720, 90, "A: GREEN hung in frame 101: the closet's bay through it");
		View(mo, 4, AX + 1676, AY + 980, 192, "A: from the closet's bay at GREEN's far side: the imps' backs");
		if (tic == 20 + 70 * 5 - 5) TakeDown(green);
		View(mo, 5, 2016, 1900, 90, "J1: the room, looking north to the corridor and the S door");
		View(mo, 6, 2016, 2420, 90, "H: the hub from its south side, looking north: N, the sky square, NE and NW");
		if (tic == 20 + 70 * 7 - 40) OpenFrom(mo, N);
		View(mo, 7, 2016, 2760, 90, "H: N opened: its alcove, RED leaning, 144 deep behind the face");
		View(mo, 8, 1880, 2592, 180, "H: W (the red lock) shut, NW and SW");
		if (tic == 20 + 70 * 9 - 5) HangIn(red, E, mo);
		View(mo, 9, 2110, 2592, 0, "H: RED hung in E: the crusher's box through it");
		View(mo, 10, CX2 - 160, CY2 + 1100, 270, "C: the crusher's box from RED's far side, looking south");
		View(mo, 11, CX2 + 400, CY2 + 980, 225, "C: the hall from its north-east, the river and the pen beyond, frames 102 and 103");
		View(mo, 12, CX2 - 300, CY2 + 700, 225, "C: the pen and the horde, from over the river");
		if (tic == 20 + 70 * 13 - 5) { TakeDown(red); HangIn(yellow, E, mo); }
		View(mo, 13, 2110, 2592, 0, "H: YELLOW hung in E: K and the cyberdemon through it");
		View(mo, 14, 1700, 2016, 180, "K: the cyberdemon's room from YELLOW's far side; the niche with the blue card behind it");
		if (tic == 20 + 70 * 15 - 5) TakeDown(yellow);
		// the second version: behind SE (the blue lock), id's corridor and pit, frame 107, the doorway
		if (tic == 20 + 70 * 15 - 40) { mo.GiveInventory("BlueCard", 1); OpenFrom(mo, SE); }
		View(mo, 15, 2120, 2480, 315, "H: SE opened with the blue card: id's corridor behind it (23)");
		View(mo, 16, 2260, 2300, 260, "SE: the corridor from the door, looking south: frame 107 in its west wall (right)");
		View(mo, 17, 2480, 1920, 180, "SE: frame 107 face-on, empty (its recess in the void west of the corridor)");
		View(mo, 18, 2740, 1920, 0, "SE: the pit from its rim (the corridor's east end): the imps, the doorway in the south wall (right)");
		View(mo, 19, 3040, 1960, 270, "SE: the pit's south wall: the first doorway, to the Circle (151)");
		View(mo, 20, DX - 380, DY - 176, 180, "D: the block from the east: the second doorway, from the Circle's room 36 (252)");
		View(mo, 21, DX - 608, DY + 160, 270, "D: the block from the north: frame 104, toward the mancubi's platforms");
		View(mo, 22, DX - 656, DY - 420, 90, "D: the block from the south: the stair (667), the first TEAL leaf leaning at its top");
		View(mo, 23, DX - 640, DY + 600, 90, "D: the yard's north wall, frame 105 (behind the 666 walls)");
		View(mo, 24, NX + 150, NY + 128, 180, "the night room looking west: BLUE's far side in its west end, behind the pane of glass in its mouth");
		View(mo, 25, 2016, 2200, 270, "J1 from the hub's S door, looking south (the room narrower: x 1888..2064)");
		// behind NE: id's launcher's hall
		if (tic == 20 + 70 * 26 - 40) OpenFrom(mo, NE);
		View(mo, 26, 2140, 2720, 45, "H: NE opened: id's alcove and the rocket launcher's hall behind it");
		View(mo, 27, 2480, 3200, 315, "NE: the hall over the stair's sectors (down) toward the demons' closet");
		View(mo, 28, 3008, 3420, 90, "NE: the launcher and its boxes where id has them (line 211 in front of them)");
		// behind NW: id's moat, platform and the room of the ledges; BLUE in the niche
		if (tic == 20 + 70 * 29 - 40) { mo.GiveInventory("YellowCard", 1); OpenFrom(mo, NW); }
		View(mo, 29, 1900, 2720, 135, "H: NW opened with the yellow card: id's corridor and the platform in the nukage");
		View(mo, 30, 1720, 3000, 120, "NW: on the platform (80), toward the way on into the room (91)");
		View(mo, 31, 1240, 3620, 90, "NW: the room of the ledges (90), looking north: imps on the ledges");
		View(mo, 32, 1120, 3420, 270, "NW: the red skull's niche (93), BLUE leaning in it");
		// A: the blue armour room by VIOLET
		View(mo, 33, AX + 1140, AY + 456, 180, "A: the blue armour room's door, a slit at eye height (from the crates' top)");
		View(mo, 34, AX + 1040, AY + 250, 90, "A: the blue armour room (79, the secret) from its bay, looking north: the shotgun guys");
		View(mo, 35, AX + 1036, AY + 400, 270, "A: the bay and VIOLET's far side (205) in its south wall");
		// C: the nook open (by script here, as the switch opens it), VIOLET in it
		if (tic == 20 + 70 * 36 - 60) level.ExecuteSpecial(41, null, null, false, TAG_NOOK, 64, 160);
		View(mo, 36, CX2 + 470, CY2 + 352, 0, "C: the nook at the river's end, open (as after the switch): VIOLET leaning in it");
		if (tic == 20 + 70 * 37 - 5) HangIn(violet, E, mo);
		View(mo, 37, 2110, 2592, 0, "H: VIOLET hung in E: the blue armour room's bay through it");
		if (tic == 20 + 70 * 38 - 5) TakeDown(violet);
		View(mo, 38, CX2 + 260, CY2 + 1000, 290, "C: the hall's far end, south-east of the box: the six more of the horde (skill 3), their backs to the box");
		View(mo, 39, CX2 + 300, CY2 + 400, 135, "C: the far end from the south-east, toward the box");
		// the third version: the reward closet, the Circle; the fourth: the Circle's east court, id's exit, The Citadel, the
		// night room in its exit building
		if (tic == 20 + 70 * 40 - 40) level.ExecuteSpecial(11, null, null, false, TAG_CLOSET, 64);
		View(mo, 40, 3008, 3540, 90, "NE: the reward closet behind the hall's north door (118, opened by id's second switch): soulsphere, cell pack");
		View(mo, 41, OX + 1720, OY + 1400, 180, "O: the east court (the first doorway's far end, 251, in its north wall behind): the porch, the ring's east side");
		View(mo, 42, OX + 1060, OY + 1400, 115, "O: the ring's east side looking north (fire from all round)");
		View(mo, 43, OX + 480, OY + 1880, 270, "O: from the ring's north side: the strip (down), the island and its tenants, the inner nukage");
		View(mo, 44, OX + 900, OY + 1860, 180, "O: the ring's north side looking west toward the lift");
		View(mo, 45, OX - 60, OY + 1344, 180, "O: id's blue door on the ring's west side (shut), hell knights before it");
		View(mo, 46, OX - 240, OY + 1344, 180, "O: room 36 from inside the blue door: the corridor's end (the second doorway went with the fourth version)");
		View(mo, 47, OX - 430, OY + 1150, 210, "O: room 36's south part: frame 108 in the west wall");
		View(mo, 48, OX + 600, OY + 1150, 80, "O: the inner nukage from the island's south: the island (144 up), the ring all round");
		View(mo, 49, OX + 330, OY + 600, 60, "O: the south nukage: id's stair up to the ring (59 to 66)");
		View(mo, 50, OX + 300, OY + 2050, 300, "O: the north nukage: the ring's north side, the lift's switch (left), cacodemons");
		View(mo, 51, DX - 656, DY - 300, 90, "D: on the stair's first step: the first TEAL leaf leaning at its top");
		ViewAt(mo, 52, WAY3IN, 150, 0, 0, "O: id's exit room: the third doorway (153, 64 wide) where id's exit switch was");
		ViewAt(mo, 53, WAY3OUT, 180, 0, 0, "T: The Citadel's start: the alcove, the third doorway's far end (253)");
		ViewAt(mo, 54, WAY2IN, 260, 0, 0, "T: the courtyard's west wall: the doorway to the arena (152)");
		View(mo, 55, NX + 224, NY - 150, 90, "T: the forecourt: id's three bars; through them the night room's east half, the skulls, the brass frame");
		// 2026-12-03 (PLAN.md, "MAP26: three mends and the lion's cage"): the teleporters' pads, panned as id laid them
		ViewP(mo, 56, AX + 1010, AY + 416, 180, 30, "A: Underhalls' teleporter (94) from the blue armour room: plain floor since the fourth version");
		ViewP(mo, 57, CX2 + 640, CY2 + 330, 253, 40, "C: the nook's teleporter (125, The Crusher's) from the nook: its pad whole");
		// a hung door's leaf as high as its frame (128): GREEN in a frame of C's hall, open, as Vadim stood; its far side
		// open and shut; RED in a hub gate
		if (tic == 20 + 70 * 58 - 5) HangIn(green, FC1, mo);
		ViewAt(mo, 58, FC1, 220, -90, 0, "C: GREEN hung in frame 102 (the hall's east wall), its leaf open: as high as the frame");
		ViewAt(mo, 59, FGREEN, 110, 0, 0, "A: GREEN's far side (203) in the closet's bay, GREEN hung (open): C's hall through it");
		if (tic == 20 + 70 * 60 - 5) TakeDown(green);
		ViewAt(mo, 60, FGREEN, 110, 0, 0, "A: GREEN's far side (203), GREEN taken down: the shut door's face");
		if (tic == 20 + 70 * 61 - 5) HangIn(red, E, mo);
		ViewAt(mo, 61, E, 190, -110, 0, "H: RED hung in E (a gate), its leaf open: as high as the gate's opening");
		// the crusher's side at RED's far side (Vadim: "I kind of don't see it's side"): through RED in E from the hub, and
		// from C's hall, the crusher up, half-way and down (moved by script: Ceiling_MoveToValue)
		View(mo, 62, 2110, 2592, 0, "H: through RED in E: the crusher up (at rest)");
		if (tic == 20 + 70 * 63 - 30) level.ExecuteSpecial(47, null, null, false, TAG_CRUSH, 255, 320, 1);
		View(mo, 63, 2110, 2592, 0, "H: through RED in E: the crusher half-way (its bottom at -320)");
		if (tic == 20 + 70 * 64 - 30) level.ExecuteSpecial(47, null, null, false, TAG_CRUSH, 255, 504, 1);
		View(mo, 64, 2110, 2592, 0, "H: through RED in E: the crusher down (-504)");
		if (tic == 20 + 70 * 65 - 30) level.ExecuteSpecial(47, null, null, false, TAG_CRUSH, 255, 128, 1);
		ViewP(mo, 65, CX2 - 160, CY2 + 620, 90, -8, "C: from the hall, the crusher's box and RED's far side in its north wall: the crusher up");
		if (tic == 20 + 70 * 66 - 30) level.ExecuteSpecial(47, null, null, false, TAG_CRUSH, 255, 320, 1);
		ViewP(mo, 66, CX2 - 160, CY2 + 620, 90, -8, "C: from the hall: the crusher half-way");
		if (tic == 20 + 70 * 67 - 30) level.ExecuteSpecial(47, null, null, false, TAG_CRUSH, 255, 504, 1);
		ViewP(mo, 67, CX2 - 160, CY2 + 620, 90, -8, "C: from the hall: the crusher down");
		if (tic == 20 + 70 * 68 - 40)
		{
			level.ExecuteSpecial(47, null, null, false, TAG_CRUSH, 255, 128, 1);
			level.ExecuteSpecial(11, null, null, false, TAG_CAGE, 64);
			// E's tenants out of the picture (the room behind E: x 2256..2432)
			Array<Actor> gone;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (a.bIsMonster && a.pos.x > 2256 && a.pos.x < 2432 && a.pos.y > 2368 && a.pos.y < 2688) gone.Push(a);
			for (int k = 0; k < gone.Size(); k++) Remove(gone[k]);
		}
		// the lion's cage open: the arch-vile and the BFG behind it
		View(mo, 68, 2300, 2528, 0, "H: behind E, the lion's cage opened (by script; E's tenants out of the picture): the arch-vile, the BFG behind it");
		// the fourth version: the night room, through BLUE in a hub gate and from inside; the armour room's window; the
		// Pair; The Citadel's steps, the forecourt, the bars open
		if (tic == 20 + 70 * 69 - 5) { TakeDown(red); HangIn(blue, E, mo); }
		View(mo, 69, 2110, 2592, 0, "H: BLUE hung in E: through it the pane of glass in the night room's west mouth; beyond it the whole room, the brass frame, the skulls, the rusted TEAL leaf");
		if (tic == 20 + 70 * 70 - 5) TakeDown(blue);
		View(mo, 70, NX + 40, NY + 128, 0, "the night room from its west end, before the pane: the room whole, the brass frame at its far end");
		ViewAt(mo, 71, FNR, 130, 40, 0, "the night room's east half: frame 109, the rusted TEAL leaf in it (shut: its twin hangs nowhere)");
		ViewAt(mo, 72, BRASS, 150, 0, 0, "the night room's east half: the brass frame (plain brass: any door), the skulls on the runner");
		View(mo, 73, AX + 1060, AY + 360, 90, "A: the blue armour room looking north: the ledge (85) a window over the yard");
		if (tic == 20 + 70 * 74 - 5) { h.carried = teal; teal.carried = true; teal.Hide(); h.UseFrame(h.FindFrame(FDN), mo); }
		ViewAt(mo, 74, FDN, 200, 0, 0, "D: TEAL hung in frame 104 (the block's north face): the night room's east half through it");
		ViewAt(mo, 75, FNR, 160, 0, 0, "the night room: the rusted leaf open (its twin in frame 104): the arena through it");
		if (tic == 20 + 70 * 76 - 5) TakeDown(teal);
		View(mo, 76, TX + 224, TY + 2060, 90, "T: id's steps (9) up to the forecourt in the exit building's walls");
		if (tic == 20 + 70 * 77 - 40) for (int k = 0; k < 3; k++) level.ExecuteSpecial(11, null, null, false, TAG_BAR0 + k, 64);
		View(mo, 77, NX + 224, NY - 100, 90, "T: the forecourt: the bars open (by script, as the skulls open them)");
		View(mo, 78, NX + 280, NY + 150, 240, "the night room's east half from before the brass frame: the bars open, the forecourt beyond");
		// (2026-12-05) the night room without its grille: from BLUE's far side's recess, behind the pane; the endless room
		// (BLUE in the brass frame, TEAL hung in frame 104: the rusted leaf open), looking east into the brass frame as Vadim
		// stood, and looking west at the pane
		View(mo, 79, NX - 14, NY + 128, 0, "BLUE's far side's recess, where he stands come through BLUE, behind the pane of glass: the whole night room, the brass frame at its far end");
		if (tic == 20 + 70 * 80 - 5) { h.carried = teal; teal.carried = true; teal.Hide(); h.UseFrame(h.FindFrame(FDN), mo); HangIn(blue, BRASS, mo); }
		ViewAt(mo, 80, BRASS, 170, 0, 0, "the night room built (BLUE in the brass frame; TEAL in frame 104): through BLUE the room again, from behind the pane");
		View(mo, 81, NX + 290, NY + 128, 180, "the night room built, looking west: the pane in the west mouth, through it the room again");
		if (tic == 20 + 70 * 82 - 5) { TakeDown(blue); TakeDown(teal); }
		if (tic == 20 + 70 * 82 + 30) Console.Printf("AJARTEST map26Done=1 checks=%d failed=%d", checks, fails);
	}
	void ViewP(Actor mo, int n, double x, double y, double ang, double pitch, string what)
	{
		if (tic == 20 + 70 * n) { Pose(mo, x, y, ang, pitch); Info(String.Format("view %d: %s; %s", n + 1, what, Where(mo))); }
	}
	// k in front of line id and `side` along it, facing its middle
	void ViewAt(Actor mo, int n, int id, double k, double side, double pitch, string what)
	{
		if (tic != 20 + 70 * n) return;
		Vector2 p = Off(id, k, side), m = Mouth(id);
		Pose(mo, p.x, p.y, VectorAngle(m.x - p.x, m.y - p.y), pitch);
		Info(String.Format("view %d: %s; %s", n + 1, what, Where(mo)));
	}

	// === MODE=10: the look board's tour (tools/look26.py, tools/board26_shots.sh, tools/smoke_MAP26_10.cfg) =========
	// 17 views of Ajar's own rooms (15 until the third version), the same for every look (run with -nomonsters): a view every 70 tics from tic 20, two
	// screenshots of each, about 25 and 55 tics in (the later kept). A door is opened by script or by the player's USE
	// (OpenFrom) 14 tics before its view: after the view before it is taken, and a Doom door (16) is open by the shot;
	// the red door (64) as its view is posed.
	void Look26(Actor mo, int n, double x, double y, double ang, double pitch, string what)
	{
		if (tic == 20 + 70 * n)
		{
			Pose(mo, x, y, ang, pitch);
			Console.MidPrint(smallfont, " ");      // (the level's hint at the start: off the picture)
			Info(String.Format("view %d: %s; %s", n, what, Where(mo)));
		}
	}
	void Tour26(Actor mo)
	{
		// J1: the red door from Underhalls' entry hall (shut, then open: Door_Open on its tag), the corridor, the room
		Look26(mo, 0, 2000, 1385, 80, 0, "J1: the red door, shut, from Underhalls' entry hall");
		if (tic == 20 + 70 * 1) level.ExecuteSpecial(11, null, null, false, TAG_J1DOOR, 64);
		Look26(mo, 1, 2016, 1385, 90, 0, "J1: the red door open, from the hall: the corridor up the steps");
		if (tic == 20 + 70 * 2) level.ExecuteSpecial(10, null, null, false, TAG_J1DOOR, 64);
		Look26(mo, 2, 2032, 1716, 265, 6, "J1: from the top of the steps, looking back at the red door");
		Look26(mo, 3, 1904, 1744, 68, 0, "J1: the room from the south");
		Look26(mo, 4, 2048, 2096, 245, 0, "J1: the room from the north, looking back to the steps");
		Look26(mo, 5, 2016, 2070, 90, 0, "J1: the corridor on to the hub's S door");
		// the hub's alcoves, each opened from the hub
		if (tic == 20 + 70 * 6 - 14) OpenFrom(mo, N);
		Look26(mo, 6, 2016, 2700, 90, 0, "H: the N alcove opened, RED leaning");
		if (tic == 20 + 70 * 7 - 14) OpenFrom(mo, SW);
		Look26(mo, 7, 1990, 2570, 225, 0, "H: the SW alcove opened (the armour)");
		if (tic == 20 + 70 * 8 - 14) { mo.GiveInventory("RedCard", 1); OpenFrom(mo, W); }
		Look26(mo, 8, 1900, 2592, 180, 0, "H: the W alcove opened (the red lock), YELLOW leaning");
		// the night room (since the fourth version in The Citadel's exit building: x 11776..12096, y 2384..2640), the usual
		// one in every look
		Look26(mo, 9, NX + 150, NY + 128, 180, 0, "the night room looking west: BLUE's far side in its west end, behind the pane");
		Look26(mo, 10, NX + 40, NY + 40, 30, 0, "the night room from its south-west corner: the room whole, the brass frame at its far end");
		// the far sides' places: A's two bays, D's block
		Look26(mo, 11, AX + 1540, AY + 944, 9, 0, "A: the closet's bay, GREEN's far side in its east wall");
		Look26(mo, 12, AX + 1036, AY + 288, 270, 0, "A: the blue armour room's bay, VIOLET's far side in its south wall");
		Look26(mo, 13, DX - 656, DY - 420, 90, 0, "D: the block from the south: the stair (667)");
		Look26(mo, 14, DX - 656, DY - 280, 90, 0, "D: on the stair's first step: the first TEAL leaf at its top");
		// (the fourth version: the vestibule went; the night room's east half and the forecourt in its stead)
		Look26(mo, 15, NX + 190, NY + 50, 75, 0, "the night room's east half: the rusted TEAL leaf in frame 109, the brass frame to its right");
		Look26(mo, 16, NX + 224, NY - 150, 90, 0, "The Citadel's forecourt: id's three bars, the night room's east half through them");
		if (tic == 20 + 70 * 17 + 30) Console.Printf("AJARTEST map26Done=1 checks=%d failed=%d", checks, fails);
	}

	// === MODE=12 and the load check: the barrels (map_anydoor.py, BARRELS) ======================================
	// A cluster stands in front of an opening, where a level shot fired through the door at the other end comes out;
	// id's own barrel in Underhalls stays. Per cluster: the opening, the line the player shoots from (the other end of
	// its door: a doorway's), the lowest skill it stands on (the editor's 1 to 5), how many barrels, and their x, y
	// (the first is the one shot).
	static const int BARREL_OPENING[] = { 151 };
	static const int BARREL_FROM[] = { 251 };
	static const int BARREL_LEAST[] = { 1 };
	static const int BARREL_N[] = { 3 };
	static const double BARREL_XY[] = { 3072, 1840, 3128, 1880, 3096, 1928 };
	const ID_BARREL_X = 1616; const ID_BARREL_Y = 496;     // id's own, in Underhalls
	int SkillNow() { return G_SkillPropertyInt(SKILLP_ACSReturn) + 1; }      // as the editor's skill1..skill5 (Resident: 3)
	int BarrelFirst(int c) { int k = 0; for (int i = 0; i < c; i++) k += BARREL_N[i]; return k; }
	Actor BarrelAt(double x, double y)
	{
		let it = ThinkerIterator.Create("ExplosiveBarrel");
		Actor a;
		while (a = Actor(it.Next())) if ((a.SpawnPoint.xy - (x, y)).Length() < 1) return a;
		return null;
	}
	// at the load, in every mode: the level's barrels are id's one and those of the clusters that stand on this skill
	void BarrelCensus()
	{
		int n = 0, want = 1, found = 0;
		let it = ThinkerIterator.Create("ExplosiveBarrel");
		while (it.Next()) n++;
		string at = "";
		for (int c = 0; c < BARREL_OPENING.Size(); c++)
		{
			if (SkillNow() < BARREL_LEAST[c]) continue;
			for (int k = BarrelFirst(c); k < BarrelFirst(c) + BARREL_N[c]; k++)
			{
				want++;
				if (BarrelAt(BARREL_XY[2 * k], BARREL_XY[2 * k + 1])) found++;
				else at = at .. String.Format(" (%.0f,%.0f) missing", BARREL_XY[2 * k], BARREL_XY[2 * k + 1]);
			}
		}
		bool ids = BarrelAt(ID_BARREL_X, ID_BARREL_Y) != null;
		Check("barrelsOnlyInTheClusters", n == want && found == want - 1 && ids,
			String.Format("%d barrels in the level, %d wanted on skill %d (id's one %d, the clusters' %d of %d)%s", n, want, SkillNow(), ids, found, want - 1, at));
	}
	Array<Actor> bNear;               // the cluster's weak neighbours (within 112 of a barrel) as they stood, their health
	Array<int> bNearHealth;
	Array<Actor> bBarrel;
	Array<int> bDiedAt;
	int bShotAt, bHealth0;
	// weak: 150 hp or less (map_anydoor.py, WEAK)
	static bool Weak(Actor a) { return a is "ZombieMan" || a is "ShotgunGuy" || a is "ChaingunGuy" || a is "WolfensteinSS" || a is "DoomImp" || a is "Demon"; }
	void BarrelShot(Actor mo, int c)
	{
		string name = "cluster" .. (c + 1);
		int far = BARREL_OPENING[c], near = BARREL_FROM[c];
		if (At())
		{
			bNear.Clear(); bNearHealth.Clear(); bBarrel.Clear(); bDiedAt.Clear();
			for (int k = BarrelFirst(c); k < BarrelFirst(c) + BARREL_N[c]; k++) { bBarrel.Push(BarrelAt(BARREL_XY[2 * k], BARREL_XY[2 * k + 1])); bDiedAt.Push(0); }
			PoseAt(mo, near, 200);
			Vector2 mouth = Mouth(near);
			Array<Actor> inLine;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next()))
			{
				if (!a.bIsMonster || a.health <= 0) continue;
				bool by = false;
				for (int i = 0; i < bBarrel.Size(); i++) if (bBarrel[i] && (a.pos.xy - bBarrel[i].pos.xy).Length() <= 112) by = true;
				if (by && Weak(a)) { bNear.Push(a); bNearHealth.Push(a.health); }
				a.speed = 0;         // what the shot wakes walks nowhere: the run the same every time
				// the shooter's own side: nothing between him and the door (a monster there would take the shot)
				Vector2 d = mouth - mo.pos.xy, q = a.pos.xy - mo.pos.xy;
				double t = clamp((q dot d) / (d dot d), 0, 1);
				if (PieceOf(a) == PieceOf(mo) && (q - d * t).Length() < a.radius + 24) inLine.Push(a);
			}
			for (int i = 0; i < inLine.Size(); i++) { Info(String.Format("%s: out of the shooter's line: %s %s", name, inLine[i].GetClassName(), Where(inLine[i]))); Remove(inLine[i]); }
			mo.player.cheats &= ~CF_GODMODE;      // (god mode keeps damage from being counted)
			mo.player.cheats |= CF_NOTARGET;
			bHealth0 = mo.health;
			string nb = "";
			for (int i = 0; i < bNear.Size(); i++) nb = nb .. String.Format(" %s(%.0f,%.0f) %d", bNear[i].GetClassName(), bNear[i].pos.x, bNear[i].pos.y, bNearHealth[i]);
			Info(String.Format("%s: %d barrels before %d (skill %d); the player 200 in front of %d: %s; weak neighbours %d:%s", name, bBarrel.Size(), far, SkillNow(), near, Where(mo), bNear.Size(), nb));
		}
		// one level shot (as a player aims through a door: autoaim does not see through it) at the first barrel's image
		if (At())
		{
			Actor b = bBarrel[0];
			Vector2 bp = b ? b.pos.xy : (BARREL_XY[2 * BarrelFirst(c)], BARREL_XY[2 * BarrelFirst(c) + 1]);
			double a = AimThrough(mo, near, far, bp);
			mo.angle = a;
			mo.pitch = 0;
			Actor puff = mo.LineAttack(a, 8192, 0, 100, 'Hitscan', "BulletPuff", LAF_NORANDOMPUFFZ);
			bShotAt = tic;
			Info(String.Format("%s: a level shot at %.1f from z %.1f; its puff %s; the first barrel %s", name, a, mo.pos.z, puff ? Where(puff) : "none", b ? Where(b) : "gone"));
		}
		if (Seg(70))
		{
			for (int i = 0; i < bBarrel.Size(); i++) if (!bDiedAt[i] && (!bBarrel[i] || bBarrel[i].health <= 0)) bDiedAt[i] = tic;
			// what the blast hurt turns on its source, the player: kept off him (across the door or not)
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (a.bIsMonster && a.target == mo) a.target = null;
			if (tt == 69)
			{
				string died = "";
				bool all = true;
				for (int i = 0; i < bBarrel.Size(); i++) { died = died .. String.Format(" %d", bDiedAt[i] ? bDiedAt[i] - bShotAt : -1); if (!bDiedAt[i]) all = false; }
				Check(name .. "BarrelSetOffThroughTheDoor", bDiedAt[0] > 0, String.Format("each barrel went at (tics after the shot)%s", died));
				Check(name .. "ChainWentOff", all, String.Format("each barrel went at (tics after the shot)%s", died));
				int hurtN = 0;
				string hs = "";
				for (int i = 0; i < bNear.Size(); i++)
				{
					int now = bNear[i] ? bNear[i].health : 0;
					if (now < bNearHealth[i]) hurtN++;
					hs = hs .. String.Format(" %d->%d", bNearHealth[i], now);
				}
				Check(name .. "HurtItsNeighbours", hurtN >= 2, String.Format("%d of %d weak neighbours hurt:%s", hurtN, bNear.Size(), hs));
				Check(name .. "NobodyHurtAcrossTheDoor", DamageTo(mo) == 0 && mo.health == bHealth0, String.Format("the player %d (was %d): %s", mo.health, bHealth0, Hits(mo)));
				mo.player.cheats |= CF_GODMODE;
			}
		}
	}
	// k in front of line id (in its room), facing p
	void ViewFrom(Actor mo, int n, int id, double k, Vector2 p, string what)
	{
		if (tic != 20 + 70 * n) return;
		Vector2 o = Off(id, k);
		Pose(mo, o.x, o.y, VectorAngle(p.x - o.x, p.y - o.y));
		Info(String.Format("view %d: %s; %s", n + 1, what, Where(mo)));
	}
	// views before (tools/smoke_MAP26_12.cfg: screenshots at about 120, 190, 260; none in the first 90 tics, which a
	// slow load eats), each cluster's shot from tic 300 (a screenshot about 30 tics after the first shot, from where it
	// was fired), views after (about 470, 540)
	void Barrels26(Actor mo)
	{
		Vector2 c1 = (BARREL_XY[2], BARREL_XY[3]);
		// the monsters stay where they stand and leave the player alone all along (one who sees him through a door
		// would fire at him, and a fireball that hits a barrel pushes it): the run the same every time
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster) { if (tic == 2) a.speed = 0; if (a.target == mo) a.target = null; }
		ViewAt(mo, 1, WAYOUT, 200, 0, 0, "O: 200 in front of the first doorway's far end (251): through it the pit, the barrels among the imps");
		ViewFrom(mo, 2, WAYIN, 40, c1, "SE: in the pit, just through the doorway (151): the cluster ahead among the imps");
		if (tic == 20 + 70 * 3) { Pose(mo, 3300, 1984, 180); Info(String.Format("view 4: SE: the cluster from the pit's east side, looking west (standing, clear of walls and imps); %s", Where(mo))); }
		if (Seg(298)) {}
		for (int c = 0; c < BARREL_OPENING.Size(); c++)
		{
			if (SkillNow() < BARREL_LEAST[c]) { if (At()) Info(String.Format("cluster%d: not on skill %d", c + 1, SkillNow())); continue; }
			BarrelShot(mo, c);
		}
		ViewAt(mo, 6, WAYOUT, 200, 0, 0, "O: after the shot, from where it was fired: through the doorway the pit, the barrels gone");
		ViewFrom(mo, 7, WAYIN, 40, c1, "SE: after the shot, in the pit at the doorway: where the cluster stood, the imps it hurt");
		if (tic == 20 + 70 * 8) Console.Printf("AJARTEST map26Done=1 checks=%d failed=%d", checks, fails);
	}

	// === MODE=13: every colour's far side through the door hung in frames (PLAN.md, "MAP26: the ceiling behind GREEN") ==
	// GZDoom's GLES renderer (Vadim's) clips no line portal by a plane: whatever lies behind a far side, between the eye
	// seen through the door and the portal line, and reaches over the line, is drawn over the room beyond (GREEN's far
	// side: Underhalls' hall, sector 86, reached round behind the closet's bay). Each colour hung in frames 102 (The
	// Crusher's hall) and 104 (Dead Simple's block), each hanging seen straight on (150 out) and from either side at 45
	// degrees (100 out, 100 aside) and at 63 (60 out, 120 aside), looking a little up; then, with the door in 102, from its
	// far side's room at 45 degrees either side, back through it. A view every 70 tics from tic 20
	// (tools/smoke_MAP26_13.cfg: a screenshot 30 tics into each). Run with +vid_preferbackend 2 (GLES), as he plays.
	static const int FS_FRAMES[] = { 102, 104 };
	static const double FS_K[] = { 150, 100, 100, 60, 60 };
	static const double FS_SIDE[] = { 0, -100, 100, -120, 120 };
	AjarDoor FsDoor(int c) { return c == 0 ? red : c == 1 ? blue : c == 2 ? green : c == 3 ? yellow : violet; }
	void FarSidesInfo()
	{
		for (int id = 201; id <= 205; id++)
		{
			Line l = L(id);
			if (!l) continue;
			Info(String.Format("far side %d: line %d (%.0f,%.0f)-(%.0f,%.0f), front sector %d (floor %.0f ceil %.0f), back %d", id, l.Index(), l.v1.p.x, l.v1.p.y, l.v2.p.x, l.v2.p.y,
				l.frontsector.Index(), FZ(l.frontsector), CZ(l.frontsector), l.backsector ? l.backsector.Index() : -1));
		}
	}
	void FarSides26(Actor mo)
	{
		int per = FS_K.Size() * FS_FRAMES.Size() + 2;      // views per colour
		for (int c = 0; c < 5; c++)
		{
			AjarDoor d = FsDoor(c);
			int far = 201 + c;
			for (int f = 0; f < FS_FRAMES.Size(); f++)
			{
				int n0 = c * per + f * FS_K.Size();
				if (tic == 20 + 70 * n0 - 5 && d) HangIn(d, FS_FRAMES[f], mo);
				for (int v = 0; v < FS_K.Size(); v++)
					ViewAt(mo, n0 + v, FS_FRAMES[f], FS_K[v], FS_SIDE[v], -10, String.Format("%s hung in frame %d, %.0f out, %.0f aside", dnames[c], FS_FRAMES[f], FS_K[v], FS_SIDE[v]));
			}
			int nb = c * per + FS_K.Size() * FS_FRAMES.Size();
			if (tic == 20 + 70 * nb - 5 && d) HangIn(d, FS_FRAMES[0], mo);
			ViewAt(mo, nb, far, 80, -50, -6, String.Format("from far side %d's room (%s in %d), 80 out, -50 aside", far, dnames[c], FS_FRAMES[0]));
			ViewAt(mo, nb + 1, far, 80, 50, -6, String.Format("from far side %d's room (%s in %d), 80 out, 50 aside", far, dnames[c], FS_FRAMES[0]));
			if (tic == 20 + 70 * (nb + 2) - 8 && d) TakeDown(d);
		}
		// where Vadim stood (his/image6.png): GREEN in 102, from the side of its hinge, near and looking up, and further
		int nh = 5 * per;
		if (tic == 20 + 70 * nh - 5) HangIn(green, FC1, mo);
		ViewAt(mo, nh, FC1, 100, 100, -12, "green hung in frame 102, 100 out, 100 aside, looking up (as he stood)");
		ViewAt(mo, nh + 1, FC1, 180, 70, -8, "green hung in frame 102, 180 out, 70 aside, a little up (as he stood)");
		// (GREEN stays hung to the end: the console's waits run late against the tics, by up to some 120 at the end, and
		// the last view's shot is taken well after its tic)
		if (tic == 20 + 70 * (nh + 2) + 60) Console.Printf("AJARTEST map26Done=1 checks=%d failed=%d", checks, fails);
	}
	// === MODE=11: The Citadel on foot, the alcove to the courtyard, with no key ===================================
	// tools/route26.py's way (run 2026-12-05 on the player's doom2.wad): each waypoint x, y (id's own MAP19
	// coordinates), the line to USE there (an id door: its line number; id's switch: minus it; 0: none) and that line's
	// middle. The way: north through id's door 111 into the hall north of the start, door 166 into the switch room,
	// id's switch 1205 (S1 Floor_LowerToLowest, tag 26: the block 64 high in the south gate's passage, sector 161, down
	// to the gate's floor), back out through door 167 (the same door's other face), door 138 north, over id's steps (188
	// to 158: up 48 and down again) to the bank round the moat (5), the south gate (160) past the lowered block, its door
	// 235, the castle's steps (149 to 152), door 305 into the courtyard (39), and on to 64 in front of the second doorway
	// (id's line 404). No other line with a special is crossed, no floor hurts, no drop is one way.
	static const int CWALK[] = {
		464, -2232, 0, 0, 0,
		448, -1960, 111, 448, -1920,
		544, -1792, 0, 0, 0,
		568, -1784, 166, 608, -1784,
		640, -1792, 0, 0, 0,
		728, -1936, -1205, 728, -1976,
		656, -1784, 167, 616, -1784,
		544, -1776, 0, 0, 0,
		448, -1712, 138, 448, -1672,
		416, -984, 235, 416, -944,
		368, -864, 0, 0, 0,
		240, -736, 0, 0, 0,
		224, -704, 0, 0, 0,
		256, -624, 0, 0, 0,
		416, -480, 305, 416, -440,
		272, -224, 0, 0, 0,
		-304, 368, 0, 0, 0
	};
	const CW_BLOCK_X = 416; const CW_BLOCK_Y = -960;     // the block in the south gate (id's sector 161), own
	const CW_WALK = 1; const CW_USE = 2; const CW_WAIT = 3; const CW_YARD = 4; const CW_TO152 = 5; const CW_THROUGH = 6; const CW_END = 7;
	int cwLeg, cwPhase, cwAt, cwStart, cwYardAt, cwJumps, cwCrossedAt;
	double cwLength, cwYardLength, cwMaxStep, cwOpen0, cwFloor0;
	Vector2 cwLast;
	bool cwDone, cwCrossed, cwUsed, cwWaitShown;
	Line cwLine;
	string cwDoors, cwText;
	static const string KEYNAMES[] = { "RedSkull", "YellowSkull", "BlueSkull", "RedCard", "YellowCard", "BlueCard" };

	Vector2 CwPoint(int k) { return (TX + CWALK[k * 5], TY + CWALK[k * 5 + 1]); }
	int CwUse(int k) { return CWALK[k * 5 + 2]; }
	Vector2 CwMid(int k) { return (TX + CWALK[k * 5 + 3], TY + CWALK[k * 5 + 4]); }
	// the keys he holds (any Key, by name)
	int KeysHeld(Actor mo, out string names)
	{
		int n = 0;
		names = "";
		for (Inventory it = mo.Inv; it; it = it.Inv)
			if (it is "Key" && it.Amount > 0) { n += it.Amount; names = names .. " " .. it.GetClassName(); }
		if (names == "") names = " none";
		return n;
	}
	// a line's lock as GZDoom has it: Door_LockedRaise's argument, else the line's locknumber
	int LockOf(Line l) { return l.special == 13 ? l.args[3] : l.locknumber; }
	string LineText(Line l)
	{
		if (!l) return "no line";
		Sector f = l.frontsector, b = l.backsector;
		Vector2 m = (l.v1.p + l.v2.p) / 2;
		return String.Format("line %d (middle (%.0f,%.0f), id's own (%.0f,%.0f)) special %d args (%d,%d,%d,%d,%d) lock %d (locknumber %d); front sector %d %.0f..%.0f, back %d %.0f..%.0f",
			l.Index(), m.x, m.y, m.x - TX, m.y - TY, l.special, l.args[0], l.args[1], l.args[2], l.args[3], l.args[4], LockOf(l), l.locknumber,
			f ? f.Index() : -1, f ? FZ(f) : 0, f ? CZ(f) : 0, b ? b.Index() : -1, b ? FZ(b) : 0, b ? CZ(b) : 0);
	}
	// the level's line whose middle is at m
	Line LineAt(Vector2 m)
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (((l.v1.p + l.v2.p) / 2 - m).Length() < 1) return l;
		}
		return null;
	}
	// the line he faces (within 128, at his middle's height)
	Line Faced(Actor mo)
	{
		FLineTraceData d;
		mo.LineTrace(mo.angle, 128, 0, TRF_THRUACTORS, mo.height / 2, data: d);
		return d.HitType == TRACE_HitWall ? d.HitLine : null;
	}
	string Before(Actor mo)
	{
		Sector s = mo.CurSector;
		return String.Format("%s, id's own (%.0f,%.0f); his sector's floor %.0f ceiling %.0f; he faces %s", Where(mo), mo.pos.x - TX, mo.pos.y - TY,
			s.floorplane.ZatPoint(mo.pos.xy), s.ceilingplane.ZatPoint(mo.pos.xy), LineText(Faced(mo)));
	}
	// walking at a point: forward while it is further than he would coast, then coasting; there when within 12
	bool Steer(Actor mo, Vector2 p)
	{
		Vector2 d = p - mo.pos.xy;
		if (d.Length() < 12) { Keys(); return true; }
		mo.angle = VectorAngle(d.x, d.y);
		Keys(d.Length() > mo.vel.xy.Length() * 10 ? WALKKEY : 0);
		return false;
	}
	// every tic: how far he moved; more than 40 (or into another piece) is a jump, but the one through the doorway
	void Track(Actor mo)
	{
		Vector2 p = mo.pos.xy;
		double d = (p - cwLast).Length();
		int pc = PieceOf(mo);
		if (cwPhase == CW_THROUGH && !cwCrossed && pc == 4 && d > 40)
		{
			cwCrossed = true;
			cwCrossedAt = tic;
			Info(String.Format("tic %d: through the doorway, from (%.1f,%.1f) to %s", tic, cwLast.x, cwLast.y, Where(mo)));
		}
		else if (d > 40 || (pc != 6 && !cwCrossed && cwPhase != CW_THROUGH))
		{
			cwJumps++;
			Info(String.Format("tic %d: a JUMP of %.1f from (%.1f,%.1f) to %s", tic, d, cwLast.x, cwLast.y, Where(mo)));
		}
		else
		{
			cwLength += d;
			cwMaxStep = max(cwMaxStep, d);
		}
		cwLast = p;
	}
	void CwEnd(Actor mo)
	{
		string names;
		int n = KeysHeld(mo, names);
		Check("noKeyInHandAtTheEnd", n == 0, "keys held:" .. names);
		Info(String.Format("the walk: %.0f walked in %d tics (the alcove to the courtyard: %.0f in %d tics), the longest step in a tic %.1f, jumps %d; lines used:%s",
			cwLength, tic - cwStart, cwYardLength, cwYardAt - cwStart, cwMaxStep, cwJumps, cwDoors));
		Console.Printf("AJARTEST citadelWalkDone=1 checks=%d failed=%d", checks, fails);
		cwDone = true;
		cwPhase = CW_END;
		Keys();
	}
	void CitadelWalk(Actor mo)
	{
		if (cwPhase == CW_END) return;
		if (tic == 2)
		{
			string names;
			int had = KeysHeld(mo, names);
			for (int k = 0; k < KEYNAMES.Size(); k++) { class<Inventory> cls = KEYNAMES[k]; if (cls) mo.TakeInventory(cls, 999); }
			Array<class<Inventory> > others;
			for (Inventory it = mo.Inv; it; it = it.Inv) if (it is "Key") others.Push(it.GetClass());
			for (int k = 0; k < others.Size(); k++) mo.TakeInventory(others[k], 999);
			string left;
			int n = KeysHeld(mo, left);
			Check("noKeyInHandAtTheStart", n == 0, String.Format("held at the load %d (%s), taken; held now:%s", had, names, left));
			Info(String.Format("the monsters are taken out (the walk is about the way, not the fight): %d left alive; god mode, no target", Alive("Actor")));
			cwFloor0 = FloorAt((TX + CW_BLOCK_X, TY + CW_BLOCK_Y));
			Check("theSouthGatesBlockStandsAtTheStart", abs(cwFloor0 - 80) < 0.5, String.Format("the block's floor %.0f (the gate's 16)", cwFloor0));
			Vector2 p = CwPoint(0);
			Pose(mo, p.x, p.y, 90);
			Info(String.Format("put once, in the alcove's mouth: %s; the third doorway's far end (253) %.0f behind him", Where(mo), (mo.pos.xy - Mouth(WAY3OUT)).Length()));
			cwLast = mo.pos.xy;
			cwStart = tic;
			cwLeg = 1;
			cwPhase = CW_WALK;
			cwAt = tic;
			return;
		}
		if (tic < 2) return;
		Track(mo);
		int legs = CWALK.Size() / 5;
		if (cwPhase == CW_WALK)
		{
			Vector2 p = CwPoint(cwLeg);
			double far = (CwPoint(cwLeg) - CwPoint(cwLeg - 1)).Length();
			if (Steer(mo, p))
			{
				if (CwUse(cwLeg)) { cwPhase = CW_USE; cwAt = tic; cwLine = null; cwWaitShown = false; }
				else if (cwLeg == legs - 1) { cwPhase = CW_YARD; cwAt = tic; }
				else { cwLeg++; cwAt = tic; }
			}
			else if (tic - cwAt > far / 3 + 105)
			{
				Keys();
				Check(String.Format("leg%dArrives", cwLeg), false, String.Format("to (%.0f,%.0f), id's own (%d,%d), in %d tics: %s", p.x, p.y, CWALK[cwLeg * 5], CWALK[cwLeg * 5 + 1], tic - cwAt, Before(mo)));
				CwEnd(mo);
			}
			return;
		}
		if (cwPhase == CW_USE)
		{
			// facing the line's middle, a real USE
			Vector2 m = CwMid(cwLeg);
			mo.angle = VectorAngle(m.x - mo.pos.x, m.y - mo.pos.y);
			if (!cwLine) cwLine = LineAt(m);
			// a door still open (opened from its other face: Doom's door waits 150 tics) is waited for until it is shut,
			// then used (USE on a door that waits open would shut it)
			if (CwUse(cwLeg) > 0 && cwLine && cwLine.backsector && Opening(cwLine.backsector) > 0 && tic - cwAt < 250)
			{
				if (!cwWaitShown) Info(String.Format("tic %d: door %d still open %.0f (opened from its other face): he waits until it is shut", tic, CwUse(cwLeg), Opening(cwLine.backsector)));
				cwWaitShown = true;
				return;
			}
			if (!cwLine || Faced(mo) != cwLine)
			{
				Check(String.Format("line%dFaced", abs(CwUse(cwLeg))), false, String.Format("wanted id's line %d at (%.0f,%.0f), %s: %s", abs(CwUse(cwLeg)), m.x, m.y, LineText(cwLine), Before(mo)));
				CwEnd(mo);
				return;
			}
			cwText = LineText(cwLine);
			cwOpen0 = Opening(cwLine.backsector);
			cwFloor0 = FloorAt((TX + CW_BLOCK_X, TY + CW_BLOCK_Y));
			cwUsed = false;
			PressUse(mo);
			cwUsed = lineUsed == cwLine && lineUsedAt == tic;
			cwDoors = cwDoors .. String.Format(" %s %d (level line %d) at tic %d;", CwUse(cwLeg) > 0 ? "door" : "switch", abs(CwUse(cwLeg)), cwLine.Index(), tic);
			cwPhase = CW_WAIT;
			cwAt = tic;
			return;
		}
		if (cwPhase == CW_WAIT)
		{
			string held;
			int n = KeysHeld(mo, held);
			int id = CwUse(cwLeg);
			if (id > 0)
			{
				// id's door: wait until it is up (to the lowest ceiling round it less 4, as Doom opens it)
				Sector ds = cwLine.backsector;
				double top = AjarDoomLab.OpenTop(ds);
				if (CZ(ds) < top - 1 && tic - cwAt < 105) return;
				Check(String.Format("door%dOpensWithNoKey", id), Opening(ds) >= 56 && cwOpen0 < 56 && n == 0 && cwUsed,
					String.Format("shut %.0f, open %.0f in %d tics (up to %.0f); used by his USE %d; keys held:%s; %s", cwOpen0, Opening(ds), tic - cwAt, top - FZ(ds), cwUsed, held, cwText));
			}
			else
			{
				// id's switch: the block in the south gate goes down to the gate's floor
				double z = FloorAt((TX + CW_BLOCK_X, TY + CW_BLOCK_Y));
				if (z > 16.5 && tic - cwAt < 105) return;
				Check(String.Format("switch%dLowersTheSouthGatesBlockWithNoKey", -id), z < 16.5 && cwFloor0 > 79.5 && n == 0 && cwUsed,
					String.Format("the block's floor %.0f -> %.0f in %d tics; used by his USE %d; keys held:%s; %s (before the USE)", cwFloor0, z, tic - cwAt, cwUsed, held, cwText));
			}
			if (cwLeg == legs - 1) cwPhase = CW_YARD;
			else { cwLeg++; cwPhase = CW_WALK; }
			cwAt = tic;
			return;
		}
		if (cwPhase == CW_YARD)
		{
			Vector2 o = mo.pos.xy - (TX, TY);
			cwYardAt = tic;
			cwYardLength = cwLength;
			Check("inTheCourtyard", PieceOf(mo) == 6 && o.x > -368 && o.x < 1248 && o.y > -424 && o.y < 1024 && abs(mo.pos.z - 72) < 0.5 && abs(FZ(mo.CurSector) - 72) < 0.5,
				Before(mo));
			Check("walkedEveryStep", cwJumps == 0 && cwMaxStep <= 40, String.Format("%.0f walked in %d tics, the longest step in a tic %.1f, jumps %d", cwLength, tic - cwStart, cwMaxStep, cwJumps));
			Vector2 f = Off(WAY2IN, 32), m = Mouth(WAY2IN);
			Info(String.Format("the second doorway (152): its mouth (%.0f,%.0f), %.0f wide, %.0f from him; on to 32 in front of it (%.0f,%.0f)", m.x, m.y, L(WAY2IN).delta.Length(),
				(mo.pos.xy - Mouth(WAY2IN)).Length(), f.x, f.y));
			cwPhase = CW_TO152;
			cwAt = tic;
			return;
		}
		if (cwPhase == CW_TO152)
		{
			bool there = Steer(mo, Off(WAY2IN, 32));
			if (!there && tic - cwAt < 140) return;
			Check("atTheSecondDoorway", there && (mo.pos.xy - Mouth(WAY2IN)).Length() < 64 && PieceOf(mo) == 6, String.Format("%.1f from 152's mouth; %s", (mo.pos.xy - Mouth(WAY2IN)).Length(), Where(mo)));
			cwPhase = CW_THROUGH;
			cwAt = tic;
			return;
		}
		if (cwPhase == CW_THROUGH)
		{
			// (past the doorway he faces the way he came out, and walks on)
			if (!cwCrossed) mo.angle = InAngle(WAY2IN) + 180;
			Keys(WALKKEY);
			if (!(cwCrossed && tic - cwCrossedAt >= 10) && tic - cwAt < 70) return;
			Keys();
			Check("throughTheSecondDoorwayIntoTheArena", cwCrossed && PieceOf(mo) == 4 && Near(mo, WAY2OUT, 260) && cwJumps == 0, OutAt(mo, WAY2OUT) .. String.Format("; jumps but the doorway's %d", cwJumps));
			CwEnd(mo);
		}
	}
}
