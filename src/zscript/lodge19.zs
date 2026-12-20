// MAP19's prologue, "you are the far side" (PLAN.md, "You are the far side: the design, as put to Vadim" and "...: MAP19's
// prologue, as built"; the place: tools/map_paper.py, THE GATE LODGE; the model: tools/puzzle19pro.py, whose rules the
// round below keeps, move for move).
//
// He starts in the visitors' waiting room, sealed, facing the shut face of BROWN (22), the porter's staff door. The porter
// (AjarGatePorter) stands at frame I, the leaf on its back:
//   ST_START  it hangs the leaf in I 6 s after the start, or 2 s after his first USE on the face (the knock; later knocks
//             only sound)
//   ST_ATI    the leaf in I; the face opens on the glass cell. The first time he stands in the cell the lamp over the glass
//             goes from red to green, with a stamp's thud. Once he has stood in the cell and is now well inside the
//             waiting room (64 from the doorway), it starts taking the leaf down:
//   ST_WORK   35 tics at the hinges; at the very tic the leaf comes off it looks again: well inside, the leaf comes off
//             (ST_TOII), else it is left hanging and the porter waits again (ST_ATI)
//   ST_TOII   the walk along the staff side with the leaf on its back, a stop at its desk; the clock in the waiting room
//             is heard ticking; at frame II, 35 tics at the hinges and the leaf is hung there
//   ST_ATII   the leaf in II, the porter's own frame, for good; the porter at its post beside it.
// The porter killed: with the leaf on its back, the leaf is hung in II (MAP16's rule, AjarThief.A_ThiefDrop); another comes
// out of the staff door 30 s later, of the same class, and goes on with the round where it stood (the leaf in I: to I's
// post, ST_ATI; in II: to II's post). The porter is not in the level's kills. Nobody but the porter takes BROWN down
// (AjarDoor.staff, ajar.zs UseFrame).
// The pass begins at the drop: when he first stands on the pass hall's floor, Land() makes the white figure at his place
// (AjarPassHandler.Begin), says "Your pass is issued..." (AjarPaper.Intro) and the game saves by itself
// (LevelLocals.MakeAutoSave, the engine's own autosave). The smoke runs of MAP19 (PaperTest, modes 1 to 7) begin past the
// prologue through SkipPrologue(), which ends the round by the same calls and lands him on START by Land(); the
// prologue's own runs are LodgeTest's (modes 8 to 11, below).

class AjarLodge : EventHandler
{
	const SPOT0 = 1980;          // MapSpots (map_paper.LODGE_SPOT) + k: 1 the post at I, 2 the desk, 3 the post at II,
	                            // 4 the staff door, 5 START, 6 and 7 the corners of the staff side's walk
	const KNOCK_TID = 1989;     // the knocker (map_paper.KNOCK_LINE)
	const FRAME_I = 126;
	const FRAME_II = 127;
	const BROWN = 22;           // AjarDoor.BROWN
	const WR_X1 = 640;          // the waiting room (map_paper.WR); its doorway's mouth is its north wall, y WR_Y2
	const WR_Y1 = -448;
	const WR_X2 = 896;
	const WR_Y2 = -192;
	const DEEP_IN = 64;            // well inside: this far from the doorway
	const CELL_X1 = 640;        // the glass cell (map_paper.CELL; and its alcove, frame I's, down to y 112)
	const CELL_Y1 = 112;
	const CELL_X2 = 832;
	const CELL_Y2 = 240;
	const PH_X1 = 512;          // the pass hall (map_paper.PH), floor 0
	const PH_Y1 = 256;
	const PH_X2 = 1280;
	const PH_Y2 = 768;
	const FIRST_HANG = 210;     // the first hanging: 6 s after the start,
	const AFTER_KNOCK = 70;     // ... or 2 s after the first knock
	const WORK = 35;            // at the hinges (as AjarThief's Work)
	const STAMP = 50;           // the stop at the desk on the walk
	const STEP = 3.0;           // the porter's walk, units a tic: the walk is about 6 s (PLAN.md: aim at 5 to 8)
	const COMES_AFTER = 1050;        // another porter, 30 s after one is killed (AjarThiefReturn.DELAY)

