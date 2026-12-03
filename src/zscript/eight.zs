// The eight doors lab (PLAN.md, "The eight doors lab"; tools/classic.py, eight(), builds the level): an engine and
// rules lab for MAP26. Tricks and Traps' room of eight doors (MAP08's start room, piece 1, as it is), each of its
// doors a gate; The Crusher's crusher (MAP06, piece 2, moved by (4096, 0)); Underhalls' red key trap with one closet of
// imps (MAP02, piece 3, moved by (-2048, 0)); and Ajar's room (the start, south of the hub's S door, entered on foot
// through the step behind it). The level is in build/ajar-classic.pk3 only. Nothing of id's is here: coordinates of
// the joined level and ids given by classic.py.
//   MAP=EIGHT ./run.sh                       (by hand)
//   MAP=EIGHT MODE=n tools/smoke.sh          (the tests below)
//
// Gates (the hub's door faces, ids given by classic.py): 4001 N, 4002 NE, 4003 E, 4004 SE, 4005 S, 4006 SW, 4007 W
// (the red key door), 4008 NW (the yellow). Far sides: 201 RED (the crusher box's north wall, 128 wide), 202 BLUE
// (the imps' closet's north wall, 128), 203 GREEN (Ajar's room, west wall, 128), 204 YELLOW (Ajar's room, east wall,
// 64 as Ajar's own doors are). The four doors lean in Ajar's room.
//
// Tests (EightTest): 1 three doors in three gates at once, each walked both ways, one moved to a slanted gate, the
// 64 wide far side in a 128 wide gate, the Doom door as the player meets it; 2 the gates unhung (USE on each, what
// lies behind); 3 the keyed gate (W); 4 the crusher as a far side; 5 behind the trap (the closet); 6 infighting and
// barrels through a door; 7 load times (EIGHT, EIGHT4: the four maps whole, CLASSIC4); 8 the music; 9 views.

