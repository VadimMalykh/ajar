// Ajar's own monster (the thief) and what Doom's monsters need to know about doors.

// Where a point on the far side of a hung door appears when looked at
// through it, and the other way round (a door works both ways).
struct AjarSight play
{
	// The engine maps a point p crossing `src` to dst.v2 + R(p - src.v1), with
	// R a turn by (angle of dst - angle of src + 180). This is the inverse:
	// where `p`, standing beyond `dst`, is seen from the room `src` is in.
	static Vector2 ImageThrough(Line src, Line dst, Vector2 p)
	{
		double a = VectorAngle(dst.delta.x, dst.delta.y) - VectorAngle(src.delta.x, src.delta.y) + 180;
		return src.v1.p + Actor.RotateVector(p - dst.v2.p, -a);
	}

	// The other way: where a point p beyond `src` (past its line) is taken
	// to beyond `dst`.
	static Vector2 Through(Line src, Line dst, Vector2 p)
	{
		double a = VectorAngle(dst.delta.x, dst.delta.y) - VectorAngle(src.delta.x, src.delta.y) + 180;
		return dst.v2.p + Actor.RotateVector(p - src.v1.p, a);
	}

	// Does the straight walk from a to b go through the opening of line l?
	// `at` is how far along a..b (0..1) it crosses.
	static bool Crosses(Line l, Vector2 a, Vector2 b, double margin, out double at)
	{
		Vector2 d = l.delta;
		Vector2 r = b - a;
		double den = r.x * d.y - r.y * d.x;
		if (abs(den) < 0.001) return false;
		Vector2 w = l.v1.p - a;
		at = (w.x * d.y - w.y * d.x) / den;            // along a..b
		double u = (w.x * r.y - w.y * r.x) / den;      // along the line
		double m = margin / d.Length();
		return at > 0 && at < 1 && u > m && u < 1 - m;
	}

	static bool AnyHatch()
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h) return true;
		h.Now();
		return h.nowHatch;
	}

	// Is the way from `who` to the opening of `src`, heading for `img`, clear of walls?
	static bool ClearTo(Actor who, Line src, Vector2 img, double margin, out double ang)
	{
		double at;
		if (!Crosses(src, who.pos.xy, img, margin, at)) return false;
		Vector2 d = img - who.pos.xy;
		ang = VectorAngle(d.x, d.y);
		double dist = d.Length() * at - 1;
		// Level, at half its height; a floating monster, which can come down
		// or up to the opening, looks at the middle of it.
		double pitch = 0;
		if (who.bFloat || (AnyHatch() && AjarHatch.HatchLine(src)))     // (a hung hatch door: its opening is from SILL to TOP, hatch.zs)
		{
			Vector2 c = who.pos.xy + d * at;
			Vector2 near = c - d.Unit() * 4;
			Sector s = level.PointInSector(near);
			double mid = (s.floorplane.ZAtPoint(near) + s.ceilingplane.ZAtPoint(near)) / 2;
			pitch = VectorAngle(dist, who.pos.z + who.height / 2 - mid);
			dist /= cos(pitch);
		}
		FLineTraceData data;
		who.LineTrace(ang, dist, pitch, TRF_THRUACTORS, who.height / 2, 0, 0, data);
		return data.HitType == TRACE_HitNone;
	}

	// Where `target` appears to `who` through a hung door, if some door shows
	// it, and the line of that door on who's side. The engine's own sight
	// check does not look through these doors, so the way is checked on each
	// side of the door separately. This is sight only: the line may pass the
	// very edge of the opening, where `who` could not walk.
	static bool, Vector2, Line DoorImage(Actor who, Actor target)
	{
		Vector2 img;
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h) return false, img, null;
		h.Now();                                // (the hung doors, read once a tic for every monster)
		bool leash = AjarDoomLab.Leash();
		for (int k = 0; k < h.nowDoors.Size(); k++)
		{
			AjarDoor door = h.nowDoors[k];
			if (!door || !door.frame) continue;
			Line a = level.lines[h.nowA[k]];
			Line b = level.lines[h.nowB[k]];
			// MAP26's leash: a door hung in a shut key gate shows nothing (its portal is off: doomlab.zs)
			if (leash && !a.getPortalDestination()) continue;
			for (int i = 0; i < 2; i++)
			{
				if (i && AjarTrio.IsTrio(door)) break;      // a Trio's leaf: into its frame and out of its target's only (trio.zs)
				Line src = i ? b : a;
				Line dst = i ? a : b;
				double ang, back;
				img = ImageThrough(src, dst, target.pos.xy);
				if (ClearTo(who, src, img, 2, ang)
					&& ClearTo(target, dst, ImageThrough(dst, src, who.pos.xy), 0, back))
					return true, img, src;
			}
		}
		return false, img, null;
	}
}

// Common base, so maps and tests can find every enemy.
class AjarEnemy : Actor
{
	Default
	{
		Monster;
		+NOBLOOD +DONTTHRUST +LOOKALLAROUND
	}
}

// What the monsters that work on doors share: finding the handler, judging
// whether a place can be walked to, and a marker to walk at.
class AjarWorker : AjarEnemy
{
	const REACH = 36;          // how far in front of an opening it stands
	Actor spot;                // marker to look at and walk to

	AjarHandler Handler() { return AjarHandler(EventHandler.Find("AjarHandler")); }

	bool SeesPlayer()
	{
		let p = players[consoleplayer].mo;
		return p && p.health > 0 && CheckSight(p);
	}

	// A point `dist` in front of a door opening (behind it if negative).
	// Openings always face their room: the front of the line is the room side.
	Vector2 Front(Line l, double dist)
	{
		Vector2 n = (l.delta.y, -l.delta.x);
		return (l.v1.p + l.v2.p) / 2 + n.Unit() * dist;
	}

	// Puts the marker there if this monster can see the place and walk to it
	// in a straight line: no step on the way higher than it can climb and no
	// drop it would not come back up (it cannot plan a way down into a pit,
	// across one, or round by stairs), and nowhere too low for it (MAP16's
	// staff stair, 54 high: a thief goes up it, anything 56 high does not).
	bool CanReach(Vector2 at)
	{
		if (!spot) spot = Spawn("AjarLure", pos);
		Vector2 d = at - pos.xy;
		double len = d.Length();
		double z = pos.z;
		for (double done = 16; done < len + 16; done += 16)
		{
			Vector2 p = pos.xy + d * (min(done, len) / max(len, 1.));
			Sector s = level.PointInSector(p);
			double pz = s.floorplane.ZAtPoint(p);
			if (abs(pz - z) > 24 || s.ceilingplane.ZAtPoint(p) - pz < height) return false;
			z = pz;
		}
		// nor through a squeeze, which no monster passes
		let si = level.CreateLineIdIterator(AjarHandler.SQUEEZE_ID);
		int li;
		double along;
		while ((li = si.Next()) >= 0)
			if (AjarSight.Crosses(level.lines[li], pos.xy, at, 0, along)) return false;
		spot.SetOrigin((at, z), false);
		return CheckSight(spot);
	}

