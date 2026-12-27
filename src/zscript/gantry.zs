// A WINDOW HALL'S SECOND WAVE, fought by two goes at once (PLAN.md, "MAP33: the gantry fight and part 3 seen ahead:
// the rough version" and "...: the full version"; the hall and its watch: third.zs). AjarThirdSecond things (20176, ajarthird.second: args[0] the
// monster's editor number, args[1] the hall's) name a hall that an AjarThirdWatch watches: the place over it (MAP33's
// gantry over the turbine hall) that an earlier self crosses. With them the watch is no paradox. Instead:
//  * in the watched self's own go (MAP33's go 1) the wave comes when the player first stands in the place, alive, and
//    fights the player there; what the player fires from the place is written in the take, as in a common place's
//    fight. Nothing waits for its death.
//  * in the hall's go (go 2) it comes at the tic that self comes into the place by its record (watchTic), at the same
//    points. The self there can be shot (never harmed) and fires again what it fired from there, aimed again at what
//    lives in the hall. The hall's win does not wait for it (it never stands between that go and its plate): its
//    death, whoever's shots did it, opens the hall's STORES, the shutters of the AjarThirdWin things with args[2] 2
//    (ajarthird.win, wave=True), shut until then; in a later go they open at the tic they did (gwDone).
//  * in a later go the hall's record shows all of it (its missiles and puffs too): nothing comes, nothing is fired.
// At the start of each go up to the hall's own what the go before left of the wave goes, and the kill counters with it.
// One such hall to a map. And AjarThirdEmptied (20177, ajarthird.emptied): what lies to be picked up in its sector is
// not seen before go args[0].

class AjarThirdSecond : AjarThirdMark {}
class AjarThirdEmptied : AjarThirdMark {}

