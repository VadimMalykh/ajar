// MAP25's theatre THEN, YELLOW and the machine's second key (tools/map_opendoor_theatre.py; PLAN.md "MAP25, second
// version, part A: YELLOW's trip to the theatre (2026-11-30)", "MAP25: the theatre without notices" and, what stands
// now, "MAP25: the field trials room and the crew's job (2026-11-30)"). The theatre is a part of MAP03 at MAP03's
// coordinates + (DX, 0), reached THEN from the porter's lodge by the porter's door: a turnstile (a squeeze: empty hands
// only), the Institute's field trials room, and in its row of test doorways the theatre's, portal A, the only one
// switched on, one way, down into the theatre's lighting booth. No notice explains anything. The machine's desk THEN
// has two key switches, the second empty (ledger25.zs: its shutter); the second key is signed out from the porter's
// key board (its empty hook carries a card with the masks) and lies on the fitting crew's toolbox in the booth. The booth is shut (its door does
// not open THEN), YELLOW leans in it beside its new frame 145, the theatre's only frame: the only way out is YELLOW
// hung there and walked through to the gods; from the gods down to the stalls, and home by the office room's portal
// B, one way, to the trials room.
//   AjarHallKey (20237): the machine's second key, a room key of its own (on the HUD as the room keys are); no gravity:
//     it lies on the toolbox's lid (its thing's height)
//   AjarTheatre (20236): args[0] 0, the watcher: says what the turnstile does with a door in hand (StileTick); 1, the
//     bolt's voice: the booth's door from the gods (Thing_Activate from its line there), "Bolted on the far side.";
//     2, the lock's: the same door from inside, "Locked." Nothing is said when YELLOW is hung.
//   AjarTrialsProp (20238), AjarTrialsLeaf (20239, a wall sprite), AjarTrialsLamp (20240, lit): the trials room's and
//     the booth's things, scenery only (sprite AJQT, args[0] its frame: map_opendoor_theatre.PROPS)
//   AjarTheatreTrip: MAP25 MODE=9 (tools/smoke_MAP25_9.cfg), the trip by script, each stage checked (Run); its
//     part from THEN's lodge to home again (Trip) is MODE=1's step 5b too (map25.zs WayThrough)

class AjarHallKey : AjarKey      // the machine's second key: the desk's second switch THEN (ledger25.zs AjarLedgerSay 3)
{
	Default
	{
		Inventory.PickupMessage "The machine's second key.";
		Inventory.Icon "AJKIH";
		Scale 1.5;
		+NOGRAVITY
	}
	States { Spawn: AJKH A -1 Bright; Stop; }
}

class AjarTheatre : Actor
{
	const BOOTH = 145;          // the booth's frame (map_opendoor_theatre.FRAMES)
	const YELLOW_C = 4;        // YELLOW's colour
	const DX = 10240;           // the theatre: MAP03 + (DX, 0)
	const OFF = 6144;           // THEN is NOW + (OFF, 0)
	// the turnstile (NOW's coordinates; THEN + OFF): its line, its gap
	const STILE_X = -80; const GAP_Y0 = -7224; const GAP_Y1 = -7176;

	Default
	{
		+NOBLOCKMAP +NOGRAVITY +INVISIBLE +DONTSPLASH
		Radius 1;
		Height 1;
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}

	static AjarHandler Handler() { return AjarHandler(EventHandler.Find("AjarHandler")); }

	static AjarDoor Yellow()
	{
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next())) if (d.args[1] == YELLOW_C && !d.IsOld()) return d;
		return null;
	}

	static AjarTheatre Of(int kind)
	{
		let it = ThinkerIterator.Create("AjarTheatre");
		AjarTheatre a;
		while (a = AjarTheatre(it.Next())) if (a.args[0] == kind) return a;
		return null;
	}

	// YELLOW hangs in the lighting booth's frame.
	static bool YellowHung()
	{
		let h = Handler();
		AjarFrame f = h ? h.FindFrame(BOOTH) : null;
		return f && f.door && !f.door.IsOld() && f.door.Colour() == YELLOW_C;
	}

	// YELLOW leans where it was put, in the booth (not taken yet).
	static bool Leaning() { AjarDoor y = Yellow(); return y && !y.frame && !y.carried; }

	// The machine's second key where it lies (on the toolbox in the booth), or null once taken.
	static Inventory HallKeyThing()
	{
		let it = ThinkerIterator.Create("AjarHallKey");
		Inventory k;
		while (k = Inventory(it.Next())) if (!k.owner) return k;
		return null;
	}

	// The tour (map25.zs Views) and MODE=10: YELLOW hung in the booth's frame, where it stays, and the machine hall's
	// key in the player's hands (its thing gone from the toolbox).
	static void TourHang()
	{
		let h = Handler();
		AjarDoor y = Yellow();
		AjarFrame f = h ? h.FindFrame(BOOTH) : null;
		if (h && y && f && !f.door && !y.frame && !y.carried) h.Hang(y, f);
		PlayerPawn mo = players[consoleplayer].mo;
		if (mo && !mo.FindInventory("AjarHallKey"))
		{
			let it = ThinkerIterator.Create("AjarHallKey");
			Inventory k;
			while (k = Inventory(it.Next())) if (!k.owner) k.Destroy();
			mo.GiveInventory("AjarHallKey", 1);
		}
	}

	// The turnstile at the Institute's end (the squeeze stops a carried door there; its own words, ajar.zs Squeeze,
	// need the engine's BlockingLine, which a player walking straight in does not leave, so the watcher says it here).
	int stileSaid;
	void StileTick(AjarHandler h, PlayerPawn mo)
	{
		if (!h.carried || level.maptime - stileSaid < 105 && stileSaid) return;
		double x = mo.pos.x - (OFF + STILE_X);
		if (abs(x) > mo.radius + 8 || mo.pos.y < GAP_Y0 - 8 || mo.pos.y > GAP_Y1 + 8) return;
		stileSaid = level.maptime;
		h.Say("No doors through the turnstile.\nThe " .. h.carried.Label() .. " door would have to stay behind.");
	}

	static bool InGods(Actor mo) { return mo.pos.x > DX - 448 && mo.pos.x < DX && mo.pos.y > 128 && mo.pos.y < 768 && mo.pos.z < 300 && mo.pos.z > 200; }
	static bool InBooth(Actor mo) { return mo.pos.x > DX - 720 && mo.pos.x < DX - 464 && mo.pos.y > 320 && mo.pos.y < 576 && mo.pos.z < 300 && mo.pos.z > 200; }

	void Watch()
	{
		let h = Handler();
		PlayerPawn mo = players[consoleplayer].mo;
		if (!h || !mo) return;
		StileTick(h, mo);
	}

	override void Tick()
	{
		Super.Tick();
		if (args[0] == 0) Watch();
	}

	override void Activate(Actor activator)
	{
		let h = Handler();
		if (!h || args[0] < 1) return;
		h.Say(args[0] == 1 ? "Bolted on the far side." : "Locked.");
		if (activator) activator.A_StartSound("*usefail", CHAN_AUTO);
	}
}

// The trials room's and the booth's things (map_opendoor_theatre.py PROPS): scenery only, not solid, not shot, no
// special; args[0] the frame of AJQT (tools/gfx_theatre25.py draws them).
class AjarTrialsProp : Actor
{
	Default
	{
		Radius 8;
		Height 16;
		+NOBLOCKMAP
		+NOGRAVITY
		+DONTSPLASH
		+NOTAUTOAIMED
		+NOINTERACTION
	}
	States { Spawn: AJQT A -1; Stop; }
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		frame = clamp(args[0], 0, 25);
	}
}

class AjarTrialsLeaf : AjarTrialsProp      // a door leaf waiting on the rack: the leaf's picture, flat to its angle
{
	Default { +WALLSPRITE }
}

class AjarTrialsLamp : AjarTrialsProp      // the model's lamp at the theatre: lit (args[0] 8, its own frame I)
{
	States { Spawn: AJQT I -1 Bright; Stop; }
}

// PINK's store THEN (map_opendoor_theatre.py issue_store; PLAN.md, "PINK's store THEN, a rough version to play"): its
// shutter, a long cause (0 up, the start; 1 down) worked by the handle in the trials room alone. It says what was done,
// as MAP22's kiosk's (map22.zs SayCauses). It never shuts the player in: pulled down and run under, it goes up again.
// PINK is not in MAP25, so its far side here is emptied once, as MAP22's ShutFars: a wall with the shut door's face.
class AjarStoreShutter : AjarThenCause
{
	const PINK_FAR = 226;                                          // far_id(PINK) + THEN_ID
	// (THEN's coordinates) from the face of the shutter to the store's far wall
	const X0 = 7024; const X1 = 7488; const Y0 = -7264; const Y1 = -6880;
	bool farShut;
	int saidOf;
	AjarStorePart box;                                             // the switch box on the trials room's wall
	static bool Inside(Actor mo) { return mo.pos.x > X0 - mo.radius && mo.pos.x < X1 && mo.pos.y > Y0 && mo.pos.y < Y1; }
	override void Tick()
	{
		Super.Tick();
		let th = AjarThenHandler.Get();
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!th || !th.ready || !h) return;
		if (!farShut) { farShut = true; h.Link(PINK_FAR, 0, "AJDR6"); }
		let mo = players[consoleplayer].mo;
		if (setting == 1 && mo && Inside(mo)) th.SetCause(self, 0, mo);
		if (!box) box = AjarStorePart.Handle();
		if (box) box.Show(setting ? AjarStorePart.ARM_DOWN : AjarStorePart.ARM_UP);
		if (timesSet == saidOf) return;
		saidOf = timesSet;
		h.Say(setting == 1 ? "The store's shutter was pulled down.\nForty years on, it is still down." : "The store's shutter was left up.");
	}
}

