// "The other one in the town" (surprise 1; task other-one, 2026-12-20; PLAN.md, "The other one in the town"): one
// moment at the iron gate of the store's arcade, seen from its two sides.
//   OtherOne30  MAP30 NOW (tools/other30.py): behind the gate's bars in the High Street's west front, MAP08's arcade by a
//               view-only portal onto a copy off the plan; before the store's door (MAP08's start) a marine with empty
//               hands, looking about. Once the archway's company is dead and he has looked at him through the gate for a
//               second, the marine turns to him, they look at each other two seconds, and he walks to the store's door,
//               which opens; he goes in, it shuts, he is gone.
//   OtherOne08  MAP08 at its start (tools/map_hinges8.py): shots in the street beyond the arcade's gate, then a marine
//               at the gate looking in; he goes when he has been looked at, or when he comes near, or when he has gone
//               in at the store's door.
// The figure is loop.zs's LoopFigure (the player's own sprites in his colours, not solid, not shot, never a target). It
// carries nothing (Vadim, 2026-12-20: "1. Nothing").

class OtherOneFigure : LoopFigure
{
}

// What both share: the figure's steps (as map29.zs's Map29Marine's) and the look at a point.
class OtherOneScene : EventHandler
{
	const WALK_SPEED = 4.0;                // a tic (loop.zs's figure's)
	const LOOK_ANGLE = 14.0;               // within this of his view's middle he is looked at (crew.zs's test, closer)
	const LOOK_PITCH = 22.0;

	OtherOneFigure fig;
	int stepT, moving;

	OtherOneFigure SpawnFig(Vector2 p, double ang)
	{
		let f = OtherOneFigure(Actor.Spawn("OtherOneFigure", (p, level.PointInSector(p).floorplane.ZAtPoint(p))));
		if (f)
		{
			f.angle = ang;
			let mo = players[consoleplayer].mo;
			if (mo) f.translation = mo.translation;
		}
		return f;
	}
	// a step of his walk to p (no collisions: his way is clear and his own); true there
	bool WalkTo(Vector2 p, double speed = WALK_SPEED)
	{
		Vector2 d = p - fig.pos.xy;
		moving = 2;
		if (d.Length() <= speed) { Place(p); return true; }
		fig.angle = VectorAngle(d.x, d.y);
		Place(fig.pos.xy + d.Unit() * speed);
		return false;
	}
	void Place(Vector2 p) { fig.SetOrigin((p, level.PointInSector(p).floorplane.ZAtPoint(p)), true); }
	bool TurnTo(double a, double speed)
	{
		double d = Actor.DeltaAngle(fig.angle, a);
		fig.angle += clamp(d, -speed, speed);
		return abs(d) <= speed;
	}
	void Animate()
	{
		if (!fig) return;
		fig.frame = moving > 0 ? (level.maptime / 5) % 4 : 0;
		if (moving > 0) moving--;
	}
	// mo looks at the point p (z at its height h over p's floor): within LOOK_ANGLE and LOOK_PITCH of his view's middle
	static bool LooksAt(Actor mo, Vector3 p)
	{
		Vector3 d = p - (mo.pos.xy, mo.player ? mo.player.viewz : mo.pos.z + 41);
		double a = VectorAngle(d.x, d.y);
		double pitch = -VectorAngle(d.xy.Length(), d.z);
		return abs(Actor.DeltaAngle(mo.angle, a)) <= LOOK_ANGLE && abs(Actor.DeltaAngle(mo.pitch, pitch)) <= LOOK_PITCH;
	}
	void Gone()
	{
		if (fig) fig.Destroy();
		fig = null;
	}
}

