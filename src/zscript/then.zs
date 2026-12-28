// Then and now (the lab THEN: tools/map_then.py, tools/ajarthen.py; PLAN.md,
// "The then and now lab"). The tests: thentest.zs.
//
// A place built twice: NOW, and THEN forty years before, the same plan shifted
// by a fixed offset (AjarThen, thing 20180: args[0], args[1] the shift from NOW
// to THEN; it stands in NOW). "The same spot at the other time" is a point
// plus or minus the shift; a point is THEN if it lies past half the shift.
//
// The clocked door (AjarDoor colour 10; ajar.zs's Hang, Unhang, UseFrame call
// the AjarHandler functions below): a Pair whose second leaf is its shadow
// (args[3] 3, never seen leaning). Hung in frame F, its shadow hangs in F's
// twin (the frame at F's spot plus or minus the shift), and the two frames
// lead to each other both ways (the Pair's own links). Taken from either
// frame, both leaves come down and the player holds the door; so too when a
// carried door is swapped in at either frame (it hangs in that one frame).
// A frame with no twin, or whose twin holds another door, does not take it.
//
// Long causes: an AjarThenCause (20181) is a fixture THEN with 2 or 3
// settings, stepped on by USE on its lever (Thing_Activate on its tid) or set
// by shooting an AjarThenTarget (20182). A setting puts NOW in a state, at
// once, one way (nothing NOW changes a cause):
//   * the NOW sectors tagged args[1] go to their heights for the setting (UDMF
//     user_f<n> floors and user_c<n> ceilings, n the setting; user_floors and
//     user_ceils say which are given) over MOVE_TICS. One with user_hold does
//     not bring its ceiling down (nor its floor up: HeldFloor) while anything stands in it, and the cause's
//     openings wait until its closings are done (one hole at a time). One with
//     user_raised shows that flat while its floor stands over its setting 0
//     (with user_raisedlay: turned and moved by user_raisedrot, _raisedx, _raisedy, and its lines' sides showing
//     user_raisedbottom from user_raisedbx at the step, user_standbottom from user_standbx again when down: Flat)
//   * the basin tagged args[2] (water.zs) stands args[3] over its floor in
//     setting 1 and over, dry in 0, reached over MOVE_TICS
//   * things with tid HIDDEN_TID + its tid (what lies in a pit a heap covers) are
//     there only in setting 0, once its sectors are back
// A cause moves every sector with its tag, at whatever time it lies (THEN's too: MAP34's bridges THEN are
// the lever's machine, moved over MOVE_TICS in front of whoever throws it). With user_snapnow 1 on its thing
// (MAP34, 2026-12-01; off by default) NOW's sectors do not travel: they are at once where the new setting
// puts them, with a shimmer on the screen (a blend that fades in under half a second) and one sound for a
// player who is NOW in the cause's room of goes (or anywhere NOW, if it stands in none); THEN's move as before.
// A put-back (a new go, pdox.zs) is quiet. A beam's burnt holes (the causes an AjarThenEmitter names) are at once at
// every time, with the same shimmer and sound NOW; a hole to shut on somebody in it waits for him alone (Burnt). AjarThenSeized (20264): the same lever NOW, seized with rust:
// its lines (Thing_Activate on the thing's tid) show user_seized0 or user_seized1 by the cause's setting
// (the position the past left it in), and USE says "Seized with rust. It has not moved in years."
// Long causes are heard (PLAN.md, "Long causes are heard; MAP22's handles move and click", 2026-12-11; Vadim of
// MAP22's bus gate and first-aid posts: "this thing opens and closes without any sound"). Every cause's sectors, as
// MoveCause moves them, are heard from their place with Doom II's own sounds: a ceiling that starts up
// doors/dr1_open, one that starts down doors/dr1_clos, one landing shut on its floor plats/pt1_stop; a floor that
// starts plats/pt1_strt, and plats/pt1_stop when it arrives. One voice per cause, per time (its sectors are grouped
// by the time they lie at: THEN, NOW, ...), per change: the start from the sector of the group nearest the console
// player that moves (a closing over an opening over a floor), the landing once, the floors' stop once they all stand
// where the setting puts them (not twice with a landing in the same tic). Only what MoveCause itself moves: nothing at
// the level's start (Snap), nothing for what is put in place at once (user_snapnow NOW, AFTER, the tests' Snap, a
// put-back), nothing for a fire door's leaf (user_fire, user_firethen: leak.zs FireSounds hears those). A leaf held
// by someone under it (user_hold) is heard when it actually starts, once. Counted for the tests (CauseSounds,
// Heard), printed under ajar_autotest ("AJARTEST info cause sound <kind> cause <tid> <time> at t=<tic>").
// A lever that moves (the same rule, every map): a line with Thing_Activate onto a cause whose mid picture NAME has
// a twin NAME + U (MAP22's handles: tools/gfx_dayreturn.py THROWN) shows NAME while the cause stands in setting 0
// and NAME + U in any other, kept so each tic however the cause was set (Levers), and a USE there that changes the
// cause clicks (switches/normbutn) from whoever used it. A lever without a U twin is left as it is (the ANIMDEFS
// switches click and flip by themselves). Left out (the session's decision, 2026-12-11): a cause with ownSound, set by
// the script that speaks for it or whose sectors are no machine: night.zs's clock lines (its ShutterSound), MAP21's
// belt heap (AjarRumble), MAP28's Map28Bolt (its Activate; its sectors are a 3D floor's control sectors), the leak's
// regions (history changing), a beam's burnt holes (Setup, by its AjarThenEmitter).
// THEN shows it: AjarThenEmitter (20183) a beam along args[1] (setting 1) or
// args[2] (setting 2); AjarThenBelt (20184) runs its belt (sector tag args[1],
// args[2] - 128 and args[3] - 128 units a tic along x and y) in setting 1.
//
// A colour door joins places, never times (Vadim, 2026-11-26): its far side is
// built at both times (ajarthen.Times.far: line id n NOW, n + THEN_ID THEN),
// and hung in a frame it opens on the copy at that frame's time; the copy at
// the other time stays shut. Hang sets args[0] to that copy (FarAt), so all
// that asks where a hung door leads (sight, shots, monsters following) is told
// the truth; Unhang gives it back its own (ownFar, NOW's). A frame with no
// twin is a frame at its own time like any other.
//
// Company: a monster that dies THEN leaves its old corpse at the same spot NOW
// (its last death frame, pale, not solid), and the bones keep to the body: thrown
// by the blow that killed it, off a ledge, on a belt, they lie where it comes to
// rest (KeepByBodies). A monster alive THEN while no door
// joins the two times (the clocked door hung; a colour door never does) is
// shown NOW as that corpse, where it stood when the last link came down; when
// a link is made again the corpse goes. Such a stand-in fades in and out over
// AjarThenCorpse.FADE tics; one of a monster dead THEN is there at once, and
// so are the stand-ins made at the level's first tic (MAP23: the times are
// apart from the start). When a monster that has a stand-in dies THEN, the
// stand-in becomes its corpse, moved to where it died (never two for one). A
// monster raised THEN (WorldThingRevived) loses its bones for good: they stand
// in for it while the times are apart, and fade while they are joined. Each
// corpse keeps the Mass and radius of its monster (kennel.zs weighs them and
// makes a big one's a step).
//
// Music by time: the level's piece for THEN while the player is THEN (THEN_MUSIC,
// MAP21's, unless the level names its own: SetThenMusic, MAP22's map22.zs), the
// level's own (mapinfo, or nowPiece where the level starts THEN: MAP22) NOW; the lever (AjarThenMusic, 20185) turns the switching
// off and on again.
//
// The times joined: `joinedAt` is the level's tic at which some door first
// joined the two times (Linked: the clocked door hung), -1 until then. MAP22's
// turn (map22.zs; AjarAmbush cause 64, ajar.zs: JoinedDue).
//
// Three times (the three times lab BEFORE: tools/map_before.py, beforetest.zs;
// PLAN.md, "The three times lab"). With args[2] 3 the AjarThen thing names a
// third time, BEFORE, ten years before THEN, at twice the shift (TimeOf: NOW 0,
// THEN 1, BEFORE 2). A frame or far side BEFORE has the line id of NOW's + 2 x
// THEN_ID, and a colour door hung BEFORE opens on its far side BEFORE. The
// ten-year door (AjarDoor colour 11) is a second clocked door: it joins a
// frame THEN to the same frame BEFORE as the clocked door joins NOW and THEN,
// and neither hangs at a time its clock does not reach (ClockReaches). Both
// hung, NOW, THEN and BEFORE are a chain. A cause BEFORE moves every sector
// with its tag, which is THEN's and NOW's (and BEFORE's own, to show it).
// Company: a monster alive at an earlier time shows at each later time as its
// old corpse while no chain of hung clocked doors joins the two (Joined); one
// killed BEFORE leaves a corpse THEN and NOW. BEFORE has its own music
// (BEFORE_MUSIC). With two times all of this is as before. MAP27's The Chasm (a place of Doom's own, on
// our clock: map27.zs) has no company of this handler's: a tenant alive on the eve is alive AFTER as its own twin
// there (Map27.NoCompany); one that dies on the eve has its old corpse AFTER made by Map27 (with OldCorpse).
//
// A door left hanging (the old door lab, the same map; PLAN.md, "The old door lab"). With args[3] 1 the AjarThen
// thing switches on the rule (ajarthen.Times(old=True)); every other map is as before. A colour door (RED .. PINK)
// hung in frame F at time t has, at each later time u (nearer NOW) at which a frame stands at F's spot (FrameAt), an
// old door hanging in that frame: an AjarDoor with args[1] OLD, made by Hang (OldHang) the moment the door goes in,
// also at the first tic for a door that hangs from the start, and unmade by Unhang when the door comes down at t
// (OldUnhang). It is a hung door to everything that asks (it is the frame's door, args[0] its far side at u: sight,
// shots, monsters, water, belts), opens on the door's far side at u, and is rusted to its frame: USE at it says so
// (UseFrame), and a thief leaves it (Stuck). A colour door does not go into a frame while a frame at
// its spot at a later time holds any door but those that go with the one swapped out (OldRefuses); the clocked
// doors leave none, and their own refusals cover an old door in their twin. Its look (AjarDoor.Show): ten years old
// THEN (dulled, AJO1..6), forty or fifty NOW (flaking, rust from the hinges, AJQ1..6; tools/gfx_olddoor.py), and
// the surround of the far side it opens onto ages with it (AgeFar).
// ... and AFTER (PLAN.md, "MAP25: the machine is the way AFTER, in one step", 2026-12-03; Vadim: "Door should be
// there 80 years old, it makes sense"): on a map with AFTER and the rule on, a colour door hanging NOW, THEN or
// BEFORE in a frame whose spot has a frame AFTER has an old self in it AFTER too, forty years old if it hangs NOW,
// eighty THEN, ninety BEFORE, SHUT (oldShut): it opens onto nothing, even where the door's far side exists AFTER, so
// nobody walks, sees or shoots through it and no monster uses it (its frame's line is the blocking wall Link makes
// of a frame with no target), and it is drawn on that line (its mid texture: AJDQn forty years, AJDEn eighty or
// ninety; the sprite hidden, as a shut Pair leaf is shown). It is rusted to its frame as any old door; USE at it
// says how long, once in OLD_QUIET tics (OldShutWords). While a door hangs in a frame AFTER, a colour door does not
// go into a frame at its spot THEN or NOW (OldBlocker). Not in a machine's far end (MachineFarEnd) nor a frame for
// the clocked door only (args[4] 6). In the after lab (tools/map_after.py, old doors on) the same.
// A long cause may follow a frame instead of a lever (AjarThenFrameCause, 20208): its setting is what hangs in that
// frame at its time.
//
// After (the after lab AFTER: tools/map_after.py, aftertest.zs; PLAN.md, "The after lab"). With args[4] 1 the
// AjarThen thing names a time LATER than NOW, AFTER (T_AFTER, 3), at NOW minus the shift: a point more than half
// the shift before NOW is AFTER (TimeOf; At and FrameAt put it at -1 x the shift, Shift). A frame or far side
// AFTER has the line id of NOW's + 3 x THEN_ID, and a colour door hung AFTER opens on its far side AFTER (FarAt,
// FarCopy, as BEFORE's). The clocked doors do not reach AFTER (ClockReaches). AFTER has no company: a monster
// AFTER leaves no corpse at another time and has no stand-in (Company, WorldThingDied, WorldThingRevived), and no
// colour door hung AFTER leaves an old door (OldHang). A cause's sectors AFTER (a fire door's tag: the cover of
// MAP25's brass frame AFTER) are put at their setting at once (SetCause). The music AFTER is the level's piece for
// AFTER where it names one (AfterMusic: MAP25's is Doom II's own MAP25 track, AFTER_MUSIC; PLAN.md, "MAP25: AFTER's
// music, the wind and the machine's hum"), else NOW's (the after lab). Under the open sky AFTER the wind blows
// (after.zs, AjarSkyWind: made in Setup where some sector AFTER has a sky ceiling). The automap
// draws AFTER alone as any other time. Without args[4] 1 nothing here is AFTER and every map is as before.
//
// A side copy (the quarter lab QUARTER: tools/map_quarter.py, quarter.zs; PLAN.md, "The quarter lab"). With args[2] 4
// the AjarThen thing names a fifth time, SIDE (T_SIDE, 4): THEN 36 hours on (the 15th at 11.45, THEN being the 13th at 23.45; until 2026-12-20 this said "two days"), at twice
// the shift (where BEFORE would lie: a map has one or the other). Its frames and far sides have the line ids of NOW's
// + 2 x THEN_ID (IdStep). A colour door hung SIDE opens on its far side SIDE. The clocked door reaches SIDE only in
// two frames: a machine's frame SIDE (CLOCK_MACHINE, as THEN's: its other leaf AFTER) and the rig's (CLOCK_RIG): hung
// there, its other leaf hangs in the frame at the same spot THEN (RIG_BARE: "the check frame is not wired yet", it takes no
// door, but the leaf in it comes down as any). SIDE has no company and no old doors (as AFTER). Without args[2] 4
// nothing is SIDE and every map is as before.
//
// One time on the automap (PLAN.md, "One time on the automap", 2026-11-30): the copies lie side by side on the
// map and would give the trick away, so the automap draws only the time the player stands in. At its first tic the
// handler gives each line its time (TimeOf its two ends) and each sector its time (TimeOf the ends of all its
// lines); whenever the time of players[consoleplayer].mo differs from the time shown (and at the first tic, and the
// first after a saved game is loaded), the lines of every other time get ML_DONTDRAW and those of the player's time
// lose it, and the sectors of every other time get SECMF_HIDDEN (the textured automap, am_textured) and those of
// the player's lose it. Left alone, always: a line or sector already hidden at the first tic (a map's own hidden
// lines stay hidden), and one whose ends lie at different times (counted: lineCross, secCross). ML_MAPPED is never
// touched, so what the player has seen of a copy is on the map again when they come back to it. A map marker
// (MapMarker, args[0] 0) standing at another time is made dormant meanwhile (none of the maps has one). Any level with
// an AjarThen thing has it; nothing in the generators. Engine facts (GZDoom 4.12, am_map.cpp): the automap reads
// the flags each frame, so a change shows at once with the map open; am_cheat 1..3 (iddt) draws ML_DONTDRAW lines
// anyway; keys are drawn wherever they are only with am_showkeys_always (off by default) or on a skill with
// EasyKey (none of Ajar's), and then every key with MF_SPECIAL: so (PLAN.md, "Keys on the automap by time",
// 2026-12-03) a key lying at a time not shown has its pick-up flag off meanwhile (KeysByTime, KeyByTime), and gets
// it back when its time is shown, if its other owners want it too (KeyWanted: ShowHidden's long cause, the leak's
// region). Safe: the time shown is the player's, so a key at another time cannot be touched.