// What stands in PINK's store, and its shutter's handle, models (tools/gfx_storefit.py, src/modeldef.txt; placed by
// tools/ajarmap.py store_fit and map_opendoor_theatre.py issue_store): nothing to touch; solid by the unseen
// AjarEve27Solid's under them (the handle not at all: the USE goes to the wall behind it).
//   args[0]  THEN (MAP25): 0 the goods rack, 1, 2 three lockers; NOW (MAP03 to MAP06): 3, 4, 5 the same, forty years on;
//            6 the switch box in the trials room, its arm up, 7 down (AjarStoreShutter shows which)
class AjarStorePart : Actor
{
	const ARM_UP = 6;
	const ARM_DOWN = 7;
	Default
	{
		Radius 8;
		Height 8;
		RenderRadius 200;
		+NOINTERACTION +NOBLOCKMAP +NOGRAVITY +DONTSPLASH +NOTELEPORT
	}
	States
	{
	Spawn:
		AJSG ABCDEFGHI 0;
	Stand:
		AJSG # -1;
		Stop;
	}
	void Show(int k) { frame = clamp(k, 0, 8); }
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		SetStateLabel("Stand");
		Show(args[0]);
	}
	static AjarStorePart Handle()
	{
		let it = ThinkerIterator.Create("AjarStorePart");
		AjarStorePart p;
		while (p = AjarStorePart(it.Next())) if (p.args[0] == ARM_UP) return p;
		return null;
	}
}

// MAP25 MODE=9: the trip. At the start nothing extra on the HUD, YELLOW leaning in the booth, one frame in the
// theatre (the booth's), nothing nailed up, no picture of a door, no notice anywhere; the machine's second key on the
// crew's toolbox in the booth, none on the stage; the trials room: its row of six test doorways, portal A lit, the
// others dark, four leaves on the rack and none of them a door (no AjarDoor in the room), the model's one lit lamp;
// NOW the lodge's wall where the porter's door is THEN shut. THEN by the clocked door in 101; the machine hall's doors
// stand open, the shutter is down over the machine's frame; the turnstile refuses the clocked door carried THEN (hung back in 121); the porter's key
// board: USE on it does nothing. Then Trip(first): the turnstile with empty hands; in the trials room the dark
// doorways do not let the player through, nor the rack's rail, nor the model's table; portal A down into the booth, no
// way back up to it, the booth's door "Locked.", the key taken from the toolbox, YELLOW taken and hung in 145, nothing
// said; out through it into the gods, the booth's door bolted from there; the gods' drop, the stalls, the foyer, the
// office's door, portal B into the trials room: set down on the room's floor before the arrivals gate's pane, facing
// the room; portal B one way (the office's end a portal onto the gate's mouth, the mouth none of its own), the pane
// stops the player walking into it, USE on it says and does nothing; across the room, the turnstile, home (the stage
// not visited). Then, the key in hand, the shutter is still down (the desk's keys are not turned). A second trip:
// portal A again, YELLOW
// taken down (no way out with it: the door locked, the sill too high), hung again, out through it. Then the cut rooms
// (Rooms, 2026-12-02): the cloakroom by its door, the bar, the door at the foot of the circle's stairs from both sides,
// the circle, its gap's drop, scripted runs from the circle and from the stage and the backstage corridor, round the
// north leg into the corridor, the green room, the dressing rooms' doors shut, GREEN's far side in the flies dead, the
// nook no secret, the office's desk; no monster, no pick-up, no secret sector in the theatre.
class AjarTheatreTrip play
{
	const DX = 10240;           // AjarTheatre.DX
	const OFF = 6144;           // OpenDoorTest.OFF
	const KEY_X = -520; const KEY_Y = 404; const KEY_Z = 12;     // map_opendoor_theatre.HALL_KEY_AT, HALL_KEY_Z
	// the trials room (NOW's coordinates: THEN + OFF), map_opendoor_theatre.TRIALS; its row of doorways at ROW_Y, the
	// k-th centred at 64 + 128 k (the theatre's, portal A, k = 2); portal B's end in the east wall
	const TX0 = -80; const TY0 = -7648; const TX1 = 848; const TY1 = -7008;
	const ROW_Y = -7008;
	const RACK_Y = -7584; const TABLE_Y1 = -7232;
	// the arrivals gate (map_opendoor_theatre.GATE, GATE_DEEP, GATE_ID): its mouth on the east wall, the pane behind it
	const GATE_Y0 = -7360; const GATE_Y1 = -7296; const GATE_DEEP = 24; const GATE_ID = 152; const OFFICE_B = 252;

	static double X(double x) { return x + DX; }
	static bool Inside(Actor mo, double x1, double y1, double x2, double y2)
	{
		return mo.pos.x > X(x1) && mo.pos.x < X(x2) && mo.pos.y > y1 && mo.pos.y < y2;
	}
	static bool HasKey(Actor mo) { return mo.FindInventory("AjarHallKey") != null; }
	static bool InTrials(OpenDoorTest t, Actor mo)
	{
		return t.InThen(mo) && mo.pos.x > OFF + TX0 && mo.pos.x < OFF + TX1 && mo.pos.y > TY0 && mo.pos.y < TY1 && mo.pos.z < 1;
	}
	static double LeafTop(OpenDoorTest t) { return t.CZ(X(-456), 448); }
	static double RowX(int k) { return OFF + 64 + 128 * k; }

