// MAP27 "Vacant Possession" (tools/map_vacant.py, built by tools/classic.py into build/ajar-classic.pk3; its model
// tools/puzzle27.py; its tests map27test.zs). Refueling Base (Doom II's MAP10) twice, AFTER (Doom's time, then.zs's THEN)
// and the eve ten years earlier (then.zs's BEFORE); the doors and their rules are the hinge lab's (hinge.zs: AjarHinge
// tells this map by its name, AjarHinge.Vacant()). What is the level's own is here:
//   * The Chasm (MAP24's cavern; piece 3 AFTER, piece 4 on the eve): id's lines raise its lava pits (63 by 32 a USE, or
//     to the next floor up; 25 and 54 to the ledges); each pit has a pad of id's kind in it (tools/map_vacant.py
//     PIT_PADS) and a ring round the pad. A pit that rises takes its ring and pad with it (flush with its floor, never
//     lower than the pad was; the ring wears the pit's flat and special); once its floor is within a step of the ledges
//     (-24) the pad no longer teleports: the way is on foot, the pad wears the pit's flat, laid as the pit's (its own
//     panning, which lays id's teleporter flat whole on it, goes). The same at both times.
//   * The Chasm at war at both hours, one place (PLAN.md, "MAP27: The Chasm at war at both hours, one place (built
//     2026-12-06)"). The Chasm is sewn in twice (AFTER's copy and the eve's, the same: id's tenants, items, nukage,
//     lava, secret and lines; tools/map_vacant.py chasm), and the two are kept in step here as one place (OnePlace):
//     - the live copy is the one at the player's time (he is in it, or in the house at that time, where its door
//       leads); the other is held: its tenants dormant (Deactivate; woken again, Activate, when it is live, those this
//       handler put to sleep and no others), each standing where its twin stands, as its twin faces, with its twin's
//       health; at the switch the copy coming live takes the other's tenants' state (awake, after whom);
//     - a tenant killed in either copy is killed in the other where it stands (its kill counted once: the eve's tenants
//       do not count, ClearCounters at load; killed by the player, the twin's death is his too);
//     - an item taken in either is gone from the other (the eve's do not count; one that counts AFTER taken on the
//       eve counts for him);
//     - the sectors id's lines raise (the pits, 62) stand at the higher of the two copies' floors, with its flat and
//       its damage; a line of id's spent in one is spent in the other;
//     - id's secret (sector 62) counts once: the eve's is no secret at load, and standing in it on the eve finds AFTER's.
//     Its tenants do not leave it: its door's far side and the far doorway's frame block monsters (map_vacant.py), and
//     AjarSense does not lead one in it through any door (KeepsIn, enemies.zs). Doom's doors' sight and shots cross as
//     before. then.zs's company (a monster of the eve as an old corpse AFTER) is not for The Chasm's (NoCompany).
//     holdAll (the tests, map27test.zs: id's monsters held still in every mode but the war's): nothing put to sleep or
//     woken here.
// (Monster Condo's two guarded switches, 727 and 804, went with that house, 2026-12-05.)
// Music: AFTER by place (classic.zs): the house D_ROMER2 (hinge.zs SetThenMusic, and its pieces' own: map_vacant.MUSIC),
// The Chasm D_THEDA3 (MAP24's own), with the usual wait; the eve AJM_EMY3 everywhere (then.zs BEFORE_MUSIC).
// The Chasm's own music at both hours (PLAN.md, "MAP27: The Chasm's own music at both hours", 2026-12-06), unless the
// cvar ajar_chasm_music is 0 (then all is as above): in The Chasm MAP24's own (its sectors' user_music) at both times,
// and the step in or out is an event for AjarClassic.WorldTick (made at once, as a door to another time), both ways
// (classic.zs: ChasmMusic, InChasm). The music lever (then.zs musicOff) turns this off with the rest of the music by
// time. The Chasm's piece is told by place: the boxes round its sectors (user_piece 3 AFTER, 4 the eve;
// map_vacant.AFTER_C, EVE_C) and CHASM_EDGE more (Ajar's recesses at its two doorways have no user_piece); the house
// ends at y 2304, the cavern begins at 2600.

