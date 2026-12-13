// MAP29 "Second Fix", stage 1: the morning (tools/map_secondfix.py, THE MORNING; PLAN.md, "MAP29"). The level's own
// handler, Map29 (MAP29's mapinfo entry), and its things:
//   * Map29Clock (20570): a clock face on a wall (a wall sprite, its bottom at the thing's height), args[0] 0 a street
//     clock (the night lab's lit face, gfx_night.clock "going": sprites AJ2A, AJ2B), 1 the lobby's (no glow, a brass
//     rim: AJ2C, AJ2D); args[1] its size in per cent. Frame k of those shows Map29.MinuteOf(k) (gfx_secondfix.STEPS):
//     0 is 23.50, then 0.00 to 11.45 by quarters of an hour. All three stand at 23.50 through the night.
//   * Map29Bench (20571): a bench where the night is waited out, standing at its seat's place and facing as one sits
//     on it: tid 2995 the gate's (facing the gate), tid 2998 the safe deposit's porch's (facing the street). USE at its
//     front (or the gate's back) (Thing_Activate): the first time it asks; a second USE within ten seconds seats him
//     there and starts the wait. After the morning it only tells the time. The level begins with him sitting on the
//     gate's (Seat): his eyes at a seated man's height (SIT_VH over the seat), his weapon down; his first move, turn
//     or shot stands him up (STAND_TICS: the view rises, he is on his feet before the bench), and so he stands up at the
//     end of the wait. A script that puts him elsewhere (the tests' poses) stands him up at once.
//   * Map29Board (20577): VAULT OPENS 11.45 A.M. over the porch's bench (a wall sprite, AJ2GA0 at half its size).
//   * Map29Voice (20572, tid 2996): the strongroom door's mouth: USE while the time lock holds it says why.
//   * Map29Leaf (20573): the clocked door's leaf (AJDT, the clocked door's own sprite) standing open in door 4 of bus
//     10, unseen until the turn: scenery, nobody takes it.
// The wait (WAIT tics): the player frozen where he sits, turned to the gate, his weapon lowered; the light of every
// sector tagged OUTDOOR_TAG from its night's value up to DAY (MAP22's square THEN); the sky from the night's to MAP22's
// day sky (level.ChangeSky at SKY_AT, under a short pale blend); the clocks' hands from 23.50 to 11.45; the street lamps
// (tid LAMP_TID, Doom's Column) put out one by one near the end (each made a Map29LampOut: the same lamp, unlit); bus
// 10's blinds up, door by door (their upper AJNSHT made AJ29BO, door 4 left); the night's music stopped. At its end, in
// one tic: the clocks at 11.45, the day's music THEN (MAP22's PEACE), the time lock opens (Door_Open on VAULT_DOOR_TAG,
// a heavy sound at the door) and the turn: the clocked door's leaf in door 4 and behind it the fixed doorway onto NOW's
// square at night (its shutter, tag DOOR4_SHUT_TAG, raised: tools/map_secondfix.py, the turn's doorway), MAP22's words
// and its hanging sound. GATE_FALLS tics on (two seconds) the gate's bars come down with a
// crash (their texture gone at both sides, Line_SetBlocking clears the line: the square is open ground), and the
// music is MAP22's fight; from COMPANY tics on the turn's company is due (ajar.zs AmbushTick cause 69, CompanyDue: the
// first wave comes a moment after, the others by their `after`). The company stands NOW, in NOW's square before the old
// bus's door 4, and LeadOut sends each through the doorway (AjarSense.Follow, enemies.zs: as a monster that saw the
// player leave by a door), every second, while the player is not NOW himself.
// MorningHasCome(): the morning has come (a later stage asks).
// The night's work told (Vadim's second play, 2026-12-10): the first time the three bays hold their own doors (104 the
// plain one, 102 BLUE, 105 RED) before the morning, WORK_WORDS, WORK_DELAY tics after the hang's own words.
// Stage 2, the night's work (tools/map_secondfix.py THE NIGHT'S WORK; the door rules are the fitter's lab's, fitter.zs):
//   * Map29Sheet (20575): the fitters' works order pinned over the fitters' bench in the fitting shop (a wall sprite,
//     AJ2VA0, a third of its size); its words on USE come from a Map29Voice with args[0] 1 (tid 2997).
//   * Map29Stop (20574): the stop's post in the square with its clock (look 1's, as MAP28's AjarTownStand args[0] 5),
//     its face going with the level's clocks: 23.50 through the night, 11.45 from the morning (sprites AJ2J, AJ2N).
//   * Map29Notice (20576): the fitters' notice DOORS / DOWN ONLY at each of the three drops (the lantern's lip, the
//     gallery's gap, the hall's gap): a wall sprite (AJ2OA0, 80 by 40), and with args[0] 1 its plain back (AJ2OB0),
//     hung 2 behind it facing the other way, so that from the far side nothing reads mirrored. args[0] 2 and 3: the
//     same board and back on two posts 40 high (AJ2OC0, AJ2OD0), standing on the floor before a rail. args[0] 4 and 5
//     (2026-12-11): the fitters' trail, DOORS / BY THE ROOF with an arrow, and its back, on two posts 40 high (AJ29A0,
//     AJ29B0, 102 by 40 and the posts): at the safe deposit's porch, the archway to the yard, the stair's door in it.
// The small mends (2026-12-11):
//   * Map29Bulkhead (20578): the light well's bulkhead lamp over its gate, lit until the morning (in the lamps' list:
//     LampOut puts it out); its top and ends Map29BulkheadPart. Map29Pool (20579): its light on the well's floor.
//   * Map29LampOut is Doom's Column with its head's glass made grey (AjarLampUnlit, src/trnslate.txt).

