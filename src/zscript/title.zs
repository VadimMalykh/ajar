// The title and the menus (AJAR_TITLE; tools/gfx_title.py, tools/map_title.py).
//
// Compiled always, but nothing here does anything unless the switch is on: AjarTitleHandler is named only in
// the title map's own mapinfo block, the camera and the spot only stand on that map (DoomEdNums 20200 and
// 20201 are given in the same generated mapinfo), and AjarMenuDelegate is gameinfo's MenuDelegateClass only
// in a build with the switch on. With the switch off the game keeps GZDoom's own (DoomMenuDelegate).

// The title map's camera. args: [0] sway, units across its view; [1] the period, seconds; [2] the tid of
// an AjarTitleSpot to glide to and back instead; [3] its pitch, degrees down; [4] (when not 0) it glides
// straight ahead instead, that many units a second, for good, through any line portal on its way
// (AjarTitleHandler.Ahead).
class AjarTitleCamera : Actor
{
	Default
	{
		+NOINTERACTION +NOBLOCKMAP +NOGRAVITY +INVISIBLE +DONTSPLASH
		CameraHeight 0;
		Radius 1;
		Height 1;
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}
}

// Where a gliding camera goes (args[3]: the pitch it has there).
class AjarTitleSpot : AjarTitleCamera
{
}

class AjarTitleHandler : EventHandler
{
	AjarTitleCamera cam;
	Vector3 home;
	double homeAngle;
	ui bool opened;
	AjarTitleScene scene;           // look 1, the cell: the scene played when the title is left alone (below)
	ui Menu seenMenu;               // the menu and its item last seen (UiTick): a change is a key pressed in the menu
	ui int seenItem;
	ui int seenActive;
	ui int loggedAt;

	override void WorldLoaded(WorldEvent e)
	{
		let it = ThinkerIterator.Create("AjarTitleCamera");
		AjarTitleCamera c;
		while (c = AjarTitleCamera(it.Next()))
		{
			if (c is "AjarTitleSpot") c.pitch = c.args[3];
			else cam = c;
		}
		if (!cam) return;
		home = cam.pos;
		homeAngle = cam.angle;
		cam.pitch = cam.args[3];
		Look();
		scene = AjarTitleScene.Make(self);
	}

	void Look()
	{
		for (int i = 0; i < MAXPLAYERS; i++)
			if (playeringame[i] && players[i].camera != cam) players[i].camera = cam;
	}

	override void WorldTick()
	{
		if (!cam) return;
		Look();
		if (scene) scene.Tick();
		if (cam.args[4])
		{
			Ahead();
			return;
		}
		double period = max(1, cam.args[1]) * TICRATE;
		double t = level.maptime / period;
		if (cam.args[2])
		{
			let to = AjarTitleSpot(level.CreateActorIterator(cam.args[2], "AjarTitleSpot").Next());
			if (!to) return;
			double f = 0.5 - 0.5 * cos(360 * t);                 // there and back, easing at both ends
			cam.SetOrigin(home + (to.pos - home) * f, true);
			cam.angle = homeAngle + Actor.deltaangle(homeAngle, to.angle) * f;
			cam.pitch = cam.args[3] + (to.args[3] - cam.args[3]) * f;
		}
		else if (cam.args[0] && cam.args[1])
		{
			// a slow drift across the view (and a breath of a turn with it)
			double s = sin(360 * t);
			cam.SetOrigin(home + (Actor.AngleToVector(homeAngle - 90, cam.args[0] * s), 0), true);
			cam.angle = homeAngle + 0.4 * sin(360 * t + 90);
		}
	}

