// MAP30 "As You Were" (tools/map_asyouwere.py): what the level has of its own beside the times' rules (then.zs, leak.zs)
// and the end's (loop.zs, flood.zs).
//   * Map30SignalOut (20700): the viaduct's signal lamp by day (THEN, BEFORE), out: MAP29's Map29Signal in its "Out"
//     state from the start (MAP29 puts it out by its own night and day; MAP30 has none: each time one light).
//   * Map30Clock (20701): the market hall's clock THEN (task map30-then29): MAP29's (Map29TownClock, the lobby's face drawn
//     larger, args[1] per cent) at the afternoon's hour, half past three (AJ3ZA0, tools/gfx_asyouwere.py); args[0] 1 BEFORE's,
//     at the posts' 11.40 (AJ3ZB0). It does not go.
//   * Map30ColdPlate (20702): the cold store's plate over its door on the market hall's side, COLD STORE / KEEP THIS DOOR
//     SHUT (task map30-secrets; tools/gfx_asyouwere.py cold_plate, drawn as MAP29's market board at twice its size):
//     args[0] 0 new (BEFORE, THEN: AJ3VA0), 1 forty years on (NOW: AJ3VB0).
//   * Map30Glow: a door in frame c glows at under half its colour (mapinfo: MAP30's EventHandlers).
//   * Map30Day: THEN's and BEFORE's lamps by day are out (task map30-then29): every Column at those times (Doom's lamp: the street's, the
//     square's, the market's) has its glass grey, MAP29's AjarLampUnlit (src/trnslate.txt), as MAP29's Map29LampOut
//     by day. The lamp stays a Column (the tests count them).
//   * Map30Company: a company is its line's (task map30-company; below).
//   * Map30Places: the game saved once, as he first steps onto the theatre's stage AFTER (task map30-places; below).
//   * Map30PorchClock (20710), Map30Board (20711): the safe deposit's porch NOW and THEN, MAP29's (task map30-street).
//   * Map30Voice (20712): the archway's gate THEN, used, says MAP29's words for it at that hour (task map30-street).
//   * Map30Film: THEN's screen shows NOW's square, live, through a camera (task map30-street; below).
//   Map30Clock args[0] 2 (task map30-street): the market hall's clock NOW, stopped at 11.45 (MAP29's face AJ2D W).

class Map30SignalOut : Map29Signal
{
	States
	{
	Spawn:
		AJ2Q B -1;
		Stop;
	}
	override void PostBeginPlay() { Super.PostBeginPlay(); unlit = true; }
}

class Map30Clock : Actor
{
	Default { Radius 4; Height 8; +NOGRAVITY +NOBLOCKMAP +WALLSPRITE +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States
	{
	Spawn:
		AJ3Z A -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		double sc = args[1] > 0 ? args[1] / 100.0 : 1.0;
		scale = (sc, sc);
		if (args[0] == 1) frame = 1;
		else if (args[0] == 2)             // NOW (task map30-street): stopped at 11.45, MAP29's own face for it (Map29TownClock's
		{                                  // step AT_NOON: AJ2D W), as every stopped clock of NOW; until then MAP29's 23.50
			sprite = GetSpriteIndex('AJ2D');
			frame = 22;
		}
	}
}

// The safe deposit's porch NOW and THEN (task map30-street; tools/map_asyouwere.py sd_porch): MAP29's, at its time.
//   * Map30PorchClock (20710): the clock on the porch's edge, MAP29's street face (Map29Clock args 0, 80 per cent):
//     args[0] 0 THEN going at half past three, lit from inside (AJ3ZC0), 1 NOW forty years on, stopped at 11.45, dark
//     (AJ3ZD0); args[1] its size in per cent.
//   * Map30Board (20711): VAULT OPENS 11.45 A.M. on the pier (Map29Board): args[0] 0 THEN as MAP29 has it (AJ2GA0), 1
//     NOW forty years on (AJ3UA0).
class Map30PorchClock : Actor
{
	Default { Radius 4; Height 8; +NOGRAVITY +NOBLOCKMAP +WALLSPRITE +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States
	{
	Spawn:
		AJ3Z C -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		double sc = args[1] > 0 ? args[1] / 100.0 : 1.0;
		scale = (sc, sc);
		bBright = args[0] == 0;
		if (args[0] == 1) frame = 3;
	}
}

class Map30Board : Actor
{
	Default { Radius 4; Height 8; Scale 0.5; +NOGRAVITY +NOBLOCKMAP +WALLSPRITE +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States
	{
	Spawn:
		AJ2G A -1;
		Stop;
	Old:
		AJ3U A -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		if (args[0] == 1) SetStateLabel("Old");
	}
}

// The ways by the hour THEN (task map30-street): MAP29's rule (map29.zs Map29.UseHours) at THEN's hour, half past three
// in the afternoon of MAP29's day. Of MAP29's ways MAP30 has the Palace's doors (open: past two), the market's gateways
// (open: past eight) and the archway's iron gate (shut by day): only the gate speaks, used, through this voice (tid
// VOICE_TID, Thing_Activate from the gate's line THEN): MAP29's YARD_WORDS' first line. Its second, the safe deposit's
// stair to the roofs, is MAP29's puzzle's and not in MAP30.
class Map30Voice : Actor
{
	const VOICE_TID = 3440;
	const YARD_WORDS = "The yard is locked by day.";
	int heard;                             // (the tests)
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }
	override void Activate(Actor activator)
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h) return;
		heard++;
		h.Say(YARD_WORDS);
	}
}

