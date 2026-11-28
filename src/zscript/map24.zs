// MAP24 "Left Hanging" (tools/map_lefthanging.py; PLAN.md, "MAP24 "Left Hanging": the first version, as decided"
// and "... the first playable version"): the level's own script, and its checks (LeftHangingTest, below). Three
// times: THEN is NOW + (0, 8192), BEFORE NOW + (0, 16384). The old door rule is on (then.zs, a door left hanging).
// Frames (NOW / THEN / BEFORE): A the test room 101 / 121 / 141 (BEFORE free in yard A), B the lobby 105 / 125,
// C the hall's bay 102 / 122 / 142, D the strongroom 104 / 124 / 144, E the wet bay 103 / 123 / 143. GREEN's far
// side 203 / 223 / 243 (the sump, the store, the cellar). Causes: 11 the test room's mouth (follows 141), 12 the
// hoist (BEFORE), 13 the valve (THEN). Basins NOW: 2410 the cistern, 2411 the sump, 2412..2415 the outfalls
// before 101, 105, 102, 104, 2417 the outfall before BLUE's far side 202 in the night room.
// The way out, built (PLAN.md, "MAP24: the way out built: BLUE hung fifty years ago"): the night room NOW (way_home
// with the grille) has BLUE's far side 202 and BLUE in its west half, the brass frame 106 (BLUE's alone) in its east
// half; 126 THEN in the sealed store (BLUE's far side 222 there), 146 BEFORE a brass pier in yard A (BLUE's far side
// 242 the trial pit). BLUE hung in 146: old BLUE in 126 and 106, the room open onto itself (ajar.zs, ComeHome).
//
// AjarLeftHanging: what is said. The test room's mouth first shut: "The test room was never built."; open again by
// a change (a colour door hung back BEFORE in 141): "It was found after all." The way out built by BLUE's old self
// in 106: "Fifty years on, the BLUE door hangs in the brass frame. ..."; undone again: "The brass frame is empty
// again. ..."

class AjarLeftHanging : EventHandler
{
	const MOUTH = 11;
	bool saidGone, saidFound, built;

	static bool Here() { return level.mapname ~== "MAP24"; }

	void Say(string s)
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) h.Say(s);
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info said at t=%d: %s", level.maptime, s);
	}

	override void WorldTick()
	{
		if (!Here()) return;
		let th = AjarThenHandler.Get();
		if (!th || !th.ready) return;
		let c = th.FindCause(MOUTH);
		if (!c) return;
		if (!saidGone && c.setting == 0) { saidGone = true; Say("The test room was never built."); }
		if (saidGone && !saidFound && AjarThenHandler.CauseDue(MOUTH * 16 + 1)) { saidFound = true; Say("It was found after all."); }
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h && h.wayOutBuilt != built)
		{
			built = h.wayOutBuilt;
			Say(built ? "Fifty years on, the BLUE door hangs in the brass frame.\nThe night room has opened onto itself."
				: "The brass frame is empty again.\nThe BLUE door was never left hanging.");
		}
	}
}