class EightTest : EventHandler
{
	const WALKKEY = 0x1900;
	const CX = 4096;                 // The Crusher's offset
	const UX = -2048;                // Underhalls' offset
	const N = 4001; const NE = 4002; const E = 4003; const SE = 4004; const S = 4005; const SW = 4006; const W = 4007; const NW = 4008;
	const FRED = 201; const FBLUE = 202; const FGREEN = 203; const FYELLOW = 204;
	int tic, cur, tt;
	int checks, fails;
	AjarHandler h;
	AjarClassic c;
	AjarDoor red, blue, green, yellow;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "EIGHT"; }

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

	int PieceOf(Actor a) { return a.CurSector.GetUDMFInt('user_piece'); }
	bool InRoom(Actor a) { return a.pos.x > 1856 && a.pos.x < 2176 && a.pos.y > 2024 && a.pos.y < 2344; }
	string Where(Actor a) { return a ? String.Format("(%.1f,%.1f,%.1f) angle %.1f piece %d sector %d", a.pos.x, a.pos.y, a.pos.z, a.angle, PieceOf(a), a.CurSector.Index()) : "gone"; }
	bool Facing(Actor a, double ang) { return abs(Actor.DeltaAngle(a.angle, ang)) < 1; }
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	string Music() { return String.Format("music %s, changes %d, the last at %d (now %d), wanted %s for %d", c.playing, c.musicChanges, c.musicAt, level.maptime, c.doomWant, c.doomWaited); }
	double CZ(Sector s) { return s.ceilingplane.ZatPoint(s.centerspot); }
	double FZ(Sector s) { return s.floorplane.ZatPoint(s.centerspot); }
	double Opening(Sector s) { return s ? CZ(s) - FZ(s) : -1; }

	// --- lines by id: mouth, inward (the side the line faces: the room), along, places ----------------------------
	Line L(int id) { return h.FindLine(id); }
	Sector DoorSec(int gate) { Line l = L(gate); return l ? l.backsector : null; }
	double GateOpen(int gate) { return Opening(DoorSec(gate)); }
	Vector2 Mouth(int id) { Line l = L(id); return (l.v1.p + l.v2.p) / 2; }
	Vector2 Inward(int id) { Line l = L(id); Vector2 d = l.v2.p - l.v1.p; return (d.y, -d.x).Unit(); }
	Vector2 Along(int id) { return L(id).delta.Unit(); }
	Vector2 Off(int id, double k, double side = 0) { return Mouth(id) + Inward(id) * k + Along(id) * side; }
	double InAngle(int id) { Vector2 n = Inward(id); return VectorAngle(n.x, n.y); }
	// how far a point is past the line (behind it: positive), and where along it (0 at v1)
	double Past(int id, Vector2 p) { return -((p - Mouth(id)) dot Inward(id)); }
	double AlongOf(int id, Vector2 p) { return (p - L(id).v1.p) dot Along(id); }
	bool Near(Actor a, int id, double r = 96) { return (a.pos.xy - Mouth(id)).Length() < r; }
	// stand k in front of line id, facing it (in) or away from it into the room
	void PoseAt(Actor mo, int id, double k, bool facingIt = true, double side = 0)
	{
		Vector2 p = Off(id, k, side);
		Pose(mo, p.x, p.y, facingIt ? InAngle(id) + 180 : InAngle(id));
	}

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

	// --- the player's controls (as classic.zs) ------------------------------------------------------------------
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
	// a door hung by script (where the hanging itself is not what is tested)
	void HangIn(AjarDoor d, int id, Actor mo)
	{
		if (d.frame) h.carried = h.Unhang(d.frame);
		h.carried = d;
		d.carried = true;
		d.Hide();
		h.UseFrame(h.FindFrame(id), mo);
	}
	void TakeDown(AjarDoor d)
	{
		if (d.frame) h.Unhang(d.frame);
		h.carried = null;
		d.carried = false;
		d.Hide();
	}
	// a real USE at the leaf of the door hung in gate id, from k in front of the gate
	void UseLeaf(Actor mo, AjarDoor d, int id, double k = 48)
	{
		PoseAt(mo, id, k);
		// a leaf wider than 64 (as wide as its frame: leaf.zs, 2026-12-03) has its middle further out, past the use
		// range from there: then from k short of its middle, on the same line (a leaf of 64: as before)
		Vector2 to = d.pos.xy - mo.pos.xy;
		if (d.Scale.X > 1 && to.Length() > k) { Vector2 p = d.pos.xy - to.Unit() * k; Pose(mo, p.x, p.y, mo.angle); }
		mo.angle = VectorAngle(d.pos.x - mo.pos.x, d.pos.y - mo.pos.y);
		PressUse(mo);
	}
	double AimThrough(Actor mo, int src, int dst, Vector2 p)
	{
		Vector2 img = AjarSight.ImageThrough(L(src), L(dst), p);
		return VectorAngle(img.x - mo.pos.x, img.y - mo.pos.y);
	}
	Actor Put(class<Actor> cls, Vector2 p, double ang = 0, bool still = true)
	{
		Actor a = Actor.Spawn(cls, (p.x, p.y, FloorAt(p)));
		if (!a) return null;
		a.angle = ang;
		if (still) a.speed = 0;
		return a;
	}
	void ClearMonsters(bool keepCloset = false)
	{
		let ti = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(ti.Next()))
			if (a.bIsMonster && !(keepCloset && PieceOf(a) == 3)) { a.ClearCounters(); a.Destroy(); }
	}
	Sector Tagged(int tag)
	{
		let it = level.CreateSectorTagIterator(tag);
		int i = it.Next();
		if (i < 0) return null;
		return level.sectors[i];
	}

	// damage seen, by thing (WorldThingDamaged)
	Array<Actor> hurt, hurtBy;
	Array<int> hurtAmount, hurtTic;
	Array<String> hurtType;
	override void WorldThingDamaged(WorldEvent e)
	{
		if (!Testing() || !e.Thing) return;
		hurt.Push(e.Thing); hurtBy.Push(e.DamageSource); hurtAmount.Push(e.Damage); hurtTic.Push(tic);
		string ty = e.DamageType;
		hurtType.Push(ty);
	}
	int DamageTo(Actor a, string type = "", Actor by = null)
	{
		int n = 0;
		for (int i = 0; i < hurt.Size(); i++)
			if (hurt[i] == a && (type == "" || hurtType[i] ~== type) && (!by || hurtBy[i] == by)) n += hurtAmount[i];
		return n;
	}
	string Hits(Actor a, string type = "")
	{
		string s = "";
		for (int i = 0; i < hurt.Size(); i++)
			if (hurt[i] == a && (type == "" || hurtType[i] ~== type))
				s = s .. String.Format(" %d@%d(%s by %s)", hurtAmount[i], hurtTic[i], hurtType[i], hurtBy[i] ? "" .. hurtBy[i].GetClassName() : "-");
		return s == "" ? "none" : s;
	}

	// the piece the player was in last tic, and the tic it changed (crossings)
	int lastPiece, pieceChangedAt;      // lastPiece -1 at tic 1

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
			c = AjarClassic.Get();
			lastPiece = -1;
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.args[1] == 1) red = d;
				else if (d.args[1] == 2) blue = d;
				else if (d.args[1] == 3) green = d;
				else if (d.args[1] == 4) yellow = d;
			}
			mo.player.cheats |= CF_GODMODE;
			if (mode != 4 && mode != 5) mo.player.cheats |= CF_NOTARGET;
			if (mode != 5 && mode != 9) ClearMonsters();
			if (mode == 9)
			{
				// the closet's imps kept, idle: Ajar's door sight (AjarSense) taken from them, so that they stand as
				// MAP02 has them for the pictures (MODE=5 has them both ways)
				ClearMonsters(true);
				let ti = ThinkerIterator.Create("Actor");
				Actor a;
				while (a = Actor(ti.Next())) if (a.bIsMonster) imps.Push(a);
				noSense = true;
			}
			Info(String.Format("doors red %d blue %d green %d yellow %d; start %s; %s", red != null, blue != null, green != null, yellow != null, Where(mo), Music()));
			for (int id = N; id <= NW; id++)
			{
				Line l = L(id);
				if (!l) { Info(String.Format("gate %d: no line", id)); continue; }
				Sector ds = l.backsector;
				Vector2 inw = Inward(id);
				Info(String.Format("gate %d: line %d, %.2f wide, special %d (%d,%d,%d,%d), portal %d, door sector %d %.0f..%.0f opens to %.0f (%.0f high), frame %d; inward (%.3f,%.3f)",
					id, l.Index(), l.delta.Length(), l.special, l.args[0], l.args[1], l.args[2], l.args[3], l.isLinePortal(), ds ? ds.Index() : -1,
					ds ? FZ(ds) : 0, ds ? CZ(ds) : 0, ds ? AjarDoomLab.OpenTop(ds) : 0, ds ? AjarDoomLab.OpenTop(ds) - FZ(ds) : 0, h.FindFrame(id) != null, inw.x, inw.y));
			}
			for (int id = FRED; id <= FYELLOW; id++)
			{
				Line l = L(id);
				if (!l) { Info(String.Format("far side %d: no line", id)); continue; }
				Vector2 p = Off(id, 32);
				Vector2 mth = Mouth(id);
				Info(String.Format("far side %d: line %d, %.2f wide, mouth (%.0f,%.0f), 32 in front: piece %d", id, l.Index(), l.delta.Length(), mth.x, mth.y,
					level.PointInSector(p).GetUDMFInt('user_piece')));
			}
		}
		int pc = PieceOf(mo);
		if (pc != lastPiece) { lastPiece = pc; pieceChangedAt = tic; }
		cur = 2;
		if (mode == 1) Gates(mo);
		else if (mode == 2) Unhung(mo);
		else if (mode == 3) Keyed(mo);
		else if (mode == 4) Crusher(mo);
		else if (mode == 5) Closet(mo);
		else if (mode == 6) Infighting(mo);
		else if (mode == 8) Musics(mo);
		else if (mode == 9) { StripSense(); Views(mo); }
		Drive(mo);
		if (mode != 7 && mode != 9 && tic == cur + 2) Console.Printf("AJARTEST eightDone=1 checks=%d failed=%d", checks, fails);
	}

	Line lineUsed;
	int lineUsedAt, monsterUseShown;
	override void WorldLinePreActivated(WorldEvent e)
	{
		if (Testing() && e.ActivatedLine) { lineUsed = e.ActivatedLine; lineUsedAt = tic; }
		if (Testing() && e.ActivatedLine && e.Thing && !e.Thing.player && tic > monsterUseShown + 35) { monsterUseShown = tic; Info("(a monster's line activations are shown once in 35 tics)"); }
		if (Testing() && e.ActivatedLine && (!e.Thing || e.Thing.player || tic > monsterUseShown + 35)) Info(String.Format("tic %d: line %d (special %d, id %d) activated by %s, type %d", tic, e.ActivatedLine.Index(),
			e.ActivatedLine.special, e.ActivatedLine.GetID(0), e.Thing ? e.Thing.GetClassName() : 'none', e.ActivationType));
	}

	// --- walking through: k in front of `from`, into it, for n tics; then where it came out -------------------------
	void Into(Actor mo, int from, double k = 48, double side = 0) { PoseAt(mo, from, k, true, side); Keys(WALKKEY); }
	// came out of line `to` into its room, facing away from it
	bool CameOut(Actor mo, int to, int piece)
	{
		return PieceOf(mo) == piece && Near(mo, to, 260) && Past(to, mo.pos.xy) < 0 && Facing(mo, InAngle(to));
	}
	string OutAt(Actor mo, int to) { return String.Format("%s; %.1f in front of %d, %.1f along it", Where(mo), -Past(to, mo.pos.xy), to, AlongOf(to, mo.pos.xy)); }

	// === MODE=1: three doors in three gates at once, walked both ways; one moved; widths ===========================
	double openWhenCrossed;
	void Walk(Actor mo, string name, int gate, int far, int piece, double side = 0)
	{
		if (At()) Into(mo, gate, 48, side);
		if (Seg(30))
		{
			if (lastPiece == piece && pieceChangedAt == tic) openWhenCrossed = GateOpen(gate);
			if (tt == 29) { Keys(); Check(name .. "Through", CameOut(mo, far, piece), OutAt(mo, far) .. String.Format("; the door %.0f open when crossed", openWhenCrossed)); }
		}
		if (At()) Into(mo, far, 60, -side);
		if (Seg(40) && tt == 39) { Keys(); Check(name .. "Back", CameOut(mo, gate, 1), OutAt(mo, gate)); }
	}
	void HangByUse(Actor mo, AjarDoor d, int gate, string name)
	{
		if (At()) { d.Used(mo); if (h.carried != d) { h.carried = d; d.carried = true; d.Hide(); Info(name .. ": taken by script"); } }
		if (At()) PoseAt(mo, gate, 48);
		if (At()) PressUse(mo);
		if (At()) Check(name, d.frame && d.frame.args[0] == gate && !h.carried, h.said);
	}
	// how deep the room behind gate id's face is: the nearest wall (a one-sided or blocking line) behind it, between its two ends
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
	static const string names[] = { "N", "NE", "E", "SE", "S", "SW", "W", "NW" };
	Vector2 landA, landB;
	int pieceA, pieceB;
	void Gates(Actor mo)
	{
		if (At())
		{
			int n = 0;
			for (int id = N; id <= NW; id++) if (L(id) && h.FindFrame(id) && L(id).special != 156 && !L(id).isLinePortal() && GateOpen(id) < 1) n++;
			Check("eightGatesUnhungAndShut", n == 8, String.Format("%d of 8 gates: a line with its id, a frame, its own special, no portal, the door shut", n));
		}
		// RED into E, by a real USE; then walked at once: the door opens as the player comes
		HangByUse(mo, red, E, "redHungInE");
		if (At()) Into(mo, E);
		if (Seg(30))
		{
			if (lastPiece == 2 && pieceChangedAt == tic) { openWhenCrossed = GateOpen(E); Info(String.Format("crossed E into the crusher %d tics after the hanging, the door %.0f open", tt + 2, openWhenCrossed)); }
			if (tt == 0 || tt == 4 || tt == 8) Info(String.Format("E's door %.1f open, %d tics after the hanging; %s", GateOpen(E), tt + 2, Where(mo)));
			if (tt == 29) { Keys(); Check("redEThrough", CameOut(mo, FRED, 2), OutAt(mo, FRED)); }
		}
		if (At()) Into(mo, FRED, 60);
		if (Seg(40) && tt == 39) { Keys(); Check("redEBack", CameOut(mo, E, 1), OutAt(mo, E)); }
		// GREEN into N, BLUE into S
		HangByUse(mo, green, N, "greenHungInN");
		if (Seg(20) && tt == 19) Info(String.Format("N's door %.0f open", GateOpen(N)));
		Walk(mo, "greenN", N, FGREEN, 0);
		HangByUse(mo, blue, S, "blueHungInS");
		if (Seg(20) && tt == 19) Info(String.Format("S's door %.0f open", GateOpen(S)));
		Walk(mo, "blueS", S, FBLUE, 3);
		if (At()) Check("threeHungAtOnce", red.frame && red.frame.args[0] == E && green.frame && green.frame.args[0] == N && blue.frame && blue.frame.args[0] == S
			&& GateOpen(E) > 96 && GateOpen(N) > 96 && GateOpen(S) > 96, String.Format("doors open: E %.0f, N %.0f, S %.0f", GateOpen(E), GateOpen(N), GateOpen(S)));
		// all three again, one after the other, with all three hanging
		Walk(mo, "redAgain", E, FRED, 2);
		Walk(mo, "greenAgain", N, FGREEN, 0);
		Walk(mo, "blueAgain", S, FBLUE, 3);
		// GREEN taken out of N by its leaf (a real UNE) and hung in NE, which is on the slant and 124.45 wide (GREEN's far
		// side is 128): where the walk comes out, both ways
		if (At()) UseLeaf(mo, green, N);
		if (At()) Check("greenTakenFromN", h.carried == green && !green.frame, h.said);
		if (Seg(60) && tt == 59) Check("nShutsWhenGreenGoes", GateOpen(N) < 1, String.Format("N's door %.1f open; its special %d", GateOpen(N), L(N).special));
		if (At()) PoseAt(mo, NE, 48);
		if (At()) PressUse(mo);
		if (At()) Check("greenHungInNE", green.frame && green.frame.args[0] == NE && !h.carried, h.said);
		if (Seg(20) && tt == 19) Info(String.Format("NE's door %.0f open", GateOpen(NE)));
		Walk(mo, "greenNE", NE, FGREEN, 0);
		Walk(mo, "greenNEOffMiddle", NE, FGREEN, 0, 40);
		// YELLOW, whose far side is 64 wide as Ajar's doors are, in N (128): the two halves of N
		if (At()) { yellow.Used(mo); if (h.carried != yellow) { h.carried = yellow; yellow.carried = true; yellow.Hide(); } }
		if (At()) PoseAt(mo, N, 48);
		if (At()) PressUse(mo);
		if (At()) Check("yellowHungInN", yellow.frame && yellow.frame.args[0] == N, h.said);
		if (Seg(20) && tt == 19) Info(String.Format("N's door %.0f open", GateOpen(N)));
		for (int k = 0; k < 2; k++)
		{
			double side = k ? 32 : -32;
			if (At()) Into(mo, N, 48, side);
			if (Seg(30) && tt == 29)
			{
				Keys();
				if (k) { landB = mo.pos.xy; pieceB = PieceOf(mo); } else { landA = mo.pos.xy; pieceA = PieceOf(mo); }
				Info(String.Format("through N %.0f along its middle: %s", side, OutAt(mo, FYELLOW)));
			}
		}
		if (At())
		{
			double a = AlongOf(FYELLOW, landA), b = AlongOf(FYELLOW, landB);
			bool aIn = pieceA == 0 && a > 0 && a < 64, bIn = pieceB == 0 && b > 0 && b < 64;
			Check("narrowFarSideTakesOneHalf", aIn != bIn, String.Format("N's half at -32: %.1f along YELLOW's far side (0..64), piece %d; at +32: %.1f along, piece %d", a, pieceA, b, pieceB));
			Vector2 o = aIn ? landB : landA;
			Info(String.Format("the other half came out at (%.1f,%.1f): %.1f along 204, %.1f in front of it; in sector %d (piece %d), %s", o.x, o.y, aIn ? b : a, -Past(FYELLOW, o),
				level.PointInSector(o).Index(), level.PointInSector(o).GetUDMFInt('user_piece'), InRoom(mo) ? "inside the room's walls" : "outside the room"));
		}
		// every gate with GREEN hung in it (the keyed two opened with their keys first): walked through, or stopped
		if (At())
		{
			TakeDown(yellow); TakeDown(red); TakeDown(blue); TakeDown(green);
			mo.GiveInventory("RedCard", 1); mo.GiveInventory("YellowCard", 1);
		}
		for (int k = 0; k < 2; k++)
		{
			int id = k ? NW : W;
			if (At()) PoseAt(mo, id, 48);
			if (At()) PressUse(mo);
			if (Seg(40) && tt == 39) Info(String.Format("%s opened with its key: %.0f open", names[id - N], GateOpen(id)));
		}
		for (int k = 0; k < 8; k++)
		{
			int id = N + k;
			if (At()) HangIn(green, id, mo);
			if (Seg(25)) {}
			if (At()) Into(mo, id);
			if (Seg(30) && tt == 29)
			{
				Keys();
				bool through = CameOut(mo, FGREEN, 0);
				double dep = Depth(id);
				// the player's box is square, along x and y: across a slanted face it reaches radius * (|x| + |y|) of the
				// face's normal, 22.6 for 16
				Vector2 n = Inward(id);
				double reach = mo.radius * (abs(n.x) + abs(n.y));
				Check("walk" .. names[k] .. "ThroughIffDeeperThanTheBoxReaches", through == (dep > reach + 0.1), String.Format("through %d; the room behind the face %.1f deep, the player's box reaches %.1f past its middle; the door %.0f open; %s",
					through, dep, reach, GateOpen(id), through ? OutAt(mo, FGREEN) : String.Format("stopped %.1f before the face", -Past(id, mo.pos.xy))));
			}
		}
	}

	// === MODE=2: the gates unhung: USE on each from the hub, then a walk in =======================================
	void Unhung(Actor mo)
	{
		for (int k = 0; k < 8; k++)
		{
			int id = N + k;
			if (At()) PoseAt(mo, id, 48);
			if (At()) PressUse(mo);
			if (Seg(40) && tt == 39) Info(String.Format("%s: USE; the door %.1f open after 40 tics, special now %d", names[k], GateOpen(id), L(id).special));
			if (At()) Keys(WALKKEY);
			if (Seg(30) && tt == 29)
			{
				Keys();
				double past = Past(id, mo.pos.xy);
				double open = GateOpen(id);
				string where = String.Format("door %.1f open; %.1f past the face; %s", open, past, Where(mo));
				Info(String.Format("%s: %.2f wide, the room behind its face %.1f deep", names[k], L(id).delta.Length(), Depth(id)));
				if (id == W || id == NW) Check("unhung" .. names[k] .. "RefusedWithoutItsKey", open < 1 && past < 0, where);
				else
				{
					Check("unhung" .. names[k] .. "Opens", open > 56, where);
					if (id == N || id == E) Check("unhung" .. names[k] .. "OntoIdsRoom", past > 30 && PieceOf(mo) == 1, where);
					if (id == S) Check("unhungSOntoAjarsRoom", PieceOf(mo) == 0, where);
				}
			}
		}
		// the S door from Ajar's room (its far face was given the face's DR special)
		if (Seg(150)) {}
		if (At()) { Pose(mo, 2016, 2310, 90); Info(String.Format("S's door %.1f open (closed by its own wait?)", GateOpen(S))); }
		if (At()) PressUse(mo);
		if (Seg(40) && tt == 39) Check("sOpensFromAjarsRoom", GateOpen(S) > 56, String.Format("door %.1f open", GateOpen(S)));
		if (At()) Keys(WALKKEY);
		if (Seg(40) && tt == 39) { Keys(); Check("ajarsRoomIntoTheHubOnFoot", PieceOf(mo) == 1 && mo.pos.y > 2368, Where(mo)); }
		if (At())
		{
			string s = "";
			for (int k = 0; k < 8; k++) s = s .. String.Format(" %s %.0f", names[k], GateOpen(N + k));
			Info("the doors now (open height):" .. s);
		}
	}

	// === MODE=3: the keyed gate: NW, Tricks and Traps' yellow door (D1, open stay, yellow; NW, the red, is 16 deep behind: MODE=1) ================================
	void Keyed(Actor mo)
	{
		if (At()) PoseAt(mo, NW, 48);
		if (At()) PressUse(mo);
		if (Seg(40) && tt == 39) Check("yellowDoorRefusesWithoutKey", GateOpen(NW) < 1, String.Format("door %.1f open; special %d lock %d", GateOpen(NW), L(NW).special, L(NW).args[3]));
		HangByUse(mo, green, NW, "greenHungInTheYellowDoor");
		if (Seg(60) && tt == 59) Check("lockedGateNotHeldOpen", GateOpen(NW) < 1, String.Format("door %.1f open", GateOpen(NW)));
		if (At()) Into(mo, NW);
		if (Seg(30) && tt == 29) { Keys(); Check("blockedFromTheHub", PieceOf(mo) == 1 && Past(NW, mo.pos.xy) < 0, OutAt(mo, NW)); }
		if (At()) Into(mo, FGREEN, 60);
		if (Seg(40) && tt == 39) { Keys(); Check("blockedFromGreensFarSide", PieceOf(mo) == 0 && InRoom(mo), Where(mo)); }
		if (At()) PoseAt(mo, NW, 48);
		if (At()) { lineUsed = null; h.said = ""; PressUse(mo); Info(String.Format("USE at the locked gate, GREEN hung: the line had it %d; said '%s'; locked %d; the leaf at %s, the player %s",
			lineUsed == L(NW), h.said, AjarDoomLab.LockedGate(NW), Where(green), Where(mo))); }
		if (Seg(40) && tt == 39) Check("useWithADoorHungGoesToTheLock", lineUsed == L(NW) && GateOpen(NW) < 1 && green.frame && green.frame.args[0] == NW && !h.carried, String.Format("the line had the USE %d; door %.1f open", lineUsed == L(NW), GateOpen(NW)));
		if (At()) Check("lockedGateNoPortal", !L(NW).isLinePortal(), String.Format("portal %d", L(NW).isLinePortal()));
		// GREEN taken out of the locked gate by its leaf, and hung again
		if (At()) UseLeaf(mo, green, NW);
		if (At()) Check("greenTakenFromTheLockedGateByItsLeaf", h.carried == green && !green.frame, h.said);
		HangByUse(mo, green, NW, "greenHungInTheLockedGateAgain");
		if (At()) { mo.GiveInventory("YellowCard", 1); Info("given the yellow card"); }
		if (At()) PressUse(mo);
		if (Seg(40) && tt == 39) Check("yellowKeyOpensIt", GateOpen(NW) > 56 && green.frame && green.frame.args[0] == NW && L(NW).isLinePortal(), String.Format("door %.1f open, special now %d, portal %d", GateOpen(NW), L(NW).special, L(NW).isLinePortal()));
		if (At()) Into(mo, NW);
		if (Seg(30) && tt == 29) { Keys(); Check("throughTheYellowDoorToGreen", CameOut(mo, FGREEN, 0), OutAt(mo, FGREEN)); }
		if (At()) Into(mo, FGREEN, 60);
		if (Seg(40) && tt == 39) { Keys(); Check("backThroughTheYellowDoor", CameOut(mo, NW, 1), OutAt(mo, NW)); }
		// GREEN taken out: what the yellow door is then
		if (At()) UseLeaf(mo, green, NW);
		if (At()) Check("greenTakenFromTheYellowDoor", h.carried == green && !green.frame, h.said);
		if (Seg(60) && tt == 59) Info(String.Format("GREEN gone: the yellow door %.1f open, special %d", GateOpen(NW), L(NW).special));
		if (At()) { h.DropDoor(green, mo); h.carried = null; green.SetOrigin((2048, 2064, 8), false); PoseAt(mo, NW, 48); }
		if (At()) PressUse(mo);
		if (Seg(40) && tt == 39) Check("yellowDoorOpensAgainByUse", GateOpen(NW) > 56, String.Format("USE with the yellow card: door %.1f open, special %d", GateOpen(NW), L(NW).special));
		if (Seg(200) && tt == 199) Check("yellowDoorStaysOpenAsDoomsD1", GateOpen(NW) > 56, String.Format("door %.1f open 240 tics after", GateOpen(NW)));
		// hung again: held open (the door was opened with its key once)
		HangByUse(mo, green, NW, "greenHungAgain");
		if (Seg(40) && tt == 39) Check("unlockedGateHeldOpenAgain", GateOpen(NW) > 56, String.Format("door %.1f open", GateOpen(NW)));
	}

	// === MODE=4: the crusher as a far side ========================================================================
	Sector crush;
	double crushTop;
	int startedAt;
	Actor imp, inMouth, atGate;
	int impThroughAt, impDeadAt;
	Array<double> ceilLog;
	int crossedAt, lowAt, upAt;
	double lowest;
	void Crusher(Actor mo)
	{
		if (At())
		{
			crush = Tagged(20013);
			crushTop = CZ(crush);
			lowest = crushTop;
			HangIn(red, E, mo);
			Info(String.Format("the crusher: sector %d, floor %.0f, ceiling %.0f; RED in %d", crush.Index(), FZ(crush), crushTop, red.frame ? red.frame.args[0] : 0));
		}
		// the switch (MAP06's line 587, S1), pressed from the hall: the crusher starts
		if (At()) Pose(mo, CX + 486, 800, 0);
		if (At()) { PressUse(mo); startedAt = tic; }
		if (Seg(35) && tt == 34) Check("switchStartsTheCrusher", CZ(crush) < crushTop - 16, String.Format("ceiling %.1f after 35 tics (%.0f at rest)", CZ(crush), crushTop));
		// into the hub, an imp after the player; through RED into the crusher box, which is coming down; on across the
		// box and off its south edge (128 down to the hall: an imp does not follow down that)
		if (At())
		{
			PoseAt(mo, E, 100);
			imp = Put("DoomImp", Off(E, 240), InAngle(E) + 180, false);
			imp.target = mo;
			imp.SetState(imp.SeeState);
			Keys(WALKKEY);
		}
		if (Seg(45) && tt == 44) { Keys(); Check("playerInTheCrusher", PieceOf(mo) == 2 && crush == mo.CurSector, Where(mo) .. String.Format("; ceiling %.0f", CZ(crush))); WalkTo(CX - 160, 860); }
		// the imp comes through or not; two zombies stand still from 150 tics after the switch: one in the far side's
		// mouth (its middle in the recess, 8 in front of the portal line), one in the hub's gate E (8 in front of the face)
		if (Seg(560))
		{
			double cz = CZ(crush);
			if (cz < lowest) lowest = cz;
			if (!impThroughAt && imp && imp.health > 0 && PieceOf(imp) == 2) { impThroughAt = tic; Info(String.Format("the imp came through RED %d tics after the switch: %s", tic - startedAt, Where(imp))); }
			if (!impDeadAt && imp && imp.health <= 0) { impDeadAt = tic; Info(String.Format("the imp dead %d tics after the switch: %s; ceiling %.1f", tic - startedAt, Where(imp), cz)); }
			if (tic - startedAt == 150)
			{
				inMouth = Put("ZombieMan", Off(FRED, 8), InAngle(FRED));
				atGate = Put("ZombieMan", Off(E, 8), InAngle(E));
				inMouth.bNoTarget = true; atGate.bNoTarget = true;
				Info(String.Format("zombies: in RED's far side's mouth %s; in the gate E %s", Where(inMouth), Where(atGate)));
			}
			if (tt % 40 == 0) ceilLog.Push(cz);
			// the player under it, without godmode, for 12 tics, once it is below a player's height
			if (!lowAt && cz < FZ(crush) + 50)
			{
				lowAt = tic;
				Pose(mo, CX - 100, 1000, 90);
				mo.player.cheats &= ~CF_GODMODE;
				mo.A_SetHealth(100);
				Info(String.Format("the player into the box: ceiling %.1f, floor %.1f", cz, FZ(crush)));
			}
			if (lowAt && tic == lowAt + 12)
			{
				mo.player.cheats |= CF_GODMODE;
				int d = DamageTo(mo, "Crush");
				Check("playerCrushedTakesDoomsDamage", d > 0, String.Format("crush damage %d in 12 tics:%s; health %d", d, Hits(mo, "Crush"), mo.health));
				mo.A_SetHealth(100);
				Pose(mo, CX - 160, 860, 90);
			}
			if (!upAt && cz > lowest + 0.5) { upAt = tic; Info(String.Format("the ceiling turns at %.1f, %d tics after the switch", lowest, tic - startedAt)); }
		}
		if (At())
		{
			string s = "";
			for (int i = 0; i < ceilLog.Size(); i++) s = s .. String.Format(" %.0f", ceilLog[i]);
			Info("the crusher's ceiling every 40 tics from the switch + 80:" .. s);
			Check("impFollowedThroughRed", impThroughAt > 0, String.Format("through at %d; %s, its target %s", impThroughAt, Where(imp), imp && imp.target ? "" .. imp.target.GetClassName() : "none"));
			Check("impCrushed", impThroughAt > 0 && (imp == null || imp.health <= 0) && DamageTo(imp, "Crush") > 0, String.Format("%s; crush damage%s", Where(imp), Hits(imp, "Crush")));
			Info(String.Format("the zombie in the far side's mouth: health %d, %s; crush damage%s", inMouth ? inMouth.health : -1, Where(inMouth), Hits(inMouth, "Crush")));
			Check("zombieInTheGateNotCrushed", atGate && atGate.health > 0 && DamageTo(atGate, "Crush") == 0, String.Format("health %d; %s; all damage%s", atGate ? atGate.health : -1, Where(atGate), Hits(atGate)));
		}
		// the ceiling going back up, high enough for a zombie (56): the one in the gate steps through it into the box
		if (Seg(150) && tt == 149) Info(String.Format("ceiling %.1f", CZ(crush)));
		if (At())
		{
			bool fits = atGate && atGate.TestMobjLocation();
			int n = 0;
			if (atGate) for (int k = 0; k < 6; k++) if (atGate.TryMove(atGate.pos.xy - Inward(E) * 8, 0)) n++;
			Check("gateZombieNotStuck", fits && atGate && PieceOf(atGate) == 2, String.Format("ceiling %.1f; fitted %d; %d of 6 steps of 8 made; %s", CZ(crush), fits, n, Where(atGate)));
		}
		// the stop: the player crosses line 303 (the box's east edge, WR) from the stairs
		if (At()) Pose(mo, CX + 40, 960, 180);
		if (At()) Keys(WALKKEY);
		if (Seg(20))
		{
			if (!crossedAt && mo.pos.x < CX) { crossedAt = tic; Keys(); crushTop = CZ(crush); Info(String.Format("crossed line 303: %s; ceiling %.1f", Where(mo), crushTop)); }
			if (tt == 19) Keys();
		}
		if (Seg(35) && tt == 34) Check("crossingTheEdgeStopsIt", crossedAt && abs(CZ(crush) - crushTop) < 0.01, String.Format("ceiling %.2f, %.2f when crossed", CZ(crush), crushTop));
	}

	// === MODE=5: behind the trap: BLUE's far side in the closet of imps ===========================================
	Array<Actor> imps;
	int firstSeen;
	int Aware()
	{
		int n = 0;
		for (int k = 0; k < imps.Size(); k++) if (imps[k] && imps[k].health > 0 && imps[k].target) n++;
		return n;
	}
	string ImpsSeen(Actor mo)
	{
		string s = "";
		for (int k = 0; k < imps.Size(); k++)
		{
			Actor a = imps[k];
			if (!a) continue;
			double to = VectorAngle(mo.pos.x - a.pos.x, mo.pos.y - a.pos.y);
			s = s .. String.Format(" [imp at (%.0f,%.0f) facing %.0f, ambush %d, the player %.0f away at %.0f off its facing, target %s]", a.pos.x, a.pos.y, a.angle, a.bAmbush,
				(a.pos.xy - mo.pos.xy).Length(), abs(Actor.DeltaAngle(a.angle, to)), a.target ? "" .. a.target.GetClassName() : "none");
		}
		return s;
	}
	// MAP02's skill 3 imps of the closet (things 25, 26, 27: facing 270, ambush), where they stand in the level
	static const double IMPX[] = { 1392, 1424, 1472 };
	void FreshImps(bool sense)
	{
		for (int k = 0; k < imps.Size(); k++) if (imps[k]) { imps[k].ClearCounters(); imps[k].Destroy(); }
		imps.Clear();
		for (int k = 0; k < 3; k++)
		{
			Actor a = Actor.Spawn("DoomImp", (UX + IMPX[k], 944, 8));
			a.angle = 270;
			a.bAmbush = true;
			imps.Push(a);
		}
		noSense = !sense;
		firstSeen = 0;
	}
	bool noSense;
	// AjarSense is given in WorldThingSpawned, after the spawn: taken away every tic
	void StripSense()
	{
		if (!noSense) return;
		for (int k = 0; k < imps.Size(); k++) if (imps[k]) { let si = imps[k].FindInventory("AjarSense"); if (si) si.Destroy(); }
	}
	int nearAt;
	void Closet(Actor mo)
	{
		StripSense();
		if (At())
		{
			let ti = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(ti.Next()))
			{
				if (!a.bIsMonster) continue;
				if (PieceOf(a) == 3 && a.pos.y > 900) imps.Push(a);
				else { Info("other monster " .. Where(a)); a.ClearCounters(); a.Destroy(); }
			}
			Info(String.Format("%d imps in the closet; its door %.1f open;%s", imps.Size(), Opening(Tagged(30001)), ImpsSeen(mo)));
			HangIn(blue, E, mo);
		}
		// A: Ajar's rule as it is: the player stands in the hub 160 in front of E, BLUE hung there (the closet's north
		// wall, behind the imps)
		if (At()) PoseAt(mo, E, 160);
		if (Seg(70))
		{
			if (!firstSeen && Aware())
			{
				firstSeen = tic;
				Vector2 img = AjarSight.ImageThrough(L(FBLUE), L(E), mo.pos.xy);
				double d = 1e9;
				for (int k = 0; k < imps.Size(); k++) d = min(d, (imps[k].pos.xy - img).Length());
				Info(String.Format("an imp is aware %d tics after the player stood in front of E, %.0f from the nearest through the door;%s", tt, d, ImpsSeen(mo)));
			}
			if (tt == 69) Check("doorSightWakesThemFromTheHub", firstSeen > 0, String.Format("%d of %d aware; the first after %d tics", Aware(), imps.Size(), firstSeen ? firstSeen - (tic - 69) : -1));
		}
		// B: Doom's own look alone (the imps without AjarSense, Ajar's door sight): fresh imps, the player walks in
		// through BLUE and stops 24 inside the closet's north wall, behind them and more than 64 from each
		if (At()) { FreshImps(false); Into(mo, E); }
		if (Seg(40))
		{
			if (PieceOf(mo) == 3 && -Past(FBLUE, mo.pos.xy) >= 24 && fwd) { Keys(); mo.vel = (0, 0, 0); }
			if (!firstSeen && Aware()) { firstSeen = tic; Info(String.Format("an imp is aware as he comes in, after %d tics;%s", tt, ImpsSeen(mo))); }
			if (tt == 39) { Keys(); Check("inTheClosetBehindThem", PieceOf(mo) == 3, OutAt(mo, FBLUE)); Info("as he stands:" .. ImpsSeen(mo)); }
		}
		if (Seg(175))
		{
			if (!firstSeen && Aware()) { firstSeen = tic; Info(String.Format("an imp is aware after %d quiet tics", tt)); }
			if (tt == 174) Check("unawareWhileQuietBehindThem", Aware() == 0, String.Format("%d aware after 175 quiet tics:%s", Aware(), ImpsSeen(mo)));
		}
		// a step nearer: 48 behind the nearest (within 64, Doom's MELEERANGE, in which a monster sees behind it)
		if (At())
		{
			Actor a = null;
			double best = 1e9;
			for (int k = 0; k < imps.Size(); k++) if (imps[k] && (imps[k].pos.xy - mo.pos.xy).Length() < best) { best = (imps[k].pos.xy - mo.pos.xy).Length(); a = imps[k]; }
			if (a) Pose(mo, a.pos.x + 24, a.pos.y + 32, 270);
			Info("a step nearer:" .. ImpsSeen(mo));
		}
		if (Seg(35))
		{
			if (!nearAt && Aware()) { nearAt = tic; Info(String.Format("within 64, behind: aware after %d tics;%s", tt, ImpsSeen(mo))); }
			if (tt == 34) Check("seenWithin64Behind", Aware() > 0, String.Format("%d aware after 35 tics;%s", Aware(), ImpsSeen(mo)));
		}
		// noise: fresh imps again, the player back 24 inside the wall, a shot's noise (P_NoiseAlert)
		if (At()) { FreshImps(false); PoseAt(mo, FBLUE, 24, false); }
		if (Seg(35) && tt == 34) Info(String.Format("before the noise: %d aware", Aware()));
		if (At()) { mo.SoundAlert(mo); Info("noise (SoundAlert) in the closet"); }
		if (Seg(35) && tt == 34) Check("noiseWakesThem", Aware() == imps.Size(), String.Format("%d of %d aware after the noise;%s", Aware(), imps.Size(), ImpsSeen(mo)));
		// killed there; the trap's line then opens an empty closet
		if (At())
		{
			for (int k = 0; k < imps.Size(); k++) if (imps[k] && imps[k].health > 0) imps[k].DamageMobj(mo, mo, 1000, 'None', DMG_FORCED);
			Info(String.Format("the imps killed; the closet's door %.1f open", Opening(Tagged(30001))));
		}
		if (At()) Pose(mo, UX + 1176, 476, 90);
		if (At()) Keys(WALKKEY);
		if (Seg(40) && tt == 39)
		{
			Keys();
			int n = 0, open = 0;
			let it = level.CreateSectorTagIterator(30001);
			int i;
			string s = "";
			while ((i = it.Next()) >= 0) { n++; if (Opening(level.sectors[i]) > 56) open++; s = s .. String.Format(" sector %d %.0f", i, Opening(level.sectors[i])); }
			Check("trapOpensTheEmptyCloset", n == 2 && open == 2, String.Format("%d of %d tag-1 doors open:%s; %s; red card %d", open, n, s, Where(mo), mo.CountInv("RedCard")));
		}
		// into the hall and the open closet, and out through BLUE's far side into the hub
		if (At()) Pose(mo, UX + 1480, 860, 90);
		if (At()) WalkTo(UX + 1504, 940);
		if (Seg(30)) {}
		if (At()) Into(mo, FBLUE, 50);
		if (Seg(40) && tt == 39) { Keys(); Check("fromTheHallThroughTheClosetToTheHub", CameOut(mo, E, 1), OutAt(mo, E)); }
	}

	// === MODE=6: infighting and barrels through a door (RED in E: the hub and the crusher box) ======================
	Actor shooter, hit, lure, barrel, byIt, across;
	int hitAt, shots;
	bool reached, led;
	double nearestMouth;
	void Infight(Actor mo, string kind, class<Actor> shooterCls, int from, class<Actor> hitCls, int to)
	{
		if (At())
		{
			if (shooter) shooter.Destroy();
			if (hit) hit.Destroy();
			shooter = Put(shooterCls, Off(from, 160), InAngle(from) + 180);
			hit = Put(hitCls, Off(to, 160), InAngle(to) + 180, false);
			hit.bAmbush = false;
			hitAt = 0; shots = 0; reached = false; led = false; nearestMouth = 1e9;
			if (!lure) lure = Actor.Spawn("AjarLure", shooter.pos);
			Vector2 img = AjarSight.ImageThrough(L(from), L(to), hit.pos.xy);
			lure.SetOrigin((img.x, img.y, shooter.pos.z), false);
			Info(String.Format("%s: the %s at %s, the %s at %s; seen through the door at (%.0f,%.0f)", kind, shooter.GetClassName(), Where(shooter), hit.GetClassName(), Where(hit), img.x, img.y));
		}
		// the shooter fires at the other's image every 20 tics until one hits (Doom's spread: a zombieman's bullet hits
		// an imp 320 off about one shot in six), for 420 tics at the most
		if (Seg(420))
		{
			if (!hitAt && DamageTo(hit, "", shooter) > 0) { hitAt = tic; Info(String.Format("%s: hit after %d tics (%d shots):%s", kind, tt, shots, Hits(hit))); }
			if (!hitAt && tt % 20 == 0 && shooter) { shots++; shooter.target = lure; shooter.SetState(shooter.MissileState); }
			if (tt == 419)
			{
				Check(kind .. "HitThroughTheDoor", hitAt > 0, Hits(hit));
				Check(kind .. "HitOneTakesTheShooter", hit && hit.target == shooter, String.Format("its target: %s", hit && hit.target ? "" .. hit.target.GetClassName() : "none"));
				if (shooter) { shooter.target = null; shooter.SetState(shooter.SpawnState); }
			}
		}
		if (Seg(350))
		{
			if (hit && hit.health > 0)
			{
				double d = (hit.pos.xy - Mouth(to)).Length();
				if (d < nearestMouth) nearestMouth = d;
				if (!reached && PieceOf(hit) == PieceOf(shooter)) { reached = true; Info(String.Format("%s: the hit one in the shooter's piece %d tics after the shots: %s", kind, tt + 1, Where(hit))); }
				let se = AjarSense(hit.FindInventory("AjarSense"));
				if (se && se.via) led = true;
			}
			// Ajar's door rule (AjarSense) leads a monster through a door only after the player: one after another
			// monster is left to Doom's chase, which walks at where the other really is, not at the door
			if (tt == 349)
			{
				Check(kind .. "HitOneNotLedToTheDoor", !led, String.Format("made for a door %d", led));
				Info(String.Format("%s: the hit one in the shooter's piece at some time %d; nearest it came to the door's far side %.0f; now %s, target %s",
					kind, reached, nearestMouth, Where(hit), hit && hit.target ? "" .. hit.target.GetClassName() : "none"));
			}
		}
	}
	void Barrels(Actor mo, string kind, int far, int near)
	{
		// the barrel 40 in front of line `far`, a zombie beside it (64 to its side); a zombie 40 in front of `near` and 64
		// to its side (on the other side of the door: 102 from the barrel through it, out of the line of fire); the
		// player 200 in front of `near` shoots the barrel through the door
		if (At())
		{
			barrel = Put("ExplosiveBarrel", Off(far, 40));
			byIt = Put("ZombieMan", Off(far, 40, 64));
			across = Put("ZombieMan", Off(near, 40, 64));
			PoseAt(mo, near, 200);
			Info(String.Format("%s: barrel %s; beside it %s; across the door %s", kind, Where(barrel), Where(byIt), Where(across)));
		}
		// a level shot first (as a player aims through a door: autoaim does not see through it), then, if the barrel
		// stands, one aimed at its middle as the door's z offset puts it (the floors in front of the two lines)
		if (At())
		{
			double a = AimThrough(mo, near, far, barrel.pos.xy);
			mo.angle = a;
			Actor puff = mo.LineAttack(a, 4096, 0, 100, 'Hitscan', "BulletPuff", LAF_NORANDOMPUFFZ);
			double sz = mo.pos.z + mo.height * 0.5 + PlayerPawn(mo).AttackZOffset;
			double dz = FloorAt(Off(near, 2)) - FloorAt(Off(far, 2));
			Info(String.Format("%s: a level shot at %.1f from z %.1f; its puff %s; the barrel's top %.1f as seen through the door (its floor %.0f, the floors at the two lines %.0f and %.0f)",
				kind, a, sz, puff ? Where(puff) : "none", barrel.pos.z + barrel.height + dz, barrel.pos.z, FloorAt(Off(near, 2)), FloorAt(Off(far, 2))));
		}
		if (Seg(5)) {}
		if (At() && barrel && barrel.health > 0)
		{
			double a = AimThrough(mo, near, far, barrel.pos.xy);
			Vector2 img = AjarSight.ImageThrough(L(near), L(far), barrel.pos.xy);
			double sz = mo.pos.z + mo.height * 0.5 + PlayerPawn(mo).AttackZOffset;
			double tz = barrel.pos.z + barrel.height * 0.5 + FloorAt(Off(near, 2)) - FloorAt(Off(far, 2));
			double pitch = atan2(sz - tz, (img - mo.pos.xy).Length());
			Actor puff = mo.LineAttack(a, 4096, pitch, 100, 'Hitscan', "BulletPuff", LAF_NORANDOMPUFFZ);
			Info(String.Format("%s: the level shot missed; one aimed %.2f down; its puff %s", kind, pitch, puff ? Where(puff) : "none"));
		}
		if (Seg(55) && tt == 54)
		{
			Check(kind .. "BarrelGoesOff", !barrel || barrel.health <= 0, barrel ? String.Format("health %d", barrel.health) : "gone");
			Check(kind .. "BlastHurtsWhatStandsByIt", DamageTo(byIt) > 0, String.Format("%d:%s", DamageTo(byIt), Hits(byIt)));
			Check(kind .. "NoBlastThroughTheDoor", DamageTo(across) == 0, String.Format("%d:%s", DamageTo(across), Hits(across)));
			if (byIt) byIt.Destroy();
			if (across) across.Destroy();
			if (barrel) barrel.Destroy();
		}
	}
	void Infighting(Actor mo)
	{
		if (At()) HangIn(red, E, mo);
		Infight(mo, "projectile", "DoomImp", E, "ShotgunGuy", FRED);
		Infight(mo, "hitscan", "ZombieMan", FRED, "DoomImp", E);
		if (At()) { if (shooter) shooter.Destroy(); if (hit) hit.Destroy(); }
		Barrels(mo, "intoTheCrusher", FRED, E);
		Barrels(mo, "intoTheHub", E, FRED);
	}

	// === MODE=8: the music ========================================================================================
	// (since 2026-12-02, PLAN.md "Music: a change by place waits until the one playing has had 30 seconds": a change
	// by place waits until the wanted music has been the same 70 tics and the one playing has had 30 s)
	int changes, waitFrom, waitStart;
	bool sawBefore;
	// the 70 tics alone (the one playing has had its 30 s): not at 69 tics after the pose at the tic before, at 70
	void Wait70(string name, string before, string after, Actor mo)
	{
		if (Seg(69) && tt == 68) Check(name .. "Waits", c.playing == before && level.maptime - c.musicAt > AjarClassic.MUSIC_MIN_TICS, Music());
		if (At()) Check(name .. "After70", c.playing == after && c.musicAt == level.maptime, Music());
	}
	// the 30 s: a segment of MUSIC_MIN_TICS + 72 tics from the pose (or the flag) at the tic before; the change is due
	// 30 s after the last one (and not before the 70 tics): not at the tic before, however long the new one has been
	// wanted; at it exactly
	void WaitMusic(string name, string before, string after, Actor mo)
	{
		int MIN = AjarClassic.MUSIC_MIN_TICS, n = MIN + 72;
		if (!Seg(n)) return;
		if (tt == 0) { waitFrom = c.musicAt; waitStart = level.maptime; sawBefore = false; }
		int due = max(waitFrom + MIN, waitStart + AjarClassic.DOOM_MUSIC_WAIT - 1);
		if (level.maptime == due - 1)
		{
			sawBefore = true;
			Check(name .. "NotBeforeThirtySeconds", c.playing == before && c.doomWant == after && c.doomWaited >= AjarClassic.DOOM_MUSIC_WAIT,
				String.Format("%d tics since the last change; ", level.maptime - waitFrom) .. Music());
		}
		if (tt == n - 1) Check(name .. "AtThirtySeconds", sawBefore && c.playing == after && c.musicAt == due && due == waitFrom + MIN,
			String.Format("%d tics after the change before; ", c.musicAt - waitFrom) .. Music());
	}
	void Musics(Actor mo)
	{
		if (At()) { Check("ownMusicAtOnceOnTheFirstTic", c.playing == "AJM_ENGN" && c.musicChanges == 0, Music()); HangIn(red, E, mo); }
		if (At()) Pose(mo, 2016, 2592, 0);
		WaitMusic("hub", "AJM_ENGN", "D_DDTBLU", mo);
		// 30 s in the hub: from then on only the 70-tic wait holds a change
		if (Seg(AjarClassic.MUSIC_MIN_TICS) && tt == 0) Info("30 s in the hub from " .. Music());
		// through RED into The Crusher and back within the wait: nothing changes
		if (At()) { changes = c.musicChanges; Into(mo, E, 48); }
		if (Seg(30) && tt == 29) { Keys(); Info("in the crusher: " .. Music()); }
		if (At()) Into(mo, FRED, 60);
		if (Seg(35) && tt == 34) { Keys(); Check("throughAndBackWithinTheWait", PieceOf(mo) == 1 && c.playing == "D_DDTBLU" && c.musicChanges == changes
			&& level.maptime - c.musicAt > AjarClassic.MUSIC_MIN_TICS, Where(mo) .. "; " .. Music()); }
		if (At()) Pose(mo, CX - 160, 1000, 90);
		Wait70("crusher", "D_DDTBLU", "D_THE_DA", mo);
		if (At()) Pose(mo, UX + 1300, 900, 90);
		WaitMusic("underhalls", "D_THE_DA", "D_STALKS", mo);
		if (At()) Pose(mo, 2016, 2120, 90);
		WaitMusic("ajarsRoom", "D_STALKS", "AJM_ENGN", mo);
		if (At()) Pose(mo, CX - 160, 1000, 90);
		WaitMusic("crusherAgain", "AJM_ENGN", "D_THE_DA", mo);
		// the last fight: the level's own everywhere, at once (an event: 3 s after the last change)
		if (Seg(35) && tt == 34) c.lastFight = true;
		if (At()) Check("lastFightOwnMusicAtOnce", c.playing == "AJM_ENGN" && c.musicAt == level.maptime, Music());
		if (At()) Pose(mo, 2016, 2592, 0);
		if (Seg(100) && tt == 99) Check("lastFightOwnMusicInDoomsRooms", c.playing == "AJM_ENGN" && PieceOf(mo) == 1, Music());
		// the flag off: the 30 s count from the last fight's change
		if (At()) c.lastFight = false;
		WaitMusic("afterTheLastFight", "AJM_ENGN", "D_DDTBLU", mo);
	}

	// === MODE=9: views (tools/smoke_EIGHT_9.cfg: a screenshot at 50 + 70 n) ========================================
	void View(Actor mo, int n, double x, double y, double ang, string what)
	{
		if (tic == 20 + 70 * n) { Pose(mo, x, y, ang); Info(String.Format("view %d: %s; %s", n + 1, what, Where(mo))); }
	}
	void Views(Actor mo)
	{
		View(mo, 0, 2016, 2420, 90, "the hub from its south side, looking north: N, the sky square, NE and NW");
		View(mo, 1, 2060, 2592, 0, "the hub looking east: E shut (a gate, unhung), NE and SE on the slant");
		if (tic == 20 + 70 * 2 - 40) { PoseAt(mo, E, 48); PressUse(mo); }
		View(mo, 2, 2180, 2592, 0, "E opened by USE, unhung: id's room behind it (sector 18 of MAP08, its other ways out walls now)");
		if (tic == 20 + 70 * 3 - 40) { PoseAt(mo, N, 48); PressUse(mo); }
		View(mo, 3, 2016, 2740, 90, "N opened by USE, unhung: id's little room behind it (48 deep), its far wall");
		if (tic == 20 + 70 * 4 - 40) { PoseAt(mo, S, 48); PressUse(mo); }
		View(mo, 4, 2016, 2440, 270, "S opened by USE, unhung: the step and Ajar's room beyond");
		View(mo, 5, 2016, 2080, 90, "Ajar's room from the start: the step and the S door, the doors leaning, GREEN's far side (left), YELLOW's (right)");
		if (tic == 20 + 70 * 6 - 5) HangIn(red, E, mo);
		View(mo, 6, 2110, 2592, 0, "RED hung in E: the crusher box through it");
		View(mo, 7, CX - 160, 960, 90, "the crusher box, RED's far side in its north wall, the hub through it");
		if (tic == 20 + 70 * 8 - 5) { TakeDown(red); HangIn(blue, N, mo); }
		View(mo, 8, 2016, 2700, 90, "BLUE hung in N: the closet, the imps' backs");
		View(mo, 9, UX + 1544, 976, 200, "in the closet at BLUE's far side, behind the imps (BLUE hung in N)");
		if (tic == 20 + 70 * 10 - 5) HangIn(green, NW, mo);
		View(mo, 10, 1920, 2700, 135, "GREEN hung in NW, the yellow door, no key: shut");
		View(mo, 11, 1940, 2184, 180, "GREEN's far side in Ajar's room while it hangs in the locked NW: shut (no portal while the gate is locked)");
		if (tic == 20 + 70 * 12 - 5) { TakeDown(blue); HangIn(yellow, N, mo); }
		View(mo, 12, 2016, 2700, 90, "YELLOW (far side 64 wide) hung in N (128 wide)");
		View(mo, 13, 2100, 2184, 0, "YELLOW's far side in Ajar's room while it hangs in N");
	}
}
