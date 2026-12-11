// The control booth trial (map BOOTH: tools/map_booth.py; PLAN.md, "The control booth trial (built 2026-12-10)"):
// both ORANGE leaves hang side by side in the test wall from the start, out of reach; the player is shut in a booth
// of armoured glass whose only line of fire is a slit that looks at the pair. Nothing here changes a door: the Pair is
// the Pair. This file has what the trial adds, and it works on map BOOTH only (BoothRule is that map's handler,
// mapinfo.txt):
//  * BoothLever (DoomEdNum 20640, Thing_Activate from its wall line on the machine's face in the booth): args[0] 1
//    HALL LIVE: shuts the booth's door (tag 21), opens the company's shutter (tag 22) for good, wakes the company onto
//    him; again: shuts the door again. 2 RELEASE: opens the booth's door, at any time.
//  * The arch-vile's shutter (tag 23) opens when 5 or fewer of the 24 are alive; the cell's door (tag 24) when all 25
//    are dead.
//  * MAP11 (tools/map_institute1.py; PLAN.md, "MAP11: the control booth (built 2026-12-10)") has the trial's hall, moved
//    by (400, 1680), and the same rules with the same tags, but: the company is the monsters that stand in the pens at
//    the start (x -160..160, y 1680..2128) and the arch-vile the one in its closet (x 640..688, y 1776..1904: none on
//    "Just visiting", and then its shutter never opens); tag 24 is the steel gate to the night room ("The hall is
//    clear. The night room is open."), and USE on its faces (BoothLever 3) says "No handle. It opens when the test
//    hall is clear." while it is shut; the glass is always on; and the door with locks 1 and 2 (tag 25, its face in
//    the hall line 302) is held shut while he is sealed in (HALL LIVE, until RELEASE or the hall is clear): its
//    monsters' use is taken off that face, and a raise of it still going is stopped and the door shut, so that the
//    company stays in the hall while he cannot come out to it.
//  * The glass (`ajar_booth_glass`, 1 the default; 0 the engine's way, for the tests): BoothGlass, an item the player
//    is given on this map: damage to him is 0 when what did it stands across a pane from him, that is when the
//    straight line from it to him crosses a pane (a two-sided line that blocks, blocks projectiles and blocks hitscan;
//    AJPANE). "What did it" is the inflictor when there is one other than the source (a missile, a burst thing),
//    else the source (a claw, a bite). The engine lets three things through a pane, since a pane passes sight and is
//    not blockeverything: a blast (P_RadiusAttack asks only for sight), a melee attack (range and sight), and a
//    missile's touch (a missile looks for bodies in its step before lines, so one at a pane's face reaches a body
//    just behind it). The arch-vile alone is left as the engine has it (its attack and its fire's blast: the trial's
//    sting). What comes in through the slit or bursts inside the booth has no pane between: not changed. On MAP11
//    the glass is always on (`ajar_booth_glass` is the trial's switch only).

class BoothLever : Actor
{
	Default
	{
		+NOBLOCKMAP +NOGRAVITY +INVISIBLE
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}

	override void Activate(Actor activator)
	{
		let r = BoothRule.Get();
		if (r) r.Lever(args[0], activator);
	}
}

// the glass, on him: what it stopped is counted, by kind (the tests read it)
class BoothGlass : Inventory
{
	int stopped, stoppedDmg, lastAt, blasts, blastsDmg, claws, clawsDmg, touches, touchesDmg;
	string lastBy;
	Default
	{
		+INVENTORY.UNDROPPABLE +INVENTORY.UNTOSSABLE
		Inventory.MaxAmount 1;
	}

	// a blast (for the log): the engine's carry DMG_EXPLOSION; else a burst thing stands still where it burst, while a
	// missile that touches him is still moving
	static bool IsBlast(Actor victim, Actor inflictor, Actor source, int flags)
	{
		if (flags & DMG_EXPLOSION) return true;
		return inflictor && inflictor != source && inflictor.vel.Length() == 0
			&& victim.Distance2D(inflictor) > victim.radius + inflictor.radius + 8;
	}