class OtherOne30 : OtherOneScene
{
	// tools/other30.py: the copy is MAP08 + COPY_D; the portal's line A (MAP30, x 2008) shows line B (the copy, MAP08's
	// x 704): a point of the copy is seen in the town at the copy's point less SEEN_D
	const COPY_DX = 11264;
	const COPY_DY = 3136;
	const SEEN_DX = 11264 + 704 - 2008;    // copy - town, along x
	const SEEN_DY = 3136 + 816;            // ... along y
	const DOOR_TAG = 3450;                 // the copy's front door's leaf
	const START_X = 0;                     // MAP08's start, where he stands (MAP08's coordinates)
	const START_Y = -640;
	const BEFORE_DOOR_Y = -500;            // ... where the door opens before him
	const INSIDE_Y = -372;                 // ... in the lobby's stub, out of the door's way
	const BARS_X = 2016;                   // the gate: its bars, the portal line, its opening (the town, NOW)
	const PORTAL_X = 2008;
	const GATE_Y1 = -1456;
	const GATE_Y2 = -1328;
	const LOOK_TICS = 35;                  // he has looked at him a second
	const FACE_TICS = 70;                  // they look at each other two seconds
	// the archway's company (tools/map_asyouwere.py COMPANY: "archway", six, deaf): the monsters standing in the High
	// Street at the start, NOW
	const ARCH_X1 = 2048;
	const ARCH_X2 = 2400;
	const ARCH_Y1 = -1680;
	const ARCH_Y2 = -1220;

	// 0 not yet; 1 looking about; 2 turns to him; 3 they look; 4 turns to the door; 5 to the door; 6 the door opens;
	// 7 in; 8 the door shuts; 9 gone for good
	int step;
	int looked;                            // tics he has looked at him (falls back when he does not)
	Array<Actor> arch;
	int archAt;                            // the tic the company was found
	Actor voice;                           // where the door is heard: at the gate

	static OtherOne30 Get() { return OtherOne30(EventHandler.Find("OtherOne30")); }
	static Vector2 Copy(Vector2 p8) { return (p8.x + COPY_DX, p8.y + COPY_DY); }
	// where a point of the copy is seen in the town
	static Vector2 Seen(Vector2 c) { return (c.x - SEEN_DX, c.y - SEEN_DY); }

	void Next() { step++; stepT = 0; }

	override void WorldTick()
	{
		if (!(level.mapname ~== "MAP30") || step >= 9) return;
		if (step == 0)
		{
			if (level.maptime < 3) return;
			fig = SpawnFig(Copy((START_X, START_Y)), 90);
			FindArch();
			step = 1;
			return;
		}
		if (!fig) { step = 9; return; }
		stepT++;
		let mo = players[consoleplayer].mo;
		if (step == 1)
		{
			// looking about: small slow turns from the door to his left and right
			fig.angle = 90 + 28 * sin(level.maptime * 1.3) + 8 * sin(level.maptime * 3.1);
			if (mo && ArchDead() && Sees(mo)) looked++;
			else if (looked > 0) looked--;
			if (looked >= LOOK_TICS) Next();
		}
		else if (step == 2)
		{
			if (TurnTo(AngleToHim(mo), 4) && stepT > 6) Next();
		}
		else if (step == 3)
		{
			TurnTo(AngleToHim(mo), 2);
			if (stepT >= FACE_TICS) Next();
		}
		else if (step == 4)
		{
			if (TurnTo(90, 6)) Next();
		}
		else if (step == 5)
		{
			if (WalkTo(Copy((START_X, BEFORE_DOOR_Y)))) { Door(true); Next(); }
		}
		else if (step == 6)
		{
			if (stepT >= 30) Next();
		}
		else if (step == 7)
		{
			if (WalkTo(Copy((START_X, INSIDE_Y)))) { Door(false); Next(); }
		}
		else if (step == 8)
		{
			if (stepT >= 50) { Gone(); step = 9; if (voice) voice.Destroy(); }
		}
		Animate();
	}