// The checks: MAP=MAP24 MODE=n tools/smoke.sh.
//   1 the way through (tools/puzzle24.py's shortest, 14 door actions), to the way out: door actions by USE, the
//     frames walked through, the landing and the stair walked, the swim to the ledge; BLUE from the night room
//     carried back to yard A and hung in 146; the night room walked into through the grille's gap, out by old BLUE
//     in 106; ordinary company removed (the ambushes are seen to come: ajar.zs takes each away as it comes)
//   2 the level's rules, posed: the old GREEN from the first tic; rusted; the mouth following 141 (waiting for the
//     player); the swaps at 122 and 123; the old door's refusals; the sump filling through old GREEN in 103 and
//     draining through old GREEN in the lobby's outfall room; key 2 not reachable dry; the hoist and the levers;
//     the megasphere by the ten-year door in 144; the way out built: the grille, the brass frames that take BLUE
//     only, BLUE in 146 (old BLUE in 126 and 106, the mouths an exit) and taken down again (the room shut), old
//     BLUE in 103 (the cistern runs out into the night room's grate)
//   3 views (tools/smoke_MAP24_3.cfg: a shot at 70 n)
//   5 the tour of the look board (tools/look24.py; tools/board24_shots.sh, whose header numbers the shots)
class LeftHangingTest : EventHandler
{
	const OFF = 8192;
	const WALKKEY = 0x1900;
	const RUNKEY = 0x3200;
	const SIDERUNKEY = 0x2800;     // strafing at a run (sidemove, right)
	const MOUTH = 11; const HOIST = 12; const VALVE = 13;
	const CISTERN = 2410; const SUMP = 2411; const OUT_E = 2416;     // OUT_E: the pump bay THEN, an outfall
	const OUT_N = 2417;            // the night room's grate before BLUE's far side 202 (NOW), an outfall
	const HOME_MOUTH = 590;        // the night room's two mouths (ajarmap.way_home)
	const BOTTOM = -128;
	// the hoist (map_lefthanging.py; since 2026-11-28 the landing rises in steps): the stair's top, the deck down and
	// up, the gallery
	const STAIRTOP_Z = 80; const DECK_DOWN = 16; const DECK_UP = 104; const GALLERY_Z = 128;
	int tic, cur, tt;
	int checks, fails, cleared;
	AjarHandler h;
	AjarThenHandler th;
	AjarDoor clocked, shadow, ten, tenShadow, green, blue;
	// --- bones as steps (kennel.zs, AjarKennel; on here since "The two laws in MAP21, MAP22 and MAP24"): a HellKnight
	// killed THEN by script, and its bones NOW a step, solid
	Actor bigOne;
	AjarKennelStep StepAt(Vector2 p)
	{
		let it = ThinkerIterator.Create("AjarKennelStep");
		AjarKennelStep s;
		while (s = AjarKennelStep(it.Next())) if ((s.pos.xy - p).Length() < 2) return s;
		return null;
	}
	string StepInfo(AjarKennelStep s)
	{
		if (!s) return "no step";
		string who = s.bones && s.bones.who ? "" .. s.bones.who.GetClassName() : "nothing";
		return String.Format("step at (%.0f,%.0f,%.0f), radius %.0f, height %.0f, solid %d, the bones of a %s", s.pos.x, s.pos.y, s.pos.z, s.radius, s.height, s.bSolid, who);
	}
	bool IsKnightsStep(AjarKennelStep s) { return s && s.bSolid && abs(s.height - 24) < 0.01 && abs(s.radius - 24) < 0.01 && s.bones && s.bones.who == bigOne; }
	// a HellKnight THEN at x, y + OFF (x, y NOW's), killed at once
	void KillThen(double x, double y)
	{
		Vector2 p = (x, y + OFF);
		bigOne = Actor.Spawn("HellKnight", (p, level.PointInSector(p).floorplane.ZatPoint(p)));
		if (bigOne) bigOne.DamageMobj(null, null, bigOne.health + 1000, 'None');
	}
	// its body THEN and its bones NOW gone again (the step goes with its bones)
	void ClearBones()
	{
		Array<Actor> gone;
		let it = ThinkerIterator.Create("AjarThenCorpse");
		AjarThenCorpse c;
		while (c = AjarThenCorpse(it.Next())) if (c.who == bigOne) gone.Push(c);
		for (int i = 0; i < gone.Size(); i++) gone[i].Destroy();
		if (bigOne) { bigOne.ClearCounters(); bigOne.Destroy(); }
	}

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "MAP24"; }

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

	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0, double z = -1e9)
	{
		mo.SetOrigin((x, y, z > -1e8 ? z : FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		walking = false;
		Keys();
	}
	int TimeOf(Actor a) { return th.when.TimeOf(a.pos.xy); }
	static const string timeNames[] = { "NOW", "THEN", "BEFORE" };
	string Where(Actor mo) { return String.Format("(%.1f,%.1f,%.1f) angle %.1f %s", mo.pos.x, mo.pos.y - TimeOf(mo) * OFF, mo.pos.z, mo.angle, timeNames[TimeOf(mo)]); }
	bool Facing(Actor mo, double ang) { return abs(Actor.DeltaAngle(mo.angle, ang)) < 1; }
	AjarFrame F(int id) { return h.FindFrame(id); }
	double FZ(double x, double y) { Sector s = level.PointInSector((x, y)); return s.floorplane.ZatPoint(s.centerspot); }
	double CZ(double x, double y) { Sector s = level.PointInSector((x, y)); return s.ceilingplane.ZatPoint(s.centerspot); }
	AjarThenCause Cause(int tid) { return th.FindCause(tid); }
	AjarBasin Basin(int tag) { return th.wh ? th.wh.BasinOfTag(tag) : null; }
	bool Said(string part) { return h.said.IndexOf(part) >= 0; }
	string Carried() { return h.carried ? h.carried.Label() : "-"; }
	bool Open(int id) { Line l = h.FindLine(id); return l && !(l.flags & Line.ML_BLOCKING); }
	bool Has(Actor mo, int k) { return mo.FindInventory(String.Format("AjarKey%d", k)) != null; }
	bool InBox(Actor a, int t, double x1, double y1, double x2, double y2)
	{
		double y = a.pos.y - t * OFF;
		return TimeOf(a) == t && a.pos.x > x1 && a.pos.x < x2 && y > y1 && y < y2;
	}
	bool InSump(Actor a) { return InBox(a, 0, 1024, 448, 1600, 1024); }
	bool InStrong(Actor a, int t) { return InBox(a, t, 1536, -512, 2048, -16); }
	bool InHallOrLobby(Actor a, int t) { return InBox(a, t, 0, 0, 2048, 512); }
	string MouthInfo() { return String.Format("mouth: cause %d; ceiling NOW %.0f THEN %.0f", Cause(MOUTH).setting, CZ(320, 520), CZ(320, OFF + 520)); }
	string Water()
	{
		let c = Basin(CISTERN), s = Basin(SUMP);
		return String.Format("cistern %.2f, sump %.2f (valve %d)", c ? c.w : -999, s ? s.w : -999, Cause(VALVE).setting);
	}
	string DoorsSaid()
	{
		string s = "";
		for (int i = 0; i < 6; i++)
		{
			AjarDoor d = i == 0 ? clocked : i == 1 ? shadow : i == 2 ? ten : i == 3 ? tenShadow : i == 4 ? green : blue;
			s = s .. String.Format("%s%s in %d; ", d.Label(), d.IsShadow() ? "(shadow)" : "", d.frame ? d.frame.args[0] : 0);
		}
		return s .. "carried " .. Carried() .. "; " .. Olds() .. "; said: " .. h.said;
	}
	// the old door in frame id: GREEN's, so many years old, open onto its far side `far` at that time
	bool OldOf(int id, int years, int far) { return OldOfDoor(green, id, years, far); }
	bool OldOfDoor(AjarDoor of, int id, int years, int far)
	{
		AjarFrame f = F(id);
		AjarDoor o = f ? f.door : null;
		if (!o || !o.IsOld() || o.oldOf != of || o.oldYears != years || o.args[0] != far || !Open(far) || !Open(id)) return false;
		string spr = String.Format("%s%d", years > 10 ? "AJQ" : "AJO", of.Colour());
		return o.sprite == Actor.GetSpriteIndex(spr) && !o.bInvisible;
	}
	// the night room's mouths: both an exit to walk into (ComeHome), or as built (the frame's mouth the frame's use
	// line, the far side's plain)
	bool MouthsExit()
	{
		let it = level.CreateLineIdIterator(HOME_MOUTH);
		int i, n = 0;
		while ((i = it.Next()) >= 0) { Line l = level.lines[i]; if (l.special != 243 || !(l.activation & SPAC_Cross)) return false; n++; }
		return n == 2;
	}
	bool MouthsShut()
	{
		let it = level.CreateLineIdIterator(HOME_MOUTH);
		int i, n = 0;
		while ((i = it.Next()) >= 0)
		{
			Line l = level.lines[i];
			bool frame = l.v1.p.x > 600;
			if (frame ? l.special != 130 || l.args[0] != 106 || !(l.activation & SPAC_Use) : l.special != 0) return false;
			n++;
		}
		return n == 2;
	}
	string Mouths()
	{
		string s = "mouths:";
		let it = level.CreateLineIdIterator(HOME_MOUTH);
		int i;
		while ((i = it.Next()) >= 0) { Line l = level.lines[i]; s = s .. String.Format(" x %.0f special %d args[0] %d activation %d;", l.v1.p.x, l.special, l.args[0], l.activation); }
		return s .. String.Format(" wayOutBuilt %d", h.wayOutBuilt);
	}
	bool BlueLeans() { return !blue.frame && !blue.carried && !blue.bInvisible && (blue.pos.xy - blue.SpawnPoint.xy).Length() < 1; }
	bool InNightW(Actor a) { return InBox(a, 0, 368, 992, 528, 1248); }
	bool InNightE(Actor a) { return InBox(a, 0, 528, 992, 688, 1248); }
	int OldCount()
	{
		int n = 0;
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next())) if (d.IsOld()) n++;
		return n;
	}
	string Olds()
	{
		string s = "old:";
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next()))
			if (d.IsOld()) s = s .. String.Format(" %s in %d (%d years, onto %d)", d.Label(), d.frame ? d.frame.args[0] : 0, d.oldYears, d.args[0]);
		return s;
	}
	// ambushers still to come, of cause g (63: and args[4] arg)
	int ToCome(int g, int arg = -1)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		Actor a;
		while (a = Actor(it.Next())) if (a.args[0] == g && (arg < 0 || a.args[4] == arg)) n++;
		return n;
	}
	// the notice over 121: the plain level's (gfx_lefthanging), or a look's (tools/look24.py hangs it first: its
	// first picture THEN, AJ4<look>P00T)
	bool IsNotice(string n) { n = n.MakeUpper(); return n == "AJLHN0" || (n.Left(3) == "AJ4" && n.Mid(4) == "P00T"); }
	// the upper texture of the line a-b (either side)
	string UpperAt(double x1, double y1, double x2, double y2)
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			bool here = (l.v1.p == (x1, y1) && l.v2.p == (x2, y2)) || (l.v1.p == (x2, y2) && l.v2.p == (x1, y1));
			if (!here) continue;
			for (int k = 0; k < 2; k++)
			{
				if (!l.sidedef[k]) continue;
				string n = TexMan.GetName(l.sidedef[k].GetTexture(Side.top));
				if (n != "" && n != "-") return n;
			}
		}
		return "-";
	}

	// --- the player's controls, as beforetest.zs ------------------------------------------------------------------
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
	// 60 in front of a frame's mouth, facing it: walk 24 tics through it
	void Through(Actor mo, double x, double y, double ang) { Pose(mo, x, y, ang); Keys(WALKKEY); }
	void Use(Actor mo, double x, double y, double ang) { h.said = ""; Pose(mo, x, y, ang); PressUse(mo); }
	// by script: a door out of its frame into the hands, or into a frame (its other leaf with it)
	void ScriptUnhang(AjarDoor d) { if (d.frame) h.carried = h.Unhang(d.frame); }
	void ScriptHang(AjarDoor d, int id)
	{
		ScriptUnhang(d);
		if (h.carried == d) h.carried = null;
		h.Hang(d, F(id));
	}
	void PutBack(AjarDoor d)
	{
		if (d.frame) ScriptUnhang(d);
		d.carried = false;
		d.SetOrigin(d.SpawnPoint, false);
		d.Show();
		if (h.carried == d) h.carried = null;
	}
	void InHand(AjarDoor d)
	{
		if (h.carried && h.carried != d) PutBack(h.carried);
		if (d.frame) ScriptUnhang(d);
		d.carried = true;
		d.Hide();
		h.carried = d;
	}
	void Set(int tid, int s) { let c = Cause(tid); th.SetCause(c, s, null); th.Snap(c); }
	void ClearOrdinary()
	{
		Array<Actor> l;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && !(a is "PlayerPawn") && a.health > 0) l.Push(a);
		for (int i = 0; i < l.Size(); i++) { l[i].ClearCounters(); l[i].Destroy(); cleared++; }
	}

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		th = AjarThenHandler.Get();
		if (!th || !th.ready) return;
		tic++;
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.args[1] == AjarDoor.CLOCKED) { if (d.IsShadow()) shadow = d; else clocked = d; }
				else if (d.args[1] == AjarDoor.TENYEAR) { if (d.IsShadow()) tenShadow = d; else ten = d; }
				else if (d.args[1] == 3) green = d;
				else if (d.args[1] == 2) blue = d;
			}
			mo.player.cheats |= CF_GODMODE;
			if (mode != 3) mo.player.cheats |= CF_NOTARGET;
			Info(String.Format("times %d, old doors %d; causes %d, cause sectors %d; clocked %d shadow %d ten-year %d shadow %d green %d; basins %d %d",
				th.when.Times(), th.when.OldDoors(), th.causes.Size(), th.secIdx.Size(),
				clocked != null, shadow != null, ten != null, tenShadow != null, green != null, Basin(CISTERN) != null, Basin(SUMP) != null));
			Info(String.Format("blue %d, the night room's outfall %d", blue != null, Basin(OUT_N) != null));
		}
		if (mode == 5 || (mode != 3 ? tic % 35 == 1 : tic == 1)) ClearOrdinary();     // (the views: the places, not their company)
		cur = 2;
		if (mode == 1) Way(mo);
		else if (mode == 2) Rules(mo);
		else if (mode == 3) Views(mo);
		else if (mode == 5) { Tour(mo); return; }
		Drive(mo);
	}
	void Done() { Console.Printf("AJARTEST leftHangingDone=1 checks=%d failed=%d", checks, fails); }

	// === MODE=1: the way through =====================================================================================
	int fullAt, key1At, key2At;
	void Way(Actor mo)
	{
		let sump = Basin(SUMP), cistern = Basin(CISTERN);
		if (At())
		{
			Check("threeTimesOldDoors", th.when.Times() == 3 && th.when.OldDoors() && TimeOf(mo) == AjarThen.T_NOW, Where(mo));
			Check("doorsAtTheStart", green.frame == F(141) && ten.frame == F(122) && tenShadow.frame == F(142) && !clocked.frame && OldOf(121, 10, 223) && OldOf(101, 50, 203), DoorsSaid());
			Check("mouthOpenAtTheStart", Cause(MOUTH).setting == 1 && CZ(320, 520) == 128 && CZ(320, OFF + 520) == 128, MouthInfo());
			Check("dryAtTheStart", sump && cistern && !sump.Wet() && !cistern.Wet(), Water());
		}
		// 1, 2: the clocked door taken in the lobby and hung in 105; through into THEN
		if (At()) { Pose(mo, 100, 170, 270); clocked.Used(mo); }
		if (At()) Check("tookTheClockedDoor", h.carried == clocked, DoorsSaid());
		if (At()) Use(mo, 42, 256, 180);
		if (At()) Check("clockedIn105", clocked.frame == F(105) && shadow.frame == F(125), DoorsSaid());
		if (At()) Through(mo, 60, 256, 180);
		if (Seg(24) && tt == 23) { Keys(); Check("intoTheLobbyThen", InHallOrLobby(mo, 1) && Facing(mo, 0), Where(mo)); }
		if (At()) Check("theNoticeOverOldGreen", IsNotice(UpperAt(288, OFF + 912, 352, OFF + 912)) && OldOf(121, 10, 223), UpperAt(288, OFF + 912, 352, OFF + 912));
		// through the ten-year door on its rig into yard A
		if (At()) Through(mo, 832, OFF + 516, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("intoYardA", InBox(mo, 2, -192, -384, 1024, 1216), Where(mo)); }
		// 3: GREEN out of 141: the test room is gone, THEN and NOW
		if (At()) Use(mo, 320, 2 * OFF + 870, 90);
		if (At()) Check("tookGreen", h.carried == green && OldCount() == 0 && Cause(MOUTH).setting == 0, DoorsSaid());
		if (Seg(100) && tt == 99) Check("testRoomGone", CZ(320, 520) == 0 && CZ(320, OFF + 520) == 0 && Said("The test room was never built."), MouthInfo());
		if (At()) Through(mo, 832, 2 * OFF + 516, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("backIntoTheHallThen", InHallOrLobby(mo, 1) || InBox(mo, 1, 704, 384, 960, 576), Where(mo)); }
		// 4, 5, 6: GREEN swapped into 122 for the ten-year door, that hung in 123, GREEN fetched from 122
		if (At()) Use(mo, 832, OFF + 534, 90);
		if (At()) Check("swapGreenFor122", green.frame == F(122) && h.carried == ten && OldOf(102, 40, 203), DoorsSaid());
		if (At()) Use(mo, 1792, OFF + 726, 90);
		if (At()) Check("tenYearIn123", ten.frame == F(123) && tenShadow.frame == F(143), DoorsSaid());
		if (At()) Use(mo, 832, OFF + 534, 90);
		if (At()) Check("greenFrom122", h.carried == green && !F(122).door && OldCount() == 0, DoorsSaid());
		if (At()) Through(mo, 1792, OFF + 708, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("intoYardB", InBox(mo, 2, 1600, -704, 2624, 1216) && abs(mo.pos.z) < 1, Where(mo)); }
		// 7: GREEN in 144: old GREEN in 124 and 104
		if (At()) Use(mo, 1792, 2 * OFF - 470, 270);
		if (At()) Check("greenIn144", green.frame == F(144) && OldOf(124, 10, 223) && OldOf(104, 50, 203) && !h.carried, DoorsSaid());
		if (At()) Through(mo, 1792, 2 * OFF + 708, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("backIntoThePumpBayThen", InBox(mo, 1, 1664, 384, 1920, 768) && abs(mo.pos.z + 120) < 1, Where(mo)); }
		if (At()) Through(mo, 60, OFF + 256, 180);
		if (Seg(24) && tt == 23) { Keys(); Check("intoTheLobbyNow", InHallOrLobby(mo, 0), Where(mo)); }
		// NOW: down the sump's stair, through GREEN's far side and old GREEN in 104 into the strongroom: key 1
		if (At()) { Pose(mo, 1056, 420, 90); WalkTo(1056, 760); }
		if (Seg(70) && tt == 69) Check("downTheSumpsStair", InSump(mo) && abs(mo.pos.z - BOTTOM) < 1, Where(mo));
		if (At()) Through(mo, 1184, 964, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("intoTheStrongroomNow", InStrong(mo, 0) && Facing(mo, 90), Where(mo)); WalkTo(1792, -300); }
		if (Seg(50) && tt == 49) { Check("key1", Has(mo, 1), Where(mo)); key1At = tic; }
		if (At()) Through(mo, 1792, -452, 270);
		if (Seg(24) && tt == 23) { Keys(); Check("backIntoTheSump", InSump(mo) && abs(mo.pos.z - BOTTOM) < 1 && Facing(mo, 270), Where(mo)); }
		// 8: back to yard B (the clocked door in 105), the hoist's lever, GREEN taken from 144
		if (At()) Through(mo, 60, 256, 180);
		if (Seg(24) && tt == 23) Keys();
		if (At()) Through(mo, 1792, OFF + 708, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("intoYardBAgain", InBox(mo, 2, 1600, -704, 2624, 1216), Where(mo)); }
		if (At()) Use(mo, 2054, 2 * OFF + 448, 0);
		if (Seg(90) && tt == 89) Check("hoistUp", Cause(HOIST).setting == 1 && FZ(2240, 448) == DECK_UP && FZ(2240, OFF + 448) == DECK_UP && FZ(2240, 2 * OFF + 448) == DECK_UP,
			String.Format("%.0f %.0f %.0f", FZ(2240, 448), FZ(2240, OFF + 448), FZ(2240, 2 * OFF + 448)));
		if (At()) Check("ambushAtKey1", ToCome(1) == 0, String.Format("%d to come, %d tics after key 1", ToCome(1), tic - key1At));
		if (At()) Use(mo, 1792, 2 * OFF - 470, 270);
		if (At()) Check("greenFrom144", h.carried == green && OldCount() == 0, DoorsSaid());
		if (At()) Through(mo, 1792, 2 * OFF + 708, 90);
		if (Seg(24) && tt == 23) Keys();
		// THEN: across the landing to the gallery, the valve
		if (At()) { Pose(mo, 2112, OFF + 448, 0); WalkTo(2400, OFF + 448); }
		if (Seg(80) && tt == 79) Check("acrossTheLandingThen", InBox(mo, 1, 2304, 384, 2560, 704) && abs(mo.pos.z - 128) < 1, Where(mo));
		if (At()) Use(mo, 2530, OFF + 608, 0);
		if (At()) { Check("valveOpen", Cause(VALVE).setting == 1, Water()); fullAt = -1; }
		// 9: GREEN swapped into 123 for the ten-year door: old GREEN NOW in 103, in the full cistern; the sump fills
		if (At()) Use(mo, 1792, OFF + 726, 90);
		if (At()) Check("swapGreenFor123", green.frame == F(123) && h.carried == ten && OldOf(103, 40, 203), DoorsSaid());
		if (At()) Through(mo, 60, OFF + 256, 180);
		if (Seg(24) && tt == 23) { Keys(); Check("intoTheLobbyNowWithTheTenYearDoor", InHallOrLobby(mo, 0) && h.carried == ten, Where(mo)); Pose(mo, 1184, 420, 90); }
		if (Seg(1050))
		{
			if (fullAt < 0 && sump.w >= BOTTOM + 95.5) fullAt = tt;
			if (tt % 140 == 0) Info(String.Format("t+%d %s", tt, Water()));
			if (tt == 1049) Check("sumpFull", abs(cistern.w - (-120 + 96)) < 0.01 && abs(sump.w - (BOTTOM + 96)) < 0.6,
				String.Format("full in %d tics; %s", fullAt, Water()));
		}
		// the swim: from the water before the ledge, the walk and jump keys
		if (At()) Pose(mo, 1400, 944, 0, 0, sump.w - 40);
		if (Seg(105)) Keys(WALKKEY, BT_JUMP);
		if (At()) { Keys(); Check("swamOntoTheLedge", mo.pos.x > 1440 && abs(mo.pos.z - (BOTTOM + 112)) < 1, Where(mo)); WalkTo(1500, 950); }
		if (Seg(40) && tt == 39) { Check("key2", Has(mo, 2), Where(mo)); key2At = tic; }
		if (Seg(200) && tt == 199) Check("ambushAtKey2", ToCome(2) == 0, String.Format("%d to come", ToCome(2)));
		// 10, 11: the ten-year door back in 122, GREEN taken from 123: the sump keeps its water
		if (At()) Through(mo, 60, 256, 180);
		if (Seg(24) && tt == 23) Keys();
		if (At()) Use(mo, 832, OFF + 534, 90);
		if (At()) Check("tenYearBackIn122", ten.frame == F(122) && tenShadow.frame == F(142) && !h.carried, DoorsSaid());
		if (At()) Use(mo, 1792, OFF + 726, 90);
		if (Seg(70) && tt == 69) Check("greenFrom123TheSumpStaysFull", h.carried == green && OldCount() == 0 && abs(sump.w - (BOTTOM + 96)) < 0.6, DoorsSaid() .. "; " .. Water());
		// 12: through the ten-year door to yard A, GREEN back in 141: the test room is found
		if (At()) Through(mo, 832, OFF + 516, 90);
		if (Seg(24) && tt == 23) Keys();
		if (At()) Use(mo, 320, 2 * OFF + 870, 90);
		if (At()) Check("greenBackIn141", green.frame == F(141) && OldOf(121, 10, 223) && OldOf(101, 50, 203) && Cause(MOUTH).setting == 1, DoorsSaid());
		if (At()) Through(mo, 832, 2 * OFF + 516, 90);
		if (Seg(24) && tt == 23) Keys();
		if (At()) Through(mo, 60, OFF + 256, 180);
		if (Seg(24) && tt == 23) { Keys(); Pose(mo, 320, 300, 90); }
		if (Seg(250) && tt == 249)
		{
			Check("testRoomFound", CZ(320, 520) == 128 && CZ(320, OFF + 520) == 128 && Said("It was found after all."), MouthInfo());
			Check("lastFightCame", ToCome(63, MOUTH * 16 + 1) == 0, String.Format("%d to come", ToCome(63, MOUTH * 16 + 1)));
			Check("sumpDrainsThroughOldGreenIn101", sump.w < BOTTOM + 90, Water());
		}
		// the test room, the brass door (keys 1 and 2), the night room: not yet opened onto itself
		if (At()) WalkTo(320, 800);
		if (Seg(90) && tt == 89) Check("intoTheTestRoom", InBox(mo, 0, 128, 528, 512, 912), Where(mo));
		if (At()) Use(mo, 464, 870, 90);
		if (Seg(40) && tt == 39) Check("brassDoorOpens", CZ(464, 920) > 64, String.Format("ceiling %.0f", CZ(464, 920)));
		if (At()) WalkTo(464, 1120);
		if (Seg(60) && tt == 59)
			Check("inTheNightRoomUnbuilt", InNightW(mo) && BlueLeans() && !F(106).door && !h.wayOutBuilt && MouthsShut(), Where(mo) .. "; " .. Mouths());
		// 13: BLUE picked up in the west half
		if (At()) { Pose(mo, 464, 1150, 90); blue.Used(mo); }
		if (At()) Check("tookBlue", h.carried == blue, DoorsSaid());
		// back out through the brass door: into the passage, where the door shuts behind (150 octics, about 19 seconds),
		// and opened from inside by USE with BLUE in hand (2026-11-28: Vadim was locked in here), the test room, the lobby
		if (At()) Pose(mo, 464, 960, 270);                  // (put, not walked: a walk's glide carried him out through the door)
		if (Seg(700) && tt == 699) Check("brassDoorShutBehind", CZ(464, 920) == 0 && InBox(mo, 0, 432, 928, 496, 992), String.Format("ceiling %.0f; %s", CZ(464, 920), Where(mo)));
		if (At()) Use(mo, 464, 960, 270);
		if (Seg(40) && tt == 39) Check("brassDoorOpensFromInside", CZ(464, 920) > 64 && h.carried == blue, String.Format("ceiling %.0f", CZ(464, 920)));
		if (At()) WalkTo(464, 860);
		if (Seg(60) && tt == 59) { Check("backInTheTestRoomWithBlue", InBox(mo, 0, 128, 528, 512, 912) && h.carried == blue, Where(mo)); WalkTo(320, 860); }
		if (Seg(40) && tt == 39) WalkTo(320, 300);
		if (Seg(90) && tt == 89) Check("outIntoTheLobbyWithBlue", InHallOrLobby(mo, 0) && h.carried == blue, Where(mo));
		// THEN through the clocked door in 105 (a handful comes into the hall, BLUE first come through), yard A
		if (At()) Through(mo, 60, 256, 180);
		if (Seg(24) && tt == 23) { Keys(); Check("intoTheLobbyThenWithBlue", InHallOrLobby(mo, 1) && h.carried == blue, Where(mo)); WalkTo(760, OFF + 300); }
		if (Seg(120) && tt == 119) { walking = false; Keys(); }
		if (At()) Through(mo, 832, OFF + 516, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("intoYardAWithBlue", InBox(mo, 2, -192, -384, 1024, 1216) && h.carried == blue, Where(mo)); }
		// 14: BLUE hung BEFORE in the brass pier 146: old BLUE in 126 (ten years) and 106 (fifty), the room open
		if (At()) Use(mo, 646, 2 * OFF + 1120, 0);
		if (At()) Check("blueIn146", blue.frame == F(146) && !h.carried && OldOfDoor(blue, 126, 10, 222) && OldOfDoor(blue, 106, 50, 202) && h.wayOutBuilt && MouthsExit(),
			DoorsSaid() .. "; " .. Mouths());
		if (Seg(10) && tt == 9) Check("saidOpenedOntoItself", Said("The night room has opened onto itself."), h.said);
		if (At()) Through(mo, 832, 2 * OFF + 516, 90);
		if (Seg(24) && tt == 23) Keys();
		if (At()) Check("ambushAtBlue", ToCome(12) == 0, String.Format("%d to come", ToCome(12)));
		if (At()) Through(mo, 60, OFF + 256, 180);
		if (Seg(24) && tt == 23) { Keys(); Pose(mo, 320, 300, 90); WalkTo(320, 800); }
		// the test room, the brass door, the night room: through the grille's gap with empty hands, out by old BLUE
		if (Seg(90) && tt == 89) Check("intoTheTestRoomAgain", InBox(mo, 0, 128, 528, 512, 912), Where(mo));
		if (At()) Use(mo, 464, 870, 90);
		if (Seg(40) && tt == 39) WalkTo(464, 1040);
		if (Seg(60) && tt == 59) { Check("inTheNightRoomBuilt", InNightW(mo) && !h.carried && h.wayOutBuilt, Where(mo)); WalkTo(580, 1032); }
		if (Seg(50) && tt == 49)
		{
			Check("throughTheGrillesGap", InNightE(mo), Where(mo));
			Info(String.Format("ordinary company cleared %d; %s", cleared, Water()));
			Done();
			WalkTo(620, 1120);
		}
		if (Seg(30) && tt == 29) WalkTo(760, 1120);         // into old BLUE in 106: the mouth ends the level
	}

	// === MODE=2: the rules ===========================================================================================
	int drainAt, heard;
	const CISTERN_FLOOR = -120;
	string PumpBay() { let b = Basin(OUT_E); return b ? (b.Wet() ? String.Format("wet %.1f", b.w) : "dry") : "no basin"; }
	// a link this tic made by the door in frame f, its twin frame g, that runs enough to be heard at both
	// (water.zs, Running: more than 32 a tic; the tests run with -nosound, so the link is what is checked)
	bool RunningAt(int f, int g)
	{
		let wh = AjarWaterHandler.Get();
		if (wh) for (int i = 0; i < wh.linkF.Size(); i++) if (wh.linkF[i] == F(f) && wh.linkG[i] == F(g) && abs(wh.linkQ[i]) > 32) return true;
		return false;
	}
	// this tic's links of the basin tagged tag
	int LinkCount(int tag)
	{
		let wh = AjarWaterHandler.Get();
		int n = 0;
		if (wh) for (int i = 0; i < wh.linkA.Size(); i++) if (wh.linkA[i].Tag() == tag || wh.linkB[i].Tag() == tag) n++;
		return n;
	}
	int onDeck;
	double runV, diagV;        // the speeds a long run reaches, straight and with strafing (measured in the hall)
	void Rules(Actor mo)
	{
		let sump = Basin(SUMP), cistern = Basin(CISTERN);
		// GREEN hangs BEFORE from the first tic, so its old selves THEN and NOW do too
		if (At())
		{
			Check("oldGreenFromTheFirstTic", green.frame == F(141) && OldOf(121, 10, 223) && OldOf(101, 50, 203) && Open(243) && OldCount() == 2, DoorsSaid());
			Check("causesAtTheStart", Cause(MOUTH).setting == 1 && Cause(HOIST).setting == 0 && Cause(VALVE).setting == 0 && FZ(2240, 448) == 16 && FZ(2240, OFF + 448) == 16 && FZ(2240, 2 * OFF + 448) == 16,
				MouthInfo() .. String.Format("; landing %.0f %.0f %.0f", FZ(2240, 448), FZ(2240, OFF + 448), FZ(2240, 2 * OFF + 448)));
		}
		// bones as steps: a HellKnight killed THEN in the hall (where the valve's knight comes); its bones NOW a step
		if (At()) KillThen(1300, 200);
		if (Seg(10) && tt == 9) { let s = StepAt((1300, 200)); Check("bonesOfAKnightKilledThenAStepNow", IsKnightsStep(s), StepInfo(s)); ClearBones(); }
		// rusted, NOW and THEN
		if (At()) Use(mo, 320, 870, 90);
		if (At()) Check("rustedNow", Said("Rusted to its frame.") && !h.carried, h.said);
		if (At()) Use(mo, 320, OFF + 870, 90);
		if (At()) Check("rustedThen", Said("Rusted to its frame.") && !h.carried, h.said);
		// through old GREEN: NOW into the sump's bottom (101 at 0, 203 at -128), THEN into the store
		if (At()) Through(mo, 320, 852, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("throughOldGreenNowIntoTheSump", InSump(mo) && abs(mo.pos.z - BOTTOM) < 1 && Facing(mo, 270), Where(mo)); }
		if (At()) Through(mo, 320, OFF + 852, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("throughOldGreenThenIntoTheStore", InBox(mo, 1, 1024, 400, 1600, 1024) && abs(mo.pos.z) < 1, Where(mo)); }
		if (At()) Through(mo, 1184, OFF + 964, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("backFromTheStore", InBox(mo, 1, 128, 528, 512, 912), Where(mo)); }
		// the mouth: GREEN taken from 141 (by script) while the player stands NOW in the mouth: THEN it shuts, NOW it waits
		if (At()) { Pose(mo, 320, 520, 90); InHand(green); }
		if (Seg(100) && tt == 99)
			Check("mouthWaitsForThePlayer", Cause(MOUTH).setting == 0 && CZ(320, 520) == 128 && CZ(320, OFF + 520) == 0 && mo.health > 0 && Said("The test room was never built."), MouthInfo());
		if (At()) Pose(mo, 320, 300, 90);
		if (Seg(100) && tt == 99) Check("mouthShutAtBothTimes", CZ(320, 520) == 0 && CZ(320, OFF + 520) == 0, MouthInfo());
		if (At()) WalkTo(320, 700);
		if (Seg(40) && tt == 39) { walking = false; Keys(); Check("noWayIntoTheTestRoom", mo.pos.y < 512, Where(mo)); }
		// the ten-year door's leaf in 141 is no colour door: still shut
		if (At()) ScriptHang(ten, 121);
		if (Seg(60) && tt == 59) Check("tenYearLeafIn141KeepsItShut", tenShadow.frame == F(141) && Cause(MOUTH).setting == 0 && CZ(320, 520) == 0, MouthInfo());
		if (At()) { ScriptHang(ten, 122); h.carried = green; }
		// GREEN hung back in 141 in play: open again, at both times
		if (At()) Use(mo, 320, 2 * OFF + 870, 90);
		if (Seg(100))
		{
			if (tt == 0) Check("greenBackIn141", green.frame == F(141) && OldOf(121, 10, 223) && OldOf(101, 50, 203) && Cause(MOUTH).setting == 1, DoorsSaid());
			if (tt == 99) Check("mouthOpenAgain", CZ(320, 520) == 128 && CZ(320, OFF + 520) == 128 && Said("It was found after all."), MouthInfo());
		}
		// the swaps: at 122 (GREEN for the ten-year door and back), at 123
		if (At()) Use(mo, 320, 2 * OFF + 870, 90);
		if (At()) Use(mo, 832, OFF + 534, 90);
		if (At()) Check("swapAt122", green.frame == F(122) && h.carried == ten && !tenShadow.frame && OldOf(102, 40, 203) && !F(142).door && OldCount() == 1, DoorsSaid());
		if (At()) Use(mo, 832, OFF + 534, 90);
		if (At()) Check("swapBackAt122", ten.frame == F(122) && tenShadow.frame == F(142) && h.carried == green && OldCount() == 0, DoorsSaid());
		if (At()) Use(mo, 832, OFF + 534, 90);
		if (At()) Use(mo, 1792, OFF + 726, 90);
		if (At()) Check("tenYearInto123", ten.frame == F(123) && tenShadow.frame == F(143) && green.frame == F(122), DoorsSaid());
		if (At()) Use(mo, 832, OFF + 534, 90);
		if (At()) Use(mo, 1792, OFF + 726, 90);
		if (At()) Check("swapAt123", green.frame == F(123) && h.carried == ten && OldOf(103, 40, 203) && !F(143).door, DoorsSaid());
		if (At()) Use(mo, 1792, OFF + 726, 90);
		if (At()) Check("swapBackAt123", ten.frame == F(123) && tenShadow.frame == F(143) && h.carried == green && OldCount() == 0, DoorsSaid());
		// the old door rule's refusal: GREEN BEFORE into 142 while the clocked door's leaf hangs THEN in 122
		if (At()) { ScriptHang(ten, 123); ScriptHang(clocked, 102); h.carried = green; }
		if (At()) Use(mo, 832, 2 * OFF + 534, 90);
		if (At()) Check("refusedALaterDoorIn122", h.carried == green && !F(142).door && shadow.frame == F(122) && Said("A door hangs in this frame at a later time."), DoorsSaid());
		// the clocked door at 123 THEN while old GREEN, GREEN's own old self, is all that fills its twin 103 (GREEN THEN
		// in 123): the swap goes through, the old self comes down with GREEN (PLAN.md, "The old door rule, mended",
		// 2026-11-28; it was refused until then); GREEN put back by script; rusted at 103 NOW
		if (At()) { PutBack(clocked); ScriptHang(ten, 122); ScriptHang(green, 123); InHand(clocked); }
		if (At()) Use(mo, 1792, OFF + 726, 90);
		if (At()) Check("clockedSwapsInForOldGreenInItsTwin", h.carried == green && clocked.frame == F(123) && shadow.frame == F(103) && OldCount() == 0 && !Said("At the other time a door hangs in this frame."), DoorsSaid());
		if (At()) { ScriptUnhang(clocked); PutBack(clocked); ScriptHang(green, 123); InHand(clocked); }
		if (At()) Use(mo, 1792, 726, 90);
		if (At()) Check("rustedInTheCistern", h.carried == clocked && OldOf(103, 40, 203) && Said("Rusted to its frame."), DoorsSaid());
		// the bars: the hall NOW does not lead into the cistern (walked at, and run at)
		if (At()) { PutBack(clocked); Pose(mo, 1792, 300, 90); WalkTo(1792, 640); }
		if (Seg(60) && tt == 59) { walking = false; Keys(); Check("barsHallNotIntoTheCistern", mo.pos.y < 384 && TimeOf(mo) == AjarThen.T_NOW, Where(mo)); }
		if (At()) { Pose(mo, 1700, 200, 60); Keys(RUNKEY, BT_JUMP); }
		if (Seg(50) && tt == 49) { Keys(); Check("barsRunAndJump", mo.pos.y < 384, Where(mo)); }
		if (At()) Pose(mo, 1792, OFF + 300, 90);
		if (At()) WalkTo(1792, OFF + 640);
		if (Seg(70) && tt == 69) { walking = false; Keys(); Check("pumpBayOpenThen", InBox(mo, 1, 1664, 384, 1920, 768) && mo.pos.z < -100, Where(mo)); }
		// the cistern entered and left through old GREEN in 103 (GREEN THEN in 123): from the sump's bottom, and back
		if (At()) Through(mo, 1184, 964, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("intoTheCisternThroughOldGreen", InBox(mo, 0, 1664, 384, 1920, 768) && abs(mo.pos.z + 120) < 1 && Facing(mo, 270), Where(mo)); }
		if (At()) Through(mo, 1792, 708, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("outOfTheCisternIntoTheSump", InSump(mo) && abs(mo.pos.z - BOTTOM) < 1, Where(mo)); }
		// ... and through the clocked door hung THEN in 123 (its leaf NOW in 103)
		if (At()) { ScriptUnhang(green); PutBack(green); ScriptHang(clocked, 123); h.carried = null; }
		if (At()) Through(mo, 1792, OFF + 708, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("intoTheCisternByTheClockedDoor", InBox(mo, 0, 1664, 384, 1920, 768) && shadow.frame == F(103), Where(mo) .. "; " .. DoorsSaid()); }
		if (At()) Through(mo, 1792, 708, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("outOfTheCisternByTheClockedDoor", InBox(mo, 1, 1664, 384, 1920, 768), Where(mo)); }
		if (At()) { PutBack(clocked); ScriptHang(green, 123); h.carried = null; }
		// the water: the valve open (by script); the cistern full; through old GREEN in 103 the sump fills
		if (At()) { PutBack(clocked); Set(VALVE, 1); fullAt = -1; Pose(mo, 1184, 420, 90); }
		if (Seg(1050))
		{
			if (fullAt < 0 && sump.w >= BOTTOM + 95.5) fullAt = tt;
			if (tt % 140 == 0) Info(String.Format("t+%d %s", tt, Water()));
			if (tt == 1049) Check("sumpFillsThroughOldGreenIn103", abs(cistern.w + 24) < 0.01 && abs(sump.w - (BOTTOM + 96)) < 0.6 && Cause(VALVE).setting == 1,
				String.Format("full in %d tics; %s", fullAt, Water()));
		}
		if (At()) Pose(mo, 1300, 700, 90);
		if (Seg(3) && tt == 2) Check("sumpUnderWaterNow", mo.waterlevel >= 2, String.Format("waterlevel %d", mo.waterlevel));
		if (At()) Pose(mo, 1300, OFF + 700, 90);
		if (Seg(3) && tt == 2) Check("storeDryThen", mo.waterlevel == 0 && TimeOf(mo) == AjarThen.T_THEN);
		if (At()) Pose(mo, 1792, OFF + 640, 90);
		if (Seg(3) && tt == 2) Check("pumpBayDryThen", mo.waterlevel == 0 && TimeOf(mo) == AjarThen.T_THEN);
		// GREEN taken from 123: the sump keeps its water (water.zs keeps no history)
		if (At()) ScriptUnhang(green);
		if (Seg(70) && tt == 69) Check("theSumpKeepsItsWater", OldCount() == 0 && abs(sump.w - (BOTTOM + 96)) < 0.6, Water());
		// water goes through the clocked door (PLAN.md, "Water goes through the clocked door", 2026-11-28): hung in
		// 123 / 103 with the valve open, the cistern NOW runs out through it into the pump bay THEN, an outfall,
		// within the cause's time (64 tics), the door's water running at both frames; the pump bay stays dry
		if (At()) { PutBack(green); ScriptHang(clocked, 123); h.carried = null; Pose(mo, 1792, OFF + 600, 90); drainAt = -1; heard = 0; }
		if (Seg(70))
		{
			if (drainAt < 0 && !cistern.Wet()) drainAt = tt;
			if (tt < 40 && RunningAt(123, 103)) heard++;
			if (tt == 20) Info(String.Format("t+20 %s; pump bay THEN %s", Water(), PumpBay()));
			if (tt == 69) Check("cisternRunsOutThroughTheClockedDoor", clocked.frame == F(123) && shadow.frame == F(103) && !cistern.Wet() && abs(cistern.w - CISTERN_FLOOR) < 0.01 && drainAt >= 0 && drainAt <= 66 && heard > 0,
				String.Format("dry in %d tics, water running at 123 and 103 for %d of its first 40 tics; %s", drainAt, heard, Water()));
		}
		if (Seg(3) && tt == 2) Check("pumpBayStaysDryThen", mo.waterlevel == 0 && TimeOf(mo) == AjarThen.T_THEN && PumpBay() == "dry", String.Format("waterlevel %d; pump bay %s", mo.waterlevel, PumpBay()));
		if (At()) Pose(mo, 1792, OFF + 718, 90);
		if (Seg(30)) Keys(WALKKEY);
		if (At()) { Keys(); Check("throughTheClockedDoorOntoADryFloorNow", InBox(mo, 0, 1664, 384, 1920, 768) && mo.waterlevel == 0 && abs(mo.pos.z - CISTERN_FLOOR) < 1, Where(mo) .. String.Format(", waterlevel %d", mo.waterlevel)); }
		// the clocked door taken down again: the cistern back at 96 in the same time
		if (At()) { Pose(mo, 1184, 420, 90); PutBack(clocked); fullAt = -1; }
		if (Seg(70))
		{
			if (fullAt < 0 && abs(cistern.w + 24) < 0.01) fullAt = tt;
			if (tt == 69) Check("cisternFullAgain", abs(cistern.w + 24) < 0.01 && fullAt >= 0 && fullAt <= 66, String.Format("full in %d tics; %s", fullAt, Water()));
		}
		// the ten-year door in 123 (THEN to BEFORE: yard B is no basin): no link, the cistern stays full
		if (At()) ScriptHang(ten, 123);
		if (Seg(70) && tt == 69) Check("tenYearIn123NoLink", ten.frame == F(123) && tenShadow.frame == F(143) && abs(cistern.w + 24) < 0.01 && LinkCount(cistern.Tag()) == 0,
			String.Format("links %d; %s", LinkCount(cistern.Tag()), Water()));
		if (At()) ScriptHang(ten, 122);
		// drained: GREEN hung THEN in 125 (by script), old GREEN NOW in 105, the lobby's outfall room
		if (At()) { PutBack(clocked); ScriptHang(green, 125); drainAt = -1; }
		if (Seg(1050))
		{
			if (drainAt < 0 && !sump.Wet()) drainAt = tt;
			if (tt % 140 == 0) Info(String.Format("t+%d %s", tt, Water()));
			if (tt == 1049) Check("sumpDrainsThroughOldGreenIn105", OldOf(105, 40, 203) && !sump.Wet() && abs(cistern.w + 24) < 0.01, String.Format("dry in %d tics; %s", drainAt, Water()));
		}
		if (At()) Pose(mo, 32, 256, 180);
		if (Seg(3) && tt == 2) Check("theLobbyStaysDry", mo.waterlevel == 0, String.Format("waterlevel %d", mo.waterlevel));
		// key 2 not reachable dry: off the landing at a run; from the stair's foot at a run; along the bottom to the ledge
		if (At()) { ScriptUnhang(green); PutBack(green); sump.w = BOTTOM - 32; Pose(mo, 1520, 420, 90); Keys(RUNKEY); }
		if (Seg(70) && tt == 69) { Keys(); Check("offTheLandingIntoThePit", !Has(mo, 2) && mo.pos.z < BOTTOM + 1 && mo.pos.y < 870, Where(mo)); }
		if (At()) { Pose(mo, 1056, 690, VectorAngle(1500 - 1056, 940 - 690)); Keys(RUNKEY); }
		if (Seg(70) && tt == 69) { Keys(); Check("fromTheStairsFoot", !Has(mo, 2) && mo.pos.z < BOTTOM + 1, Where(mo)); }
		if (At()) { Pose(mo, 1520, 420, 90); Keys(RUNKEY, BT_JUMP); }
		if (Seg(70) && tt == 69) { Keys(); Check("runningJumpFromTheLanding", !Has(mo, 2) && mo.pos.z < BOTTOM + 1, Where(mo)); }
		if (At()) { Pose(mo, 1056, 456, VectorAngle(1500 - 1056, 940 - 456)); Keys(RUNKEY, BT_JUMP); }
		if (Seg(70) && tt == 69) { Keys(); Check("runningJumpFromTheStairsTop", !Has(mo, 2) && mo.pos.z < BOTTOM + 1, Where(mo)); }
		if (At()) { Pose(mo, 1056, 690, VectorAngle(1500 - 1056, 940 - 690)); Keys(RUNKEY, BT_JUMP); }
		if (Seg(70) && tt == 69) { Keys(); Check("runningJumpFromTheStairsFoot", !Has(mo, 2) && mo.pos.z < BOTTOM + 1, Where(mo)); }
		if (At()) { Pose(mo, 1500, 820, 90); WalkTo(1500, 950); }
		if (Seg(50) && tt == 49) { walking = false; Keys(); Check("notUpTheLedgeDry", !Has(mo, 2) && mo.pos.z < BOTTOM + 1 && mo.pos.y < 864, Where(mo)); }
		// the hoist: down, the landing a drop; its lever BEFORE (dead THEN and NOW); up, the landing at all times
		if (At()) { Pose(mo, 2112, 448, 0); WalkTo(2400, 448); }
		if (Seg(80) && tt == 79) { walking = false; Keys(); Check("noLandingWhileDown", mo.pos.x < 2310 && mo.pos.z < 17, Where(mo)); }
		// the hoist down, NOW and THEN: from the back of the stair's top straight at the gallery, at a run, then
		// running and strafing at once on the diagonal (the fastest a player goes): into the shaft, never onto the
		// gallery (before 2026-11-28 both sides stood at 128 and a run crossed the 128 of the shaft). The stair's top
		// is too short to come up to speed on, so each run starts at the speed a long run reaches (measured first,
		// in the hall): as if the player had come onto the top already running flat out
		if (At()) { Pose(mo, 700, 200, 0); Keys(RUNKEY); }
		if (Seg(60) && tt == 59) { runV = mo.vel.xy.Length(); Keys(); }
		if (At()) { Pose(mo, 700, 200, VectorAngle(RUNKEY, SIDERUNKEY)); Keys(RUNKEY, 0, SIDERUNKEY); }
		if (Seg(60) && tt == 59) { diagV = mo.vel.xy.Length(); Keys(); Info(String.Format("flat out: running %.2f a tic, running and strafing %.2f", runV, diagV)); }
		for (int t = 0; t < 2; t++)
		{
			if (At())
			{
				Check(t ? "stairTopThen" : "stairTopNow", Cause(HOIST).setting == 0 && FZ(2112, t * OFF + 448) == STAIRTOP_Z && FZ(2240, t * OFF + 448) == DECK_DOWN && FZ(2400, t * OFF + 448) == GALLERY_Z,
					String.Format("top %.0f, deck %.0f, gallery %.0f", FZ(2112, t * OFF + 448), FZ(2240, t * OFF + 448), FZ(2400, t * OFF + 448)));
				Pose(mo, 2066, t * OFF + 448, 0);
				mo.vel = (runV, 0, 0);
				Keys(RUNKEY);
			}
			if (Seg(70) && tt == 69) { Keys(); Check(t ? "runAcrossTheShaftThenFails" : "runAcrossTheShaftNowFails", InBox(mo, t, 2176, 384, 2304, 512) && abs(mo.pos.z - DECK_DOWN) < 1, Where(mo)); }
			if (At()) { Pose(mo, 2066, t * OFF + 448, VectorAngle(RUNKEY, SIDERUNKEY)); mo.vel = (diagV, 0, 0); Keys(RUNKEY, 0, SIDERUNKEY); }
			if (Seg(70) && tt == 69) { Keys(); Check(t ? "diagonalRunAcrossTheShaftThenFails" : "diagonalRunAcrossTheShaftNowFails", InBox(mo, t, 2176, 384, 2304, 512) && abs(mo.pos.z - DECK_DOWN) < 1, Where(mo)); }
		}
		if (At()) Use(mo, 2054, 2 * OFF + 448, 0);
		if (Seg(90))
		{
			if (tt == 0) Check("hoistLeverBefore", Cause(HOIST).setting == 1);
			if (tt == 89) Check("landingAtAllThreeTimes", FZ(2240, 448) == DECK_UP && FZ(2240, OFF + 448) == DECK_UP && FZ(2240, 2 * OFF + 448) == DECK_UP,
				String.Format("%.0f %.0f %.0f", FZ(2240, 448), FZ(2240, OFF + 448), FZ(2240, 2 * OFF + 448)));
		}
		if (At()) { Pose(mo, 2112, 448, 0); WalkTo(2400, 448); onDeck = 0; }
		if (Seg(80))
		{
			if (InBox(mo, 0, 2176, 384, 2304, 512) && abs(mo.pos.z - DECK_UP) < 1) onDeck++;
			if (tt == 79) Check("stairTopDeckGalleryInTwoSteps", onDeck > 0 && abs(mo.pos.z - GALLERY_Z) < 1, String.Format("%d tics on the deck at %d", onDeck, DECK_UP));
		}
		if (At()) Check("acrossTheLandingNow", InBox(mo, 0, 2304, 384, 2560, 704) && abs(mo.pos.z - 128) < 1 && mo.FindInventory("RocketLauncher") == null, Where(mo));
		if (At()) WalkTo(2496, 640);
		if (Seg(50) && tt == 49) Check("rocketLauncherNow", mo.FindInventory("RocketLauncher") != null, Where(mo));
		if (At()) { Set(VALVE, 0); Use(mo, 2530, 608, 0); }
		if (Seg(10) && tt == 9) Check("valveLeverDeadNow", Cause(VALVE).setting == 0);
		// the megasphere: the ten-year door in 144 BEFORE (its leaf THEN in 124)
		if (At()) { ScriptHang(ten, 144); h.carried = null; }
		if (At()) Check("tenYearIn144", ten.frame == F(144) && tenShadow.frame == F(124), DoorsSaid());
		if (At()) Through(mo, 1792, 2 * OFF - 452, 270);
		if (Seg(24) && tt == 23) { Keys(); Check("intoTheStrongroomThen", InStrong(mo, 1), Where(mo)); WalkTo(1792, OFF - 300); }
		if (Seg(50) && tt == 49) Check("megasphereThen", mo.health >= 200, String.Format("health %d", mo.health));
		// === the way out built (PLAN.md, "MAP24: the way out built: BLUE hung fifty years ago") =====================
		if (At()) { ScriptHang(ten, 122); h.carried = null; }
		if (At()) Check("nightRoomUnbuilt", BlueLeans() && !F(106).door && !F(126).door && !F(146).door && !h.wayOutBuilt && MouthsShut(), DoorsSaid() .. "; " .. Mouths());
		// the grille: BLUE in hand, the gap stops the player; with empty hands he goes through
		if (At()) { InHand(blue); Pose(mo, 470, 1032, 0); WalkTo(600, 1032); }
		if (Seg(60) && tt == 59) { walking = false; Keys(); Check("grilleStopsBlue", InNightW(mo) && h.carried == blue, Where(mo) .. "; said: " .. h.said); }
		if (At()) { PutBack(blue); Pose(mo, 470, 1032, 0); WalkTo(600, 1032); }
		if (Seg(60) && tt == 59) { walking = false; Keys(); Check("grilleLetsEmptyHandsThrough", InNightE(mo) && !h.carried, Where(mo)); }
		if (At()) { Pose(mo, 600, 1032, 180); WalkTo(470, 1032); }
		if (Seg(60) && tt == 59) { walking = false; Keys(); Check("grilleBackEmptyHanded", InNightW(mo), Where(mo)); }
		// the home spot's frames take BLUE only: 106 NOW, 126 THEN, 146 BEFORE refuse GREEN (and 106 the clocked door)
		if (At()) { InHand(green); Use(mo, 646, 1120, 0); }
		if (At()) Check("refuses106Green", h.carried == green && !F(106).door && Said("The brass frame takes one door only"), h.said);
		if (At()) { InHand(clocked); Use(mo, 646, 1120, 0); }
		if (At()) Check("refuses106Clocked", h.carried == clocked && !F(106).door && !F(126).door, h.said);
		if (At()) { InHand(green); Use(mo, 646, OFF + 1120, 0); }
		if (At()) Check("refuses126Green", h.carried == green && !F(126).door && Said("This frame takes"), h.said);
		if (At()) Use(mo, 646, 2 * OFF + 1120, 0);
		if (At()) Check("refuses146Green", h.carried == green && !F(146).door && Said("This frame takes"), h.said);
		// BLUE hung BEFORE in 146 in play: old BLUE in 126 and 106, the room open onto itself, both mouths an exit
		if (At()) { InHand(blue); Use(mo, 646, 2 * OFF + 1120, 0); }
		if (At()) Check("blueIn146OldBlueIn126And106", blue.frame == F(146) && !h.carried && OldOfDoor(blue, 126, 10, 222) && OldOfDoor(blue, 106, 50, 202),
			DoorsSaid());
		if (At()) Check("theMouthsEndTheLevel", h.wayOutBuilt && MouthsExit() && Open(202) && Open(106), Mouths());
		if (Seg(5) && tt == 4) Check("saidOpenedOntoItself", Said("The night room has opened onto itself."), h.said);
		// ... and taken down again BEFORE: the old selves gone, the room shut again, the frame's use line back
		if (At()) Use(mo, 646, 2 * OFF + 1120, 0);
		if (At()) Check("blueTakenDownTheRoomShut", h.carried == blue && !F(146).door && !F(126).door && !F(106).door && !h.wayOutBuilt && MouthsShut(), DoorsSaid() .. "; " .. Mouths());
		if (Seg(5) && tt == 4) Check("saidEmptyAgain", Said("The brass frame is empty again."), h.said);
		if (At()) { PutBack(blue); Use(mo, 646, 1120, 0); }
		if (At()) Check("theEmptyBrassFrameAgain", !h.carried && !F(106).door && Said("An empty frame."), h.said);
		if (At()) { Pose(mo, 620, 1120, 0); Keys(WALKKEY); }
		if (Seg(30) && tt == 29) { Keys(); Check("noWayOutByTheEmptyFrame", InBox(mo, 0, 528, 992, 760, 1248), Where(mo)); }
		// old BLUE NOW in the cistern's frame 103 (BLUE hung THEN in 123), the valve open: the cistern runs out through
		// it into the night room's grate (an outfall), within the cause's time; the night room stays dry
		if (At()) { Set(VALVE, 1); Pose(mo, 420, 1120, 180); }
		if (Seg(70) && tt == 69) Check("cisternFullForBlue", abs(cistern.w + 24) < 0.01, Water());
		if (At()) { ScriptHang(blue, 123); h.carried = null; drainAt = -1; heard = 0; }
		if (Seg(70))
		{
			if (drainAt < 0 && !cistern.Wet()) drainAt = tt;
			if (tt < 40 && RunningOutTo(103, OUT_N)) heard++;
			if (tt == 69) Check("cisternRunsOutIntoTheNightRoom", OldOfDoor(blue, 103, 40, 202) && !cistern.Wet() && abs(cistern.w - CISTERN_FLOOR) < 0.01 && drainAt >= 0 && drainAt <= 66 && heard > 0,
				String.Format("dry in %d tics, running from 103 to the grate for %d of its first 40 tics; %s", drainAt, heard, Water()));
		}
		if (Seg(3) && tt == 2) { let n = Basin(OUT_N); Check("theNightRoomStaysDry", mo.waterlevel == 0 && n && !n.Wet() && InNightW(mo), String.Format("waterlevel %d", mo.waterlevel)); }
		if (At()) { ScriptUnhang(blue); PutBack(blue); fullAt = -1; }
		if (Seg(70))
		{
			if (fullAt < 0 && abs(cistern.w + 24) < 0.01) fullAt = tt;
			if (tt == 69) Check("cisternFullAgainAfterBlue", abs(cistern.w + 24) < 0.01 && fullAt >= 0 && OldCount() == 0, String.Format("full in %d tics; %s", fullAt, Water()));
		}
		if (At()) Set(VALVE, 0);
		if (At()) Done();
	}
	// a link this tic from the door in frame f into the basin tagged tag, that runs enough to be heard
	bool RunningOutTo(int f, int tag)
	{
		let wh = AjarWaterHandler.Get();
		if (wh) for (int i = 0; i < wh.linkF.Size(); i++)
			if (wh.linkF[i] == F(f) && (wh.linkA[i].Tag() == tag || wh.linkB[i].Tag() == tag) && abs(wh.linkQ[i]) > 32) return true;
		return false;
	}

	// === MODE=3: views for a person to judge (smoke_MAP24_3.cfg: a shot at 70 n) ===================================
	int viewN;
	void View(Actor mo, string what, double x, double y, double ang, double pitch = 0)
	{
		Pose(mo, x, y, ang, pitch);
		Info(String.Format("view %d: %s", viewN++, what));
	}
	void Views(Actor mo)
	{
		let sump = Basin(SUMP), cistern = Basin(CISTERN);
		if (Seg(15)) {}
		if (At()) { mo.bInvisible = true; mo.player.cheats |= CF_NOTARGET; }
		if (At()) View(mo, "the start NOW: through the test room's mouth, old GREEN in 101 under its lamp", 320, 96, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "the test room NOW: old GREEN in 101, fifty years, the grate before it; the brass door right", 320, 640, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "the test room NOW: the brass door (keys 1 and 2)", 380, 720, 60);
		if (Seg(69)) {}
		if (At()) View(mo, "the start THEN: through the mouth, old GREEN in 121", 320, OFF + 96, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "the test room THEN: old GREEN in 121, ten years, under ON TEST. DO NOT REMOVE.", 320, OFF + 600, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "the hall NOW from the lobby", 600, 200, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the hall THEN from the lobby", 600, OFF + 200, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "bay C THEN: the ten-year door on its rig in 122", 832, OFF + 320, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "yard A BEFORE: GREEN new in 141, pier 142 (the ten-year door's other leaf)", 100, 2 * OFF + 500, 30);
		if (Seg(69)) {}
		if (At()) View(mo, "yard B BEFORE from 143: the hoist's gantry and deck (down), its lever on its post", 1792, 2 * OFF + 700, 330);
		if (Seg(69)) {}
		if (At()) View(mo, "the stair's top THEN at its edge, the deck down: the shaft below, the gallery 48 over the top across it, the valve's lever beyond", 2150, OFF + 448, 16, 14);
		if (Seg(69)) {}
		if (At()) { Set(HOIST, 1); View(mo, "yard B BEFORE: the deck up (the lever pulled)", 1880, 2 * OFF + 300, 20); }
		if (Seg(69)) {}
		if (At()) View(mo, "the stair's top THEN at its edge, the deck up: top 80, deck 104, gallery 128, two steps of 24", 2150, OFF + 448, 16, 14);
		if (Seg(69)) {}
		if (At()) View(mo, "the hoist bay NOW: the same deck, a landing", 2100, 250, 60, -5);
		if (Seg(69)) {}
		if (At()) View(mo, "the cistern NOW, dry, from the hall: the bars, frame 103", 1792, 300, 90, 8);
		if (Seg(69)) {}
		if (At()) View(mo, "the sump NOW, dry, from the landing: the stair, the ledge with key 2", 1150, 420, 55, 15);
		if (Seg(69)) {}
		if (At()) { ScriptHang(green, 123); h.carried = null; Set(VALVE, 1); if (sump) sump.w = BOTTOM + 96; View(mo, "the sump NOW full (old GREEN in 103, the valve open): from the landing", 1150, 420, 55, 15); }
		if (Seg(69)) {}
		if (At()) View(mo, "the cistern NOW full, from the hall: old GREEN in 103 under water, through the bars", 1792, 300, 90, 8);
		if (Seg(69)) {}
		if (At()) View(mo, "the pump bay THEN, dry: GREEN in 123", 1792, OFF + 420, 90, 10);
		if (Seg(69)) {}
		// water through the clocked door: the cistern NOW running out into the pump bay THEN (held half way for the
		// two views while it runs), and after
		if (At()) { ScriptUnhang(green); PutBack(green); ScriptHang(clocked, 123); h.carried = null; cistern.w = CISTERN_FLOOR + 48; View(mo, "the pump bay THEN: the clocked door in 123, the cistern NOW running out through it (held half way)", 1792, OFF + 600, 90); }
		if (Seg(69)) cistern.w = CISTERN_FLOOR + 48;
		if (At()) { cistern.w = CISTERN_FLOOR + 48; View(mo, "the cistern NOW from its top step: running out through the clocked door in 103 (held half way)", 1792, 400, 90, 10); }
		if (Seg(69)) cistern.w = CISTERN_FLOOR + 48;
		if (At()) { cistern.w = CISTERN_FLOOR; View(mo, "the pump bay THEN after: the clocked door in 123, the cistern NOW beyond it dry", 1792, OFF + 600, 90); }
		if (Seg(69)) {}
		if (At()) View(mo, "the cistern NOW after, from its top step: dry, the clocked door in 103", 1792, 400, 90, 10);
		if (Seg(69)) {}
		if (At()) View(mo, "the store THEN (GREEN's far side 223)", 1300, OFF + 600, 90);
		if (Seg(69)) {}
		if (At()) { PutBack(clocked); ScriptHang(green, 144); h.carried = null; if (sump) sump.w = BOTTOM - 32; View(mo, "the strongroom NOW: old GREEN in 104, key 1", 1792, -150, 270); }
		if (Seg(69)) {}
		if (At()) View(mo, "the gallery THEN: the valve's lever", 2340, OFF + 600, 0);
		if (Seg(69)) {}
		if (At()) { ShutMouth(); View(mo, "the lobby NOW with no colour door in 141: the test room never built", 320, 300, 90); }
		if (Seg(69)) {}
		if (At()) View(mo, "the cellar BEFORE (GREEN's far side 243)", 1300, 2 * OFF + 760, 90);
		if (Seg(69)) {}
		// the way out (PLAN.md, "MAP24: the way out built: BLUE hung fifty years ago"): unbuilt, then BLUE in 146
		if (At()) { PutBack(green); View(mo, "the night room NOW from the way in: BLUE leaning, its far side and the grate, the grille", 470, 1000, 120, 5); }
		if (Seg(69)) {}
		if (At()) View(mo, "the night room NOW, west half: BLUE's far side 202 (shut), the grate before it", 500, 1120, 180, 5);
		if (Seg(69)) {}
		if (At()) View(mo, "the night room NOW, from the west half through the grille: the brass frame 106 (inlaid BLUE), empty", 400, 1120, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the night room NOW, east half: the brass frame 106 close, empty", 580, 1100, 10);
		if (Seg(69)) {}
		if (At()) View(mo, "the store THEN (the night room's place, sealed): BLUE's far side 222 west, shelves", 640, OFF + 1120, 180);
		if (Seg(69)) {}
		if (At()) View(mo, "the store THEN: frame 126 east (inlaid BLUE), empty", 420, OFF + 1120, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "yard A BEFORE from 142: GREEN in 141, the brass pier 146, the trial pit's rail", 832, 2 * OFF + 520, 110, 3);
		if (Seg(69)) {}
		if (At()) View(mo, "yard A BEFORE: the brass pier 146 (inlaid BLUE), empty", 600, 2 * OFF + 1060, 30);
		if (Seg(69)) {}
		if (At()) View(mo, "yard A BEFORE: the trial pit from its rail, BLUE's far side 242 at its west end", 560, 2 * OFF + 1010, 140, 25);
		if (Seg(69)) {}
		if (At()) { ScriptHang(blue, 146); h.carried = null; View(mo, "the trial pit BEFORE from its floor (BLUE hung in 146: its far side open)", 520, 2 * OFF + 1120, 180); }
		if (Seg(69)) {}
		if (At()) View(mo, "yard A BEFORE: BLUE in the brass pier 146", 600, 2 * OFF + 1060, 30);
		if (Seg(69)) {}
		if (At()) View(mo, "the store THEN: old BLUE in 126, ten years", 420, OFF + 1120, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the night room NOW built, east half: old BLUE in 106, fifty years, open onto the room", 580, 1120, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the night room NOW built, west half: BLUE's far side 202 open onto the brass frame", 500, 1120, 180);
		if (Seg(69)) {}
		if (At()) View(mo, "the night room NOW built, from the way in", 470, 1000, 60, 5);
		if (Seg(69)) {}
		if (At()) Console.Printf("AJARTEST leftHangingViews=%d", viewN);
	}
	// (the mouth shut at once, for the view)
	void ShutMouth() { if (green.frame == F(141)) ScriptUnhang(green); th.FollowFrames(); th.Snap(Cause(MOUTH)); }

	// === MODE=5: the tour of the look board (tools/look24.py; tools/board24_shots.sh, whose header numbers the
	// shots) ===========================================================================================================
	// A camera of its own (AjarTourCam24) at each view for 70 tics from tic 20 (tools/smoke_MAP24_5.cfg shoots every
	// 35: two a shot, the later kept). The player stays at the start, not drawn, no target; the ordinary company is
	// cleared every tic. Nothing is changed but for the one view of the cistern full (the valve opened THEN, shut
	// again at the next view): the level as at its start, GREEN in 141 (so the test room is there). A view is x, y
	// (NOW's), angle, pitch, times (1 BEFORE, 2 THEN, 4 NOW: a shot at each, in that order; BEFORE is y + 2 OFF, THEN
	// y + OFF), what is done first (1 the valve opened, the cistern held full; 2 the valve shut, the cistern dry).
	static const double PLACES5[] = {
		// site (BEFORE)
		100, 200, 60, 0, 1, 0,         // yard A wide: frame 141 (GREEN), pier 142
		320, 640, 90, -6, 1, 0,        // frame 141 with GREEN in it, its letter
		832, 330, 90, -6, 1, 0,        // pier 142: the ten-year door's other leaf
		850, 1120, 180, -6, 1, 0,      // the brass pier 146
		560, 1010, 140, 25, 1, 0,      // the trial pit from its rail
		900, 520, 20, -10, 1, 0,       // the old building's west face, the site board
		880, 100, 10, 12, 1, 0,        // the dig from yard A
		2500, -600, 135, 0, 1, 0,      // yard B wide
		1792, 560, 90, -6, 1, 0,       // pier 143
		1792, -300, 270, -6, 1, 0,     // pier 144
		1900, 250, 25, -4, 1, 0,       // the hoist and its lever
		1950, 576, 180, -4, 1, 0,      // the old building's east face, the site board
		1720, -100, 180, 12, 1, 0,     // the dig from yard B
		// lobby
		320, 96, 90, 0, 6, 0,          // the start's view north through the mouth to frame A
		100, 300, 350, 0, 6, 0,        // the lobby east to the hall
		420, 256, 180, 0, 6, 0,        // frame B, the west wall
		320, 600, 90, 0, 6, 0,         // the test room: the notice, the record, the watchers
		380, 720, 60, 0, 4, 0,         // the brass door NOW
		// hall
		700, 200, 0, 0, 6, 0,          // along the hall, east
		2000, 200, 180, 0, 6, 0,       // along the hall, west
		832, 300, 90, 0, 6, 0,         // bay C
		1300, 340, 300, 0, 6, 0,       // the south wall: the charts, STRONGROOM
		2100, 60, 60, -4, 6, 0,        // the hoist bay and the stair
		2150, 448, 16, 14, 6, 0,       // the stair top's edge: the shaft, the gallery
		2340, 600, 0, 0, 6, 0,         // the gallery: the valve's plate and lever
		// water
		1792, 420, 90, 10, 2, 0,       // the pump bay THEN from the steps
		1720, 640, 20, 0, 2, 0,        // the pump bay THEN inside: the gauge panel
		1792, 400, 90, 30, 4, 0,       // the cistern NOW from its top step, dry: the steps down, the tide line
		1792, 400, 90, 30, 4, 1,       // the cistern NOW from its top step, full to the tide line (the valve opened THEN)
		// stores
		1300, 600, 90, 0, 2, 2,        // the store THEN: GREEN's far side 223 (the valve shut again)
		1100, 480, 40, 0, 2, 0,        // the store THEN: its racking
		1150, 420, 55, 15, 4, 0,       // the sump NOW from the landing
		1250, 900, 250, 0, 4, 0,       // the sump NOW from the bottom
		1792, -150, 270, 0, 6, 0,      // the strongroom
		640, 1120, 180, 0, 2, 0,       // the sealed store THEN: shelves, BLUE's far side 222
		1300, 760, 90, 0, 1, 0,        // the cellar BEFORE: GREEN's far side 243
		// pictures
		832, 440, 90, -22, 7, 0,       // letter C
		320, 780, 90, -22, 6, 0,       // the notice over frame A
		208, 790, 90, -8, 6, 0,        // record A
		128, 330, 90, -22, 6, 0,       // the plan (lobby)
		900, 576, 0, -18, 1, 0,        // the plan BEFORE (the site board, yard A)
		512, 380, 90, -20, 6, 0,       // the name
		1792, 200, 90, -20, 6, 0,      // the sign PUMP BAY
		1792, 200, 270, -16, 6, 0,     // the sign STRONGROOM
		1800, 640, 0, -4, 6, 0,        // the pump's panel
		2480, 512, 0, -10, 6, 0,       // the valve's plate
		2130, 448, 180, -10, 6, 0,     // the hoist's plate
		960, 220, 270, -14, 6, 0,      // chart 1
		1280, 220, 270, -14, 6, 0,     // chart 2
		// things
		316, 700, 90, 4, 7, 0,         // the watchers by frame A
		800, 870, 25, 6, 1, 0,         // heaps by the old building and pier 142
		1000, 200, 80, 6, 6, 0,        // a heap and a barrow in the hall
		450, 200, 30, 6, 1, 0,         // a barrow in yard A
		2120, 250, 345, 4, 6, 0        // the hoist bay's heap and barrow
	};
	AjarTourCam24 tourCam;
	int tourAction;

	void Tour(Actor mo)
	{
		if (tic == 2) mo.A_SetRenderStyle(1.0, STYLE_None);
		if (tic == 18) Console.MidPrint(smallfont, "");       // the level's opening hint, off the first view
		let cistern = Basin(CISTERN);
		if (tourAction == 1 && cistern) cistern.w = CISTERN_FLOOR + 96;
		if (tic < 20 || (tic - 20) % 70) return;
		int i = (tic - 20) / 70, k = 0;
		for (int v = 0; v * 6 < PLACES5.Size(); v++)
		{
			int mask = int(PLACES5[v * 6 + 4]);
			for (int t = 2; t >= 0; t--)
			{
				if (!(mask & (1 << (2 - t)))) continue;
				k++;
				if (k - 1 != i) continue;
				double x = PLACES5[v * 6], y = PLACES5[v * 6 + 1] + t * OFF;
				int act = int(PLACES5[v * 6 + 5]);
				if (act == 1) { Set(VALVE, 1); tourAction = 1; if (cistern) cistern.w = CISTERN_FLOOR + 96; }
				if (act == 2) { tourAction = 0; Set(VALVE, 0); if (cistern) cistern.w = CISTERN_FLOOR; }
				if (!tourCam) tourCam = AjarTourCam24(Actor.Spawn("AjarTourCam24", (x, y, 0)));
				tourCam.SetOrigin((x, y, FloorAt((x, y)) + 41), false);
				tourCam.angle = PLACES5[v * 6 + 2];
				tourCam.pitch = PLACES5[v * 6 + 3];
				tourCam.ClearInterpolation();
				mo.player.camera = tourCam;
				Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST view=%d place=%d %s (%d,%d) %d", i, v, timeNames[t], int(x), int(y - t * OFF), int(PLACES5[v * 6 + 2]));
				return;
			}
		}
		if (i == k) Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST tour over: %d views", k);
	}
}

class AjarTourCam24 : Actor        // the tour's eye (MODE=5): holds still where it is put
{
	Default { +NOBLOCKMAP +NOGRAVITY +NOINTERACTION +INVISIBLE +DONTSPLASH CameraHeight 0; Height 2; Radius 1; }
	States { Spawn: TNT1 A -1; Stop; }
}
