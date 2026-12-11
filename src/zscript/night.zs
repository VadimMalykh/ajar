// The night lab (map NIGHT: tools/map_night.py, tools/gfx_night.py; the tests nighttest.zs; PLAN.md, "The night lab
// (built 2026-12-06)"). Three things for MAP28 "Return to Depot", each built on the then and now lab's machinery
// (then.zs: AjarThen, AjarThenCause, AjarThenHandler.SetCause).
//
// Lines by the clock. A line is a fixed doorway (or a frame) behind a roller shutter; a line's shutter is up while
// its stop's clock shows an hour of its service (NightLine: args[3] FIRST, args[4] LAST, minutes after midnight; a
// line whose LAST is earlier than its FIRST runs past midnight), down otherwise. Each shutter, at each time, is an
// ordinary long cause of two settings (0 down, 1 up; its sectors `hold`: it does not come down on anything standing
// under it, ajarthen.heights): THEN's follows the clock's hour, NOW's the hour the clock shows NOW. AjarNight (the
// map's event handler) sets them each tic by AjarThenHandler.SetCause, so NOW follows "at once" as for any cause
// (over MOVE_TICS).
//   * NightClock (thing 20380, THEN): args[0] its hour at the start (minutes), args[1] the master that drives it (a
//     clock's tid; 0: it drives itself), args[2] its size in per cent, args[3] 1: it is a master, args[4] 1: stopped
//     at the start. THEN it shows its hour, lit and with its seconds hand going while it goes, unlit with a red flag
//     while stopped. NOW (its NOW self, made here) it shows 11.45 if it goes THEN, else the hour it was stopped at.
//   * NightFixture (20381, THEN): args[0] its clock, args[1] 0 the winder, 1 the stop switch. USE at its wall piece
//     (Thing_Activate on its tid) works it THEN; NOW its self is dead (no special on the wall). The winder puts the
//     clock's hands on to the next hour at which one of its lines changes (a stopped clock too: it stays stopped, and
//     NOW shows the new hour); the switch stops it and starts it again. A clock driven by a master has no fixtures:
//     the master's work it. Each says what it did: the winder the lines that open or shut THEN, the switch the lines
//     whose NOW shutter it moves ("Forty years on, it still shows 23.45: PORTERS opens there.", 2026-12-08).
//   * The clocked door hung in a line's frame (the frame behind the mouth, found by the plate's place at each time)
//     while that line's shutter at the other time is down: the walk stops at the leaf, and he is told why ("Forty
//     years on, PORTERS is shut: / the clock there stands at 11.45.", or "Forty years back, ..."; LeafWords).
//   * NightLine (20385, THEN, over the line's mouth): args[0] its clock, args[1] and args[2] the THEN and NOW shutters'
//     causes, args[3] and args[4] its hours; user_plate its plate (PLATES, the sprite frame of AJNP and AJNQ). It
//     draws its hour plate THEN and its NOW self.
//   * A line with no NOW shutter (args[2] 0) is a line of THEN alone (MAP28's last part, "The last bus", 2026-12-09:
//     bus 10's doors 4 and 5 on the stop's clock): it has no NOW self and draws no plate (the map draws its plate on
//     the wall). A clock whose driver drives lines of THEN alone and no other, and that clock's fixtures, have no NOW
//     self either: nothing of them stands NOW.
// The hours a face is drawn for are the sprite frames A, B, ... in the order of FACES (AjarNight): the night lab's
// (tools/map_night.py's HOURS: every line's FIRST and LAST, every clock's start, 11.45, sorted), then MAP28's
// (tools/gfx_return_hill.py FACES_MORE, then tools/gfx_return_depot.py FACES_MORE). An hour not in FACES falls back on
// the map's own sorted list (hours).
//
// The bridge. NightFelled (20382) is a long cause of two settings (standing, felled), set by its lever THEN
// (Thing_Activate) and never back: USE again says so. Each NightDeck (20383; args[0] the cause, args[1] its deck's
// sector tag, args[2] how deep the ravine's floor lies under 0, args[3] how far over it every sector of the deck comes
// to rest, the parapets as the planks, args[4] 1: NOW) moves
// its own deck at its own time the moment the cause is set: a short lurch, then a fall that gathers speed as a body
// falls, with splinters, a crash and dust at the bottom; NOW, once down, the deck's floor takes the sector's
// user_wreck flat (forty years in the ravine). What stands on a deck goes down with it.
//
// The stand (NightStand, 20384, THEN): where a door leans, facing the thing's angle. USE at the stand's rail
// (Thing_Activate on its tid) with a door carried and the stand empty leans that door there; with empty hands at an
// empty stand it says what it is. USE at a door on it (AjarDoor.Used, ajar.zs TakeLeaning's hook FromStand) takes it
// with empty hands and swaps it for the door carried. A door on a stand is a leaning door as any (args[2] 0, no frame):
// it opens nothing, joins no times, and is nobody's way.

