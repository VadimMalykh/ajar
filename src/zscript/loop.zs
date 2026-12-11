// The loop lab (map LOOP: tools/map_loop.py; the tests looptest.zs; PLAN.md, "The end's lab, as designed"): MAP30's end,
// with stand-ins for what is not the end itself.
//
//  1. Hall A (a stand-in for the old MAP01's hall): the flood (a lever, THE FLOOD, opens a shutter on a pen) drives him
//     through RED, which hangs in the old cell's frame OLD_FRAME and opens onto hall A's west wall (HALL_A_FAR).
//  2. In the old cell (and its frame's recess) he cannot fall below 1 health: the blow that would kill him there takes
//     him to the capsule instead, as a room of goes does (shut.zs GoesKilled): his shape left where he fell, the fog,
//     the red blend, health 50, held 35 tics (Rescue). Anywhere else he is simply dead.
//     RED taken off OLD_FRAME (his own USE, from the cell): whatever stands in the opening is first set clear of it on
//     hall A's side (ClearOpening), the hall is shut out (Unhang's own doing) and the same frame opens onto the
//     capsule's door, the time door (OpenTimeDoor); no monster passes it (blockmonsters on its line).
//  3. In the capsule (Arrive): RED leaves his hands (the take sound) and leans in the watched cell; RED's far side is
//     MAP01's hall's west wall (201, far_id(RED)) from now on. After a second a figure in the marine's own sprites
//     stands on the watched cell's start spot facing north, walks to RED, takes it (the real RED, by script; carried
//     upright at its left side, LoopPack), hangs it in WATCH_FRAME (it opens onto MAP01's hall), pauses, walks
//     out through it and 176 on into the hall, turns south there (towards the hall's frame, where MAP01's runner
//     leads) and walks out of the doorway's view; only when no eye place in the capsule sees any of it, and 32 on, it
//     is gone (SceneTick; looptest.zs proves it). Then the capsule's door opens. The capsule is as MAP31's boxes, 64
//     over the watched cell, its glass 224 south of the cell's open south side (map_loop.py). While he watches his
//     weapon is put away (lowered as the game lowers it, none drawn, nothing fired) and when the capsule's door opens,
//     or he is out of the capsule, the same weapon comes up again (WeaponAway, WeaponBack).
//  4. Out of it, into the night room's west end (the room 1600 long). Once he is in the room (48 past its west end) the
//     capsule's door shuts behind him and RED is taken out of WATCH_FRAME and leant in the true cell at MAP01's
//     RED_LEANS (GoneOut).
//     The east end's mouth (NIGHT_MOUTH) is a line portal onto a plain piece of the true cell's south wall (CELL_SOUTH).
//     That piece is two-sided, brick on both sides, with a nook behind it (map_loop.py): one-sided, it held whoever came
//     through at a walk, his box still over the wall. Once he is clear of it, it is a wall to everything (ShutSouth).
//  5. He takes RED and hangs it in frame 101 himself (the ordinary USE): MAP01's hall as MAP01 begins.
//  6. Across RED's line into the hall he walks on; from the tic he crosses he cannot be killed (bBuddha while RED hangs
//     in frame 101 and he is in the hall; cleared if he goes back into the cell, where nothing happens). 192 past RED's
//     far side (straight out from the hall's west wall): everything held (the player and the level frozen), THE END as
//     MAP31's reel shows it (time.zs RenderOverlay: BigFont, gold, at 360 of 400), and two seconds on the level is
//     left (End).
// Nothing is said on screen but THE END.

// The figure the capsule shows: the Doom guy as MAP01 begins (the player's own sprites and colours). Not solid, not
// shot, never a monster's target.
class LoopFigure : Actor
{
	Default { Radius 16; Height 56; -SOLID +NOBLOOD +DONTTHRUST +NOTARGET }
	States { Spawn: PLAY A -1; Stop; }
}

