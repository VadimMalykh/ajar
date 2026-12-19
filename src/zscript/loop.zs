// MAP30's end (map LOOP, the loop lab's second shape: tools/map_loop.py, the parts tools/ajarend.py; the tests
// looptest.zs; PLAN.md, "MAP30 'As You Were': the level as designed for its first version", "The end", and "MAP30's end
// as one piece (the LOOP lab, second shape), as built"). A map of the times' rules (the AjarThen thing: NOW, AFTER 8192
// south; old doors on, old selves AFTER open), the places found by their line ids and thing ids (Places), so that
// MAP30 lists this handler as LOOP does ("AjarThenHandler", "AjarFlood", "AjarLoop").
//
//  1. The breach (ajarend.breach): a squeeze from the street into the old hall's gallery, AFTER (BREACH, its line on the
//     gallery's side; BREACH_TAG its sector). Once he is 64 past BREACH on the gallery's side, or has dropped from the
//     gallery, Seize(): first the game is saved (LevelLocals.MakeAutoSave, as map34.zs and last.zs save: a death on the
//     gallery or in the hall then costs the end, not the round); walls are heard to fall down the street, at the spots
//     with tid SLAM_T, the farthest first, SLAM_TICS apart, at SLAM_ATTEN (Heard: each is heard where he stands, each
//     fainter than the next); SLAM_TICS after the last the breach's own wall comes down (its floor up to its ceiling:
//     Doom's stone in the hole, 48 by 64, from either side, the gallery's own wall over it as before; a wall to
//     everything and to sound), as soon as nobody stands in it and he is on the hall's
//     side of it, and is heard as the last of them. Seize also starts the flood (AjarFlood, FloodSettings: from the vault
//     through GREEN, the light mix for its first 30 seconds, the full one after; its pace and crowd by skill), and from
//     it on the tutorial's words for the acts (taken down, picked up, hung) are not said (ajar.zs actsQuiet; refusals
//     and the level's own words are). In MAP30 the street is not taken
//     back: he can never see it again (the breach shuts behind him), so it is only heard.
//  2. In the old cell (and its frame's recess) he cannot fall below 1 health: the blow that would kill him there takes
//     him to the capsule instead, as a room of goes does (shut.zs GoesKilled): his shape left where he fell, the fog,
//     the red blend, health 50, held 35 tics (Rescue). Anywhere else (the hall, the gallery) he is simply dead.
//     RED hangs in the old cell's frame OLD_FRAME (111) from the start and, by the times' rule (then.zs FarAt), opens
//     onto its far side AFTER, OLD_FAR (261) in the old hall's west wall. RED taken off OLD_FRAME (his own USE, from the
//     cell): whatever stands in the opening is first set clear of it on the hall's side (ClearOpening), the hall is
//     shut out (Unhang's own doing) and the same frame opens onto the capsule's door, the time door (OpenTimeDoor), and
//     the capsule's door back onto the frame while it is open; no monster passes it (blockmonsters on both lines).
//  3. In the capsule, once his whole box is clear of its door's line and recess (ClearInCapsule; until then he may turn
//     back: at a slow step the door shut the tic his centre crossed held him in the wall, task map30-finale), Arrive:
//     the time door shuts behind him, both ways; the flood's spawner stops (AjarFlood.held); RED leaves his hands (in silence) and
//     leans in the watched cell; RED's far side is MAP01's hall's west wall (201, far_id(RED)) from now on. After a
//     second a figure in the marine's own sprites stands on the watched cell's start spot facing north, walks to RED,
//     takes it (the real RED, by script; carried upright at its left side, LoopPack), hangs it in WATCH_FRAME (112):
//     by the times' rule RED hung AFTER would open onto 261; it is pointed at MAP01's hall, 201 (HangRed), pauses,
//     walks out through it and 176 on into the hall, turns south there and walks out of the doorway's view; only when
//     no eye place in the capsule sees any of it, and 32 on, it is gone (SceneTick; looptest.zs proves it). Then the
//     capsule's door opens. While he watches his weapon is put away and when the capsule's door opens, or he is out of
//     the capsule, the same weapon comes up again (WeaponAway, WeaponBack).
//  4. Out of it, into the night room's west end. Once he is in the room (48 past its west end) the capsule's door shuts
//     behind him and RED is taken out of WATCH_FRAME and leant in the true cell at MAP01's RED_LEANS (GoneOut).
//     The east end's mouth (NIGHT_MOUTH) is a line portal onto a plain piece of the true cell's south wall (CELL_SOUTH),
//     two-sided with a nook behind it (ajarend.true_map01). Through it MAP01's first second (IntoTheCell, map01.zs
//     AjarDark, the same as MAP01's own): black from the tic he is in the cell, he set on MAP01's start spot facing
//     north (the mouth leaves him 80 south of it, at the south wall), RED heard leant on the brick, silence, the
//     picture up. Once he is clear of the south wall, it is a wall to everything (ShutSouth).
//  5. He takes RED and hangs it in frame 101 himself (the ordinary USE): NOW, RED opens onto 201, MAP01's hall as MAP01
//     begins. No old self of RED is made anywhere: no frame stands at 101's spot AFTER, nor at 111's or 112's NOW.
//  6. Across RED's line into the hall he walks on; from the tic he crosses he cannot be killed (bBuddha while RED hangs
//     in frame 101 and he is in the hall; cleared if he goes back into the cell, where nothing happens). 192 past RED's
//     far side (straight out from the hall's west wall): everything held, THE END as MAP31's reel shows it, theme 45
//     and the closing pictures and cards (End; finale.zs, AjarFinale), and when the music is over (or the sequence is
//     skipped) the level is left: MAP30's next is EndTitle, the title (LOOP's is LOOP).
// The music: the level's piece until he arrives in the capsule, then MAP01's own (CAPSULE_MUSIC, Arrive) to THE END.
// Nothing is said on screen but THE END (and the closing sequence's names and cards): from Seize on not even the
// tutorial's words for the acts (ajar.zs actsQuiet).

