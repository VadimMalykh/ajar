// MAP24's decor (tools/look24.py places them, tools/gfx_look24_<n>.py paints them): sprites in one of four looks,
// args[0] the look (1 The Proving House, 2 The Long Watch, 3 The Exposure Station, 4 The Institute), args[1] the time
// (0 NOW, 1 THEN, 2 BEFORE). Frames A, B, C (BEFORE, THEN, NOW) in look 1, D, E, F in look 2, G, H, I in look 3,
// J, K, L in look 4 (it has no BEFORE: J is never drawn). Not solid, not
// shot, no tid, counted for nothing: the level plays as without them. Only a look's build places them.
class AjarHangingDecor : Actor
{
	Default
	{
		Radius 8;
		Height 16;
		+NOBLOCKMAP
		+DONTSPLASH
		+NOTAUTOAIMED
		+NOINTERACTION
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		frame = (clamp(args[0], 1, 4) - 1) * 3 + (2 - clamp(args[1], 0, 2));
	}
}

class AjarHangingWatcher : AjarHangingDecor     // the instrument that watches a frame
{
	Default { Height 72; }
	States { Spawn: AJ47 A -1; Stop; }
}

class AjarHangingHeap : AjarHangingDecor        // materials BEFORE, stores THEN, what is left NOW
{
	Default { Height 40; }
	States { Spawn: AJ48 A -1; Stop; }
}

class AjarHangingBarrow : AjarHangingDecor      // something on wheels
{
	Default { Height 48; }
	States { Spawn: AJ49 A -1; Stop; }
}

// The builders' board BEFORE in yard A (PLAN.md, "MAP24: one history, as built"; tools/gfx_siteboard.py makes the model;
// tools/map_lefthanging.py, SITE_BOARD): seen only; what stops a body is a row of eight unseen blocks along it, laid when
// it begins (it stands square to the axes: the angle 90)
class AjarSiteBoard : Actor
{
	Default
	{
		Radius 8;
		Height 108;
		RenderRadius 128;
		+NOINTERACTION +NOBLOCKMAP +NOGRAVITY +DONTSPLASH +NOTELEPORT +NOTAUTOAIMED
	}
	States { Spawn: AJ4S A -1; Stop; }
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		Vector2 along = Actor.AngleToVector(angle - 90), back = -Actor.AngleToVector(angle);
		for (int k = 0; k < 8; k++) Actor.Spawn("AjarSiteBoardBlock", (pos.xy + along * (16 * k - 56) + back * 2, pos.z));
	}
}

class AjarSiteBoardBlock : Actor
{
	Default
	{
		Radius 8;
		Height 108;
		+SOLID +DONTTHRUST +NOBLOOD +NOTAUTOAIMED +DONTSPLASH
		-SHOOTABLE
	}
	States { Spawn: TNT1 A -1; Stop; }
}

// The photograph at the lodge (PLAN.md, "The photograph at the lodge: the design" and "..., as built"): BEFORE a plate
// camera on a tripod in yard B, lens to pier D (frame 144), whose shutter goes once, when a colour door is first hung
// there (AjarLeftHanging.TendCamera, map24.zs); from then on the photograph it took hangs in the lobby THEN and NOW.
// The camera is a body of sprite pieces with no sector (as eve27body.zs): three legs, the head, the box, the bed, the
// bellows, the lens board and its barrel, the dark cloth over the back. Its own thing (20213) is solid and unseen, radius
// 10; it lays the pieces round itself at its angle (the lens's way) when it begins. The pieces are drawn at twice the
// size (tools/gfx_photo.py: sprite AJCM, frames by PART_*) and shown at half.
class AjarCamera24 : Actor
{
	const LENS_Z = 55;                    // the lens's middle over the ground
	const LENS_F = 25.6;                  // ... and how far before the thing, along its angle
	Default
	{
		Radius 10;
		Height 66;
		+SOLID
		+DONTTHRUST
		+NOBLOOD
		+NOTAUTOAIMED
		+DONTSPLASH
		-SHOOTABLE
	}
	States { Spawn: TNT1 A -1; Stop; }
	Array<AjarCamPart> parts;
	int shots;                            // the shutter's clicks (the tests: once in a game)