class Map29Clock : Actor
{
	int step;
	Default { Radius 4; Height 8; +NOGRAVITY +NOBLOCKMAP +WALLSPRITE +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States
	{
	Spawn:
		AJ2A A -1;
		Stop;
	Load:                      // only so that these sprites are loaded
		AJ2B A 0;
		AJ2C A 0;
		AJ2D A 0;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		double sc = args[1] > 0 ? args[1] / 100.0 : 1.0;
		scale = (sc, sc);
		bBright = args[0] == 0;            // a street clock is lit from inside
		Show(0);
	}
	void Show(int k)
	{
		step = clamp(k, 0, Map29.STEPS - 1);
		bool indoor = args[0] == 1;
		if (step < 26) sprite = GetSpriteIndex(indoor ? 'AJ2C' : 'AJ2A');
		else sprite = GetSpriteIndex(indoor ? 'AJ2D' : 'AJ2B');
		frame = step % 26;
	}
	int Minute() { return Map29.MinuteOf(step); }
}

class Map29Bench : Actor
{
	int uses;                  // (the tests)
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }
	override void Activate(Actor activator)
	{
		uses++;
		let m = Map29.Get();
		if (m) m.UseBench(activator, self);
	}
}

// the board over the porch's bench: VAULT OPENS 11.45 A.M. (gfx_secondfix.porch_board: 256 by 112, half of it)
class Map29Board : Actor
{
	Default { Radius 4; Height 8; Scale 0.5; +NOGRAVITY +NOBLOCKMAP +WALLSPRITE +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States { Spawn: AJ2G A -1; Stop; }
}

class Map29Voice : Actor
{
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }
	override void Activate(Actor activator)
	{
		let m = Map29.Get();
		if (!m) return;
		if (args[0] == 1) m.Say(Map29.SHEET_WORDS);           // the fitters' works order
		else m.UseLock(activator);                             // the strongroom door
	}
}

