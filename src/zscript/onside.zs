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
//   S5  The lying frame (SIDE2, PLAN.md "The side lab: the lying frame, in and back"; SIDEE, Entryway's hall, "The side
//       lab: the lying frame in Entryway's hall", its floor at 8: user_fe is then the plane's depth under U's z 0, not
//       under the floor; MAP22's room 106, S7): a bare frame lying in U's
//       floor. U is then an ordinary room (its door turns nothing: user_nowaya; the tests turn way A on by wayATest).
//       He drops into the hole; when his eye passes the move's plane (user_fzm under U's floor) he is moved by P out of
//       the same frame standing in T's wall (U's floor), its south end at the sill: P is T's own turn undone (U's -z is
//       T's +y, x kept), the eye, view and speed turned as S2 turns them. Back: his middle past the standing frame's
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
//   S4  Things in T: the lamp in three looks (AjarSideLampTurned, args[0]: 0 a rolled sprite facing the eye, 1 a flat
//       sprite, 2 a rolled wall sprite; the body is box B's lamp, built); the imp on its wall (AjarSideImp, a card about
//       its own up axis), box B's as played and the tests' (MODE 5, 6); the pickup.

// One per box: its numbers (map_side.py writes them).
class AjarSideTurn : Actor
{
	int user_oy, user_sx, user_nx, user_dx, user_f2, user_holetag, user_opentex,
		user_closedtex, user_leafx, user_leafdir, user_lamp,
		user_lidtag, user_lidplain, user_lidc1, user_lidt1, user_lidc2, user_lidt2,     // the lid's sectors and pictures
		user_lidceil;       // 1: the lid is a slab's top (3D floor), its picture its control sector's ceiling's
	double user_k;          // the stretch of the copy (0: none): T is built as S^-1 R S U, S = (1, 1, k) (step 2)
	double user_holeopenz, user_holeclosedz;    // the hole's floor open and shut, as built
	// (step 2: any place turned about the x axis, by map_side.py, map_side2.py: SIDE's boxes give these too)
	int user_y0;            // U's wall that is T's floor (its y): U's (x, y, z) is T's (x + dx, oy + k z, (y0 - y) / k)
	int user_ux1, user_uy1, user_ux2, user_uy2;     // U: who is in this box is moved into T
	double user_tx1, user_tx2, user_ty2;            // T's footprint (x1..x2, oy..ty2)
	double user_hx1, user_hx2, user_hy2;            // the floor frame's hole in T (hx1..hx2, oy..hy2)
	int user_nowaya;        // 1: U is an ordinary room, its door does not turn him (SIDE2 since the lying frame)
	double user_fx1, user_fy1, user_fx2, user_fy2;  // the lying frame's hole in U's floor (SIDE2; none: fx2 0)
	double user_fzm, user_fe, user_fzs;             // the move's plane in U (a height), T's recess behind the standing
	                                                // frame in U's measure, the standing frame's sill in T
	double user_dpx, user_dpy;                      // the pit (what the hole's floor portal shows) lies moved by this
	double user_shelfx, user_shelfy, user_shelfz;   // S6: the stimpack on the niche's sill in U (none: shelfz 0)
	int user_shelfkind;                             // the niche's thing: 0 the lab's stimpack, 1 a soulsphere (MAP22), 2 a
	                                                // green armour, 3 a megasphere (MAP26)
	double user_shelftx, user_shelfty, user_shelftz;// kinds 1 to 3: the thing's middle in T (drawn there, lying in the tray)
	double user_shelffz;                            // ... and T's floor beside the tray
	int user_yaw;                                   // S7: 180, the local frame is the map's turned half about the vertical
	                                                // (90: a quarter, U only; below)
	double user_cx2, user_cy2;                      // ... through (cx2 / 2, cy2 / 2)
	double user_vcap;                               // S5: the move caps his speed out of T's wall (local +y) at this, a
	                                                // tic (0: none; SIDE3's A: he steps out onto its ledge, onsidelobby.zs)
	bool frameCopies;                               // BLUE's look in the two copies made (as at the start: not synced)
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
	// the floor frame's portal plane in T (U's y + 400: the frame's line, 16 behind the north wall)
	double PortalZ() { return -16 / K(); }
	// U: the box and its two recesses, up to their portal lines (the far side's at y - 16, the frame's at y + 400)
	bool InU(Vector3 p) { return p.x > user_ux1 && p.x < user_ux2 && p.y > user_uy1 && p.y < user_uy2; }
	// T: its footprint (the box and the halls' openings turned)
	bool InT(Vector3 p) { return p.x > user_tx1 && p.x < user_tx2 && p.y > user_oy && p.y < user_ty2; }
	bool InHole(Vector2 p, double grow = 0)
	{
		return p.x > user_hx1 - grow && p.x < user_hx2 + grow && p.y > user_oy - grow && p.y < user_hy2 + grow;
	}
	// the leaf lying flush beside the hole: x from the hinge (leafx) 64 along leafdir, y 0..96
	bool OnLid(Vector2 p)
	{
		double x1 = user_dx + user_leafx, x2 = x1 + 64 * user_leafdir;
		return p.x > min(x1, x2) && p.x < max(x1, x2) && p.y > user_oy && p.y < user_hy2;
	}
	string TexName(int n) { return String.Format("AJSD%04d", n); }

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