	enum EStage { ST_START, ST_ATI, ST_WORK, ST_TOII, ST_ATII }
	bool active, ready, unloading;
	int stage;
	int workT, pause;
	bool been, landed, saved;
	int knockAt, knocks, hungIAt, offAt, hungIIAt, landedAt, greenAt, rechecks;
	int deadAt, returnAt, deaths, returns;
	AjarGatePorter porter;
	AjarDoor leaf;
	AjarLodgeLamp lamp;
	Actor clock;

	static AjarLodge Get() { return AjarLodge(EventHandler.Find("AjarLodge")); }
	AjarHandler H() { return AjarHandler(EventHandler.Find("AjarHandler")); }
	Actor Spot(int k) { return level.CreateActorIterator(SPOT0 + k).Next(); }
	static bool Inside(Vector3 p, double x1, double y1, double x2, double y2) { return p.x > x1 && p.x < x2 && p.y > y1 && p.y < y2; }
	bool InRoom(Actor mo) { return Inside(mo.pos, WR_X1, WR_Y1, WR_X2, WR_Y2); }
	bool Deep(Actor mo) { return InRoom(mo) && mo.pos.y < WR_Y2 - DEEP_IN; }
	bool InCell(Actor mo) { return Inside(mo.pos, CELL_X1, CELL_Y1, CELL_X2, CELL_Y2); }
	bool OnHallFloor(Actor mo) { return Inside(mo.pos, PH_X1, PH_Y1, PH_X2, PH_Y2) && mo.pos.z < 0.5; }
	bool PorterAlive() { return porter && porter.health > 0; }
	AjarFrame Frame(int id) { let h = H(); return h ? h.FindFrame(id) : null; }
	clearscope bool LeafIn(int id) { return leaf && leaf.frame && leaf.frame.args[0] == id; }

	override void WorldLoaded(WorldEvent e)
	{
		if (!ThinkerIterator.Create("AjarGatePorter").Next()) return;      // not the prologue's map
		active = true;
		knockAt = -1;
		AjarPassHandler.WaitForBegin();                                   // the pass begins at the drop (Landed)
	}

	override void WorldUnloaded(WorldEvent e) { unloading = true; }

	void Init()
	{
		ready = true;
		porter = AjarGatePorter(ThinkerIterator.Create("AjarGatePorter").Next());
		let h = H();
		leaf = h ? h.DoorOf(BROWN) : null;
		if (leaf) leaf.staff = true;
		lamp = AjarLodgeLamp(ThinkerIterator.Create("AjarLodgeLamp").Next());
		clock = Actor(ThinkerIterator.Create("Map29Clock").Next());
		let c = Map29Clock(clock);
		if (c) c.Show(48);          // 11.45 (Map29.MinuteOf(48)): the Institute's clocks stopped at that minute; this one
		                            // still ticks (PLAN.md, "Every stopped clock at 11:45")
	}

	override void WorldTick()
	{
		if (!active) return;
		if (!ready) Init();
		let mo = players[consoleplayer].mo;
		if (!mo || !leaf) return;
		int t = level.maptime;
		if (!been && InCell(mo))
		{
			been = true;
			greenAt = t;
			if (lamp) lamp.Go();
		}
		if (!landed && OnHallFloor(mo)) Land(mo);
		if (!PorterAlive() && returnAt && t >= returnAt && (t - returnAt) % 35 == 0) SendAnother();
		Round(mo, t);
		// the clock in the waiting room ticks while the porter carries the leaf
		if (clock && stage == ST_TOII && PorterAlive() && (t - offAt) % 35 == 0) clock.A_StartSound("ajar/tick", CHAN_AUTO, 0, 1.0, ATTN_NORM);
	}

