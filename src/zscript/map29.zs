// MAP29 "Second Fix", stage 1: the morning (tools/map_secondfix.py, THE MORNING; PLAN.md, "MAP29"). The level's own
// handler, Map29 (MAP29's mapinfo entry), and its things:
//   * Map29Clock (20570): a clock face on a wall (a wall sprite, its bottom at the thing's height), args[0] 0 a street
//     clock (the night lab's lit face, gfx_night.clock "going": sprites AJ2A, AJ2B), 1 the lobby's (no glow, a brass
//     rim: AJ2C, AJ2D); args[1] its size in per cent. Frame k of those shows Map29.MinuteOf(k) (gfx_secondfix.STEPS):
//     0 is 23.50, then 0.00 to 11.45 by quarters of an hour. All three stand at 23.50 through the night.
//   * Map29Bench (20571, tid 2995): the bench before the gate. USE at its front or its back (Thing_Activate): the first
//     time it asks; a second USE within ten seconds starts the wait. After the morning it only tells the time.
//   * Map29Voice (20572, tid 2996): the strongroom door's mouth: USE while the time lock holds it says why.
//   * Map29Leaf (20573): the clocked door's leaf (AJDT, the clocked door's own sprite) standing open in door 4 of bus
//     10, unseen until the turn: scenery, nobody takes it.
// The wait (WAIT tics): the player frozen where he sits, turned to the gate, his weapon lowered; the light of every
// sector tagged OUTDOOR_TAG from its night's value up to DAY (MAP22's square THEN); the sky from the night's to MAP22's
// day sky (level.ChangeSky at SKY_AT, under a short pale blend); the clocks' hands from 23.50 to 11.45; the street lamps
// (tid LAMP_TID, Doom's Column) put out one by one near the end (each made a Map29LampOut: the same lamp, unlit); bus
// 10's blinds up, door by door (their upper AJNSHT made AJ29BO, door 4 left); the night's music stopped. At its end, in
// one tic: the clocks at 11.45, the day's music THEN (MAP22's PEACE), the time lock opens (Door_Open on VAULT_DOOR_TAG,
// a heavy sound at the door) and the turn: the clocked door's leaf in door 4, its back wall the same stop at night
// (AJ29NT), MAP22's words and its hanging sound. GATE_FALLS tics on (two seconds) the gate's bars come down with a
// crash (their texture gone at both sides, Line_SetBlocking clears the line: the square is open ground), and the
// music is MAP22's fight; from COMPANY tics on the turn's company is due (ajar.zs AmbushTick cause 69, CompanyDue: the
// first wave comes a moment after, the others by their `after`).
// MorningHasCome(): the morning has come (a later stage asks).
// Stage 2, the night's work (tools/map_secondfix.py THE NIGHT'S WORK; the door rules are the fitter's lab's, fitter.zs):
//   * Map29Sheet (20575): the fitters' works order pinned over the fitters' bench in the fitting shop (a wall sprite,
//     AJ2VA0, a third of its size); its words on USE come from a Map29Voice with args[0] 1 (tid 2997).
//   * Map29Stop (20574): the stop's post in the square with its clock (look 1's, as MAP28's AjarTownStand args[0] 5),
//     its face going with the level's clocks: 23.50 through the night, 11.45 from the morning (sprites AJ2J, AJ2N).
//   * Map29Notice (20576): the fitters' notice DOORS / DOWN ONLY at each of the three drops (the lantern's lip, the
//     gallery's gap, the hall's gap): a wall sprite (AJ2OA0, 80 by 40), and with args[0] 1 its plain back (AJ2OB0),
//     hung 2 behind it facing the other way, so that from the far side nothing reads mirrored. args[0] 2 and 3: the
//     same board and back on two posts 40 high (AJ2OC0, AJ2OD0), standing on the floor before a rail.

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
		if (m) m.UseBench(activator);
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
		else m.UseLock(activator);                             // the strongroom door
	}
}

// the fitters' works order on the wall over the fitters' bench (gfx_secondfix.order_sheet: 192 by 130, a third of it)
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
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		if (args[0] == 1) SetStateLabel("Back");
		else if (args[0] == 2) SetStateLabel("Posts");
		else if (args[0] == 3) SetStateLabel("PostsBack");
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

