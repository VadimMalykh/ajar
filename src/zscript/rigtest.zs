// The rig lab's checks (map RIG, tools/map_rig.py; crew.zs, rig.zs; the model tools/puzzle34.py; PLAN.md, "The rig
// lab (built 2026-12-09)"). MAP=RIG MODE=n tools/smoke.sh, n:
//  1  views for screenshots (tools/smoke_RIG_1.cfg shoots at the level tics printed as "view n at t="): (2026-12-10)
//     N's west wall while the minute waits, START thrown at t 95 and the rest timed by the go's clock from there
//     (u = ot + 2, the tics of the views before START was built); N with the board and E's figure; the gap with F and the stair; M towards s; the booth; the north gallery's clocked
//     doorway with P4's figure THEN beyond it; THEN's cross-walk and balcony; F's board by time door 1; and (2026-12-09)
//     the names: N's west wall square on and from the landing, both boards close, each post's plate and lamp from
//     where one comes to it; (2026-12-10) F's east wall with START, W, time door 1 and the board. Its checks: the name
//     plates and their lamps, the boards' lamps on their rows, the START levers and their plates (Plates).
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
//     way in's), a walk west for a second from there (the room on, not won, every hall door into the box), and
//     onto N, START, until E's figure comes at 0:03.
//  9  the minute waits (PLAN.md, "MAP34: the rig's minute waits for START (built 2026-12-10)"): the first entry, ten
//     seconds on N with nothing running, lever STAIR refused; a pit's time door before START (no go spent, back where
//     he came in); START on N, E held at 0:03, START again refused; go 2: ten seconds in the box and in F with nothing
//     running, the boards showing go 1's lamps, P2's plate stood on (s stays shut), time doors 6 and 1 (still go 2);
//     START in F: go 1's self from N's START to E; the plate that forgets: back on N, go 1, waiting, all dark.
// 10  the grace after START (PLAN.md, "MAP34: after START the earlier selves cannot be touched for three seconds
//     (built 2026-12-11)"): go 1 START on N and into the pit; go 2 START on F's spot and onto P2's plate inside three
//     seconds; go 3 START 44 north of F's spot, clear of go 2's self, and at once through it: no paradox, both selves
//     pale at ot 1, go 2's self on P2's plate as in go 2, both whole and parted at CREW_GRACE + 1; then onto go 2's
//     self in the booth: the paradox.
// Since 2026-12-10 the minute waits for START (crew.zs): every scripted go throws START first, from its lever's spot
// (go 1 N's, every later go F's: ToStart), and its go's clock runs from there; the scripts' tics are the go's.
// The map (tools/map_rig.py's docstring): N y 896..1472 x 0..544 (the neck x -32..0, y 960..1088, the lip of the
// drop at x -32), the landing about (60, 1024), E at (40, 1120), N's START lever (0, 1416..1464), its spot (40, 1440);
// F's START lever (1408, 1096..1144), its spot (1368, 1120); b1 x 192..320; M y 128..576; s at x 704..784, y 448..512; Q x 784..1280; b2 x 1136..1264; F y 896..1472 x 864..1408,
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
	AjarCrewStart sN, sF;           // the START levers: N's, F's
	Array<AjarRigPlate> namePlates, testPlates, startPlates;    // the posts' (by args[0] 1..6, in the thinkers' order), TEST RIG's, START's
	int wt, wkey;                   // the tics the minute has waited in this go (W)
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
	// what the boards show while the minute waits: how the last go left each post (crew.zs AjarPost.lastState)
	string LastLamps()
	{
		string s = "";
		for (int n = 1; n <= 6; n++) { let p = th.CrewPost(n); s = s .. String.Format("%d", p ? AjarCrewBoard.Lamp(th, p.lastState) : 9); }
		return s;
	}

	// --- the minute that waits (crew.zs) ---
	// the n-th tic of this go's wait
	bool W(int n) { return th.crewWait && wt == n; }
	void WaitCount(int key)
	{
		if (!th.crewWait) { wt = 0; wkey = -1; return; }
		if (key != wkey) { wkey = key; wt = 0; }
		wt++;
	}
	// USE on the line of the lever whose Thing_Activate names `tid`, as the player's USE does (the engine's switch too)
	bool UseLine(Actor mo, int tid)
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.special == 130 && l.args[0] == tid) return l.Activate(mo, 0, SPAC_Use);
		}
		return false;
	}
	string LinePic(int tid)
	{
		for (int i = 0; i < level.lines.Size(); i++)
			if (level.lines[i].special == 130 && level.lines[i].args[0] == tid) return TexMan.GetName(level.lines[i].sidedef[0].GetTexture(Side.mid));
		return "none";
	}
	// to START lever s while the minute waits: out of the box first (its door leads to time door 1 in F), onto its
	// spot facing it, and USE on it
	void ToStart(PlayerPawn mo, AjarCrewStart s)
	{
		if (!th.crewWait || !s) return;
		if (InBox(mo)) { To(mo, P(1376, 1184)); return; }
		if (!To(mo, s.pos.xy)) return;
		Throw(mo, s);
	}
	void Throw(PlayerPawn mo, AjarCrewStart s)
	{
		mo.SetOrigin((s.pos.xy, mo.pos.z), false);
		mo.angle = s.angle;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		UseLine(mo, s.tid);
	}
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
		// the START levers (crew.zs): one on each side, each with its plate START (frame H, no lamp) over its line,
		// its picture up, a line that names it
		string sb = "";
		for (int i = 0; i < 2; i++)
		{
			AjarCrewStart st = i ? sF : sN;
			int k = 0;
			for (int j = 0; j < startPlates.Size(); j++)
				if (st && startPlates[j].Distance2D(st) < 48 && startPlates[j].frame == AjarRigPlate.START && !startPlates[j].lamp) k++;
			if (!st || k != 1 || LinePic(st.tid) != st.upPic || st.upPic == "" || st.Thrown()) sb = sb .. String.Format(" START %d: plates %d, picture %s;", i, k, st ? LinePic(st.tid) : "none");
		}
		Check("startLeversWithTheirPlatesUp", sb == "" && startPlates.Size() == 2, sb .. String.Format(" START plates %d", startPlates.Size()));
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
		if (!sN)
		{
			let it = ThinkerIterator.Create("AjarCrewStart");
			AjarCrewStart st;
			while (st = AjarCrewStart(it.Next())) if (st.args[0] == K()) { if (st.pos.x - o.x < 700) sN = st; else sF = st; }
		}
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
				if (pl.args[0] == AjarRigPlate.START) { if (pl.args[3] == K()) startPlates.Push(pl); }
				else if (pl.args[0] >= 1 && pl.args[3] == K()) namePlates.Push(pl);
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
		return pE && ca && sS && way && sN && sF;
	}

	// MAP34 (map34.zs, Map34Test): its rig's solution, MODE 3's, a tic of it (o, offY, thenLine, oz, the ids set first)
	void Drive(PlayerPawn mo)
	{
		if (!Ready()) return;
		int t = tic++;
		if (th.paradox && !pdxSeen) { pdxSeen = t; pdxAt = th.ot; Info(String.Format("the rig: the universe ended at ot=%d go=%d why \"%s\"", th.ot, th.takes.Size(), th.paradoxWhy)); }
		if (t % 35 == 0)
			Console.Printf("AJARTEST rig t=%d pos=(%d,%d,%d) go=%d ot=%d wait=%d selves=%d stair=%d b1=%d b2=%d span=%d s=%.2f x=%.2f way=%.2f %s",
				t, mo.pos.x, mo.pos.y, mo.pos.z, GoNum(), th.ot, th.crewWait, th.GhostsHere(), Stair(), B1(), B2(), Span(), SOpen(), XOpen(), way.Opened(), Posts());
		WaitCount(GoNum() + 10 * step);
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
			Console.Printf("AJARTEST t=%d pos=(%d,%d,%d) go=%d ot=%d wait=%d at=%d selves=%d stair=%d b1=%d b2=%d span=%d s=%.2f x=%.2f way=%.2f %s figs=%d acts=%d paradox=%d",
				t, mo.pos.x, mo.pos.y, mo.pos.z, GoNum(), th.ot, th.crewWait, th.at, th.GhostsHere(), Stair(), B1(), B2(), Span(), SOpen(), XOpen(),
				way.Opened(), Posts(), th.crewFigures, th.crewActs, th.paradoxes);
		WaitCount(GoNum() + 10 * step + 100 * m8 + 1000 * m9);
		if (th.paradox && !pdxSeen) { pdxSeen = t; pdxAt = th.ot; Info(String.Format("the universe ended at t=%d ot=%d go=%d copy=%d at (%d,%d) why \"%s\"", t, th.ot, th.takes.Size(), th.paradoxCopy, th.paradoxAt.x, th.paradoxAt.y, th.paradoxWhy)); }
		if (mode == 1) Views(mo, t);
		else if (mode == 3) Solution(mo, t);
		else if (mode == 4) OtherFamily(mo, t, false);
		else if (mode == 5) ThreeFail(mo, t);
		else if (mode == 6) TheWatch(mo, t);
		else if (mode == 7) OtherFamily(mo, t, true);
		else if (mode == 8) PlateAfterLast(mo, t);
		else if (mode == 9) MinuteWaits(mo, t);
		else if (mode == 10) Grace(mo, t);
		lastGo = GoNum() ? GoNum() : lastGo;
	}

	// ======================================================================================
	// Before the room: from the start east, over the drop onto N.
	void Arrive(PlayerPawn mo) { if (!th.goes) To(mo, P(256, 930)); }

	// The first self (go 1): `holdE`: to E, holds it, throws a at 0:05, holds to 0:07; then over b1 (on its rise), M,
	// s (on its opening), Q, b2, F; `wayToo`: up to the way on (refused: `refusal`); then into time door 1.
	void Go1(PlayerPawn mo, int key, bool holdE, bool wayToo, string refusal = "")
	{
		if (th.crewWait) { ToStart(mo, sN); return; }       // the minute waits: START on N first (from its spot E is 1.1 s)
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

	// a later go: while the minute waits, out of the box by its door into F and START there; at `from` from F's START
	// spot to before time door 1 (leg 0)
	bool FromBox(PlayerPawn mo, int key, int from)
	{
		if (th.crewWait) { ToStart(mo, sF); return false; }
		int o = th.ot;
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
				// (the first entry: the minute waits until START on N; from then on the go's tics are as before)
				if (W(5))
					Check("begun", th.goes && th.fight == K() && GoNum() == 1 && th.crewLimit == 4 && th.crewGo == 1 && ca.setting == 0 && cb.setting == 0
						&& cc.setting == 0 && cd.setting == 0 && Stair() == 0 && B1() == -80 && B2() == -80 && Span() == -96 && sS.IsShut() && sX.IsShut()
						&& way.IsShut() && pE.args[1] == 3 && p1.args[1] == 12 && p5.args[1] == 24 && p4.args[1] == 28 && p2.args[1] == 32 && p3.args[1] == 54
						&& SaidHas("This minute holds four of you, no more. This is go 1 of 4.") && SaidHas("It does not run until you throw START.")
						&& th.ot == 0 && !th.GhostsHere(), Said());
				if (W(6)) Check("boardsDarkAtTheStart", BoardsRead("000000"), BoardInfo());
				if (W(6)) Plates();
				Go1(mo, key, false, true, "Not yet: five posts are still held by somebody you have still to be.");
				if (o == 2 && !th.crewWait) Check("visitStartedOnN", th.crewStarts == 1 && SaidStarts("The minute runs.") && sN.Thrown() && sF.Thrown(), Said());
				if (o == 6) Check("boardsDarkOnceItRuns", BoardsRead("000000"), BoardInfo());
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
				// (in the box, the minute waiting: no earlier self yet; the boards show how go 1 left the posts, STAIR grey)
				if (W(2))
					Check("visitGo2InTheBox", th.at == 1 && InBox(mo) && th.crewGo == 2 && th.GhostsHere() == 0 && th.ot == 0 && SaidStarts("Go 2 of 4.")
						&& SaidHas("The minute waits for START.") && BoardsRead(LastLamps()) && Lamps(bN).Left(1) == "4" && !sN.Thrown(),
						String.Format("%s %s", Said(), BoardInfo()));
				if (W(10)) { Go(mo, 1930, 1184, 0); Anew(mo); step = 1; Info(String.Format("the plate that forgets at t=%d", t)); }
			}
			return;
		}
		// (since START: where he first stood may be in the neck at N's floor, x -32..0, past the lip by his radius)
		if (step == 1 && g == 1 && W(1))
			Check("forgottenBackOnN", th.takes.Size() == 1 && !InBox(mo) && mo.pos.x > self.o.x - 16 && mo.pos.x < self.o.x + 200 && mo.pos.y > self.o.y + 900 && th.crewGo == 1 && !th.GhostsHere()
				&& pE.state == 0 && ca.setting == 0 && cb.setting == 0 && cc.setting == 0 && cd.setting == 0 && Stair() == 0 && Span() == -96
				&& SaidHas("you are back where you first came in") && SaidHas("The minute waits for START.") && th.ot == 0 && BoardsRead("000000"),
				String.Format("(%d,%d) %s %s", mo.pos.x, mo.pos.y, Said(), BoardInfo()));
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
			// (in the box while the minute waits, the tic he is in it, before he walks out to F's START: nobody else; the
			// boards show how go 1 left the posts, STAIR green: it was paid)
			if (W(1))
				Check("go2Of4", th.at == 1 && InBox(mo) && th.crewGo == 2 && th.GhostsHere() == 0 && SaidStarts("Go 2 of 4.") && SaidHas("The minute waits for START.")
					&& BoardsRead(LastLamps()) && Lamps(bN).Left(1) == "2", String.Format("%s %s last %s at %d in the box %d selves %d go %d", Said(), BoardInfo(), LastLamps(), th.at, InBox(mo), th.GhostsHere(), th.crewGo));
			// (START in F: go 1's self begins at N's START, the player at F's)
			if (o == 1 && !th.crewWait)
			{
				AjarGhost e = Self(0);
				Check("go2StartsInFGo1sSelfAtNsStart", e && (e.pos.xy - sN.pos.xy).Length() <= 9 && (mo.pos.xy - sF.pos.xy).Length() < 1 && th.crewStarts >= 2,
					String.Format("go 1's self at (%d,%d), N's START (%d,%d)", e ? e.pos.x : 0, e ? e.pos.y : 0, sN.pos.x, sN.pos.y));
			}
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
			if (W(2)) Check("go3Of4", th.crewGo == 3 && th.GhostsHere() == 0 && SaidStarts("Go 3 of 4.") && SaidHas("The minute waits for START."), Said());
			// (go 2's self begins on F's START, where the player stands: no paradox until they have parted)
			if (o == 1 && !th.crewWait)
				Check("go3BeginsInsideGo2sSelfOnFsStart", x && AjarTimeHandler.Touching(mo, x) && th.GhostsHere() == 2 && !th.paradox && !InBox(mo) && !InBox(x),
					String.Format("go 2's self at (%d,%d), the player at (%d,%d)", x ? x.pos.x : 0, x ? x.pos.y : 0, mo.pos.x, mo.pos.y));
			// (parted once the grace after START is over: crew.zs, CREW_GRACE; it was ot 40 before the grace)
			if (o == AjarTimeHandler.CREW_GRACE + 1)
				Check("go3PartedFromGo2sSelfNoParadox", x && !AjarTimeHandler.Touching(mo, x) && th.parted.Size() > 1 && th.parted[1] && !th.paradox);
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
			if (W(1)) figsAt = th.crewFigures;
			if (W(2))
				Check("go4Of4TheLast", th.crewGo == 4 && th.GhostsHere() == 0 && SaidStarts("Go 4 of 4.") && SaidHas("It is the last this minute holds.")
					&& SaidHas("The minute waits for START.") && h.said.IndexOf("The minute waits for START.") < h.said.IndexOf("It is the last this minute holds."), Said());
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
			if (W(2)) Check("go4Of4", th.crewGo == 4 && SaidStarts("Go 4 of 4."), Said());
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
		if (said1 && level.mapname ~== "RIG") ShutBehind(mo);       // (MAP34 goes on with its own walk: map34.zs)
		else if (said1) Walk(mo, (FOOT, 0));
	}

	// ======================================================================================
	// MODE 3, after the room is over (PLAN.md, "MAP34: the rig's way on shuts behind him"): W open in its mouth; a run
	// east until he is clear of it, and at once straight back at a run: stopped outside, or back under it and it opens
	// again (it does: he is in its opening two tics after it began to shut; he stops 64 inside, the room still over);
	// then out and clear: down within 12 + 4 tics, shut for good; five seconds on; walked back up to: shut, nothing
	// said; then on east to the exit.
	const RUN = 16;
	const SHUT_IN = 16;             // tics from his being clear to its being down (its own 12, and a few)
	int wb, wbAt, clearAt, shutAt, badTics, shutInside, wbRefusals;
	bool gotIn, released, sealedOut;
	double Past(Actor mo) { return way.Past(mo); }
	// on the room's side of it: his middle past its near face
	bool RoomSide(Actor mo) { double along, across; [along, across] = way.Rel(mo.pos.xy); return along < -way.HalfThick(); }
	string WayInfo(Actor mo)
	{
		return String.Format("x %d past %.1f way %.2f behind %d sealed %d wants %d goes %d", mo.pos.x - o.x, Past(mo), way.Opened(),
			way.behind, way.sealed, way.Wants(), th.goes && th.fight == K());
	}
	void ShutBehind(PlayerPawn mo)
	{
		int t = tic;
		bool over = th.won.Find(K()) < th.won.Size();
		// the rule never wants it shut with him in its opening or on the room's side
		if (wb >= 2 && (Past(mo) < 0 || RoomSide(mo)) && !way.Wants()) badTics++;
		if (wb >= 2 && RoomSide(mo) && way.IsShut()) shutInside++;
		if (wb == 0)
		{
			Check("wayOpenInItsMouth", over && way.IsOpen() && th.CrewWayOpen(WayTag()) && !way.behind && !way.sealed && Past(mo) < 0, WayInfo(mo));
			wb = 1; wbAt = t;
		}
		if (wb == 1)
		{
			mo.angle = 0; Walk(mo, (RUN, 0));
			if (way.behind)
			{
				clearAt = t;
				Check("shutsBehindOnceClear", Past(mo) >= AjarCrewWay.BEYOND && Past(mo) < AjarCrewWay.BEYOND + 2 * RUN && !way.sealed && !th.goes && way.Opened() > 0.8,
					String.Format("after %d tics, %s", t - wbAt, WayInfo(mo)));
				wb = 2; wbAt = t;
			}
		}
		if (wb == 2)        // straight back at a run, at once
		{
			mo.angle = 180; Walk(mo, (-RUN, 0));
			if (t - wbAt < 8) Info(String.Format("run back %d: %s", t - wbAt, WayInfo(mo)));
			if (RoomSide(mo)) gotIn = true;         // (a room that is over does not begin again: time.zs, Begin)
			if (!way.behind && !way.sealed) released = true;
			if (way.IsShut() && !shutAt) shutAt = t;
			if (way.sealed || Past(mo) < -64 || t - wbAt >= 70)
			{
				sealedOut = way.sealed;
				Info(String.Format("running back under: %s after %d tics; got under %d, let go %d, shut with him inside %d tics; %s",
					gotIn ? "back in the room" : sealedOut ? "stopped outside" : "neither", t - wbAt, gotIn, released, shutInside, WayInfo(mo)));
				if (sealedOut)
					Check("runBackStoppedOutside", !gotIn && Past(mo) >= 0 && way.IsShut() && badTics == 0 && shutAt - clearAt <= SHUT_IN,
						String.Format("down %d tics after he was clear; %s", shutAt - clearAt, WayInfo(mo)));
				else
					Check("runBackUnderItOpensAgain", gotIn && released && badTics == 0 && way.Wants() && !way.behind && !th.paradox && !th.goes && over,
						WayInfo(mo));
				Stand(mo);
				wb = 3; wbAt = t;
			}
		}
		if (wb == 3)        // out again, at a walk, until clear (sealed already: on at once)
		{
			if (sealedOut) { wb = 4; wbAt = t; }
			else
			{
				mo.angle = 0; Walk(mo, (FOOT, 0));
				if (way.behind) { clearAt = t; shutAt = 0; wb = 4; wbAt = t; }
				else if (t - wbAt > 140) { Check("outAgainShutsBehind", false, WayInfo(mo)); wb = 9; }
			}
		}
		if (wb == 4)
		{
			Stand(mo);
			if (way.IsShut() && !shutAt) shutAt = t;
			if (shutAt)
			{
				Check("downWithinTwelveAndAFew", shutAt - clearAt <= SHUT_IN && over && !th.goes && Past(mo) >= 0,
					String.Format("down %d tics after he was clear; %s", shutAt - clearAt, WayInfo(mo)));
				wb = 5; wbAt = t;
			}
			else if (t - wbAt > 70) { Check("downWithinTwelveAndAFew", false, WayInfo(mo)); wb = 9; }
		}
		if (wb == 5 && t - wbAt >= 1)
		{
			Check("shutForGood", way.sealed && way.IsShut() && !way.Wants() && !th.CrewWayOpen(WayTag()), WayInfo(mo));
			wb = 6; wbAt = t;
		}
		if (wb == 6)
		{
			Stand(mo);
			if (t - wbAt >= 5 * 35)
			{
				Check("stillShutFiveSecondsOn", way.sealed && way.IsShut() && !th.goes && !th.paradox, WayInfo(mo));
				h.said = ""; wbRefusals = th.crewWayRefusals;
				wb = 7; wbAt = t;
			}
		}
		if (wb == 7)        // back up to it from outside, against it for a second
		{
			mo.angle = 180; Walk(mo, (-FOOT, 0));
			if (t - wbAt >= 70)
			{
				Check("walkedBackUpToItShutNothingSaid", way.sealed && way.IsShut() && Past(mo) >= 0 && Past(mo) < 2 && h.said == "" && th.crewWayRefusals == wbRefusals
					&& !th.paradox && !th.goes && over, String.Format("said \"%s\"; %s", h.said, WayInfo(mo)));
				wb = 8; wbAt = t;
			}
		}
		if (wb >= 8) { mo.angle = 0; Walk(mo, (FOOT, 0)); }     // on to the exit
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
				&& mo.pos.x - self.o.x > Lip() + 16 && SaidHas("you are back where you first came in") && th.crewWait, Place(mo) .. "; " .. RoomState());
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
		if (m8 == 6)                    // onto N, START; E's figure at 0:03: the room runs again
		{
			if (th.crewWait) ToStart(mo, sN);
			else if (To(mo, P(256, 1024))) mo.angle = 135;
			if (o == 107 && !th.crewWait)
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
	// MODE 9: the minute waits (crew.zs; PLAN.md, "MAP34: the rig's minute waits for START (built 2026-12-10)")
	int m9, m9At, m9Leg, m9Ot, shotN;
	void Shot(string what) { shotN++; Info(String.Format("shot %d at level tic %d: %s", shotN, level.maptime, what)); }
	int Ghosts() { int n = 0; let it = ThinkerIterator.Create("AjarGhost"); while (it.Next()) n++; return n; }     // (figures too)
	bool AllBefore() { return !pE.state && !p1.state && !p5.state && !p4.state && !p2.state && !p3.state; }
	// legs of a walk, by m9Leg: true once at the last
	bool Path(PlayerPawn mo, int n, Vector2 a, Vector2 b, Vector2 c, Vector2 d)
	{
		if (m9Leg >= n) { Stand(mo); return true; }
		Vector2 p = m9Leg == 0 ? a : m9Leg == 1 ? b : m9Leg == 2 ? c : d;
		if (To(mo, P(p.x, p.y))) m9Leg++;
		return false;
	}
	// into trench 1 off N's south edge and through its time door (2, x 0, y 704..768)
	bool IntoPitDoor(PlayerPawn mo) { return Path(mo, 4, (96, 1000), (96, 860), (96, 736), (-60, 736)); }
	void Step9(int n, int t) { m9 = n; m9At = t; m9Leg = 0; m9Ot = 0; }

	void MinuteWaits(PlayerPawn mo, int t)
	{
		int o = th.ot, s9 = t - m9At;
		if (m9 == 0)                    // in from the start: the room begins on the drop into N
		{
			if (!th.goes) { To(mo, P(160, 1024)); return; }
			Step9(1, t);
		}
		// --- 1: the first entry: ten seconds on N, nothing runs ---
		if (m9 == 1)
		{
			if (s9 < 60) To(mo, P(200, 1200)); else Stand(mo);
			if (s9 == 40) Shot("the first entry's words; the clock waits");
			if (s9 == 350)
			{
				Check("firstEntryTenSecondsNothingRuns", th.crewWait && th.ot == 0 && GoNum() == 1 && th.takes[0].x.Size() == 0 && !Ghosts() && !th.crewFigures
					&& AllBefore() && BoardsRead("000000") && !sN.Thrown() && !sF.Thrown() && ca.setting == 0 && Stair() == 0
					&& SaidHas("This is go 1 of 4.\nIt does not run until you throw START."), String.Format("ot %d %s %s", th.ot, BoardInfo(), Said()));
				Step9(2, t);
			}
			return;
		}
		// lever STAIR used while it waits: refused, the stair down, its picture up
		if (m9 == 2)
		{
			if (!To(mo, pE.pos.xy)) return;
			Go(mo, pE.pos.x - self.o.x, pE.pos.y - self.o.y, 180);
			UseLine(mo, ca.tid);
			Step9(3, t);
			return;
		}
		if (m9 == 3)
		{
			Stand(mo);
			if (s9 == 3)
				Check("stairLeverRefusedWhileItWaits", ca.setting == 0 && th.crewLeversRefused == 1 && Said() == "Nothing answers before the minute runs."
					&& LinePic(ca.tid) ~== "AJKV320" && !th.logs[0].cTic.Size() && th.ot == 0, String.Format("%s, picture %s", Said(), LinePic(ca.tid)));
			if (s9 == 20) Shot("the lever refused");
			if (s9 == 70)
			{
				Check("stairStaysDown", ca.setting == 0 && Stair() == 0 && LinePic(ca.tid) ~== "AJKV320" && th.ot == 0 && th.crewWait, String.Format("stair %d picture %s", Stair(), LinePic(ca.tid)));
				Step9(4, t);
			}
			return;
		}
		// --- 2: a pit's time door before START: no go spent, back where he came in ---
		if (m9 == 4)
		{
			if (th.crewWaitDoors == 0) { IntoPitDoor(mo); return; }
			Stand(mo);
			if (m9Ot == 0) m9Ot = t;
			if (t == m9Ot + 2)
				Check("pitDoorBeforeStartSpendsNoGo", GoNum() == 1 && th.takes.Size() == 1 && th.crewWait && th.crewGo == 1 && th.ot == 0 && !InBox(mo) && th.at == 0
					&& (mo.pos - th.crewEntry).Length() < 1 && !BoxShut() && !th.crewFull && th.crewWaitDoors == 1
					&& Said() == "The minute has not begun: no go is spent.\nYou are back where you came in.",
					String.Format("%s at (%.0f,%.0f), first came in at (%.0f,%.0f)", Said(), mo.pos.x - self.o.x, mo.pos.y - self.o.y, th.crewEntry.x - self.o.x, th.crewEntry.y - self.o.y));
			if (t == m9Ot + 20) Shot("the pit's time door before START");
			if (t == m9Ot + 40) Step9(5, t);
			return;
		}
		// --- 3: START on N: the clock from 0; E held at 0:03 (no figure); START again: refused ---
		if (m9 == 5)
		{
			if (th.crewWait) { ToStart(mo, sN); return; }
			Step9(6, t);
		}
		if (m9 == 6)
		{
			if (o == 2) Check("startOnNTheMinuteRuns", th.crewStarts == 1 && GoNum() == 1 && SaidStarts("The minute runs.") && sN.Thrown() && sF.Thrown() && !th.crewWait, Said());
			if (o == 20) Shot("START thrown on N");
			if (o == 35)
				Check("theClockRunsFromStart", th.takes[0].x.Size() == 35 && ((th.takes[0].x[0], th.takes[0].y[0]) - sN.pos.xy).Length() < 1 && th.crewGo == 1,
					String.Format("record %d at ot %d, from (%.0f,%.0f)", th.takes[0].x.Size(), o, th.takes[0].x[0] - self.o.x, th.takes[0].y[0] - self.o.y));
			if (o < 250) { if (To(mo, pE.pos.xy)) mo.angle = 180; }
			if (o == 106) Check("go1HoldsEAt3NoFigure", pE.state == 2 && pE.heldBy == 1 && !pE.fig && !th.crewFigures, Posts());
			if (o == 250) Check("go1PaysE", pE.state == 4, Posts());
			if (o >= 250)
			{
				if (!To(mo, sN.pos.xy)) return;
				Step9(7, t);
				m9Ot = o;
				Throw(mo, sN);
			}
			return;
		}
		if (m9 == 7)
		{
			Stand(mo);
			if (s9 == 2)
				Check("startAgainRefusedTheClockUnchanged", !th.crewWait && th.ot == m9Ot + 2 && th.crewStarts == 1 && th.crewStartRefused == 1 && Said() == "The minute is running."
					&& sN.Thrown() && GoNum() == 1, String.Format("ot %d (thrown at %d) %s", th.ot, m9Ot, Said()));
			if (s9 == 20) Shot("START thrown again");
			if (s9 == 40) Step9(8, t);
			return;
		}
		// into the pit's time door: go 2, the minute waiting in the box
		if (m9 == 8)
		{
			if (GoNum() == 1) { IntoPitDoor(mo); return; }
			Step9(9, t);
		}
		// --- 4: go 2 waits: ten seconds in the box, then in F; nothing runs; the boards show go 1's posts ---
		if (m9 == 9)
		{
			Stand(mo);
			if (W(2))
				Check("go2WaitsInTheBox", InBox(mo) && th.at == 1 && th.crewWait && th.ot == 0 && GoNum() == 2 && !Ghosts() && SaidStarts("Go 2 of 4.")
					&& SaidHas("The minute waits for START.") && BoardsRead(LastLamps()) && Lamps(bN).Left(1) == "2", String.Format("%s %s", Said(), BoardInfo()));
			if (W(20)) Shot("go 2's words in the box");
			if (W(350))
			{
				Check("go2TenSecondsInTheBoxNothingRuns", InBox(mo) && th.crewWait && th.ot == 0 && th.takes[1].x.Size() == 0 && !Ghosts() && BoardsRead(LastLamps()), BoardInfo());
				Step9(10, t);
			}
			return;
		}
		if (m9 == 10)                   // out into F, a second there
		{
			if (!Path(mo, 2, (1376, 1184), (1250, 1150), (0, 0), (0, 0))) return;
			if (m9Leg == 2 && !m9Ot) m9Ot = t;
			if (t < m9Ot + 35) return;
			Check("go2InFNothingRuns", !InBox(mo) && th.crewWait && th.ot == 0 && !Ghosts() && BoardsRead(LastLamps()) && Lamps(bN).Left(1) == "2" && Lamps(bF).Left(1) == "2",
				BoardInfo());
			Go(mo, 912, 704, 180);      // onto P2's plate in the booth
			Step9(11, t);
			return;
		}
		if (m9 == 11)                   // P2's plate: pressed, s stays shut while it waits
		{
			Stand(mo);
			if (s9 < 40) return;
			bool pressed = false;
			let it = ThinkerIterator.Create("AjarPlate");
			AjarPlate pl;
			while (pl = AjarPlate(it.Next())) if (pl.args[1] == sS.args[0] && pl.pressed) pressed = true;
			Check("shutterStaysShutWhileItWaits", pressed && SOpen() < 0.01 && !p2.state && th.crewWait, String.Format("pressed %d s %.2f", pressed, SOpen()));
			Step9(12, t);
			return;
		}
		if (m9 == 12)                   // the booth's time door (6), then time door 1 from F: still go 2
		{
			if (th.crewWaitDoors < 2) { Path(mo, 3, (1000, 760), (1072, 760), (1072, 680), (0, 0)); return; }
			if (!m9Ot) m9Ot = t;
			Stand(mo);
			if (t == m9Ot + 2)
				Check("boothDoorBeforeStartStillGo2", InBox(mo) && th.at == 1 && GoNum() == 2 && th.takes.Size() == 2 && th.crewWait && th.crewGo == 2 && th.ot == 0
					&& Said() == "The minute has not begun: this is still go 2 of 4.", Said());
			if (t == m9Ot + 20) Shot("the booth's time door before START");
			if (t == m9Ot + 40) { Step9(13, t); m9Ot = 0; }
			return;
		}
		if (m9 == 13)
		{
			if (th.crewWaitDoors < 3) { Path(mo, 3, (1376, 1184), (1300, 1184), (1480, 1184), (0, 0)); return; }
			if (!m9Ot) m9Ot = t;
			Stand(mo);
			if (t == m9Ot + 2)
				Check("timeDoor1AndOutStillGo2", InBox(mo) && GoNum() == 2 && th.takes.Size() == 2 && th.crewWait && th.ot == 0 && !Ghosts()
					&& Said() == "The minute has not begun: this is still go 2 of 4.", Said());
			if (t == m9Ot + 20) Step9(14, t);
			return;
		}
		// --- 5: START in F: go 1's self from N's START to E, the lamps this go's ---
		if (m9 == 14)
		{
			if (th.crewWait) { ToStart(mo, sF); return; }
			Step9(15, t);
		}
		if (m9 == 15)
		{
			Stand(mo);
			AjarGhost e = Self(0);
			if (o == 1)
				Check("go1sSelfAppearsAtNsStart", e && (e.pos.xy - sN.pos.xy).Length() <= 9 && th.GhostsHere() == 1 && (mo.pos.xy - sF.pos.xy).Length() < 1 && th.crewStarts == 2,
					String.Format("go 1's self at (%.0f,%.0f)", e ? e.pos.x - self.o.x : 0, e ? e.pos.y - self.o.y : 0));
			if (o == 106) Check("go1sSelfHoldsEAgain", pE.state == 2 && pE.heldBy == 2 && !pE.fig && e && pE.On(e), Posts());
			if (o == 107) Check("theLampsAreTheRunningGos", BoardsRead("200000") && !th.crewWait, BoardInfo());
			if (o == 120)
			{
				Go(mo, 1930, 1184, 0);
				Anew(mo);
				Step9(16, t);
			}
			return;
		}
		// --- 6: the plate that forgets: back on N, go 1, waiting at 0:00, every lamp dark ---
		if (m9 == 16)
		{
			Stand(mo);
			if (s9 == 2)
				Check("anewBackOnNWaitingDark", GoNum() == 1 && th.crewGo == 1 && th.crewWait && th.ot == 0 && !InBox(mo) && (mo.pos - th.crewEntry).Length() < 1
					&& !Ghosts() && BoardsRead("000000") && !sN.Thrown() && !sF.Thrown() && SaidHas("you are back where you first came in")
					&& SaidHas("The minute waits for START."), String.Format("%s %s", Said(), BoardInfo()));
			if (s9 == 20) Shot("the plate that forgets");
			if (s9 == 40) { Tally(); Step9(17, t); }
			return;
		}
		Stand(mo);
	}

	// ======================================================================================
	// MODE 10: the grace after START (crew.zs, CREW_GRACE; PLAN.md, "MAP34: after START the earlier selves cannot be
	// touched for three seconds (built 2026-12-11)")
	int m10, m10Leg, plateAt2, plateAt3, heldAt3, touchOt, touchTics;
	bool paleAt3;
	bool P2Pressed()
	{
		let it = ThinkerIterator.Create("AjarPlate");
		AjarPlate pl;
		while (pl = AjarPlate(it.Next())) if (pl.args[1] == sS.args[0] && pl.pressed) return true;
		return false;
	}
	static bool Pale(Actor a) { return a && abs(a.alpha - AjarTimeHandler.PALE_ALPHA) < 0.01 && a.GetRenderStyle() == STYLE_Translucent; }
	static bool Whole(Actor a) { return a && a.alpha == 1 && a.GetRenderStyle() == STYLE_Normal; }
	// go 2's way (room coordinates, at 12 a tic): from F's START down the step into the booth onto P2's plate (legs
	// 0..2), and from it to the booth's time door 6 (legs 3..5)
	Vector2 Way10(int i)
	{
		switch (i)
		{
		case 0: return (928, 920); case 1: return (928, 860); case 2: return (912, 704);
		case 3: return (1000, 760); case 4: return (1072, 760);
		}
		return (1072, 680);
	}
	// the legs of go 2's way up to leg n (not included): true once there
	bool Walk10(PlayerPawn mo, int n)
	{
		if (m10Leg >= n) { Stand(mo); return true; }
		Vector2 p = Way10(m10Leg);
		if (To(mo, P(p.x, p.y), 12)) m10Leg++;
		return false;
	}
	string Selves10(Actor mo, Actor e)
	{
		return String.Format("go 2's self at (%.0f,%.0f) alpha %.2f style %d, the player at (%.0f,%.0f), parted %d",
			e ? e.pos.x - o.x : 0, e ? e.pos.y - o.y : 0, e ? e.alpha : -1, e ? e.GetRenderStyle() : -1, mo.pos.x - o.x, mo.pos.y - o.y,
			th.parted.Size() > 1 ? th.parted[1] : -1);
	}

	// Go 1: START on N, into the pit's time door. Go 2: START on F's spot, to P2's plate at 12 a tic (pressed well
	// inside three seconds), on it until 0:08.6, out by the booth's time door. Go 3: START from 44 north of F's spot
	// (the two boxes clear of each other at tic 0), and at once after go 2's self at 16 a tic, on it for ten
	// tics: no paradox; go 2's self pale at ot 1, on P2's plate as in go 2, whole at CREW_GRACE + 1. Then into
	// the booth after it, onto it: the paradox, "You touched your earlier self.".
	void Grace(PlayerPawn mo, int t)
	{
		int o = th.ot, gr = AjarTimeHandler.CREW_GRACE;
		if (m10 == 0)                   // in from the start: the room begins on the drop into N
		{
			if (!th.goes) { To(mo, P(160, 1024)); return; }
			m10 = 1;
		}
		if (m10 == 1)                   // go 1: START on N, into the pit's time door
		{
			if (GoNum() == 1)
			{
				if (th.crewWait) ToStart(mo, sN);
				else IntoPitDoor(mo);
				return;
			}
			m10 = 2; m10Leg = 0;
		}
		if (m10 == 2)                   // go 2: START on F's spot, P2's plate, the booth's time door
		{
			if (GoNum() == 2)
			{
				if (th.crewWait) { ToStart(mo, sF); return; }
				if (!plateAt2 && P2Pressed())
				{
					plateAt2 = o;
					Info(String.Format("go 2 presses P2's plate at ot %d", o));
				}
				if (!Walk10(mo, 3) || o < 300) return;
				Walk10(mo, 6);
				return;
			}
			m10 = 3; m10Leg = 0;
		}
		Vector2 beside = sF.pos.xy + (0, 44);
		if (m10 == 3)                   // go 3 waits in the box: out into F, START from 44 north of F's spot
		{
			if (InBox(mo)) { To(mo, P(1376, 1184)); return; }
			if (th.crewWait)
			{
				if (!To(mo, beside)) return;
				mo.SetOrigin((beside, mo.pos.z), false);
				mo.angle = 0;
				mo.vel = (0, 0, 0);
				mo.ClearInterpolation();
				UseLine(mo, sF.tid);
				return;
			}
			m10 = 4;
		}
		AjarGhost e = Self(1), e1 = Self(0);
		if (m10 == 4)
		{
			if (o == 1)
				Check("graceGo3BeginsClearOfGo2sSelfBothSelvesPale", e && e1 && (e.pos.xy - sF.pos.xy).Length() <= 13 && !AjarTimeHandler.Touching(mo, e)
					&& (mo.pos.xy - beside).Length() < 1 && Pale(e) && Pale(e1) && th.crewStarts == 3 && GoNum() == 3 && !th.paradox, Selves10(mo, e));
			if (o >= 1 && e)
			{
				bool touching = AjarTimeHandler.Touching(mo, e);
				if (touching && o < gr) touchTics++;
				if (!touchOt && touching) touchOt = o;
				if (!touchOt || o < touchOt + 10) To(mo, e.pos.xy, 16);
				else Stand(mo);
			}
			if (!plateAt3 && P2Pressed()) { plateAt3 = o; heldAt3 = th.CrewRealOn(mo, p2); paleAt3 = Pale(e); }
			if (o == 60)
				Check("graceWalkThroughGo2sSelfNoParadox", touchOt > 0 && touchOt < 35 && touchTics >= 5 && !th.paradox && !th.paradoxes && e
					&& !AjarTimeHandler.Touching(mo, e) && th.parted.Size() > 1 && !th.parted[1],
					String.Format("touched from ot %d, %d tics; %s", touchOt, touchTics, Selves10(mo, e)));
			// (a replayed self presses a plate the tic after the go that made it did: so on main's code before the grace
			// too, measured 2026-12-11 with go 3 standing beside it, 60 after 59)
			if (o == gr)
				Check("graceGo2sSelfOnP2sPlateAsInGo2", plateAt2 > 0 && plateAt3 == plateAt2 + 1 && plateAt3 < gr && heldAt3 == 2 && paleAt3,
					String.Format("go 2 pressed it at ot %d, its self at %d (on P2: %d, pale %d)", plateAt2, plateAt3, heldAt3, paleAt3));
			if (o == gr + 1)
			{
				Check("graceOverGo2sSelfWholePartedNoParadox", Whole(e) && Whole(e1) && !AjarTimeHandler.Touching(mo, e) && th.parted.Size() > 1 && th.parted[1]
					&& !th.paradox, Selves10(mo, e));
				m10 = 5; m10Leg = 0;
			}
			return;
		}
		if (m10 == 5)                   // after the grace: into the booth after go 2's self, onto it
		{
			if (th.paradox)
			{
				Check("touchAfterTheGraceIsTheParadox", th.paradoxes == 1 && th.paradoxCopy == 2 && pdxAt > gr && th.paradoxWhy == "" && GoNum() == 3,
					String.Format("at ot %d, copy %d, why \"%s\"", pdxAt, th.paradoxCopy, th.paradoxWhy));
				Tally();
				m10 = 6;
				return;
			}
			if (o > 600) { Check("touchAfterTheGraceIsTheParadox", false, "no paradox by ot 600"); Tally(); m10 = 6; return; }
			if (Walk10(mo, 2) && e) To(mo, e.pos.xy);
			return;
		}
		Stand(mo);
	}

	// ======================================================================================
	// MODE 1: views (go 1, nothing held: every post's figure in its time; each pose held 90 tics, the shot in the middle)
	void View(string what, int t) { viewN++; Info(String.Format("view %d at t=%d (level tic %d): %s", viewN, t, level.maptime, what)); }

	void Views(PlayerPawn mo, int t)
	{
		Stand(mo);
		// the minute waits: N's west wall, the clock waiting
		if (t == 1) Go(mo, 420, 1290, 180, -8);
		if (t == 2) Plates();
		if (t == 60) View("N's west wall while the minute waits: lever STAIR, the board and TEST RIG, lever START and its plate; the clock 0:00 waiting", t);
		if (t == 95) Throw(mo, sN);
		if (t <= 95 || th.crewWait) return;
		t = th.ot + 2;              // (the views as before START: the room on from about tic 2)
		if (t == 3) Go(mo, 300, 990, 150);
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
		if (t == 1595) Go(mo, 1100, 1100, 0, -6);
		if (t == 1640) View("F's east wall: W, lever START (thrown) and its plate, time door 1, the board with TEST RIG over it", t);
	}
}
