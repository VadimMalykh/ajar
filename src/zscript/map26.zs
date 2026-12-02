// MAP26 "Any Door Will Do" (PLAN.md, "MAP26 "Any Door Will Do": the first version, as decided" and "... the first
// playable version"; tools/map_anydoor.py builds it into build/ajar-classic.pk3 from the player's own doom2.wad,
// tools/puzzle26.py is its model). Underhalls (A, piece 3, moved by (624, -400)), Tricks and Traps' room of eight doors
// and its cyberdemon's room (H and K, piece 1, as it is), The Crusher (C, piece 2, moved by (4600, 1500)) and Dead
// Simple (D, piece 4, moved by (8000, 2000)), joined by Ajar's own corridors (J1, J2) and rooms. Nothing of id's is
// here: coordinates of the joined level and ids given by map_anydoor.py.
//   MAP=MAP26 ./run.sh                       (by hand)
//   MAP=MAP26 MODE=n tools/smoke.sh          (the tests, Map26Test below)
//
// The level's own code (Map26):
// - The crusher's switch (The Crusher's line 587, marked user_crushswitch): used the first time it starts the crusher
//   (its own special) and raises the river (tag 20090) 56, to the hall's and the pen's floor: the pen is open. Used
//   again it stops the crusher (Ceiling_CrushStop); again, it starts it; and so on. (id's stop line, 303, is off.)
// - The yellow card taken (in C, at the pen's back): the hub's wave (things 2601 on, waiting in a shut room of
//   Ajar's) comes into the hub, each with Doom's teleport fog.
// - The first step into Dead Simple's piece (the arena): the last fight's flag (classic.zs: the level's own music,
//   Paradox Engine, everywhere from then on).
// The doors' rules for MAP26 alone (AjarSense, enemies.zs: Wide, DoomEyes, LeadsToMonsters) are there.

class Map26 : EventHandler
{
	const CRUSH_TAG = 20013;         // the crusher's box (The Crusher's tag 13, piece 2)
	const RIVER_TAG = 20090;         // the river (given tag 90 by map_anydoor.py)
	const RIVER_RISE = 56;
	const TID_WAVE = 2601;
	const WAVE_N = 8;
	const OWN_MUSIC = "AJM_ENGN";    // the level's own music (Paradox Engine): Ajar's places and the last fight
	static const double WAVEX[] = { 1872, 2160, 1872, 2160, 2016, 2016, 1840, 2192 };
	static const double WAVEY[] = { 2448, 2448, 2736, 2736, 2416, 2768, 2592, 2592 };
	Line crushSwitch;
	int presses;
	bool leadOff;                    // AjarSense.LeadsToMonsters off (set by the test only, MODE=4)
	bool riverUp, waveIn, lastFightSet;
	int waveAt, lastFightAt;

	static Map26 Get() { return Map26(EventHandler.Find("Map26")); }

	override void WorldLoaded(WorldEvent e)
	{
		for (int i = 0; i < level.lines.Size(); i++)
			if (level.lines[i].GetUDMFInt('user_crushswitch')) crushSwitch = level.lines[i];
		// The music at the start is MAPINFO's, which the engine starts before any script runs: Underhalls' (the level
		// starts there), so that no change of music is heard at the start. The level's own is named here (OWN_MUSIC)
		// and given to classic.zs in place of MAPINFO's.
		let c = AjarClassic.Get();
		if (c)
		{
			c.ownMusic = OWN_MUSIC;
			if (c.playing == "") c.playing = level.Music;
		}
	}

	// (WorldLinePreActivated: a Doom crusher already running takes no second Ceiling_CrushAndRaise, and a line whose
	// special fails sends no WorldLineActivated; a stopped one, in stasis, is started again by its own special)
	override void WorldLinePreActivated(WorldEvent e)
	{
		if (!crushSwitch || e.ActivatedLine != crushSwitch || e.ActivationType != SPAC_Use) return;
		presses++;
		if (presses == 1)
		{
			riverUp = true;
			level.ExecuteSpecial(23 /* Floor_RaiseByValue */, null, null, false, RIVER_TAG, 8, RIVER_RISE);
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
			Wave();
		}
	}

