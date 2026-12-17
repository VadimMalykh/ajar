// MAP17's returns room (PLAN.md, "MAP17: the returns room, as built"; tools/map_dispatch.py): the smoke tests.
//   MAP=MAP17 MODE=13..19 (tools/smoke_MAP17_<mode>.cfg; each quits once ajar_done is set)
//   13  the story: steel doors A and B opened by hand (orders 1 and 2 set filled); the squeeze refuses RED, lets him
//       through with empty hands; GREEN in 102, RED in 103 by hand; BLANK cut at 106 and hung in 107: a returned
//       crate rides the press's chute (each stretch logged: the room, the hatch, the kiln's corner, the hatch through
//       the wall, the press hall, the hatch in the cell's glass, RED's belt, under the press) and fills the press's
//       returned order, RED, GREEN, RED: the RETURNS lamp by the shutter, the shutter and the cabinet shut. BLANK
//       moved to 108: GREEN, RED, GREEN on the kiln's scale: the cabinet opens, the shutter stays shut; the
//       megasphere taken. Then the bay's order by the hall's crates (the old arrangement): the shutter rolls up at once.
//   14  BLANK cut at 107 and hung in 106 (door B's plate opened by hand, no order filled): one returned crate fills
//       order 1 (RED: by 107 alone), order 2 (RED, GREEN: GREEN in 102) and the press's returned order (RED in 103).
//   15  BLANK cut at 108 and hung in 106: GREEN, RED, GREEN on the kiln's scale by a returned crate; then BLUE in
//       103, RED in 104, the Pair in 102 and 105: a returned crate fills the bay's order (by 108, no GREEN anywhere),
//       and the shutter rolls up on the two.
//   16  the merges: RED in 101 and BLANK (cut at 106) in 107, nothing in 102: the hall's crates out of RED's far side
//       and the returned ones off the press's chute onto RED's belt, side by side, for three minutes; then GREEN in
//       101 and BLANK in 108, nothing in 103: at GREEN's far side, three minutes. Every crate taken back is taken back
//       at the empty frame, none on the way; each hopper's count.
//   17  ten minutes of the line: RED 101, GREEN 102, BLUE 103, BLANK (cut at 106) in 108, nothing in 104; nothing
//       taken back but at 104 or for its stamps; each hopper issues all along.
//   18  save and load (smoke_MAP17_18.cfg: as FLIP's): BLANK cut at 106 hung in 107, a returned crate on the press's
//       chute; saved; BLANK taken down; loaded: BLANK in 107 again, cut at 106, the crate there, returned, and on
//       it goes to RED's belt and is stamped.
//   19  views (smoke_MAP17_19.cfg: a screenshot at each pose, the script names each in the log)
extend class AjarHandler
{
	Array<string> rtSeen;          // the stretches a watched crate has been on, in order
	AjarCrate rtCrate;
	int rtAway[2];
	Array<AjarCrate> rtPast;       // the crates counted past the checker
	int rtPastN[2];

	void RtCheck(string what, bool ok, string info = "")
	{
		Check(what, ok);
		if (info != "") Console.Printf("AJARTEST info %s: %s", what, info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }

	AjarDoor RtRed() { return DoorOf(1); }
	AjarDoor RtGreen() { return DoorOf(3); }
	AjarDoor RtBlue() { return DoorOf(2); }

	// where a crate is, by stretch (the returns room's chutes and what they join)
	string RtWhere(Actor c)
	{
		double x = c.pos.x, y = c.pos.y;
		if (x >= 128 && x < 624 && y > -176 && y < -112) return "pressChuteRoom";
		if (x >= 128 && x < 624 && y > -368 && y < -304) return "kilnChuteRoom";
		if (x >= 128 && x < 624 && y > -528 && y < -464) return "returnsBelt";
		if (x >= 624 && x < 768 && y > -176 && y < -112) return "pressHatches";
		if (x >= 624 && x < 768 && y > -368 && y < -304) return "kilnHatches";
		if (x >= 768 && x < 848 && y > -176 && y < -112) return "pressCorner";
		if (x >= 768 && x < 848 && y > -368 && y < -304) return "kilnCorner";
		if (x >= 768 && x < 832 && y >= -304 && y < -288) return "kilnChuteNorth";
		if (x >= 768 && x < 832 && y >= -112 && y < -64) return "pressChuteKiln";
		if (x >= 768 && x < 832 && y >= -64 && y < 0) return "wallHatch";
		if (x >= 768 && x < 832 && y >= 0 && y < 144) return "pressChutePressHall";
		if (x >= 768 && x < 832 && y >= 144 && y < 160) return "glassHatch";
		if (x >= 768 && x < 832 && y >= 160 && y < 224) return "pressChuteCell";
		if (x >= 768 && x < 928 && y >= 224 && y <= 288) return "redBelt";
		if (x >= 928 && x < 1056 && y >= 224 && y <= 288) return "underThePress";
		if (x >= 1056 && x < 1600 && y >= 224 && y <= 288) return "pressHallBelt";
		if (x >= 768 && x < 1024 && y >= -288 && y <= -224) return "kilnBelt";
		if (x >= 1024 && x < 1600 && y >= -288 && y <= -224) return "kilnBeltOn";
		if (x >= 768 && x < 1600 && y >= 736 && y <= 800) return "labelBelt";
		if (x >= 1728 && x < 2176 && y >= 32 && y <= 96) return "bayBelt";
		return String.Format("(%.0f,%.0f)", x, y);
	}

	// each tic: the stretches the returns hopper's crate goes over, logged as it comes onto each
	void RtWatch(int t)
	{
		AjarHopper rh = ReturnsHopper();
		if (!rh || !rh.crate) return;
		if (rh.crate != rtCrate) { rtCrate = rh.crate; rtSeen.Clear(); }
		string w = RtWhere(rtCrate);
		if (rtSeen.Size() && rtSeen[rtSeen.Size() - 1] == w) return;
		rtSeen.Push(w);
		Info(String.Format("returned crate %d on %s at (%.1f,%.1f) t=%d stamps %s", rh.issued, w, rtCrate.pos.x, rtCrate.pos.y, t, rtCrate.StampList()));
	}

	bool RtWent(string w) { return rtSeen.Find(w) < rtSeen.Size(); }
	string RtPath() { string s = ""; for (int i = 0; i < rtSeen.Size(); i++) s = s .. (i ? " " : "") .. rtSeen[i]; return s; }

	AjarCheckLamp LampAt(double x, double y)
	{
		let it = ThinkerIterator.Create("AjarCheckLamp");
		AjarCheckLamp l;
		while (l = AjarCheckLamp(it.Next())) if (abs(l.pos.x - x) < 2 && abs(l.pos.y - y) < 2) return l;
		return null;
	}

	void RtOpenByHand(int tag) { level.ExecuteSpecial(11 /* Door_Open */, null, null, false, tag, 64); }

	// BLANK taken in the returns room, cut at `cut` and hung in `hang`
	void RtCutAndHang(Actor mo, int cut, int hang)
	{
		AjarDoor bl = BlankDoor();
		Pose(mo, 220, -240, 0, 180);
		TakeDoor(mo, bl);
		RtCheck("tookBlank", bl && carried == bl && AjarBlank.Uncut(bl));
		Pose(mo, 400, -240, 0, 0);
		FindFrame(cut).Activate(mo);
		RtCheck(String.Format("blankCutAt%d", cut), bl.args[0] == cut && carried == bl && !FindFrame(cut));
		FindFrame(hang).Activate(mo);
		RtCheck(String.Format("blankHungIn%d", hang), bl.frame == FindFrame(hang) && !carried);
	}

	void RtDone(string what)
	{
		Info(String.Format("%s done: hall hopper issued %d taken back %d; returns hopper issued %d taken back %d", what,
			Hopper().issued, Hopper().takenBack, ReturnsHopper().issued, ReturnsHopper().takenBack));
		CVar.FindCVar("ajar_done").SetInt(1);
		mtoStep = 999;
	}

	void MtoReturns(Actor mo, int t, int mode)
	{
		RtWatch(t);
		if (mode == 13) RtStory(mo, t);
		else if (mode == 14) RtCut107(mo, t);
		else if (mode == 15) RtCut108(mo, t);
		else if (mode == 16) RtMerges(mo, t);
		else if (mode == 17) RtLongRun(mo, t);
		else if (mode == 18) RtSaveLoad(mo, t);
		else if (mode == 19) RtViews(mo, t);
	}

	void RtStory(Actor mo, int t)
	{
		AjarChecker press = Checker(1), kiln = Checker(2), bay = Checker(3);
		AjarDoor red = RtRed(), green = RtGreen(), blue = RtBlue(), la = Leaf(0), lb = Leaf(1), bl = BlankDoor();
		switch (mtoStep)
		{
		case 0:     // orders 1 and 2 by hand: doors A and B, and the RETURNS plate with B
			if (MtoIn(t) == 2)
			{
				press.filled = kiln.filled = true;
				RtOpenByHand(1);
				RtOpenByHand(2);
			}
			if (MtoWait(t, "plateUp", PlateTop() >= 56, 140)) Info(String.Format("the plate up to %.0f", PlateTop()));
			break;
		case 1:     // RED in hand: the squeeze refuses him
			if (MtoIn(t) == 1) { Pose(mo, 560, 150, 0, 90); TakeDoor(mo, red); RtCheck("tookRed", carried == red); }
			if (MtoIn(t) >= 2 && MtoWalk2(mo, t, 2, 368, 60, 270, 20))
			{
				Info(String.Format("with RED at (%.1f,%.1f), said: %s", mo.pos.x, mo.pos.y, said));
				RtCheck("squeezeRefusesADoor", mo.pos.y > -16 && carried == red && !InReturns(mo));
				MtoNext(t);
			}
			break;
		case 2:     // RED put back: in with empty hands
			if (MtoIn(t) == 1) BeltPutBack(red);
			if (MtoIn(t) >= 2 && MtoWalk2(mo, t, 2, 368, 60, 270, 14)) { RtCheck("squeezeLetsEmptyHandsIn", InReturns(mo) && !carried); MtoNext(t); }
			break;
		case 3:     // GREEN in 102 and RED in 103 by hand; BLANK cut at 106, hung in 107
			if (MtoIn(t) == 1)
			{
				BeltHang(mo, green, 102);
				BeltHang(mo, red, 103);
				RtCutAndHang(mo, 106, 107);
				RtCheck("returnsLampDark", LampAt(2168, 120) && LampAt(2168, 120).frame == 0 && !TagOpen(3) && !TagOpen(6));
				MtoNext(t);
			}
			break;
		case 4:     // a returned crate: the press's returned order
			if (MtoWait(t, "pressReturnedOrderFilled", press.filled2, 3000))
			{
				Info("the crate's way: " .. RtPath());
				RtCheck("byThePressChute", RtWent("pressChuteRoom") && RtWent("pressHatches") && RtWent("pressCorner") && RtWent("pressChuteKiln")
					&& RtWent("wallHatch") && RtWent("pressChutePressHall") && RtWent("glassHatch") && RtWent("pressChuteCell") && RtWent("redBelt")
					&& RtWent("underThePress"), RtPath());
				RtCheck("pressReadRGR", press.lastRead == "1,3,1", press.lastRead);
				Info("the press's checker said: " .. press.lastSaid);
				RtCheck("pressSaysTheReturnsLamp", press.lastSaid.IndexOf("The RETURNS lamp by the shutter lights") >= 0);
				RtCheck("shutterAndCabinetShutOnOne", !TagOpen(3) && !TagOpen(6));
			}
			break;
		case 5:
			if (MtoIn(t) == 10)
			{
				AjarCheckLamp r = LampAt(2168, 120), b = LampAt(2168, 8), p = LampAt(420, 8), pr = LampAt(1280, HY17 + 56);
				RtCheck("lampsAfterOneReturn", r && r.frame == 2 && b && b.frame == 0 && p && p.frame == 2 && pr && pr.frame == 2,
					String.Format("RETURNS %d BAY %d plate %d press's returned %d", r ? r.frame : -1, b ? b.frame : -1, p ? p.frame : -1, pr ? pr.frame : -1));
			}
			if (MtoIn(t) == 12)
			{
				FindFrame(107).Activate(mo);
				FindFrame(108).Activate(mo);
				RtCheck("blankMovedTo108", bl.frame == FindFrame(108) && bl.args[0] == 106 && !carried);
				MtoNext(t);
			}
			break;
		case 6:     // the kiln's: GREEN, RED, GREEN; the cabinet opens
			if (MtoWait(t, "kilnReturnedOrderFilled", kiln.filled2, 3500))
			{
				Info("the crate's way: " .. RtPath());
				RtCheck("byTheKilnChute", RtWent("kilnChuteRoom") && RtWent("kilnHatches") && RtWent("kilnCorner") && RtWent("kilnChuteNorth") && RtWent("kilnBelt"), RtPath());
				RtCheck("kilnReadGRG", kiln.lastRead == "3,1,3", kiln.lastRead);
				Info("the kiln's scale said: " .. kiln.lastSaid);
				RtCheck("kilnSaysTheCabinet", kiln.lastSaid.IndexOf("In the returns room a cabinet opens") >= 0);
			}
			break;
		case 7:
			if (MtoWait(t, "cabinetOpens", TagOpen(6), 140)) RtCheck("shutterStillShut", !TagOpen(3) && !bay.filled);
			break;
		case 8:     // the megasphere
			if (MtoIn(t) == 1) mtoN = CountOf("Megasphere");
			if (MtoWalk2(mo, t, 1, 590, -240, 0, 12)) { RtCheck("megasphereTaken", CountOf("Megasphere") == mtoN - 1 && mo.health >= 200, String.Format("health %d", mo.health)); MtoNext(t); }
			break;
		case 9:     // the bay's order by the hall's crates: the shutter at once
			if (MtoIn(t) == 1)
			{
				BeltHang(mo, green, 101);
				BeltHang(mo, blue, 103);
				BeltHang(mo, red, 104);
				BeltHang(mo, la, 102);
				BeltHang(mo, lb, 105);
				RtCheck("theOldArrangement", green.frame == FindFrame(101) && blue.frame == FindFrame(103) && red.frame == FindFrame(104));
			}
			if (MtoIn(t) > 1 && MtoWait(t, "bayFilled", bay.filled, 4000))
			{
				Info("the bay said: " .. bay.lastSaid);
				RtCheck("baySaysTheShutter", bay.lastSaid.IndexOf("The shutter in the bay rolls up") >= 0);
			}
			break;
		case 10:
			if (MtoWait(t, "shutterUpOnTheTwo", TagOpen(3), 200))
			{
				AjarCheckLamp b = LampAt(2168, 8);
				RtCheck("bayLampLit", b && b.frame == 2);
			}
			break;
		case 11:
			RtDone("the story");
			break;
		}
	}

	void RtCut107(Actor mo, int t)
	{
		AjarChecker press = Checker(1), kiln = Checker(2);
		switch (mtoStep)
		{
		case 0:
			if (MtoIn(t) == 2) RtOpenByHand(2);
			MtoWait(t, "plateUp", PlateTop() >= 56, 140);
			break;
		case 1:
			if (MtoIn(t) == 1)
			{
				Pose(mo, 368, -60, 0, 270);
				BeltHang(mo, RtGreen(), 102);
				BeltHang(mo, RtRed(), 103);
				RtCutAndHang(mo, 107, 106);
				RtCheck("noOrderYet", !press.filled && !kiln.filled);
				MtoNext(t);
			}
			break;
		case 2:
			if (MtoWait(t, "order1ByAReturnedCrate", press.filled, 2500))
				RtCheck("order1ReadR", press.lastRead == "1" && rtCrate && rtCrate.returned, RtPath());
			break;
		case 3:
			if (MtoWait(t, "order2ByTheSameCrate", kiln.filled, 1500))
				RtCheck("order2ReadRG", kiln.lastRead == "1,3" && ReturnsHopper().issued == 1, kiln.lastRead);
			break;
		case 4:
			if (MtoWait(t, "pressReturnedByTheSameCrate", press.filled2, 2000))
			{
				RtCheck("pressReadRGR", press.lastRead == "1,3,1" && ReturnsHopper().issued == 1, press.lastRead);
				RtCheck("thatWayByThePressChute", RtWent("pressChuteRoom") && RtWent("pressCorner") && RtWent("pressChuteCell"), RtPath());
			}
			break;
		case 5:
			RtDone("cut at 107, hung in 106");
			break;
		}
	}

	void RtCut108(Actor mo, int t)
	{
		AjarChecker kiln = Checker(2), bay = Checker(3);
		AjarDoor red = RtRed(), green = RtGreen(), blue = RtBlue(), la = Leaf(0), lb = Leaf(1);
		switch (mtoStep)
		{
		case 0:
			if (MtoIn(t) == 2) RtOpenByHand(2);
			MtoWait(t, "plateUp", PlateTop() >= 56, 140);
			break;
		case 1:
			if (MtoIn(t) == 1)
			{
				Pose(mo, 368, -60, 0, 270);
				BeltHang(mo, green, 102);
				BeltHang(mo, red, 103);
				RtCutAndHang(mo, 108, 106);
				MtoNext(t);
			}
			break;
		case 2:
			if (MtoWait(t, "kilnReturnedOrderFilled", kiln.filled2, 3500))
			{
				RtCheck("kilnReadGRG", kiln.lastRead == "3,1,3", kiln.lastRead);
				RtCheck("thatWayByTheKilnChute", RtWent("kilnChuteRoom") && RtWent("kilnCorner") && RtWent("kilnChuteNorth") && RtWent("kilnBelt"), RtPath());
				RtCheck("shutterShutOnTheReturnedAlone", !TagOpen(3));
			}
			break;
		case 3:     // the bay's order by 108: BLUE 103, RED 104, the Pair in 102 and 105, GREEN nowhere
			if (MtoIn(t) == 1)
			{
				BeltHang(mo, blue, 103);
				BeltHang(mo, red, 104);
				BeltHang(mo, la, 102);
				BeltHang(mo, lb, 105);
				RtCheck("greenNowhere", !green.frame && blue.frame == FindFrame(103) && red.frame == FindFrame(104));
				Hopper().paused = true;                 // (no hall crate: they would go nowhere, 101 is empty, but)
			}
			if (MtoIn(t) > 1 && MtoWait(t, "bayFilledByAReturnedCrate", bay.filled, 4000))
				RtCheck("bayReadGBR", bay.lastRead == "3,2,1" && rtCrate && rtCrate.returned, bay.lastRead .. "; " .. RtPath());
			break;
		case 4:
			MtoWait(t, "shutterUpOnTheTwo", TagOpen(3), 200);
			break;
		case 5:
			RtDone("cut at 108, hung in 106");
			break;
		}
	}

	// count the crates of each hopper that get past the press (16: phase A) or onto the kiln's scale (phase B),
	// and every crate taken back, where and why
	int rtTakenSeen[2];
	void RtCount(int t, bool kilnPhase, double atX, double atY, double orY = 99999)
	{
		for (int i = 0; i < 2; i++)
		{
			AjarHopper hp = i ? ReturnsHopper() : Hopper();
			if (hp.crate && rtPast.Find(hp.crate) == rtPast.Size())
			{
				bool past = kilnPhase ? (hp.crate.pos.x > 1408 && abs(hp.crate.pos.y + 256) < 40) : (hp.crate.pos.x > 1100 && abs(hp.crate.pos.y - 256) < 40);
				if (past) { rtPast.Push(hp.crate); rtPastN[i]++; }
			}
			if (hp.takenBack != rtTakenSeen[i])
			{
				rtTakenSeen[i] = hp.takenBack;
				// (at the line's end; or, just after the doors were changed, at the end it had before: orY)
				bool there = abs(hp.takenFrom.x - atX) < 80 && (abs(hp.takenFrom.y - atY) < 48 || abs(hp.takenFrom.y - orY) < 48);
				if (!there && hp.why != "stamps") rtAway[i]++;
				Info(String.Format("%s crate taken back: %s at (%.0f,%.0f) t=%d%s", i ? "a returned" : "a hall", hp.why, hp.takenFrom.x, hp.takenFrom.y, t,
					there || hp.why == "stamps" ? "" : "  NOT AT THE END"));
			}
		}
	}

	void RtMerges(Actor mo, int t)
	{
		AjarDoor red = RtRed(), green = RtGreen(), bl = BlankDoor();
		switch (mtoStep)
		{
		case 0:
			if (MtoIn(t) == 2) { Checker(1).filled = Checker(2).filled = true; RtOpenByHand(1); RtOpenByHand(2); }
			MtoWait(t, "plateUp", PlateTop() >= 56, 140);
			break;
		case 1:     // A: RED's far side and the press's chute, onto RED's belt
			if (MtoIn(t) == 1)
			{
				Pose(mo, 368, -60, 0, 270);
				BeltHang(mo, red, 101);
				RtCutAndHang(mo, 106, 107);
				Pose(mo, 400, 400, 0, 90);                 // (out of the way, in the hall)
				rtTakenSeen[0] = Hopper().takenBack; rtTakenSeen[1] = ReturnsHopper().takenBack;
			}
			RtCount(t, false, 1600, 256);
			if (MtoIn(t) == 6300)
			{
				Info(String.Format("A: past the press: hall %d, returned %d; taken back away from 102: hall %d, returned %d", rtPastN[0], rtPastN[1], rtAway[0], rtAway[1]));
				RtCheck("mergeAtRedBothPass", rtPastN[0] >= 5 && rtPastN[1] >= 5 && rtAway[0] == 0 && rtAway[1] == 0);
				rtPastN[0] = rtPastN[1] = rtAway[0] = rtAway[1] = 0;
				MtoNext(t);
			}
			break;
		case 2:     // B: GREEN's far side and the kiln's chute, onto the kiln's belt
			if (MtoIn(t) == 1)
			{
				BeltTake(mo, 101);
				BeltHang(mo, green, 101);
				BeltTake(mo, 107);
				BeltHang(mo, bl, 108);
				RtCheck("greenIn101BlankIn108", green.frame == FindFrame(101) && bl.frame == FindFrame(108) && bl.args[0] == 106 && !red.frame);
				rtTakenSeen[0] = Hopper().takenBack; rtTakenSeen[1] = ReturnsHopper().takenBack;
			}
			RtCount(t, true, 1600, -256, MtoIn(t) < 1200 ? 256 : 99999);
			if (MtoIn(t) == 6300)
			{
				Info(String.Format("B: onto the kiln's scale: hall %d, returned %d; taken back away from 103: hall %d, returned %d", rtPastN[0], rtPastN[1], rtAway[0], rtAway[1]));
				RtCheck("mergeAtGreenBothPass", rtPastN[0] >= 5 && rtPastN[1] >= 5 && rtAway[0] == 0 && rtAway[1] == 0);
				MtoNext(t);
			}
			break;
		case 3:
			RtDone("the merges");
			break;
		}
	}

	void RtLongRun(Actor mo, int t)
	{
		AjarHopper h = Hopper(), rh = ReturnsHopper();
		switch (mtoStep)
		{
		case 0:
			if (MtoIn(t) == 2) { Checker(1).filled = Checker(2).filled = true; RtOpenByHand(1); RtOpenByHand(2); }
			MtoWait(t, "plateUp", PlateTop() >= 56, 140);
			break;
		case 1:
			if (MtoIn(t) == 1)
			{
				Pose(mo, 368, -60, 0, 270);
				BeltHang(mo, RtRed(), 101);
				BeltHang(mo, RtGreen(), 102);
				BeltHang(mo, RtBlue(), 103);
				RtCutAndHang(mo, 106, 108);
				Pose(mo, 400, 400, 0, 90);
				rtTakenSeen[0] = h.takenBack; rtTakenSeen[1] = rh.takenBack;
				mtoT1 = h.issued; mtoT2 = rh.issued;
			}
			RtCount(t, false, 1600, 768);
			if (MtoIn(t) > 1 && MtoIn(t) % 4200 == 0)       // each two minutes: each hopper has issued again
			{
				Info(String.Format("at %d min: hall issued %d, returned issued %d; taken back away from 104: %d, %d", MtoIn(t) / 2100, h.issued, rh.issued, rtAway[0], rtAway[1]));
				RtCheck(String.Format("bothIssueStill%d", MtoIn(t) / 4200), h.issued > mtoT1 && rh.issued > mtoT2);
				mtoT1 = h.issued; mtoT2 = rh.issued;
			}
			if (MtoIn(t) == 21000)
			{
				RtCheck("tenMinutesNothingStuck", rtAway[0] == 0 && rtAway[1] == 0, String.Format("away: %d, %d", rtAway[0], rtAway[1]));
				MtoNext(t);
			}
			break;
		case 2:
			RtDone("ten minutes");
			break;
		}
	}

	void RtSaveLoad(Actor mo, int t)
	{
		AjarDoor bl = BlankDoor();
		AjarHopper rh = ReturnsHopper();
		switch (mtoStep)
		{
		case 0:
			if (MtoIn(t) == 2) { Checker(1).filled = Checker(2).filled = true; RtOpenByHand(1); RtOpenByHand(2); }
			MtoWait(t, "plateUp", PlateTop() >= 56, 140);
			break;
		case 1:
			if (MtoIn(t) == 1)
			{
				Pose(mo, 368, -60, 0, 270);
				BeltHang(mo, RtRed(), 103);
				BeltHang(mo, RtGreen(), 102);
				RtCutAndHang(mo, 106, 107);
			}
			// wait for a returned crate in the kiln's corner or on the chute north of it
			if (MtoIn(t) > 1 && MtoWait(t, "aReturnedCrateOnTheChute", rh.crate && (RtWhere(rh.crate) == "pressCorner" || RtWhere(rh.crate) == "pressChuteKiln"), 2500))
			{
				Info(String.Format("before the save: crate %d at (%.1f,%.1f), %s", rh.issued, rh.crate.pos.x, rh.crate.pos.y, RtWhere(rh.crate)));
				mtoN = rh.issued;
				CVar.FindCVar("ajar_flipsave").SetInt(1);
			}
			break;
		case 2:
		{
			int ph = CVar.FindCVar("ajar_flipphase").GetInt();
			if (ph == 1 && !mtoFlag)
			{
				mtoFlag = true;
				FindFrame(107).Activate(mo);              // BLANK taken down after the save
				Info(String.Format("saved; BLANK taken down since (carried %d); the crate at %s", carried == bl, rh.crate ? RtWhere(rh.crate) : "none"));
				CVar.FindCVar("ajar_flipload").SetInt(1);
			}
			if (ph == 2 && !mtoFlag2)
			{
				mtoFlag2 = true;
				Info(String.Format("loaded: crate %d %s, returned %d; BLANK in %d, cut at %d, carried %d", rh.issued,
					rh.crate ? RtWhere(rh.crate) : "none", rh.crate && rh.crate.returned, bl.frame ? bl.frame.args[0] : 0, bl.args[0], carried != null));
				string w = rh.crate ? RtWhere(rh.crate) : "none";
				RtCheck("loadedAsSaved", rh.issued == mtoN && rh.crate && rh.crate.returned && bl.frame == FindFrame(107) && bl.args[0] == 106 && !carried
					&& (w == "pressCorner" || w == "pressChuteKiln" || w == "wallHatch" || w == "pressChutePressHall" || w == "glassHatch" || w == "pressChuteCell"), w);
				mtoCrate = rh.crate;
				MtoNext(t);
			}
			break;
		}
		case 3:
			if (MtoWait(t, "onAfterTheLoadStampedRed", mtoCrate && mtoCrate.stamps.Size() >= 1 && mtoCrate.stamps[0] == 1, 700))
				RtCheck("stillThatCrate", ReturnsHopper().issued == mtoN);
			break;
		case 4:
			RtDone("save and load");
			break;
		}
	}

	// a walk from (x, y) facing ang, beginning on the step's tic `from`
	bool MtoWalk2(Actor mo, int t, int from, double x, double y, double ang, int tics)
	{
		int k = MtoIn(t) - from + 1;
		if (k == 1) Pose(mo, x, y, 0, ang);
		if (k > 1 && k <= tics + 1) mo.vel.xy = (cos(mo.angle), sin(mo.angle)) * 8;
		return k == tics + 5;
	}

	int CountOf(class<Actor> cls)
	{
		int n = 0;
		let it = ThinkerIterator.Create(cls);
		while (it.Next()) n++;
		return n;
	}

	const HY17 = 256;

	// MODE 19: the views. A pose every 40 tics from t=40, the cfg's screenshot 20 tics after each.
	void RtShot(Actor mo, int t, int n, double x, double y, double ang, double pitch, string what)
	{
		if (t != 40 + 40 * n) return;
		Pose(mo, x, y, 0, ang);
		mo.pitch = pitch;
		Info(String.Format("shot %d at t=%d: %s", n + 1, t + 20, what));
	}

	void RtViews(Actor mo, int t)
	{
		AjarDoor bl = BlankDoor();
		if (t == 2) mo.player.cheats |= CF_NOCLIP;
		RtShot(mo, t, 0, 368, 200, 270, 10, "the hall's south wall: the RETURNS plate shut, its lamp red");
		if (t == 70) { Checker(1).filled = Checker(2).filled = true; RtOpenByHand(1); RtOpenByHand(2); }
		RtShot(mo, t, 1, 368, 200, 270, 10, "the RETURNS plate up, its lamp green");
		RtShot(mo, t, 2, 368, 64, 270, 0, "close, through the plate: the squeeze and the room");
		RtShot(mo, t, 3, 368, -60, 270, 10, "the returns room from the squeeze's mouth, south");
		RtShot(mo, t, 4, 600, -416, 160, 0, "the room from its south-east: the returns hopper, the chutes, the frames 107, 108");
		RtShot(mo, t, 5, 300, -416, 180, 0, "the west wall: 108 KILN, its note, BLANK leaning, 107 PRESS");
		RtShot(mo, t, 6, 300, -240, 0, 0, "the east wall: the hatches, the cabinet, 106");
		RtShot(mo, t, 7, 300, -60, 180, 0, "107 PRESS and the press's note");
		if (t == 300)
		{
			BeltHang(mo, DoorOf(3), 102);
			BeltHang(mo, DoorOf(1), 103);
			TakeDoor(mo, bl);
			FindFrame(106).Activate(mo);
			FindFrame(107).Activate(mo);
		}
		RtShot(mo, t, 8, 400, -240, 160, 0, "BLANK hung in 107 (cut at 106): through it, 106's end of the returns belt");
		RtShot(mo, t, 9, 480, -416, 330, 0, "106 cut: BLANK's far side at the returns belt's end");
		RtShot(mo, t, 10, 980, -100, 190, 15, "the kiln's north-west corner: the press's chute, its corner and buffer, the hatch through the wall");
		RtShot(mo, t, 11, 980, -400, 150, 10, "the kiln's chute: its hatch, the corner, onto the kiln's belt by GREEN's far side");
		RtShot(mo, t, 12, 1000, 100, 180, 10, "the press hall: the press's chute under the hall's window, the hatch into the cell");
		RtShot(mo, t, 13, 900, 190, 160, 20, "the cell: the chute onto RED's belt");
		RtShot(mo, t, 14, 1280, 150, 90, 10, "the press's checker: its board and the returned order's board, the lamps");
		RtShot(mo, t, 15, 1470, -100, 270, 10, "the kiln's scale: its board and the returned order's board");
		RtShot(mo, t, 16, 1980, 64, 0, 0, "the shutter: the BAY and RETURNS lamps, both dark");
		if (t == 700) { Checker(1).filled2 = true; }
		RtShot(mo, t, 17, 1980, 64, 0, 0, "the shutter: RETURNS lit");
		if (t == 740) { Checker(3).filled = true; AjarOrderGate.Update(); }
		RtShot(mo, t, 18, 1980, 64, 0, 0, "the shutter up: BAY and RETURNS lit");
		if (t == 780) { Checker(2).filled2 = true; AjarOrderGate.Update(); }
		RtShot(mo, t, 19, 520, -240, 0, 0, "the cabinet open, the megasphere");
		RtShot(mo, t, 20, 420, -420, 196, 0, "the returns hopper, its name");
		if (t == 40 + 40 * 21) RtDone("the views");
	}
}