class AjarThen : Actor
{
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	const THEN_ID = 20;        // a THEN copy's line id: NOW's + THEN_ID (frames and far sides; ajarthen.THEN_ID); BEFORE's + 2 x THEN_ID
	const T_NOW = 0;          // the times (T_: a ZScript name is not told from Now by its case)
	const T_THEN = 1;
	const T_BEFORE = 2;       // the third time (the three times lab): ten years before THEN, at twice the shift
	const T_AFTER = 3;        // a time later than NOW (the after lab): at NOW minus the shift (args[4] 1)
	const T_SIDE = 4;         // a side copy, THEN 36 hours on (the quarter lab): at twice the shift (args[2] 4)

	clearscope Vector2 Off() { return (args[0], args[1]); }
	// a door left hanging is an old door at every later time (args[3] 1: ajarthen.Times(old=True))
	bool OldDoors() { return args[3] == 1; }
	// 2, or 3 with args[2] 3 (ajarthen.Times(before=True))
	clearscope int Times() { return args[2] == 3 ? 3 : 2; }
	// a side copy, SIDE, THEN 36 hours on, at twice the shift (args[2] 4: ajarthen.Times(side=True))
	clearscope bool HasSide() { return args[2] == 4; }
	// a time later than NOW, AFTER, at NOW minus the shift (args[4] 1: ajarthen.Times(after=True); 2 the same, and the
	// old selves AFTER stand open: AfterOpen)
	clearscope bool HasAfter() { return args[4] == 1 || args[4] == 2; }
	// an old self AFTER stands open onto its door's far side AFTER (args[4] 2: ajarthen.Times(after_open=True); the
	// four-times lab ROUND), as the old selves THEN and NOW do; shut where none was built AFTER
	bool AfterOpen() { return args[4] == 2; }
	// does the map have time t? (NOW, THEN, BEFORE with three, AFTER with args[4] 1)
	bool Has(int t) { return (t >= T_NOW && t < Times()) || (t == T_AFTER && HasAfter()) || (t == T_SIDE && HasSide()); }
	// where time t lies, in shifts from NOW (AFTER -1)
	static int Shift(int t) { return t == T_AFTER ? -1 : t == T_SIDE ? 2 : t; }
	// a copy's ids: NOW's + IdStep x THEN_ID (SIDE: as BEFORE's)
	static int IdStep(int t) { return t == T_SIDE ? 2 : t; }
	// which time p is at: NOW 0, THEN 1 (past half the shift), BEFORE 2 (past one and a half, three times only),
	// AFTER 3 (more than half the shift before NOW, with args[4] 1)
	clearscope int TimeOf(Vector2 p)     // (clearscope: the status bar's time label reads it, timelabel.zs)
	{
		Vector2 o = Off();
		double l2 = o dot o;
		if (l2 <= 0) return T_NOW;
		double t = ((p - pos.xy) dot o) / l2;
		if (t < -0.5 && HasAfter()) return T_AFTER;
		if (t > 1.5 && HasSide()) return T_SIDE;
		return Times() == 3 && t > 1.5 ? T_BEFORE : t > 0.5 ? T_THEN : T_NOW;
	}
	bool InThen(Vector2 p) { return TimeOf(p) == T_THEN; }
	// the same spot at time t
	Vector2 At(Vector2 p, int t) { return p + Off() * (Shift(t) - Shift(TimeOf(p))); }
	// the same spot at the other time (NOW and THEN)
	Vector2 Other(Vector2 p) { return InThen(p) ? p - Off() : p + Off(); }
	// the same spot NOW
	Vector2 Now(Vector2 p) { return At(p, T_NOW); }

	static AjarThen Find() { return AjarThen(ThinkerIterator.Create("AjarThen").Next()); }
}

class AjarThenCause : Actor
{
	int setting;
	int changedAt;
	bool arrived;              // its sectors and basin stand where the setting puts them
	int timesSet;              // changes made to it (MAP21: its first change is said on the screen)
	int reached;               // the settings a change has set it to, a bit each (AjarAmbush cause 63)
	bool held;                 // its own script keeps its sectors where they are this tic (map22.zs: the fire stair over a body)
	int user_snapnow;          // 1: NOW's sectors are at once in a new setting, with a shimmer (the header)
	bool ownSound;             // heard by its own script: the general rule keeps silent (set by the script that owns it:
	                           // night.zs's lines, map21.zs's AjarRumble, Map28Bolt, the leak's regions, a beam's emitter)
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	virtual int Settings() { return clamp(args[0], 2, 4); }      // (4: MAP21's beam, off and three walls)
	override void Activate(Actor activator)
	{
		let th = AjarThenHandler.Get();
		if (th) th.SetCause(self, (setting + 1) % Settings(), activator);
	}
}

// Where a long cause is heard from (AjarThenHandler.Heard): one for each cause and time, moved to the sector that
// sounds.
class AjarThenSound : Actor
{
	Default { +NOBLOCKMAP +NOGRAVITY +NOINTERACTION +INVISIBLE +DONTSPLASH +NOTONAUTOMAP Radius 1; Height 2; }
	States { Spawn: TNT1 A -1; Stop; }
}

// A long cause that follows a frame (thing 20208; the old door lab, PLAN.md "The old door lab", 7 and 8): its
// setting is not a lever's but what hangs in frame args[0] at that frame's time, kept so each tic (FollowFrames):
// 0 while it is empty, 1 while a colour door (an old one too) hangs in it. With args[4] a cause's tid * 16 + a
// colour (the belt's heap): 0 while that cause stands in its setting 0; else 1 while the frame is empty, 2 while the
// door of that colour (or an old self of it) hangs there, and 0 with any other door in it (what went through went
// where nothing was built for it). Otherwise as AjarThenCause: args[1] the sectors it moves, args[2] a basin and
// args[3] its depth. It has no lever.
class AjarThenFrameCause : AjarThenCause
{
	AjarFrame f;
	override int Settings() { return args[4] ? 3 : 2; }
	override void Activate(Actor activator) {}
	int Want()
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!f && h) f = h.FindFrame(args[0]);
		AjarDoor d = f ? f.door : null;
		bool colour = d && (AjarHandler.Placed(d) || d.IsOld());
		if (!args[4]) return colour ? 1 : 0;
		let th = AjarThenHandler.Get();
		let gate = th ? th.FindCause(args[4] / 16) : null;
		if (!gate || gate.setting == 0) return 0;
		if (!d) return 1;
		return colour && d.Colour() == args[4] % 16 ? 2 : 0;
	}
}

// Shot by the player (from either time, through a hung door too): sets its
// cause to args[1] - 1, or steps it on (args[1] 0). One shot is one hit: hits
// closer together than QUIET tics (a shotgun's pellets, a chaingun held down)
// count once.
class AjarThenTarget : Actor
{
	const QUIET = 35;
	int lastHit;
	AjarThenCause cause;
	Default
	{
		Radius 10;
		Height 20;
		Health 1000000;
		Mass 1000000;
		+SHOOTABLE +NOBLOOD +NOGRAVITY +DONTTHRUST +NEVERTARGET
	}
	States
	{
	Spawn:
		AJTG A -1;
		Stop;
	Lit:
		AJTG B -1 Bright;
		Stop;
	}
	override void BeginPlay() { Super.BeginPlay(); lastHit = -1000; }
	override int DamageMobj(Actor inflictor, Actor source, int damage, Name mod, int flags, double angle)
	{
		if (!source || !source.player) return 0;
		bool quiet = level.maptime - lastHit < QUIET;
		lastHit = level.maptime;
		if (quiet) return 0;
		let th = AjarThenHandler.Get();
		if (!th || !cause) return 0;
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info target of cause %d hit at t=%d", cause.tid, level.maptime);
		A_StartSound("switches/normbutn", CHAN_AUTO);
		th.SetCause(cause, args[1] ? args[1] - 1 : (cause.setting + 1) % cause.Settings(), source);
		return 0;
	}
	void Light(bool on) { if (on) SetStateLabel("Lit"); else SetStateLabel("Spawn"); }
}

class AjarThenEmitter : Actor
{
	Array<Actor> dots;
	Default { +NOBLOCKMAP +NOGRAVITY }
	States { Spawn: AJEM A -1; Stop; }

	void ShowBeam(int s)
	{
		for (int i = 0; i < dots.Size(); i++) if (dots[i]) dots[i].Destroy();
		dots.Clear();
		if (s < 1 || s > 3) return;
		angle = args[s];
		FLineTraceData d;
		LineTrace(angle, 4096, 0, TRF_THRUACTORS, 40, 0, 0, d);
		Vector2 dir = (cos(angle), sin(angle));
		for (double r = 20; r < d.Distance - 6; r += 12)
			dots.Push(Spawn("AjarThenDot", pos + (dir * r, 40)));
		let spot = Spawn("AjarThenSpot", pos + (dir * (d.Distance - 3), 40));     // where it strikes the wall
		dots.Push(spot);
	}
}

class AjarThenDot : Actor
{
	Default { +NOBLOCKMAP +NOGRAVITY +NOINTERACTION RenderStyle "Add"; Alpha 0.9; }
	States { Spawn: PLSS A -1 Bright; Stop; }
}

class AjarThenSpot : AjarThenDot
{
	Default { Scale 1.4; }
	States { Spawn: PLSE A 4 Bright; PLSE B 4 Bright; Loop; }
}

class AjarThenBelt : Actor
{
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }
	// Scroll_Floor as an action special (tag, x * 32, y * 32, 2: the texture and what stands on it); 0, 0 stops it
	void Run(bool on)
	{
		int dx = args[2] - 128, dy = args[3] - 128;
		level.ExecuteSpecial(223, null, null, false, args[1], on ? dx * 32 : 0, on ? dy * 32 : 0, 2);
	}
}

class AjarThenMusic : Actor
{
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }
	override void Activate(Actor activator)
	{
		let th = AjarThenHandler.Get();
		if (!th) return;
		th.musicOff = !th.musicOff;
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) h.Say(th.musicOff ? "The music no longer follows the time." : "The music follows the time again.");
	}
}

// A door then that is locked for the night (MAP21's room doors, then: Thing_Activate on its tid from the
// door's face). Says so. args[0], where given, is a lock (src/lockdefs.txt) whose keys the level does not have: the
// door then says by the engine's own check what a door with that lock says to who has none of them, with its sound
// (the shelter's brass door on the 14th by day in MAP29 and MAP30: MAP22's lock 47, keys 3 and 4).
class AjarThenLocked : Actor
{
	int tried;                 // (the tests) how often the lock's words were said
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }
	override void Activate(Actor activator)
	{
		if (args[0])
		{
			if (activator && !activator.CheckKeys(args[0], false)) tried++;
			return;
		}
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) h.Say("Locked for the night.");
		A_StartSound("*usefail", CHAN_AUTO);
	}
}

// A cause's lever NOW, seized with rust (thing 20264, MAP34; ajarthen.Times.seized): args[0] the cause's tid.
// Its lines are those with Thing_Activate on its tid: each shows its user_seized0 or user_seized1 as the
// cause stands in setting 0 or another (the lever where the past left it), and USE at one says why it does
// not move.
class AjarThenSeized : Actor
{
	int shown;                 // the setting drawn (-1: not yet)
	int uses;                  // (the tests) how often it was tried
	AjarThenCause cause;
	Array<int> lineIdx;
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	override void BeginPlay() { Super.BeginPlay(); shown = -1; }

