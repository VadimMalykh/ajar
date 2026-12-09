// The rig lab's checks (map RIG, tools/map_rig.py; crew.zs, rig.zs; the model tools/puzzle34.py; PLAN.md, "The rig
// lab (built 2026-12-09)"). MAP=RIG MODE=n tools/smoke.sh, n:
//  1  views for screenshots (tools/smoke_RIG_1.cfg shoots at the level tics printed as "view n at t="): N with the
//     board and E's figure; the gap with F and the stair; M towards s; the booth; the north gallery's clocked
//     doorway with P4's figure THEN beyond it; THEN's cross-walk and balcony; F's board by time door 1; and (2026-12-09)
//     the names: N's west wall square on and from the landing, both boards close, each post's plate and lamp from
//     where one comes to it. Its checks: the name plates and their lamps, the boards' lamps on their rows (Plates).
//  3  the solution, answer "X = P1 P4, Z = P5 P3, Y = P2": the first visit (go 1 walks over on the figures' work and
//     is refused at the way on), into the box and the plate that forgets; then go 1 holds E and walks over; go 2
//     (X) holds P1 and, THEN, P4; go 3 (Z) leaves the box in the same second as X's self and holds P5 and P3; go 4
//     (Y) holds P2 and leaves by the way on. The lamps of both boards on the way.
//  4  an answer of the other family: go 2 holds P1 and P2, go 3 P4 (it climbs late), go 4 P5 and P3 and leaves by
//     the way on.
//  5  three selves fail: go 1 E, go 2 P1 P4, go 3 P5 P3; P2 held by its figure, the way on stays shut and says so;
//     go 4 goes back into the box: the fifth go is refused.
//  6  the watch: go 2 holds P5 and throws b at 0:28.6 instead of 0:26; go 1's self comes onto b1 when it rose before
//     and it is down: the universe ends.
//  7  a post left: as 4, but go 1 steps off E at 0:06; E red on both boards; at 1:02 the other five are paid and the
//     way on stays shut: "Not yet: one post was left before its time was out."
//  8  the plate after the last go (PLAN.md, "MAP34: the rig's dead end after the plate that forgets"): in along the
//     way in's middle; where he is at the first tic the room is on (off the ledge: in the air or on the room's floor)
//     and the place kept as the first entry; once he stands, a walk west for a second (the room stays on); then
//     MODE 5's three goes and the refused fifth; the plate that forgets: where it puts him (the room's floor, not the
//     way in's), a walk west for a second from there (the room on, not won, every hall door into the box), and east
//     onto N until E's figure comes at 0:03.
// The map (tools/map_rig.py's docstring): N y 896..1472 x 0..544 (the neck x -32..0, y 960..1088, the lip of the
// drop at x -32), the landing about (60, 1024), E at (40, 1120); b1 x 192..320; M y 128..576; s at x 704..784, y 448..512; Q x 784..1280; b2 x 1136..1264; F y 896..1472 x 864..1408,
// time door 1 at (1408, 1152..1216), W at (1408..1424, 960..1024); the stair x 960..1280, y 1344..1472, its foot
// west; the north gallery y 1472..1600 (96), P1 (1376, 1536), cdN at x 32..96; the south gallery y 0..128, P5 (320,
// 40), the span x 544..864, cdS at x 32..96; the east part x 1280..1408 to y 896, P3 (1344, 856); the booth x
// 880..1104, y 656..880 (-32), P2 (912, 704), x at (1024..1088, 880); THEN y + 4096, the cross-walk x 0..128, P4 on
// the balcony at (384, 4896), time door 8 at (0, 4480..4544); the box x 1760..1952, y 1088..1280.

class RigTest : EventHandler
{
	const FOOT = 8;
	const THEN_Y = 2448;            // a point is THEN north of this
	const OFF = 4096;
	// where the room stands and its ids (MAP34 drives Solution in its own copy of the room: map34.zs, Map34Test); set
	// before the first tic, else the lab's: the hall's south-west corner, THEN's shift and line, the fight number, the
	// causes' tids a b c d, the shutters' tags s and x, the way on's
	Vector2 o;
	double offY, thenLine, oz;         // (oz: the room's floor; heights below are over it)
	int fight, causeA, tagS, tagX, tagWay;
	Vector2 P(double x, double y) { return (o.x + x, o.y + y); }
	Vector2 T(double x, double y) { return (o.x + x, o.y + Shift() + y); }
	double Shift() { return offY ? offY : OFF; }
	double ThenY() { return thenLine ? thenLine : THEN_Y; }
	int K() { return fight ? fight : 1; }
	int WayTag() { return tagWay ? tagWay : 23; }
	int tic, checks, fails, step;
	AjarTimeHandler th;
	AjarThenHandler tn;
	AjarHandler h;
	AjarThenCause ca, cb, cc, cd;   // a the stair (E), b b1 (P5), c b2 (P1), d the span (P4, THEN)
	AjarShutter sS, sX;
	AjarCrewWay way;
	AjarPost pE, p1, p5, p4, p2, p3;
	AjarCrewBoard bN, bF;
	Array<AjarRigPlate> namePlates, testPlates;     // the posts' (by args[0] 1..6, in the thinkers' order) and TEST RIG's
	int legKey, legNow, legAt;
	int pdxSeen, pdxAt, viewN, lastGo, outX, outMe, figsAt, refusedAt;
	bool said1, said2;

	int Mode() { return CVar.GetCVar("ajar_autotest").GetInt(); }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	void Tally() { Info(String.Format("checks %d, failed %d", checks, fails)); }

	double FZ(double x, double y) { Sector s = level.PointInSector(P(x, y)); return s.floorplane.ZAtPoint(s.centerspot) - oz; }   // (room coordinates)
	double Stair() { return FZ(1260, 1420); }
	double B1() { return FZ(256, 700); }
	double B2() { return FZ(1200, 700); }
	double Span() { return FZ(704, 64); }
	double SOpen() { return sS ? sS.Opened() : -1; }
	double XOpen() { return sX ? sX.Opened() : -1; }

