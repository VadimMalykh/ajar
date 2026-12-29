// MAP34 "Borrowed Time", the fourth secret level, third version (tools/map_borrowed.py; PLAN.md, "MAP34: the third
// version, as to be built (2026-12-09)"; as built: "MAP34: the third version (built 2026-12-09)"). Its rooms' rules
// are the paradox lab's (pdox.zs; then.zs's cause whose NOW is at once in a new setting, its lever NOW seized), the
// specimen's (spec.zs), the manned room's and the rig's (crew.zs, rig.zs), the slow hall's and the end's (slow.zs,
// end.zs). Here: his arms kept at the door, the save in the end's hall (Map34Arms and its things), and the tests.
//
// MAP=MAP34 MODE=n tools/smoke.sh, n:
//  1  views (tools/smoke_MAP34_1.cfg shoots about 55 + 80 n): rooms 2 and 3 (0 to 6, as before); the joins: 7 the
//     hatch behind the start and its plate, 8 the hatch close, its shelf with what he carried, 9 room 3's passage
//     and the drop into the specimen's neck, 10 the neck from inside H, 11 the passage behind W2 and the drop onto
//     the rig's N, 12 the end's start room and the neck to the drop, 13 the hall from the drop, 14 the way out from
//     behind D, the rack in its east wall, 15 the rack close, 16 Doom's exit door at the passage's end,
//     17 the rig's neck from N, west, the drop from the passage into it.
//  3  the walk: given a shotgun, shells and armour before the level takes them (PlayerEntered), he starts in room 2
//     with the fist only, the words said, the shelves showing his arms; rooms 2 and 3 as before (each in two goes);
//     the specimen in two goes (the lab's MODE 3, spectest.zs TwoGoes, driven at its place); the passage to the rig;
//     the rig: the first visit, the plate that forgets, the four goes (the lab's MODE 3, rigtest.zs Solution); out
//     by W, the passage to the end's start room, the drop into the hall: the fist only all the way (looked at every
//     second), the megasphere there, the game saved. (The end itself is MODE 4.)
//  4  the end: from the end's start room (put there at once, his arms taken at the level's start as in 3), mortal:
//     the end room lab's MODE 4 run (endtest.zs Solution, once, driven at its place) until D opens; through D, down
//     the way out: at the rack his arms back as he left them (the shotgun in his hands, the ammunition, the armour and
//     health untouched by it), the words; Doom's exit door by USE, the exit line: the level left for MAP26. It leans on
//     chance (the Revenant's missile, the Cyberdemon's rockets): a run that fails says so and is run again.
//  5  room 3: one body alone: over bridge 1, the lever, back over bridge 2 to island 2, and no further.
//  6  room 3: go 1 crosses bridge 1 late; go 2 throws the lever before it has: the universe ends when go 1's self
//     reaches bridge 1. (The second version's MODE 4; its rooms 4 to 6 and the fight are gone, and their modes.)
//  7  room 3 THEN: go 1 waits on bridge 1 THEN; go 2 throws the lever while it is there: the universe ends.
//  8  the specimen's stray rocket: go 1 baits W1, and the creature begins a volley as he stands before K's clocked
//     doorway and goes through it: none of its rockets flies at him THEN (north, through F), W2 stays whole; go 2,
//     its record played to the end from beside the box: W2 still whole.
//  9  other arms at the rack: every weapon, a backpack, more ammunition than fits without one, the plasma rifle in
//     his hands (from the level's start); then the fist in his hands; then the chainsaw, a super shotgun with no
//     shells, no pistol. Each taken, shown on the shelves, given back as it was.
// 10  the walk (3), then the game it saved as he landed in the end's hall loaded (tools/smoke_MAP34_10.cfg: the
//     autosave itself), everything as it was saved, the end (4) from there to the exit. Leans on chance as 4 does.
// 11  the rig's four goes, W coming down behind him: saved in the middle of it, loaded, he runs back at it: down,
//     sealed, he outside; saved and loaded again once it is sealed: still shut; on to the end's start room.
// THEN is NOW + (0, 8192), past y 6144. Room 2 (floor 0): N y 0..512, P x 192..320 over the trench y 512..832, F to
// 1152, G x 224..288 at y 1152..1168, the passage to 1296; the doorway 102 in N's east wall at y 192..256, the lever
// at y 264..328 (seized NOW: thing 6031); cause 31; the start (256, 64); the hatch's window x 160..352 in N's south
// wall, the store behind it to y -176. Room 3 (floor -64): the near side y 1296..1616, trench 1 to 1936 (bridge 1 x
// 192..320), island 1 to 2256, trench 2 to 2576, island 2 to 2896, trench 3 to 3216, the far side to 3536, the
// passage to 3664; the doorway 103 at y 2064..2128, the lever at y 2136..2200 (seized NOW: thing 6032); cause 32; the
// box x -400..-208, y 1360..1552. The neck x 192..288, y 3664..3696 (floor -128). The specimen (floor -128): the lab's
// room at (192, 3696) (spectest.zs's coordinates + that). The passage y 5344..5472 east to the rig (floor -192): the
// lab's room at (1536, 4384) (rigtest.zs's + that); its ids causes 51..54, shutters 55, 56, way 57, fight 5. Behind
// W the passage east to x 3152, south (x 3024..3152) to y 4800, east (y 4800..4928) to the end's start room (x
// 4000..4320, y 4800..4992, floor -192) and the neck (x 4224..4320, y 4992..5056). The end (floor -256): the lab's
// room at (4224, 5056) (endtest.zs's + that); RED's frame 106. Behind D (x 5280..5408, y 5024) the way out south to
// y 4688, the rack x 5408..5448, y 4736..4960, the exit door's leaf y 4664..4680, the exit line at y 4592.

// --- his arms kept at the door -------------------------------------------------------------------------------------
// At the level's first tic everything he carries but the fist is taken: the weapons and the ammunition (its amounts
// set to 0, the items kept, so that a backpack's limits stay), the fist put in his hands; what he had, how much of
// each ammunition and what was in his hands remembered. Said once: "Test wing. Your arms are kept at the door." The
// shelves behind the hatch (Map34ArmsShelf) show the weapons in Doom's order, one a place. In the way out the rack
// (Map34ArmsRack) shows them again; within RACK_REACH of any of its places he has everything back as he left it, the
// weapon in his hands too, and it is said: "Your arms, as you left them." Health and armour are never touched. A
// level started alone (a new game at MAP34) gives back what the game gave him: the pistol start's. Also the save:
// the first time he stands on the end hall's floor, the game is saved (LevelLocals.MakeAutoSave), as last.zs saves
// at a stand.
class Map34Arms : EventHandler
{
	const WORDS_IN = "Test wing. Your arms are kept at the door.";
	const WORDS_OUT = "Your arms, as you left them.";
	const RACK_REACH = 96;
	const HALL_X = 4224;        // the end's hall (map_end.HALL at (4224, 5056), floor -256)
	const HALL_Y = 5056;
	const HALL_Z = -256;
	Array<class<Weapon> > weapons;      // in Doom's order (Order())
	Array<class<Ammo> > ammoKept;
	Array<int> ammoAmt;
	class<Weapon> held;
	bool taken, given, saidIn, saved;
	int takenAt, givenAt, savedAt;
	int healthAtTake, armorAtTake, healthAtGive, armorAtGive;   // (the tests: just before and after each)
	int healthAfterTake, armorAfterTake, healthAfterGive, armorAfterGive;
	Array<Actor> racks;

	static Map34Arms Get() { return Map34Arms(EventHandler.Find("Map34Arms")); }

	static int Order(class<Weapon> c)
	{
		static const name doom[] = { 'Chainsaw', 'Pistol', 'Shotgun', 'SuperShotgun', 'Chaingun', 'RocketLauncher', 'PlasmaRifle', 'BFG9000' };
		for (int i = 0; i < doom.Size(); i++) if (c.GetClassName() == doom[i]) return i;
		return 100;
	}
	static int ArmorOf(Actor mo) { let a = mo.FindInventory("BasicArmor"); return a ? a.Amount : 0; }

	// what place `i` of the shelves shows: the i-th weapon kept (none once given back, or before)
	class<Weapon> Shown(int i) { return taken && !given && i >= 0 && i < weapons.Size() ? weapons[i] : null; }

	// his earlier and later selves drawn with his fists only (goes.zs, SelfShow)
	void SetUnarmed(bool on)
	{
		let t = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
		if (t) t.unarmed = on;
	}

	void Take(PlayerPawn mo)
	{
		healthAtTake = mo.health; armorAtTake = ArmorOf(mo);
		if (mo.player.ReadyWeapon && !(mo.player.ReadyWeapon is "Fist")) held = mo.player.ReadyWeapon.GetClass();
		Array<class<Weapon> > gone;
		for (Inventory i = mo.Inv; i; i = i.Inv)
		{
			if (i is "Weapon" && !(i is "Fist"))
			{
				class<Weapon> c = (class<Weapon>)(i.GetClass());
				gone.Push(c);
				if (weapons.Find(c) == weapons.Size())
				{
					int k = 0;
					while (k < weapons.Size() && Order(weapons[k]) <= Order(c)) k++;
					weapons.Insert(k, c);
				}
			}
			else if (i is "Ammo" && i.Amount > 0)
			{
				class<Ammo> c = (class<Ammo>)(i.GetClass());
				int k = ammoKept.Find(c);
				if (k == ammoKept.Size()) { ammoKept.Push(c); ammoAmt.Push(i.Amount); }
				else ammoAmt[k] += i.Amount;
				i.Amount = 0;
			}
		}
		for (int k = 0; k < gone.Size(); k++) mo.TakeInventory(gone[k], 1);
		if (!mo.FindInventory("Fist")) mo.GiveInventory("Fist", 1);
		let f = Weapon(mo.FindInventory("Fist"));
		if (f && mo.player.ReadyWeapon != f) mo.player.PendingWeapon = f;
		taken = true;
		SetUnarmed(true);
		takenAt = level.maptime;
		healthAfterTake = mo.health; armorAfterTake = ArmorOf(mo);
	}