class NightClock : Actor
{
	int minute;                // the hour its hands show THEN, minutes after midnight
	bool going;
	NightClock driver;         // the clock whose hour and going it shows: its master, or itself
	Actor nowSelf, hand;
	Default { Radius 4; Height 8; +NOGRAVITY +NOBLOCKMAP +WALLSPRITE +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States
	{
	Spawn:
		AJNG A -1;
		Stop;
	Load:                      // only so that these sprites are loaded
		AJNS A 0;
		AJNO A 0;
		AJNH A 0;
		Stop;
	}
	bool IsMaster() { return args[3] == 1; }
}

class NightFixture : Actor
{
	Actor nowSelf;
	int uses;                  // (the tests)
	Default { Radius 4; Height 8; +NOGRAVITY +NOBLOCKMAP +WALLSPRITE +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States
	{
	Spawn:
		AJNW A -1;
		Stop;
	Load:
		AJNX A 0;
		Stop;
	}
	override void Activate(Actor activator)
	{
		uses++;
		let nh = AjarNight.Get();
		if (nh) nh.Work(self, activator);
	}
}

class NightLine : Actor
{
	int user_plate;
	NightClock clock;
	AjarThenCause causeThen, causeNow;
	int openThen, openNow;     // as last set (-1: not yet)
	Actor nowSelf;
	AjarFrame frameThen, frameNow;     // the frame behind the line's mouth at each time, if it has one
	Default { Radius 4; Height 8; +NOGRAVITY +NOBLOCKMAP +WALLSPRITE +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States
	{
	Spawn:
		AJNP A -1;
		Stop;
	Load:
		AJNQ A 0;
		Stop;
	}
	bool InService(int v)
	{
		int f = args[3], l = args[4];
		return f < l ? (v >= f && v < l) : (v >= f || v < l);
	}
}

// A picture on a wall and nothing more: the NOW selves of the clocks, plates and fixtures, a seconds hand.
class NightDecor : Actor
{
	Default { Radius 4; Height 8; +NOGRAVITY +NOBLOCKMAP +WALLSPRITE +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States { Spawn: AJNO A -1; Stop; }
}

class NightFelled : AjarThenCause
{
	int refused;               // (the tests) USEs after it was felled
	override int Settings() { return 2; }
	override void Activate(Actor activator)
	{
		let th = AjarThenHandler.Get();
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!th) return;
		if (setting == 0)
		{
			th.SetCause(self, 1, activator);
			if (h) h.Say("The bridge goes down.\nForty years on, it is long gone.");
			return;
		}
		refused++;
		if (h) h.Say("The lever is down for good.\nNothing raises the bridge again.");
		if (activator) activator.A_StartSound("*usefail", CHAN_AUTO);
	}
}

// A deck: every sector of tag args[1] falls to args[3] - args[2] when its cause is set. A sector's user_rest (an int,
// default 0) moves its own rest by that much (MAP28's wreck, 2026-12-11: its lengths at different heights; pieces lying
// flat on the ravine's floor rise to theirs when the deck lands); its user_wreck is the flat it shows once down.
class NightDeck : Actor
{
	int stage;                 // 0 standing, 1 falling, 2 down
	int fallTic, startedAt, landedAt;
	double v, dropped;
	Array<int> secs;
	Array<double> base;
	AjarThenCause cause;
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE +NOINTERACTION }
	States { Spawn: TNT1 A -1; Stop; }
}

class NightDebris : Actor
{
	int age;
	Default { Radius 2; Height 2; Gravity 1.0; +NOBLOCKMAP +NOTELEPORT +DROPOFF +DONTSPLASH +CANNOTPUSH }
	States { Spawn: AJNB A -1; Stop; }
	override void Tick()
	{
		Super.Tick();
		if (++age > 175) { A_SetRenderStyle(max(0.0, 1.0 - (age - 175) / 70.0), STYLE_Translucent); if (age > 245) Destroy(); }
	}
}

class NightDust : Actor
{
	int age;
	Default { Radius 2; Height 2; +NOBLOCKMAP +NOGRAVITY +NOINTERACTION RenderStyle "Translucent"; Alpha 0.8; }
	States { Spawn: AJNU A 12; AJNU B 12; AJNU C -1; Stop; }
	override void Tick()
	{
		Super.Tick();
		SetOrigin(pos + (0, 0, 0.4), true);
		alpha = max(0.0, 0.8 - ++age / 90.0);
		if (alpha <= 0) Destroy();
	}
}

class NightStand : Actor
{
	AjarDoor door;             // the door that leans on it, or null
	int leans, takes, swaps, emptyUses;     // (the tests)
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }
	override void Activate(Actor activator)
	{
		let nh = AjarNight.Get();
		if (nh) nh.UseStand(self, activator);
	}
}

class AjarNight : EventHandler
{
	const NOON = 705;          // 11.45: NOW every clock that goes THEN stands there
	static const string PLATES[] = { "LINE 4", "LINE N4", "THE DOOR", "LINE 7", "LINE 9", "LINE N2", "PORTERS", "FITTERS", "LINE 5", "LINE 2" };     // (6: MAP28's stop; 7: MAP28's works halt; 8: MAP28's last part, the station's line; 9: its third version, the theatre's)
	// Every hour a clock face is drawn for, in the order of the sprite frames A, B, ...: the night lab's fourteen
	// (tools/map_night.py HOURS, sorted), then MAP28's (tools/gfx_return_hill.py FACES_MORE: 23.45, 22.00; then
	// tools/gfx_return_depot.py FACES_MORE: 18.00, 4.00; then its FACES_LAST: 22.30, MAP28's line 2). A map's hour not in
	// it falls back on the map's own sorted list (as the lab had it).
	static const int FACES[] = { 20, 40, 270, 290, 300, 330, 360, 400, 705, 1170, 1200, 1390, 1410, 1430, 1425, 1320, 1080, 240, 1350 };

