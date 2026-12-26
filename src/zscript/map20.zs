// MAP20 "High Water" (tools/map_highwater.py; the water: water.zs): the tests.
// MAP=MAP20 MODE=n tools/smoke.sh "$PWD/build/smoke20_n" (PLAN.md, the MAP20 write-up)
//   MODE=1 (EXTRA=-nomonsters) the whole level by the answers meant, stage by stage, each
//          level at rest read against the generator's measure (its MapSpots 3101..: args[0]
//          the level x 100), to the wheel turning, the sluice open, the inner gate at the tunnel's east
//          end shut and no way past it, the sluice's bolt drawn in the tunnel (the inner gate goes up),
//          the Doom exit door USEd, the night room's two empty plain brass frames; then the way out
//          built with the Pair (PLAN.md, "MAP20: the way out built with the Pair"): the leaf from 107
//          carried through the sluice (held open by the bolt) into the south brass frame, the company
//          for the walk back, the leaf from 108 into the north one (the south leaf taken down: shut again, hung
//          again: built again; 2026-12-02), and out by its mouth
//   MODE=2 the player in the water: floating up when idle, out onto the ledge, a dive to 113
//          with GREEN, a swim through the TEAL pipe, the lock as written, a pressure door
//          refusing, opening dry and shutting itself (on no one), the float gate
//   MODE=3 "nothing can be lost": K at 96 with BLUE taken down and the player inside; C refilled
//          with the player on the boiler house's side; the lower yard with K full; the gates
//   MODE=4 a tour of fixed views (tools/smoke_MAP20_4.cfg shoots at 78 + 80 n); from view 21 the fountain
//          playing, the wheel close, the circle broken and the fountain dry again (two checks); views 41..44
//          the way out: the exit door open from the hall, the night room behind it (its frames empty);
//          46 the inner gate shut; 47, 48 the sluice's bolt in the tunnel, and drawn; 49 the inner gate up;
//          50..55 the night room's plain brass frames empty with their grates (north, south), BLUE in the
//          south one (the reservoir into the grate), one leaf in the north one, the way out built (north,
//          south); 56..60 the coal dock: dry with the float aground, BLUE in 151, the stream with the float under
//          way, the float at rest under the alcove from the quay, the alcove from the deck
//          61, 62 the cell under the deep end: its door and lamps from the copy's dry pit, and open (its tenants kept)
//   MODE=5 the fights' causes: each water ambush once and when it should (the filter house's two since 2026-12-19); the cells; drowning
//   MODE=6 (EXTRA=-nomonsters) the secret way out: BLUE in 142, the swim to the fourth pane and through
//          it into the left-handed bath, its water at the bath's level every tic, the way back, a mirror
//          pane is a wall, shots through the opening and at a mirror, the bath drained behind the player
//          (at -64 and dry he comes back up the copy's steps at the fourth pane, empty handed and with a leaf,
//          but not in again), the copy's door, the secret, the passage with the leaf into the secret night
//          room: its two empty plain brass frames, one leaf alone and BLUE there end nothing, both leaves
//          hung the secret way out (Exit_Secret), the plain way out untouched; a leaf taken down shuts it again and
//          GREEN swapped for a leaf too, each hung again builds it again (2026-12-02); out by a mouth to secretnext
//          (PLAN.md, "MAP20: the secret way out, built" and "... built by the player")
//   MODE=7 views of the pane wall for tools/highwater_compare.py (tools/smoke_MAP20_7.cfg shoots at
//          78 + 80 n), as built and with AJAR_SBMIRROR=1 (the fourth pane a mirror); the notch views
//   MODE=8 (EXTRA=-nomonsters) the way out built with the Pair, by script: the sluice shuts after a leaf is
//          taken with the bolt not drawn; a run with the leaf from 107 at the sluice (the measure says it comes
//          past: he ends between the gates, the inner gate shut, and the bolt raises it and opens the sluice);
//          with the bolt drawn both stay open; the plain brass frames take BLUE (the reservoir into the grate,
//          nothing else) and GREEN (nothing) as any frame; one leaf there opens onto its twin's frame (U runs
//          out down the grate; walked through into U), with BLUE in the other no way out, shut it is a wall
//          and ends nothing; a leaf comes down again while its twin hangs elsewhere; both hung: the way out;
//          a leaf taken down again shuts it, GREEN swapped for one too, each hung again builds it again (until
//          2026-12-02 they stayed). Then Vadim's case: both leaves taken down from the built way out, one at a
//          time, carried (posed) to the secret night room, the secret way out built with them, out by it
//   MODE=9 (EXTRA=-nomonsters) the coal dock, the float and the stream (PLAN.md, "MAP20: the coal dock, the float
//          and the stream"), each number against the measure's (MapSpot 3151): the float aground at load; BLUE alone
//          (Q at its brim, the float still); the three ways not into the alcove (wading at the brim, a run and a run
//          with strafe from the quay, onto the float from the quay at the brim); the stream west (its crossing time,
//          the stop 64 short of the end wall, Q held, the deck); from the quay onto the deck and into the alcove
//          (the secret); the float aground under the alcove, and in by it; down the west notch to 152 with the float
//          before it, GREEN taken down and carried up; the stream turned round; the ride from the east end; a
//          player in the float's way (it waits, he is not hurt); GREEN alone grounds it
//   MODE=10 (with monsters: the lodgers kept, every other monster cleared) the lodgers, and water in a frame (PLAN.md,
//          "MAP20: the lodgers, and water in a frame"): the cooling hall's as found knocks at 111 only (112 and 113 under
//          water) and goes back into it; the dock's knocking at 151 stays in when Q comes through BLUE in 152 (the line,
//          once), and BLUE alone keeps it in; out of 152, BLUE in 151 brings Q: shut out, it fights on (not drowned);
//          the lock's kept in by a leaf hung where it knocks; out on the shelf with K at 96, BLUE to 133 (K 184): shut
//          out, it drowns; each lodger keeps to its own frames and never uses one with a door or water in it
//   MODE=11 (with monsters: the cell's tenants kept, every other monster cleared; the player not NOTARGET) the cell under
//          the deep end (PLAN.md, "MAP20: the cell under the deep end"), against the measure's numbers (MapSpot 3152):
//          shut at load, its tenants asleep, deaf, left-handed, a noise at its door not heard; BLUE in 142 (the door
//          refuses at 0, its lamp red), BLUE down, a leaf in 141 under water, the swim with the twin through the fourth
//          pane, the copy's door and passage (secret 1), the twin in a secret frame: the bath dry in the measure's time;
//          back down the copy's steps, USE: open, the tenants awake; into the cell (secret 2), the megasphere; BLUE in 142
//          again with the leaves hung (-96): the door waits on the player in its doorway and on an imp, shuts once clear,
//          refuses; out by the steps, the leaf from 141 and the secret way out as MODE=6 builds it
//   MODE=12 (EXTRA=-nomonsters) the race, a second answer to the cell (PLAN.md, "The race: a second answer, accepted"): the
//          bath filled and BLUE taken down, BLUE in 113, the twin in 112, the leaf in 141 last; the swim through the fourth
//          pane before the bath is under -24; the door frees by itself; down to it, USE, the secret (1 of 3)
//   MODE=13 (the classic package's MAP20 only, tools/smoke_MAP20_13.cfg) the cistern north of the pump house (PLAN.md,
//          "MAP20: the cistern, as built"): at load nobody in the wing, the doorway shut to monsters, the find; the wing
//          in no music box; the views; then on foot from the pump house into the cistern, to the find and back
//   MODE=14 (EXTRA=-nomonsters) the changing room's back stair (PLAN.md, "MAP20: a second way out of the changing room, and
//          the slow music after the Pair's company", 2026-12-17), Vadim's case: at load its door (the gallery's tag) shut and
//          not opened by a USE from the changing room; the ledge door, and north from it into the corridor up to cr1 (the
//          new line, not the old one at x 1184): both bolts drawn; a TEAL leaf in the west secret frame, BLUE in 101 (P at
//          96, its pressure door held), the bath dry; from the copy's pit up its steps and through the pane by his own
//          walk, out of the bath, its door, P's door refusing, through the back stair's door, up both flights to cr1 and
//          on to the pump corridor; again with BLUE in 102 (P at 224)
//   MODE=15 (EXTRA=-nomonsters, tools/smoke_MAP20_15.cfg shoots at 40, 150, 185, 220, 255, 290) the back stair's views
//          and its door from its bolt side: the door shut from the changing room; a real USE there does nothing; a real
//          USE from the stair's foot opens it (and the gallery's door); the door open from the changing room; the first
//          flight from the foot; the second from the landing; the top from cr1; down the second flight from the top
//   MODE=16 and 17 (EXTRA=-nomonsters, TIMEOUT=600) at the very start, before the bolt is drawn (2026-12-17), BLUE hung
//          in 101 (16, the run from the nearest he can hang it: x 704) or 102 (17) and the player running at once to P's
//          pressure door: it shuts before him (as soon as water rises), the back stair's door still bolted; then the
//          player put in the changing room all the same (as past a monster in the doorway): the bolt is drawn for him
//   MODE=23, 24 and 25 (EXTRA=-nomonsters, TIMEOUT=600; 2026-12-19) the filter house (PLAN.md, "MAP20: the filter house, as
//          built") with the blank cut at 162, 163 and 164: the key by each, the cabinet by 162 and 164 and never by
//          163, the levels at rest read against the measure (MapSpots 3170, 3171), the squeeze refusing GREEN, the
//          exit door refusing without key 3 and opening with it (HouseKey; the comment over House)
//   MODE=26 (+vid_preferbackend 2, his GLES) the filter house's views (tools/smoke_MAP20_26.cfg); through its frames
//   MODE=64 (with monsters; tools/fought.sh MAP20 64 <out>) the fought walk (foughtwalk.zs; PLAN.md, "The fought walk:
//          MAP20's walk", 2026-12-25): the way of mode 1 on foot and swimming, no god mode, the doors carried in his hands
// MODE=1 also walks the filter house for key 3 before the exit door (5b; 2026-12-19); it checks the buoys (one in each of P, C, T, K, L, U, at the surface or on the floor, none in the
// swimming bath or its copy) and the fountain (dry before the wheel turns, playing while it turns)
class HighWaterTest : EventHandler
{
	const TP = 21; const TC = 22; const TT = 23; const TK = 24; const TL = 25; const TU = 26; const TSB = 27;
	const PD_P = 41; const PD_E2 = 42; const PD_CA = 43; const PD_CB = 44; const PD_T = 45; const PD_K = 46;
	const GD_TAG = 61; const GW_TAG = 62; const LEDGE_TAG = 63; const YARD_TAG = 64; const SLUICE = 65;
	const FOUNTAIN_TAG = 7067;  // the lower yard's fountain (map_highwater.FOUNTAIN_TAG: water.zs FOUNTAIN + the chute's 67)
	const FRONT = 1000;         // + frame number: before the frame, facing it (map_highwater.test_spot)
	const EXPECT = 3100;        // + n: the measure's levels at rest (map_highwater.EXPECT)
	const E_P102 = 1; const E_C112 = 2; const E_C113 = 3; const E_PIPE = 4; const E_K131 = 5; const E_K133 = 6;
	const E_L109 = 7; const E_CIRCLE = 8; const E_P101 = 9; const E_T121 = 10; const E_PIPE_NOBLUE = 11;
	const E_SB142 = 12; const E_SB141 = 13;
	const TSBL = 30;            // the left-handed bath (a FOLLOW basin: the swimming bath's level)
	const PANE4 = 1440; const PANE4_FAR = 1441;     // the fourth pane's portal line, and its image in the copy
	const CX = -1664; const CY = -2048;                 // a point (x, y) of the bath is (CX - x, y + CY) in the copy
	const GLASS = -848;
	const WALKKEY = 0x1900;
	const RUNKEY = 0x3200;
	const RUN = 16.7;
	// the way out built with the Pair (map_highwater: BRASS_S, BRASS_N, BOLT_TID / BOLT_LINE, PAIR_COMPANY)
	const BRASS_S = 194; const BRASS_N = 195;
	const BOLT_LINE = 9665;
	const HOME_MOUTH = 590;
	const PAIR_COMPANY = 66;
	const BOLT_SPOT = 2031;
	const GATE_TAG = 68; const GATE_TID = 9865; const GATE_X = 5568;     // the tunnel's inner gate (map_highwater.GATE)
	const TR = 28; const TN = 31;   // the reservoir; the night room's grates (an outfall)
	const PAIR_ANY = 7;             // a brass frame of the night room: any door, a pair home (ajarmap.PAIR_ANY)
	// the coal dock (map_highwater: TQ, Q_AMBUSH, ALCOVE_TAG, LIGHTER_LO / _HI / _Y, ALCOVE_Z; MapSpot 3151 the
	// measure's numbers: args[0] Q held by the stream x 100, [1] Q with BLUE alone x 100, [2] and [3] the crossings
	// west and east in tics, [4] the float's move while GREEN alone drains Q x 100)
	const TQ = 33; const Q_AMBUSH = -20; const ALCOVE_TAG = 69; const DOCK_SPOT = 3151;
	const DOCK_LO = 2536; const DOCK_HI = 3352; const DOCK_Y = 1584; const ALCOVE_Z = 36;