	override void Activate(Actor activator)
	{
		uses++;
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) h.Say("Seized with rust. It has not moved in years.");
		if (activator) activator.A_StartSound("*usefail", CHAN_AUTO);
	}

	override void Tick()
	{
		Super.Tick();
		if (!tid) return;
		if (shown < 0 && !lineIdx.Size())
			for (int i = 0; i < level.lines.Size(); i++)
				if (level.lines[i].special == 130 && level.lines[i].args[0] == tid) lineIdx.Push(i);
		if (!cause)
		{
			let th = AjarThenHandler.Get();
			if (th) cause = th.FindCause(args[0]);
			if (!cause) return;
		}
		int s = cause.setting ? 1 : 0;
		if (s == shown) return;
		shown = s;
		for (int i = 0; i < lineIdx.Size(); i++)
		{
			Line l = level.lines[lineIdx[i]];
			string tex = l.GetUDMFString(s ? 'user_seized1' : 'user_seized0');
			if (tex != "" && l.sidedef[0]) l.sidedef[0].SetTexture(Side.mid, TexMan.CheckForTexture(tex, TexMan.Type_Any));
		}
	}
}

// A monster dead forty years: its own last death frame, pale, not solid.
// A stand-in (of != null) fades in over FADE tics when the times come apart and
// out over FADE when they are joined, then is gone; one of a monster dead THEN
// is there at once. Whatever counts or weighs bones (kennel.zs) counts one from
// its spawning to its destruction, fading or not.
class AjarThenCorpse : Actor
{
	const FADE = 35;
	Actor of;                  // the monster it stands for while that one is alive THEN (null: it died THEN)
	Actor who;                 // the monster it is the bones of, alive or dead
	int at;                    // the time it lies at (AjarThen.T_NOW; THEN for a monster BEFORE)
	int weight;                // that monster's Mass
	double bodyRadius;         // ... and radius
	Vector2 bodyAt;            // where its dead body was when the bones were last laid by it (KeepByBodies)
	int fading;                // 1 fading in, -1 fading out, 0 neither
	Default { +NOBLOCKMAP +NOGRAVITY +NOINTERACTION +DONTSPLASH }
	States
	{
	Spawn:
		TNT1 A 0;
	Keep:
		#### # -1;
		Stop;
	}
	bool Leaving() { return fading < 0; }
	void FadeIn()
	{
		if (fading == 0) alpha = 0;
		fading = 1;
		A_SetRenderStyle(alpha, STYLE_Translucent);
	}
	void FadeOut()
	{
		fading = -1;
		A_SetRenderStyle(alpha, STYLE_Translucent);
	}
	override void Tick()
	{
		Super.Tick();
		if (fading > 0)
		{
			alpha = min(1., alpha + 1. / FADE);
			if (alpha >= 1) { fading = 0; A_SetRenderStyle(1, STYLE_Normal); }
		}
		else if (fading < 0)
		{
			alpha -= 1. / FADE;
			if (alpha <= 0.001)
			{
				let th = AjarThenHandler.Get();
				if (th) th.Forget(self);
				Destroy();
			}
		}
	}
}

class AjarThenHandler : EventHandler
{
	const MOVE_TICS = 64;      // a long cause changes NOW over this long (a power of two: whole heights move in exact steps, and what rides them stays exactly on them)
	const HIDDEN_TID = 1000;       // tid HIDDEN + a cause's tid: there only in its setting 0 (ajarthen.HIDDEN)
	const THEN_MUSIC = "AJM_AFTR";
	const BEFORE_MUSIC = "AJM_EMY3";       // BEFORE's piece (the three times lab): the waltz on a music box, which no level plays
	const AFTER_MUSIC = "D_ADRIAN";        // AFTER's piece on MAP25 (AfterMusic): Doom II's own MAP25 track, "Adrian's Asleep", from the IWAD

	AjarThen when;
	AjarHandler h;
	AjarWaterHandler wh;
	bool ready;
	Array<AjarThenCause> causes;
	// the NOW sectors of every cause
	Array<int> secIdx;
	Array<AjarThenCause> secCause;
	Array<double> secFSpeed, secCSpeed;
	Array<double> bx1, by1, bx2, by2;
	Array<string> secFlat;          // its own floor flat (shown at its setting-0 height)
	Array<AjarThenEmitter> emitters;
	Array<AjarThenBelt> belts;
	Array<AjarThenTarget> targets;
	Array<Actor> hiddenItems;
	Array<AjarThenCause> hiddenOf;
	// company
	bool wasLinked;            // NOW and THEN joined at the last change
	bool wasLinkedBefore;      // THEN and BEFORE joined (three times)
	Array<AjarThenCorpse> corpses;
	// music
	bool musicOff;
	int musicThen;
	string nowMusic;
	string nowPiece;           // the level's piece for NOW, named before the first tic ("": the mapinfo's; MAP22 starts THEN, so its mapinfo names THEN's)
	string thenPiece;          // the level's piece for THEN ("": THEN_MUSIC)
	string sidePiece;          // the level's piece for SIDE ("": THEN's, as before; MAP28: NOW's, SetSideMusic)
	int musicChanges;          // (the tests)
	string musicPlaying;       // (the tests) the piece Music() last put on
	int joinedAt;              // the tic the two times were first joined; -1: not yet
	bool atStart;              // the first tic's company: stand-ins made then are there at once
	// one time on the automap
	Array<int> lineTime;       // each line's time (level.lines' order); -1: left alone (hidden at the start, or across times)
	Array<int> secTime;        // each sector's time, as lines; -1: left alone (SECMF_HIDDEN at the start, or across times)
	int mapShown;              // the time the automap draws; -1: to be set at the next tic
	int lineCross, secCross;   // lines and sectors whose ends lie at different times (left alone)
	int lineKept, secKept;     // ... hidden at the start (left alone)
	int mapTurns;              // times the automap has been turned to another time (the tests)
	Array<Actor> markersOff;   // map markers (MapMarker, args[0] 0) made dormant here: they stand at a time not shown
	Array<Actor> keysOff;      // lying keys whose pick-up flag (bSpecial) is off here: they lie at a time not shown

	static AjarThenHandler Get() { return AjarThenHandler(EventHandler.Find("AjarThenHandler")); }

	AjarThenCause FindCause(int tid)
	{
		for (int i = 0; i < causes.Size(); i++) if (causes[i].tid == tid) return causes[i];
		return null;
	}

	void Setup()
	{
		ready = true;
		when = AjarThen.Find();
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		wh = AjarWaterHandler.Get();
		nowMusic = nowPiece != "" ? nowPiece : level.Music;
		musicThen = -1;
		joinedAt = -1;
		wasLinked = true;          // as if a link had just come down: whatever lives THEN at the start shows NOW
		wasLinkedBefore = when && when.Times() == 3;       // (and BEFORE THEN and NOW)
		atStart = true;            // ... and is there at once, not fading in (MAP23: bones from the first tic)
		let ci = ThinkerIterator.Create("AjarThenCause");
		AjarThenCause c;
		while (c = AjarThenCause(ci.Next()))
		{
			causes.Push(c);
			c.setting = clamp(c.args[4], 0, c.Settings() - 1);
			if (c is "AjarThenFrameCause") c.setting = AjarThenFrameCause(c).Want();     // what hangs in its frame from the start
			if (c.args[1])
			{
				let si = level.CreateSectorTagIterator(c.args[1]);
				int s;
				while ((s = si.Next()) >= 0)
				{
					Sector sec = level.sectors[s];
					secIdx.Push(s); secCause.Push(c); secFSpeed.Push(1); secCSpeed.Push(1);
					secFlat.Push(TexMan.GetName(sec.GetTexture(Sector.floor)));
					double x1 = 1e9, y1 = 1e9, x2 = -1e9, y2 = -1e9;
					for (int k = 0; k < sec.lines.Size(); k++)
					{
						Line l = sec.lines[k];
						x1 = min(x1, min(l.v1.p.x, l.v2.p.x)); y1 = min(y1, min(l.v1.p.y, l.v2.p.y));
						x2 = max(x2, max(l.v1.p.x, l.v2.p.x)); y2 = max(y2, max(l.v1.p.y, l.v2.p.y));
					}
					bx1.Push(x1); by1.Push(y1); bx2.Push(x2); by2.Push(y2);
				}
			}
			if (c.args[2] && wh)
			{
				let b = wh.BasinOfTag(c.args[2]);
				if (b) b.held = true;      // its level is the cause's, never a flow's
			}
			let ai = level.CreateActorIterator(HIDDEN_TID + c.tid);
			Actor a;
			while (a = ai.Next()) { hiddenItems.Push(a); hiddenOf.Push(c); }
		}
		let ti = ThinkerIterator.Create("AjarThenTarget");
		AjarThenTarget tg;
		while (tg = AjarThenTarget(ti.Next())) { tg.cause = FindCause(tg.args[0]); targets.Push(tg); }
		let ei = ThinkerIterator.Create("AjarThenEmitter");
		AjarThenEmitter em;
		while (em = AjarThenEmitter(ei.Next()))
		{
			emitters.Push(em);
			let bc = FindCause(em.args[0]);
			if (bc) bc.ownSound = true;        // a beam's burnt holes are no doors: not heard (2026-12-11)
		}
		let bi = ThinkerIterator.Create("AjarThenBelt");
		AjarThenBelt bt;
		while (bt = AjarThenBelt(bi.Next())) belts.Push(bt);
		for (int i = 0; i < causes.Size(); i++) { Snap(causes[i]); ShowThen(causes[i]); }
		HearSetup();
		mapShown = -1;
		if (when) MapTimes();
		if (when && when.HasAfter()) AjarSkyWind.Make(when);       // (after.zs: none where no sector AFTER has a sky ceiling)
	}

