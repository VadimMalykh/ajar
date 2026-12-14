version "4.10"
// The joints' lab (tools/m29v4/lab_joints.py, map LAB29): ajar_autotest 60 + n (lab.sh MODE=n).
//   1 views (one each 70 tics; the cfg shoots at 70 n + 35)
//   2 walks by real movement (forwardmove), each posed, empty-handed or with a door in the hand (given by script);
//     points are where the player SEES himself (MAP30's coordinates: in the body, his position less BODY_OFF), so a walk
//     runs straight through a joint; a 'run' step keeps him going as he faces (through a hung door, which turns him)
//   3 monsters: a demon and a cacodemon set on him across each joint; where each is after a while
//   4 a save and a load standing in each joint (the cfg saves and loads); then on through it
//   5 on MAP30 (lab.sh MAP=MAP30): the same spots on the street as MAP29's views 20..24 and 37 (mode 4 of map29test.zs),
//     THEN (y + 8192), for the pictures side by side; one each 70 tics, the cfg shoots at 70 n
class Lab29Test : EventHandler
{
	const BX = 1536;
	const BY = -2816;
	const RUNKEY = 0x3200;
	int tic, checks, fails, loaded;
	bool finished;
	transient bool here;
	AjarHandler h;
	AjarDoor door;

	int Mode() { return CVar.GetCVar("ajar_autotest").GetInt() - 60; }      // 61..64: modes the game's own handler leaves alone
	bool Testing() { return (level.mapname ~== "LAB29" && Mode() >= 1 && Mode() <= 4) || (level.mapname ~== "MAP30" && Mode() == 5); }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	static bool InBody(Vector2 p) { return p.x > 3700 && p.y < -3000; }
	static Vector2 Seen(Vector2 p) { return InBody(p) ? p - (BX, BY) : p; }
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0, bool body = false)
	{
		if (body) { x += BX; y += BY; }
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
	}
	void Hold(bool carry)
	{
		if (!carry) { h.carried = null; if (door) door.carried = false; return; }
		if (!door)
		{
			door = AjarDoor(Actor.Spawn("AjarDoor", (0, 0, 0)));
			door.args[1] = 5;
		}
		h.carried = door;
		door.carried = true;
		door.Hide();
	}

	// --- views ---------------------------------------------------------------------------------------------------
	Array<double> vx, vy, va, vp; Array<int> vb;
	void V(double x, double y, double a, double p = 0, bool b = false) { vx.Push(x); vy.Push(y); va.Push(a); vp.Push(p); vb.Push(b); }
	void Views()
	{
		V(2250, -976, 0, -18);              // 1  X2's way out from the pavement
		V(2350, -976, 0, -40);              // 2  ... close under it
		V(2250, -1616, 0, -28);             // 3  X3's way out from the pavement
		V(2120, -1616, 0, -20);             // 4  ... from across the street
		V(2300, -1500, 310, -28);           // 5  ... at a slant
		V(2406, -976, 0);                   // 6  in X2's way out's real piece, looking in (east)
		V(2480, -976, 180, 0, true);        // 7  X2's way out in the body, looking out (west): the street through the joint
		V(2500, -1616, 180, 0, true);       // 8  X3's way out in the body, looking out
		V(2408, -1616, 0);                  // 9  in X3's way out's real piece, looking in
		V(2480, -1616, 180, 10);            // 10 on the roof over the stub, looking west at the coping
		V(2440, -1540, 270, 10);            // 11 on the roof by the parapet, looking south over the joint
		V(2620, -1616, 180, 12);            // 12 on the roof further east, looking west
		V(2688, -290, 270);                 // 13 the chain's real end, looking back (south) into the body
		V(2688, -640, 90, 0, true);         // 14 the chain in the body, looking north through the joint into X1
		V(2688, -120, 270, 8);              // 15 X1, looking south at the chain's mouth
		V(3100, -3424, 0);                  // 16 the market: PINK in frame c, ten years old
		V(3196, -3424, 0, 5);               // 17 ... close
		V(2720, -1680, 270, 0, true);       // 18 X3: PINK's far side (its surround ten years old)
		V(2720, -1560, 90, 0, true);        // 19 X3 looking north: the chain's mouth
		V(2700, -880, 180, 0, true);        // 20 X2 looking west: its way out
		V(2688, -900, 90, 0, true);         // 21 X2 looking north: the chain on to X1
		V(2380, -1616, 0, -35);             // 22 under X3's way out, looking up
		V(2200, -1616, 0, -40);             // 23 X3's way out, from further, looking up over the parapet
	}

	// --- walks -----------------------------------------------------------------------------------------------------
	// a walk: name, carry, start (seen; body or not), steps (a point seen, or RUN n tics: on as he faces), the box he
	// must end in (seen) and its floor, body or not
	Array<string> wn; Array<int> wc, wsb, web; Array<double> wsx, wsy, wsa, wx1, wy1, wx2, wy2, wz;
	Array<int> sw; Array<double> sx, sy; Array<int> srun;      // steps: walk index, point, or run tics (srun > 0)
	int nwalk;
	void Wk(string name, bool carry, double x, double y, double a, bool body, double x1, double y1, double x2, double y2, double z, bool endBody)
	{
		wn.Push(name); wc.Push(carry); wsx.Push(x); wsy.Push(y); wsa.Push(a); wsb.Push(body);
		wx1.Push(x1); wy1.Push(y1); wx2.Push(x2); wy2.Push(y2); wz.Push(z); web.Push(endBody);
		nwalk = wn.Size();
	}
	void To(double x, double y) { sw.Push(nwalk - 1); sx.Push(x); sy.Push(y); srun.Push(0); }
	void Run(int t) { sw.Push(nwalk - 1); sx.Push(0); sy.Push(0); srun.Push(t); }
	void Walks()
	{
		Wk("x2OutEmpty", false, 2700, -976, 180, true, 2048, -1100, 2400, -880, 8, false); To(2300, -976);
		Wk("x2OutDoor", true, 2700, -976, 180, true, 2048, -1100, 2400, -880, 8, false); To(2300, -976);
		Wk("x2OutNotBack", false, 2250, -976, 0, false, 2048, -1100, 2400, -880, 8, false); To(2600, -976);
		Wk("x3OutEmpty", false, 2700, -1616, 180, true, 2048, -1760, 2400, -1500, 8, false); To(2580, -1616); To(2300, -1616);
		Wk("x3OutDoor", true, 2700, -1616, 180, true, 2048, -1760, 2400, -1500, 8, false); To(2580, -1616); To(2300, -1616);
		Wk("x3OutNotBack", true, 2250, -1616, 0, false, 2048, -1760, 2400, -1500, 8, false); To(2600, -1616);
		Wk("chainX3toX2Door", true, 2816, -1500, 90, true, 2528, -1008, 2848, -752, 96, true); To(2816, -960);
		Wk("chainX2toX1Door", true, 2688, -800, 90, true, 2480, -256, 2800, 0, 48, false); To(2688, -100);
		Wk("chainX2toX1Empty", false, 2688, -800, 90, true, 2480, -256, 2800, 0, 48, false); To(2688, -100);
		Wk("chainNotBackFromX1", false, 2688, -100, 270, false, 2480, -256, 2800, 0, 48, false); To(2688, -600);
		Wk("chainRealToBodyLevel", true, 2688, -280, 270, false, 2656, -752, 2720, -368, 96, true); To(2688, -700);
		Wk("roofOverStub", false, 2620, -1616, 180, false, 2416, -1744, 2800, -1472, 320, false); To(2430, -1616); To(2430, -1700);
		Wk("roofNotOntoCoping", false, 2480, -1616, 180, false, 2416, -1744, 2800, -1472, 320, false); To(2300, -1616);
		Wk("roofNotOntoParapet", false, 2480, -1520, 180, false, 2416, -1744, 2800, -1472, 320, false); To(2300, -1520);
		Wk("marketToX3Empty", false, 3100, -3424, 0, false, 2592, -1776, 2848, -1456, 144, true); Run(70);
		Wk("marketToX3Door", true, 3100, -3424, 0, false, 2592, -1776, 2848, -1456, 144, true); Run(70);
		Wk("x3ToMarketEmpty", false, 2720, -1600, 270, true, 2960, -3520, 3216, -3296, 8, false); Run(70);
		Wk("x3ToMarketDoor", true, 2720, -1600, 270, true, 2960, -3520, 3216, -3296, 8, false); Run(70);
		Wk("x2BodyToChainEnd", true, 2688, -800, 90, true, 2656, -368, 2720, -256, 96, false); To(2688, -300);
	}
	const WALKTICS = 160;
	int wi, wt, ws;
	int FirstStep(int w) { for (int i = 0; i < sw.Size(); i++) if (sw[i] == w) return i; return -1; }
	void Walk(Actor mo)
	{
		if (wi >= wn.Size())
		{
			if (!finished) Console.Printf("AJARTEST lab29Walks=1 checks=%d failed=%d", checks, fails);
			finished = true;
			return;
		}
		let pp = PlayerPawn(mo);
		if (wt == 0)
		{
			Hold(wc[wi]);
			Pose(mo, wsx[wi], wsy[wi], wsa[wi], 0, wsb[wi]);
			ws = FirstStep(wi);
		}
		wt++;
		if (wt < WALKTICS - 25 && ws >= 0 && ws < sw.Size() && sw[ws] == wi)
		{
			if (srun[ws] > 0)
			{
				srun[ws]--;
				pp.player.cmd.forwardmove = RUNKEY / 2;
				pp.HandleMovement();
				if (srun[ws] == 0) ws++;
			}
			else
			{
				Vector2 d = (sx[ws], sy[ws]) - Seen(mo.pos.xy);
				if (d.Length() < 10) ws++;
				else
				{
					mo.angle = VectorAngle(d.x, d.y);
					pp.player.cmd.forwardmove = d.Length() < 48 ? RUNKEY / 4 : RUNKEY / 2;
					pp.HandleMovement();
				}
			}
		}
		if (wt == WALKTICS)
		{
			Vector2 p = Seen(mo.pos.xy);
			bool inBox = p.x >= wx1[wi] && p.x <= wx2[wi] && p.y >= wy1[wi] && p.y <= wy2[wi];
			bool onZ = abs(mo.pos.z - wz[wi]) < 4;
			bool world = InBody(mo.pos.xy) == web[wi];
			bool kept = !wc[wi] || h.carried == door;
			Check(wn[wi], inBox && onZ && world && kept, String.Format("at (%.0f, %.0f, %.0f) seen (%.0f, %.0f) %s, %s; to end in (%.0f, %.0f)-(%.0f, %.0f) at %.0f %s",
				mo.pos.x, mo.pos.y, mo.pos.z, p.x, p.y, InBody(mo.pos.xy) ? "in the body" : "on the ground",
				wc[wi] ? (kept ? "the door in the hand" : "THE DOOR LOST") : "empty hands", wx1[wi], wy1[wi], wx2[wi], wy2[wi], wz[wi], web[wi] ? "in the body" : "on the ground"));
			wi++;
			wt = 0;
		}
	}

	// --- monsters --------------------------------------------------------------------------------------------------
	Array<Actor> mon; Array<string> mname; Array<double> mfx, mfy;
	int phase;
	void Spawn(Actor mo, string cls, string name, double x, double y, double z, bool body)
	{
		if (body) { x += BX; y += BY; }
		let a = Actor.Spawn(cls, (x, y, FloorAt((x, y)) + z));
		a.target = mo;
		a.angle = a.AngleTo(mo);
		a.SetState(a.SeeState);
		mon.Push(a); mname.Push(name);
	}
	void Monsters(Actor mo)
	{
		// three rounds of 400 tics each: the player posed, the monsters spawned and set on him; where they are after
		int round = (tic - 1) / 400, t = (tic - 1) % 400;
		if (round > 2) { if (!finished) Console.Printf("AJARTEST lab29Monsters=1 checks=%d failed=%d", checks, fails); finished = true; return; }
		if (t == 0)
		{
			for (int i = 0; i < mon.Size(); i++) if (mon[i]) mon[i].Destroy();
			mon.Clear(); mname.Clear();
			if (round == 0)
			{   // the chain: a demon in the body's chain, he in X1 (the demon to come through the joint to the drop)
				Pose(mo, 2688, -100, 270);
				Spawn(mo, "Demon", "demonChain", 2688, -650, 0, true);
				Spawn(mo, "Cacodemon", "cacoChain", 2688, -900, 20, true);
			}
			else if (round == 1)
			{   // X2's way out: a cacodemon in X2, he on the pavement before it
				Pose(mo, 2250, -976, 0);
				Spawn(mo, "Cacodemon", "cacoX2Out", 2700, -976, 20, true);
				Spawn(mo, "Demon", "demonX2Out", 2620, -976, 0, true);
			}
			else
			{   // X3's way out: a cacodemon on the street flies up into it after him, he in the body's passage
				Pose(mo, 2560, -1616, 180, 0, true);
				Spawn(mo, "Cacodemon", "cacoX3OutUp", 2200, -1616, 140, false);
				Spawn(mo, "Demon", "demonX3Out", 2700, -1616, 0, true);
			}
		}
		mo.vel = (0, 0, 0);
		if (t == 399)
			for (int i = 0; i < mon.Size(); i++)
			{
				let a = mon[i];
				if (!a) continue;
				Vector2 p = Seen(a.pos.xy);
				Console.Printf("AJARTEST monster %s at (%.0f, %.0f, %.0f) seen (%.0f, %.0f) %s, health %d", mname[i], a.pos.x, a.pos.y, a.pos.z, p.x, p.y,
					InBody(a.pos.xy) ? "in the body" : "on the ground", a.health);
			}
	}

	// --- save and load in a joint ----------------------------------------------------------------------------------
	// the cfg: save at tic 40, load at 50; save at 240, load at 250. At tic 1 he stands across joint 5 (in the real
	// piece, his box in the stub); at 120 checked where he is, then run west: the street. At 201 across joint 6 in the
	// body (his box in the body's stub... and the real), at 320 checked, then on north into X1.
	void SaveLoad(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (tic == 1) { Hold(true); Pose(mo, 2410, -1616, 180); }
		if (tic == 120) Check("standsInJoint5AfterLoad", loaded >= 1 && abs(mo.pos.x - 2410) < 1 && abs(mo.pos.z - 144) < 1,
			String.Format("at (%.1f, %.1f, %.1f), loads %d", mo.pos.x, mo.pos.y, mo.pos.z, loaded));
		if (tic > 120 && tic < 170) { mo.angle = 180; pp.player.cmd.forwardmove = RUNKEY / 2; pp.HandleMovement(); }
		if (tic == 199) Check("joint5OnToStreet", mo.pos.x < 2400 && abs(mo.pos.z - 8) < 1 && h.carried == door,
			String.Format("at (%.0f, %.0f, %.0f)", mo.pos.x, mo.pos.y, mo.pos.z));
		if (tic == 201) Pose(mo, 2688, -372, 90, 0, true);
		if (tic == 320) Check("standsInJoint6AfterLoad", loaded >= 2 && abs(mo.pos.y - (-372 + BY)) < 1,
			String.Format("at (%.1f, %.1f, %.1f), loads %d", mo.pos.x, mo.pos.y, mo.pos.z, loaded));
		if (tic > 320 && tic < 380) { mo.angle = 90; pp.player.cmd.forwardmove = RUNKEY / 2; pp.HandleMovement(); }
		if (tic == 399)
		{
			Check("joint6OnToX1", !InBody(mo.pos.xy) && mo.pos.y > -256 && abs(mo.pos.z - 48) < 1 && h.carried == door,
				String.Format("at (%.0f, %.0f, %.0f)", mo.pos.x, mo.pos.y, mo.pos.z));
			Console.Printf("AJARTEST lab29SaveLoad=1 checks=%d failed=%d", checks, fails);
			finished = true;
		}
		if (tic < 120 || (tic > 200 && tic < 320)) mo.vel = (0, 0, 0);
	}

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		tic++;
		if (tic > 1 && !here) { loaded++; Console.Printf("AJARTEST info: a save loaded at test tic %d", tic); }
		here = true;
		int mode = Mode();
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			mo.player.cheats |= CF_GODMODE;
			if (mode == 1) Views(); else if (mode == 2) Walks();
			else if (mode == 5)
			{
				mo.player.cheats |= CF_NOTARGET;
				static const double TX[] = { 2250, 2250, 2250, 2380, 2380, 2300, 2200, 2200 };
				static const double TY[] = { -976, -1616, -320, -976, -1616, -200, -1700, -700 };
				static const double TA[] = { 0, 0, 0, 0, 0, 0, 60, 270 };
				static const double TP[] = { 0, 0, 0, 0, -10, 0, 0, 0 };
				for (int k = 0; k < 8; k++) V(TX[k], TY[k] + 8192, TA[k], TP[k]);
			}
			Line l7 = h.FindLine(107), l6 = h.FindLine(206);
			let f7 = h.FindFrame(107);
			Console.Printf("AJARTEST info: 107 dest %d, 206 dest %d, frame 107 door %s old %d years %d shut %d", l7 && l7.getPortalDestination() ? 1 : 0,
				l6 && l6.getPortalDestination() ? 1 : 0, f7 && f7.door ? f7.door.Label() : "-", f7 && f7.door ? f7.door.IsOld() : -1,
				f7 && f7.door ? f7.door.oldYears : -1, f7 && f7.door ? f7.door.oldShut : -1);
		}
		if (finished) return;
		if (mode == 1 || mode == 5)
		{
			int n = (tic - 1) / 70;
			if (n < vx.Size() && (tic - 1) % 70 == 0) Pose(mo, vx[n], vy[n], va[n], vp[n], vb[n]);
			if (n < vx.Size()) { mo.vel = (0, 0, 0); mo.pitch = vp[n]; }
			else { Console.Printf("AJARTEST lab29Views=%d", vx.Size()); finished = true; }
			return;
		}
		if (mode == 2) Walk(mo);
		else if (mode == 3) Monsters(mo);
		else if (mode == 4) SaveLoad(mo);
	}
}