	// how many of the level's frames stand in the theatre
	static int TheatreFrames()
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarFrame");
		Actor f;
		while (f = Actor(it.Next())) if (f.pos.x > DX - 1500) n++;
		return n;
	}
	// a line wearing a texture whose name begins with one of `names` (the theatre's lines alone with `theatre`)
	static string LineWith(Array<String> names, bool theatre)
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (theatre && l.v1.p.x < DX - 1500) continue;
			for (int s = 0; s < 2; s++)
			{
				Side sd = l.sidedef[s];
				if (!sd) continue;
				for (int part = 0; part < 3; part++)
				{
					string n = TexMan.GetName(sd.GetTexture(part));
					for (int k = 0; k < names.Size(); k++)
						if (n.IndexOf(names[k]) == 0) return String.Format("line %d (%.0f,%.0f) %s special %d", i, l.v1.p.x, l.v1.p.y, n, l.special);
				}
			}
		}
		return "";
	}
	// what stands in the trials room: n things of `cls` (THEN)
	static int InRoom(OpenDoorTest t, class<Actor> cls)
	{
		int n = 0;
		let it = ThinkerIterator.Create(cls);
		Actor a;
		while (a = Actor(it.Next()))
			if (a.pos.x > OFF + TX0 && a.pos.x < OFF + TX1 + 64 && a.pos.y > TY0 && a.pos.y < TY1 + 64) n++;
		return n;
	}
	// the rack's leaves' frames, a bit each (J..M: 9..12)
	static int Leaves()
	{
		int s = 0;
		let it = ThinkerIterator.Create("AjarTrialsLeaf");
		Actor a;
		while (a = Actor(it.Next())) s |= 1 << a.frame;
		return s;
	}
	// doors in the trials room that a player could take (not the two doorways' fixed leaves: args[3] 1)
	static int LooseDoors(OpenDoorTest t)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next()))
			if (d.args[3] != 1 && d.pos.x > OFF + TX0 && d.pos.x < OFF + TX1 + 64 && d.pos.y > TY0 && d.pos.y < TY1 + 64) n++;
		return n;
	}

	static void Run(OpenDoorTest t, Actor mo)
	{
		AjarDoor y = AjarTheatre.Yellow();
		AjarFrame booth = t.F(AjarTheatre.BOOTH);
		if (t.At())
		{
			t.Check("thTheatreThen", t.th.when.InThen((X(0), 1300)) && t.FZ(X(-500), 1500) == 0 && t.FZ(X(-600), 448) == 224
				&& t.FZ(X(-224), 448) == 224 && t.FZ(X(1500), 320) == 64 && t.FZ(X(1300), 768) == 64 && t.FZ(X(-256), 1880) == 0
				&& t.CZ(X(-600), 448) == 400,
				String.Format("foyer %.0f booth %.0f..%.0f gods %.0f stage %.0f trap %.0f office %.0f", t.FZ(X(-500), 1500), t.FZ(X(-600), 448),
				t.CZ(X(-600), 448), t.FZ(X(-224), 448), t.FZ(X(1500), 320), t.FZ(X(1300), 768), t.FZ(X(-256), 1880)));
			t.Check("thNothingOnTheHud", AjarStatusBar.KeyIcons(mo) == "" && !HasKey(mo), AjarStatusBar.KeyIcons(mo));
			t.Check("thYellowInTheBooth", y && AjarTheatre.Leaning() && booth && !booth.door && AjarTheatre.InBooth(y),
				y ? String.Format("YELLOW at (%.0f,%.0f)", y.pos.x - DX, y.pos.y) : "no YELLOW");
			t.Check("thOneFrame", booth && !t.F(141) && !t.F(144) && TheatreFrames() == 1, String.Format("frames in the theatre %d", TheatreFrames()));
			t.Check("thBoothDoorShut", LeafTop(t) <= 224, String.Format("leaf %.0f", LeafTop(t)));
			Array<String> old;
			old.Push("AJNB"); old.Push("AJ3P"); old.Push("AJPA"); old.Push("AJPB");
			string s = LineWith(old, true);
			t.Check("thNothingNailedNoPictures", s == "", s);
			Array<String> gone;
			gone.Push("AJ6TB"); gone.Push("AJ6TP"); gone.Push("AJ6TY"); gone.Push("AJ6TF"); gone.Push("AJ6TW"); gone.Push("AJ6TK");
			gone.Push("AJ6TM"); gone.Push("AJ6TL"); gone.Push("AJ6TU"); gone.Push("AJ6TD"); gone.Push("AJ6TA"); gone.Push("AJ6TC");
			gone.Push("AJ6TV");
			s = LineWith(gone, false);
			t.Check("thNoNoticesNoSigns", s == "", s);
			// the key: on the crew's toolbox in the booth, none on the stage; the stage's ghost light its own pool
			Inventory k = AjarTheatre.HallKeyThing();
			t.Check("thKeyOnTheToolbox", k && AjarTheatre.InBooth(k) && abs(k.pos.x - X(KEY_X)) < 1 && abs(k.pos.y - KEY_Y) < 1
				&& abs(k.pos.z - (224 + KEY_Z)) < 1,
				k ? String.Format("the key at (%.0f,%.0f,%.0f)", k.pos.x - DX, k.pos.y, k.pos.z) : "no key");
			t.Check("thNoKeyOnTheStage", t.Light(X(1472), 320) >= 180 && t.Light(X(1300), 600) <= 140,
				String.Format("the ghost light's pool %d, the stage %d", t.Light(X(1472), 320), t.Light(X(1300), 600)));
			// the trials room: portal A lit, the others dark; the rack's four leaves are no doors; the model's one lit lamp
			t.Check("thTrialsRoom", t.Light(RowX(2), ROW_Y + 8) >= 232 && t.Light(RowX(1), ROW_Y + 8) <= 120 && t.Light(RowX(0), ROW_Y + 8) <= 120
				&& LooseDoors(t) == 0 && InRoom(t, "AjarTrialsLeaf") == 4 && Leaves() == 0x1E00 && InRoom(t, "AjarTrialsLamp") == 1
				&& t.CZ(RowX(0), ROW_Y + 8) == 96,
				String.Format("lights A %d dark %d %d; loose doors %d, leaves %d (frames %x), lit lamps %d", t.Light(RowX(2), ROW_Y + 8),
				t.Light(RowX(1), ROW_Y + 8), t.Light(RowX(0), ROW_Y + 8), LooseDoors(t), InRoom(t, "AjarTrialsLeaf"), Leaves(),
				InRoom(t, "AjarTrialsLamp")));
			Array<String> board;
			board.Push("AJ6QK");
			s = LineWith(board, false);
			t.Check("thKeyBoardThen", s.IndexOf("-7248") > 0 && s.IndexOf("special 0") > 0, s);
			t.Pose(mo, -260, -7200, 0);                       // NOW: the lodge's east wall where the door is THEN
			t.WalkTo(-40, -7200);
		}
		if (t.End(60))
		{
			t.Keys();
			t.Check("thLodgeDoorShutNow", !t.InThen(mo) && mo.pos.x < -160 && mo.pos.x > -200, t.Where(mo));
			t.clocked.Used(mo);                               // THEN by the clocked door, as MODE=1
			t.Pose(mo, -1552, -7408, 270);
			t.PressUse(mo);
		}
		if (t.At()) { t.Check("thClockedIn101", t.clocked.frame == t.F(101), t.Said()); t.ToThen(mo); }
		// the machine hall's doors THEN: standing open; the shutter down over the machine's frame
		if (t.End(30)) { t.Keys(); t.Check("thDoorsThenOpen", t.GateOpen() && t.ShutterDown() && !HasKey(mo), String.Format("the doors THEN %.0f; ", t.CZ(OFF + 424, OpenDoorTest.DOOR_Y)) .. t.MachineState()); }
		// the turnstile refuses a carried door: the clocked door down THEN from 121, in the lodge, into the gap; back
		if (t.At()) { t.Keys(); t.Pose(mo, OFF - 1552, -7408, 270); t.PressUse(mo); }
		if (t.End(5)) { t.Check("thClockedCarriedThen", t.h.carried == t.clocked && t.InThen(mo), t.Said()); t.Pose(mo, OFF - 260, -7200, 0); t.WalkTo(OFF + 20, -7200); }
		if (t.End(70))
		{
			t.Keys();
			t.Check("thNoDoorThroughTheTurnstile", t.InThen(mo) && mo.pos.x < OFF - 80 && mo.pos.x > OFF - 160 && t.h.carried == t.clocked
				&& t.Said().IndexOf("No doors through the turnstile") >= 0, t.Where(mo) .. " " .. t.Said());
			t.Pose(mo, OFF - 1552, -7408, 270);
			t.PressUse(mo);
		}
		if (t.At()) t.Check("thClockedBackIn121", !t.h.carried && t.clocked.frame && t.shadow.frame, t.Said());
		// the porter's key board THEN: USE does nothing
		if (t.At()) { t.Pose(mo, OFF - 288, -7208, 270); t.h.said = ""; t.PressUse(mo); }
		if (t.End(10)) t.Check("thKeyBoardUseNothing", t.Said() == "" && !t.h.carried && !HasKey(mo) && t.InThen(mo), t.Said() .. " " .. t.Where(mo));
		Trip(t, mo, true);
		// home with the key: the shutter is still down until the desk's keys are turned (ledger25.zs, MODE=1 and 10)
		if (t.At()) t.Keys();
		if (t.End(60)) t.Check("thShutterDownWithTheKey", t.ShutterDown() && HasKey(mo) && t.GateOpen() && !AjarLedger.PanelLit(), t.MachineState());
		// a second trip: portal A again; YELLOW taken down: no way out with it; hung again, out through it
		if (t.At()) { t.Pose(mo, OFF - 260, -7200, 0); t.WalkTo(OFF + 20, -7200); }
		if (t.End(80)) { t.Keys(); t.Into(mo, RowX(2), ROW_Y - 52, 90); }
		if (t.End(60)) { t.Keys(); t.Check("thBoothAgain", AjarTheatre.InBooth(mo) && AjarTheatre.YellowHung(), t.Where(mo)); y.Used(mo); }
		if (t.End(5))
		{
			t.Check("thTakenDownAgain", t.h.carried == y && !AjarTheatre.YellowHung(), t.Said());
			t.Pose(mo, X(-490), 448, 0);
			t.PressUse(mo);
		}
		if (t.End(10)) { t.Check("thDoorLockedWithYellow", t.Said() == "Locked." && LeafTop(t) <= 224 && t.h.carried == y, t.Said()); t.Pose(mo, X(-576), 520, 90); t.WalkTo(X(-576), 700); }
		if (t.End(50)) { t.Keys(); t.Check("thNoWayOutWithYellow", AjarTheatre.InBooth(mo) && t.h.carried == y, t.Where(mo)); t.Pose(mo, X(-680), 448, 180); t.PressUse(mo); }
		if (t.At()) t.Check("thHungAgain", y.frame == booth && !t.h.carried, t.Said());
		if (t.End(5)) t.Into(mo, X(-700), 448, 180);
		if (t.End(40)) { t.Keys(); t.Check("thOutAgain", AjarTheatre.InGods(mo) && !t.h.carried && AjarTheatre.YellowHung(), t.Where(mo)); }
		Rooms(t, mo);
		if (t.At()) t.Done();
	}

	// --- the cut rooms (2026-12-02; PLAN.md "MAP25: the theatre's cut rooms (built 2026-12-02)") ------------------
	// MAP03's coordinates (the theatre's x = X(x)): the cloakroom and its door, the bar and its opening, the circle, its
	// stairs and the door at their foot (MAP03's 303), the stage's opening to the backstage corridor, the green room, the
	// dressing rooms' doors, GREEN's far side in the flies (dead) and the nook
	const CLOAK_X0 = -880; const CLOAK_Y0 = 1100; const CLOAK_X1 = -656; const CLOAK_Y1 = 1356;
	const BAR_X0 = 256; const BAR_Y0 = 1360; const BAR_X1 = 1024; const BAR_Y1 = 1680;
	const CIRC_X0 = 320; const CIRC_Y0 = 896; const CIRC_X1 = 1024; const CIRC_Y1 = 1088;
	const BACK_X0 = 1152; const BACK_Y0 = 960; const BACK_X1 = 2112; const BACK_Y1 = 1088;
	const GREEN_X0 = 2128; const GREEN_Y0 = 896; const GREEN_X1 = 2448; const GREEN_Y1 = 1152;
	const STALLS_X1 = 1024; const PIT_X1 = 1152; const ROW = 896;

	static bool InStalls(Actor mo) { return Inside(mo, 0, 0, STALLS_X1, ROW) && mo.pos.z <= 16; }
	static bool InStallsOrPit(Actor mo) { return Inside(mo, 0, 0, PIT_X1, ROW) && mo.pos.z <= 16; }
	static bool OnCircle(Actor mo) { return Inside(mo, CIRC_X0, CIRC_Y0, CIRC_X1, CIRC_Y1) && mo.pos.z >= 128; }
	static bool InBack(Actor mo) { return Inside(mo, BACK_X0, BACK_Y0, BACK_X1, BACK_Y1) && mo.pos.z == 64; }

	// the line whose two ends are (x1, y1) and (x2, y2), the theatre's coordinates
	static Line LineAt(double x1, double y1, double x2, double y2)
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if ((l.v1.p == (x1, y1) && l.v2.p == (x2, y2)) || (l.v1.p == (x2, y2) && l.v2.p == (x1, y1))) return l;
		}
		return null;
	}
	// a line id (1..999) that names the line `l`, or 0
	static int IdOf(Line l)
	{
		for (int id = 1; id < 1000; id++)
		{
			let it = level.CreateLineIdIterator(id);
			int i;
			while ((i = it.Next()) >= 0) if (level.lines[i] == l) return id;
		}
		return 0;
	}
	// what of MAP03 is not scenery and stands in the theatre: a monster, a pick-up lying there (not the machine's
	// second key, nor, since 2026-12-05, the cloakroom's backpack: BACKPACK_X, BACKPACK_Y), a secret sector
	// the cloakroom's backpack THEN, where MAP03 has it (tools/map_opendoor_theatre.py BACKPACK_AT; Vadim, 2026-12-05:
	// "it's always here on other maps")
	const BACKPACK_X = -840; const BACKPACK_Y = 1320;
	static bool IsTheBackpack(Actor a)
	{
		return a is "Backpack" && abs(a.pos.x - X(BACKPACK_X)) < 1 && abs(a.pos.y - BACKPACK_Y) < 1;
	}
	static int Backpacks()
	{
		int n = 0;
		let it = ThinkerIterator.Create("Backpack");
		Actor a;
		while (a = Actor(it.Next())) if (a.pos.x > DX - 1500 && !Inventory(a).owner) n += IsTheBackpack(a) ? 1 : 100;
		return n;
	}
	static string NotScenery()
	{
		string s = "";
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (a.pos.x < DX - 1500) continue;
			let inv = Inventory(a);
			if (a.bIsMonster || (inv && !inv.owner && !(inv is "AjarHallKey") && !IsTheBackpack(a)))
				s = s .. String.Format("%s (%.0f,%.0f) ", a.GetClassName(), a.pos.x - DX, a.pos.y);
		}
		for (int i = 0; i < level.sectors.Size(); i++)
		{
			Sector sec = level.sectors[i];
			if (sec.centerspot.x > DX - 1500 && (sec.isSecret() || sec.wasSecret()))
				s = s .. String.Format("secret sector %d (%.0f,%.0f) ", i, sec.centerspot.x - DX, sec.centerspot.y);
		}
		return s;
	}

	// a scripted run: from (x, y) facing `ang`, forward at a run and strafing `strafe` (OpenDoorTest.SIDEKEY: right; -:
	// left; 0 none), for `tics`; then `ok` is checked where the player is (Runs below)
	static void RunFrom(OpenDoorTest t, Actor mo, double x, double y, double ang, int strafe)
	{
		t.Pose(mo, X(x), y, ang);
		t.Keys(OpenDoorTest.RUNKEY, 0, strafe);
	}

	// MODE=9's last part: the cut rooms walked, their doors, the circle's drop, the scripted runs, the dead recess
	static void Rooms(OpenDoorTest t, Actor mo)
	{
		// nothing of MAP03 that is not scenery: no monster, no pick-up, no secret sector anywhere in the theatre
		if (t.At()) { string s = NotScenery(); t.Check("thNoPickupNoMonsterNoSecret", s == "", s); }
		// the cloakroom, by its door from the foyer (an ordinary door: shut, opened by USE, walked through)
		if (t.At()) { t.Keys(); t.Pose(mo, X(-600), 1228, 180); t.Check("thCloakDoorShut", t.CZ(X(-648), 1228) <= 0, String.Format("leaf %.0f", t.CZ(X(-648), 1228))); t.PressUse(mo); }
		if (t.End(45)) { t.Check("thCloakDoorOpens", t.CZ(X(-648), 1228) >= 96, String.Format("leaf %.0f", t.CZ(X(-648), 1228))); t.WalkTo(X(-780), 1228); }
		if (t.End(60)) { t.Keys(); t.Check("thIntoTheCloakroom", Inside(mo, CLOAK_X0, CLOAK_Y0, CLOAK_X1, CLOAK_Y1) && mo.pos.z == 0, t.Where(mo)); }
		// the backpack lies there, as on MAP03 (the one thing to take in the theatre), and is taken
		if (t.At()) { t.Check("thCloakroomBackpack", Backpacks() == 1 && !mo.FindInventory("BackpackItem", true), String.Format("%d", Backpacks())); t.WalkTo(X(BACKPACK_X), BACKPACK_Y); }
		if (t.End(60)) { t.Keys(); t.Check("thCloakroomBackpackTaken", Backpacks() == 0 && mo.FindInventory("BackpackItem", true), t.Where(mo)); }
		// the bar, by its opening from the foyer
		if (t.At()) { t.Pose(mo, X(200), 1520, 0); t.WalkTo(X(600), 1520); }
		if (t.End(80)) { t.Keys(); t.Check("thIntoTheBar", Inside(mo, BAR_X0, BAR_Y0, BAR_X1, BAR_Y1) && mo.pos.z == 0, t.Where(mo)); }
		// the door at the foot of the circle's stairs (MAP03's 303) from the bar: shut, USE opens it; up the stairs
		if (t.At()) { t.Pose(mo, X(384), 1400, 270); t.Check("thStairsDoorShut", t.CZ(X(384), 1352) <= 0, String.Format("leaf %.0f", t.CZ(X(384), 1352))); t.PressUse(mo); }
		if (t.End(45)) { t.Check("thStairsDoorFromTheBar", t.CZ(X(384), 1352) >= 96, String.Format("leaf %.0f", t.CZ(X(384), 1352))); t.WalkTo(X(384), 1320); }
		if (t.End(30)) t.WalkTo(X(384), 1060);
		if (t.End(80)) { t.Keys(); t.Check("thUpTheStairsToTheCircle", OnCircle(mo) && mo.pos.z == 128, t.Where(mo)); t.WalkTo(X(400), 940); }
		// the circle walked, between its railing and its seats
		if (t.End(40)) t.WalkTo(X(980), 940);
		if (t.End(110)) { t.Keys(); t.Check("thCircleWalked", OnCircle(mo) && mo.pos.x > X(940) && mo.pos.z == 128, t.Where(mo)); }
		// the same door from the stairs, once it has shut by itself
		if (t.End(60)) { t.Pose(mo, X(384), 1300, 90); t.Check("thStairsDoorShutAgain", t.CZ(X(384), 1352) <= 0, String.Format("leaf %.0f", t.CZ(X(384), 1352))); t.PressUse(mo); }
		if (t.End(45)) { t.Check("thStairsDoorFromTheStairs", t.CZ(X(384), 1352) >= 96, String.Format("leaf %.0f", t.CZ(X(384), 1352))); t.WalkTo(X(384), 1420); }
		if (t.End(60)) { t.Keys(); t.Check("thDownIntoTheBar", Inside(mo, BAR_X0, BAR_Y0, BAR_X1, BAR_Y1) && mo.pos.z == 0, t.Where(mo)); }
		// the circle's gap: walked off, a drop to the stalls
		if (t.At()) { t.Pose(mo, X(660), 960, 270); t.Keys(OpenDoorTest.WALKKEY); }
		if (t.End(60)) { t.Keys(); t.Check("thDropFromTheGap", InStalls(mo) && mo.pos.z == 0, t.Where(mo)); }
		// the scripted runs from the circle: at the railing (west, east, slant), at its east end and its west end, it
		// stays on the circle; off the gap straight, towards the stage and towards the gods, the player comes down in
		// the stalls or the pit, never on the stage, the gods or anything else
		if (t.At()) RunFrom(t, mo, 480, 1060, 270, 0);
		if (t.End(40)) { t.Keys(); t.Check("thRunAtTheRailWest", OnCircle(mo) && mo.pos.z == 128, t.Where(mo)); }
		if (t.At()) RunFrom(t, mo, 900, 1060, 270, 0);
		if (t.End(40)) { t.Keys(); t.Check("thRunAtTheRailEast", OnCircle(mo) && mo.pos.z >= 128, t.Where(mo)); }
		if (t.At()) RunFrom(t, mo, 400, 1060, 300, OpenDoorTest.SIDEKEY);
		if (t.End(40)) { t.Keys(); t.Check("thRunAtTheRailSlant", OnCircle(mo) && mo.pos.z == 128, t.Where(mo)); }
		if (t.At()) RunFrom(t, mo, 600, 940, 0, 0);
		if (t.End(50)) { t.Keys(); t.Check("thRunAtTheCircleEnd", OnCircle(mo) && mo.pos.x < X(1024), t.Where(mo)); }
		if (t.At()) RunFrom(t, mo, 900, 940, 180, 0);
		if (t.End(50)) { t.Keys(); t.Check("thRunAtTheCircleWestEnd", OnCircle(mo) && mo.pos.x > X(320), t.Where(mo)); }
		if (t.At()) RunFrom(t, mo, 670, 1040, 270, 0);
		if (t.End(70)) { t.Keys(); t.Check("thRunOffTheGap", InStalls(mo), t.Where(mo)); }
		if (t.At()) RunFrom(t, mo, 600, 980, 270, -OpenDoorTest.SIDEKEY);
		if (t.End(90)) { t.Keys(); t.Check("thRunOffTheGapToTheStage", InStallsOrPit(mo) && mo.pos.x < X(PIT_X1), t.Where(mo)); }
		if (t.At()) RunFrom(t, mo, 660, 1040, 300, 0);
		if (t.End(90)) { t.Keys(); t.Check("thRunOffTheGapToTheStage2", InStallsOrPit(mo) && mo.pos.x < X(PIT_X1), t.Where(mo)); }
		if (t.At()) RunFrom(t, mo, 820, 1060, 270, OpenDoorTest.SIDEKEY);
		if (t.End(90)) { t.Keys(); t.Check("thRunOffTheGapToTheGods", InStalls(mo) && mo.pos.x > X(0), t.Where(mo)); }
		if (t.At()) RunFrom(t, mo, 780, 1060, 240, 0);
		if (t.End(90)) { t.Keys(); t.Check("thRunOffTheGapToTheGods2", InStalls(mo) && mo.pos.x > X(0), t.Where(mo)); }
		// the stage: to the backstage corridor's opening, west of the north leg (144 wide)
		if (t.At()) { t.Pose(mo, X(1400), 320, 0); t.WalkTo(X(1600), 760); }
		if (t.End(70)) t.WalkTo(X(1600), 1024);
		if (t.End(50)) { t.Keys(); t.Check("thStageToTheCorridor", InBack(mo), t.Where(mo)); }
		// from behind the north leg, round its free end, into the corridor
		if (t.At()) { t.Pose(mo, X(1744), 860, 270); t.WalkTo(X(1744), 670); }
		if (t.End(40)) t.WalkTo(X(1600), 680);
		if (t.End(40)) t.WalkTo(X(1600), 1000);
		if (t.End(60)) { t.Keys(); t.Check("thRoundTheLegToTheCorridor", InBack(mo), t.Where(mo)); }
		// along the corridor to the green room
		if (t.At()) t.WalkTo(X(2060), 1024);
		if (t.End(80)) t.WalkTo(X(2250), 1024);
		if (t.End(50)) { t.Keys(); t.Check("thIntoTheGreenRoom", Inside(mo, GREEN_X0, GREEN_Y0, GREEN_X1, GREEN_Y1) && mo.pos.z == 64, t.Where(mo)); }
		// the dressing rooms' doors and the star's: shut faces; USE does nothing, walked into they stop the player
		static const int DRESS[] = { 1280, 1600, 1920 };
		for (int k = 0; k < 3; k++)
		{
			if (t.At()) { t.Pose(mo, X(DRESS[k]), 1050, 90); t.h.said = ""; t.PressUse(mo); }
			if (t.End(30)) t.Keys(OpenDoorTest.WALKKEY);
			if (t.End(30)) { t.Keys(); t.Check(String.Format("thDressingDoorShut%d", k), t.Said() == "" && InBack(mo) && mo.pos.y < 1088 - mo.radius + 1,
				t.Said() .. " " .. t.Where(mo)); }
		}
		// the scripted runs from the backstage corridor and the stage: nothing new is reached
		if (t.At()) RunFrom(t, mo, 1300, 1024, 180, 0);
		if (t.End(40)) { t.Keys(); t.Check("thRunAtTheCorridorWest", InBack(mo), t.Where(mo)); }
		if (t.At()) RunFrom(t, mo, 1300, 1024, 270, OpenDoorTest.SIDEKEY);
		if (t.End(40)) { t.Keys(); t.Check("thRunAtTheCorridorSouth", InBack(mo), t.Where(mo)); }
		if (t.At()) RunFrom(t, mo, 2000, 1024, 0, 0);
		if (t.End(60)) { t.Keys(); t.Check("thRunAtTheGreenRoomEast", Inside(mo, GREEN_X0, GREEN_Y0, GREEN_X1, GREEN_Y1) && mo.pos.z >= 64 && mo.pos.z <= 104, t.Where(mo)); }
		if (t.At()) RunFrom(t, mo, 1400, 860, 150, 0);
		if (t.End(80)) { t.Keys(); t.Check("thRunFromTheStageToTheCircle", !OnCircle(mo) && mo.pos.z < 128 && mo.pos.y < ROW, t.Where(mo)); }
		if (t.At()) RunFrom(t, mo, 1472, 120, 270, 0);
		if (t.End(40)) { t.Keys(); t.Check("thRunAtTheFlies", Inside(mo, 1152, 0, 1792, 640) && mo.pos.z == 64, t.Where(mo)); }
		if (t.At()) RunFrom(t, mo, 1600, 940, 90, -OpenDoorTest.SIDEKEY);
		if (t.End(40)) { t.Keys(); t.Check("thRunInTheCorridorNorthWest", InBack(mo), t.Where(mo)); }
		// GREEN's far side in the flies: a dead recess (no line id, no special, no portal, no frame by it); the nook:
		// the flies' floor, no secret (NotScenery above looks at every sector)
		if (t.At())
		{
			Line l = LineAt(X(1440), -208, X(1504), -208);
			int id = l ? IdOf(l) : -1;
			int frames = 0;
			let it = ThinkerIterator.Create("AjarFrame");
			Actor f;
			while (f = Actor(it.Next())) if ((f.pos.xy - (X(1472), -200)).Length() < 128) frames++;
			t.Check("thFliesRecessDead", l && id == 0 && !l.special && !l.isLinePortal() && frames == 0 && t.FZ(X(1472), -200) == 288,
				l ? String.Format("line id %d special %d portal %d frames %d floor %.0f %s", id, l.special, l.isLinePortal(), frames, t.FZ(X(1472), -200),
				TexMan.GetName(l.sidedef[0].GetTexture(Side.mid))) : "no line");
			Sector nook = t.SectorAt(X(576), -160);
			t.Check("thNookNoSecret", nook && !nook.isSecret() && t.FZ(X(576), -160) == 288 && t.CZ(X(576), -160) == 384,
				String.Format("floor %.0f ceiling %.0f secret %d", t.FZ(X(576), -160), t.CZ(X(576), -160), nook && nook.isSecret()));
		}
		// the office's desk back, clear of the probe on the way to portal B
		if (t.At()) t.Check("thOfficeDesk", t.FZ(X(-352), 1824) == 32 && t.FZ(X(-256), 1880) == 0 && t.FZ(X(-256), 1704) == 0,
			String.Format("desk %.0f probe %.0f", t.FZ(X(-352), 1824), t.FZ(X(-256), 1880)));
	}

	// THEN's lodge to home again (begins with a wait of 30). `again` (MODE=9): in the trials room the dark doorways,
	// the rack and the table stop the player; no way back up to portal A, the booth's door from inside and from the
	// gods; portal B one way, the arrivals gate's pane not walked into, USE on it nothing.
	static void Trip(OpenDoorTest t, Actor mo, bool again)
	{
		AjarDoor y = AjarTheatre.Yellow();
		AjarFrame booth = t.F(AjarTheatre.BOOTH);
		// the porter's door: the turnstile with empty hands, the trials room
		if (t.End(30)) { t.Keys(); t.Pose(mo, OFF - 260, -7200, 0); t.WalkTo(OFF + 20, -7200); }
		if (t.End(80)) { t.Keys(); t.Check("thThroughTheTurnstile", InTrials(t, mo) && !t.h.carried && !HasKey(mo), t.Where(mo)); }
		if (again)
		{
			// each dark doorway of the row: walked into, it lets nobody through (the theatre's is k = 2)
			for (int k = 0; k < 6; k++)
			{
				if (k == 2) continue;
				if (t.At()) t.Into(mo, RowX(k), ROW_Y - 60, 90);
				if (t.End(40)) { t.Keys(); t.Check(String.Format("thDarkDoorway%d", k), InTrials(t, mo) && mo.pos.y < ROW_Y - 8 && mo.pos.y > ROW_Y - 40, t.Where(mo)); }
			}
			// the rack: its rail stops the player, USE there takes nothing
			if (t.At()) t.Into(mo, OFF + 352, RACK_Y + 90, 270);
			if (t.End(50)) { t.Keys(); t.PressUse(mo); }
			if (t.At()) t.Check("thRackNotTaken", InTrials(t, mo) && mo.pos.y > RACK_Y && mo.pos.y < RACK_Y + 40 && !t.h.carried && InRoom(t, "AjarTrialsLeaf") == 4, t.Where(mo));
			// the model's table: not stood on
			if (t.At()) t.Into(mo, OFF + 384, TABLE_Y1 + 40, 270);
			if (t.End(40)) { t.Keys(); t.Check("thTableNotStoodOn", InTrials(t, mo) && mo.pos.y > TABLE_Y1 && mo.pos.z == 0, t.Where(mo)); }
		}
		// portal A, the row's theatre doorway: down into the booth
		if (t.At()) t.Into(mo, RowX(2), ROW_Y - 52, 90);
		if (t.End(60)) { t.Keys(); t.Check("thDownIntoTheBooth", AjarTheatre.InBooth(mo) && mo.pos.z == 224 && AjarTheatre.Leaning() && !HasKey(mo), t.Where(mo)); }
		if (again)
		{
			// the sill: no way back up to portal A
			if (t.At()) { t.Pose(mo, X(-576), 520, 90); t.WalkTo(X(-576), 700); }
			if (t.End(50)) { t.Keys(); t.Check("thNoWayBackUp", AjarTheatre.InBooth(mo) && mo.pos.y > 520 && mo.pos.z == 224, t.Where(mo)); }
			// the booth's door from inside: locked
			if (t.At()) { t.Pose(mo, X(-490), 448, 0); t.PressUse(mo); }
			if (t.End(10)) t.Check("thBoothDoorLocked", t.Said() == "Locked." && LeafTop(t) <= 224 && AjarTheatre.InBooth(mo), t.Said());
		}
		// the key from the crew's toolbox
		if (t.At()) { t.Pose(mo, X(-576), 520, 270); t.WalkTo(X(KEY_X), KEY_Y + 10); }
		if (t.End(60))
		{
			t.Keys();
			t.Check("thHallKeyTaken", HasKey(mo) && AjarStatusBar.KeyIcons(mo) == "AJKIH " && AjarTheatre.InBooth(mo) && !AjarTheatre.HallKeyThing()
				&& AjarTheatre.Leaning(), t.Where(mo) .. " " .. AjarStatusBar.KeyIcons(mo));
			string words = HasKey(mo) ? Inventory(mo.FindInventory("AjarHallKey")).PickupMessage() : "";
			t.Check("thSecondKeyWords", words == "The machine's second key.", words);
			t.h.said = "";
		}
		// YELLOW taken, into 145: nothing is said
		if (t.At()) y.Used(mo);
		if (t.End(3)) { t.Check("thCarryingYellow", t.h.carried == y && !AjarTheatre.Leaning(), t.Said()); t.Pose(mo, X(-680), 448, 180); t.PressUse(mo); }
		if (t.At()) t.Check("thYellowHung", y.frame == booth && AjarTheatre.YellowHung() && !t.h.carried, t.Said());
		if (t.End(80)) t.Check("thNothingSaidOnHanging", t.Said().IndexOf("lighting booth") < 0 && t.Said().IndexOf("Forty years") < 0, t.Said());
		// through YELLOW into the gods
		if (t.At()) t.Into(mo, X(-700), 448, 180);
		if (t.End(40)) { t.Keys(); t.Check("thOutIntoTheGods", AjarTheatre.InGods(mo) && !t.h.carried && HasKey(mo), t.Where(mo)); }
		if (again)
		{
			if (t.At()) { t.Pose(mo, X(-424), 448, 180); t.PressUse(mo); }
			if (t.End(10)) t.Check("thBoltedFromTheGods", t.Said() == "Bolted on the far side." && LeafTop(t) <= 224, t.Said());
		}
		// the gods' drop to the stalls; the foyer, the office's door, portal B (the stage not on the way)
		if (t.At()) { t.Keys(); t.Pose(mo, X(-120), 448, 0); t.WalkTo(X(200), 448); }
		if (t.End(80)) { t.Keys(); t.Check("thDropToTheStalls", Inside(mo, 0, 0, 1024, 896) && mo.pos.z == 0, t.Where(mo)); t.WalkTo(X(240), 448); }
		if (t.End(40)) t.WalkTo(X(128), 860);
		if (t.End(140)) t.WalkTo(X(128), 1200);
		if (t.End(100)) t.WalkTo(X(-256), 1600);
		if (t.End(160)) t.WalkTo(X(-256), 1820);
		if (t.End(60))
		{
			t.Keys();
			t.Check("thIntoTheOfficeRoom", Inside(mo, -384, 1696, -128, 1968) && AjarTheatre.YellowHung(), t.Where(mo));
			t.Into(mo, X(-256), 1930, 90);
		}
		// portal B: the first tic in the trials room the player stops where he came out (the walk would carry him on)
		for (int k = 0; k < 60; k++) if (t.At() && t.fwd && InTrials(t, mo)) { t.Keys(); mo.vel = (0, 0, 0); }
		if (t.End(5))
		{
			t.Check("thPortalBToTheGate", InTrials(t, mo) && mo.pos.x > OFF + TX1 - GATE_DEEP && mo.pos.y > GATE_Y0 && mo.pos.y < GATE_Y1
				&& mo.pos.z == 0 && abs(Actor.DeltaAngle(mo.angle, 180)) < 1 && !t.fwd, t.Where(mo));
		}
		if (again)
		{
			// one way: the office's end a portal onto the gate's mouth, the mouth no portal (the pane's view shows nothing)
			Line b = t.h.FindLine(OFFICE_B);
			Line g = t.h.FindLine(GATE_ID);
			if (t.At()) t.Check("thPortalBOneWay", b && g && b.isLinePortal() && b.getPortalDestination() == g && !g.isLinePortal()
				&& !g.special && !(g.flags & (Line.ML_BLOCKING | Line.ML_BLOCKEVERYTHING)),
				String.Format("252 portal %d dest %d; 152 portal %d special %d flags %x", b && b.isLinePortal(), b && b.getPortalDestination() ? b.getPortalDestination().Index() : -1,
				g && g.isLinePortal(), g ? g.special : -1, g ? g.flags : -1));
			// the pane: walked into, it stops the player in the gate's opening; USE on it says and does nothing
			if (t.At()) { t.Pose(mo, OFF + 780, -7328, 0); t.Keys(OpenDoorTest.WALKKEY); }
			if (t.End(60))
			{
				t.Keys();
				t.Check("thPaneStops", t.InThen(mo) && mo.pos.x > OFF + TX1 - 8 && mo.pos.x <= OFF + TX1 + GATE_DEEP - mo.radius + 0.5
					&& mo.pos.y > GATE_Y0 && mo.pos.y < GATE_Y1 && mo.pos.z == 0, t.Where(mo));
				t.h.said = "";
				t.PressUse(mo);
			}
			if (t.End(10)) t.Check("thPaneUseNothing", t.Said() == "" && !t.h.carried && HasKey(mo) && t.InThen(mo) && mo.pos.x < OFF + TX1 + GATE_DEEP,
				t.Said() .. " " .. t.Where(mo));
		}
		// across the room north of the model, the turnstile, home
		if (t.At()) { t.Keys(); t.WalkTo(OFF + 700, -7180); }
		if (t.End(80)) t.WalkTo(OFF + 20, -7200);
		if (t.End(220)) { t.Check("thAcrossTheTrialsRoom", InTrials(t, mo) && mo.pos.x < OFF + 40, t.Where(mo)); t.WalkTo(OFF - 260, -7200); }
		if (t.End(100))
		{
			t.Keys();
			t.Check("thHomeByThePortersDoor", t.InThen(mo) && mo.pos.x > OFF - 544 && mo.pos.x < OFF - 160 && mo.pos.y > -7248 && mo.pos.y < -6864
				&& HasKey(mo) && AjarTheatre.YellowHung(), t.Where(mo));
		}
	}

	// MAP25 MODE=41: PINK's store THEN, its views (a picture each: enablescriptscreenshot 1) and its few checks
	const SHUT_X = OFF + 884; const WAY_Y = -7184; const STORE_CAUSE = 955;
	static void Shot(OpenDoorTest t, Actor mo, string what, double x, double y, double ang, double pitch = 0)
	{
		if (t.At()) t.Pose(mo, OFF + x, y, ang, pitch);
		if (t.End(12)) { t.Info("storeview " .. what); level.MakeScreenShot(); }
		if (t.End(24)) {}                                   // (the picture is the next frame drawn, and the test draws slowly)
	}
	static int ArmShows() { let p = AjarStorePart.Handle(); return p ? p.frame : -1; }
	// on foot to one of the store's goods, from where it can be reached; then it is gone from where it lay (some are
	// picked up on the way to the one beside them)
	static void Fetch(OpenDoorTest t, Actor mo, string what, double x, double y, double gx, double gy)
	{
		if (t.At()) t.WalkTo(OFF + 896 + x, -7264 + y);
		if (t.End(75)) { t.Keys(); t.Check("stTook_" .. what, AjarStoreVisit.Lies(OFF + 896 + gx, -7264 + gy) == 0, t.Where(mo)); }
	}
	// how many of the store's goods lie where the map puts them (map_opendoor_theatre.py STORE_GOODS)
	static int Laid()
	{
		static const int AT[] = { 409, 152, 409, 232, 416, 123, 416, 169, 416, 215, 416, 261, 424, 360, 376, 360, 412, 32, 430, 18, 364, 32, 384, 18 };
		int n = 0;
		for (int k = 0; k < 24; k += 2) n += AjarStoreVisit.Lies(OFF + 896 + AT[k], -7264 + AT[k + 1]) == 1;
		return n;
	}
	static bool InStore(OpenDoorTest t, Actor mo) { return mo.pos.x > OFF + 896 && mo.pos.x < OFF + 1344 && mo.pos.y > -7264 && mo.pos.y < -6880; }
	static void Store(OpenDoorTest t, Actor mo)
	{
		if (t.End(105)) Console.MidPrint(smallfont, "");
		if (t.At())
		{
			Line f = t.h.FindLine(AjarStoreShutter.PINK_FAR);
			t.Check("stStart", t.Setting(STORE_CAUSE) == 0 && t.CZ(SHUT_X, WAY_Y) == 104 && t.Said().IndexOf("store") < 0, String.Format("setting %d shutter at %.0f said '%s'", t.Setting(STORE_CAUSE), t.CZ(SHUT_X, WAY_Y), t.Said()));
			t.Check("stArmUp", ArmShows() == AjarStorePart.ARM_UP, String.Format("frame %d", ArmShows()));
			t.Check("stGoodsLaid", Laid() == 12, String.Format("%d of 12", Laid()));
			t.Check("stPinkFarShut", f && f.getPortalDestination() == null && (f.flags & Line.ML_BLOCKING) && TexMan.GetName(f.sidedef[0].GetTexture(Side.mid)) == "AJDR6",
				f ? String.Format("portal to %d flags %x %s", f.getPortalDestination() ? f.getPortalDestination().Index() : -1, f.flags, TexMan.GetName(f.sidedef[0].GetTexture(Side.mid))) : "no line");
		}
		if (t.At()) t.Pose(mo, OFF + 420, -7190, 0);
		if (t.End(35)) {}
		Shot(t, mo, "1 the trials room's east wall", 420, -7190, 0);
		Shot(t, mo, "2 the gate, the opening, the handle", 700, -7215, 0);
		Shot(t, mo, "3 the store from the opening", 868, -7184, 20);
		Shot(t, mo, "4 from inside, looking back west", 1310, -7110, 182, -6);
		Shot(t, mo, "5 the goods", 960, -7072, 0, 6);
		Shot(t, mo, "6 PINK's frame, the opening, the number, nearer", 1120, -7130, 180, -8);
		Shot(t, mo, "7 the ceiling's lamps", 940, -7110, 20, -30);
		Shot(t, mo, "8 the handle, the shutter up", 752, -7096, 0, -8);
		// the room as MAP03's and MAP04's MODE=5 looks at it NOW, from the same spots (AjarStoreVisit.VIEWS)
		for (int k = 0; k < AjarStoreVisit.Views(); k++)
		{
			string what; double x, y, ang, pitch;
			[what, x, y, ang, pitch] = AjarStoreVisit.View(k);
			Shot(t, mo, "same " .. what, 896 + x, -7264 + y, ang, pitch);
		}
		// PINK's shut face walked at: it lets nobody through
		if (t.At()) t.Into(mo, OFF + 940, -7072, 180);
		if (t.End(40)) { t.Keys(); t.Check("stPinkLetsNobodyThrough", InStore(t, mo), t.Where(mo)); t.PressUse(mo); }
		// on foot in through the opening, all its goods taken where they lie, and out again
		if (t.At()) { t.Pose(mo, OFF + 760, WAY_Y, 0); t.WalkTo(OFF + 1000, WAY_Y); }
		if (t.End(80))
		{
			t.Check("stWalkedIn", InStore(t, mo), t.Where(mo));
			mo.A_SetHealth(50);
			for (let i = mo.Inv; i; i = i.Inv) if (i is "Ammo") i.Amount = 0;
		}
		Fetch(t, mo, "launcher1", 383, 152, 409, 152);
		Fetch(t, mo, "launcher2", 383, 232, 409, 232);
		Fetch(t, mo, "rockets1", 383, 123, 416, 123);
		Fetch(t, mo, "rockets2", 383, 169, 416, 169);
		Fetch(t, mo, "rockets3", 383, 215, 416, 215);
		Fetch(t, mo, "rockets4", 383, 261, 416, 261);
		Fetch(t, mo, "greenarmour", 376, 340, 376, 360);
		Fetch(t, mo, "megaarmour", 410, 350, 424, 360);
		if (t.At()) t.WalkTo(OFF + 896 + 370, -7264 + 192);
		if (t.End(60)) {}
		Fetch(t, mo, "shells1", 364, 40, 364, 32);
		Fetch(t, mo, "shells2", 384, 30, 384, 18);
		Fetch(t, mo, "bullets1", 408, 32, 412, 32);
		Fetch(t, mo, "bullets2", 420, 26, 430, 18);
		if (t.At()) { t.Check("stLauncherTaken", mo.FindInventory("RocketLauncher") != null, t.Where(mo)); t.WalkTo(OFF + 1000, WAY_Y); }
		if (t.End(100)) t.WalkTo(OFF + 790, WAY_Y);
		if (t.End(80)) { t.Check("stWalkedOut", InTrials(t, mo), t.Where(mo)); t.Keys(); }
		// USE at the handle: down
		if (t.At()) { t.Pose(mo, OFF + 816, -7096, 0); t.PressUse(mo); }
		if (t.End(3)) t.Check("stSaysDown", t.Setting(STORE_CAUSE) == 1 && t.Said() == "The store's shutter was pulled down.\nForty years on, it is still down.", t.Said());
		if (t.At()) t.Check("stArmDown", ArmShows() == AjarStorePart.ARM_DOWN, String.Format("frame %d", ArmShows()));
		if (t.End(100)) t.Check("stDown", t.CZ(SHUT_X, WAY_Y) == 0, String.Format("shutter at %.0f", t.CZ(SHUT_X, WAY_Y)));
		if (t.At()) t.Into(mo, OFF + 780, WAY_Y, 0);
		if (t.End(50)) { t.Keys(); t.Check("stShutterStops", !InStore(t, mo) && mo.pos.x < OFF + 880, t.Where(mo)); t.PressUse(mo); }
		if (t.End(5)) t.Check("stShutterUseNothing", t.Setting(STORE_CAUSE) == 1, t.Said());
		Shot(t, mo, "9 the shutter down from the trials room", 600, -7170, 0, -6);
		Shot(t, mo, "10 the handle, the shutter down", 752, -7096, 0, -8);
		Shot(t, mo, "11 the handle from the side, the shutter down", 800, -7064, 325, -6);
		// up again
		if (t.At()) { t.Pose(mo, OFF + 816, -7096, 0); t.PressUse(mo); }
		if (t.End(3)) t.Check("stSaysUp", t.Setting(STORE_CAUSE) == 0 && t.Said() == "The store's shutter was left up.", t.Said());
		if (t.At()) t.Check("stArmUpAgain", ArmShows() == AjarStorePart.ARM_UP, String.Format("frame %d", ArmShows()));
		if (t.End(100)) t.Check("stUp", t.CZ(SHUT_X, WAY_Y) == 104, String.Format("shutter at %.0f", t.CZ(SHUT_X, WAY_Y)));
		Shot(t, mo, "12 the handle from the side, the shutter up", 800, -7064, 325, -6);
		Shot(t, mo, "13 the bottom bar under the opening's head", 812, WAY_Y, 0, -32);
		Shot(t, mo, "14 the shutter up, from the trials room", 720, WAY_Y, 0, -12);
		// pulled down and run under: it goes up again, he is not shut in
		if (t.At()) { t.Pose(mo, OFF + 824, -7132, 0); mo.angle = 40; t.PressUse(mo); }
		if (t.At()) { t.Check("stPulledForTheRun", t.Setting(STORE_CAUSE) == 1, t.Where(mo)); t.Pose(mo, OFF + 824, -7160, 0); t.Keys(0x3200); }
		if (t.End(30)) { t.Keys(); t.Check("stRunUnder", InStore(t, mo) && t.Setting(STORE_CAUSE) == 0, t.Where(mo) .. String.Format(" setting %d", t.Setting(STORE_CAUSE))); }
		if (t.End(80)) { t.Check("stUpAgain", t.CZ(SHUT_X, WAY_Y) == 104 && t.Said() == "The store's shutter was left up.", t.Said()); t.Pose(mo, OFF + 960, WAY_Y, 180); t.WalkTo(OFF + 790, WAY_Y); }
		if (t.End(60)) { t.Keys(); t.Check("stOutAgain", InTrials(t, mo), t.Where(mo)); }
		// from inside the handle is out of reach: USE all round from the opening and from the store's side of it
		for (int k = 0; k < 24; k++)
			if (t.At()) { t.Pose(mo, OFF + (k < 12 ? 868 : 912), k % 12 < 6 ? -7154 : WAY_Y, k * 60); t.PressUse(mo); }
		if (t.End(3)) { t.Check("stNotFromInside", t.Setting(STORE_CAUSE) == 0 && t.CZ(SHUT_X, WAY_Y) == 104, String.Format("setting %d", t.Setting(STORE_CAUSE))); t.Done(); }
	}

	// MAP25 MODE=12: the arrivals gate's look board (tools/smoke_MAP25_12.cfg: a shot every 35 tics, two a view, the
	// later kept; run with -nomonsters; tools/arrivals_shots.sh). THEN; x, y (NOW's for the trials room, THEN =
	// + OFF; the theatre's absolute), angle, pitch: 1 the gate from the turnstile across the room; 2 the gate close,
	// 200 off and to one side; 3 the room, the row and the gate in one view; 4 from the office in the theatre through
	// portal B into the trials room; 5 just arrived, the pane at one's back, into the room.
	static void GateViews(OpenDoorTest t, Actor mo)
	{
		static const double GATE_VIEWS[] = {
			6104, -7200, -8, 0,          // OFF - 40
			6796, -7268, -17, 0,         // OFF + 652
			6164, -7610, 38, 0,          // OFF + 20
			9984, 1800, 90, 0,           // DX - 256 (the office room)
			6980, -7328, 180, 0          // OFF + 836
		};
		if (t.tic == 2) mo.A_SetRenderStyle(1.0, STYLE_None);
		if (t.tic == 18) Console.MidPrint(smallfont, "");
		if (t.tic < 20 || (t.tic - 20) % 70) return;
		int i = (t.tic - 20) / 70;
		if (i * 4 >= GATE_VIEWS.Size())
		{
			if (i * 4 == GATE_VIEWS.Size()) Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST gate views over: %d", i);
			return;
		}
		double vx = GATE_VIEWS[i * 4];
		double vy = GATE_VIEWS[i * 4 + 1];
		let it = ThinkerIterator.Create("AjarTourCam25");
		Actor cam = Actor(it.Next());
		if (!cam) cam = Actor.Spawn("AjarTourCam25", (vx, vy, 0));
		cam.SetOrigin((vx, vy, t.FloorAt((vx, vy)) + 41), false);
		cam.angle = GATE_VIEWS[i * 4 + 2];
		cam.pitch = GATE_VIEWS[i * 4 + 3];
		cam.ClearInterpolation();
		mo.player.camera = cam;
		Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST view=%d (%d,%d) %d", i + 1, int(vx), int(vy), int(cam.angle));
	}
}