	// does the straight line from a to b cross a pane?
	static bool PaneBetween(Vector2 a, Vector2 b)
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (!l.sidedef[1]) continue;
			int need = Line.ML_BLOCKING | Line.ML_BLOCKPROJECTILE | Line.ML_BLOCKHITSCAN;
			if ((l.flags & need) != need) continue;
			if (Crosses(a, b, l.v1.p, l.v2.p)) return true;
		}
		return false;
	}

	static bool Crosses(Vector2 a, Vector2 b, Vector2 p, Vector2 q)
	{
		Vector2 d = b - a, e = q - p;
		double den = d.x * e.y - d.y * e.x;
		if (abs(den) < 1e-9) return false;
		double t = ((p.x - a.x) * e.y - (p.y - a.y) * e.x) / den;
		double u = ((p.x - a.x) * d.y - (p.y - a.y) * d.x) / den;
		return t > 0 && t < 1 && u >= 0 && u <= 1;
	}

	override void ModifyDamage(int damage, Name damageType, out int newdamage, bool passive, Actor inflictor, Actor source, int flags)
	{
		if (!passive || !owner || damage <= 0) return;
		if (level.mapname ~== "MAP11") { }                                                  // (always on there)
		else if (!(level.mapname ~== "BOOTH") || !CVar.GetCVar("ajar_booth_glass").GetInt()) return;
		if (inflictor is "ArchvileFire" || (source && source is "Archvile")) return;      // the vile: the engine's
		Actor by = inflictor && inflictor != source ? inflictor : source;
		if (!by || by == owner) return;
		if (!PaneBetween(by.pos.xy, owner.pos.xy)) return;
		int kind = by != source ? (IsBlast(owner, inflictor, source, flags) ? 0 : 2) : 1;
		string kn = "a missile's touch";
		if (kind == 0) kn = "a blast";
		else if (kind == 1) kn = "a claw";
		newdamage = 0;
		stopped++;
		stoppedDmg += damage;
		if (kind == 0) { blasts++; blastsDmg += damage; }
		else if (kind == 1) { claws++; clawsDmg += damage; }
		else { touches++; touchesDmg += damage; }
		lastAt = level.maptime;
		lastBy = String.Format("%s of %s", by.GetClassName(), source ? source.GetClassName() : 'nobody');
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info the glass stops %s t=%d: %d from %s at %.0f (flags %d)", kn, level.maptime, damage, lastBy, owner.Distance2D(by), flags);
	}
}

class BoothRule : EventHandler
{
	const BOOTH_DOOR_TAG = 21;
	const COMPANY_TAG = 22;
	const VILE_TAG = 23;
	const CELL_TAG = 24;         // BOOTH: RED's cell; MAP11: the gate to the night room
	const ENTRY_TAG = 25;        // MAP11: the door with locks 1 and 2 ...
	const ENTRY_LINE = 302;      // ... its face in the hall
	AjarHandler h;
	Array<Actor> company;        // the 24 in the pens
	Actor vile;
	bool companyOpen, vileOpen, cellOpen, live;
	int companyAt, vileAt, cellAt;
	int doorWant;                // 1 open, -1 shut, 0 leave it
	int alive;                   // of the 24, this tic
	bool sealed;                 // MAP11: HALL LIVE pulled last, not RELEASE
	bool held, entryOrdered;     // MAP11: the door with locks 1 and 2 held shut; the shutting asked for
	int heldAt, entryStops;      // (when it was last held; raises of it stopped)

	static bool Here() { return level.mapname ~== "BOOTH" || level.mapname ~== "MAP11"; }
	static bool Eleven() { return level.mapname ~== "MAP11"; }
	static BoothRule Get() { return BoothRule(EventHandler.Find("BoothRule")); }
	// MAP11: the company is what stands in the pens at the start, the arch-vile what stands in its closet
	static bool InPens(Vector2 p) { return p.x >= -160 && p.x <= 160 && p.y >= 1680 && p.y <= 2128; }
	static bool InCloset(Vector2 p) { return p.x >= 640 && p.x <= 688 && p.y >= 1776 && p.y <= 1904; }
	// the test modes' clearing of the level's monsters (ajar.zs) leaves MAP11's company and arch-vile
	static bool Kept(Actor a) { return a && level.mapname ~== "MAP11" && (InPens(a.pos.xy) || InCloset(a.pos.xy)); }

