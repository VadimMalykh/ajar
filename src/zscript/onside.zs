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
//   S8  MAP26's hall (tools/entry26.py; PLAN.md, "MAP26: the turned hall on another wall"): the frame's foot points to U's
//       EAST wall, which is T's floor (user_yaw 90: U is taken into the local frame by a quarter turn, T lies in it as it
//       is), and the hole is shut by a hatch until he opens it by hand (AjarSideHatch): a counted secret. The niche's
//       thing is a megasphere (user_shelfkind 3). Its zombies are seen in T by onsidelobby.zs's twins.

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
	int user_shelfkind;                             // the niche's thing: 0 the lab's stimpack, 1 a soulsphere (MAP22 until
	                                                // 2026-12-22), 4 key 1 (MAP22's room 106 since), 2 a
	                                                // green armour, 3 a megasphere (MAP26)
	double user_shelftx, user_shelfty, user_shelftz;// kinds 1 to 4: the thing's middle in T (drawn there, lying in the tray)
	double user_shelffz;                            // ... and T's floor beside the tray
	int user_yaw;                                   // S7: 180, the local frame is the map's turned half about the vertical
	                                                // (90: a quarter, U only; below)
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

	// S7: the local frame (a point, a speed or direction, an angle; with user_yaw 180 each its own inverse)
	Vector3 L(Vector3 p) { return user_yaw == 90 ? (-p.y, p.x, p.z) : user_yaw ? (user_cx2 - p.x, user_cy2 - p.y, p.z) : p; }
	Vector2 L2(Vector2 p) { return user_yaw == 90 ? (-p.y, p.x) : user_yaw ? (user_cx2 - p.x, user_cy2 - p.y) : p; }
	Vector3 LV(Vector3 v) { return user_yaw == 90 ? (-v.y, v.x, v.z) : user_yaw ? (-v.x, -v.y, v.z) : v; }
	double LA(double a) { return user_yaw ? Actor.Normalize180(a + user_yaw) : a; }
	// (user_yaw 90, MAP26's hall, whose EAST wall is T's floor: the local frame is U turned a quarter about the vertical,
	// (x, y) -> (-y, x), and T is built in it as it lies in the map. So U's points are taken out of it by the inverse, LI..;
	// T's, TL.., are the map's own. With 180 both are L)
	Vector3 LI(Vector3 q) { return user_yaw == 90 ? (q.y, -q.x, q.z) : L(q); }
	Vector2 LI2(Vector2 q) { return user_yaw == 90 ? (q.y, -q.x) : L2(q); }
	Vector3 LVI(Vector3 v) { return user_yaw == 90 ? (v.y, -v.x, v.z) : LV(v); }
	double LAI(double a) { return user_yaw == 90 ? Actor.Normalize180(a - 90) : LA(a); }
	Vector3 TL(Vector3 p) { return user_yaw == 90 ? p : L(p); }
	Vector2 TL2(Vector2 p) { return user_yaw == 90 ? p : L2(p); }
	Vector3 TLV(Vector3 v) { return user_yaw == 90 ? v : LV(v); }
	double TLA(double a) { return user_yaw == 90 ? a : LA(a); }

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

// MAP26's start, Entryway's hall, until it became a secret (tools/entry26.py): a green armour, and the same one in T. By Doom's own rule for an armour:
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

// MAP26's secret (tools/entry26.py): a megasphere, the same in T, and its picture in the pit; always taken, as Doom's
class AjarSideShelfMega : Megasphere
{
	Default
	{
		+NOGRAVITY -COUNTITEM
		Radius 2;
	}
}

class AjarSideShelfMegaT : Megasphere
{
	Default
	{
		+NOGRAVITY -COUNTITEM +ROLLSPRITE +ROLLCENTER
		Radius 8;
	}
}

// MAP25 AFTER shows MAP26's hall before MAP26 (tools/entry26.py, niche25): the megasphere in the niche there, out of reach,
// so its look alone: no pick-up, counted as nothing
class AjarSideShelfMegaSeen : Actor
{
	Default
	{
		Radius 2;
		Height 25;
		+NOINTERACTION +NOBLOCKMAP +NOGRAVITY +NOTONAUTOMAP
	}
	States
	{
	Spawn:
		MEGA ABCD 6 Bright;
		Loop;
	}
}