	// --- one time on the automap -------------------------------------------------------------------
	// Each line's and sector's time, once, at the first tic (before anything is flipped: what is hidden now was hidden
	// by the map and stays so).
	void MapTimes()
	{
		lineTime.Clear();
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			int t = when.TimeOf(l.v1.p);
			if (l.flags & Line.ML_DONTDRAW) { t = -1; lineKept++; }
			else if (when.TimeOf(l.v2.p) != t) { t = -1; lineCross++; }
			lineTime.Push(t);
		}
		secTime.Clear();
		for (int i = 0; i < level.sectors.Size(); i++)
		{
			Sector s = level.sectors[i];
			int t = SectorTime(when, s);
			if (s.MoreFlags & Sector.SECMF_HIDDEN) { t = -1; secKept++; }
			else if (t < 0) secCross++;
			secTime.Push(t);
		}
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info automap by time: %d lines (%d hidden by the map, %d across times), %d sectors (%d hidden, %d across times)",
				lineTime.Size(), lineKept, lineCross, secTime.Size(), secKept, secCross);
	}

	// the time of all the ends of s's lines; -1 if they lie at different times (or s has none)
	static int SectorTime(AjarThen w, Sector s)
	{
		int t = -1;
		for (int k = 0; k < s.lines.Size(); k++)
		{
			Line l = s.lines[k];
			int a = w.TimeOf(l.v1.p), b = w.TimeOf(l.v2.p);
			if (a != b || (t >= 0 && a != t)) return -1;
			t = a;
		}
		return t;
	}

	// The automap draws time t only.
	void ShowTime(int t)
	{
		for (int i = 0; i < lineTime.Size() && i < level.lines.Size(); i++)
		{
			if (lineTime[i] < 0) continue;
			if (lineTime[i] == t) level.lines[i].flags &= ~Line.ML_DONTDRAW;
			else level.lines[i].flags |= Line.ML_DONTDRAW;
		}
		for (int i = 0; i < secTime.Size() && i < level.sectors.Size(); i++)
		{
			if (secTime[i] < 0) continue;
			if (secTime[i] == t) level.sectors[i].MoreFlags &= ~Sector.SECMF_HIDDEN;
			else level.sectors[i].MoreFlags |= Sector.SECMF_HIDDEN;
		}
		// a map marker (drawn on the automap wherever it stands, its sector seen or not) at another time is made
		// dormant, and woken again when its time is shown; one the level made dormant itself is left so. One that
		// marks other things (args[0], a tid) is left alone.
		for (int i = markersOff.Size() - 1; i >= 0; i--)
		{
			let mk = markersOff[i];
			if (mk && when.TimeOf(mk.pos.xy) != t) continue;
			if (mk) mk.bDormant = false;
			markersOff.Delete(i);
		}
		let mi = ThinkerIterator.Create("MapMarker", Thinker.STAT_MAPMARKER);
		Actor mk;
		while (mk = Actor(mi.Next()))
			if (!mk.args[0] && !mk.bDormant && when.TimeOf(mk.pos.xy) != t) { mk.bDormant = true; markersOff.Push(mk); }
		mapShown = t;
		mapTurns++;
	}

	transient bool mapLive;    // false at the first tic after a saved game is loaded
	void FollowMap(Actor mo)
	{
		// a saved game loaded: set again (the flags are saved with the level, so this only makes sure)
		if (!mapLive) { mapLive = true; mapShown = -1; }
		int t = when.TimeOf(mo.pos.xy);
		if (t != mapShown) ShowTime(t);
		KeysByTime();
	}

	// Keys on the automap by time (PLAN.md, "Keys on the automap by time", 2026-12-03). With am_showkeys_always the
	// engine draws every Key with MF_SPECIAL wherever it lies (am_map.cpp, drawKeys), so a lying key (no owner) at
	// a time not shown has bSpecial off meanwhile, and is remembered (keysOff); when its time is shown it gets back
	// what its other owners want (KeyWanted). A key at the time shown that is not in keysOff is left to them. Each
	// tic after ShowHidden (WorldTick), and from the leak's ShowItem (its flips come later in the tic): whoever sets
	// a key's flag on at a time not shown has it off again before the automap is drawn. The time shown is the
	// player's, so a key at another time cannot be touched; one right behind a hung clocked door is special from
	// the first tic after the crossing, and taken as the player walks on onto it.
	void KeyByTime(Actor k)
	{
		let inv = Inventory(k);
		if (!when || mapShown < 0 || !inv || !(k is "Key") || inv.Owner || k.bDestroyed) return;
		int i = keysOff.Find(k);
		bool held = i < keysOff.Size();
		if (when.TimeOf(k.pos.xy) != mapShown)
		{
			if (!k.bSpecial) return;
			k.bSpecial = false;
			if (!held) keysOff.Push(k);
		}
		else if (held)
		{
			k.bSpecial = KeyWanted(k);
			keysOff.Delete(i);
		}
	}

	// What a key's other owners want of its pick-up flag: a thing hidden by a long cause is there only in its setting
	// 0, once arrived (ShowHidden); one of the leak's items only while its region is taken (AjarLeakHandler.ItemWanted).
	bool KeyWanted(Actor k)
	{
		if (Map27.IsAway(k)) return false;       // (MAP27: the still house AFTER)
		int i = hiddenItems.Find(k);
		if (i < hiddenItems.Size() && !(hiddenOf[i].setting == 0 && hiddenOf[i].arrived)) return false;
		let lk = AjarLeakHandler.Get();
		return !lk || lk.ItemWanted(k);
	}

	void KeysByTime()
	{
		for (int i = keysOff.Size() - 1; i >= 0; i--)
		{
			let k = Inventory(keysOff[i]);
			if (!k || k.bDestroyed || k.Owner) keysOff.Delete(i);      // gone (destroyed by a script), or given
		}
		let it = ThinkerIterator.Create("Key", Thinker.STAT_DEFAULT);
		Actor k;
		while (k = Actor(it.Next())) KeyByTime(k);
	}

	// (the tests) key k lies to be picked up at its own time: it has the flag, or only the automap's rule holds it off
	bool KeyLies(Actor k)
	{
		let inv = Inventory(k);
		if (!inv || inv.bDestroyed || inv.Owner) return false;
		return k.bSpecial || (keysOff.Find(k) < keysOff.Size() && KeyWanted(k));
	}

	// (the tests) the lying keys at time t: all, and those with the pick-up flag
	int, int KeysAt(int t)
	{
		int n = 0, sp = 0;
		let it = ThinkerIterator.Create("Key");
		Inventory k;
		while (k = Inventory(it.Next()))
		{
			if (k.Owner || when.TimeOf(k.pos.xy) != t) continue;
			n++;
			if (k.bSpecial) sp++;
		}
		return n, sp;
	}

	// --- a sector's heights by setting ------------------------------------------------------------
	static int UserF(Sector s, int n) { return n == 0 ? s.GetUDMFInt('user_f0') : n == 1 ? s.GetUDMFInt('user_f1') : n == 2 ? s.GetUDMFInt('user_f2') : s.GetUDMFInt('user_f3'); }
	static int UserC(Sector s, int n) { return n == 0 ? s.GetUDMFInt('user_c0') : n == 1 ? s.GetUDMFInt('user_c1') : n == 2 ? s.GetUDMFInt('user_c2') : s.GetUDMFInt('user_c3'); }
	static double FloorZ(Sector s) { return s.floorplane.ZAtPoint(s.centerspot); }
	static double CeilZ(Sector s) { return s.ceilingplane.ZAtPoint(s.centerspot); }

	// A held basin linked this tic with an OUTFALL (a door between them: MAP24's cistern NOW through the clocked
	// door into the pump bay THEN) runs out down to the higher of its floor and that door's sill on its side, at
	// the cause's own pace, and rises again to the setting's level once the link is gone (PLAN.md, "Water goes
	// through the clocked door", 2026-11-28). Linked with a NORMAL basin it keeps the setting's level, as before.
	double WaterWant(AjarThenCause c, AjarBasin b)
	{
		double want = c.setting >= 1 ? b.floorZ + c.args[3] : b.floorZ;
		double sill;
		if (wh && wh.DrainSill(b, sill)) want = min(want, max(b.floorZ, sill));
		return want;
	}

	// --- a cause set: NOW follows at once (over MOVE_TICS) ------------------------------------------
	int changes;               // (the tests)
	int shimmers;              // (the tests) how often NOW's change was shown (user_snapnow)
	int shimmerAt;             // ... the last time, the level's tic
	// `quiet`: a put-back (pdox.zs, a new go), not a change anyone made: no shimmer
	void SetCause(AjarThenCause c, int n, Actor who, bool quiet = false)
	{
		n = clamp(n, 0, c.Settings() - 1);
		if (n == c.setting) return;
		c.setting = n;
		c.changedAt = level.maptime;
		c.arrived = false;
		c.timesSet++;
		c.reached |= 1 << n;
		changes++;
		for (int i = 0; i < secIdx.Size(); i++)
		{
			if (secCause[i] != c) continue;
			Sector s = level.sectors[secIdx[i]];
			if (s.GetUDMFInt('user_floors')) secFSpeed[i] = max(abs(UserF(s, n) - FloorZ(s)) / MOVE_TICS, 0.25);
			if (s.GetUDMFInt('user_ceils')) secCSpeed[i] = max(abs(UserC(s, n) - CeilZ(s)) / MOVE_TICS, 0.25);
			// a beam's burnt holes: at once, at every time, but a hole does not shut on anybody in it (Burnt)
			if (Burnt(c)) SnapHeld(i, c);
			// user_snapnow: NOW does not travel, it is so at once (THEN's are the machine, and move)
			else if (c.user_snapnow && (!when || when.TimeOf(s.centerspot) == AjarThen.T_NOW)) SnapSector(i, c);
			// AFTER (the after lab): a cause's sectors there are at once where the setting puts them (nobody is AFTER
			// while a cause is set: it is set THEN)
			else if (when && when.TimeOf(s.centerspot) == AjarThen.T_AFTER) SnapSector(i, c);
		}
		ShowThen(c);
		if ((c.user_snapnow || Burnt(c)) && !quiet) Shimmer(c);
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info cause %d set to %d at t=%d", c.tid, n, level.maptime);
	}

	// NOW changed with no machinery: a shimmer and a sound, for a player NOW in the cause's room of goes.
	void Shimmer(AjarThenCause c)
	{
		let mo = players[consoleplayer].mo;
		if (!mo || mo.health <= 0) return;
		if (when && when.TimeOf(mo.pos.xy) != AjarThen.T_NOW) return;
		let tm = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
		if (tm)
		{
			int k, b, pk, pb;
			[k, b] = tm.Where(c.pos.xy);
			[pk, pb] = tm.Where(mo.pos.xy);
			if (k && (pk != k || pb != 0)) return;
		}
		mo.A_SetBlend("d8e6ff", 0.5, 12);
		mo.A_StartSound("misc/spawn", CHAN_AUTO);
		shimmers++;
		shimmerAt = level.maptime;
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info shimmer: cause %d at t=%d", c.tid, level.maptime);
	}

	// A cause that follows a frame is set to what hangs there now (AjarThenFrameCause).
	void FollowFrames()
	{
		for (int i = 0; i < causes.Size(); i++)
		{
			let fc = AjarThenFrameCause(causes[i]);
			if (fc) SetCause(fc, fc.Want(), null);
		}
	}

	// at once (the start; the tests' views)
	void Snap(AjarThenCause c)
	{
		for (int i = 0; i < secIdx.Size(); i++)
		{
			if (secCause[i] != c) continue;
			SnapSector(i, c);
		}
		if (c.args[2] && wh)
		{
			let b = wh.BasinOfTag(c.args[2]);
			if (b) b.w = WaterWant(c, b);
		}
		c.arrived = true;
	}

	// Sector i (of cause c) at its setting's heights at once.
	void SnapSector(int i, AjarThenCause c)
	{
		Sector s = level.sectors[secIdx[i]];
		if (s.GetUDMFInt('user_floors'))
		{
			double want = UserF(s, c.setting), now = FloorZ(s);
			if (abs(want - now) > 0.01 && !HeldFloor(i, want, now)) s.MoveFloor(abs(want - now) + 1, s.floorplane.PointToDist(s.centerspot, want), -1, want > now ? 1 : -1, false);
		}
		if (s.GetUDMFInt('user_ceils'))
		{
			double want = UserC(s, c.setting), now = CeilZ(s);
			if (abs(want - now) > 0.01) s.MoveCeiling(abs(want - now) + 1, s.ceilingplane.PointToDist(s.centerspot, want), -1, want > now ? 1 : -1, false);
		}
		Flat(i, c);
	}

	// A beam's burnt holes (the causes an AjarThenEmitter names: MAP21's BEAM, the THEN lab's) are not a machine that
	// travels: the moment the beam goes to a wall (or off) that wall's hole is there and the others are not, in one tic,
	// at whatever time they lie, with MAP34's shimmer and sound for a player NOW (SetCause). One that is to shut while
	// anybody stands in it (user_hold: Occupied) stays open until it is clear and shuts then, in one tic (MoveCause);
	// the others do not wait for it. Silent by the rule of long causes heard (ownSound, Setup). (PLAN.md, "MAP21: the
	// beam's holes at once", 2026-12-16; Vadim: "holes ... are closing and opening very slowly, which doesn't make sense.
	// Should they change immediately, how that happens in secret map34?")
	bool Burnt(AjarThenCause c)
	{
		for (int i = 0; i < emitters.Size(); i++) if (emitters[i] && emitters[i].args[0] == c.tid) return true;
		return false;
	}

	// Sector i of cause c at its setting's heights at once, but a held ceiling does not come down (nor a held floor
	// up) on anybody standing in it. Whether it is where the setting puts it.
	bool SnapHeld(int i, AjarThenCause c)
	{
		Sector s = level.sectors[secIdx[i]];
		if (s.GetUDMFInt('user_ceils') && s.GetUDMFInt('user_hold') && UserC(s, c.setting) < CeilZ(s) - 0.01 && Occupied(i))
			return false;
		if (s.GetUDMFInt('user_floors') && HeldFloor(i, UserF(s, c.setting), FloorZ(s))) return false;
		SnapSector(i, c);
		return (!s.GetUDMFInt('user_ceils') || abs(UserC(s, c.setting) - CeilZ(s)) <= 0.01)
			&& (!s.GetUDMFInt('user_floors') || abs(UserF(s, c.setting) - FloorZ(s)) <= 0.01);
	}

	// The sector's floor shows its raised flat while it stands over its setting 0.
	void Flat(int i, AjarThenCause c)
	{
		Sector s = level.sectors[secIdx[i]];
		string raised = s.GetUDMFString('user_raised');
		if (raised == "" || !s.GetUDMFInt('user_floors')) return;
		bool up = FloorZ(s) > UserF(s, 0) + 0.5;
		string want = up ? raised : secFlat[i];
		if (TexMan.GetName(s.GetTexture(Sector.floor)) ~== want) return;
		s.SetTexture(Sector.floor, TexMan.CheckForTexture(want, TexMan.Type_Any));
		// a raised flat laid on its own (user_raisedlay: MAP21's crates, tools/heap21.py): turned and moved so that
		// the lid lies on its crate; and the steps' faces of its lines that show something else while it is raised
		// (user_raisedbottom on a side: the crate's side, from its corner) and back (user_standbottom)
		if (!s.GetUDMFInt('user_raisedlay')) return;
		s.SetAngle(Sector.floor, up ? s.GetUDMFFloat('user_raisedrot') : 0);
		s.SetXOffset(Sector.floor, up ? s.GetUDMFFloat('user_raisedx') : 0);
		s.SetYOffset(Sector.floor, up ? s.GetUDMFFloat('user_raisedy') : 0);
		for (int l = 0; l < s.lines.Size(); l++)
		{
			for (int k = 0; k < 2; k++)
			{
				Side sd = s.lines[l].sidedef[k];
				if (!sd) continue;
				string tex = sd.GetUDMFString(up ? 'user_raisedbottom' : 'user_standbottom');
				if (tex == "") continue;
				sd.SetTexture(Side.bottom, TexMan.CheckForTexture(tex, TexMan.Type_Any));
				sd.SetTextureXOffset(Side.bottom, sd.GetUDMFFloat(up ? 'user_raisedbx' : 'user_standbx'));
			}
		}
	}

	// A floor with user_hold that is to come up waits while anything stands in its box, as a held ceiling waits to come
	// down: it does not carry him up (MAP30's gateway AFTER: Doom's stone up in the passage to the piers' height, from
	// whose top one could step onto a pier and down on either side; task map30-square2, 2026-12-12). No other map has
	// user_hold on a sector whose floor moves.
	bool HeldFloor(int i, double want, double now)
	{
		return want > now && level.sectors[secIdx[i]].GetUDMFInt('user_hold') && Occupied(i);
	}

	// Does anything stand in sector i's box (a hole that is to shut)?
	bool Occupied(int i)
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!(a.player || a.bSolid || a.bShootable) || a.bNoBlockmap || a is "AjarThenTarget") continue;
			if (a.pos.x + a.radius <= bx1[i] || a.pos.x - a.radius >= bx2[i]) continue;
			if (a.pos.y + a.radius <= by1[i] || a.pos.y - a.radius >= by2[i]) continue;
			return true;
		}
		return false;
	}

	void MoveCause(AjarThenCause c)
	{
		if (c.held) { c.arrived = false; return; }
		if (Burnt(c))              // a beam's holes: what waited for somebody shuts the tic he is out (Burnt)
		{
			bool waits = false;
			for (int i = 0; i < secIdx.Size(); i++)
			{
				if (secCause[i] != c) continue;
				hearMove[i] = 0;
				Sector s = level.sectors[secIdx[i]];
				bool there = (!s.GetUDMFInt('user_ceils') || abs(UserC(s, c.setting) - CeilZ(s)) <= 0.01)
					&& (!s.GetUDMFInt('user_floors') || abs(UserF(s, c.setting) - FloorZ(s)) <= 0.01);
				if (!there && !SnapHeld(i, c)) waits = true;
			}
			c.arrived = !waits;
			return;
		}
		bool closing = false, moving = false, heard = false;     // heard: a sector of it moved this tic
		for (int i = 0; i < secIdx.Size(); i++)
		{
			if (secCause[i] != c) continue;
			Sector s = level.sectors[secIdx[i]];
			hearMove[i] = 0;
			if (s.GetUDMFInt('user_floors'))
			{
				double want = UserF(s, c.setting), now = FloorZ(s);
				if (abs(want - now) > 0.01 && HeldFloor(i, want, now)) moving = true;     // it waits (HeldFloor)
				else if (abs(want - now) > 0.01)
				{
					moving = true;
					s.MoveFloor(secFSpeed[i], s.floorplane.PointToDist(s.centerspot, want), -1, want > now ? 1 : -1, false);
					double got = FloorZ(s);
					// (a leaf that is a floor, user_leaf: the depot's gate since task depot-fence, sounds as a leaf: going
					// down it opens, coming up it closes, and up where it is going it lands; else a floor's start and stop)
					if (abs(got - now) > 0.001 && s.GetUDMFInt('user_leaf'))
						{ heard = true; hearMove[i] |= got < now ? HM_UP : (abs(want - got) <= 0.01 ? HM_DOWN | HM_LANDED : HM_DOWN); }
					else if (abs(got - now) > 0.001) { heard = true; hearMove[i] |= abs(want - got) <= 0.01 ? HM_FLOOR | HM_ARRIVED : HM_FLOOR; }
				}
				Flat(i, c);
			}
			if (s.GetUDMFInt('user_ceils'))
			{
				double want = UserC(s, c.setting), now = CeilZ(s);
				if (want < now - 0.01)
				{
					closing = moving = true;       // until it is shut, the cause's openings wait
					if (s.GetUDMFInt('user_hold') && Occupied(i)) continue;
					s.MoveCeiling(secCSpeed[i], s.ceilingplane.PointToDist(s.centerspot, want), -1, -1, false);
					double got = CeilZ(s);
					if (got < now - 0.001) { heard = true; hearMove[i] |= got <= FloorZ(s) + 0.01 ? HM_DOWN | HM_LANDED : HM_DOWN; }
				}
			}
		}
		for (int i = 0; i < secIdx.Size(); i++)
		{
			if (secCause[i] != c) continue;
			Sector s = level.sectors[secIdx[i]];
			if (!s.GetUDMFInt('user_ceils')) continue;
			double want = UserC(s, c.setting), now = CeilZ(s);
			if (want <= now + 0.01) continue;
			moving = true;
			if (closing && s.GetUDMFInt('user_hold')) continue;
			s.MoveCeiling(secCSpeed[i], s.ceilingplane.PointToDist(s.centerspot, want), -1, 1, false);
			if (CeilZ(s) > now + 0.001) { heard = true; hearMove[i] |= HM_UP; }
		}
		if (heard) Hear(c);        // (only then: Hear looks at every sector for each of the cause's times)
		if (c.args[2] && wh)
		{
			let b = wh.BasinOfTag(c.args[2]);
			if (b)
			{
				double want = WaterWant(c, b), step = max(c.args[3], 1) / double(MOVE_TICS);
				if (abs(b.w - want) > 0.001) { moving = true; b.w = b.w < want ? min(b.w + step, want) : max(b.w - step, want); }
			}
		}
		c.arrived = !moving;
	}

	void ShowThen(AjarThenCause c)
	{
		for (int i = 0; i < emitters.Size(); i++) if (emitters[i] && emitters[i].args[0] == c.tid) emitters[i].ShowBeam(c.setting);
		for (int i = 0; i < belts.Size(); i++) if (belts[i] && belts[i].args[0] == c.tid) belts[i].Run(c.setting == 1);
		for (int i = 0; i < targets.Size(); i++)
		{
			let tg = targets[i];
			if (tg && tg.cause == c) tg.Light(tg.args[1] ? c.setting == tg.args[1] - 1 : c.setting != 0);
		}
	}

	// --- long causes heard; levers that move and click (2026-12-11: the head of this file) -------------------------
	const HM_UP = 1;           // what MoveCause did to a sector this tic (hearMove): its ceiling went up,
	const HM_DOWN = 2;         // ... down,
	const HM_LANDED = 4;       // ... down onto its floor,
	const HM_FLOOR = 8;        // its floor moved,
	const HM_ARRIVED = 16;     // ... and stands where the setting puts it
	enum ESound { CS_OPEN, CS_CLOSE, CS_THUD, CS_START, CS_STOP, CS_CLICK, CS_KINDS }
	static const string CS_NAME[] = { "open", "close", "thud", "start", "stop", "click" };
	static const string CS_SOUND[] = { "doors/dr1_open", "doors/dr1_clos", "plats/pt1_stop", "plats/pt1_strt", "plats/pt1_stop", "switches/normbutn" };
	static const string TIME_NAME[] = { "NOW", "THEN", "BEFORE", "AFTER", "SIDE" };
	Array<int> hearMove;       // per secIdx: HM_ bits, this tic
	Array<int> secGrp;         // per secIdx: its group (a cause at a time), -1: not heard here (a fire door's leaf)
	Array<AjarThenCause> grpCause;
	Array<int> grpTime, grpChange, grpDone;     // grpDone: 1 the start heard, 2 the landing, 4 the floors' stop (this change)
	Array<int> grpFloors;      // its floors moved in this change
	Array<Actor> grpEmit;
	Array<int> sndCount;       // (the tests) CS_KINDS x 5 times: sounds made
	Array<int> logTid, logKind, logTime, logTic;    // (the tests, ajar_autotest only) every sound
	Array<int> lvLine;         // lines of levers that move (a twin NAME + U): the line's index
	Array<AjarThenCause> lvCause;
	Array<string> lvName;      // NAME
	Array<int> lvPre;          // the cause's timesSet when USE began (WorldLinePreActivated)
	Array<int> lvPart;         // the side part its picture is on (Side.mid, or Side.bottom: a lever on a step's face)

	void HearSetup()
	{
		hearMove.Clear(); secGrp.Clear();
		for (int i = 0; i < secIdx.Size(); i++)
		{
			hearMove.Push(0);
			Sector s = level.sectors[secIdx[i]];
			if (s.GetUDMFInt('user_fire') || s.GetUDMFInt('user_firethen')) { secGrp.Push(-1); continue; }
			int t = when ? when.TimeOf(s.centerspot) : AjarThen.T_NOW;
			int g = -1;
			for (int k = 0; k < grpCause.Size(); k++) if (grpCause[k] == secCause[i] && grpTime[k] == t) { g = k; break; }
			if (g < 0)
			{
				g = grpCause.Size();
				grpCause.Push(secCause[i]); grpTime.Push(t); grpChange.Push(secCause[i].timesSet); grpDone.Push(0);
				grpFloors.Push(0); grpEmit.Push(null);
			}
			secGrp.Push(g);
		}
		sndCount.Clear();
		for (int k = 0; k < CS_KINDS * 5; k++) sndCount.Push(0);
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.special != 130 || !l.sidedef[0]) continue;
			let c = FindCause(l.args[0]);
			if (!c) continue;
			// the picture is the line's middle texture, or (a lever on a step's face: the depot's gate lever on the
			// wall under the fence since task depot-fence) its lower one when it has no middle
			int part = Side.mid;
			string nm = TexMan.GetName(l.sidedef[0].GetTexture(Side.mid));
			if (nm == "" || nm == "-") { part = Side.bottom; nm = TexMan.GetName(l.sidedef[0].GetTexture(Side.bottom)); }
			if (nm == "" || nm == "-" || !TexMan.CheckForTexture(nm .. "U", TexMan.Type_Any).IsValid()) continue;
			lvLine.Push(i); lvCause.Push(c); lvName.Push(nm); lvPre.Push(-1); lvPart.Push(part);
		}
		Levers();
	}

	// The sounds of cause c's sectors this tic (MoveCause), a voice per time.
	void Hear(AjarThenCause c)
	{
		if (c.ownSound) return;
		let mo = players[consoleplayer].mo;
		for (int g = 0; g < grpCause.Size(); g++)
		{
			if (grpCause[g] != c) continue;
			if (grpChange[g] != c.timesSet) { grpChange[g] = c.timesSet; grpDone[g] = 0; grpFloors[g] = 0; }
			int down = -1, up = -1, fl = -1, land = -1, arr = -1;
			double dDown = 1e30, dUp = 1e30, dFl = 1e30, dLand = 1e30, dArr = 1e30;
			bool floorsThere = true;
			for (int i = 0; i < secIdx.Size(); i++)
			{
				if (secGrp[i] != g) continue;
				Sector s = level.sectors[secIdx[i]];
				int hm = hearMove[i];
				if (s.GetUDMFInt('user_floors') && abs(UserF(s, c.setting) - FloorZ(s)) > 0.01) floorsThere = false;
				if (!hm) continue;
				double d = mo ? (mo.pos.xy - s.centerspot).Length() : 0;
				if ((hm & HM_DOWN) && d < dDown) { down = i; dDown = d; }
				if ((hm & HM_UP) && d < dUp) { up = i; dUp = d; }
				if ((hm & HM_FLOOR) && d < dFl) { fl = i; dFl = d; }
				if ((hm & HM_LANDED) && d < dLand) { land = i; dLand = d; }
				if ((hm & HM_ARRIVED) && d < dArr) { arr = i; dArr = d; }
			}
			if (!(grpDone[g] & 1) && (down >= 0 || up >= 0 || fl >= 0))
			{
				grpDone[g] |= 1;
				if (down >= 0) Heard(g, down, CS_CLOSE);
				else if (up >= 0) Heard(g, up, CS_OPEN);
				else Heard(g, fl, CS_START);
			}
			if (fl >= 0) grpFloors[g] = 1;
			bool thud = false;
			if (land >= 0 && !(grpDone[g] & 2)) { grpDone[g] |= 2; Heard(g, land, CS_THUD); thud = true; }
			if (arr >= 0 && floorsThere && grpFloors[g] && !(grpDone[g] & 4))
			{
				grpDone[g] |= 4;
				if (!thud) Heard(g, arr, CS_STOP);
			}
		}
	}

	// One sound of group g, from sector i's place.
	void Heard(int g, int i, int kind)
	{
		Sector s = level.sectors[secIdx[i]];
		Vector3 at = (s.centerspot, FloorZ(s) + 32);
		if (!grpEmit[g]) grpEmit[g] = Actor.Spawn("AjarThenSound", at);
		else grpEmit[g].SetOrigin(at, false);
		if (grpEmit[g]) grpEmit[g].A_StartSound(CS_SOUND[kind], kind == CS_OPEN || kind == CS_CLOSE || kind == CS_START ? CHAN_BODY : CHAN_AUTO, CHANF_DEFAULT, 1.0, ATTN_NORM);
		Count(grpCause[g], kind, grpTime[g]);
	}

	void Count(AjarThenCause c, int kind, int t)
	{
		t = clamp(t, 0, 4);
		sndCount[kind * 5 + t]++;
		if (!CVar.GetCVar("ajar_autotest").GetInt()) return;
		logTid.Push(c.tid); logKind.Push(kind); logTime.Push(t); logTic.Push(level.maptime);
		Console.Printf("AJARTEST info cause sound %s cause %d %s at t=%d", CS_NAME[kind], c.tid, TIME_NAME[t], level.maptime);
	}

	// (the tests) sounds of a kind (-1: any) at time t (-1: any) made so far
	int CauseSounds(int kind = -1, int t = -1)
	{
		int n = 0;
		for (int k = 0; k < CS_KINDS; k++)
			for (int u = 0; u < 5; u++)
				if ((kind < 0 || k == kind) && (t < 0 || u == t)) n += sndCount[k * 5 + u];
		return n;
	}

	// (the tests, ajar_autotest) sounds of cause tid (0: any), of a kind (-1: any), at time t (-1: any), since tic `since`
	int HeardOf(int tid, int kind = -1, int t = -1, int since = 0)
	{
		int n = 0;
		for (int k = 0; k < logTid.Size(); k++)
			if ((!tid || logTid[k] == tid) && (kind < 0 || logKind[k] == kind) && (t < 0 || logTime[k] == t) && logTic[k] >= since) n++;
		return n;
	}

	// Each lever that moves shows NAME in its cause's setting 0, NAME + U in any other.
	void Levers()
	{
		for (int k = 0; k < lvLine.Size(); k++)
		{
			let c = lvCause[k];
			if (!c) continue;
			Side sd = level.lines[lvLine[k]].sidedef[0];
			string want = c.setting ? lvName[k] .. "U" : lvName[k];
			int part = lvPart[k];
			if (!(TexMan.GetName(sd.GetTexture(part)) ~== want)) sd.SetTexture(part, TexMan.CheckForTexture(want, TexMan.Type_Any));
		}
	}

	// (the tests) the picture lever line `li` shows now
	string LeverShows(int li)
	{
		if (li < 0 || li >= level.lines.Size() || !level.lines[li].sidedef[0]) return "";
		for (int k = 0; k < lvLine.Size(); k++) if (lvLine[k] == li) return TexMan.GetName(level.lines[li].sidedef[0].GetTexture(lvPart[k]));
		return TexMan.GetName(level.lines[li].sidedef[0].GetTexture(Side.mid));
	}

	override void WorldLinePreActivated(WorldEvent e)
	{
		if (!ready || !e.ActivatedLine) return;
		int li = e.ActivatedLine.Index();
		for (int k = 0; k < lvLine.Size(); k++) if (lvLine[k] == li && lvCause[k]) lvPre[k] = lvCause[k].timesSet;
	}

	// A USE that changed a lever's cause: a click from whoever used it.
	override void WorldLineActivated(WorldEvent e)
	{
		if (!ready || !e.ActivatedLine) return;
		int li = e.ActivatedLine.Index();
		for (int k = 0; k < lvLine.Size(); k++)
		{
			if (lvLine[k] != li || !lvCause[k]) continue;
			bool changed = lvPre[k] >= 0 && lvCause[k].timesSet != lvPre[k];
			lvPre[k] = -1;
			if (!changed) continue;
			Actor by = e.Thing;
			if (!by) by = lvCause[k];
			by.A_StartSound(CS_SOUND[CS_CLICK], CHAN_AUTO, CHANF_DEFAULT, 1.0, ATTN_NORM);
			Count(lvCause[k], CS_CLICK, when ? when.TimeOf((e.ActivatedLine.v1.p + e.ActivatedLine.v2.p) / 2) : AjarThen.T_NOW);
			Levers();
		}
	}

	// (a key among them at a time the automap does not show has its flag off again later in the tic: KeysByTime)
	void ShowHidden()
	{
		for (int i = 0; i < hiddenItems.Size(); i++)
		{
			let a = hiddenItems[i];
			if (!a || a.bDestroyed) continue;
			bool there = hiddenOf[i].setting == 0 && hiddenOf[i].arrived;
			a.bInvisible = !there;
			a.bSpecial = there;
		}
	}

	// AjarAmbush cause 63 (ajarthen.ambush): arg is a cause's tid * 16 + a setting. Due once a change has set
	// that cause to that setting and NOW stands where the setting puts it (MAP21: the cellar when it first
	// stands full again).
	static bool CauseDue(int arg)
	{
		let th = Get();
		if (!th || !th.ready) return false;
		let c = th.FindCause(arg / 16);
		int s = arg % 16;
		return c && (c.reached & (1 << s)) && c.setting == s && c.arrived;
	}

	// --- company -------------------------------------------------------------------------------------
	// Is some door hung that joins the two times NOW and THEN? (A colour door never does: AjarHandler.FarAt.)
	bool Linked() { return LinkedAt(AjarThen.T_NOW); }

	// ... that joins time k to time k + 1: NOW and THEN (the clocked door), THEN and BEFORE (the ten-year door)
	bool LinkedAt(int k)
	{
		if (!h || !when) return false;
		let fi = ThinkerIterator.Create("AjarFrame");
		AjarFrame f;
		while (f = AjarFrame(fi.Next()))
		{
			if (!f.door || !f.door.args[0] || AjarHandler.Placed(f.door)) continue;
			Line a = h.FindLine(f.args[0]), b = h.FindLine(f.door.args[0]);
			if (!a || !b) continue;
			int ta = when.TimeOf(a.v1.p), tb = when.TimeOf(b.v1.p);
			if (min(ta, tb) == k && max(ta, tb) == k + 1) return true;
		}
		return false;
	}

	// Are times u and t joined by a chain of hung clocked doors, as the links stood at the last change?
	bool Joined(int u, int t)
	{
		for (int k = min(u, t); k < max(u, t); k++) if (!(k == AjarThen.T_NOW ? wasLinked : wasLinkedBefore)) return false;
		return true;
	}

	// a's old corpse at the time `at` (NOW unless said), where a stands (one still in a stock rig's throat: before it, map23.zs); `of` a: a stand-in for a while it lives
	AjarThenCorpse OldCorpse(Actor a, Actor of, int at = AjarThen.T_NOW)
	{
		State s = a.FindState("Death");
		for (int k = 0; s && s.Tics != -1 && k < 64; k++) s = s.NextState;
		if (!s) return null;
		Vector2 p = when.At(AjarStockGate.Stands(a), at);
		double z = level.PointInSector(p).floorplane.ZAtPoint(p);
		let c = AjarThenCorpse(Actor.Spawn("AjarThenCorpse", (p, z)));
		if (!c) return null;
		c.sprite = s.sprite;
		c.frame = s.Frame;
		c.angle = a.angle;
		c.scale = a.scale;
		c.of = of;
		c.who = a;
		c.at = at;
		c.weight = Map27.IsBreaker(a) ? 0 : a.Mass;      // (MAP27's breaker may die in the burst fire door: its bones are no step there, kennel.zs)
		c.bodyRadius = a.radius;
		c.A_SetTranslation(AjarHinge.Vacant() ? 'AjarDried' : 'AjarDust');      // (MAP27: ten years, not forty)
		if (of && !atStart) c.FadeIn();
		corpses.Push(c);
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info old corpse of a %s at (%.0f,%.0f) for %s%s", a.GetClassName(), p.x, p.y,
				of ? "one alive then" : "one dead then", at ? " (THEN)" : "");
		return c;
	}

	// Each time two times come apart (a link down), every monster alive at an earlier time than another and no
	// longer joined to it shows there as its old corpse; each time some are joined (a link up), the stand-ins of
	// the monsters now joined to their corpse's time go. With two times: NOW and THEN, the clocked door.
	void Company()
	{
		bool l0 = Linked(), l1 = when.Times() == 3 && LinkedAt(AjarThen.T_THEN);
		if ((l0 || l1) && joinedAt < 0) joinedAt = level.maptime;
		if (l0 == wasLinked && l1 == wasLinkedBefore) return;
		bool up = (l0 && !wasLinked) || (l1 && !wasLinkedBefore);
		bool down = (!l0 && wasLinked) || (!l1 && wasLinkedBefore);
		wasLinked = l0;
		wasLinkedBefore = l1;
		if (up)
		{
			for (int i = 0; i < corpses.Size(); i++)
			{
				let c = corpses[i];
				if (!c || !c.of) continue;
				int t = when.TimeOf(c.of.pos.xy);
				if (t <= c.at || Joined(c.at, t)) c.FadeOut();
			}
		}
		if (!down) return;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || a.health <= 0 || (Map27.NoCompany(a) || AjarHinge.GateNoCompany(a) || Map30Company.NoCompany(a))) continue;      // (MAP27's The Chasm: its tenant's twin lives AFTER, map27.zs)
			int t = when.TimeOf(a.pos.xy);
			if (t == AjarThen.T_AFTER || t == AjarThen.T_SIDE) continue;           // AFTER (and SIDE) has no company
			for (int u = AjarThen.T_NOW; u < t; u++)
				if (!Joined(u, t) && !StandsIn(a, u) && !Returns(a, u) && !(u == AjarThen.T_NOW && AjarHinge.NoNow())) OldCorpse(a, a, u);     // (no NOW: hinge.zs)
		}
	}

	// a has a stand-in at time u that is not fading out (three times: a pair of times came apart while another
	// pair stayed apart)
	bool StandsIn(Actor a, int u)
	{
		for (int i = 0; i < corpses.Size(); i++)
		{
			let c = corpses[i];
			if (c && c.of == a && c.at == u && !c.Leaving()) return true;
		}
		return false;
	}

	// The times come apart again while a's stand-in is still fading out from where a still stands: it
	// fades in again from there rather than a second one beside it.
	bool Returns(Actor a, int u = AjarThen.T_NOW)
	{
		Vector2 p = when.At(AjarStockGate.Stands(a), u);
		for (int i = 0; i < corpses.Size(); i++)
		{
			let c = corpses[i];
			if (c && c.of == a && c.at == u && c.Leaving() && (c.pos.xy - p).Length() < 1) { c.FadeIn(); return true; }
		}
		return false;
	}

	// a stand-in that has faded out is gone from the list
	void Forget(AjarThenCorpse c) { for (int i = corpses.Size() - 1; i >= 0; i--) if (corpses[i] == c) corpses.Delete(i); }

	// Killed THEN: its old corpse NOW, for good, where it died. If its stand-in is there (the times apart, or
	// joined while it is still fading out), that becomes the corpse: moved to where it died, whole at once, so
	// that whatever weighs bones never counts two for one (MAP23; the kennel lab faded one out and made another).
	// Killed BEFORE: so too THEN and NOW, a corpse at each.
	override void WorldThingDied(WorldEvent e)
	{
		let a = e.thing;
		if (!ready || !when || !a || !a.bIsMonster || (Map27.NoCompany(a) || AjarHinge.GateNoCompany(a) || Map30Company.NoCompany(a))) return;      // (MAP27's The Chasm: map27.zs)
		int t = when.TimeOf(a.pos.xy);
		if (t == AjarThen.T_AFTER || t == AjarThen.T_SIDE) return;              // (AFTER, SIDE: no corpse at another time)
		for (int u = AjarThen.T_NOW; u < t; u++) if (!(u == AjarThen.T_NOW && AjarHinge.NoNow())) DiedAt(a, u);     // (no NOW: hinge.zs)
	}

	void DiedAt(Actor a, int u)
	{
		AjarThenCorpse kept = null;
		for (int i = 0; i < corpses.Size(); i++)
		{
			let c = corpses[i];
			if (!c || c.of != a || c.at != u) continue;
			if (!kept) kept = c;
			else c.FadeOut();
		}
		if (!kept) { OldCorpse(a, null, u); return; }
		Vector2 p = when.At(AjarStockGate.Stands(a), u);
		kept.SetOrigin((p, level.PointInSector(p).floorplane.ZAtPoint(p)), false);
		kept.angle = a.angle;
		kept.of = null;
		kept.fading = 0;
		kept.A_SetRenderStyle(1, STYLE_Normal);
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info old corpse of a %s at (%.0f,%.0f) for one dead then (its stand-in, kept)%s", a.GetClassName(), p.x, p.y,
				u ? " (THEN)" : "");
	}

	// The bones of one dead THEN lie where its body lies, and the body goes on after the death: a shot throws it 20 to
	// 90 units, it slides off a ledge, a belt carries it. So each tic the body has moved, its bones are laid by it again
	// (MAP27's old corpses AFTER always were: Map27.Forward). They stay where they are when the body is gone, is hidden
	// (a leak's, a starved specimen's), or has slid through a door to the bones' own time.
	void KeepByBodies()
	{
		for (int i = 0; i < corpses.Size(); i++)
		{
			let c = corpses[i];
			if (!c || c.of || !c.who || c.who.health > 0 || c.who.bInvisible || c.who.pos.xy == c.bodyAt) continue;
			c.bodyAt = c.who.pos.xy;
			int t = when.TimeOf(c.bodyAt);
			if (t <= c.at || t == AjarThen.T_AFTER || t == AjarThen.T_SIDE) continue;
			Vector2 p = when.At(AjarStockGate.Stands(c.who), c.at);
			if ((c.pos.xy - p).Length() > 0.01) c.SetOrigin((p, level.PointInSector(p).floorplane.ZAtPoint(p)), true);
		}
	}

	// Raised THEN (an arch-vile; Thing_Raise): it is not dead after all, so its bones NOW are not for good.
	// While the times are apart they stand in for it from where it lies (it gets up there); while joined
	// they fade out. (Raised BEFORE: its bones THEN and NOW, each by whether its time and BEFORE are joined.)
	int revived;               // (the tests)
	override void WorldThingRevived(WorldEvent e)
	{
		let a = e.thing;
		if (!ready || !when || !a || !a.bIsMonster || when.TimeOf(a.pos.xy) == AjarThen.T_NOW || when.TimeOf(a.pos.xy) == AjarThen.T_AFTER || when.TimeOf(a.pos.xy) == AjarThen.T_SIDE || (Map27.NoCompany(a) || AjarHinge.GateNoCompany(a) || Map30Company.NoCompany(a))) return;
		int t = when.TimeOf(a.pos.xy);
		revived++;
		for (int i = 0; i < corpses.Size(); i++)
		{
			let c = corpses[i];
			if (!c || c.of || c.who != a) continue;
			bool joined = Joined(c.at, t);
			if (joined) c.FadeOut();
			else c.of = a;
			if (CVar.GetCVar("ajar_autotest").GetInt())
				Console.Printf("AJARTEST info old corpse of a %s raised then: %s", a.GetClassName(), joined ? "fades out" : "stands in for it");
		}
	}

	// --- music by time ---------------------------------------------------------------------------
	void Music(Actor mo)
	{
		if (AjarClassic.Get()) return;         // a joined level (the Doom piece lab): AjarClassic plays by place and time (classic.zs)
		int th = musicOff ? AjarThen.T_NOW : when.TimeOf(mo.pos.xy);
		if (th == AjarThen.T_AFTER && AfterMusic() == "") th = AjarThen.T_NOW;       // AFTER plays NOW's, unless the level names its own
		if (th == musicThen) return;
		musicThen = th;
		musicPlaying = th == AjarThen.T_BEFORE ? BEFORE_MUSIC : th == AjarThen.T_AFTER ? AfterMusic()
			: th == AjarThen.T_SIDE && sidePiece != "" ? sidePiece : th ? ThenMusic() : nowMusic;
		S_ChangeMusic(musicPlaying);
		musicChanges++;
	}

	string ThenMusic() { return thenPiece != "" ? thenPiece : THEN_MUSIC; }
	// the level's piece AFTER, "" where AFTER plays NOW's (every level with AFTER but MAP25: the after lab). By the map's
	// name, as BEFORE_MUSIC is the three times lab's: nothing in the map says it (on MAP25 AjarClassic.WorldTick plays it)
	static string AfterMusic() { return level.mapname ~== "MAP25" ? AFTER_MUSIC : ""; }

	// A level names its own piece for THEN (MAP22: map22.zs, in peace and after the turn); played at once if
	// the player is THEN.
	void SetThenMusic(string piece)
	{
		thenPiece = piece;
		if (musicThen == 1) musicThen = -1;
	}

	// A level names its own piece for SIDE (MAP28: NOW's, where Doom's company is; 2026-12-08); played at once if the
	// player is at SIDE. Without it SIDE plays THEN's piece, as it always has (the quarter lab).
	void SetSideMusic(string piece)
	{
		sidePiece = piece;
		if (musicThen == AjarThen.T_SIDE) musicThen = -1;
	}

	// AjarAmbush cause 64 (ajar.zs): the two times have been joined
	static bool JoinedDue()
	{
		let th = Get();
		return th && th.ready && th.joinedAt >= 0;
	}

	override void WorldTick()
	{
		if (!ready) Setup();
		if (!when) return;
		if (hearMove.Size() != secIdx.Size()) HearSetup();     // (a game saved before 2026-12-11)
		FollowFrames();
		for (int i = 0; i < causes.Size(); i++) MoveCause(causes[i]);
		Levers();
		ShowHidden();
		Company();
		KeepByBodies();
		atStart = false;
		let mo = players[consoleplayer].mo;
		if (mo) { Music(mo); FollowMap(mo); }
	}
}