// the fitters' works order on the wall over the fitters' bench (gfx_secondfix.order_sheet: 288 by 156, a third of it)
class Map29Sheet : Actor
{
	Default { Radius 4; Height 8; Scale 0.3333; +NOGRAVITY +NOBLOCKMAP +WALLSPRITE +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States { Spawn: AJ2V A -1; Stop; }
}

// the fitters' notice at a drop (gfx_secondfix.notice: 128 by 64 drawn, 80 by 40); args[0] 1: its back; 2, 3: the
// board and its back on two posts (before a rail: its foot on the floor)
class Map29Notice : Actor
{
	Default { Radius 4; Height 8; Scale 0.625; +NOGRAVITY +NOBLOCKMAP +WALLSPRITE +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States
	{
	Spawn:
		AJ2O A -1;
		Stop;
	Back:
		AJ2O B -1;
		Stop;
	Posts:
		AJ2O C -1;
		Stop;
	PostsBack:
		AJ2O D -1;
		Stop;
	Trail:
		AJ29 A -1;
		Stop;
	TrailBack:
		AJ29 B -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		if (args[0] == 1) SetStateLabel("Back");
		else if (args[0] == 2) SetStateLabel("Posts");
		else if (args[0] == 3) SetStateLabel("PostsBack");
		else if (args[0] == 4 || args[0] == 5)
		{
			if (args[0] == 4) SetStateLabel("Trail");
			else SetStateLabel("TrailBack");
			scale = (0.4, 0.4);                    // (drawn at 2.5 times: gfx_secondfix.trail_board)
		}
	}
}

// the light well's bulkhead lamp over its gate (gfx_secondfix.bulkhead: 60 by 42 drawn, a third of it on the wall): its
// front a wall sprite 6 off the wall, lit (AJ29C0) until the morning puts it out (AJ29D0: PutOut, from Map29.LampOut); its
// top (a flat sprite, AJ29E0) and its two ends (wall sprites, AJ29F0) spawned round it, so that from the kerb over it
// and from either side it is a fitting with a body, not a picture on the wall
class Map29Bulkhead : Actor
{
	const DEPTH = 6;
	const HALF = 10;
	const TALL = 14;
	bool lit;
	Actor pool;
	Default { Radius 4; Height 8; Scale 0.3333; +NOGRAVITY +NOBLOCKMAP +WALLSPRITE +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States
	{
	Spawn:
		AJ29 C -1 Bright;
		Stop;
	Dark:
		AJ29 D -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		lit = true;
		Vector2 fwd = Actor.AngleToVector(angle, 1), right = Actor.AngleToVector(angle - 90, 1);
		Vector2 mid = pos.xy - fwd * (DEPTH / 2.0);
		let top = Map29BulkheadPart(Spawn("Map29BulkheadPart", (mid, pos.z + TALL)));
		if (top) { top.angle = angle; top.bFlatSprite = true; top.bWallSprite = false; top.SetStateLabel("Top"); }
		for (int s = -1; s <= 1; s += 2)
		{
			let e = Spawn("Map29BulkheadPart", (mid + right * (s * HALF), pos.z));
			if (e) e.angle = angle - 90 * s;
		}
		let it = ThinkerIterator.Create("Map29Pool");
		Actor p;
		while (p = Actor(it.Next())) if (Distance2D(p) < 160) pool = p;
	}
	void PutOut()
	{
		if (!lit) return;
		lit = false;
		SetStateLabel("Dark");
		if (pool) pool.bInvisible = true;
	}
}

// a part of the bulkhead: its ends (wall sprites), its top (made a flat sprite by the bulkhead)
class Map29BulkheadPart : Actor
{
	Default { Radius 2; Height 2; Scale 0.3333; +NOGRAVITY +NOBLOCKMAP +WALLSPRITE +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States
	{
	Spawn:
		AJ29 F -1;
		Stop;
	Top:
		AJ29 E -1;
		Stop;
	}
}

// the bulkhead's light on the well's floor (gfx_secondfix.light_pool: 128 across): a flat sprite added to
// the floor round the blue armour; it goes with the lamp (Map29Bulkhead.PutOut)
class Map29Pool : Actor
{
	Default { Radius 2; Height 2; Scale 1.0; RenderStyle "Add"; Alpha 0.8; +NOGRAVITY +NOBLOCKMAP +FLATSPRITE +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States
	{
	Spawn:
		AJ29 G -1 Bright;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		SetOrigin((pos.xy, floorz + 0.5), false);
	}
}

// the stop's post in the square, its clock as the level's: frame k shows Map29.MinuteOf(k) (gfx_secondfix.stop_faces)
class Map29Stop : AjarTownDecor
{
	int step;
	Default { Height 100; }
	States
	{
	Spawn:
		AJ2J A -1;
		Stop;
	Load:                      // only so that these sprites are loaded
		AJ2N A 0;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		Show(0);
	}
	void Show(int k)
	{
		step = clamp(k, 0, Map29.STEPS - 1);
		sprite = GetSpriteIndex(step < 26 ? 'AJ2J' : 'AJ2N');
		frame = step % 26;
	}
	int Minute() { return Map29.MinuteOf(step); }
}

class Map29Leaf : Actor
{
	Default { Radius 20; Height 96; +NOGRAVITY +NOBLOCKMAP +WALLSPRITE +NOINTERACTION +INVISIBLE }
	States { Spawn: AJDT A -1; Stop; }
}

// a street lamp put out: Doom's Column, not lit: its head's yellows and its white (the lit glass, palette 160..167,
// 224..231 and 4) made the greys of unlit glass, AjarLampUnlit (2026-12-11: by day the square's heads, and every
// other lamp's, still showed the lit yellow of Doom's sprite)
class Map29LampOut : Actor
{
	Default { Radius 16; Height 48; +SOLID }
	States { Spawn: COLU A -1; Stop; }
	override void PostBeginPlay() { Super.PostBeginPlay(); A_SetTranslation('AjarLampUnlit'); }      // (src/trnslate.txt)
}

// a bar of the gate, fallen
class Map29Bar : Actor
{
	Default { Radius 2; Height 2; +NOGRAVITY +NOBLOCKMAP +FLATSPRITE +NOINTERACTION }
	States { Spawn: AJ2E A -1; Stop; }
}

class Map29 : EventHandler
{
	const OUTDOOR_TAG = 2990;              // map_secondfix: every sector under the open sky
	const LAMP_TID = 2991;                 // every outdoor lamp
	const VAULT_DOOR_TAG = 2992;           // the strongroom door
	const GATE_LINE = 2994;                // line id: the gate
	const DOOR4_SHUT_TAG = 2989;           // door 4's shutter THEN, closed on its floor until the turn
	const NOW_DOOR = 153;                  // line id: the turn's doorway NOW (its frame end, in the old bus's door 4)
	const THEN_DOOR = 253;                 // ... and THEN (bus 10's door 4)
	const NOW_Y = 6000;                    // NOW's square lies north of this (map_secondfix: MAP22 + (2176, 8896))
	const BUS_FACE_Y = 704;                // bus 10's south face THEN: its doors' blinds 4 behind it (door 4's shutter 8)
	const GATE_BENCH = 2995;               // the benches' tids
	const PORCH_BENCH = 2998;
	const SIT_VH = 14;                     // seated, his eyes this far over the seat (30 over the forecourt: 41 standing)
	const SIT_TICS = 12;                   // sitting down, and standing up: the view goes down or up over this long
	const STAND_TICS = 16;
	const STAND_OFF = 26;                  // on his feet this far before the seat's place
	const FAR_CRASH = 900;                 // the gate's crash heard at the player beyond this (the porch's bench)
	const WORK_DELAY = 70;                 // the night's work told this long after the third line is hung
	const WAIT = 350;                      // the night goes in ten seconds
	const ASK = 350;                       // the second USE that starts the wait comes within this of the first
	const DAY = 224;                       // MAP22's square THEN (map_dayreturn.DAY)
	const STEPS = 49;                      // the clocks' faces (gfx_secondfix.STEPS)
	const SKY_AT = 175;                    // the sky changes half way, under a blend BLEND tics either side
	const BLEND = 14;
	const LAMPS_AT = 270;                  // the lamps go out from here, over LAMPS_OVER
	const LAMPS_OVER = 50;
	const BLINDS_AT = 100;                 // bus 10's blinds go up from here, one each BLINDS_EACH
	const BLINDS_EACH = 40;
	const COMPANY = 50;                    // the turn's company is due this long after the turn (cause 69)
	const GATE_FALLS = 70;                 // the gate comes down two seconds after the turn
	const DAY_SKY = "AJ22SKY";             // MAP22's sky THEN (map_dayreturn.py, the sky transfer)
	const PEACE = "AJM_EMY4";              // MAP22's music THEN, in peace and after the turn (map22.zs AjarDayReturn)
	const FIGHT = "AJM_EMY5";
	const BLIND = "AJNSHT";                // the blinds' slats (map_return_square.BLIND)
	const BLIND_UP = "AJ29BO";
	const TURN_WORDS = "The line runs to the same stop, forty years on.\nSomething is coming the other way.";     // MAP22's
	// (2026-12-11: each door where it is cut and where hung, and the way in; until then "Gallery to shop, plain. ...")
	const SHEET_WORDS = "The fitters' sheet: three doors for the safe deposit.\nPlain: cut in the shop, hung in the gallery.\nBlue: cut in the gallery, hung in the hall.\nRed: cut in the hall, hung in the lobby.\nDoors go in by the roof lantern.\nThe time lock opens at 11.45 in the morning.\nSpares IV and V: at the site.";
	// the strongroom door while the time lock holds it: the morning's time against the clocks' (23.50), and the bench
	const LOCK_WORDS = "The time lock is set for a quarter to twelve in the morning.\nIt is ten to midnight. There is a bench on the porch.";
	const WORK_WORDS = "The three lines are hung: the night's work is done.\nThe vault opens at a quarter to twelve in the morning.\nThe benches are the place to wait.";