	// S5: P, U -> T through the lying frame, and back (map_side2.py's PT)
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
// S5: BLUE's leaf as the pit shows it (upside down and the other way round: U turned half about x) and the glows of the
// two copies of the lying frame (the pit, and U behind T's standing frame), as at the start
class AjarSideCopyLeaf : Actor
{
	Default
	{
		Radius 8;
		Height 1;
		+NOGRAVITY +NOBLOCKMAP +NOINTERACTION +WALLSPRITE +XFLIP +YFLIP
	}
	States
	{
	Spawn:
		AJD1 A -1;
		Stop;
	}
}

class AjarSideCopyGlow : Actor
{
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
}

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

// An imp that keeps U's down in T (PLAN.md, "The side lab: the imp on its wall"): it stands on the wall that was U's
// floor (T's y = wallY), its down -y, and is the upright imp of U turned, in all it does:
//   Drawn: a card about its own up axis (+y), feet at the wall, turned about y toward the eye each tic, as Doom turns an
//     upright imp's card about z: a flat sprite (angle, pitch and roll the card's turn; WorldOffset puts its pivot,
//     the sprite's own origin, at the feet on the wall), scaled so that under the engine's 1.2 it is the upright card
//     turned (along y k per texel row, across sqrt(sin^2 b + cos^2 b / k^2) per column, b the eye's bearing as in U).
//     Its rotation frame by that bearing against its facing in the wall's plane (SPRITEANGLE). Near its axis (the eye
//     less than 30 degrees off it) the head leans away from the eye, about the card's columns, until the axis is 30
//     off the eye's line, at most 30: never drawn edge-on. The lean's direction turns at most 30 degrees a tic.
//   A body that is the drawn one: a box from the wall out to the head (Radius 34.2: TROOA1's 57 rows times 1.2 over 2),
//     34.2 thick in z (its 41 columns over 1.2).
//   It walks in the wall's plane (x, z) as A_Chase walks an imp in U (8 a step, eight directions, Doom's choice of
//     direction), each step tried by the engine's TryMove against T (walls, the rib, 3D floors), never in y. A_Chase
//     itself (CHF_DONTMOVE) makes its decisions: to throw, to claw, to look, its sounds.
//   Its ball leaves from the drawn chest toward his middle; its corpse stays lying against its wall.
// Box B's T in the map as played has one (AjarSide.PlaceThings); the tests (MODE 5, 6) put their own in box A.
class AjarSideImp : DoomImp
{
	const BODY_LEN = 57;            // TROOA1's rows: the body's length out of the wall is k times this
	const BODY_WIDE = 41;           // TROOA1's columns: its thickness in z is this over k
	const CARD_HALF = 32;           // the widest frame's reach to one side of its origin (TROOG3: 59 wide, 27 left of it)
	const CHEST_Z = 32;              // where Doom's imp throws from: 32 over its feet
	double wallY;
	bool onWall;
	AjarSideTurn turn;
	double wa;                      // its facing in the wall's plane, as an angle in U
	int wdir;                       // its walk's direction in that plane (0..7 as Doom's, 8 none)
	double bodyH;                   // its body's thickness in z (the height it was given: a corpse keeps it)
	Vector3 feet;                   // the card's pivot this tic: the sprite's origin on the wall (for the tests)
	double bearing;                 // the card's bearing about its up axis this tic (the eye's, followed), as an angle in U
	const LEAN_MIN = 30;            // the card's axis never nearer the eye's line than this (drawn at half its length or more)
	const LEAN_MAX = 30;            // the head's lean at most (37.2 of TROOI's 74.4 to the side)
	const LEAN_STEP = 30;           // the lean's direction turns at most this a tic (half a turn in 6 tics)
	const LEAN_HOLD = 2;            // within this of its axis the eye's bearing is not used: the last one is kept
	const RES_X = 50;               // the leaning card's reach from its body's middle in x (sqrt(37.2^2 + 32^2) = 49.1)
	const RES_Z = 46;               // and in z (sqrt(37.2^2 + (32 / 1.2)^2) = 45.8)
	double leanDir, leanTo, leanTurn, lean, eyeAxis;
	Vector3 upDir, poseEye;
	bool posed, poseHeld;           // (poseHeld: the tests keep a pose for a picture)
	int steps, refused;
	Default
	{
		-FLOAT -FLOORCLIP
		+NOGRAVITY +DONTFALL +DROPOFF +NODAMAGETHRUST +LOOKALLAROUND +FLATSPRITE +SPRITEANGLE
		Radius 34.2;
		Height 34.2;
		MaxStepHeight 0;
	}
	States
	{
	See:
		TROO AABBCCDD 3 A_SideChase;
		Loop;
	Melee:
	Missile:
		TROO EF 8 A_SideFace;
		TROO G 6 A_SideAttack;
		Goto See;
	}

