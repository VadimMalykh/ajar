// The paradox lab (PLAN.md, "The fourth secret level: the paradox department",
// "The paradox lab: what it has to show" and "The paradox lab (built
// 2026-11-30)"; the map PDOX, tools/map_pdox.py; the tests pdoxtest.zs,
// MAP=PDOX MODE=1, 3..8 tools/smoke.sh). Rooms of goes (plate.zs) joined with
// THEN and NOW (then.zs) and with credit. Every rule here is switched on by
// the lab's own things only: a room of goes without an AjarPdoxRoom is as it
// was.
//
// Map contract:
//  * AjarPdoxRoom thing (20261): args[0] a room of goes' fight number (its
//    zones, time doors and box are a room of goes': time.zs, plate.zs);
//    args[1] the sector tag of its credit gate (0: none), args[2] the sector
//    tag of its way on, the gate's (0: none); args[4] the gate's "not before"
//    in seconds of the go's clock (the gate thing's own five args are the
//    shutter's); args[3] a frame (its line id)
//    whose clocked door is fixed: hung from the start (ajarthen.clocked
//    (frame=)), it and its other leaf are nailed to their frames from the
//    first tic (AjarDoor.nailer: the room thing), so that it takes no other
//    door and gives it up to nobody ("This doorway is part of the building").
//    MAP34: a room with two credit gates has a second AjarPdoxRoom of the
//    same fight number for the second gate (args[1] its tag, args[4] its own
//    "not before", args[2] and args[3] 0; PdoxRoom gives the one with the way
//    on); args[0] 0 with only args[3]: a fixed doorway outside any room of
//    goes (it only nails).
//  * AjarPdoxCause thing (20260): a long cause (then.zs, AjarThenCause: the
//    same args, its lever a line with Thing_Activate on its tid) whose lever
//    throws are a room of goes' (below).
//  * AjarCreditGate thing (20262): a shutter (shut.zs, AjarShutter: the same
//    args, ajartime.shutter) with a plate (ajartime.shutter_plate) that also
//    opens ON CREDIT (below). AjarCreditWay (20263): a shutter that is the
//    room's way on, open by the debts (below); it points (its angle) to the
//    side that leads out of the room.
//
// The rules (PLAN.md, the four new rules):
//  * A ROOM OF GOES MAY LIE IN TWO TIMES. Its hall's zones cover the hall NOW
//    and its copy THEN (the map's, nothing new in the engine): one clock, one
//    box; an earlier self is played where it was, THEN or NOW, and is seen
//    through the clocked doorway; touching it is the paradox at either time
//    (paradox.zs, by the zones).
//  * CAUSES ARE PUT BACK AND DONE AGAIN, AS DOORS ARE. When the room is first
//    entered (BeginGoes) every AjarPdoxCause standing in its zones is noted
//    with its setting. At the start of every go (NextGo) and when every go is
//    forgotten (Anew) each is at that setting again, and NOW's sectors with
//    it, at once (AjarThenHandler.Snap). Each go writes down what the player
//    did to a cause's lever (the go's tic, the cause, the setting it found,
//    the setting it made: AjarGoLog.cTic ...). An earlier self does it again
//    at its tic if the cause is then at the setting it found (a switch's
//    click where the self is); if not, it mimes it (nothing happens) and does
//    nothing more to that cause in this go (cBroken). The plate that forgets
//    forgets these with the logs.
//  * AN EARLIER SELF WHERE IT COULD NOT HAVE WALKED ENDS THE UNIVERSE. Each go
//    writes down, tic by tic, the height of the floor under the player's
//    middle (AjarTake.pdxFloor). While an earlier self's record runs, the
//    floor under its middle now is more than PDX_STEP off the floor it had
//    then, or there is less than PDX_ROOM between that floor and the ceiling
//    over it (a gate more than half shut): the universe ends where that self
//    is (EndUniverse, apart; MAP33's watch is the precedent). PDX_ROOM and not
//    the body's height: a gate's travel a tic or two later than in that go
//    (a plate pressed a tic later) is no paradox.
//  * CREDIT (changed after Vadim's first play, PLAN.md "The paradox lab after
//    Vadim's first play"). The credit gate opens ON CREDIT to the player who
//    comes up to it (alive, from either side, within APPROACH of its face and
//    before its width) while its plate is not pressed (PdoxPlateNow: by the
//    player or an earlier self, where they stand this tic), but no sooner than
//    the room thing's args[4] seconds of the go's clock (before then it stays
//    shut and says so, once each time the player comes up); it shuts behind
//    them once they are APPROACH beyond it, or have gone away. A tic is OWED
//    while it stands open on credit and the player's body is in the gate's
//    own sector (its rectangle grown by the player's radius): the passage, not
//    the coming up or the waiting by it; written in the go's log (owed). A
//    room may have more than one credit gate (MAP34's room 5, two): each
//    opens, shuts and is owed by itself (its own "not before", its own plate,
//    its owed tics marked with its tag), and every one of them must be paid.
//  * A MOMENT NOBODY HELD STAYS OWED (2026-12-02, PLAN.md "The gates: a moment
//    nobody held stays owed"; it replaces "the first owed tic whose plate is
//    not pressed ends the universe": what a later self has not done yet, a
//    still later self can do). Each go also writes down the stretches in which
//    a gate was wanted open on credit for the player (AjarGoLog.wFrom, wTo,
//    wGate); in every later go the gate is wanted open at those tics too (OR
//    the player's own credit), so it moves for the earlier self as it moved in
//    that self's go, and the self walks through an open gate. An owed tic of
//    an earlier go that comes with the gate's plate not pressed (by the player
//    or an earlier self: PdoxPlateNow) is a moment this go has left unheld
//    (pdxUnGo, pdxUnTic, pdxUnGate; forgotten at each go's start); the first
//    of each gate in a go is said, with its m:ss. A body in the gate's sector
//    while it stands open for an earlier self, its plate not pressed, owes its
//    passage as any other. The way on is open in a go only while that go
//    has run up no debt, has left no moment unheld, and every owed tic of the
//    earlier goes is past; so all is paid only in a go in which every owed
//    moment of every earlier go is held, and the go that ran up a
//    debt never leaves by it, and while it is shut it says why, once each
//    time the player comes up to it. Once the room is over (left by the way
//    on) it stays open. The plate that forgets forgets debts (they are in the
//    logs), and in a room with a credit gate it puts the player back where
//    they first came into the room (PdoxBegin keeps the place, the first tic
//    they stand there; PdoxAnew): its box lies past the gate, and a player
//    left there owing nothing would find the way on open with nothing paid.
//  * WHEN AND WHERE IT WAS OWED (MAP34's second version, 2026-12-01: "here I actually
//    don't see where previous me crossed what doors"). The first passage's line
//    names its moment, m:ss of the go, as the lever's does. On the go bar under
//    the clock (table.zs, TableBar; from go 2) every owed stretch of an earlier
//    go is a mark at its place, in its gate's colour (the gate thing's
//    user_colour; none: a plain one). Once this go is past it, held at every
//    tic, it is dimmed; one that this go left unheld at any tic stays lit and
//    has a red line under it (2026-12-02).
//  * No line the player reads says "credit" or "debt" (Vadim, 2026-12-01).
//    An earlier self never opens the gate on credit: it goes through it when
//    the gate is open for it (its go's record of the gate wanted open, above).