class Map27 : EventHandler
{
	const SHIFT = 5120;                 // AFTER is MAP10 + (SHIFT, 0) (map_vacant.SHIFT); the eve + 2 SHIFT
	static const int PIT_TAG[] = { 30014, 30030, 30031 };    // pits 63, 25, 54 AFTER (tags 14, 30, 31); on the eve + 10000
	const PAD_RING = 30600;             // + k: the pits' pads' rings AFTER (map_vacant.PAD_RING), the pads 30610 + k
	const PAD_SEC = 30610;
	const EVE_TAGS = 10000;             // the eve's copy's tags: AFTER's + this (piece 4's 40000 +, piece 3's 30000 +)
	const PAD_OFF = -24;                // a pit up to here: its pad is done
	bool padOff[6];                     // (k: AFTER's pits, 3 + k the eve's)
	int padsOff;                        // (the tests)

	static Map27 Get() { return Map27(EventHandler.Find("Map27")); }

	// --- The Chasm's own music (above) ---------------------------------------------------------------------------
	const CHASM_AFTER = 3;              // user_piece of The Chasm's sectors AFTER (map_vacant.AFTER_C), on the eve 4
	const CHASM_EDGE = 64;
	double boxX0[2], boxY0[2], boxX1[2], boxY1[2];
	string chasmTrack;

	clearscope static bool MusicOn() { return CVar.GetCVar("ajar_chasm_music").GetInt() != 0; }
	bool InChasm(Vector2 p)
	{
		for (int k = 0; k < 2; k++)
			if (boxX1[k] > boxX0[k] && p.x > boxX0[k] - CHASM_EDGE && p.x < boxX1[k] + CHASM_EDGE && p.y > boxY0[k] - CHASM_EDGE && p.y < boxY1[k] + CHASM_EDGE)
				return true;
		return false;
	}
	// the music The Chasm plays over AjarClassic's ("": none, play as before): MAP24's own, in The Chasm, the cvar on
	string ChasmMusic(Vector2 p) { return MusicOn() && InChasm(p) ? chasmTrack : ""; }

	override void WorldLoaded(WorldEvent e)
	{
		for (int k = 0; k < 2; k++) { boxX0[k] = boxY0[k] = 1e9; boxX1[k] = boxY1[k] = -1e9; }
		for (int i = 0; i < level.sectors.Size(); i++)
		{
			Sector s = level.sectors[i];
			int k = s.GetUDMFInt('user_piece') - CHASM_AFTER;
			if (k < 0 || k > 1) continue;
			if (chasmTrack == "") chasmTrack = s.GetUDMFString('user_music');
			for (int j = 0; j < s.lines.Size(); j++)
			{
				Line l = s.lines[j];
				boxX0[k] = min(boxX0[k], min(l.v1.p.x, l.v2.p.x)); boxX1[k] = max(boxX1[k], max(l.v1.p.x, l.v2.p.x));
				boxY0[k] = min(boxY0[k], min(l.v1.p.y, l.v2.p.y)); boxY1[k] = max(boxY1[k], max(l.v1.p.y, l.v2.p.y));
			}
		}
		if (chasmTrack == "") chasmTrack = "D_THEDA3";
		if (!e.IsSaveGame) Twins();
	}

	Sector Tagged(int tag) { let it = level.CreateSectorTagIterator(tag); int i = it.Next(); if (i < 0) return null; return level.sectors[i]; }
	static void FloorTo(Sector s, double z) { s.MoveFloor(4096, s.floorplane.PointToDist(s.centerspot, z), -1, 1, false, true); }
	override void WorldTick()
	{
		OnePlace();
		for (int k = 0; k < 6; k++)
		{
			int dt = k < 3 ? 0 : EVE_TAGS, j = k % 3;
			Sector pit = Tagged(PIT_TAG[j] + dt), ring = Tagged(PAD_RING + j + dt), pad = Tagged(PAD_SEC + j + dt);
			if (!pit || !ring || !pad) continue;
			double z = pit.floorplane.ZAtPoint(pit.centerspot);
			if (ring.floorplane.ZAtPoint(ring.centerspot) < z - 0.01) FloorTo(ring, z);
			if (pad.floorplane.ZAtPoint(pad.centerspot) < z - 0.01) FloorTo(pad, z);
			if (ring.GetTexture(Sector.floor) != pit.GetTexture(Sector.floor)) ring.SetTexture(Sector.floor, pit.GetTexture(Sector.floor));
			ring.special = pit.special;      // (Plat_RaiseAndStayTx0 changes the pit's flat and takes off its damage)
			if (!padOff[k] && z >= PAD_OFF)
			{
				padOff[k] = true;
				padsOff++;
				for (int i = 0; i < pad.lines.Size(); i++) if (pad.lines[i].special == 70) pad.lines[i].special = 0;
				pad.SetTexture(Sector.floor, pit.GetTexture(Sector.floor));
				// (the pad's own panning lays id's teleporter flat whole on it, tools/classic.py Piece.pad; the pit's flat
				// lies as the pit's)
				pad.SetXOffset(Sector.floor, pit.GetXOffset(Sector.floor));
				pad.SetYOffset(Sector.floor, pit.GetYOffset(Sector.floor, false));
			}
		}
	}

