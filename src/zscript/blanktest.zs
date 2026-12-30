// The blank door lab's tests (map BLANK: tools/map_blank.py; the door blank.zs; PLAN.md, "The blank door lab").
//   MAP=BLANK MODE=n tools/smoke.sh (TIMEOUT 400 on a busy machine)
//   1  views (screenshots, tools/smoke_BLANK_1.cfg: one at 50 + 70 n, the automap last)
//   2  the rule, B1 to B5, point by point (real USE presses at the frames, real walks through them)
//   3  what passes (B4, B6, B3): a monster both ways, a hitscan and a rocket both ways, a noise, a lodger, a Stray
//      door, a thief
//   4  the walk: the intended answer from the start to the level's end by the player's own moves
//   5  the long way: the answer after a "bad" cut in the pit, to the end
// Ids: frames 101, 102 (the shop), 103, 104 (the gallery; 104 paints VIOLET), 105 to 108 (the pit), 190 the brass
// frame (the night room); RED's far side 201 (the night room's west end).

// Something to shoot at that stays where it is put and keeps count.
class BlankDummy : Actor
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
class BlankTestDone : Inventory
{
	Default
	{
		+INVENTORY.UNDROPPABLE +INVENTORY.UNTOSSABLE
	}
}

// A zombie that never acts by itself: the test steps it.
class BlankZombie : ZombieMan
{
	States
	{
	Spawn:
		POSS A -1;
		Stop;
	See:
		POSS A -1;
		Stop;
	}
}