	AjarThen when;
	AjarThenHandler th;
	AjarHandler h;
	bool ready;
	Array<NightClock> clocks;
	Array<NightLine> lines;
	Array<NightFixture> fixtures;
	Array<NightStand> stands;
	Array<NightDeck> decks;
	Array<int> hours;
	int winds, toggles, shutterSounds;     // (the tests)
	int falls;                             // (the tests) decks that have come down

	static AjarNight Get() { return AjarNight(EventHandler.Find("AjarNight")); }
	static string HM(int v) { return String.Format("%d.%02d", v / 60, v % 60); }

	// --- the hook in ajar.zs (AjarHandler.TakeLeaning): a door on a stand is taken, or swapped -------------------------
	static bool FromStand(AjarHandler hh, AjarDoor d, Actor user)
	{
		let nh = Get();
		if (!nh || !nh.ready) return false;
		let s = nh.StandOf(d);
		if (!s) return false;
		nh.UseStand(s, user);
		return true;
	}

	NightStand StandOf(AjarDoor d)
	{
		for (int i = 0; i < stands.Size(); i++) if (stands[i].door == d) return stands[i];
		return null;
	}

	// --- setting up -------------------------------------------------------------------------------------------------
	Actor NowSelf(Actor a, name spr, int fr, double sc = 1)
	{
		Vector2 p = when ? when.At(a.pos.xy, AjarThen.T_NOW) : a.pos.xy;
		let d = Actor.Spawn("NightDecor", (p, a.pos.z));
		d.angle = a.angle;
		d.sprite = Actor.GetSpriteIndex(spr);
		d.frame = fr;
		d.scale = (sc, sc);
		return d;
	}

