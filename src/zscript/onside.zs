// The room on its side (PLAN.md, "The room on its side"): MAP22's room 106 and lobby THEN (tools/side22.py,
// tools/onside_lobby.py), MAP26's start (tools/entry26.py). The tests: side22test.zs, onsidelobbytest.zs, entry26test.zs.
//
// A room has two copies: U, upright, and T, the same turned a quarter about the x axis and built stretched ((x, y, z) ->
// (x + dx, oy + k z, (y0 - y) / k)): one wall of U is T's floor. Nothing in the engine is turned: the move is a script's.
// (The four side labs it was tried in, SIDE, SIDE2, SIDE3 and SIDEE, were taken out on 2026-12-22, with S1 to S4, theirs
// alone: the fall in through a room's door, the way out by a door hung in T's floor, the lamp and the imp in T. PLAN.md,
// "The side labs taken out". SIDE2's and SIDEE's numbers named below live on as room 106's and MAP26's.)
//   S5  The lying frame (SIDE2, PLAN.md "The side lab: the lying frame, in and back"; MAP26's start, Entryway's hall, "The side
//       lab: the lying frame in Entryway's hall", its floor at 8: user_fe is then the plane's depth under U's z 0, not
//       under the floor; MAP22's room 106, S7): a bare frame lying in U's
//       floor. U is an ordinary room (its door turns nothing).
//       He drops into the hole; when his eye passes the move's plane (user_fzm under U's floor) he is moved by P out of
//       the same frame standing in T's wall (U's floor), its south end at the sill: P is T's own turn undone (U's -z is
//       T's +y, x kept), the eye, view and speed turned with him. Back: his middle past the standing frame's
//       plane in T (user_fe of T's recess, in U's measure), P's inverse puts him in the hole, rising (that tic exact),
//       and S6 sets him on his feet.
//   S6  The move back's span (PLAN.md, "The side lab: the way back by the same frame"): from the tic after P's inverse,
//       for SPAN_TICS, the script carries him out of the hole over its south rim (P puts the hole's south end at the
//       sill: under P's inverse his feet lie toward it): his eye eased along a straight line to the standing eye there
//       (x kept, his middle SPAN_RIM south of the hole, feet on the floor), his view turned by the least rotation to
//       level facing south (the room's door), roll 0: the plain sit-up. Meanwhile he is frozen (CF_TOTALLYFROZEN: no
//       keys, no mouse), weightless, and no move of the frames fires.
//       The niche in the back wall over the bed's head (user_shelf*): a stimpack on its sill in U, out of reach, and
//       the same one turned in T, lying in the niche's tray in T's floor; taken in either, it is gone from both
//       (AjarSide.PlaceShelf). MAP22's room 106 (tools/side22.py) has a soulsphere there (user_shelfkind 1).
//   S7  A second place (MAP22's room 106 THEN, tools/side22.py; PLAN.md, "MAP22: the room on its side, as built"): its
//       room lies the other way round, south of its hall, SIDE2's turned half about the vertical (user_yaw 180). The
//       moves S5 and S6 work in a local frame, (x, y) -> (user_cx2 - x, user_cy2 - y), angles + 180, in which every
//       number of SIDE2's holds (AjarSideTurn.L, LV, LA): a point, a speed and an angle are taken into it, moved, and
//       brought back. SIDE2's own (user_yaw 0) is its own local frame.