// PINK's store NOW: MAP=MAP03 (or MAP04, MAP05, MAP06) MODE=5 tools/smoke.sh (tools/smoke_MAP03_5.cfg, with
// EXTRA="+set enablescriptscreenshot 1" for the pictures): in through PINK where it hangs, on foot; the views MAP25's
// MODE=41 takes of the same room THEN, from the same spots; every one of its goods walked up to and taken; the secret
// counted once; its shutter shut; and out through PINK again. Nobody in it (its monsters are the walk's, MODE=1).
class AjarStoreVisit play
{
	const X0 = 4000;
	// things to take up that lie within 4 of (x, y)
	static int Lies(double x, double y)
	{
		int n = 0;
		let it = ThinkerIterator.Create("Inventory");
		Inventory a;
		while (a = Inventory(it.Next())) if (!a.Owner && a.bSpecial && abs(a.pos.x - x) < 4 && abs(a.pos.y - y) < 4) n++;
		return n;
	}
	static int Views() { return 10; }
	static string, double, double, double, double View(int k)       // what, x, y (the store's own), angle, pitch
	{
		switch (k)
		{
		case 0: return "a from the opening", 24, 80, 14, 0;
		case 1: return "b from PINK", 24, 192, 0, 2;
		case 2: return "c the middle, east", 224, 192, 0, 6;
		case 3: return "d the middle, north", 224, 192, 90, 0;
		case 4: return "e the middle, west", 300, 192, 180, 0;
		case 5: return "f the middle, south", 224, 192, 270, 0;
		case 6: return "g the bench from its north end", 330, 300, 312, 14;
		case 7: return "h the north-east corner", 300, 290, 28, 10;
		case 8: return "i the south-east corner", 300, 94, 332, 10;
		}
		return "j the lockers", 130, 250, 150, 2;
	}
	static void Run(AjarHandler h, Actor mo, int t)
	{
		AjarDoor pink;
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next())) if (d.args[1] == 6 && d.frame) pink = d;
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		if (t == 5)
		{
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (a.bIsMonster) a.Destroy();
			h.goodsLeft.Clear();
			h.visitSecrets = level.found_secrets;
			let gi = ThinkerIterator.Create("Inventory");
			Inventory g;
			while (g = Inventory(gi.Next())) if (!g.Owner && g.bSpecial && InIt(g.pos.xy)) h.goodsLeft.Push(g);
			h.Check("visitGoodsThere", h.goodsLeft.Size() >= 5);
			h.Check("visitPinkHangs", pink != null);
			Line s = h.FindLine(206);
			h.Check("visitFarSide", s != null);
		}
		if (!pink) return;
		// through PINK on foot: from the side of its frame a player comes from
		Line l = h.FindLine(pink.frame.args[0]);
		if (t == 40 && l)
		{
			Vector2 mid = (l.v1.p + l.v2.p) / 2, n = (l.delta.y, -l.delta.x).Unit();
			Vector2 p = mid + n * 48;
			h.Pose(mo, p.x, p.y, level.PointInSector(p).floorplane.ZAtPoint(p), VectorAngle(-n.x, -n.y));
		}
		h.Forward(mo, t, 41, 20);
		if (t == 75)
		{
			h.Check("visitWalkedIn", InIt(mo.pos.xy));
			h.Check("visitSecretOnce", level.found_secrets == h.visitSecrets + 1);
		}
		// the views
		int k = (t - 90) / 40;
		if (t >= 90 && k < Views())
		{
			string what; double x, y, ang, pitch;
			[what, x, y, ang, pitch] = View(k);
			if ((t - 90) % 40 == 0) { h.Pose(mo, X0 + x, y, 0, ang); mo.ClearInterpolation(); }
			mo.pitch = pitch;
			if ((t - 90) % 40 == 14) { Console.Printf("AJARTEST info storeview same %s", what); level.MakeScreenShot(); }
			return;
		}
		// the goods, each walked up to from open floor: 60 tics each, from the store's middle
		int from = 90 + 40 * Views();
		k = (t - from) / 60;
		int r = (t - from) % 60;
		if (t < from) return;
		mo.pitch = 0;
		if (k < h.goodsLeft.Size())
		{
			Inventory g = h.goodsLeft[k];
			if (r == 0)
			{
				h.visitWhat = g ? g.GetClassName() .. "" : "gone";
				h.Pose(mo, X0 + 330, 192, 0, 0);
				mo.A_SetHealth(50);
				for (let i = mo.Inv; i; i = i.Inv) if (i is "Ammo") i.Amount = 0;
				h.Check("visitLay_" .. h.visitWhat, g && !g.Owner);
				if (g) h.visitTo = g.pos.xy;
			}
			// first level with it, then at it: a walk, stopped by what stands in the way
			Vector2 goal = r < 25 ? (X0 + 330, h.visitTo.y) : h.visitTo;
			Vector2 way = goal - mo.pos.xy;
			if (r > 0 && r < 58) mo.vel.xy = way.Length() > 8 ? way.Unit() * 8 : way;
			if (r == 58) h.Check("visitTook_" .. h.visitWhat, Lies(h.visitTo.x, h.visitTo.y) == 0);
			return;
		}
		t -= from + 60 * h.goodsLeft.Size();
		if (t == 0) { h.Check("visitAllTaken", LeftIn() == 0); h.Pose(mo, X0 + 60, 80, 0, 180); }
		h.Forward(mo, t, 1, 20);
		if (t == 30) { h.Check("visitShutterShut", InIt(mo.pos.xy)); h.Pose(mo, X0 + 60, 192, 0, 180); }
		h.Forward(mo, t, 31, 20);
		if (t == 60)
		{
			h.Check("visitWalkedOut", !InIt(mo.pos.xy));
			Console.Printf("AJARTEST storeVisitDone=1 checks=%d failed=%d", h.checkCount, h.checkFails);
		}
	}
	static bool InIt(Vector2 p) { return p.x > X0 && p.x < X0 + 448 && p.y > 0 && p.y < 384; }
	static int LeftIn()
	{
		int n = 0;
		let it = ThinkerIterator.Create("Inventory");
		Inventory a;
		while (a = Inventory(it.Next())) if (!a.Owner && a.bSpecial && InIt(a.pos.xy)) n++;
		return n;
	}
}

extend class AjarHandler
{
	Array<Inventory> goodsLeft;     // (the tests, AjarStoreVisit)
	Vector2 visitTo;
	string visitWhat;
	int visitSecrets;
}