// The film THEN (task map30-street; PLAN.md, "MAP30: the street as MAP29's, the film, the plates"): MAP29's picture
// house shows NOW's square through a camera (map29town.zs Map29Town.MakeFilm); THEN is the afternoon of the same day,
// CONTINUOUS PERFORMANCE, the same film. THEN's screen (the line carrying AJ29FM: map_asyouwere.town_tex) shows MAP30's
// NOW square, live, grey (the floor before the screen desaturated, as MAP29's), through a camera at MAP29's camera's
// place in NOW's square (MAP29's (2240, 8296) is its NOW square, 8192 north of its THEN: MAP30's NOW (2240, 104)), its
// height, pitch and field of view; the projector's whirr in THEN's box. No figures (MAP29's turn is not MAP30's). The
// other times' screens are pictures (NOW's and AFTER's blank, BEFORE's lit).
class Map30Film : EventHandler
{
	const CAM_X = 2240;
	const CAM_Y = 104;
	const CAM_Z = 64;
	const CAM_FOV = 50;
	const CAM_PITCH = 5;
	const WHIRR_X = 1700;                  // the projector THEN (Map29Town's + 8192)
	const WHIRR_Y = -3344 + 8192;
	const FILM = "AJ29FM";
	Actor cam, whirr;

	static Map30Film Get() { return Map30Film(EventHandler.Find("Map30Film")); }
	override void WorldLoaded(WorldEvent e)
	{
		if (!(level.mapname ~== "MAP30")) return;
		if (e.IsSaveGame) { if (cam) TexMan.SetCameraToTexture(cam, FILM, CAM_FOV); return; }
		Vector2 at = (CAM_X, CAM_Y);
		cam = Actor.Spawn("AjarCam", (at, level.PointInSector(at).floorplane.ZatPoint(at) + CAM_Z));
		if (cam) { cam.angle = 90; cam.pitch = CAM_PITCH; TexMan.SetCameraToTexture(cam, FILM, CAM_FOV); }
		whirr = Actor.Spawn("Map29Whirr", (WHIRR_X, WHIRR_Y, 184));
		if (whirr) whirr.A_StartSound("ajar/hum", CHAN_BODY, CHANF_LOOPING, 0.3, ATTN_NORM, 1.8);
	}
	// (the tests' frame rate measure: the camera gone, the screen draws no second scene)
	void StopCamera() { if (cam) { cam.Destroy(); cam = null; } }
}

