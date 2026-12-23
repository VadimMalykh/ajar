// The quarter lab's checks (map QUARTER, tools/map_quarter.py; quarter.zs the stillness and the minute; then.zs's SIDE
// and the rig; PLAN.md, "The quarter lab"). MAP=QUARTER MODE=n tools/smoke.sh. NOW's coordinates; THEN (the 13th) is
// y + 4096, SIDE (the 15th) y + 8192, AFTER y - 4096. The hall x -384..384, y 0..1024; the machine's frame in its south
// wall (x -32..32: 141 SIDE, its far end 161 AFTER; the portal line 16 behind the wall); RED's frame east (y 608..672:
// 142 SIDE), BLUE's west (y 320..384: 143 SIDE), their far sides in the north wall (RED x -256..-192: 241; BLUE x
// 64..128: 242). R x 336..592, y 1152..1408: the rig's frame in its east wall (y 1248..1312: 144 SIDE, 124 THEN), the
// plain frame in its north wall (x 432..496: 105 NOW, 125 THEN).
//   1 held: what is held, the player runs, untouchable, solid or not, let go as it was (points 1, 3, 4, 5)
//   2 only the 15th: AFTER runs; a shot of AFTER's across the leaf is held there, one of the 15th's the other way runs;
//     what the stillness costs (point 2)
//   3 the engine's freezes measured: Level.setFrozen, PowerTimeFreezer, NOTIMEFREEZE, an actor's freezetics (point 1)
//   4 the player's shots: they fly; held SHOT_REACH from him (point 3)
//   5 arranged in the stillness, ten runs: RED and BLUE hung across the held shots' paths, let go (point 6)
//   6 the machine's leaf: taken down, hung again (point 7)
//   7 in his hands: with a door carried he fires, changes weapon, runs (point 8)
//   8 a save in the stillness, loaded (tools/smoke_QUARTER_8.cfg) (point 9)
//   9 the rig and the copies (points 10, 11)
//   10 views (tools/smoke_QUARTER_10.cfg shoots at 70 n) (point 12, the held hall)

