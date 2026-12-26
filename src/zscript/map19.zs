// MAP19 "On Paper" (tools/map_paper.py): the level's own words, its
// registers' names, and the smoke tests. The pass, its double, the registers
// and the desks are the pass lab's (pass.zs); the way out is MAP09's chain
// (ajar.zs, ChainTick). Both handlers are named in MAP19's MAPINFO only.
//
// MAP=MAP19 MODE=1..7, 66 tools/smoke.sh (PaperTest, below):
//   1  the whole level by the answers meant, in the order of the stages, and
//      out by VIOLET and PINK in the brass frames
//   2  what must not work: RED in 102, GREEN in 103, 4 and 6 laps for 5, 2
//      laps for 6, walking over a plate without stopping; GREEN in 102 kept on
//      upstairs (registers 3 and 4 not signed by it); the balcony's door shut
//      before register 4 and open after
//   3  the building's own: the covered way, the porter's lodge, the boat
//      store and the island, the gazebo, the desks (all seven: the pass hall,
//      the lobby, the link vestibule, the garden; the east yard, the pond
//      court, the tower yard), the courts' ways in and out, the drop from the
//      balcony, the two secrets
//   4  views (tools/smoke_MAP19_4.cfg takes a screenshot of each; the last
//      three: the courts' desks and their plaques)
//   5  round the corner (register 10, Room 13): register 5 by its laps first;
//      four laps, the leaf from 105 hung in 125, into 106 and out of 125 on
//      its sill, the leaf back, two laps: T exact, the double's heights on and
//      off the sill, the screen's lines, the double in the branch every tic,
//      not signed from the sill, signed from the hall's floor; the door, the
//      walk in from the garden, the megasphere, the glass; the company; and
//      a lap more or less either side of the turn signs nothing from anywhere
//      in the hall
//   6  the decoy in the level: the player god-moded but seen, every monster
//      left in; the double in a wall and out of the level wakes nobody, in
//      the forecourt it does; the covered way, the lobby's residents; a desk
//      hands them back; the pump, the lane's residents through its windows
//   7  views of round the corner (tools/smoke_MAP19_7.cfg)
//   66 the fought walk (foughtwalk.zs; tools/fought.sh MAP19 66 <out>): mode 1's way on foot, the monsters in, no god mode
// In 1 to 5 and 7 the player is god-moded and unseen, and every placed
// monster is gone; the ambushes stay, and each one that comes is counted and
// taken away at once (the autotest's rule, ajar.zs).
// The places come from the MapSpots map_paper.py puts (TEST_SPOTS there).

class AjarPaper : EventHandler
{
	// a register here is signed with the double's feet within 16 of its plate (the lab's 32: AjarPassRegister.Tolerance);
	// the answers meant are all within 16, and GREEN in 102 then needs only a low step to sign nothing by accident
	const PLATE_TOL = 16;
	// ... but Room 13's (register 10) within 4: frame 125 stands a step (8) up and the room a step down, so the turn
	// is the one crossing that changes height by 8, and nothing else comes within 4 (map_paper.py REG_TOL, which the
	// build checks against this)
	const ROOM13_TOL = 4;

	clearscope static int PlateTol(int n) { return n == 10 ? ROOM13_TOL : PLATE_TOL; }

	int partedAt;               // the tic the pass first parted from the player (0: not yet)
	bool introSaid;

	// The registers, by number: their names (map_paper.py gives them the same; the build checks it) ...
	static string RegisterName(int n)
	{
		static const string names[] = { "a register", "the duty room", "the stack", "the side room", "the hall with no stair",
			"down the bricked-up gallery", "down the bricked-up stair", "the boathouse", "the porter's lodge", "the island", "Room 13" };
		return names[clamp(n, 0, 10)];
	}

	// ... and what signing each one opens
	static string Opened(int n)
	{
		static const string what[] = { "Its door is unbolted.", "The barrier to the covered way is up.", "The stair hall is unbolted.",
			"The basement is unbolted.", "The garden and the balcony are unbolted.", "The east strongroom is unbolted.",
			"The tower's strongroom is unbolted.", "The kiosk is unbolted.", "The lodge is unbolted.", "The footbridge is up.",
			"Its door on the garden is unbolted." };
		return what[clamp(n, 0, 10)];
	}

	// The decoy (pass.zs, AjarPassHandler.DecoyTick): monsters take the white figure for the player, on the whole of
	// this level (PLAN.md, "MAP19: round the corner, Room 13 and the decoy, as decided": "they go by the pass too").
	// The one switch, should play say otherwise.
	const DECOY = 1;            // (1 on, 0 off)
	bool decoySet;

	void Say(string msg)
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) h.Say(msg);
	}

	override void WorldTick()
	{
		if (!decoySet)
		{
			decoySet = true;
			AjarPassHandler.SetDecoy(DECOY != 0);
		}
		// after the game's own word on doors (AjarHandler.PlayerSpawned) has been read
		if (!introSaid && level.maptime >= 105)
		{
			introSaid = true;
			Say("Your pass is issued. It counts your steps\nand knows nothing about doors.");
		}
		let dbl = AjarPassDouble.Get();
		if (!partedAt && dbl && dbl.crossings > 0 && !dbl.IsIdentity())
		{
			partedAt = level.maptime;
			Say("The pass took that door for a hole in the wall.\nOn paper you are where the white figure stands.");
		}
	}
}

