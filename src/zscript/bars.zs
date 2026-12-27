// A PAIR BEHIND BARS between two parts of a map played in goes, used at the goes' start (PLAN.md, "MAP33: the Pair
// behind bars at the start: the rough version"; third.zs has the goes). The start of part 1 (MAP33's gatehouse S) and
// box 2, where go 2 begins, have a frame each, box 2's barred: nobody goes through, sight and shots do. One leaf of the
// Pair hangs in box 2's from the start and is not to be taken (ajarmap.pair(rusted=)); the other leans by S's. What is
// fired through from S goes down a lane that no later self can enter, and nowhere else (map_station.py, LANE).
//
//  * AjarThirdPair thing (20178, ajarthird.barred), one to a map: args[0] the line id of the near frame (part 1's),
//    args[1] of the far one (box 2's), args[2] the tag of the AjarShutter of the LOCKER.
//  * AjarThirdCaged things (20179, ajarthird.caged): a monster in the CAGE, the end of that lane, behind a
//    railing; args[0] its Doom editor number, facing the thing's angle.
//
//  1. At the start of every go the cage's monsters stand there again, alive, idle and in ambush: they wake when they
//     see the player straight or are hurt. A door shows them nobody (AjarSense is taken from them: they could not
//     come to it anyhow).
//  2. In go 1, from the first tic the Pair is open, what the player fires before the near frame (PAIR_ZONE) is written
//     in the take. In a later go the first self hangs the leaf again at its tic (goes.zs), and while the Pair is
//     open and it stands there it can be shot (never harmed) and fires it again, really, aimed again at what lives
//     in the cage (as in the yard: common.zs, AIM_AGAIN).
//  3. When all of the cage is dead, whoever did it, the locker opens for the go. What still lives in a later go at the
//     tic the go before had them all dead dies (the yard's rule).

class AjarThirdPair : AjarThirdMark {}
class AjarThirdCaged : AjarThirdMark {}

