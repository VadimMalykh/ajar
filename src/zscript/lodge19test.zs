// MAP19's prologue headless (lodge19.zs; the model tools/puzzle19pro.py): MAP=MAP19 MODE=8..11 tools/smoke.sh.
//   8   the model's walk: the knock (the leaf hung 2 s after it), into the cell (the lamp green), back to the doorway
//       (nothing), well inside (the porter at the hinges), back to the doorway before the leaf comes off (it is left
//       hanging: the look at the very tic), well inside again (the leaf off, the face shut), the walk (5 to 8 s), out
//       of the face into the booth and down into the hall: the pass issued there, the figure on him, the game saved;
//       no way back up the drop at a run. The hall's company left in, he seen (god mode, not notarget): none of them
//       wakes while he is in the cell or the room, also not to a shot's noise in the cell and in the room
//   9   the porter killed with the leaf hung in I and him in the cell: the leaf stays in I, nothing happens until
//       another comes out of the staff door 30 s later, the same class, not counted; it takes the round on
//   10  the porter killed mid-walk, the leaf on its back: the leaf is hung in II at once; the next one to II's post
//   11  the porter killed after II: the leaf stays in II; the next one to II's post
//   12  views, not a test: the lodge posed for tools/smoke_MAP19_12.cfg's screenshots (each pose held 60 tics from tic
//       40 on; see Views)
// Each run ends in the pass hall with the pass issued. In 9 to 12 every monster but the porter is taken away and he is
// unseen.

class LodgeTest : EventHandler
{
	const RUN = 16.67;
	const KNOCK_LINE = 1989;     // map_paper.KNOCK_LINE: BROWN's far side's mouth
	int tic, checks, fails, pc, k, opT, lastPc, mode;
	bool stepped, finished;
	AjarHandler h;
	AjarLodge l;
	Array<Actor> hall;           // the pass hall's company at the start
	int hallWoke;                // the first tic one of them had him as its target (0: none yet)
	Vector3 hallWokeAt;
	int t0;                      // a mark
	int monsters0, items0, secrets0;
	Vector3 landPos;

	bool Testing() { int m = CVar.GetCVar("ajar_autotest").GetInt(); return m >= 8 && m <= 12 && level.mapname ~== "MAP19"; }
	bool Op() { bool me = k == pc && !stepped; k++; return me; }
	void Next() { pc++; stepped = true; }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info t=%d %s", level.maptime, s); }
	string P(Vector3 p) { return String.Format("(%.1f,%.1f,%.1f)", p.x, p.y, p.z); }
	string Status()
	{
		return String.Format("stage %d, leaf %s, porter %s %s, been %d, knock %d, hung I %d, off %d, hung II %d, deaths %d, returns %d",
			l.stage, !l.leaf ? "none" : l.leaf.frame ? String.Format("in %d", l.leaf.frame.args[0]) : l.leaf.carried ? "carried" : "leaning",
			l.porter ? (l.porter.health > 0 ? "alive" : "dead") : "none", l.porter ? P(l.porter.pos) : "", l.been, l.knockAt,
			l.hungIAt, l.offAt, l.hungIIAt, l.deaths, l.returns);
	}

	// --- moves (each returns true when it is over) ---------------------------------------------------------------
	// Run at `angle` (turned that way first) until `done` says so; at most `limit` tics.
	bool Go(Actor mo, double angle, bool done, int limit = 200)
	{
		if (opT == 0) { mo.angle = angle; mo.pitch = 0; }
		if (done || opT >= limit) { mo.vel.xy = (0, 0); return true; }
		mo.vel.xy = Actor.AngleToVector(mo.angle, RUN);
		return false;
	}
	bool Stand(Actor mo, int n) { mo.vel.xy = (0, 0); return opT >= n; }
	// On foot to x, y in the same room (no crossing).
	bool WalkTo(Actor mo, double x, double y, int limit = 200)
	{
		Vector2 d = (x, y) - mo.pos.xy;
		double len = d.Length();
		if (len < 0.5 || opT >= limit) { mo.vel.xy = (0, 0); return true; }
		mo.vel.xy = len <= RUN ? d : d / len * RUN;
		return false;
	}
	bool Till(bool cond, int limit) { return cond || opT >= limit; }

	void KnockNow(Actor mo)
	{
		let it = level.CreateLineIdIterator(KNOCK_LINE);
		int li = it.Next();
		if (li >= 0) level.lines[li].Activate(mo, 0, SPAC_Use);
		else Check("knockLineFound", false);
	}