	// --- the round (tools/puzzle19pro.py, Round.world) ---------------------------------------------------------------
	int HangTime() { return knockAt >= 0 ? min(FIRST_HANG, knockAt + AFTER_KNOCK) : FIRST_HANG; }

	void Round(Actor mo, int t)
	{
		if (!PorterAlive()) return;
		if (porter.Walking()) { porter.WalkStep(); return; }
		switch (stage)
		{
		case ST_START:
			if (t >= HangTime())
			{
				porter.Work(Frame(FRAME_I));
				HangIn(FRAME_I);
				hungIAt = t;
				stage = ST_ATI;
			}
			break;
		case ST_ATI:
			if (!AtPost(1)) { RouteTo(1); break; }
			if (been && Deep(mo))
			{
				stage = ST_WORK;
				workT = 0;
				porter.Work(Frame(FRAME_I));
			}
			break;
		case ST_WORK:
			if (++workT < WORK) break;
			// the very tic the leaf comes off: is he well inside now?
			if (Deep(mo))
			{
				TakeFrom(FRAME_I);
				offAt = t;
				workT = 0;
				stage = ST_TOII;
				porter.Route(6, 7, 2, 7, 3);
			}
			else
			{
				rechecks++;
				stage = ST_ATI;
			}
			break;
		case ST_TOII:
			if (!AtPost(3)) { RouteTo(3); break; }
			if (workT < WORK) { if (workT++ == 0) porter.Work(Frame(FRAME_II)); break; }
			HangIn(FRAME_II);
			hungIIAt = t;
			stage = ST_ATII;
			break;
		case ST_ATII:
			if (!AtPost(3)) RouteTo(3);
			else porter.Face(Frame(FRAME_II));
			break;
		}
	}

	bool AtPost(int k) { Actor s = Spot(k); return s && (porter.pos.xy - s.pos.xy).Length() < 1; }

	void RouteTo(int k)
	{
		// from wherever it stands (the staff door, the strip) by the walk's corners
		if (k == 1) porter.Route(7, 6, 1);
		else porter.Route(3);
		workT = 0;
	}

	// The porter's moves on the frames: the leaf off its back into frame `id`, and out of frame I onto its back. The same
	// calls the game's thief makes (AjarHandler.Hang, Unhang, PlaySet, PlayTake), without its words.
	void HangIn(int id)
	{
		let h = H();
		AjarFrame f = Frame(id);
		if (!h || !f || f.door || !leaf) return;
		if (porter && porter.loot == leaf) porter.loot = null;
		h.Hang(leaf, f);
		h.PlaySet(porter ? Actor(porter) : Actor(f));
	}

	void TakeFrom(int id)
	{
		let h = H();
		AjarFrame f = Frame(id);
		if (!h || !f || f.door != leaf) return;
		h.Unhang(f);
		porter.loot = leaf;
		h.PlayTake(porter);
	}

	// --- his knock on the shut face (AjarLodgeKnocker, by the face's mouth line) ---------------------------------
	void Knock(Actor by)
	{
		if (leaf && leaf.frame) return;          // the face is open: nothing to knock on
		knocks++;
		let k = level.CreateActorIterator(KNOCK_TID).Next();
		if (k) k.A_StartSound("ajar/knock", CHAN_AUTO, 0, 1.0, ATTN_NORM);
		if (knockAt < 0 && stage == ST_START) knockAt = level.maptime;
	}

	// --- the porter killed (AjarGatePorter's Death state) -------------------------------------------------------------
	void PorterDied(AjarGatePorter p)
	{
		if (p != porter) return;
		deaths++;
		deadAt = level.maptime;
		returnAt = deadAt + COMES_AFTER;
		if (p.loot)
		{
			// killed with the leaf on its back: it is hung in its own frame, II (MAP16's rule)
			HangIn(FRAME_II);
			hungIIAt = level.maptime;
			stage = ST_ATII;
		}
		else if (stage == ST_WORK) stage = ST_ATI;          // killed at the hinges: the leaf still hangs in I
		p.Halt();
		let h = H();
		if (h) h.Say("The porter is down.\nAnother will come before long.");
	}