	void GiveBack(PlayerPawn mo)
	{
		healthAtGive = mo.health; armorAtGive = ArmorOf(mo);
		for (int k = 0; k < weapons.Size(); k++) if (!mo.FindInventory(weapons[k])) mo.GiveInventory(weapons[k], 1);
		for (Inventory i = mo.Inv; i; i = i.Inv)          // the ammunition as he left it (a weapon given adds its own)
			if (i is "Ammo") { int k = ammoKept.Find((class<Ammo>)(i.GetClass())); i.Amount = k < ammoKept.Size() ? ammoAmt[k] : 0; }
		for (int k = 0; k < ammoKept.Size(); k++)
			if (!mo.FindInventory(ammoKept[k])) { mo.GiveInventory(ammoKept[k], 1); let a = mo.FindInventory(ammoKept[k]); if (a) a.Amount = ammoAmt[k]; }
		if (held) { let w = Weapon(mo.FindInventory(held)); if (w) mo.player.PendingWeapon = w; }
		given = true;
		SetUnarmed(false);
		givenAt = level.maptime;
		healthAfterGive = mo.health; armorAfterGive = ArmorOf(mo);
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) h.Say(WORDS_OUT); else Console.MidPrint(smallfont, WORDS_OUT);
	}

	override void WorldTick()
	{
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!mo || mo.health <= 0) return;
		if (!taken) Take(mo);
		// the words once, a tic on (the room of goes' own first words are said at the first tic: they follow ours)
		if (!saidIn && level.maptime >= takenAt + 1)
		{
			saidIn = true;
			let h = AjarHandler(EventHandler.Find("AjarHandler"));
			string more = h && h.said != "" && h.said != WORDS_IN ? "\n\n" .. h.said : "";
			if (h) h.Say(WORDS_IN .. more); else Console.MidPrint(smallfont, WORDS_IN);
		}
		if (!given)
		{
			if (!racks.Size()) { let it = ThinkerIterator.Create("Map34ArmsRack"); Actor r; while (r = Actor(it.Next())) racks.Push(r); }
			for (int i = 0; i < racks.Size(); i++) if (racks[i] && mo.Distance2D(racks[i]) < RACK_REACH) { GiveBack(mo); break; }
		}
		if (!saved && mo.pos.x > HALL_X && mo.pos.x < HALL_X + 1280 && mo.pos.y > HALL_Y && mo.pos.y < HALL_Y + 512 && mo.pos.z < HALL_Z + 1)
		{
			saved = true;
			savedAt = level.maptime;
			LevelLocals.MakeAutoSave();
		}
	}
}

// A place on the hatch's shelf (args[0]: which): the weapon kept there, as it lies in a level, smaller.
class Map34ArmsShelf : Actor
{
	Default { Radius 8; Height 16; Scale 0.6; +NOGRAVITY +NOBLOCKMAP +DONTTHRUST +NOTELEPORT +NOINTERACTION }
	States { Spawn: TNT1 A -1; Stop; }
	class<Weapon> showing;
	override void Tick()
	{
		Super.Tick();
		let a = Map34Arms.Get();
		class<Weapon> c = a ? a.Shown(args[0]) : null;
		if (c == showing) return;
		showing = c;
		if (!c) { sprite = GetSpriteIndex('TNT1'); frame = 0; return; }
		State st = GetDefaultByType(c).SpawnState;
		if (st) { sprite = st.sprite; frame = st.Frame; }
	}
}

// A place on the rack in the way out: the same; passing within Map34Arms.RACK_REACH of it gives everything back.
class Map34ArmsRack : Map34ArmsShelf {}

// The plate TEST WING. NO ARMS PAST THIS DOOR. (gfx_borrowed.arms_plate), on the wall over the hatch.
class Map34ArmsPlate : Actor
{
	Default { Radius 8; Height 16; +NOGRAVITY +WALLSPRITE +NOBLOCKMAP +DONTTHRUST +NOTELEPORT +NOINTERACTION }
	States { Spawn: AJKW A -1; Stop; }
}

class Map34Test : EventHandler
{
	const OFF = 8192;
	const FOOT = 8;             // on foot: a walk
	const RUN = 16;             // running
	const LEVER2 = 240;         // room 2: go 1's throw
	const T1 = 280;             // room 3: go 1's two throws (NOW is so at once: a walk over bridge 2 apart is enough)
	const T2 = 385;
	const SEIZED2 = 6031;       // the seized levers' things
	const SEIZED3 = 6032;
	// the labs' rooms here (tools/map_borrowed.py): where each stands, its floor, its fight
	const SPEC_X = 192;
	const SPEC_Y = 3696;
	const RIG_X = 1536;
	const RIG_Y = 4384;
	const RIG_Z = -192;
	const END_X = 4224;
	const END_Y = 5056;
	const END_Z = -256;
	int tic, checks, fails, step, stage;
	AjarTimeHandler th;
	AjarThenHandler tn;
	AjarHandler h;
	AjarThenCause c2, c3;
	Map34Arms arms;
	SpecTest spec;
	RigTest rig;
	EndTest endt;
	double holdA;
	Vector2 startAt;
	int legKey, legNow, legAt;
	bool seen, mortal;
	int pdxSeen, pdxAt, doneAt, shimmersAt;
	int armedNotFist, armedLooks, stageAt, wayOutAt;
	bool exitUsed;

	int Mode() { return CVar.GetCVar("ajar_autotest").GetInt(); }

	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	// the last line of a mode (with the labs' tests' checks it drove)
	bool summed;
	void Sum()
	{
		if (summed) return;
		summed = true;
		int c = checks + (spec ? spec.checks : 0) + (rig ? rig.checks : 0) + (endt ? endt.checks : 0);
		int f = fails + (spec ? spec.fails : 0) + (rig ? rig.fails : 0) + (endt ? endt.fails : 0);
		Info(String.Format("checks %d, failed %d (the level's %d, failed %d; the specimen's %d, the rig's %d, the end's %d)", c, f, checks, fails,
			spec ? spec.checks : 0, rig ? rig.checks : 0, endt ? endt.checks : 0));
	}

	double FZ(double x, double y) { Sector s = level.PointInSector((x, y)); return s.floorplane.ZAtPoint(s.centerspot); }
	double CZ(double x, double y) { Sector s = level.PointInSector((x, y)); return s.ceilingplane.ZAtPoint(s.centerspot); }
	double Bridge(int n) { return FZ(256, 1776 + (n - 1) * 640); }
	double BridgeT(int n) { return FZ(256, OFF + 1776 + (n - 1) * 640); }
	bool InThen(Actor a) { return a && tn && tn.when && tn.when.InThen(a.pos.xy); }
	bool Near(double a, double b) { return abs(a - b) < 0.5; }

	void Go(Actor mo, double x, double y, double ang)
	{
		mo.SetOrigin((x, y, FZ(x, y)), false);
		mo.angle = ang;
		mo.pitch = 0;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
	}

	// On foot towards p: true (and standing) once there. Through a portal: a p beyond it.
	bool To(Actor mo, Vector2 p, double speed = FOOT)
	{
		Vector2 d = p - mo.pos.xy;
		double n = d.Length();
		if (n <= speed) { mo.vel.xy = (0, 0); return true; }
		mo.angle = VectorAngle(d.x, d.y);
		mo.vel.xy = d / n * speed;
		return false;
	}
	// the legs of this go's walk (by the test's own tic): Leg(n) while leg n is the one; Next() on to the next
	bool Leg(int n, int key)
	{
		if (key != legKey) { legKey = key; legNow = 0; legAt = tic; }
		return legNow == n;
	}
	void Next() { legNow++; legAt = tic; }
	void Leg2(Actor mo, int n, int key, Vector2 p, double speed = FOOT) { if (Leg(n, key) && To(mo, p, speed)) Next(); }
	int Since() { return tic - legAt; }