	// the company in the street at the start (Map30Company's; the tests may take them out, then they are none)
	void FindArch()
	{
		archAt = level.maptime;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || a.health <= 0) continue;
			if (a.pos.x >= ARCH_X1 && a.pos.x <= ARCH_X2 && a.pos.y >= ARCH_Y1 && a.pos.y <= ARCH_Y2) arch.Push(a);
		}
	}
	// the company is dead: each gone, dead, or away (Map30Company: its line does not stand, so it never came)
	bool ArchDead()
	{
		let mc = Map30Company.Get();
		for (int i = 0; i < arch.Size(); i++)
		{
			Actor a = arch[i];
			if (!a || a.health <= 0) continue;
			if (mc && Away(mc, a)) continue;
			return false;
		}
		return true;
	}
	static bool Away(Map30Company mc, Actor a)
	{
		for (int i = 0; i < mc.mon.Size(); i++) if (mc.mon[i] == a) return mc.isAway[i];
		return false;
	}
	int ArchLeft()
	{
		int n = 0;
		for (int i = 0; i < arch.Size(); i++) if (arch[i] && arch[i].health > 0) n++;
		return n;
	}

	// he sees the marine through the gate: in the street before it, the line from his eyes to the marine passing the
	// bars' opening and the portal's, the marine in his view's middle (the view-only portal passes no sight: by place)
	bool Sees(Actor mo)
	{
		if (!fig || mo.pos.x <= BARS_X + 4 || mo.pos.y < -2400 || mo.pos.y > -400) return false;
		Vector2 s = Seen(fig.pos.xy);
		Vector2 e = mo.pos.xy;
		for (int k = 0; k < 2; k++)
		{
			double x = k == 0 ? BARS_X : PORTAL_X;
			double y = e.y + (s.y - e.y) * (x - e.x) / (s.x - e.x);
			if (y < GATE_Y1 + 6 || y > GATE_Y2 - 6) return false;
		}
		return LooksAt(mo, (s, fig.pos.z + 32));
	}
	// the angle from the marine to where he sees the player (the player's place in the copy's terms)
	double AngleToHim(Actor mo)
	{
		if (!mo) return fig.angle;
		Vector2 d = (mo.pos.x + SEEN_DX, mo.pos.y + SEEN_DY) - fig.pos.xy;
		return VectorAngle(d.x, d.y);
	}
	// the store's door opens or shuts; heard quietly at the gate (the copy is far off the plan: its own sound is not)
	void Door(bool open)
	{
		if (open) level.ExecuteSpecial(11 /* Door_Open */, null, null, false, DOOR_TAG, 24);
		else level.ExecuteSpecial(10 /* Door_Close */, null, null, false, DOOR_TAG, 24);
		if (!voice) voice = Actor.Spawn("LoopSound", (PORTAL_X - 8, (GATE_Y1 + GATE_Y2) / 2, 40));
		if (voice) voice.A_StartSound(open ? "doors/dr1_open" : "doors/dr1_clos", CHAN_AUTO, 0, 0.45, ATTN_NORM);
	}
}

// MAP08 at its start (tools/map_hinges8.py: the arcade x -704..704, y -704..-448, its gate's bars at x 704, y -640..-512,
// the High Street beyond, never reached; its lane on the west side at y -848..-720). About a second after the start,
// while he is still in the arcade: shots in the street, heard only (no monster hears them); then a marine walks down the
// west pavement into the gate's opening, stops before the bars and looks in. He stays while he is not looked at; once
// he has been seen (in view, in sight) LOOK_TICS, or once the player is within NEAR of the gate, he turns, walks on
// south and goes into the lane, out of sight. If the player has gone in at the store's door first, he never comes, or
// is taken out unseen. Once.
class OtherOne08 : OtherOneScene
{
	const SHOTS_AT = 35;
	const FIG_AT = 140;                    // the tic he starts down the pavement (out of sight from the arcade)
	const LOOK_TICS = 52;                  // he has been seen a second and a half
	const NEAR = 300;                      // ... or the player came this near the gate
	const GATE_X = 704;
	const GATE_Y = -576;
	const DOOR_Y = -432;                   // the store's door's inner face: past it the player has gone in
	const FROM_X = 768;
	const FROM_Y = -288;
	const STAND_Y = -576;
	const LANE_Y = -784;
	const LANE_END_X = 624;
	const SOUND_X = 960;                   // where the shots are heard: the street, to his right as he starts
	const SOUND_Y = -760;