	// --- The Chasm at war at both hours, one place (the head of this file) -------------------------------------------
	const AFTER_T = AjarThen.T_THEN;    // MAP27's AFTER (AjarHinge.AFTER)
	const EVE_T = AjarThen.T_BEFORE;    // ... the eve (AjarHinge.EVE)
	bool holdAll;                       // (the tests: id's monsters held still by them; nothing put to sleep or woken here)
	int live;                           // the live copy: 0 AFTER's, 1 the eve's
	bool liveKnown;                     // (not before the first tic)
	Array<Actor> monA, monE;            // the tenants, by pair: AFTER's, the eve's twin (the same kind at the same place)
	Array<int> slept;                   // per pair: 1 AFTER's put to sleep here, 2 the eve's, 0 neither
	Array<Actor> itemA, itemE;          // the items, by pair
	Array<Sector> secA, secE;           // the sectors id's lines raise (the pits, 62), by pair
	Array<Line> lineA, lineE;           // id's lines that raise them, by pair
	Array<Sector> secretA, secretE;     // id's secret, by pair (the eve's no secret from the load)
	int switches, twinKills, twinTakes, twinRaises, twinSpent, twinSecrets;     // (the tests) what was kept in step
	clearscope static bool Vacant() { return level.mapname ~== "MAP27"; }
	clearscope static int Copy(Sector s) { int k = s ? s.GetUDMFInt('user_piece') : 0; return k == CHASM_AFTER ? 0 : k == CHASM_AFTER + 1 ? 1 : -1; }
	// a tenant (or an item) of The Chasm: which copy it is in, -1 none
	clearscope static int CopyOf(Actor a) { return a && a.CurSector ? Copy(a.CurSector) : -1; }
	static Vector2 Twin(Vector2 p, int k) { return p + (k ? -SHIFT : SHIFT, 0); }        // (from copy k to the other)

	// then.zs's company does not take The Chasm's tenants (a place, not a time: no old corpse AFTER of one on the eve)
	static bool NoCompany(Actor a)
	{
		if (!Vacant() || !a) return false;
		let me = Get();
		return CopyOf(a) >= 0 || (me && me.InChasm(a.pos.xy));
	}
	// AjarSense (enemies.zs) leads no monster in The Chasm through a door: its tenants stay in it
	static bool KeepsIn(Actor a) { return NoCompany(a); }
	bool IsTenant(Actor a) { return a && (monA.Find(a) < monA.Size() || monE.Find(a) < monE.Size()); }

