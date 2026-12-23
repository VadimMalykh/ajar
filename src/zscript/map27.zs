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
		if (!e.IsSaveGame) { Twins(); Still(); }
		HoldSecrets();
	}

	Sector Tagged(int tag) { let it = level.CreateSectorTagIterator(tag); int i = it.Next(); if (i < 0) return null; return level.sectors[i]; }
	static void FloorTo(Sector s, double z) { s.MoveFloor(4096, s.floorplane.PointToDist(s.centerspot, z), -1, 1, false, true); }
	override void WorldTick()
	{
		Forward();
		DoomTick();
		BreakTick();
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
		if (IsAway(a)) return true;
		if (!NoCompany(a)) return false;
		let hg = AjarHinge(EventHandler.Find("AjarHinge"));
		return !(hg && (hg.afterOwn.Find(a) < hg.afterOwn.Size() || hg.eveOwn.Find(a) < hg.eveOwn.Size()));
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

// --- Doom's part follows its door (PLAN.md of that name, 2026-12-21; the rough version) ---------------------------------
// AFTER Doom holds one closed part of the house: the museum's way (hall 58 and what opens off it), the study and the lift
// corridor, shut by door 166 (the sectors marked user_doom27 1, the door 3: map_vacant.doom_area), at both times the
// Institute's fire door, which no monster opens or passes (map_vacant.fire_door). He starts in it. On the eve a small
// company that came through the leaf hanging there lives in it too (map_vacant.eve_company, tid EVE_COMPANY).
// The rest of the house AFTER (marked 2; 4 id's blue door 148; 5 the hinge doorways' door sectors, hinge.zs's) is STILL
// from the load: the eve's rooms ten years left. Still() takes each line's and sector's look from its twin on the eve
// (walls with their offsets and scales, flats, light, a little darker and paler), opens id's doors as the eve's arches
// stand, takes id's specials and damage off (HoldSecrets: and holds id's secrets back), boards up the blue door, and puts
// away everything of id's that stands there (PutAway: no state, out of the blockmap, dormant: monsters, items, cards,
// lamps, corpses). What was id's is kept
// in the arrays below. DoomTick: the first time a leaf of the gate hangs on the eve in any frame but S, Doom is out for
// good (doomOut; DoomBreaksOut): id's house as it was, door 166 burst AFTER, and on the eve a little later by a hell
// knight from inside (BreakBegins, BreakTick), The Chasm's dwellers behind the leaves AFTER (hinge.zs AfterCompany), a
// company of four on the eve walking out of that leaf (hinge.zs EveCompanyTick). Taken down again the leaf changes nothing. (With a leaf in his hand and none hung he cannot be
// AFTER: no wide door goes through the ten-year frame, hinge.zs Narrow. So "no Doom at all AFTER" is never seen.)
extend class Map27
{
	const S_A = 126;                    // the frame S AFTER, and on the eve (map_vacant.S_FRAME)
	const S_E = 146;
	const PART = 1; const REST = 2; const DOOR166 = 3; const BLUEDOOR = 4; const HINGED = 5;
	const STILL_DARKER = 40;
	const STILL_PALE = 96;              // (of 255: how much of the colour is gone)
	bool isStill, doomOut;
	int doomOutAt, outFrame, stillLines, stillSectors, brokenOpen;
	Actor outLeaf;
	Array<Line> stL;                    // the lines whose special, flags, sides are changed; id's own:
	Array<int> stSp, stFl;
	Array<int> stSideL, stSideK;        // per changed side: its line (in stL), which side; three parts each:
	Array<string> stTex;
	Array<double> stOX, stOY, stSX, stSY;
	Array<Sector> stS;                  // the sectors, id's own:
	Array<string> stFlat;               // (floor, ceiling)
	Array<double> stFlatV;              // (floor: x, y offset, x, y scale, angle; ceiling the same)
	Array<double> stCeil;
	Array<int> stLight, stWant, stDmg;
	Array<int> stSecret;                // (id's secret flags, held back while the house is still: HoldSecrets)
	Array<Actor> away;
	Array<bool> awayNB, awaySpecial, awayDormant, awayInvisible;
	Array<Sector> doorS;                // door 166: AFTER, on the eve

	clearscope static int MarkOf(Sector s) { return s ? s.GetUDMFInt('user_doom27') : 0; }
	clearscope static bool StillHouse()
	{
		if (!Vacant()) return false;
		let me = Map27(EventHandler.Find("Map27"));
		return me && me.isStill && !me.doomOut;
	}
	clearscope static bool IsAway(Actor a)
	{
		if (!a || !Vacant()) return false;
		let me = Map27(EventHandler.Find("Map27"));
		return me && me.isStill && !me.doomOut && me.away.Find(a) < me.away.Size();
	}
	static string LineKey(Line l, double dx) { return String.Format("%.0f,%.0f,%.0f,%.0f", l.v1.p.x + dx, l.v1.p.y, l.v2.p.x + dx, l.v2.p.y); }

	void Still()
	{
		if (!Vacant()) return;
		// the lines' twins on the eve, and through them the sectors'
		Map<string, int> eve;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.v1.p.x > 1.5 * SHIFT) eve.Insert(LineKey(l, -SHIFT), i);
		}
		Array<Sector> done;
		int lost = 0;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			int mf = MarkOf(l.frontsector), mb = MarkOf(l.backsector);
			if (mf < REST && mb < REST) continue;
			bool found;
			int j;
			[j, found] = eve.CheckValue(LineKey(l, 0));
			if (!found) { lost++; continue; }
			Line e = level.lines[j];
			if (mf == DOOR166 || mb == DOOR166)
			{
				// door 166: it holds Doom (none of its monsters through it, nor opening it) until it is burst
				Sector d = mf == DOOR166 ? l.frontsector : l.backsector, de = mf == DOOR166 ? e.frontsector : e.backsector;
				if (!doorS.Size()) { doorS.Push(d); doorS.Push(de); }
				l.flags |= Line.ML_BLOCKMONSTERS;
				l.flags &= ~Line.ML_MONSTERSCANACTIVATE;
			}
			for (int k = 0; k < 2; k++)
			{
				Sector s = k ? l.backsector : l.frontsector, t = k ? e.backsector : e.frontsector;
				if (s && t && MarkOf(s) >= REST && MarkOf(s) != DOOR166 && done.Find(s) == done.Size()) { done.Push(s); StillSector(s, t); }
			}
			if (mf == DOOR166 || mb == DOOR166) continue;
			string own = TexMan.GetName(l.sidedef[0].GetTexture(Side.mid));
			if (own ~== "AJ0TRIM") continue;             // (the fire door's jambs, rusted: as they are)
			int id = l.GetID(0);
			if (id > 0 && id < 10000 && id != AjarHinge.MOUTH_ID) continue;       // (the frames' and far sides' own lines: hinge.zs, ajar.zs; id's tags are 10000 and up)
			int at = stL.Size();
			stL.Push(l); stSp.Push(l.special); stFl.Push(l.flags);
			bool boards = mf == BLUEDOOR || mb == BLUEDOOR;
			if (l.special != 130 && l.special != 156) l.special = 0;
			int peg = Line.ML_DONTPEGTOP | Line.ML_DONTPEGBOTTOM;
			l.flags = (l.flags & ~peg) | (e.flags & peg);
			for (int k = 0; k < 2; k++)
			{
				Side a = l.sidedef[k], b = e.sidedef[k];
				if (!a || !b || MarkOf(k ? l.backsector : l.frontsector) < REST) continue;
				stSideL.Push(at); stSideK.Push(k);
				for (int p = 0; p < 3; p++)
				{
					TextureID x = a.GetTexture(p);
					stTex.Push(x.IsValid() && !x.IsNull() ? TexMan.GetName(x) : "");
					stOX.Push(a.GetTextureXOffset(p)); stOY.Push(a.GetTextureYOffset(p));
					stSX.Push(a.GetTextureXScale(p)); stSY.Push(a.GetTextureYScale(p));
					TextureID y = b.GetTexture(p);
					a.SetTexture(p, y);
					a.SetTextureXOffset(p, b.GetTextureXOffset(p)); a.SetTextureYOffset(p, b.GetTextureYOffset(p));
					a.SetTextureXScale(p, b.GetTextureXScale(p)); a.SetTextureYScale(p, b.GetTextureYScale(p));
				}
				if (id == AjarHinge.MOUTH_ID && !k) a.SetTexture(Side.top, TexMan.CheckForTexture(AjarHinge.BRICK27S, TexMan.Type_Any));      // (bricked up on the eve too, the mortar ten years older)
				if (boards && !(MarkOf(k ? l.backsector : l.frontsector) == BLUEDOOR) && l.backsector)
				{
					// (the blue door, shut: boarded up)
					TextureID bd = TexMan.CheckForTexture(AjarHinge.SEAL, TexMan.Type_Any);
					Sector o = k ? l.backsector : l.frontsector;
					Vector2 sz = TexMan.GetScaledSize(bd);
					double room = o.ceilingplane.ZAtPoint(o.centerspot) - o.floorplane.ZAtPoint(o.centerspot);
					a.SetTexture(Side.top, bd);
					a.SetTextureXOffset(Side.top, 0); a.SetTextureYOffset(Side.top, 0);
					a.SetTextureXScale(Side.top, sz.x / max(1.0, l.delta.Length()));
					a.SetTextureYScale(Side.top, room > 1 ? sz.y / room : 1);
					l.flags &= ~peg;
				}
			}
			stillLines++;
		}
		// what stands there
		let ti = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(ti.Next()))
		{
			int m = MarkOf(a.CurSector);
			if (m < REST || a.player || (a is "Inventory" && Inventory(a).owner)) continue;
			string cn = a.GetClassName();
			if (cn.Left(4) ~== "Ajar" || a is "TeleportDest" || a is "DynamicLight" || a is "PlayerPawn" || a is "SectorAction" || a is "MapSpot" || a.bNoSector) continue;
			PutAway(a);
		}
		isStill = true;
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info the still house AFTER: %d lines (%d without a twin), %d sectors, %d things put away", stillLines, lost, stS.Size(), away.Size());
	}
	void StillSector(Sector s, Sector t)
	{
		stS.Push(s);
		for (int p = 0; p < 2; p++)
		{
			stFlat.Push(TexMan.GetName(s.GetTexture(p)));
			stFlatV.Push(s.GetXOffset(p)); stFlatV.Push(s.GetYOffset(p, false)); stFlatV.Push(s.GetXScale(p)); stFlatV.Push(s.GetYScale(p)); stFlatV.Push(s.GetAngle(p, false));
			s.SetTexture(p, t.GetTexture(p));
			s.SetXOffset(p, t.GetXOffset(p)); s.SetYOffset(p, t.GetYOffset(p, false));
			s.SetXScale(p, t.GetXScale(p)); s.SetYScale(p, t.GetYScale(p));
			s.SetAngle(p, t.GetAngle(p, false));
		}
		stLight.Push(s.lightlevel);
		stWant.Push(max(min(t.lightlevel, 88), t.lightlevel - STILL_DARKER));
		stDmg.Push(s.damageamount);
		s.damageamount = 0;
		s.SetLightLevel(stWant[stWant.Size() - 1]);
		s.SetColor(Color(255, 236, 226), STILL_PALE);
		double z = s.ceilingplane.ZAtPoint(s.centerspot), w = t.ceilingplane.ZAtPoint(t.centerspot);
		stCeil.Push(z);
		if (MarkOf(s) == REST && abs(z - w) > 0.01) CeilTo(s, w);
	}
	// Doom's secrets come with Doom (2026-12-23, Vadim: "It counts as a secret where there's no doom yet. I guess it
	// shouldn't?"): while the house is still no sector in the Institute's look is a secret, so walking into it says and
	// counts nothing; DoomBreaksOut gives the flags back. WASSECRET is held with it, else the automap draws the sector as
	// a secret found. level.total_secrets stays: the tally counts Doom's secrets, and the way out always lets Doom out.
	// Once only (stSecret is in a saved game; a game saved before this has none, and gets it at its load).
	const SECRETS = Sector.SECF_SECRET | Sector.SECF_WASSECRET;
	void HoldSecrets()
	{
		if (!StillHouse() || stSecret.Size()) return;
		for (int i = 0; i < stS.Size(); i++)
		{
			stSecret.Push(stS[i].Flags & SECRETS);
			stS[i].Flags &= ~SECRETS;
		}
	}
	// (the tests) id's secret, held back now
	bool HeldSecret(Sector s)
	{
		int i = stS.Find(s);
		return StillHouse() && i < stSecret.Size() && (stSecret[i] & Sector.SECF_SECRET);
	}
	static void CeilTo(Sector s, double z)
	{
		double c = s.ceilingplane.ZAtPoint(s.centerspot);
		if (abs(c - z) < 0.01) return;
		if (s.ceilingdata) s.ceilingdata.Destroy();
		s.MoveCeiling(4096, s.ceilingplane.PointToDist(s.centerspot, z), -1, z > c ? 1 : -1, false);
	}
	void PutAway(Actor a)
	{
		away.Push(a); awayNB.Push(a.bNoBlockmap); awaySpecial.Push(a.bSpecial); awayDormant.Push(a.bDormant); awayInvisible.Push(a.bInvisible);
		if (!a.bNoBlockmap) a.A_ChangeLinkFlags(1);
		a.bSpecial = false;
		a.bInvisible = true;
		if (a.bIsMonster) { a.bDormant = true; a.target = null; }
		State nothing = a.FindState('Null');             // (no sprite, so none of its sprite's lights either)
		if (nothing) a.SetState(nothing, true);
		a.tics = -1;
	}
	void BringBack(int i)
	{
		Actor a = away[i];
		if (!a || a.bDestroyed) return;
		if (!awayNB[i]) a.A_ChangeLinkFlags(0);
		a.bSpecial = awaySpecial[i];
		a.bInvisible = awayInvisible[i];
		a.bDormant = awayDormant[i];
		a.SetState(a.SpawnState);
	}

	// The still house keeps its things: the eve's furniture and what hangs and stands in the rooms marked user_keep27
	// (map_vacant.KEEP_ROWS) stand AFTER at the same places, ten years dusty, until Doom is out (DoomBreaksOut takes them
	// away). Made a tic into the level, once the eve's have their pictures. The finds: Doom's own things as pictures, the
	// lamp out, the firesticks burnt out, no light of theirs.
	Array<AjarStillThing> kept;
	bool keptMade;
	void KeepThings()
	{
		keptMade = true;
		Array<Actor> eve;
		let ti = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(ti.Next()))
		{
			if (!a.CurSector.GetUDMFInt('user_keep27')) continue;
			if (a is "AjarStudy27") { if (AjarStudy27(a).thing) eve.Push(AjarStudy27(a).thing); }
			else if (a is "AjarEve27" || a is "AjarEve27Part" || a is "AjarStudy27Part") eve.Push(a);
		}
		for (int i = 0; i < eve.Size(); i++)
		{
			a = eve[i];
			Vector3 p = (a.pos.x - SHIFT, a.pos.y, a.pos.z);
			if (MarkOf(level.PointInSector(p.xy)) < REST || CardAt(p)) continue;
			bool block = a is "AjarEve27Solid";
			let t = AjarStillThing(Actor.Spawn(block ? "AjarStillSolid" : "AjarStillThing", p, NO_REPLACE));
			if (!t) continue;
			t.of = a;
			t.angle = a.angle;
			t.Scale = a.Scale;
			t.sprite = a.sprite;
			t.frame = a.frame;
			t.bInvisible = a.bInvisible;
			t.bWallSprite = a.bWallSprite;
			t.bFlatSprite = a.bFlatSprite;
			if (block) t.A_SetSize(a.radius, a.height);
			Name tr = 'AjarStillDust';
			if (block && a.args[0] >= 0 && a.CurSector.GetUDMFInt('user_keep27') == 2) tr = 'AjarStillPalm';
			if (a is "TechLamp") { tr = 'AjarStillOut'; t.frame = 0; }
			if (a is "GreenTorch" || a is "ShortBlueTorch") { tr = 'AjarStillOut'; t.sprite = Actor.GetSpriteIndex('AJSO'); t.frame = a is "GreenTorch" ? 0 : 1; }
			t.A_SetTranslation(tr);
			kept.Push(t);
		}
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the still house keeps %d of the eve's things", kept.Size());
	}
	// (the fire door's card hangs there already, its own old self: map_vacant.fire_cards)
	bool CardAt(Vector3 p)
	{
		let ti = ThinkerIterator.Create("AjarEve27");
		Actor a;
		while (a = Actor(ti.Next())) if ((a.pos - p).Length() < 1) return true;
		return false;
	}

	void DoomTick()
	{
		if (!Vacant() || !isStill || doomOut) return;
		if (!keptMade && level.maptime >= 1) KeepThings();
		// (id's strobes and glows run on under the still house's light)
		for (int i = 0; i < stS.Size(); i++) if (stS[i].lightlevel != stWant[i]) stS[i].SetLightLevel(stWant[i]);
		let when = AjarThen.Find();
		if (!when) return;
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next()))
		{
			if (!d.frame || d.IsOld() || !AjarHinge.LeafK(AjarHinge.Num(d)) || d.frame.args[0] == S_E || when.TimeOf(d.frame.pos.xy) != EVE_T) continue;
			DoomBreaksOut(d);
			return;
		}
	}
	void DoomBreaksOut(AjarDoor leaf)
	{
		doomOut = true;
		doomOutAt = level.maptime;
		outLeaf = leaf;
		outFrame = leaf.frame.args[0];
		int n = 0;
		for (int i = 0; i < stL.Size(); i++) { if (stL[i].special != 130 && stL[i].special != 156) stL[i].special = stSp[i]; stL[i].flags = stFl[i]; }
		for (int i = 0; i < stSideL.Size(); i++)
		{
			Side a = stL[stSideL[i]].sidedef[stSideK[i]];
			for (int p = 0; p < 3; p++, n++)
			{
				TextureID x;
				if (stTex[n] == "") x.SetNull(); else x = TexMan.CheckForTexture(stTex[n], TexMan.Type_Any);
				a.SetTexture(p, x);
				a.SetTextureXOffset(p, stOX[n]); a.SetTextureYOffset(p, stOY[n]);
				a.SetTextureXScale(p, stSX[n]); a.SetTextureYScale(p, stSY[n]);
			}
		}
		for (int i = 0; i < stS.Size(); i++)
		{
			Sector s = stS[i];
			for (int p = 0; p < 2; p++)
			{
				int v = (i * 2 + p) * 5;
				s.SetTexture(p, TexMan.CheckForTexture(stFlat[i * 2 + p], TexMan.Type_Any));
				s.SetXOffset(p, stFlatV[v]); s.SetYOffset(p, stFlatV[v + 1]); s.SetXScale(p, stFlatV[v + 2]); s.SetYScale(p, stFlatV[v + 3]); s.SetAngle(p, stFlatV[v + 4]);
			}
			s.SetLightLevel(stLight[i]);
			s.damageamount = stDmg[i];
			if (i < stSecret.Size()) s.Flags |= stSecret[i];
			s.SetColor(Color(255, 255, 255), 0);
			if (MarkOf(s) == REST) CeilTo(s, stCeil[i]);
		}
		for (int i = 0; i < away.Size(); i++) BringBack(i);
		for (int i = 0; i < kept.Size(); i++) if (kept[i]) kept[i].Destroy();
		kept.Clear();
		TornRun();
		BreakBegins();
		let hg = AjarHinge.Get();
		if (hg) hg.DoomIsOut();
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info Doom is out at t=%d: leaf %d in %d on the eve; %d things back, door 166 burst AFTER %d", level.maptime, AjarHinge.LeafK(AjarHinge.Num(leaf)), outFrame, away.Size(), brokenOpen);
	}
	// What is left of the big run's front in the cave (tools/eve27.py run27; its pictures tools/gfx_run27.py): planks at the
	// two walls, the posts' stumps, the gate's leaf, the card and a plank on the floor. Pictures only (AjarEve27Part:
	// no body, no interaction): the cave is as id's to a monster, a shot and the player.
	enum ETorn { TORN_S = 120, TORN_N, TORN_STUMP30, TORN_STUMP17, TORN_LEAF, TORN_CARD, TORN_PLANK };    // (gfx_eve27body.PARTS)
	static void TornRun()
	{
		Torn("AjarEve27PartWall", TORN_S, -1261, -1827, 0);
		Torn("AjarEve27PartWall", TORN_N, -1261, -1251.5, 0);
		Torn("AjarEve27Part", TORN_STUMP30, -1261, -1347, 0);
		Torn("AjarEve27Part", TORN_STUMP17, -1261, -1445, 0);
		Torn("AjarEve27Part", TORN_STUMP17, -1261, -1580, 0);
		Torn("AjarEve27Part", TORN_STUMP30, -1261, -1716, 0);
		Torn("AjarEve27PartFlat", TORN_LEAF, -1356, -1420, 200);
		Torn("AjarEve27PartFlat", TORN_CARD, -1222, -1506, 24);
		Torn("AjarEve27PartFlat", TORN_PLANK, -1300, -1612, 70);
		Torn("AjarEve27PartFlat", TORN_PLANK, -1226, -1690, 160);
	}
	static void Torn(class<Actor> k, int part, double x, double y, double angle)
	{
		Vector2 p = (x + SHIFT, y);
		double z = level.PointInSector(p).floorplane.ZAtPoint(p) + (k == "AjarEve27PartFlat" ? 1 : 0);
		let w = Actor.Spawn(k, (p, z), NO_REPLACE);
		if (w) { w.args[0] = part; w.angle = angle; }
	}
	// The fire door 166 burst, for good, at time t (0 AFTER, 1 the eve: doorS): its way open, its frame whole, no monster held
	// any more; the leaf torn in pieces (tools/gfx_fire27.py), AFTER the same pieces ten years rusted, with a light on them:
	// the big half lying outside it, bulged outward and clawed through, the other leaning on the south jamb, the leaf's torn
	// top in its slot (over every head), scraps (walked over). The two halves are solid (AjarFireWreckBlock, AjarFireWreckLow);
	// the opening is clear for 96 of its 128 beside the leaning one, and 67 deep between it and the big one.
	void BurstDoor(int t)
	{
		if (t >= doorS.Size()) return;
		Sector s = doorS[t];
		double top = 1e9;
		for (int i = 0; i < s.lines.Size(); i++)
		{
			Line l = s.lines[i];
			if (!l.backsector) continue;
			Sector o = l.frontsector == s ? l.backsector : l.frontsector;
			top = min(top, o.ceilingplane.ZAtPoint(o.centerspot));
			l.special = 0;
			l.flags &= ~Line.ML_BLOCKMONSTERS;
		}
		CeilTo(s, top);
		if (abs(s.ceilingplane.ZAtPoint(s.centerspot) - top) < 0.01) brokenOpen++;
		bool old = t == 0;
		Vector2 c = s.centerspot;
		Vector2 lie = c + (-150, 56);
		Wreck(old, 0, lie, 0, 18);
		Wreck(old, 1, c + (0, -62), 0, 0);
		Wreck(old, 2, c, top, 0);
		Wreck(old, 3, c + (72, 26), 0, 40);
		Wreck(old, 3, c + (104, -52), 0, 160);
		Wreck(old, 3, c + (-84, -34), 0, 260);
		Stand("AjarFireWreckBlock", c + (0, -48));
		for (int i = 0; i < 6; i++)
		{
			let w = Stand("AjarFireWreckLow", lie + Actor.RotateVector(((i % 2) ? 18 : -18, (i / 2 - 1) * 30), 18));
			if (w && i % 2) w.A_SetSize(-1, 22);
		}
	}
	static void Wreck(bool old, int f, Vector2 p, double z, double angle)
	{
		if (f != 2) z = level.PointInSector(p).floorplane.ZAtPoint(p);
		let w = Actor.Spawn(old ? "AjarFireWreckOld" : "AjarFireWreck", (p, z));
		if (w) { w.frame = f; w.angle = angle; }
	}
	static Actor Stand(class<Actor> k, Vector2 p) { return Actor.Spawn(k, (p, level.PointInSector(p).floorplane.ZAtPoint(p))); }

	// --- the break told (2026-12-22, Vadim of the burst: "it's difficult to understand how that happens when I just put the
	// door out, any clues") ---------------------------------------------------------------------------------------------
	// When a leaf hangs outside S on the eve (DoomBreaksOut) all is Doom's AFTER at once, and AFTER the fire door has long
	// been burst. On the eve it is burst before his ears and eyes, by one of Doom's own a fire door does not hold: a hell
	// knight (the breaker; at every skill) inside the wing, at the door, out of the opening's sight. Its roar at the door
	// (ROAR_T tics on), three blows (BLOW_N) on the steel (BLOW1, each BLOW_STEP after), at each the leaf driven out and back
	// (AjarFireJolt), dust from the lintel, a small quake near it; with the third the door bursts (BurstDoor), the big quake,
	// the six are free (FreeCompany), and the knight walks out by the wreck, from then on a monster as any other. If the
	// door stands open as the leaf hangs, the roar comes at once and the blows once it has shut itself. From the leaf on the
	// door answers no USE. Until the burst the knight is moved by hand (no thought, no hurt). All of it is in a saved game.
	enum EBreak { B_NONE, B_WAIT, B_BLOWS, B_BURST };
	const ROAR_T = 10; const BLOW1 = 35; const BLOW_STEP = 35; const BLOW_N = 3;
	const HEARD = 0.2;                  // (these sounds' attenuation: through the whole house, from the door's side)
	int breakState, breakBase, blows, roarAt, burstAt;
	int blowAt[BLOW_N];
	Actor breaker;
	AjarFireJolt doorMark;              // at the leaf's outer face: the sounds' place, the jolt, the dust
	int breakerWay, breakerStuck;       // (its way out: the next of BreakerPoint's; -1 let go)

	static bool IsBreaker(Actor a) { if (!Vacant()) return false; let me = Get(); return me && a && me.breaker == a; }
	Vector2 DoorPoint(double x, double y) { return doorS[1].centerspot + (x + 96, y + 1120); }      // (MAP10's numbers, on the eve)
	double DoorOpen() { Sector s = doorS[1]; return s.ceilingplane.ZAtPoint(s.centerspot) - s.floorplane.ZAtPoint(s.centerspot); }
	void DoorDeaf()
	{
		Sector s = doorS[1];
		for (int i = 0; i < s.lines.Size(); i++) if (s.lines[i].backsector) s.lines[i].special = 0;
	}
	void BreakBegins()
	{
		if (doorS.Size() < 2) return;
		BurstDoor(0);
		DoorDeaf();
		bool open = DoorOpen() > 0.5;
		Vector2 m = DoorPoint(-104, -1120);
		doorMark = AjarFireJolt(Actor.Spawn("AjarFireJolt", (m, doorS[1].floorplane.ZAtPoint(doorS[1].centerspot))));
		// in the hall's corner south of the door, beside it: seen through the open door only from the opening itself
		Vector2 p = DoorPoint(-38, -1254);
		breaker = Actor.Spawn("HellKnight", (p, level.PointInSector(p).floorplane.ZAtPoint(p)));
		if (breaker)
		{
			breaker.angle = 90;
			ByHand(breaker);
			breaker.bInvulnerable = true; breaker.bNoDamage = true;
		}
		breakState = open ? B_WAIT : B_BLOWS;
		breakBase = level.maptime;
		if (open) Roar();
		SayBreak(String.Format("the breaker %s, the fire door %s", breaker ? String.Format("at (%.0f,%.0f)", breaker.pos.x, breaker.pos.y) : "has no place", open ? "open: it waits until that has shut" : "shut"));
	}
	static void SayBreak(string s) { if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the break at t=%d: %s", level.maptime, s); }
	void Roar()
	{
		roarAt = level.maptime;
		if (doorMark) doorMark.A_StartSound("knight/sight", CHAN_VOICE, CHANF_OVERLAP, 1.0, HEARD);
		SayBreak("the roar");
	}
	// a monster moved by hand: it stands in its own first state, without thought; LetGo gives it back to Doom
	static void ByHand(Actor a)
	{
		a.target = null;
		a.SetState(a.SpawnState, true);
		a.tics = -1;
		NoSense(a);
	}
	// (ajar.zs gives every monster its AjarSense a tic after it is made: taken from one moved by hand each tic)
	static void NoSense(Actor a) { let si = a ? a.FindInventory("AjarSense") : null; if (si) si.Destroy(); }
	static bool StillByHand(Actor a) { return a && a.health > 0 && a.tics == -1 && a.InStateSequence(a.CurState, a.SpawnState); }
	static void LetGo(Actor a)
	{
		if (!a || a.health <= 0) return;
		a.bInvulnerable = a.Default.bInvulnerable; a.bNoDamage = a.Default.bNoDamage;
		if (!a.FindInventory("AjarSense")) a.GiveInventoryType("AjarSense");
		if (!StillByHand(a)) return;                     // (hurt meanwhile: awake by itself)
		let mo = players[consoleplayer].mo;
		if (mo && mo.health > 0 && !(mo.player.cheats & CF_NOTARGET)) { a.target = mo; a.SetState(a.SeeState); }
		else a.SetState(a.SpawnState);
	}
	// one tic of its walk toward `to` at its own pace, its walking pictures by hand; true once it is there
	static bool March(Actor a, Vector2 to, out int stuck)
	{
		Vector2 d = to - a.pos.xy;
		double n = d.Length(), pace = a.Default.speed / max(1, a.SeeState.tics);
		if (n < 0.5) return true;
		a.angle = VectorAngle(d.x, d.y);
		a.frame = (level.maptime / 5) % 4;
		if (a.TryMove(a.pos.xy + d / n * min(n, pace), 1)) { a.SetZ(a.floorz); stuck = 0; }
		else stuck++;
		return n <= pace && stuck == 0;
	}
	void BreakTick()
	{
		if (breakState == B_NONE || doorS.Size() < 2) return;
		if (breakState == B_BURST) { BreakerOut(); return; }
		if (breakState == B_WAIT)
		{
			NoSense(breaker);
			if (DoorOpen() > 0.5) return;
			breakState = B_BLOWS;
			breakBase = level.maptime - BLOW1 + 24;          // (it comes to the door meanwhile)
			SayBreak("the fire door has shut itself");
		}
		NoSense(breaker);
		int at = level.maptime - breakBase;
		if (!roarAt && at >= ROAR_T) Roar();
		int next = BLOW1 + BLOW_STEP * blows;
		if (breaker)
		{
			Vector2 strike = DoorPoint(-60, -1120), to = breaker.pos.y < strike.y - 2 ? DoorPoint(-36, -1120) : strike;     // (along the wall first)
			int no;
			if (at < next - 10 || (breaker.pos.xy - strike).Length() > 40) March(breaker, to, no);
			if (at >= next - 10 && (breaker.pos.xy - strike).Length() <= 40)
			{
				breaker.angle = 180;
				breaker.frame = at >= next ? 6 : at >= next - 4 ? 5 : 4;        // (its blow: E, F, G)
			}
			else if (blows > 0 && at < next - BLOW_STEP + 8) breaker.frame = 6;
		}
		if (at < next) return;
		blowAt[blows++] = level.maptime;
		SayBreak(String.Format("blow %d", blows));
		if (doorMark) doorMark.Struck(blows == BLOW_N);
		if (blows < BLOW_N) return;
		breakState = B_BURST;
		burstAt = level.maptime;
		BurstDoor(1);
		FreeCompany();
		let mo = players[consoleplayer].mo;
		if (mo) mo.A_Quake(6, 45, 0, 8192, "");
		if (breaker) { breaker.bInvulnerable = false; breaker.bNoDamage = false; }
		SayBreak(String.Format("the fire door bursts; %d of the wing free", companyFreed));
	}
	// after the burst: out by the wreck into the octagon on its own feet, then (or once hurt, or before somebody in its way) let go
	void BreakerOut()
	{
		if (breakerWay < 0) return;
		static const double wx[] = { -140, -160, -236 };
		static const double wy[] = { -1126, -1160, -1196 };
		NoSense(breaker);
		if (level.maptime < burstAt + 12) return;
		if (StillByHand(breaker) && breakerStuck < 6)
		{
			if (March(breaker, DoorPoint(wx[breakerWay], wy[breakerWay]), breakerStuck)) breakerWay++;
			if (breakerWay < 3) return;
		}
		breakerWay = -1;
		LetGo(breaker);
		if (breaker) SayBreak(String.Format("the breaker let go at (%.0f,%.0f)", breaker.pos.x, breaker.pos.y));
	}
	// the eve's company behind the door is loose, and has heard it
	const EVE_COMPANY = 20640;          // (map_vacant.EVE_COMPANY_TID, the eve's tag)
	int companyFreed;
	void FreeCompany()
	{
		let mo = players[consoleplayer].mo;
		let it = level.CreateActorIterator(EVE_COMPANY);
		Actor a;
		while (a = it.Next())
		{
			if (a.health <= 0) continue;
			companyFreed++;
			if (a.target || !mo || mo.health <= 0 || (mo.player.cheats & CF_NOTARGET)) continue;
			a.target = mo;
			a.SetState(a.SeeState);
		}
	}
}

