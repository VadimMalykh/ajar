// The Trio lab's tests (map TRIO: tools/map_trio.py; the door trio.zs; PLAN.md, "The Trio lab").
//   MAP=TRIO MODE=n tools/smoke.sh (TIMEOUT 400 or more on a busy machine). The level has one rule, B, the game's rule
//   (the cvar ajar_trio_rule's default, 1). Rule A is the tests' only: by EXTRA="+set ajar_trio_rule 0" (the cvar is
//   read at load: a cfg, run once the map is up, cannot set it) or by SetRule (MODE 2); nothing in the level sets it
//   (its lever went on 2026-12-10, the task trio-b-only). MODES 1, 3 and 4 are written for rule A and fail at once
//   without it (needsRuleA); MODE 2 takes either and sets each rule it checks; MODE 5 walks the rule it starts in.
//   1  views (screenshots, tools/smoke_TRIO_1.cfg: one at 50 + 70 n, the automap last); rule A
//   2  the rule: both rules, every set of hung leaves in a fixed choice of frames (I 101, II 102, III 105): which
//      frame's line opens onto which, which are shut; the words, take-down, the swaps (by real presses), the rule's
//      plate (one picture under both rules, no lever on the loft's face), a leaf that starts hung, the refusals, the
//      thief
//   3  one way: I in 101, II in 104, III in 105 (rule A): walked, shot (hitscan, rocket, plasma, an imp's ball, a
//      zombieman's shot), sound, sight
//   4  the company (rule A): the pen's five woken by shots through I (101) to II (104): the ring whole, then broken; a
//      demon that follows the player through a leaf, and whether it comes back
//   5  the walk: the solver's answer by the player's own moves to the level's end, under the rule the level starts
//      in (by default B: 4 door actions); under rule A the trap first (II alone, up to the loft, III shut, off by the squeeze with empty hands)
// Ids: frames 101, 102 (the hall's south wall), 103 (its west wall), 104 (the pen's south wall), 105 (the loft's north
// wall), 190 the brass frame (the night room); 201 RED's far side. The rule's plate's line 661 (660 was the lever's).

class TrioDummy : Actor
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

// Carried into the level that follows the test's end: the test stands down there.
class TrioTestDone : Inventory
{
	Default
	{
		+INVENTORY.UNDROPPABLE +INVENTORY.UNTOSSABLE
	}
}