	bool morning;              // the morning has come (MorningHasCome)
	int waitFrom;              // the tic the wait began; -1 not yet
	int turnAt;                // the tic the wait ended: the time lock, the turn; -1 not yet
	int askedAt;               // the bench's first USE
	bool skyChanged, gateDown;
	int blindsUp, lampsOut;
	Array<Map29Clock> clocks;
	Map29Stop post;            // the stop's post in the square (stage 2)
	Array<int> outdoor, nightLight;
	Array<Actor> lamps;
	Array<int> lampAt;
	Array<int> blinds;         // bus 10's south doors with their blind down, west to east (their slats' lines)
	Map29Leaf leaf;
	Actor voice;
	PlayerPawn waiter;
	string piece;              // the music asked for last ("": none, the wait)
	// sitting (Seat): the bench he sits on (null: on his feet), a sitting down or standing up under way
	Map29Bench seat, gateBench, porchBench;
	bool startSeated;          // he begins on the gate's bench (set at the load, done in the first tic)
	int moveAt;                // the tic a sitting down or standing up began; -1 none
	bool rising;               // ... standing up (else sitting down)
	Vector3 fromPos, placed;   // (placed: where the sitting down or standing up put him last)
	double fromEye;            // (over the ground: pos.z + the view height)
	int stoodAt;               // the tic he was last on his feet again (the weapon comes up)
	int seatedTics, stands;    // (the tests)
	// the night's work told
	int workDueAt;             // the tic the words are due; -1 not due
	bool workTold;
	int workToldAt, workSays;
	int led;                   // (the tests) how many times a monster NOW was sent through the doorway