// One per lying frame: its numbers (side22.py, onside_lobby.py, entry26.py write them).
class AjarSideTurn : Actor
{
	int user_oy, user_dx, user_f2;          // (user_f2: the labs' frame in T's floor; the maps give 0, none)
	double user_k;          // the stretch of the copy (0: none): T is built as S^-1 R S U, S = (1, 1, k) (step 2)
	int user_y0;            // U's wall that is T's floor (its y): U's (x, y, z) is T's (x + dx, oy + k z, (y0 - y) / k)
	int user_ux1, user_uy1, user_ux2, user_uy2;     // U
	double user_tx1, user_tx2, user_ty2;            // T's footprint (x1..x2, oy..ty2)
	int user_nowaya;        // 1: U is an ordinary room, its door does not turn him (so in every map)
	double user_fx1, user_fy1, user_fx2, user_fy2;  // the lying frame's hole in U's floor (none: fx2 0)
	double user_fzm, user_fe, user_fzs;             // the move's plane in U (a height), T's recess behind the standing
	                                                // frame in U's measure, the standing frame's sill in T
	double user_dpx, user_dpy;                      // the pit (what the hole's floor portal shows) lies moved by this
	double user_shelfx, user_shelfy, user_shelfz;   // S6: the thing on the niche's sill in U (none: shelfz 0)
	int user_shelfkind;                             // the niche's thing: 0 the lab's stimpack, 1 a soulsphere (MAP22), 2 a
	                                                // green armour (MAP26)
	double user_shelftx, user_shelfty, user_shelftz;// kinds 1, 2: the thing's middle in T (drawn there, lying in the tray)
	int user_yaw;                                   // S7: 180, the local frame is the map's turned half about the vertical
	double user_cx2, user_cy2;                      // ... through (cx2 / 2, cy2 / 2)
	double user_vcap;                               // S5: the move caps his speed out of T's wall (local +y) at this, a
	                                                // tic (0: none; the lobby's A: he steps out onto its ledge, onsidelobby.zs)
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

	// T' = S^-1 R S: R the rigid turn (x, z, -y) about the x axis, S Doom's stretch of the height by k (PLAN.md, "The side
	// lab, step 2"): a point, a speed (a vector of the map), and the rigid turn of a direction in the stretched space the
	// engine draws (the view's frame)
	double K() { return user_k > 0 ? user_k : 1.0; }
	Vector3 Turned(Vector3 p) { return (p.x + user_dx, user_oy + K() * p.z, (user_y0 - p.y) / K()); }
	Vector3 Back(Vector3 q) { return (q.x - user_dx, user_y0 - K() * q.z, (q.y - user_oy) / K()); }
	Vector3 TurnV(Vector3 v) { return (v.x, K() * v.z, -v.y / K()); }
	Vector3 BackV(Vector3 v) { return (v.x, -K() * v.z, v.y / K()); }
	static Vector3 TurnD(Vector3 v) { return (v.x, v.z, -v.y); }
	static Vector3 BackD(Vector3 v) { return (v.x, -v.z, v.y); }
	// U: its box
	bool InU(Vector3 p) { return p.x > user_ux1 && p.x < user_ux2 && p.y > user_uy1 && p.y < user_uy2; }
	// T: its footprint
	bool InT(Vector3 p) { return p.x > user_tx1 && p.x < user_tx2 && p.y > user_oy && p.y < user_ty2; }

	// S7: the local frame (a point, a speed or direction, an angle; each its own inverse)
	Vector3 L(Vector3 p) { return user_yaw ? (user_cx2 - p.x, user_cy2 - p.y, p.z) : p; }
	Vector2 L2(Vector2 p) { return user_yaw ? (user_cx2 - p.x, user_cy2 - p.y) : p; }
	Vector3 LV(Vector3 v) { return user_yaw ? (-v.x, -v.y, v.z) : v; }
	double LA(double a) { return user_yaw ? Actor.Normalize180(a + 180) : a; }