	// a piece: kind 0 standing (+WALLSPRITE: its face to `ang`), 1 lying (+FLATSPRITE), 2 free (turns to the eye);
	// at f along the lens's way, r to its right, z over the ground (a standing piece's foot, a lying one's middle)
	AjarCamPart Piece(int kind, int fr, double f, double r, double z, double ang)
	{
		Vector2 fw = Actor.AngleToVector(angle), rt = Actor.AngleToVector(angle - 90);
		class<AjarCamPart> cls = kind == 0 ? "AjarCamPartWall" : kind == 1 ? "AjarCamPartFlat" : "AjarCamPart";
		let p = AjarCamPart(Actor.Spawn(cls, (pos.xy + fw * f + rt * r, pos.z + z)));
		p.frame = fr;
		p.angle = angle + ang;
		parts.Push(p);
		return p;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		// (frames: tools/gfx_photo.CAMERA_PARTS, in this order; f, r, z as there)
		for (int k = 0; k < 3; k++) Piece(0, 0, 0, 0, 0, 120 * k + 90);           // A the legs, each in its own plane
		Piece(1, 1, 0, 0, 45.5, 0);                                                // B the head
		Piece(0, 2, -10, 0, 46, 0);                                                // C the box's back (18 x 18)
		Piece(0, 3, 8, 0, 46, 0);                                                  // D its front, the bellows' mouth in it
		Piece(0, 4, -1, -9, 46, 90);                                               // E its sides
		Piece(0, 4, -1, 9, 46, 90);
		Piece(1, 5, 13.5, 0, 48.6, 0);                                             // F the bed under the bellows
		Piece(0, 6, 13.25, -5.5, 49.5, 90);                                        // G the bellows' sides (11 x 11)
		Piece(0, 6, 13.25, 5.5, 49.5, 90);
		Piece(1, 7, 13.25, 0, 60.5, 0);                                            // H the bellows' top
		Piece(0, 8, 18.5, 0, 49, 0);                                               // I the lens board (12 x 12)
		Piece(0, 9, 22, 0, LENS_Z - 3.5, 90);                                      // J the barrel, from the side
		Piece(1, 10, 22, 0, LENS_Z, 0);                                            // K ... and from over it
		Piece(0, 11, LENS_F, 0, LENS_Z - 3.5, 0);                                  // L the glass at its end
		Piece(0, 12, -10.8, 0, 30, 0);                                             // M the cloth down the back
		Piece(0, 13, -5.5, -9.5, 40, 90);                                          // N ... down the sides
		Piece(0, 13, -5.5, 9.5, 40, 90);
		Piece(1, 14, -1, 0, 64.6, 0);                                              // O ... over the top
	}

	override void OnDestroy()
	{
		for (int i = 0; i < parts.Size(); i++) if (parts[i]) parts[i].Destroy();
		Super.OnDestroy();
	}
	Vector3 LensAt() { return (pos.xy + Actor.AngleToVector(angle) * (LENS_F + 0.5), pos.z + LENS_Z); }
	// the click: the shutter's clack, the bulb's light at the camera (7 tics) and its flare at the lens
	AjarCameraFlash Flash()
	{
		shots++;
		let fl = AjarCameraFlash(Actor.Spawn("AjarCameraFlash", LensAt()));
		if (fl) fl.angle = angle;
		A_StartSound("ajar/shutter", CHAN_AUTO, CHANF_DEFAULT, 1.0, ATTN_NORM);
		return fl;
	}
}

class AjarCamPart : Actor
{
	Default
	{
		Radius 4;
		Height 4;
		Scale 0.5;
		+NOBLOCKMAP
		+NOGRAVITY
		+NOINTERACTION
		+DONTSPLASH
		+NOTAUTOAIMED
	}
	States { Spawn: AJCM A -1; Stop; }
}
class AjarCamPartWall : AjarCamPart { Default { +WALLSPRITE } }
class AjarCamPartFlat : AjarCamPart { Default { +FLATSPRITE } }

// the bulb's flash: a white light at the camera, gone in 7 tics, falling off; at the lens a flare, bright
class AjarCameraFlash : Actor
{
	const LIT_TICS = 7;
	const LIGHT_R = 560;
	int litAge;
	Default
	{
		Radius 2;
		Height 2;
		RenderStyle "Add";
		Alpha 1.0;
		Scale 0.5;
		+NOBLOCKMAP
		+NOGRAVITY
		+NOINTERACTION
		+DONTSPLASH
		+BRIGHT
	}
	States { Spawn: AJCM P -1 Bright; Stop; }
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		Shine();
	}
	void Shine()
	{
		static const double fall[] = { 1.0, 0.95, 0.85, 0.7, 0.5, 0.32, 0.18 };
		double f = fall[clamp(litAge, 0, LIT_TICS - 1)];
		int c = int(255 * f);
		// a little over the lens: lighting the pier and him from behind
		for (int k = 0; k < 2; k++)        // (two at once: in a yard in daylight one is hardly seen)
			A_AttachLight(k ? 'flash2' : 'flash', DynamicLight.PointLight, Color(c, int(c * 0.97), int(c * 0.9)),
				int(LIGHT_R * (0.6 + 0.4 * f)), 0, 0, (0, 0, 6));
		alpha = f;
		Scale = (0.5 * (0.7 + 0.3 * f), 0.5 * (0.7 + 0.3 * f));
	}
	override void Tick()
	{
		Super.Tick();
		if (bDestroyed) return;
		litAge++;
		if (litAge >= LIT_TICS) { Destroy(); return; }
		Shine();
	}
	bool Lit() { return litAge < LIT_TICS; }
}

// the photograph in MAP24's lobby, on the west wall by the painting THE FIRST DOOR (THEN and NOW): args[0] 0 THEN the
// bare print pinned (frame A), 1 NOW the same with the red ring and the card NOT STAFF. WHO? (frame B: MAP11's notice,
// tools/gfx_photo.py). Both hang from the first tic: the picture was always taken, the shutter BEFORE
// (AjarLeftHanging.TendCamera) changes neither. A plane on the wall, drawn at twice the size and shown at half; in
// nobody's way.
class AjarLodgePhoto : Actor
{
	Default
	{
		Radius 4;
		Height 72;
		Scale 0.5;
		+NOBLOCKMAP
		+NOGRAVITY
		+NOINTERACTION
		+DONTSPLASH
		+NOTAUTOAIMED
		+WALLSPRITE
	}
	States { Spawn: AJPH A -1; Stop; }
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		frame = args[0] ? 1 : 0;
	}
}