extend class AjarTimeHandler
{
	const PAIR_ZONE = 640;      // before the near frame: so far from its middle, on its room's side
	AjarThirdPair pairMark;
	Array<AjarThirdCaged> caged;
	Array<Actor> cgMon;         // the cage's monsters of this go, and which of them count as kills
	Array<int> cgKill;
	int cgDone, cgEnd;          // the tic of this go at which all of them were dead (-1: not yet); the go before's
	int cgFell;                 // how many died at cgEnd in this go (the tests)
	int prOpened;               // the first tic of this go the Pair was open (-1: not yet)
	int prShots, prHits, prDealt;       // what the first self fired again in this go, what hit, the damage (the tests)
	int prHurt;                 // ... and the damage it did to a later self (the tests: none)
	int prFirst;                // the tic of go 1 the Pair was first open (-1: never): the timetable's

	// ThirdLoaded, last.
	void PairLoaded()
	{
		pairMark = AjarThirdPair(ThinkerIterator.Create("AjarThirdPair").Next());
		cgDone = cgEnd = prOpened = prFirst = -1;
		if (!pairMark) return;
		let it = ThinkerIterator.Create("AjarThirdCaged");
		AjarThirdCaged c;
		while (c = AjarThirdCaged(it.Next())) caged.Push(c);
	}

	// A go begins (beside GantryBegin).
	void PairBegin(PlayerPawn mo)
	{
		if (!pairMark) return;
		ClearGroup(cgMon, cgKill, mo);          // gantry.zs
		cgMon.Clear(); cgKill.Clear();
		cgEnd = cgDone;
		if (tgo == 1) prFirst = -1;
		cgDone = prOpened = -1;
		cgFell = prShots = prHits = prDealt = prHurt = 0;
		// what the dead dropped in the cage goes with them
		Array<Actor> gone;
		let it = ThinkerIterator.Create("Inventory");
		Inventory v;
		while (v = Inventory(it.Next()))
			if (!v.owner && v.bDropped && caged.Size() && v.CurSector == caged[0].CurSector) gone.Push(v);
		for (int i = 0; i < gone.Size(); i++) gone[i].Destroy();
		for (int i = 0; i < caged.Size(); i++)
		{
			class<Actor> cls = AjarHandler.AmbushClass(caged[i].args[0]);
			if (!cls) continue;
			Vector2 p = caged[i].pos.xy;
			Actor m = Actor.Spawn(cls, (p, level.PointInSector(p).floorplane.ZAtPoint(p)), ALLOW_REPLACE);
			if (!m) continue;
			m.angle = caged[i].angle;
			m.bAmbush = true;
			cgMon.Push(m); cgKill.Push(m.bCountKill);
		}
	}

	bool PairOpen()
	{
		if (!pairMark) return false;
		AjarFrame f = Doors().FindFrame(pairMark.args[0]);
		return f && f.door && f.door.args[0] == pairMark.args[1];
	}

	bool InPairZone(Vector2 p)
	{
		Line l = Doors().FindLine(pairMark.args[0]);
		if (!l) return false;
		Vector2 d = p - (l.v1.p + l.delta / 2);
		return d.Length() <= PAIR_ZONE && d dot (l.delta.y, -l.delta.x) > 0;
	}

	bool CagedLives()
	{
		for (int i = 0; i < cgMon.Size(); i++) if (cgMon[i] && cgMon[i].health > 0) return true;
		return false;
	}

	// ThirdTick, after the earlier selves have done what they did to doors, before the fights.
	void PairTick(PlayerPawn mo)
	{
		if (!pairMark) return;
		for (int i = 0; i < cgMon.Size(); i++) if (cgMon[i]) cgMon[i].TakeInventory("AjarSense", 1);
		// nobody walks through from the near side: the bars 16 behind the opening are too near to stop who comes through it
		// (the engine looks at no lines on the far side of a portal; tried: the player stood in them)
		Line near = Doors().FindLine(pairMark.args[0]);
		if (near) near.flags |= Line.ML_BLOCKING;
		if (prOpened < 0 && PairOpen())
		{
			prOpened = ot;
			if (tgo == 1) { prFirst = ot; FireFrom(mo); }       // last.zs: what the player fires is followed from now
		}
		if (cgDone >= 0 || !cgMon.Size()) return;
		if (cgEnd >= 0 && ot >= cgEnd)
		{
			for (int i = 0; i < cgMon.Size(); i++)
			{
				Actor a = cgMon[i];
				if (!a || a.health <= 0) continue;
				a.DamageMobj(null, null, a.health, 'Massacre', DMG_FORCED | DMG_NO_ARMOR | DMG_THRUSTLESS);
				cgFell++;
			}
		}
		if (CagedLives()) return;
		cgDone = ot;
		LastSay(GantryWords(tgo == 1 ? "THIRD_CAGED1" : "THIRD_CAGED2"));
	}

	// (ThirdShutters) the locker
	void PairShutter(bool now)
	{
		if (!pairMark) return;
		AjarShutter s = FindShutter(pairMark.args[2]);
		if (s) HoldShutter(s, cgDone >= 0, now);
	}

	// (LastRecordFire) Is what the player fires followed, and is it written now?
	bool PairFollows() { return pairMark && tgo == 1 && prOpened >= 0; }
	bool PairWrites(PlayerPawn mo) { return PairFollows() && mo.health > 0 && PairOpen() && InPairZone(mo.pos.xy); }

	// Is earlier self i at the bars now, the Pair open?
	bool PairThere(int i)
	{
		if (!pairMark || i != 0 || tgo < 2 || prOpened < 0 || i >= ghosts.Size() || !ghosts[i] || i >= takes.Size() - 1) return false;
		return ot < takes[i].x.Size() && !PaleAt(takes[i], ot) && PairOpen() && InPairZone(ghosts[i].pos.xy);
	}

	// Where p, a place on the far frame's side, is seen from the near one's through the door.
	Vector3 PairSeen(Vector3 p)
	{
		Line a = Doors().FindLine(pairMark.args[0]), b = Doors().FindLine(pairMark.args[1]);
		Vector2 ua = a.delta.Unit(), ub = b.delta.Unit();
		Vector2 r = p.xy - (b.v1.p + b.delta / 2);
		Vector2 q = a.v1.p + a.delta / 2 - ua * (r dot ub) - (ua.y, -ua.x) * (r dot (ub.y, -ub.x));
		return (q, p.z + a.frontsector.floorplane.ZAtPoint(q) - b.frontsector.floorplane.ZAtPoint(p.xy));
	}

	// The nearest living monster of the cage within AIM_AGAIN degrees of `ang` that a shot from self g comes to through
	// the opening, and the shot's angle and pitch.
	Actor PairAim(AjarGhost g, double from, out double ang, out double pitch)
	{
		Actor best = null;
		double bd = 1e12, a0 = ang;
		for (int i = 0; i < cgMon.Size(); i++)
		{
			Actor m = cgMon[i];
			if (!m || m.health <= 0) continue;
			Vector3 d = PairSeen(m.pos + (0, 0, m.height / 2)) - (g.pos + (0, 0, from));
			double a = VectorAngle(d.x, d.y), p = -atan2(d.z, max(1., d.xy.Length()));
			if (abs(Actor.DeltaAngle(a0, a)) > AIM_AGAIN || d.Length() >= bd) continue;
			FLineTraceData t;
			if (!g.LineTrace(a, 8192, p, 0, from, 0, 0, t) || t.HitType != TRACE_HitActor) continue;
			if (cgMon.Find(t.HitActor) == cgMon.Size() && !(t.HitActor && t.HitActor.player)) continue;     // (the later self in the way: the shot is theirs)
			bd = d.Length();
			best = m;
			ang = a; pitch = p;
		}
		return best;
	}

	// (CommonAimHitscan)
	bool PairAimHitscan(AjarGhost g, out double ang, out double pitch)
	{
		double a = g.angle, p;
		if (!PairAim(g, g.height / 2 + 8, a, p)) return false;
		ang = a; pitch = p;
		return true;
	}

	// (CommonAimMissile) One still on the near side is sent at such a monster's place as the door shows it, one that was
	// through the opening when it was written down at the monster.
	void PairAimMissile(AjarGhost g, Actor m)
	{
		prShots++;
		double a = g.angle, p;
		Actor t = PairAim(g, g.height / 2 + 8, a, p);
		if (!t) return;
		Vector3 to = t.pos + (0, 0, t.height / 2);
		if (InPairZone(m.pos.xy)) to = PairSeen(to);
		m.vel = (to - m.pos).Unit() * m.vel.Length();
	}

	// (ThirdSchedule) go 2's timetable: when the first self is at the bars, if he hung the leaf: from that tic to the last
	// one at which he stands near them.
	const PAIR_NEAR = 128;
	void PairSchedule()
	{
		if (!pairMark || tgo != 2 || prFirst < 0 || !takes.Size()) return;
		Line l = Doors().FindLine(pairMark.args[0]);
		AjarTake t = takes[0];
		int last = prFirst;
		if (l) for (int j = prFirst; j < t.x.Size(); j++)
			if (InPairZone((t.x[j], t.y[j])) && ((t.x[j], t.y[j]) - (l.v1.p + l.delta / 2)).Length() <= PAIR_NEAR) last = j;
		tLine.Push(String.Format("1 is at the bars  %s to %s", ThirdClock(prFirst), ThirdClock(last)));
		tColor.Push(Font.CR_YELLOW);
	}

	// (CommonDamaged) the measure
	void PairDamaged(WorldEvent e)
	{
		if (pairMark && e.DamageSource is "AjarGhost" && e.Thing.player) prHurt += e.Damage;
		if (pairMark && e.DamageSource is "AjarGhost" && cgMon.Find(e.Thing) < cgMon.Size()) prDealt += e.Damage;
	}
}