	// One step towards the marker.
	void StepToSpot()
	{
		target = spot;
		A_Chase(null, null);
		// do not commit to one direction for long: it runs past things
		if (movecount > 2) movecount = 2;
	}

	override void OnDestroy()
	{
		if (spot) spot.Destroy();
		Super.OnDestroy();
	}
}

// Thief: the one monster of Ajar's own. It does what you do. It takes a door
// off its hinges or picks up one left leaning, carries it to another frame
// and hangs it there, swapping if that frame is taken; now and then it just
// walks through a hung door and carries on from the other side. It picks
// among the jobs open to it at random and keeps going until it is killed.
// Whatever it was carrying falls where it dies.
//
// Thing arguments: args[0] is the colour of a door it starts with on its
// back (put that door thing where the thief stands); args[1] = 1 keeps it
// from walking through doors, so it stays in the part of the level it is in.
// args[2], a frame's line id, makes it a porter (MAP16): it takes only the
// door that frame takes (ajarmap.recess only=5; MAP16's BLUE), or a leaf of
// the Pair whose colour it takes (only=3),
// hung in any other frame or leaning, and only while it sees you; it always
// hangs it in that frame and never takes anything out of it; with nothing
// to do it goes back to where it stood when the level began. The rule is
// checked again on the way and at the hinges: a door swapped in for its door
// under its hands is left where it hangs (Vadim found it carrying RED off to
// the den, and the level could not be finished). Killed, another
// comes there 30 seconds later (AjarThiefReturn), and if it dies higher than
// 32 below that spot (in the den or on its stair, where nobody else goes)
// with its door on its back, that door is hung in its frame.
//
// It only goes for things it can see and walk to. Taking a hung door down
// (or swapping it out) it does only while it can see you: that is the one
// job that can close a way behind someone's back. Picking up a leaning
// door, hanging one in an empty frame and walking through doors it does
// unwatched.
//
// With a door on its back and no job open to it, it runs from you for as
// long as it can see you: it is to be caught.
class AjarThief : AjarWorker
{
	const PATIENCE = 150;      // walk steps before it gives a job up
	const REST = 30;           // steps it keeps away from you after a job
	const FORGET = 350;        // tics before it will touch the same frame again
	AjarDoor loot;             // the door on its back
	AjarFrame jobFrame;        // a frame to work at, or
	AjarDoor jobDoor;          // a leaning door to pick up, or
	Line jobLine;              // an opening to walk through,
	AjarDoor jobLineDoor;      // which is open while this door hangs
	bool crossing, lined;
	AjarFrame lastFrame;       // where it worked last (left alone for a while)
	Actor avoid;               // a job it gave up on
	int lastTime, lastThrough, lastFled;
	int steps;
	int testMode;              // smoke tests: 1 = nearest job, never through; 2 = always through
	bool homing;               // a porter on its way back to its post
	double homeAngle;
	Vector3 home;

	Default
	{
		Radius 16;
		Height 52;
		Health 40;
		Speed 16;
		Mass 80;
		PainChance 0;
		Scale 0.6;
		StencilColor "0A090E";
		SeeSound "skeleton/sight";
		DeathSound "skeleton/death";
		-DONTTHRUST
	}
	// Its look (user, 2026-11-16): the shadow of an arch-vile at six tenths of
	// its size, with the lodger's brass eyes. Doom's VILE sprites are drawn
	// with the translucent stencil style; the eyes and the door on its back
	// are carried along by Dress().
	States
	{
	Spawn:
		VILE A 8 A_ThiefLook();
		Loop;
	Walk:
	WalkLoot:
		VILE AABBCCDDEEFF 2 A_ThiefWalk();
		Loop;
	Work:                      // 35 tics at the hinges, arms up
		VILE G 5 A_ThiefFace();
		VILE H 5;
		VILE I 25;
		VILE I 0 A_ThiefAct();
		Goto Spawn;
	Rest:
	RestLoot:
		VILE AABBCCDDEEFF 2 A_ThiefRest();
		Loop;
	Death:
		VILE Q 6 A_Scream();
		VILE R 5 A_ThiefDrop();
		VILE S 5 { A_NoBlocking(); A_PorterGone(); }
		VILE TUVWXY 5;
		VILE Z -1;
		Stop;
	}