class AjarPdoxRoom : Actor
{
	bool nailed;
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	override void Tick()
	{
		Super.Tick();
		if (nailed || !args[3]) return;
		nailed = true;
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		AjarFrame f = h ? h.FindFrame(args[3]) : null;
		AjarDoor d = f ? f.door : null;
		if (!d) return;
		AjarDoor tw = d.Twin();
		d.nailer = self;
		d.Show();
		if (tw && tw.frame) { tw.nailer = self; tw.Show(); }
	}
}

// A long cause of a room of goes: the player's throws of its lever are written down (PdoxLeverLog).
class AjarPdoxCause : AjarThenCause
{
	override void Activate(Actor activator)
	{
		let th = AjarThenHandler.Get();
		if (!th) return;
		int found = setting, made = (setting + 1) % Settings();
		if (activator && activator.player)
		{
			let tm = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
			if (tm && tm.CrewLeverStill(self, activator)) return;     // crew.zs: nothing answers while the minute waits
			if (tm) tm.PdoxLeverLog(self, found, made);
			activator.A_StartSound("switches/normbutn", CHAN_AUTO);
		}
		th.SetCause(self, made, activator);
	}
}

// The credit gate: a shutter that its plate holds open, and that opens on credit (the header).
class AjarCreditGate : AjarShutter
{
	int user_colour;            // its colour (0xRRGGBB; 0: none): its owed stretches' marks on the go bar (table.zs)
	bool creditWant;            // the player has come up to it with its plate not pressed, or an earlier go's record
	                            // has it wanted open now (set each tic: PdoxCredit)
	bool onCredit;              // it stands open on credit (until it is shut or its plate pressed)
	bool refusedSaid;           // its "not before" said, once each time the player comes up