	static Map29 Get() { return Map29(EventHandler.Find("Map29")); }
	static bool MorningHasCome() { let m = Get(); return m && m.morning; }
	// AjarAmbush cause 69 (ajar.zs): the turn's company out of door 4
	static bool CompanyDue() { let m = Get(); return m && m.turnAt >= 0 && level.maptime >= m.turnAt + COMPANY; }
	// the minute a clock's face k shows (gfx_secondfix.STEPS)
	static int MinuteOf(int k) { return k <= 0 ? 23 * 60 + 50 : (k - 1) * 15; }
	static string HM(int v) { return String.Format("%d.%02d", v / 60, v % 60); }
	bool Waiting() { return waitFrom >= 0 && !morning; }
	AjarHandler H() { return AjarHandler(EventHandler.Find("AjarHandler")); }
	void Say(string s) { let h = H(); if (h) h.Say(s); }
	void PlayPiece(string s) { piece = s; S_ChangeMusic(s); }

	override void WorldLoaded(WorldEvent e)
	{
		if (e.IsSaveGame) return;
		waitFrom = turnAt = -1;
		askedAt = -100000;
		moveAt = workDueAt = workToldAt = -1;
		stoodAt = -100000;
		piece = "AJM_ENS4";        // (the mapinfo's)
		let ci = ThinkerIterator.Create("Map29Clock");
		Map29Clock c;
		while (c = Map29Clock(ci.Next())) clocks.Push(c);
		let si = level.CreateSectorTagIterator(OUTDOOR_TAG);
		int i;
		while ((i = si.Next()) >= 0) outdoor.Push(i);
		let li = level.CreateActorIterator(LAMP_TID);
		Actor a;
		while (a = li.Next()) lamps.Push(a);
		let bh = ThinkerIterator.Create("Map29Bulkhead");                  // the light well's lamp goes out with them
		while (a = Actor(bh.Next())) lamps.Push(a);
		for (int k = 0; k < lamps.Size(); k++) lampAt.Push(LAMPS_AT + (k * 37) % LAMPS_OVER);
		// bus 10's south doors: the lines whose upper shows the blind's slats, just behind its south face
		for (i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.v1.p.y != l.v2.p.y || l.v1.p.y <= BUS_FACE_Y || l.v1.p.y > BUS_FACE_Y + 6) continue;     // (door 4's shutter, at 712, is no blind)
			bool slats = false;
			for (int s = 0; s < 2; s++)
				if (l.sidedef[s] && TexMan.GetName(l.sidedef[s].GetTexture(Side.top)) ~== BLIND) slats = true;
			if (!slats) continue;
			int k = 0;
			double x = min(l.v1.p.x, l.v2.p.x);
			while (k < blinds.Size() && min(level.lines[blinds[k]].v1.p.x, level.lines[blinds[k]].v2.p.x) < x) k++;
			blinds.Insert(k, i);
		}
		let fi = ThinkerIterator.Create("Map29Leaf");
		leaf = Map29Leaf(fi.Next());
		let vi = ThinkerIterator.Create("Map29Voice");
		Actor v;
		while (v = Actor(vi.Next())) if (v.args[0] == 0) voice = v;          // the strongroom door's (1: the works order)
		let pi = ThinkerIterator.Create("Map29Stop");
		post = Map29Stop(pi.Next());
		let bi = ThinkerIterator.Create("Map29Bench");
		Map29Bench b;
		while (b = Map29Bench(bi.Next())) { if (b.tid == GATE_BENCH) gateBench = b; else if (b.tid == PORCH_BENCH) porchBench = b; }
		startSeated = gateBench != null;
	}