	double K() { return turn ? turn.K() : 1.0; }
	// put it on box t's wall: feet (T) its feet on the wall (y the wall's face, z its middle), facing an angle in U
	void Init(AjarSideTurn t, Vector3 f, double facing)
	{
		turn = t;
		wallY = f.y;
		onWall = true;
		wa = facing;
		wdir = 8;
		double k = K();
		A_SetSize(BODY_LEN * k / 2, BODY_WIDE / k);
		bodyH = height;
		SetOrigin((f.x, wallY + radius, f.z - bodyH / 2), false);
		ClearInterpolation();
		Pose();
	}
	double MidZ() { return pos.z + bodyH / 2; }
	// the bearing of a point about its up axis, as an angle in U (T's -z is U's y, k times)
	double BearingOf(Vector3 p) { return VectorAngle(p.x - pos.x, -K() * (p.z - MidZ())); }

	override void Tick()
	{
		if (onWall) vel = (0, 0, 0);
		Super.Tick();
		if (bDestroyed || !onWall) return;
		if (abs(pos.y - (wallY + radius)) > 1e-6) SetOrigin((pos.x, wallY + radius, pos.z), true);
		if (!poseHeld) Pose();
	}

	// the card turned toward the eye (players[consoleplayer].camera), and leaning its head away from the eye near its axis
	void Pose()
	{
		Actor cam = players[consoleplayer].camera;
		if (!cam) return;
		Vector3 eye = (cam.pos.xy, cam.player ? cam.player.viewz : cam.pos.z + cam.height / 2);
		poseEye = eye;
		double k = K();
		// a: the angle between its up axis (+y from its feet's point on the wall) and the line from there to the eye
		Vector3 base = (pos.x, wallY, MidZ());
		Vector3 d = eye - base;
		double dl = d.Length();
		eyeAxis = dl > 1e-6 ? acos(clamp(d.y / dl, -1, 1)) : 0;
		// The card's turn and its lean go together: the lean is about the card's own columns (its feet's edge stays on the
		// wall), away from the side the card faces. The side it should face is the eye's bearing as in U (the upright
		// card turned, as before); in T's (x, z) the card's face for bearing b is (cos b, -k sin b), the lean the other way.
		// Its direction (leanDir, an angle in T's x-z plane: x = cos, z = sin) follows the eye's by at most LEAN_STEP a tic,
		// and keeps its target while the eye is within LEAN_HOLD of the axis (there the bearing is not defined).
		if (!posed || eyeAxis >= LEAN_HOLD)
		{
			double b = (!posed && eyeAxis < LEAN_HOLD) ? bearing : BearingOf(eye);
			leanTo = VectorAngle(-cos(b), k * sin(b));
		}
		if (!posed) leanDir = leanTo;
		leanTurn = Actor.DeltaAngle(leanDir, leanTo);
		leanTurn = clamp(leanTurn, -LEAN_STEP, LEAN_STEP);
		leanDir = Actor.Normalize180(leanDir + leanTurn);
		posed = true;
		// the card's bearing (as in U) is the one whose face is opposite the lean; its rotation frame by it
		bearing = VectorAngle(-cos(leanDir), sin(leanDir) / k);
		SpriteAngle = Actor.Normalize180(bearing + 180 - wa);
		double sb = sin(bearing), cb = cos(bearing);
		Vector3 col = (-sb, 0, -cb / k);
		double sx = col.Length();
		// the lean: the least turn of +y toward leanDir that puts the card's axis LEAN_MIN or more off the eye's line,
		// at most LEAN_MAX (none while the eye is LEAN_MIN or more off the axis: the card is upright, as before)
		Vector3 l = (cos(leanDir), 0, sin(leanDir));
		lean = 0;
		if (dl > 1e-6 && d.y / dl > cos(LEAN_MIN))
		{
			double dy = d.y / dl, q = (l.x * d.x + l.z * d.z) / dl;
			double r = sqrt(dy * dy + q * q);
			if (r > cos(LEAN_MIN)) lean = atan2(q, dy) + acos(clamp(cos(LEAN_MIN) / r, -1, 1));
			lean = clamp(lean, 0, LEAN_MAX);
		}
		upDir = (0, cos(lean), 0) + l * sin(lean);
		// The flat sprite lies in the map's plane, its columns along +x, its rows along +y (-y with Scale.y < 0) from its
		// origin, and is turned about its pivot by M = Ry(270 - angle) Rx(-pitch) Ry(-roll) in the renderer's axes
		// (X, Y, Z) = (x, z, y) (hw_sprites.cpp CalculateVertices). So M takes X to the card's columns' direction and Z to
		// its up (the rows' -y): angle, pitch and roll are M's Y-X-Y angles. Unleaned this gives angle 0, roll -90 and
		// pitch the card's turn, as before (the columns' sense measured: MODE 6's pairs from the side).
		// Scale.y is negative: the renderer without clip planes (GLES, his and the tests') cuts a sprite in a sector with
		// 3D floors by its upright heights and then draws what is left over, here one row smeared across the whole card
		// (hw_sprites.cpp SplitSprite, then PutSprite; the side lab's step 1: "a flat sprite is drawn as one row
		// smeared"); with the heights upside down it cuts nothing and draws the card once.
		Vector3 cg = (col.x / sx, col.z / sx, col.y / sx), ug = (upDir.x, upDir.z, upDir.y);
		Vector3 ng = ug cross cg;
		double bb = acos(clamp(ng.y, -1, 1)), aa, cc;
		if (sin(bb) > 1e-6)
		{
			aa = atan2(ng.x, ng.z);
			cc = atan2(cg.y, -ug.y);
		}
		else
		{
			// the card flat in the map's plane (unleaned, the eye straight along the wall): only aa + cc (or cc - aa) is
			// fixed; keep the angle it had
			aa = 270 - angle;
			cc = ng.y > 0 ? atan2(ug.x, cg.x) - aa : atan2(ug.x, cg.x) + aa;
		}
		angle = Actor.Normalize180(270 - aa);
		pitch = Actor.Normalize180(-bb);
		roll = Actor.Normalize180(-cc);
		Scale = (sx, -k);
		// the pose is set afresh each tic: no turning between two of them (the renderer would interpolate the three angles
		// one by one, which is not the turn between the two poses); its place is still drawn between tics
		Vector3 pv = Prev;
		ClearInterpolation();
		Prev = pv;
		// its feet on the wall: the sprite's lowest row at the wall's face (Doom raises an upright sprite that reaches
		// below the floor the same way; a corpse's too here, so nothing drawn is in the wall)
		TextureID tex;
		bool mir;
		[tex, mir] = CurState.GetSpriteTexture(Rot16());
		// The renderer puts a flat sprite's column (width - left offset) at its pivot, not its left offset (a mirrored
		// frame's the other way about; measured, MODE 6's pairs): the pivot is moved along the columns by the
		// difference, so that the sprite's own origin is at its feet as Doom draws the upright imp.
		double below = 0, shift = 0;
		if (tex.IsValid())
		{
			Vector2 size = TexMan.GetScaledSize(tex), ofs = TexMan.GetScaledOffset(tex);
			below = max(0, size.y - ofs.y);
			shift = (mir ? -1 : 1) * (size.x - 2 * ofs.x);
		}
		feet = base + upDir * (k * below);
		WorldOffset = feet + col * shift - pos;
	}
	// the rotation (of 16, as the renderer counts) SpriteAngle shows
	int Rot16() { return int(((SpriteAngle + 202.5) % 360 + 360) % 360 / 22.5) % 16; }
	// a corner of the card in T this tic (0, 1 the head's end, 2, 3 the feet's; the tests: nothing drawn in a wall)
	Vector3 Corner(int i)
	{
		TextureID tex;
		bool mir;
		[tex, mir] = CurState.GetSpriteTexture(Rot16());
		Vector2 size = (0, 0), ofs = (0, 0);
		if (tex.IsValid()) { size = TexMan.GetScaledSize(tex); ofs = TexMan.GetScaledOffset(tex); }
		double k = K(), sb = sin(bearing), cb = cos(bearing);
		Vector3 col = (-sb, 0, -cb / k), up = upDir * k;
		double l = mir ? -(size.x - ofs.x) : -ofs.x;            // the columns' first, from the origin
		double across = (i & 1) ? l + size.x : l;
		double along = i < 2 ? ofs.y : ofs.y - size.y;
		return feet + col * across + up * along;
	}
	// the card's columns' and up's directions as the renderer turns the flat sprite by angle, pitch and roll (the tests:
	// the three angles give the card meant); which 0 the columns, 1 the up
	Vector3 DrawnAxis(int which)
	{
		// M = Ry(270 - angle) Rx(-pitch) Ry(-roll) in (X, Y, Z) = (x, z, y), applied to X (columns) or Z (up)
		Vector3 v = which ? (0, 0, 1) : (1, 0, 0);
		v = RotY(v, -roll);
		v = RotX(v, -pitch);
		v = RotY(v, 270 - angle);
		return (v.x, v.z, v.y);
	}
	static Vector3 RotY(Vector3 v, double t) { return (cos(t) * v.x + sin(t) * v.z, v.y, -sin(t) * v.x + cos(t) * v.z); }
	static Vector3 RotX(Vector3 v, double t) { return (v.x, cos(t) * v.y - sin(t) * v.z, sin(t) * v.y + cos(t) * v.z); }