	const SHADE = 0.7;         // how solid the shadow is
	const EYE_Z = 41;          // the eyes' height above its feet
	Actor pack, eyes;          // the door on its back, as a sprite; its eyes

	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		A_SetRenderStyle(SHADE, STYLE_TranslucentStencil);       // has no name as a property
		homeAngle = angle;
		home = pos;          // not SpawnPoint: a map thing's z there is its height above the floor
	}

	// The door it carries is hidden (AjarHandler.ThiefPicksUp); what shows on
	// its back is that door's sprite at three quarters of its size, so that
	// its colour can be read across a yard. The eyes show only while it
	// faces you, as the lodger's do.
	void Dress()
	{
		static const name spr[] = { 'AJD1', 'AJD1', 'AJD2', 'AJD3', 'AJD4', 'AJD5', 'AJD6', 'AJD7', 'AJD8', 'AJD9', 'AJDT', 'AJDY' };
		if (!pack) pack = Spawn("AjarThiefPack", pos);
		if (!eyes) { eyes = Spawn("AjarLodgerEyes", pos); eyes.scale = (0.7, 0.7); }
		let cam = players[consoleplayer].camera;
		bool alive = health > 0;
		pack.bInvisible = !alive || !loot;
		if (alive && loot)
		{
			pack.sprite = AjarBlank.IsBlank(loot) ? AjarBlank.Sprite(loot) : AjarHatch.IsHatch(loot) ? AjarHatch.Sprite(loot) : loot.Aged() ? GetSpriteIndex('AJEY') : GetSpriteIndex(spr[loot.Colour()]);     // (a cut blank: blank.zs; the hatch door: hatch.zs)
			pack.SetOrigin((pos.xy - AngleToVector(angle, 7), pos.z + 6), true);
		}
		eyes.bInvisible = !alive || !cam || abs(DeltaAngle(angle, AngleTo(cam))) > 50;
		if (!eyes.bInvisible) eyes.SetOrigin((pos.xy + AngleToVector(angle, 6), pos.z + EYE_Z), true);
	}

	void GoWalk()
	{
		steps = 0;
		target = spot;
		if (loot) SetStateLabel("WalkLoot"); else SetStateLabel("Walk");
	}

	void GoRest()
	{
		steps = 0;
		if (loot) SetStateLabel("RestLoot"); else SetStateLabel("Rest");
	}

	void GoIdle()
	{
		homing = false;
		jobFrame = null;
		jobDoor = null;
		jobLine = null;
		jobLineDoor = null;
		crossing = false;
		target = null;
		SetStateLabel("Spawn");
	}

	void A_ThiefLook()
	{
		let h = Handler();
		if (!h) return;
		if (lastFrame && level.time - lastTime > FORGET) lastFrame = null;
		bool seen = SeesPlayer();

		Array<AjarFrame> frames;      // frames to work at
		Array<AjarDoor> leaning;      // doors to pick up
		Array<Line> ways;             // openings to walk through
		Array<AjarDoor> wayDoors;
		AjarFrame own = args[2] ? h.FindFrame(args[2]) : null;   // a porter's frame

		let fi = ThinkerIterator.Create("AjarFrame");
		AjarFrame f;
		while (f = AjarFrame(fi.Next()))
		{
			if (f == lastFrame || f == avoid || (f.door && (f.door.Stuck() || AjarTrio.IsTrio(f.door)))) continue;     // (a Trio's leaf is nothing to a thief: trio.zs)
			if (loot && (h.OldBlocker(loot, f) || AjarHatch.WillNot(h, loot, f))) continue;     // a later time has a door in it (then.zs, a door left hanging); a frame the hatch door will not take (hatch.zs)
			// with a door: hang it, or swap; without: take the one that hangs there.
			// Anything that takes a hung door down needs the player watching.
			bool job = loot ? (!f.door || seen) : (f.door && seen);
			if (own)                  // a porter: its door into its own frame, out of any other
				job = f == own ? loot && !f.door : !loot && f.door && seen && Porters(f.door);
			Line l = h.FindLine(f.args[0]);
			if (job && l && CanReach(Front(l, REACH))) frames.Push(f);
		}
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next()))
		{
			if (d.carried || d.IsStray() || AjarBlank.Uncut(d) || AjarTrio.IsTrio(d)) continue;      // a Stray door is nothing to a thief, nor an uncut blank (blank.zs), nor a Trio's leaf (trio.zs)
			if (!d.frame)
			{
				if (!loot && d != avoid && (!own || (seen && Porters(d))) && CanReach(d.pos.xy)) leaning.Push(d);
				continue;
			}
			if (d.Shut() || AjarHatch.IsHatch(d)) continue;     // a Pair leaf hung alone is a wall; the hatch door lets no body through (hatch.zs)
			// a hung door can be walked through from either end
			for (int i = 0; i < 2; i++)
			{
				Line l = h.FindLine(i ? d.args[0] : d.frame.args[0]);
				if (l && CanReach(Front(l, REACH))) { ways.Push(l); wayDoors.Push(d); }
			}
		}

		int work = frames.Size() + leaning.Size();
		bool through;
		if (testMode == 1 || args[1]) through = false;       // args[1]: it stays where it is
		else if (testMode == 2) through = ways.Size() > 0;
		else through = ways.Size() > 0 && level.time - lastThrough > (work ? 250 : 100)
			&& (!work || random[AjarThief](0, 99) < 35);
		if (!through && !work && own && (pos.xy - home.xy).Length() > 48 && CanReach(home.xy))
		{
			homing = true;            // a porter with nothing to do: back to its post
			bFrightened = false;      // (it may have been running from you with its door)
			GoWalk();
			return;
		}
		if (!through && !work)
		{
			// Nothing to do with what it carries (MAP09: no frame in its wing):
			// it does not stand and wait to be shot, it keeps out of your way.
			if (loot && seen)
			{
				if (level.time - lastFled > 175) A_StartSound(SeeSound, CHAN_VOICE);
				lastFled = level.time;
				bFrightened = true;
				GoRest();
			}
			return;
		}

		if (through)
		{
			int i = random[AjarThief](0, ways.Size() - 1);
			jobLine = ways[i];
			jobLineDoor = wayDoors[i];
			crossing = false;
			CanReach(Front(jobLine, REACH));                  // leaves the marker there
		}
		else
		{
			int pick = random[AjarThief](0, work - 1);
			if (testMode == 1)
			{
				// the nearest job, so the test is repeatable
				double best = 1e9;
				for (int i = 0; i < work; i++)
				{
					Actor a = i < frames.Size() ? Actor(frames[i]) : Actor(leaning[i - frames.Size()]);
					if (Distance2D(a) < best) { best = Distance2D(a); pick = i; }
				}
			}
			if (pick < frames.Size())
			{
				jobFrame = frames[pick];
				CanReach(Front(h.FindLine(jobFrame.args[0]), REACH));
			}
			else
			{
				jobDoor = leaning[pick - frames.Size()];
				CanReach(jobDoor.pos.xy);
			}
		}
		A_StartSound(SeeSound, CHAN_VOICE);
		GoWalk();
	}

	// What a porter carries: the door its frame takes (only=5), or a leaf of its frame's Pair (only=3).
	bool Porters(AjarDoor d)
	{
		let h = Handler();
		AjarFrame own = h ? h.FindFrame(args[2]) : null;
		if (own && own.args[4] == 5) return !d.IsPair() && !d.IsStray() && h.FarAt(d, own) == own.args[1];
		return own && d.IsPair() && d.args[1] == own.args[1];
	}

	bool JobStillThere()
	{
		if (homing) return true;
		if (jobLine) return jobLineDoor && jobLineDoor.frame && !jobLineDoor.Shut();
		if (jobDoor) return !jobDoor.frame && !jobDoor.carried;
		if (jobFrame && args[2]) return PorterJob(jobFrame);
		return jobFrame && (loot || jobFrame.door);
	}

	// A porter's job at a frame is still the one it chose: its door into its
	// own frame while that is empty, or its door out of any other.
	bool PorterJob(AjarFrame f)
	{
		if (f.args[0] == args[2]) return loot && !f.door;
		return !loot && f.door && Porters(f.door);
	}

	void A_ThiefWalk()
	{
		if (!JobStillThere() || ++steps > PATIENCE)
		{
			if (steps > PATIENCE)
			{
				if (jobLine) lastThrough = level.time;
				else avoid = jobFrame ? Actor(jobFrame) : Actor(jobDoor);
			}
			GoIdle();
			return;
		}
		if (jobLine && !crossing && Distance2D(spot) < 40)
		{
			crossing = true;
			lined = false;
		}
		if (crossing)
		{
			// Doom's chasing overshoots a doorway, so the last steps are walked
			// straight: first to the point in front of the opening, then in.
			Vector2 d = Front(jobLine, lined ? -24 : REACH) - pos.xy;
			if (!lined && d.Length() < 6)
			{
				lined = true;
				d = Front(jobLine, -24) - pos.xy;
			}
			else if (lined && d.Length() > 150)
			{
				// suddenly far from the opening: it has come out at the other end
				vel.xy = (0, 0);
				lastThrough = level.time;
				GoIdle();
				return;
			}
			angle = VectorAngle(d.x, d.y);
			vel.xy = d.Unit() * min(8., d.Length() / 2);
			return;
		}
		if (homing)
		{
			// back to its post in a straight line (CanReach saw it clear): Doom's
			// chasing beside a hung door may set off the wrong way
			Vector2 d = home.xy - pos.xy;
			if (d.Length() < 24) { vel.xy = (0, 0); angle = homeAngle; GoIdle(); return; }
			angle = VectorAngle(d.x, d.y);
			vel.xy = d.Unit() * min(8., d.Length() / 2);
			return;
		}
		if (!jobLine && !homing && Distance2D(spot) < 40) { SetStateLabel("Work"); return; }
		StepToSpot();
	}

	void A_ThiefFace()
	{
		if (jobFrame) angle = AngleTo(jobFrame);
		else if (jobDoor) angle = AngleTo(jobDoor);
		A_StartSound("misc/chat2", CHAN_BODY);
	}

	void A_ThiefAct()
	{
		let h = Handler();
		target = null;
		bool ok = h && JobStillThere() && Distance2D(spot) <= 64;
		// taking a hung door down needs the player watching
		if (ok && jobFrame && jobFrame.door && (!SeesPlayer() || jobFrame.door.Stuck())) ok = false;
		if (!ok) { GoIdle(); return; }
		if (jobDoor)
		{
			loot = jobDoor;
			h.ThiefPicksUp(loot, self);
		}
		else
		{
			// a porter only ever moves its door: a door swapped in under its hands stays
			if (args[2] && !PorterJob(jobFrame)) { GoIdle(); return; }
			loot = h.ThiefUsesFrame(jobFrame, loot, self);
			lastFrame = jobFrame;
			lastTime = level.time;
		}
		jobDoor = null;
		jobFrame = null;
		avoid = null;
		if (args[2]) { GoIdle(); return; }      // a porter goes straight on with its door
		bFrightened = true;
		GoRest();
	}

	// keep away from the player for a moment before the next job
	void A_ThiefRest()
	{
		let p = players[consoleplayer].mo;
		if (++steps > REST || !p)
		{
			bFrightened = false;
			GoIdle();
			return;
		}
		target = p;
		A_Chase(null, null);
		// A_Chase may have sent it back to idle
		if (InStateSequence(CurState, SpawnState))
		{
			if (loot) SetStateLabel("RestLoot"); else SetStateLabel("Rest");
		}
	}

	// One that stays where it is (args[1]) must not stray through a hung door
	// while running about either: a step that long was a door, so it is undone.
	Vector3 stayAt;
	override void Tick()
	{
		Super.Tick();
		Dress();
		if (!args[1] || health <= 0) return;
		if (stayAt != (0, 0, 0) && (pos.xy - stayAt.xy).Length() > 96)
		{
			SetOrigin(stayAt, false);
			vel.xy = (0, 0);
			angle += 180;
		}
		stayAt = pos;
	}

	void A_ThiefDrop()
	{
		let h = Handler();
		AjarFrame own = h && args[2] && health <= 0 && pos.z >= home.z - 32 ? h.FindFrame(args[2]) : null;
		if (h && loot && own && !own.door) h.Hang(loot, own);     // a porter, killed in the den: its door was going there
		else if (h && loot) h.DropDoor(loot, self);
		loot = null;
	}

	// A porter is never the last (MAP16): another comes to its post.
	void A_PorterGone()
	{
		if (!args[2]) return;
		let r = Spawn("AjarThiefReturn", home, ALLOW_REPLACE);
		if (!r) return;
		for (int i = 0; i < 5; i++) r.args[i] = args[i];
		r.angle = homeAngle;
		let h = Handler();
		if (h && !h.porterSaid) { h.porterSaid = true; h.Say("The porter is down. Another will come
out of the den before long."); }
	}

	override void OnDestroy()
	{
		A_ThiefDrop();
		if (pack) pack.Destroy();
		if (eyes) eyes.Destroy();
		Super.OnDestroy();
	}
}

// Where a porter comes back, 30 seconds after one is killed (AjarThief args[2]).
class AjarThiefReturn : Actor
{
	const DELAY = 1050;
	int wait;

	Default
	{
		+NOBLOCKMAP +NOGRAVITY +INVISIBLE
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}

	override void Tick()
	{
		if (++wait < DELAY || wait % 35) return;      // and then once a second until its place is free
		let t = AjarThief(Spawn("AjarThief", pos, ALLOW_REPLACE));
		if (!t) return;
		for (int i = 0; i < 5; i++) t.args[i] = args[i];
		t.angle = angle;
		t.homeAngle = angle;
		t.ClearCounters();                          // only the first is in the level's tally
		if (!t.TestMobjLocation()) { t.Destroy(); return; }
		Spawn("TeleportFog", pos, ALLOW_REPLACE);
		Destroy();
	}
}

// Lodger: it lives in the empty frames and uses them as its own doors. While
// it is inside it cannot be seen or hurt. It comes out of an empty frame that
// has a view of you (the frame glows and knocks first), goes for you, and
// after a while or when hurt walks back into the nearest empty frame.
// A frame with a door in it is shut to the lodger: hang a door to plug it. So is
// a frame with water standing in it (MAP20: Flooded).
//
// Look (user, 2026-11-15, design/lodger-board.html): the shadow of a revenant.
// It is drawn with the revenant's own sprites as one flat near-black shape
// that the room shows through, with a pair of brass eyes (AjarLodgerEyes)
// carried at its head. The eyes open in the frame while it knocks; it fades in
// as it steps out and fades away as it goes back in.
class AjarLodger : AjarWorker
{
	const SHADE = 0.6;         // how solid the shadow is once it is out
	const EYE_Z = 70;          // the eyes' height above its feet
	Actor eyes;
	bool sinking;              // fading into a frame
	bool noEyes;               // tests: tools/lodger_shots.sh
	const OUT_STEPS = 110;     // hunting steps before it wants back in
	const PATIENCE = 100;
	AjarFrame hole;            // the frame it is coming out of or going back to
	int wait;                  // tics until it next tries to come out
	int steps;
	int hurtAt;                // health at which it turns back
	bool inside;
	bool awake;                // args[0]: sleeps until the player is this close to where it was placed
	// args[1] to args[4]: the frames (their line ids) it may use, and no other; all 0, any frame (MAP24's lodger
	// keeps to bay C's 102 and the lobby's 105 NOW: PLAN.md, "MAP24 "Left Hanging": the second version").
	// A negative one is a frame it never uses, and the positive ones (if none: any frame) the rest (MAP08's
	// lodger: any frame but the fitting shop's 111 and 112, args (300, -111, -112))
	bool Lets(AjarFrame f)
	{
		int id = f.args[0];
		if (id == -args[1] || id == -args[2] || id == -args[3] || id == -args[4]) return false;
		if (!(args[1] > 0 || args[2] > 0 || args[3] > 0 || args[4] > 0)) return true;
		return id == args[1] || id == args[2] || id == args[3] || id == args[4];
	}
	// Water standing in a frame shuts it as a door in it does (MAP20, PLAN.md, "MAP20 "High Water": the second
	// version, as decided", 2): its basin 16 or more over its sill (water.zs, AjarWaterHandler.Standing). It does not
	// knock there or come out there, and it is no way back in. On a map with no water, or no basin at the frame, never.
	static bool Flooded(AjarFrame f)
	{
		let wh = AjarWaterHandler.Get();
		return wh && wh.Standing(f);
	}
	// The law of a level with two times or more (then.zs, AjarThen; until 2026-12-24 MAP24's own, map24.zs). It lives
	// NOW: found out at any other time (it followed the player through a hung door) it is home at once. And where a
	// door left hanging leaves an old door (AjarThen.OldDoors: MAP21, MAP24), the first frame it names, args[1], is
	// its home: while an old door hangs there it is gone at once, wherever it was, and stays gone; when that door goes
	// it is back at home, asleep. Gone is kept inside, not removed: it is counted as ever and can be met again. A dead
	// one stays dead. Without an AjarThen, never.
	const GONE_TICS = 35 * 60;
	bool timesLooked;
	AjarThen times;
	AjarFrame homeFrame;       // (only where old doors are)
	bool lawGone;              // an old door hangs in its home
	void GoHome(int tics)
	{
		GoInside(tics);
		awake = false;
		vel = (0, 0, 0);
		SetOrigin(SpawnPoint, false);
		ClearInterpolation();
		SetStateLabel("Spawn");
	}
	void TimesLaw()
	{
		if (!timesLooked)
		{
			timesLooked = true;
			times = AjarThen.Find();
			if (times && times.OldDoors() && args[1] > 0 && Handler()) homeFrame = Handler().FindFrame(args[1]);
		}
		if (!times || health <= 0) return;
		if (homeFrame && homeFrame.door && homeFrame.door.IsOld())
		{
			if (!lawGone || !inside || hole) GoHome(GONE_TICS);
			wait = GONE_TICS;
			lawGone = true;
			return;
		}
		if (lawGone) { lawGone = false; GoHome(70); return; }
		if (!inside && times.TimeOf(pos.xy) != AjarThen.T_NOW) GoHome(70);
	}
	int waterSkips;            // (the tests) frames it would have chosen to knock at but for the water
	int waterShuts;            // (the tests) times water shut it out of a frame it would otherwise have used
	void ShutByWater()
	{
		waterShuts++;
		if (Handler()) Handler().LodgerShutByWater();
	}

	Default
	{
		Radius 14;
		Height 60;
		Health 60;
		Speed 15;
		Mass 100;
		PainChance 255;
		MeleeRange 48;
		SeeSound "wolfss/sight";
		PainSound "skeleton/pain";
		DeathSound "skeleton/death";
		StencilColor "0A090E";
	}
	States
	{
	Spawn:
		TNT1 A 5 A_LodgerWait();
		Loop;
	Knock:
		TNT1 A 12 A_LodgerKnock();
		TNT1 A 12 A_LodgerKnock();
		TNT1 A 12 A_LodgerKnock();
		TNT1 A 0 A_LodgerEmerge();
		Goto Spawn;
	Prowl:
		SKEL AABBCCDDEEFF 2 A_LodgerHunt();
		Loop;
	Melee:
		SKEL G 6 A_FaceTarget();
		SKEL H 6 A_CustomMeleeAttack(2 * random[AjarLodger](2, 5), "skeleton/melee", "skeleton/swing");
		SKEL I 8;
		Goto Prowl;
	Back:
		SKEL AABBCCDDEEFF 2 A_LodgerBack();
		Loop;
	Enter:
		SKEL AABB 2 A_LodgerSink();
		Loop;
	Pain:
		SKEL L 3 A_Pain();
		Goto Prowl;
	Death:
		SKEL LM 7;
		SKEL N 7 A_Scream();
		SKEL O 7 A_NoBlocking();
		SKEL P 7;
		SKEL Q -1;
		Stop;
	}

	override void Tick()
	{
		TimesLaw();
		Super.Tick();
		if (!inside && !sinking && health > 0 && alpha < SHADE) alpha = min(SHADE, alpha + 0.05);
		if (!eyes) eyes = Spawn("AjarLodgerEyes", pos);
		bool knocking = inside && hole && InStateSequence(CurState, FindState("Knock"));
		let cam = players[consoleplayer].camera;
		if (noEyes || health <= 0 || (inside && !knocking) || !cam)
		{
			eyes.bInvisible = true;
			return;
		}
		// in the frame they sit just inside its mouth; out, at the front of
		// the head, and they show only while it faces you: on a head seen
		// from the side a pair of eyes looks stuck on
		Vector2 at = pos.xy + AngleToVector(angle, 6);
		if (knocking)
		{
			Line l = Handler() ? Handler().FindLine(hole.args[0]) : null;
			if (l) at = Front(l, 2);
		}
		eyes.SetOrigin((at, pos.z + EYE_Z), !eyes.bInvisible);
		eyes.bInvisible = !knocking && abs(DeltaAngle(angle, AngleTo(cam))) > 50;
		eyes.alpha = knocking ? 1.0 : clamp(alpha / SHADE, 0.0, 1.0);
	}

	override void OnDestroy()
	{
		if (eyes) eyes.Destroy();
		Super.OnDestroy();
	}

	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		A_SetRenderStyle(SHADE, STYLE_TranslucentStencil);       // has no name as a property
		GoInside(70);
	}

	void GoInside(int tics)
	{
		inside = true;
		wait = tics;
		hole = null;
		target = null;
		sinking = false;
		bInvisible = true;
		bSolid = false;
		bShootable = false;
		A_RemoveLight('knock');
	}

	Vector2 FrontOf(AjarFrame f)
	{
		Line l = Handler().FindLine(f.args[0]);
		return l ? Front(l, REACH) : f.pos.xy;
	}

	// inside: wait, then pick an empty frame the player can see
	void A_LodgerWait()
	{
		if (!inside) { SetStateLabel("Prowl"); return; }
		wait -= 5;
		let p = players[consoleplayer].mo;
		if (wait > 0 || !Handler() || !p || p.health <= 0) return;
		if (args[0] && !awake)
		{
			if ((p.pos.xy - SpawnPoint.xy).Length() > args[0]) return;
			awake = true;
		}
		if (!spot) spot = Spawn("AjarLure", pos);

		Array<AjarFrame> holes;
		let fi = ThinkerIterator.Create("AjarFrame");
		AjarFrame f;
		while (f = AjarFrame(fi.Next()))
		{
			if (f.door || !Lets(f)) continue;
			Vector2 at = FrontOf(f);
			double d = (at - p.pos.xy).Length();
			if (d < 96 || d > 1024) continue;
			spot.SetOrigin((at, f.pos.z), false);
			if (!p.CheckSight(spot)) continue;
			if (Flooded(f)) { waterSkips++; continue; }   // (nothing to see: no line said)
			holes.Push(f);
		}
		if (!holes.Size()) { wait = 35; return; }
		hole = holes[random[AjarLodger](0, holes.Size() - 1)];
		SetOrigin((FrontOf(hole), hole.pos.z), false);
		angle = AngleTo(p);
		SetStateLabel("Knock");
	}

	void A_LodgerKnock()
	{
		A_StartSound("misc/chat2", CHAN_BODY, 0, 1.0, ATTN_NORM);
		if (Handler()) Handler().LodgerKnocks();
		A_AttachLight('knock', DynamicLight.PulseLight, 0xD8FFD0, 24, 72, 0, (0, 0, 48), 0.4);
	}

	void A_LodgerEmerge()
	{
		A_RemoveLight('knock');
		// plugged while it was knocking, or flooded, or somebody is standing in the way
		if (hole && !hole.door && Flooded(hole)) { ShutByWater(); GoInside(70); return; }
		if (!hole || hole.door || !TestMobjLocation()) { GoInside(70); return; }
		inside = false;
		alpha = 0.05;                            // Tick thickens it as it steps out
		bInvisible = false;
		bSolid = true;
		bShootable = true;
		steps = 0;
		hurtAt = health - 20;
		target = players[consoleplayer].mo;
		A_StartSound(SeeSound, CHAN_VOICE);
		SetStateLabel("Prowl");
	}

	// the nearest empty frame it can walk to (with no water standing in it: the nearest one but for the water, if
	// there is one, is said once)
	AjarFrame WayBack()
	{
		AjarFrame best, wet;
		double bestDist = 1e9, wetDist = 1e9;
		let fi = ThinkerIterator.Create("AjarFrame");
		AjarFrame f;
		while (f = AjarFrame(fi.Next()))
		{
			double d = Distance2D(f);
			if (f.door || !Lets(f) || (d >= bestDist && d >= wetDist) || !CanReach(FrontOf(f))) continue;
			if (Flooded(f)) { if (d < wetDist) { wet = f; wetDist = d; } }
			else if (d < bestDist) { best = f; bestDist = d; }
		}
		if (wet && wetDist < bestDist) ShutByWater();
		if (best) CanReach(FrontOf(best));       // leaves the marker there
		return best;
	}

	void A_LodgerHunt()
	{
		let p = players[consoleplayer].mo;
		sinking = false;
		if (++steps > OUT_STEPS || health <= hurtAt)
		{
			hole = WayBack();
			if (hole) { steps = 0; SetStateLabel("Back"); return; }
			// every frame in reach is plugged (or flooded): it is shut out, and stays out
			steps = OUT_STEPS - 10;
			hurtAt = -1000;
		}
		if (p) target = p;
		A_Chase("Melee", null);
	}

	void A_LodgerBack()
	{
		bool wet = hole && !hole.door && Flooded(hole);
		if (wet) ShutByWater();
		if (!hole || hole.door || wet || ++steps > PATIENCE)
		{
			steps = 0;
			hurtAt = health - 20;
			SetStateLabel("Prowl");
			return;
		}
		if (Distance2D(spot) < 40)
		{
			A_StartSound("misc/chat2", CHAN_BODY);
			sinking = true;
			SetStateLabel("Enter");
			return;
		}
		StepToSpot();
	}

	// at the frame: fade into it
	void A_LodgerSink()
	{
		bool wet = hole && !hole.door && Flooded(hole);
		if (wet) ShutByWater();
		if (!hole || hole.door || wet) { sinking = false; SetStateLabel("Prowl"); return; }   // plugged (or flooded) at the last moment
		alpha -= 0.15;
		if (alpha > 0.05) return;
		GoInside(random[AjarLodger](60, 130));
		SetStateLabel("Spawn");
	}
}

