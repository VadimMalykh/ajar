// The room on its side (the side lab, map SIDE: tools/map_side.py, the turned copy tools/onside.py; PLAN.md, "The room on
// its side" and "The side lab, step 1: the box"). The tests: onsidetest.zs (MAP=SIDE MODE=n tools/smoke.sh).
//
// Each box has two copies: U, upright, seen through the door hung in the hall's frame, and T, the same turned a quarter
// about the x axis ((x, y, z) -> (x + dx, z + oy, oy + 384 - y)): U's south wall is T's ceiling, its north wall T's
// floor. Nothing in the engine is turned: the move is a script's.
//   S1  The fall. On the tic the player is in U (the engine has brought him through the hall's door onto U's far side),
//       he is moved into T to the turned point of his eye, his view turned with him (forward and up turned: straight
//       through is eyes straight down), his speed turned (forward becomes down). The roll this leaves (a crossing at a
//       slant, or with the eyes off level) is eased to nothing over ROLL_TICS. Doom has no falling harm.
//   S2  The way back. While a door hangs in U's north frame (the frame is the same in both copies: T's floor frame is
//       its turned mouth), T's hole is open onto the place beyond turned (a pit: the hall beyond, turned); his eye past
//       the frame's portal plane (T's z -16), he is moved out of the door's far side in the hall beyond, upright: the
//       same move the other way, then through the portal as the engine would (line to line). Shut (no door), the hole's
//       floor stands at -16 with the empty frame's picture: an empty frame is a wall, here a floor.
//   S3  Hands at the floor frame. The engine's use trace finds walls and things only: a press of USE in T looking down
//       (more than LOOK_DOWN below level), at a point of the floor within REACH of the eye, on the hole's mouth or on
//       the leaf lying beside it, is the frame's use (AjarHandler.UseFrame, as any frame's). A door hung in the floor
//       frame lies as a lid, flush, beside the hole (AjarSideLid, a flat sprite of the leaf); in U its leaf is put flat
//       against the north wall beside the frame (the same leaf turned), not at a jamb as PoseLeaf stands it.
//   S4  Things in T: the lamp in three looks (AjarSideLampTurned, args[0]: 0 a rolled sprite facing the eye, 1 a flat
//       sprite, 2 a rolled wall sprite; the body is box B's lamp, built); onsidetest.zs puts the pickup and the imp.

// One per box: its numbers (map_side.py writes them).
class AjarSideTurn : Actor
{
	int user_oy, user_sx, user_nx, user_dx, user_f2, user_holetag, user_holeopen, user_holeclosed, user_opentex,
		user_closedtex, user_leafx, user_leafdir, user_lamp,
		user_lidtag, user_lidplain, user_lidc1, user_lidt1, user_lidc2, user_lidt2,     // the lid's sectors and pictures
		user_lidceil;       // 1: the lid is a slab's top (3D floor), its picture its control sector's ceiling's
	int shown;          // the frame's state last made in T: 0 not yet, 1 open, 2 shut
	int lidTex;         // the lid's picture last laid (its number)
	AjarSideLid lid;
	Default
	{
		Radius 1;
		Height 1;
		+NOINTERACTION +NOBLOCKMAP +NOGRAVITY +INVISIBLE
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}

