// MAP27 "Vacant Possession"'s tests, stage 1 (tools/map_vacant.py; the rules hinge.zs, the level's own map27.zs; its
// model tools/puzzle27.py).   MAP=MAP27 MODE=n TIMEOUT=600 tools/smoke.sh <dir>
//   1  the model's shortest way, from tic 1 to the end of the level: its ten moves of doors by real USE, every
//      doorway, portal and the ten-year frame walked; on foot between places by walks where the way is the level's own
//      (the night room's passage, the red door's arch, room 8's stairs, the arch to the closet under the octagon), the
//      player put down within a place elsewhere; AFTER the three skulls taken where id put them (the yellow by a pose
//      into its vault, doorway 3 opened with it and walked, the blue, the blue door and switch 727 by real USE, the red
//      on block 50 come down to 8), the rest walked: doorway 1, doorway 2, id's lift 70, the red door, the corridor, the night
//      room, into the brass frame's mouth: the level ends (levelExited; the done line from WorldUnloaded).
//   2  AFTER as the level begins: door 114's old self onto the night room, the night room, the corridor, the red door
//      from behind, the cellar teleporter to 54 and back into the hall, doorways 2 and 3 sealed, the breach both ways
//      (the player and a monster), the wall whole on the eve.
//   3  the rules: the lock stays with the doorway, the ten-year frame and a wide door, the night room's door in the
//      bare doorway on the eve and AFTER, another door in the brass frame, switch 804, switch 727's guard, nothing AFTER
//      comes off its hinges, empty doorways.
//   4  the eve's house: every arch both ways, block 97, the stairs, lift 70 both ways, the teleporters, the octagon,
//      switch 727, the closets, nothing on the eve to count.
//   5  id's monsters by class for the skill, the items; a monster opens an old door and follows the player through.
//   9  views (tools/smoke_MAP27_9.cfg takes the screenshots).
// id's monsters are held still in every mode (Deactivate: dormant); the tests bring their own where they need one. Each
// check is an AJARTEST name=0/1 line; the last line map27Done=1 checks=N failed=M.
// Ids: hinge door n's doorway 130 + n AFTER, 150 + n on the eve (frame faces), its far side 320 + n / 340 + n; the night
// room's door (n 4) has no doorway, its far side 324 / 344 (the night room's west end); the brass frame 210 / 230; the
// ten-year frame 121 / 141. AFTER is MAP27 + (SHIFT, 0), the eve + (2 SHIFT, 0).

class Map27Test : HingeTest
{
	const BR_A = 210; const BR_E = 230;      // the brass frame AFTER, its twin on the eve (the bare doorway)
	const HOME_MOUTH = 590;
	Map27 lv;
	Array<double> pathX, pathY;
	int pathI;
	Array<string> monClass;
	Array<int> monCount;
	int itemsAfter, itemsEve, monstersEve;