	// at load: the pairs; the eve's tenants and items count for nothing (AFTER's count once for both), its secret is none
	void Twins()
	{
		Array<Actor> a, b;
		let ti = ThinkerIterator.Create("Actor");
		Actor t;
		while (t = Actor(ti.Next()))
		{
			int k = CopyOf(t);
			if (k < 0) continue;
			bool mon = t.bIsMonster && t.health > 0;
			bool item = t is "Inventory" && !Inventory(t).owner;
			if (!mon && !item) continue;
			if (k == 0) a.Push(t); else b.Push(t);
		}
		for (int i = 0; i < a.Size(); i++)
		{
			Actor x = a[i];
			Vector2 p = Twin(x.pos.xy, 0);
			for (int j = 0; j < b.Size(); j++)
			{
				Actor y = b[j];
				if (!y || y.GetClass() != x.GetClass() || (y.pos.xy - p).Length() > 1) continue;
				b[j] = null;
				y.ClearCounters();
				if (x.bIsMonster) { monA.Push(x); monE.Push(y); slept.Push(0); }
				else { itemA.Push(x); itemE.Push(y); }
				break;
			}
		}
		for (int i = 0; i < level.sectors.Size(); i++)
		{
			Sector s = level.sectors[i];
			if (Copy(s) != 1) continue;
			Sector o = level.PointInSector(Twin(s.centerspot, 1));
			if (!o || Copy(o) != 0) continue;
			if (s.isSecret() && o.isSecret()) { s.ClearSecret(); level.total_secrets--; secretA.Push(o); secretE.Push(s); }
		}
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (Copy(l.frontsector) != 1 || (l.special != 228 && l.special != 230)) continue;      // (id's raisers: Plat_RaiseAndStayTx0, Floor_RaiseToNearest... as translated)
			Line o = null;
			Vector2 m = Twin((l.v1.p + l.v2.p) / 2, 1);
			for (int j = 0; j < level.lines.Size() && !o; j++) { Line c = level.lines[j]; if (c.special == l.special && ((c.v1.p + c.v2.p) / 2 - m).Length() < 1) o = c; }
			if (!o) continue;
			lineA.Push(o); lineE.Push(l);
			let it = level.CreateSectorTagIterator(l.args[0]);
			int si;
			while ((si = it.Next()) >= 0)
			{
				Sector s = level.sectors[si];
				if (secE.Find(s) < secE.Size()) continue;
				// its twin: AFTER's sector of the same tag less EVE_TAGS whose centre is its centre less SHIFT (not the
				// sector at that point: a pit's centre may lie in its ring or a ledge)
				let ia = level.CreateSectorTagIterator(l.args[0] - EVE_TAGS);
				int sa;
				while ((sa = ia.Next()) >= 0)
				{
					Sector so = level.sectors[sa];
					if (Copy(so) == 0 && (so.centerspot - Twin(s.centerspot, 1)).Length() < 1) { secE.Push(s); secA.Push(so); break; }
				}
			}
		}
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info The Chasm, one place: %d tenants and %d items paired, %d sectors id's lines raise, %d of their lines, %d secret", monA.Size(), itemA.Size(), secA.Size(), lineA.Size(), secretA.Size());
	}

	static bool Gone(Actor x) { return !x || (x is "Inventory" && Inventory(x).owner); }
	static bool Dead(Actor x) { return !x || x.health <= 0; }
	void Sleep(Actor x, int i, int bit)
	{
		if (holdAll || Dead(x)) return;
		if (!x.bDormant) { x.Deactivate(null); x.bDormant = true; slept[i] |= bit; }
		if ((slept[i] & bit) && x.tics != -1) x.tics = -1;          // (AjarSense may set a state on a dormant monster)
		x.vel = (0, 0, 0);
	}
	void Wake(Actor x, Actor was, int i, int bit)
	{
		if (holdAll || Dead(x)) return;
		if (slept[i] & bit) { x.bDormant = false; x.Activate(null); x.tics = 1; slept[i] &= ~bit; }
		if (!was || was.bDormant) return;
		// it takes its twin's state: awake, after whom (a tenant after a tenant: after that one's twin here)
		Actor tg = was.target;
		if (tg)
		{
			int j = monA.Find(tg), k = monE.Find(tg);
			if (j < monA.Size()) tg = monE[j]; else if (k < monE.Size()) tg = monA[k];
		}
		x.target = tg;
		if (tg && x.SeeState && x.InStateSequence(x.CurState, x.SpawnState)) x.SetState(x.SeeState);
	}
	// kill x where it stands (its twin died): by the player, if he killed the twin
	void KillTwin(Actor x, Actor by)
	{
		if (Dead(x)) return;
		x.bDormant = false;
		x.DamageMobj(null, by && by.player ? by : null, x.health, 'None', DMG_FORCED | DMG_THRUSTLESS | DMG_NO_ARMOR);
		twinKills++;
	}
	override void WorldThingDied(WorldEvent e)
	{
		if (!Vacant() || !e.Thing) return;
		Actor by = e.Inflictor;                              // (the killer, or its missile: then whose it is)
		if (by && !by.player && by.target && by.target.player) by = by.target;
		int i = monA.Find(e.Thing), j = monE.Find(e.Thing);
		if (i < monA.Size()) { Actor y = monE[i]; if (!Dead(y)) { y.SetOrigin((Twin(e.Thing.pos.xy, 0), e.Thing.pos.z), false); KillTwin(y, by); } }
		else if (j < monE.Size()) { Actor y = monA[j]; if (!Dead(y)) { y.SetOrigin((Twin(e.Thing.pos.xy, 1), e.Thing.pos.z), false); KillTwin(y, by); } }
	}

	void OnePlace()
	{
		if (!Vacant() || !monA.Size() && !itemA.Size() && !secA.Size()) return;
		let th = AjarThen.Find();
		let mo = players[consoleplayer].mo;
		if (!th || !mo) return;
		int now = th.TimeOf(mo.pos.xy) == EVE_T ? 1 : 0;
		if (!liveKnown || now != live)
		{
			// the copy coming live takes the other's tenants' state
			for (int i = 0; i < monA.Size(); i++)
			{
				Actor x = now ? monE[i] : monA[i], was = now ? monA[i] : monE[i];
				if (!liveKnown) was = null;
				Wake(x, was, i, now ? 2 : 1);
			}
			if (liveKnown) switches++;
			live = now;
			liveKnown = true;
		}
		for (int i = 0; i < monA.Size(); i++)
		{
			Actor x = live ? monE[i] : monA[i], y = live ? monA[i] : monE[i];
			if (Dead(x) || Dead(y))                         // (a death is kept in step at once: WorldThingDied)
			{
				if (x && y && Dead(x) && Dead(y) && (y.pos - (Twin(x.pos.xy, live), x.pos.z)).Length() > 0.01) y.SetOrigin((Twin(x.pos.xy, live), x.pos.z), false);   // (the corpse where it slid)
				continue;
			}
			Vector3 p = (Twin(x.pos.xy, live), x.pos.z);
			if ((y.pos - p).Length() > 0.01) y.SetOrigin(p, false);
			y.angle = x.angle;
			if (y.health != x.health) y.health = x.health;
			Sleep(y, i, live ? 1 : 2);
		}
		for (int i = 0; i < itemA.Size(); i++)
		{
			bool ga = Gone(itemA[i]), ge = Gone(itemE[i]);
			if (ga == ge) continue;
			Actor left = ga ? itemE[i] : itemA[i];
			if (ge && itemA[i] && itemA[i].bCountItem)
			{
				// taken on the eve: AFTER's counted for him
				level.found_items++;
				if (mo.player) mo.player.itemcount++;
				itemA[i].ClearCounters();
			}
			if (left) left.Destroy();
			if (ga) itemE[i] = null; else itemA[i] = null;
			twinTakes++;
		}
		for (int i = 0; i < secA.Size(); i++)
		{
			Sector a = secA[i], b = secE[i];
			double za = a.floorplane.ZAtPoint(a.centerspot), zb = b.floorplane.ZAtPoint(b.centerspot);
			if (abs(za - zb) < 0.01) continue;
			Sector hi = za > zb ? a : b, lo = za > zb ? b : a;
			FloorTo(lo, max(za, zb));
			if (lo.GetTexture(Sector.floor) != hi.GetTexture(Sector.floor)) lo.SetTexture(Sector.floor, hi.GetTexture(Sector.floor));
			lo.special = hi.special;
			lo.damageamount = hi.damageamount;
			lo.damagetype = hi.damagetype;
			lo.damageinterval = hi.damageinterval;
			lo.leakydamage = hi.leakydamage;
			twinRaises++;
		}
		for (int i = 0; i < lineA.Size(); i++)
		{
			Line a = lineA[i], b = lineE[i];
			if ((a.special == 0) != (b.special == 0)) { if (a.special) a.special = 0; else b.special = 0; twinSpent++; }
		}
		for (int i = 0; i < secretA.Size(); i++)
		{
			Sector a = secretA[i], b = secretE[i];
			if (a.isSecret() && mo.CurSector == b && mo.pos.z <= mo.floorz + 1)
			{
				a.ClearSecret();
				level.GiveSecret(mo);
				twinSecrets++;
			}
		}
	}
}