	void Go(Actor mo, double x, double y, double ang, double pit = 0)       // (room coordinates)
	{
		mo.SetOrigin((o.x + x, o.y + y, FZ(x, y) + oz), false);
		mo.angle = ang;
		mo.pitch = pit;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
	}
	void Walk(Actor mo, Vector2 v) { mo.vel.xy = v; }
	void Stand(Actor mo) { mo.vel.xy = (0, 0); }
	bool To(Actor mo, Vector2 p, double speed = FOOT)
	{
		Vector2 d = p - mo.pos.xy;
		double n = d.Length();
		if (n <= speed) { mo.vel.xy = (0, 0); return true; }
		mo.angle = VectorAngle(d.x, d.y);
		mo.vel.xy = d / n * speed;
		return false;
	}
	bool Leg(int n, int key)
	{
		if (key != legKey) { legKey = key; legNow = 0; legAt = th.ot; }
		return legNow == n;
	}
	void Next() { legNow++; legAt = th.ot; }
	void Leg2(Actor mo, int n, int key, Vector2 p) { if (Leg(n, key) && To(mo, p)) Next(); }
	void Wait(int n, int key, bool done) { if (Leg(n, key) && done) Next(); }
	// through a clocked doorway: north from the north gallery into THEN, south from THEN into the south gallery
	void North(Actor mo, int n, int key) { if (!Leg(n, key)) return; if (mo.pos.y > ThenY()) Next(); else { mo.angle = 90; Walk(mo, (0, FOOT)); } }
	void South(Actor mo, int n, int key) { if (!Leg(n, key)) return; if (mo.pos.y < ThenY()) Next(); else { mo.angle = 270; Walk(mo, (0, -FOOT)); } }

	int GoNum() { return th.goes ? th.takes.Size() : 0; }
	AjarGhost Self(int i) { return i < th.ghosts.Size() ? th.ghosts[i] : null; }
	string Said() { return h.said; }
	bool SaidStarts(string s) { return h.said.IndexOf(s) == 0; }
	bool SaidHas(string s) { return h.said.IndexOf(s) >= 0; }
	bool InBox(Actor a) { int k, b; [k, b] = th.Where(a.pos.xy); return k == K() && b > 0; }
	bool BoxShut() { Line l = h.FindLine(th.BoxLine(K(), 1)); return l && (l.flags & Line.ML_BLOCKING); }
	bool Later(Actor a) { return a && a.Translation == Translation.GetID('AjarLater'); }
	bool AtSpot(Actor a, AjarPost p) { return a && p && (a.pos.xy - p.pos.xy).Length() < 1 && abs(a.angle - p.angle) < 1; }
	string Posts() { return String.Format("posts E%d P1%d P5%d P4%d P2%d P3%d", pE.state, p1.state, p5.state, p4.state, p2.state, p3.state); }
	bool AllPaid() { return pE.state == 4 && p1.state == 4 && p5.state == 4 && p4.state == 4 && p2.state == 4 && p3.state == 4; }
	// the lamps of a board, rows 1..6 (rig.zs: 0 dark, 1 white, 2 green, 3 red, 4 grey)
	string Lamps(AjarCrewBoard b)
	{
		if (!b) return "none";
		string s = "";
		for (int i = 1; i <= 6; i++) s = s .. String.Format("%d", b.LampOf(i));
		return s;
	}
	// the posts' own lamps on their name plates, posts 1..6 (rig.zs: the same frames as the boards' rows; 9 none)
	string PlateLamps()
	{
		string s = "";
		for (int n = 1; n <= 6; n++)
		{
			int f = 9;
			for (int j = 0; j < namePlates.Size(); j++) if (namePlates[j].args[0] == n) f = namePlates[j].LampFrame();
			s = s .. String.Format("%d", f);
		}
		return s;
	}
	bool BoardsRead(string want) { return Lamps(bN) == want && Lamps(bF) == want && PlateLamps() == want; }
	string BoardInfo() { return String.Format("N %s F %s plates %s %s", Lamps(bN), Lamps(bF), PlateLamps(), Posts()); }

	// The name plates (PLAN.md, "MAP34: Vadim's play notes of 2026-12-09"): one for each post, at its post's time
	// (P4's THEN, the rest NOW), within 160 of its spot, showing its post's frame, with its own lamp beside it at the
	// same time; the two plates TEST RIG, frame A, no lamp. And each board's lamps on their rows: lamp n's middle
	// within row n's letters (rig.zs's constants, as gfx_rig.py draws them), at the board's right end.
	void Plates()
	{
		string bad = "";
		for (int n = 1; n <= 6; n++)
		{
			int k = 0;
			AjarRigPlate pl;
			for (int j = 0; j < namePlates.Size(); j++) if (namePlates[j].args[0] == n) { k++; pl = namePlates[j]; }
			AjarPost p = th.CrewPost(n);
			bool ok = k == 1 && p && pl.frame == n && (pl.pos.y > ThenY()) == (p.pos.y > ThenY()) && pl.Distance2D(p) <= 160
				&& pl.lamp && (pl.lamp.pos.y > ThenY()) == (p.pos.y > ThenY()) && pl.Distance2D(pl.lamp) <= 64;
			if (!ok) bad = bad .. String.Format(" post %d: %d plates, frame %d, %.0f from its spot, lamp %d;", n, k, pl ? pl.frame : -1,
				pl && p ? pl.Distance2D(p) : -1, (pl && pl.lamp) ? 1 : 0);
		}
		bool tests = testPlates.Size() == 2;
		for (int j = 0; j < testPlates.Size(); j++) tests = tests && testPlates[j].frame == 0 && !testPlates[j].lamp;
		Check("namePlatesAtTheirPostsWithLamps", bad == "" && tests, bad .. String.Format(" test plates %d", testPlates.Size()));
		bad = "";
		for (int b = 0; b < 2; b++)
		{
			AjarCrewBoard bd = b ? bF : bN;
			if (!bd || bd.lamps.Size() != 6) { bad = bad .. " a board without its six lamps;"; continue; }
			double sc = bd.scale.x;
			Vector2 right = (cos(bd.angle + 90), sin(bd.angle + 90));
			for (int i = 0; i < 6; i++)
			{
				let l = bd.lamps[i];
				double down = (bd.pos.z + AjarCrewBoard.H * sc - (l.pos.z + AjarCrewBoard.LAMP_D * sc / 2)) / sc;
				double across = (l.pos.xy - bd.pos.xy) dot right / sc + AjarCrewBoard.W / 2;
				double top = AjarCrewBoard.ROW0 + AjarCrewBoard.ROW_H * i;
				if (down < top || down > top + 10 || abs(across - AjarCrewBoard.LAMP_X) > 1 || across + AjarCrewBoard.LAMP_D / 2 > AjarCrewBoard.W)
					bad = bad .. String.Format(" board %d row %d: lamp %.1f down, %.1f across;", b, i + 1, down, across);
			}
		}
		Check("boardLampsOnTheirRows", bad == "", bad);
	}

	void Anew(Actor mo)
	{
		let it = ThinkerIterator.Create("AjarAnew");          // the nearest (MAP34 has one in each room's box)
		AjarAnew w, best;
		while (w = AjarAnew(it.Next())) if (!best || mo.Distance2D(w) < mo.Distance2D(best)) best = w;
		if (best) best.Used(mo);
	}