extend class AjarTimeHandler
{
	Array<AjarThirdSecond> seconds;
	Array<AjarThirdEmptied> emptied;
	int gwHi, gwW;              // the hall and the watch (indices; gwHi is only right with a wave: GantryOn)
	int gwCame;                 // the tic of this go at which the wave came (-1: not yet)
	int gwDone;                 // the tic of the hall's go at which all of it was dead (-1: not; kept for the later goes)
	Array<Actor> gwMon;         // the wave's monsters of this go, and which of them count as kills
	Array<int> gwKill;
	// the tests: what the watched self fired again from the place in this go, of that what hit, the damage it did
	// (gwDealt all of it in the hall; gwDealt1 what of it was not the wave's: the first fight's, the wave come before it is won)
	int gwShots, gwHits, gwDealt, gwDealt1;

	bool GantryOn() { return seconds.Size() > 0; }

	// ThirdLoaded, last.
	void GantryLoaded()
	{
		let ei = ThinkerIterator.Create("AjarThirdEmptied");
		AjarThirdEmptied e;
		while (e = AjarThirdEmptied(ei.Next())) emptied.Push(e);
		let it = ThinkerIterator.Create("AjarThirdSecond");
		AjarThirdSecond a;
		while (a = AjarThirdSecond(it.Next())) seconds.Push(a);
		if (!seconds.Size()) return;
		gwCame = gwDone = gwHi = gwW = -1;
		int n = seconds[0].args[1];
		gwHi = HallIx(n);
		for (int i = 0; i < watches.Size(); i++) if (watches[i].args[1] == n) gwW = i;
		if (gwHi < 0 || gwW < 0) seconds.Clear();
	}

	int GantrySelf() { return watches[gwW].args[2] - 1; }       // the watched self (index)
	int GantryPart() { return halls[gwHi].args[1]; }            // the hall's go
	bool OnGantry(Vector2 p) { return SecTagged(p, watches[gwW].args[0]); }

	// A go begins (before the halls': ThirdHallsBegin).
	void GantryBegin(PlayerPawn mo)
	{
		for (int i = 0; i < emptied.Size(); i++)
		{
			let it = ThinkerIterator.Create("Inventory");
			Inventory v;
			while (v = Inventory(it.Next()))
				if (!v.owner && !v.bDropped && v.CurSector == emptied[i].CurSector) v.bInvisible = tgo < emptied[i].args[0];
		}
		if (!GantryOn()) return;
		if (tgo <= GantryPart()) { GantryClear(mo); gwDone = -1; }
		gwMon.Clear(); gwKill.Clear();          // (after the hall's go they are the hall's: held unseen under its record)
		gwCame = -1;
		gwShots = gwHits = gwDealt = gwDealt1 = 0;
	}

	// (their missiles have no shooter then: CommonClear takes them)
	void GantryClear(PlayerPawn mo) { ClearGroup(gwMon, gwKill, mo); }

	// A group's monsters go, and the kill counters lose them (also bars.zs's).
	void ClearGroup(Array<Actor> mon, Array<int> kill, PlayerPawn mo)
	{
		for (int i = 0; i < mon.Size(); i++)
		{
			Actor m = mon[i];
			if (m && m.health > 0) m.ClearCounters();
			else if (kill[i])
			{
				level.total_monsters--;
				level.killed_monsters--;
				if (mo.player && mo.player.killcount > 0 && !multiplayer) mo.player.killcount--;
			}
			if (m) m.Destroy();
		}
	}

	// ThirdTick, after the earlier selves are where they are, before the fights.
	void GantryTick(PlayerPawn mo)
	{
		if (!GantryOn()) return;
		if (gwCame >= 0)
		{
			if (tgo != GantryPart() || gwDone >= 0 || GantryLives()) return;
			gwDone = ot;
			LastSay(GantryWords("THIRD_SECONDDEAD"));
			return;
		}
		bool now;
		if (tgo == GantrySelf() + 1) now = mo.health > 0 && OnGantry(mo.pos.xy);
		else now = tgo == GantryPart() && watchTic[gwW] >= 0 && ot >= watchTic[gwW];
		if (now) GantryCome(mo);
	}

	bool GantryLives()
	{
		for (int i = 0; i < gwMon.Size(); i++) if (gwMon[i] && gwMon[i].health > 0) return true;
		return false;
	}

	// (ThirdShutters) Are hall i's stores open?
	bool GantryStores(int i)
	{
		return GantryOn() && i == gwHi && tgo >= GantryPart() && gwDone >= 0 && ot >= gwDone;
	}

	void GantryCome(PlayerPawn mo)
	{
		gwCame = ot;
		for (int i = 0; i < seconds.Size(); i++)
		{
			AjarThirdSecond c = seconds[i];
			class<Actor> cls = AjarHandler.AmbushClass(c.args[0]);
			if (!cls) continue;
			Actor m = Actor.Spawn(cls, c.pos, ALLOW_REPLACE);
			if (!m) continue;
			// somebody stands there: beside it
			for (int a = 0; a < 8 && !m.TestMobjLocation(); a++) m.SetOrigin(c.pos + (cos(45 * a), sin(45 * a), 0) * 80, false);
			m.angle = c.angle;
			m.bAmbush = false;
			Actor.Spawn("TeleportFog", m.pos, ALLOW_REPLACE);
			Actor t = GantryFirstTarget(m, mo);
			if (t)
			{
				m.target = t;
				m.SetState(m.SeeState);
			}
			gwMon.Push(m); gwKill.Push(m.bCountKill);
		}
		mo.A_StartSound("brain/spit", CHAN_AUTO, CHANF_DEFAULT, 1, ATTN_NONE);
		LastSay(GantryWords(tgo == GantryPart() ? "THIRD_SECOND2" : "THIRD_SECOND1"));
	}

	// The nearest it sees of the player and the self in the place (the player if it sees none).
	Actor GantryFirstTarget(Actor m, PlayerPawn mo)
	{
		int s = GantrySelf();
		Actor best = mo.health > 0 && m.CheckSight(mo) ? Actor(mo) : null;
		if (GantryThere(s) && m.CheckSight(ghosts[s]) && (!best || m.Distance3D(ghosts[s]) < m.Distance3D(best))) best = ghosts[s];
		if (!best && mo.health > 0) best = mo;
		return best;
	}

	static string GantryWords(string key)
	{
		string s = StringTable.Localize("$" .. key);
		return s == key ? "" : s;
	}

	// Is earlier self i in the place's fight now (the hall's go only)?
	bool GantryThere(int i)
	{
		if (!GantryOn() || i != GantrySelf() || tgo != GantryPart() || gwCame < 0 || i >= ghosts.Size() || !ghosts[i] || i >= takes.Size() - 1) return false;
		return ot < takes[i].x.Size() && !PaleAt(takes[i], ot) && OnGantry(ghosts[i].pos.xy);
	}

	// (LastRecordFire) Is what the player fires now written for the hall's go?
	bool GantryWrites(PlayerPawn mo)
	{
		return GantryOn() && tgo == GantrySelf() + 1 && gwCame >= 0 && mo.health > 0 && OnGantry(mo.pos.xy);
	}

	// (CommonAim) May a self's shot from `from` turn to a monster at `to`? From the place or the hall under it: to the
	// hall's. Else to the common place's.
	bool AimsAt(Vector2 from, Vector2 to)
	{
		if (GantryOn() && HallAt(from) == gwHi) return HallAt(to) == gwHi;
		return InCommon(to);
	}

	// (ThirdFuture) What is said when hall i is won and its wave is still to come ("": nothing of the wave's).
	string GantryWon(int i)
	{
		if (!GantryOn() || i != gwHi || gwCame >= 0 || watchTic[gwW] < ot) return "";
		return String.Format(GantryWords("THIRD_SECONDWAIT"), ThirdClock(watchTic[gwW]));
	}

	// (ThirdWind, ThirdWindHint) The tic the wave comes, while winding on would go to WIND_LEAD before it (else -1).
	int GantryNext()
	{
		if (!GantryOn() || tgo != GantryPart() || gwCame >= 0) return -1;
		return watchTic[gwW] - WIND_LEAD > ot ? watchTic[gwW] : -1;
	}

	// (CommonDamaged) the measure
	void GantryDamaged(WorldEvent e)
	{
		if (GantryOn() && e.DamageSource is "AjarGhost" && e.Thing.bIsMonster && HallAt(e.Thing.pos.xy) == gwHi)
		{
			gwDealt += e.Damage;
			if (gwMon.Find(e.Thing) == gwMon.Size()) gwDealt1 += e.Damage;
		}
	}
}