// The burst fire door's pieces, each a model (src/modeldef.txt, tools/gfx_fire27.py): frames A to D
class AjarFireWreck : Actor
{
	Default { Radius 16; Height 8; +NOBLOCKMAP +NOGRAVITY +DONTSPLASH }
	States
	{
	Spawn:
		AJ7F A -1;
		Stop;
	Other:
		AJ7F BCD -1;
		Stop;
	}
}
// AFTER the two halves have a light on them, the old leaves' own (hinge.zs LeafLight), or they are lost in the dark
// (attached again now and then: a saved game keeps the actor)
class AjarFireWreckOld : AjarFireWreck
{
	override void Tick()
	{
		Super.Tick();
		if (frame < 2 && (level.maptime % 35 == 1 || GetAge() < 2))
			A_AttachLight('rust', DynamicLight.PointLight, Color(255, 255, 214, 170), frame ? 144 : 208, frame ? 144 : 208, DynamicLight.LF_ATTENUATE, (frame ? 0 : -48, 0, 80));
	}
}
// the leaning half stands in the way (unseen); solid from the moment nobody stands where it is, so that the burst puts it
// on no one
class AjarFireWreckBlock : Actor
{
	Default { Radius 16; Height 80; +INVISIBLE +NOGRAVITY +DONTSPLASH }
	States { Spawn: TNT1 A -1; Stop; }
	override void Tick()
	{
		Super.Tick();
		if (bSolid) return;
		let it = BlockThingsIterator.Create(self, radius + 64);
		while (it.Next())
		{
			Actor a = it.thing;
			if (a == self || a.health <= 0 || !(a.bIsMonster || a.player)) continue;
			double r = radius + a.radius;
			if (abs(a.pos.x - pos.x) < r && abs(a.pos.y - pos.y) < r) return;
		}
		bSolid = true;
	}
}
// the big half on the floor, in six low pieces: stepped onto
class AjarFireWreckLow : AjarFireWreckBlock
{
	Default { Height 14; +ACTLIKEBRIDGE }         // (its door side higher: BurstDoor)
}
// the shut fire door as a blow strikes it from inside: the leaf driven out before its own face for JOLT tics (a model,
// frame E) and jumping in its frame, dust from the lintel, the blow's sounds
class AjarFireJolt : Actor
{
	const JOLT = 7;
	int shownUntil;
	bool shifted;
	Default { Radius 8; Height 96; +NOBLOCKMAP +NOGRAVITY +DONTSPLASH }
	States
	{
	Spawn:
		AJ7F E -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		if (!shownUntil) bInvisible = true;
	}
	void Struck(bool last)
	{
		let lv = Map27.Get();
		double q = Map27.HEARD;
		A_StartSound("doors/dr2_clos", CHAN_BODY, CHANF_OVERLAP, 1.0, q, last ? 0.35 : 0.5);
		A_StartSound("cyber/hoof", CHAN_WEAPON, CHANF_OVERLAP, 1.0, q, last ? 0.4 : 0.55);
		if (last)
		{
			A_StartSound("weapons/sawhit", CHAN_ITEM, CHANF_OVERLAP, 1.0, q, 0.5);      // (the steel tearing)
			A_StartSound("spider/walk", CHAN_5, CHANF_OVERLAP, 1.0, q, 0.45);           // (and falling)
		}
		else
		{
			A_Quake(3, 12, 0, 1024, "");
			bInvisible = false;
			shownUntil = level.maptime + JOLT;
			Shift(true);
		}
		// dust: a curtain off the lintel's whole width, out of the wall's face, falling to the floor; some of it a haze
		for (int i = 0; i < (last ? 260 : 150); i++)
		{
			bool haze = i % 3 == 0;
			int g = random[Dust27](188, 232);
			A_SpawnParticle(Color(g, g - 8, g - 26), SPF_FULLBRIGHT, random[Dust27](35, 65), haze ? frandom[Dust27](14, 26) : frandom[Dust27](3, 8), 0,
				frandom[Dust27](-46, -27), frandom[Dust27](-70, 70), frandom[Dust27](80, 98),
				frandom[Dust27](-1.1, 0), frandom[Dust27](-0.3, 0.3), haze ? frandom[Dust27](-0.9, 0) : frandom[Dust27](-1.2, 0.3), 0, 0, haze ? -0.02 : -0.08,
				haze ? 0.45 : 1.0, -1, haze ? 0.3 : 0.02);
		}
	}
	// the leaf jumps LIFT up in its frame and falls back
	const LIFT = 5;
	void Shift(bool on)
	{
		let lv = Map27.Get();
		if (!lv || shifted == on || lv.doorS.Size() < 2) return;
		shifted = on;
		Sector s = lv.doorS[1];
		double z = s.floorplane.ZAtPoint(s.centerspot);
		Map27.CeilTo(s, z + (on ? LIFT : 0));
		SetZ(z + (on ? LIFT : 0));
	}
	override void Tick()
	{
		Super.Tick();
		if (IsFrozen()) { shownUntil++; return; }
		if (bInvisible || level.maptime < shownUntil) return;
		bInvisible = true;
		Shift(false);
	}
}

// a thing of the eve's standing AFTER in the still house (Map27.KeepThings gives it its picture, size and dust)
class AjarStillThing : Actor
{
	Actor of;                      // the eve's own

	Default
	{
		Radius 8;
		Height 16;
		+NOBLOCKMAP
		+NOGRAVITY
		+DONTSPLASH
		+NOTAUTOAIMED
		+NOINTERACTION
	}
	States
	{
	Spawn:
		AJEP A -1;
		Stop;
	Sprites:           // only so that this sprite is loaded
		AJSO AB -1;
		Stop;
	}
}

class AjarStillSolid : AjarStillThing
{
	Default
	{
		-NOBLOCKMAP
		-NOINTERACTION
		+SOLID
	}
}