// The figure the capsule shows: the Doom guy as MAP01 begins (the player's own sprites and colours). Not solid, not
// shot, never a monster's target.
class LoopFigure : Actor
{
	Default { Radius 16; Height 56; -SOLID +NOBLOOD +DONTTHRUST +NOTARGET }
	States { Spawn: PLAY A -1; Stop; }
}

// RED while the figure carries it: upright at its left side, as a man carries a door under his arm; a flat panel along
// its way, drawn as a leaning door is (AjarDoor: +WALLSPRITE, AJD1), a little smaller, its foot a little off the floor.
class LoopPack : Actor
{
	Default { +NOINTERACTION +NOBLOCKMAP +WALLSPRITE Scale 0.68; }
	States { Spawn: AJD1 A -1; Stop; }
}

// Where a wall is heard to fall (the breach's own): a point that makes no sound of its own.
class LoopSound : Actor
{
	Default { +NOINTERACTION +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }
}

class AjarLoop : EventHandler
{
	// the ids (tools/ajarend.py)
	const OLD_FRAME = 111;
	const WATCH_FRAME = 112;
	const TRUE_FRAME = 101;
	const RED_FAR = 201;            // far_id(RED): RED's far side in MAP01's hall (NOW)
	const OLD_FAR = 261;            // RED's far side in the old hall's west wall (AFTER), until the capsule
	const CAPSULE_DOOR = 2682;
	const NIGHT_WEST = 2683;
	const NIGHT_MOUTH = 2684;
	const CELL_SOUTH = 2685;
	// far sides no door opens (tools/ajarend.py OLD_IDS, TRUE_IDS): the old hall's BLUE and YELLOW, the true MAP01's.
	// The old hall's two are forty years old, as GREEN hung in 113 (Vadim, 2026-12-19: "blue and yellow exits better to
	// do old, and only red one is still new and functional"): the shut door's face forty years on (AJDQn, then.zs
	// OldShutTex's picture) and the colour's surround of the recess aged with it (AgeFar, "Q"); USE at either says what
	// GREEN says (then.zs OldYearsWords; ajarend.OLD_FACES: a Thing_Activate on its mouth). The true MAP01's stay new.
	static const int LOOKS[] = { 2692, 2694, 2696, 2698 };
	static const string LOOKS_TEX[] = { "AJDQ2", "AJDQ4", "AJDR2", "AJDR4" };
	const OLD_BLUE = 2692;
	const OLD_YELLOW = 2694;
	const FACE_YEARS = 40;
	const BREACH = 2687;            // the breach's line on the gallery's side
	const BREACH_TAG = 2688;        // the breach's sector
	const SLAM_T = 2689;            // spots down the street where a wall is heard to fall
	const TIME_TEX = "AJDR10";
	const RED_TEX = "AJDR1";
	const STONE = "STONE2";         // Doom's stone: the wall come up in the breach, seen from the gallery
	const FLOOD = "mix=3,lead=1,grow=30";     // the flood (flood.zs): light for 30 s, full after; its pace and crowd by skill:
	// at once at most FloodCap of it alive, one more every FloodPeriod tics; skill 1 (Just visiting) and 2 (Short stay)
	// by the ratios the generator thins Doom's companies (every second, three in four): 15 and 52, 23 and 44; 3 and 4
	// as designed, 30 and 35. (The CVar ajar_flood still wins: flood.zs Set.)
	static int FloodCap(int k) { return k == 0 ? 15 : k == 1 ? 23 : 30; }
	static int FloodPeriod(int k) { return k == 0 ? 52 : k == 1 ? 44 : 35; }
	static int SkillIndex() { return clamp(G_SkillPropertyInt(SKILLP_ACSReturn), 0, 3); }     // 0-based: skill 1 is 0
	static string FloodSettings() { int k = SkillIndex(); return String.Format("period=%d,cap=%d,%s", FloodPeriod(k), FloodCap(k), FLOOD); }
	const STEP_IN = 64;             // he has stepped onto the gallery: this far past BREACH
	const SLAM_TICS = 20;           // the walls fall this far apart
	const SLAM_SOUND = "doors/dr2_clos";
	// The engine's distance model (GZDoom, a sound with no $rolloff of its own: Doom's, linear from MIN to MAX on a
	// logarithmic volume scale) at the distance times the attenuation. The walls are 2,200 to 2,300, about 1,100 and
	// about 500 from him (MAP30; LOOP's two about 1,200 and 600): at 0.25 they come to 560, 280, 125, heard at about
	// 0.37, 0.82 and 1 of the sound's volume (Doom's own attenuation 1 is silent past 1,200; the half heard the
	// farthest at 0.02).
	const SLAM_ATTEN = 0.25;
	const ROLL_MIN = 200;
	const ROLL_MAX = 1200;
	static double Heard(double dist)
	{
		double d = dist * SLAM_ATTEN;
		if (d <= ROLL_MIN) return 1;
		if (d >= ROLL_MAX) return 0;
		double v = (ROLL_MAX - d) / (ROLL_MAX - ROLL_MIN);
		return (10 ** v - 1) / 9;
	}
	const BREACH_SPEED = 16;        // the breach's wall comes down this much a tic
	const RED_X = 48;               // MAP01's RED_LEANS
	const RED_Y = -1258;
	const RED_ANGLE = 270;
	const RESCUE_HEALTH = 50;
	const STAND_TICS = 35;
	const SPEED = 4.0;              // the figure's walk, a tic
	const PACK_SIDE = 14;           // RED carried this far to its left
	const STRAIGHT = 234;           // walked from the frame before it turns: 176 into MAP01's hall
	const TURN = 15.0;              // its turn to the south, a tic
	const WALK_GONE = 368;          // walked when it is gone: out of every eye's view at 336 (looptest.zs), and 32 on
	const STEP_ON = 192;            // THE END this far into MAP01's hall, from its west wall (RED's far side)
	const CAPSULE_MUSIC = "AJM_ENA1";   // from the capsule on: MAP01's own piece, Paradox Engine, Borrowed Rooms (Vadim, 2026-12-12)