	// --- sitting on a bench -------------------------------------------------------------------------------------------
	static double StandingVH(PlayerPawn mo) { let d = GetDefaultByType((class<PlayerPawn>)(mo.GetClass())); return d ? d.ViewHeight : 41; }
	static double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	Vector3 SeatPos(Map29Bench b) { return (b.pos.xy, FloorAt(b.pos.xy)); }
	Vector3 StandPos(Map29Bench b) { Vector2 p = b.pos.xy + Actor.AngleToVector(b.angle, STAND_OFF); return (p, FloorAt(p)); }
	bool Seated() { return seat != null; }
	void SetEye(PlayerPawn mo, double vh)
	{
		mo.ViewHeight = vh;
		mo.player.viewheight = vh;
		mo.player.deltaviewheight = 0;
	}
	// seat him on bench b: at once (the level's start), or sitting down over SIT_TICS (the wait)
	void SitOn(PlayerPawn mo, Map29Bench b, bool now)
	{
		if (!mo || !mo.player || !b) return;
		seat = b;
		rising = false;
		if (now)
		{
			moveAt = -1;
			Vector3 p = SeatPos(b);
			mo.SetOrigin(p, false);
			mo.ClearInterpolation();
			mo.angle = b.angle;
			mo.vel = (0, 0, 0);
			SetEye(mo, SIT_VH);
			return;
		}
		moveAt = level.maptime;
		fromPos = placed = mo.pos;
		fromEye = mo.pos.z + mo.player.viewheight;
	}
	void StandUp(PlayerPawn mo)
	{
		if (!seat || !mo || !mo.player || (moveAt >= 0 && rising)) return;
		rising = true;
		moveAt = level.maptime;
		fromPos = placed = mo.pos;
		fromEye = mo.pos.z + mo.player.viewheight;
		mo.player.cheats |= CF_FROZEN;
	}
	void OnHisFeet(PlayerPawn mo)
	{
		seat = null;
		moveAt = -1;
		rising = false;
		stoodAt = level.maptime;
		stands++;
		if (mo && mo.player)
		{
			mo.player.cheats &= ~CF_FROZEN;
			SetEye(mo, StandingVH(mo));
		}
	}
	void SeatTick(PlayerPawn mo)
	{
		let psp = mo.player.FindPSprite(PSP_WEAPON);
		if (!seat)
		{
			if (psp && level.maptime - stoodAt <= 14) psp.y = max(WEAPONTOP, psp.y - 8);     // the weapon comes up again
			return;
		}
		if (psp) psp.y = min(WEAPONBOTTOM, psp.y + 8);                // seated: the weapon down
		if (moveAt >= 0)
		{
			if ((mo.pos.xy - placed.xy).Length() > 48) { OnHisFeet(mo); return; }     // put elsewhere by a script
			int n = rising ? STAND_TICS : SIT_TICS;
			double f = min(1.0, (level.maptime - moveAt) / double(n));
			f = f * f * (3 - 2 * f);
			Vector3 to = rising ? StandPos(seat) : SeatPos(seat);
			double toEye = to.z + (rising ? StandingVH(mo) : double(SIT_VH));
			Vector3 p = fromPos + (to - fromPos) * f;
			mo.SetOrigin(p, true);
			placed = p;
			mo.vel = (0, 0, 0);
			SetEye(mo, max(4.0, fromEye + (toEye - fromEye) * f - p.z));
			if (f >= 1)
			{
				if (rising) OnHisFeet(mo);
				else moveAt = -1;
			}
			return;
		}
		Vector3 sp = SeatPos(seat);
		double off = (mo.pos.xy - sp.xy).Length();
		if (off > 48) { OnHisFeet(mo); return; }                       // put elsewhere by a script: on his feet at once
		seatedTics++;
		if (Waiting()) { mo.vel = (0, 0, 0); SetEye(mo, SIT_VH); return; }
		if (off > 0.5 || mo.player.cmd.forwardmove || mo.player.cmd.sidemove || mo.player.cmd.upmove || mo.player.cmd.yaw
			|| (mo.player.cmd.buttons & (BT_ATTACK | BT_ALTATTACK | BT_JUMP | BT_CROUCH)))
		{
			StandUp(mo);
			return;
		}
		mo.vel = (0, 0, 0);
		SetEye(mo, SIT_VH);
	}

	// --- the bench and the strongroom door -------------------------------------------------------------------------
	void UseBench(Actor who, Map29Bench b)
	{
		if (morning) { Say("A quarter to twelve."); return; }
		if (Waiting()) return;
		if (level.maptime - askedAt <= ASK) { StartWait(who, b); return; }
		askedAt = level.maptime;
		Say("Sit, and wait for the morning?\nUSE again to wait.");
	}

	void UseLock(Actor who)
	{
		if (!morning) Say(LOCK_WORDS);
	}

	// --- the night's work told ---------------------------------------------------------------------------------------
	// each bay holds its own door: 104 the plain blank, 102 BLUE, 105 RED (VIOLET in one is not the night's work)
	bool LinesHung()
	{
		let h = H();
		if (!h) return false;
		static const int BAYS[] = { 104, 102, 105 };
		for (int k = 0; k < 3; k++)
		{
			let f = h.FindFrame(BAYS[k]);
			if (!f || !f.door || f.door.Colour() == 5) return false;
		}
		return true;
	}
	void WorkTick()
	{
		if (workTold || morning || level.maptime % 5) return;
		if (!LinesHung()) { workDueAt = -1; return; }
		if (workDueAt < 0) workDueAt = level.maptime + WORK_DELAY;
		else if (level.maptime >= workDueAt)
		{
			workTold = true;
			workToldAt = level.maptime;
			Say(WORK_WORDS);
			workSays++;
			if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the night's work told at t=%d", level.maptime);
		}
	}

	// --- the wait --------------------------------------------------------------------------------------------------
	void StartWait(Actor who, Map29Bench b)
	{
		let pp = PlayerPawn(who);
		if (!pp || !pp.player || waitFrom >= 0) return;
		waiter = pp;
		waitFrom = level.maptime;
		pp.player.cheats |= CF_TOTALLYFROZEN;
		pp.vel = (0, 0, 0);
		if (b && seat != b) SitOn(pp, b, false);
		nightLight.Clear();
		for (int i = 0; i < outdoor.Size(); i++) nightLight.Push(level.sectors[outdoor[i]].lightlevel);
		PlayPiece("");
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the wait begins at t=%d on the %s bench", level.maptime, b == porchBench ? "porch's" : b ? "gate's" : "no");
	}