	void AddHour(int v) { for (int i = 0; i < hours.Size(); i++) if (hours[i] == v) return; hours.Push(v); }
	int Frame(int v)
	{
		for (int i = 0; i < FACES.Size(); i++) if (FACES[i] == v) return i;
		for (int i = 0; i < hours.Size(); i++) if (hours[i] == v) return i;
		return 0;
	}

	void Setup()
	{
		ready = true;
		when = AjarThen.Find();
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		let ci = ThinkerIterator.Create("NightClock");
		NightClock c;
		while (c = NightClock(ci.Next()))
		{
			clocks.Push(c);
			c.minute = c.args[0];
			c.going = c.args[4] == 0;
			double sc = c.args[2] > 0 ? c.args[2] / 100.0 : 1.0;
			c.scale = (sc, sc);
			AddHour(c.minute);
		}
		for (int i = 0; i < clocks.Size(); i++)
		{
			c = clocks[i];
			c.driver = c;
			if (c.args[1]) for (int k = 0; k < clocks.Size(); k++) if (clocks[k].tid == c.args[1]) c.driver = clocks[k];
			c.nowSelf = NowSelf(c, 'AJNO', 0, c.scale.x);
			Vector2 face = (cos(c.angle), sin(c.angle));
			c.hand = Actor.Spawn("NightDecor", c.pos + (face * 0.6, 0));
			c.hand.angle = c.angle;
			c.hand.sprite = Actor.GetSpriteIndex('AJNH');
			c.hand.scale = c.scale;
		}
		let li = ThinkerIterator.Create("NightLine");
		NightLine l;
		while (l = NightLine(li.Next()))
		{
			lines.Push(l);
			for (int k = 0; k < clocks.Size(); k++) if (clocks[k].tid == l.args[0]) l.clock = clocks[k];
			l.causeThen = th.FindCause(l.args[1]);
			l.causeNow = th.FindCause(l.args[2]);
			if (l.causeThen) l.causeThen.ownSound = true;      // heard by ShutterSound, not by then.zs's general rule
			if (l.causeNow) l.causeNow.ownSound = true;
			l.openThen = l.openNow = -1;
			l.frame = l.user_plate;
			if (l.args[2]) l.nowSelf = NowSelf(l, 'AJNQ', l.user_plate);
			else l.bInvisible = true;          // a line of THEN alone: its plate is the map's
			AddHour(l.args[3]);
			AddHour(l.args[4]);
		}
		AddHour(NOON);
		// a clock of lines of THEN alone has no NOW self (made above, in the order the lab's clocks always had theirs)
		for (int i = 0; i < clocks.Size(); i++) if (clocks[i].nowSelf && ThenAlone(clocks[i])) { clocks[i].nowSelf.Destroy(); clocks[i].nowSelf = null; }
		let fri = ThinkerIterator.Create("AjarFrame");      // each line's frame behind its mouth, at both times
		AjarFrame fr;
		while (fr = AjarFrame(fri.Next()))
		{
			for (int i = 0; i < lines.Size(); i++)
			{
				l = lines[i];
				Vector2 lp = l.pos.xy;
				if ((fr.pos.xy - lp).Length() < LINE_FRAME) l.frameThen = fr;
				else if (when && (fr.pos.xy - when.At(lp, AjarThen.T_NOW)).Length() < LINE_FRAME) l.frameNow = fr;
			}
		}
		for (int i = 1; i < hours.Size(); i++)             // in order: the sprite frames A, B, ...
			for (int k = i; k > 0 && hours[k - 1] > hours[k]; k--) { int x = hours[k]; hours[k] = hours[k - 1]; hours[k - 1] = x; }
		let fi = ThinkerIterator.Create("NightFixture");
		NightFixture f;
		while (f = NightFixture(fi.Next()))
		{
			fixtures.Push(f);
			if (f.args[1] == 1) f.sprite = Actor.GetSpriteIndex('AJNX');
			NightClock fc = null;
			for (int k = 0; k < clocks.Size(); k++) if (clocks[k].tid == f.args[0]) fc = clocks[k];
			if (!fc || !ThenAlone(fc)) f.nowSelf = NowSelf(f, f.args[1] == 1 ? 'AJNX' : 'AJNW', f.args[1] == 1 ? 2 : 1);
		}
		let si = ThinkerIterator.Create("NightStand");
		NightStand s;
		while (s = NightStand(si.Next()))
		{
			stands.Push(s);
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
				if (!d.frame && !d.carried && !d.IsShadow() && (d.pos.xy - s.pos.xy).Length() < 16) s.door = d;
		}
		let ki = ThinkerIterator.Create("NightDeck");
		NightDeck k;
		while (k = NightDeck(ki.Next()))
		{
			decks.Push(k);
			k.cause = th.FindCause(k.args[0]);
			let it = level.CreateSectorTagIterator(k.args[1]);
			int n;
			while ((n = it.Next()) >= 0) { k.secs.Push(n); k.base.Push(level.sectors[n].floorplane.ZAtPoint(level.sectors[n].centerspot)); }
		}
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info night: %d clocks, %d lines, %d fixtures, %d stands, %d decks, %d hours", clocks.Size(),
				lines.Size(), fixtures.Size(), stands.Size(), decks.Size(), hours.Size());
	}