extend class AjarHandler
{
	// A colour door (RED .. PINK): a far side of its own, a place.
	static bool Placed(AjarDoor d) { return d && ((d.args[1] >= 1 && d.args[1] <= 6) || d.args[1] == AjarDoor.HINGE) && !d.IsPair(); }     // (a hinge door too: hinge.zs)

	// Where the colour door d opens hung in frame f: its far side at f's time. Its own line id (ownFar) is
	// the copy NOW, + THEN_ID the copy THEN, + 2 x THEN_ID the copy BEFORE, + 3 x THEN_ID AFTER. A map with one time, any other
	// door, or a far side built in one copy only (Copy.far, against the rule): args[0] as it is.
	int FarAt(AjarDoor d, AjarFrame f)
	{
		if (!Placed(d) || !f || !d.args[0]) return d.args[0];
		let w = AjarThen.Find();
		if (!w) return d.args[0];
		if (!d.ownFar) d.ownFar = d.args[0];
		int t = w.TimeOf(f.pos.xy);
		return t != AjarThen.T_NOW && FarCopy(d, t) ? FarCopy(d, t) : d.ownFar;
	}

	// The copy THEN of a colour door's far side, or 0 (a map with one time; none built).
	int ThenFar(AjarDoor d) { return FarCopy(d, AjarThen.T_THEN); }

	// The copy at time t (THEN, BEFORE, AFTER) of a colour door's far side, or 0 (none built at that time).
	int FarCopy(AjarDoor d, int t)
	{
		let w = AjarThen.Find();
		if (!Placed(d) || !d.args[0] || !w || t == AjarThen.T_NOW) return 0;
		int id = (d.ownFar ? d.ownFar : d.args[0]) + AjarThen.THEN_ID * AjarThen.IdStep(t);
		Line l = FindLine(id);
		return l && w.TimeOf(l.v1.p) == t ? id : 0;
	}

	// The frame at the same spot at the other time (NOW and THEN), if there is one.
	AjarFrame TwinFrame(AjarFrame f)
	{
		let w = AjarThen.Find();
		if (!w || !f || w.TimeOf(f.pos.xy) == AjarThen.T_BEFORE || w.TimeOf(f.pos.xy) == AjarThen.T_AFTER || w.TimeOf(f.pos.xy) == AjarThen.T_SIDE) return null;
		return FrameAt(f, AjarThen.T_THEN - w.TimeOf(f.pos.xy));
	}

	// The frame at f's spot at time t, if there is one.
	AjarFrame FrameAt(AjarFrame f, int t)
	{
		let w = AjarThen.Find();
		if (!w || !f) return null;
		Vector2 at = w.At(f.pos.xy, t);
		let fi = ThinkerIterator.Create("AjarFrame");
		AjarFrame o;
		while (o = AjarFrame(fi.Next())) if (o != f && (o.pos.xy - at).Length() < 1) return o;
		return null;
	}

	// Does the clocked door d reach f's time? (The clocked door NOW and THEN, the ten-year door THEN and BEFORE.)
	bool ClockReaches(AjarDoor d, AjarFrame f)
	{
		let w = AjarThen.Find();
		int t = w ? w.TimeOf(f.pos.xy) : AjarThen.T_NOW;
		if (t == AjarThen.T_SIDE) return !d.SpanFrom() && (MachineFrame(f) || RigFrame(f));     // (SIDE: the machine and the rig alone)
		return t == d.SpanFrom() || t == d.SpanFrom() + 1;
	}

	// The frame d's other leaf hangs in when d hangs in f: f's spot at the other time of d's span. A machine's frame
	// THEN: its spot AFTER (MachineFrame). A frame whose spot at the other time is a machine's frame or its far end is
	// not the clocked door's: none (the frame NOW at the machine's spot stays empty for it).
	AjarFrame ClockedTwin(AjarDoor d, AjarFrame f)
	{
		let w = AjarThen.Find();
		if (!w || !f || !ClockReaches(d, f)) return null;
		if (MachineFrame(f)) return d.SpanFrom() == 0 ? FrameAt(f, AjarThen.T_AFTER) : null;
		if (RigFrame(f)) return d.SpanFrom() == 0 ? FrameAt(f, AjarThen.T_THEN) : null;      // (the rig: 36 hours back)
		AjarFrame t = FrameAt(f, w.TimeOf(f.pos.xy) == d.SpanFrom() ? d.SpanFrom() + 1 : d.SpanFrom());
		return MachineFrame(t) || MachineFarEnd(t) || RigBare(t) ? null : t;
	}

	// --- the machine (PLAN.md, "MAP25: the machine is the way AFTER, in one step", 2026-12-03) -------------------------
	// Vadim: "Far side AFTER only when door set into machine. This way it moves me between AFTER and THEN. Door set in
	// any other frame moves me between NOW and THEN." A machine's frame is a frame THEN with args[4] CLOCK_MACHINE
	// (ajarthen.Times.machine_frame) on a map with AFTER: it takes the clocked door only, and the clocked door hung in it
	// has its other leaf AFTER, in the frame at the same spot (its far end, which takes nothing else: CLOCK_ONLY). The
	// leaf AFTER is not taken down there (MachineRefuses: the words, once in MACHINE_QUIET tics); the door comes down
	// THEN, both leaves at once, and whatever stands across the far end's portal line AFTER is set clear of it on
	// AFTER's side (MachineClear: nothing stuck in the wall, nothing cut in two).
	const CLOCK_MACHINE = 8;
	const NO_TENYEAR = 9;                  // AjarFrame args[4]: the ten-year door does not hang in it (ClockedRefuses)
	const MACHINE_QUIET = 350;
	const MACHINE_HOLDS = "The machine holds the clocked door.\nIt comes down only THEN.";
	const MACHINE_HOLDS_SIDE = "The machine holds the clocked door.\nIt comes down only on the 15th.";     // (its frame at SIDE: the quarter lab)
	int machineSaidAt, machineRefused;     // (the tests) the tic its words were last said (0: never), USEs refused there
	int machineCleared;                    // (the tests) things set clear of the far end's line when the door came down

	bool MachineFrame(AjarFrame f)
	{
		if (!f || f.args[4] != CLOCK_MACHINE) return false;
		let w = AjarThen.Find();
		return w && w.HasAfter() && (w.TimeOf(f.pos.xy) == AjarThen.T_THEN || w.TimeOf(f.pos.xy) == AjarThen.T_SIDE);     // (SIDE: the quarter lab)
	}

	// f is AFTER, at the spot of a machine's frame THEN
	bool MachineFarEnd(AjarFrame f)
	{
		let w = AjarThen.Find();
		if (!f || !w || !w.HasAfter() || w.TimeOf(f.pos.xy) != AjarThen.T_AFTER) return false;
		return MachineFrame(FrameAt(f, AjarThen.T_THEN)) || (w.HasSide() && MachineFrame(FrameAt(f, AjarThen.T_SIDE)));
	}

	// --- the rig (the quarter lab, PLAN.md "The quarter lab"; ajarthen.Times.rig_frame) --------------------------------
	// A rig's frame SIDE (args[4] CLOCK_RIG) takes the clocked door only, and hung there its other leaf hangs in the
	// frame at the same spot THEN (args[4] RIG_BARE): 36 hours back (MAP28's check frame, its plate; until 2026-12-23 called rig 2: the names here). The bare frame THEN takes no door ("not wired"); the
	// leaf in it is taken down as any, both leaves at once.
	const CLOCK_RIG = 10;
	const RIG_BARE = 11;
	const CLOCK_SHUT = 13;                 // MAP21's machine frame NOW (ajarthen.CLOCK_SHUT): THEN the machine is shut, no twin: no door hangs in it
	const CLOCK_SHUT_WORDS = "At the other time the machine is shut.\nThe clocked door cannot open onto it.";
	const RIG_BARE_WORDS = "The check frame is not wired yet.\nNothing will hang in it.";
	bool RigFrame(AjarFrame f)
	{
		let w = AjarThen.Find();
		return f && f.args[4] == CLOCK_RIG && w && w.HasSide() && w.TimeOf(f.pos.xy) == AjarThen.T_SIDE;
	}
	bool RigBare(AjarFrame f) { return f && f.args[4] == RIG_BARE; }

	// UseFrame: at the machine's far end AFTER with the leaf in it nothing is taken down, swapped or hung; the words
	// once in a while
	bool MachineRefuses(AjarFrame f)
	{
		if (!MachineFarEnd(f) || !f.door) return false;
		machineRefused++;
		if (!machineSaidAt || level.maptime - machineSaidAt >= MACHINE_QUIET)
		{
			machineSaidAt = level.maptime ? level.maptime : 1;
			Say(MachineFrame(FrameAt(f, AjarThen.T_SIDE)) ? MACHINE_HOLDS_SIDE : MACHINE_HOLDS);
		}
		return true;
	}

	// The clocked door has come down from a machine whose far end is f: whatever stands across f's portal line
	// (the player, anything solid or shootable) is set back on f's side (the recess's, AFTER's), clear of it.
	void MachineClear(AjarFrame f)
	{
		Line l = f ? FindLine(f.args[0]) : null;
		if (!l) return;
		Vector2 dir = l.delta.Unit(), n = (dir.y, -dir.x);
		double inside = (f.pos.xy - l.v1.p) dot n;
		if (inside < 0) n = -n;                    // n points from the line into the recess
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!(a.player || a.bSolid || a.bShootable) || a.bNoBlockmap) continue;
			Vector2 rel = a.pos.xy - l.v1.p;
			double along = rel dot dir, d = rel dot n, reach = a.radius * (abs(n.x) + abs(n.y));
			if (along < -a.radius || along > l.delta.Length() + a.radius || abs(d) >= reach) continue;
			a.SetOrigin((a.pos.xy + n * (reach + 1 - d), a.pos.z), true);
			machineCleared++;
			if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the machine's far end: a %s set clear of its line", a.GetClassName());
		}
	}

	// Hang: the clocked door d is going into f; its shadow goes into f's twin first.
	void ClockedHang(AjarDoor d, AjarFrame f)
	{
		AjarDoor s = d.Twin();
		AjarFrame t = ClockedTwin(d, f);
		if (s && t && !t.door && !s.frame) Hang(s, t);
	}

	// Unhang: one leaf of the clocked door has come down; so does the other,
	// and the door taken is the door itself, whichever frame it was taken from.
	AjarDoor ClockedUnhang(AjarDoor d)
	{
		AjarDoor tw = d.Twin();
		AjarFrame far = tw ? tw.frame : null;
		if (tw && tw.frame) Unhang(tw.frame);
		if (MachineFarEnd(far)) MachineClear(far);     // (the machine: its far end AFTER shut, nothing left across it)
		AjarDoor door = d.IsShadow() && tw ? tw : d;
		AjarDoor shadow = door.Twin();
		if (shadow) { shadow.carried = true; shadow.Hide(); }
		return door;
	}

	// UseFrame: what the clocked door does not do; and a frame that takes it only (args[4] 6: MAP21's
	// test frame, at both times, and its corridor's first frame, now) takes no other door. The same for
	// the ten-year door, between THEN and BEFORE; and neither hangs at a time its clock does not reach.
	bool ClockedRefuses(AjarFrame f)
	{
		if (carried && RigBare(f))
		{
			Say(RIG_BARE_WORDS);
			return true;
		}
		if (carried && f.args[4] == CLOCK_SHUT)
		{
			Say(carried.IsClocked() ? CLOCK_SHUT_WORDS : "This frame takes only the clocked door.");
			return true;
		}
		if (carried && !carried.IsClocked() && (f.args[4] == 6 || MachineFrame(f) || RigFrame(f)))
		{
			Say("This frame takes only the clocked door.");
			return true;
		}
		if (carried && carried.IsClocked())
		{
			string name = carried.ClockName();
			if (!ClockReaches(carried, f))
			{
				Say("The " .. name .. " door's clock does not reach this time.\nIt will not hang in this frame.");
				return true;
			}
			AjarFrame t = ClockedTwin(carried, f);
			// a frame that the ten-year door does not fit (args[4] NO_TENYEAR: MAP24's frame A THEN and BEFORE, 121 and
			// 141, 2026-12-04; the clocked door hangs there as in any pair of frames)
			if (carried.SpanFrom() && (f.args[4] == NO_TENYEAR || (t && t.args[4] == NO_TENYEAR)))
			{
				Say("The " .. name .. " door does not fit this frame.");
				return true;
			}
			if (!t)
			{
				Say("This frame has no other time.\nThe " .. name .. " door will not hang in it.");
				return true;
			}
			// (all that fills the twin is the old self of the colour door swapped out of f: it comes down with that
			// door, as rule 4 has it for colour doors. PLAN.md, "The old door rule, mended", 2026-11-28)
			if (t.door && !(f.door && t.door.IsOld() && t.door.oldOf == f.door))
			{
				Say("At the other time a door hangs in this frame.\nThe " .. name .. " door cannot open onto it.");
				return true;
			}
			return false;
		}
		// (a door carried to a frame the clocked door hangs in is swapped for it, as for any hung door: both its
		// leaves come down, the carried door hangs in this frame alone, and the clocked door is in hand. Vadim's
		// game rule since MAP02, 2026-11-26: no door is ever put down, so a refusal here left full hands nothing)
		return false;
	}

	// --- a door left hanging (the old door lab) -----------------------------------------------------------
	// Hang: the colour door d has just gone into f at time t. At each later time u whose frame at f's spot is free
	// an old door hangs in that frame, opening on d's far side at u: ten years old THEN (d hung BEFORE), forty NOW (d
	// hung THEN), fifty NOW (d hung BEFORE).
	void OldHang(AjarDoor d, AjarFrame f)
	{
		let w = AjarThen.Find();
		if (!w || !w.OldDoors() || !Placed(d) || !f) return;
		int t = w.TimeOf(f.pos.xy);
		if (t == AjarThen.T_AFTER || t == AjarThen.T_SIDE) return;             // (no time is later than AFTER; SIDE leaves none)
		for (int u = AjarThen.T_NOW; u < t; u++)
		{
			AjarFrame g = FrameAt(f, u);
			if (!g || g.door) continue;           // (OldRefuses keeps it free; a door the map hangs there from the start stays)
			let o = AjarDoor(Actor.Spawn("AjarDoor", g.pos));
			if (!o) continue;
			o.args[1] = AjarDoor.OLD;
			o.oldOf = d;
			o.oldColour = d.Colour();
			o.oldYears = (t == AjarThen.T_BEFORE ? 10 : 0) + (u == AjarThen.T_NOW ? 40 : 0);
			o.args[0] = u == AjarThen.T_NOW ? (d.ownFar ? d.ownFar : d.args[0]) : FarCopy(d, u);     // 0: none built then, shut
			Hang(o, g);
			AgeFar(o.args[0], o.oldColour, o.oldYears > 10 ? "Q" : "O");
			if (CVar.GetCVar("ajar_autotest").GetInt())
				Console.Printf("AJARTEST info old %s door in %d, %d years, open onto %d", o.Label(), g.args[0], o.oldYears, o.args[0]);
		}
		OldHangAfter(d, f, t);
	}

	// ... its old self AFTER, shut (see the head of this file); or, on a map whose old selves AFTER stand open
	// (AfterOpen: the four-times lab ROUND), open onto the door's far side AFTER where one was built, as the old selves
	// THEN and NOW are, its far side's surround aged with it
	void OldHangAfter(AjarDoor d, AjarFrame f, int t)
	{
		let w = AjarThen.Find();
		if (!w.HasAfter()) return;
		AjarFrame g = FrameAt(f, AjarThen.T_AFTER);
		if (!g || g.door || g.args[4] == 6 || MachineFarEnd(g)) return;
		let o = AjarDoor(Actor.Spawn("AjarDoor", g.pos));
		if (!o) return;
		o.args[1] = AjarDoor.OLD;
		o.oldOf = d;
		o.oldColour = d.Colour();
		o.oldYears = (t == AjarThen.T_BEFORE ? 50 : t == AjarThen.T_THEN ? 40 : 0) + 40;
		int far = w.AfterOpen() ? FarCopy(d, AjarThen.T_AFTER) : 0;
		o.oldShut = !far;
		o.args[0] = far;
		Hang(o, g);
		if (far) AgeFar(far, o.oldColour, "Q");
		else Link(g.args[0], 0, OldShutTex(o));
		if (CVar.GetCVar("ajar_autotest").GetInt())
		{
			if (far) Console.Printf("AJARTEST info old %s door in %d AFTER, %d years, open onto %d", o.Label(), g.args[0], o.oldYears, far);
			else Console.Printf("AJARTEST info old %s door in %d AFTER, %d years, shut", o.Label(), g.args[0], o.oldYears);
		}
	}
	static string OldShutTex(AjarDoor o) { return String.Format("%s%d", o.oldYears > 40 ? "AJDE" : "AJDQ", clamp(o.oldColour, 1, 6)); }

	// UseFrame at an old self AFTER: how long it has hung, once in OLD_QUIET tics; between, as any old door
	const OLD_QUIET = 350;
	int oldSaidAt;
	string OldShutWords(AjarDoor o)
	{
		if (oldSaidAt && level.maptime - oldSaidAt < OLD_QUIET) return "Rusted to its frame.";
		oldSaidAt = level.maptime ? level.maptime : 1;
		return o.oldYears > 80 ? "Rusted shut. Ninety years in its frame." : o.oldYears > 40 ? "Rusted shut. Eighty years in its frame." : "Rusted shut. Forty years in its frame.";
	}
	// ... at an old self AFTER standing open (AfterOpen: the four-times lab ROUND): its years too, once in OLD_QUIET tics,
	// without "shut"; between, as any old door. "" for any other door (UseFrame says what it always said)
	string OldOpenWords(AjarDoor o)
	{
		let w = AjarThen.Find();
		if (!o || !o.IsOld() || o.oldShut || !o.frame || !w || !w.AfterOpen() || w.TimeOf(o.frame.pos.xy) != AjarThen.T_AFTER) return "";
		return OldYearsWords(o.oldYears);
	}
	// ... the words themselves, once in OLD_QUIET tics; also said by a shut face that shows a door of so many years and is
	// none (MAP30's old hall: BLUE's and YELLOW's far sides, loop.zs)
	string OldYearsWords(int years)
	{
		if (oldSaidAt && level.maptime - oldSaidAt < OLD_QUIET) return "Rusted to its frame.";
		oldSaidAt = level.maptime ? level.maptime : 1;
		return years > 80 ? "Rusted to its frame. Ninety years." : years > 40 ? "Rusted to its frame. Eighty years." : "Rusted to its frame. Forty years.";
	}

	// Unhang: the colour door d has come down; it was never there later.
	void OldUnhang(AjarDoor d)
	{
		if (!d || !Placed(d)) return;
		Array<AjarDoor> old;
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor o;
		while (o = AjarDoor(di.Next())) if (o.IsOld() && o.oldOf == d) old.Push(o);
		let w = AjarThen.Find();
		for (int i = 0; i < old.Size(); i++)
		{
			// (an old self AFTER standing open, AfterOpen: nobody is left in the wall its two lines become, ClearOfLine)
			bool open = w && w.AfterOpen() && old[i].frame && !old[i].oldShut && w.TimeOf(old[i].frame.pos.xy) == AjarThen.T_AFTER;
			int fl = old[i].frame ? old[i].frame.args[0] : 0, far = old[i].args[0];
			// the old self that made the way out (ComeHome, in the home frame): the room shuts again (MAP24)
			if (old[i].frame && old[i].nailer == old[i]) LeaveHome(old[i], old[i].frame);
			if (old[i].frame) Unhang(old[i].frame);
			AgeFar(old[i].args[0], old[i].oldColour, "");
			old[i].Destroy();
			if (open) { ClearOfLine(fl); ClearOfLine(far); }
		}
	}

	// Nobody left in a wall (the four-times lab ROUND, AfterOpen only): an old self AFTER standing open has gone, its
	// door taken down at an earlier time, and its frame's line and its far side's are walls again. Whatever stands
	// across either (the player, anything solid or shootable) is not left in it: a monster the leak knows (a tenant, or
	// a stranger: AjarLeakHandler.SendHome) is sent home; anything else is set clear of the line on the side its middle
	// stands on, the side it came from. Counted for the tests.
	int clearedOfLine, sentHomeFromLine;
	void ClearOfLine(int id)
	{
		Line l = FindLine(id);
		if (!l) return;
		let lk = AjarLeakHandler.Get();
		Vector2 dir = l.delta.Unit(), n = (dir.y, -dir.x);
		Array<Actor> across;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!(a.player || a.bSolid || a.bShootable) || a.bNoBlockmap || a is "AjarDoor") continue;
			Vector2 rel = a.pos.xy - l.v1.p;
			double along = rel dot dir, d = rel dot n, reach = a.radius * (abs(n.x) + abs(n.y));
			if (along < -a.radius || along > l.delta.Length() + a.radius || abs(d) >= reach) continue;
			across.Push(a);
		}
		for (int i = 0; i < across.Size(); i++)
		{
			a = across[i];
			if (a.bIsMonster && a.health > 0 && !a.player && lk && lk.ready
				&& lk.SendHome(a, String.Format("at (%.0f,%.0f) across line %d, its old door gone", a.pos.x, a.pos.y, id)))
			{
				sentHomeFromLine++;
				continue;
			}
			Vector2 rel = a.pos.xy - l.v1.p;
			double d = rel dot n, reach = a.radius * (abs(n.x) + abs(n.y));
			Vector2 side = d < 0 ? -n : n;
			a.SetOrigin((a.pos.xy + side * (reach + 1 - abs(d)), a.pos.z), true);
			clearedOfLine++;
			if (CVar.GetCVar("ajar_autotest").GetInt())
				Console.Printf("AJARTEST info a %s set clear of line %d, its old door gone: now (%.0f,%.0f)", a.GetClassName(), id, a.pos.x, a.pos.y);
		}
	}

	// The far side's face ages with the old door that opens onto it: the colour's surround of its recess, AJTRn and
	// AJTFn, is AJTRnO / AJTFnO ten years on, AJTRnQ / AJTFnQ forty or fifty (age ""; tools/gfx_olddoor.py).
	void AgeFar(int id, int colour, string age)
	{
		Line l = id ? FindLine(id) : null;
		if (!l) return;
		string wall = String.Format("AJTR%d", colour), flat = String.Format("AJTF%d", colour);
		TextureID wallTex = TexMan.CheckForTexture(wall .. age, TexMan.Type_Any);
		TextureID flatTex = TexMan.CheckForTexture(flat .. age, TexMan.Type_Any);
		for (int k = 0; k < 2; k++)
		{
			Sector s = k ? l.backsector : l.frontsector;
			if (!s) continue;
			for (int p = 0; p < 2; p++)
			{
				int at = p ? Sector.ceiling : Sector.floor;
				if (Aged(TexMan.GetName(s.GetTexture(at)), flat)) s.SetTexture(at, flatTex);
			}
			for (int i = 0; i < s.lines.Size(); i++)
				for (int sd = 0; sd < 2; sd++)
				{
					Side side = s.lines[i].sidedef[sd];
					if (!side) continue;
					for (int part = Side.top; part <= Side.bottom; part++)
						if (Aged(TexMan.GetName(side.GetTexture(part)), wall)) side.SetTexture(part, wallTex);
				}
		}
	}
	static bool Aged(string n, string base) { return n ~== base || n ~== base .. "O" || n ~== base .. "Q"; }

	// The frame at f's spot at a later time that keeps the colour door d out of f, or null: one that holds a door
	// (a clocked leaf, a colour door, an old door) other than what goes with the door swapped out of f (its old
	// selves, a clocked door's other leaf).
	AjarFrame OldBlocker(AjarDoor d, AjarFrame f)
	{
		let w = AjarThen.Find();
		if (!w || !w.OldDoors() || !Placed(d) || !f) return null;
		AjarDoor gone = f.door;
		int t = w.TimeOf(f.pos.xy);
		if (t == AjarThen.T_AFTER || t == AjarThen.T_SIDE) return null;
		for (int u = AjarThen.T_NOW; u <= t; u++)
		{
			// (AFTER, the latest time, last: u == t stands for it)
			AjarFrame g = FrameAt(f, u == t ? AjarThen.T_AFTER : u);
			if (u == t && (!w.HasAfter() || !g || g.args[4] == 6 || MachineFarEnd(g))) continue;
			if (!g || !g.door) continue;
			AjarDoor o = g.door;
			if (gone && (o == gone || (o.IsOld() && o.oldOf == gone) || (gone.IsClocked() && o == gone.Twin()))) continue;
			return g;
		}
		return null;
	}

	// UseFrame: the carried colour door does not go into f while a later time has a door in the same frame.
	bool OldRefuses(AjarFrame f)
	{
		if (!carried || !OldBlocker(carried, f)) return false;
		Say("A door hangs in this frame at a later time.\nThe " .. carried.Label() .. " door will not hang in it.");
		return true;
	}
}
