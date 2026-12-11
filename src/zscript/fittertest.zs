// The fitter's lab's tests (map FITTER: tools/map_fitter.py; the rules fitter.zs, blank.zs).
//   MAP=FITTER MODE=n tools/smoke.sh (TIMEOUT 400 on a busy machine)
//   1  views (screenshots, tools/smoke_FITTER_1.cfg: one at 50 + 70 n, the automap last)
//   2  R1 and R3 point by point: the patterns (empty hands, another door, the cut, plain and in colour, a far side
//      after), the three blanks (names, looks, all three cut and carried alike)
//   3  R2 and the stand: each bay takes its own door, a painted blank, an ordinary colour door of its colour and the
//      way-out door, refuses the others and an uncut blank; the stand's sentences (put, take, swap, an uncut blank,
//      VIOLET on it)
//   4  the walk: the intended answer from the start to the level's end by the player's own moves
//   5  a recovery: BLANK I carried down uncut into the lobby and left on the rack, the player out by the service
//      stair with empty hands, and the level finished all the same (the solver's way from there)
//   6  the ways by real movement: the three drops tried from below, the three squeezes with a door in hand (and two
//      with empty hands, the control)
// The building site (site.zs; PLAN.md, "The fitter's lab: the building site, a blank becomes a Stray door"):
//   7  BLANK IV and the site frame as built; the hoarding's squeeze both ways by real movement, with empty hands and
//      with a door; the call box's way out tried from outside before it is opened; the words at the site frame
//      (empty hands, a cut blank, VIOLET, RED); the pool: the call box alone with four far sides hanging nowhere,
//      and what it would be without the level's flag; the pool in use: a blank refused, still uncut
//   8  the made Stray door by the player's own moves: through the squeeze, BLANK IV off the trestle, hung in the site
//      frame (the words, a Stray door's kind, label and look, open onto the call box, 175 tics), through it, the
//      secret, the bolted door opened from inside, out by the porch's drop; the door gone at 175, the frame open
//      ground again; nothing comes back in by the way out
//   9  not stepping through: the door gone after 175 tics, him unharmed in front of it, the empty frame walked through
//      both ways; any blank does it (BLANK II); standing in the opening when it shuts (the game's own rule)
//   10 pictures (tools/smoke_FITTER_10.cfg: one at 50 + 70 n, the automap last)
// Ids: patterns 150 (the shop, plain), 151 (the hall, RED), 152 (the gallery, BLUE); bays 104 (the gallery, plain),
// 102 (the hall, BLUE), 105 (the ledge, RED); stands 301..303 (the ledge); 190 the brass frame (the night room),
// VIOLET's far side 205; the test's BLUE door's far side 202 (the vault's east wall). The site frame 160, BLANK IV at
// (528, -168), the call box's stray place 270, its bolted door (sector tag 41) at x 688..704, y 64..128.

class FitterTestDone : Inventory
{
	Default
	{
		+INVENTORY.UNDROPPABLE +INVENTORY.UNTOSSABLE
	}
}