	// True if the lines c's driver drives are all lines of THEN alone (no NOW shutter), and there is one
	bool ThenAlone(NightClock c)
	{
		int n = 0;
		for (int i = 0; i < lines.Size(); i++)
		{
			let l = lines[i];
			if (!l.clock || l.clock.driver != c.driver) continue;
			if (l.args[2]) return false;
			n++;
		}
		return n > 0;
	}

	// --- the clocks ---------------------------------------------------------------------------------------------------
	int HourThen(NightClock c) { return c.driver.minute; }
	int HourNow(NightClock c) { return c.driver.going ? NOON : c.driver.minute; }

	// the next hour after the driver's at which one of its lines changes (round the clock)
	int NextChange(NightClock d)
	{
		int best = -1, least = -1;
		for (int i = 0; i < lines.Size(); i++)
		{
			let l = lines[i];
			if (!l.clock || l.clock.driver != d) continue;
			for (int k = 3; k <= 4; k++)
			{
				int v = l.args[k];
				if (least < 0 || v < least) least = v;
				if (v > d.minute && (best < 0 || v < best)) best = v;
			}
		}
		return best >= 0 ? best : least;
	}

	// the lines of the clock d whose service differs between the hours was and next: "PORTERS opens, LINE 4 shuts"
	string Changed(NightClock d, int was, int next)
	{
		string changed = "";
		for (int i = 0; i < lines.Size(); i++)
		{
			let l = lines[i];
			if (!l.clock || l.clock.driver != d || l.InService(was) == l.InService(next)) continue;
			changed = changed .. (changed != "" ? ", " : "") .. PLATES[clamp(l.user_plate, 0, PLATES.Size() - 1)] .. (l.InService(next) ? " opens" : " shuts");
		}
		return changed;
	}