class QuarterTest : EventHandler
{
	const OFF = 4096;
	const SY = 8192;
	const AY = -4096;
	const WALKKEY = 0x1900;
	const RUNKEY = 0x3200;
	int tic, cur, tt;
	int checks, fails;
	AjarHandler h;
	AjarThenHandler th;
	AjarStillness still;
	QuarterScene scene;
	AjarDoor clocked, shadow, red, blue;
	Actor imp, demon, soul, caco, fatso, rev, barrel;
	int viewN;
	int damaged;                   // harm done to anything, counted (WorldThingDamaged)
	string harm;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "QUARTER"; }
	bool Seg(int n)
	{
		bool now = tic >= cur && tic < cur + n;
		if (now) tt = tic - cur;
		cur += n;
		return now;
	}
	bool At() { return Seg(1); }
	bool End(int n) { return Seg(n) && tt == n - 1; }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	void Done() { Console.Printf("AJARTEST quarterDone=1 checks=%d failed=%d", checks, fails); }

	// --- the place ---------------------------------------------------------------------------------------------------
	int TimeOf(Actor a) { return th.when.TimeOf(a.pos.xy); }
	string TN(int t) { return t == AjarThen.T_SIDE ? "SIDE" : AjarMapCount.Name(t); }
	AjarFrame F(int id) { return h.FindFrame(id); }
	Line L(int id) { return h.FindLine(id); }
	int Dest(int id) { Line l = L(id); return l && l.getPortalDestination() ? l.getPortalDestination().GetID(0) : 0; }
	string Where(Actor a) { return a ? String.Format("%s (%.2f,%.2f,%.2f) angle %.1f %s", a.GetClassName(), a.pos.x, a.pos.y, a.pos.z, a.angle, TN(TimeOf(a))) : "gone"; }
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	string Doors()
	{
		return String.Format("clocked in %d, its leaf in %d; 141 -> %d, 161 -> %d, 144 -> %d, 124 -> %d; carried %s; said: %s", clocked.frame ? clocked.frame.args[0] : 0,
			shadow.frame ? shadow.frame.args[0] : 0, Dest(141), Dest(161), Dest(144), Dest(124), h.carried ? h.carried.Label() : "nothing", h.said);
	}
	string StillSaid() { return String.Format("held %d, stills %d, lets %d, holds %d, releases %d", still.heldNow, still.stills, still.lets, still.holds, still.releases); }

	// --- the player's controls (as aftertest.zs) ------------------------------------------------------------------
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		Keys();
	}
	int fwd;
	uint btn;
	void Keys(int f = 0, uint b = 0) { fwd = f; btn = b; }
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp || !(fwd || btn)) return;
		pp.player.cmd.forwardmove = fwd;
		pp.player.cmd.buttons = btn;
		if (fwd) pp.HandleMovement();
		if (btn & BT_ATTACK) pp.CheckWeaponFire();     // (as PlayerPawn.TickPSprites does with the tic's own buttons)
	}
	void PressUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.usedown = false;            // (a second press in the same tic counts as a press)
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	// a door hung in frame `frame` by script, whatever he carries (aftertest.zs HangIn)
	void HangIn(Actor mo, AjarDoor d, int frame)
	{
		AjarDoor was = h.carried;
		if (was != d) { d.carried = true; d.Hide(); }
		h.carried = d;
		h.UseFrame(F(frame), mo);
		if (was != d && was && h.carried != was) h.carried = was;
	}
	// whatever hangs in `frame` taken down by script: it is left carried (h.carried)
	AjarDoor TakeDown(Actor mo, int frame)
	{
		h.carried = null;
		h.UseFrame(F(frame), mo);
		return h.carried;
	}
	// the clocked door into the machine and out of it, the stillness told at once (not at the next tic)
	void MachineIn(Actor mo) { HangIn(mo, clocked, 141); still.Update(); }
	void MachineOut(Actor mo) { TakeDown(mo, 141); still.Update(); }
	Actor Shoot(class<Actor> kind, Actor by, double x, double y, double z, double ang)
	{
		let s = Actor.Spawn(kind, (x, y, z));
		if (!s) return null;
		s.angle = ang;
		s.Vel3DFromAngle(s.Speed, ang, 0);
		s.target = by;
		return s;
	}
	Actor Put(class<Actor> kind, double x, double y, double ang, Actor victim = null)
	{
		let a = Actor.Spawn(kind, (x, y, FloorAt((x, y))));
		if (!a) return null;
		a.angle = ang;
		if (victim) { a.target = victim; a.SetState(a.SeeState); }
		return a;
	}
	// everything of Doom's at SIDE gone (monsters, dead or alive, and missiles)
	void ClearSide()
	{
		Array<Actor> gone;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (!a.player && (a.bIsMonster || a.bMissile) && TimeOf(a) == AjarThen.T_SIDE) gone.Push(a);
		for (int i = 0; i < gone.Size(); i++) gone[i].Destroy();
	}
	void FindCast()
	{
		imp = QuarterScene.Tid(QuarterScene.IMP); demon = QuarterScene.Tid(QuarterScene.DEMON); soul = QuarterScene.Tid(QuarterScene.SOUL);
		caco = QuarterScene.Tid(QuarterScene.CACO); fatso = QuarterScene.Tid(QuarterScene.FATSO); rev = QuarterScene.Tid(QuarterScene.REV);
		barrel = QuarterScene.Tid(QuarterScene.BARREL);
	}
	bool AllCastHeld()
	{
		return imp && demon && soul && caco && fatso && rev && barrel && still.IsHeld(imp) && still.IsHeld(demon) && still.IsHeld(soul) && still.IsHeld(caco)
			&& still.IsHeld(fatso) && still.IsHeld(rev) && still.IsHeld(barrel);
	}
	int MissilesHeld() { int n = 0; for (int i = 0; i < scene.missiles.Size(); i++) if (scene.missiles[i] && still.IsHeld(scene.missiles[i])) n++; return n; }

	// --- a snapshot of what is held: everything Tick would change ----------------------------------------------------
	Array<Actor> snapA;
	Array<double> snapX, snapY, snapZ, snapVX, snapVY, snapVZ, snapAng;
	Array<int> snapTics, snapMove;
	Array<State> snapState;
	Array<Actor> snapTarget, snapTracer;
	void Snap()
	{
		snapA.Clear(); snapX.Clear(); snapY.Clear(); snapZ.Clear(); snapVX.Clear(); snapVY.Clear(); snapVZ.Clear(); snapAng.Clear();
		snapTics.Clear(); snapMove.Clear(); snapState.Clear(); snapTarget.Clear(); snapTracer.Clear();
		for (int i = 0; i < still.held.Size(); i++)
		{
			let a = still.held[i];
			if (!a) continue;
			snapA.Push(a); snapX.Push(a.pos.x); snapY.Push(a.pos.y); snapZ.Push(a.pos.z); snapVX.Push(a.vel.x); snapVY.Push(a.vel.y); snapVZ.Push(a.vel.z);
			snapAng.Push(a.angle); snapTics.Push(a.tics); snapMove.Push(a.movecount); snapState.Push(a.curState);
			snapTarget.Push(a.bIsMonster ? still.heldTarget[i] : a.target); snapTracer.Push(a.tracer);
		}
	}
	int SnapIndex(Actor a) { for (int i = 0; i < snapA.Size(); i++) if (snapA[i] == a) return i; return -1; }
	// how many of the snapshot's differ from it now in any way (gone counts); the first such, said
	string diffSaid;
	int SnapDiff()
	{
		int n = 0;
		diffSaid = "";
		for (int i = 0; i < snapA.Size(); i++)
		{
			let a = snapA[i];
			bool same = a && a.pos.x == snapX[i] && a.pos.y == snapY[i] && a.pos.z == snapZ[i] && a.vel.x == snapVX[i] && a.vel.y == snapVY[i] && a.vel.z == snapVZ[i]
				&& a.angle == snapAng[i] && a.tics == snapTics[i] && a.movecount == snapMove[i] && a.curState == snapState[i] && a.tracer == snapTracer[i];
			if (same) continue;
			n++;
			if (diffSaid == "") diffSaid = a ? String.Format("%s was (%.2f,%.2f,%.2f) tics %d, is %s tics %d", a.GetClassName(), snapX[i], snapY[i], snapZ[i], snapTics[i], Where(a), a.tics) : "one gone";
		}
		return n;
	}
	// k tics after the let-go: a shot that flies straight is where its speed takes it, a monster's tics have run down by
	// k or it is in a later state; what turned out otherwise, said
	string resumeSaid;
	bool Resumed(int k)
	{
		resumeSaid = "";
		int n = 0;
		for (int i = 0; i < snapA.Size(); i++)
		{
			let a = snapA[i];
			if (!a) continue;
			bool ok = true;
			if (a.bSeekerMissile && k > 1) continue;      // (a homing shot turns: tracerStillHoming)
			if (a.bMissile || a.bSkullFly)
			{
				Vector3 want = (snapX[i] + k * snapVX[i], snapY[i] + k * snapVY[i], snapZ[i] + k * snapVZ[i]);
				ok = (a.pos - want).Length() < 0.01 || a.curState == a.FindState("Death") || (a.bSkullFly == false && a is "LostSoul");
			}
			else if (snapTics[i] > k) ok = a.curState == snapState[i] && a.tics == snapTics[i] - k;
			else if (snapTics[i] > 0) ok = a.curState != snapState[i] || a.curState == snapState[i].NextState;     // (a one-frame loop, as the cacodemon's walk)
			if (!ok) { n++; if (resumeSaid == "") resumeSaid = String.Format("%s: was (%.2f,%.2f) vel (%.2f,%.2f) tics %d; is %s tics %d", a.GetClassName(), snapX[i], snapY[i], snapVX[i], snapVY[i], snapTics[i], Where(a), a.tics); }
		}
		return n == 0;
	}
	bool TargetsBack(Actor mo)
	{
		for (int i = 0; i < snapA.Size(); i++) if (snapA[i] && snapA[i].bIsMonster && snapA[i].health > 0 && snapA[i].target != snapTarget[i]) return false;
		return true;
	}
	bool FlagsBack()
	{
		return imp.bSolid && imp.bShootable && demon.bSolid && demon.bShootable && caco.bSolid && caco.bShootable && barrel.bSolid && barrel.bShootable
			&& !AjarStillness.InStat(imp, AjarStillness.HELD_STAT) && AjarStillness.InStat(imp, Thinker.STAT_DEFAULT) && AjarStillness.InStat(barrel, Thinker.STAT_DEFAULT);
	}

	override void WorldThingDamaged(WorldEvent e)
	{
		if (!Testing()) return;
		damaged++;
		if (harm == "") harm = String.Format("%s by %s", e.Thing ? e.Thing.GetClassName() : 'none', e.DamageSource ? e.DamageSource.GetClassName() : 'none');
		if (CVar.GetCVar("ajar_autotest").GetInt() == 5) Hit(e);
	}
	int rocketsFired;
	override void WorldThingSpawned(WorldEvent e)
	{
		if (!Testing()) return;
		if (e.Thing && e.Thing is "Rocket" && e.Thing.target && e.Thing.target.player) rocketsFired++;
	}

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		th = AjarThenHandler.Get();
		still = AjarStillness.Get();
		scene = QuarterScene.Get();
		if (!th || !th.ready || !still || !still.ready || !scene) return;
		tic++;
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.IsShadow()) shadow = d;
				else if (d.IsClocked()) clocked = d;
				else if (d.args[1] == 1) red = d;
				else if (d.args[1] == 2) blue = d;
			}
			FindCast();
			if (mode != 1) mo.player.cheats |= CF_GODMODE;
			mo.player.health = mo.health = 1000;
		}
		cur = 2;
		if (mode == 1) Held(mo);
		else if (mode == 2) OnlySide(mo);
		else if (mode == 3) Freezes(mo);
		else if (mode == 4) HisShots(mo);
		else if (mode == 5) Arranged(mo);
		else if (mode == 6) Leaf(mo);
		else if (mode == 7) Hands(mo);
		else if (mode == 8) Saved(mo);
		else if (mode == 9) Rig(mo);
		else if (mode == 10) Views(mo);
		Drive(mo);
	}

	// === MODE=1: held (points 1, 3, 4, 5) ===========================================================================
	int resumeFails;
	Actor rk;
	void Held(Actor mo)
	{
		if (Seg(3)) {}
		if (At())
		{
			Check("hungAtStart", clocked.frame == F(141) && shadow.frame == F(161) && Dest(141) == 161 && Dest(161) == 141, Doors());
			Check("castHeld", AllCastHeld() && MissilesHeld() == 6 && still.heldNow == 13 && still.stills == 1, StillSaid() .. String.Format("; missiles held %d of %d", MissilesHeld(), scene.missiles.Size()));
			let sense = imp.FindInventory("AjarSense");
			Check("heldNotThinking", AjarStillness.InStat(imp, AjarStillness.HELD_STAT) && AjarStillness.InStat(scene.missiles[0], AjarStillness.HELD_STAT) && !AjarStillness.InStat(imp, Thinker.STAT_DEFAULT)
				&& (!sense || AjarStillness.InStat(sense, AjarStillness.HELD_STAT)), String.Format("imp held list %d, default %d; its ball %d; its sense %s %d, inventory list %d", AjarStillness.InStat(imp, AjarStillness.HELD_STAT),
				AjarStillness.InStat(imp, Thinker.STAT_DEFAULT), AjarStillness.InStat(scene.missiles[0], AjarStillness.HELD_STAT), sense ? "yes" : "no", AjarStillness.InStat(sense, AjarStillness.HELD_STAT),
				AjarStillness.InStat(sense, Thinker.STAT_INVENTORY)));
			Info(String.Format("the imp was placed at (256,8544); held at %s", Where(imp)));
			Check("heldUntouchable", !imp.bShootable && !imp.bSolid && !barrel.bShootable && !barrel.bSolid && !demon.target && !caco.target);
			Snap();
			Info(String.Format("held at tic %d: %d things; the imp %s tics %d; the rocket %s vel (%.2f,%.2f)", tic, snapA.Size(), Where(imp), imp.tics, Where(scene.missiles[5]),
				scene.missiles[5].vel.x, scene.missiles[5].vel.y));
			Pose(mo, 0, 500 + AY, 270);
			Keys(WALKKEY);
		}
		if (End(20))
		{
			Check("heRunsAfter", mo.pos.y < 500 + AY - 60 && TimeOf(mo) == AjarThen.T_AFTER, Where(mo));
			Pose(mo, 0, 120 + AY, 270);
			Keys(WALKKEY);
		}
		if (End(40)) { Check("throughTheLeaf", TimeOf(mo) == AjarThen.T_SIDE && mo.pos.y > SY, Where(mo)); Keys(); }
		if (Seg(60)) {}
		if (At())
		{
			Check("heldUnchanged", SnapDiff() == 0 && still.heldNow == 13, String.Format("%d differ: %s", SnapDiff(), diffSaid));
			// point 4: walk through the held imp, shoot it, a shot of his through the demon, a blast at the barrel
			Pose(mo, 256, 280 + SY, 90);
			Keys(WALKKEY);
		}
		if (End(25))
		{
			Check("walkedThroughTheImp", mo.pos.y > imp.pos.y + 40 && SnapDiff() == 0, Where(mo) .. "; " .. Where(imp) .. diffSaid);
			Pose(mo, 256, 200 + SY, 90);
			FTranslatedLineTarget t;
			mo.LineAttack(90, 1024, 0, 100, 'Hitscan', "BulletPuff", 0, t);
			Check("shotImpTakesNothing", !t.linetarget && imp.health == imp.SpawnHealth() && damaged == 0, String.Format("hit %s, the imp's health %d, harm %d %s", t.linetarget ? t.linetarget.GetClassName() : 'nothing', imp.health, damaged, harm));
			Pose(mo, 288, 248 + SY, 270);        // through the hanging rocket
			Keys(WALKKEY);
			rk = Shoot("Rocket", mo, -224, 780 + SY, 32, 90);     // a shot of his at the demon's back
		}
		if (End(18))
		{
			Check("walkedThroughTheRocket", scene.missiles[5] && mo.pos.y < scene.missiles[5].pos.y - 20 && scene.missiles[5] && still.IsHeld(scene.missiles[5]) && mo.health == 1000, Where(mo) .. "; " .. Where(scene.missiles[5]));
			Check("hisShotThroughTheDemon", demon.health == demon.SpawnHealth() && (!rk || rk.pos.y > 960 + SY), String.Format("the demon %d; the rocket %s", demon.health, Where(rk)));
			Keys();
			let b = Shoot("Rocket", mo, -96, 450 + SY, 20, 90);     // a blast beside the barrel
			if (b) b.ExplodeMissile(null, null);
		}
		if (End(10))
		{
			Check("barrelDoesNotGoOff", barrel && barrel.health == barrel.SpawnHealth() && still.IsHeld(barrel) && SnapDiff() == 0, Where(barrel) .. String.Format(" health %d", barrel ? barrel.health : 0));
			Check("noHarmTakenOrGiven", damaged == 0 && mo.health == 1000, String.Format("harm %d %s; his health %d", damaged, harm, mo.health));
			// solid: he bumps into the held imp; overlapping a held demon, can he get out?
			still.SetSolid(true);
			Pose(mo, 256, 250 + SY, 90);
			Keys(WALKKEY);
		}
		if (End(25))
		{
			Check("solidStopsHim", mo.pos.y < 352 + SY - 30 && imp.bSolid, Where(mo));
			inY = demon.pos.y + 10;
			Pose(mo, demon.pos.x, inY, 90);        // inside the demon, north of its middle: walks away north
			Keys(WALKKEY);
		}
		if (End(25))
		{
			Info(String.Format("solid, put inside the held demon 10 north of its middle, walked north (away): %s (moved %.1f)", Where(mo), mo.pos.y - inY));
			solidEscaped = mo.pos.y > inY + 40;
			Pose(mo, demon.pos.x, inY, 270);       // the same, walking south (through its middle)
			Keys(WALKKEY);
		}
		if (End(25))
		{
			Info(String.Format("solid, put inside the held demon 10 north of its middle, walked south (into it): %s (moved %.1f)", Where(mo), inY - mo.pos.y));
			Check("solidDoesNotTrap", solidEscaped, "inside a held solid monster he walks out of it, away from its middle");
			still.SetSolid(false);
			Check("passableAgain", !imp.bSolid && !demon.bSolid);
			Keys();
			Pose(mo, 240, 960 + SY, 270);          // out of every held shot's way
		}
		if (Seg(5)) {}
		if (At())
		{
			// point 5: let go
			Check("stillHeldBeforeTheLetGo", SnapDiff() == 0, diffSaid);
			Info(String.Format("held for %d tics", level.maptime - still.stillSince));
			MachineOut(mo);
			Check("takenDown", h.carried == clocked && !clocked.frame && !shadow.frame && !Dest(141) && !Dest(161), Doors());
			Check("letGo", still.heldNow == 0 && still.lets == 1 && FlagsBack() && TargetsBack(mo) && demon.target == mo && SnapDiff() == 0, StillSaid() .. "; " .. diffSaid);
		}
		for (int k = 1; k <= 3; k++) if (At()) { if (!Resumed(k)) resumeFails++; Info(String.Format("let go + %d: %s", k, resumeSaid == "" ? "as it was" : resumeSaid)); }
		if (At()) Check("resumedExactly", resumeFails == 0, "every shot where its speed takes it, every monster's tics running on from where they stood");
		if (End(8))
		{
			let tr = scene.missiles[4];
			int i = SnapIndex(tr);
			Check("tracerStillHoming", tr && tr.tracer == mo && i >= 0 && abs(tr.angle - snapAng[i]) > 1, String.Format("%s, tracer %s, angle was %.1f", Where(tr), tr && tr.tracer ? tr.tracer.GetClassName() : 'none', i >= 0 ? snapAng[i] : 0.));
		}
		if (At()) Done();
	}
	bool solidEscaped;
	double inY;

	// === MODE=2: only the 15th (point 2) ============================================================================
	Actor afterImp, ball, back;
	Vector3 ballAt;
	Vector2 impWas;
	void OnlySide(Actor mo)
	{
		if (Seg(3)) {}
		if (At())
		{
			Snap();
			Pose(mo, 0, 300 + AY, 270);
			afterImp = Put("DoomImp", 200, 700 + AY, 270, mo);
			impWas = afterImp.pos.xy;
		}
		if (End(35))
		{
			Check("afterRuns", afterImp && (afterImp.pos.xy - impWas).Length() > 16 && !still.IsHeld(afterImp), Where(afterImp));
			Check("sideHeldMeanwhile", SnapDiff() == 0 && still.heldNow == 13, diffSaid);
			ball = Shoot("DoomImpBall", afterImp, 0, 120 + AY, 40, 270);
		}
		if (End(22))
		{
			Check("afterShotHeldAcross", ball && TimeOf(ball) == AjarThen.T_SIDE && still.IsHeld(ball) && ball.vel.y > 0, Where(ball));
			if (ball) ballAt = ball.pos;
		}
		if (End(35))
		{
			Check("heldOnceAcross", ball && ball.pos == ballAt && still.IsHeld(ball), Where(ball));
			Pose(mo, 0, 200 + SY, 270);
			back = Shoot("Rocket", mo, 0, 100 + SY, 32, 270);
		}
		if (End(8)) { Check("hisShotAcrossToAfter", back && TimeOf(back) == AjarThen.T_AFTER && !still.IsHeld(back), Where(back)); if (back) ballAt = back.pos; }
		if (End(2)) Check("runsAfter", back && back.pos != ballAt && !still.IsHeld(back), Where(back));
		if (At())
		{
			// what it costs: Update, 500 times over (nothing new to take: the scan of the thinkers and the times)
			int t0 = MSTime();
			for (int i = 0; i < 500; i++) still.Update();
			int ms = MSTime() - t0;
			int n = 0;
			let it = ThinkerIterator.Create("Actor", Thinker.STAT_DEFAULT);
			while (it.Next()) n++;
			Info(String.Format("the stillness's scan: %d ms for 500 (%.3f ms a tic) over %d thinking actors, %d held", ms, ms / 500., n, still.heldNow));
			Check("costIsSmall", ms < 500, String.Format("%d ms", ms));
		}
		if (At()) Done();
	}

	// === MODE=3: the engine's freezes, measured (point 1) ===========================================================
	Actor pImp, pRk, pFree;
	Vector3 pImpAt, pRkAt, pFreeAt, pMoAt;
	int pMaptime, pTime;
	double pFloor;
	void ProbeStart(Actor mo)
	{
		Pose(mo, 0, 300 + AY, 90);
		Keys(WALKKEY);
		pImpAt = pImp.pos; pRkAt = pRk.pos; pFreeAt = pFree.pos; pMoAt = mo.pos;
		pMaptime = level.maptime; pTime = level.time; pFloor = FloorAt((256, 1100 + AY));
	}
	string Probe(Actor mo, string what)
	{
		string s = String.Format("%s: AFTER's imp moved %.1f, SIDE's rocket %.1f, a NOTIMEFREEZE rocket %.1f, the player %.1f; maptime +%d, time +%d; C AFTER's floor +%.1f; isFrozen %d",
			what, (pImp.pos - pImpAt).Length(), (pRk.pos - pRkAt).Length(), (pFree.pos - pFreeAt).Length(), (mo.pos - pMoAt).Length(), level.maptime - pMaptime, level.time - pTime,
			FloorAt((256, 1100 + AY)) - pFloor, level.isFrozen());
		Info(s);
		Keys();
		return s;
	}
	void PutProbes(Actor mo)
	{
		if (pImp) pImp.Destroy();
		if (pRk) pRk.Destroy();
		if (pFree) pFree.Destroy();
		pImp = Put("DoomImp", 200, 700 + AY, 270, mo);
		pRk = Shoot("Rocket", null, -300, 300 + SY, 32, 90);
		pFree = Shoot("Rocket", null, 300, 300 + SY, 32, 90);
		pFree.bNoTimeFreeze = true;
		mo.A_CallSpecial(23, 900, 4, 64);      // Floor_RaiseByValue, C AFTER (tag 900), half a unit a tic
	}
	void Freezes(Actor mo)
	{
		if (At())
		{
			still.off = true;
			still.Update();
			ClearSide();
			mo.player.cheats |= CF_NOTARGET;
			Check("stillnessOff", still.heldNow == 0 && still.lets == 1, StillSaid());
		}
		// Level.setFrozen
		if (At()) { PutProbes(mo); level.setFrozen(true); ProbeStart(mo); }
		if (End(20))
		{
			Probe(mo, "Level.setFrozen(true)");
			bool whole = (pImp.pos - pImpAt).Length() < 0.01 && (pRk.pos - pRkAt).Length() < 0.01;
			Check("setFrozenIsTheWholeLevel", whole && (pFree.pos - pFreeAt).Length() > 100, "AFTER's imp and SIDE's rocket both stopped; NOTIMEFREEZE runs");
			Check("setFrozenHoldsThePlayerToo", (mo.pos - pMoAt).Length() < 0.01);
			Check("setFrozenMoversRun", FloorAt((256, 1100 + AY)) - pFloor > 5 && level.maptime - pMaptime == 20);
			// Ajar's doors in a freeze: RED hung in AFTER's frame, taken down
			HangIn(mo, red, 162);
			bool hung = red.frame == F(162) && Dest(162) != 0;
			TakeDown(mo, 162);
			h.carried = null;
			Check("doorsWorkFrozen", hung && !red.frame && !Dest(162), Doors());
			level.setFrozen(false);
		}
		// PowerTimeFreezer
		if (At()) { PutProbes(mo); mo.GiveInventory("PowerTimeFreezer", 1); ProbeStart(mo); }
		if (End(20))
		{
			Probe(mo, "PowerTimeFreezer");
			// (the powerup's freeze takes hold a tic after it is given: the rocket's one step of 20)
			Check("timeFreezerIsTheWholeLevel", (pImp.pos - pImpAt).Length() < 0.01 && (pRk.pos - pRkAt).Length() <= 20.01 && (mo.pos - pMoAt).Length() > 30);
			mo.TakeInventory("PowerTimeFreezer", 1);
			level.setFrozen(false);
		}
		// an actor's own freezetics
		if (At())
		{
			PutProbes(mo);
			pImp.freezetics = 40;
			pRk.freezetics = 40;
			ProbeStart(mo);
		}
		if (End(20))
		{
			Probe(mo, "freezetics 40 on the imp and SIDE's rocket");
			Check("freezeticsIsByActor", (pImp.pos - pImpAt).Length() < 0.01 && (pRk.pos - pRkAt).Length() < 0.01 && (pFree.pos - pFreeAt).Length() > 100,
				String.Format("the imp's freezetics now %d", pImp.freezetics));
			int was = pImp.health;
			Pose(mo, 200, 500 + AY, 90);
			FTranslatedLineTarget t;
			mo.LineAttack(90, 1024, 0, 10, 'Hitscan', "BulletPuff", 0, t);
			Info(String.Format("freezetics: shot, the imp took %d (hit %s)", was - pImp.health, t.linetarget ? t.linetarget.GetClassName() : 'nothing'));
			Check("freezeticsStillTakesHarm", pImp.health < was);
			pImpAt = pImp.pos;
		}
		if (End(40)) Info(String.Format("freezetics ran out: the imp moved %.1f since, freezetics %d", (pImp.pos - pImpAt).Length(), pImp.freezetics));
		if (At()) Done();
	}

	// === MODE=4: the player's shots (point 3) =======================================================================
	Actor sA, sB, sC;
	Vector3 sBFrom, sBAt, sCAt;
	void HisShots(Actor mo)
	{
		if (Seg(3)) {}
		if (At()) { Pose(mo, 0, 300 + SY, 90); sA = Shoot("Rocket", mo, 0, 340 + SY, 32, 90); }
		if (End(10))
		{
			Check("hisShotsFly", sA && sA.pos.y > 340 + SY + 150 && !still.IsHeld(sA), Where(sA));
			still.shotsHeld = true;
			sB = Shoot("Rocket", mo, 40, 340 + SY, 32, 90);
			sBFrom = sB.pos;
		}
		if (End(12))
		{
			double d = sB ? (sB.pos - sBFrom).Length() : -1;
			Check("hisShotHeldNearHim", sB && still.IsHeld(sB) && d >= AjarStillness.SHOT_REACH && d < AjarStillness.SHOT_REACH + 21, String.Format("%s, %.1f from where it was fired", Where(sB), d));
			if (sB) sBAt = sB.pos;
		}
		if (End(20)) Check("hisShotStaysHeld", sB && sB.pos == sBAt && still.IsHeld(sB), Where(sB));
		if (At()) { Pose(mo, 0, 100 + SY, 270); sC = Shoot("Rocket", mo, 0, 60 + SY, 32, 270); }
		if (End(6)) { Check("hisShotAcrossFirstRuns", sC && TimeOf(sC) == AjarThen.T_AFTER && !still.IsHeld(sC), Where(sC)); if (sC) sCAt = sC.pos; }
		if (End(2)) Check("andRunsOn", sC && sC.pos != sCAt, Where(sC));
		if (At()) { MachineOut(mo); Check("letGo", !still.IsHeld(sB) && still.heldNow == 0); }
		if (End(4)) Check("hisHeldShotFliesOn", sB && (sB.pos - sBAt).Length() > 60, Where(sB));
		if (At()) { still.shotsHeld = false; Done(); }
	}

	// === MODE=5: arranged in the stillness, ten runs (point 6) ======================================================
	const RUNS = 10;
	const RUN_TICS = 110;
	int run;
	bool ballHitCaco, cacoTurned, fatHitDemon, demonTurned;
	int nBall, nCaco, nFat, nDemon;
	void Hit(WorldEvent e)
	{
		if (e.Thing == caco && e.DamageSource == imp) ballHitCaco = true;
		if (e.Thing == demon && e.DamageSource == fatso) fatHitDemon = true;
	}
	void Arranged(Actor mo)
	{
		if (Seg(3)) {}
		for (int r = 0; r < RUNS; r++)
		{
			if (At())
			{
				run = r;
				if (r > 0)
				{
					if (red.frame) TakeDown(mo, 142);
					if (blue.frame) TakeDown(mo, 143);
					h.carried = null;
					ClearSide();
					scene.Restage(mo);
					FindCast();
					MachineIn(mo);
				}
				HangIn(mo, red, 142);
				HangIn(mo, blue, 143);
				h.carried = null;
				Pose(mo, 464, 1340 + SY, 180);      // in the rig's room: the cast, let go, goes north-east after him, into the shots
				mo.player.cheats |= CF_NOTARGET;
				if (r == 0) Info("the minute held; RED hung in 142 across the mancubus's row, BLUE in 143 across the imp's ball: " .. Doors() .. String.Format("; 142 -> %d, 143 -> %d", Dest(142), Dest(143)));
				Check(String.Format("run%dArranged", r), AllCastHeld() && red.frame == F(142) && blue.frame == F(143) && Dest(142) == 241 && Dest(143) == 242 && SnapDiffNone(),
					StillSaid() .. String.Format("; 142 -> %d, 143 -> %d", Dest(142), Dest(143)));
				ballHitCaco = cacoTurned = fatHitDemon = demonTurned = false;
			}
			if (Seg(30)) {}
			if (At()) { MachineOut(mo); h.carried = null; }
			if (Seg(RUN_TICS))
			{
				if (caco && imp && caco.target == imp) cacoTurned = true;
				if (demon && fatso && demon.target == fatso) demonTurned = true;
				if (r == 0 && tt % 10 == 0) Info(String.Format("+%d: ball %s; fat shot %s; cacodemon %s; demon %s", tt, Where(scene.missiles[0]), Where(scene.missiles[1]), Where(caco), Where(demon)));
			}
			if (At())
			{
				if (ballHitCaco) nBall++;
				if (cacoTurned) nCaco++;
				if (fatHitDemon) nFat++;
				if (demonTurned) nDemon++;
				Info(String.Format("run %d: the ball hit the cacodemon %d, it turned on the imp %d; a fat shot hit the demon %d, it turned on the mancubus %d", r, ballHitCaco, cacoTurned, fatHitDemon, demonTurned));
			}
		}
		if (At())
		{
			Info(String.Format("in %d runs: the imp's ball out of BLUE's far side into the cacodemon's back %d, the cacodemon turned on the imp %d; the mancubus's shot out of RED's far side into the demon's back %d, the demon turned on the mancubus %d",
				RUNS, nBall, nCaco, nFat, nDemon));
			Check("missilesComeOutOfTheFarSides", nBall == RUNS && nFat == RUNS);
			Check("andTheyInfight", nCaco > 0 && nDemon > 0, String.Format("cacodemon %d, demon %d of %d", nCaco, nDemon, RUNS));
			Done();
		}
	}
	bool SnapDiffNone() { Snap(); return snapA.Size() == 13; }

	// === MODE=6: the machine's leaf (point 7) =======================================================================
	Actor stuck;
	Vector2 impHeldAt;
	void Leaf(Actor mo)
	{
		if (Seg(3)) {}
		if (At())
		{
			// one standing across the far end's line AFTER (the leaf's recess): set clear of it when the door comes down
			stuck = Actor.Spawn("ZombieMan", (0, -10 + AY, FloorAt((0, 8 + AY))));
			if (stuck) { stuck.bAmbush = true; stuck.angle = 270; }
			Pose(mo, 0, 64 + AY, 270);
			h.said = "";
			PressUse(mo);
			Check("afterLeafStays", clocked.frame == F(141) && shadow.frame == F(161) && h.carried == null && still.heldNow == 13 && h.said == AjarHandler.MACHINE_HOLDS_SIDE, Doors());
			Pose(mo, 0, 40 + SY, 270);
			h.said = "";
			PressUse(mo);
			still.Update();
			Check("takenDownOnTheFifteenth", h.carried == clocked && !clocked.frame && !shadow.frame && shadow.bInvisible && !Dest(141) && !Dest(161), Doors());
			Check("bothLeavesGone", !F(141).door && !F(161).door);
			Check("letGo", still.heldNow == 0 && still.lets == 1 && h.said == AjarStillness.MACHINE_DOWN, StillSaid() .. "; said: " .. h.said);
			double portalY = L(161) ? L(161).v1.p.y : 0;
			Check("nothingCutInTwo", stuck && stuck.pos.y - stuck.radius >= portalY - 0.01, Where(stuck) .. String.Format(" (it stood at %.0f, across 161's portal line at %.0f)", AY - 10., portalY));
		}
		if (Seg(35)) {}
		if (At())
		{
			impHeldAt = imp.pos.xy;
			Check("theMinuteRan", (imp.pos.xy - (256, 352 + SY)).Length() > 1 || imp.curState != imp.SpawnState, Where(imp));
			// a colour door in the machine: refused
			h.said = "";
			HangIn(mo, red, 141);              // (he carries the clocked door: it is his again after)
			Check("machineTakesTheClockedOnly", !F(141).door && red.frame == null && h.carried == clocked, Doors());
			// the clocked door again
			PressUse(mo);
			still.Update();
			Check("hungAgain", clocked.frame == F(141) && shadow.frame == F(161) && Dest(141) == 161, Doors());
			Check("heldAgainWhereTheyStand", still.stills == 2 && still.IsHeld(imp) && still.heldNow > 0, StillSaid() .. "; " .. Where(imp));
			Snap();
		}
		if (End(30)) Check("heldAgainUnchanged", SnapDiff() == 0 && (imp.pos.xy - impHeldAt).Length() < 0.01, diffSaid);
		if (At()) Done();
	}

	// === MODE=7: in his hands (point 8) =============================================================================
	double walked, ran;
	int firedBefore;
	void Hands(Actor mo)
	{
		if (At())
		{
			Pose(mo, 0, 400 + AY, 90);
			mo.GiveInventory("RocketLauncher", 1);
			mo.GiveInventory("RocketAmmo", 20);
			mo.A_SelectWeapon("RocketLauncher");
			red.carried = true;
			red.Hide();
			h.carried = red;
		}
		if (End(40))
		{
			Check("rocketLauncherUp", mo.player.ReadyWeapon is "RocketLauncher" && h.carried == red, mo.player.ReadyWeapon ? mo.player.ReadyWeapon.GetClassName() : 'none');
			firedBefore = rocketsFired;
			Keys(0, BT_ATTACK);
		}
		if (End(30))
		{
			Keys();
			Check("firesWithADoorInHand", rocketsFired > firedBefore && h.carried == red, String.Format("%d rockets", rocketsFired - firedBefore));
			mo.GiveInventory("Shotgun", 1);
			mo.A_SelectWeapon("Shotgun");
		}
		if (End(50)) Check("changesWeaponWithADoorInHand", mo.player.ReadyWeapon is "Shotgun" && h.carried == red, mo.player.ReadyWeapon ? mo.player.ReadyWeapon.GetClassName() : 'none');
		if (At()) { Pose(mo, -200, 120 + AY, 90); Keys(WALKKEY); }
		if (End(12)) { walked = mo.pos.y - 120 - AY; Pose(mo, 200, 120 + AY, 90); Keys(RUNKEY); }
		if (End(12))
		{
			ran = mo.pos.y - 120 - AY;
			Keys();
			Check("runsWithADoorInHand", ran > walked * 1.5 && h.carried == red, String.Format("walked %.1f, ran %.1f in 12 tics", walked, ran));
		}
		if (At()) Done();
	}

	// === MODE=8: a save in the stillness, loaded (tools/smoke_QUARTER_8.cfg: saves at about SAVE, loads 20 later) ===
	const SAVE = 200;
	transient bool live8;
	bool afterLoad8;
	int loaded8At;
	void Saved(Actor mo)
	{
		bool loaded = !live8 && tic > 1;
		live8 = true;
		if (tic == 100) { Snap(); Pose(mo, 0, 700 + SY, 270); Info(String.Format("snapshot of %d held at %d", snapA.Size(), tic)); }
		if (tic == SAVE - 10) Info("to be saved: " .. StillSaid() .. "; " .. Doors());
		if (tic == SAVE + 10 && !afterLoad8)
		{
			MachineOut(mo);
			h.carried = null;
			Check("letGoBeforeTheLoad", still.heldNow == 0, StillSaid());
		}
		if (loaded) { afterLoad8 = true; loaded8At = tic; Info(String.Format("loaded at %d", tic)); }
		if (!afterLoad8) return;
		if (tic == loaded8At + 1)
		{
			Check("loadedHungAndHeld", clocked.frame == F(141) && shadow.frame == F(161) && Dest(141) == 161 && still.heldNow == 13 && AllCastHeld(), StillSaid() .. "; " .. Doors());
			Check("loadedNotThinking", AjarStillness.InStat(imp, AjarStillness.HELD_STAT) && !imp.bShootable && !imp.bSolid && !imp.target);
			Check("loadedAsItWas", SnapDiff() == 0, diffSaid);
		}
		if (tic == loaded8At + 36) Check("loadedStillHeld", SnapDiff() == 0, diffSaid);
		if (tic == loaded8At + 37)
		{
			MachineOut(mo);
			Check("loadedLetGo", still.heldNow == 0 && FlagsBack() && TargetsBack(mo) && demon.target == mo, StillSaid());
		}
		if (tic == loaded8At + 38) Check("loadedResumedExactly", Resumed(1), resumeSaid);
		if (tic == loaded8At + 39) Done();
	}

	// === MODE=9: the rig and the copies (points 10, 11) =============================================================
	Actor follower, zA, zB;
	int zAWas, zBWas;
	void Trace(Actor mo, double ang, out int portals, out int ends)
	{
		FLineTraceData d;
		mo.LineTrace(ang, 600, 0, TRF_THRUACTORS, 40, 0, 0, d);
		portals = d.NumPortals;
		ends = th.when.TimeOf(d.HitLocation.xy);
	}
	void Rig(Actor mo)
	{
		if (At())
		{
			MachineOut(mo);
			h.carried = null;
			ClearSide();
			mo.player.cheats |= CF_NOTARGET;
			Check("copies", th.when.TimeOf((464, 1280)) == AjarThen.T_NOW && th.when.TimeOf((464, 1280 + OFF)) == AjarThen.T_THEN && th.when.TimeOf((464, 1280 + SY)) == AjarThen.T_SIDE
				&& th.when.TimeOf((0, 500 + SY)) == AjarThen.T_SIDE && th.when.TimeOf((0, 500 + OFF)) == AjarThen.T_THEN && th.when.TimeOf((0, 500 + AY)) == AjarThen.T_AFTER
				&& th.when.HasSide() && th.when.HasAfter() && th.when.Has(AjarThen.T_SIDE) && !th.when.Has(AjarThen.T_BEFORE),
				String.Format("R NOW %s, R +4096 %s, R +8192 %s, the hall +8192 %s, +4096 %s, -4096 %s; side %d, after %d, before %d", TN(th.when.TimeOf((464, 1280))), TN(th.when.TimeOf((464, 1280 + OFF))),
				TN(th.when.TimeOf((464, 1280 + SY))), TN(th.when.TimeOf((0, 500 + SY))), TN(th.when.TimeOf((0, 500 + OFF))), TN(th.when.TimeOf((0, 500 + AY))), th.when.HasSide(), th.when.HasAfter(),
				th.when.Has(AjarThen.T_BEFORE)));
			Check("rigFrames", F(144) && F(124) && !F(104) && h.RigFrame(F(144)) && h.RigBare(F(124)) && !h.RigFrame(F(124)) && F(105) && F(125) && !F(145),
				String.Format("144 %d, 124 %d", F(144) ? F(144).args[4] : -1, F(124) ? F(124).args[4] : -1));
			// point 11: the plain frame: NOW and THEN, as ever
			HangIn(mo, clocked, 105);
		}
		if (At()) { Check("plainNowLeafThen", clocked.frame == F(105) && shadow.frame == F(125) && Dest(105) == 125, Doors()); TakeDown(mo, 105); h.carried = null; HangIn(mo, clocked, 125); }
		if (At()) { Check("plainThenLeafNow", clocked.frame == F(125) && shadow.frame == F(105) && Dest(125) == 105, Doors()); TakeDown(mo, 125); }
		// the bare rig on the 13th refuses, whatever door
		if (At())
		{
			Pose(mo, 540, 1280 + OFF, 0);
			h.said = "";
			h.carried = clocked;
			PressUse(mo);
			Check("bareRigRefusesTheClocked", !F(124).door && h.carried == clocked && h.said == AjarHandler.RIG_BARE_WORDS, Doors());
			h.said = "";
			red.carried = true; red.Hide();
			h.carried = red;
			PressUse(mo);
			Check("bareRigRefusesRed", !F(124).door && h.carried == red && h.said == AjarHandler.RIG_BARE_WORDS, Doors());
			h.carried = clocked;
			// the rig on the 15th: hung
			Pose(mo, 540, 1280 + SY, 0);
			h.said = "";
			PressUse(mo);
			Check("rigHung", clocked.frame == F(144) && shadow.frame == F(124) && Dest(144) == 124 && Dest(124) == 144 && !h.carried && !shadow.bInvisible, Doors());
		}
		if (At()) Check("rigWords", h.said == AjarStillness.RIG_HUNG && still.heldNow == 0, h.said);
		// seen both ways
		if (At())
		{
			int p, e;
			Pose(mo, 480, 1280 + SY, 0);
			Trace(mo, 0, p, e);
			Check("seenFifteenthToThirteenth", p == 1 && e == AjarThen.T_THEN, String.Format("%d portals, ends %s", p, TN(e)));
			Pose(mo, 480, 1280 + OFF, 0);
			Trace(mo, 0, p, e);
			Check("seenThirteenthToFifteenth", p == 1 && e == AjarThen.T_SIDE, String.Format("%d portals, ends %s", p, TN(e)));
			// shot both ways
			zA = Put("ZombieMan", 400, 1280 + OFF, 0);
			zB = Put("ZombieMan", 400, 1280 + SY, 0);
			zA.bAmbush = zB.bAmbush = true;
			zAWas = zA.health; zBWas = zB.health;
		}
		if (At())
		{
			FTranslatedLineTarget t;
			Pose(mo, 520, 1280 + SY, 0);
			mo.LineAttack(0, 1024, 0, 5, 'Hitscan', "BulletPuff", 0, t);
			Check("shotFifteenthToThirteenth", zA.health < zAWas, String.Format("hit %s", t.linetarget ? Where(t.linetarget) : "nothing"));
			Pose(mo, 520, 1280 + OFF, 0);
			mo.LineAttack(0, 1024, 0, 5, 'Hitscan', "BulletPuff", 0, t);
			Check("shotThirteenthToFifteenth", zB.health < zBWas, String.Format("hit %s", t.linetarget ? Where(t.linetarget) : "nothing"));
			zA.Destroy(); zB.Destroy();
			// walked both ways
			Pose(mo, 540, 1280 + SY, 0);
			Keys(WALKKEY);
		}
		if (End(20)) { Check("walkedFifteenthToThirteenth", TimeOf(mo) == AjarThen.T_THEN && mo.pos.x < 592, Where(mo)); Pose(mo, 540, 1280 + OFF, 0); Keys(WALKKEY); }
		if (End(20))
		{
			Check("walkedThirteenthToFifteenth", TimeOf(mo) == AjarThen.T_SIDE && mo.pos.x < 592, Where(mo));
			// a monster follows: an imp on the 15th after him, he goes through to the 13th and on to the room's far corner
			mo.player.cheats &= ~CF_NOTARGET;
			follower = Put("DoomImp", 400, 1360 + SY, 0, mo);     // (1200 until rig 2 stood there: the same place across the room)
			Pose(mo, 556, 1280 + SY, 0);
			Keys(WALKKEY);
		}
		if (End(8)) { Keys(); Pose(mo, 380, 1380 + OFF, 0); Info("he is on the 13th: " .. Where(mo)); }
		if (Seg(250)) { if (follower && TimeOf(follower) == AjarThen.T_THEN && !followedAt) followedAt = tt; }
		if (At())
		{
			Check("aMonsterFollows", follower && TimeOf(follower) == AjarThen.T_THEN, Where(follower) .. String.Format(", across after %d tics", followedAt));
			if (follower) follower.Destroy();
			mo.player.cheats |= CF_NOTARGET;
			// taken down from the 13th's side
			Pose(mo, 540, 1280 + OFF, 0);
			h.carried = null;
			h.said = "";
			PressUse(mo);
			Check("takenDownOnTheThirteenth", h.carried == clocked && !clocked.frame && !shadow.frame && !Dest(144) && !Dest(124) && shadow.bInvisible, Doors());
		}
		if (At()) Check("rigDownWords", h.said == AjarStillness.RIG_DOWN, h.said);
		if (At()) Done();
	}
	int followedAt;

	// === MODE=10: views (tools/smoke_QUARTER_10.cfg shoots at 70 n) =================================================
	void View(Actor mo, string what, double x, double y, double ang, double pitch = 0)
	{
		Pose(mo, x, y, ang, pitch);
		Info(String.Format("view %d: %s", viewN++, what));
	}
	void Views(Actor mo)
	{
		if (Seg(15)) {}
		if (At())
		{
			mo.bInvisible = true;
			mo.player.cheats |= CF_NOTARGET;
			Info(String.Format("the cast: %s; %s; %s; %s; %s; %s; %s; %s", StillSaid(), Where(imp), Where(demon), Where(soul), Where(caco), Where(fatso), Where(rev), Where(barrel)));
			if (imp) Info(String.Format("the imp: invisible %d, alpha %.2f, renderstyle %d, sprite %s, frame %d, state tics %d", imp.bInvisible, imp.alpha, imp.GetRenderStyle(), imp.sprite ? "set" : "none", imp.frame, imp.tics));
			View(mo, "the held hall on the 15th from the machine's mouth, north: the cast in mid-move, the shots in the air", 0, 40 + SY, 90, -4);
		}
		if (Seg(69)) {}
		if (At()) View(mo, "the held hall from its north-east corner, south-west: the machine, its leaf, RED and BLUE leaning, the revenant's missile and the rocket", 360, 1000 + SY, 225);
		if (Seg(69)) {}
		if (At()) View(mo, "AFTER, through the machine's leaf: the held hall beyond", 0, 260 + AY, 270);
		if (Seg(69)) {}
		if (At()) View(mo, "the held hall, east from BLUE's wall: the imp's ball, the mancubus's row on its way to RED's frame", -360, 480 + SY, 20);
		if (Seg(69)) {}
		if (At()) { HangIn(mo, red, 142); HangIn(mo, blue, 143); h.carried = null; View(mo, "RED hung across the mancubus's row (east), its shots on their way in", -150, 560 + SY, 15); }
		if (Seg(69)) {}
		if (At()) View(mo, "BLUE hung across the imp's ball (west); the cacodemon and demon by the far sides", 200, 300 + SY, 160);
		if (Seg(69)) {}
		if (At())
		{
			MachineOut(mo);
			h.carried = null;
			ClearSide();
			HangIn(mo, clocked, 144);
			h.carried = null;
			View(mo, "the rig from the door of its room on the 15th, the clocked door hung: the 13th through it", 344, 1280 + SY, 0);
		}
		if (Seg(69)) {}
		if (At()) View(mo, "the rig from the door of its room on the 13th, its leaf: the 15th through it", 344, 1280 + OFF, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the rig's plate, close, on the 15th", 520, 1280 + SY, 0, -18);
		if (Seg(69)) {}
		if (At()) View(mo, "the trays and the housing on the 15th", 500, 1200 + SY, 0);
		if (Seg(69)) {}
		if (At()) { TakeDown(mo, 144); h.carried = null; View(mo, "the 13th's east wall, the rig bare (no door anywhere): trays, open housing, calendar", 380, 1280 + OFF, 0); }
		if (Seg(69)) {}
		if (At()) View(mo, "the 15th's east wall, the rig empty: trays, housing, calendar", 380, 1280 + SY, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "NOW: the rig's room alone, its plain frame", 464, 1200, 90);
		if (Seg(69)) {}
		if (At()) Done();
	}
}
