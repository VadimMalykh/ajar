// The hatch door lab's tests (map HATCH: tools/map_hatch.py; the door hatch.zs; PLAN.md, "The hatch door lab").
//   MAP=HATCH MODE=n tools/smoke.sh (TIMEOUT 400 or more on a busy machine)
//   1  views (screenshots, tools/smoke_HATCH_1.cfg: one at 50 + 70 n, the automap last)
//   2  the rule, H1 and H2, by real USE presses: hung, run at from both ends, taken down, swapped, the brass frame,
//      the reach rule through the hatch, the put-clear cases, the refusals
//   3  what passes (H3, H4, H6): bodies (none), shots and missiles from 200 and 40 both ways, the panels, sound,
//      sight, real monsters firing through it, the target and the steel door, the thief, a lodger, a Stray door
//   4  the walk: the intended answer from the start to the level's end by the player's own moves, the fight through
//      the hatch first
// Ids: frames 101, 102 (the hall's north wall), 190 the brass frame (the night room); far sides 216 (the HATCH door's,
// in the cell's north wall), 201 (RED's, the night room's west end). The steel door: sector tag 1, x 768..784.

// Something to shoot at that stays where it is put and keeps count.
class HatchDummy : Actor
{
	int hits;
	Default
	{
		Radius 16;
		Height 56;
		Health 100000;
		Mass 100000;
		+SHOOTABLE +SOLID +NOBLOOD +DONTTHRUST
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
		return 0;
	}
}

// A solid block in the way (the put-clear cases: no room in front of a recess).
class HatchBlock : Actor
{
	Default
	{
		Radius 64;
		Height 128;
		+SOLID +NOGRAVITY +DONTTHRUST +NOBLOOD +INVISIBLE
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}
}

// Carried into the level that follows the test's end: the test stands down there.
class HatchTestDone : Inventory
{
	Default
	{
		+INVENTORY.UNDROPPABLE +INVENTORY.UNTOSSABLE
	}
}

