// MAP30 "As You Were", task 1 (the town and the round): its checks (tools/map_asyouwere.py; the rules are then.zs
// AfterOpen, OldOpenWords, ClearOfLine and leak.zs RegionTime, as the four-times lab's, roundtest.zs). MAP=MAP30
// MODE=n tools/smoke.sh. NOW's coordinates; THEN y + 8192, BEFORE y + 16384, AFTER y - 8192.
// The square R0 x 1664..2400, y 64..656 (the shelter x 2400..2688, y 496..656; the bus's south face y 704, its strip
// y 656..704); the gateway x 2224..2352, y 48..64. The High Street x 2048..2400: R1 y -1120..44 (with the forecourt
// and the night room's hall x 2400..2560, y -368..-272), R2 y -1776..-1120 (its wall strip y -1136..-1120), R3 y
// -2944..-1776 (its strip y -1792..-1776; the safe deposit's pavement x 2400..2480 south of y -2048). Frames: a 105 in
// the square's south side (x 1920..1984, y 80), b 106 and c 107 in the west front (x 2044, y -1100..-1036 and
// -1756..-1692). Rooms: X1 x 2480..2800, y -256..0 (floor 48), X2 x 2528..2848, y -1008..-752 (96), X3 x 2592..2848,
// y -1776..-1456 (144); far sides BLUE 202, YELLOW 204, PINK 206; home frames 108, 109, 110. Ids: NOW n, THEN n + 20,
// BEFORE n + 40, AFTER n + 60. The bus's doorways: 151 NOW / 251 AFTER (x 2080..2144), 152 NOW / 252 THEN (2208..2272),
// 153 THEN / 253 BEFORE (2336..2400), each behind a squeeze at y 712. The route board's lamps 600 + a frame's id.
// Regions AFTER: R1 1, R2 2, R3 3, X1 4, X2 5, X3 6 (sources). Doom's wall into R1: the gateway's soffit; into R2, R3:
// their strips' ceilings.
// The end (tools/ajarend.py; loop.zs, flood.zs): the old hall AFTER with MAP01's (0, 0) at (2560, -2880) (its gallery's
// west bay, the breach, at x 2560, y -2176..-2112, the passage to it x 2480..2544), the old cell, the watched cell and
// the capsule, the night room east of x 6000 AFTER; the true MAP01 NOW at MAP01's own place, its BLUE and GREEN leaning
// (two doors of a colour with the town's BLUE: a lookup by colour must find the town's), its YELLOW left out.
//   1 the start (the end's doors and places too); 2 the whole walk: the town's round (six door actions, the bus six
//   times), up the steps to the landing, then looptest.zs's walk from there (LoopTest.TakeOver: through the breach,
//   Seize, the old hall, the old cell, the capsule, the night room, the mouth, RED hung in 101, THE END, the level
//   left); MAP01's two doors watched every tic; 3 refusals; 4 views (screenshots, cfg); 5 round the bus at the four
//   times (task `map30-square`: the pockets x 1600..1776 and 2576..2752, y 656..896, the west one's outer part x
//   1536..1600, y 656..720, the strip behind the bus y 848..896, walked by real movement; the pockets' walls and the
//   lane's fence along y 896 run at); 6 the views of the houses round the square, the forecourt and the lane alone
//   (mode 4 takes them too, from its view 32 on).