	// Straight ahead for good (args[4] units a second; look 3, the night room: tools/map_title3.py). The
	// camera is moved as a thing walks (TryMove), so it goes through a line portal as a player does, turned
	// as the portal turns it. It is no player, no monster and not solid: it crosses lines without setting
	// off their specials (a level's exit is the player's to cross) and passes through things.
	// Where it went through a portal, the view must not slide from where it was to where it is (the far
	// end of the room, a moment ago): the engine follows a crossing in the view's interpolation only in
	// the tic it happened, so a frame drawn after two tics or more (a slow machine) would sweep the view
	// down the whole room. So the camera is handed on to a new one there, whose view is not interpolated
	// from anywhere: at most one tic of the glide (0.4 units) is shown still. With `developer` on it says
	// when it went through (for the seam's proof shots).
	void Ahead()
	{
		cam.bNoInteraction = false;     // (with it, a move skips the line checks that carry a thing through a portal)
		Vector3 was = cam.pos;
		double turned = cam.angle;
		if (!cam.TryMove(cam.pos.xy + Actor.AngleToVector(cam.angle, cam.args[4] / double(TICRATE)), 1)) return;
		if ((cam.pos.xy - was.xy).Length() <= cam.args[4]) return;
		if (CVar.FindCVar("developer").GetInt())
			Console.Printf("AJARTITLE camera through a portal at tic %d: (%.2f, %.2f) to (%.2f, %.2f), turned %.1f",
				level.maptime, was.x, was.y, cam.pos.x, cam.pos.y, cam.angle - turned);
		let next = AjarTitleCamera(Actor.Spawn("AjarTitleCamera", cam.pos));
		if (!next) return;
		next.angle = cam.angle;
		next.pitch = cam.pitch;
		for (int i = 0; i < 5; i++) next.args[i] = cam.args[i];
		cam.Destroy();
		cam = next;
		Look();
	}

	// The menu opens over the title by itself, once; Esc still shuts it and shows the bare title.
	// Over the title the list menus do not dim it: the cell is lit as MAP01 lights it. (The options menus
	// still dim it, for their small text; in play every menu dims the game as gameinfo says.)
	override void UiTick()
	{
		if (gamestate != GS_TITLELEVEL) return;
		if (!opened)
		{
			opened = true;
			if (menuactive == Menu.Off) Menu.SetMenu('MainMenu');
			seenMenu = Menu.GetCurrentMenu();
			seenItem = MenuItem(seenMenu);
			seenActive = menuactive;
		}
		let m = Menu.GetCurrentMenu();
		if (m is "ListMenu") m.DontDim = true;
		// "Left alone": a key pressed in the menu moves its cursor, opens or shuts a menu. Any of it seen here puts the
		// title's scene off for half a minute (AjarTitleScene.Touched). Keys that change nothing on screen are not seen.
		int item = MenuItem(m);
		if (m != seenMenu || item != seenItem || menuactive != seenActive)
		{
			seenMenu = m;
			seenItem = item;
			seenActive = menuactive;
			if (scene) EventHandler.SendNetworkEvent("ajartitle_touched");
		}
		// (the tests) what runs under the menu: once a second, the map's tic and the menu over it
		if (scene && scene.testing && level.maptime >= loggedAt + TICRATE)
		{
			loggedAt = level.maptime;
			Console.Printf("AJARTEST info title ui maptime=%d menuactive=%d menu=%s gamestate=%d", level.maptime, menuactive,
				m ? m.GetClassName() : 'none', gamestate);
		}
	}

	ui static int MenuItem(Menu m)
	{
		let lm = ListMenu(m);
		if (lm && lm.mDesc) return lm.mDesc.mSelectedItem;
		let om = OptionMenu(m);
		if (om && om.mDesc) return om.mDesc.mSelectedItem;
		return -1;
	}

	override void NetworkProcess(ConsoleEvent e)
	{
		// (the console's netevent is refused on a title map: only this one, sent by UiTick, comes)
		if (scene && e.Name ~== "ajartitle_touched") scene.Touched();
	}

	// the scene's fade back to the empty cell (drawn under the menu, which is drawn after this)
	override void RenderOverlay(RenderEvent e)
	{
		if (scene && scene.fade > 0) Screen.Dim(0, scene.fade, 0, 0, Screen.GetWidth(), Screen.GetHeight());
	}
}