class BlankTest : EventHandler
{
	const WALKKEY = 0x1900;
	const HOME = 190;
	const RED_FAR = 201;
	int tic, cur, tt, checks, fails, mode;
	AjarHandler h;
	AjarDoor b1, b2, red;
	Array<Actor> made;
	string summary;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "BLANK"; }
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
	string Region(Actor a)
	{
		if (!a) return "gone";
		Vector2 p = a.pos.xy;
		if (p.x >= -832 && p.x <= -384 && p.y >= 448 && p.y <= 704) return "night";
		if (p.x >= -704 && p.x < 0 && p.y >= 352 && p.y < 448) return "hall";
		if (p.x >= -16 && p.x <= 784 && p.y >= 0 && p.y <= 592) return "shop";
		if (p.x >= 768 && p.x <= 1360 && p.y >= 0 && p.y <= 592 && a.pos.z >= 100) return "shop";      // the stairs' top, the gallery
		if (p.x >= 768 && p.x <= 1024 && p.y >= 192 && p.y <= 320) return "shop";                        // the stairs
		if (p.x >= 944 && p.x <= 1488 && p.y >= -592 && p.y <= 0) return "pit";
		if (p.x >= 672 && p.x < 960 && p.y >= -288 && p.y < 0) return "passage";
		return "?";
	}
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
		static const string n[] = { "AJBI", "AJBJ", "AJBL", "AJBM", "AJD1", "AJD5", "AJD7" };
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
	bool SpentAt(int id, AjarDoor d) { let s = AjarBlank.Spent(id); return !F(id) && s && s.owner == d && s.tid == id; }
	// the Stray pool as the handler has it now
	bool InPool(int id) { Array<int> ids; h.StrayPool(ids); return ids.Find(id) < ids.Size(); }
	string PoolS()
	{
		Array<int> ids;
		h.StrayPool(ids);
		string s = "pool:";
		for (int i = 0; i < ids.Size(); i++) s = s .. String.Format(" %d%s", ids[i], h.StrayUsed(ids[i]) ? "(used)" : "");
		return s;
	}

	// --- the player's controls ------------------------------------------------------------------------------------
	int fwd;
	uint btn;
	Vector2 walkGoal;
	bool walking;
	void Keys(int f = 0, uint b = 0) { fwd = f; btn = b; }
	void WalkTo(double x, double y) { walkGoal = (x, y); walking = true; }
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp) return;
		if (walking)
		{
			Vector2 d = walkGoal - mo.pos.xy;
			if (d.Length() < 6) { walking = false; Keys(); mo.vel.xy = (0, 0); }
			else { mo.angle = VectorAngle(d.x, d.y); fwd = d.Length() < 32 ? 0x800 : WALKKEY; }
		}
		if (!(fwd || btn)) return;
		pp.player.cmd.forwardmove = fwd;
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
	// a real USE at frame id from k in front of its door line, facing it
	void UseAt(Actor mo, int id, double k = 32) { PoseAt(mo, id, k); PressUse(mo); }
	// door d into the hand by script (where the taking itself is not what is tested)
	void Carry(AjarDoor d)
	{
		if (h.carried == d) return;
		if (h.carried) Info("Carry: " .. h.carried.Label() .. " was in the hand");
		if (d.frame) d = h.Unhang(d.frame);
		h.carried = d;
		d.carried = true;
		d.Hide();
	}
	// d hung in frame id by script
	void Put(AjarDoor d, int id)
	{
		if (h.carried == d) h.carried = null;
		if (d.frame) h.Unhang(d.frame);
		h.Hang(d, F(id));
	}
	// d leaning at (x, y), facing north, by script
	void Lean(AjarDoor d, double x, double y)
	{
		if (d.frame) h.Unhang(d.frame);
		if (h.carried == d) h.carried = null;
		d.carried = false;
		d.SetOrigin((x, y, FloorAt((x, y))), false);
		d.angle = 90;
		d.Show();
	}
	// d hung in frame id by the handler's own UseFrame (as a USE would), the player before it
	void HangIn(Actor mo, AjarDoor d, int id) { Carry(d); PoseAt(mo, id, 40); h.UseFrame(F(id), mo); }
	// walking: k in front of `from`, into it
	void Into(Actor mo, int from, double k = 48) { PoseAt(mo, from, k); Keys(WALKKEY); }
	bool CameOut(Actor mo, int to) { return mo && (mo.pos.xy - Mouth(to)).Length() < 320 && Past(to, mo.pos.xy) < 0 && Facing(mo, InAngle(to)); }
	// walk through `from` and check that the walker came out of `to` after n tics
	void Walk(Actor mo, string name, int from, int to, int n = 24)
	{
		if (At()) Into(mo, from);
		if (Seg(n) && tt == n - 1) { Keys(); mo.vel = (0, 0, 0); Check(name, CameOut(mo, to), String.Format("%s; %.1f in front of %d", Where(mo), -Past(to, mo.pos.xy), to)); }
	}
	// walk into `from` and check that the walker is stopped in front of it
	void Stopped(Actor mo, string name, int from, int n = 24)
	{
		if (At()) Into(mo, from);
		if (Seg(n) && tt == n - 1) { Keys(); mo.vel = (0, 0, 0); double p = Past(from, mo.pos.xy); Check(name, p < 0 && p > -40, String.Format("%s; %.1f in front of %d", Where(mo), -p, from)); }
	}

	Actor Make(class<Actor> cls, double x, double y, double ang = 0)
	{
		Actor a = Actor.Spawn(cls, (x, y, FloorAt((x, y))));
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
	}

	// --- the tic --------------------------------------------------------------------------------------------------
	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo || mo.FindInventory("BlankTestDone")) return;     // the level again after the test's end (see WorldUnloaded)
		tic++;
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			mode = CVar.GetCVar("ajar_autotest").GetInt();
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.args[1] == AjarBlank.BLANK1) b1 = d;
				else if (d.args[1] == AjarBlank.BLANK2) b2 = d;
				else if (d.args[1] == 1) red = d;
			}
			mo.player.cheats |= CF_GODMODE;
			if (mode != 4 && mode != 5) mo.player.cheats |= CF_NOTARGET;
			Info("start " .. Where(mo) .. "; " .. DoorS(b1) .. "; " .. DoorS(b2) .. "; " .. DoorS(red));
		}
		cur = 2;
		if (mode == 1) Views(mo);
		else if (mode == 2) Rule(mo);
		else if (mode == 3) Passes(mo);
		else if (mode == 4) TheWalk(mo);
		else if (mode == 5) LongWay(mo);
		Drive(mo);
	}

	override void WorldUnloaded(WorldEvent e)
	{
		let mo = players[consoleplayer].mo;
		if (!Testing() || !tic || (mo && mo.FindInventory("BlankTestDone"))) return;
		if (mode == 4 || mode == 5)
		{
			Check("levelEnds", h.wayOutBuilt, String.Format("at tic %d, next %s", tic, e.NextMap));
			Done(mode == 4 ? "blank" : "longWay");
		}
		else if (summary == "") Check("levelEndedEarly", false, String.Format("at tic %d", tic));
		// BLANK's next is BLANK: the test is not to start again. (ajar_autotest is a server cvar: set here, it changes
		// only after the next level has begun; the token goes with the player into it)
		CVar.FindCVar("ajar_autotest").SetInt(0);
		if (mo) mo.GiveInventory("BlankTestDone", 1);
	}

	// === MODE=1: views (set up at 10 + 70 n, posed at 20 + 70 n, checked at 45 + 70 n, a screenshot at 50 + 70 n) ====
	const NVIEWS = 15;
	void View(Actor mo, int n, double x, double y, double ang, string what, double pitch = 0)
	{
		if (tic == 20 + 70 * n) { Pose(mo, x, y, ang, pitch); Info(String.Format("view %d: %s; at (%.0f,%.0f) facing %.0f", n, what, x, y, ang)); }
		if (tic == 45 + 70 * n) Check(String.Format("view%d", n), (mo.pos.xy - (x, y)).Length() < 1, Where(mo) .. "; hand " .. (h.carried ? h.carried.Label() : "-"));
	}
	bool Set(int n) { return tic == 10 + 70 * n; }
	void Views(Actor mo)
	{
		View(mo, 0, 384, 420, 270, "B1 the two blanks leaning against the shop's south wall", 6);
		View(mo, 1, 160, 136, 270, "BLANK I leaning, close");
		View(mo, 2, 608, 136, 270, "BLANK II leaning, close");
		View(mo, 3, 384, 360, 90, "B2 frame 101 before the cut: an empty frame");
		if (Set(4)) { Carry(b1); Check("viewHandUncut", h.carried == b1 && AjarBlank.Uncut(b1), DoorS(b1)); }
		View(mo, 4, 384, 360, 90, "BLANK I in the hand, uncut (the status bar)");
		if (Set(5)) { h.UseFrame(F(101), mo); Check("viewCut101", SpentAt(101, b1) && h.carried == b1 && Walled(101, "AJBLK1"), SaidNow()); }
		View(mo, 5, 384, 400, 90, "B2 frame 101 after the cut: BLANK I's shut back; the door still in the hand");
		View(mo, 6, 384, 460, 90, "frame 101 after the cut, close");
		if (Set(7)) { HangIn(mo, b1, 105); Check("viewHung105", b1.frame == F(105) && LinkedTo(105, 101) && LinkedTo(101, 105), DoorS(b1)); }
		View(mo, 7, 1088, -330, 270, "B4 BLANK I hung at 105, from the pit: its leaf at the jamb, the shop through it");
		View(mo, 8, 1230, -400, 212, "B4 105 at a slant from the pit");
		View(mo, 9, 384, 330, 90, "B4 frame 101's opening, from the shop: the pit through it, no leaf there");
		View(mo, 10, 1136, 256, 0, "B5 frame 104 and its paint plate (VIOLET) before the cut");
		if (Set(11)) Carry(b2);
		View(mo, 11, 1136, 256, 0, "BLANK II in the hand before frame 104");
		if (Set(12)) { h.UseFrame(F(104), mo); Check("viewCut104Violet", SpentAt(104, b2) && b2.args[1] == 5 && Walled(104, "AJDR5"), SaidNow()); }
		View(mo, 12, 1136, 256, 0, "B5 frame 104 after the cut: VIOLET's shut back; the VIOLET door in the hand");
		if (Set(13)) { HangIn(mo, b2, 103); Check("viewVioletHung103", b2.frame == F(103) && LinkedTo(103, 104) && LinkedTo(104, 103), DoorS(b2)); }
		View(mo, 13, 1152, 330, 90, "B5 the VIOLET door hung at 103: its leaf, and 104 through it");
		View(mo, 14, 1136, 256, 0, "B5 frame 104's opening onto 103, no leaf there");
		if (tic == 20 + 70 * NVIEWS) mo.GiveInventory("Allmap", 1);
		View(mo, NVIEWS, 384, 256, 90, "the automap (the cfg opens it): BLANK I cut at 101 and hung at 105, VIOLET cut at 104 and hung at 103");
		if (tic == 50 + 70 * NVIEWS) Done("views");
	}

	// === MODE=2: the rule, B1 to B5 ===================================================================================
	// --- which colour's door a door is, where the game asks (AjarDoor.Colour) -------------------------------------------
	// the lamp of a route board for frame f: a wall of the lab (line id) dressed as lamp 1, lit GREEN, while it is asked
	string LampFor(int id, AjarFrame f)
	{
		Side s = L(id).sidedef[0];
		TextureID was = s.GetTexture(Side.mid);
		s.SetTexture(Side.mid, TexMan.CheckForTexture("AJR13", TexMan.Type_Any));
		h.Lamp(id, AjarHandler.FrameLamp(f));
		string n = TexMan.GetName(s.GetTexture(Side.mid));
		s.SetTexture(Side.mid, was);
		return n;
	}
	// the ambush causes 5..20 that the door in the hand is
	string Causes()
	{
		string s = "";
		for (int g = 5; g <= 20; g++) if (h.ColourTaken(g)) s = s .. (s.Length() ? " " : "") .. g;
		return s;
	}
	void Rule(Actor mo)
	{
		// B1: two blanks, leaning, uncut
		if (At())
		{
			Check("b1TwoBlanksLeaning", b1 && b2 && red && !b1.frame && !b2.frame && !b1.carried && !b2.carried && !b1.bInvisible && !b2.bInvisible,
				DoorS(b1) .. "; " .. DoorS(b2));
			Check("b1Uncut", AjarBlank.Uncut(b1) && AjarBlank.Uncut(b2) && b1.args[0] == 0 && b2.args[0] == 0, "");
			Check("b1Labels", b1.Label() == "BLANK I" && b2.Label() == "BLANK II", b1.Label() .. ", " .. b2.Label());
			Check("b1Look", Spr(b1) == "AJBI" && Spr(b2) == "AJBJ" && b1.glowR == AjarBlank.GLOW_R && b1.BackTex() == "AJBLK1" && b2.BackTex() == "AJBLK2",
				DoorS(b1) .. "; " .. DoorS(b2));
			// what the status bar draws for a door in the hand (AjarStatusBar: AjarBlank.Back for a blank)
			Check("b1HandPicture", AjarBlank.Back(b1) == "AJBLK1" && TexMan.CheckForTexture("AJBLK1", TexMan.Type_Any).IsValid()
				&& TexMan.CheckForTexture("AJBLK2", TexMan.Type_Any).IsValid(), "");
			Check("b1NotInTheStrayPool", PoolS() == "pool: 201", PoolS());
		}
		// picked up by a real USE: the first line
		if (At()) { Pose(mo, 160, 100, 270); PressUse(mo); }
		if (At())
		{
			Check("b1TakenSaysFirst", h.carried == b1 && b1.carried && b1.bInvisible && h.said == AjarBlank.FIRST, SaidNow());
			Check("b1NoColourNoCause", b1.Colour() == 0 && b2.Colour() == 0 && Causes() == "", String.Format("colours %d %d; causes '%s'", b1.Colour(), b2.Colour(), Causes()));
		}
		if (At()) { Pose(mo, 608, 100, 270); PressUse(mo); }
		if (At()) Check("b1CarriesOne", h.carried == b1 && !b2.carried && h.said == "You can only carry one door.", SaidNow());
		// B2 refused: a frame holding a door (RED hung at 102 by the test), and the brass frame, by script and by USE
		if (At()) { h.Hang(red, F(102)); UseAt(mo, 102); }
		if (At()) Check("b2RefusedOccupied", h.carried == b1 && AjarBlank.Uncut(b1) && red.frame == F(102) && F(102).door == red && h.said == AjarBlank.TAKES_EMPTY,
			SaidNow() .. "; " .. DoorS(b1) .. "; " .. DoorS(red));
		if (At()) { h.said = ""; PoseAt(mo, HOME, 40); h.UseFrame(F(HOME), mo); }
		if (At()) Check("b2RefusedBrassFrame", h.carried == b1 && AjarBlank.Uncut(b1) && !F(HOME).door && F(HOME).args[1] == RED_FAR && h.said == AjarBlank.WILL_NOT,
			SaidNow() .. "; " .. DoorS(b1));
		if (At()) { h.said = ""; UseAt(mo, HOME); }
		if (At()) Check("b2RefusedBrassFrameByUse", h.carried == b1 && AjarBlank.Uncut(b1) && !F(HOME).door && h.said == AjarBlank.WILL_NOT, SaidNow() .. "; " .. Where(mo));
		// the cut, by a real USE at 101
		if (At()) { Info("before the cut: " .. Line_(101)); UseAt(mo, 101); }
		if (At())
		{
			Check("b2CutSays", h.said == "The BLANK I door takes this frame for its far side, for good.\nHung in any other frame, it opens onto here.", SaidNow());
			Check("b2StaysInTheHand", h.carried == b1 && b1.carried && !b1.frame && b1.bInvisible, DoorS(b1));
			Check("b2FarSideIs101", b1.args[0] == 101 && b1.args[1] == AjarBlank.BLANK1 && !AjarBlank.Uncut(b1) && b1.Label() == "BLANK I", DoorS(b1));
			Check("b2FrameSpent", SpentAt(101, b1), String.Format("frame thing %d, spent %d", F(101) != null, AjarBlank.Spent(101) != null));
			Check("b2LineSolidWithItsBack", Walled(101, "AJBLK1"), Line_(101));
			Check("b2InTheStrayPoolNow", PoolS() == "pool: 101 201(used)", PoolS());
		}
		// B3: a spent frame takes no door, by real USE presses at its mouth: BLANK I in the hand, empty hands, RED,
		// the other (uncut) blank
		if (At()) { h.said = ""; UseAt(mo, 101); }
		if (At()) Check("b3SpentWithItsOwnDoor", h.said == "This frame is the BLANK I door's far side now.\nA far side takes no door." && h.carried == b1 && b1.args[0] == 101 && !b1.frame,
			SaidNow() .. "; " .. DoorS(b1));
		if (At()) { Lean(b1, 160, 40); h.said = ""; UseAt(mo, 101); }
		if (At()) Check("b3SpentEmptyHands", h.said == "This frame is the BLANK I door's far side now.\nA far side takes no door." && !h.carried, SaidNow());
		if (At()) { Carry(red); h.said = ""; UseAt(mo, 101); }
		if (At()) Check("b3SpentRefusesRed", Said("A far side takes no door.") && h.carried == red && !red.frame && Walled(101, "AJBLK1") && !F(102).door, SaidNow() .. "; " .. DoorS(red));
		if (At()) { Lean(red, 1184, -472); Carry(b2); h.said = ""; UseAt(mo, 101); }
		if (At()) Check("b3SpentRefusesTheOtherBlank", Said("A far side takes no door.") && h.carried == b2 && AjarBlank.Uncut(b2) && !b2.frame && SpentAt(101, b1),
			SaidNow() .. "; " .. DoorS(b2));
		if (At()) Check("b3NotAFrame", !F(101) && AjarBlank.Spent(101).says == 4, String.Format("said %d times", AjarBlank.Spent(101).says));
		// B4: hung at 105 by a real USE in the pit: open both ways
		if (At()) { Lean(b2, 608, 40); Carry(b1); h.said = ""; UseAt(mo, 105); }
		if (At())
		{
			Check("b4HungAt105", b1.frame == F(105) && F(105).door == b1 && !h.carried && !b1.carried && !b1.bInvisible, DoorS(b1));
			Check("b4SaysAlways", h.said == "The BLANK I door opens where it always opens.", SaidNow());
			Check("b4LinkedBothWays", LinkedTo(105, 101) && LinkedTo(101, 105), Line_(105) .. "; " .. Line_(101));
			Check("b4LeafAt105", (b1.pos.xy - Mouth(105)).Length() < 80 && Spr(b1) == "AJBI", String.Format("leaf at (%.0f,%.0f)", b1.pos.x, b1.pos.y));
			Check("b4FarSideUsed", h.StrayUsed(101), PoolS());
			// cut, hung and unpainted: no colour's door
			Check("b4NoColour", b1.Colour() == 0 && b1.Label() == "BLANK I" && b1.BackTex() == "AJBLK1", String.Format("colour %d", b1.Colour()));
			Check("b4LampUnlit", LampFor(107, F(105)) == "AJR10" && LampFor(107, F(106)) == "AJR10", LampFor(107, F(105)) .. ", an empty frame's " .. LampFor(107, F(106)));
			Check("b4NoPlaceInTheJigsaw", JigsawLock.Holds(F(105)) == -1 && JigsawLock.Holds(F(106)) == 0 && JigsawLock.RunOf(1, 2, -1, -1, 5, 6) == 2,
				String.Format("holds %d, an empty frame %d", JigsawLock.Holds(F(105)), JigsawLock.Holds(F(106))));
		}
		// walked through both ways (where the player lands: out of the other frame, facing out of it)
		Walk(mo, "b4WalkShopToPit", 101, 105);
		Walk(mo, "b4WalkPitToShop", 105, 101);
		// carried through: RED in the hand, from the pit into 105, out of 101
		if (At()) Carry(red);
		Walk(mo, "b4CarryRedPitToShop", 105, 101);
		if (At()) { Check("b4CarriedRedArrived", h.carried == red && Region(mo) == "shop", Where(mo)); Put(red, 102); }
		// taken down by a real USE: 105 empty, 101 shut again with BLANK I's back
		if (At()) UseAt(mo, 105);
		if (At()) Check("b4Unhinged", h.carried == b1 && !b1.frame && !F(105).door && h.said == "You unhinge the BLANK I door." && Walled(105, "AJFRAME") && Walled(101, "AJBLK1"),
			SaidNow() .. "; " .. Line_(105) .. "; " .. Line_(101));
		if (At()) Check("b4UnhungFarSideFree", InPool(101) && !h.StrayUsed(101) && b1.args[0] == 101, PoolS());
		Stopped(mo, "b4ShutAgain", 101);
		// hung again at 106, then at 102 (swapped for RED): still onto 101
		if (At()) UseAt(mo, 106);
		if (At()) Check("b4Again106", b1.frame == F(106) && LinkedTo(106, 101) && LinkedTo(101, 106) && Walled(105, "AJFRAME") && h.said == "The BLANK I door opens where it always opens.",
			SaidNow() .. "; " .. Line_(106));
		Walk(mo, "b4Walk106ToShop", 106, 101);
		if (At()) UseAt(mo, 106);
		if (At()) UseAt(mo, 102);
		if (At())
		{
			Check("b4SwappedInAt102", b1.frame == F(102) && h.carried == red && LinkedTo(102, 101) && LinkedTo(101, 102) && h.said == "You swap the RED door for the BLANK I one.",
				SaidNow() .. "; " .. Line_(102));
			Check("b4StillOnto101", b1.args[0] == 101 && Walled(106, "AJFRAME"), DoorS(b1));
		}
		Walk(mo, "b4Walk102To101", 102, 101);
		Walk(mo, "b4Walk101To102", 101, 102);
		if (At()) Put(red, 106);
		// B5: BLANK II cut at the painting frame 104 by a real USE: VIOLET from then on
		if (At()) { Carry(b2); Check("b5PlateThere", AjarBlank.PaintOf(104) == 5 && AjarBlank.PaintOf(103) == 0, ""); h.said = ""; UseAt(mo, 104); }
		if (At())
		{
			Check("b5CutSays", h.said == "The BLANK II door takes this frame, and its colour:\nit is the VIOLET door now, and opens onto here for good.", SaidNow());
			Check("b5Violet", b2.args[1] == 5 && b2.args[0] == 104 && b2.Label() == "VIOLET" && b2.Colour() == 5 && !AjarBlank.IsBlank(b2) && b2.BackTex() == "AJDR5"
				&& h.carried == b2, DoorS(b2));
			Check("b5VioletIsACause", Causes() == "15", "causes '" .. Causes() .. "'");
			Check("b5FrameSpentViolet", SpentAt(104, b2) && Walled(104, "AJDR5"), Line_(104));
		}
		if (At()) { h.said = ""; UseAt(mo, 104); }
		if (At()) Check("b5SpentSaysViolet", h.said == "This frame is the VIOLET door's far side now.\nA far side takes no door." && h.carried == b2, SaidNow());
		if (At()) UseAt(mo, 103);
		if (At())
		{
			Check("b5HungAt103", b2.frame == F(103) && LinkedTo(103, 104) && LinkedTo(104, 103) && h.said == "The VIOLET door opens where it always opens.", SaidNow() .. "; " .. Line_(103));
			Check("b5LampAndJigsawViolet", LampFor(107, F(103)) == "AJR15" && JigsawLock.Holds(F(103)) == 5, LampFor(107, F(103)) .. String.Format(", holds %d", JigsawLock.Holds(F(103))));
			Check("b5LooksViolet", Spr(b2) == "AJD5" && b2.glowR == 80 && !b2.bInvisible, DoorS(b2));
		}
		Walk(mo, "b5Walk103To104", 103, 104);
		Walk(mo, "b5Walk104To103", 104, 103);
		// both cut and hung at once, independent: BLANK I at 102 (onto 101), VIOLET at 103 (onto 104)
		if (At())
			Check("bothHungIndependent", b1.frame == F(102) && b2.frame == F(103) && LinkedTo(102, 101) && LinkedTo(101, 102) && LinkedTo(103, 104) && LinkedTo(104, 103),
				Line_(101) .. "; " .. Line_(102) .. "; " .. Line_(103) .. "; " .. Line_(104));
		Walk(mo, "bothWalk101To102", 101, 102);
		if (At()) UseAt(mo, 103);
		if (At()) Check("oneDownOtherStays", h.carried == b2 && !b2.frame && Walled(103, "AJFRAME") && Walled(104, "AJDR5") && b1.frame == F(102) && LinkedTo(102, 101) && LinkedTo(101, 102),
			Line_(101) .. "; " .. Line_(102) .. "; " .. Line_(103) .. "; " .. Line_(104));
		if (At()) UseAt(mo, 106);
		if (At()) Check("violetSwappedForRed", b2.frame == F(106) && h.carried == red && LinkedTo(106, 104) && LinkedTo(104, 106) && b1.frame == F(102) && LinkedTo(101, 102),
			SaidNow() .. "; " .. Line_(106));
		if (At()) Check("framesLeft", !F(101) && !F(104) && F(102) && F(103) && F(105) && F(106) && F(107) && F(108) && F(HOME), "");
		if (At()) Done("rule");
	}

	// === MODE=3: what passes ============================================================================================
	BlankDummy dummy;
	Actor rocket, walker, imp, lodger, lodger2;
	AjarDoor stray;
	int crossed;
	bool took;
	Array<int> blocked;
	void Passes(Actor mo)
	{
		// set up: BLANK I cut at 101, hung at 105 (the shop and the pit joined)
		if (At()) { Carry(b1); h.UseFrame(F(101), mo); HangIn(mo, b1, 105); Check("setUp", b1.args[0] == 101 && b1.frame == F(105) && LinkedTo(105, 101) && LinkedTo(101, 105), DoorS(b1)); }
		// a monster walks G to F (into 105 from the pit, out of 101 into the shop), and F to G
		MonsterWalk(mo, "monsterPitToShop", 105, 101);
		MonsterWalk(mo, "monsterShopToPit", 101, 105);
		// hitscans and rockets: from 160 before one end at a dummy 120 before the other, both ways
		Shot(mo, "hitscanShopToPit", 101, 105, false, true);
		Shot(mo, "rocketShopToPit", 101, 105, true, true);
		Shot(mo, "hitscanPitToShop", 105, 101, false, true);
		Shot(mo, "rocketPitToShop", 105, 101, true, true);
		// noise: the player's weapon noise in the pit, an imp asleep in the shop; with the blank hung, and with it down
		if (At()) Isolate(true);
		Noise(mo, "noiseThroughTheLink", true);
		if (At()) { Lean(b1, 160, 40); Check("blankDown", !b1.frame && Walled(101, "AJBLK1") && Walled(105, "AJFRAME"), Line_(101) .. "; " .. Line_(105)); }
		Noise(mo, "noiseNotWhenDown", false);
		if (At()) Isolate(false);
		Shot(mo, "hitscanNotWhenDown", 101, 105, false, false);
		Shot(mo, "rocketNotWhenDown", 101, 105, true, false);
		// a lodger: one that may use 101 only (spent) never knocks; one that may use 102 does (the control)
		if (At())
		{
			Pose(mo, 300, 300, 0);
			lodger = Make("AjarLodger", 200, 260);
			if (lodger) lodger.args[1] = 101;
			lodger2 = Make("AjarLodger", 200, 340);
			if (lodger2) lodger2.args[1] = 102;
		}
		if (Seg(240) && tt == 239)
		{
			let l1 = AjarLodger(lodger), l2 = AjarLodger(lodger2);
			Check("lodgerNotFromSpent101", l1 && l1.inside && !l1.hole && l1.health > 0, l1 ? String.Format("inside %d, hole %d, at (%.0f,%.0f)", l1.inside, l1.hole ? l1.hole.args[0] : 0, l1.pos.x, l1.pos.y) : "none");
			Check("lodgerControlFrom102", l2 && l2.hole && l2.hole.args[0] == 102, l2 ? String.Format("inside %d, hole %d, at (%.0f,%.0f)", l2.inside, l2.hole ? l2.hole.args[0] : 0, l2.pos.x, l2.pos.y) : "none");
			ClearMade();
		}
		// B6: a Stray door. BLANK I cut and leaning (hanging nowhere), RED hung at 106: 101 is free in the pool
		if (At())
		{
			Put(red, 106);
			stray = AjarDoor(Actor.Spawn("AjarDoor", (384, 200, 0)));
			stray.args[1] = AjarDoor.STRAY;
			Carry(stray);
			Check("strayPool101Free", PoolS() == "pool: 101 201(used)", PoolS());
			h.said = "";
			UseAt(mo, 102);
		}
		if (At()) Check("strayOntoTheCutFrame", stray && stray.frame == F(102) && stray.args[0] == 101 && LinkedTo(102, 101) && LinkedTo(101, 102), SaidNow() .. "; " .. DoorS(stray) .. "; " .. Line_(101));
		Walk(mo, "strayWalked102To101", 102, 101);
		Walk(mo, "strayWalked101To102", 101, 102);
		if (Seg(200) && tt == 199) Check("strayGoneBackShut", !stray && !F(102).door && Walled(101, "AJBLK1") && Walled(102, "AJFRAME"), Line_(101) .. "; " .. Line_(102));
		// with the blank hung (at 105) nothing in the pool is free: a Stray door has nowhere to open onto
		if (At())
		{
			Lean(b1, 1088, -440);
			HangIn(mo, b1, 105);
			stray = AjarDoor(Actor.Spawn("AjarDoor", (384, 200, 0)));
			stray.args[1] = AjarDoor.STRAY;
			Carry(stray);
			Check("strayPoolAllUsed", PoolS() == "pool: 101(used) 201(used)", PoolS());
			UseAt(mo, 102);
		}
		if (At()) Check("strayNotWhileHung", h.carried == stray && !stray.frame && h.said == "The STRAY door has nowhere to open onto here.", SaidNow());
		// ... and with RED leaning again, it opens onto RED's far side, not onto 101
		if (At()) { h.carried = null; Lean(red, 1184, -472); h.carried = stray; UseAt(mo, 102); }
		if (At()) Check("strayOntoRedNot101", stray.frame == F(102) && stray.args[0] == RED_FAR && LinkedTo(102, RED_FAR) && LinkedTo(101, 105) && LinkedTo(105, 101), SaidNow() .. "; " .. DoorS(stray));
		if (Seg(190) && tt == 189) Check("strayGoneAgain", !stray && LinkedTo(101, 105) && Walled(102, "AJFRAME"), Line_(101));
		// a thief never picks up an uncut blank: BLANK II leaning before it, BLANK I taken down and leaning in the pit
		// (out of its sight), the player watching
		ThiefAt(mo, "thiefLeavesTheUncutBlank", b2, 608, false);
		// the control: the cut BLANK I leaning there instead is taken
		ThiefAt(mo, "thiefTakesTheCutBlank", b1, 640, true);
		if (At()) Done("passes");
	}

	// a thief (one that stays on its side of every door) 70 north of door d, leaning at (x, 40)
	void ThiefAt(Actor mo, string name, AjarDoor d, double x, bool want)
	{
		if (At())
		{
			if (h.carried) Lean(h.carried, 1184, -472);
			if (want) { Lean(b2, 300, 40); Lean(d, x, 40); }
			else { Lean(b1, 1088, -440); Lean(d, x, 40); }
			Pose(mo, x, 330, 270);
			walker = Make("AjarThief", x, 110, 270);
			if (walker) walker.args[1] = 1;
			took = false;
			Info(name .. ": " .. DoorS(b1) .. "; " .. DoorS(b2) .. "; " .. DoorS(red));
		}
		if (Seg(210))
		{
			if (d.carried || d.frame) took = true;
			if (tt == 209)
			{
				let th = AjarThief(walker);
				Check(name, took == want, String.Format("taken %d; %s; thief %s, loot %s", took, DoorS(d), Where(walker), th && th.loot ? th.loot.Label() : "-"));
				if (th && th.loot) { AjarDoor l = th.loot; th.loot = null; Lean(l, x, 40); }
				ClearMade();
			}
		}
	}

	// test scaffolding: every two-sided line of the pit and of the sectors next to it blocks sound (soundblock: two
	// such lines stop a noise), so that the pit is heard elsewhere only through a frame's portal. Not the frames' own
	// lines (Link sets the portal line's)
	void Isolate(bool on)
	{
		if (!on)
		{
			for (int i = 0; i < blocked.Size(); i++) level.lines[blocked[i]].flags &= ~Line.ML_SOUNDBLOCK;
			blocked.Clear();
			return;
		}
		Sector pit = level.PointInSector((1184, -256));
		Array<Sector> near;
		near.Push(pit);
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (!l.backsector) continue;
			if (l.frontsector == pit && near.Find(l.backsector) == near.Size()) near.Push(l.backsector);
			if (l.backsector == pit && near.Find(l.frontsector) == near.Size()) near.Push(l.frontsector);
		}
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (!l.backsector || l.isLinePortal() || (l.GetID(0) >= 100 && l.GetID(0) < 300)) continue;
			if (near.Find(l.frontsector) == near.Size() && near.Find(l.backsector) == near.Size()) continue;
			if (l.flags & Line.ML_SOUNDBLOCK) continue;
			l.flags |= Line.ML_SOUNDBLOCK;
			blocked.Push(i);
		}
		Info(String.Format("isolated: %d sectors at the pit, %d lines made to block sound", near.Size(), blocked.Size()));
	}

	// a still zombie stepped across `from` (8 a tic) from 40 in front of it; it must come out of `to`
	void MonsterWalk(Actor mo, string name, int from, int to)
	{
		if (At())
		{
			ClearMade();
			if (from == 105) Pose(mo, 384, 200, 90); else Pose(mo, 1300, -200, 90);
			Vector2 p = Off(from, 40);
			walker = Make("BlankZombie", p.x, p.y, InAngle(from) + 180);
			crossed = 0;
		}
		if (Seg(16))
		{
			Strip(walker);
			if (walker)
			{
				Vector2 before = walker.pos.xy;
				walker.TryMove(before + Actor.AngleToVector(walker.angle, 8), 0);
				walker.vel = (0, 0, 0);
				if ((walker.pos.xy - before).Length() > 20) crossed++;
			}
			if (tt == 15)
			{
				Check(name, walker && crossed == 1 && CameOut(walker, to),
					String.Format("from %d: %s, crossings %d; %.1f in front of %d", from, Where(walker), crossed, walker ? -Past(to, walker.pos.xy) : 0, to));
				ClearMade();
			}
		}
	}

	// the player 160 in front of `from`, facing it, fires; a dummy 120 in front of `to`, on the line through both middles
	void Shot(Actor mo, string name, int from, int to, bool isRocket, bool want)
	{
		if (At())
		{
			ClearMade();
			PoseAt(mo, from, 160);
			Vector2 p = Off(to, 120);
			dummy = BlankDummy(Make("BlankDummy", p.x, p.y));
		}
		if (At())
		{
			if (!isRocket) mo.LineAttack(mo.angle, 8192, 0, 10, 'Hitscan', "BulletPuff");
			else
			{
				Vector2 p = mo.pos.xy + Actor.AngleToVector(mo.angle, 24);
				rocket = Actor.Spawn("Rocket", (p, mo.pos.z + 32));
				rocket.target = mo;
				rocket.angle = mo.angle;
				rocket.Vel3DFromAngle(rocket.Speed, mo.angle, 0);
			}
		}
		if (Seg(isRocket ? 40 : 2) && tt == (isRocket ? 39 : 1))
		{
			Check(name, dummy && (dummy.hits > 0) == want, String.Format("from %s through %d, the dummy 120 before %d: hits %d", Where(mo), from, to, dummy ? dummy.hits : -1));
			ClearMade();
		}
	}

	// the player in the pit makes a weapon's noise (SoundAlert, as A_FireBullets does); an imp asleep in the shop, its
	// back to frame 101
	void Noise(Actor mo, string name, bool want)
	{
		if (At())
		{
			ClearMade();
			Pose(mo, 1184, -300, 90);
			imp = Make("DoomImp", 200, 300, 270);
			Strip(imp);
		}
		if (At()) { mo.player.cheats &= ~CF_NOTARGET; mo.SoundAlert(mo); }
		if (Seg(30) && tt == 29)
		{
			bool heard = imp && imp.CurSector.SoundTarget != null, woke = imp && imp.target != null;
			mo.player.cheats |= CF_NOTARGET;
			Check(name, want ? heard && woke : !heard && !woke, String.Format("the imp in the shop: heard %d, woke %d; %s", heard, woke, Line_(101)));
			ClearMade();
			for (int i = 0; i < level.sectors.Size(); i++) level.sectors[i].SoundTarget = null;
		}
	}

	// === MODE=4: the walk, the intended answer by the player's own moves ===================================================
	// Go: walk to (x, y) in at most n tics; Front: to k in front of frame id; Use: a real press facing `ang`; UseF: a real
	// press at frame id; Ahead: walk on facing `ang` for n tics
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
	void TakeBlankAndDrop(Actor mo, bool cut)
	{
		Go(mo, 160, 100, 60);
		Use(mo, 270);
		if (At()) Check("tookBlankI", h.carried == b1 && h.said == AjarBlank.FIRST, SaidNow() .. "; " .. Where(mo));
		if (cut)
		{
			Front(mo, 101, 32, 80);
			UseF(mo, 101);
			if (At()) Check("cutAt101", h.carried == b1 && b1.args[0] == 101 && SpentAt(101, b1), SaidNow());
		}
		Go(mo, 700, 256, 80);
		Go(mo, 1080, 256, 70);
		if (At()) Check("upOnTheGallery", mo.pos.z >= 127, Where(mo));
		Go(mo, 1152, 48, 40);
		Ahead(mo, 270, 30);
		if (Seg(10) && tt == 9) Check("droppedIntoThePit", Region(mo) == "pit" && mo.pos.z < 1 && h.carried == b1, Where(mo) .. "; hand " .. (h.carried ? h.carried.Label() : "-"));
	}
	void ToTheBrassFrame(Actor mo, string from)
	{
		Go(mo, 384, 400, 40);
		Go(mo, 40, 400, 60);
		Go(mo, -576, 400, 90);
		Go(mo, -576, 576, 40);
		Front(mo, HOME, 40, 40);
		if (At()) Check(from .. "InTheNightRoomWithRed", Region(mo) == "night" && h.carried == red, Where(mo));
		UseF(mo, HOME);
		if (At()) Check(from .. "WayOutBuilt", red.frame == F(HOME) && h.wayOutBuilt && Said("That is the way out."), SaidNow());
		if (At()) Info(from .. ": into the way out");
		Ahead(mo, InAngle(HOME) + 180, 40);
		if (At()) Check(from .. "StillHere", false, "the level should have ended: " .. Where(mo));
	}
	void TheWalk(Actor mo)
	{
		if (At()) Check("start", Region(mo) == "shop" && (mo.pos.xy - (384, 96)).Length() < 1 && Facing(mo, 90), Where(mo));
		TakeBlankAndDrop(mo, true);
		Front(mo, 105, 32, 70);
		UseF(mo, 105);
		if (At()) Check("hungAt105", b1.frame == F(105) && LinkedTo(105, 101) && LinkedTo(101, 105) && !h.carried, SaidNow());
		Go(mo, 1184, -420, 40);
		Use(mo, 270);
		if (At()) Check("tookRed", h.carried == red, SaidNow());
		Front(mo, 105, 40, 40);
		Ahead(mo, InAngle(105) + 180, 30);
		if (At()) Check("throughBlankToTheShopWithRed", Region(mo) == "shop" && h.carried == red && (mo.pos.xy - Mouth(101)).Length() < 300, Where(mo));
		ToTheBrassFrame(mo, "walk");
	}

	// === MODE=5: the long way, after a "bad" cut in the pit ============================================================
	void LongWay(Actor mo)
	{
		if (At()) Check("start", Region(mo) == "shop", Where(mo));
		TakeBlankAndDrop(mo, false);
		Front(mo, 105, 32, 70);
		UseF(mo, 105);
		if (At()) Check("badCutAt105", h.carried == b1 && b1.args[0] == 105 && SpentAt(105, b1) && Walled(105, "AJBLK1"), SaidNow());
		Go(mo, 1184, -400, 40);                          // (round RED, leaning between 105 and 106)
		Front(mo, 106, 32, 40);
		UseF(mo, 106);
		if (At()) Check("blankHungAt106OntoThePit", b1.frame == F(106) && LinkedTo(106, 105) && LinkedTo(105, 106) && !h.carried, SaidNow());
		Go(mo, 1184, -420, 40);
		Use(mo, 270);
		if (At()) Check("tookRed", h.carried == red, SaidNow());
		Front(mo, 106, 32, 40);
		UseF(mo, 106);
		if (At()) Check("redSwappedInAt106", red.frame == F(106) && h.carried == b1 && LinkedTo(106, RED_FAR) && h.said == "You swap the BLANK I door for the RED one.", SaidNow());
		Front(mo, 106, 40, 20);
		Ahead(mo, InAngle(106) + 180, 30);
		if (At()) Check("throughRedToTheNightRoomWithTheBlank", Region(mo) == "night" && h.carried == b1, Where(mo));
		Go(mo, -576, 576, 60);
		Go(mo, -576, 400, 40);
		Go(mo, 40, 400, 90);
		Front(mo, 101, 32, 70);
		UseF(mo, 101);
		if (At()) Check("blankHungAt101OntoThePit", b1.frame == F(101) && LinkedTo(101, 105) && LinkedTo(105, 101) && !h.carried, SaidNow());
		Ahead(mo, InAngle(101) + 180, 30);
		if (At()) Check("through101IntoThePit", Region(mo) == "pit" && !h.carried, Where(mo));
		Go(mo, 1184, -400, 40);                          // (round RED, leaning between 105 and 106)
		Front(mo, 106, 32, 70);
		UseF(mo, 106);
		if (At()) Check("tookRedDown", h.carried == red && !F(106).door, SaidNow());
		Go(mo, 1184, -400, 40);
		Front(mo, 105, 40, 40);
		Ahead(mo, InAngle(105) + 180, 30);
		if (At()) Check("back105ToTheShopWithRed", Region(mo) == "shop" && h.carried == red, Where(mo));
		ToTheBrassFrame(mo, "longWay");
	}
}