	// 0 waiting; 1 the shots; 2 coming; 3 turning to the gate; 4 looking in; 5 turning south; 6 to the lane; 7 into it;
	// 8 done (gone for good)
	int step, t0, seen, sounds;
	bool cameNear, wasSeen, wentIn;
	Actor voice;

	static OtherOne08 Get() { return OtherOne08(EventHandler.Find("OtherOne08")); }
	void Next() { step++; stepT = 0; }
	// (the tests: the moment again from its start)
	void Again() { Gone(); step = 0; stepT = 0; t0 = level.maptime; seen = 0; sounds = 0; cameNear = wasSeen = wentIn = false; }

	override void WorldTick()
	{
		if (!(level.mapname ~== "MAP08") || step >= 8) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		int t = level.maptime - t0;
		if (mo.pos.y > DOOR_Y && mo.pos.x > -64 && mo.pos.x < 64) wentIn = true;
		if (wentIn)
		{
			// gone in at the store's door: he never comes, or is taken out unseen
			if (!fig || !mo.CheckSight(fig)) { Gone(); step = 8; }
			return;
		}
		if (step == 0)
		{
			if (t >= SHOTS_AT) { Next(); Shots(0); }
			return;
		}
		stepT++;
		if (step == 1)
		{
			Shots(stepT);
			if (t >= FIG_AT) { fig = SpawnFig((FROM_X, FROM_Y), 270); Next(); }
		}
		else if (step == 2)
		{
			if (WalkTo((FROM_X, STAND_Y))) Next();
		}
		else if (step == 3)
		{
			if (TurnTo(180, 6)) Next();
		}
		else if (step == 4)
		{
			// looking in: still, a slow small turn now and then
			fig.angle = 180 + 10 * sin(stepT * 1.1);
			if (fig.Distance2D(mo) < NEAR + 64 && (mo.pos.xy - (GATE_X, GATE_Y)).Length() < NEAR) cameNear = true;
			if (mo.CheckSight(fig) && LooksAt(mo, fig.pos + (0, 0, 32))) seen++;
			if (seen >= LOOK_TICS) wasSeen = true;
			if (wasSeen || cameNear) Next();
		}
		else if (step == 5)
		{
			if (TurnTo(270, 8)) Next();
		}
		else if (step == 6)
		{
			if (WalkTo((FROM_X, LANE_Y))) Next();
		}
		else if (step == 7)
		{
			if (WalkTo((LANE_END_X, LANE_Y)) && !mo.CheckSight(fig)) { Gone(); step = 8; }
		}
		Animate();
	}
	// the shots in the street: a shotgun twice, a chaingun's burst, a death cry (the archway's company in MAP30 NOW has
	// a chaingunner, imps, a revenant)
	void Shots(int k)
	{
		string snd = "";
		if (k == 0 || k == 18) snd = "weapons/shotgf";
		else if (k >= 34 && k <= 58 && (k - 34) % 4 == 0) snd = "weapons/chngun";
		else if (k == 76) snd = "imp/death1";
		if (snd == "") return;
		if (!voice) voice = Actor.Spawn("LoopSound", (SOUND_X, SOUND_Y, 32));
		if (voice) { voice.A_StartSound(snd, CHAN_AUTO, 0, 0.9, 0.5); sounds++; }
	}
}

