// MAP25's machine hall: the machine, its desk's two keys and its shutter, the last fight (tools/map_opendoor_machine.py;
// PLAN.md, "MAP25, second version, part B" and what stands now, "MAP25: BLUE and the way out behind the machine
// (2026-11-30)" and "MAP25: the machine's first key behind the stores' red door (2026-12-02)"; the model:
// tools/puzzle25.py, MACHINE, step_e, pocket_lines). Three things of the map: AjarLedger (20250, one, in the machine hall
// NOW; the class keeps the name of the ledger it was until 2026-11-30, when the brass frame stopped asking for anything
// owed: it is now the machine's watcher), AjarLedgerSay (20251, the desk's panel THEN) and AjarFirstKey (20241, the
// machine's first key, in the stores' closet NOW). Nothing here acts in a level without an AjarLedger:
// AjarHandler.UseFrame asks AjarLedger.Refuses first, AjarDoor.Show asks AjarLedger.FarEnd, and AjarAmbush cause 68
// waits for AjarLedger.Arrived (ajar.zs), all false without one.
//
// The machine's frame is 170 THEN, the clocked door's alone. A steel safety shutter is down over its mouth at the start
// (SHUTTER_TAG, THEN only: nothing reaches the frame, and nothing says why). The desk's panel THEN has two key
// switches, both empty at the start, the lamp between them dark (since 2026-12-02; until then the first key was in its
// switch). USE at the panel with a key in hand puts it into its switch (the first into the first, the second into the
// second: a click, the key off the HUD, in for good); with both in hand both go in at one USE. The panel shows what is
// in (PanelFor: none, the first only, the second only). When both are in they turn (a sound, the panel's last picture,
// its lamp lit), the shutter goes up for good. USE with no key the desk still lacks: nothing happens and nothing is
// said. The first key (AjarFirstKey) lies NOW in the stores' closet, behind the red skull's Doom door, one of Doom's
// things of the stores (tid DOOMS: there while the stores are Doom's); the second (theatre25.zs AjarHallKey) on the
// fitting crew's toolbox in the theatre's booth. The clocked door hung in 170 runs the machine (MAP21's way: the hall
// THEN brightens, its sound) and the first time the words EXPERIMENT; taken down again THEN it stops, silently (the
// light back to 176); hung again it runs again, with no words. Its NOW end, 150, is a far side: its leaf is not seen
// there (FarEnd), and USE there does nothing and says nothing, whatever is in hand (Refuses). The first time the player
// stands in the hall NOW the last fight comes (its AjarAmbush things, cause 68), once.
// The neck NOW between Entryway's green corridor and the passage (NECK_TAG; tools/map_opendoor.py NECK; PLAN.md, "MAP25:
// the neck to Entryway is open while the machine runs (2026-12-02)") is a leaf, its ceiling on its floor: the pocket's
// wall. While the machine runs it stands open (NeckTick: up over NECK_TICS when the machine starts, down when it stops,
// waiting while anybody stands in it, nothing crushed; heard: a heavy door's sounds of Doom's and a thud as it lands).
// While the machine runs it hums (HumTick; PLAN.md, "MAP25: AFTER's music, the wind and the machine's hum"), NOW and
// THEN, from its spot; AFTER it is dead and silent.
class AjarFirstKey : AjarKey     // the machine's first key: the desk's first switch THEN (AjarLedgerSay 3)
{
	Default
	{
		Inventory.PickupMessage "The machine's first key.";
		Inventory.Icon "AJKIF";
		Scale 1.5;
	}
	States { Spawn: AJKF A -1 Bright; Stop; }
}

class AjarLedger : Actor
{
	const MACHINE = 150;               // the machine's NOW end (+ 20 THEN, the frame): puzzle25.MACHINE
	const SHUTTER_TAG = 2501;          // THEN: the shutter over 170's mouth (map_opendoor_machine.SHUTTER)
	const LIGHT_TAG = 2502;            // the hall THEN: brighter while the machine runs
	const PANEL_LINE = 2503;           // THEN: the desk's panel
	const DIM = 176; const BRIGHT = 240;
	const SHUTTER_UP = 256;            // the shutter up: its ceiling the bay's (the hall's height)
	// the desk's panel: the first key in (the second switch empty), both turned, none in, the second key in
	const PANEL = "AJMHKP0"; const PANEL_ON = "AJMHKP1"; const PANEL_NONE = "AJMHKP2"; const PANEL_SECOND = "AJMHKP3";
	// the hall NOW (map_opendoor_machine: O and SIZE)
	const HX0 = 640; const HY0 = 1408; const HX1 = 1664; const HY1 = 2176;
	const EXPERIMENT = "EXPERIMENT 1.\nThe clocked door opens onto this very frame,\nforty years after.";
	// said the first time the player's time is AFTER (AfterTick; PLAN.md, "MAP25: AFTER's music, the wind and the machine's
	// hum (built 2026-12-03)")
	const AFTER_WORDS = "AFTER.\nForty years on from your own time.";
	const NECK_TAG = 2504;             // NOW: the neck to Entryway (map_opendoor.NECK_TAG)
	const NECK_TICS = 64;              // its way up (and down), as the leak's leaves move

	bool running;                      // the clocked door hangs in 170: the machine runs
	bool stoodIn;                      // the player has stood in the hall NOW (the fight comes)
	bool keysTurned;                   // the desk's two keys turned: the shutter up, for good
	bool firstIn, secondIn;            // the first key in its switch, the second in its (in for good)
	int runs, words, arrivedAt, keysAt;
	Sector neck;                       // the neck NOW (none: nothing to move)
	bool neckLooked;
	double neckFloor, neckTop, nx0, ny0, nx1, ny1;
	int neckDir;                       // 1 going up, -1 coming down, 0 still
	int neckWaited, neckMoves;         // (the tests) tics it waited for somebody standing in it; times it set off
	Actor neckSound;
	// the machine's hum (HumTick): heard from its spot NOW and THEN while it runs, never AFTER (it is dead there)
	const HUM_X = 1152; const HUM_Y = 1760;        // the machine's spot NOW: its frame's recess (map_opendoor_machine MACHINE)
	const HUM_VOLUME = 0.5;
	Actor hum[2];                      // where it is heard from: NOW, THEN (the same spot + the shift)
	bool humLooked, humOn;
	int humStarts;                     // (the tests) times it began
	// AFTER (AfterTick): AFTER_WORDS said once (kept in a savegame)
	AjarThen when;
	int timeWas;                       // the player's time on the last tic + 1 (0: none yet)
	bool afterSaid;
	// what was killed NOW lies AFTER as old remains (after.zs AjarAfterRemains): brought up to date each time the
	// player's time becomes AFTER and on a load with him AFTER (a transient field: false again after a load)
	transient bool live;
	int remainsUpdates, remainsAfter;  // (the tests) updates made, the remains there after the last
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	static AjarLedger Get() { return AjarLedger(ThinkerIterator.Create("AjarLedger").Next()); }

	static bool Arrived() { let l = Get(); return l && l.stoodIn; }

	// the clocked door's NOW end in the dead machine: a far side, no frame
	static bool FarEnd(AjarFrame f) { return f && f.args[0] == MACHINE && Get(); }

	// AjarHandler.UseFrame asks this first: at the machine's NOW end nothing is done and nothing is said
	static bool Refuses(AjarHandler h, AjarFrame f, Actor user) { return FarEnd(f); }

	static bool InHall(Vector2 p) { return p.x > HX0 && p.x < HX1 && p.y > HY0 && p.y < HY1; }

