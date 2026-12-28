// MAP25 "Open Door Policy" (tools/map_opendoor.py; the leak: leak.zs; its graph and check: tools/puzzle25.py).
// MAP=MAP25 MODE=n tools/smoke.sh <out> (tools/smoke_MAP25_n.cfg). THEN is NOW + (6144, 0). Regions as puzzle25.py
// numbers them; fire doors by their causes' tids (puzzle25.FIRE: D1 61, D2..D9 62..69, FW1 71, FE2 72, FW3 73,
// FE3 74, FW4 75, FE4 76, FST 77, FNS 78, DU1 81, DUa..DUc 82..84, DU2 85, HS 86, HN 87, DN 88; D9's held 89).
// Frames 101..118 NOW (+20 THEN; no frame 117 NOW since 2026-12-03: the brass frame is AFTER's, 177); far sides RED
// 201 (H), BLUE 202 (the night room), GREEN 203 (the hall), +20 THEN, +60 AFTER.
//   1 the way through: the seven steps by script, to the end of the level (also with ajar.pk3 alone)
//   2 the law: each fire door of the way, the round-about ways, D9, D1's closer (GREEN in E1's frames: E1 not
//     taken), W3's stair, the brass frame
//   3 what cannot be done (and the court: not got into from its windows; a monster in a taken corridor neither sees
//     nor hits the player across it; nobody is shut in the stub of the passage NOW: from behind the yellow door, no
//     key, the neck's red skull's door opens from the stub)
//   4 the seam and Entryway (build/ajar-classic.pk3; through the neck's red skull's door NOW with the red skull)
//   5 the look board's tour (tools/board25_shots.sh, tools/smoke_MAP25_5.cfg shoots)
//   6 Doom's music wherever Doom is (classic.zs, AjarClassic.WorldTick; build/ajar-classic.pk3)
//   7 ... kept over a save and a load (smoke_MAP25_7.cfg saves and loads; build/ajar-classic.pk3)
//   8 the fire doors shown and heard: hung open at both times, the release buttons THEN and dead NOW, their lamps,
//     the sounds by count (leak.zs FireSounds; -nosound), Doom's own door NOW
//   9 the trip to the theatre THEN, by the porter's door (theatre25.zs AjarTheatreTrip; nothing on the HUD at the
//     start, no notice, nothing nailed, one frame; the porter's key board, USE does nothing; the turnstile refuses a
//     carried door; the trials room: its dark doorways, the rack and the model's table stop the player, no loose door
//     in it; portal A one way into the booth, its door locked, the machine's second key on the crew's toolbox, its
//     words, YELLOW hung in 145 the way out, nothing said; portal B one way home, the stage not visited; the hall's
//     doors THEN standing open, the shutter down over the machine's frame with the key in hand; a second trip, YELLOW
//     taken down and hung again)
//  10 the machine (ledger25.zs, LedgerTest): the hall's doors THEN open, the shutter down THEN (none NOW), BLUE in
//     the hall AFTER, the post's supplies and the megasphere AFTER (nothing NOW), the stores' closet's supplies, the
//     desk's switches empty; NOW the neck's red skull's door (since 2026-12-05 shut NOW, its lock to Entryway) stops a
//     walk, stays shut without the red skull, opens with it, into the stub of the passage, the yellow door refusing without the
//     yellow card and opening with it, the night room NOW a dead end, back without a key, the machine hall's doorway
//     in the stub the passage's wall (USE, a run: not entered); the clocked door carried THEN to the machine:
//     the shutter stops it; the desk without a key does nothing; the machine's first key in the stores' closet NOW,
//     there only while the stores are Doom's, behind the red skull's door; at the desk the first key alone goes in, the
//     shutter stays down; a fresh desk, the second key alone goes in, the shutter stays down; with both in they turn,
//     the shutter goes up; the door hung in 170: it runs, the words, its other leaf AFTER in 210 (seen), no frame NOW,
//     the neck's door NOW not moved; through it the machine hall AFTER, quiet; the leaf AFTER not taken down (its words, once in a
//     while); down THEN it stops silently, both leaves gone, hung again it runs again; the red skull's door at the neck
//     AFTER: locked without the skull, open with it, it stays open; BLUE; the post AFTER; out by the corridor AFTER, the
//     yellow door, DN, BLUE in the brass frame AFTER; the old words never said (since 2026-12-03, PLAN.md "MAP25: the
//     machine is the way AFTER, in one step")
//  11 the tour's theatre views alone (from THEATRE_V on; tools/smoke_MAP25_11.cfg)
//  13 a door shut THEN keeps Doom out NOW (2026-12-02, ShutDoorHolds: U1's monsters at W3's stair, FW3 and DU1 shut THEN)
//  14 the neck: views (since 2026-12-05 NOW the red skull's door shut, in the stores' red door's look, its lock to
//     Entryway: from Vadim's spot, Entryway's green corridor, nearer, the stores' red door beside it, from the stub; a
//     walk stopped, USE without the skull and with it; open: the yellow door, far and near, in the stub, the machine
//     hall's doorway walled; the night room NOW, DN open and shut THEN; not moved by the machine running; AFTER the red
//     skull's Doom door from the passage shut, then open, and from Entryway's side; smoke_MAP25_14.cfg)
//  15..19 the second half AFTER (half25.zs); 20 AFTER's music, the wind and the machine's hum (half25.zs SoundAfter)
//  21 more of Entryway NOW and AFTER (build/ajar-classic.pk3; PLAN.md, "MAP25: more of Entryway NOW and AFTER (built
//     2026-12-11)"): at each time, the throat walked both ways along its east wall (the closet's west wall behind it),
//     USE there does nothing; from the green corridor down id's corridor into the rock hall, the hall's wall where the
//     exit corridor's mouth was (since 2026-12-11) walked at and used: it holds, nothing happens, the level goes on, the
//     east alcove's door, the closet's lift ridden up, its door, the closet,
//     its switch (the terrace's alcove opens), down off the lift, the terrace and back, up to the green corridor
//  22 its views (smoke_MAP25_22.cfg shoots every 70 tics)
//  23 the machine hall's test frame (tools/stand21.py; StandTest, ledger25.zs): THEN empty: what it says to empty hands,
//     to RED and to the clocked door, none of them hung; none NOW; the night keys' box under its lid, silent; the
//     goods lift's doorway in the corridor's stretch, sealed (MAP28's words); the clocked door's leaf in the machine clear
//     of its wings (leaf.zs); its views, and its wreck's AFTER, walked over
//     (smoke_MAP25_23.cfg shoots every 35 tics)
// The machine hall (ledger25.zs, tools/map_opendoor_machine.py): its frame 170 THEN, its other leaf AFTER in 210; MODE=1
// makes the trip (5b, after step 5: AjarTheatreTrip.Trip), fetches the machine's first key from the stores' closet NOW
// (5c), then the experiment (step E, Experiment: both keys into the desk at one USE), then through the machine AFTER,
// BLUE from the hall AFTER (6) and the way out AFTER (7: half25.zs); its views at the end of the tour (MachineViews,
// after the theatre's).