	override bool Wants() { return Held() || creditWant; }
}

// The lab's measures of a shutter (the credit gate, the way on).
extend class AjarShutter
{
	// where p is from its middle: along its way (from the side it is worked from: + on that side), and across it
	double, double Rel(Vector2 p)
	{
		Vector2 d = AngleToVector(angle), n = (-d.y, d.x), r = p - pos.xy;
		return r dot d, r dot n;
	}
	double HalfThick() { Know(); Vector2 d = AngleToVector(angle); return (abs(d.x) > abs(d.y) ? x2 - x1 : y2 - y1) / 2; }
	double HalfWidth() { Know(); Vector2 d = AngleToVector(angle); return (abs(d.x) > abs(d.y) ? y2 - y1 : x2 - x1) / 2; }
	// a's body is in its own sector (its rectangle grown by a's radius)
	bool Holds(Actor a)
	{
		Know();
		double r = a.radius;
		return !(a.pos.x + r <= x1 || a.pos.x - r >= x2 || a.pos.y + r <= y1 || a.pos.y - r >= y2);
	}
	// a has come up to it: within `reach` of its face, either side, and before its width
	bool Before(Actor a, double reach)
	{
		double along, across;
		[along, across] = Rel(a.pos.xy);
		return a.health > 0 && abs(across) <= HalfWidth() + 8 && abs(along) <= HalfThick() + reach;
	}
}

// The way on of a room with a credit gate: open by the debts (the header).
class AjarCreditWay : AjarShutter
{
	override bool Wants()
	{
		let th = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
		return th && th.PdoxWayOpen(args[0]);
	}
}

extend class AjarGoLog
{
	// the player's lever throws (AjarPdoxCause): at tic cTic, the cause of tid cTid, found at cFound, made cMade
	Array<int> cTic, cTid, cFound, cMade;
	int cNext;
	Array<int> cBroken;         // the causes this go's earlier self no longer does anything to, in this go
	Array<int> owed;            // the tics this go stood the credit gate open on credit (in order)
	Array<int> owedGate;        // ... and for each, the tag of the gate it was (a room may have two: MAP34)
	// the stretches in which a credit gate was wanted open on credit for the player: first tic, the tic after the
	// last, the gate's tag (in every later go it is wanted open then too: the earlier self finds it open)
	Array<int> wFrom, wTo, wGate;
}

extend class AjarTake
{
	Array<double> pdxFloor;     // the floor under the player's middle, tic by tic (the paradox lab)
}

