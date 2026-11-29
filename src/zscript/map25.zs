// MAP25 "Open Door Policy" (tools/map_opendoor.py; the leak: leak.zs; its graph and check: tools/puzzle25.py).
// MAP=MAP25 MODE=n tools/smoke.sh <out> (tools/smoke_MAP25_n.cfg). THEN is NOW + (6144, 0). Regions as puzzle25.py
// numbers them; fire doors by their causes' tids (puzzle25.FIRE: D1 61, D2..D9 62..69, FW1 71, FE2 72, FW3 73,
// FE3 74, FW4 75, FE4 76, FST 77, FNS 78, DU1 81, DUa..DUc 82..84, DU2 85, HS 86, HN 87, DN 88; D9's held 89).
// Frames 101..118 NOW (+20 THEN), the brass frame 117 (NOW only); far sides RED 201 (H), BLUE 202 (the night
// room), GREEN 203 (the hall), +20 THEN.
//   1 the way through: the seven steps by script, to the end of the level (also with ajar.pk3 alone)
//   2 the law: each fire door of the way, the round-about ways, D9, W3's stair, the brass frame
//   3 what cannot be done
//   4 the seam and Entryway (build/ajar-classic.pk3)
//   5 views (tools/smoke_MAP25_5.cfg shoots)

