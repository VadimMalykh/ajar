// The 64 Flip's lab's tests (map FLIP: tools/map_flip.py; the door flip.zs; PLAN.md, "The Flip as an ordinary door: the
// lab FLIP (built 2026-12-11)").
//   MAP=FLIP MODE=n tools/smoke.sh (TIMEOUT 400 or more on a busy machine)
//   1  the rule, by real USE presses and real walks: leaning at the start, next YELLOW, both sides walls; taken; hung
//      in 101 onto YELLOW, walked through and back; taken down (nothing changes but the pointer); hung in 102 onto
//      PINK (the count, not the frame); walked; while it hangs nothing changes; swaps with RED both ways (a swap in
//      turns it); in the brass frame a door like any other; RED there the way out
//   2  the level by the player's moves: the locked door shut without key 3; the Flip hung twice before the lever, the
//      cage shut and the key out of reach; then the solver's answer: YELLOW, the lever (the gate opens and stays
//      open), PINK, key 3, the locked door open, RED in the brass frame, the level's end
//   3  save and load (tools/smoke_FLIP_3.cfg saves when ajar_flipsave is 1 and loads when ajar_flipload is 1, as the
//      flip lab's MODE 12): hung twice, saved, turned once more, loaded: the saved state; hung again it turns on
//   4  the imp in A: woken by a shot; with the Flip down and onto B it stays in A and the pane stops its fireballs; with
//      the Flip onto A it comes through into the hall
//   5  views (screenshots, tools/smoke_FLIP_5.cfg: one at 50 + 70 n, the automap last)
// Ids: frames 101 (the hall's north wall), 102 (its east wall), 190 the brass frame (the night room); far sides 204
// YELLOW (room A), 206 PINK (room B), 201 RED (the night room). The lever's line 681, the gate's mouth 682, the panes
// 683 (A) and 684 (B), the locked door's mouth 685; the gate's sector tag 68.

class FlipTestDone : Inventory
{
	Default
	{
		+INVENTORY.UNDROPPABLE +INVENTORY.UNTOSSABLE
	}
}