	override void WorldUnloaded(WorldEvent e)
	{
		int mode = Mode();
		if (!mode || !(level.mapname ~== "RIG")) return;
		if (mode == 3 || mode == 4) Check("levelLeftByTheWayOn", e.NextMap ~== "RIG" && th && th.won.Find(1) < th.won.Size());
		Tally();
		CVar.FindCVar("ajar_autotest").SetInt(0);
	}

	void Know()
	{
		int a0 = causeA ? causeA : 31;
		if (!ca) { ca = tn.FindCause(a0); cb = tn.FindCause(a0 + 1); cc = tn.FindCause(a0 + 2); cd = tn.FindCause(a0 + 3); }
		if (!sS)
		{
			let it = ThinkerIterator.Create("AjarShutter");
			AjarShutter s;
			while (s = AjarShutter(it.Next())) { if (s.args[0] == (tagS ? tagS : 21)) sS = s; if (s.args[0] == (tagX ? tagX : 22)) sX = s; }
		}
		if (!way) way = AjarCrewWay(ThinkerIterator.Create("AjarCrewWay").Next());
		if (!pE) { pE = th.CrewPost(1); p1 = th.CrewPost(2); p5 = th.CrewPost(3); p4 = th.CrewPost(4); p2 = th.CrewPost(5); p3 = th.CrewPost(6); }
		if (!bN)
		{
			let it = ThinkerIterator.Create("AjarCrewBoard");
			AjarCrewBoard b;
			while (b = AjarCrewBoard(it.Next())) { if (b.pos.x - o.x < 700) bN = b; else bF = b; }
		}
		if (!namePlates.Size() && !testPlates.Size())
		{
			let it = ThinkerIterator.Create("AjarRigPlate");
			AjarRigPlate pl;
			while (pl = AjarRigPlate(it.Next()))
			{
				if (pl.args[0] >= 1 && pl.args[3] == K()) namePlates.Push(pl);
				else if (!pl.args[0] && pl.pos.x - o.x > -64 && pl.pos.x - o.x < 1472 && pl.pos.y - o.y > -64 && pl.pos.y - o.y < 1664) testPlates.Push(pl);
			}
		}
	}