// The title's scene (look 1, the cell: PLAN.md, "The title's scene, as built"). Left alone for half a minute, a marine
// walks into the picture, takes RED, hangs it in the frame and steps out through it; then the picture goes back to the
// empty cell, RED leaning; again two minutes after each run. It is MAP30's end's scene (loop.zs, AjarLoop.SceneTick),
// the same figure (LoopFigure) and RED at its side (LoopPack), the same steps, spots, pace and sounds, in MAP01's own
// cell, seen from the title's camera: the cell is at MAP01's place in the title map (tools/map_title.py), and RED's far
// side is MAP01's hall behind it, as the capsule's glass shows it.
//  - The figure comes in by the end's way: it stands on MAP01's start spot, which is behind the camera, and walks to
//    RED; so it walks into the picture from its bottom right edge.
//  - Out through RED it walks on into the hall as at the end, 234 straight; the end turns it then to the south, which
//    takes it out of the capsule's sight through the doorway; seen from the title's camera the doorway looks the other
//    way into the hall, so it turns to the north instead, which is out of the camera's sight. It is gone (removed) only
//    when the camera has not seen it through the doorway for 32 of its walk and it has walked the end's 368 (Seen).
//  - Then the doorway stays open on the hall a second, the picture fades to black, RED is taken out of the frame and
//    leans again where and as it leant (its place, facing and size as they were at the run's start), and the picture
//    fades in on the cell as it was.
// The clock is the title map's own (it runs under the menu, and under every submenu: level.maptime goes on). First at
// 30 s, again 120 s after each run's end; a key pressed in the menu puts a run that is due within 30 s off to 30 s
// from then (AjarTitleHandler.UiTick). A new game, a load, the end of the title map: the map is gone and all of it
// with it.
class AjarTitleScene play
{
	const FIRST = 30 * TICRATE;     // the first run, after the title map starts
	const AGAIN = 120 * TICRATE;    // the next, after a run's end
	const ALONE = 30 * TICRATE;     // after a key in the menu, at the soonest
	const FRAME = 101;              // MAP01's frame (map_hinges1.cell)
	const TURN_TO = 90;             // where the figure turns in the hall: away from the camera's sight (above)
	const SEEN_PAD = 24;            // the figure's half width as the camera sees it (its sprite: 41 wide), for Seen
	const HOLD = 35;                // the doorway open, nobody in it, before the picture goes back
	const FADE_OUT = 20;
	const BLACK = 10;
	const FADE_IN = 25;
	const WALK_MAX = 1200;          // (a guard: gone at this whatever is seen; never reached, the tests say so)

	AjarTitleHandler th;
	AjarHandler h;
	AjarDoor red;
	AjarFrame fr;
	Line lf, la;                    // the frame's portal line in the cell, RED's far side in the hall
	int nextAt;                     // the level's tic the next run starts
	bool running;
	int runs, startedAt, endedAt;
	int scene, step, stepT;
	LoopFigure fig;
	LoopPack pack;
	bool packOn;
	double walked, lastSeenWalk;
	int seenInHall;                 // tics the figure was seen through the doorway in the hall
	int blocked;
	double fade;                    // 0..1 black over the picture (AjarTitleHandler.RenderOverlay)
	Vector3 redPos;                 // RED as it leant when the run began
	double redAngle;
	Vector2 redScale;
	int placed;                     // Places: 0 not yet looked, 1 the cell, -1 no scene on this map
	bool testing;                   // (the tests) ajar_autotest, read every tic: a run's log and its checks
	CVar autotest;
	string before;                  // (the tests) the cell as it was before the first run

	static AjarTitleScene Make(AjarTitleHandler th)
	{
		let s = new("AjarTitleScene");
		s.th = th;
		s.nextAt = FIRST;
		s.autotest = CVar.GetCVar("ajar_autotest");
		return s;
	}