class FitterTest : EventHandler
{
	const WALKKEY = 0x1900;
	const HOME = 190;
	int tic, cur, tt, checks, fails, mode;
	AjarHandler h;
	AjarDoor b1, b2, b3, b4, violet, blue;
	string summary;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "FITTER"; }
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
	AjarPattern Pat(int id)
	{
		let it = ThinkerIterator.Create("AjarPattern");
		AjarPattern p;
		while (p = AjarPattern(it.Next())) if (p.args[0] == id) return p;
		return null;
	}
	AjarFitterStand Stand(int tid)
	{
		let it = ThinkerIterator.Create("AjarFitterStand");
		AjarFitterStand s;
		while (s = AjarFitterStand(it.Next())) if (s.tid == tid) return s;
		return null;
	}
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
		double z = a.pos.z;
		if (p.x > 640 && p.x <= 704 && p.y >= 64 && p.y <= 128) return "porch";      // (the building site's: MODE 7 and up)
		if (p.x > 704 && p.x <= 960 && p.y >= 16 && p.y <= 176) return "callbox";
		if (p.x >= 64 && p.x <= 640 && p.y >= -560 && p.y < -16) return "site";
		if (p.x >= 352 && p.x <= 400 && p.y >= -16 && p.y < 0) return "squeeze";
		if (p.x >= -1104 && p.x <= -624 && p.y >= 256 && p.y <= 512) return "night";
		if (p.x >= -960 && p.x < -320 && p.y >= 160 && p.y < 256) return "nighthall";
		if (p.x >= -224 && p.x <= -32 && p.y >= -128 && p.y < 0) return "bench";
		if (p.x >= -320 && p.x <= 720 && p.y >= 0 && p.y <= 496) return "shop";
		if (p.x >= -320 && p.x <= 0 && p.y > 496 && p.y <= 1296) return "shop";                   // the stair, the roof, the steps
		if (p.x >= 0 && p.x <= 128 && p.y > 1232 && p.y <= 1296) return "shop";                   // the passage
		if (p.x >= 64 && p.x <= 112 && p.y > 1216 && p.y <= 1232) return "squeeze";
		if (p.x >= 0 && p.x <= 768 && p.y > 1024 && p.y <= 1296 && z >= 150) return "gallery";
		if (p.x >= -80 && p.x <= 768 && p.y >= 496 && p.y <= 1024 && z < 100) return "hall";
		if (p.x > 768 && p.x <= 784 && p.y >= 960 && p.y <= 1008) return "squeeze";
		if (p.x > 768 && p.x <= 1680 && p.y >= 512 && p.y <= 1056) return "lobby";
		if (p.x > 1600 && p.x <= 1872 && p.y >= 672 && p.y <= 928) return "vault";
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
		static const string n[] = { "AJBI", "AJBJ", "AJBQ", "AJBL", "AJBM", "AJBZ", "AJD1", "AJD2", "AJD5", "AJBV", "AJBX", "AJD7" };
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
	bool SpentAt(int id, AjarDoor d) { let s = AjarBlank.Spent(id); return !Pat(id) && !F(id) && s && s.owner == d && s.tid == id && s.pattern; }
	int SpriteNum(name n) { return Actor.GetSpriteIndex(n); }
	string Hand() { return h.carried ? h.carried.Label() : "-"; }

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
	// a real USE at frame or pattern id from k in front of its line, facing it
	void UseAt(Actor mo, int id, double k = 32) { PoseAt(mo, id, k); PressUse(mo); }
	// a real USE at stand tid, from 40 in front of its rail
	void UseStandAt(Actor mo, int tid)
	{
		let s = Stand(tid);
		Vector2 face = Actor.AngleToVector(s.angle);
		Vector2 p = s.pos.xy + face * 34;
		Pose(mo, p.x, p.y, s.angle + 180);
		PressUse(mo);
	}
	void Carry(AjarDoor d)
	{
		if (h.carried == d) return;
		if (h.carried) Info("Carry: " .. h.carried.Label() .. " was in the hand");
		if (d.frame) d = h.Unhang(d.frame);
		h.carried = d;
		d.carried = true;
		d.Hide();
	}
	void Lean(AjarDoor d, double x, double y)
	{
		if (d.frame) h.Unhang(d.frame);
		if (h.carried == d) h.carried = null;
		d.carried = false;
		d.SetOrigin((x, y, FloorAt((x, y))), false);
		d.angle = 90;
		d.Show();
	}
	// cut d at pattern id by script (as a USE would), d in the hand
	void CutAt(Actor mo, AjarDoor d, int id) { Carry(d); AjarFitter.UsePattern(h, Pat(id), mo); }
	void HangIn(Actor mo, AjarDoor d, int id) { Carry(d); PoseAt(mo, id, 40); h.UseFrame(F(id), mo); }
	void Into(Actor mo, int from, double k = 48) { PoseAt(mo, from, k); Keys(WALKKEY); }
	bool CameOut(Actor mo, int to) { return mo && (mo.pos.xy - Mouth(to)).Length() < 320 && Past(to, mo.pos.xy) < 0 && Facing(mo, InAngle(to)); }
	void Walk(Actor mo, string name, int from, int to, int n = 24)
	{
		if (At()) Into(mo, from);
		if (Seg(n) && tt == n - 1) { Keys(); mo.vel = (0, 0, 0); Check(name, CameOut(mo, to), String.Format("%s; %.1f in front of %d", Where(mo), -Past(to, mo.pos.xy), to)); }
	}

	// --- the tic --------------------------------------------------------------------------------------------------
	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo || mo.FindInventory("FitterTestDone")) return;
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
				else if (d.args[1] == AjarBlank.BLANK3) b3 = d;
				else if (d.args[1] == AjarBlank.BLANK4) b4 = d;
				else if (d.args[1] == 5) violet = d;
				else if (d.args[1] == 2) blue = d;
			}
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			Info("start " .. Where(mo) .. "; " .. DoorS(b1) .. "; " .. DoorS(b2) .. "; " .. DoorS(b3) .. "; " .. DoorS(b4) .. "; " .. DoorS(violet) .. "; " .. DoorS(blue));
		}
		cur = 2;
		if (mode == 1) Views(mo);
		else if (mode == 2) Rule(mo);
		else if (mode == 3) Bays(mo);
		else if (mode == 4) TheWalk(mo);
		else if (mode == 5) Recovery(mo);
		else if (mode == 6) Ways(mo);
		else if (mode == 7) SiteWays(mo);
		else if (mode == 8) MadeWalk(mo);
		else if (mode == 9) NotThrough(mo);
		else if (mode == 10) SiteViews(mo);
		Watch();
		Drive(mo);
	}

	override void WorldUnloaded(WorldEvent e)
	{
		let mo = players[consoleplayer].mo;
		if (!Testing() || !tic || (mo && mo.FindInventory("FitterTestDone"))) return;
		if (mode == 4 || mode == 5)
		{
			Check("levelEnds", h.wayOutBuilt, String.Format("at tic %d, next %s", tic, e.NextMap));
			Done(mode == 4 ? "walk" : "recovery");
		}
		else if (summary == "") Check("levelEndedEarly", false, String.Format("at tic %d", tic));
		CVar.FindCVar("ajar_autotest").SetInt(0);
		if (mo) mo.GiveInventory("FitterTestDone", 1);
	}

	// === MODE=1: views (set up at 10 + 70 n, posed at 20 + 70 n, checked at 45 + 70 n, a screenshot at 50 + 70 n) ====
	const NVIEWS = 18;
	void View(Actor mo, int n, double x, double y, double ang, string what, double pitch = 0)
	{
		if (tic == 20 + 70 * n) { Pose(mo, x, y, ang, pitch); Info(String.Format("view %d: %s; at (%.0f,%.0f) facing %.0f", n, what, x, y, ang)); }
		if (tic == 45 + 70 * n) Check(String.Format("view%d", n), (mo.pos.xy - (x, y)).Length() < 1, Where(mo) .. "; hand " .. Hand());
	}
	bool Set(int n) { return tic == 10 + 70 * n; }
	void Views(Actor mo)
	{
		View(mo, 0, 320, 300, 270, "the shop: BLANK I, II and III leaning on the south wall", 8);
		View(mo, 1, 300, 110, 0, "BLANK III leaning, close, from the side; pattern 150 at the far end");
		View(mo, 2, 520, 224, 0, "R1 pattern 150 (plain) and its tag, from the shop");
		View(mo, 3, 140, 640, 180, "R1 pattern 151 (RED) and its tag, from the hall");
		View(mo, 4, 480, 1100, 90, "R1 pattern 152 (BLUE) beside bay 104 (plain), from the gallery");
		View(mo, 5, 140, 864, 180, "R2 bay 102 (BLUE) and its plate, from the hall");
		View(mo, 6, 1460, 608, 0, "R2 bay 105 (RED) and the steel door, from the ledge");
		View(mo, 7, 640, 1100, 90, "R2 bay 104 (plain), close");
		View(mo, 8, -120, 1130, 0, "the roof's edge and the gallery below it, its railing and the drop gap into the hall", 14);
		View(mo, 9, 384, 640, 90, "the gallery over the hall, from the hall: the gap in its railing", -14);
		View(mo, 10, 560, 768, 0, "the hall's rail over the well, its gap; the ledge beyond", 8);
		View(mo, 11, 1300, 700, 90, "the fitters' rack: three stands on the ledge's north wall");
		View(mo, 12, 1320, 760, 180, "the well from the ledge: the open stair, the service stair to its squeeze", 14);
		View(mo, 13, -128, 220, 270, "the bench: the booth marked CLOCK, its switch");
		if (Set(14)) { CutAt(mo, b1, 150); Check("viewCut150", SpentAt(150, b1) && Walled(150, "AJBLK1"), SaidNow()); }
		View(mo, 14, 520, 224, 0, "R1 pattern 150 after BLANK I's cut: its shut back on the slate; the door in the hand");
		if (Set(15)) { Lean(b1, 96, 40); CutAt(mo, b3, 151); Check("viewCut151Red", b3.Label() == "RED" && Walled(151, "AJDR1"), SaidNow()); }
		View(mo, 15, 140, 640, 180, "R1 pattern 151 after BLANK III's cut: RED's back; the RED door in the hand");
		if (Set(16)) { HangIn(mo, b1, 104); Check("viewHung104", b1.frame == F(104) && LinkedTo(104, 150), DoorS(b1)); }
		View(mo, 16, 640, 1110, 90, "BLANK I (plain) hung in bay 104: the shop through it");
		if (Set(17)) { Carry(b2); AjarFitter.UseStand(h, Stand(301), mo); Check("viewOnStand", Stand(301).door == b2, DoorS(b2)); }
		View(mo, 17, 1136, 900, 90, "BLANK II (uncut) on stand 301");
		if (tic == 20 + 70 * NVIEWS) mo.GiveInventory("Allmap", 1);
		View(mo, NVIEWS, 384, 256, 90, "the automap (the cfg opens it)");
		if (tic == 50 + 70 * NVIEWS) Done("views");
	}

	// === MODE=2: R1 and R3 =============================================================================================
	void Rule(Actor mo)
	{
		// R3: three blanks, leaning, uncut, named and drawn each its own
		if (At())
		{
			Check("r3ThreeBlanksLeaning", b1 && b2 && b3 && !b1.frame && !b2.frame && !b3.frame && !b1.carried && !b3.carried && !b3.bInvisible,
				DoorS(b1) .. "; " .. DoorS(b2) .. "; " .. DoorS(b3));
			Check("r3Kind17", b3 && b3.args[1] == 17 && AjarBlank.BLANK3 == 17 && AjarBlank.IsBlank(b3) && AjarBlank.Uncut(b3), DoorS(b3));
			Check("r3Names", b1.Label() == "BLANK I" && b2.Label() == "BLANK II" && b3.Label() == "BLANK III" && AjarBlank.Name(b3) == "BLANK III" && h.blanks == 4,     // (four since the building site's BLANK IV)
				b1.Label() .. ", " .. b2.Label() .. ", " .. b3.Label() .. String.Format(", blanks %d", h.blanks));
			Check("r3Look", Spr(b1) == "AJBI" && Spr(b2) == "AJBJ" && Spr(b3) == "AJBQ" && b3.glowR == AjarBlank.GLOW_R && b3.BackTex() == "AJBLK3",
				DoorS(b3));
			Check("r3HandPicture", AjarBlank.Back(b3) == "AJBLK3" && TexMan.CheckForTexture("AJBLK3", TexMan.Type_Any).IsValid(), "");
			Check("r3NailedSprite", SpriteNum('AJBZ') > 0 && SpriteNum('AJBQ') > 0 && AjarBlank.Num(b3) == 3, String.Format("AJBZ %d, AJBQ %d", SpriteNum('AJBZ'), SpriteNum('AJBQ')));
		}
		// R1: the patterns as built: not frames, their lines walled with their outlines
		if (At())
		{
			Check("r1PatternsNotFrames", Pat(150) && Pat(151) && Pat(152) && !F(150) && !F(151) && !F(152) && Pat(150).tid == 150,
				String.Format("patterns %d %d %d", Pat(150) != null, Pat(151) != null, Pat(152) != null));
			Check("r1Outlines", Walled(150, "AJPN0") && Walled(151, "AJPN1") && Walled(152, "AJPN2"), Line_(150) .. "; " .. Line_(151) .. "; " .. Line_(152));
			Check("r1PatternArgs", Pat(150).args[1] == 0 && Pat(151).args[1] == 1 && Pat(152).args[1] == 2, "");
		}
		// empty hands, by real presses
		if (At()) { h.said = ""; UseAt(mo, 150); }
		if (At()) Check("r1EmptyHandsPlain", h.said == "A fitter's pattern.\nA blank is cut here." && !h.carried, SaidNow() .. "; " .. Where(mo));
		if (At()) { h.said = ""; UseAt(mo, 151); }
		if (At()) Check("r1EmptyHandsRed", h.said == "A fitter's pattern, marked RED.\nA blank is cut here.", SaidNow());
		if (At()) { h.said = ""; UseAt(mo, 152); }
		if (At()) Check("r1EmptyHandsBlue", h.said == "A fitter's pattern, marked BLUE.\nA blank is cut here.", SaidNow());
		// another door: VIOLET, the test's BLUE door: nothing hangs
		if (At()) { Carry(violet); h.said = ""; UseAt(mo, 150); }
		if (At()) Check("r1NothingHangsViolet", h.said == AjarFitter.NO_HANG && h.carried == violet && !violet.frame && Pat(150) && Walled(150, "AJPN0"),
			SaidNow() .. "; " .. DoorS(violet) .. "; " .. Line_(150));
		if (At()) { Lean(violet, 1800, 800); Carry(blue); h.said = ""; UseAt(mo, 152); }
		if (At()) Check("r1NothingHangsBlueAtBlue", h.said == AjarFitter.NO_HANG && h.carried == blue && !blue.frame && Pat(152), SaidNow());
		if (At()) Lean(blue, 2032, 704);
		// the cut, plain: BLANK I taken by a real USE, cut at 150 by a real USE
		if (At()) { Pose(mo, 96, 100, 270); PressUse(mo); }
		if (At()) Check("r1TakenSaysFirst", h.carried == b1 && h.said == AjarBlank.FIRST, SaidNow());
		if (At()) UseAt(mo, 150);
		if (At())
		{
			Check("r1CutPlainSays", h.said == "The BLANK I door is cut at this pattern, for good.\nHung in any frame, it opens onto here.", SaidNow());
			Check("r1CutPlainInHand", h.carried == b1 && b1.carried && !b1.frame && b1.bInvisible, DoorS(b1));
			Check("r1CutPlainStaysBlank", b1.args[0] == 150 && b1.args[1] == AjarBlank.BLANK1 && b1.Label() == "BLANK I" && !AjarBlank.Uncut(b1) && AjarFitter.Fitted(b1) == 0, DoorS(b1));
			Check("r1PatternSpent", SpentAt(150, b1), String.Format("pattern %d, spent %d", Pat(150) != null, AjarBlank.Spent(150) != null));
			Check("r1LineShowsItsBack", Walled(150, "AJBLK1"), Line_(150));
		}
		// once cut, a far side like any blank's: USE there says so, with the door and with empty hands
		if (At()) { h.said = ""; UseAt(mo, 150); }
		if (At()) Check("r1FarSideWithItsDoor", h.said == "This frame is the BLANK I door's far side now.\nA far side takes no door." && h.carried == b1 && b1.args[0] == 150, SaidNow());
		if (At()) Check("r1FarSideOnePress", AjarBlank.Spent(150).says == 1, String.Format("said %d times", AjarBlank.Spent(150).says));
		// a cut blank at another pattern: nothing
		if (At()) { h.said = ""; UseAt(mo, 151); }
		if (At()) Check("r1CutBlankNothingHangs", h.said == AjarFitter.NO_HANG && b1.args[0] == 150 && Pat(151) && Walled(151, "AJPN1") && h.carried == b1, SaidNow());
		if (At()) { Lean(b1, 96, 40); h.said = ""; UseAt(mo, 150); }
		if (At()) Check("r1FarSideEmptyHands", h.said == "This frame is the BLANK I door's far side now.\nA far side takes no door." && !h.carried, SaidNow());
		// the cut in colour: BLANK III at 151 (RED), by a real USE
		if (At()) { Carry(b3); h.said = ""; UseAt(mo, 151); }
		if (At())
		{
			Check("r1CutRedSays", h.said == "The BLANK III door is cut at this pattern, and takes its colour:\nit is the RED door now, and opens onto here for good.", SaidNow());
			Check("r1CutRed", b3.args[0] == 151 && b3.args[1] == 1 && b3.Label() == "RED" && b3.Colour() == 1 && !AjarBlank.IsBlank(b3) && b3.BackTex() == "AJDR1"
				&& h.carried == b3 && AjarFitter.Fitted(b3) == 1, DoorS(b3));
			Check("r1CutRedSpent", SpentAt(151, b3) && Walled(151, "AJDR1"), Line_(151));
		}
		if (At()) { h.said = ""; UseAt(mo, 151); }
		if (At()) Check("r1RedFarSideSays", h.said == "This frame is the RED door's far side now.\nA far side takes no door.", SaidNow());
		// BLANK II at 152 (BLUE)
		if (At()) { Lean(b3, 544, 40); Carry(b2); h.said = ""; UseAt(mo, 152); }
		if (At()) Check("r1CutBlue", b2.args[0] == 152 && b2.args[1] == 2 && b2.Label() == "BLUE" && SpentAt(152, b2) && Walled(152, "AJDR2")
			&& h.said == "The BLANK II door is cut at this pattern, and takes its colour:\nit is the BLUE door now, and opens onto here for good.", SaidNow() .. "; " .. DoorS(b2));
		// all three cut, all three carried and hung alike: BLANK I (plain) in bay 104, walked both ways; RED carried through it
		if (At()) { Lean(b2, 224, 40); Carry(b1); h.said = ""; UseAt(mo, 104); }
		if (At()) Check("r3PlainHungIn104", b1.frame == F(104) && LinkedTo(104, 150) && LinkedTo(150, 104) && h.said == "The BLANK I door opens where it always opens.",
			SaidNow() .. "; " .. Line_(104) .. "; " .. Line_(150));
		Walk(mo, "r1WalkGalleryToShop", 104, 150);
		Walk(mo, "r1WalkShopToGallery", 150, 104);
		if (At()) Carry(b3);
		Walk(mo, "r3CarryRedThroughBlankI", 150, 104);
		if (At()) Check("r3RedArrived", h.carried == b3 && Region(mo) == "gallery", Where(mo));
		if (At()) { Lean(b3, 544, 40); h.said = ""; UseAt(mo, 104); }
		if (At()) Check("r1Unhinged", h.carried == b1 && !F(104).door && Walled(150, "AJBLK1") && Walled(104, "AJFRAME"), SaidNow() .. "; " .. Line_(150));
		if (At()) Done("rule");
	}

	// === MODE=3: R2 and the stand ======================================================================================
	void Bays(Actor mo)
	{
		if (At()) Check("r2BaysAreFrames", F(104) && F(102) && F(105) && AjarFitter.IsBay(F(104)) && F(104).args[1] == 0 && F(102).args[1] == 2 && F(105).args[1] == 1
			&& F(104).args[4] == 12, "");
		// an uncut blank at a bay, empty and full: not cut
		if (At()) { Carry(b1); h.said = ""; UseAt(mo, 104); }
		if (At()) Check("r2UncutNotCut", h.said == AjarFitter.NOT_IN_A_BAY && AjarBlank.Uncut(b1) && h.carried == b1 && !F(104).door && F(104), SaidNow());
		// the stand: empty hands, an uncut blank put there, taken by USE at the door, put again, swapped for VIOLET
		if (At()) { Lean(b1, 96, 40); h.said = ""; UseStandAt(mo, 301); }
		if (At()) Check("standEmptySays", h.said == AjarFitter.STAND_EMPTY && Stand(301).emptyUses == 1, SaidNow() .. "; " .. Where(mo));
		if (At()) { Carry(b1); h.said = ""; UseStandAt(mo, 301); }
		if (At())
		{
			Check("standPutsUncut", h.said == "You lean the BLANK I door on the stand.\nThere it opens nothing." && !h.carried && Stand(301).door == b1 && !b1.carried
				&& !b1.bInvisible && AjarBlank.Uncut(b1) && (b1.pos.xy - Stand(301).pos.xy).Length() < 1 && Facing(b1, Stand(301).angle), SaidNow() .. "; " .. DoorS(b1));
		}
		if (At()) { h.said = ""; UseStandAt(mo, 301); }
		if (At()) Check("standTakes", h.said == "You take the BLANK I door off the stand." && h.carried == b1 && !Stand(301).door && Stand(301).takes == 1, SaidNow());
		if (At()) { h.said = ""; UseStandAt(mo, 301); }
		if (At()) { Carry(violet); h.said = ""; UseStandAt(mo, 301); }
		if (At())
		{
			Check("standSwaps", h.said == "You leave the VIOLET door on the stand\nand take the BLANK I door." && h.carried == b1 && Stand(301).door == violet
				&& !violet.carried && Stand(301).swaps == 1, SaidNow() .. "; " .. DoorS(violet));
			Check("standVioletOpensNothing", Walled(205, "AJDR5") && !h.wayOutBuilt, Line_(205));
		}
		if (At()) { h.said = ""; UseStandAt(mo, 302); }
		if (At()) Check("standSecondHoldsBlank", Stand(302).door == b1 && !h.carried, SaidNow());
		if (At()) { h.said = ""; UseStandAt(mo, 301); }
		if (At()) Check("standTakesViolet", h.carried == violet && !Stand(301).door && h.said == "You take the VIOLET door off the stand.", SaidNow());
		// the bays and VIOLET (the way-out door): it hangs in each, and makes no way out there
		if (At()) { h.said = ""; UseAt(mo, 104); }
		if (At()) Check("r2VioletIn104", violet.frame == F(104) && LinkedTo(104, 205) && !h.wayOutBuilt && h.said == "The VIOLET door opens where it always opens.", SaidNow());
		// the uncut blank at a full bay
		if (At()) { h.carried = null; let s = Stand(302); s.door = null; Carry(b1); h.said = ""; UseAt(mo, 104); }
		if (At()) Check("r2UncutNotCutFull", h.said == AjarFitter.NOT_IN_A_BAY && AjarBlank.Uncut(b1) && violet.frame == F(104), SaidNow());
		// the three cut: BLANK I at 150 (plain), BLANK II at 152 (BLUE), BLANK III at 151 (RED)
		if (At()) { CutAt(mo, b1, 150); Lean(b1, 96, 40); CutAt(mo, b2, 152); Lean(b2, 224, 40); CutAt(mo, b3, 151); Lean(b3, 544, 40);
			Check("setUpCut", b1.args[0] == 150 && b2.Label() == "BLUE" && b3.Label() == "RED", DoorS(b1) .. "; " .. DoorS(b2) .. "; " .. DoorS(b3)); }
		// bay 104 (plain), VIOLET in it: RED and BLUE refused, no swap; the plain blank swapped in
		if (At()) { Carry(b3); h.said = ""; UseAt(mo, 104); }
		if (At()) Check("r2PlainRefusesRed", h.said == "This bay is fitted for a plain door." && h.carried == b3 && violet.frame == F(104), SaidNow());
		if (At()) { Carry(b2); h.said = ""; UseAt(mo, 104); }
		if (At()) Check("r2PlainRefusesBlue", h.said == "This bay is fitted for a plain door." && h.carried == b2 && violet.frame == F(104), SaidNow());
		if (At()) { Lean(b2, 224, 40); Lean(b3, 544, 40); Carry(blue); h.said = ""; UseAt(mo, 104); }
		if (At()) Check("r2PlainRefusesOrdinaryBlue", h.said == "This bay is fitted for a plain door." && h.carried == blue, SaidNow());
		if (At()) { Lean(blue, 2032, 704); Carry(b1); h.said = ""; UseAt(mo, 104); }
		if (At()) Check("r2PlainTakesPlainBlank", b1.frame == F(104) && h.carried == violet && LinkedTo(104, 150) && h.said == "You swap the VIOLET door for the BLANK I one.", SaidNow());
		Walk(mo, "r2WalkThroughPlainBay", 104, 150);
		// bay 102 (BLUE): RED (painted), the plain blank, a Stray door refused; VIOLET, BLUE (painted), the ordinary BLUE taken
		if (At()) { Lean(violet, 1800, 800); Carry(b3); h.said = ""; UseAt(mo, 102); }
		if (At()) Check("r2BlueRefusesRed", h.said == "This bay is fitted for the BLUE door." && h.carried == b3 && !F(102).door, SaidNow());
		if (At()) { Lean(b3, 544, 40); Carry(b1); h.said = ""; UseAt(mo, 102); }
		if (At()) Check("r2BlueRefusesPlain", h.said == "This bay is fitted for the BLUE door." && h.carried == b1 && !F(102).door && b1.frame == null, SaidNow());
		if (At())
		{
			Lean(b1, 96, 40);
			let st = AjarDoor(Actor.Spawn("AjarDoor", (384, 200, 0)));
			st.args[1] = AjarDoor.STRAY;
			stray = st;
			Carry(st);
			h.said = "";
			UseAt(mo, 102);
		}
		if (At()) Check("r2BlueRefusesStray", h.said == "This bay is fitted for the BLUE door." && h.carried == stray && !stray.frame, SaidNow());
		if (At()) { h.carried = null; stray.Destroy(); Carry(b2); h.said = ""; UseAt(mo, 102); }
		if (At()) Check("r2BlueTakesPaintedBlue", b2.frame == F(102) && LinkedTo(102, 152) && !h.carried && h.said == "The BLUE door opens where it always opens.", SaidNow());
		Walk(mo, "r2WalkHallToGallery", 102, 152);
		if (At()) { Carry(violet); h.said = ""; UseAt(mo, 102); }
		if (At()) Check("r2BlueTakesVioletSwap", violet.frame == F(102) && h.carried == b2 && LinkedTo(102, 205), SaidNow());
		if (At()) { Lean(b2, 224, 40); Carry(blue); h.said = ""; UseAt(mo, 102); }
		if (At()) Check("r2BlueTakesOrdinaryBlue", blue.frame == F(102) && h.carried == violet && LinkedTo(102, 202) && LinkedTo(202, 102), SaidNow() .. "; " .. Line_(102));
		// bay 105 (RED): BLUE (painted) refused; RED (painted) taken; VIOLET swapped in
		if (At()) { Lean(violet, 1800, 800); Lean(blue, 2032, 704); Carry(b2); h.said = ""; UseAt(mo, 105); }
		if (At()) Check("r2RedRefusesBlue", h.said == "This bay is fitted for the RED door." && h.carried == b2 && !F(105).door, SaidNow());
		if (At()) { Lean(b2, 224, 40); Carry(b3); h.said = ""; UseAt(mo, 105); }
		if (At()) Check("r2RedTakesPaintedRed", b3.frame == F(105) && LinkedTo(105, 151) && LinkedTo(151, 105), SaidNow());
		Walk(mo, "r2WalkLobbyToHall", 105, 151);
		Walk(mo, "r2WalkHallToLobby", 151, 105);
		if (At()) { Carry(violet); h.said = ""; UseAt(mo, 105); }
		if (At()) Check("r2RedTakesVioletSwap", violet.frame == F(105) && h.carried == b3 && LinkedTo(105, 205) && !h.wayOutBuilt, SaidNow());
		if (At()) Done("bays");
	}
	AjarDoor stray;

	// === MODE=4: the walk ===============================================================================================
	// Go: walk to (x, y) in at most n tics; Front: to k in front of frame id; Use: a real press facing `ang`; UseF: a real
	// press at frame id; Ahead: walk on facing `ang` for n tics; Through: from 40 before frame id, walk into it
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
	void Through(Actor mo, int id, string to, int n = 60)
	{
		Front(mo, id, 40, n);
		Ahead(mo, InAngle(id) + 180, 16);
		if (At()) Check(String.Format("through%dTo_%s", id, to), Region(mo) == to, Where(mo) .. "; hand " .. Hand());
	}
	void Take(Actor mo, string name, AjarDoor d, double x, double y, double ang, int n)
	{
		Go(mo, x, y, n);
		Use(mo, ang);
		if (At()) Check(name, h.carried == d, SaidNow() .. "; " .. Where(mo));
	}
	// shop to the gallery: the stair, the roof, the drop
	void ShopToGallery(Actor mo, string name)
	{
		Go(mo, -192, 300, 120);
		Go(mo, -192, 470, 40);
		Go(mo, -192, 1060, 120);
		Go(mo, -160, 1120, 30);
		Go(mo, 80, 1120, 50);
		if (Seg(15) && tt == 14) Check(name .. "DroppedIntoGallery", Region(mo) == "gallery" && abs(mo.pos.z - 160) < 1, Where(mo) .. "; hand " .. Hand());
	}
	void GalleryToHall(Actor mo, string name)
	{
		Go(mo, 384, 1100, 80);
		Go(mo, 384, 980, 40);
		if (Seg(20) && tt == 19) Check(name .. "DroppedIntoHall", Region(mo) == "hall" && mo.pos.z < 1, Where(mo) .. "; hand " .. Hand());
	}
	void HallToLobby(Actor mo, string name)
	{
		Go(mo, 700, 768, 100);
		Go(mo, 830, 768, 40);
		if (Seg(25) && tt == 24) Check(name .. "DroppedIntoWell", Region(mo) == "lobby" && mo.pos.z < -191, Where(mo) .. "; hand " .. Hand());
	}
	void WellToLedge(Actor mo, string name)
	{
		Go(mo, 800, 600, 40);
		Go(mo, 800, 544, 30);
		Go(mo, 1080, 544, 70);
		if (At()) Check(name .. "UpOnTheLedge", Region(mo) == "lobby" && mo.pos.z > -1 && mo.pos.x > 1024, Where(mo));
	}
	void ToTheBrassFrame(Actor mo, string from)
	{
		Go(mo, -280, 208, 140);
		Go(mo, -840, 208, 100);
		Go(mo, -840, 384, 40);
		Front(mo, HOME, 40, 60);
		if (At()) Check(from .. "InTheNightRoomWithViolet", Region(mo) == "night" && h.carried == violet, Where(mo));
		UseF(mo, HOME);
		if (At()) Check(from .. "WayOutBuilt", violet.frame == F(HOME) && h.wayOutBuilt && Said("That is the way out."), SaidNow());
		Ahead(mo, InAngle(HOME) + 180, 40);
		if (At()) Check(from .. "StillHere", false, "the level should have ended: " .. Where(mo));
	}
	void PullTheSwitch(Actor mo, string name)
	{
		Go(mo, -128, 60, 160);
		Go(mo, -128, -90, 40);
		Use(mo, 270);
		if (Seg(70) && tt == 69)
		{
			Sector s = level.PointInSector((1608, 800));
			Check(name .. "SteelOpen", s.ceilingplane.ZAtPoint((1608, 800)) > 100, String.Format("the steel's ceiling %.0f", s.ceilingplane.ZAtPoint((1608, 800))));
		}
		Go(mo, -128, 60, 40);                            // out of the booth
	}
	void TheWalk(Actor mo)
	{
		if (At()) Check("start", Region(mo) == "shop" && (mo.pos.xy - (384, 96)).Length() < 1 && Facing(mo, 90), Where(mo));
		// BLANK I, cut at 150, over the roof into the gallery, hung in bay 104
		Take(mo, "tookBlankI", b1, 96, 100, 270, 80);
		Front(mo, 150, 32, 120);
		UseF(mo, 150);
		if (At()) Check("cutIAt150", b1.args[0] == 150 && SpentAt(150, b1) && h.carried == b1, SaidNow());
		ShopToGallery(mo, "blankI");
		Front(mo, 104, 32, 100);
		UseF(mo, 104);
		if (At()) Check("hungIIn104", b1.frame == F(104) && LinkedTo(104, 150), SaidNow());
		Through(mo, 104, "shop");
		// BLANK II through it, cut at 152 (BLUE), into the hall, hung in bay 102
		Take(mo, "tookBlankII", b2, 224, 100, 270, 100);
		Through(mo, 150, "gallery", 120);
		Front(mo, 152, 32, 60);
		UseF(mo, 152);
		if (At()) Check("cutIIAt152Blue", b2.Label() == "BLUE" && SpentAt(152, b2), SaidNow());
		GalleryToHall(mo, "blankII");
		Front(mo, 102, 32, 80);
		UseF(mo, 102);
		if (At()) Check("hungIIIn102", b2.frame == F(102) && LinkedTo(102, 152), SaidNow());
		// back to the shop through BLUE and BLANK I; the switch
		Through(mo, 102, "gallery");
		Through(mo, 104, "shop");
		PullTheSwitch(mo, "walk");
		// BLANK III through both, cut at 151 (RED), down into the lobby, hung in bay 105
		Take(mo, "tookBlankIII", b3, 544, 100, 270, 120);
		Through(mo, 150, "gallery", 120);
		Through(mo, 152, "hall");
		Front(mo, 151, 32, 80);
		UseF(mo, 151);
		if (At()) Check("cutIIIAt151Red", b3.Label() == "RED" && SpentAt(151, b3), SaidNow());
		HallToLobby(mo, "red");
		WellToLedge(mo, "red");
		Front(mo, 105, 32, 100);
		UseF(mo, 105);
		if (At()) Check("hungRedIn105", b3.frame == F(105) && LinkedTo(105, 151), SaidNow());
		// VIOLET out of the vault, up through RED, BLUE and BLANK I, to the brass frame
		Go(mo, 1560, 800, 60);
		Go(mo, 1740, 800, 40);
		Use(mo, 0);
		if (At()) Check("tookViolet", h.carried == violet && Region(mo) == "vault", SaidNow() .. "; " .. Where(mo));
		Go(mo, 1640, 800, 40);                           // back out through the steel
		Go(mo, 1540, 800, 40);
		Go(mo, 1540, 640, 60);
		Through(mo, 105, "hall");
		Through(mo, 102, "gallery");
		Through(mo, 104, "shop");
		ToTheBrassFrame(mo, "walk");
	}

	// === MODE=5: a recovery =============================================================================================
	void Recovery(Actor mo)
	{
		// BLANK I carried down uncut: the roof, the gallery, the hall, the well, up to the ledge, onto stand 301
		Take(mo, "tookBlankI", b1, 96, 100, 270, 80);
		ShopToGallery(mo, "uncut");
		GalleryToHall(mo, "uncut");
		HallToLobby(mo, "uncut");
		WellToLedge(mo, "uncut");
		Go(mo, 1136, 980, 60);
		Use(mo, 90);
		if (At()) Check("uncutOnTheRack", Stand(301).door == b1 && AjarBlank.Uncut(b1) && !h.carried, SaidNow());
		// out with empty hands: down the open stair, up the service stair, its squeeze, the wicket
		Go(mo, 1080, 544, 60);
		Go(mo, 800, 544, 50);
		Go(mo, 830, 700, 40);
		Go(mo, 1000, 920, 50);
		Go(mo, 1000, 984, 20);
		Go(mo, 800, 984, 60);
		Go(mo, 740, 984, 20);
		if (At()) Check("outByTheServiceStair", Region(mo) == "hall" && !h.carried, Where(mo));
		Go(mo, 152, 560, 120);
		Go(mo, 152, 440, 30);
		if (At()) Check("throughTheWicket", Region(mo) == "shop", Where(mo));
		// and the level finished all the same (the solver's way from here: tools/fitter_solve_check.py's PUZZLE)
		Take(mo, "tookBlankII", b2, 224, 100, 270, 100);
		Front(mo, 150, 32, 120);
		UseF(mo, 150);
		if (At()) Check("cutIIAt150", b2.args[0] == 150 && SpentAt(150, b2), SaidNow());
		ShopToGallery(mo, "plainII");
		Front(mo, 104, 32, 100);
		UseF(mo, 104);
		if (At()) Check("hungIIIn104", b2.frame == F(104), SaidNow());
		Through(mo, 104, "shop");
		PullTheSwitch(mo, "recovery");
		Take(mo, "tookBlankIII", b3, 544, 100, 270, 120);
		Through(mo, 150, "gallery", 120);
		Front(mo, 152, 32, 60);
		UseF(mo, 152);
		if (At()) Check("cutIIIAt152Blue", b3.Label() == "BLUE" && SpentAt(152, b3), SaidNow());
		GalleryToHall(mo, "blueIII");
		Front(mo, 102, 32, 80);
		UseF(mo, 102);
		if (At()) Check("hungIIIIn102", b3.frame == F(102), SaidNow());
		HallToLobby(mo, "empty");
		WellToLedge(mo, "empty");
		Go(mo, 1560, 800, 80);
		Go(mo, 1740, 800, 40);
		Use(mo, 0);
		if (At()) Check("tookViolet", h.carried == violet, SaidNow() .. "; " .. Where(mo));
		Go(mo, 1640, 800, 40);                           // back out through the steel
		Go(mo, 1540, 800, 40);
		Go(mo, 1540, 640, 60);
		Front(mo, 105, 32, 40);
		UseF(mo, 105);
		if (At()) Check("violetIn105", violet.frame == F(105) && LinkedTo(105, 205), SaidNow());
		Go(mo, 1136, 980, 80);
		Use(mo, 90);
		if (At()) Check("blankIOffTheRack", h.carried == b1 && !Stand(301).door, SaidNow());
		Through(mo, 105, "night", 100);
		Go(mo, -840, 384, 40);
		Go(mo, -840, 208, 40);
		Go(mo, -300, 208, 100);
		Go(mo, 100, 208, 60);
		ShopToGallery(mo, "uncutAgain");
		GalleryToHall(mo, "uncutAgain");
		Front(mo, 151, 32, 80);
		UseF(mo, 151);
		if (At()) Check("cutIAt151Red", b1.Label() == "RED" && SpentAt(151, b1), SaidNow());
		HallToLobby(mo, "redI");
		WellToLedge(mo, "redI");
		Front(mo, 105, 32, 100);
		UseF(mo, 105);
		if (At()) Check("redSwappedInFor105", b1.frame == F(105) && h.carried == violet && LinkedTo(105, 151), SaidNow());
		Through(mo, 105, "hall");
		Through(mo, 102, "gallery");
		Through(mo, 104, "shop");
		ToTheBrassFrame(mo, "recovery");
	}

	// === MODE=6: the ways by real movement ==============================================================================
	// from (x, y) facing `ang`, walk on for n tics by the player's own moves, with `d` in the hand (or none), and check
	// where that ends: `stay` the region it must still be in
	void Run(Actor mo, string name, double x, double y, double ang, AjarDoor d, string stay, int n = 50)
	{
		if (At())
		{
			if (h.carried && h.carried != d) Lean(h.carried, h.carried == violet ? 1800 : 2032, h.carried == violet ? 800 : 704);
			if (d) Carry(d);
			Pose(mo, x, y, ang);
			Keys(WALKKEY);
			start = mo.pos;
		}
		if (Seg(n) && tt == n - 1)
		{
			Keys();
			mo.vel = (0, 0, 0);
			Check(name, Region(mo) == stay, String.Format("%s; from %s (%.0f,%.0f,%.0f); hand %s", Where(mo), stay, start.x, start.y, start.z, Hand()));
		}
	}
	Vector3 start;
	void Ways(Actor mo)
	{
		// the three drops, tried from below
		Run(mo, "dropRoofNotFromGallery", 120, 1120, 180, null, "gallery");
		Run(mo, "dropGalleryNotFromHall", 384, 900, 90, null, "hall");
		Run(mo, "dropHallNotFromWell", 860, 768, 180, null, "lobby");
		// the three squeezes with a door in hand
		Run(mo, "squeezeGalleryRefusesDoor", 88, 1150, 90, violet, "gallery");
		Run(mo, "wicketHallRefusesDoor", 152, 600, 270, violet, "hall");
		Run(mo, "wicketShopRefusesDoor", 152, 400, 90, violet, "shop");
		Run(mo, "serviceSqueezeRefusesDoor", 800, 984, 180, violet, "lobby");
		if (At()) Info("after the squeezes with a door: " .. SaidNow());       // (the squeeze's own words: not this lab's to test)
		// the controls, empty hands: they pass
		if (At()) { Lean(violet, 1800, 800); }
		Run(mo, "wicketHallEmptyHands", 152, 600, 270, null, "shop");
		Run(mo, "serviceSqueezeEmptyHands", 800, 984, 180, null, "hall");
		Run(mo, "squeezeGalleryEmptyHands", 88, 1150, 90, null, "shop", 40);
		// and the drops downwards with a door (the walk does them too)
		Run(mo, "dropRoofIntoGalleryWithDoor", -160, 1120, 0, violet, "gallery", 60);
		Run(mo, "dropGalleryIntoHallWithDoor", 384, 1100, 270, violet, "hall", 40);
		Run(mo, "dropHallIntoWellWithDoor", 700, 768, 0, violet, "lobby", 40);
		if (At()) Done("ways");
	}

	// === the building site (MODE 7 and up) =============================================================================
	const SITE_FRAME = 160;
	const CALL = 270;
	AjarDoor madeDoor;                 // the door last made a Stray door at the site frame (watched: Watch)
	int madeAt, goneAt;            // the tics it was made and gone
	bool SiteOpen()
	{
		Line l = L(SITE_FRAME);
		return l && !(l.flags & (Line.ML_BLOCKING | Line.ML_BLOCKEVERYTHING)) && !l.getPortalDestination() && !l.sidedef[0].GetTexture(Side.mid).IsValid();
	}
	string PoolS()
	{
		Array<int> ids;
		h.StrayPool(ids);
		string s = "pool:";
		for (int i = 0; i < ids.Size(); i++) s.AppendFormat(" %d%s", ids[i], h.StrayUsed(ids[i]) ? "(used)" : "");
		return s;
	}
	double BoltTop() { Vector2 p = (696, 96); return level.PointInSector(p).ceilingplane.ZAtPoint(p); }
	bool BoltOpen() { return BoltTop() >= 32 + 56; }
	string Secrets() { return String.Format("secrets %d of %d", level.found_secrets, level.total_secrets); }
	void PutBack(AjarDoor d)
	{
		if (d == b1) Lean(d, 96, 40);
		else if (d == b2) Lean(d, 224, 40);
		else if (d == b3) Lean(d, 544, 40);
		else if (d == b4) Lean(d, 528, -168);
		else if (d == violet) Lean(d, 1800, 800);
		else if (d == blue) Lean(d, 2032, 704);
	}
	// as Run (MODE 6), the door in the hand before put back where it leant
	void RunS(Actor mo, string name, double x, double y, double ang, AjarDoor d, string stay, int n = 50)
	{
		if (At())
		{
			if (h.carried && h.carried != d) PutBack(h.carried);
			if (d) Carry(d);
			Pose(mo, x, y, ang);
			Keys(WALKKEY);
			start = mo.pos;
		}
		if (Seg(n) && tt == n - 1)
		{
			Keys();
			mo.vel = (0, 0, 0);
			Check(name, Region(mo) == stay, String.Format("%s; from (%.0f,%.0f,%.0f); hand %s", Where(mo), start.x, start.y, start.z, Hand()));
		}
	}
	void Watch()
	{
		if (madeDoor && madeDoor.IsStray() && !madeAt) madeAt = tic;
		if (madeAt && !goneAt && !madeDoor) goneAt = tic;
	}
	bool IsMadeStray(AjarDoor d) { return d && d.IsStray() && d.args[1] == AjarDoor.STRAY && d.Label() == "STRAY" && Spr(d) == "AJD7" && d.BackTex() == "AJDR7" && !d.bInvisible; }

	// === MODE=7: the site as built, its ways and its words =============================================================
	void SiteWays(Actor mo)
	{
		if (At())
		{
			Check("s0BlankIVLeaning", b4 && !b4.frame && !b4.carried && AjarBlank.Uncut(b4) && b4.args[1] == 19 && AjarBlank.BLANK4 == 19
				&& (b4.pos.xy - (528, -168)).Length() < 1, DoorS(b4));
			Check("s0BlankIVNameAndLook", b4.Label() == "BLANK IV" && AjarBlank.Name(b4) == "BLANK IV" && Spr(b4) == "AJBV" && b4.BackTex() == "AJBLK4"
				&& b4.glowR == AjarBlank.GLOW_R && h.blanks == 4 && TexMan.CheckForTexture("AJBLK4", TexMan.Type_Any).IsValid() && SpriteNum('AJBX') > 0,
				DoorS(b4) .. String.Format(", blanks %d", h.blanks));
			Check("s0SiteFrame", F(SITE_FRAME) && AjarSite.IsSite(F(SITE_FRAME)) && F(SITE_FRAME).args[4] == 19 && !F(SITE_FRAME).door, "");
			Check("s0FrameIsOpenGround", SiteOpen(), Line_(SITE_FRAME));
			Check("s0CallBoxShut", Walled(CALL, "AJDR7"), Line_(CALL));
			Check("s0OneSecret", level.total_secrets == 1 && level.found_secrets == 0, Secrets());
			Check("s0BoltShut", !BoltOpen(), String.Format("the bolted door's top %.0f", BoltTop()));
			Check("s0PoolFlag", AjarSite.PlacesOnly() && PoolS() == "pool: 270", PoolS());
		}
		// the hoarding's squeeze both ways, empty and with a door
		RunS(mo, "s1SqueezeInEmptyHands", 376, 60, 270, null, "site");
		RunS(mo, "s1SqueezeOutEmptyHands", 376, -80, 90, null, "shop");
		RunS(mo, "s1SqueezeRefusesBlankIFromOutside", 376, 60, 270, b1, "shop");
		RunS(mo, "s1SqueezeRefusesBlankIVFromInside", 376, -80, 90, b4, "site");
		if (At()) { PutBack(b4); Info("after the squeeze with a door: " .. SaidNow()); }
		// the call box's way out, from outside, before it is opened: walked at, and USE at the bolted door
		RunS(mo, "s2WayOutNotWalkedInFromShop", 600, 96, 0, null, "shop", 40);
		if (At()) { Pose(mo, 620, 96, 0); h.said = ""; PressUse(mo); }
		if (Seg(30) && tt == 29) Check("s2BoltNotOpenedFromOutside", !BoltOpen() && Region(mo) == "shop", String.Format("top %.0f; %s; %s", BoltTop(), Where(mo), SaidNow()));
		// the words at the site frame, by real presses: empty hands, a cut blank (plain), VIOLET, RED (a painted blank)
		if (At()) { h.said = ""; UseAt(mo, SITE_FRAME); }
		if (At()) Check("s3EmptyHands", h.said == AjarSite.EMPTY && h.said == "A door frame, and no room behind it." && !h.carried, SaidNow() .. "; " .. Where(mo));
		if (At()) { CutAt(mo, b1, 150); h.said = ""; UseAt(mo, SITE_FRAME); }
		if (At()) Check("s3CutBlankRefused", h.said == "There is no room behind this frame." && h.carried == b1 && b1.args[0] == 150 && !b1.frame && !F(SITE_FRAME).door && SiteOpen(),
			SaidNow() .. "; " .. DoorS(b1));
		if (At()) { PutBack(b1); Carry(violet); h.said = ""; UseAt(mo, SITE_FRAME); }
		if (At()) Check("s3VioletRefused", h.said == AjarSite.NO_ROOM && h.carried == violet && !violet.frame && !F(SITE_FRAME).door, SaidNow() .. "; " .. DoorS(violet));
		if (At()) { PutBack(violet); CutAt(mo, b3, 151); h.said = ""; UseAt(mo, SITE_FRAME); }
		if (At()) Check("s3RedRefused", h.said == AjarSite.NO_ROOM && h.carried == b3 && b3.Label() == "RED" && !F(SITE_FRAME).door && SiteOpen(), SaidNow() .. "; " .. DoorS(b3));
		// the pool: RED, BLUE, the plain blank and VIOLET hang nowhere; the call box alone. Without the flag, their far sides
		if (At())
		{
			PutBack(b3);
			Check("s4PoolIsTheCallBoxAlone", PoolS() == "pool: 270" && !b1.frame && !b3.frame && !blue.frame && !violet.frame, PoolS() .. "; " .. DoorS(b1) .. "; " .. DoorS(b3));
			let it = ThinkerIterator.Create("AjarStrayPlacesOnly");
			Actor f;
			while (f = Actor(it.Next())) f.Destroy();
		}
		if (At()) Check("s4WithoutTheFlag", PoolS() == "pool: 270 150 151 202 205" && !AjarSite.PlacesOnly(), PoolS());
		if (At()) { Actor.Spawn("AjarStrayPlacesOnly", (800, 150, 32)); Check("s4FlagAgain", PoolS() == "pool: 270", PoolS()); }
		// the pool in use (a Stray door the test hangs in the brass frame draws 270): a blank refused, and stays uncut
		if (At())
		{
			let st = AjarDoor(Actor.Spawn("AjarDoor", (384, 200, 0)));
			st.args[1] = AjarDoor.STRAY;
			st.carried = true;
			st.Hide();
			stray = st;
			h.Hang(st, F(HOME));
			Check("s5PoolInUse", st.frame == F(HOME) && st.args[0] == CALL && !h.StrayRoom(), PoolS() .. "; " .. DoorS(st));
		}
		if (At()) { Carry(b2); h.said = ""; UseAt(mo, SITE_FRAME); }
		if (At()) Check("s5BlankRefusedNowhereToOpen", h.said == "The BLANK II door has nowhere to open onto here." && h.carried == b2 && AjarBlank.Uncut(b2)
			&& b2.args[1] == AjarBlank.BLANK2 && !F(SITE_FRAME).door && SiteOpen(), SaidNow() .. "; " .. DoorS(b2));
		if (At()) { h.StrayShut(stray); PutBack(b2); Check("s5PoolFreeAgain", h.StrayRoom() && Walled(CALL, "AJDR7") && PoolS() == "pool: 270", PoolS()); }
		if (At()) Done("siteWays");
	}

	// === MODE=8: the made Stray door, by the player's own moves =========================================================
	void MadeWalk(Actor mo)
	{
		if (At()) Check("m0Start", Region(mo) == "shop" && level.found_secrets == 0, Where(mo) .. "; " .. Secrets());
		Go(mo, 376, 60, 60);
		Go(mo, 376, -60, 60);
		if (At()) Check("m1IntoTheSite", Region(mo) == "site" && !h.carried, Where(mo));
		Go(mo, 528, -110, 80);
		Use(mo, 270);
		if (At()) Check("m1TookBlankIV", h.carried == b4 && h.said == AjarBlank.FIRST && AjarBlank.Uncut(b4), SaidNow() .. "; " .. Where(mo));
		Go(mo, 470, -150, 40);
		Front(mo, SITE_FRAME, 40, 80);
		if (At()) { madeDoor = b4; Check("m1AtTheFrame", Region(mo) == "site" && h.carried == b4, Where(mo)); }
		UseF(mo, SITE_FRAME);
		if (At())
		{
			Check("m2Words", h.said == "The BLANK IV door is cut where no room was built.\nIt belongs nowhere: it is a STRAY door now.\nThe STRAY door opens onto somewhere. It will not stay.", SaidNow());
			Check("m2IsAStrayDoor", IsMadeStray(b4) && !AjarBlank.IsBlank(b4) && b4.Colour() == 7 && b4.Stuck(), DoorS(b4));
			Check("m2HangsOpenOntoTheCallBox", b4.frame == F(SITE_FRAME) && F(SITE_FRAME).door == b4 && b4.args[0] == CALL && LinkedTo(SITE_FRAME, CALL) && LinkedTo(CALL, SITE_FRAME)
				&& !h.carried, Line_(SITE_FRAME) .. "; " .. Line_(CALL));
			Check("m2LongestTime", b4.strayTics >= AjarHandler.STRAY_TICS - 2 && b4.strayTics <= AjarHandler.STRAY_TICS, String.Format("%d tics", b4.strayTics));
		}
		if (At()) { h.said = ""; PressUse(mo); }
		if (At()) Check("m2NobodyTakesItDown", h.said == "The STRAY door is already on its way.\nNobody takes it down now." && b4 && b4.frame, SaidNow());
		// through it: into the call box, the secret counted
		Ahead(mo, 270, 30);
		if (At()) Check("m3ThroughIntoTheCallBox", Region(mo) == "callbox" && level.found_secrets == 1, Where(mo) .. "; " .. Secrets());
		// out: the bolted door from inside, the porch, the drop into the shop
		Go(mo, 740, 96, 30);
		Use(mo, 180);
		if (Seg(26) && tt == 25) Check("m4BoltOpenedFromInside", BoltOpen(), String.Format("top %.0f; %s", BoltTop(), Where(mo)));
		Go(mo, 664, 96, 30);
		Go(mo, 600, 96, 30);
		if (At()) Check("m4OutIntoTheShop", Region(mo) == "shop" && mo.pos.z < 1, Where(mo) .. String.Format("; the STRAY door %s at t=%d (made at %d)", b4 ? "still open" : "gone", tic, madeAt));
		// the door shuts at 175 tics and is gone; the frame open ground again; the call box shut
		if (Seg(60) && tt == 59)
		{
			Check("m5GoneAt175", goneAt && goneAt - madeAt >= 174 && goneAt - madeAt <= 177, String.Format("made at %d, gone at %d: %d tics", madeAt, goneAt, goneAt - madeAt));
			Check("m5FrameEmptyAndOpen", !F(SITE_FRAME).door && SiteOpen() && Walled(CALL, "AJDR7"), Line_(SITE_FRAME) .. "; " .. Line_(CALL));
			Check("m5Said", h.said == "The STRAY door is gone.", SaidNow());
		}
		// nothing comes back in by the way out, with empty hands or with a door; the bolted door stays open
		RunS(mo, "m6NotBackInEmptyHands", 600, 96, 0, null, "shop", 40);
		RunS(mo, "m6NotBackInWithADoor", 600, 96, 0, b1, "shop", 40);
		if (At()) Check("m6BoltStaysOpen", BoltOpen() && level.found_secrets == 1, String.Format("top %.0f; %s", BoltTop(), Secrets()));
		if (At()) Done("made");
	}

	// === MODE=9: not stepping through; any blank; standing in the opening ===============================================
	int health0;
	void NotThrough(Actor mo)
	{
		if (At()) { Carry(b4); PoseAt(mo, SITE_FRAME, 64); health0 = mo.health; madeDoor = b4; }
		UseF(mo, SITE_FRAME);
		if (At()) Check("n1Made", IsMadeStray(b4) && LinkedTo(SITE_FRAME, CALL), SaidNow());
		if (Seg(160) && tt == 159) Check("n1StillOpenAt160", b4 && b4.frame && LinkedTo(SITE_FRAME, CALL), String.Format("%d tics left", b4 ? b4.strayTics : -1));
		if (Seg(30) && tt == 29)
		{
			Check("n2GoneAfter175", !b4 && goneAt && goneAt - madeAt >= 174 && goneAt - madeAt <= 177 && !F(SITE_FRAME).door && SiteOpen(),
				String.Format("made at %d, gone at %d", madeAt, goneAt));
			Check("n2UnharmedOutside", mo.health == health0 && Region(mo) == "site" && (mo.pos.xy - Off(SITE_FRAME, 64)).Length() < 1 && level.found_secrets == 0,
				String.Format("health %d (was %d); %s; %s", mo.health, health0, Where(mo), Secrets()));
		}
		// the empty frame is open ground: walked through from the front to behind the wall and back
		if (At()) PoseAt(mo, SITE_FRAME, 48);
		Ahead(mo, 270, 20);
		if (At()) Check("n3WalkedThroughTheEmptyFrame", Region(mo) == "site" && mo.pos.y < -330 && abs(mo.pos.x - 376) < 20, Where(mo));
		Ahead(mo, 90, 20);
		if (At()) Check("n3AndBack", Region(mo) == "site" && mo.pos.y > -300, Where(mo));
		// any blank: BLANK II brought by the test
		if (At()) { madeAt = goneAt = 0; Carry(b2); madeDoor = b2; h.said = ""; UseAt(mo, SITE_FRAME); }
		if (At()) Check("n4AnyBlank", IsMadeStray(b2) && b2.args[0] == CALL && h.said.IndexOf("The BLANK II door is cut where no room was built.") == 0, SaidNow() .. "; " .. DoorS(b2));
		// the open STRAY door walked at from behind the wall: the line's back is no way into the call box
		if (At()) Pose(mo, 376, -380, 90);
		Ahead(mo, 90, 14);
		if (At())
		{
			Info(String.Format("walked at the open STRAY door from behind: %s; %s", Where(mo), Secrets()));
			Check("n4FromBehindNotIntoTheCallBox", Region(mo) == "site" && level.found_secrets == 0 && b2 && b2.frame, Where(mo));
		}
		// standing in the opening when it shuts: his centre 6 in front of the frame's line, his body across it
		if (At()) { Pose(mo, 376, -314, 270); health0 = mo.health; }
		if (Seg(190) && tt == 189)
		{
			Info(String.Format("standing in the opening when it shut (made at %d, gone at %d): health %d (was %d), %s", madeAt, goneAt, mo.health, health0, Where(mo)));
			Check("n5StandingInTheOpeningIsCut", mo.health <= 0, String.Format("health %d", mo.health));
		}
		if (At()) Done("notThrough");
	}

	// === MODE=10: pictures (as MODE 1: set up at 10 + 70 n, posed at 20 + 70 n, a screenshot at 50 + 70 n) =============
	const NSITE = 14;
	void SiteViews(Actor mo)
	{
		View(mo, 0, 376, 200, 270, "the site from the shop through the hoarding's gap");
		View(mo, 1, 376, 30, 270, "the gap, close: the frame beyond it");
		View(mo, 2, 376, -150, 270, "the frame from the front: the plate, the courses, the ground behind seen through it");
		View(mo, 3, 440, -200, 270, "the plate ROOM 14 / NOT BUILT, close", -4);
		View(mo, 4, 376, -480, 90, "the frame from behind: the hoarding seen through it");
		View(mo, 5, 590, -60, 236, "BLANK IV on the trestle", 8);
		View(mo, 6, 604, -250, 135, "the trestle from its end: legs, the board", 8);
		View(mo, 7, 110, -240, 340, "the wall's west course and the pier, from the side");
		if (Set(8)) { Carry(b4); madeDoor = b4; PoseAt(mo, SITE_FRAME, 40); h.UseFrame(F(SITE_FRAME), mo); Check("viewMade", IsMadeStray(b4) && LinkedTo(SITE_FRAME, CALL), SaidNow()); }
		View(mo, 8, 376, -190, 270, "BLANK IV turned STRAY, open in the frame: the call box seen through it");
		View(mo, 9, 376, -470, 90, "the STRAY door from behind the wall");
		View(mo, 10, 880, 96, 180, "the call box from its stray place: the soul sphere, the bolted door");
		View(mo, 11, 870, 96, 180, "the way out from inside: the bolted door");
		View(mo, 12, 560, 96, 0, "the way out from outside: the porch's step, the bolted door shut");
		if (Set(13)) level.ExecuteSpecial(11 /* Door_Open */, null, null, false, 41, 64);
		View(mo, 13, 560, 96, 0, "the way out from outside, opened: the call box beyond the porch");
		if (tic == 20 + 70 * NSITE) mo.GiveInventory("Allmap", 1);
		View(mo, NSITE, 376, -300, 90, "the automap (the cfg opens it)");
		if (tic == 50 + 70 * NSITE) Done("siteViews");
	}
}
