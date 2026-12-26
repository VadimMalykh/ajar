// MAP25 MODE=68, the fought walk (foughtwalk.zs; PLAN.md, "The fought walk and the count: MAP25"; tools/fought.sh MAP25 68 <out>).
// MODE=1's way (map25.zs WayThrough, ledger25.zs Experiment, half25.zs AfterHalf) with the monsters in, no god mode and nobody
// held still, every leg on foot: MODE=1 sets him down before each door. A test only: nothing here runs in play. MODE=1 to 40 are
// untouched (WorldTick leaves for FoughtTick before any of theirs).
//
// The ops (FoWay) are MODE=1's stages in its order, with its checks by their names, asked where he has walked to. An op writes
// down errands; FoFeet does them one after the other, and until they are done, and while the hand holds the walk, the ops' clock
// stands (as MAP19's MODE=66). The level is points on foot and ways between them; the building stands three times (NOW, THEN,
// AFTER), so a point is written once and laid at each time it is at. The shortest way is looked for from where he is.
// What MODE=1 has not and this walks: the whole way south from Entryway AFTER (its hall, the ledge's lift), the spine at every
// time from end to end, the seventeen fire doors shut THEN one by one by their own USE.
// It wants build/ajar-classic.pk3 (Entryway in the level), as Vadim plays it.
extend class OpenDoorTest
{
	// a point: name, NOW's x and y, the times it is at (n NOW, t THEN, a AFTER; x the theatre THEN, where it lies)
	static const string FO_POINTS[] = {
		// the hall; the corridor's eight stretches, a point before and behind each fire door
		"h0 -1200 -7000 nta", "h1 -1200 -6736 nta", "hw -1552 -7240 nta", "f101 -1552 -7400 nt", "clk -1552 -7296 n", "bl -1552 -7296 a", "hl -624 -7056 t",
		"A0 -1200 -6600 nta", "aE -1200 -6080 nta", "aO -1200 -6016 t", "A2 -1200 -5564 nta", "B0 -1200 -5424 nta", "B1 -1200 -4272 nta", "C0 -1056 -4272 nta", "cE -592 -4272 nta", "C2 -256 -4272 nta",
		"D0 -112 -4272 nta", "dW 352 -4272 nta", "D2 1200 -4272 nta", "E0 1200 -4136 nta", "eW 1200 -3440 nta", "E1 1200 -2588 nta", "F0 1200 -2448 nta", "fE 1200 -1952 nta", "F1 1200 -912 nta",
		"G0 1056 -912 nta", "gS 652 -912 nta", "gN 352 -912 nta", "G3 -96 -912 nta", "H0 -96 -776 nta", "hR -96 -368 nta", "H2 -96 260 nta",
		// the dispensary; the strongroom's wing; the stair wing and the floor above; the north stair; the specimen room; the stores
		"wA -1344 -6080 n", "blue -1804 -6080 n", "e2 -592 -4424 n", "sd -592 -4944 n", "sr -592 -5064 n", "red -592 -5104 n",
		"w3 352 -4128 nt", "wf 40 -4144 nt", "ws -96 -4144 nt", "wh -96 -3552 nt", "u1 -96 -3412 n", "u1n -96 -3056 n", "u2 -96 -2920 n", "u2n -96 -2564 n", "u3 -96 -2428 n", "yel -96 -2100 n", "u3n -96 -2072 n",
		"u4 -96 -1936 n", "u4n -96 -1580 n", "n0 -96 -1444 n", "n1 -96 -1056 n", "n2 352 -1064 n",
		"eD -1056 -6016 t", "f115 -448 -6016 nt", "e1 -480 -6016 n", "skull -704 -5948 n",
		"s0 652 -768 n", "s1 652 -160 n", "s2 652 -24 n", "key 652 176 n",
		// THEN: the lodge, the turnstile, the trials room; the theatre (its own coordinates)
		"l0 -480 -7056 t", "l1 -240 -7200 t", "r0 20 -7200 t", "r1 320 -7180 t", "pA 320 -7064 t", "gt 800 -7328 t", "r2 720 -7180 t",
		"bo 9664 500 x", "ye 9596 512 x", "hk 9712 412 x", "f145 9560 448 x", "go 10016 716 x", "g1 10120 448 x", "st 10440 448 x", "s2 10480 448 x", "s3 10368 860 x", "fo 10368 1200 x", "fw 9984 1600 x", "of 9984 1800 x", "pB 9984 1920 x",
		// THEN: where each fire door is shut from (the door's cause)
		"z81 -96 -3528 t", "z73 352 -4240 t", "z88 352 1964 t", "z77 652 -888 t", "z78 352 -936 t", "z76 1224 -1952 t", "z75 1224 -3440 t", "z74 1224 -4272 t", "z72 -592 -4296 t", "z71 -1224 -6080 t",
		"z62 -1200 -5448 t", "z63 -1080 -4272 t", "z64 -136 -4272 t", "z65 1200 -4152 t", "z66 1200 -2472 t", "z67 1080 -912 t", "z68 -96 -792 t",
		// north of D9: the vestibule's steps, the throat, Entryway (THEN the anteroom), the neck, the passage, the machine hall, the night room
		"V0 -96 404 ta", "V1 -96 560 ta", "V2 -96 684 ta", "an -96 800 t", "lg -96 780 a", "ld -96 868 a", "sh -96 1000 a", "gd -64 1330 a", "gc -64 1600 a", "nk 352 1640 ta",
		"p0 352 1768 ta", "p1 352 1792 ta", "m0 704 1792 ta", "m1 720 1700 ta", "m2 900 1632 ta", "mf 1152 1668 ta", "desk 1152 1608 t", "p2 352 1824 ta", "p3 352 1920 ta", "dn 352 1956 ta", "n0 352 2072 a", "nr 352 2144 a", "f177 468 2144 a" };
	// a way: from, to, its kind, its times ("-": the points are named with theirs). Kinds: "." both ways; "d" a door across it,
	// opened by USE where it is shut; "v" that way only, a drop; "s" up only while W3's stair is whole; "e" with empty hands only;
	// "l" by the ledge's lift; "r" the ledge ridden up first; "cA" through a frame or a portal, heading A, while it leads there
	static const string FO_WAYS[] = {
		"h0 h1 . nta", "h0 hw . nta", "hw clk . n", "clk f101 . n", "hw f101 . nt", "hw bl . a", "h0 hl . t", "hw hl . t",
		"h1 A0 d nta", "A0 aE . nta", "aE A2 . nta", "A2 B0 d nta", "B0 B1 . nta", "B1 C0 d nta", "C0 cE . nta", "cE C2 . nta", "C2 D0 d nta", "D0 dW . nta", "dW D2 . nta", "D2 E0 d nta", "E0 eW . nta", "eW E1 . nta",
		"E1 F0 d nta", "F0 fE . nta", "fE F1 . nta", "F1 G0 d nta", "G0 gS . nta", "gS gN . nta", "gN G3 . nta", "G3 H0 d nta", "H0 hR . nta", "hR H2 . nta", "H2 V0 d ta",
		"aE wA d n", "wA blue . n", "cE e2 d n", "e2 sd . n", "sd sr d n", "sr red . n", "gS s0 d n", "s0 s1 . n", "s1 s2 d n", "s2 key . n", "e1 skull . n", "e1 f115 . n",
		"dW w3 d nt", "w3 wf . nt", "wf ws . nt", "ws wh s nt", "wh u1 d n", "u1 u1n . n", "u1n u2 d n", "u2 u2n . n", "u2n u3 d n", "u3 yel . n", "yel u3n . n", "u3n u4 d n", "u4 u4n . n", "u4n n0 d n", "n0 n1 . n", "n1 n2 v n", "n2 gN d n",
		"aE aO . t", "aO A2 . t", "aO eD . t", "eD f115 . t",
		"hl l0 . t", "l0 l1 . t", "l1 r0 e t", "r0 r1 . t", "r1 pA . t", "r1 r2 . t", "r2 gt . t",
		"bo hk . x", "bo f145 . x", "bo ye . x", "ye f145 . x", "hk f145 . x", "go g1 . x", "g1 st v x", "st s2 . x", "s2 s3 . x", "s3 fo . x", "fo fw . x", "fw of . x", "of pB . x",
		"wh z81 . t", "dW z73 . t", "dn z88 . t", "gS z77 . t", "gN z78 . t", "fE z76 . t", "eW z75 . t", "D2 z74 . t", "cE z72 . t", "aE z71 . t", "B0 z62 . t", "C0 z63 . t", "D0 z64 . t", "E0 z65 . t", "F0 z66 . t", "G0 z67 . t", "H0 z68 . t",
		"V0 V1 . ta", "V1 V2 . ta", "V2 an . t", "an nk . t", "V2 lg . a", "lg V2 r a", "lg ld v a", "ld lg l a", "ld sh . a", "sh gd . a", "gd gc . a", "gc nk . a", "nk p0 d ta", "p0 p1 . ta", "p1 m0 . ta", "m0 m1 . ta", "m1 m2 . ta", "m2 mf . ta", "m2 desk . t", "desk mf . t",
		"p1 p2 . ta", "p2 p3 d ta", "p3 dn . ta", "dn n0 d a", "n0 nr . a", "nr f177 . a",
		"n.f101 t.f101 c270 -", "t.f101 n.f101 c270 -", "n.hR n.e1 c0 -", "n.f115 n.hR c0 -", "t.pA x.bo c90 -", "x.f145 x.go c180 -", "x.pB t.gt c90 -", "t.mf a.mf c90 -", "a.mf t.mf c90 -" };
	Array<string> foName;
	Array<double> foX, foY;
	Array<int> foA, foB, foHead;
	Array<string> foKind;
	int FoPoint(string n)
	{
		int i = foName.Find(n);
		if (i == foName.Size()) { Info("no point " .. n); return 0; }
		return i;
	}
	void FoWayOn(string a, string b, string kind)
	{
		foA.Push(FoPoint(a)); foB.Push(FoPoint(b));
		foKind.Push(kind.Left(1));
		foHead.Push(kind.Length() > 1 ? kind.Mid(1).ToInt() : 0);
	}
	void FoReadWays()
	{
		for (int i = 0; i < FO_POINTS.Size(); i++)
		{
			Array<string> w;
			FO_POINTS[i].Split(w, " ");
			for (int k = 0; k < w[3].Length(); k++)
			{
				string t = w[3].Mid(k, 1);
				foName.Push(t .. "." .. w[0]);
				foX.Push(w[1].ToDouble() + (t == "t" ? OFF : t == "a" ? AX : 0));
				foY.Push(w[2].ToDouble());
			}
		}
		for (int i = 0; i < FO_WAYS.Size(); i++)
		{
			Array<string> w;
			FO_WAYS[i].Split(w, " ");
			if (w[3] == "-") { FoWayOn(w[0], w[1], w[2]); continue; }
			for (int k = 0; k < w[3].Length(); k++) { string t = w[3].Mid(k, 1) .. "."; FoWayOn(t .. w[0], t .. w[1], w[2]); }
		}
	}
	Vector2 FoAt(int p) { return (foX[p], foY[p]); }
	// the least opening on the straight way from a to b (a door's leaf, wherever it stands)
	double FoGap(Vector2 a, Vector2 b)
	{
		double o = 1e6, len = max(1, (b - a).Length());
		for (double s = 0; s <= len; s += 8)
		{
			Vector2 p = a + (b - a) * (s / len);
			Sector c = level.PointInSector(p);
			o = min(o, c.ceilingplane.ZatPoint(p) - c.floorplane.ZatPoint(p));
		}
		return o;
	}
	// does the frame or portal at the way's beginning lead to its end now?
	bool FoLeads(int w)
	{
		string a = foName[foA[w]];
		if (a == "n.f101" || a == "t.f101") return clocked.frame && clocked.frame == F(101);
		if (a == "n.hR" || a == "n.f115") return red.frame && red.frame == F(135);
		if (a == "t.mf" || a == "a.mf") return clocked.frame && clocked.frame == F(170);
		if (a == "x.f145") return AjarTheatre.YellowHung();
		return true;
	}
	bool FoCanGo(int w, bool back)
	{
		string t = foKind[w];
		if (t == "c") return !back && FoLeads(w);
		if (t == "v" || t == "l" || t == "r") return !back;
		if (t == "e") return !h.carried;
		if (t == "s" && !back) { double x = foX[foA[w]]; return FZ(x, -3730) > 200 && FZ(x, -4112) >= 0; }
		return true;
	}
	double FoLong(int w)
	{
		if (foKind[w] == "c") return 100;
		double l = (FoAt(foA[w]) - FoAt(foB[w])).Length();
		return foName[foB[w]] == "n.u1" ? l + 3000 : l;       // (not up W3's stair to save a corner)
	}
	// is the straight way from him to p free (no wall, no step, no door's line in it)? `drops`: also over an edge (as MAP19's)
	bool FoClear(PlayerPawn mo, Vector2 p, bool drops)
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
	Array<int> foTo;                   // the points still to come, the next one last
	int foFrom;                        // the point last passed (-1: none yet)
	bool FoFind(PlayerPawn mo, int goal)
	{
		foTo.Clear();
		int n = foName.Size();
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
			for (int w = 0; w < foA.Size(); w++)
			{
				int o = foB[w] == u && FoCanGo(w, false) ? foA[w] : foA[w] == u && FoCanGo(w, true) ? foB[w] : -1;
				if (o < 0) continue;
				double l = far[u] + FoLong(w);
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
					double q = (FoAt(i) - mo.pos.xy).Length();
					if (q <= 1300 && far[i] + q < bl) { bl = far[i] + q; b = i; }
				}
				if (b < 0) break;
				no.Push(b);
				if (!FoClear(mo, FoAt(b), pass == 1)) continue;
				Array<int> way;
				for (int i = b; i >= 0; i = on[i]) way.Push(i);
				for (int i = way.Size() - 1; i >= 0; i--) foTo.Push(way[i]);
				foFrom = -1;
				return true;
			}
		}
		return false;
	}

	enum EFoErrand { FO_GO, FO_TAKE, FO_HANG, FO_SHUT, FO_DESK }
	Array<int> foErr, foArg;
	Array<double> foAng;
	Array<string> foErrAt;
	Array<AjarDoor> foDoor;
	void FoAdd(int kind, string at, double ang = 0, int arg = 0, AjarDoor d = null) { foErr.Push(kind); foErrAt.Push(at); foAng.Push(ang); foArg.Push(arg); foDoor.Push(d); }
	void Foot(string at) { FoAdd(FO_GO, at); }
	void Fetch(AjarDoor d, string at, double ang) { FoAdd(FO_TAKE, at, ang, 0, d); }
	void Bring(AjarDoor d, int frame, string at, double ang) { FoAdd(FO_HANG, at, ang, frame, d); }
	void ShutThen(int tid, double ang) { FoAdd(FO_SHUT, "t.z" .. tid, ang, tid); }

	int foErrTic, foTries, foAnew, foPressed, foBestAt, foNoLeg, foGaveUp;
	double foBest;
	void FoNextErrand()
	{
		foErr.Delete(0); foErrAt.Delete(0); foAng.Delete(0); foArg.Delete(0); foDoor.Delete(0);
		foTo.Clear();
		foErrTic = 0;
	}
	void FoSteer(PlayerPawn mo, double ang, int f)
	{
		mo.angle = ang;
		mo.pitch = 0;
		mo.player.cmd.forwardmove = f;
		mo.player.cmd.sidemove = 0;
		mo.player.cmd.buttons = 0;
		mo.HandleMovement();
		mo.player.cmd.forwardmove = 0;
	}
	void FoPress(PlayerPawn mo)
	{
		mo.player.usedown = false;
		mo.player.cmd.buttons = BT_USE;
		mo.CheckUse();
		mo.player.cmd.buttons = 0;
		foPressed = level.maptime;
	}
	int FoWayOf(int a, int b, out bool back)
	{
		back = false;
		for (int w = 0; w < foA.Size(); w++) if (foA[w] == a && foB[w] == b && FoCanGo(w, false)) return w;
		back = true;
		for (int w = 0; w < foA.Size(); w++) if (foA[w] == b && foB[w] == a && FoCanGo(w, true)) return w;
		return -1;
	}
	int foDoorTics;                    // tics before a shut door on this piece of the way
	// a tic toward the next point of the leg; true: there (the last one: at rest)
	bool FoOnward(PlayerPawn mo, int p, bool last)
	{
		Vector2 to = FoAt(p), d = to - mo.pos.xy;
		double l = d.Length();
		bool back;
		int w = foFrom >= 0 ? FoWayOf(foFrom, p, back) : -1;
		string kind = w >= 0 ? foKind[w] : ".";
		if (kind == "c" && l > 400)
		{
			// up to the frame and through it, held to its middle
			Vector2 a = FoAt(foFrom), f = Actor.AngleToVector(foHead[w]), q = mo.pos.xy - a;
			foBestAt++;
			Vector2 aim = a + f * ((q dot f) + 48) - mo.pos.xy;
			FoSteer(mo, q.Length() < 150 ? VectorAngle(aim.x, aim.y) : foHead[w], WALKKEY);
			return false;
		}
		if (kind == "d" && FoGap(mo.pos.xy, to) < 56 || kind == "l" && FZ(to.x, to.y) - mo.pos.z > 24)
		{
			// a shut door, the lift up: up to it, USE, and wait
			if (++foDoorTics > 700) foBestAt = 999;
			bool stands = foDoorTics > 6 && mo.vel.xy.Length() < 0.6;
			FoSteer(mo, VectorAngle(d.x, d.y), stands ? 0 : WALKKEY / 2);
			if (stands && level.maptime - foPressed > 40) FoPress(mo);
			return false;
		}
		if (kind == "r" && FZ(to.x, to.y) - mo.pos.z > 24) { if (++foDoorTics > 700) foBestAt = 999; return false; }       // (riding up)
		if (l < foBest - 4) { foBest = l; foBestAt = 0; }
		else foBestAt++;
		if (l < 8 && (!last || mo.vel.xy.Length() < 1.5) || !last && l < 14) return true;
		if (AjarFoughtWalk.Get().Round(mo, to)) return false;
		double along = l > 0.01 ? (mo.vel.xy dot d) / l : 0;
		FoSteer(mo, l > 2 ? VectorAngle(d.x, d.y) : mo.angle, last && l < along * 10 + 4 ? (along > 0.5 ? -WALKKEY : 0) : WALKKEY);
		return false;
	}
	// a tic of the way to a point by name; 1 there, -1 given up
	int FoGo(PlayerPawn mo, string at)
	{
		int goal = FoPoint(at);
		if (!foTo.Size())
		{
			if ((FoAt(goal) - mo.pos.xy).Length() < 10 && abs(FloorAt(FoAt(goal)) - mo.pos.z) < 32) return 1;
			foBest = 1e9; foBestAt = foDoorTics = 0;
			if (!FoFind(mo, goal))
			{
				if (foNoLeg++ % 350 == 0) Info(String.Format("no way to %s from %s, carrying %s", at, Where(mo), h.carried ? h.carried.Label() .. "" : "nothing"));
				return foNoLeg > 350 ? -1 : 0;
			}
			foNoLeg = 0;
		}
		int n = foTo.Size() - 1;
		if (FoOnward(mo, foTo[n], n == 0)) { foFrom = foTo[n]; foTo.Pop(); foBest = 1e9; foBestAt = foDoorTics = 0; return n == 0 ? 1 : 0; }
		if (foBestAt <= 140) return 0;
		if (foAnew++ < 6) { Info(String.Format("no nearer to %s on the way to %s, %s: anew", foName[foTo[n]], at, Where(mo))); foTo.Clear(); return 0; }
		Info(String.Format("given up toward %s on the way to %s, %s", foName[foTo[n]], at, Where(mo)));
		foGaveUp++;
		return -1;
	}
	bool FoDid()
	{
		int k = foErr[0];
		if (k == FO_TAKE) return h.carried == foDoor[0];
		if (k == FO_HANG) return foDoor[0].frame && foDoor[0].frame == F(foArg[0]);
		if (k == FO_SHUT) return Setting(foArg[0]) == 0;
		if (k == FO_DESK) { let lg = AjarLedger.Get(); return lg && lg.keysTurned; }
		return false;
	}
	// a tic of the errands; false: none left, the ops' clock goes on
	bool FoFeet(PlayerPawn mo)
	{
		if (!foErr.Size()) return false;
		if (!foErrTic++) { foTries = foAnew = foNoLeg = 0; foPressed = -999; }
		if (foErr[0] != FO_GO && FoDid()) { FoNextErrand(); return true; }
		if (foErr[0] != FO_GO && level.maptime - foPressed < 12) return true;
		int there = FoGo(mo, foErrAt[0]);
		if (!there) return true;
		if (there < 0 || foErr[0] == FO_GO) { FoNextErrand(); return true; }
		mo.angle = foAng[0];
		mo.pitch = 0;
		if (++foTries > 8) { Info(String.Format("USE did nothing at %s, %s; said \"%s\"", foErrAt[0], Where(mo), h.said)); FoNextErrand(); return true; }
		FoPress(mo);
		return true;
	}

	// --- where he is, for the hand's rows ------------------------------------------------------------------------------------
	static const string FO_AREA[] = { "the spine A", "the spine B", "the spine C", "the spine D", "the spine E", "the spine F", "the spine G", "the spine H",
		"the hall", "the lodge", "the dispensary", "the specimen room", "the strongroom's wing", "the stair wing", "the reading rooms", "the laboratories", "the canteen", "the stores", "the north stair", "the floor above",
		"the vestibule", "the machine hall", "the passage", "Entryway" };
	static const int FO_BOX[] = {        // NOW's x and y, the area; the first that holds him
		-160, -3488, -32, -1376, 19,  -512, -3400, -160, -1600, 19,
		-1840, -7472, -552, -6664, 8,  -552, -7472, -144, -6640, 9,
		-2128, -6432, -1272, -5728, 10,  -1128, -6304, -384, -5728, 11,  -1040, -5296, -128, -4344, 12,  -160, -4200, 736, -3424, 13,  1272, -4752, 2256, -3808, 14,  1272, -3712, 2192, -3168, 15,
		1272, -2360, 2256, -1528, 16,  284, -840, 1036, 236, 17,  -160, -1376, 688, -984, 18,  -16, -1792, 688, -984, 18,
		-1680, -6664, -784, -5496, 0,  -1680, -5496, -784, -4200, 1,  -1128, -4400, -184, -3840, 2,  -184, -4700, 1264, -4200, 3,  1128, -4200, 1640, -2520, 4,  1128, -2520, 1640, -840, 5,  -160, -984, 1136, -840, 6,  -16, -840, 256, -480, 6,
		-512, -840, 256, 328, 7,  -160, 328, -32, 704, 20,  400, 1376, 2000, 2200, 21,  160, 1696, 640, 2304, 22,  -1300, 200, 1300, 1696, 23 };
	string FoArea(Actor mo)
	{
		if (mo.pos.x > 9000) return "the theatre THEN";
		int t = th.when.TimeOf(mo.pos.xy);
		double x = mo.pos.x - (t == AjarThen.T_THEN ? OFF : t == AjarThen.T_AFTER ? AX : 0), y = mo.pos.y;
		string s = t == AjarThen.T_THEN ? " THEN" : t == AjarThen.T_AFTER ? " AFTER" : " NOW";
		for (int i = 0; i < FO_BOX.Size(); i += 5) if (x >= FO_BOX[i] && y >= FO_BOX[i + 1] && x <= FO_BOX[i + 2] && y <= FO_BOX[i + 3]) return FO_AREA[FO_BOX[i + 4]] .. s;
		return "elsewhere" .. s;
	}

	// what came THEN after him: each monster of AFTER's or NOW's first seen alive THEN (THEN has none placed)
	Array<Actor> foThen;
	int foThenAt;
	void FoCameThen()
	{
		if (level.maptime < foThenAt + 5) return;
		foThenAt = level.maptime;
		let fw = AjarFoughtWalk.Get();
		for (int i = 0; i < fw.mon.Size(); i++)
		{
			Actor a = fw.mon[i];
			if (!a || a.health <= 0 || a.bDormant || !th.when.InThen(a.pos.xy) || foThen.Find(a) < foThen.Size() || lk.RegionOf(level.PointInSector(a.pos.xy)) > 0) continue;
			foThen.Push(a);
			Info(String.Format("came THEN: %s at (%.0f,%.0f), health %d; step %d", a.GetClassName(), a.pos.x, a.pos.y, a.health, foPc));
		}
	}

	// --- the tic ---------------------------------------------------------------------------------------------------------------
	int foTic, foPc, foLast, foOpT, foK, foMaxTaken;
	bool foStepped, foD1Shut;
	bool Op() { bool me = foK == foPc && !foStepped; foK++; return me; }
	void Next() { foPc++; foStepped = true; }
	void FoughtTick(PlayerPawn mo)
	{
		foTic++;
		if (foTic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			h.keepAmbushers = true;
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.IsShadow()) shadow = d;
				else if (d.IsClocked()) clocked = d;
				else if (d.args[1] == 1) red = d;
				else if (d.args[1] == 2) blue = d;
				else if (d.args[1] == 3) green = d;
			}
			foLast = -1;
			FoReadWays();
		}
		if (foTic < 3) return;
		BlueWatch();
		let fw = AjarFoughtWalk.Get();
		if (fw.over) return;
		fw.area = FoArea(mo);
		bool holds = fw.Holds(mo, String.Format("step %d, %s", foPc, fw.area));
		FoCameThen();
		if (holds || FoFeet(mo)) return;
		if (foPc != foLast) { foLast = foPc; foOpT = 0; }
		else foOpT++;
		foK = 0;
		foStepped = false;
		FoWay(mo);
	}
	bool FoIn(Actor mo, string at, double tol = 24) { return (FoAt(FoPoint(at)) - mo.pos.xy).Length() < tol; }

	// the ops: MODE=1's stages and checks
	void FoWay(PlayerPawn mo)
	{
		let lg = AjarLedger.Get();
		if (Op())
		{
			Check("foClassicLoaded", AjarClassic.PieceAt((-96 + AX, 800)) == 2, "(MODE=68 needs build/ajar-classic.pk3)");
			Check("startTaken", !Taken(HALL) && !Taken(LODGE) && !Taken(E1) && Taken(RA) && Taken(RH) && Taken(W3) && Taken(NIGHT) && Taken(SRC), Taking());
			Check("startD1ShutThen", Setting(61) == 0 && Setting(62) == 1 && Setting(69) == 1);
			Fetch(clocked, "n.clk", 270); Bring(clocked, 101, "n.f101", 270);
			Next();
		}
		// 1. the clocked door in the hall's 101; THEN the white corridor to its far end and back
		if (Op()) { Check("s1ClockedIn101", clocked.frame == F(101) && shadow.frame == F(121), Said()); Foot("t.h0"); Next(); }
		if (Op()) { Check("s1IntoThen", InThen(mo) && FoIn(mo, "t.h0"), Where(mo)); Foot("t.H2"); Next(); }
		if (Op())
		{
			bool open = true;
			for (int tid = 62; tid <= 69; tid++) if (Setting(tid) != 1) open = false;
			Check("s1CorridorOpenThen", open, Where(mo));
			Check("s1FarEndThen", InThen(mo) && FoIn(mo, "t.H2"), Where(mo));
			Check("s1D1ShutItself", Setting(61) == 0 && !Taken(HALL) && Near(CZ(OFF - 1200, -6664), 0), Taking() .. String.Format(" leaf %.0f", CZ(OFF - 1200, -6664)));
			Foot("n.h0");
			Next();
		}
		// 2. NOW: D1 by USE, the dispensary: the blue card
		if (Op()) { Check("s1BackNow", !InThen(mo) && FoIn(mo, "n.h0"), Where(mo)); Foot("n.aE"); Next(); }
		if (Op()) { Check("s2ThroughD1", RegionAt(mo) == RA, Where(mo)); Foot("n.blue"); Next(); }
		if (Op()) { Check("s2BlueCard", HasKey(mo, "BlueCard"), Where(mo)); Foot("n.sr"); Next(); }
		// 3. the strongroom behind its Doom door: RED
		if (Op()) { Check("s3InStrongroom", mo.pos.y < -5024 && RegionAt(mo) == E2, Where(mo)); Fetch(red, "n.red", 270); Next(); }
		if (Op()) { Check("s3CarryingRed", h.carried == red, Said()); Foot("t.h0"); Next(); }
		// 4. THEN DU1 at the stair's head and FW3 shut; NOW up W3's stair to the yellow card
		if (Op()) { Check("s4ThenWithRed", InThen(mo) && h.carried == red, Where(mo)); ShutThen(81, 90); Next(); }
		if (Op()) { Check("s4DU1Shut", Setting(81) == 0, String.Format("DU1 %d", Setting(81))); ShutThen(73, 90); Next(); }
		if (Op()) { Check("s4FW3Shut", Setting(73) == 0, String.Format("FW3 %d", Setting(73))); Foot("n.h0"); Next(); }
		if (Op())
		{
			Check("s4W3Untaken", !Taken(W3) && Taken(U3) && Taken(U1), Taking());
			Check("s4StairWhole", FZ(-96, -3730) == 208 && FZ(-96, -4112) == 16, String.Format("steps %.1f %.1f", FZ(-96, -4112), FZ(-96, -3730)));
			Foot("n.wh");
			Next();
		}
		if (Op()) { Check("s4UpTheStair", mo.pos.z == 256 && FoIn(mo, "n.wh"), Where(mo)); Foot("n.u1"); Next(); }
		if (Op()) { Check("s4InU1", RegionAt(mo) == U1, Where(mo)); Foot("n.yel"); Next(); }
		if (Op()) { Check("s4YellowCard", HasKey(mo, "YellowCard"), Where(mo)); Foot("n.n2"); Next(); }
		// 5. down the north stair; RED hung THEN in E1's 115 (135); NOW from H through RED's far side: the red skull
		if (Op()) { Check("s5DownTheNorthStair", RegionAt(mo) == NS && mo.pos.z == 0, Where(mo)); Bring(red, 135, "t.f115", 0); Next(); }
		if (Op()) { Check("s5RedHungThenInE1", red.frame == F(135), Said()); Foot("n.h0"); Next(); }
		if (Op())
		{
			AjarDoor old = F(115).door;
			Check("s5OldRedNow", old && old.IsOld() && old.oldOf == red, Said());
			Check("s5E1Taken", Taken(E1), Taking());
			Foot("n.e1");
			Next();
		}
		if (Op()) { Check("s5InE1", RegionAt(mo) == E1 && !InThen(mo), Where(mo)); Foot("n.skull"); Next(); }
		if (Op()) { Check("s5RedSkull", HasKey(mo, "RedSkull"), Where(mo)); Foot("n.hR"); Next(); }
		if (Op()) { Check("s5BackInH", RegionAt(mo) == RH, Where(mo)); Foot("t.h0"); Next(); }
		// 5b. the trip to the theatre THEN, hands empty: the machine's second key
		if (Op()) { Check("s5bDoorsThenOpen", GateOpen() && ShutterDown() && InThen(mo), MachineState()); Foot("t.r0"); Next(); }
		if (Op()) { Check("thThroughTheTurnstile", AjarTheatreTrip.InTrials(self, mo) && !h.carried, Where(mo)); Foot("x.bo"); Next(); }
		if (Op()) { Check("thDownIntoTheBooth", AjarTheatre.InBooth(mo) && mo.pos.z == 224, Where(mo)); Foot("x.hk"); Next(); }
		if (Op()) { Check("thHallKeyTaken", mo.FindInventory("AjarHallKey") != null, Where(mo)); Fetch(AjarTheatre.Yellow(), "x.ye", VectorAngle(9544 - 9596, 536 - 512)); Next(); }
		if (Op()) { Check("thCarryingYellow", h.carried == AjarTheatre.Yellow(), Said()); Bring(AjarTheatre.Yellow(), 145, "x.f145", 180); Next(); }
		if (Op()) { Check("thYellowHung", AjarTheatre.YellowHung() && !h.carried, Said()); Foot("x.go"); Next(); }
		if (Op()) { Check("thOutIntoTheGods", AjarTheatre.InGods(mo), Where(mo)); Foot("x.st"); Next(); }
		if (Op()) { Check("thDropToTheStalls", AjarTheatreTrip.Inside(mo, 0, 0, 1024, 896) && mo.pos.z == 0, Where(mo)); Foot("x.of"); Next(); }
		if (Op()) { Check("thIntoTheOfficeRoom", AjarTheatreTrip.Inside(mo, -384, 1696, -128, 1968), Where(mo)); Foot("t.gt"); Next(); }
		if (Op()) { Check("thPortalBToTheGate", AjarTheatreTrip.InTrials(self, mo), Where(mo)); Foot("t.l0"); Next(); }
		if (Op())
		{
			Check("thHomeByThePortersDoor", InThen(mo) && FoIn(mo, "t.l0"), Where(mo));
			Check("s5bSecondKey", AjarTheatre.YellowHung() && mo.FindInventory("AjarHallKey") && InThen(mo) && !h.carried, Where(mo));
			Foot("n.s1");
			Next();
		}
		// 5c. NOW the stores' closet behind the red skull's Doom door: the machine's first key
		if (Op()) { Check("s5cStoresTaken", !InThen(mo) && Taken(ST) && FirstKeyThere(), FirstKeyState() .. " " .. Taking()); Foot("n.key"); Next(); }
		if (Op()) { Check("s5cFirstKey", mo.FindInventory("AjarFirstKey") && mo.FindInventory("AjarHallKey") && !FirstKeyThing(), Where(mo) .. " keys " .. AjarStatusBar.KeyIcons(mo)); Foot("t.h0"); Next(); }
		if (Op()) { Check("s5cBackThen", InThen(mo), Where(mo)); Fetch(clocked, "t.f101", 270); Next(); }
		// E. the experiment: the clocked door along the spine THEN to the machine, the desk's keys, the shutter up, into 170; AFTER
		if (Op()) { Check("sEClockedDownThen", h.carried == clocked && !F(121).door && !F(101).door, Said()); Foot("t.m1"); Next(); }
		if (Op())
		{
			Check("sEThroughTheDoorsThen", InThen(mo) && FoIn(mo, "t.m1"), Where(mo));
			Check("sEShutterDown", ShutterDown() && h.carried == clocked && !F(170).door, MachineState());
			FoAdd(FO_DESK, "t.desk", 270);
			Next();
		}
		if (Op() && foOpT >= 70)
		{
			Check("sEKeysTurned", lg.keysTurned && lg.firstIn && lg.secondIn && AjarLedger.PanelLit() && !mo.FindInventory("AjarHallKey") && !mo.FindInventory("AjarFirstKey"), MachineState());
			Check("sEShutterUp", ShutterUp(), MachineState());
			Bring(clocked, 170, "t.mf", 90);
			Next();
		}
		if (Op() && foOpT >= 40)
		{
			Check("sEHungInTheMachine", clocked.frame == F(170) && shadow.frame == F(MACHINE_AFTER) && !h.carried, Said());
			Check("sEMachineRuns", lg.running && lg.words == 1, MachineState());
			Foot("a.mf");
			Next();
		}
		if (Op())
		{
			Check("sEInTheHallAfter", InHallAfter(mo), WhereA(mo));
			Check("sEArrivalQuiet", !QuietCount() && !FightThings(), Quiet());
			Foot("a.p0");
			Next();
		}
		// 6. AFTER: the red skull's Doom door at the neck, Entryway, up the ledge's lift to the vestibule's steps: the horde seen
		if (Op()) { Check("s6BeforeTheNeck", InAfter(mo) && mo.FindInventory("RedSkull"), WhereA(mo)); Foot("a.nk"); Next(); }
		if (Op()) { Check("s6ThroughTheNeckAfter", InAfter(mo) && mo.pos.y < 1664, WhereA(mo)); Foot("a.sh"); Next(); }
		if (Op()) { Check("s6DownIntoEntrywaysHall", InAfter(mo) && FoIn(mo, "a.sh"), WhereA(mo)); Foot("a.V2"); Next(); }
		if (Op()) { Check("s6UpTheLedgesLift", InAfter(mo) && FoIn(mo, "a.V2") && mo.pos.z > 50, WhereA(mo)); Foot("a.V1"); Next(); }
		if (Op()) { Check("s6HordeSeen", InAfter(mo) && FoIn(mo, "a.V1"), WhereA(mo)); Foot("t.p1"); Next(); }
		// back THEN through the machine: DN, the wings' doors on the way south, the spine's on the way north
		if (Op())
		{
			Check("s6BackThen", InThen(mo), Where(mo));
			ShutThen(88, 90); ShutThen(77, 90); ShutThen(78, 270); ShutThen(76, 0); ShutThen(75, 0); ShutThen(74, 0); ShutThen(72, 270); ShutThen(71, 180);
			ShutThen(62, 270); ShutThen(63, 180); ShutThen(64, 180); ShutThen(65, 270); ShutThen(66, 270); ShutThen(67, 0); ShutThen(68, 270);
			Next();
		}
		if (Op() && foOpT >= 100)
		{
			bool shut = true, leaves = true;
			string info = "";
			for (int k = 0; k < SHUT_FOR_AFTER.Size(); k++)
			{
				int tid = SHUT_FOR_AFTER[k];
				if (Setting(tid) != 0) { shut = false; info = info .. String.Format(" %d open THEN", tid); }
				if (AfterLeafHigh(tid) > 0.5 || !AfterLeafUse(tid)) { leaves = false; info = info .. " " .. AfterLeafState(tid); }
			}
			Check("s6DoorsShutThen", shut, info);
			Info("the doors' leaves AFTER all shut: " .. leaves .. info);       // (one with somebody in it AFTER waits for him to go)
			Foot("a.m1");
			Next();
		}
		if (Op()) { Check("s6AfterAgain", InHallAfter(mo), WhereA(mo)); Foot("a.H2"); Next(); }
		// the spine southwards, a door at a time, D1, the hall AFTER: BLUE
		for (int i = 0; i < 9; i++)
		{
			static const string SOUTH[] = { "a.H0", "a.G3", "a.G0", "a.F0", "a.E0", "a.D0", "a.C0", "a.B0", "a.A0" };
			if (Op()) { Check(String.Format("s6South%d", i), InAfter(mo) && (FoIn(mo, i ? SOUTH[i - 1] : "a.H2")), WhereA(mo)); Foot(SOUTH[i]); Next(); }
		}
		if (Op()) { Check("s6South9", InAfter(mo) && FoIn(mo, "a.A0"), WhereA(mo)); Foot("a.h0"); Next(); }
		if (Op())
		{
			Check("s6InTheHallAfter", InAfter(mo) && FoIn(mo, "a.h0"), WhereA(mo));
			Check("s6BlueLeansInTheHallAfter", !blue.frame && !h.carried && (blue.pos.xy - (-1552 + AX, -7348)).Length() < 8, String.Format("BLUE at (%.0f, %.0f)", blue.pos.x, blue.pos.y));
			Fetch(blue, "a.bl", 270);
			Next();
		}
		if (Op()) { Check("s6CarryingBlue", h.carried == blue, Said()); Foot("a.h0"); Next(); }
		// 7. north on foot with BLUE, D9, the throat, Entryway, the neck, the yellow door, DN, the brass frame AFTER
		for (int i = 0; i < 9; i++)
		{
			static const string NORTH[] = { "a.A0", "a.B0", "a.C0", "a.D0", "a.E0", "a.F0", "a.G0", "a.H0", "a.V0" };
			if (Op()) { Check(String.Format("s7North%d", i), InAfter(mo) && h.carried == blue && FoIn(mo, i ? NORTH[i - 1] : "a.h0"), WhereA(mo)); Foot(NORTH[i]); Next(); }
		}
		if (Op()) { Check("s7North9", InAfter(mo) && h.carried == blue && FoIn(mo, "a.V0"), WhereA(mo)); Foot("a.V2"); Next(); }
		if (Op()) { Check("s7TheThroat", InAfter(mo) && mo.pos.y > 660 && mo.pos.z >= 55, WhereA(mo)); Foot("a.nk"); Next(); }
		if (Op()) { Check("s7BackToTheNeck", InAfter(mo) && FoIn(mo, "a.nk"), WhereA(mo)); Foot("a.p1"); Next(); }
		if (Op()) { Check("s7ThroughTheNeck", InAfter(mo) && mo.pos.y > 1760, WhereA(mo)); Foot("a.p3"); Next(); }
		if (Op()) { Check("s7PastTheYellowDoorAfter", mo.pos.y > 1872 && InAfter(mo), WhereA(mo)); Foot("a.nr"); Next(); }
		if (Op())
		{
			Check("s7InTheNightRoomAfter", InAfter(mo) && mo.pos.y > 2016, WhereA(mo));
			Check("s7BrassAfterClear", Setting(88) == 0 && CoverAfter() >= 215.5, String.Format("cover %.1f, DN %d", CoverAfter(), Setting(88)));
			Bring(blue, BRASS_AFTER, "a.f177", 0);
			Next();
		}
		if (Op())
		{
			int late;
			Check("s7BlueInTheBrassFrameAfter", blue.frame == F(BRASS_AFTER) && clocked.frame == F(170), Said());
			Check("s7OldWordsNeverSaid", oldWords == 0, String.Format("%d", oldWords));
			Info(String.Format("BLUE's ambushes: %d of %d at the breach came, %d of %d on the way back; %d monsters came THEN after him; %d legs given up", BlueCome(1, late), BlueOf(1), BlueCome(0, late), BlueOf(0), foThen.Size(), foGaveUp));
			Done();
			Next();
		}
		if (Op())
		{
			FoSteer(mo, 0, WALKKEY);                 // into the way out's mouth: the level ends
			if (foOpT > 600) { Check("outByTheBrassFrame", false, WhereA(mo)); Done(); AjarFoughtWalk.Get().Finish(mo, "stuck before the way out"); Next(); }
		}
	}
}
