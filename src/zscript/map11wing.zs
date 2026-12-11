// MAP11 "By Appointment" in the classic package (build/ajar-classic.pk3 loaded after ajar.pk3): the waiting hall and
// the museum's way of MAP27's eve, east of the lobby, and the level begun in the hall (tools/map_parts.py level11;
// PLAN.md, "MAP11: the waiting hall and the museum's way, as built (2026-12-11)"), made a living part of the level the
// same day (map_parts.LIVE11, "the wings alive"): RED leans in the room of the four columns, the level's monsters live
// in the wing, taking RED springs an ambush there, supplies and a trail of armour bonuses lie along the way, MUSEUM
// over door 166's arch, the doorway open to monsters.
//   MAP=MAP11 MODE=12 tools/smoke.sh <dir> (tools/smoke_MAP11_12.cfg: a screenshot at 35 + 70 n; TIMEOUT 900)
//   12  as loaded: the start in the octagon facing west; RED where it leans in the wing; the residents by kind in the
//       waiting hall (not deaf) and in the museum's way (deaf), none stuck; the ambush's spots on RED; the supplies,
//       the trail and the find; the doorway's lines open to monsters, and a demon walked across it both ways; then
//       the views (WH_VIEWS, posed at 70 k: below), the monsters taken out, and on foot by the player's own forward key
//       at a run from the lobby: east through the doorway, the corridor, the hall, the arch and the cross hall to RED;
//       RED taken by a real USE press; the ambush comes (counted; views of it; then taken out); RED carried back the
//       whole way into the lobby and hung in frame 102 by a real USE press.
// The wing (MAP10's (x, y) at (x + 2688, y + 1600)): the doorway x 1024..1040, y 416..544; the corridor x 1040..1408,
// y 400..560; doorway 3 x 1408..1472; the octagon x 1408..2560, y 128..1344; door 166's arch x 2560..2624; the museum's
// way east of it; room 70 x 4032..4480, y 64..704; closet 71 x 4232..4480, y 512..640 behind door 72 (x 4224..4232).
// The level's other monsters are kept at load in this mode (ajar.zs WorldLoaded; boothtest.zs leaves MODE 12 alone),
// counted where they stand in the wing, and taken out before the walk; an ambusher is kept while its views are taken.
extend class AjarHandler
{
	const WH_VIEWS = 18;
	const WH_SLOT = 70;          // a view's tics: posed at WH_SLOT k, its screenshot at WH_SLOT k + 35 (the cfg)
	const WH_RUN = 0x3200;
	const WH_DX = 2688;          // the part's move from MAP10 (map_parts.WINGS["MAP11"])
	const WH_DY = 1600;
	const WH_RED_X = 4384;       // where RED leans (map_parts.LIVE11)
	const WH_RED_Y = 400;
	const WH_CAUSE = 11;         // the ambush on RED first taken: 10 + RED
	const WH_TAKE_X = 4320;      // where he stands to take RED
	const WH_TAKE_Y = 400;
	Array<double> whPathX, whPathY;
	int whPathI, whCur, whT, whAmbWas, whTook;
	bool whWalking;
	Vector2 whGoal;
	Actor whMedikit, whShells;
	AjarDoor whRed, whCarry;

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
	// box x1 y1 x2 y2 and piece `piece` (0 MAP11's own, the corridor included; 1 the waiting hall and the museum's way),
	// and, while he carries a door (whCarry), still carrying it
	void WhWalk(Actor mo, int t, string what, string pts, int n, double x1, double y1, double x2, double y2, int piece)
	{
		if (!WhSeg(t, n)) return;
		if (whT == 0) WhPath(pts);
		if (whT == n - 1)
		{
			Vector2 last = (whPathX[whPathX.Size() - 1], whPathY[whPathY.Size() - 1]);
			bool ok = (mo.pos.xy - last).Length() < 24 && InBox(mo, x1, y1, x2, y2) && WhPiece(mo.pos.xy) == piece
				&& (!whCarry || (carried == whCarry && whCarry.carried));
			WhCheck(what, ok, WhWhere(mo) .. (whCarry ? String.Format("; carrying %s; said: %s", carried ? carried.Label() : "nothing", said) : ""));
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
	bool WhInHall(Vector2 p) { return WhPiece(p) == 1 && p.x >= 1408 && p.x <= 2560; }
	void WhPressUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	// 64 in front of a frame's thing (8 in front of its mouth), facing it: as map13test.zs's SuUseAt
	void WhAtFrame(Actor mo, int id)
	{
		Line l = FindLine(id);
		AjarFrame f = FindFrame(id);
		Vector2 d = (l.v1.p + l.v2.p) / 2 - f.pos.xy;
		Vector2 at = f.pos.xy - d.Unit() * 64;
		WhPose(mo, at.x, at.y, VectorAngle(d.x, d.y));
	}
	// the monsters by kind in the wing's part (`hall`: the octagon, else the museum's way), deaf or not, stuck or not
	string WhResidents(bool hall, out int n, out int deaf, out int stuck)
	{
		static const Name cls[] = { 'ZombieMan', 'ShotgunGuy', 'DoomImp', 'Demon', 'ChaingunGuy', 'Revenant' };
		Array<int> cnt;
		for (int k = 0; k < 6; k++) cnt.Push(0);
		n = 0; deaf = 0; stuck = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		string odd = "";
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || a.health <= 0 || !WhInWing(a.pos.xy) || WhInHall(a.pos.xy) != hall) continue;
			n++;
			if (a.bAmbush) deaf++;
			if (!a.TestMobjLocation()) { stuck++; odd = odd .. String.Format(" stuck: %s at (%.0f,%.0f)", a.GetClassName(), a.pos.x, a.pos.y); }
			bool known = false;
			for (int k = 0; k < 6; k++) if (a.GetClassName() == cls[k]) { cnt[k]++; known = true; }
			if (!known) odd = odd .. String.Format(" %s at (%.0f,%.0f)", a.GetClassName(), a.pos.x, a.pos.y);
		}
		string s = "";
		for (int k = 0; k < 6; k++) if (cnt[k]) s = s .. String.Format("%s %d ", cls[k], cnt[k]);
		return s .. odd;
	}
	// the ambush's spots on cause g in the wing (and elsewhere), by kind
	string WhSpots(int g, out int inWing, out int elsewhere)
	{
		inWing = 0; elsewhere = 0;
		string s = "";
		let it = ThinkerIterator.Create("AjarAmbush");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (a.args[0] != g) continue;
			if (WhInWing(a.pos.xy)) { inWing++; s = s .. String.Format("%d at (%.0f,%.0f) ", a.args[1], a.pos.x, a.pos.y); }
			else elsewhere++;
		}
		return s;
	}
	// a demon across the doorway's line from (x0, 480) to (x1, 480) by TryMove, as a monster moves: where it ends
	double WhDemonAcross(double x0, double x1)
	{
		Actor d = Actor.Spawn("Demon", (x0, 480, 0));
		if (!d) return x0;
		double step = x1 > x0 ? 8 : -8;
		for (int i = 0; i < 40 && (x1 - d.pos.x) * step > 0; i++) if (!d.TryMove((d.pos.x + step, 480), true)) break;
		double at = d.pos.x;
		d.ClearCounters();
		d.Destroy();
		return at;
	}
	int WhClear()
	{
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && !BoothRule.Kept(a)) { a.ClearCounters(); a.Destroy(); n++; }
		return n;
	}

	void WaitingHallScript(Actor mo, int t)
	{
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		if (t == 0)
		{
			// as the level is loaded, before anything moves him
			WhCheck("waitingStartInTheHall", WhPiece(mo.pos.xy) == 1 && mo.CurSector.Index() == level.PointInSector(WhW(-1000, -1120)).Index()
				&& (mo.pos.xy - (2400, 480)).Length() < 1 && abs(Actor.DeltaAngle(mo.angle, 180)) < 1, WhWhere(mo));
			WhInfo(String.Format("skill %d (0-based; the counts below are Resident's, skill 2)", CVar.GetCVar("skill").GetInt()));
			// RED leans in the room of the columns, facing west
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			int reds = 0;
			while (d = AjarDoor(di.Next())) if (d.args[1] == 1 && !d.IsPair()) { whRed = d; reds++; }
			WhCheck("waitingRedLeansInTheColumnsRoom", reds == 1 && whRed && !whRed.frame && !whRed.carried && (whRed.pos.xy - (WH_RED_X, WH_RED_Y)).Length() < 1
				&& abs(Actor.DeltaAngle(whRed.angle, 180)) < 1 && WhPiece(whRed.pos.xy) == 1 && whRed.CurSector == level.PointInSector(WhW(1640, -1200)),
				String.Format("%d RED, %s", reds, WhWhere(whRed)));
			// the residents
			int n, deaf, stuck;
			string s = WhResidents(true, n, deaf, stuck);
			WhCheck("waitingResidentsOfTheHall", n == 4 && deaf == 0 && stuck == 0 && s.MakeLower().IndexOf("zombieman 3 ") >= 0 && s.MakeLower().IndexOf("shotgunguy 1 ") >= 0,
				String.Format("%d, deaf %d, stuck %d: %s", n, deaf, stuck, s));
			s = WhResidents(false, n, deaf, stuck);
			WhCheck("waitingResidentsOfTheMuseumsWay", n == 7 && deaf == 7 && stuck == 0 && s.MakeLower().IndexOf("doomimp 3 ") >= 0 && s.MakeLower().IndexOf("shotgunguy 2 ") >= 0
				&& s.MakeLower().IndexOf("demon 2 ") >= 0, String.Format("%d, deaf %d, stuck %d: %s", n, deaf, stuck, s));
			int inWing, elsewhere;
			s = WhSpots(WH_CAUSE, inWing, elsewhere);
			WhCheck("waitingAmbushOnRedReady", inWing == 5 && elsewhere == 0 && s.IndexOf("3001 at") >= 0 && s.IndexOf("3002 at") >= 0,
				String.Format("%d spots in the wing, %d elsewhere: %s", inWing, elsewhere, s));
			// the supplies, the trail, the find
			static const double bonus[] = { 2470, 480, 2700, 480, 2880, 440, 3060, 400, 3260, 380, 3480, 380, 3700, 390, 3920, 390 };
			int trail = 0;
			for (int k = 0; k < bonus.Size(); k += 2) if (WhItem("ArmorBonus", bonus[k], bonus[k + 1])) trail++;
			whMedikit = WhItem("Medikit", 4352, 576);
			whShells = WhItem("ShellBox", 4400, 576);
			bool by = WhItem("Shotgun", 2300, 480) && WhItem("Shell", 2300, 436) && WhItem("Shell", 2300, 524);
			bool hall = WhItem("ClipBox", 2700, 360) && WhItem("Stimpack", 3000, 520) && WhItem("Stimpack", 3600, 480);
			Sector s71 = level.PointInSector((4376, 576));
			WhCheck("waitingSuppliesStand", trail == 8 && by && hall && whMedikit && whShells && WhPiece((4376, 576)) == 1 && s71.CenterFloor() == -8,
				String.Format("trail %d of 8, by the start %d, in the cross hall %d, the find: medikit %s, shells %s", trail, by, hall, WhWhere(whMedikit), WhWhere(whShells)));
			// the doorway open to monsters, both ways
			int lines = 0, shut = 0;
			for (int i = 0; i < level.lines.Size(); i++)
			{
				Line l = level.lines[i];
				if (l.v1.p.x != 1024 || l.v2.p.x != 1024 || min(l.v1.p.y, l.v2.p.y) < 416 || max(l.v1.p.y, l.v2.p.y) > 544 || !l.backsector) continue;
				lines++;
				if (l.flags & (Line.ML_BLOCKMONSTERS | Line.ML_BLOCKING)) shut++;
			}
			double west = WhDemonAcross(1100, 960), east = WhDemonAcross(960, 1100);
			WhCheck("waitingDoorwayOpenToMonsters", lines > 0 && shut == 0 && west < 1000 && east > 1060,
				String.Format("%d lines of the doorway, %d shut to monsters; a demon from the corridor west to x %.0f, from the lobby east to x %.0f", lines, shut, west, east));
			WhInfo(String.Format("level music %s; the wing's own: '%s%s%s'", level.Music, level.PointInSector((2400, 480)).GetUDMFString('user_music'),
				level.PointInSector((1200, 480)).GetUDMFString('user_music'), level.PointInSector((4376, 576)).GetUDMFString('user_music')));
		}
		if (t == 18) Console.MidPrint(smallfont, "");       // the level's opening hint, off the first view
		// --- the views (the residents stand; nothing sees him) ----------------------------------------------------------
		int k = t / WH_SLOT, at = t % WH_SLOT;
		if (k >= 1 && k <= WH_VIEWS)
		{
			if (at == 1) WhInfo(String.Format("waiting view %d: %s", k, WhWhere(mo)));
			if (at != 0) return;
			Vector2 v;
			switch (k)
			{
			case 1: break;                                                 // as he starts: the hall west, the shotgun ahead
			case 2: WhPose(mo, 2300, 480, 0); break;                       // east: the trail through the arch, MUSEUM over it
			case 3: WhPose(mo, 700, 530, 352); break;                      // the doorway and WAITING HALL from the lobby
			case 4: WhPose(mo, 1056, 480, 0); break;                       // the corridor from the opening, east
			case 5: WhPose(mo, 1392, 480, 0); break;                       // the hall from the corridor's end
			case 6: WhPose(mo, 1560, 760, 0); break;                       // the hall's west part: the residents behind the lit squares
			case 7: WhPose(mo, 2016, 700, 270); break;                     // ... the south bay
			case 8: WhPose(mo, 2016, 760, 90); break;                      // ... the north
			case 9: WhPose(mo, 2650, 480, 0); break;                       // the museum's way from the arch: the trail on
			case 10: WhPose(mo, 3480, 420, 270); break;                    // the cross hall's south arm: behind case 2, its end
			case 11: WhPose(mo, 3200, 470, 70); break;                     // ... behind case 1, its north arm
			case 12: WhPose(mo, 3760, 380, 0); break;                      // RED as first seen, from the cross hall's east arm
			case 13: WhPose(mo, 4160, 340, 5); break;                      // RED among the columns, the brass plate
			case 14: WhPose(mo, 4040, 400, 300); break;                    // the columns' room: its south lobe
			case 15: WhPose(mo, 3980, 480, 60); break;                     // ... its north-west lobe, door 72
			case 16: v = WhW(1412, -1024); WhPose(mo, v.x, v.y, 0, 5); break;  // closet 71 through door 72: the find
			case 17: WhPose(mo, 2480, 480, 0); break;                      // MUSEUM over the arch, close
			case 18: WhPose(mo, 3700, 390, 180); break;                    // the trail back west, the arch far off
			}
			return;
		}
		// --- on foot, from the lobby, to RED and back with it ---------------------------------------------------------
		whCur = WH_SLOT * (WH_VIEWS + 1);
		if (WhSeg(t, 1)) { WhInfo(String.Format("%d monsters taken out before the walk (the booth's company stays)", WhClear())); WhPose(mo, 900, 480, 0); mo.A_SetHealth(100); WhInfo("the walk from the lobby: " .. WhWhere(mo)); }
		WhWalk(mo, t, "waitingThroughTheCorridorIntoTheHall", "1200,480;1440,480;1600,480", 110, 1472, 128, 2560, 1344, 1);
		WhWalk(mo, t, "waitingThroughTheArch", "2400,480;2592,480;2700,480", 160, 2624, 320, 2816, 576, 1);
		WhWalk(mo, t, "waitingAlongTheCrossHall", "3000,470;3600,420;3900,400", 150, 3712, 256, 4032, 576, 1);
		WhWalk(mo, t, "waitingToRed", "4150,350;" .. WH_TAKE_X .. "," .. WH_TAKE_Y, 80, 4224, 192, 4480, 448, 1);
		WhSeg(t, (WH_SLOT - whCur % WH_SLOT) % WH_SLOT);                  // (to a view's slot: the ambush's views below)
		if (WhSeg(t, 1))
		{
			whTook = t;
			whAmbWas = ambushShown[WH_CAUSE] + ambushHid[WH_CAUSE];
			keepAmbushers = true;
			WhPose(mo, WH_TAKE_X, WH_TAKE_Y, 0);
			WhPressUse(mo);
			WhInfo(String.Format("waiting view %d (slot): RED taken by USE at %s", t / WH_SLOT, WhWhere(mo)));
		}
		if (WhSeg(t, 1)) { WhCheck("waitingRedTakenByUse", carried == whRed && whRed.carried, "said: " .. said); whCarry = whRed; }
		if (WhSeg(t, 3 * WH_SLOT - 1))
		{
			if (whT == WH_SLOT - 2) { WhPose(mo, WH_TAKE_X, WH_TAKE_Y, 180); WhInfo(String.Format("waiting view %d (slot): the first wave, from RED's place west", t / WH_SLOT + 1)); }
			if (whT == 2 * WH_SLOT - 2) { WhPose(mo, 2900, 480, 180); WhInfo(String.Format("waiting view %d (slot): the second wave, west to the arch", t / WH_SLOT + 1)); }
			if (whT == 3 * WH_SLOT - 2)
			{
				int came = ambushShown[WH_CAUSE] + ambushHid[WH_CAUSE] - whAmbWas, inWing, elsewhere;
				string s = WhSpots(WH_CAUSE, inWing, elsewhere);
				int imps = 0, demons = 0;
				let it = ThinkerIterator.Create("Actor");
				Actor a;
				while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && WhInWing(a.pos.xy)) { if (a is "DoomImp") imps++; else if (a is "Demon") demons++; }
				WhCheck("waitingAmbushCame", came == 5 && inWing == 0 && imps == 3 && demons == 2,
					String.Format("%d came (of cause %d), %d spots left; in the wing now %d imps, %d demons", came, WH_CAUSE, inWing, imps, demons));
				keepAmbushers = false;
				WhInfo(String.Format("%d monsters taken out after the ambush", WhClear()));
				WhPose(mo, WH_TAKE_X, WH_TAKE_Y, 180);
			}
		}
		WhWalk(mo, t, "waitingRedOutOfTheColumnsRoom", "4150,350;3900,400", 80, 3712, 256, 4032, 576, 1);
		WhWalk(mo, t, "waitingRedAlongTheCrossHall", "3600,420;3000,470;2700,480", 160, 2624, 320, 2816, 576, 1);
		WhWalk(mo, t, "waitingRedThroughTheArch", "2592,480;2400,480;1600,480", 160, 1472, 128, 2560, 1344, 1);
		WhWalk(mo, t, "waitingRedThroughTheCorridorIntoTheLobby", "1440,480;1200,480;1000,480", 110, 0, 0, 1024, 640, 0);
		WhWalk(mo, t, "waitingRedToFrame102", "960,330", 50, 0, 0, 1024, 640, 0);
		if (WhSeg(t, 1)) { whCarry = null; WhAtFrame(mo, 102); WhPressUse(mo); }
		if (WhSeg(t, 1))
		{
			AjarFrame f = FindFrame(102);
			WhCheck("waitingRedHungIn102", !carried && f && f.door == whRed, String.Format("%s; said: %s", WhWhere(mo), said));
			Console.Printf("AJARTEST waitingDone=1 checks=%d failed=%d", checkCount, checkFails);
			CVar.FindCVar("ajar_done").SetInt(1);
		}
		WhDrive(mo);
	}
}