	// the wave into the hub: each to the first of its places with room
	void Wave()
	{
		for (int n = 0; n < WAVE_N; n++)
		{
			let it = level.CreateActorIterator(TID_WAVE + n);
			Actor a = it.Next();
			if (!a || a.health <= 0) continue;
			Vector3 was = a.pos;
			for (int k = 0; k < WAVE_N; k++)
			{
				int s = (n + k) % WAVE_N;
				Vector2 p = (WAVEX[s], WAVEY[s]);
				double z = level.PointInSector(p).floorplane.ZatPoint(p);
				a.SetOrigin((p, z), false);
				if (a.TestMobjLocation())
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
//   1 the way through, start to the way out, with its fights played: behind the trap with GREEN, the crusher's fight,
//     the cyberdemon's fight through YELLOW, the locks, 666 and 667, BLUE in the brass frame (levelExited);
//   2 every gate of the hub walked both ways with each of the four doors;
//   3 a mancubus and an arachnotron (and the cyberdemon) through a gate and an arena frame, pushed and led;
//   4 the cyberdemon and a group through YELLOW: does the fight go on across the door, by Doom's rules alone and with
//     MAP26's (LeadsToMonsters);
//   5 the never-woken rule (DoomEyes);
//   6 the music by place (Underhalls' from the load), the last fight's flag;
//   9 views (tools/smoke_MAP26_9.cfg: a screenshot at 50 + 70 n).
class Map26Test : EightTest
{
	const AX = 624; const AY = -400;          // Underhalls' offset
	const CX2 = 4600; const CY2 = 1500;       // The Crusher's
	const DX = 8000; const DY = 2000;         // Dead Simple's
	const FA = 101; const FC1 = 102; const FC2 = 103; const FDN = 104; const FDYN = 105; const FDYS = 106;
	const BRASS = 190; const WAYIN = 151; const WAYOUT = 251;
	const TAG_J1DOOR = 6001; const TAG_BLUEDOOR = 6002;
	const TAG_TRAP = 30001; const TAG_CRUSH = 20013; const TAG_RIVER = 20090;

	static const int ids[] = { 101, 102, 103, 104, 105, 106, 190, 201, 202, 203, 204, 151, 251 };
	bool Testing26() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "MAP26"; }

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
		Console.Printf("AJARTEST info the level ends at tic %d (next %s)", tic, e.NextMap);
		Console.Printf("AJARTEST map26Done=1 checks=%d failed=%d", checks, fails);
		// MAP26's next is MAP26: the tests are not to start again
		CVar.FindCVar("ajar_autotest").SetInt(0);
	}

	Map26 lv;
	double FloorOf(int tag) { Sector s = Tagged(tag); return s ? FZ(s) : -99999; }
	void Kill(Actor a, Actor by = null) { if (a && a.health > 0) a.DamageMobj(by, by, a.health + 1000, 'None', DMG_FORCED); }
	int Alive(class<Actor> cls, int piece = -1)
	{
		int n = 0;
		let it = ThinkerIterator.Create(cls);
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && (piece < 0 || PieceOf(a) == piece)) n++;
		return n;
	}
	void KillAll(class<Actor> cls, int piece = -1, Actor by = null)
	{
		let it = ThinkerIterator.Create(cls);
		Actor a;
		Array<Actor> list;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && (piece < 0 || PieceOf(a) == piece)) list.Push(a);
		for (int i = 0; i < list.Size(); i++) Kill(list[i], by);
	}
	void Remove(Actor a) { if (a) { a.ClearCounters(); a.Destroy(); } }
	// the closet's imps (MAP02's things 25.., in the closet 68: x 1360..1608, y 904..984 of its own)
	bool InCloset(Actor a) { return a.pos.x > AX + 1360 && a.pos.x < AX + 1608 && a.pos.y > AY + 904 && a.pos.y < AY + 984; }
	Actor cyber;
	Array<Actor> horde, closet, mancubi, arachs, wave;
	void Census(bool keepFights)
	{
		horde.Clear(); closet.Clear(); mancubi.Clear(); arachs.Clear(); wave.Clear(); cyber = null;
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
			else if (PieceOf(a) == 2) horde.Push(a);
			else if (PieceOf(a) == 3 && InCloset(a)) closet.Push(a);
			else gone.Push(a);
		}
		if (keepFights) for (int i = 0; i < gone.Size(); i++) Remove(gone[i]);
	}
	string Count() { return String.Format("horde %d, closet %d, cyber %d, mancubi %d, arachnotrons %d, wave %d", horde.Size(), closet.Size(), cyber != null, mancubi.Size(), arachs.Size(), wave.Size()); }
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
			}
			mo.player.cheats |= CF_GODMODE;
			if (mode != 1 && mode != 5) mo.player.cheats |= CF_NOTARGET;
			Census(false);
			Info(String.Format("MAP26: %d monsters in the level (%s); doors red %d blue %d green %d yellow %d; start %s; %s", level.total_monsters, Count(),
				red != null, blue != null, green != null, yellow != null, Where(mo), Music()));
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
			if (mode == 1 || mode == 4 || mode == 5) Census(true);
			else if (mode != 9) ClearMonsters();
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
		else if (mode == 9) Views26(mo);
		Drive(mo);
		if (mode != 1 && mode != 9 && tic == cur + 2) Console.Printf("AJARTEST map26Done=1 checks=%d failed=%d", checks, fails);
	}

	// === MODE=1: the way through ================================================================================
	int crushedN, cameN, intoBoxN, crusherFrom, firstHit, goAt, inBoxAt;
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
		// 1 A: the start, empty hands; the red door refuses without the red card
		if (At())
		{
			Check("startsInUnderhalls", PieceOf(mo) == 3 && !h.carried && !mo.CountInv("RedCard"), Where(mo));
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
			if (PieceOf(mo) == 3 && -Past(FGREEN, mo.pos.xy) >= 40 && fwd) { Keys(); mo.vel = (0, 0, 0); }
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
		if (Seg(30)) {}
		if (At()) { Pose(mo, 2228, 2364, 315); }
		if (At()) PressUse(mo);
		if (Seg(40) && tt == 39) Check("blueDoorRefusesWithoutTheBlue", Opening(Tagged(TAG_BLUEDOOR)) < 1 && GateOpen(SE) > 56, String.Format("the blue door %.0f open; SE %.0f; %s", Opening(Tagged(TAG_BLUEDOOR)), GateOpen(SE), Where(mo)));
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
		if (Seg(30) && tt == 29) Check("blueCardBehindTheCyberdemon", mo.CountInv("BlueCard") > 0, Where(mo));
		if (At()) { PoseAt(mo, FYELLOW, 80); Keys(WALKKEY); }
		if (Seg(50) && tt == 49) { Keys(); Check("backThroughYellow", CameOut(mo, FC1, 2), OutAt(mo, FC1)); }
		if (At()) { TakeDown(yellow); Info("YELLOW taken down: " .. Where(cyber)); }
		// 10 NW (the yellow card), BLUE; SE, the blue door, J2, the doorway into the arena
		if (At()) PoseAt(mo, NW, 48);
		if (At()) PressUse(mo);
		if (Seg(40) && tt == 39) Check("nwOpensWithTheYellowCard", GateOpen(NW) > 56, String.Format("%.0f open", GateOpen(NW)));
		// (USE at a gate with a door in hand hangs it there: SE is opened first, with empty hands)
		if (At()) PoseAt(mo, SE, 48);
		if (At()) PressUse(mo);
		if (Seg(30)) {}
		if (At()) { Pose(mo, 1760, 2830, 315); blue.Used(mo); if (h.carried != blue) { h.carried = blue; blue.carried = true; blue.Hide(); Info("BLUE: taken by script"); } }
		if (At()) Check("blueTaken", h.carried == blue, Where(mo));
		if (At()) Pose(mo, 2228, 2364, 315);
		if (At()) PressUse(mo);
		if (Seg(40) && tt == 39) Check("blueDoorOpensWithTheBlueCard", Opening(Tagged(TAG_BLUEDOOR)) > 56, String.Format("%.0f open", Opening(Tagged(TAG_BLUEDOOR))));
		if (At()) WalkTo(2360, 2240);
		if (Seg(50)) {}
		if (At()) WalkTo(2560, 2048);
		if (Seg(60) && tt == 59) Info("in J2: " .. Where(mo));
		if (At()) Into(mo, WAYIN, 60);
		if (Seg(30) && tt == 29) { Keys(); Check("throughTheDoorwayIntoTheArena", CameOut(mo, WAYOUT, 4), OutAt(mo, WAYOUT)); }
		if (At()) Check("lastFightOnTheFirstStep", c.lastFight && lv.lastFightSet && c.playing == "AJM_ENGN", Music());
		// 11 666 and 667, as id made them, on the whole level's mancubi and arachnotrons
		if (At()) { Info(String.Format("666's floors before: %.0f", FloorOf(666))); for (int k = 0; k < mancubi.Size(); k++) Kill(mancubi[k], mo); }
		if (Seg(140) && tt == 139) Check("mancubiDead666", FloorOf(666) < 100, String.Format("a 666 sector's floor %.0f", FloorOf(666)));
		if (At()) { Info(String.Format("the stair's first step before: %.0f", FloorOf(667))); for (int k = 0; k < arachs.Size(); k++) Kill(arachs[k], mo); }
		if (Seg(140) && tt == 139) Check("arachnotronsDead667", FloorOf(667) > 23.9, String.Format("the first step %.1f", FloorOf(667)));
		// 12 up the stair; BLUE in the brass frame; through it: the level ends
		if (At()) { Pose(mo, DX - 656, DY - 330, 90); WalkTo(DX - 656, DY - 236); }
		if (Seg(40) && tt == 39) Check("upTheStair", abs(mo.pos.z - 40) < 0.1, Where(mo));
		if (At()) PoseAt(mo, BRASS, 48);
		if (At()) PressUse(mo);
		if (At()) Check("blueInTheBrassFrame", blue.frame && blue.frame.args[0] == BRASS && h.wayOutBuilt, h.said);
		if (At()) Into(mo, BRASS, 48);
		if (Seg(60) && tt == 59) Check("levelNotEnded", false, Where(mo));
	}
	const RUNKEY = 0x3200;
	const CZFLOOR = -512;            // The Crusher's hall floor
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
	static const string dnames[] = { "red", "blue", "green", "yellow" };
	void EveryGate(Actor mo)
	{
		if (At()) { mo.GiveInventory("RedCard", 1); mo.GiveInventory("YellowCard", 1); }
		for (int k = 0; k < 2; k++)
		{
			int id = k ? NW : W;
			if (At()) PoseAt(mo, id, 48);
			if (At()) PressUse(mo);
			if (Seg(40) && tt == 39) Info(String.Format("%s opened with its key: %.0f open", names[id - N], GateOpen(id)));
		}
		for (int ci = 0; ci < 4; ci++)
		{
			AjarDoor d = ci == 0 ? red : ci == 1 ? blue : ci == 2 ? green : yellow;
			int far = 201 + ci;
			int piece = ci == 0 ? 2 : ci == 1 ? 0 : ci == 2 ? 3 : 1;
			for (int k = 0; k < 8; k++)
			{
				int id = N + k;
				if (At()) HangIn(d, id, mo);
				if (Seg(25)) {}
				if (At()) Into(mo, id);
				if (Seg(30) && tt == 29) { Keys(); Check(dnames[ci] .. names[k] .. "Through", CameOut(mo, far, piece), OutAt(mo, far)); }
				if (At()) Into(mo, far, 60);
				if (Seg(40) && tt == 39) { Keys(); Check(dnames[ci] .. names[k] .. "Back", CameOut(mo, id, 1), OutAt(mo, id)); }
			}
			if (At()) TakeDown(d);
		}
		// a hung gate from behind (its alcove's side): a plain Doom door, held open while the door hangs (puzzle26.py)
		if (At()) { HangIn(red, S, mo); Pose(mo, 2016, 2230, 90); WalkTo(2016, 2480); }
		if (Seg(90) && tt == 89) Check("sFromBehindIntoTheHub", PieceOf(mo) == 1 && mo.pos.y > 2400 && h.carried == null, Where(mo));
		if (At()) { TakeDown(red); HangIn(red, SE, mo); Pose(mo, 2250, 2350, 135); WalkTo(2120, 2480); }
		if (Seg(90) && tt == 89) Check("seFromBehindIntoTheHub", PieceOf(mo) == 1 && mo.pos.y > 2420 && mo.pos.x < 2200, Where(mo));
		if (At()) TakeDown(red);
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
		// Underhalls' from the load (MAPINFO's music), the level's own named by map26.zs: no change at the start
		if (At()) Check("underhallsFromTheLoad", level.Music ~== "D_STALKS" && c.playing == "D_STALKS" && c.ownMusic == "AJM_ENGN" && c.musicChanges == 0
			&& (musplaying.name == "" || musplaying.name ~== "D_STALKS"), String.Format("mapinfo %s, own %s, playing %s; %s", level.Music, c.ownMusic, musplaying.name, Music()));
		if (Seg(72) && tt == 71) Check("noChangeAtTheStart", c.playing == "D_STALKS" && c.musicChanges == 0, Music());
		if (At()) Pose(mo, 2016, 1900, 90);
		WaitMusic("j1", "D_STALKS", "AJM_ENGN", mo);
		if (At()) Pose(mo, 2016, 2592, 0);
		WaitMusic("hub", "AJM_ENGN", "D_DDTBLU", mo);
		if (At()) Pose(mo, 1600, 2016, 0);
		if (Seg(80) && tt == 79) Check("kIsTheHubsMap", c.playing == "D_DDTBLU" && PieceOf(mo) == 1, Music());
		if (At()) Pose(mo, CX2 + 300, CY2 + 700, 0);
		WaitMusic("crusher", "D_DDTBLU", "D_THE_DA", mo);
		if (At()) Pose(mo, 2900, 2700, 0);
		WaitMusic("bluesRoom", "D_THE_DA", "AJM_ENGN", mo);
		if (At()) Pose(mo, 2016, 2592, 0);
		WaitMusic("hubAgain", "AJM_ENGN", "D_DDTBLU", mo);
		if (At()) Check("noLastFightYet", !c.lastFight, Music());
		if (At()) Pose(mo, DX - 300, DY - 200, 0);
		if (Seg(2) && tt == 1) Check("lastFightOnTheFirstStepIntoTheArena", c.lastFight && c.playing == "AJM_ENGN", Music());
		if (At()) Pose(mo, CX2 + 300, CY2 + 700, 0);
		if (Seg(100) && tt == 99) Check("lastFightOwnMusicInDoomsRooms", c.playing == "AJM_ENGN" && PieceOf(mo) == 2, Music());
		if (At()) Pose(mo, AX + 1100, AY + 1800, 0);
		if (Seg(100) && tt == 99) Check("lastFightOwnMusicInUnderhalls", c.playing == "AJM_ENGN" && PieceOf(mo) == 3, Music());
	}

	// === MODE=9: views ==========================================================================================
	void Views26(Actor mo)
	{
		View(mo, 0, AX + 1104, AY + 1950, 270, "A: Underhalls' start, looking south over the steps into the entry hall");
		View(mo, 1, AX + 720, AY + 1700, 90, "A: the entry hall's north side: frame 101, empty (GREEN leans to its right, out of the picture)");
		View(mo, 2, 2016, 1448, 90, "A: the red door, Ajar's, in the entry hall's north-east wall");
		if (tic == 20 + 70 * 3 - 5) HangIn(green, FA, mo);
		View(mo, 3, AX + 720, AY + 1720, 90, "A: GREEN hung in frame 101: the closet's bay through it");
		View(mo, 4, AX + 1676, AY + 980, 192, "A: from the closet's bay at GREEN's far side: the imps' backs");
		if (tic == 20 + 70 * 5 - 5) TakeDown(green);
		View(mo, 5, 2016, 1900, 90, "J1: the room, looking north to the corridor and the S door");
		View(mo, 6, 2016, 2420, 90, "H: the hub from its south side, looking north: N, the sky square, NE and NW");
		if (tic == 20 + 70 * 7 - 40) { PoseAt(mo, N, 48); PressUse(mo); }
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
		View(mo, 15, 2240, 2380, 315, "H: SE's alcove and the blue door");
		View(mo, 16, 2400, 2000, 0, "J2: the room and the doorway into the arena (east wall)");
		View(mo, 17, DX - 380, DY - 176, 180, "D: the block from the east: the doorway J2 comes out of");
		View(mo, 18, DX - 608, DY + 160, 270, "D: the block from the north: frame 104, toward the mancubi's platforms");
		View(mo, 19, DX - 656, DY - 420, 90, "D: the block from the south: the stair (667) and the brass frame at its top");
		View(mo, 20, DX - 640, DY + 600, 90, "D: the yard's north wall, frame 105 (behind the 666 walls)");
		View(mo, 21, 2960, 2728, 180, "BLUE's room: its far side");
		View(mo, 22, 2016, 2200, 270, "J1 from the hub's S door, looking south");
		if (tic == 20 + 70 * 23 + 30) Console.Printf("AJARTEST map26Done=1 checks=%d failed=%d", checks, fails);
	}
}