class Map30ColdPlate : Actor
{
	Default { Radius 4; Height 8; Scale 0.5; +NOGRAVITY +NOBLOCKMAP +WALLSPRITE +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States
	{
	Spawn:
		AJ3V A -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		if (args[0] == 1) frame = 1;
	}
}

// A door in frame c (the market hall's east wall of white tiles, 107 / 127 / 147 / 167) glows dimmer: at a door's own
// glow the tiles round it went to blank white (the coordinator's look at MODE 11's view of c BEFORE, 2026-12-12).
// Re-attached every few tics, since AjarDoor.Show attaches its glow again whenever the door is shown.
class Map30Glow : EventHandler
{
	const STRENGTH = 0.45;
	static void Dim()
	{
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next()))
		{
			if (!d.frame || d.bInvisible || d.glowR <= 0) continue;
			int id = d.frame.tid;
			if (id != 107 && id != 127 && id != 147 && id != 167) continue;
			Color g = AjarDoor.glow[d.Colour()];
			d.A_AttachLight('glow', DynamicLight.PointLight, Color(int(g.r * STRENGTH), int(g.g * STRENGTH), int(g.b * STRENGTH)), d.glowR, d.glowR, 0, (0, 0, 56));
		}
	}
	override void WorldTick()
	{
		if (level.mapname ~== "MAP30" && level.maptime % 4 == 0) Dim();
	}
}

class Map30Day : EventHandler
{
	bool done;
	override void WorldTick()
	{
		if (done || !(level.mapname ~== "MAP30")) return;
		let th = AjarThenHandler.Get();
		if (!th || !th.ready) return;
		done = true;
		let it = ThinkerIterator.Create("Column");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (a.GetClass() != "Column") continue;
			int w = th.when.TimeOf(a.pos.xy);
			if (w == AjarThen.T_THEN || w == AjarThen.T_BEFORE) a.A_SetTranslation('AjarLampUnlit');
		}
	}
}

// The companies NOW and THEN (task map30-company, 2026-12-13; tools/map_asyouwere.py COMPANY AND FIGHTS; PLAN.md, "MAP30:
// company and fights, as designed: Doom thins as he goes back"). A company is its line's: each monster NOW or THEN (and
// each ambusher, and the monster it becomes) carries the thing id of the old door it came by: 3310 YELLOW's NOW (frame b,
// 106), 3311 PINK's NOW (c, 107), 3312 PINK's THEN (c, 127). The line stands while an old door (an old self, then.zs)
// hangs in that frame at that time. While it does not (the door taken down at its own time), the company never came:
//   * its living are away: in the leak's limbo (leak.zs AjarLeakLimbo, the closed room AFTER), dormant, unseen, wherever
//     they had walked to; back on their own start spots, as they stood there, once the line stands again, each waiting
//     while its spot is not free (AjarLeakHandler.FreeAt). An ambusher's monster's spot is the ambusher's;
//   * its dead stay dead and lie hidden where they fell, with whatever they dropped that was not picked up (as the
//     leak's, in its first DROP_TICS after the death); shown again with the line;
//   * its ambushers that have not come do not come: their cause is held (args[0] 0, disarmed) and given back with the
//     line (ajar.zs AmbushTick).
// then.zs's company (stand-ins, old bones at another time) does not take these monsters (NoCompany, in then.zs's three
// places beside Map27.NoCompany and AjarHinge.GateNoCompany), nor are they the leak's strangers (leak.zs Setup): a
// monster killed THEN leaves no bones NOW.
class Map30Company : EventHandler
{
	const N = 3;
	const DROP_TICS = 70;                  // (leak.zs's)
	const TID0 = 3310;                     // the companies' thing ids: 3310 + c

	bool ready, takenOut;
	int stands;                            // a bit for each company whose line stands
	AjarHandler h;
	Vector3 limbo;
	// its monsters (placed, and those its ambushers became): their own spots, away or not, the tic they died
	Array<Actor> mon;
	Array<int> monCo, diedAt;
	Array<double> hx, hy, hz, ha;
	Array<bool> isAway;
	// what its dead dropped
	Array<Actor> items;
	Array<int> itemCo;
	// its ambushers (and their spots and causes, kept after they come)
	Array<AjarAmbush> amb;
	Array<int> ambCo, ambCause, ambKind;
	Array<double> ambX, ambY, ambZ;
	Array<bool> ambCame;
	Array<Actor> pending;                  // monsters spawned since the last tic on an ambusher's spot, and its ambusher
	Array<int> pendingAmb;
	int flips, adopted;                    // (the tests)

