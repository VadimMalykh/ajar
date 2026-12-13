// The leak (the leak lab LEAK: tools/map_leak.py, tools/ajarthen.py "the leak"; PLAN.md, "The leak lab"). The tests:
// leaktest.zs. On a map with two times (then.zs), NOW is cut into regions; one or more are sources, always Doom's.
//
// The rule. Regions are joined by edges, open or shut by what was left THEN:
//   * a fire door: a long cause THEN (an AjarThenCause, shut 0, open 1; its NOW leaf carries user_fire, the
//     cause's tid, and joins the regions of the sectors either side of it);
//   * a colour door left hanging THEN (the old door law, Times(old=True)): an old door NOW in a frame of a region
//     joins that region to the region of the far side it opens onto.
// A region is taken while a chain of open edges joins it to a source, worked out again every tic; a change NOW is
// at once, the moment the edge changes THEN (the room changes round the player who did it).
//
// Taken means (AjarLeakHandler.Flip):
//   * the look: every sector of the region (user_leak) carries its look taken (user_look: "post box name=Doom's
//     name ...", the IWAD's textures by name) and its light (user_dlight). Its flats and its walls' middles go by
//     its own look; a line's upper and lower faces by the look of the sector they belong to (the other side's:
//     tools/udmf.py names them after its wall), so a door's face swaps with its leaf and a step's with its top;
//   * its tenants (Doom's monsters, tid DOOMS; a thing's region is where it stands at the start) are there. While
//     it is untaken a tenant alive is in limbo (AjarLeakLimbo's closed room), dormant, wherever it had walked to,
//     and comes back to its own spot, as it stood there at the start, when the region is taken again; it waits
//     while the spot is not free. Killed is for good: its corpse is there only while its region is taken;
//   * its items (tid DOOMS, and what its tenants drop) are there; one picked up is the player's and is gone;
//   * its geometry: the region's thing (AjarLeakRegion, an AjarThenCause of two settings: 0 untaken, 1 taken)
//     moves the sectors tagged args[1] to their heights (ajarthen.heights) as then.zs moves any cause's, over
//     MOVE_TICS, a ceiling waiting for whoever stands under it (user_hold). A Doom door's leaf (user_doom) has its
//     USE specials only while taken, and is shut (waiting for the player or a thing in it; since 2026-12-02 a
//     monster in it is sent home, below) when it is untaken. A sector
//     with user_ddamage hurts the player standing on it while taken (nukage).
// The fire door NOW: shut THEN, it is a Doom door (its lines' Door_Raise: USE, it shuts by itself; no monsteruse);
// open THEN, it stands open (moved up over MOVE_TICS) and its lines do nothing, so it cannot be shut. Neither is
// the leak's business: the leak goes by THEN. Open, it stands 4 under the lowest ceiling beside it, or where its
// leaf's user_fopen says (MAP25 since 2026-11-29: hung into the opening as it is THEN, ajarthen fire_door(hangs=)).
// A fire door with a closer (MAP25's D1, ajarthen fire_door(closer=)) is a Doom door THEN too, shutting itself, and
// never sets its cause: for the leak it is always shut. Nothing here knows it.
// Fire doors are heard and their release buttons show the door (2026-11-29, FireSetup and after): every leaf at
// both times sounds as it moves (Doom II's door opening and closing, a thud as it lands shut; a Doom door by USE
// NOW has Doom's own sequence), and a release button THEN (a line with user_lampopen: Thing_Activate on the
// cause, as the door's faces) shows its lamp green while the door is open, red while it is shut, and clicks.
// What a door shut THEN keeps out NOW, it has always kept out (2026-12-02; PLAN.md "MAP25: a door shut THEN keeps
// Doom out NOW"; SendHome, KeepOut): a leaf the leak brings down (a fire door shut THEN, a Doom door of a region gone
// untaken) waits for the player and for a solid thing that is not a monster, as before, but not for a live monster:
// that is sent home, and the leaf comes down. At a flip every live monster standing in a region that has just gone
// untaken, or in a fire door's leaf both of whose regions are now untaken, is sent home too. Home: a tenant goes as
// when its region is untaken and taken again (to limbo; back on its own spot once it is free, while its region is
// taken); a stranger (a monster at the start that is no tenant: MAP25's Entryway's) to limbo and back on its start
// spot once it is free. A monster with no home known (come later, not adopted) is left alone, and a leaf waits for it.
// A monster walking NOW through a fire door the player opened by USE is Doom's business: the law is about THEN.
// The leak AFTER (the four-times lab ROUND, 2026-12-11; tools/map_round.py): a map may build its regions AFTER instead
// (their things and sectors in the copy AFTER: ajarthen.Times.region(when=AFTER)). The leak then works out AFTER what it
// works out NOW elsewhere: a frame belongs to it at its region's own time (RegionTime), and an old door standing open in
// a frame of a region (then.zs AfterOpen: an old self AFTER) joins that region to the region of the far side it opens
// onto at that time. The region's sectors AFTER are put at their setting at once, a ceiling waiting while anyone stands
// under it (then.zs SetCause, MoveCause). Every other map's regions are NOW, and are as before.
// AFTER (the after lab, 2026-12-02; then.zs T_AFTER): a fire door's leaf AFTER carries user_fire as NOW's and is moved
// here as NOW's (a Doom door while shut THEN, standing open while open THEN); it joins no regions (AFTER has none), and
// coming down it waits for whoever stands in it, a monster too: AFTER nothing is sent home (leafAfter, Occupied).
// THEN is never taken and has no tenants. Measured (the tests' MODE=8): Flip's sectors, sides and milliseconds.
//
// A look's decor (MAP25: tools/look25.py; decor25.zs): an AjarDecor25 with args[1] 1 (the Institute's, NOW: a wreck)
// stands only while its region is not taken, one with args[1] 2 (Doom's) only while it is; args[1] 0 (THEN's)
// always. A look's pictures and the pieces of wall a Doom look trims are textures of their region like any other
// wall: the region's user_look names what stands there taken (tools/look25.py writes it).