	override void WorldLoaded(WorldEvent e)
	{
		if (!Here() || e.IsSaveGame) return;      // (a save brings its own: the fields are kept with it)
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster) continue;
			if (Eleven() && !Kept(a)) continue;
			if (a is "Archvile") vile = a;
			else company.Push(a);
		}
	}

	override void WorldUnloaded(WorldEvent e)
	{
		// the glass is this hall's: not carried on to the next level
		let mo = players[consoleplayer].mo;
		if (Here() && mo && !e.IsSaveGame) mo.TakeInventory("BoothGlass", 1);
	}

	Sector Door(int tag) { let it = level.CreateSectorTagIterator(tag); int i = it.Next(); if (i < 0) return null; return level.sectors[i]; }
	bool Shut(int tag) { Sector s = Door(tag); return s && s.ceilingplane.ZAtPoint(s.centerspot) <= s.floorplane.ZAtPoint(s.centerspot) + 0.5; }
	bool Opened(int tag) { Sector s = Door(tag); return s && s.ceilingplane.ZAtPoint(s.centerspot) >= s.floorplane.ZAtPoint(s.centerspot) + 100; }

	override void WorldTick()
	{
		if (!Here()) return;
		let mo = players[consoleplayer].mo;
		if (mo && !mo.FindInventory("BoothGlass")) mo.GiveInventory("BoothGlass", 1);
		// the booth's door: what was asked last, sent again until it is there (a door that moves takes no new order)
		if (doorWant > 0 && !Opened(BOOTH_DOOR_TAG)) level.ExecuteSpecial(11 /* Door_Open */, null, null, false, BOOTH_DOOR_TAG, 64);
		else if (doorWant < 0 && !Shut(BOOTH_DOOR_TAG)) level.ExecuteSpecial(10 /* Door_Close */, null, null, false, BOOTH_DOOR_TAG, 64);
		else doorWant = 0;
		alive = 0;
		for (int i = 0; i < company.Size(); i++) if (company[i] && company[i].health > 0) alive++;
		if (companyOpen && !vileOpen && alive <= 5 && (vile || !Eleven()))
		{
			vileOpen = true;
			vileAt = level.maptime;
			level.ExecuteSpecial(11 /* Door_Open */, null, null, false, VILE_TAG, 32);
			if (vile && vile.health > 0 && mo) Wake(vile, mo);
		}
		if (companyOpen && !cellOpen && alive == 0 && (!vile || vile.health <= 0))
		{
			cellOpen = true;
			cellAt = level.maptime;
			level.ExecuteSpecial(11 /* Door_Open */, null, null, false, CELL_TAG, 32);
			if (Eleven() && h) h.Say("The hall is clear. The night room is open.");
		}
		if (Eleven()) HoldEntry();
	}

	// MAP11: the door with locks 1 and 2 shut and kept shut while he is sealed in. Its face in the hall is a plain
	// door (Door_Raise, used by monsters too, shutting by itself 150 tics after it is up); while held, monsters cannot
	// use it, and if it is open it is shut: a raise of it still going (his own, on his way in) is stopped first, since
	// a moving door takes no new order, and the shutting (Door_Close) does not go up again when it meets a body: it
	// waits on it.
	void HoldEntry()
	{
		bool want = sealed && !cellOpen;
		if (want != held)
		{
			held = want;
			if (held) heldAt = level.maptime;
			entryOrdered = false;
			let li = level.CreateLineIdIterator(ENTRY_LINE);
			int i;
			while ((i = li.Next()) >= 0)
			{
				if (held) level.lines[i].activation &= ~SPAC_MUse;
				else level.lines[i].activation |= SPAC_MUse;
			}
		}
		if (!held) return;
		Sector s = Door(ENTRY_TAG);
		if (!s || Shut(ENTRY_TAG)) { entryOrdered = false; return; }
		if (s.ceilingdata && !entryOrdered) { s.ceilingdata.Destroy(); entryStops++; }
		if (!s.ceilingdata) entryOrdered = level.ExecuteSpecial(10 /* Door_Close */, null, null, false, ENTRY_TAG, 64) != 0;
	}

	static void Wake(Actor a, Actor him)
	{
		if (!a || a.health <= 0) return;
		a.target = him;
		a.LastHeard = him;
		if (a.InStateSequence(a.CurState, a.SpawnState)) a.SetState(a.SeeState);
	}

	void Lever(int kind, Actor who)
	{
		if (!who || !who.player) who = players[consoleplayer].mo;
		if (kind == 3)             // MAP11: USE on the gate's face
		{
			if (!cellOpen && h) h.Say("No handle. It opens when the test hall is clear.");
			return;
		}
		if (kind == 1)
		{
			doorWant = -1;
			live = true;
			sealed = true;
			if (!companyOpen)
			{
				companyOpen = true;
				companyAt = level.maptime;
				level.ExecuteSpecial(11 /* Door_Open */, null, null, false, COMPANY_TAG, 32);
				for (int i = 0; i < company.Size(); i++) Wake(company[i], who);
			}
			if (h) h.Say("HALL LIVE. The booth is sealed.");
		}
		else if (kind == 2)
		{
			doorWant = 1;
			sealed = false;
			if (h) h.Say("The booth is open.");
		}
	}
}
