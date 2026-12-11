// MAP17 "Made to Order" in the classic package (build/ajar-classic.pk3 loaded after ajar.pk3): the gallery and the
// canteen of MAP27's eve, north of the dispatch wing (tools/map_parts.py level17; PLAN.md, "MAP17: the gallery and the
// canteen, as built (2026-12-11)").
//   MAP=MAP17 MODE=12 tools/smoke.sh <dir> (tools/smoke_MAP17_12.cfg: a screenshot at 35 + 70 n; TIMEOUT 600)
//   12  as loaded: nobody in the wing, the doorway's line shut to monsters, the find at block 25's foot, no music or
//       secret of the wing's own; the views (the doorway and GALLERY from across the dispatch wing, close and aslant,
//       the lead from the doorway, the gallery from its south end with the scale, MAP27's eye points of the gallery and
//       the canteen moved with the part, the canteen from its opening, the find, the three closed mouths shut, back
//       from the gallery and from the lead into the wing); then on foot by the player's own forward key at a run from
//       inside the dispatch wing: through the doorway and the lead, through the mouth, up the gallery to the canteen's
//       opening, into the canteen to block 25's west foot, the find picked up, and back into the dispatch wing; last, a
//       demon set on him from the dispatch wing while he stands in the gallery's south end stays south of the doorway.
// The wing (MAP10's (x, y) at (x + 1344, y + 1152)): the doorway x 1824..1952, y 960..976; the lead y 976..1024; the
// gallery x 1728..2048, y 1024..2560; mouth 46 (the canteen's opening) x 1664..1728, y 2176..2368; the canteen x
// 1024..1728, y 2112..3392; block 25 x 1248..1440, y 2944..3136; the find at (1184, 3016) and (1184, 3064).
// MAP17's monsters and ambushers are taken out after the first tic (MtoClearOut), once they have been looked for in
// the wing as the level is loaded.
extend class AjarHandler
{
	const GW_VIEWS = 15;
	const GW_SLOT = 70;          // a view's tics: posed at GW_SLOT k, its screenshot at GW_SLOT k + 35 (the cfg)
	const GW_RUN = 0x3200;
	const GW_DX = 1344;          // the part's move from MAP10 (map_parts.WINGS["MAP17"])
	const GW_DY = 1152;
	Array<double> gwPathX, gwPathY;
	int gwPathI, gwCur, gwT, gwHealthWas, gwShellsWas;
	bool gwWalking;
	Vector2 gwGoal;
	Actor gwMedikit, gwShells, gwDemon;
	double gwDemonMaxY, gwDemonNear;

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
	// a walk on from where he stands along `pts`, `n` tics; at its end he is to be within 24 of the last point, in the
	// box x1 y1 x2 y2 and piece `piece` (0 MAP17's own, the opening and the lead included; 1 the gallery and the canteen)
	void GwWalk(Actor mo, int t, string what, string pts, int n, double x1, double y1, double x2, double y2, int piece)
	{
		if (!GwSeg(t, n)) return;
		if (gwT == 0) GwPath(pts);
		if (gwT == n - 1)
		{
			Vector2 last = (gwPathX[gwPathX.Size() - 1], gwPathY[gwPathY.Size() - 1]);
			bool ok = (mo.pos.xy - last).Length() < 24 && InBox(mo, x1, y1, x2, y2) && GwPiece(mo.pos.xy) == piece;
			GwCheck(what, ok, GwWhere(mo));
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

	void GalleryScript(Actor mo, int t)
	{
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		if (t == 0)
		{
			// as the level is loaded, before anything moves or is taken out
			int n = 0, amb = 0, all = 0;
			string who = "";
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next()))
			{
				if (!(a.bIsMonster || a is "AjarAmbush")) continue;
				all++;
				if (a is "AjarAmbush") amb++;
				if (GwInWing(a.pos.xy)) { n++; who = who .. String.Format("%s at (%.0f,%.0f) ", a.GetClassName(), a.pos.x, a.pos.y); }
			}
			GwCheck("galleryNobodyInTheWing", n == 0 && all > 0, String.Format("%d monsters and ambushers in the level now (%d ambushers), %d in the wing %s", all, amb, n, who));
			int lines = 0, shut = 0;
			for (int i = 0; i < level.lines.Size(); i++)
			{
				Line l = level.lines[i];
				if (l.v1.p.y != 960 || l.v2.p.y != 960 || min(l.v1.p.x, l.v2.p.x) < 1824 || max(l.v1.p.x, l.v2.p.x) > 1952 || !l.backsector) continue;
				lines++;
				if (l.flags & Line.ML_BLOCKMONSTERS) shut++;
			}
			GwCheck("galleryDoorwayShutToMonsters", lines > 0 && shut == lines, String.Format("%d lines of the doorway, %d shut to monsters", lines, shut));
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
		if (t == 1) MtoClearOut();
		if (t == 18) Console.MidPrint(smallfont, "");       // the level's opening hint, off the first view
		// --- the views ------------------------------------------------------------------------------------------------
		int k = t / GW_SLOT, at = t % GW_SLOT;
		if (k >= 1 && k <= GW_VIEWS)
		{
			if (at == 1) GwInfo(String.Format("gallery view %d: %s", k, GwWhere(mo)));
			if (at != 0) return;
			Vector2 v;
			switch (k)
			{
			case 1: GwPose(mo, 1888, 400, 90); break;                       // the doorway and GALLERY from across the wing
			case 2: GwPose(mo, 1888, 840, 90, -6); break;                   // ... close
			case 3: GwPose(mo, 1760, 700, 52); break;                       // ... aslant from the west, by the TEAL leaves
			case 4: GwPose(mo, 1888, 966, 90); break;                       // the lead from the doorway: the gallery beyond
			case 5: GwPose(mo, 1840, 1048, 76); break;                      // the gallery from its south end: the scale
			case 6: v = GwW(544, 1000); GwPose(mo, v.x, v.y, 270); break;    // MAP27 20: the gallery south to its mouth
			case 7: GwPose(mo, 1696, 2272, 180); break;                     // the canteen from its opening (mouth 46)
			case 8: v = GwW(220, 1490); GwPose(mo, v.x, v.y, 128); break;    // MAP27 78: the canteen from the mouth's leg
			case 9: v = GwW(0, 1560); GwPose(mo, v.x, v.y, 90); break;       // MAP27 79: block 25
			case 10: GwPose(mo, 1132, 2868, 75, 10); break;                 // the find at block 25's west foot
			case 11: v = GwW(584, 704); GwPose(mo, v.x, v.y, 180); break;    // the gallery's west mouth (id's line 187): a shutter
			case 12: v = GwW(544, 1208); GwPose(mo, v.x, v.y, 90); break;    // its north mouth (213): doors
			case 13: v = GwW(-122, 1888); GwPose(mo, v.x, v.y, 180); break;  // the canteen's west mouth (818): a shutter
			case 14: GwPose(mo, 1888, 1400, 270); break;                    // back from the gallery to the dispatch wing
			case 15: GwPose(mo, 1888, 1010, 270); break;                    // ... from the lead, into the wing
			}
			return;
		}
		// --- on foot, from inside the dispatch wing -------------------------------------------------------------------
		gwCur = GW_SLOT * (GW_VIEWS + 1);
		if (GwSeg(t, 1)) { GwPose(mo, 1888, 700, 90); mo.A_SetHealth(100); GwInfo("the walk from the dispatch wing: " .. GwWhere(mo)); }
		GwWalk(mo, t, "galleryThroughTheDoorwayIntoTheLead", "1888,940;1888,1000", 70, 1824, 976, 1952, 1024, 0);
		GwWalk(mo, t, "galleryUpToTheCanteensOpening", "1888,1100;1888,2272", 200, 1728, 1024, 2048, 2560, 1);
		GwWalk(mo, t, "galleryIntoTheCanteen", "1700,2272;1540,2272;1540,2660", 140, 1024, 2112, 1664, 3392, 1);
		if (GwSeg(t, 1)) { mo.A_SetHealth(20); gwHealthWas = mo.health; gwShellsWas = mo.CountInv("Shell"); }
		GwWalk(mo, t, "galleryToBlock25sFoot", "1212,2848;1184,3016;1184,3064", 120, 1024, 2944, 1248, 3136, 1);
		if (GwSeg(t, 1))
		{
			bool gone = (!gwMedikit || gwMedikit.bNoSector || gwMedikit.bInvisible) && (!gwShells || gwShells.bNoSector || gwShells.bInvisible);
			GwCheck("galleryFindPickedUp", gone && mo.health >= gwHealthWas + 25 && mo.CountInv("Shell") >= gwShellsWas + 20,
				String.Format("health %d (was %d), shells %d (was %d)", mo.health, gwHealthWas, mo.CountInv("Shell"), gwShellsWas));
		}
		GwWalk(mo, t, "galleryBackIntoTheDispatchWing", "1212,2848;1540,2660;1540,2272;1888,2272;1888,1100;1888,1000;1888,700", 450,
			1728, -448, 2176, 960, 0);
		// a demon set on him from the dispatch wing while he stands in the gallery's south end: the doorway holds it
		if (GwSeg(t, 1))
		{
			GwPose(mo, 1888, 1060, 270);
			mo.player.cheats &= ~CF_NOTARGET;
			gwDemon = Actor.Spawn("Demon", (1888, 820, 0));
			gwDemon.angle = 90;
			gwDemon.target = mo;
			gwDemon.SetState(gwDemon.SeeState);
		}
		if (GwSeg(t, 210))
		{
			mo.player.cheats &= ~CF_NOTARGET;
			GwPose(mo, 1888, 1060, 270);
			if (gwDemon && gwDemon.health > 0 && gwDemon.target != mo) gwDemon.target = mo;
			if (gwDemon)
			{
				if (gwT == 0) { gwDemonMaxY = gwDemon.pos.y; gwDemonNear = 9999; }
				gwDemonMaxY = max(gwDemonMaxY, gwDemon.pos.y);
				gwDemonNear = min(gwDemonNear, (gwDemon.pos.xy - (1888, 960)).Length());
			}
			if (gwT % 35 == 0) GwInfo(String.Format("the demon at t=%d: %s", t, GwWhere(gwDemon)));
			if (gwT == 209)
			{
				GwCheck("galleryDoorwayHoldsADemon", gwDemon && gwDemon.health > 0 && gwDemonMaxY + gwDemon.radius <= 960.5
					&& gwDemonNear < 96, String.Format("%s; its northmost y %.1f (its radius %.0f), nearest the doorway's middle %.1f",
					GwWhere(gwDemon), gwDemonMaxY, gwDemon ? gwDemon.radius : 0, gwDemonNear));
			}
		}
		if (GwSeg(t, 1))
		{
			mo.player.cheats |= CF_NOTARGET;
			if (gwDemon) gwDemon.Destroy();
			int n = 0;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && GwInWing(a.pos.xy)) n++;
			GwCheck("galleryNobodyCameIn", n == 0, String.Format("%d monsters alive in the wing", n));
			Console.Printf("AJARTEST galleryDone=1 checks=%d failed=%d", checkCount, checkFails);
			CVar.FindCVar("ajar_done").SetInt(1);
		}
		GwDrive(mo);
	}
}
