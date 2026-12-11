// MAP11 "By Appointment" in the classic package (build/ajar-classic.pk3 loaded after ajar.pk3): the waiting hall and
// the museum's way of MAP27's eve, east of the lobby, and the level begun in the hall (tools/map_parts.py level11;
// PLAN.md, "MAP11: the waiting hall and the museum's way, as built (2026-12-11)").
//   MAP=MAP11 MODE=12 tools/smoke.sh <dir> (tools/smoke_MAP11_12.cfg: a screenshot at 35 + 70 n; TIMEOUT 600)
//   12  as loaded: the start in the octagon facing west, nobody in the wing, the doorway's line shut to monsters, the
//       find in closet 71; the views (the first one as he starts, the doorway and its sign from the lobby, the corridor
//       both ways with its doors and things, the hall from the corridor, the museum's way from the arch, the columns and
//       their plate, the find, the five closed mouths shut); then on foot by the player's own forward key at a run from
//       the start: west through doorway 3 and the corridor into the lobby, to the old start; back through the hall and
//       id's arch (door 166) into the museum's way, to the room of the columns and into closet 71, the find picked up
// The wing (MAP10's (x, y) at (x + 2688, y + 1600)): the doorway x 1024..1040, y 416..544; the corridor x 1040..1408,
// y 400..560; doorway 3 x 1408..1472; the octagon x 1408..2560, y 128..1344; door 166's arch x 2560..2624; the museum's
// way east of it; room 70 x 4032..4480, y 64..704; closet 71 x 4232..4480, y 512..640 behind door 72 (x 4224..4232).
// MAP11's other monsters are taken out by the test modes (ajar.zs; boothtest.zs ClearOthers): the build asserts that
// none stands in the wing (map_parts.level11); here, the monsters and ambushers left are looked for in it.
extend class AjarHandler
{
	const WH_VIEWS = 18;
	const WH_SLOT = 70;          // a view's tics: posed at WH_SLOT k, its screenshot at WH_SLOT k + 35 (the cfg)
	const WH_RUN = 0x3200;
	const WH_DX = 2688;          // the part's move from MAP10 (map_parts.WINGS["MAP11"])
	const WH_DY = 1600;
	Array<double> whPathX, whPathY;
	int whPathI, whCur, whT, whHealthWas, whShellsWas;
	bool whWalking;
	Vector2 whGoal;
	Actor whMedikit, whShells;

	bool WhSeg(int t, int n) { bool now = t >= whCur && t < whCur + n; if (now) whT = t - whCur; whCur += n; return now; }
	int WhPiece(Vector2 p) { return level.PointInSector(p).GetUDMFInt('user_piece'); }
	Vector2 WhW(double x, double y) { return (x + WH_DX, y + WH_DY); }      // MAP10's (x, y) of the part, here
	void WhInfo(string s) { Console.Printf("AJARTEST info %s", s); }
	void WhCheck(string what, bool ok, string info = "")
	{
		Check(what, ok);
		if (info != "") WhInfo(what .. ": " .. info);
	}
	string WhWhere(Actor a)
	{
		return a ? String.Format("(%.0f,%.0f,%.0f) facing %.0f, sector %d, piece %d", a.pos.x, a.pos.y, a.pos.z, a.angle,
			a.CurSector.Index(), WhPiece(a.pos.xy)) : "gone";
	}
	void WhPose(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, level.PointInSector((x, y)).floorplane.ZatPoint((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
	}
	void WhPath(string pts)
	{
		whPathX.Clear(); whPathY.Clear(); whPathI = 0; whWalking = false;
		Array<string> p;
		pts.Split(p, ";");
		for (int i = 0; i < p.Size(); i++)
		{
			Array<string> xy;
			p[i].Split(xy, ",");
			if (xy.Size() == 2) { whPathX.Push(xy[0].ToDouble()); whPathY.Push(xy[1].ToDouble()); }
		}
	}
	void WhDrive(Actor mo)
	{
		if (!whWalking && whPathI < whPathX.Size()) { whGoal = (whPathX[whPathI], whPathY[whPathI]); whPathI++; whWalking = true; }
		if (!whWalking) return;
		Vector2 d = whGoal - mo.pos.xy;
		if (d.Length() < 12) { whWalking = false; mo.vel.xy = (0, 0); return; }
		let pp = PlayerPawn(mo);
		mo.angle = VectorAngle(d.x, d.y);
		pp.player.cmd.forwardmove = WH_RUN;
		pp.player.cmd.buttons = 0;
		pp.HandleMovement();
	}
	// a walk on from where he stands along `pts`, `n` tics; at its end he is to be within 24 of the last point, in the
	// box x1 y1 x2 y2 and piece `piece` (0 MAP11's own, the corridor included; 1 the waiting hall and the museum's way)
	void WhWalk(Actor mo, int t, string what, string pts, int n, double x1, double y1, double x2, double y2, int piece)
	{
		if (!WhSeg(t, n)) return;
		if (whT == 0) WhPath(pts);
		if (whT == n - 1)
		{
			Vector2 last = (whPathX[whPathX.Size() - 1], whPathY[whPathY.Size() - 1]);
			bool ok = (mo.pos.xy - last).Length() < 24 && InBox(mo, x1, y1, x2, y2) && WhPiece(mo.pos.xy) == piece;
			WhCheck(what, ok, WhWhere(mo));
			whPathX.Clear(); whPathY.Clear(); whPathI = 0; whWalking = false; mo.vel.xy = (0, 0);
		}
	}
	Actor WhItem(class<Actor> c, double x, double y)
	{
		let it = ThinkerIterator.Create(c);
		Actor a;
		while (a = Actor(it.Next())) if ((a.pos.xy - (x, y)).Length() < 1) return a;
		return null;
	}
	bool WhInWing(Vector2 p) { return (p.x > 1024 && p.x < 1408 && p.y > 400 && p.y < 560) || WhPiece(p) == 1; }

	void WaitingHallScript(Actor mo, int t)
	{
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		if (t == 0)
		{
			// as the level is loaded, before anything moves him
			WhCheck("waitingStartInTheHall", WhPiece(mo.pos.xy) == 1 && mo.CurSector.Index() == level.PointInSector(WhW(-1000, -1120)).Index()
				&& (mo.pos.xy - (2400, 480)).Length() < 1 && abs(Actor.DeltaAngle(mo.angle, 180)) < 1, WhWhere(mo));
			int n = 0, amb = 0, all = 0;
			string who = "";
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next()))
			{
				if (!(a.bIsMonster || a is "AjarAmbush")) continue;
				all++;
				if (a is "AjarAmbush") amb++;
				if (WhInWing(a.pos.xy)) { n++; who = who .. String.Format("%s at (%.0f,%.0f) ", a.GetClassName(), a.pos.x, a.pos.y); }
			}
			WhCheck("waitingNobodyInTheWing", n == 0, String.Format("%d monsters and ambushers in the level now (%d ambushers), %d in the wing %s", all, amb, n, who));
			int lines = 0, shut = 0;
			for (int i = 0; i < level.lines.Size(); i++)
			{
				Line l = level.lines[i];
				if (l.v1.p.x != 1024 || l.v2.p.x != 1024 || min(l.v1.p.y, l.v2.p.y) < 416 || max(l.v1.p.y, l.v2.p.y) > 544 || !l.backsector) continue;
				lines++;
				if (l.flags & Line.ML_BLOCKMONSTERS) shut++;
			}
			WhCheck("waitingDoorwayShutToMonsters", lines > 0 && shut == lines, String.Format("%d lines of the doorway, %d shut to monsters", lines, shut));
			whMedikit = WhItem("Medikit", 4352, 576);
			whShells = WhItem("ShellBox", 4400, 576);
			Sector s71 = level.PointInSector((4376, 576));
			WhCheck("waitingFindStands", whMedikit && whShells && WhPiece((4376, 576)) == 1 && s71.CenterFloor() == -8 && s71.CenterCeiling() == 160,
				String.Format("medikit %s, shells %s, closet floor %.0f ceiling %.0f", WhWhere(whMedikit), WhWhere(whShells), s71.CenterFloor(), s71.CenterCeiling()));
			WhInfo(String.Format("level music %s; the wing's own: '%s%s%s'", level.Music, level.PointInSector((2400, 480)).GetUDMFString('user_music'),
				level.PointInSector((1200, 480)).GetUDMFString('user_music'), level.PointInSector((4376, 576)).GetUDMFString('user_music')));
		}
		if (t == 18) Console.MidPrint(smallfont, "");       // the level's opening hint, off the first view
		// --- the views ------------------------------------------------------------------------------------------------
		int k = t / WH_SLOT, at = t % WH_SLOT;
		if (k >= 1 && k <= WH_VIEWS)
		{
			if (at == 1) WhInfo(String.Format("waiting view %d: %s", k, WhWhere(mo)));
			if (at != 0) return;
			Vector2 v;
			switch (k)
			{
			case 1: break;                                                 // as he starts: the hall west, doorway 3 ahead
			case 2: WhPose(mo, 660, 300, 26); break;                       // the doorway and WAITING HALL from the desk's side
			case 3: WhPose(mo, 940, 250, 68); break;                       // ... from by frame 102
			case 4: WhPose(mo, 700, 530, 352); break;                      // ... straight on from the lobby
			case 5: WhPose(mo, 1056, 480, 0); break;                       // the corridor from the opening, east
			case 6: WhPose(mo, 1392, 480, 180); break;                     // ... from the hall's end, west into the lobby
			case 7: WhPose(mo, 1232, 424, 90); break;                      // its north wall: the shut door (AJIU300, MAP13's)
			case 8: WhPose(mo, 1224, 548, 270); break;                     // its south wall: the notice board, the bench, the fire point
			case 9: WhPose(mo, 1250, 480, 0); break;                       // the hall from the corridor, through doorway 3
			case 10: WhPose(mo, 2640, 480, 0); break;                      // the museum's way from the arch
			case 11: v = WhW(300, -1350); WhPose(mo, v.x, v.y, 235); break;      // MAP27's 94: the museum's lobby, its glass case
			case 12: v = WhW(1480, -1260); WhPose(mo, v.x, v.y, 0); break;       // the four columns and their plate
			case 13: v = WhW(1412, -1024); WhPose(mo, v.x, v.y, 0, 5); break;  // closet 71 through door 72: the find
			case 14: v = WhW(-608, -456); WhPose(mo, v.x, v.y, 90); break;       // the octagon's north mouth (id's line 60): doors
			case 15: v = WhW(-1080, -608); WhPose(mo, v.x, v.y, 180); break;     // its west mouth (546): doors
			case 16: v = WhW(-672, -1272); WhPose(mo, v.x, v.y, 270); break;     // its south mouth (749): doors
			case 17: v = WhW(536, -872); WhPose(mo, v.x, v.y, 126.87); break;    // the cross hall's slanting mouth (521): a shutter
			case 18: v = WhW(136, -1504); WhPose(mo, v.x, v.y, 180); break;      // the museum's lobby's west mouth (594): a shutter
			}
			return;
		}
		// --- on foot, from the start (the walk's first step puts him back where the level began) ---------------------
		whCur = WH_SLOT * (WH_VIEWS + 1);
		if (WhSeg(t, 1)) { WhPose(mo, 2400, 480, 180); mo.A_SetHealth(100); WhInfo("the walk from the start: " .. WhWhere(mo)); }
		WhWalk(mo, t, "waitingWestThroughDoorway3", "1440,480;1200,480", 120, 1040, 400, 1408, 560, 0);
		WhWalk(mo, t, "waitingIntoTheLobbyToTheOldStart", "1000,480;900,300;650,300;512,80", 140, 0, 0, 1024, 640, 0);
		WhWalk(mo, t, "waitingBackIntoTheHall", "650,300;900,300;1000,480;1440,480;2400,480", 220, 1408, 128, 2560, 1344, 1);
		WhWalk(mo, t, "waitingThroughTheArch", "2592,480;2988,480", 80, 2624, 320, 3264, 816, 1);
		WhWalk(mo, t, "waitingToTheColumns", "3888,420;3988,500;4148,540", 150, 4032, 64, 4480, 704, 1);
		if (WhSeg(t, 1)) { mo.A_SetHealth(20); whHealthWas = mo.health; whShellsWas = mo.CountInv("Shell"); }
		WhWalk(mo, t, "waitingIntoTheCloset", "4188,576;4288,576;4376,576", 70, 4232, 512, 4480, 640, 1);
		if (WhSeg(t, 1))
		{
			bool gone = (!whMedikit || whMedikit.bNoSector || whMedikit.bInvisible) && (!whShells || whShells.bNoSector || whShells.bInvisible);
			WhCheck("waitingFindPickedUp", gone && mo.health >= whHealthWas + 25 && mo.CountInv("Shell") >= whShellsWas + 20,
				String.Format("health %d (was %d), shells %d (was %d)", mo.health, whHealthWas, mo.CountInv("Shell"), whShellsWas));
			int n = 0;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && WhInWing(a.pos.xy)) n++;
			WhCheck("waitingNobodyCameIn", n == 0, String.Format("%d monsters alive in the wing", n));
			Console.Printf("AJARTEST waitingDone=1 checks=%d failed=%d", checkCount, checkFails);
			CVar.FindCVar("ajar_done").SetInt(1);
		}
		WhDrive(mo);
	}
}