	static Map30Company Get() { return Map30Company(EventHandler.Find("Map30Company")); }
	// a's company (0..2), -1 none
	clearscope static int CompanyOf(Actor a)
	{
		if (!a || !(level.mapname ~== "MAP30")) return -1;
		for (int c = 0; c < N; c++) if (a.tid == TidOf(c)) return c;
		return -1;
	}
	clearscope static int TidOf(int c) { return TID0 + c; }
	clearscope static int FrameOf(int c) { return c == 0 ? 106 : c == 1 ? 107 : 127; }
	clearscope static string NameOf(int c) { return c == 0 ? "YELLOW's NOW" : c == 1 ? "PINK's NOW" : "PINK's THEN"; }
	// then.zs's company and the leak's strangers leave a's alone: it is its line's
	clearscope static bool NoCompany(Actor a) { return CompanyOf(a) >= 0; }
	bool LineStands(int c) { return (stands & (1 << c)) != 0; }
	static bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0; }

	void Setup()
	{
		ready = true;
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		let li = ThinkerIterator.Create("AjarLeakLimbo");
		Actor lb = Actor(li.Next());
		if (lb) limbo = lb.pos;
		for (int c = 0; c < N; c++)
		{
			let it = level.CreateActorIterator(TidOf(c));
			Actor a;
			while (a = it.Next())
			{
				let am = AjarAmbush(a);
				if (am)
				{
					amb.Push(am); ambCo.Push(c); ambCause.Push(am.args[0]); ambKind.Push(am.args[1]); ambX.Push(am.pos.x); ambY.Push(am.pos.y); ambZ.Push(am.floorz);
					ambCame.Push(false);
				}
				else if (a.bIsMonster) Add(a, c);
			}
		}
		stands = (1 << N) - 1;             // as laid: every line stands
		int now = Compute();
		if (now != stands) Flip(now);
		if (Testing())
			Console.Printf("AJARTEST info company: %d monsters, %d ambushers; lines %x", mon.Size(), amb.Size(), stands);
	}
	void Add(Actor a, int c)
	{
		mon.Push(a); monCo.Push(c); diedAt.Push(-1); isAway.Push(false);
		hx.Push(a.pos.x); hy.Push(a.pos.y); hz.Push(a.pos.z); ha.Push(a.angle);
	}

	// the lines that stand: an old door in the company's frame
	int Compute()
	{
		int s = 0;
		for (int c = 0; c < N; c++)
		{
			AjarFrame f = h ? h.FindFrame(FrameOf(c)) : null;
			if (f && f.door && f.door.IsOld()) s |= 1 << c;
		}
		return s;
	}

	void Flip(int now)
	{
		int changed = stands ^ now;
		stands = now;
		flips++;
		for (int i = 0; i < mon.Size(); i++)
			if (changed & (1 << monCo[i])) { if (LineStands(monCo[i])) Back(i); else Away(i); }
		for (int i = 0; i < items.Size(); i++)
			if (changed & (1 << itemCo[i])) ShowItem(i, LineStands(itemCo[i]));
		for (int j = 0; j < amb.Size(); j++)
			if (changed & (1 << ambCo[j])) Hold(j, !LineStands(ambCo[j]));
		if (Testing())
			Console.Printf("AJARTEST info company flip %d at t=%d: lines %x (changed %x)", flips, level.maptime, stands, changed);
	}

	void Away(int i)
	{
		Actor a = mon[i];
		if (!a || a.bDestroyed) return;
		if (a.health <= 0) { a.bInvisible = true; return; }       // killed is for good: the corpse is not there
		if (isAway[i]) return;
		isAway[i] = true;
		a.Deactivate(null);
		a.target = null;
		a.lastenemy = null;
		int k = i % 96;                    // (the leak's own slots are the limbo's south rows)
		a.SetOrigin(limbo + ((k % 12) * 40 - 220, (k / 12) * 40 - 80, 0), false);
		a.vel = (0, 0, 0);
		a.bInvisible = true;
		a.ClearInterpolation();
	}
	// back at its own spot, as it stood there at the start; not yet while the spot is not free
	void Back(int i)
	{
		Actor a = mon[i];
		if (!a || a.bDestroyed) return;
		if (a.health <= 0) { a.bInvisible = false; return; }
		if (!isAway[i]) return;
		Vector3 home = (hx[i], hy[i], hz[i]);
		if (!AjarLeakHandler.FreeAt(a, home)) return;
		isAway[i] = false;
		a.SetOrigin(home, false);
		a.angle = ha[i];
		a.vel = (0, 0, 0);
		a.bInvisible = false;
		a.ClearInterpolation();
		a.Activate(null);
		a.SetState(a.SpawnState);
	}
	void ShowItem(int i, bool there)
	{
		Actor a = items[i];
		if (!a || a.bDestroyed) return;                            // picked up: his, and gone
		if (Inventory(a) && Inventory(a).Owner) return;
		a.bInvisible = !there;
		a.bSpecial = there;
	}
	// an ambusher of a company away: its cause held, disarmed (AmbushTick looks at args[0]); given back with the line
	void Hold(int j, bool away)
	{
		let a = amb[j];
		if (!a) return;
		if (away) { a.args[0] = 0; a.armed = false; }
		else a.args[0] = ambCause[j];
	}

	// what a monster of the company drops as it dies (leak.zs Drops)
	void Drops(int i)
	{
		let t = mon[i];
		if (!t || diedAt[i] < 0 || level.maptime - diedAt[i] > DROP_TICS) return;
		let bi = BlockThingsIterator.CreateFromPos(t.pos.x, t.pos.y, t.pos.z, 64, 32, false);
		while (bi.Next())
		{
			let a = Inventory(bi.thing);
			if (!a || !a.bDropped || a.Owner || items.Find(a) != items.Size()) continue;
			items.Push(a);
			itemCo.Push(monCo[i]);
			ShowItem(items.Size() - 1, LineStands(monCo[i]));
			if (Testing()) Console.Printf("AJARTEST info company: a %s dropped by one of %s", a.GetClassName(), NameOf(monCo[i]));
		}
	}

	// the monster an ambusher of a company becomes is that company's, its spot the ambusher's: AmbushTick spawns it on
	// the ambusher's spot (matched there as it is spawned: by this handler's next tic it has moved), and one that could
	// not stand there is gone again before this looks
	void Adopt()
	{
		for (int k = 0; k < pending.Size(); k++)
		{
			Actor p = pending[k];
			int j = pendingAmb[k];
			if (!p || p.bDestroyed || p.health <= 0 || p.tid || ambCame[j]) continue;
			ambCame[j] = true;
			p.ChangeTid(TidOf(ambCo[j]));
			Add(p, ambCo[j]);
			hx[hx.Size() - 1] = ambX[j]; hy[hy.Size() - 1] = ambY[j]; hz[hz.Size() - 1] = ambZ[j];
			adopted++;
			if (!LineStands(ambCo[j])) Away(mon.Size() - 1);
		}
		pending.Clear();
		pendingAmb.Clear();
	}

	// (the event comes at the monster's first tic, after its first step: the nearest of its kind's ambushers' spots not
	// come yet, within a step or two of it)
	override void WorldThingSpawned(WorldEvent e)
	{
		let p = e.thing;
		if (!ready || !p || !p.bIsMonster || p.tid) return;
		int best = -1;
		double bd = 32;
		for (int j = 0; j < amb.Size(); j++)
		{
			if (ambCame[j] || AjarHandler.AmbushClass(ambKind[j]) != p.GetClass()) continue;
			double d = (p.pos.xy - (ambX[j], ambY[j])).Length();
			if (d < bd) { bd = d; best = j; }
		}
		if (best < 0 || pendingAmb.Find(best) != pendingAmb.Size()) return;
		pending.Push(p);
		pendingAmb.Push(best);
	}

	override void WorldThingDied(WorldEvent e)
	{
		if (!ready || !e.thing) return;
		int i = mon.Find(e.thing);
		if (i < mon.Size()) diedAt[i] = level.maptime;
	}

	override void WorldTick()
	{
		if (!ready)
		{
			let th = AjarThenHandler.Get();
			if (!th || !th.ready) return;
			Setup();
			return;
		}
		if (pending.Size()) Adopt();
		int now = Compute();
		if (now != stands) Flip(now);
		for (int i = 0; i < mon.Size(); i++)
		{
			if (isAway[i] && LineStands(monCo[i])) Back(i);
			Drops(i);
		}
	}

	// the tests' walks and views: every company out at the first tic, ambushers too (map30test.zs)
	void TakeOut()
	{
		Array<Actor> all;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (CompanyOf(a) >= 0 && (a.bIsMonster || a is "AjarAmbush")) all.Push(a);
		int n = all.Size();
		for (int i = 0; i < n; i++) { all[i].ClearCounters(); all[i].Destroy(); }
		mon.Clear(); monCo.Clear(); diedAt.Clear(); hx.Clear(); hy.Clear(); hz.Clear(); ha.Clear(); isAway.Clear();
		items.Clear(); itemCo.Clear();
		amb.Clear(); ambCo.Clear(); ambCause.Clear(); ambKind.Clear(); ambX.Clear(); ambY.Clear(); ambZ.Clear(); ambCame.Clear();
		takenOut = true;
		if (Testing()) Console.Printf("AJARTEST info company: taken out, %d things", n);
	}
}