	enum Phases { BEFORE, CAPSULE, NIGHT, HUNG, ENDED }

	AjarHandler h;
	AjarFlood fl;
	AjarDoor red;
	int phase;
	// --- places, found at the level's start (Places): MAP01's (0, 0) of each copy, and the capsule and the night room
	Vector2 oldO, watchO, trueO, hallFO, oldHallO;
	double cx, gi;                  // the capsule's middle x and its north wall (the glass's capsule side)
	double nx, ny, nlen;            // the night room's south-west corner and length
	bool placed;
	// --- the breach and Seize
	Line bLine;
	Vector2 bn;                     // BREACH's normal into the gallery
	double galleryZ;
	Sector breachSec;
	Array<Actor> slams;             // the spots, the farthest first
	LoopSound breachSpot;
	bool seized;
	int seizedAt, slamsHeard, savedAt;
	Array<double> slamHeard;        // (the tests) how loud each wall was heard where he stood, in the order heard
	bool breachDown, breachShut;
	int breachDownAt, breachShutAt, breachWaited;
	// --- the rest
	bool timeDoor;                  // OLD_FRAME open onto the capsule's door
	int timeDoorAt;                 // the level's tic it opened (0: never)
	int cleared;                    // things set clear of the opening when RED came down
	bool rescued;
	int rescuedAt;
	Vector3 fellAt;
	Actor snatch;
	int stand;
	int arrivedAt;
	// the scene: tics since he came into the capsule, the figure's step and the scene's tic each step began
	int scene, step, stepT;
	Array<int> stepAt;
	LoopFigure fig;
	LoopPack pack;
	bool packOn, figGone;
	Vector3 figLast;                // where the figure was when it was gone
	double walked;
	int blocked;
	bool capsuleOpen;
	int capsuleOpenAt, outAt, hungAt, endAt, endT;
	string caption;
	bool hold;                      // the scene held where it is (looptest.zs's pictures only)
	Weapon putAway;                 // his weapon, put away while he watches (Arrive), brought up again after
	bool weaponDown;
	int weaponDownAt, weaponBackAt;
	bool southShut;                 // CELL_SOUTH a wall to everything (he is clear of it)
	int southShutAt;
	string music;                   // what Arrive asked for ("": the level's own still; the tests: the runs have no sound)
	int musicAt;
	AjarDark dark;                  // the first second in the true cell, MAP01's (map01.zs): begun as he comes through the mouth
	bool darkBegun;
	int darkAt;
	AjarFinale finale;              // the closing sequence after THE END (finale.zs)
	bool finaleShort;               // (the tests) run it short

	static AjarLoop Get() { return AjarLoop(EventHandler.Find("AjarLoop")); }

