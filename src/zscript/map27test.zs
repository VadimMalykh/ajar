// MAP27 "Vacant Possession"'s tests (tools/map_vacant.py; the rules hinge.zs, the level's own map27.zs; its model
// tools/puzzle27.py).   MAP=MAP27 MODE=n TIMEOUT=600 tools/smoke.sh <dir>
//   1  the model's shortest way, from tic 1 to the end of the level: its twelve moves of doors by real USE, every
//      doorway, portal and the ten-year frame walked; on foot between places by walks where the way is the level's own
//      (the night room's passage, the red door's arch, room 8's stairs, the arch to the closet under the octagon, The
//      Chasm's ledges: out and back on the eve, out AFTER), the player put down within a place elsewhere; AFTER the
//      three skulls taken where id put them (the yellow by a pose into its vault, doorway 3 opened with it onto The
//      Chasm, the ledges walked, the far doorway into the north-west hall, the blue, the blue door and switch 727 by
//      real USE, the red on block 50 come down to 8), the rest walked: doorway 1, doorway 2, id's lift 70, the red
//      door, the corridor, the night room, into the brass frame's mouth: the level ends (levelExited; the done line
//      from WorldUnloaded, with the next map's name).
//   2  AFTER as the level begins: door 114's old self onto the night room, the night room, the corridor, the red door
//      from behind, the cellar teleporter to 54 and back into the hall, doorways 2 and 3 sealed, the breach both ways
//      (the player and a monster), the wall whole on the eve.
//   3  the rules: the lock stays with the doorway, the ten-year frame and a wide door, the night room's door in the
//      bare doorway on the eve and AFTER, another door in the brass frame, switch 804, switch 727's guard, nothing AFTER
//      comes off its hinges, empty doorways.
//   4  the eve's house: every arch both ways, block 97, the stairs, lift 70 both ways, the teleporters, the octagon,
//      switch 727, the closets, nothing on the eve to count.
//   5  id's monsters by class for the skill, the items; a monster opens an old door and follows the player through.
//   6  The Chasm at both times: as the level begins (door 3 on its platform, The Chasm's door in the closet, the far
//      side and the far doorway shut), The Chasm's door taken (its name) and hung in doorway 3, walked both times;
//      music by place; the ledges walked on the eve with a wide door in hand; door 1 in the far doorway (both ways, both
//      times); The Chasm's door carried into The Chasm through door 1 and swapped into the far doorway (The Chasm
//      opens onto itself), swapped back; every pad at both times to corridor 50; a fall into each lava pit at both
//      times to its pad (AFTER not in god mode, from 100: the health on arrival); the nukage harmless on the eve and
//      not AFTER; AFTER id's line 1093 raising pit 54, its ring and pad with it, the pad then done.
//   7  the secret way out from the first tic (the model's ten moves): the ten-year door, door 1 in the brass frame's
//      twin, The Chasm's door in doorway 3, door 3 in the far doorway, the found door taken AFTER and hung in its
//      frame's twin on the eve; its refusals; the ten-year door in the found frame before (refused) and once that
//      frame is empty at both times (it hangs); the lever; AFTER through the gate and the passage: Exit_Secret (MAP34).
//   8  after the found door and the lever (by script), the plain way out built (the twelve moves' layout, by script)
//      and taken AFTER: the level ends to MAPINFO's next.
//   9  views (tools/smoke_MAP27_9.cfg takes the screenshots).
// id's monsters are held still in every mode (Deactivate: dormant); the tests bring their own where they need one. Each
// check is an AJARTEST name=0/1 line; the last line map27Done=1 checks=N failed=M.
// Ids: hinge door n's doorway 130 + n AFTER, 150 + n on the eve (frame faces), its far side 320 + n / 340 + n; the night
// room's door (n 4) has no doorway, its far side 324 / 344 (the night room's west end); the brass frame 210 / 230; the
// ten-year frame 121 / 141; The Chasm's door (n 5) has no doorway, its far side 325 / 345 (line 146 of MAP24, where
// id's blue door stood); the far doorway DK 125 / 145. AFTER is MAP27 + (SHIFT, 0), the eve + (2 SHIFT, 0); The Chasm
// is MAP24 + (KX + SHIFT, KY) AFTER, + (KX + 2 SHIFT, KY) on the eve.

class Map27Test : HingeTest
{
	const BR_A = 210; const BR_E = 230;      // the brass frame AFTER, its twin on the eve (the bare doorway)
	const HOME_MOUTH = 590;
	const CH = 5;                            // The Chasm's door: hinge door 5
	const DK_A = 125; const DK_E = 145;      // The Chasm's far doorway AFTER, on the eve
	const KX = 2048; const KY = 4992;        // The Chasm: MAP24 + (KX + t SHIFT, KY) (map_vacant.CHASM_D)
	Map27 lv;
	Array<double> pathX, pathY;
	int pathI;
	Array<string> monClass;
	Array<int> monCount;
	int itemsAfter, itemsEve, monstersEve;