class PaperTest : EventHandler
{
	const RUN = 16.67;
	const WALK = 8.33;
	const PROG = 3000;          // + n: where the player stands for register n's answer meant
	const FRONT = 3000;         // + frame number: 32 in front of the frame, turned into it
	const FARS = 3200;          // + colour: 32 in front of that far side
	const DESKS = 1970;         // + k: the pass desks (AjarPassDesk's tid)
	int tic, checks, fails;
	int pc, k, opT, lastPc;
	bool stepped, finished;
	AjarHandler h;
	AjarPaper paper;
	AjarPassDouble dbl;
	int seenCross;
	int ambushAt[64];           // the ambushers of each cause at the start

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "MAP19"; }

	// --- the running order: one op at a time, each as long as it takes ---------------
	bool Op() { bool me = k == pc && !stepped; k++; return me; }
	void Next() { pc++; stepped = true; }

	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info t=%d %s", tic, s); }

	string TStr() { return String.Format("T(turn %.3f, shift %.4f %.4f, height %.4f)", dbl.tAng, dbl.tOff.x, dbl.tOff.y, dbl.tDz); }
	string PStr(Vector3 p) { return String.Format("(%.3f,%.3f,%.3f)", p.x, p.y, p.z); }
	bool TIs(double a, double x, double y, double z)
	{
		return abs(Actor.DeltaAngle(dbl.tAng, a)) < 1e-9 && abs(dbl.tOff.x - x) < 0.001 && abs(dbl.tOff.y - y) < 0.001 && abs(dbl.tDz - z) < 0.001;
	}
	bool OnT(Actor mo)
	{
		return (dbl.pos - dbl.Apply(mo.pos)).Length() < 1e-6 && abs(Actor.DeltaAngle(dbl.angle, mo.angle + dbl.tAng)) < 1e-6;
	}
	bool Inside(Vector3 p, double x1, double y1, double x2, double y2) { return p.x > x1 && p.x < x2 && p.y > y1 && p.y < y2; }

	Actor Spot(int tid) { return level.CreateActorIterator(tid).Next(); }
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }

	void PoseF(Actor mo, double x, double y, double ang)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = 0;
		mo.vel = (0, 0, 0);
		dbl.Posed(mo);
	}
	bool PoseAt(Actor mo, int tid)
	{
		Actor s = Spot(tid);
		if (!s) { Check(String.Format("spot%d", tid), false, "no such MapSpot"); return true; }
		PoseF(mo, s.pos.x, s.pos.y, s.angle);
		return true;
	}

	AjarPassRegister Reg(int n)
	{
		let it = ThinkerIterator.Create("AjarPassRegister");
		AjarPassRegister r;
		while (r = AjarPassRegister(it.Next())) if (r.args[3] == n) return r;
		return null;
	}

	// --- ops (each returns true when it is over) ------------------------------------
	// Into the frame or far side in front of MapSpot tid (0: from where the player
	// is, as he faces), running, until `want` crossings and `extra` tics more.
	int c0, crossAt, unexp0;
	bool Through(Actor mo, string name, int tid, int want = 1, int extra = 4, int limit = 90)
	{
		if (opT == 0)
		{
			if (tid) PoseAt(mo, tid);
			c0 = dbl.crossings;
			unexp0 = dbl.unexplained;
			crossAt = -1;
		}
		int n = dbl.crossings - c0;
		if (n >= want && crossAt < 0) crossAt = opT;
		if ((crossAt >= 0 && opT - crossAt >= extra) || opT >= limit)
		{
			mo.vel.xy = (0, 0);
			Check(name, n == want && dbl.unexplained == unexp0 && OnT(mo), String.Format("crossed %d in %d tics; %s; player %s, double %s",
				n, crossAt, TStr(), PStr(mo.pos), PStr(dbl.pos)));
			return true;
		}
		mo.vel.xy = Actor.AngleToVector(mo.angle, RUN);
		return false;
	}

	// On foot in a straight line to x, y (no crossing on the way).
	bool WalkTo(Actor mo, string name, double x, double y, int limit = 300, double speed = RUN)
	{
		if (opT == 0) c0 = dbl.crossings;
		Vector2 d = (x, y) - mo.pos.xy;
		double len = d.Length();
		if (len < 0.01 || opT >= limit)
		{
			mo.vel.xy = (0, 0);
			Check(name, len < 0.01 && dbl.crossings == c0, String.Format("player %s after %d tics, crossings %d", PStr(mo.pos), opT, dbl.crossings - c0));
			return true;
		}
		mo.vel.xy = len <= speed ? d : d / len * speed;
		return false;
	}

	// Pose at MapSpot tid (0: stay) and go forward n tics.
	bool Forward(Actor mo, int tid, int n, double speed = RUN)
	{
		if (opT == 0 && tid) PoseAt(mo, tid);
		if (opT >= n) { mo.vel.xy = (0, 0); return true; }
		mo.vel.xy = Actor.AngleToVector(mo.angle, speed);
		return false;
	}

	bool Stand(Actor mo, int n) { mo.vel.xy = (0, 0); return opT >= n; }

	bool WaitSigned(string name, int n, int limit = 70)
	{
		let r = Reg(n);
		if (!r) { Check(name, false, "no register"); return true; }
		if (!r.signed && opT < limit) return false;
		string want = String.Format("Signed in: %s.\n%s", AjarPaper.RegisterName(n), AjarPaper.Opened(n));
		Check(name, r.signed && h.said == want && r.frame == 2, String.Format("signed %d tics into the wait; said \"%s\"; the double %s, the plate (%.0f,%.0f,%.0f)",
			opT, h.said, PStr(dbl.pos), r.pos.x, r.pos.y, r.plateZ));
		return true;
	}

	bool NotSigned(string name, int n)
	{
		let r = Reg(n);
		double d = r ? (dbl.pos.xy - r.pos.xy).Length() : -1;
		Check(name, r && !r.signed, String.Format("the double %s, %.0f from the plate's middle (%.0f,%.0f,%.0f); player %s; %s",
			PStr(dbl.pos), d, r.pos.x, r.pos.y, r.plateZ, PStr(Players[consoleplayer].mo.pos), TStr()));
		return true;
	}

	// Every sector with `tag` open (more than 56 between floor and ceiling); `want` of them.
	bool DoorUp(string name, int tag, int want, int limit = 70)
	{
		int n = 0, up = 0;
		let it = level.CreateSectorTagIterator(tag);
		int i;
		while ((i = it.Next()) >= 0)
		{
			n++;
			Sector s = level.sectors[i];
			if (s.ceilingplane.ZatPoint(s.centerspot) - s.floorplane.ZatPoint(s.centerspot) > 56) up++;
		}
		if (up < n && opT < limit) return false;
		Check(name, n == want && up == n, String.Format("%d of %d sectors with tag %d open, %d tics", up, n, tag, opT));
		return true;
	}

	bool DeskAt(Actor mo, string name, int k)
	{
		if (opT == 0)
		{
			Actor d = Spot(DESKS + k);
			if (!d) { Check(name, false, "no desk"); return true; }
			Info(String.Format("onto desk %d, %s", k, TStr()));
			PoseF(mo, d.pos.x, d.pos.y, mo.angle);
			return false;
		}
		if (opT < 3) return false;
		Check(name, dbl.IsIdentity() && dbl.pos == mo.pos, String.Format("%s; said \"%s\"", TStr(), h.said));
		return true;
	}

	bool TakeDoor(Actor mo, AjarDoor d)
	{
		if (h.carried && h.carried != d) h.BeltPutBack(h.carried);
		if (h.carried == d) return true;
		if (d.frame) h.UseFrame(d.frame, mo);
		else h.TakeLeaning(d, mo);
		return true;
	}

	bool HangIn(Actor mo, string name, int frame)
	{
		AjarDoor d = h.carried;
		AjarFrame f = h.FindFrame(frame);
		if (!d || !f) { Check(name, false, "nothing carried, or no frame"); return true; }
		h.UseFrame(f, mo);
		Check(name, f.door == d, String.Format("said \"%s\"", h.said));
		if (h.carried) h.BeltPutBack(h.carried);        // a door swapped out goes back where it leant
		return true;
	}

	// Laps: forward until `want` crossings, then on foot to x, y; T is then (a, ex, ey, ez).
	int lapPhase;
	bool Laps(Actor mo, string name, int want, double x, double y, double a, double ex, double ey, double ez, int limit = 700)
	{
		if (opT == 0) { c0 = dbl.crossings; unexp0 = dbl.unexplained; lapPhase = 0; }
		int n = dbl.crossings - c0;
		if (lapPhase == 0)
		{
			if (n >= want) lapPhase = 1;
			else mo.vel.xy = Actor.AngleToVector(mo.angle, RUN);
		}
		if (lapPhase == 1)
		{
			Vector2 d = (x, y) - mo.pos.xy;
			double len = d.Length();
			if (len < 0.01) lapPhase = 2;
			else mo.vel.xy = len <= RUN ? d : d / len * RUN;
		}
		if (lapPhase == 2 || opT >= limit)
		{
			mo.vel.xy = (0, 0);
			Check(name, lapPhase == 2 && n == want && TIs(a, ex, ey, ez) && OnT(mo) && dbl.unexplained == unexp0,
				String.Format("%d crossings in %d tics; %s; player %s, double %s", n, opT, TStr(), PStr(mo.pos), PStr(dbl.pos)));
			return true;
		}
		return false;
	}

	void ClearOut()
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster) { a.ClearCounters(); a.Destroy(); }
	}

	int AmbushLeft(int cause)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		Actor a;
		while (a = Actor(it.Next())) if (a.args[0] == cause) n++;
		return n;
	}

	// Company: the ambushes of these causes have come (each has at least one that does not wait to be seen).
	void Company(string causes, string watched)
	{
		Array<String> cs;
		causes.Split(cs, " ");
		for (int i = 0; i < cs.Size(); i++)
		{
			int c = cs[i].ToInt();
			int came = ambushAt[c] - AmbushLeft(c);
			Check(String.Format("company%d", c), ambushAt[c] > 0 && came > 0, String.Format("%d of %d came", came, ambushAt[c]));
		}
		watched.Split(cs, " ");
		for (int i = 0; i < cs.Size(); i++)
		{
			int c = cs[i].ToInt();
			Info(String.Format("company %d (they wait to see the player): %d of %d came", c, ambushAt[c] - AmbushLeft(c), ambushAt[c]));
		}
	}

	void Summary()
	{
		if (finished) return;
		finished = true;
		Console.Printf("AJARTEST info unexplained jumps %d, two crossings in a tic %d, crossings %d", dbl.unexplained, dbl.twoInOne, dbl.crossings);
		let ph = AjarPassHandler(EventHandler.Find("AjarPassHandler"));
		if (ph) Console.Printf("AJARTEST info the decoy: %s; bait taken %d times, turned back to the player by the scan %d, handed back %d, its words said %d times",
			ph.decoy ? "on" : "off", ph.decoyTakes, ph.decoyBacks, ph.decoyHandedBack, ph.decoyWords);
		Console.Printf("AJARTEST paperDone=1 checks=%d failed=%d", checks, fails);
	}

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		fought = AjarFoughtWalk.On();
		if (fought && tic >= 3 && dbl && FoughtWaits(PlayerPawn(mo))) return;       // (the ops' clock waits)
		tic++;
		if (tic == 1)
		{
			int mode0 = CVar.GetCVar("ajar_autotest").GetInt();
			// (MODE=6, the decoy: seen, and the level's monsters left in)
			if (!fought) mo.player.cheats |= mode0 == 6 ? CF_GODMODE : CF_GODMODE | CF_NOTARGET;
			lastPc = -1;                // so that the first op starts at its tic 0
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			paper = AjarPaper(EventHandler.Find("AjarPaper"));
			if (fought) h.keepAmbushers = true;
			else if (mode0 != 6) ClearOut();
			else DecoyStart();
			for (int c = 0; c < 64; c++) ambushAt[c] = AmbushLeft(c);
		}
		if (!dbl) dbl = AjarPassDouble.Get();
		if (!dbl || tic < 3) return;
		if (dbl.crossings != seenCross)
		{
			seenCross = dbl.crossings;
			Info(String.Format("cross n=%d from line %d; %s; player %s, double %s", dbl.crossings, dbl.lastSrc ? dbl.lastSrc.Index() : -1,
				TStr(), PStr(mo.pos), PStr(dbl.pos)));
		}
		if (pc != lastPc) { lastPc = pc; opT = 0; }
		else opT++;
		k = 0;
		stepped = false;
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (mode == 1) Whole(mo);
		else if (mode == 2) Refused(mo);
		else if (mode == 3) Building(mo);
		else if (mode == 4) Views(mo);
		else if (mode == 5) Corner(mo);
		else if (mode == 6) DecoyRun(mo);
		else if (mode == 7) CornerViews(mo);
		else if (fought) FoughtWay(PlayerPawn(mo));
		if (mode == 5 || mode == 6) Watch(mo);
		if (mode != 4 && mode != 7 && pc >= k) Summary();
	}

	// --- MODE=1: the whole level by the answers meant ------------------------------------
	void Whole(Actor mo)
	{
		AjarDoor red = h.DoorOf(1), blue = h.DoorOf(2), green = h.DoorOf(3), yellow = h.DoorOf(4), violet = h.DoorOf(5), pink = h.DoorOf(6);
		if (Op())
		{
			Check("startsOnThePlayer", dbl.IsIdentity() && dbl.pos == mo.pos, PStr(mo.pos));
			Check("wordsAtStart", h.said.IndexOf("USE a door") == 0 || h.said.IndexOf("Your pass is issued") == 0, h.said);
			Next();
		}
		// the gatehouse: RED in 101, the double into the duty room
		if (Op() && TakeDoor(mo, red)) Next();
		if (Op() && Stand(mo, 6)) Next();
		if (Op() && PoseAt(mo, FRONT + 101)) Next();
		if (Op() && HangIn(mo, "redHungIn101", 101)) Next();
		if (Op() && Through(mo, "red101_cross", FRONT + 101, 1)) Next();
		if (Op())
		{
			Check("wordsAtTheParting", paper.partedAt > 0 && h.said.IndexOf("hole in the wall") > 0, h.said);
			Next();
		}
		if (Op() && WalkTo(mo, "reg1_walkToTheAnswer", 1104, 1408)) Next();
		if (Op() && WaitSigned("reg1_signedByRED", 1)) Next();
		if (Op() && DoorUp("reg1_barrierAndDutyRoomOpen", 1901, 2)) Next();
		// the block: GREEN taken down from 112 by its far side in the archive, out of the east yard, hung in 102
		if (Op() && DeskAt(mo, "desk2_resets", 2)) Next();
		if (Op() && Through(mo, "greenFarSide_intoTheEastYard", FARS + 3, 1)) Next();
		if (Op())
		{
			Check("inTheEastYard", Inside(mo.pos, 6912, 2752, 7872, 3712) && mo.pos.z == 0, PStr(mo.pos));
			TakeDoor(mo, green);
			Check("greenTakenDownFrom112", h.carried == green && !h.FindFrame(112).door, h.said);
			Next();
		}
		if (Op() && Stand(mo, 6)) Next();
		if (Op() && Forward(mo, 3402, 12)) Next();
		if (Op() && Stand(mo, 10)) Next();
		if (Op()) { Check("outOfTheEastYardWithGreen", Inside(mo.pos, 3776, 3456, 6848, 3648) && mo.pos.z == 0 && h.carried == green, PStr(mo.pos)); Next(); }
		if (Op() && DeskAt(mo, "desk3_resets", 3)) Next();
		if (Op() && PoseAt(mo, FRONT + 102)) Next();
		if (Op() && HangIn(mo, "greenHungIn102", 102)) Next();
		if (Op() && Through(mo, "green102_cross", FRONT + 102, 1)) Next();
		if (Op() && WalkTo(mo, "reg2_walkToTheAnswer", 2592, 2912)) Next();
		if (Op() && WaitSigned("reg2_signedByGREEN", 2)) Next();
		if (Op() && DoorUp("reg2_stairHallOpen", 1902, 1)) Next();
		// up the grand stair on foot, past BLUE's pier and off the way's axis (2026-11-24: the way was two
		// slots 32 wide, which nobody but a test set down in the middle of one could pass)
		if (Op()) { PoseF(mo, 1756, 3760, 90); Next(); }
		if (Op() && WalkTo(mo, "stairHall_upTheGrandStairOnFoot", 1756, 4544)) Next();
		if (Op()) { Check("stairHall_onTheTopLandingOnFoot", abs(mo.pos.z - 256) < 0.001, PStr(mo.pos)); Next(); }
		if (Op()) { PoseF(mo, 1796, 4544, 270); Next(); }
		if (Op() && WalkTo(mo, "stairHall_downTheGrandStairOnFoot", 1796, 3760)) Next();
		if (Op()) { Check("stairHall_backInTheHallOnFoot", abs(mo.pos.z) < 0.001, PStr(mo.pos)); Next(); }
		// into the drawing office on foot from the upper corridor, off the way in's axis (x 3328), round the
		// counter by the gap between it and the west bench (x 3136..3200, walked at 3172, off its axis) and to
		// the front of 122 (2026-11-24: the counter stood 32 from the north wall, straight across the way in,
		// and nobody got in). The room's monsters are gone (ClearOut, as everywhere in the test); its ambushes
		// wait for TEAL, not taken yet here, and stand nowhere (NOBLOCKMAP); the TEAL leaves on its floor are
		// not solid. So nothing but the walls and the furniture is in the way, as for a player who has cleared it.
		if (Op()) { PoseF(mo, 3304, 4736, 270); Next(); }
		if (Op() && WalkTo(mo, "drawing_inFromTheCorridorOnFoot", 3304, 4424)) Next();
		if (Op() && WalkTo(mo, "drawing_alongTheCounterOnFoot", 3172, 4424)) Next();
		if (Op() && WalkTo(mo, "drawing_betweenCounterAndBenchOnFoot", 3172, 4192)) Next();
		if (Op() && WalkTo(mo, "drawing_toTheFrontOf122OnFoot", 3296, 4128)) Next();
		if (Op()) { Check("drawing_inTheRoomBefore122", abs(mo.pos.z - 256) < 0.001 && Inside(mo.pos, 2944, 4096, 3712, 4512), PStr(mo.pos)); Next(); }
		// the upper floor: RED in 103, the double into the side room
		if (Op() && DeskAt(mo, "desk2_resetsAgain", 2)) Next();
		if (Op() && TakeDoor(mo, red)) Next();
		if (Op() && PoseAt(mo, FRONT + 103)) Next();
		if (Op() && HangIn(mo, "redHungIn103", 103)) Next();
		if (Op() && Through(mo, "red103_cross", FRONT + 103, 1)) Next();
		if (Op() && WalkTo(mo, "reg3_walkToTheAnswer", 1216, 1968)) Next();
		if (Op() && WaitSigned("reg3_signedByRED", 3)) Next();
		if (Op() && DoorUp("reg3_basementOpen", 1903, 1)) Next();
		// the basement: BLUE in 104, and up the grand stair
		if (Op() && DeskAt(mo, "desk3_resetsAgain", 3)) Next();
		if (Op() && TakeDoor(mo, blue)) Next();
		if (Op() && Stand(mo, 6)) Next();
		if (Op() && PoseAt(mo, FRONT + 104)) Next();
		if (Op() && HangIn(mo, "blueHungIn104", 104)) Next();
		if (Op() && Through(mo, "blue104_cross", FRONT + 104, 1)) Next();
		if (Op() && WalkTo(mo, "reg4_upTheGrandStair", 1888, 4512)) Next();
		if (Op()) { Check("reg4_onTheTopLanding", abs(mo.pos.z - 256) < 0.001 && abs(dbl.pos.z - 256) < 0.001, String.Format("player %s, double %s", PStr(mo.pos), PStr(dbl.pos))); Next(); }
		if (Op() && WaitSigned("reg4_signedByBLUE", 4)) Next();
		if (Op() && DoorUp("reg4_gardenNoSizeAndBalconyOpen", 1904, 3)) Next();        // the garden's, the hall with no size's, the balcony's
		// register 5: a TEAL leaf in 105 and 106, five laps east
		if (Op() && TakeDoor(mo, h.LabLeaf(8, 0))) Next();
		if (Op() && Stand(mo, 6)) Next();
		if (Op() && HangIn(mo, "tealHungIn105", 105)) Next();
		if (Op() && TakeDoor(mo, h.LabLeaf(8, 1))) Next();
		if (Op() && HangIn(mo, "tealHungIn106", 106)) Next();
		if (Op() && DeskAt(mo, "desk3_resetsBeforeTheLaps", 3)) Next();
		if (Op()) { PoseF(mo, 3328, 3296, 0); Next(); }
		if (Op() && Laps(mo, "reg5_fiveLapsEast", 5, 3328, 3296, 0, 2720, 0, 0)) Next();
		if (Op() && WaitSigned("reg5_signedByFiveLaps", 5)) Next();
		if (Op() && DoorUp("reg5_eastStrongroomOpen", 1905, 1)) Next();
		// out of the link hall on foot by its side door, back in, and out again at a walk (2026-11-23: its
		// lintel came down with its two steps, and Vadim, in the hall with both leaves hung, could not get out)
		if (Op() && WalkTo(mo, "linkHall_outByTheSideDoor", 3328, 3488, 100)) Next();
		if (Op() && Stand(mo, 8)) Next();
		if (Op()) { Check("linkHall_downInTheVestibule", mo.pos.z == 0, PStr(mo.pos)); Next(); }
		if (Op() && WalkTo(mo, "linkHall_backInByTheSideDoor", 3328, 3296, 100)) Next();
		if (Op()) { Check("linkHall_upInTheHall", mo.pos.z == 64, PStr(mo.pos)); Next(); }
		if (Op() && WalkTo(mo, "linkHall_outAtAWalk", 3312.5, 3488, 200, 3)) Next();
		if (Op() && Stand(mo, 8)) Next();
		if (Op()) { Check("linkHall_downAgain", mo.pos.z == 0, PStr(mo.pos)); Next(); }
		// register 7: GREEN taken down from 102, through the balcony's door (register 4's, open since) and over the
		// balcony into the pond court, hung in 113
		if (Op() && DeskAt(mo, "desk3_resetsThirdTime", 3)) Next();
		if (Op() && TakeDoor(mo, green)) Next();
		if (Op() && Forward(mo, 3406, 18)) Next();
		if (Op() && Stand(mo, 30)) Next();
		if (Op()) { Check("throughTheBalconyDoorIntoThePondCourtWithGreen", Inside(mo.pos, 4928, 3712, 6848, 5568) && mo.pos.z == 0 && h.carried == green, PStr(mo.pos)); Next(); }
		if (Op() && PoseAt(mo, FRONT + 113)) Next();
		if (Op() && HangIn(mo, "greenHungIn113", 113)) Next();
		if (Op() && Through(mo, "green113_cross", FRONT + 113, 1)) Next();
		if (Op() && WalkTo(mo, "reg7_walkToTheAnswer", 2592, 2912)) Next();
		if (Op() && WaitSigned("reg7_signedByGREEN", 7)) Next();
		if (Op() && DoorUp("reg7_kioskOpen", 1907, 1)) Next();
		// register 6: YELLOW from the kiosk into 113; both ORANGE leaves through it into the tower yard
		if (Op() && TakeDoor(mo, yellow)) Next();
		if (Op() && Stand(mo, 6)) Next();
		if (Op() && PoseAt(mo, FRONT + 113)) Next();
		if (Op() && HangIn(mo, "yellowHungIn113", 113)) Next();
		if (Op() && TakeDoor(mo, h.LabLeaf(9, 0))) Next();
		if (Op() && Stand(mo, 6)) Next();
		if (Op() && Through(mo, "orange1_throughYellow", FRONT + 113, 1)) Next();
		if (Op()) { Check("inTheTowerYardWithOrange", Inside(mo.pos, 5760, 64, 7168, 1728) && h.carried == h.LabLeaf(9, 0), PStr(mo.pos)); Next(); }
		if (Op() && PoseAt(mo, FRONT + 107)) Next();
		if (Op() && HangIn(mo, "orangeHungIn107", 107)) Next();
		if (Op() && Through(mo, "backThroughYellow", FARS + 4, 1)) Next();
		if (Op() && TakeDoor(mo, h.LabLeaf(9, 1))) Next();
		if (Op() && Through(mo, "orange2_throughYellow", FRONT + 113, 1)) Next();
		if (Op() && PoseAt(mo, FRONT + 108)) Next();
		if (Op() && HangIn(mo, "orangeHungIn108", 108)) Next();
		// out of the tower yard by its turnstile, the pass stamped in the garden, in again by the squeeze
		if (Op() && Forward(mo, 3404, 12)) Next();
		if (Op() && Stand(mo, 10)) Next();
		if (Op()) { Check("outOfTheTowerYard", Inside(mo.pos, 1536, 64, 5696, 2176), PStr(mo.pos)); Next(); }
		if (Op() && DeskAt(mo, "desk4_resets", 4)) Next();
		if (Op() && Forward(mo, 3403, 12)) Next();
		if (Op()) { Check("inTheTowerYardBySqueeze", Inside(mo.pos, 5760, 64, 7168, 1728), PStr(mo.pos)); Next(); }
		if (Op()) { PoseF(mo, 6368, 512, 90); Next(); }
		if (Op() && Laps(mo, "reg6_threeLapsDown", 3, 6368, 896, 0, 0, 1632, -384)) Next();
		if (Op() && WaitSigned("reg6_signedByThreeLaps", 6)) Next();
		if (Op() && DoorUp("reg6_towerStrongroomOpen", 1906, 1)) Next();
		// the way out: VIOLET and PINK in the brass frames
		if (Op() && TakeDoor(mo, violet)) Next();
		if (Op() && Stand(mo, 6)) Next();
		if (Op() && HangIn(mo, "violetHungIn190", 190)) Next();
		if (Op() && TakeDoor(mo, pink)) Next();
		if (Op() && Stand(mo, 6)) Next();
		if (Op() && HangIn(mo, "pinkHungIn191", 191)) Next();
		// VIOLET's ambush (2026-11-24): its last wave, the arch-vile, holds back 9 s, so up to 20 + 25 + 315 = 360
		// tics after VIOLET was first carried; every one of them must have come (the cyberdemon and the arch-vile
		// are there from "Short stay" up)
		if (Op() && Stand(mo, 400)) Next();
		if (Op())
		{
			Company("11 12 13 14 15 16 18 19 51 55 56 57", "52 53 54");
			int left15 = AmbushLeft(15);
			Check("company15_all", ambushAt[15] > 0 && left15 == 0, String.Format("%d of %d came, %d left", ambushAt[15] - left15, ambushAt[15], left15));
			// YELLOW's ambush (2026-11-25): its last wave holds back 10 s (20 + 25 + 350 tics), long past by now
			int left14 = AmbushLeft(14);
			Check("company14_all", ambushAt[14] > 0 && left14 == 0, String.Format("%d of %d came, %d left", ambushAt[14] - left14, ambushAt[14], left14));
			Check("allSeven", Reg(1).signed && Reg(2).signed && Reg(3).signed && Reg(4).signed && Reg(5).signed && Reg(6).signed && Reg(7).signed);
			Summary();
			Next();
		}
		if (Op() && PoseAt(mo, FRONT + 190)) Next();
		if (Op())
		{
			mo.vel.xy = Actor.AngleToVector(mo.angle, RUN);
			if (opT > 120) { Check("outByTheNightRoom", false, PStr(mo.pos)); Next(); }
		}
	}

	// --- MODE=2: what must not work ----------------------------------------------------
	void Refused(Actor mo)
	{
		AjarDoor red = h.DoorOf(1), green = h.DoorOf(3);
		// RED in 102: the forecourt runs out before the stack does
		if (Op() && TakeDoor(mo, red)) Next();
		if (Op() && PoseAt(mo, FRONT + 102)) Next();
		if (Op() && HangIn(mo, "redHungIn102", 102)) Next();
		if (Op() && Through(mo, "red102_cross", FRONT + 102, 1)) Next();
		if (Op() && WalkTo(mo, "red102_acrossTheForecourt", 864, 1408)) Next();
		if (Op() && Stand(mo, 45)) Next();
		if (Op() && NotSigned("reg2_notByRED_forecourt", 2)) Next();
		if (Op() && WalkTo(mo, "red102_ontoTheDais", 736, 1408)) Next();
		if (Op() && Stand(mo, 45)) Next();
		if (Op() && NotSigned("reg2_notByRED_dais", 2)) Next();
		// GREEN in 103: the reading corridor has no room to the right
		if (Op() && DeskAt(mo, "desk1_resets", 1)) Next();
		if (Op() && TakeDoor(mo, green)) Next();
		if (Op() && PoseAt(mo, FRONT + 103)) Next();
		if (Op() && HangIn(mo, "greenHungIn103", 103)) Next();
		if (Op() && Through(mo, "green103_cross", FRONT + 103, 1)) Next();
		if (Op() && WalkTo(mo, "green103_eastAlongTheCorridor", 1888, 2860)) Next();
		if (Op() && Stand(mo, 45)) Next();
		if (Op() && NotSigned("reg3_notByGREEN_near", 3)) Next();
		if (Op() && WalkTo(mo, "green103_further", 2400, 2860)) Next();
		if (Op() && Stand(mo, 45)) Next();
		if (Op() && NotSigned("reg3_notByGREEN_far", 3)) Next();
		// 4 and 6 laps of the link hall
		if (Op() && TakeDoor(mo, h.LabLeaf(8, 0))) Next();
		if (Op() && HangIn(mo, "tealHungIn105", 105)) Next();
		if (Op() && TakeDoor(mo, h.LabLeaf(8, 1))) Next();
		if (Op() && HangIn(mo, "tealHungIn106", 106)) Next();
		if (Op() && DeskAt(mo, "desk3_resets", 3)) Next();
		if (Op()) { PoseF(mo, 3328, 3296, 0); Next(); }
		if (Op() && Laps(mo, "fourLaps", 4, 3328, 3296, 0, 2176, 0, 0)) Next();
		if (Op() && Stand(mo, 45)) Next();
		if (Op() && NotSigned("reg5_notByFourLaps", 5)) Next();
		if (Op() && DeskAt(mo, "desk3_resetsAgain", 3)) Next();
		if (Op()) { PoseF(mo, 3328, 3296, 0); Next(); }
		// (on the way to six, the fifth lap carries the double over the plate at a run: not signed either)
		if (Op() && Laps(mo, "sixLaps", 6, 3328, 3296, 0, 3264, 0, 0)) Next();
		if (Op() && Stand(mo, 45)) Next();
		if (Op() && NotSigned("reg5_notBySixLaps_norByPassingOverAtFive", 5)) Next();
		// 2 laps of the water tower's flight
		if (Op() && TakeDoor(mo, h.LabLeaf(9, 0))) Next();
		if (Op() && HangIn(mo, "orangeHungIn107", 107)) Next();
		if (Op() && TakeDoor(mo, h.LabLeaf(9, 1))) Next();
		if (Op() && HangIn(mo, "orangeHungIn108", 108)) Next();
		if (Op() && DeskAt(mo, "desk4_resets", 4)) Next();
		if (Op()) { PoseF(mo, 6368, 512, 90); Next(); }
		if (Op() && Laps(mo, "twoLapsDown", 2, 6368, 896, 0, 0, 1088, -256)) Next();
		if (Op() && Stand(mo, 45)) Next();
		if (Op() && NotSigned("reg6_notByTwoLaps", 6)) Next();
		// over register 1's plate without stopping, then stopped on it
		if (Op() && DeskAt(mo, "desk2_resets", 2)) Next();
		if (Op() && TakeDoor(mo, red)) Next();
		if (Op() && HangIn(mo, "redHungIn101", 101)) Next();
		if (Op() && Through(mo, "red101_cross", FRONT + 101, 1)) Next();
		if (Op() && WalkTo(mo, "red101_overThePlateAtARun", 880, 1408)) Next();
		if (Op() && NotSigned("reg1_passingOverSignsNothing", 1)) Next();
		if (Op() && WalkTo(mo, "red101_backToTheAnswer", 1104, 1408)) Next();
		if (Op() && WaitSigned("reg1_stoppedOnItSigns", 1)) Next();
		if (Op())
		{
			Check("noneOfTheRestSigned", !Reg(2).signed && !Reg(3).signed && !Reg(5).signed && !Reg(6).signed);
			Next();
		}
		// GREEN in 102 kept on upstairs (2026-11-24: Vadim, the stack signed, stood beyond the grand stair's head and
		// register 4 signed itself; the stack now stands 23 up, GREEN in 102 carries that, and a plate here takes the
		// double within 16, AjarPaper.PLATE_TOL): the stack signed, the player stands 2 s at each patch where it used to
		// put the double on register 3's or 4's plate (now 23 off it)
		if (Op() && DeskAt(mo, "desk2_resetsForTheLeaks", 2)) Next();
		if (Op() && TakeDoor(mo, green)) Next();
		if (Op() && PoseAt(mo, FRONT + 102)) Next();
		if (Op() && HangIn(mo, "greenHungIn102", 102)) Next();
		if (Op() && Through(mo, "green102_cross", FRONT + 102, 1)) Next();
		if (Op() && WalkTo(mo, "green102_toTheStackAnswer", 2592, 2912)) Next();
		if (Op() && WaitSigned("reg2_signedByGREEN", 2)) Next();
		if (Op()) { PoseF(mo, 2112, 4736, 0); Next(); }
		if (Op() && Stand(mo, 70)) Next();
		if (Op() && NotSigned("reg4_notByGREEN102_upperCorridor", 4)) Next();
		if (Op() && NotSigned("reg3_notByGREEN102_upperCorridor", 3)) Next();
		if (Op()) { PoseF(mo, 4560, 5200, 90); Next(); }
		if (Op() && Stand(mo, 70)) Next();
		if (Op() && NotSigned("reg3_notByGREEN102_upperStore", 3)) Next();
		if (Op() && NotSigned("reg4_notByGREEN102_upperStore", 4)) Next();
		if (Op()) { PoseF(mo, 4560, 4704, 0); Next(); }
		if (Op() && Stand(mo, 70)) Next();
		if (Op() && NotSigned("reg3_notByGREEN102_corridorBySideRoom", 3)) Next();
		if (Op() && NotSigned("reg4_notByGREEN102_corridorBySideRoom", 4)) Next();
		// ... and the other way, as the third patch was found: the pass stamped, in by GREEN's far side, out of 102
		if (Op() && DeskAt(mo, "desk3_resetsBeforeTheOtherWay", 3)) Next();
		if (Op() && Through(mo, "greenFarSide_into102", FARS + 3, 1)) Next();
		if (Op()) { Check("green102_outOnTheDais", abs(mo.pos.z - 23) < 0.001 && TIs(0, 0, 224, -23), String.Format("player %s, %s", PStr(mo.pos), TStr())); Next(); }
		if (Op()) { PoseF(mo, 4560, 4704, 0); Next(); }
		if (Op() && Stand(mo, 70)) Next();
		if (Op() && NotSigned("reg3_notByGREEN102_backways_corridorBySideRoom", 3)) Next();
		if (Op() && NotSigned("reg4_notByGREEN102_backways_corridorBySideRoom", 4)) Next();
		// the balcony's door (register 4's): shut before register 4 is signed, a walk at it stops in the corridor ...
		if (Op() && Forward(mo, 3406, 18)) Next();
		if (Op() && Stand(mo, 10)) Next();
		if (Op())
		{
			Check("balconyDoor_shutBeforeRegister4", !Reg(4).signed && Inside(mo.pos, 4700, 4640, 4864, 4832) && abs(mo.pos.z - 256) < 0.001, PStr(mo.pos));
			Next();
		}
		// ... and open after: register 4 by its answer (BLUE in 104, up the grand stair), then the walk drops into the court
		if (Op() && DeskAt(mo, "desk3_resetsForRegister4", 3)) Next();
		if (Op() && TakeDoor(mo, h.DoorOf(2))) Next();
		if (Op() && Stand(mo, 6)) Next();
		if (Op() && PoseAt(mo, FRONT + 104)) Next();
		if (Op() && HangIn(mo, "blueHungIn104", 104)) Next();
		if (Op() && Through(mo, "blue104_cross", FRONT + 104, 1)) Next();
		if (Op() && WalkTo(mo, "reg4_upTheGrandStair", 1888, 4512)) Next();
		if (Op() && WaitSigned("reg4_signedByBLUE", 4)) Next();
		if (Op() && DoorUp("reg4_gardenNoSizeAndBalconyOpen", 1904, 3)) Next();
		if (Op() && Forward(mo, 3406, 18)) Next();
		if (Op() && Stand(mo, 30)) Next();
		if (Op()) { Check("balconyDoor_openAfterRegister4", Inside(mo.pos, 4928, 3712, 6848, 5568) && mo.pos.z == 0, PStr(mo.pos)); Next(); }
		// the tolerance itself (16 here, the lab's 32): T set by the script so that the double stands on the middle of
		// register 3's plate 17 over it (not signed), then 16 over it (signed)
		if (Op()) { PoseF(mo, 4560, 4704, 90); dbl.tAng = 0; dbl.tOff = (0, 224); dbl.tDz = 17; dbl.Posed(mo); Info("T set by the script: 17 over register 3's plate"); Next(); }
		if (Op() && Stand(mo, 70)) Next();
		if (Op() && NotSigned("reg3_notSigned17Over", 3)) Next();
		if (Op()) { dbl.tDz = 16; dbl.Posed(mo); Info("T set by the script: 16 over register 3's plate"); Next(); }
		if (Op() && WaitSigned("reg3_signed16Over", 3)) Next();
	}

	// --- MODE=3: the building's own ---------------------------------------------------------
	int goTics, comeTics;
	void Building(Actor mo)
	{
		AjarDoor red = h.DoorOf(1);
		// the covered way: going north it is the stretch, 768 more; the double goes up the real one
		if (Op() && Through(mo, "coveredWay_north", 3301, 2, 1, 150))
		{
			goTics = opT;
			Next();
		}
		if (Op())
		{
			Check("coveredWay_theDoubleAheadInTheLobby", Inside(dbl.pos, 640, 2560, 1408, 3200) && dbl.pos.y - mo.pos.y > 700 && TIs(0, 0, 784, 0),
				String.Format("player %s, double %s, %s", PStr(mo.pos), PStr(dbl.pos), TStr()));
			Next();
		}
		if (Op() && WalkTo(mo, "coveredWay_toTheLodgeAnswer", 992, 2288)) Next();
		if (Op() && WaitSigned("reg8_lodgeSigned", 8)) Next();
		if (Op() && DoorUp("reg8_lodgeOpen", 1908, 1)) Next();
		if (Op() && WalkTo(mo, "coveredWay_south", 992, 2192)) { comeTics = opT; Next(); }
		if (Op())
		{
			Check("coveredWay_longerGoingThanComing", goTics > comeTics + 40, String.Format("north %d tics (from y 2192 into the lobby's end of it), south %d tics (y 2288 to 2192)", goTics, comeTics));
			Next();
		}
		if (Op() && DeskAt(mo, "desk2_putsItBack", 2)) Next();
		// the porter's lodge: in by its door, onto its plate (a secret)
		if (Op()) { PoseF(mo, 992, 3184, 270); Next(); }
		if (Op() && WalkTo(mo, "lodge_walkIn", 992, 3072)) Next();
		if (Op() && Stand(mo, 3)) Next();
		if (Op()) { Check("lodge_secretFound", level.found_secrets == 1, String.Format("%d of %d", level.found_secrets, level.total_secrets)); Next(); }
		// the boat store, bigger inside: the double walks out of the little one's back wall onto the island
		if (Op() && Through(mo, "boatStore_intoTheBigStore", 3305, 1)) Next();
		if (Op()) { Check("boatStore_inTheBigStore", Inside(mo.pos, 4032, 2240, 5056, 2496), PStr(mo.pos)); Next(); }
		if (Op() && WalkTo(mo, "boatStore_toItsFarEnd", 5008, 2368)) Next();
		if (Op()) { Check("boatStore_theDoubleOnTheIsland", Inside(dbl.pos, 5824, 4736, 6144, 5056) && abs(dbl.pos.z) < 0.001, PStr(dbl.pos)); Next(); }
		if (Op() && WaitSigned("reg9_islandSigned", 9)) Next();
		if (Op())
		{
			let it = level.CreateSectorTagIterator(1909);
			int i = it.Next();
			let li = level.CreateLineIdIterator(1909);
			int j = li.Next();
			if (i < 0 || j < 0) { Check("footbridgeUp", false, "no footbridge or no railing"); Next(); return; }
			Sector s = level.sectors[i];
			Line l = level.lines[j];
			double fz = s.floorplane.ZatPoint(s.centerspot);
			if (fz < 0 && opT < 70) return;
			bool open = !(l.flags & Line.ML_BLOCKING);
			Check("footbridgeUp", fz == 0 && open, String.Format("its floor %.1f after %d tics; the railing %s", fz, opT, open ? "gone" : "still there"));
			Next();
		}
		if (Op() && Through(mo, "boatStore_backOut", 3307, 1)) Next();
		if (Op()) { Check("boatStore_backOutUndoesIt", dbl.IsIdentity() && Inside(mo.pos, 4928, 3712, 6848, 5568), String.Format("%s, player %s", TStr(), PStr(mo.pos))); Next(); }
		if (Op()) { PoseF(mo, 5984, 4180, 90); Next(); }
		if (Op() && WalkTo(mo, "footbridge_ontoTheIsland", 5984, 4896)) Next();
		if (Op() && Stand(mo, 3)) Next();
		if (Op())
		{
			Check("island_reachedOnFoot", Inside(mo.pos, 5824, 4736, 6144, 5056) && mo.pos.z == 0 && level.found_secrets == 2,
				String.Format("player %s, secrets %d of %d", PStr(mo.pos), level.found_secrets, level.total_secrets));
			Next();
		}
		// the gazebo: each wall of the hall with no size is one of its faces, and back
		for (int n = 1; n <= 4; n++)
		{
			if (Op() && Through(mo, String.Format("gazebo%d_outOfTheHallWithNoSize", n), 3310 + n, 1)) Next();
			if (Op())
			{
				Check(String.Format("gazebo%d_inTheGarden", n), mo.pos.z == 0 && (mo.pos.xy - (4320, 1056)).Length() < 220 && Inside(mo.pos, 1536, 64, 5696, 2176), PStr(mo.pos));
				Next();
			}
			if (Op() && Through(mo, String.Format("gazebo%d_intoItsFace", n), 3320 + n, 1)) Next();
			if (Op()) { Check(String.Format("gazebo%d_inTheHallWithNoSize", n), mo.pos.z == 256 && Inside(mo.pos, 2432, 4160, 2816, 4544), PStr(mo.pos)); Next(); }
		}
		// the pass desks
		if (Op() && DeskAt(mo, "desk4_resetsAfterTheGazebo", 4)) Next();
		for (int n = 1; n <= 7; n++)        // (5 to 7: the courts', 2026-12-05)
		{
			if (n == 4) continue;
			// (off the last desk first, 96 north of this one (desk 1: south, its wall is north), or the last desk resets
			// the T set here before this one is tried: until 2026-12-05 desks 1 to 3 were tried with T already 0)
			if (Op()) { Actor d = Spot(DESKS + n); if (d) PoseF(mo, d.pos.x, d.pos.y + (n == 1 ? -96 : 96), n == 1 ? 90 : 270); Next(); }
			if (Op()) { dbl.tOff = (96, 0); Info("T set by the script, to try the desk"); Next(); }
			if (Op() && DeskAt(mo, String.Format("desk%d_resets", n), n)) Next();
		}
		// the courts: in by the squeeze with empty hands, not with a door; out by the turnstile with one, not back
		if (Op() && Forward(mo, 3401, 12)) Next();
		if (Op()) { Check("eastYard_inBySqueezeEmptyHanded", Inside(mo.pos, 6912, 2752, 7872, 3712), PStr(mo.pos)); Next(); }
		if (Op() && TakeDoor(mo, red)) Next();
		if (Op() && Forward(mo, 3401, 12)) Next();
		if (Op()) { Check("eastYard_notBySqueezeWithADoor", Inside(mo.pos, 3776, 3456, 6860, 3648), PStr(mo.pos)); Next(); }
		if (Op() && Forward(mo, 3402, 12)) Next();
		if (Op() && Stand(mo, 10)) Next();
		if (Op()) { Check("eastYard_outByTurnstileWithADoor", Inside(mo.pos, 3776, 3456, 6848, 3648) && mo.pos.z == 0 && h.carried == red, PStr(mo.pos)); Next(); }
		if (Op() && Forward(mo, 3407, 12)) Next();
		if (Op()) { Check("eastYard_notBackByTurnstile", Inside(mo.pos, 3776, 3456, 6850, 3648), PStr(mo.pos)); Next(); }
		if (Op()) { h.BeltPutBack(red); Next(); }
		if (Op() && Forward(mo, 3403, 12)) Next();
		if (Op()) { Check("towerYard_inBySqueezeEmptyHanded", Inside(mo.pos, 5760, 64, 7168, 1728), PStr(mo.pos)); Next(); }
		if (Op() && TakeDoor(mo, red)) Next();
		if (Op() && Forward(mo, 3403, 12)) Next();
		if (Op()) { Check("towerYard_notBySqueezeWithADoor", Inside(mo.pos, 1536, 64, 5708, 2176), PStr(mo.pos)); Next(); }
		if (Op() && Forward(mo, 3404, 12)) Next();
		if (Op() && Stand(mo, 10)) Next();
		if (Op()) { Check("towerYard_outByTurnstileWithADoor", Inside(mo.pos, 1536, 64, 5696, 2176) && mo.pos.z == 0 && h.carried == red, PStr(mo.pos)); Next(); }
		if (Op() && Forward(mo, 3408, 12)) Next();
		if (Op()) { Check("towerYard_notBackByTurnstile", Inside(mo.pos, 1536, 64, 5698, 2176), PStr(mo.pos)); Next(); }
		// the balcony's door is register 4's (2026-11-24), not signed in this run: opened by the script
		if (Op()) { level.ExecuteSpecial(11 /* Door_Open */, null, null, false, 1904, 64); Next(); }
		if (Op() && DoorUp("balconyDoor_openedByTheScript", 1904, 3)) Next();
		if (Op() && Forward(mo, 3406, 18)) Next();
		if (Op() && Stand(mo, 30)) Next();
		if (Op()) { Check("pondCourt_inByTheDropWithADoor", Inside(mo.pos, 4928, 3712, 6848, 5568) && mo.pos.z == 0 && h.carried == red, PStr(mo.pos)); Next(); }
		if (Op() && Forward(mo, 3405, 12)) Next();
		if (Op() && Stand(mo, 10)) Next();
		if (Op()) { Check("pondCourt_outByTurnstileWithADoor", Inside(mo.pos, 3776, 3456, 6848, 3648) && mo.pos.z == 0 && h.carried == red, PStr(mo.pos)); Next(); }
		if (Op())
		{
			// (the third, Room 13's megasphere, is MODE=5's)
			Check("bothSecrets", level.found_secrets == 2 && level.total_secrets == 3, String.Format("%d of %d", level.found_secrets, level.total_secrets));
			Next();
		}
	}

	// --- MODE=4: views (tools/smoke_MAP19_4.cfg shoots at 78 + 80 n) ---------------------------
	int vc0;
	void Stride(Actor mo, int st, int at, int n)
	{
		if (st > at && st <= at + n) mo.vel.xy = Actor.AngleToVector(mo.angle, RUN);
		if (st == at + n + 1) mo.vel.xy = (0, 0);
	}
	// from MapSpot tid, forward until `want` crossings and `more` tics
	void ViewCross(Actor mo, int st, int at, int tid, int want, int more = 3)
	{
		if (st == at) { PoseAt(mo, tid); vc0 = dbl.crossings; crossAt = -1; }
		if (st <= at || st >= 70 || crossAt == -2) return;
		if (dbl.crossings - vc0 >= want && crossAt < 0) crossAt = st;
		if (crossAt >= 0 && st - crossAt >= more) { mo.vel.xy = (0, 0); crossAt = -2; return; }
		mo.vel.xy = Actor.AngleToVector(mo.angle, RUN);
	}
	void Look(Actor mo, int st, double x, double y, double ang, double pitch = 0)
	{
		if (st >= 70) { PoseF(mo, x, y, ang); mo.pitch = pitch; }
	}
	void Hang(Actor mo, AjarDoor d, int frame)
	{
		if (d.frame && d.frame.args[0] == frame) return;
		TakeDoor(mo, d);
		h.UseFrame(h.FindFrame(frame), mo);
		if (h.carried) h.BeltPutBack(h.carried);
	}

	void Views(Actor mo)
	{
		int i = (tic - 3) / 80, st = (tic - 3) % 80;
		if (tic == 3) mo.GiveInventoryType("Allmap");
		if (st == 0) { dbl.Reset(); dbl.Posed(mo); Console.Printf("AJARTEST view=%d t=%d", i, tic); }
		if (st == 79) Info(String.Format("view %d: player %s, double %s, %s", i, PStr(mo.pos), PStr(dbl.pos), TStr()));
		switch (i)
		{
		case 0:     // the start: the pass hall, its west brass frame (the street doors behind)
			Look(mo, st, 1200, 300, 158);
			break;
		case 1:     // ... and its east brass frame
			Look(mo, st, 600, 300, 22);
			break;
		case 2:     // the forecourt, RED by 101: the duty room's glass, the double inside on the plate
			if (st == 1) Hang(mo, h.DoorOf(1), 101);
			ViewCross(mo, st, 2, FRONT + 101, 1);
			Look(mo, st, 1104, 1408, 185);
			break;
		case 3:     // just out of the covered way: the double ahead, at the porter's lodge
			ViewCross(mo, st, 2, 3301, 2);
			Look(mo, st, 992, 2288, 90);
			break;
		case 4:     // the reading corridor, GREEN by 102, where the answer is made (on the far side's axis, y 2912), a level
		            // look straight at the glass: the double on register 2's plate, 23 up, seen whole
			if (st == 1) Hang(mo, h.DoorOf(3), 102);
			ViewCross(mo, st, 2, FRONT + 102, 1);
			Look(mo, st, 2592, 2912, 270);
			break;
		case 5:     // the link hall after two laps: the double down the sealed gallery, through the glass
			if (st == 1) { Hang(mo, h.LabLeaf(8, 0), 105); Hang(mo, h.LabLeaf(8, 1), 106); }
			if (st == 2) { PoseF(mo, 3328, 3296, 0); vc0 = dbl.crossings; }
			if (st > 2 && st < 70 && dbl.crossings - vc0 < 2) mo.vel.xy = (RUN, 0);
			else if (st > 2 && st < 70) mo.vel.xy = (0, 0);
			Look(mo, st, 3540, 3230, 0);
			break;
		case 6:     // the grand stair, BLUE by 104: the double climbs the air beside it
			if (st == 1) Hang(mo, h.DoorOf(2), 104);
			ViewCross(mo, st, 2, FRONT + 104, 1);
			Look(mo, st, 1840, 4200, 20);
			break;
		case 7:     // the water tower after one lap, at the foot looking at 107 and the glass: what the player sees
			if (st == 1) { Hang(mo, h.LabLeaf(9, 0), 107); Hang(mo, h.LabLeaf(9, 1), 108); }
			if (st == 2) { PoseF(mo, 6368, 512, 90); vc0 = dbl.crossings; }
			if (st > 2 && st < 70 && dbl.crossings - vc0 < 1) mo.vel.xy = (0, RUN);
			else if (st > 2 && st < 70) mo.vel.xy = (0, 0);
			Look(mo, st, 6368, 900, 90, 10);
			break;
		case 8:     // ... and from the head, down the flight in line with the glass beside 107
			if (st == 2) { PoseF(mo, 6368, 512, 90); vc0 = dbl.crossings; }
			if (st > 2 && st < 70 && dbl.crossings - vc0 < 1) mo.vel.xy = (0, RUN);
			else if (st > 2 && st < 70) mo.vel.xy = (0, 0);
			Look(mo, st, 6296, 500, 90, 8);
			break;
		case 9:     // the pond court from the balcony
			Look(mo, st, 5000, 4736, 0, 12);
			break;
		case 10:    // the garden: the avenue between its two arches
			Look(mo, st, 2752, 640, 90);
			break;
		case 11:    // the garden: the gazebo
			Look(mo, st, 4320, 700, 90);
			break;
		case 12:    // the east yard, GREEN hung in 112
			Look(mo, st, 7000, 2850, 40);
			break;
		case 13:    // the tower yard: the water tower and its strongroom
			Look(mo, st, 5900, 300, 30);
			break;
		case 14:    // the upper floor's corridor
			Look(mo, st, 1700, 4736, 0);
			break;
		case 15:    // the basement: the long cellar
			Look(mo, st, 800, 5250, 0);
			break;
		case 16:    // the upper corridor's east end: the balcony's door (register 4's) and its plaque
			Look(mo, st, 4560, 4704, 20);
			break;
		case 17:    // ... and from close to the glass
			if (st == 1) Hang(mo, h.DoorOf(3), 102);
			ViewCross(mo, st, 2, FRONT + 102, 1);
			Look(mo, st, 2592, 2856, 290);
			break;
		case 18:    // the automap (the cfg opens it), after RED by 101: the double's mark
			if (st == 1) Hang(mo, h.DoorOf(1), 101);
			ViewCross(mo, st, 2, FRONT + 101, 1);
			Look(mo, st, 1104, 1408, 185);
			break;
		// the courts' pass desks (2026-12-05), each with its plaque, posed from the view's second tic (on a loaded
		// machine the cfg's shot came before tic 70)
		case 19:    // the east yard's, by the south wall
			if (st >= 2) { PoseF(mo, 7392, 3104, 270); mo.pitch = 6; }
			break;
		case 20:    // ... the pond court's, by the south wall west of the boat store
			if (st >= 2) { PoseF(mo, 5632, 4112, 270); mo.pitch = 6; }
			break;
		case 21:    // ... the tower yard's, on the south strip west of YELLOW's far side
			if (st >= 2) { PoseF(mo, 6080, 480, 270); mo.pitch = 6; }
			break;
		}
		if (tic == 3 + 80 * 22) Console.Printf("AJARTEST viewsDone=1");
	}

	// --- MODE=5: round the corner (register 10, Room 13) ------------------------------------------------
	// T as each step makes it (map_paper.py turned()): after k laps, the turn (into 106, out of 125) and m laps,
	// p -> R(270) p + (2560 + 544 (k - 4), 6624 - 544 m), 8 down. The answer meant is (4, 2) with the player on
	// H (map_paper.py REG10_H), 64 west of the hall's middle
	const H10X = 3264;
	const H10Y = 3296;
	const SILLX = 3312;         // on frame 125's sill (the player over its recess), the double over the plate's box
	const SILLY = 3240;
	AjarDoor leafA, leafB;
	bool branchOn;
	int branchTics, branchBad, branchInBranch;
	double branchMaxOff;
	int sweepN;
	double sweepNear;
	Vector3 kPos;
	double kA, kDz;
	Vector2 kOff;

	void Keep() { kPos = dbl.pos; kA = dbl.tAng; kOff = dbl.tOff; kDz = dbl.tDz; }
	bool Same() { return dbl.pos == kPos && dbl.tAng == kA && dbl.tOff == kOff && dbl.tDz == kDz; }
	void SetT(Actor mo, double a, double x, double y, double z) { dbl.tAng = a; dbl.tOff = (x, y); dbl.tDz = z; dbl.Posed(mo); }

	void Watch(Actor mo)
	{
		if (!dbl) return;
		if (branchOn && lapPhase == 0)
		{
			// the laps after the turn: the double goes down the sealed gallery's last 96 (sunk 8 into its floor: the
			// branch, the room and the plate are a step under it) and the branch, at 56 on every tic
			branchTics++;
			double off = abs(dbl.pos.z - 56);
			if (dbl.pos.y < 3200) off = max(off, abs(dbl.pos.z - FloorAt(dbl.pos.xy)));
			branchMaxOff = max(branchMaxOff, off);
			if (dbl.pos.x < 5760 + 16 || dbl.pos.x > 5952 - 16 || dbl.pos.y < 1856 || dbl.pos.y > 3392 || off > 0.001) branchBad++;
			if (dbl.pos.y < 3200 && dbl.pos.y > 2368) branchInBranch++;
		}
		let ph = AjarPassHandler(EventHandler.Find("AjarPassHandler"));
		if (ph && ph.decoyTakes != takesSeen)
		{
			// who took it, and where the bait stood
			takesSeen = ph.decoyTakes;
			string who = "";
			for (int i = 0; i < ph.mons.Size(); i++)
				if (ph.mons[i] && dbl.bait && ph.mons[i].target == dbl.bait && ph.monSawBait[i] == level.maptime)
					who = who .. String.Format(" %s at %s", ph.mons[i].GetClassName(), PStr(ph.mons[i].pos));
			Info(String.Format("bait taken (%d in all) by%s; the bait at %s, in the level %d", ph.decoyTakes, who, dbl.bait ? PStr(dbl.bait.pos) : "-",
				dbl.bait ? level.IsPointInLevel(dbl.bait.pos) : -1));
		}
		for (int i = 0; i < watchMons.Size(); i++)
		{
			if (watchFirst[i] || !watchMons[i] || !watchMons[i].target) continue;
			Actor t = watchMons[i].target;
			watchFirst[i] = t == mo ? 1 : dbl.bait && t == dbl.bait ? 2 : 3;
			watchAt[i] = tic;
			Info(String.Format("%s %s at %s woke: after %s", watchWhere[i] == 1 ? "lobby" : "lane", watchMons[i].GetClassName(), PStr(watchMons[i].pos),
				watchFirst[i] == 1 ? "the player" : watchFirst[i] == 2 ? "the bait" : t.GetClassName() .. ""));
		}
	}

	// The hall swept 8 apart, the player wherever he can stand (off the pier; on the sill at its height when he is
	// over it): from how many places is the double on register 10's plate (its box, within its 4)?
	void SweepHall(Actor mo)
	{
		let r = Reg(10);
		sweepN = 0;
		sweepNear = 1e9;
		for (double x = 3088; x <= 3568; x += 8)
		{
			for (double y = 3232; y <= 3376; y += 8)
			{
				bool overPier = x + 16 > 3264 && x - 16 < 3392 && y - 16 < 3232;
				bool onSill = x - 16 >= 3296 && x + 16 <= 3360 && y - 16 < 3232;
				if (overPier && !onSill) continue;
				mo.SetOrigin((x, y, onSill ? 72 : 64), false);
				dbl.Posed(mo);
				if (r.OnIt(dbl)) sweepN++;
				sweepNear = min(sweepNear, (dbl.pos - (r.pos.xy, r.plateZ)).Length());
			}
		}
	}
	void Sweep10(Actor mo, string name, int k, int m)
	{
		SetT(mo, 270, 2560 + 544 * (k - 4), 6624 - 544 * m, -8);
		string t = TStr();
		SweepHall(mo);
		PoseF(mo, 3328, 3296, 0);
		bool meant = k == 4 && m == 2;
		Check(name, meant ? sweepN > 0 : sweepN == 0, String.Format("T set by the script for %d laps, the turn, %d laps: %s; the double on the plate from %d places in the hall (the nearest it comes to the plate's middle at its height: %.1f)",
			k, m, t, sweepN, sweepNear));
		dbl.Reset();
		dbl.Posed(mo);
		Reg(10).held = 0;
	}

	string Lines()
	{
		let ph = AjarPassHandler(EventHandler.Find("AjarPassHandler"));
		return String.Format("\"%s\" \"%s\"", ph.PassLine(), ph.RegisterLine());
	}

	int crossN;
	void Corner(Actor mo)
	{
		let ph = AjarPassHandler(EventHandler.Find("AjarPassHandler"));
		if (Op()) { leafA = h.LabLeaf(8, 0); leafB = h.LabLeaf(8, 1); Next(); }
		if (Op() && TakeDoor(mo, leafA)) Next();
		if (Op() && Stand(mo, 6)) Next();
		if (Op() && HangIn(mo, "tealHungIn105", 105)) Next();
		if (Op() && TakeDoor(mo, leafB)) Next();
		if (Op() && HangIn(mo, "tealHungIn106", 106)) Next();
		// register 5 first, by its own five laps (and so the screen's line names register 10 after it)
		if (Op() && DeskAt(mo, "desk3_resets", 3)) Next();
		if (Op()) { PoseF(mo, 3328, 3296, 0); Next(); }
		if (Op() && Laps(mo, "reg5_fiveLapsEast", 5, 3328, 3296, 0, 2720, 0, 0)) Next();
		if (Op() && WaitSigned("reg5_stillSignsByItsFiveLaps", 5)) Next();
		// a lap more or less either side of the turn: from nowhere in the hall (and the answer meant: from somewhere)
		if (Op()) { Sweep10(mo, "reg10_sweep_k4m1_nowhere", 4, 1); Next(); }
		if (Op()) { Sweep10(mo, "reg10_sweep_k4m3_nowhere", 4, 3); Next(); }
		if (Op()) { Sweep10(mo, "reg10_sweep_k3m2_nowhere", 3, 2); Next(); }
		if (Op()) { Sweep10(mo, "reg10_sweep_k5m2_nowhere", 5, 2); Next(); }
		if (Op()) { Sweep10(mo, "reg10_sweep_k4m2_theAnswerMeant", 4, 2); Next(); }
		// four laps east
		if (Op() && DeskAt(mo, "desk3_resetsBeforeTheCorner", 3)) Next();
		if (Op()) { PoseF(mo, 3328, 3296, 0); Next(); }
		if (Op() && Laps(mo, "reg10_fourLaps", 4, 3328, 3296, 0, 2176, 0, 0)) Next();
		if (Op() && Stand(mo, 2)) Next();
		if (Op())
		{
			// the double in the sealed gallery 2176 east, at the hall's height; the plate 352 on, 1024 to its right, 8 under it
			Check("reg10_linesBeforeTheTurn", ph.RegisterLine() == "REGISTER 10: 352 ahead of it, 1024 right, 8 down", String.Format("%s; the double %s", Lines(), PStr(dbl.pos)));
			Next();
		}
		// the leaf from 105 hung in 125: T and the double as they were
		if (Op()) { Keep(); h.UseFrame(h.FindFrame(105), mo); h.UseFrame(h.FindFrame(125), mo); Next(); }
		if (Op() && Stand(mo, 3)) Next();
		if (Op())
		{
			Check("leafTo125_TKept", Same() && h.FindFrame(125).door == leafA && !h.FindFrame(105).door && h.FindFrame(106).door == leafB && !h.carried,
				String.Format("%s, the double %s; said \"%s\"", TStr(), PStr(dbl.pos), h.said));
			Next();
		}
		// into 106 at a run, out of 125 facing north onto its sill: one crossing, a quarter turn and 8 up; stopped at once
		if (Op())
		{
			if (opT == 0) { PoseF(mo, 3328, 3296, 0); crossN = dbl.crossings; unexp0 = dbl.unexplained; }
			if (dbl.crossings == crossN && opT < 60) mo.vel.xy = Actor.AngleToVector(mo.angle, RUN);
			else
			{
				mo.vel = (0, 0, 0);
				Check("turn_into106_outOf125", dbl.crossings - crossN == 1 && TIs(270, 2560, 6624, -8) && OnT(mo) && dbl.unexplained == unexp0 && abs(Actor.DeltaAngle(mo.angle, 90)) < 0.001,
					String.Format("%d crossing(s) in %d tics; %s; player %s facing %.1f, double %s", dbl.crossings - crossN, opT, TStr(), PStr(mo.pos), mo.angle, PStr(dbl.pos)));
				Next();
			}
		}
		if (Op() && Stand(mo, 2)) Next();
		if (Op())
		{
			Check("turn_onTheSill_theDoubleLevelInTheGallery", abs(mo.pos.z - 72) < 0.001 && abs(dbl.pos.z - 64) < 0.001 && Inside(dbl.pos, 3712, 3200, 6400, 3392),
				String.Format("player %s, double %s; %s", PStr(mo.pos), PStr(dbl.pos), Lines()));
			Next();
		}
		if (Op() && WalkTo(mo, "turn_offTheSillToTheHallsMiddle", 3328, 3296)) Next();
		if (Op()) { mo.angle = 0; dbl.Posed(mo); Next(); }
		if (Op() && Stand(mo, 2)) Next();
		if (Op())
		{
			Check("turn_offTheSill_theDouble8UnderTheGallery", abs(mo.pos.z - 64) < 0.001 && abs(dbl.pos.z - 56) < 0.001 && (dbl.pos.xy - (5856, 3296)).Length() < 0.001,
				String.Format("player %s, double %s", PStr(mo.pos), PStr(dbl.pos)));
			// the double at the corner facing south down the branch; the plate 1024 ahead of it, at its height
			Check("reg10_linesAfterTheTurn", ph.RegisterLine() == "REGISTER 10: 1024 ahead of it, 0 left, level", Lines());
			Next();
		}
		// the leaf back from 125 into 105
		if (Op()) { Keep(); h.UseFrame(h.FindFrame(125), mo); h.UseFrame(h.FindFrame(105), mo); Next(); }
		if (Op() && Stand(mo, 3)) Next();
		if (Op())
		{
			Check("leafBackTo105_TKept", Same() && h.FindFrame(105).door == leafA && !h.FindFrame(125).door && !h.carried, String.Format("%s, the double %s", TStr(), PStr(dbl.pos)));
			Next();
		}
		// two laps east: the double two laps south, down the branch into Room 13; the player on to the sill's spot
		if (Op()) { PoseF(mo, 3328, 3296, 0); branchOn = true; Next(); }
		if (Op() && Laps(mo, "reg10_twoLapsSouth_thenOntoTheSill", 2, SILLX, SILLY, 270, 2560, 5536, -8)) Next();
		if (Op())
		{
			branchOn = false;
			Check("reg10_theDoubleInTheBranchEveryTic", branchBad == 0 && branchInBranch > 20,
				String.Format("%d tics watched, %d of them off the way or off 56 (the most off %.6f), %d in the branch itself", branchTics, branchBad, branchMaxOff, branchInBranch));
			Next();
		}
		if (Op() && Stand(mo, 70)) Next();
		if (Op())
		{
			let r = Reg(10);
			Check("reg10_fromTheSill_theDouble8OverThePlate", abs(mo.pos.z - 72) < 0.001 && abs(dbl.pos.z - 64) < 0.001 && abs(dbl.pos.x - r.pos.x) <= 64 && abs(dbl.pos.y - r.pos.y) <= 64,
				String.Format("player %s, double %s, the plate (%.0f,%.0f,%.0f); %s", PStr(mo.pos), PStr(dbl.pos), r.pos.x, r.pos.y, r.plateZ, Lines()));
			Next();
		}
		if (Op() && NotSigned("reg10_notSignedFromTheSill", 10)) Next();
		// off the sill onto H: the double on the plate's middle, at its height
		if (Op() && WalkTo(mo, "reg10_walkToTheAnswer", H10X, H10Y)) Next();
		if (Op())
		{
			Check("reg10_onH_theDoubleOnThePlate", abs(mo.pos.z - 64) < 0.001 && (dbl.pos - (5856, 2272, 56)).Length() < 0.001 && TIs(270, 2560, 5536, -8),
				String.Format("player %s, double %s, %s; %s", PStr(mo.pos), PStr(dbl.pos), TStr(), Lines()));
			Next();
		}
		if (Op() && WaitSigned("reg10_signedRoundTheCorner", 10)) Next();
		if (Op() && DoorUp("reg10_room13sDoorOpen", 1910, 1)) Next();
		if (Op() && NotSigned("reg1_stillUnsigned", 1)) Next();
		// the walk in from the garden: up the dais's steps, through the door
		if (Op() && DeskAt(mo, "desk4_resets", 4)) Next();
		if (Op()) { PoseF(mo, 5300, 2096, 0); Next(); }
		if (Op() && WalkTo(mo, "garden_toTheDaisSteps", 5528, 2096)) Next();
		if (Op() && WalkTo(mo, "garden_upOntoTheDais", 5656, 2096)) Next();
		if (Op()) { Check("garden_onTheDais", abs(mo.pos.z - 56) < 0.001, PStr(mo.pos)); Next(); }
		if (Op() && WalkTo(mo, "room13_inByItsDoor", 5800, 2112)) Next();
		if (Op()) { Check("room13_inside", Inside(mo.pos, 5760, 1856, 6080, 2368) && abs(mo.pos.z - 56) < 0.001, PStr(mo.pos)); Next(); }
		// the megasphere on its stand: the room's secret
		if (Op() && WalkTo(mo, "room13_ontoTheStand", 6000, 2128)) Next();
		if (Op() && Stand(mo, 3)) Next();
		if (Op())
		{
			int megas = 0;
			let it = ThinkerIterator.Create("Megasphere");
			Actor a;
			while (a = Actor(it.Next())) if (Inside(a.pos, 5760, 1856, 6080, 2368)) megas++;     // (the island has one too)
			Check("room13_megasphereAndSecret", megas == 0 && level.found_secrets == 1 && level.total_secrets == 3 && abs(mo.pos.z - 72) < 0.001,
				String.Format("megaspheres left in the room %d; secrets %d of %d; health %d; player %s", megas, level.found_secrets, level.total_secrets, mo.health, PStr(mo.pos)));
			Next();
		}
		// the glass where the branch meets the room: the way up the branch is shut
		if (Op()) { PoseF(mo, 5856, 2300, 90); Next(); }
		if (Op() && Forward(mo, 0, 30)) Next();
		if (Op()) { Check("room13_theGlassStopsTheWayUpTheBranch", Inside(mo.pos, 5760, 2208, 5952, 2368.01 - 16), PStr(mo.pos)); Next(); }
		// the company: register 10's (cause 60), in the garden's north-east, for the walk in
		if (Op() && Stand(mo, 210)) Next();
		if (Op())
		{
			int came = ambushAt[60] - AmbushLeft(60);
			Check("company60", ambushAt[60] > 0 && came > 0, String.Format("%d of %d came", came, ambushAt[60]));
			Next();
		}
	}

	// --- MODE=6: the decoy in the level (PLAN.md: the pass lab's MODE=7, here with the level's own monsters) ---------
	const WORDS = "Something took the white figure for you.\nThey go by the pass too.";
	Array<Actor> watchMons;
	Array<int> watchFirst, watchAt, watchWhere;
	int handed0, baitN0, takesSeen;

	void DecoyStart()
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || a.health <= 0) continue;
			int w = Inside(a.pos, 640, 2560, 1408, 3200) ? 1 : Inside(a.pos, 3776, 3456, 6848, 3648) ? 2 : 0;
			if (!w) continue;
			watchMons.Push(a); watchFirst.Push(0); watchAt.Push(0); watchWhere.Push(w);
		}
	}
	int FirstCount(int where, int first)
	{
		int n = 0;
		for (int i = 0; i < watchMons.Size(); i++) if (watchWhere[i] == where && watchFirst[i] == first) n++;
		return n;
	}
	int OnBait()
	{
		let ph = AjarPassHandler(EventHandler.Find("AjarPassHandler"));
		int n = 0;
		for (int i = 0; i < ph.mons.Size(); i++) if (ph.mons[i] && dbl.bait && ph.mons[i].target == dbl.bait) n++;
		return n;
	}

	void DecoyRun(Actor mo)
	{
		let ph = AjarPassHandler(EventHandler.Find("AjarPassHandler"));
		if (Op())
		{
			Check("decoy_onAndSeen", ph.decoy && !(mo.player.cheats & CF_NOTARGET) && (mo.player.cheats & CF_GODMODE),
				String.Format("lobby residents %d, lane residents %d", FirstCount(1, 0), FirstCount(2, 0)));
			Next();
		}
		// the player shut in Room 13; T set by the script so that the double stands in the forecourt's west wall
		// (in front of its residents), then out of the level west of it, then in the forecourt
		if (Op()) { PoseF(mo, 5856, 2112, 0); SetT(mo, 0, 672 - 5856, 1784 - 2112, 0); Info("T set by the script: the double in the forecourt's west wall"); Next(); }
		if (Op() && Stand(mo, 70)) Next();
		if (Op())
		{
			Check("decoy_inAWallTakesNobody", ph.decoyTakes == 0 && dbl.bait && !level.IsPointInLevel(dbl.bait.pos), String.Format("takes %d; the bait %s", ph.decoyTakes, dbl.bait ? PStr(dbl.bait.pos) : "none"));
			SetT(mo, 0, -128 - 5856, 1784 - 2112, 0);
			Info("T set by the script: the double out of the level west of the forecourt");
			Next();
		}
		if (Op() && Stand(mo, 70)) Next();
		if (Op())
		{
			Check("decoy_outOfTheLevelTakesNobody", ph.decoyTakes == 0 && dbl.bait && !level.IsPointInLevel(dbl.bait.pos), String.Format("takes %d; the bait %s", ph.decoyTakes, dbl.bait ? PStr(dbl.bait.pos) : "none"));
			SetT(mo, 0, 960 - 5856, 1400 - 2112, 0);
			Info("T set by the script: the double in the forecourt, in front of its residents");
			Next();
		}
		if (Op() && (ph.decoyTakes > 0 || opT >= 140))
		{
			Check("decoy_inTheForecourtTaken", ph.decoyTakes > 0 && level.IsPointInLevel(dbl.bait.pos), String.Format("first take after %d tics", opT));
			Check("decoy_wordsAtTheFirst", ph.decoyWords == 1 && h.said == WORDS, String.Format("said \"%s\"", h.said));
			Next();
		}
		if (Op() && Stand(mo, 70)) Next();
		// a desk puts the double back on the player: every one after the bait is after him
		if (Op()) { baitN0 = OnBait(); handed0 = ph.decoyHandedBack; Next(); }
		if (Op() && DeskAt(mo, "desk1_resets", 1)) Next();
		if (Op())
		{
			// (as many as were after the bait when the desk was reached: one may take it, or leave it for another
			// monster that hurt it, in the tics before)
			Check("decoy_aDeskHandsThemBack", baitN0 > 0 && ph.decoyHandedBack - handed0 >= 1 && OnBait() == 0 && !dbl.bait,
				String.Format("%d after the bait 3 tics before the desk, %d handed back; after the bait now %d", baitN0, ph.decoyHandedBack - handed0, OnBait()));
			Next();
		}
		// the covered way going north: the double 784 ahead, in the lobby
		if (Op() && Through(mo, "coveredWay_north", 3301, 2, 1, 150)) Next();
		if (Op())
		{
			Check("coveredWay_theDoubleInTheLobby", Inside(dbl.pos, 640, 2560, 1408, 3200) && TIs(0, 0, 784, 0), String.Format("player %s, double %s", PStr(mo.pos), PStr(dbl.pos)));
			Next();
		}
		if (Op() && Stand(mo, 140)) Next();
		if (Op())
		{
			Check("decoy_aLobbyResidentTakesTheBaitBeforeThePlayer", FirstCount(1, 2) >= 1,
				String.Format("lobby residents first after the bait %d, after the player %d, after something else %d, asleep still %d", FirstCount(1, 2), FirstCount(1, 1), FirstCount(1, 3), FirstCount(1, 0)));
			Next();
		}
		if (Op() && DeskAt(mo, "desk2_resets", 2)) Next();
		// (the link hall's own residents go: they stand in the way of the laps, and the pump is about the lane's)
		if (Op())
		{
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			int n = 0;
			while (a = Actor(it.Next())) if (a.bIsMonster && Inside(a.pos, 3072, 3200, 3584, 3392)) { a.ClearCounters(); a.Destroy(); n++; }
			Info(String.Format("the link hall's %d residents taken away", n));
			Next();
		}
		// the pump: five laps of the link hall, the double down the sealed gallery past the lane's windows
		if (Op() && TakeDoor(mo, h.LabLeaf(8, 0))) Next();
		if (Op() && Stand(mo, 6)) Next();
		if (Op() && HangIn(mo, "tealHungIn105", 105)) Next();
		if (Op() && TakeDoor(mo, h.LabLeaf(8, 1))) Next();
		if (Op() && HangIn(mo, "tealHungIn106", 106)) Next();
		if (Op() && DeskAt(mo, "desk3_resetsBeforeThePump", 3)) Next();
		if (Op()) { PoseF(mo, 3328, 3296, 0); Info(String.Format("lane residents before the pump: after the bait %d, the player %d", FirstCount(2, 2), FirstCount(2, 1))); Next(); }
		if (Op() && Laps(mo, "pump_fiveLaps", 5, 3328, 3296, 0, 2720, 0, 0)) Next();
		if (Op() && Stand(mo, 70)) Next();
		if (Op())
		{
			Check("decoy_aLaneResidentTakesTheBaitThroughItsWindows", FirstCount(2, 2) >= 1,
				String.Format("lane residents first after the bait %d, after the player %d, after something else %d, asleep still %d", FirstCount(2, 2), FirstCount(2, 1), FirstCount(2, 3), FirstCount(2, 0)));
			Check("decoy_wordsOnceInAll", ph.decoyWords == 1, String.Format("%d times", ph.decoyWords));
			Console.Printf("AJARTEST info decoyTakes=%d decoyBacks=%d decoyHandedBack=%d", ph.decoyTakes, ph.decoyBacks, ph.decoyHandedBack);
			Next();
		}
	}

	// --- MODE=7: views of round the corner (tools/smoke_MAP19_7.cfg shoots at 78 + 80 n) ---------------------
	PassCam cam;
	void CamAt(Actor mo, double x, double y, double z, double ang, double pitch = 0)
	{
		if (!cam) cam = PassCam(Actor.Spawn("PassCam", (x, y, z)));
		cam.SetOrigin((x, y, z), false);
		cam.angle = ang;
		cam.pitch = pitch;
		mo.player.camera = cam;
	}
	// (posed from the view's tic 10 on: the screenshot comes some tics before the view's end)
	void LookC(Actor mo, int st, double x, double y, double ang, double pitch = 0)
	{
		if (st >= 10) { PoseF(mo, x, y, ang); mo.pitch = pitch; }
	}
	void CornerViews(Actor mo)
	{
		int i = (tic - 3) / 80, st = (tic - 3) % 80;
		if (st == 0) { mo.player.camera = mo; dbl.Reset(); dbl.Posed(mo); Console.Printf("AJARTEST view=%d t=%d", i, tic); }
		if (st == 79) Info(String.Format("view %d: player %s, double %s, %s; %s", i, PStr(mo.pos), PStr(dbl.pos), TStr(), Lines()));
		if (Reg(10)) Reg(10).held = 0;          // (the double on the plate in a view is not to sign it)
		switch (i)
		{
		case 0:     // the link hall: frame 125 in its pier on its sill, the plaque beside it
			LookC(mo, st, 3328, 3376, 270, 6);
			break;
		case 1:     // ... and close: the sill a step up from the hall's floor
			LookC(mo, st, 3344, 3290, 260, 18);
			break;
		case 2:     // after four laps and the turn: the double at the corner, seen from the lane through its new window
			if (st >= 10) { PoseF(mo, 3328, 3296, 0); SetT(mo, 270, 2560, 6624, -8); CamAt(mo, 5856, 3560, 0, 270); }
			break;
		case 3:     // ... one lap on: the double in the branch, seen from the sealed gallery's corner
			if (st >= 10) { PoseF(mo, 3328, 3296, 0); SetT(mo, 270, 2560, 6080, -8); CamAt(mo, 5856, 3360, 64, 270, 4); }
			break;
		case 4:     // the answer: the double on the plate, seen from Room 13 (the glass, the branch beyond)
			if (st >= 10) { PoseF(mo, H10X, H10Y, 0); SetT(mo, 270, 2560, 5536, -8); CamAt(mo, 5856, 1920, 56, 90, 4); }
			break;
		case 5:     // Room 13 from its door: the plate and its lamp, the stand and the megasphere, the cabinet
			LookC(mo, st, 5784, 2112, 20, 6);
			break;
		case 6:     // the garden: the dais, its steps, the door, the window and the plaque, from the lawn
			LookC(mo, st, 5240, 2000, 0, 0);
			break;
		case 7:     // from the dais through the window into Room 13
			LookC(mo, st, 5660, 1928, 0, 4);
			break;
		case 8:     // the hall with no size: the new cabinet by the east face's doorway
			LookC(mo, st, 2520, 4260, 40, 6);
			break;
		case 9:     // the garden: the new bed on the lawn west of the dais, the hedge south of it
			LookC(mo, st, 5200, 1790, 20, 6);
			break;
		}
		if (tic == 3 + 80 * 10) { mo.player.camera = mo; Console.Printf("AJARTEST viewsDone=1"); }
	}

	// --- MODE=66, the fought walk (foughtwalk.zs; PLAN.md, "The fought walk: MAP19's walk") --------------------------------
	// Mode 1's way with the monsters in and no god mode, on foot, as MAP20's MODE 64. A door goes from frame to frame in his
	// hands only (mode 1 sends what it swaps out back to where it leant), so the ops are written anew (FoughtWay, below) in
	// mode 1's order, with its checks by their names. An op writes down errands; Feet does them one after the other, and until
	// they are done, and while the hand holds the walk, the ops' clock (tic, opT) stands: a leg ends when he is there.
	bool fought;
	const WALKKEY = 0x1900;

	// The ways of the level: points on foot, and what joins them. "a b" both ways; "a b v" from a to b only, a drop; "a b oN"
	// while the steel of register N stands open; "a b e" with empty hands only (a squeeze); "a b cA" from a to b only, through
	// one of the building's own one-sided doorways, heading A
	static const string POINTS[] = {
		// the pass hall, the forecourt, the covered way and its stretch
		"st 896 352", "red 1096 304", "red0 1000 300", "ph 896 560", "f190 544 512", "f191 1248 512", "phn 896 740", "fcs 896 880", "fcm 960 1408", "f101 736 1408", "reg1 1104 1408",
		"farR 1248 1408", "reg3 1216 1968", "bar 992 2016", "cws 992 2150", "str0 1456 1290", "str1 1456 1900", "cwn 992 2300",
		// the lobby, the vestibule, the gallery, the reading corridor
		"lo0 992 2620", "desk2 1216 2624", "lo1 1150 2750", "loe 1344 2688", "lnw 800 3080", "lne 1160 3080", "ve 1540 2688", "f102 1696 2688",
		"ga0 800 3296", "gab 896 3296", "ga1 1160 3296", "gas 2144 3296", "gar 2880 3296", "rp 2880 3096", "rce 2880 2912", "rcd2 2848 2856", "rcd1 2656 2856", "reg2 2592 2912", "farG 1792 2912",
		// the canteen, the garden's steps
		"ca0 3130 2912", "ca1 3130 2816", "ca2 3392 2816", "ca3 3392 2640", "cag 3456 2592", "gs0 3456 2470", "gs1 3456 2200",
		// the link vestibule, the link hall, the lane, the east yard and its strongroom
		"lv 2912 3500", "lvd 3328 3488", "desk3 3456 3536", "lve 3680 3552", "lh 3328 3296", "f105 3104 3296", "f106 3552 3296", "la0 3810 3552", "la1 6048 3552", "la2 6800 3496", "lat 6800 3600",
		"eyi 6950 3496", "eyc 7040 3360", "f112 7840 3232", "eyo 6944 3600", "sd5 6960 3232", "sr5 6800 3232", "violet 6712 3240",
		// the basement
		"bs0 896 3500", "bs1 928 3810", "bs2 928 4400", "bp 928 4860", "lc0 928 5200", "lc1 500 5300", "lc2 300 5300", "blue 180 5256",
		// the stair hall, the grand stair, the upper corridor, the drawing office
		"sh 2144 3500", "f104 2144 3872", "sf0 1776 3820", "sf1 1776 3960", "tl 1856 4500", "reg4 1888 4512", "farB 1888 3968", "up0 1888 4736", "upd 3328 4736", "up3 4000 4736", "f103 4000 4800",
		"upe 4800 4736", "dr0 3304 4424", "dr1 3172 4424", "dr2 3172 4192", "dr3 3296 4128", "tealW 3096 4408", "tealE 3560 4408",
		// the pond court: the balcony, the bank round the pond, the kiosk
		"bal 5000 4736", "pdr 5140 4736", "pws 5240 5040", "psw 5440 5060", "ki0 5248 5080", "yellow 5248 5230", "pwn 5240 4200", "orA 5184 3896", "pn0 5540 4160", "pn1 6460 4160", "pn2 5800 3780", "pto 6048 3740",
		"pn3 6200 3800", "pe1 6736 4230", "f113 6816 4608", "pe2 6736 4700", "pe3 6736 5300", "orB 6600 5440", "ps1 6500 5320", "ps0 5440 5320",
		// the garden
		"gd0 3456 2130", "desk4 3648 2112", "g0 3960 2040", "g1 3960 1800", "g2 4560 1500", "g3 5530 1440", "g4 5530 640", "tsq 5672 1432", "tol 5664 672",
		// the tower yard, the water tower and the strongroom
		"tsi 5790 1432", "ty1 5960 1300", "ty2 5960 520", "tyo 5790 672", "td 6170 512", "th 6368 512", "tf 6368 896", "f108 6368 480", "f107 6368 928", "tyw 5960 260", "tys 6600 240", "farY 6816 96", "tye 6592 420", "tse 6592 1312",
		"ts1 6710 1312", "pink 6800 1344", "tyq 7100 400", "f111 7120 1248" };
	static const string WAYS[] = {
		"st ph", "st red0", "red0 red", "red0 ph", "ph f190", "ph f191", "ph phn", "phn fcs", "fcs fcm", "fcm f101", "fcm reg1", "f101 reg1", "reg1 farR", "reg1 reg3", "reg3 bar", "fcm bar", "bar cws o1",
		"cws str0 c90", "str0 str1", "str1 cwn c90", "str0 cws c270", "cwn cws v", "cwn lo0", "lo0 desk2", "lo0 lo1", "desk2 lo1", "lo1 loe", "desk2 loe", "lo1 lne", "lo0 lnw", "lne ga1", "lnw ga0", "loe ve", "ve f102",
		"ga0 gab", "gab ga1", "ga1 gas", "gas gar", "gar rp", "rp rce", "rce rcd2", "rcd2 rcd1", "rcd1 reg2", "reg2 farG", "rce ca0", "ca0 ca1", "ca1 ca2", "ca2 ca3", "ca3 cag", "cag gs0 o4", "gs0 gs1", "gs1 gd0",
		"gar lv", "lv lvd", "lv desk3", "lvd desk3", "lvd lve", "desk3 lve", "lvd lh", "lh f105", "lh f106", "lve la0", "la0 la1", "la1 la2", "la1 lat", "la2 lat", "la2 eyi e", "eyi eyc", "eyi eyo", "eyc eyo", "eyc f112", "eyc sd5",
		"eyo lat v", "sd5 sr5 o5", "sr5 violet",
		"gab bs0 o3", "bs0 bs1", "bs1 bs2", "bs2 bp", "bp lc0", "lc0 lc1", "lc1 lc2", "lc2 blue",
		"gas sh o2", "sh f104", "sh sf0", "f104 sf0", "sf0 sf1", "sf1 tl", "farB sf1", "farB reg4", "tl reg4", "tl up0", "reg4 up0", "up0 upd", "upd up3", "up3 f103", "up3 upe", "upd dr0", "dr0 dr1", "dr1 dr2", "dr2 dr3", "dr1 tealW", "dr0 tealE",
		"upe bal o4", "bal pdr v", "pdr pws", "pdr pwn", "pws ki0", "pws psw", "ki0 psw", "ki0 yellow o7", "pwn orA", "pwn pn0", "orA pn0", "orA pn2", "pn0 pn1", "pn0 pn2", "pn2 pto", "pto pn3", "pn3 pn1", "pn1 pe1", "pe1 f113", "f113 pe2", "pe1 pe2", "pe2 pe3",
		"pe3 orB", "pe3 ps1", "ps1 orB", "ps1 ps0", "ps0 psw", "pto la1 v",
		"gd0 desk4", "gd0 g0", "desk4 g0", "g0 g1", "g1 g2", "g2 g3", "g3 tsq", "g3 g4", "g4 tol", "tsq tsi e", "tyo tol v",
		"tsi ty1", "ty1 ty2", "ty2 tyo", "ty2 td", "tyo td", "td th", "th tf", "th f108", "tf f107", "ty2 tyw", "tyw tys", "tys farY", "tys tye", "tye tse", "tse ts1 o6", "ts1 pink", "tys tyq", "farY tyq", "tyq f111" };
	Array<string> pName;
	Array<double> pX, pY;
	Array<int> wayA, wayB, wayTag;
	Array<string> wayKind;
	int Point(string n)
	{
		int i = pName.Find(n);
		if (i == pName.Size()) { Info("no point " .. n); return 0; }
		return i;
	}
	Vector2 At(string n) { int i = Point(n); return (pX[i], pY[i]); }
	void ReadWays()
	{
		for (int i = 0; i < POINTS.Size(); i++)
		{
			Array<string> w;
			POINTS[i].Split(w, " ");
			pName.Push(w[0]); pX.Push(w[1].ToDouble()); pY.Push(w[2].ToDouble());
		}
		for (int i = 0; i < WAYS.Size(); i++)
		{
			Array<string> w;
			WAYS[i].Split(w, " ");
			wayA.Push(Point(w[0])); wayB.Push(Point(w[1]));
			wayKind.Push(w.Size() > 2 ? w[2].Left(1) : "");
			wayTag.Push(w.Size() > 2 ? w[2].Mid(1).ToInt() : 0);
		}
	}
	// the least opening of the sectors of register n's steel
	double Opening(int n)
	{
		double o = 1e6;
		let it = level.CreateSectorTagIterator(1900 + n);
		int i;
		while ((i = it.Next()) >= 0) { Sector s = level.sectors[i]; o = min(o, s.ceilingplane.ZatPoint(s.centerspot) - s.floorplane.ZatPoint(s.centerspot)); }
		return o < 1e6 ? o : 0;
	}
	bool CanGo(int w, bool back)
	{
		string t = wayKind[w];
		if (t == "v" || t == "c") return !back;
		if (t == "o") return Opening(wayTag[w]) >= 56;
		if (t == "e") return !h.carried;
		return true;
	}
	// is the straight way from him to p free (no wall, no step, no door's line in it)? `drops`: also over an edge
	bool ClearWay(PlayerPawn mo, Vector2 p, bool drops)
	{
		Vector2 a = mo.pos.xy, d = p - a;
		for (int i = 0; i < level.LinePortals.Size(); i++) if (AjarPassDouble.Passable(i) && AjarPassDouble.Crosses(a, p, level.LinePortals[i].mOrigin)) return false;
		double len = d.Length(), z = mo.floorz;
		bool pick = mo.bPickup, thru = mo.bThruActors, ok = true;
		mo.bPickup = false;
		mo.bThruActors = true;
		for (double s = 12; ok; s += 12)
		{
			FCheckPosition tm;
			ok = mo.CheckPosition(a + d * (min(s, len) / max(len, 1)), false, tm) && tm.floorz - z <= 24 && (drops || z - tm.floorz <= 24) && tm.ceilingz - tm.floorz >= mo.height;
			z = tm.floorz;
			if (s >= len) break;
		}
		mo.bPickup = pick;
		mo.bThruActors = thru;
		return ok;
	}
	Array<int> legTo;                  // the points still to come, the next one last
	int legFrom;                       // the point last passed (-1: none yet)
	bool FindLeg(PlayerPawn mo, int goal)
	{
		legTo.Clear();
		int n = pName.Size();
		Array<double> far;
		Array<int> on, seen;
		for (int i = 0; i < n; i++) { far.Push(1e9); on.Push(-1); seen.Push(0); }
		far[goal] = 0;
		for (;;)
		{
			int u = -1;
			for (int i = 0; i < n; i++) if (!seen[i] && far[i] < 1e9 && (u < 0 || far[i] < far[u])) u = i;
			if (u < 0) break;
			seen[u] = 1;
			for (int w = 0; w < wayA.Size(); w++)
			{
				int o = wayB[w] == u && CanGo(w, false) ? wayA[w] : wayA[w] == u && CanGo(w, true) ? wayB[w] : -1;
				if (o < 0) continue;
				double l = far[u] + (wayKind[w] == "c" ? 100 : ((pX[o], pY[o]) - (pX[u], pY[u])).Length());
				if (l < far[o]) { far[o] = l; on[o] = u; }
			}
		}
		// from where he is to the point that makes the shortest way, of those he can walk straight to
		for (int pass = 0; pass < 2; pass++)
		{
			Array<int> no;
			for (int c = 0; c < 40; c++)
			{
				int b = -1;
				double bl = 1e9;
				for (int i = 0; i < n; i++)
				{
					if (far[i] >= 1e9 || no.Find(i) < no.Size()) continue;
					double q = ((pX[i], pY[i]) - mo.pos.xy).Length();
					if (q <= 1300 && far[i] + q < bl) { bl = far[i] + q; b = i; }
				}
				if (b < 0) break;
				no.Push(b);
				if (!ClearWay(mo, (pX[b], pY[b]), pass == 1)) continue;
				Array<int> way;
				for (int i = b; i >= 0; i = on[i]) way.Push(i);
				for (int i = way.Size() - 1; i >= 0; i--) legTo.Push(way[i]);
				legFrom = -1;
				return true;
			}
		}
		return false;
	}

	enum EErrand { E_GO, E_TAKE, E_HANG, E_CROSS, E_LAPS }
	Array<int> errand, errArg;
	Array<string> errAt;
	Array<AjarDoor> errDoor;
	bool AddErrand(int kind, string at, int arg = 0, AjarDoor d = null) { errand.Push(kind); errAt.Push(at); errArg.Push(arg); errDoor.Push(d); return true; }
	bool Foot(string at) { return AddErrand(E_GO, at); }
	bool Fetch(AjarDoor d) { return AddErrand(E_TAKE, "", 0, d); }                    // from its frame or from where it leans; a door in the hand is hung there for it
	bool Bring(int frame) { return AddErrand(E_HANG, "f" .. frame, frame); }          // what he carries, into the frame; what hung there is in the hand then
	bool Enter(int frame) { return AddErrand(E_CROSS, "f" .. frame, FRONT + frame); } // through the door that hangs there
	bool EnterFar(string at, int colour) { return AddErrand(E_CROSS, at, FARS + colour); }  // ... in by its far side
	bool Lap(string to, int laps) { return AddErrand(E_LAPS, to, laps); }             // round and round until the pass has him `laps` laps on, then to that point

	int errTic, tries, refound, pressedAt, bestAt, noLeg, turnedBack, crossed0;
	double best;
	AjarDoor inHand;
	void NextErrand()
	{
		errand.Delete(0); errAt.Delete(0); errArg.Delete(0); errDoor.Delete(0);
		legTo.Clear();
		errTic = 0;
	}
	string DoorsAt(AjarDoor d)         // the point a door is taken at
	{
		if (d.frame) return "f" .. d.frame.args[0];
		switch (d.args[1])
		{
		case 1: return "red";
		case 2: return "blue";
		case 4: return "yellow";
		case 5: return "violet";
		case 6: return "pink";
		case 8: return d.pos.x < 3328 ? "tealW" : "tealE";
		case 9: return d.pos.x < 6000 ? "orA" : "orB";
		}
		return "f112";
	}
	void Steer(PlayerPawn mo, double ang, int f)
	{
		mo.angle = ang;
		mo.pitch = 0;
		mo.player.cmd.forwardmove = f;
		mo.player.cmd.sidemove = 0;
		mo.player.cmd.buttons = 0;
		mo.HandleMovement();
		mo.player.cmd.forwardmove = 0;
	}
	bool SameT() { return dbl.tAng == kA && (dbl.tOff - kOff).Length() < 1 && abs(dbl.tDz - kDz) < 1; }      // (Keep(), mode 5's)
	void PressUse(PlayerPawn mo)
	{
		mo.player.usedown = false;
		mo.player.cmd.buttons = BT_USE;
		mo.CheckUse();
		mo.player.cmd.buttons = 0;
	}
	int WayOf(int a, int b)
	{
		for (int w = 0; w < wayA.Size(); w++) if (wayA[w] == a && wayB[w] == b) return w;
		return -1;
	}
	// a tic toward the next point of the leg; true: there (the last one: at rest)
	bool Onward(PlayerPawn mo, int p, bool last)
	{
		Vector2 d = (pX[p], pY[p]) - mo.pos.xy;
		double l = d.Length();
		int w = legFrom >= 0 ? WayOf(legFrom, p) : -1;
		if (w >= 0 && wayKind[w] == "c" && l > 200) { bestAt++; Steer(mo, wayTag[w], WALKKEY); return false; }     // (through the one-sided doorway: straight on)
		if (l < best - 4) { best = l; bestAt = 0; }
		else bestAt++;
		if (l < 8 && (!last || mo.vel.xy.Length() < 1.5) || !last && l < 14) return true;
		if (AjarFoughtWalk.Get().Round(mo, (pX[p], pY[p]))) return false;
		double along = l > 0.01 ? (mo.vel.xy dot d) / l : 0;
		Steer(mo, l > 2 ? VectorAngle(d.x, d.y) : mo.angle, last && l < along * 10 + 4 ? (along > 0.5 ? -WALKKEY : 0) : WALKKEY);
		return false;
	}
	string Carrying() { return h.carried ? h.carried.Label() .. "" : "nothing"; }
	// a tic of the way to a point by name; 1 there, -1 given up
	int GoTic(PlayerPawn mo, string at)
	{
		int goal = Point(at);
		if (!legTo.Size())
		{
			if (((pX[goal], pY[goal]) - mo.pos.xy).Length() < 10 && abs(FloorAt((pX[goal], pY[goal])) - mo.pos.z) < 32) return 1;
			best = 1e9; bestAt = 0;
			if (!FindLeg(mo, goal))
			{
				if (noLeg++ % 350 == 0) Info(String.Format("no way to %s from %s, carrying %s", at, PStr(mo.pos), Carrying()));
				return noLeg > 350 ? -1 : 0;      // (what shut it may open)
			}
			noLeg = 0;
		}
		int n = legTo.Size() - 1;
		if (Onward(mo, legTo[n], n == 0)) { legFrom = legTo[n]; legTo.Pop(); best = 1e9; bestAt = 0; return n == 0 ? 1 : 0; }
		if (bestAt <= 140) return 0;
		if (refound++ < 6) { Info(String.Format("no nearer to %s on the way to %s, %s: anew", pName[legTo[n]], at, PStr(mo.pos))); legTo.Clear(); return 0; }
		Info(String.Format("given up toward %s on the way to %s, %s, carrying %s", pName[legTo[n]], at, PStr(mo.pos), Carrying()));
		return -1;
	}
	bool Did(int kind, int arg, AjarDoor d)
	{
		if (kind == E_TAKE) return h.carried == d;
		if (kind == E_HANG) { let f = h.FindFrame(arg); return f && inHand && f.door == inHand; }
		return false;
	}
	// a tic of a crossing: from the point before the frame straight on, until he is through and out of the recess beyond; 1 done
	int CrossTic(PlayerPawn mo, string at, Actor s)
	{
		if (crossAt == -2)          // on his way to the point before it
		{
			// a fight or a blow has taken him through it already: that is the crossing
			let l = dbl.lastSrc;
			if (dbl.crossings > crossed0 && l && (l.v1.p + l.delta / 2 - s.pos.xy).Length() < 80)
			{
				Info("through the door before his time, " .. PStr(mo.pos));
				crossAt = 0; c0 = dbl.crossings - 1; unexp0 = dbl.unexplained;
				kA = keptA; kOff = keptOff; kDz = keptDz;
				return 0;
			}
			int there = GoTic(mo, at);
			if (there) { crossAt = -1; tries = 0; mo.angle = s.angle; c0 = dbl.crossings; unexp0 = dbl.unexplained; Keep(); }
			return there < 0 ? -1 : 0;
		}
		if (dbl.crossings != c0)
		{
			// (back out through it: the hand going back to where it left him in the doorway, or a blow. In again)
			if (SameT()) { Info("back out through the door, " .. PStr(mo.pos) .. ": in again"); crossAt = -2; crossed0 = dbl.crossings; legTo.Clear(); return ++turnedBack > 8 ? -1 : 0; }
			// (out of the doorway beyond: a fight may have set him back into it)
			let l = dbl.lastSrc;
			Line o = l ? l.getPortalDestination() : null;
			if (++crossAt > 5 && (crossAt > 40 || !o || (o.v1.p + o.delta / 2 - mo.pos.xy).Length() > 36)) return 1;
			Steer(mo, mo.angle, WALKKEY);
			return 0;
		}
		// (a fight has taken him aside of the frame's middle: back before it first)
		Vector2 f = Actor.AngleToVector(s.angle), q = mo.pos.xy - s.pos.xy;
		if (abs(q.x * f.y - q.y * f.x) > 12 || ++tries > 70)
		{
			if (++turnedBack > 8) return -1;
			crossAt = -2;
			legTo.Clear();
			return 0;
		}
		Steer(mo, s.angle, WALKKEY);
		return 0;
	}
	// a tic of the laps: the link hall's eastward (its Pair 544 apart), the tower's down its flight. As many as the pass
	// says are still to go; one too many (a fight): back
	int LapsTic(PlayerPawn mo, string at, int want)
	{
		bool tower = at == "tf";
		int n = int(round((tower ? dbl.tOff.y : dbl.tOff.x) / 544));
		if (n == want && !dbl.tAng)
		{
			if (!turnedBack) { turnedBack = 1; legTo.Clear(); refound = noLeg = 0; }
			return GoTic(mo, at);
		}
		turnedBack = 0;
		if (++tries > 4200) return -1;
		bool on = n < want;
		Vector2 to = tower ? (6368, on ? 976 : 432) : (on ? 3616 : 3040, 3296);
		if (abs(tower ? mo.pos.x - 6368 : mo.pos.y - 3296) > 12 && (tower ? mo.pos.y > 464 && mo.pos.y < 944 : mo.pos.x > 3088 && mo.pos.x < 3568))
			to = tower ? (6368, clamp(mo.pos.y + (on ? 24 : -24), 480, 928)) : (clamp(mo.pos.x + (on ? 24 : -24), 3104, 3552), 3296);
		if (AjarFoughtWalk.Get().Round(mo, to)) return 0;
		Vector2 d = to - mo.pos.xy;
		Steer(mo, VectorAngle(d.x, d.y), WALKKEY);
		return 0;
	}
	// a tic of the errands; false: none left, the ops' clock goes on
	bool Feet(PlayerPawn mo)
	{
		if (!errand.Size()) return false;
		int kind = errand[0], arg = errArg[0];
		AjarDoor d = errDoor[0];
		if (!errTic++) { tries = refound = noLeg = turnedBack = 0; pressedAt = -999; inHand = h.carried; crossAt = -2; crossed0 = dbl.crossings; }
		if (kind == E_LAPS || kind == E_CROSS)
		{
			Actor s = kind == E_CROSS ? Spot(arg) : null;
			int r = kind == E_LAPS ? LapsTic(mo, errAt[0], arg) : CrossTic(mo, errAt[0], s);
			if (!r) return true;
			if (r < 0) Info(String.Format("given up: %s at %s, %s", kind == E_LAPS ? "the laps" : "the crossing", errAt[0], PStr(mo.pos)));
			NextErrand();
			return true;
		}
		if (kind != E_GO && Did(kind, arg, d)) { NextErrand(); return true; }
		if (kind != E_GO && level.maptime - pressedAt < 12) return true;
		string at = kind == E_TAKE ? DoorsAt(d) : errAt[0];
		int there = GoTic(mo, at);
		if (!there) return true;
		if (there < 0 || kind == E_GO) { NextErrand(); return true; }
		if (++tries > 8) { Info(String.Format("USE did nothing at %s, %s facing %.0f, carrying %s; said \"%s\"", at, PStr(mo.pos), mo.angle, Carrying(), h.said)); NextErrand(); return true; }
		// USE, facing it
		int fr = kind == E_TAKE ? (d.frame ? d.frame.args[0] : 0) : arg;
		Actor s = fr ? Spot(FRONT + fr) : null;
		mo.angle = s ? s.angle : VectorAngle(d.pos.x - mo.pos.x, d.pos.y - mo.pos.y);
		mo.pitch = 0;
		h.said = "";
		PressUse(mo);
		pressedAt = level.maptime;
		return true;
	}
	// what is asked later of a moment that may pass in a fight: the words as each register was signed, and at the parting
	string signedSaid[11], partingSaid;
	bool wasSigned[11], wasParted;
	// T before the last crossing: the hand sets him back when a blow throws him through a door (foughtwalk.zs, Holds), and
	// the pass, which counts only crossings, has to be set back with him
	double keptA, keptDz;
	Vector2 keptOff;
	int keptN;
	double nowA, nowDz;
	Vector2 nowOff;
	bool held;
	bool FoughtWaits(PlayerPawn mo)
	{
		let fw = AjarFoughtWalk.Get();
		if (!pName.Size()) ReadWays();
		for (int n = 1; n <= 10; n++) if (!wasSigned[n] && Reg(n) && Reg(n).signed) { wasSigned[n] = true; signedSaid[n] = h.said; Info(String.Format("register %d signed, %s", n, PStr(mo.pos))); }
		if (!wasParted && paper.partedAt) { wasParted = true; partingSaid = h.said; }
		if (dbl.crossings != keptN) { keptN = dbl.crossings; keptA = nowA; keptOff = nowOff; keptDz = nowDz; }
		nowA = dbl.tAng; nowOff = dbl.tOff; nowDz = dbl.tDz;
		fw.area = FoughtArea(mo.pos);
		Vector2 was = mo.pos.xy;
		bool holds = fw.Holds(mo, String.Format("step %d, %s", pc, fw.area));
		if ((mo.pos.xy - was).Length() > 64)
		{
			Info(String.Format("set back by the hand from %s: the pass too", PStr((was, mo.pos.z))));
			dbl.tAng = nowA = keptA; dbl.tOff = nowOff = keptOff; dbl.tDz = nowDz = keptDz;
			dbl.crossings = --keptN;                // (that crossing is taken back)
			dbl.Posed(mo);
		}
		// (the tic the hand lets go it has turned him back to his way, and the double follows him in the next)
		bool letGo = held && !holds;
		held = holds;
		return holds || letGo || Feet(mo);
	}
	string FoughtArea(Vector3 p)
	{
		double x = p.x, y = p.y;
		if (x < 1536 && y > 3840) return "the basement";
		if (x < 1300) return y < 800 ? (x < 512 ? "the night room" : "the pass hall") : y < 2080 ? (x < 700 ? "the duty room" : "the forecourt") : y < 2560 ? "the covered way" : y < 3200 ? "the lobby" : y < 3424 ? "the gallery" : "the basement's stair room";
		if (x < 1536 && y < 2080) return "the covered way";
		if (y < 2200) return x < 5760 ? "the garden" : x > 6208 && x < 6528 && y > 368 ? "the water tower" : x > 6656 && x < 7040 && y > 1152 && y < 1536 ? "the tower's strongroom" : "the tower yard";
		if (x < 1440 && y < 3200) return "the lobby";
		if (y < 3424 && x < 3040) return y > 3200 ? "the gallery" : x < 1740 ? "the archive's vestibule" : "the reading corridor";
		if (y < 3168 && x < 4500) return y < 2560 ? "the garden steps" : x < 3872 ? "the canteen" : "the kitchen";
		if (y < 3424 && x < 3680) return "the link hall";
		if (x > 6880 && y < 3712) return "the east yard";
		if (x > 6400 && y < 3424) return "the east strongroom";
		if (y > 3424 && y < 3680 && x > 2848) return x < 3744 ? "the link vestibule" : "the lane";
		if (x > 4896) return x > 5120 && x < 5376 && y > 5120 && y < 5376 ? "the kiosk" : "the pond court";
		if (y < 3920) return "the stair hall";
		if (y < 4640) return x < 2016 ? "the grand stair" : "the drawing office";
		return y < 4832 ? "the upper corridor" : "the offices upstairs";
	}

	// --- the fought ops' checks: mode 1's, asked where he has walked to -----------------------------------------------------
	void CheckAt(string name, Actor mo, string at, double tol = 10) { Vector2 p = pName.Size() ? At(at) : (0, 0); Check(name, (mo.pos.xy - p).Length() <= tol, "player " .. PStr(mo.pos)); }
	void CheckHung(string name, AjarDoor d, int frame, AjarDoor hand = null)
	{
		Check(name, h.FindFrame(frame).door == d && h.carried == hand, String.Format("carrying %s; said \"%s\"", Carrying(), h.said));
	}
	void CheckCross(string name, Actor mo)       // (asked once the crossing's errand is over)
	{
		Check(name, dbl.crossings == c0 + 1 && dbl.unexplained == unexp0 && OnT(mo), String.Format("crossed %d; %s; player %s, double %s", dbl.crossings - c0, TStr(), PStr(mo.pos), PStr(dbl.pos)));
	}
	void CheckDesk(string name, Actor mo) { Check(name, dbl.IsIdentity() && dbl.pos == mo.pos, String.Format("%s; player %s", TStr(), PStr(mo.pos))); }
	bool SignedOnFoot(string name, int n)
	{
		let r = Reg(n);
		if (!wasSigned[n] && opT < 140) return false;
		string want = String.Format("Signed in: %s.\n%s", AjarPaper.RegisterName(n), AjarPaper.Opened(n));
		Check(name, r.signed && signedSaid[n] == want && r.frame == 2, String.Format("said \"%s\"; the double %s, the plate (%.0f,%.0f,%.0f); player %s", signedSaid[n], PStr(dbl.pos), r.pos.x, r.pos.y, r.plateZ, PStr(Players[consoleplayer].mo.pos)));
		return true;
	}

	// the ops: mode 1's stages and checks. The doors' round differs where mode 1 sends one back to where it leant, since a door is
	// put down only into a frame, and where it takes one from anywhere:
	//  - RED is fetched out of 101 for 103, back through the covered way (its shift stamped off at desk 2);
	//  - from the reading corridor (register 7) he goes back into the pond court by GREEN's far side, as he came;
	//  - GREEN, swapped out of 113 for YELLOW, is carried through YELLOW and hung in the tower yard's spare frame 111, or he could not take the ORANGE leaves
	void FoughtWay(PlayerPawn mo)
	{
		AjarDoor red = h.DoorOf(1), blue = h.DoorOf(2), green = h.DoorOf(3), yellow = h.DoorOf(4), violet = h.DoorOf(5), pink = h.DoorOf(6);
		AjarDoor tealA = h.LabLeaf(8, 0), tealB = h.LabLeaf(8, 1), orangeA = h.LabLeaf(9, 0), orangeB = h.LabLeaf(9, 1);
		if (Op())
		{
			Check("startsOnThePlayer", dbl.IsIdentity() && dbl.pos == mo.pos, PStr(mo.pos));
			Check("wordsAtStart", h.said.IndexOf("USE a door") == 0 || h.said.IndexOf("Your pass is issued") == 0, h.said);
			Fetch(red); Bring(101);
			Next();
		}
		// 1. the gatehouse: RED in 101, the double into the duty room
		if (Op()) { CheckHung("redHungIn101", red, 101); Enter(101); Next(); }
		if (Op()) { CheckCross("red101_cross", mo); Check("wordsAtTheParting", wasParted && partingSaid.IndexOf("hole in the wall") > 0, partingSaid); Foot("reg1"); Next(); }
		if (Op()) { CheckAt("reg1_walkToTheAnswer", mo, "reg1"); Next(); }
		if (Op() && SignedOnFoot("reg1_signedByRED", 1)) Next();
		if (Op() && DoorUp("reg1_barrierAndDutyRoomOpen", 1901, 2)) { Foot("desk2"); Next(); }
		// 2. the block: GREEN taken down from 112 by its far side in the archive, out of the east yard, hung in 102
		if (Op() && opT >= 2) { CheckDesk("desk2_resets", mo); EnterFar("farG", 3); Next(); }
		if (Op())
		{
			CheckCross("greenFarSide_intoTheEastYard", mo);
			Check("inTheEastYard", Inside(mo.pos, 6912, 2752, 7872, 3712) && mo.pos.z == 0, PStr(mo.pos));
			Fetch(green);
			Next();
		}
		if (Op()) { Check("greenTakenDownFrom112", h.carried == green && !h.FindFrame(112).door, h.said); Foot("lat"); Next(); }
		if (Op()) { Check("outOfTheEastYardWithGreen", Inside(mo.pos, 3776, 3456, 6848, 3648) && mo.pos.z == 0 && h.carried == green, PStr(mo.pos)); Foot("desk3"); Next(); }
		if (Op() && opT >= 2) { CheckDesk("desk3_resets", mo); Bring(102); Next(); }
		if (Op()) { CheckHung("greenHungIn102", green, 102); Enter(102); Next(); }
		if (Op()) { CheckCross("green102_cross", mo); Foot("reg2"); Next(); }
		if (Op()) { CheckAt("reg2_walkToTheAnswer", mo, "reg2"); Next(); }
		if (Op() && SignedOnFoot("reg2_signedByGREEN", 2)) Next();
		// 3. the stair hall, up and down the grand stair, the drawing office looked into
		if (Op() && DoorUp("reg2_stairHallOpen", 1902, 1)) { Foot("tl"); Next(); }
		if (Op()) { CheckAt("stairHall_upTheGrandStairOnFoot", mo, "tl"); Check("stairHall_onTheTopLandingOnFoot", abs(mo.pos.z - 256) < 0.001, PStr(mo.pos)); Foot("sf0"); Next(); }
		if (Op()) { CheckAt("stairHall_downTheGrandStairOnFoot", mo, "sf0"); Check("stairHall_backInTheHallOnFoot", abs(mo.pos.z) < 0.001, PStr(mo.pos)); Foot("dr0"); Next(); }
		if (Op()) { CheckAt("drawing_inFromTheCorridorOnFoot", mo, "dr0"); Foot("dr1"); Next(); }
		if (Op()) { CheckAt("drawing_alongTheCounterOnFoot", mo, "dr1"); Foot("dr2"); Next(); }
		if (Op()) { CheckAt("drawing_betweenCounterAndBenchOnFoot", mo, "dr2"); Foot("dr3"); Next(); }
		if (Op())
		{
			CheckAt("drawing_toTheFrontOf122OnFoot", mo, "dr3");
			Check("drawing_inTheRoomBefore122", abs(mo.pos.z - 256) < 0.001 && Inside(mo.pos, 2944, 4096, 3712, 4512), PStr(mo.pos));
			Fetch(red); Foot("desk2");
			Next();
		}
		// the upper floor: RED out of 101 into 103, the double into the side room
		if (Op() && opT >= 2) { CheckDesk("desk2_resetsAgain", mo); Bring(103); Next(); }
		if (Op()) { CheckHung("redHungIn103", red, 103); Enter(103); Next(); }
		if (Op()) { CheckCross("red103_cross", mo); Foot("reg3"); Next(); }
		if (Op()) { CheckAt("reg3_walkToTheAnswer", mo, "reg3"); Next(); }
		if (Op() && SignedOnFoot("reg3_signedByRED", 3)) Next();
		if (Op() && DoorUp("reg3_basementOpen", 1903, 1)) { Fetch(blue); Foot("desk3"); Next(); }
		// 4. the basement: BLUE in 104, and up the grand stair
		if (Op() && opT >= 2) { CheckDesk("desk3_resetsAgain", mo); Bring(104); Next(); }
		if (Op()) { CheckHung("blueHungIn104", blue, 104); Enter(104); Next(); }
		if (Op()) { CheckCross("blue104_cross", mo); Foot("reg4"); Next(); }
		if (Op())
		{
			CheckAt("reg4_upTheGrandStair", mo, "reg4");
			Check("reg4_onTheTopLanding", abs(mo.pos.z - 256) < 0.001 && abs(dbl.pos.z - 256) < 0.001, String.Format("player %s, double %s", PStr(mo.pos), PStr(dbl.pos)));
			Next();
		}
		if (Op() && SignedOnFoot("reg4_signedByBLUE", 4)) Next();
		if (Op() && DoorUp("reg4_gardenNoSizeAndBalconyOpen", 1904, 3)) { Fetch(tealA); Bring(105); Next(); }
		// 5. a TEAL leaf in 105 and 106, five laps east
		if (Op()) { CheckHung("tealHungIn105", tealA, 105); Fetch(tealB); Bring(106); Next(); }
		if (Op()) { CheckHung("tealHungIn106", tealB, 106); Foot("desk3"); Next(); }
		if (Op() && opT >= 2) { CheckDesk("desk3_resetsBeforeTheLaps", mo); Foot("lh"); Lap("lh", 5); Next(); }
		if (Op())
		{
			CheckAt("reg5_fiveLapsEast", mo, "lh");
			Check("reg5_fiveLapsEast_T", TIs(0, 2720, 0, 0) && OnT(mo), String.Format("%s; player %s, double %s", TStr(), PStr(mo.pos), PStr(dbl.pos)));
			Next();
		}
		if (Op() && SignedOnFoot("reg5_signedByFiveLaps", 5)) Next();
		if (Op() && DoorUp("reg5_eastStrongroomOpen", 1905, 1)) { Foot("lvd"); Next(); }
		if (Op()) { CheckAt("linkHall_outByTheSideDoor", mo, "lvd"); Check("linkHall_downInTheVestibule", mo.pos.z == 0, PStr(mo.pos)); Foot("lh"); Next(); }
		if (Op()) { CheckAt("linkHall_backInByTheSideDoor", mo, "lh"); Check("linkHall_upInTheHall", mo.pos.z == 64, PStr(mo.pos)); Foot("lvd"); Next(); }
		if (Op()) { CheckAt("linkHall_outAgain", mo, "lvd"); Check("linkHall_downAgain", mo.pos.z == 0, PStr(mo.pos)); Foot("desk3"); Next(); }
		// 7. GREEN out of 102, over the balcony into the pond court, in 113
		if (Op() && opT >= 2) { CheckDesk("desk3_resetsThirdTime", mo); Fetch(green); Foot("pdr"); Next(); }
		if (Op()) { Check("throughTheBalconyDoorIntoThePondCourtWithGreen", Inside(mo.pos, 4928, 3712, 6848, 5568) && mo.pos.z == 0 && h.carried == green, PStr(mo.pos)); Bring(113); Next(); }
		if (Op()) { CheckHung("greenHungIn113", green, 113); Enter(113); Next(); }
		if (Op()) { CheckCross("green113_cross", mo); Foot("reg2"); Next(); }
		if (Op()) { CheckAt("reg7_walkToTheAnswer", mo, "reg2"); Next(); }
		if (Op() && SignedOnFoot("reg7_signedByGREEN", 7)) Next();
		if (Op() && DoorUp("reg7_kioskOpen", 1907, 1)) { EnterFar("farG", 3); Next(); }
		if (Op()) { CheckCross("backByGreensFarSideIntoThePondCourt", mo); Fetch(yellow); Bring(113); Next(); }
		// 6. YELLOW from the kiosk into 113, GREEN out of the way in 111; both ORANGE leaves through YELLOW into the tower yard
		if (Op()) { CheckHung("yellowHungIn113", yellow, 113, green); Enter(113); Bring(111); Next(); }
		if (Op()) { CheckHung("greenHungIn111", green, 111); EnterFar("farY", 4); Next(); }
		if (Op()) { CheckCross("backThroughYellow_greenLeft", mo); Fetch(orangeA); Enter(113); Next(); }
		if (Op())
		{
			CheckCross("orange1_throughYellow", mo);
			Check("inTheTowerYardWithOrange", Inside(mo.pos, 5760, 64, 7168, 1728) && h.carried == orangeA, PStr(mo.pos));
			Bring(107);
			Next();
		}
		if (Op()) { CheckHung("orangeHungIn107", orangeA, 107); EnterFar("farY", 4); Next(); }
		if (Op()) { CheckCross("backThroughYellow", mo); Fetch(orangeB); Enter(113); Next(); }
		if (Op()) { CheckCross("orange2_throughYellow", mo); Bring(108); Next(); }
		if (Op()) { CheckHung("orangeHungIn108", orangeB, 108); Foot("tol"); Next(); }
		// out of the tower yard by its turnstile, the pass stamped in the garden, in again by the squeeze; three laps down
		if (Op()) { Check("outOfTheTowerYard", Inside(mo.pos, 1536, 64, 5696, 2176), PStr(mo.pos)); Foot("desk4"); Next(); }
		if (Op() && opT >= 2) { CheckDesk("desk4_resets", mo); Foot("tsi"); Next(); }
		if (Op()) { Check("inTheTowerYardBySqueeze", Inside(mo.pos, 5760, 64, 7168, 1728), PStr(mo.pos)); Foot("th"); Lap("tf", 3); Next(); }
		if (Op())
		{
			CheckAt("reg6_threeLapsDown", mo, "tf");
			Check("reg6_threeLapsDown_T", TIs(0, 0, 1632, -384) && OnT(mo), String.Format("%s; player %s, double %s", TStr(), PStr(mo.pos), PStr(dbl.pos)));
			Next();
		}
		if (Op() && SignedOnFoot("reg6_signedByThreeLaps", 6)) Next();
		if (Op() && DoorUp("reg6_towerStrongroomOpen", 1906, 1)) { Fetch(violet); Bring(190); Next(); }
		// 8. the way out: VIOLET and PINK in the brass frames
		if (Op()) { CheckHung("violetHungIn190", violet, 190); Fetch(pink); Bring(191); Next(); }
		if (Op()) { CheckHung("pinkHungIn191", pink, 191); Next(); }
		if (Op() && opT >= 70)
		{
			Company("11 12 13 14 15 16 18 19 51 55 56 57", "52 53 54");
			int left15 = AmbushLeft(15), left14 = AmbushLeft(14);
			Check("company15_all", ambushAt[15] > 0 && left15 == 0, String.Format("%d of %d came, %d left", ambushAt[15] - left15, ambushAt[15], left15));
			Check("company14_all", ambushAt[14] > 0 && left14 == 0, String.Format("%d of %d came, %d left", ambushAt[14] - left14, ambushAt[14], left14));
			Check("allSeven", Reg(1).signed && Reg(2).signed && Reg(3).signed && Reg(4).signed && Reg(5).signed && Reg(6).signed && Reg(7).signed);
			Foot("f190");
			Next();
		}
		if (Op())
		{
			if (opT == 0) Summary();
			Steer(mo, opT == 0 ? Spot(FRONT + 190).angle : mo.angle, WALKKEY);         // (in at 190, on as the door turns him)
			if (opT > 600) { Check("outByTheNightRoom", false, PStr(mo.pos)); Next(); }
		}
	}
}