	// RED, its frame and its far side, once: look 1 alone (RED leaning in MAP01's cell and the frame empty; looks 2 and
	// 3 have no scene, look 2's RED hangs in a frame 101 of its own)
	bool Places()
	{
		if (placed) return placed > 0;
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h) return false;
		red = h.DoorOf(1);
		fr = h.FindFrame(FRAME);
		lf = h.FindLine(FRAME);
		la = h.FindLine(AjarLoop.RED_FAR);
		bool cell = red && fr && lf && la && !red.frame && !fr.door && level.PointInSector(red.pos.xy) == level.PointInSector((128, -1372));
		placed = cell ? 1 : -1;
		return cell;
	}

	void Touched()
	{
		if (!running && nextAt < level.maptime + ALONE)
		{
			nextAt = level.maptime + ALONE;
			if (testing) Console.Printf("AJARTEST info title a key in the menu at %d: the next run at %d", level.maptime, nextAt);
		}
	}

	void Tick()
	{
		if (!Places()) return;
		testing = autotest && autotest.GetInt() != 0;
		if (!running)
		{
			if (level.maptime < nextAt) return;
			// RED leaning, the frame empty: as the map began (else nothing is played: a guard, never seen)
			if (red.frame || red.carried || fr.door) { nextAt = level.maptime + AGAIN; return; }
			Begin();
		}
		scene++;
		stepT++;
		bool moving = false;
		switch (step)
		{
		case 0:     // on MAP01's start spot (behind the camera), facing north
			Appear();
			Next();
			break;
		case 1:
			if (stepT >= 30) Next();
			break;
		case 2:     // to where RED leans
			moving = true;
			if (WalkTo((60, -1294))) Next();
			break;
		case 3:     // takes it
			fig.angle = 90;
			if (stepT >= 10) { TakeRed(); Next(); }
			break;
		case 4:     // with it at its side to the frame
			moving = stepT > 16;
			if (moving && WalkTo((128, -1290))) Next();
			break;
		case 5:
			moving = true;
			if (WalkTo((128, -1270))) Next();
			break;
		case 6:     // hangs it
			fig.angle = 90;
			if (stepT >= 8) { HangRed(); Next(); }
			break;
		case 7:     // pauses
			if (stepT >= 40) { walked = 0; lastSeenWalk = 0; Next(); }
			break;
		case 8:     // out through it, on into the hall, and aside out of the camera's sight
			moving = true;
			if (walked >= AjarLoop.STRAIGHT && AjarLoop.HallBox(fig.pos.xy)) fig.angle += clamp(Actor.DeltaAngle(fig.angle, TURN_TO), -AjarLoop.TURN, AjarLoop.TURN);
			Forward();
			if (AjarLoop.HallBox(fig.pos.xy) && Seen(fig.pos.xy)) { lastSeenWalk = walked; seenInHall++; }
			if ((walked >= AjarLoop.WALK_GONE && walked - lastSeenWalk >= 32) || walked >= WALK_MAX) { Gone(); Next(); }
			break;
		case 9:     // the doorway open on the hall, nobody in it
			if (stepT >= HOLD) Next();
			break;
		case 10:    // the picture fades out
			fade = min(1.0, stepT / double(FADE_OUT));
			if (stepT >= FADE_OUT) { Back(); Next(); }
			break;
		case 11:
			if (stepT >= BLACK) Next();
			break;
		case 12:    // and in again on the empty cell
			fade = max(0.0, 1 - stepT / double(FADE_IN));
			if (stepT >= FADE_IN) End();
			break;
		}
		if (fig)
		{
			fig.frame = moving ? (scene / 5) % 4 : 0;
			if (pack)
			{
				pack.bInvisible = !packOn;
				pack.SetOrigin((fig.pos.xy + Actor.AngleToVector(fig.angle + 90, AjarLoop.PACK_SIDE), fig.pos.z + 3), true);
				pack.angle = fig.angle + 90;
			}
		}
		// (the tests) every tic of a run, so that a picture is placed by the log's line before its "Captured"
		if (testing && running) Console.Printf("AJARTEST info title tic %d: run %d step %d scene tic %d%s", level.maptime, runs, step, scene,
			fig ? String.Format(" figure (%.0f,%.0f) facing %.0f", fig.pos.x, fig.pos.y, fig.angle) : "");
	}

	void Next()
	{
		step++;
		stepT = 0;
		if (testing) Console.Printf("AJARTEST info title run %d step %d at %d (scene tic %d)%s", runs, step, level.maptime, scene,
			fig ? String.Format(" figure (%.0f,%.0f,%.0f) facing %.0f", fig.pos.x, fig.pos.y, fig.pos.z, fig.angle) : "");
	}

	void Begin()
	{
		running = true;
		runs++;
		startedAt = level.maptime;
		scene = step = stepT = 0;
		walked = lastSeenWalk = 0;
		seenInHall = blocked = 0;
		redPos = red.pos;
		redAngle = red.angle;
		redScale = red.Scale;
		if (testing)
		{
			string now = Snapshot();
			if (runs == 1) before = now;
			Console.Printf("AJARTEST info title run %d begins at %d (%.1f s; the last ended at %d, %.1f s before)", runs, level.maptime,
				level.maptime / double(TICRATE), endedAt, (level.maptime - endedAt) / double(TICRATE));
			Console.Printf("AJARTEST info title before run %d: %s", runs, now);
			Check(String.Format("titleRun%dCellAsAtFirst", runs), now == before, now);
		}
	}

	void Appear()
	{
		let mo = players[consoleplayer].mo;
		Vector2 p = (128, -1420);           // MAP01's START (map_hinges1), as the end's W(128, -1420)
		double z = level.PointInSector(p).floorplane.ZAtPoint(p);
		fig = LoopFigure(Actor.Spawn("LoopFigure", (p, z)));
		fig.angle = 90;
		if (mo) fig.translation = mo.translation;
		pack = LoopPack(Actor.Spawn("LoopPack", (p, z + 6)));
		pack.bInvisible = true;
		packOn = false;
	}

	// a step of the walk to p; true there (AjarLoop.WalkTo)
	bool WalkTo(Vector2 p)
	{
		Vector2 d = p - fig.pos.xy;
		if (d.Length() <= AjarLoop.SPEED) { fig.TryMove(p, false); return true; }
		fig.angle = VectorAngle(d.x, d.y);
		if (!fig.TryMove(fig.pos.xy + d.Unit() * AjarLoop.SPEED, false)) blocked++;
		return false;
	}

	// a step straight on, through the doorway as anything walks through one (AjarLoop.Forward)
	void Forward()
	{
		Vector2 to = fig.pos.xy + Actor.AngleToVector(fig.angle, AjarLoop.SPEED);
		if (!fig.TryMove(to, false))
		{
			blocked++;
			if (AjarLoop.HallBox(fig.pos.xy)) fig.SetOrigin((to, fig.pos.z), true);
		}
		walked += AjarLoop.SPEED;
	}

	void TakeRed()
	{
		red.carried = true;
		red.Hide();
		packOn = true;
		h.PlayTake(fig);
	}

	// RED into MAP01's frame: on the title map (one time) it opens onto its own far side, MAP01's hall (201)
	void HangRed()
	{
		packOn = false;
		h.Hang(red, fr);
		h.PlaySet(fig);
		if (testing) Console.Printf("AJARTEST info title RED hung at %d: frame %d open onto %d, RED's far side %d", level.maptime,
			FRAME, lf.getPortalDestination() == la ? AjarLoop.RED_FAR : -1, red.args[0]);
	}

	void Gone()
	{
		if (testing)
		{
			Console.Printf("AJARTEST info title run %d: the figure gone at %d at (%.0f,%.0f), walked %.0f, last seen through the doorway at %.0f of its walk, seen there %d tics, blocked %d",
				runs, level.maptime, fig.pos.x, fig.pos.y, walked, lastSeenWalk, seenInHall, blocked);
			Check(String.Format("titleRun%dFigureGoneUnseen", runs), !Seen(fig.pos.xy) && walked < WALK_MAX && walked - lastSeenWalk >= 32,
				String.Format("walked %.0f, last seen at %.0f", walked, lastSeenWalk));
			Check(String.Format("titleRun%dFigureSeenInHall", runs), seenInHall > 0, String.Format("%d tics", seenInHall));
		}
		if (pack) pack.Destroy();
		if (fig) fig.Destroy();
	}

	// the picture back to the empty cell: RED out of the frame and leaning where and as it leant
	void Back()
	{
		if (red.frame) h.Unhang(red.frame);
		red.carried = false;
		red.SetOrigin(redPos, false);
		red.angle = redAngle;
		red.Scale = redScale;
		red.ClearInterpolation();
		red.Show();
	}

	void End()
	{
		running = false;
		fade = 0;
		endedAt = level.maptime;
		nextAt = level.maptime + AGAIN;
		if (testing)
		{
			string now = Snapshot();
			Console.Printf("AJARTEST info title run %d ends at %d (%.1f s long); the next at %d", runs, level.maptime,
				(level.maptime - startedAt) / double(TICRATE), nextAt);
			Console.Printf("AJARTEST info title after run %d: %s", runs, now);
			Check(String.Format("titleRun%dCellAsBefore", runs), now == before, now);
		}
	}

	// Could the camera see any of a box SEEN_PAD wide at hp (in MAP01's hall) through the doorway? The camera is carried
	// through the portal (as the engine draws it: lf's v1 onto la's v2), and the box's corners are looked at from there
	// between the doorway's two jambs, at the portal's line and at the recess's mouth 16 nearer (both 64 wide). The
	// camera's height and pitch are not looked at: so it errs toward seen.
	bool Seen(Vector2 hp)
	{
		let c = th ? th.cam : null;
		if (!c) return false;
		double turn = VectorAngle(-la.delta.x, -la.delta.y) - VectorAngle(lf.delta.x, lf.delta.y);
		Vector2 v = Carry(c.pos.xy, turn);
		Vector2 n = (lf.delta.y, -lf.delta.x).Unit();          // lf's front: the cell's side
		Vector2 m1 = Carry(lf.v1.p + n * 16, turn), m2 = Carry(lf.v2.p + n * 16, turn);
		// the doorway's angles from v: within both the portal's line and the mouth
		double a1, a2, b1, b2;
		[a1, a2] = Span(v, la.v1.p, la.v2.p);
		[b1, b2] = Span(v, m1, m2);
		double lo = max(a1, b1), hi = min(a2, b2);
		if (lo >= hi) return false;
		// the box's angles from v
		double c1 = 1e9, c2 = -1e9;
		double ref = (a1 + a2) / 2;
		for (int k = 0; k < 4; k++)
		{
			Vector2 q = hp + ((k & 1) ? SEEN_PAD : -SEEN_PAD, (k & 2) ? SEEN_PAD : -SEEN_PAD);
			double a = ref + Actor.DeltaAngle(ref, VectorAngle(q.x - v.x, q.y - v.y));
			c1 = min(c1, a);
			c2 = max(c2, a);
		}
		return c2 > lo && c1 < hi;
	}

	// p in the cell carried through the frame's portal into the hall
	Vector2 Carry(Vector2 p, double turn) { return la.v2.p + Actor.RotateVector(p - lf.v1.p, turn); }

	static double, double Span(Vector2 v, Vector2 p, Vector2 q)
	{
		double a = VectorAngle(p.x - v.x, p.y - v.y), b = VectorAngle(q.x - v.x, q.y - v.y);
		b = a + Actor.DeltaAngle(a, b);
		return min(a, b), max(a, b);
	}

	// (the tests) the cell and what is in the map, as a line to compare
	string Snapshot()
	{
		int actors = 0, thinkers = 0, figs = 0, packs = 0;
		let it = ThinkerIterator.Create("Thinker", Thinker.MAX_STATNUM + 1);
		Thinker t;
		while (t = it.Next())
		{
			thinkers++;
			if (t is "Actor") actors++;
			if (t is "LoopFigure") figs++;
			if (t is "LoopPack") packs++;
		}
		Line l = lf;
		Line far = l.getPortalDestination();
		return String.Format("RED at (%.1f,%.1f,%.1f) facing %.0f scale %.2fx%.2f %s%s args %d,%d,%d,%d,%d; frame %d %s, its line %s %s mid %s; far side %d %s; figures %d, packs %d, actors %d, thinkers %d",
			red.pos.x, red.pos.y, red.pos.z, red.angle, red.Scale.x, red.Scale.y, red.bInvisible ? "hidden" : "shown", red.carried ? " carried" : (red.frame ? " hung" : " leaning"),
			red.args[0], red.args[1], red.args[2], red.args[3], red.args[4], FRAME, fr.door ? "hung" : "empty",
			far == la ? String.Format("open onto %d", AjarLoop.RED_FAR) : far ? "open elsewhere" : "shut", (l.flags & Line.ML_BLOCKING) ? "solid" : "open",
			TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)), AjarLoop.RED_FAR, (la.flags & Line.ML_BLOCKING) ? "solid" : "open",
			figs, packs, actors, thinkers);
	}

	void Check(string name, bool ok, string info)
	{
		Console.Printf("AJARTEST %s=%s %s", name, ok ? "pass" : "FAIL", info);
	}
}

