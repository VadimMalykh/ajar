// MAP17 "Made to Order" in the classic package (build/ajar-classic.pk3 loaded after ajar.pk3): the gallery and the
// canteen of MAP27's eve, north of the dispatch wing (tools/map_parts.py level17; PLAN.md, "MAP17: the gallery and the
// canteen, as built (2026-12-11)"), alive since 2026-12-11 (map_parts, "the wings alive"): BLUE leans in the canteen at
// block 25's south foot, the level's monsters live in the wing (deaf), BLUE first taken springs an ambush there,
// supplies lie along the way, the doorway is open to monsters.
//   MAP=MAP17 MODE=12 tools/smoke.sh <dir> (tools/smoke_MAP17_12.cfg: a screenshot at each of the script's shots, by
//   the level's time, each named in the log: "AJARTEST info shot n at t=..: ..."; it quits once the script is through)
//   12  as loaded: BLUE at its place in the canteen and nowhere else, the residents by kind for the skill, deaf, free to
//       move, none by the doorway or the gallery's mouth; the ambush's spots on BLUE in the wing; the supplies and the
//       find; the doorway's line open to monsters; no music or secret of the wing's own. Everything of the level's
//       outside the wing taken out (but the ambush on BLUE, the level's own included). The views (the doorway and
//       GALLERY from across the dispatch wing, close, the lead from the doorway, the gallery from its south end, its
//       residents half way, the cacodemon at its north end, MAP27's eye points moved with the part, BLUE as first seen
//       from the canteen's opening, the canteen's residents among the tables and by the block, the find, the three
//       closed mouths shut, back from the gallery and the lead). Then on foot by the player's own forward key at a run
//       from inside the dispatch wing: through the doorway and the lead, up the gallery to the canteen's opening, into
//       the canteen to block 25's west foot (the find picked up), round to BLUE, BLUE taken by a real press of USE; the
//       ambush comes (kept, as in play, for its views: the gallery's south half, the canteen behind him) and all of it
//       counted; every monster taken out; BLUE carried back on foot, the stimpacks of the gallery picked up on the way,
//       through the lead and the doorway into the dispatch wing to door B; BLUE hung in 103 (the kiln, posed there: door
//       B opens only with order 2) by a real press, as order 3 has it. Last, a demon set on him from the dispatch wing
//       while he stands in the gallery's south end comes through the doorway.
// The wing (MAP10's (x, y) at (x + 1344, y + 1152)): the doorway x 1824..1952, y 960..976; the lead y 976..1024; the
// gallery x 1728..2048, y 1024..2560; mouth 46 (the canteen's opening) x 1664..1728, y 2176..2368; the canteen x
// 1024..1728, y 2112..3392; block 25 x 1248..1440, y 2944..3136; the find at (1184, 3016) and (1184, 3064).
extend class AjarHandler
{
	const GW_RUN = 0x3200;
	const GW_DX = 1344;          // the part's move from MAP10 (map_parts.WINGS["MAP17"])
	const GW_DY = 1152;
	const GW_BLUE_X = 1360;      // map_parts.BLUE17
	const GW_BLUE_Y = 2888;
	const GW_BLUE_A = 270;
	Array<double> gwPathX, gwPathY;
	int gwPathI, gwCur, gwT, gwHealthWas, gwShellsWas, gwShots, gwAmbushAt, gwCameAt;
	bool gwWalking;
	Vector2 gwGoal;
	Actor gwMedikit, gwShells, gwDemon;
	AjarDoor gwBlue;
	double gwDemonMaxY;

	bool GwSeg(int t, int n) { bool now = t >= gwCur && t < gwCur + n; if (now) gwT = t - gwCur; gwCur += n; return now; }
	int GwPiece(Vector2 p) { return level.PointInSector(p).GetUDMFInt('user_piece'); }
	Vector2 GwW(double x, double y) { return (x + GW_DX, y + GW_DY); }      // MAP10's (x, y) of the part, here
	void GwInfo(string s) { Console.Printf("AJARTEST info %s", s); }
	void GwCheck(string what, bool ok, string info = "")
	{
		Check(what, ok);
		if (info != "") GwInfo(what .. ": " .. info);
	}
	string GwWhere(Actor a)
	{
		return a ? String.Format("(%.0f,%.0f,%.0f) facing %.0f, sector %d, piece %d", a.pos.x, a.pos.y, a.pos.z, a.angle,
			a.CurSector.Index(), GwPiece(a.pos.xy)) : "gone";
	}
	void GwPose(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, level.PointInSector((x, y)).floorplane.ZatPoint((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
	}
	// a view: posed on the segment's first tic, the screenshot 35 tics later (named in the log)
	void GwView(Actor mo, int t, string what, double x, double y, double ang, double pitch = 0)
	{
		if (!GwSeg(t, 70)) return;
		if (gwT == 0) GwPose(mo, x, y, ang, pitch);
		if (gwT == 35) { GwShot(what .. ": " .. GwWhere(mo)); }
	}
	void GwShot(string what)
	{
		gwShots++;
		GwInfo(String.Format("shot %d at t=%d: %s", gwShots, level.maptime, what));
	}
	// facing from (x, y) toward (tx, ty)
	double GwToward(double x, double y, double tx, double ty) { return VectorAngle(tx - x, ty - y); }
	void GwPath(string pts)
	{
		gwPathX.Clear(); gwPathY.Clear(); gwPathI = 0; gwWalking = false;
		Array<string> p;
		pts.Split(p, ";");
		for (int i = 0; i < p.Size(); i++)
		{
			Array<string> xy;
			p[i].Split(xy, ",");
			if (xy.Size() == 2) { gwPathX.Push(xy[0].ToDouble()); gwPathY.Push(xy[1].ToDouble()); }
		}
	}
	void GwDrive(Actor mo)
	{
		if (!gwWalking && gwPathI < gwPathX.Size()) { gwGoal = (gwPathX[gwPathI], gwPathY[gwPathI]); gwPathI++; gwWalking = true; }
		if (!gwWalking) return;
		Vector2 d = gwGoal - mo.pos.xy;
		if (d.Length() < 12) { gwWalking = false; mo.vel.xy = (0, 0); return; }
		let pp = PlayerPawn(mo);
		mo.angle = VectorAngle(d.x, d.y);
		pp.player.cmd.forwardmove = GW_RUN;
		pp.player.cmd.buttons = 0;
		pp.HandleMovement();
	}
	// a real press of USE where he looks: the engine's own CheckUse (reach.zs: RealPress)
	void GwPress(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	// a walk on from where he stands along `pts`, `n` tics; at its end he is to be within 24 of the last point, in the
	// box x1 y1 x2 y2 and piece `piece` (0 MAP17's own, the opening and the lead included; 1 the gallery and the canteen);
	// `door`: BLUE carried all the way
	void GwWalk(Actor mo, int t, string what, string pts, int n, double x1, double y1, double x2, double y2, int piece, bool door = false)
	{
		if (!GwSeg(t, n)) return;
		if (gwT == 0) GwPath(pts);
		if (gwT == n - 1)
		{
			Vector2 last = (gwPathX[gwPathX.Size() - 1], gwPathY[gwPathY.Size() - 1]);
			bool ok = (mo.pos.xy - last).Length() < 24 && InBox(mo, x1, y1, x2, y2) && GwPiece(mo.pos.xy) == piece
				&& (!door || (carried == gwBlue && gwBlue.carried));
			GwCheck(what, ok, GwWhere(mo) .. (door ? ", carrying " .. (carried ? carried.Label() : "nothing") : ""));
			gwPathX.Clear(); gwPathY.Clear(); gwPathI = 0; gwWalking = false; mo.vel.xy = (0, 0);
		}
	}
	Actor GwItem(class<Actor> c, double x, double y)
	{
		let it = ThinkerIterator.Create(c);
		Actor a;
		while (a = Actor(it.Next())) if ((a.pos.xy - (x, y)).Length() < 1) return a;
		return null;
	}
	bool GwInWing(Vector2 p) { return (p.x > 1824 && p.x < 1952 && p.y > 960 && p.y < 1024) || GwPiece(p) == 1; }
	bool GwGone(Actor a) { return !a || a.bNoSector || a.bInvisible; }
	int GwCame() { return ambushShown[12] + ambushHid[12]; }

	// as the level is loaded, before anything moves or is taken out
	void GwAtLoad()
	{
		int sk = G_SkillPropertyInt(SKILLP_ACSReturn);
		// BLUE: at its place in the canteen, leaning, and no other BLUE
		gwBlue = DoorOf(2);
		int blues = 0;
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next())) if (d.args[1] == 2) blues++;
		GwCheck("wingBlueLeansInTheCanteen", blues == 1 && gwBlue && !gwBlue.frame && (gwBlue.pos.xy - (GW_BLUE_X, GW_BLUE_Y)).Length() < 0.5
			&& abs(gwBlue.angle - GW_BLUE_A) < 0.5 && GwPiece(gwBlue.pos.xy) == 1 && gwBlue.CurSector.CenterFloor() == 0,
			String.Format("%d BLUE; %s", blues, GwWhere(gwBlue)));
		// the residents: by kind, deaf, free, none by the doorway or the gallery's mouth
		static const string kinds[] = { "DoomImp", "ShotgunGuy", "ChaingunGuy", "Demon", "HellKnight", "Cacodemon" };
		static const int want0[] = { 2, 1, 1, 1, 1, 0 };          // skill 1 (map_parts: thinned_w, as the level's own)
		static const int want1[] = { 3, 1, 1, 2, 1, 0 };          // skill 2
		static const int want2[] = { 5, 2, 1, 2, 1, 1 };          // skill 3 and up
		Array<int> got;
		for (int i = 0; i < 6; i++) got.Push(0);
		int n = 0, deaf = 0, free = 0, near = 0, other = 0, amb = 0;
		string who = "";
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (a is "AjarAmbush" && a.args[0] == 12 && GwInWing(a.pos.xy)) amb++;
			if (!a.bIsMonster || !GwInWing(a.pos.xy)) continue;
			n++;
			int k = -1;
			string cn = String.Format("%s", a.GetClassName());
			for (int i = 0; i < 6; i++) if (cn ~== kinds[i]) k = i;
			if (k < 0) other++; else got[k]++;
			if (a.bAmbush) deaf++;
			if (a.TestMobjLocation()) free++;
			if ((a.pos.xy - (1888, 960)).Length() <= 300 || (a.pos.xy - (1888, 1024)).Length() <= 300) near++;
			who = who .. String.Format("%s (%.0f,%.0f) ", a.GetClassName(), a.pos.x, a.pos.y);
		}
		bool kindsOk = other == 0;
		string counts = "";
		for (int i = 0; i < 6; i++)
		{
			int w = sk <= 0 ? want0[i] : sk == 1 ? want1[i] : want2[i];
			if (got[i] != w) kindsOk = false;
			counts = counts .. String.Format("%s %d (want %d) ", kinds[i], got[i], w);
		}
		GwCheck("wingResidentsByKind", kindsOk && n > 0, String.Format("skill %d: %d residents: %s; %s", sk + 1, n, counts, who));
		GwCheck("wingResidentsDeafAndFree", deaf == n && free == n && near == 0,
			String.Format("%d deaf, %d free to move, %d within 300 of the doorway or the mouth", deaf, free, near));
		int wantAmb = sk <= 0 ? 3 : sk == 1 ? 4 : 5;
		GwCheck("wingAmbushOnBlue", amb == wantAmb, String.Format("%d spots of cause 12 in the wing (want %d)", amb, wantAmb));
		// the doorway open to monsters
		int lines = 0, shut = 0;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.v1.p.y != 960 || l.v2.p.y != 960 || min(l.v1.p.x, l.v2.p.x) < 1824 || max(l.v1.p.x, l.v2.p.x) > 1952 || !l.backsector) continue;
			lines++;
			if (l.flags & (Line.ML_BLOCKMONSTERS | Line.ML_BLOCKING)) shut++;
		}
		GwCheck("wingDoorwayOpenToMonsters", lines > 0 && shut == 0, String.Format("%d lines of the doorway, %d shut to monsters", lines, shut));
		// the supplies (map_parts.SUPPLIES17) and the find
		static const string sc[] = { "RocketBox", "ShellBox", "Stimpack", "Stimpack", "ShellBox", "RocketBox", "Medikit", "Stimpack" };
		static const double sx[] = { 1520, 1120, 1888, 1888, 1800, 1560, 1620, 1400 };
		static const double sy[] = { 2160, 3160, 1536, 2048, 2440, 2600, 2330, 2420 };
		string miss = "";
		for (int i = 0; i < 8; i++) if (!GwItem(sc[i], sx[i], sy[i]) || GwPiece((sx[i], sy[i])) != 1) miss = miss .. String.Format("%s (%.0f,%.0f) ", sc[i], sx[i], sy[i]);
		GwCheck("wingSuppliesLie", miss == "", "missing: " .. miss);
		gwMedikit = GwItem("Medikit", 1184, 3016);
		gwShells = GwItem("ShellBox", 1184, 3064);
		Sector s24 = level.PointInSector((1184, 3040));
		GwCheck("galleryFindStands", gwMedikit && gwShells && GwPiece((1184, 3040)) == 1 && s24.CenterFloor() == 0 && s24.CenterCeiling() == 240,
			String.Format("medikit %s, shells %s, the canteen's floor %.0f ceiling %.0f", GwWhere(gwMedikit), GwWhere(gwShells), s24.CenterFloor(), s24.CenterCeiling()));
		string mus = level.PointInSector((1888, 1000)).GetUDMFString('user_music') .. level.PointInSector((1888, 1500)).GetUDMFString('user_music')
			.. level.PointInSector((1184, 3040)).GetUDMFString('user_music');
		GwCheck("galleryNoMusicOrSecretOfItsOwn", mus == "" && level.total_secrets == 3,
			String.Format("level music %s; the wing's own '%s'; secrets %d", level.Music, mus, level.total_secrets));
		GwInfo(String.Format("the level's counts as loaded: monsters %d, items %d, secrets %d", level.total_monsters, level.total_items, level.total_secrets));
	}
	// everything of the level's outside the wing out (the ambush on BLUE stays, the level's own spots of it included)
	void GwClearOutside()
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && !GwInWing(a.pos.xy)) { a.ClearCounters(); a.Destroy(); }
		it = ThinkerIterator.Create("AjarAmbush");
		while (a = Actor(it.Next())) if (a.args[0] != 12) a.Destroy();
	}
	void GwAllOut()
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster) { a.ClearCounters(); a.Destroy(); }
	}

	void GalleryScript(Actor mo, int t)
	{
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		if (t == 0) GwAtLoad();
		if (t == 1)
		{
			GwClearOutside();
			int n = 0;
			let it = ThinkerIterator.Create("AjarAmbush");
			Actor a;
			while (a = Actor(it.Next())) n++;
			gwAmbushAt = n;
			GwInfo(String.Format("the ambush on BLUE: %d spots in all (the level's own two in the dispatch wing among them)", n));
		}
		if (t == 18) Console.MidPrint(smallfont, "");       // the level's opening hint, off the first view
		Vector2 v;
		gwCur = 35;
		// --- the views, the residents in their places -----------------------------------------------------------------
		GwView(mo, t, "the doorway and GALLERY from across the dispatch wing", 1888, 400, 90);
		GwView(mo, t, "... close", 1888, 840, 90, -6);
		GwView(mo, t, "the lead from the doorway: the gallery beyond", 1888, 966, 90);
		GwView(mo, t, "the gallery from its south end: the residents half way", 1840, 1048, 76);
		GwView(mo, t, "the gallery's residents half way, by the east wall", 1820, 1560, GwToward(1820, 1560, 1960, 1840));
		GwView(mo, t, "the cacodemon at the gallery's north end", 1820, 2080, GwToward(1820, 2080, 1888, 2470));
		v = GwW(544, 1000); GwView(mo, t, "MAP27 20: the gallery south to its mouth", v.x, v.y, 270);
		GwView(mo, t, "BLUE as first seen, from the canteen's opening", 1700, 2272, GwToward(1700, 2272, GW_BLUE_X, GW_BLUE_Y));
		GwView(mo, t, "BLUE close, its face to him", GW_BLUE_X, 2700, 90, 6);
		GwView(mo, t, "the canteen's residents among the tables", 1580, 2420, GwToward(1580, 2420, 1200, 2900));
		GwView(mo, t, "the canteen's south: the hell knight by the block, the tables", 1310, 2600, GwToward(1310, 2600, 1450, 3150));
		v = GwW(220, 1490); GwView(mo, t, "MAP27 78: the canteen from the mouth's leg", v.x, v.y, 128);
		v = GwW(0, 1560); GwView(mo, t, "MAP27 79: block 25", v.x, v.y, 90);
		GwView(mo, t, "the find at block 25's west foot", 1132, 2868, 75, 10);
		v = GwW(584, 704); GwView(mo, t, "the gallery's west mouth (id's line 187): a shutter", v.x, v.y, 180);
		v = GwW(544, 1208); GwView(mo, t, "its north mouth (213): doors", v.x, v.y, 90);
		v = GwW(-122, 1888); GwView(mo, t, "the canteen's west mouth (818): a shutter", v.x, v.y, 180);
		GwView(mo, t, "back from the gallery to the dispatch wing", 1888, 1400, 270);
		GwView(mo, t, "... from the lead, into the wing", 1888, 1010, 270);
		// --- on foot, from inside the dispatch wing, to BLUE -----------------------------------------------------------
		if (GwSeg(t, 1)) { GwPose(mo, 1888, 700, 90); mo.A_SetHealth(100); GwInfo("the walk from the dispatch wing: " .. GwWhere(mo)); }
		GwWalk(mo, t, "galleryThroughTheDoorwayIntoTheLead", "1888,940;1888,1000", 70, 1824, 976, 1952, 1024, 0);
		GwWalk(mo, t, "galleryUpToTheCanteensOpening", "1800,1100;1800,2272", 200, 1728, 1024, 2048, 2560, 1);
		GwWalk(mo, t, "galleryIntoTheCanteen", "1700,2272;1540,2272;1540,2660", 140, 1024, 2112, 1664, 3392, 1);
		if (GwSeg(t, 1)) { mo.A_SetHealth(20); gwHealthWas = mo.health; gwShellsWas = mo.CountInv("Shell"); }
		GwWalk(mo, t, "galleryToBlock25sFoot", "1212,2848;1184,3016;1184,3064", 120, 1024, 2944, 1248, 3136, 1);
		if (GwSeg(t, 1))
		{
			GwCheck("galleryFindPickedUp", GwGone(gwMedikit) && GwGone(gwShells) && mo.health >= gwHealthWas + 25 && mo.CountInv("Shell") >= gwShellsWas + 20,
				String.Format("health %d (was %d), shells %d (was %d)", mo.health, gwHealthWas, mo.CountInv("Shell"), gwShellsWas));
		}
		GwWalk(mo, t, "wingRoundToBlue", "1184,2900;1250,2850;1360,2850", 90, 1248, 2800, 1440, 2944, 1);
		// BLUE taken by a real press, facing it; the ambush kept, as in play
		if (GwSeg(t, 1))
		{
			mo.angle = GwToward(mo.pos.x, mo.pos.y, gwBlue.pos.x, gwBlue.pos.y);
			keepAmbushers = true;
			int before = GwCame();
			GwPress(mo);
			gwCameAt = t;
			GwCheck("wingBlueTakenByUse", carried == gwBlue && gwBlue.carried && before == 0,
				String.Format("%s, carrying %s; ambushers come before %d", GwWhere(mo), carried ? carried.Label() : "nothing", before));
		}
		if (GwSeg(t, 35)) mo.vel.xy = (0, 0);
		GwView(mo, t, "the ambush on BLUE: the hell knight and the imps in the gallery's south half", 1800, 2100, 270);
		GwView(mo, t, "... the spectres in the canteen behind him", 1600, 2500, GwToward(1600, 2500, 1330, 3100));
		GwView(mo, t, "... the canteen's spectres from BLUE's place", GW_BLUE_X, 2850, 150);
		if (GwSeg(t, 1))
		{
			GwCheck("wingAmbushOnBlueCame", GwCame() == gwAmbushAt && gwAmbushAt > 2,
				String.Format("%d of %d came (shown %d, unseen %d) within %d tics", GwCame(), gwAmbushAt, ambushShown[12], ambushHid[12], t - gwCameAt));
			int n = 0;
			string who = "";
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0) { n++; who = who .. String.Format("%s %s; ", a.GetClassName(), GwWhere(a)); }
			GwInfo(String.Format("%d monsters alive after the ambush: %s", n, who));
			GwAllOut();
			keepAmbushers = false;
		}
		// --- BLUE carried back on foot into the dispatch wing, hung in 103 ----------------------------------------------
		if (GwSeg(t, 1)) { GwPose(mo, GW_BLUE_X, 2850, 270); mo.A_SetHealth(20); gwHealthWas = mo.health; }
		GwWalk(mo, t, "wingBlueCarriedToTheCanteensOpening", "1450,2760;1540,2660;1540,2272;1700,2272", 150, 1664, 2176, 1728, 2368, 1, true);
		GwWalk(mo, t, "wingBlueCarriedDownTheGallery", "1888,2272;1888,2048;1888,1536;1888,1100", 200, 1728, 1024, 2048, 2560, 1, true);
		if (GwSeg(t, 1))
			GwCheck("wingGalleryStimpacksPickedUp", GwGone(GwItem("Stimpack", 1888, 2048)) && GwGone(GwItem("Stimpack", 1888, 1536)) && mo.health >= gwHealthWas + 20,
				String.Format("health %d (was %d)", mo.health, gwHealthWas));
		GwWalk(mo, t, "wingBlueCarriedThroughTheLeadAndTheDoorway", "1888,1000;1888,940;1888,700", 90, 1728, -448, 2176, 960, 0, true);
		GwWalk(mo, t, "wingBlueCarriedToDoorB", "1760,432", 60, 1728, -448, 2176, 960, 0, true);
		if (GwSeg(t, 1))
		{
			GwPose(mo, 1560, -256, 0);                     // (before 103's middle: x 1600, y -288..-224)
			GwPress(mo);
			AjarFrame f = FindFrame(103);
			if (f && f.door != gwBlue)
			{
				GwInfo(String.Format("the press at 103 did not hang BLUE (said \"%s\"): hung by the frame's Activate, as MODE=1", said));
				f.Activate(mo);
			}
			GwCheck("wingBlueHungIn103", f && gwBlue.frame == f && f.door == gwBlue && !carried,
				String.Format("%s; 103 holds %s", GwWhere(mo), f && f.door ? f.door.Label() : "nothing"));
		}
		if (GwSeg(t, 35))
		{
			if (gwT == 0) GwPose(mo, 1470, -150, GwToward(1470, -150, 1600, -256));      // (off the belt, which carries him)
			if (gwT == 20) GwShot("BLUE hung in 103: " .. GwWhere(mo));
		}
		// --- a demon set on him from the dispatch wing while he stands in the gallery's south end: it comes through ----
		if (GwSeg(t, 1))
		{
			GwPose(mo, 1888, 1100, 270);
			mo.player.cheats &= ~CF_NOTARGET;
			gwDemon = Actor.Spawn("Demon", (1888, 820, 0));
			gwDemon.angle = 90;
			gwDemon.target = mo;
			gwDemon.SetState(gwDemon.SeeState);
			gwDemonMaxY = gwDemon.pos.y;
		}
		if (GwSeg(t, 210))
		{
			mo.player.cheats &= ~CF_NOTARGET;
			GwPose(mo, 1888, 1100, 270);
			if (gwDemon && gwDemon.health > 0 && gwDemon.target != mo) gwDemon.target = mo;
			if (gwDemon) gwDemonMaxY = max(gwDemonMaxY, gwDemon.pos.y);
			if (gwT % 35 == 0) GwInfo(String.Format("the demon at t=%d: %s", t, GwWhere(gwDemon)));
			if (gwT == 60) GwShot("a demon set on him from the dispatch wing: " .. GwWhere(gwDemon));
			if (gwT == 209)
				GwCheck("wingDoorwayLetsADemonThrough", gwDemon && gwDemon.health > 0 && gwDemonMaxY - gwDemon.radius > 976,
					String.Format("%s; its northmost y %.1f (its radius %.0f; the lead from y 976)", GwWhere(gwDemon), gwDemonMaxY, gwDemon ? gwDemon.radius : 0));
		}
		if (GwSeg(t, 1))
		{
			mo.player.cheats |= CF_NOTARGET;
			if (gwDemon) gwDemon.Destroy();
			Console.Printf("AJARTEST galleryDone=1 checks=%d failed=%d", checkCount, checkFails);
			CVar.FindCVar("ajar_done").SetInt(1);
		}
		GwDrive(mo);
	}
}