class TrioTest : EventHandler
{
	const WALKKEY = 0x1900;
	const HOME = 190;
	const RED_FAR = 201;
	const OLD_LEVER = 660;     // the lever's line id until 2026-12-10: no line has it now
	const SIGN = 661;
	const PLATE = "AJTRSB";    // the plate's one picture
	int tic, cur, tt, checks, fails, mode;
	AjarHandler h;
	AjarDoor leaf[4], red;
	Array<Actor> made;
	string summary;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "TRIO"; }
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
	string RegionAt(Vector3 p)
	{
		if (p.x >= -832 && p.x <= -384 && p.y >= 448 && p.y <= 720) return "night";
		if (p.x >= -704 && p.x < 0 && p.y >= 352 && p.y < 448) return "corridor";
		if (p.x >= -64 && p.x <= 1024 && p.y >= -64 && p.y <= 512 && p.z < 100) return "hall";
		if (p.x >= 0 && p.x <= 1024 && p.y > 400 && p.y <= 770 && p.z >= 100) return "loft";
		if (p.x > 1024 && p.x < 1088 && p.y >= 432 && p.y <= 496) return "doorway";
		if (p.x >= 1088 && p.x <= 1472 && p.y >= -64 && p.y <= 512) return "pen";
		return "?";
	}
	string Region(Actor a) { return a ? RegionAt(a.pos) : "gone"; }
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
		return String.Format("%d: %s%d, %s, mid %s", id, d ? "onto " : "", d ? d.GetID(0) : 0, (l.flags & Line.ML_BLOCKING) ? "walled" : "open",
			TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)));
	}
	string Lines() { return Line_(101) .. "; " .. Line_(102) .. "; " .. Line_(103) .. "; " .. Line_(104) .. "; " .. Line_(105); }
	string Spr(Actor a)
	{
		static const string n[] = { "AJ3I", "AJ3J", "AJ3K", "AJD1" };
		for (int i = 0; i < n.Size(); i++) if (a.sprite == Actor.GetSpriteIndex(n[i])) return n[i];
		return "other";
	}
	string DoorS(AjarDoor d)
	{
		if (!d) return "none";
		return String.Format("%s: args %d %d %d %d %d, frame %d, carried %d (hand %d), %s, sprite %s, glow %d, back %s", d.Label(), d.args[0], d.args[1], d.args[2], d.args[3], d.args[4],
			d.frame ? d.frame.args[0] : 0, d.carried, h.carried == d, d.bInvisible ? "hidden" : "shown", Spr(d), d.glowR, d.BackTex());
	}
	bool LinkedTo(int id, int to) { Line l = L(id); Line d = l ? l.getPortalDestination() : null; return d && d.GetID(0) == to && !(l.flags & Line.ML_BLOCKING); }
	bool Walled(int id, string mid) { Line l = L(id); return l && (l.flags & Line.ML_BLOCKING) && !l.getPortalDestination() && TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) ~== mid; }
	bool Said(string w) { return h.said.IndexOf(w) >= 0; }
	string SaidNow() { return "said: " .. h.said; }
	string Rule() { return h.trioRule == AjarTrio.RING ? "A" : "B"; }
	string LowerOf(int id)
	{
		Line l = L(id);
		if (!l || !l.backsector) return "-";
		int s = l.frontsector.CenterFloor() < l.backsector.CenterFloor() ? 0 : 1;
		return TexMan.GetName(l.sidedef[s].GetTexture(Side.bottom));
	}
	// a rule set by the test (nothing in the level sets one): every leaf's link worked out again under it
	void SetRule(int rule) { h.trioRule = rule; AjarTrio.Relink(h); }
	// the loft's face has no lever: no line with the lever's old id, no line along the loft's edge with a special, the
	// lever's class and its pictures and rule A's sign gone
	bool, string NoLever()
	{
		int specials = 0;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.v1.p.y == 512 && l.v2.p.y == 512 && min(l.v1.p.x, l.v2.p.x) >= 0 && max(l.v1.p.x, l.v2.p.x) <= 1024 && l.special) specials++;
		}
		string cn = "AjarTrioLever";
		bool cls = (class<Actor>)(cn) != null;
		bool tex = TexMan.CheckForTexture("AJTRLV0", TexMan.Type_Any).IsValid() || TexMan.CheckForTexture("AJTRLV1", TexMan.Type_Any).IsValid()
			|| TexMan.CheckForTexture("AJTRSA", TexMan.Type_Any).IsValid();
		string why = String.Format("line %d: %s; specials on the loft's edge %d; the lever's class %s; its pictures or AJTRSA %s", OLD_LEVER, L(OLD_LEVER) ? "there" : "none",
			specials, cls ? "there" : "gone", tex ? "there" : "gone");
		return !L(OLD_LEVER) && !specials && !cls && !tex, why;
	}
	string Leaves() { return DoorS(leaf[1]) .. " | " .. DoorS(leaf[2]) .. " | " .. DoorS(leaf[3]); }
	string pressSaid;          // MODE 2: what was said before a press at the loft's face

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
	// where each leaf leans when it hangs nowhere: I and II on the hall's south wall, III on the loft
	void LeanHome(int i)
	{
		if (i == 1) Lean(leaf[1], 256, 40, 90);
		else if (i == 2) Lean(leaf[2], 320, 40, 90);
		else Lean(leaf[3], 416, 688, 270);
	}
	// I, II, III in these frames (0: leaning at home); everything first taken down, then hung in the order I, II, III
	void Arrange(int f1, int f2, int f3)
	{
		for (int i = 1; i <= 3; i++) if (leaf[i].frame || leaf[i].carried) LeanHome(i);
		if (red.frame || red.carried) Lean(red, 640, 684, 270);
		if (f1) Put(leaf[1], f1);
		if (f2) Put(leaf[2], f2);
		if (f3) Put(leaf[3], f3);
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
	static void Freeze(Actor a)
	{
		if (!a) return;
		let si = a.FindInventory("AjarSense");
		if (si) si.Destroy();
		a.target = null;
		a.tics = -1;
		a.vel = (0, 0, 0);
	}
	Array<Actor> penOwn;       // the level's own three imps and two demons
	void ClearOwn() { for (int i = 0; i < penOwn.Size(); i++) if (penOwn[i]) { penOwn[i].ClearCounters(); penOwn[i].Destroy(); } penOwn.Clear(); }

	// --- the tic --------------------------------------------------------------------------------------------------
	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo || mo.FindInventory("TrioTestDone")) return;
		tic++;
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			mode = CVar.GetCVar("ajar_autotest").GetInt();
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (AjarTrio.IsTrio(d) && d.trioIdx >= 1 && d.trioIdx <= 3) leaf[d.trioIdx] = d;
				else if (d.args[1] == 1) red = d;
			}
			let mi = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(mi.Next())) if (a.bIsMonster && a.health > 0) penOwn.Push(a);
			mo.player.cheats |= mode == 4 ? CF_BUDDHA : CF_GODMODE;
			if (mode != 3 && mode != 4) mo.player.cheats |= CF_NOTARGET;
			Info(String.Format("start %s; rule %s; %d monsters; %s; %s", Where(mo), Rule(), penOwn.Size(), Leaves(), DoorS(red)));
			if (mode == 2 || mode == 3 || mode == 5) ClearOwn();
			if ((mode == 1 || mode == 3 || mode == 4) && h.trioRule != AjarTrio.RING)
				Check("needsRuleA", false, "this mode is written for rule A: run it with EXTRA=\"+set ajar_trio_rule 0\"");
		}
		cur = 2;
		if (mode == 1) Views(mo);
		else if (mode == 2) TheRule(mo);
		else if (mode == 3) OneWay(mo);
		else if (mode == 4) Company(mo);
		else if (mode == 5) TheWalk(mo);
		Drive(mo);
	}

	override void WorldUnloaded(WorldEvent e)
	{
		let mo = players[consoleplayer].mo;
		if (!Testing() || !tic || (mo && mo.FindInventory("TrioTestDone"))) return;
		if (mode == 5)
		{
			Check("levelEnds", h.wayOutBuilt && walkStep >= 9, String.Format("at tic %d, rule %s, the walk's step %d, next %s", tic, Rule(), walkStep, e.NextMap));
			Done("walk");
		}
		else if (summary == "") Check("levelEndedEarly", false, String.Format("at tic %d", tic));
		CVar.FindCVar("ajar_autotest").SetInt(0);
		if (mo) mo.GiveInventory("TrioTestDone", 1);
	}

	Array<string> hurtBy;
	override void WorldThingDamaged(WorldEvent e)
	{
		if (!Testing() || !e.Thing || !e.Thing.player) return;
		hurtBy.Push(String.Format("%s@%d", e.DamageSource ? e.DamageSource.GetClassName() : 'none', tic));
	}

	// === MODE=1: views (set up at 10 + 70 n, posed at 20 + 70 n, checked at 45 + 70 n, a screenshot at 50 + 70 n) ====
	const NVIEWS = 14;
	void View(Actor mo, int n, double x, double y, double ang, string what, double pitch = 0)
	{
		if (tic == 20 + 70 * n) { Pose(mo, x, y, ang, pitch); Info(String.Format("view %d: %s; at (%.0f,%.0f) facing %.0f, rule %s", n, what, x, y, ang, Rule())); }
		if (tic == 45 + 70 * n) Check(String.Format("view%d", n), (mo.pos.xy - (x, y)).Length() < 1, Where(mo) .. "; hand " .. (h.carried ? h.carried.Label() : "-"));
	}
	void ViewAt(Actor mo, int n, int id, double k, string what, double turn = 0, double pitch = 0)
	{
		Vector2 p = Off(id, k);
		View(mo, n, p.x, p.y, InAngle(id) + 180 + turn, what, pitch);
	}
	bool Set(int n) { return tic == 10 + 70 * n; }
	void Views(Actor mo)
	{
		if (tic == 2) for (int i = 0; i < penOwn.Size(); i++) Freeze(penOwn[i]);
		View(mo, 0, 512, 160, 90, "the hall from the start");
		View(mo, 1, 512, 40, 90, "the loft from below, III hung in 105 (shut: rule A, II not hung)", -14);
		if (Set(2)) Lean(leaf[3], 448, 40, 90);
		View(mo, 2, 352, 230, 270, "the three leaves leaning: I, II, 102, III (III brought down by the test)");
		if (Set(3)) { Arrange(101, 0, 105); Check("v3IShut", Walled(101, "AJ3LF1") && leaf[1].bInvisible, Lines()); }
		ViewAt(mo, 3, 101, 120, "I hung in 101, shut (rule A: II hangs nowhere): its face on the frame's line");
		if (Set(4)) { Arrange(101, 102, 105); Check("v4AllHung", LinkedTo(101, 102) && LinkedTo(102, 105) && LinkedTo(105, 101), Lines()); }
		ViewAt(mo, 4, 101, 120, "I hung in 101, open onto 102 (the hall again, out of 102)");
		ViewAt(mo, 5, 102, 120, "II in 102: up onto the loft, out of 105");
		if (Set(6)) Arrange(0, 102, 105);
		ViewAt(mo, 6, 105, 140, "on the loft, turned to 105: III shut (rule A, I not hung)");
		if (Set(7)) Arrange(101, 102, 105);
		ViewAt(mo, 7, 105, 140, "on the loft, turned to 105: III open (I hung in 101): the hall out of 101");
		if (Set(8)) { Arrange(102, 101, 105); Check("v8IIn102", LinkedTo(102, 101) && LinkedTo(101, 105), Lines()); }
		View(mo, 8, 150, 170, 315, "I hung in 102 (onto II in 101), II in 101, aslant");
		if (Set(9)) Arrange(101, 104, 105);
		ViewAt(mo, 9, 101, 140, "the pen through I (101) with II in 104: the five from behind");
		View(mo, 10, 512, 330, 90, "the rule's plate on the loft's face (rule B, its one picture; no lever)", -12);
		if (tic == 45 + 70 * 10)
		{
			bool none;
			string why;
			[none, why] = NoLever();
			Check("v10Plate", LowerOf(SIGN) == PLATE && none, LowerOf(SIGN) .. "; " .. why);
		}
		if (Set(11)) Arrange(0, 0, 105);
		View(mo, 11, 120, 640, 270, "the squeeze in the loft's rail, from the loft");
		ViewAt(mo, 12, 104, 200, "frame 104 in the pen, II hanging nowhere, the pen's five");
		View(mo, 13, 900, 400, 30, "the hall's doorway to the pen (the baffle beyond)");
		if (tic == 20 + 70 * NVIEWS) mo.GiveInventory("Allmap", 1);
		View(mo, NVIEWS, 512, 256, 90, "the automap (the cfg opens it)");
		if (tic == 50 + 70 * NVIEWS) Done("views");
	}

	// === MODE=2: the rule ==============================================================================================
	// The frame of the leaf leaf i (1..3) opens onto, under rule (0 A, 1 B), when the set (bit 0 I, 1 II, 2 III) hangs
	// in the frames I 101, II 102, III 105; 0: shut
	int Want(int rule, int set, int i)
	{
		static const int A[] = { 0,0,0, 0,0,0, 0,0,0, 102,0,0, 0,0,0, 0,0,101, 0,105,0, 102,105,101 };
		static const int B[] = { 0,0,0, 0,0,0, 0,0,0, 102,101,0, 0,0,0, 105,0,101, 0,105,102, 102,105,101 };
		return rule ? B[set * 3 + i - 1] : A[set * 3 + i - 1];
	}
	void CheckSet(int rule, int set)
	{
		static const int fr[] = { 0, 101, 102, 105 };
		static const string setName[] = { "none", "I", "II", "I_II", "III", "I_III", "II_III", "all" };
		bool ok = true;
		string why = "";
		for (int i = 1; i <= 3; i++)
		{
			bool hung = set & (1 << (i - 1));
			int f = fr[i];
			if (!hung)
			{
				if (!Walled(f, "AJFRAME") || leaf[i].frame) { ok = false; why = why .. String.Format(" %d not empty;", f); }
				continue;
			}
			int w = Want(rule, set, i);
			bool good = w ? LinkedTo(f, w) && leaf[i].args[0] == w && !leaf[i].bInvisible && !leaf[i].Shut()
				: Walled(f, String.Format("AJ3LF%d", i)) && leaf[i].args[0] == 0 && leaf[i].bInvisible && leaf[i].Shut();
			if (!good) { ok = false; why = why .. String.Format(" leaf %d in %d: want %d;", i, f, w); }
		}
		Check(String.Format("rule%s_%s", rule ? "B" : "A", setName[set]), ok, why .. " " .. Lines());
	}
	void TheRule(Actor mo)
	{
		// a leaf that starts hung: III in 105, shut (rule A, II hangs nowhere)
		if (At())
		{
			Check("startIIIHungShut", leaf[3].frame == F(105) && Walled(105, "AJ3LF3") && leaf[3].args[0] == 0 && leaf[3].bInvisible && leaf[3].args[3] == 0
				&& leaf[3].trioNo == 1 && !leaf[3].nailer, DoorS(leaf[3]) .. "; " .. Line_(105));
			Check("startLeaning", !leaf[1].frame && !leaf[2].frame && !leaf[1].bInvisible && Spr(leaf[1]) == "AJ3I" && Spr(leaf[2]) == "AJ3J" && leaf[1].glowR == AjarTrio.GLOW_R, Leaves());
			Check("startLabels", leaf[1].Label() == "BLACK I" && leaf[2].Label() == "BLACK II" && leaf[3].Label() == "BLACK III" && leaf[2].BackTex() == "AJ3LF2", Leaves());
			bool b = CVar.GetCVar("ajar_trio_rule").GetInt() != 0;
			Check(b ? "startRuleB" : "startRuleA", h.trioRule == (b ? AjarTrio.NEXT : AjarTrio.RING), "rule " .. Rule());
			bool none;
			string why;
			[none, why] = NoLever();
			Check("signOnePicture", LowerOf(SIGN) == PLATE && none, LowerOf(SIGN) .. "; " .. why);
			Array<int> ids;
			h.StrayPool(ids);
			string pool = "";
			for (int i = 0; i < ids.Size(); i++) pool = pool .. String.Format(" %d", ids[i]);
			Check("notInStrayPool", ids.Size() == 1 && ids[0] == RED_FAR, "pool:" .. pool);
		}
		// every set, both rules, by script (Hang / Unhang)
		for (int rule = 0; rule < 2; rule++)
		{
			if (At()) SetRule(rule);
			for (int set = 0; set < 8; set++)
			{
				if (At()) Arrange(set & 1 ? 101 : 0, set & 2 ? 102 : 0, set & 4 ? 105 : 0);
				if (At()) CheckSet(rule, set);
			}
		}
		// the words, the take-down and the swaps by real USE presses, rule A (III hangs in 105 all along: with I and II
		// hung too, the ring is whole)
		if (At()) { SetRule(AjarTrio.RING); Arrange(0, 0, 105); }
		if (At()) { Pose(mo, 256, 100, 270); PressUse(mo); }
		if (At()) Check("wordsTakeIA", h.carried == leaf[1] && h.said == "Leaf I of the BLACK trio. It opens onto leaf II,\nwherever that hangs.", SaidNow());
		if (At()) UseAt(mo, 101);
		if (At()) Check("wordsHungIShutA", leaf[1].frame == F(101) && Walled(101, "AJ3LF1") && h.said == "Leaf I of the BLACK trio. It stays shut\nuntil leaf II hangs in a frame somewhere.", SaidNow() .. "; " .. Lines());
		if (At()) { Pose(mo, 320, 100, 270); PressUse(mo); }
		if (At()) Check("wordsTakeIIA", h.carried == leaf[2] && h.said == "Leaf II of the BLACK trio. It opens onto leaf III,\nwherever that hangs.", SaidNow());
		if (At()) UseAt(mo, 102);
		if (At()) Check("wordsHungIIOpenA", leaf[2].frame == F(102) && LinkedTo(102, 105) && LinkedTo(101, 102) && LinkedTo(105, 101)
			&& h.said == "Leaf II of the BLACK trio. It opens onto leaf III,\nwherever that hangs.", SaidNow() .. "; " .. Lines());
		if (At()) UseAt(mo, 101);
		if (At()) Check("takeDownI", h.carried == leaf[1] && !leaf[1].frame && Walled(101, "AJFRAME") && LinkedTo(102, 105) && h.said == "You unhinge the BLACK I door.", SaidNow() .. "; " .. Lines());
		if (At()) { LeanHome(1); Carry(red); UseAt(mo, 102); }
		if (At()) Check("swapRedForII", red.frame == F(102) && h.carried == leaf[2] && LinkedTo(102, RED_FAR) && LinkedTo(RED_FAR, 102) && Walled(105, "AJ3LF3"),
			SaidNow() .. "; " .. Lines());
		if (At()) UseAt(mo, 102);
		if (At()) Check("swapIIForRed", leaf[2].frame == F(102) && h.carried == red && LinkedTo(102, 105) && Walled(RED_FAR, "AJDR1")
			&& h.said == "You swap the RED door for BLACK II.\nLeaf II of the BLACK trio. It opens onto leaf III,\nwherever that hangs.", SaidNow() .. "; " .. Lines());
		if (At()) { Lean(red, 640, 684, 270); Carry(leaf[1]); UseAt(mo, 102); }
		if (At()) Check("swapIForII", leaf[1].frame == F(102) && h.carried == leaf[2] && Walled(102, "AJ3LF1") && LinkedTo(105, 102)
			&& h.said == "You swap the BLACK II door for BLACK I.\nLeaf I of the BLACK trio. It stays shut\nuntil leaf II hangs in a frame somewhere.", SaidNow() .. "; " .. Lines());
		// the loft's face is plain wall: a real press where the lever was (x 448) and on the plate (x 512) does nothing
		if (At()) { pressSaid = h.said; Pose(mo, 448, 470, 90); PressUse(mo); }
		if (At()) { Check("pressWhereTheLeverWas", h.trioRule == AjarTrio.RING && h.said == pressSaid && Walled(102, "AJ3LF1") && LinkedTo(105, 102), SaidNow() .. "; " .. Lines()); Pose(mo, 512, 470, 90); PressUse(mo); }
		if (At()) Check("pressOnThePlate", h.trioRule == AjarTrio.RING && h.said == pressSaid && LowerOf(SIGN) == PLATE, SaidNow() .. "; " .. LowerOf(SIGN));
		// rule B set by the test, with I in 102 and III in 105 hung, II in the hand: I opens; the plate the same
		if (At()) SetRule(AjarTrio.NEXT);
		if (At()) Check("ruleBSetByTest", h.trioRule == AjarTrio.NEXT && LowerOf(SIGN) == PLATE && LinkedTo(102, 105) && LinkedTo(105, 102), LowerOf(SIGN) .. "; " .. Lines());
		if (At()) UseAt(mo, 101);
		if (At()) Check("wordsHungIIOpenB", leaf[2].frame == F(101) && LinkedTo(101, 105) && LinkedTo(102, 101) && LinkedTo(105, 102)
			&& h.said == "Leaf II of the BLACK trio. It opens onto the next\nleaf of the three that hangs. Now: leaf III.", SaidNow() .. "; " .. Lines());
		if (At()) { Lean(leaf[2], 320, 40); Lean(leaf[1], 256, 40); Pose(mo, 320, 100, 270); PressUse(mo); }
		if (At()) Check("wordsTakeIIB", h.carried == leaf[2] && h.said == "Leaf II of the BLACK trio. It opens onto the next\nleaf of the three that hangs.", SaidNow());
		if (At()) UseAt(mo, 103);
		if (At()) Check("wordsHungIIB", LinkedTo(103, 105) && LinkedTo(105, 103) && h.said == "Leaf II of the BLACK trio. It opens onto the next\nleaf of the three that hangs. Now: leaf III.", SaidNow() .. "; " .. Lines());
		if (At()) LeanHome(3);
		if (At()) Check("aloneShutB", Walled(103, "AJ3LF2") && Walled(105, "AJFRAME") && leaf[2].Shut(), Lines());
		if (At()) { Carry(leaf[3]); UseAt(mo, 102); }
		if (At()) Check("wordsHungIIIB", LinkedTo(102, 103) && LinkedTo(103, 102) && h.said == "Leaf III of the BLACK trio. It opens onto the next\nleaf of the three that hangs. Now: leaf II.", SaidNow() .. "; " .. Lines());
		if (At()) { Carry(leaf[1]); LeanHome(2); UseAt(mo, 101); }
		if (At()) Check("wordsHungIB", h.said == "Leaf I of the BLACK trio. It opens onto the next\nleaf of the three that hangs. Now: leaf III." && LinkedTo(101, 102) && LinkedTo(102, 101), SaidNow() .. "; " .. Lines());
		if (At()) { Carry(leaf[3]); LeanHome(1); UseAt(mo, 102); }
		if (At()) Check("wordsAloneB", h.said == "Leaf III of the BLACK trio. It stays shut\nuntil another leaf of the three hangs somewhere." && Walled(102, "AJ3LF3"), SaidNow() .. "; " .. Lines());
		// rule A set by the test: III alone in 102 stays shut; the plate the same
		if (At()) SetRule(AjarTrio.RING);
		if (At()) Check("ruleASetByTest", h.trioRule == AjarTrio.RING && LowerOf(SIGN) == PLATE && Walled(102, "AJ3LF3"), LowerOf(SIGN) .. "; " .. Lines());
		// the rule set by the test with all three hung and with two: the ring is the same under both; two differ
		if (At()) { Arrange(101, 102, 105); Info("links, all three hung, rule A: " .. Lines()); SetRule(AjarTrio.NEXT); }
		if (At()) { Check("setAllHungB", h.trioRule == AjarTrio.NEXT && LinkedTo(101, 102) && LinkedTo(102, 105) && LinkedTo(105, 101), Lines()); Info("links, all three hung, rule B: " .. Lines()); }
		if (At()) LeanHome(2);
		if (At()) { Check("takeDownIIofThreeB", LinkedTo(101, 105) && LinkedTo(105, 101) && Walled(102, "AJFRAME"), Lines()); Info("links, II down, rule B: " .. Lines()); }
		if (At()) SetRule(AjarTrio.RING);
		if (At()) { Check("setTwoToA", h.trioRule == AjarTrio.RING && Walled(101, "AJ3LF1") && LinkedTo(105, 101), Lines()); Info("links, II down, rule A: " .. Lines()); }
		// the refusals: a thief on the map, a lift on the map
		if (At()) { Arrange(0, 0, 105); let t = Make("AjarThief", -600, 600, 0); if (t) { t.args[1] = 1; Freeze(t); } Carry(leaf[1]); UseAt(mo, 103); }
		if (At()) Check("refusedWithAThief", h.carried == leaf[1] && !leaf[1].frame && Walled(103, "AJFRAME") && h.said == AjarTrio.WILL_NOT, SaidNow());
		if (At()) { ClearMade(); Make("AjarLiftButton", -600, 600); UseAt(mo, 103); }
		if (At()) Check("refusedWithALift", h.carried == leaf[1] && !leaf[1].frame && h.said == AjarTrio.WILL_NOT, SaidNow());
		if (At()) { ClearMade(); UseAt(mo, 103); }
		if (At()) Check("hangsWithNeither", leaf[1].frame == F(103) && !h.carried, SaidNow());
		// brass: the night room's frame takes a leaf as it takes a Pair's leaf (no way out)
		if (At()) { Carry(leaf[2]); UseAt(mo, HOME); }
		if (At()) Check("brassTakesALeafNoWayOut", leaf[2].frame == F(HOME) && !h.wayOutBuilt && LinkedTo(HOME, 105) && LinkedTo(103, HOME), SaidNow() .. "; " .. Line_(HOME));
		// the thief: it takes RED leaning before it, never a leaf, leaning or hung
		if (At())
		{
			Arrange(0, 0, 105);
			Lean(leaf[1], 700, 120, 90);
			Lean(leaf[2], 760, 120, 90);
			Lean(red, 820, 120, 90);
			Put(leaf[1], 102);
			Pose(mo, 512, 300, 270);
			let t = Make("AjarThief", 760, 220, 270);
			if (t) t.args[1] = 1;
		}
		if (Seg(420) && tt == 419)
		{
			Check("thiefLeavesTheLeaves", !leaf[1].carried && leaf[1].frame == F(102) && !leaf[2].carried && !leaf[2].frame, Leaves());
			Info("the control: RED " .. (red.carried ? "taken by the thief" : red.frame ? "hung by the thief" : "left leaning"));
			ClearMade();
		}
		if (At()) Done("rule");
	}

	// === MODE=3: one way =============================================================================================
	TrioDummy dPen, dHall, dLoft;
	Actor shot;
	Vector3 shotLast;
	Actor imp1, imp2, mon;
	int seenAt, inPenAt;
	void Dummies()
	{
		Vector2 p = Off(104, 120), q = Off(101, 120), r = Off(105, 120);
		dPen = TrioDummy(Make("TrioDummy", p.x, p.y, 90));
		dHall = TrioDummy(Make("TrioDummy", q.x, q.y, 270));
		dLoft = TrioDummy(Make("TrioDummy", r.x, r.y, 270));
	}
	void Zero() { dPen.hits = 0; dHall.hits = 0; dLoft.hits = 0; }
	string Hits() { return String.Format("hits: pen (by 104) %d, hall (by 101) %d, loft (by 105) %d", dPen.hits, dHall.hits, dLoft.hits); }
	void Aim(Actor mo, Actor who, int id, double k)
	{
		if (who == mo) { PoseAt(mo, id, k); return; }
		Vector2 p = Off(id, k);
		who.SetOrigin((p, FloorAt(p)), false);
		who.angle = InAngle(id) + 180;
	}
	// a missile of `cls` from `who` straight into frame `id` from k in front; which dummy it hits
	void Fire(Actor mo, string name, Actor who, class<Actor> cls, int id, double k, bool wantPen, bool wantLoft)
	{
		if (At())
		{
			Zero();
			Aim(mo, who, id, k);
			if (who == mo) shot = mo.SpawnPlayerMissile(cls, mo.angle);
			else shot = who.SpawnMissileAngle(cls, who.angle, 0);
		}
		if (Seg(60))
		{
			if (shot) shotLast = shot.pos;
			if (tt == 59) Check(name, (dPen.hits > 0) == wantPen && (dLoft.hits > 0) == wantLoft && dHall.hits == 0,
				Hits() .. String.Format("; last seen (%.0f,%.0f,%.0f), %s", shotLast.x, shotLast.y, shotLast.z, RegionAt(shotLast)));
		}
	}
	void Hitscan(Actor mo, string name, Actor who, int id, double k, bool wantPen, bool wantLoft)
	{
		if (At())
		{
			Zero();
			Aim(mo, who, id, k);
			who.LineAttack(who.angle, 4096, 0, 3, 'Hitscan', "BulletPuff");
		}
		if (Seg(4) && tt == 3) Check(name, (dPen.hits > 0) == wantPen && (dLoft.hits > 0) == wantLoft && dHall.hits == 0, Hits());
	}
	// test scaffolding: the doorway between the hall and the pen shut (its ceiling down to its floor), or open again
	void Doorway(bool shut)
	{
		Sector s = level.PointInSector((1056, 464));
		AjarHatch.Planes(s, 0, shut ? 0 : 128);
	}
	bool Awake(Actor a) { return a && a.target != null; }
	// every sector's sound target cleared: what a check hears is its own shot only
	void Hush() { for (int i = 0; i < level.sectors.Size(); i++) level.sectors[i].SoundTarget = null; }
	string MonS(Actor a) { return a ? String.Format("%s %s, target %s", a.GetClassName(), Where(a), a.target ? a.target.GetClassName() : 'none') : "gone"; }
	void OneWay(Actor mo)
	{
		if (At())
		{
			Arrange(101, 104, 105);
			Check("arranged", LinkedTo(101, 104) && LinkedTo(104, 105) && LinkedTo(105, 101) && h.trioRule == AjarTrio.RING, Lines());
		}
		// walked: in at 101, out of 104; into 104 (from the pen), out of 105 on the loft, not 101; into 105, out of 101
		Walk(mo, "walk101OutOf104", 101, 104);
		Walk(mo, "walk104OutOf105", 104, 105);
		if (At()) Check("walk104NotTo101", Region(mo) == "loft", Where(mo));
		Walk(mo, "walk105OutOf101", 105, 101);
		// out of a shut leaf's frame: I in 101 onto II in 102, II shut (III hangs nowhere); then on, away from 102
		if (At()) Arrange(101, 102, 0);
		Walk(mo, "walk101OutOfShut102", 101, 102);
		if (At()) { mo.angle = InAngle(102); Keys(WALKKEY); }
		if (Seg(20) && tt == 19) { Keys(); Check("awayFromShut102", -Past(102, mo.pos.xy) > 80 && Walled(102, "AJ3LF2"), String.Format("%s; %.1f in front of 102", Where(mo), -Past(102, mo.pos.xy))); }
		if (At()) Arrange(101, 104, 105);
		if (At()) Dummies();
		// the player's hitscan, rocket and plasma: 101 to 104, and 104 to 105 (never 104 to 101)
		Hitscan(mo, "hitscan101To104", mo, 101, 60, true, false);
		Hitscan(mo, "hitscan104To105Not101", mo, 104, 60, false, true);
		Fire(mo, "rocket101To104", mo, "Rocket", 101, 60, true, false);
		Fire(mo, "rocket104To105Not101", mo, "Rocket", 104, 60, false, true);
		Fire(mo, "plasma101To104", mo, "PlasmaBall", 101, 60, true, false);
		Fire(mo, "plasma104To105Not101", mo, "PlasmaBall", 104, 60, false, true);
		// a monster's: an imp's ball, a zombieman's shot, from the pen into 104
		if (At()) { Pose(mo, 512, 300, 90); imp1 = Make("DoomImp", 1400, 300, 270); mon = Make("ZombieMan", 1420, 200, 270); Freeze(imp1); Freeze(mon); }
		Fire(mo, "impBall104To105Not101", imp1, "DoomImpBall", 104, 80, false, true);
		if (At()) { imp1.ClearCounters(); imp1.Destroy(); }
		Hitscan(mo, "zombieShot104To105Not101", mon, 104, 80, false, true);
		if (At()) { ClearMade(); Pose(mo, 512, 300, 90); }
		// sound: the doorway shut; a shot in the hall; in the pen an imp not deaf and one deaf (ambush), their backs to 104
		if (At()) { Doorway(true); Hush(); }
		if (Seg(40) && tt == 39) Info("the doorway shut: its ceiling " .. String.Format("%.0f", level.PointInSector((1056, 464)).CenterCeiling()));
		if (At())
		{
			imp1 = Make("DoomImp", 1250, 330, 90);
			imp2 = Make("DoomImp", 1360, 330, 90);
			imp2.bAmbush = true;
			Pose(mo, 512, 200, 90);
			mo.SoundAlert(mo);
		}
		if (Seg(70) && tt == 69)
		{
			Check("hallShotHeardInPen", Awake(imp1), MonS(imp1));
			Info("a shot in the hall, the deaf imp in the pen: " .. (Awake(imp2) ? "awake" : "asleep") .. "; " .. MonS(imp2));
		}
		// the same with the line of 101 flagged to block sound (a measure only: the game does not set it)
		if (At()) { ClearMade(); Hush(); L(101).flags |= Line.ML_SOUNDBLOCK; imp1 = Make("DoomImp", 1250, 330, 90); Pose(mo, 512, 200, 90); mo.SoundAlert(mo); }
		if (Seg(70) && tt == 69) { Info("a shot in the hall, 101 flagged to block sound, the imp in the pen: " .. (Awake(imp1) ? "awake" : "asleep") .. "; " .. MonS(imp1)); L(101).flags &= ~Line.ML_SOUNDBLOCK; }
		// the control: I taken down (101 walled), the doorway still shut: is the pen out of the hall's hearing?
		if (At()) { ClearMade(); Hush(); LeanHome(1); imp1 = Make("DoomImp", 1250, 330, 90); Pose(mo, 512, 200, 90); mo.SoundAlert(mo); }
		if (Seg(70) && tt == 69) { Check("controlPenDeafWith101Walled", !Awake(imp1), MonS(imp1) .. "; " .. Lines()); Arrange(101, 104, 105); }
		// a shot in the pen, an imp in the hall: with the ring whole (104 onto 105, the loft open to the hall) and with
		// III taken down (104 shut; 101 still onto 104, one way)
		if (At()) { ClearMade(); Hush(); imp1 = Make("DoomImp", 900, 60, 0); Pose(mo, 1304, 200, 270); mo.SoundAlert(mo); }
		if (Seg(70) && tt == 69) Info("a shot in the pen, the ring whole, an imp in the hall: " .. (Awake(imp1) ? "awake" : "asleep") .. "; " .. MonS(imp1));
		if (At()) { ClearMade(); Hush(); Arrange(101, 104, 0); imp1 = Make("DoomImp", 900, 60, 0); Pose(mo, 1304, 200, 270); mo.SoundAlert(mo); }
		if (Seg(70) && tt == 69) Check("penShotNotBackThrough101", !Awake(imp1) && LinkedTo(101, 104) && Walled(104, "AJ3LF2"), MonS(imp1) .. "; " .. Lines());
		if (At()) { ClearMade(); Doorway(false); Arrange(101, 104, 105); Hush(); }
		// sight: a monster in the pen facing 104, the player in the hall before 101: it must not see him
		if (At())
		{
			Vector2 p = Off(104, 110);
			imp1 = Make("DoomImp", p.x, p.y, InAngle(104) + 180);
			PoseAt(mo, 101, 90);
		}
		if (Seg(105) && tt == 104)
		{
			bool seen;
			Vector2 img;
			Line src;
			[seen, img, src] = AjarSight.DoorImage(imp1, mo);
			Check("penMonsterDoesNotSee", !Awake(imp1) && !seen && !imp1.CheckSight(mo) && Region(imp1) == "pen", MonS(imp1));
		}
		// sight: a monster in the hall facing 101, the player in the pen before 104: it sees him; and what it does
		if (At())
		{
			ClearMade();
			Hush();
			Vector2 p = Off(101, 120);
			imp1 = Make("DoomImp", p.x, p.y, InAngle(101) + 180);
			PoseAt(mo, 104, 140);
			seenAt = -1;
			inPenAt = -1;
			hurtBy.Clear();
		}
		if (Seg(350))
		{
			if (seenAt < 0 && Awake(imp1)) seenAt = tt;
			if (inPenAt < 0 && Region(imp1) == "pen") inPenAt = tt;
			if (tt == 349)
			{
				Check("hallMonsterSeesThrough101", seenAt >= 0, String.Format("awake at %d", seenAt));
				Info(String.Format("the hall's imp, the player in the pen: awake at %d, in the pen at %d, the player hurt %d times; %s", seenAt, inPenAt, hurtBy.Size(), MonS(imp1)));
			}
		}
		if (At()) { ClearMade(); Done("oneWay"); }
	}

	// === MODE=4: the company =========================================================================================
	Array<Actor> five;
	int wokeAt[5], loftAt[5], hallAt[5];
	void Spawn5()
	{
		for (int i = 0; i < five.Size(); i++) if (five[i]) { five[i].ClearCounters(); five[i].Destroy(); }
		five.Clear();
		static const double xs[] = { 1200, 1304, 1408, 1252, 1356 };
		static const double ys[] = { 448, 448, 448, 400, 400 };
		for (int i = 0; i < 5; i++)
		{
			Actor a = Actor.Spawn(i < 3 ? "DoomImp" : "Demon", (xs[i], ys[i], 0));
			a.angle = 90;
			a.bAmbush = true;
			five.Push(a);
		}
		for (int i = 0; i < 5; i++) { wokeAt[i] = -1; loftAt[i] = -1; hallAt[i] = -1; }
	}
	// the player shoots each in the back through I (101): aimed at its image through the door
	int ShootFive(Actor mo)
	{
		int hit = 0;
		Line a = L(101), b = L(104);
		for (int i = 0; i < five.Size(); i++)
		{
			Actor m = five[i];
			if (!m) continue;
			int was = m.health;
			Vector2 img = AjarSight.ImageThrough(a, b, m.pos.xy);
			Vector2 d = img - mo.pos.xy;
			double pitch = VectorAngle(d.Length(), mo.player.viewz - (m.pos.z + m.height / 2));
			mo.LineAttack(VectorAngle(d.x, d.y), 8192, pitch, 1, 'Hitscan', "BulletPuff");
			if (m.health < was) hit++;
		}
		return hit;
	}
	void Track(int t)
	{
		for (int i = 0; i < five.Size(); i++)
		{
			Actor m = five[i];
			if (!m || m.health <= 0) continue;
			if (wokeAt[i] < 0 && m.target) wokeAt[i] = t;
			if (loftAt[i] < 0 && Region(m) == "loft") loftAt[i] = t;
			if (hallAt[i] < 0 && Region(m) == "hall") hallAt[i] = t;
		}
	}
	string Report()
	{
		string s = "";
		for (int i = 0; i < five.Size(); i++)
		{
			Actor m = five[i];
			s = s .. String.Format("%s%s: woke %d, loft %d, hall %d, now %s", i ? "; " : "", i < 3 ? "imp" : "demon", wokeAt[i], loftAt[i], hallAt[i], m ? Where(m) : "gone");
		}
		return s;
	}
	int Count(string region) { int n = 0; for (int i = 0; i < five.Size(); i++) if (five[i] && five[i].health > 0 && Region(five[i]) == region) n++; return n; }
	int CameRound() { int n = 0; for (int i = 0; i < 5; i++) if (hallAt[i] >= 0) n++; return n; }
	Actor demon;
	int demonPen, demonBack;
	void Company(Actor mo)
	{
		// the ring whole: I in 101, II in 104, III in 105, rule A
		if (At())
		{
			ClearOwn();
			Arrange(101, 104, 105);
			Spawn5();
			PoseAt(mo, 101, 176);
			hurtBy.Clear();
			Info("the ring whole: " .. Lines());
		}
		if (Seg(4) && tt == 3) Info(String.Format("shot through I: %d of 5 hit", ShootFive(mo)));
		if (Seg(1400))
		{
			Track(tt);
			if (tt == 1399)
			{
				Check("ringWholeTheyWake", wokeAt[0] >= 0 || wokeAt[1] >= 0 || wokeAt[2] >= 0, Report());
				Check("ringWholeTheyComeRound", CameRound() >= 1, String.Format("%d of 5 came out in the hall; ", CameRound()) .. Report());
				Info(String.Format("the ring whole, after 40 s: in the pen %d, on the loft %d, in the hall %d; the player hurt %d times", Count("pen"), Count("loft"), Count("hall"), hurtBy.Size()));
				for (int i = 0; i < hurtBy.Size() && i < 8; i++) Info("hurt by " .. hurtBy[i]);
			}
		}
		// the ring broken: the same, woken through I, then I taken down (III onto I: shut; II onto III still)
		if (At())
		{
			mo.A_SetHealth(100);
			Arrange(101, 104, 105);
			Spawn5();
			PoseAt(mo, 101, 176);
			hurtBy.Clear();
		}
		if (Seg(4) && tt == 3) { Info(String.Format("shot through I: %d of 5 hit", ShootFive(mo))); LeanHome(1); Info("the ring broken: " .. Lines()); }
		if (Seg(1050))
		{
			Track(tt);
			if (tt == 1049)
			{
				Check("ringBrokenNoWay", CameRound() == 0, Report());
				Info(String.Format("the ring broken, after 30 s: in the pen %d, on the loft %d, in the hall %d; the player hurt %d times", Count("pen"), Count("loft"), Count("hall"), hurtBy.Size()));
			}
		}
		// a demon after the player in the hall; he walks in at 101 (out of 104 in the pen); then he is put back in the hall
		// by the doorway (which the demon cannot use): does it come back round the ring (104, 105, the loft, the squeeze is
		// no way for a monster, so only by III)?
		if (At())
		{
			mo.A_SetHealth(100);
			for (int i = 0; i < five.Size(); i++) if (five[i]) { five[i].ClearCounters(); five[i].Destroy(); }
			five.Clear();
			Arrange(101, 104, 105);
			Vector2 p = Off(101, 300);
			demon = Actor.Spawn("Demon", (p.x + 60, p.y, 0));
			demon.angle = 270;
			demon.target = mo;
			demon.SetState(demon.SeeState);
			PoseAt(mo, 101, 60);
			demonPen = -1;
			demonBack = -1;
		}
		if (Seg(20)) { Keys(WALKKEY); if (tt == 19) { Keys(); Info("the player: " .. Where(mo) .. "; the demon: " .. MonS(demon)); } }
		if (Seg(700))
		{
			if (demonPen < 0 && Region(demon) == "pen") demonPen = tt;
			if (tt == 699) Check("demonFollowsThroughI", demonPen >= 0, String.Format("in the pen at %d; ", demonPen) .. MonS(demon));
		}
		if (At()) { Pose(mo, 960, 300, 0); Info("the player back in the hall: " .. Where(mo)); }
		if (Seg(1400))
		{
			if (demonBack < 0 && demon && Region(demon) == "hall") demonBack = tt;
			if (tt == 1399)
			{
				Info(String.Format("the demon comes back to the hall: %s (at %d); ", demonBack >= 0 ? "yes" : "no", demonBack) .. MonS(demon));
				Done("company");
			}
		}
	}

	// === MODE=5: the walk ============================================================================================
	int walkStep;
	void WalkTo2(double x, double y, int n = 300)
	{
		if (At()) WalkTo(x, y);
		if (Seg(n)) { if (!walking) Cut(); }
	}
	void GoFront(int id, int n = 300)
	{
		if (At()) { Vector2 p = Off(id, 40); WalkTo(p.x, p.y); }
		if (Seg(n)) { if (!walking) Cut(); }
	}
	void Turn(Actor mo, double ang) { if (At()) { mo.angle = ang; mo.vel = (0, 0, 0); } }
	void Use(Actor mo) { if (At()) PressUse(mo); }
	void Forward(Actor mo, int n) { if (At()) Keys(WALKKEY); if (Seg(n) && tt == n - 1) { Keys(); mo.vel = (0, 0, 0); } }
	void TheWalk(Actor mo)
	{
		bool ring = h.trioRule == AjarTrio.RING;
		// rule A: the trap first: II alone in 102, up to the loft, III shut, off by the squeeze with empty hands
		if (ring)
		{
			WalkTo2(320, 100); Turn(mo, 270); Use(mo);
			if (At()) Check("trapTakeII", h.carried == leaf[2], SaidNow());
			GoFront(102); Turn(mo, 270); Use(mo);
			if (At()) Check("trapHangII", leaf[2].frame == F(102) && LinkedTo(102, 105) && Walled(105, "AJ3LF3"), SaidNow() .. "; " .. Lines());
			Forward(mo, 30);
			if (At()) Check("trapUpByII", Region(mo) == "loft", Where(mo));
			WalkTo2(512, 640); Turn(mo, 90); Forward(mo, 30);
			if (At()) Check("trapIIIShut", Region(mo) == "loft" && Past(105, mo.pos.xy) < 0, Where(mo) .. "; " .. Line_(105));
			WalkTo2(640, 630); Turn(mo, 90); Use(mo);
			if (At()) Check("trapTakeRed", h.carried == red, SaidNow());
			WalkTo2(120, 580); Turn(mo, 270); Forward(mo, 40);
			if (At()) Check("trapRedNotThroughTheSqueeze", Region(mo) == "loft" && h.carried == red, Where(mo) .. "; " .. SaidNow());
			if (At()) { Lean(red, 640, 684, 270); Info("(the test leans RED back where it was: no frame up here to leave it in)"); }
			WalkTo2(120, 580); Turn(mo, 270); Forward(mo, 40);
			if (At()) Check("trapOffBySqueeze", Region(mo) == "hall" && !h.carried, Where(mo));
			if (At()) { LeanHome(2); Info("(the test takes II down again: the solver's walk from the start)"); Pose(mo, 512, 160, 90); }
		}
		// the solver's answer (tools/trio_solve_check.py): rule A, I in 101, II in 102, up by II, RED, down by III;
		// rule B, I in 101, up by I, RED, down by III. Then RED in the brass frame and into it.
		WalkTo2(256, 100); Turn(mo, 270); Use(mo);
		if (At()) { Check("takeI", h.carried == leaf[1], SaidNow()); walkStep = 1; }
		GoFront(101); Turn(mo, 270); Use(mo);
		if (At()) { Check("hangI101", leaf[1].frame == F(101), SaidNow() .. "; " .. Lines()); walkStep = 2; }
		if (ring)
		{
			WalkTo2(320, 100); Turn(mo, 270); Use(mo);
			if (At()) { Check("takeII", h.carried == leaf[2], SaidNow()); walkStep = 3; }
			GoFront(102); Turn(mo, 270); Use(mo);
			if (At()) { Check("hangII102", leaf[2].frame == F(102) && LinkedTo(102, 105) && LinkedTo(105, 101) && LinkedTo(101, 102), SaidNow() .. "; " .. Lines()); walkStep = 4; }
			Forward(mo, 30);
		}
		else
		{
			if (At()) { Check("hungIOpenB", LinkedTo(101, 105) && LinkedTo(105, 101), Lines()); walkStep = 4; }
			Forward(mo, 30);
		}
		if (At()) { Check(ring ? "upByII" : "upByI", Region(mo) == "loft", Where(mo)); walkStep = 5; }
		WalkTo2(640, 630); Turn(mo, 90); Use(mo);
		if (At()) { Check("takeRed", h.carried == red, SaidNow()); walkStep = 6; }
		WalkTo2(512, 650); Turn(mo, 90); Forward(mo, 30);
		if (At()) { Check("downByIII", Region(mo) == "hall" && h.carried == red && CameOut(mo, 101), Where(mo)); walkStep = 7; }
		WalkTo2(40, 400); WalkTo2(-576, 400, 500); WalkTo2(-576, 576);
		GoFront(HOME);
		if (At()) { walking = false; Keys(); mo.vel = (0, 0, 0); mo.angle = InAngle(HOME) + 180; Check("atTheBrassFrame", Region(mo) == "night" && h.carried == red, Where(mo)); walkStep = 8; }
		Use(mo);
		if (At()) { Check("redHome", red.frame == F(HOME) && h.wayOutBuilt, SaidNow()); walkStep = 9; }
		Forward(mo, 60);
		if (At()) Check("levelDidNotEnd", false, Where(mo));
	}
}
