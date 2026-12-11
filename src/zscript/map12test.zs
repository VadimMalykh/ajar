// MAP12's test bay, its own test (tools/map_institute2.py; trio.zs T5, T8; PLAN.md, "MAP12: the Trio's test bay"):
//   MAP=MAP12 MODE=3 tools/smoke.sh <dir>   (tools/smoke_MAP12_3.cfg)
// Views first (posed at 20 + 70 n, a screenshot at 50 + 70 n, n 0..NVIEWS-1), then by real USE presses and real walks
// unless said: the night room's door shut with keys 1 and 2; the squeeze refuses RED in and lets empty hands in; leaves
// I and II refuse to come down and a door in hand is not swapped in for them (their words); the bay's four steps, with
// where the player stands after each passage: through I to the sample room (I onto II), leaf III taken (its words) and
// refused at 114, through II to the bay (II onto I), down into the pit, III hung in 113 ("Now: leaf I."), YELLOW taken,
// put on the stand and taken back, refused at 113; through III to the bay (III onto I), YELLOW refused at 111; through
// I to the sample room, YELLOW refused at 112, hung in 114, through it to the strongroom, key 3, back; through II to
// the pit (II onto III); the hole refuses RED and lets empty hands out to the bay; out by the squeeze; key 3's ambush
// in the workshops (imps by the squeeze, a Hell knight after); with all three leaves hung the lift runs, and RED in the
// hall's frame opens onto the car at each floor, walked through; the night room's door opens with 1, 2 and 3. At every
// tic: nothing says the Trio's WILL_NOT.
// Scaffolding: god mode and no target; every monster taken away at the start (the ambushers come later); the player
// posed from one test to the next (in front of a frame: 48 from its mouth, facing it); RED and YELLOW put into the hand
// or leant by script where the taking is not what is tested (RED at the squeeze, the hole and the hall's frame, YELLOW
// at the mounted leaves before it is reached); keys 1 and 2 given; the lift sent by script (LiftSend, as its buttons).

