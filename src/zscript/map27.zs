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
//   * The Chasm at war at both hours, on our clock (PLAN.md, "MAP27: The Chasm at war at both hours, one place (built
//     2026-12-06)", and Vadim's decision of 2026-12-08 after his play: The Chasm shares our clock). The Chasm is sewn
//     in twice (AFTER's copy and the eve's, the same: id's tenants, items, nukage, lava, secret and lines;
//     tools/map_vacant.py chasm). The eve's copy is The Chasm ten years before AFTER's, as the house is: what is done
//     in it on the eve is so AFTER, and nothing done AFTER reaches back to the eve (Forward, each tic):
//     - each copy's tenants live by themselves as id's ambush monsters at both hours, whichever hour the player is in:
//       nothing is put to sleep, woken, moved, turned, healed or given a target here;
//     - a tenant that dies on the eve (any death) is not alive AFTER: its twin AFTER (alive, or a fresh corpse) is
//       taken away unseen and unheard, and in its place lies ONE old corpse of then.zs's kind (AjarThenCorpse, made
//       by then.zs's OldCorpse) at the twin of the spot where the eve's corpse comes to rest (followed each tic: a
//       cacodemon falls, perhaps into a pit). One that leaves no corpse (a lost soul) leaves none AFTER. Its kill
//       counts once: the eve's tenants do not count (ClearCounters at load); a twin alive AFTER is counted for the
//       player at the eve's death, one already dead AFTER is not counted again;
//     - a tenant that dies AFTER changes nothing on the eve (it is alive there, ten years earlier);
//     - an item taken on the eve is gone AFTER (one that counts AFTER counted for him); one taken AFTER stays on the
//       eve (it lay there ten years before: a player can take both, which is accepted);
//     - a sector id's lines raise (the pits, 62) stands AFTER at the higher of its own floor and the eve's twin's
//       (with the higher one's flat, special and damage); the eve's is never raised by AFTER's. A line of id's spent
//       on the eve is spent AFTER; one spent AFTER leaves the eve's as it is;
//     - id's secret (sector 62) counts once: the eve's is no secret at load, and standing in it on the eve finds AFTER's.
//     Its tenants do not leave it: its door's far side and the far doorway's frame block monsters (map_vacant.py), and
//     AjarSense does not lead one in it through any door (KeepsIn, enemies.zs). Doom's doors' sight and shots cross as
//     before. then.zs's company does not take The Chasm's living tenants (NoCompany): a tenant alive on the eve is
//     alive AFTER as its own twin, not an old corpse; the only old corpses there are those made here at an eve death.
//     holdAll (the tests, map27test.zs: id's monsters held still in every mode but the war's): the tests hold them
//     themselves; nothing here puts any to sleep.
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
		Forward();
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

	// --- The Chasm at war at both hours, on our clock (the head of this file) -----------------------------------------
	const AFTER_T = AjarThen.T_THEN;    // MAP27's AFTER (AjarHinge.AFTER)
	const EVE_T = AjarThen.T_BEFORE;    // ... the eve (AjarHinge.EVE)
	bool holdAll;                       // (the tests: id's monsters held still by them; nothing here puts any to sleep)
	Array<Actor> monA, monE;            // the tenants, by pair: AFTER's, the eve's twin (the same kind at the same place)
	Array<AjarThenCorpse> oldA;         // per pair: the old corpse AFTER of the eve's tenant, once it died (null before)
	Array<Actor> itemA, itemE;          // the items, by pair
	Array<Sector> secA, secE;           // the sectors id's lines raise (the pits, 62), by pair
	Array<Line> lineA, lineE;           // id's lines that raise them, by pair
	Array<Sector> secretA, secretE;     // id's secret, by pair (the eve's no secret from the load)
	int twinKills, twinTakes, twinRaises, twinSpent, twinSecrets;     // (the tests) what the eve carried forward
	clearscope static bool Vacant() { return level.mapname ~== "MAP27"; }
	clearscope static int Copy(Sector s) { int k = s ? s.GetUDMFInt('user_piece') : 0; return k == CHASM_AFTER ? 0 : k == CHASM_AFTER + 1 ? 1 : -1; }
	// a tenant (or an item) of The Chasm: which copy it is in, -1 none
	clearscope static int CopyOf(Actor a) { return a && a.CurSector ? Copy(a.CurSector) : -1; }
	static Vector2 Twin(Vector2 p, int k) { return p + (k ? -SHIFT : SHIFT, 0); }        // (from copy k to the other)

	// then.zs's company does not take The Chasm's living tenants: a tenant alive on the eve is alive AFTER as its own
	// twin, not an old corpse (an eve death makes its old corpse here, WorldThingDied)
	static bool NoCompany(Actor a)
	{
		if (!Vacant() || !a) return false;
		let me = Get();
		return CopyOf(a) >= 0 || (me && (me.InChasm(a.pos.xy) || me.IsTenant(a)));      // (a twin moved into the gatehouse AFTER: hinge.zs AfterCompany)
	}
	// AjarSense (enemies.zs) leads no monster in The Chasm through a door: its tenants stay in it; but the gate's company
	// AFTER (The Chasm's twins the gate has moved across: hinge.zs AfterCompany) comes through the gate
	static bool KeepsIn(Actor a)
	{
		if (!NoCompany(a)) return false;
		let hg = AjarHinge(EventHandler.Find("AjarHinge"));
		return !(hg && hg.afterOwn.Find(a) < hg.afterOwn.Size());
	}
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
				if (x.bIsMonster) { monA.Push(x); monE.Push(y); oldA.Push(null); }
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
		{
			string keys = "";
			for (int i = 0; i < itemA.Size(); i++) if (itemA[i] is "Key") keys = keys .. itemA[i].GetClassName() .. " ";
			Console.Printf("AJARTEST info The Chasm, on our clock: %d tenants and %d items paired (keys among them: %s), %d sectors id's lines raise, %d of their lines, %d secret", monA.Size(), itemA.Size(), keys == "" ? "none" : keys, secA.Size(), lineA.Size(), secretA.Size());
		}
	}

	static bool Gone(Actor x) { return !x || (x is "Inventory" && Inventory(x).owner); }
	static bool Dead(Actor x) { return !x || x.health <= 0; }

	// A tenant that dies on the eve is not alive AFTER: its twin AFTER, alive or a fresh corpse, is taken away (no
	// death of it AFTER, seen or heard), counted for the player if it was alive (once), and its old corpse lies AFTER
	// (then.zs's, made as for a monster that died at an earlier time; none for a monster that leaves no corpse). A
	// tenant that dies AFTER changes nothing on the eve.
	override void WorldThingDied(WorldEvent e)
	{
		if (!Vacant() || !e.Thing) return;
		int j = monE.Find(e.Thing);
		if (j >= monE.Size()) return;
		Actor y = monA[j];
		if (y)
		{
			if (y.health > 0 && y.bCountKill)
			{
				level.killed_monsters++;
				let mo = players[consoleplayer].mo;
				if (mo && mo.player) mo.player.killcount++;
				y.bCountKill = false;
			}
			y.Destroy();
			monA[j] = null;
		}
		twinKills++;
		let th = AjarThenHandler.Get();
		if (!oldA[j] && th && th.when) oldA[j] = th.OldCorpse(e.Thing, null, AFTER_T);
	}

	// each tic: what was done on the eve is so AFTER, never the other way
	void Forward()
	{
		if (!Vacant() || !monA.Size() && !itemA.Size() && !secA.Size()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		// an old corpse AFTER lies at the twin of the spot where the eve's corpse is (it falls, it slides, it rides a pit),
		// on the floor the eve's lies on (its floorz: a corpse half over a pit lies on the ledge), or AFTER's floor there
		// where that is higher (a pit raised AFTER and not on the eve)
		for (int i = 0; i < oldA.Size(); i++)
		{
			let c = oldA[i];
			Actor e = monE[i];
			if (!c || !e) continue;
			Vector2 p = Twin(e.pos.xy, 1);
			Sector s = level.PointInSector(p);
			double z = max(e.floorz, s.floorplane.ZAtPoint(p));
			if ((c.pos.xy - p).Length() > 0.01 || abs(c.pos.z - z) > 0.01) c.SetOrigin((p, z), false);
		}
		// an item taken on the eve: gone AFTER (one that counts AFTER counted for him); one taken AFTER stays on the eve
		for (int i = 0; i < itemA.Size(); i++)
		{
			if ((!itemA[i] && !itemE[i]) || !Gone(itemE[i])) continue;      // (both null: done with; the eve's still lies there)
			Actor x = itemA[i];
			if (!Gone(x))
			{
				if (x.bCountItem)
				{
					level.found_items++;
					if (mo.player) mo.player.itemcount++;
					x.ClearCounters();
				}
				x.Destroy();
				twinTakes++;
			}
			itemA[i] = null;
			itemE[i] = null;
		}
		// the sectors id's lines raise: AFTER's at the higher of its own floor and the eve's (its flat, special and damage)
		for (int i = 0; i < secA.Size(); i++)
		{
			Sector a = secA[i], b = secE[i];
			double za = a.floorplane.ZAtPoint(a.centerspot), zb = b.floorplane.ZAtPoint(b.centerspot);
			if (zb <= za + 0.01) continue;
			FloorTo(a, zb);
			if (a.GetTexture(Sector.floor) != b.GetTexture(Sector.floor)) a.SetTexture(Sector.floor, b.GetTexture(Sector.floor));
			a.special = b.special;
			a.damageamount = b.damageamount;
			a.damagetype = b.damagetype;
			a.damageinterval = b.damageinterval;
			a.leakydamage = b.leakydamage;
			twinRaises++;
		}
		// a line spent on the eve is spent AFTER
		for (int i = 0; i < lineA.Size(); i++)
			if (lineE[i].special == 0 && lineA[i].special != 0) { lineA[i].special = 0; twinSpent++; }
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