	void Work(NightFixture f, Actor who)
	{
		NightClock c = null;
		for (int i = 0; i < clocks.Size(); i++) if (clocks[i].tid == f.args[0]) c = clocks[i];
		if (!c) return;
		NightClock d = c.driver;
		string whose = d.IsMaster() ? "The master clock" : "The clock";
		if (f.args[1] == 0)
		{
			int was = d.minute, next = NextChange(d);
			if (next < 0) return;
			d.minute = next;
			winds++;
			if (h) h.Say(String.Format("%s is put on to %s.\n%s.", whose, HM(next), Changed(d, was, next)));
			f.A_StartSound("switches/normbutn", CHAN_AUTO);
			f.A_StartSound("plats/pt1_mid", CHAN_AUTO, 0, 0.6, ATTN_NORM, 1.6);
			if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info clock %d put on from %s to %s at t=%d", d.tid, HM(was), HM(next), level.maptime);
			return;
		}
		int nowWas = HourNow(c);
		d.going = !d.going;
		toggles++;
		// what changes NOW by it: every line of this clock whose NOW shutter goes up or down (Vadim, 2026-12-08: "One
		// open door, another one stops clock? Why?")
		int nowIs = HourNow(c);
		string there = Changed(d, nowWas, nowIs);
		if (there != "") there = ": " .. there .. " there";
		if (h) h.Say(d.going ? String.Format("%s goes again.\nForty years on, it stands at %s%s.", whose, HM(nowIs), there)
			: String.Format("%s stops at %s.\nForty years on, it still shows %s%s.", whose, HM(d.minute), HM(nowIs), there));
		f.A_StartSound("switches/exitbutn", CHAN_AUTO);
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info clock %d %s at %s, t=%d", d.tid, d.going ? "started" : "stopped", HM(d.minute), level.maptime);
	}

	void ShowClocks()
	{
		int sec = (level.maptime / 35) % 12;
		for (int i = 0; i < clocks.Size(); i++)
		{
			let c = clocks[i];
			let d = c.driver;
			c.sprite = Actor.GetSpriteIndex(d.going ? 'AJNG' : 'AJNS');
			c.frame = Frame(HourThen(c));
			if (c.nowSelf) c.nowSelf.frame = Frame(HourNow(c));
			if (c.hand) { c.hand.bInvisible = !d.going; c.hand.frame = sec; }
		}
		for (int i = 0; i < fixtures.Size(); i++)
		{
			let f = fixtures[i];
			if (f.args[1] != 1) continue;
			NightClock c = null;
			for (int k = 0; k < clocks.Size(); k++) if (clocks[k].tid == f.args[0]) c = clocks[k];
			f.frame = c && !c.driver.going ? 1 : 0;
		}
	}

	// Each line's two shutters follow the hours (THEN the clock's, NOW what the clock shows NOW).
	void FollowLines()
	{
		for (int i = 0; i < lines.Size(); i++)
		{
			let l = lines[i];
			if (!l.clock) continue;
			int o = l.InService(HourThen(l.clock)) ? 1 : 0;
			if (o != l.openThen)
			{
				if (l.causeThen) th.SetCause(l.causeThen, o, null);
				if (l.openThen >= 0) ShutterSound(l, o, true);
				l.openThen = o;
			}
			o = l.InService(HourNow(l.clock)) ? 1 : 0;
			if (o != l.openNow)
			{
				if (l.causeNow) th.SetCause(l.causeNow, o, null);
				if (l.openNow >= 0) ShutterSound(l, o, false);
				l.openNow = o;
			}
		}
	}

	void ShutterSound(NightLine l, int open, bool then)
	{
		Actor at = then ? Actor(l) : l.nowSelf;
		if (!at) return;
		at.A_StartSound(open ? "doors/dr1_open" : "doors/dr1_clos", CHAN_AUTO);
		shutterSounds++;
	}

	// --- the clocked door at a line's frame, its other time's shutter down ----------------------------------------------
	// The leaf hangs in the frame behind a line's mouth; at the other time that line's shutter is down, so there is no
	// room for him behind it and the walk stops at the leaf (the portal). He is told why, not more than once in LEAF_SAY
	// tics while he stands there (Vadim, 2026-12-08: he could not see NOW's clock or shutter from THEN).
	const LINE_FRAME = 64;     // a line's frame stands this near its plate (the plate over the mouth, the frame behind)
	const LEAF_NEAR = 36;      // he stands at the leaf: this near the frame's thing (8 inside its portal line)
	const LEAF_SAY = 140;
	int leafSaidAt, leafSays;  // (leafSays: the tests)
	string leafSaid;