// The door on a thief's back: a door's sprite, three quarters of its size,
// that turns to face you as the thief's own sprite does.
class AjarThiefPack : Actor
{
	Default
	{
		+NOINTERACTION
		+NOBLOCKMAP
		Scale 0.72;
	}
	States
	{
	Spawn:
		AJD1 A -1;
		Stop;
	}
}

class AjarLodgerEyes : Actor
{
	Default
	{
		+NOINTERACTION
		+NOBLOCKMAP
		+BRIGHT
		RenderStyle "Translucent";
	}
	States
	{
	Spawn:
		AJLE A -1;
		Stop;
	}
}

// --- ordinary Doom monsters and doors ------------------------------------
// Doom's monsters neither see nor chase through a hung door. Every one of
// them carries an AjarSense. While its monster has no straight view of the
// player but can see them through a door, the monster is given a lure to
// chase instead: an unseen marker standing where the player appears to be,
// beyond the door. Walking at it takes the monster through the door, where
// it sees the real player and goes back to normal.
class AjarLure : Actor
{
	Default
	{
		Health 1000;
		// Not +INVISIBLE: monsters refuse to chase invisible targets. It has no sprite.
		+NOBLOCKMAP +NOGRAVITY +SHOOTABLE +NODAMAGE +NOTARGET
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}
}