class FlipTest : EventHandler
{
	const WALKKEY = 0x1900;
	const HOME = 190;
	const YEL = 204;
	const PNK = 206;
	const RED_FAR = 201;
	const LEVER = 681;
	const SHUT_LINE = 682;
	const PANE_A = 683;
	const PANE_B = 684;
	const DOOR3 = 685;
	const CAGE_TAG = 68;
	int tic, cur, tt, checks, fails, mode;
	AjarHandler h;
	AjarDoor flip, red;
	Array<Actor> own;          // the level's own monster (the imp in A)
	string summary;
	int walkStep;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "FLIP"; }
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
	Vector2 Off(int id, double k, double side = 0) { Line l = L(id); return Mouth(id) + Inward(id) * k + (l.v2.p - l.v1.p).Unit() * side; }
	double InAngle(int id) { Vector2 n = Inward(id); return VectorAngle(n.x, n.y); }
	double Past(int id, Vector2 p) { return -((p - Mouth(id)) dot Inward(id)); }
	bool Facing(Actor a, double ang) { return abs(Actor.DeltaAngle(a.angle, ang)) < 1; }
	string RegionAt(Vector3 p)
	{
		if (p.x >= 0 && p.x <= 960 && p.y >= -16 && p.y < 576 && p.z < 30) return "hall";     // (its recesses and window sills; A and B begin at 576)
		if (p.x >= 64 && p.x <= 352 && p.y >= 576 && p.y <= 900) return "a";
		if (p.x >= 704 && p.x <= 864 && p.y >= 672 && p.y <= 832) return "cage";
		if (p.x >= 544 && p.x <= 864 && p.y >= 576 && p.y <= 900) return "b";
		if (p.x >= 416 && p.x <= 480 && p.y >= -448 && p.y < -16) return "corridor";
		if (p.x >= 224 && p.x <= 672 && p.y >= -704 && p.y <= -448) return "night";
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
	string Lines() { return Line_(101) .. "; " .. Line_(102) .. "; " .. Line_(HOME) .. "; " .. Line_(YEL) .. "; " .. Line_(PNK) .. "; " .. Line_(RED_FAR); }
	string Spr(Actor a)
	{
		static const string n[] = { "AJFF", "AJFL", "AJFY", "AJFZ", "AJD1" };
		for (int i = 0; i < n.Size(); i++) if (a.sprite == Actor.GetSpriteIndex(n[i])) return n[i];
		return "other";
	}
	string DoorS(AjarDoor d)
	{
		if (!d) return "none";
		return String.Format("%s: args %d %d %d %d %d, frame %d, carried %d (hand %d), %s, sprite %s, glow %d, back %s, A %d B %d next %d side %d hangs %d",
			d.Label(), d.args[0], d.args[1], d.args[2], d.args[3], d.args[4], d.frame ? d.frame.args[0] : 0, d.carried, h.carried == d,
			d.bInvisible ? "hidden" : "shown", Spr(d), d.glowR, d.BackTex(), d.flipA, d.flipB, d.flipNext, d.flipSide, d.flipHangs);
	}
	string FlipS() { return DoorS(flip); }
	bool LinkedTo(int id, int to) { Line l = L(id); Line d = l ? l.getPortalDestination() : null; return d && d.GetID(0) == to && !(l.flags & Line.ML_BLOCKING); }
	bool Walled(int id, string mid) { Line l = L(id); return l && (l.flags & Line.ML_BLOCKING) && !l.getPortalDestination() && TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) ~== mid; }
	bool Said(string w) { return h.said.IndexOf(w) >= 0; }
	string SaidNow() { return "said: " .. h.said; }
	string Hand() { return h.carried ? h.carried.Label() .. (AjarFlip.IsFlip(h.carried) ? " " .. AjarFlip.Hand(h.carried) : "") : "-"; }
	// the cage's gate (a steel door, sector tag CAGE_TAG): how far up
	double CageUp()
	{
		let it = level.CreateSectorTagIterator(CAGE_TAG);
		int i = it.Next();
		if (i < 0) return -1;
		Sector s = level.sectors[i];
		return s.CenterCeiling() - s.CenterFloor();
	}
	string LeverTex() { return TexMan.GetName(L(LEVER).sidedef[0].GetTexture(Side.mid)); }
	bool HasKey3(Actor mo) { return mo.FindInventory("AjarKey3") != null; }
	string Keys3(Actor mo)
	{
		string s = "";
		for (Inventory i = mo.Inv; i; i = i.Inv) if (i is "Key" || i.GetClassName() == 'AjarKey3') s = s .. i.GetClassName() .. " ";
		return s == "" ? "no keys" : s;
	}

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
		if (btn & BT_ATTACK) pp.CheckWeaponFire();     // (as quartertest.zs: PlayerPawn.TickPSprites with the tic's own buttons)
	}
	void PressUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.usedown = false;            // (a second press in the next tic counts as a press: quartertest.zs)
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	void UseAt(Actor mo, int id, double k = 40) { PoseAt(mo, id, k); PressUse(mo); }
	void Into(Actor mo, int from, double k = 48) { PoseAt(mo, from, k); Keys(WALKKEY); }
	bool CameOut(Actor mo, int to) { return mo && (mo.pos.xy - Mouth(to)).Length() < 320 && Past(to, mo.pos.xy) < 0 && Facing(mo, InAngle(to)); }
	void Walk(Actor mo, string name, int from, int to, int n = 24)
	{
		if (At()) Into(mo, from);
		if (Seg(n) && tt == n - 1) { Keys(); mo.vel = (0, 0, 0); Check(name, CameOut(mo, to), String.Format("%s; %.1f in front of %d", Where(mo), -Past(to, mo.pos.xy), to)); }
	}
	void WalkTo2(double x, double y, int n = 300)
	{
		if (At()) WalkTo(x, y);
		if (Seg(n)) { if (!walking) Cut(); }
	}
	void GoFront(int id, double k = 40, int n = 300)
	{
		if (At()) { Vector2 p = Off(id, k); WalkTo(p.x, p.y); }
		if (Seg(n)) { if (!walking) Cut(); }
	}
	void Turn(Actor mo, double ang) { if (At()) { mo.angle = ang; mo.vel = (0, 0, 0); } }
	void Face(Actor mo, int id) { if (At()) { mo.angle = InAngle(id) + 180; mo.vel = (0, 0, 0); } }
	void Use(Actor mo) { if (At()) PressUse(mo); }
	void Forward(Actor mo, int n) { if (At()) Keys(WALKKEY); if (Seg(n) && tt == n - 1) { Keys(); mo.vel = (0, 0, 0); } }
	void Wait(int n) { Seg(n); }

	// --- the doors, by script (views, save and load) -------------------------------------------------------------
	void Carry(AjarDoor d)
	{
		if (h.carried == d) return;
		if (h.carried) Info("Carry: " .. h.carried.Label() .. " was in the hand");
		if (d.frame) d = h.Unhang(d.frame);
		h.carried = d;
		d.carried = true;
		d.Hide();
	}
	// the door in the hand hung in frame id by the game's own UseFrame (a hang or a swap, its words; the hands as after it)
	void HangIn(AjarDoor d, int id, Actor mo) { Carry(d); h.UseFrame(F(id), mo); }
	void Lean(AjarDoor d, double x, double y, double ang)
	{
		if (d.frame) h.Unhang(d.frame);
		if (h.carried == d) h.carried = null;
		d.carried = false;
		d.SetOrigin((x, y, FloorAt((x, y))), false);
		d.angle = ang;
		d.Show();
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
	void ClearOwn() { for (int i = 0; i < own.Size(); i++) if (own[i]) { own[i].ClearCounters(); own[i].Destroy(); } own.Clear(); }

	// --- the tic --------------------------------------------------------------------------------------------------
	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo || mo.FindInventory("FlipTestDone")) return;
		tic++;
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			mode = CVar.GetCVar("ajar_autotest").GetInt();
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (AjarFlip.IsFlip(d)) flip = d;
				else if (d.args[1] == 1) red = d;
			}
			let mi = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(mi.Next())) if (a.bIsMonster && a.health > 0) own.Push(a);
			mo.player.cheats |= mode == 4 ? CF_BUDDHA : CF_GODMODE;
			if (mode != 4) mo.player.cheats |= CF_NOTARGET;
			Info(String.Format("start %s; %d monsters (%s); %s; %s", Where(mo), own.Size(), own.Size() ? Where(own[0]) : "-", FlipS(), DoorS(red)));
			if (mode == 1 || mode == 2 || mode == 3) ClearOwn();
		}
		cur = 2;
		if (mode == 1) TheRule(mo);
		else if (mode == 2) TheWalk(mo);
		else if (mode == 3) SaveLoad(mo);
		else if (mode == 4) TheImp(mo);
		else if (mode == 5) Views(mo);
		Drive(mo);
		if (mode == 4) BallTick();
	}

	override void WorldUnloaded(WorldEvent e)
	{
		let mo = players[consoleplayer].mo;
		if (!Testing() || !tic || (mo && mo.FindInventory("FlipTestDone"))) return;
		if (mode == 2)
		{
			Check("levelEnds", h.wayOutBuilt && walkStep >= 20, String.Format("at tic %d, the walk's step %d, next %s", tic, walkStep, e.NextMap));
			Done("walk");
		}
		else if (summary == "") Check("levelEndedEarly", false, String.Format("at tic %d", tic));
		CVar.FindCVar("ajar_autotest").SetInt(0);
		if (mo) mo.GiveInventory("FlipTestDone", 1);
	}

	// === MODE=1: the rule ===========================================================================================
	void TheRule(Actor mo)
	{
		if (At())
		{
			Check("flipLeansAtStart", !flip.frame && !flip.carried && !h.carried && AjarFlip.Next(flip) == 1 && Spr(flip) == "AJFF" && !flip.bInvisible
				&& flip.Label() == "FLIP" && flip.args[3] == 0 && flip.flipA == YEL && flip.flipB == PNK && flip.flipHangs == 0, FlipS());
			Check("flipSidesWallsAtStart", Walled(YEL, "AJFS5") && Walled(PNK, "AJFS6"), Lines());
			Check("flipOutOfTheStrayPool", StrayPoolHasNone(), PoolS());
		}
		// taken by USE where it leans (west of 101, facing south)
		if (At()) { Pose(mo, flip.pos.x, flip.pos.y - 56, 90); PressUse(mo); }
		if (At()) Check("flipTaken", h.carried == flip && h.said == "The FLIP door. Hung, it opens onto YELLOW or PINK:\neach time it is hung again, onto the other."
			&& AjarFlip.Hand(flip) == "AJFFA0" && flip.bInvisible && Walled(YEL, "AJFS5") && Walled(PNK, "AJFS6"), SaidNow() .. "; hand " .. Hand() .. "; " .. FlipS());
		// hung in 101 by USE: onto YELLOW
		if (At()) UseAt(mo, 101);
		if (At()) Check("flipFirstHangYellow", flip.frame == F(101) && !h.carried && LinkedTo(101, YEL) && LinkedTo(YEL, 101) && Walled(PNK, "AJFS6")
			&& AjarFlip.Side(flip) == 1 && AjarFlip.Next(flip) == 2 && flip.flipHangs == 1
			&& h.said == "The FLIP door opens onto YELLOW.\nHung again, it will open onto PINK.", SaidNow() .. "; " .. Lines() .. "; " .. FlipS());
		if (At()) Check("flipHungLooksYellow", Spr(flip) == "AJFY" && !flip.bInvisible && flip.glowR > 0 && flip.BackTex() == "AJFS5", FlipS());
		Walk(mo, "flipWalkToYellow", 101, YEL);
		if (At()) Check("flipInA", Region(mo) == "a", Where(mo));
		Walk(mo, "flipWalkBackFromYellow", YEL, 101);
		if (At()) Check("flipPinkWallWhileYellow", Walled(PNK, "AJFS6") && LinkedTo(101, YEL), Lines());
		// taken down by USE: nothing changes but the pointer (next PINK)
		if (At()) UseAt(mo, 101);
		if (At()) Check("flipTakenNothingChanges", h.carried == flip && !flip.frame && AjarFlip.Next(flip) == 2 && flip.flipHangs == 1 && h.said == "You unhinge the FLIP door."
			&& Walled(YEL, "AJFS5") && Walled(PNK, "AJFS6") && Walled(101, AjarHandler.FRAME_TEX) && AjarFlip.Hand(flip) == "AJFLA0",
			SaidNow() .. "; hand " .. Hand() .. "; " .. Lines() .. "; " .. FlipS());
		// hung in the second frame, 102, by USE: onto PINK (the hangs are counted, not the frames)
		if (At()) UseAt(mo, 102);
		if (At()) Check("flipSecondHangPink", flip.frame == F(102) && !h.carried && LinkedTo(102, PNK) && LinkedTo(PNK, 102) && Walled(YEL, "AJFS5")
			&& Walled(101, AjarHandler.FRAME_TEX) && AjarFlip.Side(flip) == 2 && AjarFlip.Next(flip) == 1 && flip.flipHangs == 2
			&& h.said == "The FLIP door opens onto PINK.\nHung again, it will open onto YELLOW.", SaidNow() .. "; " .. Lines() .. "; " .. FlipS());
		if (At()) Check("flipHungLooksPink", Spr(flip) == "AJFZ" && flip.BackTex() == "AJFS6", FlipS());
		Walk(mo, "flipWalkToPink", 102, PNK);
		if (At()) Check("flipInB", Region(mo) == "b", Where(mo));
		Walk(mo, "flipWalkBackFromPink", PNK, 102);
		if (At()) Check("flipYellowWallWhilePink", Walled(YEL, "AJFS5") && LinkedTo(102, PNK), Lines());
		// walked through twice more, and 100 tics on: nothing changes while it hangs
		Walk(mo, "flipThroughAgain1", 102, PNK);
		Walk(mo, "flipBackAgain1", PNK, 102);
		Walk(mo, "flipThroughAgain2", 102, PNK);
		Walk(mo, "flipBackAgain2", PNK, 102);
		Wait(100);
		if (At()) Check("flipWhileHangingNothing", flip.frame == F(102) && LinkedTo(102, PNK) && AjarFlip.Side(flip) == 2 && AjarFlip.Next(flip) == 1 && flip.flipHangs == 2
			&& Walled(YEL, "AJFS5"), Lines() .. "; " .. FlipS());
		// RED swapped in for it (no turn: taken out), and it for RED (a swap in turns it), twice
		if (At()) { Pose(mo, red.pos.x, red.pos.y + 56, 270); PressUse(mo); }
		if (At()) Check("redTaken", h.carried == red, SaidNow());
		if (At()) UseAt(mo, 102);
		if (At()) Check("redSwappedForFlip", h.carried == flip && red.frame == F(102) && LinkedTo(102, RED_FAR) && h.said == "You swap the FLIP door for the RED one."
			&& AjarFlip.Next(flip) == 1 && flip.flipHangs == 2 && Walled(YEL, "AJFS5") && Walled(PNK, "AJFS6") && AjarFlip.Hand(flip) == "AJFFA0",
			SaidNow() .. "; " .. Lines() .. "; " .. FlipS());
		if (At()) UseAt(mo, 102);
		if (At()) Check("flipSwappedInTurnsYellow", h.carried == red && flip.frame == F(102) && LinkedTo(102, YEL) && LinkedTo(YEL, 102) && Walled(PNK, "AJFS6")
			&& AjarFlip.Next(flip) == 2 && flip.flipHangs == 3
			&& h.said == "You swap the RED door for the FLIP one.\nIt opens onto YELLOW; hung again, onto PINK.", SaidNow() .. "; " .. Lines() .. "; " .. FlipS());
		if (At()) UseAt(mo, 102);
		if (At()) Check("redSwappedForFlipAgain", h.carried == flip && red.frame == F(102) && AjarFlip.Next(flip) == 2 && Walled(YEL, "AJFS5") && Walled(PNK, "AJFS6"),
			SaidNow() .. "; " .. Lines() .. "; " .. FlipS());
		if (At()) UseAt(mo, 102);
		if (At()) Check("flipSwappedInTurnsPink", h.carried == red && flip.frame == F(102) && LinkedTo(102, PNK) && Walled(YEL, "AJFS5") && AjarFlip.Next(flip) == 1
			&& flip.flipHangs == 4 && h.said == "You swap the RED door for the FLIP one.\nIt opens onto PINK; hung again, onto YELLOW.", SaidNow() .. "; " .. FlipS());
		// in the night room's brass frame: a door like any other there, no way out (the test brings him there: the
		// locked door is MODE 2's)
		if (At()) UseAt(mo, 102);                       // RED in again, the Flip in the hand
		if (At()) Check("flipInHandForBrass", h.carried == flip && red.frame == F(102), SaidNow());
		if (At()) UseAt(mo, HOME, 48);
		if (At()) Check("flipInBrassNoWayOut", flip.frame == F(HOME) && LinkedTo(HOME, YEL) && LinkedTo(YEL, HOME) && !h.wayOutBuilt && !flip.home && !flip.nailer
			&& h.said == "The FLIP door opens onto YELLOW.\nHung again, it will open onto PINK.", SaidNow() .. "; " .. Lines() .. "; " .. FlipS());
		Walk(mo, "flipBrassWalkToYellow", HOME, YEL);
		if (At()) Check("flipBrassNoExit", Region(mo) == "a" && !h.wayOutBuilt, Where(mo));
		Walk(mo, "flipBrassWalkBack", YEL, HOME);
		// RED there: the way out
		if (At()) UseAt(mo, 102);                       // RED taken from 102
		if (At()) Check("redTakenFrom102", h.carried == red && !F(102).door, SaidNow());
		if (At()) UseAt(mo, HOME, 48);
		if (At()) Check("redInBrassWayOut", red.frame == F(HOME) && h.carried == flip && h.wayOutBuilt && red.home && Said("That is the way out."),
			SaidNow() .. "; " .. Lines() .. "; hand " .. Hand());
		if (At()) Check("flipCarriedAfterBrass", AjarFlip.Next(flip) == 2 && flip.flipHangs == 5 && Walled(YEL, "AJFS5") && Walled(PNK, "AJFS6"), FlipS());
		// refused, in its own voice, while a thief lives on the map (flip.zs F5; the test's thief, frozen in the
		// night room): nothing hangs, nothing turns; the thief gone, it hangs (onto PINK, its next)
		if (At()) { thief = Actor.Spawn("AjarThief", (360, -520, 0)); Freeze(thief); UseAt(mo, 101); }
		if (At()) Check("flipRefusedWithThief", thief && h.carried == flip && !flip.frame && AjarFlip.Next(flip) == 2 && flip.flipHangs == 5
			&& h.said == AjarFlip.WILL_NOT && Walled(101, AjarHandler.FRAME_TEX), SaidNow() .. "; " .. FlipS());
		if (At()) { thief.ClearCounters(); thief.Destroy(); UseAt(mo, 101); }
		if (At()) Check("flipHangsThiefGone", flip.frame == F(101) && LinkedTo(101, PNK) && AjarFlip.Next(flip) == 1 && flip.flipHangs == 6, SaidNow() .. "; " .. FlipS());
		if (At()) Done("rule");
	}
	Actor thief;
	string PoolS()
	{
		Array<int> ids;
		h.StrayPool(ids);
		string s = "";
		for (int i = 0; i < ids.Size(); i++) s = s .. ids[i] .. " ";
		return "pool: " .. s;
	}
	bool StrayPoolHasNone()
	{
		Array<int> ids;
		h.StrayPool(ids);
		return ids.Find(YEL) == ids.Size() && ids.Find(PNK) == ids.Size();
	}

	// === MODE=2: the level by the player's moves ====================================================================
	void TheWalk(Actor mo)
	{
		// the locked door, without key 3: it stays shut
		WalkTo2(448, 60); Turn(mo, 270); Use(mo);
		Wait(40);
		if (At()) { Check("door3ShutWithoutKey", L(DOOR3).backsector.CenterCeiling() - L(DOOR3).backsector.CenterFloor() < 1 && !HasKey3(mo),
			String.Format("its leaf %.0f up; %s", L(DOOR3).backsector.CenterCeiling() - L(DOOR3).backsector.CenterFloor(), Keys3(mo))); walkStep = 1; }
		// the Flip: taken, hung in 101 (YELLOW), taken down, hung again (PINK): B before the lever
		WalkTo2(flip.pos.x, flip.pos.y - 56); Turn(mo, 90); Use(mo);
		if (At()) { Check("takeFlip", h.carried == flip, SaidNow()); walkStep = 2; }
		GoFront(101); Face(mo, 101); Use(mo);
		if (At()) { Check("hangYellowFirst", flip.frame == F(101) && LinkedTo(101, YEL) && Said("opens onto YELLOW"), SaidNow()); walkStep = 3; }
		Use(mo);
		if (At()) { Check("takeDownUnwalked", h.carried == flip && AjarFlip.Next(flip) == 2, SaidNow()); walkStep = 4; }
		Use(mo);
		if (At()) { Check("hangPinkBeforeLever", flip.frame == F(101) && LinkedTo(101, PNK) && Said("opens onto PINK"), SaidNow()); walkStep = 5; }
		Forward(mo, 30);
		if (At()) { Check("intoBBeforeLever", Region(mo) == "b" && CameOut(mo, PNK), Where(mo)); walkStep = 6; }
		// the cage shut: the gate shut, the key seen and not reached
		WalkTo2(624, 620); WalkTo2(816, 620); WalkTo2(816, 640);
		Turn(mo, 90); Forward(mo, 30);
		if (At()) { Check("cageShutBeforeLever", CageUp() < 1 && Region(mo) == "b" && !HasKey3(mo) && LeverTex() ~== "AJLEVR",
			String.Format("gate %.0f up; %s; %s; lever %s", CageUp(), Where(mo), Keys3(mo), LeverTex())); walkStep = 7; }
		Use(mo);
		Wait(30);
		if (At()) { Check("cageNoUseFromB", CageUp() < 1, String.Format("gate %.0f up", CageUp())); walkStep = 8; }
		WalkTo2(736, 620); Turn(mo, 90); Forward(mo, 30);
		if (At()) { Check("keyBehindBarsNotTaken", !HasKey3(mo) && Region(mo) == "b", Where(mo) .. "; " .. Keys3(mo)); walkStep = 9; }
		// back to the hall through PINK's far side
		WalkTo2(624, 620); WalkTo2(624, 780);
		if (At()) { Vector2 p = Off(PNK, 40); WalkTo(p.x, p.y); }
		if (Seg(200)) { if (!walking) Cut(); }
		Face(mo, PNK); Forward(mo, 30);
		if (At()) { Check("backToHallFromB", Region(mo) == "hall" && CameOut(mo, 101), Where(mo)); walkStep = 10; }
		// round once more: taken down, hung: YELLOW; the lever
		Turn(mo, InAngle(101) + 180);
		GoFront(101); Face(mo, 101); Use(mo);
		if (At()) { Check("takeDownAgain", h.carried == flip && AjarFlip.Next(flip) == 1, SaidNow()); walkStep = 11; }
		Use(mo);
		if (At()) { Check("hangYellowAgain", flip.frame == F(101) && LinkedTo(101, YEL) && Said("opens onto YELLOW"), SaidNow()); walkStep = 12; }
		Forward(mo, 30);
		if (At()) { Check("intoA", Region(mo) == "a" && CameOut(mo, YEL), Where(mo)); walkStep = 13; }
		WalkTo2(310, 736); Turn(mo, 0); Use(mo);
		Wait(100);
		if (At()) { Check("leverThrownCageUp", LeverTex() ~== "AJLEVRN" && CageUp() > 90, String.Format("lever %s, gate %.0f up", LeverTex(), CageUp())); walkStep = 14; }
		Use(mo);
		Wait(200);
		if (At()) Check("cageStaysUp", LeverTex() ~== "AJLEVRN" && CageUp() > 90, String.Format("lever %s, gate %.0f up", LeverTex(), CageUp()));
		WalkTo2(208, 790);
		if (At()) { Vector2 p = Off(YEL, 40); WalkTo(p.x, p.y); }
		if (Seg(200)) { if (!walking) Cut(); }
		Face(mo, YEL); Forward(mo, 30);
		if (At()) { Check("backToHallFromA", Region(mo) == "hall" && CameOut(mo, 101), Where(mo)); walkStep = 15; }
		// taken down, hung: PINK; key 3 in the open cage
		Turn(mo, InAngle(101) + 180);
		GoFront(101); Face(mo, 101); Use(mo); Use(mo);
		if (At()) { Check("hangPinkAfterLever", flip.frame == F(101) && LinkedTo(101, PNK) && Said("opens onto PINK"), SaidNow()); walkStep = 16; }
		Forward(mo, 30);
		WalkTo2(624, 620); WalkTo2(816, 620); WalkTo2(816, 700); WalkTo2(736, 752);
		if (At()) { Check("key3Taken", HasKey3(mo) && Region(mo) == "cage", Where(mo) .. "; " .. Keys3(mo)); walkStep = 17; }
		WalkTo2(816, 700); WalkTo2(816, 620); WalkTo2(624, 620); WalkTo2(624, 780);
		if (At()) { Vector2 p = Off(PNK, 40); WalkTo(p.x, p.y); }
		if (Seg(200)) { if (!walking) Cut(); }
		Face(mo, PNK); Forward(mo, 30);
		if (At()) { Check("backToHallWithKey", Region(mo) == "hall" && HasKey3(mo), Where(mo)); walkStep = 18; }
		// RED, the locked door with key 3, the night room, the brass frame
		WalkTo2(red.pos.x, red.pos.y + 56); Turn(mo, 270); Use(mo);
		if (At()) { Check("takeRed", h.carried == red, SaidNow()); walkStep = 19; }
		WalkTo2(448, 60); Turn(mo, 270); Use(mo);
		Wait(60);
		if (At()) Check("door3OpenWithKey", L(DOOR3).backsector.CenterCeiling() - L(DOOR3).backsector.CenterFloor() > 56,
			String.Format("its leaf %.0f up", L(DOOR3).backsector.CenterCeiling() - L(DOOR3).backsector.CenterFloor()));
		WalkTo2(448, -60); WalkTo2(448, -500); WalkTo2(560, -576);
		GoFront(HOME);
		if (At()) { walking = false; Keys(); mo.vel = (0, 0, 0); mo.angle = InAngle(HOME) + 180; Check("atTheBrassFrame", Region(mo) == "night" && h.carried == red, Where(mo)); }
		Use(mo);
		if (At()) { Check("redHome", red.frame == F(HOME) && h.wayOutBuilt, SaidNow()); walkStep = 20; }
		Forward(mo, 60);
		if (At()) Check("levelDidNotEnd", false, Where(mo));
	}

	// === MODE=3: save and load ======================================================================================
	bool flipChanged, flipCompared;
	string FlipState()
	{
		return String.Format("side %d next %d frame %d far %d hangs %d; %s; %s; %s", AjarFlip.Side(flip), AjarFlip.Next(flip), flip.frame ? flip.frame.args[0] : 0,
			flip.args[0], flip.flipHangs, Line_(101), Line_(YEL), Line_(PNK));
	}
	void SaveLoad(Actor mo)
	{
		if (At()) { HangIn(flip, 101, mo); }            // YELLOW
		if (At()) { HangIn(flip, 101, mo); }            // PINK, next YELLOW
		if (At())
		{
			CVar.FindCVar("ajar_flipstate").SetString(FlipState());
			Info("before the save: " .. FlipState());
			Check("flipHungTwiceBeforeSave", AjarFlip.Side(flip) == 2 && AjarFlip.Next(flip) == 1 && flip.flipHangs == 2 && LinkedTo(101, PNK) && Walled(YEL, "AJFS5"), FlipState());
			CVar.FindCVar("ajar_flipsave").SetInt(1);
		}
		if (Seg(5000))
		{
			int ph = CVar.FindCVar("ajar_flipphase").GetInt();
			if (ph == 1 && !flipChanged)
			{
				flipChanged = true;
				HangIn(flip, 101, mo);                    // turned after the save: YELLOW, next PINK
				Info("saved; turned since: " .. FlipState());
				CVar.FindCVar("ajar_flipload").SetInt(1);
			}
			if (ph == 2 && !flipCompared)
			{
				flipCompared = true;
				string want = CVar.FindCVar("ajar_flipstate").GetString();
				Info("loaded: " .. FlipState() .. " (saved: " .. want .. ")");
				Check("flipLoadSameState", FlipState() == want && AjarFlip.Side(flip) == 2 && AjarFlip.Next(flip) == 1 && LinkedTo(101, PNK) && LinkedTo(PNK, 101)
					&& Walled(YEL, "AJFS5") && Spr(flip) == "AJFZ", FlipState());
				HangIn(flip, 101, mo);
				Check("flipLoadTurnsOn", AjarFlip.Side(flip) == 1 && AjarFlip.Next(flip) == 2 && flip.flipHangs == 3 && LinkedTo(101, YEL) && Walled(PNK, "AJFS6")
					&& Said("opens onto YELLOW"), FlipState() .. "; " .. SaidNow());
				Done("save");
				CVar.FindCVar("ajar_done").SetInt(1);
			}
		}
	}

	// === MODE=4: the imp in A =======================================================================================
	// Woken by a shot of the player's; with the Flip down, then onto B (hung twice in 101), the player in the hall where
	// the imp sees him through A's pane: it stays in A, and the pane stops its fireballs. Then the Flip onto A (hung a
	// third time in 101) and the player before 101, out of the pane's sight: it comes through the Flip into the hall.
	Actor imp;
	int balls, ballsPast, ballsAll, impHurt, ballsBoth;
	int impFirstHall;
	bool impInHall;
	Array<Actor> seenBalls;
	bool countBalls;
	void BallTick()
	{
		let it = ThinkerIterator.Create("DoomImpBall");
		Actor b;
		while (b = Actor(it.Next()))
		{
			if (seenBalls.Find(b) == seenBalls.Size()) { seenBalls.Push(b); ballsAll++; if (countBalls) balls++; }
			// a ball past the pane (A's side is y > 576): in the window's sill or the hall
			if (countBalls && b.pos.y < 575 && b.pos.x < 400) ballsPast++;
		}
	}
	override void WorldThingDamaged(WorldEvent e)
	{
		if (!Testing() || !e.Thing || !e.Thing.player) return;
		if (e.DamageSource && e.DamageSource is "DoomImp") impHurt++;
	}
	void TheImp(Actor mo)
	{
		if (At())
		{
			imp = own.Size() ? own[0] : null;
			Check("impAsleepInA", imp && imp is "DoomImp" && Region(imp) == "a" && !imp.target && abs(Actor.DeltaAngle(imp.angle, 90)) < 1, imp ? Where(imp) : "none");
			mo.GiveInventory("Shotgun", 1);
			mo.GiveInventory("Shell", 20);
			mo.player.PendingWeapon = Weapon(mo.FindInventory("Shotgun"));
			Pose(mo, 160, 420, 270);                // in the hall before A's window, in its sight through the pane, his back to it
		}
		Wait(60);
		if (At()) Check("impNotWokenByStanding", imp && !imp.target, imp ? Where(imp) : "none");
		if (At()) Keys(0, BT_ATTACK);
		Wait(4);
		if (At()) Keys();
		Wait(20);
		if (At()) Check("impWokenByShot", imp && imp.target == mo, imp ? Where(imp) .. String.Format(" target %s", imp.target ? imp.target.GetClassName() : 'none') : "none");
		// the Flip down: the player turns to face the pane; ten seconds
		if (At()) { mo.angle = 90; countBalls = true; balls = ballsPast = 0; impHurt = 0; }
		Wait(525);
		if (At()) Check("impStaysFlipDown", imp && imp.health > 0 && Region(imp) == "a", Where(imp));
		if (At()) { ballsBoth = balls; Check("paneStopsFireballsFlipDown", ballsPast == 0 && impHurt == 0, String.Format("%d fireballs, %d past the pane, hurt %d times", balls, ballsPast, impHurt)); }
		// the Flip onto B: hung twice in 101 (by the game's UseFrame)
		if (At()) { HangIn(flip, 101, mo); HangIn(flip, 101, mo); h.carried = null; Info("the Flip onto B: " .. Lines()); }
		if (At()) { Check("flipOntoBForImp", LinkedTo(101, PNK) && Walled(YEL, "AJFS5"), Lines()); balls = ballsPast = 0; impHurt = 0; }
		Wait(525);
		if (At()) Check("impStaysFlipOntoB", imp && imp.health > 0 && Region(imp) == "a", Where(imp));
		if (At()) Check("paneStopsFireballsFlipOntoB", ballsPast == 0 && impHurt == 0, String.Format("%d fireballs, %d past the pane, hurt %d times", balls, ballsPast, impHurt));
		// (the imp fires through the glass by chance, now and then: the two stretches together, so that the pane's checks
		// are known to have been put to the test; one stretch alone saw none once in three runs)
		if (At()) Check("impFiredAtThePane", ballsBoth + balls > 0, String.Format("%d fireballs in the two stretches", ballsBoth + balls));
		// the Flip onto A: hung a third time in 101; the player before 101, out of the pane's sight
		if (At()) { countBalls = false; HangIn(flip, 101, mo); h.carried = null; Pose(mo, 448, 400, 270); Info("the Flip onto A: " .. Lines()); }
		if (At()) Check("flipOntoAForImp", LinkedTo(101, YEL) && LinkedTo(YEL, 101) && imp && !imp.CheckSight(mo), Lines() .. String.Format("; imp sees him straight: %d", imp ? imp.CheckSight(mo) : 0));
		if (Seg(700))
		{
			if (imp && Region(imp) == "hall" && !impInHall) { impInHall = true; impFirstHall = tt; Cut(); }
		}
		if (At()) Check("impThroughFlipIntoHall", imp && imp.health > 0 && Region(imp) == "hall" && impInHall, Where(imp) .. String.Format(" after %d tics", impFirstHall));
		if (At()) Info(String.Format("fireballs in all %d; the player hurt by the imp %d times", ballsAll, impHurt));
		if (At()) Done("imp");
	}

	// === MODE=5: views (set up at 10 + 70 n, posed at 20 + 70 n, checked at 45 + 70 n, a screenshot at 50 + 70 n) ====
	void View(Actor mo, int n, double x, double y, double ang, string what, double pitch = 0)
	{
		if (tic == 20 + 70 * n) { Pose(mo, x, y, ang, pitch); Info(String.Format("view %d: %s; at (%.0f,%.0f) facing %.0f; hand %s", n, what, x, y, ang, Hand())); }
		if (tic == 45 + 70 * n) Check(String.Format("view%d", n), (mo.pos.xy - (x, y)).Length() < 1, Where(mo) .. "; hand " .. Hand() .. "; " .. FlipS());
	}
	void ViewAt(Actor mo, int n, int id, double k, string what, double side = 0, double turn = 0, double pitch = 0)
	{
		Vector2 p = Off(id, k, side);
		View(mo, n, p.x, p.y, InAngle(id) + 180 + turn, what, pitch);
	}
	bool Set(int n) { return tic == 10 + 70 * n; }
	void Views(Actor mo)
	{
		if (tic == 2) for (int i = 0; i < own.Size(); i++) Freeze(own[i]);
		View(mo, 0, 448, 192, 90, "the hall from the start");
		View(mo, 1, flip.pos.x + 24, flip.pos.y - 110, 100, "the Flip leaning by 101, next YELLOW (the pointer on YELLOW)");
		if (Set(2)) Carry(flip);
		ViewAt(mo, 2, 101, 140, "the Flip in the hand (the status bar: the pointer on YELLOW), before 101");
		if (Set(3)) { h.UseFrame(F(101), mo); Check("v3OntoYellow", LinkedTo(101, YEL), Lines()); }
		ViewAt(mo, 3, 101, 150, "hung in 101 onto YELLOW: room A beyond it", 30, -12);
		if (Set(4)) { Carry(flip); h.UseFrame(F(102), mo); h.carried = null; Check("v4OntoPink", LinkedTo(102, PNK) && Walled(YEL, "AJFS5"), Lines()); }
		View(mo, 4, 160, 360, 90, "from the hall through A's pane: YELLOW's far side shut (AJFS5), the lever, the imp");
		if (Set(5)) { Carry(flip); h.carried = null; Lean(flip, 360, 496, 270); Check("v5BothShut", Walled(YEL, "AJFS5") && Walled(PNK, "AJFS6"), Lines()); }
		View(mo, 5, 728, 400, 108, "from the hall through B's pane: PINK's far side shut (AJFS6)");
		View(mo, 6, 736, 496, 90, "from the hall at B's window: the cage shut, key 3 behind its bars");
		if (Set(7)) { Pose(mo, 310, 736, 0); PressUse(mo); }
		View(mo, 7, 260, 700, 15, "in A: the lever thrown");
		View(mo, 8, 736, 420, 90, "from the hall through B's pane: the cage's gate open, for good");
		if (Set(9)) { Carry(flip); h.UseFrame(F(101), mo); Carry(flip); h.UseFrame(F(101), mo); h.carried = null; Check("v9OntoPink", LinkedTo(101, PNK), Lines()); }     // (hangs 3 and 4)
		ViewAt(mo, 9, 101, 150, "hung in 101 onto PINK: room B beyond it, a yellow tab", -30, 10, -12);
		ViewAt(mo, 10, 101, 72, "hung onto PINK, close");
		if (Set(11)) { Carry(flip); h.carried = null; Lean(flip, 360, 496, 270); Check("v11LeansNextYellow", AjarFlip.Next(flip) == 1 && Spr(flip) == "AJFF", FlipS()); }
		if (Set(11)) { Carry(flip); h.UseFrame(F(101), mo); Carry(flip); h.carried = null; Lean(flip, 360, 496, 270); Check("v11LeansNextPink", AjarFlip.Next(flip) == 2 && Spr(flip) == "AJFL", FlipS()); }
		View(mo, 11, flip.pos.x + 24, flip.pos.y - 110, 100, "the Flip leaning with next PINK (a test pose: in play a door is put down only into a frame)");
		if (Set(12)) Carry(flip);
		ViewAt(mo, 12, 101, 140, "the Flip in the hand, next PINK (the status bar)");
		if (Set(13)) { h.carried = null; Lean(flip, 360, 496, 270); }
		View(mo, 13, 300, -600, 0, "the night room: the brass frame (east), RED's far side behind");
		View(mo, 14, 448, 300, 270, "the hall's south wall: the door locked with key 3, RED leaning");
		View(mo, 15, 700, 600, 60, "in B: the bars, key 3 behind them, the gate open (the lever thrown in view 7)");
	}
}