class AjarSideShelfMegaPit : AjarSideShelfArmorPit
{
	States
	{
	Spawn:
		MEGA ABCD 6 Bright;
		Loop;
	}
}

// and in the hall as T's standing frame shows it (the chunk of U behind T's wall): U's up is T's -y there, so the picture
// lies flat, its foot toward the room: across the way he looks right after the move back (up, his head to the west)
class AjarSideShelfMegaBack : AjarSideShelfMegaPit {}

// MAP22's room 106 (tools/side22.py): the niche's thing is key 1 itself (AjarKey1, in U and in T: PlaceShelf kind 4); its
// pictures in the pit and behind T's standing frame, as the megasphere's
class AjarSideShelfKeyPit : AjarSideShelfArmorPit
{
	States
	{
	Spawn:
		AJK1 A -1;
		Stop;
	}
}

// The hatch over MAP26's lying frame (tools/entry26.py) and over the one in MAP22's lobby (tools/side22.py, hatch): shut, a
// solid 3D floor in the hole, flush with the hall's floor.
// USE at its edge from outside (the lines' Thing_Activate) opens it, once and for good: the 3D floor's control sector is
// moved away under everything, the leaf lies folded beside the hole (a sector raised, its floor the leaf's underside: the
// flat and panning of the control sector's own floor).
// Rough: no motion, a sound. Not while somebody alive stands on it; what lies on it is swept off its west end. The frame
// is a counted secret, given when he first stands in T: the T of the frame it lies over (`turn`; its footprint is the turn's
// own in MAP26, in MAP22's lobby, whose map has three frames, the lobby's: AjarSideLobby).
class AjarSideHatch : Actor
{
	double user_x1, user_y1, user_x2, user_y2;      // the hole
	int user_ctag, user_leaftag, user_leafh;
	bool open, found;
	int refusals;
	AjarSideTurn turn;
	AjarSideLobby lobby;                            // (none: the turn has T's footprint itself)
	Default
	{
		Radius 1;
		Height 1;
		+NOINTERACTION +NOBLOCKMAP +NOGRAVITY +INVISIBLE +NOTONAUTOMAP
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
		level.total_secrets++;
		let it = ThinkerIterator.Create("AjarSideTurn");
		AjarSideTurn t;
		while (t = AjarSideTurn(it.Next())) if (t.HasFrame() && t.InFrameU(t.L2(((user_x1 + user_x2) / 2, (user_y1 + user_y2) / 2)))) turn = t;
		if (!turn || turn.user_ty2 > turn.user_oy) return;
		it = ThinkerIterator.Create("AjarSideLobby");
		lobby = AjarSideLobby(it.Next());
	}
	bool InT(Vector3 p) { return lobby ? lobby.InT(p) : turn && turn.InT(p); }
	override void Tick()
	{
		if (found || !turn) return;
		let mo = players[consoleplayer].mo;
		if (!mo || mo.health <= 0 || !InT(mo.pos) || mo.pos.z > mo.floorz + 0.01) return;
		found = true;
		level.GiveSecret(mo);
	}
	bool Over(Actor a, double r) { return a.pos.x + r > user_x1 && a.pos.x - r < user_x2 && a.pos.y + r > user_y1 && a.pos.y - r < user_y2; }
	override void Activate(Actor activator)
	{
		if (open || !activator || !activator.player) return;
		Sector s = level.sectors[level.CreateSectorTagIterator(user_ctag).Next()];
		double top = s.ceilingplane.ZatPoint(s.centerspot);     // (its own z is the hole's floor)
		Array<Actor> lying;
		let bi = BlockThingsIterator.CreateFromPos((user_x1 + user_x2) / 2, (user_y1 + user_y2) / 2, top - 64, 256, 160, false);
		while (bi.Next())
		{
			Actor a = bi.thing;
			if (!a || a.pos.z > top + 24) continue;
			if (a.bSolid && a.health > 0 && Over(a, a.radius))
			{
				refusals++;
				activator.A_StartSound("*usefail", CHAN_VOICE);
				return;
			}
			if ((a.bCorpse || a is "Inventory") && Over(a, 0)) lying.Push(a);
		}
		open = true;
		s.MoveFloor(4000, s.floorplane.PointToDist(s.centerspot, -1004), -1, -1, false, true);
		s.MoveCeiling(4000, s.ceilingplane.PointToDist(s.centerspot, -1000), -1, -1, false);
		Sector lf = level.sectors[level.CreateSectorTagIterator(user_leaftag).Next()];
		double z = lf.floorplane.ZatPoint(lf.centerspot) + user_leafh;
		lf.SetTexture(Sector.floor, s.GetTexture(Sector.floor));
		lf.SetXOffset(Sector.floor, s.GetXOffset(Sector.floor));
		lf.SetYOffset(Sector.floor, s.GetYOffset(Sector.floor));
		lf.MoveFloor(64, lf.floorplane.PointToDist(lf.centerspot, z), -1, 1, false, true);
		for (int i = 0; i < lying.Size(); i++)
		{
			Vector2 to = (user_x1 - 24, clamp(lying[i].pos.y, user_y1 + 8, user_y2 - 8));
			lying[i].SetOrigin((to, level.PointInSector(to).floorplane.ZatPoint(to)), false);
		}
		A_StartSound("doors/dr2_open", CHAN_BODY);
	}
}

