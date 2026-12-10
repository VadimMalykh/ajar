// The return wall lab (map UTURN: tools/map_uturn.py; PLAN.md, "The return wall lab (built 2026-12-09)"): both
// leaves of a Pair in two frames side by side in one wall. Nothing here changes a door: the Pair is the Pair. This
// file has what the lab adds, and it works on map UTURN only (UturnRule is that map's handler, mapinfo.txt):
//  * Rule N, "a shot that has been through a door is nobody's" (cvar ajar_shot_nobodys, 0 or 1; 0, Doom's own
//    rule, is the default). Doom's missile never hits its firer and bursts harmless on its firer's species; the one
//    that hits a monster is blamed on its firer (the victim turns on him). With rule N, a missile that crosses a hung
//    door's portal line has its firer (`target`) cleared as it crosses: from then on it hits whoever it meets, its
//    firer and his kind too, and the damage is nobody's. There is no hook for a portal crossing, so every live
//    missile's next move is looked at each tic, before it is made (WorldTick runs before the thinkers): one that
//    will cross a line that is a portal just then is made nobody's. (A second look after the move catches one whose
//    heading turned by more than 30 degrees in a tic or that jumped further than its speed: a crossing the first
//    look missed.) Hitscan is not touched: a bullet is not a thing.
//    A blast is blamed on whatever Doom blames it on; a monster that turns on a nobody's missile (the blast's own
//    source when it has no firer) is turned back to nobody (WorldThingDamaged).
//  * UturnLever (DoomEdNum 20600, Thing_Activate from its wall): args[0] 1 opens the company's shutter (tag 2) for
//    good; 2 turns rule N on or off, and says which it now is.
//  * The words: the first time both leaves of a Pair hang in two frames of the north wall (111 to 114).

class UturnLever : Actor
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
		let r = UturnRule(EventHandler.Find("UturnRule"));
		if (r) r.Lever(args[0], activator);
	}
}

class UturnRule : EventHandler
{
	const COMPANY_TAG = 2;
	static const int PORTAL_IDS[] = { 111, 112, 113, 114, 190, 201 };     // every line here that can be a portal
	AjarHandler h;
	Array<int> portalLines;     // (their indices in level.lines)
	bool companyOpen;
	int companyAt;               // the tic the shutter was sent up (0: not yet)
	bool sideSaid;

	// every live missile, as seen at the start of the tic
	Array<Actor> shots;
	Array<double> shotAngle;
	Array<double> shotX, shotY;
	// what the rule made nobody's: the missile, its firer, the tic, and how it was caught (1 before, 2 after the move)
	Array<Actor> madeNobodys, nobodyWas;
	Array<int> nobodyAt, nobodyHow;
	int unblamed;                // monsters turned back from a nobody's missile

	static bool Here() { return level.mapname ~== "UTURN"; }
	static bool On() { return Here() && CVar.GetCVar("ajar_shot_nobodys").GetInt() != 0; }
	static UturnRule Get() { return UturnRule(EventHandler.Find("UturnRule")); }

	override void WorldLoaded(WorldEvent e)
	{
		if (!Here()) return;
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		for (int i = 0; i < PORTAL_IDS.Size(); i++)
		{
			let it = level.CreateLineIdIterator(PORTAL_IDS[i]);
			int k;
			while ((k = it.Next()) >= 0) portalLines.Push(k);
		}
	}

	override void WorldThingSpawned(WorldEvent e)
	{
		if (!Here() || !e.Thing || !e.Thing.bMissile) return;
		shots.Push(e.Thing);
		shotAngle.Push(VectorAngle(e.Thing.vel.x, e.Thing.vel.y));
		shotX.Push(e.Thing.pos.x);
		shotY.Push(e.Thing.pos.y);
	}

	// Is `a` one the rule made nobody's?
	bool IsNobodys(Actor a) { return a && madeNobodys.Find(a) < madeNobodys.Size(); }
	Actor FirerOf(Actor a) { int k = madeNobodys.Find(a); return k < madeNobodys.Size() ? nobodyWas[k] : null; }

	void MakeNobodys(Actor a, int how)
	{
		if (IsNobodys(a)) return;
		madeNobodys.Push(a);
		nobodyWas.Push(a.target);
		nobodyAt.Push(level.maptime);
		nobodyHow.Push(how);
		a.target = null;
	}

	// the move a missile is about to make (one tic of its speed) goes through a line that is a portal now
	bool WillCross(Actor a)
	{
		Vector2 from = a.pos.xy, to = a.pos.xy + a.vel.xy;
		for (int i = 0; i < portalLines.Size(); i++)
		{
			Line l = level.lines[portalLines[i]];
			if (!l.getPortalDestination()) continue;
			double at;
			if (AjarSight.Crosses(l, from, to, 0, at)) return true;
		}
		return false;
	}

	override void WorldTick()
	{
		if (!Here()) return;
		bool on = On();
		for (int i = shots.Size() - 1; i >= 0; i--)
		{
			Actor a = shots[i];
			if (!a || !a.bMissile)
			{
				shots.Delete(i);
				shotAngle.Delete(i);
				shotX.Delete(i);
				shotY.Delete(i);
				continue;
			}
			double ang = VectorAngle(a.vel.x, a.vel.y);
			// after the move: turned or jumped (a crossing the look before the move did not see)
			bool turned = abs(Actor.DeltaAngle(ang, shotAngle[i])) > 30 && a.vel.xy.Length() > 0.5;
			bool jumped = (a.pos.xy - (shotX[i], shotY[i])).Length() > a.vel.Length() + 16;
			if (on && a.target && (turned || jumped)) MakeNobodys(a, 2);
			// before the move
			if (on && a.target && WillCross(a)) MakeNobodys(a, 1);
			shotAngle[i] = ang;
			shotX[i] = a.pos.x;
			shotY[i] = a.pos.y;
		}
		if (!sideSaid && h) SideBySide();
	}

	// a monster hurt by a nobody's missile (or its blast) is not set on it: it turns back to nobody
	override void WorldThingDamaged(WorldEvent e)
	{
		if (!Here() || !e.Thing || !e.Thing.bIsMonster) return;
		Actor src = e.DamageSource;
		if (!src || !(IsNobodys(src) || IsNobodys(e.Inflictor) && src == e.Inflictor)) return;
		if (e.Thing.target == src)
		{
			e.Thing.target = null;
			e.Thing.threshold = 0;
			unblamed++;
		}
	}

	void SideBySide()
	{
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next()))
		{
			if (!d.IsPair() || !d.frame) continue;
			AjarDoor tw = d.Twin();
			if (!tw || !tw.frame || !d.args[0]) continue;
			int a = d.frame.args[0], b = tw.frame.args[0];
			if (a >= 111 && a <= 114 && b >= 111 && b <= 114)
			{
				sideSaid = true;
				h.Say("Side by side: what goes in by one leaf\ncomes out of the other, heading back.");
				return;
			}
		}
	}

	void Lever(int kind, Actor who)
	{
		if (kind == 1 && !companyOpen)
		{
			companyOpen = true;
			companyAt = level.maptime;
			level.ExecuteSpecial(11 /* Door_Open */, null, null, false, COMPANY_TAG, 32);
		}
		else if (kind == 2)
		{
			let cv = CVar.FindCVar("ajar_shot_nobodys");
			int now = cv.GetInt() ? 0 : 1;
			cv.SetInt(now);
			if (h) h.Say(now ? "A shot through a door is nobody's: ON." : "A shot through a door is nobody's: OFF.");
		}
	}
}