class OpenDoorTest : EventHandler
{
	const OFF = 6144;
	const WALKKEY = 0x1900;
	const RUNKEY = 0x3200;          // forward at a run, and a strafe at a run (MODE=9's scripted runs, theatre25.zs)
	const SIDEKEY = 0x2800;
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
	int fwd, strafe;
	uint btn;
	Vector2 walkGoal;
	bool walking;
	void Keys(int f = 0, uint b = 0, int s = 0) { fwd = f; btn = b; strafe = s; }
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
		if (!(fwd || btn || strafe)) return;
		pp.player.cmd.forwardmove = fwd;
		pp.player.cmd.sidemove = strafe;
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
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && a != spy) { if (still) a.Deactivate(null); else a.Activate(null); a.bSolid = !still; }
	}

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		th = AjarThenHandler.Get();
		lk = AjarLeakHandler.Get();
		if (!th || !th.ready || !lk || !lk.ready) return;
		if (AjarFoughtWalk.On()) { FoughtTick(PlayerPawn(mo)); return; }       // MODE=68, the fought walk (fought25.zs): the monsters in, no god mode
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
				if ((!lk.fdCause[k] || lk.fdA[k] <= 0 || lk.fdB[k] <= 0) && !FdAfter(k))
					Info(String.Format("fire door %d: cause %d regions %d %d", k, lk.fdCause[k] ? lk.fdCause[k].tid : -1, lk.fdA[k], lk.fdB[k]));
		if (tic % 35 == 2 && mode != 17) StillAll(true);
		cur = 3;
		if (mode == 1) WayThrough(mo);
		else if (mode == 2) Law(mo);
		else if (mode == 3) Cannot(mo);
		else if (mode == 4) Seam(mo);
		else if (mode == 5 || mode == 11) Views(mo);
		else if (mode == 6) DoomMusic(mo);
		else if (mode == 7) SaveLoad(mo);
		else if (mode == 8) FireDoorsShown(mo);
		else if (mode == 9) AjarTheatreTrip.Run(self, mo);
		else if (mode == 12) AjarTheatreTrip.GateViews(self, mo);      // the arrivals gate's look board (theatre25.zs)
		else if (mode == 41) AjarTheatreTrip.Store(self, mo);          // PINK's store THEN (theatre25.zs)
		else if (mode == 10) LedgerTest(mo);
		else if (mode == 13) ShutDoorHolds(mo);                         // a door shut THEN keeps Doom out NOW (below)
		else if (mode == 14) NeckViews(mo);                              // the neck's red skull's door NOW, the yellow door; AFTER (ledger25.zs)
		else if (mode == 15) LawAfter(mo);                               // the second half AFTER (half25.zs)
		else if (mode == 16) CannotAfter(mo);
		else if (mode == 17) Horde(mo);
		else if (mode == 18) ReturnAfter(mo);
		else if (mode == 19) AfterViewsAlone(mo);
		else if (mode == 20) SoundAfter(mo);                             // AFTER's music, the wind, the hum (half25.zs)
		else if (mode == 30) BoardViews(mo);                             // MAP25's AFTER look board (after25look.zs)
		else if (mode == 21) EntrywayMore(mo);                           // more of Entryway NOW and AFTER (below)
		else if (mode == 22) EntrywayViews(mo);                          // ... its views (smoke_MAP25_22.cfg shoots)
		else if (mode == 23) StandTest(mo);                              // the hall's empty test frame THEN, its wreck AFTER (ledger25.zs)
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
				for (int j = 0; j < lk.leaf.Size(); j++) if (lk.leafKind[j] == 0 && lk.leafOf[j] == k && !lk.leafAfter[j]) return lk.leaf[j];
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
	int leakTics;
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
	void BackNow(Actor mo) { Into(mo, OFF - 1552, -7408, 270); }
	void ToThen(Actor mo) { Into(mo, -1552, -7408, 270); }

	// === MODE=1: the way through ================================================================================
	void WayThrough(Actor mo)
	{
		if (At())
		{
			Check("startTaken", !Taken(HALL) && !Taken(LODGE) && !Taken(E1) && Taken(RA) && Taken(RH) && Taken(W3) && Taken(NIGHT) && Taken(SRC), Taking());
			Check("startBrassCovered", CZ(480, 2144) <= 56.5, String.Format("cover %.1f", CZ(480, 2144)));
			Check("startW3Pit", FZ(-96, -3730) == -16, String.Format("step %.1f", FZ(-96, -3730)));
			Check("startD1ShutThen", Setting(61) == 0 && Setting(62) == 1 && Setting(69) == 1);
			// 1. the clocked door into the hall's frame 101
			clocked.Used(mo);
			Pose(mo, -1552, -7408, 270);
			PressUse(mo);
		}
		if (At()) { Check("s1ClockedIn101", clocked.frame == F(101) && shadow.frame == F(121), Said()); ToThen(mo); }
		if (End(30)) { Keys(); Check("s1IntoThen", InThen(mo), Where(mo)); Pose(mo, OFF - 1200, -6708, 90); PressUse(mo); }
		if (End(80)) { Info(String.Format("D1 THEN opened: leaf %.0f, setting %d", CZ(OFF - 1200, -6664), Setting(61))); WalkTo(OFF - 1200, -6448); }
		if (End(220))            // through; D1 shuts itself behind (its closer: puzzle25.SHUT)
		{
			Check("s1D1ShutItself", Setting(61) == 0 && !Taken(HALL) && Near(CZ(OFF - 1200, -6664), 0), Taking() .. String.Format(" leaf %.0f", CZ(OFF - 1200, -6664)));
			bool open = true;
			for (int tid = 62; tid <= 69; tid++) if (Setting(tid) != 1) open = false;
			Check("s1CorridorOpenThen", open && InThen(mo) && RegionAt(mo) == 0, Where(mo));
			Pose(mo, OFF - 96, 300, 90);
			Check("s1FarEndThen", InThen(mo) && FloorAt(mo.pos.xy) == 0, Where(mo));
			BackNow(mo);
		}
		// 2. NOW: D1 by USE, A, FW1 open: the blue card in W1
		if (End(30)) { Keys(); Check("s1BackNow", !InThen(mo), Where(mo)); Pose(mo, -1200, -6708, 90); PressUse(mo); }
		if (End(50)) WalkTo(-1200, -6448);
		if (End(70)) { Check("s2ThroughD1", RegionAt(mo) == RA, Where(mo)); Pose(mo, -1744, -6080, 180); WalkTo(-1864, -6080); }
		if (End(40)) Check("s2BlueCard", HasKey(mo, "BlueCard"), Where(mo));
		// 3. E2's Doom door (the blue card), the strongroom, RED
		if (At()) { Pose(mo, -592, -4968, 270); PressUse(mo); }
		if (End(50)) WalkTo(-592, -5100);
		if (End(60))
		{
			Check("s3InStrongroom", mo.pos.y < -5024 && RegionAt(mo) == E2, Where(mo));
			red.Used(mo);
		}
		if (At()) Check("s3CarryingRed", h.carried == red, Said());
		// 4. THEN FW3 and DU1 shut; NOW up W3's stair, DU1 by USE, the yellow card in U3
		if (At()) ToThen(mo);
		if (End(30)) { Keys(); Check("s4ThenWithRed", InThen(mo) && h.carried == red, Where(mo)); Pose(mo, OFF + 352, -4240, 90); PressUse(mo); }
		if (End(80)) { Check("s4FW3Shut", Setting(73) == 0, String.Format("FW3 %d", Setting(73))); Pose(mo, OFF - 96, -3520, 90); PressUse(mo); }
		if (End(80)) { Check("s4DU1Shut", Setting(81) == 0, String.Format("DU1 %d", Setting(81))); BackNow(mo); }
		if (End(100))
		{
			Keys();
			Check("s4W3Untaken", !Taken(W3) && Taken(U3) && Taken(U1), Taking());
			Check("s4StairWhole", FZ(-96, -3730) == 208 && FZ(-96, -4112) == 16, String.Format("steps %.1f %.1f", FZ(-96, -4112), FZ(-96, -3730)));
			Pose(mo, -96, -4176, 90);
			WalkTo(-96, -3540);
		}
		if (End(200)) { Check("s4UpTheStair", mo.pos.z == 256, Where(mo)); Pose(mo, -96, -3516, 90); PressUse(mo); }
		if (End(50)) WalkTo(-96, -3420);
		if (End(70)) { Check("s4InU1", RegionAt(mo) == U1, Where(mo)); Pose(mo, -96, -2160, 90); WalkTo(-96, -2040); }
		if (End(50)) Check("s4YellowCard", HasKey(mo, "YellowCard"), Where(mo));
		// 5. down the north stair; RED hung THEN in E1's 115 (135); NOW from H through RED's far side: the red skull
		if (At()) { Pose(mo, -96, -1556, 90); PressUse(mo); }
		if (End(50)) WalkTo(-96, -1440);
		if (End(60)) WalkTo(-96, -1060);
		if (End(120)) WalkTo(300, -1060);
		if (End(100)) { Check("s5DownTheNorthStair", RegionAt(mo) == NS && mo.pos.z == 0, Where(mo)); ToThen(mo); }
		if (End(30)) { Keys(); Pose(mo, OFF - 448, -6016, 0); PressUse(mo); }
		if (End(80)) { Check("s5RedHungThenInE1", red.frame == F(135), Said()); BackNow(mo); }
		if (End(100))
		{
			Keys();
			AjarDoor old = F(115).door;
			Check("s5OldRedNow", old && old.IsOld() && old.oldOf == red, Said());
			Check("s5E1Taken", Taken(E1), Taking());
			Into(mo, -64, -368, 0);
		}
		if (End(30)) { Keys(); Check("s5InE1", RegionAt(mo) == E1 && !InThen(mo), Where(mo)); WalkTo(-704, -5948); }
		if (End(100)) { Check("s5RedSkull", HasKey(mo, "RedSkull"), Where(mo)); Into(mo, -464, -6016, 0); }
		if (End(30)) { Keys(); Check("s5BackInH", RegionAt(mo) == RH, Where(mo)); }
		// 5b. the trip to the theatre THEN, hands empty (theatre25.zs AjarTheatreTrip.Trip, MODE=9's). Before it the
		// machine hall's doors THEN stand open and the shutter is down over the machine's frame; after it the
		// machine's second key is in hand
		if (At()) ToThen(mo);
		if (End(30)) { Keys(); Check("s5bDoorsThenOpen", GateOpen() && ShutterDown() && InThen(mo), String.Format("the doors THEN %.0f; ", CZ(OFF + 424, DOOR_Y)) .. MachineState()); }
		AjarTheatreTrip.Trip(self, mo, false);
		if (At()) Check("s5bSecondKey", AjarTheatre.YellowHung() && mo.FindInventory("AjarHallKey") && InThen(mo) && !h.carried, Where(mo));
		// 5c. NOW the stores' closet behind its Doom door (the red skull): the machine's first key, Doom's (there while
		// the stores are taken; PLAN.md "MAP25: the machine's first key behind the stores' red door (2026-12-02)"); back
		// THEN with both keys
		if (At()) BackNow(mo);
		if (End(30)) { Keys(); Check("s5cStoresTaken", !InThen(mo) && Taken(ST) && FirstKeyThere(), FirstKeyState() .. " " .. Taking()); Pose(mo, 652, -150, 90); PressUse(mo); }
		if (End(40)) { Check("s5cClosetOpens", CZ(652, -92) >= 60, String.Format("leaf %.0f", CZ(652, -92))); WalkTo(652, 190); }
		if (End(90)) { Check("s5cFirstKey", mo.FindInventory("AjarFirstKey") && mo.FindInventory("AjarHallKey") && !FirstKeyThing() && AjarStatusBar.KeyIcons(mo) == "AJKIF AJKIH ", Where(mo) .. " keys " .. AjarStatusBar.KeyIcons(mo)); ToThen(mo); }
		if (End(30)) { Keys(); Check("s5cBackThen", InThen(mo), Where(mo)); }
		// E. the experiment (ledger25.zs): the clocked door from 121 THEN to the machine, the desk's keys, the shutter
		// up, hung in 170: it runs, its other leaf AFTER in 210; through it the machine hall AFTER, quiet; the leaf AFTER
		// not taken down; down THEN it stops, hung again it runs (until 2026-12-03 through it NOW, the last fight)
		Experiment(mo);
		// 6 and 7 AFTER (since 2026-12-03; until then BLUE in the post NOW and the brass frame NOW): half25.zs
		AfterHalf(mo);
	}

	// === MODE=2: the law ========================================================================================
	void Law(Actor mo)
	{
		// each fire door of the way: shut THEN, a Doom door NOW, its region cut off; open THEN, standing open NOW
		if (At()) { Check("lawStart", !Taken(HALL) && Taken(RA) && LeafUse(61) && !LeafOpen(61), Taking()); Door(62, 0); }
		if (End(150)) { Check("lawD2ShutACutOff", !Taken(RA) && !Taken(W1) && Taken(RB) && LeafUse(62) && !LeafOpen(62), Taking()); Door(62, 1); }
		if (End(150)) { Check("lawD2Open", Taken(RA) && Taken(W1) && LeafOpen(62) && !LeafUse(62), Taking()); Door(73, 0); }
		if (End(150)) Check("lawFW3ShutW3StillTaken", !Taken(HALL) && Taken(W3) && Taken(U1) && LeafUse(73) && !LeafOpen(73), Taking());
		// W3 by the floor above (DU1 open): taken, its stair a pit
		if (At()) Check("lawW3PitByTheFloorAbove", FZ(-96, -3730) == -16, String.Format("step %.1f", FZ(-96, -3730)));
		if (At()) Door(81, 0);
		if (End(150)) Check("lawW3UntakenStairWhole", !Taken(W3) && Taken(U1) && FZ(-96, -3730) == 208 && LeafUse(81), Taking() .. String.Format(" step %.1f", FZ(-96, -3730)));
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
		if (At()) { green.Used(mo); Pose(mo, OFF - 2080, -6080, 180); PressUse(mo); }
		if (End(150)) { Check("lawGreenCarriesHome", green.frame == F(127) && Taken(HALL), Said() .. " " .. Taking()); PressUse(mo); }
		if (End(150)) Check("lawGreenDownHallUntaken", h.carried == green && !Taken(HALL), Said() .. " " .. Taking());
		if (At()) { Pose(mo, -1200, -7248, 90); h.DropDoor(h.carried, mo); h.carried = null; }
		// RED delivers the leak to E1: hung THEN in 116 (136); down again, E1 untaken
		if (At()) { red.Used(mo); Pose(mo, OFF - 736, -6256, 270); PressUse(mo); }
		if (End(150)) { Check("lawRedDeliversE1", red.frame == F(136) && Taken(E1), Said() .. " " .. Taking()); PressUse(mo); }
		if (End(150)) Check("lawRedDownE1Untaken", h.carried == red && !Taken(E1), Said() .. " " .. Taking());
		if (At()) { Pose(mo, -1200, -7248, 90); h.DropDoor(h.carried, mo); h.carried = null; }
		// D1 has a closer (puzzle25.SHUT; PLAN.md "MAP25: RED is needed: D1 shuts itself"): GREEN hung THEN in E1's
		// 115 (135), then D1 opened THEN by USE from the hall: it stands open a while and shuts itself, its cause
		// never set; neither the hall nor E1 is taken meanwhile or after (counted every tic). Then GREEN in 116 (136)
		if (At()) { green.Used(mo); Pose(mo, OFF - 448, -6016, 0); PressUse(mo); }
		if (End(100))
		{
			Check("lawGreenThenIn115", green.frame == F(135) && !Taken(HALL) && !Taken(E1), Said() .. " " .. Taking());
			leakTics = 0;
			Pose(mo, OFF - 1200, -6708, 90);
			PressUse(mo);
		}
		if (Seg(100))
		{
			if (Taken(HALL) || Taken(E1) || Setting(61) != 0) leakTics++;
			if (tt == 99) Check("lawD1OpenThen", CZ(OFF - 1200, -6664) > 150 && LeafUse(61) && !LeafOpen(61), String.Format("leaf THEN %.0f, NOW %.0f", CZ(OFF - 1200, -6664), CZ(-1200, -6664)));
		}
		if (Seg(250))
		{
			if (Taken(HALL) || Taken(E1) || Setting(61) != 0) leakTics++;
			if (tt == 249)
			{
				Check("lawD1ShutItself", Near(CZ(OFF - 1200, -6664), 0) && Setting(61) == 0 && leakTics == 0 && !Taken(HALL) && !Taken(E1),
					String.Format("leaf THEN %.0f, setting %d, %d tics the hall or E1 taken; ", CZ(OFF - 1200, -6664), Setting(61), leakTics) .. Taking());
				Pose(mo, OFF - 448, -6016, 0);
				PressUse(mo);
			}
		}
		if (End(100)) { Pose(mo, OFF - 736, -6256, 270); PressUse(mo); }
		if (End(100)) { Check("lawGreenThenIn116", green.frame == F(136) && !Taken(HALL) && !Taken(E1), Said() .. " " .. Taking()); PressUse(mo); }
		if (End(100)) { Pose(mo, -1200, -7248, 90); h.DropDoor(h.carried, mo); h.carried = null; }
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
		if (At()) { Check("noUpW3Taken", Taken(W3) && FZ(-96, -3730) == -16); Pose(mo, -96, -4160, 90); Keys(WALKKEY); }
		if (End(140)) { Keys(); Check("noUpThePit", mo.pos.z < 100 && mo.pos.y < -3616, Where(mo)); Pose(mo, 100, -3680, 180); Keys(WALKKEY); }
		if (End(100)) { Keys(); Check("noUpFromTheRoomSide", mo.pos.z < 100, Where(mo)); }
		// the north stair's missing flight: a run at its landing (128 up) from the room, along the flight and slant
		if (At()) { Pose(mo, 200, -1056, 180); Keys(WALKKEY); }
		if (End(140)) { Keys(); Check("noUpTheMissingFlight", mo.pos.z < 100, Where(mo)); Pose(mo, 260, -1110, 165); Keys(WALKKEY); }
		if (End(100)) { Keys(); Check("noUpToTheLanding", mo.pos.z < 100, Where(mo)); }
		// E1 is never Doom's without a door left hanging: every fire door open (but D1, which cannot be: its closer), then every one shut
		if (At()) { for (int tid = 62; tid <= 88; tid++) if (Cause(tid) && tid != 69) Door(tid, 1); }
		if (End(150)) { Check("e1NotWithAllOpen", !Taken(E1) && !Taken(HALL) && Taken(U1), Taking()); for (int tid = 61; tid <= 88; tid++) if (Cause(tid) && tid != 69) Door(tid, 0); }
		if (End(150)) Check("e1NotWithAllShut", !Taken(E1) && !Taken(RA) && Taken(RH), Taking());
		// a Doom door whose room is not taken shows nothing: E2's alcove shut to the wall
		if (At()) Check("doomDoorNoPlateUntaken", !Taken(E2) && CZ(-592, -4992) <= 0.5, String.Format("alcove %.1f", CZ(-592, -4992)));
		if (At()) { for (int tid = 61; tid <= 88; tid++) if (Cause(tid) && tid != 69) Door(tid, FireStart(tid)); }
		if (End(150)) Check("doomDoorShowsTaken", Taken(E2) && CZ(-592, -4992) >= 71.5, String.Format("alcove %.1f", CZ(-592, -4992)));
		// BLUE at the brass frame NOW (DN open THEN, the room taken): since 2026-12-03 no frame there, it takes nothing
		// (until then "blueRefusedCovered": the frame covered)
		if (At()) { blue.Used(mo); Pose(mo, 424, 2144, 0); PressUse(mo); }
		if (At()) Check("blueNoBrassFrameNow", Taken(NIGHT) && h.carried == blue && !blue.frame && !F(117), Said());
		// the court (map_opendoor.court): never entered. Walks at its windows: from E west, and slant; from the
		// gallery east; from D north
		if (At()) { Pose(mo, 1200, -3360, 180); Keys(WALKKEY); }
		if (End(70)) { Keys(); Check("courtNotFromE", mo.pos.x > 1136 && RegionAt(mo) == RE, Where(mo)); Pose(mo, 1220, -3420, 160); Keys(WALKKEY); }
		if (End(70)) { Keys(); Check("courtNotFromESlant", mo.pos.x > 1136 && RegionAt(mo) == RE, Where(mo)); Pose(mo, -96, -2658, 0); Keys(WALKKEY); }
		if (End(70)) { Keys(); Check("courtNotFromTheGallery", mo.pos.x < -32 && mo.pos.z == 256, Where(mo)); Pose(mo, 888, -4272, 90); Keys(WALKKEY); }
		if (End(70)) { Keys(); Check("courtNotFromD", mo.pos.y < -4208 && RegionAt(mo) == RD, Where(mo)); }
		// a monster in a taken corridor does not see or hit the player across the court: D's window and G's face
		// each other at x 824..952, 3200 apart. First, as a control, the monster in G with the player: it sees and
		// hits; then in D, facing the player in G: no sight, its bullets and its fireball stop at the glass, and
		// hunting for five seconds it does him no harm (god mode and notarget off meanwhile)
		if (At())
		{
			spy = Actor.Spawn("ChaingunGuy", (944, -912, 0));     // (east of G's tenants: the last at x 816)
			spy.angle = 0;
			Pose(mo, 1040, -912, 180);
			mo.player.cheats &= ~(CF_GODMODE | CF_NOTARGET);
			mo.health = 100; mo.player.health = 100;
		}
		if (At())
		{
			FLineTraceData tg;                                     // the control: its shot meets the player
			spy.LineTrace(0, 8192, 0, 0, spy.height / 2 + 8, 0, 0, tg);
			controlHit = tg.HitType == TRACE_HitActor && tg.HitActor == mo;
			Check("spySeesInG", spy.CheckSight(mo));
			spy.LineAttack(0, 8192, 0, 20, 'Hitscan', "BulletPuff");
		}
		if (At()) { Check("spyHitsInG", controlHit, String.Format("health %d (god %d)", mo.health, mo.player.cheats & CF_GODMODE)); mo.health = 100; mo.player.health = 100; }
		if (At()) { spy.SetOrigin((888, -4272, 0), false); spy.angle = 90; Pose(mo, 888, -912, 270); }
		if (At())
		{
			FLineTraceData tr;                                     // through D's tenants: where its shot stops
			spy.LineTrace(90, 8192, 0, TRF_THRUACTORS, spy.height / 2 + 8, 0, 0, tr);
			glassAt = tr.HitType == TRACE_HitWall && tr.HitLine && (tr.HitLine.flags & Line.ML_BLOCKHITSCAN) ? tr.HitLocation.y : 0;
			Check("spyBlindAcrossTheCourt", !spy.CheckSight(mo) && Taken(RD) && Taken(RG), Taking());
			spy.LineAttack(90, 8192, 0, 20, 'Hitscan', "BulletPuff");
			spy.SpawnMissile(mo, "DoomImpBall");
		}
		if (At()) Check("spyBulletStopsAtTheGlass", mo.health == 100 && glassAt > -4216 && glassAt < -4184, String.Format("health %d; the trace stops at y %.0f", mo.health, glassAt));
		if (End(140)) Check("spyFireballStopsAtTheGlass", mo.health == 100, String.Format("health %d", mo.health));
		if (At()) { spy.Activate(null); spy.bSolid = true; spy.target = mo; spy.SetState(spy.SeeState); }
		if (End(175))
		{
			Check("spyHuntsInVain", mo.health == 100 && !spy.CheckSight(mo) && spy.pos.y < -4000, String.Format("health %d; spy (%.0f,%.0f)", mo.health, spy.pos.x, spy.pos.y));
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			spy.Destroy();
		}
		// nobody is shut in the stub of the passage NOW (2026-12-05, PLAN.md "MAP25: the red skull's door at the neck is
		// shut NOW, its lock to Entryway"): BLUE in hand (from the night room, above), no key, from behind the yellow door
		// (USE: it opens with no key from that side) south into the stub, the neck's door still shut as at the start; USE at
		// its face to the stub with no key: it opens; on south into Entryway's green corridor (or the stand-in)
		if (At()) { TakeKeys(mo); Pose(mo, 352, 1900, 270); PressUse(mo); }
		if (End(50)) WalkTo(352, 1760);
		if (End(60)) { Check("neckStubFromBehindTheYellowDoor", mo.pos.y > 1728 && mo.pos.y < 1856 && !InThen(mo) && NeckDoorShutNow() && NoKeys(mo), Where(mo) .. " " .. NeckDoorNow()); Pose(mo, NECK_X, 1760, 270); PressUse(mo); }
		if (End(40)) { Check("neckDoorOpensFromThePassageNoKey", NeckDoorOpenNow() && NoKeys(mo), NeckDoorNow()); WalkTo(NECK_X, 1600); }
		if (End(60)) Check("neckNotShutInTheStub", mo.pos.y < 1664 && !InThen(mo), Where(mo));
	}
	Actor spy;
	double glassAt;
	bool controlHit;
	int FireStart(int tid) { return tid == 61 ? 0 : 1; }

	// === MODE=4: the seam and Entryway ==========================================================================
	void Seam(Actor mo)
	{
		bool classic = AjarClassic.PieceAt((-96, 800)) == 1;
		if (At()) { Check("classicLoaded", classic, "(MODE=4 needs build/ajar-classic.pk3)"); Pose(mo, -96, 600, 90); WalkTo(-96, 780); }
		if (End(60)) { Check("seamIntoEntryway", AjarClassic.PieceAt(mo.pos.xy) == 1 && mo.pos.y > 704, Where(mo) .. String.Format(" piece %d", AjarClassic.PieceAt(mo.pos.xy))); WalkTo(-96, 900); }
		// the ledge behind Entryway's start (its face y 832, x -192..64, 48 over the hall) is a lift (classic.py,
		// Piece.lift): off it into the hall, no way back up on foot; USE at the face, ride up, back into the throat
		if (End(50)) { Check("ledgeDroppedIntoTheHall", mo.pos.y > 840 && abs(mo.pos.z - 8) < 0.5 && FZ(-96, 780) == 56, Where(mo)); Pose(mo, -96, 900, 270); Keys(WALKKEY); }
		if (End(50)) { Keys(); Check("ledgeNoWayUpOnFoot", mo.pos.y > 840 && abs(mo.pos.z - 8) < 0.5, Where(mo)); PressUse(mo); }
		if (End(30)) { Check("ledgeLiftDown", FZ(-96, 780) == 8, String.Format("ledge %.1f", FZ(-96, 780))); WalkTo(-96, 770); }
		if (End(150)) { Check("ledgeLiftRodeUp", FZ(-96, 780) == 56 && abs(mo.pos.z - 56) < 0.5 && mo.pos.y < 832, Where(mo)); WalkTo(-96, 640); }
		if (End(60)) Check("ledgeBackIntoTheThroat", mo.pos.y < 704 && abs(mo.pos.z - 56) < 0.5 && AjarClassic.PieceAt(mo.pos.xy) == 0, Where(mo));
		// USE anywhere along the face: at its east end and at its west end, from the hall's floor
		if (At()) { Pose(mo, 40, 850, 270); PressUse(mo); }
		if (End(30)) Check("ledgeLiftByItsEastEnd", abs(mo.pos.z - 8) < 0.5 && FZ(-96, 780) == 8, Where(mo) .. String.Format(" ledge %.1f", FZ(-96, 780)));
		if (End(150)) { Pose(mo, -176, 850, 270); PressUse(mo); }
		if (End(30)) Check("ledgeLiftByItsWestEnd", abs(mo.pos.z - 8) < 0.5 && FZ(-96, 780) == 8, Where(mo) .. String.Format(" ledge %.1f", FZ(-96, 780)));
		if (End(150)) { Check("ledgeLiftUpAgain", FZ(-96, 780) == 56, String.Format("ledge %.1f", FZ(-96, 780))); Pose(mo, -96, 780, 90); WalkTo(-96, 1000); }
		if (End(90)) WalkTo(-64, 1300);
		if (End(120)) WalkTo(-64, 1600);
		if (End(90)) WalkTo(352, 1600);
		if (End(140)) WalkTo(352, 1760);
		// Entryway's green corridor runs on through its north wall (line 302, sewn to the neck since 2026-12-05: PLAN.md,
		// "MAP25: the yellow door NOW, the cloakroom's backpack, AFTER one storey and its frames old") into the stub of the
		// passage, Ajar's; the yellow door at its end. The neck's red skull's Doom door (since 2026-12-05 shut NOW, its
		// lock to Entryway, its alcove behind line 302) stops the walk; the red skull given, USE: it opens (the skull
		// taken away again)
		if (End(60)) { Check("seamNeckDoorStopsTheWalk", mo.pos.y > 1670 && mo.pos.y < 1696 && NeckDoorShutNow(), Where(mo) .. " " .. NeckDoorNow()); walking = false; Keys(); mo.GiveInventory("RedSkull", 1); PressUse(mo); }
		if (End(40)) { mo.TakeInventory("RedSkull", 1); WalkTo(352, 1760); }
		if (End(60)) { Check("seamThroughTheNeckIntoThePassage", AjarClassic.PieceAt(mo.pos.xy) == 0 && mo.pos.y > 1728 && !InThen(mo), Where(mo) .. String.Format(" piece %d", AjarClassic.PieceAt(mo.pos.xy))); Pose(mo, 352, 1820, 90); PressUse(mo); }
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

	// === MODE=21: more of Entryway NOW and AFTER (PLAN.md, "MAP25: more of Entryway NOW and AFTER (built 2026-12-11)")
	// id's MAP01 at (0, 0) NOW and (-6144, 0) AFTER: the green corridor (52), id's corridor down to the rock hall (1, 18),
	// the hall's north wall where the exit corridor's mouth was (line 132, (960, 960)-(1024, 960); the exit corridor, its
	// door and room, 32, 34, 35, 36, 37, left out since 2026-12-11: PLAN.md, "MAP25: id's exit room taken out"), the east
	// alcove (28) behind its door (29), the closet's lift (21, by its face on the hall's west wall), its door (22), the closet (8;
	// its switch, line 3, on its west wall at x -64, back to back with the throat's east wall, opens 31), the terrace's
	// alcove (31, 30, 26) and the terrace (24) under the sky. Secrets: 8 and 28 NOW, not AFTER.
	const EM_AX = -6144;
	Array<double> emQx, emQy;
	int emSecrets;
	double emY;
	void EmQ(double x, double y) { emQx.Push(x); emQy.Push(y); }
	void EmPose(Actor mo, double x, double y, double ang) { emQx.Clear(); emQy.Clear(); Pose(mo, x, y, ang); }
	void EmGo() { emQx.Clear(); emQy.Clear(); walking = false; Keys(); }       // (a new route: what is left of the last one goes)
	void EmPump()
	{
		if (walking || !emQx.Size()) return;
		WalkTo(emQx[0], emQy[0]);
		emQx.Delete(0);
		emQy.Delete(0);
	}
	bool EmIn(Actor mo, double dx, double x1, double y1, double x2, double y2, double z)
	{
		return mo.pos.x > x1 + dx && mo.pos.x < x2 + dx && mo.pos.y > y1 && mo.pos.y < y2 && abs(mo.pos.z - z) < 0.5;
	}
	int EmExitThings(double dx)            // things standing where the exit corridor and room were
	{
		int c = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.pos.x > 880 + dx && a.pos.x < 1104 + dx && a.pos.y > 961 && a.pos.y < 1232) c++;
		return c;
	}
	string EmWhere(Actor mo) { return Where(mo) .. String.Format(" piece %d secrets %d/%d", AjarClassic.PieceAt(mo.pos.xy), level.found_secrets, level.total_secrets); }
	Line EmLineAt(double x, double y)
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (((l.v1.p + l.v2.p) / 2 - (x, y)).Length() < 1) return l;
		}
		return null;
	}
	void EntrywayMore(Actor mo)
	{
		EmPump();
		if (At())
		{
			bool classic = AjarClassic.PieceAt((-96, 800)) == 1 && AjarClassic.PieceAt((-96 + EM_AX, 800)) == 2;
			Check("emClassicLoaded", classic, "(MODE=21 needs build/ajar-classic.pk3)");
			Info(String.Format("MAP25 secrets %d, monsters %d, items %d; skill %d", level.total_secrets, level.total_monsters, level.total_items, CVar.GetCVar("skill").GetInt()));
			for (int k = 0; k < 2; k++)
			{
				double dx = k ? EM_AX : 0;
				string n = k ? "emA" : "em";
				// id's exit corridor, its door, the EXIT sign, the room and its switch are not in the level; nor is what lay there
				bool gone = !EmLineAt(992 + dx, 1216) && !EmLineAt(992 + dx, 1048) && !EmLineAt(992 + dx, 1024) && !EmLineAt(992 + dx, 1036) && !EmLineAt(992 + dx, 1056);
				Check(n .. "ExitRoomGone", gone && EmExitThings(dx) == 0, String.Format("things %d", EmExitThings(dx)));
				// the mouth (line 132) a wall of the hall's: one-sided, no special, no id; the wall before it (128) and after it
				// (136) wear the same texture, its offset run on from 128's, and the hall's light on both sides of it alike
				Line m = EmLineAt(992 + dx, 960), b = EmLineAt(704 + dx, 960), a = EmLineAt(1088 + dx, 928);
				bool wall = m && b && a && !m.backsector && !m.special && !m.CountIDs() && m.frontsector == b.frontsector && m.frontsector == a.frontsector
					&& m.sidedef[0].GetTexture(Side.mid) == b.sidedef[0].GetTexture(Side.mid) && m.sidedef[0].GetTexture(Side.mid) == a.sidedef[0].GetTexture(Side.mid)
					&& int(b.sidedef[0].GetTextureXOffset(Side.mid) + (b.v2.p - b.v1.p).Length() + 0.5) % 256 == int(m.sidedef[0].GetTextureXOffset(Side.mid))
					&& m.sidedef[0].GetTextureYOffset(Side.mid) == b.sidedef[0].GetTextureYOffset(Side.mid)
					&& (m.flags & (Line.ML_DONTPEGTOP | Line.ML_DONTPEGBOTTOM)) == (b.flags & (Line.ML_DONTPEGTOP | Line.ML_DONTPEGBOTTOM));
				Check(n .. "MouthIsTheHallsWall", wall && Light(992 + dx, 950) == Light(704 + dx, 950) && Light(992 + dx, 950) == Light(992 + dx, 704 + 100),
					m && b ? String.Format("%s %s offsets %.0f %.0f, light %d %d", TexMan.GetName(m.sidedef[0].GetTexture(Side.mid)), TexMan.GetName(b.sidedef[0].GetTexture(Side.mid)),
						m.sidedef[0].GetTextureXOffset(Side.mid), b.sidedef[0].GetTextureXOffset(Side.mid), Light(992 + dx, 950), Light(704 + dx, 950)) : "no line");
			}
		}
		EmWalk(mo, 0, "em");
		EmWalk(mo, EM_AX, "emA");
		EmHall(mo);
		if (At()) Done();
	}
	// MAP26's hatch and niche in the hall AFTER (tools/entry26.py, hall25 and niche25): there, shut, only to be seen; none NOW.
	// The hole x 52..205.6, y 1072..1136 (the leaf's middle (128, 1104)), its rim 4 wide; the niche's middle (213, 1242)
	Actor EmMega(double dx)
	{
		let it = ThinkerIterator.Create("AjarSideShelfMegaSeen");
		Actor a, r;
		while (a = Actor(it.Next())) if ((a.pos.xy - (203 + dx, 1262)).Length() < 1) r = a;
		return r;
	}
	string EmHallState()
	{
		return String.Format("floors %.1f %.1f %.1f, secrets %d/%d, items %d/%d", FZ(128 + EM_AX, 1104), FZ(50 + EM_AX, 1104), FZ(30 + EM_AX, 1104),
			level.found_secrets, level.total_secrets, level.found_items, level.total_items);
	}
	string emHall0;
	int emOver;              // tics with his middle over the leaf
	double emLow;            // the lowest he or the floor under him was meanwhile
	void EmHall(Actor mo)
	{
		if (At())
		{
			Sector leaf = SectorAt(128 + EM_AX, 1104), rim = SectorAt(50 + EM_AX, 1104), hall = SectorAt(30 + EM_AX, 1104), nh = SectorAt(213 + EM_AX, 1242);
			Check("emAHatchInItsRim", leaf != rim && rim != hall && TexMan.GetName(leaf.GetTexture(Sector.floor)) ~== "AJSFHTCH" && TexMan.GetName(rim.GetTexture(Sector.floor)) ~== "AJTRIMF"
				&& FZ(128 + EM_AX, 1104) == 8 && FZ(50 + EM_AX, 1104) == 8 && FZ(30 + EM_AX, 1104) == 8 && leaf.lightlevel == hall.lightlevel && rim.lightlevel == hall.lightlevel, EmHallState());
			int edges, special;
			for (int i = 0; i < level.lines.Size(); i++)
			{
				Line l = level.lines[i];
				if (l.frontsector == leaf || l.backsector == leaf || l.frontsector == rim || l.backsector == rim) { edges++; if (l.special || l.CountIDs()) special++; }
			}
			Check("emAHatchNoSpecial", edges == 8 && !special && !leaf.CountTags() && !leaf.Get3DFloorCount() && !(leaf.flags & Sector.SECF_SECRET), String.Format("edges %d special %d tags %d", edges, special, leaf.CountTags()));
			Actor m = EmMega(EM_AX);
			Check("emANicheAndItsMegasphere", m && m.pos.z == 136 && !(m is "Inventory") && !m.bCountItem && FZ(213 + EM_AX, 1242) == 136 && CZ(213 + EM_AX, 1242) == 200 && nh.lightlevel == 208
				&& nh.SpecialColors[Sector.floor] == hall.SpecialColors[Sector.floor] && AjarClassic.PieceAt((213 + EM_AX, 1242)) == 2, m ? String.Format("z %.1f", m.pos.z) : "none");
			Check("emNowBare", SectorAt(128, 1104) == SectorAt(30, 1104) && SectorAt(50, 1104) == SectorAt(30, 1104) && !EmMega(0) && !EmLineAt(199.5 , 1242.5));
			emHall0 = EmHallState();
			EmPose(mo, 30 + EM_AX, 1104, 0);
			PressUse(mo);
		}
		if (End(35)) { Check("emAHatchUseFromTheWest", EmHallState() == emHall0 && abs(mo.pos.z - 8) < 0.01, EmHallState()); Pose(mo, 150 + EM_AX, 1048, 90); PressUse(mo); }
		if (End(35)) { Check("emAHatchUseFromTheSouth", EmHallState() == emHall0 && abs(mo.pos.z - 8) < 0.01, EmHallState()); EmPose(mo, 20 + EM_AX, 1104, 0); EmQ(190 + EM_AX, 1104); EmQ(128 + EM_AX, 1048); EmQ(128 + EM_AX, 1160); emOver = 0; emLow = 8; }
		if (Seg(140))
		{
			if (EmIn(mo, EM_AX, 52, 1072, 205.6, 1136, mo.pos.z)) emOver++;
			emLow = min(emLow, mo.pos.z, mo.floorz);
			if (tt == 139)
			{
				Check("emAHatchHoldsHim", emOver > 10 && emLow == 8 && EmHallState() == emHall0, String.Format("%d tics on it, lowest %.1f, %s", emOver, emLow, Where(mo)));
				EmPose(mo, 128 + EM_AX, 1104, 0);
				PressUse(mo);
			}
		}
		if (End(35)) Check("emAHatchUseOnIt", EmHallState() == emHall0 && abs(mo.pos.z - 8) < 0.01, EmHallState());
	}
	void EmWalk(Actor mo, double dx, string n)
	{
		int piece = dx ? 2 : 1;
		bool now = !dx;
		// the throat both ways along its east wall (x -64: the closet's west wall behind it); USE there does nothing
		if (At()) { EmPose(mo, -80 + dx, 590, 90); WalkTo(-80 + dx, 760); }
		if (End(80)) { Check(n .. "ThroatIntoTheLedge", mo.pos.y > 740 && AjarClassic.PieceAt(mo.pos.xy) == piece && abs(mo.pos.z - 56) < 0.5, EmWhere(mo)); WalkTo(-80 + dx, 590); }
		if (End(80)) { Check(n .. "LedgeBackIntoTheThroat", mo.pos.y < 600 && AjarClassic.PieceAt(mo.pos.xy) == 0 && abs(mo.pos.z - 56) < 0.5, EmWhere(mo)); Pose(mo, -80 + dx, 664, 0); PressUse(mo); }
		if (End(60)) Check(n .. "ThroatWallUseDoesNothing", CZ(956 + dx, 436) <= 40.5 && FZ(0 + dx, 664) == 152, String.Format("31's ceiling %.1f", CZ(956 + dx, 436)));
		// the green corridor, id's corridor (1) down to the rock hall (18)
		if (At()) { EmPose(mo, 384 + dx, 1600, 270); EmQ(384 + dx, 1100); }
		if (End(170)) { Check(n .. "CorridorDownFromTheGreen", EmIn(mo, dx, 320, 960, 448, 1536, 56) && AjarClassic.PieceAt(mo.pos.xy) == piece, EmWhere(mo)); EmGo(); EmQ(400 + dx, 900); }
		if (End(90)) Check(n .. "IntoTheRockHall", EmIn(mo, dx, 184, 448, 1152, 960, 40), EmWhere(mo));
		// the hall's north wall where the exit corridor's mouth was (line 132): walked at square on, it holds the body at
		// the wall (its middle the player's radius short of y 960); USE at it does nothing (he stays, the hall's floor and
		// ceiling stay); the level goes on
		if (At()) { EmGo(); EmQ(1000 + dx, 900); EmQ(992 + dx, 1000); }
		if (End(200)) { Check(n .. "MouthWallHoldsTheWalk", EmIn(mo, dx, 960, 900, 1024, 960, 40) && mo.pos.y > 960 - mo.radius - 1 && mo.pos.y < 960 - mo.radius + 1 && AjarClassic.PieceAt(mo.pos.xy) == piece, EmWhere(mo)); EmGo(); mo.angle = 90; mo.vel = (0, 0, 0); emY = mo.pos.y; PressUse(mo); }
		if (End(70)) Check(n .. "MouthWallUseDoesNothingTheLevelGoesOn", level.mapname ~== "MAP25" && mo.health > 0 && abs(mo.pos.y - emY) < 1 && EmIn(mo, dx, 960, 900, 1024, 960, 40)
			&& FZ(992 + dx, 940) == 40 && CZ(992 + dx, 940) == 232 && !EmLineAt(992 + dx, 960).special, EmWhere(mo) .. String.Format(" floor %.1f ceiling %.1f", FZ(992 + dx, 940), CZ(992 + dx, 940)));
		// on to the east alcove's door, the last steps along its axis (eastward: what he slides on after the walk stops
		// takes him to the door, not past it down the hall's slanting wall, line 144)
		if (At()) { EmGo(); EmQ(1000 + dx, 900); EmQ(1060 + dx, 608); EmQ(1120 + dx, 608); }
		if (End(200)) { Check(n .. "AtTheEastAlcovesDoor", EmIn(mo, dx, 1088, 576, 1152, 640, 40), EmWhere(mo)); emSecrets = level.found_secrets; Keys(); mo.angle = 0; PressUse(mo); }
		// the east alcove (28) behind its door (29)
		if (End(50)) { EmGo(); EmQ(1230 + dx, 608); }
		if (End(60)) { Check(n .. "IntoTheEastAlcove", EmIn(mo, dx, 1160, 576, 1280, 640, 40), EmWhere(mo)); Check(n .. (now ? "EastAlcoveSecretCounted" : "EastAlcoveNoSecret"), level.found_secrets == emSecrets + (now ? 1 : 0), EmWhere(mo)); EmGo(); EmQ(1100 + dx, 608); }
		if (End(70)) Check(n .. "OutOfTheEastAlcove", EmIn(mo, dx, 1000, 576, 1152, 640, 40), EmWhere(mo));
		// the closet's lift (21): USE at its face on the hall's west wall, on, ridden up; its door (22), the closet (8)
		if (At()) { EmPose(mo, 212 + dx, 664, 180); PressUse(mo); }
		if (End(40)) { Check(n .. "LiftDown", FZ(124 + dx, 664) == 40, String.Format("lift %.1f", FZ(124 + dx, 664))); WalkTo(110 + dx, 664); }
		if (End(40)) { Check(n .. "OnTheLift", EmIn(mo, dx, 64, 632, 184, 696, 40), EmWhere(mo)); Keys(); }
		if (End(140)) { Check(n .. "LiftRodeUp", EmIn(mo, dx, 64, 632, 184, 696, 152) && FZ(124 + dx, 664) == 152, EmWhere(mo)); emSecrets = level.found_secrets; mo.angle = 180; PressUse(mo); }
		if (End(60)) { Check(n .. "ClosetDoorOpens", CZ(60 + dx, 664) > 208, String.Format("door %.1f", CZ(60 + dx, 664))); WalkTo(0 + dx, 664); }
		if (End(50)) { Check(n .. "IntoTheCloset", EmIn(mo, dx, -64, 632, 56, 696, 152), EmWhere(mo)); Check(n .. (now ? "ClosetSecretCounted" : "ClosetNoSecret"), level.found_secrets == emSecrets + (now ? 1 : 0), EmWhere(mo)); Pose(mo, -40 + dx, 664, 180); PressUse(mo); }
		if (End(70)) { Check(n .. "ClosetSwitchOpensTheTerracesAlcove", CZ(956 + dx, 436) > 110, String.Format("31's ceiling %.1f", CZ(956 + dx, 436))); WalkTo(250 + dx, 664); }
		if (End(90)) Check(n .. "DownOffTheLift", EmIn(mo, dx, 184, 448, 1152, 960, 40), EmWhere(mo));
		// the terrace (24) by the alcove (31, 30, 26), and back
		if (At()) { EmGo(); EmQ(450 + dx, 900); EmQ(1000 + dx, 900); EmQ(1040 + dx, 600); EmQ(1000 + dx, 500); EmQ(960 + dx, 465); EmQ(956 + dx, 436); EmQ(952 + dx, 400); EmQ(952 + dx, 360); EmQ(952 + dx, 285); }
		if (End(400)) { Check(n .. "OnTheTerrace", EmIn(mo, dx, 704, 256, 1168, 496, -8), EmWhere(mo)); Check(n .. "TerraceUnderTheSky", SectorAt(mo.pos.x, mo.pos.y).GetTexture(Sector.ceiling) == skyflatnum, EmWhere(mo)); EmGo(); EmQ(952 + dx, 360); EmQ(952 + dx, 400); EmQ(956 + dx, 436); EmQ(960 + dx, 470); }
		if (End(160)) Check(n .. "BackFromTheTerrace", EmIn(mo, dx, 928, 448, 1088, 568, 40), EmWhere(mo));
		// back to the green corridor on foot
		if (At()) { EmGo(); EmQ(1000 + dx, 520); EmQ(1040 + dx, 600); EmQ(1000 + dx, 900); EmQ(400 + dx, 905); EmQ(384 + dx, 1000); EmQ(384 + dx, 1600); }
		if (End(560)) Check(n .. "BackToTheGreenCorridor", EmIn(mo, dx, -128, 1536, 512, 1664, 56) && AjarClassic.PieceAt(mo.pos.xy) == piece, EmWhere(mo));
	}

	// === MODE=22: more of Entryway, its views (smoke_MAP25_22.cfg: a shot every 70 tics from tic 55) ============
	// x, y (NOW's), angle, pitch, AFTER (1: + EM_AX); the eye 41 over the floor
	static const double EMV[] = {
		200, 700, 0, 0, 0,           //  0 the rock hall from its west end
		800, 600, 270, 8, 0,         //  1 the window and the terrace's end wall from the platform
		1060, 330, 150, -4, 0,       //  2 the terrace from its east end: the window, the wall to the yard
		740, 440, 340, -4, 0,        //  3 the terrace from its west end
		992, 704, 90, 0, 0,          //  4 the hall's north wall where the exit corridor's mouth was (since 2026-12-11), from the hall's middle, square on
		992, 864, 90, 0, 0,          //  5 the same wall from 96 away
		1170, 608, 0, 0, 0,          //  6 the east alcove
		40, 664, 180, 0, 0,          //  7 the closet: its west wall, the switch
		30, 690, 200, 0, 0,          //  8 the closet's west wall from another angle
		-120, 590, 45, 0, 0,         //  9 the throat's east wall, from its south end
		-120, 700, 315, 0, 0,        // 10 the throat's east wall, from its north end
		384, 1640, 270, 0, 0,        // 11 the corridor's mouth from the green corridor
		384, 1000, 270, 0, 0,        // 12 id's corridor down to the hall
		200, 700, 0, 0, 1,           // 13 AFTER: the rock hall from its west end
		800, 600, 270, 8, 1,         // 14 AFTER: the window and the terrace's end wall from the platform
		1060, 330, 150, -4, 1,       // 15 AFTER: the terrace from its east end
		992, 704, 90, 0, 1,          // 16 AFTER: the hall's north wall where the mouth was, from the hall's middle, square on
		992, 864, 90, 0, 1,          // 17 AFTER: the same wall from 96 away
		128, 900, 90, 0, 1,          // 18 AFTER: Entryway's first hall: MAP26's hatch, shut, and its niche past the pillar
		0, 1104, 0, 24, 1,           // 19 AFTER: the hatch from its west end
		60, 1130, 42, -28, 1,        // 20 AFTER: the niche and its megasphere from the hatch
		-96, 860, 60, 0, 1,          // 21 AFTER: both from under the ledge
		128, 900, 90, 0, 0           // 22 view 18's place NOW: bare
	};
	void EntrywayViews(Actor mo)
	{
		if (tic == 2) mo.A_SetRenderStyle(1.0, STYLE_None);
		if (tic == 18) Console.MidPrint(smallfont, "");
		if (tic < 20 || (tic - 20) % 70) return;
		int i = (tic - 20) / 70;
		if (i * 5 >= EMV.Size()) { if (i * 5 == EMV.Size()) { Console.Printf("AJARTEST emViewsOver=1"); Done(); } return; }
		double x = EMV[i * 5] + (EMV[i * 5 + 4] ? EM_AX : 0), y = EMV[i * 5 + 1];
		if (!tourCam) tourCam = AjarTourCam25(Actor.Spawn("AjarTourCam25", (x, y, 0)));
		tourCam.SetOrigin((x, y, FloorAt((x, y)) + 41), false);
		tourCam.angle = EMV[i * 5 + 2];
		tourCam.pitch = EMV[i * 5 + 3];
		tourCam.ClearInterpolation();
		mo.player.camera = tourCam;
		Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST view=%d (%d,%d) %d piece %d", i, int(x), int(y), int(EMV[i * 5 + 2]), AjarClassic.PieceAt((x, y)));
	}

	// === MODE=6: Doom's music wherever Doom is (AjarClassic.WorldTick) ==========================================
	// A (taken at the start) before Entryway: the level's own; Entryway: its own after the wait; A again: still Entryway's;
	// a walk through D1 into the hall (untaken) and back, shorter than the wait: nothing; the hall: the level's own
	// only after AjarClassic.DOOM_MUSIC_WAIT tics; A: Entryway's again after as long; A untaken under the player (D2
	// shut THEN) and taken again: the same; THEN its own at once, and NOW in A Entryway's at once. All this with
	// AjarClassic.musicMinTest 1 (MusicShort: a change by place waits the 70 tics only); then the 30 s (DoomMusicThirty).
	AjarClassic mc;
	int away;
	bool walkCount;
	string Music() { return String.Format("music %s (the engine: %s), changes %d; Doom's %s, waited %d for %s; %s", mc.playing, musplaying.name, mc.musicChanges, mc.doomMusic, mc.doomWaited, mc.doomWant, Taking()); }
	void DoomMusic(Actor mo)
	{
		int WAIT = AjarClassic.DOOM_MUSIC_WAIT;
		mc = AjarClassic.Get();
		MusicShort();
		string own = th.nowMusic, doom = "D_RUNNIN";
		if (walkCount && !Taken(RegionAt(mo))) away++;
		if (At()) { Check("classicLoaded", AjarClassic.PieceAt((-96, 900)) == 1, "(MODE=6 needs build/ajar-classic.pk3)"); Pose(mo, -1200, -6200, 90); }
		if (End(80)) { Check("musicTakenBeforeEntryway", RegionAt(mo) == RA && Taken(RA) && mc.playing == own && mc.musicChanges == 0 && mc.doomMusic == "", Music()); Pose(mo, -96, 900, 270); }
		if (End(WAIT - 1)) Check("musicEntrywayNotBeforeTheWait", AjarClassic.PieceAt(mo.pos.xy) == 1 && mc.playing == own && mc.musicChanges == 0 && mc.doomMusic == doom, Music());
		if (At()) { Check("musicEntrywayAfterTheWait", AjarClassic.PieceAt(mo.pos.xy) == 1 && mc.playing == doom && mc.musicChanges == 1, Music()); Pose(mo, -1200, -6200, 270); }
		if (End(100)) Check("musicTakenKeepsEntryways", RegionAt(mo) == RA && mc.playing == doom && mc.musicChanges == 1, Music());
		// a short crossing: D1 opened from A, a few steps into the hall and back
		if (At()) { Pose(mo, -1200, -6620, 270); PressUse(mo); }
		if (End(50)) { WalkTo(-1200, -6740); walkCount = true; away = 0; }
		if (End(30)) { Info(String.Format("the walk: %s, %s", Where(mo), Music())); WalkTo(-1200, -6448); }
		if (End(60))
		{
			walkCount = false;
			Check("musicShortCrossingNothing", away > 0 && away < WAIT && RegionAt(mo) == RA && mc.playing == doom && mc.musicChanges == 1, String.Format("%d tics out of a taken region; ", away) .. Music());
			Pose(mo, -1200, -7000, 90);
		}
		// the hall (untaken), then A (taken): each change only after the wait
		if (End(WAIT - 1)) Check("musicUntakenNotBeforeTheWait", RegionAt(mo) == HALL && !Taken(HALL) && mc.playing == doom && mc.musicChanges == 1, Music());
		if (At()) { Check("musicUntakenAfterTheWait", mc.playing == own && mc.musicChanges == 2, Music()); Pose(mo, -1200, -6200, 90); }
		if (End(WAIT - 1)) Check("musicTakenNotBeforeTheWait", mc.playing == own && mc.musicChanges == 2, Music());
		if (At()) Check("musicTakenAfterTheWait", mc.playing == doom && mc.musicChanges == 3, Music());
		// A untaken under the player and taken again (D2 shut and opened THEN)
		if (At()) Door(62, 0);
		if (End(60)) Check("musicMadeUntakenWaits", !Taken(RA) && mc.playing == doom && mc.musicChanges == 3, Music());
		if (End(30)) { Check("musicMadeUntakenOwn", !Taken(RA) && mc.playing == own && mc.musicChanges == 4, Music()); Door(62, 1); }
		if (End(60)) Check("musicMadeTakenWaits", Taken(RA) && mc.playing == own && mc.musicChanges == 4, Music());
		if (End(30)) Check("musicMadeTakenEntryways", Taken(RA) && mc.playing == doom && mc.musicChanges == 5, Music());
		// THEN: its own at once; NOW again, in A: Entryway's at once (a change of time, as before)
		if (At()) Pose(mo, OFF - 1200, -6200, 90);
		if (At()) { Check("musicThenItsOwn", InThen(mo) && mc.playing == th.ThenMusic() && mc.musicChanges == 6, Music()); Pose(mo, -1200, -6200, 90); }
		if (At()) Check("musicNowFromThenAtOnce", !InThen(mo) && Taken(RA) && mc.playing == doom && mc.musicChanges == 7, Music());
		DoomMusicThirty(mo);
	}

	// MODE=6, then the 30 s (since 2026-12-02; PLAN.md "Music: a change by place waits until the one playing has had
	// 30 seconds"), the rule's own minimum (AjarClassic.MUSIC_MIN_TICS): from A (Entryway's, just put on again by the
	// change of time) into the hall: the level's own not before 30 s after that change, however long it is wanted, and
	// at 30 s; THEN 1 s after it: its own at once; NOW in A: Entryway's at once; the hall again: the level's own 30 s
	// after that.
	bool musicShortSet;
	int thirtyFrom;
	void MusicShort() { if (!musicShortSet) { mc.musicMinTest = 1; musicShortSet = true; } }
	string MusicSince() { return String.Format("the last change at %d, now %d, %d after %d; ", mc.musicAt, level.maptime, level.maptime - thirtyFrom, thirtyFrom) .. Music(); }
	void Thirty25(string name, string before, string after)
	{
		int MIN = AjarClassic.MUSIC_MIN_TICS;
		if (End(MIN - 2)) Check(name .. "NotBeforeThirtySeconds", mc.playing == before && mc.doomWant == after && level.maptime - thirtyFrom == MIN - 1
			&& mc.doomWaited >= MIN - 3, MusicSince());
		if (At()) Check(name .. "AtThirtySeconds", mc.playing == after && mc.musicAt == level.maptime && mc.musicAt - thirtyFrom == MIN, MusicSince());
	}
	void DoomMusicThirty(Actor mo)
	{
		string own = th.nowMusic, doom = "D_RUNNIN";
		if (At()) { mc.musicMinTest = 0; thirtyFrom = mc.musicAt; Pose(mo, -1200, -7000, 90); }
		Thirty25("musicHall", doom, own);
		if (End(35)) Pose(mo, OFF - 1200, -7000, 90);
		if (At()) Check("musicThenOneSecondAfterAtOnce", InThen(mo) && mc.playing == th.ThenMusic() && mc.musicAt == level.maptime
			&& mc.musicAt - thirtyFrom == AjarClassic.MUSIC_MIN_TICS + 36, MusicSince());
		if (At()) Pose(mo, -1200, -6200, 90);
		if (At()) Check("musicNowAgainAtOnce", !InThen(mo) && Taken(RA) && mc.playing == doom && mc.musicAt == level.maptime, MusicSince());
		if (At()) { thirtyFrom = mc.musicAt; Pose(mo, -1200, -7000, 90); }
		Thirty25("musicHallAgain", doom, own);
		if (At()) Done();
	}

	// === MODE=7: the same kept over a save and a load (smoke_MAP25_7.cfg: save at 200 tics, load 20 after) ======
	// Entryway's music heard, A taken: Entryway's plays; saved and loaded: Entryway's again (GZDoom puts on the music
	// saved; "the engine" is "" under smoke.sh's -nosound), and the leak's rule after it: the hall the level's own
	// after the wait. A load is told by a transient field (false again after it): WorldLoaded is not called then.
	transient bool live7;
	int loadedAt;
	void SaveLoad(Actor mo)
	{
		mc = AjarClassic.Get();
		MusicShort();
		bool loaded = !live7 && tic > 1;
		live7 = true;
		if (At()) { Check("classicLoaded", AjarClassic.PieceAt((-96, 900)) == 1, "(MODE=7 needs build/ajar-classic.pk3)"); Pose(mo, -96, 900, 270); }
		if (End(AjarClassic.DOOM_MUSIC_WAIT + 5)) Pose(mo, -1200, -6200, 90);
		if (End(40)) Check("saveEntrywaysInA", Taken(RA) && mc.playing == "D_RUNNIN" && mc.musicChanges == 1, Music());
		if (loaded)
		{
			Check("loadEntrywaysInA", RegionAt(mo) == RA && mc.playing == "D_RUNNIN" && mc.musicChanges == 1 && mc.doomMusic == "D_RUNNIN" && (musplaying.name == "" || musplaying.name ~== "D_RUNNIN"), Music());
			loadedAt = tic;
			Pose(mo, -1200, -7000, 90);
		}
		if (loadedAt && tic == loadedAt + AjarClassic.DOOM_MUSIC_WAIT - 1) Check("loadHallNotBeforeTheWait", RegionAt(mo) == HALL && mc.playing == "D_RUNNIN", Music());
		if (!loadedAt || tic != loadedAt + AjarClassic.DOOM_MUSIC_WAIT) return;
		Check("loadHallAfterTheWait", mc.playing == th.nowMusic && mc.musicChanges == 2, Music());
		Done();
	}

	// === MODE=8: the fire doors shown and heard (2026-11-29; PLAN.md "MAP25: fire doors that show they can be shut")
	// An open door hangs 48 into its opening (144 under 192; the gallery's 368, the duct's hatches 96, DN 152) at both
	// times, and the player walks under it. D3 (B to C) and FW1 (A to W1) worked THEN by the release buttons on each
	// face, and by D3's own face: the leak follows, both faces' lamps follow (green open, red shut), and the sounds
	// are counted (leak.zs FireSounds: one opening, or one closing and one thud, at each time; a click per button).
	// NOW the button is dead. NOW D1 (shut THEN) opened by USE: Doom's door, Doom's own sound sequence, not ours. D1 has