	Vector3 Turned(Vector3 p) { return (p.x + user_dx, p.z + user_oy, user_oy + 384 - p.y); }
	Vector3 Back(Vector3 q) { return (q.x - user_dx, user_oy + 384 - q.z, q.y - user_oy); }
	static Vector3 TurnV(Vector3 v) { return (v.x, v.z, -v.y); }
	static Vector3 BackV(Vector3 v) { return (v.x, -v.z, v.y); }
	// U: the box and its two recesses, up to their portal lines (the far side's at y - 16, the frame's at y + 400)
	bool InU(Vector3 p) { return p.x > 0 && p.x < 256 && p.y > user_oy - 16 && p.y < user_oy + 400; }
	// T: its footprint (the box and the halls' openings turned)
	bool InT(Vector3 p) { return p.x > user_dx && p.x < user_dx + 320 && p.y > user_oy && p.y < user_oy + 128; }
	bool InHole(Vector2 p, double grow = 0)
	{
		return p.x > user_dx + user_nx - grow && p.x < user_dx + user_nx + 64 + grow && p.y > user_oy - grow && p.y < user_oy + 96 + grow;
	}
	// the leaf lying flush beside the hole: x from the hinge (leafx) 64 along leafdir, y 0..96
	bool OnLid(Vector2 p)
	{
		double x1 = user_dx + user_leafx, x2 = x1 + 64 * user_leafdir;
		return p.x > min(x1, x2) && p.x < max(x1, x2) && p.y > user_oy && p.y < user_oy + 96;
	}
	string TexName(int n) { return String.Format("AJSD%04d", n); }
}

// The lamp hung in U: a shade on a stem, hung from the ceiling.
class AjarSideLamp : Actor
{
	Default
	{
		Radius 8;
		Height 40;
		+NOGRAVITY +SPAWNCEILING +NOBLOCKMAP
	}
	States
	{
	Spawn:
		AJSL A -1;
		Stop;
	}
}

// The same lamp in T, sticking out of the north wall (U's ceiling): args[0] the look (0 a sprite facing the eye, rolled
// a quarter; 1 a flat sprite; 2 a wall sprite rolled a quarter). Put at user_z (a height in the map).
class AjarSideLampTurned : Actor
{
	int user_z;
	Default
	{
		Radius 8;
		Height 8;
		+NOGRAVITY +NOBLOCKMAP
	}
	States
	{
	Spawn:
		AJSL A -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		SetOrigin((pos.x, pos.y, user_z), false);
		Look(args[0]);
	}
	void Look(int k)
	{
		bRollSprite = k != 1;
		bFlatSprite = k == 1;
		bWallSprite = k == 2;
		bForceXYBillboard = k == 0;
		bRollCenter = true;
		angle = k == 2 ? 0 : 90;
		roll = k == 1 ? 0 : 90;
		ClearInterpolation();
	}
}

// The leaf of the door hung in T's floor frame, lying flush beside the hole (its picture the door's).
// The leaf lying in T's floor frame is the floor's own picture (the lid's sector, its flat by colour; a flat sprite was
// drawn smeared): this thing only carries the leaf's glow, where U's leaf has it, turned.
class AjarSideLid : Actor
{
	int user_z;
	Default
	{
		Radius 8;
		Height 1;
		+NOGRAVITY +NOBLOCKMAP +NOINTERACTION
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		SetOrigin((pos.x, pos.y, user_z), false);
	}
}

class AjarSide : EventHandler
{
	const ROLL_TICS = 24;           // the roll a move leaves is eased to nothing over this many tics
	const REACH = 96.0;             // hands in T: the floor within this of the eye
	const LOOK_DOWN = 20.0;         // ... while looking down by more than this
	const ROLL_SIGN = 1.0;          // GZDoom's roll against the turned view's (measured: onsidetest MODE 2)
	const LAMP_LOOK = 1;            // which of the turned lamp's three looks is shown in play
	bool hold;                      // the tests pose the player in U or T without being moved
	double rollFrom;
	int rollLeft;
	int moves, moveTic, backs, backTic, lastButtons;
	// the last move's numbers, for the tests: the eye and view before (upright) and after (turned or upright again)
	Vector3 preEye, postEye, preVel, postVel;
	double preAngle, prePitch, preRoll, postAngle, postPitch, postRoll;
	int handUses;
	string handSaid;

	bool OnMap() { return level.mapname ~== "SIDE"; }

	static AjarSide Get() { return AjarSide(EventHandler.Find("AjarSide")); }