	int tic, checks, fails;
	int pc, k, opT, lastPc;
	bool stepped, finished;
	AjarHandler h;
	AjarWaterHandler wh;
	int fwd, side, up, btn;     // keys "held" this tic (Drive)
	Array<int> ambKey, ambAt;   // the water ambushes: cause * 65536 + args[4], and how many there were at the start

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "MAP20"; }

	bool Op() { bool me = k == pc && !stepped; k++; return me; }
	void Next() { pc++; stepped = true; }

	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info t=%d %s", tic, s); }
	string PStr(Vector3 p) { return String.Format("(%.1f,%.1f,%.1f)", p.x, p.y, p.z); }

	Actor Spot(int tid) { return level.CreateActorIterator(tid).Next(); }
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	AjarBasin B(int tag) { return wh.BasinOfTag(tag); }
	double W(int tag) { let b = B(tag); return b ? b.w : -9999; }
	double Measured(int n) { let s = Spot(EXPECT + n); return s ? s.args[0] / 100. : -9999; }
	string Levels()
	{
		return String.Format("P %.2f C %.2f T %.2f K %.2f L %.2f U %.2f SB %.2f", W(TP), W(TC), W(TT), W(TK), W(TL), W(TU), W(TSB));
	}

	// --- the buoys and the fountain ------------------------------------------------------------
	static const int BUOYED[] = { TP, TC, TT, TK, TL, TU };
	AjarBuoy BuoyOf(int tag)
	{
		for (int i = 0; i < wh.buoys.Size(); i++) if (wh.buoys[i] && wh.buoys[i].basin && wh.buoys[i].basin.Tag() == tag) return wh.buoys[i];
		return null;
	}
	// the buoy of basin `tag`: with DRAFT of it under the surface while there is that much water at its spot, else on the floor
	bool BuoyRides(string name, int tag)
	{
		let by = BuoyOf(tag);
		if (!by) { Check(name, false, "no buoy"); return true; }
		double fl = FloorAt(by.pos.xy), w = W(tag);
		bool afloat = B(tag).Wet() && w - AjarBuoy.DRAFT > fl;
		bool ok = afloat ? abs(by.pos.z + AjarBuoy.DRAFT - w) < 2 : abs(by.pos.z - fl) < 1;
		Check(name, ok, String.Format("basin %d: the water %.2f, the floor there %.1f, the buoy's foot %.2f (%s)",
			tag, w, fl, by.pos.z, afloat ? "afloat" : "on the floor"));
		return true;
	}
	void BuoysAtLoad()
	{
		int mine = 0;
		for (int i = 0; i < 6; i++) if (BuoyOf(BUOYED[i])) mine++;
		int house = (BuoyOf(TW) ? 1 : 0) + (BuoyOf(TF) ? 1 : 0) + (BuoyOf(TG) ? 1 : 0);      // (the filter house's three: 2026-12-19)
		Check("buoysSix", mine == 6 && house == 3 && wh.buoys.Size() == 9, String.Format("%d of the six, %d of the filter house's three, %d in all", mine, house, wh.buoys.Size()));
		int inBath = 0;
		for (int i = 0; i < wh.buoys.Size(); i++)
		{
			let by = wh.buoys[i];
			if (!by) continue;
			let t = by.basin ? by.basin.Tag() : 0;
			if (t == TSB || t == TSBL || (by.pos.x < 0 && by.pos.y < 700) || InCopy(by.pos.xy)) inBath++;
		}
		Check("noBuoyInTheBaths", inBath == 0, String.Format("%d in the swimming bath or its copy", inBath));
		int near = 0;
		for (int i = 0; i < wh.buoys.Size(); i++)
		{
			let by = wh.buoys[i];
			for (int j = 0; by && j < wh.frames.Size(); j++)
			{
				Line l = h.FindLine(wh.frames[j].args[0]);
				if (l && ((l.v1.p + l.v2.p) / 2 - by.pos.xy).Length() < 48 + by.radius) near++;
			}
		}
		Check("buoysClearOfTheFrames", near == 0, String.Format("%d within 48 of a frame's mouth", near));
		for (int i = 0; i < 6; i++) BuoyRides(String.Format("buoyAsFound_%d", BUOYED[i]), BUOYED[i]);
	}
	bool FountainWet()
	{
		let s = SectorOf(FOUNTAIN_TAG);
		return s && TexMan.GetName(s.GetTexture(Sector.floor)) ~== "FWATER1";
	}
	AjarFountainJet Jet()
	{
		let it = ThinkerIterator.Create("AjarFountainJet");
		return AjarFountainJet(it.Next());
	}
	void FountainCheck(string name, bool playing)
	{
		let s = SectorOf(FOUNTAIN_TAG);
		let j = Jet();
		bool ok = s && FountainWet() == playing && (j != null) == playing;
		if (ok && playing) ok = abs(j.pos.x - 4608) < 1 && abs(j.pos.y - 1376) < 1 && abs(j.pos.z - 16) < 1;
		Check(name, ok, String.Format("floor %s, jet %s, the wheel %s", s ? TexMan.GetName(s.GetTexture(Sector.floor)) : "no sector",
			j ? PStr(j.pos) : "none", wh.weirs.Size() && wh.weirs[0].turning ? "turning" : "still"));
	}

	void PoseF(Actor mo, double x, double y, double ang, double z = -1e9)
	{
		mo.SetOrigin((x, y, z > -1e8 ? z : FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = 0;
		mo.vel = (0, 0, 0);
	}
	bool PoseAt(Actor mo, int tid, double z = -1e9)
	{
		Actor s = Spot(tid);
		if (!s) { Check(String.Format("spot%d", tid), false, "no such MapSpot"); return true; }
		PoseF(mo, s.pos.x, s.pos.y, s.angle, z);
		return true;
	}
	bool Stand(Actor mo, int n) { mo.vel.xy = (0, 0); return opT >= n; }

	// keys held: the engine's own movement for the tic once more (as watertest.zs)
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp || !(fwd || side || up || btn)) return;
		pp.player.cmd.forwardmove = fwd;
		pp.player.cmd.sidemove = side;
		pp.player.cmd.upmove = up;
		pp.player.cmd.buttons = btn;
		pp.HandleMovement();
		wh.keysUntil = level.maptime + 1;
	}
	void Keys(int f = 0, int b = 0) { fwd = f; btn = b; }
	string Carrying() { return h.carried ? h.carried.Label() : "-"; }

	// --- doors ------------------------------------------------------------------------------
	AjarDoor Blue() { return h.DoorOf(2); }
	AjarDoor Green() { return h.DoorOf(3); }
	AjarDoor Leaf(int n) { return h.LabLeaf(8, n); }
	bool TakeDoor(Actor mo, AjarDoor d)
	{
		if (h.carried && h.carried != d) h.BeltPutBack(h.carried);
		if (h.carried == d) return true;
		if (d.frame) h.UseFrame(d.frame, mo);
		else h.TakeLeaning(d, mo);
		return true;
	}
	// hang d in the frame (a door already there comes down and goes back where it leant)
	bool Hang(Actor mo, string name, AjarDoor d, int frame)
	{
		TakeDoor(mo, d);
		AjarFrame f = h.FindFrame(frame);
		if (!h.carried || !f) { Check(name, false, "nothing carried, or no frame"); return true; }
		h.UseFrame(f, mo);
		Check(name, f.door == d, String.Format("said \"%s\"", h.said));
		if (h.carried) h.BeltPutBack(h.carried);
		return true;
	}
	// take a door down (and put it back where it leant, unless `keep`)
	bool TakeDown(Actor mo, string name, AjarDoor d, bool keep = false)
	{
		TakeDoor(mo, d);
		bool ok = h.carried == d && !d.frame;
		if (!keep && h.carried) h.BeltPutBack(h.carried);
		Check(name, ok, Levels());
		return true;
	}

	// --- water at rest -------------------------------------------------------------------------
	double lastW;
	int steadyT, nearAt;
	// waits until basin `tag` is at rest (or `limit` tics), then checks it against `expect`
	bool Rest(string name, int tag, double expect, int limit = 2100, double tol = 0.5)
	{
		double w = W(tag);
		if (opT == 0) { steadyT = 0; nearAt = -1; lastW = w; }
		if (nearAt < 0 && abs(w - expect) < 1) nearAt = opT;
		steadyT = abs(w - lastW) < 0.0005 ? steadyT + 1 : 0;
		lastW = w;
		if (opT % 175 == 0) Info(String.Format("%s t+%.0fs: %s", name, opT / 35., Levels()));
		if ((steadyT < 35 || opT < 40) && opT < limit) return false;
		Check(name, abs(w - expect) < tol, String.Format("the measure %.2f, here %.3f; within 1 of it after %.1f s, at rest after %.1f s",
			expect, w, nearAt < 0 ? -1 : nearAt / 35., (opT - steadyT) / 35.));
		return true;
	}

	// --- pressure doors, gates ----------------------------------------------------------------
	AjarPressureDoor PD(int tag)
	{
		for (int i = 0; i < wh.pdoors.Size(); i++) if (wh.pdoors[i].args[0] == tag) return wh.pdoors[i];
		return null;
	}
	Sector SectorOf(int tag)
	{
		int i = level.CreateSectorTagIterator(tag).Next();
		if (i < 0) return null;
		return level.sectors[i];
	}
	double Opening(int tag)
	{
		let s = SectorOf(tag);
		return s ? s.ceilingplane.ZatPoint(s.centerspot) - s.floorplane.ZatPoint(s.centerspot) : -1;
	}
	// USE, by the player, on the first line of sector `tag` that has a special
	bool UseLineOf(Actor mo, int tag)
	{
		let s = SectorOf(tag);
		if (!s) return false;
		for (int i = 0; i < s.lines.Size(); i++)
			if (s.lines[i].special) { s.lines[i].Activate(mo, 0, SPAC_Use); return true; }
		return false;
	}
	bool UsePD(Actor mo, string name, int tag, bool expectOpen)
	{
		let pd = PD(tag);
		if (!pd) { Check(name, false, "no such pressure door"); return true; }
		int ref = pd.refused;
		h.said = "";
		UseLineOf(mo, tag);
		bool opened = pd.open;
		Check(name, opened == expectOpen && (expectOpen || pd.refused > ref),
			String.Format("open %d, refused %d; water at its sill %.1f / %.1f; said \"%s\"", opened, pd.refused - ref, pd.WaterAt(0), pd.WaterAt(1), h.said));
		return true;
	}
	bool DoorState(string name, int tag, bool wantOpen, int limit = 105)
	{
		double o = Opening(tag);
		bool ok = wantOpen ? o >= 56 : o <= 0.01;
		if (!ok && opT < limit) return false;
		Check(name, ok, String.Format("opening %.1f after %d tics", o, opT));
		let pd = PD(tag);
		if (pd && !ok) Info(String.Format("%s: open %d, held %d, auto %d, waited %d tics, top %.1f, sill %.1f", name, pd.open, pd.held, pd.autoDone, pd.shutWaits, pd.Top(), pd.sill));
		return true;
	}

	// --- ambushes ---------------------------------------------------------------------------------
	int AmbushLeft(int cause, int arg = -1)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		Actor a;
		while (a = Actor(it.Next())) if (a.args[0] == cause && (arg < 0 || a.args[4] == arg)) n++;
		return n;
	}
	static int Key(int tag, int height) { return tag * 1024 + height + 512; }
	int At(int cause, int arg) { int i = ambKey.Find(cause * 65536 + arg); return i < ambKey.Size() ? ambAt[i] : 0; }

	void ClearOut(bool keepLodgers = false, bool keepTenants = false)
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
			if (a.bIsMonster && !(keepLodgers && a is "AjarLodger") && !(keepTenants && InCell(a.pos.xy))) { a.ClearCounters(); a.Destroy(); }
	}
	void FindLodgers()
	{
		let it = ThinkerIterator.Create("AjarLodger");
		AjarLodger l;
		while (l = AjarLodger(it.Next()))
		{
			lodgers.Push(l);
			lgKnocks.Push(0); lgOut.Push(0); lgIn.Push(0); lgBad.Push(0); lgDrowned.Push(0); lgWas.Push(1);       // (inside from its first tic: PostBeginPlay)
			lgLast.Push(null); lgUsed.Push("");
		}
	}

	void Summary()
	{
		if (finished) return;
		finished = true;
		Console.Printf("AJARTEST highWaterDone=1 checks=%d failed=%d", checks, fails);
	}

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		if (!wh) wh = AjarWaterHandler.Get();
		if (!wh || !wh.ready) return;
		fought = AjarFoughtWalk.On();
		if (fought && tic >= 3 && FoughtWaits(PlayerPawn(mo))) { lastPos = mo.pos; return; }       // (the ops' clock waits)
		tic++;
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (tic == 1)
		{
			if (!fought) mo.player.cheats |= CF_GODMODE | (mode == 11 ? 0 : CF_NOTARGET);     // (MODE=11: the tenants see him)
			lastPc = -1;
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			if (fought) h.keepAmbushers = true;
			if (mode == 13) CisternAtLoad();                                       // (before the monsters go)
			if (mode == 13) CiClearOutside();                                      // (the wing's residents stay)
			else if (mode != 5 && !fought) ClearOut(mode == 10, mode == 11 || mode == 4);
			if (mode == 10) FindLodgers();
			if (mode == 11) FindTenants();
			companyAtStart = CompanyLeft();
			vilesAtStart = CompanyLeft(64);
			plainAtLoad = h.HomeMouths();
			secretAtLoad = h.HomeMouths(true);
			let it = ThinkerIterator.Create("AjarAmbush");
			Actor a;
			while (a = Actor(it.Next()))
			{
				if (a.args[0] != 60 && a.args[0] != 61) continue;
				int key = a.args[0] * 65536 + a.args[4];
				int i = ambKey.Find(key);
				if (i == ambKey.Size()) { ambKey.Push(key); ambAt.Push(0); }
				ambAt[i]++;
			}
		}
		if (tic < 3) return;
		if (pc != lastPc) { lastPc = pc; opT = 0; }
		else opT++;
		k = 0;
		stepped = false;
		fwd = side = up = btn = 0;
		if (mode == 1) Whole(mo);
		else if (mode == 2) Swimmer(mo);
		else if (mode == 3) Lost(mo);
		else if (mode == 4) Views(mo);
		else if (mode == 5) Fights(mo);
		else if (mode == 6) Secret(mo);
		else if (mode == 7) PaneViews(mo);
		else if (mode == 8) PairWay(mo);
		else if (mode == 9) Dock(mo);
		else if (mode == 10) { LodgerWatch(); LodgerTest(mo); }
		else if (mode == 11) CellTest(mo);
		else if (mode == 12) RaceTest(mo);
		else if (mode == 13) Cistern(mo);
		else if (mode == 14) BackStair(mo);
		else if (mode == 15) BackStairViews(mo);
		else if (mode == 16) RunOut(mo, 101);
		else if (mode == 17) RunOut(mo, 102);
		else if (mode >= 23 && mode <= 25) House(mo, mode == 23 ? 162 : mode == 24 ? 163 : 164);
		else if (mode == 26) HouseViews(mo);
		else if (fought) FoughtWay(PlayerPawn(mo));
		Drive(mo);
		if (mode != 4 && mode != 7 && mode != 15 && mode != 26 && pc >= k) Summary();
	}

	// the exit lines crossed (MODE=1: the level ends by the night room's doorway; MODE=6: by the secret way, not the
	// plain one)
	Vector3 lastPos;
	bool testing1, testing6;
	override void WorldUnloaded(WorldEvent e)
	{
		if (testing1)
		{
			// last seen in the brass doorway's north end (its mouth at y 1472, x 6176..6240), and the plain next map
			bool byWayOut = lastPos.x > 6176 && lastPos.x < 6240 && lastPos.y > 1400;
			Check("exitByTheWayOut", byWayOut && e.NextMap ~== level.NextMap && !(e.NextMap ~== level.NextSecretMap),
				String.Format("last seen at %s; next map %s (next %s, secretnext %s)", PStr(lastPos), e.NextMap, level.NextMap, level.NextSecretMap));
			Summary();
			return;
		}
		if (testing11)
		{
			bool bySecret11 = exiting11 && InSecretNightOrFrame(lastPos.xy) && h && h.secretOutBuilt && !h.wayOutBuilt;
			Check("exitBySecretWayOutAfterTheCell", bySecret11 && e.NextMap ~== level.NextSecretMap,
				String.Format("last seen at %s; next map %s (secretnext %s)", PStr(lastPos), e.NextMap, level.NextSecretMap));
			Check("secretsTwoOfThree", level.found_secrets == 2 && level.total_secrets == Secrets(), String.Format("%d of %d", level.found_secrets, level.total_secrets));
			finished = false;
			Summary();
			return;
		}
		if (exiting8)
		{
			// MODE=8, Vadim's case: the plain way out built and taken down again, the secret one built with its leaves
			bool bySecret8 = InSecretNightOrFrame(lastPos.xy) && h && h.secretOutBuilt && !h.wayOutBuilt;
			Check("vadim_exitBySecretWayOut", bySecret8 && e.NextMap ~== level.NextSecretMap,
				String.Format("last seen at %s; next map %s (secretnext %s, next %s)", PStr(lastPos), e.NextMap, level.NextSecretMap, level.NextMap));
			finished = false;
			Summary();
			return;
		}
		if (!testing6) return;
		// by a mouth of the secret night room, built with the Pair (x -1440..-992, y -1192..-936, north of the copy);
		// the plain way out is far east (the night room behind the Doom exit door, x 6080..6336)
		bool bySecret = exiting6 && InSecretNightOrFrame(lastPos.xy) && h && h.secretOutBuilt && !h.wayOutBuilt;
		Check("exitBySecretWayOut", bySecret && e.NextMap ~== level.NextSecretMap,
			String.Format("last seen at %s; next map %s (secretnext %s, next %s)", PStr(lastPos), e.NextMap, level.NextSecretMap, level.NextMap));
		Check("copyKeptAtTheBathsLevelEveryTic", maxDev < 1e-9, String.Format("the most it was off: %.9f", maxDev));
		Check("secretFound", level.found_secrets == 1 && level.total_secrets == Secrets(), String.Format("%d of %d", level.found_secrets, level.total_secrets));
		finished = false;
		Summary();
	}

	// --- the way out built with the Pair: the bolt, the brass frames, the company ------------------------
	int companyAtStart, vilesAtStart;      // (vilesAtStart: the Archviles among the company, 2026-12-16: one)
	AjarSluiceBolt Bolt()
	{
		let it = ThinkerIterator.Create("AjarSluiceBolt");
		return AjarSluiceBolt(it.Next());
	}
	Line BoltLine() { return h.FindLine(BOLT_LINE); }
	// the bolt's plate: a wall of the tunnel's (one-sided, its sector east of the sluice), USEd by the player
	bool BoltInside()
	{
		Line l = BoltLine();
		return l && !l.backsector && l.v1.p.x > 5216 && l.v2.p.x > 5216 && l.special == 130;
	}
	bool DrawBolt(Actor mo)
	{
		Line l = BoltLine();
		h.said = "";
		return l && l.Activate(mo, 0, SPAC_Use);
	}
	AjarFrame F(int n) { return h.FindFrame(n); }
	// the flow this tic through the door hung in frame n (water.zs Links), or -1 if it links nothing
	double LinkFlow(int n)
	{
		for (int i = 0; i < wh.linkFrame.Size(); i++) if (wh.linkFrame[i] == n) return abs(wh.linkQ[i]);
		return -1;
	}
	// the inner gate's face (USE: "no handle"), its front to the tunnel
	bool GateFaceToTheTunnel()
	{
		let g = SectorOf(GATE_TAG);
		for (int i = 0; g && i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.special == 130 && l.args[0] == GATE_TID) return l.backsector == g && l.frontsector != g && l.v1.p.x == GATE_X;
		}
		return false;
	}
	// both mouths of the night room: Exit_Normal on crossing (ComeHome), or still the frames' USE lines
	int MouthsExit()
	{
		int n = 0;
		let it = level.CreateLineIdIterator(HOME_MOUTH);
		int i;
		while ((i = it.Next()) >= 0) if (level.lines[i].special == 243 && (level.lines[i].activation & SPAC_Cross) != 0) n++;
		return n;
	}
	string Mouths()
	{
		string s = "";
		let it = level.CreateLineIdIterator(HOME_MOUTH);
		int i;
		while ((i = it.Next()) >= 0) s = s .. String.Format("%s%d/%d", s == "" ? "" : " ", level.lines[i].special, level.lines[i].activation);
		return s;
	}
	int CompanyLeft(int kind = 0)     // (kind: one editor number only, as 64 the arch-vile)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		Actor a;
		while (a = Actor(it.Next())) if (a.args[0] == PAIR_COMPANY && (!kind || a.args[1] == kind)) n++;
		return n;
	}
	string Brass()
	{
		AjarFrame s = F(BRASS_S), n = F(BRASS_N);
		return String.Format("south %s, north %s; way out %d, mouths %s; carrying %s",
			s && s.door ? s.door.Label() .. (s.door.Shut() ? " (shut)" : String.Format(" (onto %d)", s.door.args[0])) : "-",
			n && n.door ? n.door.Label() .. (n.door.Shut() ? " (shut)" : String.Format(" (onto %d)", n.door.args[0])) : "-",
			h.wayOutBuilt, Mouths(), Carrying());
	}
	// A way out built with the Pair comes down again (Vadim, 2026-12-02; until then both leaves stayed for good): the
	// leaf in frame n taken down, the way out (plain, or secret) is shut again, its mouths as at load, and its twin is a
	// leaf like any other, shut in its frame and nailed by nothing; hung there again, the way out is built again. Two
	// checks. The other way out is not touched.
	string plainAtLoad, secretAtLoad;      // the mouths at load (AjarHandler.HomeMouths: special/activation/args[0])
	bool Built(bool secret) { return secret ? h.secretOutBuilt : h.wayOutBuilt; }
	int Exits(bool secret) { return secret ? SecretMouthsExit() : MouthsExit(); }
	string BrassOf(bool secret) { return (secret ? SecretBrass() : Brass()) .. String.Format("; mouths %s (at load %s)", h.HomeMouths(secret), secret ? secretAtLoad : plainAtLoad); }
	bool OtherUntouched(bool secret) { return secret ? !h.wayOutBuilt && h.HomeMouths() == plainAtLoad : !h.secretOutBuilt && h.HomeMouths(true) == secretAtLoad; }
	bool UnBuilt(bool secret, AjarDoor tw, AjarFrame tf)
	{
		return !Built(secret) && Exits(secret) == 0 && h.HomeMouths(secret) == (secret ? secretAtLoad : plainAtLoad) && OtherUntouched(secret)
			&& tw && tw.frame == tf && tw.Shut() && !tw.nailer && !tw.home && !tw.args[0] && (h.FindLine(tf.args[0]).flags & Line.ML_BLOCKING);
	}
	bool ReBuilt(bool secret, int n, AjarDoor leaf, AjarDoor tw, AjarFrame tf)
	{
		return Built(secret) && Exits(secret) == 2 && OtherUntouched(secret) && F(n).door == leaf && leaf.nailer == leaf && leaf.home
			&& tw.frame == tf && tw.nailer == tw && tw.home && leaf.args[0] == tf.args[0] && tw.args[0] == n;
	}
	void PairComesDown(Actor mo, string name, int n, bool secret)
	{
		AjarFrame f = F(n);
		AjarDoor leaf = f.door, tw = leaf ? leaf.Twin() : null;
		AjarFrame tf = tw ? tw.frame : null;
		if (!leaf || !tf) { Check(name .. "_takenDownShut", false, BrassOf(secret)); return; }
		h.UseFrame(f, mo);
		Check(name .. "_takenDownShut", h.carried == leaf && !f.door && !leaf.nailer && !leaf.home && UnBuilt(secret, tw, tf)
			&& h.said == "You unhinge a leaf of the TEAL pair.\n" .. AjarHandler.ShutAgain(secret), String.Format("%s; said \"%s\"", BrassOf(secret), h.said));
		h.UseFrame(f, mo);
		Check(name .. "_hungAgainBuilt", !h.carried && ReBuilt(secret, n, leaf, tw, tf), String.Format("%s; said \"%s\"", BrassOf(secret), h.said));
	}
	// ... and a swap there (it was refused): `other` for the leaf in frame n, the way out shut again; swapped back, built
	// again, `other` in hand (put back where it leant). Two checks.
	void PairSwapped(Actor mo, string name, int n, AjarDoor other, bool secret)
	{
		AjarFrame f = F(n);
		AjarDoor leaf = f.door, tw = leaf ? leaf.Twin() : null;
		AjarFrame tf = tw ? tw.frame : null;
		if (!leaf || !tf) { Check(name .. "_swapShut", false, BrassOf(secret)); return; }
		TakeDoor(mo, other);
		h.UseFrame(f, mo);
		Check(name .. "_swapShut", f.door == other && h.carried == leaf && !leaf.nailer && !leaf.home && UnBuilt(secret, tw, tf)
			&& h.said == "You swap the TEAL door for the " .. other.Label() .. " one.\n" .. AjarHandler.ShutAgain(secret), String.Format("%s; said \"%s\"", BrassOf(secret), h.said));
		h.UseFrame(f, mo);
		Check(name .. "_swapBackBuilt", h.carried == other && ReBuilt(secret, n, leaf, tw, tf), String.Format("%s; said \"%s\"", BrassOf(secret), h.said));
		if (h.carried) h.BeltPutBack(h.carried);
	}
	// run east from the lower yard through the sluice, the tunnel and the machine hall to the exit door
	bool RunEast(Actor mo, double to = 5990)
	{
		mo.angle = 0;
		mo.vel.xy = (RUN, 0);
		return mo.pos.x >= to || opT >= 140;
	}

	// --- MODE=1: the whole level by the answers meant ------------------------------------------
	void Whole(Actor mo)
	{
		AjarDoor blue = Blue(), green = Green(), tealA = Leaf(0), tealB = Leaf(1);
		if (Op())
		{
			Check("rate", wh.kFlow == 1000 && wh.freeFall == 6 && wh.bFloat && wh.bOverflow && wh.wheelTics == 192,
				String.Format("K %.0f, FREE %.0f, float %d, overflow %d, wheel %d tics", wh.kFlow, wh.freeFall, wh.bFloat, wh.bOverflow, wh.wheelTics));
			Check("asFound", W(TP) == 0 && W(TC) == 96 && W(TT) == 0 && W(TK) == 0 && W(TL) == -96 && W(TU) == 128 && W(TSB) == -160, Levels());
			Check("measureCarried", Measured(E_P102) > 200, String.Format("P with BLUE in 102: %.2f", Measured(E_P102)));
			BuoysAtLoad();
			FountainCheck("fountainDryAtRest", false);
			Next();
		}
		// 1. the baths: P's door opens dry; BLUE in 101: 96, the ledge not reached; in 102: 224
		if (Op() && UsePD(mo, "plungeDoorOpensDry", PD_P, true)) Next();
		if (Op() && DoorState("plungeDoorOpen", PD_P, true)) Next();
		if (Op() && PoseAt(mo, FRONT + 101)) Next();
		if (Op() && Hang(mo, "blueIn101", blue, 101)) Next();
		if (Op() && Rest("P_blue101", TP, Measured(E_P101))) Next();
		if (Op())
		{
			BuoyRides("buoy_P96", TP);
			Check("ledgeNotReachedAt96", W(TP) < 232 - 24, Levels());
			Next();
		}
		if (Op() && DoorState("plungeDoorShutItself", PD_P, false)) Next();
		if (Op() && PoseAt(mo, FRONT + 102)) Next();
		if (Op() && Hang(mo, "blueIn102", blue, 102)) Next();
		if (Op() && Rest("P_blue102", TP, Measured(E_P102))) Next();
		if (Op())
		{
			BuoyRides("buoy_P224", TP);
			Check("ledgeReached", W(TP) >= 232 - 24, Levels());
			Next();
		}
		// out by the ledge door; the first steps beyond draw the gallery's bolt
		if (Op() && PoseAt(mo, 2011)) Next();
		if (Op())
		{
			UseLineOf(mo, LEDGE_TAG);
			Next();
		}
		if (Op() && DoorState("ledgeDoorOpens", LEDGE_TAG, true)) Next();
		if (Op())
		{
			PoseF(mo, 1150, 224, 0);
			Next();
		}
		if (Op()) { Keys(WALKKEY); if (opT >= 25) Next(); }
		if (Op() && DoorState("galleryBoltDrawn", GD_TAG, true)) Next();
		// 2. the pump house and the cooling hall: GREEN in 111, 112, 113
		if (Op() && PoseAt(mo, FRONT + 111)) Next();
		if (Op() && Hang(mo, "greenIn111", green, 111)) Next();
		if (Op() && Stand(mo, 140)) Next();
		if (Op())
		{
			Check("C_green111_nothing", abs(W(TC) - 96) < 0.01, Levels());
			Next();
		}
		if (Op() && PoseAt(mo, FRONT + 112)) Next();
		if (Op() && Hang(mo, "greenIn112", green, 112)) Next();
		if (Op() && Rest("C_green112", TC, Measured(E_C112))) Next();
		if (Op())
		{
			BuoyRides("buoy_C0", TC);
			Check("E2heldAt0", PD(PD_E2).held && PD(PD_CA).held, String.Format("water at E2's sill %.1f", PD(PD_E2).WaterAt(0)));
			Next();
		}
		if (Op() && PoseAt(mo, FRONT + 113)) Next();
		if (Op() && Hang(mo, "greenIn113", green, 113)) Next();
		if (Op() && Rest("C_green113", TC, Measured(E_C113))) Next();
		if (Op() && BuoyRides("buoy_C_dry", TC)) Next();
		if (Op() && DoorState("cellAOpensItself", PD_CA, true)) Next();
		if (Op() && DoorState("cellBOpensItself", PD_CB, true)) Next();
		if (Op() && UsePD(mo, "E2opensDry", PD_E2, true)) Next();
		if (Op() && DoorState("E2open", PD_E2, true)) Next();
		// the gangway's bolt, from the boiler house's side
		if (Op())
		{
			PoseF(mo, 3400, 416, 180);
			UseLineOf(mo, GW_TAG);
			Next();
		}
		if (Op() && DoorState("gangwayBoltDrawn", GW_TAG, true)) Next();
		// 3. the pipe: a leaf in 113, its twin in 121, BLUE in 111: C at its brim, T at 228, the float
		if (Op() && TakeDown(mo, "greenOutOf113", green)) Next();
		if (Op() && UsePD(mo, "manholeOpensDry", PD_T, true)) Next();
		if (Op() && Hang(mo, "tealIn113", tealA, 113)) Next();
		if (Op() && PoseAt(mo, FRONT + 121)) Next();
		if (Op() && Hang(mo, "tealIn121", tealB, 121)) Next();
		if (Op())
		{
			PoseF(mo, 4000, 200, 0);
			Next();
		}
		if (Op() && Hang(mo, "blueIn111", blue, 111)) Next();
		if (Op() && Rest("T_pipe", TT, Measured(E_PIPE))) Next();
		if (Op())
		{
			Check("C_atItsBrim", abs(W(TC) - 100) < 0.5, Levels());
			BuoyRides("buoy_C100", TC);
			BuoyRides("buoy_T228", TT);
			Check("E2shutItself", PD(PD_E2).held && Opening(PD_E2) <= 0.01, String.Format("opening %.1f", Opening(PD_E2)));
			Check("manholeShutItself", Opening(PD_T) <= 0.01, String.Format("opening %.1f", Opening(PD_T)));
			Next();
		}
		if (Op() && DoorState("yardGateRaised", YARD_TAG, true, 140)) Next();
		// 4. the yards: BLUE in 109 fills L; a leaf to 135 (alone: its twin still leans); BLUE in 131, then 133
		if (Op() && TakeDown(mo, "blueOutOf111", blue)) Next();
		if (Op() && TakeDown(mo, "leafOutOf121", tealB)) Next();
		if (Op() && TakeDown(mo, "leafOutOf113", tealA)) Next();
		if (Op() && PoseAt(mo, FRONT + 109)) Next();
		if (Op() && Hang(mo, "blueIn109", blue, 109)) Next();
		if (Op() && Rest("L_blue109", TL, Measured(E_L109))) Next();
		if (Op() && BuoyRides("buoy_L_full", TL)) Next();
		if (Op() && TakeDown(mo, "blueOutOf109", blue)) Next();
		if (Op() && Stand(mo, 70)) Next();
		if (Op())
		{
			Check("L_staysFull", abs(W(TL) - Measured(E_L109)) < 0.5, Levels());
			Next();
		}
		if (Op() && PoseAt(mo, 2015)) Next();
		if (Op() && UsePD(mo, "lockDoorOpensDry", PD_K, true)) Next();
		if (Op() && DoorState("lockDoorOpen", PD_K, true)) Next();
		if (Op() && PoseAt(mo, FRONT + 135)) Next();
		if (Op() && Hang(mo, "leafIn135_lockDry", tealB, 135)) Next();
		if (Op() && PoseAt(mo, FRONT + 131)) Next();
		if (Op() && Hang(mo, "blueIn131", blue, 131)) Next();
		if (Op() && Rest("K_blue131", TK, Measured(E_K131))) Next();
		if (Op())
		{
			Check("lockDoorShutItself", Opening(PD_K) <= 0.01, String.Format("opening %.1f", Opening(PD_K)));
			BuoyRides("buoy_K96", TK);
			Check("shelfInReach", W(TK) >= 88 - 24, Levels());
			Check("sillNotInReach", W(TK) < 192 - 24, Levels());
			Next();
		}
		if (Op() && PoseAt(mo, FRONT + 133)) Next();
		if (Op() && Hang(mo, "blueIn133", blue, 133)) Next();
		if (Op() && Rest("K_blue133", TK, Measured(E_K133))) Next();
		if (Op())
		{
			Check("sillInReach", W(TK) >= 192 - 24, Levels());
			BuoyRides("buoy_K184", TK);
			BuoyRides("buoy_U_dry", TU);
			FountainCheck("fountainDryBeforeTheWheel", false);
			Check("ambushAtTheSillDue", AjarWaterHandler.WaterDue(60, Key(TK, 150)), Levels());
			Next();
		}
		// 5. the circle: the leaf out of 135 (a dive), into 108, its twin into 107: the water goes round, the wheel turns
		if (Op() && TakeDown(mo, "leafOutOf135", tealB)) Next();
		if (Op() && PoseAt(mo, FRONT + 108)) Next();
		if (Op() && Hang(mo, "leafIn108_alone", tealB, 108)) Next();
		if (Op() && PoseAt(mo, FRONT + 107)) Next();
		if (Op() && Hang(mo, "leafIn107_circle", tealA, 107)) Next();
		if (Op())
		{
			let wr = wh.weirs[0];
			if (!wr.turning && opT < 700) return;
			Check("wheelTurns", wr.turning, String.Format("after %.1f s (the measure 6.1 s from the hanging); spill %.0f a tic; %s", opT / 35., wr.flow, Levels()));
			FountainCheck("fountainPlaysOnceTheWheelTurns", true);
			Next();
		}
		if (Op() && Rest("U_circle", TU, Measured(E_CIRCLE), 700)) Next();
		if (Op())
		{
			BuoyRides("buoy_U_circle", TU);
			BuoyRides("buoy_L_circle", TL);
			Next();
		}
		if (Op() && DoorState("sluiceOpen", SLUICE, true, 140)) Next();
		if (Op())
		{
			let wr = wh.weirs[0];
			Check("wheelStillTurning", wr.turning, String.Format("spill %.0f a tic", wr.flow));
			FountainCheck("fountainStillPlaying", true);
			Next();
		}
		// 5b. the filter house (2026-12-19; PLAN.md, "MAP20: the filter house, as built"): key 3 for the exit door. GREEN in
		// 161 (the yard's chamber), in by the squeeze with empty hands, the blank cut at 162 and hung in 163: the tank
		// drained, its pressure door, key 3 on the cell's landing; out by the cell's steel door and the squeeze
		if (Op() && PoseAt(mo, FRONT + 161)) Next();
		if (Op() && Hang(mo, "houseGreenIn161", green, 161)) Next();
		if (Op()) { PoseF(mo, FH_SQUEEZE_X, 940, 270); Next(); }
		if (Op() && HWalk(mo, (FH_SQUEEZE_X, 700), 140))
		{
			Check("houseInByTheSqueeze", mo.pos.y < 768 && !h.carried, PStr(mo.pos));
			Next();
		}
		if (Op() && PoseAt(mo, FRONT + 162)) Next();
		if (Op() && CutBlank(mo, "houseBlankCutAt162", HouseBlank(), 162)) Next();
		if (Op() && PoseAt(mo, FRONT + 163)) Next();
		if (Op() && Hang(mo, "houseBlankIn163", HouseBlank(), 163)) Next();
		if (Op() && Rest("houseKeyRun_F", TF, HN(1), 2100, 1)) Next();
		if (Op()) { PoseF(mo, 4528, 380, 90); Next(); }
		if (Op() && UsePD(mo, "houseCellsPressureDoorOpens", PD_F, true)) Next();
		if (Op() && HWalk(mo, (4528, 500), 140)) Next();
		if (Op() && HWalk(mo, (4528, 628), 140)) Next();
		if (Op() && HWait(3))
		{
			Check("houseKey3Taken", HasKey3(mo), PStr(mo.pos));
			PoseF(mo, 4568, 592, 0);
			Next();
		}
		if (Op() && HWait(2)) { RealUse(mo); Next(); }
		if (Op() && DoorState("houseCellsSteelDoorOpensFromTheCell", CELL_BOLT, true, 140)) Next();
		if (Op() && HWalk(mo, (4680, 592), 105)) Next();
		if (Op() && HWalk(mo, (FH_SQUEEZE_X, 740), 210)) Next();
		if (Op() && HWalk(mo, (FH_SQUEEZE_X, 940), 140))
		{
			Check("houseOutByTheSqueeze", mo.pos.y > 864, PStr(mo.pos));
			PoseF(mo, 5150, 1312, 0);
			Next();
		}
		// 6. the way out built with the Pair. Through the sluice into the tunnel: its bolt, drawn
		if (Op() && RunEast(mo, 5250)) Next();
		if (Op())
		{
			mo.vel.xy = (0, 0);
			Check("throughTheSluice", mo.pos.x > 5216, PStr(mo.pos));
			let bt = Bolt();
			Check("boltOnTheTunnelsSideOnly", bt && !bt.drawn && BoltInside(), bt ? String.Format("drawn %d", bt.drawn) : "no bolt");
			Check("noCompanyYet", companyAtStart > 0 && CompanyLeft() == companyAtStart, String.Format("%d of %d", CompanyLeft(), companyAtStart));
			Check("innerGateShut", Opening(GATE_TAG) <= 0.01 && GateFaceToTheTunnel(), String.Format("opening %.1f", Opening(GATE_TAG)));
			Next();
		}
		// on east, the bolt not drawn: the inner gate stops him; USEd, it has no handle
		if (Op() && RunEast(mo)) Next();
		if (Op())
		{
			mo.vel.xy = (0, 0);
			Check("noWayPastTheInnerGate", mo.pos.x < GATE_X && Opening(GATE_TAG) <= 0.01, PStr(mo.pos));
			h.said = "";
			UseLineOf(mo, GATE_TAG);
			Check("innerGateHasNoHandle", h.said == "A sluice gate. It has no handle on it.", String.Format("said \"%s\"", h.said));
			PoseAt(mo, BOLT_SPOT);
			Next();
		}
		if (Op())
		{
			bool used = DrawBolt(mo);
			let bt = Bolt();
			Check("boltDrawn", used && bt && bt.drawn && h.said.IndexOf("bolted open") >= 0 && h.said.IndexOf("inner gate goes up") >= 0,
				String.Format("said \"%s\"", h.said));
			PoseF(mo, 5300, 1312, 0);
			Next();
		}
		if (Op() && DoorState("innerGateUp", GATE_TAG, true, 140)) Next();
		if (Op())
		{
			h.said = "";
			UseLineOf(mo, GATE_TAG);
			Check("openGateSaysNothing", h.said == "", String.Format("said \"%s\"", h.said));
			Next();
		}
		if (Op() && RunEast(mo)) Next();
		if (Op())     // the exit door, a Doom door in the machine hall's east wall: USE it, wait, walk on
		{
			if (opT == 0)
			{
				mo.vel.xy = (0, 0);
				Check("exitDoorOpens", HasKey3(mo) && UseExitDoor(mo, false), PStr(mo.pos));
			}
			if (opT >= 40) Next();
		}
		if (Op())     // through the door, straight into the night room, to the runner down its middle
		{
			if (Toward(mo, (NIGHT_RUNNER, 1312)) || opT >= 200)
			{
				Check("inTheNightRoom", InNightRoom(mo), String.Format("%s on %s", PStr(mo.pos), TexMan.GetName(mo.CurSector.GetTexture(Sector.floor))));
				AjarFrame s = F(BRASS_S), n = F(BRASS_N);
				Check("twoEmptyPlainBrassFrames", s && n && !s.door && !n.door && s.args[1] == 0 && n.args[1] == 0 && s.args[2] == BRASS_N
					&& n.args[2] == BRASS_S && s.args[4] == PAIR_ANY && n.args[4] == PAIR_ANY && !h.wayOutBuilt && MouthsExit() == 0, Brass());
				// before each a grate: the frames' recesses and the grates one outfall, dry
				let bn = B(TN);
				Check("theGratesAnOutfall", bn && bn.Outfall() && !bn.Wet() && wh.BasinAtLine(h.FindLine(BRASS_S)) == bn && wh.BasinAtLine(h.FindLine(BRASS_N)) == bn
					&& TexMan.GetName(level.PointInSector((NIGHT_RUNNER, 1168)).GetTexture(Sector.floor)) ~== "AJGRATE"
					&& TexMan.GetName(level.PointInSector((NIGHT_RUNNER, 1456)).GetTexture(Sector.floor)) ~== "AJGRATE", bn ? String.Format("w %.1f", bn.w) : "no basin");
				Next();
			}
		}
		// the first leaf: out of 107 (a dive in L); the wheel stops, the sluice stays open (the bolt)
		if (Op() && PoseAt(mo, FRONT + 107)) Next();
		if (Op() && TakeDown(mo, "leafOutOf107", tealA, true)) Next();
		if (Op())
		{
			let wr = wh.weirs[0];
			if (wr.turning && opT < 350) return;
			Check("wheelStopsWithTheLeafTaken", !wr.turning, String.Format("after %.1f s; %s", opT / 35., Levels()));
			Next();
		}
		if (Op())
		{
			if (opT < 175) return;
			Check("sluiceHeldOpenByTheBolt", Opening(SLUICE) >= 56 && Opening(GATE_TAG) >= 56 && !wh.weirs[0].turning,
				String.Format("opening %.1f, the inner gate's %.1f, 5 s after the wheel stopped", Opening(SLUICE), Opening(GATE_TAG)));
			FountainCheck("fountainStopsWithTheWheel", false);
			PoseF(mo, 5150, 1312, 0);
			Next();
		}
		// carried through the sluice, the tunnel, the hall and the exit door into the night room's south frame
		if (Op() && RunEast(mo)) Next();
		if (Op())
		{
			if (opT == 0) { mo.vel.xy = (0, 0); UseExitDoor(mo); }
			if (opT >= 40) Next();
		}
		if (Op())
		{
			if (Toward(mo, (NIGHT_RUNNER, 1200)) || opT >= 200)
			{
				Check("firstLeafCarriedIn", InNightRoom(mo) && h.carried == tealA, String.Format("%s, carrying %s", PStr(mo.pos), Carrying()));
				Next();
			}
		}
		if (Op())
		{
			h.UseFrame(F(BRASS_S), mo);
			Check("firstLeafInTheSouthFrame", F(BRASS_S).door == tealA && !h.carried && !h.wayOutBuilt && MouthsExit() == 0 && tealA.args[0] == 108,
				String.Format("%s; said \"%s\"", Brass(), h.said));
			Next();
		}
		// the walk back for the second: out by the exit door, west through the hall and the tunnel: the company
		if (Op())
		{
			if (Toward(mo, (6100, 1312)) || opT >= 140) Next();
		}
		if (Op())
		{
			if (opT == 0) { Keys(); UseExitDoor(mo); }
			if (opT >= 40) Next();
		}
		if (Op())
		{
			mo.angle = 180;
			mo.vel.xy = (-RUN, 0);
			if (mo.pos.x <= 5240 || opT >= 140) Next();
		}
		if (Op() && PoseAt(mo, FRONT + 108)) Next();
		if (Op() && Stand(mo, 280)) Next();
		if (Op())
		{
			Check("companyForTheWalkBack", companyAtStart > 0 && CompanyLeft() == 0, String.Format("%d of %d came", companyAtStart - CompanyLeft(), companyAtStart));
			// one arch-vile with them (Vadim, 2026-12-16): it came, which it does only where it has room to stand (AmbushTick:
			// TestMobjLocation, else it waits)
			Check("oneArchvileCameWithTheCompany", vilesAtStart == 1 && CompanyLeft(64) == 0, String.Format("%d of %d came", vilesAtStart - CompanyLeft(64), vilesAtStart));
			Next();
		}
		// the second leaf: out of 108 (U); the first shuts; the long way round to the sluice, and in by it
		if (Op() && TakeDown(mo, "leafOutOf108", tealB, true)) Next();
		if (Op())
		{
			Check("firstLeafShutNow", tealA.Shut() && F(BRASS_S).door == tealA, Brass());
			PoseF(mo, 5150, 1312, 0);
			Next();
		}
		if (Op() && RunEast(mo)) Next();
		if (Op())
		{
			if (opT == 0) { mo.vel.xy = (0, 0); UseExitDoor(mo); }
			if (opT >= 40) Next();
		}
		if (Op())
		{
			if (Toward(mo, (NIGHT_RUNNER, 1312)) || opT >= 200) Next();
		}
		if (Op())
		{
			if (Toward(mo, (NIGHT_RUNNER, 1420)) || opT >= 200)
			{
				Check("secondLeafCarriedIn", InNightRoom(mo) && h.carried == tealB, String.Format("%s, carrying %s", PStr(mo.pos), Carrying()));
				Next();
			}
		}
		if (Op())
		{
			h.UseFrame(F(BRASS_N), mo);
			Check("wayOutBuiltWithThePair", h.wayOutBuilt && F(BRASS_N).door == tealB && F(BRASS_S).door == tealA && tealA.nailer == tealA
				&& tealB.nailer == tealB && tealA.args[0] == BRASS_N && tealB.args[0] == BRASS_S && MouthsExit() == 2 && h.said.IndexOf("the way out") >= 0,
				String.Format("%s; said \"%s\"", Brass(), h.said));
			// (2026-12-02: the leaves no longer stay) the south leaf comes down: shut again; hung again: built again
			PairComesDown(mo, "plainWayOut", BRASS_S, false);
			Next();
		}
		if (Op())     // on into the north frame's mouth: the level ends
		{
			testing1 = true;
			lastPos = mo.pos;
			Toward(mo, (NIGHT_RUNNER, 1700));
			if (opT >= 200) { testing1 = false; Check("levelExitedInTime", false, PStr(mo.pos)); Next(); }
		}
	}
	// the night room (map_highwater.NIGHT: ajarmap.way_out turned, its south-west corner at (6080, 1152), 256 by
	// 320, behind the door and the strip on its side, x 6072..6080; its floor and carpet AJXG2, AJXR2; the brass
	// doorway's mouths at y 1152 and 1472, x 6176..6240)
	const NIGHT_RUNNER = 6208;
	bool InNightRoom(Actor mo)
	{
		string f = TexMan.GetName(mo.CurSector.GetTexture(Sector.floor));
		return mo.pos.x > 6080 && mo.pos.x < 6336 && mo.pos.y > 1152 && mo.pos.y < 1472 && (f ~== "AJXG2" || f ~== "AJXR2");
	}
	// the exit door's sector (x 6056..6072, y 1280..1344): how far it is open
	double ExitDoorOpening()
	{
		let s = level.PointInSector((6064, 1312));
		return s.ceilingplane.ZatPoint((6064, 1312)) - s.floorplane.ZatPoint((6064, 1312));
	}
	// the machine hall's exit door: the first line with Door_Raise (12) or, since 2026-12-19, Door_LockedRaise (13: key 3,
	// the filter house's) east of x 6040; `giveKey`: key 3 given first, where the test is not about the key
	bool UseExitDoor(Actor mo, bool giveKey = true)
	{
		if (giveKey && !mo.FindInventory("AjarKey3")) mo.GiveInventory("AjarKey3", 1);
		for (int i = 0; i < level.lines.Size(); i++)
		{
			let ln = level.lines[i];
			if ((ln.special == 12 || ln.special == 13) && ln.v1.p.x > 6040 && ln.v1.p.x < 6100)
				return ln.Activate(mo, 0, SPAC_Use);
		}
		return false;
	}

	// --- MODE=64, the fought walk (foughtwalk.zs; PLAN.md, "The fought walk: MAP20's walk") --------------------------------
	// Mode 1's way with the monsters in and no god mode, on foot. A door goes from frame to frame in his hands only (mode 1
	// sends what it takes down back to where it leant), so the ops are written anew (FoughtWay, below) in mode 1's order,
	// with its checks by their names. An op writes down errands; Feet does them one after the other, and until they are
	// done, and while the hand holds the walk, the ops' clock (tic, opT) stands: a leg ends when he is there.
	bool fought;

	// The ways of the level: points on foot, and what joins them. "a b" both ways; "a b v" from a to b only, a drop; "a b ^n"
	// from a to b only, up out of basin n while its water stands within a step of b; "a b on" while the sector of tag n
	// stands open; "a b e" with empty hands only ("en": and while basin n is dry); "a b x" by the exit door (USE at it while it is shut)
	static const string POINTS[] = {
		// the baths
		"cr 224 100", "crp 420 64", "pin 508 64", "f101 768 40", "pfl 512 108", "blue 672 112", "pst 512 416", "gal 800 416", "gal2 992 416", "f102 992 472",
		"gst0 540 480", "gst1 832 480", "cr1 832 650", "pl 990 224", "ledge 1092 224", "pc0 1168 224", "pcn 1184 330", "pcn2 1184 640", "cr1e 1088 640",
		// the pump house, the cooling hall, the passage
		"pce 1440 224", "ph0 1790 224", "green 2160 384", "phe 2240 704", "cnw 2336 704", "f111 2976 728", "cne 3296 704", "ce 3296 416", "cw 2336 440", "cst 2336 272",
		"cla 2336 48", "f112 2400 40", "cfl 2720 48", "f113 2784 40", "e2 2976 40", "leafA 2624 304", "leafB 2944 240", "cfw 2420 440", "cfe 3200 416",
		"ps0 2976 -64", "ps1 2976 -448", "ps2 3680 -448",
		// the cistern north of the pump house, where GREEN leans in the classic package (in the plain one it leans at "green", and none of these is come to)
		"cs0 1856 700", "cs1 1856 928", "cs2 1664 928", "cs3 1664 1016", "cs4 1652 1098", "cs5 1736 1420", "greenc 1800 1552",
		// the boiler house, the tank
		"gwt 3376 416", "gwb 3620 416", "bhs 3680 40", "bhc 3900 250", "bhm 4000 448", "man 4024 560", "tin 4140 560", "f121 4192 728", "tst 4320 584", "trim 4320 494",
		"catw 4200 448", "rl 4160 448", "dst0 3690 736", "dst1 4080 736", "bhn 3648 730", "bhw 3648 600",
		// the lower yard, the lock, the upper yard, the wheel house
		"lys 3648 910", "lya 3900 1040", "lyb 4250 1080", "lyw 4200 1400", "lyn 4250 1700", "lyse 4990 1060", "lye 5100 1312", "lyne 5000 1700", "kd 4000 1820", "lst 4544 1830",
		"sq0 3672 1820", "sq1 3672 1912", "uysq 3672 2345", "tdrop 3776 1810", "ter 3776 1880", "uyt 3776 2345", "uyks 3864 2345", "uyk 4032 2350", "ust 4544 2345", "ub 4544 2200", "f108 4456 2192",
		"kin 4000 1960", "f131 3944 2016", "f135 4184 2016", "f133 4184 2176", "kin2 4032 2196", "sill 4032 2272", "ks0 3930 2120", "ks1 3864 2120", "ks2 3864 2280",
		"lb 4544 1960", "f109 4456 1984", "f107 5080 2016",
		// the filter house
		"lch 4814 890", "chs 4814 832", "f161 4736 840", "lsq 4904 900", "hin 4904 740", "hh 4830 696", "blank 4816 200", "ws 4800 696", "wf 4660 700", "f162 4472 720",
		"fst 4740 -96", "ffl 4636 -96", "f163 4560 -88", "pdf 4528 380", "cell 4528 470", "key 4528 608", "cdoor 4568 592", "cout 4680 592",
		// beyond the sluice
		"sl 5150 1312", "tn0 5264 1312", "bolt 5264 1332", "tn1 5536 1312", "mh0 5640 1312", "ex 6020 1312", "night 6208 1312", "f194 6208 1192", "f195 6208 1432" };
	static const string WAYS[] = {
		"cr crp", "crp pin o41", "pin f101", "pin pfl", "pin blue", "f101 blue", "pfl pst", "pst gal", "gal gal2", "gal2 f102", "pst gst0", "gst0 gst1", "gst1 f102 v", "f102 gst1 ^21",
		"gst1 cr1 o61", "gal2 pl v", "f101 pl", "blue pl", "pl ledge ^21", "ledge pl v", "ledge pc0 o63", "pc0 pcn", "pcn pcn2", "pcn2 cr1e", "cr1e cr1", "pc0 pce", "pce ph0",
		"ph0 cs0", "phe cs0", "green cs0", "cs0 cs1", "cs1 cs2", "cs2 cs3", "cs3 cs4", "cs4 cs5", "cs5 greenc",
		"ph0 green", "green phe", "ph0 phe", "phe cnw", "cnw f111", "f111 cne", "cne ce", "cnw cw", "cw cst", "cst cla", "cla f112", "f112 cfl", "cfl f113", "f113 e2", "cfl leafA", "f113 leafA",
		"f113 leafB", "leafA leafB", "e2 leafB", "leafA cfw", "cfw cw ^22", "cw cfw v", "leafB cfe", "e2 cfe", "f113 cfe", "cfe ce ^22", "ce cfe v", "ce gwt o62", "gwt gwb",
		"e2 ps0 o42", "ps0 ps1", "ps1 ps2", "ps2 bhs", "bhs gwb", "bhs bhc", "gwb bhc", "bhc bhm", "bhm man", "gwb bhm", "man tin o45", "tin f121", "f121 tst ^23", "tst f121 v", "tst trim", "trim catw", "catw bhm v", "catw rl", "rl bhm v",
		"bhw gwb", "bhw man", "bhw bhn", "bhn dst0", "dst0 dst1", "dst1 f121 v", "bhn lys o64",
		"lys lya", "lys lyw", "lya lyb", "lya lyw", "lyb lyw", "lyw lyn", "lyb lyse", "lyse lye", "lye lyne", "lyne lyn", "lyn kd", "lyw kd", "lyn lst", "lyne lst", "kd sq0", "kd tdrop", "sq0 tdrop", "lyw sq0", "tdrop lyn",
		"sq0 sq1 e", "sq1 uysq", "ter tdrop v", "uyt ter", "uysq uyt", "uyt uyks", "uyks uyk", "uyk ust", "ust ub", "ub f108",
		"kd kin o46", "kin f131", "kin f135", "f131 f135", "f135 f133 ^24", "f131 f133 ^24", "f133 f135 v", "f133 kin2 v", "f131 kin2", "f135 kin2", "kin kin2", "kin2 sill ^24", "sill kin2 v", "sill uyk",
		"f131 ks0", "kin2 ks0", "ks0 ks1 e24", "ks1 ks2", "ks2 uyks", "lst lb", "lb f109", "lb f107", "f109 f107",
		"lyb lch", "lyse lch", "lch chs", "chs f161", "lch lsq", "lyse lsq", "lsq hin e", "hin hh", "hh ws", "hh blank", "ws wf", "wf f162", "blank fst", "fst ffl", "ffl f163", "ffl pdf", "f163 pdf", "pdf cell o48",
		"cell key", "key cdoor", "cdoor cout o70", "cout hh", "cout blank",
		"lye sl", "sl tn0 o65", "tn0 bolt", "tn0 tn1", "bolt tn1", "tn1 mh0 o68", "mh0 ex", "ex night x", "night f194", "night f195" };
	Array<string> pName;
	Array<double> pX, pY;
	Array<int> wayA, wayB, wayTag;
	Array<string> wayKind;
	int Point(string n)
	{
		int i = pName.Find(n);
		if (i == pName.Size()) { Info("no point " .. n); return 0; }
		return i;
	}
	void ReadWays()
	{
		for (int i = 0; i < POINTS.Size(); i++)
		{
			Array<string> w;
			POINTS[i].Split(w, " ");
			pName.Push(w[0]); pX.Push(w[1].ToDouble()); pY.Push(w[2].ToDouble());
		}
		for (int i = 0; i < WAYS.Size(); i++)
		{
			Array<string> w;
			WAYS[i].Split(w, " ");
			wayA.Push(Point(w[0])); wayB.Push(Point(w[1]));
			wayKind.Push(w.Size() > 2 ? w[2].Left(1) : "");
			wayTag.Push(w.Size() > 2 ? w[2].Mid(1).ToInt() : 0);
		}
	}
	bool CanGo(int w, bool back)
	{
		string t = wayKind[w];
		if (t == "v") return !back;
		if (t == "^") return !back && W(wayTag[w]) >= FloorAt((pX[wayB[w]], pY[wayB[w]])) - 24;
		if (t == "o") return Opening(wayTag[w]) >= 56;
		if (t == "e") return !h.carried && !(wayTag[w] && B(wayTag[w]).Wet());
		return true;
	}
	// is the straight way from him to p free? `drops`: also over an edge
	bool ClearWay(PlayerPawn mo, Vector2 p, bool drops)
	{
		Vector2 a = mo.pos.xy, d = p - a;
		double len = d.Length(), z = mo.floorz;
		bool pick = mo.bPickup, thru = mo.bThruActors, ok = true, wet = mo.waterlevel >= 2;
		mo.bPickup = false;
		mo.bThruActors = true;
		for (double s = 12; ok; s += 12)
		{
			FCheckPosition tm;
			ok = mo.CheckPosition(a + d * (min(s, len) / max(len, 1)), false, tm) && tm.floorz - (wet ? max(z, mo.pos.z) : z) <= 24 && (drops || wet || z - tm.floorz <= 24) && tm.ceilingz - tm.floorz >= mo.height;
			z = tm.floorz;
			if (s >= len) break;
		}
		mo.bPickup = pick;
		mo.bThruActors = thru;
		return ok;
	}
	Array<int> legTo;                  // the points still to come, the next one last
	bool FindLeg(PlayerPawn mo, int goal)
	{
		legTo.Clear();
		int n = pName.Size();
		Array<double> far;
		Array<int> on;
		Array<int> seen;
		for (int i = 0; i < n; i++) { far.Push(1e9); on.Push(-1); seen.Push(0); }
		far[goal] = 0;
		for (;;)
		{
			int u = -1;
			for (int i = 0; i < n; i++) if (!seen[i] && far[i] < 1e9 && (u < 0 || far[i] < far[u])) u = i;
			if (u < 0) break;
			seen[u] = 1;
			for (int w = 0; w < wayA.Size(); w++)
			{
				int o = wayB[w] == u && CanGo(w, false) ? wayA[w] : wayA[w] == u && CanGo(w, true) ? wayB[w] : -1;
				if (o < 0) continue;
				double l = far[u] + ((pX[o], pY[o]) - (pX[u], pY[u])).Length();
				if (l < far[o]) { far[o] = l; on[o] = u; }
			}
		}
		// from where he is to the point that makes the shortest way, of those he can walk straight to
		for (int pass = 0; pass < 2; pass++)
		{
			Array<int> no;
			for (int k = 0; k < 40; k++)
			{
				int b = -1;
				double bl = 1e9;
				for (int i = 0; i < n; i++)
				{
					if (far[i] >= 1e9 || no.Find(i) < no.Size()) continue;
					double q = ((pX[i], pY[i]) - mo.pos.xy).Length();
					if (q <= 1000 && far[i] + q < bl) { bl = far[i] + q; b = i; }
				}
				if (b < 0) break;
				no.Push(b);
				if (!ClearWay(mo, (pX[b], pY[b]), pass == 1)) continue;
				Array<int> way;
				for (int i = b; i >= 0; i = on[i]) way.Push(i);
				for (int i = way.Size() - 1; i >= 0; i--) legTo.Push(way[i]);
				legFrom = -1;
				return true;
			}
		}
		return false;
	}
	int legFrom;                       // the point last passed

	enum EErrand { E_GO, E_TAKE, E_HANG, E_CUT, E_OPEN, E_PRESS }
	Array<int> errand, errArg;
	Array<string> errAt;
	Array<double> errAng;
	Array<AjarDoor> errDoor;
	bool AddErrand(int kind, string at, double ang = 0, int arg = 0, AjarDoor d = null) { errand.Push(kind); errAt.Push(at); errAng.Push(ang); errArg.Push(arg); errDoor.Push(d); return true; }
	bool Walk(string at) { return AddErrand(E_GO, at); }
	bool Fetch(AjarDoor d) { return AddErrand(E_TAKE, "", 0, 0, d); }                 // from its frame or from where it leans; a door in the hand is hung there for it
	bool Bring(int frame) { return AddErrand(E_HANG, "f" .. frame, 0, frame); }        // what he carries, into the frame; what hung there is in the hand then
	bool OpenIt(string at, double ang, int tag) { return AddErrand(E_OPEN, at, ang, tag); }   // USE from there until the sector of that tag moves
	bool Press(string at, double ang) { return AddErrand(E_PRESS, at, ang); }          // USE once

	int errTic, tries, refound, pressedAt, bestAt, noLeg;
	double best;
	AjarDoor inHand;
	void NextErrand()
	{
		errand.Delete(0); errAt.Delete(0); errAng.Delete(0); errArg.Delete(0); errDoor.Delete(0);
		legTo.Clear();
		errTic = 0;
	}
	string DoorsAt(AjarDoor d)         // the point a door is taken at
	{
		if (d.frame) return "f" .. d.frame.args[0];
		return d == Blue() ? "blue" : d == Green() ? (d.pos.y > 1000 ? "greenc" : "green") : d == Leaf(0) ? (d.pos.x < 2800 ? "leafA" : "leafB") : d == Leaf(1) ? (d.pos.x < 2800 ? "leafA" : "leafB") : "blank";
	}
	void Steer(PlayerPawn mo, double ang, int f)
	{
		mo.angle = ang;
		mo.pitch = 0;
		mo.player.cmd.forwardmove = f;
		mo.player.cmd.sidemove = 0;
		mo.player.cmd.buttons = 0;
		mo.HandleMovement();
		mo.player.cmd.forwardmove = 0;
	}
	// keys held in the water, as MODE=2 holds them (Drive): left set for the engine's own move of the tic too, which lets
	// him sink while it sees no key held (with the keys taken back he does not get out over an edge). The walk key twice
	// a tic is the running speed
	void Swim(PlayerPawn mo, int f, int b)
	{
		mo.player.cmd.forwardmove = f;
		mo.player.cmd.sidemove = 0;
		mo.player.cmd.upmove = 0;
		mo.player.cmd.buttons = b;
		mo.HandleMovement();
		wh.keysUntil = level.maptime + 1;
	}
	// a tic toward the next point of the leg; true: there (the last one: at rest, and down at its floor)
	bool Onward(PlayerPawn mo, int p, bool last)
	{
		Vector2 d = (pX[p], pY[p]) - mo.pos.xy;
		double l = d.Length(), z = FloorAt((pX[p], pY[p])), up = z - mo.pos.z;
		bool wet = mo.waterlevel >= 2;
		double off = l + (wet ? abs(up) : 0);
		if (off < best - 4) { best = off; bestAt = 0; }
		else bestAt++;
		if (wet || (mo.waterlevel && up > 8))
		{
			// swimming: ahead by the walk key, up by the jump key while the point lies higher, down at the end by looking down
			if (l < (last ? 12 : 20) && (!last || abs(up) < 32)) { if (last) mo.vel.xy = mo.vel.xy * 0.5; mo.pitch = 0; return true; }
			bool dive = last && l < 40 && up < -24;
			mo.angle = l > 2 ? VectorAngle(d.x, d.y) : mo.angle;
			mo.pitch = dive ? 80 : 0;
			Swim(mo, WALKKEY, up > 2 ? BT_JUMP : 0);
			return false;
		}
		if (l < 8 && (!last || mo.vel.xy.Length() < 1.5) || !last && l < 14) return true;
		// the exit door on the way: USE while it is not open (not when a fight has taken him past it already)
		if (legFrom >= 0 && ExitWay(legFrom, p) && ExitDoorOpening() < 56 && abs(mo.pos.x - 6064) < 60 && (mo.pos.x < 6064) != (pX[p] < 6064))
		{
			if (level.maptime - pressedAt > 40) { mo.angle = VectorAngle(d.x, d.y); mo.pitch = 0; RealUse(mo); pressedAt = level.maptime; }
			bestAt = 0;
			if (abs(mo.pos.x - 6064) < 30) return false;
		}
		if (AjarFoughtWalk.Get().Round(mo, (pX[p], pY[p]))) return false;
		double along = l > 0.01 ? (mo.vel.xy dot d) / l : 0;
		Steer(mo, l > 2 ? VectorAngle(d.x, d.y) : mo.angle, last && l < along * 10 + 4 ? (along > 0.5 ? -WALKKEY : 0) : WALKKEY);
		return false;
	}
	bool ExitWay(int a, int b)
	{
		for (int w = 0; w < wayA.Size(); w++) if (wayKind[w] == "x" && ((wayA[w] == a && wayB[w] == b) || (wayA[w] == b && wayB[w] == a))) return true;
		return false;
	}
	// a tic of the way to a point by name; 1 there, -1 given up
	int GoTic(PlayerPawn mo, string at)
	{
		int goal = Point(at);
		if (!legTo.Size())
		{
			if (((pX[goal], pY[goal]) - mo.pos.xy).Length() < 12 && abs(FloorAt((pX[goal], pY[goal])) - mo.pos.z) < 32) return 1;
			best = 1e9; bestAt = 0;
			if (!FindLeg(mo, goal))
			{
				if (noLeg++ % 350 == 0) Info(String.Format("no way to %s from %s, carrying %s; %s", at, PStr(mo.pos), Carrying(), Levels()));
				return noLeg > 350 ? -1 : 0;      // (what shut it may open: a door, the water)
			}
			noLeg = 0;
		}
		int n = legTo.Size() - 1;
		if (Onward(mo, legTo[n], n == 0)) { legFrom = legTo[n]; legTo.Pop(); best = 1e9; bestAt = 0; return n == 0 ? 1 : 0; }
		if (bestAt <= 140) return 0;
		if (refound++ < 6) { Info(String.Format("no nearer to %s on the way to %s, %s: anew", pName[legTo[n]], at, PStr(mo.pos))); legTo.Clear(); return 0; }
		Info(String.Format("given up toward %s on the way to %s, %s, carrying %s; %s", pName[legTo[n]], at, PStr(mo.pos), Carrying(), Levels()));
		return -1;
	}
	bool Did(int kind, int arg, AjarDoor d)
	{
		switch (kind)
		{
		case E_TAKE: return h.carried == d;
		case E_HANG: return F(arg) && F(arg).door == inHand;
		case E_CUT: return !F(arg);
		case E_OPEN: let pd = PD(arg); return pd ? pd.open : Opening(arg) > 0.5;
		}
		return false;
	}
	// a tic of the errands; false: none left, the ops' clock goes on
	bool Feet(PlayerPawn mo)
	{
		if (!errand.Size()) return false;
		int kind = errand[0], arg = errArg[0];
		AjarDoor d = errDoor[0];
		if (!errTic++) { tries = refound = noLeg = 0; pressedAt = -999; inHand = h.carried; }
		if (kind != E_GO && kind != E_PRESS && Did(kind, arg, d)) { NextErrand(); return true; }
		if (kind != E_GO && level.maptime - pressedAt < 12) return true;
		if (kind == E_PRESS && tries) { NextErrand(); return true; }
		string at = kind == E_TAKE ? DoorsAt(d) : errAt[0];
		int there = GoTic(mo, at);
		if (!there) return true;
		if (there < 0 || kind == E_GO) { NextErrand(); return true; }
		if (++tries > 8) { Info(String.Format("USE did nothing at %s, %s facing %.0f, carrying %s; said \"%s\"%s", at, PStr(mo.pos), mo.angle, Carrying(), h.said, d ? String.Format("; the %s door at %s", d.Label(), PStr(d.pos)) : "")); NextErrand(); return true; }
		// USE, facing it
		int fr = kind == E_TAKE ? (d.frame ? d.frame.args[0] : 0) : kind == E_HANG || kind == E_CUT ? arg : 0;
		Actor s = fr ? Spot(FRONT + fr) : null;
		mo.angle = s ? s.angle : kind == E_TAKE ? VectorAngle(d.pos.x - mo.pos.x, d.pos.y - mo.pos.y) : errAng[0];
		mo.pitch = 0;
		h.said = "";
		RealUse(mo);
		pressedAt = level.maptime;
		return true;
	}
	bool FoughtWaits(PlayerPawn mo)
	{
		let fw = AjarFoughtWalk.Get();
		if (!pName.Size()) ReadWays();
		fw.swims = true;
		fw.area = FoughtArea(mo.pos.xy);
		return fw.Holds(mo, String.Format("step %d, %s", pc, fw.area)) || Feet(mo);
	}
	string FoughtArea(Vector2 p)
	{
		if (p.x < 1152) return p.y > 600 ? "the baths, upstairs" : p.x < 464 ? "the changing room" : "the plunge hall";
		if (p.x < 2340 && p.y >= 768) return "the cistern";
		if (p.x < 1740) return "the pump corridor";
		if (p.x < 2290) return "the pump house";
		if (p.y < -16 && p.x < 3800) return "the passage";
		if (p.x < 3472 && p.y < 800) return "the cooling hall";
		if (p.x < 4400 && p.y < 816) return "the boiler house";
		if (p.y < 816 && p.x < 5200) return "the filter house";
		if (p.x > 6064) return "the night room";
		if (p.x > 5200 && p.y < 1600) return p.x < 5600 ? "the tunnel" : "the machine hall";
		if (p.y > 2240) return "the upper yard";
		if (p.y < 1856) return "the lower yard";
		if (p.x < 3820) return "the squeeze stair and the terrace";
		return p.x < 4300 ? "the lock" : p.y < 2112 ? "the wheel house, below" : "the wheel house, above";
	}

	// the ops: mode 1's stages and checks. The doors' round differs where mode 1 sends one back to where it leant, since a
	// door is put down only into a frame:
	//  - GREEN out of 113 goes to 102, where BLUE is fetched for 111; from there it is fetched for the filter house;
	//  - the pipe done, the leaf from 113 goes into 111, over the water, for BLUE (the tank runs out through it);
	//  - the lock: mode 1 hangs a leaf alone in 135, its twin nowhere. With the twin in a frame 135 is a pipe out of the lock
	//    (or into it). So here the leaf waits in 131 with the lock dry, BLUE is swapped in for it there, the leaf put in 133
	//    while BLUE is fetched from 131, and swapped out of 133 for BLUE: K at 96, then 184, as in mode 1, the leaf in the hand
	void FoughtWay(PlayerPawn mo)
	{
		AjarDoor blue = Blue(), green = Green(), tealA = Leaf(0), tealB = Leaf(1), blank = HouseBlank();
		lastPos = mo.pos;
		if (Op())
		{
			Check("asFound", W(TP) == 0 && W(TC) == 96 && W(TT) == 0 && W(TK) == 0 && W(TL) == -96 && W(TU) == 128 && W(TSB) == -160, Levels());
			BuoysAtLoad();
			FountainCheck("fountainDryAtRest", false);
			OpenIt("crp", 0, PD_P);
			Next();
		}
		// 1. the baths
		if (Op() && DoorState("plungeDoorOpen", PD_P, true)) { Fetch(blue); Bring(101); Next(); }
		if (Op()) { Check("blueIn101", blue.frame == F(101), Carrying()); Next(); }
		if (Op() && Rest("P_blue101", TP, Measured(E_P101))) Next();
		if (Op())
		{
			BuoyRides("buoy_P96", TP);
			Check("ledgeNotReachedAt96", W(TP) < 232 - 24, Levels());
			Next();
		}
		if (Op() && DoorState("plungeDoorShutItself", PD_P, false)) { Fetch(blue); Bring(102); Next(); }
		if (Op()) { Check("blueIn102", blue.frame == F(102), Carrying()); Next(); }
		if (Op() && Rest("P_blue102", TP, Measured(E_P102))) Next();
		if (Op())
		{
			BuoyRides("buoy_P224", TP);
			Check("ledgeReached", W(TP) >= 232 - 24, Levels());
			Walk("ledge");
			Next();
		}
		if (Op()) { Check("outOnTheLedge", mo.pos.x > 1056 && abs(mo.pos.z - 216) < 1, PStr(mo.pos)); OpenIt("ledge", 0, LEDGE_TAG); Next(); }
		if (Op() && DoorState("ledgeDoorOpens", LEDGE_TAG, true)) { Walk("pc0"); Walk("pce"); Next(); }
		if (Op() && DoorState("galleryBoltDrawn", GD_TAG, true)) { Fetch(green); Bring(111); Next(); }
		// 2. the pump house and the cooling hall: GREEN in 111, 112, 113
		if (Op()) { Check("greenIn111", green.frame == F(111), Carrying()); Next(); }
		if (Op() && HWait(140))
		{
			Check("C_green111_nothing", abs(W(TC) - 96) < 0.01, Levels());
			Fetch(green); Bring(112);
			Next();
		}
		if (Op()) { Check("greenIn112", green.frame == F(112), Carrying()); Next(); }
		if (Op() && Rest("C_green112", TC, Measured(E_C112))) Next();
		if (Op())
		{
			BuoyRides("buoy_C0", TC);
			Check("E2heldAt0", PD(PD_E2).held && PD(PD_CA).held, String.Format("water at E2's sill %.1f", PD(PD_E2).WaterAt(0)));
			Fetch(green); Bring(113);
			Next();
		}
		if (Op()) { Check("greenIn113", green.frame == F(113), Carrying()); Next(); }
		if (Op() && Rest("C_green113", TC, Measured(E_C113))) Next();
		if (Op() && BuoyRides("buoy_C_dry", TC)) Next();
		if (Op() && DoorState("cellAOpensItself", PD_CA, true)) Next();
		if (Op() && DoorState("cellBOpensItself", PD_CB, true)) { OpenIt("e2", 270, PD_E2); Next(); }
		if (Op() && DoorState("E2open", PD_E2, true)) { OpenIt("gwt", 90, GW_TAG); Next(); }       // by the passage and the boiler house; the switch beside the door
		if (Op() && DoorState("gangwayBoltDrawn", GW_TAG, true)) { Fetch(tealB); OpenIt("man", 0, PD_T); Bring(121); Next(); }
		// 3. the pipe: a leaf in 121, its twin in 113 for GREEN, GREEN in 102 for BLUE, BLUE in 111
		if (Op()) { Check("tealIn121", tealB.frame == F(121), Carrying()); Fetch(tealA); Bring(113); Next(); }
		if (Op()) { Check("tealIn113_greenOut", tealA.frame == F(113) && h.carried == green, Carrying()); Bring(102); Next(); }
		if (Op()) { Check("greenIn102_blueOut", green.frame == F(102) && h.carried == blue, Carrying()); Bring(111); Next(); }
		if (Op()) { Check("blueIn111", blue.frame == F(111), Carrying()); Next(); }
		if (Op() && Rest("T_pipe", TT, Measured(E_PIPE))) Next();
		if (Op())
		{
			Check("C_atItsBrim", abs(W(TC) - 100) < 0.5, Levels());
			BuoyRides("buoy_C100", TC);
			BuoyRides("buoy_T228", TT);
			Check("E2shutItself", PD(PD_E2).held && Opening(PD_E2) <= 0.01, String.Format("opening %.1f", Opening(PD_E2)));
			Check("manholeShutItself", Opening(PD_T) <= 0.01, String.Format("opening %.1f", Opening(PD_T)));
			Next();
		}
		if (Op() && DoorState("yardGateRaised", YARD_TAG, true, 140)) { Walk("rl"); Next(); }
		// the rocket launcher on the catwalk, up out of the full tank, before the yard: not on mode 1's way (2026-12-26; without
		// it he fired his last cells, shells and bullets by the yard gate and stood there with nothing but rockets)
		if (Op()) { Check("launcherFetched", !!mo.FindInventory("RocketLauncher"), PStr(mo.pos)); Fetch(tealA); Bring(111); Next(); }
		if (Op()) { Check("leafIn111_blueOut", tealA.frame == F(111) && h.carried == blue, Carrying()); Bring(109); Next(); }
		// 4. the yards: BLUE in 109 fills L; the leaf from 121 into the dry lock; BLUE to 131, then 133
		if (Op()) { Check("blueIn109", blue.frame == F(109), Carrying()); Next(); }
		if (Op() && Rest("L_blue109", TL, Measured(E_L109))) Next();
		if (Op() && BuoyRides("buoy_L_full", TL)) { OpenIt("man", 0, PD_T); Fetch(tealB); OpenIt("kd", 90, PD_K); Next(); }
		if (Op() && DoorState("lockDoorOpen", PD_K, true)) { Bring(131); Next(); }
		if (Op()) { Check("leafIn131_lockDry", tealB.frame == F(131) && !B(TK).Wet(), Carrying() .. "; " .. Levels()); Fetch(blue); Next(); }
		if (Op() && HWait(70))
		{
			Check("L_staysFull", h.carried == blue && abs(W(TL) - Measured(E_L109)) < 0.5, Levels());
			Bring(131);
			Next();
		}
		if (Op()) { Check("blueIn131_leafOut", blue.frame == F(131) && h.carried == tealB, Carrying()); Next(); }
		if (Op() && Rest("K_blue131", TK, Measured(E_K131))) Next();
		if (Op())
		{
			Check("lockDoorShutItself", Opening(PD_K) <= 0.01, String.Format("opening %.1f", Opening(PD_K)));
			BuoyRides("buoy_K96", TK);
			Check("shelfInReach", W(TK) >= 88 - 24, Levels());
			Check("sillNotInReach", W(TK) < 192 - 24, Levels());
			Bring(133); Fetch(blue); Bring(133);
			Next();
		}
		if (Op()) { Check("blueIn133_leafOut", blue.frame == F(133) && h.carried == tealB, Carrying()); Next(); }
		if (Op() && Rest("K_blue133", TK, Measured(E_K133))) Next();
		if (Op())
		{
			Check("sillInReach", W(TK) >= 192 - 24, Levels());
			BuoyRides("buoy_K184", TK);
			BuoyRides("buoy_U_dry", TU);
			FountainCheck("fountainDryBeforeTheWheel", false);
			Check("ambushAtTheSillDue", AjarWaterHandler.WaterDue(60, Key(TK, 150)), Levels());
			Bring(108);
			Next();
		}
		// 5. the circle: the leaf over the sill into 108; its twin out of 111 into 107
		if (Op()) { Check("leafIn108_alone", tealB.frame == F(108), Carrying()); Fetch(tealA); Bring(107); Next(); }
		if (Op()) { Check("leafIn107_circle", tealA.frame == F(107), Carrying()); Next(); }
		if (Op())
		{
			let wr = wh.weirs[0];
			if (!wr.turning && opT < 700) return;
			Check("wheelTurns", wr.turning, String.Format("after %.1f s; spill %.0f a tic; %s", opT / 35., wr.flow, Levels()));
			FountainCheck("fountainPlaysOnceTheWheelTurns", true);
			Next();
		}
		if (Op() && Rest("U_circle", TU, Measured(E_CIRCLE), 700)) Next();
		if (Op())
		{
			BuoyRides("buoy_U_circle", TU);
			BuoyRides("buoy_L_circle", TL);
			Next();
		}
		if (Op() && DoorState("sluiceOpen", SLUICE, true, 140)) { Fetch(green); Bring(161); Next(); }
		// 5b. the filter house: GREEN from 102 into 161, in by the squeeze, the blank cut at 162 and hung in 163, key 3
		if (Op())
		{
			Check("houseGreenIn161", green.frame == F(161), Carrying());
			let wr = wh.weirs[0];
			Check("wheelStillTurning", wr.turning, String.Format("spill %.0f a tic", wr.flow));
			FountainCheck("fountainStillPlaying", true);
			Walk("hin");
			Next();
		}
		if (Op())
		{
			Check("houseInByTheSqueeze", mo.pos.y < 768 && !h.carried, PStr(mo.pos));
			Fetch(blank); AddErrand(E_CUT, "f162", 0, 162);
			Next();
		}
		if (Op()) { Check("houseBlankCutAt162", blank.args[0] == 162 && h.carried == blank && !F(162), Carrying()); Bring(163); Next(); }
		if (Op()) { Check("houseBlankIn163", blank.frame == F(163), Carrying()); Next(); }
		if (Op() && Rest("houseKeyRun_F", TF, HN(1), 2100, 1)) { OpenIt("pdf", 90, PD_F); Next(); }
		if (Op() && DoorState("houseCellsPressureDoorOpens", PD_F, true)) { Walk("key"); Next(); }
		if (Op()) { Check("houseKey3Taken", HasKey3(mo), PStr(mo.pos)); OpenIt("cdoor", 0, CELL_BOLT); Next(); }
		if (Op() && DoorState("houseCellsSteelDoorOpensFromTheCell", CELL_BOLT, true, 140)) { Walk("lsq"); Next(); }
		if (Op()) { Check("houseOutByTheSqueeze", mo.pos.y > 864, PStr(mo.pos)); Walk("tn0"); Next(); }
		// 6. through the sluice, the inner gate, the bolt, the machine hall, the exit door
		if (Op())
		{
			Check("throughTheSluice", mo.pos.x > 5216, PStr(mo.pos));
			let bt = Bolt();
			Check("boltOnTheTunnelsSideOnly", bt && !bt.drawn && BoltInside(), bt ? String.Format("drawn %d", bt.drawn) : "no bolt");
			Check("noCompanyYet", companyAtStart > 0 && CompanyLeft() == companyAtStart, String.Format("%d of %d", CompanyLeft(), companyAtStart));
			Press("tn1", 0);
			Next();
		}
		if (Op())
		{
			Check("innerGateShut", Opening(GATE_TAG) <= 0.01 && GateFaceToTheTunnel() && mo.pos.x < GATE_X, String.Format("opening %.1f, %s", Opening(GATE_TAG), PStr(mo.pos)));
			Check("innerGateHasNoHandle", h.said == "A sluice gate. It has no handle on it.", String.Format("said \"%s\"", h.said));
			OpenIt("bolt", 90, GATE_TAG);
			Next();
		}
		if (Op()) { let bt = Bolt(); Check("boltDrawn", bt && bt.drawn, bt ? "" : "no bolt"); Next(); }
		if (Op() && DoorState("innerGateUp", GATE_TAG, true, 140)) { Walk("night"); Next(); }
		if (Op())
		{
			Check("inTheNightRoom", InNightRoom(mo), PStr(mo.pos));
			AjarFrame s = F(BRASS_S), n = F(BRASS_N);
			Check("twoEmptyPlainBrassFrames", s && n && !s.door && !n.door && !h.wayOutBuilt && MouthsExit() == 0, Brass());
			Fetch(tealA);
			Next();
		}
		// the first leaf: out of 107 (a dive in L); the wheel stops, the sluice stays open (the bolt)
		if (Op())
		{
			let wr = wh.weirs[0];
			if (opT == 0) Check("leafOutOf107", h.carried == tealA, Carrying());
			if (wr.turning && opT < 350) return;
			Check("wheelStopsWithTheLeafTaken", !wr.turning, String.Format("after %.1f s; %s", opT / 35., Levels()));
			Next();
		}
		if (Op() && HWait(175))
		{
			Check("sluiceHeldOpenByTheBolt", Opening(SLUICE) >= 56 && Opening(GATE_TAG) >= 56 && !wh.weirs[0].turning,
				String.Format("opening %.1f, the inner gate's %.1f, 5 s after the wheel stopped", Opening(SLUICE), Opening(GATE_TAG)));
			FountainCheck("fountainStopsWithTheWheel", false);
			Bring(BRASS_S);
			Next();
		}
		if (Op())
		{
			Check("firstLeafInTheSouthFrame", F(BRASS_S).door == tealA && !h.carried && !h.wayOutBuilt && MouthsExit() == 0 && tealA.args[0] == 108,
				String.Format("%s; said \"%s\"", Brass(), h.said));
			Walk("sl");           // back for the second: the company
			Next();
		}
		if (Op())
		{
			Check("companyForTheWalkBack", companyAtStart > 0 && CompanyLeft() == 0, String.Format("%d of %d came", companyAtStart - CompanyLeft(), companyAtStart));
			Check("oneArchvileCameWithTheCompany", vilesAtStart == 1 && CompanyLeft(64) == 0, String.Format("%d of %d came", vilesAtStart - CompanyLeft(64), vilesAtStart));
			Fetch(tealB);
			Next();
		}
		// the second leaf: out of 108, down by the terrace, in by the sluice
		if (Op())
		{
			Check("leafOutOf108", h.carried == tealB, Carrying());
			Check("firstLeafShutNow", tealA.Shut() && F(BRASS_S).door == tealA, Brass());
			Bring(BRASS_N);
			Next();
		}
		if (Op())
		{
			Check("wayOutBuiltWithThePair", h.wayOutBuilt && F(BRASS_N).door == tealB && F(BRASS_S).door == tealA && tealA.nailer == tealA
				&& tealB.nailer == tealB && tealA.args[0] == BRASS_N && tealB.args[0] == BRASS_S && MouthsExit() == 2,
				String.Format("%s; said \"%s\"", Brass(), h.said));
			Next();
		}
		if (Op())     // on into the north frame's mouth: the level ends
		{
			testing1 = true;
			Toward(mo, (NIGHT_RUNNER, 1700));
			if (opT >= 200) { testing1 = false; Check("levelExitedInTime", false, PStr(mo.pos)); Next(); }
		}
	}

	// --- MODE=2: the player in the water ----------------------------------------------------------
	double z0;
	void Swimmer(Actor mo)
	{
		AjarDoor blue = Blue(), green = Green(), tealA = Leaf(0), tealB = Leaf(1);
		// floating idle while P fills to 224, and out onto the ledge
		if (Op() && PoseAt(mo, FRONT + 101)) Next();
		if (Op() && Hang(mo, "blueIn102", blue, 102)) Next();
		if (Op())
		{
			mo.vel.xy = (0, 0);
			if (opT % 175 == 0) Info(String.Format("floating: P %.1f, player %s, waterlevel %d", W(TP), PStr(mo.pos), mo.waterlevel));
			if (W(TP) < Measured(E_P102) - 0.5 && opT < 1400) return;
			Check("floatsUpAsPFills", mo.waterlevel < 3 && mo.pos.z > W(TP) - 56,
				String.Format("P %.1f, player %s, waterlevel %d, floated %d tics", W(TP), PStr(mo.pos), mo.waterlevel, wh.floatTics));
			Check("toldToSwimUp", wh.saidSwim);
			Next();
		}
		// the float's speed: from P's floor, under 224, idle
		if (Op())
		{
			PoseF(mo, 800, 200, 0, 0);
			Next();
		}
		if (Op())
		{
			if (opT == 10) z0 = mo.pos.z;
			if (opT < 45) return;
			Check("floatSpeed", mo.pos.z - z0 > 45 && mo.pos.z - z0 < 80, String.Format("%.1f units in a second (64 asked)", mo.pos.z - z0));
			Next();
		}
		if (Op())
		{
			if (mo.waterlevel >= 3 && opT < 350) return;
			Check("headOut", mo.waterlevel < 3, String.Format("after %d tics more, player %s", opT, PStr(mo.pos)));
			Next();
		}
		// out over the coaming onto the ledge: walk, and the jump key
		if (Op())
		{
			PoseF(mo, 990, 224, 0, mo.pos.z);
			Next();
		}
		if (Op())
		{
			Keys(WALKKEY, BT_JUMP);
			if (!(mo.pos.x > 1080 && abs(mo.pos.z - 216) < 1) && opT < 140) return;
			Keys();
			Check("outOnTheLedge", mo.pos.x > 1056 && abs(mo.pos.z - 216) < 1, String.Format("player %s after %d tics", PStr(mo.pos), opT));
			Next();
		}
		// a dive to 113, 224 under C's water, with GREEN, and GREEN hung there
		if (Op())
		{
			TakeDoor(mo, green);
			PoseF(mo, 2784, 160, 270, 96 - 40);
			mo.pitch = 80;
			Next();
		}
		if (Op())
		{
			Keys(RUNKEY);
			if (mo.pos.z > -120 && opT < 350) return;
			Keys();
			Check("diveTo113", mo.pos.z <= -120, String.Format("down to %.1f in %.1f s, carrying %s, air left %.1f s",
				mo.pos.z, opT / 35., Carrying(), (mo.player.air_finished - level.maptime) / 35.));
			Next();
		}
		if (Op())
		{
			mo.pitch = 0;
			h.UseFrame(h.FindFrame(113), mo);
			Check("greenHungIn113UnderWater", green.frame && green.frame.args[0] == 113, String.Format("said \"%s\"", h.said));
			Next();
		}
		if (Op() && Rest("C_green113_dived", TC, Measured(E_C113))) Next();
		// the TEAL pipe: a leaf in 113, its twin in 121, BLUE in 111; then swim from C through 113 into T
		if (Op() && TakeDown(mo, "greenOutOf113", green)) Next();
		if (Op() && Hang(mo, "tealIn113", tealA, 113)) Next();
		if (Op() && Hang(mo, "tealIn121", tealB, 121)) Next();
		if (Op() && Hang(mo, "blueIn111", blue, 111)) Next();
		if (Op() && Rest("T_pipe", TT, Measured(E_PIPE))) Next();
		if (Op())
		{
			PoseF(mo, 2784, 80, 270, -128);
			Next();
		}
		if (Op())
		{
			Keys(RUNKEY);
			bool inT = mo.pos.x > 4096 && mo.pos.x < 4352 && mo.pos.y > 512 && mo.pos.y < 768;
			if (!inT && opT < 105) return;
			Keys();
			Check("swamThroughThePipe", inT, String.Format("player %s after %d tics", PStr(mo.pos), opT));
			Next();
		}
		// the float gate: T stood at 216 or over for 2 s
		if (Op())
		{
			let fg = wh.floats[0];
			Check("floatTripped", fg.tripped, String.Format("at %d", fg.trippedAt));
			Next();
		}
		if (Op() && DoorState("yardGateUp", YARD_TAG, true, 140)) Next();
		// the lock as written: the leaf in 135 with the lock dry, BLUE in 131, the shelf, BLUE in 133
		if (Op() && TakeDown(mo, "leafOutOf121", tealB)) Next();
		if (Op() && TakeDown(mo, "leafOutOf113", tealA)) Next();
		if (Op() && TakeDown(mo, "blueOutOf111", blue)) Next();
		if (Op() && Hang(mo, "leafIn135_lockDry", tealB, 135)) Next();
		if (Op() && PoseAt(mo, FRONT + 131)) Next();
		if (Op() && Hang(mo, "blueIn131", blue, 131)) Next();
		if (Op() && Rest("K_blue131", TK, Measured(E_K131))) Next();
		if (Op())
		{
			Check("floatedInK", mo.waterlevel < 3 && mo.pos.z > W(TK) - 56, String.Format("player %s, K %.1f", PStr(mo.pos), W(TK)));
			Next();
		}
		if (Op())        // swim to the shelf (east, at 88: 8 under the water)
		{
			mo.angle = atan2(2176 - mo.pos.y, 4192 - mo.pos.x);
			Keys(WALKKEY, BT_JUMP);
			if (!(mo.pos.x > 4170 && mo.pos.y > 2120 && abs(mo.pos.z - 88) < 2) && opT < 280) return;
			Keys();
			Check("onTheShelf", mo.pos.x > 4160 && mo.pos.y > 2112 && abs(mo.pos.z - 88) < 2, String.Format("player %s after %d tics", PStr(mo.pos), opT));
			Next();
		}
		if (Op() && Hang(mo, "blueIn133", blue, 133)) Next();
		if (Op() && Rest("K_blue133", TK, Measured(E_K133))) Next();
		if (Op())        // out over the sill with empty hands
		{
			mo.angle = atan2(2290 - mo.pos.y, 4032 - mo.pos.x);
			Keys(WALKKEY, BT_JUMP);
			if (!(mo.pos.y > 2240 && mo.pos.z >= 191) && opT < 280) return;
			Keys();
			Check("outOverTheSill", mo.pos.y > 2240 && mo.pos.z >= 191, String.Format("player %s after %d tics", PStr(mo.pos), opT));
			Next();
		}
		if (Op())        // dive for the leaf in 135 (at the floor, 184 under)
		{
			PoseF(mo, 4150, 2016, 0, W(TK) - 40);
			mo.pitch = 80;
			Next();
		}
		if (Op())
		{
			Keys(RUNKEY);
			if (mo.pos.z > 8 && opT < 280) return;
			Keys();
			mo.pitch = 0;
			h.UseFrame(h.FindFrame(135), mo);
			Check("leafTakenFrom135", h.carried == tealB, String.Format("player %s after %d tics", PStr(mo.pos), opT));
			Next();
		}
		if (Op())        // and out with it over the sill
		{
			mo.angle = atan2(2290 - mo.pos.y, 4032 - mo.pos.x);
			Keys(WALKKEY, BT_JUMP);
			if (!(mo.pos.y > 2240 && mo.pos.z >= 191) && opT < 420) return;
			Keys();
			Check("outWithTheLeaf", mo.pos.y > 2240 && mo.pos.z >= 191 && h.carried == tealB, String.Format("player %s after %d tics", PStr(mo.pos), opT));
			if (h.carried) h.BeltPutBack(h.carried);
			Next();
		}
		// a pressure door: it refuses while water holds it, opens dry, and shuts itself on no one
		if (Op() && PoseAt(mo, 2015)) Next();
		if (Op() && UsePD(mo, "lockDoorRefuses", PD_K, false)) Next();
		if (Op())
		{
			Check("refusalSaysWhy", h.said.IndexOf("water holds") >= 0, h.said);
			Next();
		}
		if (Op() && TakeDown(mo, "blueOutOf133", blue)) Next();
		if (Op() && Hang(mo, "greenIn131", green, 131)) Next();
		if (Op() && Rest("K_green131", TK, 0)) Next();
		if (Op() && UsePD(mo, "lockDoorOpensDry", PD_K, true)) Next();
		if (Op() && DoorState("lockDoorOpen", PD_K, true)) Next();
		if (Op())        // stand in the doorway, and let the water come
		{
			PoseF(mo, 4000, 1888, 90);
			Next();
		}
		if (Op() && Hang(mo, "blueIn131_again", blue, 131)) Next();
		if (Op())
		{
			mo.vel.xy = (0, 0);
			if (opT < 210) return;
			let pd = PD(PD_K);
			Check("waitsOnTheOneInTheDoorway", pd.held && Opening(PD_K) >= 56 && pd.shutWaits > 0 && mo.health > 0,
				String.Format("held %d, opening %.1f, waited %d tics, health %d; K %.1f", pd.held, Opening(PD_K), pd.shutWaits, mo.health, W(TK)));
			PoseF(mo, 4000, 1780, 270);
			Next();
		}
		if (Op() && DoorState("shutsOnceHeIsOut", PD_K, false, 140)) Next();
	}

	// --- MODE=3: nothing can be lost ---------------------------------------------------------------
	void Lost(Actor mo)
	{
		AjarDoor blue = Blue(), green = Green(), tealA = Leaf(0), tealB = Leaf(1);
		// K at 96 with BLUE taken down and the player inside: out through the squeeze and up the stair
		if (Op() && PoseAt(mo, FRONT + 131)) Next();
		if (Op() && Hang(mo, "blueIn131", blue, 131)) Next();
		if (Op() && Rest("K_blue131", TK, Measured(E_K131))) Next();
		if (Op() && TakeDown(mo, "blueTakenDown", blue, true)) Next();
		if (Op() && UsePD(mo, "lockDoorHeld", PD_K, false)) Next();
		if (Op())        // with a door: the squeeze will not let it through
		{
			PoseF(mo, 3930, 2120, 180, 0);
			Next();
		}
		if (Op())
		{
			Keys(RUNKEY);
			if (opT < 70) return;
			Keys();
			Check("squeezeStopsTheDoor", mo.pos.x > 3888, String.Format("player %s carrying %s", PStr(mo.pos), Carrying()));
			if (h.carried) h.BeltPutBack(h.carried);
			PoseF(mo, 3930, 2120, 180, 0);
			Next();
		}
		if (Op())
		{
			Keys(RUNKEY);
			if (mo.pos.x > 3866 && opT < 140) return;
			mo.angle = 90;
			if (!(mo.pos.y > 2250 && mo.pos.z >= 191) && opT < 560) return;
			Keys();
			Check("outOfKEmptyHanded", mo.pos.y > 2240 && mo.pos.z >= 191, String.Format("player %s after %d tics", PStr(mo.pos), opT));
			Next();
		}
		// C refilled with the player on the boiler house's side: back by the gangway
		if (Op() && Hang(mo, "greenIn113", green, 113)) Next();
		if (Op() && Rest("C_drained", TC, Measured(E_C113))) Next();
		if (Op() && UsePD(mo, "E2opens", PD_E2, true)) Next();
		if (Op() && TakeDown(mo, "greenOutOf113", green)) Next();
		if (Op() && Hang(mo, "blueIn111", blue, 111)) Next();
		if (Op() && Rest("C_refilled", TC, 100)) Next();
		if (Op())
		{
			Check("E2heldByTheWater", PD(PD_E2).held && Opening(PD_E2) <= 0.01, String.Format("opening %.1f", Opening(PD_E2)));
			PoseF(mo, 3420, 416, 180);
			UseLineOf(mo, GW_TAG);
			Next();
		}
		if (Op() && DoorState("gangwayOpens", GW_TAG, true)) Next();
		if (Op())
		{
			Keys(RUNKEY);
			if (!(mo.pos.x < 3320 && mo.pos.z >= 103) && opT < 210) return;
			Keys();
			Check("backToTheWalkway", mo.pos.x < 3328 && mo.pos.z >= 103, String.Format("player %s after %d tics", PStr(mo.pos), opT));
			Next();
		}
		// the lower yard with K full: up by the squeeze stair empty handed, not with a door; down by the terrace
		if (Op() && TakeDown(mo, "blueOutOf111", blue)) Next();
		if (Op() && Hang(mo, "blueIn133", blue, 133)) Next();
		if (Op() && Rest("K_full", TK, Measured(E_K133))) Next();
		if (Op())
		{
			PoseF(mo, 3672, 1800, 90);
			UsePD(mo, "lockDoorHeldFromTheYard", PD_K, false);
			TakeDoor(mo, green);
			Next();
		}
		if (Op())
		{
			Keys(RUNKEY);
			if (opT < 70) return;
			Keys();
			Check("squeezeStairNotWithADoor", mo.pos.y < 1860, String.Format("player %s carrying %s", PStr(mo.pos), Carrying()));
			if (h.carried) h.BeltPutBack(h.carried);
			PoseF(mo, 3672, 1800, 90);
			Next();
		}
		if (Op())
		{
			Keys(RUNKEY);
			if (!(mo.pos.y > 2300 && mo.pos.z >= 191) && opT < 280) return;
			Keys();
			Check("upTheSqueezeStair", mo.pos.y > 2300 && mo.pos.z >= 191, String.Format("player %s after %d tics", PStr(mo.pos), opT));
			Next();
		}
		if (Op())
		{
			TakeDoor(mo, green);
			PoseF(mo, 3776, 2200, 270);
			Next();
		}
		if (Op())
		{
			Keys(RUNKEY);
			if (!(mo.pos.y < 1850 && mo.pos.z < 1) && opT < 140) return;
			Keys();
			Check("downTheTerraceWithADoor", mo.pos.y < 1856 && mo.pos.z < 1 && h.carried == green, String.Format("player %s after %d tics", PStr(mo.pos), opT));
			if (h.carried) h.BeltPutBack(h.carried);
			Next();
		}
		// the gates stay open: the ledge door, the gallery's and the gangway's bolts, the yard gate
		if (Op())
		{
			PoseAt(mo, 2011);
			UseLineOf(mo, LEDGE_TAG);
			PoseF(mo, 1150, 224, 0);
			Next();
		}
		if (Op()) { Keys(WALKKEY); if (opT >= 25) Next(); }
		if (Op() && Hang(mo, "tealIn113", tealA, 113)) Next();
		if (Op() && Hang(mo, "tealIn121", tealB, 121)) Next();
		if (Op() && TakeDown(mo, "blueOutOf133", blue)) Next();
		if (Op() && Hang(mo, "blueIn111", blue, 111)) Next();
		if (Op() && Rest("T_pipe", TT, Measured(E_PIPE))) Next();
		if (Op() && DoorState("yardGateUp", YARD_TAG, true, 140)) Next();
		if (Op() && Hang(mo, "greenIn121", green, 121)) Next();
		if (Op() && TakeDown(mo, "blueOutOf111_again", blue)) Next();
		if (Op() && Stand(mo, 700)) Next();
		if (Op())
		{
			Check("gatesStayOpen", Opening(LEDGE_TAG) >= 56 && Opening(GD_TAG) >= 56 && Opening(GW_TAG) >= 56 && Opening(YARD_TAG) >= 100,
				String.Format("ledge %.0f, gallery %.0f, gangway %.0f, yard %.0f; T %.1f", Opening(LEDGE_TAG), Opening(GD_TAG), Opening(GW_TAG), Opening(YARD_TAG), W(TT)));
			Next();
		}
	}

	// --- MODE=4: views (tools/smoke_MAP20_4.cfg shoots at 78 + 80 n) -----------------------------
	void Set(int tag, double w) { let b = B(tag); if (b) { b.w = w; b.held = true; } }
	void Free(int tag) { let b = B(tag); if (b) b.held = false; }
	void Look(Actor mo, int st, double x, double y, double ang, double pitch = 0, double z = -1e9)
	{
		if (st >= 60) { PoseF(mo, x, y, ang, z); mo.pitch = pitch; }
	}
	void HangQuiet(Actor mo, AjarDoor d, int frame)
	{
		if (d.frame && d.frame.args[0] == frame) return;
		TakeDoor(mo, d);
		h.UseFrame(h.FindFrame(frame), mo);
		if (h.carried) h.BeltPutBack(h.carried);
	}
	void Views(Actor mo)
	{
		int i = (tic - 3) / 80, st = (tic - 3) % 80;
		if (tic == 3) mo.GiveInventoryType("Allmap");
		if (st == 0) Console.Printf("AJARTEST view=%d t=%d", i, tic);
		if (st == 79) Info(String.Format("view %d: player %s; %s", i, PStr(mo.pos), Levels()));
		switch (i)
		{
		case 0:     // the changing room: the start, the plunge hall's pressure door ahead (its lamps)
			Look(mo, st, 224, 192, 20);
			break;
		case 1:     // the plunge hall from the gallery's corner, dry: BLUE by the plunge, 101 and the ledge
			Look(mo, st, 520, 470, 330, 18);
			break;
		case 2:     // ... with BLUE in 102: P at 224, the ledge 8 under (from the landing at 240)
			if (st == 1) { HangQuiet(mo, Blue(), 102); Set(TP, 224); }
			Look(mo, st, 832, 480, 300, 25);
			break;
		case 3:     // ... under water: the gallery stair going on down, the gauge
			Look(mo, st, 760, 200, 240, 10, 60);
			break;
		case 4:     // the ledge and the pump corridor's door, from the water
			Look(mo, st, 960, 224, 0, -5, 190);
			break;
		case 5:     // the swimming bath, dry: the pit, the shallow end, the five panes
			Look(mo, st, -150, 300, 180, 10);
			break;
		case 6:     // ... with BLUE in 142: the water at the poolside
			if (st == 1) { Set(TSB, 0); }
			Look(mo, st, -150, 300, 180, 10);
			break;
		case 7:     // the cooling hall full, as found, from the walkway
			Look(mo, st, 2336, 736, 315, 20);
			break;
		case 8:     // ... drained by GREEN in 113: the floor, E2, the cells open
			if (st == 1) { Set(TC, -128); }
			Look(mo, st, 2336, 736, 315, 20);
			break;
		case 9:     // the floor at E2 and the cells, their lamps
			Look(mo, st, 2976, 220, 270, 0);
			break;
		case 10:    // the pipe: under C's water before 113, T through it
			if (st == 1) { HangQuiet(mo, Leaf(0), 113); HangQuiet(mo, Leaf(1), 121); Set(TC, 100); Set(TT, 228); }
			Look(mo, st, 2784, 96, 270, 0, -128);
			break;
		case 11:    // the boiler house: T's gauge glass and float mark, T at 228
			Look(mo, st, 3880, 616, 0, -10);
			break;
		case 12:    // T from the catwalk
			Look(mo, st, 4200, 448, 90, 30);
			break;
		case 13:    // the lower yard from the yard gate
			Look(mo, st, 3648, 920, 20, -5);
			break;
		case 14:    // the lock from its sill, dry: 131, 135, the shelf and 133
			Look(mo, st, 4032, 2280, 270, 25);
			break;
		case 15:    // ... at 96 (BLUE in 131)
			if (st == 1) { Set(TK, 96); }
			Look(mo, st, 4032, 2280, 270, 25);
			break;
		case 16:    // ... at 184 (BLUE in 133): 8 under the sill
			if (st == 1) { Set(TK, 184); }
			Look(mo, st, 4032, 2280, 270, 25);
			break;
		case 17:    // the wheel house: L from its east end, the spillway coming down into it; dry
			Look(mo, st, 5060, 1950, 150, 5, 12);
			break;
		case 18:    // ... the circle running (L full, the leaves in 107 and 108)
			if (st == 1) { Free(TC); Free(TT); HangQuiet(mo, Leaf(0), 107); HangQuiet(mo, Leaf(1), 108); Set(TL, -4); }
			if (st == 2) Free(TL);
			Look(mo, st, 5060, 1950, 150, 5, 12);
			break;
		case 19:    // the sluice and the wheel's lamp from the lower yard, the wheel turning
			Look(mo, st, 4900, 1312, 0, 0);
			break;
		case 20:    // through the sluice: the tunnel and the machine hall
			Look(mo, st, 5240, 1312, 0, 0);
			break;
		case 21:    // the fountain playing while the wheel turns, the wheel's lamp and the sluice beyond it
			if (st == 70) FountainCheck("viewFountainPlays", true);
			Look(mo, st, 4368, 1232, 31, 15, 40);         // on the curb's south-west corner
			break;
		case 22:    // the wheel close, from L (the circle running)
			Look(mo, st, 4896, 1960, 90, -18, -10);
			break;
		case 23:    // the circle broken (the leaf out of 108): from U's west end as U drains to the crest, its buoy,
			// the wheel edge on beyond the crest
			if (st == 1) { TakeDoor(mo, Leaf(1)); if (h.carried) h.BeltPutBack(h.carried); }
			Look(mo, st, 4440, 2200, 0, 8, 150);
			break;
		case 24:    // the fountain dry again, the wheel stopped
			if (st == 70) FountainCheck("viewFountainDryOnceTheCircleIsBroken", false);
			Look(mo, st, 4368, 1232, 31, 15, 40);
			break;
		// the look (PLAN.md, "Look: MAP20, Municipal")
		case 25:    // the changing room's north wall: the rules of the baths, the clock
			Look(mo, st, 224, 120, 90, 0);
			break;
		case 26:    // ... its south wall: the lockers; the plate over the swimming bath's way
			Look(mo, st, 260, 330, 230, 0);
			break;
		case 27:    // P's high water, 224, on the wall by the ledge, P dry
			if (st == 1) Set(TP, 0);
			Look(mo, st, 700, 64, 0, -20);
			break;
		case 28:    // C's tide line and its plaque at 96, C drained, from the walkway
			if (st == 1) Set(TC, -128);
			Look(mo, st, 3040, 680, 270, 5);
			break;
		case 29:    // the gangway's Doom switch beside the bolted door, from the boiler house
			Look(mo, st, 3470, 410, 160, -20);
			break;
		case 30:    // the boiler house: the boilers' fronts
			Look(mo, st, 3968, 380, 270, -12);
			break;
		case 31:    // ... the section drawing, WATERWORKS: LEVELS
			Look(mo, st, 3950, 192, 0, -18);
			break;
		case 32:    // the lock dry: its flood marks at 184 and 96
			if (st == 1) Set(TK, 0);
			Look(mo, st, 4100, 2150, 270, -14);
			break;
		case 33:    // the wheel house dry: L's high water at -4
			if (st == 1) { Set(TL, -96); Set(TU, 128); }
			Look(mo, st, 4832, 2040, 270, -15);
			break;
		case 34:    // ... the patent office's answer on its north wall
			Look(mo, st, 4608, 1940, 90, -22);
			break;
		case 35:    // the lower yard's east wall: the outfall's culvert; the plate to the machine hall
			Look(mo, st, 4880, 1500, 15, -8);
			break;
		case 36:    // the upper yard's east wall: the water tower's foot, the reservoir's glass
			Look(mo, st, 4880, 2700, 10, -10);
			break;
		case 37:    // the cells: Doom's stone, the demon's face
			Look(mo, st, 3320, -230, 270, 0);
			break;
		case 38:    // the tunnel's seam: END OF INSTITUTE PREMISES, Doom beyond
			Look(mo, st, 5280, 1280, 25, 0);
			break;
		case 39:    // the machine hall: the exit door, the EXIT sign hung before it
			Look(mo, st, 5760, 1312, 0, -16);
			break;
		case 40:    // ... the hall from its east end
			Look(mo, st, 5990, 1450, 200, 0);
			break;
		// the way out (PLAN.md, "MAP20: our way out behind the Doom exit door"): the door opened at the start of
		// view 41 is open (34 tics up, 150 waiting) through view 42 and shut again by view 44
		case 41:    // the exit door open, from the machine hall: the night room straight behind it
			if (st == 1) UseExitDoor(mo);
			if (st == 70) Info(String.Format("view 41: the exit door's opening %.1f", ExitDoorOpening()));
			Look(mo, st, 5880, 1312, 0, 0);
			break;
		case 42:    // ... from inside the night room: the door's opening, the room's wall over it, the hall beyond
			if (st == 70) Info(String.Format("view 42: the exit door's opening %.1f", ExitDoorOpening()));
			Look(mo, st, 6298, 1290, 172, 0);
			break;
		case 43:    // down the night room to its north end: the empty brass frame there (the way out not built yet)
			Look(mo, st, 6208, 1200, 90, 0);
			break;
		case 44:    // the door shut again, from inside: its back, EXITDOOR, under the night room's wall
			if (st == 70) Info(String.Format("view 44: the exit door's opening %.1f", ExitDoorOpening()));
			Look(mo, st, 6248, 1312, 180, 0);
			break;
		case 45:    // the upper yard's south-west corner: the wall over the squeeze stair's doorway (2026-11-25: the
			        // doorway had a sky of its own, so nothing was drawn over it and the sky showed in a stripe)
			Look(mo, st, 3900, 2560, 222, -12);
			break;
		// the way out built with the Pair (PLAN.md, "MAP20: the way out built with the Pair"; "MAP20: the night room's
		// frames are plain, the grates, the inner gate")
		case 46:    // the inner gate at the tunnel's east end, shut (the bolt not drawn), from the tunnel
			if (st == 70) Info(String.Format("view 46: the inner gate's opening %.1f", Opening(GATE_TAG)));
			Look(mo, st, 5420, 1312, 0, 0);
			break;
		case 47:    // the sluice's bolt in the tunnel's north wall, its own lamp over it (dim: the sluice not held open)
			Look(mo, st, 5264, 1280, 90, -4);
			break;
		case 48:    // ... drawn
			if (st == 1) DrawBolt(mo);
			if (st == 70) Info(String.Format("view 48: the bolt drawn %d, the sluice's opening %.1f", (Bolt() && Bolt().drawn) ? 1 : 0, Opening(SLUICE)));
			Look(mo, st, 5264, 1280, 90, -4);
			break;
		case 49:    // the inner gate up (the bolt drawn): the machine hall beyond
			if (st == 70) Info(String.Format("view 49: the inner gate's opening %.1f", Opening(GATE_TAG)));
			Look(mo, st, 5420, 1312, 0, 0);
			break;
		case 50:    // the night room's north end: its empty frame, plain brass, the grate before it
			Look(mo, st, 6208, 1236, 90, 0);
			break;
		case 51:    // ... its south end, the other
			Look(mo, st, 6208, 1388, 270, 0);
			break;
		case 52:    // BLUE in the south frame: onto the reservoir, its water standing in the doorway, run into the grate
			if (st == 1) HangQuiet(mo, Blue(), BRASS_S);
			if (st == 70) Info(String.Format("view 52: %s; the grates %.1f, R %.1f, the flow %.0f", Brass(), W(TN), W(TR), LinkFlow(BRASS_S)));
			Look(mo, st, 6208, 1300, 270, 10);
			break;
		case 53:    // BLUE taken down; one leaf in the north frame (its twin leaning on C's floor): a shut door
			if (st == 1) { TakeDoor(mo, Blue()); if (h.carried) h.BeltPutBack(h.carried); HangQuiet(mo, Leaf(0), BRASS_N); }
			if (st == 70) Info("view 53: " .. Brass());
			Look(mo, st, 6208, 1236, 90, 0);
			break;
		case 54:    // its twin in the south frame: the way out built, the room again through the north end
			if (st == 1) HangQuiet(mo, Leaf(1), BRASS_S);
			if (st == 70) Info("view 54: " .. Brass());
			Look(mo, st, 6208, 1236, 90, 0);
			break;
		case 55:    // ... and through the south end
			Look(mo, st, 6208, 1388, 270, 0);
			break;
		// the coal dock (PLAN.md, "MAP20: the coal dock, the float and the stream")
		case 56:    // dry, the float aground at the east end, 151 beyond it, from the quay by the gateway
			Look(mo, st, 3536, 1440, 150, 12);
			break;
		case 57:    // ... BLUE in 151: Q at its brim, the float afloat and still, its deck 28 over the quay
			if (st == 1) HangQuiet(mo, Blue(), 151);
			if (st == 70) Info("view 57: " .. FloatStr());
			Look(mo, st, 3536, 1440, 150, 12);
			break;
		case 58:    // ... GREEN in 152 too: the stream, Q held, the float under way west, from the quay further west
			if (st == 1) HangQuiet(mo, Green(), 152);
			if (st == 70) Info("view 58: " .. FloatStr());
			Look(mo, st, 3000, 1450, 30, 8);
			break;
		case 59:    // the float at rest under the alcove, from the quay (put at its west stop: the crossing takes 12 s)
			if (st == 1 && Lighter()) { Lighter().SetOrigin((DOCK_LO, DOCK_Y, Lighter().pos.z), false); Lighter().Place(); }
			if (st == 70) Info("view 59: " .. FloatStr());
			Look(mo, st, 2690, 1450, 128, -4);
			break;
		case 60:    // the alcove from the deck: its soulsphere, rockets and backpack
			Look(mo, st, DOCK_LO, 1560, 90, -4, Lighter() ? Lighter().Deck() : 18);
			break;
		// the cell under the deep end (PLAN.md, "MAP20: the cell under the deep end"): its tenants kept in this mode
		case 61:    // the bath dry: the cell's pressure door and its lamps in the copy's pit's south wall, beside the empty
			        // recess of 141, from the pit
			if (st == 1) { Set(TSB, SB_PIT); Free(TSB); }
			if (st == 70) Info("view 61: " .. CellDoor());
			Look(mo, st, CX + 800, 260 + CY, 270, 8);
			break;
		case 62:    // ... USEd: open, the cell beyond it, its tenants (asleep: the player is no target here), its finds
			if (st == 1) UseLineOf(mo, PD_CELL);
			if (st == 70) Info("view 62: " .. CellDoor());
			Look(mo, st, CELL_DOOR_X, -1990, 270, 4);
			break;
		case 63:    // the float's deck from close by and above, as from the quay west of it (Vadim's shot of 2026-12-02: the
			        // deck was one flat tar colour): Q dry, the float aground at its east stop; its planks, hatch and bollards
			if (st == 1 && Lighter()) { Set(TQ, -32); Lighter().SetOrigin((DOCK_HI, DOCK_Y, Lighter().pos.z), false); Lighter().Place(); }
			if (st == 70) Info("view 63: " .. FloatStr());
			Look(mo, st, 3230, 1512, 14, 20);
			break;
		case 64:    // ... and with a little water in Q (6 deep: the float still aground, the surface inside the deck picture's
			        // own 80 of height, where a flat sprite is cut by it)
			if (st == 1) Set(TQ, -26);
			if (st == 70) Info("view 64: " .. FloatStr());
			Look(mo, st, 3230, 1512, 14, 20);
			break;
		case 65:    // (the automap's shot, as before from the deck by the alcove)
			if (st == 1 && Lighter()) { Lighter().SetOrigin((DOCK_LO, DOCK_Y, Lighter().pos.z), false); Lighter().Place(); }
			Look(mo, st, DOCK_LO, 1560, 90, -4, Lighter() ? Lighter().Deck() : 18);
			break;
		}
	}

	// --- MODE=5: the fights' causes --------------------------------------------------------------
	bool Due(string name, int cause, int tag, int height, bool expect)
	{
		int arg = Key(tag, height);
		int at = At(cause, arg), left = AmbushLeft(cause, arg);
		Check(name, expect ? at > 0 && left == 0 : at > 0 && left == at,
			String.Format("%d of %d came; %s", at - left, at, Levels()));
		return true;
	}
	bool Coming(string name, int cause, int tag, int height, int limit = 350)
	{
		int arg = Key(tag, height);
		int at = At(cause, arg), left = AmbushLeft(cause, arg);
		if (left > 0 && opT < limit) return false;
		Check(name, at > 0 && left == 0, String.Format("%d of %d came within %.1f s; %s", at - left, at, opT / 35., Levels()));
		return true;
	}
	Array<Actor> walkers;
	void Fights(Actor mo)
	{
		AjarDoor blue = Blue(), green = Green();
		if (Op())
		{
			Info(String.Format("water ambush groups %d", ambKey.Size()));
			PoseF(mo, 224, 192, 90);
			Next();
		}
		// P: not before it stands over 200; then the cacodemons
		if (Op() && Hang(mo, "blueIn101", blue, 101)) Next();
		if (Op() && Rest("P_blue101", TP, Measured(E_P101))) Next();
		if (Op() && Due("P_notAt96", 60, TP, 200, false)) Next();
		if (Op() && Hang(mo, "blueIn102", blue, 102)) Next();
		if (Op())
		{
			int arg = Key(TP, 200);
			bool early = AmbushLeft(60, arg) < At(60, arg);
			if (W(TP) < 200 && !early && opT < 1400) return;
			Check("P_noneBefore200", !early || W(TP) >= 200, Levels());
			Next();
		}
		if (Op() && Coming("P_cacosOver200", 60, TP, 200)) Next();
		// C: the walkway's second lot when it is first dry; the cells open
		if (Op() && Due("C_notWhileFull", 61, TC, -120, false)) Next();
		if (Op() && Hang(mo, "greenIn113", green, 113)) Next();
		if (Op() && Coming("C_impsWhenDry", 61, TC, -120, 700)) Next();
		if (Op() && DoorState("cellAOpen", PD_CA, true, 350)) Next();
		if (Op() && DoorState("cellBOpen", PD_CB, true, 350)) Next();
		// flooding C drowns what walks on its floor: the cells' company put out on the floor, and C flooded
		if (Op())
		{
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			int n = 0;
			while (a = Actor(it.Next()))
			{
				if (!a.bIsMonster || a.health <= 0 || a.pos.y > -32 || a.pos.y < -420 || a.pos.x < 3000 || a.pos.x > 3440) continue;
				a.SetOrigin((2600 + 64 * (n % 8), 300 + 64 * (n / 8), -128), false);
				walkers.Push(a);
				n++;
			}
			Info(String.Format("%d from the cells on C's floor", n));
			Next();
		}
		if (Op() && TakeDown(mo, "greenOutOf113", green)) Next();
		if (Op() && Hang(mo, "blueIn111", blue, 111)) Next();
		if (Op())
		{
			int pinkies = 0, pinkiesDead = 0, hurt = 0;
			for (int i = 0; i < walkers.Size(); i++)
			{
				let a = walkers[i];
				if (!a) continue;
				if (a is "Demon") { pinkies++; if (a.health <= 0) pinkiesDead++; }
				if (a.health < a.SpawnHealth()) hurt++;
			}
			if (opT < 35 * 20) return;
			Check("floodingDrowns", walkers.Size() > 0 && pinkies > 0 && pinkiesDead == pinkies && hurt > 0,
				String.Format("%d walkers, pinkies %d dead of %d, %d hurt; C %.1f", walkers.Size(), pinkiesDead, pinkies, hurt, W(TC)));
			Next();
		}
		// T: company when the float trips
		if (Op() && Due("T_notYet", 60, TT, 216, false)) Next();
		if (Op() && Hang(mo, "tealIn113", Leaf(0), 113)) Next();
		if (Op() && Hang(mo, "tealIn121", Leaf(1), 121)) Next();
		if (Op() && Coming("T_companyAt216", 60, TT, 216, 900)) Next();
		// K: lost souls and cacodemons when it first stands over 150
		if (Op() && Due("K_notYet", 60, TK, 150, false)) Next();
		if (Op() && Hang(mo, "blueIn131", blue, 131)) Next();
		if (Op() && Rest("K_blue131", TK, Measured(E_K131))) Next();
		if (Op() && Due("K_notAt96", 60, TK, 150, false)) Next();
		if (Op() && Hang(mo, "blueIn133", blue, 133)) Next();
		if (Op() && Coming("K_soulsOver150", 60, TK, 150, 700)) Next();
		// Q (the coal dock, 2026-12-02): cacodemons and lost souls over the cut when it first stands at or over -20
		if (Op() && Due("Q_notYet", 60, TQ, Q_AMBUSH, false)) Next();
		if (Op() && Hang(mo, "blueIn151", blue, 151)) Next();
		if (Op() && Coming("Q_firstWater", 60, TQ, Q_AMBUSH, 700)) Next();
		// the filter house (2026-12-19): imps in its hall when the intake first stands over -24 (BLUE in 161), and when
		// the tank is first under -48 (GREEN in 161, the blank cut at 162 and hung in 163: the key free)
		if (Op() && Due("W_notYet", 60, TW, -24, false)) Next();
		if (Op() && PoseAt(mo, FRONT + 161)) Next();
		if (Op() && Hang(mo, "blueIn161", blue, 161)) Next();
		if (Op() && Coming("W_impsOver24", 60, TW, -24, 700)) Next();
		if (Op() && Due("F_notYet", 61, TF, H_KEY, false)) Next();
		if (Op() && Hang(mo, "greenIn161", green, 161)) Next();
		if (Op() && PoseAt(mo, FRONT + 162)) Next();
		if (Op() && CutBlank(mo, "blankCutAt162", HouseBlank(), 162)) Next();
		if (Op() && PoseAt(mo, FRONT + 163)) Next();
		if (Op() && Hang(mo, "blankIn163", HouseBlank(), 163)) Next();
		if (Op() && Coming("F_impsUnder48", 61, TF, H_KEY, 1050)) Next();
		// each once: every water ambusher has come, and no more are left to come again
		if (Op())
		{
			int total = 0, left = 0;
			for (int i = 0; i < ambKey.Size(); i++) { total += ambAt[i]; left += AmbushLeft(ambKey[i] >> 16, ambKey[i] & 0xFFFF); }
			Check("eachWaterAmbushOnce", left == 0 && total > 0, String.Format("%d ambushers, %d left", total, left));
			Next();
		}
	}

	// --- MODE=6: the secret way out -------------------------------------------------------------
	Vector2 Copy(double x, double y) { return (CX - x, y + CY); }
	bool InCopy(Vector2 p) { return p.y < -1192; }      // (the copy ends at -1192: the secret night room is north of it)
	// the copy's marker (args[3] 0), or the secret night room's (args[3] 1: it flips nothing, it only hides; north of the
	// copy, which ends at -1192), or the cell's under the deep end (args[3] 1 too, south of the copy's pit: CellMarker)
	AjarLeftHanded Marker(bool room = false)
	{
		let it = ThinkerIterator.Create("AjarLeftHanded");
		AjarLeftHanded mk;
		while (mk = AjarLeftHanded(it.Next())) if ((mk.args[3] != 0) == room && (!room || mk.pos.y > -1192)) return mk;
		return null;
	}
	AjarLeftHanded CellMarker()
	{
		let it = ThinkerIterator.Create("AjarLeftHanded");
		AjarLeftHanded mk;
		while (mk = AjarLeftHanded(it.Next())) if (mk.args[3] != 0 && mk.pos.y < CELL_Y2) return mk;
		return null;
	}
	// lines of the secret night room the automap draws (seen, and not kept off it)
	int SecretRoomOnTheMap()
	{
		int n = 0;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (InSecretNightOrFrame(l.v1.p) && InSecretNightOrFrame(l.v2.p) && (l.flags & Line.ML_MAPPED) && !(l.flags & Line.ML_DONTDRAW)) n++;
		}
		return n;
	}
	// walks (keys held) towards (x, y); true once within r
	bool Toward(Actor mo, Vector2 to, int key = WALKKEY, int b = 0, double r = 12)
	{
		Vector2 d = to - mo.pos.xy;
		if (d.Length() < r) return true;
		mo.angle = VectorAngle(d.x, d.y);
		Keys(key, b);
		return false;
	}
	double maxDev;              // the most the copy's water was off the bath's, any tic
	Vector3 prev;
	bool crossed;
	int crossT;
	LeftHandDummy dummyIn, dummyBehind;
	Actor shot;
	Vector3 shotLast;
	bool shotGone;
	int wp;

	// over the sill of the pane before the player and through it: `dir` 180 into the copy, 0 back out;
	// the landing is checked against the portal's shift (32, -2048) and the walk goes on `after` tics
	bool Through(Actor mo, string name, double dir, int after = 35)
	{
		Line a = h.FindLine(PANE4), b = h.FindLine(PANE4_FAR);
		bool into = dir == 180;
		if (opT == 0) { crossed = false; prev = mo.pos; }
		mo.angle = dir;
		if (!crossed)
		{
			if (InCopy(mo.pos.xy) == into && (mo.pos.xy - prev.xy).Length() > 200)
			{
				crossed = true;
				crossT = opT;
				Vector2 shift = into ? (32, -2048) : (-32, 2048);
				double e = (mo.pos.xy - (prev.xy + shift)).Length();
				Check(name, e < 24 && abs(Actor.DeltaAngle(mo.angle, dir)) < 0.001,
					String.Format("before %s, after %s facing %.1f: the shift says %s, off by %.2f (a tic's walk); turn %.3f; water %.1f",
					PStr(prev), PStr(mo.pos), mo.angle, PStr((prev.xy + shift, prev.z)), e, LeftHandTest.Turn(into ? a : b, into ? b : a), W(TSB)));
			}
			else
			{
				prev = mo.pos;
				Keys(WALKKEY, BT_JUMP);
				if (opT < 350) return false;
				Check(name, false, String.Format("not through after %d tics: player %s, water %.1f", opT, PStr(mo.pos), W(TSB)));
				return true;
			}
		}
		Keys(WALKKEY);
		return opT - crossT >= after;
	}

	bool Shoot(Actor mo, string name, class<Actor> type, double y, LeftHandDummy want, LeftHandDummy notWant, double xMin, double xMax)
	{
		if (opT == 0)
		{
			PoseF(mo, -300, y, 180);
			if (want) want.hits = 0;
			if (notWant) notWant.hits = 0;
			shot = mo.SpawnPlayerMissile(type, 180, nofreeaim: true, noautoaim: true);
			shotGone = false;
			shotLast = shot ? shot.pos : (0, 0, 0);
		}
		if (shot && shot.bMissile) shotLast = shot.pos;
		else shotGone = true;
		if (opT < 70) return false;
		bool ok = shotGone && shotLast.x >= xMin && shotLast.x <= xMax;
		if (want) ok = ok && want.hits > 0;
		if (notWant) ok = ok && notWant.hits == 0;
		Check(name, ok, String.Format("%s last flying at %s; the dummy in the copy hit %d%s", type.GetClassName(), PStr(shotLast),
			want ? want.hits : notWant.hits, want ? "" : " (none wanted)"));
		if (shot) shot.Destroy();
		return true;
	}

	bool Hitscan(Actor mo, string name, double y, LeftHandDummy want, LeftHandDummy notWant)
	{
		PoseF(mo, -300, y, 180);
		if (want) want.hits = 0;
		if (notWant) notWant.hits = 0;
		Actor puff;
		int dmg;
		[puff, dmg] = mo.LineAttack(180, 4096, 0, 10, 'Hitscan', "BulletPuff", LAF_NORANDOMPUFFZ);
		bool ok = want ? want.hits == 1 : notWant.hits == 0 && puff && puff.pos.x > GLASS - 1 && !InCopy(puff.pos.xy);
		Check(name, ok, String.Format("dummy hit %d; puff %s", want ? want.hits : notWant.hits, puff ? PStr(puff.pos) : "none"));
		return true;
	}

	// a path of the bath's points (walked in the copy, where each is (CX - x, y + CY))
	static const double PATHX[] = { -740, -560, -480, -300, -300, -448 };
	static const double PATHY[] = { 450, 450, 450, 450, 600, 600 };

	void Secret(Actor mo)
	{
		testing6 = true;
		lastPos = mo.pos;
		AjarDoor blue = Blue(), green = Green(), tealA = Leaf(0), tealB = Leaf(1);
		let cb = B(TSBL), sb = B(TSB);
		if (cb && sb) maxDev = max(maxDev, abs(cb.w - sb.w));
		if (Op())
		{
			Line a = h.FindLine(PANE4), b = h.FindLine(PANE4_FAR);
			Vector2 p = (0, 0);
			if (a && b) p = LeftHandTest.Through(a, b, (GLASS, 352));
			Check("openingIsAShift", a && b && abs(Actor.DeltaAngle(LeftHandTest.Turn(a, b), 0)) < 1e-9 && (p - (GLASS + 32, 352 - 2048)).Length() < 1e-6,
				a && b ? String.Format("turn %.6f; (-848, 352) goes to (%.3f, %.3f)", LeftHandTest.Turn(a, b), p.x, p.y) : "no lines");
			let mk = Marker();
			int hidden = 0;
			if (mk) for (int i = 0; i < level.lines.Size(); i++)
				if (mk.Inside(level.lines[i].v1.p) && mk.Inside(level.lines[i].v2.p) && level.lines[i].flags & Line.ML_DONTDRAW) hidden++;
			Check("copyOffTheMap", mk && mk.args[2] && !mk.revealed && hidden > 50, String.Format("%d lines of the copy not drawn", hidden));
			Check("copyFollowsTheBath", cb && cb.follow == sb && cb.w == sb.w && cb.floorZ == sb.floorZ,
				cb ? String.Format("copy %.2f (floor %.1f), bath %.2f (floor %.1f)", cb.w, cb.floorZ, sb.w, sb.floorZ) : "no copy basin");
			Check("threeSecrets", level.total_secrets == Secrets(), String.Format("%d (the copy's passage, the dock's alcove, the cell under the deep end)", level.total_secrets));
			// the secret way out is built by the player: no line ends the level at load; the secret night room's mouths
			// are the frames' USE lines, and its lines are not on the automap (not seen)
			int exits = 0, smouths = 0, mapped = 0;
			for (int i = 0; i < level.lines.Size(); i++)
			{
				Line l = level.lines[i];
				if (l.special == 243 || l.special == 244) exits++;
				if (InSecretNightOrFrame(l.v1.p) && InSecretNightOrFrame(l.v2.p) && (l.flags & Line.ML_MAPPED)) mapped++;
			}
			let it = level.CreateLineIdIterator(SECRET_MOUTH);
			int li;
			while ((li = it.Next()) >= 0) if (level.lines[li].special == 130 && !(level.lines[li].activation & SPAC_Cross)) smouths++;
			Check("noExitLineAtLoad", exits == 0 && smouths == 2 && !h.secretOutBuilt && !h.wayOutBuilt, String.Format("%d exit lines, %d secret mouths as USE lines; %s", exits, smouths, SecretBrass()));
			Check("secretNightRoomNotOnTheMap", mapped == 0, String.Format("%d of its lines mapped", mapped));
			int frames = 0;
			let fi = ThinkerIterator.Create("AjarFrame");
			AjarFrame f;
			while (f = AjarFrame(fi.Next())) if (InCopy(f.pos.xy)) frames++;
			Check("noFramesInTheCopy", frames == 0 && h.FindFrame(141) && h.FindFrame(142), String.Format("%d", frames));
			Next();
		}
		// BLUE in 142: the bath at 0, the copy with it
		if (Op() && PoseAt(mo, FRONT + 142)) Next();
		if (Op() && Hang(mo, "blueIn142", blue, 142)) Next();
		if (Op() && Rest("SB_blue142", TSB, Measured(E_SB142))) Next();
		if (Op())
		{
			Check("copyAt0", abs(W(TSBL) - W(TSB)) < 1e-6 && abs(W(TSB)) < 0.5, Levels() .. String.Format(" copy %.3f", W(TSBL)));
			Next();
		}
		// the swim from the shallow end to the fourth pane, over its sill and through: into the copy's water
		if (Op())
		{
			if (!Toward(mo, (-780, 352), WALKKEY, BT_JUMP, 16) && opT < 700) return;
			Check("swumToTheFourthPane", (mo.pos.xy - (-780, 352)).Length() < 24, String.Format("player %s waterlevel %d after %d tics", PStr(mo.pos), mo.waterlevel, opT));
			Next();
		}
		if (Op() && Through(mo, "throughTheOpening", 180)) Next();
		if (Op())
		{
			let mk = Marker();
			Check("inTheCopysWater", InCopy(mo.pos.xy) && mo.pos.x < CX + 832 && mo.waterlevel >= 1 && abs(W(TSBL) - W(TSB)) < 1e-6,
				String.Format("player %s waterlevel %d; copy %.2f, bath %.2f", PStr(mo.pos), mo.waterlevel, W(TSBL), W(TSB)));
			Check("copyOnTheMapOnceEntered", mk && mk.revealed);
			int mapped = 0, hidden = 0;
			for (int i = 0; i < level.lines.Size(); i++)
			{
				Line l = level.lines[i];
				if (!InSecretNightOrFrame(l.v1.p) || !InSecretNightOrFrame(l.v2.p)) continue;
				if (l.flags & Line.ML_MAPPED) mapped++;
				if (l.flags & Line.ML_DONTDRAW) hidden++;
			}
			let rm = Marker(true);
			Check("secretNightRoomStillOffTheMap", SecretRoomOnTheMap() == 0 && rm && !rm.revealed && !rm.flippedCount,
				String.Format("%d of its lines drawn on coming into the copy (%d seen, %d kept off the map); its marker revealed %d, flipped %d",
				SecretRoomOnTheMap(), mapped, hidden, rm && rm.revealed, rm ? rm.flippedCount : -1));
			Next();
		}
		// and back: the copy's fourth pane, from its water, into the bath
		if (Op())
		{
			if (!Toward(mo, Copy(-780, 352), WALKKEY, BT_JUMP, 16) && opT < 350) return;
			Check("swumToTheCopysFourthPane", (mo.pos.xy - Copy(-780, 352)).Length() < 24, PStr(mo.pos));
			Next();
		}
		if (Op() && Through(mo, "backThroughTheOpening", 0)) Next();
		if (Op())
		{
			Check("backInTheBathsWater", !InCopy(mo.pos.xy) && mo.pos.x > GLASS && mo.waterlevel >= 1, String.Format("player %s waterlevel %d", PStr(mo.pos), mo.waterlevel));
			Next();
		}
		// a mirror pane is a wall: swimming at the third goes nowhere
		if (Op())
		{
			if (!Toward(mo, (-780, 256), WALKKEY, BT_JUMP, 16) && opT < 350) return;
			Next();
		}
		if (Op())
		{
			mo.angle = 180;
			Keys(WALKKEY, BT_JUMP);
			if (opT < 105) return;
			Keys();
			Check("mirrorPaneIsAWall", !InCopy(mo.pos.xy) && mo.pos.x > -832 && mo.pos.x < -790, String.Format("player %s after 3 s", PStr(mo.pos)));
			Next();
		}
		// shots: through the opening they fly on into the copy; at a mirror they stop
		if (Op())
		{
			Vector2 p = Copy(-700, 352), q = Copy(-700, 256);
			dummyIn = LeftHandDummy(Actor.Spawn("LeftHandDummy", (p, 0)));
			dummyBehind = LeftHandDummy(Actor.Spawn("LeftHandDummy", (q, 0)));
			Next();
		}
		if (Op() && Shoot(mo, "rocketThroughTheOpening", "Rocket", 352, dummyIn, null, CX + 700 - 40, CX + 848)) Next();
		if (Op() && Shoot(mo, "plasmaThroughTheOpening", "PlasmaBall", 352, dummyIn, null, CX + 700 - 40, CX + 848)) Next();
		if (Op() && Shoot(mo, "rocketAtAMirrorStops", "Rocket", 256, null, dummyBehind, GLASS - 1, -800)) Next();
		if (Op() && Hitscan(mo, "hitscanThroughTheOpening", 352, dummyIn, null)) Next();
		if (Op() && Hitscan(mo, "hitscanAtAMirrorStops", 256, null, dummyBehind)) Next();
		if (Op())
		{
			dummyIn.Destroy();
			dummyBehind.Destroy();
			PoseF(mo, -760, 352, 180, -40);
			Next();
		}
		// in again, and the bath's level changed behind the player: BLUE moved to 141 (both at -64), then GREEN (both
		// dry). Into the copy he comes only by swimming; out of it at any level by its steps at the fourth pane (PLAN.md,
		// "MAP20: the secret way out built by the player"), with a door or without
		if (Op() && Through(mo, "inAgain", 180, 20)) Next();
		if (Op() && Hang(mo, "blueIn141_behindHim", blue, 141)) Next();
		if (Op())
		{
			mo.vel.xy = (0, 0);
			if (Rest("SB_blue141", TSB, Measured(E_SB141))) Next();
		}
		if (Op())
		{
			Check("copyAtMinus64", abs(W(TSBL) - W(TSB)) < 1e-6 && abs(W(TSB) + 64) < 0.5, String.Format("copy %.3f, bath %.3f", W(TSBL), W(TSB)));
			PoseF(mo, CX - (STEPS_FOOT + 24), 352 + CY, 0, W(TSB) - 20);
			Next();
		}
		// at -64: from the copy's water up its steps and through the opening, into the room's water
		if (Op() && OutByTheSteps(mo, "backByTheStepsAtMinus64", null)) Next();
		if (Op())
		{
			Check("inTheRoomsWaterAtMinus64", !InCopy(mo.pos.xy) && mo.pos.x > -832 && mo.waterlevel >= 1, String.Format("player %s waterlevel %d", PStr(mo.pos), mo.waterlevel));
			Next();
		}
		// ... but not back in: the sill 64 over the room's water
		if (Op() && NoWayIn(mo, "noWayIntoTheCopyAtMinus64")) Next();
		if (Op() && Hang(mo, "greenIn141_drains", green, 141)) Next();
		if (Op())
		{
			mo.vel.xy = (0, 0);
			if (Rest("SB_green141", TSB, -160)) Next();
		}
		if (Op())
		{
			Check("copyDry", abs(W(TSBL) - W(TSB)) < 1e-6 && !B(TSBL).Wet() && !B(TSB).Wet(), String.Format("copy %.3f, bath %.3f", W(TSBL), W(TSB)));
			Next();
		}
		// dry: from the room's pit no way into the copy (the sill 160 over the pit's floor)
		if (Op() && NoWayIn(mo, "noWayIntoTheCopyDry")) Next();
		// dry, from the copy's pit: up its steps with empty hands, and with a leaf in hand
		if (Op())
		{
			PoseF(mo, CX - (STEPS_FOOT + 24), 352 + CY, 0);
			Check("inTheCopysDryPit", InCopy(mo.pos.xy) && abs(mo.pos.z - SB_PIT) < 1 && !h.carried, PStr(mo.pos));
			Next();
		}
		if (Op() && OutByTheSteps(mo, "backByTheStepsDryEmptyHanded", null)) Next();
		if (Op())
		{
			PoseF(mo, CX - (STEPS_FOOT + 24), 352 + CY, 0);
			TakeDoor(mo, tealA);
			Check("aLeafInHandInTheCopysDryPit", InCopy(mo.pos.xy) && h.carried == tealA, String.Format("%s, carrying %s", PStr(mo.pos), Carrying()));
			Next();
		}
		if (Op() && OutByTheSteps(mo, "backByTheStepsDryWithALeaf", tealA)) Next();
		// back in the copy (posed: the bath is dry) with the leaf: to its door, the passage, the secret night room
		if (Op())
		{
			PoseF(mo, CX + 620, 450 + CY, 90);
			wp = 0;
			Next();
		}
		if (Op())        // the copy's pit, the steps up to the shallow end, the stair, the poolside, to its door
		{
			if (wp < 6 && Toward(mo, Copy(PATHX[wp], PATHY[wp]), WALKKEY, 0, 12)) wp++;
			if (wp < 6 && opT < 1400) return;
			Keys();
			Check("toTheCopysDoorDry", wp == 6 && abs(mo.pos.z) < 1 && h.carried == tealA, String.Format("player %s after %.1f s, at point %d of 6, carrying %s",
				PStr(mo.pos), opT / 35., wp, Carrying()));
			Next();
		}
		if (Op())
		{
			mo.angle = 90;
			Line door = null;
			for (int i = 0; i < level.lines.Size(); i++)
			{
				Line l = level.lines[i];
				if (l.special == 12 && InCopy(l.v1.p) && l.v1.p.y == 648 + CY && l.v2.p.y == 648 + CY) door = l;
			}
			bool used = door && door.Activate(mo, 0, SPAC_Use);
			Check("copysDoorOpens", used, door ? String.Format("(%.0f,%.0f)-(%.0f,%.0f)", door.v1.p.x, door.v1.p.y, door.v2.p.x, door.v2.p.y) : "no door");
			Next();
		}
		if (Op() && Stand(mo, 40)) Next();
		// through the door and the passage (the secret) into the secret night room, the leaf in hand
		if (Op())
		{
			if (!Toward(mo, (SN_RUNNER, SN_Y + 64)) && opT < 280) return;
			Keys();
			Check("secretFoundOnTheWay", level.found_secrets == 1 && level.total_secrets == Secrets(), String.Format("%d of %d", level.found_secrets, level.total_secrets));
			let rm = Marker(true);
			Check("secretNightRoomOnTheMapOnceEntered", rm && rm.revealed && SecretRoomOnTheMap() > 0, String.Format("%d of its lines drawn", SecretRoomOnTheMap()));
			Check("inTheSecretNightRoomWithTheLeaf", InSecretNight(mo.pos.xy) && h.carried == tealA,
				String.Format("%s on %s, carrying %s", PStr(mo.pos), TexMan.GetName(mo.CurSector.GetTexture(Sector.floor)), Carrying()));
			AjarFrame w = F(SECRET_W), e = F(SECRET_E);
			Check("twoEmptySecretBrassFrames", w && e && !w.door && !e.door && w.args[1] == 0 && e.args[1] == 0 && w.args[2] == SECRET_E
				&& e.args[2] == SECRET_W && w.args[4] == PAIR_ANY && e.args[4] == PAIR_ANY && !h.secretOutBuilt && SecretMouthsExit() == 0, SecretBrass());
			let bn = B(TNS);
			Check("theSecretGratesAnOutfall", bn && bn.Outfall() && !bn.Wet() && wh.BasinAtLine(h.FindLine(SECRET_W)) == bn
				&& wh.BasinAtLine(h.FindLine(SECRET_E)) == bn && bn != B(TN)
				&& TexMan.GetName(level.PointInSector((SN_X + 16, SN_Y + 128)).GetTexture(Sector.floor)) ~== "AJGRATE"
				&& TexMan.GetName(level.PointInSector((SN_X + 304, SN_Y + 128)).GetTexture(Sector.floor)) ~== "AJGRATE", bn ? String.Format("w %.1f", bn.w) : "no basin");
			Next();
		}
		// the empty west frame walked into: nothing ends
		if (Op() && PoseAt(mo, FRONT + SECRET_W)) Next();
		if (Op())
		{
			Keys(WALKKEY);
			if (opT < 70) return;
			Keys();
			Check("emptySecretFrameEndsNothing", InSecretNightOrFrame(mo.pos.xy) && !h.secretOutBuilt && h.carried == tealA, String.Format("player %s", PStr(mo.pos)));
			Next();
		}
		// the leaf alone in the west frame: shut, nothing ends; walked into, a wall
		if (Op())
		{
			PoseAt(mo, FRONT + SECRET_W);
			h.UseFrame(F(SECRET_W), mo);
			Check("oneLeafInASecretFrame", F(SECRET_W).door == tealA && !h.carried && tealA.Shut() && !h.secretOutBuilt && SecretMouthsExit() == 0,
				String.Format("%s; said \"%s\"", SecretBrass(), h.said));
			Next();
		}
		if (Op())
		{
			Keys(WALKKEY);
			if (opT < 70) return;
			Keys();
			Check("shutLeafInASecretFrameEndsNothing", InSecretNightOrFrame(mo.pos.xy) && !h.secretOutBuilt, String.Format("player %s", PStr(mo.pos)));
			Next();
		}
		// BLUE in the east frame: onto the reservoir, which runs into the grate; nothing ends, and nothing between it and the leaf
		if (Op())
		{
			TakeDoor(mo, blue);
			PoseAt(mo, FRONT + SECRET_E);
			h.UseFrame(F(SECRET_E), mo);
			Check("blueInTheOtherSecretFrame", F(SECRET_E).door == blue && !h.carried && h.said == "The BLUE door opens where it always opens."
				&& !h.secretOutBuilt && SecretMouthsExit() == 0 && tealA.Shut(), String.Format("%s; said \"%s\"", SecretBrass(), h.said));
			Next();
		}
		if (Op() && Stand(mo, 105)) Next();
		if (Op())
		{
			Check("blueRunsTheReservoirIntoTheSecretGrate", !B(TNS).Wet() && abs(W(TR) - 288) < 0.01 && LinkFlow(SECRET_E) > 32 && !h.secretOutBuilt,
				String.Format("the grates %.1f (dry %d), R %.1f, the flow %.0f a tic", W(TNS), !B(TNS).Wet(), W(TR), LinkFlow(SECRET_E)));
			Next();
		}
		if (Op() && TakeDown(mo, "blueOutOfTheSecretFrame", blue)) Next();
		// the leaf comes down again, and goes back up
		if (Op())
		{
			PoseAt(mo, FRONT + SECRET_W);
			h.UseFrame(F(SECRET_W), mo);
			Check("leafComesDownFromASecretFrame", h.carried == tealA && !F(SECRET_W).door && !h.secretOutBuilt, String.Format("%s; said \"%s\"", SecretBrass(), h.said));
			h.UseFrame(F(SECRET_W), mo);
			Check("leafBackInTheWestFrame", F(SECRET_W).door == tealA && !h.carried && !h.secretOutBuilt, SecretBrass());
			mouthsAtLoad = Mouths();
			Next();
		}
		// its twin (from C's floor, by script) into the east frame: the secret way out, both for good, the plain one untouched
		if (Op())
		{
			TakeDoor(mo, tealB);
			PoseAt(mo, FRONT + SECRET_E);
			h.UseFrame(F(SECRET_E), mo);
			Check("secretWayOutBuiltWithThePair", h.secretOutBuilt && F(SECRET_E).door == tealB && F(SECRET_W).door == tealA && tealA.nailer == tealA
				&& tealB.nailer == tealB && tealA.args[0] == SECRET_E && tealB.args[0] == SECRET_W && SecretMouthsExit() == 2 && h.said.IndexOf("secret way out") >= 0,
				String.Format("%s; said \"%s\"", SecretBrass(), h.said));
			Check("plainWayOutUntouched", !h.wayOutBuilt && MouthsExit() == 0 && Mouths() == mouthsAtLoad && !F(BRASS_S).door && !F(BRASS_N).door,
				String.Format("%s (as built %s)", Brass(), mouthsAtLoad));
			// (2026-12-02: the leaves no longer stay, and a swap is no longer refused) the west leaf comes down: shut
			// again, hung again: built again; GREEN swapped for the east one: shut again, swapped back: built again
			PairComesDown(mo, "secretWayOut", SECRET_W, true);
			PairSwapped(mo, "secretWayOut", SECRET_E, green, true);
			Next();
		}
		// on into the west frame's mouth: the level ends by Exit_Secret (WorldUnloaded)
		if (Op() && PoseAt(mo, FRONT + SECRET_W)) Next();
		if (Op())
		{
			exiting6 = true;
			Keys(WALKKEY);
			if (opT < 140) return;
			exiting6 = false;
			Check("levelExitedInTime", false, String.Format("still here: %s; %s", PStr(mo.pos), SecretBrass()));
			Next();
		}
	}

	// the copy's steps at the fourth pane (map_highwater: SB_STEPS_X, the foot; room terms), the copy's pit floor
	const STEPS_FOOT = -664;
	const SB_PIT = -160;
	// the secret night room (map_highwater.SNIGHT: way_pair not turned, rose, its south-west corner (-1376, -1192), 320 by
	// 256; the frames' mouths at x -1376 (196, west) and -1056 (197, east), y -1096..-1032; its way in the middle of its
	// south wall, the passage's end)
	const SECRET_W = 196; const SECRET_E = 197;
	const SECRET_MOUTH = 591;
	const TNS = 32;
	const SN_X = -1376; const SN_Y = -1192; const SN_RUNNER = -1216;
	bool exiting6;
	string mouthsAtLoad;
	bool InSecretNight(Vector2 p) { return p.x > SN_X && p.x < SN_X + 320 && p.y > SN_Y && p.y < SN_Y + 256; }
	bool InSecretNightOrFrame(Vector2 p) { return p.x > SN_X - 64 && p.x < SN_X + 384 && p.y > SN_Y && p.y < SN_Y + 256; }
	int SecretMouthsExit()
	{
		int n = 0;
		let it = level.CreateLineIdIterator(SECRET_MOUTH);
		int i;
		while ((i = it.Next()) >= 0) if (level.lines[i].special == 244 && (level.lines[i].activation & SPAC_Cross) != 0) n++;
		return n;
	}
	string SecretBrass()
	{
		AjarFrame w = F(SECRET_W), e = F(SECRET_E);
		string ms = "";
		let it = level.CreateLineIdIterator(SECRET_MOUTH);
		int i;
		while ((i = it.Next()) >= 0) ms = ms .. String.Format("%s%d/%d", ms == "" ? "" : " ", level.lines[i].special, level.lines[i].activation);
		return String.Format("west %s, east %s; secret way out %d, mouths %s; carrying %s",
			w && w.door ? w.door.Label() .. (w.door.Shut() ? " (shut)" : String.Format(" (onto %d)", w.door.args[0])) : "-",
			e && e.door ? e.door.Label() .. (e.door.Shut() ? " (shut)" : String.Format(" (onto %d)", e.door.args[0])) : "-",
			h.secretOutBuilt, ms, Carrying());
	}
	// from the copy's pit (the player posed at the foot of its steps, facing them), up the steps and through the opening
	// into the room: true once he is through and has dropped into the room's pit (or its water), checked with `leaf` in hand
	bool OutByTheSteps(Actor mo, string name, AjarDoor leaf)
	{
		mo.angle = 0;
		Keys(WALKKEY, mo.waterlevel >= 2 ? BT_JUMP : 0);     // (swimming: up; on the steps a walk)
		bool through = !InCopy(mo.pos.xy) && mo.pos.x > -832;
		if (!through && opT < 280) return false;
		if (through && opT < 280 && mo.pos.z > FloorAt(mo.pos.xy) + 1 && mo.waterlevel == 0) return false;     // (still falling)
		Keys();
		Check(name, through && h.carried == leaf, String.Format("player %s after %d tics (the room's pit %.0f, the water %.1f), carrying %s",
			PStr(mo.pos), opT, FloorAt(mo.pos.xy), W(TSB), Carrying()));
		return true;
	}
	// from the room's pit at the fourth pane, swimming or walking at it: he stays in the room
	bool NoWayIn(Actor mo, string name)
	{
		if (opT == 0) PoseF(mo, -790, 352, 180, max(FloorAt((-790, 352)), W(TSB) - 20));
		mo.angle = 180;
		Keys(WALKKEY, BT_JUMP);
		if (opT < 140) return false;
		Keys();
		Check(name, !InCopy(mo.pos.xy), String.Format("player %s (the water %.1f, the sill 0)", PStr(mo.pos), W(TSB)));
		return true;
	}

	// --- MODE=11: the cell under the deep end (2026-12-02) ----------------------------------------------------------
	// (map_highwater: PD_CELL, LCELL, CELL_MOUTH; MapSpot 3152 the measure's numbers: args[0] tics from the twin's
	// hanging until the door is free, [1] until the bath is at rest, [2] BLUE in 142 with the leaves hanging x 100, [3]
	// tics from that hanging until the door is held)
	const PD_CELL = 47; const CELL_LAMPS = 57; const CELL_SPOT = 3152;
	const CELL_X1 = -896; const CELL_Y1 = -2368; const CELL_X2 = -704; const CELL_Y2 = -2080;
	const CELL_DOOR_X = -864; const CELL_DOOR_Y = -2064;          // the door sector's middle (the mouth at y -2048)
	// the walk in the copy (the bath's points) from its pit at the fourth pane to its door (PATHX, PATHY), and from its door
	// down into its pit to the cell's door's front
	static const double PITX[] = { -448, -300, -300, -480, -560, -640, -700, -800 };
	static const double PITY[] = { 600, 600, 450, 450, 450, 400, 200, 40 };
	Array<Actor> cellMob;
	int hangT, freeT, wq, swingN;
	double swingLo, swingHi, swingSum;
	double healthBefore;
	Actor keptImp;
	bool testing11, exiting11;
	bool InCell(Vector2 p) { return p.x > CELL_X1 && p.x < CELL_X2 && p.y > CELL_Y1 && p.y < CELL_Y2; }
	bool InCellDoor(Vector2 p) { let d = SectorOf(PD_CELL); return d && level.PointInSector(p) == d; }
	int CellNum(int i) { let s = Spot(CELL_SPOT); return s ? s.args[i] : -99999; }
	void FindTenants()
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && InCell(a.pos.xy)) cellMob.Push(a);
	}
	string Tenants()
	{
		string s = "";
		for (int i = 0; i < cellMob.Size(); i++)
		{
			let a = cellMob[i];
			if (!a) { s = s .. " gone"; continue; }
			s = s .. String.Format(" %s(%.0f,%.0f)%s%s%s", a.GetClassName(), a.pos.x, a.pos.y, a.health > 0 ? "" : " dead",
				a.target ? " awake" : (a.InStateSequence(a.CurState, a.SpawnState) ? " asleep" : " ?"), a.bSpriteFlip ? " flipped" : " NOT-flipped");
		}
		return s;
	}
	int Asleep()
	{
		int n = 0;
		for (int i = 0; i < cellMob.Size(); i++)
			if (cellMob[i] && cellMob[i].health > 0 && !cellMob[i].target && cellMob[i].InStateSequence(cellMob[i].CurState, cellMob[i].SpawnState)) n++;
		return n;
	}
	int Awake(Actor mo)
	{
		int n = 0;
		for (int i = 0; i < cellMob.Size(); i++) if (cellMob[i] && (cellMob[i].health <= 0 || cellMob[i].target)) n++;
		return n;
	}
	int Flipped()
	{
		int n = 0;
		for (int i = 0; i < cellMob.Size(); i++) if (cellMob[i] && cellMob[i].bSpriteFlip) n++;
		return n;
	}
	string CellDoor()
	{
		let pd = PD(PD_CELL);
		let l = SectorOf(CELL_LAMPS);
		return pd ? String.Format("open %d, held %d, opening %.1f, waited %d, refused %d; water at its sill %.1f / %.1f; lamp %d; bath %.2f, copy %.2f",
			pd.open, pd.held, Opening(PD_CELL), pd.shutWaits, pd.refused, pd.WaterAt(0), pd.WaterAt(1), l ? l.lightlevel : -1, W(TSB), W(TSBL)) : "no door";
	}
	bool LampRed() { let l = SectorOf(CELL_LAMPS); return l && l.lightlevel == 176; }
	// a walk (or a swim: up while under water) along points of the bath, in the copy: `down` 0 from its pit at the fourth
	// pane to its door (PATHX, PATHY), 1 from its door down into its pit to the cell's door's front (PITX, PITY)
	bool CopyWalk(Actor mo, string name, int down, int limit = 1400)
	{
		if (opT == 0) wq = 0;
		int n = down ? 8 : 6;
		if (wq < n)
		{
			Vector2 to = down ? Copy(PITX[wq], PITY[wq]) : Copy(PATHX[wq], PATHY[wq]);
			if (Toward(mo, to, WALKKEY, mo.waterlevel >= 2 ? BT_JUMP : 0, 12)) wq++;
		}
		if (wq < n && opT < limit) return false;
		Keys();
		Check(name, wq == n, String.Format("player %s after %.1f s, at point %d of %d; water %.1f; carrying %s", PStr(mo.pos), opT / 35., wq, n, W(TSB), Carrying()));
		return true;
	}
	// the copy's door (special 12) by its line at (the bath's) y 648 (the pit's side) or 664 (the passage's)
	bool CopysDoor(Actor mo, string name, double y, double facing)
	{
		mo.angle = facing;
		Line door = null;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.special == 12 && InCopy(l.v1.p) && l.v1.p.y == y + CY && l.v2.p.y == y + CY) door = l;
		}
		bool used = door && door.Activate(mo, 0, SPAC_Use);
		Check(name, used, door ? String.Format("(%.0f,%.0f)-(%.0f,%.0f)", door.v1.p.x, door.v1.p.y, door.v2.p.x, door.v2.p.y) : "no door");
		return true;
	}
	// a tenant kept for the doorway made to forget the player (NOTARGET keeps him from being seen again; lastenemy is the
	// one it goes back to once the tenant it fought is dead)
	void Calm(Actor a)
	{
		if (a.target || a.lastenemy) calmed++;
		a.target = null; a.lastenemy = null; a.LastHeard = null;
		if (!a.InStateSequence(a.CurState, a.SpawnState)) a.SetState(a.SpawnState);
	}
	int calmed;
	bool ToSecretNight(Actor mo)
	{
		if (!Toward(mo, (SN_RUNNER, SN_Y + 64)) && opT < 280) return false;
		Keys();
		return true;
	}

	void CellTest(Actor mo)
	{
		testing11 = true;
		lastPos = mo.pos;
		AjarDoor blue = Blue(), tealA = Leaf(0), tealB = Leaf(1);
		if (Op())
		{
			let pd = PD(PD_CELL);
			Check("threeSecrets", level.total_secrets == Secrets(), String.Format("%d", level.total_secrets));
			Sector cs = level.PointInSector(((CELL_X1 + CELL_X2) / 2, (CELL_Y1 + CELL_Y2) / 2));
			Check("cellIsTheThirdSecret", cs && (cs.flags & Sector.SECF_SECRET) && abs(cs.floorplane.ZatPoint(cs.centerspot) - SB_PIT) < 0.01
				&& InCellDoor((CELL_DOOR_X, CELL_DOOR_Y)),
				cs ? String.Format("floor %.1f, secret %d", cs.floorplane.ZatPoint(cs.centerspot), (cs.flags & Sector.SECF_SECRET) != 0) : "no sector");
			Check("cellShutAtLoad", pd && pd.IsShut() && !pd.held && pd.side[0] == B(TSBL) && !pd.side[1] && abs(pd.sill - SB_PIT) < 0.01 && !LampRed(), CellDoor());
			int kn = 0, rv = 0, im = 0;
			bool deaf = true;
			for (int i = 0; i < cellMob.Size(); i++)
			{
				if (cellMob[i] is "HellKnight") kn++;
				else if (cellMob[i] is "Revenant") rv++;
				else if (cellMob[i] is "DoomImp") im++;
				if (!cellMob[i].bAmbush || abs(Actor.DeltaAngle(cellMob[i].angle, 90)) > 0.5) deaf = false;
			}
			Check("tenantsOnSkill3", cellMob.Size() == 6 && kn == 2 && rv == 1 && im == 3, Tenants());
			Check("tenantsAsleepDeafFacingTheDoor", Asleep() == 6 && deaf, Tenants());
			Check("tenantsLeftHanded", Flipped() == 6, Tenants());
			int megas = 0, cells = 0, flippedFinds = 0;
			let it = ThinkerIterator.Create("Inventory");
			Inventory iv;
			while (iv = Inventory(it.Next()))
			{
				if (!InCell(iv.pos.xy) || iv.Owner) continue;
				if (iv is "Megasphere") megas++;
				else if (iv is "Cell") cells++;
				else continue;
				if (iv.bSpriteFlip) flippedFinds++;
			}
			Check("cellsFinds", megas == 1 && cells == 2 && flippedFinds == 3, String.Format("%d megaspheres, %d cell packs, %d flipped", megas, cells, flippedFinds));
			let cm = CellMarker();
			int hidden = 0;
			if (cm) for (int i = 0; i < level.lines.Size(); i++)
				if (cm.Inside(level.lines[i].v1.p) && cm.Inside(level.lines[i].v2.p) && level.lines[i].flags & Line.ML_DONTDRAW) hidden++;
			Check("cellOffTheMap", cm && cm.args[2] && !cm.revealed && !cm.flippedCount && hidden >= 4, String.Format("%d of its lines not drawn", hidden));
			Check("cellNumbers", Spot(CELL_SPOT) != null, String.Format("free %d tics, at rest %d tics after the twin's hanging; BLUE in 142 with the leaves %.2f; held again %d tics after",
				CellNum(0), CellNum(1), CellNum(2) / 100., CellNum(3)));
			// a noise at the shut door's front (the copy's dry pit) does not come into the cell: no line a sound passes
			mo.SetOrigin((CELL_DOOR_X, -2016, SB_PIT), false);
			mo.SoundAlert(mo);
			Check("noSoundIntoTheShutCell", cs && !cs.SoundTarget && mo.CurSector.SoundTarget == mo && Asleep() == 6, String.Format("the cell's sound target %s; the pit's %s",
				cs && cs.SoundTarget ? "" .. cs.SoundTarget.GetClassName() : "none", mo.CurSector.SoundTarget ? "" .. mo.CurSector.SoundTarget.GetClassName() : "none"));
			Next();
		}
		// 1. BLUE in 142: the bath at 0, the copy with it; the cell held (a probe: refused, its lamp red)
		if (Op() && PoseAt(mo, FRONT + 142)) Next();
		if (Op() && Hang(mo, "blueIn142", blue, 142)) Next();
		if (Op() && Rest("SB_blue142", TSB, Measured(E_SB142))) Next();
		if (Op() && UsePD(mo, "cellRefusesAt0", PD_CELL, false))
		{
			Check("cellHeldAt0", PD(PD_CELL).held && PD(PD_CELL).IsShut() && LampRed() && Asleep() == 6, CellDoor() .. ";" .. Tenants());
			Next();
		}
		// ... BLUE taken down: the water stays
		if (Op() && TakeDown(mo, "blueTakenDown", blue)) Next();
		if (Op() && Stand(mo, 105))
		{
			Check("waterStaysWithBlueDown", abs(W(TSB)) < 0.5 && abs(W(TSBL) - W(TSB)) < 1e-6, Levels());
			Next();
		}
		// 2. a leaf hung in 141 under the water: shut, alone
		if (Op() && PoseAt(mo, FRONT + 141)) Next();
		if (Op() && Hang(mo, "leafIn141UnderWater", tealA, 141))
		{
			Check("leafIn141Shut", tealA.Shut() && mo.waterlevel >= 2, String.Format("player %s waterlevel %d; %s", PStr(mo.pos), mo.waterlevel, Levels()));
			Next();
		}
		if (Op() && Stand(mo, 70))
		{
			Check("bathStaysWithTheLeafAlone", abs(W(TSB)) < 0.5, Levels());
			TakeDoor(mo, tealB);         // (its twin, from C's floor, by script)
			Check("twinInHand", h.carried == tealB, Carrying());
			Next();
		}
		// 3. with the twin, from 141's front up to the fourth pane and through it, into the copy
		if (Op())
		{
			if (!Toward(mo, (-780, 352), WALKKEY, BT_JUMP, 16) && opT < 700) return;
			Check("swumFrom141ToTheFourthPane", (mo.pos.xy - (-780, 352)).Length() < 24 && h.carried == tealB,
				String.Format("player %s after %.2f s (the measure's straight swim 1.20 s), carrying %s", PStr(mo.pos), opT / 35., Carrying()));
			// (squared up before the pane: coming in from the south-east the swim's way carries him on north, past the
			// opening's edge; a nudge of at most 24, his height kept)
			PoseF(mo, -780, 352, 180, mo.pos.z);
			Next();
		}
		if (Op() && Through(mo, "throughWithTheTwin", 180)) Next();
		if (Op())
		{
			let cm = CellMarker();
			let mk = Marker();
			Check("inTheCopyTheCellStillOffTheMap", InCopy(mo.pos.xy) && mk && mk.revealed && cm && !cm.revealed && Asleep() == 6,
				String.Format("player %s; copy's marker revealed %d, the cell's %d;%s", PStr(mo.pos), mk && mk.revealed, cm && cm.revealed, Tenants()));
			Next();
		}
		// ... across the copy's water and up onto its poolside, to its door, the passage, the secret night room
		if (Op() && CopyWalk(mo, "toTheCopysDoorSwum", 0)) Next();
		if (Op() && CopysDoor(mo, "copysDoorOpens", 648, 90)) Next();
		if (Op() && Stand(mo, 40)) Next();
		if (Op() && ToSecretNight(mo))
		{
			Check("secretOneOfThree", level.found_secrets == 1 && level.total_secrets == Secrets() && InSecretNight(mo.pos.xy) && h.carried == tealB,
				String.Format("%d of %d; %s carrying %s", level.found_secrets, level.total_secrets, PStr(mo.pos), Carrying()));
			Next();
		}
		// 4. the twin hung in the west secret frame: the bath and the copy run out down its grate
		if (Op() && PoseAt(mo, FRONT + SECRET_W)) Next();
		if (Op())
		{
			h.UseFrame(F(SECRET_W), mo);
			hangT = level.maptime;
			freeT = -1;
			Check("twinInASecretFrame", F(SECRET_W).door == tealB && !tealB.Shut() && tealB.args[0] == 141 && !h.carried,
				String.Format("%s; said \"%s\"", SecretBrass(), h.said));
			Next();
		}
		if (Op())
		{
			mo.vel.xy = (0, 0);
			if (freeT < 0 && !PD(PD_CELL).held) freeT = level.maptime - hangT;
			if (Rest("SB_theAnswer", TSB, SB_PIT))
			{
				Check("doorFreeInTheMeasuresTime", freeT >= 0 && abs(freeT - CellNum(0)) <= 4 && nearAt >= 0 && abs(nearAt + 1 - CellNum(1)) <= 4,
					String.Format("free %d tics after the hanging (the measure %d); within 1 of the floor after %d (the measure %d); %s",
					freeT, CellNum(0), nearAt + 1, CellNum(1), CellDoor()));
				Check("copyDryWithTheBath", !B(TSBL).Wet() && !B(TSB).Wet() && !LampRed(), CellDoor());
				Next();
			}
		}
		// 5. back: the passage, the copy's door (shut again by itself: USEd from the passage), its poolside and steps down
		// into its dry pit, to the cell's door
		if (Op())
		{
			if (!Toward(mo, (SN_RUNNER, 664 + CY + 24)) && opT < 280) return;
			Keys();
			Next();
		}
		if (Op() && CopysDoor(mo, "copysDoorFromThePassage", 664, 270)) Next();
		if (Op() && Stand(mo, 40)) Next();
		if (Op() && CopyWalk(mo, "downIntoTheCopysDryPit", 1)) Next();
		if (Op())
		{
			mo.angle = 270;
			Check("atTheCellsDoor", InCopy(mo.pos.xy) && abs(mo.pos.z - SB_PIT) < 1 && (mo.pos.xy - Copy(-800, 40)).Length() < 24 && Asleep() == 6 && !LampRed(),
				String.Format("player %s; %s;%s", PStr(mo.pos), CellDoor(), Tenants()));
			Next();
		}
		// USE: it opens; the cellMob wake, left-handed
		if (Op() && UsePD(mo, "cellOpensDry", PD_CELL, true)) Next();
		if (Op() && DoorState("cellOpen", PD_CELL, true))
		{
			Info("the door open:" .. Tenants());
			Next();
		}
		// into the cell (the tenants deaf: they wake by sight, as each sees him in the doorway or in the cell): the secret
		// (2 of 3), the cell on the map, the megasphere
		if (Op())
		{
			if (!Toward(mo, (-830, -2110), WALKKEY, 0, 12) && opT < 280) return;
			Next();
		}
		if (Op())
		{
			if (!Toward(mo, (-808, -2144), WALKKEY, 0, 8) && opT < 140) return;
			Keys();
			Next();
		}
		if (Op())
		{
			mo.vel.xy = (0, 0);
			if (Awake(mo) < cellMob.Size() && opT < 350) return;
			Check("tenantsAwake", Awake(mo) == cellMob.Size() && Flipped() == cellMob.Size(), String.Format("%d of %d awake (or dead: they fight each other) %.1f s after he came in;%s",
				Awake(mo), cellMob.Size(), opT / 35., Tenants()));
			// all but one put down (the rest of the test is not a fight); an imp kept for the doorway, or another
			for (int i = 0; i < cellMob.Size(); i++) if (cellMob[i] && cellMob[i].health > 0 && cellMob[i] is "DoomImp") keptImp = cellMob[i];
			for (int i = 0; !keptImp && i < cellMob.Size(); i++) if (cellMob[i] && cellMob[i].health > 0) keptImp = cellMob[i];
			for (int i = 0; i < cellMob.Size(); i++)
			{
				let a = cellMob[i];
				if (a && a.health > 0 && a != keptImp) a.DamageMobj(null, mo, a.health + 1000, 'None', DMG_FORCED);
			}
			mo.player.cheats |= CF_NOTARGET;
			if (keptImp) Calm(keptImp);
			// (and their shots still flying: a revenant's tracer comes round for seconds)
			let mi = ThinkerIterator.Create("Actor");
			Actor m;
			while (m = Actor(mi.Next())) if (m.bMissile) m.Destroy();
			Next();
		}
		// to the megasphere once more, now that nobody stands on it: a tenant that woke on the spot kept him 37 off it
		// and the find untaken (seen 2026-12-02, a hell knight at (-797, -2148)); the kept one is put out of the way
		if (Op())
		{
			if (keptImp) { keptImp.SetOrigin((-800, -2250, SB_PIT), false); keptImp.vel = (0, 0, 0); Calm(keptImp); }
			if (!Toward(mo, (-808, -2144), WALKKEY, 0, 8) && opT < 140) return;
			Keys();
			Next();
		}
		if (Op() && Stand(mo, 10))
		{
			let cm = CellMarker();
			int megas = 0;
			let it = ThinkerIterator.Create("Megasphere");
			Inventory a;
			while (a = Inventory(it.Next())) if (InCell(a.pos.xy) && !a.Owner) megas++;
			Check("inTheCellSecretTwoOfThree", InCell(mo.pos.xy) && level.found_secrets == 2 && level.total_secrets == Secrets(), String.Format("%s; %d of %d", PStr(mo.pos), level.found_secrets, level.total_secrets));
			Check("cellOnTheMapOnceEntered", cm && cm.revealed);
			Check("megasphereTaken", megas == 0 && mo.health >= 200 && mo.CountInv("BasicArmor") >= 200, String.Format("health %d, armour %d, megaspheres left %d", mo.health, mo.CountInv("BasicArmor"), megas));
			Next();
		}
		// to the doorway; BLUE in 142 again (by script), the leaves still hung: the water comes, the door is held and shuts
		// itself, but never on anyone: first the player stands in its doorway (not god), then the imp
		if (Op())
		{
			if (!Toward(mo, (CELL_DOOR_X, CELL_DOOR_Y), WALKKEY, 0, 6) && opT < 280) return;
			Keys();
			mo.vel.xy = (0, 0);
			mo.player.cheats &= ~CF_GODMODE;
			healthBefore = mo.health;
			TakeDoor(mo, blue);
			AjarFrame f = F(142);
			h.UseFrame(f, mo);
			hangT = level.maptime;
			Check("blueIn142WithTheLeaves", f.door == blue && InCellDoor(mo.pos.xy), String.Format("player %s; said \"%s\"", PStr(mo.pos), h.said));
			Next();
		}
		if (Op())
		{
			mo.vel.xy = (0, 0);
			if (keptImp) Calm(keptImp);
			if (opT < 140) return;
			let pd = PD(PD_CELL);
			Check("doorWaitsOnThePlayer", pd.held && pd.IsOpen() && pd.shutWaits > 0 && mo.health == healthBefore && InCellDoor(mo.pos.xy),
				String.Format("health %d (was %.0f) after 4 s, waterlevel %d; the kept %s calmed %d times; %s", mo.health, healthBefore, mo.waterlevel,
				keptImp ? "" .. keptImp.GetClassName() : "none", calmed, CellDoor()));
			mo.SetOrigin((CELL_DOOR_X, -2000, max(SB_PIT, W(TSB) - 40)), false);
			if (keptImp) { keptImp.SetOrigin((CELL_DOOR_X, CELL_DOOR_Y, SB_PIT), false); keptImp.vel = (0, 0, 0); healthBefore = keptImp.health; }
			Next();
		}
		if (Op())
		{
			if (keptImp) { keptImp.SetOrigin((CELL_DOOR_X, CELL_DOOR_Y, SB_PIT), false); keptImp.vel = (0, 0, 0); }
			if (opT < 70) return;
			let pd = PD(PD_CELL);
			Check("doorWaitsOnATenant", keptImp && pd.IsOpen() && keptImp.health == healthBefore, String.Format("imp %s health %d; %s",
				keptImp ? PStr(keptImp.pos) : "none", keptImp ? keptImp.health : -1, CellDoor()));
			if (keptImp) { keptImp.SetOrigin((-800, -2250, SB_PIT), false); keptImp.vel = (0, 0, 0); }
			Next();
		}
		if (Op() && DoorState("doorShutsOnceClear", PD_CELL, false, 140))
		{
			Check("nobodyHarmedNobodyShutIn", keptImp && keptImp.health == healthBefore && InCell(keptImp.pos.xy) && !InCell(mo.pos.xy) && mo.health > 0,
				String.Format("imp %s health %d; player %s health %d", keptImp ? PStr(keptImp.pos) : "none", keptImp ? keptImp.health : -1, PStr(mo.pos), mo.health));
			mo.player.cheats |= CF_GODMODE;
			Next();
		}
		// (the bath does not come to rest here: BLUE fills it over 142's sill and the leaves run it out, and it swings round
		// the measure's level; read over 5 s after 20)
		if (Op())
		{
			double w = W(TSB);
			if (opT == 0) { swingLo = 1e9; swingHi = -1e9; swingSum = 0; swingN = 0; }
			if (opT >= 700) { swingLo = min(swingLo, w); swingHi = max(swingHi, w); swingSum += w; swingN++; }
			if (opT < 875) return;
			double mean = swingSum / swingN, want = CellNum(2) / 100.;
			Check("SB_blueWithTheLeaves", abs(mean - want) < 1 && swingHi - swingLo < 2 && PD(PD_CELL).held,
				String.Format("the measure %.2f; here %.2f..%.2f over 5 s (mean %.2f), 20 s after BLUE's hanging; %s", want, swingLo, swingHi, mean, CellDoor()));
			Next();
		}
		if (Op() && UsePD(mo, "cellRefusesAtMinus96", PD_CELL, false))
		{
			Check("cellHeldAtMinus96", PD(PD_CELL).held && PD(PD_CELL).IsShut() && LampRed(), CellDoor());
			PoseF(mo, CX - (STEPS_FOOT + 24), 352 + CY, 0, W(TSB) - 20);
			Next();
		}
		// out by the copy's steps; the leaf taken from 141 (the bath to 0, BLUE in 142), swum through with it again, hung
		// in the east secret frame: the secret way out, as MODE=6 builds it
		if (Op() && OutByTheSteps(mo, "outByTheStepsAtMinus96", null)) Next();
		if (Op() && PoseAt(mo, FRONT + 141)) Next();
		if (Op())
		{
			TakeDoor(mo, tealA);
			Check("leafTakenFrom141", h.carried == tealA && !F(141).door, String.Format("carrying %s; %s", Carrying(), Levels()));
			Next();
		}
		if (Op() && Rest("SB_blue142Again", TSB, Measured(E_SB142))) Next();
		if (Op())
		{
			PoseF(mo, -760, 352, 180, -40);
			Next();
		}
		if (Op() && Through(mo, "throughAgainWithTheLeaf", 180)) Next();
		if (Op() && CopyWalk(mo, "toTheCopysDoorAgain", 0)) Next();
		if (Op() && CopysDoor(mo, "copysDoorOpensAgain", 648, 90)) Next();
		if (Op() && Stand(mo, 40)) Next();
		if (Op() && ToSecretNight(mo)) Next();
		if (Op() && PoseAt(mo, FRONT + SECRET_E)) Next();
		if (Op())
		{
			h.UseFrame(F(SECRET_E), mo);
			Check("secretWayOutBuiltAfterTheCell", h.secretOutBuilt && F(SECRET_E).door == tealA && F(SECRET_W).door == tealB && SecretMouthsExit() == 2,
				String.Format("%s; said \"%s\"", SecretBrass(), h.said));
			Next();
		}
		if (Op() && PoseAt(mo, FRONT + SECRET_W)) Next();
		if (Op())
		{
			exiting11 = true;
			Keys(WALKKEY);
			if (opT < 140) return;
			exiting11 = false;
			Check("levelExitedInTime", false, String.Format("still here: %s; %s", PStr(mo.pos), SecretBrass()));
			Next();
		}
	}

	// --- MODE=12: the race, a second answer to the cell (PLAN.md, "The race: a second answer, accepted") --------------
	// one of the measure's eleven, by script: the bath filled (BLUE in 142) and BLUE taken down; BLUE in 113, the twin in
	// 112 (C drains slowly into the reservoir while the bath runs into C), the leaf in 141 last; the swim through the
	// fourth pane before the bath is under -24; in the copy the door frees by itself; down to it, USE: open, the secret
	int raceHang, racedIn, raceFree;
	static const double RPX[] = { -640, -700, -800 };
	static const double RPY[] = { 352, 200, 40 };
	void RaceTest(Actor mo)
	{
		AjarDoor blue = Blue(), tealA = Leaf(0), tealB = Leaf(1);
		if (Op() && PoseAt(mo, FRONT + 142)) Next();
		if (Op() && Hang(mo, "blueIn142", blue, 142)) Next();
		if (Op() && Rest("SB_blue142", TSB, Measured(E_SB142))) Next();
		if (Op() && TakeDown(mo, "blueTakenDown", blue, true)) Next();
		if (Op() && PoseAt(mo, FRONT + 113) && Hang(mo, "blueIn113", blue, 113)) Next();
		if (Op() && PoseAt(mo, FRONT + 112) && Hang(mo, "twinIn112", tealB, 112))
		{
			Info("the race set: " .. Levels());
			Next();
		}
		if (Op() && PoseAt(mo, FRONT + 141) && Hang(mo, "leafIn141Last", tealA, 141))
		{
			raceHang = level.maptime;
			racedIn = raceFree = -1;
			Check("leafOnto112", !tealA.Shut() && tealA.args[0] == 112, String.Format("%s; %s", Levels(), CellDoor()));
			Next();
		}
		if (Op())
		{
			if (!Toward(mo, (-780, 352), WALKKEY, BT_JUMP, 16) && opT < 700) return;
			PoseF(mo, -780, 352, 180, mo.pos.z);
			Next();
		}
		if (Op() && Through(mo, "raceThroughThePane", 180, 1))
		{
			racedIn = level.maptime - raceHang;
			Check("raceInTheCopyBeforeTheDoorIsFree", InCopy(mo.pos.xy) && PD(PD_CELL).held, String.Format("through %.2f s after the leaf's hanging, the bath %.2f a tic after",
				racedIn / 35., W(TSB)));
			Next();
		}
		if (Op())
		{
			mo.vel.xy = (0, 0);
			if (PD(PD_CELL).held && opT < 2100) return;
			raceFree = level.maptime - raceHang;
			Check("raceDoorFreesByItself", !PD(PD_CELL).held, String.Format("free %.1f s after the leaf's hanging (the measure, from every basin at its highest: 37.4 s); %s; %s",
				raceFree / 35., Levels(), CellDoor()));
			wq = 0;
			Next();
		}
		if (Op())
		{
			if (wq < 3 && Toward(mo, Copy(RPX[wq], RPY[wq]), WALKKEY, mo.waterlevel >= 2 ? BT_JUMP : 0, 12)) wq++;
			if (wq < 3 && opT < 1400) return;
			Keys();
			Check("raceDownToTheCellsDoor", wq == 3 && InCopy(mo.pos.xy), String.Format("player %s; %s", PStr(mo.pos), Levels()));
			mo.angle = 270;
			Next();
		}
		if (Op() && UsePD(mo, "raceCellOpens", PD_CELL, true)) Next();
		if (Op() && DoorState("raceCellOpen", PD_CELL, true)) Next();
		if (Op())
		{
			if (!Toward(mo, (-808, -2144), WALKKEY, 0, 8) && opT < 280) return;
			Keys();
			Check("raceSecretWithoutTheNightRoom", InCell(mo.pos.xy) && level.found_secrets == 1 && level.total_secrets == Secrets(),
				String.Format("%s; %d of %d (the copy's passage not walked)", PStr(mo.pos), level.found_secrets, level.total_secrets));
			Next();
		}
	}

	// --- MODE=14 and 15: the changing room's back stair (2026-12-17) --------------------------------------------------
	// (map_highwater: CR_STAIR_DOOR (16, 384)-(112, 384), its sector to y 400, the gallery's tag GD_TAG; the foot x 16..112,
	// y 400..496 at 0; the first flight east to x 336 (16 .. 112); the landing x 336..448 at 128; the second flight west in
	// y 504..600 (144 .. 240); the top x 16..112, y 504..608 at 240, open onto cr1; the unbolt lines x 1184 (y 160..288)
	// and y 288 (x 1152..1216))
	const PD_P_TAG = 41;
	static const double LX[] = { -740, -560, -480, -300, -300, -48,   40, 420,   64, 64, 350, 392, 392, 64, 64,   1100, 1184,   1168, 1168 };
	static const double LY[] = { 450, 450, 450, 450, 160, 160,   160, 64,   330, 448, 448, 470, 552, 552, 650,   650, 640,   224, 340 };
	static const int LFROM[] = { 0, 6, 8, 15, 17, 19 };     // the legs: the bath to its door; the changing room to P's door;
	                                                         // the back stair to cr1; on to the pump corridor; the ledge north
	Sector BackDoor() { return level.PointInSector((64, 392)); }
	double BackOpening() { let s = BackDoor(); return s ? s.ceilingplane.ZatPoint(s.centerspot) - s.floorplane.ZatPoint(s.centerspot) : -1; }
	double GalleryOpening() { return Opening(GD_TAG); }        // (the first sector of the tag: the gallery's, made before)
	// the back stair's door is the second sector of the gallery's tag (made after the gallery's)
	bool BackDoorTagged()
	{
		let it = level.CreateSectorTagIterator(GD_TAG);
		int i, n = 0;
		bool mine = false;
		while ((i = it.Next()) >= 0) { n++; if (BackDoor() && i == BackDoor().Index()) mine = true; }
		return n == 2 && mine;
	}
	string Doors() { return String.Format("back stair's door %.1f (the gallery's tag %d), the gallery's %.1f; P %.2f, its door held %d", BackOpening(),
		BackDoorTagged(), GalleryOpening(), W(TP), PD(PD_P_TAG) ? PD(PD_P_TAG).held : -1); }
	// a real USE (the engine's own, as the key): what the player faces
	void RealUse(Actor mo)
	{
		mo.player.usedown = false;
		mo.player.cmd.buttons = BT_USE;
		PlayerPawn(mo).CheckUse();
		mo.player.cmd.buttons = 0;
	}
	bool Leg(Actor mo, string name, int n, int limit = 1050)
	{
		if (opT == 0) wq = LFROM[n];
		if (wq < LFROM[n + 1] && Toward(mo, (LX[wq], LY[wq]), WALKKEY, mo.waterlevel >= 2 ? BT_JUMP : 0, 12)) wq++;
		if (wq < LFROM[n + 1] && opT < limit) return false;
		Keys();
		mo.vel.xy = (0, 0);
		Check(name, wq == LFROM[n + 1], String.Format("player %s after %.1f s, at point %d of %d..%d; %s", PStr(mo.pos), opT / 35.,
			wq, LFROM[n], LFROM[n + 1], Doors()));
		return true;
	}
	// his case once: from the copy's pit (posed at the foot of its steps) to the pump corridor, P's door refusing
	void HisWay(Actor mo, string tag)
	{
		if (Op())
		{
			PoseF(mo, CX - (STEPS_FOOT + 24), 352 + CY, 0);
			Check("inTheCopysDryPit" .. tag, InCopy(mo.pos.xy) && abs(mo.pos.z - SB_PIT) < 1 && !h.carried && W(TSB) < -159.5, String.Format("%s; %s", PStr(mo.pos), Levels()));
			Next();
		}
		if (Op() && OutByTheSteps(mo, "outOfTheCopyByItsSteps" .. tag, null)) Next();
		if (Op() && Leg(mo, "outOfTheBathToItsDoor" .. tag, 0)) Next();
		if (Op())
		{
			mo.angle = 0;
			RealUse(mo);
			Next();
		}
		if (Op() && Stand(mo, 35)) Next();
		if (Op() && Leg(mo, "intoTheChangingRoomToPsDoor" .. tag, 1))
		{
			mo.angle = 0;
			Next();
		}
		if (Op() && UsePD(mo, "pDoorRefuses" .. tag, PD_P_TAG, false)) Next();
		if (Op() && Leg(mo, "upTheBackStair" .. tag, 2))
		{
			Check("inCr1" .. tag, mo.pos.y > 608 && abs(mo.pos.z - 240) < 1, PStr(mo.pos));
			Next();
		}
		if (Op() && Leg(mo, "onToThePumpCorridor" .. tag, 3))
		{
			Check("inThePumpCorridor" .. tag, mo.pos.x > 1152 && mo.pos.x < 1216 && mo.pos.y > 288 && mo.pos.y < 672 && abs(FloorAt(mo.pos.xy) - 216) < 1, String.Format("%s, the floor %.0f", PStr(mo.pos), FloorAt(mo.pos.xy)));
			Next();
		}
	}

	void BackStair(Actor mo)
	{
		AjarDoor blue = Blue(), tealB = Leaf(1);
		if (Op())
		{
			Sector d = BackDoor();
			Check("backDoorShutAtLoad", d && BackDoorTagged() && BackOpening() <= 0.01 && GalleryOpening() <= 0.01, Doors());
			PoseF(mo, 64, 360, 90);
			RealUse(mo);
			Next();
		}
		if (Op() && Stand(mo, 35))
		{
			Check("backDoorNoUseFromTheChangingRoom", BackOpening() <= 0.01 && GalleryOpening() <= 0.01, Doors());
			Next();
		}
		// the ledge door, and north from it: the new line draws both bolts
		if (Op() && PoseAt(mo, 2011))
		{
			UseLineOf(mo, LEDGE_TAG);
			Next();
		}
		if (Op() && DoorState("ledgeDoorOpens", LEDGE_TAG, true)) Next();
		if (Op())
		{
			PoseF(mo, 1150, 224, 0);
			Next();
		}
		if (Op() && Leg(mo, "northFromTheLedgeDoor", 4)) Next();
		if (Op())
		{
			mo.vel.xy = (0, 0);
			if ((BackOpening() < 56 || GalleryOpening() < 56) && opT < 175) return;
			Check("bothBoltsDrawnGoingNorth", BackOpening() >= 56 && GalleryOpening() >= 56 && mo.pos.x < 1184, String.Format("player %s; %s", PStr(mo.pos), Doors()));
			Next();
		}
		// his case: a leaf in a secret frame, BLUE in 101 (P at 96), the bath dry
		if (Op() && PoseAt(mo, FRONT + SECRET_W))
		{
			TakeDoor(mo, tealB);
			h.UseFrame(F(SECRET_W), mo);
			Check("leafInTheWestSecretFrame", F(SECRET_W).door == tealB && !h.carried, SecretBrass());
			Next();
		}
		if (Op() && PoseAt(mo, FRONT + 101) && Hang(mo, "blueIn101", blue, 101)) Next();
		if (Op() && Rest("P_blue101", TP, Measured(E_P101)))
		{
			Check("pDoorHeldAt96", PD(PD_P_TAG).held && PD(PD_P_TAG).IsShut(), Doors());
			Next();
		}
		HisWay(mo, "_101");
		// again with BLUE in 102 (P at 224)
		if (Op() && PoseAt(mo, FRONT + 101) && TakeDown(mo, "blueTakenFrom101", blue, true)) Next();
		if (Op() && PoseAt(mo, FRONT + 102) && Hang(mo, "blueIn102", blue, 102)) Next();
		if (Op() && Rest("P_blue102", TP, Measured(E_P102)))
		{
			Check("pDoorHeldAt224", PD(PD_P_TAG).held && PD(PD_P_TAG).IsShut(), Doors());
			Next();
		}
		HisWay(mo, "_102");
	}

	// MODE=15: views (tools/smoke_MAP20_15.cfg shoots at 40, 150, 185, 220, 255, 290) and the bolt side's USE
	void BackStairViews(Actor mo)
	{
		mo.vel = (0, 0, 0);
		if (tic == 20) PoseF(mo, 64, 250, 90);                    // the door shut, from the changing room
		if (tic == 45) { PoseF(mo, 64, 360, 90); RealUse(mo); }
		if (tic == 80) Check("backDoorNoUseFromTheChangingRoom", BackOpening() <= 0.01 && GalleryOpening() <= 0.01, Doors());
		if (tic == 85)
		{
			PoseF(mo, 64, 432, 270);                               // behind it, on the stair's foot: a USE opens it
			Check("onTheStairsFoot", abs(mo.pos.z) < 1 && level.PointInSector(mo.pos.xy) != BackDoor(), PStr(mo.pos));
			RealUse(mo);
		}
		if (tic == 120)
		{
			Check("useFromTheBoltSideOpensBoth", BackOpening() >= 56 && GalleryOpening() >= 56, Doors());
			PoseF(mo, 64, 250, 90);                                // the door open, from the changing room
		}
		if (tic == 160) PoseF(mo, 40, 448, 0);                     // the first flight from the foot
		if (tic == 195) PoseF(mo, 424, 552, 180, 128);             // the second flight from the landing
		if (tic == 230) PoseF(mo, 64, 760, 270);                   // the top from cr1
		if (tic == 265) PoseF(mo, 40, 552, 0);                     // down the second flight from the top
		if (tic == 300) Summary();
	}

	// --- MODE=16 and 17: out through P's door at the start, BLUE just hung (2026-12-17) --------------------------------
	static const double RX[] = { 600, 420, 300,   900, 512, 512, 420, 300 };
	static const double RY[] = { 64, 64, 64,   416, 416, 64, 64, 64 };
	int outAt, runFrom, runTo;
	void RunOut(Actor mo, int frame)
	{
		AjarDoor blue = Blue();
		let pd = PD(PD_P_TAG);
		// as in play: P's door opened from the changing room (it stays open while P is low), then to the frame
		if (Op())
		{
			PoseF(mo, 400, 64, 0);
			Next();
		}
		if (Op() && UsePD(mo, "pDoorOpensAtTheStart", PD_P_TAG, true)) Next();
		if (Op())
		{
			if (pd.Top() < AjarPressureDoor.UP && opT < 105) return;
			Check("pDoorOpenAtTheStart", pd.Top() >= AjarPressureDoor.UP, String.Format("top %.1f", pd.Top()));
			Next();
		}
		if (Op() && PoseAt(mo, FRONT + frame))
		{
			Hang(mo, "blueIn" .. frame, blue, frame);
			if (frame == 101) PoseF(mo, 704, 24, 180);
			runFrom = frame == 101 ? 0 : 3;
			runTo = frame == 101 ? 3 : 8;
			wq = runFrom;
			outAt = -1;
			Next();
		}
		if (Op())
		{
			if (wq < runTo && Toward(mo, (RX[wq], RY[wq]), RUNKEY, mo.waterlevel >= 2 ? BT_JUMP : 0, 16)) wq++;
			if (outAt < 0 && mo.pos.x < 440) outAt = opT;
			if (opT % 35 == 0) Info(String.Format("runOut%d t+%.0fs: player %s waterlevel %d; P %.1f; its door open %d shut %d held %d, water at the sill %.1f / %.1f",
				frame, opT / 35., PStr(mo.pos), mo.waterlevel, W(TP), pd.open, pd.IsShut(), pd.held, pd.WaterAt(0), pd.WaterAt(1)));
			if (wq < runTo && opT < 1400) return;
			Keys();
			mo.vel.xy = (0, 0);
			Info(String.Format("runOut%d: the run %s after %.1f s; out of P %s; player %s",
				frame, wq == runTo ? "ended" : "did not end", opT / 35., outAt < 0 ? "never" : String.Format("after %.1f s", outAt / 35.), PStr(mo.pos)));
			Next();
		}
		if (Op() && Rest("P_blue" .. frame .. "_afterTheRun", TP, Measured(frame == 101 ? E_P101 : E_P102)))
		{
			bool inCr = mo.pos.x < 440 && mo.pos.y > 0 && mo.pos.y < 384;
			Info(String.Format("runOut%d RESULT: %s; P %.1f, its door open %d shut %d held %d; BLUE %s; carrying %s; back stair's door %.1f",
				frame, inCr ? "OUT: in the changing room, BLUE in P, the door held (shut in, before the bolt)" : "not out: still in P",
				W(TP), pd.open, pd.IsShut(), pd.held, blue.frame ? String.Format("in frame %d", blue.frame.args[0]) : "not hung", Carrying(), BackOpening()));
			Check("doorShutsBeforeHim" .. frame, !inCr && outAt < 0 && pd.IsShut() && pd.held && mo.health > 0, PStr(mo.pos));
			Check("backStairStillBolted" .. frame, BackOpening() < 1 && GalleryOpening() < 1 && !pd.relieved, Doors());
			Next();
		}
		// in the changing room all the same: the bolt drawn for him, once the door is shut and held
		if (Op()) { PoseF(mo, 300, 64, 0); Next(); }
		if (Op())
		{
			if (BackOpening() < 56 && opT < 105) return;
			Check("boltDrawnForHim" .. frame, BackOpening() >= 56 && GalleryOpening() >= 56 && pd.relieved && pd.IsShut(), Doors());
			Next();
		}
	}

	// --- MODE=8: the way out built with the Pair, by script --------------------------------------------------
	int stopT, raceT;
	bool raceIn;
	// the run with the leaf from 107 at the sluice: west along L under water, up its stair, across the lower yard
	static const double RACEX[] = { 4640, 4560, 4560, 5150, 5300 };
	static const double RACEY[] = { 1960, 1900, 1836, 1312, 1312 };
	// in the night room or in one of its frames' recesses (not gone through one)
	bool InNightRoomOrFrame(Actor mo) { return mo.pos.x > 6080 && mo.pos.x < 6336 && mo.pos.y > 1120 && mo.pos.y < 1504; }
	void PairWay(Actor mo)
	{
		AjarDoor blue = Blue(), green = Green(), tealA = Leaf(0), tealB = Leaf(1);
		let wr = wh.weirs[0];
		// the circle: L full, a leaf in 107, its twin in 108; the wheel turns, the sluice opens
		if (Op()) { Set(TL, -4); Next(); }
		if (Op()) { Free(TL); Next(); }
		if (Op() && Hang(mo, "leafIn107", tealA, 107)) Next();
		if (Op() && Hang(mo, "leafIn108", tealB, 108)) Next();
		if (Op())
		{
			if (!wr.turning && opT < 700) return;
			Check("circleTurnsTheWheel", wr.turning, String.Format("after %.1f s; %s", opT / 35., Levels()));
			Next();
		}
		if (Op() && DoorState("sluiceOpensWithTheCircle", SLUICE, true, 140)) Next();
		// the bolt not drawn: a leaf taken, the wheel stops and the sluice shuts
		if (Op() && TakeDown(mo, "leafOutOf108_boltNotDrawn", tealB, true)) Next();
		if (Op())
		{
			if (opT == 0) stopT = -1;
			if (stopT < 0 && !wr.turning) stopT = opT;
			if (Opening(SLUICE) > 0.01 && opT < 700) return;
			Check("sluiceShutsWithoutTheBolt", Opening(SLUICE) <= 0.01 && !Bolt().drawn,
				String.Format("the wheel stopped %.1f s after the take, the sluice shut after %.1f s (the measure: under the player's height after 6.4 s)", stopT / 35., opT / 35.));
			Next();
		}
		// the circle again; then a run with the leaf from 107 at the sluice, the bolt not drawn
		if (Op() && Hang(mo, "leafIn108_again", tealB, 108)) Next();
		if (Op())
		{
			if (!wr.turning && opT < 700) return;
			Check("circleTurnsTheWheelAgain", wr.turning, String.Format("after %.1f s; %s", opT / 35., Levels()));
			Next();
		}
		if (Op() && DoorState("sluiceOpenAgain", SLUICE, true, 140)) Next();
		if (Op() && PoseAt(mo, FRONT + 107)) Next();
		if (Op())
		{
			TakeDoor(mo, tealA);
			wp = 0;
			raceT = -1;
			stopT = -1;
			Next();
		}
		if (Op())
		{
			if (wp < 5 && Toward(mo, (RACEX[wp], RACEY[wp]), RUNKEY, mo.waterlevel >= 2 ? BT_JUMP : 0, 24)) wp++;
			if (stopT < 0 && !wr.turning) stopT = opT;
			if (raceT < 0 && mo.pos.x > 5216) raceT = opT;
			if (wp < 5 && opT < 420) return;
			Keys();
			mo.vel.xy = (0, 0);
			raceIn = mo.pos.x > 5216;
			Info(String.Format("the run with the leaf from 107: %s; at the sluice after %.1f s (the measure: 3.2 s), the wheel stopped after %.1f s; at point %d of 5; the sluice's opening now %.1f; carrying %s; player %s",
				raceIn ? "came past the sluice" : "did not come past", raceT / 35., stopT / 35., wp, Opening(SLUICE), Carrying(), PStr(mo.pos)));
			Next();
		}
		// in with the leaf and the sluice shut behind him: the bolt is there, inside, and lets him out
		if (Op())
		{
			if (raceIn && Opening(SLUICE) > 0.01 && opT < 420) return;
			if (raceIn) Check("racerBetweenTheGates", Opening(SLUICE) <= 0.01 && Opening(GATE_TAG) <= 0.01 && h.carried == tealA && mo.pos.x > 5216 && mo.pos.x < GATE_X,
				String.Format("opening %.1f, the inner gate's %.1f, carrying %s, player %s", Opening(SLUICE), Opening(GATE_TAG), Carrying(), PStr(mo.pos)));
			PoseAt(mo, BOLT_SPOT);
			bool used = DrawBolt(mo);
			Check("boltDrawnFromInside", used && Bolt().drawn, String.Format("said \"%s\"", h.said));
			Next();
		}
		if (Op() && DoorState("boltOpensTheSluice", SLUICE, true, 140)) Next();
		if (Op() && DoorState("boltRaisesTheInnerGate", GATE_TAG, true, 140)) Next();
		// with the bolt drawn and a leaf out of the circle, the sluice stays open
		if (Op())
		{
			if (opT < 420) return;
			Check("bothGatesStayOpenWithTheBolt", Opening(SLUICE) >= 56 && Opening(GATE_TAG) >= 56 && !wr.turning && !tealA.frame,
				String.Format("opening %.1f, the inner gate's %.1f, 12 s on, the wheel %s; %s", Opening(SLUICE), Opening(GATE_TAG), wr.turning ? "turning" : "still", Levels()));
			Next();
		}
		// the plain brass frames take any door. BLUE in the south one opens onto the reservoir, which runs into the
		// grate while it hangs: the night room stays dry, the reservoir as it was, no way out, no company
		if (Op())
		{
			TakeDoor(mo, blue);
			PoseAt(mo, FRONT + BRASS_S);
			h.UseFrame(F(BRASS_S), mo);
			Check("blueHangsInTheSouthFrame", F(BRASS_S).door == blue && !h.carried && h.said == "The BLUE door opens where it always opens."
				&& !h.wayOutBuilt && MouthsExit() == 0 && !h.PairLeafIn(BRASS_S), String.Format("%s; said \"%s\"", Brass(), h.said));
			Next();
		}
		if (Op() && Stand(mo, 105)) Next();
		if (Op())
		{
			Check("blueRunsTheReservoirIntoTheGrate", !B(TN).Wet() && abs(W(TR) - 288) < 0.01 && LinkFlow(BRASS_S) > 32
				&& !h.wayOutBuilt, String.Format("the grates %.1f (dry %d), R %.1f, the flow %.0f a tic (water.zs Running sounds it over 32)", W(TN), !B(TN).Wet(), W(TR),
				LinkFlow(BRASS_S)));
			PoseAt(mo, FRONT + BRASS_N);
			Next();
		}
		if (Op())
		{
			Keys(WALKKEY);
			if (opT < 70) return;
			Keys();
			Check("emptyFrameEndsNothingWithBlueInTheOther", InNightRoomOrFrame(mo) && !h.wayOutBuilt, String.Format("player %s", PStr(mo.pos)));
			Next();
		}
		if (Op() && TakeDown(mo, "blueComesDownAgain", blue)) Next();
		// GREEN in the north one: onto the outfall, nothing runs
		if (Op())
		{
			TakeDoor(mo, green);
			PoseAt(mo, FRONT + BRASS_N);
			h.UseFrame(F(BRASS_N), mo);
			Check("greenHangsInTheNorthFrame", F(BRASS_N).door == green && !h.carried && h.said == "The GREEN door opens where it always opens."
				&& !h.wayOutBuilt && MouthsExit() == 0 && !h.PairLeafIn(BRASS_N), String.Format("%s; said \"%s\"", Brass(), h.said));
			Next();
		}
		if (Op() && Stand(mo, 70)) Next();
		if (Op())
		{
			Check("greenRunsNothing", !B(TN).Wet() && LinkFlow(BRASS_N) <= 0 && !h.wayOutBuilt, String.Format("the grates %.1f, the flow %.0f", W(TN), LinkFlow(BRASS_N)));
			Next();
		}
		if (Op() && TakeDown(mo, "greenComesDownAgain", green)) Next();
		// one leaf in a brass frame, its twin in 108: it opens onto 108 (the Pair's rule); walked into, U; nothing ends
		if (Op())
		{
			TakeDoor(mo, tealA);
			PoseAt(mo, FRONT + BRASS_S);
			h.UseFrame(F(BRASS_S), mo);
			Check("oneLeafOpensOntoItsTwin", F(BRASS_S).door == tealA && tealA.args[0] == 108 && !h.wayOutBuilt && MouthsExit() == 0, Brass());
			Check("companyDueForALeaf", h.PairLeafIn(BRASS_S) && h.PairLeafIn(BRASS_N), Brass());
			Next();
		}
		// with BLUE in the other frame: no way out
		if (Op())
		{
			TakeDoor(mo, blue);
			PoseAt(mo, FRONT + BRASS_N);
			h.UseFrame(F(BRASS_N), mo);
			Check("aLeafAndBlueNoWayOut", F(BRASS_N).door == blue && F(BRASS_S).door == tealA && tealA.args[0] == 108 && !h.wayOutBuilt && MouthsExit() == 0, Brass());
			Next();
		}
		if (Op() && TakeDown(mo, "blueOutOfTheNorthFrame", blue)) Next();
		// U, joined to the grate by the leaf, runs out down to 108's sill
		if (Op())
		{
			if (W(TU) > 128.5 && opT < 350) return;
			Check("uRunsOutDownTheGrate", W(TU) <= 128.5 && !B(TN).Wet(), String.Format("after %.1f s; %s; the grates dry %d", opT / 35., Levels(), !B(TN).Wet()));
			Next();
		}
		if (Op() && PoseAt(mo, FRONT + BRASS_S)) Next();
		if (Op())
		{
			Keys(WALKKEY);
			bool inU = mo.pos.x > 4416 && mo.pos.x < 4832 && mo.pos.y > 2144 && mo.pos.y < 2240;
			if (!inU && opT < 140) return;
			Keys();
			Check("throughTheLeafIntoU", inU && !h.wayOutBuilt, String.Format("player %s after %d tics", PStr(mo.pos), opT));
			Next();
		}
		// its twin taken down: shut, a wall; walked into, nothing ends; nor at the empty frame
		if (Op() && TakeDown(mo, "twinOutOf108", tealB, true)) Next();
		if (Op())
		{
			Check("leafAloneIsShut", tealA.Shut() && !tealA.args[0], Brass());
			PoseAt(mo, FRONT + BRASS_S);
			Next();
		}
		if (Op())
		{
			Keys(WALKKEY);
			if (opT < 70) return;
			Keys();
			Check("shutLeafEndsNothing", InNightRoomOrFrame(mo) && !h.wayOutBuilt && MouthsExit() == 0, String.Format("player %s", PStr(mo.pos)));
			PoseAt(mo, FRONT + BRASS_N);
			Next();
		}
		if (Op())
		{
			Keys(WALKKEY);
			if (opT < 70) return;
			Keys();
			Check("emptyFrameEndsNothing", InNightRoomOrFrame(mo) && !h.wayOutBuilt, String.Format("player %s", PStr(mo.pos)));
			Next();
		}
		// a leaf comes down again from a brass frame while its twin hangs elsewhere (in 108)
		if (Op() && Hang(mo, "twinIn108", tealB, 108)) Next();
		if (Op())
		{
			Check("leafOpenAgainOntoItsTwin", tealA.args[0] == 108, Brass());
			PoseAt(mo, FRONT + BRASS_S);
			h.UseFrame(F(BRASS_S), mo);
			Check("leafComesDownAgain", h.carried == tealA && !F(BRASS_S).door && !h.wayOutBuilt && tealB.Shut(), String.Format("%s; said \"%s\"", Brass(), h.said));
			Next();
		}
		// both: this leaf into the north frame (onto 108 again), its twin out of 108 into the south one: the way out
		if (Op())
		{
			PoseAt(mo, FRONT + BRASS_N);
			h.UseFrame(F(BRASS_N), mo);
			Check("leafInTheNorthFrame", F(BRASS_N).door == tealA && tealA.args[0] == 108 && !h.wayOutBuilt, Brass());
			Next();
		}
		if (Op() && TakeDown(mo, "twinOutOf108Again", tealB, true)) Next();
		if (Op())
		{
			PoseAt(mo, FRONT + BRASS_S);
			h.UseFrame(F(BRASS_S), mo);
			Check("bothHungTheWayOut", h.wayOutBuilt && MouthsExit() == 2 && tealA.nailer == tealA && tealB.nailer == tealB
				&& tealA.args[0] == BRASS_S && tealB.args[0] == BRASS_N, String.Format("%s; said \"%s\"", Brass(), h.said));
			Next();
		}
		// (2026-12-02: they no longer stay, and GREEN is a swap now) the south leaf comes down and goes up again; GREEN
		// swapped for it and back
		if (Op())
		{
			PairComesDown(mo, "pairWayOut", BRASS_S, false);
			PairSwapped(mo, "pairWayOut", BRASS_S, green, false);
			Next();
		}
		// Vadim's case (2026-12-02): with the plain way out built, both leaves come down again, one at a time, and are
		// carried to the secret night room (posed there: the way through the bath is MODE=6's), where they build the
		// secret way out; out by it
		if (Op())
		{
			h.UseFrame(F(BRASS_S), mo);
			Check("vadim_firstLeafDownTheWayOutShut", h.carried == tealB && !F(BRASS_S).door && !tealB.nailer && !tealB.home
				&& UnBuilt(false, tealA, F(BRASS_N))
				&& h.said == "You unhinge a leaf of the TEAL pair.\nThe way out is shut again.", String.Format("%s; said \"%s\"", BrassOf(false), h.said));
			Next();
		}
		if (Op())
		{
			PoseAt(mo, FRONT + SECRET_E);
			h.UseFrame(F(SECRET_E), mo);
			Check("vadim_firstLeafInTheSecretRoom", F(SECRET_E).door == tealB && !h.carried && tealB.args[0] == BRASS_N && tealA.args[0] == SECRET_E
				&& !h.secretOutBuilt && SecretMouthsExit() == 0 && !h.wayOutBuilt && MouthsExit() == 0, String.Format("%s; %s; said \"%s\"", SecretBrass(), Brass(), h.said));
			Next();
		}
		if (Op())
		{
			PoseAt(mo, FRONT + BRASS_N);
			h.UseFrame(F(BRASS_N), mo);
			Check("vadim_secondLeafDown", h.carried == tealA && !F(BRASS_N).door && !tealA.nailer && !tealA.home && tealB.Shut() && !tealB.nailer
				&& !h.wayOutBuilt && h.HomeMouths() == plainAtLoad && h.said == "You unhinge a leaf of the TEAL pair.", String.Format("%s; said \"%s\"", BrassOf(false), h.said));
			Next();
		}
		if (Op())
		{
			PoseAt(mo, FRONT + SECRET_W);
			h.UseFrame(F(SECRET_W), mo);
			Check("vadim_secretWayOutBuilt", h.secretOutBuilt && SecretMouthsExit() == 2 && F(SECRET_W).door == tealA && F(SECRET_E).door == tealB
				&& tealA.home && tealB.home && tealA.args[0] == SECRET_E && tealB.args[0] == SECRET_W && !h.wayOutBuilt && h.HomeMouths() == plainAtLoad
				&& h.said.IndexOf("secret way out") >= 0, String.Format("%s; said \"%s\"", BrassOf(true), h.said));
			Next();
		}
		if (Op() && PoseAt(mo, FRONT + SECRET_W)) Next();
		if (Op())     // on into the west frame's mouth: the level ends by Exit_Secret (WorldUnloaded)
		{
			exiting8 = true;
			lastPos = mo.pos;
			Keys(WALKKEY);
			if (opT < 140) return;
			exiting8 = false;
			Check("vadim_levelExitedInTime", false, String.Format("still here: %s; %s", PStr(mo.pos), SecretBrass()));
			Next();
		}
	}
	bool exiting8;

	// --- MODE=9: the coal dock, the float and the stream (2026-12-02) ------------------------------------------
	AjarLighter dockFloat;
	AjarLighter Lighter()
	{
		if (!dockFloat) { let it = ThinkerIterator.Create("AjarLighter"); dockFloat = AjarLighter(it.Next()); }
		return dockFloat;
	}
	double DockNum(int i) { let s = Spot(DOCK_SPOT); return s ? s.args[i] : -9999; }
	string FloatStr()
	{
		let f = Lighter();
		if (!f) return "no float";
		return String.Format("the float at %.1f (z %.2f, deck %.2f, %s, stream %.2f, held back %d tics, ridden %d); Q %.2f",
			f.pos.x, f.pos.z, f.Deck(), f.afloat ? "afloat" : "aground", f.stream, f.blocked, f.riders, W(TQ));
	}
	string Who(Actor mo) { return String.Format("player %s", PStr(mo.pos)); }
	int t0, hp0;
	double x0, peakZ;
	// walks (keys held, the engine's movement) to (x, y), and stops there; checked false if not there by `limit`
	bool Go(Actor mo, string name, double x, double y, int limit = 210, int key = WALKKEY)
	{
		if (Toward(mo, (x, y), key, 0, 8)) { Keys(); mo.vel.xy = (0, 0); return true; }
		if (opT < limit) return false;
		Keys();
		Check(name, false, String.Format("not at (%.0f, %.0f) after %d tics: %s; %s", x, y, opT, Who(mo), FloatStr()));
		return true;
	}
	// waits for the float to come to x (or `limit`), then checks the time since t0 against the measure's
	bool Crossing(string name, double x, int want, int limit = 35 * 40)
	{
		let f = Lighter();
		if (abs(f.pos.x - x) > 0.01 && opT < limit) return false;
		int took = tic - t0;
		Check(name, abs(f.pos.x - x) < 0.01 && abs(took - want) <= max(18, want / 20),
			String.Format("%d tics (%.1f s), the measure %d (%.1f s); the stop %.0f short of the end wall; %s", took, took / 35.,
			want, want / 35., x < 2944 ? f.pos.x - f.radius - 2432 : 3456 - f.pos.x - f.radius, FloatStr()));
		return true;
	}
	bool Settled(Actor mo, string name, double z, int wait = 12)
	{
		if (opT < wait) return false;
		Check(name, abs(mo.pos.z - z) < 0.5, String.Format("%s, wanted z %.2f; %s", Who(mo), z, FloatStr()));
		return true;
	}

	void Dock(Actor mo)
	{
		AjarDoor blue = Blue(), green = Green();
		let f = Lighter();
		if (!f) { if (Op()) { Check("dockFloat", false, "no float"); Next(); } return; }
		if (Op())
		{
			let q = B(TQ);
			Check("floatAgroundAtLoad", abs(f.pos.x - DOCK_HI) < 0.01 && abs(f.pos.y - DOCK_Y) < 0.01 && abs(f.pos.z + 32) < 0.01
				&& abs(f.Deck() - 12) < 0.01 && !f.afloat && q && !q.Wet() && f.basin == q, FloatStr());
			Check("noBuoyInQ", !BuoyOf(TQ) && wh.buoys.Size() == 9, String.Format("%d buoys (six and the filter house's three)", wh.buoys.Size()));
			let al = SectorOf(ALCOVE_TAG);
			double alz = al ? al.floorplane.ZatPoint(al.centerspot) : -1;
			Check("alcoveSecret", al && (al.flags & Sector.SECF_SECRET) != 0 && abs(alz - ALCOVE_Z) < 0.01 && level.total_secrets == Secrets(),
				String.Format("floor %.1f, secret %d, %d secrets in the level", alz, al ? (al.flags & Sector.SECF_SECRET) != 0 : -1, level.total_secrets));
			let s1 = Spot(FRONT + 151), s2 = Spot(FRONT + 152);
			Check("dockFrames", F(151) && F(152) && s1 && s2 && abs(FloorAt(s1.pos.xy) + 32) < 0.01 && abs(FloorAt(s2.pos.xy) + 32) < 0.01
				&& B(TQ) == wh.BasinAt(s1.pos.xy) && B(TQ) == wh.BasinAt(s2.pos.xy), "");
			Check("dockNumbers", Spot(DOCK_SPOT) != null, String.Format("stream %.2f, BLUE alone %.2f, west %d tics, east %d tics, GREEN's drain moves %.2f",
				DockNum(0) / 100., DockNum(1) / 100., DockNum(2), DockNum(3), DockNum(4) / 100.));
			Next();
		}
		// BLUE alone: Q at its brim, the float still (its deck 28)
		if (Op() && PoseAt(mo, FRONT + 151)) Next();
		if (Op() && Hang(mo, "blueIn151", blue, 151)) Next();
		if (Op() && Rest("Q_blueAlone", TQ, DockNum(1) / 100., 1400, 0.1)) Next();
		if (Op())
		{
			Check("floatStillWithBlueAlone", abs(f.pos.x - DOCK_HI) < 0.01 && f.afloat && abs(f.Deck() - 28) < 0.1, FloatStr());
			Next();
		}
		if (Op() && Go(mo, "outByTheEastNotch", 3424, 1500)) Next();
		if (Op() && Go(mo, "outByTheEastNotch", 3424, 1440)) Next();
		if (Op() && Settled(mo, "onTheQuayFromTheEastNotch", 0)) Next();
		// the three ways not into the alcove, and not onto the float at the brim
		if (Op()) { PoseF(mo, DOCK_HI, 1490, 90); Next(); }
		if (Op())
		{
			Keys(WALKKEY);
			if (opT < 70) return;
			Keys();
			Check("noOntoTheFloatAtTheBrim", mo.pos.z < 1 && mo.pos.y < 1536, Who(mo) .. "; " .. FloatStr());
			Next();
		}
		// from the water beside the float at the brim (the pocket at 151), walking into its end with jump held: the
		// engine lifts a player who walks into a two-sided wall in shallow water ("water climb"), but not at an actor
		if (Op() && PoseAt(mo, FRONT + 151)) { mo.angle = 180; peakZ = mo.pos.z; Next(); }
		if (Op())
		{
			Keys(WALKKEY, BT_JUMP);
			peakZ = max(peakZ, mo.pos.z);
			if (opT < 105) return;
			Keys();
			Check("noOntoTheFloatFromTheWater", mo.pos.z < 0 && mo.pos.x > f.pos.x + f.radius, String.Format("%s, the highest %.1f; %s", Who(mo), peakZ, FloatStr()));
			Next();
		}
		if (Op() && Go(mo, "outByTheEastNotch", 3424, 1500)) Next();
		if (Op() && Go(mo, "outByTheEastNotch", 3424, 1440)) Next();
		// wading under the alcove at the brim, into its mouth (a two-sided wall: the water climb lifts him a little)
		if (Op()) { PoseF(mo, DOCK_LO, DOCK_Y, 90); peakZ = mo.pos.z; Next(); }
		if (Op())
		{
			Keys(WALKKEY, BT_JUMP);
			peakZ = max(peakZ, mo.pos.z);
			if (opT < 105) return;
			Keys();
			Check("noWadingIntoTheAlcove", mo.pos.y < 1632 && peakZ + 24 < ALCOVE_Z,
				String.Format("%s, the highest his feet came %.1f (the water %.1f; he steps 24), waterlevel %d", Who(mo), peakZ, W(TQ), mo.waterlevel));
			Next();
		}
		if (Op() && Go(mo, "outByTheWestNotch", 2464, DOCK_Y)) Next();
		if (Op() && Go(mo, "outByTheWestNotch", 2464, 1500)) Next();
		if (Op() && Go(mo, "outByTheWestNotch", 2464, 1440)) Next();
		if (Op() && Settled(mo, "onTheQuayFromTheWestNotch", 0)) Next();
		if (Op()) { PoseF(mo, DOCK_LO, 1424, 90); Next(); }
		if (Op())
		{
			Keys(RUNKEY);
			if (opT == 0) peakZ = mo.pos.z;
			peakZ = max(peakZ, mo.pos.z);
			if (opT < 70) return;
			Keys();
			Check("noRunIntoTheAlcove", mo.pos.y < 1632 && peakZ + 24 < ALCOVE_Z, String.Format("%s, the highest his feet came %.1f", Who(mo), peakZ));
			Next();
		}
		if (Op() && Go(mo, "outByTheWestNotch", 2464, DOCK_Y)) Next();
		if (Op() && Go(mo, "outByTheWestNotch", 2464, 1500)) Next();
		if (Op() && Go(mo, "outByTheWestNotch", 2464, 1440)) Next();
		// a run with strafe (forward 0x32, side 0x28: 38.66 degrees right of facing), from further east, across the
		// quay at the alcove's mouth
		if (Op()) { PoseF(mo, 2856, 1424, 140.9 + 38.66); Next(); }
		if (Op())
		{
			Keys(RUNKEY);
			side = 0x2800;
			if (opT == 0) peakZ = mo.pos.z;
			peakZ = max(peakZ, mo.pos.z);
			if (opT < 70) return;
			Keys();
			Check("noRunStrafeIntoTheAlcove", mo.pos.y < 1632 && peakZ + 24 < ALCOVE_Z, String.Format("%s, the highest his feet came %.1f", Who(mo), peakZ));
			Next();
		}
		if (Op() && Go(mo, "outByTheWestNotch", 2464, DOCK_Y)) Next();
		if (Op() && Go(mo, "outByTheWestNotch", 2464, 1500)) Next();
		if (Op() && Go(mo, "outByTheWestNotch", 2464, 1440)) Next();
		// the stream west: GREEN in 152
		if (Op() && Hang(mo, "greenIn152", green, 152)) { t0 = tic; Next(); }
		if (Op() && Crossing("streamWest_crossing", DOCK_LO, DockNum(2))) Next();
		if (Op() && Rest("Q_streamHeld", TQ, DockNum(0) / 100., 1400, 0.1)) Next();
		if (Op())
		{
			Check("streamWest_deck", abs(f.pos.x - DOCK_LO) < 0.01 && f.afloat && abs(f.Deck() - (DockNum(0) / 100. + 36)) < 0.1, FloatStr());
			Next();
		}
		// from the quay onto the deck and into the alcove
		if (Op() && Go(mo, "toTheQuayByTheAlcove", DOCK_LO, 1480)) Next();
		if (Op() && Go(mo, "ontoTheDeck", DOCK_LO, DOCK_Y, 140)) Next();
		if (Op() && Settled(mo, "onTheDeck", f.Deck())) Next();
		if (Op() && Go(mo, "intoTheAlcove", DOCK_LO, 1700, 140)) Next();
		if (Op())
		{
			if (opT < 12) return;
			Check("inTheAlcove", abs(mo.pos.z - ALCOVE_Z) < 0.5 && mo.pos.y > 1632 && level.found_secrets == 1 && level.total_secrets == Secrets(),
				String.Format("%s; secrets %d of %d", Who(mo), level.found_secrets, level.total_secrets));
			Next();
		}
		if (Op() && Go(mo, "backOntoTheDeck", DOCK_LO, DOCK_Y, 140)) Next();
		if (Op() && Go(mo, "backOntoTheQuay", DOCK_LO, 1460, 140)) Next();
		if (Op() && Settled(mo, "backOnTheQuay", 0)) Next();
		// the float aground under the alcove (BLUE out: GREEN alone drains Q), and in by it
		if (Op() && TakeDown(mo, "blueOutOf151", blue)) Next();
		if (Op())
		{
			if ((f.afloat || B(TQ).Wet()) && opT < 700) return;
			Check("groundedUnderTheAlcove", !f.afloat && abs(f.pos.x - DOCK_LO) < 0.01 && abs(f.Deck() - 12) < 0.01, FloatStr());
			Next();
		}
		if (Op() && Go(mo, "ontoTheGroundedFloat", DOCK_LO, DOCK_Y, 140)) Next();
		if (Op() && Settled(mo, "onTheGroundedFloat", 12)) Next();
		if (Op() && Go(mo, "intoTheAlcoveFromTheGroundedFloat", DOCK_LO, 1700, 140)) Next();
		if (Op() && Settled(mo, "inTheAlcoveFromTheGroundedFloat", ALCOVE_Z)) Next();
		if (Op() && Go(mo, "backOntoTheDeck", DOCK_LO, DOCK_Y, 140)) Next();
		if (Op() && Go(mo, "backOntoTheQuay", DOCK_LO, 1460, 140)) Next();
		// down the west notch to 152, the float before it: GREEN taken down and carried up
		if (Op() && Go(mo, "toTheWestNotch", 2464, 1460)) Next();
		if (Op() && Go(mo, "downTheWestNotch", 2464, 1520)) Next();
		if (Op() && Go(mo, "to152", 2466, DOCK_Y)) Next();
		if (Op())
		{
			if (opT < 12) return;
			let s = Spot(FRONT + 152);
			Check("at152OnFoot", s && (mo.pos.xy - s.pos.xy).Length() < 16 && abs(mo.pos.z + 32) < 0.5 && abs(f.pos.x - DOCK_LO) < 0.01,
				Who(mo) .. "; " .. FloatStr());
			Next();
		}
		if (Op() && TakeDown(mo, "greenOutOf152", green, true)) Next();
		if (Op() && Go(mo, "upTheWestNotch", 2464, 1500)) Next();
		if (Op() && Go(mo, "upTheWestNotch", 2464, 1440)) Next();
		if (Op())
		{
			if (opT < 12) return;
			Check("upWithGreen", abs(mo.pos.z) < 0.5 && h.carried == green, Who(mo) .. "; carrying " .. Carrying());
			if (h.carried) h.BeltPutBack(h.carried);
			Next();
		}
		// the stream turned round: BLUE in 152, GREEN in 151
		if (Op() && Hang(mo, "blueIn152", blue, 152)) Next();
		if (Op() && Rest("Q_blueAlone152", TQ, DockNum(1) / 100., 1400, 0.1)) Next();
		if (Op())
		{
			Check("floatStillWithBlueAlone152", abs(f.pos.x - DOCK_LO) < 0.01 && f.afloat && abs(f.Deck() - 28) < 0.1, FloatStr());
			Next();
		}
		if (Op() && Hang(mo, "greenIn151", green, 151)) { t0 = tic; Next(); }
		if (Op() && Crossing("streamEast_crossing", DOCK_HI, DockNum(3))) Next();
		// the ride from the east end: onto the deck there, the stream turned west again, ridden to the alcove
		if (Op() && Go(mo, "alongTheQuay", DOCK_HI, 1460, 420)) Next();
		if (Op() && Go(mo, "ontoTheDeckEast", DOCK_HI, DOCK_Y, 140)) Next();
		if (Op() && Settled(mo, "onTheDeckEast", f.Deck())) Next();
		if (Op() && Hang(mo, "rideBlueIn151", blue, 151)) Next();
		if (Op() && Hang(mo, "rideGreenIn152", green, 152)) { x0 = mo.pos.x; t0 = tic; Next(); }
		if (Op())
		{
			if (abs(f.pos.x - DOCK_LO) > 0.01 && opT < 35 * 40) return;
			Check("rideWest", abs(f.pos.x - DOCK_LO) < 0.01 && abs(mo.pos.x - f.pos.x) < 24 && abs(mo.pos.y - f.pos.y) < 24 && abs(mo.pos.z - f.Deck()) < 0.5
				&& x0 - mo.pos.x > 780, String.Format("rode %.1f in %.1f s; %s; %s", x0 - mo.pos.x, (tic - t0) / 35., Who(mo), FloatStr()));
			Next();
		}
		if (Op() && Go(mo, "intoTheAlcoveAfterTheRide", DOCK_LO, 1700, 140)) Next();
		if (Op() && Settled(mo, "inTheAlcoveAfterTheRide", ALCOVE_Z)) Next();
		if (Op() && Go(mo, "backOntoTheDeck", DOCK_LO, DOCK_Y, 140)) Next();
		if (Op() && Go(mo, "backOntoTheQuay", DOCK_LO, 1460, 140)) Next();
		// a player in the float's way, standing in the cut (not god now): it waits short of him, he is not hurt
		if (Op())
		{
			PoseF(mo, 3000, DOCK_Y, 180);
			mo.player.cheats &= ~CF_GODMODE;
			hp0 = mo.health;
			Next();
		}
		if (Op() && Hang(mo, "wayBlueIn152", blue, 152)) Next();
		if (Op() && Hang(mo, "wayGreenIn151", green, 151)) { x0 = f.pos.x; Next(); }
		if (Op())
		{
			if (!(f.blocked > 70) && opT < 35 * 25) return;
			Check("aPlayerInTheWayStopsIt", f.pos.x > x0 + 100 && f.pos.x + f.radius <= mo.pos.x - mo.radius + 0.5 && mo.health == hp0
				&& abs(mo.pos.x - 3000) < 2 && abs(mo.pos.y - DOCK_Y) < 2, String.Format("health %d (was %d); %s; %s", mo.health, hp0, Who(mo), FloatStr()));
			mo.player.cheats |= CF_GODMODE;
			Next();
		}
		if (Op() && Go(mo, "outOfTheWay", 3424, DOCK_Y, 280)) Next();
		if (Op() && Go(mo, "upTheEastNotch", 3424, 1500)) Next();
		if (Op() && Go(mo, "upTheEastNotch", 3424, 1440)) Next();
		if (Op())
		{
			if (abs(f.pos.x - DOCK_HI) > 0.01 && opT < 35 * 20) return;
			Check("onOnceTheWayIsClear", abs(f.pos.x - DOCK_HI) < 0.01 && abs(mo.pos.z) < 0.5, Who(mo) .. "; " .. FloatStr());
			Next();
		}
		// GREEN alone, from Q at its brim with the float at the east end: it moves a little west and grounds
		if (Op() && TakeDown(mo, "greenOutOf151", green)) Next();
		if (Op() && Rest("Q_blueAlone152again", TQ, DockNum(1) / 100., 1400, 0.1)) Next();
		if (Op() && TakeDown(mo, "blueOutOf152", blue)) Next();
		if (Op() && Hang(mo, "greenAloneIn152", green, 152)) { x0 = f.pos.x; Next(); }
		if (Op())
		{
			if ((f.afloat || B(TQ).Wet() || opT < 35) && opT < 700) return;
			double moved = x0 - f.pos.x;
			Check("greenAloneGrounds", abs(moved - DockNum(4) / 100.) < 2 && !f.afloat && abs(f.pos.z + 32) < 0.01 && abs(f.Deck() - 12) < 0.01,
				String.Format("moved %.2f west, the measure %.2f; %s", moved, DockNum(4) / 100., FloatStr()));
			Next();
		}
	}

	// --- MODE=7: the pane wall seen (tools/smoke_MAP20_7.cfg shoots at 78 + 80 n; tools/highwater_compare.py)
	// views 0..8: three places on the poolside (straight on from the east, from the north walk, from the south
	// end) x the bath dry, at -64, at 0, the player hidden; 9..11: the three at 0 with the player drawn;
	// 12..16: the player before each pane in turn (in line with it), at 0; 17: along the wall, the copy's door in
	// the fourth pane; 18: from the north walk with BLUE hung in 142; 19..21: the notch (P at 48 at its
	// pressure door, K at 48 at its door, C at -64 at E2 and the cells); 22: from the copy, back at the opening;
	// 23..31: views 0..8 again. From view 9 on (but the notch's) the water's surface is a still flat
	// (AJLBFLOR, the lab's floor with an F in its corner) in both baths, since the engine animates FWATER1 by
	// the clock and no two runs catch it at the same frame: what differs is then the opening's alone. The
	// camera is put from st 20 on, the water set at st 1.
	void Still(bool on)
	{
		TextureID t = TexMan.CheckForTexture(on ? "AJLBFLOR" : "FWATER1", TexMan.Type_Any);
		for (int i = 0; i < wh.basins.Size(); i++)
		{
			let b = wh.basins[i];
			if (b.Tag() == TSB || b.Tag() == TSBL) b.ctl.SetTexture(Sector.ceiling, t);
		}
	}
	void PoseV(Actor mo, int st, double x, double y, double ang, double pitch = 0, double z = -1e9)
	{
		if (st >= 20) { PoseF(mo, x, y, ang, z); mo.pitch = pitch; }
	}
	static const double VX[] = { -200, -560, -300 };
	static const double VY[] = { 300, 600, 40 };
	static const double VA[] = { 180, 218, 150 };
	void PaneViews(Actor mo)
	{
		int i = (tic - 3) / 80, st = (tic - 3) % 80;
		if (st == 0) Console.Printf("AJARTEST view=%d t=%d", i, tic);
		if (st == 79) Info(String.Format("view %d: player %s facing %.1f hidden %d; %s copy %.1f", i, PStr(mo.pos), mo.angle, mo.bInvisible, Levels(), W(TSBL)));
		int j = i >= 23 ? i - 23 : i;
		if (st == 1)
		{
			mo.bInvisible = i < 9 || i == 17 || i == 18 || i >= 23;
			Still(i >= 9 && i != 19 && i != 20 && i != 21);
			if (j < 9) Set(TSB, j % 3 == 0 ? -160 : j % 3 == 1 ? -64 : 0);
			else if (i < 19) Set(TSB, 0);
			if (i == 18) HangQuiet(mo, Blue(), 142);
			if (i == 19) { Set(TP, 48); TakeDoor(mo, Blue()); if (h.carried) h.BeltPutBack(h.carried); }    // BLUE back out of 142
			if (i == 20) Set(TK, 48);
			if (i == 21) Set(TC, -64);
			if (i == 22) Set(TSB, 0);
		}
		if (i >= 23) { int c = j / 3; PoseV(mo, st, VX[c], VY[c], VA[c], 8); }
		else if (i < 12) { int c = i < 9 ? i / 3 : i - 9; PoseV(mo, st, VX[c], VY[c], VA[c], 8); }
		else if (i < 17) PoseV(mo, st, -330, 64 + 96 * (i - 12), 180, 0);
		else if (i == 17) PoseV(mo, st, -700, 220, 143, 0, 0);
		else if (i == 18) PoseV(mo, st, VX[1], VY[1], VA[1], 8);
		else if (i == 19) PoseV(mo, st, 640, 64, 180, 20, 70);
		else if (i == 20) PoseV(mo, st, 4000, 2010, 270, 20, 80);
		else if (i == 21) PoseV(mo, st, 3040, 220, 270, 20, -40);
		else if (i == 22) PoseV(mo, st, CX + 700, 352 + CY, 0, 0, 0);
	}

	// --- MODE=10: the lodgers, and water in a frame (2026-12-02) ---------------------------------------------------
	// (PLAN.md, "MAP20 "High Water": the second version, as decided", 2.) Played with the level's three lodgers (every
	// other monster cleared), their own state machine running: the cooling hall's as found (112 and 113 deep under
	// water: it knocks only at 111); the dock's knocking at 151 with BLUE in 152 when Q comes (it stays in, the line);
	// out of 152 with BLUE in 151 when Q comes (shut out, it fights on: 24 of water is not over its head); the lock's
	// kept in by a leaf hung while it knocks (as ever); out on the shelf at 96 (8 deep) when BLUE goes to 133 (K 184:
	// shut out, and it drowns). All the way, each lodger keeps to its own frames and never knocks at, comes out of or
	// goes into a frame with a door or water in it.
	Array<AjarLodger> lodgers;
	Array<int> lgKnocks, lgOut, lgIn, lgBad, lgDrowned, lgWas;  // per lodger: counts; lgWas bit 1 inside, 2 knocking
	Array<AjarFrame> lgLast;
	Array<String> lgUsed;       // the frames each used, in order ("k111 o111 i111": knocked, came out, went in)
	int lgSaysAt, lgShuts0, lgOut0, lgIn0;
	int lgX;                    // the lock's frame the second leaf is hung in while it knocks
	static const int LG_FRAMES[] = { 111, 112, 113, 151, 152, 131, 133, 135 };

	AjarLodger Lodger(int first)
	{
		for (int i = 0; i < lodgers.Size(); i++) if (lodgers[i] && lodgers[i].args[1] == first) return lodgers[i];
		return null;
	}
	int LIdx(int first)
	{
		for (int i = 0; i < lodgers.Size(); i++) if (lodgers[i] && lodgers[i].args[1] == first) return i;
		return -1;
	}
	bool LKnocking(AjarLodger l) { return l && l.health > 0 && l.inside && l.hole && l.InStateSequence(l.CurState, l.FindState("Knock")); }
	string LStr(AjarLodger l)
	{
		if (!l) return "no lodger";
		return String.Format("the lodger (frames %d %d %d) at %s, %s%s, hole %d, health %d, waterlevel %d, under %d tics, awake %d, wait %d, steps %d, hurtAt %d, water skips %d, shut by water %d",
			l.args[1], l.args[2], l.args[3], PStr(l.pos), l.health <= 0 ? "dead" : l.inside ? "inside" : "out", LKnocking(l) ? " knocking" : "",
			l.hole ? l.hole.args[0] : 0, l.health, l.waterlevel, wh.UnderFor(l), l.awake, l.wait, l.steps, l.hurtAt, l.waterSkips, l.waterShuts);
	}
	// each of its frames from where the player is: how far its front, and whether he sees it (as A_LodgerWait asks)
	AjarLure seer;
	string Seen(AjarLodger l, Actor mo)
	{
		if (!seer) seer = AjarLure(Actor.Spawn("AjarLure", mo.pos));
		string s = "seen from " .. PStr(mo.pos) .. ":";
		for (int i = 1; i <= 4; i++)
		{
			let f = l.args[i] ? F(l.args[i]) : null;
			if (!f) continue;
			Vector2 at = l.FrontOf(f);
			seer.SetOrigin((at, f.pos.z), false);
			s.AppendFormat(" %d %.0f away%s", l.args[i], (at - mo.pos.xy).Length(), mo.CheckSight(seer) ? " seen" : " not seen");
		}
		return s;
	}
	string FrameState()
	{
		string s = "";
		for (int i = 0; i < 8; i++)
		{
			let f = F(LG_FRAMES[i]);
			if (!f) continue;
			s.AppendFormat("%s%d %s", i ? ", " : "", LG_FRAMES[i], f.door ? "door" : AjarLodger.Flooded(f) ? "water" : "empty");
		}
		return s;
	}

	// every tic: what each lodger knocks at, comes out of and goes into; each must be one of its own frames, with no
	// door in it and no water standing in it at that moment
	void LodgerWatch()
	{
		for (int i = 0; i < lodgers.Size(); i++)
		{
			let l = lodgers[i];
			if (!l || l.health <= 0) continue;
			bool knock = LKnocking(l);
			bool wasIn = (lgWas[i] & 1) != 0, wasKnock = (lgWas[i] & 2) != 0;
			AjarFrame f = null;
			string what = "";
			if (knock && !wasKnock) { f = l.hole; what = "k"; lgKnocks[i]++; }
			else if (!l.inside && wasIn) { f = l.hole; what = "o"; lgOut[i]++; }
			else if (l.inside && !wasIn) { f = lgLast[i]; what = "i"; lgIn[i]++; }
			if (what != "")
			{
				int n = f ? f.args[0] : 0;
				lgUsed[i] = lgUsed[i] .. String.Format("%s%s%d@%d", lgUsed[i] == "" ? "" : " ", what, n, tic);
				if (!f || !l.Lets(f) || f.door || AjarLodger.Flooded(f))
				{
					lgBad[i]++;
					Info(String.Format("BAD: %s at frame %d (%s): %s", what, n, f ? (f.door ? "a door in it" : AjarLodger.Flooded(f) ? "water in it" : l.Lets(f) ? "?" : "not its own") : "none", LStr(l)));
				}
			}
			if (l.hole && !l.Lets(l.hole)) { lgBad[i]++; Info(String.Format("BAD: hole %d not its own: %s", l.hole.args[0], LStr(l))); }
			lgWas[i] = (l.inside ? 1 : 0) | (knock ? 2 : 0);
			lgLast[i] = l.hole;
		}
	}

	override void WorldThingDamaged(WorldEvent e)
	{
		if (!Testing() || !(e.Thing is "AjarLodger")) return;
		int i = lodgers.Find(AjarLodger(e.Thing));
		if (i < lodgers.Size() && e.DamageType == 'Drowning') lgDrowned[i]++;
		Info(String.Format("a lodger hurt: %d (%s), %s", e.Damage, e.DamageType, LStr(AjarLodger(e.Thing))));
	}

	bool WaitKnock(string name, AjarLodger l, int limit)
	{
		if (LKnocking(l)) return true;
		if (opT < limit) return false;
		Check(name, false, String.Format("no knock after %d tics: %s; %s", opT, LStr(l), FrameState()));
		return true;
	}

	void LodgerTest(Actor mo)
	{
		AjarDoor blue = Blue();
		let lc = Lodger(111), lq = Lodger(151), lk = Lodger(131);
		int ic = LIdx(111), iq = LIdx(151), ik = LIdx(131);
		if (Op())
		{
			Check("threeLodgers", lc && lq && lk && lodgers.Size() == 3 && lc.args[2] == 112 && lc.args[3] == 113 && !lc.args[4]
				&& lq.args[2] == 152 && !lq.args[3] && lk.args[2] == 133 && lk.args[3] == 135 && !lk.args[4],
				String.Format("%d lodgers; C %s; Q %s; K %s", lodgers.Size(), LStr(lc), LStr(lq), LStr(lk)));
			if (!lc || !lq || !lk) { pc = 999; return; }
			Check("allInsideAndAsleepAtLoad", lc.inside && lq.inside && lk.inside && !lc.awake && !lq.awake && !lk.awake
				&& lc.bInvisible && !lc.bShootable, FrameState());
			// the cooling hall as found: on the walkway, 111 179 away, 112 775 and 113 664 down in the hall
			PoseF(mo, 2800, 700, 0);
			Next();
		}
		// 1. the cooling hall as found: C at 96, 112 96 and 113 224 under water; it knocks at 111 only, comes out
		if (Op() && WaitKnock("C_knocks", lc, 600)) Next();
		if (Op())
		{
			Check("C_asFound", abs(W(TC) - 96) < 0.5 && AjarLodger.Flooded(F(112)) && AjarLodger.Flooded(F(113)) && !AjarLodger.Flooded(F(111)),
				String.Format("C %.2f; %s", W(TC), FrameState()));
			Check("C_knocksAt111NotAtTheFloodedOnes", lc.hole == F(111) && lc.awake,
				String.Format("%s; 112 and 113 skipped for their water %d times (in sight and in reach); %s", LStr(lc), lc.waterSkips, Seen(lc, mo)));
			Next();
		}
		if (Op())
		{
			if (lc.inside && opT < 105) return;
			Check("C_comesOutOf111", !lc.inside && lc.hole == F(111), LStr(lc));
			Next();
		}
		// (its hunt over, back into 111, the nearest it can walk to: checked at the end, since its hunt lasts while it
		// strikes the player)
		if (Op())
		{
			Check("C_noLineYet", h.lodgerWaterSays == 0 && h.lodgerWaterShuts == 0,
				String.Format("said %d, shut by water %d", h.lodgerWaterSays, h.lodgerWaterShuts));
			// 2. the dock: BLUE in 152, Q held dry; on the quay over the cut, 151's front 326 away. BLUE is hung before the
			// player is posed there (the lodger wakes as he comes within its reach, and may choose a frame in that tic)
			Set(TQ, -32);
			Next();
		}
		if (Op() && Hang(mo, "Q_blueIn152", blue, 152))
		{
			Check("Q_asleepUntilBlueHangs", !lq.awake, LStr(lq));
			PoseF(mo, 3100, 1520, 0);
			Next();
		}
		if (Op() && WaitKnock("Q_knocks", lq, 500)) Next();
		if (Op())
		{
			Check("Q_knocksAt151", lq.hole == F(151) && !B(TQ).Wet(), String.Format("%s; Q %.2f; %s", LStr(lq), W(TQ), FrameState()));
			Free(TQ);               // the water comes through BLUE while it knocks
			h.said = "";
			lgOut0 = lgOut[iq];
			Next();
		}
		if (Op())
		{
			if (LKnocking(lq) && opT < 60) return;
			Check("Q_floodedWhileItKnocks_itStaysIn", lq.inside && lgOut[iq] == lgOut0 && AjarLodger.Flooded(F(151)) && W(TQ) >= -16.0,
				String.Format("Q %.2f after %d tics (16 over 151's sill at -16); %s; %s", W(TQ), opT, LStr(lq), FrameState()));
			Check("Q_theLineSaid", h.said == AjarHandler.LODGER_WATER && h.lodgerWaterSays == 1 && lq.waterShuts == 1 && h.lodgerWaterShuts == 1,
				String.Format("said \"%s\" (%d times), shut by water %d", h.said, h.lodgerWaterSays, h.lodgerWaterShuts));
			lgSaysAt = tic;
			Next();
		}
		// BLUE alone shuts both: a door in 152, water in 151; it stays in
		if (Op())
		{
			if (opT < 280) { if (!lq.inside) { Check("Q_blueAloneShutsBoth", false, LStr(lq)); Next(); } return; }
			Check("Q_blueAloneShutsBoth", lq.inside && lgOut[iq] == lgOut0 && abs(W(TQ) + 8) < 0.5,
				String.Format("Q %.2f; %s; %s", W(TQ), LStr(lq), FrameState()));
			Next();
		}
		// 3. out of 152 into the dry cut, then BLUE in 151 brings Q: 152 under 24 of water, a door in 151: shut out,
		// and 24 of water is not over its head: it fights on
		if (Op() && TakeDown(mo, "Q_blueOutOf152", blue)) { Set(TQ, -32); Next(); }
		// the player on the float's deck at the east stop (aground in the dry cut, afloat at -8): out of the lodger's
		// reach, so that it hunts (steps) instead of striking, and comes to want back in
		if (Op() && Hang(mo, "Q_blueIn151", blue, 151)) { PoseF(mo, DOCK_HI + 20, DOCK_Y, 180, Lighter().Deck()); lgOut0 = lgOut[iq]; Next(); }
		if (Op())
		{
			if (lgOut[iq] == lgOut0 && opT < 500) return;
			Check("Q_comesOutOf152", !lq.inside && lq.hole == F(152) && lgOut[iq] == lgOut0 + 1, String.Format("%s; %s", LStr(lq), FrameState()));
			Free(TQ);
			lgIn0 = lgIn[iq];
			lgShuts0 = lq.waterShuts;
			Next();
		}
		if (Op())
		{
			if (lq.hurtAt != -1000 && lq.health > 0 && opT < 600) return;
			Check("Q_shutOutByWaterAndADoor", lq.health > 0 && !lq.inside && lq.hurtAt == -1000 && lq.waterShuts > lgShuts0 && AjarLodger.Flooded(F(152)) && F(151).door == blue,
				String.Format("after %d tics: %s; Q %.2f; shut by water %d (were %d); %s; %s", opT, LStr(lq), W(TQ), h.lodgerWaterShuts, lgShuts0, FrameState(), FloatStr()));
			Next();
		}
		if (Op())
		{
			if (opT < 140) return;
			Check("Q_fightsOnNotDrowned", lq.health > 0 && !lq.inside && lq.waterlevel < 3 && lgDrowned[iq] == 0 && lgIn[iq] == lgIn0,
				String.Format("%s; Q %.2f", LStr(lq), W(TQ)));
			Check("Q_theLineNotSaidAgain", h.lodgerWaterSays == 1 && lq.waterShuts > lgShuts0,
				String.Format("said %d times; water shut it out %d times since it came out (each time it wanted back in)", h.lodgerWaterSays, lq.waterShuts - lgShuts0));
			Next();
		}
		// 4. the lock, dry: a leaf in 135; it knocks at 131 or 133, and the other leaf hung there while it knocks
		// keeps it in (a door plugs as before: nothing said)
		if (Op() && Hang(mo, "K_leafIn135", Leaf(0), 135)) { PoseF(mo, 4060, 1960, 90); Next(); }
		if (Op() && WaitKnock("K_knocks", lk, 500)) Next();
		if (Op())
		{
			lgX = lk.hole ? lk.hole.args[0] : 0;
			Check("K_knocksAtAnEmptyOne", (lgX == 131 || lgX == 133) && !B(TK).Wet(), String.Format("%s; %s; %s", LStr(lk), FrameState(), Seen(lk, mo)));
			lgShuts0 = lk.waterShuts;
			lgOut0 = lgOut[ik];
			Next();
		}
		if (Op() && Hang(mo, "K_leafHungWhereItKnocks", Leaf(1), lgX ? lgX : 131)) Next();
		if (Op())
		{
			if (opT < 105) return;
			Check("K_aDoorKeepsItIn", lk.inside && lgOut[ik] == lgOut0 && lk.waterShuts == lgShuts0, String.Format("%s; %s", LStr(lk), FrameState()));
			Next();
		}
		// 5. the lock's sequence: the second leaf down, BLUE in 131, K at 96 (the player outside, the lock's door shut)
		if (Op() && TakeDown(mo, "K_leafDown", Leaf(1))) { PoseF(mo, 4000, 1700, 90); Next(); }
		if (Op() && Hang(mo, "K_blueIn131", blue, 131)) Next();
		if (Op() && Rest("K_blue131", TK, Measured(E_K131))) Next();
		// the player swims up to the shelf (in K's water, 108 from 133's front): 133 is 8 deep, its one moment
		if (Op()) { PoseF(mo, 4080, 2176, 0, 60); lgOut0 = lgOut[ik]; Next(); }
		if (Op())
		{
			if (lgOut[ik] == lgOut0 && opT < 700) return;
			lgIn0 = lgIn[ik];
			Check("K_outOnTheShelfAt96", !lk.inside && lk.hole == F(133) && !AjarLodger.Flooded(F(133)) && AjarLodger.Flooded(F(135)),
				String.Format("%s; K %.2f; %s; %s", LStr(lk), W(TK), FrameState(), Seen(lk, mo)));
			Next();
		}
		// BLUE to 133: K to 184 over the shelf: 131 empty but flooded, 133 BLUE, 135 the leaf: shut out, it drowns
		if (Op() && Hang(mo, "K_blueIn133", blue, 133)) Next();
		if (Op())
		{
			if (lk.health > 0 && opT < 1050) return;
			let at = wh.BasinAt(lk.pos.xy);
			Info(String.Format("the lock's lodger drowned in basin %d (%s)", at ? at.Tag() : 0, at == B(TK) ? (lk.pos.z > 80 ? "the lock, on the shelf" : "the lock")
				: at == B(TR) ? "the reservoir: it walked through BLUE hung in 133" : "elsewhere"));
			Check("K_shutOutAndDrowned", lk.health <= 0 && lgDrowned[ik] > 0 && lgOut[ik] == lgOut0 + 1 && lgIn[ik] == lgIn0 && AjarLodger.Flooded(F(131)),
				String.Format("after %d tics: %s; drowning hits %d; K %.2f; %s", opT, LStr(lk), lgDrowned[ik], W(TK), FrameState()));
			Next();
		}
		// all the way: each kept to its own frames, never at a frame with a door or water in it; the line said once
		if (Op())
		{
			for (int i = 0; i < lodgers.Size(); i++)
			{
				let l = lodgers[i];
				if (!l) continue;
				Check(String.Format("keepsToItsFrames_%d", l.args[1]), lgBad[i] == 0,
					String.Format("knocked %d, came out %d, went in %d: %s", lgKnocks[i], lgOut[i], lgIn[i], lgUsed[i]));
			}
			Check("C_backInto111", lgUsed[ic].IndexOf("i111") >= 0 && lgKnocks[ic] >= 1, String.Format("used: %s; %s", lgUsed[ic], LStr(lc)));
			Check("theLineSaidOnce", h.lodgerWaterSays == 1 && h.lodgerWaterSaid,
				String.Format("said %d times (first at t=%d); water shut a lodger out %d times", h.lodgerWaterSays, lgSaysAt, h.lodgerWaterShuts));
			Next();
		}
	}

	// === MODE 13: the cistern (the classic package's MAP20 only: tools/map_parts.py level20; PLAN.md, "MAP20: the cistern,
	// as built"), alive since 2026-12-11 (map_parts, "the wings alive"): GREEN leans on the walk at the pool's edge, the
	// level's monsters live there (deaf), GREEN first taken springs an ambush there, supplies lie by the foot of the stair,
	// the nook is a counted secret (id's megasphere on 122), the doorway is open to monsters. MAP=MAP20 MODE=13 with
	// build/ajar-classic.pk3 loaded (tools/smoke.sh does when it is there; tools/smoke_MAP20_13.cfg quits once it is
	// through; a screenshot at each of the script's shots, by the level's time, each named in the log: "AJARTEST info
	// t=.. shot n at maptime ..: ..."). At load (CisternAtLoad): GREEN at its place on the walk and nowhere else, the residents by kind
	// for the skill, deaf, free to move, none on the stair or by the doorway or the mouth; the ambush's spots on GREEN in
	// the wing; the supplies, the megasphere on 122, the secret on 122 and four in the level; the doorway's lines open to
	// monsters. Everything of the level's outside the wing then taken out (the ambushes' spots stay). Once the music by
	// place is set up, every place of the wing in none of its boxes, as the pump house. The views (the doorway from the
	// pump house, the stair, GREEN as first seen from the foot of the stair, the residents, the megasphere on the dais,
	// the supplies, back). Then on foot from the pump house by the player's own forward key at a run: through the
	// doorway, down the stair, through the mouth, the supplies picked up, across the pool through door 140 into the
	// channel, along it to the nook, up 121 and 122 to the megasphere (picked up, the secret credited), back across the
	// pool to the walk, round to GREEN; GREEN taken by a real press of USE; the ambush comes (kept, as in play, for its
	// views: the cacodemons over the pool, the demons on the landing) and all of it counted; every monster taken out;
	// GREEN carried back on foot up the stair into the pump house; hung in 111 in the cooling hall (posed there) by a
	// real press. The music the same at the end of every leg (the slow piece, no change, the place the first half's).
	// The ambush's two demons on the landing come down onto the walk. Last, an imp and then a demon set on him in the pump
	// house by the doorway come on foot down the stair onto the walk (CiSetOn).
	// The wing (MAP10's (x, y) at (x + 3136, y - 128)): the doorway x 1792..1920, y 768..800; the step 80 north to y 864;
	// the landing (56) an L, x 1600..1920, y 864..960 and x 1728..1920, y 960..992; the last step (40) x 1600..1728 from
	// y 960 north to the mouth (1576, 1080)-(1728, 1040); the walk 119, the pool 127, door 140 x 1600..1664, y 1880..1896, the channel 139, the nook 120 x
	// 1216..1408, y 1024..1216 with 121 and 122 (x 1280..1344, y 1088..1152, floor 48) in it.
	const CI_GREEN_X = 1818;     // map_parts.GREEN20
	const CI_GREEN_Y = 1598;
	const CI_GREEN_A = 253;
	Array<double> ciX, ciY;
	int ciI, ciCur, ciT, ciHealthWas, ciShellsWas, ciRocketsWas, ciShots, ciAmbushAt, ciTakenAt;
	bool ciWalking, ciPlaces;
	Vector2 ciGoal;
	Actor ciMega, ciDemon;
	AjarDoor ciGreen;
	int ciLure, ciLureAt, ciLandingAt;
	string ciLureLog;
	Array<Actor> ciWalked;
	HighWaterMusic ciHm;

	// the secrets the level counts: three, and the nook's in the classic package's (the cistern's 122 there)
	int Secrets() { return CiPiece((1312, 1120)) == 1 ? 4 : 3; }
	bool CiInWing(Vector2 p) { return p.y > 768 && p.y < 2060 && p.x > 1200 && p.x < 2340; }
	int CiPiece(Vector2 p) { return level.PointInSector(p).GetUDMFInt('user_piece'); }
	string CiWhere(Actor a)
	{
		return a ? String.Format("(%.0f,%.0f,%.0f) facing %.0f, sector %d, piece %d", a.pos.x, a.pos.y, a.pos.z, a.angle, a.CurSector.Index(), CiPiece(a.pos.xy)) : "gone";
	}
	Actor CiItem(class<Actor> c, double x, double y)
	{
		let it = ThinkerIterator.Create(c);
		Actor a;
		while (a = Actor(it.Next())) if ((a.pos.xy - (x, y)).Length() < 1) return a;
		return null;
	}
	bool CiGone(Actor a) { return !a || a.bNoSector || a.bInvisible; }
	int CiCame() { return h.ambushShown[13] + h.ambushHid[13]; }
	void CiShot(string what)
	{
		ciShots++;
		Info(String.Format("shot %d at maptime %d: %s", ciShots, level.maptime, what));
	}
	void CiPress(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	void CisternAtLoad()
	{
		int sk = G_SkillPropertyInt(SKILLP_ACSReturn);
		// GREEN: at its place on the walk, leaning, and no other GREEN
		ciGreen = Green();
		int greens = 0;
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next())) if (d.args[1] == 3) greens++;
		Check("cisternGreenLeansOnTheWalk", greens == 1 && ciGreen && !ciGreen.frame && (ciGreen.pos.xy - (CI_GREEN_X, CI_GREEN_Y)).Length() < 0.5
			&& abs(ciGreen.angle - CI_GREEN_A) < 0.5 && CiPiece(ciGreen.pos.xy) == 1 && ciGreen.CurSector.CenterFloor() == 16,
			String.Format("%d GREEN; %s", greens, CiWhere(ciGreen)));
		// the residents: by kind, deaf, free, none on the stair or by the doorway or the mouth
		static const string kinds[] = { "DoomImp", "Spectre", "ChaingunGuy" };
		static const int want0[] = { 2, 1, 1 };          // skill 1 (map_parts: thinned by the level's own Map._skills)
		static const int want1[] = { 3, 2, 1 };          // skill 2
		static const int want2[] = { 3, 2, 1 };          // skill 3 and up
		Array<int> got;
		for (int i = 0; i < 3; i++) got.Push(0);
		int n = 0, deaf = 0, free = 0, near = 0, other = 0, amb = 0, stair = 0;
		string who = "";
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (a is "AjarAmbush" && a.args[0] == 13 && CiInWing(a.pos.xy)) amb++;
			if (!a.bIsMonster || !CiInWing(a.pos.xy)) continue;
			n++;
			int k = -1;
			string cn = String.Format("%s", a.GetClassName());
			for (int i = 0; i < 3; i++) if (cn ~== kinds[i]) k = i;
			if (k < 0) other++; else got[k]++;
			if (a.bAmbush) deaf++;
			if (a.TestMobjLocation()) free++;
			if (CiPiece(a.pos.xy) != 1) stair++;
			if ((a.pos.xy - (1856, 768)).Length() <= 300 || (a.pos.xy - (1652, 1060)).Length() <= 300) near++;
			who = who .. String.Format("%s (%.0f,%.0f,%.0f) ", cn, a.pos.x, a.pos.y, a.pos.z);
		}
		bool kindsOk = other == 0;
		string counts = "";
		for (int i = 0; i < 3; i++)
		{
			int w = sk <= 0 ? want0[i] : sk == 1 ? want1[i] : want2[i];
			if (got[i] != w) kindsOk = false;
			counts = counts .. String.Format("%s %d (want %d) ", kinds[i], got[i], w);
		}
		Check("cisternResidentsByKind", kindsOk && n > 0, String.Format("skill %d: %d residents: %s; %s", sk + 1, n, counts, who));
		Check("cisternResidentsDeafAndFree", deaf == n && free == n && near == 0 && stair == 0,
			String.Format("%d deaf, %d free to move, %d on the stair, %d within 300 of the doorway or the mouth", deaf, free, stair, near));
		int wantAmb = sk <= 0 ? 2 : sk == 1 ? 3 : 4;
		Check("cisternAmbushOnGreen", amb == wantAmb, String.Format("%d spots of cause 13 in the wing (want %d)", amb, wantAmb));
		// the doorway open to monsters
		int lines = 0, shut = 0;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.v1.p.y != 768 || l.v2.p.y != 768 || min(l.v1.p.x, l.v2.p.x) < 1792 || max(l.v1.p.x, l.v2.p.x) > 1920 || !l.backsector) continue;
			lines++;
			if (l.flags & (Line.ML_BLOCKMONSTERS | Line.ML_BLOCKING)) shut++;
		}
		Check("cisternDoorwayOpenToMonsters", lines > 0 && shut == 0, String.Format("%d lines of the doorway, %d shut to monsters", lines, shut));
		// the supplies by the foot of the stair (map_parts: FINDS20, SUPPLIES20), the megasphere and the secret on 122
		static const string sc[] = { "Medikit", "ShellBox", "ShellBox", "Stimpack", "Stimpack", "RocketBox" };
		static const double sx[] = { 1640, 1680, 1720, 1600, 1760, 1680 };
		static const double sy[] = { 1150, 1150, 1150, 1200, 1150, 1200 };
		string miss = "";
		for (int i = 0; i < 6; i++) if (!CiItem(sc[i], sx[i], sy[i]) || CiPiece((sx[i], sy[i])) != 1) miss = miss .. String.Format("%s (%.0f,%.0f) ", sc[i], sx[i], sy[i]);
		Check("cisternSuppliesLie", miss == "", "missing: " .. miss);
		ciMega = CiItem("Megasphere", 1312, 1120);
		Sector s122 = level.PointInSector((1312, 1120));
		Check("cisternMegasphereOnTheDaisASecret", ciMega && CiPiece((1312, 1120)) == 1 && s122.CenterFloor() == 48 && (s122.flags & Sector.SECF_SECRET)
			&& level.total_secrets == 4 && Secrets() == 4,
			String.Format("megasphere %s; 122's floor %.0f, secret %d; secrets in the level %d", CiWhere(ciMega), s122.CenterFloor(),
			(s122.flags & Sector.SECF_SECRET) != 0, level.total_secrets));
		Info(String.Format("the level's counts as loaded: monsters %d, items %d, secrets %d", level.total_monsters, level.total_items, level.total_secrets));
	}
	// everything of the level's outside the wing out (the ambushes' spots stay)
	void CiClearOutside()
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && !CiInWing(a.pos.xy)) { a.ClearCounters(); a.Destroy(); }
		it = ThinkerIterator.Create("AjarAmbush");
		while (a = Actor(it.Next()))
		{
			if (a.args[0] != 13) continue;
			ciAmbushAt++;
			if (a.pos.x > 1600 && a.pos.x < 1920 && a.pos.y > 864 && a.pos.y < 992) ciLandingAt++;      // (the landing's demons)
		}
	}
	// the music by place: p in none of its boxes (the first half's, as the pump house), the slow piece playing, no change
	bool CiMusicFirst(Vector2 p) { return ciHm && ciHm.ready && ciHm.PlaceOf(p) == 0; }
	void CiMusic(string what, Actor mo)
	{
		Check(what, CiMusicFirst(mo.pos.xy) && ciHm.playing == ciHm.slow && ciHm.changes == 0 && ciHm.inFor == 0,
			String.Format("at %s: place %d, playing %s (the level's %s), changes %d", CiWhere(mo), ciHm ? ciHm.PlaceOf(mo.pos.xy) : -1,
			ciHm ? ciHm.playing : "-", ciHm ? ciHm.slow : "-", ciHm ? ciHm.changes : -1));
	}
	bool CiSeg(int t, int n) { bool now = t >= ciCur && t < ciCur + n; if (now) ciT = t - ciCur; ciCur += n; return now; }
	// a view: posed on the segment's first tic, the screenshot 35 tics later (named in the log)
	void CiView(Actor mo, int t, string what, double x, double y, double ang, double pitch = 0)
	{
		if (!CiSeg(t, 70)) return;
		if (ciT == 0) { PoseF(mo, x, y, ang); mo.pitch = pitch; mo.ClearInterpolation(); }
		if (ciT == 35) CiShot(what .. ": " .. CiWhere(mo));
	}
	double CiToward(double x, double y, double tx, double ty) { return VectorAngle(tx - x, ty - y); }
	// a monster of class c set on him from the pump house by the doorway, `n` tics: it is to come on foot down the stair
	// and onto the cistern's walk. He lures it as a player would: he stands on the landing north of the doorway until
	// it is on the landing, then at the landing's west end until it has turned west, then on the walk by the foot of the
	// stair (god mode; it may fight him all the way)
	void CiSetOn(Actor mo, int t, class<Actor> c, int n)
	{
		string cn = c.GetClassName();
		if (CiSeg(t, 1))
		{
			mo.player.cheats &= ~CF_NOTARGET;
			ciDemon = Actor.Spawn(c, (1856, 600, 104));
			ciDemon.angle = 90;
			ciDemon.target = mo;
			ciDemon.SetState(ciDemon.SeeState);
			ciLure = 0;
			ciLureAt = -1;
			ciLureLog = "";
		}
		if (!CiSeg(t, n)) return;
		mo.player.cheats &= ~CF_NOTARGET;
		if (ciDemon && ciDemon.health > 0)
		{
			if (ciLure == 0 && ciDemon.pos.y > 870) { ciLure = 1; ciLureLog = ciLureLog .. String.Format(" on the landing at t+%d;", ciT); }
			if (ciLure == 1 && ciDemon.pos.x < 1730) { ciLure = 2; ciLureLog = ciLureLog .. String.Format(" turned west at t+%d;", ciT); }
			if (ciLureAt < 0 && CiPiece(ciDemon.pos.xy) == 1 && ciDemon.pos.z < 16.5) { ciLureAt = ciT; ciLureLog = ciLureLog .. String.Format(" on the walk at t+%d", ciT); }
			if (ciDemon.target != mo) ciDemon.target = mo;
		}
		if (ciLure == 0) PoseF(mo, 1856, 940, 270);
		else if (ciLure == 1) PoseF(mo, 1630, 912, 0);
		else PoseF(mo, 1652, 1180, 270);
		if (ciT % 35 == 0) Info(String.Format("the %s: %s", cn, CiWhere(ciDemon)));
		if (ciT == n - 1)
		{
			Check(c == "DoomImp" ? "cisternAnImpComesDownTheStair" : "cisternADemonComesDownTheStair", ciDemon && ciDemon.health > 0 && ciLureAt >= 0,
				String.Format("set by the doorway in the pump house:%s; now %s", ciLureLog, CiWhere(ciDemon)));
			if (ciDemon) ciDemon.Destroy();
			mo.player.cheats |= CF_NOTARGET;
		}
	}
	// the ambush's demons on the landing (all the demons there are: none lives in the cistern) that have stood on the walk
	void CiLandingDemons()
	{
		let it = ThinkerIterator.Create("Demon");
		Actor a;
		while (a = Actor(it.Next()))
			if (a.GetClassName() == 'Demon' && a.health > 0 && CiPiece(a.pos.xy) == 1 && abs(a.pos.z - 16) < 0.5 && ciWalked.Find(a) == ciWalked.Size())
				ciWalked.Push(a);      // (a spectre is a demon too: those live in the pool)
	}
	void CiPath(string pts)
	{
		ciX.Clear(); ciY.Clear(); ciI = 0; ciWalking = false;
		Array<string> p;
		pts.Split(p, ";");
		for (int i = 0; i < p.Size(); i++)
		{
			Array<string> xy;
			p[i].Split(xy, ",");
			if (xy.Size() == 2) { ciX.Push(xy[0].ToDouble()); ciY.Push(xy[1].ToDouble()); }
		}
	}
	void CiDrive(Actor mo)
	{
		if (!ciWalking && ciI < ciX.Size()) { ciGoal = (ciX[ciI], ciY[ciI]); ciI++; ciWalking = true; }
		if (!ciWalking) return;
		Vector2 d = ciGoal - mo.pos.xy;
		if (d.Length() < 12) { ciWalking = false; mo.vel.xy = (0, 0); return; }
		let pp = PlayerPawn(mo);
		mo.angle = VectorAngle(d.x, d.y);
		pp.player.cmd.forwardmove = RUNKEY;
		pp.player.cmd.buttons = 0;
		pp.HandleMovement();
		wh.keysUntil = level.maptime + 1;
	}
	// a walk on from where he stands along `pts`, `n` tics; at its end he is to be within 24 of the last point, in the box
	// x1 y1 x2 y2, on the floor z, in piece `piece` (0 MAP20's own, the doorway and the stair included; 1 the cistern); the
	// music then as at the start; `door`: GREEN carried all the way
	void CiWalk(Actor mo, int t, string what, string pts, int n, double x1, double y1, double x2, double y2, double z, int piece, bool door = false)
	{
		if (!CiSeg(t, n)) return;
		if (ciT == 0) CiPath(pts);
		if (ciT == n - 1)
		{
			Vector2 last = (ciX[ciX.Size() - 1], ciY[ciY.Size() - 1]);
			bool ok = (mo.pos.xy - last).Length() < 24 && mo.pos.x > x1 && mo.pos.x < x2 && mo.pos.y > y1 && mo.pos.y < y2
				&& abs(mo.pos.z - z) < 0.5 && CiPiece(mo.pos.xy) == piece && (!door || (h.carried == ciGreen && ciGreen.carried));
			Check(what, ok, CiWhere(mo) .. (door ? ", carrying " .. Carrying() : ""));
			CiMusic(what .. "_music", mo);
			ciX.Clear(); ciY.Clear(); ciI = 0; ciWalking = false; mo.vel.xy = (0, 0);
		}
	}

	void Cistern(Actor mo)
	{
		if (!Op()) return;                  // (one step for the whole mode: the summary when it is done)
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		if (!ciHm) ciHm = HighWaterMusic.Get();
		if (!ciPlaces && ciHm && ciHm.ready)
		{
			// every place of the wing in none of the music's boxes, as the pump house
			ciPlaces = true;
			static const double pl[] = { 1856, 784, 1856, 816, 1856, 848, 1760, 928, 1664, 1016, 1652, 1098, 1836, 1568, 2300, 1600,
				1960, 1360, 1632, 1888, 1632, 2018, 1378, 1900, 1312, 1500, 1312, 1120, 1250, 1060 };
			string bad = "";
			for (int k = 0; k < pl.Size(); k += 2) if (!CiMusicFirst((pl[k], pl[k + 1]))) bad = bad .. String.Format("(%.0f,%.0f) ", pl[k], pl[k + 1]);
			Check("cisternInNoMusicBox", bad == "" && CiMusicFirst((1856, 400)), String.Format("level music %s; out of the first half: %s", level.Music, bad));
		}
		int t = tic - 3;
		ciCur = 0;
		// --- the views, the residents in their places --------------------------------------------------------------------
		CiView(mo, t, "the doorway with INSTITUTE SUPPLY from across the pump house", 1856, 120, 90, -4);
		CiView(mo, t, "... close: the plate over the head, the stair beyond", 1856, 660, 90, -14);
		CiView(mo, t, "down the steps from the doorway: the landing, its pipes", 1856, 786, 90, 20);
		CiView(mo, t, "the landing from its east: the turn west, the last step", 1896, 928, 180, 6);
		CiView(mo, t, "GREEN as first seen, from the foot of the stair: across the walk", 1652, 1098, CiToward(1652, 1098, CI_GREEN_X, CI_GREEN_Y));
		CiView(mo, t, "GREEN close, its face to the mouth", 1760, 1420, CiToward(1760, 1420, CI_GREEN_X, CI_GREEN_Y), 4);
		CiView(mo, t, "the imps on the walk by the pool's edge", 1540, 1250, CiToward(1540, 1250, 1800, 1520));
		CiView(mo, t, "the spectres in the pool", 1736, 1300, CiToward(1736, 1300, 1870, 1610));
		CiView(mo, t, "the chaingunner at the walk's far end", 1860, 1300, CiToward(1860, 1300, 1952, 1688));
		CiView(mo, t, "MAP27's 80, moved with the part: the walk, the pump set", 1816, 1392, 330);
		CiView(mo, t, "MAP27's 81: the pool's piers, their depth marks", 1896, 1462, 130);
		CiView(mo, t, "the nook: the megasphere on the dais", 1312, 1288, 270, 12);
		CiView(mo, t, "the supplies by the foot of the stair", 1680, 1330, 270, 16);
		CiView(mo, t, "the mouth from the walk: the stair beyond", 1652, 1150, 270, 4);
		CiView(mo, t, "back up the steps to the pump house", 1856, 976, 270, -12);
		CiView(mo, t, "the landing's L: the notch's corner from its west end", 1616, 890, 30, 8);
		CiView(mo, t, "the notch's riser from the last step", 1660, 1050, 270, 10);
		// --- on foot -------------------------------------------------------------------------------------------------
		if (CiSeg(t, 1))
		{
			PoseF(mo, 1856, 560, 90);
			mo.A_SetHealth(100);
			Info("the walk from the pump house: " .. CiWhere(mo));
			CiMusic("cisternMusicAtTheStart", mo);
		}
		CiWalk(mo, t, "cisternThroughTheDoorway", "1856,700;1856,784", 60, 1792, 768, 1920, 800, 104, 0);
		CiWalk(mo, t, "cisternDownTheStair", "1856,928;1664,928;1664,1016", 120, 1600, 992, 1728, 1040, 40, 0);
		CiWalk(mo, t, "cisternThroughTheMouth", "1652,1098", 60, 1400, 1024, 2240, 1744, 16, 1);
		if (CiSeg(t, 1)) { mo.A_SetHealth(20); ciHealthWas = mo.health; ciShellsWas = mo.CountInv("Shell"); ciRocketsWas = mo.CountInv("RocketAmmo"); }
		CiWalk(mo, t, "cisternToTheSupplies", "1640,1150;1680,1150;1720,1150;1760,1150;1680,1200;1600,1200", 150, 1400, 1024, 2240, 1744, 16, 1);
		if (CiSeg(t, 1))
		{
			Check("cisternSuppliesPickedUp", mo.health >= ciHealthWas + 45 && mo.CountInv("Shell") >= ciShellsWas + 40 && mo.CountInv("RocketAmmo") >= ciRocketsWas + 5,
				String.Format("health %d (was %d), shells %d (was %d), rockets %d (was %d)", mo.health, ciHealthWas, mo.CountInv("Shell"), ciShellsWas,
				mo.CountInv("RocketAmmo"), ciRocketsWas));
		}
		CiWalk(mo, t, "cisternAcrossThePoolIntoTheChannel", "1736,1288;1648,1500;1648,1800;1632,1888;1632,2018", 240, 1600, 1896, 1664, 2048, -8, 1);
		CiWalk(mo, t, "cisternAlongTheChannelToTheNook", "1378,2018;1378,1758;1312,1758;1312,1238;1312,1190", 240, 1216, 1024, 1408, 1216, 0, 1);
		if (CiSeg(t, 1)) { mo.A_SetHealth(100); ciHealthWas = mo.health; }
		CiWalk(mo, t, "cisternUpToTheMegasphere", "1312,1150;1312,1120", 60, 1280, 1088, 1344, 1152, 48, 1);
		if (CiSeg(t, 1))
		{
			Check("cisternMegasphereAndTheSecret", CiGone(ciMega) && mo.health >= 200 && mo.pos.z == 48 && level.found_secrets == 1 && level.total_secrets == 4,
				String.Format("health %d (was %d), z %.0f; secrets %d of %d", mo.health, ciHealthWas, mo.pos.z, level.found_secrets, level.total_secrets));
		}
		CiWalk(mo, t, "cisternBackToTheWalk", "1312,1238;1312,1758;1378,1758;1378,2018;1632,2018;1632,1888;1648,1800;1648,1500;1736,1420", 420,
			1400, 1024, 2240, 1744, 16, 1);
		CiWalk(mo, t, "cisternRoundToGreen", "1806,1560", 40, 1400, 1024, 2240, 1744, 16, 1);
		// GREEN taken by a real press, facing it; the ambush kept, as in play
		if (CiSeg(t, 1))
		{
			mo.angle = CiToward(mo.pos.x, mo.pos.y, ciGreen.pos.x, ciGreen.pos.y);
			h.keepAmbushers = true;
			int before = CiCame();
			CiPress(mo);
			ciTakenAt = t;
			Check("cisternGreenTakenByUse", h.carried == ciGreen && ciGreen.carried && before == 0,
				String.Format("%s, carrying %s; ambushers come before %d", CiWhere(mo), Carrying(), before));
		}
		if (CiSeg(t, 35)) mo.vel.xy = (0, 0);
		if (t > ciTakenAt && ciTakenAt > 0) CiLandingDemons();
		CiView(mo, t, "the ambush on GREEN: the cacodemons over the pool", 1900, 1480, 165);
		CiView(mo, t, "... ", 1900, 1480, 165);
		CiView(mo, t, "... the demons on the landing, from the mouth", 1652, 1150, 270, -4);
		CiView(mo, t, "... ", 1652, 1150, 270, -4);
		if (CiSeg(t, 490)) PoseF(mo, 1760, 1420, 250);           // (the ambush comes on down to him, out onto the walk; time
		                                                         // for the jostle with the residents on the stair)
		if (CiSeg(t, 1))
		{
			// (a demon may die on the way, of the residents' or the cacodemons' shots: every one alive has come down)
			string up = "";
			int alive = 0;
			let di = ThinkerIterator.Create("Demon");
			Actor d;
			while (d = Actor(di.Next()))
				if (d.GetClassName() == 'Demon' && d.health > 0 && ciWalked.Find(d) == ciWalked.Size()) { alive++; up = up .. "; not yet: " .. CiWhere(d); }
			Check("cisternLandingDemonsComeDownToTheWalk", alive == 0 && ciWalked.Size() > 0 && ciLandingAt > 0,
				String.Format("%d of the landing's %d demons stood on the walk within %d tics of GREEN's taking, %d died on the way%s",
				ciWalked.Size(), ciLandingAt, t - ciTakenAt, ciLandingAt - ciWalked.Size() - alive, up));
			Check("cisternAmbushOnGreenCame", CiCame() == ciAmbushAt && AmbushLeft(13) == 0 && ciAmbushAt > 4,
				String.Format("%d of %d came (shown %d, unseen %d) within %d tics", CiCame(), ciAmbushAt, h.ambushShown[13], h.ambushHid[13], t - ciTakenAt));
			int n = 0;
			string who = "";
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0) { n++; who = who .. String.Format("%s %s; ", a.GetClassName(), CiWhere(a)); }
			Info(String.Format("%d monsters alive after the ambush: %s", n, who));
			ClearOut();
			h.keepAmbushers = false;
		}
		// --- GREEN carried back on foot up the stair into the pump house, hung in 111 ----------------------------------------
		if (CiSeg(t, 1)) PoseF(mo, 1806, 1560, 253);
		CiWalk(mo, t, "cisternGreenCarriedToTheMouth", "1736,1420;1652,1098", 100, 1400, 1024, 2240, 1744, 16, 1, true);
		CiWalk(mo, t, "cisternGreenCarriedUpIntoThePumpHouse", "1664,1016;1664,928;1856,928;1856,784;1856,600", 180, 1760, 0, 2272, 768, 104, 0, true);
		if (CiSeg(t, 1))
		{
			PoseAt(mo, FRONT + 111);
			CiPress(mo);
			AjarFrame f = h.FindFrame(111);
			Check("cisternGreenHungIn111", f && f.door == ciGreen && ciGreen.frame == f && !h.carried,
				String.Format("%s; 111 holds %s; said \"%s\"", CiWhere(mo), f && f.door ? f.door.Label() : "nothing", h.said));
		}
		if (CiSeg(t, 35)) { if (ciT == 20) CiShot("GREEN hung in 111: " .. CiWhere(mo)); }
		// --- an imp and a demon set on him in the pump house by the doorway come down the stair onto the walk (the stair
		// as mended 2026-12-11: one step of 24, the last step 80 deep at the least; tools/map_parts.py STEPS20, STAIR20_RULE)
		CiSetOn(mo, t, "DoomImp", 700);
		CiSetOn(mo, t, "Demon", 700);
		if (CiSeg(t, 1))
		{
			mo.player.cheats |= CF_NOTARGET;
			Check("cisternMusicPlaced", ciPlaces, "the places were read");
			CVar.FindCVar("ajar_done").SetInt(1);
			Next();
			return;
		}
		CiDrive(mo);
	}

	// --- MODE=23..25: the filter house (2026-12-19; PLAN.md, "MAP20: the filter house, as built") --------------------
	// (EXTRA=-nomonsters, TIMEOUT=600, tools/smoke_MAP20_23.cfg for all three) the house as found; the machine hall's exit
	// door refusing without key 3 (a real USE); the squeeze refusing GREEN and letting empty hands in; then by the cut:
	//   23 cut at 162: GREEN in 161 (the intake stays dry), the blank into 163: F drained (the measure's -63.9), the
	//      tank's pressure door opened, the cell's steel door refusing from the hall, key 3 taken on the cell's landing,
	//      out by the steel door (USE from its bolt side), the exit door opening with the key; BLUE in 161 (W at its kerb,
	//      the measure's 0), the blank into 164: G at the measure's 95.6, the float holds its mark: the cabinet open,
	//      the megasphere taken
	//   24 cut at 163: BLUE in 161 (W 0), the blank into 164: G at the measure's 29.9, the cabinet shut; GREEN in 161,
	//      the blank into 162: F drained, the key; BLUE in 161, the blank into 164 again: G under 80, the cabinet shut
	//   25 cut at 164: the blank into 163 (round 1: F and G at the measure's -34.0 and 29.9, the cell's door still held);
	//      GREEN in 161, the blank into 162 (G emptied), into 163 again (round 2: F at the measure's -49.9, free): the key;
	//      BLUE in 161, the blank into 162: the cabinet open
	// The numbers: MapSpots 3170 and 3171 (map_highwater, at the end).
	const TW = 34; const TF = 35; const TG = 36; const PD_F = 48; const CELL_BOLT = 70; const CAB_TAG = 71;
	const HOUSE_SPOT = 3170;
	const H_KEY = -48;
	const FH_SQUEEZE_X = 4904;
	double HN(int i) { let s = Spot(HOUSE_SPOT + i / 5); return s ? s.args[i % 5] / 100. : -9999; }
	string HLevels() { return String.Format("W %.2f F %.2f G %.2f; the cabinet %.1f", W(TW), W(TF), W(TG), Opening(CAB_TAG)); }
	AjarDoor HouseBlank()
	{
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next())) if (AjarBlank.IsBlank(d)) return d;
		return null;
	}
	// key 3 lying in the world (not the one in the player's inventory)
	Actor KeyThree()
	{
		let it = ThinkerIterator.Create("AjarKey3");
		Inventory k;
		while (k = Inventory(it.Next())) if (!k.owner) return k;
		return null;
	}
	bool HasKey3(Actor mo) { return mo.FindInventory("AjarKey3") != null; }
	// USE an empty frame with the uncut blank in the hand: it is cut there (blank.zs B2), the frame spent
	bool CutBlank(Actor mo, string name, AjarDoor b, int frame)
	{
		TakeDoor(mo, b);
		AjarFrame f = h.FindFrame(frame);
		if (!f || h.carried != b) { Check(name, false, "no frame, or the blank not in the hand"); return true; }
		h.said = "";
		h.UseFrame(f, mo);
		Check(name, b.args[0] == frame && h.carried == b && !h.FindFrame(frame) && AjarBlank.Spent(frame) != null,
			String.Format("args[0] %d, carried %s; said \"%s\"", b.args[0], Carrying(), h.said));
		return true;
	}
	// waits until basin `tag` is at rest (or `limit` tics); no check
	bool Settle(int tag, int limit)
	{
		double w = W(tag);
		if (opT == 0) { steadyT = 0; lastW = w; }
		steadyT = abs(w - lastW) < 0.0005 ? steadyT + 1 : 0;
		lastW = w;
		return (steadyT >= 35 && opT >= 40) || opT >= limit;
	}
	// a wait of `n` tics
	bool HWait(int n) { return opT >= n; }
	// walks to (x, y); `limit` tics at most
	bool HWalk(Actor mo, Vector2 to, int limit = 140)
	{
		if (Toward(mo, to) || opT >= limit) { Keys(); mo.vel.xy = (0, 0); return true; }
		return false;
	}
	void ExitDoorUse(Actor mo)
	{
		PoseF(mo, 6020, 1312, 0);
		RealUse(mo);
	}
	void House(Actor mo, int cut)
	{
		AjarDoor b = HouseBlank(), blue = Blue(), green = Green();
		int other = cut == 162 ? 163 : 162;
		// --- as found ---
		if (Op())
		{
			let key = KeyThree();
			Check("houseBlankLeansInTheHall", b && AjarBlank.Uncut(b) && !b.frame && b.pos.x > 4720 && b.pos.x < 4880 && b.pos.y > -112 && b.pos.y < 672,
				b ? PStr(b.pos) : "no blank");
			Check("houseKey3OnTheCellsLanding", key && key.pos.x > 4464 && key.pos.x < 4592 && key.pos.y > 544 && key.pos.y < 640 && abs(key.pos.z - 16) < 1,
				key ? PStr(key.pos) : "no key 3");
			Check("houseAsFound", abs(W(TW) + 96) < 0.5 && abs(W(TF)) < 0.5 && abs(W(TG)) < 0.5 && Opening(CAB_TAG) <= 0.01, HLevels());
			Check("houseFramesFour", F(161) && F(162) && F(163) && F(164) && !F(161).door && !F(162).door && !F(163).door && !F(164).door);
			let pd = PD(PD_F);
			Check("houseCellsPressureDoorHeld", pd && pd.held && !pd.open, pd ? String.Format("held %d open %d", pd.held, pd.open) : "no pressure door");
			Next();
		}
		// --- the exit door without the key: a real USE from the hall ---
		if (Op()) { ExitDoorUse(mo); Next(); }
		if (Op() && HWait(50))
		{
			Check("exitDoorLockedWithoutKey3", ExitDoorOpening() < 1 && !HasKey3(mo), String.Format("opening %.1f", ExitDoorOpening()));
			Next();
		}
		// --- the squeeze from the yard: GREEN refused, empty hands let in ---
		if (Op()) { TakeDoor(mo, green); PoseF(mo, FH_SQUEEZE_X, 940, 270); Next(); }
		if (Op() && HWalk(mo, (FH_SQUEEZE_X, 700), 70))
		{
			Check("houseSqueezeRefusesGreen", mo.pos.y > 856 && h.carried == green, PStr(mo.pos));
			Info("squeeze words " .. (h.said.IndexOf("will not go through") >= 0 ? "said" : "not said"));
			Next();
		}
		// what hangs in 161 first: GREEN (23, 25) or BLUE (24)
		if (Op() && PoseAt(mo, FRONT + 161)) Next();
		if (cut == 164)
		{
			if (Op() && Hang(mo, "houseGreenIn161", green, 161)) Next();
			if (Op() && Rest("houseGreenIn161_W", TW, -96, 700)) Next();
		}
		else if (cut == 162)
		{
			if (Op() && Hang(mo, "houseGreenIn161", green, 161)) Next();
			if (Op() && Rest("houseGreenIn161_W", TW, -96, 700)) Next();
		}
		else
		{
			if (Op() && Hang(mo, "houseBlueIn161", blue, 161)) Next();
			if (Op() && Rest("houseBlueIn161_W", TW, HN(0), 1400)) Next();
		}
		if (Op()) { PoseF(mo, FH_SQUEEZE_X, 940, 270); Next(); }
		if (Op() && HWalk(mo, (FH_SQUEEZE_X, 700), 140))
		{
			Check("houseSqueezeLetsEmptyHandsIn", mo.pos.y < 768 && !h.carried, PStr(mo.pos));
			Next();
		}
		// --- the cut ---
		if (Op() && PoseAt(mo, FRONT + cut)) Next();
		if (Op() && CutBlank(mo, String.Format("houseBlankCutAt%d", cut), b, cut)) Next();
		if (cut == 162)
		{
			// the key: the blank into 163, F drains through W to GREEN's far side
			if (Op() && PoseAt(mo, FRONT + 163)) Next();
			if (Op() && Hang(mo, "houseBlankIn163", b, 163)) Next();
			if (Op() && Rest("houseKeyRun_F", TF, HN(1), 2100, 1)) Next();
			HouseKey(mo);
			// the cabinet: the blank taken down (while it hangs in 163 the tank, at its brim, takes what BLUE brings and
			// spills it: W would rest at -16), BLUE in 161: W full; the blank into 164
			if (Op() && PoseAt(mo, FRONT + 163)) Next();
			if (Op() && TakeDown(mo, "houseBlankOutOf163", b)) Next();
			if (Op() && PoseAt(mo, FRONT + 161)) Next();
			if (Op() && Hang(mo, "houseBlueIn161", blue, 161)) Next();
			if (Op() && Rest("houseBlueIn161_W", TW, HN(0), 2800)) Next();
			if (Op() && PoseAt(mo, FRONT + 164)) Next();
			if (Op() && Hang(mo, "houseBlankIn164", b, 164)) Next();
			if (Op() && DoorState("houseCabinetOpens", CAB_TAG, true, 2400)) Next();
			if (Op())
			{
				Check("houseCabinetOpensWithGAtTheMark", W(TG) >= 80 - 0.5, HLevels());
				Info("the cabinet's words: " .. h.said);
				Next();
			}
			if (Op() && Rest("houseCabinetRun_G", TG, HN(2), 2100, 1)) Next();
			if (Op()) { PoseF(mo, 5080, 608, 0); Next(); }
			if (Op() && HWalk(mo, (5166, 608), 105)) Next();
			if (Op() && HWait(3))
			{
				let it = ThinkerIterator.Create("Megasphere");
				Actor ms;
				int left = 0;
				while (ms = Actor(it.Next())) if (ms.bSpecial && (ms.pos.xy - (5152, 608)).Length() < 64) left++;     // (the closet's; the level has others)
				Check("houseMegasphereTaken", left == 0 && mo.health >= 200, String.Format("%s, health %d", PStr(mo.pos), mo.health));
				Next();
			}
		}
		else if (cut == 163)
		{
			// BLUE in 161 already: the blank into 164, G only to 29.9, the cabinet shut
			if (Op() && PoseAt(mo, FRONT + 164)) Next();
			if (Op() && Hang(mo, "houseBlankIn164", b, 164)) Next();
			if (Op() && Rest("houseCutAt163_G", TG, HN(3), 2100, 1)) Next();
			if (Op() && HWait(140))
			{
				Check("houseCabinetShutCutAt163", Opening(CAB_TAG) <= 0.01 && W(TG) < 80, HLevels());
				Next();
			}
			// the key: GREEN in 161, the blank into 162
			if (Op() && PoseAt(mo, FRONT + 161)) Next();
			if (Op() && Hang(mo, "houseGreenIn161", green, 161)) Next();
			if (Op() && PoseAt(mo, FRONT + 162)) Next();
			if (Op() && Hang(mo, "houseBlankIn162", b, 162)) Next();
			if (Op() && Rest("houseKeyCutAt163_F", TF, HN(1), 2100, 1)) Next();
			HouseKey(mo);
			// and the cabinet again, the best there is with this cut: BLUE in 161, the blank into 164
			if (Op() && PoseAt(mo, FRONT + 161)) Next();
			if (Op() && Hang(mo, "houseBlueIn161Again", blue, 161)) Next();
			if (Op() && Settle(TW, 2800)) Next();      // (the blank in 162 still: the tank takes BLUE's water too)
			if (Op() && PoseAt(mo, FRONT + 164)) Next();
			if (Op() && Hang(mo, "houseBlankIn164Again", b, 164)) Next();
			if (Op() && Settle(TG, 2100)) Next();
			if (Op() && HWait(140))
			{
				Check("houseCabinetNeverCutAt163", Opening(CAB_TAG) <= 0.01 && W(TG) < 80 && W(TG) <= 59.5, HLevels() .. " (the measure: G at most 59 with this cut)");
				Next();
			}
		}
		else
		{
			// the buckets: round 1
			if (Op() && PoseAt(mo, FRONT + 163)) Next();
			if (Op() && Hang(mo, "houseBlankIn163_round1", b, 163)) Next();
			if (Op() && Rest("houseRound1_F", TF, HN(7), 2100, 1)) Next();
			if (Op())
			{
				Check("houseRound1_G", abs(W(TG) - HN(8)) < 1, String.Format("the measure %.2f; %s", HN(8), HLevels()));
				let pd = PD(PD_F);
				Check("houseCellsDoorHeldAfterRound1", pd && pd.held && W(TF) > H_KEY, HLevels());
				Next();
			}
			// GREEN in 161 already: the blank into 162, G empties through W
			if (Op() && PoseAt(mo, FRONT + 162)) Next();
			if (Op() && Hang(mo, "houseBlankIn162", b, 162)) Next();
			if (Op() && Rest("houseBucketEmptied_G", TG, 0, 2100, 1)) Next();
			// round 2
			if (Op() && PoseAt(mo, FRONT + 163)) Next();
			if (Op() && Hang(mo, "houseBlankIn163_round2", b, 163)) Next();
			if (Op() && Rest("houseRound2_F", TF, HN(4), 2100, 1)) Next();
			HouseKey(mo);
			// the cabinet: BLUE in 161, the blank into 162
			if (Op() && PoseAt(mo, FRONT + 161)) Next();
			if (Op() && Hang(mo, "houseBlueIn161", blue, 161)) Next();
			if (Op() && PoseAt(mo, FRONT + 162)) Next();
			if (Op() && Hang(mo, "houseBlankIn162Again", b, 162)) Next();
			if (Op() && DoorState("houseCabinetOpens", CAB_TAG, true, 3500)) Next();
		}
		if (Op())
		{
			Check("houseBlankNeverLeft", b && (b.frame || b.carried || (b.pos.x > 4432 && b.pos.x < 5120 && b.pos.y > -176 && b.pos.y < 768)),
				b ? PStr(b.pos) : "no blank");
			Info("the house at the end: " .. HLevels());
			Next();
		}
	}
	// the cell: its pressure door, its steel door refusing from the hall, the key, out by the steel door, the exit door
	void HouseKey(Actor mo)
	{
		if (Op())
		{
			Check("houseCellFree", W(TF) < H_KEY, HLevels());
			PoseF(mo, 4528, 380, 90);
			Next();
		}
		if (Op() && UsePD(mo, "houseCellsPressureDoorOpens", PD_F, true)) Next();
		if (Op()) { PoseF(mo, 4640, 592, 180); Next(); }
		if (Op() && HWait(2)) { RealUse(mo); Next(); }
		if (Op() && HWait(50))
		{
			Check("houseCellsSteelDoorRefusesFromTheHall", Opening(CELL_BOLT) <= 0.01, String.Format("opening %.1f", Opening(CELL_BOLT)));
			PoseF(mo, 4528, 380, 90);
			Next();
		}
		// through the pressure door, up the cell's steps to the landing, onto the key
		if (Op() && HWalk(mo, (4528, 500), 140)) Next();
		if (Op() && HWalk(mo, (4528, 628), 140)) Next();
		if (Op() && HWait(3))
		{
			Check("houseKey3Taken", HasKey3(mo) && !KeyThree(), PStr(mo.pos));
			Next();
		}
		if (Op()) { PoseF(mo, 4568, 592, 0); Next(); }
		if (Op() && HWait(2)) { RealUse(mo); Next(); }
		if (Op() && DoorState("houseCellsSteelDoorOpensFromTheCell", CELL_BOLT, true, 140)) Next();
		if (Op() && HWalk(mo, (4680, 592), 105))
		{
			Check("houseOutByTheSteelDoor", mo.pos.x > 4620, PStr(mo.pos));
			Next();
		}
		// the exit door with the key
		if (Op()) { ExitDoorUse(mo); Next(); }
		if (Op() && HWait(50))
		{
			Check("exitDoorOpensWithKey3", ExitDoorOpening() > 56, String.Format("opening %.1f", ExitDoorOpening()));
			Next();
		}
	}

	// --- MODE=26: the filter house's views (tools/smoke_MAP20_26.cfg shoots at 78 + 80 n; run with +vid_preferbackend 2,
	// his GLES, for the views through the new frames, 13..17) ----------------------------------------------------------
	// (posed from the view's second tic on: the shot comes some 20..30 tics before the view's end)
	void LookAt(Actor mo, int st, int tid, double pitch = 0)
	{
		Actor s = Spot(tid);
		if (s) HLook(mo, st, s.pos.x, s.pos.y, s.angle, pitch);
	}
	void HLook(Actor mo, int st, double x, double y, double ang, double pitch = 0, double z = -1e9)
	{
		if (st >= 2) { PoseF(mo, x, y, ang, z); mo.pitch = pitch; }
	}
	void HouseViews(Actor mo)
	{
		int i = (tic - 3) / 80, st = (tic - 3) % 80;
		if (st == 0) Console.Printf("AJARTEST view=%d t=%d", i, tic);
		if (st == 79) Info(String.Format("view %d: player %s; %s", i, PStr(mo.pos), HLevels()));
		AjarDoor b = HouseBlank();
		switch (i)
		{
		case 0:     // the lower yard: the filter house's north wall, its plate, the window, the chamber dry
			LookAt(mo, st, 2032, 4);
			break;
		case 1:     // ... the chamber, dry: frame 161 at its foot, W's gauge on the wall
			LookAt(mo, st, 2042, 22);
			break;
		case 2:     // ... with BLUE in 161: the intake full to its kerb
			if (st == 1) { HangQuiet(mo, Blue(), 161); Set(TW, 0); }
			LookAt(mo, st, 2042, 22);
			break;
		case 3:     // through the window from the yard: the pane, the cell's landing, key 3
			LookAt(mo, st, 2038, 2);
			break;
		case 4:     // the house from the squeeze: the hall, the tower, the blank leaning
			LookAt(mo, st, 2033, 6);
			break;
		case 5:     // the clear-water tank, full, its gauge on the west wall
			LookAt(mo, st, 2035, 6);
			break;
		case 6:     // the tower, some water in it, its gauge and the float's mark
			if (st == 1) { Set(TG, 40); Set(TF, -64); }
			LookAt(mo, st, 2036, -4);
			break;
		case 7:     // the cell, the tank drained: from its steps, the landing with key 3, the pane, the well and the window
			if (st == 1) UseLineOf(mo, PD_F);
			HLook(mo, st, 4528, 520, 90, 10);
			break;
		case 8:     // the cabinet, shut
			LookAt(mo, st, 2039, 0);
			break;
		case 9:     // the tower at its mark: the float holds it (the cabinet opening)
			if (st == 1) Set(TG, 96);
			LookAt(mo, st, 2036, -4);
			break;
		case 10:    // the cabinet, open: the megasphere in its closet
			LookAt(mo, st, 2039, 0);
			break;
		case 11:    // the machine hall's exit door with its lock plate
			LookAt(mo, st, 2040, 0);
			break;
		case 12:    // the hall looking south: frames 163 and 164
			LookAt(mo, st, 2041, 0);
			break;
		case 13:    // through 161 with BLUE in it, from the chamber
			HLook(mo, st, 4736, 840, 270, 0, -96);
			break;
		case 14:    // the blank cut at 164 and hung in 162: through 162 from the well, into the tower
			if (st == 1 && b) { TakeDoor(mo, b); h.UseFrame(h.FindFrame(164), mo); h.UseFrame(h.FindFrame(162), mo); if (h.carried) h.BeltPutBack(h.carried); }
			if (st == 2) Info(String.Format("view 14: the blank %s, args[0] %d", b && b.frame ? "hung" : "not hung", b ? b.args[0] : -1));
			HLook(mo, st, 4472, 720, 180, 0, -96);
			break;
		case 15:    // ... through the spent 164 from the tower, into the well
			HLook(mo, st, 5056, -136, 270, 0, 0);
			break;
		case 16:    // the blank moved to 163: through 163 from the tank, into the tower
			if (st == 1 && b) { HangQuiet(mo, b, 163); }
			HLook(mo, st, 4560, -88, 270, 0, -64);
			break;
		case 17:    // ... through the spent 164 again, into the tank
			HLook(mo, st, 5056, -136, 270, 0, 0);
			break;
		case 18:
			if (st == 1) Summary();
			break;
		}
	}
}