	// --- its walk in the wall's plane: Doom's P_Move, P_TryWalk and P_NewChaseDir, in (x, z) ------------------------------
	// one step of the imp's speed in direction d (0 east, 2 U's north: T's -z)
	bool WallStep(int d)
	{
		if (d >= 8) return false;
		double a = d * 45;
		return WallTo(pos.x + speed * cos(a), pos.z - speed * sin(a) / K());
	}
	// the body to (nx, nz) on its wall, if T lets it: the engine's own move (lines, things, 3D floors and the floor and
	// ceiling where it would be), no step up (MaxStepHeight 0), and room for the card leaning any way: RES_Z to either
	// side in z (the floor and ceiling there), RES_X in x (the body's box moved by the difference, lines and 3D floors
	// only). A step out of a place short of that room is let through when it goes away from what is too near.
	bool WallTo(double nx, double nz)
	{
		Vector3 old = pos;
		steps++;
		SetZ(nz);
		bool ok = TryMove((nx, old.y), 1);
		double mz = nz + bodyH / 2, ox = RES_X - radius;
		ok = ok && abs(pos.z - nz) < 1e-6 && abs(pos.y - old.y) < 1e-6 && nz >= floorz - 1e-6 && nz + height <= ceilingz + 1e-6
			&& (mz - RES_Z >= floorz - 1e-6 || nz > old.z) && (mz + RES_Z <= ceilingz + 1e-6 || nz < old.z)
			&& (nx > old.x || CheckMove((nx - ox, old.y), PCM_NOACTORS)) && (nx < old.x || CheckMove((nx + ox, old.y), PCM_NOACTORS));
		if (!ok)
		{
			SetOrigin(old, true);
			refused++;
		}
		return ok;
	}
	bool TryWalk(int d)
	{
		wdir = d;
		if (!WallStep(d)) return false;
		movecount = random[AjarSideImp](0, 15);
		return true;
	}
	void NewWallDir()
	{
		if (!target) return;
		double dx = target.pos.x - pos.x;
		double dy = -K() * (target.pos.z + target.height / 2 - MidZ());          // as U's y
		int olddir = wdir, turnaround = wdir < 8 ? (wdir + 4) % 8 : 8;
		int d1 = dx > 10 ? 0 : dx < -10 ? 4 : 8;
		int d2 = dy < -10 ? 6 : dy > 10 ? 2 : 8;
		if (d1 != 8 && d2 != 8)
		{
			int dd = dy < 0 ? (dx > 0 ? 7 : 5) : (dx > 0 ? 1 : 3);
			if (dd != turnaround && TryWalk(dd)) return;
		}
		if (random[AjarSideImp](0, 255) > 200 || abs(dy) > abs(dx)) { int t = d1; d1 = d2; d2 = t; }
		if (d1 == turnaround) d1 = 8;
		if (d2 == turnaround) d2 = 8;
		if (d1 != 8 && TryWalk(d1)) return;
		if (d2 != 8 && TryWalk(d2)) return;
		if (olddir != 8 && TryWalk(olddir)) return;
		if (random[AjarSideImp](0, 255) & 1) { for (int d = 0; d < 8; d++) if (d != turnaround && TryWalk(d)) return; }
		else { for (int d = 7; d >= 0; d--) if (d != turnaround && TryWalk(d)) return; }
		if (turnaround != 8 && TryWalk(turnaround)) return;
		wdir = 8;
	}