// RED while the figure carries it: upright at its left side, as a man carries a door under his arm; a flat panel along
// its way, drawn as a leaning door is (AjarDoor: +WALLSPRITE, AJD1), a little smaller, its foot a little off the floor.
class LoopPack : Actor
{
	Default { +NOINTERACTION +NOBLOCKMAP +WALLSPRITE Scale 0.68; }
	States { Spawn: AJD1 A -1; Stop; }
}

class AjarLoop : EventHandler
{
	// as tools/map_loop.py has them
	const OLD_FRAME = 111;
	const WATCH_FRAME = 112;
	const TRUE_FRAME = 101;
	const RED_FAR = 201;            // far_id(RED): RED's far side in MAP01's hall
	const HALL_A_FAR = 2681;        // RED's far side in hall A, until the capsule
	const CAPSULE_DOOR = 2682;
	const NIGHT_WEST = 2683;
	const NIGHT_MOUTH = 2684;
	const CELL_SOUTH = 2685;
	const FLOOD_TAG = 2686;         // the shutter's sector (the lever in hall A)
	const TIME_TEX = "AJDR10";
	const RED_TEX = "AJDR1";
	const OLD_DX = 2000;            // the old cell, off MAP01's
	const OLD_DY = 4000;
	const W_DX = 4000;              // the watched cell, off MAP01's
	const NX = 6000;                // the night room's south-west corner
	const NY = -2400;
	const NIGHT_LEN = 1600;         // the night room's length
	const GI = -1740;               // the capsule's north wall (its glass's capsule side)
	const RED_X = 48;               // MAP01's RED_LEANS
	const RED_Y = -1258;
	const RED_ANGLE = 270;
	const RESCUE_HEALTH = 50;
	const STAND_TICS = 35;
	const SPEED = 4.0;              // the figure's walk, a tic
	const PACK_SIDE = 14;           // RED carried this far to its left
	const STRAIGHT = 234;           // walked from the frame before it turns: 176 into MAP01's hall
	const TURN = 15.0;              // its turn to the south, a tic
	const WALK_GONE = 368;          // walked when it is gone: out of every eye's view at 336 (looptest.zs), and 32 on
	const STEP_ON = 192;            // THE END this far into MAP01's hall, from its west wall (RED's far side)
	const END_TICS = 70;            // THE END held this long, then the level is left

	enum Phases { BEFORE, CAPSULE, NIGHT, HUNG, ENDED }

	AjarHandler h;
	AjarDoor red;
	int phase;
	bool timeDoor;                  // OLD_FRAME open onto the capsule's door
	int timeDoorAt;                 // the level's tic it opened (0: never)
	int cleared;                    // things set clear of the opening when RED came down
	bool rescued;
	int rescuedAt;
	Vector3 fellAt;
	Actor snatch;
	int stand;
	int arrivedAt;
	// the scene: tics since he came into the capsule, the figure's step and the scene's tic each step began
	int scene, step, stepT;
	Array<int> stepAt;
	LoopFigure fig;
	LoopPack pack;
	bool packOn, figGone;
	Vector3 figLast;                // where the figure was when it was gone
	double walked;
	int blocked;
	bool capsuleOpen;
	int capsuleOpenAt, outAt, hungAt, endAt, endT;
	string caption;
	bool hold;                      // the scene held where it is (looptest.zs's pictures only)
	Weapon putAway;                 // his weapon, put away while he watches (Arrive), brought up again after
	bool weaponDown;
	int weaponDownAt, weaponBackAt;
	bool southShut;                 // CELL_SOUTH a wall to everything (he is clear of it)
	int southShutAt;

	// --- places ----------------------------------------------------------------------------------------------------
	static bool InOld(Vector2 p) { return p.x >= OLD_DX && p.x <= OLD_DX + 256 && p.y >= OLD_DY - 1500 && p.y <= OLD_DY - 1228; }
	static bool InCapsule(Vector2 p) { return p.x >= W_DX + 16 && p.x <= W_DX + 240 && p.y >= GI - 256 && p.y <= GI; }
	static bool InNight(Vector2 p) { return p.x >= NX - 64 && p.x <= NX + NIGHT_LEN + 64 && p.y >= NY && p.y <= NY + 256; }
	static bool InTrueCell(Vector2 p) { return p.x >= 0 && p.x <= 256 && p.y >= -1500 && p.y <= -1180; }
	static bool InHallF(Vector2 p) { return p.x >= -64 && p.x <= 1280 && p.y >= -100 && p.y <= 832; }
	static bool InHallA(Vector2 p) { return p.x >= -64 && p.x <= 784 && p.y >= 2000 && p.y <= 2640; }
	static Vector2 W(double x, double y) { return (x + W_DX, y); }