class AjarSense : Inventory
{
	Actor lure;
	int turn;           // 1 to 4: the tic of four it looks on (DoEffect)
	Line via;           // the door it is making for
	int viaUntil;       // ...and until when, if it does not see you through it again
	Vector2 viaImg;     // where you appeared through it
	bool viaStraight;   // it can walk straight at that, through the opening
	Vector3 lastPos;
	bool muted;         // it is after its lure, and must not attack it
	double ownRange;    // its melee range, kept while muted
	// Dogged (MAP16's weighbridge sets it on its barons; off for every other
	// monster): seeing the player straight does not make it give up the door
	// it is making for while the player stands where it cannot simply walk
	// (their floors more than 24 apart: a baron on a gallery, the player on
	// the floor below). Once through the door it is like any other.
	bool dogged;
	// Coming out of an opening (Crossed, GiveUp): the portal line it walks
	// away from, and until when at the most.
	Line outOf;
	int outUntil;
	Vector2 tickPos;    // where it was last tic (Crossed)
	bool tickPosSet;
	int stuckTics;      // in an opening and making no way (GiveUp)
	double nearest;
	int noDoorUntil;    // it gave a door up: no door before then
	bool held;          // waiting in front of a door (its speed is 0 meanwhile)
	double ownSpeed;