	// another porter out of the staff door, the same class; it goes on with the round where it stood
	void SendAnother()
	{
		Actor d = Spot(4);
		if (!d) return;
		let p = AjarGatePorter(Actor.Spawn("AjarGatePorter", d.pos, ALLOW_REPLACE));
		if (!p) return;
		for (int i = 0; i < 5; i++) p.args[i] = porter ? porter.args[i] : 0;
		p.args[0] = 0;
		p.angle = d.angle;
		if (!p.TestMobjLocation()) { p.Destroy(); return; }
		p.A_StartSound("doors/dr1_open", CHAN_AUTO);
		porter = p;
		returnAt = 0;
		returns++;
		workT = 0;
		if (stage == ST_START || stage == ST_WORK) stage = LeafIn(FRAME_I) ? ST_ATI : ST_ATII;
	}

	// --- the drop: the pass begins --------------------------------------------------------------------------------
	void Land(Actor mo)
	{
		landed = true;
		landedAt = level.maptime;
		AjarPassHandler.Begin(mo);
		let paper = AjarPaper(EventHandler.Find("AjarPaper"));
		if (paper) paper.Intro();
		LevelLocals.MakeAutoSave();
		saved = true;
	}

	// The smoke runs of MAP19 begin past the prologue (PaperTest, modes 1 to 7, at its tic 1): the round to its end by the
	// porter's own moves (the leaf hung in I, taken down, hung in II; the porter at its post), and he lands on START by
	// the drop's own call.
	static void SkipPrologue(Actor mo)
	{
		let l = Get();
		if (!l || !l.active || l.landed) return;
		if (!l.ready) l.Init();
		if (!l.leaf || !l.porter) return;
		l.been = true;
		if (l.lamp) l.lamp.Go();
		if (l.stage == ST_START) { l.HangIn(FRAME_I); l.hungIAt = level.maptime; }
		if (l.LeafIn(FRAME_I)) { l.TakeFrom(FRAME_I); l.offAt = level.maptime; }
		Actor s = l.Spot(3);
		if (s) { l.porter.SetOrigin(s.pos, false); l.porter.angle = s.angle; }
		l.HangIn(FRAME_II);
		l.hungIIAt = level.maptime;
		l.stage = ST_ATII;
		l.porter.Halt();
		Actor st = l.Spot(5);
		if (st) mo.SetOrigin(st.pos, false);
		mo.angle = st ? st.angle : 90;
		mo.pitch = 0;
		mo.vel = (0, 0, 0);
		l.Land(mo);
	}
}

// The gate lodge's porter: a thief (its look, its pack with the leaf on its back, AjarThief.Dress) whose every move is the
// round's (AjarLodge.Round). Thing args as a thief's: args[0] the colour on its back (BROWN), args[2] its own frame (II).
class AjarGatePorter : AjarThief
{
	Array<int> legs;           // the MapSpots (AjarLodge.SPOT0 + k) still to walk to; at 2, the desk, a stop
	int pause;

	Default
	{
		-COUNTKILL               // not in the level's kills
	}
	States
	{
	Spawn:
		VILE A 4;
		Loop;
	Walk:
	WalkLoot:
		VILE AABBCCDDEEFF 3;
		Loop;
	Work:                      // at the hinges, arms up (AjarThief's Work)
		VILE G 5;
		VILE H 5;
		VILE I 25;
		Goto Spawn;
	Death:
		VILE Q 6 A_Scream();
		VILE R 5;
		VILE S 5 A_NoBlocking();
		VILE TUVWXY 5;
		VILE Z -1;
		Stop;
	}

	bool Walking() { return legs.Size() > 0 || pause > 0; }

