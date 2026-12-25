// MAP25's second half, AFTER (PLAN.md, "MAP25: the second half in after, the version as decided", "... (built
// 2026-12-03)" and "MAP25: the machine is the way AFTER, in one step"; tools/map_opendoor_after.py,
// map_opendoor_machine.py; then.zs MachineFrame; tools/puzzle25.py: the model). AFTER is NOW - (6144, 0) (AX): the
// machine hall AFTER x -5504..-4480, the machine's frame AFTER (210) at NOW's (MX, 1728) + AX: the clocked door hung
// THEN in 170 has its other leaf there. The red skull's Doom door AFTER across the neck (ledger25.zs NECK_*). The fire
// doors AFTER: a third leaf each (leak.zs leafAfter), found by their cause's tid.
//   MODE=1 after the experiment (WayThrough: AfterHalf): steps 6 and 7 AFTER, to the level's end
//  15 the law AFTER: each fire door of the spine and each wing's, shut and open THEN, as AFTER shows it; D9 open, D1 a
//     door; the cover over the brass frame AFTER with DN; the machine's leaf AFTER there exactly while the clocked
//     door hangs in 170 THEN, gone when it comes down, there again when it is hung again; the neck's Doom door from
//     Entryway's side opens without the key and stays open
//  16 what cannot be done AFTER: the clocked door refused at 161, BLUE refused at the covered brass frame AFTER and at
//     the machine's frame AFTER, no frame in H AFTER; runs at the breach's rubble and at each heap; what
//     chases him to the machine AFTER comes THEN after him
//  17 the horde (no stilling): D2..D8 shut THEN, a shot at the vestibule's steps AFTER: only H's and the source's wake;
//     the doors as the first half leaves them, a shot: how many of the spine's are awake within 10 s (at least 100)
//  18 the return: RED hung AFTER in 161 to H AFTER, GREEN hung AFTER in 164 to the hall AFTER; then a door left
//     hanging, AFTER (OldAfter: then.zs OldHangAfter), and a save AFTER loaded (smoke_MAP25_18.cfg)
//  19 the views AFTER alone (tools/smoke_MAP25_19.cfg, EXTRA=-nomonsters as the tour; in the tour, MODE=5, after the machine hall's: AfterViews,
//     shot by tools/smoke_MAP25_5f.cfg, which _5e.cfg runs at its end)
//  20 AFTER's music (D_ADRIAN), the wind under the sky AFTER and the machine's hum, kept over a save and a load; the
//     words the first time AFTER; what was killed NOW as old remains AFTER (SoundAfter, at the end;
//     tools/smoke_MAP25_20.cfg; build/ajar-classic.pk3)

