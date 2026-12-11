// MAP13 "Sight Unseen", the Trio's ring (tools/map_institute3.py; PLAN.md, "MAP13: the Trio's ring"): its views and
// the ring's cases. MAP=MAP13 MODE=n tools/smoke.sh <dir> (TIMEOUT 400 or more on a busy machine):
//   2  the views (tools/smoke_MAP13_2.cfg: a screenshot at 20 + 40 n): the level's old seven, then the ring bench as
//      found, its plate and chart, the black frames, II and III face to face, the ring whole seen from the hall, the
//      beam crossing the bench (through the window and inside), RETURN lit, the strongroom shut and open
//   3  the ring's cases: the refusals by real USE, II and III a Pair (walked), the shots that must not come home and
//      the one that does (the beam's log), a monster and the player in the line; the first leaf's ambush
//   4  the trials hall, the classic package's MAP13 alone (build/ajar-classic.pk3 loaded): views, and a walk from the
//      start through the doorway in the optics hall's east wall to booths A and B and the find, and back (below)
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
		else if (d.args[1] == 3) { p = (d.SpawnPoint.x, d.SpawnPoint.y, level.PointInSector(d.SpawnPoint.xy).floorplane.ZatPoint(d.SpawnPoint.xy)); ang = d.SpawnAngle; }     // where it leans as loaded: the optics hall (40, 440), or in the classic package booth A in the trials hall (map_parts.LIVE13)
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
		case 19: SuPose(mo, 640, 1480, 90); break;                     // the strongroom from the store's middle aisle, shut: VIOLET through the bars
		case 20: SuPose(mo, 832, 1460, 90); break;                     // the strongroom's steel door, shut: STRONGROOM, OPENS ON RETURN
		case 21: SuPose(mo, -416, 860, 270); break;                // the beam crossing the bench, through the window
		case 22: SuPose(mo, -130, 590, 210); break;                 // ... and from inside the bench
		case 23: SuPose(mo, -420, 1024, 0); break;                     // from the button: the beam coming home up the range
		case 24: SuPose(mo, -300, 900, 180); break;                    // RETURN lit
		case 25: SuPose(mo, 832, 1460, 90); break;                     // the steel door open
		case 26: SuPose(mo, 840, 1800, 155); break;                    // in the strongroom: VIOLET
		}
	}

	// === MODE 4: the trials hall (the classic package's MAP13 only: tools/map_parts.py level13; PLAN.md, "MAP13: the
	// trials hall, as built"), alive since 2026-12-11 (map_parts.LIVE13, "the wings alive"): GREEN leans in booth A, the
	// level's monsters live on the trials hall's floor and in its north strip, taking GREEN springs an ambush there,
	// supplies lie by the annex for the way back, the doorway is open to monsters. MAP=MAP13 MODE=4 with
	// build/ajar-classic.pk3 loaded (tools/smoke.sh does when it is there); tools/smoke_MAP13_4.cfg: a screenshot at
	// 70 k + 35; TIMEOUT 900.
	// As loaded: GREEN where it leans in booth A, the residents by kind (deaf), none stuck, the ambush's spots on GREEN,
	// the supplies and the find, the doorway's lines open to monsters and a demon walked across them both ways, no music
	// of the wing's own, the TEAL leaf where it leans. The level's monsters are kept at load in this mode (ajar.zs
	// WorldLoaded) for these counts and the views, and taken out before the walk. Then the views (TR_VIEWS), then on foot
	// by the player's own forward key at a run from the level's start: through the doorway, along the corridor, south
	// through the mouth, across the hall to booth A; GREEN taken by a real USE press; the ambush comes (counted, the
	// optics hall's own on GREEN with it; views of it; then taken out); GREEN carried back the whole way into the optics
	// hall and hung in frame 102 by a real USE press.
	// The wing (MAP10's (x, y) at (x + 960, y + 384)): the doorway x 768..784, y 384..480; the corridor x 784..1568, y
	// 360..520, its turn south x 1440..1568 to the mouth at y 192; the trials hall's own corridor (the west annex) x
	// 1344..1792, y 0..192, the hall east of it (x 1792..2944, y -480..704), its north strip y 704..1120; booth A x
	// 2112..2240, booth B x 2496..2624, both y 712..832; closet 93 x 2368..2432, y 712..760.
	const TR_VIEWS = 16;
	const TR_SLOT = 70;          // a view's tics: posed at TR_SLOT k, its screenshot at TR_SLOT k + 35 (the cfg)
	const TR_RUN = 0x3200;
	const TR_CAUSE = 13;         // the ambush on GREEN first taken: 10 + GREEN (the optics hall's and the wing's)
	Array<double> trPathX, trPathY;
	int trPathI, trCur, trT, trAmbWas;
	bool trWalking;
	Vector2 trGoal;
	Actor trMedikit, trShells;
	AjarDoor trGreen, trCarry;

	bool TrSeg(int t, int n) { bool now = t >= trCur && t < trCur + n; if (now) trT = t - trCur; trCur += n; return now; }
	int TrPiece(Vector2 p) { return level.PointInSector(p).GetUDMFInt('user_piece'); }
	void TrPath(string pts)
	{
		trPathX.Clear(); trPathY.Clear(); trPathI = 0; trWalking = false;
		Array<string> p;
		pts.Split(p, ";");
		for (int i = 0; i < p.Size(); i++)
		{
			Array<string> xy;
			p[i].Split(xy, ",");
			if (xy.Size() == 2) { trPathX.Push(xy[0].ToDouble()); trPathY.Push(xy[1].ToDouble()); }
		}
	}
	void TrDrive(Actor mo)
	{
		if (!trWalking && trPathI < trPathX.Size()) { trGoal = (trPathX[trPathI], trPathY[trPathI]); trPathI++; trWalking = true; }
		if (!trWalking) return;
		Vector2 d = trGoal - mo.pos.xy;
		if (d.Length() < 12) { trWalking = false; mo.vel.xy = (0, 0); return; }
		let pp = PlayerPawn(mo);
		mo.angle = VectorAngle(d.x, d.y);
		pp.player.cmd.forwardmove = TR_RUN;
		pp.player.cmd.buttons = 0;
		pp.HandleMovement();
	}
	string TrWhere(Actor a)
	{
		return a ? String.Format("(%.0f,%.0f,%.0f) facing %.0f, sector %d, piece %d", a.pos.x, a.pos.y, a.pos.z, a.angle, a.CurSector.Index(), TrPiece(a.pos.xy)) : "gone";
	}
	// a walk on from where he stands along `pts`, `n` tics; at its end he is to be within 24 of the last point, in the
	// box x1 y1 x2 y2 and piece `piece` (0 MAP13's own, the corridor included; 1 the trials hall), and, while he
	// carries a door (trCarry), still carrying it
	void TrWalk(Actor mo, int t, string what, string pts, int n, double x1, double y1, double x2, double y2, int piece)
	{
		if (!TrSeg(t, n)) return;
		if (trT == 0) TrPath(pts);
		if (trT == n - 1)
		{
			Vector2 last = (trPathX[trPathX.Size() - 1], trPathY[trPathY.Size() - 1]);
			bool ok = (mo.pos.xy - last).Length() < 24 && InBox(mo, x1, y1, x2, y2) && TrPiece(mo.pos.xy) == piece
				&& (!trCarry || (carried == trCarry && trCarry.carried));
			SuCheck(what, ok, TrWhere(mo) .. (trCarry ? String.Format("; carrying %s; said: %s", carried ? carried.Label() : "nothing", said) : ""));
			trPathX.Clear(); trPathY.Clear(); trPathI = 0; trWalking = false; mo.vel.xy = (0, 0);
		}
	}
	Actor TrItem(class<Actor> c, double x, double y)
	{
		let it = ThinkerIterator.Create(c);
		Actor a;
		while (a = Actor(it.Next())) if ((a.pos.xy - (x, y)).Length() < 1) return a;
		return null;
	}
	bool TrInWing(Vector2 p) { return p.x > 768 && (p.x >= 1296 || p.y > 192 && p.y < 520); }
	// a demon across the doorway's line from (x0, 432) to (x1, 432) by TryMove, as a monster moves: where it ends
	double TrDemonAcross(double x0, double x1)
	{
		Actor d = Actor.Spawn("Demon", (x0, 432, 0));
		if (!d) return x0;
		double step = x1 > x0 ? 8 : -8;
		for (int i = 0; i < 40 && (x1 - d.pos.x) * step > 0; i++) if (!d.TryMove((d.pos.x + step, 432), true)) break;
		double at = d.pos.x;
		d.ClearCounters();
		d.Destroy();
		return at;
	}

	void SightUnseenTrials(Actor mo, int t)
	{
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		if (t == 1)
		{
			SuInfo(String.Format("skill %d (0-based; the counts below are Resident's, skill 2)", CVar.GetCVar("skill").GetInt()));
			// GREEN in booth A, facing south into the hall
			trGreen = SuDoor(3);
			SuCheck("trialsGreenLeansInBoothA", trGreen && !trGreen.frame && !trGreen.carried && (trGreen.pos.xy - (2176, 750)).Length() < 1
				&& abs(Actor.DeltaAngle(trGreen.angle, 270)) < 1 && TrPiece(trGreen.pos.xy) == 1 && trGreen.CurSector == level.PointInSector((2176, 790)),
				SuWhere(trGreen));
			// the residents, by kind; deaf; none stuck; nobody else in the wing
			static const Name cls[] = { 'ZombieMan', 'ShotgunGuy', 'DoomImp', 'Demon', 'ChaingunGuy', 'Revenant' };
			static const int want[] = { 2, 3, 4, 2, 1, 0 };
			Array<int> cnt;
			for (int k = 0; k < 6; k++) cnt.Push(0);
			int n = 0, deaf = 0, stuck = 0;
			string who = "";
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next()))
			{
				if (!a.bIsMonster || !TrInWing(a.pos.xy)) continue;
				n++;
				if (a.bAmbush) deaf++;
				if (!a.TestMobjLocation()) { stuck++; who = who .. String.Format("stuck: %s at (%.0f,%.0f) ", a.GetClassName(), a.pos.x, a.pos.y); }
				for (int k = 0; k < 6; k++) if (a.GetClassName() == cls[k]) cnt[k]++;
			}
			bool kinds = true;
			for (int k = 0; k < 6; k++) { who = who .. String.Format("%s %d ", cls[k], cnt[k]); if (cnt[k] != want[k]) kinds = false; }
			SuCheck("trialsResidents", n == 12 && deaf == 12 && stuck == 0 && kinds, String.Format("%d, deaf %d, stuck %d: %s", n, deaf, stuck, who));
			// the ambush's spots on GREEN: six in the wing (three demons, two imps, a revenant), the optics hall's four
			int inWing = 0, elsewhere = 0;
			string spots = "";
			let ai = ThinkerIterator.Create("AjarAmbush");
			while (a = Actor(ai.Next()))
			{
				if (a.args[0] != TR_CAUSE) continue;
				if (TrInWing(a.pos.xy)) { inWing++; spots = spots .. String.Format("%d at (%.0f,%.0f) ", a.args[1], a.pos.x, a.pos.y); }
				else elsewhere++;
			}
			SuCheck("trialsAmbushOnGreenReady", inWing == 6 && elsewhere == 4, String.Format("%d spots in the wing, %d in the optics hall: %s", inWing, elsewhere, spots));
			// the supplies and the find
			trMedikit = TrItem("Medikit", 2384, 736);
			trShells = TrItem("ShellBox", 2416, 736);
			bool by = TrItem("Stimpack", 1860, 30) && TrItem("Stimpack", 1860, 160) && TrItem("ClipBox", 1940, 96) && TrItem("ShellBox", 2000, 30) && TrItem("Medikit", 2000, 160);
			SuCheck("trialsSuppliesStand", by && trMedikit && trShells && TrPiece((2400, 736)) == 1 && level.PointInSector((2400, 736)).CenterFloor() == 48,
				String.Format("by the annex %d; the find: medikit %s, shells %s", by, SuWhere(trMedikit), SuWhere(trShells)));
			// the doorway open to monsters, both ways
			int lines = 0, shut = 0;
			for (int i = 0; i < level.lines.Size(); i++)
			{
				Line l = level.lines[i];
				if (l.v1.p.x != 768 || l.v2.p.x != 768 || min(l.v1.p.y, l.v2.p.y) < 384 || max(l.v1.p.y, l.v2.p.y) > 480 || !l.backsector) continue;
				lines++;
				if (l.flags & (Line.ML_BLOCKMONSTERS | Line.ML_BLOCKING)) shut++;
			}
			double west = TrDemonAcross(840, 744), east = TrDemonAcross(744, 840);
			SuCheck("trialsDoorwayOpenToMonsters", lines > 0 && shut == 0 && west < 760 && east > 800,
				String.Format("%d lines of the doorway, %d shut to monsters; a demon from the corridor west to x %.0f, from the hall east to x %.0f", lines, shut, west, east));
			static const double mus[] = { 776, 432, 1000, 432, 1504, 300, 1504, 96, 2400, 0, 2176, 770, 2560, 770, 2400, 736, 2400, 900 };
			string music = "";
			for (int k = 0; k < mus.Size(); k += 2) music = music .. level.PointInSector((mus[k], mus[k + 1])).GetUDMFString('user_music');
			SuCheck("trialsNoMusicOfItsOwn", music == "", "level music " .. level.Music .. "; the wing's: '" .. music .. "'");
			let lt = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			bool leaf = false;
			while (d = AjarDoor(lt.Next())) if (d.IsPair() && (d.pos.xy - (728, 520)).Length() < 1 && !d.frame) leaf = true;
			SuCheck("trialsLeafWhereItLeans", leaf);
		}
		// --- the views (the residents stand; nothing sees him) ----------------------------------------------------------
		int k = t / TR_SLOT, at = t % TR_SLOT;
		if (k >= 1 && k <= TR_VIEWS)
		{
			if (at == 1) SuInfo(String.Format("trials view %d: %s", k, TrWhere(mo)));
			if (at != 0) return;
			switch (k)
			{
			case 1: SuPose(mo, 470, 250, 31); break;                       // the doorway and TRIALS HALL from the start's side
			case 2: SuPose(mo, 776, 440, 0); break;                        // the corridor from the doorway
			case 3: SuPose(mo, 1400, 96, 0); break;                        // through the mouth into the annex: the hall east
			case 4: SuPose(mo, 1850, 96, 63); break;                       // GREEN as first seen, out of the annex: booth A
			case 5: SuPose(mo, 2176, 600, 90); break;                      // GREEN in booth A, close, the instrument behind it
			case 6: SuPose(mo, 1800, 96, 0); break;                        // the residents: the floor from the annex's end
			case 7: SuPose(mo, 2460, 100, 245); break;                     // ... by the south wall, between the instruments
			case 8: SuPose(mo, 2150, 470, 180); break;                     // ... by the LOAD blackboard
			case 9: SuPose(mo, 1960, 560, 90); break;                      // ... the north strip, west of the booths
			case 10: SuPose(mo, 2780, 560, 90); break;                     // ... the north strip, east of the booths
			case 11: SuPose(mo, 2500, 380, 0); break;                      // ... the chaingunner at the east end
			case 12: SuPose(mo, 1700, 96, 0, 12); break;                   // the supplies by the annex's end, for the way back
			case 13: SuPose(mo, 2400, 818, 270, 15); break;                // closet 93 from the steps: the find
			case 14: SuPose(mo, 2368, -16, 90); break;                     // MAP27's 91: booths A and B from the hall's south
			case 15: SuPose(mo, 1400, 440, 180); break;                    // back along the corridor into the optics hall
			case 16: SuPose(mo, 1056, 376, 90); break;                     // the corridor's first shut door
			}
			return;
		}
		// --- on foot, from the start, to GREEN and back with it -------------------------------------------------------
		trCur = TR_SLOT * (TR_VIEWS + 1);
		if (TrSeg(t, 1))
		{
			int n = 0;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (a.bIsMonster) { a.ClearCounters(); a.Destroy(); n++; }
			SuInfo(String.Format("%d monsters taken out before the walk", n));
			SuPose(mo, 528, 112, 90);
			mo.A_SetHealth(100);
			SuInfo("the walk from the start: " .. TrWhere(mo));
		}
		TrWalk(mo, t, "trialsThroughTheDoorway", "700,150;700,432;800,432", 140, 784, 360, 1568, 520, 0);
		TrWalk(mo, t, "trialsCorridorToTheMouth", "1504,432;1504,160", 150, 1344, 0, 1792, 192, 1);
		TrWalk(mo, t, "trialsToBoothA", "1504,96;1880,96;2176,560;2176,680", 200, 2100, 600, 2250, 712, 1);
		TrSeg(t, (TR_SLOT - trCur % TR_SLOT) % TR_SLOT);                  // (to a view's slot: the ambush's views below)
		if (TrSeg(t, 1))
		{
			trAmbWas = ambushShown[TR_CAUSE] + ambushHid[TR_CAUSE];
			keepAmbushers = true;
			SuPose(mo, 2176, 680, 90);
			SuPressUse(mo);
			SuInfo(String.Format("trials view %d (slot): GREEN taken by USE at %s", t / TR_SLOT, TrWhere(mo)));
		}
		if (TrSeg(t, 1)) { SuCheck("trialsGreenTakenByUse", carried == trGreen && trGreen.carried, "said: " .. said); trCarry = trGreen; }
		if (TrSeg(t, 3 * TR_SLOT - 1))
		{
			if (trT == TR_SLOT - 2) { SuPose(mo, 2560, 960, 180); SuInfo(String.Format("trials view %d (slot): the first wave, the north strip west", t / TR_SLOT + 1)); }
			if (trT == 2 * TR_SLOT - 2) { SuPose(mo, 1950, 96, 180); SuInfo(String.Format("trials view %d (slot): the second wave, west into the annex", t / TR_SLOT + 1)); }
			if (trT == 3 * TR_SLOT - 2)
			{
				int came = ambushShown[TR_CAUSE] + ambushHid[TR_CAUSE] - trAmbWas, inWing = 0, demons = 0, imps = 0, revs = 0, hall = 0;
				let ai = ThinkerIterator.Create("AjarAmbush");
				Actor a;
				while (a = Actor(ai.Next())) if (a.args[0] == TR_CAUSE) inWing++;
				let it = ThinkerIterator.Create("Actor");
				while (a = Actor(it.Next()))
				{
					if (!a.bIsMonster || a.health <= 0) continue;
					if (!TrInWing(a.pos.xy)) { hall++; continue; }
					if (a is "Demon") demons++; else if (a is "DoomImp") imps++; else if (a is "Revenant") revs++;
				}
				SuCheck("trialsAmbushCame", came == 10 && inWing == 0 && demons == 3 && imps + revs >= 3,
					String.Format("%d came (of cause %d: the wing's six, the optics hall's four), %d spots left; alive in the wing %d demons, %d imps, %d revenants; elsewhere %d",
					came, TR_CAUSE, inWing, demons, imps, revs, hall));
				keepAmbushers = false;
				int n = 0;
				it = ThinkerIterator.Create("Actor");
				while (a = Actor(it.Next())) if (a.bIsMonster) { a.ClearCounters(); a.Destroy(); n++; }
				SuInfo(String.Format("%d monsters taken out after the ambush", n));
				SuPose(mo, 2176, 680, 270);
			}
		}
		TrWalk(mo, t, "trialsGreenAcrossTheHall", "2176,560;1880,96;1504,96", 200, 1344, 0, 1792, 192, 1);
		TrWalk(mo, t, "trialsGreenUpTheCorridor", "1504,160;1504,432;800,432", 160, 784, 360, 1568, 520, 0);
		TrWalk(mo, t, "trialsGreenIntoTheOpticsHall", "700,432;704,320", 60, 0, 0, 768, 640, 0);
		if (TrSeg(t, 1)) { trCarry = null; SuUseAt(mo, 102); }
		if (TrSeg(t, 1))
		{
			AjarFrame f = FindFrame(102);
			SuCheck("trialsGreenHungIn102", !carried && f && f.door == trGreen, String.Format("%s; said: %s", TrWhere(mo), said));
			Console.Printf("AJARTEST trialsDone=1 checks=%d failed=%d", checkCount, checkFails);
			CVar.FindCVar("ajar_done").SetInt(1);
		}
		TrDrive(mo);
	}
}