	void LeafWords()
	{
		if (!when || !h) return;
		let mo = players[consoleplayer].mo;
		if (!mo || mo.health <= 0) return;
		for (int i = 0; i < lines.Size(); i++)
		{
			let l = lines[i];
			if (!l.clock) continue;
			for (int k = 0; k < 2; k++)
			{
				AjarFrame f = k == 0 ? l.frameThen : l.frameNow;
				if (!f || !f.door || !(f.door.IsClocked() || f.door.IsShadow())) continue;
				if ((mo.pos.xy - f.pos.xy).Length() > LEAF_NEAR || when.TimeOf(mo.pos.xy) != when.TimeOf(f.pos.xy)) continue;
				bool isThen = k == 0;
				if ((isThen ? l.openThen : l.openNow) != 1 || (isThen ? l.openNow : l.openThen) != 0) continue;
				if (leafSaidAt > 0 && level.maptime - leafSaidAt < LEAF_SAY) return;
				string plate = PLATES[clamp(l.user_plate, 0, PLATES.Size() - 1)];
				leafSaid = String.Format("Forty years %s, %s is shut:\nthe clock there stands at %s.", isThen ? "on" : "back", plate,
					HM(isThen ? HourNow(l.clock) : HourThen(l.clock)));
				h.Say(leafSaid);
				leafSaidAt = level.maptime;
				leafSays++;
				return;
			}
		}
	}

	// --- the stand ----------------------------------------------------------------------------------------------------
	void Lean(NightStand s, AjarDoor d)
	{
		d.carried = false;
		d.frame = null;
		Vector2 p = s.pos.xy;
		d.SetOrigin((p, level.PointInSector(p).floorplane.ZAtPoint(p)), false);
		d.angle = s.angle;
		d.Show();
		s.door = d;
	}

	void Take(NightStand s)
	{
		let d = s.door;
		s.door = null;
		d.carried = true;
		d.Hide();
		h.carried = d;
	}

	static string Called(AjarDoor d) { return d.IsClocked() ? "the " .. d.ClockName() .. " door" : "the " .. d.Label() .. " door"; }