class Map30Test : EventHandler
{
	const OFF = 8192;
	const AY = -8192;
	const WALKKEY = 0x1900;
	int tic, step, stepTic, mode;
	int checks, fails;
	bool finished;
	AjarHandler h;
	AjarThenHandler th;
	AjarLeakHandler lk;
	AjarDoor blue, yellow, pink;
	AjarDoor map01Blue, map01Green;         // the true MAP01's, leaning (ajarend.true_map01)
	Vector3 map01BlueAt, map01GreenAt;
	int map01Bad, lookupBad;                // tics MAP01's doors were not as they lean / a lookup by colour found another door
	string map01BadWhy;
	LoopTest lt;
	int handedAt;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "MAP30"; }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	void Done()
	{
		if (finished) return;
		finished = true;
		Console.Printf("AJARTEST map30Done=1 checks=%d failed=%d", checks, fails);
	}

	// --- the steps: each runs until it says it is over (Next); T() its tics so far ---------------------------------
	int T() { return tic - stepTic; }
	void Next() { step++; stepTic = tic + 1; Keys(); walking = false; wx.Clear(); wy.Clear(); wi = 0; }
	bool Upto(bool ok, int limit, string what, string info = "")
	{
		if (!ok && T() < limit) return false;
		Check(what, ok, info .. String.Format(" (%d tics)", T()));
		Next();
		return true;
	}

	// --- the place -----------------------------------------------------------------------------------------------
	static double Y(int t) { return t == AjarThen.T_THEN ? OFF : t == AjarThen.T_BEFORE ? 2 * OFF : t == AjarThen.T_AFTER ? AY : 0; }
	int TimeOf(Actor a) { return th.when.TimeOf(a.pos.xy); }
	string TN(int t) { return AjarMapCount.Name(t); }
	Sector SectorAt(double x, double y) { return level.PointInSector((x, y)); }
	double CZ(double x, double y) { Sector s = SectorAt(x, y); return s.ceilingplane.ZatPoint(s.centerspot); }
	AjarFrame F(int id) { return h.FindFrame(id); }
	Line L(int id) { return h.FindLine(id); }
	string Where(Actor mo) { return mo ? String.Format("(%.1f,%.1f,%.1f) %s", mo.pos.x, mo.pos.y, mo.pos.z, TN(TimeOf(mo))) : "none"; }
	// in place p (0 R0 with the shelter and the bus's strip, 1..3 R1..R3, 4..6 X1..X3) at time t
	bool InPlace(Actor a, int p, int t)
	{
		static const double x1[] = { 1664, 2048, 2048, 2048, 2480, 2528, 2592 };
		static const double x2[] = { 2688, 2560, 2400, 2496, 2800, 2848, 2848 };
		static const double y1[] = { 64, -1120, -1776, -2944, -256, -1008, -1776 };
		static const double y2[] = { 704, 44, -1120, -1776, 0, -752, -1456 };
		if (!a || TimeOf(a) != t) return false;
		double y = a.pos.y - Y(t);
		return a.pos.x > x1[p] && a.pos.x < x2[p] && y > y1[p] && y < y2[p];
	}
	bool Linked(int a, int b) { return L(a) && L(b) && L(a).getPortalDestination() == L(b); }
	bool Shut(int id) { return L(id) && !L(id).getPortalDestination(); }
	// Doom's wall into R1, R2, R3 AFTER: the gateway's ceiling (0 shut, 128 open), the strips' (0 shut, 512 open)
	double Gate(int n, int t = AjarThen.T_AFTER)
	{
		static const double gy[] = { 0, 56, -1128, -1784 };
		return CZ(n == 1 ? 2288 : 2224, gy[n] + Y(t));
	}
	string Gates() { return String.Format("walls AFTER %.0f %.0f %.0f; taken %x", Gate(1), Gate(2), Gate(3), lk.taken); }
	string Old(int id)
	{
		AjarFrame f = F(id);
		AjarDoor d = f ? f.door : null;
		if (!d) return String.Format("%d empty", id);
		return String.Format("%d %s%s %dy onto %d%s", id, d.IsOld() ? "old " : "", d.Label(), d.oldYears, d.args[0], d.oldShut ? " shut" : "");
	}
	bool OldIn(int id, AjarDoor of, int years, int far)
	{
		AjarFrame f = F(id);
		AjarDoor d = f ? f.door : null;
		return d && d.IsOld() && d.oldOf == of && d.oldYears == years && d.args[0] == far && !d.oldShut && Linked(id, far) && Linked(far, id);
	}
	int Tenants(int n, bool away)
	{
		int k = 0;
		for (int i = 0; i < lk.tenants.Size(); i++) if (lk.tenantRegion[i] == n && lk.isAway[i] == away) k++;
		return k;
	}
	string TenantsS() { return String.Format("tenants away R1 %d R2 %d R3 %d X1 %d X2 %d X3 %d", Tenants(1, true), Tenants(2, true), Tenants(3, true), Tenants(4, true), Tenants(5, true), Tenants(6, true)); }
	bool Spr(int id, name n) { AjarFrame f = F(id); return f && f.door && f.door.sprite == Actor.GetSpriteIndex(n); }
	string Sprite(int id) { AjarFrame f = F(id); return f && f.door ? String.Format("%d", f.door.sprite) : "-"; }
	string Lamp(int id) { Line l = L(id); return l ? TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) : "none"; }
	string Flat(double x, double y, bool ceiling = false) { return TexMan.GetName(SectorAt(x, y).GetTexture(ceiling ? Sector.ceiling : Sector.floor)); }

	// --- the player's controls, as roundtest.zs ---------------------------------------------------------------------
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
	void Front(Actor mo, int id, double back = 40)
	{
		Line l = L(id);
		AjarFrame f = F(id);
		if (!l || !f) { Info(String.Format("no frame %d", id)); return; }
		Vector2 m = l.v1.p + l.delta / 2;
		Vector2 n = (l.delta.y, -l.delta.x).Unit();
		if ((f.pos.xy - m) dot n < 0) n = -n;
		Pose(mo, m.x + n.x * back, m.y + n.y * back, VectorAngle(-n.x, -n.y));
	}
	int fwd;
	uint btn;
	Vector2 walkGoal;
	bool walking;
	Array<double> wx, wy;
	int wi;
	void Keys(int f = 0, uint b = 0) { fwd = f; btn = b; }
	void Go(double x, double y) { wx.Push(x); wy.Push(y); }
	bool Arrived() { return !walking && wi >= wx.Size(); }
	void Through(Actor mo, double x, double y, double ang) { Pose(mo, x, y, ang); Keys(WALKKEY); }
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp) return;
		if (!walking && wi < wx.Size()) { walkGoal = (wx[wi], wy[wi]); wi++; walking = true; }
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
		h.said = "";
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	void UseBy(Actor mo, int id) { h.said = ""; h.UseFrame(F(id), mo); }

	// --- the tic --------------------------------------------------------------------------------------------------
	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		th = AjarThenHandler.Get();
		lk = AjarLeakHandler.Get();
		if (!th || !th.ready || !lk || !lk.ready) return;
		tic++;
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			mode = CVar.GetCVar("ajar_autotest").GetInt();
			// the town's three doors by the frames they hang in; MAP01's two by their colours, leaning
			blue = F(105) ? F(105).door : null;
			yellow = F(126) ? F(126).door : null;
			pink = F(147) ? F(147).door : null;
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.IsOld() || d.frame) continue;
				if (d.args[1] == 2) map01Blue = d;
				else if (d.args[1] == 3) map01Green = d;
			}
			if (map01Blue) map01BlueAt = map01Blue.pos;
			if (map01Green) map01GreenAt = map01Green.pos;
			lt = LoopTest(EventHandler.Find("LoopTest"));
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			stepTic = 1;
		}
		WatchMap01Doors();
		if (mode == 1) Start(mo);
		else if (mode == 2) Walk(mo);
		else if (mode == 3) Refusals(mo);
		else if (mode == 4) Views(mo);
		else if (mode == 5) Lane(mo);
		else if (mode == 6 && T() % 70 == 0) SquareViews(mo, T() / 70);
		Drive(mo);
	}

	// (not by Testing(): LoopTest, which ends the walk, may have set the CVar to 0 first)
	override void WorldUnloaded(WorldEvent e)
	{
		if (!tic || finished || !(level.mapname ~== "MAP30")) return;
		if (mode == 2)
		{
			Check("levelLeftAtTheEnd", e.NextMap ~== "MAP30" && step == 22 && lt && lt.L && lt.L.phase == AjarLoop.ENDED,
				String.Format("next %s, step %d, at tic %d (%d after the end took over); the end's walk %s", e.NextMap, step, tic, tic - handedAt, lt ? lt.summary : "none"));
			Check("map01DoorsChangeNothingToTheEnd", map01Bad == 0 && lookupBad == 0, String.Format("%d tics; lookups %d tics; %s", map01Bad, lookupBad, map01BadWhy));
		}
		else Check("levelEndedEarly", false, String.Format("at tic %d, step %d", tic, step));
		Done();
		CVar.FindCVar("ajar_autotest").SetInt(0);       // MAP30's next is MAP30: not to start again
	}

	// --- MAP01's leaning BLUE and GREEN (the true MAP01, NOW) and the lookups by colour, every tic ----------------------
	// Leaning where they were, in no frame and in no hand, no old self of either; AjarHandler.DoorOf (the first door of a
	// colour in the thinkers' order: the order the things were spawned, the town's made first) finds the town's.
	bool OldOf(AjarDoor of)
	{
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next())) if (d.IsOld() && d.oldOf == of) return true;
		return false;
	}
	bool Leaning(AjarDoor d, Vector3 at) { return d && !d.frame && !d.carried && h.carried != d && d.pos == at && !d.bInvisible; }
	void WatchMap01Doors()
	{
		if (!h || !blue) return;
		string why = "";
		if (!Leaning(map01Blue, map01BlueAt)) why = why .. " MAP01's BLUE moved";
		if (!Leaning(map01Green, map01GreenAt)) why = why .. " MAP01's GREEN moved";
		if ((map01Blue && OldOf(map01Blue)) || (map01Green && OldOf(map01Green))) why = why .. " an old self of MAP01's";
		if (why != "") { map01Bad++; if (map01BadWhy == "") map01BadWhy = String.Format("at tic %d:%s", tic, why); }
		if (h.DoorOf(2) != blue || h.DoorOf(4) != yellow || h.DoorOf(6) != pink)
		{
			lookupBad++;
			if (map01BadWhy == "") map01BadWhy = String.Format("at tic %d: DoorOf found another door", tic);
		}
	}
	int CountColour(int c)
	{
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		int n = 0;
		while (d = AjarDoor(di.Next())) if (!d.IsOld() && d.args[1] == c) n++;
		return n;
	}

	// --- 1: the start ---------------------------------------------------------------------------------------------
	void Start(Actor mo)
	{
		if (step == 0 && T() == 1)
		{
			let w = th.when;
			Check("fourTimes", w.Has(AjarThen.T_NOW) && w.Has(AjarThen.T_THEN) && w.Has(AjarThen.T_BEFORE) && w.Has(AjarThen.T_AFTER) && w.AfterOpen() && w.OldDoors(),
				String.Format("args %d %d %d %d %d", w.args[0], w.args[1], w.args[2], w.args[3], w.args[4]));
			Check("timeBySpot", w.TimeOf((2200, -2900)) == AjarThen.T_NOW && w.TimeOf((2200, 900)) == AjarThen.T_NOW && w.TimeOf((2200, -2900 + OFF)) == AjarThen.T_THEN
				&& w.TimeOf((2200, 900 + 2 * OFF)) == AjarThen.T_BEFORE && w.TimeOf((2200, 900 + AY)) == AjarThen.T_AFTER && w.TimeOf((2200, -2900 + AY)) == AjarThen.T_AFTER,
				String.Format("%s %s %s %s", TN(w.TimeOf((2200, -2900))), TN(w.TimeOf((2200, -2900 + OFF))), TN(w.TimeOf((2200, 900 + 2 * OFF))), TN(w.TimeOf((2200, -2900 + AY)))));
			// where he stands: AFTER, in the shelter before its brass door, facing the square; a shotgun and two boxes by him
			int guns = 0, boxes = 0;
			let ii = ThinkerIterator.Create("Inventory");
			Inventory it;
			while (it = Inventory(ii.Next()))
			{
				if (it.owner || it.Distance2D(mo) > 128) continue;
				if (it is "Shotgun") guns++;
				else if (it is "ShellBox") boxes++;
			}
			Check("startAtTheShelterAfter", InPlace(mo, 0, AjarThen.T_AFTER) && abs(mo.pos.x - 2496) < 1 && abs(mo.pos.y - (536 + AY)) < 1 && abs(mo.angle - 180) < 1
				&& guns == 1 && boxes == 2, String.Format("%s facing %.0f; shotguns %d, shell boxes %d", Where(mo), mo.angle, guns, boxes));
			Check("doorsAtStart", blue && yellow && pink && blue.frame == F(105) && yellow.frame == F(126) && pink.frame == F(147) && Linked(105, 202) && Linked(126, 224) && Linked(147, 246),
				String.Format("BLUE %d YELLOW %d PINK %d", blue && blue.frame ? blue.frame.args[0] : 0, yellow && yellow.frame ? yellow.frame.args[0] : 0, pink && pink.frame ? pink.frame.args[0] : 0));
			// the old selves: BLUE hung NOW: AFTER; YELLOW hung THEN: NOW, AFTER; PINK hung BEFORE: THEN, NOW, AFTER
			Check("oldSelvesOpen", OldIn(165, blue, 40, 262) && OldIn(106, yellow, 40, 204) && OldIn(166, yellow, 80, 264) && OldIn(127, pink, 10, 226) && OldIn(107, pink, 50, 206)
				&& OldIn(167, pink, 90, 266), String.Format("%s; %s; %s; %s; %s; %s", Old(165), Old(106), Old(166), Old(127), Old(107), Old(167)));
			Check("noOtherOldSelves", !F(125).door && !F(145).door && !F(146).door && !F(108).door && !F(128).door && !F(168).door && !F(169).door && !F(170).door,
				String.Format("%s; %s; %s; %s", Old(125), Old(145), Old(146), Old(168)));
			Check("oldLeavesByAge", Spr(165, 'AJQ2') && Spr(166, 'AJE4') && Spr(167, 'AJE6') && Spr(127, 'AJO6') && Spr(106, 'AJQ4') && Spr(107, 'AJQ6'),
				String.Format("165 %s, 166 %s, 167 %s, 127 %s, 106 %s, 107 %s", Sprite(165), Sprite(166), Sprite(167), Sprite(127), Sprite(106), Sprite(107)));
			// the bus's line
			Check("busLinked", Linked(151, 251) && Linked(251, 151) && Linked(152, 252) && Linked(252, 152) && Linked(153, 253) && Linked(253, 153));
			Check("busSqueezes", L(500) != null);
			// the leak AFTER
			int nf = lk.frames.Size(), after = 0;
			for (int i = 0; i < nf; i++) if (w.TimeOf(lk.frames[i].pos.xy) == AjarThen.T_AFTER) after++;
			Check("leakFramesAfter", nf == 6 && after == 6, String.Format("%d frames, %d AFTER", nf, after));
			Check("leakAllTaken", lk.IsTaken(1) && lk.IsTaken(2) && lk.IsTaken(3) && lk.IsTaken(4) && lk.IsTaken(5) && lk.IsTaken(6), String.Format("taken %x sources %x", lk.taken, lk.sources));
			Check("wallsDownAfter", Gate(1) < 1 && Gate(2) < 1 && Gate(3) < 1, Gates());
			Check("wallsOpenAtOtherTimes", Gate(1, AjarThen.T_NOW) == 128 && Gate(1, AjarThen.T_THEN) == 128 && Gate(1, AjarThen.T_BEFORE) == 128
				&& Gate(2, AjarThen.T_NOW) == 512 && Gate(2, AjarThen.T_BEFORE) == 512 && Gate(3, AjarThen.T_THEN) == 512 && Gate(3, AjarThen.T_BEFORE) == 512);
			Check("tenantsHome", lk.tenants.Size() == 14 && Tenants(1, true) + Tenants(2, true) + Tenants(3, true) + Tenants(4, true) + Tenants(5, true) + Tenants(6, true) == 0, String.Format("%d tenants; ", lk.tenants.Size()) .. TenantsS());
			Check("stretchesLookDooms", Flat(2224, -700 + AY) ~== "FLOOR5_2" && Flat(2224, -1400 + AY) ~== "FLOOR6_2" && Flat(2224, -2400 + AY) ~== "RROCK09"
				&& Flat(2224, -1128 + AY, true) ~== "FLAT1" && Flat(2224, -1784 + AY, true) ~== "FLAT1",
				String.Format("%s %s %s; strips %s %s", Flat(2224, -700 + AY), Flat(2224, -1400 + AY), Flat(2224, -2400 + AY), Flat(2224, -1128 + AY, true), Flat(2224, -1784 + AY, true)));
			Check("squareNeverDooms", !(Flat(2000, 300 + AY) ~== "FLOOR5_2") && Flat(2000, 300 + AY) ~== Flat(2000, 300), Flat(2000, 300 + AY));
			// the rooms' ways out BEFORE, THEN and NOW, not AFTER; the open ground BEFORE only; the breach AFTER only
			bool ways = true;
			for (int t = 0; t < 4; t++)
				ways = ways && level.IsPointInLevel((2528, -264 + Y(t), 60)) == (t != AjarThen.T_AFTER) && level.IsPointInLevel((2464, -976 + Y(t), 120)) == (t != AjarThen.T_AFTER)
					&& level.IsPointInLevel((2500, -1690 + Y(t), 200)) == (t == AjarThen.T_BEFORE) && level.IsPointInLevel((2488, -2144 + Y(t), 200)) == (t == AjarThen.T_AFTER);
			Check("waysOutEarlierOpenGroundBeforeBreachAfter", ways && FloorAt((2528, -264)) == 48 && FloorAt((2580, -1616 + 2 * OFF)) == 144);
			// the end: its doors, its places, the breach open, no flood
			let lp = AjarLoop.Get();
			let fl = AjarFlood(EventHandler.Find("AjarFlood"));
			AjarDoor red = h.DoorOf(1);
			AjarDoor green = F(113) ? F(113).door : null;
			Check("endRedInOldCellOntoTheOldHall", red && CountColour(1) == 1 && red.frame == F(111) && red.args[0] == 261 && Linked(111, 261) && Linked(261, 111),
				red ? String.Format("RED in %d onto %d", red.frame ? red.frame.args[0] : 0, red.args[0]) : "no RED");
			Check("endGreenOldIn113OntoTheVault", green && green.IsOld() && green.oldColour == 3 && green.oldYears == 40 && Linked(113, 263) && Linked(263, 113), Old(113));
			Check("endPlaces", lp && lp.placed && lp.bLine && lp.breachSec && lp.slams.Size() == 3 && !lp.seized && lp.breachSec.CenterFloor() == 160 && lp.breachSec.CenterCeiling() == 224
				&& abs(lp.oldHallO.x - 2560) < 1 && abs(lp.oldHallO.y - (-2880 + AY)) < 1 && abs(lp.trueO.x) < 1 && abs(lp.trueO.y) < 1,
				lp ? String.Format("old hall (%.0f,%.0f), true cell (%.0f,%.0f), %d spots, breach %.0f..%.0f", lp.oldHallO.x, lp.oldHallO.y, lp.trueO.x, lp.trueO.y, lp.slams.Size(),
				lp.breachSec ? lp.breachSec.CenterFloor() : -1, lp.breachSec ? lp.breachSec.CenterCeiling() : -1) : "no AjarLoop");
			Check("endPassageThroughTheFront", FloorAt((2512, -2144 + AY)) == 160 && CZ(2512, -2144 + AY) == 256 && !level.IsPointInLevel((2512, -2144, 200)),
				String.Format("floor %.0f ceiling %.0f", FloorAt((2512, -2144 + AY)), CZ(2512, -2144 + AY)));
			Check("endNoFloodYet", fl && fl.placed && !fl.on && fl.redFar == 261 && fl.greenFar == 263, fl ? fl.Settings() : "no flood");
			// two doors of a colour: MAP01's BLUE and GREEN lean, no YELLOW of MAP01's (the pit's frame empty), the lookups find the town's
			Check("map01BlueAndGreenLean", Leaning(map01Blue, map01BlueAt) && Leaning(map01Green, map01GreenAt) && map01Blue.args[0] == 2696 && map01Green.args[0] == 0
				&& abs(map01Blue.pos.x - 1266) < 1 && abs(map01Blue.pos.y - 128) < 1 && abs(map01Green.pos.x - 754) < 1 && abs(map01Green.pos.y - 700) < 1,
				String.Format("BLUE (%.0f,%.0f) onto %d, GREEN (%.0f,%.0f) onto %d", map01Blue ? map01Blue.pos.x : 0, map01Blue ? map01Blue.pos.y : 0, map01Blue ? map01Blue.args[0] : -1,
				map01Green ? map01Green.pos.x : 0, map01Green ? map01Green.pos.y : 0, map01Green ? map01Green.args[0] : -1));
			Check("map01NoYellow", CountColour(4) == 1 && F(103) && !F(103).door && Shut(103) && L(2698) != null && L(2696) != null && L(212) == null && L(214) == null,
				String.Format("YELLOWs %d; %s", CountColour(4), Old(103)));
			Check("twoBluesOneLookup", CountColour(2) == 2 && CountColour(3) == 1 && h.DoorOf(2) == blue && h.DoorOf(4) == yellow && h.DoorOf(6) == pink && !OldOf(map01Blue) && !OldOf(map01Green),
				String.Format("BLUEs %d, GREENs %d (and the old one in 113)", CountColour(2), CountColour(3)));
			Next();
		}
		else if (step == 1 && T() == 40)
		{
			// the route board: lamps 1..3, the lines of a, b and c at each time
			Check("routeBoardAfter", Lamp(765) ~== "AJR12" && Lamp(766) ~== "AJR24" && Lamp(767) ~== "AJR36", Lamp(765) .. " " .. Lamp(766) .. " " .. Lamp(767));
			Check("routeBoardNow", Lamp(705) ~== "AJR12" && Lamp(706) ~== "AJR24" && Lamp(707) ~== "AJR36", Lamp(705) .. " " .. Lamp(706) .. " " .. Lamp(707));
			Check("routeBoardThen", Lamp(725) ~== "AJR10" && Lamp(726) ~== "AJR24" && Lamp(727) ~== "AJR36", Lamp(725) .. " " .. Lamp(726) .. " " .. Lamp(727));
			Check("routeBoardBefore", Lamp(745) ~== "AJR10" && Lamp(746) ~== "AJR20" && Lamp(747) ~== "AJR36", Lamp(745) .. " " .. Lamp(746) .. " " .. Lamp(747));
			Done();
			Next();
		}
	}

	// --- 2: the walk ----------------------------------------------------------------------------------------------
	// the bus: through squeeze and doorway at x, from time t to time u (out of the other end's squeeze, onto the strip)
	void Bus(Actor mo, double x, int t, int u, string what)
	{
		if (T() == 0) { Go(x, 640 + Y(t)); return; }
		if (T() > 0 && Arrived() && !fwd) { Through(mo, x, 680 + Y(t), 90); return; }
		Upto(TimeOf(mo) == u && mo.pos.y - Y(u) < 690, 600, what, Where(mo));
	}
	// from the square through the gateway into the forecourt (time t)
	void ToStreet(int t) { Go(2288, 200 + Y(t)); Go(2288, 20 + Y(t)); Go(2240, -200 + Y(t)); }
	void ToSquare(int t) { Go(2288, -100 + Y(t)); Go(2288, 20 + Y(t)); Go(2288, 300 + Y(t)); }
	void Walk(Actor mo)
	{
		switch (step)
		{
		case 0: Bus(mo, 2112, AjarThen.T_AFTER, AjarThen.T_NOW, "busAfterToNow"); break;
		case 1:     // 1. BLUE down, NOW, in a
			if (T() == 0) { Go(1952, 300); Go(1952, 140); }
			else if (Arrived() && T() < 1000) { Front(mo, 105); PressUse(mo); stepTic = tic - 1000; }
			else if (T() == 1001)
			{
				Check("blueTaken", h.carried == blue && !blue.frame && !F(165).door && Shut(165), h.said);
				Check("blueTakenFreesR1", !lk.IsTaken(1) && lk.IsTaken(2) && lk.IsTaken(3) && Gate(1) > 127 && Gate(2) < 1 && Tenants(1, true) == 3, Gates() .. "; " .. TenantsS());
				Next();
			}
			break;
		case 2:     // through the gateway, along R1 to b, through YELLOW's old self (forty years) into X2
			if (T() == 0) { ToStreet(AjarThen.T_NOW); Go(2100, -1068); }
			else if (Arrived() && !fwd) { Front(mo, 106, 30); Keys(WALKKEY); }
			if (T() > 0) Upto(InPlace(mo, 5, AjarThen.T_NOW) && mo.pos.x > 2580, 1500, "throughYellowOldSelfNowIntoX2", Where(mo));
			break;
		case 3:     // the chain: down into X1, before h1
			if (T() == 0) { Go(2600, -880); Go(2688, -800); Go(2688, -700); Go(2688, -220); Go(2740, -128); }
			else Upto(Arrived() && InPlace(mo, 4, AjarThen.T_NOW), 800, "dropIntoX1", Where(mo));
			break;
		case 4:     // 2. BLUE into h1, NOW
			if (T() == 0) { Front(mo, 108); PressUse(mo); }
			else
			{
				Check("blueHome", blue.frame == F(108) && !h.carried && Linked(108, 202) && OldIn(168, blue, 40, 262), h.said .. "; " .. Old(168));
				Check("blueHomeR1StaysFree", !lk.IsTaken(1) && Gate(1) > 127, Gates());
				Next();
			}
			break;
		case 5:     // out of X1 into the hall, the street, back to the square
			if (T() == 0) { Go(2528, -200); Go(2528, -320); Go(2380, -320); Go(2288, -320); ToSquare(AjarThen.T_NOW); }
			else Upto(Arrived() && InPlace(mo, 0, AjarThen.T_NOW), 1200, "outOfX1ToTheSquare", Where(mo));
			break;
		case 6: Bus(mo, 2240, AjarThen.T_NOW, AjarThen.T_THEN, "busNowToThen"); break;
		case 7:     // 3. YELLOW down, THEN, in b
			if (T() == 0) { ToStreet(AjarThen.T_THEN); Go(2100, -1068 + OFF); }
			else if (Arrived() && T() < 1000) { Front(mo, 126); PressUse(mo); stepTic = tic - 1000; }
			else if (T() == 1001)
			{
				Check("yellowTaken", h.carried == yellow && !yellow.frame && !F(106).door && !F(166).door && Shut(166) && Shut(106), h.said);
				Check("yellowTakenFreesR2", !lk.IsTaken(1) && !lk.IsTaken(2) && lk.IsTaken(3) && Gate(2) > 511 && Gate(3) < 1 && Tenants(2, true) == 2, Gates() .. "; " .. TenantsS());
				Next();
			}
			break;
		case 8:     // along to R2 and c, through PINK's old self (ten years) into X3
			if (T() == 0) { Go(2200, -1300 + OFF); Go(2100, -1724 + OFF); }
			else if (Arrived() && !fwd) { Front(mo, 127, 30); Keys(WALKKEY); }
			if (T() > 0) Upto(InPlace(mo, 6, AjarThen.T_THEN) && mo.pos.y - OFF > -1740, 1000, "throughPinkOldSelfThenIntoX3", Where(mo));
			break;
		case 9:     // the chain: down into X2, before h2
			if (T() == 0) { Go(2816, -1700 + OFF); Go(2816, -1420 + OFF); Go(2816, -980 + OFF); Go(2780, -880 + OFF); }
			else Upto(Arrived() && InPlace(mo, 5, AjarThen.T_THEN), 800, "dropIntoX2", Where(mo));
			break;
		case 10:    // 4. YELLOW into h2, THEN
			if (T() == 0) { Front(mo, 129); PressUse(mo); }
			else
			{
				Check("yellowHome", yellow.frame == F(129) && !h.carried && Linked(129, 224) && OldIn(109, yellow, 40, 204) && OldIn(169, yellow, 80, 264), h.said .. "; " .. Old(109) .. "; " .. Old(169));
				Next();
			}
			break;
		case 11:    // out of X2 by its passage onto the pavement, back to the square
			if (T() == 0) { Go(2560, -976 + OFF); Go(2380, -976 + OFF); Go(2288, -976 + OFF); ToSquare(AjarThen.T_THEN); }
			else Upto(Arrived() && InPlace(mo, 0, AjarThen.T_THEN), 1200, "outOfX2ToTheSquare", Where(mo));
			break;
		case 12: Bus(mo, 2368, AjarThen.T_THEN, AjarThen.T_BEFORE, "busThenToBefore"); break;
		case 13:    // 5. PINK down, BEFORE, in c
			if (T() == 0) { ToStreet(AjarThen.T_BEFORE); Go(2200, -1300 + 2 * OFF); Go(2100, -1724 + 2 * OFF); }
			else if (Arrived() && T() < 1000) { Front(mo, 147); PressUse(mo); stepTic = tic - 1000; }
			else if (T() == 1001)
			{
				Check("pinkTaken", h.carried == pink && !pink.frame && !F(127).door && !F(107).door && !F(167).door && Shut(167), h.said);
				Check("pinkTakenFreesR3", !lk.IsTaken(1) && !lk.IsTaken(2) && !lk.IsTaken(3) && Gate(3) > 511 && Tenants(3, true) == 2, Gates() .. "; " .. TenantsS());
				Next();
			}
			break;
		case 14:    // up the open ground into X3, before h3
			if (T() == 0) { Go(2380, -1616 + 2 * OFF); Go(2640, -1616 + 2 * OFF); Go(2720, -1520 + 2 * OFF); }
			else Upto(Arrived() && InPlace(mo, 6, AjarThen.T_BEFORE), 800, "upTheOpenGround", Where(mo));
			break;
		case 15:    // 6. PINK into h3, BEFORE
			if (T() == 0) { Front(mo, 150); PressUse(mo); }
			else
			{
				Check("pinkHome", pink.frame == F(150) && !h.carried && Linked(150, 246) && OldIn(130, pink, 10, 226) && OldIn(110, pink, 50, 206) && OldIn(170, pink, 90, 266),
					h.said .. "; " .. Old(130) .. "; " .. Old(110) .. "; " .. Old(170));
				Next();
			}
			break;
		case 16:    // down the open ground, back to the square
			if (T() == 0) { Go(2640, -1616 + 2 * OFF); Go(2380, -1616 + 2 * OFF); Go(2240, -1616 + 2 * OFF); Go(2240, -300 + 2 * OFF); ToSquare(AjarThen.T_BEFORE); }
			else Upto(Arrived() && InPlace(mo, 0, AjarThen.T_BEFORE), 1200, "downTheOpenGround", Where(mo));
			break;
		case 17: Bus(mo, 2368, AjarThen.T_BEFORE, AjarThen.T_THEN, "busBeforeToThen"); break;
		case 18: Bus(mo, 2240, AjarThen.T_THEN, AjarThen.T_NOW, "busThenToNow"); break;
		case 19: Bus(mo, 2112, AjarThen.T_NOW, AjarThen.T_AFTER, "busNowToAfter"); break;
		case 20:    // AFTER: the street free, along it to the safe deposit's steps and up them
			if (T() == 0)
			{
				Check("streetFreeAfter", !lk.IsTaken(1) && !lk.IsTaken(2) && !lk.IsTaken(3) && Gate(1) > 127 && Gate(2) > 511 && Gate(3) > 511, Gates());
				ToStreet(AjarThen.T_AFTER); Go(2240, -2500 + AY); Go(2440, -2500 + AY); Go(2440, -2144 + AY);
			}
			else Upto(Arrived() && InPlace(mo, 3, AjarThen.T_AFTER) && mo.pos.z > 159, 2000, "upTheStepsAfter", Where(mo));
			break;
		case 21:    // on the landing: the end's walk takes over (looptest.zs, LoopTest.TakeOver)
			if (T() == 0)
			{
				Pose(mo, 2440, -2144 + AY, 0);         // (stopped there: walked on, he would slide off its north edge)
				Check("map01DoorsChangeNothingInTheRound", map01Bad == 0 && lookupBad == 0 && !OldOf(map01Blue) && !OldOf(map01Green),
					String.Format("%d tics; lookups %d tics; %s", map01Bad, lookupBad, map01BadWhy));
				Check("theEndTakesOver", lt != null && !lt.onMap30 && AjarLoop.Get() && !AjarLoop.Get().seized, Where(mo));
				if (lt) lt.TakeOver();
				handedAt = tic;
				Next();
			}
			break;
		case 22:    // the end's walk, to THE END and the level left (WorldUnloaded)
			if (T() == 3000) Check("theEndReached", false, Where(mo) .. (lt ? String.Format(", the end's walk at its step %d", lt.st) : ""));
			break;
		}
	}

	// --- 3: refusals ----------------------------------------------------------------------------------------------
	void Refusals(Actor mo)
	{
		switch (step)
		{
		case 0:     // an old self AFTER standing open: rusted, with its years once in a while
			if (T() == 0) { h.oldSaidAt = 0; Front(mo, 166); PressUse(mo); }
			else if (T() == 1)
			{
				Check("rustedEightyYears", h.said == "Rusted to its frame. Eighty years." && F(166).door && F(166).door.IsOld(), h.said);
				PressUse(mo);
			}
			else if (T() == 2)
			{
				Check("rustedQuietBetween", h.said == "Rusted to its frame." && F(166).door, h.said);
				h.oldSaidAt = 0; Front(mo, 165); PressUse(mo);
			}
			else if (T() == 3)
			{
				Check("rustedFortyYears", h.said == "Rusted to its frame. Forty years.", h.said);
				h.oldSaidAt = 0; Front(mo, 167); PressUse(mo);
			}
			else if (T() == 4)
			{
				Check("rustedNinetyYears", h.said == "Rusted to its frame. Ninety years.", h.said);
				h.oldSaidAt = 0; Front(mo, 106); PressUse(mo);
			}
			else if (T() == 5)
			{
				Check("rustedNowAsEver", h.said == "Rusted to its frame." && F(106).door.IsOld(), h.said);
				h.oldSaidAt = 0; Front(mo, 127); PressUse(mo);
			}
			else if (T() == 6)
			{
				Check("rustedThenAsEver", h.said == "Rusted to its frame." && F(127).door.IsOld(), h.said);
				Next();
			}
			break;
		case 1:     // YELLOW in hand (down THEN): a later time's door keeps it out of a THEN and BEFORE; h1 refuses it
			if (T() == 0) { Front(mo, 126); PressUse(mo); }
			else if (T() == 1) { Check("yellowInHand", h.carried == yellow, h.said); Front(mo, 125); PressUse(mo); }
			else if (T() == 2)
			{
				Check("laterDoorBlocksThen", h.carried == yellow && !F(125).door && h.said.IndexOf("at a later time") >= 0, h.said);
				Front(mo, 145); PressUse(mo);
			}
			else if (T() == 3)
			{
				Check("laterDoorBlocksBefore", h.carried == yellow && !F(145).door && h.said.IndexOf("at a later time") >= 0, h.said);
				Front(mo, 108); PressUse(mo);
			}
			else if (T() == 4)
			{
				Check("h1RefusesYellow", h.carried == yellow && !F(108).door && h.said.IndexOf("and no other") >= 0, h.said);
				Through(mo, 2240, 680 + OFF, 90);
			}
			else if (T() == 60)
			{
				Check("squeezeStopsYellow", TimeOf(mo) == AjarThen.T_THEN && mo.pos.y - OFF < 760 && h.carried == yellow, Where(mo));
				Through(mo, 2368, 680 + OFF, 90);
			}
			else if (T() == 120)
			{
				Check("squeezeStopsYellowBus3", TimeOf(mo) == AjarThen.T_THEN && mo.pos.y - OFF < 760 && h.carried == yellow, Where(mo));
				Front(mo, 126); PressUse(mo);          // YELLOW back
			}
			else if (T() == 121) { Check("yellowBack", yellow.frame == F(126) && OldIn(166, yellow, 80, 264), h.said); Next(); }
			break;
		case 2:     // PINK in hand (down BEFORE): h2 refuses it, the squeeze stops it
			if (T() == 0) { Front(mo, 147); PressUse(mo); }
			else if (T() == 1) { Check("pinkInHand", h.carried == pink, h.said); Front(mo, 109); PressUse(mo); }
			else if (T() == 2)
			{
				Check("h2RefusesPink", h.carried == pink && !F(109).door && h.said.IndexOf("and no other") >= 0, h.said);
				Front(mo, 149); PressUse(mo);
			}
			else if (T() == 3)
			{
				Check("h2BeforeRefusesPink", h.carried == pink && !F(149).door && h.said.IndexOf("and no other") >= 0, h.said);
				Through(mo, 2368, 680 + 2 * OFF, 90);
			}
			else if (T() == 60)
			{
				Check("squeezeStopsPink", TimeOf(mo) == AjarThen.T_BEFORE && mo.pos.y - 2 * OFF < 760 && h.carried == pink, Where(mo));
				Front(mo, 147); PressUse(mo);
			}
			else if (T() == 61) { Check("pinkBack", pink.frame == F(147) && OldIn(167, pink, 90, 266), h.said); Next(); }
			break;
		case 3:     // BLUE in hand (down NOW): the bus's squeeze stops it too
			if (T() == 0) { Front(mo, 105); PressUse(mo); }
			else if (T() == 1) { Check("blueInHand", h.carried == blue, h.said); Through(mo, 2112, 680, 90); }
			else if (T() == 60)
			{
				Check("squeezeStopsBlue", TimeOf(mo) == AjarThen.T_NOW && mo.pos.y < 760 && h.carried == blue, Where(mo));
				Front(mo, 105); PressUse(mo);
			}
			else if (T() == 61) { Check("blueBack", blue.frame == F(105) && OldIn(165, blue, 40, 262) && lk.IsTaken(1), h.said); Done(); Next(); }
			break;
		}
	}

	// --- 5: round the bus at each time (real movement) ------------------------------------------------------------
	// AFTER, NOW, THEN, BEFORE in turn (he is set down in the square at each): into the west pocket (x 1600..1776, y
	// 656..896), its outer part (x 1536..1600, y 656..720), along the strip behind the bus (y 848..896) to the east
	// pocket (x 2576..2752), by the shelter back to the square; then at each of RUNS he runs at a wall or at the lane's
	// fence (y 896) for 35 tics and must stay behind the bus or in a pocket, at that time (no doorway taken, the lane
	// not entered).
	static int LaneTime(int i) { return i == 0 ? AjarThen.T_AFTER : i == 1 ? AjarThen.T_NOW : i == 2 ? AjarThen.T_THEN : AjarThen.T_BEFORE; }
	static string LaneName(int i) { return i == 0 ? "After" : i == 1 ? "Now" : i == 2 ? "Then" : "Before"; }
	bool InBox(Actor mo, int t, double x1, double y1, double x2, double y2)
	{
		double y = mo.pos.y - Y(t);
		return TimeOf(mo) == t && mo.pos.x > x1 && mo.pos.x < x2 && y > y1 && y < y2;
	}
	// behind the bus or in a pocket (or the west one's outer part) at time t: south of the lane's fence
	bool Behind(Actor mo, int t)
	{
		if (TimeOf(mo) != t) return false;
		double x = mo.pos.x, y = mo.pos.y - Y(t);
		if (x <= 1536 || x >= 2752 || y <= 656 || y >= 896) return false;
		return x > 1600 || y < 720;
	}
	// what stands in the lane, the pockets and the strip behind the bus at time t: lamps (Column) only, two but AFTER
	string LaneThings(int t, out int lamps, out int others)
	{
		lamps = 0; others = 0;
		string what = "";
		let ai = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(ai.Next()))
		{
			if (a.player || TimeOf(a) != t) continue;
			double x = a.pos.x, y = a.pos.y - Y(t);
			if (x < 1536 || x > 2816 || y < 656 || y > 1170 || (y < 848 && x > 1776 && x < 2576)) continue;
			if (a is "Column") lamps++;
			else { others++; what = what .. " " .. a.GetClassName(); }
		}
		return String.Format("lamps %d, others %d%s", lamps, others, what);
	}
	static const double RUN_X[] = { 1700, 2176, 2660, 1630, 1650, 2700, 1570, 1570, 1640, 2720 };
	static const double RUN_Y[] = { 860, 870, 860, 870, 800, 800, 690, 690, 700, 700 };
	static const double RUN_A[] = { 90, 90, 90, 135, 180, 0, 180, 90, 270, 270 };
	static const string RUN_N[] = { "FenceWest", "FenceMiddle", "FenceEast", "FenceCorner", "WestPocketWall", "EastPocketWall",
		"OuterPartWest", "OuterPartNorth", "WestPocketSouthWall", "EastPocketSouthWall" };
	const RUNS = 10;
	const LANE_STEPS = 6 + RUNS;
	void Lane(Actor mo)
	{
		int i = step / LANE_STEPS, k = step % LANE_STEPS;
		if (i >= 4)
		{
			if (!finished) Done();
			return;
		}
		int t = LaneTime(i);
		double dy = Y(t);
		string n = LaneName(i);
		if (k == 0)
		{
			Pose(mo, 1720, 600 + dy, 90);
			int lamps, others;
			string s = LaneThings(t, lamps, others);
			Check("laneThings" .. n, lamps == (t == AjarThen.T_AFTER ? 0 : 2) && others == 0, s);
			Next();
		}
		else if (k == 1)
		{
			if (T() == 0) { Go(1700, 720 + dy); Go(1690, 800 + dy); }
			else Upto(Arrived() && InBox(mo, t, 1600, 656, 1776, 896), 600, "roundWestPocket" .. n, Where(mo));
		}
		else if (k == 2)
		{
			if (T() == 0) { Go(1640, 690 + dy); Go(1568, 690 + dy); }
			else Upto(Arrived() && InBox(mo, t, 1536, 656, 1600, 720), 600, "roundOuterPart" .. n, Where(mo));
		}
		else if (k == 3)
		{
			if (T() == 0) { Go(1690, 700 + dy); Go(1690, 872 + dy); Go(2176, 872 + dy); }
			else Upto(Arrived() && InBox(mo, t, 1776, 848, 2576, 896), 900, "roundBehindTheBus" .. n, Where(mo));
		}
		else if (k == 4)
		{
			if (T() == 0) { Go(2660, 872 + dy); Go(2690, 760 + dy); }
			else Upto(Arrived() && InBox(mo, t, 2576, 656, 2752, 896), 600, "roundEastPocket" .. n, Where(mo));
		}
		else if (k == 5)
		{
			if (T() == 0) { Go(2630, 620 + dy); Go(2560, 560 + dy); }   // short of mid-square: AFTER a stranger may stand there
			else Upto(Arrived() && InPlace(mo, 0, t), 900, "roundBackToTheSquare" .. n, Where(mo));
		}
		else
		{
			int r = k - 6;
			if (T() == 0) { Pose(mo, RUN_X[r], RUN_Y[r] + dy, RUN_A[r]); Keys(WALKKEY); }
			else if (T() == 35)
			{
				Check("runAt" .. RUN_N[r] .. n, Behind(mo, t), Where(mo));
				Next();
			}
		}
	}

	// --- 4: views (the cfg's screenshot every 70 tics) ------------------------------------------------------------
	void Views(Actor mo)
	{
		if (T() % 70 != 0) return;
		int v = T() / 70;
		if (v == 0) Pose(mo, 2496, 536 + AY, 180);                    // 0 the start: the square AFTER from the brass door
		else if (v == 1) Pose(mo, 2288, 320 + AY, 270);                // 1 the gateway AFTER: Doom's wall (the soffit down)
		else if (v == 2) Pose(mo, 1952, 330 + AY, 270);                // 2 frame a AFTER: BLUE's old self, forty years
		else if (v == 3) Pose(mo, 2300, -300 + AY, 250);               // 3 R1 AFTER taken: Doom's; b's old self; R2's wall
		else if (v == 4) Pose(mo, 2300, -1300 + AY, 250);              // 4 R2 AFTER taken: c's old self; R3's wall
		else if (v == 5) Pose(mo, 2240, -2200 + AY, 300);              // 5 R3 AFTER taken: the safe deposit's front, the steps
		else if (v == 6) Pose(mo, 2300, -300, 250);                    // 6 R1 NOW
		else if (v == 7) Pose(mo, 2300, -1300, 250);                   // 7 R2 NOW
		else if (v == 8) Pose(mo, 2240, -2200, 300);                   // 8 R3 NOW
		else if (v == 9) Pose(mo, 2300, -300 + OFF, 250);              // 9 R1 THEN
		else if (v == 10) Pose(mo, 2300, -1300 + OFF, 250);            // 10 R2 THEN
		else if (v == 11) Pose(mo, 2240, -2200 + OFF, 300);            // 11 R3 THEN
		else if (v == 12) Pose(mo, 2300, -300 + 2 * OFF, 250);         // 12 R1 BEFORE
		else if (v == 13) Pose(mo, 2300, -1300 + 2 * OFF, 250);        // 13 R2 BEFORE
		else if (v == 14) Pose(mo, 2200, -1680 + 2 * OFF, 20);         // 14 BEFORE: the open ground up to X3
		else if (v == 15) Pose(mo, 2240, -2200 + 2 * OFF, 300);        // 15 R3 BEFORE
		else if (v == 16) Pose(mo, 2510, -128, 0);                     // 16 X1 NOW: from its far side to h1
		else if (v == 17) Pose(mo, 2560, -880, 0);                     // 17 X2 NOW
		else if (v == 18) Pose(mo, 2720, -1740, 90);                   // 18 X3 NOW
		else if (v == 19) Pose(mo, 2780, -128 + AY, 180);              // 19 X1 AFTER: Doom's, BLUE's old self open in its far side
		else if (v == 20) Pose(mo, 2176, 540, 90, -12);                // 20 the bus NOW: doors 1 and 2, their plates
		else if (v == 21) Pose(mo, 2304, 540 + OFF, 90, -12);          // 21 the bus THEN: doors 2 and 3
		else if (v == 22) Pose(mo, 2288, 120, 90);                     // 22 the square NOW from the gateway
		else if (v == 23)                                              // the doors home by script: AFTER all free
		{
			UseBy(mo, 105); UseBy(mo, 108);
			UseBy(mo, 126); UseBy(mo, 129);
			UseBy(mo, 147); UseBy(mo, 150);
			Info(String.Format("views: freed; %s", Gates()));
			Pose(mo, 2288, 320 + AY, 270);                             // 23 the gateway AFTER, open
		}
		else if (v == 24) Pose(mo, 2300, -300 + AY, 250);              // 24 R1 AFTER freed
		else if (v == 25) Pose(mo, 2300, -1300 + AY, 250);             // 25 R2 AFTER freed
		else if (v == 26) Pose(mo, 2300, -2600 + AY, 60);              // 26 R3 AFTER freed: the steps up to the breach
		else if (v == 27) Pose(mo, 2440, -2150 + AY, 0);               // 27 the breach's passage from the landing
		else if (v == 28) Pose(mo, 2680, -2144 + AY, 0);               // 28 the gallery from inside (onto it: Seize)
		else if (v == 29) Pose(mo, 2760, -2200 + AY, 300, 12);         // 29 the hall from the gallery
		else if (v == 30) Pose(mo, 2700, -2144 + AY, 180);             // 30 the breach shut, from the gallery
		else if (v == 31) Pose(mo, 2820, -2560 + AY, 180);             // 31 RED's far side from the hall floor
		else if (v >= 32) SquareViews(mo, v - 32);
	}

	// --- 4 (from view 32) and 6 (these alone): the houses round the square, the lane seen behind the bus (task
	// `map30-square`): at AFTER (the doors home by script: R1 free), NOW and THEN the same eighteen, BEFORE four, and
	// his spot AFTER with R1 taken again (BLUE back in a) last. Time 0 AFTER, 1 NOW, 2 THEN, 3 BEFORE
	static const double SV_X[] = { 2150, 1700, 2360, 1700, 2360, 2224, 2070, 2224, 1690, 1630, 2730, 2730, 2680, 1800, 2540, 1740, 2180, 2470 };
	static const double SV_Y[] = { 520, 620, 620, 110, 110, -150, -230, -700, 872, 860, 872, 860, 800, 864, 872, 880, 950, 1040 };
	static const double SV_A[] = { 270, 316, 234, 38, 142, 90, 40, 90, 0, 330, 180, 215, 205, 20, 200, 228, 145, 60 };
	static const double SV_P[] = { 0, 0, 0, 0, 0, 0, 0, 0, 0, -6, 0, -6, -14, 0, -8, -10, 0, 0 };
	// his spot; the square's four corners across it (north-west, north-east, south-west, south-east); the forecourt at
	// the gateway under the houses; its south-west corner to the north-east; the street further south; the west pocket
	// along the strip behind the bus; the west pocket across the bus's front end at the houses; the east pocket along
	// the strip; the east pocket across the bus's back end; by the bus's back end (the arcade's front behind its corner);
	// the strip behind the bus along the fence; the strip back over the bus at the houses; the west house's
	// north end from the west pocket; in the lane (not his to stand in): a bench at a slant, the depot's gate and the wicket
	const SV_N = 18;
	static const int SV_BEFORE[] = { 0, 5, 13, 1 };
	void SquareViews(Actor mo, int k)
	{
		if (k == 0)
		{
			let lp = AjarLoop.Get();
			Info(String.Format("views: BLUE %d; %s; seized %d, the breach shut %d", blue.frame ? blue.frame.args[0] : 0, Gates(), lp && lp.seized, lp && lp.breachShut));
			if (mode == 6)                  // (mode 4 freed them at view 23)
			{
				UseBy(mo, 105); UseBy(mo, 108);
				UseBy(mo, 126); UseBy(mo, 129);
				UseBy(mo, 147); UseBy(mo, 150);
				Info(String.Format("views: freed; %s", Gates()));
			}
		}
		int n = 3 * SV_N + 4;
		int t, i;
		if (k < 3 * SV_N) { t = k / SV_N; i = k % SV_N; }
		else if (k < n) { t = 3; i = SV_BEFORE[k - 3 * SV_N]; }
		else if (k == n)
		{
			UseBy(mo, 108); UseBy(mo, 105);             // BLUE back in a: R1 taken AFTER, the gateway's soffit down
			Info(String.Format("views: BLUE back in a; %s", Gates()));
			Pose(mo, SV_X[0], SV_Y[0] + AY, SV_A[0]);
			return;
		}
		else { Done(); return; }
		Pose(mo, SV_X[i], SV_Y[i] + Y(LaneTime(t)), SV_A[i], SV_P[i]);
	}
}
