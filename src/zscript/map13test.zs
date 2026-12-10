// MAP13 "Sight Unseen", the Trio's ring (tools/map_institute3.py; PLAN.md, "MAP13: the Trio's ring"): its views and
// the ring's cases. MAP=MAP13 MODE=n tools/smoke.sh <dir> (TIMEOUT 400 or more on a busy machine):
//   2  the views (tools/smoke_MAP13_2.cfg: a screenshot at 20 + 40 n): the level's old seven, then the ring bench as
//      found, its plate and chart, the black frames, II and III face to face, the ring whole seen from the hall, the
//      beam crossing the bench (through the window and inside), RETURN lit, the strongroom shut and open
//   3  the ring's cases: the refusals by real USE, II and III a Pair (walked), the shots that must not come home and
//      the one that does (the beam's log), a monster and the player in the line; the first leaf's ambush
// Every monster the level places is taken out at the start (the views are of the rooms; a monster in a line would
// stop the beam), and the autotest's way with ambushers holds: one that comes is logged and taken out.
// The walk (MODE 1) is map13.zs's.
extend class AjarHandler
{
	const SU_EMITTER = 721;
	const SU_STRONG = 316;      // the strongroom's steel door (its mouth line, store side)
	int suCur, suT;             // the timeline: where the next segment starts, the tic within the current one
	int suFired;                // the tic the beam was last fired
	bool suBeamSeen, suLamp;
	Vector3 suBeamWas;
	int suBeamCrossings, suReturnAt;
	string suLast;              // where the last beam ended
	bool suCleared;

	bool SuSeg(int t, int n) { bool now = t >= suCur && t < suCur + n; if (now) suT = t - suCur; suCur += n; return now; }
	bool SuAt(int t) { return SuSeg(t, 1); }

	AjarDoor SuLeaf(int idx)
	{
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next())) if (AjarTrio.IsTrio(d) && d.trioIdx == idx) return d;
		return null;
	}
	AjarDoor SuDoor(int colour)
	{
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next())) if (d.args[1] == colour && !d.IsPair()) return d;
		return null;
	}
	AjarTarget SuReturn()
	{
		let it = ThinkerIterator.Create("AjarTarget");
		AjarTarget x;
		while (x = AjarTarget(it.Next())) if (x.args[4]) return x;
		return null;
	}
	AjarTarget SuSensor(int tag)
	{
		let it = ThinkerIterator.Create("AjarTarget");
		AjarTarget x;
		while (x = AjarTarget(it.Next())) if (x.args[0] == tag) return x;
		return null;
	}
	// where each door leans when it hangs nowhere (the level's own places)
	void SuLeanHome(AjarDoor d)
	{
		if (!d) return;
		if (d.frame) Unhang(d.frame);
		if (carried == d) carried = null;
		d.carried = false;
		Vector3 p = (0, 0, 0);
		double ang = 270;
		if (AjarTrio.IsTrio(d)) p = (-352 + 64 * (d.trioIdx - 1), 684, 0);
		else if (d.args[1] == 1) { p = (-300, 850, 0); ang = 270; }
		else if (d.args[1] == 2) { p = (-200, 1040, 0); ang = 90; }
		else if (d.args[1] == 3) { p = (40, 440, 0); ang = 0; }
		else if (d.args[1] == 5) { p = (640, 1864, 0); ang = 270; }
		d.SetOrigin(p, false);
		d.angle = ang;
		d.Show();
	}
	// a door into a frame by the test's own hand (setting a case up; the cases themselves use real presses)
	void SuPut(AjarDoor d, int id)
	{
		if (carried == d) carried = null;
		if (d.frame) Unhang(d.frame);
		AjarFrame f = FindFrame(id);
		if (f.door) SuLeanHome(f.door);
		Hang(d, f);
	}
	void SuCarry(AjarDoor d)
	{
		if (carried == d) return;
		if (carried) SuLeanHome(carried);
		if (d.frame) d = Unhang(d.frame);
		carried = d;
		d.carried = true;
		d.Hide();
	}
	// everything down: every door leans at its place, the hand empty
	void SuClear()
	{
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next())) if (d.frame || d.carried) { if (d.IsPair()) { if (d.frame) Unhang(d.frame); if (carried == d) carried = null; d.carried = false; d.Show(); } else SuLeanHome(d); }
	}
	// RED, I, II, III in these frames (0: leaning), the rest down
	void SuRing(int red, int i1, int i2, int i3)
	{
		SuClear();
		if (red) SuPut(SuDoor(1), red);
		if (i1) SuPut(SuLeaf(1), i1);
		if (i2) SuPut(SuLeaf(2), i2);
		if (i3) SuPut(SuLeaf(3), i3);
	}
	void SuPose(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, level.PointInSector((x, y)).floorplane.ZatPoint((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
	}
	void SuPressUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	// 48 in front of a frame's mouth, facing it, and USE
	void SuUseAt(Actor mo, int id)
	{
		Line l = FindLine(id);
		AjarFrame f = FindFrame(id);
		Vector2 mouth = f.pos.xy;
		Vector2 d = (l.v1.p + l.v2.p) / 2 - mouth;          // from the frame thing (8 in front of the portal line) back
		Vector2 at = mouth - d.Unit() * 64;
		SuPose(mo, at.x, at.y, VectorAngle(d.x, d.y));
		SuPressUse(mo);
	}
	string SuWhere(Actor a) { return a ? String.Format("(%.0f,%.0f,%.0f) facing %.0f", a.pos.x, a.pos.y, a.pos.z, a.angle) : "gone"; }
	string SuLink(int id)
	{
		Line l = FindLine(id);
		Line d = l ? l.getPortalDestination() : null;
		return String.Format("%d%s", id, d ? String.Format(" onto %d", d.GetID(0)) : (l && (l.flags & Line.ML_BLOCKING)) ? " walled" : " open");
	}
	string SuLinks() { return SuLink(103) .. ", " .. SuLink(109) .. ", " .. SuLink(106) .. ", " .. SuLink(107) .. ", " .. SuLink(101) .. ", " .. SuLink(102); }
	void SuInfo(string s) { Console.Printf("AJARTEST info %s", s); }
	void SuCheck(string what, bool ok, string info = "")
	{
		Check(what, ok);
		if (info != "") SuInfo(what .. ": " .. info);
	}
	void SuNoMonsters()
	{
		if (suCleared) return;
		suCleared = true;
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster) { a.ClearCounters(); a.Destroy(); n++; }
		SuInfo(String.Format("%d monsters taken out", n));
	}

	// the beam: fired, its crossings, past the lamp, where it ends (once a tic)
	void SuFire(Actor mo, int t)
	{
		suFired = t;
		suBeamSeen = false;
		suLamp = false;
		suBeamCrossings = 0;
		suReturnAt = 0;
		suLast = "";
		Press(SU_EMITTER, mo);
	}
	AjarBeam SuBeam()
	{
		let it = ThinkerIterator.Create("AjarBeam");
		AjarBeam b, last;
		while (b = AjarBeam(it.Next())) if (b.bMissile) last = b;
		return last;
	}
	void SuWatchBeam(int t, bool log)
	{
		let ret = SuReturn();
		if (ret && ret.done && !suReturnAt) { suReturnAt = t - suFired; if (log) SuInfo(String.Format("RETURN set off %d tics after the button", suReturnAt)); }
		AjarBeam b = SuBeam();
		if (!b)
		{
			if (suBeamSeen && suLast == "")
			{
				suLast = String.Format("(%.0f,%.0f,%.0f)", suBeamWas.x, suBeamWas.y, suBeamWas.z);
				if (log) SuInfo(String.Format("beam ended %d tics after the button at %s, %d crossings", t - suFired, suLast, suBeamCrossings));
			}
			return;
		}
		if (suBeamSeen && (b.pos.xy - suBeamWas.xy).Length() > 40)
		{
			suBeamCrossings++;
			if (log) SuInfo(String.Format("beam crossing %d, %d tics after the button: in at (%.0f,%.0f,%.0f), out at (%.0f,%.0f,%.0f) heading %.0f",
				suBeamCrossings, t - suFired, suBeamWas.x, suBeamWas.y, suBeamWas.z, b.pos.x, b.pos.y, b.pos.z, b.angle));
		}
		if (!suLamp && suBeamCrossings > 0 && b.vel.x < 0 && b.pos.x < -380 && b.pos.y > 816 && b.pos.y < 1072)
		{
			suLamp = true;
			let em = OptOne("AjarEmitter");
			bool crossed = false;
			let wi = ThinkerIterator.Create("AjarShotWatch");
			AjarShotWatch w;
			while (w = AjarShotWatch(wi.Next())) if (w.shot == b) crossed = w.crossed;
			if (log) SuInfo(String.Format("beam past the lamp %d tics after the button: beam (%.0f,%.0f,%.0f), lamp (%.0f,%.0f,%.0f) height %.0f radius %.0f, its firer the lamp %d, rule N's watch: through a door %d",
				t - suFired, b.pos.x, b.pos.y, b.pos.z, em.pos.x, em.pos.y, em.pos.z, em.height, em.radius, b.target == em, crossed));
		}
		suBeamWas = b.pos;
		suBeamSeen = true;
	}

	// === MODE 3: the ring's cases ===========================================================================
	AjarTarget suRet;
	Actor suImp;
	string suSaid;
	int suHurtWas;
	void SightUnseenRing(Actor mo, int t)
	{
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		if (t == 1) SuNoMonsters();
		suRet = SuReturn();
		AjarDoor red = SuDoor(1), green = SuDoor(3), l1 = SuLeaf(1), l2 = SuLeaf(2), l3 = SuLeaf(3);
		suCur = 5;
		SuWatchBeam(t, true);
		// --- the black frames: the leaves found, and the refusals, by real presses ---------------------------------
		if (SuAt(t)) SuCheck("ringAsFound", l1 && l2 && l3 && !l1.frame && !l2.frame && !l3.frame && FindFrame(106) && FindFrame(107) && FindFrame(109)
			&& AjarTrio.IsBlackFrame(FindFrame(106)) && AjarTrio.IsBlackFrame(FindFrame(107)) && AjarTrio.IsBlackFrame(FindFrame(109)) && suRet && !suRet.done && !RoomOpen(SU_STRONG),
			String.Format("I %s, II %s, III %s; frames 106 %d/%d, 107 %d/%d, 109 %d/%d", SuWhere(l1), SuWhere(l2), SuWhere(l3),
			FindFrame(106).args[4], FindFrame(106).args[1], FindFrame(107).args[4], FindFrame(107).args[1], FindFrame(109).args[4], FindFrame(109).args[1]));
		if (SuAt(t)) { SuPose(mo, -352, 630, 90); SuPressUse(mo); }
		if (SuAt(t)) SuCheck("leafITakenByHand", carried == l1, said);
		if (SuAt(t)) { SuUseAt(mo, 101); }
		if (SuAt(t)) SuCheck("leafIRefusedAt101", carried == l1 && !FindFrame(101).door && said == "A BLACK leaf hangs only in a black frame here.", "said: " .. said);
		if (SuAt(t)) { SuUseAt(mo, 104); }
		if (SuAt(t)) SuCheck("leafIRefusedAt104", carried == l1 && !FindFrame(104).door && said == "A BLACK leaf hangs only in a black frame here.", "said: " .. said);
		if (SuAt(t)) { SuUseAt(mo, 106); }
		if (SuAt(t)) SuCheck("leafIRefusedAt106", carried == l1 && !FindFrame(106).door && said == "This frame takes BLACK II or III only.", "said: " .. said);
		if (SuAt(t)) { SuUseAt(mo, 109); }
		if (SuAt(t)) SuCheck("leafIHangsIn109", !carried && l1.frame == FindFrame(109) && l1.Shut(), "said: " .. said);
		if (SuAt(t)) { SuPose(mo, -288, 630, 90); SuPressUse(mo); }
		if (SuAt(t)) SuCheck("leafIITakenByHand", carried == l2, said);
		if (SuAt(t)) { SuUseAt(mo, 109); }
		if (SuAt(t)) SuCheck("leafIIRefusedAt109", carried == l2 && l1.frame == FindFrame(109) && said == "This frame takes BLACK I only.", "said: " .. said);
		if (SuAt(t)) { SuUseAt(mo, 103); }
		if (SuAt(t)) SuCheck("leafIIRefusedAt103", carried == l2 && !FindFrame(103).door && said == "A BLACK leaf hangs only in a black frame here.", "said: " .. said);
		if (SuAt(t)) { SuUseAt(mo, 107); }
		if (SuAt(t)) SuCheck("leafIIHangsIn107", !carried && l2.frame == FindFrame(107), "said: " .. said .. "; " .. SuLinks());
		if (SuAt(t)) { SuCarry(red); SuUseAt(mo, 109); }
		if (SuAt(t)) SuCheck("redRefusedAt109", carried == red && l1.frame == FindFrame(109) && said == "This frame takes BLACK I only.", "said: " .. said);
		if (SuAt(t)) { SuUseAt(mo, 106); }
		if (SuAt(t)) SuCheck("redRefusedAt106", carried == red && !FindFrame(106).door && said == "This frame takes BLACK II or III only.", "said: " .. said);
		if (SuAt(t)) { SuCarry(green); SuUseAt(mo, 106); }
		if (SuAt(t)) SuCheck("greenRefusedAt106", carried == green && !FindFrame(106).door && said == "This frame takes BLACK II or III only.", "said: " .. said);
		if (SuAt(t)) { SuUseAt(mo, 107); }
		if (SuAt(t)) SuCheck("greenRefusedSwapAt107", carried == green && l2.frame == FindFrame(107) && said == "This frame takes BLACK II or III only.", "said: " .. said);
		if (SuAt(t)) { SuUseAt(mo, 103); }
		if (SuAt(t)) SuCheck("greenHangsIn103", !carried && green.frame == FindFrame(103), "said: " .. said);
		if (SuAt(t)) { SuCarry(l3); SuUseAt(mo, 107); }
		if (SuAt(t)) SuCheck("leafIIISwappedForIIAt107", carried == l2 && l3.frame == FindFrame(107), "said: " .. said);
		if (SuAt(t)) { SuUseAt(mo, 106); }
		if (SuAt(t)) SuCheck("leafIIHangsIn106", !carried && l2.frame == FindFrame(106) && l3.frame == FindFrame(107) && l1.frame == FindFrame(109), "said: " .. said .. "; " .. SuLinks());
		// --- II and III alone face to face: a Pair; walked both ways -------------------------------------------------
		if (SuAt(t)) SuRing(0, 0, 106, 107);
		if (SuAt(t)) SuCheck("pairFaceToFace", FindLine(106).getPortalDestination() == FindLine(107) && FindLine(107).getPortalDestination() == FindLine(106), SuLinks());
		if (SuSeg(t, 34))
		{
			if (suT == 0) SuPose(mo, -400, 496, 180);
			if (suT < 30) mo.vel.xy = (cos(mo.angle), sin(mo.angle)) * 8;
			if (suT == 33) { mo.vel = (0, 0, 0); SuCheck("walkedInto106OutOf107", InBox(mo, -544, 416, -96, 704) && mo.pos.x > -320 && abs(Actor.DeltaAngle(mo.angle, 180)) < 2, SuWhere(mo)); }
		}
		if (SuSeg(t, 34))
		{
			if (suT == 0) SuPose(mo, -240, 496, 0);
			if (suT < 30) mo.vel.xy = (cos(mo.angle), sin(mo.angle)) * 8;
			if (suT == 33) { mo.vel = (0, 0, 0); SuCheck("walkedInto107OutOf106", InBox(mo, -544, 416, -96, 704) && mo.pos.x < -320 && abs(Actor.DeltaAngle(mo.angle, 0)) < 2, SuWhere(mo)); }
		}
		// --- the shots that must not come home ---------------------------------------------------------------------
		// RED in 103, 109 empty (II and III face to face): out of 103 across the hall into a wall
		if (SuSeg(t, 260))
		{
			if (suT == 0) { SuRing(103, 0, 106, 107); SuPose(mo, -420, 1024, 0); SuFire(mo, t); }
			if (suT == 259) SuCheck("redIn103NothingIn109NotHome", !suRet.done && suLast != "", "beam ended at " .. suLast .. "; " .. SuLinks());
		}
		// I in 109, RED in 101: out of 101 across the hall into 102, empty
		if (SuSeg(t, 260))
		{
			if (suT == 0) { SuRing(101, 109, 106, 107); SuPose(mo, -420, 1024, 0); SuFire(mo, t); }
			if (suT == 259) SuCheck("redIn101NotHome", !suRet.done && suLast != "", "beam ended at " .. suLast .. "; " .. SuLinks());
		}
		// I in 109, RED in 103, only II on the bench (III leaning): I and II a Pair; the beam out of 106 into 107, empty
		if (SuSeg(t, 260))
		{
			if (suT == 0) { SuRing(103, 109, 106, 0); SuPose(mo, -420, 1024, 0); SuFire(mo, t); }
			if (suT == 259) SuCheck("onlyIIOnTheBenchStopsThere", !suRet.done && suBeamWas.x > -560 && suBeamWas.x < -80 && suBeamWas.y > 416 && suBeamWas.y < 704,
				"beam ended at " .. suLast .. "; " .. SuLinks());
		}
		// the ring whole, and a monster in the hall on the line: it takes the beam
		if (SuSeg(t, 260))
		{
			if (suT == 0)
			{
				SuRing(103, 109, 106, 107);
				suImp = Actor.Spawn("DoomImp", (384, 320, 0));
				let si = suImp.FindInventory("AjarSense");
				if (si) si.Destroy();
				suImp.angle = 90;
				suImp.tics = -1;
				SuPose(mo, -420, 1024, 0);
				SuFire(mo, t);
			}
			if (suT == 259)
			{
				SuCheck("monsterInTheLineStopsIt", !suRet.done && suImp && suImp.health < suImp.SpawnHealth(), String.Format("imp health %d; beam ended at %s", suImp ? suImp.health : -1, suLast));
				if (suImp) { suImp.ClearCounters(); suImp.Destroy(); }
			}
		}
		// ... and he himself on the line (in the hall)
		if (SuSeg(t, 260))
		{
			if (suT == 0) { SuPose(mo, 384, 240, 90); SuFire(mo, t); }
			if (suT == 259) SuCheck("playerInTheLineStopsIt", !suRet.done && (suBeamWas.xy - mo.pos.xy).Length() < 48, "beam ended at " .. suLast .. ", the player " .. SuWhere(mo));
		}
		// --- the one that does: RED in 103, I in 109, II and III face to face -----------------------------------
		if (SuSeg(t, 300))
		{
			if (suT == 0) { SuRing(103, 109, 106, 107); SuPose(mo, -420, 1024, 0); SuInfo("the shot: " .. SuLinks()); SuFire(mo, t); }
			if (suT == 299) SuCheck("ringWholeBeamComesHome", suRet.done && suReturnAt > 0 && suBeamCrossings == 4 && said == "The beam has come home.\nThe strongroom opens.",
				String.Format("RETURN at %d tics, %d crossings, said: %s", suReturnAt, suBeamCrossings, said));
		}
		if (SuSeg(t, 60))
		{
			if (suT == 59) SuCheck("strongroomOpens", RoomOpen(SU_STRONG), String.Format("ceiling %.0f", FindLine(SU_STRONG).backsector.CenterCeiling()));
		}
		// II and III the other way round, the other sensors untouched
		if (SuSeg(t, 300))
		{
			if (suT == 0) { suRet.done = false; SuRing(103, 109, 107, 106); SuPose(mo, -420, 1024, 0); SuInfo("II and III the other way round: " .. SuLinks()); SuFire(mo, t); }
			if (suT == 299) SuCheck("otherWayRoundComesHomeToo", suRet.done && suBeamCrossings == 4, String.Format("RETURN at %d tics", suReturnAt));
		}
		if (SuAt(t)) SuCheck("otherSensorsUntouched", !SuSensor(2).done && !SuSensor(3).done, String.Format("darkroom %d, BLUE's cell %d", SuSensor(2).done, SuSensor(3).done));
		// (the first leaf taken brought the bench's ambush: logged as "ambusher=... cause=70" by the autotest)
		if (SuAt(t)) { Console.Printf("AJARTEST ringDone=1 checks=%d failed=%d", checkCount, checkFails); }
	}

	// === MODE 2: the views (slot k: set up and posed at 40 k, the screenshot at 40 k + 20) =======================
	const SU_VIEWS = 27;
	const SU_FIRE_WINDOW = 763;      // a beam fired so that it is behind the window at the screenshot of slot 21 (860) ...
	const SU_FIRE_INSIDE = 803;      // ... and a second one so that it crosses the bench at slot 22's (900)
	void SightUnseenViews2(Actor mo, int t)
	{
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		if (t == 1) SuNoMonsters();
		if (!tourViews.Size()) SightUnseenViews();        // the level's old seven (map13.zs)
		int k = t / 40, at = t % 40;
		SuWatchBeam(t, false);       // two beams in flight at once: no crossings logged, only RETURN
		if (t == 1000) SuInfo(String.Format("RETURN set off %d tics after the first button", suReturnAt));
		if (t == SU_FIRE_WINDOW) SuFire(mo, t);
		if (t == SU_FIRE_INSIDE)
		{
			let em = AjarEmitter(OptOne("AjarEmitter"));
			if (em) em.Fire();
			SuInfo(String.Format("a second beam fired at %d", t));
		}
		if (t % 40 == 20 && k < SU_VIEWS) SuInfo(String.Format("view %d: %s; %s; beam %s; RETURN %d; strongroom %s", k, SuWhere(mo), SuLinks(),
			SuBeam() ? SuWhere(SuBeam()) : "none", SuReturn().done, RoomOpen(SU_STRONG) ? "open" : "shut"));
		if (k < 7)
		{
			if (at == 0) { SuPose(mo, tourViews[k * 5], tourViews[k * 5 + 1], tourViews[k * 5 + 3], tourViews[k * 5 + 4]); }
			return;
		}
		if (at != 0 && k != 14) return;
		switch (k)
		{
		case 7: SuPose(mo, -120, 600, 165); break;                     // the ring bench as found: its leaves, its plate, 106, the window
		case 8: SuPose(mo, -288, 470, 90, -12); break;                  // the Trio's plate over the three leaves
		case 9: SuPose(mo, -400, 640, 180, -8); break;                     // the chart of the ring
		case 10: SuPose(mo, 384, 200, 270, 4); break;                  // 109 in the hall's south wall: its trim and its plate
		case 11: SuPose(mo, -300, 470, 180, 4); break;                 // 106, the bench's west frame: its trim and its plate
		case 12: SuRing(0, 0, 106, 107); SuPose(mo, -320, 520, 180); break;      // II and III face to face: into 106
		case 13: SuPose(mo, -320, 470, 0); break;                      // ... into 107
		case 14:                                                       // walked into 106 (the screenshot mid-way) ...
			if (at == 0) SuPose(mo, -400, 496, 180);
			if (at < 30) mo.vel.xy = (cos(mo.angle), sin(mo.angle)) * 8;
			if (at == 30) mo.vel = (0, 0, 0);
			break;
		case 15: SuInfo("walked into 106: " .. SuWhere(mo)); break;    // ... and out of 107, still walking west
		case 16: SuRing(103, 109, 106, 107); SuPose(mo, 384, 330, 270); break;   // the ring whole, from the hall into leaf I
		case 17: SuPose(mo, 384, 120, 270); break;                     // ... closer
		case 18: SuPose(mo, -300, 900, 180); break;                    // RETURN and its plate behind the lamp
		case 19: SuPose(mo, 736, 1480, 90); break;                     // the strongroom from the store, shut: VIOLET through the bars, the steel door
		case 20: SuPose(mo, 384, 60, 90); break;                       // the hall seen out of 109, the ring whole (from inside it, facing north)
		case 21: SuPose(mo, -416, 860, 270); break;                // the beam crossing the bench, through the window
		case 22: SuPose(mo, -130, 590, 210); break;                 // ... and from inside the bench
		case 23: SuPose(mo, -420, 1024, 0); break;                     // from the button: the beam coming home up the range
		case 24: SuPose(mo, -300, 900, 180); break;                    // RETURN lit
		case 25: SuPose(mo, 736, 1480, 90); break;                     // the strongroom open
		case 26: SuPose(mo, 832, 1700, 135); break;                    // into the strongroom by its door: VIOLET
		}
	}
}