// a street lamp put out: Doom's Column, not lit
class Map29LampOut : Actor
{
	Default { Radius 16; Height 48; +SOLID }
	States { Spawn: COLU A -1; Stop; }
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
	const DOOR4_BACK = 2993;               // line id: door 4's back wall
	const GATE_LINE = 2994;                // line id: the gate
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
	const NIGHT_STOP = "AJ29NT";
	const NIGHT_STOP_LIGHT = 200;
	const TURN_WORDS = "The line runs to the same stop, forty years on.\nSomething is coming the other way.";     // MAP22's
	const SHEET_WORDS = "The fitters' sheet: three lines for the safe deposit.\nGallery to shop, plain. Hall to gallery, blue.\nLobby to hall, red.";
	// the strongroom door while the time lock holds it: the morning's time against the clocks' (23.50), and the bench
	const LOCK_WORDS = "The time lock is set for a quarter to twelve in the morning.\nIt is ten to midnight. There is a bench by the gate.";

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
		for (int k = 0; k < lamps.Size(); k++) lampAt.Push(LAMPS_AT + (k * 37) % LAMPS_OVER);
		// bus 10's south doors: the lines whose upper shows the blind's slats, south of door 4's back wall
		double backY = 1e9;
		let bi = level.CreateLineIdIterator(DOOR4_BACK);
		if ((i = bi.Next()) >= 0) backY = level.lines[i].v1.p.y;
		for (i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.v1.p.y != l.v2.p.y || l.v1.p.y >= backY || l.v1.p.y < backY - 32) continue;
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
	}

	// --- the bench and the strongroom door -------------------------------------------------------------------------
	void UseBench(Actor who)
	{
		if (morning) { Say("A quarter to twelve."); return; }
		if (Waiting()) return;
		if (level.maptime - askedAt <= ASK) { StartWait(who); return; }
		askedAt = level.maptime;
		Say("Sit, and wait for the morning?\nUSE again to wait.");
	}

	void UseLock(Actor who)
	{
		if (!morning) Say(LOCK_WORDS);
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
		PlayPiece("");
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the wait begins at t=%d", level.maptime);
	}

	override void WorldTick()
	{
		if (Waiting()) PassTheNight();
		if (turnAt < 0) return;
		int t = level.maptime - turnAt;
		if (waiter && waiter.player && t <= 12)            // the weapon comes up again
		{
			let psp = waiter.player.FindPSprite(PSP_WEAPON);
			if (psp) psp.y = max(WEAPONTOP, psp.y - 8);
		}
		if (!gateDown && t >= GATE_FALLS) GateFalls();
	}

	void PassTheNight()
	{
		int t = level.maptime - waitFrom;
		let mo = waiter;
		if (mo)
		{
			mo.vel = (0, 0, 0);
			mo.angle += clamp(Actor.DeltaAngle(mo.angle, 90), -6, 6);
			mo.pitch += clamp(-mo.pitch, -3, 3);
			let psp = mo.player ? mo.player.FindPSprite(PSP_WEAPON) : null;
			if (psp) psp.y = min(WEAPONBOTTOM, psp.y + 8);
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
		if (waiter && waiter.player) waiter.player.cheats &= ~CF_TOTALLYFROZEN;
		PlayPiece(PEACE);
		// the time lock
		level.ExecuteSpecial(11 /* Door_Open */, null, null, false, VAULT_DOOR_TAG, 8);
		if (voice) voice.A_StartSound("doors/dr2_open", CHAN_AUTO, 0, 1.0, ATTN_NORM, 0.6);
		// the turn: the clocked door hung in door 4, open onto the same stop forty years on
		if (leaf)
		{
			leaf.bInvisible = false;
			leaf.A_StartSound("plats/pt1_stop", CHAN_AUTO, 0, 1.0, ATTN_NONE, 0.7);     // the door set (ajar.zs SET_SOUND)
		}
		let it = level.CreateLineIdIterator(DOOR4_BACK);
		int i;
		while ((i = it.Next()) >= 0)
			for (int s = 0; s < 2; s++)
			{
				let sd = level.lines[i].sidedef[s];
				if (!sd) continue;
				sd.SetTexture(Side.mid, TexMan.CheckForTexture(NIGHT_STOP, TexMan.Type_Any));
				sd.Light = NIGHT_STOP_LIGHT;            // its own light: the night as it is there, not the bus's shadow
				sd.Flags |= Side.WALLF_ABSLIGHTING;
			}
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
		}
		PlayPiece(FIGHT);
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the gate comes down at t=%d", level.maptime);
	}

	// (the tests) the morning at once, from wherever the player is
	void MorningNow(PlayerPawn mo)
	{
		if (morning) return;
		if (waitFrom < 0) StartWait(mo);
		EndWait();
	}
}