class AjarLeakRegion : AjarThenCause
{
	// tid REGION_TID + its number; args[0] 1: a source; args[1] its sectors that stand differently taken
	override int Settings() { return 2; }
	override void Activate(Actor activator) {}
	int Number() { return tid - AjarLeakHandler.REGION_TID; }
	bool IsSource() { return (args[0] & 1) != 0; }
}

// Where a tenant waits while its region is untaken (ajarthen.Times.limbo): a closed room out of the way.
class AjarLeakLimbo : Actor
{
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }
}

// A fire door that cannot be shut THEN (ajarthen.Times.fire_door(held=); MAP25's D9): its USE lines THEN activate
// this thing (tid of its own), which says why. args[0]: why (1 the machine's cables). The cause stands open from the
// start and nothing sets it, so NOW the door stands open as any fire door left open THEN.
class AjarLeakHeld : Actor
{
	static const string WHY[] = { "It will not shut.", "The cables hold it open." };
	int said;                      // (the tests)
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }
	override void Activate(Actor activator)
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) h.Say(WHY[clamp(args[0], 0, 1)]);
		A_StartSound("*usefail", CHAN_AUTO);
		said++;
	}
}

// Where a fire door's leaf or its release button is heard from (AjarLeakHandler.FireSetup): it stands still there.
class AjarFireSound : Actor
{
	Default { +NOBLOCKMAP +NOGRAVITY +NOINTERACTION +INVISIBLE +DONTSPLASH +NOTONAUTOMAP Radius 1; Height 2; }
	States { Spawn: TNT1 A -1; Stop; }
}

// A sector's look taken: the Post Box names and Doom's for them (its user_look, parsed once per string).
class AjarLeakLook
{
	string key;
	Array<string> from, to;
	string Of(string n)
	{
		for (int i = 0; i < from.Size(); i++) if (from[i] ~== n) return to[i];
		return "";
	}
}

class AjarLeakTex { TextureID id; }

class AjarLeakHandler : EventHandler
{
	const REGION_TID = 20;         // ajarthen.REGION_TID
	const DOOMS = 950;             // ajarthen.DOOMS: Doom's things
	const MAXREG = 30;
	const MOVE_TICS = 64;          // as then.zs's long causes (AjarThenHandler.MOVE_TICS)
	const DAMAGE_TICS = 32;

	AjarThenHandler th;
	AjarHandler h;
	AjarThen when;
	bool ready;
	Array<AjarLeakRegion> region;  // by number; null: none
	int sources;                   // a bit for each region number
	int taken;                     // ... taken now

	// edges: fire doors (their causes THEN; the regions either side)
	Array<AjarThenCause> fdCause;
	Array<int> fdA, fdB;
	// edges: frames NOW in a region (an old door in one joins it to its far side's region)
	Array<AjarFrame> frames;
	Array<int> frameRegion;

	// the look: sectors and their flats and light, sides' parts; textures by index into texs
	Array<AjarLeakLook> looks;
	Array<AjarLeakTex> texs;
	Array<string> texNames;
	Array<Sector> lsSec;
	Array<int> lsRegion, lsF0, lsF1, lsC0, lsC1, lsL0, lsL1, lsDmg;
	Array<Line> lpLine;
	Array<int> lpSide, lpPart, lpRegion, lpT0, lpT1;

	// strangers (2026-12-02): the live monsters NOW at the start that are no region's tenants (no tid DOOMS, or in no
	// region: MAP25's Entryway's in the classic join), and their start spots: sent home as a tenant is (SendHome)
	Array<Actor> strangers;
	Array<double> sX, sY, sZ, sAngle;
	Array<bool> sAway;
	Array<Actor> homeless;         // monsters with no home known, told of once (the tests)
	int keptOut;                   // monsters sent home by a door shut THEN (the tests)

	// tenants and items
	Array<Actor> tenants;
	Array<int> tenantRegion;
	Array<double> homeX, homeY, homeZ, homeAngle;
	Array<bool> isAway;
	Array<int> diedAt;             // the tic it died, -1: alive (Drops)
	Array<Actor> items;
	Array<int> itemRegion;
	Vector3 limbo;
	// a look's decor NOW (decor25.zs): shown by its region's state
	Array<AjarDecor25> decor;
	Array<int> decorRegion;
	// the tour's (map25.zs MODE=5, the look board): regions taken whatever THEN says (a bit each), 0 in play
	int forced;

	// leaves NOW that this moves: fire doors (kind 0, `of` the fire door's index) and Doom doors (kind 1, `of` the
	// region); their USE lines and specials
	Array<Sector> leaf;
	Array<int> leafKind, leafOf, leafLive;
	Array<bool> leafAfter;         // a fire door's leaf AFTER (the after lab): it sends nobody home
	Array<double> leafWant, leafOpen, leafSpeed, lx1, ly1, lx2, ly2;
	// leafWant of a leaf that is where it is wanted. Not -1: a height below 0 is a real one (MAP34's fight stands at
	// -320, and with -1 for "no goal" none of its leaves ever came down NOW: found 2026-12-02).
	const IDLE = -65536.0;
	Array<Line> useLine;
	Array<int> useLeaf, useSpecial;

	// measured (the tests): the last flip
	int flips, flipTic, flipSectors, flipSides, flipTenants, flipItems;
	double flipMs;
	double tickMs, tickMax;       // the leak's own time each tic, without the flips (the measure: leaktest.zs MODE=8)
	int ticks;
	int fdChanges;

