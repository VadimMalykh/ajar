// MAP29 "Second Fix", stage 1: the morning (tools/map_secondfix.py, THE MORNING; PLAN.md, "MAP29"). The level's own
// handler, Map29 (MAP29's mapinfo entry), and its things:
//   * Map29Clock (20570): a clock face on a wall (a wall sprite, its bottom at the thing's height), args[0] 0 a street
//     clock (the night lab's lit face, gfx_night.clock "going": sprites AJ2A, AJ2B), 1 the lobby's (no glow, a brass
//     rim: AJ2C, AJ2D); args[1] its size in per cent. Frame k of those shows Map29.MinuteOf(k) (gfx_secondfix.STEPS):
//     0 is 23.50, then 0.00 to 11.45 by quarters of an hour. All three stand at 23.50 through the night.
//   (Map29Bench, 20571, the benches where the night was waited out, the level begun seated on the gate's: gone in the
//   fourth version, 2026-12-14. The gate's bench is furniture; he starts standing on the forecourt before it. How the
//   wait begins now is stage 2's: StartWait, PassTheNight, EndWait stand, called by the tests' MorningNow.)
//   * Map29Board (20577): VAULT OPENS 11.45 A.M. on the porch's pier (a wall sprite, AJ2GA0 at half its size).
//   * Map29Voice (20572, tid 2996): the strongroom door's mouth: USE while the time lock holds it says why.
//   * Map29Leaf (20573): the clocked door's leaf (AJDT, the clocked door's own sprite) standing open in door 4 of bus
//     10, unseen until the marine of the turn's scene sets it there: scenery, nobody takes it.
//   * Map29Camera, Map29Marine, Map29Pack (stage 3, spawned for the turn's scene, gone after it): the camera, the marine
//     (loop.zs LoopFigure) and the clocked door under his arm (loop.zs LoopPack with the leaf's picture).
// The wait (WAIT tics): the player frozen where he stands, turned to the gate; the light of every sector tagged
// OUTDOOR_TAG from its night's value up to DAY (MAP22's square THEN); the sky from the night's to MAP22's day sky
// (level.ChangeSky at SKY_AT, under a short pale blend); the clocks' hands from 23.50 to 11.45; the street lamps (tid
// LAMP_TID, Doom's Column) put out one by one near the end (each made a Map29LampOut: the same lamp, unlit); bus 10's
// blinds up, door by door (their upper AJNSHT made AJ29BO, door 4 left); the night's music stopped. At its end, in one
// tic (EndWait): the clocks at 11.45, the day's music THEN (MAP22's PEACE), the time lock opens (Door_Open on
// VAULT_DOOR_TAG, a heavy sound at the door), and the turn is shown (stage 3, 2026-12-16: BeginScene, SceneTick; he
// still frozen, and not to be hurt): from a camera on the forecourt through the gate's bars, the marine carries the
// clocked door along bus 10 to door 4 and sets it (the leaf shows, the sound of a door set), walks on out of the
// view and is gone; then the fixed doorway behind the leaf opens onto NOW's square at night (its shutter, tag
// DOOR4_SHUT_TAG, raised: tools/map_secondfix.py, the turn's doorway), and a second on the view goes back to him
// (Turn): he is free, MAP22's words are said, and turnAt is that tic. GATE_FALLS tics on (two seconds) the gate's
// bars come down with a crash (their texture gone at both sides, Line_SetBlocking clears the line: the square is open
// ground), heard far off as well, and the music is MAP22's fight; from COMPANY tics on the turn's company is due
// (ajar.zs AmbushTick cause 69, CompanyDue: the first wave comes a moment after, the others by their `after`). The
// company stands NOW, in NOW's square before the old bus's door 4, and LeadOut sends each through the doorway
// (AjarSense.Follow, enemies.zs: as a monster that saw the player leave by a door), every second, while the player is
// not NOW himself. The tests' MorningNow gives the end of the wait and the turn at once, with no scene.
// MorningHasCome(): the morning has come (a later stage asks).
// The night's work told (Vadim's second play, 2026-12-10): the first time the two lines hang where they go (the fourth
// version, 2026-12-14: RED in the night room's brass frame 190, YELLOW in frame b, 106) before the morning, WORK_WORDS,
// WORK_DELAY tics after the hang's own words.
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