	void Route(int a, int b = 0, int c = 0, int d = 0, int e = 0)
	{
		legs.Clear();
		if (a) legs.Push(a);
		if (b) legs.Push(b);
		if (c) legs.Push(c);
		if (d) legs.Push(d);
		if (e) legs.Push(e);
		pause = 0;
		SetStateLabel("Walk");
	}

	void Halt()
	{
		legs.Clear();
		pause = 0;
		vel = (0, 0, 0);
		if (health > 0) SetStateLabel("Spawn");
	}

	void Face(Actor a) { if (a) angle = AngleTo(a); }

	void Work(Actor at)
	{
		Face(at);
		A_StartSound("misc/chat2", CHAN_BODY);
		SetStateLabel("Work");
	}

	void WalkStep()
	{
		if (pause > 0)
		{
			if (--pause == 0)
			{
				if (legs.Size()) SetStateLabel("Walk"); else SetStateLabel("Spawn");
			}
			return;
		}
		Actor s = level.CreateActorIterator(AjarLodge.SPOT0 + legs[0]).Next();
		if (!s) { legs.Delete(0); return; }
		Vector2 d = s.pos.xy - pos.xy;
		double len = d.Length();
		if (len <= AjarLodge.STEP)
		{
			SetOrigin((s.pos.xy, pos.z), true);
			int k = legs[0];
			legs.Delete(0);
			if (k == 2)                                  // at its desk: a stop, facing it
			{
				angle = s.angle;
				pause = AjarLodge.STAMP;
				SetStateLabel("Work");
				return;
			}
			if (!legs.Size()) { angle = s.angle; SetStateLabel("Spawn"); }
			return;
		}
		angle = VectorAngle(d.x, d.y);
		SetOrigin((pos.xy + d / len * AjarLodge.STEP, pos.z), true);
	}

	// killed: the round hears of it at once (the leaf on its back is hung in II the same tic)
	override void Die(Actor source, Actor inflictor, int dmgflags, Name MeansOfDeath)
	{
		let l = AjarLodge.Get();
		if (l) l.PorterDied(self);
		loot = null;
		Super.Die(source, inflictor, dmgflags, MeansOfDeath);
	}

	override void OnDestroy()
	{
		// destroyed alive with the leaf on its back (a test's clearing out): the leaf to its frame, as at its death
		let l = AjarLodge.Get();
		if (loot && l && !l.unloading && l.porter == self) l.HangIn(AjarLodge.FRAME_II);
		loot = null;
		Super.OnDestroy();
	}
}

// The inspection lamp over the cell's glass (tools/gfx_lodge.py, AJ9P): red until he first stands in the cell, then green.
class AjarLodgeLamp : Actor
{
	bool green;

	Default
	{
		Radius 4;
		Height 20;
		Scale 0.5;
		+NOGRAVITY +NOBLOCKMAP +NOTELEPORT +DONTSPLASH +NOINTERACTION
	}
	States
	{
	Spawn:
		AJ9P A -1 Bright;
		Stop;
	Green:
		AJ9P B -1 Bright;
		Stop;
	}

	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		A_AttachLight('lamp', DynamicLight.PointLight, 0xFF3020, 48, 48, 0, (0, 0, 10));
	}

	void Go()
	{
		if (green) return;
		green = true;
		SetStateLabel("Green");
		A_AttachLight('lamp', DynamicLight.PointLight, 0x30FF60, 48, 48, 0, (0, 0, 10));
		A_StartSound("ajar/stamp", CHAN_AUTO, 0, 1.0, ATTN_NORM);
	}
}

// Where his USE on BROWN's shut face goes (the face's mouth line: Thing_Activate on this thing's tid): a knock.
class AjarLodgeKnocker : Actor
{
	Default
	{
		Radius 4;
		Height 8;
		+NOGRAVITY +NOBLOCKMAP +INVISIBLE +NOTELEPORT +NOINTERACTION
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}

	override void Activate(Actor activator)
	{
		let l = AjarLodge.Get();
		if (l) l.Knock(activator);
	}
}