extend class AjarTimeHandler
{
	const PDX_STEP = 24;            // an earlier self's floor more than this off: it could not have walked there
	const PDX_ROOM = 32;            // ... or less than this between floor and ceiling
	const CREDIT_APPROACH = 96;     // the player within this of the credit gate's face (either side) has come up to it

	bool pdxKnown;
	Array<AjarPdoxRoom> pdxRooms;
	Array<AjarThenCause> pdxCause;  // the causes of the room that is on, and their settings at its first entry
	Array<int> pdxFirst;
	bool pdxOnCredit;               // a credit gate of the room stands open on credit (until it is shut or its plate pressed)
	bool pdxWaySaid;                // said once each time the player comes up: the way on's "not yet" (each gate keeps its own "not before")
	int pdxRefusals, pdxWayRefusals;    // (the tests) how often each was said
	int pdxPassSaid;                // (the tests) how often the first passage on credit of a go was said
	int pdxUnheldSaid;              // (the tests) how often a gate's first moment left unheld in a go was said
	Array<int> pdxUnGo, pdxUnTic, pdxUnGate;    // this go: the owed tics of earlier goes left unheld (go from 0, tic, gate)
	int pdxMimes, pdxDone;          // (the tests) earlier selves' lever throws mimed, and done
	Vector3 pdxEntry;               // a room with a credit gate: where the player first came in (standing), and facing
	double pdxEntryA;
	bool pdxClock;                  // the room keeps the lab's rules: the go's clock is drawn from go 1 on (plate.zs, GoesClock)
	int pdxEntryState;              // 0 none, 1 came in in the air (kept the first tic they stand), 2 kept

	AjarPdoxRoom PdoxRoom(int k)
	{
		if (!pdxKnown)
		{
			pdxKnown = true;
			let it = ThinkerIterator.Create("AjarPdoxRoom");
			AjarPdoxRoom r;
			while (r = AjarPdoxRoom(it.Next())) pdxRooms.Push(r);
		}
		// (a room with two credit gates has two: the one with the way on is the room's, MAP34)
		AjarPdoxRoom found;
		for (int i = 0; i < pdxRooms.Size(); i++)
		{
			let r = pdxRooms[i];
			if (!r || r.args[0] != k) continue;
			if (!found || (r.args[2] && !found.args[2])) found = r;
		}
		return found;
	}

	bool PdoxTesting() { return CVar.GetCVar("ajar_autotest").GetInt() != 0; }
	double PdoxFloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZAtPoint(p); }
	double PdoxCeilAt(Vector2 p) { return level.PointInSector(p).ceilingplane.ZAtPoint(p); }

	// --- causes ----------------------------------------------------------------------------------
	// BeginGoes (plate.zs): the room is first entered; its causes as they are now are its first entry.
	void PdoxBegin()
	{
		pdxCause.Clear(); pdxFirst.Clear();
		PdoxCreditOff();
		pdxEntryState = 0;
		pdxClock = false;
		let r = PdoxRoom(fight);
		if (!r) return;
		pdxClock = true;
		if (r.args[1]) PdoxKeepEntry(players[consoleplayer].mo, true);
		let th = AjarThenHandler.Get();
		if (!th) return;
		if (!th.ready) th.Setup();          // (the first tic: the room begins before then.zs's first tic)
		for (int i = 0; i < th.causes.Size(); i++)
		{
			let c = th.causes[i];
			if (!(c is "AjarPdoxCause")) continue;
			int k, b;
			[k, b] = Where(c.pos.xy);
			if (k != fight) continue;
			pdxCause.Push(c); pdxFirst.Push(c.setting);
		}
	}

	// Every cause of the room at its first entry's setting, NOW with it at once.
	void PdoxPutBack()
	{
		let th = AjarThenHandler.Get();
		if (!th) return;
		for (int i = 0; i < pdxCause.Size(); i++)
		{
			let c = pdxCause[i];
			if (!c) continue;
			if (c.setting != pdxFirst[i]) th.SetCause(c, pdxFirst[i], null, true);
			th.Snap(c);
		}
	}

	// NextGo (plate.zs): a new go begins.
	void PdoxNextGo()
	{
		if (!PdoxRoom(fight)) return;
		PdoxPutBack();
		for (int i = 0; i < logs.Size(); i++) { logs[i].cNext = 0; logs[i].cBroken.Clear(); }
		PdoxCreditOff();
	}

	// A room with a credit gate: where the player first came in, kept the first tic they stand in it.
	void PdoxKeepEntry(Actor mo, bool first)
	{
		if (!mo || (!first && pdxEntryState != 1)) return;
		pdxEntryState = 1;
		if (mo.pos.z > mo.floorz + 1) return;           // (in the air, as from a drop: not yet)
		pdxEntry = mo.pos; pdxEntryA = mo.angle;
		pdxEntryState = 2;
	}

	// Anew (plate.zs): every go forgotten (the logs, with the throws and the debts, are gone already).
	// In a room with a credit gate the player is put back where they first came in (true), if it is free.
	bool PdoxAnew(PlayerPawn mo)
	{
		let r = PdoxRoom(fight);
		if (!r) return false;
		PdoxPutBack();
		PdoxCreditOff();
		if (!r.args[1] || pdxEntryState != 2 || !mo) return false;
		Vector3 was = mo.pos;
		mo.SetOrigin(pdxEntry, false);
		if (!mo.TestMobjLocation())
		{
			mo.SetOrigin(was, false);
			if (PdoxTesting()) Console.Printf("AJARTEST info pdox anew: the place of first entry is not free");
			return false;
		}
		mo.angle = pdxEntryA;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		at = 0;
		if (PdoxTesting()) Console.Printf("AJARTEST info pdox anew: back at (%d,%d) where room %d was first come into", mo.pos.x, mo.pos.y, fight);
		return true;
	}

	// EndGoes (plate.zs): the room is over.
	void PdoxEnd()
	{
		if (!PdoxRoom(fight)) return;
		PdoxCreditOff();
		pdxCause.Clear(); pdxFirst.Clear();
		pdxEntryState = 0;
		pdxClock = false;
	}

	// The player has thrown the lever of cause c (AjarPdoxCause.Activate): written down in this go's log.
	void PdoxLeverLog(AjarThenCause c, int found, int made)
	{
		if (!goes || phase != LIVE || !logs.Size() || !PdoxRoom(fight)) return;
		int k, b;
		[k, b] = Where(c.pos.xy);
		if (k != fight) return;
		AjarGoLog lg = logs[logs.Size() - 1];
		lg.cTic.Push(ot); lg.cTid.Push(c.tid); lg.cFound.Push(found); lg.cMade.Push(made);
		if (PdoxTesting()) Console.Printf("AJARTEST info pdox lever: go %d ot %d cause %d %d to %d", logs.Size(), ot, c.tid, found, made);
		Say(String.Format("The lever is thrown at %d:%02d of this go.\nBefore that moment the room is as it was; after it, as you made it.", ot / 35 / 60, ot / 35 % 60));
	}

	// Every earlier self throws the levers it threw, at its tic, if the cause is as it found it.
	void PdoxGhostLevers()
	{
		let th = AjarThenHandler.Get();
		if (!th) return;
		for (int i = 0; i < takes.Size() - 1 && i < logs.Size(); i++)
		{
			AjarGoLog lg = logs[i];
			AjarGhost g = i < ghosts.Size() ? ghosts[i] : null;
			for (; lg.cNext < lg.cTic.Size() && lg.cTic[lg.cNext] <= ot; lg.cNext++)
			{
				int e = lg.cNext, tid = lg.cTid[e];
				if (lg.cBroken.Find(tid) < lg.cBroken.Size()) continue;
				let c = th.FindCause(tid);
				if (!c) continue;
				if (c.setting != lg.cFound[e])
				{
					lg.cBroken.Push(tid);
					pdxMimes++;
					if (PdoxTesting()) Console.Printf("AJARTEST info pdox mimed: go %d's self at ot %d, cause %d at %d (it found %d)", i + 1, ot, tid, c.setting, lg.cFound[e]);
					continue;
				}
				th.SetCause(c, lg.cMade[e], g);
				pdxDone++;
				if (g) g.A_StartSound("switches/normbutn", CHAN_AUTO);
				if (PdoxTesting()) Console.Printf("AJARTEST info pdox done: go %d's self at ot %d, cause %d to %d", i + 1, ot, tid, lg.cMade[e]);
			}
		}
	}

	// --- every tic of the room (GoesTick, plate.zs, after the earlier selves' doors and presses) -------
	void PdoxTick(PlayerPawn mo)
	{
		let r = PdoxRoom(fight);
		if (!r) return;
		// the floor under the player, for this tic of the go's record (RecordTake has written its place)
		AjarTake t = takes[takes.Size() - 1];
		while (t.pdxFloor.Size() < t.x.Size() - 1) t.pdxFloor.Push(t.pdxFloor.Size() ? t.pdxFloor[t.pdxFloor.Size() - 1] : PdoxFloorAt(mo.pos.xy));
		if (t.pdxFloor.Size() < t.x.Size()) t.pdxFloor.Push(PdoxFloorAt(mo.pos.xy));
		if (r.args[1]) PdoxKeepEntry(mo, false);
		PdoxGhostLevers();
		PdoxCredit(mo, r);
		if (!paradox) PdoxWayTell(mo, r);
		if (paradox) return;
		PdoxWatch(mo);
	}

	// An earlier self where it could not have walked: the universe ends where it is.
	void PdoxWatch(PlayerPawn mo)
	{
		for (int i = 0; i < takes.Size() - 1 && i < ghosts.Size(); i++)
		{
			AjarGhost g = ghosts[i];
			AjarTake t = takes[i];
			if (!g || ot >= t.x.Size() || ot >= t.pdxFloor.Size()) continue;
			double f = PdoxFloorAt(g.pos.xy), c = PdoxCeilAt(g.pos.xy);
			if (abs(f - t.pdxFloor[ot]) > PDX_STEP)
			{
				if (PdoxTesting()) Console.Printf("AJARTEST info pdox floor: go %d's self at ot %d stood at %d, the floor there is at %d now", i + 1, ot, t.pdxFloor[ot], f);
				EndUniverse(mo, i, "You changed the past, and the way your earlier self took\nwas not there when it came. This timeline cannot be.", true);
				return;
			}
			if (c - f < PDX_ROOM)
			{
				if (PdoxTesting()) Console.Printf("AJARTEST info pdox room: go %d's self at ot %d, %d between floor and ceiling there now", i + 1, ot, c - f);
				EndUniverse(mo, i, "You changed the past, and where your earlier self went through\nthere was no way through. This timeline cannot be.", true);
				return;
			}
		}
	}

	// --- credit ---------------------------------------------------------------------------------------
	AjarCreditGate PdoxGate(int tag)
	{
		let it = ThinkerIterator.Create("AjarCreditGate");
		AjarCreditGate s;
		while (s = AjarCreditGate(it.Next())) if (s.args[0] == tag) return s;
		return null;
	}

	// Is a plate of the shutter `tag` pressed this tic: the player or an earlier self on it, where they stand now.
	bool PdoxPlateNow(int tag, Actor mo)
	{
		let it = ThinkerIterator.Create("AjarPlate");
		AjarPlate p;
		while (p = AjarPlate(it.Next()))
		{
			if (p.args[1] != tag) continue;
			if (p.On(mo)) return true;
			for (int i = 0; i < ghosts.Size(); i++) if (ghosts[i] && p.On(ghosts[i])) return true;
		}
		return false;
	}

	void PdoxCreditOff()
	{
		pdxOnCredit = false;
		pdxWaySaid = false;
		pdxUnGo.Clear(); pdxUnTic.Clear(); pdxUnGate.Clear();
		let it = ThinkerIterator.Create("AjarCreditGate");
		AjarCreditGate s;
		while (s = AjarCreditGate(it.Next())) s.creditWant = s.onCredit = s.refusedSaid = false;
	}

	// Does go log lg owe the gate `tag` at tic `tic`?
	bool PdoxOwes(AjarGoLog lg, int tic, int tag)
	{
		for (int j = 0; j < lg.owed.Size(); j++)
			if (lg.owed[j] == tic && (j >= lg.owedGate.Size() || lg.owedGate[j] == tag)) return true;
		return false;
	}

	// Was the gate `tag` wanted open on credit for the player of go log lg at tic `tic`?
	bool PdoxWanted(AjarGoLog lg, int tic, int tag)
	{
		for (int j = 0; j < lg.wFrom.Size(); j++)
			if (lg.wGate[j] == tag && lg.wFrom[j] <= tic && tic < lg.wTo[j]) return true;
		return false;
	}

	// This go: the gate `tag` wanted open on credit for the player at this tic (stretches, by gate).
	void PdoxWantLog(AjarGoLog lg, int tag)
	{
		for (int j = lg.wFrom.Size() - 1; j >= 0; j--)
		{
			if (lg.wGate[j] != tag) continue;
			if (lg.wTo[j] == ot) { lg.wTo[j] = ot + 1; return; }
			break;
		}
		lg.wFrom.Push(ot); lg.wTo.Push(ot + 1); lg.wGate.Push(tag);
	}

	// Go i's owed tic at the gate `tag` comes now and nobody holds it: this go has left that moment unheld.
	// Said once per gate per go, at its first such tic.
	void PdoxUnheld(int i, int tag)
	{
		bool gateSeen = false, goSeen = false;
		for (int k = 0; k < pdxUnGate.Size(); k++)
		{
			if (pdxUnGate[k] != tag) continue;
			gateSeen = true;
			if (pdxUnGo[k] == i) goSeen = true;
		}
		pdxUnGo.Push(i); pdxUnTic.Push(ot); pdxUnGate.Push(tag);
		if (!goSeen && PdoxTesting())
			Console.Printf("AJARTEST info pdox unheld: go %d's moment at ot %d (owed %d..%d) gate %d", i + 1, ot, PdoxOwedFirstOf(i, tag), PdoxOwedLastOf(i, tag), tag);
		if (gateSeen) return;
		pdxUnheldSaid++;
		Say(String.Format("At %d:%02d the gate let your earlier self through, and again nobody held it open.\nSomebody still must: in a later go, at that moment, stand on its plate.",
			ot / 35 / 60, ot / 35 % 60));
	}

	// Every credit gate of the room (one per AjarPdoxRoom of its fight that names one: the lab's rooms one,
	// MAP34's room 5 two), each by itself.
	void PdoxCredit(PlayerPawn mo, AjarPdoxRoom r)
	{
		if (!r.args[1]) return;
		bool any = false;
		for (int j = 0; j < pdxRooms.Size(); j++)
		{
			let rj = pdxRooms[j];
			if (!rj || rj.args[0] != r.args[0] || !rj.args[1]) continue;
			AjarCreditGate gate = PdoxGate(rj.args[1]);
			if (!gate) continue;
			PdoxCreditGate(mo, gate, rj.args[1], rj.args[4]);
			if (paradox) return;
			if (gate.onCredit) any = true;
		}
		pdxOnCredit = any;
	}

	// One credit gate (sector tag `tag`, opening on credit no sooner than `notBeforeS` seconds into the go).
	void PdoxCreditGate(PlayerPawn mo, AjarCreditGate gate, int tag, int notBeforeS)
	{
		bool pressed = PdoxPlateNow(tag, mo);
		// the earlier goes at this gate: wanted open as it was for them (their record), and their owed tics,
		// each one with its plate not pressed a moment this go leaves unheld (it stays owed)
		bool rec = false;
		for (int i = 0; i < takes.Size() - 1 && i < logs.Size(); i++)
		{
			if (PdoxWanted(logs[i], ot, tag)) rec = true;
			if (!pressed && PdoxOwes(logs[i], ot, tag)) PdoxUnheld(i, tag);
		}
		// this go: the gate opens on credit to the player who comes up to it with its plate not pressed,
		// no sooner than notBeforeS seconds into the go
		bool near = gate.Before(mo, CREDIT_APPROACH);
		int notBefore = notBeforeS * 35;
		bool was = gate.onCredit;
		if (!near) gate.refusedSaid = false;
		if (pressed) gate.onCredit = false;
		else if (near && (gate.onCredit || ot >= notBefore)) gate.onCredit = true;
		else if (near)
		{
			if (!gate.refusedSaid)
			{
				gate.refusedSaid = true;
				pdxRefusals++;
				Say(String.Format("This gate opens no sooner than %d:%02d.", notBefore / 35 / 60, notBefore / 35 % 60));
				if (PdoxTesting()) Console.Printf("AJARTEST info pdox gate refused at ot %d (not before %d) gate %d", ot, notBefore, tag);
			}
		}
		else if (gate.IsShut()) gate.onCredit = false;
		bool own = !pressed && near && gate.onCredit;
		AjarGoLog lg = logs[logs.Size() - 1];
		if (own) PdoxWantLog(lg, tag);
		gate.creditWant = own || rec;
		// owed: the passage only, the body in the gate's own sector while it stands open on credit, or open for
		// an earlier self (its record), its plate not pressed: nobody passes free
		if ((gate.onCredit || rec) && !pressed && gate.Holds(mo))
		{
			if (!PdoxOwedCount(logs.Size() - 1, tag))
			{
				pdxPassSaid++;
				// its moment said, as the lever's is (MAP34's second version, 2026-12-01)
				Say(String.Format("The gate let you through at %d:%02d of this go, and nobody held it open.\nSomebody must: in a later go, at that moment, stand on its plate.",
					ot / 35 / 60, ot / 35 % 60));
			}
			lg.owed.Push(ot);
			lg.owedGate.Push(tag);
		}
		if (PdoxTesting() && gate.onCredit != was) Console.Printf("AJARTEST info pdox credit %s at ot %d (go %d) gate %d", gate.onCredit ? "on" : "off", ot, logs.Size(), tag);
	}

	// The way on, shut to the player who comes up to it: why, once each time.
	void PdoxWayTell(PlayerPawn mo, AjarPdoxRoom r)
	{
		if (!r.args[2]) return;
		let it = ThinkerIterator.Create("AjarCreditWay");
		AjarCreditWay w;
		while (w = AjarCreditWay(it.Next())) if (w.args[0] == r.args[2]) break;
		if (!w) return;
		if (!w.Before(mo, CREDIT_APPROACH)) { pdxWaySaid = false; return; }
		if (pdxWaySaid || PdoxWayOpen(r.args[2])) return;
		pdxWaySaid = true;
		pdxWayRefusals++;
		Say("Not yet: the gate has still to be held open for the self who came through it.");
		if (PdoxTesting()) Console.Printf("AJARTEST info pdox way on refused at ot %d (go %d)", ot, logs.Size());
	}

	// AjarCreditWay: is the way on with sector tag `tag` open now?
	bool PdoxWayOpen(int tag)
	{
		if (!tag) return false;
		PdoxRoom(0);
		for (int j = 0; j < pdxRooms.Size(); j++)
		{
			let r = pdxRooms[j];
			if (!r || r.args[2] != tag) continue;
			int k = r.args[0];
			if (won.Find(k) < won.Size()) return true;          // the room is over: left by it
			if (!goes || fight != k || phase != LIVE || !logs.Size()) return false;
			int cur = logs.Size() - 1;
			if (logs[cur].owed.Size()) return false;            // this go ran up a debt
			if (pdxUnTic.Size()) return false;                  // ... or left an owed moment of an earlier go unheld
			for (int i = 0; i < cur; i++)
			{
				int n = logs[i].owed.Size();
				if (n && logs[i].owed[n - 1] >= ot) return false;     // a debt not paid yet
			}
			return true;
		}
		return false;
	}

	// (the tests) the debt of go i (from 0): its first and last owed tic, or -1
	int PdoxOwedFirst(int i) { return i < logs.Size() && logs[i].owed.Size() ? logs[i].owed[0] : -1; }
	int PdoxOwedLast(int i) { return i < logs.Size() && logs[i].owed.Size() ? logs[i].owed[logs[i].owed.Size() - 1] : -1; }
	// ... and of one gate (sector tag `tag`): how many owed tics, the first and the last (or -1)
	int PdoxOwedCount(int i, int tag)
	{
		int n = 0;
		if (i >= logs.Size()) return 0;
		for (int j = 0; j < logs[i].owed.Size(); j++) if (j >= logs[i].owedGate.Size() || logs[i].owedGate[j] == tag) n++;
		return n;
	}
	int PdoxOwedFirstOf(int i, int tag)
	{
		if (i >= logs.Size()) return -1;
		for (int j = 0; j < logs[i].owed.Size(); j++) if (j >= logs[i].owedGate.Size() || logs[i].owedGate[j] == tag) return logs[i].owed[j];
		return -1;
	}
	int PdoxOwedLastOf(int i, int tag)
	{
		if (i >= logs.Size()) return -1;
		for (int j = logs[i].owed.Size() - 1; j >= 0; j--) if (j >= logs[i].owedGate.Size() || logs[i].owedGate[j] == tag) return logs[i].owed[j];
		return -1;
	}
}