	static AjarLeakHandler Get() { return AjarLeakHandler(EventHandler.Find("AjarLeakHandler")); }
	static int RegionOf(Sector s) { return s ? s.GetUDMFInt('user_leak') : 0; }
	bool IsTaken(int n) { return n > 0 && (taken & (1 << n)) != 0; }

	int Tex(string n)
	{
		for (int i = 0; i < texNames.Size(); i++) if (texNames[i] == n) return i;
		let t = new("AjarLeakTex");
		t.id = TexMan.CheckForTexture(n, TexMan.Type_Any);
		texs.Push(t);
		texNames.Push(n);
		return texs.Size() - 1;
	}

	AjarLeakLook LookOf(Sector s)
	{
		if (!s) return null;
		string k = s.GetUDMFString('user_look');
		if (k == "") return null;
		for (int i = 0; i < looks.Size(); i++) if (looks[i].key == k) return looks[i];
		let l = new("AjarLeakLook");
		l.key = k;
		Array<string> pairs;
		k.Split(pairs, " ", TOK_SKIPEMPTY);
		for (int i = 0; i < pairs.Size(); i++)
		{
			Array<string> kv;
			pairs[i].Split(kv, "=");
			if (kv.Size() == 2) { l.from.Push(kv[0]); l.to.Push(kv[1]); }
		}
		looks.Push(l);
		return l;
	}