class TrioBayTest : EventHandler
{
	const WALKKEY = 0x1900;
	const Z1 = 192;
	const PIT_Z = 96;
	const STAND_TID = 321;
	const NVIEWS = 15;
	const TESTS_AT = 20 + 70 * NVIEWS;
	int tic, cur, tt, checks, fails;
	AjarHandler h;
	AjarDoor leaf[4], yellow, red;
	AjarFitterStand stand;
	string summary;
	bool sawWillNot;
	int key3At;
	Array<string> spawned;         // the monsters that came after the start (an autotest takes an ambusher away at once)
	Array<int> spawnedAt;
	Array<double> spawnedX, spawnedY;
	Array<Actor> kept;             // key 3's ambushers, kept (h.keepAmbushers) until they are counted

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() == 3 && level.mapname ~== "MAP12"; }
	bool Seg(int n)
	{
		bool now = tic >= cur && tic < cur + n;
		if (now) tt = tic - cur;
		cur += n;
		return now;
	}
	bool At() { return Seg(1); }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	void Done(string what) { Console.Printf("AJARTEST %sDone=1 checks=%d failed=%d (tic %d)", what, checks, fails, tic); summary = what; }

	// --- places -----------------------------------------------------------------------------------------------------
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	Line L(int id) { return h.FindLine(id); }
	AjarFrame F(int id) { return h.FindFrame(id); }
	static bool Box(Vector2 p, double x1, double y1, double x2, double y2) { return p.x > x1 && p.x < x2 && p.y > y1 && p.y < y2; }
	static string RegionAt(Vector2 p, double z)
	{
		if (Box(p, -800, 624, -416, 944) && z > 190) return "bay";
		if (Box(p, -800, 960, -560, 1216)) return "sample";
		if (Box(p, -544, 960, -416, 1120)) return "strong";
		if (Box(p, -416, 704, -192, 944) && z < 100) return "pit";
		if (Box(p, -400, 624, -208, 704)) return "passage";
		if (Box(p, -416, 632, -400, 680)) return "hole";
		if (Box(p, -584, 608, -536, 624)) return "squeeze";
		if (Box(p, -1024, -96, -128, 608) && z >= Z1 - 1) return "workshops";
		if (Box(p, -96, -96, 96, 96)) return "car";
		if (Box(p, -448, -832, 448, -128) && abs(z) < 1) return "hall";
		return "?";
	}
	string Region(Actor a) { return RegionAt(a.pos.xy, a.pos.z); }
	string Where(Actor a) { return a ? String.Format("%s (%.1f,%.1f,%.1f) facing %.1f", Region(a), a.pos.x, a.pos.y, a.pos.z, a.angle) : "gone"; }
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		Keys();
	}
	// in front of a frame (or a far side): 48 from its mouth, facing it
	void Before(Actor mo, int id)
	{
		if (id == 111) Pose(mo, -752, 848, 180);
		else if (id == 112) Pose(mo, -720, 1168, 90);
		else if (id == 113) Pose(mo, -240, 808, 0);
		else if (id == 114) Pose(mo, -752, 1072, 180);
		else if (id == 204) Pose(mo, -480, 1072, 90);
		else if (id == 101) Pose(mo, -400, -480, 180);
	}
	void UseAt(Actor mo, int id) { Before(mo, id); PressUse(mo); }
	bool LinkedTo(int id, int to) { Line l = L(id); Line d = l ? l.getPortalDestination() : null; return d && d.GetID(0) == to && !(l.flags & Line.ML_BLOCKING); }
	string Line_(int id)
	{
		Line l = L(id);
		if (!l) return String.Format("%d: none", id);
		Line d = l.getPortalDestination();
		return String.Format("%d: portal to %d, %s", id, d ? d.GetID(0) : 0, (l.flags & Line.ML_BLOCKING) ? "blocking" : "open");
	}
	string Links() { return Line_(111) .. "; " .. Line_(112) .. "; " .. Line_(113) .. "; " .. Line_(114); }
	bool Ring() { return LinkedTo(111, 112) && LinkedTo(112, 113) && LinkedTo(113, 111); }
	bool Said(string w) { return h.said.IndexOf(w) >= 0; }
	string SaidNow() { return "said: " .. h.said; }
	string Hand() { return h.carried ? h.carried.Label() : "-"; }
	string DoorS(AjarDoor d)
	{
		if (!d) return "none";
		return String.Format("%s: args %d %d, frame %d, carried %d (hand %d), rusted %d, at (%.0f,%.0f,%.0f)", d.Label(), d.args[0], d.args[1],
			d.frame ? d.frame.args[0] : 0, d.carried, h.carried == d, d.rusted, d.pos.x, d.pos.y, d.pos.z);
	}
	string Mounted(int i) { return AjarTrio.Mounted(leaf[i]); }

	// --- the player's controls (as MAP09's fuse store test) -------------------------------------------------------------
	int fwd;
	void Keys(int f = 0) { fwd = f; }
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp || !fwd) return;
		pp.player.cmd.forwardmove = fwd;
		pp.player.cmd.sidemove = 0;
		pp.player.cmd.buttons = 0;
		pp.HandleMovement();
	}
	void PressUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	// a segment of n tics walking forward, facing as posed
	bool Walk(Actor mo, int n)
	{
		if (!Seg(n)) return false;
		if (tt == 0) Keys(WALKKEY);
		if (tt == n - 1) { Keys(); mo.vel.xy = (0, 0); }
		return true;
	}
	// the tic after a walk: where he stands now
	bool After() { return Seg(5) && tt == 4; }
	void Carry(AjarDoor d)
	{
		if (h.carried == d) return;
		if (h.carried) Info("Carry: " .. h.carried.Label() .. " was in the hand");
		if (d.frame) d = h.Unhang(d.frame);
		h.carried = d;
		d.carried = true;
		d.Hide();
	}
	void Lean(AjarDoor d, double x, double y, double ang = 90)
	{
		if (d.frame) h.Unhang(d.frame);
		if (h.carried == d) h.carried = null;
		d.carried = false;
		d.SetOrigin((x, y, FloorAt((x, y))), false);
		d.angle = ang;
		d.Show();
	}

	// --- what comes (the ambushers) -------------------------------------------------------------------------------------
	override void WorldThingSpawned(WorldEvent e)
	{
		if (!Testing() || !e.Thing || !e.Thing.bIsMonster || tic < 2) return;
		spawned.Push(e.Thing.GetClassName());
		spawnedAt.Push(tic);
		spawnedX.Push(e.Thing.pos.x);
		spawnedY.Push(e.Thing.pos.y);
		kept.Push(e.Thing);
	}
	// how many monsters of kind cls came after tic `from` within r of (x, y); first: the tic the first came
	int Came(string cls, int from, double x, double y, double r, out int first)
	{
		int n = 0;
		first = 0;
		for (int i = 0; i < spawned.Size(); i++)
		{
			Vector2 d = (spawnedX[i] - x, spawnedY[i] - y);
			if (!(spawned[i] ~== cls) || spawnedAt[i] < from || d.Length() > r) continue;
			if (!n) first = spawnedAt[i];
			n++;
		}
		return n;
	}
	string CameS()
	{
		string s = "came:";
		for (int i = 0; i < spawned.Size(); i++)
			if (spawnedAt[i] >= key3At) s = s .. String.Format(" %s at tic %d, (%.0f,%.0f);", spawned[i], spawnedAt[i], spawnedX[i], spawnedY[i]);
		return s;
	}

	// --- the tic ----------------------------------------------------------------------------------------------------
	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		tic++;
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (AjarTrio.IsTrio(d)) leaf[clamp(d.trioIdx, 0, 3)] = d;
				else if (d.args[1] == 4) yellow = d;
				else if (d.args[1] == 1) red = d;
			}
			let si = ThinkerIterator.Create("AjarFitterStand");
			stand = AjarFitterStand(si.Next());
			int gone = 0;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next()))
			{
				if (!a.bIsMonster || a.health <= 0) continue;
				a.ClearCounters();
				a.Destroy();
				gone++;
			}
			Info(String.Format("start %s; %d monsters taken away; stand %d", Where(mo), gone, stand ? stand.tid : 0));
			Info(DoorS(leaf[1]) .. "; " .. DoorS(leaf[2]) .. "; " .. DoorS(leaf[3]) .. "; " .. DoorS(yellow) .. "; " .. DoorS(red));
		}
		if (h && h.said == AjarTrio.WILL_NOT && !sawWillNot) { sawWillNot = true; Info(String.Format("WILL_NOT said at tic %d", tic)); }
		if (h && !key3At && tic > TESTS_AT && h.Has(mo, 3)) { key3At = tic; Info(String.Format("key 3 taken at tic %d, ", tic) .. Where(mo)); }
		if (tic < TESTS_AT) Views(mo);
		cur = TESTS_AT;
		if (summary == "") Tests(mo);
		Drive(mo);
	}

	override void WorldUnloaded(WorldEvent e)
	{
		if (Testing() && tic && summary == "") Check("levelEndedEarly", false, String.Format("at tic %d", tic));
	}

	// === views (posed at 20 + 70 n, checked at 45 + 70 n, a screenshot at 50 + 70 n) ==================================
	void View(Actor mo, int n, double x, double y, double ang, string what, double pitch = 0)
	{
		if (tic == 20 + 70 * n) { Pose(mo, x, y, ang, pitch); Info(String.Format("view %d: %s; at (%.0f,%.0f) facing %.0f", n, what, x, y, ang)); }
		if (tic == 45 + 70 * n) Check(String.Format("view%d", n), (mo.pos.xy - (x, y)).Length() < 1, Where(mo));
	}
	void Views(Actor mo)
	{
		View(mo, 0, -560, 470, 90, "the workshops at the squeeze: TEST BAY over it");
		View(mo, 1, -560, 616, 125, "the bay from inside the squeeze: the workbench, leaf I in 111, the panes");
		View(mo, 2, -660, 848, 180, "leaf I mounted in 111 and its plate I FITTED");
		View(mo, 3, -704, 760, 90, "through the pane at the sample room: leaf II in 112 and its plate, leaf III leaning");
		View(mo, 4, -620, 700, 50, "the bay's north side: the trestle, both panes, the pit's edge");
		View(mo, 5, -436, 812, 0, "down into the pit from the bay's edge: frame 113 and its plate, YELLOW, the stand", 12);
		View(mo, 6, -340, 808, 0, "the pit from inside: frame 113, its plate III TO FIT");
		View(mo, 7, -300, 740, 110, "the pit from inside: YELLOW leaning, the stand beside it");
		View(mo, 8, -250, 900, 260, "the pit from inside: the way to the steps in its south wall, the bay's edge over it");
		View(mo, 9, -224, 656, 180, "the passage: the steps up west to the hole into the bay");
		View(mo, 10, -480, 790, 90, "the strongroom through its pane: key 3 on the plinth, YELLOW's far side shut");
		View(mo, 11, -680, 1000, 90, "inside the sample room: leaf II in 112 with its plate, leaf III leaning");
		View(mo, 12, -620, 1080, 180, "inside the sample room: the plain frame 114");
		View(mo, 13, -528, 976, 55, "inside the strongroom: key 3 on the plinth, YELLOW's far side");
		View(mo, 14, 400, 830, 90, "the night room's door: three locks, 1, 2 and 3");
	}

	// === the tests ===================================================================================================
	void Tests(Actor mo)
	{
		// --- the level as built ---
		if (At())
		{
			let ki = ThinkerIterator.Create("AjarKey3");
			Actor key = Actor(ki.Next());
			Check("leavesIandIIMounted", leaf[1] && leaf[2] && leaf[1].frame == F(111) && leaf[2].frame == F(112) && leaf[1].rusted && leaf[2].rusted && leaf[1].Stuck() && leaf[2].Stuck(),
				DoorS(leaf[1]) .. "; " .. DoorS(leaf[2]));
			Check("leafIIILeansInTheSampleRoom", leaf[3] && !leaf[3].frame && !leaf[3].carried && !leaf[3].rusted && RegionAt(leaf[3].pos.xy, leaf[3].pos.z) == "sample", DoorS(leaf[3]));
			Check("aPairAtTheStart", LinkedTo(111, 112) && LinkedTo(112, 111) && !F(113).door && !F(114).door, Links());
			Check("yellowInThePitStandEmpty", yellow && !yellow.frame && RegionAt(yellow.pos.xy, yellow.pos.z) == "pit" && stand && stand.tid == STAND_TID && !stand.door, DoorS(yellow));
			Check("key3InTheStrongroom", key && RegionAt(key.pos.xy, Z1) == "strong" && key.pos.z > Z1 + 40, key ? String.Format("(%.0f,%.0f,%.0f)", key.pos.x, key.pos.y, key.pos.z) : "no key 3");
			Check("blackFramesKeptOffTheCar", AjarTrio.LiftKept() && AjarTrio.AnyBlackFrame() && ThinkerIterator.Create("AjarLiftButton").Next() != null);
		}
		// --- the night room's door with keys 1 and 2: shut ---
		if (At()) { mo.GiveInventory("AjarKey1", 1); mo.GiveInventory("AjarKey2", 1); Pose(mo, 400, 840, 90); PressUse(mo); }
		if (Seg(60) && tt == 59) Check("door301ShutWithKeys1And2", !h.RoomOpen(301) && h.Has(mo, 1) && h.Has(mo, 2) && !h.Has(mo, 3), Where(mo));

		// --- the squeeze from the workshops: RED refused, empty hands let in ---
		if (At()) { Carry(red); Pose(mo, -560, 540, 90); h.said = ""; }
		Walk(mo, 40);
		if (After())
		{
			// (the words only as information: ajar.zs's squeeze words wait for the engine's BlockingLine, which a player
			// walking straight at a line is not always left with: MAP08's and MAP28's tests)
			Check("squeezeRefusesRed", mo.pos.y < 608 && Region(mo) == "workshops" && h.carried == red, Where(mo));
			Info("squeeze words " .. (Said("The RED door will not go through here.") ? "said" : "not said"));
		}
		if (At()) { Lean(red, -400, -300, 0); Pose(mo, -560, 540, 90); }
		Walk(mo, 30);
		if (After()) Check("squeezeLetsEmptyHandsIn", Region(mo) == "bay" && !h.carried, Where(mo));

		// --- the mounted leaves: neither comes down, nothing is swapped in for them ---
		if (At()) { h.said = ""; UseAt(mo, 111); }
		if (At()) Check("leafIRefusesToComeDown", Said(Mounted(1)) && !h.carried && leaf[1].frame == F(111) && LinkedTo(111, 112), SaidNow() .. "; " .. Where(mo));
		if (At()) { Carry(yellow); h.said = ""; UseAt(mo, 111); }
		if (At()) Check("yellowNotSwappedInForLeafI", Said(Mounted(1)) && h.carried == yellow && !yellow.frame && leaf[1].frame == F(111), SaidNow() .. "; " .. DoorS(yellow));
		if (At()) { h.said = ""; UseAt(mo, 112); }
		if (At()) Check("yellowNotSwappedInForLeafII", Said(Mounted(2)) && h.carried == yellow && leaf[2].frame == F(112), SaidNow() .. "; " .. Where(mo));
		if (At()) { Lean(yellow, -376, 900, 270); h.said = ""; UseAt(mo, 112); }
		if (At())
		{
			Check("leafIIRefusesToComeDown", Said(Mounted(2)) && !h.carried && leaf[2].frame == F(112) && LinkedTo(112, 111), SaidNow());
			Check("yellowBackInThePit", RegionAt(yellow.pos.xy, yellow.pos.z) == "pit" && !yellow.frame && !yellow.carried, DoorS(yellow));
		}

		// --- 1. in the bay, empty hands; through I: the sample room (I onto II) ---
		if (At()) { Before(mo, 111); Info("before I: " .. Where(mo) .. "; " .. Links()); }
		Walk(mo, 30);
		if (After()) Check("throughIToTheSampleRoom", Region(mo) == "sample", Where(mo));
		// leaf III taken (its words), refused at the plain frame 114
		if (At()) { Pose(mo, leaf[3].pos.x, leaf[3].pos.y - 48, 90); h.said = ""; PressUse(mo); }
		if (At()) Check("leafIIITaken", h.carried == leaf[3] && Said(AjarTrio.First(h, leaf[3])), SaidNow() .. "; " .. Where(mo));
		if (At()) { h.said = ""; UseAt(mo, 114); }
		if (At()) Check("leafIIIRefusedAt114", Said("A BLACK leaf hangs only in a black frame here.") && h.carried == leaf[3] && !F(114).door, SaidNow());
		// through II: the bay again (II onto I), III in hand
		if (At()) Before(mo, 112);
		Walk(mo, 30);
		if (After()) Check("throughIIToTheBay", Region(mo) == "bay" && h.carried == leaf[3], Where(mo) .. "; hand " .. Hand());

		// --- 2. down into the pit with III, hung in 113; YELLOW taken, on the stand and back, refused at 113 ---
		if (At()) Pose(mo, -480, 808, 0);
		Walk(mo, 30);
		if (After()) Check("downIntoThePit", Region(mo) == "pit" && abs(mo.pos.z - PIT_Z) < 1 && h.carried == leaf[3], Where(mo));
		if (At()) { h.said = ""; UseAt(mo, 113); }
		if (At())
		{
			string w = h.said;
			Check("leafIIIHungIn113", leaf[3].frame == F(113) && !h.carried && w.Length() > 12 && w.Mid(w.Length() - 12) == "Now: leaf I.", SaidNow());
			Check("aRingNow", Ring(), Links());
		}
		if (At()) { Pose(mo, yellow.pos.x, yellow.pos.y - 48, 90); h.said = ""; PressUse(mo); }
		if (At()) Check("yellowTaken", h.carried == yellow, SaidNow() .. "; " .. Where(mo));
		if (At()) { Pose(mo, -272, 900, 90); PressUse(mo); }
		if (At()) Check("standTakesYellow", stand.door == yellow && !h.carried && Said("on the stand"), SaidNow());
		if (At()) PressUse(mo);
		if (At()) Check("standGivesYellow", !stand.door && h.carried == yellow && Said("off the stand"), SaidNow());
		if (At()) { h.said = ""; UseAt(mo, 113); }
		if (At()) Check("yellowRefusedAt113", Said("This frame takes BLACK III only.") && h.carried == yellow && leaf[3].frame == F(113), SaidNow());

		// --- 3. through III: the bay (III onto I); YELLOW refused at 111; through I: the sample room ---
		if (At()) Before(mo, 113);
		Walk(mo, 30);
		if (After()) Check("throughIIIToTheBay", Region(mo) == "bay" && h.carried == yellow, Where(mo) .. "; hand " .. Hand());
		if (At()) { h.said = ""; UseAt(mo, 111); }
		if (At()) Check("yellowRefusedAt111", Said(Mounted(1)) && h.carried == yellow && leaf[1].frame == F(111), SaidNow());
		if (At()) Before(mo, 111);
		Walk(mo, 30);
		if (After()) Check("throughIToTheSampleRoomAgain", Region(mo) == "sample" && h.carried == yellow, Where(mo));
		if (At()) { h.said = ""; UseAt(mo, 112); }
		if (At()) Check("yellowRefusedAt112", Said(Mounted(2)) && h.carried == yellow && leaf[2].frame == F(112), SaidNow());
		if (At()) { h.said = ""; UseAt(mo, 114); }
		if (At()) Check("yellowHungIn114", yellow.frame == F(114) && !h.carried && LinkedTo(114, 204), SaidNow() .. "; " .. Line_(114));
		// through YELLOW to the strongroom, key 3, back
		if (At()) { Before(mo, 114); h.keepAmbushers = true; }     // (key 3's ambushers stay until counted: an autotest takes them away at once)
		Walk(mo, 30);
		if (After()) Check("throughYellowToTheStrongroom", Region(mo) == "strong", Where(mo));
		if (At()) Pose(mo, -480, 1090, 270);
		Walk(mo, 12);
		if (After()) Check("key3Taken", h.Has(mo, 3) && Region(mo) == "strong", Where(mo));
		if (At()) Before(mo, 204);
		Walk(mo, 30);
		if (After()) Check("backThroughYellowToTheSampleRoom", Region(mo) == "sample", Where(mo));

		// --- 4. through II: now the pit (II onto III); the hole: RED refused, empty hands out; out by the squeeze ---
		if (At()) Before(mo, 112);
		Walk(mo, 30);
		if (After()) Check("throughIIToThePit", Region(mo) == "pit" && !h.carried, Where(mo));
		if (At()) { Carry(red); Pose(mo, -240, 760, 270); }
		Walk(mo, 20);
		if (At()) { Info("in the passage: " .. Where(mo)); Pose(mo, mo.pos.x, 656, 180); h.said = ""; }     // (in line with the hole, 632..680)
		Walk(mo, 60);
		if (After())
		{
			Check("holeRefusesRed", Region(mo) == "passage" && mo.pos.z == Z1 && h.carried == red, Where(mo) .. " (up the steps, at the hole)");
			Info("hole words " .. (Said("The RED door will not go through here.") ? "said" : "not said"));
		}
		if (At()) { Lean(red, -400, -300, 0); Pose(mo, mo.pos.x, 656, 180); }
		Walk(mo, 40);
		if (After()) Check("holeLetsEmptyHandsOutToTheBay", Region(mo) == "bay" && !h.carried, Where(mo));
		if (At()) Pose(mo, -560, 700, 270);
		Walk(mo, 30);
		if (After()) Check("outByTheSqueeze", Region(mo) == "workshops" && h.Has(mo, 3), Where(mo));

		// --- key 3's ambush: imps by the squeeze, a Hell knight after ---
		Seg(150);
		if (At())
		{
			int first, kfirst;
			int imps = Came("DoomImp", key3At, -560, 500, 160, first);
			int knights = Came("HellKnight", key3At, -760, 330, 48, kfirst);
			Check("key3AmbushImps", key3At && imps == 3 && first - key3At < 80, String.Format("%d imps, the first %d tics after key 3; ", imps, first - key3At) .. CameS());
			Check("key3AmbushKnightAfter", key3At && knights == 1 && kfirst - key3At >= 105 && kfirst > first, String.Format("%d knights, %d tics after key 3", knights, kfirst - key3At));
			h.keepAmbushers = false;
			for (int i = 0; i < kept.Size(); i++) if (kept[i]) { kept[i].ClearCounters(); kept[i].Destroy(); }
		}

		// --- with all three leaves hung: the lift runs, and RED in the hall's frame opens onto the car at each floor ---
		if (At()) { Carry(red); h.said = ""; UseAt(mo, 101); }
		if (At()) Check("redHungInTheHall", red.frame == F(101) && LinkedTo(101, 201) && !h.carried && Ring(), SaidNow() .. "; " .. Links());
		for (int fl = 0; fl < 3; fl++)
		{
			if (At()) { h.LiftSend(AjarHandler.LIFT_TAG, fl * Z1); Pose(mo, -300, -480, 180); }
			if (Seg(120) && tt == 119) Check(String.Format("liftRunsToFloor%d", fl), abs(h.LiftAt() - fl * Z1) < 1 && !h.LiftMoving(), String.Format("car at %.0f", h.LiftAt()));
			if (At()) Before(mo, 101);
			Walk(mo, 20);
			if (After()) Check(String.Format("throughRedIntoTheCarAtFloor%d", fl), Region(mo) == "car" && abs(mo.pos.z - fl * Z1) < 1 && Ring() && LinkedTo(101, 201), Where(mo) .. "; " .. Links());
		}

		// --- the night room's door with keys 1, 2 and 3: open ---
		if (At()) { Pose(mo, 400, 840, 90); PressUse(mo); }
		if (Seg(60) && tt == 59) Check("door301OpensWithKeys123", h.RoomOpen(301) && h.Has(mo, 3), Where(mo));
		if (At())
		{
			Check("noWillNot", !sawWillNot);
			Done("trioBay");
		}
	}
}
