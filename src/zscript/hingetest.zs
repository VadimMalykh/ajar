// The hinge lab's tests (map HINGE: tools/map_hinge.py; the rules hinge.zs; PLAN.md, "The hinge lab").
//   MAP=HINGE MODE=n tools/smoke.sh
// Ids (classic.py and map_hinge.py give them): hinge door n's doorway, frame 150 + n on the eve, 130 + n AFTER; its far
// side 340 + n on the eve, 320 + n AFTER. Ajar's room: the ten-year frame 141 (eve) / 121 (AFTER), the 128 frame 142 /
// 122. GREEN's far side 243 / 223. AFTER is the eve less SHIFT (5120) in x.

class HingeTest : EventHandler
{
	const WALKKEY = 0x1900;
	const SHIFT = 5120;
	const EF = 150; const AF = 130;          // + n: door n's doorway on the eve, AFTER
	const EX = 340; const AX = 320;          // + n: door n's far side on the eve, AFTER
	const TEN_E = 141; const TEN_A = 121; const BIG_E = 142; const BIG_A = 122;
	const GREEN_E = 243; const GREEN_A = 223;
	const FD_A = 124; const FD_E = 144;      // the found door's frame AFTER, on the eve
	const FX_A = 221; const FX_E = 241;      // its far side (RED's) AFTER, on the eve
	const GATE_TAG = 950;                    // the found room's gate AFTER (map_hinge.GATE_TAG)
	int tic, cur, tt;
	int checks, fails;
	AjarHandler h;
	AjarHinge hg;
	AjarThenHandler th;
	AjarClassic c;
	AjarThen when;
	AjarDoor door[6];                        // (1 to 4 the lab's; 5 MAP27's The Chasm's door)
	AjarDoor ten, green, found;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "HINGE"; }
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

	// --- places -------------------------------------------------------------------------------------------------
	int TimeOf(Actor a) { return a ? when.TimeOf(a.pos.xy) : -1; }
	string TimeName(int t) { return t == AjarHinge.EVE ? "eve" : t == AjarHinge.AFTER ? "AFTER" : t == 0 ? "NOW" : "?"; }
	string Where(Actor a) { return a ? String.Format("(%.1f,%.1f,%.1f) angle %.1f %s sector %d", a.pos.x, a.pos.y, a.pos.z, a.angle, TimeName(TimeOf(a)), a.CurSector.Index()) : "gone"; }
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	double CZ(Sector s) { return s.ceilingplane.ZatPoint(s.centerspot); }
	double FZ(Sector s) { return s.floorplane.ZatPoint(s.centerspot); }
	double Opening(Sector s) { return s ? CZ(s) - FZ(s) : -1; }
	Line L(int id) { return h.FindLine(id); }
	AjarFrame F(int id) { return h.FindFrame(id); }
	Sector DoorSec(int id) { Line l = L(id); return l ? l.backsector : null; }
	Vector2 Mouth(int id) { Line l = L(id); return (l.v1.p + l.v2.p) / 2; }
	Vector2 Inward(int id) { Line l = L(id); Vector2 d = l.v2.p - l.v1.p; return (d.y, -d.x).Unit(); }
	Vector2 Along(int id) { return L(id).delta.Unit(); }
	Vector2 Off(int id, double k, double side = 0) { return Mouth(id) + Inward(id) * k + Along(id) * side; }
	double InAngle(int id) { Vector2 n = Inward(id); return VectorAngle(n.x, n.y); }
	double Past(int id, Vector2 p) { return -((p - Mouth(id)) dot Inward(id)); }
	double AlongOf(int id, Vector2 p) { return (p - L(id).v1.p) dot Along(id); }
	bool Near(Actor a, int id, double r = 96) { return (a.pos.xy - Mouth(id)).Length() < r; }
	bool Facing(Actor a, double ang) { return abs(Actor.DeltaAngle(a.angle, ang)) < 1; }
	void PoseAt(Actor mo, int id, double k, bool facingIt = true, double side = 0)
	{
		Vector2 p = Off(id, k, side);
		Pose(mo, p.x, p.y, facingIt ? InAngle(id) + 180 : InAngle(id));
	}
	void PoseV(Actor mo, Vector2 p, double ang) { Pose(mo, p.x, p.y, ang); }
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
	string Line_(int id)
	{
		Line l = L(id);
		if (!l) return String.Format("%d: none", id);
		Line d = l.getPortalDestination();
		return String.Format("%d: special %d (%d,%d,%d,%d) act %d, portal to %d, %s, mid %s, top %s", id, l.special, l.args[0], l.args[1], l.args[2], l.args[3],
			l.activation, d ? d.GetID(0) : 0, (l.flags & Line.ML_BLOCKING) ? "blocking" : "open", TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)),
			TexMan.GetName(l.sidedef[0].GetTexture(Side.top)));
	}
	string DoorS(AjarDoor d)
	{
		if (!d) return "none";
		return String.Format("%s: frame %d, carried %d, far %d, sprite %s, %s, scale %.2f,%.2f at %s", d.Label(), d.frame ? d.frame.args[0] : 0, d.carried,
			d.args[0], d.bInvisible ? "hidden" : "shown", d.IsOld() ? "old" : "new", d.Scale.X, d.Scale.Y, Where(d));
	}
	bool LineOpen(int id) { Line l = L(id); return l && !(l.flags & Line.ML_BLOCKING) && !l.getPortalDestination(); }
	bool LinkedTo(int id, int to) { Line l = L(id); Line d = l ? l.getPortalDestination() : null; return d && d.GetID(0) == to; }
	bool Walled(int id, string mid = "") { Line l = L(id); return l && (l.flags & Line.ML_BLOCKING) && !l.getPortalDestination() && (mid == "" || TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) ~== mid); }

	// --- the player's controls ----------------------------------------------------------------------------------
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
			if (d.Length() < 6) { walking = false; Keys(); }
			else { mo.angle = VectorAngle(d.x, d.y); fwd = WALKKEY; }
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
	// a real USE at line id from k in front of it (its middle), facing it
	void UseAt(Actor mo, int id, double k = 32, double side = 0) { PoseAt(mo, id, k, true, side); PressUse(mo); }
	// a real USE at a hung door's leaf
	void UseLeaf(Actor mo, AjarDoor d, double k = 40)
	{
		Vector2 to = d.pos.xy - mo.pos.xy;
		Vector2 p = d.pos.xy + (d.AngleToVector(d.angle) * k);
		Pose(mo, p.x, p.y, VectorAngle(d.pos.x - p.x, d.pos.y - p.y));
		PressUse(mo);
	}
	// door d into hand by script (where the taking itself is not what is tested)
	void Carry(AjarDoor d)
	{
		if (h.carried == d) return;
		if (d.frame) d = h.Unhang(d.frame);
		h.carried = d;
		d.carried = true;
		d.Hide();
	}
	void HangIn(AjarDoor d, int id, Actor mo) { Carry(d); h.UseFrame(F(id), mo); }
	Actor Put(class<Actor> cls, Vector2 p, double ang = 0, bool still = true)
	{
		Actor a = Actor.Spawn(cls, (p.x, p.y, FloorAt(p)));
		if (!a) return null;
		a.angle = ang;
		if (still) a.speed = 0;
		return a;
	}
	void ClearMonsters()
	{
		let ti = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(ti.Next())) if (a.bIsMonster) { a.ClearCounters(); a.Destroy(); }
	}

	// walking: k in front of `from`, into it; after n tics, where it came out
	void Into(Actor mo, int from, double k = 48, double side = 0) { PoseAt(mo, from, k, true, side); Keys(WALKKEY); }
	bool CameOut(Actor mo, int to) { return Near(mo, to, 200) && Past(to, mo.pos.xy) < 0 && Facing(mo, InAngle(to)); }
	string OutAt(Actor mo, int to) { return String.Format("%s; %.1f in front of %d, %.1f along it", Where(mo), -Past(to, mo.pos.xy), to, AlongOf(to, mo.pos.xy)); }
	// walk through `from` (k in front), and check that the walker comes out of `to` within n tics
	void Walk(Actor mo, string name, int from, int to, int n = 40, double k = 48, double side = 0)
	{
		if (At()) Into(mo, from, k, side);
		if (Seg(n) && tt == n - 1) { Keys(); Check(name, CameOut(mo, to), OutAt(mo, to)); }
	}
	// walk into `from` and check that the walker is stopped in front of it
	void Stopped(Actor mo, string name, int from, int n = 30, double k = 48)
	{
		if (At()) Into(mo, from, k);
		if (Seg(n) && tt == n - 1) { Keys(); double p = Past(from, mo.pos.xy); Check(name, p < 0 && p > -40 && Near(mo, from, 80), String.Format("%s; %.1f in front of %d", Where(mo), -p, from)); }
	}
	// how deep behind line id the nearest blocking line lies (one-sided, or two-sided and blocking), between its ends
	double Depth(int id)
	{
		Line g = L(id);
		double w = g.delta.Length(), best = 1e9;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l == g || (l.backsector && !(l.flags & Line.ML_BLOCKING))) continue;
			int n = int(l.delta.Length() / 2) + 1;
			for (int k = 0; k <= n; k++)
			{
				Vector2 p = l.v1.p + l.delta * (double(k) / n);
				double a = AlongOf(id, p), d = Past(id, p);
				if (a > 1 && a < w - 1 && d > 0.5 && d < best) best = d;
			}
		}
		return best;
	}

	// damage seen
	Array<Actor> hurt;
	Array<int> hurtAmount;
	override void WorldThingDamaged(WorldEvent e)
	{
		if (!Testing() || !e.Thing) return;
		hurt.Push(e.Thing); hurtAmount.Push(e.Damage);
	}
	int DamageTo(Actor a) { int n = 0; for (int i = 0; i < hurt.Size(); i++) if (hurt[i] == a) n += hurtAmount[i]; return n; }

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		tic++;
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			hg = AjarHinge.Get();
			th = AjarThenHandler.Get();
			c = AjarClassic.Get();
			when = AjarThen.Find();
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.args[1] == AjarHinge.HINGE) door[AjarHinge.Num(d)] = d;
				else if (d.args[1] == AjarDoor.TENYEAR && !d.IsShadow()) ten = d;
				else if (d.args[1] == 3) green = d;
				else if (d.args[1] == 1 && !d.IsOld()) found = d;
			}
			mo.player.cheats |= CF_GODMODE;
			if (mode != 5) mo.player.cheats |= CF_NOTARGET;
			for (int n = 1; n <= 4; n++) Info("door " .. n .. ": " .. DoorS(door[n]));
			Info("ten-year " .. DoorS(ten) .. "; GREEN " .. DoorS(green) .. "; found " .. DoorS(found) .. "; start " .. Where(mo));
		}
		cur = 2;
		if (mode == 1) { Survey(mo); TenYear(mo); }
		else if (mode == 2) Carried(mo);
		else if (mode == 3) OldSelves(mo);
		else if (mode == 4) Skulls(mo);
		else if (mode == 5) Company(mo);
		else if (mode == 6) FoundDoor(mo);
		else if (mode == 7) Machinery(mo);
		else if (mode == 9) Views(mo);
		Drive(mo);
		if (mode != 9 && tic == cur + 2) Console.Printf("AJARTEST hingeDone=1 checks=%d failed=%d", checks, fails);
	}

	// a line's said words, as the handler last said them
	bool Said(string w) { return h.said.IndexOf(w) >= 0; }
	string SaidNow() { return "said: " .. h.said; }
	// the imp (or another) seen through a door: Ajar's own door sight (AjarSight.DoorImage), from a to b
	bool SeesThrough(Actor a, Actor b) { bool seen; Vector2 img; Line src; [seen, img, src] = AjarSight.DoorImage(a, b); return seen; }
	// a shot of the player's at a's image through the door from line src to dst: does it hit?
	bool ShotThrough(Actor mo, Actor a, int src, int dst)
	{
		Vector2 img = AjarSight.ImageThrough(L(src), L(dst), a.pos.xy);
		double ang = VectorAngle(img.x - mo.pos.x, img.y - mo.pos.y);
		int before = DamageTo(a);
		mo.angle = ang;
		mo.LineAttack(ang, 4096, 0, 20, 'Hitscan', "BulletPuff", LAF_NORANDOMPUFFZ);
		return DamageTo(a) > before;
	}
	Actor imp;
	void PutImp(Vector2 p, double ang = 0)
	{
		if (imp) { imp.ClearCounters(); imp.Destroy(); }
		imp = Put("DoomImp", p, ang);
		if (imp) { imp.bFriendly = false; imp.health = 1000; }
	}

	// === MODE=1: the two times, the ten-year door, the automap, the music ======================================
	void Survey(Actor mo)
	{
		if (At())
		{
			for (int n = 1; n <= 4; n++)
			{
				Info(String.Format("door %d eve: frame %s | far %s | door sector open %.0f | depth behind frame face %.1f, far face %.1f", n, Line_(EF + n), Line_(EX + n), Opening(DoorSec(EF + n)), Depth(EF + n), Depth(EX + n)));
				Info(String.Format("door %d AFTER: frame %s | far %s | door sector open %.0f | state %s", n, Line_(AF + n), Line_(AX + n), Opening(DoorSec(AF + n)), AjarHinge.stateNames[hg.afterState[n]]));
			}
			Check("startEve", TimeOf(mo) == AjarHinge.EVE, Where(mo));
			bool own = true;
			for (int n = 1; n <= 4; n++) own = own && door[n] && door[n].frame == F(EF + n) && LineOpen(EF + n) && LineOpen(EX + n);
			Check("doorsHungOwnEve", own, DoorS(door[1]) .. "; " .. DoorS(door[4]));
			Check("foundHungAfter", found && found.frame == F(FD_A) && LinkedTo(FD_A, FX_A) && !F(FD_E).door && Walled(FD_E), DoorS(found) .. "; " .. Line_(FD_A) .. "; " .. Line_(FD_E));
			bool doom = true;
			for (int n = 1; n <= 4; n++) doom = doom && hg.afterState[n] == AjarHinge.S_DOOM_OWN && L(AF + n).special != 0 && Opening(DoorSec(AF + n)) < 1;
			Check("afterDoomDoors", doom, Line_(AF + 1) .. "; " .. Line_(AF + 4));
			Check("eveDoorsOpen", Opening(DoorSec(EF + 1)) >= 120 && Opening(DoorSec(EF + 2)) >= 90 && Opening(DoorSec(EF + 4)) >= 120, String.Format("%.0f %.0f %.0f", Opening(DoorSec(EF + 1)), Opening(DoorSec(EF + 2)), Opening(DoorSec(EF + 4))));
			Check("automapEve", th.mapShown == AjarHinge.EVE && (L(AF + 1).flags & Line.ML_DONTDRAW) && !(L(EF + 1).flags & Line.ML_DONTDRAW), String.Format("shown %d", th.mapShown));
		}
		if (Seg(4) && tt == 3) Check("musicEve", c.playing == "AJM_EMY3", c.playing);
	}

	void TenYear(Actor mo)
	{
		if (At()) { Pose(mo, ten.pos.x, ten.pos.y - 40, 90); ten.Used(mo); Check("tenTaken", h.carried == ten, SaidNow()); }
		if (At()) { PoseAt(mo, TEN_E, 40); PressUse(mo); }
		if (At()) Check("tenHungByUse", ten.frame == F(TEN_E) && ten.Twin() && ten.Twin().frame == F(TEN_A) && LinkedTo(TEN_E, TEN_A) && LinkedTo(TEN_A, TEN_E), SaidNow());
		if (At()) Check("tenSaysTenYears", Said("ten years before (or after)"), SaidNow());
		Walk(mo, "tenWalkedToAfter", TEN_E, TEN_A, 30);
		if (At()) Check("tenAfterIsAfter", TimeOf(mo) == AjarHinge.AFTER && th.mapShown == AjarHinge.AFTER && (L(EF + 1).flags & Line.ML_DONTDRAW) && !(L(AF + 1).flags & Line.ML_DONTDRAW), Where(mo));
		if (Seg(3) && tt == 2) Check("musicAfterAtOnce", c.playing == "D_ROMER2", c.playing .. String.Format(" changed at %d, now %d", c.musicAt, level.maptime));
		// seen and shot both ways through the ten-year door: an imp on the eve, the player AFTER, and the other way round
		if (At()) { PutImp(Off(TEN_E, 96), InAngle(TEN_E) + 180); PoseAt(mo, TEN_A, 96); }
		if (At()) { Check("tenImpEveSeesAfter", SeesThrough(imp, mo), Where(imp)); Check("tenShotAfterToEve", ShotThrough(mo, imp, TEN_A, TEN_E), Where(imp)); }
		Walk(mo, "tenWalkedBackToEve", TEN_A, TEN_E, 30);
		if (Seg(3) && tt == 2) Check("musicEveAgain", c.playing == "AJM_EMY3", c.playing);
		if (At()) { PutImp(Off(TEN_A, 96), InAngle(TEN_A) + 180); PoseAt(mo, TEN_E, 96); }
		if (At()) { Check("tenImpAfterSeesEve", SeesThrough(imp, mo), Where(imp)); Check("tenShotEveToAfter", ShotThrough(mo, imp, TEN_E, TEN_A), Where(imp)); if (imp) imp.Destroy(); }
		// a house door is too wide for the ten-year frame: door 2 in hand, stopped at the eve's side and AFTER's
		if (At()) { Carry(door[2]); Info("door 2 in hand: " .. Line_(TEN_E)); }
		Stopped(mo, "narrowWideStoppedEve", TEN_E);
		if (At()) Check("narrowSaysEve", hg.narrowSays >= 1 && Said("too wide for this frame"), SaidNow());
		if (At()) { Check("narrowStillEve", TimeOf(mo) == AjarHinge.EVE, Where(mo)); PoseV(mo, Off(TEN_A, 200), 0); }
		Stopped(mo, "narrowWideStoppedAfter", TEN_A);
		if (At()) Check("narrowStillAfter", TimeOf(mo) == AjarHinge.AFTER && hg.narrowSays >= 2, Where(mo) .. "; " .. SaidNow());
		if (At()) { HangIn(green, BIG_E, mo); h.carried = null; HangIn(door[2], EF + 2, mo); h.carried = null; Carry(green); }
		Stopped(mo, "narrowGreenStoppedAfter", TEN_A);
		if (At()) { HangIn(green, BIG_E, mo); h.carried = null; Info("empty hands again: " .. Line_(TEN_A)); }
		Walk(mo, "narrowEmptyHandsPass", TEN_A, TEN_E, 30);
		// taken from AFTER: both leaves come down
		if (At()) { Pose(mo, mo.pos.x, mo.pos.y, mo.angle); AjarDoor sh = ten.Twin(); if (sh) sh.Used(mo); }
		if (At()) Check("tenTakenFromAfterBothDown", h.carried == ten && !ten.frame && !(ten.Twin() && ten.Twin().frame) && Walled(TEN_E) && Walled(TEN_A), SaidNow());
		if (At()) Info("the ten-year door taken: " .. SaidNow());
		// no twin: frame 103, the eve alone (a frame in one copy keeps its own id)
		if (At()) { PoseAt(mo, 103, 40); PressUse(mo); }
		if (At()) Check("tenRefusesNoTwin", h.carried == ten && !ten.frame && Said("no other time"), SaidNow());
		// a hinge doorway: not the ten-year door's
		if (At()) { PoseAt(mo, EF + 1, 32); PressUse(mo); }
		if (At()) Check("tenRefusesHingeDoorway", h.carried == ten && door[1].frame == F(EF + 1) && Said("does not fit this frame"), SaidNow());
		// a 128 frame of Ajar's: refused by its width? (the ten-year door's own rule comes first: it has a twin, it fits)
		if (At()) { PoseAt(mo, BIG_E, 40); PressUse(mo); }
		if (At()) Info("the ten-year door at the 128 frame 142 (GREEN hangs there since the narrow checks): " .. SaidNow() .. "; " .. DoorS(ten));
		if (At()) { if (ten.frame) h.carried = h.Unhang(ten.frame); }
		// the ten-year door taken from the eve's leaf: both down (hung again first)
		if (At()) { h.carried = ten; h.UseFrame(F(TEN_E), mo); }
		if (At()) { ten.Used(mo); }
		if (At()) Check("tenTakenFromEveBothDown", h.carried == ten && !ten.frame && !(ten.Twin() && ten.Twin().frame), SaidNow());
	}

	// === MODE=2: a Doom door as a carried door, on the eve ======================================================
	void Carried(Actor mo)
	{
		// each of 1..4 in its own doorway: walked both ways as the plain doorway it is
		for (int n = 1; n <= 4; n++)
		{
			Walk(mo, String.Format("own%dThrough", n), EF + n, EX + n, 30);
			Walk(mo, String.Format("own%dBack", n), EX + n, EF + n, 30);
		}
		// USE takes door 1 (a real USE at its doorway's face): an empty frame, a wall from both rooms
		if (At()) UseAt(mo, EF + 1, 32);
		if (At()) Check("take1ByUse", h.carried == door[1] && !door[1].frame && Walled(EF + 1, "AJFRAME") && Walled(EX + 1, "AJHB1"), SaidNow() .. "; " .. Line_(EF + 1) .. "; " .. Line_(EX + 1));
		if (At()) Info("taken: " .. SaidNow());
		Stopped(mo, "empty1WallFromFront", EF + 1);
		Stopped(mo, "empty1WallFromOwnRoom", EX + 1);
		// door 1 swapped for door 3 in doorway 3 (a real USE at door 3's leaf: its doorway is plain, its face USEs the frame)
		if (At()) UseAt(mo, EF + 3, 32);
		if (At()) Check("swap1For3", door[1].frame == F(EF + 3) && h.carried == door[3] && LinkedTo(EF + 3, EX + 1) && LinkedTo(EX + 1, EF + 3) && Walled(EX + 3, "AJHB3"), SaidNow() .. "; " .. Line_(EF + 3));
		if (At()) Info("swapped: " .. SaidNow());
		Walk(mo, "moved1FromDoorway", EF + 3, EX + 1, 30);
		Walk(mo, "moved1FromRoom", EX + 1, EF + 3, 30);
		Walk(mo, "moved1FromDoorwaySide", EF + 3, EX + 1, 30, 48, 40);
		Walk(mo, "moved1FromRoomSide", EX + 1, EF + 3, 30, 48, -40);
		// seen and shot both ways
		if (At()) { PutImp(Off(EX + 1, 120), InAngle(EX + 1) + 180); PoseAt(mo, EF + 3, 120); }
		if (At()) { Check("moved1ImpSeesFromRoom", SeesThrough(imp, mo), Where(imp)); Check("moved1ShotFromDoorway", ShotThrough(mo, imp, EF + 3, EX + 1), Where(imp)); }
		if (At()) { PutImp(Off(EF + 3, 120), InAngle(EF + 3) + 180); PoseAt(mo, EX + 1, 120); }
		if (At()) { Check("moved1ImpSeesFromDoorway", SeesThrough(imp, mo), Where(imp)); Check("moved1ShotFromRoom", ShotThrough(mo, imp, EX + 1, EF + 3), Where(imp)); if (imp) imp.Destroy(); }
		// door 3 into the empty doorway 1: it opens onto its own room (30) from the start hall
		if (At()) UseAt(mo, EF + 1, 32);
		if (At()) Check("hang3In1", door[3].frame == F(EF + 1) && !h.carried && LinkedTo(EF + 1, EX + 3), SaidNow());
		Walk(mo, "moved3FromDoorway", EF + 1, EX + 3, 30);
		Walk(mo, "moved3FromRoom", EX + 3, EF + 1, 30);
		// widths: door 2 (128) at the ten-year door's frame (64): refused, with words
		if (At()) { door[2].Used(mo); }
		if (At()) Check("take2", h.carried == door[2], SaidNow());
		if (At()) { PoseAt(mo, TEN_E, 40); PressUse(mo); }
		if (At()) Check("width2At64Refused", h.carried == door[2] && !F(TEN_E).door && Said("128 wide, and this frame 64"), SaidNow());
		// a hinge door in a frame of Ajar's (142, 128 wide): door 2 onto its own room (86) from Ajar's room
		if (At()) { PoseAt(mo, BIG_E, 40); PressUse(mo); }
		if (At()) Check("hang2InAjarFrame", door[2].frame == F(BIG_E) && LinkedTo(BIG_E, EX + 2), SaidNow());
		Walk(mo, "ajarFrameTo2", BIG_E, EX + 2, 30);
		Walk(mo, "ajarFrameFrom2", EX + 2, BIG_E, 30);
		// Ajar's colour door (GREEN, its far side 128 wide) in a hinge doorway (2's, empty now): onto GREEN's far side
		if (At()) { Pose(mo, green.pos.x, green.pos.y - 48, 90); green.Used(mo); }
		if (At()) Check("takeGreen", h.carried == green, SaidNow());
		if (At()) UseAt(mo, EF + 2, 32);
		if (At()) Check("greenInDoorway2", green.frame == F(EF + 2) && LinkedTo(EF + 2, GREEN_E), SaidNow());
		Walk(mo, "greenFromDoorway", EF + 2, GREEN_E, 30);
		Walk(mo, "greenFromFarSide", GREEN_E, EF + 2, 30);
		// the depth behind every face used
		if (At())
		{
			string s = "";
			for (int n = 1; n <= 4; n++) s = s .. String.Format("frame face %d %.1f, far face %d %.1f; ", EF + n, Depth(EF + n), EX + n, Depth(EX + n));
			Info("what lies behind each face now, to the nearest blocking line (a plain doorway: the room beyond): " .. s .. String.Format("142 %.1f, 243 %.1f", Depth(BIG_E), Depth(GREEN_E)));
			s = "";
			for (int n = 1; n <= 4; n++) s = s .. String.Format("doorway %d: %.1f face to face; ", n, abs(Past(EF + n, Mouth(EX + n))));
			Info("the depth behind the face (the door sector between a hinge doorway's two faces): " .. s .. String.Format("Ajar's recesses: 142 %.1f, 243 %.1f, 144 %.1f, 241 %.1f", Depth(BIG_E), Depth(GREEN_E), Depth(FD_E), Depth(FX_E)));
		}
	}

	// === MODE=3: the old selves AFTER ===========================================================================
	int openedAt, shutAt;
	void OldSelves(Actor mo)
	{
		// (a) door 1 in its own doorway: AFTER id's door. USE opens it, it shuts itself, a monster opens it
		if (At()) { Info("doorway 1 AFTER: " .. Line_(AF + 1) .. "; " .. Line_(AX + 1)); UseAt(mo, AF + 1, 32); openedAt = 0; shutAt = 0; }
		if (Seg(40) && tt == 39) Check("a1OpensByUse", Opening(DoorSec(AF + 1)) >= 56 && !L(AF + 1).getPortalDestination(), String.Format("open %.0f", Opening(DoorSec(AF + 1))));
		Walk(mo, "a1WalkedThrough", AF + 1, AX + 1, 30);
		Walk(mo, "a1WalkedBack", AX + 1, AF + 1, 30);
		if (Seg(260))
		{
			if (!shutAt && Opening(DoorSec(AF + 1)) < 1) shutAt = tic;
			if (tt == 259) Check("a1ShutsItself", shutAt > 0, String.Format("shut at %d", shutAt));
		}
		if (At()) { PutImp(Off(AX + 1, 64), InAngle(AX + 1) + 180); imp.speed = 8; imp.target = mo; imp.SetState(imp.SeeState); PoseV(mo, Off(AF + 1, 200), InAngle(AF + 1) + 180); mo.player.cheats &= ~CF_NOTARGET; }
		if (Seg(120))
		{
			if (imp && imp.target != mo) imp.target = mo;
			if (tt == 119) { Check("a1MonsterOpens", Opening(DoorSec(AF + 1)) > 40, String.Format("open %.0f; imp %s", Opening(DoorSec(AF + 1)), Where(imp))); mo.player.cheats |= CF_NOTARGET; if (imp) imp.Destroy(); }
		}
		// (b) door 1 into doorway 3 on the eve (door 3 carried): AFTER doorway 3 has door 1's old self, shut, Doom's manner
		if (At()) { h.carried = null; HangIn(door[1], EF + 3, mo); }
		if (At()) Check("b13MovedState", hg.afterState[3] == AjarHinge.S_MOVED && hg.afterOwner[3] == 1 && Opening(DoorSec(AF + 3)) < 1 && !L(AF + 3).getPortalDestination() && Walled(AX + 1, "BIGDOOR7") && L(AX + 1).special == 12,
			Line_(AF + 3) .. "; " .. Line_(AX + 1));
		if (At()) Check("c1SealedFromFront", hg.afterState[1] == AjarHinge.S_SEALED && Walled(AF + 1, "AJHSEAL"), Line_(AF + 1));
		Stopped(mo, "c1SealedWalk", AF + 1);
		if (At()) Check("c3SealedFarFace", Walled(AX + 3, "AJHSEAL"), Line_(AX + 3) .. " (door 3 hangs nowhere AFTER: in hand)");
		Stopped(mo, "c3SealedWalkFromOwnRoom", AX + 3);
		Stopped(mo, "b13ShutStops", AF + 3);
		if (At()) UseAt(mo, AF + 3, 32);
		if (Seg(40) && tt == 39) Check("b13OpensByUse", Opening(DoorSec(AF + 3)) >= 56 && LinkedTo(AF + 3, AX + 1) && LinkedTo(AX + 1, AF + 3), String.Format("open %.0f; ", Opening(DoorSec(AF + 3))) .. Line_(AF + 3));
		Walk(mo, "b13ToOwnRoom", AF + 3, AX + 1, 30);
		Walk(mo, "b13Back", AX + 1, AF + 3, 30);
		if (Seg(260))
		{
			if (tt == 0) shutAt = 0;
			if (!shutAt && Opening(DoorSec(AF + 3)) < 56) shutAt = tic;
			if (tt == 259) Check("b13ShutsItselfPortalOff", shutAt > 0 && !L(AF + 3).getPortalDestination() && Walled(AX + 1, "BIGDOOR7"), String.Format("shut at %d; ", shutAt) .. Line_(AF + 3));
		}
		// from the moved door's own room: USE at its far face opens the doorway's door
		if (At()) UseAt(mo, AX + 1, 32);
		if (Seg(40) && tt == 39) Check("b13OpensFromOwnRoom", Opening(DoorSec(AF + 3)) >= 56 && LinkedTo(AX + 1, AF + 3), String.Format("open %.0f", Opening(DoorSec(AF + 3))));
		Walk(mo, "b13FromOwnRoom", AX + 1, AF + 3, 30);
		// a monster opens it (the imp in room 8, the player beyond the far face in room 0)
		if (Seg(200))
		{
			if (tt == 0) { PutImp(Off(AF + 3, 96), InAngle(AF + 3) + 180); imp.speed = 8; imp.target = mo; imp.SetState(imp.SeeState); PoseV(mo, Off(AX + 1, 160), InAngle(AX + 1)); mo.player.cheats &= ~CF_NOTARGET; shutAt = 0; }
			if (imp && imp.health > 0) { imp.target = mo; if (!shutAt && Opening(DoorSec(AF + 3)) > 56) shutAt = tic; }
			if (tt == 199)
			{
				Check("b13MonsterOpens", shutAt > 0, String.Format("opened at %d; imp %s", shutAt, Where(imp)));
				Info("b13: the imp after 200 tics: " .. Where(imp) .. String.Format("; %.0f past the far face", imp ? -Past(AX + 1, imp.pos.xy) : 0));
				mo.player.cheats |= CF_NOTARGET;
				if (imp) imp.Destroy();
			}
		}
		// seen and shot both ways through it while open
		if (At()) UseAt(mo, AF + 3, 32);
		if (Seg(40) && tt == 39) { PutImp(Off(AX + 1, 120), InAngle(AX + 1) + 180); PoseAt(mo, AF + 3, 120); }
		if (At()) { Check("b13SeenFromRoom", SeesThrough(imp, mo), Where(imp)); Check("b13ShotFromDoorway", ShotThrough(mo, imp, AF + 3, AX + 1), Where(imp)); }
		if (At()) { PutImp(Off(AF + 3, 120), InAngle(AF + 3) + 180); PoseAt(mo, AX + 1, 120); }
		if (At()) { Check("b13SeenFromDoorway", SeesThrough(imp, mo), Where(imp)); Check("b13ShotFromRoom", ShotThrough(mo, imp, AX + 1, AF + 3), Where(imp)); if (imp) imp.Destroy(); }
		// nothing AFTER comes down: USE with a door in hand at an AFTER face
		if (At()) { Info("in hand: " .. DoorS(h.carried)); UseAt(mo, AF + 2, 32); }
		if (At()) Check("afterNothingComesOff", h.carried == door[3] && door[2].frame == F(EF + 2) && Said("Ten years on its hinges"), SaidNow());
		// re-hung on the eve while the player stands AFTER: AFTER follows at once
		if (At()) { PoseAt(mo, AF + 3, 64); HangIn(door[3], EF + 1, mo); }
		if (Seg(2) && tt == 1) Check("rehungWhileAfter", hg.afterState[1] == AjarHinge.S_MOVED && hg.afterOwner[1] == 3 && hg.afterState[3] == AjarHinge.S_MOVED && !Walled(AF + 1, "AJHSEAL"),
			AjarHinge.stateNames[hg.afterState[1]] .. " " .. AjarHinge.stateNames[hg.afterState[3]] .. "; " .. Line_(AF + 1));
		// the swap AFTER: both doorways Doom's doors onto each other's rooms; walked through both
		if (At()) UseAt(mo, AF + 1, 32);
		if (Seg(40) && tt == 39) Check("swapOpens", Opening(DoorSec(AF + 1)) >= 56 && LinkedTo(AF + 1, AX + 3), Line_(AF + 1));
		Walk(mo, "swap31To30", AF + 1, AX + 3, 30);
		if (At()) Info("after the walk: door sector 3 AFTER open " .. Opening(DoorSec(AF + 3)) .. " (held while doorway 1 is open: what came through is not stuck)");
		// both back home on the eve, the player on the eve: AFTER id's doors again
		if (At()) { Carry(door[3]); h.UseFrame(F(EF + 3), mo); Carry(door[1]); h.UseFrame(F(EF + 1), mo); h.carried = null; }
		if (Seg(2) && tt == 1) Check("homeAgainDoom", hg.afterState[1] == AjarHinge.S_DOOM_OWN && hg.afterState[3] == AjarHinge.S_DOOM_OWN && L(AF + 1).special == 12 && !L(AX + 1).getPortalDestination(),
			Line_(AF + 1) .. "; " .. Line_(AX + 1));
	}

	// === MODE=4: the skull doors (the lock stays with the doorway) ==============================================
	Line FindLineNear(Vector2 p, int special)
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.special == special && ((l.v1.p + l.v2.p) / 2 - p).Length() < 8) return l;
		}
		return null;
	}
	void Skulls(Actor mo)
	{
		// the eve asks for no skull: door 4 in its own doorway walked; Hell's red door (82) a bare arch, walked both ways
		Walk(mo, "eve4Through", EF + 4, EX + 4, 30);
		if (At())
		{
			Vector2 m = (-128 + 2 * SHIFT, 1408);
			Pose(mo, m.x + 28, m.y, 180);        // (not on the pillar at x -64..-48)
			Keys(WALKKEY);
			Info(String.Format("the eve's 82: door sector open %.0f", Opening(level.PointInSector(m + (-4, 0)))));
		}
		if (Seg(30) && tt == 29) { Keys(); Check("eve82ArchWest", mo.pos.x < -136 + 2 * SHIFT, Where(mo)); }
		if (At()) { Pose(mo, -136 + 2 * SHIFT - 64, 1408, 0); Keys(WALKKEY); }
		if (Seg(30) && tt == 29) { Keys(); Check("eve82ArchEast", mo.pos.x > -128 + 2 * SHIFT, Where(mo)); }
		// AFTER: id's red door, no red skull: refused
		if (At())
		{
			Line r = FindLineNear((-128 + SHIFT, 1408), 13);
			Info("AFTER's red door face: " .. (r ? String.Format("line %d special %d lock %d", r.Index(), r.special, r.args[3]) : "none"));
			Pose(mo, -128 + SHIFT + 32, 1408, 180);
			PressUse(mo);
		}
		if (Seg(40) && tt == 39) Check("after82RefusesNoSkull", Opening(level.PointInSector((-132 + SHIFT, 1408))) < 1, String.Format("open %.0f", Opening(level.PointInSector((-132 + SHIFT, 1408)))));
		// door 4 (the yellow skull's) in its own doorway AFTER: id's locked door
		if (At()) UseAt(mo, AF + 4, 32);
		if (Seg(40) && tt == 39) Check("a4LockedNoSkull", Opening(DoorSec(AF + 4)) < 1, String.Format("open %.0f", Opening(DoorSec(AF + 4))));
		// door 1 into doorway 4 on the eve (door 4 in hand): no skull asked on the eve
		if (At()) { HangIn(door[1], EF + 4, mo); }
		if (At()) Check("eve1In4", door[1].frame == F(EF + 4) && h.carried == door[4], SaidNow());
		Walk(mo, "eve1In4NoSkull", EF + 4, EX + 1, 30);
		// AFTER: doorway 4 locked, whatever hangs there; from the doorway side and from door 1's own room
		if (At()) { Check("a41Moved", hg.afterState[4] == AjarHinge.S_MOVED && hg.afterOwner[4] == 1 && L(AX + 1).special == 13 && L(AX + 1).args[3] == L(AF + 4).args[3], Line_(AF + 4) .. "; " .. Line_(AX + 1)); UseAt(mo, AF + 4, 32); }
		if (Seg(40) && tt == 39) Check("a41LockedFromDoorway", Opening(DoorSec(AF + 4)) < 1 && !L(AF + 4).getPortalDestination(), String.Format("open %.0f", Opening(DoorSec(AF + 4))));
		if (At()) { UseAt(mo, AX + 1, 32); Info("from door 1's own room: " .. Line_(AX + 1)); }
		if (Seg(40) && tt == 39) Check("a41LockedFromOwnRoom", Opening(DoorSec(AF + 4)) < 1 && Walled(AX + 1, "BIGDOOR7"), String.Format("open %.0f; ", Opening(DoorSec(AF + 4))) .. Line_(AX + 1));
		Stopped(mo, "a41NoWayRoundFromRoom", AX + 1);
		// with the yellow skull: it opens, and leads onto door 1's own room
		if (At()) { mo.GiveInventory("YellowSkull", 1); UseAt(mo, AF + 4, 32); }
		if (Seg(40) && tt == 39) Check("a41OpensWithSkull", Opening(DoorSec(AF + 4)) >= 56 && LinkedTo(AF + 4, AX + 1), String.Format("open %.0f", Opening(DoorSec(AF + 4))));
		Walk(mo, "a41SkullThrough", AF + 4, AX + 1, 30);
		if (Seg(300) && tt == 299) Check("a41ShutAgain", Opening(DoorSec(AF + 4)) < 56 && !L(AF + 4).getPortalDestination(), String.Format("open %.0f", Opening(DoorSec(AF + 4))));
		if (At()) UseAt(mo, AX + 1, 32);
		if (Seg(40) && tt == 39) Check("a41OpensFromRoomWithSkull", Opening(DoorSec(AF + 4)) >= 56 && LinkedTo(AX + 1, AF + 4), String.Format("open %.0f", Opening(DoorSec(AF + 4))));
		Walk(mo, "a41SkullBack", AX + 1, AF + 4, 30);
		// door 4 (the yellow skull's own) on the eve in the plain doorway 2: AFTER not locked there
		if (At()) { mo.TakeInventory("YellowSkull", 1); HangIn(door[4], EF + 2, mo); }
		if (At()) Check("a24Moved", hg.afterState[2] == AjarHinge.S_MOVED && hg.afterOwner[2] == 4 && L(AX + 4).special == 12, Line_(AF + 2) .. "; " .. Line_(AX + 4));
		if (At()) UseAt(mo, AF + 2, 32);
		if (Seg(40) && tt == 39) Check("a24OpensNoSkull", Opening(DoorSec(AF + 2)) >= 56 && LinkedTo(AF + 2, AX + 4), String.Format("open %.0f", Opening(DoorSec(AF + 2))));
		Walk(mo, "a24ToOwnRoom26", AF + 2, AX + 4, 30);
	}

	// === MODE=5: company ===========================================================================================
	const FOLLOW_TRIES = 6;
	int impFollowedAt, impFollowedTry;
	void FollowTrial(Actor mo, int k)
	{
		bool go = !impFollowedAt;
		if (At() && go) { PutImp(Off(AF + 1, 200), InAngle(AF + 1) + 180); imp.speed = 8; imp.target = mo; imp.SetState(imp.SeeState); PoseAt(mo, AF + 1, 48); PressUse(mo); }
		if (Seg(30) && tt == 29 && go) { Into(mo, AF + 1, 48); }
		if (Seg(30) && tt == 29 && go) { Keys(); Info(String.Format("trial %d: the player through doorway 1 AFTER: ", k) .. Where(mo)); PoseV(mo, Off(AX + 2, 220), InAngle(AX + 2) + 180); }
		if (Seg(300) && go)
		{
			if (imp && imp.health > 0 && imp.target != mo) imp.target = mo;
			if (imp && (imp.pos.xy - Off(AX + 2, 100)).Length() < 200 && Past(AX + 2, imp.pos.xy) < 0) { impFollowedAt = tt + 1; impFollowedTry = k; }
			else if (tt == 299) Info(String.Format("trial %d: the imp did not come through: %s; doorway 1 open %.0f", k, Where(imp), Opening(DoorSec(AF + 1))));
		}
	}
	Actor baron;
	int impEveAt;
	Vector2 baronAt;
	int corpsesBefore;
	void Company(Actor mo)
	{
		// a monster AFTER follows the player through a moved old door (door 2 moved into doorway 1 on the eve: AFTER
		// doorway 1 opens onto room 86). Up to FOLLOW_TRIES trials, each the player opening doorway 1 (id's Door_Raise:
		// open about 150 tics), going through and standing in room 86, the imp 200 out in front of the doorway after
		// him: Doom's chase is random, and in about one trial in three (6 of 17 on 2026-12-05) the imp steps aside of the
		// doorway, loses the player's image through it, makes for where the player really is and ends against the
		// hall's wall (traced). The check: it came through in one of six trials (all six fail by chance about once in
		// 500 runs).
		if (At()) { HangIn(door[2], EF + 1, mo); h.carried = null; mo.player.cheats &= ~CF_NOTARGET; }
		for (int k = 1; k <= FOLLOW_TRIES; k++) FollowTrial(mo, k);
		if (At())
		{
			Check("impFollowsThroughMovedDoor", impFollowedAt > 0, impFollowedAt > 0 ? String.Format("through on trial %d of %d, %d tics after the player; %s", impFollowedTry, FOLLOW_TRIES, impFollowedAt, Where(imp)) : Where(imp));
		}
		// through the ten-year door to the eve
		// through the ten-year door to the eve: the player walks through it AFTER with the imp after him, and on (as the
		// three times lab's follow trials: beforetest.zs, Follow)
		if (At()) { if (imp) imp.Destroy(); HangIn(ten, TEN_E, mo); h.carried = null; PoseAt(mo, TEN_A, 40); PutImp(Off(TEN_A, 200), InAngle(TEN_A) + 180); imp.speed = 8; imp.target = mo; imp.SetState(imp.SeeState); impEveAt = 0; }
		if (Seg(20) && tt == 19) Keys(WALKKEY);
		if (Seg(30) && tt == 29) { Keys(); Info("the player through the ten-year door: " .. Where(mo)); Vector2 g = Off(TEN_E, 200); WalkTo(g.x, g.y); }
		if (Seg(500))
		{
			if (imp && imp.health > 0 && !impEveAt && when.TimeOf(imp.pos.xy) == AjarHinge.EVE) impEveAt = tic;
			if (tt == 499) Check("impFollowsToTheEve", impEveAt > 0 && imp && when.TimeOf(imp.pos.xy) == AjarHinge.EVE, String.Format("on the eve at t=%d; ", impEveAt) .. Where(imp));
		}
		// the ten-year door taken down: the imp on the eve shows AFTER as old remains
		if (At()) { corpsesBefore = th.corpses.Size(); imp.speed = 0; imp.target = null; ten.Used(mo); }
		if (Seg(5) && tt == 4)
		{
			int k = -1;
			for (int i = 0; i < th.corpses.Size(); i++) if (th.corpses[i] && th.corpses[i].of == imp && th.corpses[i].at == AjarThen.T_THEN) k = i;
			Check("shutOnEveRemainsAfter", k >= 0 && (th.corpses[k].pos.xy - (imp.pos.xy - (SHIFT, 0))).Length() < 1, String.Format("corpses %d -> %d", corpsesBefore, th.corpses.Size()));
		}
		// killed on the eve: its old corpse AFTER
		if (At()) { imp.bInvulnerable = false; imp.DamageMobj(mo, mo, 5000, 'None'); }
		if (Seg(5) && tt == 4)
		{
			bool got = false;
			for (int i = 0; i < th.corpses.Size(); i++) if (th.corpses[i] && th.corpses[i].who == imp && !th.corpses[i].of && th.corpses[i].at == AjarThen.T_THEN) got = true;
			Check("killedOnEveCorpseAfter", got, String.Format("corpses %d", th.corpses.Size()));
		}
		// a big one's bones are a step: a baron killed on the eve, in the start hall
		if (At()) { baron = Put("BaronOfHell", Off(EF + 1, 160), 0); baron.bDontThrust = true; baronAt = baron.pos.xy; baron.DamageMobj(mo, mo, 5000, 'None'); }
		if (Seg(10) && tt == 9)
		{
			bool step = false;
			Vector2 at = baronAt - (SHIFT, 0);
			let si = ThinkerIterator.Create("AjarKennelStep");
			Actor s;
			while (s = Actor(si.Next())) if ((s.pos.xy - at).Length() < 1) step = true;
			Check("bigBonesStepAfter", step, String.Format("baron died at (%.0f,%.0f), now %s", baronAt.x, baronAt.y, Where(baron)));
		}
		// a monster AFTER and id's doors in their own doorways: as Doom (doorway 4 is door 4's: an imp does not open a key door)
		if (At()) { mo.player.cheats |= CF_NOTARGET; }
	}

	// === MODE=6: the found door (Ajar's narrow RED, 2026-12-05) ==================================================
	Sector Gate() { let it = level.CreateSectorTagIterator(GATE_TAG); int i = it.Next(); if (i < 0) return null; return level.sectors[i]; }
	Line Lever()
	{
		for (int i = 0; i < level.lines.Size(); i++) if (level.lines[i].special == 130 && level.lines[i].args[0] == 950) return level.lines[i];
		return null;
	}
	void FoundDoor(Actor mo)
	{
		if (At())
		{
			Check("foundAsFoundAfter", found && found.frame == F(FD_A) && LinkedTo(FD_A, FX_A) && !found.bInvisible && !found.IsOld(), DoorS(found) .. "; " .. Line_(FD_A));
			Check("foundNotOnEve", !F(FD_E).door && Walled(FD_E), Line_(FD_E) .. "; " .. Line_(FX_E));
			Check("gateShutAfter", Gate() && Opening(Gate()) < 1, String.Format("gate open %.0f", Opening(Gate())));
		}
		// the eve's twin refuses a door brought to it while the found door hangs AFTER (door 1, then GREEN)
		if (At()) { Carry(door[1]); UseAt(mo, FD_E, 32); }
		if (At()) Check("eveTwinRefuses", h.carried == door[1] && !F(FD_E).door && Said("A door hangs in this frame at a later time."), SaidNow());
		if (At()) { h.UseFrame(F(EF + 1), mo); h.carried = null; Carry(green); UseAt(mo, FD_E, 32); }
		if (At()) Check("eveTwinRefusesGreen", h.carried == green && !F(FD_E).door && Said("A door hangs in this frame at a later time."), SaidNow());
		if (At()) { h.UseFrame(F(BIG_E), mo); h.carried = null; }
		Stopped(mo, "eveTwinShut", FD_E);
		// AFTER: USE at its leaf takes it, with FOUND's line
		if (At()) UseLeaf(mo, found);
		if (Seg(2) && tt == 1) Check("foundTakenAfter", h.carried == found && hg.foundTakenSays == 1 && Said("This door was found hanging."), SaidNow());
		if (At()) Check("foundTakenAfterEmpty", !F(FD_A).door && Walled(FD_A), Line_(FD_A));
		// it refuses every other frame, at both times: the ten-year frame AFTER (64), frame 103 on the eve (64)
		if (At()) UseAt(mo, TEN_A, 40);
		if (At()) Check("foundRefusesTenYearFrame", h.carried == found && !F(TEN_A).door && hg.foundRefuseSays == 1 && Said("A found door goes where it was found."), SaidNow());
		if (At()) UseAt(mo, 103, 40);
		if (At()) Check("foundRefusesEveFrame", h.carried == found && !F(103).door && hg.foundRefuseSays == 2, SaidNow());
		// carried through the ten-year door (hung AFTER for this by script): a narrow door passes
		if (At()) { AjarDoor keep = h.carried; Carry(ten); h.UseFrame(F(TEN_A), mo); h.carried = keep; Info("ten-year door hung: " .. DoorS(ten)); }
		Walk(mo, "foundPassesTenYear", TEN_A, TEN_E, 30);
		if (At()) Check("foundInHandOnEve", h.carried == found && TimeOf(mo) == AjarHinge.EVE && hg.narrowSays == 0, Where(mo));
		// hung on the eve in the twin: FOUND's second line; its old self AFTER, rusted
		if (At()) UseAt(mo, FD_E, 32);
		if (Seg(2) && tt == 1) Check("foundHungOnEve", found.frame == F(FD_E) && !h.carried && hg.foundHungSays == 1 && Said("Ten years on it still hangs there"), SaidNow());
		if (At())
		{
			AjarDoor o = F(FD_A).door;
			Check("foundOldSelfAfter", o && o.IsOld() && o.oldOf == found && LinkedTo(FD_A, FX_A), DoorS(o) .. "; " .. Line_(FD_A));
		}
		if (At()) { AjarDoor o = F(FD_A).door; if (o) UseLeaf(mo, o); }
		if (At()) Check("foundOldSelfRusted", F(FD_A).door && F(FD_A).door.IsOld() && !h.carried && Said("Rusted"), SaidNow());
		// its room on the eve, through it; the lever there
		Walk(mo, "eveFoundRoomThrough", FD_E, FX_E, 30);
		if (At())
		{
			Line lv = Lever();
			Vector2 m = (0, 0); if (lv) m = (lv.v1.p + lv.v2.p) / 2;
			Info("the lever: " .. (lv ? String.Format("line %d at (%.0f,%.0f)", lv.Index(), m.x, m.y) : "none"));
			if (lv)
			{
				Vector2 n = (lv.delta.y, -lv.delta.x).Unit();
				if (level.PointInSector(m + n * 32) != lv.frontsector) n = -n;
				Pose(mo, m.x + n.x * 32, m.y + n.y * 32, VectorAngle(-n.x, -n.y));
				PressUse(mo);
			}
		}
		if (Seg(120) && tt == 119) Check("leverOpensGateAfter", Gate() && Opening(Gate()) >= 90, String.Format("gate open %.0f", Opening(Gate())));
		// AFTER through the old self (as a colour door's: standing open) into the room, through the gate to the alcove
		Walk(mo, "afterFoundRoomByOldSelf", FD_A, FX_A, 30);
		if (At())
		{
			Sector g = Gate();
			Vector2 c = (0, 0); if (g) c = g.centerspot;
			Pose(mo, c.x, c.y - 64, 90);
			Keys(WALKKEY);
		}
		if (Seg(40) && tt == 39) { Keys(); Sector g = Gate(); Check("afterThroughTheGate", g && mo.pos.y > g.centerspot.y + 24, Where(mo)); }
		// nothing AFTER of the found door comes down: USE at the old self with a door in hand
		if (At()) { Carry(door[1]); UseLeaf(mo, F(FD_A).door); }
		if (At()) Check("foundOldSelfNotSwapped", h.carried == door[1] && F(FD_A).door && F(FD_A).door.IsOld(), SaidNow());
	}

	// === MODE=7: Monster Condo's machinery measured AFTER (id's own specials, the house as id made it but for the
	// hinge doorways; the coordinator's questions a..h of 2026-12-05). AFTER is MAP27 + (SHIFT, 0); AFTER's tags are
	// id's + 10000 (classic.py, TAG_BASE). Everything here is measured, nothing asserted but what id's specials say.
	Vector2 A(double x, double y) { return (x + SHIFT, y); }
	Sector At2(double x, double y) { return level.PointInSector(A(x, y)); }
	Sector Tagged(int tag, int k = 0)
	{
		let it = level.CreateSectorTagIterator(10000 + tag);
		int i;
		for (int n = 0; (i = it.Next()) >= 0; n++) if (n == k) return level.sectors[i];
		return null;
	}
	string FC(Sector s) { return s ? String.Format("sector %d floor %.0f ceiling %.0f", s.Index(), FZ(s), CZ(s)) : "none"; }
	void PoseA(Actor mo, double x, double y, double ang) { Pose(mo, x + SHIFT, y, ang); }
	void Shoot(Actor mo, double ang) { mo.angle = ang; mo.LineAttack(ang, 1024, 0, 0, 'Hitscan', "BulletPuff"); }
	string WhereA(Actor mo) { return String.Format("(%.0f,%.0f) of MAP27, %s", mo.pos.x - SHIFT, mo.pos.y, FC(mo.CurSector)); }
	void Machinery(Actor mo)
	{
		// (a) the yellow skull from id's start: door 164 by its face (line 90), 161 by the walk-over lines 214/215,
		// door 155 by line 149, into 153 over line 240
		if (At()) { Info("a: before: 164 " .. FC(Tagged(8)) .. "; 161 " .. FC(Tagged(9)) .. "; 155 " .. FC(Tagged(19)) .. "; 144 " .. FC(Tagged(12))); PoseA(mo, 370, -1408, 0); PressUse(mo); }
		if (Seg(60) && tt == 59) { Info("a: line 90 used from the south hall: 164 " .. FC(Tagged(8))); PoseA(mo, 672, -1560, 270); Keys(WALKKEY); }
		if (Seg(20) && tt == 19) Keys();
		if (Seg(80) && tt == 79) { Info("a: over line 214 in 160: 161 " .. FC(Tagged(9)) .. "; 164 " .. FC(Tagged(8)) .. "; the player " .. WhereA(mo)); PoseA(mo, 1248, -1760, 270); PressUse(mo); }
		if (Seg(60) && tt == 59) { Info("a: line 149 used from 151: 155 " .. FC(Tagged(19))); PoseA(mo, 1300, -2000, 0); Keys(WALKKEY); }
		if (Seg(30) && tt == 29) { Keys(); Info("a: walked east from 154: the player " .. WhereA(mo) .. "; yellow skull's sector at (1440,-2144): " .. FC(At2(1440, -2144))); }
		if (Seg(60) && tt == 59) Info("a: after line 240: 144 " .. FC(Tagged(12)));
		// (b) block 97: USE at its north face (line 102, from 95), then at its south face (line 924, from 96); then over 932
		if (At()) { Info("b: 97 " .. FC(Tagged(36))); PoseA(mo, -576, -2150, 270); PressUse(mo); }
		if (Seg(60) && tt == 59) { Info("b: USE from 95 (line 102): 97 " .. FC(Tagged(36))); PoseA(mo, -576, -2330, 90); PressUse(mo); }
		if (Seg(150) && tt == 149) { Info("b: USE from 96 (line 924): 97 " .. FC(Tagged(36))); PoseA(mo, -576, -2190, 270); Keys(WALKKEY); }
		if (Seg(40) && tt == 39) { Keys(); Info("b: walked south over 97 (line 932, from its back): the player " .. WhereA(mo) .. "; 54 is " .. FC(Tagged(41))); PoseA(mo, -576, -2290, 90); Keys(WALKKEY); }
		if (Seg(40) && tt == 39) { Keys(); Info("b: walked north from 96 over 97 (line 932, from its front): the player " .. WhereA(mo)); }
		// (c) door 140 and tag 34: USE from 116 (line 896), from 139 (line 895, no skull); line 745 shot from 43; 892 used in 19
		if (At()) { Info("c: 140 " .. FC(Tagged(39)) .. "; 48 " .. FC(Tagged(34, 0)) .. "; 123 " .. FC(Tagged(34, 1))); PoseA(mo, -1696, -1560, 270); PressUse(mo); }
		if (Seg(40) && tt == 39) { Info("c: USE from 116 (line 896): 140 " .. FC(Tagged(39))); PoseA(mo, -1696, -1640, 90); PressUse(mo); }
		if (Seg(40) && tt == 39) { Info("c: USE from 139 (line 895) with no skull: 140 " .. FC(Tagged(39))); PoseA(mo, -1280, 1740, 90); Shoot(mo, 90); }
		if (Seg(80) && tt == 79) { Info("c: line 745 shot from 43: 48 " .. FC(Tagged(34, 0)) .. "; 123 " .. FC(Tagged(34, 1))); PoseA(mo, -1952, -290, 90); PressUse(mo); }
		if (Seg(80) && tt == 79) Info("c: line 892 used in 19: 140 " .. FC(Tagged(39)));
		// (d) the west arm (7) and room 8: walk west from 7 into 663; USE 651 from 17; walk east; the stairs (610)
		if (At()) { Info("d: 13 " .. FC(Tagged(27)) .. "; 18 " .. FC(At2(-1312, -64)) .. "; 7 " .. FC(At2(-1216, -64)) .. "; 17 " .. FC(At2(-1376, -64))); PoseA(mo, -1200, -64, 180); Keys(WALKKEY); }
		if (Seg(30) && tt == 29) { Keys(); Info("d: walked west in 7: the player " .. WhereA(mo) .. "; 13 " .. FC(Tagged(27))); PoseA(mo, -1380, -64, 0); PressUse(mo); }
		if (Seg(60) && tt == 59) { Info("d: line 651 used from 17: 18 " .. FC(At2(-1312, -64))); PoseA(mo, -1390, -64, 0); Keys(WALKKEY); }
		if (Seg(30) && tt == 29) { Keys(); Info("d: walked east from 17: the player " .. WhereA(mo) .. "; 13 " .. FC(Tagged(27))); }
		if (At())
		{
			string s = "";
			static const int px[] = { -1400, -1440, -1440, -1400, -1500, -1536, -1440, -1376, -1700 };
			static const int py[] = { 300, 330, 220, 120, -150, -64, -64, -64, -64 };
			for (int k = 0; k < 9; k++) s = s .. String.Format("(%d,%d): %s; ", px[k], py[k], FC(At2(px[k], py[k])));
			Info("d: before the stairs: " .. s .. "15 " .. FC(Tagged(26, 0)) .. ", 20 " .. FC(Tagged(26, 1)));
			PoseA(mo, -1390, 488, 180);
			PressUse(mo);
		}
		if (Seg(300) && tt == 299)
		{
			string s = "";
			static const int px[] = { -1400, -1440, -1440, -1400, -1500, -1536, -1440, -1376, -1700 };
			static const int py[] = { 300, 330, 220, 120, -150, -64, -64, -64, -64 };
			for (int k = 0; k < 9; k++) s = s .. String.Format("(%d,%d): %s; ", px[k], py[k], FC(At2(px[k], py[k])));
			Info("d: line 610 used in 8, 300 tics on: " .. s .. "15 " .. FC(Tagged(26, 0)) .. ", 20 " .. FC(Tagged(26, 1)));
			PoseA(mo, -1390, -64, 0);
			Keys(WALKKEY);
		}
		if (Seg(40) && tt == 39) { Keys(); Info("d: walked east from 17 after the stairs: the player " .. WhereA(mo) .. "; 13 " .. FC(Tagged(27))); PoseA(mo, -1420, 380, 270); Keys(WALKKEY); }
		if (Seg(60) && tt == 59) { Keys(); Info("d: walked south from room 8 after the stairs: the player " .. WhereA(mo)); }
		// (e) the octagon: line 596 used from 30 (west of it), then from 29 (east of it, the octagon's side)
		if (At()) { Info("e: 28 " .. FC(Tagged(23, 0)) .. "; 29 " .. FC(Tagged(23, 1))); PoseA(mo, -1040, 480, 0); PressUse(mo); }
		if (Seg(120) && tt == 119) { Info("e: USE from 30: 28 " .. FC(Tagged(23, 0))); PoseA(mo, -930, 480, 180); PressUse(mo); }
		if (Seg(150) && tt == 149) Info("e: USE from 29/28: 28 " .. FC(Tagged(23, 0)) .. "; 29 " .. FC(Tagged(23, 1)) .. "; the player " .. WhereA(mo));
		if (Seg(300) && tt == 299) Info("e: 300 tics later: 28 " .. FC(Tagged(23, 0)));
		// (f) the red skull: the four passages' lines from the hall (716, 717, 718, 715), the blue door, switch 727
		if (At()) { Info("f: 50 " .. FC(Tagged(32)) .. "; 58 " .. FC(Tagged(28)) .. "; 52 " .. FC(Tagged(29)) .. "; 51 " .. FC(Tagged(30)) .. "; 60 " .. FC(Tagged(31))); PoseA(mo, 740, -64, 0); Keys(WALKKEY); }
		if (Seg(12) && tt == 11) { PoseA(mo, 992, -320, 90); Keys(WALKKEY); }
		if (Seg(12) && tt == 11) { PoseA(mo, 1245, -64, 180); Keys(WALKKEY); }
		if (Seg(12) && tt == 11) { PoseA(mo, 992, 190, 270); Keys(WALKKEY); }
		if (Seg(12) && tt == 11) Keys();
		if (Seg(150) && tt == 149) { Info("f: after walking into the four passages: 58 " .. FC(Tagged(28)) .. "; 52 " .. FC(Tagged(29)) .. "; 51 " .. FC(Tagged(30)) .. "; 60 " .. FC(Tagged(31))); mo.GiveInventory("BlueSkull", 1); PoseA(mo, 992, 240, 90); PressUse(mo); }
		if (Seg(50) && tt == 49) { Info("f: the blue door (line 721): 64 " .. FC(At2(992, 276))); PressUse(mo); }
		if (Seg(150) && tt == 149) { Info("f: switch 727 used: 50 " .. FC(Tagged(32))); mo.TakeInventory("BlueSkull", 1); }
		// (g) line 7 in 70; teleporter 827; line 524; door 82 from both sides
		if (At()) { Info("g: 70 " .. FC(Tagged(20)) .. "; 72 " .. FC(At2(640, 1150))); PoseA(mo, 672, 990, 90); PressUse(mo); }
		if (Seg(250) && tt == 249) { Info("g: line 7 used: 70 " .. FC(Tagged(20))); PoseA(mo, 32, 1440, 90); Keys(WALKKEY); }
		if (Seg(20) && tt == 19) { Keys(); Info("g: walked north over 827: the player " .. WhereA(mo)); Info("g: 55 " .. FC(Tagged(24))); PoseA(mo, 1664, 192, 180); Keys(WALKKEY); }
		if (Seg(25) && tt == 24) Keys();
		if (Seg(60) && tt == 59) { Info("g: walked west from 54 over 524: the player " .. WhereA(mo) .. "; 55 " .. FC(Tagged(24))); PoseA(mo, -100, 1408, 180); PressUse(mo); }
		if (Seg(40) && tt == 39) { Info("g: USE at 82 from the cellar (east of it, line 461), no red skull: 82 " .. FC(At2(-132, 1408))); PoseA(mo, -160, 1408, 0); PressUse(mo); }
		if (Seg(40) && tt == 39) Info("g: USE at 82 from the corridor (west of it, line 814): 82 " .. FC(At2(-132, 1408)));
		// (h) line 804 in 47 (door 27 from inside)
		if (At()) { Info("h: 27 " .. FC(Tagged(35))); PoseA(mo, -1536, 1950, 90); PressUse(mo); }
		if (Seg(60) && tt == 59) Info("h: line 804 used in 47: 27 " .. FC(Tagged(35)));
	}

	// === MODE=9: views ===========================================================================================
	void View(Actor mo, int n, Vector2 p, double ang, string what, double pitch = 0)
	{
		if (tic == 20 + 70 * n) { Pose(mo, p.x, p.y, ang, pitch); Info(String.Format("view %d: %s; %s", n + 1, what, Where(mo))); }
	}
	int vt(int n) { return 20 + 70 * n; }
	void Views(Actor mo)
	{
		View(mo, 0, (mo.pos.x, mo.pos.y), 90, "the start, Ajar's room on the eve: the ten-year door and GREEN leaning, the throat into the house");
		View(mo, 1, Off(EF + 1, 160, -40), InAngle(EF + 1) + 180, "the eve: door 1 (BIGDOOR7, its numeral) hung open in its own doorway, from the start hall");
		View(mo, 2, Off(EX + 1, 120), InAngle(EX + 1) + 180, "the eve: door 1's own room (0), its mouth and the numeral over it");
		if (tic == vt(3) - 5) { Carry(door[1]); }
		View(mo, 3, Off(EF + 1, 120), InAngle(EF + 1) + 180, "door 1 taken (in the hand, bottom right): its doorway an empty frame from the start hall");
		View(mo, 4, Off(EX + 1, 120), InAngle(EX + 1) + 180, "... and from its own room: the door shut (AJHB1)");
		if (tic == vt(5) - 5) { h.UseFrame(F(EF + 3), mo); }
		View(mo, 5, Off(EF + 3, 200), InAngle(EF + 3) + 180, "door 1 hung in doorway 3 (door 3 now in the hand): room 0 through it");
		if (tic == vt(6) - 5) { Vector2 lp = Off(EF + 1, 96); door[3].SetOrigin((lp.x, lp.y, FloorAt(lp)), false); door[3].frame = null; door[3].carried = false; h.carried = null; door[3].angle = InAngle(EF + 1); door[3].Show(); }
		View(mo, 6, Off(EF + 1, 260), InAngle(EF + 1) + 180, "door 3 leaning in the start hall (a test pose: no hinge door leans in the lab)");
		if (tic == vt(7) - 5) { door[3].carried = true; h.carried = door[3]; door[3].Hide(); }
		View(mo, 7, Off(AF + 1, 200), InAngle(AF + 1) + 180, "AFTER: doorway 1, left empty on the eve: boarded up for good (AJHSEAL)");
		View(mo, 8, Off(AF + 3, 200), InAngle(AF + 3) + 180, "AFTER: doorway 3, door 1's old self: shut, Doom's manner");
		if (tic == vt(9) - 40) { PoseAt(mo, AF + 3, 32); PressUse(mo); }
		View(mo, 9, Off(AF + 3, 200), InAngle(AF + 3) + 180, "AFTER: doorway 3 opened by USE: room 0 through it");
		View(mo, 10, Off(AF + 2, 200), InAngle(AF + 2) + 180, "AFTER: doorway 2, door 2's old self in its own doorway: id's door as it stands");
		View(mo, 11, Off(EF + 2, 200), InAngle(EF + 2) + 180, "the eve, the same spot: door 2 hung open (the light up, the eve's look)");
		View(mo, 12, Off(FD_A, 96), InAngle(FD_A) + 180, "AFTER: the found door (Ajar's RED) hanging new and open in its frame in id's closet 129");
		View(mo, 13, Off(FD_E, 96), InAngle(FD_E) + 180, "the eve: its twin, an empty frame");
		if (tic == vt(14) - 5) { h.carried = null; HangIn(door[2], BIG_E, mo); h.carried = null; }
		View(mo, 14, Off(BIG_E, 200), InAngle(BIG_E) + 180, "the eve: door 2 hung in Ajar's 128 frame (142): room 86 through it");
		View(mo, 15, (-640 + 2 * SHIFT, -800), 90, "the eve: the middle hall (0), Hell's dressing out, lamps for candles");
		View(mo, 16, (-640 + SHIFT, -800), 90, "AFTER: the same spot as id made it");
		View(mo, 17, (-260 + 2 * SHIFT, 1408), 0, "the eve: Hell's red door (82) a bare arch, from the corridor 77");
		View(mo, 18, (-260 + SHIFT, 1408), 0, "AFTER: id's red door (82), shut, from the corridor 77");
	}
}