	// An opening is 64 wide and as high as a door. In MAP26 (Wide) every door, far side and frame is 128 wide and
	// at least 112 high (the hub's gates 124, the arena's frames 120, the rest 128; A's frame, 96, is the one lower):
	// a cyberdemon (80 by 110), a mancubus (96 by 64) and an arachnotron (128 by 64) fit.
	bool Fits() { return Wide() ? owner.radius <= 64 && owner.height <= 112 : owner.radius <= 31 && owner.height <= 96; }

	// MAP26's rules (PLAN.md, "MAP26 "Any Door Will Do": the first version, as decided"), for that level alone:
	// - Wide: its doors are 128 wide (Fits);
	// - DoomEyes: a monster that has never woken is not woken by door sight alone. Through a door it sees as Doom's
	//   monsters see: in front of it (within 90 degrees of its facing), within 64 (Doom's MELEERANGE) all round, or
	//   all round once it has heard a shot (LastHeard, its sector's sound target). Once awake (everWoken: it has had
	//   a target) it is Ajar's monster as everywhere.
	// - LeadsToMonsters: a monster whose target is another monster, seen through a door and not straight, is led to
	//   it through the door as to the player (its prey); through, it fights it there. (Doom's chase walks at where
	//   the other really is, and its sight does not look through a door: the eight doors lab, MODE=6.) `leadOff`: the
	//   MAP26 test switches it off to measure what Doom's own rules do (Map26.leadOff; map26.zs, MODE=4).
	static bool Wide() { return level.mapname ~== "MAP26"; }
	static bool DoomEyes() { return level.mapname ~== "MAP26"; }
	static bool LeadsToMonsters()
	{
		if (!(level.mapname ~== "MAP26")) return false;
		let m = Map26.Get();
		return !(m && m.leadOff);
	}
	// - MAP27 (map27.zs, Map27.KeepsIn): a monster in The Chasm is not led through any door (its tenants stay in it;
	//   its door's far side and the far doorway block monsters too).
	// - Leashed (MAP26's second version, the leash: doomlab.zs, AjarDoomLab.Leash): a monster is not led through a
	//   keyed gate of the hub, nor through the far side of a door hung in one: what is behind a key door stays behind
	//   it while the player holds it open. `leashLead` (Map26, set by the test only, MODE=7) lets it be led, to
	//   measure what Ajar's rules alone do.
	static bool Leashed(Line l)
	{
		if (!l || !AjarDoomLab.Leash()) return false;
		let m = Map26.Get();
		if (m && m.leashLead) return false;
		Line d = l.getPortalDestination();
		return AjarDoomLab.LeashedLine(l.GetID(0)) || (d && AjarDoomLab.LeashedLine(d.GetID(0)));
	}
	bool everWoken;
	Actor prey;                     // the monster it is after through a door (LeadsToMonsters)
	Actor Quarry(Actor p) { return prey && prey.health > 0 ? prey : (p && p.health > 0 ? p : null); }
	bool InView(Vector2 img)
	{
		if ((img - owner.pos.xy).Length() <= 64) return true;
		if (owner.LastHeard || (owner.CurSector && owner.CurSector.SoundTarget)) return true;
		return abs(Actor.DeltaAngle(owner.angle, VectorAngle(img.x - owner.pos.x, img.y - owner.pos.y))) <= 90;
	}