// A still title picture (gameinfo titlepage; this handler is named in gameinfo only then): the menu opens
// over it by itself, once.
class AjarTitlePageHandler : StaticEventHandler
{
	ui bool opened;

	override void UiTick()
	{
		if (gamestate != GS_DEMOSCREEN) return;
		if (!opened)
		{
			opened = true;
			if (menuactive == Menu.Off) Menu.SetMenu('MainMenu');
		}
		let m = Menu.GetCurrentMenu();
		if (m is "ListMenu") m.DontDim = true;             // as over a title map
	}
}

// The cursor of the list menus: two frames, the shut leaf (the menu's Selector, AJCUR0) and the ajar one
// (AJCUR1), shown in turn. A look with one frame has no AJCUR1, and the engine's blinking selector is left.
class AjarMenuDelegate : DoomMenuDelegate
{
	const TICS_SHUT = 26;       // menu tics shut
	const TICS_AJAR = 14;       // and then ajar

	override bool DrawSelector(ListMenuDescriptor desc)
	{
		TextureID open = TexMan.CheckForTexture("AJCUR1", TexMan.Type_MiscPatch);
		if (!open.IsValid() || desc.mSelector.IsNull()) return false;
		if (desc.mSelectedItem < 0 || desc.mSelectedItem >= desc.mItems.Size()) return false;
		let item = desc.mItems[desc.mSelectedItem];
		TextureID tex = Menu.MenuTime() % (TICS_SHUT + TICS_AJAR) < TICS_SHUT ? desc.mSelector : open;
		double x = item.GetX() + desc.mSelectOfsX, y = item.GetY() + desc.mSelectOfsY;
		int w = desc.DisplayWidth();
		if (w == ListMenuDescriptor.CleanScale)
			screen.DrawTexture(tex, true, x, y, DTA_Clean, true);
		else
			screen.DrawTexture(tex, true, x, y, DTA_VirtualWidth, w, DTA_VirtualHeight, desc.DisplayHeight(), DTA_FullscreenScale, FSMode_ScaleToFit43);
		return true;
	}
}