	// --- places ----------------------------------------------------------------------------------------------------
	// A portal line's middle (it lies at the back of its recess, 16 deep).
	Vector2 Mid(int id) { Line l = h.FindLine(id); return l ? (l.v1.p + l.v2.p) / 2 : (0, 0); }
	bool Places()
	{
		if (placed) return true;
		if (!h.FindLine(OLD_FRAME) || !h.FindLine(WATCH_FRAME) || !h.FindLine(TRUE_FRAME) || !h.FindLine(RED_FAR) || !h.FindLine(OLD_FAR)
			|| !h.FindLine(CAPSULE_DOOR) || !h.FindLine(NIGHT_WEST) || !h.FindLine(NIGHT_MOUTH)) return false;
		oldO = Mid(OLD_FRAME) - (128, -1228);           // a cell's frame: MAP01's (96..160, -1244), its portal 16 north
		watchO = Mid(WATCH_FRAME) - (128, -1228);
		trueO = Mid(TRUE_FRAME) - (128, -1228);
		hallFO = Mid(RED_FAR) - (-16, 320);             // RED's far side: MAP01's hall's west wall (0, 288..352), 16 west
		oldHallO = Mid(OLD_FAR) - (-16, 320);
		Vector2 c = Mid(CAPSULE_DOOR);                  // the capsule's door: its south wall's middle, 16 south
		cx = c.x;
		gi = c.y + 16 + 240;
		Vector2 w = Mid(NIGHT_WEST), e = Mid(NIGHT_MOUTH);
		nx = w.x + 16;
		ny = w.y - 128;
		nlen = e.x - 16 - nx;
		bLine = h.FindLine(BREACH);
		let si = level.CreateSectorTagIterator(BREACH_TAG);
		int s = si.Next();
		if (s >= 0) breachSec = level.sectors[s];
		if (bLine && breachSec)
		{
			bn = (bLine.delta.y, -bLine.delta.x).Unit();          // toward its front side
			if (bLine.frontsector == breachSec) bn = -bn;
			Sector g = bLine.frontsector == breachSec ? bLine.backsector : bLine.frontsector;
			galleryZ = g ? g.CenterFloor() : 160;
			Vector2 bm = (bLine.v1.p + bLine.v2.p) / 2;
			breachSpot = LoopSound(Actor.Spawn("LoopSound", (bm, galleryZ + 32)));
		}
		// the spots down the street, the farthest from the breach first
		let it = level.CreateActorIterator(SLAM_T);
		Actor a;
		while (a = it.Next()) slams.Push(a);
		Vector2 b = bLine ? (bLine.v1.p + bLine.v2.p) / 2 : (0, 0);
		for (int i = 0; i < slams.Size(); i++)
			for (int j = i + 1; j < slams.Size(); j++)
				if ((slams[j].pos.xy - b).Length() > (slams[i].pos.xy - b).Length()) { a = slams[i]; slams[i] = slams[j]; slams[j] = a; }
		placed = true;
		return true;
	}
	bool InOld(Vector2 p) { Vector2 q = p - oldO; return q.x >= 0 && q.x <= 256 && q.y >= -1500 && q.y <= -1228; }
	bool InCapsule(Vector2 p) { return p.x >= cx - 112 && p.x <= cx + 112 && p.y >= gi - 256 && p.y <= gi; }
	// in the capsule with his whole box clear of its door's line and of the door's recess (16 deep, south of the
	// capsule's south wall at gi - 240): only then has he arrived (Arrive), and the time door shuts behind him
	bool ClearInCapsule(Actor a) { return InCapsule(a.pos.xy) && a.pos.y >= gi - 240 + a.radius + 1; }
	bool InNight(Vector2 p) { return p.x >= nx - 64 && p.x <= nx + nlen + 64 && p.y >= ny && p.y <= ny + 256; }
	clearscope bool InTrueCell(Vector2 p) { Vector2 q = p - trueO; return q.x >= 0 && q.x <= 256 && q.y >= -1500 && q.y <= -1180; }
	bool InWatched(Vector2 p) { Vector2 q = p - watchO; return q.x >= 0 && q.x <= 256 && q.y >= -1500 && q.y <= -1180; }
	static bool HallBox(Vector2 q) { return q.x >= -64 && q.x <= 1280 && q.y >= -100 && q.y <= 832; }
	bool InHallF(Vector2 p) { return HallBox(p - hallFO); }
	bool InOldHall(Vector2 p) { return HallBox(p - oldHallO); }
	bool OnGallery(Actor a) { Vector2 q = a.pos.xy - oldHallO; return InOldHall(a.pos.xy) && q.y >= 640 && a.pos.z >= galleryZ - 1; }
	Vector2 W(double x, double y) { return (x, y) + watchO; }
	Vector2 T(double x, double y) { return (x, y) + trueO; }
	// how far a stands past BREACH on the gallery's side (negative: on the street's)
	double PastBreach(Actor a) { return bLine ? (a.pos.xy - bLine.v1.p) dot bn : -1e9; }

	// --- the level -------------------------------------------------------------------------------------------------
	override void WorldLoaded(WorldEvent e)
	{
		if (e.IsSaveGame) return;
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		fl = AjarFlood(EventHandler.Find("AjarFlood"));
		if (fl) fl.leaveRed = true;                     // RED off its frame is ours (ClearOpening)
		red = h.DoorOf(1);
		h.Link(RED_FAR, 0, RED_TEX);                        // MAP01's far side of RED: shut until RED hangs in a frame with it
		h.Link(CAPSULE_DOOR, 0, TIME_TEX);                  // the capsule's door, shut
		h.Link(NIGHT_WEST, 0, TIME_TEX);
		h.Link(NIGHT_MOUTH, CELL_SOUTH, "AJFRAME");         // the mouth, open onto the cell's south wall for good
		// The far sides no door opens, shut: the game empties at load only the far sides of the doors there are
		// (AjarHandler.WorldLoaded), and these are authored, as every portal line, with a target (MAP01's 101), so
		// that until now the old hall's BLUE on the gallery and YELLOW in the east wall opened onto the true cell
		// before RED was there (Vadim, 2026-12-13: "I tried to open blue door (exit frame) just in case, and somehow
		// I went to the start room, but without any door there, just empty frame. I trapped there.")
		for (int i = 0; i < LOOKS.Size(); i++) h.Link(LOOKS[i], 0, LOOKS_TEX[i]);
		h.AgeFar(OLD_BLUE, 2, "Q");
		h.AgeFar(OLD_YELLOW, 4, "Q");
		scene = -1;
		Places();
	}

	// USE at the old hall's BLUE or YELLOW (the Thing_Activate on its mouth, of a MapSpot: it opens nothing): GREEN's words
	override void WorldLinePreActivated(WorldEvent e)
	{
		Line l = e.ActivatedLine;
		if (!h || !l || l.special != 130 || e.ActivationType != SPAC_Use || !(e.Thing is "PlayerPawn")) return;
		if (l.args[0] == OLD_BLUE || l.args[0] == OLD_YELLOW) h.Say(h.OldYearsWords(FACE_YEARS));
	}