extend class OpenDoorTest
{
	const AX = -6144;                  // AFTER = NOW + (AX, 0)
	const BRASS_AFTER = 177;           // the brass frame AFTER (map_opendoor.BRASS_AFTER)
	const COVER_X = 480; const COVER_Y = 2144;      // the cover over the brass frame (NOW; AFTER + AX)

	bool InAfter(Actor mo) { return th.when.TimeOf(mo.pos.xy) == AjarThen.T_AFTER; }
	string WhereA(Actor mo) { return String.Format("(%.1f,%.1f,%.1f) angle %.1f %s", mo.pos.x, mo.pos.y, mo.pos.z, mo.angle, AjarMapCount.Name(th.when.TimeOf(mo.pos.xy))); }
	// fire door k (AjarLeakHandler.fdCause) is a leaf AFTER (it joins no regions: not a fault)
	bool FdAfter(int k) { for (int j = 0; j < lk.leaf.Size(); j++) if (lk.leafKind[j] == 0 && lk.leafOf[j] == k) return lk.leafAfter[j]; return false; }
	// a fire door's leaf AFTER, by its cause's tid
	Sector AfterLeaf(int tid)
	{
		for (int k = 0; k < lk.leaf.Size(); k++)
			if (lk.leafKind[k] == 0 && lk.leafAfter[k] && lk.fdCause[lk.leafOf[k]] && lk.fdCause[lk.leafOf[k]].tid == tid) return lk.leaf[k];
		return null;
	}
	double AfterLeafHigh(int tid)
	{
		Sector s = AfterLeaf(tid);
		return s ? s.ceilingplane.ZatPoint(s.centerspot) - s.floorplane.ZatPoint(s.centerspot) : -1;
	}
	bool AfterLeafUse(int tid)
	{
		Sector s = AfterLeaf(tid);
		if (!s) return false;
		for (int i = 0; i < s.lines.Size(); i++) if (s.lines[i].special && (s.lines[i].activation & SPAC_Use)) return true;
		return false;
	}
	bool AfterLeafMonsterUse(int tid)
	{
		Sector s = AfterLeaf(tid);
		if (!s) return false;
		for (int i = 0; i < s.lines.Size(); i++) if (s.lines[i].activation & SPAC_MUse) return true;
		return false;
	}
	string AfterLeafState(int tid) { return String.Format("%d: %s, high %.0f, use %d", tid, AfterLeaf(tid) ? "a leaf" : "none", AfterLeafHigh(tid), AfterLeafUse(tid)); }
	double CoverAfter() { return CZ(COVER_X + AX, COVER_Y); }
	// the machine run by script (the desk's keys turned, the clocked door from wherever it is into 170)
	void RunMachine(Actor mo)
	{
		let lg = AjarLedger.Get();
		if (lg && !lg.keysTurned) { lg.TurnKeys(null); lg.RaiseShutter(512); }
		if (clocked.frame == F(170)) return;
		if (h.carried && h.carried != clocked) { h.DropDoor(h.carried, mo); h.carried = null; }
		if (h.carried != clocked) clocked.Used(mo);
		h.UseFrame(F(170), mo);
	}

	// the ambushes of BLUE (cause 12), AFTER: found at the first look, the tic each came after BLUE was first in hand
	Array<AjarAmbush> blueAmb;
	Array<int> blueAfter, blueCame;
	Array<bool> blueBreach;
	int blueTaken;
	bool blueSeen;
	void BlueWatch()
	{
		OldWordsWatch();
		if (!blueSeen)
		{
			blueSeen = true;
			let it = ThinkerIterator.Create("AjarAmbush");
			AjarAmbush a;
			while (a = AjarAmbush(it.Next()))
				if (a.args[0] == 12 && a.pos.x < -3168)
				{
					blueAmb.Push(a); blueAfter.Push(a.args[2]); blueCame.Push(-1);
					blueBreach.Push(a.pos.y < -7000);
				}
			Info(String.Format("BLUE's ambushes AFTER on this skill: %d", blueAmb.Size()));
		}
		if (!blueTaken && h.carried == blue) blueTaken = level.maptime;
		if (!blueTaken) return;
		for (int k = 0; k < blueAmb.Size(); k++)
		{
			if (blueCame[k] >= 0 || blueAmb[k]) continue;
			blueCame[k] = level.maptime - blueTaken;
		}
	}
	// (breach) the count come of each kind of wave; (late) out of their time: a wave of s seconds comes between s and s + 2.5
	int BlueCome(int which, out int late)
	{
		int n = 0;
		late = 0;
		for (int k = 0; k < blueAmb.Size(); k++)
		{
			if ((which == 1) != blueBreach[k] || blueCame[k] < 0) continue;
			n++;
			if (blueCame[k] < 35 * blueAfter[k] || blueCame[k] > 35 * blueAfter[k] + 90) late++;
		}
		return n;
	}
	int BlueOf(int which) { int n = 0; for (int k = 0; k < blueAmb.Size(); k++) if ((which == 1) == blueBreach[k]) n++; return n; }

	// the spine AFTER, door by door: (pose x, y, angle, goal x, y) in NOW's coordinates (+ AX), its door's tid; south
	// from the vestibule to the hall, and north back
	static const double SOUTHWAY[] = {
		-96, 380, 270, -96, 200,          // D9, held open
		-96, -790, 270, -96, -912,        // D8, H to G
		1060, -912, 0, 1200, -912,        // D7, G to F
		1200, -2460, 270, 1200, -2590,    // D6, F to E
		1200, -4150, 270, 1200, -4272,    // D5, E to D
		-130, -4272, 180, -260, -4272,    // D4, D to C
		-1080, -4272, 180, -1200, -4272,  // D3, C to B
		-1200, -5440, 270, -1200, -5570,  // D2, B to A
		-1200, -6610, 270, -1200, -6760   // D1, A to the hall
	};
	static const int SOUTH_TID[] = { 69, 68, 67, 66, 65, 64, 63, 62, 61 };
	static const double NORTHWAY[] = {
		-1200, -6730, 90, -1200, -6600,   // D1, the hall to A
		-1200, -5540, 90, -1200, -5440,   // D2
		-1200, -4272, 0, -1060, -4272,    // D3
		-250, -4272, 0, -120, -4272,      // D4
		1200, -4272, 90, 1200, -4150,     // D5
		1200, -2590, 90, 1200, -2460,     // D6
		1200, -912, 180, 1060, -912,      // D7
		-96, -912, 90, -96, -790,         // D8
		-96, 200, 90, -96, 380            // D9
	};
	static const int NORTH_TID[] = { 61, 62, 63, 64, 65, 66, 67, 68, 69 };
	// the doors the way shuts THEN before it goes south AFTER (puzzle25.SHUT_FOR_AFTER): D2..D8, the wings', DN
	static const int SHUT_FOR_AFTER[] = { 62, 63, 64, 65, 66, 67, 68, 71, 72, 73, 74, 75, 76, 77, 78, 88 };
	// the wings' doors that have a leaf AFTER (FW1, FE2, FW3, FE3, FW4, FE4, FST, FNS)
	static const int WING_TIDS[] = { 71, 72, 73, 74, 75, 76, 77, 78 };

	// one door of the spine AFTER: posed, USE (not D9's), through to the goal
	void CrossDoor(Actor mo, string way, int i, bool south)
	{
		double px, py, ang, gx, gy;
		int tid;
		if (south) { px = SOUTHWAY[i * 5] + AX; py = SOUTHWAY[i * 5 + 1]; ang = SOUTHWAY[i * 5 + 2]; gx = SOUTHWAY[i * 5 + 3] + AX; gy = SOUTHWAY[i * 5 + 4]; tid = SOUTH_TID[i]; }
		else { px = NORTHWAY[i * 5] + AX; py = NORTHWAY[i * 5 + 1]; ang = NORTHWAY[i * 5 + 2]; gx = NORTHWAY[i * 5 + 3] + AX; gy = NORTHWAY[i * 5 + 4]; tid = NORTH_TID[i]; }
		if (At()) { Pose(mo, px, py, ang); if (tid != 69) PressUse(mo); }
		if (End(50)) { Check(String.Format("%s%dOpened", way, tid), AfterLeafHigh(tid) > 60, AfterLeafState(tid)); WalkTo(gx, gy); }
		// through: at the goal or past it (the walk slides on after it stops), on the door's line of travel
		Vector2 dir = (cos(ang), sin(ang)), off = mo.pos.xy - (gx, gy);
		if (End(70)) Check(String.Format("%s%dThrough", way, tid), InAfter(mo) && off dot dir > -24 && abs(off.x * dir.y - off.y * dir.x) < 24, WhereA(mo));
	}

	// === MODE=1, steps 6 and 7 AFTER (puzzle25.steps), after the experiment: the player in the machine hall AFTER, the
	// machine running, the red skull in hand =======================================================================
	void AfterHalf(Actor mo)
	{
		BlueWatch();
		// 6. through the clocked door in the machine (the experiment left the player in the machine hall AFTER): the
		// corridor, the passage, the red skull's Doom door at the neck AFTER (from the passage, the red skull), Entryway's
		// piece AFTER (or the stand-in)
		if (At()) { Check("s6InTheMachineHallAfter", InHallAfter(mo) && clocked.frame == F(170) && shadow.frame == F(MACHINE_AFTER), WhereA(mo));
			Pose(mo, NECK_X + AX, 1760, 270); PressUse(mo); }
		if (End(50)) { Check("s6NeckDoorOpens", NeckDoorAfter() >= 60 && mo.FindInventory("RedSkull"), NeckDoorState()); WalkTo(NECK_X + AX, 1600); }
		if (End(70)) Check("s6ThroughTheNeckAfter", InAfter(mo) && mo.pos.y < 1664, WhereA(mo));
		// the horde seen from the vestibule's steps (by script: the way there is AFTER's on foot, walked on the way back)
		if (At()) Pose(mo, -96 + AX, 560, 270);
		if (End(5))
		{
			int seen = 0, all = 0;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && a.pos.x < -3168) { all++; if (mo.CheckSight(a)) seen++; }
			Check("s6HordeSeen", seen >= 3, String.Format("%d of %d monsters AFTER in sight", seen, all));
		}
		// back THEN through the machine (by script to its frame AFTER): D2..D8, the wings' doors and DN shut (by script)
		if (At()) MachineThen(mo);
		if (End(30)) { Keys(); Check("s6BackThen", InThen(mo), Where(mo)); for (int k = 0; k < SHUT_FOR_AFTER.Size(); k++) Door(SHUT_FOR_AFTER[k], 0); }
		if (End(150))
		{
			bool shut = true, leaves = true;
			string info = "";
			for (int k = 0; k < SHUT_FOR_AFTER.Size(); k++)
			{
				int tid = SHUT_FOR_AFTER[k];
				if (Setting(tid) != 0) shut = false;
				if (AfterLeafHigh(tid) > 0.5 || !AfterLeafUse(tid)) { leaves = false; info = info .. " " .. AfterLeafState(tid); }
			}
			Check("s6DoorsShutThen", shut);
			Check("s6AfterLeavesShutDoomDoors", leaves, info);
			MachineAfter(mo);
		}
		if (End(30)) { Keys(); Check("s6AfterAgain", InHallAfter(mo), WhereA(mo)); Pose(mo, -96 + AX, 380, 270); }
		// the spine southwards, a door at a time, D1, the hall AFTER
		for (int i = 0; i < SOUTH_TID.Size(); i++) CrossDoor(mo, "s6South", i, true);
		if (At()) { Check("s6InTheHallAfter", InAfter(mo) && mo.pos.y < -6672, WhereA(mo)); Pose(mo, -1552 + AX, -7300, 270); }
		if (End(5)) { Check("s6BlueLeansInTheHallAfter", !blue.frame && !h.carried && (blue.pos.xy - (-1552 + AX, -7348)).Length() < 8, String.Format("BLUE at (%.0f, %.0f)", blue.pos.x, blue.pos.y)); blue.Used(mo); }
		if (At()) Check("s6CarryingBlue", h.carried == blue, Said());
		// the breach's ambush (0 and 5 s) and the way back's (at the heaps), as they come (the autotest takes them away)
		if (End(320))
		{
			int late1, late2;
			int b = BlueCome(1, late1), w = BlueCome(0, late2);
			Check("s6BreachAmbush", BlueOf(1) > 0 && b == BlueOf(1) && !late1, String.Format("%d of %d came, %d out of time", b, BlueOf(1), late1));
			Check("s6WayBackAmbush", BlueOf(0) > 0 && w == BlueOf(0) && !late2, String.Format("%d of %d came, %d out of time", w, BlueOf(0), late2));
		}
		// 7. north on foot, door by door, D9, the vestibule's steps, the throat
		for (int i = 0; i < NORTH_TID.Size(); i++) CrossDoor(mo, "s7North", i, false);
		if (At()) WalkTo(-96 + AX, 560);
		if (End(90)) { Check("s7UpTheVestibule", InAfter(mo) && mo.pos.z >= 55 && h.carried == blue, WhereA(mo)); WalkTo(-96 + AX, 690); }
		if (End(60)) Check("s7TheThroat", InAfter(mo) && mo.pos.y > 660, WhereA(mo) .. String.Format(" piece %d", AjarClassic.PieceAt(mo.pos.xy)));
		// (the source's spot: Entryway again or the stand-in, by script to its north side), the neck, the passage
		if (At()) { Pose(mo, 352 + AX, 1600, 90); WalkTo(352 + AX, 1800); }
		if (End(100)) { Check("s7ThroughTheNeck", InAfter(mo) && mo.pos.y > 1760, WhereA(mo)); Pose(mo, 352 + AX, 1820, 90); PressUse(mo); }
		if (End(50)) WalkTo(352 + AX, 1964);
		if (End(60)) { Check("s7PastTheYellowDoorAfter", mo.pos.y > 1872 && InAfter(mo), WhereA(mo)); PressUse(mo); }
		if (End(50)) WalkTo(352 + AX, 2080);
		if (End(60))
		{
			Check("s7InTheNightRoomAfter", InAfter(mo) && mo.pos.y > 2016, WhereA(mo));
			Check("s7BrassAfterClear", Setting(88) == 0 && CoverAfter() >= 215.5, String.Format("cover %.1f, DN %d", CoverAfter(), Setting(88)));
			Pose(mo, 470 + AX, 2144, 0);
			PressUse(mo);
		}
		if (End(10))
		{
			Check("s7BlueInTheBrassFrameAfter", blue.frame == F(BRASS_AFTER) && clocked.frame == F(170), Said());
			Check("s7OldWordsNeverSaid", oldWords == 0, String.Format("%d", oldWords));
			Done();
			Keys(WALKKEY);                 // into the way out's mouth: the level ends (ajar.zs: levelExited)
		}
	}

	// === MODE=15: the law AFTER ======================================================================================
	void LawAfter(Actor mo)
	{
		if (At())
		{
			Check("laStart", AfterLeafHigh(62) > 60 && !AfterLeafUse(62) && AfterLeafHigh(61) < 0.5 && AfterLeafUse(61) && AfterLeafHigh(69) > 60 && !AfterLeafUse(69),
				AfterLeafState(61) .. "; " .. AfterLeafState(62) .. "; " .. AfterLeafState(69));
			for (int tid = 62; tid <= 68; tid++) Door(tid, 0);
			for (int k = 0; k < WING_TIDS.Size(); k++) Door(WING_TIDS[k], 0);
		}
		if (End(150))
		{
			for (int tid = 62; tid <= 68; tid++) Check(String.Format("laShutThen%dADoomDoorAfter", tid), AfterLeafHigh(tid) < 0.5 && AfterLeafUse(tid) && !AfterLeafMonsterUse(tid), AfterLeafState(tid));
			for (int k = 0; k < WING_TIDS.Size(); k++) Check(String.Format("laShutThen%dADoomDoorAfter", WING_TIDS[k]), AfterLeafHigh(WING_TIDS[k]) < 0.5 && AfterLeafUse(WING_TIDS[k]) && !AfterLeafMonsterUse(WING_TIDS[k]), AfterLeafState(WING_TIDS[k]));
			for (int tid = 62; tid <= 68; tid++) Door(tid, 1);
			for (int k = 0; k < WING_TIDS.Size(); k++) Door(WING_TIDS[k], 1);
		}
		if (End(150))
		{
			for (int tid = 62; tid <= 68; tid++) Check(String.Format("laOpenThen%dOpenAfter", tid), AfterLeafHigh(tid) > 60 && !AfterLeafUse(tid), AfterLeafState(tid));
			for (int k = 0; k < WING_TIDS.Size(); k++) Check(String.Format("laOpenThen%dOpenAfter", WING_TIDS[k]), AfterLeafHigh(WING_TIDS[k]) > 60 && !AfterLeafUse(WING_TIDS[k]), AfterLeafState(WING_TIDS[k]));
			Check("laD9OpenAfter", AfterLeafHigh(69) > 60 && !AfterLeafUse(69), AfterLeafState(69));
			Check("laD1ADoorAfter", AfterLeafHigh(61) < 0.5 && AfterLeafUse(61), AfterLeafState(61));
			// D1 by USE AFTER: it opens, and shuts itself
			Pose(mo, -1200 + AX, -6610, 270);
			PressUse(mo);
		}
		if (End(60)) Check("laD1OpensByUse", AfterLeafHigh(61) > 60, AfterLeafState(61));
		if (End(250)) Check("laD1ShutsItself", AfterLeafHigh(61) < 0.5, AfterLeafState(61));
		// the cover over the brass frame AFTER: down while DN is open THEN, up while it is shut
		if (At()) { Check("laCoverDownDNOpen", Setting(88) == 1 && CoverAfter() <= 56.5, String.Format("cover %.1f", CoverAfter())); Door(88, 0); }
		if (End(20)) { Check("laCoverUpDNShut", CoverAfter() >= 215.5, String.Format("cover %.1f", CoverAfter())); Door(88, 1); }
		if (End(20)) Check("laCoverDownAgain", CoverAfter() <= 56.5, String.Format("cover %.1f", CoverAfter()));
		// the machine's leaf AFTER (since 2026-12-03; until then the standing doorway): none while the clocked door is
		// not in 170 THEN; there while it hangs; gone when it comes down THEN, there again when it is hung again
		if (At()) { Check("laNoLeafAfter", !F(MACHINE_AFTER).door && !F(170).door, Said()); Pose(mo, -1200, -7248, 90); RunMachine(mo); }
		if (End(10)) { Check("laLeafAfterWhileHung", clocked.frame == F(170) && shadow.frame == F(MACHINE_AFTER) && F(MACHINE_AFTER).door == shadow, Said()); h.UseFrame(F(170), mo); }
		if (End(10)) { Check("laLeafAfterGoneWhenTheDoorComesDown", h.carried == clocked && !F(MACHINE_AFTER).door && !F(170).door, Said()); h.UseFrame(F(170), mo); }
		if (End(10)) Check("laLeafAfterAgain", clocked.frame == F(170) && F(MACHINE_AFTER).door == shadow, Said());
		// the red skull's Doom door at the neck AFTER from Entryway's side (behind it), no key: it opens, and stays open
		if (At()) { Check("laNeckDoorShut", NeckDoorAfter() <= 1, NeckDoorState()); Pose(mo, NECK_X + AX, 1640, 90); PressUse(mo); }
		if (End(50)) Check("laNeckDoorFromBehindNoKey", NeckDoorAfter() >= 60 && !mo.FindInventory("RedSkull"), NeckDoorState());
		if (End(200)) { Check("laNeckDoorStaysOpen", NeckDoorAfter() >= 60, NeckDoorState()); Done(); }
	}

	// === MODE=16: what cannot be done AFTER ==========================================================================
	void CannotAfter(Actor mo)
	{
		// the clocked door refused at the hall's 161 AFTER
		if (At()) { clocked.Used(mo); Pose(mo, -1552 + AX, -7408, 270); PressUse(mo); }
		if (End(10)) { Check("caClockedRefusedAfter", h.carried == clocked && !F(161).door, Said()); h.DropDoor(h.carried, mo); h.carried = null; }
		// BLUE refused at the brass frame AFTER while it is covered (DN open THEN)
		if (At()) { blue.Used(mo); Pose(mo, 424 + AX, 2144, 0); PressUse(mo); }
		if (End(10)) Check("caBlueRefusedCoveredAfter", Setting(88) == 1 && h.carried == blue && blue.frame != F(BRASS_AFTER), Said());
		// BLUE refused at the machine's frame AFTER (210: the clocked door's only; until 2026-12-03 no frame there,
		// "caNoFrameInTheMachineHallAfter"); no frame in H (where 106 is NOW): USE does nothing
		if (At()) { Pose(mo, MX + AX, MY, 90); PressUse(mo); }
		if (End(10)) { Check("caBlueRefusedAtTheMachineAfter", h.carried == blue && !blue.frame && !F(MACHINE_AFTER).door && Said() == "This frame takes only the clocked door.", Said()); Pose(mo, -128 + AX, -568, 180); PressUse(mo); }
		if (End(10)) { Check("caNoFrameInHAfter", h.carried == blue && !blue.frame && !F(166), Said()); h.DropDoor(h.carried, mo); h.carried = null; }
		// runs at the breach's rubble (south, and slant both ways) and at each heap: never over
		if (At()) { Pose(mo, -1200 + AX, -7300, 270); Keys(RUNKEY); }
		if (End(70)) { Keys(); Check("caBreachNotPassed", mo.pos.y > -7504 && mo.pos.z < 8, WhereA(mo)); Pose(mo, -1150 + AX, -7300, 250); Keys(RUNKEY); }
		if (End(70)) { Keys(); Check("caBreachNotPassedSlantW", mo.pos.y > -7504 && mo.pos.x > -1264 + AX && mo.pos.z < 8, WhereA(mo)); Pose(mo, -1250 + AX, -7300, 290); Keys(RUNKEY); }
		if (End(70)) { Keys(); Check("caBreachNotPassedSlantE", mo.pos.y > -7504 && mo.pos.x < -1136 + AX && mo.pos.z < 8, WhereA(mo)); Pose(mo, 200 + AX, -4160, 180); Keys(RUNKEY); }
		if (End(70)) { Keys(); Check("caW3HeapNotClimbed", mo.pos.x > -32 + AX && mo.pos.z < 8, WhereA(mo)); Pose(mo, 500 + AX, -1056, 180); Keys(RUNKEY); }
		if (End(70)) { Keys(); Check("caNSHeapNotClimbed", mo.pos.x > 224 + AX && mo.pos.z < 8, WhereA(mo)); Pose(mo, 1700 + AX, -4120, 0); Keys(RUNKEY); }
		if (End(70)) { Keys(); Check("caE3HeapNotClimbed", mo.pos.x < 2080 + AX && mo.pos.z < 8, WhereA(mo)); Pose(mo, 1700 + AX, -1944, 0); Keys(RUNKEY); }
		if (End(70)) { Keys(); Check("caE4HeapNotClimbed", mo.pos.x < 2080 + AX && mo.pos.z < 8, WhereA(mo)); }
		// what chases him AFTER follows him THEN (STORY.md, point 9; until 2026-12-25 three lines before 210 kept it out,
		// caNothingThenAfterTheChase): the machine runs, a demon AFTER comes at the player from the hall's west while he
		// stands before the leaf AFTER, in the niche between the machine's wings; 30 tics on he goes THEN and walks on into the
		// hall; within 350 tics it stands in the hall THEN, the only monster there. (As at any hung door it must see the leaf
		// as he goes, or him through it after: AjarSense. A demon still out behind the wing as he goes may do neither.)
		if (At())
		{
			RunMachine(mo);
			if (h.carried) { h.DropDoor(h.carried, mo); h.carried = null; }
			chaseNear = 1e9;
			chaseCame = -1;
			spy = Actor.Spawn("Demon", (MX - 220 + AX, MY - 40, MH_FLOOR));
			spy.angle = 90;
			Pose(mo, MX + AX, MY, 90);
			mo.player.cheats &= ~CF_NOTARGET;
		}
		if (End(5)) { spy.Activate(null); spy.bSolid = true; spy.target = mo; spy.SetState(spy.SeeState); mo.player.cheats |= CF_GODMODE; }
		if (End(30)) MachineThen(mo);
		if (Seg(350))
		{
			if (spy && InThen(spy)) { if (!chaseThen) chaseCame = tt; chaseThen++; }
			if (spy) chaseNear = min(chaseNear, (spy.pos.xy - (MX + AX, 1728)).Length());
			if (tt == 349)
			{
				int then = 0;
				let it = ThinkerIterator.Create("Actor");
				Actor a;
				while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && InThen(a) && AjarLedger.InHall(a.pos.xy - (OFF, 0))) then++;
				Check("caTheDemonFollowsHimThen", InThen(mo) && spy && spy.health > 0 && InThen(spy) && AjarLedger.InHall(spy.pos.xy - (OFF, 0)) && then == 1,
					String.Format("it came THEN %d tics after him and was there %d, monsters in the hall THEN %d; the demon at (%.0f,%.0f), its nearest to the mouth AFTER %.0f", chaseCame, chaseThen, then, spy ? spy.pos.x : 0, spy ? spy.pos.y : 0, chaseNear));
				mo.player.cheats |= CF_NOTARGET;
				mo.player.cheats &= ~CF_GODMODE;
				if (spy) spy.Destroy();
				Done();
			}
		}
	}
	int chaseThen, chaseCame;      // tics the demon was THEN; the tic of the chase it came (-1: never)
	double chaseNear;

	// === MODE=17: the horde ("As found"), no stilling ===================================================================
	// The spine AFTER: every monster AFTER at the start but the wings'; H's and the source's (H's stretch and offices, the
	// stand-in or Entryway again): NOW's boxes + AX
	static const double WINGS_BOX[] = { -2112, -6416, -1280, -5744,  -1040, -5280, -144, -4352,  -32, -4192, 720, -3440,
		1280, -4720, 2240, -3824,  1280, -3700, 2160, -3184,  1280, -2344, 2240, -1544,  300, -832, 1004, 220,  -32, -1760, 672, -992 };
	bool InBox(Vector2 p, double x0, double y0, double x1, double y1) { return p.x > x0 + AX && p.x < x1 + AX && p.y > y0 && p.y < y1; }
	bool InWings(Vector2 p) { for (int k = 0; k < WINGS_BOX.Size(); k += 4) if (InBox(p, WINGS_BOX[k], WINGS_BOX[k + 1], WINGS_BOX[k + 2], WINGS_BOX[k + 3])) return true; return false; }
	bool InHOrSource(Vector2 p) { return InBox(p, -496, -832, 240, 704) || p.y >= 704 - 0.1 && p.x < -3168; }
	Array<Actor> spine;
	int SpineAwake(out int outside)
	{
		int n = 0;
		outside = 0;
		for (int k = 0; k < spine.Size(); k++)
		{
			Actor a = spine[k];
			if (!a || a.health <= 0 || !a.target) continue;
			n++;
			if (!InHOrSource(a.SpawnPoint.xy)) outside++;
		}
		return n;
	}
	// every monster AFTER back on its spot, asleep (between the two counts): the spine's, and the wings' that the shot
	// woke too, which would walk on into H and hit a sleeper on the way (it wakes with that attacker for its target);
	// the lost souls born since the list was made (atStart) and the shots in the air are taken away. A dormant one stays
	// as it is: its spawn state would set it going.
	Array<Actor> atStart;
	void SpineAsleep()
	{
		int put, souls, shots;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			bool after = a.pos.x < -3168;
			if (a.bMissile) { if (after) { a.Destroy(); shots++; } continue; }
			if (!a.bIsMonster || a.health <= 0) continue;
			if (atStart.Find(a) == atStart.Size())
			{
				if (after && a is "LostSoul") { a.Destroy(); souls++; }
				continue;
			}
			if (a.bDormant || !after && spine.Find(a) == spine.Size()) continue;
			Vector3 p = a.SpawnPoint;
			p.z += Level.PointInSector(p.xy).floorplane.ZatPoint(p.xy);
			a.SetOrigin(p, false);
			a.angle = a.SpawnAngle;
			a.vel = (0, 0, 0);
			a.bSkullFly = false; a.bJustHit = false; a.threshold = 0;
			a.target = null; a.lastheard = null; a.lastenemy = null; a.goal = null;
			a.SetState(a.SpawnState);
			a.ClearInterpolation();
			put++;
		}
		Info(String.Format("asleep again: %d monsters put back (the spine's list: %d), %d late lost souls and %d shots taken away", put, spine.Size(), souls, shots));
	}
	// the player NOTARGET until the shot: a shot (SoundAlert) at the vestibule's steps, the player seen from then on
	void Shot(Actor mo) { mo.player.cheats &= ~CF_NOTARGET; mo.SoundAlert(mo); }
	void Horde(Actor mo)
	{
		if (At())
		{
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next()))
			{
				if (!a.bIsMonster || a.health <= 0) continue;
				atStart.Push(a);
				if (a.pos.x < -3168 && !InWings(a.pos.xy)) { a.Activate(null); a.bSolid = true; spine.Push(a); }
			}
			Info(String.Format("the horde: %d of the spine's monsters AFTER (the hall's and the source's with them)", spine.Size()));
			// the doors as the first half's solution leaves them: D2..D8 open, FW3 and DU1 shut THEN
			Door(73, 0); Door(81, 0);
			Pose(mo, -96 + AX, 560, 270);
		}
		if (End(150)) { int o; Check("hoAsleepBeforeTheShot", SpineAwake(o) == 0, String.Format("%d awake", SpineAwake(o))); Shot(mo); }
		if (End(350))
		{
			int outside, n = SpineAwake(outside);
			Check("hoAsFoundHundredAwake", n >= 100, String.Format("the doors as found: %d of the spine's %d awake within 10 s of the shot, %d of them beyond H and the source", n, spine.Size(), outside));
			mo.player.cheats |= CF_NOTARGET;
			SpineAsleep();
			for (int tid = 62; tid <= 68; tid++) Door(tid, 0);
		}
		if (End(150)) { int o; Check("hoAsleepAgain", SpineAwake(o) == 0, String.Format("%d awake", SpineAwake(o))); Pose(mo, -96 + AX, 560, 270); Shot(mo); }
		if (End(350))
		{
			int outside, n = SpineAwake(outside);
			Check("hoShutOnlyHAndTheSource", n > 0 && outside == 0, String.Format("D2..D8 shut THEN: %d awake within 10 s of the shot, %d of them beyond H and the source", n, outside));
			mo.player.cheats |= CF_NOTARGET;
			Done();
		}
	}
	int hordeBefore;

	// === MODE=18: the return by RED hung AFTER in 161 (onto H), GREEN in 164 (onto the hall) =========================
	void ReturnAfter(Actor mo)
	{
		if (At()) { red.Used(mo); Pose(mo, -1552 + AX, -7408, 270); PressUse(mo); }
		if (End(10)) { Check("reRedHungIn161", red.frame == F(161), Said()); Keys(WALKKEY); }
		if (End(35)) { Keys(); Check("reThroughRedToHAfter", InAfter(mo) && InBox(mo.pos.xy, -160, -832, -32, 320), WhereA(mo)); green.Used(mo); Pose(mo, 752 + AX, -4300, 270); PressUse(mo); }
		if (End(10)) { Check("reGreenHungIn164", green.frame == F(164), Said()); Keys(WALKKEY); }
		if (End(35)) { Keys(); Check("reThroughGreenToTheHallAfter", InAfter(mo) && InBox(mo.pos.xy, -1840, -7440, -560, -6672), WhereA(mo)); }
		OldAfter(mo);
	}

	// ... then a door left hanging, AFTER (since 2026-12-03; then.zs OldHangAfter: PLAN.md "MAP25: the machine is the
	// way AFTER, in one step"). The player in the hall AFTER, RED in 161 and GREEN in 164 AFTER, both taken down (by
	// script): a frame AFTER that holds a door keeps a colour door out of its spot THEN; RED hung THEN in 121: its old
	// self NOW in 101 opening onto H as before, and AFTER in 161 eighty years, shut (drawn on the frame's line, AJDE1):
	// walked at, shot at from the hall, USE: the words, again: rusted, it stays; GREEN refused at 161, taken by 162;
	// RED down THEN: both old selves gone; RED hung NOW in 104: its old self AFTER in 164, forty years (AJDQ1), shut;
	// saved AFTER and loaded (smoke_MAP25_18.cfg, at about OSAVE): one old self, not two
	const OSAVE = 700;
	transient bool live18;
	bool oaSaved;
	int OldSelves(AjarDoor d)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor o;
		while (o = AjarDoor(it.Next())) if (o.IsOld() && o.oldOf == d) n++;
		return n;
	}
	string MidTex(int id) { Line l = h.FindLine(id); return l ? TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) : "no line"; }
	bool LineShut(int id) { Line l = h.FindLine(id); return l && !l.getPortalDestination() && (l.flags & Line.ML_BLOCKEVERYTHING); }
	string OldAfterState(int id)
	{
		AjarDoor o = F(id) ? F(id).door : null;
		return String.Format("%d: %s, old %d, of %s, shut %d, %d years, onto %d, invisible %d; its line %s, shut %d; RED's old selves %d; %s",
			id, o ? o.Label() : "empty", o ? o.IsOld() : 0, o && o.oldOf ? o.oldOf.Label() : "-", o ? o.oldShut : 0, o ? o.oldYears : 0,
			o ? o.args[0] : 0, o ? o.bInvisible : 0, MidTex(id), LineShut(id), OldSelves(red), Said());
	}
	void Drop(Actor mo) { if (h.carried) { h.DropDoor(h.carried, mo); h.carried = null; } }
	void OldAfter(Actor mo)
	{
		bool loaded = !live18 && tic > 1;
		live18 = true;
		if (loaded && oaSaved)
		{
			Check("oaLoadedOneOldSelf", OldSelves(red) == 1 && F(164).door && F(164).door.oldOf == red && F(164).door.oldShut && LineShut(164) && MidTex(164) ~== "AJDQ1", OldAfterState(164));
			Done();
			return;
		}
		// GREEN down from 164 into hand, RED in 161 AFTER: GREEN does not go into 121 THEN (a door hangs at its spot AFTER)
		if (At()) { Drop(mo); h.UseFrame(F(164), mo); h.said = ""; h.UseFrame(F(121), mo); }
		if (At()) { Check("oaThenRefusedWhileAfterHolds", h.carried == green && !F(121).door && red.frame == F(161) && Said().IndexOf("later time") >= 0, OldAfterState(161)); Drop(mo); red.Used(mo); }
		if (At()) { Check("oaBothDown", h.carried == red && !F(161).door && !F(164).door && !OldSelves(red), OldAfterState(161)); h.UseFrame(F(121), mo); }
		if (At())
		{
			AjarDoor n = F(101).door, a = F(161).door;
			Check("oaRedThenOldNow", red.frame == F(121) && n && n.IsOld() && n.oldOf == red && n.oldYears == 40 && n.args[0] == 201 && !n.oldShut && h.FindLine(101).getPortalDestination(), OldAfterState(101));
			Check("oaRedThenOldAfterShut", a && a.IsOld() && a.oldOf == red && a.oldShut && a.oldYears == 80 && !a.args[0] && LineShut(161) && MidTex(161) ~== "AJDE1" && a.bInvisible, OldAfterState(161));
			Check("oaTwoOldSelves", OldSelves(red) == 2, OldAfterState(161));
			// walked at: it stops the walk
			Into(mo, -1552 + AX, -7408, 270);
		}
		if (End(35))
		{
			Keys();
			Check("oaWalkStops", InAfter(mo) && InBox(mo.pos.xy, -1840, -7520, -560, -6672), WhereA(mo));
			// shot at from the hall: the shot stops on the frame's line AFTER, H not reached
			Pose(mo, -1552 + AX, -7400, 270);
			FLineTraceData t;
			mo.LineTrace(270, 2048, 0, TRF_THRUACTORS, 41, 0, 0, t);
			Check("oaShotStops", t.HitType == TRACE_HitWall && t.HitLine == h.FindLine(161) && th.when.TimeOf(t.HitLocation.xy) == AjarThen.T_AFTER && t.HitLocation.y > -7600,
				String.Format("hit %d at (%.0f,%.0f), line %d", t.HitType, t.HitLocation.x, t.HitLocation.y, t.HitLine ? t.HitLine.Index() : -1));
			h.said = "";
			PressUse(mo);
		}
		if (At()) { Check("oaUseSaysTheWords", Said() == "Rusted shut. Eighty years in its frame." && !h.carried && F(161).door && F(161).door.oldShut, OldAfterState(161)); h.said = ""; PressUse(mo); }
		if (At()) { Check("oaNotTaken", Said() == "Rusted to its frame." && !h.carried && F(161).door && F(161).door.oldOf == red, OldAfterState(161)); green.Used(mo); h.said = ""; h.UseFrame(F(161), mo); }
		// GREEN carried AFTER: refused at 161, taken by 162
		if (At()) { Check("oaGreenRefusedAt161", h.carried == green && F(161).door.oldOf == red && Said() == "Rusted to its frame.", OldAfterState(161)); h.UseFrame(F(162), mo); }
		if (At()) { Check("oaGreenTakenBy162", green.frame == F(162) && !h.carried, OldAfterState(162)); h.UseFrame(F(162), mo); }
		// RED taken down THEN: both old selves gone, the frame AFTER a plain frame again
		if (At()) { Drop(mo); h.UseFrame(F(121), mo); }
		// (the empty face as the frame's: AJFRAME, or AJ0FRAME where AFTER's look ages it, after25look.zs Blank)
		if (At()) Check("oaRedDownBothGone", h.carried == red && !F(101).door && !F(161).door && !OldSelves(red) && MidTex(161) ~== AjarDecorAfter25.Blank(161, "AJFRAME"), OldAfterState(161));
		// RED hung NOW in 104: its old self AFTER in 164, forty years, shut
		if (At()) h.UseFrame(F(104), mo);
		if (At())
		{
			AjarDoor a = F(164).door;
			Check("oaRedNowOldAfterForty", red.frame == F(104) && a && a.oldOf == red && a.oldShut && a.oldYears == 40 && LineShut(164) && MidTex(164) ~== "AJDQ1" && OldSelves(red) == 1, OldAfterState(164));
			Pose(mo, -1200 + AX, -7000, 90);
		}
		// a save AFTER (the cfg saves at about OSAVE, loads 20 later)
		if (tic == OSAVE - 10) { oaSaved = true; Check("oaOneOldSelfAtTheSave", InAfter(mo) && OldSelves(red) == 1, OldAfterState(164)); }
	}

	// === the views AFTER (in the tour after the machine hall's: MachineViews; MODE=19 alone) =========================
	// (x, y, angle, pitch, what): NOW's x; AFTER + AX. (Until 2026-12-03 the first three were the machine's second mouth
	// NOW and AFTER and the standing doorway, the sixth the post NOW with the supplies for AFTER)
	static const double AVIEWS[] = {
		1152, 1560, 90, 0, 2,             // the machine AFTER, running (the clocked door hung THEN): its leaf in 210
		1152, 1690, 270, 0, 2,            // AFTER: out of the leaf, the machine hall AFTER, quiet, the megasphere on the dais
		1152, 2140, 270, 0, 2,            // the machine's north face AFTER: whole
		700, 1460, 35, 0, 2,              // the machine hall AFTER from inside
		1730, 1940, 315, 4, 2,            // the post AFTER, ruined, open: the supplies
		352, 1840, 270, 0, 2,             // the neck AFTER from the passage: the red skull's Doom door, shut
		-96, 560, 270, -10, 2,            // the vestibule's steps AFTER: D9, H
		-96, -300, 270, 0, 2,             // H AFTER
		500, -912, 0, 0, 2,               // G AFTER
		1200, -1700, 270, -25, 2,         // F under the sky
		1200, -3400, 270, -25, 2,         // E under the sky
		600, -4272, 180, -25, 2,          // D under the sky
		-700, -4272, 180, -25, 2,         // C under the sky
		-1200, -5000, 270, 0, 2,          // B
		-1200, -6760, 270, 0, 2,          // the hall AFTER from D1: BLUE leaning, the breach
		-1200, -7250, 270, 10, 2,         // the breach: the apron under the sky, the rubble
		200, -4000, 180, 10, 2,           // W3's heap (its stair fallen)
		500, -1056, 180, 10, 2,           // the north stair's heap
		1700, -4120, 0, 10, 2,            // E3's heap over the duct's hatch
		1700, -1944, 0, 10, 2,            // E4's heap
		300, 2144, 0, 0, 2,               // the night room AFTER: the brass frame covered (DN open THEN)
		128, 900, 90, 0, 2,               // the source's spot AFTER (Entryway again, or the stand-in)
		1200, -4060, 270, 0, 4            // D5 AFTER shut THEN (ASHUT): a Doom door
	};
	const ASHUT = 22;
	static const string AWHAT[] = { "NOW, shut", "NOW, open", "AFTER", "NOW", "AFTER, D5 shut THEN" };
	void AfterViews(Actor mo, int j, int before)
	{
		int n = AVIEWS.Size() / 5;
		if (j >= n)
		{
			if (j == n) Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST tour over: %d views", before + n);
			return;
		}
		if (j == 0)
		{
			RunMachine(mo);
			if (h.carried) { h.DropDoor(h.carried, mo); h.carried = null; }
			TourState(0, 0);
		}
		if (j == ASHUT) { Door(65, 0); th.Snap(Cause(65)); Settle(); }
		Console.MidPrint(smallfont, "");
		int what = int(AVIEWS[j * 5 + 4]);
		double x = AVIEWS[j * 5] + (what == 2 || what == 4 ? AX : 0), y = AVIEWS[j * 5 + 1];
		if (!tourCam) tourCam = AjarTourCam25(Actor.Spawn("AjarTourCam25", (x, y, 0)));
		tourCam.SetOrigin((x, y, FloorAt((x, y)) + 41), false);
		tourCam.angle = AVIEWS[j * 5 + 2];
		tourCam.pitch = AVIEWS[j * 5 + 3];
		tourCam.ClearInterpolation();
		mo.player.camera = tourCam;
		Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST view=%d place=after %d %s (%d,%d) %d", before + j, j, AWHAT[what], int(x), int(y), int(AVIEWS[j * 5 + 2]));
	}
	void AfterViewsAlone(Actor mo)
	{
		if (tic == 2) { mo.A_SetRenderStyle(1.0, STYLE_None); mo.player.cheats |= CF_NOTARGET | CF_GODMODE; }
		if (tic == 3) RunMachine(mo);              // (its words before the first view: cleared at tic 18)
		if (tic == 18) Console.MidPrint(smallfont, "");
		if (tic < 20 || (tic - 20) % 70) return;
		int k = (tic - 20) / 70, n = AVIEWS.Size() / 5, w = WVIEWS.Size() / 5;
		if (k < n) AfterViews(mo, k, 0);
		else if (k < n + w) WindowView(mo, k - n, n);
		else if (k < n + w + FVIEWS) FrameView(mo, k - n - w, n + w);
		else if (k == n + w + FVIEWS) Done();
	}

	// MODE=19 alone, after AVIEWS (2026-12-05, PLAN.md "MAP25: the yellow door NOW, the cloakroom's backpack, AFTER one
	// storey and its frames old"): AFTER one storey: through a ground-floor window of each run onto the court, the light
	// wells and the yards, and the same walls from the spine under the sky (x NOW's, y, angle, pitch, 2: AFTER)
	static const double WVIEWS[] = {
		888, -4290, 90, -6, 2,            // D's windows north onto the court
		1220, -3360, 180, -6, 2,          // E's windows west onto the court
		1220, -1700, 180, -6, 2,          // F's windows west onto the court
		888, -900, 270, -6, 2,            // G's windows south onto the court
		-1240, -5648, 0, -6, 2,           // A's window east onto light well A
		-1240, -4752, 0, -6, 2,           // B's windows east onto light well B
		-1160, -5648, 180, -6, 2,         // A's window west onto the yard (west south)
		-1200, -4368, 180, -6, 2,         // B's window west onto the yard (west north): its low boundary wall
		-664, -4232, 100, -6, 2,          // C's window north onto the yard (north)
		1250, -3000, 200, -20, 2,         // E under the sky: its court wall, one storey
		1250, -1300, 200, -20, 2,         // F under the sky: its court wall
		600, -4320, 70, -20, 2,           // D under the sky: its court wall
		-500, -4320, 110, -20, 2          // C under the sky: its north wall, the yard beyond
	};
	void WindowView(Actor mo, int j, int before)
	{
		double x = WVIEWS[j * 5] + AX, y = WVIEWS[j * 5 + 1];
		if (!tourCam) tourCam = AjarTourCam25(Actor.Spawn("AjarTourCam25", (x, y, 0)));
		tourCam.SetOrigin((x, y, FloorAt((x, y)) + 41), false);
		tourCam.angle = WVIEWS[j * 5 + 2];
		tourCam.pitch = WVIEWS[j * 5 + 3];
		tourCam.ClearInterpolation();
		mo.player.camera = tourCam;
		Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST view=%d place=after window %d AFTER (%d,%d) %d", before + j, j, int(x), int(y), int(WVIEWS[j * 5 + 2]));
	}

	// ... and the doors' frames AFTER, eighty years old: each far side AFTER shut (its door hangs nowhere: AJDEn), the
	// frames 161, 162, 164 empty (AJ0FRAME), the brass frame AFTER clear (DN shut THEN); then RED hung AFTER in 161, BLUE
	// in 162, GREEN in 164 (the player AFTER, by script), each frame with its door and each far side open
	const FVIEWS = 13;
	void FrameView(Actor mo, int j, int before)
	{
		static const int ids[] = { 261, 262, 263, 161, 162, 164, 177, 161, 162, 164, 261, 262, 263 };
		static const string what[] = { "RED's far side AFTER, shut", "BLUE's far side AFTER, shut", "GREEN's far side AFTER, shut",
			"frame 161 AFTER, empty", "frame 162 AFTER, empty", "frame 164 AFTER, empty", "the brass frame AFTER (177), clear: DN shut THEN",
			"frame 161 AFTER, RED hung", "frame 162 AFTER, BLUE hung", "frame 164 AFTER, GREEN hung",
			"RED's far side AFTER, open (RED in 161)", "BLUE's far side AFTER, open (BLUE in 162)", "GREEN's far side AFTER, open (GREEN in 164)" };
		if (j == 6) { Door(88, 0); th.Snap(Cause(88)); Settle(); }
		if (j == 7)
		{
			if (h.carried) { h.DropDoor(h.carried, mo); h.carried = null; }
			Pose(mo, -1552 + AX, -7360, 270); red.Used(mo); h.UseFrame(F(161), mo);
			Pose(mo, -1760 + AX, -7056, 180); blue.Used(mo); h.UseFrame(F(162), mo);
			Pose(mo, 752 + AX, -4300, 270); green.Used(mo); h.UseFrame(F(164), mo);
			Pose(mo, -1200, -7248, 90);
		}
		Line l = h.FindLine(ids[j]);
		if (!l) { Check("fvLine" .. ids[j], false, "no line"); return; }
		Vector2 a = l.v1.p, b = l.v2.p, m = (a + b) / 2, d = (b - a).Unit(), nrm = (d.y, -d.x);
		if (level.PointInSector(m + nrm * 8) != l.frontsector) nrm = -nrm;
		Vector2 c = m + nrm * 136 + (j == 3 ? d * 96 : (0, 0));     // (161 empty: from aside, BLUE leans before it)
		if (!tourCam) tourCam = AjarTourCam25(Actor.Spawn("AjarTourCam25", (c.x, c.y, 0)));
		tourCam.SetOrigin((c.x, c.y, FloorAt(c) + 41), false);
		tourCam.angle = atan2(m.y - c.y, m.x - c.x);
		tourCam.pitch = 0;
		tourCam.ClearInterpolation();
		mo.player.camera = tourCam;
		string tex = TexMan.GetName(l.sidedef[0].GetTexture(Side.mid));
		Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST view=%d place=after frame %d %s (%d,%d) %d: line %d mid %s portal %d", before + j, j, what[j], int(c.x), int(c.y), int(tourCam.angle), ids[j], tex, l.getPortalDestination() != null);
		if (j < 3) Check("fvFarShutAged" .. ids[j], tex ~== String.Format("AJDE%d", j == 0 ? 1 : j == 1 ? 2 : 3), tex);
		if (j >= 3 && j < 7) Check("fvFrameEmptyAged" .. ids[j], tex ~== "AJ0FRAME", tex);
		if (j >= 7) Check("fvHungOpen" .. ids[j], l.getPortalDestination() != null, tex);
	}

	// === MODE=20: AFTER's music, the wind and the machine's hum (PLAN.md, "MAP25: AFTER's music, the wind and the
	// machine's hum (built 2026-12-03)"; classic.zs AjarClassic.WorldTick, then.zs AfterMusic, after.zs AjarSkyWind,
	// ledger25.zs HumTick; build/ajar-classic.pk3; tools/smoke_MAP25_20.cfg saves at 700 tics and loads 20 after) =====
	// The music at the start; Entryway NOW (its own, Doom's heard); the machine run (the hum NOW and THEN, none AFTER; the
	// words EXPERIMENT at the hang); the hall THEN's music; through the clocked door in the machine (170 THEN, its other
	// leaf AFTER in 210: PLAN.md "MAP25: the machine is the way AFTER, in one step"; until then the second mouth and the
	// standing doorway from the hall NOW) into AFTER: D_ADRIAN at the crossing's tic, Doom's (doomMusic) untouched, the
	// wind in the machine hall AFTER as its roof is (open to the sky with AFTER's look: at full; roofed: silent); D AFTER
	// under the sky: the wind at full; a spot near the sky: less;
	// Entryway AFTER: its own; back THEN through the machine: THEN's music at once (the hall THEN's as before), the wind
	// off at once; NOW in D: no wind; a taken region NOW (A): Doom's, not D_ADRIAN; THEN in D: no wind; the
	// clocked door down THEN: the hum off, hung again: on; D AFTER again, saved and loaded: the wind and the music as they
	// were. Everything as this handler's and AjarClassic's own state (the engine plays nothing under smoke.sh's -nosound).
	// With it: the words the first time the player is AFTER (AjarLedger.AFTER_WORDS), said once, not again after the load;
	// what was killed NOW lies AFTER as old remains (two imps killed NOW in D by script at the start: their remains at the
	// crossing, old, walked through, counted by nothing; the first revived NOW: its remains gone at the next crossing;
	// after the save and load still one).
	transient bool live20;
	int timeWas20, crossedAt, crossTo, crossMusicAt, loaded20;
	string crossMusic, nowBefore;
	bool crossWind;
	int crossRegion;
	// what was killed NOW lies AFTER as old remains (after.zs AjarAfterRemains): two imps killed NOW in D by script, the
	// first revived later
	Actor impA, impB;
	int totalMonsters, updatesAtLoad;
	int RemainsCount(out AjarAfterRemains of, Actor who)
	{
		int n = 0;
		of = null;
		let it = ThinkerIterator.Create("AjarAfterRemains");
		AjarAfterRemains r;
		while (r = AjarAfterRemains(it.Next())) { n++; if (r.who == who) of = r; }
		return n;
	}
	string RemainsSay(AjarAfterRemains r) { return r ? String.Format("remains at (%.0f,%.0f,%.0f) solid %d shootable %d monster %d countkill %d tid %d dust %d", r.pos.x, r.pos.y, r.pos.z,
		r.bSolid, r.bShootable, r.bIsMonster, r.bCountKill, r.tid, r.Translation == Translation.GetID('AjarDustAfter')) : "no remains"; }
	// the fade: a spot AFTER near the sky but not under it (NOW's coordinates + AX)
	const FADE_X = -1200; const FADE_Y = -5000;
	string WindSay(AjarSkyWind wd) { return wd ? String.Format("wind on %d volume %.3f dist %.1f starts %d", wd.on, wd.volume, wd.dist, wd.starts) : "no wind"; }
	string HumSay(AjarLedger lg) { return lg ? String.Format("running %d hum %d starts %d, emitters %s %s", lg.running, lg.humOn, lg.humStarts,
		lg.hum[0] ? String.Format("(%.0f,%.0f)", lg.hum[0].pos.x, lg.hum[0].pos.y) : "none", lg.hum[1] ? String.Format("(%.0f,%.0f)", lg.hum[1].pos.x, lg.hum[1].pos.y) : "none") : "no machine"; }
	// the hum is heard nowhere AFTER: no emitter AFTER, each farther than the normal fall-off's end (1200) from the hall AFTER
	bool HumNeverAfter(AjarLedger lg)
	{
		for (int k = 0; k < 2; k++)
		{
			if (!lg.hum[k]) continue;
			if (th.when.TimeOf(lg.hum[k].pos.xy) == AjarThen.T_AFTER) return false;
			double dx = max(max(AjarLedger.HX0 + AX - lg.hum[k].pos.x, lg.hum[k].pos.x - (AjarLedger.HX1 + AX)), 0.);
			if (dx <= 1200) return false;
		}
		return true;
	}
	void SoundAfter(Actor mo)
	{
		mc = AjarClassic.Get();
		let lg = AjarLedger.Get();
		let wd = AjarSkyWind.Get();
		int WAIT = AjarClassic.DOOM_MUSIC_WAIT;
		string after = AjarThenHandler.AFTER_MUSIC, doom = "D_RUNNIN";
		MusicShort();
		bool loaded = !live20 && tic > 1;
		live20 = true;
		int t = th.when.TimeOf(mo.pos.xy);
		if (timeWas20 && t + 1 != timeWas20)
		{
			crossedAt = level.maptime; crossTo = t; crossMusic = mc.playing; crossMusicAt = mc.musicAt; crossWind = wd && wd.on; crossRegion = RegionAt(mo);
			Info(String.Format("crossed into %s at %d: %s; %s", AjarMapCount.Name(t), level.maptime, Music(), WindSay(wd)));
		}
		timeWas20 = t + 1;              // (0: no tic yet)
		if (At())
		{
			Check("sdClassicLoaded", AjarClassic.PieceAt((-96, 900)) == 1, "(MODE=20 needs build/ajar-classic.pk3)");
			Check("sdStart", mc.playing == th.nowMusic && mc.playing != after && AjarThenHandler.AfterMusic() == after && lg && !lg.running && !lg.humOn
				&& wd && wd.skySectors > 0 && !wd.on && wd.volume == 0, Music() .. "; " .. HumSay(lg) .. "; " .. WindSay(wd));
			if (wd)
			{
				int spine = 0, entry = 0, court = 0;
				for (int i = 0; i < wd.sky.Size(); i++)
				{
					if (!wd.sky[i]) continue;
					Vector2 c = level.sectors[i].centerspot;
					if (abs(c.y + 4272) < 80 && c.x > -400 + AX && c.x < 1300 + AX) spine++;
					if (level.sectors[i].GetUDMFInt('user_piece') == 2) entry++;
					if (c.x > -16 + AX && c.x < 1120 + AX && c.y > -4192 && c.y < -992) court++;
				}
				Info(String.Format("the wind: %d sky sectors AFTER (%d by D's and C's line, %d of Entryway's, %d in the court's box), %d edges", wd.skySectors, spine, entry, court, wd.edge.Size()));
				static const double PROBE[] = { -1200, -5000,  -1200, -5200,  -1200, -5400,  -1200, -6000,  -1200, -7000,  -96, -300,  -96, 300,  500, -912,  1152, 1700,  352, 2080,  -96, 900 };
				for (int k = 0; k < PROBE.Size(); k += 2)
				{
					Vector2 p = (PROBE[k] + AX, PROBE[k + 1]);
					Sector s = level.PointInSector(p);
					Info(String.Format("the wind at (%.0f, %.0f) AFTER: dist %.1f volume %.3f", PROBE[k], PROBE[k + 1], wd.SkyDist(p, s), wd.VolumeAt(p, s, AjarThen.T_AFTER)));
				}
			}
			Pose(mo, -96, 900, 270);
			impA = Actor.Spawn("DoomImp", (600, -4272, FloorAt((600, -4272))));
			impB = Actor.Spawn("DoomImp", (800, -4272, FloorAt((800, -4272))));
			impA.DamageMobj(null, null, 10000, 'None');
			impB.DamageMobj(null, null, 10000, 'None');
		}
		if (End(WAIT + 5))
		{
			Check("sdEntrywayNowItsOwn", AjarClassic.PieceAt(mo.pos.xy) == 1 && mc.playing == doom && mc.doomMusic == doom, Music());
			RunMachine(mo);
		}
		if (End(10))
		{
			Check("sdHumOnWhileRunning", lg.running && lg.humOn && lg.humStarts == 1 && lg.hum[0] && lg.hum[1] && AjarLedger.InHall(lg.hum[0].pos.xy)
				&& !InThen(lg.hum[0]) && InThen(lg.hum[1]) && AjarLedger.InHall(lg.hum[1].pos.xy - (OFF, 0)), HumSay(lg));
			Check("sdHumNeverAfter", HumNeverAfter(lg), HumSay(lg));
			Check("wdExperimentAtTheHang", Said() == AjarLedger.EXPERIMENT && lg.words == 1 && !lg.afterSaid, Said());
			Pose(mo, OFF + MX, MY, 90);             // THEN in front of the machine's frame, the clocked door in it
		}
		if (End(WAIT + 5))
		{
			AjarAfterRemains r;
			Check("rmNoneBeforeAfter", AjarAfterRemains.Dead(impA) && AjarAfterRemains.Dead(impB) && RemainsCount(r, null) == 0 && lg.remainsUpdates == 0,
				String.Format("imps' health %d %d", impA ? impA.health : 999, impB ? impB.health : 999));
			totalMonsters = level.total_monsters;
			nowBefore = mc.playing; Info("the hall THEN before the crossing: " .. Music()); Keys(WALKKEY);
		}
		if (End(60))
		{
			Keys();
			Check("sdIntoAfter", InAfter(mo) && AjarLedger.InHall(mo.pos.xy - (AX, 0)), WhereA(mo));
			Check("sdAfterMusicAtTheCrossing", crossTo == AjarThen.T_AFTER && crossMusic == after && crossMusicAt == crossedAt && mc.playing == after,
				String.Format("crossed into %s at %d, the music then %s from %d; ", AjarMapCount.Name(crossTo), crossedAt, crossMusic, crossMusicAt) .. Music());
			Check("sdDoomMusicNotAfters", mc.doomMusic == doom, Music());
			// (the machine hall AFTER as its roof is: open to the sky with AFTER's look, tools/look25_after.py's base, the
			// wind at full there; roofed without it, AJAR_AFTER25=0, silent, 512 or more from the sky. Until 2026-12-04
			// "sdWindSilentInTheMachineHallAfter")
			bool roofless = wd && wd.sky[mo.CurSector.Index()];
			Check("sdWindInTheMachineHallAfterAsItsRoof", wd && (roofless ? wd.on && wd.volume == AjarSkyWind.FULL && wd.dist == 0 && wd.starts == 1
				: !wd.on && wd.volume == 0 && wd.dist >= AjarSkyWind.FADE && !crossWind), (roofless ? "roofless: " : "roofed: ") .. WindSay(wd));
			Check("sdHumNotHeardAfter", lg.humOn && HumNeverAfter(lg), HumSay(lg) .. "; " .. WhereA(mo));
			Check("wdAfterWordsSaid", lg.afterSaid && Said() == AjarLedger.AFTER_WORDS && lg.words == 1, Said());
			AjarAfterRemains ra, rb;
			int n = RemainsCount(ra, impA);
			RemainsCount(rb, impB);
			Check("rmRemainsAfterTheCrossing", n == 2 && lg.remainsUpdates == 1 && lg.remainsAfter == 2 && ra && rb
				&& (ra.pos.xy - (600 + AX, -4272)).Length() < 1 && (rb.pos.xy - (800 + AX, -4272)).Length() < 1 && abs(ra.pos.z - FloorAt(ra.pos.xy)) < 0.5, RemainsSay(ra) .. "; " .. RemainsSay(rb));
			Check("rmRemainsOld", ra && ra.Translation == Translation.GetID('AjarDustAfter') && ra.sprite == impA.sprite && ra.frame == impA.frame, RemainsSay(ra));
			Check("rmRemainsNothingElse", ra && !ra.bSolid && !ra.bShootable && !ra.bIsMonster && !ra.bCountKill && !ra.tid && level.total_monsters == totalMonsters,
				RemainsSay(ra) .. String.Format("; monsters %d, before %d", level.total_monsters, totalMonsters));
			Pose(mo, 540 + AX, -4272, 0);
			Keys(WALKKEY);
		}
		if (End(30)) { Keys(); Check("rmWalkedThroughTheRemains", InAfter(mo) && mo.pos.x > 620 + AX && abs(mo.pos.y + 4272) < 4, WhereA(mo)); Pose(mo, 600 + AX, -4272, 180); }
		if (End(5))
		{
			Check("sdWindFullUnderTheSkyInD", wd.on && wd.volume == AjarSkyWind.FULL && wd.dist == 0 && wd.sky[mo.CurSector.Index()] && wd.starts == 1, WindSay(wd) .. "; " .. WhereA(mo));
			Check("sdAfterMusicInD", mc.playing == after, Music());
			Pose(mo, FADE_X + AX, FADE_Y, 90);
		}
		if (End(5)) { Check("sdWindLessNearTheSky", wd.on && wd.volume > 0 && wd.volume < AjarSkyWind.FULL && wd.dist > 0 && wd.dist < AjarSkyWind.FADE, WindSay(wd) .. "; " .. WhereA(mo)); Pose(mo, -96 + AX, 900, 270); }
		if (End(WAIT + 5))
		{
			Check("sdEntrywayAfterItsOwn", AjarClassic.PieceAt(mo.pos.xy) == 2 && mc.playing == doom && mc.doomMusic == doom, Music());
			Info("the wind in Entryway AFTER: " .. WindSay(wd));
			MachineThen(mo);                // back THEN through the leaf AFTER in 210
		}
		if (End(45))
		{
			Keys();
			Check("sdBackThen", InThen(mo) && AjarLedger.InHall(mo.pos.xy - (OFF, 0)), WhereA(mo));
			// (until 2026-12-03 "sdBackNowMusicAsToday", back NOW through the second mouth): THEN's music at the crossing's
			// tic, the hall THEN's as before the crossing
			Check("sdBackThenMusicAtOnce", crossTo == AjarThen.T_THEN && crossMusic == nowBefore && crossMusicAt == crossedAt && crossMusic != after
				&& mc.playing == nowBefore && nowBefore != after,
				String.Format("before %s; crossed into %s at %d, the music then %s; ", nowBefore, AjarMapCount.Name(crossTo), crossedAt, crossMusic) .. Music());
			Check("sdWindOffThenAtOnce", !crossWind && wd && !wd.on && wd.volume == 0 && wd.dist == -1, WindSay(wd));
			impA.Revive();                 // alive again NOW (as by an arch-vile)
			Pose(mo, 600, -4272, 180);
		}
		if (End(5)) { Check("sdWindSilentNowInD", !wd.on && wd.volume == 0 && wd.dist == -1 && !InAfter(mo) && !InThen(mo), WindSay(wd) .. "; " .. WhereA(mo)); Pose(mo, -1200, -6200, 90); }
		if (End(WAIT + 5))
		{
			Check("sdTakenNowDooms", RegionAt(mo) == RA && Taken(RA) && mc.playing == doom && mc.doomMusic == doom && mc.playing != after, Music());
			Pose(mo, 600 + OFF, -4272, 180);
		}
		if (End(5)) { Check("sdWindSilentThen", InThen(mo) && !wd.on && wd.volume == 0, WindSay(wd)); h.UseFrame(F(170), mo); }
		if (End(10)) { Check("sdHumOffWhenStopped", !lg.running && !lg.humOn && h.carried == clocked, HumSay(lg)); }
		if (At()) h.UseFrame(F(170), mo);
		if (End(10)) { Check("sdHumOnAgain", lg.running && lg.humOn && lg.humStarts == 2 && clocked.frame == F(170), HumSay(lg)); h.said = ""; Pose(mo, 600 + AX, -4272, 180); }
		if (End(10))
		{
			Check("sdBeforeTheSave", InAfter(mo) && wd.on && wd.volume == AjarSkyWind.FULL && mc.playing == after && lg.humOn, WindSay(wd) .. "; " .. Music());
			AjarAfterRemains ra, rb;
			int n = RemainsCount(ra, impA);
			RemainsCount(rb, impB);
			Check("rmGoneWhenAliveAgain", n == 1 && !ra && rb && impA.health > 0 && lg.remainsAfter == 1, RemainsSay(rb) .. String.Format("; imp A health %d", impA.health));
			Check("wdAfterWordsOnce", Said() == "" && lg.afterSaid, Said());
		}
		// (smoke_MAP25_20.cfg saves at 700 tics and loads 20 after: the player stands still AFTER under the sky till then)
		if (loaded)
		{
			loaded20 = tic;
			Check("sdLoadWindAsItWas", InAfter(mo) && wd && wd.on && wd.volume == AjarSkyWind.FULL && wd.starts == 2, WindSay(wd));
			Check("sdLoadMusicAsItWas", mc.playing == after && (musplaying.name == "" || musplaying.name ~== after), Music());
			Check("sdLoadHumAsItWas", lg.humOn && lg.running, HumSay(lg));
			AjarAfterRemains rb;
			Check("rmLoadStillOne", RemainsCount(rb, impB) == 1 && rb && lg.remainsAfter == 1, RemainsSay(rb) .. String.Format("; updates %d", lg.remainsUpdates));
			updatesAtLoad = lg.remainsUpdates;
			Check("wdLoadAfterWordsKept", lg.afterSaid && Said() != AjarLedger.AFTER_WORDS, Said());
			// the clocks THEN struck a quarter to at the first start, kept over the save and the load (2026-12-04)
			Check("sdLoadClocksStruck", lg.struck && lg.struckSides == CLOCKS_THEN && ClocksStruck() && lg.dips == 2 && !lg.dipAt, ClockState() .. "; " .. DipState());
		}
		if (loaded20 && tic == loaded20 + 10)
		{
			AjarAfterRemains rb;
			Check("rmLoadUpdatedStillOne", RemainsCount(rb, impB) == 1 && rb && lg.remainsAfter == 1 && lg.remainsUpdates == updatesAtLoad + 1, RemainsSay(rb) .. String.Format("; updates %d, at the load %d", lg.remainsUpdates, updatesAtLoad));
			Check("wdNotSaidAgainAfterTheLoad", lg.afterSaid && Said() != AjarLedger.AFTER_WORDS, Said());
			Check("sdLoadStillSo", InAfter(mo) && wd.on && wd.volume == AjarSkyWind.FULL && mc.playing == after && lg.humOn, WindSay(wd) .. "; " .. Music());
			Done();
		}
	}
}