	void Kill(Actor mo)
	{
		if (l.porter && l.porter.health > 0) l.porter.DamageMobj(mo, mo, 1000, 'Bullet');
	}

	void Watch(Actor mo)
	{
		if (hallWoke) return;
		for (int i = 0; i < hall.Size(); i++)
		{
			if (hall[i] && hall[i].health > 0 && hall[i].target == mo)
			{
				hallWoke = level.maptime;
				hallWokeAt = mo.pos;
				Info(String.Format("the hall's company woke: %s at %s, he at %s", hall[i].GetClassName(), P(hall[i].pos), P(mo.pos)));
				return;
			}
		}
	}

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		tic++;
		if (tic == 1)
		{
			mode = CVar.GetCVar("ajar_autotest").GetInt();
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			l = AjarLodge.Get();
			mo.player.cheats |= mode == 8 ? CF_GODMODE : CF_GODMODE | CF_NOTARGET;
			lastPc = -1;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			Array<Actor> gone;
			while (a = Actor(it.Next()))
			{
				if (!a.bIsMonster || a is "AjarGatePorter") continue;
				if (mode != 8) gone.Push(a);
				else if (AjarLodge.Inside(a.pos, AjarLodge.PH_X1, AjarLodge.PH_Y1, AjarLodge.PH_X2, AjarLodge.PH_Y2)) hall.Push(a);
			}
			for (int i = 0; i < gone.Size(); i++) { gone[i].ClearCounters(); gone[i].Destroy(); }
			monsters0 = level.total_monsters;
			items0 = level.total_items;
			secrets0 = level.total_secrets;
			Info(String.Format("MODE=%d; the level's totals: monsters %d (after the test's clearing out), items %d, secrets %d; the hall's company %d",
				mode, monsters0, items0, secrets0, hall.Size()));
		}
		if (!l || !l.active || !l.leaf || tic < 3) return;
		if (pc != lastPc) { lastPc = pc; opT = 0; }
		else opT++;
		k = 0;
		stepped = false;
		if (mode == 8) Walk(mo);
		else if (mode == 9) KilledAtI(mo);
		else if (mode == 10) KilledMidWalk(mo);
		else if (mode == 11) KilledAfterII(mo);
		else if (mode == 12) { Views(mo); return; }
		if (mode == 8) Watch(mo);
		NoteLanding(mo);
		if (pc >= k && !finished)
		{
			finished = true;
			Console.Printf("AJARTEST info %s", Status());
			Console.Printf("AJARTEST lodgeDone=1 checks=%d failed=%d", checks, fails);
		}
	}

	// --- the first things, in every mode ---------------------------------------------------------------------------
	void AtStart(Actor mo)
	{
		if (!Op()) return;
		Check("startsInTheWaitingRoom", l.InRoom(mo) && mo.pos.z == 48 && abs(Actor.DeltaAngle(mo.angle, 90)) < 1, P(mo.pos));
		Check("noPassBeforeTheDrop", !AjarPassDouble.Get() && h.said.IndexOf("pass") < 0, h.said);
		Check("leafOnThePortersBack", l.porter && l.porter.loot == l.leaf && l.leaf.carried && !l.leaf.frame && l.leaf.staff
			&& !l.Frame(AjarLodge.FRAME_I).door && !l.Frame(AjarLodge.FRAME_II).door && l.AtPost(1), Status());
		Check("porterNotCounted", l.porter && !l.porter.bCountKill && l.leaf.Label() == "BROWN" && l.leaf.Colour() == 22
			&& l.leaf.BackTex() == "AJDR22", String.Format("%s %d %s", l.leaf.Label(), l.leaf.Colour(), l.leaf.BackTex()));
		Check("lampRed", l.lamp && !l.lamp.green);
		Next();
	}

	// Into the cell through the face (the leaf in I), standing in it.
	void IntoTheCell(Actor mo, string name)
	{
		if (Op() && WalkTo(mo, 768, -240)) Next();
		if (Op() && Go(mo, 90, l.InCell(mo) && mo.pos.y >= 160)) Next();
		if (Op())
		{
			Check(name, l.InCell(mo) && mo.pos.z == 48 && l.been && l.lamp.green, String.Format("player %s; %s", P(mo.pos), Status()));
			Next();
		}
	}

	// Back through frame I into the waiting room, `y` the place to stop (deep under -256).
	void BackIn(Actor mo, double y)
	{
		if (Op() && WalkTo(mo, 704, 160)) Next();
		if (Op() && Go(mo, 270, l.InRoom(mo) && mo.pos.y <= y)) Next();
	}

	// Out of the face into the booth (the leaf in II), round the porter's pen and down into the pass hall.
	void Down(Actor mo, string name)
	{
		if (Op() && WalkTo(mo, 768, -240)) Next();
		if (Op() && Go(mo, 90, mo.pos.x > 960 && mo.pos.y > 16, 120)) Next();
		if (Op() && WalkTo(mo, 1120, 120)) Next();
		if (Op() && Go(mo, 90, l.landed && mo.pos.z == 0 && mo.pos.y > 300, 250)) Next();
		if (Op())
		{
			let dbl = AjarPassDouble.Get();
			Check(name, l.landed && l.saved && dbl && dbl.IsIdentity() && h.said.IndexOf("Your pass is issued") == 0 && mo.pos.z == 0
				&& AjarLodge.Inside(mo.pos, AjarLodge.PH_X1, AjarLodge.PH_Y1, AjarLodge.PH_X2, AjarLodge.PH_Y2) && l.LeafIn(AjarLodge.FRAME_II),
				String.Format("landed at tic %d; player %s; the double %s; said \"%s\"; %s", l.landedAt, P(mo.pos), dbl ? P(dbl.pos) : "none", h.said, Status()));
			Next();
		}
	}

	// --- MODE=8: the model's walk ------------------------------------------------------------------------------------
	void Walk(Actor mo)
	{
		AtStart(mo);
		if (Op() && Stand(mo, 20)) Next();
		if (Op())
		{
			KnockNow(mo);
			t0 = level.maptime;
			Check("knockHeard", l.knocks == 1 && l.knockAt == t0 && !l.leaf.frame, Status());
			Next();
		}
		if (Op() && Till(l.LeafIn(AjarLodge.FRAME_I), 120))
		{
			Check("hungInI_2sAfterTheKnock", l.LeafIn(AjarLodge.FRAME_I) && l.hungIAt == t0 + AjarLodge.AFTER_KNOCK && l.porter.loot == null,
				String.Format("knocked at %d, hung at %d; %s", t0, l.hungIAt, Status()));
			KnockNow(mo);
			Check("laterKnockOnlySounds", l.knocks == 1 && l.knockAt == t0, Status());
			Next();
		}
		IntoTheCell(mo, "inTheCell_lampGreen");
		if (Op()) { mo.A_AlertMonsters(); Next(); }
		if (Op() && Stand(mo, 35))
		{
			Check("cellUnseenUnheard", !hallWoke && hall.Size() == 5, String.Format("company %d, woke at %d", hall.Size(), hallWoke));
			h.UseFrame(l.Frame(AjarLodge.FRAME_I), mo);
			Check("onlyThePorterTakesIt", l.LeafIn(AjarLodge.FRAME_I) && !h.carried && h.said.IndexOf("Only the porter") >= 0, h.said);
			Next();
		}
		BackIn(mo, -224);                                       // in the room, but within 64 of its doorway
		if (Op() && Stand(mo, 60))
		{
			Check("atTheDoorwayNothing", l.stage == AjarLodge.ST_ATI && l.LeafIn(AjarLodge.FRAME_I), Status());
			mo.A_AlertMonsters();
			Next();
		}
		if (Op() && WalkTo(mo, 768, -320)) Next();
		if (Op() && Till(l.stage == AjarLodge.ST_WORK, 5))
		{
			Check("wellInsideThePorterAtTheHinges", l.stage == AjarLodge.ST_WORK, Status());
			Next();
		}
		if (Op() && Stand(mo, 10)) Next();
		if (Op() && WalkTo(mo, 768, -224)) Next();              // back to the doorway before the leaf comes off
		if (Op() && Till(l.stage != AjarLodge.ST_WORK, 60))
		{
			Check("lookedAgainLeafLeftInI", l.stage == AjarLodge.ST_ATI && l.LeafIn(AjarLodge.FRAME_I) && l.rechecks == 1
				&& !hallWoke, Status());
			Next();
		}
		if (Op() && WalkTo(mo, 768, -320)) Next();
		if (Op() && Till(l.stage == AjarLodge.ST_TOII, 60))
		{
			Check("leafOffFaceShut", l.stage == AjarLodge.ST_TOII && !l.leaf.frame && l.porter.loot == l.leaf && l.leaf.carried
				&& l.offAt > 0 && !l.Frame(AjarLodge.FRAME_I).door, Status());
			Next();
		}
		if (Op() && Till(l.LeafIn(AjarLodge.FRAME_II), 400))
		{
			int walk = l.hungIIAt - l.offAt;
			Check("hungInII_5to8sLater", l.LeafIn(AjarLodge.FRAME_II) && walk >= 175 && walk <= 280 && l.stage == AjarLodge.ST_ATII,
				String.Format("%d tics (%.1f s); %s", walk, walk / 35., Status()));
			Check("roomUnseenUnheard", !hallWoke, String.Format("woke at %d", hallWoke));
			Next();
		}
		Down(mo, "downIntoTheHall_passIssued");
		if (Op())
		{
			Info(String.Format("landed %.0f from today's start (896,352); the hall's company woke at tic %d with him at %s (landed at %d)",
				(l.Spot(5).pos.xy - landPos.xy).Length(), hallWoke, P(hallWokeAt), l.landedAt));
			Check("companyWokeAtTheBoothOrLater", !hallWoke || hallWoke >= l.hungIIAt && hallWokeAt.y > -48 && hallWokeAt.x > 960,
				String.Format("woke at %d, he at %s", hallWoke, P(hallWokeAt)));
			Next();
		}
		// no way back up: at a run against the lip, from the hall
		if (Op() && WalkTo(mo, 1104, 300)) Next();
		if (Op() && Go(mo, 270, false, 70)) Next();
		if (Op())
		{
			Check("noWayBackUpTheDrop", mo.pos.z == 0 && mo.pos.y > 256, P(mo.pos));
			Next();
		}
	}

	void NoteLanding(Actor mo) { if (l.landed && landPos == (0, 0, 0)) landPos = mo.pos; }

	// --- MODE=9: killed with the leaf in I, him in the cell -----------------------------------------------------------
	void KilledAtI(Actor mo)
	{
		AtStart(mo);
		if (Op() && Till(l.LeafIn(AjarLodge.FRAME_I), 260))
		{
			Check("hungInI_6sAfterTheStart", l.hungIAt == AjarLodge.FIRST_HANG, Status());
			Next();
		}
		IntoTheCell(mo, "inTheCell");
		if (Op())
		{
			Kill(mo);
			Check("killedLeafStaysInI", l.porter.health <= 0 && l.LeafIn(AjarLodge.FRAME_I) && l.deaths == 1 && h.said.IndexOf("porter is down") >= 0, Status());
			Next();
		}
		BackIn(mo, -320);
		if (Op() && Stand(mo, 70))
		{
			Check("nobodyToTakeIt", l.LeafIn(AjarLodge.FRAME_I) && l.stage == AjarLodge.ST_ATI, Status());
			Next();
		}
		if (Op() && Till(l.returns == 1, 1200))
		{
			Check("anotherOutOfTheStaffDoor30sLater", l.returns == 1 && l.porter.health > 0 && l.porter.GetClass() == "AjarGatePorter"
				&& !l.porter.bCountKill && level.total_monsters == monsters0 && level.maptime - l.deadAt >= AjarLodge.COMES_AFTER
				&& level.maptime - l.deadAt < AjarLodge.COMES_AFTER + 36, String.Format("%d tics after; %s", level.maptime - l.deadAt, Status()));
			Next();
		}
		if (Op() && Till(l.LeafIn(AjarLodge.FRAME_II), 900))
		{
			Check("theRoundGoesOn_hungInII", l.LeafIn(AjarLodge.FRAME_II) && l.offAt > l.deadAt && l.stage == AjarLodge.ST_ATII, Status());
			Next();
		}
		Down(mo, "downIntoTheHall_passIssued");
	}

	// --- MODE=10: killed mid-walk, the leaf on its back -------------------------------------------------------------
	void KilledMidWalk(Actor mo)
	{
		AtStart(mo);
		if (Op() && Till(l.LeafIn(AjarLodge.FRAME_I), 260)) Next();
		IntoTheCell(mo, "inTheCell");
		BackIn(mo, -320);
		if (Op() && Till(l.stage == AjarLodge.ST_TOII, 120)) Next();
		if (Op() && Stand(mo, 60))
		{
			bool mid = l.stage == AjarLodge.ST_TOII && l.porter.loot == l.leaf;
			Kill(mo);
			Check("killedMidWalk_hungInIIAtOnce", mid && l.porter.health <= 0 && l.LeafIn(AjarLodge.FRAME_II) && l.stage == AjarLodge.ST_ATII
				&& l.hungIIAt == l.deadAt, Status());
			Next();
		}
		Down(mo, "downIntoTheHall_passIssued");
		ReturnsToII(mo);
	}

	// --- MODE=11: killed after II ---------------------------------------------------------------------------------------
	void KilledAfterII(Actor mo)
	{
		AtStart(mo);
		if (Op() && Till(l.LeafIn(AjarLodge.FRAME_I), 260)) Next();
		IntoTheCell(mo, "inTheCell");
		BackIn(mo, -320);
		if (Op() && Till(l.LeafIn(AjarLodge.FRAME_II), 400)) Next();
		if (Op() && Stand(mo, 10))
		{
			Kill(mo);
			Check("killedAfterII_leafStays", l.porter.health <= 0 && l.LeafIn(AjarLodge.FRAME_II) && l.stage == AjarLodge.ST_ATII, Status());
			Next();
		}
		Down(mo, "downIntoTheHall_passIssued");
		ReturnsToII(mo);
	}

	// --- MODE=12: the views ---------------------------------------------------------------------------------------------
	void Pose(Actor mo, double x, double y, double angle, double pitch, double z = 48)
	{
		mo.SetOrigin((x, y, z), false);
		mo.vel = (0, 0, 0);
		mo.angle = angle;
		mo.pitch = pitch;
		mo.player.vel = (0, 0);
	}

	void Views(Actor mo)
	{
		int t = level.maptime;
		mo.vel = (0, 0, 0);
		// a: at the start, the shut face (the porter waits: FIRST_HANG put off)
		if (t < 100) { l.knockAt = -1; if (t == 40) Pose(mo, 768, -330, 90, 0); }
		if (t == 100) { l.HangIn(AjarLodge.FRAME_I); l.stage = AjarLodge.ST_ATI; Pose(mo, 768, -300, 90, 0); }      // b
		if (t == 160) Pose(mo, 704, 120, 90, 0);                                                                    // c: in the cell, the porter
		if (t == 220) Pose(mo, 676, 150, 60, -4);                                                                   // c2: the hall through the glass
		if (t == 280) { l.TakeFrom(AjarLodge.FRAME_I); l.offAt = t; l.stage = AjarLodge.ST_TOII; l.workT = 0; l.porter.Route(6, 2, 3); Pose(mo, 768, -300, 90, 0); }   // d
		if (t == 340) Pose(mo, 768, -250, 90, 0);                                                                   // d2: the shut face close
		if (t == 400) Pose(mo, 720, 150, 20, 0);                                                                    // d3: (from the cell) the porter at its desk
		if (t == 460) Pose(mo, 720, 160, 8, 0);                                                                     // d4: ... on its way to the pen
		if (t == 520) { if (!l.LeafIn(AjarLodge.FRAME_II)) l.SkipPrologue(mo); Pose(mo, 768, -300, 90, 0); }       // e
		if (t == 580) Pose(mo, 792, -212, 128, 0);                                                                  // e2: close, the cell to the left
		if (t == 640) Pose(mo, 1024, 420, 270, -6, 0);                                                              // f
		if (t == 700) Pose(mo, 704, 170, 270, -14);                                                                 // i: in the cell, INSPECTION over I
		if (t == 760) Pose(mo, 1100, 120, 250, -10);                                                                // h: in the booth, ISSUE over II
		if (t == 820) Pose(mo, 920, 120, 160, 0);                                                                   // h2: the staff side, the cell
		if (t == 880) Pose(mo, 700, -330, 0, -4);                                                                   // j: the notice
		if (t == 940) Pose(mo, 850, -260, 215, 0);                                                                  // k: the clock, the bench
		if (t == 1000) Console.Printf("AJARTEST lodgeDone=1 checks=0 failed=0 (views)");
	}

	void ReturnsToII(Actor mo)
	{
		if (Op() && Till(l.returns == 1, 1200)) Next();
		if (Op() && Till(l.AtPost(3), 200))
		{
			Check("nextPorterToIIsPost_leafStays", l.returns == 1 && l.porter.health > 0 && l.AtPost(3) && l.LeafIn(AjarLodge.FRAME_II)
				&& !l.porter.bCountKill, Status());
			Next();
		}
	}
}