// MAP08's tests of it (mode 4: tools/smoke_MAP08_4.cfg; nothing unless ajar_autotest is 4). Four times over (Again):
//   A  the shots, the marine comes and stays while not looked at, goes when looked at;
//   B  he goes when the player comes within 300 of the gate (looking away);
//   C  the player has gone in at the store's door before he comes: he never comes;
//   D  the player goes in while he stands at the gate (looking away): he is taken out.
class OtherOne08Test : EventHandler
{
	int tic, checks, fails, part, partT;
	bool finished;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() == 4 && level.mapname ~== "MAP08"; }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Pose(Actor mo, double x, double y, double ang)
	{
		mo.SetOrigin((x, y, level.PointInSector((x, y)).floorplane.ZAtPoint((x, y))), false);
		mo.angle = ang;
		mo.pitch = 0;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
	}
	void NextPart(OtherOne08 o) { part++; partT = 0; o.Again(); }

	override void WorldTick()
	{
		if (!Testing() || finished) return;
		let mo = players[consoleplayer].mo;
		let o = OtherOne08.Get();
		tic++;
		if (!mo) return;
		if (tic == 1) mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		if (!o) { Check("other08Handler", false); Finish(); return; }
		partT++;
		int t = partT;
		if (part == 0)
		{
			if (t == 2) Pose(mo, 0, -640, 90);                               // the start, facing the store
			if (t == 100) Pose(mo, 300, -576, 0);                            // (the street through the gate: a picture)
			if (t == 125) Pose(mo, 0, -640, 90);
			if (t == 30) Check("other08Quiet", o.sounds == 0 && !o.fig);
			if (t == 130) Check("other08Shots", o.sounds == 10, String.Format("%d sounds", o.sounds));
			if (t == 260) Check("other08Comes", o.fig != null && o.step == 4, String.Format("step %d", o.step));
			if (t == 300) Check("other08StaysUnseen", o.fig != null && o.step == 4 && o.seen == 0, String.Format("step %d seen %d", o.step, o.seen));
			if (t == 310) Pose(mo, 0, -640, VectorAngle(768, 64));          // turned to the gate from the start: he is seen
			if (t == 345) Pose(mo, 300, -560, 0);                            // ... nearer, 400 off
			if (t == 380) Pose(mo, 650, -600, VectorAngle(118, -80));        // at the bars as he goes
			if (t == 470) Check("other08GoesWhenSeen", o.wasSeen && !o.cameNear && o.step >= 5, String.Format("step %d seen %d", o.step, o.seen));
			if (t == 600) { Check("other08GoneIntoLane", o.step == 8 && !o.fig, String.Format("step %d", o.step)); NextPart(o); }
		}
		else if (part == 1)
		{
			if (t == 2) Pose(mo, 0, -640, 90);
			if (t == 280) Check("other08StandsB", o.step == 4);
			if (t == 281) Pose(mo, 440, -600, 270);                          // within 300 of the gate, looking away
			if (t == 300) Check("other08GoesWhenNear", o.cameNear && !o.wasSeen && o.step >= 5, String.Format("step %d", o.step));
			if (t == 420) { Check("other08GoneB", o.step == 8 && !o.fig); NextPart(o); }
		}
		else if (part == 2)
		{
			if (t == 2) Pose(mo, 0, -380, 90);                               // gone in at the door at once
			if (t == 300)
			{
				Check("other08NeverComes", o.step == 8 && !o.fig && o.sounds == 0, String.Format("step %d sounds %d", o.step, o.sounds));
				Pose(mo, 0, -640, 90);                                       // (out again before the next part)
				NextPart(o);
			}
		}
		else if (part == 3)
		{
			if (t == 2) Pose(mo, 0, -640, 90);
			if (t == 280) Check("other08StandsD", o.step == 4 && o.fig != null);
			if (t == 281) Pose(mo, 0, -380, 90);                             // in at the door, facing into the lobby
			if (t == 300) { Check("other08TakenOut", o.step == 8 && !o.fig, String.Format("step %d", o.step)); Finish(); }
		}
	}
	void Finish()
	{
		finished = true;
		Console.Printf("AJARTEST other08Done=1 checks=%d failed=%d", checks, fails);
	}
}
