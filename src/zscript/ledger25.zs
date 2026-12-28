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
// light back to 176); hung again it runs again, with no words. Since 2026-12-03 (PLAN.md, "MAP25: the machine is the
// way AFTER, in one step") its other leaf hangs AFTER, in the frame at the same spot (210; then.zs MachineFrame): the
// machine is the way AFTER, and NOW has no frame in the machine. The hall NOW and its rooms are sealed, never reached:
// no fight there (AjarAmbush cause 68 has no things), and its doorway in the passage is the passage's wall NOW. The neck
// NOW between Entryway's green corridor and the passage (NECK_TAG; tools/map_opendoor.py NECK) is open since 2026-12-05
// (PLAN.md, "MAP25: the yellow door NOW, the cloakroom's backpack, AFTER one storey and its frames old"): Entryway runs
// on into the stub of the passage, Doom's yellow door at its end; nothing here moves it (12-02 to 12-03 it stood open
// while the machine ran, 12-03 to 12-05 it was a leaf shut for good). AFTER's red skull's Doom door stands across it NOW
// too: on the morning of 12-05 open with no special ("MAP25: the red skull's door at the neck stands open NOW"), since
// "MAP25: the red skull's door at the neck is shut NOW, its lock to Entryway (built 2026-12-05)" shut, in the stores' red
// door's look, the red skull's lock on Entryway's side, none on the stub's, once open open for good; nothing here moves
// it either (NECK_TAG is on the neck's two pieces either side of its leaf, 72 high: its alcove and its reveal).
// FarEnd and Refuses are about frame 150, the machine's NOW end until 12-03: none now.
// While the machine runs it hums (HumTick; PLAN.md, "MAP25: AFTER's music, the wind and the machine's hum"), NOW and
// THEN, from its spot (NOW heard only through the sealed hall's walls); AFTER it is dead and silent.
// Since 2026-12-04 (PLAN.md, "Every stopped clock at 11:45"): at each start the lights THEN dip (DipTick: every sector
// THEN not under the sky sags to half its own light, flickers and comes back in two steps by 30 tics, the hall to
// BRIGHT; NOW and AFTER untouched), and at the first start the going clocks THEN (twenty to twelve) click to a quarter
// to, for good (Strike: each side THEN wearing one gets its twin, TwinName).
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
	const EXPERIMENT = "EXPERIMENT 1.\nIn the machine the clocked door reaches twice as far:\nforty years after your own time.";
	// said the first time the player's time is AFTER (AfterTick; PLAN.md, "MAP25: AFTER's music, the wind and the machine's
	// hum (built 2026-12-03)")
	const AFTER_WORDS = "AFTER.\nForty years on from your own time.";
	const NECK_TAG = 2504;             // NOW: the neck to Entryway (map_opendoor.NECK_TAG), its two pieces (the tests')

	bool running;                      // the clocked door hangs in 170: the machine runs
	bool stoodIn;                      // the player has stood in the hall NOW (the fight comes)
	bool keysTurned;                   // the desk's two keys turned: the shutter up, for good
	bool firstIn, secondIn;            // the first key in its switch, the second in its (in for good)
	int runs, words, arrivedAt, keysAt;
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
	// the lights' dip at each start (DipTick): every sector THEN not under the sky, its own light (looked at once, at the
	// first tic: LookDip), whether it is the hall's (LIGHT_TAG: it ends at BRIGHT); the dip's first tic + 1 (0: none)
	const DIP_TICS = 30;
	Array<int> dipSec, dipOwn;
	Array<bool> dipHall;
	bool dipLooked;
	int dipAt;
	int dips;                          // (the tests) dips begun
	// the clocks THEN struck a quarter to at the first start (Strike), for good
	bool struck;
	int struckSides;                   // (the tests) sides given their twin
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
			Strike();
			dipAt = level.maptime + 1;
			if (dipSec.Size()) dips++;
			DipTick();
		}
		else if (dipAt)                    // stopped during a dip: every sector to its own light, the hall DIM
		{
			dipAt = 0;
			for (int k = 0; k < dipSec.Size(); k++) level.sectors[dipSec[k]].SetLightLevel(dipOwn[k]);
		}
		if (on)
		{
			runs++;
			S_StartSound("weapons/bfgf", CHAN_AUTO, CHANF_UI, 1, ATTN_NONE);
			S_StartSound("plats/pt1_strt", CHAN_AUTO, CHANF_UI, 0.6, ATTN_NONE);
		}
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the machine %s at t=%d", on ? "runs" : "stops", level.maptime);
	}

	// the sectors THEN not under the sky and their own light, once (kept in a savegame)
	void LookDip()
	{
		if (dipLooked) return;
		dipLooked = true;
		let w = AjarThen.Find();
		if (!w) return;
		Array<bool> hall;
		hall.Resize(level.sectors.Size());
		let si = level.CreateSectorTagIterator(LIGHT_TAG);
		int s;
		while ((s = si.Next()) >= 0) hall[s] = true;
		for (int i = 0; i < level.sectors.Size(); i++)
		{
			Sector sec = level.sectors[i];
			if (w.TimeOf(sec.centerspot) != AjarThen.T_THEN || sec.GetTexture(Sector.ceiling) == skyflatnum) continue;
			dipSec.Push(i); dipOwn.Push(sec.lightlevel); dipHall.Push(hall[i]);
		}
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the dip: %d sectors THEN", dipSec.Size());
	}

	// a sector's own light, as LookDip found it (-1: not one that dips)
	int OwnOf(Sector sec)
	{
		int k = dipSec.Find(sec.Index());
		return k < dipSec.Size() ? dipOwn[k] : -1;
	}

	// the light `d` tics into the dip, of a sector whose own light is `own` and that ends at `end`: half (a sag of 10
	// tics), a flicker up and down, then back in two steps
	static int DipLevel(int own, int end, int d)
	{
		if (d < 10) return own / 2;
		if (d < 14) return own * 17 / 20;
		if (d < 20) return own * 11 / 20;
		if (d < DIP_TICS) return (own / 2 + end) / 2;
		return end;
	}

	void DipTick()
	{
		if (!dipAt) return;
		int d = level.maptime - (dipAt - 1);
		for (int k = 0; k < dipSec.Size(); k++)
		{
			int end = dipHall[k] && running ? BRIGHT : dipOwn[k];
			int l = DipLevel(dipOwn[k], end, d);
			Sector sec = level.sectors[dipSec[k]];
			if (sec.lightlevel != l) sec.SetLightLevel(l);
		}
		if (d >= DIP_TICS) dipAt = 0;
	}

	// a clock THEN that goes (twenty to twelve) and its twin at a quarter to: NB look 2 (gfx_institute.notices: AJINB2,
	// AJINQ2), look25's clocks (gfx_look25.p_clock: AJ5Q<nnn>T, AJ5Q<nnn>Q); "" for any other texture
	static string TwinName(string n)
	{
		n = n.MakeUpper();
		if (n == "AJINB2") return "AJINQ2";
		if (n.Length() == 8 && n.Left(4) == "AJ5Q" && n.Mid(7, 1) == "T") return n.Left(7) .. "Q";
		return "";
	}

	// the machine's first start: every side THEN wearing a going clock gets its twin, for good
	void Strike()
	{
		if (struck) return;
		struck = true;
		let w = AjarThen.Find();
		if (!w) return;
		for (int i = 0; i < level.sides.Size(); i++)
		{
			Side sd = level.sides[i];
			if (!sd.sector || w.TimeOf(sd.sector.centerspot) != AjarThen.T_THEN) continue;
			for (int p = Side.top; p <= Side.bottom; p++)
			{
				string tw = TwinName(TexMan.GetName(sd.GetTexture(p)));
				if (tw == "") continue;
				TextureID t = TexMan.CheckForTexture(tw, TexMan.Type_Any);
				if (!t.IsValid()) continue;
				sd.SetTexture(p, t);
				struckSides++;
			}
		}
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the clocks THEN struck a quarter to: %d sides at t=%d", struckSides, level.maptime);
	}

	override void Tick()
	{
		Super.Tick();
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h) return;
		LookDip();
		bool now = InMachine();
		if (now != running)
		{
			running = now;
			Run(now);
			if (now && !words) { words++; h.Say(EXPERIMENT); }
		}
		DipTick();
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
// puzzle25.steps plays it), MODE=10 the machine, its desk and shutter, the way AFTER through it, the pocket NOW sealed
// (LedgerTest), MODE=14 the neck (NeckViews), the tour's views of the hall (MachineViews, after the other views of
// MODE=5). Since 2026-12-03 (PLAN.md, "MAP25: the machine is the way AFTER, in one step") the clocked door hung in 170
// THEN has its other leaf AFTER in 210, the machine hall AFTER; NOW the machine has no frame --------------------------
extend class OpenDoorTest
{
	const MH_FLOOR = 56;
	// the machine's frame: in front of its mouth (local (512, 282)), facing it
	const MX = 1152; const MY = 1690;
	// the hall's doorway in its west wall, the corridor, the passage (y)
	const DOOR_Y = 1792;
	// the desk's panel THEN: on the dais north of the desk, facing it (OFF + DESK_X, DESK_Y)
	const DESK_X = 1152; const DESK_Y = 1604;
	// the hall's east doorway NOW and AFTER into the post (its mouth x 1664; the red skull's Doom door until 2026-12-03,
	// now at the neck AFTER: NECK_DOOR), the post behind it
	const RED_X = 1664; const CLOSET_X = 1712;
	// MAP21's security post east of the hall (x; NOW from CLOSET_X, the Doom door's 48 before it), its stretch's grille (y)
	const POST_X0 = 1680; const POST_X1 = 1936; const GRILLE_Y = 2048;
	// the shutter's middle (THEN: OFF + MX)
	const SHUT_Y = 1724;
	const MACHINE_AFTER = 210;         // the machine's frame AFTER: 170's far end (then.zs MachineFrame)
	// the neck (x 320..384, y 1664..1728): the red skull's Doom door's leaf y 1696..1712, AFTER (its key face north)
	// and NOW (since 2026-12-05; shut since "MAP25: the red skull's door at the neck is shut NOW, its lock to Entryway":
	// its key face south, to Entryway, none to the stub; once open open for good)
	const NECK_X = 352; const NECK_LEAF_Y = 1704;
	const LEDGE = 56;
	static const string GONEWORDS[] = { "The machine holds it.", "Still owed", "Bolted on the far side.", "The plate shows the machine hall's key" };

	bool GateOpen() { return CZ(OFF + 424, DOOR_Y) > MH_FLOOR + 100; }
	bool ShutterDown() { return AjarLedger.ShutterDown(); }
	bool ShutterUp() { return CZ(OFF + MX, SHUT_Y) >= MH_FLOOR + AjarLedger.SHUTTER_UP - 0.5; }
	bool InHallNow(Actor mo) { return AjarLedger.InHall(mo.pos.xy) && !InThen(mo); }
	int HallLight() { return Light(OFF + 1152, 1472); }
	bool InHallAfter(Actor mo) { return InAfter(mo) && AjarLedger.InHall(mo.pos.xy - (AX, 0)); }
	// through the clocked door in the machine: AFTER to THEN, THEN to AFTER
	void MachineThen(Actor mo) { Into(mo, MX + AX, MY, 90); }
	void MachineAfter(Actor mo) { Into(mo, OFF + MX, MY, 90); }
	// the neck's Doom door AFTER: its leaf's ceiling over the floor
	double NeckDoorAfter() { return CZ(NECK_X + AX, NECK_LEAF_Y) - MH_FLOOR; }

	// the words that are gone (2026-11-30): never said again; watched every tic
	int oldWords;
	string lastSaid;
	void OldWordsWatch()
	{
		if (h.said == lastSaid) return;
		lastSaid = h.said;
		for (int k = 0; k < GONEWORDS.Size(); k++) if (h.said.IndexOf(GONEWORDS[k]) >= 0) { oldWords++; Info("old words said: " .. h.said); }
	}

	// the last fight NOW went on 2026-12-03 (the hall NOW is never stood in): no ambusher of cause 68 is left
	int FightThings()
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		AjarAmbush a;
		while (a = AjarAmbush(it.Next())) if (a.args[0] == 68) n++;
		return n;
	}
	// the arrival AFTER is quiet: no monster alive in the machine hall AFTER, its post, its corridor, the passage, the
	// night room (NOW's boxes + AX)
	static const double QUIET_BOX[] = { 640, 1408, 1664, 2176,  1664, 1640, 1968, 1944,  416, 1760, 640, 1824,  288, 1728, 416, 2016,  192, 2016, 512, 2272 };
	int QuietCount()
	{
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || a.health <= 0) continue;
			for (int k = 0; k < QUIET_BOX.Size(); k += 4)
				if (a.pos.x > QUIET_BOX[k] + AX && a.pos.x < QUIET_BOX[k + 2] + AX && a.pos.y > QUIET_BOX[k + 1] && a.pos.y < QUIET_BOX[k + 3]) { n++; break; }
		}
		return n;
	}
	string MachineState()
	{
		let lg = AjarLedger.Get();
		return String.Format("light %d, running %d, runs %d, words %d, shutter %.0f, desk %d %d, panel %s; %s", HallLight(), lg ? lg.running : 0,
			lg ? lg.runs : 0, lg ? lg.words : 0, CZ(OFF + MX, SHUT_Y), lg ? lg.firstIn : 0, lg ? lg.secondIn : 0, AjarLedger.PanelShows(), Said());
	}
	string Quiet() { return String.Format("%d monsters alive by the machine AFTER; %d of the last fight's things", QuietCount(), FightThings()); }

	// the lights' dip at each start and the clocks THEN struck at the first (2026-12-04; PLAN.md, "Every stopped clock at
	// 11:45"): a sector THEN outside the hall, MAP21's post east of it, and the same NOW; the hall's clock THEN on its
	// south wall (map_opendoor_machine: (640, 0)-(768, 0) of the hall)
	const DIP_X = 1800;
	const CLOCKS_THEN = 5;             // the going clocks THEN: NB look 2 in the hall and MAP21's post, look25's two (3 sides)
	int postNowWas;                    // the post NOW's light before the start
	Sector PostThen() { return level.PointInSector((OFF + DIP_X, DOOR_Y)); }
	Sector PostNow() { return level.PointInSector((DIP_X, DOOR_Y)); }
	string HallClock()
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			Vector2 c = (l.v1.p + l.v2.p) / 2;
			if ((c - (OFF + 1344, 1408)).Length() < 1 && l.sidedef[0]) return TexMan.GetName(l.sidedef[0].GetTexture(Side.mid));
		}
		return "no line";
	}
	// the sides THEN wearing a going clock (one with a twin) and those wearing a twin
	void ClockSides(out int going, out int twins)
	{
		going = twins = 0;
		for (int i = 0; i < level.sides.Size(); i++)
		{
			Side sd = level.sides[i];
			if (!sd.sector || th.when.TimeOf(sd.sector.centerspot) != AjarThen.T_THEN) continue;
			for (int p = Side.top; p <= Side.bottom; p++)
			{
				string n = TexMan.GetName(sd.GetTexture(p)).MakeUpper();
				if (AjarLedger.TwinName(n) != "" && TexMan.CheckForTexture(AjarLedger.TwinName(n), TexMan.Type_Any).IsValid()) going++;
				else if (n == "AJINQ2" || (n.Length() == 8 && n.Left(4) == "AJ5Q" && n.Mid(7, 1) == "Q")) twins++;
			}
		}
	}
	bool ClocksGoing() { int g, t; ClockSides(g, t); return g == CLOCKS_THEN && t == 0 && HallClock() ~== "AJINB2"; }
	bool ClocksStruck() { int g, t; ClockSides(g, t); return g == 0 && t == CLOCKS_THEN && HallClock() ~== "AJINQ2"; }
	string ClockState()
	{
		let lg = AjarLedger.Get();
		int g, t;
		ClockSides(g, t);
		return String.Format("the hall's clock THEN %s; sides THEN: %d going, %d struck; struck %d (%d sides)", HallClock(), g, t, lg ? lg.struck : 0, lg ? lg.struckSides : 0);
	}
	int PostOwn() { let lg = AjarLedger.Get(); return lg ? lg.OwnOf(PostThen()) : -1; }
	string DipState()
	{
		let lg = AjarLedger.Get();
		return String.Format("the post THEN %d (its own %d), NOW %d (before the start %d), the hall %d; dip at %d, dips %d, %d sectors THEN, t=%d",
			PostThen().lightlevel, PostOwn(), PostNow().lightlevel, postNowWas, HallLight(), lg ? lg.dipAt : -1, lg ? lg.dips : -1, lg ? lg.dipSec.Size() : -1, level.maptime);
	}
	// before the first start: the clocks go, the post THEN at its own light, no dip
	void BeforeStart(string pre)
	{
		let lg = AjarLedger.Get();
		Check(pre .. "ClocksGoingBefore", lg && !lg.struck && ClocksGoing(), ClockState());
		Check(pre .. "PostThenOwnBefore", lg && PostOwn() > 0 && PostThen().lightlevel == PostOwn() && !lg.dipAt && !lg.dips, DipState());
		postNowWas = PostNow().lightlevel;
	}
	// a few tics into the first start: the post THEN below its own light, NOW not, the hall below DIM
	void InTheDip(string pre)
	{
		let lg = AjarLedger.Get();
		Check(pre .. "DipThen", lg && lg.dipAt && lg.dips == 1 && PostThen().lightlevel < PostOwn() && HallLight() < AjarLedger.DIM, DipState());
		Check(pre .. "NoDipNow", PostNow().lightlevel == postNowWas, DipState());
	}
	// the dip over: the post THEN at exactly its own light, the hall BRIGHT, the clocks THEN struck
	void AfterTheDip(string pre, int dips)
	{
		let lg = AjarLedger.Get();
		Check(pre .. "DipOver", lg && !lg.dipAt && lg.dips == dips && PostThen().lightlevel == PostOwn() && HallLight() == AjarLedger.BRIGHT && PostNow().lightlevel == postNowWas, DipState());
		Check(pre .. "ClocksStruck", lg && lg.struck && lg.struckSides == CLOCKS_THEN && ClocksStruck(), ClockState());
	}
	string NeckDoorState() { return String.Format("the neck's Doom door AFTER %.0f over the floor", NeckDoorAfter()); }

	// === MODE=1, step E: the experiment (puzzle25.step_e), after the trip (5b), hands empty =====================
	void Experiment(Actor mo)
	{
		OldWordsWatch();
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
		if (End(60)) { Check("sEShutterUp", ShutterUp(), MachineState()); BeforeStart("sE"); Pose(mo, OFF + MX, MY, 90); PressUse(mo); }
		// the lights THEN dip at the start (2026-12-04: the checks of the start read 5 tics later, the dip over)
		if (End(5)) InTheDip("sE");
		if (End(35))
		{
			AfterTheDip("sE", 1);
			Check("sEHungInTheMachine", clocked.frame == F(170) && shadow.frame == F(MACHINE_AFTER) && !h.carried, Said());
			Check("sEMachineRuns", lg.running && HallLight() == AjarLedger.BRIGHT && Said() == AjarLedger.EXPERIMENT && lg.words == 1, MachineState());
			Check("sELeafAfterSeen", !shadow.bInvisible && !clocked.bInvisible, String.Format("the leaf AFTER invisible %d", shadow.bInvisible));
			Check("sENoFrameNow", !F(150) && !F(117), "a frame 150 or 117 NOW");
			MachineAfter(mo);
		}
		// through it, one step: the machine hall AFTER, quiet; the neck's red skull's door NOW (since 2026-12-05 shut NOW, its
		// lock to Entryway; the way through never goes there NOW) still shut, the machine running: it does not move it
		if (End(30)) { Keys(); Check("sEInTheHallAfter", InHallAfter(mo), WhereA(mo)); Check("sENeckDoorStillShutNow", lg.running && NeckDoorShutNow() && NeckPiecesOpen(), NeckDoorNow()); }
		if (End(140)) Check("sEArrivalQuiet", !QuietCount() && !FightThings(), Quiet());
		// the leaf AFTER: USE does not take it down, and says why
		if (At()) { Pose(mo, MX + AX, MY, 90); h.said = ""; PressUse(mo); }
		if (End(10)) { Check("sELeafAfterNotTaken", Said() == AjarHandler.MACHINE_HOLDS && clocked.frame == F(170) && shadow.frame == F(MACHINE_AFTER) && !h.carried, Said()); MachineThen(mo); }
		// THEN: the door comes down from 170 (its leaf AFTER with it), the machine stops (no words); hung again, it runs again
		if (End(30)) { Keys(); Check("sEBackThen", InThen(mo), Where(mo)); Pose(mo, OFF + MX, MY, 90); PressUse(mo); }
		if (End(10)) { Check("sEDownThenStops", h.carried == clocked && !F(170).door && !F(MACHINE_AFTER).door && !lg.running && HallLight() == AjarLedger.DIM && lg.words == 1, MachineState()); PressUse(mo); }
		// (2026-12-04: read 40 tics after the hang, the second dip over, until then 10)
		if (End(40)) { Check("sEHungAgainRuns", clocked.frame == F(170) && shadow.frame == F(MACHINE_AFTER) && lg.running && HallLight() == AjarLedger.BRIGHT && lg.words == 1 && lg.runs == 2 && Said() != AjarLedger.EXPERIMENT, MachineState());
			AfterTheDip("sEAgain", 2); MachineAfter(mo); }
		if (End(30)) { Keys(); Check("sEAfterAgain", InHallAfter(mo) && !QuietCount(), WhereA(mo) .. "; " .. Quiet()); }
	}

	// === MODE=10: the machine, its desk and shutter, the way AFTER through it, the pocket NOW sealed ===============
	void LedgerTest(Actor mo)
	{
		OldWordsWatch();
		let lg = AjarLedger.Get();
		if (At())
		{
			Check("lgStart", lg && !lg.running && !lg.stoodIn && !lg.keysTurned && lg.words == 0, MachineState());
			Check("lgDeskEmpty", !lg.firstIn && !lg.secondIn && AjarLedger.PanelShows() == AjarLedger.PANEL_NONE, MachineState());
			Check("lgDoorsStandOpenThen", GateOpen(), String.Format("THEN's doors %.0f", CZ(OFF + 424, DOOR_Y)));
			Check("lgShutterDownThen", ShutterDown() && !AjarLedger.PanelLit(), MachineState());
			Check("lgNoShutterNow", CZ(MX, SHUT_Y) > MH_FLOOR + 200, String.Format("NOW %.0f", CZ(MX, SHUT_Y)));
			Check("lgHallEmpty", !CountMonstersIn() && !FightThings(), "monsters standing in the hall NOW, or the last fight's things");
			Check("lgStoresSupplies", CountIn("Soulsphere", 524, -84, 780, 220) == 1 && CountIn("BlueArmor", 524, -84, 780, 220) == 1
				&& CountIn("AjarDoor", 524, -84, 780, 220) == 0, String.Format("soul spheres %d, blue armours %d, doors %d", CountIn("Soulsphere", 524, -84, 780, 220),
				CountIn("BlueArmor", 524, -84, 780, 220), CountIn("AjarDoor", 524, -84, 780, 220)));
			// BLUE AFTER in the hall; the post AFTER holds the supplies (map_opendoor_after.POST_SUPPLIES; NOW's until
			// 2026-12-03, sealed now), the dais AFTER the megasphere; NOW nothing
			Check("lgBlueInTheHallAfter", !blue.frame && !blue.carried && (blue.pos.xy - (-1552 + AX, -7348)).Length() < 8, String.Format("BLUE at (%.0f, %.0f)", blue.pos.x, blue.pos.y));
			Check("lgPostSuppliesAfter", PostCount("Backpack", AX) == 1 && PostCount("RocketBox", AX) == 2 && PostCount("CellPack", AX) == 2 && PostCount("BlueArmor", AX) == 1 && PostCount("Soulsphere", AX) == 1,
				String.Format("backpacks %d, rocket boxes %d, cell packs %d, blue armours %d, soul spheres %d", PostCount("Backpack", AX), PostCount("RocketBox", AX), PostCount("CellPack", AX), PostCount("BlueArmor", AX), PostCount("Soulsphere", AX)));
			Check("lgMegasphereAfter", CountIn("Megasphere", 1160 + AX, 1500, 1290 + AX, 1640) == 1 && CountIn("Megasphere", 1160, 1500, 1290, 1640) == 0,
				String.Format("AFTER %d, NOW %d", CountIn("Megasphere", 1160 + AX, 1500, 1290 + AX, 1640), CountIn("Megasphere", 1160, 1500, 1290, 1640)));
			Check("lgNothingNow", CountIn("Inventory", 640, 1408, 1968, 2176) == 0, String.Format("%d things to take in the hall and the post NOW", CountIn("Inventory", 640, 1408, 1968, 2176)));
			// NOW north up Entryway's green corridor (or its stand-in) to the neck: its red skull's Doom door (since
			// 2026-12-05 shut NOW, its lock to Entryway) stops the walk; USE without the red skull: it stays shut; with it,
			// it opens (the skull taken away again: the checks below count the keys in hand); on into the stub of the
			// passage, Doom's yellow door at its end
			Pose(mo, 352, 1600, 90);
			WalkTo(352, 1800);
		}
		if (End(60)) { Check("lgNeckDoorStopsTheWalkNow", mo.pos.y > 1670 && mo.pos.y < 1696 && NeckDoorShutNow(), Where(mo) .. " " .. NeckDoorNow()); walking = false; Keys(); PressUse(mo); }
		if (End(40)) { Check("lgNeckDoorLockedNow", NeckDoorShutNow() && !mo.FindInventory("RedSkull"), NeckDoorNow()); mo.GiveInventory("RedSkull", 1); PressUse(mo); }
		if (End(40)) { Check("lgNeckDoorOpensWithTheRedSkullNow", NeckDoorOpenNow(), NeckDoorNow()); mo.TakeInventory("RedSkull", 1); WalkTo(352, 1800); }
		if (End(60)) { Check("lgThroughTheNeckNow", mo.pos.y > 1760 && mo.pos.y < 1856 && !InThen(mo) && !AjarLedger.InHall(mo.pos.xy) && NeckDoorOpenNow(), Where(mo) .. " " .. NeckState()); Pose(mo, 352, 1820, 90); PressUse(mo); }
		// the yellow door NOW: without the yellow card it refuses; with it, it opens, and beyond it DN (open THEN: open
		// NOW) and the night room NOW
		if (End(40)) { Check("lgYellowDoorRefusesNow", CZ(352, 1864) <= MH_FLOOR + 0.5 && !mo.FindInventory("YellowCard"), String.Format("leaf %.1f", CZ(352, 1864))); mo.GiveInventory("YellowCard", 1); PressUse(mo); }
		if (End(50)) { Check("lgYellowDoorOpensNow", CZ(352, 1864) >= MH_FLOOR + 60, String.Format("leaf %.1f", CZ(352, 1864))); WalkTo(352, 1964); }
		if (End(60)) { Check("lgPastTheYellowDoorNow", mo.pos.y > 1872 && !InThen(mo), Where(mo)); WalkTo(352, 2080); }
		if (End(60)) { Check("lgNightRoomNow", RegionAt(mo) == NIGHT && !InThen(mo) && mo.pos.y > 2016, Where(mo)); Pose(mo, 424, 2144, 0); h.said = ""; PressUse(mo); }
		// the night room NOW a dead end: no brass frame (USE before where it is AFTER does nothing, says nothing: Doom's
		// stone over it, the room taken), no frame, no door, nothing to take
		if (End(10)) Check("lgNightRoomDeadEndNow", !F(117) && !h.carried && Said() == "" && LyingIn(192, 2016, 512, 2272) == 0 && CountIn("AjarDoor", 192, 2016, 512, 2272) == 0,
			String.Format("%s; %d lying, %d doors", Said(), LyingIn(192, 2016, 512, 2272), CountIn("AjarDoor", 192, 2016, 512, 2272)));
		// the yellow door shuts again by itself (Doom's: 150 tics open) ...
		if (End(200)) Check("lgYellowDoorShutsAgainNow", CZ(352, 1864) <= MH_FLOOR + 0.5, String.Format("leaf %.1f", CZ(352, 1864)));
		// ... and back south through it from behind, the yellow card taken away: it opens without a key
		if (At()) { mo.TakeInventory("YellowCard", 1); Pose(mo, 352, 1900, 270); PressUse(mo); }
		if (End(50)) WalkTo(352, 1790);
		if (End(60)) Check("lgYellowDoorBackNoKeyNow", mo.pos.y < 1856 && !InThen(mo) && !mo.FindInventory("YellowCard"), Where(mo));
		// the machine hall's doorway in the stub's east wall: the passage's wall NOW; USE does nothing, says nothing; a run
		// at it stops at it: the hall NOW is not entered
		if (At()) { Pose(mo, 380, DOOR_Y, 0); h.said = ""; PressUse(mo); }
		if (End(30)) { Check("lgHallDoorShutNow", CZ(424, DOOR_Y) <= MH_FLOOR + 0.5 && Said() == "" && !h.carried, String.Format("the doorway NOW %.1f; %s", CZ(424, DOOR_Y), Said())); Pose(mo, 320, DOOR_Y, 0); Keys(RUNKEY); }
		if (End(50)) { Keys(); Check("lgHallNotEnteredNow", mo.pos.x < 416 && mo.pos.x > 380 && !InThen(mo) && !InHallNow(mo), Where(mo)); }
		// THEN east of the hall, MAP21's (tools/post21.py): the security post walked into from the hall; the goods door into
		// the corridor's first stretch sealed for the experiment (MAP28's words of that day; since 2026-12-28, an open way of
		// two steps before): a run at it stops at it, USE says so, from both sides; the stretch reached by the turnstile with
		// empty hands and left by it; the night grille stops the walk north; the shut doors where MAP21 has frames 103 and
		// 104, and the check frame's room's door beside 103: USE does nothing, says nothing
		if (At()) { Pose(mo, OFF + 1500, DOOR_Y, 0); WalkTo(OFF + 1800, DOOR_Y); }
		if (End(90)) { Check("lgPostThenWalkedInto", InThen(mo) && mo.pos.x > OFF + POST_X0 + 40 && mo.pos.x < OFF + POST_X1, Where(mo)); Pose(mo, OFF + 1880, 1728, 0); h.said = ""; WalkTo(OFF + 2048, 1728); }
		if (End(60)) { Check("lgGoodsDoorShutFromThePost", InThen(mo) && mo.pos.x < OFF + POST_X1 && mo.pos.x > OFF + POST_X1 - 40 && Said() == "", Where(mo)); walking = false; Keys(); PressUse(mo); }
		if (End(10)) { Check("lgGoodsDoorSealedFromThePost", h.said == Map28Voice.SEALED && CZ(OFF + POST_X1 + 8, 1728) <= MH_FLOOR - 40, Said()); Pose(mo, OFF + 1880, 1880, 0); WalkTo(OFF + 2048, 1880); }
		if (End(90)) { Check("lgCorridorByTheTurnstile", InThen(mo) && mo.pos.x > OFF + POST_X1 + 24 && mo.pos.z < MH_FLOOR - 30, Where(mo)); WalkTo(OFF + 2048, 2300); }
		if (End(150)) { Check("lgGrilleStops", InThen(mo) && mo.pos.y < GRILLE_Y && mo.pos.y > GRILLE_Y - 100, Where(mo)); Pose(mo, OFF + 2110, 1888, 0); h.said = ""; PressUse(mo); }
		if (End(10)) { Check("lgShutDoor103Nothing", Said() == "" && !h.carried, Said()); Pose(mo, OFF + 2110, 1824, 0); PressUse(mo); }
		if (End(10)) { Check("lgCheckRoomDoorNothing", Said() == "" && !h.carried && InThen(mo) && mo.pos.x < OFF + 2144, Said()); Pose(mo, OFF + 2016, 1600, 270); PressUse(mo); }
		if (End(10)) { Check("lgShutDoor104Nothing", Said() == "" && !h.carried, Said()); Pose(mo, OFF + 2048, 1728, 180); WalkTo(OFF + 1850, 1728); }
		if (End(60)) { Check("lgGoodsDoorShutFromTheCorridor", InThen(mo) && mo.pos.x > OFF + POST_X1 + 16 && mo.pos.x < OFF + POST_X1 + 56 && Said() == "", Where(mo)); walking = false; Keys(); PressUse(mo); }
		if (End(10)) { Check("lgGoodsDoorSealedFromTheCorridor", h.said == Map28Voice.SEALED, Said()); h.said = ""; Pose(mo, OFF + 2048, 1880, 180); WalkTo(OFF + 1850, 1880); }
		if (End(90)) Check("lgBackByTheTurnstile", InThen(mo) && mo.pos.x < OFF + POST_X1 && mo.pos.z >= MH_FLOOR - 17, Where(mo));
		// the clocked door into 101, THEN, down again, carried THEN to the machine: the shutter stops it
		if (At()) { clocked.Used(mo); Pose(mo, -1552, -7408, 270); PressUse(mo); }
		if (At()) { Check("lgClockedIn101", clocked.frame == F(101), Said()); ToThen(mo); }
		if (End(30)) { Keys(); Pose(mo, OFF - 1552, -7408, 270); PressUse(mo); }
		if (End(5)) { Check("lgClockedCarriedThen", h.carried == clocked && InThen(mo), Said()); Pose(mo, OFF + 330, DOOR_Y, 0); WalkTo(OFF + 760, DOOR_Y); }
		if (End(170)) { Check("lgThroughTheOpenDoorsThen", InThen(mo) && mo.pos.x > OFF + 700, Where(mo)); Pose(mo, OFF + MX, MY, 90); h.said = ""; PressUse(mo); }
		if (End(10)) { Check("lgShutterStopsIt", h.carried == clocked && !F(170).door && ShutterDown() && Said() == "", MachineState()); Pose(mo, OFF + 1880, 1880, 0); WalkTo(OFF + 2048, 1880); }
		// ... and with it in hand the turnstile lets nobody into the corridor
		if (End(90)) { Check("lgTurnstileRefusesTheDoor", h.carried == clocked && InThen(mo) && mo.pos.x < OFF + POST_X1, Where(mo) .. " " .. h.said); walking = false; Keys(); Pose(mo, OFF + DESK_X, DESK_Y, 270); h.said = ""; PressUse(mo); }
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
		if (At()) { BeforeStart("lg"); Pose(mo, OFF + MX, MY, 90); PressUse(mo); }
		// the lights THEN dip at the start (2026-12-04: the checks of the start read 5 tics later, the dip over)
		if (End(5)) InTheDip("lg");
		if (End(35))
		{
			AfterTheDip("lg", 1);
			Check("lgHungInTheMachine", clocked.frame == F(170) && shadow.frame == F(MACHINE_AFTER), Said());
			Check("lgMachineRuns", lg.running && HallLight() == AjarLedger.BRIGHT && Said() == AjarLedger.EXPERIMENT && lg.words == 1 && lg.runs == 1, MachineState());
			Check("lgLeafAfterSeen", !shadow.bInvisible && !clocked.bInvisible, String.Format("shadow %d door %d", shadow.bInvisible, clocked.bInvisible));
			Check("lgNoFrameNow", !F(150) && !F(117), "a frame 150 or 117 NOW");
			Check("lgNeckDoorNotMovedWhileRunning", lg.running && NeckDoorOpenNow() && NeckPiecesOpen(), NeckState());     // (as the player left it: open)
		}
		// through it, one step: the machine hall AFTER, quiet
		if (At()) MachineAfter(mo);
		if (End(30)) { Keys(); Check("lgThroughToAfter", InHallAfter(mo), WhereA(mo)); }
		if (End(140)) Check("lgArrivalQuiet", !QuietCount() && !FightThings(), Quiet());
		// the leaf AFTER: USE does not take it down (the words); again at once: nothing said; USE at the leaf itself: nothing
		if (At()) { Pose(mo, MX + AX, MY, 90); h.said = ""; PressUse(mo); }
		if (End(10)) { Check("lgLeafAfterNotTaken", Said() == AjarHandler.MACHINE_HOLDS && shadow.frame == F(MACHINE_AFTER) && clocked.frame == F(170) && !h.carried, Said()); h.said = ""; PressUse(mo); }
		if (End(10)) { Check("lgLeafAfterQuietAgain", Said() == "" && shadow.frame == F(MACHINE_AFTER) && !h.carried, Said()); shadow.Used(mo); }
		if (End(5)) Check("lgLeafItselfNotTaken", clocked.frame == F(170) && shadow.frame == F(MACHINE_AFTER) && !h.carried, Said());
		// THEN: the clocked door down from 170, its leaf AFTER with it, the machine stops; hung again, it runs again; no words
		if (At()) MachineThen(mo);
		if (End(30)) { Keys(); Check("lgThroughToThen", InThen(mo) && AjarLedger.InHall(mo.pos.xy - (OFF, 0)), Where(mo)); Pose(mo, OFF + MX, MY, 90); PressUse(mo); }
		if (End(10)) Check("lgDownThen", h.carried == clocked && !F(170).door && !F(MACHINE_AFTER).door && !shadow.frame, Said());
		if (End(20)) { Check("lgStopsSilently", !lg.running && HallLight() == AjarLedger.DIM && lg.words == 1 && Said() != AjarLedger.EXPERIMENT, MachineState()); Check("lgNeckDoorNotMovedStopped", NeckDoorOpenNow() && NeckPiecesOpen(), NeckState()); PressUse(mo); }
		// (2026-12-04: read 40 tics after the hang, the second dip over, until then 20)
		if (End(40)) { Check("lgRunsAgain", clocked.frame == F(170) && shadow.frame == F(MACHINE_AFTER) && lg.running && HallLight() == AjarLedger.BRIGHT && lg.runs == 2 && lg.words == 1 && Said() != AjarLedger.EXPERIMENT, MachineState());
			AfterTheDip("lgAgain", 2); MachineAfter(mo); }
		if (End(30)) { Keys(); Check("lgBackAfterQuiet", InHallAfter(mo) && !QuietCount(), WhereA(mo) .. "; " .. Quiet()); }
		// the red skull's Doom door at the neck AFTER (since 2026-12-03): from the passage it does not open without the red
		// skull; with it, it opens; through it to Entryway's piece AFTER (or the stand-in); the key taken away, it stays
		// open; back through it
		if (At()) { Pose(mo, NECK_X + AX, 1760, 270); PressUse(mo); }
		if (End(40)) { Check("lgNeckDoorLocked", NeckDoorAfter() <= 1 && !mo.FindInventory("RedSkull"), NeckDoorState()); mo.GiveInventory("RedSkull", 1); PressUse(mo); }
		if (End(50)) { Check("lgNeckDoorOpens", NeckDoorAfter() >= 60, NeckDoorState()); WalkTo(NECK_X + AX, 1600); }
		if (End(70)) { Check("lgThroughTheNeckAfter", InAfter(mo) && mo.pos.y < 1664, WhereA(mo)); mo.TakeInventory("RedSkull", 1); }
		if (End(140)) { Check("lgNeckDoorStaysOpen", NeckDoorAfter() >= 60 && !mo.FindInventory("RedSkull"), NeckDoorState()); WalkTo(NECK_X + AX, 1780); }
		if (End(70)) Check("lgBackThroughTheNeck", InAfter(mo) && mo.pos.y > 1728, WhereA(mo));
		// BLUE from the hall AFTER (by script)
		if (At()) { Pose(mo, -1552 + AX, -7300, 270); blue.Used(mo); }
		if (At()) Check("lgCarryingBlue", h.carried == blue, Said());
		// the post AFTER, open from the hall, walked into; a ruin with no way east: stone where the goods edge and the
		// turnstile were
		if (At()) { Pose(mo, 1600 + AX, DOOR_Y, 0); WalkTo(1800 + AX, DOOR_Y); }
		if (End(60)) { Check("lgPostAfterWalkedInto", mo.pos.x > CLOSET_X + AX && InAfter(mo), WhereA(mo)); Pose(mo, 1880 + AX, 1728, 0); WalkTo(2100 + AX, 1728); }
		if (End(60)) { Check("lgPostAfterNoWayEastAtTheEdge", InAfter(mo) && mo.pos.x < POST_X1 + AX && mo.pos.x > POST_X1 + AX - 40, WhereA(mo)); Pose(mo, 1880 + AX, 1880, 0); WalkTo(2100 + AX, 1880); }
		if (End(60)) Check("lgPostAfterNoWayEastAtTheTurnstile", InAfter(mo) && mo.pos.x < POST_X1 + AX && mo.pos.x > POST_X1 + AX - 40 && h.carried == blue, WhereA(mo));
		// BLUE in hand at the leaf AFTER: it takes nothing
		if (At()) { Pose(mo, MX + AX, MY, 90); PressUse(mo); }
		if (End(10)) Check("lgLeafAfterTakesNothing", h.carried == blue && shadow.frame == F(MACHINE_AFTER) && clocked.frame == F(170), Said());
		// DN shut THEN (by script), the brass frame AFTER clear; out of the hall AFTER by its corridor to the passage, the
		// yellow door, DN, BLUE in the brass frame AFTER: the level ends, the clocked door in the machine
		if (At()) Door(88, 0);
		if (End(150)) { Check("lgBrassAfterClear", CoverAfter() >= 215.5, String.Format("cover %.1f", CoverAfter())); Pose(mo, 1152 + AX, 1640, 180); WalkTo(700 + AX, 1640); }
		if (End(200)) WalkTo(700 + AX, DOOR_Y);
		if (End(70)) WalkTo(352 + AX, DOOR_Y);
		if (End(150)) { Check("lgCorridorToThePassage", mo.pos.x < 416 + AX && InAfter(mo) && h.carried == blue, WhereA(mo)); mo.GiveInventory("YellowCard", 1); Pose(mo, 352 + AX, 1820, 90); PressUse(mo); }
		if (End(50)) WalkTo(352 + AX, 1964);
		if (End(60)) { Check("lgPastTheYellowDoor", mo.pos.y > 1872 && InAfter(mo), WhereA(mo)); PressUse(mo); }
		if (End(50)) WalkTo(352 + AX, 2080);
		if (End(60)) { Check("lgInTheNightRoomAfter", InAfter(mo) && mo.pos.y > 2016, WhereA(mo)); Pose(mo, 470 + AX, 2144, 0); PressUse(mo); }
		if (End(10))
		{
			Check("lgBlueInBrassAfter", blue.frame == F(BRASS_AFTER) && clocked.frame == F(170), Said());
			Check("lgOldWordsNeverSaid", oldWords == 0, String.Format("%d", oldWords));
			Done();
			Keys(WALKKEY);
		}
	}
	int PostCount(class<Actor> cls, double dx = 0) { return CountIn(cls, CLOSET_X + dx, 1640, 1968 + dx, 1944); }
	// the neck NOW (since 2026-12-05; 12-03 to 12-05 a leaf shut for good): its two pieces either side of the red skull's
	// Doom door's leaf (NECK_TAG), 72 high since the door is shut NOW (PLAN.md, "MAP25: the red skull's door at the neck
	// is shut NOW, its lock to Entryway"): the alcove to Entryway (y 1664..1696) and the reveal to the stub (1712..1728)
	Sector NeckNow()
	{
		let si = level.CreateSectorTagIterator(AjarLedger.NECK_TAG);
		int s = si.Next();
		if (s < 0) return null;
		return level.sectors[s];
	}
	const NECK_HIGH = 72;
	bool NeckPiecesOpen()
	{
		let si = level.CreateSectorTagIterator(AjarLedger.NECK_TAG);
		int n = 0, i;
		while ((i = si.Next()) >= 0)
		{
			Sector s = level.sectors[i];
			if (abs(s.ceilingplane.ZAtPoint(s.centerspot) - s.floorplane.ZAtPoint(s.centerspot) - NECK_HIGH) > 0.5) return false;
			n++;
		}
		return n == 2;
	}
	// the leaf NOW: its ceiling over its floor (0 shut; 68 open: 4 under the pieces')
	double NeckLeafNow() { return CZ(NECK_X, NECK_LEAF_Y) - LEDGE; }
	string NeckState()
	{
		Sector s = NeckNow();
		if (!s) return "no neck";
		let lg = AjarLedger.Get();
		return String.Format("the neck NOW %.0f (floor %.0f), its door's leaf %.0f over the floor; running %d", s.ceilingplane.ZAtPoint(s.centerspot), s.floorplane.ZAtPoint(s.centerspot),
			NeckLeafNow(), lg ? lg.running : 0);
	}
	// the red skull's Doom door NOW in the neck as built: its leaf's sector (NECK_X, NECK_LEAF_Y) not a piece's, its floor
	// LEDGE; its face to Entryway (y 1696) the red skull's lock, Door_LockedRaise (0, 24, 0, 129): no delay; its face to
	// the stub (y 1712) Door_Open (0, 24), no key; both by USE, again and again, no monsteruse; its two jambs DOORRED
	bool NeckDoorBuiltNow()
	{
		Sector s = level.PointInSector((NECK_X, NECK_LEAF_Y));
		Sector n = NeckNow();
		if (!s || !n || s.Index() == n.Index()) return false;
		if (abs(s.floorplane.ZAtPoint(s.centerspot) - LEDGE) > 0.01) return false;
		int jambs = 0, south = 0, north = 0;
		for (int i = 0; i < s.lines.Size(); i++)
		{
			Line l = s.lines[i];
			if (!l.sidedef[1])
			{
				if (l.special) return false;
				if (TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) ~== "DOORRED") jambs++;
				continue;
			}
			if (!(l.activation & SPAC_Use) || (l.activation & SPAC_MUse) || !(l.flags & Line.ML_REPEAT_SPECIAL) || l.args[0] || l.args[1] != 24) return false;
			double y = (l.v1.p.y + l.v2.p.y) / 2;
			if (abs(y - 1696) < 0.5 && l.special == 13 && l.args[2] == 0 && l.args[3] == 129) south++;
			else if (abs(y - 1712) < 0.5 && l.special == 11 && !l.args[2]) north++;
			else return false;
		}
		return jambs == 2 && south == 1 && north == 1;
	}
	bool NeckDoorShutNow() { return NeckDoorBuiltNow() && NeckLeafNow() <= 0.5; }
	bool NeckDoorOpenNow() { return NeckDoorBuiltNow() && NeckLeafNow() >= NECK_HIGH - 4.5; }
	string NeckDoorNow()
	{
		Sector s = level.PointInSector((NECK_X, NECK_LEAF_Y));
		string info = String.Format("the leaf NOW: sector %d floor %.0f ceiling %.0f; lines:", s.Index(), s.floorplane.ZAtPoint(s.centerspot), s.ceilingplane.ZAtPoint(s.centerspot));
		for (int i = 0; i < s.lines.Size(); i++)
		{
			Line l = s.lines[i];
			info = info .. String.Format(" (%.0f,%.0f)-(%.0f,%.0f) special %d (%d %d %d %d) act %x flags %x mid %s top %s%s;", l.v1.p.x, l.v1.p.y, l.v2.p.x, l.v2.p.y, l.special,
				l.args[0], l.args[1], l.args[2], l.args[3], l.activation, l.flags,
				TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)), TexMan.GetName(l.sidedef[0].GetTexture(Side.top)),
				l.sidedef[1] ? " / " .. TexMan.GetName(l.sidedef[1].GetTexture(Side.top)) : "");
		}
		return info .. " " .. NeckState();
	}
	// a Doom door's look by its textures' names (the stores' red door's and the neck's, 2026-12-05): its alcove's
	// one-sided walls (the lock's strips), the uppers of the leaf's faces (on the side that is not the leaf's), the leaf's
	// jambs, its flats; `distinct`: each name once (the stores' far face is two lines)
	string Put(string list, string name, bool distinct) { return distinct && list.IndexOf(name .. " ") >= 0 ? list : list .. name .. " "; }
	string DoorLook(double x, double yAlcove, double yLeaf, bool distinct = false)
	{
		Sector al = level.PointInSector((x, yAlcove)), lf = level.PointInSector((x, yLeaf));
		string strips = "", faces = "", jambs = "";
		for (int i = 0; i < al.lines.Size(); i++) if (!al.lines[i].sidedef[1]) strips = Put(strips, TexMan.GetName(al.lines[i].sidedef[0].GetTexture(Side.mid)), distinct);
		for (int k = 0; k < lf.lines.Size(); k++)
		{
			Line l = lf.lines[k];
			if (!l.sidedef[1]) { jambs = Put(jambs, TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)), distinct); continue; }
			Side sd = l.sidedef[0].sector == lf ? l.sidedef[1] : l.sidedef[0];
			faces = Put(faces, TexMan.GetName(sd.GetTexture(Side.top)), distinct);
		}
		return String.Format("strips %s| faces %s| jambs %s| leaf %s %s", strips, faces, jambs, TexMan.GetName(lf.GetTexture(Sector.floor)), TexMan.GetName(lf.GetTexture(Sector.ceiling)));
	}
	double Height(double x, double y) { Sector s = level.PointInSector((x, y)); return s.ceilingplane.ZAtPoint(s.centerspot) - s.floorplane.ZAtPoint(s.centerspot); }
	// the stores' red door NOW (map_opendoor.doom_door at ST_BOX's north wall): its alcove y -132..-100, its leaf -100..-84
	const ST_DOOR_X = 652; const ST_ALCOVE_Y = -116; const ST_LEAF_Y = -92;
	// the neck's look NOW: the alcove 72 high, its strips DOORRED, the leaf's faces DOOR3, its jambs DOORRED, its flats
	// FLAT20, all as the stores' red door's (by name, the stores taken), the alcove's light and the leaf's as theirs; the
	// reveal to the stub 72 high, no strips. (The alcove's flats are not compared: the stores' look has none for them, so
	// they stay the Institute's corridor's there; the neck's are the source's Doom look's, FLOOR4_8 and CEIL3_5)
	bool NeckLooksAsTheStoresNow()
	{
		string neck = DoorLook(NECK_X, 1680, NECK_LEAF_Y);
		if (neck != "strips DOORRED DOORRED | faces DOOR3 DOOR3 | jambs DOORRED DOORRED | leaf FLAT20 FLAT20") return false;
		if (!Taken(ST) || DoorLook(NECK_X, 1680, NECK_LEAF_Y, true) != DoorLook(ST_DOOR_X, ST_ALCOVE_Y, ST_LEAF_Y, true) || abs(Height(ST_DOOR_X, ST_ALCOVE_Y) - NECK_HIGH) > 0.5) return false;
		if (Light(NECK_X, 1680) != Light(ST_DOOR_X, ST_ALCOVE_Y) || Light(NECK_X, NECK_LEAF_Y) != Light(ST_DOOR_X, ST_LEAF_Y)) return false;
		if (abs(Height(NECK_X, 1680) - NECK_HIGH) > 0.5 || abs(Height(NECK_X, 1720) - NECK_HIGH) > 0.5) return false;
		Sector rv = level.PointInSector((NECK_X, 1720));
		for (int i = 0; i < rv.lines.Size(); i++) if (!rv.lines[i].sidedef[1] && TexMan.GetName(rv.lines[i].sidedef[0].GetTexture(Side.mid)) ~== "DOORRED") return false;
		return true;
	}
	string Flats(double x, double y) { Sector s = level.PointInSector((x, y)); return String.Format("%s/%s light %d", TexMan.GetName(s.GetTexture(Sector.floor)), TexMan.GetName(s.GetTexture(Sector.ceiling)), s.lightlevel); }
	string NeckLook()
	{
		return String.Format("the neck: %s, alcove %.0f (%s), leaf (%s), reveal %.0f (%s); the stores' (taken %d): %s, alcove %.0f (%s), leaf (%s)", DoorLook(NECK_X, 1680, NECK_LEAF_Y),
			Height(NECK_X, 1680), Flats(NECK_X, 1680), Flats(NECK_X, NECK_LEAF_Y), Height(NECK_X, 1720), Flats(NECK_X, 1720),
			Taken(ST), DoorLook(ST_DOOR_X, ST_ALCOVE_Y, ST_LEAF_Y), Height(ST_DOOR_X, ST_ALCOVE_Y), Flats(ST_DOOR_X, ST_ALCOVE_Y), Flats(ST_DOOR_X, ST_LEAF_Y));
	}
	// Doom's keys out of hand (MODE=3 and 14: a USE "with no key")
	void TakeKeys(Actor mo)
	{
		for (int n = 0; n < 32; n++)
		{
			Inventory k = null;
			for (Inventory i = mo.Inv; i; i = i.Inv) if (i is "Key") { k = i; break; }
			if (!k) return;
			k.Destroy();
		}
	}
	bool NoKeys(Actor mo) { for (Inventory i = mo.Inv; i; i = i.Inv) if (i is "Key") return false; return true; }
	// (the tour) the neck's door NOW opened as a USE at its face to Entryway with the red skull in hand opens it (the
	// line's own special, from the player; the skull taken away again)
	void OpenNeckDoorByItsLock(Actor mo)
	{
		Sector s = level.PointInSector((NECK_X, NECK_LEAF_Y));
		bool had = mo.FindInventory("RedSkull") != null;
		if (!had) mo.GiveInventory("RedSkull", 1);
		for (int i = 0; i < s.lines.Size(); i++) if (s.lines[i].special == 13) s.lines[i].Activate(mo, 0, SPAC_Use);
		if (!had) mo.TakeInventory("RedSkull", 1);
	}

	// === MODE=14: the neck (tools/smoke_MAP25_14.cfg shoots every 35 tics) ========================================
	// Through the player's own eyes. NOW (since 2026-12-05, PLAN.md "MAP25: the red skull's door at the neck is shut NOW,
	// its lock to Entryway") the red skull's Doom door shut in the neck, in the stores' red door's look: from Vadim's spot,
	// from Entryway's green corridor north, nearer; the stores' red door shut from as near (the two side by side); the
	// door from the stub, south. A walk at it from the corridor stops at its leaf; USE with no key: shut; the red skull
	// given, USE: it opens (the skull taken away again, it stays open). Then open: from Vadim's spot, the corridor,
	// nearer, under its lip, in the neck, from the stub south; the yellow door open, the night room; the machine run by
	// script (the clocked door into 170, as the tour's MHANG): it does not move the neck's door; AFTER the red skull's
	// Doom door from the passage, shut; opened (by script, the red skull given): from the passage south into Entryway's
	// piece AFTER; from there north
	int neckOpenedAt;
	void NeckViews(Actor mo)
	{
		let lg = AjarLedger.Get();
		if (At())
		{
			mo.player.cheats |= CF_NOTARGET;
			Check("nvNeckDoorShutNow", lg && !lg.running && NeckDoorShutNow() && NeckPiecesOpen(), NeckDoorNow());
			Check("nvNeckDoorLooksAsTheStoresNow", NeckLooksAsTheStoresNow(), NeckLook());
			HideNear(352, 1620, 192, true);
			NeckView(mo, 300, 1560, 75, 0, "NOW from Entryway's green corridor, north-north-east at the neck (Vadim's spot and angle of 2026-12-05 as near as known): the red skull's door shut, its alcove");
		}
		if (End(140)) { HideNear(0, 0, 0, false); NeckView(mo, 352, 1440, 90, 0, "NOW the red skull's door shut, from Entryway's green corridor, north"); }
		if (End(140)) NeckView(mo, 352, 1600, 90, 0, "NOW, nearer: the red skull's door shut in its alcove (the strips DOORRED, the leaf DOOR3)");
		if (End(140)) NeckView(mo, ST_DOOR_X, -196, 90, 0, String.Format("NOW the stores' red door shut, from as near (the stores taken %d): beside the neck's", Taken(ST)));
		if (End(140)) NeckView(mo, 352, 1840, 270, 0, "NOW from the stub, south: the red skull's door shut, its face to the stub (no lock)");
		// a walk at it from the corridor, no key in hand: it stops at the leaf; USE: shut; the red skull, USE: open
		if (End(140)) { TakeKeys(mo); Pose(mo, NECK_X, 1600, 90); WalkTo(NECK_X, 1800); }
		if (End(60)) { Check("nvNeckDoorStopsAWalkNow", mo.pos.y > 1670 && mo.pos.y < 1696 && NeckDoorShutNow(), Where(mo) .. "; " .. NeckDoorNow()); walking = false; Keys(); PressUse(mo); }
		if (End(40)) { Check("nvNeckDoorLockedFromEntrywayNow", NeckDoorShutNow() && NoKeys(mo), NeckDoorNow()); mo.GiveInventory("RedSkull", 1); PressUse(mo); }
		if (End(40)) { Check("nvNeckDoorOpensWithTheRedSkullNow", NeckDoorOpenNow(), NeckDoorNow()); mo.TakeInventory("RedSkull", 1); neckOpenedAt = level.maptime; }
		if (At()) { HideNear(352, 1620, 192, true); NeckView(mo, 300, 1560, 75, 0, "NOW, opened with the red skull: from Vadim's spot, the yellow door beyond"); }
		if (End(140)) { HideNear(0, 0, 0, false); NeckView(mo, 352, 1440, 90, 0, "NOW open, from Entryway's green corridor, north: the yellow door at the end"); }
		if (End(140)) NeckView(mo, 352, 1600, 90, 0, "NOW open, nearer: the alcove, the leaf's lip, the stub of the passage, the yellow door");
		if (End(140)) NeckView(mo, 352, 1676, 90, -10, "NOW under the open door's lip, from its alcove: the lip DOOR3, the jambs DOORRED");
		if (End(140)) NeckView(mo, 352, 1704, 70, 0, "NOW in the neck, north-east: the stub's east wall, the machine hall's doorway the passage's wall");
		if (End(140)) { Check("nvNeckDoorStaysOpenNow", NeckDoorOpenNow() && NoKeys(mo) && level.maptime - neckOpenedAt >= 300, NeckDoorNow() .. String.Format("; open %d tics", level.maptime - neckOpenedAt)); NeckView(mo, 352, 1840, 270, 0, "NOW from the stub, south: the neck open into Entryway's green corridor"); }
		if (End(140)) { mo.GiveInventory("YellowCard", 1); Pose(mo, 352, 1820, 90); PressUse(mo); }
		if (End(60)) NeckView(mo, 352, 1780, 90, 0, "NOW the yellow door open: DN and the night room beyond");
		if (End(140)) NeckView(mo, 240, 2144, 0, 0, "NOW the night room, east (DN open THEN, the room taken): Doom's stone where the brass frame is AFTER");
		if (End(140)) { Door(88, 0); }
		if (End(150)) NeckView(mo, 240, 2144, 0, 0, "NOW the night room, east, DN shut THEN (the room not taken)");
		if (End(140)) { Door(88, 1); mo.TakeInventory("YellowCard", 1); }
		if (End(150)) { clocked.Used(mo); h.UseFrame(F(170), mo); }
		if (End(110)) { Check("nvNeckDoorNotMovedByTheMachine", lg && lg.running && NeckDoorOpenNow() && NeckPiecesOpen(), NeckState()); NeckView(mo, NECK_X + AX, 1840, 270, 0, "AFTER, the red skull's Doom door from the passage, shut"); }
		if (End(140)) { Check("nvNeckDoorShutAfter", NeckDoorAfter() <= 1, NeckDoorState()); mo.GiveInventory("RedSkull", 1); Pose(mo, NECK_X + AX, 1760, 270); PressUse(mo); }
		if (End(60)) { Check("nvNeckDoorOpenAfter", NeckDoorAfter() >= 60, NeckDoorState()); NeckView(mo, NECK_X + AX, 1840, 270, 0, "AFTER, the red skull's Doom door open, from the passage, south"); }
		if (End(140)) NeckView(mo, NECK_X + AX, 1560, 90, 0, "AFTER, the red skull's Doom door open, from Entryway's side, north");
		if (End(140)) Done();
	}
	// (the view from Vadim's spot only) Entryway's monsters NOW between it and the neck hidden for its shot, shown again
	// at the next; nothing of MODE=14 is about them
	Array<Actor> hidden;
	void HideNear(double x, double y, double r, bool hide)
	{
		if (!hide) { for (int i = 0; i < hidden.Size(); i++) if (hidden[i]) hidden[i].bInvisible = false; hidden.Clear(); return; }
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && !a.bInvisible && (a.pos.xy - (x, y)).Length() < r) { a.bInvisible = true; hidden.Push(a); }
	}
	void NeckView(Actor mo, double x, double y, double ang, double pitch, string what)
	{
		Pose(mo, x, y, ang, pitch);         // the player's own eyes
		mo.player.camera = mo;
		Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST view=neck (%d,%d) %d at t=%d: %s; %s; %s", int(x), int(y), int(ang), level.maptime, what, NeckState(), NeckDoorState());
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
	// things to take lying in a box (nobody's)
	int LyingIn(double x0, double y0, double x1, double y1)
	{
		int n = 0;
		let it = ThinkerIterator.Create("Inventory");
		Inventory a;
		while (a = Inventory(it.Next())) if (!a.owner && a.pos.x > x0 && a.pos.x < x1 && a.pos.y > y0 && a.pos.y < y1) n++;
		return n;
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

	// === MODE=23: the test frame of the 14th in the hall THEN, empty; its wreck AFTER; the night keys' box shut
	// (tools/stand21.py, post21.key_box; tools/smoke_MAP25_23.cfg shoots every 35 tics) ==============================
	// a point of the hall (MAP21's numbers), THEN (at OFF) or AFTER (at AX)
	void StandPose(Actor mo, double x, double y, double at, double ang, double pitch = 0) { Pose(mo, 640 + x + at, 1408 + y, ang, pitch); }
	void StandView(Actor mo, double x, double y, double at, double ang, double pitch, string what)
	{
		StandPose(mo, x, y, at, ang, pitch);
		mo.player.camera = mo;
		Info(String.Format("view (%d,%d) %d at t=%d: %s", int(x), int(y), int(ang), level.maptime, what));
	}
	void StandUse(Actor mo, double x, double y) { StandPose(mo, x, y, OFF, 90); h.said = ""; PressUse(mo); }
	Vector2 LeafEnd(AjarDoor d, int sign) { return d.pos.xy + Actor.AngleToVector(d.angle - 90) * 32 * sign; }
	// d hung in the machine (its copy at `at`): between the wings, whose faces are x 464 and 560, by 2 at least (leaf.zs;
	// MAP21's MODE=9 had this check until 2026-12-23, its door no longer hangs in the machine)
	void LeafOffTheWings(string what, AjarDoor d, double at)
	{
		Vector2 p = LeafEnd(d, -1), q = LeafEnd(d, 1);
		double a = p.x - 640 - at, b = q.x - 640 - at;
		Check(what, d.frame && min(a, b) >= 466 - 0.001 && max(a, b) <= 558 + 0.001, String.Format("the leaf from x %.1f to %.1f, frame %d", a, b, d.frame ? d.frame.args[0] : 0));
	}
	void StandTest(Actor mo)
	{
		AjarFrame f = F(172);
		if (At())
		{
			mo.bInvisible = true;
			Check("tfStandsEmptyThen", f && !f.door && InThen(f) && (f.pos.xy - (640 + 256 + OFF, 1408 + 352)).Length() < 40, f ? Where(f) : "no frame 172");
			Check("tfNoneNow", f && !h.TwinFrame(f) && FloorAt((640 + 216, 1408 + 360)) == MH_FLOOR && FloorAt((640 + 216 + OFF, 1408 + 360)) == MH_FLOOR + 144,
				String.Format("the post's place: %.0f NOW, %.0f THEN", FloorAt((640 + 216, 1408 + 360)), FloorAt((640 + 216 + OFF, 1408 + 360))));
			StandUse(mo, 256, 312);
		}
		if (At()) { Check("tfEmptyHands", !h.carried && !f.door && h.said == "An empty frame. It wants a door.", h.said); red.Used(mo); }
		if (At()) StandUse(mo, 256, 312);
		if (At()) { Check("tfRefusesRed", h.carried == red && !f.door && h.said == "This frame takes only the clocked door.", h.said); StandPose(mo, 700, 60, OFF, 270); h.DropDoor(red, mo); h.carried = null; clocked.Used(mo); }     // (RED put down clear of the frame)
		if (At()) StandUse(mo, 256, 312);
		if (At()) { Check("tfRefusesTheClockedDoor", h.carried == clocked && !f.door && h.said == "This frame has no other time.\nThe clocked door will not hang in it.", h.said); StandUse(mo, 440, 736); }
		if (At()) Check("nightKeysBoxSilent", h.said == "" && h.carried == clocked, h.said);
		// MAP21's goods lift's doorway in the corridor's stretch (post21.LIFT_WAY): sealed, MAP28's words of that day
		if (At()) { StandPose(mo, 1464, 584, OFF, 0); h.said = ""; PressUse(mo); }
		if (End(3)) Check("goodsLiftSealed", h.said == Map28Voice.SEALED && h.carried == clocked, h.said .. " " .. Where(mo));
		if (At()) StandView(mo, 1345, 480, OFF, 33, 0, "the 15th THEN in the corridor's stretch: the goods lift's doorway, sealed");
		if (Seg(65)) {}
		if (At()) StandView(mo, 24, 384, OFF, 0, 0, "the 15th THEN from the west doorway: the empty test frame, the machine beyond");
		if (End(69)) StandView(mo, 256, 200, OFF, 90, -6, "THEN before the empty test frame: the plate and the tag");
		if (End(70)) StandView(mo, 512, 64, OFF, 118, 0, "THEN from the hall's south side: the empty test frame and the machine");
		if (End(70)) StandView(mo, 340, 560, OFF, 245, 0, "THEN the test frame from behind");
		if (End(70)) StandView(mo, 480, 610, OFF, 90, 0, "THEN the brass shutter and the night keys' box, its lid shut");
		if (End(70)) StandView(mo, 440, 690, OFF, 90, 5, "THEN the night keys' box, near: the lid, the hasp");
		// the clocked door in the machine, by script: its leaves off the wings; AFTER the wreck
		if (End(70)) { let lg = AjarLedger.Get(); lg.TurnKeys(null); lg.RaiseShutter(512); h.UseFrame(F(170), mo); }
		if (End(35))
		{
			Check("tfClockedInTheMachine", clocked.frame == F(170) && shadow.frame == F(210) && !h.carried, h.said);
			LeafOffTheWings("clockedLeafKeepsOffTheWings", clocked, OFF);
			LeafOffTheWings("shadowLeafKeepsOffTheWings", shadow, AX);
			StandView(mo, 24, 384, AX, 0, 4, "AFTER from the west doorway: the wreck of the test frame");
		}
		if (End(70)) StandView(mo, 256, 236, AX, 90, 14, "AFTER the wreck from the south: the plate on the fallen lintel");
		if (End(70)) StandView(mo, 350, 500, AX, 230, 14, "AFTER the wreck from the north-east");
		if (End(70)) StandView(mo, 430, 200, AX, 136, 6, "AFTER the wreck from the machine's mouth's side");
		if (End(70)) StandView(mo, 256, 300, AX, 90, 40, "AFTER the wreck, near, down on it");
		if (End(70)) { StandPose(mo, 262, 290, AX, 90); WalkTo(640 + 262 + AX, 1408 + 480); }
		if (End(70)) { Check("tfWalkedOverTheWreck", mo.pos.y > 1408 + 440, Where(mo)); walking = false; Keys(); }
		if (At()) Done();
	}

	// === MODE=5: the tour's views of the machine hall, after the others (view numbers go on from theirs) ========
	// (x, y, angle, pitch, state: 0 THEN, 1 NOW untaken); at MKEYS the desk's keys are turned (the shutter goes up),
	// from MHANG on the clocked door hangs in 170 (its other leaf AFTER in 210) and the machine runs. (Until 2026-12-03
	// two views of the red skull's door in the machine's second mouth NOW, shut and open: the mouth went)
	static const double MVIEWS[] = {
		6820, 1792, 5, 0, 0,              // the hall THEN from its doorway: quiet, nobody
		7296, 1460, 90, -4, 0,            // the frame THEN from the desk: the shutter down over its mouth
		7296, 1660, 90, 0, 0,             // ... the shutter close to
		6474, 1792, 0, 0, 0,              // the hall's doors THEN from the passage: standing open, MACHINE HALL
		7296, 1640, 270, 30, 0,           // the desk's panel THEN: both switches empty, the lamp dark (since 2026-12-02)
		7296, 1640, 270, 30, 0,           // ... both keys turned, the lamp lit (MKEYS)
		7296, 1460, 90, -4, 0,            // the frame THEN, the shutter up: empty
		352, 1840, 270, 0, 1,             // the stub of the passage NOW, south: the neck's red skull's door open (since 2026-12-05
		                                  // shut NOW, its lock to Entryway: opened at NECK_OPEN, as by USE with the red skull)
		352, 1560, 90, 0, 1,              // Entryway's green corridor, north: through the neck the yellow door (the classic package)
		700, 1460, 35, 0, 1,              // the hall NOW from inside: Doom's, the machine dead, nobody
		1152, 2140, 270, 0, 1,            // the machine's north face NOW: whole (no second mouth since 2026-12-03)
		7296, 1460, 90, -4, 0,            // the frame THEN with the clocked door hung: the machine running (MHANG)
		7296, 1650, 90, 0, 0,             // through the door from THEN: the hall AFTER
		1152, 1460, 90, -4, 1,            // the machine NOW, the door hung THEN: no frame, its south face whole
		// MAP21's surroundings (2026-12-01, tools/post21.py): THEN the security post, the corridor's first stretch,
		// the brass shutter in the north wall; NOW the post ruined, open from the hall
		7644, 1792, 0, 0, 0,              // the security post THEN from the hall, through its east doorway
		8054, 1928, 215, 6, 0,            // the post inside THEN: the porter's desk, the pass office, the turnstile
		8192, 1640, 90, 0, 0,             // the corridor's first stretch THEN, north: the night grille, the stub beyond
		8192, 1990, 270, 0, 0,            // ... south: the shut door where MAP21 has 104, the sealed goods door, NO DOORS
		1730, 1940, 315, 4, 1,            // the post NOW, ruined, sealed: nothing in it, the desk's wreck, stone in the east wall
		7296, 1950, 90, -8, 0,            // the hall THEN, its north wall: the brass shutter, shut
		7284, 1608, 30, -6, 0,            // the run card THEN on the east tower, from the dais (2026-12-20)
		7664, 2144, 0, 0, 0               // the east wall's north end THEN: CALIBRATION over the shut doorway (2026-12-20)
	};
	const MKEYS = 5; const MHANG = 11; const NECK_OPEN = 6;     // (NECK_OPEN: a view before the neck's two)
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
		if (j == NECK_OPEN) OpenNeckDoorByItsLock(mo);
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