	// A_Chase on its wall: the engine decides (CHF_DONTMOVE), the walk and the turn toward it are here
	void A_SideChase()
	{
		if (!onWall) { A_Chase(); return; }
		if (wdir < 8)
		{
			wa = floor(wa / 45) * 45;
			double delta = Actor.DeltaAngle(wa, wdir * 45);
			if (delta < 0) wa -= 45;
			else if (delta > 0) wa += 45;
			wa = (wa % 360 + 360) % 360;
		}
		bool attacked = bJustAttacked;
		State was = CurState;
		int mc = movecount;         // (with CHF_DONTMOVE the engine counts it down itself while it is over 0)
		// (A_DoChase, not A_Chase: A_Chase with its default states drops the flags, engine p_enemy.cpp A_ChaseNative)
		A_DoChase(MeleeState, MissileState, CHF_DONTMOVE | CHF_NODIRECTIONTURN | CHF_NOPOSTATTACKTURN);
		if (bDestroyed || CurState != was || !target) return;
		if (attacked) { NewWallDir(); return; }
		if (mc <= 0 || !WallStep(wdir)) NewWallDir();
	}
	void A_SideFace()
	{
		if (!onWall) { A_FaceTarget(); return; }
		if (target) wa = BearingOf(target.pos + (0, 0, target.height / 2));
	}
	// Doom's A_TroopAttack from its drawn chest
	Vector3 Chest() { return (pos.x, wallY + K() * CHEST_Z, MidZ()); }
	void A_SideAttack()
	{
		if (!onWall) { A_TroopAttack(); return; }
		let targ = target;
		if (!targ) return;
		A_SideFace();
		if (CheckMeleeRange())
		{
			int damage = random[pr_troopattack](1, 8) * 3;
			A_StartSound("imp/melee", CHAN_WEAPON);
			int newdam = targ.DamageMobj(self, self, damage, "Melee");
			targ.TraceBleed(newdam > 0 ? newdam : damage, self);
			return;
		}
		Vector3 c = Chest();
		let b = SpawnMissileXYZ(c, targ, "DoomImpBall", false);
		if (!b) return;
		b.vel = (targ.pos + (0, 0, targ.height / 2) - c).Unit() * b.speed;
		b.angle = VectorAngle(b.vel.x, b.vel.y);
		b.CheckMissileSpawn(radius);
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

// The hatch over MAP26's lying frame (tools/entry26.py): shut, a solid 3D floor in the hole, flush with the hall's floor.
// USE at its edge from outside (the lines' Thing_Activate) opens it, once and for good: the 3D floor's control sector is
// moved away under everything, the leaf lies folded beside the hole (a sector raised, its floor the leaf's underside).
// Rough: no motion, a sound. Not while somebody alive stands on it; what lies on it is swept off its west end. The frame
// is a counted secret, given when he first stands in T.
class AjarSideHatch : Actor
{
	double user_x1, user_y1, user_x2, user_y2;      // the hole
	int user_ctag, user_leaftag, user_leafh;
	bool open, found;
	int refusals;
	AjarSideTurn turn;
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
		turn = AjarSideTurn(it.Next());
	}
	override void Tick()
	{
		if (found || !turn) return;
		let mo = players[consoleplayer].mo;
		if (!mo || mo.health <= 0 || !turn.InT(mo.pos) || mo.pos.z > mo.floorz + 0.01) return;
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
		lf.SetTexture(Sector.floor, TexMan.CheckForTexture("FLAT23", TexMan.Type_Any));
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
	const REACH = 96.0;             // hands in T: the floor within this of the eye
	const LOOK_DOWN = 20.0;         // ... while looking down by more than this
	const ROLL_SIGN = 1.0;          // GZDoom's roll against the turned view's (measured: onsidetest MODE 2)
	const LAMP_LOOK = 1;            // which of the turned lamp's three looks is shown in play
	const SPAN_TICS = 14;           // S6: the move back's span
	const SPAN_FACE = 270.0;        // ... he ends facing this (south: the room's door)
	const SPAN_RIM = 16.0;          // ... his middle this far south of the hole's south edge
	bool hold;                      // the tests pose the player in U or T without being moved
	bool wayATest;                  // the tests: way A on where U is an ordinary room (SIDE2 MODE 1, 2)
	int frameIns, frameInTic, frameBacks, frameBackTic;
	double lastVelZ;                // his fall speed last tic (the tic he lands in the hole, the move takes it)
	double rollFrom;
	int rollLeft;
	int moves, moveTic, backs, backTic, lastButtons;
	// the last move's numbers, for the tests: the eye and view before (upright) and after (turned or upright again)
	Vector3 preEye, postEye, preVel, postVel;
	double preAngle, prePitch, preRoll, postAngle, postPitch, postRoll;
	int handUses;
	string handSaid;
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
	Actor shelfBack;                // (kind 3: the same behind T's standing frame, a picture)
	AjarSideTurn spanT;             // the span's box (S7: its local frame)

	bool OnMap()
	{
		return level.mapname ~== "SIDE" || level.mapname ~== "SIDE2" || level.mapname ~== "SIDEE" || level.mapname ~== "MAP22"
			|| level.mapname ~== "SIDE3"                    // (the lobby on its side: onsidelobby.zs)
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
		Vector3 f = t.TurnD(SFwd(a, p)), u = t.TurnD(SUp(a, p, r));
		rView = SAngles(f, u);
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
		Vector3 f = t.BackD(SFwd(a, p)), u = t.BackD(SUp(a, p, r));
		Vector3 v = t.BackV(vel);
		Vector2 da = la.v2.p - la.v1.p, db = lb.v2.p - lb.v1.p;
		double turn = VectorAngle(db.x, db.y) - VectorAngle(da.x, da.y) + 180;
		Vector2 rel = Actor.RotateVector(ue.xy - la.v1.p, turn);
		rEye = (lb.v2.p + rel, ue.z - la.frontsector.floorplane.ZatPoint(la.v1.p) + lb.frontsector.floorplane.ZatPoint(lb.v2.p));
		f = (Actor.RotateVector(f.xy, turn), f.z);
		u = (Actor.RotateVector(u.xy, turn), u.z);
		rVel = (Actor.RotateVector(v.xy, turn), v.z);
		rView = SAngles(f, u);
		return true;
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
	// MAP22) a soulsphere, or (2) a green armour, or (3, MAP26) a megasphere. The tests may place it again.
	void PlaceShelf(AjarSideTurn t)
	{
		if (shelfU) shelfU.Destroy();
		if (shelfT) shelfT.Destroy();
		if (shelfPit) shelfPit.Destroy();
		if (shelfBack) shelfBack.Destroy();
		Vector3 u = (t.user_shelfx, t.user_shelfy, t.user_shelfz);
		if (t.user_shelfkind >= 1 && t.user_shelfkind <= 3)
		{
			class<Inventory> cu = "AjarSideShelfSoul", ct = "AjarSideShelfSoulT";
			if (t.user_shelfkind == 2) { cu = "AjarSideShelfArmor"; ct = "AjarSideShelfArmorT"; }
			if (t.user_shelfkind == 3) { cu = "AjarSideShelfMega"; ct = "AjarSideShelfMegaT"; }
			shelfU = Inventory(Actor.Spawn(cu, t.LI(u)));
			// in T: lying in the niche's tray, drawn rolled with its middle where the turned sphere's is (user_shelft*;
			// WorldOffset moves the picture, not the thing). The thing itself hangs in the tray with its top 4 over T's
			// floor (z 0): a pick-up wholly under his feet is passed over, never touched (P_CheckPosition's PASSMOBJ)
			Vector3 m = t.TL((t.user_shelftx, t.user_shelfty, t.user_shelftz));
			double fz = t.user_shelffz + 4 - GetDefaultByType(ct).Height;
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
			if (t.user_shelfkind >= 2)
			{
				class<Actor> cp = "AjarSideShelfArmorPit";
				if (t.user_shelfkind == 3) cp = "AjarSideShelfMegaPit";
				shelfPit = Actor.Spawn(cp, t.LI(t.Pit((u.x + mid, t.user_y0 - t.user_shelftz * t.K(), (t.user_shelfty - t.user_oy) / t.K()))));
				shelfPit.angle = t.LAI(180);
				if (t.user_shelfkind == 3)
				{
					Vector3 b = t.TL(t.FrameT((u.x, u.y, u.z + mid)));
					shelfBack = Actor.Spawn("AjarSideShelfMegaBack", (b.x, b.y + mid, b.z));
					shelfBack.angle = 270;
				}
			}
			return;
		}
		shelfU = Inventory(Actor.Spawn("AjarSideShelfStim", u));
		// in T, as SIDE's stimpack on its wall (PlaceThings): standing on the face its foot is on, drawn rolled
		Vector3 tp = t.Turned(u);
		shelfT = Inventory(Actor.Spawn("AjarSideShelfStimT", (tp.x, tp.y + 10, tp.z - 8)));
		shelfT.roll = 90;
	}
	// taken in one place, gone from the other
	void SyncShelf()
	{
		bool gu = !shelfU || shelfU.Owner != null, gt = !shelfT || shelfT.Owner != null;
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
		if (t.user_f2 <= 0) return;             // (no frame in T's floor: MAP22's room 106)
		let fr = FrameOf(t);
		if (!fr) return;
		int want = fr.door ? 1 : 2;
		if (want == 1 && fr.door) LeafFlat(t, fr.door);
		SyncLid(t, fr);
		if (t.shown == want) return;
		t.shown = want;
		double z = want == 1 ? t.user_holeopenz : t.user_holeclosedz;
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
		if (t.HasFrame() && !t.frameCopies) FrameCopies(t, fr);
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
			t.lid.SetOrigin(t.Turned((t.user_leafx + t.user_leafdir * 32, t.user_y0 - 1, 56)), false);
			if (fr.door && fr.door.glowR > 0)
				t.lid.A_AttachLight('glow', DynamicLight.PointLight, AjarDoor.glow[fr.door.Colour()], fr.door.glowR, fr.door.glowR, 0);
		}
	}

	// S5: the lying frame's two copies show BLUE as at the start (no syncing: PLAN.md, "The side lab: the lying frame"):
	// its leaf in the pit, and the glow where U's leaf has it in both
	void FrameCopies(AjarSideTurn t, AjarFrame fr)
	{
		t.frameCopies = true;
		if (!fr.door) return;
		let d = fr.door;
		Vector3 g = (t.user_leafx + t.user_leafdir * 32, t.user_y0 - 1, 56);
		let lf = Actor.Spawn("AjarSideCopyLeaf", t.Pit(d.pos));
		lf.sprite = d.sprite;
		lf.frame = 0;                                              // (AjarDoor's own `frame` is its AjarFrame: the leaf is frame A)
		lf.Scale = d.Scale;
		lf.angle = d.angle + 180;
		lf.SetOrigin(t.Pit(d.pos + (0, 0, d.Height)), false);      // upside down: its foot is the pit's image of its head
		if (d.glowR > 0)
		{
			let g1 = Actor.Spawn("AjarSideCopyGlow", t.Pit(g));
			g1.A_AttachLight('glow', DynamicLight.PointLight, AjarDoor.glow[d.Colour()], d.glowR, d.glowR, 0);
			let g2 = Actor.Spawn("AjarSideCopyGlow", t.FrameT(g));
			g2.A_AttachLight('glow', DynamicLight.PointLight, AjarDoor.glow[d.Colour()], d.glowR, d.glowR, 0);
		}
	}

	// U's leaf of the door hung in the north frame: flat against the wall beside the frame, as the lid lies in T.
	void LeafFlat(AjarSideTurn t, AjarDoor d)
	{
		Vector3 want = (t.user_leafx + t.user_leafdir * 32, t.user_y0 - 1, 0);
		if ((d.pos - want).Length() < 0.01) return;
		d.SetOrigin(want, false);
		d.angle = 90;
		d.Scale = (1, 1);
		d.ClearInterpolation();
	}

	// Box B's T as played (Vadim saw no imp in his play of step 1: it was the tests' only): the imp standing on the wall
	// that was U's floor (AjarSideImp), as MODE 5 puts it in box A, and a stimpack on that wall; both east of the line of
	// the fall (x 96..160) and of the floor's frame and its lid (x 96..224), the stimpack low by the east wall where he
	// can walk to it, the imp higher up the wall
	const IMP_U_X = 220;
	const IMP_U_Y = 200;            // (U's y from oy: the wall's height in T is (384 - y) / k)
	const STIM_U_X = 240;
	const STIM_U_Y = 340;
	AjarSideImp imp;
	AjarSideStim stim;
	void PlaceThings(AjarSideTurn t)
	{
		Vector3 ip = t.Turned((IMP_U_X, t.user_oy + IMP_U_Y, 0));
		imp = AjarSideImp(Actor.Spawn("AjarSideImp", ip));
		imp.Init(t, ip, 180);
		Vector3 tp = t.Turned((STIM_U_X, t.user_oy + STIM_U_Y, 0));
		stim = AjarSideStim(Actor.Spawn("AjarSideStim", (tp.x, tp.y + 10, tp.z - 8)));
		stim.roll = 90;
	}

	override void WorldLoaded(WorldEvent e)
	{
		if (!OnMap()) return;
		let ti = ThinkerIterator.Create("AjarSideTurn");
		AjarSideTurn t;
		while (t = AjarSideTurn(ti.Next()))
		{
			if (t.user_lamp == 1) PlaceThings(t);
			if (t.user_shelfz > 0) PlaceShelf(t);
		}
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
		SyncShelf();
		if (spanLeft > 0)
			SpanStep(mo);
		else if (!hold)
		{
			Vector3 eye = (mo.pos.x, mo.pos.y, mo.player.viewz);
			if (Frames(mo)) {}
			else if ((t = BoxOf(mo.pos, true)) && (!t.user_nowaya || wayATest)) MoveIn(mo, t);
			else if ((t = BoxOf(mo.pos, false)) && eye.z < t.PortalZ() && t.InHole(mo.pos.xy)) MoveOut(mo, t);
			if (rollLeft > 0)
			{
				rollLeft--;
				mo.roll = rollFrom * rollLeft / ROLL_TICS;
			}
			if ((buttons & BT_USE) && !(lastButtons & BT_USE) && (t = BoxOf(mo.pos, false))) Hands(mo, t);
		}
		lastButtons = buttons;
		lastVelZ = mo.vel.z;
	}
}