// The theatre and the hotel AFTER (task map30-places; tools/places30.py; PLAN.md, "MAP30: the theatre and the hotel
// AFTER, as designed"): the game is saved once, the first time he stands on the theatre's stage (its sectors tagged
// STAGE_TAG, places30.STAGE_TAG), coming out of the wings: the house is in front of him. A death in the house then costs
// the house, not the round. Once only, whichever way he comes onto it (the heap from the stalls too), and never again.
class Map30Places : EventHandler
{
	const STAGE_TAG = 3990;
	bool saved;
	int savedAt;                // (the tests)
	Array<int> stage;
	static Map30Places Get() { return Map30Places(EventHandler.Find("Map30Places")); }
	// Which of the two places p is in (MAP30's own coordinates): 1 the theatre (with tunnels 1 and 2), 2 the hotel (with
	// tunnel 3), 0 neither. Their company (stage 3, places30.COMPANY_T, COMPANY_H) belongs to no line and
	// to no region: these are plain monsters of the level, told only by where they stand (the tests take them out with
	// the town's companies, map30test.zs). Nothing else of the level stands west of x 0 AFTER.
	const T_X = -2560;          // MAP03's (0, 0) here (places30.THEATRE AFTER)
	const T_Y = -11008;
	const H_X = -3136;          // MAP02's (places30.HOTEL AFTER)
	const H_Y = -9280;
	clearscope static int InPlaces(Vector2 p)
	{
		if (p.x >= 0 || p.y > -8000 || p.y < -11600) return 0;
		Vector2 q = p - (H_X, H_Y);                     // the hotel: the rooms' block west of the lobby, and the lobby
		if ((q.x >= -2000 && q.x < -96 && q.y >= -128 && q.y <= 1300) || (q.x >= -96 && q.x <= 560 && q.y >= 0 && q.y <= 600)) return 2;
		return 1;
	}
	override void WorldLoaded(WorldEvent e)
	{
		if (!(level.mapname ~== "MAP30")) return;
		stage.Clear();
		let it = level.CreateSectorTagIterator(STAGE_TAG);
		int i;
		while ((i = it.Next()) >= 0) stage.Push(i);
	}
	override void WorldTick()
	{
		if (saved || !stage.Size()) return;
		let mo = players[consoleplayer].mo;
		if (!mo || mo.health <= 0 || mo.pos.z > mo.floorz + 1 || stage.Find(mo.CurSector.Index()) == stage.Size()) return;
		saved = true;
		savedAt = level.maptime;
		LevelLocals.MakeAutoSave();
	}
}