	override void WorldTick()
	{
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!mo || !h || !red || !Places()) return;
		if (stand && --stand == 0) mo.player.cheats &= ~CF_FROZEN;
		// 1: onto the gallery, and what follows
		if (!seized && mo.health > 0 && PastBreach(mo) > 0 && InOldHall(mo.pos.xy) && (PastBreach(mo) >= STEP_IN || mo.pos.z < galleryZ - 24)) Seize(mo);
		if (seized) SeizeTick(mo);
		if (phase == BEFORE)
		{
			// 2: the rescue, in the old cell alone
			bool inOld = InOld(mo.pos.xy) && mo.health > 0;
			mo.bBuddha = inOld;
			if (inOld && mo.health <= 1) Rescue(mo);
		}
		if (phase == BEFORE)
		{
			// RED off the frame opens the time door in it; hung again, it is RED's way to the old hall again (Hang's)
			AjarFrame of = h.FindFrame(OLD_FRAME);
			if (!of.door && !timeDoor) OpenTimeDoor();
			else if (of.door && timeDoor) { timeDoor = false; Monsters(OLD_FRAME, false); h.Link(CAPSULE_DOOR, 0, TIME_TEX); Monsters(CAPSULE_DOOR, false); }
			// arrived once he is clear of the door (a slow step leaves his box over its line for many tics: shut then,
			// the line behind him held him in the wall); until then he may still turn back into the old cell
			if (ClearInCapsule(mo)) Arrive(mo);
		}
		if (weaponDown)
		{
			// down while he watches; up again once the capsule's door is open or he is out of the capsule (a test's pose)
			if (phase == CAPSULE && !capsuleOpen && InCapsule(mo.pos.xy) && mo.health > 0) KeepDown(mo);
			else WeaponBack(mo);
		}
		if (phase == CAPSULE)
		{
			SceneTick(mo);
			if (capsuleOpen && InNight(mo.pos.xy) && mo.pos.x >= nx + 48) GoneOut();
		}
		// through the mouth into the true cell: MAP01's first second (map01.zs AjarDark): black, RED heard leant on the
		// brick, silence, the picture up, he on MAP01's start spot facing north
		if (phase == NIGHT && !darkBegun && InTrueCell(mo.pos.xy)) IntoTheCell(mo);
		if (dark) dark.Tick(mo);
		// the mouth's target is two-sided (ajarend.true_map01), for his box to come out of it; once he is clear, a wall
		if (!southShut && InTrueCell(mo.pos.xy) && mo.pos.y >= trueO.y - 1500 + mo.radius + 1) ShutSouth();
		if (phase == NIGHT && red.frame && red.frame.args[0] == TRUE_FRAME) { phase = HUNG; hungAt = level.maptime; }
		if (phase == HUNG && !red.frame) { phase = NIGHT; mo.bBuddha = false; }      // taken down again
		if (phase == HUNG)
		{
			// 6: through RED into the hall he cannot be killed; back in the cell he is as before
			if (InHallF(mo.pos.xy)) mo.bBuddha = true;
			else if (InTrueCell(mo.pos.xy)) mo.bBuddha = false;
			if (InHallF(mo.pos.xy) && mo.pos.x - hallFO.x >= STEP_ON) End(mo);
		}
		if (phase == ENDED && finale && endT >= 0)
		{
			endT++;
			if (finale.Tick(mo.player))
			{
				// the music over or the sequence skipped: the level is left (MAP30: to the title; LOOP: LOOP again)
				endT = -1;
				level.SetFrozen(false);
				mo.player.cheats &= ~CF_TOTALLYFROZEN;
				// no music from here to the title's own: a piece that ended by itself is remembered by the engine, and the
				// next level's load (its music volume set) starts it again for as long as the load takes (Vadim,
				// 2026-12-16: "when theme stop playing, it started again for 1 second before it goes to menu")
				S_ChangeMusic("", 0, false, true);
				level.ExitLevel(0, false);
			}
		}
	}

	// --- 1: Doom takes the street back ------------------------------------------------------------------------------
	// He has stepped onto the gallery: the game saved first, then the flood.
	void Seize(PlayerPawn mo)
	{
		seized = true;
		seizedAt = level.maptime;
		savedAt = level.maptime;
		LevelLocals.MakeAutoSave();
		if (h) h.actsQuiet = true;      // the tutorial's words for the acts are not said from here on (ajar.zs actsQuiet)
		if (fl && !fl.on)
		{
			fl.defaults = FloodSettings();
			fl.Start();
		}
	}

	// the walls heard down the street, then the breach's own
	void SeizeTick(PlayerPawn mo)
	{
		int t = level.maptime - seizedAt;
		while (slamsHeard < slams.Size() && t >= slamsHeard * SLAM_TICS)
		{
			Actor s = slams[slamsHeard];
			if (s)
			{
				s.A_StartSound(SLAM_SOUND, CHAN_AUTO, 0, 1.0, SLAM_ATTEN);
				double dist = (s.pos - (mo.pos.xy, mo.player.viewz)).Length();
				slamHeard.Push(Heard(dist));
				if (CVar.GetCVar("ajar_autotest").GetInt())
					Console.Printf("AJARTEST info a wall falls down the street at %d (%.0f,%.0f), %.0f from him, heard at %.2f", level.maptime, s.pos.x, s.pos.y, dist, Heard(dist));
			}
			slamsHeard++;
		}
		if (breachShut || !breachSec || t < slams.Size() * SLAM_TICS) return;
		if (!breachDown)
		{
			// as soon as nobody stands in it and he is on the hall's side of it
			if (PastBreach(mo) <= mo.radius || Occupied(breachSec)) { breachWaited++; return; }
			breachDown = true;
			breachDownAt = level.maptime;
		}
		// its floor comes up to its ceiling: Doom's stone fills the hole (the lower on both sides, tools/ajarend.py breach),
		// and the gallery's wall over it stays as it was (its upper, pegged to the gallery's ceiling)
		double c = breachSec.CenterCeiling();
		// (MoveFloor's destination is the plane's distance, not a height: PointToDist)
		breachSec.MoveFloor(BREACH_SPEED, breachSec.floorplane.PointToDist(breachSec.centerspot, c), -1, 1, false);
		if (breachSec.CenterFloor() >= c - 0.01) ShutBreach();
	}

	// does anything solid or shootable stand in s (its box over s's box)?
	static bool Occupied(Sector s)
	{
		double x1 = 1e9, y1 = 1e9, x2 = -1e9, y2 = -1e9;
		for (int k = 0; k < s.lines.Size(); k++)
		{
			Line l = s.lines[k];
			x1 = min(x1, min(l.v1.p.x, l.v2.p.x)); y1 = min(y1, min(l.v1.p.y, l.v2.p.y));
			x2 = max(x2, max(l.v1.p.x, l.v2.p.x)); y2 = max(y2, max(l.v1.p.y, l.v2.p.y));
		}
		let it = BlockThingsIterator.CreateFromPos((x1 + x2) / 2, (y1 + y2) / 2, s.CenterFloor(), 128, max(x2 - x1, y2 - y1) / 2 + 64, false);
		while (it.Next())
		{
			Actor a = it.thing;
			if (!(a.player || a.bSolid || a.bShootable) || a.bNoBlockmap) continue;
			if (a.pos.x + a.radius > x1 && a.pos.x - a.radius < x2 && a.pos.y + a.radius > y1 && a.pos.y - a.radius < y2) return true;
		}
		return false;
	}

	void ShutBreach()
	{
		breachShut = true;
		breachShutAt = level.maptime;
		int solid = Line.ML_BLOCKING | Line.ML_BLOCKEVERYTHING | Line.ML_SOUNDBLOCK;
		for (int k = 0; k < breachSec.lines.Size(); k++)
		{
			Line l = breachSec.lines[k];
			if (l.backsector) l.flags |= solid;
		}
		// Doom's stone in the hole on the gallery's side (its lower, from the gallery's floor to the breach's ceiling): the
		// generator gives it, unseen while the floors were level; set here again in case a map gave none
		Side sd = bLine.frontsector == breachSec ? bLine.sidedef[1] : bLine.sidedef[0];
		if (sd) sd.SetTexture(Side.bottom, TexMan.CheckForTexture(STONE, TexMan.Type_Any));
		if (breachSpot) breachSpot.A_StartSound(SLAM_SOUND, CHAN_AUTO);
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info the breach shut at %d (seized at %d; waited %d tics)", breachShutAt, seizedAt, breachWaited);
	}

	// --- 2: killed in the old cell -----------------------------------------------------------------------------------
	void Rescue(PlayerPawn mo)
	{
		Line l = h.FindLine(CAPSULE_DOOR);
		fellAt = mo.pos;
		snatch = Actor.Spawn("AjarSnatch", mo.pos);
		if (snatch) { snatch.angle = mo.angle; snatch.translation = mo.translation; snatch.sprite = mo.sprite; snatch.frame = mo.frame; snatch.vel.z = 1; }
		Actor.Spawn("TeleportFog", mo.pos, ALLOW_REPLACE);
		Vector2 n = (l.delta.y, -l.delta.x).Unit();
		Vector2 p = (l.v1.p + l.v2.p) / 2 + n * 40;
		mo.SetOrigin((p, l.frontsector.floorplane.ZAtPoint(p)), false);
		mo.angle = VectorAngle(n.x, n.y);
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		mo.health = mo.player.health = RESCUE_HEALTH;
		mo.bBuddha = false;
		mo.A_SetBlend("ff2010", 1.0, 40);
		mo.A_StartSound("misc/teleport", CHAN_AUTO);
		stand = STAND_TICS;
		mo.player.cheats |= CF_FROZEN;
		rescued = true;
		rescuedAt = level.maptime;
		Arrive(mo);
	}

	// --- RED off the frame -------------------------------------------------------------------------------------------
	void Monsters(int id, bool barred)
	{
		Line l = h.FindLine(id);
		if (!l) return;
		if (barred) l.flags |= Line.ML_BLOCKMONSTERS;
		else l.flags &= ~Line.ML_BLOCKMONSTERS;
	}

	// Does a's box cross l? Also how far its middle is along l and in front of it, and its reach across it.
	static bool, double, double, double Across(Actor a, Line l)
	{
		Vector2 dir = l.delta.Unit(), n = (dir.y, -dir.x);
		Vector2 rel = a.pos.xy - l.v1.p;
		double along = rel dot dir, d = rel dot n, reach = a.radius * (abs(n.x) + abs(n.y));
		bool on = along > -a.radius && along < l.delta.Length() + a.radius && abs(d) < reach;
		return on, along, d, reach;
	}

	// Whatever stands in the opening (its box over OLD_FRAME's line, or over the old hall's far side) is set clear of
	// it on the hall's side: what is over the frame's line goes through, as it would have on its next step, to where
	// the far side puts it, clear of that line.
	void ClearOpening()
	{
		Line lf = h.FindLine(OLD_FRAME), la = h.FindLine(OLD_FAR);
		if (!lf || !la) return;
		Vector2 na = (la.delta.y, -la.delta.x).Unit();
		double turn = VectorAngle(-la.delta.x, -la.delta.y) - VectorAngle(lf.delta.x, lf.delta.y);
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		Array<Actor> them;
		while (a = Actor(it.Next())) if (!a.player && (a.bSolid || a.bShootable) && !a.bNoBlockmap && a.health > 0) them.Push(a);
		for (int i = 0; i < them.Size(); i++)
		{
			a = them[i];
			bool on;
			double along, d, reach;
			[on, along, d, reach] = Across(a, lf);
			if (on)
			{
				double u = along / lf.delta.Length();
				Vector2 q = la.v2.p - la.delta * u + na * (reach + 1);
				a.SetOrigin((q, la.frontsector.floorplane.ZAtPoint(q)), false);
				a.angle += turn;
				a.vel.xy = Actor.RotateVector(a.vel.xy, turn);
				Settle(a, na);
				cleared++;
				continue;
			}
			[on, along, d, reach] = Across(a, la);
			if (on)
			{
				a.SetOrigin((a.pos.xy + na * (reach + 1 - d), a.pos.z), false);
				Settle(a, na);
				cleared++;
			}
		}
	}

	// on into the hall until it stands clear of whatever else is there (another thing set clear the same way)
	static void Settle(Actor a, Vector2 na)
	{
		for (int k = 0; k < 16 && !a.TestMobjLocation(); k++) a.SetOrigin((a.pos.xy + na * 8, a.pos.z), false);
		a.ClearInterpolation();
	}

	void OpenTimeDoor()
	{
		ClearOpening();
		h.Link(OLD_FRAME, CAPSULE_DOOR, "AJFRAME");
		h.Link(CAPSULE_DOOR, OLD_FRAME, TIME_TEX);      // and back, while it is open: he may turn back from the capsule
		Monsters(OLD_FRAME, true);
		Monsters(CAPSULE_DOOR, true);
		timeDoor = true;
		timeDoorAt = level.maptime;
	}

	// --- 3: the capsule ----------------------------------------------------------------------------------------------
	void Arrive(PlayerPawn mo)
	{
		phase = CAPSULE;
		arrivedAt = level.maptime;
		if (fl) fl.held = true;         // he has left the old hall for good: no more of the flood
		// MAP01's own piece from here on, through the night room and the true cell (the level's own until now)
		if (music != CAPSULE_MUSIC) { music = CAPSULE_MUSIC; musicAt = level.maptime; S_ChangeMusic(music); }
		WeaponAway(mo);
		mo.bBuddha = false;
		// the time door shuts behind him: what is in the old cell stays there
		if (timeDoor)
		{
			h.Link(OLD_FRAME, 0, "AJFRAME");
			h.Link(CAPSULE_DOOR, 0, TIME_TEX);
			Monsters(OLD_FRAME, false);
			Monsters(CAPSULE_DOOR, false);
			timeDoor = false;
		}
		// RED leaves his hands (or the frame it was left in) and leans in the watched cell, where the figure finds it
		if (h.carried == red) h.carried = null;        // in silence (the take is a thief's sound): RED's sound is the dark's, its lean on brick
		else if (red.frame) h.Unhang(red.frame);
		red.carried = true;
		red.args[0] = RED_FAR;          // its other far side, for the rest of the map
		Lean(W(RED_X, RED_Y));
		scene = 0;
		step = 0;
		stepT = 0;
		stepAt.Clear();
	}

	// --- his weapon while he watches: the engine's own switch to no weapon (PendingWeapon null: the weapon lowers, and
	// BringUpWeapon then has none to raise), and back (BringUpWeapon with the one he had)
	void WeaponAway(PlayerPawn mo)
	{
		if (!weaponDown)
		{
			let p = mo.player;
			putAway = (p.PendingWeapon && p.PendingWeapon != WP_NOCHANGE) ? p.PendingWeapon : p.ReadyWeapon;
			weaponDown = true;
			weaponDownAt = level.maptime;
		}
		KeepDown(mo);
	}

	void KeepDown(PlayerPawn mo)
	{
		let p = mo.player;
		if (p.ReadyWeapon || (p.PendingWeapon && p.PendingWeapon != WP_NOCHANGE)) p.PendingWeapon = null;     // a weapon key pressed: down again
	}

	void WeaponBack(PlayerPawn mo)
	{
		let p = mo.player;
		weaponDown = false;
		weaponBackAt = level.maptime;
		if (!putAway || putAway.Owner != mo) return;
		p.PendingWeapon = putAway;
		if (!p.ReadyWeapon) mo.BringUpWeapon();
	}

	void Lean(Vector2 p)
	{
		red.carried = false;
		red.SetOrigin((p, level.PointInSector(p).floorplane.ZAtPoint(p)), false);
		red.angle = RED_ANGLE;
		red.ClearInterpolation();
		red.Show();
	}

	void Next() { step++; stepT = 0; stepAt.Push(scene); }

	void SceneTick(PlayerPawn mo)
	{
		if (hold) return;
		scene++;
		stepT++;
		bool moving = false;
		switch (step)
		{
		case 0:     // about a second after he came
			if (stepT >= 35) { Appear(mo); Next(); }
			break;
		case 1:     // the Doom guy on the cell's start spot, facing north
			if (stepT >= 30) Next();
			break;
		case 2:     // to where RED leans
			moving = true;
			if (WalkTo(W(60, -1294))) Next();
			break;
		case 3:     // takes it
			fig.angle = 90;
			if (stepT >= 10) { TakeRed(); Next(); }
			break;
		case 4:     // with it at its side to the frame
			moving = stepT > 16;
			if (moving && WalkTo(W(128, -1290))) Next();
			break;
		case 5:
			moving = true;
			if (WalkTo(W(128, -1270))) Next();
			break;
		case 6:     // hangs it
			fig.angle = 90;
			if (stepT >= 8) { HangRed(); Next(); }
			break;
		case 7:     // pauses
			if (stepT >= 40) { walked = 0; Next(); }
			break;
		case 8:     // out through it, on into the hall, and aside out of the doorway's view
			moving = true;
			if (walked >= STRAIGHT && InHallF(fig.pos.xy)) fig.angle += clamp(Actor.DeltaAngle(fig.angle, 270), -TURN, TURN);
			if (Forward(WALK_GONE)) { Gone(); Next(); }
			break;
		case 9:     // then the capsule's door opens
			if (stepT >= 20) { OpenCapsule(); Next(); }
			break;
		}
		if (fig)
		{
			fig.frame = moving ? (scene / 5) % 4 : 0;
			if (pack)
			{
				pack.bInvisible = !packOn;
				pack.SetOrigin((fig.pos.xy + Actor.AngleToVector(fig.angle + 90, PACK_SIDE), fig.pos.z + 3), true);
				pack.angle = fig.angle + 90;      // the panel along its way
			}
		}
	}

	void Appear(PlayerPawn mo)
	{
		Vector2 p = W(128, -1420);
		double z = level.PointInSector(p).floorplane.ZAtPoint(p);
		fig = LoopFigure(Actor.Spawn("LoopFigure", (p, z)));
		fig.angle = 90;
		fig.translation = mo.translation;
		pack = LoopPack(Actor.Spawn("LoopPack", (p, z + 6)));
		pack.bInvisible = true;
		packOn = false;
	}

	// a step of the walk to p; true there
	bool WalkTo(Vector2 p)
	{
		Vector2 d = p - fig.pos.xy;
		if (d.Length() <= SPEED) { fig.TryMove(p, false); return true; }
		fig.angle = VectorAngle(d.x, d.y);
		if (!fig.TryMove(fig.pos.xy + d.Unit() * SPEED, false)) blocked++;
		return false;
	}

	// a step straight on (through a portal as anything walks through one); true when `far` has been walked. Refused (it
	// is not solid, but a line may be), it is set there all the same in MAP01's hall (the free floor south of the runner)
	bool Forward(double far)
	{
		Vector2 to = fig.pos.xy + Actor.AngleToVector(fig.angle, SPEED);
		if (!fig.TryMove(to, false))
		{
			blocked++;
			if (!InHallF(fig.pos.xy)) return blocked > 10;
			fig.SetOrigin((to, fig.pos.z), true);
		}
		walked += SPEED;
		return walked >= far;
	}

	void TakeRed()
	{
		red.carried = true;
		red.Hide();
		packOn = true;
		h.PlayTake(fig);
	}

	// RED into the watched frame. The frame is AFTER, so the times' rule opens it onto RED's far side AFTER (261, the
	// old hall's); the watched scene is MAP01's own first second, so it is pointed at MAP01's hall instead, 201 (NOW):
	// the old hall's far side shut again, the watched frame and MAP01's far side joined.
	void HangRed()
	{
		packOn = false;
		h.Hang(red, h.FindFrame(WATCH_FRAME));
		if (red.args[0] != RED_FAR)
		{
			h.Link(red.args[0], 0, red.BackTex());
			red.args[0] = RED_FAR;
			h.Link(WATCH_FRAME, RED_FAR, "AJFRAME");
			h.Link(RED_FAR, WATCH_FRAME, red.BackTex());
		}
		h.PlaySet(fig);
	}

	void Gone()
	{
		if (fig) figLast = fig.pos;
		if (pack) pack.Destroy();
		if (fig) fig.Destroy();
		figGone = true;
	}

	void OpenCapsule()
	{
		h.Link(CAPSULE_DOOR, NIGHT_WEST, TIME_TEX);
		h.Link(NIGHT_WEST, CAPSULE_DOOR, TIME_TEX);
		capsuleOpen = true;
		capsuleOpenAt = level.maptime;
	}

	// --- 4: out of the capsule into the night room ------------------------------------------------------------------
	void GoneOut()
	{
		phase = NIGHT;
		outAt = level.maptime;
		h.Link(CAPSULE_DOOR, 0, TIME_TEX);
		h.Link(NIGHT_WEST, 0, TIME_TEX);
		capsuleOpen = false;
		if (red.frame) h.Unhang(red.frame);
		Lean(T(RED_X, RED_Y));
	}

	// Through the mouth he comes out of the true cell's south wall facing north, 80 south of MAP01's start spot: he is set
	// on it at once (the picture is black from this tic), as MAP01 begins; the same AjarDark as MAP01's (map01.zs)
	void IntoTheCell(PlayerPawn mo)
	{
		darkBegun = true;
		darkAt = level.maptime;
		dark = AjarDark.Begin(mo, red, trueO, true);
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info through the mouth at %d: the dark begun, he set at (%.0f,%.0f) facing %.0f", darkAt, mo.pos.x, mo.pos.y, mo.angle);
	}

	void ShutSouth()
	{
		Line l = h.FindLine(CELL_SOUTH);
		if (l) l.flags |= Line.ML_BLOCKING | Line.ML_BLOCKEVERYTHING | Line.ML_SOUNDBLOCK;
		southShut = true;
		southShutAt = level.maptime;
	}

	// --- 6: the step -------------------------------------------------------------------------------------------------
	void End(PlayerPawn mo)
	{
		phase = ENDED;
		endAt = level.maptime;
		endT = 0;
		mo.player.cheats |= CF_TOTALLYFROZEN;
		mo.vel = (0, 0, 0);
		level.SetFrozen(true);
		caption = "THE END";
		finale = AjarFinale.Start(finaleShort);     // theme 45, THE END, the pictures and the cards (finale.zs)
	}

	override void RenderOverlay(RenderEvent e)
	{
		if (finale) { finale.Draw(e, caption); return; }
		if (dark) dark.Draw(e);
		// the frame between his step through the mouth and the next tic (the dark is begun at the start of a tic,
		// before he moves): already black, not a glimpse of the cell
		else if (phase == NIGHT && !darkBegun && InTrueCell(e.ViewPos.xy)) Screen.Dim(0, 1.0, 0, 0, Screen.GetWidth(), Screen.GetHeight());
		if (caption == "") return;
		Screen.DrawText(BigFont, Font.CR_GOLD, 320 - BigFont.StringWidth(caption) / 2, 360, caption, DTA_VirtualWidth, 640, DTA_VirtualHeight, 400);
	}
}