	bool Ready()
	{
		th = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
		tn = AjarThenHandler.Get();
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!mo || !th || !tn || !h) return false;
		Know();
		return pE && ca && sS && way;
	}

	// MAP34 (map34.zs, Map34Test): its rig's solution, MODE 3's, a tic of it (o, offY, thenLine, oz, the ids set first)
	void Drive(PlayerPawn mo)
	{
		if (!Ready()) return;
		int t = tic++;
		if (th.paradox && !pdxSeen) { pdxSeen = t; pdxAt = th.ot; Info(String.Format("the rig: the universe ended at ot=%d go=%d why \"%s\"", th.ot, th.takes.Size(), th.paradoxWhy)); }
		if (t % 35 == 0)
			Console.Printf("AJARTEST rig t=%d pos=(%d,%d,%d) go=%d ot=%d selves=%d stair=%d b1=%d b2=%d span=%d s=%.2f x=%.2f way=%.2f %s",
				t, mo.pos.x, mo.pos.y, mo.pos.z, GoNum(), th.ot, th.GhostsHere(), Stair(), B1(), B2(), Span(), SOpen(), XOpen(), way.Opened(), Posts());
		Solution(mo, t);
		lastGo = GoNum() ? GoNum() : lastGo;
	}

	override void WorldTick()
	{
		int mode = Mode();
		if (!mode || !(level.mapname ~== "RIG")) return;
		if (level.totaltime > level.maptime + 10) return;
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!Ready()) return;
		int t = tic++;
		if (!th.paradox) mo.player.cheats |= CF_GODMODE;
		if (t % 35 == 0)
			Console.Printf("AJARTEST t=%d pos=(%d,%d,%d) go=%d ot=%d at=%d selves=%d stair=%d b1=%d b2=%d span=%d s=%.2f x=%.2f way=%.2f %s figs=%d acts=%d paradox=%d",
				t, mo.pos.x, mo.pos.y, mo.pos.z, GoNum(), th.ot, th.at, th.GhostsHere(), Stair(), B1(), B2(), Span(), SOpen(), XOpen(),
				way.Opened(), Posts(), th.crewFigures, th.crewActs, th.paradoxes);
		if (th.paradox && !pdxSeen) { pdxSeen = t; pdxAt = th.ot; Info(String.Format("the universe ended at t=%d ot=%d go=%d copy=%d at (%d,%d) why \"%s\"", t, th.ot, th.takes.Size(), th.paradoxCopy, th.paradoxAt.x, th.paradoxAt.y, th.paradoxWhy)); }
		if (mode == 1) Views(mo, t);
		else if (mode == 3) Solution(mo, t);
		else if (mode == 4) OtherFamily(mo, t, false);
		else if (mode == 5) ThreeFail(mo, t);
		else if (mode == 6) TheWatch(mo, t);
		else if (mode == 7) OtherFamily(mo, t, true);
		else if (mode == 8) PlateAfterLast(mo, t);
		lastGo = GoNum() ? GoNum() : lastGo;
	}

	// ======================================================================================
	// Before the room: from the start east, over the drop onto N.
	void Arrive(PlayerPawn mo) { if (!th.goes) To(mo, P(256, 930)); }

	// The first self (go 1): `holdE`: to E, holds it, throws a at 0:05, holds to 0:07; then over b1 (on its rise), M,
	// s (on its opening), Q, b2, F; `wayToo`: up to the way on (refused: `refusal`); then into time door 1.
	void Go1(PlayerPawn mo, int key, bool holdE, bool wayToo, string refusal = "")
	{
		int o = th.ot;
		if (holdE)
		{
			if (Leg(0, key) && To(mo, pE.pos.xy) && mo.pos.z <= mo.floorz + 1)     // (landed: MAP34's go begins on the drop's edge)
			{
				mo.angle = 180;
				Check("go1OnEInTime", pE.On(mo) && o < pE.First(), String.Format("ot %d", o));
				Next();
			}
			if (o == 175) ca.Activate(mo);
			Wait(1, key, o >= 246);
		}
		else if (Leg(0, key)) { Next(); Next(); }
		Leg2(mo, 2, key, P(256, 930));
		Wait(3, key, B1() > -0.5);
		Leg2(mo, 4, key, P(256, 540));
		Leg2(mo, 5, key, P(680, 480));
		Wait(6, key, SOpen() > 0.99);
		Leg2(mo, 7, key, P(800, 480));
		Leg2(mo, 8, key, P(993, 519));
		Leg2(mo, 9, key, P(1200, 560));
		Wait(10, key, B2() > -0.5);
		Leg2(mo, 11, key, P(1200, 912));
		if (Leg(12, key) && To(mo, P(1136, 1184)))
		{
			Info(String.Format("go 1 over to F at ot %d", o));
			Next();
		}
		if (wayToo)
		{
			Leg2(mo, 13, key, P(1380, 992));
			if (Leg(14, key) && o == legAt + 5)
			{
				Check("go1RefusedAtTheWayOn", way.IsShut() && !th.CrewWayOpen(WayTag()) && Said() == refusal, Said());
				Next();
			}
		}
		else if (Leg(13, key)) { Next(); Next(); }
		Leg2(mo, 15, key, P(1376, 1184));
		if (Leg(16, key)) To(mo, P(1480, 1184));
	}

	// a go from the box: placed in it at ot 1, out by its door at `from` into F before time door 1 (leg 0)
	bool FromBox(PlayerPawn mo, int key, int from)
	{
		int o = th.ot;
		if (o == 1) Go(mo, 1790, 1184, 180);
		if (o < from) { Leg(0, key); Stand(mo); return false; }
		Leg2(mo, 0, key, P(1376, 1184));
		return legNow > 0;
	}

	// to P1 by the stair, standing on its top step until it rises (legs 1..5); holds P1, throws c at 0:14
	void ToP1(PlayerPawn mo, int key)
	{
		int o = th.ot;
		Leg2(mo, 1, key, P(1340, 1420));
		Leg2(mo, 2, key, P(1260, 1420));
		Wait(3, key, Stair() > 95);
		Leg2(mo, 4, key, P(1250, 1520));
		if (Leg(5, key) && To(mo, p1.pos.xy))
		{
			mo.angle = 0;
			Check(String.Format("go%dOnP1InTime", GoNum()), p1.On(mo) && o < p1.First(), String.Format("ot %d", o));
			Next();
		}
		if (o == 490) cc.Activate(mo);
	}

	// from the north gallery's east end through cdN, THEN down the cross-walk to P4 (legs n..n+3); holds it, throws d
	void ToP4(PlayerPawn mo, int n, int key)
	{
		int o = th.ot;
		Leg2(mo, n, key, P(64, 1540));
		North(mo, n + 1, key);
		Leg2(mo, n + 2, key, T(64, 800));
		if (Leg(n + 3, key) && To(mo, p4.pos.xy))
		{
			mo.angle = 0;
			Check(String.Format("go%dOnP4ThenInTime", GoNum()), p4.On(mo) && o < p4.First() && mo.pos.y > ThenY(), String.Format("ot %d", o));
			Next();
		}
		if (o == 1120) cd.Activate(mo);
	}

	// Z: out of the box at `from`, waits on the stair's fifth step for it to rise and for X's self to go on; the north
	// gallery west, cdN, THEN down the cross-walk, cdS, P5 (legs 1..9); holds it, throws b at `throwB`; waits for the
	// span, over it and round the corner to P3 (legs 10..14); holds it (legs 15..)
	void ToP5P3(PlayerPawn mo, int key, int throwB = 910)
	{
		int o = th.ot;
		Leg2(mo, 1, key, P(1160, 1360));
		Wait(2, key, Stair() > 95 && o >= 255);
		Leg2(mo, 3, key, P(1248, 1400));
		Leg2(mo, 4, key, P(1248, 1504));
		Leg2(mo, 5, key, P(64, 1540));
		North(mo, 6, key);
		Leg2(mo, 7, key, T(64, 40));
		South(mo, 8, key);
		if (Leg(9, key) && To(mo, p5.pos.xy))
		{
			mo.angle = 270;
			Check(String.Format("go%dOnP5InTime", GoNum()), p5.On(mo) && o < p5.First(), String.Format("ot %d", o));
			Next();
		}
		if (o == throwB) cb.Activate(mo);
		Wait(10, key, o >= p5.Last() + 1);
		Leg2(mo, 11, key, P(520, 64));
		Wait(12, key, Span() > 95);
		Leg2(mo, 13, key, P(1344, 64));
		if (Leg(14, key) && To(mo, p3.pos.xy))
		{
			mo.angle = 90;
			Check(String.Format("go%dOnP3InTime", GoNum()), p3.On(mo) && o < p3.First(), String.Format("ot %d", o));
			Next();
		}
	}

	// Y: from F into the booth onto P2 (legs 1..4)
	void ToP2(PlayerPawn mo, int n, int key, Vector2 from)
	{
		int o = th.ot;
		Leg2(mo, n, key, from);
		Leg2(mo, n + 1, key, P(928, 920));
		Leg2(mo, n + 2, key, P(928, 860));
		if (Leg(n + 3, key) && To(mo, p2.pos.xy))
		{
			mo.angle = 180;
			Check(String.Format("go%dOnP2InTime", GoNum()), p2.On(mo) && o < p2.First(), String.Format("ot %d", o));
			Next();
		}
	}

	// up to the way on from F, waiting off its mouth for it to open (legs n..), out and to the exit
	void OutByW(PlayerPawn mo, int n, int key)
	{
		Leg2(mo, n, key, P(1250, 1000));
		Wait(n + 1, key, way.Opened() > 0.99);
		Leg2(mo, n + 2, key, P(1380, 992));
		if (Leg(n + 3, key)) Walk(mo, (FOOT, 0));
	}

	// The causes and shutters at the posts' times, the same in every go of an answer (go 4 stands on s's plate early)
	void Timetable(int o, string where)
	{
		if (o == 176) Check(where .. "aThrownAtFive", ca.setting == 1);
		if (o == 240) Check(where .. "theStairUp", Stair() > 95.9 && FZ(980, 1420) > 11.9);
		if (o == 491) Check(where .. "cThrownAt14", cc.setting == 1);
		if (o == 555) Check(where .. "b2UpAt15_8", B2() > -0.1);
		if (o == 911) Check(where .. "bThrownAt26", cb.setting == 1 && B1() < -70);
		if (o == 975) Check(where .. "b1UpAt27_8", B1() > -0.1);
		if (o == 1121) Check(where .. "dThrownThenAt32", cd.setting == 1 && cd.pos.y > ThenY() && Span() < -85);
		if (o == 1185) Check(where .. "theThenThrowMovesNowsSpan", Span() > 95.9);
		if (o == 1135) Check(where .. "sOpenFor32", SOpen() > 0.99);
		if (o == 1800 && where != "go4") Check(where .. "sShutAfter50", SOpen() < 0.01, String.Format("%.2f", SOpen()));
	}

	// ======================================================================================
	// MODE 3: the first visit, the plate that forgets, the solution (X P1 P4, Z P5 P3, Y P2)
	void Solution(PlayerPawn mo, int t)
	{
		int g = GoNum(), o = th.ot, key = g + 10 * step;
		if (step == 0)
		{
			Arrive(mo);
			if (g == 1)
			{
				Go1(mo, key, false, true, "Not yet: five posts are still held by somebody you have still to be.");
				if (o == 5)
					Check("begun", th.goes && th.fight == K() && GoNum() == 1 && th.crewLimit == 4 && th.crewGo == 1 && ca.setting == 0 && cb.setting == 0
						&& cc.setting == 0 && cd.setting == 0 && Stair() == 0 && B1() == -80 && B2() == -80 && Span() == -96 && sS.IsShut() && sX.IsShut()
						&& way.IsShut() && pE.args[1] == 3 && p1.args[1] == 12 && p5.args[1] == 24 && p4.args[1] == 28 && p2.args[1] == 32 && p3.args[1] == 54
						&& SaidHas("This minute holds four of you, no more. This is go 1 of 4."), Said());
				if (o == 6) Check("boardsDarkAtTheStart", BoardsRead("000000"), BoardInfo());
				if (o == 6) Plates();
				if (o == 60)
					Check("fistOnly", mo.FindInventory("Fist") && !mo.FindInventory("Pistol") && !mo.CountInv("Clip") && (mo.player.ReadyWeapon is "Fist" || mo.player.PendingWeapon is "Fist"),
						mo.player.ReadyWeapon ? mo.player.ReadyWeapon.GetClassName() : 'none');
				if (o == 106)
					Check("go1FigureAtE", pE.state == 1 && pE.fig && AtSpot(pE.fig, pE) && Later(pE.fig) && !pE.heldBy && th.crewFigures == 1, Posts());
				if (o == 107) Check("boardsEWhite", BoardsRead("100000"), BoardInfo());
				if (o == 176) Check("eFigureThrowsA", ca.setting == 1 && th.crewActs == 1 && pE.fig && pE.fig.frame == 4);
				Timetable(o, "visit");
				if (o == 422) Check("visitP1Figure", p1.state == 1 && p1.fig && AtSpot(p1.fig, p1) && th.crewFigures == 2, Posts());
				if (o == 842) Check("visitP5Figure", p5.state == 1 && p5.fig && AtSpot(p5.fig, p5), Posts());
				if (o == 982)
					Check("p4sFigureStandsThen", p4.state == 1 && p4.fig && AtSpot(p4.fig, p4) && Later(p4.fig) && p4.fig.pos.y > ThenY() && th.crewFigures == 4, Posts());
				if (o == 983) Check("boardsAtP4", BoardsRead("441100"), BoardInfo());
				if (o == 1122) Check("visitP2FigureInTheBooth", p2.state == 1 && p2.fig && AtSpot(p2.fig, p2) && th.crewFigures == 5, Posts());
				if (o == 1262) Check("boardsP4Gone", BoardsRead("444410"), BoardInfo());
				if (o == 1263) Check("theFigureSeenSaid", th.crewSeenSaid, String.Format("seen at %d", th.crewSeenTic));
			}
			if (g == 2)
			{
				if (o == 2)
					Check("visitGo2InTheBox", th.at == 1 && InBox(mo) && th.crewGo == 2 && th.GhostsHere() == 1 && SaidStarts("Go 2 of 4.") && BoardsRead("000000"),
						String.Format("%s %s", Said(), BoardInfo()));
				if (o == 10) { Go(mo, 1930, 1184, 0); Anew(mo); step = 1; Info(String.Format("the plate that forgets at t=%d", t)); }
			}
			return;
		}
		if (step == 1 && g == 1 && o == 1)
			Check("forgottenBackOnN", th.takes.Size() == 1 && !InBox(mo) && mo.pos.x > self.o.x && mo.pos.x < self.o.x + 200 && mo.pos.y > self.o.y + 900 && th.crewGo == 1 && !th.GhostsHere()
				&& pE.state == 0 && ca.setting == 0 && cb.setting == 0 && cc.setting == 0 && cd.setting == 0 && Stair() == 0 && Span() == -96
				&& SaidHas("you are back where you first came in"), String.Format("(%d,%d) %s", mo.pos.x, mo.pos.y, Said()));
		Answer(mo, t, g, o, key, true);
	}

	// The four goes of answer X Z Y (MODE 3), or with `last` false, three of them and a refused fifth (MODE 5)
	void Answer(PlayerPawn mo, int t, int g, int o, int key, bool all)
	{
		if (g == 1)
		{
			Go1(mo, key, true, false);
			if (o == 106) Check("go1HoldsE", pE.state == 2 && pE.heldBy == 1 && !pE.fig, Posts());
			if (o == 107) Check("boardsEGreen", BoardsRead("200000"), BoardInfo());
			if (o == 176) Check("go1ThrowsAItself", ca.setting == 1 && th.logs[0].cTic.Size() == 1 && th.logs[0].cTic[0] == 175);
			if (o == 246) Check("go1PaysE", pE.state == 4 && BoardsRead("200000"), BoardInfo());
			Timetable(o, "go1");
		}
		if (g == 2)
		{
			if (o == 2) Check("go2Of4", th.at == 1 && InBox(mo) && th.crewGo == 2 && th.GhostsHere() == 1 && SaidStarts("Go 2 of 4."), Said());
			if (FromBox(mo, key, 3)) ToP1(mo, key);
			Wait(6, key, o >= p1.Last() + 1);
			Leg2(mo, 7, key, P(1248, 1540));
			ToP4(mo, 8, key);
			Wait(12, key, o >= p4.Last() + 1);
			Leg2(mo, 13, key, T(64, 800));
			Leg2(mo, 14, key, T(64, 416));
			if (Leg(15, key)) To(mo, T(-60, 416));
			if (o == 421) Check("go2HoldsP1", p1.state == 2 && p1.heldBy == 1 && !p1.fig, Posts());
			if (o == 561) Check("go2PaysP1", p1.state == 4 && pE.state == 4 && pE.heldBy == 2, Posts());
			if (o == 981) Check("aRealSelfHoldsTheThenPost", p4.state == 2 && p4.heldBy == 1 && !p4.fig, Posts());
			if (o == 1121) Check("go2ThrowsDThen", cd.setting == 1 && th.logs[1].cTic.Size() >= 2);
			if (o == 1261) Check("aRealSelfPaysTheThenPost", p4.state == 4 && !th.paradox, Posts());
			if (o == 1262) Check("boardsGo2", BoardsRead("224210"), BoardInfo());
			Timetable(o, "go2");
		}
		if (g == 3)
		{
			AjarGhost x = Self(1);
			if (o == 2) Check("go3Of4", th.crewGo == 3 && th.GhostsHere() == 2 && SaidStarts("Go 3 of 4."), Said());
			if (x && !outX && !InBox(x) && th.ot > 1) outX = o;
			if (!outMe && o > 1 && !InBox(mo)) outMe = o;
			if (FromBox(mo, key, 20)) ToP5P3(mo, key);
			if (o == 70)
				Check("twoSelvesOutOfTheBoxInTheSameSecond", outX && outMe && outMe - outX < 35 && !th.paradox && !InBox(mo) && x && !InBox(x),
					String.Format("X's self out at ot %d, the player at %d", outX, outMe));
			if (o == 300) Check("bothOnTheStairNoParadox", !th.paradox && mo.pos.z - oz > 40 && x && x.pos.z - oz > 90, String.Format("%d %d", mo.pos.z - oz, x ? x.pos.z - oz : -1));
			if (all)
			{
				Wait(15, key, o >= p3.Last() + 1);
				Leg2(mo, 16, key, P(1344, 416));
				if (Leg(17, key)) To(mo, P(1480, 416));
			}
			else
			{
				Wait(15, key, o >= p3.Last() + 1);
				Leg2(mo, 16, key, P(1344, 930));
				Leg2(mo, 17, key, P(1380, 992));
				if (Leg(18, key) && o == legAt + 5)
				{
					Check("threeSelvesFailTheWayShut", way.IsShut() && !th.CrewWayOpen(WayTag()) && p2.state == 5 && p3.state == 4 && p4.state == 4 && p5.state == 4
						&& Said() == "Not yet: one post is still held by somebody you have still to be.", String.Format("%s %s", Said(), Posts()));
					Next();
				}
				Leg2(mo, 19, key, P(1376, 1184));
				if (Leg(20, key)) To(mo, P(1480, 1184));
			}
			if (o == 841) Check("go3HoldsP5", p5.state == 2 && p5.heldBy == 1 && !p5.fig, Posts());
			if (o == 981) Check("theThenPostHeldByGo2sSelf", p4.state == 2 && p4.heldBy == 2 && !p4.fig, Posts());
			if (o == 1121) Check("go2sSelfThrowsDAgain", cd.setting == 1 && !th.pdxMimes);
			if (o == 1122) Check("p2ByItsFigure", p2.state == 1 && p2.fig, Posts());
			if (o == 1891) Check("go3HoldsP3", p3.state == 2 && p3.heldBy == 1, Posts());
			if (o == 2171) Check("go3PaysP3WayShut", p3.state == 4 && p5.state == 4 && !th.CrewWayOpen(WayTag()) && BoardsRead("222242"), BoardInfo());
			Timetable(o, "go3");
		}
		if (g == 4 && all)
		{
			if (o == 1) figsAt = th.crewFigures;
			if (o == 2) Check("go4Of4TheLast", th.crewGo == 4 && th.GhostsHere() == 3 && SaidStarts("Go 4 of 4.") && SaidHas("It is the last this minute holds."), Said());
			if (FromBox(mo, key, 60)) ToP2(mo, 1, key, P(1136, 1184));
			Wait(5, key, o >= p2.Last() + 1);
			Wait(6, key, XOpen() > 0.99);
			Leg2(mo, 7, key, P(1056, 860));
			Leg2(mo, 8, key, P(1056, 920));
			OutByW(mo, 9, key);
			if (o == 1121) Check("go4HoldsP2", p2.state == 2 && p2.heldBy == 1 && !p2.fig && SOpen() > 0.99, Posts());
			if (o == 1751) Check("go4PaysP2", p2.state == 4, Posts());
			if (o == 2170) Check("wayShutUntilP3sLastTic", !th.CrewWayOpen(WayTag()) && p3.state == 2);
			if (o == 2171)
				Check("allSixPaidByFourSelvesNoFigureTheWayOpens", AllPaid() && th.CrewWayOpen(WayTag()) && th.crewFigures == figsAt && !th.paradox && BoardsRead("222222"),
					String.Format("figures %d (were %d) %s", th.crewFigures, figsAt, BoardInfo()));
			Timetable(o, "go4");
		}
		if (g == 4 && !all)
		{
			if (o == 2) Check("go4Of4", th.crewGo == 4 && SaidStarts("Go 4 of 4."), Said());
			if (FromBox(mo, key, 100) && Leg(1, key)) To(mo, P(1480, 1184));
			if (th.crewFull && !said2)
			{
				said2 = true;
				refusedAt = tic;
				Check("theFifthGoIsRefused", th.crewRefusals == 1 && th.takes.Size() == 4 && InBox(mo) && th.at == 1 && BoxShut() && Said() == "This minute holds no more of you." && !th.paradox,
					Said());
			}
		}
		if (g == 0 && lastGo == 4 && all && !said1)
		{
			said1 = true;
			Check("roomOverByTheWayOn", th.won.Find(K()) < th.won.Size() && !th.goes && !th.paradox && mo.pos.x > self.o.x + 1400);
		}
		if (said1) Walk(mo, (FOOT, 0));
	}

	// ======================================================================================
	// MODE 4: the other family: go 2 P1 and P2, go 3 P4 (climbing late), go 4 P5 and P3, out by W
	// (MODE 7, `leftE`: go 1 steps off E at 0:06, a second before its end; E is red on both boards and stays so,
	// every later go's go-1 self leaves it again, and at 1:02, the other five paid, the way on stays shut and says why)
	void OtherFamily(PlayerPawn mo, int t, bool leftE)
	{
		int g = GoNum(), o = th.ot, key = g;
		Arrive(mo);
		if (g == 1) Go1(mo, key, true, false);
		if (g == 1 && leftE)
		{
			if (o == 210) Go(mo, 100, 1120, 0);
			if (o == 212)
				Check("leftEarlyRedOnBothBoards", pE.state == 3 && BoardsRead("300000") && SaidStarts("You left the post at 0:06, and it is kept until 0:07."),
					String.Format("%s %s", Said(), BoardInfo()));
			if (o == 260) Check("redAfterItsTimeToo", pE.state == 3 && BoardsRead("300000"), BoardInfo());
		}
		if (g == 2 && leftE && o == 212)
			Check("go1sSelfLeavesItAgainRed", pE.state == 3 && Lamps(bN).Left(1) == "3" && SaidStarts("Your earlier self left the post at 0:06"), String.Format("%s %s", Said(), BoardInfo()));
		if (g == 2)
		{
			if (FromBox(mo, key, 3)) ToP1(mo, key);
			Wait(6, key, o >= p1.Last() + 1);
			Leg2(mo, 7, key, (1248, 1504));
			Leg2(mo, 8, key, (1248, 1400));
			ToP2(mo, 9, key, (944, 1400));
			Wait(13, key, o >= p2.Last() + 1);
			Leg2(mo, 14, key, (1072, 780));
			if (Leg(15, key)) To(mo, (1072, 640));
			if (o == 1121) Check("famGo2HoldsP2AfterP1", p1.state == 4 && p2.state == 2 && p2.heldBy == 1, Posts());
		}
		if (g == 3)
		{
			if (FromBox(mo, key, 300))
			{
				Leg2(mo, 1, key, (944, 1400));
				Leg2(mo, 2, key, (1248, 1400));
				Leg2(mo, 3, key, (1248, 1504));
				ToP4(mo, 4, key);
			}
			Wait(8, key, o >= p4.Last() + 1);
			Leg2(mo, 9, key, (64, 800 + OFF));
			Leg2(mo, 10, key, (64, 416 + OFF));
			if (Leg(11, key)) To(mo, (-60, 416 + OFF));
			if (o == 1261) Check("famGo3PaysP4", p4.state == 4 && p1.state == 4 && p1.heldBy == 2 && p2.state == 2 && p2.heldBy == 2, Posts());
		}
		if (g == 4 && leftE)
		{
			if (FromBox(mo, key, 20)) ToP5P3(mo, key);
			Wait(15, key, o >= p3.Last() + 1);
			Leg2(mo, 16, key, (1344, 930));
			Leg2(mo, 17, key, (1380, 992));
			if (o == 2171)
				Check("fiveOthersPaidERedTheWayShut", pE.state == 3 && p1.state == 4 && p5.state == 4 && p4.state == 4 && p2.state == 4 && p3.state == 4
					&& !th.CrewWayOpen(23) && BoardsRead("322222"), BoardInfo());
			if (Leg(18, key) && o == legAt + 5)
			{
				Check("theWayOnSaysOnePostWasLeft", way.IsShut() && !th.CrewWayOpen(23) && Said() == "Not yet: one post was left before its time was out.", Said());
				Next();
				Tally();
			}
		}
		if (g == 4 && !leftE)
		{
			if (FromBox(mo, key, 20)) ToP5P3(mo, key);
			Wait(15, key, o >= p3.Last() + 1);
			Leg2(mo, 16, key, (1344, 930));
			OutByW(mo, 17, key);
			if (o == 2171) Check("famAllSixPaidTheWayOpens", AllPaid() && th.CrewWayOpen(23) && !th.paradox && BoardsRead("222222"), BoardInfo());
		}
		if (g == 0 && lastGo == 4 && !said1)
		{
			said1 = true;
			Check("famRoomOverByTheWayOn", th.won.Find(1) < th.won.Size() && !th.goes && !th.paradox && mo.pos.x > 1400);
		}
		if (said1) Walk(mo, (FOOT, 0));
	}

	// ======================================================================================
	// MODE 5: three selves are not enough; a fifth go refused
	void ThreeFail(PlayerPawn mo, int t)
	{
		int g = GoNum(), o = th.ot, key = g;
		Arrive(mo);
		Answer(mo, t, g, o, key, false);
		if (said2 && tic == refusedAt + 40) Tally();
	}

	// ======================================================================================
	// MODE 8: the plate after the last go
	int m8, m8At;
	// the hall's time doors, and how many lead into the box (live)
	int HallDoors() { int n = 0; while (h.FindLine(th.HallLine(K(), n + 1))) n++; return n; }
	int HallDoorsLive()
	{
		int n = 0;
		for (int j = 1; j <= HallDoors(); j++)
		{
			Line l = h.FindLine(th.HallLine(K(), j));
			Line d = l ? l.getPortalDestination() : null;
			if (d && d.GetID(0) == th.BoxLine(K(), 1) && !(l.flags & Line.ML_BLOCKING)) n++;
		}
		return n;
	}
	// the lip of the drop into the room (room x, along the way in's middle): the floor 64 begins west of it
	double Lip() { for (double x = 16; x > -128; x -= 0.5) if (FZ(x, 1024) > 63) return x + 0.5; return 999; }
	bool RoomOn() { return th.goes && th.fight == K() && th.won.Find(K()) == th.won.Size(); }
	string Place(Actor mo)
	{
		return String.Format("at (%.1f,%.1f) z %.1f floorz %.1f (room coordinates, N's floor 0, the way in's 64; the lip at x %.1f)",
			mo.pos.x - o.x, mo.pos.y - o.y, mo.pos.z - oz, mo.floorz - oz, Lip());
	}
	string RoomState()
	{
		return String.Format("goes %d fight %d won %d go %d crewGo %d crewFull %d entryState %d entry (%.1f,%.1f) z %.1f, hall doors live %d of %d",
			th.goes, th.fight, th.won.Find(K()) < th.won.Size(), GoNum(), th.crewGo, th.crewFull, th.crewEntryState,
			th.crewEntry.x - o.x, th.crewEntry.y - o.y, th.crewEntry.z - oz, HallDoorsLive(), HallDoors());
	}

	void PlateAfterLast(PlayerPawn mo, int t)
	{
		int g = GoNum(), o = th.ot;
		if (m8 == 0)                    // in along the way in's middle, east
		{
			if (!th.goes) { To(mo, P(256, 1024)); return; }
			Info("the first tic the room is on: " .. Place(mo) .. "; " .. RoomState());
			Check("firstEntryOffTheLedge", mo.pos.z > mo.floorz + 1 || abs(mo.floorz - oz) < 1, Place(mo));
			m8 = 1;
		}
		if (m8 == 1)                    // on until he stands on the room's floor (N's, the neck's)
		{
			if (mo.pos.z > mo.floorz + 1 || abs(mo.floorz - oz) >= 1) { To(mo, P(256, 1024)); return; }
			Info("first stands on the room's floor: " .. Place(mo) .. "; " .. RoomState());
			Check("firstEntryKeptOnTheRoomsFloor", th.crewEntryState == 2 && abs(th.crewEntry.z - oz) < 1 && th.crewEntry.x - self.o.x > Lip() + 16, RoomState());
			m8 = 2; m8At = t;
		}
		if (m8 == 2)                    // west for a second, back towards the way in
		{
			if (t < m8At + 35) { mo.angle = 180; Walk(mo, (-FOOT, 0)); return; }
			Stand(mo);
			Check("firstEntryWalkWestRoomStaysOn", RoomOn() && HallDoorsLive() == HallDoors(), Place(mo) .. "; " .. RoomState());
			m8 = 3;
		}
		if (m8 == 3)                    // MODE 5: three selves fail, the fifth go is refused
		{
			if (!said2) { Answer(mo, t, g, o, g, false); return; }
			if (t < refusedAt + 10) { Stand(mo); return; }
			Info("before the plate: " .. Place(mo) .. "; " .. RoomState());
			Go(mo, 1930, 1184, 0);
			Anew(mo);
			Info(String.Format("the plate that forgets at t=%d: ", t) .. Place(mo) .. "; " .. RoomState() .. "; said \"" .. Said() .. "\"");
			m8 = 4; m8At = t;
			return;
		}
		if (m8 == 4)                    // the tic after: where it put him
		{
			Info("the tic after the plate: " .. Place(mo) .. "; " .. RoomState());
			Check("plateBackOnTheRoomsFloor", RoomOn() && th.crewGo == 1 && !th.crewFull && GoNum() == 1 && abs(mo.pos.z - oz) < 1 && abs(mo.floorz - oz) < 1
				&& mo.pos.x - self.o.x > Lip() + 16 && SaidHas("you are back where you first came in"), Place(mo) .. "; " .. RoomState());
			m8 = 5; m8At = t;
		}
		if (m8 == 5)                    // west for a second from there
		{
			if (t < m8At + 35) { mo.angle = 180; Walk(mo, (-FOOT, 0)); return; }
			Stand(mo);
			Info("after a second's walk west: " .. Place(mo) .. "; " .. RoomState());
			Check("plateWalkWestRoomStaysOnDoorsLive", RoomOn() && HallDoorsLive() == HallDoors() && HallDoors() == 11 && th.crewGo == 1, Place(mo) .. "; " .. RoomState());
			m8 = 6; m8At = t;
			if (!th.goes)
			{
				Check("plateEsFigureAgainAt3", false, "the room is over: " .. RoomState());
				Tally();
				m8 = 7;
			}
			return;
		}
		if (m8 == 6)                    // east onto N; E's figure at 0:03: the room runs again
		{
			if (To(mo, P(256, 1024))) mo.angle = 135;
			if (o == 107)
			{
				Check("plateEsFigureAgainAt3", RoomOn() && pE.state == 1 && pE.fig && AtSpot(pE.fig, pE) && Later(pE.fig) && BoardsRead("100000"),
					String.Format("ot %d %s %s", o, BoardInfo(), RoomState()));
				Tally();
				m8 = 7;
			}
		}
		if (m8 == 7) Stand(mo);
	}

	// ======================================================================================
	// MODE 6: the watch: b thrown late, go 1's self comes onto b1 down
	void TheWatch(PlayerPawn mo, int t)
	{
		int g = GoNum(), o = th.ot, key = g;
		if (th.paradox)
		{
			if (t == pdxSeen + 5)
			{
				Check("bThrownLateGo1sSelfHasNoBridgeTheUniverseEnds", th.paradoxes == 1 && th.paradoxCopy == 1 && th.takes.Size() == 2 && pdxAt >= 974 && pdxAt < 1000
					&& cb.setting == 0 && B1() < -79 && p5.state == 2 && th.paradoxAt.x > 192 - 16 && th.paradoxAt.x < 320 + 16 && th.paradoxAt.y > 576 - 24
					&& th.paradoxAt.y < 896 + 24 && th.paradoxWhy.IndexOf("You changed the past") == 0 && mo.health <= 0,
					String.Format("ot %d at (%d,%d) why \"%s\"", pdxAt, th.paradoxAt.x, th.paradoxAt.y, th.paradoxWhy));
				Tally();
			}
			return;
		}
		Arrive(mo);
		if (g == 1) Go1(mo, key, true, false);
		if (g == 2)
		{
			if (FromBox(mo, key, 3)) ToP5P3(mo, key, 1000);
			if (o == 841) Check("watchHoldsP5", p5.state == 2 && p5.heldBy == 1 && !p5.fig, Posts());
			if (o == 960) Check("watchNotThrownAt26", cb.setting == 0 && B1() < -79 && !th.paradox);
			if (o == 1100) Check("bThrownLateGo1sSelfHasNoBridgeTheUniverseEnds", false, "no end");
		}
	}

	// ======================================================================================
	// MODE 1: views (go 1, nothing held: every post's figure in its time; each pose held 90 tics, the shot in the middle)
	void View(string what, int t) { viewN++; Info(String.Format("view %d at t=%d: %s", viewN, t, what)); }

	void Views(PlayerPawn mo, int t)
	{
		Stand(mo);
		if (t == 1) Go(mo, 300, 990, 150);
		if (t == 2) Plates();
		if (t == 130) View("N from by b1: the board and the plate on the west wall, E's figure at its lever (its plate's lamp and the board's row white)", t);
		if (t == 175) Go(mo, 470, 1250, 10);
		if (t == 260) View("the gap from N: F, the stair up, the north gallery, P1's lever", t);
		if (t == 300) Go(mo, 200, 1010, 150);
		if (t == 345) View("E's floor mark, empty, beside the lever a, the board beyond", t);
		// the names (PLAN.md, "MAP34: Vadim's play notes of 2026-12-09"): the walls, the boards, each post's plate
		// from where one comes to it
		if (t == 390) Go(mo, 400, 1220, 180, -14);
		if (t == 430) View("N's west wall square on: lever STAIR to the ceiling, its plate and lamp, the board, TEST RIG over it", t);
		if (t == 470) Go(mo, 48, 1000, 105, -8);
		if (t == 510) View("from the landing: lever STAIR, its plate and lamp, the board beyond", t);
		if (t == 550) Go(mo, 150, 1324, 180, -12);
		if (t == 590) View("N's board close: every row", t);
		if (t == 630) Go(mo, 1200, 1320, 8, -10);         // (on F's floor, south of the stair)
		if (t == 670) View("F's board close, by time door 1", t);
		if (t == 710) Go(mo, 1240, 1528, 0, -10);
		if (t == 750) View("the north gallery's east end: lever BRIDGE 2 to the ceiling, its plate and lamp", t);
		if (t == 790) Go(mo, 120, 70, 340, -10);
		if (t == 830) View("the south gallery from cdS: lever BRIDGE 1, its plate and lamp, time door 9", t);
		if (t == 870) Go(mo, 928, 862, 270, -6);
		if (t == 910) View("the booth from its step: the plate SHUTTER and its lamp on the south wall", t);
		if (t == 985) Go(mo, 96, 1488, 90);
		if (t == 1030) View("the north gallery's west end: cdN, P4's figure THEN beyond it", t);
		if (t == 1075) Go(mo, 64, 1400 + Shift(), 265);
		if (t == 1120) View("THEN: the cross-walk and the balcony, P4's figure on it", t);
		if (t == 1165) Go(mo, 430, 330, 22);
		if (t == 1210) View("M towards s (open) and the window, the booth beyond", t);
		if (t == 1255) Go(mo, 1060, 850, 200);
		if (t == 1300) View("the booth: P2's figure on its plate, the windows", t);
		if (t == 1345) Go(mo, 1120, 1250, 5);
		if (t == 1390) View("F: the second board and plate by time door 1, W", t);
		if (t == 1435) Go(mo, 200, 800 + Shift(), 0, -10);
		if (t == 1475) View("THEN from the cross-walk: lever SPAN on the pillar, to the ceiling, its plate and lamp", t);
		if (t == 1515) Go(mo, 1310, 640, 70, -6);
		if (t == 1555) View("the south gallery's east part, coming north: the plate BOOTH DOOR and its lamp on the east wall", t);
	}
}