	// --- the level -------------------------------------------------------------------------------------------------
	override void WorldLoaded(WorldEvent e)
	{
		if (e.IsSaveGame) return;
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		red = h.DoorOf(1);
		h.Link(RED_FAR, 0, RED_TEX);                        // MAP01's far side of RED: shut until RED hangs in a frame with it
		h.Link(CAPSULE_DOOR, 0, TIME_TEX);                  // the capsule's door, shut
		h.Link(NIGHT_WEST, 0, TIME_TEX);
		h.Link(NIGHT_MOUTH, CELL_SOUTH, "AJFRAME");         // the mouth, open onto the cell's south wall for good
		scene = -1;
	}

	override void WorldTick()
	{
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!mo || !h || !red) return;
		if (stand && --stand == 0) mo.player.cheats &= ~CF_FROZEN;
		if (phase == BEFORE)
		{
			// C: the rescue, in the old cell alone
			bool inOld = InOld(mo.pos.xy) && mo.health > 0;
			mo.bBuddha = inOld;
			if (inOld && mo.health <= 1) Rescue(mo);
		}
		if (phase == BEFORE)
		{
			// D: RED off the frame opens the time door in it; hung again, it is RED's way to hall A again (Hang's)
			AjarFrame of = h.FindFrame(OLD_FRAME);
			if (!of.door && !timeDoor) OpenTimeDoor();
			else if (of.door && timeDoor) { timeDoor = false; Monsters(OLD_FRAME, false); }
			if (InCapsule(mo.pos.xy)) Arrive(mo);
		}
		if (weaponDown)
		{
			// down while he watches; up again once the capsule's door is open or he is out of the capsule (a test's pose)
			if (phase == CAPSULE && !capsuleOpen && InCapsule(mo.pos.xy) && mo.health > 0) KeepDown(mo);
			else WeaponBack(mo);
		}
		if (phase == CAPSULE)
		{
			SceneTick(mo);
			if (capsuleOpen && InNight(mo.pos.xy) && mo.pos.x >= NX + 48) GoneOut();
		}
		// T1: the mouth's target is two-sided (map_loop.py), for his box to come out of it; once he is clear, a wall
		if (!southShut && InTrueCell(mo.pos.xy) && mo.pos.y >= -1500 + mo.radius + 1) ShutSouth();
		if (phase == NIGHT && red.frame && red.frame.args[0] == TRUE_FRAME) { phase = HUNG; hungAt = level.maptime; }
		if (phase == HUNG && !red.frame) { phase = NIGHT; mo.bBuddha = false; }      // taken down again
		if (phase == HUNG)
		{
			// H: through RED into the hall he cannot be killed; back in the cell he is as before
			if (InHallF(mo.pos.xy)) mo.bBuddha = true;
			else if (InTrueCell(mo.pos.xy)) mo.bBuddha = false;
			if (InHallF(mo.pos.xy) && mo.pos.x >= STEP_ON) End(mo);
		}
		if (phase == ENDED && ++endT == END_TICS)
		{
			level.SetFrozen(false);
			mo.player.cheats &= ~CF_TOTALLYFROZEN;
			level.ExitLevel(0, false);
		}
	}

	// --- C: killed in the old cell -----------------------------------------------------------------------------------
	void Rescue(PlayerPawn mo)
	{
		Line l = h.FindLine(CAPSULE_DOOR);
		fellAt = mo.pos;
		snatch = Actor.Spawn("AjarSnatch", mo.pos);
		if (snatch) { snatch.angle = mo.angle; snatch.translation = mo.translation; snatch.sprite = mo.sprite; snatch.frame = mo.frame; snatch.vel.z = 1; }
		Actor.Spawn("TeleportFog", mo.pos, ALLOW_REPLACE);
		Vector2 n = (l.delta.y, -l.delta.x).Unit();
		Vector2 p = (l.v1.p + l.v2.p) / 2 + n * 40;
		mo.SetOrigin((p, l.frontsector.floorplane.ZAtPoint(p)), false);
		mo.angle = VectorAngle(n.x, n.y);
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		mo.health = mo.player.health = RESCUE_HEALTH;
		mo.bBuddha = false;
		mo.A_SetBlend("ff2010", 1.0, 40);
		mo.A_StartSound("misc/teleport", CHAN_AUTO);
		stand = STAND_TICS;
		mo.player.cheats |= CF_FROZEN;
		rescued = true;
		rescuedAt = level.maptime;
		Arrive(mo);
	}

	// --- D: RED off the frame ----------------------------------------------------------------------------------------
	void Monsters(int id, bool barred)
	{
		Line l = h.FindLine(id);
		if (!l) return;
		if (barred) l.flags |= Line.ML_BLOCKMONSTERS;
		else l.flags &= ~Line.ML_BLOCKMONSTERS;
	}

	// Does a's box cross l? Also how far its middle is along l and in front of it, and its reach across it.
	static bool, double, double, double Across(Actor a, Line l)
	{
		Vector2 dir = l.delta.Unit(), n = (dir.y, -dir.x);
		Vector2 rel = a.pos.xy - l.v1.p;
		double along = rel dot dir, d = rel dot n, reach = a.radius * (abs(n.x) + abs(n.y));
		bool on = along > -a.radius && along < l.delta.Length() + a.radius && abs(d) < reach;
		return on, along, d, reach;
	}

	// Whatever stands in the opening (its box over OLD_FRAME's line, or over hall A's far side) is set clear of it on
	// hall A's side: what is over the frame's line goes through, as it would have on its next step, to where the far
	// side puts it, clear of that line.
	void ClearOpening()
	{
		Line lf = h.FindLine(OLD_FRAME), la = h.FindLine(HALL_A_FAR);
		if (!lf || !la) return;
		Vector2 na = (la.delta.y, -la.delta.x).Unit();
		double turn = VectorAngle(-la.delta.x, -la.delta.y) - VectorAngle(lf.delta.x, lf.delta.y);
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		Array<Actor> them;
		while (a = Actor(it.Next())) if (!a.player && (a.bSolid || a.bShootable) && !a.bNoBlockmap && a.health > 0) them.Push(a);
		for (int i = 0; i < them.Size(); i++)
		{
			a = them[i];
			bool on;
			double along, d, reach;
			[on, along, d, reach] = Across(a, lf);
			if (on)
			{
				double u = along / lf.delta.Length();
				Vector2 q = la.v2.p - la.delta * u + na * (reach + 1);
				a.SetOrigin((q, la.frontsector.floorplane.ZAtPoint(q)), false);
				a.angle += turn;
				a.vel.xy = Actor.RotateVector(a.vel.xy, turn);
				Settle(a, na);
				cleared++;
				continue;
			}
			[on, along, d, reach] = Across(a, la);
			if (on)
			{
				a.SetOrigin((a.pos.xy + na * (reach + 1 - d), a.pos.z), false);
				Settle(a, na);
				cleared++;
			}
		}
	}

	// on into hall A until it stands clear of whatever else is there (another thing set clear the same way)
	static void Settle(Actor a, Vector2 na)
	{
		for (int k = 0; k < 16 && !a.TestMobjLocation(); k++) a.SetOrigin((a.pos.xy + na * 8, a.pos.z), false);
		a.ClearInterpolation();
	}

	void OpenTimeDoor()
	{
		ClearOpening();
		h.Link(OLD_FRAME, CAPSULE_DOOR, "AJFRAME");
		Monsters(OLD_FRAME, true);
		timeDoor = true;
		timeDoorAt = level.maptime;
	}

	// --- E: the capsule ----------------------------------------------------------------------------------------------
	void Arrive(PlayerPawn mo)
	{
		phase = CAPSULE;
		arrivedAt = level.maptime;
		WeaponAway(mo);
		mo.bBuddha = false;
		// the time door shuts behind him: what is in the old cell stays there
		if (timeDoor) { h.Link(OLD_FRAME, 0, "AJFRAME"); Monsters(OLD_FRAME, false); timeDoor = false; }
		// RED leaves his hands (or the frame it was left in) and leans in the watched cell, where the figure finds it
		if (h.carried == red) { h.carried = null; h.PlayTake(mo); }
		else if (red.frame) h.Unhang(red.frame);
		red.carried = true;
		red.args[0] = RED_FAR;          // its other far side, for the rest of the map
		Lean(W(RED_X, RED_Y));
		scene = 0;
		step = 0;
		stepT = 0;
		stepAt.Clear();
	}

	// --- his weapon while he watches: the engine's own switch to no weapon (PendingWeapon null: the weapon lowers, and
	// BringUpWeapon then has none to raise), and back (BringUpWeapon with the one he had)
	void WeaponAway(PlayerPawn mo)
	{
		if (!weaponDown)
		{
			let p = mo.player;
			putAway = (p.PendingWeapon && p.PendingWeapon != WP_NOCHANGE) ? p.PendingWeapon : p.ReadyWeapon;
			weaponDown = true;
			weaponDownAt = level.maptime;
		}
		KeepDown(mo);
	}

	void KeepDown(PlayerPawn mo)
	{
		let p = mo.player;
		if (p.ReadyWeapon || (p.PendingWeapon && p.PendingWeapon != WP_NOCHANGE)) p.PendingWeapon = null;     // a weapon key pressed: down again
	}

	void WeaponBack(PlayerPawn mo)
	{
		let p = mo.player;
		weaponDown = false;
		weaponBackAt = level.maptime;
		if (!putAway || putAway.Owner != mo) return;
		p.PendingWeapon = putAway;
		if (!p.ReadyWeapon) mo.BringUpWeapon();
	}

	void Lean(Vector2 p)
	{
		red.carried = false;
		red.SetOrigin((p, level.PointInSector(p).floorplane.ZAtPoint(p)), false);
		red.angle = RED_ANGLE;
		red.ClearInterpolation();
		red.Show();
	}

	void Next() { step++; stepT = 0; stepAt.Push(scene); }

	void SceneTick(PlayerPawn mo)
	{
		if (hold) return;
		scene++;
		stepT++;
		bool moving = false;
		switch (step)
		{
		case 0:     // about a second after he came
			if (stepT >= 35) { Appear(mo); Next(); }
			break;
		case 1:     // the Doom guy on the cell's start spot, facing north
			if (stepT >= 30) Next();
			break;
		case 2:     // to where RED leans
			moving = true;
			if (WalkTo(W(60, -1294))) Next();
			break;
		case 3:     // takes it
			fig.angle = 90;
			if (stepT >= 10) { TakeRed(); Next(); }
			break;
		case 4:     // with it on his back to the frame
			moving = stepT > 16;
			if (moving && WalkTo(W(128, -1290))) Next();
			break;
		case 5:
			moving = true;
			if (WalkTo(W(128, -1270))) Next();
			break;
		case 6:     // hangs it
			fig.angle = 90;
			if (stepT >= 8) { HangRed(); Next(); }
			break;
		case 7:     // pauses
			if (stepT >= 40) { walked = 0; Next(); }
			break;
		case 8:     // out through it, on into the hall, and aside out of the doorway's view
			moving = true;
			if (walked >= STRAIGHT && InHallF(fig.pos.xy)) fig.angle += clamp(Actor.DeltaAngle(fig.angle, 270), -TURN, TURN);
			if (Forward(WALK_GONE)) { Gone(); Next(); }
			break;
		case 9:     // then the capsule's door opens
			if (stepT >= 20) { OpenCapsule(); Next(); }
			break;
		}
		if (fig)
		{
			fig.frame = moving ? (scene / 5) % 4 : 0;
			if (pack)
			{
				pack.bInvisible = !packOn;
				pack.SetOrigin((fig.pos.xy + Actor.AngleToVector(fig.angle + 90, PACK_SIDE), fig.pos.z + 3), true);
				pack.angle = fig.angle + 90;      // the panel along its way
			}
		}
	}

	void Appear(PlayerPawn mo)
	{
		Vector2 p = W(128, -1420);
		fig = LoopFigure(Actor.Spawn("LoopFigure", (p, 0)));
		fig.angle = 90;
		fig.translation = mo.translation;
		pack = LoopPack(Actor.Spawn("LoopPack", (p, 6)));
		pack.bInvisible = true;
		packOn = false;
	}

	// a step of the walk to p; true there
	bool WalkTo(Vector2 p)
	{
		Vector2 d = p - fig.pos.xy;
		if (d.Length() <= SPEED) { fig.TryMove(p, false); return true; }
		fig.angle = VectorAngle(d.x, d.y);
		if (!fig.TryMove(fig.pos.xy + d.Unit() * SPEED, false)) blocked++;
		return false;
	}

	// a step straight on (through a portal as anything walks through one); true when `far` has been walked. Refused (it
	// is not solid, but a line may be), it is set there all the same in MAP01's hall (the free floor south of the runner)
	bool Forward(double far)
	{
		Vector2 to = fig.pos.xy + Actor.AngleToVector(fig.angle, SPEED);
		if (!fig.TryMove(to, false))
		{
			blocked++;
			if (!InHallF(fig.pos.xy)) return blocked > 10;
			fig.SetOrigin((to, fig.pos.z), true);
		}
		walked += SPEED;
		return walked >= far;
	}

	void TakeRed()
	{
		red.carried = true;
		red.Hide();
		packOn = true;
		h.PlayTake(fig);
	}

	void HangRed()
	{
		packOn = false;
		red.args[0] = RED_FAR;
		h.Hang(red, h.FindFrame(WATCH_FRAME));
		h.PlaySet(fig);
	}

	void Gone()
	{
		if (fig) figLast = fig.pos;
		if (pack) pack.Destroy();
		if (fig) fig.Destroy();
		figGone = true;
	}

	void OpenCapsule()
	{
		h.Link(CAPSULE_DOOR, NIGHT_WEST, TIME_TEX);
		h.Link(NIGHT_WEST, CAPSULE_DOOR, TIME_TEX);
		capsuleOpen = true;
		capsuleOpenAt = level.maptime;
	}

	// --- G: out of the capsule into the night room ------------------------------------------------------------------
	void GoneOut()
	{
		phase = NIGHT;
		outAt = level.maptime;
		h.Link(CAPSULE_DOOR, 0, TIME_TEX);
		h.Link(NIGHT_WEST, 0, TIME_TEX);
		capsuleOpen = false;
		if (red.frame) h.Unhang(red.frame);
		Lean((RED_X, RED_Y));
	}

	void ShutSouth()
	{
		Line l = h.FindLine(CELL_SOUTH);
		if (l) l.flags |= Line.ML_BLOCKING | Line.ML_BLOCKEVERYTHING | Line.ML_SOUNDBLOCK;
		southShut = true;
		southShutAt = level.maptime;
	}

	// --- H: the step -------------------------------------------------------------------------------------------------
	void End(PlayerPawn mo)
	{
		phase = ENDED;
		endAt = level.maptime;
		endT = 0;
		mo.player.cheats |= CF_TOTALLYFROZEN;
		mo.vel = (0, 0, 0);
		level.SetFrozen(true);
		caption = "THE END";
	}

	override void RenderOverlay(RenderEvent e)
	{
		if (caption == "") return;
		Screen.DrawText(BigFont, Font.CR_GOLD, 320 - BigFont.StringWidth(caption) / 2, 360, caption, DTA_VirtualWidth, 640, DTA_VirtualHeight, 400);
	}
}