	static bool ShutterDown()
	{
		let si = level.CreateSectorTagIterator(SHUTTER_TAG);
		int s = si.Next();
		if (s < 0) return false;
		Sector sec = level.sectors[s];
		return sec.ceilingplane.ZAtPoint(sec.centerspot) <= sec.floorplane.ZAtPoint(sec.centerspot) + 1;
	}

	static bool PanelLit() { return PanelShows() == PANEL_ON; }

	// the picture the desk's panel THEN wears (one of the four), "" if none of them
	static string PanelShows()
	{
		static const string PICS[] = { "AJMHKP2", "AJMHKP0", "AJMHKP3", "AJMHKP1" };     // (PANEL_NONE, PANEL, PANEL_SECOND, PANEL_ON)
		let li = level.CreateLineIdIterator(PANEL_LINE);
		int i;
		while ((i = li.Next()) >= 0)
			for (int k = 0; k < 2; k++)
			{
				if (!level.lines[i].sidedef[k]) continue;
				TextureID t = level.lines[i].sidedef[k].GetTexture(Side.bottom);
				for (int p = 0; p < PICS.Size(); p++) if (t == TexMan.CheckForTexture(PICS[p], TexMan.Type_Any)) return PICS[p];
			}
		return "";
	}

	string PanelFor() { return keysTurned ? PANEL_ON : firstIn && secondIn ? PANEL_ON : firstIn ? PANEL : secondIn ? PANEL_SECOND : PANEL_NONE; }

	// the panel's picture as the switches stand (its lower face; the line's other face is the desk's own)
	void ShowPanel()
	{
		static const string PICS[] = { "AJMHKP2", "AJMHKP0", "AJMHKP3", "AJMHKP1" };     // (PANEL_NONE, PANEL, PANEL_SECOND, PANEL_ON)
		TextureID want = TexMan.CheckForTexture(PanelFor(), TexMan.Type_Any);
		let li = level.CreateLineIdIterator(PANEL_LINE);
		int i;
		while ((i = li.Next()) >= 0)
			for (int k = 0; k < 2; k++)
			{
				if (!level.lines[i].sidedef[k]) continue;
				TextureID t = level.lines[i].sidedef[k].GetTexture(Side.bottom);
				for (int p = 0; p < PICS.Size(); p++)
					if (t == TexMan.CheckForTexture(PICS[p], TexMan.Type_Any)) level.lines[i].sidedef[k].SetTexture(Side.bottom, want);
			}
	}

	// USE at the desk THEN: each key in hand that the desk lacks goes into its switch (off the HUD, in for good); with
	// both in, they turn. Returns whether anything went in (nothing: nothing happens, nothing is said)
	bool PutKeys(Actor mo)
	{
		if (keysTurned || !mo) return false;
		bool put = false;
		if (!firstIn && mo.FindInventory("AjarFirstKey")) { mo.TakeInventory("AjarFirstKey", 1); firstIn = true; put = true; }
		if (!secondIn && mo.FindInventory("AjarHallKey")) { mo.TakeInventory("AjarHallKey", 1); secondIn = true; put = true; }
		if (!put) return false;
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the desk: first %d, second %d at t=%d", firstIn, secondIn, level.maptime);
		if (firstIn && secondIn) TurnKeys(mo);
		else { mo.A_StartSound("switches/normbutn", CHAN_AUTO); ShowPanel(); }
		return true;
	}

	bool InMachine()
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h) return false;
		AjarFrame f = h.FindFrame(MACHINE + 20);
		return f && f.door && f.door.IsClocked();
	}

	// the desk THEN, both keys in their switches: they turn, the shutter goes up (the tour's view calls it with no one)
	void TurnKeys(Actor mo)
	{
		if (keysTurned) return;
		keysTurned = true;
		firstIn = secondIn = true;
		keysAt = level.maptime;
		ShowPanel();
		if (mo) mo.A_StartSound("switches/normbutn", CHAN_AUTO);
		S_StartSound("doors/dr2_open", CHAN_AUTO, CHANF_UI, 0.7, ATTN_NONE);
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the desk's keys turned at t=%d", level.maptime);
	}

	void Run(bool on)
	{
		let si = level.CreateSectorTagIterator(LIGHT_TAG);
		int s;
		while ((s = si.Next()) >= 0) level.sectors[s].SetLightLevel(on ? BRIGHT : DIM);
		if (on)
		{
			runs++;
			S_StartSound("weapons/bfgf", CHAN_AUTO, CHANF_UI, 1, ATTN_NONE);
			S_StartSound("plats/pt1_strt", CHAN_AUTO, CHANF_UI, 0.6, ATTN_NONE);
		}
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the machine %s at t=%d", on ? "runs" : "stops", level.maptime);
	}

	override void Tick()
	{
		Super.Tick();
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h) return;
		bool now = InMachine();
		if (now != running)
		{
			running = now;
			Run(now);
			if (now && !words) { words++; h.Say(EXPERIMENT); }
		}
		if (!stoodIn)
		{
			for (int i = 0; i < MAXPLAYERS; i++)
			{
				if (!playeringame[i] || !players[i].mo || !InHall(players[i].mo.pos.xy)) continue;
				stoodIn = true;
				arrivedAt = level.maptime;
				if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the machine hall NOW first stood in at t=%d", level.maptime);
				break;
			}
		}
		// the shutter: up once the keys are turned (Doom's door's way), and it stays up
		if (keysTurned) RaiseShutter(8);
		NeckTick();
		HumTick();
		AfterTick(h);
	}

	// The player's time becomes AFTER (MAP25's second half; PLAN.md, "MAP25: AFTER's music, the wind and the machine's
	// hum (built 2026-12-03)"): the first time, AFTER_WORDS; each time, and on a load with him AFTER, what was killed NOW
	// is brought up to date AFTER as old remains (after.zs AjarAfterRemains.Update)
	void AfterTick(AjarHandler h)
	{
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		if (!when) when = AjarThen.Find();
		int t = when ? when.TimeOf(mo.pos.xy) : AjarThen.T_NOW;
		if (!afterSaid && t == AjarThen.T_AFTER) { afterSaid = true; h.Say(AFTER_WORDS); }
		if (t == AjarThen.T_AFTER && (timeWas != t + 1 || !live)) { remainsAfter = AjarAfterRemains.Update(when); remainsUpdates++; }
		live = true;
		timeWas = t + 1;
	}

	// the hum (ajar/hum: tools/sfx.py machine_hum, a 6 s loop): low and quiet, from the machine's spot NOW and THEN with
	// the normal fall-off (nothing of it reaches AFTER, 6144 off), while the machine runs; asked for on every tic it
	// runs (CHANF_LOOPING: not started again while it plays), so a load brings it back; stopped when the machine stops
	void HumTick()
	{
		if (!humLooked)
		{
			humLooked = true;
			let w = AjarThen.Find();
			for (int k = 0; k < (w ? 2 : 1); k++)
			{
				Vector2 p = (HUM_X, HUM_Y);
				if (k) p += w.Off();
				hum[k] = Actor.Spawn("AjarFireSound", (p, level.PointInSector(p).floorplane.ZAtPoint(p) + 48));
			}
		}
		if (running && !humOn) humStarts++;
		bool was = humOn;
		humOn = running;
		for (int k = 0; k < 2; k++)
		{
			if (!hum[k]) continue;
			if (humOn) hum[k].A_StartSound("ajar/hum", CHAN_BODY, CHANF_LOOPING, HUM_VOLUME, ATTN_NORM);
			else if (was) hum[k].A_StopSound(CHAN_BODY);
		}
	}

	// the neck NOW: found once; open (its top) the lowest ceiling beside it, shut its floor
	void NeckSetup()
	{
		neckLooked = true;
		let si = level.CreateSectorTagIterator(NECK_TAG);
		int s = si.Next();
		if (s < 0) return;
		neck = level.sectors[s];
		neckFloor = neck.floorplane.ZAtPoint(neck.centerspot);
		neckTop = 1e9;
		nx0 = ny0 = 1e9; nx1 = ny1 = -1e9;
		for (int i = 0; i < neck.lines.Size(); i++)
		{
			Line l = neck.lines[i];
			Sector o = l.frontsector == neck ? l.backsector : l.frontsector;
			if (o && o != neck) neckTop = min(neckTop, o.ceilingplane.ZAtPoint(o.centerspot));
			for (int k = 0; k < 2; k++)
			{
				Vector2 v = k ? l.v2.p : l.v1.p;
				nx0 = min(nx0, v.x); ny0 = min(ny0, v.y); nx1 = max(nx1, v.x); ny1 = max(ny1, v.y);
			}
		}
		if (neckTop > 1e8) neckTop = neckFloor + 128;
		neckSound = Actor.Spawn("AjarFireSound", (neck.centerspot, neckFloor + 56));
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the neck: floor %.0f, open to %.0f, (%.0f,%.0f)-(%.0f,%.0f)", neckFloor, neckTop, nx0, ny0, nx1, ny1);
	}

	double NeckCeil() { return neck ? neck.ceilingplane.ZAtPoint(neck.centerspot) : 0; }

	// somebody stands in the neck: the player, or anything solid or shootable (as the leak's leaves wait)
	bool NeckHeld()
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!(a.player || a.bSolid || a.bShootable) || a.bNoBlockmap || a.health <= 0 && !a.player) continue;
			if (a.pos.x + a.radius <= nx0 || a.pos.x - a.radius >= nx1 || a.pos.y + a.radius <= ny0 || a.pos.y - a.radius >= ny1) continue;
			if (a.pos.z >= neckTop) continue;
			return true;
		}
		return false;
	}

	// each tic: open while the machine runs, shut while it does not; coming down it waits for whoever stands in it
	void NeckTick()
	{
		if (!neckLooked) NeckSetup();
		if (!neck) return;
		double goal = running ? neckTop : neckFloor, cz = NeckCeil();
		if (abs(goal - cz) < 0.01)
		{
			if (neckDir < 0 && neckSound) neckSound.A_StartSound("plats/pt1_stop", CHAN_AUTO);
			if (neckDir && CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the neck %s at t=%d", neckDir > 0 ? "open" : "shut", level.maptime);
			neckDir = 0;
			return;
		}
		int dir = goal > cz ? 1 : -1;
		if (dir < 0 && NeckHeld()) { neckWaited++; return; }
		if (dir != neckDir)
		{
			neckMoves++;
			if (neckSound) neckSound.A_StartSound(dir > 0 ? "doors/dr2_open" : "doors/dr2_clos", CHAN_BODY);
			if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the neck sets off %s at t=%d", dir > 0 ? "up" : "down", level.maptime);
		}
		neckDir = dir;
		neck.MoveCeiling(max((neckTop - neckFloor) / NECK_TICS, 0.25), neck.ceilingplane.PointToDist(neck.centerspot, goal), -1, dir, false);
	}

	void RaiseShutter(double speed)
	{
		let si = level.CreateSectorTagIterator(SHUTTER_TAG);
		int s;
		while ((s = si.Next()) >= 0)
		{
			Sector sec = level.sectors[s];
			double fz = sec.floorplane.ZAtPoint(sec.centerspot), cz = sec.ceilingplane.ZAtPoint(sec.centerspot);
			double goal = fz + SHUTTER_UP;
			if (abs(cz - goal) < 0.01) continue;
			sec.MoveCeiling(speed, sec.ceilingplane.PointToDist(sec.centerspot, goal), -1, 1, false);
		}
	}
}