	bool Testing27() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "MAP27"; }
	Vector2 E(double x, double y) { return (x + 2 * SHIFT, y); }
	Vector2 K(double x, double y, int t) { return (x + KX + t * SHIFT, y + KY); }     // The Chasm (MAP24's numbers)
	void PoseK(Actor mo, int t, double x, double y, double ang) { Pose(mo, x + KX + t * SHIFT, y + KY, ang); }
	// The Chasm's ledges, from corridor 50 at the ledges' mouth to platform 31 (MAP24's numbers): eight wide at the
	// start, round pit 54's ring, along the south edge, round pit 63, the west edge, the arm to the 64 gap, across it
	string Ledge() { return "-1170,-772;-1476,-772;-1476,-516;-2936,-516;-2936,-136;-3232,-136;-3232,448;-3150,448;-2944,448"; }
	string LedgeBack() { return "-3150,448;-3232,448;-3232,-136;-2936,-136;-2936,-516;-1476,-516;-1476,-772;-1170,-772;-1110,-772"; }
	bool InChasm(Actor a, int t) { Vector2 p = a.pos.xy - K(0, 0, t); return TimeOf(a) == (t == 1 ? AjarHinge.AFTER : AjarHinge.EVE) && p.x > -3712 && p.x < -768 && p.y > -2400 && p.y < 1600; }

	override void WorldThingDamaged(WorldEvent e)
	{
		if (!Testing27() || !e.Thing) return;
		hurt.Push(e.Thing); hurtAmount.Push(e.Damage);
	}
	override void WorldUnloaded(WorldEvent e)
	{
		if (!Testing27()) return;
		Console.Printf("AJARTEST info the level ends at tic %d (next %s)", tic, e.NextMap);
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (mode == 1 || mode == 8) Check("levelEndsToNext", e.NextMap ~== "MAP27", e.NextMap .. " (MAPINFO's next: MAP27 until MAP28 is built)");
		else if (mode == 7) Check("levelEndsToTheSecret", e.NextMap ~== "MAP34", e.NextMap);
		else Check("levelEndsInThisMode", false, e.NextMap);
		Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);
		CVar.FindCVar("ajar_autotest").SetInt(0);      // (MAP27's next is MAP27: the tests are not to start again)
	}

	// --- walks along a path (MAP27's own coordinates, `t` the time: 1 AFTER, 2 the eve) -------------------------------
	void Path(string pts, int t, bool k = false)
	{
		pathX.Clear(); pathY.Clear(); pathI = 0;
		double ox = k ? KX : 0, oy = k ? KY : 0;
		Array<string> p;
		pts.Split(p, ";");
		for (int i = 0; i < p.Size(); i++)
		{
			Array<string> xy;
			p[i].Split(xy, ",");
			if (xy.Size() < 2) continue;
			pathX.Push(xy[0].ToDouble() + t * SHIFT + ox); pathY.Push(xy[1].ToDouble() + oy);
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
	void Go(string name, string pts, int t, int n, double x, double y, double r = 40, bool k = false)
	{
		if (At()) Path(pts, t, k);
		double ox = k ? KX : 0, oy = k ? KY : 0;
		if (Seg(n) && tt == n - 1)
		{
			bool ok = (mo_().pos.xy - (x + t * SHIFT + ox, y + oy)).Length() < r && TimeOf(mo_()) == (t == 1 ? AjarHinge.AFTER : AjarHinge.EVE);
			StopPath();
			Check(name, ok, Where(mo_()) .. String.Format("; wanted (%.0f,%.0f) of %s", x, y, k ? "MAP24" : "MAP27"));
		}
	}
	// a walk in The Chasm (MAP24's numbers); it reports the lowest the walker stood on the way (the ledges are at 0)
	double lowest;
	void GoK(string name, string pts, int t, int n, double x, double y, double r = 40)
	{
		if (At()) lowest = 1e9;
		if (tic >= cur && tic < cur + n) lowest = min(lowest, mo_().pos.z);
		Go(name, pts, t, n, x, y, r, true);
		if (At()) Info(String.Format("%s: the lowest the walker stood on the way: %.0f", name, lowest));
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
		else if (mode == 6) Chasm(mo);
		else if (mode == 7) Secret(mo);
		else if (mode == 8) PlainAfterSecret(mo);
		else if (mode == 9) Views27(mo);
		PathTick();
		Drive27(mo);
		if (tic == cur + 2) Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);     // (MODES 1, 7, 8: only if the level has not ended)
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
			else if (AjarHinge.IsFound(d)) found = d;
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
		for (int n = 1; n <= 5; n++) Info("door " .. n .. ": " .. DoorS(door[n]));
		Info("ten-year " .. DoorS(ten) .. "; found " .. DoorS(found) .. "; start " .. Where(mo) .. String.Format("; skill %d", G_SkillPropertyInt(SKILLP_ACSReturn)));
		for (int n = 1; n <= 3; n++)
		{
			Info(String.Format("doorway %d eve: frame %s | far %s | open %.0f", n, Line_(EF + n), Line_(EX + n), Opening(DoorSec(EF + n))));
			Info(String.Format("doorway %d AFTER: frame %s | far %s | open %.0f | %s", n, Line_(AF + n), Line_(AX + n), Opening(DoorSec(AF + n)), AjarHinge.stateNames[hg.afterState[n]]));
		}
		Info("night room: " .. Line_(AX + 4) .. " | " .. Line_(EX + 4) .. " | brass " .. Line_(BR_A) .. " | " .. Line_(BR_E) .. " | ten " .. Line_(TEN_A) .. " | " .. Line_(TEN_E));
		Info("The Chasm: its door's far side " .. Line_(AX + CH) .. " | " .. Line_(EX + CH) .. " | the far doorway " .. Line_(DK_A) .. " | " .. Line_(DK_E));
		Info("the found frame " .. Line_(FD_A) .. " | " .. Line_(FD_E) .. " | its far side " .. Line_(FX_A) .. " | " .. Line_(FX_E));
		// The Chasm's pads: one teleport line of each pad (its back the pad), AFTER then the eve
		for (int t = 1; t <= 2; t++)
		{
			Array<Sector> seen;
			for (int i = 0; i < level.lines.Size(); i++)
			{
				Line l = level.lines[i];
				if (l.special != 70 || l.args[0] != (t == 1 ? 30500 : 40500) || !l.backsector || seen.Find(l.backsector) < seen.Size()) continue;
				// (a line with room in front of it: the same sector 24 and 48 out, so the walker is not posed against a
				// wall: pit 63's pad's south edge is 28 from the pit's own)
				Vector2 m = (l.v1.p + l.v2.p) / 2, n = (l.delta.y, -l.delta.x).Unit();
				if (level.PointInSector(m + n * 24) != level.PointInSector(m + n * 48)) continue;
				seen.Push(l.backsector);
				padL.Push(l); padT.Push(t);
			}
			Info(String.Format("The Chasm %s: %d pads to corridor 50", t == 1 ? "AFTER" : "on the eve", seen.Size()));
		}
		// what stands in the north cellar where the arch-vile stands AFTER (the red thing seen on the eve)
		for (int t = 1; t <= 2; t++)
		{
			let bi = ThinkerIterator.Create("Actor");
			string s = "";
			Actor b;
			while (b = Actor(bi.Next())) if (b != mo && (b.pos.xy - (t * SHIFT, 1408)).Length() < 400) s = s .. String.Format("%s (%.0f,%.0f%s) ", b.GetClassName(), b.pos.x - t * SHIFT, b.pos.y, b.bSpecial ? ", can be picked up" : "");
			Info(String.Format("the north cellar within 400 of (0,1408) %s: ", t == 1 ? "AFTER" : "on the eve") .. s);
		}
	}

	// === MODE=1: the way ===========================================================================================
	void TheWay(Actor mo)
	{
		if (At())
		{
			Check("startAfterOnIdsStart", TimeOf(mo) == AjarHinge.AFTER && (mo.pos.xy - A(-640, -2048)).Length() < 1 && !h.carried, Where(mo));
			Check("startLayout", door[4].frame == F(EF + 1) && !F(EF + 2).door && !F(EF + 3).door && !F(BR_E).door && !F(DK_E).door && hg.afterState[1] == AjarHinge.S_MOVED && hg.afterOwner[1] == 4
				&& hg.afterState[2] == AjarHinge.S_SEALED && hg.afterState[3] == AjarHinge.S_SEALED && !h.wayOutBuilt && NoneExit(AjarHinge.AFTER), DoorS(door[4]) .. "; " .. Mouths());
			Check("startLeaning", !door[3].frame && (door[3].pos.xy - K(-2944, 448, 2)).Length() < 1 && !door[CH].frame && (door[CH].pos.xy - E(-1016, 480)).Length() < 1,
				"door 3 " .. DoorS(door[3]) .. "; The Chasm's " .. DoorS(door[CH]));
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
		// 9: The Chasm's door, leaning in the closet
		if (At()) { Pose(mo, door[CH].pos.x - 40, door[CH].pos.y, 0); door[CH].Used(mo); }
		if (At()) Check("m9TakeCInCloset", h.carried == door[CH] && Said("Chasm's"), SaidNow());
		Go("eveCloset30ToRoom8", "-1180,480;-1280,560", 2, 90, -1280, 560);
		// 10: hung in doorway 3: room 8 opens onto The Chasm (corridor 50, where id's blue door was)
		if (At()) UseAt(mo, EF + 3, 32);
		if (At()) Check("m10HangCInD3", door[CH].frame == F(EF + 3) && !h.carried && LinkedTo(EF + 3, EX + CH) && LinkedTo(EX + CH, EF + 3) && hg.afterState[3] == AjarHinge.S_MOVED && hg.afterOwner[3] == CH, SaidNow() .. "; " .. Line_(EF + 3));
		Walk(mo, "eveD3IntoTheChasm", EF + 3, EX + CH, 22);
		// 11: the ledges walked out to platform 31, door 3 there
		GoK("eveTheLedgesOut", "-1110,-772;" .. Ledge(), 2, 900, -2944, 448);
		if (At()) { Pose(mo, door[3].pos.x - 40, door[3].pos.y, 0); door[3].Used(mo); }
		if (At()) Check("m11Take3OnPlatform31", h.carried == door[3], SaidNow());
		// 12: hung in the far doorway: platform 31 opens onto the north-west hall (door 3's far side)
		if (At()) UseAt(mo, DK_E, 32);
		if (At())
		{
			AjarDoor o = F(DK_A).door;
			Check("m12Hang3InDK", door[3].frame == F(DK_E) && !h.carried && LinkedTo(DK_E, EX + 3) && LinkedTo(EX + 3, DK_E), SaidNow() .. "; " .. Line_(DK_E));
			Check("dkOldSelfAfter", o && o.IsOld() && o.oldOf == door[3], DoorS(o) .. "; " .. Line_(DK_A));
			Check("layoutAtTheEnd", door[1].frame == F(EF + 1) && door[2].frame == F(EF + 2) && door[CH].frame == F(EF + 3) && door[3].frame == F(DK_E) && door[4].frame == F(BR_E)
				&& hg.afterState[1] == AjarHinge.S_DOOM_OWN && hg.afterState[2] == AjarHinge.S_DOOM_OWN && hg.afterState[3] == AjarHinge.S_MOVED, "");
		}
		// back to the south hall on the eve: the ledges, doorway 3 into room 8, the stairs up, the hall, doorway 1
		GoK("eveTheLedgesBack", LedgeBack(), 2, 900, -1110, -772);
		Walk(mo, "eveChasmToRoom8", EX + CH, EF + 3, 30);
		Go("eveRoom8UpTheStairs", "-1376,500;-1376,410;-1440,350;-1440,250;-1440,100;-1440,30;-1440,-64;-1376,-64;-1312,-64;-1220,-64", 2, 340, -1220, -64);
		Go("eveWestArmToHall", "-1100,-100;-576,-300", 2, 170, -576, -300);
		Walk(mo, "eveCentralHallToSouthHall", EX + 1, EF + 1, 30);
		if (At()) PoseAt(mo, TEN_E, 48);
		Walk(mo, "tenBackToAfter", TEN_E, TEN_A, 30);
		// AFTER: doorway 1 (door 1 home: id's door), doorway 2 (door 2 home), the yellow skull; doorway 3 (The Chasm's
		// door's old self, id's door asking the yellow skull) onto The Chasm, the ledges, the far doorway (door 3's old
		// self) into the north-west hall: the blue skull; the blue door, switch 727, the red skull, id's lift 70, the red
		// door, the corridor, the night room: into the brass frame's mouth
		if (At()) UseAt(mo, AF + 1, 32);
		if (Seg(40) && tt == 39) Check("afterD1Opens", Opening(DoorSec(AF + 1)) >= 56 && !L(AF + 1).getPortalDestination(), String.Format("open %.0f", Opening(DoorSec(AF + 1))));
		Walk(mo, "afterD1ToCentralHall", AF + 1, AX + 1, 30);
		if (At()) UseAt(mo, AF + 2, 32);
		if (Seg(40) && tt == 39) Check("afterD2Opens", Opening(DoorSec(AF + 2)) >= 56, String.Format("open %.0f", Opening(DoorSec(AF + 2))));
		Walk(mo, "afterD2ToNorthEast", AF + 2, AX + 2, 30);
		if (At()) { PoseT(mo, 1, 1376, -2144, 0); WalkTo(1440 + SHIFT, -2144); }
		if (Seg(30) && tt == 29) Check("afterYellowSkullTaken", mo.CountInv("YellowSkull") > 0, Where(mo));
		if (At()) UseAt(mo, AF + 3, 32);
		if (Seg(40) && tt == 39) Check("afterD3OpensWithYellowOntoTheChasm", Opening(DoorSec(AF + 3)) >= 56 && LinkedTo(AF + 3, AX + CH), String.Format("open %.0f; ", Opening(DoorSec(AF + 3))) .. Line_(AF + 3));
		Walk(mo, "afterD3IntoTheChasm", AF + 3, AX + CH, 22);
		GoK("afterTheLedges", "-1110,-772;" .. Ledge(), 1, 900, -2944, 448);
		Walk(mo, "afterDKToNorthWest", DK_A, AX + 3, 30);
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
			Check("afterChasmShut", Walled(AX + CH, "AJHSEAL") && Walled(DK_A, "AJHSEAL"), Line_(AX + CH) .. " (The Chasm's door leans on the eve: AFTER it hangs nowhere); " .. Line_(DK_A) .. " (the far doorway, empty)");
			Check("eveChasmShut", Walled(EX + CH) && Walled(DK_E), Line_(EX + CH) .. "; " .. Line_(DK_E));
			// switch 804 on the eve: no special (map_vacant.eve_house)
			Line e804 = lv.insideSwitch ? LineNear((lv.insideSwitch.v1.p + lv.insideSwitch.v2.p) / 2 + (SHIFT, 0)) : null;
			Check("eveSwitch804NoSpecial", e804 && e804.special == 0 && when.TimeOf(e804.v1.p) == AjarHinge.EVE, e804 ? String.Format("line %d special %d", e804.Index(), e804.special) : "not found");
		}
		// ... and pressed there: nothing (the eve's door 27 as it stands, no guard asked)
		if (At()) { z50 = Opening(DoorSec(EF + 3)); PoseT(mo, 2, -1536, 1950, 90); PressUse(mo); }
		if (Seg(60) && tt == 59) Check("eveSwitch804Inert", lv.insideRefused == 0 && lv.insideLet == 0 && abs(Opening(DoorSec(EF + 3)) - z50) < 0.5 && TimeOf(mo) == AjarHinge.EVE,
			String.Format("refused %d let %d; door 27's sector open %.0f, was %.0f; %s", lv.insideRefused, lv.insideLet, Opening(DoorSec(EF + 3)), z50, Where(mo)));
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
	const MON_KINDS = 15;
	string MonName(int k)
	{
		static const string n[] = { "Zombieman", "ShotgunGuy", "ChaingunGuy", "DoomImp", "Demon", "Spectre", "LostSoul", "Revenant", "Fatso", "Arachnotron", "HellKnight", "BaronOfHell", "Archvile", "PainElemental", "Cacodemon" };
		return n[k];
	}
	int Want(int k, int sk)
	{
		// id's MAP27 and The Chasm (MAP24's) by class (tools/map_vacant.py counts, from the IWAD's flags): skills 1-2,
		// 3, 4-5; The Chasm's: lost souls 0, 3, 7, cacodemons 0, 1, 3
		static const int easy[] = { 15, 3, 4, 9, 2, 4, 0, 5, 4, 1, 5, 0, 0, 1, 0 };
		static const int mid[] = { 18, 12, 7, 14, 15, 7, 6, 13, 8, 3, 13, 1, 2, 2, 1 };
		static const int hard[] = { 18, 22, 11, 21, 16, 9, 14, 21, 13, 4, 21, 1, 2, 4, 3 };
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
			int wantItems = (sk <= 1 ? 206 : 218) + 26;      // (The Chasm's 26 at every skill: id's 28 but the island's two)
			Check("itemsAsIds", itemsAfter == wantItems && itemsEve == 0, String.Format("AFTER %d (id's %d, The Chasm's 26 with them), the eve %d", itemsAfter, wantItems, itemsEve));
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

	// === MODE=6: The Chasm ========================================================================================
	Array<Line> padL;
	Array<int> padT;
	int pitStart, pitArrived, pitHealth;
	bool InCorridor50(Actor a, int t) { Vector2 p = a.pos.xy - K(0, 0, t); return TimeOf(a) == (t == 1 ? AjarHinge.AFTER : AjarHinge.EVE) && p.x > -1184 && p.x < -1088 && p.y > -1696 && p.y < -584; }
	Sector Tagged27(int tag) { let it = level.CreateSectorTagIterator(tag); int i = it.Next(); if (i < 0) return null; return level.sectors[i]; }
	// a fall into a lava pit at time t from the ledge at (lx, ly) (MAP24's numbers), then on foot along `path` to the
	// pad: back in corridor 50 within n tics. Not in god mode, from 100: on the eve no harm, AFTER it hurts (id's)
	void PitFall(Actor mo, string name, int t, double lx, double ly, string path, int n)
	{
		if (At())
		{
			PoseK(mo, t, lx, ly, 0);
			mo.player.cheats &= ~CF_GODMODE;
			mo.A_SetHealth(100);
			Path(path, t, true);
			pitStart = tic; pitArrived = 0; pitHealth = 0;
		}
		if (Seg(n))
		{
			if (!pitArrived && InCorridor50(mo, t)) { pitArrived = tic; pitHealth = mo.health; StopPath(); }
			if (tt == n - 1)
			{
				StopPath();
				Check(name, pitArrived > 0 && pitHealth > 0 && (t == 2 ? pitHealth == 100 : pitHealth < 100),
					String.Format("%s: back in corridor 50 after %d tics with health %d (from 100); now %s", t == 1 ? "AFTER" : "the eve", pitArrived ? pitArrived - pitStart : -1, pitHealth, Where(mo)));
				mo.A_SetHealth(100);
				mo.player.cheats |= CF_GODMODE;
			}
		}
	}
	double zPit, zRing, zPad;
	void Chasm(Actor mo)
	{
		if (At())
		{
			Check("chasmEveDoor3OnPlatform31", !door[3].frame && TimeOf(door[3]) == AjarHinge.EVE && (door[3].pos.xy - K(-2944, 448, 2)).Length() < 1 && abs(Actor.DeltaAngle(door[3].angle, 180)) < 1, DoorS(door[3]));
			Check("chasmDoorLeansInCloset30", !door[CH].frame && (door[CH].pos.xy - E(-1016, 480)).Length() < 1, DoorS(door[CH]));
			Check("chasmShutAtBothTimes", Walled(EX + CH) && Walled(AX + CH, "AJHSEAL") && Walled(DK_E) && Walled(DK_A, "AJHSEAL") && !F(DK_E).door,
				Line_(EX + CH) .. "; " .. Line_(AX + CH) .. "; " .. Line_(DK_E) .. "; " .. Line_(DK_A));
			Info(String.Format("The Chasm's far side %.0f wide, %.0f deep; the far doorway %.0f wide, %.0f deep, open %.0f", L(EX + CH).delta.Length(), Depth(EX + CH), L(DK_E).delta.Length(), Depth(DK_E), Opening(DoorSec(DK_E))));
			Check("chasmNobodyNothingOnTheEve", monstersEve == 0 && itemsEve == 0, String.Format("monsters %d items %d on the eve", monstersEve, itemsEve));
			int ma = 0, ia = 0;
			let ti = ThinkerIterator.Create("Actor");
			Actor b;
			while (b = Actor(ti.Next())) if (InChasm(b, 1)) { if (b.bIsMonster) ma++; else if (b is "Inventory" && !Inventory(b).owner) ia++; }
			Check("chasmAfterIds", ia == 26, String.Format("AFTER in The Chasm: %d monsters, %d items (id's 28 but the island's two)", ma, ia));
			int isl = 0;
			ti = ThinkerIterator.Create("Inventory");
			while (b = Actor(ti.Next())) { Vector2 p = b.pos.xy - K(0, 0, 1); if (InChasm(b, 1) && p.x > -3264 && p.x < -3008 && p.y > -448 && p.y < -256) isl++; }
			Check("chasmIslandBare", isl == 0, String.Format("%d items on the island AFTER", isl));
		}
		// The Chasm's door: taken by a real USE in the closet (its name), hung in doorway 3 on the eve
		if (At()) { Pose(mo, door[CH].pos.x - 40, door[CH].pos.y, 0); door[CH].Used(mo); }
		if (At()) Check("chasmDoorTakenByName", h.carried == door[CH] && Said("Chasm's"), SaidNow());
		if (At()) UseAt(mo, EF + 3, 32);
		if (At()) Check("chasmDoorInD3", door[CH].frame == F(EF + 3) && LinkedTo(EF + 3, EX + CH) && LinkedTo(EX + CH, EF + 3) && hg.afterState[3] == AjarHinge.S_MOVED && hg.afterOwner[3] == CH, SaidNow() .. "; " .. Line_(EF + 3));
		Walk(mo, "eveD3IntoTheChasm", EF + 3, EX + CH, 22);
		if (At()) Check("eveInTheChasm", InChasm(mo, 2), Where(mo));
		// AFTER its old self: id's door, the yellow skull, onto The Chasm AFTER
		if (At()) { mo.GiveInventory("YellowSkull", 1); UseAt(mo, AF + 3, 32); }
		if (Seg(40) && tt == 39) Check("afterD3OpensOntoTheChasm", Opening(DoorSec(AF + 3)) >= 56 && LinkedTo(AF + 3, AX + CH), String.Format("open %.0f; ", Opening(DoorSec(AF + 3))) .. Line_(AF + 3));
		Walk(mo, "afterD3IntoTheChasm", AF + 3, AX + CH, 22);
		if (At()) { mo.TakeInventory("YellowSkull", 1); Check("afterInTheChasm", InChasm(mo, 1), Where(mo)); }
		// music by place (the wait shortened for the test): AFTER The Chasm MAP24's, the house MAP27's; the eve its own
		if (At()) c.musicMinTest = 1;
		if (Seg(150) && tt == 149) Check("musicChasmAfter", c.playing == "D_THEDA3", c.playing .. "; " .. Where(mo));
		if (At()) PoseT(mo, 1, -576, -300, 90);
		if (Seg(150) && tt == 149) Check("musicHouseAfter", c.playing == "D_ROMER2", c.playing .. "; " .. Where(mo));
		if (At()) PoseK(mo, 2, -1136, -900, 90);
		if (Seg(10) && tt == 9) { Check("musicChasmEve", c.playing == "AJM_EMY3", c.playing .. "; " .. Where(mo)); c.musicMinTest = 0; }
		// the ledges walked on the eve with a wide door in hand (door 1)
		if (At()) { PoseK(mo, 2, -1110, -772, 180); Carry(door[1]); }
		GoK("eveLedgesWithAWideDoor", Ledge(), 2, 900, -2944, 448);
		if (At()) Check("eveWideDoorStillInHand", h.carried == door[1] && InChasm(mo, 2), DoorS(door[1]) .. "; " .. Where(mo));
		// door 1 in the far doorway: platform 31 opens onto the central hall (door 1's far side), at both times
		if (At()) UseAt(mo, DK_E, 32);
		if (At())
		{
			AjarDoor o = F(DK_A).door;
			Check("door1InDK", door[1].frame == F(DK_E) && !h.carried && LinkedTo(DK_E, EX + 1) && LinkedTo(EX + 1, DK_E), SaidNow() .. "; " .. Line_(DK_E));
			Check("door1InDKOldSelfAfter", o && o.IsOld() && o.oldOf == door[1], DoorS(o) .. "; " .. Line_(DK_A));
		}
		Walk(mo, "eveDKToCentralHall", DK_E, EX + 1, 30);
		if (At()) PoseAt(mo, DK_A, 48);
		Walk(mo, "afterDKToCentralHall", DK_A, AX + 1, 30);
		// The Chasm's door carried into The Chasm: taken from doorway 3, through door 1 from the central hall
		if (At()) UseLeaf(mo, door[CH]);
		if (At()) Check("chasmDoorTakenFromD3", h.carried == door[CH] && !F(EF + 3).door, SaidNow() .. "; " .. Where(mo));
		Walk(mo, "eveCarriedIntoTheChasmThroughDoor1", EX + 1, DK_E, 30);
		if (At()) Check("chasmDoorInTheChasm", h.carried == door[CH] && InChasm(mo, 2), Where(mo));
		// ... swapped into the far doorway: The Chasm opens onto itself (the far doorway onto its door's far side)
		if (At()) UseLeaf(mo, door[1]);
		if (At())
		{
			AjarDoor o = F(DK_A).door;
			Check("chasmDoorInDKOntoItself", door[CH].frame == F(DK_E) && h.carried == door[1] && LinkedTo(DK_E, EX + CH) && LinkedTo(EX + CH, DK_E), SaidNow() .. "; " .. Line_(DK_E) .. "; " .. Line_(EX + CH));
			Check("chasmDoorInDKAfter", o && o.IsOld() && o.oldOf == door[CH], DoorS(o) .. "; " .. Line_(DK_A) .. "; " .. Line_(AX + CH));
		}
		Walk(mo, "eveDKOntoCorridor50", DK_E, EX + CH, 22);
		if (At()) Check("eveStillInTheChasm", InChasm(mo, 2), Where(mo));
		// ... and swapped back (on the platform: put down within The Chasm): door 1 there again, The Chasm's door in hand
		if (At()) PoseK(mo, 2, -2944, 448, 0);
		if (At()) UseLeaf(mo, door[CH]);
		if (At()) Check("swappedBack", door[1].frame == F(DK_E) && h.carried == door[CH] && LinkedTo(DK_E, EX + 1), SaidNow() .. "; " .. Line_(DK_E));
		Walk(mo, "eveOutThroughDoor1", DK_E, EX + 1, 30);
		if (At()) Check("eveOutOfTheChasm", TimeOf(mo) == AjarHinge.EVE && !InChasm(mo, 2) && h.carried == door[CH], Where(mo));
		if (At()) UseAt(mo, EF + 3, 32);
		if (At()) Check("chasmDoorBackInD3", door[CH].frame == F(EF + 3) && !h.carried && LinkedTo(EF + 3, EX + CH), SaidNow());
		// every pad, both times: to corridor 50
		for (int i = 0; i < padL.Size(); i++)
		{
			Line l = padL[i];
			if (At())
			{
				Vector2 m = (l.v1.p + l.v2.p) / 2, n = (l.delta.y, -l.delta.x).Unit();
				Pose(mo, m.x + n.x * 24, m.y + n.y * 24, VectorAngle(-n.x, -n.y));
				Keys(WALKKEY);
			}
			if (Seg(30) && tt == 29)
			{
				Keys();
				Vector2 m = (l.v1.p + l.v2.p) / 2 - K(0, 0, padT[i]);
				Check(String.Format("padTo50%s_%d", padT[i] == 1 ? "After" : "Eve", l.backsector.Index()), InCorridor50(mo, padT[i]),
					String.Format("pad sector %d (line %d at (%.0f,%.0f) of MAP24, floor %.0f): ", l.backsector.Index(), l.Index(), m.x, m.y, FZ(l.backsector)) .. Where(mo));
			}
		}
		// a fall into each lava pit, from the ledge at its corner farthest from its pad, at both times
		for (int t = 2; t >= 1; t--)
		{
			string w = t == 1 ? "After" : "Eve";
			PitFall(mo, "pit63FallToPad" .. w, t, -2936, -136, "-2900,-172;-2662,-232;-2632,-430", 300);
			PitFall(mo, "pit25FallToPad" .. w, t, -2300, -60, "-2270,-30;-1950,40;-1924,140", 300);
			PitFall(mo, "pit54FallToPad" .. w, t, -1916, -800, "-1880,-800;-1640,-935;-1608,-990", 300);
		}
		// the nukage: harmless on the eve, AFTER as id made it
		if (At()) { PoseK(mo, 2, -2400, -200, 0); mo.player.cheats &= ~CF_GODMODE; mo.A_SetHealth(100); }
		if (Seg(100) && tt == 99) { Check("eveNukageHarmless", mo.health == 100 && mo.pos.z < -500, String.Format("health %d; ", mo.health) .. Where(mo)); }
		if (At()) { PoseK(mo, 1, -2400, -200, 0); mo.A_SetHealth(100); }
		if (Seg(100) && tt == 99) { Check("afterNukageHurts", mo.health < 100 && mo.health > 0 && mo.pos.z < -500, String.Format("health %d; ", mo.health) .. Where(mo)); mo.A_SetHealth(100); mo.player.cheats |= CF_GODMODE; }
		// AFTER id's line 1093 (the ledge's corner by pit 54) raises the pit to the ledges: its ring and pad with it
		if (At()) { PoseK(mo, 1, -1916, -1180, 270); Path("-1916,-1240", 1, true); }
		if (Seg(100) && tt == 99)
		{
			zPit = FZ(Tagged27(30031)); zRing = FZ(Tagged27(30602)); zPad = FZ(Tagged27(30612));
			Check("after1093RaisesPit54WithItsPad", zPit > -500 && abs(zRing - zPit) < 0.5 && zPad >= zPit - 0.5, String.Format("pit %.0f ring %.0f pad %.0f", zPit, zRing, zPad));
		}
		if (Seg(1200) && tt == 1199)
		{
			zPit = FZ(Tagged27(30031)); zRing = FZ(Tagged27(30602)); zPad = FZ(Tagged27(30612));
			Sector pd = Tagged27(30612);
			int tele = 0;
			for (int i = 0; i < pd.lines.Size(); i++) if (pd.lines[i].special == 70) tele++;
			Check("pit54RaisedPadDone", abs(zPit) < 0.5 && abs(zRing) < 0.5 && abs(zPad) < 0.5 && tele == 0 && lv.padsOff == 1,
				String.Format("pit %.0f ring %.0f pad %.0f; pad lines still teleporting %d; pads done %d; flats %s %s %s", zPit, zRing, zPad, tele, lv.padsOff,
				TexMan.GetName(Tagged27(30031).GetTexture(Sector.floor)), TexMan.GetName(Tagged27(30602).GetTexture(Sector.floor)), TexMan.GetName(pd.GetTexture(Sector.floor))));
		}
		if (At()) { PoseK(mo, 1, -1476, -992, 180); Path("-1620,-992", 1, true); }
		if (Seg(60) && tt == 59) { StopPath(); Check("afterOverTheRaisedPadOnFoot", !InCorridor50(mo, 1) && (mo.pos.xy - K(-1620, -992, 1)).Length() < 40 && abs(mo.pos.z) < 1, Where(mo)); }
		// the pier 5 AFTER (id's things 166 to 169: three boxes of rockets and the green armour, which itemcheck calls
		// out of reach): from the ledge's finger (16 wide, its tip 64 short of the pier) across the gap at a walk, and
		// each item picked up
		if (At())
		{
			pier.Clear();
			let ti = ThinkerIterator.Create("Inventory");
			Inventory b;
			string what = "";
			while (b = Inventory(ti.Next()))
			{
				if (b.owner || !InChasm(b, 1)) continue;
				Vector2 p = b.pos.xy - K(0, 0, 1);
				if (p.x > -3400 && p.x < -3060 && p.y > 630 && p.y < 1160) { pier.Push(b); what = what .. String.Format(" %s at (%.0f,%.0f)", b.GetClassName(), p.x, p.y); }
			}
			Info(String.Format("the pier AFTER: %d items:", pier.Size()) .. what);
			h.carried = null;
			mo.TakeInventory("RocketAmmo", 999);
			mo.TakeInventory("BasicArmor", 999);
			PoseK(mo, 1, -3232, 470, 90);
		}
		GoK("afterLedgeFingerToThePier", "-3232,576;-3232,700;-3232,800;-3360,800;-3232,800;-3104,800;-3232,800;-3232,672", 1, 500, -3232, 672);
		if (At())
		{
			int left = 0;
			for (int i = 0; i < pier.Size(); i++) if (pier[i] && !pier[i].owner) left++;
			Check("afterPierItemsPickedUp", pier.Size() == 4 && left == 0 && abs(mo.pos.z) < 1, String.Format("%d of %d left; rockets %d, armour %d; ", left, pier.Size(), mo.CountInv("RocketAmmo"), mo.CountInv("BasicArmor")) .. Where(mo));
		}
	}
	Array<Inventory> pier;

	// === MODE=7: the secret way out ===============================================================================
	void PullLever(Actor mo)
	{
		Line lev = Lever();
		Vector2 m = (0, 0); if (lev) m = (lev.v1.p + lev.v2.p) / 2;
		Info("the lever: " .. (lev ? String.Format("line %d at (%.0f,%.0f)", lev.Index(), m.x, m.y) : "none"));
		if (!lev) return;
		Vector2 n = (lev.delta.y, -lev.delta.x).Unit();
		if (level.PointInSector(m + n * 32) != lev.frontsector) n = -n;
		Pose(mo, m.x + n.x * 32, m.y + n.y * 32, VectorAngle(-n.x, -n.y));
		PressUse(mo);
	}
	void Secret(Actor mo)
	{
		if (At()) Check("foundHangsAfterAtStart", found && found.frame == F(FD_A) && LinkedTo(FD_A, FX_A) && !found.IsOld() && !F(FD_E).door && Walled(FD_E) && Gate() && Opening(Gate()) < 1,
			DoorS(found) .. "; " .. Line_(FD_A) .. "; " .. Line_(FD_E));
		// 1: the ten-year door taken AFTER; before it is hung, the found frame refuses it at both times (the found door
		// hangs there AFTER); 2: hung in its own frame
		if (At()) { Pose(mo, ten.pos.x + 40, ten.pos.y, 180); ten.Used(mo); }
		if (At()) Check("s1TenTaken", h.carried == ten, SaidNow());
		if (At()) { h.said = ""; UseAt(mo, FD_E, 32); }
		if (At()) Check("tenRefusedInFoundTwinWhileFoundHangs", h.carried == ten && !F(FD_E).door && found.frame == F(FD_A) && Said("door hangs in this frame"), SaidNow());
		// (AFTER, the ten-year door at the found door is a swap: the found door comes off, as it does AFTER, and the
		// frame, then empty at both times, takes the ten-year door; swapped back, all is as it was)
		if (At()) { h.said = ""; UseAt(mo, FD_A, 32); }
		if (At()) Check("tenSwapsForFoundAfter", ten.frame == F(FD_A) && h.carried == found && LinkedTo(FD_A, FD_E), SaidNow() .. "; " .. DoorS(ten));
		if (At()) { h.said = ""; UseLeaf(mo, ten); }
		if (At()) Check("foundSwappedBackAfter", found.frame == F(FD_A) && h.carried == ten && LinkedTo(FD_A, FX_A) && !found.IsOld(), SaidNow() .. "; " .. DoorS(found) .. "; " .. Line_(FD_A));
		if (At()) { PoseAt(mo, TEN_A, 40); PressUse(mo); }
		if (At()) Check("s2TenHungAfter", ten.frame == F(TEN_A) && LinkedTo(TEN_A, TEN_E), SaidNow());
		Walk(mo, "tenToTheEve", TEN_A, TEN_E, 30);
		// 3: door 1 in the cellar (through doorway 1, the night room's door there, the night room, the corridor)
		Walk(mo, "eveD1ToNightRoom", EF + 1, EX + 4, 30);
		Go("eveNightRoomToCellar", "-232,1600;-232,1500;-232,1420;-100,1380;200,1380", 2, 240, 200, 1380);
		if (At()) { Pose(mo, door[1].pos.x - 40, door[1].pos.y, 0); door[1].Used(mo); }
		if (At()) Check("s3Take1InCellar", h.carried == door[1], SaidNow());
		Go("eveCellarToNightRoom", "-100,1380;-232,1420;-232,1500;-232,1600;-360,1664", 2, 240, -360, 1664);
		// 4: door 1 in the bare doorway (the brass frame's twin): the night room opens onto the central hall
		if (At()) { PoseAt(mo, BR_E, 40); PressUse(mo); }
		if (At()) Check("s4Hang1InBareDoorway", door[1].frame == F(BR_E) && !h.carried && LinkedTo(BR_E, EX + 1) && !h.wayOutBuilt && NoneExit(AjarHinge.AFTER), SaidNow() .. "; " .. Mouths());
		Walk(mo, "eveBareDoorwayToCentralHall", BR_E, EX + 1, 30);
		// 5, 6: The Chasm's door from the closet into doorway 3
		if (At()) PoseT(mo, 2, -1200, -64, 180);
		Go("eveStairsDownToRoom8", "-1312,-64;-1376,-64;-1440,-64;-1440,30;-1440,100;-1440,250;-1440,350;-1376,410;-1376,500", 2, 310, -1376, 500);
		Go("eveArch24ToCloset30", "-1180,480;-1060,480", 2, 90, -1060, 480);
		if (At()) { Pose(mo, door[CH].pos.x - 40, door[CH].pos.y, 0); door[CH].Used(mo); }
		if (At()) Check("s5TakeC", h.carried == door[CH], SaidNow());
		Go("eveCloset30ToRoom8", "-1180,480;-1280,560", 2, 90, -1280, 560);
		if (At()) UseAt(mo, EF + 3, 32);
		if (At()) Check("s6HangCInD3", door[CH].frame == F(EF + 3) && LinkedTo(EF + 3, EX + CH), SaidNow());
		Walk(mo, "eveD3IntoTheChasm", EF + 3, EX + CH, 22);
		// 7, 8: door 3 from platform 31 into the far doorway (the ledges are walked in MODES 1 and 6: put down here)
		if (At()) { Info("(the ledges: put down on platform 31)"); PoseK(mo, 2, -2984, 448, 0); door[3].Used(mo); }
		if (At()) Check("s7Take3", h.carried == door[3], SaidNow());
		if (At()) UseAt(mo, DK_E, 32);
		if (At()) Check("s8Hang3InDK", door[3].frame == F(DK_E) && LinkedTo(DK_E, EX + 3) && F(DK_A).door && F(DK_A).door.oldOf == door[3], SaidNow());
		// back to the south hall on the eve: doorway 3, door 1's far side in the central hall into the night room,
		// doorway 1 (the night room's door) into the south hall, the ten-year door
		if (At()) { Info("(the ledges: put down in corridor 50)"); PoseK(mo, 2, -1110, -772, 0); }
		Walk(mo, "eveChasmToRoom8", EX + CH, EF + 3, 30);
		if (At()) { Info("(room 8 to the central hall by the stairs and arch 18: put down)"); PoseAt(mo, EX + 1, 48); }
		Walk(mo, "eveCentralHallToNightRoom", EX + 1, BR_E, 30);
		Walk(mo, "eveNightRoomToSouthHall", EX + 4, EF + 1, 30, 48);
		if (At()) PoseAt(mo, TEN_E, 48);
		Walk(mo, "tenBackToAfter", TEN_E, TEN_A, 30);
		// AFTER to the secret closet 129 by The Chasm: the yellow skull; doorway 3 onto The Chasm; the far doorway into
		// the north-west hall; id's pit down into the twin hall (put down in the closet)
		if (At()) { PoseT(mo, 1, 1376, -2144, 0); WalkTo(1440 + SHIFT, -2144); }
		if (Seg(30) && tt == 29) Check("afterYellowSkullTaken", mo.CountInv("YellowSkull") > 0, Where(mo));
		if (At()) UseAt(mo, AF + 3, 32);
		if (Seg(40) && tt == 39) Check("afterD3OpensOntoTheChasm", Opening(DoorSec(AF + 3)) >= 56 && LinkedTo(AF + 3, AX + CH), String.Format("open %.0f", Opening(DoorSec(AF + 3))));
		Walk(mo, "afterD3IntoTheChasm", AF + 3, AX + CH, 22);
		if (At()) { Info("(the ledges AFTER: put down on platform 31)"); PoseK(mo, 1, -2960, 448, 0); }
		Walk(mo, "afterDKToNorthWest", DK_A, AX + 3, 30);
		if (At()) { Info("(the north-west hall to closet 129: id's pit, put down)"); PoseAt(mo, FD_A, 48); }
		// 9: the found door, taken AFTER at its leaf: FOUND's line
		if (At()) UseLeaf(mo, found);
		if (Seg(2) && tt == 1) Check("s9FoundTakenAfter", h.carried == found && !F(FD_A).door && hg.foundTakenSays == 1, SaidNow() .. String.Format(" (FOUND's line said %d times: the first taking, at the swap above)", hg.foundTakenSays));
		if (At()) Check("foundFrameEmptyAfter", !F(FD_A).door && !F(FD_E).door && Walled(FD_A), Line_(FD_A));
		// at the brass frame AFTER (door 1's old self there) nothing comes off; doorway 2 on the eve (empty) refuses it
		if (At()) { h.said = ""; PoseAt(mo, BR_A, 40); PressUse(mo); }
		if (At()) Check("foundAtBrassFrameOldSelfStays", h.carried == found && F(BR_A).door && F(BR_A).door.oldOf == door[1], SaidNow());
		if (At()) { h.said = ""; UseAt(mo, EF + 2, 32); }
		if (At()) Check("foundRefusesDoorway2", h.carried == found && !F(EF + 2).door && hg.foundRefuseSays == 1 && Said("A found door goes where it was found."), SaidNow());
		// the ten-year door in the found frame now that it is empty at both times: it hangs (by script, the found door
		// kept aside), joins the closet's two times; then back in its own frame
		if (At()) { AjarDoor keep = h.carried; Carry(ten); h.said = ""; UseAt(mo, FD_A, 32); tenKeep = keep; }
		if (At())
		{
			Check("tenHangsInEmptyFoundFrame", ten.frame == F(FD_A) && LinkedTo(FD_A, FD_E) && LinkedTo(FD_E, FD_A), SaidNow() .. "; " .. DoorS(ten) .. "; " .. Line_(FD_A));
			Carry(ten); h.UseFrame(F(TEN_A), mo); h.carried = tenKeep;
			Info("the ten-year door back: " .. DoorS(ten) .. "; in hand " .. DoorS(h.carried));
		}
		// the found door through the ten-year door (narrow: it passes), to the eve
		if (At()) { Info("(closet 129 to the south hall AFTER: put down)"); PoseAt(mo, TEN_A, 48); }
		Walk(mo, "foundPassesTenYear", TEN_A, TEN_E, 30);
		if (At()) Check("foundInHandOnEve", h.carried == found && TimeOf(mo) == AjarHinge.EVE && hg.narrowSays == 0, Where(mo));
		// 10: hung in its frame's twin on the eve: FOUND's second line; its old self AFTER
		if (At()) { Info("(the south hall to closet 129 on the eve: put down)"); h.said = ""; UseAt(mo, FD_E, 32); }
		if (Seg(2) && tt == 1) Check("s10FoundHungOnEve", found.frame == F(FD_E) && !h.carried && hg.foundHungSays == 1 && Said("Ten years on it still hangs there"), SaidNow());
		if (At()) { AjarDoor o = F(FD_A).door; Check("foundOldSelfAfter", o && o.IsOld() && o.oldOf == found && LinkedTo(FD_A, FX_A), DoorS(o) .. "; " .. Line_(FD_A)); }
		// the two narrow doors at the found frame (puzzle27.py SWAPS; 1 and 2 above), each case's outcome in the log and
		// checked to be coherent (each door in one place, the found door's old self AFTER exactly while it hangs on the eve)
		// case 5: AFTER the ten-year door at the found door's old self: refused with the old door's words
		if (At()) { Carry(ten); h.said = ""; UseAt(mo, FD_A, 32); }
		if (At()) Check("case5TenRefusedByFoundOldSelf", h.carried == ten && F(FD_A).door && F(FD_A).door.oldOf == found && found.frame == F(FD_E) && Said("Rusted to its frame.") && Incoherent() == "",
			SaidNow() .. ";" .. Incoherent());
		// case 4: on the eve the ten-year door in hand at the found door the player hung there
		if (At()) { h.said = ""; UseAt(mo, FD_E, 32); }
		if (At())
		{
			swap4 = h.carried == found && ten.frame == F(FD_E);
			Info("case 4 (the eve, the ten-year door at the found door hung there): " .. (swap4 ? "a swap" : "no swap") .. "; " .. SaidNow() .. "; " .. FoundState());
			Check("case4Coherent", Incoherent() == "", Incoherent());
		}
		// case 3 after 4 (the ten-year door hung on the eve in the twin, the found door in hand): USE there again
		if (At()) { h.said = ""; if (swap4) UseAt(mo, FD_E, 32); }
		if (At() && swap4)
		{
			swap3a = h.carried == ten && found.frame == F(FD_E);
			Info("case 3 after 4 (the eve, the found door at the ten-year door hung in the twin on the eve): " .. (swap3a ? "a swap" : "no swap") .. "; " .. SaidNow() .. "; " .. FoundState());
			Check("case3AfterCase4Coherent", Incoherent() == "", Incoherent());
		}
		// case 3 as from case 1: the ten-year door hung AFTER in the found frame (by script, the found door taken off
		// the eve), the found door in hand walked through it to the eve, and USE at the twin there
		if (At())
		{
			if (ten.frame) { h.carried = null; Carry(ten); }
			if (found.frame) { h.carried = null; Carry(found); }
			PoseAt(mo, FD_A, 48);
			h.carried = ten;
			h.UseFrame(F(FD_A), mo);
			h.carried = found;
			Info("case 3 set up: " .. FoundState());
		}
		if (At()) Check("case3SetUp", ten.frame == F(FD_A) && LinkedTo(FD_A, FD_E) && h.carried == found && Incoherent() == "", FoundState() .. ";" .. Incoherent());
		Walk(mo, "case3FoundThroughTenToTheEve", FD_A, FD_E, 30);
		if (At()) { h.said = ""; UseAt(mo, FD_E, 32); }
		if (At())
		{
			swap3b = h.carried == ten && found.frame == F(FD_E);
			Info("case 3 (the eve, the found door at the ten-year door hung AFTER, seen in the twin): " .. (swap3b ? "a swap" : "no swap") .. "; " .. SaidNow() .. "; " .. FoundState());
			Check("case3Coherent", Incoherent() == "", Incoherent());
		}
		// back as before the cases (by script): the found door hung on the eve, its old self AFTER, the ten-year door in
		// its own frame, empty hands
		if (At())
		{
			if (ten.frame && ten.frame != F(TEN_A)) { AjarDoor k = h.carried; h.carried = null; Carry(ten); h.carried = k; }
			if (found.frame != F(FD_E))
			{
				if (found.frame) { h.carried = null; Carry(found); }
				h.carried = found; found.carried = true;
				h.UseFrame(F(FD_E), mo);
			}
			if (ten.frame != F(TEN_A)) { h.carried = ten; ten.carried = true; h.UseFrame(F(TEN_A), mo); }
			h.carried = null;
		}
		if (At()) Check("casesDoneStateRestored", found.frame == F(FD_E) && F(FD_A).door && F(FD_A).door.oldOf == found && ten.frame == F(TEN_A) && !h.carried && Incoherent() == "",
			FoundState() .. ";" .. Incoherent());
		// the found room on the eve: the lever
		Walk(mo, "eveFoundRoomThrough", FD_E, FX_E, 30);
		if (At()) PullLever(mo);
		if (Seg(120) && tt == 119) Check("leverOpensGateAfter", Gate() && Opening(Gate()) >= 90, String.Format("gate open %.0f", Opening(Gate())));
		// back AFTER: the found door, the twin hall, the south hall (put down), the ten-year door; to closet 129 AFTER
		// (put down: by The Chasm as before), the found door's old self into the room, the gate, the passage
		Walk(mo, "eveFoundRoomBack", FX_E, FD_E, 30);
		if (At()) { Info("(closet 129 to the south hall on the eve: put down)"); PoseAt(mo, TEN_E, 48); }
		Walk(mo, "tenToAfterAgain", TEN_E, TEN_A, 30);
		if (At()) { Info("(the south hall to closet 129 AFTER: put down)"); PoseAt(mo, FD_A, 48); }
		Walk(mo, "afterFoundRoomByOldSelf", FD_A, FX_A, 30);
		if (At()) { Sector g = Gate(); Vector2 gc = (0, 0); if (g) gc = g.centerspot; Pose(mo, gc.x, gc.y - 64, 90); Keys(WALKKEY); }
		if (Seg(30) && tt == 29) Info(String.Format("in the secret way: music %s; %s", c.playing, Where(mo)));
		if (Seg(200) && tt == 199) Check("theSecretWayEndsTheLevel", false, Where(mo));
	}
	AjarDoor tenKeep;
	bool swap4, swap3a, swap3b;
	// the found door and the ten-year door: where each is
	int Places(AjarDoor d)
	{
		int n = h.carried == d ? 1 : 0;
		let it = ThinkerIterator.Create("AjarFrame");
		AjarFrame f;
		while (f = AjarFrame(it.Next())) if (f.door == d) n++;
		return n;
	}
	int OldSelves(AjarDoor d)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor e;
		while (e = AjarDoor(it.Next())) if (e.IsOld() && e.oldOf == d) n++;
		return n;
	}
	// what is incoherent about them, or "": a door in no place or two, a frame not holding its door, the found door's
	// old self AFTER other than exactly while the found door hangs on the eve
	string Incoherent()
	{
		string bad = "";
		if (Places(found) != 1) bad = bad .. String.Format(" the found door in %d places;", Places(found));
		if (Places(ten) != 1) bad = bad .. String.Format(" the ten-year door in %d places;", Places(ten));
		if (found.frame && found.frame.door != found) bad = bad .. " the found door's frame does not hold it;";
		if (ten.frame && ten.frame.door != ten) bad = bad .. " the ten-year door's frame does not hold it;";
		if (h.carried == found && found.frame) bad = bad .. " the found door in hand and hung;";
		if (h.carried == ten && ten.frame) bad = bad .. " the ten-year door in hand and hung;";
		AjarDoor o = F(FD_A).door;
		bool oldThere = o && o.IsOld() && o.oldOf == found;
		bool onEve = found.frame == F(FD_E);
		if (oldThere != onEve) bad = bad .. String.Format(" the found door's old self AFTER %s while the found door %s on the eve;", oldThere ? "there" : "missing", onEve ? "hangs" : "does not hang");
		if (OldSelves(found) != (onEve ? 1 : 0)) bad = bad .. String.Format(" %d old selves of the found door;", OldSelves(found));
		if (OldSelves(ten)) bad = bad .. String.Format(" %d old selves of the ten-year door;", OldSelves(ten));
		return bad;
	}
	string FoundState()
	{
		return "in hand " .. (h.carried ? h.carried.Label() : "nothing") .. "; " .. DoorS(found) .. "; ten-year " .. DoorS(ten) .. "; found frame AFTER holds " .. DoorS(F(FD_A).door)
			.. ", on the eve " .. DoorS(F(FD_E).door) .. "; " .. Line_(FD_A) .. "; " .. Line_(FD_E);
	}

	// === MODE=8: the plain way out after the secret's moves ========================================================
	void PlainAfterSecret(Actor mo)
	{
		if (At()) { Carry(found); h.UseFrame(F(FD_E), mo); h.carried = null; Line lev = Lever(); if (lev) lev.Activate(mo, 0, SPAC_Use); }
		if (Seg(120) && tt == 119)
			Check("foundAndLeverDone", found.frame == F(FD_E) && F(FD_A).door && F(FD_A).door.oldOf == found && Gate() && Opening(Gate()) >= 90, DoorS(found) .. String.Format("; gate open %.0f", Opening(Gate())));
		if (At())
		{
			HangIn(door[1], EF + 1, mo);           // H into hand
			h.UseFrame(F(EF + 2), mo);
			HangIn(door[2], EF + 2, mo);           // H into hand again
			h.UseFrame(F(BR_E), mo);
			HangIn(door[CH], EF + 3, mo);
			HangIn(door[3], DK_E, mo);
		}
		if (At())
		{
			AjarDoor o = F(BR_A).door;
			Check("plainLayoutBuilt", !h.carried && door[1].frame == F(EF + 1) && door[2].frame == F(EF + 2) && door[CH].frame == F(EF + 3) && door[3].frame == F(DK_E) && door[4].frame == F(BR_E), SaidNow());
			Check("wayOutBuiltAfterSecret", o && o.IsOld() && o.oldOf == door[4] && h.wayOutBuilt && AllExit(AjarHinge.AFTER) && found.frame == F(FD_E) && Opening(Gate()) >= 90, DoorS(o) .. "; " .. Mouths());
		}
		if (At()) { PoseT(mo, 1, -200, 1664, 0); Path("-60,1664", 1); }
		if (Seg(200) && tt == 199) Check("intoTheBrassFrameEndsTheLevel", false, Where(mo) .. "; " .. Mouths());
	}

	// === MODE=9: views ============================================================================================
	void V(Actor mo, int n, Vector2 p, double ang, string what, double pitch = 0)
	{
		if (tic == 20 + 70 * n) { Pose(mo, p.x, p.y, ang, pitch); Info(String.Format("view %d: %s; %s", n + 1, what, Where(mo))); }
	}
	void Views27(Actor mo)
	{
		V(mo, 0, A(-640, -2048), 90, "AFTER: the start (id's), the ten-year door's frame to the left");
		V(mo, 1, A(-700, -1700), 180, "AFTER: the ten-year frame in the south hall's west wall, the ten-year door leaning beside it (stepped back)");
		V(mo, 2, Off(AF + 1, 200), InAngle(AF + 1) + 180, "AFTER: doorway 1 (id's 114), the night room's door's old self in it: id's door wearing BIGDOOR6");
		if (tic == 20 + 70 * 3 - 25) { PoseAt(mo, AF + 1, 32); PressUse(mo); }      // (after view 3's picture)
		V(mo, 3, Off(AF + 1, 200), InAngle(AF + 1) + 180, "AFTER: doorway 1 opened: the night room through it");
		V(mo, 4, A(-420, 1664), 0, "AFTER: the night room from its west end: the brass frame (empty) in the east end, candelabra");
		V(mo, 5, A(-320, -620), 90, "AFTER: the breach from the south hall");
		V(mo, 6, A(-320, -200), 270, "AFTER: the breach from the central hall");
		V(mo, 7, Off(AF + 2, 200), InAngle(AF + 2) + 180, "AFTER: doorway 2 sealed (door 2 hangs nowhere AFTER)");
		V(mo, 8, Off(EF + 1, 220, 40), InAngle(EF + 1) + 180, "the eve: doorway 1 with the night room's door (VIOLET) hung in it, numeral plate over the mouth");
		V(mo, 9, Off(EX + 1, 160), InAngle(EX + 1) + 180, "the eve: doorway 1 from the central hall: door 1's far face, a wall (AJHIB1: the BLUE door shut), its plate");
		V(mo, 10, E(-420, 1664), 0, "the eve: the night room, bare and lit, the bare doorway in its east end");
		V(mo, 11, E(-200, 1408), 0, "the eve: door 1 (BLUE) leaning in the cellar, from the red door's arch");
		if (tic == 20 + 70 * 11 + 2)
		{
			// what the red thing in the middle of the cellar is (stage 1's view 12): a trace at knee height
			for (int z = 8; z <= 56; z += 16)
			{
				FLineTraceData d;
				mo.LineTrace(0, 700, 0, 0, z, data: d);
				Info(String.Format("the cellar's red thing, a trace at %d up: hit type %d at (%.0f,%.0f,%.0f): %s%s", z, d.HitType, d.HitLocation.x - 2 * SHIFT, d.HitLocation.y, d.HitLocation.z,
					d.HitActor ? d.HitActor.GetClassName() .. String.Format(" (sprite %s)", d.HitActor.sprite ? "" : "") : "", d.HitLine ? String.Format("line %d, texture %s, sector %d", d.HitLine.Index(), TexMan.GetName(d.HitTexture), d.HitSector ? d.HitSector.Index() : -1) : ""));
			}
		}
		V(mo, 12, Off(EX + 1, 64), InAngle(EX + 1), "the eve: door 2 (GREEN) leaning in the central hall, from doorway 1's mouth");
		V(mo, 13, E(-1300, 480), 0, "the eve: The Chasm's door leaning in the closet under the octagon, through arch 24 from room 8");
		V(mo, 14, E(-1300, 560), 225, "the eve: room 8's stairs standing built");
		V(mo, 15, E(-576, -300), 90, "the eve: the central hall, Hell's dressing out, lamps for candles (from inside the hall)");
		if (tic == 20 + 70 * 16 - 5) { HangIn(door[4], BR_E, mo); h.carried = null; }
		V(mo, 16, E(-400, 1664), 0, "the eve: the night room's door (VIOLET) hung in the bare doorway: the room opens onto itself");
		V(mo, 17, A(-400, 1664), 0, "AFTER: its old self in the brass frame: the way out");
		V(mo, 18, Off(EF + 2, 200), InAngle(EF + 2) + 180, "the eve: doorway 2 empty (an empty frame), its numeral");
		// The Chasm
		if (tic == 20 + 70 * 19 - 5) { HangIn(door[CH], EF + 3, mo); h.carried = null; }
		V(mo, 19, Off(EF + 3, 200), InAngle(EF + 3) + 180, "the eve: The Chasm's door hung in doorway 3, room 8 opening onto The Chasm (BIGDOOR3, no numeral)");
		V(mo, 20, K(-1136, -760, 2), 0, "the eve: from corridor 50 east into 178: The Chasm's door's far side where id's blue door stood");
		V(mo, 21, K(-1150, -772, 2), 180, "the eve: the ledges' mouth from corridor 50, the eight-wide ledge west over the nukage");
		V(mo, 22, K(-2936, -136, 2), 315, "the eve: pit 63 from its north-west corner: the pad in its far corner, block 62", 25);
		V(mo, 23, K(-3200, 448, 2), 0, "the eve: the arm to platform 31 and the 64 gap: door 3 (YELLOW) leaning on the platform, facing the ledges");
		V(mo, 24, K(-3000, 448, 2), 0, "the eve: the far doorway on platform 31, empty (a wall)");
		V(mo, 25, K(-3000, 448, 1), 0, "AFTER: the far doorway, sealed (empty)");
		V(mo, 26, K(-1860, -508, 1), 110, "AFTER: The Chasm, id's: pit 25 and its pad from the ledges' corner, the nukage", 15);
		V(mo, 27, Off(FD_A, 120), InAngle(FD_A) + 180, "AFTER: the found door (RED) hanging new and open in closet 129's west wall");
		V(mo, 28, Off(FD_E, 120), InAngle(FD_E) + 180, "the eve: its frame's twin, a wall (a door hangs in this frame at a later time)");
		if (tic == 20 + 70 * 29 - 5) { Carry(found); h.UseFrame(F(FD_E), mo); h.carried = null; Line lev = Lever(); if (lev) lev.Activate(mo, 0, SPAC_Use); }
		V(mo, 29, Off(FX_E, 40), InAngle(FX_E), "the eve: the found room, the lever in its north wall");
		V(mo, 30, Off(FX_A, 40), InAngle(FX_A), "AFTER: the found room, the gate open, the rose passage behind it");
		// the eve in the Institute's look (tools/look27.py, AJAR_LOOK27): each room kind from inside, then the doors (the
		// Institute's colour doors: 1 BLUE, 2 GREEN, 3 YELLOW, the night room's VIOLET; with AJAR_LOOK27=0 id's)
		V(mo, 31, E(-640, -2048), 90, "the eve: the lobby (the south hall) from id's start");
		V(mo, 32, E(-1000, -2200), 180, "the eve: the corridor (the way round the south-west, 98), west");
		V(mo, 33, E(-1696, -1540), 90, "the eve: the canteen (the twin hall), its yard north from the porch 116");
		V(mo, 34, E(-2080, -600), 270, "the eve: the cloakroom (the twin closet 129), south to the found door's frame");
		V(mo, 35, E(-640, 950), 90, "the eve: the archive (the central hall), its north wall and the card index");
		V(mo, 36, E(-420, 580), 60, "the eve: the archive, the stacks (id's bookcases) in the closet 74");
		V(mo, 37, E(-1408, -60), 80, "the eve: the lab (room 8's stairs from the landing 14), the blackboard");
		V(mo, 38, E(1300, 800), 180, "the eve: the lab (the north-east rooms, 66), west");
		V(mo, 39, E(-1280, 800), 90, "the eve: the experiment hall (the north-west hall's yard), north");
		V(mo, 40, E(800, 1450), 180, "the eve: the pump room (the north cellar), west to the caged lamp over 81");
		V(mo, 41, E(-160, 1408), 180, "the eve: the way to the night room (the corridor behind the red door), west");
		V(mo, 42, E(-196, 1440), 90, "the eve: the way to the night room, the passage north into the night room");
		V(mo, 43, E(-160, 1664), 180, "the eve: the night room, bare, from its east end: the night room's door's far side in VIOLET's surround");
		V(mo, 44, E(100, 1408), 0, "the eve: door 1 (BLUE) leaning in the cellar, near");
		V(mo, 45, E(-576, -330), 90, "the eve: door 2 (GREEN) leaning in the central hall, near");
		V(mo, 46, K(-3080, 448, 2), 0, "the eve: door 3 (YELLOW) leaning on The Chasm's platform 31, near");
		if (tic == 20 + 70 * 47 - 5) { HangIn(door[2], EF + 2, mo); h.carried = null; }
		V(mo, 47, Off(EF + 2, 200), InAngle(EF + 2) + 180, "the eve: door 2 (GREEN) hung in doorway 2, from the central hall");
		if (tic == 20 + 70 * 48 - 5) { HangIn(door[3], EF + 3, mo); h.carried = null; }
		V(mo, 48, Off(EF + 3, 200), InAngle(EF + 3) + 180, "the eve: door 3 (YELLOW) hung in doorway 3, from room 8");
		V(mo, 49, Off(EF + 1, 120), InAngle(EF + 1) + 180, "the eve: doorway 1 with the night room's door (VIOLET) hung in it, near, from the south hall");
		if (tic == 20 + 70 * 50 - 5) Carry(door[1]);
		V(mo, 50, E(-640, -2048), 90, "the eve: door 1 (BLUE) in the hand, in the lobby");
		cur = 20 + 70 * 50 + 30;
	}
}

