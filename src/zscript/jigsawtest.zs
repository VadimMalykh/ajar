// The jigsaw wall lab's tests (map JIGSAW, tools/map_jigsaw.py; the lock jigsaw.zs; PLAN.md, "The jigsaw wall lab").
//   MAP=JIGSAW MODE=n tools/smoke.sh (the lab's own copy of its docker line: TIMEOUT 400 on a busy machine)
//   1  views: in order, swapped, shuffled, the leaves, the hall seen back from the yard, the automap (screenshots,
//      tools/smoke_JIGSAW_1.cfg: one at 50 + 70 n)
//   2  sight lines (J1, J2: rays traced through the row, carried back) and the lock (J5)
//   3  walking (J3), and walking along the hung leaves (J6)
//   4  bodies wider than one opening (J4): mancubus, cyberdemon, spider mastermind, a baron as the control; in order
//      and with two neighbours swapped
//   5  the same with one opening in the way leading far off; hitscans and rockets across a seam; splash; sound
//   6  views of the bodies astride the openings (screenshots, tools/smoke_JIGSAW_6.cfg)
// The row: frame k (line 100 + k) at x 128 + 64k .. 192 + 64k, its line at y 528, facing the hall (south); far side k
// (line 200 + k, door k's: RED 1 .. PINK 6) at the same x, its line at y 1520, facing the yard (north). Door j hung in
// frame k carries a point across frame k's line by (64 (j - k), 992), and back across far side j's by the opposite.

// Something to shoot at that stays where it is put and keeps count: hits, and of those splash.
class JigsawDummy : Actor
{
	int hits, splash;
	Default
	{
		Radius 16;
		Height 56;
		Health 100000;
		Mass 100000;
		+SHOOTABLE +SOLID +NOBLOOD +DONTTHRUST +NOGRAVITY
	}
	States
	{
	Spawn:
		POSS A -1;
		Stop;
	}
	override int DamageMobj(Actor inflictor, Actor source, int damage, Name mod, int flags, double angle)
	{
		hits++;
		if (flags & DMG_EXPLOSION) splash++;
		return 0;
	}
}

// One scripted walk: the player or a monster, from a place, a way, a speed, for some tics, the six doors in an order.
class JigsawRun play
{
	string name, who;
	class<Actor> cls;          // null: the player
	double x, y, ang, speed;
	int tics, order;
	bool fromHere;             // start where the last run left the player
	int expect;                // 1: must cross once, 0: must not cross, -1: either (said, not checked)
	bool leaves;               // the leaves hung as they stand (else hidden; they are not solid either way)
	bool wantFree;             // must end free: not with its box over a wall (and the player: having walked on)
	bool fromTrap;             // start where the player was caught (JigsawTest.trap)
	// what happened
	Actor a;
	Vector2 start, last, lastSet;
	int jumps, blocked, health0, crossTic, woke;
	Vector2 drift;             // a monster: what moved it besides the script's steps (its own walk, if it woke)
	string drifts;             // ... when, and how much (the first few)
	int nDrifts;
	Vector2 jFrom, jMove, jTo;
}

class JigsawTest : EventHandler
{
	const FRAME = 100;
	const ROW_X = 192;
	const ROW_END = 576;
	const PITCH = 64;
	const FY = 528;            // the frames' lines
	const YY = 1520;           // the far sides' lines
	const DY = 992;
	const MOUTH = 512;         // the hall's north wall: the row's mouth
	const WALK = 8.33;
	const RUN = 16.67;
	// the orders: frame 1..6 holds door ...
	enum EOrders { NONE, INORDER, SWAP34, APART34, SHUFFLE, FAR41, SHIFTED, MISSING6, ONLY1, SPLIT34 }
	static const string ORDER_NAMES[] = { "none hung", "in order", "3 and 4 swapped", "3 holds 6, 4 holds 1 (2 3 6 1 4 5)",
		"shuffled (5 3 6 1 4 2)", "1 and 4 swapped (4 2 3 1 5 6)", "shifted (2 3 4 5 6 1)", "1 to 5, frame 6 empty", "door 1 in frame 1 only", "3 holds 5, 4 holds 2 (1 3 5 2 4 6)" };