	override void WorldTick()
	{
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (mo && mo.player)
		{
			if (startSeated) { startSeated = false; SitOn(mo, gateBench, true); }
			SeatTick(mo);
			WorkTick();
		}
		if (Waiting()) PassTheNight();
		if (turnAt < 0) return;
		int t = level.maptime - turnAt;
		if (!gateDown && t >= GATE_FALLS) GateFalls();
		if (t >= COMPANY && t % 35 == 0) LeadOut(mo);
	}

	// The turn's company stands NOW: each monster in NOW's square is sent through the doorway after him, as a monster
	// that saw him leave by a door (AjarSense.Follow), while he is not NOW himself. One that has another target (a
	// monster that hurt it) is set on him again first.
	void LeadOut(PlayerPawn mo)
	{
		if (!mo || mo.health <= 0 || mo.pos.y > NOW_Y) return;
		let h = H();
		Line l = h ? h.FindLine(NOW_DOOR) : null;
		if (!l) return;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || a.health <= 0 || a.pos.y < NOW_Y) continue;
			let s = AjarSense(a.FindInventory("AjarSense"));
			if (!s) continue;
			if (!a.target || a.target.health <= 0 || (a.target != mo && !(s.lure && a.target == s.lure))) a.target = mo;
			if (s.via == l && level.time < s.viaUntil - 700) continue;      // (on its way: given again every 10 seconds)
			s.Follow(l, mo);
			if (s.via == l)
			{
				led++;
				if (a.SeeState && a.InStateSequence(a.CurState, a.SpawnState)) a.SetState(a.SeeState);
			}
		}
	}

	void PassTheNight()
	{
		int t = level.maptime - waitFrom;
		let mo = waiter;
		if (mo)
		{
			double face = seat ? seat.angle : 90;
			mo.vel = (0, 0, 0);
			mo.angle += clamp(Actor.DeltaAngle(mo.angle, face), -6, 6);
			mo.pitch += clamp(-mo.pitch, -3, 3);
			if (abs(t - SKY_AT) <= BLEND) mo.A_SetBlend("f4 ec dc", 0.85 * (1.0 - abs(t - SKY_AT) / double(BLEND)), 2);
		}
		double f = min(1.0, t / double(WAIT));
		for (int i = 0; i < outdoor.Size(); i++)
			level.sectors[outdoor[i]].SetLightLevel(int(nightLight[i] + (DAY - nightLight[i]) * f + 0.5));
		if (t >= SKY_AT) ChangeSky();
		for (int i = 0; i < clocks.Size(); i++) if (clocks[i]) clocks[i].Show(min(t, WAIT) * (STEPS - 1) / WAIT);
		if (post) post.Show(min(t, WAIT) * (STEPS - 1) / WAIT);
		for (int i = 0; i < lamps.Size(); i++) if (lamps[i] && t >= lampAt[i]) LampOut(i);
		while (blindsUp < blinds.Size() && t >= BLINDS_AT + blindsUp * BLINDS_EACH) BlindUp(blindsUp++);
		if (t >= WAIT) EndWait();
	}

	void ChangeSky()
	{
		if (skyChanged) return;
		skyChanged = true;
		level.ChangeSky(TexMan.CheckForTexture(DAY_SKY, TexMan.Type_Any), level.skytexture2);
	}

	void LampOut(int i)
	{
		let a = lamps[i];
		lamps[i] = null;
		if (!a) return;
		if (a is "Map29Bulkhead") { Map29Bulkhead(a).PutOut(); lampsOut++; return; }
		let o = Actor.Spawn("Map29LampOut", a.pos);
		if (o) { o.angle = a.angle; o.ChangeTid(LAMP_TID); }
		a.Destroy();
		lampsOut++;
	}

	void BlindUp(int k)
	{
		Line l = level.lines[blinds[k]];
		for (int s = 0; s < 2; s++)
			if (l.sidedef[s] && TexMan.GetName(l.sidedef[s].GetTexture(Side.top)) ~== BLIND)
				l.sidedef[s].SetTexture(Side.top, TexMan.CheckForTexture(BLIND_UP, TexMan.Type_Any));
	}

	// door 4's shutter: raised at the turn, the doorway open (or shut again: the tests). Since the bus is a block (task
	// square-29, 2026-12-13: tools/map_secondfix.py bus_block) the shutter is the head of the bus over door 4's place, a
	// 3D floor from the ground to the bus's top; its control sector (off the map) carries DOOR4_SHUT_TAG, and its floor
	// is the head's bottom: 0 shut, 96 open. ShutterGap: the room under the head.
	double ShutterGap()
	{
		let it = level.CreateSectorTagIterator(DOOR4_SHUT_TAG);
		int i = it.Next();
		if (i < 0) return 0;
		Sector s = level.sectors[i];
		return s.floorplane.ZAtPoint(s.centerspot);
	}
	bool DoorwayOpen() { return ShutterGap() > 90; }
	void OpenDoorway()
	{
		let it = level.CreateSectorTagIterator(DOOR4_SHUT_TAG);
		int i;
		while ((i = it.Next()) >= 0)
		{
			Sector s = level.sectors[i];
			s.MoveFloor(4096, s.floorplane.PointToDist(s.centerspot, 96), -1, 1, false, true);   // (dest: the plane's distance)
		}
	}