	// --- setting up ---------------------------------------------------------------------------------------------
	void Setup()
	{
		ready = true;
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		when = AjarThen.Find();
		for (int i = 0; i <= MAXREG; i++) region.Push(null);
		let ri = ThinkerIterator.Create("AjarLeakRegion");
		AjarLeakRegion r;
		while (r = AjarLeakRegion(ri.Next()))
		{
			int n = r.Number();
			if (n < 1 || n > MAXREG) continue;
			region[n] = r;
			r.ownSound = true;         // a region taken is history changing, not a machine: then.zs does not sound it
			if (r.IsSource()) sources |= 1 << n;
		}
		let li = ThinkerIterator.Create("AjarLeakLimbo");
		Actor lb = Actor(li.Next());
		if (lb) limbo = lb.pos;

		for (int i = 0; i < level.sectors.Size(); i++)
		{
			Sector s = level.sectors[i];
			int fire = s.GetUDMFInt('user_fire');
			if (fire) AddFireDoor(s, fire);
			int n = RegionOf(s);
			if (n <= 0) continue;
			if (s.GetUDMFInt('user_doom')) AddLeaf(s, 1, n);
			AjarLeakLook l = LookOf(s);
			int dl = s.GetUDMFInt('user_dlight'), dmg = s.GetUDMFInt('user_ddamage');
			string f0 = TexMan.GetName(s.GetTexture(Sector.floor)), c0 = TexMan.GetName(s.GetTexture(Sector.ceiling));
			string f1 = l ? l.Of(f0) : "", c1 = l ? l.Of(c0) : "";
			if (f1 == "" && c1 == "" && !dl && !dmg) continue;
			lsSec.Push(s);
			lsRegion.Push(n);
			lsF0.Push(Tex(f0)); lsF1.Push(f1 != "" ? Tex(f1) : -1);
			lsC0.Push(Tex(c0)); lsC1.Push(c1 != "" ? Tex(c1) : -1);
			lsL0.Push(s.lightlevel); lsL1.Push(dl ? dl : -1);
			lsDmg.Push(dmg);
		}
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line ln = level.lines[i];
			for (int sd = 0; sd < 2; sd++)
			{
				Side side = ln.sidedef[sd];
				if (!side) continue;
				Sector own = sd ? ln.backsector : ln.frontsector, other = sd ? ln.frontsector : ln.backsector;
				for (int part = Side.top; part <= Side.bottom; part++)
				{
					Sector owner = part == Side.mid || !other ? own : other;
					int n = RegionOf(owner);
					if (n <= 0) continue;
					AjarLeakLook l = LookOf(owner);
					if (!l) continue;
					string t0 = TexMan.GetName(side.GetTexture(part));
					string t1 = l.Of(t0);
					if (t1 == "" || t1 ~== t0) continue;
					lpLine.Push(ln); lpSide.Push(sd); lpPart.Push(part); lpRegion.Push(n);
					lpT0.Push(Tex(t0)); lpT1.Push(Tex(t1));
				}
			}
		}
		let fi = ThinkerIterator.Create("AjarFrame");
		AjarFrame f;
		while (f = AjarFrame(fi.Next()))
		{
			int n = RegionOf(level.PointInSector(f.pos.xy));
			if (n > 0 && (!when || when.TimeOf(f.pos.xy) == RegionTime(n))) { frames.Push(f); frameRegion.Push(n); }
		}
		let ai = level.CreateActorIterator(DOOMS);
		Actor a;
		while (a = ai.Next())
		{
			int n = RegionOf(level.PointInSector(a.pos.xy));
			if (n <= 0) continue;
			if (a.bIsMonster)
			{
				tenants.Push(a); tenantRegion.Push(n); isAway.Push(false); diedAt.Push(-1);
				homeX.Push(a.pos.x); homeY.Push(a.pos.y); homeZ.Push(a.pos.z); homeAngle.Push(a.angle);
			}
			else { items.Push(a); itemRegion.Push(n); }
		}
		let mi = ThinkerIterator.Create("Actor");
		while (a = Actor(mi.Next()))
		{
			if (!a.bIsMonster || a.health <= 0 || tenants.Find(a) != tenants.Size()) continue;
			if (Map30Company.NoCompany(a)) continue;        // (MAP30's companies are their lines', map30.zs)
			strangers.Push(a); sAway.Push(false);
			sX.Push(a.pos.x); sY.Push(a.pos.y); sZ.Push(a.pos.z); sAngle.Push(a.angle);
		}
		let dci = ThinkerIterator.Create("AjarDecor25");
		AjarDecor25 dc;
		while (dc = AjarDecor25(dci.Next()))
		{
			int n = dc.When() ? RegionOf(level.PointInSector(dc.pos.xy)) : 0;
			if (n > 0) { decor.Push(dc); decorRegion.Push(n); }
		}
		// at the start: as THEN stands, at once
		int now = Compute();
		Flip(now, true);
		FireDoors(true);
		FireSetup();
		if (Testing())
			Console.Printf("AJARTEST info leak: %d regions (sources %x), %d fire doors, %d frames, %d look sectors, %d look parts, %d tenants, %d items, %d leaves, %d decor; taken %x; %d strangers",
				CountRegions(), sources, fdCause.Size(), frames.Size(), lsSec.Size(), lpLine.Size(), tenants.Size(), items.Size(), leaf.Size(), decor.Size(), taken, strangers.Size());
	}
	int CountRegions() { int k = 0; for (int i = 0; i < region.Size(); i++) if (region[i]) k++; return k; }
	// The time region n is at: where its thing stands (NOW on every map but the four-times lab ROUND, whose regions are
	// AFTER: ajarthen.Times.region(when=AFTER)). A frame belongs to the leak at its region's own time.
	int RegionTime(int n) { return when && n > 0 && n < region.Size() && region[n] ? when.TimeOf(region[n].pos.xy) : AjarThen.T_NOW; }
	static bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0; }

	// A fire door's leaf NOW (user_fire: its cause's tid): an edge between the regions either side.
	void AddFireDoor(Sector s, int tid)
	{
		int a = 0, b = 0;
		for (int i = 0; i < s.lines.Size(); i++)
		{
			Line l = s.lines[i];
			Sector o = l.frontsector == s ? l.backsector : l.frontsector;
			int n = RegionOf(o);
			if (n <= 0) continue;
			if (!a) a = n;
			else if (n != a) b = n;
		}
		fdCause.Push(th.FindCause(tid));
		fdA.Push(a);
		fdB.Push(b);
		AddLeaf(s, 0, fdCause.Size() - 1);
	}

	void AddLeaf(Sector s, int kind, int of)
	{
		int k = leaf.Size();
		leaf.Push(s); leafKind.Push(kind); leafOf.Push(of); leafLive.Push(1);
		leafAfter.Push(when && when.TimeOf(s.centerspot) == AjarThen.T_AFTER);
		double low = 1e9, x1 = 1e9, y1 = 1e9, x2 = -1e9, y2 = -1e9;
		for (int i = 0; i < s.lines.Size(); i++)
		{
			Line l = s.lines[i];
			x1 = min(x1, min(l.v1.p.x, l.v2.p.x)); y1 = min(y1, min(l.v1.p.y, l.v2.p.y));
			x2 = max(x2, max(l.v1.p.x, l.v2.p.x)); y2 = max(y2, max(l.v1.p.y, l.v2.p.y));
			Sector o = l.frontsector == s ? l.backsector : l.frontsector;
			if (o) low = min(low, o.ceilingplane.ZAtPoint(o.centerspot));
			if (l.special && (l.backsector == s || l.frontsector == s)) { useLine.Push(l); useLeaf.Push(k); useSpecial.Push(l.special); }
		}
		leafWant.Push(IDLE);
		int fopen = kind == 0 ? s.GetUDMFInt('user_fopen') : 0;
		if (fopen) low = fopen + 4;    // a fire door hung into its opening (MAP25): open, it stands where it does THEN
		leafOpen.Push(low - 4);        // as Doom's doors open: 4 under the lowest ceiling beside
		leafSpeed.Push(max((low - 4 - s.floorplane.ZAtPoint(s.centerspot)) / MOVE_TICS, 0.25));
		lx1.Push(x1); ly1.Push(y1); lx2.Push(x2); ly2.Push(y2);
	}

	// --- the law ------------------------------------------------------------------------------------------------
	// The regions a chain of open edges joins to a source, a bit each.
	int Compute()
	{
		int t = sources | forced;
		for (bool grew = true; grew; )
		{
			grew = false;
			for (int i = 0; i < fdCause.Size(); i++)
				if (fdCause[i] && fdCause[i].setting == 1 && Join(t, fdA[i], fdB[i])) grew = true;
			for (int i = 0; i < frames.Size(); i++)
			{
				AjarDoor d = frames[i].door;
				if (d && d.IsOld() && Join(t, frameRegion[i], RegionOfLine(d.args[0]))) grew = true;
			}
		}
		return t;
	}
	// a joined to b: if one is in t, so is the other
	static bool Join(out int t, int a, int b)
	{
		if (a <= 0 || b <= 0) return false;
		bool ia = (t & (1 << a)) != 0, ib = (t & (1 << b)) != 0;
		if (ia == ib) return false;
		t |= (1 << a) | (1 << b);
		return true;
	}
	int RegionOfLine(int id)
	{
		Line l = h ? h.FindLine(id) : null;
		if (!l) return 0;
		int n = RegionOf(l.frontsector);
		return n > 0 ? n : RegionOf(l.backsector);
	}

	// Taken is now `now`: every region whose state changed changes at once (`start`: the first tic, all of them).
	void Flip(int now, bool start = false)
	{
		int changed = start ? -1 : taken ^ now;
		taken = now;
		if (!changed) return;
		double t0 = MSTimeF();
		int ns = 0, np = 0, nt = 0, ni = 0;
		for (int i = 0; i < lsSec.Size(); i++)
		{
			int n = lsRegion[i];
			if (!(changed & (1 << n))) continue;
			bool on = IsTaken(n);
			Sector s = lsSec[i];
			if (lsF1[i] >= 0) s.SetTexture(Sector.floor, texs[on ? lsF1[i] : lsF0[i]].id);
			if (lsC1[i] >= 0) s.SetTexture(Sector.ceiling, texs[on ? lsC1[i] : lsC0[i]].id);
			if (lsL1[i] >= 0) s.SetLightLevel(on ? lsL1[i] : lsL0[i]);
			if (lsDmg[i])
			{
				s.damageamount = on ? lsDmg[i] : 0;
				s.damageinterval = DAMAGE_TICS;
				s.damagetype = 'Slime';
			}
			ns++;
		}
		for (int i = 0; i < lpLine.Size(); i++)
		{
			int n = lpRegion[i];
			if (!(changed & (1 << n))) continue;
			lpLine[i].sidedef[lpSide[i]].SetTexture(lpPart[i], texs[IsTaken(n) ? lpT1[i] : lpT0[i]].id);
			np++;
		}
		for (int i = 0; i < tenants.Size(); i++)
		{
			if (!(changed & (1 << tenantRegion[i]))) continue;
			if (IsTaken(tenantRegion[i])) Back(i); else Away(i);
			nt++;
		}
		for (int i = 0; i < items.Size(); i++)
		{
			if (!(changed & (1 << itemRegion[i]))) continue;
			ShowItem(i, IsTaken(itemRegion[i]));
			ni++;
		}
		if (!start) KeepOut(changed);
		for (int n = 1; n < region.Size(); n++)
		{
			if (!region[n] || !(changed & (1 << n))) continue;
			if (start) { region[n].setting = IsTaken(n) ? 1 : 0; th.Snap(region[n]); }
			else th.SetCause(region[n], IsTaken(n) ? 1 : 0, null);
		}
		for (int k = 0; k < leaf.Size(); k++)
			if (leafKind[k] == 1 && (changed & (1 << leafOf[k]))) DoomDoor(k, IsTaken(leafOf[k]), start);
		for (int i = 0; i < decor.Size(); i++)
		{
			if (!(changed & (1 << decorRegion[i])) || !decor[i]) continue;
			bool on = IsTaken(decorRegion[i]);
			decor[i].bInvisible = decor[i].When() == 1 ? on : !on;
		}
		double t1 = MSTimeF();
		if (start) return;
		flips++;
		flipTic = level.maptime;
		flipSectors = ns; flipSides = np; flipTenants = nt; flipItems = ni;
		flipMs = t1 - t0;
		if (Testing())
			Console.Printf("AJARTEST info leak flip %d at t=%d: taken %x (changed %x): %d sectors, %d sides, %d tenants, %d items in %.3f ms",
				flips, level.maptime, taken, changed, ns, np, nt, ni, flipMs);
	}

	// --- tenants and items ----------------------------------------------------------------------------------
	void Away(int i)
	{
		Actor a = tenants[i];
		if (!a || a.bDestroyed) return;
		if (a.health <= 0) { a.bInvisible = true; return; }          // killed is for good: the corpse is not there
		isAway[i] = true;
		ToLimbo(a, i);
	}
	void ToLimbo(Actor a, int slot)
	{
		a.Deactivate(null);
		a.target = null;
		a.lastenemy = null;
		a.SetOrigin(limbo + ((slot % 8) * 48 - 168, (slot / 8) * 48 - 168, 0), false);
		a.vel = (0, 0, 0);
		a.bInvisible = true;
		a.ClearInterpolation();
	}

	// Back at its own spot, as it stood there at the start; or not yet, while the spot is not free (Waiting).
	void Back(int i)
	{
		Actor a = tenants[i];
		if (!a || a.bDestroyed) return;
		if (a.health <= 0) { a.bInvisible = false; return; }
		if (!isAway[i]) return;
		if (!SpotFree(i)) return;
		isAway[i] = false;
		FromLimbo(a, (homeX[i], homeY[i], homeZ[i]), homeAngle[i]);
	}
	void FromLimbo(Actor a, Vector3 home, double angle)
	{
		a.SetOrigin(home, false);
		a.angle = angle;
		a.vel = (0, 0, 0);
		a.bInvisible = false;
		a.ClearInterpolation();
		a.Activate(null);
		a.SetState(a.SpawnState);
	}

	bool SpotFree(int i) { return FreeAt(tenants[i], (homeX[i], homeY[i], homeZ[i])); }
	static bool FreeAt(Actor a, Vector3 p)
	{
		let bi = BlockThingsIterator.CreateFromPos(p.x, p.y, p.z, a.height, a.radius, false);
		while (bi.Next())
		{
			Actor o = bi.thing;
			if (!o || o == a || !(o.player || o.bSolid) || o.bNoBlockmap) continue;
			if (abs(o.pos.x - p.x) >= o.radius + a.radius || abs(o.pos.y - p.y) >= o.radius + a.radius) continue;
			if (o.pos.z >= p.z + a.height || o.pos.z + o.height <= p.z) continue;
			return false;
		}
		return true;
	}

	bool Waiting(int i) { return isAway[i] && IsTaken(tenantRegion[i]); }

	// --- what a door shut THEN keeps out NOW, it has always kept out (2026-12-02; PLAN.md "MAP25: a door shut THEN
	// keeps Doom out NOW") ----------------------------------------------------------------------------------------
	// A live monster in a leaf the leak brings down (MoveLeaves, Occupied), in a region that has just become untaken,
	// or in a fire door's leaf both of whose regions are now untaken, one of them just (KeepOut, at a flip), is sent
	// home: a tenant as when its region is untaken and taken again (Away; Back on its own spot, idle, once the spot is
	// free, while its region is taken); a stranger (a monster at the start that is no tenant) to limbo and back on its
	// start spot once it is free. A monster with no home known (come later, not adopted) is left alone: false.
	bool SendHome(Actor a, string why)
	{
		int i = tenants.Find(a);
		if (i < tenants.Size())
		{
			if (isAway[i]) return true;
			Away(i);
		}
		else
		{
			i = strangers.Find(a);
			if (i >= strangers.Size())
			{
				if (Testing() && homeless.Find(a) == homeless.Size())
				{
					homeless.Push(a);
					Console.Printf("AJARTEST info leak: a %s %s has no home known: left alone", a.GetClassName(), why);
				}
				return false;
			}
			if (sAway[i]) return true;
			sAway[i] = true;
			ToLimbo(a, tenants.Size() + i);
		}
		keptOut++;
		if (Testing()) Console.Printf("AJARTEST info leak: kept out: a %s %s, sent home (t=%d)", a.GetClassName(), why, level.maptime);
		return true;
	}
	void StrangerBack(int j)
	{
		Actor a = strangers[j];
		if (!a || a.bDestroyed || a.health <= 0) { sAway[j] = false; return; }
		Vector3 home = (sX[j], sY[j], sZ[j]);
		if (!FreeAt(a, home)) return;
		sAway[j] = false;
		FromLimbo(a, home, sAngle[j]);
	}
	bool InLeaf(Actor a, int k)
	{
		return a.pos.x + a.radius > lx1[k] && a.pos.x - a.radius < lx2[k] && a.pos.y + a.radius > ly1[k] && a.pos.y - a.radius < ly2[k];
	}
	// at a flip: who stands where the doors shut THEN have just closed off
	void KeepOut(int changed)
	{
		int gone = changed & ~taken;
		if (!gone) return;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || a.health <= 0 || a.bNoBlockmap) continue;
			int n = RegionOf(level.PointInSector(a.pos.xy));
			if (n > 0)
			{
				if (gone & (1 << n)) SendHome(a, String.Format("at (%.0f,%.0f) in region %d, untaken", a.pos.x, a.pos.y, n));
				continue;
			}
			for (int k = 0; k < leaf.Size(); k++)
			{
				if (leafKind[k] != 0) continue;
				int ra = fdA[leafOf[k]], rb = fdB[leafOf[k]];
				if (IsTaken(ra) || IsTaken(rb) || !(gone & ((ra > 0 ? 1 << ra : 0) | (rb > 0 ? 1 << rb : 0))) || !InLeaf(a, k)) continue;
				SendHome(a, String.Format("at (%.0f,%.0f) in the leaf of regions %d and %d, both untaken", a.pos.x, a.pos.y, ra, rb));
				break;
			}
		}
	}

	// A monster that came later (an ambusher whose spot has tid ADOPTED: ajar.zs, AmbushTick; MAP25) is a tenant of
	// the region it came in, its spot its own; in limbo at once if that region is not taken.
	const ADOPTED = 951;           // ajarthen.ADOPTED
	int adoptions;                 // (the tests)
	void Adopt(Actor a)
	{
		if (!ready || !a) return;
		int n = RegionOf(level.PointInSector(a.pos.xy));
		if (n <= 0) return;
		tenants.Push(a); tenantRegion.Push(n); isAway.Push(false); diedAt.Push(-1);
		homeX.Push(a.pos.x); homeY.Push(a.pos.y); homeZ.Push(a.pos.z); homeAngle.Push(a.angle);
		adoptions++;
		if (!IsTaken(n)) Away(tenants.Size() - 1);
	}

	void ShowItem(int i, bool there)
	{
		Actor a = items[i];
		if (!a || a.bDestroyed) return;               // picked up: the player's, and gone
		if (Inventory(a) && Inventory(a).Owner) return;
		a.bInvisible = !there;
		a.bSpecial = there;
		if (th) th.KeyByTime(a);       // a key at a time the automap does not show keeps its flag off (then.zs)
	}

	// What the leak wants of item a's pick-up flag (then.zs KeyWanted): one of its items only while its region is
	// taken; anything else is not the leak's business
	bool ItemWanted(Actor a)
	{
		if (!ready) return true;
		int i = items.Find(a);
		return i >= items.Size() || IsTaken(itemRegion[i]);
	}

	// What a tenant drops when it dies (in the first DROP_TICS of its death) is one of its region's items.
	const DROP_TICS = 70;
	override void WorldThingDied(WorldEvent e)
	{
		if (!ready || !e.thing) return;
		for (int i = 0; i < tenants.Size(); i++) if (tenants[i] == e.thing) diedAt[i] = level.maptime;
	}
	void Drops(int i)
	{
		let t = tenants[i];
		if (!t || diedAt[i] < 0 || level.maptime - diedAt[i] > DROP_TICS) return;
		let bi = BlockThingsIterator.CreateFromPos(t.pos.x, t.pos.y, t.pos.z, 64, 32, false);
		while (bi.Next())
		{
			let a = Inventory(bi.thing);
			if (!a || !a.bDropped || a.Owner || items.Find(a) != items.Size()) continue;
			items.Push(a);
			itemRegion.Push(tenantRegion[i]);
			ShowItem(items.Size() - 1, IsTaken(tenantRegion[i]));
			if (Testing()) Console.Printf("AJARTEST info leak: a %s dropped by a tenant of region %d", a.GetClassName(), tenantRegion[i]);
		}
	}

	// --- the leaves NOW: fire doors and Doom doors ------------------------------------------------------------
	// A fire door NOW follows its cause THEN: shut, a Doom door; open, stands open and does nothing.
	void FireDoors(bool start = false)
	{
		for (int k = 0; k < leaf.Size(); k++)
		{
			if (leafKind[k] != 0) continue;
			let c = fdCause[leafOf[k]];
			if (!c) continue;
			int live = c.setting == 0 ? 1 : 0;
			if (!start && live == leafLive[k]) continue;
			leafLive[k] = live;
			if (!start) fdChanges++;
			Halt(k);
			Uses(k, false);
			Want(k, live ? FloorOf(k) : leafOpen[k]);
			if (start) Snap(k);
		}
	}

	// A Doom door's leaf, its region taken or not.
	void DoomDoor(int k, bool on, bool start)
	{
		leafLive[k] = on ? 1 : 0;
		if (on) { if (leafWant[k] <= IDLE || Arrived(k)) Uses(k, true); return; }
		Halt(k);
		Uses(k, false);
		Want(k, FloorOf(k));
		if (start) Snap(k);
	}

	// where leaf k is to go, over MOVE_TICS from where it stands
	void Want(int k, double z)
	{
		leafWant[k] = z;
		leafSpeed[k] = max(abs(CeilZ(k) - z) / MOVE_TICS, 0.25);
	}

	double FloorOf(int k) { return leaf[k].floorplane.ZAtPoint(leaf[k].centerspot); }
	double CeilZ(int k) { return leaf[k].ceilingplane.ZAtPoint(leaf[k].centerspot); }
	bool Arrived(int k) { return leafWant[k] <= IDLE || abs(CeilZ(k) - leafWant[k]) < 0.01; }

	// a Doom door moving (opened by USE) stops where it is: this moves it now (and is heard doing it: FireSounds)
	void Halt(int k)
	{
		if (!leaf[k].ceilingdata) return;
		leaf[k].ceilingdata.Destroy();
		for (int i = 0; i < fsSec.Size(); i++) if (fsSec[i] == leaf[k]) fsOwned[i] = false;
	}
	void Uses(int k, bool on)
	{
		for (int i = 0; i < useLine.Size(); i++) if (useLeaf[i] == k) useLine[i].special = on ? useSpecial[i] : 0;
	}
	void Snap(int k)
	{
		Sector s = leaf[k];
		double goal = leafWant[k], now = CeilZ(k);
		if (abs(goal - now) > 0.01) s.MoveCeiling(abs(goal - now) + 1, s.ceilingplane.PointToDist(s.centerspot, goal), -1, goal > now ? 1 : -1, false);
		if (leafLive[k]) Uses(k, true);
	}

	// Each tic: a leaf this moves goes on towards where it is wanted; one coming down waits for the player or a
	// thing standing in it (a monster with a home is sent home: Occupied); once there, a live leaf (a fire door shut THEN, a Doom door of a taken region) works by USE again.
	void MoveLeaves()
	{
		for (int k = 0; k < leaf.Size(); k++)
		{
			double goal = leafWant[k];
			if (goal <= IDLE) continue;
			Sector s = leaf[k];
			double now = CeilZ(k);
			if (abs(goal - now) < 0.01)
			{
				leafWant[k] = IDLE;
				if (leafLive[k]) Uses(k, true);
				continue;
			}
			if (goal < now)
			{
				if (Occupied(k)) continue;
				s.MoveCeiling(leafSpeed[k], s.ceilingplane.PointToDist(s.centerspot, goal), -1, -1, false);
			}
			else s.MoveCeiling(leafSpeed[k], s.ceilingplane.PointToDist(s.centerspot, goal), -1, 1, false);
		}
	}

	// Whether anyone holds leaf k up: the player, a solid thing that is not a monster, a monster with no home known.
	// A live monster with a home is sent home and does not (2026-12-02, SendHome: the door was shut THEN, so it could
	// never have stood there); nothing is crushed.
	bool Occupied(int k)
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		bool held = false;
		while (a = Actor(it.Next()))
		{
			if (!(a.player || a.bSolid || a.bShootable) || a.bNoBlockmap || a is "AjarThenTarget") continue;
			if (!InLeaf(a, k)) continue;
			if (!a.player && a.bIsMonster && a.health > 0 && !leafAfter[k]
				&& SendHome(a, String.Format("at (%.0f,%.0f) in a leaf coming down (%.0f,%.0f)", a.pos.x, a.pos.y, leaf[k].centerspot.x, leaf[k].centerspot.y))) continue;
			held = true;
		}
		return held;
	}

	// --- fire doors heard, and their release buttons (2026-11-29; PLAN.md "MAP25: fire doors that show they can be
	// shut") ---------------------------------------------------------------------------------------------------
	// Every fire door's leaf at both times (NOW: user_fire; THEN: user_firethen, the cause's tid) is heard from its
	// own place as it moves, whatever moves it (its cause THEN, the leak NOW): Doom II's door opening as it starts up,
	// its door closing as it starts down, a thud (the platform's stop) as it lands shut. Not at the first tic's snap
	// to the start; a leaf held while someone stands under it is not heard again when it goes on. A leaf moved by
	// its Doom door (Door_Raise NOW, ceilingdata) is Doom's own and plays Doom's sound sequence, not these.
	// A release button (ajarthen.Times.release: a line with user_lampopen and user_lampshut, THEN, Thing_Activate
	// on the cause's tid) shows its lamp by the cause's setting each tic (green open, red shut), and clicks (the
	// switch's sound) at its place when it is used. Counted for the tests (as AjarClassic.musicChanges).
	Array<Sector> fsSec;
	Array<int> fsWhen, fsDir;
	Array<double> fsZ;
	Array<bool> fsOwned;
	Array<Actor> fsEmit;
	Array<Line> btnLine;
	Array<AjarThenCause> btnCause;
	Array<int> btnOpen, btnShut;
	Array<Actor> btnEmit;
	int nowOpens, nowCloses, nowThuds, thenOpens, thenCloses, thenThuds, clicks;      // (the tests)
	int afterSounds;               // (the tests) a leaf AFTER's sounds (fsWhen 2), apart from NOW's (2026-12-03)

	void FireSetup()
	{
		for (int i = 0; i < level.sectors.Size(); i++)
		{
			Sector s = level.sectors[i];
			int when = s.GetUDMFInt('user_fire') ? 0 : s.GetUDMFInt('user_firethen') ? 1 : -1;
			if (when < 0) continue;
			if (when == 0 && self.when && self.when.TimeOf(s.centerspot) == AjarThen.T_AFTER) when = 2;
			double f = s.floorplane.ZAtPoint(s.centerspot);
			fsSec.Push(s); fsWhen.Push(when); fsDir.Push(0); fsOwned.Push(false);
			fsZ.Push(s.ceilingplane.ZAtPoint(s.centerspot));
			fsEmit.Push(Actor.Spawn("AjarFireSound", (s.centerspot, f + 56)));
		}
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line ln = level.lines[i];
			string o = ln.GetUDMFString('user_lampopen');
			if (o == "") continue;
			btnLine.Push(ln);
			btnCause.Push(th.FindCause(ln.args[0]));
			btnOpen.Push(Tex(o));
			btnShut.Push(Tex(ln.GetUDMFString('user_lampshut')));
			Vector2 mid = (ln.v1.p + ln.v2.p) / 2;
			Sector fs = ln.frontsector;
			btnEmit.Push(Actor.Spawn("AjarFireSound", (mid, (fs ? fs.floorplane.ZAtPoint(mid) : 0) + 48)));
		}
		Lamps();
	}

	static const string SND[] = { "doors/dr1_open", "doors/dr1_clos", "plats/pt1_stop" };
	void FireSound(int i, int kind)
	{
		if (fsEmit[i]) fsEmit[i].A_StartSound(SND[kind], kind == 2 ? CHAN_AUTO : CHAN_BODY, CHANF_DEFAULT, 1.0, ATTN_NORM);
		if (fsWhen[i] == 2) afterSounds++;
		else if (fsWhen[i] == 0) { if (kind == 0) nowOpens++; else if (kind == 1) nowCloses++; else nowThuds++; }
		else { if (kind == 0) thenOpens++; else if (kind == 1) thenCloses++; else thenThuds++; }
		if (Testing()) Console.Printf("AJARTEST info fire door sound %s %s at t=%d (%.0f,%.0f)", fsWhen[i] == 2 ? "AFTER" : fsWhen[i] ? "THEN" : "NOW", SND[kind], level.maptime, fsSec[i].centerspot.x, fsSec[i].centerspot.y);
	}

	void FireSounds()
	{
		for (int i = 0; i < fsSec.Size(); i++)
		{
			Sector s = fsSec[i];
			double z = s.ceilingplane.ZAtPoint(s.centerspot), f = s.floorplane.ZAtPoint(s.centerspot);
			double dz = z - fsZ[i];
			fsZ[i] = z;
			if (s.ceilingdata) { fsOwned[i] = true; fsDir[i] = 0; continue; }     // Doom's door: its own sequence
			if (fsOwned[i]) { if (abs(dz) < 0.001) fsOwned[i] = false; continue; }  // (the tic it ends)
			if (dz > 0.001)
			{
				if (fsDir[i] != 1) FireSound(i, 0);
				fsDir[i] = 1;
			}
			else if (dz < -0.001)
			{
				if (fsDir[i] != -1) FireSound(i, 1);
				fsDir[i] = -1;
			}
			else if (fsDir[i] == 1) fsDir[i] = 0;
			if (fsDir[i] == -1 && z <= f + 0.01) { FireSound(i, 2); fsDir[i] = 0; }
		}
	}

	void Lamps()
	{
		for (int i = 0; i < btnLine.Size(); i++)
		{
			let c = btnCause[i];
			if (!c) continue;
			TextureID want = texs[c.setting == 1 ? btnOpen[i] : btnShut[i]].id;
			Side sd = btnLine[i].sidedef[0];
			if (sd.GetTexture(Side.mid) != want) sd.SetTexture(Side.mid, want);
		}
	}
	// the button's lamp now: 1 open (green), 0 shut (red), -1 neither (the tests)
	int LampOf(Line ln)
	{
		for (int i = 0; i < btnLine.Size(); i++)
		{
			if (btnLine[i] != ln) continue;
			TextureID t = ln.sidedef[0].GetTexture(Side.mid);
			return t == texs[btnOpen[i]].id ? 1 : t == texs[btnShut[i]].id ? 0 : -1;
		}
		return -1;
	}

	override void WorldLineActivated(WorldEvent e)
	{
		if (!ready || !e.ActivatedLine) return;
		for (int i = 0; i < btnLine.Size(); i++)
		{
			if (btnLine[i] != e.ActivatedLine) continue;
			if (btnEmit[i]) btnEmit[i].A_StartSound("switches/normbutn", CHAN_AUTO, CHANF_DEFAULT, 1.0, ATTN_NORM);
			clicks++;
		}
	}

	// --- each tic -----------------------------------------------------------------------------------------------
	override void WorldTick()
	{
		if (!ready)
		{
			th = AjarThenHandler.Get();
			if (!th || !th.ready) return;
			Setup();
			return;
		}
		double t0 = MSTimeF();
		int now = Compute();
		bool flip = now != taken;
		if (flip) Flip(now);
		FireDoors();
		MoveLeaves();
		FireSounds();
		Lamps();
		for (int i = 0; i < tenants.Size(); i++) { if (Waiting(i)) Back(i); Drops(i); }
		for (int j = 0; j < strangers.Size(); j++) if (sAway[j]) StrangerBack(j);
		if (flip) return;
		double t = MSTimeF() - t0;
		tickMs += t; tickMax = max(tickMax, t); ticks++;
	}
}