class HatchTest : EventHandler
{
	const WALKKEY = 0x1900;
	const RUNKEY = 0x3200;
	const HOME = 190;
	const FAR = 216;
	const RED_FAR = 201;
	int tic, cur, tt, checks, fails, mode;
	AjarHandler h;
	AjarDoor hatch, red;
	Array<Actor> made;
	string summary;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "HATCH"; }
	// a segment of n tics from cur; one ended early by Cut() keeps the length it was cut to
	Array<int> cutStart, cutLen;
	int segStart;
	bool Seg(int n)
	{
		int k = cutStart.Find(cur);
		if (k < cutStart.Size()) n = cutLen[k];
		bool now = tic >= cur && tic < cur + n;
		if (now) { tt = tic - cur; segStart = cur; }
		cur += n;
		return now;
	}
	void Cut() { if (cutStart.Find(segStart) == cutStart.Size()) { cutStart.Push(segStart); cutLen.Push(tt + 1); } }
	bool At() { return Seg(1); }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	void Done(string what) { Console.Printf("AJARTEST %sDone=1 checks=%d failed=%d", what, checks, fails); summary = what; }

	// --- places ---------------------------------------------------------------------------------------------------
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	Line L(int id) { return h.FindLine(id); }
	AjarFrame F(int id) { return h.FindFrame(id); }
	Vector2 Mouth(int id) { Line l = L(id); return (l.v1.p + l.v2.p) / 2; }
	Vector2 Inward(int id) { Line l = L(id); Vector2 d = l.v2.p - l.v1.p; return (d.y, -d.x).Unit(); }
	Vector2 Off(int id, double k) { return Mouth(id) + Inward(id) * k; }
	double InAngle(int id) { Vector2 n = Inward(id); return VectorAngle(n.x, n.y); }
	double Past(int id, Vector2 p) { return -((p - Mouth(id)) dot Inward(id)); }
	bool Facing(Actor a, double ang) { return abs(Actor.DeltaAngle(a.angle, ang)) < 1; }
	string RegionAt(Vector2 p)
	{
		if (p.x >= 0 && p.x <= 768 && p.y >= 0 && p.y <= 600) return "hall";
		if (p.x > 768 && p.x < 784 && p.y >= 224 && p.y <= 288) return "steel";
		if (p.x >= 784 && p.x <= 1168 && p.y >= 64 && p.y <= 528) return "cell";
		if (p.x >= -832 && p.x <= -384 && p.y >= 448 && p.y <= 704) return "night";
		if (p.x >= -704 && p.x < 0 && p.y >= 352 && p.y < 448) return "corridor";
		return "?";
	}
	string Region(Actor a) { return a ? RegionAt(a.pos.xy) : "gone"; }
	string Where(Actor a) { return a ? String.Format("%s (%.1f,%.1f,%.1f) facing %.1f", Region(a), a.pos.x, a.pos.y, a.pos.z, a.angle) : "gone"; }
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
	void PoseAt(Actor mo, int id, double k) { Vector2 p = Off(id, k); Pose(mo, p.x, p.y, InAngle(id) + 180); }
	string Line_(int id)
	{
		Line l = L(id);
		if (!l) return String.Format("%d: none", id);
		Line d = l.getPortalDestination();
		return String.Format("%d: portal to %d, %s, mid %s", id, d ? d.GetID(0) : 0, (l.flags & Line.ML_BLOCKING) ? "blocking" : "open",
			TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)));
	}
	string Spr(Actor a)
	{
		static const string n[] = { "AJHX", "AJHZ", "AJD1", "AJD7", "AJDY" };
		for (int i = 0; i < n.Size(); i++) if (a.sprite == Actor.GetSpriteIndex(n[i])) return n[i];
		return "other";
	}
	string DoorS(AjarDoor d)
	{
		if (!d) return "none";
		return String.Format("%s: args %d %d, frame %d, carried %d (hand %d), %s, sprite %s, glow %d, back %s", d.Label(), d.args[0], d.args[1],
			d.frame ? d.frame.args[0] : 0, d.carried, h.carried == d, d.bInvisible ? "hidden" : "shown", Spr(d), d.glowR, d.BackTex());
	}
	bool LinkedTo(int id, int to) { Line l = L(id); Line d = l ? l.getPortalDestination() : null; return d && d.GetID(0) == to && !(l.flags & Line.ML_BLOCKING); }
	bool Walled(int id, string mid) { Line l = L(id); return l && (l.flags & Line.ML_BLOCKING) && !l.getPortalDestination() && TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) ~== mid; }
	bool Said(string w) { return h.said.IndexOf(w) >= 0; }
	string SaidNow() { return "said: " .. h.said; }
	bool InPool(int id) { Array<int> ids; h.StrayPool(ids); return ids.Find(id) < ids.Size(); }
	string PoolS()
	{
		Array<int> ids;
		h.StrayPool(ids);
		string s = "pool:";
		for (int i = 0; i < ids.Size(); i++) s = s .. String.Format(" %d%s", ids[i], h.StrayUsed(ids[i]) ? "(used)" : "");
		return s;
	}
	// the recess in front of portal line id: raised (SILL / TOP), or flat (0 / 96), and its mouth's room face
	Sector Rec(int id) { return L(id).frontsector; }
	bool RaisedAt(int id) { Sector r = Rec(id); return abs(r.CenterFloor() - AjarHatch.SILL) < 0.01 && abs(r.CenterCeiling() - AjarHatch.TOP) < 0.01; }
	bool FlatAt(int id) { Sector r = Rec(id); return abs(r.CenterFloor()) < 0.01 && abs(r.CenterCeiling() - 96) < 0.01; }
	string Faces(int id)
	{
		Sector r;
		Line m;
		int sd;
		[r, m, sd] = AjarHatch.Recess(h, id);
		if (!m) return "no mouth";
		return String.Format("%s/%s", TexMan.GetName(m.sidedef[sd].GetTexture(Side.top)), TexMan.GetName(m.sidedef[sd].GetTexture(Side.bottom)));
	}
	string RecS(int id) { Sector r = Rec(id); return String.Format("%d: floor %.0f ceiling %.0f, mouth %s", id, r.CenterFloor(), r.CenterCeiling(), Faces(id)); }
	bool HungRaised(int id) { return hatch.frame == F(id) && LinkedTo(id, FAR) && LinkedTo(FAR, id) && RaisedAt(id) && RaisedAt(FAR) && AjarHatch.Raised(hatch); }
	bool BothFlat(int id) { return FlatAt(id) && FlatAt(FAR) && !AjarHatch.SetOf(hatch); }

	// --- the player's controls ------------------------------------------------------------------------------------
	int fwd, sideKey;
	uint btn;
	Vector2 walkGoal;
	bool walking;
	void Keys(int f = 0, uint b = 0, int s = 0) { fwd = f; btn = b; sideKey = s; }
	void WalkTo(double x, double y) { walkGoal = (x, y); walking = true; }
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp) return;
		if (walking)
		{
			Vector2 d = walkGoal - mo.pos.xy;
			if (d.Length() < 6) { walking = false; fwd = 0; sideKey = 0; mo.vel.xy = (0, 0); }
			else { mo.angle = VectorAngle(d.x, d.y); fwd = d.Length() < 32 ? 0x800 : WALKKEY; }
		}
		if (!(fwd || btn || sideKey)) return;
		pp.player.cmd.forwardmove = fwd;
		pp.player.cmd.sidemove = sideKey;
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
	void UseAt(Actor mo, int id, double k = 48) { PoseAt(mo, id, k); PressUse(mo); }
	void Carry(AjarDoor d)
	{
		if (h.carried == d) return;
		if (h.carried) Info("Carry: " .. h.carried.Label() .. " was in the hand");
		if (d.frame) d = h.Unhang(d.frame);
		h.carried = d;
		d.carried = true;
		d.Hide();
	}
	void Put(AjarDoor d, int id)
	{
		if (h.carried == d) h.carried = null;
		if (d.frame) h.Unhang(d.frame);
		h.Hang(d, F(id));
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
	void Into(Actor mo, int from, double k = 48) { PoseAt(mo, from, k); Keys(WALKKEY); }
	bool CameOut(Actor mo, int to) { return mo && (mo.pos.xy - Mouth(to)).Length() < 320 && Past(to, mo.pos.xy) < 0 && Facing(mo, InAngle(to)); }
	void Walk(Actor mo, string name, int from, int to, int n = 24)
	{
		if (At()) Into(mo, from);
		if (Seg(n) && tt == n - 1) { Keys(); mo.vel = (0, 0, 0); Check(name, CameOut(mo, to), String.Format("%s; %.1f in front of %d", Where(mo), -Past(to, mo.pos.xy), to)); }
	}

	Actor Make(class<Actor> cls, double x, double y, double ang = 0, double z = -1)
	{
		Actor a = Actor.Spawn(cls, (x, y, z >= 0 ? z : FloorAt((x, y))));
		if (!a) return null;
		a.angle = ang;
		made.Push(a);
		return a;
	}
	void ClearMade()
	{
		for (int i = 0; i < made.Size(); i++) if (made[i]) { made[i].ClearCounters(); made[i].Destroy(); }
		made.Clear();
	}
	static void Strip(Actor a)
	{
		if (!a) return;
		let si = a.FindInventory("AjarSense");
		if (si) si.Destroy();
		let ei = a.FindInventory("AjarHatchEye");
		if (ei) ei.Destroy();
	}
	// still: its state held, no door sense, no target
	static void Freeze(Actor a)
	{
		if (!a) return;
		Strip(a);
		a.target = null;
		a.tics = -1;
		a.vel = (0, 0, 0);
	}
	Array<Actor> cellOwn;      // the level's own two imps and demon
	void ClearOwn() { for (int i = 0; i < cellOwn.Size(); i++) if (cellOwn[i]) { cellOwn[i].ClearCounters(); cellOwn[i].Destroy(); } cellOwn.Clear(); }

	// --- the tic --------------------------------------------------------------------------------------------------
	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo || mo.FindInventory("HatchTestDone")) return;
		tic++;
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			mode = CVar.GetCVar("ajar_autotest").GetInt();
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (AjarHatch.IsHatch(d)) hatch = d;
				else if (d.args[1] == 1) red = d;
			}
			let mi = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(mi.Next())) if (a.bIsMonster && a.health > 0) cellOwn.Push(a);
			// (MODE 4: buddha, so that what hurts him through the hatch is counted, WorldThingDamaged)
			mo.player.cheats |= mode == 4 ? CF_BUDDHA : CF_GODMODE;
			if (mode != 4) mo.player.cheats |= CF_NOTARGET;
			Info("start " .. Where(mo) .. "; " .. DoorS(hatch) .. "; " .. DoorS(red) .. String.Format("; %d monsters", cellOwn.Size()));
			if (mode == 2 || mode == 3) ClearOwn();
		}
		cur = 2;
		if (mode == 1) Views(mo);
		else if (mode == 2) Rule(mo);
		else if (mode == 3) Passes(mo);
		else if (mode == 4) TheWalk(mo);
		Drive(mo);
	}

	override void WorldUnloaded(WorldEvent e)
	{
		let mo = players[consoleplayer].mo;
		if (!Testing() || !tic || (mo && mo.FindInventory("HatchTestDone"))) return;
		if (mode == 4)
		{
			Check("levelEnds", h.wayOutBuilt, String.Format("at tic %d, next %s", tic, e.NextMap));
			Done("hatch");
		}
		else if (summary == "") Check("levelEndedEarly", false, String.Format("at tic %d", tic));
		CVar.FindCVar("ajar_autotest").SetInt(0);
		if (mo) mo.GiveInventory("HatchTestDone", 1);
	}

	// what hurt the player (MODE 3: real monsters firing through the hatch)
	Array<string> hurtBy;
	override void WorldThingDamaged(WorldEvent e)
	{
		if (!Testing() || !e.Thing || !e.Thing.player) return;
		hurtBy.Push(String.Format("%s/%s", e.DamageSource ? e.DamageSource.GetClassName() : 'none', e.Inflictor ? e.Inflictor.GetClassName() : 'none'));
	}
	int activated;
	override void WorldLineActivated(WorldEvent e) { if (Testing() && e.ActivatedLine) activated = e.ActivatedLine.Index(); }

	// === MODE=1: views (set up at 10 + 70 n, posed at 20 + 70 n, checked at 45 + 70 n, a screenshot at 50 + 70 n) ====
	const NVIEWS = 15;
	void View(Actor mo, int n, double x, double y, double ang, string what, double pitch = 0)
	{
		if (tic == 20 + 70 * n) { Pose(mo, x, y, ang, pitch); Info(String.Format("view %d: %s; at (%.0f,%.0f) facing %.0f", n, what, x, y, ang)); }
		if (tic == 45 + 70 * n) Check(String.Format("view%d", n), (mo.pos.xy - (x, y)).Length() < 1, Where(mo) .. "; hand " .. (h.carried ? h.carried.Label() : "-"));
	}
	bool Set(int n) { return tic == 10 + 70 * n; }
	void AtTheHatch()
	{
		// the level's two imps and demon brought to the far side's mouth, held there
		static const double xs[] = { 948, 976, 1004 };
		static const double ys[] = { 418, 408, 418 };
		for (int i = 0; i < cellOwn.Size() && i < 3; i++)
		{
			Actor a = cellOwn[i];
			if (!a) continue;
			int k = a is "Demon" ? 1 : i == 0 ? 0 : 2;
			a.SetOrigin((xs[k], ys[k], 0), false);
			a.angle = 90;
			Freeze(a);
		}
	}
	void Views(Actor mo)
	{
		for (int i = 0; i < cellOwn.Size(); i++) if (cellOwn[i]) Freeze(cellOwn[i]);
		View(mo, 0, 160, 150, 270, "H1 the HATCH door leaning, close");
		if (Set(1)) { Carry(hatch); Check("viewHand", h.carried == hatch, DoorS(hatch)); }
		View(mo, 1, 384, 300, 90, "H1 the HATCH door in the hand (the status bar)");
		if (Set(2)) { Put(hatch, 101); Check("viewHung101", HungRaised(101), RecS(101) .. "; " .. RecS(FAR)); }
		View(mo, 2, 192, 196, 90, "H2 hung in 101, from the hall at 300");
		View(mo, 3, 192, 416, 90, "H2 hung in 101, from the hall at 80");
		View(mo, 4, 107, 411, 45, "H2 hung in 101, aslant at 45 degrees");
		if (Set(5)) AtTheHatch();
		View(mo, 5, 192, 416, 90, "the imps and the demon at the hatch, from the hall at 80");
		View(mo, 6, 182, 456, 80, "the cell through the hatch, close, a little to the side");
		if (Set(7)) { for (int i = 0; i < cellOwn.Size(); i++) if (cellOwn[i]) cellOwn[i].SetOrigin((1120 - 40 * i, 200, 0), false); }
		View(mo, 7, 150, 420, 62, "RED through the hatch (aslant: the cell's south-west corner)");
		View(mo, 8, 976, 300, 90, "the hatch from inside the cell: the leaf's back, the hall through it");
		View(mo, 9, 1060, 360, 120, "the hatch from inside the cell, aslant");
		if (Set(10)) { Lean(hatch, 160, 40); Check("viewLeaningAgain", !hatch.frame && BothFlat(101) && Walled(FAR, "AJDR16"), RecS(FAR) .. "; " .. Line_(FAR)); }
		View(mo, 10, 976, 330, 90, "the far side's shut face in the cell, the door leaning in the hall");
		View(mo, 11, 560, 256, 0, "the cell's steel door shut, from the hall");
		if (Set(12))
		{
			let ti = ThinkerIterator.Create("AjarTarget");
			AjarTarget t = AjarTarget(ti.Next());
			if (t) t.Trigger(h);
		}
		View(mo, 12, 560, 256, 0, "the cell's steel door open, from the hall (the target set off by script)");
		if (Set(13)) { Put(hatch, 102); Check("viewHung102", HungRaised(102), RecS(102)); }
		View(mo, 13, 576, 330, 90, "hung in 102 with the steel door open; 101 empty", 0);
		if (tic == 20 + 70 * NVIEWS) mo.GiveInventory("Allmap", 1);
		View(mo, 14, 400, 400, 90, "the hall from the middle, looking north at both frames");
		View(mo, NVIEWS, 384, 256, 90, "the automap (the cfg opens it): the HATCH door hung in 102");
		if (tic == 50 + 70 * NVIEWS) Done("views");
	}

	// === MODE=2: the rule ==============================================================================================
	Vector2 runFrom;
	double deepest;
	bool crossedOver;
	string startTop, startBottom, farTop, farBottom;
	Actor mon;
	Actor block;
	// run (or strafe-run) at frame id's mouth from k in front for n tics; then back off for 30
	void RunAt(Actor mo, string name, int id, bool strafe, int n = 70)
	{
		if (At())
		{
			PoseAt(mo, id, 96);
			if (strafe) mo.angle += 30;
			runFrom = mo.pos.xy;
			deepest = 1e9;
			crossedOver = false;
			Keys(RUNKEY, 0, strafe ? -0x2800 : 0);
		}
		if (Seg(n))
		{
			double p = -Past(id, mo.pos.xy);
			if (p < deepest) deepest = p;
			if ((mo.pos.xy - runFrom).Length() > 300 || Region(mo) != (id == FAR ? "cell" : "hall")) crossedOver = true;
			if (tt == n - 1)
			{
				Keys(-RUNKEY);
				Check(name, !crossedOver && deepest > 16, String.Format("%s; nearest %.1f in front of the portal line (the mouth 16, the sill's foot)", Where(mo), deepest));
				runFrom = mo.pos.xy;
			}
		}
		if (Seg(30) && tt == 29)
		{
			Keys();
			mo.vel = (0, 0, 0);
			Check(name .. "WalksAway", (mo.pos.xy - runFrom).Length() > 60 && mo.TestMobjLocation(), String.Format("%s, %.1f back", Where(mo), (mo.pos.xy - runFrom).Length()));
		}
	}
	void Rule(Actor mo)
	{
		// H1: leaning, its look, its label, the pool
		if (At())
		{
			Check("h1Leaning", hatch && red && !hatch.frame && !hatch.carried && !hatch.bInvisible && hatch.args[0] == FAR && hatch.args[1] == AjarHatch.HATCH, DoorS(hatch));
			Check("h1Label", hatch.Label() == "HATCH", hatch.Label());
			Check("h1Look", Spr(hatch) == "AJHX" && hatch.glowR == AjarHatch.GLOW_R && hatch.BackTex() == "AJDR16" && TexMan.CheckForTexture(AjarHatch.HAND, TexMan.Type_Any).IsValid(), DoorS(hatch));
			Check("h1FarSideShut", Walled(FAR, "AJDR16") && FlatAt(FAR), Line_(FAR) .. "; " .. RecS(FAR));
			Check("h1InThePool", PoolS() == "pool: 201 216", PoolS());
			startTop = Faces(101);
			farTop = Faces(FAR);
			Info("faces before: 101 " .. startTop .. ", 216 " .. farTop);
		}
		if (At()) { Pose(mo, 160, 100, 270); PressUse(mo); }
		if (At())
		{
			bool cause = false;
			for (int g = 5; g <= 20; g++) if (h.ColourTaken(g)) cause = true;
			Check("h7NoCause", h.carried == hatch && !cause, DoorS(hatch));
			Check("h1TakenSaysFirst", h.carried == hatch && hatch.bInvisible && h.said == AjarHatch.FIRST, SaidNow());
		}
		// H2: hung at 101 by a real USE
		if (At()) UseAt(mo, 101);
		if (At())
		{
			Check("h2HungAt101", hatch.frame == F(101) && !h.carried && h.said == AjarHatch.HUNG, SaidNow() .. "; " .. DoorS(hatch));
			Check("h2LinkedBothWays", LinkedTo(101, FAR) && LinkedTo(FAR, 101), Line_(101) .. "; " .. Line_(FAR));
			Check("h2BothRaised", RaisedAt(101) && RaisedAt(FAR), RecS(101) .. "; " .. RecS(FAR));
			Check("h2Faces", Faces(101) == "AJHXTRIM/AJHXLOW" && Faces(FAR) == "AJHCTR16/AJHCLOW", Faces(101) .. "; " .. Faces(FAR));
			Check("h2LeafHidden", hatch.bInvisible && hatch.glowR == 0, DoorS(hatch));
			Check("h2FarSideUsed", h.StrayUsed(FAR), PoolS());
			Check("h7NoColour", hatch.Colour() == 0 && AjarHandler.FrameLamp(F(101)) == 0 && JigsawLock.Holds(F(101)) == -1 && red.Colour() == 1,
				String.Format("colour %d, lamp %d, jigsaw %d", hatch.Colour(), AjarHandler.FrameLamp(F(101)), JigsawLock.Holds(F(101))));
		}
		// the player runs at it, and strafes at it, from the hall and from the cell: never through, never stuck
		RunAt(mo, "h3RunFromTheHall", 101, false);
		RunAt(mo, "h3StrafeFromTheHall", 101, true);
		RunAt(mo, "h3RunFromTheCell", FAR, false);
		RunAt(mo, "h3StrafeFromTheCell", FAR, true);
		// taken down by a real USE: both recesses as they were
		if (At()) UseAt(mo, 101);
		if (At())
		{
			Check("h2Unhinged", h.carried == hatch && !hatch.frame && h.said == "You unhinge the HATCH door." && Walled(101, "AJFRAME") && Walled(FAR, "AJDR16"),
				SaidNow() .. "; " .. Line_(101) .. "; " .. Line_(FAR));
			Check("h2BothFlatAgain", BothFlat(101) && Faces(101) == startTop && Faces(FAR) == farTop, RecS(101) .. "; " .. RecS(FAR));
		}
		// hung at 102; RED swapped in for it and back (the test brings RED)
		if (At()) UseAt(mo, 102);
		if (At()) Check("h2HungAt102", HungRaised(102) && FlatAt(101) && h.said == AjarHatch.HUNG, RecS(102) .. "; " .. RecS(FAR) .. "; " .. SaidNow());
		if (At()) { Lean(red, 384, 200); h.carried = null; Carry(red); UseAt(mo, 102); }
		if (At()) Check("h2SwappedForRed", red.frame == F(102) && h.carried == hatch && LinkedTo(102, RED_FAR) && BothFlat(102) && Walled(FAR, "AJDR16")
			&& h.said == "You swap the HATCH door for the RED one.", SaidNow() .. "; " .. RecS(102) .. "; " .. RecS(FAR));
		if (At()) UseAt(mo, 102);
		if (At()) Check("h2SwappedBack", HungRaised(102) && h.carried == red && h.said == "You swap the RED door for the HATCH one.", SaidNow() .. "; " .. RecS(102));
		// the brass frame: the HATCH door makes no way out; RED swapped in for it does; and back
		if (At()) { Put(red, 101); Carry(hatch); UseAt(mo, HOME); }
		if (At()) Check("h6BrassTakesItNoWayOut", HungRaised(HOME) && !h.wayOutBuilt && h.said == AjarHatch.HUNG, SaidNow() .. "; " .. RecS(HOME));
		if (At()) { Carry(red); UseAt(mo, HOME); }
		if (At()) Check("h6RedMakesTheWayOut", red.frame == F(HOME) && h.wayOutBuilt && h.carried == hatch && BothFlat(HOME), SaidNow() .. "; " .. RecS(HOME));
		// (the way out made, RED stays home: a press there leaves it, as with every way_home)
		if (At()) UseAt(mo, HOME);
		if (At()) Check("h6RedStaysHome", red.frame == F(HOME) && h.wayOutBuilt && h.carried == hatch, SaidNow() .. "; " .. DoorS(red));
		if (At()) { Lean(red, 824, 80); Put(hatch, 101); }
		// the reach rule: a real USE from the cell through the hatch, at its own frame and leaf
		if (At()) { h.reachSaid = 0; h.said = ""; activated = -1; PoseAt(mo, FAR, 33); PressUse(mo); }
		if (At()) Check("h3ReachRefused", HungRaised(101) && !h.carried && h.said == AjarHatch.REACH, SaidNow() .. "; " .. Where(mo) .. "; the leaf at " .. String.Format("(%.1f,%.1f,%.1f)", hatch.pos.x, hatch.pos.y, hatch.pos.z));
		// (information: a switch just beyond the hatch: frame 101's mouth given Door_Close on no sector for one press)
		if (At())
		{
			Sector r;
			Line m;
			int s;
			[r, m, s] = AjarHatch.Recess(h, 101);
			if (m)
			{
				int sp = m.special, a0 = m.args[0];
				m.special = 10;
				m.args[0] = 999;
				h.reachSaid = 0;
				activated = -1;
				PoseAt(mo, FAR, 33);
				PressUse(mo);
				Info(String.Format("a USE through the hatch at a switch just beyond it (101's mouth, Door_Close): %s; said: %s",
					activated == m.Index() ? "the switch was worked" : activated >= 0 ? String.Format("line %d worked", activated) : "nothing worked", h.said));
				m.special = sp;
				m.args[0] = a0;
			}
		}
		// put clear: the player as deep in the recess as he gets, hanging it there (a real USE with his box 12 into it;
		// then by script with his box against the portal line)
		if (At()) { Carry(hatch); PoseAt(mo, 101, 20); PressUse(mo); }
		if (At()) Check("h2PlayerPutClearUse", HungRaised(101) && -Past(101, mo.pos.xy) >= 16 + mo.radius && mo.TestMobjLocation() && mo.health > 0, Where(mo) .. "; " .. RecS(101));
		if (At()) { Carry(hatch); PoseAt(mo, 101, 17); Info("deep: " .. Where(mo)); h.UseFrame(F(101), mo); }
		if (At()) Check("h2PlayerPutClearDeep", HungRaised(101) && -Past(101, mo.pos.xy) >= 16 + mo.radius && mo.TestMobjLocation() && mo.health > 0, Where(mo) .. "; " .. RecS(101));
		// a monster in the far side's recess, and one in the frame's
		if (At()) { Carry(hatch); Vector2 p = Off(FAR, 12); mon = Make("ZombieMan", p.x, p.y, 90); Freeze(mon); PoseAt(mo, 101, 64); h.UseFrame(F(101), mo); }
		if (At()) Check("h2MonsterPutClearFar", HungRaised(101) && mon && mon.health > 0 && Region(mon) == "cell" && -Past(FAR, mon.pos.xy) >= 16 + mon.radius && mon.TestMobjLocation(), Where(mon));
		if (At()) { ClearMade(); Carry(hatch); Vector2 p = Off(101, 10); mon = Make("ZombieMan", p.x, p.y, 270); Freeze(mon); PoseAt(mo, 102, 64); h.UseFrame(F(101), mo); }
		if (At()) Check("h2MonsterPutClearFrame", HungRaised(101) && mon && mon.health > 0 && Region(mon) == "hall" && -Past(101, mon.pos.xy) >= 16 + mon.radius && mon.TestMobjLocation(), Where(mon));
		// no room: a block in front of the far side's mouth; a monster in the recess is telefragged
		if (At()) { ClearMade(); Carry(hatch); Vector2 p = Off(FAR, 10); mon = Make("ZombieMan", p.x, p.y, 90); Freeze(mon); p = Off(FAR, 81); block = Make("HatchBlock", p.x, p.y); PoseAt(mo, 101, 64); h.UseFrame(F(101), mo); }
		if (At()) Check("h2NoRoomMonsterTelefragged", HungRaised(101) && (!mon || mon.health <= 0), Where(mon) .. String.Format(", health %d", mon ? mon.health : 0));
		// the player in the far recess, the block behind him: refused, nothing changes
		if (At()) { ClearMade(); Carry(hatch); Vector2 p = Off(FAR, 81); block = Make("HatchBlock", p.x, p.y); PoseAt(mo, FAR, 20); h.said = ""; h.UseFrame(F(101), mo); }
		if (At()) Check("h2RefusedPlayerInTheWay", h.carried == hatch && !hatch.frame && BothFlat(101) && h.said == AjarHatch.IN_WAY && mo.health > 0, SaidNow() .. "; " .. Where(mo) .. "; " .. RecS(FAR));
		// a frame that is not 64 by 96 (102's recess made 128 high for the check): refused
		if (At()) { ClearMade(); Sector r = Rec(102); r.MoveCeiling(33, r.ceilingplane.PointToDist(r.centerspot, 128), -1, 1, false); h.said = ""; UseAt(mo, 102); }
		if (At())
		{
			Check("h2RefusedFrameNot64By96", h.carried == hatch && !hatch.frame && !F(102).door && h.said == AjarHatch.WILL_NOT, SaidNow() .. "; " .. RecS(102));
			Sector r = Rec(102);
			r.MoveCeiling(33, r.ceilingplane.PointToDist(r.centerspot, 96), -1, -1, false);
		}
		if (At()) { UseAt(mo, 102); }
		if (At()) Check("h2HungAfterAll", HungRaised(102), RecS(102) .. "; " .. SaidNow());
		if (At()) Done("rule");
	}

	// === MODE=3: what passes ============================================================================================
	HatchDummy dummy;
	Actor shot, imp, lodger, lodger2, thief, demon;
	AjarDoor stray;
	int crossed, hurt0, shotsOut, thiefJumps;
	Array<Actor> seenShots;
	bool seenThere, took, inRecess;
	Vector3 lastAt;
	Array<Actor> puffs;

	// a body stepped (TryMove, 8 a tic) from k in front of `from` straight at it, for 24 tics: it must not cross.
	// want: the control (it must)
	void Step(Actor mo, string name, class<Actor> cls, int from, double k, bool want = false, double z = -1, int to = FAR)
	{
		if (At())
		{
			ClearMade();
			Vector2 p = Off(from, k);
			mon = Make(cls, p.x, p.y, InAngle(from) + 180, z);
			Freeze(mon);
			if (mon) mon.bNoGravity = z >= 0;
			crossed = 0;
		}
		if (Seg(24))
		{
			Strip(mon);
			if (mon)
			{
				Vector2 before = mon.pos.xy;
				mon.TryMove(before + Actor.AngleToVector(mon.angle, 8), 0);
				mon.vel = (0, 0, 0);
				if ((mon.pos.xy - before).Length() > 20) crossed++;
			}
			if (tt == 23)
			{
				Check(name, mon && (want ? crossed == 1 && CameOut(mon, to) : crossed == 0 && -Past(from, mon.pos.xy) > 16) && mon.health > 0,
					String.Format("from %d: %s, crossings %d; %.1f in front of %d", from, Where(mon), crossed, mon ? -Past(from, mon.pos.xy) : 0, from));
				ClearMade();
			}
		}
	}
	// a lost soul charging at the hatch from the cell (SkullFly, 20 a tic, its own moves)
	void Charge(Actor mo, string name)
	{
		if (At())
		{
			ClearMade();
			Vector2 p = Off(FAR, 160);
			mon = Make("LostSoul", p.x, p.y, InAngle(FAR) + 180, 40);
			Strip(mon);
			mon.bSkullFly = true;
			mon.vel = (Actor.AngleToVector(mon.angle, 20), 0);
			crossed = 0;
			lastAt = mon.pos;
		}
		if (Seg(40))
		{
			if (mon && (mon.pos.xy - lastAt.xy).Length() > 60) crossed++;
			if (mon) lastAt = mon.pos;
			if (mon && mon.bSkullFly) mon.vel.xy = Actor.AngleToVector(mon.angle, 20);
			if (tt == 39) { Check(name, mon && crossed == 0 && Region(mon) == "cell", String.Format("%s, crossings %d", Where(mon), crossed)); ClearMade(); }
		}
	}

	// the player 160 in front of `from`, facing it, fires; a dummy 120 in front of `to`, on the line through both middles
	void ShotThrough(Actor mo, string name, int from, int to, bool isRocket, bool want)
	{
		if (At())
		{
			ClearMade();
			PoseAt(mo, from, 160);
			Vector2 p = Off(to, 120);
			dummy = HatchDummy(Make("HatchDummy", p.x, p.y));
		}
		if (At())
		{
			if (!isRocket) mo.LineAttack(mo.angle, 8192, 0, 10, 'Hitscan', "BulletPuff");
			else
			{
				Vector2 p = mo.pos.xy + Actor.AngleToVector(mo.angle, 24);
				shot = Actor.Spawn("Rocket", (p, mo.pos.z + 32));
				shot.target = mo;
				shot.angle = mo.angle;
				shot.Vel3DFromAngle(shot.Speed, mo.angle, 0);
			}
		}
		if (Seg(isRocket ? 40 : 2) && tt == (isRocket ? 39 : 1))
		{
			Check(name, dummy && (dummy.hits > 0) == want, String.Format("from %s through %d, the dummy 120 before %d: hits %d", Where(mo), from, to, dummy ? dummy.hits : -1));
			ClearMade();
		}
	}

	// H4: something fired level from `d` in front of `from`'s mouth, straight at it (aimed at z `at` at the mouth when
	// at >= 0): whether it comes out beyond `to`. kind: 0 the player's hitscan, 1 the player's missile (cls), 2 a
	// monster's missile (cls, fired by `by`), 3 a zombie's hitscan, 4 a revenant's missile (16 higher, not homing)
	void Probe(Actor mo, string name, int from, int to, double d, int kind, class<Actor> cls, class<Actor> by, bool want, double at = -1)
	{
		string there = to == FAR ? "cell" : "hall";
		if (At())
		{
			ClearMade();
			shot = null;
			seenThere = false;
			puffs.Clear();
			let pi = ThinkerIterator.Create("BulletPuff");
			Actor pf;
			while (pf = Actor(pi.Next())) puffs.Push(pf);
			Vector2 p = Off(from, 16 + d);
			double ang = InAngle(from) + 180;
			Actor src = mo;
			if (kind >= 2)
			{
				src = Make(by, p.x, p.y, ang);
				Freeze(src);
				Pose(mo, -300, 400, 0);                         // (the player out of the way, in the corridor)
			}
			else Pose(mo, p.x, p.y, ang);
			double sz = kind == 0 || kind == 3 ? src.pos.z + src.height / 2 + 8 : src.pos.z + 32 + (kind == 4 ? 16 : 0);
			double pitch = at >= 0 ? VectorAngle(d, sz - at) : 0;
			if (kind == 0 || kind == 3) src.LineAttack(ang, 8192, pitch, 3, 'Hitscan', "BulletPuff");
			else if (kind == 1)
			{
				mo.pitch = pitch;
				shot = mo.SpawnPlayerMissile(cls, ang, noautoaim: true);
				mo.pitch = 0;
			}
			else
			{
				shot = Actor.Spawn(cls, (src.pos.xy + Actor.AngleToVector(ang, src.radius / 2), sz));
				if (shot)
				{
					shot.target = src;
					shot.angle = ang;
					shot.Vel3DFromAngle(shot.Speed, ang, pitch);
					shot.tracer = null;
				}
			}
			if (kind == 0 || kind == 3)
			{
				let pi2 = ThinkerIterator.Create("BulletPuff");
				while (pf = Actor(pi2.Next())) if (puffs.Find(pf) == puffs.Size()) { lastAt = pf.pos; seenThere = RegionAt(pf.pos.xy) == there; }
			}
		}
		if (Seg(60))
		{
			if (shot && shot.bMissile) { lastAt = shot.pos; if (RegionAt(shot.pos.xy) == there) seenThere = true; }
			if (tt == 59)
			{
				Check(name, seenThere == want, String.Format("%s: last at (%.0f,%.0f,%.0f) %s", seenThere ? "came out" : "did not come out", lastAt.x, lastAt.y, lastAt.z, RegionAt(lastAt.xy)));
				if (shot) shot.Destroy();
				shot = null;
				ClearMade();
			}
		}
	}
	void Probes(Actor mo, int from, int to, string where)
	{
		for (int k = 0; k < 2; k++)
		{
			int d = k ? 40 : 200;
			string at = String.Format("%s%d", where, d);
			Probe(mo, "h4Hitscan" .. at, from, to, d, 0, null, null, true);
			Probe(mo, "h4Rocket" .. at, from, to, d, 1, "Rocket", null, true);
			Probe(mo, "h4Plasma" .. at, from, to, d, 1, "PlasmaBall", null, true);
			Probe(mo, "h4Bfg" .. at, from, to, d, 1, "BFGBall", null, true);
			Probe(mo, "h4ImpBall" .. at, from, to, d, 2, "DoomImpBall", "DoomImp", true);
			Probe(mo, "h4FatShot" .. at, from, to, d, 2, "FatShot", "Fatso", true);
			Probe(mo, "h4Tracer" .. at, from, to, d, 4, "RevenantTracer", "Revenant", true);
			Probe(mo, "h4ZombieShot" .. at, from, to, d, 3, null, "ZombieMan", true);
		}
	}

	// the player's weapon noise (SoundAlert, as A_FireBullets) in the hall; an imp asleep in the cell, its back to the far side
	void Noise(Actor mo, string name, bool want)
	{
		if (At())
		{
			ClearMade();
			Pose(mo, 384, 300, 90);
			imp = Make("DoomImp", 976, 200, 270);
			Strip(imp);
			for (int i = 0; i < level.sectors.Size(); i++) level.sectors[i].SoundTarget = null;
		}
		if (At()) { mo.player.cheats &= ~CF_NOTARGET; mo.SoundAlert(mo); }
		if (Seg(30) && tt == 29)
		{
			bool heard = imp && imp.CurSector.SoundTarget != null, woke = imp && imp.target != null;
			mo.player.cheats |= CF_NOTARGET;
			Check(name, want ? heard && woke : !heard && !woke, String.Format("the imp in the cell: heard %d, woke %d; %s; %s", heard, woke, Line_(101), Line_(FAR)));
			ClearMade();
			for (int i = 0; i < level.sectors.Size(); i++) level.sectors[i].SoundTarget = null;
		}
	}
	// a deaf imp in the cell facing the hatch; the player before 101 at 120, seen (not heard)
	void Sight(Actor mo, string name, bool want)
	{
		if (At())
		{
			ClearMade();
			PoseAt(mo, 101, 136);
			imp = Make("DoomImp", 960, 260, 90);
			imp.bAmbush = true;
			mo.player.cheats &= ~CF_NOTARGET;
		}
		if (Seg(90))
		{
			if (imp && imp.target) took = true;
			if (tt == 0) took = false;
			if (tt == 89)
			{
				mo.player.cheats |= CF_NOTARGET;
				let e = imp ? AjarHatchEye(imp.FindInventory("AjarHatchEye")) : null;
				Check(name, took == want, String.Format("the deaf imp woke %d (target %s, aiming through the hatch %d)", took, imp && imp.target ? imp.target.GetClassName() : 'none', e && e.on));
				ClearMade();
			}
		}
	}
	// a real monster in the cell, awake, the player before 101 (buddha): it fires through the hatch and hits him
	void Fires(Actor mo, string name, class<Actor> cls, Vector2 at)
	{
		if (At())
		{
			ClearMade();
			PoseAt(mo, 101, 136);
			mon = Make(cls, at.x, at.y, 90);
			mo.player.cheats &= ~(CF_NOTARGET | CF_GODMODE);
			mo.player.cheats |= CF_BUDDHA;
			mo.health = mo.player.health = 100;
			hurtBy.Clear();
			shotsOut = 0;
			seenShots.Clear();
			mon.target = mo;
			if (mon.SeeState) mon.SetState(mon.SeeState);
		}
		if (Seg(350))
		{
			mo.angle = InAngle(101) + 180;
			// it is kept where it was put, in view of the hatch: left to walk it wandered out of the view in three
			// runs of five and never fired in the 350 tics (2026-12-09, on main's package too)
			if (mon && mon.health > 0) mon.SetOrigin((at.x, at.y, mon.pos.z), false);
			let si = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(si.Next()))
				if ((a is "BulletPuff" || (a.bMissile && a.target == mon)) && seenShots.Find(a) == seenShots.Size() && RegionAt(a.pos.xy) == "hall") { seenShots.Push(a); shotsOut++; }
			if (tt == 349)
			{
				let e = mon ? AjarHatchEye(mon.FindInventory("AjarHatchEye")) : null;
				string s = "";
				for (int i = 0; i < hurtBy.Size(); i++) s = s .. " " .. hurtBy[i];
				bool hit = false;
				for (int i = 0; i < hurtBy.Size(); i++) if (hurtBy[i].Left(String.Format("%s", cls.GetClassName()).Length()) == String.Format("%s", cls.GetClassName())) hit = true;
				Check(name, (hit || shotsOut > 0) && Region(mon) == "cell" && Region(mo) == "hall", String.Format("hurt by:%s; shots out in the hall %d; %s; %s, attacks while aiming %d", s, shotsOut, Where(mo), Where(mon), e ? e.fired : -1));
				mo.player.cheats &= ~CF_BUDDHA;
				mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
				mo.health = mo.player.health = 100;
				ClearMade();
			}
		}
	}

	void ThiefTakes(Actor mo)
	{
		if (At())
		{
			ClearMade();
			Put(hatch, 101);
			Pose(mo, 384, 200, 90);
			thief = Make("AjarThief", 400, 380, 90);
			if (thief) { thief.args[1] = 1; AjarThief(thief).testMode = 1; }
			took = false;
			thiefJumps = 0;
			if (thief) lastAt = thief.pos;
		}
		if (Seg(420))
		{
			let th = AjarThief(thief);
			if (thief && (thief.pos.xy - lastAt.xy).Length() > 96) thiefJumps++;
			if (thief) lastAt = thief.pos;
			if (th && th.loot == hatch && !took)
			{
				took = true;
				Check("h6ThiefTakesItDown", !hatch.frame && BothFlat(101) && Walled(101, "AJFRAME") && Walled(FAR, "AJDR16"), RecS(101) .. "; " .. RecS(FAR) .. String.Format(" at tic %d", tt));
			}
			if (tt == 419)
			{
				if (!took) Check("h6ThiefTakesItDown", false, "never: " .. DoorS(hatch) .. "; thief " .. Where(thief));
				Check("h6ThiefHangsIt", hatch.frame && AjarHatch.Raised(hatch) && RaisedAt(hatch.frame.args[0]) && RaisedAt(FAR) && thiefJumps == 0,
					DoorS(hatch) .. "; thief " .. Where(thief) .. String.Format(" (through the open steel door or not), jumps through an opening %d", thiefJumps));
				if (th && th.loot) { AjarDoor l = th.loot; th.loot = null; Lean(l, 160, 40); }
				ClearMade();
			}
		}
	}

	AjarTarget TheTarget() { let ti = ThinkerIterator.Create("AjarTarget"); return AjarTarget(ti.Next()); }
	void Passes(Actor mo)
	{
		// (the target stands straight opposite the far side: until its own test it takes no shots, so that the shots
		// through the hatch do not open the steel door before the sound and sight controls)
		if (At()) { Put(hatch, 101); Check("setUp", HungRaised(101), RecS(101) .. "; " .. RecS(FAR)); let t = TheTarget(); if (t) t.bShootable = false; }
		// the eye (41 over the floor) sees over the sill: a trace from the eye through the hatch reaches the cell
		if (At())
		{
			PoseAt(mo, 101, 96);
			FLineTraceData td;
			mo.LineTrace(mo.angle, 1000, 0, TRF_THRUACTORS, 41, 0, 0, td);
			Check("h4EyeSeesOverTheSill", RegionAt(td.HitLocation.xy) == "cell", String.Format("the trace ends at (%.0f,%.0f,%.0f) %s, type %d", td.HitLocation.x, td.HitLocation.y, td.HitLocation.z, RegionAt(td.HitLocation.xy), td.HitType));
		}
		// bodies: walking from the cell and from the hall, flying, Ajar's thief; the control through RED
		Step(mo, "h3ZombieFromTheCell", "ZombieMan", FAR, 40);
		Step(mo, "h3ImpFromTheCell", "DoomImp", FAR, 40);
		Step(mo, "h3DemonFromTheCell", "Demon", FAR, 48);
		Step(mo, "h3ZombieFromTheHall", "ZombieMan", 101, 40);
		Step(mo, "h3DemonFromTheHall", "Demon", 101, 48);
		Step(mo, "h3CacodemonFromTheCell", "Cacodemon", FAR, 48, false, AjarHatch.SILL + 1);
		Step(mo, "h3ThiefFromTheHall", "AjarThief", 101, 40);
		Step(mo, "h3LodgerFromTheHall", "AjarLodger", 101, 40);
		Charge(mo, "h3LostSoulCharges");
		if (At()) { Lean(hatch, 160, 40); Put(red, 101); }
		Step(mo, "h3ControlZombieThroughRed", "ZombieMan", 101, 40, true, -1, RED_FAR);
		if (At()) { Lean(red, 824, 80); Put(hatch, 101); }
		// shots past the other end, both ways; and with the door down nothing
		ShotThrough(mo, "h3HitscanHallToCell", 101, FAR, false, true);
		ShotThrough(mo, "h3RocketHallToCell", 101, FAR, true, true);
		ShotThrough(mo, "h3HitscanCellToHall", FAR, 101, false, true);
		ShotThrough(mo, "h3RocketCellToHall", FAR, 101, true, true);
		// H4: from 200 and 40, both ways
		Probes(mo, 101, FAR, "HallToCell");
		Probes(mo, FAR, 101, "CellToHall");
		// the panels: aimed at the lower (10) and the upper (86) from 200, nothing comes out
		Probe(mo, "h4LowerPanelHitscan", 101, FAR, 200, 0, null, null, false, 10);
		Probe(mo, "h4UpperPanelHitscan", 101, FAR, 200, 0, null, null, false, 86);
		Probe(mo, "h4LowerPanelRocket", 101, FAR, 200, 1, "Rocket", null, false, 10);
		Probe(mo, "h4UpperPanelRocket", 101, FAR, 200, 1, "Rocket", null, false, 86);
		Probe(mo, "h4LowerPanelHitscanFromTheCell", FAR, 101, 200, 0, null, null, false, 10);
		Probe(mo, "h4UpperPanelRocketFromTheCell", FAR, 101, 200, 1, "Rocket", null, false, 86);
		// sound: heard through the hatch hung; not with it down (in the hand), nor leaning
		Noise(mo, "h3NoiseThroughTheHatch", true);
		// sight: a deaf imp wakes on seeing the player through it
		Sight(mo, "h3DeafImpSeesThroughIt", true);
		// real monsters fire through it and hit
		Fires(mo, "h3ImpFiresThroughIt", "DoomImp", (976, 240));
		Fires(mo, "h3ZombieFiresThroughIt", "ZombieMan", (976, 240));
		if (At()) { Carry(hatch); Check("downForTheControls", BothFlat(101) && Walled(FAR, "AJDR16"), RecS(FAR)); }
		Noise(mo, "h3NoNoiseWhenDown", false);
		Sight(mo, "h3NoSightWhenDown", false);
		ShotThrough(mo, "h3HitscanNotWhenDown", 101, FAR, false, false);
		ShotThrough(mo, "h3RocketNotWhenDown", 101, FAR, true, false);
		if (At()) Lean(hatch, 160, 40);
		Noise(mo, "h3NoNoiseWhenLeaning", false);
		// the target, set off by a real shot through the hatch: the steel door opens; a demon in the cell walks out by it
		if (At())
		{
			ClearMade();
			Put(hatch, 101);
			demon = Make("Demon", 860, 256, 180);
			Freeze(demon);
			PoseAt(mo, 101, 64);
			let t = TheTarget();
			if (t) t.bShootable = true;
		}
		if (At()) mo.LineAttack(mo.angle, 8192, 0, 10, 'Hitscan', "BulletPuff");
		if (Seg(60) && tt == 59)
		{
			let ti = ThinkerIterator.Create("AjarTarget");
			AjarTarget t = AjarTarget(ti.Next());
			Sector st = level.PointInSector((776, 256));
			Check("h3TargetShotThroughTheHatch", t && t.done, t ? "" : "no target");
			Check("h3SteelDoorOpens", st.CenterCeiling() > 100, String.Format("the steel door's ceiling %.0f", st.CenterCeiling()));
		}
		if (At())
		{
			Pose(mo, 500, 256, 0);
			mo.player.cheats &= ~CF_NOTARGET;
			// (movedir west: Doom's chase never turns a monster straight round, and one spawned walks east, movedir 0)
			if (demon) { demon.tics = 1; demon.target = mo; demon.movedir = 4; demon.GiveInventoryType("AjarSense"); demon.SetState(demon.SeeState); }
			inRecess = false;
			seenThere = false;
		}
		if (Seg(420))
		{
			if (demon && demon.pos.y > 448 - demon.radius) inRecess = true;
			if (demon && RegionAt(demon.pos.xy) == "steel") seenThere = true;
			if (!RaisedAt(101) || !RaisedAt(FAR)) inRecess = true;
			if (demon && tt % 35 == 0) Info(String.Format("demon at %d: %s, target %s, sees the player %d, hatch eye %d", tt, Where(demon), demon.target ? demon.target.GetClassName() : 'none',
				demon.CheckSight(mo), demon.FindInventory("AjarHatchEye") && AjarHatchEye(demon.FindInventory("AjarHatchEye")).on));
			if (tt == 419 || (demon && Region(demon) == "hall" && seenThere))
			{
				Check("h3DemonOutByTheSteelDoor", demon && Region(demon) == "hall" && seenThere && !inRecess && RaisedAt(101) && RaisedAt(FAR),
					String.Format("%s; by the steel door %d; near the hatch or a recess moved %d; %s", Where(demon), seenThere, inRecess, RecS(FAR)));
				mo.player.cheats |= CF_NOTARGET;
				ClearMade();
				Cut();
			}
		}
		// the thief takes it down (both recesses flat) and hangs it again (raised)
		ThiefTakes(mo);
		// a lodger allowed 101 only, with the HATCH door in 101, stays in; one allowed 102 comes out
		if (At())
		{
			ClearMade();
			Put(hatch, 101);
			Pose(mo, 384, 200, 90);
			lodger = Make("AjarLodger", 200, 260);
			if (lodger) lodger.args[1] = 101;
			lodger2 = Make("AjarLodger", 560, 260);
			if (lodger2) lodger2.args[1] = 102;
		}
		if (Seg(240) && tt == 239)
		{
			let l1 = AjarLodger(lodger), l2 = AjarLodger(lodger2);
			Check("h6LodgerFindsItsFrameFilled", l1 && l1.inside && !l1.hole && l1.health > 0, l1 ? String.Format("inside %d, hole %d, at (%.0f,%.0f)", l1.inside, l1.hole ? l1.hole.args[0] : 0, l1.pos.x, l1.pos.y) : "none");
			Check("h6LodgerControlFrom102", l2 && l2.hole && l2.hole.args[0] == 102, l2 ? String.Format("inside %d, hole %d, at (%.0f,%.0f)", l2.inside, l2.hole ? l2.hole.args[0] : 0, l2.pos.x, l2.pos.y) : "none");
			ClearMade();
		}
		// a Stray door onto the far side while the HATCH door leans: an ordinary open door, walked both ways
		if (At())
		{
			Lean(hatch, 160, 40);
			Put(red, 102);
			stray = AjarDoor(Actor.Spawn("AjarDoor", (384, 200, 0)));
			stray.args[1] = AjarDoor.STRAY;
			Carry(stray);
			h.said = "";
			UseAt(mo, 101);
		}
		if (At()) Check("h2StrayOntoTheFarSide", stray && stray.frame == F(101) && stray.args[0] == FAR && LinkedTo(101, FAR) && LinkedTo(FAR, 101) && FlatAt(101) && FlatAt(FAR),
			SaidNow() .. "; " .. DoorS(stray) .. "; " .. RecS(FAR));
		Walk(mo, "h2StrayWalked101ToFar", 101, FAR);
		Walk(mo, "h2StrayWalkedFarTo101", FAR, 101);
		if (Seg(200) && tt == 199) Check("h2StrayGoneFarSideShut", !stray && Walled(FAR, "AJDR16") && Walled(101, "AJFRAME"), Line_(FAR) .. "; " .. Line_(101));
		// none onto it while it hangs: RED leaning, the HATCH door in 101: a Stray door in 102 opens onto RED's far side
		if (At())
		{
			Lean(red, 824, 80);
			Put(hatch, 101);
			stray = AjarDoor(Actor.Spawn("AjarDoor", (384, 200, 0)));
			stray.args[1] = AjarDoor.STRAY;
			Carry(stray);
			Check("h2PoolWhileHung", PoolS() == "pool: 201 216(used)", PoolS());
			UseAt(mo, 102);
		}
		if (At()) Check("h2StrayNotOntoItWhileItHangs", stray && stray.frame == F(102) && stray.args[0] == RED_FAR && HungRaised(101), SaidNow() .. "; " .. DoorS(stray));
		if (Seg(190) && tt == 189) Check("h2StrayGoneAgain", !stray && HungRaised(101), RecS(101));
		if (At()) Done("passes");
	}

	// === MODE=4: the walk ================================================================================================
	void Go(Actor mo, double x, double y, int n)
	{
		if (At()) WalkTo(x, y);
		if (Seg(n) && tt == n - 1 && (mo.pos.xy - (x, y)).Length() > 24) Check(String.Format("reached%.0f_%.0f", x, y), false, Where(mo));
	}
	void Front(Actor mo, int id, double k, int n) { Vector2 p = Off(id, k); Go(mo, p.x, p.y, n); }
	void Use(Actor mo, double ang) { if (At()) { walking = false; Keys(); mo.vel.xy = (0, 0); mo.angle = ang; PressUse(mo); } }
	void UseF(Actor mo, int id) { Use(mo, InAngle(id) + 180); }
	void Ahead(Actor mo, double ang, int n)
	{
		if (At()) { walking = false; mo.angle = ang; Keys(WALKKEY); }
		if (Seg(n) && tt == n - 1) { Keys(); mo.vel.xy = (0, 0); }
	}
	int Alive()
	{
		int n = 0;
		for (int i = 0; i < cellOwn.Size(); i++) if (cellOwn[i] && cellOwn[i].health > 0) n++;
		return n;
	}
	Actor demonOwn;
	int shots;
	// a real shot: the weapon in hand fired through its own states (as the fire key does), when it is ready
	bool Fire(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp || !pp.player.ReadyWeapon || !(pp.player.WeaponState & WF_WEAPONREADY)) return false;
		pp.FireWeapon(null);
		shots++;
		return true;
	}
	string Fight()
	{
		string r = String.Format("%d alive, %d shots, weapon %s", Alive(), shots, players[consoleplayer].ReadyWeapon ? players[consoleplayer].ReadyWeapon.GetClassName() : 'none');
		for (int i = 0; i < cellOwn.Size(); i++) if (cellOwn[i]) r = r .. String.Format("; %s %d %s eye %d", cellOwn[i].GetClassName(), cellOwn[i].health, Where(cellOwn[i]),
			cellOwn[i].FindInventory("AjarHatchEye") && AjarHatchEye(cellOwn[i].FindInventory("AjarHatchEye")).on);
		return r;
	}
	int demonNear, demonCross, fightStart;
	Vector2 demonWas;
	void TheWalk(Actor mo)
	{
		if (At())
		{
			Check("start", Region(mo) == "hall" && (mo.pos.xy - (384, 96)).Length() < 1 && Facing(mo, 90), Where(mo));
			for (int i = 0; i < cellOwn.Size(); i++) if (cellOwn[i] is "Demon") demonOwn = cellOwn[i];
			Check("threeInTheCell", Alive() == 3 && demonOwn && Region(demonOwn) == "cell", String.Format("%d alive", Alive()));
		}
		// the shotgun and the shells on the way
		Go(mo, 384, 168, 40);
		Go(mo, 336, 136, 30);
		Go(mo, 432, 136, 40);
		Go(mo, 160, 100, 90);
		Use(mo, 270);
		if (At()) Check("tookHatch", h.carried == hatch && h.said == AjarHatch.FIRST, SaidNow() .. "; " .. Where(mo));
		Front(mo, 101, 64, 90);
		UseF(mo, 101);
		if (At()) Check("hungAt101", HungRaised(101), SaidNow() .. "; " .. RecS(101));
		// the demon at the hatch, alive, for ten seconds: it does not cross (the player waits, out of its line a little)
		if (At()) { Pose(mo, mo.pos.x, mo.pos.y, InAngle(101) + 180); demonNear = demonCross = 0; demonWas = demonOwn ? demonOwn.pos.xy : (0, 0); }
		if (Seg(420))
		{
			if (demonOwn && demonOwn.health > 0)
			{
				if ((demonOwn.pos.xy - Mouth(FAR)).Length() < 100) demonNear++;
				if ((demonOwn.pos.xy - demonWas).Length() > 96 || Region(demonOwn) != "cell") demonCross++;
				demonWas = demonOwn.pos.xy;
			}
			if (tt % 70 == 0) Info(String.Format("waiting %d: ", tt) .. Fight());
			if (tt == 419) Check("demonAtTheHatchTenSeconds", demonOwn && demonOwn.health > 0 && demonNear >= 350 && demonCross == 0 && Region(mo) == "hall",
				String.Format("near the hatch %d tics of 420, crossings %d; %s; hurt %d", demonNear, demonCross, Where(demonOwn), 100 - mo.health));
		}
		// kill the three through the hatch: aim at whichever is seen through it, fire
		// (with the shotgun: the rockets on the floor of the hall end it in two shots, before an imp has fired)
		if (At()) { fightStart = tic; mo.A_SelectWeapon("Shotgun"); hurtBy.Clear(); }
		if (Seg(1400))
		{
			Actor best;
			double bd = 1e9;
			Line a = L(101), b = L(FAR);
			for (int i = 0; i < cellOwn.Size(); i++)
			{
				Actor m = cellOwn[i];
				if (!m || m.health <= 0) continue;
				Vector2 img = AjarSight.ImageThrough(a, b, m.pos.xy);
				double ang;
				if (!AjarSight.ClearTo(mo, a, img, 2, ang)) continue;
				double dd = (img - mo.pos.xy).Length();
				if (dd < bd) { bd = dd; best = m; }
			}
			if (best)
			{
				Vector2 img = AjarSight.ImageThrough(a, b, best.pos.xy);
				mo.angle = VectorAngle(img.x - mo.pos.x, img.y - mo.pos.y);
				Fire(mo);
			}
			else mo.angle = InAngle(101) + 180;
			if (tt % 70 == 0) Info(String.Format("fight %d: ", tt) .. Fight());
			if (!Alive() || tt == 1399)
			{
				Keys();
				Check("killedTheThreeThroughTheHatch", !Alive() && Region(mo) == "hall" && RaisedAt(101), String.Format("%d alive after %d tics, %d shots; %s", Alive(), tic - fightStart, shots, Where(mo)));
				int imp = 0, zom = 0, other = 0;
				for (int i = 0; i < hurtBy.Size(); i++) if (hurtBy[i].Left(7) == "DoomImp") imp++; else other++;
				string f = "";
				for (int i = 0; i < cellOwn.Size(); i++) if (cellOwn[i]) { let e = AjarHatchEye(cellOwn[i].FindInventory("AjarHatchEye")); f = f .. String.Format(" %s %d,", cellOwn[i].GetClassName(), e ? e.fired : -1); }
				Info(String.Format("the fight: the player hurt %d times through the hatch by imps, %d by others; attacks begun while aiming through it:%s", imp, other, f));
				Cut();
			}
		}
		// the target, with the pistol (its first shot goes true)
		if (At()) { mo.A_SelectWeapon("Pistol"); Vector2 p = Off(101, 64); Pose(mo, p.x, p.y, InAngle(101) + 180); }
		if (Seg(30)) { }
		if (Seg(40)) { if (tt == 0) took = false; if (!took) took = Fire(mo); }
		if (Seg(60) && tt == 59)
		{
			let ti = ThinkerIterator.Create("AjarTarget");
			AjarTarget t = AjarTarget(ti.Next());
			Info("the pistol: " .. Fight());
			Check("targetShotThroughTheHatch", t && t.done && level.PointInSector((776, 256)).CenterCeiling() > 100, String.Format("ceiling %.0f", level.PointInSector((776, 256)).CenterCeiling()));
		}
		Go(mo, 700, 256, 120);
		Go(mo, 860, 256, 40);
		if (At()) Check("intoTheCellByTheSteelDoor", Region(mo) == "cell", Where(mo));
		Go(mo, 824, 150, 60);
		Use(mo, 270);
		if (At()) Check("tookRed", h.carried == red, SaidNow() .. "; " .. Where(mo));
		Go(mo, 860, 256, 60);
		Go(mo, 700, 256, 40);
		Go(mo, 384, 400, 90);
		Go(mo, 40, 400, 90);
		Go(mo, -576, 400, 150);
		Go(mo, -576, 576, 40);
		Front(mo, HOME, 40, 40);
		if (At()) Check("inTheNightRoomWithRed", Region(mo) == "night" && h.carried == red, Where(mo));
		UseF(mo, HOME);
		if (At()) Check("wayOutBuilt", red.frame == F(HOME) && h.wayOutBuilt && Said("That is the way out."), SaidNow());
		Ahead(mo, InAngle(HOME) + 180, 40);
		if (At()) Check("stillHere", false, "the level should have ended: " .. Where(mo));
	}
}