class AjarSide : EventHandler
{
	const ROLL_TICS = 24;           // the roll a move leaves is eased to nothing over this many tics
	const ROLL_SIGN = 1.0;          // GZDoom's roll against the turned view's (measured in the side lab)
	const SPAN_TICS = 14;           // S6: the move back's span
	const SPAN_FACE = 270.0;        // ... he ends facing this (south: the room's door)
	const SHELF_R = 2;              // the radius of the niche's key in U (side22.py: 22 in, touched under 18)
	const SPAN_RIM = 16.0;          // ... his middle this far south of the hole's south edge
	bool hold;                      // the tests pose the player in U or T without being moved
	int frameIns, frameInTic, frameBacks, frameBackTic;
	double lastVelZ;                // his fall speed last tic (the tic he lands in the hole, the move takes it)
	double rollFrom;
	int rollLeft;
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
	Actor shelfBack;                // (kinds 3, 4: the same behind T's standing frame, a picture)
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
		Place(mo, t.TL(rEye), t.TLA(rView.x), rView.y, rView.z, t.TLV(rVel));
		frameIns++;
		frameInTic = level.maptime;
	}
	void FrameBack(PlayerPawn mo, AjarSideTurn t)
	{
		let pl = mo.player;
		Vector3 eye = (mo.pos.x, mo.pos.y, pl.viewz);
		preEye = eye; preVel = mo.vel; preAngle = mo.angle; prePitch = mo.pitch; preRoll = mo.roll;
		FrameBackView(t, t.TL(eye), t.TLV(mo.vel), t.TLA(mo.angle), mo.pitch, mo.roll);
		Place(mo, t.LI(rEye), t.LAI(rView.x), rView.y, rView.z, t.LVI(rVel));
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
		Vector2 at = t.LI2((x, y));
		double fz = level.PointInSector(at).floorplane.ZatPoint(at);
		// (MAP26: the stair's first step reaches under his box there; with somebody standing at the rim he has to stand as high
		// as he would step, or neither can move out of the other)
		if (t.user_yaw == 90)
		{
			bool taken = false;
			let it = BlockThingsIterator.CreateFromPos(at.x, at.y, fz, 80, 48, false);
			while (it.Next())
			{
				Actor o = it.thing;
				if (o.bSolid && !o.player && abs(o.pos.x - at.x) < o.radius + 16 && abs(o.pos.y - at.y) < o.radius + 16 && o.pos.z < fz + 56 && o.pos.z + o.height > fz) taken = true;
			}
			for (int i = 0; taken && i < 4; i++)
			{
				Vector2 c = at + ((i & 1) ? 15.9 : -15.9, (i & 2) ? 15.9 : -15.9);
				fz = max(fz, level.PointInSector(c).floorplane.ZatPoint(c));
			}
		}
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
		if (spanT) { e = spanT.LI(e); v.x = spanT.LAI(v.x); }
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
	// until 2026-12-22 MAP22's) a soulsphere, or (2) a green armour, or (3, MAP26) a megasphere, or (4, MAP22) key 1: the
	// real AjarKey1 in both, made small. The tests may place it again.
	void PlaceShelf(AjarSideTurn t)
	{
		if (shelfU) shelfU.Destroy();
		if (shelfT) shelfT.Destroy();
		if (shelfPit) shelfPit.Destroy();
		if (shelfBack) shelfBack.Destroy();
		Vector3 u = (t.user_shelfx, t.user_shelfy, t.user_shelfz);
		if (t.user_shelfkind >= 1 && t.user_shelfkind <= 4)
		{
			class<Inventory> cu = "AjarSideShelfSoul", ct = "AjarSideShelfSoulT";
			if (t.user_shelfkind == 2) { cu = "AjarSideShelfArmor"; ct = "AjarSideShelfArmorT"; }
			if (t.user_shelfkind == 3) { cu = "AjarSideShelfMega"; ct = "AjarSideShelfMegaT"; }
			if (t.user_shelfkind == 4) { cu = "AjarKey1"; ct = "AjarKey1"; }
			shelfU = Inventory(Actor.Spawn(cu, t.LI(u)));
			// in T: lying in the niche's tray, drawn rolled with its middle where the turned sphere's is (user_shelft*;
			// WorldOffset moves the picture, not the thing). The thing itself hangs in the tray with its top 4 over T's
			// floor (z 0): a pick-up wholly under his feet is passed over, never touched (P_CheckPosition's PASSMOBJ)
			Vector3 m = t.TL((t.user_shelftx, t.user_shelfty, t.user_shelftz));
			double fz = t.user_shelffz + 4 - GetDefaultByType(ct).Height;
			shelfT = Inventory(Actor.Spawn(ct, (m.xy, fz)));
			shelfT.roll = 90;
			if (t.user_shelfkind == 4)
			{
				shelfU.A_SetSize(SHELF_R, -1);          // (out of his reach by the niche's depth, as the soulsphere was)
				shelfT.A_SetSize(8, -1);
				shelfU.bNoGravity = shelfT.bNoGravity = true;
				shelfT.bRollSprite = shelfT.bRollCenter = true;
			}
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
			if (t.user_shelfkind >= 2)
			{
				class<Actor> cp = "AjarSideShelfArmorPit";
				if (t.user_shelfkind == 3) cp = "AjarSideShelfMegaPit";
				if (t.user_shelfkind == 4) cp = "AjarSideShelfKeyPit";
				shelfPit = Actor.Spawn(cp, t.LI(t.Pit((u.x + mid, t.user_y0 - t.user_shelftz * t.K(), (t.user_shelfty - t.user_oy) / t.K()))));
				shelfPit.angle = t.LAI(180);
				if (t.user_shelfkind >= 3)
				{
					class<Actor> cb = "AjarSideShelfMegaBack";
					if (t.user_shelfkind == 4) cb = "AjarSideShelfKeyPit";
					Vector3 b = t.TL(t.FrameT((u.x, u.y, u.z + mid)));
					shelfBack = Actor.Spawn(cb, (b.x, b.y + mid, b.z));
					shelfBack.angle = 270;
				}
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
		if (shelfU && gu) shelfU = null;                // (a key is the player's own thing from then on)
		if (shelfT && gt) shelfT = null;
		if (shelfPit && (gu || gt)) shelfPit.Destroy();
		if (shelfBack && (gu || gt)) shelfBack.Destroy();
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
			if (t.InFrameU(t.L2(mo.pos.xy)) && eye.z < t.user_fzm && mo.vel.z <= 0) { FrameIn(mo, t); return true; }
			if (t.InFrameT(t.TL2(mo.pos.xy))) { FrameBack(mo, t); return true; }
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