class OpenDoorTest : EventHandler
{
	const OFF = 6144;
	const WALKKEY = 0x1900;
	// regions (tools/puzzle25.py)
	const HALL = 1; const RA = 2; const RB = 3; const RC = 4; const RD = 5; const RE = 6; const RF = 7; const RG = 8; const RH = 9;
	const W1 = 10; const E1 = 11; const E2 = 12; const W3 = 13; const E3 = 14; const W4 = 15; const E4 = 16; const ST = 17; const NS = 18;
	const U1 = 19; const U2 = 20; const U3 = 21; const U4 = 22; const DUCT = 23; const NIGHT = 24; const SRC = 25; const LODGE = 26;
	int tic, cur, tt;
	int checks, fails;
	AjarHandler h;
	AjarThenHandler th;
	AjarLeakHandler lk;
	AjarDoor clocked, shadow, red, blue, green;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "MAP25"; }

	bool Seg(int n)
	{
		bool now = tic >= cur && tic < cur + n;
		if (now) tt = tic - cur;
		cur += n;
		return now;
	}
	bool At() { return Seg(1); }
	bool End(int n) { return Seg(n) && tt == n - 1; }

	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }

	// --- the place ---------------------------------------------------------------------------------------------
	AjarThenCause Cause(int tid) { return th.FindCause(tid); }
	int Setting(int tid) { let c = Cause(tid); return c ? c.setting : -1; }
	bool Taken(int n) { return lk.IsTaken(n); }
	Sector SectorAt(double x, double y) { return level.PointInSector((x, y)); }
	double FZ(double x, double y) { Sector s = SectorAt(x, y); return s.floorplane.ZatPoint((x, y)); }
	double CZ(double x, double y) { Sector s = SectorAt(x, y); return s.ceilingplane.ZatPoint((x, y)); }
	int Light(double x, double y) { return SectorAt(x, y).lightlevel; }
	string Flat(double x, double y) { return TexMan.GetName(SectorAt(x, y).GetTexture(Sector.floor)); }
	int RegionAt(Actor a) { return AjarLeakHandler.RegionOf(level.PointInSector(a.pos.xy)); }
	string Taking() { return String.Format("taken %x", lk.taken); }
	bool HasKey(Actor mo, class<Inventory> k) { return mo.FindInventory(k) != null; }
	AjarFrame F(int id) { return h.FindFrame(id); }
	string Said() { return h.said; }

	// --- the player's controls (as leaktest.zs) -----------------------------------------------------------------
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		walking = false;
		Keys();
	}
	bool InThen(Actor mo) { return th.when.InThen(mo.pos.xy); }
	string Where(Actor mo) { return String.Format("(%.1f,%.1f,%.1f) angle %.1f %s region %d", mo.pos.x, mo.pos.y, mo.pos.z, mo.angle, InThen(mo) ? "THEN" : "NOW", RegionAt(mo)); }
	int fwd;
	uint btn;
	Vector2 walkGoal;
	bool walking;
	void Keys(int f = 0, uint b = 0) { fwd = f; btn = b; }
	void WalkTo(double x, double y) { walkGoal = (x, y); walking = true; }
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp) return;
		if (walking)
		{
			Vector2 d = walkGoal - mo.pos.xy;
			if (d.Length() < 6) { walking = false; Keys(); }
			else { mo.angle = VectorAngle(d.x, d.y); fwd = WALKKEY; }
		}
		if (!(fwd || btn)) return;
		pp.player.cmd.forwardmove = fwd;
		pp.player.cmd.buttons = btn;
		pp.HandleMovement();
	}
	void PressUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	// every monster still and out of the way (or awake again): the scripted runs are not fights
	void StillAll(bool still)
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0) { if (still) a.Deactivate(null); else a.Activate(null); a.bSolid = !still; }
	}

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		th = AjarThenHandler.Get();
		lk = AjarLeakHandler.Get();
		if (!th || !th.ready || !lk || !lk.ready) return;
		tic++;
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.IsShadow()) shadow = d;
				else if (d.IsClocked()) clocked = d;
				else if (d.args[1] == 1) red = d;
				else if (d.args[1] == 2) blue = d;
				else if (d.args[1] == 3) green = d;
			}
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		}
		if (tic == 2)
			for (int k = 0; k < lk.fdCause.Size(); k++)
				if (!lk.fdCause[k] || lk.fdA[k] <= 0 || lk.fdB[k] <= 0)
					Info(String.Format("fire door %d: cause %d regions %d %d", k, lk.fdCause[k] ? lk.fdCause[k].tid : -1, lk.fdA[k], lk.fdB[k]));
		if (tic % 35 == 2) StillAll(true);
		cur = 3;
		if (mode == 1) WayThrough(mo);
		else if (mode == 2) Law(mo);
		else if (mode == 3) Cannot(mo);
		else if (mode == 4) Seam(mo);
		else if (mode == 5) Views(mo);
		if (mode >= 2 && mode <= 4 && tic == cur + 1) Done();
		Drive(mo);
	}

	void Door(int tid, int st) { th.SetCause(Cause(tid), st, null); }
	// all at once (the views): NOW as THEN has it, no moving (as leaktest.zs)
	void Settle()
	{
		lk.FireDoors();
		int now = lk.Compute();
		if (now != lk.taken) lk.Flip(now);
		for (int n = 1; n < lk.region.Size(); n++) if (lk.region[n]) th.Snap(lk.region[n]);
		for (int k = 0; k < lk.leaf.Size(); k++) if (lk.leafWant[k] >= 0) { lk.Snap(k); lk.leafWant[k] = -1; }
	}
	// a fire door's leaf NOW, found by its cause, and whether it is a Doom door now (a USE special on it)
	Sector FireLeaf(int tid)
	{
		for (int k = 0; k < lk.fdCause.Size(); k++)
			if (lk.fdCause[k] && lk.fdCause[k].tid == tid)
				for (int j = 0; j < lk.leaf.Size(); j++) if (lk.leafKind[j] == 0 && lk.leafOf[j] == k) return lk.leaf[j];
		return null;
	}
	bool LeafOpen(int tid) { Sector s = FireLeaf(tid); return s && s.ceilingplane.ZatPoint(s.centerspot) > s.floorplane.ZatPoint(s.centerspot) + 60; }
	bool LeafUse(int tid)
	{
		Sector s = FireLeaf(tid);
		if (!s) return false;
		for (int i = 0; i < s.lines.Size(); i++) if (s.lines[i].special) return true;
		return false;
	}
	int heldSaid()
	{
		let it = ThinkerIterator.Create("AjarLeakHeld");
		let a = AjarLeakHeld(it.Next());
		return a ? a.said : -1;
	}
	int saidBefore;

	void Done() { Console.Printf("AJARTEST openDoorDone=1 checks=%d failed=%d", checks, fails); }

	// through a frame or a far side: posed in front of it, a few steps on
	void Into(Actor mo, double x, double y, double ang) { Pose(mo, x, y, ang); Keys(WALKKEY); }
	// THEN, at the hall's frame 121 (the clocked door's shadow), back to NOW; NOW at 101, to THEN
	void BackNow(Actor mo) { Into(mo, OFF - 448, -9760, 270); }
	void ToThen(Actor mo) { Into(mo, -448, -9760, 270); }

	// === MODE=1: the way through ================================================================================
	void WayThrough(Actor mo)
	{
		if (At())
		{
			Check("startTaken", !Taken(HALL) && !Taken(LODGE) && !Taken(E1) && Taken(RA) && Taken(RH) && Taken(W3) && Taken(NIGHT) && Taken(SRC), Taking());
			Check("startBrassCovered", CZ(480, 2144) <= 56.5, String.Format("cover %.1f", CZ(480, 2144)));
			Check("startW3Pit", FZ(-1184, -4900) == -16, String.Format("step %.1f", FZ(-1184, -4900)));
			Check("startD1ShutThen", Setting(61) == 0 && Setting(62) == 1 && Setting(69) == 1);
			// 1. the clocked door into the hall's frame 101
			clocked.Used(mo);
			Pose(mo, -448, -9760, 270);
			PressUse(mo);
		}
		if (At()) { Check("s1ClockedIn101", clocked.frame == F(101) && shadow.frame == F(121), Said()); ToThen(mo); }
		if (End(30)) { Keys(); Check("s1IntoThen", InThen(mo), Where(mo)); Pose(mo, OFF - 96, -9060, 90); PressUse(mo); }
		if (End(80)) { Info(String.Format("D1 THEN opened: setting %d", Setting(61))); WalkTo(OFF - 96, -8800); }
		if (End(70)) { Pose(mo, OFF - 96, -8960, 270); PressUse(mo); }          // shut behind, from A's side
		if (End(80))
		{
			Check("s1D1ShutAgain", Setting(61) == 0 && !Taken(HALL), Taking());
			bool open = true;
			for (int tid = 62; tid <= 69; tid++) if (Setting(tid) != 1) open = false;
			Check("s1CorridorOpenThen", open && InThen(mo) && RegionAt(mo) == 0, Where(mo));
			Pose(mo, OFF - 96, 300, 90);
			Check("s1FarEndThen", InThen(mo) && FloorAt(mo.pos.xy) == 0, Where(mo));
			BackNow(mo);
		}
		// 2. NOW: D1 by USE, A, FW1 open: the blue card in W1
		if (End(30)) { Keys(); Check("s1BackNow", !InThen(mo), Where(mo)); Pose(mo, -96, -9060, 90); PressUse(mo); }
		if (End(50)) WalkTo(-96, -8800);
		if (End(70)) { Check("s2ThroughD1", RegionAt(mo) == RA, Where(mo)); Pose(mo, -640, -8432, 180); WalkTo(-760, -8432); }
		if (End(40)) Check("s2BlueCard", HasKey(mo, "BlueCard"), Where(mo));
		// 3. E2's Doom door (the blue card), the strongroom, RED
		if (At()) { Pose(mo, 952, -6088, 0); PressUse(mo); }
		if (End(50)) WalkTo(1080, -6088);
		if (End(60))
		{
			Check("s3InStrongroom", mo.pos.x > 1000 && RegionAt(mo) == E2, Where(mo));
			red.Used(mo);
		}
		if (At()) Check("s3CarryingRed", h.carried == red, Said());
		// 4. THEN FW3 and DU1 shut; NOW up W3's stair, DU1 by USE, the yellow card in U3
		if (At()) ToThen(mo);
		if (End(30)) { Keys(); Check("s4ThenWithRed", InThen(mo) && h.carried == red, Where(mo)); Pose(mo, OFF - 184, -4928, 180); PressUse(mo); }
		if (End(80)) { Check("s4FW3Shut", Setting(73) == 0, String.Format("FW3 %d", Setting(73))); Pose(mo, OFF - 1200, -4736, 180); PressUse(mo); }
		if (End(80)) { Check("s4DU1Shut", Setting(81) == 0, String.Format("DU1 %d", Setting(81))); BackNow(mo); }
		if (End(100))
		{
			Keys();
			Check("s4W3Untaken", !Taken(W3) && Taken(U3) && Taken(U1), Taking());
			Check("s4StairWhole", FZ(-1184, -4900) == 208 && FZ(-1184, -5296) == 16, String.Format("steps %.1f %.1f", FZ(-1184, -5296), FZ(-1184, -4900)));
			Pose(mo, -1184, -5360, 90);
			WalkTo(-1184, -4740);
		}
		if (End(200)) { Check("s4UpTheStair", mo.pos.z == 256, Where(mo)); Pose(mo, -1212, -4736, 180); PressUse(mo); }
		if (End(50)) WalkTo(-1392, -4736);
		if (End(70)) { Check("s4InU1", RegionAt(mo) == U1, Where(mo)); Pose(mo, -1392, -3380, 90); WalkTo(-1392, -3260); }
		if (End(50)) Check("s4YellowCard", HasKey(mo, "YellowCard"), Where(mo));
		// 5. down the north stair; RED hung THEN in E1's 115 (135); NOW from H through RED's far side: the red skull
		if (At()) { Pose(mo, -1392, -2056, 90); PressUse(mo); }
		if (End(50)) WalkTo(-1392, -1940);
		if (End(60)) WalkTo(-1328, -1560);
		if (End(120)) WalkTo(-1000, -1500);
		if (End(100)) { Check("s5DownTheNorthStair", RegionAt(mo) == NS && mo.pos.z == 0, Where(mo)); ToThen(mo); }
		if (End(30)) { Keys(); Pose(mo, OFF + 656, -8368, 0); PressUse(mo); }
		if (End(80)) { Check("s5RedHungThenInE1", red.frame == F(135), Said()); BackNow(mo); }
		if (End(100))
		{
			Keys();
			AjarDoor old = F(115).door;
			Check("s5OldRedNow", old && old.IsOld() && old.oldOf == red, Said());
			Check("s5E1Taken", Taken(E1), Taking());
			Into(mo, 0, -368, 0);
		}
		if (End(30)) { Keys(); Check("s5InE1", RegionAt(mo) == E1 && !InThen(mo), Where(mo)); WalkTo(400, -8300); }
		if (End(100)) { Check("s5RedSkull", HasKey(mo, "RedSkull"), Where(mo)); Into(mo, 640, -8368, 0); }
		if (End(30)) { Keys(); Check("s5BackInH", RegionAt(mo) == RH, Where(mo)); }
		// 6. the stores' Doom door (the red skull), the closet, BLUE
		if (At()) { Pose(mo, 760, -1448, 0); PressUse(mo); }
		if (End(50)) WalkTo(880, -1448);
		if (End(60)) { Check("s6InCloset", mo.pos.x > 800 && RegionAt(mo) == ST, Where(mo)); blue.Used(mo); }
		if (At()) Check("s6CarryingBlue", h.carried == blue, Said());
		// 7. DN shut THEN; NOW the yellow door, DN by USE, BLUE in the brass frame
		if (At()) ToThen(mo);
		if (End(30)) { Keys(); Pose(mo, OFF + 352, 1964, 90); PressUse(mo); }
		if (End(80)) { Check("s7DNShutThen", Setting(88) == 0, String.Format("DN %d", Setting(88))); BackNow(mo); }
		if (End(100))
		{
			Keys();
			Check("s7NightUntaken", !Taken(NIGHT), Taking());
			Check("s7BrassClear", CZ(480, 2144) >= 215.5, String.Format("cover %.1f", CZ(480, 2144)));
			Pose(mo, 352, 1820, 90);
			PressUse(mo);
		}
		if (End(50)) WalkTo(352, 1964);
		if (End(60)) { Check("s7PastYellowDoor", mo.pos.y > 1872, Where(mo)); PressUse(mo); }
		if (End(50)) WalkTo(352, 2080);
		if (End(60)) { Check("s7InNightRoom", RegionAt(mo) == NIGHT, Where(mo)); Pose(mo, 470, 2144, 0); PressUse(mo); }
		if (At()) { Check("s7BlueInBrass", blue.frame == F(117), Said()); Done(); Keys(WALKKEY); }
	}

	// === MODE=2: the law ========================================================================================
	void Law(Actor mo)
	{
		// each fire door of the way: shut THEN, a Doom door NOW, its region cut off; open THEN, standing open NOW
		if (At()) { Check("lawStart", !Taken(HALL) && Taken(RA) && LeafUse(61) && !LeafOpen(61), Taking()); Door(61, 1); }
		if (End(150)) { Check("lawD1Open", Taken(HALL) && LeafOpen(61) && !LeafUse(61), Taking()); Door(61, 0); Door(73, 0); }
		if (End(150)) Check("lawFW3ShutW3StillTaken", !Taken(HALL) && Taken(W3) && Taken(U1) && LeafUse(73) && !LeafOpen(73), Taking());
		// W3 by the floor above (DU1 open): taken, its stair a pit
		if (At()) Check("lawW3PitByTheFloorAbove", FZ(-1184, -4900) == -16, String.Format("step %.1f", FZ(-1184, -4900)));
		if (At()) Door(81, 0);
		if (End(150)) Check("lawW3UntakenStairWhole", !Taken(W3) && Taken(U1) && FZ(-1184, -4900) == 208 && LeafUse(81), Taking() .. String.Format(" step %.1f", FZ(-1184, -4900)));
		// the round-about way by the floor above: DU2 shut too, the floor above is cut off
		if (At()) Door(85, 0);
		if (End(150)) { Check("lawUpperCutOff", !Taken(U1) && !Taken(U2) && !Taken(U3) && !Taken(U4) && Taken(NS), Taking()); Door(85, 1); Door(81, 1); Door(73, 1); }
		if (End(150)) Check("lawUpperBack", Taken(W3) && Taken(U4) && Taken(U1), Taking());
		// the duct: FE3 shut, E3 still taken by the duct and E4; HN shut too, E3 cut off
		if (At()) Door(74, 0);
		if (End(150)) { Check("lawE3ByTheDuct", Taken(E3) && Taken(DUCT), Taking()); Door(87, 0); }
		if (End(150)) { Check("lawE3CutOff", !Taken(E3) && !Taken(DUCT) && Taken(E4), Taking()); Door(87, 1); Door(74, 1); }
		if (End(150)) Check("lawE3Back", Taken(E3) && Taken(DUCT), Taking());
		// GREEN carries the leak home: hung THEN in W1's frame (127), old GREEN NOW in 107 onto the hall
		if (At()) { green.Used(mo); Pose(mo, OFF - 976, -8432, 180); PressUse(mo); }
		if (End(150)) { Check("lawGreenCarriesHome", green.frame == F(127) && Taken(HALL), Said() .. " " .. Taking()); PressUse(mo); }
		if (End(150)) Check("lawGreenDownHallUntaken", h.carried == green && !Taken(HALL), Said() .. " " .. Taking());
		if (At()) { Pose(mo, -96, -9600, 90); h.DropDoor(h.carried, mo); h.carried = null; }
		// RED delivers the leak to E1: hung THEN in 116 (136); down again, E1 untaken
		if (At()) { red.Used(mo); Pose(mo, OFF + 368, -8608, 270); PressUse(mo); }
		if (End(150)) { Check("lawRedDeliversE1", red.frame == F(136) && Taken(E1), Said() .. " " .. Taking()); PressUse(mo); }
		if (End(150)) Check("lawRedDownE1Untaken", h.carried == red && !Taken(E1), Said() .. " " .. Taking());
		if (At()) { Pose(mo, -96, -9600, 90); h.DropDoor(h.carried, mo); h.carried = null; }
		// D9 refuses to shut
		if (At()) { saidBefore = heldSaid(); Pose(mo, OFF - 96, 290, 90); PressUse(mo); }
		if (End(100)) Check("lawD9Refuses", Setting(69) == 1 && heldSaid() == saidBefore + 1 && Taken(RH) && LeafOpen(69) && !LeafUse(69), String.Format("said %d -> %d; %s", saidBefore, heldSaid(), Said()));
		// the brass frame: covered while DN is open, clear with DN shut
		if (At()) { Check("lawBrassCovered", Taken(NIGHT) && CZ(480, 2144) <= 56.5, String.Format("cover %.1f", CZ(480, 2144))); Door(88, 0); }
		if (End(150)) { Check("lawBrassClear", !Taken(NIGHT) && CZ(480, 2144) >= 215.5 && LeafUse(88), String.Format("cover %.1f", CZ(480, 2144))); Door(88, 1); }
		if (End(150)) Check("lawBrassCoveredAgain", Taken(NIGHT) && CZ(480, 2144) <= 56.5, String.Format("cover %.1f", CZ(480, 2144)));
	}

	// === MODE=3: what cannot be done ============================================================================
	void Cannot(Actor mo)
	{
		// no way up but W3's stair, and it is a pit while W3 is taken: a run at it from the room
		if (At()) { Check("noUpW3Taken", Taken(W3) && FZ(-1184, -4900) == -16); Pose(mo, -1184, -5340, 90); Keys(WALKKEY); }
		if (End(140)) { Keys(); Check("noUpThePit", mo.pos.z < 100 && mo.pos.y < -4800, Where(mo)); Pose(mo, -1000, -4740, 180); Keys(WALKKEY); }
		if (End(100)) { Keys(); Check("noUpFromTheRoomSide", mo.pos.z < 100, Where(mo)); }
		// the north stair's missing flight: a run at its landing (128 up) from the room
		if (At()) { Pose(mo, -1328, -1260, 270); Keys(WALKKEY); }
		if (End(140)) { Keys(); Check("noUpTheMissingFlight", mo.pos.z < 100, Where(mo)); Pose(mo, -1100, -1552, 180); Keys(WALKKEY); }
		if (End(100)) { Keys(); Check("noUpToTheLanding", mo.pos.z < 100, Where(mo)); }
		// E1 is never Doom's without a door left hanging: every fire door open, then every one shut
		if (At()) { for (int tid = 61; tid <= 88; tid++) if (Cause(tid) && tid != 69) Door(tid, 1); }
		if (End(150)) { Check("e1NotWithAllOpen", !Taken(E1) && Taken(HALL) && Taken(U1), Taking()); for (int tid = 61; tid <= 88; tid++) if (Cause(tid) && tid != 69) Door(tid, 0); }
		if (End(150)) Check("e1NotWithAllShut", !Taken(E1) && !Taken(RA) && Taken(RH), Taking());
		// a Doom door whose room is not taken shows nothing: E2's alcove shut to the wall
		if (At()) Check("doomDoorNoPlateUntaken", !Taken(E2) && CZ(960, -6088) <= 0.5, String.Format("alcove %.1f", CZ(960, -6088)));
		if (At()) { for (int tid = 61; tid <= 88; tid++) if (Cause(tid) && tid != 69) Door(tid, FireStart(tid)); }
		if (End(150)) Check("doomDoorShowsTaken", Taken(E2) && CZ(960, -6088) >= 71.5, String.Format("alcove %.1f", CZ(960, -6088)));
		// BLUE refused by the covered brass frame (DN open THEN)
		if (At()) { blue.Used(mo); Pose(mo, 424, 2144, 0); PressUse(mo); }
		if (At()) Check("blueRefusedCovered", Taken(NIGHT) && h.carried == blue && blue.frame != F(117), Said());
	}
	int FireStart(int tid) { return tid == 61 ? 0 : 1; }

	// === MODE=4: the seam and Entryway ==========================================================================
	void Seam(Actor mo)
	{
		bool classic = AjarClassic.PieceAt((-96, 800)) == 1;
		if (At()) { Check("classicLoaded", classic, "(MODE=4 needs build/ajar-classic.pk3)"); Pose(mo, -96, 600, 90); WalkTo(-96, 780); }
		if (End(60)) { Check("seamIntoEntryway", AjarClassic.PieceAt(mo.pos.xy) == 1 && mo.pos.y > 704, Where(mo) .. String.Format(" piece %d", AjarClassic.PieceAt(mo.pos.xy))); WalkTo(-96, 1000); }
		if (End(90)) WalkTo(-64, 1300);
		if (End(120)) WalkTo(-64, 1600);
		if (End(90)) WalkTo(352, 1600);
		if (End(140)) WalkTo(352, 1760);
		if (End(60)) { Check("seamIntoThePassage", AjarClassic.PieceAt(mo.pos.xy) == 0 && RegionAt(mo) == SRC && mo.pos.y > 1700, Where(mo)); PressUse(mo); }
		if (End(60)) Check("yellowDoorLocked", mo.pos.y < 1856 && CZ(352, 1864) <= 56.5, String.Format("leaf %.1f", CZ(352, 1864)));
		if (At()) { mo.GiveInventory("YellowCard", 1); Pose(mo, 352, 1820, 90); PressUse(mo); }
		if (End(50)) WalkTo(352, 1964);
		if (End(60)) { Check("yellowDoorOpens", mo.pos.y > 1872, Where(mo)); Check("dnOpenThenStandsOpen", Setting(88) == 1 && LeafOpen(88) && !LeafUse(88)); }
		// DN at both times: shut THEN by USE there, a Doom door NOW
		if (At()) { Pose(mo, OFF + 352, 1964, 90); PressUse(mo); }
		if (End(150)) { Check("dnShutThenByUse", Setting(88) == 0 && LeafUse(88) && !LeafOpen(88)); Pose(mo, 352, 1964, 90); PressUse(mo); }
		if (End(50)) WalkTo(352, 2080);
		if (End(60)) Check("dnDoomDoorNow", RegionAt(mo) == NIGHT && !InThen(mo), Where(mo));
	}

	// === MODE=5: views (tools/smoke_MAP25_5.cfg shoots at 70 n) =================================================
	int viewN;
	void View(Actor mo, string what, double x, double y, double ang, double pitch = 0)
	{
		Settle();
		Pose(mo, x, y, ang, pitch);
		Info(String.Format("view %d: %s; %s", viewN++, what, Taking()));
	}
	void Views(Actor mo)
	{
		if (Seg(15)) {}
		if (At()) { mo.bInvisible = true; View(mo, "the hall NOW at the start (Post Box), D1 shut", -96, -9760, 90); }
		if (Seg(69)) {}
		if (At()) { Door(61, 1); View(mo, "the long view NOW, every door of the spine open: Doom's to the source", -96, -9000, 90); }
		if (Seg(69)) {}
		if (At()) View(mo, "the long view THEN", OFF - 96, -9000, 90);
		if (Seg(69)) {}
		if (At()) { Door(61, 0); View(mo, "W1 NOW taken", -300, -8432, 180); }
		if (Seg(69)) {}
		if (At()) { Door(71, 0); View(mo, "W1 NOW untaken (FW1 shut THEN)", -300, -8432, 180); Door(71, 1); }
		if (Seg(69)) {}
		if (At()) View(mo, "E2 NOW taken: the strongroom's Doom door", 700, -6088, 0);
		if (Seg(69)) {}
		if (At()) { Door(72, 0); View(mo, "E2 NOW untaken: the same wall, plain", 700, -6088, 0); Door(72, 1); }
		if (Seg(69)) {}
		if (At()) View(mo, "W3 NOW taken: the stair a pit", -1000, -5340, 120);
		if (Seg(69)) {}
		if (At()) { Door(73, 0); Door(81, 0); View(mo, "W3 NOW untaken: the stair whole", -1000, -5340, 120); Door(73, 1); Door(81, 1); }
		if (Seg(69)) {}
		if (At()) View(mo, "the upper spine NOW (U2)", -1392, -4500, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "the duct NOW", 1088, -4400, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "E4 NOW taken (the canteen)", 600, -2900, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "the north stair NOW: its lower flight gone", -900, -1300, 200);
		if (Seg(69)) {}
		if (At()) View(mo, "the north stair THEN: whole", OFF - 900, -1300, 200);
		if (Seg(69)) {}
		if (At()) View(mo, "H NOW: D9 held open, the vestibule", -96, 100, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "Entryway from the throat", -96, 600, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "the night room NOW, taken: the brass frame under Doom's stone", 250, 2144, 0);
		if (Seg(69)) {}
		if (At()) { Door(88, 0); View(mo, "the night room NOW, untaken: the brass frame clear", 250, 2144, 0); }
		if (Seg(69)) {}
		if (At()) View(mo, "the night room THEN", OFF + 250, 2144, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the anteroom THEN (where Entryway is NOW)", OFF - 96, 760, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "a fire door's notice NOW (D2 from A)", -96, -7950, 70);
		if (Seg(69)) {}
		if (At()) View(mo, "a wing door's notice THEN (FW3 from D)", OFF - 140, -5000, 150);
		if (Seg(69)) {}
	}
}