	// The player has just left through the door at `l`. A monster that was
	// after them and can see that door goes the same way.
	void Follow(Line l, Actor p)
	{
		if (!owner || owner.health <= 0 || !Fits() || Leashed(l) || Map27.KeepsIn(owner)) return;
		if (owner.target != p && !(lure && owner.target == lure)) return;
		if (!lure) lure = Spawn("AjarLure", owner.pos);
		Vector2 n = (l.delta.y, -l.delta.x).Unit();
		Vector2 at = (l.v1.p + l.v2.p) / 2 + n * 24;
		lure.SetOrigin((at, l.frontsector.floorplane.ZAtPoint(at)), false);
		if (!owner.CheckSight(lure)) return;
		via = l;
		viaUntil = level.time + 1050;
		viaStraight = false;
	}

	override void DoEffect()
	{
		Super.DoEffect();
		if (!owner || owner.health <= 0) return;
		if (owner.target && !(lure && owner.target == lure)) everWoken = true;
		let p = players[consoleplayer].mo;
		Crossed(p);
		if (outOf)
		{
			Hold(false);
			Leave(p);
			return;
		}
		if (!turn)                              // its tic of the four: by turns (SpawnTime is 0 for all the map's own, and
		{                                       // until 2026-12-16 they all looked on the same one)
			let h = AjarHandler(EventHandler.Find("AjarHandler"));
			turn = 1 + (h ? h.senses++ % 4 : 0);
		}
		if (p && p.health > 0 && (level.time + turn) % 4 == 0) Look(p);
		if (lure && owner.target == lure && via) Steer(p);
		else Unmute();
	}