	// --- a view as two vectors, and back -------------------------------------------------------------------------------
	static Vector3 Fwd(double a, double p) { return (cos(a) * cos(p), sin(a) * cos(p), -sin(p)); }
	static Vector3 Up0(double a, double p) { return (cos(a) * sin(p), sin(a) * sin(p), cos(p)); }
	static Vector3 Right0(double a) { return (sin(a), -cos(a), 0); }
	static Vector3 UpOf(double a, double p, double r)
	{
		return Up0(a, p) * cos(r * ROLL_SIGN) + Right0(a) * sin(r * ROLL_SIGN);
	}
	// (angle, pitch, roll) of the view whose forward is f and up u
	static Vector3 Angles(Vector3 f, Vector3 u)
	{
		double a, p = -asin(clamp(f.z, -1, 1));
		if (abs(f.z) < 0.99999)
			a = VectorAngle(f.x, f.y);
		else
			a = f.z < 0 ? VectorAngle(u.x, u.y) : VectorAngle(-u.x, -u.y);
		Vector3 up = Up0(a, p), rt = Right0(a);
		double r = VectorAngle(u dot up, u dot rt) * ROLL_SIGN;
		if (abs(r) < 1e-6) r = 0;
		return (a, p, r);
	}

	AjarSideTurn BoxOf(Vector3 p, bool upright)
	{
		let it = ThinkerIterator.Create("AjarSideTurn");
		AjarSideTurn t;
		while (t = AjarSideTurn(it.Next())) if (upright ? t.InU(p) : t.InT(p)) return t;
		return null;
	}