	// S5: P, U -> T through the lying frame, and back
	bool HasFrame() { return user_fx2 > user_fx1; }
	Vector3 FrameT(Vector3 p) { return (p.x + user_dx, user_oy - K() * user_fe - K() * (p.z - user_fzm), user_fzs + (p.y - user_fy1) / K()); }
	Vector3 FrameU(Vector3 q) { return (q.x - user_dx, user_fy1 + K() * (q.z - user_fzs), user_fzm - (q.y - user_oy + K() * user_fe) / K()); }
	double FramePlaneT() { return user_oy - K() * user_fe; }
	Vector3 CapOut(Vector3 v) { return user_vcap > 0 && v.y > user_vcap ? (v.x, user_vcap, v.z) : v; }     // (user_vcap)
	// the pit: T as P's inverse has it beyond the portal (U turned half about x under the hole), moved (dpx, dpy)
	Vector3 Pit(Vector3 p) { return (p.x + user_dpx, user_fy1 + user_fy2 + user_dpy - p.y, user_fzm - user_fe - p.z); }
	bool InFrameU(Vector2 p) { return p.x > user_fx1 && p.x < user_fx2 && p.y > user_fy1 && p.y < user_fy2; }
	// behind the standing frame's plane in T (up to 64 past it: where only the frame leads)
	bool InFrameT(Vector2 p)
	{
		return p.x > user_fx1 + user_dx && p.x < user_fx2 + user_dx && p.y < FramePlaneT() && p.y > FramePlaneT() - 64;
	}
}

// A stimpack lying on the wall that was U's floor (drawn standing on it: a billboard)
class AjarSideStim : Stimpack
{
	Default
	{
		+NOGRAVITY +ROLLSPRITE +ROLLCENTER
	}
}

// S6: the stimpack in the niche over the bed's head: in U on its sill (out of his reach), and the same one in T, lying in the
// niche's tray in T's floor, taken even at full health (one thing in two places: AjarSide.PlaceShelf, SyncShelf)
class AjarSideShelfStim : Stimpack
{
	Default
	{
		+NOGRAVITY +INVENTORY.ALWAYSPICKUP
		Radius 8;       // (Doom's 20 would let him take it standing on the lamp, 44 high, beside the bed's head)
	}
}

class AjarSideShelfStimT : AjarSideStim
{
	Default
	{
		+INVENTORY.ALWAYSPICKUP
		Radius 8;
	}
}

// MAP22's room 106 (S7): a soulsphere in the niche, and the same one in T (one thing in two places, as the stimpack)
class AjarSideShelfSoul : Soulsphere
{
	Default
	{
		+NOGRAVITY +INVENTORY.ALWAYSPICKUP -COUNTITEM
		Radius 2;       // (out of his reach by the niche's depth: 22 in; a move's step tried 15 past his box at the wall
		                // touches what is within his 16 and this: side22.py)
	}
}

class AjarSideShelfSoulT : Soulsphere
{
	Default
	{
		+NOGRAVITY +INVENTORY.ALWAYSPICKUP -COUNTITEM +ROLLSPRITE +ROLLCENTER
		Radius 8;
	}
}

// MAP26's start, Entryway's hall (tools/entry26.py): a green armour, and the same one in T. By Doom's own rule for an armour:
// who wears as much already leaves it lying (no ALWAYSPICKUP)
class AjarSideShelfArmor : GreenArmor
{
	Default
	{
		+NOGRAVITY
		Radius 2;       // (as the soulsphere's; out of his reach by height too: 88 over the stair's top)
	}
}

class AjarSideShelfArmorT : GreenArmor
{
	Default
	{
		+NOGRAVITY +ROLLSPRITE +ROLLCENTER
		Radius 8;
	}
}

// its picture in the pit under the hole, whose niche is seen from the hole's rim just before the turn (the armour of T seen
// then stands across T's y, so here it lies flat: seen from above); nobody comes there
class AjarSideShelfArmorPit : Actor
{
	Default
	{
		+NOINTERACTION +NOBLOCKMAP +NOGRAVITY +FLATSPRITE +ROLLSPRITE +ROLLCENTER
		Radius 2;
		Height 2;
	}
	States
	{
	Spawn:
		ARM1 A 6;
		ARM1 B 6 Bright;
		Loop;
	}
}