	bool Testing27() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "MAP27"; }
	Vector2 E(double x, double y) { return (x + 2 * SHIFT, y); }

	override void WorldThingDamaged(WorldEvent e)
	{
		if (!Testing27() || !e.Thing) return;
		hurt.Push(e.Thing); hurtAmount.Push(e.Damage);
	}
	override void WorldUnloaded(WorldEvent e)
	{
		if (!Testing27()) return;
		Console.Printf("AJARTEST info the level ends at tic %d (next %s)", tic, e.NextMap);
		Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);
		CVar.FindCVar("ajar_autotest").SetInt(0);      // (MAP27's next is MAP27: the tests are not to start again)
	}

	// --- walks along a path (MAP27's own coordinates, `t` the time: 1 AFTER, 2 the eve) -------------------------------
	void Path(string pts, int t)
	{
		pathX.Clear(); pathY.Clear(); pathI = 0;
		Array<string> p;
		pts.Split(p, ";");
		for (int i = 0; i < p.Size(); i++)
		{
			Array<string> xy;
			p[i].Split(xy, ",");
			if (xy.Size() < 2) continue;
			pathX.Push(xy[0].ToDouble() + t * SHIFT); pathY.Push(xy[1].ToDouble());
		}
		walking = false;
	}
	void PathTick()
	{
		if (walking || pathI >= pathX.Size()) return;
		WalkTo(pathX[pathI], pathY[pathI]);
		pathI++;
	}
	// HingeTest's Drive, but arriving at a point of a path stops dead there (else the walker slides on for some 70 units
	// and turns back and forth about the point)
	void Drive27(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp) return;
		if (walking)
		{
			Vector2 d = walkGoal - mo.pos.xy;
			if (d.Length() < 12) { walking = false; Keys(); mo.vel.x = 0; mo.vel.y = 0; }
			else { mo.angle = VectorAngle(d.x, d.y); fwd = WALKKEY; }
		}
		if (!(fwd || btn)) return;
		pp.player.cmd.forwardmove = fwd;
		pp.player.cmd.buttons = btn;
		pp.HandleMovement();
	}
	bool PathDone() { return pathI >= pathX.Size() && !walking; }
	void StopPath() { pathX.Clear(); pathY.Clear(); pathI = 0; walking = false; Keys(); }
	// walk the path in n tics; then check that the walker stands within r of (x, y) of MAP27 at time t
	void Go(string name, string pts, int t, int n, double x, double y, double r = 40)
	{
		if (At()) Path(pts, t);
		if (Seg(n) && tt == n - 1)
		{
			bool ok = (mo_().pos.xy - (x + t * SHIFT, y)).Length() < r && TimeOf(mo_()) == (t == 1 ? AjarHinge.AFTER : AjarHinge.EVE);
			StopPath();
			Check(name, ok, Where(mo_()) .. String.Format("; wanted (%.0f,%.0f) of MAP27", x, y));
		}
	}
	Actor mo_() { return players[consoleplayer].mo; }
	void PoseT(Actor mo, int t, double x, double y, double ang) { Pose(mo, x + t * SHIFT, y, ang); }
	Line LineNear(Vector2 p)
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (((l.v1.p + l.v2.p) / 2 - p).Length() < 2) return l;
		}
		return null;
	}
	double FloorOf(Vector2 p) { return FZ(level.PointInSector(p)); }
	double CeilOf(Vector2 p) { return CZ(level.PointInSector(p)); }
	string Mouths() { return h.HomeMouths(); }
	// the specials of the lines with id `id` at time t: "sp,sp,..."
	string Specials(int id, int t)
	{
		string s = "";
		let it = level.CreateLineIdIterator(id);
		int i;
		while ((i = it.Next()) >= 0)
		{
			Line l = level.lines[i];
			if (when.TimeOf(l.v1.p) == t) s = s .. l.special .. ",";
		}
		return s;
	}
	bool AllExit(int t)
	{
		let it = level.CreateLineIdIterator(HOME_MOUTH);
		int i, n = 0;
		while ((i = it.Next()) >= 0) { Line l = level.lines[i]; if (when.TimeOf(l.v1.p) != t) continue; if (l.special != 243) return false; n++; }
		return n > 0;
	}
	bool NoneExit(int t)
	{
		let it = level.CreateLineIdIterator(HOME_MOUTH);
		int i;
		while ((i = it.Next()) >= 0) { Line l = level.lines[i]; if (when.TimeOf(l.v1.p) == t && l.special == 243) return false; }
		return true;
	}
	Actor ActiveImp(Vector2 p, double ang, Actor mo)
	{
		PutImp(p, ang);
		if (imp) { imp.speed = 8; imp.target = mo; imp.bDormant = false; imp.SetState(imp.SeeState); }
		return imp;
	}

	override void WorldTick()
	{
		if (!Testing27()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		tic++;
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (tic == 1) Setup(mo, mode);
		cur = 2;
		if (mode == 1) TheWay(mo);
		else if (mode == 2) AfterAtStart(mo);
		else if (mode == 3) Rules(mo);
		else if (mode == 4) EveHouse(mo);
		else if (mode == 5) Company27(mo);
		else if (mode == 9) Views27(mo);
		PathTick();
		Drive27(mo);
		if (tic == cur + 2) Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);     // (MODE 1: only if the level has not ended)
	}

	void Setup(Actor mo, int mode)
	{
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		hg = AjarHinge.Get();
		th = AjarThenHandler.Get();
		c = AjarClassic.Get();
		when = AjarThen.Find();
		lv = Map27.Get();
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next()))
		{
			if (d.args[1] == AjarHinge.HINGE) door[AjarHinge.Num(d)] = d;
			else if (d.args[1] == AjarDoor.TENYEAR && !d.IsShadow()) ten = d;
		}
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		// id's monsters: counted by class AFTER (and any on the eve), then held still
		let ti = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(ti.Next()))
		{
			if (a.bIsMonster && a.health > 0)
			{
				if (TimeOf(a) == AjarHinge.EVE) monstersEve++;
				else
				{
					string cn = a.GetClassName();
					int k = monClass.Find(cn);
					if (k >= monClass.Size()) { monClass.Push(cn); monCount.Push(0); }
					monCount[k]++;
				}
				a.Deactivate(null);
				a.bDormant = true;
			}
			else if (a is "Inventory" && !Inventory(a).owner)
			{
				if (TimeOf(a) == AjarHinge.EVE) itemsEve++;
				else if (TimeOf(a) == AjarHinge.AFTER) itemsAfter++;
			}
		}
		for (int n = 1; n <= 4; n++) Info("door " .. n .. ": " .. DoorS(door[n]));
		Info("ten-year " .. DoorS(ten) .. "; start " .. Where(mo) .. String.Format("; skill %d", G_SkillPropertyInt(SKILLP_ACSReturn)));
		for (int n = 1; n <= 3; n++)
		{
			Info(String.Format("doorway %d eve: frame %s | far %s | open %.0f", n, Line_(EF + n), Line_(EX + n), Opening(DoorSec(EF + n))));
			Info(String.Format("doorway %d AFTER: frame %s | far %s | open %.0f | %s", n, Line_(AF + n), Line_(AX + n), Opening(DoorSec(AF + n)), AjarHinge.stateNames[hg.afterState[n]]));
		}
		Info("night room: " .. Line_(AX + 4) .. " | " .. Line_(EX + 4) .. " | brass " .. Line_(BR_A) .. " | " .. Line_(BR_E) .. " | ten " .. Line_(TEN_A) .. " | " .. Line_(TEN_E));
	}

	// === MODE=1: the way ===========================================================================================
	void TheWay(Actor mo)
	{
		if (At())
		{
			Check("startAfterOnIdsStart", TimeOf(mo) == AjarHinge.AFTER && (mo.pos.xy - A(-640, -2048)).Length() < 1 && !h.carried, Where(mo));
			Check("startLayout", door[4].frame == F(EF + 1) && !F(EF + 2).door && !F(EF + 3).door && !F(BR_E).door && hg.afterState[1] == AjarHinge.S_MOVED && hg.afterOwner[1] == 4
				&& hg.afterState[2] == AjarHinge.S_SEALED && hg.afterState[3] == AjarHinge.S_SEALED && !h.wayOutBuilt && NoneExit(AjarHinge.AFTER), DoorS(door[4]) .. "; " .. Mouths());
		}
		if (Seg(4) && tt == 3) Check("musicAfter", c.playing == "D_ROMER2", c.playing);
		// 1, 2: the ten-year door, taken AFTER in the south hall, hung in its frame there
		if (At()) { Pose(mo, ten.pos.x + 40, ten.pos.y, 180); ten.Used(mo); }
		if (At()) Check("m1TenTaken", h.carried == ten, SaidNow());
		if (At()) { PoseAt(mo, TEN_A, 40); PressUse(mo); }
		if (At()) Check("m2TenHungAfter", ten.frame == F(TEN_A) && LinkedTo(TEN_A, TEN_E) && LinkedTo(TEN_E, TEN_A), SaidNow());
		Walk(mo, "tenToTheEve", TEN_A, TEN_E, 30);
		if (Seg(4) && tt == 3) Check("musicEve", c.playing == "AJM_EMY3" && TimeOf(mo) == AjarHinge.EVE, c.playing);
		// the eve: through doorway 1 (the night room's door hangs there) into the night room, its passage, the corridor,
		// the red door's arch, the cellar: door 1
		Walk(mo, "eveD1ToNightRoom", EF + 1, EX + 4, 30);
		// (id's torch, thing 395, stands in the passage's mouth at (-192, 1456): every walk passes it at x -232)
		Go("eveNightRoomToCellar", "-232,1600;-232,1500;-232,1420;-100,1380;200,1380", 2, 240, 200, 1380);
		if (At()) { Pose(mo, door[1].pos.x - 40, door[1].pos.y, 0); door[1].Used(mo); }
		if (At()) Check("m3Take1InCellar", h.carried == door[1], SaidNow());
		Go("eveCellarToNightRoom", "-100,1380;-232,1420;-232,1500;-232,1600;-360,1664", 2, 240, -360, 1664);
		Walk(mo, "eveNightRoomToSouthHall", EX + 4, EF + 1, 30, 48);
		// (a door hung in a frame that opens onto somewhere is taken at its leaf: USE at the open doorway goes through
		// it, as in the lab)
		if (At()) UseLeaf(mo, door[4]);
		if (At()) Check("m4Hang1InD1TakingH", door[1].frame == F(EF + 1) && h.carried == door[4] && !LinkedTo(EF + 1, EX + 1) && hg.afterState[1] == AjarHinge.S_DOOM_OWN, SaidNow());     // (its own doorway: plain, no portal)
		Walk(mo, "eveD1ToCentralHall", EF + 1, EX + 1, 30);
		if (At()) UseAt(mo, EF + 2, 32);
		if (At()) Check("m5HangHInD2", door[4].frame == F(EF + 2) && !h.carried && LinkedTo(EF + 2, EX + 4), SaidNow());
		if (At()) { Pose(mo, door[2].pos.x, door[2].pos.y - 40, 90); door[2].Used(mo); }
		if (At()) Check("m6Take2InCentralHall", h.carried == door[2], SaidNow());
		if (At()) UseLeaf(mo, door[4]);
		if (At()) Check("m7Hang2InD2TakingH", door[2].frame == F(EF + 2) && h.carried == door[4] && !LinkedTo(EF + 2, EX + 2) && hg.afterState[2] == AjarHinge.S_DOOM_OWN, SaidNow());
		// to the night room with H: doorway 2 into the north-east rooms, lift 70 down to the cellar, the corridor
		Walk(mo, "eveD2ToNorthEast", EF + 2, EX + 2, 30);
		if (At()) { PoseT(mo, 2, 672, 990, 90); PressUse(mo); }
		if (Seg(60) && tt == 59) Check("eveLift70Down", abs(mo.pos.z - -120) < 2, Where(mo));
		Go("eveLiftToNightRoom", "672,1330;200,1380;-100,1380;-232,1420;-232,1500;-232,1600;-200,1664", 2, 330, -200, 1664);
		if (At()) PoseAt(mo, BR_E, 40);
		if (At()) PressUse(mo);
		if (At())
		{
			AjarDoor o = F(BR_A).door;
			Check("m8HangHInBareDoorway", door[4].frame == F(BR_E) && !h.carried && LinkedTo(BR_E, EX + 4), SaidNow());
			Check("wayOutBuiltAfter", o && o.IsOld() && o.oldOf == door[4] && h.wayOutBuilt && AllExit(AjarHinge.AFTER) && NoneExit(AjarHinge.EVE), DoorS(o) .. "; " .. Mouths());
		}
		// to the closet under the octagon: back to the cellar, the lift up (walked over in the cellar), the north-east
		// rooms, doorway 2 to the central hall, the west arm, room 8's stairs down, arch 24
		Go("eveNightRoomToLift", "-232,1600;-232,1500;-232,1420;-100,1380;200,1380;640,1330;672,1250;760,1150", 2, 370, 760, 1150);
		if (Seg(200) && tt == 199) Check("eveLift70Up", abs(mo.pos.z) < 2, Where(mo));
		Walk(mo, "eveNorthEastToCentralHall", EX + 2, EF + 2, 30);
		if (At()) PoseT(mo, 2, -1200, -64, 180);
		Go("eveStairsDownToRoom8", "-1312,-64;-1376,-64;-1440,-64;-1440,30;-1440,100;-1440,250;-1440,350;-1376,410;-1376,500", 2, 310, -1376, 500);
		Go("eveArch24ToCloset30", "-1180,480;-1060,480", 2, 90, -1060, 480);
		if (At()) { Pose(mo, door[3].pos.x - 40, door[3].pos.y, 0); door[3].Used(mo); }
		if (At()) Check("m9Take3InCloset", h.carried == door[3], SaidNow());
		Go("eveCloset30ToRoom8", "-1180,480;-1280,560", 2, 90, -1280, 560);
		if (At()) UseAt(mo, EF + 3, 32);
		if (At()) Check("m10Hang3InD3", door[3].frame == F(EF + 3) && !h.carried && LinkedTo(EF + 3, EX + 3) == false && hg.afterState[3] == AjarHinge.S_DOOM_OWN, SaidNow() .. "; " .. Line_(EF + 3));
		if (At())
		{
			Check("layoutAtTheEnd", door[1].frame == F(EF + 1) && door[2].frame == F(EF + 2) && door[3].frame == F(EF + 3) && door[4].frame == F(BR_E)
				&& hg.afterState[1] == AjarHinge.S_DOOM_OWN && hg.afterState[2] == AjarHinge.S_DOOM_OWN && hg.afterState[3] == AjarHinge.S_DOOM_OWN, "");
		}
		// back to the south hall on the eve: the stairs up, the hall, doorway 1 (door 1 home: the plain doorway)
		Go("eveRoom8UpTheStairs", "-1376,500;-1376,410;-1440,350;-1440,250;-1440,100;-1440,30;-1440,-64;-1376,-64;-1312,-64;-1220,-64", 2, 310, -1220, -64);
		Go("eveWestArmToHall", "-1100,-100;-576,-300", 2, 170, -576, -300);
		Walk(mo, "eveCentralHallToSouthHall", EX + 1, EF + 1, 30);
		if (At()) PoseAt(mo, TEN_E, 48);
		Walk(mo, "tenBackToAfter", TEN_E, TEN_A, 30);
		// AFTER: doorway 1 (door 1 home: id's door), doorway 2 (door 2 home), id's lift 70, the red door with the red
		// skull, the corridor, the night room: into the brass frame's mouth
		if (At()) UseAt(mo, AF + 1, 32);
		if (Seg(40) && tt == 39) Check("afterD1Opens", Opening(DoorSec(AF + 1)) >= 56 && !L(AF + 1).getPortalDestination(), String.Format("open %.0f", Opening(DoorSec(AF + 1))));
		Walk(mo, "afterD1ToCentralHall", AF + 1, AX + 1, 30);
		if (At()) UseAt(mo, AF + 2, 32);
		if (Seg(40) && tt == 39) Check("afterD2Opens", Opening(DoorSec(AF + 2)) >= 56, String.Format("open %.0f", Opening(DoorSec(AF + 2))));
		Walk(mo, "afterD2ToNorthEast", AF + 2, AX + 2, 30);
		// the three skulls where id put them: the yellow in its vault (a pose into it); doorway 3 (door 3 home: id's
		// door) opened with it, walked; the blue beyond; the blue door, switch 727 by a real USE through it, the red on
		// block 50 come down to 8
		if (At()) { PoseT(mo, 1, 1376, -2144, 0); WalkTo(1440 + SHIFT, -2144); }
		if (Seg(30) && tt == 29) Check("afterYellowSkullTaken", mo.CountInv("YellowSkull") > 0, Where(mo));
		if (At()) UseAt(mo, AF + 3, 32);
		if (Seg(40) && tt == 39) Check("afterD3OpensWithYellow", Opening(DoorSec(AF + 3)) >= 56 && !LinkedTo(AF + 3, AX + 3), String.Format("open %.0f", Opening(DoorSec(AF + 3))));
		Walk(mo, "afterD3Through", AF + 3, AX + 3, 30);
		if (At()) { PoseT(mo, 1, -1344, 1728, 0); WalkTo(-1280 + SHIFT, 1728); }
		if (Seg(30) && tt == 29) Check("afterBlueSkullTaken", mo.CountInv("BlueSkull") > 0, Where(mo));
		if (At()) { PoseT(mo, 1, 992, 236, 90); PressUse(mo); }
		if (Seg(50) && tt == 49) { Info(String.Format("the blue door: open %.0f", Opening(level.PointInSector(A(992, 276))))); PoseT(mo, 1, 992, 266, 90); PressUse(mo); }
		if (At()) Check("afterSwitch727ByUse", lv.redGuards == 1, String.Format("guards %d lowered %d", lv.redGuards, lv.redLowered));
		if (Seg(200) && tt == 199) Check("afterBlock50At8", abs(FloorOf(A(992, -64)) - 8) < 0.5, String.Format("50 at %.0f", FloorOf(A(992, -64))));
		// (block 50 is id's knights' pen, held still here: the skull is taken from where it lies, a step east)
		if (At()) { PoseT(mo, 1, 1022, -32, 0); Keys(WALKKEY); }
		if (Seg(3) && tt == 2) Keys();
		if (Seg(30) && tt == 29) Check("afterRedSkullTaken", mo.CountInv("RedSkull") > 0, Where(mo));
		if (At()) { PoseT(mo, 1, 672, 990, 90); PressUse(mo); }
		if (Seg(160) && tt == 159) Check("afterLift70Down", abs(mo.pos.z - -120) < 2, Where(mo));
		// (AFTER id's arch-vile, thing 222, held still at (0, 1408) in the cellar: walks pass south of it, at y 1366)
		Go("afterLiftToRedDoor", "672,1330;480,1366;200,1366;-90,1366", 1, 230, -90, 1366);
		if (At()) { Pose(mo, (-90 + SHIFT), 1408, 180); PressUse(mo); }
		if (Seg(40) && tt == 39) Check("afterRedDoorOpens", Opening(level.PointInSector(A(-132, 1408))) >= 56, String.Format("open %.0f", Opening(level.PointInSector(A(-132, 1408)))));
		if (At()) Path("-232,1408;-232,1500;-232,1600;-200,1664;-60,1664", 1);
		if (Seg(200) && tt == 199) Check("intoTheBrassFrameEndsTheLevel", false, Where(mo) .. "; " .. Mouths());
	}

	// === MODE=2: AFTER as the level begins =========================================================================
	int monsterAt;
	void AfterAtStart(Actor mo)
	{
		if (At())
		{
			Check("afterDoorway1Moved", hg.afterState[1] == AjarHinge.S_MOVED && hg.afterOwner[1] == 4 && Opening(DoorSec(AF + 1)) < 1 && L(AF + 1).special == 12 && L(AX + 4).special == 12
				&& Walled(AX + 4, "AJHB5"), Line_(AF + 1) .. "; " .. Line_(AX + 4));
			Check("afterDoorways23Sealed", hg.afterState[2] == AjarHinge.S_SEALED && hg.afterState[3] == AjarHinge.S_SEALED && Walled(AF + 2, "AJHSEAL") && Walled(AF + 3, "AJHSEAL")
				&& Walled(AX + 2, "AJHSEAL") && Walled(AX + 3, "AJHSEAL"), Line_(AF + 2) .. "; " .. Line_(AX + 2) .. "; " .. Line_(AF + 3) .. "; " .. Line_(AX + 3));
			Check("afterDoor1FarFaceSealed", Walled(AX + 1, "AJHSEAL"), Line_(AX + 1) .. " (door 1 leans on the eve: AFTER it hangs nowhere)");
			Check("afterBrassFrameEmpty", !F(BR_A).door && Walled(BR_A) && NoneExit(AjarHinge.AFTER), Line_(BR_A) .. "; " .. Mouths());
		}
		Stopped(mo, "afterDoorway2Stops", AF + 2);
		Stopped(mo, "afterDoorway3Stops", AF + 3);
		Stopped(mo, "afterDoorway2StopsFromItsRoom", AX + 2);
		// door 114's old self: id's door by USE, onto the night room
		if (At()) UseAt(mo, AF + 1, 32);
		if (Seg(40) && tt == 39) Check("afterD114OpensOntoNightRoom", Opening(DoorSec(AF + 1)) >= 56 && LinkedTo(AF + 1, AX + 4) && LinkedTo(AX + 4, AF + 1), String.Format("open %.0f; ", Opening(DoorSec(AF + 1))) .. Line_(AF + 1));
		Walk(mo, "afterD114ToNightRoom", AF + 1, AX + 4, 30);
		if (At()) Check("afterInTheNightRoom", TimeOf(mo) == AjarHinge.AFTER && abs(mo.pos.z - -128) < 1 && mo.pos.x > (-448 + SHIFT) && mo.pos.x < (-128 + SHIFT) && mo.pos.y > 1536 && mo.pos.y < 1792, Where(mo));
		Walk(mo, "afterNightRoomToD114", AX + 4, AF + 1, 30);
		// from the night room on foot: the passage, the corridor; the red door from behind (no skull asked)
		if (At()) PoseT(mo, 1, -300, 1664, 0);
		Go("afterNightRoomToCorridor", "-232,1600;-232,1500;-232,1420;-170,1408", 1, 170, -170, 1408);
		if (At()) { PoseT(mo, 1, -170, 1408, 0); PressUse(mo); }
		if (Seg(40) && tt == 39) Check("afterRedDoorFromBehind", Opening(level.PointInSector(A(-132, 1408))) >= 56, String.Format("open %.0f", Opening(level.PointInSector(A(-132, 1408)))));
		Go("afterCorridorToCellar", "-100,1366;48,1366", 1, 90, 48, 1366);
		// the red door from the cellar's side, shut again, no skull in hand: refused
		if (Seg(160) && tt == 159) { Info(String.Format("the red door before the cellar's USE: open %.0f", Opening(level.PointInSector(A(-132, 1408))))); Pose(mo, (-128 + SHIFT + 32), 1408, 180); PressUse(mo); }
		if (Seg(40) && tt == 39) Check("afterRedDoorFromCellarRefusesNoSkull", !mo.CountInv("RedSkull") && Opening(level.PointInSector(A(-132, 1408))) < 1, String.Format("open %.0f", Opening(level.PointInSector(A(-132, 1408)))));
		// the cellar's teleporter (827) to 54, and from there into the central hall (line 524 opens the bars 55)
		if (At()) { PoseT(mo, 1, 48, 1430, 90); Keys(WALKKEY); }
		if (Seg(20) && tt == 19) { Keys(); Check("afterCellarTeleporterTo54", mo.pos.x > (1480 + SHIFT) && mo.pos.x < (1728 + SHIFT) && mo.pos.y > -128 && mo.pos.y < 320, Where(mo)); }
		if (At()) PoseT(mo, 1, 1664, 192, 180);
		Go("after54ToTheHall", "1560,100;1400,64;1200,0", 1, 230, 1200, 0, 64);
		// the breach: both ways by the player
		if (At()) PoseT(mo, 1, -320, -520, 90);
		Go("afterBreachNorth", "-320,-300", 1, 70, -320, -300);
		Go("afterBreachSouth", "-320,-520", 1, 70, -320, -520);
		if (At()) Info(String.Format("the breach: floor %.0f, ceiling %.0f, light %d", FloorOf(A(-320, -416)), CeilOf(A(-320, -416)), level.PointInSector(A(-320, -416)).lightlevel));
		// ... and by a monster, each way: an imp after the player through it
		if (At()) { mo.player.cheats &= ~CF_NOTARGET; PoseT(mo, 1, -320, -700, 90); ActiveImp(A(-320, -250), 270, mo); monsterAt = 0; }
		if (Seg(200))
		{
			if (imp && imp.health > 0) { imp.target = mo; if (!monsterAt && imp.pos.y < -448) monsterAt = tic; }
			if (tt == 199) Check("afterBreachMonsterSouth", monsterAt > 0, String.Format("through at %d; imp %s", monsterAt, Where(imp)));
		}
		if (At()) { PoseT(mo, 1, -320, -150, 270); ActiveImp(A(-320, -600), 90, mo); monsterAt = 0; }
		if (Seg(200))
		{
			if (imp && imp.health > 0) { imp.target = mo; if (!monsterAt && imp.pos.y > -384) monsterAt = tic; }
			if (tt == 199) { Check("afterBreachMonsterNorth", monsterAt > 0, String.Format("through at %d; imp %s", monsterAt, Where(imp))); mo.player.cheats |= CF_NOTARGET; if (imp) imp.Destroy(); }
		}
		// the eve: the wall is whole there
		if (At()) { PoseT(mo, 2, -320, -520, 90); Keys(WALKKEY); }
		if (Seg(40) && tt == 39) { Keys(); Check("eveNoBreach", mo.pos.y < -448 && mo.pos.y > -470 && TimeOf(mo) == AjarHinge.EVE, Where(mo)); }
		if (At()) { PoseT(mo, 2, -320, -300, 270); Keys(WALKKEY); }
		if (Seg(40) && tt == 39) { Keys(); Check("eveNoBreachFromTheHall", mo.pos.y > -384 && mo.pos.y < -360, Where(mo)); }
	}

	// === MODE=3: the rules =========================================================================================
	double z50;
	void Rules(Actor mo)
	{
		// hung, taken, swapped on the eve only; nothing AFTER comes off its hinges
		if (At()) { Carry(door[1]); UseAt(mo, AF + 1, 32); }
		if (At()) Check("afterNothingComesOff", h.carried == door[1] && F(AF + 1).door && F(AF + 1).door.oldOf == door[4] && Said("Ten years on its hinges"), SaidNow());
		if (At()) { h.said = ""; hg.afterSaidAt = 0; UseAt(mo, AX + 4, 32); }
		if (At()) Check("afterNothingComesOffNightRoom", h.carried == door[1] && Said("Ten years on its hinges"), SaidNow());
		if (At()) Pose(mo, ten.pos.x + 40, ten.pos.y, 180);
		// a wide door in hand: the ten-year frame stops it, at both times; empty hands pass
		if (At()) { AjarDoor keep = h.carried; h.carried = null; ten.Used(mo); h.UseFrame(F(TEN_A), mo); h.carried = keep; Info("ten-year door: " .. DoorS(ten)); }
		Stopped(mo, "wideStoppedAtTenAfter", TEN_A);
		if (At()) Check("wideStillAfter", TimeOf(mo) == AjarHinge.AFTER && hg.narrowSays >= 1, Where(mo) .. "; " .. SaidNow());
		if (At()) { h.UseFrame(F(EF + 2), mo); Check("door1HungInD2ByScript", door[1].frame == F(EF + 2) && !h.carried, SaidNow()); }
		Walk(mo, "emptyHandsPassTen", TEN_A, TEN_E, 30);
		if (At()) Carry(door[1]);
		Stopped(mo, "wideStoppedAtTenEve", TEN_E);
		// the ten-year door does not hang in a hinge doorway (no twin there for it: NO_TENYEAR)
		if (At()) { h.UseFrame(F(EF + 2), mo); h.carried = null; AjarDoor t = ten; Carry(t); UseAt(mo, EF + 3, 32); }
		if (At()) Check("tenRefusesHingeDoorway", h.carried == ten && !F(EF + 3).door, SaidNow());
		if (At()) { h.UseFrame(F(TEN_E), mo); h.carried = null; }
		// an empty doorway: a wall on the eve, sealed AFTER (doorway 3)
		if (At()) Check("emptyDoorwayWallEve", Walled(EF + 3) && Walled(EX + 3), Line_(EF + 3) .. "; " .. Line_(EX + 3));
		Stopped(mo, "emptyDoorwayStopsEve", EF + 3);
		if (At()) Check("emptyDoorwaySealedAfter", Walled(AF + 3, "AJHSEAL") && Walled(AX + 3, "AJHSEAL"), Line_(AF + 3));
		// the lock stays with the doorway: door 2 in doorway 3 on the eve; AFTER doorway 3 asks the yellow skull from both faces
		if (At()) { HangIn(door[2], EF + 3, mo); h.carried = null; }
		if (At()) Check("eveDoor2InD3NoLock", door[2].frame == F(EF + 3) && LinkedTo(EF + 3, EX + 2), SaidNow());
		Walk(mo, "eveD3NoSkull", EF + 3, EX + 2, 30);
		if (At()) { Check("afterD3Moved2", hg.afterState[3] == AjarHinge.S_MOVED && hg.afterOwner[3] == 2 && L(AX + 2).special == 13 && L(AX + 2).args[3] == L(AF + 3).args[3], Line_(AF + 3) .. "; " .. Line_(AX + 2)); UseAt(mo, AF + 3, 32); }
		if (Seg(40) && tt == 39) Check("afterD3LockedFromRoom8", Opening(DoorSec(AF + 3)) < 1, String.Format("open %.0f", Opening(DoorSec(AF + 3))));
		if (At()) UseAt(mo, AX + 2, 32);
		if (Seg(40) && tt == 39) Check("afterD3LockedFromDoor2sRoom", Opening(DoorSec(AF + 3)) < 1 && Walled(AX + 2), String.Format("open %.0f; ", Opening(DoorSec(AF + 3))) .. Line_(AX + 2));
		if (At()) { mo.GiveInventory("YellowSkull", 1); UseAt(mo, AF + 3, 32); }
		if (Seg(40) && tt == 39) Check("afterD3OpensWithSkull", Opening(DoorSec(AF + 3)) >= 56 && LinkedTo(AF + 3, AX + 2), String.Format("open %.0f", Opening(DoorSec(AF + 3))));
		Walk(mo, "afterD3ToDoor2sRoom", AF + 3, AX + 2, 30);
		if (Seg(260) && tt == 259) { UseAt(mo, AX + 2, 32); }
		if (Seg(40) && tt == 39) Check("afterD3OpensFromDoor2sRoomWithSkull", Opening(DoorSec(AF + 3)) >= 56 && LinkedTo(AX + 2, AF + 3), String.Format("open %.0f", Opening(DoorSec(AF + 3))));
		// switch 804 (door 27 from inside 47): inert while door 3 is not home (door 2's old self there: id's door, shut)
		if (At()) mo.TakeInventory("YellowSkull", 1);
		if (Seg(300) && tt == 299) { Info(String.Format("doorway 3 AFTER before 804: open %.0f", Opening(DoorSec(AF + 3)))); Pose(mo, (-1536 + SHIFT), 1950, 90); PressUse(mo); }
		if (Seg(60) && tt == 59) Check("switch804InertDoor3Away", lv.insideRefused == 1 && Opening(DoorSec(AF + 3)) < 1, String.Format("refused %d; doorway 3 open %.0f; %s", lv.insideRefused, Opening(DoorSec(AF + 3)), Where(mo)));
		if (At()) { HangIn(door[3], EF + 3, mo); h.carried = null; }
		if (Seg(2) && tt == 1) { Check("door3HomeDoomOwn", hg.afterState[3] == AjarHinge.S_DOOM_OWN, AjarHinge.stateNames[hg.afterState[3]]); Pose(mo, (-1536 + SHIFT), 1950, 90); PressUse(mo); }
		if (Seg(60) && tt == 59) Check("switch804WorksDoor3Home", lv.insideLet == 1 && Opening(DoorSec(AF + 3)) >= 56, String.Format("let %d; doorway 3 open %.0f", lv.insideLet, Opening(DoorSec(AF + 3))));
		// switch 727: the four blocks still up (as the level begins): the guard lowers them, block 50 ends at 8
		if (At()) { mo.GiveInventory("BlueSkull", 1); PoseT(mo, 1, 992, 236, 90); PressUse(mo); }
		if (Seg(50) && tt == 49) { Info(String.Format("the blue door: open %.0f", Opening(level.PointInSector(A(992, 276))))); PoseT(mo, 1, 992, 266, 90); PressUse(mo); }
		if (At())
		{
			// (a USE from the doorway meets the blue door's own line first: if it did not reach 727, 727 set off as USE
			// from its front by the engine's own activation, the hook map27.zs uses the same)
			Info(String.Format("727 by a real USE through the blue door: %s", lv.redGuards ? "reached" : "not reached"));
			if (!lv.redGuards) lv.redSwitch.Activate(mo, 0, SPAC_Use);
		}
		if (Seg(200) && tt == 199)
		{
			z50 = FloorOf(A(992, -64));
			Check("switch727BlocksUpGuarded", lv.redGuards == 1 && lv.redLowered == 4 && abs(z50 - 8) < 0.5, String.Format("guards %d lowered %d; block 50 at %.0f; 58 %.0f 52 %.0f 51 %.0f 60 %.0f", lv.redGuards, lv.redLowered, z50,
				FloorOf(A(864, -192)), FloorOf(A(1120, -192)), FloorOf(A(1120, 64)), FloorOf(A(864, 64))));
		}
		// ... and again with two of them down already (put back by script: block 50 up, 58 and 52 down, 51 and 60 up,
		// 727's special as id gave it): the guard lowers the two still up, block 50 again at 8
		if (At())
		{
			Sector s50 = level.PointInSector(A(992, -64));
			// (MoveFloor's destination is the plane's distance, not a height)
			s50.MoveFloor(4096, s50.floorplane.PointToDist(s50.centerspot, 192), -1, 1, false, true);
			Sector s51 = level.PointInSector(A(1120, 64)), s60 = level.PointInSector(A(864, 64));
			s51.MoveFloor(4096, s51.floorplane.PointToDist(s51.centerspot, 128), -1, 1, false, true);
			s60.MoveFloor(4096, s60.floorplane.PointToDist(s60.centerspot, 128), -1, 1, false, true);
			Line sw = lv.redSwitch;
			sw.special = 242; sw.args[0] = 10032; sw.args[1] = 32; sw.args[2] = 136;
			Info(String.Format("put back: 50 %.0f, 58 %.0f, 52 %.0f, 51 %.0f, 60 %.0f", FloorOf(A(992, -64)), FloorOf(A(864, -192)), FloorOf(A(1120, -192)), FloorOf(A(1120, 64)), FloorOf(A(864, 64))));
			sw.Activate(mo, 0, SPAC_Use);
		}
		if (Seg(200) && tt == 199)
		{
			z50 = FloorOf(A(992, -64));
			Check("switch727TwoUpGuarded", lv.redGuards == 2 && lv.redLowered == 6 && abs(z50 - 8) < 0.5, String.Format("guards %d lowered %d; block 50 at %.0f", lv.redGuards, lv.redLowered, z50));
			mo.TakeInventory("BlueSkull", 1);
		}
		// the night room's door in the bare doorway on the eve: the room opens onto itself and nothing ends; AFTER its
		// old self in the brass frame: the way out
		if (At()) { HangIn(door[4], BR_E, mo); h.carried = null; }
		if (Seg(2) && tt == 1)
		{
			AjarDoor o = F(BR_A).door;
			Check("hInBareDoorwayEve", door[4].frame == F(BR_E) && LinkedTo(BR_E, EX + 4) && LinkedTo(EX + 4, BR_E) && NoneExit(AjarHinge.EVE), Line_(BR_E) .. "; " .. Mouths());
			Check("hOldSelfInBrassAfterWayOut", o && o.IsOld() && o.oldOf == door[4] && h.wayOutBuilt && AllExit(AjarHinge.AFTER), DoorS(o) .. "; " .. Mouths());
		}
		Walk(mo, "eveBareDoorwayOntoItself", BR_E, EX + 4, 30);
		if (At()) Check("eveEndsNothing", TimeOf(mo) == AjarHinge.EVE, Where(mo));
		Walk(mo, "eveOntoItselfBack", EX + 4, BR_E, 30);
		// taken down again: no way out; another door in the brass frame (door 2): onto its own room at both times
		if (At()) { Carry(door[4]); h.carried = null; HangIn(door[2], BR_E, mo); h.carried = null; }
		if (Seg(2) && tt == 1) Check("door2InBrassFrame", door[2].frame == F(BR_E) && LinkedTo(BR_E, EX + 2) && LinkedTo(BR_A, AX + 2) && !h.wayOutBuilt && NoneExit(AjarHinge.AFTER), Line_(BR_E) .. "; " .. Line_(BR_A) .. "; " .. Mouths());
		Walk(mo, "eveBrassToDoor2sRoom", BR_E, EX + 2, 30);
		if (At()) PoseAt(mo, BR_A, 48);
		Walk(mo, "afterBrassToDoor2sRoom", BR_A, AX + 2, 30);
		if (At()) Check("noEndThroughAnotherDoor", TimeOf(mo) == AjarHinge.AFTER, Where(mo));
	}

	// === MODE=4: the eve's house ===================================================================================
	double z28;
	void Arch(string name, double x1, double y1, double x2, double y2)
	{
		if (At()) PoseT(players[consoleplayer].mo, 2, x1, y1, VectorAngle(x2 - x1, y2 - y1));
		Go(name .. "There", String.Format("%.0f,%.0f", x2, y2), 2, 60, x2, y2, 24);
		Go(name .. "Back", String.Format("%.0f,%.0f", x1, y1), 2, 60, x1, y1, 24);
	}
	void Inert(string name, double x1, double y1, double x2, double y2)
	{
		if (At()) PoseT(players[consoleplayer].mo, 2, x1, y1, VectorAngle(x2 - x1, y2 - y1));
		Go(name, String.Format("%.0f,%.0f", x2, y2), 2, 40, x2, y2, 24);
	}
	void EveHouse(Actor mo)
	{
		if (At())
		{
			Check("eveNothingCounted", monstersEve == 0 && itemsEve == 0, String.Format("monsters %d items %d on the eve; level totals: monsters %d items %d secrets %d", monstersEve, itemsEve, level.total_monsters, level.total_items, level.total_secrets));
			Check("eveBlock97Down", abs(FloorOf(E(-576, -2240))) < 0.5, String.Format("%.0f", FloorOf(E(-576, -2240))));
			Check("eveClosetsOpen", Opening(level.PointInSector(E(-1668, -64))) >= 56 && Opening(level.PointInSector(E(-1584, 1280))) >= 56 && Opening(level.PointInSector(E(-2000, -960))) >= 56,
				String.Format("13 %.0f, 46 %.0f, 130 %.0f", Opening(level.PointInSector(E(-1668, -64))), Opening(level.PointInSector(E(-1584, 1280))), Opening(level.PointInSector(E(-2000, -960)))));
			Check("eveStairsBuilt", abs(FloorOf(E(-1312, 352)) - -120) < 0.5 && abs(FloorOf(E(-1440, 350)) - -112) < 0.5 && abs(FloorOf(E(-1440, 250)) - -104) < 0.5 && abs(FloorOf(E(-1440, 100)) - -96) < 0.5
				&& abs(FloorOf(E(-1504, -32)) - -64) < 0.5 && abs(FloorOf(E(-1440, -64)) - -56) < 0.5 && abs(FloorOf(E(-1376, -64)) - -48) < 0.5,
				String.Format("20 %.0f 21 %.0f 22 %.0f 23 %.0f 15 %.0f 16 %.0f 17 %.0f", FloorOf(E(-1312, 352)), FloorOf(E(-1440, 350)), FloorOf(E(-1440, 250)), FloorOf(E(-1440, 100)), FloorOf(E(-1504, -32)), FloorOf(E(-1440, -64)), FloorOf(E(-1376, -64))));
			int plates = 0;
			let pi = ThinkerIterator.Create("AjarHingePlate");
			Actor pl;
			while (pl = Actor(pi.Next())) if (TimeOf(pl) == AjarHinge.EVE) plates++;
			Check("eveDoorwaysPlates", plates == 6, String.Format("%d plates on the eve (doorways 1 to 3, both faces)", plates));
		}
		// every arch, both ways
		Arch("arch24", -1180, 480, -1060, 480);
		Arch("arch18", -1240, -64, -1376, -64);
		Arch("arch82", -180, 1380, -90, 1380);
		Arch("arch140", -1696, -1640, -1696, -1540);
		Arch("arch142", -1696, -1880, -1696, -1980);
		Arch("arch155", 1180, -1900, 1320, -1950);
		if (At()) PoseT(mo, 2, 992, 230, 90);
		Go("arch64Into", "992,290", 2, 60, 992, 271, 8);
		// block 97 walked over; the stairs walked both ways
		Arch("block97", -576, -2150, -576, -2290);
		if (At()) PoseT(mo, 2, -1240, -64, 180);
		Go("stairsDown", "-1312,-64;-1376,-64;-1440,-64;-1440,30;-1440,100;-1440,250;-1440,350;-1376,410;-1376,500", 2, 310, -1376, 500);
		Go("stairsUp", "-1376,410;-1440,350;-1440,250;-1440,100;-1440,30;-1440,-64;-1376,-64;-1312,-64;-1240,-64", 2, 310, -1240, -64);
		// lift 70: from above (its switch, line 7), and called from the cellar (line 476 walked over)
		if (At()) { PoseT(mo, 2, 672, 990, 90); PressUse(mo); }
		if (Seg(60) && tt == 59) Check("lift70DownFromAbove", abs(mo.pos.z - -120) < 2, Where(mo));
		Go("lift70ToCellar", "672,1330", 2, 90, 672, 1330);
		if (Seg(160) && tt == 159) Check("lift70BackUp", abs(FloorOf(E(760, 1150))) < 0.5, String.Format("%.0f", FloorOf(E(760, 1150))));
		if (At()) PoseT(mo, 2, 672, 1330, 270);
		Go("lift70CalledFromCellar", "672,1250;760,1150", 2, 90, 760, 1150);
		if (Seg(200) && tt == 199) Check("lift70RidesUp", abs(mo.pos.z) < 2, Where(mo));
		Go("lift70OffAtTheTop", "900,1150", 2, 60, 900, 1150);
		// the teleporters do nothing on the eve
		Inert("teleport827Inert", 32, 1430, 32, 1500);
		Inert("teleport537Inert", 288, 1180, 288, 1250);
		Inert("teleport752Inert", -1280, 1180, -1280, 1280);
		Inert("teleport753Inert", -1180, 1280, -1280, 1280);
		Inert("teleport754Inert", -1280, 1380, -1280, 1280);
		Inert("teleport755Inert", -1380, 1280, -1280, 1280);
		Inert("teleport932Inert", -576, -2150, -576, -2280);
		// the octagon: its switch does nothing (from 29, the octagon's side)
		if (At()) { PoseT(mo, 2, -930, 480, 180); z28 = FloorOf(E(-704, 448)); PressUse(mo); }
		if (Seg(120) && tt == 119) Check("octagonInert", abs(FloorOf(E(-704, 448)) - z28) < 0.5 && z28 == 0, String.Format("28 at %.0f, was %.0f", FloorOf(E(-704, 448)), z28));
		// switch 727 and the red skull's block: nothing
		if (At()) { PoseT(mo, 2, 992, 240, 90); PressUse(mo); }
		if (Seg(120) && tt == 119) Check("switch727InertEve", abs(FloorOf(E(992, -64)) - 192) < 0.5, String.Format("50 at %.0f", FloorOf(E(992, -64))));
	}

	// === MODE=5: company ===========================================================================================
	const MON_KINDS = 14;
	string MonName(int k)
	{
		static const string n[] = { "Zombieman", "ShotgunGuy", "ChaingunGuy", "DoomImp", "Demon", "Spectre", "LostSoul", "Revenant", "Fatso", "Arachnotron", "HellKnight", "BaronOfHell", "Archvile", "PainElemental" };
		return n[k];
	}
	int Want(int k, int sk)
	{
		// id's MAP27 by class (tools/map_vacant.py counts, from the IWAD's flags): skills 1-2, 3, 4-5
		static const int easy[] = { 15, 3, 4, 9, 2, 4, 0, 5, 4, 1, 5, 0, 0, 1 };
		static const int mid[] = { 18, 12, 7, 14, 15, 7, 3, 13, 8, 3, 13, 1, 2, 2 };
		static const int hard[] = { 18, 22, 11, 21, 16, 9, 7, 21, 13, 4, 21, 1, 2, 4 };
		return sk <= 1 ? easy[k] : sk == 2 ? mid[k] : hard[k];
	}
	int openedAt27;
	void Company27(Actor mo)
	{
		if (At())
		{
			int sk = G_SkillPropertyInt(SKILLP_ACSReturn);
			bool ok = true;
			string s = "";
			int total = 0;
			for (int k = 0; k < MON_KINDS; k++)
			{
				int i = monClass.Find(MonName(k));     // (monClass: a dynamic array)
				int got = i < monClass.Size() ? monCount[i] : 0;
				total += got;
				if (got != Want(k, sk)) ok = false;
				s = s .. String.Format("%s %d/%d ", MonName(k), got, Want(k, sk));
			}
			for (int i = 0; i < monClass.Size(); i++)
			{
				bool known = false;
				for (int k = 0; k < MON_KINDS; k++) if (MonName(k) == monClass[i]) known = true;
				if (!known) { ok = false; s = s .. "other " .. monClass[i] .. String.Format(" %d ", monCount[i]); }
			}
			Check("monstersAsIdsForTheSkill", ok, String.Format("skill %d, %d monsters AFTER: ", sk, total) .. s);
			int wantItems = sk <= 1 ? 206 : 218;
			Check("itemsAsIds", itemsAfter == wantItems && itemsEve == 0, String.Format("AFTER %d (id's %d), the eve %d", itemsAfter, wantItems, itemsEve));
			Check("noMonstersOnTheEve", monstersEve == 0, String.Format("%d", monstersEve));
		}
		// a monster opens an old door and follows: door 2 into doorway 1 on the eve (H in hand); AFTER doorway 1 is door
		// 2's old self onto the north-east rooms. The player through it; the door shuts; an imp in the south hall opens it
		// and comes through after him
		if (At()) { Carry(door[4]); h.carried = null; HangIn(door[2], EF + 1, mo); h.carried = null; }
		if (Seg(2) && tt == 1) Check("door2OldSelfInD1", hg.afterState[1] == AjarHinge.S_MOVED && hg.afterOwner[1] == 2, AjarHinge.stateNames[hg.afterState[1]]);
		if (At()) UseAt(mo, AF + 1, 32);
		if (Seg(30) && tt == 29) Into(mo, AF + 1, 48);
		if (Seg(30) && tt == 29) { Keys(); Check("playerThroughOldDoor", Past(AX + 2, mo.pos.xy) < 0 && Near(mo, AX + 2, 200), Where(mo)); PoseV(mo, Off(AX + 2, 200), InAngle(AX + 2) + 180); }
		if (Seg(260) && tt == 259) Check("oldDoorShutAgain", Opening(DoorSec(AF + 1)) < 56 && !L(AF + 1).getPortalDestination(), String.Format("open %.0f", Opening(DoorSec(AF + 1))));
		if (At()) { mo.player.cheats &= ~CF_NOTARGET; ActiveImp(Off(AF + 1, 160), InAngle(AF + 1) + 180, mo); openedAt27 = 0; }
		if (Seg(400))
		{
			if (imp && imp.health > 0) { imp.target = mo; if (!openedAt27 && Opening(DoorSec(AF + 1)) > 40) openedAt27 = tic; }
			if (tt == 399)
			{
				Check("monsterOpensOldDoor", openedAt27 > 0, String.Format("opened at %d", openedAt27));
				Check("monsterFollowsThrough", imp && Past(AX + 2, imp.pos.xy) < 0 && Near(imp, AX + 2, 260), Where(imp));
				mo.player.cheats |= CF_NOTARGET;
				if (imp) imp.Destroy();
			}
		}
	}

	// === MODE=9: views ============================================================================================
	void V(Actor mo, int n, Vector2 p, double ang, string what, double pitch = 0)
	{
		if (tic == 20 + 70 * n) { Pose(mo, p.x, p.y, ang, pitch); Info(String.Format("view %d: %s; %s", n + 1, what, Where(mo))); }
	}
	void Views27(Actor mo)
	{
		V(mo, 0, A(-640, -2048), 90, "AFTER: the start (id's), the ten-year door's frame to the left");
		V(mo, 1, A(-880, -1700), 180, "AFTER: the ten-year frame in the south hall's west wall, the ten-year door leaning beside it");
		V(mo, 2, Off(AF + 1, 200), InAngle(AF + 1) + 180, "AFTER: doorway 1 (id's 114), the night room's door's old self in it: id's door wearing BIGDOOR6");
		if (tic == 20 + 70 * 3 - 25) { PoseAt(mo, AF + 1, 32); PressUse(mo); }      // (after view 3's picture)
		V(mo, 3, Off(AF + 1, 200), InAngle(AF + 1) + 180, "AFTER: doorway 1 opened: the night room through it");
		V(mo, 4, A(-420, 1664), 0, "AFTER: the night room from its west end: the brass frame (empty) in the east end, candelabra");
		V(mo, 5, A(-320, -620), 90, "AFTER: the breach from the south hall");
		V(mo, 6, A(-320, -200), 270, "AFTER: the breach from the central hall");
		V(mo, 7, Off(AF + 2, 200), InAngle(AF + 2) + 180, "AFTER: doorway 2 sealed (door 2 hangs nowhere AFTER)");
		V(mo, 8, Off(EF + 1, 220, 40), InAngle(EF + 1) + 180, "the eve: doorway 1 with the night room's door hung in it, numeral plate over the mouth");
		V(mo, 9, Off(EX + 1, 160), InAngle(EX + 1) + 180, "the eve: doorway 1 from the central hall: door 1's far face, a wall (AJHB1), its plate");
		V(mo, 10, E(-420, 1664), 0, "the eve: the night room, bare and lit, the bare doorway in its east end");
		V(mo, 11, E(-200, 1408), 0, "the eve: door 1 leaning in the cellar, from the red door's arch");
		V(mo, 12, Off(EX + 1, 64), InAngle(EX + 1), "the eve: door 2 leaning in the central hall, from doorway 1's mouth");
		V(mo, 13, E(-1300, 480), 0, "the eve: door 3 leaning in the closet under the octagon, through arch 24 from room 8");
		V(mo, 14, E(-1300, 560), 225, "the eve: room 8's stairs standing built");
		V(mo, 15, E(-640, -800), 90, "the eve: the central hall, Hell's dressing out, lamps for candles");
		if (tic == 20 + 70 * 16 - 5) { HangIn(door[4], BR_E, mo); h.carried = null; }
		V(mo, 16, E(-400, 1664), 0, "the eve: the night room's door hung in the bare doorway: the room opens onto itself");
		V(mo, 17, A(-400, 1664), 0, "AFTER: its old self in the brass frame: the way out");
		V(mo, 18, Off(EF + 2, 200), InAngle(EF + 2) + 180, "the eve: doorway 2 empty (an empty frame), its numeral");
		cur = 20 + 70 * 18 + 30;
	}
}