	// a real USE: the engine's own, looking where the player looks
	void PressUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.usedown = false;
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}

	int Room() { return th.goes ? th.fight : 0; }
	int GoNum() { return th.goes ? th.takes.Size() : 0; }
	AjarGhost Self(int i) { return i < th.ghosts.Size() ? th.ghosts[i] : null; }
	string Said() { return h.said; }
	bool SaidStarts(string s) { return h.said.IndexOf(s) == 0; }
	bool SaidHas(string s) { return h.said.IndexOf(s) >= 0; }

	bool Nailed(int a, int b)
	{
		AjarFrame f = h.FindFrame(a), g = h.FindFrame(b);
		return f && g && f.door && g.door && f.door.nailer && g.door.nailer && f.door.IsClocked() && g.door.IsClocked();
	}

	// the seized lever NOW (its thing's tid): the picture its line shows, and how often it was tried
	string SeizedTex(int tid)
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.special == 130 && l.args[0] == tid && l.sidedef[0]) return TexMan.GetName(l.sidedef[0].GetTexture(Side.mid));
		}
		return "none";
	}
	int SeizedUses(int tid)
	{
		let it = level.CreateActorIterator(tid, "AjarThenSeized");
		let s = AjarThenSeized(it.Next());
		return s ? s.uses : -1;
	}

	// a pickup of the class lying in the level (not in anybody's hands)
	bool Lying(class<Inventory> c)
	{
		let it = ThinkerIterator.Create(c);
		Inventory i;
		while (i = Inventory(it.Next())) if (!i.owner) return true;
		return false;
	}

	// --- his arms ------------------------------------------------------------------------------------------------
	// what he carries but the fist (weapons, and ammunition above 0)
	int Carried(PlayerPawn mo)
	{
		int n = 0;
		for (Inventory i = mo.Inv; i; i = i.Inv) if ((i is "Weapon" && !(i is "Fist")) || (i is "Ammo" && i.Amount > 0)) n++;
		return n;
	}
	bool FistOnly(PlayerPawn mo)
	{
		return !Carried(mo) && mo.FindInventory("Fist") && (mo.player.ReadyWeapon is "Fist" || mo.player.PendingWeapon is "Fist");
	}
	string ArmsSaid(PlayerPawn mo)
	{
		string s = "";
		for (Inventory i = mo.Inv; i; i = i.Inv) if (i is "Weapon" || i is "Ammo") s.AppendFormat("%s%s %d", s == "" ? "" : ", ", i.GetClassName(), i.Amount);
		return String.Format("%s; in hand %s, coming %s; health %d armour %d", s, mo.player.ReadyWeapon ? mo.player.ReadyWeapon.GetClassName() : 'none',
			mo.player.PendingWeapon && mo.player.PendingWeapon != WP_NOCHANGE ? mo.player.PendingWeapon.GetClassName() : 'none', mo.health, Map34Arms.ArmorOf(mo));
	}
	// what the shelves (or the rack) show, place by place
	string Shelves(class<Actor> kind)
	{
		string s = "";
		let it = ThinkerIterator.Create(kind);
		Map34ArmsShelf a;
		while (a = Map34ArmsShelf(it.Next()))
			if (a.GetClass() == kind && a.showing) s.AppendFormat(" %d:%s", a.args[0], a.showing.GetClassName());
		return s;
	}

	// The tests' own arms before the level takes them (MODE 3, 4, 10, 11 and 1; MODE 9: Outfit): a shotgun in his hands, its shells, the
	// pistol start's pistol and bullets, and green armour, so that what is taken and given back is more than a pistol
	override void PlayerEntered(PlayerEvent e)
	{
		int mode = Mode();
		if (!(level.mapname ~== "MAP34") || (mode != 1 && mode != 3 && mode != 4 && mode != 9 && mode != 10 && mode != 11)) return;
		let mo = players[e.PlayerNumber].mo;
		if (!mo) return;
		if (mode == 9) { Outfit(PlayerPawn(mo), 0); return; }
		mo.GiveInventory("Shotgun", 1);
		let sh = mo.FindInventory("Shell");
		if (sh) sh.Amount = 17;
		mo.GiveInventory("GreenArmor", 1);
		let w = Weapon(mo.FindInventory("Shotgun"));
		if (w) { mo.player.ReadyWeapon = w; mo.player.PendingWeapon = WP_NOCHANGE; }
	}

	override void WorldUnloaded(WorldEvent e)
	{
		int mode = Mode();
		if (!mode || !(level.mapname ~== "MAP34")) return;
		if (mode >= 8 && !(mode == 10 && stage == 9)) return;       // (a game loaded: the level goes on)
		if (mode == 10) CVar.FindCVar("ajar_done").SetInt(1);
		if (mode == 4 || mode == 10) Check("levelLeftForMAP26", e.NextMap ~== "MAP26" && stage == 9 && arms && arms.given, String.Format("next %s stage %d", e.NextMap, stage));
		Sum();
		CVar.FindCVar("ajar_autotest").SetInt(0);       // the next level is not to take the test up
	}

	override void WorldTick()
	{
		int mode = Mode();
		if (!mode || !(level.mapname ~== "MAP34")) return;
		if (level.totaltime > level.maptime + 10) return;
		th = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
		tn = AjarThenHandler.Get();
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!mo || !th || !tn || !h) return;
		if (!arms) arms = Map34Arms.Get();
		if (!spec)
		{
			spec = SpecTest(EventHandler.Find("SpecTest"));
			rig = RigTest(EventHandler.Find("RigTest"));
			endt = EndTest(EventHandler.Find("EndTest"));
			if (spec) { spec.o = (SPEC_X, SPEC_Y); spec.offY = OFF; spec.fightNo = 4; }
			if (rig) { rig.o = (RIG_X, RIG_Y); rig.offY = OFF; rig.thenLine = 6144; rig.oz = RIG_Z; rig.fight = 5; rig.causeA = 51; rig.tagS = 55; rig.tagX = 56; rig.tagWay = 57; }
			if (endt) { endt.o = (END_X, END_Y); endt.oz = END_Z; endt.redFrame = 106; }
		}
		if (!arms || !spec || !rig || !endt) return;
		if (!c2) c2 = tn.FindCause(31);
		if (!c3) c3 = tn.FindCause(32);
		int t = tic++;
		if (!live && t > 0) { loads++; Loaded(mo, mode); }          // a saved game has just been loaded
		live = true;
		if (!th.paradox) { if (mortal) mo.player.cheats &= ~CF_GODMODE; else mo.player.cheats |= CF_GODMODE; }
		if (t % 35 == 0)
			Console.Printf("AJARTEST t=%d pos=(%d,%d,%d) %s room=%d go=%d ot=%d at=%d selves=%d causes=%d,%d bridges=%d,%d,%d THEN %d,%d,%d paradox=%d health=%d stage=%d",
				t, mo.pos.x, mo.pos.y, mo.pos.z, InThen(mo) ? "THEN" : "NOW", Room(), GoNum(), th.ot, th.at, th.GhostsHere(),
				c2 ? c2.setting : -1, c3 ? c3.setting : -1, Bridge(1), Bridge(2), Bridge(3), BridgeT(1), BridgeT(2), BridgeT(3),
				th.paradoxes, mo.health, stage);
		if (th.paradox && !pdxSeen) { pdxSeen = t; pdxAt = th.ot; Info(String.Format("the universe ended at t=%d ot=%d go=%d copy=%d", t, th.ot, th.takes.Size(), th.paradoxCopy)); }
		if (mode == 1) Views(mo, t);
		else if (mode == 3) Walkthrough(mo, t);
		else if (mode == 4) TheEnd(mo, t);
		else if (mode == 5) Alone(mo, t);
		else if (mode == 6) EarlyThrow(mo, t);
		else if (mode == 7) ThenUnder(mo, t);
		else if (mode == 8) Stray(mo, t);
		else if (mode == 9) OtherArms(mo, t);
		else if (mode == 10) WalkLoadEnd(mo, t);
		else if (mode == 11) WayDownLoad(mo, t);
		Note(mo);
	}

	// ======================================================================================
	// MODE 3: the walk
	void Walkthrough(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot, key = r * 10 + g;
		if (th.paradox)
		{
			if (t == pdxSeen) { Check("noParadoxOnTheWay", false, String.Format("room %d go %d ot %d why \"%s\"", r, g, o, th.paradoxWhy)); Sum(); }
			return;
		}
		if (t == 0) startAt = mo.pos.xy;
		if (t == 3)
		{
			Check("startsInRoom2NoWeaponsAbout", r == 2 && g == 1 && abs(startAt.x - 256) < 1 && abs(startAt.y - 64) < 1 && !Lying("Weapon") && !Lying("Ammo"),
				String.Format("room %d go %d started at (%d,%d)", r, g, startAt.x, startAt.y));
			ArmsTaken(mo);
		}
		if (t == 4) Check("armsWordsSaid", SaidStarts(Map34Arms.WORDS_IN), Said());
		if (t == 5) Check("theShelvesShowWhatHeCarried", Shelves("Map34ArmsShelf") == " 0:Pistol 1:Shotgun" && Shelves("Map34ArmsRack") == " 0:Pistol 1:Shotgun",
			String.Format("shelf%s; rack%s", Shelves("Map34ArmsShelf"), Shelves("Map34ArmsRack")));
		if (t == 6) Check("thePlateOverTheHatch", Plate(), "");
		if (stage < 9 && t > 3 && t % 35 == 0) { armedLooks++; if (!FistOnly(mo)) { armedNotFist++; Info("not the fist only: " .. ArmsSaid(mo)); } }
		// --- room 2, go 1: THEN through the doorway to the lever, thrown by USE at LEVER2; out by N THEN's time door
		if (r == 2 && g == 1)
		{
			if (o == 5) Check("room2Begun", c2.setting == 0 && FZ(256, 672) == 0 && FZ(256, OFF + 672) == 0 && CZ(256, 1160) == 0 && CZ(256, OFF + 1160) == 0
				&& Nailed(102, 122) && SeizedTex(SEIZED2) == "AJ34RU" && c2.user_snapnow == 1,
				String.Format("bridge %d THEN %d, gate %d THEN %d, lever NOW %s", FZ(256, 672), FZ(256, OFF + 672), CZ(256, 1160), CZ(256, OFF + 1160), SeizedTex(SEIZED2)));
			Leg2(mo, 0, key, (440, 224));
			if (Leg(1, key) && (!InThen(mo) ? To(mo, (600, 224)) : true)) Next();
			Leg2(mo, 2, key, (440, OFF + 224));
			if (Leg(3, key) && To(mo, (480, OFF + 296)))
			{
				Check("r2go1AtTheLeverOnFoot", o < LEVER2 - 60, String.Format("ot %d", o));
				mo.angle = 0;
				Next();
			}
			if (o == LEVER2) { mo.angle = 0; shimmersAt = tn.shimmers; PressUse(mo); }
			if (o == LEVER2 + 1)
			{
				Check("r2go1ThrewByUse", c2.setting == 1 && th.logs[0].cTic.Size() == 1 && th.logs[0].cTic[0] == LEVER2
					&& SaidStarts("The lever is thrown at 0:06 of this go."), Said());
				Check("r2nowAtOnceThenMoving", Near(FZ(256, 672), -96) && Near(CZ(256, 1160), 128) && FZ(256, OFF + 672) > -6 && CZ(256, OFF + 1160) < 6
					&& tn.shimmers == shimmersAt,
					String.Format("NOW bridge %d gate %d, THEN bridge %d gate %d, shimmers %d (none: the player is THEN)", FZ(256, 672), CZ(256, 1160), FZ(256, OFF + 672), CZ(256, OFF + 1160), tn.shimmers - shimmersAt));
			}
			if (o == LEVER2 + 2) Check("r2seizedLeverFollows", SeizedTex(SEIZED2) == "AJ34RUN", SeizedTex(SEIZED2));
			if (o == LEVER2 + 33) Check("r2thenBridgeMovingInFront", FZ(256, OFF + 672) < -30 && FZ(256, OFF + 672) > -66, String.Format("THEN bridge %d", FZ(256, OFF + 672)));
			if (o == LEVER2 + 66) Check("r2thenArrivedIn64", Near(FZ(256, OFF + 672), -96) && CZ(256, OFF + 1160) >= 127.5,
				String.Format("THEN bridge %d gate %d", FZ(256, OFF + 672), CZ(256, OFF + 1160)));
			if (o > LEVER2 + 66 && Leg(4, key) && To(mo, (-40, OFF + 256))) Next();
		}
		// --- room 2, go 2: out of the box; the earlier self seen through the doorway; across P before the throw
		if (r == 2 && g == 2)
		{
			AjarGhost e = Self(0);
			if (o == 2)
			{
				doneAt = th.pdxDone;
				Check("r2backAtGo2", th.at == 1 && c2.setting == 0 && FZ(256, 672) == 0 && FZ(256, OFF + 672) == 0 && CZ(256, 1160) == 0 && CZ(256, OFF + 1160) == 0
					&& th.GhostsHere() == 1 && SeizedTex(SEIZED2) == "AJ34RU", SeizedTex(SEIZED2));
			}
			if (o >= 3) Leg2(mo, 0, key, (100, 224));
			if (Leg(1, key))
			{
				mo.angle = 0;
				FLineTraceData ld;
				mo.LineTrace(0, 1200, 0, 0, 32, data: ld);
				if (e && ld.HitType == TRACE_HitActor && ld.HitActor == e && InThen(e)) seen = true;
				if (o == 70) { Check("r2earlierSelfSeenThroughTheDoorway", seen); Next(); }
			}
			Leg2(mo, 2, key, (256, 470));
			if (Leg(3, key) && To(mo, (256, 1100)))
			{
				Check("r2go2CrossedBeforeTheThrow", o < LEVER2 && abs(mo.pos.z) < 1 && c2.setting == 0, String.Format("ot %d", o));
				Next();
			}
			if (o == LEVER2) shimmersAt = tn.shimmers;
			if (o == LEVER2 + 1)
				Check("r2earlierSelfThrowsNowAtOnceWithAShimmer", c2.setting == 1 && th.pdxDone == doneAt + 1 && Near(FZ(256, 672), -96) && Near(CZ(256, 1160), 128)
					&& FZ(256, OFF + 672) > -6 && tn.shimmers == shimmersAt + 1 && level.maptime - tn.shimmerAt <= 2 && !InThen(mo),
					String.Format("NOW bridge %d gate %d, THEN bridge %d, shimmers +%d", FZ(256, 672), CZ(256, 1160), FZ(256, OFF + 672), tn.shimmers - shimmersAt));
			if (o == LEVER2 + 70) Check("r2gateOpenBridgeGone", CZ(256, 1160) >= 127 && FZ(256, 672) <= -95 && mo.pos.y > 1000);
			if (o > LEVER2 + 71 && Leg(4, key)) To(mo, (256, 1420));
		}
		// --- room 3, go 1: over bridge 1, the seized lever NOW tried, THEN through the doorway, the lever by USE at T1 and T2, out THEN
		if (r == 3 && g == 1)
		{
			if (o == 5) Check("room3Begun", th.won.Find(2) < th.won.Size() && c3.setting == 0 && Bridge(1) == -64 && Bridge(2) == -160 && Bridge(3) == -64
				&& BridgeT(1) == -64 && BridgeT(2) == -160 && BridgeT(3) == -64 && Nailed(103, 123) && SeizedTex(SEIZED3) == "AJ34RU",
				String.Format("bridges %d %d %d THEN %d %d %d", Bridge(1), Bridge(2), Bridge(3), BridgeT(1), BridgeT(2), BridgeT(3)));
			Leg2(mo, 0, key, (256, 1580));
			Leg2(mo, 1, key, (256, 2000));
			if (Leg(2, key) && To(mo, (470, 2168))) { mo.angle = 0; PressUse(mo); Next(); }
			if (Leg(3, key) && Since() == 2)
			{
				Check("r3seizedLeverNowSaysItsLine", c3.setting == 0 && Said() == "Seized with rust. It has not moved in years." && SeizedUses(SEIZED3) == 1
					&& Bridge(1) == -64 && !InThen(mo), Said());
				Next();
			}
			Leg2(mo, 4, key, (440, 2096));
			if (Leg(5, key) && (!InThen(mo) ? To(mo, (600, 2096)) : true)) Next();
			Leg2(mo, 6, key, (440, OFF + 2096));
			if (Leg(7, key) && To(mo, (480, OFF + 2168)))
			{
				Check("r3go1AtTheLeverOnFoot", o < T1 - 40 && InThen(mo), String.Format("ot %d", o));
				mo.angle = 0;
				Next();
			}
			if (o == T1 || o == T2) { mo.angle = 0; PressUse(mo); }
			if (o == T1 + 1)
			{
				Check("r3firstThrowByUse", c3.setting == 1 && SaidStarts("The lever is thrown at 0:08 of this go."), Said());
				Check("r3nowAtOnceThenNotYet", Near(Bridge(1), -160) && Near(Bridge(2), -64) && Near(Bridge(3), -160) && BridgeT(1) > -70 && BridgeT(2) < -154 && BridgeT(3) > -70,
					String.Format("bridges %d %d %d THEN %d %d %d", Bridge(1), Bridge(2), Bridge(3), BridgeT(1), BridgeT(2), BridgeT(3)));
			}
			if (o == T1 + 2) Check("r3seizedLeverFollows", SeizedTex(SEIZED3) == "AJ34RUN", SeizedTex(SEIZED3));
			if (o == T1 + 33) Check("r3thenBridgesMovingInFront", BridgeT(1) < -100 && BridgeT(1) > -125 && BridgeT(2) > -125 && BridgeT(2) < -100,
				String.Format("THEN %d %d %d", BridgeT(1), BridgeT(2), BridgeT(3)));
			if (o == T1 + 66) Check("r3thenArrivedIn64", Near(BridgeT(1), -160) && Near(BridgeT(2), -64) && Near(BridgeT(3), -160),
				String.Format("THEN %d %d %d", BridgeT(1), BridgeT(2), BridgeT(3)));
			if (o == T2 + 1) Check("r3secondThrowPutsItBack", c3.setting == 0 && th.logs[0].cTic.Size() == 2 && SaidStarts("The lever is thrown at 0:11 of this go.")
				&& Near(Bridge(1), -64) && Near(Bridge(2), -160) && Near(Bridge(3), -64), Said());
			if (o == T2 + 2) Check("r3seizedLeverBack", SeizedTex(SEIZED3) == "AJ34RU", SeizedTex(SEIZED3));
			if (o > T2 + 2 && Leg(8, key) && To(mo, (-40, OFF + 2096))) Next();
		}
		// --- room 3, go 2: bridge 1 before T1, bridge 2 between the throws, bridge 3 after
		if (r == 3 && g == 2)
		{
			AjarGhost e = Self(0);
			if (o == 2)
			{
				doneAt = th.pdxDone;
				Check("r3backAtGo2", th.at == 1 && c3.setting == 0 && Bridge(1) == -64 && Bridge(2) == -160 && Bridge(3) == -64 && BridgeT(1) == -64 && th.GhostsHere() == 1
					&& th.logs[0].cTic.Size() == 2);
			}
			if (o >= 3) Leg2(mo, 0, key, (100, 1456));
			Leg2(mo, 1, key, (256, 1560));
			if (Leg(2, key) && o >= 170) Next();                // behind its earlier self, which is THEN by now
			if (Leg(3, key) && To(mo, (256, 2200)))
			{
				Check("r3go2OnIsland1BeforeT1", o < T1 && c3.setting == 0 && abs(mo.pos.z + 64) < 1 && e && InThen(e), String.Format("ot %d", o));
				Next();
			}
			if (o == T1) shimmersAt = tn.shimmers;
			if (o == T1 + 1) Check("r3selfThrowsAtT1NowAtOnceShimmer", c3.setting == 1 && th.pdxDone == doneAt + 1 && Near(Bridge(2), -64) && tn.shimmers == shimmersAt + 1,
				String.Format("bridge 2 %d shimmers +%d", Bridge(2), tn.shimmers - shimmersAt));
			if (Leg(4, key) && o > T1 && Bridge(2) >= -64.5) Next();
			if (Leg(5, key) && To(mo, (256, 2650)))
			{
				Check("r3go2OnIsland2BeforeT2", o > T1 && o < T2 && c3.setting == 1 && abs(mo.pos.z + 64) < 1, String.Format("ot %d", o));
				Next();
			}
			if (o == T2 + 1) Check("r3selfThrowsAtT2", c3.setting == 0 && th.pdxDone == doneAt + 2 && !th.pdxMimes && Near(Bridge(3), -64));
			if (Leg(6, key) && o > T2 && Bridge(3) >= -64.5) Next();
			if (Leg(7, key) && To(mo, (256, 3300)))
			{
				Check("r3go2OnTheFarSide", o > T2 && abs(mo.pos.z + 64) < 1 && !th.paradox, String.Format("ot %d z %d", o, mo.pos.z));
				Next();
			}
			if (Leg(8, key)) To(mo, (256, 3760));
		}
		// --- after room 3: the specimen (the lab's MODE 3 at its place), the passage, the rig, the passage, the end's drop
		if (stage == 0 && r == 4) { stage = 1; stageAt = t; Info(String.Format("the specimen begins at t=%d", t)); }
		if (stage == 1)
		{
			if (r == 4) spec.Drive(mo);
			else if (spec.through)
			{
				Check("specimenLeftByW2", th.won.Find(4) < th.won.Size() && mo.pos.y > SPEC_Y + 1648 && FistOnly(mo),
					String.Format("at (%d,%d) after %d tics", mo.pos.x, mo.pos.y, t - stageAt));
				stage = 2; stageAt = t;
			}
		}
		if (stage == 2)
		{
			Leg2(mo, 0, 200, (640, 5408));
			if (Leg(1, 200) && To(mo, (RIG_X + 48, 5408))) Next();
			if (r == 5) { stage = 3; stageAt = t; Info(String.Format("the rig begins at t=%d", t)); }
		}
		if (stage == 3)
		{
			if (!rig.said1) rig.Drive(mo);
			else
			{
				Check("rigLeftByW", th.won.Find(5) < th.won.Size() && r == 0 && mo.pos.x > RIG_X + 1408, String.Format("at (%d,%d) after %d tics", mo.pos.x, mo.pos.y, t - stageAt));
				stage = 4; stageAt = t;
			}
		}
		if (stage == 4)
		{
			Leg2(mo, 0, 400, (3088, 5376));
			Leg2(mo, 1, 400, (3088, 4864));
			// the rig over and left: its way on has shut behind him, for good, and he is on its far side
			if (Leg(2, 400) && Since() == 0)
				Check("rigWayShutBehindHim", rig.way && rig.way.sealed && rig.way.IsShut() && !th.CrewWayOpen(57) && rig.way.Past(mo) > 0 && mo.pos.x > RIG_X + 1424,
					String.Format("at (%d,%d), way %.2f behind %d sealed %d", mo.pos.x, mo.pos.y, rig.way ? rig.way.Opened() : -1, rig.way && rig.way.behind, rig.way && rig.way.sealed));
			Leg2(mo, 2, 400, (END_X - 160, 4864));
			if (Leg(3, 400) && Since() == 0) megaBefore = MegaInHall();
			Leg2(mo, 3, 400, (END_X + 48, END_Y - 140));
			Leg2(mo, 4, 400, (END_X + 48, END_Y - 20));
			if (Leg(5, 400) && To(mo, (END_X + 48, END_Y + 48))) Next();
			if (Leg(6, 400) && Since() >= 10)
			{
				Check("intoTheEndsHallTheFistOnlyAllTheWay", armedNotFist == 0 && armedLooks > 100 && FistOnly(mo),
					String.Format("looked %d times, not the fist only %d; %s", armedLooks, armedNotFist, ArmsSaid(mo)));
				// (taken, or left lying for later when he comes full: the specimen's megasphere has made him 200 and 200)
				Check("theMegasphereThere", megaBefore == 1 && (MegaInHall() == 0 || (mo.health >= 200 && Map34Arms.ArmorOf(mo) >= 200)) && abs(mo.pos.z - END_Z) < 1,
					String.Format("megaspheres in the hall %d, then %d; %s", megaBefore, MegaInHall(), ArmsSaid(mo)));
				Check("theGameSavedAsHeLands", arms.saved && arms.savedAt > stageAt, String.Format("saved %d at %d", arms.saved, arms.savedAt));
				Next();
				stage = 5;
				if (Mode() == 3) Sum();
			}
		}
	}

	// the arms taken at the start (the tests gave him a shotgun in his hands, 17 shells, green armour; the pistol start
	// gave the pistol and 50 bullets)
	void ArmsTaken(PlayerPawn mo)
	{
		string kept = "";
		for (int i = 0; i < arms.weapons.Size(); i++) kept.AppendFormat(" %s", arms.weapons[i].GetClassName());
		for (int i = 0; i < arms.ammoKept.Size(); i++) kept.AppendFormat(" %s %d", arms.ammoKept[i].GetClassName(), arms.ammoAmt[i]);
		class<Ammo> cc = "Clip", sc = "Shell";
		int clip = arms.ammoKept.Find(cc), shell = arms.ammoKept.Find(sc);
		Check("armsTakenTheFistInHand", arms.taken && FistOnly(mo) && kept.IndexOf(" Pistol Shotgun") == 0 && arms.held == "Shotgun"
			&& clip < arms.ammoKept.Size() && arms.ammoAmt[clip] == 50 && shell < arms.ammoKept.Size() && arms.ammoAmt[shell] == 17
			&& arms.healthAtTake == arms.healthAfterTake && arms.armorAtTake == arms.armorAfterTake && Map34Arms.ArmorOf(mo) == 100,
			String.Format("kept%s, in hand %s; %s", kept, arms.held ? arms.held.GetClassName() : 'none', ArmsSaid(mo)));
	}
	// ... and given back at the rack
	void ArmsBack(PlayerPawn mo)
	{
		let w = mo.player.PendingWeapon && mo.player.PendingWeapon != WP_NOCHANGE ? mo.player.PendingWeapon : mo.player.ReadyWeapon;
		Check("armsBackAsHeLeftThem", arms.given && mo.FindInventory("Pistol") && mo.FindInventory("Shotgun") && mo.CountInv("Clip") == 50 && mo.CountInv("Shell") == 17
			&& w is "Shotgun" && arms.healthAtGive == arms.healthAfterGive && arms.armorAtGive == arms.armorAfterGive && SaidStarts(Map34Arms.WORDS_OUT),
			String.Format("%s; said \"%s\"", ArmsSaid(mo), Said()));
	}
	int megaBefore;
	int MegaInHall()
	{
		int n = 0;
		let it = ThinkerIterator.Create("Megasphere");
		Inventory i;
		while (i = Inventory(it.Next()))
			if (!i.owner && i.pos.x > END_X && i.pos.x < END_X + 1280 && i.pos.y > END_Y && i.pos.y < END_Y + 512) n++;
		return n;
	}
	bool Plate()
	{
		let it = ThinkerIterator.Create("Map34ArmsPlate");
		Actor a;
		while (a = Actor(it.Next())) if ((a.pos.xy - (256, 1)).Length() < 1 && a.sprite == Actor.GetSpriteIndex('AJKW')) return true;
		return false;
	}

	// ======================================================================================
	// MODE 4: the end, from its start room to the exit (the lab's MODE 4 run, once, at its place); mortal
	void TheEnd(PlayerPawn mo, int t)
	{
		if (t == 3) { ArmsTaken(mo); Go(mo, END_X - 160, END_Y - 160, 0); mortal = true; stage = 1; stageAt = t; }
		if (t < 4) return;
		if (stage == 1)
		{
			endt.DriveRun(mo);
			if (endt.drivenDone)
			{
				Check("theEndSolvedDOpen", endt.door.unlatched && mo.health > 0, String.Format("after %.1f s, health %d", (t - stageAt) / 35., mo.health));
				stage = 2; stageAt = t;
				endt.Keys();
			}
			else if (endt.drivenFailed)
			{
				Check("theEndSolvedDOpen", false, "the run failed: " .. endt.failSaid);
				stage = 8;
				Sum();
			}
		}
		if (stage == 2)
		{
			Leg2(mo, 0, 20, (END_X + 1120, END_Y + 40));
			Leg2(mo, 1, 20, (END_X + 1120, END_Y - 60));
			if (Leg(2, 20) && (To(mo, (END_X + 1120, END_Y - 300)) || arms.given))
			{
				Check("noArmsBeforeTheRack", arms.givenAt >= stageAt && mo.pos.y < END_Y - 32, String.Format("given at %d, at (%d,%d)", arms.givenAt, mo.pos.x, mo.pos.y));
				Next();
			}
			if (Leg(3, 20) && Since() == 2)
			{
				ArmsBack(mo);
				Check("theRackEmpty", Shelves("Map34ArmsRack") == "" && Shelves("Map34ArmsShelf") == "", String.Format("rack%s shelf%s", Shelves("Map34ArmsRack"), Shelves("Map34ArmsShelf")));
				Next();
			}
			Leg2(mo, 4, 20, (END_X + 1120, END_Y - 340));
			if (Leg(5, 20)) { mo.angle = 270; PressUse(mo); Next(); }
			if (Leg(6, 20) && (CZ(END_X + 1120, END_Y - 384) > END_Z + 64 || Since() > 140))
			{
				Check("doomsExitDoorOpensByUse", CZ(END_X + 1120, END_Y - 384) > END_Z + 64, String.Format("its leaf at %d", CZ(END_X + 1120, END_Y - 384)));
				stage = 9;
				Next();
			}
		}
		if (stage == 9) To(mo, (END_X + 1120, END_Y - 560));
	}

	// ======================================================================================
	// MODE 6 (the second version's MODE 4): room 3: go 1 crosses bridge 1 late; go 2 throws the lever before it has
	void EarlyThrow(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot, key = r * 10 + g;
		if (t == 3) Go(mo, 400, 1400, 90);
		if (th.paradox)
		{
			if (t == pdxSeen + 5)
				Check("throwBeforeTheSelfCrossedEndsIt", th.paradoxes == 1 && th.paradoxCopy == 1 && th.takes.Size() == 2 && InThen(mo)
					&& th.paradoxAt.x > 192 - 16 && th.paradoxAt.x < 320 + 16 && th.paradoxAt.y > 1616 - 24 && th.paradoxAt.y < 1700
					&& pdxAt > 300 && Bridge(1) < -150 && mo.health <= 0
					&& th.paradoxWhy.IndexOf("You changed the past") == 0 && th.paradoxWhy.IndexOf("This timeline cannot be.") > 0,
					String.Format("ot %d at (%d,%d) bridge 1 %d why \"%s\"", pdxAt, th.paradoxAt.x, th.paradoxAt.y, Bridge(1), th.paradoxWhy));
			if (t == pdxSeen + 6) Sum();
			return;
		}
		if (r == 3 && g == 1)
		{
			if (o >= 300 && Leg(0, key) && To(mo, (256, 1580))) Next();
			Leg2(mo, 1, key, (256, 2000));
			Leg2(mo, 2, key, (100, 2096));
			if (Leg(3, key)) To(mo, (-40, 2096));                  // out by island 1's time door
		}
		if (r == 3 && g == 2)
		{
			AjarGhost e = Self(0);
			if (o >= 3) Leg2(mo, 0, key, (100, 1456));
			Leg2(mo, 1, key, (256, 1580));
			Leg2(mo, 2, key, (256, 2000));
			Leg2(mo, 3, key, (440, 2096));
			if (Leg(4, key) && (!InThen(mo) ? To(mo, (600, 2096)) : true)) Next();
			Leg2(mo, 5, key, (440, OFF + 2096));
			if (Leg(6, key) && To(mo, (480, OFF + 2168)))
			{
				mo.angle = 0;
				Check("go2AtTheLeverBeforeTheSelfCrossed", e && e.pos.y < 1600 && o < 250, e ? String.Format("ot %d, go 1's self at (%d,%d)", o, e.pos.x, e.pos.y) : "no self");
				PressUse(mo);
				Next();
			}
			if (Leg(7, key) && Since() == 1) { Check("thrownEarlyNowAtOnce", c3.setting == 1 && Near(Bridge(1), -160)); Next(); }
			if (o == 600) { Check("throwBeforeTheSelfCrossedEndsIt", false, "no end"); Sum(); }
		}
	}

	// ======================================================================================
	// MODE 5: room 3 in one body: no further than island 2
	void Alone(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot, key = r * 10 + g;
		if (t == 3) Go(mo, 256, 1400, 90);
		if (r != 3 || g != 1) return;
		Leg2(mo, 0, key, (256, 2000));
		Leg2(mo, 1, key, (440, 2096));
		if (Leg(2, key) && (!InThen(mo) ? To(mo, (600, 2096)) : true)) Next();
		Leg2(mo, 3, key, (440, OFF + 2096));
		if (Leg(4, key) && To(mo, (480, OFF + 2168))) { mo.angle = 0; PressUse(mo); Next(); }
		if (Leg(5, key) && Since() == 1)
		{
			Check("aloneThrownNowAtOnce", c3.setting == 1 && Near(Bridge(1), -160) && Near(Bridge(2), -64) && Near(Bridge(3), -160),
				String.Format("bridges %d %d %d", Bridge(1), Bridge(2), Bridge(3)));
			Next();
		}
		Leg2(mo, 6, key, (440, OFF + 2096));
		if (Leg(7, key) && (InThen(mo) ? To(mo, (600, OFF + 2096)) : true)) Next();     // back through the doorway
		Leg2(mo, 8, key, (256, 2200));
		Leg2(mo, 9, key, (256, 2850));
		if (Leg(10, key))
		{
			Check("aloneOnIsland2", abs(mo.pos.z + 64) < 1 && mo.pos.y > 2576 && Bridge(3) < -150 && !InThen(mo), String.Format("at (%d,%d,%d)", mo.pos.x, mo.pos.y, mo.pos.z));
			Next();
		}
		if (Leg(11, key) && (To(mo, (256, 3300)) || Since() >= 150))
		{
			Check("aloneNoFurtherThanIsland2", mo.pos.y < 3216 && mo.pos.z < -150 && c3.setting == 1 && !th.paradox,
				String.Format("at (%d,%d,%d)", mo.pos.x, mo.pos.y, mo.pos.z));
			Next();
			Sum();
		}
	}

	// ======================================================================================
	// MODE 7: room 3 THEN: an earlier self on bridge 1 THEN when a later go throws the lever
	void ThenUnder(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot, key = r * 10 + g;
		if (t == 3) Go(mo, 256, 1400, 90);
		if (th.paradox)
		{
			if (t == pdxSeen + 5)
				Check("thenBridgeGoneUnderTheSelfEndsIt", th.paradoxes == 1 && th.paradoxCopy == 1 && th.takes.Size() == 2 && InThen(mo)
					&& tn.when.InThen(th.paradoxAt.xy) && th.paradoxAt.x > 192 - 16 && th.paradoxAt.x < 320 + 16
					&& th.paradoxAt.y > OFF + 1616 && th.paradoxAt.y < OFF + 1936 && pdxAt > 300 && pdxAt < 340 && BridgeT(1) < -64 - 24
					&& th.paradoxWhy.IndexOf("You changed the past") == 0 && mo.health <= 0,
					String.Format("ot %d at (%d,%d) THEN bridge 1 %d why \"%s\"", pdxAt, th.paradoxAt.x, th.paradoxAt.y, BridgeT(1), th.paradoxWhy));
			if (t == pdxSeen + 6) Sum();
			return;
		}
		if (r == 3 && g == 1)
		{
			Leg2(mo, 0, key, (256, 1580));
			Leg2(mo, 1, key, (256, 2000));
			Leg2(mo, 2, key, (440, 2096));
			if (Leg(3, key) && (!InThen(mo) ? To(mo, (600, 2096)) : true)) Next();
			Leg2(mo, 4, key, (440, OFF + 2096));
			if (Leg(5, key) && To(mo, (256, OFF + 1776)))
			{
				Check("go1OnBridge1Then", InThen(mo) && abs(mo.pos.z + 64) < 1 && o < 250, String.Format("ot %d z %d", o, mo.pos.z));
				Next();
			}
			if (Leg(6, key) && o >= 420) Next();
			Leg2(mo, 7, key, (256, OFF + 1456));
			if (Leg(8, key) && To(mo, (-40, OFF + 1456))) Next();       // out by the near side's time door THEN
		}
		if (r == 3 && g == 2)
		{
			AjarGhost e = Self(0);
			if (o >= 3) Leg2(mo, 0, key, (100, 1456));
			Leg2(mo, 1, key, (256, 1560));
			if (Leg(2, key) && o >= 170) Next();
			Leg2(mo, 3, key, (256, 2000));
			Leg2(mo, 4, key, (440, 2096));
			if (Leg(5, key) && (!InThen(mo) ? To(mo, (600, 2096)) : true)) Next();
			Leg2(mo, 6, key, (440, OFF + 2096));
			Leg2(mo, 7, key, (480, OFF + 2168));
			if (Leg(8, key) && o >= 300)
			{
				mo.angle = 0;
				Check("go2AtTheLeverWhileTheSelfIsOnBridge1Then", e && InThen(e) && e.pos.y > OFF + 1616 && e.pos.y < OFF + 1936 && e.pos.x > 192 && e.pos.x < 320,
					e ? String.Format("ot %d, go 1's self at (%d,%d)", o, e.pos.x, e.pos.y) : "no self");
				PressUse(mo);
				Next();
			}
			if (Leg(9, key) && Since() == 1) { Check("thrownThenBridgeStillUp", c3.setting == 1 && BridgeT(1) > -70 && Near(Bridge(1), -160)); Next(); }
			if (o == 500) { Check("thenBridgeGoneUnderTheSelfEndsIt", false, "no end"); Sum(); }
		}
	}


	// ======================================================================================
	// MODE 8: the specimen's stray rocket
	int volleyAt, volleyFired, strays;
	void Finish() { Sum(); CVar.FindCVar("ajar_done").SetInt(1); }
	Vector2 SP(double x, double y) { return (SPEC_X + x, SPEC_Y + y); }
	void Stray(PlayerPawn mo, int t)
	{
		if (t == 3) Go(mo, SPEC_X + 230, SPEC_Y + 40, 45);
		if (t < 5 || summed || !spec.Ready()) return;
		let a = spec.It();
		int g = GoNum(), key = 80 + g;
		// a rocket of the creature's flying north: at him THEN
		let it = ThinkerIterator.Create("AjarSpecRocket");
		Actor r;
		while (r = Actor(it.Next())) if (r.bMissile && r.vel.y > 1) strays++;
		if (t == 4000) { Check("strayRunInTime", false, String.Format("go %d leg %d", g, legNow)); Finish(); return; }
		if (g == 1)
		{
			if (Leg(0, key) && spec.Bait(mo, SP(667, 461), SP(728, 516), spec.w1, SP(728, 516))) Next();
			if (Leg(1, key) && spec.w1.IsOpen() && To(mo, SP(750, 300))) Next();
			Leg2(mo, 2, key, SP(840, 300));
			if (Leg(3, key) && To(mo, SP(1000, 352)))
			{
				a.target = mo;
				a.SetState(a.MissileState);         // (chance begins it anywhere on this way; here for certain)
				volleyAt = t;
				volleyFired = spec.keeper.firedRec;
				Next();
			}
			if (Leg(4, key) && Since() >= 12) Next();       // its first rocket at him here, NOW; the rest are due THEN
			if (Leg(5, key) && (!InThen(mo) ? To(mo, SP(1100, 352)) : true)) Next();
			Leg2(mo, 6, key, SP(1000, OFF + 352));
			Leg2(mo, 7, key, SP(976, OFF + 208));
			if (Leg(8, key) && t >= volleyAt + 140)
			{
				Check("strayTheVolleyBegunAtHimNow", spec.keeper.firedRec > volleyFired && InThen(mo), String.Format("%d fired since it began", spec.keeper.firedRec - volleyFired));
				Check("strayNoneFiredAtHimThen", strays == 0 && spec.w2.bursts == 0 && !spec.w2.blown && spec.w2.IsShut(),
					String.Format("north for %d tics, W2 opened %d times, %.2f open", strays, spec.w2.bursts, spec.w2.Opened()));
				Next();
			}
			Leg2(mo, 9, key, SP(912, OFF + 380));
			if (Leg(10, key)) To(mo, SP(912, OFF + 520));
		}
		if (g == 2)
		{
			if (Leg(0, key) && Since() == 3) Check("strayGo2ItsRecordPlayed", spec.keeper.played && spec.w2.IsShut());
			if (Leg(0, key) && Since() > 3 && !spec.keeper.played)
			{
				Check("strayW2WholeWhenItIsPlayedAgain", spec.keeper.replayed > 0 && strays == 0 && spec.w2.bursts == 0 && spec.w2.IsShut(),
					String.Format("%d rockets again, north for %d tics, W2 opened %d times, %.2f open", spec.keeper.replayed, strays, spec.w2.bursts, spec.w2.Opened()));
				Finish();
			}
		}
	}

	// ======================================================================================
	// MODE 9: other arms than the walk's
	const OUTFITS = 3;
	int outfitN;
	string outfitWas, outfitShows;
	class<Weapon> outfitHeld;
	// the weapons, the ammunition with its limits, the backpack: in a fixed order
	string ArmsList(PlayerPawn mo)
	{
		static const name what[] = { 'Fist', 'Chainsaw', 'Pistol', 'Shotgun', 'SuperShotgun', 'Chaingun', 'RocketLauncher', 'PlasmaRifle', 'BFG9000', 'Clip', 'Shell', 'RocketAmmo', 'Cell', 'Backpack' };
		string s = "";
		for (int i = 0; i < what.Size(); i++)
		{
			class<Inventory> c = what[i];
			let v = mo.FindInventory(c);
			if (!v) continue;
			if (v is "Ammo") s.AppendFormat(" %s %d/%d", what[i], v.Amount, v.MaxAmount);
			else s.AppendFormat(" %s", what[i]);
		}
		return s;
	}
	void Outfit(PlayerPawn mo, int n)
	{
		static const name guns[] = { 'Chainsaw', 'Pistol', 'Shotgun', 'SuperShotgun', 'Chaingun', 'RocketLauncher', 'PlasmaRifle', 'BFG9000' };
		static const name ammo[] = { 'Clip', 'Shell', 'RocketAmmo', 'Cell' };
		static const int amt[] = { 387, 93, 71, 555,   212, 3, 0, 40,   0, 0, 100, 1 };       // (over 200, 50, 50, 300: the backpack's)
		static const string has[] = { "11111111", "01101111", "10010100" };
		static const name hand[] = { 'PlasmaRifle', 'Fist', 'Chainsaw' };
		if (!mo.FindInventory("Backpack")) mo.GiveInventory("Backpack", 1);
		for (int i = 0; i < guns.Size(); i++)
		{
			class<Inventory> c = guns[i];
			bool want = has[n].Mid(i, 1) == "1";
			if (want && !mo.FindInventory(c)) mo.GiveInventory(c, 1);
			if (!want && mo.FindInventory(c)) mo.TakeInventory(c, 1);
		}
		for (int i = 0; i < ammo.Size(); i++)
		{
			class<Inventory> c = ammo[i];
			if (!mo.FindInventory(c)) mo.GiveInventory(c, 1);
			let v = mo.FindInventory(c);
			if (v) v.Amount = amt[n * 4 + i];
		}
		class<Weapon> h1 = hand[n];
		let w = Weapon(mo.FindInventory(h1));
		if (w) { mo.player.ReadyWeapon = w; mo.player.PendingWeapon = WP_NOCHANGE; }
		outfitHeld = h1;
		outfitWas = ArmsList(mo);
		outfitShows = "";
		int k = 0;
		for (int i = 0; i < guns.Size(); i++) if (has[n].Mid(i, 1) == "1") outfitShows.AppendFormat(" %d:%s", k++, guns[i]);
	}
	void OtherArms(PlayerPawn mo, int t)
	{
		if (summed || t < 5) return;
		int key = 90 + outfitN;
		if (Leg(0, key) && Since() >= 5)
		{
			Check(String.Format("outfit%dTakenAndShown", outfitN), arms.taken && !arms.given && FistOnly(mo) && mo.FindInventory("Backpack")
				&& Shelves("Map34ArmsShelf") == outfitShows && Shelves("Map34ArmsRack") == outfitShows,
				String.Format("shelf%s; now%s", Shelves("Map34ArmsShelf"), ArmsList(mo)));
			Next();
		}
		if (Leg(1, key) && Since() >= 40) { Go(mo, END_X + 1120, END_Y - 60, 270); Next(); }      // (the fist up in his hands)
		if (Leg(2, key) && (To(mo, (END_X + 1120, END_Y - 200)) || arms.given)) Next();
		if (Leg(3, key) && Since() >= 70)
		{
			let w = mo.player.ReadyWeapon;
			Check(String.Format("outfit%dBackAsItWas", outfitN), arms.given && ArmsList(mo) == outfitWas && arms.healthAtGive == arms.healthAfterGive
				&& arms.armorAtGive == arms.armorAfterGive && Shelves("Map34ArmsRack") == "", String.Format("was%s; is%s", outfitWas, ArmsList(mo)));
			Check(String.Format("outfit%dInHisHandsAgain", outfitN), w && w.GetClass() == outfitHeld,
				String.Format("was %s, is %s", outfitHeld.GetClassName(), w ? w.GetClassName() : 'none'));
			outfitN++;
			if (outfitN == OUTFITS) { Finish(); return; }
			// the next: as at the level's start, the arms not yet taken
			Go(mo, 256, 64, 90);
			Outfit(mo, outfitN);
			arms.taken = arms.given = false;
			arms.held = null;
			arms.weapons.Clear(); arms.ammoKept.Clear(); arms.ammoAmt.Clear();
		}
	}

	// ======================================================================================
	// A saved game loaded in the middle (MODE 10, 11). `live` is not saved: false in the first tic after a load. What
	// the last tic left is noted each tic (Note), so the saved game holds what it is to be when it is loaded.
	transient bool live;
	int loads;                  // times loaded, as the game that is on remembers it
	int askAt;                  // the tic (tic) the cfg is asked to load
	int notedHealth, notedArmor, notedMega;
	Vector3 notedAt;
	double notedWay;
	string notedArms;
	void Note(PlayerPawn mo)
	{
		if (Mode() < 10) return;
		notedAt = mo.pos;
		notedHealth = mo.health;
		notedArmor = Map34Arms.ArmorOf(mo);
		notedMega = MegaInHall();
		notedArms = ArmsSaid(mo);
		notedWay = rig.way ? rig.way.Opened() : -1;
	}
	// after the save: everything made other than it was, and the cfg asked to load
	void Spoil(PlayerPawn mo)
	{
		Go(mo, 256, 64, 90);
		mo.A_SetHealth(57);
		mo.player.health = 57;
		mo.GiveInventory("Shotgun", 1);
		askAt = tic;
		CVar.FindCVar("ajar_flipload").SetInt(1);
	}
	void Loaded(PlayerPawn mo, int mode)
	{
		Info(String.Format("loaded (%d) at t=%d: at (%d,%d,%d), noted (%d,%d,%d)", loads, tic, mo.pos.x, mo.pos.y, mo.pos.z, notedAt.x, notedAt.y, notedAt.z));
		Check(String.Format("load%dHimAsSaved", loads), (mo.pos - notedAt).Length() < 40 && mo.health >= notedHealth && Map34Arms.ArmorOf(mo) >= notedArmor
			&& FistOnly(mo) && arms.taken && !arms.given && arms.weapons.Size() == 2 && arms.held == "Shotgun" && !askAt,
			String.Format("%s (noted %s); kept %d weapons, held %s", ArmsSaid(mo), notedArms, arms.weapons.Size(), arms.held ? arms.held.GetClassName() : 'none'));
		if (mode == 10)
			Check("loadedInTheEndsHall", arms.saved && mo.pos.x > END_X && mo.pos.y > END_Y && mo.pos.z < END_Z + 25 && !th.goes && !th.paradox
				&& th.won.Find(4) < th.won.Size() && th.won.Find(5) < th.won.Size() && rig.way.sealed && rig.way.IsShut(),
				String.Format("saved %d at %d, now %d, rooms over %d, W sealed %d", arms.saved, arms.savedAt, level.maptime, th.won.Size(), rig.way.sealed));
		if (mode == 11 && loads == 1)
			Check("loadedWhileTheWayComesDown", rig.way.behind && !rig.way.sealed && rig.way.Opened() > 0.05 && rig.way.Opened() < 0.95
				&& abs(rig.way.Opened() - notedWay) < 0.2 && rig.way.Past(mo) > 0,
				String.Format("%.2f open, noted %.2f, he %.0f past it", rig.way.Opened(), notedWay, rig.way.Past(mo)));
		if (mode == 11 && loads == 2)
			Check("loadedOnceItIsSealed", rig.way.behind && rig.way.sealed && rig.way.IsShut() && !th.CrewWayOpen(57) && rig.way.Past(mo) > 0,
				String.Format("%.2f open, he %.0f past it", rig.way.Opened(), rig.way.Past(mo)));
	}

	// MODE 10: the walk, the hall's own autosave loaded, the end from where he stands in it
	bool endOn;
	void WalkLoadEnd(PlayerPawn mo, int t)
	{
		if (endOn)
		{
			TheEnd(mo, t);
			if (stage == 1 && t == stageAt + 35 * 150) { Check("theEndSolvedDOpen", false, "not in 150 seconds"); stage = 8; Sum(); }
			if (stage == 8) CVar.FindCVar("ajar_done").SetInt(1);
			return;
		}
		if (stage != 5) { Walkthrough(mo, t); if (summed) CVar.FindCVar("ajar_done").SetInt(1); return; }
		if (!loads)
		{
			if (!askAt && tic > legAt + 20) Spoil(mo);
			else if (askAt && tic == askAt + 350) { Check("theAutosaveLoaded", false, "no load in ten seconds"); Finish(); }
			return;
		}
		endOn = true;
		endt.fromHall = true;
		mortal = true;
		stage = 1; stageAt = t;
	}

	// MODE 11: W coming down behind him, saved and loaded
	int waySavedAt, wayDownAt, wayLoadedAt, wayIn;
	void WayDownLoad(PlayerPawn mo, int t)
	{
		if (summed) return;
		if (t == 3) { Walkthrough(mo, t); Go(mo, 1200, 5408, 0); stage = 2; stageAt = t; return; }
		if (th.paradox || stage < 4) { Walkthrough(mo, t); if (summed) Finish(); return; }
		let w = rig.way;
		if (!loads)
		{
			if (askAt) { if (tic == askAt + 350) { Check("theWaySaveLoaded", false, "no load in ten seconds"); Finish(); } return; }
			To(mo, (RIG_X + 1700, 5408));
			if (!waySavedAt && w.behind && w.Opened() < 0.8) { waySavedAt = t; LevelLocals.MakeAutoSave(); Info(String.Format("saved with W %.2f open, he %.0f past it", w.Opened(), w.Past(mo))); }
			if (waySavedAt && t == waySavedAt + 30)
			{
				Check("wayDownWithNoLoad", w.sealed && w.IsShut());
				Spoil(mo);
			}
			return;
		}
		int key = 110 + loads;
		if (loads == 1)
		{
			if (Leg(0, key))
			{
				if (!wayLoadedAt) wayLoadedAt = t;
				// straight back at it, at a run
				mo.angle = 180;
				mo.vel.xy = (-RUN, 0);
				if (w.Past(mo) < 0) wayIn++;
				if (!wayDownAt && w.sealed) wayDownAt = t;
				if (t == wayLoadedAt + 175)
				{
					Check("wayDownAfterTheLoad", w.sealed && w.IsShut() && wayDownAt && wayDownAt - wayLoadedAt <= 14 && wayIn <= 1 && w.Past(mo) >= 0 && w.Past(mo) < 24,
						String.Format("down %d tics after the load, in its way %d tics, he %.1f past it, %.2f open", wayDownAt - wayLoadedAt, wayIn, w.Past(mo), w.Opened()));
					LevelLocals.MakeAutoSave();
					Next();
				}
				return;
			}
			if (Leg(1, key) && !askAt) { To(mo, (RIG_X + 1700, 5408)); if (Since() == 30) Spoil(mo); }
			else if (askAt && tic == askAt + 350) { Check("theSealedSaveLoaded", false, "no load in ten seconds"); Finish(); }
			return;
		}
		if (Leg(0, key))
		{
			mo.angle = 180;
			mo.vel.xy = (-RUN, 0);
			if (Since() >= 100)
			{
				Check("sealedAfterTheSecondLoad", w.sealed && w.IsShut() && w.Past(mo) >= 0 && w.Past(mo) < 24, String.Format("he %.1f past it, %.2f open", w.Past(mo), w.Opened()));
				Next();
			}
		}
		Leg2(mo, 1, key, (3088, 5376));
		Leg2(mo, 2, key, (3088, 4864));
		if (Leg(3, key) && (To(mo, (END_X - 160, 4864)) || Since() > 400))
		{
			Check("onToTheEndsStartRoom", mo.pos.x > END_X - 180 && FistOnly(mo) && !arms.saved, String.Format("at (%d,%d)", mo.pos.x, mo.pos.y));
			Finish();
		}
	}

	// ======================================================================================
	// MODE 1: views. A view every 80 tics from t = 20, held 70; the shot is about 35 into it.
	void View(PlayerPawn mo, int t, int n, double x, double y, double ang, string what)
	{
		if (t == 20 + 80 * n)
		{
			Go(mo, x, y, ang);
			holdA = ang;
			Info(String.Format("view %d: %s t=%d", n, what, t));
		}
		if (t > 20 + 80 * n && t < 90 + 80 * n) { mo.vel = (0, 0, 0); mo.angle = holdA; mo.pitch = 0; }
	}

	void Views(PlayerPawn mo, int t)
	{
		View(mo, t, 0, 256, 64, 90, "room 2 NOW from the start: the bridge, the far side, the gate");
		View(mo, t, 1, 256, OFF + 64, 90, "room 2 THEN from the same spot");
		View(mo, t, 2, 430, 296, 0, "room 2's lever NOW, seized with rust");
		View(mo, t, 3, 256, 1340, 90, "room 3 NOW from the near side: the three trenches and bridges");
		View(mo, t, 4, 256, OFF + 1340, 90, "room 3 THEN from the same spot");
		View(mo, t, 5, 300, OFF + 1980, 40, "room 3 THEN: the lever by the doorway");
		View(mo, t, 6, 430, 2168, 0, "room 3's lever NOW, seized with rust");
		View(mo, t, 7, 256, 320, 270, "the hatch behind the start, its plate over it");
		View(mo, t, 8, 256, 72, 270, "the hatch close: the shelf with what he carried");
		if (t == 20 + 80 * 8 + 30) Info(String.Format("view 8: the shelf shows%s", Shelves("Map34ArmsShelf")));
		View(mo, t, 9, 256, 3440, 90, "room 3's passage north, the drop into the specimen's neck");
		View(mo, t, 10, 240, SPEC_Y + 260, 270, "the neck seen from inside H");
		View(mo, t, 11, 1280, 5408, 0, "the passage behind W2, the drop onto the rig's N");
		View(mo, t, 12, END_X - 160, END_Y - 160, 32, "the end's start room, the neck to the drop");
		View(mo, t, 13, END_X + 48, END_Y + 60, 40, "the end's hall from the drop");
		View(mo, t, 14, END_X + 1120, END_Y - 46, 270, "the way out from behind D, the rack in its east wall");
		View(mo, t, 15, END_X + 1076, END_Y - 208, 0, "the rack close (out of its reach)");
		if (t == 20 + 80 * 15 + 30) Info(String.Format("view 15: the rack shows%s", Shelves("Map34ArmsRack")));
		View(mo, t, 16, END_X + 1104, END_Y - 156, 270, "Doom's exit door at the passage's end (out of the rack's reach)");
		View(mo, t, 17, RIG_X + 240, 5408, 180, "the rig's neck seen from N, west: the drop from the passage into it");
	}
}