	AjarFrame FrameOf(AjarSideTurn t)
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		return h ? h.FindFrame(t.user_f2) : null;
	}

	// --- S1: into T ------------------------------------------------------------------------------------------------------
	// The view and speed at eye (upright, in box t's U) turned into T: into rEye, rVel, rView (angle, pitch, roll).
	Vector3 rEye, rVel, rView;
	void TurnView(AjarSideTurn t, Vector3 eye, Vector3 vel, double a, double p, double r)
	{
		Vector3 f = t.TurnV(Fwd(a, p)), u = t.TurnV(UpOf(a, p, r));
		rView = Angles(f, u);
		rEye = t.Turned(eye);
		rVel = t.TurnV(vel);
	}

	void MoveIn(PlayerPawn mo, AjarSideTurn t)
	{
		let pl = mo.player;
		Vector3 eye = (mo.pos.x, mo.pos.y, pl.viewz);
		preEye = eye; preVel = mo.vel; preAngle = mo.angle; prePitch = mo.pitch; preRoll = mo.roll;
		TurnView(t, eye, mo.vel, mo.angle, mo.pitch, mo.roll);
		Place(mo, rEye, rView.x, rView.y, rView.z, rVel);
		moves++;
		moveTic = level.maptime;
	}

	void Place(PlayerPawn mo, Vector3 eye, double a, double p, double r, Vector3 vel)
	{
		let pl = mo.player;
		mo.SetOrigin(eye - (0, 0, pl.viewheight), false);
		mo.ClearInterpolation();
		mo.angle = a;
		mo.pitch = p;
		mo.roll = r;
		mo.vel = vel;
		pl.viewz = eye.z;
		pl.vel = vel.xy;
		postEye = eye; postVel = vel; postAngle = a; postPitch = p; postRoll = r;
		rollFrom = r;
		rollLeft = abs(r) > 1e-6 ? ROLL_TICS : 0;
	}

	// --- S2: out of T, through the floor frame ---------------------------------------------------------------------------
	// The view and speed at eye (in box t's T, past the floor frame's portal plane) out through the door hung in the
	// frame: turned back upright, then through the portal as the engine would (the frame's line onto the far side's,
	// a's v1 onto b's v2, turned by the lines' angles + 180: they face each other). False: no door hangs there.
	bool OutView(AjarSideTurn t, Vector3 eye, Vector3 vel, double a, double p, double r)
	{
		let fr = FrameOf(t);
		if (!fr || !fr.door) return false;
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		Line la = h.FindLine(t.user_f2), lb = h.FindLine(fr.door.args[0]);
		if (!la || !lb) return false;
		Vector3 ue = t.Back(eye);
		Vector3 f = t.BackV(Fwd(a, p)), u = t.BackV(UpOf(a, p, r));
		Vector3 v = t.BackV(vel);
		Vector2 da = la.v2.p - la.v1.p, db = lb.v2.p - lb.v1.p;
		double turn = VectorAngle(db.x, db.y) - VectorAngle(da.x, da.y) + 180;
		Vector2 rel = Actor.RotateVector(ue.xy - la.v1.p, turn);
		rEye = (lb.v2.p + rel, ue.z - la.frontsector.floorplane.ZatPoint(la.v1.p) + lb.frontsector.floorplane.ZatPoint(lb.v2.p));
		f = (Actor.RotateVector(f.xy, turn), f.z);
		u = (Actor.RotateVector(u.xy, turn), u.z);
		rVel = (Actor.RotateVector(v.xy, turn), v.z);
		rView = Angles(f, u);
		return true;
	}

	bool MoveOut(PlayerPawn mo, AjarSideTurn t)
	{
		let pl = mo.player;
		Vector3 te = (mo.pos.x, mo.pos.y, pl.viewz);
		Vector3 te0 = te, tv0 = mo.vel;
		double ta0 = mo.angle, tp0 = mo.pitch, tr0 = mo.roll;
		if (!OutView(t, te, mo.vel, mo.angle, mo.pitch, mo.roll)) return false;
		preEye = te0; preVel = tv0; preAngle = ta0; prePitch = tp0; preRoll = tr0;
		Place(mo, rEye, rView.x, rView.y, rView.z, rVel);
		backs++;
		backTic = level.maptime;
		return true;
	}

	// --- S3: hands at the floor frame -------------------------------------------------------------------------------------
	// A press of USE by mo standing (or falling) in T: true when it was the floor frame's.
	bool Hands(PlayerPawn mo, AjarSideTurn t)
	{
		Vector3 eye = (mo.pos.x, mo.pos.y, mo.player.viewz);
		if (mo.pitch < LOOK_DOWN) return false;
		Vector3 d = Fwd(mo.angle, mo.pitch);
		double k = (0 - eye.z) / d.z;
		if (k < 0 || k > REACH) { handSaid = String.Format("the floor %.0f away", k); return false; }
		Vector2 at = eye.xy + d.xy * k;
		let fr = FrameOf(t);
		if (!fr) return false;
		bool on = t.InHole(at, 8) || (fr.door && t.OnLid(at));
		handSaid = String.Format("aimed at (%.0f,%.0f), %.0f away: %s", at.x, at.y, k, on ? (fr.door ? "the lid" : "the shut frame") : "the floor");
		if (!on) return false;
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		h.UseFrame(fr, mo);
		handUses++;
		Sync(t);
		return true;
	}

	// The frame's state made in T (the hole open or shut, the lid) and in U (the leaf flat against the north wall).
	void Sync(AjarSideTurn t)
	{
		let fr = FrameOf(t);
		if (!fr) return;
		int want = fr.door ? 1 : 2;
		if (want == 1 && fr.door) LeafFlat(t, fr.door);
		SyncLid(t, fr);
		if (t.shown == want) return;
		t.shown = want;
		double z = want == 1 ? t.user_holeopen : t.user_holeclosed;
		TextureID tex = TexMan.CheckForTexture(t.TexName(want == 1 ? t.user_opentex : t.user_closedtex), TexMan.Type_Any);
		let it = level.CreateSectorTagIterator(t.user_holetag);
		int i;
		while ((i = it.Next()) >= 0)
		{
			Sector s = level.sectors[i];
			double f = s.floorplane.ZatPoint(s.centerspot);
			if (abs(f - z) > 0.01)
				s.MoveFloor(abs(z - f) + 1, s.floorplane.PointToDist(s.centerspot, z), -1, z > f ? 1 : -1, false, true);
			s.SetTexture(Sector.floor, tex);
		}
	}

	// T's lid: the leaf of the colour hung in the frame lying on the floor beside the hole (the lid's sector's picture),
	// or the floor bare
	void SyncLid(AjarSideTurn t, AjarFrame fr)
	{
		if (!t.lid)
		{
			let li = ThinkerIterator.Create("AjarSideLid");
			AjarSideLid l;
			while (l = AjarSideLid(li.Next())) if (BoxOf(l.pos, false) == t) t.lid = l;
		}
		int lt = t.user_lidplain;
		if (fr.door) lt = fr.door.Colour() == t.user_lidc1 ? t.user_lidt1 : fr.door.Colour() == t.user_lidc2 ? t.user_lidt2 : lt;
		if (lt == t.lidTex) return;
		t.lidTex = lt;
		TextureID ltex = TexMan.CheckForTexture(t.TexName(lt), TexMan.Type_Any);
		let it = level.CreateSectorTagIterator(t.user_lidtag);
		int i;
		while ((i = it.Next()) >= 0) level.sectors[i].SetTexture(t.user_lidceil ? Sector.ceiling : Sector.floor, ltex);
		if (t.lid)
		{
			// the glow where U's leaf has it (AjarDoor.Show: 56 above its foot), turned
			t.lid.A_RemoveLight('glow');
			t.lid.SetOrigin(t.Turned((t.user_leafx + t.user_leafdir * 32, t.user_oy + 383, 56)), false);
			if (fr.door && fr.door.glowR > 0)
				t.lid.A_AttachLight('glow', DynamicLight.PointLight, AjarDoor.glow[fr.door.Colour()], fr.door.glowR, fr.door.glowR, 0);
		}
	}

	// U's leaf of the door hung in the north frame: flat against the wall beside the frame, as the lid lies in T.
	void LeafFlat(AjarSideTurn t, AjarDoor d)
	{
		Vector3 want = (t.user_leafx + t.user_leafdir * 32, t.user_oy + 383, 0);
		if ((d.pos - want).Length() < 0.01) return;
		d.SetOrigin(want, false);
		d.angle = 90;
		d.Scale = (1, 1);
		d.ClearInterpolation();
	}

	override void WorldLoaded(WorldEvent e)
	{
		if (!OnMap()) return;
		let it = ThinkerIterator.Create("AjarSideLampTurned");
		AjarSideLampTurned l;
		while (l = AjarSideLampTurned(it.Next())) l.bInvisible = l.args[0] != LAMP_LOOK;
	}

	override void WorldTick()
	{
		if (!OnMap()) return;
		let ti = ThinkerIterator.Create("AjarSideTurn");
		AjarSideTurn t;
		while (t = AjarSideTurn(ti.Next())) Sync(t);
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!mo) return;
		int buttons = mo.player.cmd.buttons;
		if (!hold)
		{
			Vector3 eye = (mo.pos.x, mo.pos.y, mo.player.viewz);
			if (t = BoxOf(mo.pos, true)) MoveIn(mo, t);
			else if ((t = BoxOf(mo.pos, false)) && eye.z < -16 && t.InHole(mo.pos.xy)) MoveOut(mo, t);
			if (rollLeft > 0)
			{
				rollLeft--;
				mo.roll = rollFrom * rollLeft / ROLL_TICS;
			}
			if ((buttons & BT_USE) && !(lastButtons & BT_USE) && (t = BoxOf(mo.pos, false))) Hands(mo, t);
		}
		lastButtons = buttons;
	}
}