	// The end of the wait: 11.45. The time lock opens; the turn.
	void EndWait()
	{
		if (morning) return;
		morning = true;
		turnAt = level.maptime;
		for (int i = 0; i < clocks.Size(); i++) if (clocks[i]) clocks[i].Show(STEPS - 1);
		if (post) post.Show(STEPS - 1);
		for (int i = 0; i < outdoor.Size(); i++) level.sectors[outdoor[i]].SetLightLevel(DAY);
		ChangeSky();
		for (int i = 0; i < lamps.Size(); i++) LampOut(i);
		while (blindsUp < blinds.Size()) BlindUp(blindsUp++);
		if (waiter && waiter.player)
		{
			waiter.player.cheats &= ~CF_TOTALLYFROZEN;
			if (seat) StandUp(waiter);                                  // he gets up from the bench
		}
		PlayPiece(PEACE);
		// the time lock
		level.ExecuteSpecial(11 /* Door_Open */, null, null, false, VAULT_DOOR_TAG, 8);
		if (voice) voice.A_StartSound("doors/dr2_open", CHAN_AUTO, 0, 1.0, ATTN_NORM, 0.6);
		// the turn: the clocked door hung in door 4, open onto the same stop forty years on: the doorway's shutter goes
		if (leaf)
		{
			leaf.bInvisible = false;
			leaf.A_StartSound("plats/pt1_stop", CHAN_AUTO, 0, 1.0, ATTN_NONE, 0.7);     // the door set (ajar.zs SET_SOUND)
		}
		OpenDoorway();
		Say(TURN_WORDS);
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the morning at t=%d: 11.45, the time lock, the turn", level.maptime);
	}

	// Two seconds after the turn: the gate's bars come down, the square is open ground
	void GateFalls()
	{
		gateDown = true;
		TextureID none;
		none.SetNull();
		Vector2 a = (0, 0), b = (0, 0);
		let it = level.CreateLineIdIterator(GATE_LINE);
		int i, n = 0;
		while ((i = it.Next()) >= 0)
		{
			Line l = level.lines[i];
			for (int s = 0; s < 2; s++) if (l.sidedef[s]) l.sidedef[s].SetTexture(Side.mid, none);
			if (!n++) { a = l.v1.p; b = l.v2.p; }
			else { if (l.v1.p.x < a.x) a = l.v1.p; if (l.v2.p.x > b.x) b = l.v2.p; if (l.v2.p.x < a.x) a = l.v2.p; if (l.v1.p.x > b.x) b = l.v1.p; }
		}
		level.ExecuteSpecial(55 /* Line_SetBlocking */, null, null, false, GATE_LINE, 0, 1 | 2 | 4 | 8 | 32);
		// a few bars on the ground either side of where the gate stood
		static const double ALONG[] = { 0.12, 0.3, 0.55, 0.78, 0.9 };
		static const double OFF[] = { -26, 18, -12, 34, -40 };
		static const double TURN[] = { 70, 115, 20, 160, 95 };
		Vector2 mid = (a + b) / 2;
		for (int k = 0; k < 5; k++)
		{
			Vector2 p = a + (b - a) * ALONG[k] + (0, OFF[k]);
			let bar = Actor.Spawn("Map29Bar", (p, level.PointInSector(p).floorplane.ZatPoint(p) + 0.5));
			if (bar) bar.angle = TURN[k];
		}
		let s = Actor.Spawn("Map29Bar", (mid, level.PointInSector(mid).floorplane.ZatPoint(mid) + 0.5));
		if (s)
		{
			s.angle = 5;
			s.A_StartSound("world/barrelx", CHAN_AUTO, 0, 1.0, ATTN_NORM, 0.5);
			s.A_StartSound("doors/dr2_clos", CHAN_AUTO, 0, 1.0, ATTN_NORM, 0.7);
			// far off (the porch's bench, 2700 down the street), the crash carries to him all the same, fainter
			let mo = players[consoleplayer].mo;
			if (mo && mo.Distance2D(s) > FAR_CRASH) mo.A_StartSound("world/barrelx", CHAN_AUTO, 0, 0.45, ATTN_NONE, 0.5);
		}
		PlayPiece(FIGHT);
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the gate comes down at t=%d", level.maptime);
	}

	// (the tests) the morning at once, from wherever the player is
	void MorningNow(PlayerPawn mo)
	{
		if (morning) return;
		if (waitFrom < 0) StartWait(mo, null);
		EndWait();
	}
}