// The desk's panel THEN by USE (its line: Thing_Activate of this thing; args[0] 3): the keys in hand that the desk lacks
// go into their switches, and with both in they turn (AjarLedger.PutKeys); with none, or once turned, nothing, and
// nothing is said.
class AjarLedgerSay : Actor
{
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	override void Activate(Actor activator)
	{
		let l = AjarLedger.Get();
		if (!l || args[0] != 3 || l.keysTurned) return;
		l.PutKeys(activator);
	}
}

// --- the checks (src/zscript/map25.zs, OpenDoorTest): MODE=1's experiment (Experiment, after step 5b, as
// puzzle25.steps plays it), MODE=10 the machine, its desk and shutter, the pocket (LedgerTest), the tour's views of the
// hall (MachineViews, after the other views of MODE=5) --------------------------------------------------------------
extend class OpenDoorTest
{
	const MH_FLOOR = 56;
	// the machine's frame: in front of its mouth (local (512, 282)), facing it
	const MX = 1152; const MY = 1690;
	// the hall's doorway in its west wall, the corridor, the passage (y)
	const DOOR_Y = 1792;
	// the desk's panel THEN: on the dais north of the desk, facing it (OFF + DESK_X, DESK_Y)
	const DESK_X = 1152; const DESK_Y = 1604;
	// the hall's east doorway NOW into the post (its mouth x 1664; the red skull's Doom door until 2026-12-03, now in
	// the machine's second mouth: half25.zs), the post behind it
	const RED_X = 1664; const CLOSET_X = 1712;
	// MAP21's security post east of the hall (x; NOW from CLOSET_X, the Doom door's 48 before it), its stretch's grille (y)
	const POST_X0 = 1680; const POST_X1 = 1936; const GRILLE_Y = 2048;
	// the shutter's middle (THEN: OFF + MX)
	const SHUT_Y = 1724;
	static const string GONEWORDS[] = { "The machine holds it.", "Still owed", "Bolted on the far side.", "The plate shows the machine hall's key" };

	bool GateOpen() { return CZ(OFF + 424, DOOR_Y) > MH_FLOOR + 100; }
	bool ShutterDown() { return AjarLedger.ShutterDown(); }
	bool ShutterUp() { return CZ(OFF + MX, SHUT_Y) >= MH_FLOOR + AjarLedger.SHUTTER_UP - 0.5; }
	bool InHallNow(Actor mo) { return AjarLedger.InHall(mo.pos.xy) && !InThen(mo); }
	int HallLight() { return Light(OFF + 1152, 1472); }
	// through the clocked door in the machine: NOW to THEN, THEN to NOW
	void MachineThen(Actor mo) { Into(mo, MX, MY, 90); }
	void MachineNow(Actor mo) { Into(mo, OFF + MX, MY, 90); }

	// the words that are gone (2026-11-30): never said again; watched every tic
	int oldWords;
	string lastSaid;
	void OldWordsWatch()
	{
		if (h.said == lastSaid) return;
		lastSaid = h.said;
		for (int k = 0; k < GONEWORDS.Size(); k++) if (h.said.IndexOf(GONEWORDS[k]) >= 0) { oldWords++; Info("old words said: " .. h.said); }
	}

	// the last fight: each ambusher of cause 68 found at the start and the tic it came (the autotest takes it away
	// at once: ajar.zs AmbushTick prints "AJARTEST ambusher=... cause=68" for each)
	Array<AjarAmbush> fightAmb;
	Array<int> fightAfter, fightCame;
	bool fightSeen;
	int fightLate;
	void FightWatch()
	{
		OldWordsWatch();
		let lg = AjarLedger.Get();
		if (!fightSeen)
		{
			fightSeen = true;
			let it = ThinkerIterator.Create("AjarAmbush");
			AjarAmbush a;
			while (a = AjarAmbush(it.Next())) if (a.args[0] == 68) { fightAmb.Push(a); fightAfter.Push(a.args[2]); fightCame.Push(-1); }
			Info(String.Format("the last fight: %d ambushers on this skill", fightAmb.Size()));
		}
		if (!lg || !lg.stoodIn) return;
		for (int k = 0; k < fightAmb.Size(); k++)
		{
			if (fightCame[k] >= 0 || fightAmb[k]) continue;            // (a destroyed one reads as null)
			int dt = level.maptime - lg.arrivedAt;
			fightCame[k] = dt;
			int lo = 35 * fightAfter[k] + 10, hi = 35 * fightAfter[k] + 75;
			if (dt < lo || dt > hi) fightLate++;
			Info(String.Format("the last fight: one of wave %d s came %.1f s after the hall was first stood in", fightAfter[k], dt / 35.0));
		}
	}
	int FightCome() { int n = 0; for (int k = 0; k < fightCame.Size(); k++) if (fightCame[k] >= 0) n++; return n; }
	string FightWaves()
	{
		static const int AFTER[] = { 0, 3, 7, 12 };
		string s = "";
		for (int w = 0; w < 4; w++)
		{
			int n = 0;
			for (int k = 0; k < fightAfter.Size(); k++) if (fightAfter[k] == AFTER[w] && fightCame[k] >= 0) n++;
			s = s .. String.Format("%s%d at %d s", w ? ", " : "", n, AFTER[w]);
		}
		return s .. String.Format("; %d out of time", fightLate);
	}
	string MachineState()
	{
		let lg = AjarLedger.Get();
		return String.Format("light %d, running %d, runs %d, words %d, shutter %.0f, desk %d %d, panel %s; %s", HallLight(), lg ? lg.running : 0,
			lg ? lg.runs : 0, lg ? lg.words : 0, CZ(OFF + MX, SHUT_Y), lg ? lg.firstIn : 0, lg ? lg.secondIn : 0, AjarLedger.PanelShows(), Said());
	}

	// === MODE=1, step E: the experiment (puzzle25.step_e), after the trip (5b), hands empty =====================
	void Experiment(Actor mo)
	{
		FightWatch();
		let lg = AjarLedger.Get();
		// THEN the clocked door down from 121, along the spine THEN, through the hall's open doors to the machine
		if (At()) { Check("sEBefore", lg && !lg.running && !lg.stoodIn && ShutterDown() && !lg.firstIn && !lg.secondIn && AjarLedger.PanelShows() == AjarLedger.PANEL_NONE && GateOpen() && InThen(mo)
			&& mo.FindInventory("AjarFirstKey") && mo.FindInventory("AjarHallKey"), MachineState()); Pose(mo, OFF - 1552, -7408, 270); PressUse(mo); }
		if (End(5)) { Check("sEClockedDownThen", h.carried == clocked && !F(121).door && !F(101).door, Said()); Pose(mo, OFF + 330, DOOR_Y, 0); WalkTo(OFF + 760, DOOR_Y); }
		if (End(170)) { Check("sEThroughTheDoorsThen", InThen(mo) && mo.pos.x > OFF + 700, Where(mo)); Pose(mo, OFF + MX, MY, 90); PressUse(mo); }
		// the shutter is down over the frame: nothing reaches it
		if (End(10)) { Check("sEShutterDown", ShutterDown() && h.carried == clocked && !F(170).door, MachineState()); Pose(mo, OFF + DESK_X, DESK_Y, 270); PressUse(mo); }
		// the desk: both keys in hand go into their switches at one USE and turn; the shutter goes up, the keys are spent
		if (End(10)) Check("sEKeysTurned", lg.keysTurned && lg.firstIn && lg.secondIn && AjarLedger.PanelLit() && !mo.FindInventory("AjarHallKey") && !mo.FindInventory("AjarFirstKey")
			&& AjarStatusBar.KeyIcons(mo) == "", MachineState() .. " keys " .. AjarStatusBar.KeyIcons(mo));
		if (End(60)) { Check("sEShutterUp", ShutterUp(), MachineState()); Pose(mo, OFF + MX, MY, 90); PressUse(mo); }
		if (End(35))
		{
			Check("sEHungInTheMachine", clocked.frame == F(170) && shadow.frame == F(150) && !h.carried, Said());
			Check("sEMachineRuns", lg.running && HallLight() == AjarLedger.BRIGHT && Said() == AjarLedger.EXPERIMENT && lg.words == 1, MachineState());
			Check("sENoLeafAtTheNowEnd", shadow.bInvisible, "the clocked door's leaf in 150 is seen");
			MachineNow(mo);
		}
		// NOW through it: the hall, the last fight
		if (End(30))
		{
			Keys();
			Check("sEInTheHallNow", InHallNow(mo) && RegionAt(mo) == SRC && lg.stoodIn, Where(mo));
			// the neck to Entryway NOW: open while the machine runs (PLAN.md, "MAP25: the neck to Entryway is open while
			// the machine runs (2026-12-02)"): high enough to walk through when the hall is first stood in, all the way up
			Check("sENeckOpenWhenTheHallIsFirstStoodIn", lg.running && NeckPassable(), NeckState());
		}
		if (End(560)) { Check("sETheLastFight", fightAmb.Size() > 0 && FightCome() == fightAmb.Size() && !fightLate, FightWaves()); Check("sENeckOpen", NeckOpen(), NeckState()); }
		// the machine's NOW end: USE does nothing, says nothing
		if (At()) { Pose(mo, MX, MY, 90); h.said = ""; PressUse(mo); }
		if (End(10)) { Check("sENowEndNothing", Said() == "" && clocked.frame == F(170) && shadow.frame == F(150) && !h.carried, Said()); MachineThen(mo); }
		// THEN: the door comes down from 170, the machine stops (no words); hung again, it runs again (no words)
		if (End(30)) { Keys(); Check("sEBackThen", InThen(mo), Where(mo)); Pose(mo, OFF + MX, MY, 90); PressUse(mo); }
		if (End(10)) { Check("sEDownThenStops", h.carried == clocked && !F(170).door && !F(150).door && !lg.running && HallLight() == AjarLedger.DIM && lg.words == 1, MachineState()); PressUse(mo); }
		if (End(10)) { Check("sEHungAgainRuns", clocked.frame == F(170) && lg.running && HallLight() == AjarLedger.BRIGHT && lg.words == 1 && lg.runs == 2 && Said() != AjarLedger.EXPERIMENT, MachineState()); MachineNow(mo); }
		if (End(30)) { Keys(); Check("sEFightOnce", InHallNow(mo) && FightCome() == fightAmb.Size(), FightWaves()); }
	}

	// === MODE=10: the machine, its desk and shutter, the pocket =======================================================
	int firstArrived;
	void LedgerTest(Actor mo)
	{
		FightWatch();
		let lg = AjarLedger.Get();
		if (At())
		{
			Check("lgStart", lg && !lg.running && !lg.stoodIn && !lg.keysTurned && lg.words == 0, MachineState());
			Check("lgDeskEmpty", !lg.firstIn && !lg.secondIn && AjarLedger.PanelShows() == AjarLedger.PANEL_NONE, MachineState());
			Check("lgDoorsStandOpenThen", GateOpen(), String.Format("THEN's doors %.0f", CZ(OFF + 424, DOOR_Y)));
			Check("lgShutterDownThen", ShutterDown() && !AjarLedger.PanelLit(), MachineState());
			Check("lgNoShutterNow", CZ(MX, SHUT_Y) > MH_FLOOR + 200, String.Format("NOW %.0f", CZ(MX, SHUT_Y)));
			Check("lgHallEmpty", !CountMonstersIn(), "monsters standing in the hall NOW");
			Check("lgStoresSupplies", CountIn("Soulsphere", 524, -84, 780, 220) == 1 && CountIn("BlueArmor", 524, -84, 780, 220) == 1
				&& CountIn("AjarDoor", 524, -84, 780, 220) == 0, String.Format("soul spheres %d, blue armours %d, doors %d", CountIn("Soulsphere", 524, -84, 780, 220),
				CountIn("BlueArmor", 524, -84, 780, 220), CountIn("AjarDoor", 524, -84, 780, 220)));
			// BLUE AFTER in the hall (since 2026-12-03, the second half; it leaned in the post NOW before); the post NOW
			// holds the supplies for AFTER (map_opendoor_after.POST_SUPPLIES)
			Check("lgBlueInTheHallAfter", !blue.frame && !blue.carried && (blue.pos.xy - (-1552 + AX, -7348)).Length() < 8, String.Format("BLUE at (%.0f, %.0f)", blue.pos.x, blue.pos.y));
			Check("lgPostSupplies", PostCount("Backpack") == 1 && PostCount("RocketBox") == 2 && PostCount("CellPack") == 2 && PostCount("BlueArmor") == 1 && PostCount("Soulsphere") == 1,
				String.Format("backpacks %d, rocket boxes %d, cell packs %d, blue armours %d, soul spheres %d", PostCount("Backpack"), PostCount("RocketBox"), PostCount("CellPack"), PostCount("BlueArmor"), PostCount("Soulsphere")));
			// NOW the passage is sealed off from Entryway (or its stand-in): north up the green corridor, a wall
			Pose(mo, 352, 1600, 90);
			WalkTo(352, 1760);
		}
		if (End(90)) { Check("lgPassageSealedNow", mo.pos.y < 1664 && !InThen(mo) && !AjarLedger.InHall(mo.pos.xy) && NeckShut(), Where(mo) .. " " .. NeckState()); Pose(mo, 352, 1800, 270); WalkTo(352, 1600); }
		// ... and from the passage's side, south: the neck shut (its ceiling on its floor)
		if (End(90)) { Check("lgNeckShutFromThePassage", mo.pos.y > 1728 && !InThen(mo) && NeckShut(), Where(mo) .. " " .. NeckState()); }
		// THEN east of the hall, MAP21's (tools/post21.py): the security post walked into from the hall; the goods edge
		// down into the corridor's first stretch and back up; the night grille stops the walk north; the shut doors
		// where MAP21 has frames 103 and 104: USE does nothing, says nothing
		if (At()) { Pose(mo, OFF + 1500, DOOR_Y, 0); WalkTo(OFF + 1800, DOOR_Y); }
		if (End(90)) { Check("lgPostThenWalkedInto", InThen(mo) && mo.pos.x > OFF + POST_X0 + 40 && mo.pos.x < OFF + POST_X1, Where(mo)); Pose(mo, OFF + 1880, 1728, 0); WalkTo(OFF + 2048, 1728); }
		if (End(90)) { Check("lgGoodsEdgeDown", InThen(mo) && mo.pos.x > OFF + POST_X1 + 24 && mo.pos.z < MH_FLOOR - 30, Where(mo)); WalkTo(OFF + 2048, 2300); }
		if (End(150)) { Check("lgGrilleStops", InThen(mo) && mo.pos.y < GRILLE_Y && mo.pos.y > GRILLE_Y - 100, Where(mo)); Pose(mo, OFF + 2110, 1888, 0); h.said = ""; PressUse(mo); }
		if (End(10)) { Check("lgShutDoor103Nothing", Said() == "" && !h.carried, Said()); Pose(mo, OFF + 2016, 1600, 270); PressUse(mo); }
		if (End(10)) { Check("lgShutDoor104Nothing", Said() == "" && !h.carried, Said()); Pose(mo, OFF + 2048, 1728, 180); WalkTo(OFF + 1850, 1728); }
		if (End(90)) Check("lgGoodsEdgeBackUp", InThen(mo) && mo.pos.x < OFF + POST_X1 && mo.pos.z >= MH_FLOOR - 1, Where(mo));
		// the clocked door into 101, THEN, down again, carried THEN to the machine: the shutter stops it
		if (At()) { clocked.Used(mo); Pose(mo, -1552, -7408, 270); PressUse(mo); }
		if (At()) { Check("lgClockedIn101", clocked.frame == F(101), Said()); ToThen(mo); }
		if (End(30)) { Keys(); Pose(mo, OFF - 1552, -7408, 270); PressUse(mo); }
		if (End(5)) { Check("lgClockedCarriedThen", h.carried == clocked && InThen(mo), Said()); Pose(mo, OFF + 330, DOOR_Y, 0); WalkTo(OFF + 760, DOOR_Y); }
		if (End(170)) { Check("lgThroughTheOpenDoorsThen", InThen(mo) && mo.pos.x > OFF + 700, Where(mo)); Pose(mo, OFF + MX, MY, 90); h.said = ""; PressUse(mo); }
		if (End(10)) { Check("lgShutterStopsIt", h.carried == clocked && !F(170).door && ShutterDown() && Said() == "", MachineState()); Pose(mo, OFF + DESK_X, DESK_Y, 270); PressUse(mo); }
		// the desk without a key: nothing, nothing said
		if (End(10)) Check("lgDeskWithoutTheKey", !lg.keysTurned && !lg.firstIn && !lg.secondIn && AjarLedger.PanelShows() == AjarLedger.PANEL_NONE && ShutterDown() && Said() == "", MachineState());
		// the machine's first key, NOW in the stores' closet (PLAN.md, "MAP25: the machine's first key behind the stores'
		// red door (2026-12-02)"): there while the stores are Doom's, behind the red skull's Doom door (the clocked door
		// stays in hand meanwhile)
		if (At()) { Check("lgFirstKeyInTheCloset", Taken(ST) && FirstKeyThere(), FirstKeyState()); Pose(mo, 652, -150, 90); PressUse(mo); }
		if (End(40)) { Check("lgClosetLockedWithoutTheSkull", CZ(652, -92) <= 1 && !mo.FindInventory("RedSkull"), String.Format("leaf %.0f", CZ(652, -92))); WalkTo(652, 190); }
		if (End(60)) { Check("lgClosetNotEnteredWithoutTheSkull", mo.pos.y < -100 && !mo.FindInventory("AjarFirstKey") && FirstKeyThere(), Where(mo)); Door(77, 0); }
		if (End(100)) { Check("lgFirstKeyGoneWithTheStoresUntaken", !Taken(ST) && !FirstKeyThere() && FirstKeyThing(), FirstKeyState() .. " " .. Taking()); Door(77, 1); }
		if (End(100)) { Check("lgFirstKeyBackWithTheStoresTaken", Taken(ST) && FirstKeyThere(), FirstKeyState() .. " " .. Taking()); mo.GiveInventory("RedSkull", 1); Pose(mo, 652, -150, 90); PressUse(mo); }
		if (End(40)) { Check("lgClosetOpensWithTheSkull", CZ(652, -92) >= 60, String.Format("leaf %.0f", CZ(652, -92))); WalkTo(652, 190); }
		if (End(90))
		{
			Check("lgFirstKeyPickedUp", mo.FindInventory("AjarFirstKey") && !FirstKeyThing() && AjarStatusBar.KeyIcons(mo) == "AJKIF " && h.carried == clocked, FirstKeyState() .. " keys " .. AjarStatusBar.KeyIcons(mo));
			mo.TakeInventory("RedSkull", 1);
			Pose(mo, OFF + DESK_X, DESK_Y, 270);
			PressUse(mo);
		}
		// the first key alone: it goes into its switch, off the HUD; the shutter stays down; USE again: nothing
		if (End(10)) { Check("lgFirstKeyIn", lg.firstIn && !lg.secondIn && !lg.keysTurned && AjarLedger.PanelShows() == AjarLedger.PANEL && ShutterDown() && !mo.FindInventory("AjarFirstKey")
			&& AjarStatusBar.KeyIcons(mo) == "" && Said() == "", MachineState() .. " keys " .. AjarStatusBar.KeyIcons(mo)); PressUse(mo); }
		if (End(40)) Check("lgFirstAloneShutterDown", lg.firstIn && !lg.secondIn && !lg.keysTurned && AjarLedger.PanelShows() == AjarLedger.PANEL && ShutterDown() && Said() == "", MachineState());
		// a fresh desk (by script): the second key alone (the trip by script, MODE=9 makes it: YELLOW hung in the booth's
		// frame, the second key in hand): it goes into its switch; the shutter stays down
		if (At()) { lg.firstIn = false; lg.ShowPanel(); Check("lgFreshDesk", !lg.firstIn && !lg.secondIn && AjarLedger.PanelShows() == AjarLedger.PANEL_NONE && ShutterDown(), MachineState()); }
		if (At()) { AjarTheatre.TourHang(); Check("lgKeyInHand", mo.FindInventory("AjarHallKey") && AjarStatusBar.KeyIcons(mo) == "AJKIH ", AjarStatusBar.KeyIcons(mo)); PressUse(mo); }
		if (End(10)) Check("lgSecondKeyIn", lg.secondIn && !lg.firstIn && !lg.keysTurned && AjarLedger.PanelShows() == AjarLedger.PANEL_SECOND && !mo.FindInventory("AjarHallKey")
			&& AjarStatusBar.KeyIcons(mo) == "" && Said() == "", MachineState() .. " keys " .. AjarStatusBar.KeyIcons(mo));
		if (End(40)) { Check("lgSecondAloneShutterDown", ShutterDown() && !lg.keysTurned, MachineState()); mo.GiveInventory("AjarFirstKey", 1); PressUse(mo); }
		// the first key with it: both in, they turn, the shutter goes up
		if (End(10)) Check("lgKeysTurned", lg.keysTurned && lg.firstIn && lg.secondIn && AjarLedger.PanelLit() && !mo.FindInventory("AjarHallKey") && !mo.FindInventory("AjarFirstKey")
			&& AjarStatusBar.KeyIcons(mo) == "" && Said() == "", MachineState() .. " keys " .. AjarStatusBar.KeyIcons(mo));
		if (End(60)) { Check("lgShutterUp", ShutterUp(), MachineState()); PressUse(mo); }
		if (End(10)) Check("lgTurnedOnce", lg.keysTurned && AjarLedger.PanelLit() && Said() == "" && ShutterUp(), MachineState());
		if (At()) { Pose(mo, OFF + MX, MY, 90); PressUse(mo); }
		if (End(35))
		{
			Check("lgHungInTheMachine", clocked.frame == F(170) && shadow.frame == F(150), Said());
			Check("lgMachineRuns", lg.running && HallLight() == AjarLedger.BRIGHT && Said() == AjarLedger.EXPERIMENT && lg.words == 1 && lg.runs == 1, MachineState());
			Check("lgNoLeafAtTheNowEnd", shadow.bInvisible && !clocked.bInvisible, String.Format("shadow %d door %d", shadow.bInvisible, clocked.bInvisible));
		}
		// through it: the hall NOW, the last fight in four waves
		if (At()) MachineNow(mo);
		if (End(30)) { Keys(); Check("lgThroughToNow", InHallNow(mo) && lg.stoodIn, Where(mo)); firstArrived = lg.arrivedAt; }
		if (End(560)) Check("lgTheLastFight", fightAmb.Size() > 0 && FightCome() == fightAmb.Size() && !fightLate, FightWaves());
		// the NOW end: no leaf to take, nothing said
		if (At()) { Pose(mo, MX, MY, 90); h.said = ""; PressUse(mo); }
		if (End(10)) { Check("lgNowEndNothing", clocked.frame == F(170) && shadow.frame == F(150) && !h.carried && Said() == "", Said()); shadow.Used(mo); }
		if (End(5)) Check("lgNowEndLeafNothing", clocked.frame == F(170) && !h.carried && Said() == "", Said());
		// THEN: the clocked door down from 170, the machine stops; hung again, it runs again; no words either time
		if (At()) MachineThen(mo);
		if (End(30)) { Keys(); Check("lgThroughToThen", InThen(mo) && AjarLedger.InHall(mo.pos.xy - (OFF, 0)), Where(mo)); Pose(mo, OFF + MX, MY, 90); PressUse(mo); }
		if (End(10)) Check("lgDownThen", h.carried == clocked && !F(170).door && !F(150).door, Said());
		if (End(20)) { Check("lgStopsSilently", !lg.running && HallLight() == AjarLedger.DIM && lg.words == 1 && Said() != AjarLedger.EXPERIMENT, MachineState()); PressUse(mo); }
		if (End(20)) { Check("lgRunsAgain", clocked.frame == F(170) && lg.running && HallLight() == AjarLedger.BRIGHT && lg.runs == 2 && lg.words == 1 && Said() != AjarLedger.EXPERIMENT, MachineState()); MachineNow(mo); }
		if (End(30)) { Keys(); Check("lgBackNowNoNewFight", InHallNow(mo) && lg.arrivedAt == firstArrived && FightCome() == fightAmb.Size(), FightWaves()); }
		// the neck NOW, open while the machine runs (PLAN.md, "MAP25: the neck to Entryway is open while the machine runs
		// (2026-12-02)"): from the hall down the corridor and the passage south into Entryway's green corridor (or its
		// stand-in) and back; the clocked door taken down THEN (by script, the player NOW in the neck): it waits for him;
		// out of it, it comes down: shut from both sides; hung again THEN, it opens again
		if (End(70)) { Check("lgNeckOpenWhileRunning", lg.running && NeckOpen() && lg.neckMoves >= 1, NeckState()); Pose(mo, 1152, 1640, 180); WalkTo(700, 1640); }
		if (End(200)) WalkTo(700, DOOR_Y);
		if (End(70)) WalkTo(352, DOOR_Y);
		if (End(150)) WalkTo(352, 1600);
		if (End(90)) { Check("lgNeckWalkedIntoEntryway", mo.pos.y < 1640 && !InThen(mo) && (AjarClassic.PieceAt((-96, 900)) != 1 || AjarClassic.PieceAt(mo.pos.xy) == 1), Where(mo) .. String.Format(" piece %d", AjarClassic.PieceAt(mo.pos.xy))); WalkTo(352, DOOR_Y); }
		if (End(90)) { Check("lgNeckWalkedBack", mo.pos.y > 1760 && !InThen(mo) && RegionAt(mo) == SRC, Where(mo)); WalkTo(700, DOOR_Y); }
		if (End(150)) { Check("lgNeckBackInTheHall", InHallNow(mo), Where(mo)); Pose(mo, 352, 1696, 270); }
		if (End(10)) { neckWas = lg.neckWaited; h.UseFrame(F(170), mo); }
		if (End(100)) { Check("lgNeckWaitsForThePlayer", !lg.running && h.carried == clocked && lg.neckWaited > neckWas + 80 && NeckCeil() >= mo.pos.z + mo.height, NeckState() .. " " .. Where(mo)); WalkTo(352, 1800); }
		if (End(140)) Check("lgNeckShutWhenTheMachineStops", !lg.running && NeckShut() && mo.pos.y > 1728, NeckState() .. " " .. Where(mo));
		if (At()) { Pose(mo, 352, 1800, 270); WalkTo(352, 1600); }
		if (End(90)) { Check("lgNeckShutAgainFromThePassage", mo.pos.y > 1728 && NeckShut(), Where(mo)); Pose(mo, 352, 1600, 90); WalkTo(352, 1760); }
		if (End(90)) { Check("lgNeckShutAgainFromEntryway", mo.pos.y < 1664 && NeckShut(), Where(mo)); Pose(mo, OFF + MX, MY, 90); PressUse(mo); }
		if (End(100)) { Check("lgNeckOpenAgain", lg.running && clocked.frame == F(170) && NeckOpen() && lg.neckMoves >= 3, NeckState()); MachineNow(mo); }
		if (End(30)) { Keys(); Check("lgBackInTheHallNow", InHallNow(mo), Where(mo)); }
		// the red skull's Doom door in the machine's second mouth (since 2026-12-03; half25.zs): shut without the key,
		// open with it; the passage, the standing doorway (the machine runs) into AFTER; BLUE in the hall AFTER (by
		// script); back NOW through the doorway
		if (At()) { Pose(mo, MOUTH_X, MOUTH_FRONT_Y, 270); PressUse(mo); }
		if (End(40)) { Check("lgRedDoorLocked", CZ(MOUTH_X, MOUTH_LEAF_Y) <= MH_FLOOR + 1, String.Format("leaf %.0f", CZ(MOUTH_X, MOUTH_LEAF_Y))); mo.GiveInventory("RedSkull", 1); PressUse(mo); }
		if (End(50)) { Check("lgRedDoorOpens", CZ(MOUTH_X, MOUTH_LEAF_Y) >= MH_FLOOR + 60, String.Format("leaf %.0f", CZ(MOUTH_X, MOUTH_LEAF_Y))); Keys(WALKKEY); }
		if (End(60)) { Keys(); Check("lgThroughTheDoorwayAfter", InAfter(mo) && AjarLedger.InHall(mo.pos.xy - (AX, 0)), WhereA(mo)); Pose(mo, -1552 + AX, -7300, 270); blue.Used(mo); }
		if (At()) { Check("lgCarryingBlue", h.carried == blue, Said()); Pose(mo, MOUTH_X + AX, MOUTH_IN_Y, 270); Keys(WALKKEY); }
		if (End(45)) { Keys(); Check("lgBackNowThroughTheDoorway", InHallNow(mo) && h.carried == blue, Where(mo)); }
		// the post NOW, open from the hall (no door since 2026-12-03), walked into; a ruin with no way east: stone where
		// the goods edge and the turnstile were
		if (At()) { Pose(mo, 1600, DOOR_Y, 0); WalkTo(1800, DOOR_Y); }
		if (End(60)) { Check("lgPostNowWalkedInto", mo.pos.x > CLOSET_X && !InThen(mo) && RegionAt(mo) == SRC, Where(mo)); Pose(mo, 1880, 1728, 0); WalkTo(2100, 1728); }
		if (End(60)) { Check("lgPostNowNoWayEastAtTheEdge", !InThen(mo) && mo.pos.x < POST_X1 && mo.pos.x > POST_X1 - 40 && RegionAt(mo) == SRC, Where(mo)); Pose(mo, 1880, 1880, 0); WalkTo(2100, 1880); }
		if (End(60)) Check("lgPostNowNoWayEastAtTheTurnstile", !InThen(mo) && mo.pos.x < POST_X1 && mo.pos.x > POST_X1 - 40 && h.carried == blue, Where(mo));
		// BLUE in hand at the NOW end: nothing, nothing said
		if (At()) { Pose(mo, MX, MY, 90); h.said = ""; PressUse(mo); }
		if (End(10)) Check("lgNowEndTakesNothing", h.carried == blue && F(150).door == shadow && clocked.frame == F(170) && Said() == "", Said());
		// DN shut THEN (by script), the brass frame clear; NOW out of the hall by its corridor to the passage, the yellow
		// door, DN, BLUE in the brass frame: the level ends, the clocked door in the machine
		if (At()) Door(88, 0);
		if (End(150)) { Check("lgNightUntaken", !Taken(NIGHT) && CZ(480, 2144) >= 215.5, Taking()); Pose(mo, 1152, 1640, 180); WalkTo(700, 1640); }
		if (End(200)) WalkTo(700, DOOR_Y);
		if (End(70)) WalkTo(352, DOOR_Y);
		if (End(150)) { Check("lgCorridorToThePassage", mo.pos.x < 416 && !InThen(mo) && RegionAt(mo) == SRC && h.carried == blue, Where(mo)); mo.GiveInventory("YellowCard", 1); Pose(mo, 352, 1820, 90); PressUse(mo); }
		if (End(50)) WalkTo(352, 1964);
		if (End(60)) { Check("lgPastTheYellowDoor", mo.pos.y > 1872, Where(mo)); PressUse(mo); }
		if (End(50)) WalkTo(352, 2080);
		if (End(60)) { Check("lgInTheNightRoom", RegionAt(mo) == NIGHT, Where(mo)); Pose(mo, 470, 2144, 0); PressUse(mo); }
		if (End(10))
		{
			Check("lgBlueInBrass", blue.frame == F(117) && clocked.frame == F(170), Said());
			Check("lgOldWordsNeverSaid", oldWords == 0, String.Format("%d", oldWords));
			Done();
			Keys(WALKKEY);
		}
	}
	int PostCount(class<Actor> cls) { return CountIn(cls, CLOSET_X, 1640, 1968, 1944); }
	// the neck NOW (AjarLedger: NeckTick): shut, its ceiling on its floor; open, at its top; passable, the player's height
	int neckWas;
	double NeckCeil() { let lg = AjarLedger.Get(); return lg ? lg.NeckCeil() : 0; }
	bool NeckShut() { let lg = AjarLedger.Get(); return lg && lg.neck && lg.NeckCeil() <= lg.neckFloor + 0.5; }
	bool NeckOpen() { let lg = AjarLedger.Get(); return lg && lg.neck && lg.NeckCeil() >= lg.neckTop - 0.5; }
	bool NeckPassable() { let lg = AjarLedger.Get(); return lg && lg.neck && lg.NeckCeil() >= lg.neckFloor + 64; }
	string NeckState()
	{
		let lg = AjarLedger.Get();
		if (!lg || !lg.neck) return "no neck";
		return String.Format("the neck %.0f (floor %.0f, top %.0f), going %d, set off %d times, waited %d tics; running %d", lg.NeckCeil(), lg.neckFloor, lg.neckTop,
			lg.neckDir, lg.neckMoves, lg.neckWaited, lg.running);
	}

	// === MODE=14: the neck shut and open, four views (tools/smoke_MAP25_14.cfg shoots every 35 tics) ============
	// Through the player's own eyes: from tic 0 the neck shut from Entryway's green corridor, north; from 140 shut from
	// the passage, south; at 280 the machine run by script (the clocked door into 170, as the tour's MHANG); from 390
	// open from Entryway's green corridor into the passage; from 530 open from the passage into Entryway
	void NeckViews(Actor mo)
	{
		let lg = AjarLedger.Get();
		if (At())
		{
			mo.player.cheats |= CF_NOTARGET;
			NeckView(mo, 352, 1560, 90, 0, "shut, from Entryway's green corridor, north");
		}
		if (End(140)) { Check("nvNeckShut", lg && !lg.running && NeckShut(), NeckState()); NeckView(mo, 352, 1840, 270, 0, "shut, from the passage, south"); }
		if (End(140)) { clocked.Used(mo); h.UseFrame(F(170), mo); }
		if (End(110)) { Check("nvNeckOpen", lg && lg.running && NeckOpen(), NeckState()); NeckView(mo, 352, 1560, 90, 0, "open, from Entryway's green corridor, north into the passage"); }
		if (End(140)) NeckView(mo, 352, 1840, 270, 0, "open, from the passage, south into Entryway");
		if (End(140)) Done();
	}
	void NeckView(Actor mo, double x, double y, double ang, double pitch, string what)
	{
		Pose(mo, x, y, ang, pitch);         // the player's own eyes
		mo.player.camera = mo;
		Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST view=neck (%d,%d) %d at t=%d: %s; %s", int(x), int(y), int(ang), level.maptime, what, NeckState());
	}

	// the machine's first key lying in the stores' closet (its thing, nobody's yet): there (seen, to be picked up)
	AjarFirstKey FirstKeyThing()
	{
		let it = ThinkerIterator.Create("AjarFirstKey");
		AjarFirstKey k;
		while (k = AjarFirstKey(it.Next())) if (!k.owner) return k;
		return null;
	}
	bool FirstKeyThere()
	{
		let k = FirstKeyThing();
		return k && !k.bInvisible && AjarThenHandler.Get().KeyLies(k) && k.pos.x > 524 && k.pos.x < 780 && k.pos.y > -84 && k.pos.y < 220;
	}
	string FirstKeyState()
	{
		let k = FirstKeyThing();
		return k ? String.Format("the first key at (%.0f, %.0f) invisible %d special %d", k.pos.x, k.pos.y, k.bInvisible, k.bSpecial) : "no first key lying";
	}
	int CountIn(class<Actor> c, double x0, double y0, double x1, double y1)
	{
		int n = 0;
		let it = ThinkerIterator.Create(c);
		Actor a;
		while (a = Actor(it.Next())) if (a.pos.x > x0 && a.pos.x < x1 && a.pos.y > y0 && a.pos.y < y1) n++;
		return n;
	}
	int CountMonstersIn()
	{
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && AjarLedger.InHall(a.pos.xy)) n++;
		return n;
	}

	// === MODE=5: the tour's views of the machine hall, after the others (view numbers go on from theirs) ========
	// (x, y, angle, pitch, state: 0 THEN, 1 NOW untaken); at MKEYS the desk's keys are turned (the shutter goes up),
	// at MRED the red skull's door NOW (in the machine's second mouth since 2026-12-03) stands open, from MHANG on the clocked door hangs in 170 (its far end in 150) and
	// the machine runs
	static const double MVIEWS[] = {
		6820, 1792, 5, 0, 0,              // the hall THEN from its doorway: quiet, nobody
		7296, 1460, 90, -4, 0,            // the frame THEN from the desk: the shutter down over its mouth
		7296, 1660, 90, 0, 0,             // ... the shutter close to
		6474, 1792, 0, 0, 0,              // the hall's doors THEN from the passage: standing open, MACHINE HALL
		7296, 1640, 270, 30, 0,           // the desk's panel THEN: both switches empty, the lamp dark (since 2026-12-02)
		7296, 1640, 270, 30, 0,           // ... both keys turned, the lamp lit (MKEYS)
		7296, 1460, 90, -4, 0,            // the frame THEN, the shutter up: empty
		352, 1840, 270, 0, 1,             // the passage NOW, its south end: sealed (no way to Entryway while the machine does not run)
		352, 1560, 90, 0, 1,              // Entryway's green corridor, its north wall as id made it (the classic package)
		700, 1460, 35, 0, 1,              // the hall NOW from inside: Doom's, the machine dead, nobody
		1152, 2140, 270, 0, 1,            // the red skull's Doom door in the machine's second mouth, shut
		1152, 2140, 270, 0, 1,            // ... open (MRED): the passage, the standing doorway shut (the machine dead)
		7296, 1460, 90, -4, 0,            // the frame THEN with the clocked door hung: the machine running (MHANG)
		7296, 1650, 90, 0, 0,             // through the door from THEN: the hall NOW
		1152, 1460, 90, -4, 1,            // the machine's NOW end, the door hung THEN: its far side, no leaf
		// MAP21's surroundings (2026-12-01, tools/post21.py): THEN the security post, the corridor's first stretch,
		// the brass shutter in the north wall; NOW the post ruined, open from the hall
		7644, 1792, 0, 0, 0,              // the security post THEN from the hall, through its east doorway
		8054, 1928, 215, 6, 0,            // the post inside THEN: the porter's desk, the pass office, the turnstile
		8192, 1640, 90, 0, 0,             // the corridor's first stretch THEN, north: the night grille, the stub beyond
		8192, 1990, 270, 0, 0,            // ... south: the shut door where MAP21 has 104, the goods edge, NO DOORS
		1730, 1940, 315, 4, 1,            // the post NOW, ruined: the supplies for AFTER, the desk's wreck, stone in the east wall
		7296, 1950, 90, -8, 0             // the hall THEN, its north wall: the brass shutter, shut
	};
	const MKEYS = 5; const MRED = 11; const MHANG = 12;
	void MachineViews(Actor mo, int j, int before)
	{
		int n = MVIEWS.Size() / 5;
		if (j >= n)
		{
			AfterViews(mo, j - n, before + n);         // AFTER's (half25.zs), then "tour over"
			return;
		}
		if (j == MKEYS)
		{
			let lg = AjarLedger.Get();
			if (lg && !lg.keysTurned) { lg.TurnKeys(null); lg.RaiseShutter(512); }
		}
		if (j == MRED)
		{
			Sector sec = level.PointInSector((MOUTH_X, MOUTH_LEAF_Y));
			sec.MoveCeiling(256, sec.ceilingplane.PointToDist(sec.centerspot, MH_FLOOR + 68), -1, 1, false);
		}
		if (j == MHANG && !clocked.frame)
		{
			if (h.carried) { h.DropDoor(h.carried, mo); h.carried = null; }
			clocked.Used(mo);
			h.UseFrame(F(170), mo);
		}
		Console.MidPrint(smallfont, "");
		int st = int(MVIEWS[j * 5 + 4]);
		TourState(st, 0);
		double x = MVIEWS[j * 5], y = MVIEWS[j * 5 + 1];
		if (!tourCam) tourCam = AjarTourCam25(Actor.Spawn("AjarTourCam25", (x, y, 0)));
		tourCam.SetOrigin((x, y, FloorAt((x, y)) + 41), false);
		tourCam.angle = MVIEWS[j * 5 + 2];
		tourCam.pitch = MVIEWS[j * 5 + 3];
		tourCam.ClearInterpolation();
		mo.player.camera = tourCam;
		Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST view=%d place=machine %d %s (%d,%d) %d; %s", before + j, j,
			stateNames[st], int(x), int(y), int(MVIEWS[j * 5 + 2]), Taking());
	}
}