	int tic, cur, tt, checks, fails, mode;
	int current;               // the order hung now (-1: not set yet)
	bool leavesShown;
	AjarHandler h;
	JigsawLock lock;
	AjarDoor door[7];
	Array<Actor> made;
	Array<JigsawRun> runs;
	int runIdx, runTic;
	bool runsDone;
	JigsawRun prev;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "JIGSAW"; }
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
	void Done(string what) { Console.Printf("AJARTEST %sDone=1 checks=%d failed=%d", what, checks, fails); }

	// --- the row ------------------------------------------------------------------------------------------------
	static int DoorIn(int order, int k)
	{
		static const int ORDERS[] = {
			0, 0, 0, 0, 0, 0,
			1, 2, 3, 4, 5, 6,
			1, 2, 4, 3, 5, 6,
			2, 3, 6, 1, 4, 5,
			5, 3, 6, 1, 4, 2,
			4, 2, 3, 1, 5, 6,
			2, 3, 4, 5, 6, 1,
			1, 2, 3, 4, 5, 0,
			1, 0, 0, 0, 0, 0,
			1, 3, 5, 2, 4, 6 };
		return k >= 1 && k <= 6 ? ORDERS[order * 6 + k - 1] : 0;
	}
	static int FrameOf(int order, int j) { for (int k = 1; k <= 6; k++) if (DoorIn(order, k) == j) return k; return 0; }
	static int Slot(double x) { return int(floor((x - ROW_X) / PITCH)) + 1; }      // the frame (or far side) over x
	static bool InRow(double x1, double x2) { return x1 >= ROW_X - 0.001 && x2 <= ROW_END + 0.001; }
	// what a crossing of frame k's line (hall to yard) adds, door j hung in it; and of far side j's (yard to hall)
	Vector2 ShiftOut(int order, int k) { int j = DoorIn(order, k); return (PITCH * (j - k), DY); }
	Vector2 ShiftBack(int order, int j) { int k = FrameOf(order, j); return (PITCH * (k - j), -DY); }
	string OrderString(int order)
	{
		string s = "";
		for (int k = 1; k <= 6; k++) s = s .. (k > 1 ? " " : "") .. DoorIn(order, k);
		return s;
	}

	void Leaves(bool show)
	{
		leavesShown = show;
		for (int j = 1; j <= 6; j++) if (door[j] && door[j].frame) { if (show) door[j].Show(); else door[j].Hide(); }
	}

	// Hang the six as `order` says (by the game's own Hang and Unhang, as a hand would); doors not hung lean again.
	void Arrange(int order, bool show = false)
	{
		if (order != current)
		{
			for (int k = 1; k <= 6; k++)
			{
				AjarFrame f = h.FindFrame(FRAME + k);
				if (f && f.door) h.Unhang(f);
			}
			h.carried = null;
			for (int k = 1; k <= 6; k++)
			{
				int j = DoorIn(order, k);
				if (j) h.Hang(door[j], h.FindFrame(FRAME + k));
			}
			static const int leanX[] = { 0, 64, 160, 256, 512, 608, 704 };
			for (int j = 1; j <= 6; j++)
			{
				if (door[j].frame) continue;
				door[j].carried = false;
				door[j].SetOrigin((leanX[j], 40, 0), false);
				door[j].angle = 90;
				door[j].Show();
			}
			current = order;
		}
		Leaves(show);
	}

	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
	}
	static double Toward(double x, double y, double tx, double ty) { return VectorAngle(tx - x, ty - y); }
	string Where(Actor a)
	{
		if (!a) return "gone";
		string r = a.pos.y < 800 ? "hall" : a.pos.y > 1300 ? "yard" : "?";
		return String.Format("%s (%.2f,%.2f,%.1f)", r, a.pos.x, a.pos.y, a.pos.z);
	}
	Actor Make(class<Actor> cls, double x, double y, double ang = 270)
	{
		Actor a = Actor.Spawn(cls, (x, y, FloorAt((x, y))));
		if (!a) return null;
		a.angle = ang;
		made.Push(a);
		return a;
	}
	void ClearMade()
	{
		for (int i = 0; i < made.Size(); i++) if (made[i]) made[i].Destroy();
		made.Clear();
	}
	// Ajar's monster sense is given after a spawn (AjarHandler.WorldThingSpawned): taken away again, as the eight doors lab does
	static void Strip(Actor a)
	{
		if (!a) return;
		let si = a.FindInventory("AjarSense");
		if (si) si.Destroy();
	}
	JigsawDummy Dummy(double x, double y) { return JigsawDummy(Make("JigsawDummy", x, y)); }

	// --- the tic -----------------------------------------------------------------------------------------------
	override void WorldLoaded(WorldEvent e)
	{
		current = -1;
	}

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		if (!h)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			lock = JigsawLock.Get();
			for (int j = 1; j <= 6; j++) door[j] = h.DoorOf(j);
			mode = CVar.GetCVar("ajar_autotest").GetInt();
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			if (lock) lock.quiet = mode != 2;
		}
		cur = 5;
		if (mode == 1) Views(mo);
		else if (mode == 2) { Sights(mo); }
		else if (mode == 3 || mode == 4 || mode == 5) RunTick(mo);
		else if (mode == 6) Bodies(mo);
		tic++;
	}

	// === MODE=1: views (one pose at 20 + 70 n, a screenshot at 50 + 70 n) =====================================
	const VW_X = 40;
	const VE_X = 728;
	void View(Actor mo, int n, double x, double y, double ang, string what, double pitch = 0)
	{
		if (tic == 20 + 70 * n)
		{
			Pose(mo, x, y, ang, pitch);
			Info(String.Format("view %d: %s; the doors %s, leaves %s; at (%.0f,%.0f) facing %.1f", n, what, OrderString(current),
				leavesShown ? "shown" : "hidden", x, y, ang));
		}
		if (tic == 45 + 70 * n) ViewCheck(mo, String.Format("view%d", n), current, x, y);
	}
	// before the screenshot (50 + 70 n): the eye where posed, and the frames hold what the view says (as the lock reads them)
	void ViewCheck(Actor mo, string name, int order, double x, double y)
	{
		let l = JigsawLock.Get();
		bool same = l != null;
		for (int k = 1; k <= 6 && l; k++) if (l.at[k] != DoorIn(order, k)) same = false;
		double off = (mo.pos.xy - (x, y)).Length();
		Check(name, same && off < 1, String.Format("the eye %.2f from its place, the frames hold %s as the lock reads them", off,
			same ? "the order shown" : "SOMETHING ELSE"));
	}
	void Before(int n, int order, bool show) { if (tic == 10 + 70 * n) Arrange(order, show); }
	void Spots(Actor mo, int n, string what)
	{
		View(mo, n, 384, 120, 90, what .. ": straight on from 408 back");
		View(mo, n + 1, VW_X, 300, Toward(VW_X, 300, 384, 528), what .. ": at a slant from the west end");
		View(mo, n + 2, VE_X, 300, Toward(VE_X, 300, 384, 528), what .. ": at a slant from the east end");
		View(mo, n + 3, 384, 470, 90, what .. ": close to the seam of frames 3 and 4 (58 from it)");
	}
	void Views(Actor mo)
	{
		Before(0, INORDER, true);
		View(mo, 0, 384, 120, 90, "J1 in order, the leaves as they hang: straight on from 408 back");
		Before(1, INORDER, false);
		View(mo, 1, 384, 120, 90, "J1 in order: straight on from 408 back");
		View(mo, 2, 384, 330, 90, "J1 in order: straight on from 198 back");
		View(mo, 3, VW_X, 300, Toward(VW_X, 300, 384, 528), "J1 in order: at a slant from the west end");
		View(mo, 4, VE_X, 300, Toward(VE_X, 300, 384, 528), "J1 in order: at a slant from the east end");
		View(mo, 5, 384, 470, 90, "J1 in order: close to the seam of frames 3 and 4 (58 from it)");
		View(mo, 6, 330, 470, Toward(330, 470, 384, 528), "J1 in order: close to the seam of 3 and 4, at a slant");
		Before(7, SWAP34, false);
		Spots(mo, 7, "J2 doors 3 and 4 swapped");
		Before(11, SHUFFLE, false);
		Spots(mo, 11, "J2 shuffled");
		Before(15, INORDER, true);
		View(mo, 15, VW_X, 300, Toward(VW_X, 300, 384, 528), "J6 in order, the leaves as they hang: from the west end");
		View(mo, 16, VE_X, 300, Toward(VE_X, 300, 384, 528), "J6 the leaves: from the east end");
		View(mo, 17, 384, 380, 90, "J6 the leaves: straight on from 148 back");
		View(mo, 18, 96, 476, Toward(96, 476, 680, 476), "J6 the leaves: along the wall from the west, 36 out from it");
		Before(19, INORDER, true);
		View(mo, 19, 384, 1900, 270, "back from the yard, in order: the hall through the six far sides");
		Before(20, SHUFFLE, true);
		View(mo, 20, 384, 1900, 270, "back from the yard, shuffled");
		Before(21, INORDER, true);
		View(mo, 21, 384, 1650, 90, "the yard itself, looked at directly (what the window shows)");
		if (tic == 20 + 70 * 22) mo.GiveInventory("Allmap", 1);
		View(mo, 22, 384, 120, 90, "the automap, in order (the cfg opens it)");
		if (tic == 50 + 70 * 22) Done("views");          // (the cfg quits at about 1610)
	}

	// === MODE=2: sight lines (J1, J2) and the lock (J5) ==============================================================
	// A ray from the eye (41 over the floor), level, aimed at (x, 528) on the row's portal lines. Where it ends,
	// carried back by the door of the frame it went through, must lie on the ray as aimed: true to its own door.
	// Carried back by the in-order shift (0, 992) it lies on the ray only where the door is in its place: straight.
	int rays, raysStraight, raysOwn, raysOnePortal;
	double worstOwn;
	Vector3 hit;
	int portals;
	double po, ps;
	void Ray(Actor mo, double x, int order)
	{
		Vector2 eye = mo.pos.xy;
		Vector2 dir = ((x, FY) - eye).Unit();
		FLineTraceData d;
		mo.LineTrace(VectorAngle(dir.x, dir.y), 8192, 0, TRF_THRUACTORS, 41, 0, 0, d);
		hit = d.HitLocation;
		portals = d.NumPortals;
		int k = Slot(x);
		Vector2 own = hit.xy - ShiftOut(order, k), straight = hit.xy - (0, DY);
		po = abs(dir.x * (own.y - eye.y) - dir.y * (own.x - eye.x));
		ps = abs(dir.x * (straight.y - eye.y) - dir.y * (straight.x - eye.x));
	}
	void Sweep(Actor mo, string name, double ex, double ey, int order)
	{
		Pose(mo, ex, ey, 90);
		rays = raysStraight = raysOwn = raysOnePortal = 0;
		int hidden = 0;
		worstOwn = 0;
		Array<int> straightIn, raysIn;
		for (int k = 0; k < 7; k++) { straightIn.Push(0); raysIn.Push(0); }
		for (double x = ROW_X + 0.25; x < ROW_END; x += 0.5)
		{
			Ray(mo, x, order);
			rays++;
			int k = Slot(x);
			// a ray at a slant that meets the hall's wall beside the row (the jamb) before the portal line: hidden
			if (portals == 0 && hit.y <= FY + 0.01 && hit.y >= MOUTH - 0.01) { hidden++; continue; }
			raysIn[k]++;
			if (portals == 1) raysOnePortal++;
			if (po < 0.01) raysOwn++;
			if (ps < 0.01) { raysStraight++; straightIn[k]++; }
			worstOwn = max(worstOwn, po);
		}
		string per = "";
		for (int k = 1; k <= 6; k++) per = per .. String.Format(" %d/%d", straightIn[k], raysIn[k]);
		Info(String.Format("%s, eye (%.0f,%.0f), doors %s: %d rays, %d stopped by the jamb at the row's end, %d through one portal, %d true to their own door (worst off "
			.. "by %.6f), %d straight (by frame:%s)", name, ex, ey, OrderString(order), rays, hidden, raysOnePortal, raysOwn, worstOwn,
			raysStraight, per));
		int want = 0;
		for (int k = 1; k <= 6; k++) if (DoorIn(order, k) == k) want += raysIn[k];
		Check(name, raysOnePortal == rays - hidden && raysOwn == rays - hidden && raysStraight == want,
			String.Format("%d rays, %d stopped by the jamb: one portal %d, own door %d, straight %d (want %d: the frames whose door is in place)",
			rays, hidden, raysOnePortal, raysOwn, raysStraight, want));
	}
	// The rays at a seam: 0.01 west of it, on it, 0.01 east of it.
	void Seams(Actor mo, string name, double ex, double ey, int order)
	{
		Pose(mo, ex, ey, 90);
		int fine = 0, n = 0;
		for (int s = 1; s <= 5; s++)
		{
			double sx = ROW_X + PITCH * s;
			string said = "";
			for (int i = -1; i <= 1; i++)
			{
				double x = sx + 0.01 * i;
				Ray(mo, x, order);
				// which of the two lines took it: the west one's door (frame s) or the east one's (s + 1)
				Vector2 eye = mo.pos.xy, dir = ((x, FY) - eye).Unit();
				Vector2 w = hit.xy - ShiftOut(order, s), e = hit.xy - ShiftOut(order, s + 1);
				double pw = abs(dir.x * (w.y - eye.y) - dir.y * (w.x - eye.x)), pe = abs(dir.x * (e.y - eye.y) - dir.y * (e.x - eye.x));
				string took = portals != 1 ? "NEITHER" : pw < 0.01 && pe < 0.01 ? "both alike" : pw < 0.01 ? "west" : pe < 0.01 ? "east" : "NONE";
				said = said .. String.Format("  %+.2f: %d portal(s), ends (%.1f,%.1f), taken by %s", 0.01 * i, portals, hit.x, hit.y, took);
				n++;
				if (portals == 1 && took != "NONE" && (i == 0 || (i < 0 ? (took == "west" || took == "both alike") : (took == "east" || took == "both alike")))) fine++;
			}
			Info(String.Format("%s seam %d|%d at x %.0f:%s", name, s, s + 1, sx, said));
		}
		Check(name, fine == n, String.Format("%d of %d rays at the seams through one portal, the right one", fine, n));
	}

	double ShutterGap()
	{
		let it = level.CreateSectorTagIterator(960);
		int i = it.Next();
		if (i < 0) return -1;
		Sector sec = level.sectors[i];
		return sec.ceilingplane.ZatPoint(sec.centerspot) - sec.floorplane.ZatPoint(sec.centerspot);
	}
	void LockIs(string name, int inPlace, int longest, bool open)
	{
		Check(name, lock.inPlace == inPlace && lock.longest == longest && lock.whole == open,
			String.Format("doors %d %d %d %d %d %d: in place %d (want %d), longest run %d (want %d), whole %d; said \"%s\"",
			lock.at[1], lock.at[2], lock.at[3], lock.at[4], lock.at[5], lock.at[6], lock.inPlace, inPlace, lock.longest, longest,
			lock.whole, lock.said));
	}
	// The player hangs door j in frame k with his own USE on the frame (AjarHandler.UseFrame), carrying it.
	void HangByHand(Actor mo, int j, int k)
	{
		AjarDoor d = door[j];
		AjarFrame f = h.FindFrame(FRAME + k);
		if (d.frame) h.Unhang(d.frame);
		h.carried = d;
		d.carried = true;
		d.Hide();
		h.UseFrame(f, mo);
		current = -1;
	}

	int opens0, shuts0;
	void Sights(Actor mo)
	{
		// J1, in order
		if (At()) Arrange(INORDER);
		if (At()) Sweep(mo, "j1RaysStraightOn", 384, 120, INORDER);
		if (At()) Sweep(mo, "j1RaysClose", 384, 470, INORDER);
		if (At()) Sweep(mo, "j1RaysFromWest", VW_X, 300, INORDER);
		if (At()) Sweep(mo, "j1RaysFromEast", VE_X, 300, INORDER);
		if (At()) Seams(mo, "j1Seams", 300, 300, INORDER);
		// J2: swapped, then shuffled
		if (At()) Arrange(SWAP34);
		if (At()) Sweep(mo, "j2SwapStraightOn", 384, 120, SWAP34);
		if (At()) Sweep(mo, "j2SwapFromWest", VW_X, 300, SWAP34);
		if (At()) Sweep(mo, "j2SwapFromEast", VE_X, 300, SWAP34);
		if (At()) Arrange(SHUFFLE);
		if (At()) Sweep(mo, "j2ShuffleStraightOn", 384, 120, SHUFFLE);
		if (At()) Sweep(mo, "j2ShuffleFromWest", VW_X, 300, SHUFFLE);
		if (At()) Sweep(mo, "j2ShuffleFromEast", VE_X, 300, SHUFFLE);
		if (At()) Seams(mo, "j2ShuffleSeams", 300, 300, SHUFFLE);
		if (At()) Arrange(APART34);
		if (At()) Seams(mo, "j2ApartSeams", 384, 300, APART34);
		if (At()) Seams(mo, "j2ApartSeamsFromWest", VW_X, 300, APART34);

		// J5: the lock. Nothing hung; the player hangs the six in order by hand, one by one
		if (At()) { Arrange(NONE); lock.quiet = false; }
		if (Seg(2) && tt == 1) { LockIs("j5NoneHung", 0, 0, false); opens0 = lock.opens; shuts0 = lock.shuts; }
		for (int k = 1; k <= 6; k++)
		{
			if (At()) { Pose(mo, 192 + 64 * k - 32, 470, 90); HangByHand(mo, k, k); }
			if (Seg(2) && tt == 1) LockIs(String.Format("j5ByHand%d", k), k, k, k == 6);
		}
		if (Seg(70) && tt == 69) Check("j5ShutterOpen", ShutterGap() > 100, String.Format("the shutter's opening %.1f", ShutterGap()));
		// swapped: two out, the shutter comes down
		if (At()) { Pose(mo, 384, 470, 90); HangByHand(mo, 4, 3); }       // door 4 into frame 3: door 3 comes down, carried
		if (Seg(2) && tt == 1) LockIs("j5TakenOneOut", 4, 2, false);
		if (At()) HangByHand(mo, 3, 4);                                   // and door 3 into frame 4, now empty
		if (Seg(2) && tt == 1) LockIs("j5Swapped34", 4, 2, false);
		if (Seg(70) && tt == 69) Check("j5ShutterShut", ShutterGap() < 0.5, String.Format("the shutter's opening %.1f", ShutterGap()));
		if (At()) Arrange(SHIFTED);
		if (Seg(2) && tt == 1) LockIs("j5Shifted", 0, 5, false);
		if (At()) Arrange(SHUFFLE);
		if (Seg(2) && tt == 1) LockIs("j5Shuffled", 0, 1, false);
		if (At()) Arrange(APART34);
		if (Seg(2) && tt == 1) LockIs("j5Apart34", 0, 2, false);
		if (At()) Arrange(MISSING6);
		if (Seg(2) && tt == 1) LockIs("j5FiveOfSix", 5, 5, false);
		if (At()) Arrange(INORDER);
		if (Seg(2) && tt == 1) LockIs("j5InOrderAgain", 6, 6, true);
		if (Seg(70) && tt == 69) Check("j5ShutterOpenAgain", ShutterGap() > 100 && lock.opens - opens0 == 2 && lock.shuts - shuts0 == 1,
			String.Format("the shutter's opening %.1f; since none hung sent up %d times, down %d", ShutterGap(), lock.opens - opens0, lock.shuts - shuts0));
		if (At())
		{
			Check("j5LongestUnits", JigsawLock.RunOf(1, 2, 3, 4, 5, 6) == 6 && JigsawLock.RunOf(3, 4, 5, 1, 2, 6) == 3
				&& JigsawLock.RunOf(1, 2, 0, 4, 5, 6) == 3 && JigsawLock.RunOf(6, 5, 4, 3, 2, 1) == 1 && JigsawLock.RunOf(0, 0, 0, 0, 0, 0) == 0
				&& JigsawLock.RunOf(4, 5, 6, 1, 2, 3) == 3, "");
			Done("sights");
		}
	}

	// === MODES 3, 4, 5: scripted walks ===========================================================================
	JigsawRun Add(string name, class<Actor> cls, double x, double y, double ang, double speed, int tics, int order, int expect,
		bool fromHere = false, bool leaves = false)
	{
		let r = new("JigsawRun");
		r.name = name; r.cls = cls; r.x = x; r.y = y; r.ang = ang; r.speed = speed; r.tics = tics; r.order = order;
		r.expect = expect; r.fromHere = fromHere; r.leaves = leaves;
		r.who = cls ? GetDefaultByType(cls).GetClassName() .. "" : "the player";
		runs.Push(r);
		return r;
	}
	// The player, aimed so that his centre's path meets y = ly at x = xc, starting `back` before it.
	JigsawRun AddPlayer(string name, double xc, double ly, double ang, double speed, int tics, int order, int expect, double back = 108)
	{
		Vector2 dir = Actor.AngleToVector(ang, 1);
		double t = back / abs(dir.y);
		return Add(name, null, xc - dir.x * t, ly - dir.y * t, ang, speed, tics, order, expect);
	}
	// A monster walking south from the yard at its own speed, its centre on x; whether its box fits the row on both
	// sides of the crossing decides what is expected (the rule the runs test).
	void AddBody(string name, class<Actor> cls, double x, int order)
	{
		let def = GetDefaultByType(cls);
		double r = def.radius, sp = def.speed;
		int j = Slot(x);
		int k = FrameOf(order, j);
		double dx = PITCH * (k - j);
		// in order: through when its box is inside the row, else stopped at the jamb in the yard; out of order: measured
		int tics = int(ceil((r + 24 + 16) / sp)) + 24;
		bool inside = InRow(x - r, x + r);
		let run = Add(name, cls, x, 1536 + r + 8, 270, sp, tics, order, order == INORDER ? (inside ? 1 : 0) : -1);
		run.wantFree = order == INORDER;
	}

	void Plan()
	{
		if (mode == 3)
		{
			// J3: straight through each opening, in order
			for (int k = 1; k <= 6; k++) AddPlayer(String.Format("j3Straight%d", k), 160 + 64 * k, FY, 90, WALK, 26, INORDER, 1).wantFree = true;
			// across the seam of 3 and 4 at 30 degrees off square, the centre meeting the line 4 and 0.5 either side, on it
			static const double xs[] = { 380, 383.5, 384, 384.5, 388 };
			for (int i = 0; i < 5; i++) AddPlayer(String.Format("j3SlantSeam34_%d", i), xs[i], FY, 60, WALK, 26, INORDER, 1).wantFree = true;
			AddPlayer("j3ShallowSeam34", 384, FY, 30, WALK, 30, INORDER, 1).wantFree = true;
			AddPlayer("j3RunSlantSeam34", 384, FY, 60, RUN, 16, INORDER, 1).wantFree = true;
			AddPlayer("j3SlantSeam12", 256, FY, 120, WALK, 26, INORDER, 1).wantFree = true;
			AddPlayer("j3SlantSeam56", 512, FY, 120, WALK, 26, INORDER, 1).wantFree = true;
			AddPlayer("j3RowsEndWest", 200, FY, 90, WALK, 26, INORDER, 0);
			// which of two touched lines takes a body: shuffled (every neighbour leads elsewhere), straight through, the
			// centre 2 west and 2 east of each seam, both ways
			for (int sm = 1; sm <= 5; sm++) for (int side = -1; side <= 1; side += 2)
			{
				double x = ROW_X + PITCH * sm + 2 * side;
				AddPlayer(String.Format("j3WhichOut%d%s", sm, side < 0 ? "W" : "E"), x, FY, 90, WALK, 20, SHUFFLE, 1);
				AddPlayer(String.Format("j3WhichBack%d%s", sm, side < 0 ? "W" : "E"), x, YY, 270, WALK, 20, SHUFFLE, 1);
			}
			// the same seam runs out of order: frame 3 holds door 6, frame 4 door 1: the two lead 384 apart
			for (int i = 0; i < 5; i++) AddPlayer(String.Format("j3ApartSlantSeam34_%d", i), xs[i], FY, 60, WALK, 26, APART34, 1);
			AddPlayer("j3ApartRunSlantSeam34", 384, FY, 60, RUN, 16, APART34, 1);
			// straight through near the inner edges of frames 3 and 4, then back the way he came
			AddPlayer("j3ApartFrame3EastEdge", 382, FY, 90, WALK, 26, APART34, 1);
			Add("j3ApartBackOutOf3", null, 0, 0, 270, WALK, 20, APART34, -1, true);
			AddPlayer("j3ApartFrame4WestEdge", 386, FY, 90, WALK, 26, APART34, 1);
			Add("j3ApartBackOutOf4", null, 0, 0, 270, WALK, 20, APART34, -1, true);
			AddPlayer("j3ApartFrame4Middle", 416, FY, 90, WALK, 26, APART34, 1);
			// caught: from where the first of those left him, every way, walking and running, 8 tics each
			for (int d = 0; d < 8; d++)
			{
				Add(String.Format("j3EscapeWalk%d", d * 45), null, 0, 0, d * 45, WALK, 8, APART34, -1).fromTrap = true;
				Add(String.Format("j3EscapeRun%d", d * 45), null, 0, 0, d * 45, RUN, 8, APART34, -1).fromTrap = true;
			}
			// back from the yard across the far sides' seam of 3 and 4, out of order (far 3 leads to frame 2, far 4 to 5)
			AddPlayer("j3ApartYardSeam34West", 383.5, YY, 240, WALK, 26, APART34, 1);
			AddPlayer("j3ApartYardSeam34East", 384.5, YY, 240, WALK, 26, APART34, 1);
			// astride: posed with the centre 1 short of the line on the seam (the box over both lines) and left there
			Add("j3AstrideSeam34", null, 384, FY - 1, 90, 0, 35, APART34, 0);
			Add("j3AstrideWalksOn", null, 0, 0, 90, WALK, 10, APART34, 1, true);
			Add("j3OnTheVertexWalksOn", null, 384, FY - 0.001, 90, WALK, 10, APART34, 1);
			// J6: in order, the leaves as they hang, a walk east along the wall through them, 32 and 18 out from the wall
			Add("j6WalkAlongLeaves32", null, 120, 480, 0, WALK, 64, INORDER, 0, false, true);
			Add("j6WalkAlongLeaves18", null, 120, 494, 0, WALK, 64, INORDER, 0, false, true);
		}
		else if (mode == 4)
		{
			static const double fat[] = { 230, 240, 280, 320, 352, 384, 416, 480, 528, 540 };
			static const double cyb[] = { 225, 232, 280, 320, 384, 448, 500, 536, 545 };
			static const double spd[] = { 300, 320, 336, 352, 384, 416, 448, 460 };
			static const double bar[] = { 200, 224, 288, 320, 384, 544, 560 };
			for (int i = 0; i < 10; i++) AddBody(String.Format("j4FatsoInOrder_%.0f", fat[i]), "JigsawFatso", fat[i], INORDER);
			for (int i = 0; i < 9; i++) AddBody(String.Format("j4CyberInOrder_%.0f", cyb[i]), "JigsawCyber", cyb[i], INORDER);
			for (int i = 0; i < 8; i++) AddBody(String.Format("j4SpiderInOrder_%.0f", spd[i]), "JigsawSpider", spd[i], INORDER);
			for (int i = 0; i < 7; i++) AddBody(String.Format("j4BaronInOrder_%.0f", bar[i]), "JigsawBaron", bar[i], INORDER);
			static const double fat2[] = { 280, 320, 352, 384, 416, 480 };
			static const double cyb2[] = { 280, 320, 384, 448 };
			static const double spd2[] = { 320, 352, 384, 416, 448 };
			static const double bar2[] = { 320, 352, 384, 416 };
			for (int i = 0; i < 6; i++) AddBody(String.Format("j4FatsoSwap34_%.0f", fat2[i]), "JigsawFatso", fat2[i], SWAP34);
			for (int i = 0; i < 4; i++) AddBody(String.Format("j4CyberSwap34_%.0f", cyb2[i]), "JigsawCyber", cyb2[i], SWAP34);
			for (int i = 0; i < 5; i++) AddBody(String.Format("j4SpiderSwap34_%.0f", spd2[i]), "JigsawSpider", spd2[i], SWAP34);
			for (int i = 0; i < 4; i++) AddBody(String.Format("j4BaronSwap34_%.0f", bar2[i]), "JigsawBaron", bar2[i], SWAP34);
		}
		else if (mode == 5)
		{
			static const double fat[] = { 240, 280, 352, 384, 416, 480 };
			static const double cyb[] = { 240, 320, 384, 448 };
			static const double spd[] = { 320, 352, 384, 416, 448 };
			static const double bar[] = { 224, 240, 288 };
			for (int i = 0; i < 6; i++) AddBody(String.Format("j4FatsoFar41_%.0f", fat[i]), "JigsawFatso", fat[i], FAR41);
			for (int i = 0; i < 4; i++) AddBody(String.Format("j4CyberFar41_%.0f", cyb[i]), "JigsawCyber", cyb[i], FAR41);
			for (int i = 0; i < 5; i++) AddBody(String.Format("j4SpiderFar41_%.0f", spd[i]), "JigsawSpider", spd[i], FAR41);
			for (int i = 0; i < 3; i++) AddBody(String.Format("j4BaronFar41_%.0f", bar[i]), "JigsawBaron", bar[i], FAR41);
		}
	}

	void RunTick(Actor mo)
	{
		if (tic == 0) { Plan(); runIdx = 0; runTic = 0; }
		if (runIdx >= runs.Size())
		{
			if (mode == 5) { Shots(mo); return; }
			if (!runsDone) { runsDone = true; RunsSummary(); Done(mode == 3 ? "walking" : "bodies"); }
			return;
		}
		let r = runs[runIdx];
		if (runTic == 0) StartRun(r, mo);
		else if (runTic <= r.tics) StepRun(r, mo, false);
		else
		{
			StepRun(r, mo, true);
			EndRun(r, mo);
			prev = r;
			runIdx++;
			runTic = -1;
		}
		runTic++;
	}

	void StartRun(JigsawRun r, Actor mo)
	{
		Arrange(r.order, r.leaves);
		if (r.cls)
		{
			Pose(mo, 700, 60, 90);
			r.a = Make(r.cls, r.x, r.y, r.ang);
			// it stands in its first frame: no thinking of its own; and without Ajar's monster sense (AjarSense, every
			// monster's: it walks a monster on, away from an opening it came out of, and leads it to doors), so that what
			// moves it is the script's walk and the engine's portals alone
			if (r.a) { r.a.tics = -1; r.health0 = r.a.health; }       // (AjarSense: StepRun takes it away, once it is given)
		}
		else
		{
			r.a = mo;
			if (r.fromTrap) { r.x = trap.x; r.y = trap.y; }
			if (r.fromHere) { r.x = mo.pos.x; r.y = mo.pos.y; mo.angle = r.ang; mo.vel = (0, 0, 0); }
			else Pose(mo, r.x, r.y, r.ang);
			r.health0 = mo.health;
		}
		if (r.a) { r.start = r.a.pos.xy; r.last = r.a.pos.xy; }
		r.lastSet = (0, 0);
	}

	void StepRun(JigsawRun r, Actor mo, bool last)
	{
		Actor a = r.a;
		if (!a) return;
		if (!r.cls)
		{
			// the player: last tic's move was made by the engine from the velocity set then
			if ((a.pos.xy - r.last).Length() > 64)
			{
				r.jumps++;
				if (r.jumps == 1) { r.jFrom = r.last; r.jMove = r.lastSet; r.jTo = a.pos.xy; r.crossTic = runTic; }
			}
			else if (r.lastSet.Length() > 0 && (a.pos.xy - r.last).Length() < r.lastSet.Length() * 0.5) r.blocked++;
			r.last = a.pos.xy;
			if (last) { a.vel = (0, 0, 0); r.lastSet = (0, 0); return; }
			Vector2 v = Actor.AngleToVector(r.ang, r.speed);
			a.vel.xy = v;
			r.lastSet = v;
			return;
		}
		if (last) return;
		Strip(a);
		// held still between the script's steps: no target, no velocity, its first frame for ever (if anything woke it, said)
		if (a.tics != -1 || a.target) r.woke++;
		Vector2 dd = a.pos.xy - r.last;
		if (dd.Length() > 0.001)
		{
			r.drift += dd;
			if (r.nDrifts++ < 4) r.drifts = r.drifts .. String.Format(" tic %d (%.2f,%.2f) vel was (%.2f,%.2f)", runTic, dd.x, dd.y, a.vel.x, a.vel.y);
		}
		a.A_ClearTarget();
		a.tics = -1;
		a.vel = (0, 0, 0);
		Vector2 before = a.pos.xy;
		Vector2 move = Actor.AngleToVector(r.ang, r.speed);
		bool ok = a.TryMove(before + move, 0);
		if (!ok) r.blocked++;
		if ((a.pos.xy - before).Length() > 64)
		{
			r.jumps++;
			if (r.jumps == 1) { r.jFrom = before; r.jMove = move; r.jTo = a.pos.xy; r.crossTic = runTic; }
		}
		r.last = a.pos.xy;
	}

	int nRuns, nCrossed, nBlocked, nAny, nCentre, nWest, nEast, nInWall, nWallRuns;
	Vector2 trap;
	void EndRun(JigsawRun r, Actor mo)
	{
		Actor a = r.a;
		string took = "";
		double err = -1, errAny = -1;
		string winner = "";
		if (r.jumps >= 1 && r.jMove.y != 0)
		{
			bool outward = r.jFrom.y < 1000;          // hall to yard
			double ly = outward ? FY : YY;
			double xc = r.jFrom.x + r.jMove.x * (ly - r.jFrom.y) / r.jMove.y;
			int k = Slot(xc);
			// every line its box touches at the crossing: whose door's shift matches where it came out
			double rad = r.a ? r.a.radius : 16;
			int west = 0;
			for (int c = 1; c <= 6; c++)
			{
				double x1 = ROW_X + PITCH * (c - 1), x2 = x1 + PITCH;
				if (xc + rad <= x1 || xc - rad >= x2) continue;        // (a box edge on a line's end does not touch it)
				if (!west) west = c;
				Vector2 T = outward ? ShiftOut(r.order, c) : ShiftBack(r.order, c);
				double e = (r.jTo - (r.jFrom + r.jMove + T)).Length();
				if (c == k) err = e;
				if (e < 1)
				{
					took = took .. (took != "" ? "+" : "") .. String.Format("%s %d", outward ? "frame" : "far side", c);
					if (errAny < 0) errAny = e;
					if (c == west) winner = c == k ? "westmost touched, the centre's" : "westmost touched";
					else if (winner == "") winner = c == k ? "centre's (not the westmost)" : "another (neither centre's nor westmost)";
				}
			}
			took = took .. String.Format("; its box touched lines %d to %d", west, Slot(min(xc + rad - 0.001, ROW_END - 0.001)));
			if (errAny < 0) errAny = 9999;
			took = String.Format("its centre crossed at x %.3f (%s %d); came out as by %s (%s line); off from its centre's line's place by %.4f",
				xc, outward ? "frame" : "far side", k, took != "" ? took : "NONE", winner != "" ? winner : "no", err);
		}
		double moved = a ? (a.pos.xy - r.start).Length() : 0;
		bool hurt = a && a.health < r.health0;
		bool inWall = a && !a.TestMobjLocation();
		int crossed = r.jumps;
		Info(String.Format("%s: %s, doors %s, from (%.2f,%.2f) facing %.0f at %.2f for %d tics: %d crossing(s)%s; %d tic(s) blocked; "
			.. "ends %s%s, %.1f from its start; health %d of %d", r.name, r.who, OrderString(r.order),
			r.start.x, r.start.y, r.ang, r.speed, r.tics, crossed, took != "" ? " at tic " .. r.crossTic .. ", " .. took : "", r.blocked,
			Where(a), inWall ? " IN THE WALL (its box over a wall)" : "", moved, a ? a.health : -1, r.health0)
			.. (r.cls ? String.Format("; woke %d tic(s), moved by itself (%.2f,%.2f)%s", r.woke, r.drift.x, r.drift.y, r.drifts) : ""));
		nRuns++;
		if (crossed) nCrossed++;
		else nBlocked++;
		if (crossed && errAny < 1) nAny++;
		if (winner.IndexOf("westmost") == 0) nWest++;
		if (winner.IndexOf("centre's") >= 0) nCentre++;
		if (winner.IndexOf("not the westmost") >= 0 || winner.IndexOf("another") == 0) nEast++;
		if (inWall) nInWall++;
		// every run: if it crossed, it came out where one of the lines its box touched leads; nobody is hurt
		bool ok = !hurt && (crossed == 0 || errAny < 1) && crossed <= 1 && r.woke == 0;
		// and it went by the westmost line its box touched (the rule the runs found: see PLAN.md)
		if (crossed && winner.IndexOf("westmost") != 0 && winner.IndexOf("both") < 0) ok = false;
		string want = "";
		if (r.expect >= 0) { ok = ok && crossed == r.expect; want = String.Format(" (want %d)", r.expect); }
		if (r.wantFree) { ok = ok && !inWall && (r.cls || crossed || moved > r.speed * r.tics * 0.8); want = want .. ", free at the end"; }
		if (r.name.Left(9) == "j6WalkAlo") ok = ok && moved > r.speed * r.tics * 0.95;           // nothing in the way
		if (r.name.Left(9) == "j3Astride" && r.speed == 0) ok = ok && moved < 0.01;
		Check(r.name, ok, String.Format("crossings %d%s, by the %s line, hurt %d, in the wall %d", crossed, want, winner != "" ? winner : "no", hurt, inWall));
		if (r.name == "j3ApartFrame3EastEdge") trap = a.pos.xy;
		if (r.cls && a) { a.Destroy(); }
		if (r.name == "j6WalkAlongLeaves18") LeafReport();
	}

	void RunsSummary()
	{
		Info(String.Format("runs %d: %d crossed, %d of them where a line their box touched leads (as by the westmost line the box touched %d, "
			.. "as by the centre's line %d, by neither the westmost nor ... %d); %d did not cross; %d ended with the box over a wall", nRuns, nCrossed, nAny,
			nWest, nCentre, nEast, nBlocked, nInWall));
	}

	// J6: where the six leaves stand, and whether anything about them blocks.
	void LeafReport()
	{
		bool solid = false;
		for (int j = 1; j <= 6; j++)
		{
			AjarDoor d = door[j];
			if (!d || !d.frame) continue;
			Vector2 u = Actor.AngleToVector(d.angle - 90, 1);
			double w = 64 * d.Scale.X;
			Vector2 p = d.pos.xy;
			Info(String.Format("leaf of door %d in frame %d: middle (%.1f,%.1f), from (%.1f,%.1f) to (%.1f,%.1f), %.0f by %.0f, angle %.1f, solid %d, "
				.. "shootable %d", j, d.frame.args[0] - FRAME, p.x, p.y, p.x - u.x * w / 2, p.y - u.y * w / 2, p.x + u.x * w / 2, p.y + u.y * w / 2,
				w, 96 * d.Scale.Y, d.angle, d.bSolid, d.bShootable));
			if (d.bSolid) solid = true;
		}
		Check("j6LeavesNotSolid", !solid, "");
	}

	// === MODE=5, after the bodies: shots across a seam, splash, sound =========================================
	JigsawDummy dA, dB, dC, dD;
	Actor rocket;
	Array<Actor> imps;
	int rocketTics;
	string Hits() { return String.Format("hits: A %d (splash %d), B %d (%d), C %d (%d), D %d (%d)", dA ? dA.hits : -1, dA ? dA.splash : -1,
		dB ? dB.hits : -1, dB ? dB.splash : -1, dC ? dC.hits : -1, dC ? dC.splash : -1, dD ? dD.hits : -1, dD ? dD.splash : -1); }
	// A dummy on the line of a shot through (xc, 528) from the eye, 300 past the row, carried by frame k's door shift.
	JigsawDummy DummyOnShot(Vector2 eye, double xc, int order, int k)
	{
		Vector2 dir = ((xc, FY) - eye).Unit();
		Vector2 p = (xc, FY) + dir * 300 + ShiftOut(order, k);
		return Dummy(p.x, p.y);
	}
	// Fire across the seam of 3 and 4 at the place xc on the line: dummy A on frame 3's door's line, B on frame 4's.
	void SeamShot(Actor mo, string name, int order, double xc, bool isRocket)
	{
		if (At())
		{
			ClearMade();
			Arrange(order);
			Pose(mo, 300, 400, Toward(300, 400, xc, FY));
			dA = DummyOnShot(mo.pos.xy, xc, order, 3);
			dB = order == INORDER ? null : DummyOnShot(mo.pos.xy, xc, order, 4);
			dC = dD = null;
		}
		if (At())
		{
			double ang = Toward(mo.pos.x, mo.pos.y, xc, FY);
			if (!isRocket) mo.LineAttack(ang, 8192, 0, 10, 'Hitscan', "BulletPuff");
			else
			{
				Vector2 p = mo.pos.xy + Actor.AngleToVector(ang, 20);
				rocket = Actor.Spawn("Rocket", (p, 32));
				rocket.target = mo;
				rocket.angle = ang;
				rocket.Vel3DFromAngle(rocket.Speed, ang, 0);
			}
		}
		if (Seg(isRocket ? 40 : 2) && tt == (isRocket ? 39 : 1))
		{
			bool aHit = dA && dA.hits > 0, bHit = dB && dB.hits > 0;
			// in order both lines lead the same way: A only; out of order, the line the shot's middle met
			// in order both lines lead the same way: A only. Out of order a hitscan goes by the line its ray meets (on the
			// vertex: one of the two); a rocket (radius 11, its box over both lines) by one of the two, said which
			bool want = order == INORDER ? aHit : (isRocket || xc == 384) ? aHit != bHit : (xc < 384 ? aHit && !bHit : bHit && !aHit);
			Check(name, want, String.Format("through x %.2f, doors %s: %s%s", xc, OrderString(order), Hits(),
				aHit && bHit ? " (BOTH)" : aHit ? " (frame 3's door took it)" : bHit ? " (frame 4's door took it)" : " (NEITHER)"));
		}
	}

	void Shots(Actor mo)
	{
		if (shotStart == 0) shotStart = tic;
		cur = shotStart;
		SeamShot(mo, "j4HitscanSeamInOrder", INORDER, 383.5, false);
		SeamShot(mo, "j4HitscanVertexInOrder", INORDER, 384, false);
		SeamShot(mo, "j4HitscanSeamSplitWest", SPLIT34, 383.5, false);
		SeamShot(mo, "j4HitscanSeamSplitEast", SPLIT34, 384.5, false);
		SeamShot(mo, "j4HitscanVertexSplit", SPLIT34, 384, false);
		SeamShot(mo, "j4RocketSeamInOrder", INORDER, 384, true);
		SeamShot(mo, "j4RocketSeamSplitWest", SPLIT34, 383.5, true);
		SeamShot(mo, "j4RocketSeamSplitEast", SPLIT34, 384.5, true);
		SeamShot(mo, "j4RocketVertexSplit", SPLIT34, 384, true);
		// splash, in order. 1: a rocket bursts on dummy A in the hall just before the row; B stands in the yard 48 past
		// the far side's line (seen through the window 76 from A's face); C in the hall 76 east of A (the control)
		if (At())
		{
			ClearMade();
			Arrange(INORDER);
			Pose(mo, 384, 200, 90);
			dA = Dummy(384, 490);
			dB = Dummy(384, YY + 48 + 16);
			dC = Dummy(384 + 92, 490);
			dD = null;
		}
		if (At()) { rocket = Actor.Spawn("Rocket", (384, 220, 32)); rocket.target = mo; rocket.angle = 90; rocket.Vel3DFromAngle(rocket.Speed, 90, 0); }
		if (Seg(40) && tt == 39)
			Check("j4SplashStaysInTheHall", dA.hits > 0 && dB.hits == 0 && dC.splash > 0, Hits() .. " (A struck in the hall at the row, B in the yard 48 "
				.. "past the far side, C in the hall beside A)");
		// 2: the other way: a rocket through the window bursts on dummy A in the yard 48 past the far side; B stands in
		// the hall 58 before the row, off the rocket's way (seen from A through the far sides); C in the yard beside A
		if (At())
		{
			ClearMade();
			dA = Dummy(384, YY + 48 + 16);
			dB = Dummy(384 - 92, 470);
			dC = Dummy(384 + 92, YY + 64);
		}
		if (At()) { rocket = Actor.Spawn("Rocket", (384, 220, 32)); rocket.target = mo; rocket.angle = 90; rocket.Vel3DFromAngle(rocket.Speed, 90, 0); }
		if (Seg(45) && tt == 44)
			Check("j4SplashStaysInTheYard", dA.hits > 0 && dB.hits == 0 && dC.splash > 0, Hits() .. " (A struck in the yard 48 past the far side, "
				.. "B in the hall 58 before the row and 92 west, C in the yard beside A)");
		// sound: three imps asleep in the yard, the player makes a weapon's noise in the hall
		Noise(mo, "soundNoDoors", NONE, false);
		Noise(mo, "soundOneDoor", ONLY1, true);
		Noise(mo, "soundInOrder", INORDER, true);
		if (At()) { ClearMade(); Done("shots"); }
	}
	int shotStart;

	// A weapon's noise (SoundAlert, as A_FireBullets makes) from the player in the hall; three imps asleep in the yard.
	// The sector each stands in is "heard" when the noise has reached it (its SoundTarget); an imp wakes on its next look.
	void Noise(Actor mo, string name, int order, bool want)
	{
		if (At())
		{
			ClearMade();
			Arrange(order);
			Pose(mo, 384, 300, 90);
			imps.Clear();
			static const double ix[] = { 384, 384, -700 };
			static const double iy[] = { 1900, 2800, 1700 };
			for (int i = 0; i < 3; i++) { Actor a = Make("DoomImp", ix[i], iy[i], 90); a.speed = 0; imps.Push(a); }
		}
		if (At()) { mo.player.cheats &= ~CF_NOTARGET; mo.SoundAlert(mo); }
		if (Seg(30) && tt == 29)
		{
			int heard = 0, woke = 0;
			for (int i = 0; i < imps.Size(); i++)
			{
				if (imps[i] && imps[i].CurSector.SoundTarget) heard++;
				if (imps[i] && imps[i].target) woke++;
			}
			mo.player.cheats |= CF_NOTARGET;
			Check(name, want ? heard == 3 && woke == 3 : heard == 0 && woke == 0, String.Format("of 3 imps in the yard (two on the window's line, "
				.. "1000 and 1900 past the row; one 1100 off to the west) %d stand where the noise reached, %d woke; doors %s", heard, woke,
				OrderString(order)));
			ClearMade();
		}
	}

	// === MODE=6: the bodies astride the openings (a pose at 20 + 70 n, a screenshot at 50 + 70 n) =================
	Actor body;
	void PoseBody(Actor mo, int n, int order, class<Actor> cls, double bx, double by, double vx, double vy, double vang, string what)
	{
		if (tic == 10 + 70 * n)
		{
			ClearMade();
			Arrange(order, false);
			body = cls ? Make(cls, bx, by, 270) : null;
			if (body) body.tics = -1;
		}
		if (tic > 10 + 70 * n && tic < 10 + 70 * (n + 1) && body) { Strip(body); body.A_ClearTarget(); body.vel = (0, 0, 0); body.tics = -1; }
		if (tic == 20 + 70 * n)
		{
			Pose(mo, vx, vy, vang);
			Info(String.Format("view %d: %s; doors %s; %s at (%.0f,%.0f); the eye at (%.0f,%.0f) facing %.0f", n, what, OrderString(order),
				cls ? GetDefaultByType(cls).GetClassName() .. "" : "nothing", bx, by, vx, vy, vang));
		}
		if (tic == 45 + 70 * n)
		{
			ViewCheck(mo, String.Format("bodyView%d", n), order, vx, vy);
			if (cls) Check(String.Format("bodyView%dBody", n), body && (body.pos.xy - (bx, by)).Length() < 1,
				String.Format("the %s %s", GetDefaultByType(cls).GetClassName() .. "", body ? String.Format("%.2f from where it was put", (body.pos.xy - (bx, by)).Length()) : "GONE"));
		}
	}
	void Bodies(Actor mo)
	{
		PoseBody(mo, 0, INORDER, "JigsawFatso", 384, YY + 30, 384, 250, 90, "a mancubus in the yard astride far sides 3 and 4 (its middle 30 short of the line), seen from the hall");
		PoseBody(mo, 1, SWAP34, "JigsawFatso", 384, YY + 30, 384, 250, 90, "the same, doors 3 and 4 swapped");
		PoseBody(mo, 2, INORDER, "JigsawSpider", 384, YY + 140, 384, 120, 90, "a spider mastermind in the yard astride four far sides, seen from the hall");
		PoseBody(mo, 3, SHUFFLE, "JigsawSpider", 384, YY + 140, 384, 120, 90, "the same, shuffled");
		PoseBody(mo, 4, INORDER, "JigsawFatso", 384, FY - 20, 384, 250, 90, "a mancubus just come through into the hall (its middle 20 out of the line), seen from the hall");
		PoseBody(mo, 5, INORDER, "JigsawFatso", 384, FY - 20, 384, 1800, 270, "the same, seen from the yard through the far sides");
		PoseBody(mo, 6, APART34, "JigsawFatso", 384, FY - 20, 384, 1800, 270, "the same, doors 2 3 6 1 4 5: the far sides that show it");
		PoseBody(mo, 7, INORDER, "JigsawFatso", 228, 1536 + 49, 384, 1800, 250, "a mancubus stopped at the row's west end in the yard (its box over the jamb)");
		PoseBody(mo, 8, INORDER, null, 0, 0, 384, FY - 8, 90, "the player astride the seam of 3 and 4, 8 short of the lines, in order");
		PoseBody(mo, 9, APART34, null, 0, 0, 384, FY - 8, 90, "the same, doors 2 3 6 1 4 5");
		if (tic == 55 + 70 * 9) { ClearMade(); Done("bodyViews"); }       // (the cfg quits at about 720)
	}
}

// id's monsters held still for the walks of J4: the same class (radius, height, speed, mass: inherited), every state
// that would think (looking, chasing, attacking, pain) one frame for ever. The script walks them with TryMove.
class JigsawFatso : Fatso
{
	States { Spawn: See: Missile: Melee: Pain: FATT A -1; Stop; }
}
class JigsawCyber : Cyberdemon
{
	States { Spawn: See: Missile: Melee: Pain: CYBR A -1; Stop; }
}
class JigsawSpider : SpiderMastermind
{
	States { Spawn: See: Missile: Melee: Pain: SPID A -1; Stop; }
}
class JigsawBaron : BaronOfHell
{
	States { Spawn: See: Missile: Melee: Pain: BOSS A -1; Stop; }
}
