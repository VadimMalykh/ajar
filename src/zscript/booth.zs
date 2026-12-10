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
//  * The glass stops a blast (`ajar_booth_blast`, 1 the default; 0 the engine's way, for the tests): BoothGlass, an
//    item the player is given on this map: blast damage to him is 0 when the straight line from the blast's centre
//    to him crosses a pane (a two-sided line that blocks, blocks projectiles and blocks hitscan; AJPANE). Doom's blast
//    goes by sight (P_RadiusAttack asks P_CheckSight), and sight passes a pane, which is not blockeverything. This
//    engine does not say "blast" in DamageMobj's flags (DMG_EXPLOSION is not set; seen in MAP09's test, optics.zs
//    AjarTarget.DamageMobj): a blast is told as there, by its inflictor, a thing other than the source that does not
//    touch him (a rocket that burst elsewhere). The arch-vile's fire is left as the engine has it (the brief: its
//    attack through the glass is the trial's sting): its blast is never stopped here.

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

// the glass, on him: what it stopped is counted (the tests read it)
class BoothGlass : Inventory
{
	int stopped, stoppedDmg, lastAt, through, throughDmg;
	string lastBy;
	Default
	{
		+INVENTORY.UNDROPPABLE +INVENTORY.UNTOSSABLE
		Inventory.MaxAmount 1;
	}

	// a blast: an inflictor other than the source that does not touch him (as AjarTarget.DamageMobj tells one)
	static bool IsBlast(Actor victim, Actor inflictor, Actor source, int flags)
	{
		if (flags & DMG_EXPLOSION) return true;
		// (the engine's blasts carry DMG_EXPLOSION; else a burst thing stands still where it burst, while a missile that
		// hits him directly is still moving: one FatShot hit him from the far side of a pane at 30, which the distance
		// alone took for a blast)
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
		if (!(level.mapname ~== "BOOTH") || !CVar.GetCVar("ajar_booth_blast").GetInt()) return;
		if (!IsBlast(owner, inflictor, source, flags))
		{
			// told, not changed: a missile that hits him from the far side of the glass (the engine looks for bodies
			// in a missile's way before lines, so one at the pane's face can reach a body just behind it)
			if (inflictor && inflictor != source && inflictor.bMISSILE && PaneBetween(inflictor.pos.xy, owner.pos.xy))
			{
				through++;
				throughDmg += damage;
				if (CVar.GetCVar("ajar_autotest").GetInt())
					Console.Printf("AJARTEST info a missile hits him through the glass t=%d: %d from %s of %s at %.0f", level.maptime, damage, inflictor.GetClassName(), source ? source.GetClassName() : 'nobody', owner.Distance2D(inflictor));
			}
			return;
		}
		if (inflictor is "ArchvileFire" || (source && source is "Archvile")) return;      // the vile's fire: the engine's
		if (!PaneBetween(inflictor.pos.xy, owner.pos.xy)) return;
		newdamage = 0;
		stopped++;
		stoppedDmg += damage;
		lastAt = level.maptime;
		lastBy = String.Format("%s of %s", inflictor.GetClassName(), source ? source.GetClassName() : 'nobody');
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info the glass stops a blast t=%d: %d from %s at %.0f (flags %d)", level.maptime, damage, lastBy, owner.Distance2D(inflictor), flags);
	}
}

class BoothRule : EventHandler
{
	const BOOTH_DOOR_TAG = 21;
	const COMPANY_TAG = 22;
	const VILE_TAG = 23;
	const CELL_TAG = 24;
	AjarHandler h;
	Array<Actor> company;        // the 24 in the pens
	Actor vile;
	bool companyOpen, vileOpen, cellOpen, live;
	int companyAt, vileAt, cellAt;
	int doorWant;                // 1 open, -1 shut, 0 leave it
	int alive;                   // of the 24, this tic

	static bool Here() { return level.mapname ~== "BOOTH"; }
	static BoothRule Get() { return BoothRule(EventHandler.Find("BoothRule")); }

	override void WorldLoaded(WorldEvent e)
	{
		if (!Here()) return;
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster) continue;
			if (a is "Archvile") vile = a;
			else company.Push(a);
		}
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
		if (companyOpen && !vileOpen && alive <= 5)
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
		}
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
		if (kind == 1)
		{
			doorWant = -1;
			live = true;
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
			if (h) h.Say("The booth is open.");
		}
	}
}
