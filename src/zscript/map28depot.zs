// MAP28 "Return to Depot", stage 3: the depot (tools/map_return_depot.py; PLAN.md, "MAP28, stage 3: the depot, as
// built"). The tests are map28depottest.zs.
//
// The works halt is the night lab's (night.zs): its clock, winder, stop switch and lines by the clock, unchanged. What
// is this level's own is drawn here, by subclasses that night.zs's AjarNight finds as its own (it looks for NightClock,
// NightLine and NightFixture, subclasses included):
//   * Map28DepotClock (20400): a NightClock whose faces are this level's hours (sprite AJTC, tools/gfx_return_depot.py:
//     going, stopped and NOW, FACES each: map_return_depot.HOURS). AjarNight draws the night lab's faces each tic (WorldTick); this clock puts
//     its own over them in its Tick, which comes after.
//   * Map28DepotPlate (20401): the FITTERS line, a NightLine with its own hour plate (AJTP A THEN, B NOW).
//   * Map28DepotWinder (20402): the halt's winder: night.zs's winding (AjarNight.Work), word for word, but naming the
//     FITTERS line by its own name (AjarNight.PLATES has no FITTERS).
// And the wicket (Map28Depot, the level's handler, and Map28DepotVoice 20403): while anything alive stands in the shop
// or the yard THEN (nothing lives at the depot at night: what does came from another time) the line across the wicket's
// passage (line id 2963) is shut to the player, and the wicket says so.

class Map28DepotClock : NightClock
{
	static const int FACES[] = { 270, 300, 330, 705, 1080, 1390, 1410, 1425 };     // map_return_depot.HOURS
	States
	{
	Spawn:
		AJTC A -1;
		Stop;
	Load:
		AJTC A 0;
		Stop;
	}
	int Face(int v) { for (int i = 0; i < FACES.Size(); i++) if (FACES[i] == v) return i; return 0; }
	override void Tick()
	{
		Super.Tick();
		let nh = AjarNight.Get();
		if (!nh || !nh.ready || !driver) return;
		int n = FACES.Size();
		sprite = GetSpriteIndex('AJTC');
		frame = Face(nh.HourThen(self)) + (driver.going ? 0 : n);
		if (nowSelf)
		{
			nowSelf.sprite = GetSpriteIndex('AJTC');
			nowSelf.frame = Face(nh.HourNow(self)) + 2 * n;
		}
	}
}

class Map28DepotPlate : NightLine
{
	const NAME = "FITTERS";
	States
	{
	Spawn:
		AJTP A -1;
		Stop;
	}
	override void Tick()
	{
		Super.Tick();
		sprite = GetSpriteIndex('AJTP');
		frame = 0;
		if (nowSelf) { nowSelf.sprite = GetSpriteIndex('AJTP'); nowSelf.frame = 1; }
	}
}

class Map28DepotWinder : NightFixture
{
	static string Called(NightLine l)
	{
		if (l is "Map28DepotPlate") return Map28DepotPlate.NAME;
		return AjarNight.PLATES[clamp(l.user_plate, 0, AjarNight.PLATES.Size() - 1)];
	}

	// AjarNight.Work, its winder's half (args[1] 0), with the lines' own names
	override void Activate(Actor activator)
	{
		uses++;
		let nh = AjarNight.Get();
		if (!nh || !nh.ready) return;
		NightClock c = null;
		for (int i = 0; i < nh.clocks.Size(); i++) if (nh.clocks[i].tid == args[0]) c = nh.clocks[i];
		if (!c) return;
		NightClock d = c.driver;
		string whose = d.IsMaster() ? "The master clock" : "The clock";
		int was = d.minute, next = nh.NextChange(d);
		if (next < 0) return;
		d.minute = next;
		nh.winds++;
		string changed = "";
		for (int i = 0; i < nh.lines.Size(); i++)
		{
			let l = nh.lines[i];
			if (!l.clock || l.clock.driver != d || l.InService(was) == l.InService(next)) continue;
			changed = changed .. (changed != "" ? ", " : "") .. Called(l) .. (l.InService(next) ? " opens" : " shuts");
		}
		if (nh.h) nh.h.Say(String.Format("%s is put on to %s.\n%s.", whose, AjarNight.HM(next), changed));
		A_StartSound("switches/normbutn", CHAN_AUTO);
		A_StartSound("plats/pt1_mid", CHAN_AUTO, 0, 0.6, ATTN_NORM, 1.6);
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info clock %d put on from %s to %s at t=%d", d.tid, AjarNight.HM(was), AjarNight.HM(next), level.maptime);
	}
}