// the board on the porch's pier: VAULT OPENS 11.45 A.M. (gfx_secondfix.porch_board: 256 by 112, half of it)
class Map29Board : Actor
{
	Default { Radius 4; Height 8; Scale 0.5; +NOGRAVITY +NOBLOCKMAP +WALLSPRITE +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States { Spawn: AJ2G A -1; Stop; }
}

// a board of a way's hours (the fourth version, stage 2; gfx_secondfix.make_hours, drawn at twice its size): args[0]
// 0 the Palace's (AJ29H0), 1 the fitters' yard's (AJ29I0), 2 the market's (AJ29J0)
class Map29Hours : Actor
{
	Default { Radius 4; Height 8; Scale 0.5; +NOGRAVITY +NOBLOCKMAP +WALLSPRITE +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States
	{
	Spawn:
		AJ29 H -1;
		Stop;
	Yard:
		AJ29 I -1;
		Stop;
	Market:
		AJ29 J -1;
		Stop;
	Dock:
		AJ29 N -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		if (args[0] == 1) SetStateLabel("Yard");
		else if (args[0] == 3) SetStateLabel("Dock");
		else if (args[0] == 2) SetStateLabel("Market");
	}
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
		else if (args[0] >= 2) m.UseHours(self, activator);    // a way by the hour (the fourth version, stage 2)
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
	BrassTop:                  // (map29town.zs Map29CageLamp's, of brass)
		AJ29 L -1;
		Stop;
	BrassEnd:
		AJ29 M -1;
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

// The turn seen (stage 3): the camera on the forecourt, looking through the gate's bars at door 4 (Map29.BeginScene)
class Map29Camera : Actor
{
	Default { +NOINTERACTION +NOBLOCKMAP +NOGRAVITY +INVISIBLE +DONTSPLASH; CameraHeight 0; Radius 1; Height 1; }
	States { Spawn: TNT1 A -1; Stop; }
}

// ... the marine who hangs the clocked door in door 4: MAP30's figure (loop.zs LoopFigure: the player's own sprites in
// his colours, not solid, not shot, never a target), its own class so that the tests find it
class Map29Marine : LoopFigure
{
}

// ... and the clocked door under his arm: LoopPack's panel with the clocked door's picture (Map29Leaf's)
class Map29Pack : LoopPack
{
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
	const BUS_NORTH_Y = 848;               // its north face: doors 7 and 8 (their blinds 4 behind it), up with the last of the south's
	const BUS_FACE_Y = 704;                // bus 10's south face THEN: its doors' blinds 4 behind it (door 4's shutter 8)
	const FAR_CRASH = 900;                 // the gate's crash heard at the player beyond this
	const WORK_DELAY = 70;                 // the night's work told this long after the last line is hung
	const WAIT = 350;                      // the night goes in ten seconds
	const BRASS_FRAME = 190;               // the Palace's back room's frame, RED's alone (brass, the way out's too, until 2026-12-23), frame b (YELLOW's)
	const WAY_OUT_FRAME = 128;             // the way out: the brass frame in the night room over NOW's shelter (map_secondfix NOW_FRAME)
	const FRAME_B = 106;
	const FACE = 90;                       // the wait: he turns to the gate (north)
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
	const BRASS_VOICE_TID = 2999;          // the shelter's brass door THEN (map_secondfix.SHELTER_VOICE_TID; then.zs AjarThenLocked)
	const BRASS_LOCK = 47;                 // ... MAP22's lock on it: keys 3 and 4 (src/lockdefs.txt)
	const DAY_SKY = "AJ22SKYM";            // MAP22's sky THEN the other way round (gfx_sametown.py): MAP22 and MAP30 show it by a
	                                       // sky transfer, which mirrors it; the level's own sky does not, and the sun stood in the north
	const PEACE = "AJM_EMY4";              // MAP22's music THEN, in peace and after the turn (map22.zs AjarDayReturn)
	const FIGHT = "AJM_EMY5";
	const BLIND = "AJNSHT";                // the blinds' slats (map_return_square.BLIND)
	const BLIND_UP = "AJ29BO";
	const TURN_WORDS = "The line runs to the same stop, forty years on.\nSomething is coming the other way.";     // MAP22's
	// (2026-12-11: each door where it is cut and where hung, and the way in; until then "Gallery to shop, plain. ...")
	const SHEET_WORDS = "The fitters' sheet: two doors for the safe deposit.\nRed: cut in the hall, hung in the night room.\nYellow: cut in the back rooms, hung in the Palace.\nDoors go in by the roof lantern.\nThe time lock opens at 11.45 in the morning.\nSpares IV and V: at the site.";
	// the strongroom door while the time lock holds it: the morning's time against the clocks' (23.50)
	const LOCK_WORDS = "The time lock is set for a quarter to twelve in the morning.\nIt is ten to midnight.";
	const WORK_WORDS = "The two lines are hung: the night's work is done.\nThe vault opens at a quarter to twelve in the morning.";

	// --- The turn seen (stage 3, 2026-12-16) ---------------------------------------------------------------------------
	// At the end of the wait he is most often 3,400 south of the gate, so the turn is shown to him (BeginScene,
	// SceneTick): from a camera on the forecourt by the gate (CAM_*), looking north through the gate's bars at door 4
	// with a narrow view (CAM_FOV), the marine (Map29Marine) comes along bus 10's south face from the west (from FromX(),
	// out of the camera's view) with the clocked door under his arm (Map29Pack), stops at door 4 (DOOR4_X, ROUTE_Y),
	// turns to it and sets the door (the pack gone, the leaf shown, the sound of a door set), pauses, turns east and
	// walks on until the camera cannot see him (CamSees), and is gone. Then door 4's doorway opens and is held a second,
	// and the view goes back to him (Turn). He is frozen from the wait on and cannot be hurt through the scene (his
	// bInvulnerable as it was before, after it).
	const CAM_X = 2276;                    // 50 south of the gate's bars (x 2224..2352 at y 48; 2 wide every 8, 6 between),
	const CAM_Y = -2;                      // in line with door 4 through a space between two of them; so high that the
	const CAM_Z = 100;                     // bench and the tub in the square are under its view of him, and of the gate
	const CAM_FOV = 28;                    // only the bars show (its rails and lock box under or over the view): he is more
	const AIM_Z = 50;                      // than a fifth of the picture's height at door 4, about 690 off
	const ROUTE_Y = 684;                   // his way along bus 10's south face (its pavement, y 656..704, floor 0)
	const DOOR4_X = 2240;                  // door 4's middle (x 2208..2272)
	const WALK_SPEED = 4.0;                // a tic (loop.zs's figure's)
	const TURN_SPEED = 15.0;
	const PACK_SIDE = 14;                  // the door carried this far to his left
	const SET_AFTER = 10;                  // turned to door 4, he sets the door after this
	const SET_PAUSE = 24;                  // and stands this long before he walks on
	const OPEN_AFTER = 6;                  // gone, door 4's doorway opens after this
	const HOLD_OPEN = 35;                  // and is seen open this long before the view goes back to him
	const WIDE = 1.5;                      // he is out of view on screens up to this much wider than 4:3 (16:9 is 1.33)
	const BODY = 40;                       // his half-width with the door at his side

	// --- The ways by the hour (the fourth version, stage 2, 2026-12-14; tools/puzzle29v4.py WAYS) ---------------------
	// Each changes at its hour on the running clocks during the wait (Hours(step), idempotent; EndWait makes them all):
	// 0.00 the Palace's doors shut (PALACE_DOOR_TAG) and its back exit locked (EXIT_TAG, its lines' Door_Raise taken
	// off); 6.00 the archway's iron gate (ARCH_GATE_ID: MAP30 THEN's, AJ8XG) and the wicket bolted (WICKET_ID); 8.00
	// the market's gates gone (MARKET_GATE_ID), its leaves folded back (MARKET_LEAF_TAG), and the staff door locked
	// (NIGHT_DOOR_TAG's line); 11.45 the stair's grille open with the time lock (GRILLE_ID). The dock as it is.
	const PALACE_DOOR_TAG = 2981;          // tools/map_secondfix_town.py
	const EXIT_TAG = 2964;
	const MARKET_GATE_ID = 2980;
	const MARKET_LEAF_TAG = 2993;
	const LEAF_TOP = 200;                  // the leaves' top (the hall's floor 8 and 192: MARKET_LEAF_TAG's floor rises to it)
	const ARCH_GATE_ID = 2978;             // tools/map_secondfix_v4.py
	const WICKET_ID = 2979;
	const NIGHT_DOOR_TAG = 2987;
	const GRILLE_ID = 2977;                // tools/map_secondfix.py SERVICE_GRILLE
	const HOURS_TID = 2995;                // the voices of the ways (Map29Voice args[0] 2..7)
	const AT_MIDNIGHT = 1;                 // the clocks' faces (MinuteOf): 0.00, 6.00, 8.00, 11.45
	const AT_SIX = 25;
	const AT_EIGHT = 33;
	const AT_NOON = 48;
	const ARCH_BARS = "AJ8XG";             // MAP08's iron gate, as MAP30 THEN's archway (map_asyouwere GATE_BARS)
	const WICKET_BOLTED = "AJ29WK";        // gfx_secondfix.wicket_door
	const PALACE_WORDS = "The Palace opens at two.";
	const YARD_WORDS = "The yard is locked by day.\nThe safe deposit has a stair to the roofs.";     // (stage 3: the roof stair)
	const WICKET_WORDS = "Bolted.";
	const STAFF_WORDS = "Locked in market hours.";
	const MARKET_WORDS = "The market opens at eight.";
	const GRILLE_WORDS = "Locked with the vault: a quarter to twelve.";
	// The morning comes by itself: at night, the night's work done and told (LinesHung, WORK_WORDS said), he alive and
	// on his feet on the street's open ground (STREET_*: the carriageway, pavements and forecourt from the viaduct to
	// the gate), at least CLEAR from every way that changes with the hour, and no monster awake with him its target.
	const STREET_X1 = 2048; const STREET_X2 = 2400; const STREET_Y1 = -3840; const STREET_Y2 = 48;
	const CLEAR = 96;
	// --- The turn's company walks to him (stage 3, 2026-12-16; tools/map_secondfix.py PATROL_*) ------------------------
	// Each monster that comes NOW after the turn (WorldThingSpawned) is the turn's company. LeadOut sends it through the
	// doorway while it is NOW; once it is out of door 4 THEN (its AjarSense done with the opening) Patrol gives it Doom's
	// own patrol: the first point of one of the two chains (by turns) as its goal and target, chasegoal off, so that
	// Doom's chase walks it through the fallen gate and down the High Street to one of the market's west gateways and
	// one that sees him on the way fights (Doom's chase looks all round for him while its target is a point). One that
	// sees him as it comes out THEN (he by the gate, in the square) is not given a walk: it fights him there, as before.
	// At a chain's end, or once it has had him for its target, it is left to Doom's chase and AjarSense (target him).
	const PATROL_TID = 2900;               // chain k's first point: PATROL_TID + 20 k
	const PATROL_CHAINS = 2;

	bool morning;              // the morning has come (MorningHasCome)
	int waitFrom;              // the tic the wait began; -1 not yet
	int turnAt;                // the tic the wait ended: the time lock, the turn; -1 not yet
	bool skyChanged, gateDown;
	int blindsUp, lampsOut;
	Array<Map29Clock> clocks;
	Map29Stop post;            // the stop's post in the square (stage 2)
	Array<int> outdoor, nightLight;
	Array<int> fronts, nightFront;         // sides: the houses' fronts round the square, a light of their own (no pool's steps on them)
	Array<Actor> lamps;
	Array<int> lampAt;
	Array<int> northBlinds;    // doors 7 and 8 on its north face, the same
	Array<int> blinds;         // bus 10's south doors with their blind down, west to east (their slats' lines)
	Map29Leaf leaf;
	Actor voice;
	PlayerPawn waiter;
	string piece;              // the music asked for last ("": none, the wait)
	// the night's work told
	int workDueAt;             // the tic the words are due; -1 not due
	bool workTold;
	int workToldAt, workSays;
	int led;                   // (the tests) how many times a monster NOW was sent through the doorway
	int hoursDone;             // the ways by the hour changed so far (bits: 1 midnight, 2 six, 4 eight, 8 noon)
	Array<Actor> hoursVoices;
	// the turn seen (BeginScene): the tic it began (-1 not yet), its step and the step's tics
	int sceneFrom, sceneStep, stepT;
	Map29Camera cam;
	Map29Marine fig;
	Map29Pack pack;
	bool packOn;
	bool wasInvulnerable;      // his own, before the scene: given back after it
	double camX, camY, camZ, camFov;     // (CAM_*; the tests may try others before the scene)
	int figMadeAt, figGoneAt, figBlocked, leafAt, doorwayAt, turnSays;   // (the tests)
	Vector2 figFrom, figLast;
	// the turn's company (Patrol): each monster, the tic it came, and its walk: 0 not out THEN yet, 1 + k on chain k,
	// -1 left to Doom (it saw him, or its walk is done)
	Array<Actor> doorCompany;
	Array<int> doorCompanyAt, walkOf;
	int walkers;
	string whyNot;             // (the tests) why the morning has not begun, as of the last look
	bool testHold;             // (the tests) the morning held while the conditions are looked at (whyNot still kept)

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
		workDueAt = workToldAt = -1;
		sceneFrom = figMadeAt = figGoneAt = leafAt = doorwayAt = -1;
		camX = CAM_X; camY = CAM_Y; camZ = CAM_Z; camFov = CAM_FOV;
		piece = "AJM_ENS4";        // (the mapinfo's)
		let ci = ThinkerIterator.Create("Map29Clock");
		Map29Clock c;
		while (c = Map29Clock(ci.Next())) clocks.Push(c);
		let si = level.CreateSectorTagIterator(OUTDOOR_TAG);
		int i;
		while ((i = si.Next()) >= 0) outdoor.Push(i);
		for (i = 0; i < level.sides.Size(); i++)
			if ((level.sides[i].Flags & Side.WALLF_ABSLIGHTING) && level.sides[i].sector && outdoor.Find(level.sides[i].sector.Index()) < outdoor.Size()) fronts.Push(i);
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
			if (l.v1.p.y != l.v2.p.y) continue;
			bool north = l.v1.p.y < BUS_NORTH_Y && l.v1.p.y >= BUS_NORTH_Y - 6;
			if (!north && (l.v1.p.y <= BUS_FACE_Y || l.v1.p.y > BUS_FACE_Y + 8 || abs((l.v1.p.x + l.v2.p.x) / 2 - DOOR4_X) < 40)) continue;     // (door 4's shutter is no blind)
			bool slats = false;
			for (int s = 0; s < 2; s++)
				if (l.sidedef[s] && TexMan.GetName(l.sidedef[s].GetTexture(Side.top)) ~== BLIND) slats = true;
			if (!slats) continue;
			if (north) { northBlinds.Push(i); continue; }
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
		let hi = level.CreateActorIterator(HOURS_TID);
		while (a = hi.Next()) hoursVoices.Push(a);
	}

	// --- the ways by the hour ------------------------------------------------------------------------------------------
	void Lines(int id, string tex, bool shut)
	{
		TextureID t;
		if (tex == "") t.SetNull(); else t = TexMan.CheckForTexture(tex, TexMan.Type_Any);
		let it = level.CreateLineIdIterator(id);
		int i;
		while ((i = it.Next()) >= 0)
		{
			Line l = level.lines[i];
			for (int k = 0; k < 2; k++) if (l.sidedef[k]) l.sidedef[k].SetTexture(Side.mid, t);
			if (shut) l.flags |= Line.ML_BLOCKING | Line.ML_BLOCKMONSTERS;
			else l.flags &= ~(Line.ML_BLOCKING | Line.ML_BLOCKMONSTERS);
		}
	}
	// a door's lines with Door_Raise on tag made a voice's (Thing_Activate HOURS_TID): no longer opened by USE
	void Lock(int tag)
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.special != 12 || l.args[0] != tag) continue;
			l.special = 130;
			l.args[0] = HOURS_TID;
			l.args[1] = l.args[2] = 0;
		}
		level.ExecuteSpecial(10 /* Door_Close */, null, null, false, tag, 32);
	}
	void Noise(int id, bool line, string snd)
	{
		Vector2 p = (0, 0);
		int n = 0;
		if (line)
		{
			let it = level.CreateLineIdIterator(id);
			int i;
			while ((i = it.Next()) >= 0) { p += (level.lines[i].v1.p + level.lines[i].v2.p) / 2; n++; }
		}
		else
		{
			let it = level.CreateSectorTagIterator(id);
			int i;
			while ((i = it.Next()) >= 0) { p += level.sectors[i].centerspot; n++; }
		}
		if (!n) return;
		p /= n;
		let a = Actor.Spawn("Map29Whirr", (p, level.PointInSector(p).floorplane.ZatPoint(p) + 48));
		if (a) a.A_StartSound(snd, CHAN_AUTO, 0, 1.0, ATTN_NORM);
	}
	void Hours(int step)
	{
		if (step >= AT_MIDNIGHT && !(hoursDone & 1))
		{
			hoursDone |= 1;
			Lock(EXIT_TAG);
			level.ExecuteSpecial(10 /* Door_Close */, null, null, false, PALACE_DOOR_TAG, 16);
			if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info 0.00: the Palace shut");
		}
		if (step >= AT_SIX && !(hoursDone & 2))
		{
			hoursDone |= 2;
			Lines(ARCH_GATE_ID, ARCH_BARS, true);
			Lines(WICKET_ID, WICKET_BOLTED, true);
			Noise(ARCH_GATE_ID, true, "doors/dr2_clos");
			Noise(WICKET_ID, true, "doors/dr1_clos");
			if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info 6.00: the yard locked, the wicket bolted");
		}
		if (step >= AT_EIGHT && !(hoursDone & 4))
		{
			hoursDone |= 4;
			Lines(MARKET_GATE_ID, "", false);
			let it = level.CreateSectorTagIterator(MARKET_LEAF_TAG);
			int i;
			while ((i = it.Next()) >= 0)
			{
				Sector sec = level.sectors[i];
				double z = sec.floorplane.ZAtPoint(sec.centerspot);
				if (z < LEAF_TOP - 1) sec.MoveFloor(4096, sec.floorplane.PointToDist(sec.centerspot, LEAF_TOP), -1, 1, false, true);
				sec.SetTexture(Sector.floor, TexMan.CheckForTexture("AJTRIMF", TexMan.Type_Any));
			}
			Lock(NIGHT_DOOR_TAG);
			Noise(MARKET_GATE_ID, true, "doors/dr2_open");
			if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info 8.00: the market open, the staff door locked");
		}
		if (step >= AT_NOON && !(hoursDone & 8))
		{
			hoursDone |= 8;
			Lines(GRILLE_ID, "", false);
			Noise(GRILLE_ID, true, "doors/dr2_open");
		}
	}
	bool PalaceShut() { return (hoursDone & 1) != 0; }
	bool YardShut() { return (hoursDone & 2) != 0; }
	bool MarketOpen() { return (hoursDone & 4) != 0; }
	bool GrilleOpen() { return (hoursDone & 8) != 0; }
	// USE on a way by the hour: the voice nearest him says why it is shut, if it is
	void UseHours(Actor v, Actor who)
	{
		if (!who) return;
		Actor best = null;
		for (int i = 0; i < hoursVoices.Size(); i++)
			if (hoursVoices[i] && (!best || who.Distance2D(hoursVoices[i]) < who.Distance2D(best))) best = hoursVoices[i];
		if (best != v) return;
		switch (v.args[0])
		{
		case 2: if (PalaceShut()) Say(PALACE_WORDS); break;
		case 3: if (YardShut()) Say(YARD_WORDS); break;
		case 4: if (YardShut()) Say(WICKET_WORDS); break;
		case 5: if (MarketOpen()) Say(STAFF_WORDS); break;
		case 6: if (!MarketOpen()) Say(MARKET_WORDS); break;
		case 7: if (!GrilleOpen()) Say(GRILLE_WORDS); break;
		}
	}

	// --- the morning by itself ---------------------------------------------------------------------------------------
	static bool Near(Vector2 p, double x1, double y1, double x2, double y2, double d)
	{
		return p.x > x1 - d && p.x < x2 + d && p.y > y1 - d && p.y < y2 + d;
	}
	// on the street's open ground and clear of the ways that change with the hour
	static bool OnTheStreet(Vector2 p)
	{
		if (p.x < STREET_X1 || p.x > STREET_X2 || p.y < STREET_Y1 || p.y > STREET_Y2) return false;
		if (Near(p, 2032, -3408, 2048, -3280, CLEAR)) return false;          // the Palace's doors
		if (Near(p, 2400, -1280, 2448, -1184, CLEAR)) return false;          // the archway
		if (Near(p, 2480, -2672, 2496, -2624, CLEAR)) return false;          // the wicket
		if (Near(p, 2400, -3616, 2416, -3232, CLEAR)) return false;          // the market's gateways
		return true;
	}
	// why the morning does not begin now ("" when it may)
	string NotYet(PlayerPawn mo)
	{
		if (!mo || !mo.player) return "no player";
		if (morning || waitFrom >= 0) return "the morning's already";
		if (!LinesHung()) return "the lines not hung";
		if (!workTold) return "the work not told";
		if (mo.health <= 0) return "dead";
		if (mo.pos.z > mo.floorz + 1 || abs(mo.vel.z) > 0.01) return "not on his feet";
		if (!OnTheStreet(mo.pos.xy)) return "not on the street";
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
			if (a.bIsMonster && a.health > 0 && a.target == mo && !a.InStateSequence(a.CurState, a.SpawnState))
				return "a monster after him";
		return "";
	}
	void AutoWait(PlayerPawn mo)
	{
		if (morning || waitFrom >= 0 || level.maptime % 5) return;
		whyNot = NotYet(mo);
		if (whyNot == "" && !testHold) StartWait(mo);
	}

	// --- the strongroom door --------------------------------------------------------------------------------------
	void UseLock(Actor who)
	{
		if (!morning) Say(LOCK_WORDS);
	}

	// --- the night's work told ---------------------------------------------------------------------------------------
	// the two lines hung: RED in the night room's brass frame, YELLOW in frame b (frame b takes
	// nothing else, since 2026-12-23 not VIOLET either: the way out is NOW's, over the shelter)
	bool LinesHung()
	{
		let h = H();
		if (!h) return false;
		let red = h.FindFrame(BRASS_FRAME), yellow = h.FindFrame(FRAME_B);
		return red && red.door && red.door.Colour() == 1 && yellow && yellow.door && yellow.door.Colour() == 4;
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
	void StartWait(Actor who)
	{
		let pp = PlayerPawn(who);
		if (!pp || !pp.player || waitFrom >= 0) return;
		waiter = pp;
		waitFrom = level.maptime;
		pp.player.cheats |= CF_TOTALLYFROZEN;
		pp.vel = (0, 0, 0);
		nightLight.Clear();
		for (int i = 0; i < outdoor.Size(); i++) nightLight.Push(level.sectors[outdoor[i]].lightlevel);
		nightFront.Clear();
		for (int i = 0; i < fronts.Size(); i++) nightFront.Push(level.sides[fronts[i]].Light);
		PlayPiece("");
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the wait begins at t=%d", level.maptime);
	}

	// A start for playing the end alone (the cvar ajar_m29start 1; MAP=MAP29 ./run.sh +set ajar_m29start 1): the night's
	// work done by script (RED cut and hung in 190, YELLOW in b), the morning come and the turn over with no scene, he in
	// the vault before VIOLET with a middling pack. All else is the level's own from there: VIOLET's company, the turn's.
	// ajar_m29start 2: the same, and nobody alive meets him from there on (NobodyComes).
	void StartInTheVault(PlayerPawn mo)
	{
		let h = H();
		if (!h || !mo || morning || waitFrom >= 0) return;
		static const int BLANK[] = { AjarBlank.BLANK1, AjarBlank.BLANK2 };
		static const int PATTERN[] = { 201, 204 };
		static const int FRAME[] = { BRASS_FRAME, FRAME_B };
		for (int k = 0; k < 2; k++)
		{
			AjarDoor d, x;
			let di = ThinkerIterator.Create("AjarDoor");
			while (x = AjarDoor(di.Next())) if (x.args[1] == BLANK[k]) d = x;
			AjarPattern p, y;
			let pi = ThinkerIterator.Create("AjarPattern");
			while (y = AjarPattern(pi.Next())) if (y.args[0] == PATTERN[k]) p = y;
			let f = h.FindFrame(FRAME[k]);
			if (!d || !p || !f || h.carried) { Console.Printf("ajar_m29start: a blank, a pattern or a frame is not there"); return; }
			let s = AjarFitter.StandOf(d);
			if (s) s.door = null;
			h.carried = d;
			d.carried = true;
			d.Hide();
			AjarFitter.UsePattern(h, p, mo);
			h.UseFrame(f, mo);
		}
		MorningNow(mo);
		mo.SetOrigin((VAULT_X, VAULT_Y, FloorAt((VAULT_X, VAULT_Y))), false);
		mo.angle = 0;
		mo.pitch = 0;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		static const class<Inventory> PACK[] = { "Backpack", "Shotgun", "SuperShotgun", "Chaingun", "GreenArmor" };
		for (int k = 0; k < PACK.Size(); k++) mo.GiveInventory(PACK[k], 1);
		mo.GiveInventory("Shell", 50);
		mo.GiveInventory("Clip", 200);
	}
	// Start 2: no company comes. No monster stands in this level at its start: all are AjarAmbush things (VIOLET's, the
	// turn's waves, the town's places), taken away here before any is due. With them go the figures of the first wave on
	// NOW's square (Map29Figure: gone with its ambusher).
	void NobodyComes()
	{
		let it = ThinkerIterator.Create("AjarAmbush");
		AjarAmbush a;
		while (a = AjarAmbush(it.Next())) { a.Destroy(); startKept++; }
	}
	int startKept;                         // (the tests) start 2: how many were kept from coming
	bool startLooked;
	const VAULT_X = 3896;                  // the vault's middle, by its door (map_secondfix.sdp(1400, 320)): VIOLET leans at x 4114
	const VAULT_Y = -2560;

	override void WorldTick()
	{
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!startLooked)              // (the level's first tic: its wipe is still over the screen)
		{
			startLooked = true;
			int start = level.maptime <= 2 ? CVar.GetCVar("ajar_m29start").GetInt() : 0;
			if (start == 1 || start == 2) StartInTheVault(mo);
			if (start == 2) NobodyComes();
		}
		if (mo && mo.player) { WorkTick(); AutoWait(mo); }
		if (Waiting()) PassTheNight();
		if (InScene()) SceneTick();
		if (turnAt < 0) return;
		int t = level.maptime - turnAt;
		if (!gateDown && t >= GATE_FALLS) GateFalls();
		if (t >= COMPANY && t % 35 == 0) LeadOut(mo);
		if (t >= COMPANY && t % 5 == 0) Patrol(mo);
		if (!doorBarred && t % 5 == 0 && Map29Town.VioletInHand()) BarDoor4();
	}

	// The walk home (2026-12-24): once he has VIOLET and the turn's company is all out of NOW, no monster passes door 4
	// either way (blockmonsters on both its lines, as loop.zs bars MAP30's capsule): who chases him from the street stays
	// THEN, and he steps out onto a quiet square. Shots and sight pass as before.
	bool doorBarred;
	void BarDoor4()
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && a.pos.y > NOW_Y) return;
		let h = H();
		if (!h) return;
		Line n = h.FindLine(NOW_DOOR), t = h.FindLine(THEN_DOOR);
		if (!n || !t) return;
		n.flags |= Line.ML_BLOCKMONSTERS;
		t.flags |= Line.ML_BLOCKMONSTERS;
		doorBarred = true;
	}

	override void WorldThingSpawned(WorldEvent e)
	{
		let a = e.Thing;
		if (turnAt < 0 || !a || !a.bIsMonster || a.pos.y < NOW_Y) return;
		doorCompany.Push(a);
		doorCompanyAt.Push(level.maptime);
		walkOf.Push(0);
	}

	void Patrol(PlayerPawn mo)
	{
		bool him = mo && mo.health > 0;
		for (int i = 0; i < doorCompany.Size(); i++)
		{
			let a = doorCompany[i];
			if (!a || a.health <= 0 || walkOf[i] < 0) continue;
			if (walkOf[i] == 0)
			{
				if (a.pos.y > NOW_Y) continue;                              // still NOW
				let s = AjarSense(a.FindInventory("AjarSense"));
				if (s && s.outOf) continue;                                 // coming out of door 4
				if (him && a.CheckSight(mo)) { walkOf[i] = -1; continue; }  // he is in sight: it fights him here
				int k = walkers++ % PATROL_CHAINS;
				let p = level.CreateActorIterator(PATROL_TID + 20 * k).Next();
				if (!p) { walkOf[i] = -1; continue; }
				a.goal = p;
				a.target = p;
				a.bChaseGoal = false;
				if (s) s.via = null;
				if (a.SeeState && a.InStateSequence(a.CurState, a.SpawnState)) a.SetState(a.SeeState);
				walkOf[i] = 1 + k;
				continue;
			}
			// on its way: once it has him for its target (it saw him), or its chain is walked (no goal), Doom's
			if (him && a.target == mo) { a.goal = null; walkOf[i] = -1; continue; }
			if (!a.goal)
			{
				walkOf[i] = -1;
				if (!him) continue;
				a.target = mo;
				if (a.SeeState && a.InStateSequence(a.CurState, a.SpawnState)) a.SetState(a.SeeState);
			}
		}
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
			mo.vel = (0, 0, 0);
			mo.angle += clamp(Actor.DeltaAngle(mo.angle, FACE), -6, 6);
			mo.pitch += clamp(-mo.pitch, -3, 3);
			if (abs(t - SKY_AT) <= BLEND) mo.A_SetBlend("f4 ec dc", 0.85 * (1.0 - abs(t - SKY_AT) / double(BLEND)), 2);
		}
		double f = min(1.0, t / double(WAIT));
		for (int i = 0; i < outdoor.Size(); i++)
			level.sectors[outdoor[i]].SetLightLevel(int(nightLight[i] + (DAY - nightLight[i]) * f + 0.5));
		for (int i = 0; i < fronts.Size(); i++) level.sides[fronts[i]].Light = int(nightFront[i] + (DAY - nightFront[i]) * f + 0.5);
		if (t >= SKY_AT) ChangeSky();
		for (int i = 0; i < clocks.Size(); i++) if (clocks[i]) clocks[i].Show(min(t, WAIT) * (STEPS - 1) / WAIT);
		if (post) post.Show(min(t, WAIT) * (STEPS - 1) / WAIT);
		Hours(min(t, WAIT) * (STEPS - 1) / WAIT);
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
		FoldingDoor(blinds[k]);
		if (k == blinds.Size() - 1) for (int i = 0; i < northBlinds.Size(); i++) FoldingDoor(northBlinds[i]);
	}
	void FoldingDoor(int line)
	{
		Line l = level.lines[line];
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

	// The end of the wait: 11.45, the day. The time lock opens; then the turn, shown (BeginScene) or at once (show
	// false: the tests' MorningNow; or no living player to show it to).
	void EndWait(bool show = true)
	{
		if (morning) return;
		morning = true;
		// the shelter's brass door: no more "Locked for the night.", but what it says in MAP22 the same morning
		let brass = level.CreateActorIterator(BRASS_VOICE_TID).Next();
		if (brass) brass.args[0] = BRASS_LOCK;
		for (int i = 0; i < clocks.Size(); i++) if (clocks[i]) clocks[i].Show(STEPS - 1);
		if (post) post.Show(STEPS - 1);
		for (int i = 0; i < outdoor.Size(); i++) level.sectors[outdoor[i]].SetLightLevel(DAY);
		for (int i = 0; i < fronts.Size(); i++) level.sides[fronts[i]].Light = DAY;
		ChangeSky();
		for (int i = 0; i < lamps.Size(); i++) LampOut(i);
		while (blindsUp < blinds.Size()) BlindUp(blindsUp++);
		PlayPiece(PEACE);
		// the time lock, and with it the stair's grille; every way at its day
		level.ExecuteSpecial(11 /* Door_Open */, null, null, false, VAULT_DOOR_TAG, 8);
		Hours(STEPS - 1);
		if (voice) voice.A_StartSound("doors/dr2_open", CHAN_AUTO, 0, 1.0, ATTN_NORM, 0.6);
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the morning at t=%d: 11.45, the time lock", level.maptime);
		if (show && waiter && waiter.player && waiter.health > 0) BeginScene();
		else Turn();
	}

	// --- the turn seen ---------------------------------------------------------------------------------------------
	bool InScene() { return sceneFrom >= 0 && turnAt < 0; }
	void Look()
	{
		for (int i = 0; i < MAXPLAYERS; i++)
			if (playeringame[i] && players[i].mo && cam && players[i].camera != cam) players[i].camera = cam;
	}
	void LookBack()
	{
		for (int i = 0; i < MAXPLAYERS; i++)
			if (playeringame[i] && players[i].mo && (!players[i].camera || players[i].camera == cam)) players[i].camera = players[i].mo;
	}
	// Could the camera show a body of half-width r at p? Its view taken WIDE times as wide as the 4:3 one.
	bool CamSees(Vector2 p, double r)
	{
		if (!cam) return false;
		Vector2 d = p - cam.pos.xy;
		double dist = d.Length();
		if (dist <= r) return true;
		double half = atan(tan(camFov / 2) * WIDE);
		return abs(Actor.DeltaAngle(cam.angle, VectorAngle(d.x, d.y))) - asin(r / dist) < half;
	}
	// where he comes from: the nearest point west of door 4 on his way that the camera cannot see, and a step more
	double FromX()
	{
		double x = DOOR4_X;
		while (x > DOOR4_X - 1200 && CamSees((x, ROUTE_Y), BODY)) x -= 8;
		return x - 8;
	}
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZAtPoint(p); }

	void BeginScene()
	{
		sceneFrom = level.maptime;
		sceneStep = stepT = 0;
		wasInvulnerable = waiter.bInvulnerable;
		waiter.bInvulnerable = true;
		waiter.vel = (0, 0, 0);
		Vector2 c = (camX, camY);
		cam = Map29Camera(Actor.Spawn("Map29Camera", (c, FloorAt(c) + camZ)));
		if (cam)
		{
			cam.CameraFOV = camFov;
			Vector3 d = (DOOR4_X, ROUTE_Y, FloorAt((DOOR4_X, ROUTE_Y)) + AIM_Z) - cam.pos;
			cam.angle = VectorAngle(d.x, d.y);
			cam.pitch = -atan2(d.z, d.xy.Length());           // (down is positive)
			Look();
		}
		figFrom = (FromX(), ROUTE_Y);
		fig = Map29Marine(Actor.Spawn("Map29Marine", (figFrom, FloorAt(figFrom))));
		if (fig)
		{
			fig.angle = 0;
			fig.translation = waiter.translation;
			pack = Map29Pack(Actor.Spawn("Map29Pack", fig.pos));
			packOn = true;
			figMadeAt = level.maptime;
			PlacePack();
		}
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info the turn shown from t=%d: the camera at (%.0f, %.0f, %.0f) facing %.1f, pitch %.1f, fov %.0f; he comes from (%.0f, %.0f)",
				level.maptime, c.x, c.y, cam ? cam.pos.z : 0, cam ? cam.angle : 0, cam ? cam.pitch : 0, camFov, figFrom.x, figFrom.y);
		if (!cam || !fig) Turn();
	}

	void NextStep() { sceneStep++; stepT = 0; }
	// a step of his walk to p; true there
	bool WalkTo(Vector2 p)
	{
		Vector2 d = p - fig.pos.xy;
		if (d.Length() <= WALK_SPEED) { if (!fig.TryMove(p, false)) figBlocked++; return true; }
		fig.angle = VectorAngle(d.x, d.y);
		if (!fig.TryMove(fig.pos.xy + d.Unit() * WALK_SPEED, false)) figBlocked++;
		return false;
	}
	bool TurnTo(double a)
	{
		double d = Actor.DeltaAngle(fig.angle, a);
		fig.angle += clamp(d, -TURN_SPEED, TURN_SPEED);
		return abs(d) <= TURN_SPEED;
	}
	void PlacePack()
	{
		if (!pack || !fig) return;
		pack.bInvisible = !packOn;
		pack.SetOrigin((fig.pos.xy + Actor.AngleToVector(fig.angle + 90, PACK_SIDE), fig.pos.z + 3), true);
		pack.angle = fig.angle + 90;      // the panel along his way
	}
	void ShowLeaf()
	{
		if (!leaf || !leaf.bInvisible) return;
		leaf.bInvisible = false;
		leafAt = level.maptime;
	}

	void SceneTick()
	{
		// his death (nothing should hurt him: an engine's kill) cuts the scene
		if (!waiter || !waiter.player || waiter.health <= 0 || !fig && sceneStep < 5) { Turn(); return; }
		stepT++;
		waiter.vel = (0, 0, 0);
		Look();
		bool moving = false;
		switch (sceneStep)
		{
		case 0:     // along bus 10 from the west to door 4
			moving = true;
			if (WalkTo((DOOR4_X, ROUTE_Y))) NextStep();
			break;
		case 1:     // turns to it
			if (TurnTo(90)) NextStep();
			break;
		case 2:     // sets the door: the pack gone, the leaf in door 4, the sound of a door set
			if (stepT >= SET_AFTER)
			{
				packOn = false;
				ShowLeaf();
				let h = H();
				Actor at = leaf;
				if (!at) at = fig;
				if (h) h.PlaySet(at);
				NextStep();
			}
			break;
		case 3:     // stands
			if (stepT >= SET_PAUSE) NextStep();
			break;
		case 4:     // turns east
			if (TurnTo(0)) NextStep();
			break;
		case 5:     // and walks on until the camera cannot see him
			moving = true;
			if (!fig.TryMove(fig.pos.xy + Actor.AngleToVector(fig.angle, WALK_SPEED), false)) figBlocked++;
			if (!CamSees(fig.pos.xy, BODY) || stepT > 350) { FigGone(); NextStep(); }
			break;
		case 6:     // then door 4's doorway opens
			if (stepT >= OPEN_AFTER) { OpenDoorway(); doorwayAt = level.maptime; NextStep(); }
			break;
		case 7:     // held open a moment
			if (stepT >= HOLD_OPEN) Turn();
			break;
		}
		if (fig)
		{
			fig.frame = moving ? ((level.maptime - sceneFrom) / 5) % 4 : 0;
			PlacePack();
		}
	}
	void FigGone()
	{
		if (fig) { figLast = fig.pos.xy; figGoneAt = level.maptime; }
		if (pack) pack.Destroy();
		if (fig) fig.Destroy();
	}

	// The turn: the view back to him, and he free again: the clocked door in door 4 (if the scene did not hang it),
	// the doorway open onto the same stop forty years on, MAP22's words. GATE_FALLS on the gate comes down, COMPANY on
	// the company is due.
	void Turn()
	{
		if (turnAt >= 0) return;
		turnAt = level.maptime;
		FigGone();
		LookBack();
		if (cam) cam.Destroy();
		bool shown = sceneFrom >= 0;
		ShowLeaf();
		if (!DoorwayOpen()) { OpenDoorway(); doorwayAt = level.maptime; }
		if (waiter && waiter.player)
		{
			waiter.player.cheats &= ~CF_TOTALLYFROZEN;
			if (shown) waiter.bInvulnerable = wasInvulnerable;
		}
		if (!shown && leaf) leaf.A_StartSound("plats/pt1_stop", CHAN_AUTO, 0, 1.0, ATTN_NONE, 0.7);     // the door set (ajar.zs SET_SOUND)
		Say(TURN_WORDS);
		turnSays++;
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the turn at t=%d", level.maptime);
	}

	// the level left in the scene (by the console: he is held): neither the camera, nor his hold, nor the scene's guard
	// is taken along (the player and his body go on to the next map)
	override void WorldUnloaded(WorldEvent e)
	{
		if (!InScene()) return;
		LookBack();
		if (waiter && waiter.player)
		{
			waiter.player.cheats &= ~CF_TOTALLYFROZEN;
			waiter.bInvulnerable = wasInvulnerable;
		}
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
			// far off (down the street, in the town), the crash carries to him all the same, fainter
			let mo = players[consoleplayer].mo;
			if (mo && mo.Distance2D(s) > FAR_CRASH) mo.A_StartSound("world/barrelx", CHAN_AUTO, 0, 0.45, ATTN_NONE, 0.5);
		}
		PlayPiece(FIGHT);
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the gate comes down at t=%d", level.maptime);
	}

	// (the tests) the morning at once, from wherever the player is: the end state of the wait and the turn, no scene
	// (in the scene: it is cut)
	void MorningNow(PlayerPawn mo)
	{
		if (turnAt >= 0) return;
		if (waitFrom < 0) StartWait(mo);
		if (!morning) EndWait(false);
		else Turn();
	}
}