	// Four times a second: is there a door to make for?
	void Look(Actor p)
	{
		bool luring = lure && owner.target == lure;
		// Leave it alone while it is busy with anything else (another monster), but in MAP26 (LeadsToMonsters),
		// where that other one, a monster, is its prey: it is led to it as to the player.
		if (!luring)
		{
			if (owner.target && owner.target != p)
			{
				if (!(LeadsToMonsters() && owner.target.bIsMonster && owner.target.health > 0 && !(owner.target is "AjarLure"))) return;
				prey = owner.target;
			}
			else prey = null;
		}
		else if (!LeadsToMonsters()) prey = null;
		Actor q = Quarry(p);
		if (!q) return;

		// A jump since the last look means it has gone through a door.
		bool jumped = via && (owner.pos.xy - lastPos.xy).Length() > 96;
		lastPos = owner.pos;

		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) h.Now();
		bool trio = h && h.nowTrio;
		bool below = (dogged || trio) && abs(q.floorz - owner.floorz) > 24;     // seen, but not to be walked at (on a map with a Trio: trio.zs, T6)
		if (jumped || !Fits() || level.time < noDoorUntil || (owner.CheckSight(q) && !below)) via = null;
		else
		{
			bool seen;
			Vector2 img;
			Line src;
			[seen, img, src] = AjarSight.DoorImage(owner, q);
			if (!seen && everWoken && trio) [seen, img, src] = AjarTrio.Way(owner, q);     // by Trio links, one way each, once awake (trio.zs, T6)
			if (seen && (Leashed(src) || Map27.KeepsIn(owner))) seen = false;     // (MAP27: The Chasm's tenants stay in it, map27.zs)
			if (AjarHatchEye.Through(self, seen, src, img, q)) return;     // a hung hatch door: aimed through, never led (hatch.zs)
			// Having seen you through a door it keeps making for that door for
			// a while: the view through an opening is lost after a step or two.
			if (seen)
			{
				double ang;
				via = src;
				viaUntil = level.time + 1050;
				viaImg = img;
				viaStraight = AjarSight.ClearTo(owner, src, img, owner.radius, ang);
			}
			else
			{
				viaStraight = false;
				if (level.time > viaUntil) via = null;
			}
		}
		if (!via)
		{
			if (luring) owner.target = q;
			return;
		}
		bool idle = !owner.target;
		// MAP26: never woken, it sees through a door only what Doom's look would see (DoomEyes)
		if (idle && DoomEyes() && !everWoken && !InView(viaImg))
		{
			via = null;
			return;
		}
		if (!lure) lure = Spawn("AjarLure", owner.pos);
		owner.target = lure;
		Steer(p);
		// MAP26: led to a monster, Doom's chase may send it back to its spawn state, its target (the lure) still set:
		// there it stood for good (map26.zs MODE=4, 2026-12-01: three hell knights). It is sent on again.
		if (!idle && prey && LeadsToMonsters() && owner.SeeState && owner.InStateSequence(owner.CurState, owner.SpawnState))
			owner.SetState(owner.SeeState);
		if (idle && owner.SeeState)
		{
			// wake it as if it had seen the player (it needs its target first)
			owner.A_StartSound(owner.SeeSound, CHAN_VOICE);
			owner.SetState(owner.SeeState);
		}
	}

	// Every tic while it is making for a door: where its lure stands, and
	// the last steps into the opening.
	void Steer(Actor p)
	{
		Mute();
		// Far off, with a straight walk through the opening, the lure stands
		// where you appear. Otherwise (a slant, the view lost, or close to the
		// opening) it first stands square in front of the door, and goes
		// beyond it once the monster is about in line. Doom's chase walks in
		// eight directions and in whole steps, so it never lines up exactly:
		// in front of the opening the monster is put on the middle line (slid
		// there 2 units a tic, the last 16 at once), which a demon, 60 wide in
		// a 64 opening, needs to within 2 units, and a cacodemon, 62 wide, to
		// within 1.
		Vector2 mid = (via.v1.p + via.v2.p) / 2;
		Vector2 along = via.delta.Unit();
		Vector2 n = (along.y, -along.x);
		Vector2 off = owner.pos.xy - mid;
		if (off dot n < 0) n = -n;
		double side = off dot along;
		double ahead = off dot n;
		bool close = ahead < 160 && abs(side) < 24;     // (the waiting place below is in it)
		Vector2 to = viaImg;
		bool hold = false;
		if (!viaStraight || close)
		{
			// Someone standing just beyond the far opening (the player, as a
			// rule) would stop it half way: it waits, far enough off that one
			// already in the opening can back out past the mouth; and one
			// already in the opening backs out at once.
			bool room = !close || RoomBeyond(via, mid - n * (owner.radius + 8));
			if (!room && ahead < owner.radius + 12)
			{
				Back(p, false);
				return;
			}
			bool lined = abs(side) < 16 && ahead < 128 && room;
			to = lined ? mid - n * 40 : mid + n * (owner.radius + (room ? 28 : 96));
			// There it holds its place: Doom's chase, at its target, would
			// wander off in any direction (and through another door).
			hold = !room && (owner.pos.xy - to).Length() < 24;
			if (close && abs(side) > 0.25 && !(abs(side) < 16 && owner.TryMove(owner.pos.xy - along * side, 1)))
				owner.TryMove(owner.pos.xy - along * clamp(side, -2, 2), 1);
		}
		Hold(hold);
		// At the height of the opening's floor: a floating monster comes down
		// to it as it nears (Doom floats a monster towards its target's height).
		Vector2 at = mid + n * 8;
		lure.SetOrigin((to, level.PointInSector(at).floorplane.ZAtPoint(at)), false);
		GiveUp(p, ahead);
	}

	// While it makes for a door or comes out of one it cannot attack (its
	// lure would be bitten or shot; and it must not stop in an opening).
	void Mute()
	{
		if (!muted)
		{
			muted = true;
			ownRange = owner.meleerange;
		}
		owner.meleerange = -10000;      // never in reach
		owner.reactiontime = 4;         // never ready to shoot
		owner.bJustHit = false;         // nor shooting back at once
		if (owner.SeeState && ((owner.MeleeState && owner.InStateSequence(owner.CurState, owner.MeleeState))
			|| (owner.MissileState && owner.InStateSequence(owner.CurState, owner.MissileState))))
			owner.SetState(owner.SeeState);
	}

	void Unmute()
	{
		Hold(false);
		if (!muted) return;
		muted = false;
		owner.meleerange = ownRange;
		owner.reactiontime = 0;
	}

	// Is there room beyond the door `l` leads to for it to come out? A thing
	// standing in front of the far opening (as a rule the player, waiting by
	// the door) stops a monster with its middle across the line: the engine
	// will not move it through, and it stood in the opening, filling it.
	// (`past`: where it would stand once over the line; that place beyond.)
	bool RoomBeyond(Line l, Vector2 past)
	{
		Line d = l.getPortalDestination();
		if (!d) return true;
		Vector2 c = AjarSight.Through(l, d, past);
		double z = level.PointInSector(c).floorplane.ZAtPoint(c);
		let it = BlockThingsIterator.CreateFromPos(c.x, c.y, z, owner.height, owner.radius + 64, false);
		while (it.Next())
		{
			Actor a = it.thing;
			if (a == owner || !a.bSolid || a.health <= 0) continue;
			if (owner.bThruSpecies && a.GetSpecies() == owner.GetSpecies()) continue;      // it would pass through it (the flood's crowd at GREEN, flood.zs)
			double r = a.radius + owner.radius;
			if (abs(a.pos.x - c.x) < r && abs(a.pos.y - c.y) < r) return false;
		}
		return true;
	}

	// In the opening and making no way for a second (something came to stand
	// beyond the door after all, or it is caught on an edge): it gives that
	// door up for three seconds and backs out of the opening.
	void GiveUp(Actor p, double ahead)
	{
		if (ahead > owner.radius + 12 || ahead < nearest - 1)
		{
			nearest = ahead;
			stuckTics = 0;
			return;
		}
		if (++stuckTics >= 35) Back(p, true);
	}

	// Out of the opening of `via`, back where it came from. Stuck (`forget`):
	// no door for three seconds; kept out by someone beyond: it waits.
	void Back(Actor p, bool forget)
	{
		stuckTics = 0;
		outOf = via;
		outUntil = level.time + 70;
		if (!forget) return;
		via = null;
		noDoorUntil = level.time + 105;
		owner.target = Quarry(p);
	}

	void Hold(bool on)
	{
		if (on == held) return;
		held = on;
		if (on)
		{
			ownSpeed = owner.speed;
			owner.speed = 0;
		}
		else owner.speed = ownSpeed;
	}

	// The engine has just taken it through a door: from one side of a portal
	// line to the other in a tic. It turns the monster's angle and speed as
	// the door turns, but not the way its chase walks (movedir); through a
	// door that turns it (the clocked door, whose two frames face the same
	// way, turns it half round) its next step took it straight back, and back
	// again. Now it walks straight out of the far opening into the room.
	void Crossed(Actor p)
	{
		Vector2 was = tickPos;
		bool known = tickPosSet;
		tickPos = owner.pos.xy;
		tickPosSet = true;
		if (!known || (owner.pos.xy - was).Length() <= 96) return;
		Line dst = PortalBetween(was, owner.pos.xy);
		if (!dst) return;
		if (lure && owner.target == lure) owner.target = Quarry(p);
		via = null;
		lastPos = owner.pos;
		outOf = dst;
		outUntil = level.time + 105;
	}

	// The portal line it went into near `was`, if it came out of its far side near `now`: that far line.
	Line PortalBetween(Vector2 was, Vector2 now)
	{
		double reach = owner.radius + 32;
		let it = BlockLinesIterator.CreateFromPos((was, owner.pos.z), owner.height, reach);
		while (it.Next())
		{
			Line l = it.CurLine;
			if (!l.isLinePortal()) continue;
			Line d = l.getPortalDestination();
			if (d && DistTo(l, was) < reach && DistTo(d, now) < reach) return d;
		}
		return null;
	}

	static double DistTo(Line l, Vector2 p)
	{
		Vector2 w = p - l.v1.p;
		double u = clamp((w dot l.delta) / (l.delta dot l.delta), 0, 1);
		return (w - l.delta * u).Length();
	}

	// Out of the opening at `outOf`, straight away from the line, without
	// stopping to fight; then it is a Doom monster again. Someone in the way
	// is fought at once.
	void Leave(Actor p)
	{
		Vector2 mid = (outOf.v1.p + outOf.v2.p) / 2;
		Vector2 along = outOf.delta.Unit();
		Vector2 n = (along.y, -along.x);
		Vector2 off = owner.pos.xy - mid;
		if (off dot n < 0) n = -n;
		if (off dot n > owner.radius + 24 || abs(off dot along) > outOf.delta.Length() / 2 + owner.radius + 16
			|| level.time > outUntil)
		{
			outOf = null;
			Unmute();
			return;
		}
		Mute();
		owner.movedir = int(round(VectorAngle(n.x, n.y) / 45)) & 7;
		owner.movecount = max(owner.movecount, 2);
		if (!owner.TryMove(owner.pos.xy + n * 2, 1) && owner.BlockingMobj && owner.BlockingMobj.player)
		{
			outOf = null;
			Unmute();
		}
	}

	override void OnDestroy()
	{
		if (lure) lure.Destroy();
		Super.OnDestroy();
	}
}