class AjarSide : EventHandler
{
	const ROLL_TICS = 24;           // the roll a move leaves is eased to nothing over this many tics
	const ROLL_SIGN = 1.0;          // GZDoom's roll against the turned view's (measured in the side lab)
	const SPAN_TICS = 14;           // S6: the move back's span
	const SPAN_FACE = 270.0;        // ... he ends facing this (south: the room's door)
	const SPAN_RIM = 16.0;          // ... his middle this far south of the hole's south edge
	bool hold;                      // the tests pose the player in U or T without being moved
	int frameIns, frameInTic, frameBacks, frameBackTic;
	double lastVelZ;                // his fall speed last tic (the tic he lands in the hole, the move takes it)
	double rollFrom;
	int rollLeft;
	int moves;                      // falls in through a room's door: 0 (that move went with the labs; entry26test.zs reads it)
	// the last move's numbers, for the tests: the eye and view before (upright) and after (turned or upright again)
	Vector3 preEye, postEye, preVel, postVel;
	double preAngle, prePitch, preRoll, postAngle, postPitch, postRoll;
	// S6: the span (spanLeft tics to go; its start and end; spans counted for the tests; spanPos the last point set)
	int spanLeft, spans, spanEndTic;
	Vector3 span0, span1, spanPos;
	Vector3 spanF0, spanU0, spanAxis;               // the view at the start (stretched space) and the turn to the end's
	double spanTurn;
	bool spanGravity;
	Inventory shelfU;               // the niche's thing in U and in T (AjarSideShelfStim / ...T, AjarSideShelfSoul / ...T,
	                                // AjarSideShelfArmor / ...T)
	Inventory shelfT;
	Actor shelfPit;                 // (kind 2: the same in the pit, a picture)
	AjarSideTurn spanT;             // the span's box (S7: its local frame)

	bool OnMap()
	{
		return level.mapname ~== "MAP22"                        // (room 106, the lobby THEN: tools/side22.py)
			|| level.mapname ~== "MAP26";                   // (its start, Entryway's hall: tools/entry26.py)
	}

	static AjarSide Get() { return AjarSide(EventHandler.Find("AjarSide")); }