// no button (its closer: it shuts itself THEN); THEN by USE it is a Doom door too, and shuts itself.
	int bNO, bNC, bNT, bTO, bTC, bTT, bCl;
	string fdNote;
	void Base() { bNO = lk.nowOpens; bNC = lk.nowCloses; bNT = lk.nowThuds; bTO = lk.thenOpens; bTC = lk.thenCloses; bTT = lk.thenThuds; bCl = lk.clicks; }
	bool Heard(int no, int nc, int nt, int to, int tc, int tt, int cl)
	{
		return lk.nowOpens - bNO == no && lk.nowCloses - bNC == nc && lk.nowThuds - bNT == nt && lk.thenOpens - bTO == to
			&& lk.thenCloses - bTC == tc && lk.thenThuds - bTT == tt && lk.clicks - bCl == cl;
	}
	string Sounds()
	{
		return String.Format("since: NOW open %d close %d thud %d, THEN open %d close %d thud %d, clicks %d", lk.nowOpens - bNO,
			lk.nowCloses - bNC, lk.nowThuds - bNT, lk.thenOpens - bTO, lk.thenCloses - bTC, lk.thenThuds - bTT, lk.clicks - bCl);
	}
	Line LineAt(double x, double y)
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (((l.v1.p + l.v2.p) / 2 - (x, y)).Length() < 2) return l;
		}
		return null;
	}
	int Lamp(double x, double y) { Line l = LineAt(x + OFF, y); return l ? lk.LampOf(l) : -9; }
	bool Lamps(double x0, double y0, double x1, double y1, int want) { return Lamp(x0, y0) == want && Lamp(x1, y1) == want; }
	string LampsSay(double x0, double y0, double x1, double y1) { return String.Format("lamps %d %d", Lamp(x0, y0), Lamp(x1, y1)); }
	bool Near(double a, double b) { return abs(a - b) < 0.5; }
	string Seq(Sector s)
	{
		for (int c = 0; c < 8; c++) { let q = s.CheckSoundSequence(c); if (q) return String.Format("%s (channel %d)", q.GetSequenceName(), c); }
		return "";
	}
	void FireDoorsShown(Actor mo)
	{
		// B and C's buttons of D3, A's and W1's of FW1 (their middles, NOW's coordinates)
		double bx = -1184, cx = -1072, by = -4208, ax = -1264, wx = -1280, ay = -5984;
		if (At())
		{
			Check("fdNoSoundAtStart", lk.nowOpens + lk.nowCloses + lk.nowThuds + lk.thenOpens + lk.thenCloses + lk.thenThuds + lk.clicks == 0, Sounds());
			string hang = String.Format("D3 %.0f/%.0f FW1 %.0f/%.0f DU1 %.0f/%.0f HS %.0f/%.0f HN %.0f/%.0f DN %.0f/%.0f D9 %.0f/%.0f D1 %.0f/%.0f",
				CZ(OFF - 1128, -4272), CZ(-1128, -4272), CZ(OFF - 1272, -6080), CZ(-1272, -6080), CZ(OFF - 96, -3480), CZ(-96, -3480),
				CZ(OFF + 2248, -4080), CZ(2248, -4080), CZ(OFF + 2248, -1952), CZ(2248, -1952), CZ(OFF + 352, 2008), CZ(352, 2008),
				CZ(OFF - 96, 328), CZ(-96, 328), CZ(OFF - 1200, -6664), CZ(-1200, -6664));
			bool then = Near(CZ(OFF - 1128, -4272), 144) && Near(CZ(OFF - 1272, -6080), 144) && Near(CZ(OFF - 96, -3480), 368)
				&& Near(CZ(OFF + 2248, -4080), 96) && Near(CZ(OFF + 2248, -1952), 96) && Near(CZ(OFF + 352, 2008), 152)
				&& Near(CZ(OFF - 96, 328), 188) && Near(CZ(OFF - 1200, -6664), 0);
			bool now = Near(CZ(-1128, -4272), 144) && Near(CZ(-1272, -6080), 144) && Near(CZ(-96, -3480), 368)
				&& Near(CZ(2248, -4080), 96) && Near(CZ(2248, -1952), 96) && Near(CZ(352, 2008), 152)
				&& Near(CZ(-96, 328), 188) && Near(CZ(-1200, -6664), 0);
			Check("fdHungOpenThen", then, hang);
			Check("fdHungOpenNow", now, hang);
			Check("fdLampsAtStart", Lamps(bx, by, cx, by, 1) && Lamps(ax, ay, wx, ay, 1) && Lamp(-1104, -6672) < 0 && Lamp(-1136, -6608) < 0,
				LampsSay(bx, by, cx, by) .. " " .. LampsSay(ax, ay, wx, ay) .. " D1 " .. LampsSay(-1104, -6672, -1136, -6608) .. String.Format("; %d buttons", lk.btnLine.Size()));
			Line nl = LineAt(bx, by);
			Check("fdNowButtonNoSpecial", nl && !nl.special && lk.LampOf(nl) == -1,      // (B taken: its look's notice)
				nl ? TexMan.GetName(nl.sidedef[0].GetTexture(Side.mid)) : "no line");
			Pose(mo, OFF - 1200, -4272, 0);
			WalkTo(OFF - 1040, -4272);
		}
		if (End(70)) { Check("fdWalkUnderThen", mo.pos.x > OFF - 1120 && Near(CZ(OFF - 1128, -4272), 144), Where(mo)); Pose(mo, -1200, -4272, 0); WalkTo(-1040, -4272); }
		if (End(70)) { Check("fdWalkUnderNow", mo.pos.x > -1120 && Near(CZ(-1128, -4272), 144), Where(mo)); Base(); Pose(mo, OFF + bx, by - 32, 90); PressUse(mo); }
		// D3: B's button shuts it, C's opens it, its face (from C) shuts it, B's opens it again
		if (End(80))
		{
			Check("fdButtonBShutsD3", Setting(63) == 0 && !Taken(RB) && Taken(RC) && Near(CZ(OFF - 1128, -4272), 0) && Near(CZ(-1128, -4272), 0) && LeafUse(63),
				Taking() .. String.Format(" leaf %.0f/%.0f", CZ(OFF - 1128, -4272), CZ(-1128, -4272)));
			Check("fdLampsRedD3", Lamps(bx, by, cx, by, 0), LampsSay(bx, by, cx, by));
			Check("fdShutHeard", Heard(0, 1, 1, 0, 1, 1, 1), Sounds());
			Base();
			Pose(mo, OFF + cx, by - 32, 90);
			PressUse(mo);
		}
		if (End(80))
		{
			Check("fdButtonCOpensD3", Setting(63) == 1 && Taken(RB) && Near(CZ(OFF - 1128, -4272), 144) && Near(CZ(-1128, -4272), 144) && !LeafUse(63),
				Taking() .. String.Format(" leaf %.0f/%.0f", CZ(OFF - 1128, -4272), CZ(-1128, -4272)));
			Check("fdLampsGreenD3", Lamps(bx, by, cx, by, 1), LampsSay(bx, by, cx, by));
			Check("fdOpenHeard", Heard(1, 0, 0, 1, 0, 0, 1), Sounds());
			Base();
			Pose(mo, OFF - 1090, -4272, 180);
			PressUse(mo);
		}
		if (End(80))
		{
			Check("fdFaceShutsD3LampsFollow", Setting(63) == 0 && !Taken(RB) && Lamps(bx, by, cx, by, 0), Taking() .. " " .. LampsSay(bx, by, cx, by));
			Check("fdFaceShutHeard", Heard(0, 1, 1, 0, 1, 1, 0), Sounds());
			Base();
			Pose(mo, OFF + bx, by - 32, 90);
			PressUse(mo);
		}
		if (End(80))
		{
			Check("fdButtonBOpensD3", Setting(63) == 1 && Taken(RB) && Lamps(bx, by, cx, by, 1), Taking() .. " " .. LampsSay(bx, by, cx, by));
			Check("fdOpenAgainHeard", Heard(1, 0, 0, 1, 0, 0, 1), Sounds());
			Base();
			Pose(mo, OFF + wx - 32, ay, 0);
			PressUse(mo);
		}
		// FW1: W1's button shuts it, A's opens it
		if (End(80))
		{
			Check("fdButtonW1ShutsFW1", Setting(71) == 0 && !Taken(W1) && Taken(RA) && Near(CZ(OFF - 1272, -6080), 0) && Lamps(ax, ay, wx, ay, 0),
				Taking() .. " " .. LampsSay(ax, ay, wx, ay));
			Check("fdWingShutHeard", Heard(0, 1, 1, 0, 1, 1, 1), Sounds());
			Base();
			Pose(mo, OFF + ax + 32, ay, 180);
			PressUse(mo);
		}
		if (End(80))
		{
			Check("fdButtonAOpensFW1", Setting(71) == 1 && Taken(W1) && Near(CZ(OFF - 1272, -6080), 144) && Lamps(ax, ay, wx, ay, 1),
				Taking() .. " " .. LampsSay(ax, ay, wx, ay));
			Check("fdWingOpenHeard", Heard(1, 0, 0, 1, 0, 0, 1), Sounds());
			Base();
			Pose(mo, bx, by - 32, 90);
			PressUse(mo);
		}
		// NOW: B's button is dead
		if (End(80))
		{
			Check("fdNowButtonDead", Setting(63) == 1 && Taken(RB) && Heard(0, 0, 0, 0, 0, 0, 0), Sounds());
			Pose(mo, -1200, -6708, 90);
			PressUse(mo);
		}
		// NOW D1 (shut THEN) by USE: Doom's door; its sound is Doom's sequence, not the leak's
		if (At())
		{
			Sector s = FireLeaf(61);
			fdNote = s ? Seq(s) : "no leaf";
			Check("fdNowDoomDoorSequence", s && s.ceilingdata && fdNote != "", fdNote);
		}
		if (End(60)) Check("fdNowDoomDoorRises", CZ(-1200, -6664) > 100 && Heard(0, 0, 0, 0, 0, 0, 0), String.Format("leaf %.0f; ", CZ(-1200, -6664)) .. Sounds());
		if (End(300))
		{
			Check("fdNowDoomDoorShutItsOwn", Near(CZ(-1200, -6664), 0) && Heard(0, 0, 0, 0, 0, 0, 0), String.Format("leaf %.0f; ", CZ(-1200, -6664)) .. Sounds());
			Pose(mo, OFF - 1200, -6708, 90);
			PressUse(mo);
		}
		// THEN D1 by USE (its closer): Doom's door too, Doom's sequence; its cause not set; shut by itself
		if (At())
		{
			Sector s = SectorAt(OFF - 1200, -6664);
			fdNote = Seq(s);
			Check("fdThenD1DoomDoorSequence", s.ceilingdata && fdNote != "" && Setting(61) == 0, fdNote);
		}
		if (End(100)) Check("fdThenD1Open", CZ(OFF - 1200, -6664) > 150 && Setting(61) == 0 && !Taken(HALL) && Heard(0, 0, 0, 0, 0, 0, 0), String.Format("leaf %.0f; ", CZ(OFF - 1200, -6664)) .. Sounds());
		if (End(250))
		{
			Check("fdThenD1ShutItself", Near(CZ(OFF - 1200, -6664), 0) && Setting(61) == 0 && !Taken(HALL) && Heard(0, 0, 0, 0, 0, 0, 0), String.Format("leaf %.0f; ", CZ(OFF - 1200, -6664)) .. Sounds());
			Done();
		}
	}

	// === MODE=5: the look board's tour (tools/board25_shots.sh; tools/smoke_MAP25_5.cfg shoots every 35 tics, two a
	// view, the later kept) ===================================================================================
	// A camera of its own (AjarTourCam25) at each view for 70 tics from tic 20; the player stays at the start, not
	// drawn (the board runs with -nomonsters). A place is shot in up to three states, in this order (its mask):
	//   1 THEN          every fire door open THEN but D1 (its closer: never left open; THEN is never taken); the
	//                   camera at x + OFF
	//   2 NOW untaken   every fire door shut THEN (D9 cannot be): only H and the source are Doom's
	//   4 NOW taken     every fire door open THEN (but D1), and every region forced (leak.zs `forced`: E1 and the lodge too)
	// x, y (NOW's), facing (degrees, east 0, north 90), pitch, mask. The views by number (tools/board25_shots.sh):
	//   hall    00-02 the hall north: D1, the directory, the clock; 03-05 the hall east: PORTER, the benches;
	//           06-08 the lodge's pass and key board
	//   spine   09-11 the long view from A; 12-14 A's letter; 15-16 A north: FW1's and E1's direction plates;
	//           17-19 B's newspaper; 20-22 D's schematic; 23-24 D north: FW3, FE3 and their plates;
	//           25-26 H: the cables' trunk to D9; 27-28 H north: MACHINE HALL by D9
	//   care    29-31 W1: the medicine cabinet, the trolley; 32-34 W1: the hatch and the cross;
	//           35-37 E1: the specimen jars; 38-39 E1: the label drawers
	//   paper   40-42 E2: the card index; 43-44 E2: STRONGROOM, the Doom door; 45-47 E3: the bookcases, the
	//           reading tables; 48-49 E3: the periodicals
	//   labs    50-52 W4: the analysers and the console; 53-54 W4: the fume cupboard
	//   mess    55-57 E4: the serving hatch and the menu; 58-59 E4: the tables; 60-62 the stores' racks
	//   ways    63-65 W3: GROUND at the stair's foot; 66-67 W3: FIRST on the landing; 68-70 U2: the ACCOUNTS door;
	//           71-72 U2: the notice board; 73-74 the north stair's head: FIRST; 75-76 the north
	//           stair: GROUND; 77-78 the duct: its stencil
	//   end     79-82 THEN's anteroom: the notice and the calendar, the schematic, the machine hall's doors,
	//           the cables to the throat; 83-84 the passage to the night room (THEN, taken)
	//   duct    (2026-11-29, the service duct: added at the end, so that 00-84 keep their numbers)
	//           85-87 the crawl north from the south stair's foot: the main under the ceiling, the small bore on
	//           the floor, the lamps; 88-90 the valve on the small bore; 91-93 a branch from the main: the gauge,
	//           the stopcock, the elbow (P2); 94-95 the east wall where the Doom door is (untaken nothing; taken
	//           the door under the main); 96-98 the south stair from the crawl: the walls over its mouth, the
	//           stairwell's tall wall
	//   court   (the court plan, 2026-11-29: after the duct's) each THEN, NOW untaken, NOW taken, and NOW with only
	//           the far corridor taken (every fire door shut): 99-102 from D north across the court to G;
	//           103-106 from E west to the gallery (U1); 107-110 from F west to U4; 111-114 from G south to D;
	//           115-118 from the gallery east to E; 119-121 the court from the gallery, looking down
	//   wells   (the light wells, 2026-11-29: after the court's) 122-124 out of B's window by D3 (y -4464..-4400)
	//           north-east into well B's slot to its end under C (THEN, NOW untaken, NOW taken); 125-126 out of B's
	//           window at y -4784..-4720 across the slot, up; 127-128 out of B's at y -5040..-4976 into the well's
	//           wider part; 129-130 out of A's east window into well A; 131-132 out of B's west window at y -5008..-4944
	//           into the yard between B's two west offices (a window to the sky before the yards)
	//   stairs  (the stairs' walls, 2026-11-29: after the wells') each THEN, NOW untaken, NOW taken: 133-135 W3's
	//           stair hall north along the flight's side; 136-138 W3's stair from its 6th step, up; 139-141 the north
	//           stair's landing east over the lower flight; 142-144 the lower flight from the wing, west; 145-147
	//           the north stair's head north down the upper flight
	//   fire    (the fire doors' hang and release buttons, 2026-11-29: after the stairs') each THEN, NOW untaken, NOW
	//           taken and THEN with every fire door shut (the fifth state, mask THEN_SHUT, shot last): 148-151 D3 from
	//           B; 152-155 D3 from C; 156-158 B's button close (THEN lit, NOW dead, THEN red); 159-162 FW1 from A;
	//           163-166 DUa from U1 (the gallery); 167-170 HS from the duct's south landing; 171-174 DN from the
	//           night room
	//   yards   (the yards outside the west and north walls, 2026-11-29: after the fire doors') each THEN and NOW
	//           untaken: 175-176 out of A's west window into the south yard; 177-178 out of B's south-west, the same
	//           yard; 179-180 out of B's by D3 north-west: the north yard's low walls with the sky over them; 181-182
	//           the north yard south-west; 183-185 out of C's north windows into the yard between its offices (THEN,
	//           NOW untaken, NOW taken); 186-187 the same, slant north-west
	//   theatre (the trip, 2026-11-30, "the field trials room and the crew's job": after the yards'; MODE=11 shows
	//           these alone) THEN: 188 the porter's door and the turnstile from the lodge, the trials room beyond;
	//           189-190 the same wall NOW (untaken, taken); 191 the porter's key board; 192 its empty hook close; 193
	//           the trials room from the turnstile; 194 the row of doorways over the model; 195 along the row; 196 the
	//           theatre's doorway (portal A) close; 197 MAP01's and the hotel's; 198 the rack; 199 the model from the
	//           north, looking down; 200 the model from the west; 201 the trolley and the clipboard; 202 portal B's end
	//           and the workbench; 203 the booth on arrival from portal A's sill: the toolbox and the key; 204 frame 145,
	//           its fresh surround, YELLOW leaning, the tools; 205 the coats; 206 portal A's sill in the booth; 207 out
	//           of the booth's window; 208 the stage from the gods (no key); 209 the office's door from the foyer; 210
	//           the office room and portal B; 211 the machine hall's doors THEN, standing open; THEN with YELLOW
	//           hung (THEATRE_HUNG, shot last): 212 the booth; 213 the gods, YELLOW's far side open; 214 the booth's
	//           door from the gods
	//   machine (the machine hall, 2026-11-30: after the theatre's; ledger25.zs MVIEWS, MachineViews) 215-229; MAP21's surroundings (2026-12-01) 230-235
	static const double PLACES5[] = {
		// hall
		-1200, -7248, 90, 0, 7,      // the hall north
		-1104, -7068, 0, 0, 7,       // the hall east
		-416, -6948, 270, 0, 7,      // the lodge
		// spine
		-1200, -6608, 90, 0, 7,      // the long view: A north from D1
		-1146, -6432, 180, -30, 7,   // A's letter (high on the wall)
		-1200, -6400, 90, 0, 6,      // A north: the direction plates
		-1146, -4592, 180, 0, 7,     // B's newspaper
		240, -4220, 270, 0, 7,       // D's schematic
		-100, -4272, 0, 0, 6,        // D east: FW3, FE3 and their plates
		-96, -100, 90, 0, 5,         // H: the trunk
		-60, 120, 105, 0, 5,         // H north: MACHINE HALL
		// care
		-1920, -6148, 90, 0, 7,      // W1 north
		-1728, -5998, 270, 0, 7,     // W1 south
		-736, -6148, 90, 0, 7,       // E1 north
		-576, -5898, 270, 0, 3,      // E1 south
		// paper
		-592, -4850, 90, 0, 7,       // E2 north
		-496, -4500, 270, 0, 6,      // E2 south: STRONGROOM, the Doom door
		1536, -4244, 90, 0, 7,       // E3 north
		1932, -4592, 0, 0, 3,        // E3 east
		// labs
		1600, -3550, 90, 0, 7,       // W4 north
		1664, -3350, 270, 0, 3,      // W4 south
		// mess
		1664, -1944, 270, 0, 7,      // E4 south
		1792, -2094, 90, 0, 6,       // E4 tables
		620, -700, 90, 0, 7,         // the stores
		// ways
		150, -4160, 180, 0, 7,       // W3: the stair's foot
		-140, -3568, 0, -25, 3,      // W3: the landing
		-96, -2648, 180, 0, 7,       // U2 west
		-336, -2800, 90, 0, 3,       // U2's office: the notice board
		-140, -1456, 0, -25, 3,      // the north stair's head
		500, -1060, 180, 0, 6,       // the north stair's foot
		2362, -3696, 180, 0, 6,      // the duct
		// end
		128, 1400, 90, 0, 1,         // THEN's anteroom north
		200, 1152, 0, 0, 1,          // THEN's anteroom east
		40, 1216, 180, 0, 1,         // THEN's anteroom west: the schematic (the machine hall's doors: the passage's)
		64, 820, 215, 0, 1,          // THEN's anteroom south-west: to the throat
		352, 1760, 90, 0, 5,         // the passage (NOW Entryway's stub and the yellow door, since 2026-12-05)
		// the duct (views 85-98; and 77-78 above, kept where it was for the views' numbers). Each is a point of
		// the duct's own (u, v) of tools/map_opendoor.py DuctPlace, put in the level as DUCT is (the court plan): x = 2256 + u,
		// y = -4144 + v, the main's wall east (angle 0 looks at it, 180 at the bore's). If the duct moves, x and y
		// move with its origin; mirrored (side -1), x = origin + 128 - u and 0 and 180 swap. As (u, v, angle):
		// 77-78 (106, 448, 180); then (60, 308, 90), (72, 1248, 180), (48, 1632, 0), (40, 1132, 0), (60, 420, 270)
		2316, -3836, 90, 0, 7,       // the crawl north from the south stair's foot
		2328, -2896, 180, 6, 7,      // the valve
		2304, -2512, 0, -10, 7,      // a branch from the main (P2)
		2296, -3012, 0, 0, 6,        // the Doom door's wall
		2316, -3724, 270, -12, 7,    // the south stair from the crawl
		// the court (mask 15 + 16 x the far corridor's region: shot a fourth time, every fire door shut and that
		// region alone taken, seen from untaken)
		848, -4232, 90, 0, 143,      // from D north across the court to G (8)
		1160, -3320, 180, 0, 319,    // from E west to the gallery's U1 (19)
		1160, -1780, 180, 0, 367,    // from F west to U4 (22)
		928, -952, 270, 0, 95,       // from G south to D (5)
		-56, -2658, 0, 0, 111,       // from the gallery east to E (6)
		-44, -2827, 0, 25, 7,        // the court from the gallery, looking down
		// the light wells (2026-11-29: after the court's)
		-1216, -4456, 25, -14, 7,    // B by D3, north-east into well B's slot: its north end, the inner corner
		-1160, -4752, 0, -20, 3,     // B east across the slot: E2's side of it, up to the sky
		-1160, -5008, 0, -10, 3,     // B's southern window: well B's wider part south of E2
		-1160, -5648, 0, -10, 3,     // A east: well A
		-1160, -4976, 180, -8, 3,    // B west: the yard outside between B's two west offices (was: a window to the sky)
		// the stairs' walls (2026-11-29: after the wells')
		64, -4000, 104, 0, 7,        // W3's stair hall north along the flight's side (x -32): under the flight
		-96, -3900, 90, -12, 7,      // W3's stair from its 6th step, up: its west wall, its side over the hall
		-96, -1056, 0, -20, 7,       // the north stair's landing east, up: the lower flight under its wall
		400, -1056, 180, 0, 7,       // the north stair's lower flight from the wing (THEN steps, NOW flat)
		-96, -1450, 90, 6, 7,        // the north stair's head north down the upper flight
		// the fire doors' hang and release buttons (2026-11-29: after the stairs'); mask 1024 (THEN_SHUT): THEN with
		// every fire door shut
		-1250, -4480, 62, -6, 1031,  // D3 from B: the leaf hung in the opening, the button on B's north wall
		-900, -4300, 163, 0, 1031,   // D3 from C: the same from its other face
		-1184, -4290, 90, 0, 1027,   // B's button close: lit green, NOW dead, red
		-1140, -6060, 175, -12, 1031, // FW1 from A: a wing's door, across the corridor
		-60, -3200, 108, 0, 1031,    // DUa from U1: the gallery's (its ceiling 160)
		2350, -4040, 225, 0, 1031,   // HS from the duct's south landing: the hatch (16 hung), its button on the end wall
		400, 2150, 275, 0, 1031,     // DN from the night room: its button on the night room's wall
		// the yards outside the west and north walls (2026-11-29: after the fire doors'), each THEN and NOW untaken
		-1160, -5648, 180, -8, 3,    // A west: the yard between W1 and B's first west office, its low wall west
		-1200, -5424, 200, 0, 3,     // B west, slant south-west: the same yard, its paving and the low wall
		-1150, -4500, 150, -10, 3,   // B west by D3, north-west: the north yard's low walls west and north, sky over
		-1160, -4432, 200, -8, 3,    // B west, slant south-west: the north yard, B's second west office's side
		-688, -4250, 90, 0, 7,       // C north: the yard between C's two north offices, its paving, the low wall
		-560, -4300, 115, -10, 3,    // C north, slant north-west: the same, the west office's side, the low wall
		// the trip to the theatre (2026-11-30, theatre25.zs; after the yards'; THEATRE_V the first; PLAN.md "MAP25: the
		// field trials room and the crew's job"): THEN but the lodge's wall NOW; the theatre is MAP03 + (10240, 0), so x
		// here is MAP03's + 4096. Last, mask THEATRE_HUNG: THEN with YELLOW hung in the booth's frame (it stays there)
		-336, -7200, 0, 0, 1,        // the lodge: the porter's door, the turnstile; the trials room beyond
		-336, -7200, 0, 0, 6,        // the same wall NOW: the door boarded up (untaken, taken)
		-288, -7110, 270, 0, 1,      // the lodge's south wall: the porter's key board
		-312, -7196, 270, 0, 1,      // the key board close: the empty hook, the masks' card, the key's outline
		-40, -7200, 0, 0, 1,         // the trials room from the turnstile: the model, the row, the rack
		384, -7600, 90, 6, 1,        // the row of test doorways over the model, from the rack
		-40, -7090, 6, 2, 1,         // along the row: the plates, the theatre's lamp lit
		320, -7150, 90, 8, 1,        // the theatre's doorway (portal A) close: the booth through it
		96, -7140, 100, 8, 1,        // MAP01's cell (the card, the sheet) and the hotel's (dark)
		352, -7430, 270, 0, 1,       // the rack of leaves behind its rail, their tags
		384, -7120, 270, 24, 1,      // the model from the north, looking down
		216, -7328, 0, 30, 1,        // the model from the west: the theatre's lamp lit, the bus
		260, -7440, 198, 0, 1,       // the trolley, the clipboard on the west wall
		560, -7400, 10, 0, 1,        // portal B's end in the east wall, the workbench
		3520, 548, 270, 12, 1,       // the booth on arrival, from portal A's sill: the toolbox, the key on it
		3584, 430, 175, 6, 1,        // frame 145: its fresh surround, YELLOW leaning, the tools
		3560, 520, 260, 0, 1,        // the coats on the booth's south wall, the dust sheet
		3520, 440, 90, 0, 1,         // the booth: portal A's sill in its north wall (no way back up)
		3616, 528, 0, 0, 1,          // the booth's window: the house, the dark stage, the ghost light's pool
		3996, 448, 0, 6, 1,          // the gods: the stage, the ghost light (no key)
		3840, 1400, 90, 0, 1,        // the foyer: the office's door standing open
		3840, 1760, 90, 0, 1,        // the office room: portal B in its north wall
		300, 1792, 0, 0, 1,          // the passage THEN: the machine hall's doors, standing open
		// the cut rooms (2026-12-02, PLAN.md "MAP25: the theatre's cut rooms"): MAP03's front of house and backstage
		3536, 1228, 180, 0, 1, // the foyer: the cloakroom's door, shut
		3396, 1300, 210, 0, 1, // the cloakroom: its counter
		3916, 1740, 135, 6, 1, // the office: its desk, the open door
		4296, 1520, 0, 0, 1, // the foyer's east end: the bar's opening, the bar beyond
		4516, 1600, 330, 0, 1, // the bar: its counter, its tables, its lamps
		4480, 1440, 270, 0, 1, // the bar: the door at the foot of the circle's stairs
		4480, 1330, 270, -12, 1, // up the circle's stairs from their foot
		4456, 1050, 345, 8, 1, // the circle along its railing, the gap
		4800, 930, 270, 30, 1, // from the circle's gap down into the stalls
		4696, 1000, 300, 0, 1, // from the circle over the house: the stage, the bridge, the nook
		4696, 300, 90, -14, 1, // the stalls' north wall: the circle over it
		5596, 560, 60, 0, 1, // the stage: the backstage corridor's opening by the north leg
		5296, 1024, 0, 0, 1, // the backstage corridor: the dressing rooms' doors
		6236, 1024, 0, 0, 1, // the green room
		5568, -40, 270, 0, 1, // the flies: GREEN's far side, a dead recess
		4672, -40, 270, 0, 1, // the bridge: the nook
		5568, 400, 270, -30, 1, // from the stage up at the flies
		// last, mask THEATRE_HUNG: YELLOW hung in the booth's frame (it stays), the key taken
		3576, 470, 180, 0, 2048,     // the booth from inside: YELLOW hung
		3872, 560, 90, 0, 2048,      // the gods: YELLOW's far side open
		3800, 552, 180, 0, 2048      // the gods: the booth's door, shut
	};
	const THEN_SHUT = 1024;
	const THEATRE_HUNG = 2048;
	const THEATRE_V = 70;            // the first of the theatre's places (its views 188-231; MODE=11 shows from there)
	static const int FIRES[] = { 62, 63, 64, 65, 66, 67, 68, 71, 72, 73, 74, 75, 76, 77, 78, 81, 82, 83, 84, 85, 86, 87, 88 };
	static const string stateNames[] = { "THEN", "NOW untaken", "NOW taken", "NOW the far side taken", "THEN shut", "THEN YELLOW hung" };
	AjarTourCam25 tourCam;
	void TourState(int st, int far)
	{
		for (int k = 0; k < FIRES.Size(); k++)
		{
			Door(FIRES[k], st == 1 || st == 3 || st == 4 ? 0 : 1);
			th.Snap(Cause(FIRES[k]));          // the leaves THEN at once too (THEN shut: shot before they were down)
		}
		lk.forced = st == 2 ? 0x7FFFFFE : st == 3 ? 1 << far : 0;
		Settle();
		if (st == 5) AjarTheatre.TourHang();
	}
	int ViewBit(int st) { return st == 4 ? THEN_SHUT : st == 5 ? THEATRE_HUNG : 1 << st; }
	void Views(Actor mo)
	{
		if (tic == 2) mo.A_SetRenderStyle(1.0, STYLE_None);
		if (tic == 18) Console.MidPrint(smallfont, "");
		if (tic < 20 || (tic - 20) % 70) return;
		int i = (tic - 20) / 70, k = 0, skip = 0;
		bool alone = CVar.GetCVar("ajar_autotest").GetInt() == 11;
		if (alone)                                                 // the theatre's alone: from THEATRE_V on
			for (int v = 0; v < THEATRE_V; v++)
				for (int st = 0; st < 6; st++) if (int(PLACES5[v * 5 + 4]) & ViewBit(st)) skip++;
		i += skip;
		for (int v = 0; v * 5 < PLACES5.Size(); v++)
		{
			int mask = int(PLACES5[v * 5 + 4]);
			for (int st = 0; st < 6; st++)
			{
				if (!(mask & ViewBit(st))) continue;
				k++;
				if (k - 1 != i) continue;
				TourState(st, (mask >> 4) & 63);
				double x = PLACES5[v * 5] + (st == 0 || st >= 4 ? OFF : 0), y = PLACES5[v * 5 + 1];
				if (!tourCam) tourCam = AjarTourCam25(Actor.Spawn("AjarTourCam25", (x, y, 0)));
				tourCam.SetOrigin((x, y, FloorAt((x, y)) + 41), false);
				tourCam.angle = PLACES5[v * 5 + 2];
				tourCam.pitch = PLACES5[v * 5 + 3];
				tourCam.ClearInterpolation();
				mo.player.camera = tourCam;
				Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST view=%d place=%d %s (%d,%d) %d; %s; keys %s", i, v,
					stateNames[st], int(PLACES5[v * 5]), int(y), int(PLACES5[v * 5 + 2]), Taking(), AjarStatusBar.KeyIcons(mo));
				return;
			}
		}
		if (i >= k && !alone) MachineViews(mo, i - k, k);         // the machine hall's (ledger25.zs), then "tour over"
		else if (i == k) Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST theatre's views over: %d to %d", skip, k - 1);
	}

	// === MODE=13: a door shut THEN keeps Doom out NOW (2026-12-02; PLAN.md "MAP25: a door shut THEN keeps Doom out NOW")
	// Vadim's case: while W3 is taken its stair is a pit, and the upper floor's monsters after the player crowd at its
	// head, in DU1's doorway. The start state (every fire door open but D1). U1's tenants posed in DU1's leaf, on W3's
	// landing and in the stair hall, one of D's in FW3's leaf, and (with build/ajar-classic.pk3) one of Entryway's
	// monsters (no region's tenant) in the stair hall. FW3 shut THEN: its leaf comes down, D's monster home, W3 still
	// taken (by DU1) and U1's where they were. DU1 shut THEN: W3 not taken, its stair whole; DU1's leaf at the floor and
	// a Doom door by USE; no live monster in W3 or either leaf; the monsters moved alive on their own spots; a monster's
	// USE on DU1's line refuses. Then the player opens DU1 by USE NOW.
	Array<Actor> sdMon;
	Array<int> sdTen;                // its index in lk.tenants, -1: a stranger (Entryway's)
	Array<double> sdX, sdY;          // where it was posed
	int LeafK(int tid)
	{
		for (int k = 0; k < lk.fdCause.Size(); k++)
			if (lk.fdCause[k] && lk.fdCause[k].tid == tid)
				for (int j = 0; j < lk.leaf.Size(); j++) if (lk.leafKind[j] == 0 && lk.leafOf[j] == k) return j;
		return -1;
	}
	bool InLeafBox(Actor a, int tid)
	{
		int j = LeafK(tid);
		if (j < 0 || !a) return false;
		return a.pos.x + a.radius > lk.lx1[j] && a.pos.x - a.radius < lk.lx2[j] && a.pos.y + a.radius > lk.ly1[j] && a.pos.y - a.radius < lk.ly2[j];
	}
	double LeafCZ(int tid) { Sector s = FireLeaf(tid); return s ? s.ceilingplane.ZatPoint(s.centerspot) : -1; }
	void SdPose(Actor a, int ten, double x, double y)
	{
		if (!a) return;
		a.SetOrigin((x, y, FloorAt((x, y))), false);
		a.vel = (0, 0, 0);
		a.ClearInterpolation();
		sdMon.Push(a); sdTen.Push(ten); sdX.Push(x); sdY.Push(y);
	}
	// home: a tenant's own spot (lk.homeX, Y), a stranger's its start (SpawnPoint)
	bool SdHome(int m)
	{
		Actor a = sdMon[m];
		if (!a || a.health <= 0 || a.bInvisible) return false;
		int i = sdTen[m];
		if (i >= 0) return !lk.isAway[i] && abs(a.pos.x - lk.homeX[i]) < 1 && abs(a.pos.y - lk.homeY[i]) < 1;
		return abs(a.pos.x - a.SpawnPoint.x) < 1 && abs(a.pos.y - a.SpawnPoint.y) < 1;
	}
	bool SdWherePosed(int m) { Actor a = sdMon[m]; return a && a.health > 0 && !a.bInvisible && abs(a.pos.x - sdX[m]) < 1 && abs(a.pos.y - sdY[m]) < 1; }
	string SdWho(int m)
	{
		Actor a = sdMon[m];
		if (!a) return "none";
		int i = sdTen[m];
		int away = i < 0 ? -1 : lk.isAway[i] ? 1 : 0;
		return String.Format("%s at (%.0f,%.0f,%.0f) region %d health %d invisible %d away %d (home %.0f,%.0f)", a.GetClassName(), a.pos.x, a.pos.y, a.pos.z,
			RegionAt(a), a.health, a.bInvisible, away, i >= 0 ? lk.homeX[i] : a.SpawnPoint.x, i >= 0 ? lk.homeY[i] : a.SpawnPoint.y);
	}
	// the live monsters standing in W3 or in DU1's or FW3's leaf
	string SdInside(out int n)
	{
		string s = "";
		n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || a.health <= 0) continue;
			if (RegionAt(a) != W3 && !InLeafBox(a, 81) && !InLeafBox(a, 73)) continue;
			n++;
			s = s .. String.Format(" %s (%.0f,%.0f,%.0f)", a.GetClassName(), a.pos.x, a.pos.y, a.pos.z);
		}
		return s;
	}
	Line DU1Face()
	{
		Sector s = FireLeaf(81);
		if (!s) return null;
		for (int i = 0; i < s.lines.Size(); i++) if (s.lines[i].special) return s.lines[i];
		return null;
	}
	void ShutDoorHolds(Actor mo)
	{
		if (At())
		{
			bool classic = AjarClassic.PieceAt((-96, 800)) == 1;
			Check("sdStart", Setting(73) == 1 && Setting(81) == 1 && Taken(W3) && Taken(U1) && FZ(-96, -3730) == -16 && LeafOpen(81) && LeafOpen(73),
				Taking() .. String.Format(" step %.1f; DU1 %.0f FW3 %.0f", FZ(-96, -3730), LeafCZ(81), LeafCZ(73)));
			Array<int> u;
			int d = -1;
			for (int i = 0; i < lk.tenants.Size(); i++)
			{
				Actor ta = lk.tenants[i];
				if (!ta || ta.health <= 0 || lk.isAway[i]) continue;
				if (lk.tenantRegion[i] == U1 && u.Size() < 3) u.Push(i);
				if (lk.tenantRegion[i] == RD && d < 0) d = i;
			}
			Actor e = null;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (!e && a.bIsMonster && a.health > 0 && a.tid != AjarLeakHandler.DOOMS && AjarClassic.PieceAt(a.pos.xy) == 1) e = a;
			Check("sdMonstersFound", u.Size() == 3 && d >= 0 && (e || !classic), String.Format("U1's %d, D's %d, Entryway's %s (classic %d)", u.Size(), d, e ? String.Format("%s", e.GetClassName()) : "none", classic));
			if (u.Size() > 0) SdPose(lk.tenants[u[0]], u[0], -96, -3480);       // in DU1's leaf (the doorway at the stair's head)
			if (u.Size() > 1) SdPose(lk.tenants[u[1]], u[1], -96, -3560);       // on W3's landing
			if (u.Size() > 2) SdPose(lk.tenants[u[2]], u[2], 400, -3900);       // in the stair hall
			if (d >= 0) SdPose(lk.tenants[d], d, 352, -4200);                   // in FW3's leaf
			if (e) SdPose(e, -1, 520, -3780);                                     // Entryway's, in the stair hall
			Door(73, 0);
		}
		if (End(80))
		{
			bool posed = true;
			for (int m = 0; m < 3 && m < sdMon.Size(); m++) if (!SdWherePosed(m)) posed = false;
			Check("sdFW3ShutW3StillTaken", Setting(73) == 0 && Taken(W3) && Near(LeafCZ(73), 0) && LeafUse(73), Taking() .. String.Format(" FW3 %.0f", LeafCZ(73)));
			Check("sdFW3LeafSentDsHome", sdMon.Size() > 3 && sdTen[3] >= 0 && SdHome(3), sdMon.Size() > 3 ? SdWho(3) : "none");
			Check("sdW3TakenU1sStay", posed, sdMon.Size() > 2 ? SdWho(0) .. "; " .. SdWho(1) .. "; " .. SdWho(2) : "none");
			Door(81, 0);
		}
		if (At())
		{
			bool home = sdMon.Size() > 2 && SdHome(1) && SdHome(2);
			if (sdMon.Size() > 4) home = home && SdHome(4);
			Check("sdW3UntakenItsStrangersHome", !Taken(W3) && Taken(U1) && home,
				Taking() .. "; " .. (sdMon.Size() > 2 ? SdWho(1) .. "; " .. SdWho(2) : "") .. (sdMon.Size() > 4 ? "; " .. SdWho(4) : ""));
		}
		if (End(80))
		{
			int n;
			string inside = SdInside(n);
			Check("sdDU1Down", Near(LeafCZ(81), 256) && LeafUse(81), String.Format("DU1 %.1f", LeafCZ(81)));
			Check("sdStairWhole", !Taken(W3) && FZ(-96, -3730) == 208 && FZ(-96, -4112) == 16, Taking() .. String.Format(" steps %.1f %.1f", FZ(-96, -4112), FZ(-96, -3730)));
			Check("sdNoMonsterInW3OrLeaves", n == 0, String.Format("%d:", n) .. inside);
			bool all = sdMon.Size() >= 4;
			string who = "";
			for (int m = 0; m < sdMon.Size(); m++)
			{
				if (!SdHome(m)) all = false;
				who = who .. (m > 0 ? "; " : "") .. SdWho(m);
			}
			bool u1 = sdMon.Size() > 2 && RegionAt(sdMon[0]) == U1 && RegionAt(sdMon[1]) == U1 && RegionAt(sdMon[2]) == U1;
			Check("sdMovedAliveOnTheirSpots", all && u1, who);
			Line l = DU1Face();
			Actor u0 = sdMon.Size() > 0 ? sdMon[0] : null;
			Check("sdLineRefusesMonster", l && u0 && !l.Activate(u0, 0, SPAC_Use), l ? String.Format("special %d", l.special) : "no line");
		}
		if (At())
		{
			Check("sdStillShut", Near(LeafCZ(81), 256), String.Format("DU1 %.1f", LeafCZ(81)));
			Pose(mo, -96, -3516, 90);
			PressUse(mo);
		}
		if (End(50))
		{
			Check("sdPlayerOpensDU1Now", LeafOpen(81) && !InThen(mo), String.Format("DU1 %.1f; ", LeafCZ(81)) .. Where(mo));
			Done();
		}
	}
}

class AjarTourCam25 : Actor        // the tour's eye (MODE=5): holds still where it is put
{
	Default { +NOBLOCKMAP +NOGRAVITY +NOINTERACTION +INVISIBLE +DONTSPLASH CameraHeight 0; Height 2; Radius 1; }
	States { Spawn: TNT1 A -1; Stop; }
}