// The wicket's words (USE at the line across its passage, Thing_Activate 2961): refused while it is held.
class Map28DepotVoice : Actor
{
	int said;                  // (the tests)
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }
	override void Activate(Actor activator)
	{
		let md = Map28Depot.Get();
		if (!md || !md.held) return;
		said++;
		md.Refuse(activator);
	}
}

class Map28Depot : EventHandler
{
	const GUARD_ID = 2963;                   // the line across the wicket's passage (line id)
	const THEN_DY = 4096;
	const REFUSAL = "Something of another time is still alive here.\nThe night cannot be left like that.";
	// NOW's coordinates (x1, y1, x2, y2): where nothing may live THEN when he leaves; the wicket's passage
	static const double SHOP[] = { 1600, 1856, 2176, 2192 };
	static const double YARD[] = { 1664, 1248, 2688, 1696 };
	static const double WICKET[] = { 2608, 1216, 2672, 1248 };
	// the squeezes of stage 3 (THEN): x1, y1, x2, y2 of each, the wicket's, the stair's bottom and top
	static const double SQUEEZES[] = { 2616, 1232, 2664, 1248,   1424, 2384, 1440, 2432,   1184, 2432, 1232, 2448 };

	AjarHandler h;
	bool ready, held;
	int alive;                            // (the tests) what lives in the shop and the yard THEN, as last counted
	int refusals, holds, releases;        // (the tests)
	int saidAt, squeezeSaidAt, squeezeSays;
	Array<int> guard;             // the guard's lines (indices into level.lines)

	static Map28Depot Get() { return Map28Depot(EventHandler.Find("Map28Depot")); }

	static bool InBox(Vector2 p, double x1, double y1, double x2, double y2, double pad = 0)
	{
		return p.x >= x1 - pad && p.x <= x2 + pad && p.y >= y1 + THEN_DY - pad && p.y <= y2 + THEN_DY + pad;
	}

	int CountAlive()
	{
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || a.health <= 0 || a.bFriendly || a.player) continue;
			Vector2 p = a.pos.xy;
			if (InBox(p, SHOP[0], SHOP[1], SHOP[2], SHOP[3]) || InBox(p, YARD[0], YARD[1], YARD[2], YARD[3])) n++;
		}
		return n;
	}

	void Hold(bool on)
	{
		for (int i = 0; i < guard.Size(); i++)
		{
			if (on) level.lines[guard[i]].flags |= Line.ML_BLOCK_PLAYERS;
			else level.lines[guard[i]].flags &= ~Line.ML_BLOCK_PLAYERS;
		}
		if (on != held) { if (on) holds++; else releases++; }
		held = on;
	}

	void Refuse(Actor who)
	{
		refusals++;
		saidAt = level.maptime ? level.maptime : 1;
		if (h) h.Say(REFUSAL);
		if (who) who.A_StartSound("*usefail", CHAN_AUTO);
	}

	// said by position, as Map28Rig's checkpoint: a player walking straight at a line is not always left with it as
	// his BlockingLine
	void Words()
	{
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		if (held && InBox(mo.pos.xy, WICKET[0], WICKET[1], WICKET[2], WICKET[3], mo.radius + 4)
			&& (!saidAt || level.maptime - saidAt >= 105))
			Refuse(null);
		if (!h.carried || (squeezeSaidAt && level.maptime - squeezeSaidAt < 105)) return;
		for (int k = 0; k < SQUEEZES.Size(); k += 4)
		{
			if (!InBox(mo.pos.xy, SQUEEZES[k], SQUEEZES[k + 1], SQUEEZES[k + 2], SQUEEZES[k + 3], mo.radius + 8)) continue;
			squeezeSaidAt = level.maptime ? level.maptime : 1;
			squeezeSays++;
			h.Say("The " .. h.carried.Label() .. " door will not go through here.\nYou would have to leave it behind.");
			return;
		}
	}

	override void WorldTick()
	{
		if (!ready)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			if (!h) return;
			let it = level.CreateLineIdIterator(GUARD_ID);
			int n;
			while ((n = it.Next()) >= 0) guard.Push(n);
			ready = true;
			alive = CountAlive();
			Hold(alive > 0);
		}
		if (level.maptime % 7 == 0)
		{
			alive = CountAlive();
			Hold(alive > 0);
		}
		Words();
	}
}