	// --- a view as two vectors, and back -------------------------------------------------------------------------------
	static Vector3 Fwd(double a, double p) { return (cos(a) * cos(p), sin(a) * cos(p), -sin(p)); }
	static Vector3 Up0(double a, double p) { return (cos(a) * sin(p), sin(a) * sin(p), cos(p)); }
	static Vector3 Right0(double a) { return (sin(a), -cos(a), 0); }
	static Vector3 UpOf(double a, double p, double r)
	{
		return Up0(a, p) * cos(r * ROLL_SIGN) + Right0(a) * sin(r * ROLL_SIGN);
	}
	// The engine draws the world stretched, (x, y, k z) with k its pixel ratio, and looks at it with an ordinary camera
	// whose pitch is the player's stretched: atan(k tan p). A view is turned in that space.
	static double HwPitch(double p) { return atan2(level.pixelstretch * sin(p), cos(p)); }
	static double FromHw(double hp) { return atan2(sin(hp), level.pixelstretch * cos(hp)); }
	// the view's forward and up in the stretched space the engine draws
	static Vector3 SFwd(double a, double p) { return Fwd(a, HwPitch(p)); }
	static Vector3 SUp(double a, double p, double r) { return UpOf(a, HwPitch(p), r); }
	// (angle, pitch, roll) of the view whose forward is f and up u in the stretched space
	static Vector3 SAngles(Vector3 f, Vector3 u)
	{
		Vector3 v = Angles(f, u);
		return (v.x, FromHw(v.y), v.z);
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

	// The view and speed at eye (upright, in box t's U) turned into T: into rEye, rVel, rView (angle, pitch, roll).
	Vector3 rEye, rVel, rView;
	void TurnView(AjarSideTurn t, Vector3 eye, Vector3 vel, double a, double p, double r)
	{
		Vector3 f = t.TurnD(SFwd(a, p)), u = t.TurnD(SUp(a, p, r));
		rView = SAngles(f, u);
		rEye = t.Turned(eye);
		rVel = t.TurnV(vel);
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

	// --- S5: through the lying frame -------------------------------------------------------------------------------------
	void FrameView(AjarSideTurn t, Vector3 eye, Vector3 vel, double a, double p, double r)
	{
		Vector3 f = t.BackD(SFwd(a, p)), u = t.BackD(SUp(a, p, r));
		rView = SAngles(f, u);
		rEye = t.FrameT(eye);
		rVel = t.BackV(vel);
	}
	void FrameBackView(AjarSideTurn t, Vector3 eye, Vector3 vel, double a, double p, double r)
	{
		Vector3 f = t.TurnD(SFwd(a, p)), u = t.TurnD(SUp(a, p, r));
		rView = SAngles(f, u);
		rEye = t.FrameU(eye);
		rVel = t.TurnV(vel);
	}
	void FrameIn(PlayerPawn mo, AjarSideTurn t)
	{
		let pl = mo.player;
		Vector3 eye = (mo.pos.x, mo.pos.y, pl.viewz);
		Vector3 v = mo.vel;
		// he landed on the hole's floor this tic (the plane is 7 over his feet then): his fall speed of the tic before
		if (v.z == 0 && lastVelZ < 0 && mo.pos.z <= mo.floorz + 0.01) v.z = lastVelZ;
		preEye = eye; preVel = v; preAngle = mo.angle; prePitch = mo.pitch; preRoll = mo.roll;
		FrameView(t, t.L(eye), t.LV(v), t.LA(mo.angle), mo.pitch, mo.roll);
		rVel = t.CapOut(rVel);
		Place(mo, t.L(rEye), t.LA(rView.x), rView.y, rView.z, t.LV(rVel));
		frameIns++;
		frameInTic = level.maptime;
	}
	void FrameBack(PlayerPawn mo, AjarSideTurn t)
	{
		let pl = mo.player;
		Vector3 eye = (mo.pos.x, mo.pos.y, pl.viewz);
		preEye = eye; preVel = mo.vel; preAngle = mo.angle; prePitch = mo.pitch; preRoll = mo.roll;
		FrameBackView(t, t.L(eye), t.LV(mo.vel), t.LA(mo.angle), mo.pitch, mo.roll);
		Place(mo, t.L(rEye), t.LA(rView.x), rView.y, rView.z, t.LV(rVel));
		frameBacks++;
		frameBackTic = level.maptime;
		SpanStart(mo, t);
	}

	// --- S6: the move back's span --------------------------------------------------------------------------------------
	static double Ease(double x) { x = clamp(x, 0, 1); return x * x * (3 - 2 * x); }
	// the span from the eye and view P's inverse gave (eye, a, p, r: the map's) in box t: its end, his standing eye
	// south of the hole; the view's turn, the least rotation from the start's to the end's (axis and angle, in the
	// stretched space). Worked in t's local frame (S7), SpanPose brings it back.
	void SpanSetup(AjarSideTurn t, Vector3 eye, double a, double p, double r, double viewHeight)
	{
		spanT = t;
		eye = t.L(eye);
		a = t.LA(a);
		span0 = eye;
		double x = clamp(eye.x, t.user_fx1 + 16, t.user_fx2 - 16);
		double y = t.user_fy1 - SPAN_RIM;
		Vector2 at = t.L2((x, y));
		double fz = level.PointInSector(at).floorplane.ZatPoint(at);
		span1 = (x, y, fz + viewHeight);
		spanF0 = SFwd(a, p); spanU0 = SUp(a, p, r);
		Vector3 f1 = SFwd(SPAN_FACE, 0), u1 = SUp(SPAN_FACE, 0, 0);
		Vector3 r0 = spanF0 cross spanU0, r1 = f1 cross u1;
		// R v = f1 (f0 . v) + u1 (u0 . v) + r1 (r0 . v): its columns, the axis from its skew part, the angle
		Vector3 cx = f1 * spanF0.x + u1 * spanU0.x + r1 * r0.x;
		Vector3 cy = f1 * spanF0.y + u1 * spanU0.y + r1 * r0.y;
		Vector3 cz = f1 * spanF0.z + u1 * spanU0.z + r1 * r0.z;
		Vector3 w = (cy.z - cz.y, cz.x - cx.z, cx.y - cy.x);
		double c = (cx.x + cy.y + cz.z - 1) / 2;
		spanTurn = atan2(w.Length() / 2, c);
		if (w.Length() > 1e-6) spanAxis = w.Unit();
		else
		{
			// no turn, or half a turn: the axis is a column of R + I
			Vector3 a1 = cx + (1, 0, 0), a2 = cy + (0, 1, 0), a3 = cz + (0, 0, 1);
			spanAxis = a1.Length() >= a2.Length() && a1.Length() >= a3.Length() ? a1 : a2.Length() >= a3.Length() ? a2 : a3;
			spanAxis = spanAxis.Length() > 1e-6 ? spanAxis.Unit() : (0, 0, 1);
		}
	}
	static Vector3 Rotate(Vector3 v, Vector3 k, double t)
	{
		return v * cos(t) + (k cross v) * sin(t) + k * ((k dot v) * (1 - cos(t)));
	}
	// its eye and view at step i (0 the move's tic, SPAN_TICS its end): (eye, (angle, pitch, roll)), the map's
	Vector3, Vector3 SpanPose(int i)
	{
		Vector3 e, v;
		if (i >= SPAN_TICS)
		{
			e = span1;
			v = (SPAN_FACE, 0, 0);
		}
		else
		{
			double k = Ease(double(i) / SPAN_TICS);
			v = SAngles(Rotate(spanF0, spanAxis, spanTurn * k), Rotate(spanU0, spanAxis, spanTurn * k));
			e = span0 + (span1 - span0) * k;
		}
		if (spanT) { e = spanT.L(e); v.x = spanT.LA(v.x); }
		return e, v;
	}
	void SpanStart(PlayerPawn mo, AjarSideTurn t)
	{
		SpanSetup(t, postEye, postAngle, postPitch, postRoll, mo.ViewHeight);
		spanLeft = SPAN_TICS;
		spanPos = mo.pos;
		rollLeft = 0;                               // (the span takes the roll down itself)
		spanGravity = mo.bNoGravity;
		mo.bNoGravity = true;
		mo.player.cheats |= CF_TOTALLYFROZEN;
		spans++;
	}
	void SpanStep(PlayerPawn mo)
	{
		let pl = mo.player;
		spanLeft--;
		Vector3 eye, v;
		[eye, v] = SpanPose(SPAN_TICS - spanLeft);
		pl.viewheight = mo.ViewHeight;
		pl.deltaviewheight = 0;
		mo.SetOrigin(eye - (0, 0, mo.ViewHeight), true);
		mo.vel = (0, 0, 0);
		pl.vel = (0, 0);
		mo.angle = v.x;
		mo.pitch = v.y;
		mo.roll = v.z;
		pl.viewz = eye.z;
		spanPos = mo.pos;
		if (spanLeft > 0) return;
		mo.bNoGravity = spanGravity;
		pl.cheats &= ~CF_TOTALLYFROZEN;
		pl.onground = true;
		spanEndTic = level.maptime;
	}

	// The thing in the niche over the bed's head, in U and turned in T (S6): the lab's stimpack, or (user_shelfkind 1,
	// MAP22) a soulsphere, or (2, MAP26) a green armour. The tests may place it again.
	void PlaceShelf(AjarSideTurn t)
	{
		if (shelfU) shelfU.Destroy();
		if (shelfT) shelfT.Destroy();
		if (shelfPit) shelfPit.Destroy();
		Vector3 u = (t.user_shelfx, t.user_shelfy, t.user_shelfz);
		if (t.user_shelfkind == 1 || t.user_shelfkind == 2)
		{
			class<Inventory> cu = "AjarSideShelfSoul", ct = "AjarSideShelfSoulT";
			if (t.user_shelfkind == 2) { cu = "AjarSideShelfArmor"; ct = "AjarSideShelfArmorT"; }
			shelfU = Inventory(Actor.Spawn(cu, t.L(u)));
			// in T: lying in the niche's tray, drawn rolled with its middle where the turned sphere's is (user_shelft*;
			// WorldOffset moves the picture, not the thing). The thing itself hangs in the tray with its top 4 over T's
			// floor (z 0): a pick-up wholly under his feet is passed over, never touched (P_CheckPosition's PASSMOBJ)
			Vector3 m = t.L((t.user_shelftx, t.user_shelfty, t.user_shelftz));
			double fz = 4 - GetDefaultByType(ct).Height;
			shelfT = Inventory(Actor.Spawn(ct, (m.xy, fz)));
			shelfT.roll = 90;
			TextureID tex = shelfT.CurState.GetSpriteTexture(0);
			double mid = 0;
			if (tex.IsValid())
			{
				Vector2 off = TexMan.GetScaledOffset(tex), size = TexMan.GetScaledSize(tex);
				mid = off.y - size.y / 2;
			}
			shelfT.WorldOffset = (0, 0, m.z - (fz + mid));
			// in the pit: where T draws it (T y is U's z, T z is U's y, both times k;
			// a flat picture lies by its foot: its middle `mid` on from there)
			if (t.user_shelfkind == 2)
			{
					shelfPit = Actor.Spawn("AjarSideShelfArmorPit", t.Pit((u.x + mid, t.user_y0 - t.user_shelftz * t.K(), (t.user_shelfty - t.user_oy) / t.K())));
				shelfPit.angle = 180;
			}
			return;
		}
		shelfU = Inventory(Actor.Spawn("AjarSideShelfStim", u));
		// in T: standing on the face its foot is on, drawn rolled
		Vector3 tp = t.Turned(u);
		shelfT = Inventory(Actor.Spawn("AjarSideShelfStimT", (tp.x, tp.y + 10, tp.z - 8)));
		shelfT.roll = 90;
	}
	// taken in one place, gone from the other
	void SyncShelf()
	{
		bool gu = !shelfU || shelfU.Owner != null, gt = !shelfT || shelfT.Owner != null;
		if (shelfPit && (gu || gt)) shelfPit.Destroy();
		if (gu == gt) return;
		if (!gu) { shelfU.Destroy(); shelfU = null; }
		if (!gt) { shelfT.Destroy(); shelfT = null; }
	}
	// the frame's moves for mo this tic: true if one was made
	bool Frames(PlayerPawn mo)
	{
		Vector3 eye = (mo.pos.x, mo.pos.y, mo.player.viewz);
		let ti = ThinkerIterator.Create("AjarSideTurn");
		AjarSideTurn t;
		while (t = AjarSideTurn(ti.Next()))
		{
			if (!t.HasFrame()) continue;
			Vector2 lp = t.L2(mo.pos.xy);
			if (t.InFrameU(lp) && eye.z < t.user_fzm && mo.vel.z <= 0) { FrameIn(mo, t); return true; }
			if (t.InFrameT(lp)) { FrameBack(mo, t); return true; }
		}
		return false;
	}

	override void WorldLoaded(WorldEvent e)
	{
		if (!OnMap()) return;
		let ti = ThinkerIterator.Create("AjarSideTurn");
		AjarSideTurn t;
		while (t = AjarSideTurn(ti.Next()))
		{
			if (t.user_shelfz > 0) PlaceShelf(t);
		}
	}

	override void WorldTick()
	{
		if (!OnMap()) return;
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!mo) return;
		SyncShelf();
		if (spanLeft > 0)
			SpanStep(mo);
		else if (!hold)
		{
			Frames(mo);
			if (rollLeft > 0)
			{
				rollLeft--;
				mo.roll = rollFrom * rollLeft / ROLL_TICS;
			}
		}
		lastVelZ = mo.vel.z;
	}
}