	void UseStand(NightStand s, Actor user)
	{
		if (!h) return;
		if (h.carried && !s.door)
		{
			let d = h.carried;
			h.carried = null;
			Lean(s, d);
			s.leans++;
			h.PlaySet(user);
			h.Say("You lean " .. Called(d) .. " on the stand.\nThere it opens nothing.");
		}
		else if (h.carried && s.door)
		{
			let old = h.carried;
			let d = s.door;
			Take(s);
			Lean(s, old);
			s.swaps++;
			h.PlaySwap(user);
			h.Say("You leave " .. Called(old) .. " on the stand\nand take " .. Called(d) .. ".");
		}
		else if (s.door)
		{
			let d = s.door;
			Take(s);
			s.takes++;
			h.PlayTake(user);
			h.Say("You take " .. Called(d) .. " off the stand.");
		}
		else
		{
			s.emptyUses++;
			h.Say("A fitters' stand: a door can be left on it.\nIt opens nothing.");
		}
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info stand used at t=%d: holds %s, hands %s", level.maptime,
			s.door ? Called(s.door) : "nothing", h.carried ? Called(h.carried) : "empty");
	}

	void KeepStands()
	{
		for (int i = 0; i < stands.Size(); i++)
		{
			let s = stands[i];
			if (s.door && (s.door.carried || s.door.frame || (s.door.pos.xy - s.pos.xy).Length() > 1)) s.door = null;
		}
	}

	// --- the bridge ---------------------------------------------------------------------------------------------------
	const LURCH = 8;           // tics of creaking, the deck sagging LURCH_STEP a tic
	const LURCH_STEP = 0.5;
	const FALL_G = 1.0;        // then it falls as a body falls (Doom's gravity: 1 a tic, each tic)
	const FALL_MAX = 30.0;

	void MoveDecks()
	{
		for (int i = 0; i < decks.Size(); i++)
		{
			let k = decks[i];
			if (k.stage == 0 && k.cause && k.cause.setting >= 1) StartFall(k);
			if (k.stage == 1) FallStep(k);
		}
	}

	void StartFall(NightDeck k)
	{
		k.stage = 1;
		k.fallTic = 0;
		k.v = 0;
		k.dropped = 0;
		k.startedAt = level.maptime;
		k.A_StartSound("plats/pt1_strt", CHAN_AUTO, 0, 1.0, 0.5, 0.6);
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info deck %d (%s) starts to fall at t=%d", k.args[1], k.args[4] ? "NOW" : "THEN", level.maptime);
	}

	void FallStep(NightDeck k)
	{
		double rest = k.args[3] - k.args[2];
		k.fallTic++;
		double step;
		if (k.fallTic <= LURCH) step = LURCH_STEP;
		else
		{
			if (k.fallTic == LURCH + 1)
			{
				k.A_StartSound("world/barrelx", CHAN_AUTO, 0, 1.0, 0.5, 0.55);
				Splinters(k, 14);
			}
			k.v = min(k.v + FALL_G, FALL_MAX);
			step = k.v;
		}
		k.dropped += step;
		bool all = true;
		for (int n = 0; n < k.secs.Size(); n++)
		{
			Sector s = level.sectors[k.secs[n]];
			double now = s.floorplane.ZAtPoint(s.centerspot), r = rest + s.GetUDMFInt('user_rest');
			if (now <= r + 0.001) continue;
			double go = min(step, now - r);
			s.MoveFloor(go + 0.001, s.floorplane.PointToDist(s.centerspot, now - go), -1, -1, false);
			if (now - go > r + 0.001) all = false;
		}
		if (all) Land(k);
	}

	void Land(NightDeck k)
	{
		k.stage = 2;
		k.landedAt = level.maptime;
		falls++;
		double rest = k.args[3] - k.args[2];
		for (int n = 0; n < k.secs.Size(); n++)          // exactly where it comes to rest
		{
			Sector s = level.sectors[k.secs[n]];
			double want = rest + s.GetUDMFInt('user_rest'), now = s.floorplane.ZAtPoint(s.centerspot);
			if (abs(want - now) > 0.01) s.MoveFloor(abs(want - now) + 1, s.floorplane.PointToDist(s.centerspot, want), -1, want > now ? 1 : -1, false);
			string wreck = s.GetUDMFString('user_wreck');
			if (wreck != "") s.SetTexture(Sector.floor, TexMan.CheckForTexture(wreck, TexMan.Type_Any));
		}
		k.A_StartSound("plats/pt1_stop", CHAN_AUTO, 0, 1.0, 0.5, 0.5);
		k.A_StartSound("world/barrelx", CHAN_AUTO, 0, 0.8, 0.5, 0.4);
		if (!k.args[4])                                  // dust where THEN's deck lands; NOW's has lain forty years
		{
			for (int j = 0; j < 5; j++)
			{
				Vector2 p = k.pos.xy + (frandom(-80, 80), frandom(-48, 48));
				Actor.Spawn("NightDust", (p, level.PointInSector(p).floorplane.ZAtPoint(p)));
			}
		}
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info deck %d (%s) down at t=%d (%d tics)", k.args[1], k.args[4] ? "NOW" : "THEN", level.maptime, level.maptime - k.startedAt);
	}

	void Splinters(NightDeck k, int n)
	{
		for (int j = 0; j < n; j++)
		{
			Vector2 p = k.pos.xy + (frandom(-90, 90), frandom(-60, 60));
			double z = level.PointInSector(p).floorplane.ZAtPoint(p);
			let a = Actor.Spawn("NightDebris", (p, z + frandom(0, 6)));
			if (!a) continue;
			a.vel = (frandom(-2, 2), frandom(-2, 2), frandom(0, 3));
			a.frame = random(0, 3);
		}
	}

	override void WorldTick()
	{
		if (!ready)
		{
			th = AjarThenHandler.Get();
			if (!th || !th.ready) return;
			Setup();
		}
		FollowLines();
		ShowClocks();
		KeepStands();
		MoveDecks();
		LeafWords();
	}
}
