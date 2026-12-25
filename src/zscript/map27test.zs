// MAP27 "Vacant Possession"'s tests, on Refueling Base (tools/map_vacant.py; the rules hinge.zs, the level's own
// map27.zs; its model tools/puzzle27.py).   MAP=MAP27 MODE=n TIMEOUT=600 tools/smoke.sh <dir>
//   1  the model's shortest way out (tools/puzzle27.py, the second version's stages (a) to (c): the Flip, doorway 2
//      walled, the gate's three leaves and the row, the tenant, the found door behind the burst wall), from tic 1 to the
//      end of the level: its ten moves of doors by real USE; the ten-year frame, the night room's passage, the
//      gatehouse and The Chasm's ledges (on the eve and AFTER) walked, the player put down within a place elsewhere; the
//      Flip's first hang (in the bare doorway: onto GREEN, the store), taken down, hung again (the far doorway: onto
//      PINK, the hall); the gate's left leaf taken in the study (by door 69's arch) and hung in doorway 3 (the octagon
//      onto its third of the gatehouse); AFTER the yellow card in the store's bay 32 and the blue card where id put it, blue door 148 and
//      door 152 by real USE, the night room, into the brass frame's mouth: the level ends.
//   2  AFTER as the level begins, before the eve: doorway 1 (the night room's door's old self) onto the night room;
//      the night room, the passage, door 152 from inside, XB, blue door 148 shut from behind; doorway 3 shut for good;
//      the Flip's two sides walls at both times; doorway 2 gone (no frame) and its yard side a wall at both times, laid
//      on as its neighbours; no card can be had; the back passages wall at both times; id's exit switch gone. The
//      secret way's count and its clue (PLAN.md, "MAP27: the secret way's clues and its count"): 18 secrets, all AFTER
//      (13 of them id's in the still house, held back until Doom is out: MODE 38),
//      the pocket AFTER one of them and nothing else of the secret way; the mouth AFTER bricked up, the eve's open.
//   3  the rules: nothing AFTER comes off its hinges, the Flip's sides AFTER no USE while it hangs nowhere, the
//      ten-year frame and a wide door, empty doorways, the lock stays with the doorway (the exit's door and the Flip in
//      doorway 1 ask no card; doorway 3 asks the yellow card with the Flip in it, from both faces, with and without
//      it), the night room's door in the bare doorway on the eve and AFTER, the Flip in the brass frame (no way out);
//      two of the model's layouts at the way out (door 3 in doorway 1; door 3 home in doorway 3): out with the cards.
//   4  the eve's house: nothing to count, nothing hurts (the nukage stood in), every arch and closet both ways (the
//      pods with them), id's lifts and the block 25 inert on the eve (no special, USE and the walked line move no
//      floor) and working AFTER, the teleporters inert (1011 walked), the four parts flooded.
//   5  id's monsters by class for the skill and the items AFTER; a monster opens an old door (doorway 1's) and follows
//      the player through; id's teleporter 1011 AFTER to the ledge, and out of the cave by door 174 from inside
//      without a card.
//   6  The Chasm at both times: as the level begins (door 3 and the right leaf on its platform, the left leaf in the
//      study, the middle in the store, the far sides and the far doorway shut), the left leaf taken (its name) and hung
//      in doorway 3 (onto the gatehouse), walked both times; music by place; the ledges walked on the eve with a wide
//      door (the Flip) in hand; the Flip in the far doorway (onto the store, both ways, both times); the leaf carried
//      into The Chasm through the Flip and swapped into the far doorway (The Chasm opens onto its gatehouse), the Flip
//      swapped back (hung again: onto the hall); every pad at both times to corridor 50; a fall into each lava pit at
//      both times to its pad (it hurts at both); the nukage hurts at both times; AFTER id's line 1093 raising pit 54,
//      its ring and pad with it, and the eve's pit 54 left as it was (The Chasm on our clock: nothing done AFTER reaches
//      back to the eve, map27.zs), AFTER's pad then the pit's flat laid as the pit's. At the start the eve's Chasm as
//      AFTER's; id's teleporter flat whole on every pad at both times, as on id's pad 60 (its corner at the pad's
//      north-west corner).
//   7  the model's shortest secret way out from the first tic (design/map27-spread/secretway_OUTANY.txt: sixteen door moves
//      and the lever; rewritten 2026-12-22): the ten-year door; the left leaf out of S (by the fire door), into the row
//      (Doom is out); the Flip out of the brass frame and in again (onto the store), the middle leaf, it into the brass
//      frame taking the Flip, the Flip in again taking the leaf (onto the hall), the leaf into the row; by it to The
//      Chasm's platform, the right leaf, into the row: the gate whole, the tenant; at a run out of the hall; it brings the wall down
//      (then held still by script: the tests' player does not fight); AFTER the pocket (its secret counted once), the found door,
//      refused by a hinge doorway and by the row, the ten-year door refused in its frame; back to the eve, hung there, the lever;
//      AFTER by the row to the platform, BLUE off its rack, over the ledges back, the pocket, the found door's old self,
//      the gate, the secret night room, BLUE into its frame ("That is a secret way out!"), walked into: Exit_Secret (MAP34).
//  26  the secret night room's views (tools/smoke_MAP27_26.cfg): his standpoint in image5, the gate, the passage, a step
//      in (the brass frame, BLUE leaning), BLUE close, its far side; BLUE hung (by script): the room open onto itself.
//  27  the ten-year door's second look, eighty years on (tools/smoke_MAP27_27.cfg; 2026-12-20): leaning AFTER, close;
//      in hand by the empty frame (the status bar's picture AJEYA0); hung in the ten-year frame AFTER, seen from the
//      room and from either side of the open leaf; its other leaf in the frame's twin on the eve, the same; checks
//      that every picture is the aged one (AJEY, AJDE11, AJEYA0). MAP24's new door: MAP24 MODE=3's view of bay C.
//  28  the gate's look board (tools/smoke_MAP27_28.cfg; task map27-gate-look, 2026-12-21; the board's packages were
//      built with the four looks of commit aac4cd34's tools/gfx_gate27.py; now brown tech, picked): the leaves
//      leaning, the gate shut in the row (STAGED: the row's faces set by script, GateLookViews27), one leaf missing,
//      the gatehouse's far sides, a leaf in the hand.
//  29  the gate as a loop, the rough version's views (tools/smoke_MAP27_29.cfg; task map27-gate, 2026-12-21): AFTER the
//      hall with the gate's old selves (the old brown tech age) in the row, close; the burst on the eve; the eve's hall;
//      the Flip in the brass frame's twin; AFTER the found gate at a slant, close, its far sides in the gatehouse; on the
//      eve the leaves leaning, one hung in the row, one in the brass twin, one in the hand (the new age); checks
//      gateEveNewAge, gateAfterOldAge; The Chasm at both times (AFTER nothing living: the gate's company is its
//      dwellers' twins), the eve's cacodemon killed: its twin gone from the gatehouse AFTER, its old corpse AFTER in The
//      Chasm (gateCompanyIsTheChasmsTwins, eveKillTakesTheGatesTwin).
//  30  the break with the fire door standing open as the leaf hangs, in doorway 3 (2026-12-22): a place for the leaf's
//      company for every frame; the roar at once, the blows once it has shut; the company through doorway 3; ten-year corpses.
//  34  as 32, the blows and the burst from the octagon before the door.
//  31  the break saved and loaded between the leaf's hanging and the burst (tools/smoke_MAP27_31.cfg): the same burst.
//  32  the break's views: the fire door and its card, the blows, the burst, the breaker, the wreck at both times; 33 the
//      company out of the row's leaf, the ten-year corpses beside fresh ones (their cfgs take a shot every 3 tics).
//  41  a gate's leaf drawn in the row on the eve (2026-12-23; tools/smoke_MAP27_41.cfg saves and loads): each of the three
//      hung, in all six orders and one at a time, stands at PoseLeaf's pose with its own picture, and its old self AFTER
//      at the same place; the three hung, each taken by real USE from six spots straight before its own opening (which
//      leaf comes off from each: the log's "row use" lines); a leaf hung, saved, taken, loaded: drawn, at its pose.
//      Door 3 put in the row past its refusal: not drawn.
//  42  its views (tools/smoke_MAP27_42.cfg takes the screenshots; EXTRA="+r_drawplayersprites 0").
//   8  after the found door and the lever (by script), the plain way out built (the model's layout at the end of MODE
//      1, by script) and taken AFTER with the cards: the level ends to MAPINFO's next.
//  18  the gate (the gate lab's G1, G2, G7 in MAP27): each leaf alone in doorway 3 onto its third of the gatehouse,
//      through and back, AFTER its old self with the yellow lock; the gate whole (by script, no tenant): its links, no
//      posts, the old selves AFTER, the leaves drawn in the row; walks across at every place of the 384 and at
//      slants, both ways; the gatehouse's music; the six orders' posts and walks at every seam (none trapped); door 3
//      in the row (the hall onto XA, AFTER too; no tenant); AFTER the old gate walked through, an old leaf rusted, the
//      posts as the eve's; a cacodemon and a lost soul in the gatehouse kept there by its far sides.
//  19  the tenant (G3): it comes when the gate is made whole with the player in the hall (three places), in W, AFTER;
//      the line each time; it does not go back; the player leaves by the PINK side or through the gate: it stays; never
//      two; the time it gives (the third leaf hung by real USE at the row): (a) the player standing in sight, its first
//      shot; (b) the run to the PINK side and through; (c) the run into the pocket; a cacodemon in the gatehouse and the
//      tenant in the hall through the gate, 20 s: what they do, nothing crosses.
//  20  the refusal and the death (G4, G5): the left leaf not taken with the tenant beside the row, taken with it away; in
//      the hall for good; no second while it lives; killed by rockets: no other ever, the gate broken and whole again or
//      not, the wall down at both times; astride: not taken. The first coming says COMING; nothing more is said of it.
//  21  the burst wall (G6): whole at first (walked into both ways AFTER), bricked up at both times, USE at the patch AFTER and
//      on the eve (each its own words, said once while USE is pressed every tic), beside it nothing; the tenant's volley
//      into the patch in order (WatchVolley), then the wall down at both times at once, dressed, walked through both ways,
//      USE there says nothing; killed: it stays down.
//  22  a save and a load in the volley: the same fall; and with the wall down, the tenant dead (tools/smoke_MAP27_22.cfg).
//  37  the volley's pictures, each held (tools/smoke_MAP27_37.cfg).
//  39  the big run in the cave (tools/eve27.py run27, map27.zs TornRun; tools/smoke_MAP27_39.cfg): on the eve and AFTER in
//      the still house its front stands with the card, the gate open: a walker 48 wide goes from the mouth through it to
//      the ledge's foot, from the ledge to the mouth, and by the keepers' way to the bay; one 32 wide gets through the
//      front nowhere but at the gate. Doom let out: nothing of it left but the torn pictures, a walker 48 wide goes
//      across the front's line everywhere, a shot along it meets nothing, and id's cyberdemon, awake, comes to him over it.
//  40  the big run's views, 2 to 24 (tools/smoke_MAP27_40.cfg takes the screenshots; EXTRA="+r_drawplayersprites 0").
//  38  id's secrets and the still house (map27.zs HoldSecrets; tools/smoke_MAP27_38.cfg saves and loads twice): while it is
//      still the arch of the round hall's east pod walked through, and each of the thirteen held back stood in: nothing
//      found; saved, Doom let out and the arch found, loaded: still, nothing found; Doom out: all thirteen secrets again,
//      the arch counts once; saved, another found, loaded: the arch stays found; then the thirteen counted; 18 throughout.
//  35  BLUE's rack: the ledges AFTER both ways on foot, back with BLUE in hand; what the rack and BLUE refuse; the found
//      door's doorway and a wide door.   36  views of part 2: the rack, its light from across The Chasm, its frame.
//  23  the gate's views (tools/smoke_MAP27_23.cfg takes the screenshots; the contact sheet sheet_gate27.jpg); 29 to 33
//      the bricked-up mouth AFTER (sheet_clues27.jpg).
//  24  The Chasm's pads' views (tools/smoke_MAP27_24.cfg takes the screenshots; EXTRA="+r_drawplayersprites 0" keeps
//      the gun out of them): from above, id's pad 60 and each pit's pad at both times; the pad by pit 54's column as
//      Vadim saw it; pit 54 raised by id's line 1093, its pad done, from above at both times.
//  25  doorway 1 AFTER, the night room's door's old self as Doom's door, seen and heard from both sides
//      (tools/smoke_MAP27_25.cfg takes the screenshots, a frame every 6 tics, and saves and loads; EXTRA="+r_drawplayersprites
//      0"): A from the yard, B from the night room, the rise and the fall (the frame face's portal on while the door is
//      open at all; the far face the slave's door, its back sector following the master within 2, the sound at both
//      ends); C walked both ways, shut no way through, astride each face while the door comes down (up again, unhurt,
//      on his feet where he stood, walks on); D a save and a load in the middle of a rise: the two in step.
//  15  the Flip saved and loaded (tools/smoke_MAP27_15.cfg): hung twice (onto PINK, in the far doorway), saved, hung
//      again, loaded: as saved (side, next, faces at both times), and hung once more it turns on.
//  16  the Flip's views (tools/smoke_MAP27_16.cfg takes the screenshots).
//   9  views (tools/smoke_MAP27_9.cfg takes the screenshots).
//  11  The Chasm at war at both hours, on our clock (map27.zs; run at skill 2 and 4: EXTRA="+skill 1", "+skill 3"; the
//      eve's Chasm is AFTER's ten years before): its tenants for the skill at both times, paired, counted once; each
//      copy's on its own (none asleep, none moved by the other's); on the eve they wake and fire at him while AFTER's
//      stand as id left them; what the ledges' lines raise and spend on the eve is so AFTER; 20 s just inside the
//      house's side of The Chasm's door and of a door hung in the far doorway, at each time: no tenant in the house,
//      none led, none pushed through by script, shots across both ways; a cacodemon killed on the eve over a pit: its
//      twin AFTER gone at once, counted once for him, one old corpse (then.zs's) AFTER where the eve's came to rest, no
//      fresh corpse AFTER; a lost soul killed on the eve: nothing AFTER; an item taken on the eve gone AFTER and counted;
//      one taken AFTER still on the eve (taken there too, not counted again); a save and a load (tools/smoke_MAP27_11.cfg)
//      keep it and undo a kill made since the save; after the load that tenant killed AFTER: its twin on the eve alive,
//      unhurt, where it was; killed on the eve too: the fresh corpse AFTER gives way to an old one, the count as it was;
//      pit 25 raised AFTER (its line set off by script) not on the eve, its line live there; pit 54 raised on the eve
//      (line 1093 walked) raised AFTER; every raised sector and spent line forward only; the rest killed on the eve,
//      nothing of them AFTER; the exit's door fetched from the far platform and carried out into the octagon.
//  12  The Chasm at war, views (tools/smoke_MAP27_12.cfg): from the octagon through the left leaf onto the gatehouse,
//      from the gatehouse's passage into corridor 50 with its tenants in sight on the eve, the same after a kill on the
//      eve, the same spot AFTER with its old corpse (then.zs's).
//  10  The Chasm's own music at both hours (map27.zs, classic.zs): on the eve The Chasm's door hung in doorway 3 and
//      walked through: MAP24's music at the step; out, in and out again: the change at once each way; AFTER through
//      doorway 3's old self: MAP24's at the step in, the house's at the step out; put into the cavern by script: MAP24's;
//      saved there, put out (the eve's music), loaded: MAP24's as saved, no change made by the load
//      (tools/smoke_MAP27_10.cfg saves and loads). With ajar_chasm_music 0 every check wants the old way: the eve's
//      music in The Chasm, AFTER MAP24's not at the step (the wait).
//  13  views of the eve's furniture as bodies (tools/smoke_MAP27_13.cfg takes the screenshots; PLAN.md, "MAP27: the
//      eve's furniture with depth, the signs smaller"): Vadim's seven places of his play notes, then each kind of
//      body from a slant and from the front. Its cameras are Eb() (not E(): eve27.py's check takes every E() for a walk).
//  14  the study (tools/eve27.py study27, study27.zs; PLAN.md, "MAP27: the study, Doom's own things"): Doom's six
//      things stand on their plinths as id's own actors, solid, and the switch's face; the keepers' three things (MAP23's
//      specimen room's) on theirs with their cards, 1 to 3, every other number before its thing (4 to 10, 12; 13, 14, 11 on
//      the table), each place reached by a walker 48 wide (stKeepersThreeOnPlinths, stNumbers, stEveryPlaceReached48Wide); the three finds on the table
//      (30 up on the dais), the marble block's face on its pallet; the gate's left leaf leans in the study (in The
//      Chasm's door's place: that door is the gate's three leaves since stages (b) and (c)) and the cave is bare; the switch thrown by USE and back (SW2COMP, SW1COMP), nothing else moved by it; the
//      barrel takes three bullets and a rocket and stands; the log page read by USE (six entries, the seventh USE the
//      first again); the left leaf taken by USE in the study, hung in doorway 3, leaning again. MODES 1, 6, 10 and
//      11 fetch the left leaf from the study (ChasmLean, PoseFront).
//  17  the study's views, 0 to 35 (tools/smoke_MAP27_17.cfg takes the screenshots; the board was tools/board27d_page.py). Its
//      cameras are Es() (not E(), as 13's).
//  56  the fought walk (foughtwalk.zs): the walk of mode 1 with nobody held still and no god mode, the hand fighting what it
//      sees; the walk's own checks run with it (tools/fought.sh MAP27 56).
// id's monsters are held still in every mode (Deactivate: dormant; map27.zs holdAll), but The Chasm's in MODE 11 and 12
// and all of them in MODE 56;
// the tests bring their own where they need one. Each
// check is an AJARTEST name=0/1 line; the last line map27Done=1 checks=N failed=M.
// Ids: hinge door n's doorway 130 + n AFTER, 150 + n on the eve (frame faces), its far side 320 + n / 340 + n; the night
// room's door (n 4) has no doorway, its far side 324 / 344 (the night room's west end); the brass frame 210 / 230; the
// ten-year frame 121 / 141; the gate's leaves (n 8, 9, 10: L, M, R) have no doorway, their far sides 328..330 / 348..350
// (the gatehouse's west wall, a third each, The Chasm's: off corridor 50 by line 146 of MAP24); the row 127..129 /
// 147..149 (the south-east hall's east wall); the far doorway DK 125 / 145; the found door's frame 124 / 144 (the pocket
// behind the burst wall). AFTER is MAP10 + (SHIFT, 0), the eve + (2 SHIFT, 0); The Chasm is MAP24 + (KX + SHIFT, KY)
// AFTER, + (KX + 2 SHIFT, KY) on the eve. Coordinates below are Refueling Base's own (MAP10's) unless named MAP24's.
// The doors (the model's names): the Flip (F, hinge door 6: its sides the store, doorway 1's far face EX + 1 / AX + 1,
// and the south-east hall, doorway 2's far face as was, EX + 2 / AX + 2; doorway 2's frame face is no more), 3 the
// exit's (X), 4 the night room's (NIGHT), 8, 9, 10 the gate's leaves (CH: 8, the left, the study's; The Chasm's door,
// 5, is no more since stages (b) and (c): L leans where it leaned in the study).

class Map27Walker48 : Actor     // MODE 14: 48 wide, walked by TryMove
{
	Default { Radius 24; Height 56; MaxStepHeight 24; +SOLID; +NOGRAVITY }
}

// MODE 11: The Chasm's tenants kept alive for the checks that need a living pair (given to each by War27; no other mode,
// no game has one): what a monster of its own time does to one (another tenant's ram or ball, the gate's company) hurts
// it nothing. The player's, the pits', a script's and any other time's hurts count as ever
class Map27Guard : Inventory
{
	Default { Inventory.MaxAmount 1; +INVENTORY.UNDROPPABLE; +INVENTORY.UNTOSSABLE }
	override void ModifyDamage(int damage, Name damageType, out int newdamage, bool passive, Actor inflictor, Actor source, int flags)
	{
		if (!passive || !owner || !source || !source.bIsMonster) return;
		let w = AjarThen.Find();
		if (w && w.TimeOf(source.pos.xy) == w.TimeOf(owner.pos.xy)) newdamage = 0;
	}
}

class Map27Test : HingeTest
{
	const BR_A = 210; const BR_E = 230;      // the brass frame AFTER, its twin on the eve (the bare doorway)
	const HOME_MOUTH = 590;
	const CH = 8;                            // the leaf that opens doorway 3 onto The Chasm: the gate's left (the study's)
	const DK_A = 125; const DK_E = 145;      // The Chasm's far doorway AFTER, on the eve
	const KX = 2048; const KY = 4992;        // The Chasm: MAP24 + (KX + t SHIFT, KY) (map_vacant.CHASM_D)
	Map27 lv;
	Array<double> pathX, pathY;
	int pathI;
	Array<string> monClass;
	Array<int> monCount;
	int itemsAfter, itemsEve, monstersEve;            // (the eve's: in its house; The Chasm's below)
	int secretsAfter, secretsHeld, secretsEve, hurtsAfter, hurtsEve, hurtsEveChasm;
	int monChasm[2], itemChasm[2], lsChasm[2], cacoChasm[2], otherChasm[2];     // The Chasm's: [0] AFTER's copy, [1] the eve's
	string tenantsAt;                                 // (the report: The Chasm's tenants AFTER, kind and place)
	string cybers;
	// the cave and its bay (MAP10's numbers): the found door's frame is the bay's back (x -1128, y -1728..-1664); the
	// cave from the ledge's drop round id's cyberdemon (skills 3 to 5) or baron (1 and 2), held at (-1376, -1696) and
	// (-1408, -1696), to the bay;
	// the bay to door 174 north round the void block (x -1184..-1088, y -1664..-1440), through the annex, down the
	// stairs (on the eve the cave is bare: The Chasm's door leans in the study)
	string LedgeToBay() { return "-1600,-1600;-1400,-1400;-1220,-1400;-1200,-1640;-1176,-1696"; }
	string BayTo174() { return "-1200,-1640;-1220,-1500;-1220,-1400;-1040,-1400;-1040,-1600;-800,-1600;-700,-1580;-672,-1560"; }
	string ArchToBay() { return "-672,-1540;-720,-1560;-800,-1600;-1040,-1600;-1040,-1400;-1220,-1400;-1220,-1500;-1200,-1640;-1176,-1696"; }
	string BayToArch() { return "-1200,-1640;-1220,-1500;-1220,-1400;-1040,-1400;-1040,-1600;-800,-1600;-720,-1560;-672,-1520;-672,-1400"; }

	bool Testing27() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "MAP27"; }
	Vector2 E(double x, double y) { return (x + 2 * SHIFT, y); }
	Vector2 K(double x, double y, int t) { return (x + KX + t * SHIFT, y + KY); }     // The Chasm (MAP24's numbers)
	void PoseK(Actor mo, int t, double x, double y, double ang) { Pose(mo, x + KX + t * SHIFT, y + KY, ang); }
	// The Chasm's ledges, from corridor 50 at the ledges' mouth to platform 31 (MAP24's numbers): eight wide at the
	// start, round pit 54's ring, along the south edge, round pit 63, the west edge, the arm to the 64 gap, across it
	string Ledge() { return "-1170,-772;-1476,-772;-1476,-516;-2936,-516;-2936,-136;-3232,-136;-3232,448;-3150,448;-2944,448"; }
	string LedgeBack() { return "-3150,448;-3232,448;-3232,-136;-2936,-136;-2936,-516;-1476,-516;-1476,-772;-1170,-772;-1110,-772"; }
	bool InChasm(Actor a, int t) { Vector2 p = a.pos.xy - K(0, 0, t); return TimeOf(a) == (t == 1 ? AjarHinge.AFTER : AjarHinge.EVE) && p.x > -3712 && p.x < -380 && p.y > -2400 && p.y < 1600; }     // (to the gatehouse's east wall)
	// Refueling Base's ways on foot used more than once (MAP10's numbers): XA (room 144) by blue door 148 into XB, round
	// the end of XB's dividing wall (line 898) and its pillar 143, north to 151 under door 152; and from 152 up the
	// passage, west, into the night room through its south wall
	string XAToXB() { return "-1420,-1000;-1450,-864;-1560,-864"; }
	string XBTo152() { return "-1568,-864;-1568,-1190;-1660,-1190;-1690,-1000;-1632,-800;-1632,-776"; }
	string To152FromXB() { return XAToXB() .. ";" .. XBTo152(); }
	string PassageToNightRoom() { return "-1632,-700;-1632,-648;-2096,-648;-2096,-500"; }
	string NightRoomTo152() { return "-2096,-560;-2096,-648;-1632,-648;-1632,-700"; }
	string From152ToXA() { return "-1632,-776;-1632,-800;-1690,-1000;-1660,-1190;-1568,-1190;-1568,-864;-1460,-864;-1420,-920"; }
	// the gate's leaves where they lean on the eve (map_vacant.LEAN, CHASM_LEAN): L in the study (ChasmLean: the map's
	// word), M in the store at its aisle cross, R on The Chasm's platform 31 beside door 3
	double XOf(Vector2 v) { return v.x; }
	double YOf(Vector2 v) { return v.y; }
	bool LeavesAtStart()
	{
		return door[8] && door[9] && door[10] && door[8].frame == F(Map27.S_E) && !door[9].frame && !door[10].frame
			&& (door[9].pos.xy - E(1183, 1600)).Length() < 1 && (door[10].pos.xy - K(-2948, 406, 2)).Length() < 1;
	}
	// a door leaning on platform 31 (door 3, the right leaf: map_vacant.CHASM_LEAN, in a V at its west tip) taken by a
	// real USE from the platform's middle, facing it
	void TakeOnPlatform(Actor mo, AjarDoor d)
	{
		Vector2 p = K(-2920, 448, 2);
		Pose(mo, p.x, p.y, VectorAngle(d.pos.x - p.x, d.pos.y - p.y));
		d.Used(mo);
	}
	string LeavesS() { return "L " .. DoorS(door[8]) .. "; M " .. DoorS(door[9]) .. "; R " .. DoorS(door[10]); }
	// the gatehouse (MAP24's numbers: x -904..-392, y -1344..-640) to corridor 50 by its passage (y -832..-704), from
	// before leaf n's far side (its front 48 out: y -960 L, -1088 M, -1216 R), and back
	string GateToCorridor(int n) { return String.Format("-860,%d;-860,-768;-1000,-768;-1110,-772", -960 - 128 * (n - 8)); }
	const CHASM_ITEMS = 28;      // (The Chasm's items at each hour, at every skill: id's 28 but the island's two, and the gatehouse's two boxes of shells)
	// the three boxes of shells for a pistol start (tools/map_vacant.py SHELLS_START, SHELLS_GATE): the start's, the gatehouse's at time t
	int ShellBoxes(Vector2 p, double r)
	{
		int n = 0;
		let ti = ThinkerIterator.Create("ShellBox");
		Actor a;
		while (a = Actor(ti.Next())) if (!Inventory(a).owner && a.bSpecial && !a.bInvisible && (a.pos.xy - p).Length() < r) n++;
		return n;
	}
	int GateShells(int t) { return ShellBoxes((1176 + t * SHIFT, 4224), 32); }
	int shellsWere;
	string CorridorToGate(int n) { return String.Format("-1000,-768;-860,-768;-860,%d", -960 - 128 * (n - 8)); }
	double GateFrontY(int n) { return -960 - 128 * (n - 8); }      // (where CorridorToGate(n) ends)
	// the south-east hall (MAP10's numbers: x 831..1984, y -860..733; the closets' block x 1090..1730, y 270..520), the
	// corridor west of it to the Flip's PINK side (x 380..831, y -382..-191), the row's frames k 1..3 in its east wall
	// (y 256, 128, 0 their middles), the pocket behind the burst wall (x 2016..2304, y -656..-272; the hole x 1984..2016,
	// y -528..-400)
	int RowY(int k) { return 384 - 128 * k; }
	string HallToRow(int k) { return String.Format("600,-290;850,-290;1900,%d", RowY(k)); }
	string RowToCorridor(int k) { return String.Format("1900,%d;850,-290;560,-290", RowY(k)); }
	string HallToPocket() { return "600,-290;850,-290;1900,-464;2160,-464"; }
	string HallToCard() { return "600,-290;850,-290;1900,-464;2076,-464"; }       // (mode 1: the blue card, map_vacant.BLUE_CARD_AT)
	string PocketToCorridor() { return "2160,-464;1900,-464;850,-290;560,-290"; }
	string StoreToLeaf() { return "544,1600;1140,1600"; }
	string LeafToStore() { return "544,1600;544,1530"; }
	bool InNightRoom(Actor a, int t) { Vector2 p = a.pos.xy - (t * SHIFT, 0); return TimeOf(a) == (t == 1 ? AjarHinge.AFTER : AjarHinge.EVE) && p.x > -2288 && p.x < -1968 && p.y > -616 && p.y < -360 && abs(a.pos.z - 16) < 1; }

	override void WorldThingDamaged(WorldEvent e)
	{
		if (!Testing27() || !e.Thing) return;
		hurt.Push(e.Thing); hurtAmount.Push(e.Damage); hurtBy.Push(e.DamageSource);
		if (e.Thing.bIsMonster && hurtSaid < 6 && !(lv && lv.IsTenant(e.Thing))) { hurtSaid++; Info(String.Format("hurt at tic %d: %s at (%.0f,%.0f) %d by %s (%s), dormant %d", tic, e.Thing.GetClassName(), e.Thing.pos.x, e.Thing.pos.y, e.Damage, e.DamageSource ? e.DamageSource.GetClassName() : 'none', e.Inflictor ? e.Inflictor.GetClassName() : 'none', e.Thing.bDormant)); }
	}
	int hurtSaid;
	override void WorldThingSpawned(WorldEvent e)
	{
		if (!Testing27() || !e.Thing || !e.Thing.bMissile) return;
		shots.Push(e.Thing); shotBy.Push(e.Thing.target);
	}
	override void WorldUnloaded(WorldEvent e)
	{
		if (!Testing27()) return;
		Console.Printf("AJARTEST info the level ends at tic %d (next %s)", tic, e.NextMap);
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (mode == 1 || mode == 8 || fought) Check("levelEndsToNext", e.NextMap ~== "MAP26", e.NextMap .. " (MAPINFO's next: MAP26)");
		else if (mode == 7) Check("levelEndsToTheSecret", e.NextMap ~== "MAP34", e.NextMap .. " (MAPINFO's secretnext: MAP34)");
		else Check("levelEndsInThisMode", false, e.NextMap);
		Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);
		CVar.FindCVar("ajar_autotest").SetInt(0);      // (MAP26 comes next: no test is to start there)
		CVar.FindCVar("ajar_done").SetInt(1);          // (the cfg quits on it: the walks are longer than a fixed wait)
	}

	// --- walks along a path (MAP10's own coordinates, `t` the time: 1 AFTER, 2 the eve) -------------------------------
	void Path(string pts, int t, bool k = false)
	{
		pathX.Clear(); pathY.Clear(); pathI = 0;
		double ox = k ? KX : 0, oy = k ? KY : 0;
		Array<string> p;
		pts.Split(p, ";");
		for (int i = 0; i < p.Size(); i++)
		{
			Array<string> xy;
			p[i].Split(xy, ",");
			if (xy.Size() < 2) continue;
			pathX.Push(xy[0].ToDouble() + t * SHIFT + ox); pathY.Push(xy[1].ToDouble() + oy);
		}
		walking = false;
	}
	void PathTick()
	{
		if (walking || pathI >= pathX.Size()) return;
		WalkTo(pathX[pathI], pathY[pathI]);
		pathI++;
	}
	// HingeTest's Drive, but arriving at a point of a path stops dead there (else the walker slides on for some 70 units
	// and turns back and forth about the point)
	void Drive27(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp) return;
		if (walking)
		{
			Vector2 d = walkGoal - mo.pos.xy;
			if (d.Length() < 12) { walking = false; Keys(); mo.vel.x = 0; mo.vel.y = 0; }
			else if (LedRound(pp)) return;
			else { mo.angle = VectorAngle(d.x, d.y); fwd = running ? RUNKEY : WALKKEY; }
		}
		if (!(fwd || btn)) return;
		pp.player.cmd.forwardmove = fwd;
		pp.player.cmd.buttons = btn;
		pp.HandleMovement();
	}
	const RUNKEY = 0x3200;
	bool running;                    // (Drive27: the path at a run)
	bool PathDone() { return pathI >= pathX.Size() && !walking; }
	void StopPath() { pathX.Clear(); pathY.Clear(); pathI = 0; walking = false; Keys(); }
	// walk the path in n tics; then check that the walker stands within r of (x, y) at time t
	void Go(string name, string pts, int t, int n, double x, double y, double r = 40, bool k = false)
	{
		if (At()) { Path(pts, t, k); LegBegins(name); }
		double ox = k ? KX : 0, oy = k ? KY : 0;
		if (Seg(n) && (fought ? LegOver(n) : tt == n - 1))
		{
			bool ok = (mo_().pos.xy - (x + t * SHIFT + ox, y + oy)).Length() < r && TimeOf(mo_()) == (t == 1 ? AjarHinge.AFTER : AjarHinge.EVE);
			StopPath();
			Check(name, ok, Where(mo_()) .. String.Format("; wanted (%.0f,%.0f) of %s", x, y, k ? "MAP24" : "MAP10") .. (ok ? "" : "; near: " .. Near80(mo_())));
		}
	}
	// a walk in The Chasm (MAP24's numbers); it reports the lowest the walker stood on the way (the ledges are at 0)
	double lowest;
	void GoK(string name, string pts, int t, int n, double x, double y, double r = 40)
	{
		if (At()) lowest = 1e9;
		if (tic >= cur && tic < cur + n) lowest = min(lowest, mo_().pos.z);
		Go(name, pts, t, n, x, y, r, true);
		if (At()) Info(String.Format("%s: the lowest the walker stood on the way: %.0f", name, lowest));
	}
	Actor mo_() { return players[consoleplayer].mo; }
	// The study's leaning door's place on the eve as the level begins, the gate's left leaf L (CH; until the gate The
	// Chasm's door; the map says where: study27.zs AjarStudy27.Lean, from tools/map_vacant.py LEAN[8]). Taken by its
	// face: 40 before it, facing it
	Vector2 ChasmLean() { Vector2 p = AjarStudy27.Lean(); return E(p.x, p.y); }
	void PoseFront(Actor mo, Actor d, double k = 40) { Vector2 p = d.pos.xy + d.AngleToVector(d.angle) * k; Pose(mo, p.x, p.y, VectorAngle(d.pos.x - p.x, d.pos.y - p.y)); }
	// what stands within 80 of a walker (a walk that stopped short)
	string Near80(Actor mo)
	{
		string s = "";
		let ti = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(ti.Next())) if (a != mo && (a.pos.xy - mo.pos.xy).Length() < 80) s = s .. String.Format("%s at (%.0f,%.0f,%.0f)%s%s; ", a.GetClassName(), a.pos.x, a.pos.y, a.pos.z, a.bSolid ? " solid" : "", a.bInvisible ? " hidden" : "");
		return s;
	}
	void PoseT(Actor mo, int t, double x, double y, double ang) { Pose(mo, x + t * SHIFT, y, ang); }
	Line LineNear(Vector2 p)
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (((l.v1.p + l.v2.p) / 2 - p).Length() < 2) return l;
		}
		return null;
	}
	double FloorOf(Vector2 p) { return FZ(level.PointInSector(p)); }
	double CeilOf(Vector2 p) { return CZ(level.PointInSector(p)); }
	double OpenAt(Vector2 p) { return Opening(level.PointInSector(p)); }
	string Mouths() { return h.HomeMouths(); }
	bool AllExit(int t)
	{
		let it = level.CreateLineIdIterator(HOME_MOUTH);
		int i, n = 0;
		while ((i = it.Next()) >= 0) { Line l = level.lines[i]; if (when.TimeOf(l.v1.p) != t) continue; if (l.special != 243) return false; n++; }
		return n > 0;
	}
	bool NoneExit(int t)
	{
		let it = level.CreateLineIdIterator(HOME_MOUTH);
		int i;
		while ((i = it.Next()) >= 0) { Line l = level.lines[i]; if (when.TimeOf(l.v1.p) == t && l.special == 243) return false; }
		return true;
	}
	Actor ActiveImp(Vector2 p, double ang, Actor mo)
	{
		PutImp(p, ang);
		if (imp) { imp.speed = 8; imp.target = mo; imp.bDormant = false; imp.SetState(imp.SeeState); }
		return imp;
	}
	// a wall where id's way went on: posed 36 in front of the line (x1,y1)-(x2,y2) (its front the kept side) at time t,
	// walking into it for n tics: still in front of it
	int wallsFailed;
	void WallAt(Actor mo, string name, int t, double x1, double y1, double x2, double y2, int n = 30)
	{
		Vector2 a = (x1 + t * SHIFT, y1), b = (x2 + t * SHIFT, y2);
		Vector2 m = (a + b) / 2, d = b - a;
		Vector2 nn = (d.y, -d.x).Unit();
		if (At()) { Pose(mo, m.x + nn.x * 36, m.y + nn.y * 36, VectorAngle(-nn.x, -nn.y)); Keys(WALKKEY); }
		if (Seg(n) && tt == n - 1)
		{
			Keys();
			double front = (mo.pos.xy - m) dot nn;
			bool ok = front > 0 && front < 40 && TimeOf(mo) == (t == 1 ? AjarHinge.AFTER : AjarHinge.EVE);
			if (!ok) wallsFailed++;
			Check(name, ok, String.Format("%.1f in front; ", front) .. Where(mo));
		}
	}

	override void WorldTick()
	{
		if (!Testing27()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (AjarFoughtWalk.On())
		{
			fought = true;
			mode = 1;
			if (tic > 1 && FoughtHolds(PlayerPawn(mo))) return;     // (the walk waits)
		}
		tic++;
		if (tic == 1) Setup(mo, mode);
		cur = 2;
		Hold();
		if (tic > 1 && awakeSaid < 6 && !fought) Awake();
		if (mode == 1) TheWay(mo);
		else if (mode == 2) AfterAtStart(mo);
		else if (mode == 3) Rules(mo);
		else if (mode == 4) EveHouse(mo);
		else if (mode == 5) Company27(mo);
		else if (mode == 6) Chasm(mo);
		else if (mode == 7) Secret(mo);
		else if (mode == 8) PlainAfterSecret(mo);
		else if (mode == 9) Views27(mo);
		else if (mode == 10) ChasmMusic27(mo);
		else if (mode == 11) War27(mo);
		else if (mode == 12) WarViews27(mo);
		else if (mode == 13) Bodies27(mo);
		else if (mode == 14) Study27(mo);
		else if (mode == 15) FlipSave27(mo);
		else if (mode == 16) FlipViews27(mo);
		else if (mode == 17) StudyViews27(mo);
		else if ((mode >= 18 && mode <= 23) || mode == 41) Gate27(mo, mode);
		else if (mode == 24) PadViews27(mo);
		else if (mode == 25) Door25(mo);
		else if (mode == 26) SrViews27(mo);
		else if (mode == 27) TenViews27(mo);
		else if (mode == 28) GateLookViews27(mo);
		else if (mode == 29) LoopViews27(mo);
		else if (mode == 30) BreakOpen27(mo);
		else if (mode == 31) BreakSave27(mo);
		else if (mode == 32 || mode == 34) BreakViews27(mo, mode == 34);
		else if (mode == 33) CompanyViews27(mo);
		else if (mode == 35) Rack27(mo);
		else if (mode == 36) PartTwoViews27(mo);
		else if (mode == 37) VolleyViews27(mo);
		else if (mode == 38) StillSecrets27(mo);
		else if (mode == 39) RunFront27(mo);
		else if (mode == 40) RunViews27(mo);
		else if (mode == 42) RowViews27(mo);
		else if (mode == 43) ShellViews27(mo);
		PathTick();
		Drive27(mo);
		if (mode < 18 && tic == cur + 2) Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);     // (MODE 1: only if the level has not ended)
	}

	// id's monsters are held still (Setup: dormant), and deaf to doors: AjarSense (enemies.zs) wakes a monster that sees
	// the player through a door, dormant or not; it is taken from them every tic, as eight.zs does for its imps
	Array<Actor> held;
	void Hold()
	{
		for (int i = 0; i < held.Size(); i++)
		{
			Actor a = held[i];
			if (!a || a.health <= 0) continue;
			let si = a.FindInventory("AjarSense");
			if (si) si.Destroy();
		}
	}
	// one that is not held still after all (woken, or come into the level after the first tic) is told
	int awakeSaid;
	void Awake()
	{
		let ti = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(ti.Next()))
		{
			if (!a.bIsMonster || a.health <= 0 || a == imp || awakeSaid >= 6 || (lv && !lv.holdAll && lv.IsTenant(a)) || (a.bDormant && a.InStateSequence(a.CurState, a.SpawnState))) continue;
			awakeSaid++;
			Info(String.Format("awake at tic %d: %s at (%.0f,%.0f,%.0f) %s, spawned at (%.0f,%.0f), dormant %d, target %s; the player %s", tic, a.GetClassName(), a.pos.x, a.pos.y, a.pos.z, TimeName(TimeOf(a)), a.SpawnPoint.x, a.SpawnPoint.y, a.bDormant, a.target ? String.Format("%s", a.target.GetClassName()) : "none", Where(players[consoleplayer].mo)));
		}
	}

	void Setup(Actor mo, int mode)
	{
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		hg = AjarHinge.Get();
		th = AjarThenHandler.Get();
		c = AjarClassic.Get();
		when = AjarThen.Find();
		lv = Map27.Get();
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next()))
		{
			if (d.args[1] == AjarHinge.HINGE) door[AjarHinge.Num(d)] = d;
			else if (d.args[1] == AjarDoor.TENYEAR && !d.IsShadow()) ten = d;
			else if (AjarHinge.IsFound(d)) found = d;
		}
		if (fought) LegBegins("start");
		else mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		// id's monsters: counted by class AFTER (and any on the eve: in its house, in its Chasm), then held still; in
		// MODE 11 and 12 (The Chasm at war) The Chasm's tenants are not held: map27.zs keeps its two copies (holdAll off)
		bool war = mode == 11 || mode == 12;
		lv.holdAll = !war && !fought;
		let ti = ThinkerIterator.Create("Actor");
		Actor a;
		string cards = "";
		while (a = Actor(ti.Next()))
		{
			int ck = Map27.CopyOf(a);
			if (a.bIsMonster && a.health > 0)
			{
				if (a is "Cyberdemon" && TimeOf(a) == AjarHinge.AFTER) cybers = cybers .. String.Format("(%.0f,%.0f) sector %d; ", a.pos.x - SHIFT, a.pos.y, a.CurSector.Index());
				if (ck >= 0)
				{
					monChasm[ck]++;
					if (a is "LostSoul") lsChasm[ck]++; else if (a is "Cacodemon") cacoChasm[ck]++; else otherChasm[ck]++;
					if (ck == 0) { Vector2 p = a.pos.xy - K(0, 0, 1); tenantsAt = tenantsAt .. String.Format("%s at (%.0f,%.0f) facing %.0f; ", a.GetClassName(), p.x, p.y, a.angle); }
				}
				if (TimeOf(a) == AjarHinge.EVE) { if (ck < 0) monstersEve++; }
				else
				{
					string cn = a.GetClassName();
					int k = monClass.Find(cn);
					if (k >= monClass.Size()) { monClass.Push(cn); monCount.Push(0); }
					monCount[k]++;
				}
				if (fought || (war && ck >= 0)) continue;
				a.Deactivate(null);
				a.bDormant = true;
				held.Push(a);
			}
			else if (a is "Inventory" && !Inventory(a).owner && !(a is "AjarSense"))
			{
				if (ck >= 0) itemChasm[ck]++;
				if (TimeOf(a) == AjarHinge.EVE) { if (ck < 0) itemsEve++; }
				else if (TimeOf(a) == AjarHinge.AFTER) itemsAfter++;
				if (a is "Key") cards = cards .. String.Format("%s at (%.0f,%.0f) %s sector %d; ", a.GetClassName(), a.pos.x - (TimeOf(a) == AjarHinge.EVE ? 2 : 1) * SHIFT, a.pos.y, TimeName(TimeOf(a)), a.CurSector.Index());
			}
		}
		for (int i = 0; i < level.sectors.Size(); i++)
		{
			Sector s = level.sectors[i];
			int t = when.TimeOf(s.centerspot);
			if (s.isSecret()) { if (t == AjarHinge.EVE) secretsEve++; else if (t == AjarHinge.AFTER) secretsAfter++; }
			else if (lv.HeldSecret(s)) secretsHeld++;      // (id's, held back while the house is still: map27.zs HoldSecrets)
			if (s.damageamount > 0) { if (t == AjarHinge.EVE) { if (Map27.Copy(s) == 1) hurtsEveChasm++; else hurtsEve++; } else if (t == AjarHinge.AFTER) hurtsAfter++; }
		}
		Info(String.Format("The Chasm's tenants: AFTER %d (lost souls %d, cacodemons %d, others %d), on the eve %d (%d, %d, %d); items AFTER %d, on the eve %d; its hurting sectors on the eve %d; paired by map27.zs: %d tenants, %d items",
			monChasm[0], lsChasm[0], cacoChasm[0], otherChasm[0], monChasm[1], lsChasm[1], cacoChasm[1], otherChasm[1], itemChasm[0], itemChasm[1], hurtsEveChasm, lv.monA.Size(), lv.itemA.Size()));
		Info("The Chasm's tenants AFTER (MAP24's numbers): " .. tenantsAt);
		flip = door[AjarHinge.FLIP];
		for (int n = 3; n <= 5; n++) Info("door " .. n .. ": " .. DoorS(door[n]));
		Info("the Flip: " .. DoorS(flip));
		Info("ten-year " .. DoorS(ten) .. "; start " .. Where(mo) .. String.Format("; skill %d", G_SkillPropertyInt(SKILLP_ACSReturn)));
		Info("keys: " .. cards);
		Info(String.Format("secret sectors AFTER %d and %d held back, on the eve %d (level %d); hurting sectors AFTER %d, on the eve %d", secretsAfter, secretsHeld, secretsEve, level.total_secrets, hurtsAfter, hurtsEve));
		Info("the Flip's sides: the store " .. Line_(EX + 1) .. " | " .. Line_(AX + 1) .. "; the hall " .. Line_(EX + 2) .. " | " .. Line_(AX + 2));
		for (int n = 1; n <= 3; n += 2)
		{
			Info(String.Format("doorway %d eve: frame %s | far %s | open %.0f", n, Line_(EF + n), Line_(EX + n), Opening(DoorSec(EF + n))));
			Info(String.Format("doorway %d AFTER: frame %s | far %s | open %.0f | %s", n, Line_(AF + n), Line_(AX + n), Opening(DoorSec(AF + n)), AjarHinge.stateNames[hg.afterState[n]]));
		}
		Info("night room: " .. Line_(AX + 4) .. " | " .. Line_(EX + 4) .. " | brass " .. Line_(BR_A) .. " | " .. Line_(BR_E) .. " | ten " .. Line_(TEN_A) .. " | " .. Line_(TEN_E));
		Info("the found door " .. DoorS(found) .. "; its frame " .. Line_(FD_A) .. " | " .. Line_(FD_E) .. " | its far side " .. Line_(FX_A) .. " | " .. Line_(FX_E));
		Info("AFTER's cyberdemons: " .. cybers);
		Info("The Chasm: its door's far side " .. Line_(AX + CH) .. " | " .. Line_(EX + CH) .. " | the far doorway " .. Line_(DK_A) .. " | " .. Line_(DK_E));
		// The Chasm's pads: one teleport line of each pad (its back the pad), AFTER then the eve
		for (int t = 1; t <= 2; t++)
		{
			Array<Sector> seen;
			for (int i = 0; i < level.lines.Size(); i++)
			{
				Line l = level.lines[i];
				if (l.special != 70 || l.args[0] != (t == 1 ? 30500 : 40500) || !l.backsector || seen.Find(l.backsector) < seen.Size()) continue;
				// (a line with room in front of it: the same sector 24 and 48 out, so the walker is not posed against a
				// wall: pit 63's pad's south edge is 28 from the pit's own)
				Vector2 m = (l.v1.p + l.v2.p) / 2, n = (l.delta.y, -l.delta.x).Unit();
				if (level.PointInSector(m + n * 24) != level.PointInSector(m + n * 48)) continue;
				seen.Push(l.backsector);
				padL.Push(l); padT.Push(t);
			}
			Info(String.Format("The Chasm %s: %d pads to corridor 50", t == 1 ? "AFTER" : "on the eve", seen.Size()));
		}
	}

	// === MODE=1: the way ===========================================================================================
	// the Flip's state for the log
	string FlipS() { return String.Format("the Flip %s: side %s, next %s, hung %d times", DoorS(flip), AjarHinge.FlipName(AjarHinge.FlipSide(flip)), AjarHinge.FlipName(hg.Next()), hg.flipHangs); }
	// doorway 2 is no more: no frame face, no frame, at either time (its yard side a wall, its far face the Flip's PINK side)
	bool NoDoorway2() { return !L(AF + 2) && !L(EF + 2) && !F(AF + 2) && !F(EF + 2); }
	string TopOf(int id) { Line l = L(id); return l ? TexMan.GetName(l.sidedef[0].GetTexture(Side.top)) : "none"; }
	// the Flip's first hang (the model's move 4: in the bare doorway, the brass frame's twin): onto GREEN, the store
	void FirstHangChecks(string at, int fe, int fa)
	{
		Check("flipFirstHang" .. at .. "OntoTheStore", flip.frame == F(fe) && !h.carried && AjarHinge.FlipSide(flip) == 1 && hg.Next() == 2 && hg.flipHangs == 1 && LinkedTo(fe, EX + 1) && LinkedTo(EX + 1, fe),
			SaidNow() .. "; " .. FlipS() .. "; " .. Line_(fe));
		Check("flipFirstLine", Said("The FLIP door opens onto GREEN.\nHung again, it will open onto PINK."), SaidNow());
		Check("flipHallSideWallEve", Walled(EX + 2, "AJFS4"), Line_(EX + 2));
		AjarDoor o = F(fa).door;
		Check("flipOldSelfAfterOntoTheStore", o && o.IsOld() && o.oldOf == flip && AjarHinge.FlipSide(o) == 1 && LinkedTo(fa, AX + 1) && LinkedTo(AX + 1, fa) && Walled(AX + 2, "AJFO4"),
			DoorS(o) .. "; " .. Line_(fa) .. "; " .. Line_(AX + 1) .. "; " .. Line_(AX + 2));
	}
	// the model's shortest way out (tools/puzzle27.py VARIANT OUTANY, Doom's part follows its door, 2026-12-21: eight door
	// moves, two journeys through the ten-year door). Within a place the player is put down where the next step begins (Walk
	// poses him before the line he walks through); the ledges, door 166 and the house's passages are walked.
	void KillAfterCompany() { for (int i = 0; i < hg.afterOwn.Size(); i++) { Actor a = hg.afterOwn[i]; if (a && a.health > 0) { a.bDormant = false; a.DamageMobj(null, null, 100000, 'None'); } } }
	// the four out of the leaf he hung on the eve
	int KillEveCompany()
	{
		int n = 0;
		let ti = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(ti.Next())) if (a.bIsMonster && a.health > 0 && TimeOf(a) == AjarHinge.EVE && !lv.IsTenant(a) && !(a is "AjarGateTenant")) { n++; a.bDormant = false; a.DamageMobj(null, null, 100000, 'None'); }
		return n;
	}
	// how much of the house AFTER is as on the eve: the sectors of the rest whose floor's flat is their twin's, and all
	int, int LikeTheEve()
	{
		int same, all;
		for (int i = 0; i < lv.stS.Size(); i++)
		{
			Sector a = lv.stS[i];
			for (int j = 0; j < a.lines.Size(); j++)
			{
				Line l = a.lines[j], e = LineNear((l.v1.p + l.v2.p) / 2 + (SHIFT, 0));
				if (!e) continue;
				Sector t = l.frontsector == a ? e.frontsector : e.backsector;
				if (!t) continue;
				all++;
				if (t.GetTexture(Sector.floor) == a.GetTexture(Sector.floor) && t.GetTexture(Sector.ceiling) == a.GetTexture(Sector.ceiling)) same++;
				break;
			}
		}
		return same, all;
	}
	// living monsters and lying items that can be met AFTER in the house outside Doom's first part
	int, int MetOutside()
	{
		int m, it;
		let ti = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(ti.Next()))
		{
			if (Map27.MarkOf(a.CurSector) < Map27.REST || a.bNoBlockmap) continue;
			if (a.bIsMonster && a.health > 0) m++;
			else if (a is "Inventory" && !Inventory(a).owner && a.bSpecial) it++;
		}
		return m, it;
	}
	Key KeyAfter(class<Key> c)
	{
		let ti = ThinkerIterator.Create(c);
		Key k;
		while (k = Key(ti.Next())) if (!k.owner && TimeOf(k) == AjarHinge.AFTER) return k;
		return null;
	}
	void StillChecks(string w, bool still)
	{
		int m, it, same, all;
		[m, it] = MetOutside();
		[same, all] = LikeTheEve();
		Key bk = KeyAfter("BlueCard"), yk = KeyAfter("YellowCard");
		bool cards = bk && yk && bk.bNoBlockmap == still && yk.bNoBlockmap == still && bk.bInvisible == still && yk.bInvisible == still;
		if (still) Check(w, lv.isStill && !lv.doomOut && m == 0 && it == 0 && same == all && all > 60 && cards, String.Format("monsters %d, items %d outside; %d of %d sectors as on the eve; cards hidden %d; put away %d", m, it, same, all, cards, lv.away.Size()));
		else Check(w, lv.doomOut && m > 20 && it > 20 && same * 4 < all && cards, String.Format("monsters %d, items %d outside; %d of %d sectors as on the eve; cards lie %d", m, it, same, all, cards));
	}
	// the fire door 166 at time t (1 AFTER, 2 the eve): shut, its steel leaf on both faces, nobody of Doom's through it
	bool FireShut(int t)
	{
		Vector2 o = (t * SHIFT, 0);
		string want = t == 1 ? "AJ0B0128" : "AJBO0128";
		for (int k = 0; k < 2; k++)
		{
			Line l = LineNear((k ? -88 : -104, -1120) + o);
			if (!l || !(l.flags & Line.ML_BLOCKMONSTERS) || (l.flags & Line.ML_MONSTERSCANACTIVATE) || l.special != 12 || !(TexMan.GetName(l.sidedef[0].GetTexture(Side.top)) ~== want)) return false;
		}
		return OpenAt((-96, -1120) + o) < 1;
	}
	// ... burst: open, no special, no hold, its pieces there (six, the leaning half solid in the way's south), the way by them
	bool FireBurst(int t)
	{
		Vector2 o = (t * SHIFT, 0);
		for (int k = 0; k < 2; k++)
		{
			Line l = LineNear((k ? -88 : -104, -1120) + o);
			if (!l || (l.flags & Line.ML_BLOCKMONSTERS) || l.special != 0) return false;
		}
		int n = 0, blocks = 0, low = 0;
		let ti = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(ti.Next()))
		{
			if ((a.pos.xy - (-96, -1120) - o).Length() > 200) continue;
			if (a is "AjarFireWreck" && (a is "AjarFireWreckOld") == (t == 1)) n++;
			if (a is "AjarFireWreckLow") { if (a.bSolid) low++; }
			else if (a is "AjarFireWreckBlock" && a.bSolid) blocks++;
		}
		return OpenAt((-96, -1120) + o) >= 95 && n == 6 && blocks == 1 && low == 6;
	}
	// a monster of the map's put before the door's way (inside) and stepped through it: does it pass?
	bool MonsterPasses(int t)
	{
		let a = Actor.Spawn("DoomImp", (t * SHIFT + -40, -1100, 0));
		if (!a) return false;
		a.ClearCounters();
		a.SetZ(a.floorz);
		bool ok = true;
		for (int x = -44; x >= -160 && ok; x -= 4) { ok = a.TryMove((t * SHIFT + x, -1100), 0); a.SetZ(a.floorz); }
		a.Destroy();
		return ok;
	}
	// the eve's company: living ones in all, in Doom's part, elsewhere in the eve's house
	int, int, int EveCompany()
	{
		int all, inside, away;
		let ti = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(ti.Next()))
		{
			if (!a.bIsMonster || a.health <= 0 || TimeOf(a) != AjarHinge.EVE || lv.IsTenant(a) || a is "AjarGateTenant") continue;
			all++;
			if (Map27.MarkOf(level.PointInSector(a.pos.xy - (SHIFT, 0))) == Map27.PART) inside++; else away++;
		}
		return all, inside, away;
	}
	void CompanyCheck(string w)
	{
		int all, inside, away;
		[all, inside, away] = EveCompany();
		Check(w, all == 6 && inside == 6 && away == 0, String.Format("%d living, %d in Doom's part, %d outside", all, inside, away));
	}
	// on the eve since a leaf hangs outside S and until the burst: shut or shutting, nobody of Doom's through it, no USE
	bool EveDoorHolds()
	{
		for (int k = 0; k < 2; k++)
		{
			Line l = LineNear(E(k ? -88 : -104, -1120));
			if (!l || !(l.flags & Line.ML_BLOCKMONSTERS) || l.special != 0) return false;
		}
		return !lv.burstAt && lv.brokenOpen == 1;
	}
	// what happened from the leaf's hanging on, watched each tic
	int breakerHp, useAtBlows, freedAtBlows, breakHurt;
	double breakerLetX;
	bool breakBad;
	Array<int> compIn, compOut;         // the leaf's company: seen in the gatehouse; the tic it was first out of it, before the frame
	Array<double> compOff;              // ... and how far off the frame's middle, along it, it came out
	Array<Actor> fogs, fogsFar;
	void WatchBreak(Actor mo)
	{
		if (!lv.burstAt && lv.companyFreed) breakBad = true;
		if (lv.breaker && lv.breakerWay == -1 && !breakerLetX) breakerLetX = lv.breaker.pos.x - 2 * SHIFT;
		Line fr = L(lv.outFrame);
		while (compIn.Size() < 4) { compIn.Push(0); compOut.Push(0); compOff.Push(0); }
		for (int i = 0; i < hg.eveOwn.Size() && fr; i++)
		{
			Actor a = hg.eveOwn[i];
			if (!a) continue;
			if (AjarHinge.InGatehouse(a.pos.xy, AjarHinge.EVE)) { compIn[i] = level.maptime; continue; }
			if (compOut[i]) continue;
			compOut[i] = level.maptime;
			Vector2 d = a.pos.xy - (fr.v1.p + fr.v2.p) / 2;
			compOff[i] = max(abs(d dot fr.delta.Unit()), abs(d dot AjarHinge.Front(fr)));
		}
		let ti = ThinkerIterator.Create("TeleportFog");
		Actor f;
		// (MODE 56: only those by the leaf: The Chasm's tenants, awake, fly over the pits' pads, and AFTER id's use id's teleporters)
		while (f = Actor(ti.Next()))
		{
			if (fogs.Find(f) < fogs.Size() || fogsFar.Find(f) < fogsFar.Size()) continue;
			if (!fought || !fr || (f.pos.xy - (fr.v1.p + fr.v2.p) / 2).Length() < 512) { fogs.Push(f); continue; }
			fogsFar.Push(f);
			Info("a teleporter's fog away from the leaf: " .. Where(f));
		}
	}
	bool CompanyWalked()
	{
		// (MODE 56: the hand shoots them as they come, some die in the leaf: all made, none by fog, each out or dead)
		if (fought) return hg.companyMade == 4 && hg.companyFog == 0 && hg.companyDropped == 0 && fogs.Size() == 0 && CompanyOut();
		bool ok = hg.companyMade == 4 && hg.companyThrough == 4 && hg.companyFog == 0 && hg.companyDropped == 0 && fogs.Size() == 0;
		for (int i = 0; i < 4 && ok; i++) ok = compIn[i] > 0 && compOut[i] == compIn[i] + 1 && compOff[i] < 40 && (i == 0 || compOut[i] > compOut[i - 1]);
		return ok;
	}
	string CompanyS()
	{
		string s = String.Format("frame %d: %d made, %d through, %d by fog, %d not; fogs %d;", lv.outFrame, hg.companyMade, hg.companyThrough, hg.companyFog, hg.companyDropped, fogs.Size());
		for (int i = 0; i < compIn.Size(); i++) s = s .. String.Format(" %d out at +%d, %.0f from the frame's middle;", i + 1, compOut[i] - lv.doomOutAt, compOff[i]);
		return s;
	}
	bool BreakInOrder()
	{
		return !breakBad && lv.companyFreed == (fought ? sixAtTheLeaf : 6) && lv.roarAt >= lv.doomOutAt && lv.blows == 3 && lv.roarAt < lv.blowAt[0] && lv.blowAt[1] == lv.blowAt[0] + 35 && lv.blowAt[2] == lv.blowAt[1] + 35
			&& lv.burstAt == lv.blowAt[2] && lv.breakState == Map27.B_BURST;
	}
	string BreakS() { return String.Format("from the leaf: roar +%d, blows %d: +%d +%d +%d, burst +%d; freed %d; the knight %s, health %d, way %d", lv.roarAt - lv.doomOutAt, lv.blows, lv.blowAt[0] - lv.doomOutAt, lv.blowAt[1] - lv.doomOutAt, lv.blowAt[2] - lv.doomOutAt,
		lv.burstAt - lv.doomOutAt, lv.companyFreed, Where(lv.breaker), lv.breaker ? lv.breaker.health : -1, lv.breakerWay); }
	// a solid piece of the wreck in the player's own box
	bool SolidWreckIn(Actor mo)
	{
		let ti = ThinkerIterator.Create("AjarFireWreckBlock");
		Actor a;
		while (a = Actor(ti.Next())) if (a.bSolid && abs(a.pos.x - mo.pos.x) < a.radius + mo.radius && abs(a.pos.y - mo.pos.y) < a.radius + mo.radius && a.pos.z + a.height > mo.pos.z) return true;
		return false;
	}
	// every old corpse AFTER is ten years old in its look; the six's, the breaker's and the company's are there
	string corpsesSaid;
	bool TenYearCorpses()
	{
		int n, bad, knights, steps;
		let si = ThinkerIterator.Create("AjarKennelStep");
		Actor st;
		while (st = Actor(si.Next())) if ((st.pos.xy - A(-96, -1120)).Length() < 200) steps++;
		let ti = ThinkerIterator.Create("AjarThenCorpse");
		AjarThenCorpse k;
		while (k = AjarThenCorpse(ti.Next()))
		{
			if (TimeOf(k) != AjarHinge.AFTER) continue;
			n++;
			if (k.Translation != Translation.GetID('AjarDried')) bad++;
			if (k.who == lv.breaker && lv.breaker && (k.pos.xy + (SHIFT, 0) - lv.breaker.pos.xy).Length() < 32) knights++;
		}
		corpsesSaid = String.Format("%d old corpses AFTER, %d of another look, the breaker's %d; steps of bones by the door %d", n, bad, knights, steps);
		return n >= 7 && bad == 0 && knights == 1 && steps == 0;
	}
	string Door166() { return String.Format("AFTER %.0f, the eve %.0f", OpenAt(A(-96, -1120)), OpenAt(E(-96, -1120))); }
	// === MODE=56: the fought walk ====================================================================================
	// (PLAN.md, "The fought walk: MAP27's walk"; foughtwalk.zs) The way of mode 1 with nobody held still and no god mode. The walk's clock
	// (tic) stands while the hand holds it. Its legs end when he is there, not when their time is up; a door that shut again
	// is pressed again; the break runs on the level's time and is watched on it.
	bool fought;
	string legName;                      // the leg he is on, for the table's places
	int legTics, legAt, legI, again, led, pressedAt, passed, retried;
	double legBest;
	int sixAtTheLeaf, gateTwins;         // of the six behind the fire door alive as the leaf hangs; the gate's company AFTER alive as he comes before S
	void LegBegins(string name) { legName = name; legTics = legAt = again = led = passed = retried = 0; legI = -1; legBest = 1e9; pressedAt = -1000; }
	// a leg along a path, n tics in mode 1: over once he is there, or 350 tics no nearer. The clock stands at its last tic till then
	bool LegOver(int n)
	{
		let mo = mo_();
		int first = cur - n;
		legTics++;
		double d = (walkGoal - mo.pos.xy).Length();
		if (pathI != legI || d < legBest - 4) { legI = pathI; legBest = d; legAt = legTics; }
		if (walking && again < 8 && legTics - legAt > 20 && legTics - pressedAt > 40 && DoorAgain(mo)) { again++; pressedAt = legAt = legTics; }
		if (!PathDone() && legTics - legAt <= 350) { if (tt == n - 1) tic--; return false; }
		tic = first + n - 1;
		tt = n - 1;
		return true;
	}
	// a leg that gets nowhere is walked round on foot, as in MAP30; not while a door he pressed goes up
	bool LedRound(PlayerPawn mo)
	{
		if (!fought || led > 700 || legTics - pressedAt < 70 || !AjarFoughtWalk.Get().Round(mo, walkGoal)) return false;
		led++;
		legAt = legTics;
		return true;
	}
	// a door that shut again while he fought before it or in it: USE at it (Doom's doors only: USE at a hung leaf takes it)
	bool DoorAgain(Actor mo)
	{
		FLineTraceData t;
		mo.LineTrace(mo.angle, 64, 0, TRF_THRUACTORS, 28, data: t);
		if (t.HitType != TRACE_HitWall || !t.HitLine || t.HitLine.special < 11 || t.HitLine.special > 13) return false;
		PressUse(mo);
		Info(String.Format("%s: the door ahead is shut: USE, %s", legName, Where(mo)));
		return true;
	}
	// a door pressed, n tics in mode 1: true on the tic it is to be checked. Fought: as soon as it stands open; pressed again
	// if it does not
	int opTics, opShut, opTries;
	bool Opens(Actor mo, int n, Vector2 p)
	{
		if (!Seg(n)) return false;
		if (!fought) return tt == n - 1;
		if (tt == 0) { opTics = opShut = opTries = 0; }
		opTics++;
		opShut = OpenAt(p) < 1 ? opShut + 1 : 0;
		if (OpenAt(p) < 56 && opTics < 1000)
		{
			// (a USE while it goes up would send it down again: only at a door that has stood shut for a while)
			// (back from a fight he may stand out of its reach, a few units off: nearer first)
			FLineTraceData ld;
			mo.LineTrace(mo.angle, 128, 0, TRF_THRUACTORS, 28, data: ld);
			Keys(opShut && ld.HitType == TRACE_HitWall && ld.Distance > 44 ? WALKKEY : 0);
			if (opShut > 20 && opTries < 8) { opTries++; opShut = 0; PressUse(mo); }
			if (tt == n - 1) tic--;
			return false;
		}
		Keys();
		tic = cur - 1;
		return true;
	}
	// Walk through a door; fought: over 8 tics after he has come out; back from a fight on the wrong side or before it still: again
	void Thru(Actor mo, string name, int from, int to, int n)
	{
		if (!fought) { Walk(mo, name, from, to, n); return; }
		if (At()) { LegBegins(name); Into(mo, from); }
		if (!Seg(n)) return;
		int first = cur - n;
		bool there = Near(mo, to, 200) && Past(to, mo.pos.xy) < 0;
		if (there) passed++;
		else { passed = 0; mo.angle = InAngle(from) + 180; }
		if (passed < 8 && tt < n - 1) return;
		if (!there && retried < 12)
		{
			retried++;
			Info(String.Format("%s: not through (%s): again", name, OutAt(mo, to)));
			Into(mo, from);
			if (!DoorAgain(mo)) { mo.angle = InAngle(from) + 180; }
			tic = first;
			return;
		}
		tic = first + n - 1;
		Keys();
		Check(name, there, OutAt(mo, to));
	}
	int LivingSix()
	{
		int n = 0;
		let it = level.CreateActorIterator(Map27.EVE_COMPANY);
		Actor a;
		while (a = it.Next()) if (a.health > 0) n++;
		return n;
	}
	int LivingTwins() { int n = 0; for (int i = 0; i < hg.afterOwn.Size(); i++) if (hg.afterOwn[i] && hg.afterOwn[i].health > 0) n++; return n; }
	bool CompanyOut()
	{
		for (int i = 0; i < hg.eveOwn.Size(); i++) if (hg.eveOwn[i] && hg.eveOwn[i].health > 0 && (i >= compOut.Size() || !compOut[i])) return false;
		return hg.companyMade == 4;
	}
	// the break: over when the fire door is burst, the breaker let go and the leaf's four out or dead, n tics of the level's
	// after the leaf hung at the least (mode 1's length); 2100 at the most
	bool BreakOver(int n)
	{
		int at = level.maptime - lv.doomOutAt;
		if (at < 2100 && (at < n || !lv.burstAt || lv.breakerWay >= 0 || !CompanyOut())) { if (tt == n - 1) tic--; return false; }
		tic = cur - 1;
		return true;
	}
	// each tic of the level's, before the walk's: true, the walk waits
	bool FoughtHolds(PlayerPawn mo)
	{
		let fw = AjarFoughtWalk.Get();
		if (lv.doomOut) WatchBreak(mo);
		fw.area = FoughtArea(mo);
		// put down elsewhere by the walk, or in the other time, with nothing left to fire: that fight's row ends there
		if (fw.row && !fw.held && !fw.passing && (mo.pos.xy - fw.lastAt).Length() > 256) fw.Close(mo);
		if (OutOfThePit(mo, fw)) return true;
		return fw.Holds(mo, String.Format("%s, %s", legName, fw.area));
	}
	// The Chasm's floor under the ledges hurts and has no way up but the pads: thrown off a ledge he runs to the nearest pad on foot, shoots
	// nothing (a row of its own), and from corridor 50 walks the leg on from there
	Array<double> outX, outY;
	bool inPit;
	int pitFalls, pitTics, pitStill;
	Vector2 pitAt;
	bool OutOfThePit(PlayerPawn mo, AjarFoughtWalk fw)
	{
		int t = TimeOf(mo) == AjarHinge.AFTER ? 1 : 2;
		if (!inPit)
		{
			if (!InChasm(mo, t) || mo.floorz > -40 || mo.pos.z > mo.floorz + 1) return false;
			inPit = true;
			pitFalls++;
			pitTics = pitStill = 0;
			outX.Clear(); outY.Clear();
			fw.Note(String.Format("off the ledge into the pit at (%.0f,%.0f,%.0f) of MAP24, fall %d, last hurt by %s", mo.pos.x - KX - t * SHIFT, mo.pos.y - KY, mo.pos.z, pitFalls, fw.lastBlow));
		}
		pitTics++;
		if (InCorridor50(mo, t) || mo.floorz > -40)
		{
			fw.PassOver(mo);
			fw.Elsewhere();
			inPit = false;
			mo.vel = (0, 0, 0);
			// on from the corridor's end of the ledges, both ways
			Vector2 c = K(-1110, -772, t);
			for (int i = 0; i < pathX.Size(); i++) if (((pathX[i], pathY[i]) - c).Length() < 1) { pathI = i; walking = false; legI = -1; }
			Info(String.Format("%s: out of the pit after %d tics, health %d, %s", legName, pitTics, mo.health, Where(mo)));
			return false;
		}
		fw.Pass(mo, legName .. ", in the pit, to its pad");
		pitStill = (mo.pos.xy - pitAt).Length() < 2 ? pitStill + 1 : 0;
		pitAt = mo.pos.xy;
		if (!outX.Size() || pitStill > 35) { pitStill = 0; if (!PadWay(mo, t) && pitTics % 350 == 1) fw.Note("no way to a pad found at " .. Where(mo)); }
		if (!outX.Size()) return true;
		int n = outX.Size() - 1;
		Vector2 d = (outX[n], outY[n]) - mo.pos.xy;
		if (d.Length() < 16 && n > 0) { outX.Pop(); outY.Pop(); return true; }
		mo.angle = VectorAngle(d.x, d.y);
		mo.player.cmd.forwardmove = RUNKEY;
		mo.player.cmd.sidemove = 0;
		mo.player.cmd.buttons = 0;
		mo.HandleMovement();
		mo.player.cmd.forwardmove = 0;
		return true;
	}
	// on foot from him to a pad that still teleports: a grid of 32, no step up over 24, any drop; the points, the next one last
	bool PadWay(PlayerPawn mo, int t)
	{
		outX.Clear(); outY.Clear();
		int w = 161, last = -1;
		Vector2 o = mo.pos.xy - (80, 80) * 32;
		Array<int> from, queue;
		Array<double> z;
		from.Resize(w * w); z.Resize(w * w);
		for (int i = 0; i < w * w; i++) from[i] = 0;
		bool pick = mo.bPickup, thru = mo.bThruActors;
		mo.bPickup = false;
		mo.bThruActors = true;
		int first = 80 * w + 80;
		from[first] = first + 1; z[first] = mo.floorz;
		queue.Push(first);
		static const int DX[] = { 1, -1, 0, 0 };
		static const int DY[] = { 0, 0, 1, -1 };
		for (int q = 0; q < queue.Size() && last < 0; q++)
		{
			int c0 = queue[q], cx = c0 % w, cy = c0 / w;
			Sector s = level.PointInSector(o + (cx, cy) * 32);
			for (int i = 0; i < padL.Size(); i++) if (padT[i] == t && padL[i].special == 70 && padL[i].backsector == s) last = c0;
			for (int k = 0; k < 4 && last < 0; k++)
			{
				int nx = cx + DX[k], ny = cy + DY[k], n = ny * w + nx;
				if (nx < 0 || ny < 0 || nx >= w || ny >= w || from[n]) continue;
				FCheckPosition tm;
				if (!mo.CheckPosition(o + (nx, ny) * 32, false, tm) || tm.floorz - z[c0] > 24 || tm.ceilingz - tm.floorz < mo.height) continue;
				from[n] = c0 + 1; z[n] = tm.floorz;
				queue.Push(n);
			}
		}
		mo.bPickup = pick;
		mo.bThruActors = thru;
		if (last < 0) return false;
		for (int c0 = last; c0 != first; c0 = from[c0] - 1) { outX.Push(o.x + (c0 % w) * 32); outY.Push(o.y + (c0 / w) * 32); }
		return outX.Size() > 0;
	}
	// the part of the level he is in, by time, for the table's comparison of the runs
	string FoughtArea(Actor mo)
	{
		int t = TimeOf(mo) == AjarHinge.AFTER ? 1 : 2;
		string w = t == 2 ? "the eve, " : lv.doomOut ? "AFTER, " : "AFTER at the start, ";
		if (AjarHinge.InGatehouse(mo.pos.xy, t == 1 ? AjarHinge.AFTER : AjarHinge.EVE)) return w .. "the gatehouse";
		if (InChasm(mo, t))
		{
			Vector2 p = mo.pos.xy - K(0, 0, t);
			if (mo.floorz < -40) return w .. "The Chasm's pits";
			if (p.x > -1200) return w .. "corridor 50";
			return w .. (p.x < -2850 && p.y > 380 ? "platform 31" : "The Chasm's ledges");
		}
		double x = mo.pos.x - t * SHIFT, y = mo.pos.y;
		if (InNightRoom(mo, t)) return w .. "the night room";
		if (x > 831 && y > -860 && y < 760) return w .. "the south-east hall";
		if (x > 380 && x <= 831 && y > -400 && y < -170) return w .. "the hall's corridor";
		if (Map27.MarkOf(level.PointInSector(A(x, y))) == Map27.PART || (x > -88 && y < -900)) return w .. "the museum's way (Doom's part)";
		if (x < -1504 && y > -740) return w .. "the passage to the night room";
		if (x < -1504 && y > -1400) return w .. "XB";
		if (x < -1300 && y > -1400) return w .. "XA";
		if (y > 700) return w .. "the north of the house (doorways 1 and 3)";
		return w .. "the octagon";
	}
	void TheWay(Actor mo)
	{
		if (At())
		{
			Check("startAfterInTheMuseumsWay", TimeOf(mo) == AjarHinge.AFTER && (mo.pos.xy - A(320, -1168)).Length() < 1 && !h.carried && Map27.MarkOf(mo.CurSector) == Map27.PART, Where(mo));
			Check("startLayout", door[4].frame == F(EF + 1) && flip.frame == F(BR_E) && AjarHinge.FlipSide(flip) == 2 && hg.Next() == 1 && !F(EF + 3).door && !F(DK_E).door
				&& hg.afterState[1] == AjarHinge.S_MOVED && hg.afterOwner[1] == 4 && !h.wayOutBuilt && NoDoorway2() && LeavesAtStart(),
				DoorS(door[4]) .. "; " .. FlipS() .. "; " .. LeavesS());
			AjarDoor o = F(Map27.S_A).door;
			Check("startLeafsOldSelfInS", o && o.IsOld() && o.oldOf == door[8] && LinkedTo(Map27.S_A, AX + 8) && !F(ROW_A).door && !F(ROW_A + 1).door && !F(ROW_A + 2).door, DoorS(o));
			StillChecks("startHouseStill", true);
			Check("pistolStartShellBoxes", ShellBoxes(A(416, -1168), 8) == 1 && GateShells(1) == 2 && GateShells(2) == 2,
				String.Format("by the shotgun %d, in the gatehouse AFTER %d, on the eve %d", ShellBoxes(A(416, -1168), 8), GateShells(1), GateShells(2)));
		}
		// AFTER on foot out of Doom's part by door 166 (real USE) into the still house
		Go("afterHallToDoor166", "200,-1120;-40,-1120", 1, 140, -40, -1120);
		if (At()) { PoseT(mo, 1, -40, -1120, 180); PressUse(mo); }
		if (Opens(mo, 60, A(-96, -1120))) Check("afterDoor166Opens", OpenAt(A(-96, -1120)) >= 56, Door166());
		Go("afterIntoTheStillHouse", "-180,-1120;-300,-1120", 1, 80, -300, -1120);
		// 1, 2: the ten-year door, hung in its frame AFTER
		if (At()) { Pose(mo, ten.pos.x, ten.pos.y + 40, 270); ten.Used(mo); }
		if (At()) Check("m1TenTaken", h.carried == ten, SaidNow());
		if (At()) { PoseAt(mo, TEN_A, 40); PressUse(mo); }
		if (At()) Check("m2TenHungAfter", ten.frame == F(TEN_A) && LinkedTo(TEN_A, TEN_E), SaidNow());
		Thru(mo, "tenToTheEve", TEN_A, TEN_E, 30);
		// on foot by the Institute's fire door 166 (real USE) into the sealed part, past its company, to S
		if (At()) { Check("eveFireDoorShut", FireShut(2), Door166()); CompanyCheck("eveCompanyInside"); PoseT(mo, 2, -300, -1120, 0); }
		Go("eveToTheFireDoor", "-160,-1120", 2, 60, -160, -1120);
		if (At()) { PoseT(mo, 2, -160, -1120, 0); PressUse(mo); }
		if (Opens(mo, 60, E(-96, -1120))) Check("eveFireDoorOpensByUse", OpenAt(E(-96, -1120)) >= 56 && !lv.doomOut, Door166());
		Go("eveByTheFireDoorToS", "-40,-1120;300,-1160;500,-1170;650,-1300;650,-1600;672,-1840", 2, 240, 672, -1840);
		if (Seg(150) && tt == 149) Check("eveFireDoorShutsItself", FireShut(2), Door166());
		// the eve: by the left leaf in S into the gatehouse, the ledges to platform 31: 3, the right leaf
		Thru(mo, "eveSIntoTheGatehouse", Map27.S_E, EX + 8, 30);
		if (At()) shellsWere = mo.CountInv("Shell");
		GoK("eveLedgesOut1", GateToCorridor(8) .. ";" .. Ledge(), 2, 1100, -2944, 448);
		// (the walk goes over the gatehouse's two; a fought one may be full after the first; the start's is behind him, he leaves the hall the other way)
		if (At()) Check("gatehouseShellsTakenOnTheWay", GateShells(1) == GateShells(2) && (fought ? GateShells(2) == 0 || shellsWere + 20 >= 50 : GateShells(2) == 0 && mo.CountInv("Shell") >= min(shellsWere + 40, 50)),
			String.Format("left on the eve %d, AFTER %d; shells %d, then %d", GateShells(2), GateShells(1), shellsWere, mo.CountInv("Shell")));
		if (At()) TakeOnPlatform(mo, door[10]);
		if (At()) Check("m3TakeTheRightLeaf", h.carried == door[10] && !lv.doomOut, SaidNow());
		GoK("eveLedgesBack1", LedgeBack() .. ";" .. CorridorToGate(8), 2, 1100, -860, GateFrontY(8));
		Thru(mo, "eveGatehouseOutByS1", EX + 8, Map27.S_E, 30);
		// doorway 1 (VIOLET) into the night room, the brass frame's twin (the Flip, PINK) into the hall
		Thru(mo, "eveD1IntoTheNightRoom", EF + 1, EX + 4, 30);
		Thru(mo, "eveBrassIntoTheHall", BR_E, EX + 2, 30);
		// 4: the right leaf in the row: Doom is out
		if (At()) StillChecks("stillUntilALeafHangs", true);
		if (At()) UseAt(mo, ROW_E + 2, 32);
		if (Seg(3) && tt == 2)
		{
			Check("m4RightLeafInTheRow", door[10].frame == F(ROW_E + 2) && !h.carried && LinkedTo(ROW_E + 2, EX + 10), SaidNow());
			Check("doomIsOut", lv.doomOut && lv.outFrame == ROW_E + 2 && lv.brokenOpen == 1 && lv.companyFreed == 0 && OpenAt(A(-96, -1120)) >= 95 && EveDoorHolds(), "door 166: " .. Door166());
			StillChecks("houseDoomsAgain", false);
			sixAtTheLeaf = LivingSix();
			int behind = 4;                    // (MODE 56: fewer if he has killed more of The Chasm's on the eve)
			if (fought) { behind = 0; for (int i = 0; i < lv.monA.Size(); i++) if (!Map27.Dead(lv.monA[i])) behind++; behind = min(behind, 4); }
			Check("companyBehindTheLeavesAfter", hg.afterCompanyMade >= behind && !hg.afterCompanyLoose, String.Format("%d", hg.afterCompanyMade));
			AjarDoor o = F(ROW_A + 2).door;
			Check("rightLeafsOldSelfInTheRow", o && o.IsOld() && !o.bInvisible && LinkedTo(ROW_A + 2, AX + 10), DoorS(o));
			Check("rightLeafInTheRowWhereItsOldSelfStands", RowLeaves(0, 0, 3) == "", RowLeaves(0, 0, 3) .. DoorS(door[10]));
		}
		if (At()) { PoseT(mo, 2, 1500, 128, 0); LegBegins("eveTheBreak"); }          // (out of the way of what comes out)
		if (Seg(340))
		{
			if (!fought) WatchBreak(mo);          // (MODE 56: FoughtHolds, each tic of the level's)
			if (fought ? BreakOver(340) : tt == 339)
			{
				Check("eveBreakInOrder", BreakInOrder(), BreakS());
				Check("eveCompanyOutOfTheLeaf", CompanyWalked(), CompanyS());
				Check("eveBreakerWalksOut", lv.breaker && lv.breakerWay == -1 && breakerLetX < -200, String.Format("let go at x %.0f; ", breakerLetX) .. Where(lv.breaker));
			}
		}
		if (At()) { Check("fireDoorBurstAtBothTimes", FireBurst(1) && FireBurst(2), Door166()); if (!fought) Info(String.Format("killed by script on the eve: %d", KillEveCompany())); }
		// by it into the gatehouse, the ledges: 5, YELLOW
		Thru(mo, "eveRowIntoTheGatehouse", ROW_E + 2, EX + 10, 30);
		GoK("eveLedgesOut2", GateToCorridor(10) .. ";" .. Ledge(), 2, 1100, -2944, 448);
		if (At()) TakeOnPlatform(mo, door[3]);
		if (At()) Check("m5TakeYellow", h.carried == door[3], SaidNow());
		GoK("eveLedgesBack2", LedgeBack() .. ";" .. CorridorToGate(8), 2, 1100, -860, GateFrontY(8));
		Thru(mo, "eveGatehouseOutByS2", EX + 8, Map27.S_E, 30);
		// on foot out by the burst door on the eve
		if (At()) PoseT(mo, 2, 200, -1120, 180);
		Go("eveOutByTheBurstDoor", "-40,-1110;-160,-1110;-300,-1120", 2, 120, -300, -1120);
		// (YELLOW in hand: S refuses it, before its leaf is taken)
		if (At()) { h.said = ""; UseAt(mo, Map27.S_E, 32); }
		if (At()) Check("sRefusesYellow", h.carried == door[3] && door[8].frame == F(Map27.S_E), SaidNow());
		// 6: YELLOW in doorway 1, taking VIOLET
		if (At()) UseLeaf(mo, door[4]);
		if (At()) Check("m6YellowInD1TakingViolet", door[3].frame == F(EF + 1) && h.carried == door[4] && LinkedTo(EF + 1, EX + 3), SaidNow());
		Thru(mo, "eveD1IntoXA", EF + 1, EX + 3, 30);
		Go("eveXAToXB", XAToXB(), 2, 160, -1560, -864);
		Go("eveXBTo152", XBTo152(), 2, 260, -1632, -776);
		Go("evePassageToNightRoom", PassageToNightRoom(), 2, 240, -2096, -500);
		// 7: VIOLET in the brass frame's twin, taking the Flip: AFTER its old self there, the way out
		if (At()) UseLeaf(mo, flip);
		if (At())
		{
			AjarDoor o = F(BR_A).door;
			Check("m7VioletInBrassTakingTheFlip", door[4].frame == F(BR_E) && h.carried == flip && LinkedTo(BR_E, EX + 4), SaidNow() .. "; " .. FlipS());
			Check("wayOutBuiltAfter", o && o.IsOld() && o.oldOf == door[4] && h.wayOutBuilt && AllExit(AjarHinge.AFTER) && NoneExit(AjarHinge.EVE), DoorS(o) .. "; " .. Mouths());
		}
		if (At()) PoseT(mo, 2, -2096, -500, 270);
		Go("eveNightRoomTo152", NightRoomTo152(), 2, 240, -1632, -700);
		Go("eve152ToXA", From152ToXA(), 2, 330, -1420, -920);
		Thru(mo, "eveXAToWByD1", EX + 3, EF + 1, 30);
		// 8: the Flip in doorway 3, onto the store
		if (At()) UseAt(mo, EF + 3, 32);
		if (At()) Check("m8FlipInD3OntoTheStore", flip.frame == F(EF + 3) && !h.carried && AjarHinge.FlipSide(flip) == 1 && LinkedTo(EF + 3, EX + 1), SaidNow() .. "; " .. FlipS());
		// to AFTER
		if (At()) PoseAt(mo, TEN_E, 48);
		Thru(mo, "tenToAfter", TEN_E, TEN_A, 30);
		// AFTER on foot by the burst door 166 into the museum's way
		if (At()) PoseT(mo, 1, -300, -1120, 0);
		Go("afterByTheBurstDoor166", "-180,-1120;-40,-1120;200,-1120", 1, 140, 200, -1120);
		// before S's old leaf: the gate's company comes out at him, once
		if (At()) { Check("afterCompanyHeldAwayFromTheLeaf", !hg.afterCompanyLoose, ""); gateTwins = LivingTwins(); PoseAt(mo, Map27.S_A, 300); LegBegins("afterBeforeS"); }
		if (Seg(10) && tt == 9) { Check("afterCompanyLetLooseAtTheLeaf", hg.afterCompanyLoose && (fought || hg.afterCompanyLet > 0) && hg.afterCompanyLet == (fought ? gateTwins : hg.afterCompanyMade), String.Format("let loose %d of %d, %d of them living", hg.afterCompanyLet, hg.afterCompanyMade, gateTwins)); if (!fought) KillAfterCompany(); }      // (MODE 56: none, if he has killed them all on the eve)
		Thru(mo, "afterSIntoTheGatehouse", Map27.S_A, AX + 8, 30);
		Thru(mo, "afterGatehouseIntoTheHall", AX + 10, ROW_A + 2, 30);
		// the hall: line 465 walked over opens id's closet 94: the blue card
		if (At()) PoseT(mo, 1, 1376, 600, 270);
		Go("afterLine465ToTheSteps", "1376,496;1376,464;1376,420;1440,420", 1, 160, 1440, 420);
		Go("afterIntoCloset93", "1440,352", 1, 60, 1440, 352);
		if (At()) Check("afterBlueCardTaken", mo.CountInv("BlueCard") > 0, Where(mo));
		Thru(mo, "afterHallIntoTheGatehouse", ROW_A + 2, AX + 10, 30);
		Thru(mo, "afterGatehouseOutByS", AX + 8, Map27.S_A, 30);
		// doorway 1 (YELLOW's old self, id's door by USE) onto XA
		if (At()) { UseAt(mo, AF + 1, 32); LegBegins("afterAtDoorway1"); }
		if (Opens(mo, 40, DoorSec(AF + 1).centerspot)) Check("afterD1OpensOntoXA", Opening(DoorSec(AF + 1)) >= 56 && LinkedTo(AF + 1, AX + 3), String.Format("open %.0f; ", Opening(DoorSec(AF + 1))) .. Line_(AF + 1));
		Thru(mo, "afterD1IntoXA", AF + 1, AX + 3, 30);
		// blue door 148 by real USE with the card, XB, door 152, the passage, the night room, into the brass frame's mouth
		Go("afterXATo148", "-1420,-1000;-1450,-864", 1, 120, -1450, -864);
		if (At()) { PoseT(mo, 1, -1450, -864, 180); PressUse(mo); }
		if (Opens(mo, 60, A(-1504, -864))) Check("afterDoor148OpensWithTheCard", OpenAt(A(-1504, -864)) >= 56, String.Format("open %.0f", OpenAt(A(-1504, -864))));
		Go("afterXBTo152", "-1560,-864;" .. XBTo152(), 1, 300, -1632, -776);
		if (At()) { PoseT(mo, 1, -1632, -776, 90); PressUse(mo); }
		if (Opens(mo, 40, A(-1632, -740))) Check("afterDoor152Opens", OpenAt(A(-1632, -740)) >= 56, String.Format("open %.0f", OpenAt(A(-1632, -740))));
		if (At()) { Path(PassageToNightRoom() .. ";-2096,-488;-1900,-488", 1); LegBegins("afterIntoTheBrassFrame"); }
		if (Seg(300) && (fought ? LegOver(300) : tt == 299)) Check("intoTheBrassFrameEndsTheLevel", false, Where(mo) .. "; " .. Mouths());
	}

	// --- the secret way's clues and its count (PLAN.md, "MAP27: the secret way's clues and its count", 2026-12-08) ----
	// the pocket behind the burst wall (t: 1 AFTER, 2 the eve), the hole's face toward the hall AFTER (AjarHinge.MOUTH_ID:
	// bricked up while whole), the eve's face of the same mouth (the alcove's), the pieces of id's line 827 beside it AFTER
	// (north y -256..-400, south -528..-672)
	Sector PocketSec(int t) { return level.PointInSector(t == 1 ? A(2160, -464) : E(2160, -464)); }
	Line MouthLine() { return L(AjarHinge.MOUTH_ID); }
	Sector EveHoleSec() { let it = level.CreateSectorTagIterator(AjarHinge.EVE_HOLE_TAG); int i = it.Next(); if (i < 0) return null; return level.sectors[i]; }
	Line EveMouth() { return LineNear(E(1984, -464)); }
	string Tex(Line l, int part) { return l ? TexMan.GetName(l.sidedef[0].GetTexture(part)) : "none"; }
	string Face(Line l) { return l ? String.Format("line %d id %d special %d top %s mid %s, offsets top %.0f mid %.0f; mouth lights %d%s", l.Index(), l.GetID(0), l.special, Tex(l, Side.top), Tex(l, Side.mid), l.sidedef[0].GetTextureXOffset(Side.top), l.sidedef[0].GetTextureXOffset(Side.mid), MouthLights(), hg.mouthLight ? " at " .. Where(hg.mouthLight) : "") : "none"; }
	// the small neutral light before the mouth (AjarMouthLight): how many in the level, and whether the one is AFTER just
	// before the mouth on the hall's side
	int MouthLights() { int n = 0; let ti = ThinkerIterator.Create("AjarMouthLight"); Actor a; while (a = Actor(ti.Next())) n++; return n; }
	bool MouthLightThere() { Actor a = hg.mouthLight; return MouthLights() == 1 && a && TimeOf(a) == AjarHinge.AFTER && (a.pos.xy - A(1960, -464)).Length() < 1 && abs(a.pos.z - 64) < 1; }
	// whole AFTER: the hall's face wears the brick (its upper), nothing across it, its special for USE; the light before it
	bool StillNow() { return lv.isStill && !lv.doomOut; }
	bool Bricked() { Line l = MouthLine(); return l && Tex(l, Side.top) ~== (StillNow() ? AjarHinge.BRICK27S : AjarHinge.BRICK27) && l.sidedef[0].GetTexture(Side.mid).IsNull() && l.special == 130 && MouthLightThere(); }
	// burst: as before the clues (id's wall above, the hole's picture, no special), no light of the mouth's
	bool HoleFaced() { Line l = MouthLine(); return l && Tex(l, Side.top) ~== AjarHinge.WALL27 && Tex(l, Side.mid) ~== "AJGHOL27" && l.special == 0 && MouthLights() == 0; }
	// the face's upper continues id's wall either side: the same texture's offsets run on along line 827 (by 64, the
	// wall's width: BIGBRIK3), and the brick's own (128 wide) is laid for the offset 144 (tools/gfx_hinge.py BRICK27)
	string Run827()
	{
		Line n = LineNear(A(1984, -328)), m = MouthLine(), s = LineNear(A(1984, -600));
		if (!n || !m || !s) return "missing";
		double on = n.sidedef[0].GetTextureXOffset(Side.mid), om = m.sidedef[0].GetTextureXOffset(Side.top), os = s.sidedef[0].GetTextureXOffset(Side.mid);
		string wall = StillNow() ? AjarHinge.EVE_WALL27 : AjarHinge.WALL27;
		bool ok = Tex(n, Side.mid) ~== wall && Tex(s, Side.mid) ~== wall && (om - on - n.delta.Length()) % 64 == 0
			&& (os - om - m.delta.Length()) % 64 == 0 && om % 128 == 16 && m.sidedef[0].GetTextureYOffset(Side.top) == 0;
		return String.Format("%s: north %s offset %.0f (%.0f long), the mouth top offset %.0f (%.0f long), south %s offset %.0f", ok ? "ok" : "BROKEN", Tex(n, Side.mid), on, n.delta.Length(), om, m.delta.Length(), Tex(s, Side.mid), os);
	}
	// the eve's: whole, the same patch in its own wall, the mortar fresh, USE heard; fallen, the hall's wall over the hole
	bool EveBricked() { Line l = EveMouth(); return l && l.GetID(0) == AjarHinge.EVE_MOUTH_ID && Tex(l, Side.top) ~== "AJGBRK2E" && l.special == 130 && OpenAt(E(2000, -464)) < 1; }
	bool EveMouthOpen() { Line l = EveMouth(); return l && Tex(l, Side.top) ~== AjarHinge.EVE_WALL27 && l.special == 0 && OpenAt(E(2000, -464)) >= 120; }

	// --- the still house's things (map27.zs KeepThings) ---
	// each of the eve's things in the rooms kept has its twin AFTER at its place, dusty, giving no light; none else
	void KeptChecks(string w, bool there)
	{
		int want, have, bad, lights, finds, palms, solid;
		string first = "";
		let ti = ThinkerIterator.Create("Actor");
		Actor a;
		Array<Actor> eve;
		while (a = Actor(ti.Next()))
		{
			let k = AjarStillThing(a);
			if (k)
			{
				have++;
				if (!k.of || (k.pos - k.of.pos + (SHIFT, 0, 0)).Length() > 0.01 || TimeOf(k) != AjarHinge.AFTER || !k.Translation || k.radius != (k is "AjarStillSolid" ? k.of.radius : k.default.radius)) { bad++; first = Where(k); }
				if (k.sprite == Actor.GetSpriteIndex('AJSO') || k.sprite == Actor.GetSpriteIndex('TLMP')) finds++;
				if (k.bSolid) { solid++; if (k.Translation == Translation.GetID('AjarStillPalm')) palms++; }
			}
			else if (a is "PointLight" && TimeOf(a) == AjarHinge.AFTER && a.CurSector.GetUDMFInt('user_doom27') >= 2) lights++;
			if (a.CurSector.GetUDMFInt('user_keep27') && (a is "AjarEve27" || a is "AjarEve27Part" || a is "AjarStudy27" || a is "AjarStudy27Part")) want++;
		}
		want--;                       // (the fire door's card: AFTER has its own)
		string s = String.Format("%d of the eve's in the rooms kept, %d AFTER (%d solid, %d palms, %d of the finds' lamp and firesticks), %d wrong %s", want, have, solid, palms, finds, bad, first);
		if (there) Check(w, have == want && have > 100 && bad == 0 && finds == 3 && palms == 2 && lv.kept.Size() == have, s);
		else Check(w, have == 0 && lv.kept.Size() == 0 && lv.doomOut, s);
	}
	// the way from door 166 to the ten-year door AFTER for a walker 64 wide (a grid of 16): found or not, its corners
	string keptWay;
	Array<double> wayX, wayY;
	bool WideWay(Actor mo, Vector2 from, Vector2 to)
	{
		int GRID = 16, X0 = -1520, Y0 = -1300, GW = 90, GH = 220;
		wayX.Clear(); wayY.Clear();
		keptWay = "";
		let b = Actor.Spawn("DoomImp", (A(from.x, from.y), 0));
		if (!b) return false;
		b.ClearCounters();
		b.A_SetSize(32, 56); b.SetZ(b.floorz);
		bool sol = mo.bSolid;
		mo.bSolid = false;
		Array<int> prev, todo;
		Array<double> fz;
		prev.Resize(GW * GH); fz.Resize(GW * GH);
		for (int i = 0; i < GW * GH; i++) prev[i] = -2;
		int s = int(round((from.y - Y0) / GRID)) * GW + int(round((from.x - X0) / GRID)), g = int(round((to.y - Y0) / GRID)) * GW + int(round((to.x - X0) / GRID));
		prev[s] = -1; todo.Push(s);
		fz[s] = b.floorz;
		for (int i = 0; i < todo.Size() && prev[g] == -2; i++)
		{
			int c = todo[i], x = c % GW, y = c / GW;
			for (int d = 0; d < 4; d++)
			{
				int nx = x + (d == 0 ? 1 : d == 1 ? -1 : 0), ny = y + (d == 2 ? 1 : d == 3 ? -1 : 0), n = ny * GW + nx;
				if (nx < 0 || ny < 0 || nx >= GW || ny >= GH || prev[n] != -2) continue;
				Vector2 q = A(X0 + nx * GRID, Y0 + ny * GRID);
				b.SetOrigin((b.pos.xy, fz[c]), false);
				if (!b.CheckPosition(q)) continue;
				double lo = -9999, hi = 9999;          // (the floor's highest and the ceiling's lowest under the box)
				for (int k = 0; k < 9; k++)
				{
					Vector2 v = q + ((k % 3 - 1) * 31, (k / 3 - 1) * 31);
					Sector sc = level.PointInSector(v);
					lo = max(lo, sc.floorplane.ZAtPoint(v)); hi = min(hi, sc.ceilingplane.ZAtPoint(v));
				}
				if (hi - lo < 56 || abs(lo - fz[c]) > 24) continue;
				prev[n] = c; fz[n] = lo;
				todo.Push(n);
			}
		}
		b.Destroy();
		mo.bSolid = sol;
		if (prev[g] == -2) { keptWay = String.Format("not found from (%.0f,%.0f): %d places reached", from.x, from.y, todo.Size()); return false; }
		Array<int> way;
		for (int c = g; c != -1; c = prev[c]) way.Insert(0, c);
		int last = 0;
		for (int i = 1; i < way.Size(); i++)
		{
			wayX.Push(X0 + (way[i] % GW) * GRID); wayY.Push(Y0 + (way[i] / GW) * GRID);
			int step = way[i] - way[i - 1];
			if (i + 1 == way.Size() || way[i + 1] - way[i] != step) keptWay = keptWay .. (keptWay == "" ? "" : ";") .. String.Format("%d,%d", X0 + (way[i] % GW) * GRID, Y0 + (way[i] / GW) * GRID);
		}
		return true;
	}
	// what stands on the eve in sight of that way and is not kept: the rooms' sectors (for map_vacant.KEEP_ROWS)
	string SeenFromTheWay()
	{
		let e = Actor.Spawn("MapSpot", (E(-300, -1120), 0));
		Array<int> secs, n;
		let ti = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(ti.Next()))
		{
			if (TimeOf(a) != AjarHinge.EVE || a.CurSector.GetUDMFInt('user_keep27') || !(a is "AjarEve27" || a is "AjarEve27Part" || a is "AjarStudy27Part" || a is "AjarStudy27")) continue;
			bool seen = false;
			for (int i = 0; i < wayX.Size() && !seen; i += 3)
			{
				Sector s = level.PointInSector(E(wayX[i], wayY[i]));
				e.SetOrigin((E(wayX[i], wayY[i]), s.floorplane.ZAtPoint(E(wayX[i], wayY[i]))), false);
				seen = e.CheckSight(a, SF_IGNOREVISIBILITY | SF_IGNOREWATERBOUNDARY);
			}
			if (!seen) continue;
			int k = secs.Find(a.CurSector.Index());
			if (k == secs.Size()) { secs.Push(a.CurSector.Index()); n.Push(0); }
			n[k]++;
		}
		e.Destroy();
		string r = "";
		for (int i = 0; i < secs.Size(); i++) r = r .. String.Format("sector %d at (%.0f,%.0f): %d; ", secs[i], level.sectors[secs[i]].centerspot.x - 2 * SHIFT, level.sectors[secs[i]].centerspot.y, n[i]);
		return r;
	}

	// === MODE=2: AFTER as the level begins =========================================================================
	void AfterAtStart(Actor mo)
	{
		if (At())
		{
			StillChecks("houseStillAtTheStart", true);
			KeptChecks("theStillHouseKeepsItsThings", true);
			Check("wayToTheTenYearDoorClearBy64", WideWay(mo, (-240, -1120), (-1312, 2096)), keptWay);
			Info("in sight of that way on the eve and not kept: " .. SeenFromTheWay());
			Check("startInTheMuseumsWay", (mo.pos.xy - A(320, -1168)).Length() < 1, Where(mo));
			Check("door166HoldsDoom", FireShut(1), Door166());
			Check("eveFireDoorShut", FireShut(2), Door166());
			CompanyCheck("eveCompanyInside");
			// (the far face: the night room's door shut as that side's Doom door, its stub a slave of doorway 1's door sector,
			// hinge.zs Slave; until 2026-12-08 a still mid texture, Walled)
			Check("afterDoorway1Moved", hg.afterState[1] == AjarHinge.S_MOVED && hg.afterOwner[1] == 4 && Opening(DoorSec(AF + 1)) < 1 && L(AF + 1).special == 12 && L(AX + 4).special == 12
				&& ShutDoorFace(AX + 4, "AJHIB5"), Line_(AF + 1) .. "; " .. Line_(AX + 4) .. String.Format("; its back sector open %.0f", Opening(L(AX + 4).backsector)));
			Check("afterDoorway3Sealed", hg.afterState[3] == AjarHinge.S_SEALED && Walled(AF + 3, "AJHSEAL") && Walled(AX + 3, "AJHSEAL"), Line_(AF + 3) .. "; " .. Line_(AX + 3));
			// (the gate as a loop, 2026-12-21: the Flip hangs on the eve from the first tic in the brass frame's twin, PINK,
			// onto the hall; AFTER its old self there, open onto the hall; the store's side a wall at both times)
			AjarDoor fo = F(BR_A).door;
			Check("afterFlipOldSelfInBrassOntoTheHall", fo && fo.IsOld() && fo.oldOf == flip && LinkedTo(BR_A, AX + 2) && LinkedTo(AX + 2, BR_A) && Walled(AX + 1, "AJFO3") && NoneExit(AjarHinge.AFTER),
				DoorS(fo) .. "; " .. Line_(BR_A) .. "; " .. Line_(AX + 1) .. "; " .. Line_(AX + 2));
			Check("eveFlipInBrassOntoTheHall", flip.frame == F(BR_E) && AjarHinge.FlipSide(flip) == 2 && hg.Next() == 1 && LinkedTo(BR_E, EX + 2) && Walled(EX + 1, "AJFS3"),
				FlipS() .. "; " .. Line_(EX + 1) .. "; " .. Line_(EX + 2));
			Check("noDoorway2", NoDoorway2(), String.Format("frame faces %d %d, frames %d %d", L(AF + 2) != null, L(EF + 2) != null, F(AF + 2) != null, F(EF + 2) != null));
			// the yard's south wall where doorway 2's mouth was: one wall, its texture and offsets as its neighbours'
			for (int t = 1; t <= 2; t++)
			{
				Line m = LineNear((544 + t * SHIFT, -128)), e = LineNear((656 + t * SHIFT, -128)), w = LineNear((432 + t * SHIFT, -128));
				string mt = m ? TexMan.GetName(m.sidedef[0].GetTexture(Side.mid)) : "none", et = e ? TexMan.GetName(e.sidedef[0].GetTexture(Side.mid)) : "none", wt = w ? TexMan.GetName(w.sidedef[0].GetTexture(Side.mid)) : "none";
				double mx = m ? m.sidedef[0].GetTextureXOffset(Side.mid) : -1, ex = e ? e.sidedef[0].GetTextureXOffset(Side.mid) : -1, wx = w ? w.sidedef[0].GetTextureXOffset(Side.mid) : -1;
				Check("doorway2WallAsItsNeighbours" .. (t == 1 ? "After" : "Eve"), m && e && w && !m.backsector && mt == et && mt == wt && m.delta.Length() == 128,
					String.Format("%s: the wall %s offset %.0f, east %s %.0f, west %s %.0f", TimeName(t == 1 ? AjarHinge.AFTER : AjarHinge.EVE), mt, mx, et, ex, wt, wx));
			}
			// the left leaf in S at both times; the row empty at both
			bool ew = true;
			for (int n = 9; n <= 10; n++) ew = ew && Walled(EX + n);
			AjarDoor so = F(Map27.S_A).door;
			Check("leftLeafInS", door[8].frame == F(Map27.S_E) && LinkedTo(Map27.S_E, EX + 8) && so && so.IsOld() && so.oldOf == door[8] && !so.bInvisible && so.sprite == Actor.GetSpriteIndex('AJGD') && so.BackTex() == "AJGT1"
				&& LinkedTo(Map27.S_A, AX + 8) && LinkedTo(AX + 8, Map27.S_A), DoorS(door[8]) .. "; " .. DoorS(so));
			Check("afterRowEmpty", !F(ROW_A).door && !F(ROW_A + 1).door && !F(ROW_A + 2).door && Walled(ROW_A) && Walled(DK_A, "AJHSEAL"), Line_(ROW_A) .. "; " .. Line_(DK_A));
			Check("eveOtherLeavesHangNowhere", ew && Walled(DK_E), Line_(EX + 9) .. "; " .. Line_(DK_E));
			Check("eveRowEmpty", !F(147).door && !F(148).door && !F(149).door && Walled(147) && Walled(149), Line_(148));
			Check("burstWallWholeAfter", !hg.holeBurst && HoleOpen() < 0.01, String.Format("hole %.0f", HoleOpen()));
			Sector eh = EveHoleSec();
			Check("burstWallWholeOnTheEve", eh && !hg.eveHoleOpen && eh.ceilingplane.ZAtPoint(eh.centerspot) - eh.floorplane.ZAtPoint(eh.centerspot) < 0.01, eh ? String.Format("the eve's hole sector %d", eh.Index()) : "no eve hole");
			// the secret way's count and its clue (2026-12-08): 18 secrets, all AFTER; the pocket AFTER is one of them, and
			// nothing else of the secret way is (the hole, the eve's pocket, the found room, the secret night room behind its
			// gate: 2026-12-16)
			Check("eighteenSecretsAllAfter", level.total_secrets == 18 && secretsAfter + secretsHeld == 18 && secretsHeld == 13 && secretsEve == 0,
				String.Format("level %d, AFTER %d and %d held back, the eve %d", level.total_secrets, secretsAfter, secretsHeld, secretsEve));
			Sector fra = level.PointInSector(A(2528, -544)), fre = level.PointInSector(E(2528, -544)), swa = level.PointInSector(A(2448, -240)), swe = level.PointInSector(E(2560, -350));
			Check("thePocketAfterIsTheSecret", PocketSec(1).isSecret() && !HoleSec().isSecret() && !PocketSec(2).isSecret() && !fra.isSecret() && !fre.isSecret() && !swa.isSecret() && !swe.isSecret()
				&& PocketSec(1) != HoleSec() && fra != PocketSec(1) && swa != fra,
				String.Format("secret: the pocket AFTER %d (sector %d), the hole %d, the eve's pocket %d, the found room %d / %d, the secret night room %d / %d (sectors %d, %d)", PocketSec(1).isSecret(), PocketSec(1).Index(),
				HoleSec().isSecret(), PocketSec(2).isSecret(), fra.isSecret(), fre.isSecret(), swa.isSecret(), swe.isSecret(), fra.Index(), swa.Index()));
			Check("eveMouthShut", EveBricked(), Face(EveMouth()));
			// id's exit: no exit line and no exit switch at either time (sector 149 and its switch 784 cut away); only
			// the night room's mouths (HOME_MOUTH), once the way out is built, and AFTER the secret night room's mouths
			// (SECRET_MOUTH, 2026-12-16) once its door is hung in its brass frame
			int exits = 0, switches = 0;
			string s = "";
			for (int i = 0; i < level.lines.Size(); i++)
			{
				Line l = level.lines[i];
				int t = when.TimeOf(l.v1.p);
				if (t != AjarHinge.AFTER && t != AjarHinge.EVE) continue;
				Vector2 lm = (l.v1.p + l.v2.p) / 2;
				if ((l.special == 243 || l.special == 244) && l.GetID(0) != HOME_MOUTH && l.GetID(0) != 591) { exits++; s = s .. String.Format("line %d special %d; ", l.Index(), l.special); }
				for (int k = 0; k < 2; k++)
				{
					if (!l.sidedef[k]) continue;
					for (int p = 0; p < 3; p++) { string tx = TexMan.GetName(l.sidedef[k].GetTexture(p)); if (tx ~== "SW1EXIT" || tx ~== "SW2EXIT") { switches++; s = s .. String.Format("line %d %s; ", l.Index(), tx); } }
				}
			}
			Check("idsExitGone", exits == 0 && switches == 0, String.Format("exit lines %d, exit switches %d: ", exits, switches) .. s);
		}
		// ... and walked by him, among the things
		if (At()) PoseT(mo, 1, -240, -1120, 180);
		Go("afterWalkedToTheTenYearDoor", keptWay, 1, 1100, -1312, 2096);
		Stopped(mo, "afterDoorway3Stops", AF + 3);
		Stopped(mo, "afterStoreSideStops", AX + 1);
		Stopped(mo, "afterDoorway3StopsFromXA", AX + 3);
		Stopped(mo, "eveStoreSideStops", EX + 1);
		// doorway 2's yard side: the yard's south wall at both times (walked into from the yard: stopped)
		WallAt(mo, "doorway2WallAfter", 1, 608, -128, 480, -128);
		WallAt(mo, "doorway2WallEve", 2, 608, -128, 480, -128);
		// the back passages: their mouths wall at both times (the store's 664, the hall's 662 and 682, the canteen 70's 685)
		for (int t = 1; t <= 2; t++)
		{
			string w = t == 1 ? "After" : "Eve";
			WallAt(mo, "backPassageStore664Wall" .. w, t, 1840, 1024, 1744, 1024);
			WallAt(mo, "backPassageHall662Wall" .. w, t, 1344, 736, 1472, 736);
			WallAt(mo, "backPassageHall682Wall" .. w, t, 1960, -768, 1896, -832);
		}
		// no card can be had: the blue lies in the south-east hall's closet 93, the yellow in the store's bay 32 (sector
		// 35), and neither part is joined to the rest AFTER (doorway 3 sealed, doorway 1 onto the night room, the Flip's
		// two sides walls, doorway 2 a wall, the back passages wall; the build's parts check floods the rest)
		if (At())
		{
			Inventory bc, yc;
			let ti = ThinkerIterator.Create("Key");
			Key k;
			while (k = Key(ti.Next())) if (!k.owner && TimeOf(k) == AjarHinge.AFTER) { if (k is "BlueCard") bc = k; else if (k is "YellowCard") yc = k; }
			Check("noCardCanBeHad", bc && bc.CurSector == level.PointInSector(A(1440, 352)) && bc.bNoBlockmap && yc && yc.CurSector == level.PointInSector(A(1616, 1344)) && yc.bNoBlockmap && hg.afterState[3] == AjarHinge.S_SEALED
				&& hg.afterState[1] == AjarHinge.S_MOVED && hg.afterOwner[1] == 4 && Walled(AX + 1) && wallsFailed == 0,
				String.Format("blue %s, yellow %s; walls failed %d", bc ? Where(bc) : "none", yc ? Where(yc) : "none", wallsFailed));
		}
		// doorway 1: the night room's door's old self, id's door by USE, onto the night room
		if (At()) UseAt(mo, AF + 1, 32);
		if (Seg(40) && tt == 39) Check("afterD1OpensOntoNightRoom", Opening(DoorSec(AF + 1)) >= 56 && LinkedTo(AF + 1, AX + 4) && LinkedTo(AX + 4, AF + 1), String.Format("open %.0f; ", Opening(DoorSec(AF + 1))) .. Line_(AF + 1));
		// (the store's side of doorway 1 stays a wall while its door sector is open: the Flip hangs nowhere AFTER)
		if (At()) Check("afterStoreSideWallWhileD1Open", Walled(AX + 1, "AJFO3") && Opening(DoorSec(AF + 1)) >= 56, Line_(AX + 1));
		Walk(mo, "afterD1ToNightRoom", AF + 1, AX + 4, 30);
		if (At()) Check("afterInTheNightRoom", InNightRoom(mo, 1), Where(mo));
		// from the night room through the Flip's old self in the brass frame into the hall, still as the rest; id's closet with
		// the blue card stands open there (the eve's arch), nothing lies in it
		Walk(mo, "afterBrassIntoTheHall", BR_A, AX + 2, 30);
		if (At()) PoseT(mo, 1, 1376, 600, 270);
		Go("afterStillCloset94", "1376,496;1376,464;1376,420;1440,420;1440,352", 1, 220, 1440, 352);
		if (At()) Check("afterNoCardInTheCloset", !mo.CountInv("BlueCard"), Where(mo));
		Walk(mo, "afterHallToTheNightRoom", AX + 2, BR_A, 30);
		// (doorway 1's timed door has shut meanwhile: opened again from the night room's side)
		if (At()) UseAt(mo, AX + 4, 32);
		if (Seg(40) && tt == 39) Check("afterD1OpensFromTheNightRoom", Opening(DoorSec(AF + 1)) >= 56, String.Format("open %.0f", Opening(DoorSec(AF + 1))));
		Walk(mo, "afterNightRoomToD1", AX + 4, AF + 1, 30);
		// from the night room on foot: the passage, 152 (the eve's arch), XB; the blue door boarded up
		if (At()) PoseT(mo, 1, -2096, -500, 270);
		Go("afterNightRoomToPassage", NightRoomTo152(), 1, 240, -1632, -700);
		Go("afterPassageToXB", "-1632,-776;-1632,-800;-1690,-1000;-1660,-1190;-1568,-1190;-1568,-864", 1, 340, -1568, -864);
		if (At()) { mo.GiveInventory("BlueCard", 1); PoseT(mo, 1, -1548, -864, 0); PressUse(mo); }
		if (Seg(40) && tt == 39) { Check("afterDoor148BoardedUp", OpenAt(A(-1504, -864)) < 1, String.Format("open %.0f", OpenAt(A(-1504, -864)))); mo.TakeInventory("BlueCard", 99); }
		WallAt(mo, "afterDoor148ShutFromXB", 1, -1512, -800, -1512, -928);
		// the fire door holds Doom at both times while he has it open, and shuts itself
		for (int t = 1; t <= 2; t++)
		{
			string w = t == 1 ? "after" : "eve";
			if (At()) { PoseT(mo, t, -160, -1120, 0); PressUse(mo); }
			if (Seg(50) && tt == 49) Check(w .. "OpenFireDoorHoldsMonsters", OpenAt((t * SHIFT - 96, -1120)) >= 90 && !MonsterPasses(t), Door166());
			if (Seg(200) && tt == 199) Check(w .. "FireDoorShutsItself", FireShut(t), Door166());
		}
		if (At()) KeptChecks("theThingsThereUntilTheBreak", true);
		// the first leaf hung on the eve outside S: burst at both times, the company free
		if (At()) { CompanyCheck("eveCompanyInsideStill"); PoseT(mo, 2, 1500, 128, 0); HangIn(door[10], ROW_E + 2, mo); h.carried = null; }
		// AFTER it is burst at once; on the eve the breaker first (map27.zs BreakTick): the door whole and deaf, the knight
		// unhurt, he at the door's very face as it bursts
		if (Seg(5) && tt == 4) Check("burstAfterAtOnceNotYetOnTheEve", lv.doomOut && FireBurst(1) && EveDoorHolds() && lv.companyFreed == 0 && lv.breakState == Map27.B_BLOWS && lv.breaker && lv.breaker.health > 0 && !(lv.breaker.pos.x < 2 * SHIFT - 64), Door166() .. "; " .. BreakS());
		if (At()) KeptChecks("theThingsGoneWithDoomOut", false);
		if (At()) { PoseT(mo, 2, -160, -1120, 0); PressUse(mo); }
		if (Seg(45))
		{
			WatchBreak(mo);
			if (tt % 5 == 0) { PressUse(mo); if (lv.blows) useAtBlows++; }
			if (tt == 40) { breakerHp = lv.breaker.health; lv.breaker.DamageMobj(mo, mo, 5000, 'None'); }
			if (tt == 44) Check("breakerUnhurtBeforeTheBurst", lv.breaker && lv.breaker.health == breakerHp && lv.breakState == Map27.B_BLOWS, BreakS());
		}
		if (At()) { Check("fireDoorDeafDuringTheBlows", OpenAt(E(-96, -1120)) < 6 && lv.blows >= 1 && useAtBlows >= 2, String.Format("USE %d times; ", useAtBlows) .. Door166()); PoseT(mo, 2, -121, -1160, 0); }
		if (Seg(110))
		{
			WatchBreak(mo);
			if (lv.burstAt && level.maptime == lv.burstAt + 2) Check("burstOnNobody", !SolidWreckIn(mo), Where(mo));
			if (lv.burstAt && level.maptime == lv.burstAt + 3) Path("-160,-1160;-300,-1200", 2);
		}
		if (At()) { StopPath(); Check("walkedAwayFromTheBurst", (mo.pos.xy - E(-300, -1200)).Length() < 40, Where(mo)); }
		if (At()) Check("breakInOrder", BreakInOrder(), BreakS());
		if (Seg(150)) { WatchBreak(mo); if (tt == 149) Check("companyThroughTheRowsLeaf", CompanyWalked(), CompanyS()); }
		if (At()) Check("burstAtBothTimes", lv.doomOut && lv.companyFreed == 6 && FireBurst(1) && FireBurst(2), Door166());
		if (At()) { Info(String.Format("killed by script on the eve: %d", KillEveCompany())); Check("breakerKillable", lv.breaker && lv.breaker.health <= 0, ""); }
		if (Seg(60) && tt == 59) Check("tenYearCorpses", TenYearCorpses() , corpsesSaid);
		if (At()) Check("monstersPassTheBurstDoor", MonsterPasses(1) && MonsterPasses(2), Door166());
		// the leaf taken down again: nothing is mended
		if (At()) UseLeaf(mo, door[10]);
		if (Seg(40) && tt == 39) { Check("leafTakenBack", h.carried == door[10] && !door[10].frame && !F(ROW_E + 2).door, SaidNow()); Check("burstStaysWithTheLeafBack", lv.doomOut && FireBurst(1) && FireBurst(2), Door166()); StillChecks("doomStaysWithTheLeafBack", false); Info(String.Format("the burst's window for a save and a load: tic %d", tic)); }
		if (Seg(300) && tt == 299) { Check("burstHoldsLater", lv.doomOut && FireBurst(1) && FireBurst(2) && MonsterPasses(1) && MonsterPasses(2), Door166()); StillChecks("doomStaysLater", false); }
	}

	// === MODE=3: the rules =========================================================================================
	// two of the model's layouts at the way out (puzzle27.py: each needs both cards, fetched before), taken AFTER on
	// foot with the cards given: XA by doorway xa (1: door 3's old self, no lock; 3: door 3 home, id's door and lock)
	void OutWithTheCards(Actor mo, string w, int xa)
	{
		if (At()) { mo.GiveInventory("YellowCard", 1); mo.GiveInventory("BlueCard", 1); UseAt(mo, AF + xa, 32); }
		if (Seg(40) && tt == 39) Check("layout" .. w .. "XAByD" .. xa, Opening(DoorSec(AF + xa)) >= 56 && (xa == 3 ? !L(AF + xa).getPortalDestination() : LinkedTo(AF + xa, AX + 3)), Line_(AF + xa));
		Walk(mo, "layout" .. w .. "IntoXA", AF + xa, AX + 3, 30);
		Go("layout" .. w .. "XATo148", "-1420,-1000;-1450,-864", 1, 120, -1450, -864);
		if (At()) { PoseT(mo, 1, -1450, -864, 180); PressUse(mo); }
		if (Seg(60) && tt == 59) Check("layout" .. w .. "Door148", OpenAt(A(-1504, -864)) >= 56, String.Format("open %.0f", OpenAt(A(-1504, -864))));
		Go("layout" .. w .. "XBTo152", "-1560,-864;" .. XBTo152(), 1, 300, -1632, -776);
		if (At()) { PoseT(mo, 1, -1632, -776, 90); PressUse(mo); }
		Go("layout" .. w .. "IntoTheNightRoom", PassageToNightRoom(), 1, 260, -2096, -500);
		if (At()) Check("layout" .. w .. "OutWithTheCards", InNightRoom(mo, 1) && h.wayOutBuilt && AllExit(AjarHinge.AFTER), Where(mo) .. "; " .. Mouths());
	}
	void Rules(Actor mo)
	{
		// hung, taken, swapped on the eve only; nothing AFTER comes off its hinges (doorway 1's old self, the night
		// room's far side)
		if (At()) { Carry(flip); UseAt(mo, AF + 1, 32); }
		if (At()) Check("afterNothingComesOff", h.carried == flip && F(AF + 1).door && F(AF + 1).door.oldOf == door[4] && Said("Ten years on its hinges"), SaidNow());
		if (At()) { h.said = ""; hg.afterSaidAt = 0; UseAt(mo, AX + 4, 32); }
		if (At()) Check("afterNothingComesOffNightRoom", h.carried == flip && Said("Ten years on its hinges"), SaidNow());
		// the Flip's sides AFTER while it hangs nowhere: walls, no USE opens them
		if (At()) { h.said = ""; hg.afterSaidAt = 0; UseAt(mo, AX + 1, 32); }
		if (Seg(30) && tt == 29) Check("afterStoreSideNoUse", Walled(AX + 1, "AJFO3") && L(AX + 1).special == 0 && !L(AX + 1).getPortalDestination() && h.carried == flip, Line_(AX + 1));
		if (At())
		{
			Pose(mo, ten.pos.x, ten.pos.y + 40, 270);
			// the ten-year door is the clock department's make eighty years on: its second look (user_aged, both leaves;
			// MAP24's is new: map24.zs tenYearNewNotAged. 2026-12-20)
			AjarDoor tw = ten.Twin();
			Check("tenAgedLeaning", ten.Aged() && tw && tw.Aged() && !ten.frame && !ten.bInvisible && ten.sprite == Actor.GetSpriteIndex('AJEY') && ten.BackTex() == "AJDE11",
				String.Format("aged %d, twin aged %d, leaf %s; ", ten.Aged(), tw && tw.Aged(), ten.BackTex()) .. DoorS(ten));
		}
		// a wide door in hand (the Flip): the ten-year frame stops it, at both times; empty hands pass
		if (At())
		{
			AjarDoor keep = h.carried; h.carried = null; ten.Used(mo);
			Check("tenAgedInHand", h.carried == ten && ten.TenYearHand() == "AJEYA0", ten.TenYearHand());
			h.UseFrame(F(TEN_A), mo); h.carried = keep; Info("ten-year door: " .. DoorS(ten));
			AjarDoor tw = ten.Twin();
			Check("tenAgedHungAfterAndEve", ten.frame == F(TEN_A) && tw && tw.frame == F(TEN_E) && ten.sprite == Actor.GetSpriteIndex('AJEY') && tw.sprite == Actor.GetSpriteIndex('AJEY')
				&& !ten.bInvisible && !tw.bInvisible, DoorS(ten) .. "; twin " .. (tw ? DoorS(tw) : "none"));
		}
		Stopped(mo, "wideStoppedAtTenAfter", TEN_A);
		if (At()) Check("wideStillAfter", TimeOf(mo) == AjarHinge.AFTER && hg.narrowSays >= 1 && Said("The FLIP door is too wide for this frame."), Where(mo) .. "; " .. SaidNow());
		if (At()) { h.UseFrame(F(DK_E), mo); Check("flipHungInDKByScript", flip.frame == F(DK_E) && !h.carried, SaidNow() .. "; " .. FlipS()); }
		Walk(mo, "emptyHandsPassTen", TEN_A, TEN_E, 30);
		if (At()) Carry(flip);
		Stopped(mo, "wideStoppedAtTenEve", TEN_E);
		// taken down, nothing changes; the ten-year door does not hang in a hinge doorway (no twin there for it: NO_TENYEAR)
		if (At()) { Check("flipTakenDownByScriptNothingChanges", AjarHinge.FlipSide(flip) == 1 && hg.Next() == 2 && hg.flipHangs == 2 && Walled(EX + 1, "AJFS3") && Walled(AX + 1, "AJFO3"), FlipS()); h.carried = null; flip.Show(); AjarDoor t = ten; Carry(t); UseAt(mo, EF + 3, 32); }
		if (At()) Check("tenRefusesHingeDoorway", h.carried == ten && !F(EF + 3).door, SaidNow());
		if (At()) { h.UseFrame(F(TEN_E), mo); h.carried = null; }
		// an empty doorway: a wall on the eve, sealed AFTER (doorway 3)
		if (At()) Check("emptyDoorwayWallEve", Walled(EF + 3) && Walled(EX + 3), Line_(EF + 3) .. "; " .. Line_(EX + 3));
		Stopped(mo, "emptyDoorwayStopsEve", EF + 3);
		if (At()) Check("emptyDoorwaySealedAfter", Walled(AF + 3, "AJHSEAL") && Walled(AX + 3, "AJHSEAL"), Line_(AF + 3));
		// the lock stays with the doorway: the exit's door (3) in doorway 1 (taking the night room's door): AFTER onto
		// XA, no card asked
		if (At()) { mo.TakeInventory("YellowCard", 99); mo.TakeInventory("BlueCard", 99); HangIn(door[3], EF + 1, mo); h.carried = null; }
		if (Seg(2) && tt == 1) { Check("exitDoorInD1", hg.afterState[1] == AjarHinge.S_MOVED && hg.afterOwner[1] == 3, Line_(AF + 1)); UseAt(mo, AF + 1, 32); }
		if (Seg(40) && tt == 39) Check("exitDoorInD1AsksNoCard", Opening(DoorSec(AF + 1)) >= 56 && LinkedTo(AF + 1, AX + 3), String.Format("open %.0f; ", Opening(DoorSec(AF + 1))) .. Line_(AF + 1));
		// ... and the Flip in doorway 1 (hung again: onto its next side), id's door AFTER with its face, no card asked
		if (Seg(220) && tt == 219) { HangIn(flip, EF + 1, mo); h.carried = null; }
		if (Seg(2) && tt == 1)
		{
			int k = AjarHinge.FlipSide(flip);
			Check("flipInD1", hg.afterState[1] == AjarHinge.S_MOVED && hg.afterOwner[1] == AjarHinge.FLIP && k == 2 && TopOf(AF + 1) == "AJFQ4" && LinkedTo(EF + 1, EX + 2), FlipS() .. "; " .. Line_(AF + 1));
			UseAt(mo, AF + 1, 32);
		}
		if (Seg(40) && tt == 39) Check("flipInD1AsksNoCard", Opening(DoorSec(AF + 1)) >= 56 && LinkedTo(AF + 1, AX + 2) && LinkedTo(AX + 2, AF + 1), String.Format("open %.0f; ", Opening(DoorSec(AF + 1))) .. Line_(AF + 1) .. "; " .. Line_(AX + 2));
		Walk(mo, "afterFlipInD1IntoTheHall", AF + 1, AX + 2, 30);
		// any door in doorway 3 asks the yellow card, from both faces: the Flip there (hung again: onto GREEN, the store)
		if (Seg(220) && tt == 219) { HangIn(flip, EF + 3, mo); h.carried = null; }
		if (Seg(2) && tt == 1)
		{
			Info(String.Format("doorway 3's lock AFTER: %d", L(AF + 3).args[3]));
			Check("afterD3FlipKeepsTheLock", hg.afterState[3] == AjarHinge.S_MOVED && hg.afterOwner[3] == AjarHinge.FLIP && AjarHinge.FlipSide(flip) == 1 && L(AF + 3).special == 13 && L(AX + 1).special == 13
				&& L(AX + 1).args[3] == L(AF + 3).args[3] && L(AF + 3).args[3] > 0 && Walled(AX + 2, "AJFO4"), Line_(AF + 3) .. "; " .. Line_(AX + 1) .. "; " .. FlipS());
			UseAt(mo, AF + 3, 32);
		}
		if (Seg(40) && tt == 39) Check("afterD3NoCardRefused", Opening(DoorSec(AF + 3)) < 1, String.Format("open %.0f", Opening(DoorSec(AF + 3))));
		// (the store's side: the Flip shut as that side's Doom door, its sector free while doorway 1 is not live, hinge.zs
		// Slave; until 2026-12-08 a still mid texture, Walled)
		if (At()) UseAt(mo, AX + 1, 32);
		if (Seg(40) && tt == 39) Check("afterD3NoCardRefusedFromTheStore", Opening(DoorSec(AF + 3)) < 1 && ShutDoorFace(AX + 1, "AJFQ3"), String.Format("open %.0f; ", Opening(DoorSec(AF + 3))) .. Line_(AX + 1));
		if (At()) { mo.GiveInventory("YellowCard", 1); UseAt(mo, AF + 3, 32); }
		if (Seg(40) && tt == 39) Check("afterD3OpensWithTheCard", Opening(DoorSec(AF + 3)) >= 56 && LinkedTo(AF + 3, AX + 1), String.Format("open %.0f", Opening(DoorSec(AF + 3))));
		Walk(mo, "afterD3ToTheStore", AF + 3, AX + 1, 30);
		if (Seg(260) && tt == 259) UseAt(mo, AX + 1, 32);
		if (Seg(40) && tt == 39) Check("afterD3OpensFromTheStoreWithTheCard", Opening(DoorSec(AF + 3)) >= 56 && LinkedTo(AX + 1, AF + 3), String.Format("open %.0f", Opening(DoorSec(AF + 3))));
		// door 3 home in doorway 3: id's own door, id's lock
		if (Seg(260) && tt == 259) { mo.TakeInventory("YellowCard", 99); HangIn(door[3], EF + 3, mo); h.carried = null; }
		if (Seg(2) && tt == 1) { Check("door3HomeKeepsTheLock", hg.afterState[3] == AjarHinge.S_DOOM_OWN && L(AF + 3).special == 13 && L(AF + 3).args[3] > 0, Line_(AF + 3)); Info(String.Format("doorway 3 AFTER before the USE: open %.0f; cards %d %d", Opening(DoorSec(AF + 3)), mo.CountInv("YellowCard"), mo.CountInv("YellowSkull"))); UseAt(mo, AF + 3, 32); }
		if (Seg(40) && tt == 39) Check("door3HomeNoCardRefused", Opening(DoorSec(AF + 3)) < 1, String.Format("open %.0f", Opening(DoorSec(AF + 3))));
		if (At()) { mo.GiveInventory("YellowCard", 1); UseAt(mo, AF + 3, 32); }
		if (Seg(40) && tt == 39) Check("door3HomeOpensWithTheCard", Opening(DoorSec(AF + 3)) >= 56 && !L(AF + 3).getPortalDestination(), String.Format("open %.0f", Opening(DoorSec(AF + 3))));
		// the night room's door in the bare doorway on the eve: the room opens onto itself and nothing ends; AFTER its
		// old self in the brass frame: the way out
		if (Seg(220) && tt == 219) { mo.TakeInventory("YellowCard", 99); HangIn(door[4], BR_E, mo); h.carried = null; }
		if (Seg(2) && tt == 1)
		{
			AjarDoor o = F(BR_A).door;
			Check("nightInBareDoorwayEve", door[4].frame == F(BR_E) && LinkedTo(BR_E, EX + 4) && LinkedTo(EX + 4, BR_E) && NoneExit(AjarHinge.EVE), Line_(BR_E) .. "; " .. Mouths());
			Check("nightOldSelfInBrassAfterWayOut", o && o.IsOld() && o.oldOf == door[4] && h.wayOutBuilt && AllExit(AjarHinge.AFTER), DoorS(o) .. "; " .. Mouths());
		}
		Walk(mo, "eveBareDoorwayOntoItself", BR_E, EX + 4, 30);
		if (At()) Check("eveEndsNothing", TimeOf(mo) == AjarHinge.EVE, Where(mo));
		Walk(mo, "eveOntoItselfBack", EX + 4, BR_E, 30);
		// taken down again: no way out; another door in the brass frame (the Flip, hung again: onto PINK): onto its side
		// at both times
		if (At()) { Carry(door[4]); h.carried = null; HangIn(flip, BR_E, mo); h.carried = null; }
		if (Seg(2) && tt == 1) Check("flipInBrassFrame", flip.frame == F(BR_E) && AjarHinge.FlipSide(flip) == 2 && LinkedTo(BR_E, EX + 2) && LinkedTo(BR_A, AX + 2) && !h.wayOutBuilt && NoneExit(AjarHinge.AFTER),
			Line_(BR_E) .. "; " .. Line_(BR_A) .. "; " .. Mouths() .. "; " .. FlipS());
		Walk(mo, "eveBrassToTheHall", BR_E, EX + 2, 30);
		if (At()) PoseAt(mo, BR_A, 48);
		Walk(mo, "afterBrassToTheHall", BR_A, AX + 2, 30);
		if (At()) Check("noEndThroughAnotherDoor", TimeOf(mo) == AjarHinge.AFTER, Where(mo));
		// two of the model's layouts at the way out (by script), each taken AFTER on foot with the cards: A (MODE 1's
		// but the Flip onto GREEN: door 3 in doorway 1, The Chasm's in doorway 3, the Flip in the far doorway onto the
		// store, the night room's in the bare doorway), B (The Chasm's in doorway 1, door 3 home in doorway 3, the Flip in
		// the far doorway onto the hall)
		if (Seg(200) && tt == 199)
		{
			mo.TakeInventory("YellowCard", 99); mo.TakeInventory("BlueCard", 99);
			HangIn(door[CH], EF + 3, mo); h.carried = null;        // (door 3 out of doorway 3)
			HangIn(flip, DK_E, mo); h.carried = null;              // (hung again: onto GREEN)
			HangIn(door[4], BR_E, mo); h.carried = null;
			HangIn(door[3], EF + 1, mo); h.carried = null;
		}
		if (Seg(2) && tt == 1) Check("layoutA", door[3].frame == F(EF + 1) && door[CH].frame == F(EF + 3) && flip.frame == F(DK_E) && AjarHinge.FlipSide(flip) == 1 && door[4].frame == F(BR_E) && h.wayOutBuilt, Mouths() .. "; " .. FlipS());
		if (At()) PoseT(mo, 1, -1312, 2080, 0);
		OutWithTheCards(mo, "A", 1);
		if (Seg(260) && tt == 259)
		{
			mo.TakeInventory("YellowCard", 99); mo.TakeInventory("BlueCard", 99);
			KillEveCompany();                                      // (one of them may stand in the doorway: refused)
			HangIn(door[CH], EF + 1, mo); h.carried = null;        // (door 3 out of doorway 1)
			HangIn(door[3], EF + 3, mo); h.carried = null;
			HangIn(flip, DK_E, mo); h.carried = null;              // (hung again: onto PINK)
		}
		if (Seg(2) && tt == 1) Check("layoutB", door[CH].frame == F(EF + 1) && door[3].frame == F(EF + 3) && flip.frame == F(DK_E) && AjarHinge.FlipSide(flip) == 2 && door[4].frame == F(BR_E) && h.wayOutBuilt, Mouths() .. "; " .. FlipS());
		if (At()) PoseT(mo, 1, -1312, 2080, 0);
		OutWithTheCards(mo, "B", 3);
	}

	// === MODE=4: the eve's house ===================================================================================
	void Arch(string name, double x1, double y1, double x2, double y2)
	{
		if (At()) PoseT(players[consoleplayer].mo, 2, x1, y1, VectorAngle(x2 - x1, y2 - y1));
		Go(name .. "There", String.Format("%.0f,%.0f", x2, y2), 2, 70, x2, y2, 24);
		Go(name .. "Back", String.Format("%.0f,%.0f", x1, y1), 2, 70, x1, y1, 24);
	}
	// the eve's parts (as map_vacant.parts): from a seed on foot, over two-sided lines neither blocking nor portals, an
	// opening of 56 or more, a step up of 24 or less (any drop), a lift's floor meeting any floor; at the seed's time
	Array<Sector> reached, lifts;
	void Flood(Vector2 seed)
	{
		reached.Clear();
		int t = when.TimeOf(seed);
		reached.Push(level.PointInSector(seed));
		for (int i = 0; i < reached.Size(); i++)
		{
			Sector s = reached[i];
			for (int k = 0; k < s.lines.Size(); k++)
			{
				Line l = s.lines[k];
				if (!l.backsector || l.frontsector == l.backsector) continue;
				if (l.flags & (Line.ML_BLOCKING | Line.ML_BLOCKEVERYTHING | Line.ML_BLOCK_PLAYERS)) continue;
				if (l.getPortalDestination()) continue;
				Sector o = l.frontsector == s ? l.backsector : l.frontsector;
				if (reached.Find(o) < reached.Size() || when.TimeOf(o.centerspot) != t) continue;
				if (min(CZ(s), CZ(o)) - max(FZ(s), FZ(o)) < 56 && l.special != 12) continue;     // (12: the fire door 166, which he opens)
				if (FZ(o) - FZ(s) > 24 && lifts.Find(o) >= lifts.Size() && lifts.Find(s) >= lifts.Size()) continue;
				reached.Push(o);
			}
		}
	}
	bool InFlood(Vector2 p) { return reached.Find(level.PointInSector(p)) < reached.Size(); }
	double zLift;
	// a lift (or the block 25) at point `lift`, set off from p facing ang: by USE, or walked over (walk)
	void Lift(Actor mo, string name, Vector2 lift, Vector2 p, double ang, bool walk = false)
	{
		if (At()) { zLift = FloorOf(lift); PoseV(mo, p, ang); if (walk) Keys(WALKKEY); else PressUse(mo); }
		if (Seg(50))
		{
			if (tt == 15 && walk) Keys();
			if (tt == 49) Check(name, FloorOf(lift) < zLift - 8, String.Format("from %.0f to %.0f; ", zLift, FloorOf(lift)) .. Where(mo));
		}
		Seg(160);                                       // (back up before the next)
	}
	// on the eve id's lifts and the block 25 are inert (map_vacant.LIFTS, BLOCK25, 2026-12-08): the line at `mid` (its
	// middle) has no special, and USE at it (or walking over it) moves no floor at the lift's point `lift` in 70 tics;
	// with `at` the floor is that height then (the block 25: as the map starts it)
	void LiftStill(Actor mo, string name, Vector2 lift, Vector2 p, double ang, Vector2 mid, bool walk = false, double at = -32768)
	{
		if (At()) { zLift = FloorOf(lift); PoseV(mo, p, ang); if (walk) Keys(WALKKEY); else PressUse(mo); }
		if (Seg(70))
		{
			if (tt == 15 && walk) Keys();
			if (tt == 69)
			{
				Line l = LineNear(mid);
				Check(name, l && l.special == 0 && abs(FloorOf(lift) - zLift) < 0.01 && (at == -32768 || abs(FloorOf(lift) - at) < 0.01),
					String.Format("line %d special %d; floor from %.0f to %.0f; ", l ? l.Index() : -1, l ? l.special : -1, zLift, FloorOf(lift)) .. Where(mo));
			}
		}
	}
	// the eve's look pass (stage 3, tools/look27.py): no sky over the eve's house (id's MAP10 box: The Chasm, the night
	// room and the found room are outside it); the round hall's roof-light the brightest (47, 95: 255); no liquid floor
	// but the nukage cave's (127, 139, 140), which is water and harmless
	bool InHouse(Sector s) { Vector2 c = s.centerspot - E(0, 0); return when.TimeOf(s.centerspot) == AjarHinge.EVE && c.x > -1952 && c.x < 2240 && c.y > -1920 && c.y < 2304; }
	void EveLook()
	{
		int skies = 0, liquids = 0, waters = 0, eveSkies = 0;
		string s1 = "", s2 = "", s3 = "";
		static const string liq[] = { "NUKAGE", "FWATER", "BLOOD", "SLIME0", "LAVA" };
		for (int i = 0; i < level.sectors.Size(); i++)
		{
			Sector s = level.sectors[i];
			if (when.TimeOf(s.centerspot) != AjarHinge.EVE) continue;
			bool sky = s.GetTexture(Sector.ceiling) == skyflatnum;
			if (sky) { eveSkies++; s3 = s3 .. String.Format("%d (%.0f,%.0f) ", i, s.centerspot.x, s.centerspot.y); }
			if (!InHouse(s)) continue;
			if (sky) { skies++; s1 = s1 .. String.Format("%d (%.0f,%.0f) ", i, s.centerspot.x, s.centerspot.y); }
			string f = TexMan.GetName(s.GetTexture(Sector.floor));
			for (int k = 0; k < 5; k++)
			{
				if (f.IndexOf(liq[k]) != 0) continue;
				Vector2 c = s.centerspot - E(0, 0);
				bool cave = c.x > -1856 && c.x < -808 && c.y > 1344 && c.y < 2176;
				if (f ~== "FWATER1" && cave && s.damageamount == 0) waters++;
				else { liquids++; s2 = s2 .. String.Format("%d %s (%.0f,%.0f) damage %d; ", i, f, c.x, c.y, s.damageamount); }
			}
		}
		Info("the eve's sectors under the sky (all, The Chasm's too): " .. (s3 == "" ? "none" : s3));
		Check("eveHouseRoofed", skies == 0, String.Format("%d of the eve's house's sectors under the sky: %s", skies, s1));
		Sector rl = level.PointInSector(E(-608, 1024)), rm = level.PointInSector(E(-608, 1300)), rh = level.PointInSector(E(-608, 400));
		string rlt = TexMan.GetName(rl.GetTexture(Sector.ceiling));      // (AJEVKR: the eve's own things' G4, tools/eve27.py)
		Check("eveRoofLightBrightest", rl.lightlevel == 255 && rm.lightlevel == 255 && rh.lightlevel < 255 && (rlt ~== "AJIKR3" || rlt ~== "AJEVKR"),
			String.Format("under the roof-light %d (%s), round it %d, the hall %d", rl.lightlevel, TexMan.GetName(rl.GetTexture(Sector.ceiling)), rm.lightlevel, rh.lightlevel));
		Check("eveNoLiquidButWater", liquids == 0 && waters == 3, String.Format("liquid floors %d %s; the nukage cave's water, harmless: %d sectors", liquids, s2, waters));
	}
	void EveHouse(Actor mo)
	{
		// the teleporters' middles (id's 903, 904, 905, 907, 1011); the parts' seeds (W the start, ST, HL, XA)
		static const double tl[] = { -1376, -992, -1664, -1120, -1492, -1532, -1460, -1564, 1928, 1600 };
		static const double seed[] = { -1312, 2080, 1200, 1600, 1200, -300, -1300, -864 };
		static const string part[] = { "W", "ST", "HL", "XA+XB+NR" };
		if (At())
		{
			// (the eve's house; its Chasm is Doom's at both times, and counts once, AFTER: map27.zs)
			Check("eveNothingCountedButTheCompany", monstersEve == 6 && itemsEve == 0 && secretsEve == 0 && level.total_secrets == secretsAfter + secretsHeld,
				String.Format("in the eve's house monsters %d items %d secrets %d (its Chasm: %d tenants, %d items, counted AFTER); level totals: monsters %d items %d secrets %d (AFTER's secrets %d and %d held back)", monstersEve, itemsEve, secretsEve, monChasm[1], itemChasm[1], level.total_monsters, level.total_items, level.total_secrets, secretsAfter, secretsHeld));
			Check("eveNothingHurts", hurtsEve == 0 && hurtsAfter > 0, String.Format("hurting sectors in the eve's house %d (its Chasm's %d), AFTER %d", hurtsEve, hurtsEveChasm, hurtsAfter));
			// the teleporters: id's monsters' four and the player's 1011, no special on the eve, id's AFTER
			bool ok = true;
			string s = "";
			for (int i = 0; i < 10; i += 2)
			{
				Line le = LineNear(E(tl[i], tl[i + 1])), la = LineNear(A(tl[i], tl[i + 1]));
				if (!le || !la || le.special != 0 || la.special != 0) ok = false;      // (AFTER id's come back with the break: below)
				s = s .. String.Format("(%.0f,%.0f): eve %d, AFTER %d; ", tl[i], tl[i + 1], le ? le.special : -1, la ? la.special : -1);
			}
			Check("teleportersInertInTheStillHouse", ok, s);
			// the four parts, with the hinge doorways as they stand (3 empty, 1 the night room's door: a portal; the Flip's
			// two sides walls)
			// (on the eve no lift: id's 177, 59, 176 and the block 25 are inert, map_vacant.EVE_LIFT_SECTORS is empty)
			string sizes = "";
			for (int p = 0; p < 4; p++)
			{
				Flood(E(seed[2 * p], seed[2 * p + 1]));
				sizes = sizes .. String.Format("%s %d sectors; ", part[p], reached.Size());
				bool alone = true;
				for (int q = 0; q < 4; q++) if (q != p && InFlood(E(seed[2 * q], seed[2 * q + 1]))) alone = false;
				bool holds = p == 0 ? InFlood(E(-656, -1592)) && InFlood(E(-1492, -1528)) && InFlood(E(-608, 400)) && InFlood(E(544, 832)) && InFlood(E(736, -1280)) && InFlood(E(232, -640))
					: p == 1 ? InFlood(E(1616, 1344))
					: p == 2 ? InFlood(E(1440, 352)) && InFlood(E(1600, 376))
					: InFlood(E(-1568, -864)) && InFlood(E(-1632, -700)) && InFlood(E(-2128, -488));
				Check("evePart" .. part[p], alone && holds, String.Format("%s: %d sectors, %s, %s", part[p], reached.Size(), alone ? "no other part's seed" : "reaches another part", holds ? "its places in it" : "a place of its missing"));
			}
			Info("the eve's parts: " .. sizes);
			EveLook();
		}
		// the nukage (98) stood in, not in god mode: harmless on the eve, AFTER as id made it
		if (At()) { PoseT(mo, 2, -181, 666, 0); mo.player.cheats &= ~CF_GODMODE; mo.A_SetHealth(100); }
		if (Seg(100) && tt == 99) Check("eveNukageHarmless", mo.health == 100 && TimeOf(mo) == AjarHinge.EVE, String.Format("health %d; ", mo.health) .. Where(mo));
		// (AFTER id's house is id's only once Doom is out: a leaf hung in the row on the eve lets it out)
		if (At()) { PoseT(mo, 2, 1500, 128, 0); HangIn(door[10], ROW_E + 2, mo); h.carried = null; }
		if (Seg(40) && tt == 39)
		{
			bool ok = true;
			for (int i = 0; i < 10; i += 2) { Line le = LineNear(E(tl[i], tl[i + 1])), la = LineNear(A(tl[i], tl[i + 1])); if (!le || !la || le.special != 0 || la.special == 0) ok = false; }
			Check("teleportersBackAfterTheBreakOnlyAfter", ok, "");
			KillEveCompany();
		}
		if (At()) { PoseT(mo, 1, -181, 666, 0); mo.A_SetHealth(100); }
		if (Seg(100) && tt == 99) { Check("afterNukageHurts", mo.health < 100 && mo.health > 0, String.Format("health %d; ", mo.health) .. Where(mo)); mo.A_SetHealth(100); mo.player.cheats |= CF_GODMODE; }
		// every arch and open closet, both ways (from 48 out of one face to 48 out of the other; tools: the sector's two
		// longest faces); 28, 27 and 30 as one way (the store's secret closet, across id's teleporter 1011: inert)
		Arch("closet6", 1472, 2128, 1472, 2232);
		Arch("closet15", 1072, 1792, 968, 1792);
		Arch("closet27Across1011", 2000, 1600, 1872, 1600);
		Arch("door29", 1872, 1344, 1976, 1344);
		Arch("closet37", 1296, 1344, 1400, 1344);
		Arch("closet52", 1072, 1152, 968, 1152);
		Arch("door69", 344, -640, 232, -640);
		Arch("closet72", 1488, -1024, 1592, -1024);
		Arch("closet87", 1600, 272, 1600, 376);
		Arch("closet89", 1216, 272, 1216, 376);
		Arch("closet94", 1440, 432, 1440, 328);
		Arch("door108", -608, -136, -608, -240);
		Arch("pod111", -608, 368, -608, 290);       // (into the mouth: the finds stand behind it)
		Arch("pod112", -228, 765, -181, 666);
		Arch("pod114", -608, 528, -608, 604);
		Arch("pod116", -971, 517, -1031, 609);
		Arch("door138", -1184, 2096, -1184, 1992);
		Arch("door140", -1504, 1960, -1504, 2072);
		Arch("door148", -1560, -864, -1448, -864);
		Arch("door152", -1632, -792, -1632, -688);
		// (door 166 is no arch any more: the fire door, opened by USE at both times: MODE 1 and 2)
		Arch("door174", -672, -1552, -672, -1440);
		// id's lifts, at both their ends' switches, the walked one walked over: on the eve inert (2026-12-08: an invisible
		// switch in the wallpaper, and they led only to id's secret closets), AFTER as id made them; the block 25 in the
		// canteen the same (2026-12-08, Vadim: "This still working in institute"): on the eve USE at each of its four
		// faces moves nothing, its floor stays 240; AFTER its south face lowers it as id made it
		LiftStill(mo, "eveLift59By946Inert", E(28, -800), E(28, -720), 270, E(28, -768));
		LiftStill(mo, "eveLift177By855Inert", E(-160, -1504), E(-288, -1504), 0, E(-256, -1504));
		LiftStill(mo, "eveLift177By590Inert", E(-160, -1504), E(-96, -1630), 270, E(-96, -1664));
		LiftStill(mo, "eveLift176By592WalkedInert", E(-352, -1504), E(-32, -1440), 90, E(-32, -1408), true);
		Lift(mo, "afterLift59By946", A(28, -800), A(28, -720), 270);
		Lift(mo, "afterLift177By855", A(-160, -1504), A(-288, -1504), 0);
		Lift(mo, "afterLift177By590", A(-160, -1504), A(-96, -1630), 270);
		Lift(mo, "afterLift176By592Walked", A(-352, -1504), A(-32, -1440), 90, true);
		LiftStill(mo, "eveBlock25SouthInert", E(0, 1888), E(0, 1760), 90, E(0, 1792), false, 240);
		LiftStill(mo, "eveBlock25NorthInert", E(0, 1888), E(0, 2016), 270, E(0, 1984), false, 240);
		LiftStill(mo, "eveBlock25WestInert", E(0, 1888), E(-128, 1888), 0, E(-96, 1888), false, 240);
		LiftStill(mo, "eveBlock25EastInert", E(0, 1888), E(128, 1888), 180, E(96, 1888), false, 240);
		Lift(mo, "afterBlock25By822", A(0, 1888), A(0, 1760), 90);
	}

	// === MODE=5: company ===========================================================================================
	const MON_KINDS = 16;
	string MonName(int k)
	{
		static const string n[] = { "Zombieman", "ShotgunGuy", "ChaingunGuy", "DoomImp", "Demon", "Spectre", "LostSoul", "Revenant", "Fatso", "Arachnotron", "HellKnight", "BaronOfHell", "Archvile", "PainElemental", "Cacodemon", "Cyberdemon" };
		return n[k];
	}
	int Want(int k, int sk)
	{
		// id's Refueling Base (less the trimmed rooms) and The Chasm (MAP24's) by class (tools/map_vacant.py counts,
		// from the IWAD's flags): skills 1-2, 3, 4-5; The Chasm's: lost souls 3, 3, 7, cacodemons 1, 1, 3 (skills 1 and 2
		// have skill 3's tenants since 2026-12-06: map_vacant.tenants)
		static const int easy[] = { 58, 5, 0, 18, 12, 0, 8, 2, 0, 1, 0, 1, 0, 1, 1, 0 };
		static const int mid[] = { 63, 23, 4, 34, 17, 2, 7, 3, 0, 3, 0, 0, 0, 2, 1, 1 };
		static const int hard[] = { 71, 31, 4, 95, 31, 10, 25, 4, 0, 7, 0, 0, 0, 7, 3, 1 };
		return sk <= 1 ? easy[k] : sk == 2 ? mid[k] : hard[k];
	}
	int openedAt27;
	void Company27(Actor mo)
	{
		if (At())
		{
			int sk = G_SkillPropertyInt(SKILLP_ACSReturn);
			bool ok = true;
			string s = "";
			int total = 0;
			for (int k = 0; k < MON_KINDS; k++)
			{
				int i = monClass.Find(MonName(k));     // (monClass: a dynamic array)
				int got = i < monClass.Size() ? monCount[i] : 0;
				total += got;
				if (got != Want(k, sk)) ok = false;
				s = s .. String.Format("%s %d/%d ", MonName(k), got, Want(k, sk));
			}
			for (int i = 0; i < monClass.Size(); i++)
			{
				bool known = false;
				for (int k = 0; k < MON_KINDS; k++) if (MonName(k) == monClass[i]) known = true;
				if (!known) { ok = false; s = s .. "other " .. monClass[i] .. String.Format(" %d ", monCount[i]); }
			}
			Check("monstersAsIdsForTheSkill", ok, String.Format("skill %d, %d monsters AFTER: ", sk, total) .. s);
			int wantItems = (sk <= 1 ? 165 : 171) + CHASM_ITEMS + 1;      // (The Chasm's at every skill; and the box of shells by the start's shotgun)
			Check("itemsAsIds", itemsAfter == wantItems && itemsEve == 0 && itemChasm[1] == CHASM_ITEMS, String.Format("AFTER %d (wanted %d, The Chasm's with them), the eve's house %d, its Chasm %d", itemsAfter, wantItems, itemsEve, itemChasm[1]));
			Check("onlyTheCompanyOnTheEve", monstersEve == 6, String.Format("in the eve's house %d", monstersEve));
			Check("chasmTenantsTheSameOnTheEve", monChasm[1] == monChasm[0] && lsChasm[1] == lsChasm[0] && cacoChasm[1] == cacoChasm[0] && lv.monA.Size() == monChasm[0],
				String.Format("The Chasm AFTER %d, on the eve %d, paired %d", monChasm[0], monChasm[1], lv.monA.Size()));
			// id's cyberdemon in the cave (MAP10's 179 / 183) on skills 3 to 5, not on 1 and 2
			int cy = 0;
			let ci = ThinkerIterator.Create("Cyberdemon");
			Actor cd;
			while (cd = Actor(ci.Next())) if (cd.health > 0 && TimeOf(cd) == AjarHinge.AFTER && (cd.CurSector.Index() == level.PointInSector(A(-1300, -1600)).Index() || cd.CurSector.Index() == level.PointInSector(A(-1600, -1400)).Index() || cd.CurSector.Index() == level.PointInSector(A(-1150, -1696)).Index())) cy++;
			Check("cyberdemonInTheCaveForTheSkill", cy == (sk >= 2 ? 1 : 0), String.Format("skill %d (Doom's %d): %d in the cave; ", sk, sk + 1, cy) .. cybers);
		}
		// a monster opens an old door and follows: the Flip hung in doorway 1 on the eve (by script; its first hang, onto
		// GREEN, the store), so doorway 1 AFTER is the Flip's old self, onto the store behind it. The player through it;
		// the door shuts; an imp in the yard opens it and comes through after him. (Not the night room's door's old
		// self, onto the night room: a monster chases by the map's coordinates, not through a portal, and the night room
		// lies south-west, away from doorway 1 in the yard's north side: the imp opens the door and walks off from it.)
		if (At()) { HangIn(flip, EF + 1, mo); h.carried = null; }
		if (At()) UseAt(mo, AF + 1, 32);
		if (Seg(30) && tt == 29) Into(mo, AF + 1, 48);
		if (Seg(30) && tt == 29) { Keys(); Check("playerThroughOldDoor", Past(AX + 1, mo.pos.xy) < 0 && Near(mo, AX + 1, 200), Where(mo)); PoseV(mo, Off(AX + 1, 200), InAngle(AX + 1) + 180); }
		if (Seg(260) && tt == 259) Check("oldDoorShutAgain", Opening(DoorSec(AF + 1)) < 56 && !L(AF + 1).getPortalDestination(), String.Format("open %.0f", Opening(DoorSec(AF + 1))));
		if (At()) { mo.player.cheats &= ~CF_NOTARGET; ActiveImp(Off(AF + 1, 160), InAngle(AF + 1) + 180, mo); openedAt27 = 0; }
		if (Seg(400))
		{
			if (imp && imp.health > 0) { imp.target = mo; if (!openedAt27 && Opening(DoorSec(AF + 1)) > 40) openedAt27 = tic; }
			if (tt == 399)
			{
				Check("monsterOpensOldDoor", openedAt27 > 0, String.Format("opened at %d", openedAt27));
				Check("monsterFollowsThrough", imp && Past(AX + 1, imp.pos.xy) < 0 && Near(imp, AX + 1, 400), Where(imp));     // (the store: it goes on after the player)
				mo.player.cheats |= CF_NOTARGET;
				if (imp) imp.Destroy();
			}
		}
		// id's teleporter 1011 AFTER: the store's secret closet (doors 28 and 30 by USE on 999 from 26), walked west
		// across 1011: onto the ledge 180 in the cave (in the still house id's teleporters are off: Doom let out first, by a
		// leaf in the row)
		if (At()) { PoseT(mo, 2, 1500, 128, 0); HangIn(door[10], ROW_E + 2, mo); h.carried = null; }
		if (At()) { PoseT(mo, 1, 2000, 1600, 180); PressUse(mo); }
		if (Seg(40) && tt == 39) { Info(String.Format("doors 28, 30 AFTER: open %.0f, %.0f", OpenAt(A(1948, 1600)), OpenAt(A(1924, 1600)))); Path("1872,1600", 1); }
		if (Seg(60) && mo.pos.x < 1000 + SHIFT) StopPath();     // (teleported: the walk ends there)
		if (tic == cur - 1) { StopPath(); Check("after1011ToTheLedge", TimeOf(mo) == AjarHinge.AFTER && mo.CurSector == level.PointInSector(A(-1920, -1696)), Where(mo)); }
		// off the ledge into the cave (its arm east, a drop to 179)
		if (At()) PoseT(mo, 1, -1900, -1696, 0);
		Go("afterOffTheLedge", "-1824,-1696;-1700,-1696", 1, 90, -1700, -1696);
		if (At()) Check("afterInTheCave", mo.CurSector == level.PointInSector(A(-1700, -1696)) && abs(mo.pos.z - 56) < 1, Where(mo));
		// out of the cave by door 174 from inside (line 750, id's plain door), no card (put down in the cave before it)
		if (At()) { PoseT(mo, 1, -672, -1540, 90); PressUse(mo); }
		if (Seg(50) && tt == 49) Check("afterDoor174FromInsideNoCard", OpenAt(A(-672, -1496)) >= 56 && !mo.CountInv("BlueCard"), String.Format("open %.0f", OpenAt(A(-672, -1496))));
		// (id's demon, held still, stands at (-688, -1440) before the door: the walk passes east of it)
		Go("afterOutOfTheCave", "-632,-1490;-632,-1440;-632,-1380", 1, 100, -632, -1380);
		if (At()) Check("afterOutInW", mo.CurSector == level.PointInSector(A(-632, -1380)), Where(mo));
	}

	// === MODE=10: The Chasm's own music at both hours (map27.zs; each check wants what ajar_chasm_music says) =======
	bool musicOn, movedOut, doneLoad;
	transient bool unloaded;             // set before the save; false again from a load on (not in the save)
	int stepFrom, loadTics, savedChanges, outTics;
	string MusicS() { return String.Format("music %s (changes %d, the last at %d); in The Chasm by the music %d; now %d", c.playing, c.musicChanges, c.musicAt, c.chasmWas, level.maptime); }
	// the music changed at the step (since stepFrom) to `want`, or (old) `old` playing
	bool MusicAtStep(string want, string old) { return musicOn ? c.playing == want && c.musicAt > stepFrom : c.playing == old; }
	void ChasmMusic27(Actor mo)
	{
		if (At())
		{
			musicOn = Map27.MusicOn();
			Info(String.Format("ajar_chasm_music %d; The Chasm's boxes AFTER (%.0f,%.0f)-(%.0f,%.0f), the eve (%.0f,%.0f)-(%.0f,%.0f), its music %s",
				musicOn, lv.boxX0[0], lv.boxY0[0], lv.boxX1[0], lv.boxY1[0], lv.boxX0[1], lv.boxY0[1], lv.boxX1[1], lv.boxY1[1], lv.chasmTrack));
			Check("musicChasmByPlace", lv.InChasm(K(-1170, -772, 1)) && lv.InChasm(K(-1170, -772, 2)) && lv.InChasm(K(-2944, 448, 2)) && lv.InChasm(Off(EX + CH, 24)) && lv.InChasm(Off(AX + CH, 24))
				&& lv.InChasm(Off(DK_E, 24)) && !lv.InChasm(A(-1312, 2080)) && !lv.InChasm(E(-1312, 2080)) && !lv.InChasm(E(-2096, -500)) && !lv.InChasm(A(-2096, -500))
				&& !lv.InChasm(Off(EF + 3, 24)) && !lv.InChasm(Off(EX + 1, 24)) && lv.chasmTrack == "D_THEDA3", "");
		}
		// the eve: the gate's left leaf taken in the study, hung in doorway 3 (onto its third of the gatehouse)
		if (At()) { PoseFront(mo, door[CH]); door[CH].Used(mo); }
		if (At()) UseAt(mo, EF + 3, 32);
		if (At())
		{
			Check("musicDoorInD3", door[CH].frame == F(EF + 3) && LinkedTo(EF + 3, EX + CH) && LinkedTo(EX + CH, EF + 3), SaidNow());
			Check("musicHouseEve", c.playing == "AJM_EMY3" && TimeOf(mo) == AjarHinge.EVE, MusicS());
			stepFrom = level.maptime;
		}
		// ... walked through: MAP24's music at the step; out, in and out again, each at the step
		Walk(mo, "musicEveWalkIn", EF + 3, EX + CH, 22);
		if (At()) { Check("musicChasmAtTheStepInEve", MusicAtStep("D_THEDA3", "AJM_EMY3") && InChasm(mo, 2), MusicS()); stepFrom = level.maptime; }
		Walk(mo, "musicEveWalkOut", EX + CH, EF + 3, 22);
		if (At()) { Check("musicHouseAtTheStepOutEve", MusicAtStep("AJM_EMY3", "AJM_EMY3"), MusicS()); stepFrom = level.maptime; }
		Walk(mo, "musicEveWalkInAgain", EF + 3, EX + CH, 22);
		if (At()) { Check("musicChasmAtTheStepInAgainEve", MusicAtStep("D_THEDA3", "AJM_EMY3"), MusicS()); stepFrom = level.maptime; }
		Walk(mo, "musicEveWalkOutAgain", EX + CH, EF + 3, 22);
		if (At()) Check("musicHouseAtTheStepOutAgainEve", MusicAtStep("AJM_EMY3", "AJM_EMY3"), MusicS());
		// AFTER: doorway 3's old self (id's door, the yellow card's lock) onto The Chasm
		if (At()) { mo.GiveInventory("YellowCard", 1); UseAt(mo, AF + 3, 32); }
		if (Seg(40) && tt == 39) { Check("musicHouseAfter", c.playing == "D_ROMER2" && Opening(DoorSec(AF + 3)) >= 56 && LinkedTo(AF + 3, AX + CH), MusicS()); stepFrom = level.maptime; }
		Walk(mo, "musicAfterWalkIn", AF + 3, AX + CH, 22);
		if (At()) { mo.TakeInventory("YellowCard", 99); Check("musicChasmAtTheStepInAfter", MusicAtStep("D_THEDA3", "D_ROMER2") && InChasm(mo, 1), MusicS()); }
		Seg(80);
		if (At()) stepFrom = level.maptime;
		Walk(mo, "musicAfterWalkOut", AX + CH, AF + 3, 22);
		if (At()) Check("musicHouseAtTheStepOutAfter", MusicAtStep("D_ROMER2", "D_ROMER2"), MusicS());
		// any way in: put into the cavern by script on the eve, at the ledges' mouth
		if (At()) PoseK(mo, 2, -1170, -772, 180);
		if (Seg(3) && tt == 2) Check("musicChasmPutInEve", c.playing == (musicOn ? "D_THEDA3" : "AJM_EMY3") && InChasm(mo, 2), MusicS());
		// saved there (the cfg saves on ajar_flipsave), put out (the eve's house: its music), loaded: MAP24's as saved,
		// the step not undone by the load (no change made at it)
		if (At())
		{
			savedChanges = c.musicChanges;
			Info("saving in The Chasm: " .. MusicS());
			CVar.FindCVar("ajar_flipsave").SetInt(1);
			unloaded = true;
		}
		if (Seg(5000))
		{
			// (the cvars are in the save: ajar_flipphase is 0 again at the load until the cfg sets 2; `unloaded` is
			// transient: false from the load on)
			int ph = CVar.FindCVar("ajar_flipphase").GetInt();
			if (ph == 1 && !movedOut)
			{
				movedOut = true;
				Info("saved; " .. MusicS());
				PoseT(mo, 2, -600, -300, 90);
				CVar.FindCVar("ajar_flipload").SetInt(1);
			}
			if (movedOut && unloaded && ++outTics == 5) Info("put out, before the load: " .. MusicS() .. "; " .. Where(mo));
			if (!unloaded && !doneLoad && InChasm(mo, 2))
			{
				if (loadTics++ == 0) Info("loaded: " .. MusicS() .. "; " .. Where(mo));
				if (ph == 2 && loadTics >= 40)
				{
					doneLoad = true;
					Check("musicAsSavedAtTheLoad", c.playing == (musicOn ? "D_THEDA3" : "AJM_EMY3") && c.musicChanges == savedChanges && c.chasmWas == musicOn,
						String.Format("%d tics since the load, changes %d as saved; ", loadTics, savedChanges) .. MusicS() .. "; " .. Where(mo));
					Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);
					CVar.FindCVar("ajar_done").SetInt(1);
				}
			}
		}
	}

	// === MODE=6: The Chasm ========================================================================================
	Array<Line> padL;
	Array<int> padT;
	int pitStart, pitArrived, pitHealth;
	bool InCorridor50(Actor a, int t) { Vector2 p = a.pos.xy - K(0, 0, t); return TimeOf(a) == (t == 1 ? AjarHinge.AFTER : AjarHinge.EVE) && p.x > -1184 && p.x < -1088 && p.y > -1696 && p.y < -584; }
	Sector Tagged27(int tag) { let it = level.CreateSectorTagIterator(tag); int i = it.Next(); if (i < 0) return null; return level.sectors[i]; }
	static double Off64(double u) { double r = u - 64 * floor(u / 64); return min(r, 64 - r); }     // how far u is off a 64 grid
	// a fall into a lava pit at time t from the ledge at (lx, ly) (MAP24's numbers), then on foot along `path` to the
	// pad: back in corridor 50 within n tics. Not in god mode, from 100: it hurts at both times (id's lava). The monsters
	// held still by the test do not stand in his way meanwhile: on Night shift id has a cacodemon in pit 25, on the path;
	// round it he was 192 tics in the lava instead of 111 or so, and dead (its hurt is half as much again there)
	Array<Actor> pitSoft;
	void PitFall(Actor mo, string name, int t, double lx, double ly, string path, int n)
	{
		if (At())
		{
			PoseK(mo, t, lx, ly, 0);
			mo.player.cheats &= ~CF_GODMODE;
			mo.A_SetHealth(100);
			Path(path, t, true);
			pitStart = tic; pitArrived = 0; pitHealth = 0;
			pitSoft.Clear();
			for (int i = 0; i < held.Size(); i++) if (held[i] && held[i].bSolid && InChasm(held[i], t)) { held[i].bSolid = false; pitSoft.Push(held[i]); }
		}
		if (Seg(n))
		{
			if (!pitArrived && InCorridor50(mo, t)) { pitArrived = tic; pitHealth = mo.health; StopPath(); }
			if (tt == n - 1)
			{
				StopPath();
				Check(name, pitArrived > 0 && pitHealth > 0 && pitHealth < 100,
					String.Format("%s: back in corridor 50 after %d tics with health %d (from 100); now %s", t == 1 ? "AFTER" : "the eve", pitArrived ? pitArrived - pitStart : -1, pitHealth, Where(mo)));
				mo.A_SetHealth(100);
				mo.player.cheats |= CF_GODMODE;
				for (int i = 0; i < pitSoft.Size(); i++) if (pitSoft[i]) pitSoft[i].bSolid = true;
			}
		}
	}
	double zPit, zRing, zPad, zEve54;
	void Chasm(Actor mo)
	{
		if (At())
		{
			Check("chasmEveDoor3OnPlatform31", !door[3].frame && TimeOf(door[3]) == AjarHinge.EVE && (door[3].pos.xy - K(-2948, 490, 2)).Length() < 1 && abs(Actor.DeltaAngle(door[3].angle, 315)) < 1, DoorS(door[3]));
			Check("leavesLeanInTheirPlaces", LeavesAtStart(), LeavesS());
			Check("chasmLeafHangsInS", door[CH].frame == F(Map27.S_E), DoorS(door[CH]));
			Check("chasmOpenByTheLeafInSOnly", LinkedTo(EX + CH, Map27.S_E) && LinkedTo(AX + CH, Map27.S_A) && Walled(DK_E) && Walled(DK_A, "AJHSEAL") && !F(DK_E).door,
				Line_(EX + CH) .. "; " .. Line_(AX + CH) .. "; " .. Line_(DK_E) .. "; " .. Line_(DK_A));
			Info(String.Format("The Chasm's far side %.0f wide, %.0f deep; the far doorway %.0f wide, %.0f deep, open %.0f", L(EX + CH).delta.Length(), Depth(EX + CH), L(DK_E).delta.Length(), Depth(DK_E), Opening(DoorSec(DK_E))));
			Check("chasmEveAsAfter", monChasm[1] == monChasm[0] && itemChasm[1] == itemChasm[0] && itemChasm[0] == CHASM_ITEMS && lv.monA.Size() == monChasm[0] && lv.itemA.Size() == CHASM_ITEMS && hurtsEveChasm > 0,
				String.Format("The Chasm on the eve: tenants %d, items %d, hurting sectors %d; AFTER %d, %d; paired %d, %d", monChasm[1], itemChasm[1], hurtsEveChasm, monChasm[0], itemChasm[0], lv.monA.Size(), lv.itemA.Size()));
			int ma = 0, ia = 0;
			let ti = ThinkerIterator.Create("Actor");
			Actor b;
			while (b = Actor(ti.Next())) if (InChasm(b, 1)) { if (b.bIsMonster) ma++; else if (b is "Inventory" && !Inventory(b).owner) ia++; }
			Check("chasmAfterIds", ia == CHASM_ITEMS, String.Format("AFTER in The Chasm: %d monsters, %d items (id's 28 but the island's two, and the gatehouse's two boxes of shells)", ma, ia));
			int isl = 0;
			ti = ThinkerIterator.Create("Inventory");
			while (b = Actor(ti.Next())) { Vector2 p = b.pos.xy - K(0, 0, 1); if (InChasm(b, 1) && p.x > -3264 && p.x < -3008 && p.y > -448 && p.y < -256) isl++; }
			Check("chasmIslandBare", isl == 0, String.Format("%d items on the island AFTER", isl));
			// id's teleporter flat whole on each pit's pad at both times, as on id's pad 60 (Vadim, 2026-12-08: the pads
			// off the grid showed it cut): the flat's corner at the pad's north-west corner (a flat is read at x + x
			// panning, -y + y panning; tools/classic.py Piece.pad)
			bool whole = true;
			string ws = "";
			for (int t = 1; t <= 2; t++)
			{
				for (int j = 0; j < 4; j++)
				{
					Sector s = j < 3 ? Tagged27((t == 1 ? 30610 : 40610) + j) : level.PointInSector(K(-1760, -160, t));
					if (!s) { whole = false; continue; }
					double x0 = 1e9, y1 = -1e9;
					for (int i = 0; i < s.lines.Size(); i++) { Line l = s.lines[i]; x0 = min(x0, min(l.v1.p.x, l.v2.p.x)); y1 = max(y1, max(l.v1.p.y, l.v2.p.y)); }
					double du = Off64(x0 + s.GetXOffset(Sector.floor)), dv = Off64(-y1 + s.GetYOffset(Sector.floor, false));
					string tex = TexMan.GetName(s.GetTexture(Sector.floor));
					if (du > 0.01 || dv > 0.01 || !(tex ~== "GATE3")) whole = false;
					Vector2 c = s.centerspot - K(0, 0, t);
					ws = ws .. String.Format("%s %s at (%.0f,%.0f): %s panned %.0f,%.0f, off the flat's grid by %.0f,%.0f; ", t == 1 ? "AFTER" : "the eve", j < 3 ? "a pit's pad" : "id's pad 60", c.x, c.y, tex, s.GetXOffset(Sector.floor), s.GetYOffset(Sector.floor, false), du, dv);
				}
			}
			Check("padsFlatWholeAsIdsPad60", whole, ws);
		}
		// the left leaf: taken by a real USE in the study (its name), hung in doorway 3 on the eve
		if (At()) { PoseFront(mo, door[CH]); door[CH].Used(mo); }
		if (At()) Check("chasmDoorTakenByName", h.carried == door[CH] && Said("gate's left"), SaidNow());
		if (At()) UseAt(mo, EF + 3, 32);
		if (At()) Check("chasmDoorInD3", door[CH].frame == F(EF + 3) && LinkedTo(EF + 3, EX + CH) && LinkedTo(EX + CH, EF + 3) && hg.afterState[3] == AjarHinge.S_MOVED && hg.afterOwner[3] == CH, SaidNow() .. "; " .. Line_(EF + 3));
		Walk(mo, "eveD3IntoTheGatehouse", EF + 3, EX + CH, 22);
		if (At()) Check("eveInTheChasm", InChasm(mo, 2) && AjarHinge.InGatehouse(mo.pos.xy, AjarHinge.EVE), Where(mo));
		// AFTER its old self: id's door, the yellow card's lock, onto The Chasm AFTER
		if (At()) { mo.GiveInventory("YellowCard", 1); UseAt(mo, AF + 3, 32); }
		if (Seg(40) && tt == 39) Check("afterD3OpensOntoTheChasm", Opening(DoorSec(AF + 3)) >= 56 && LinkedTo(AF + 3, AX + CH), String.Format("open %.0f; ", Opening(DoorSec(AF + 3))) .. Line_(AF + 3));
		Walk(mo, "afterD3IntoTheGatehouse", AF + 3, AX + CH, 22);
		if (At()) { mo.TakeInventory("YellowCard", 99); Check("afterInTheChasm", InChasm(mo, 1) && AjarHinge.InGatehouse(mo.pos.xy, AjarHinge.AFTER), Where(mo)); }
		// music by place (the wait shortened for the test): AFTER The Chasm MAP24's, the house MAP27's; the eve its own (with
		// ajar_chasm_music 1, map27.zs: MAP24's at both times, at the step; MODE 10 tests that)
		if (At()) c.musicMinTest = 1;
		if (Seg(150) && tt == 149) Check("musicChasmAfter", c.playing == "D_THEDA3", c.playing .. "; " .. Where(mo));
		if (At()) PoseT(mo, 1, -600, -300, 90);
		if (Seg(150) && tt == 149) Check("musicHouseAfter", c.playing == "D_ROMER2", c.playing .. "; " .. Where(mo));
		if (At()) PoseK(mo, 2, -1136, -900, 90);
		if (Seg(10) && tt == 9) { Check("musicChasmEve", c.playing == (Map27.MusicOn() ? "D_THEDA3" : "AJM_EMY3"), c.playing .. "; " .. Where(mo)); c.musicMinTest = 0; }     // (MAP24's with ajar_chasm_music 1)
		// the ledges walked on the eve with a wide door in hand (the Flip)
		if (At()) { PoseK(mo, 2, -1110, -772, 180); Carry(flip); }
		GoK("eveLedgesWithAWideDoor", Ledge(), 2, 900, -2944, 448);
		if (At()) Check("eveWideDoorStillInHand", h.carried == flip && InChasm(mo, 2), DoorS(flip) .. "; " .. Where(mo));
		// the Flip in the far doorway (its first hang): platform 31 opens onto the store (its GREEN side), at both times
		if (At()) UseAt(mo, DK_E, 32);
		if (At())
		{
			AjarDoor o = F(DK_A).door;
			Check("flipInDK", flip.frame == F(DK_E) && !h.carried && LinkedTo(DK_E, EX + 1) && LinkedTo(EX + 1, DK_E), SaidNow() .. "; " .. Line_(DK_E));
			Check("flipInDKOldSelfAfter", o && o.IsOld() && o.oldOf == flip, DoorS(o) .. "; " .. Line_(DK_A));
		}
		Walk(mo, "eveDKToTheStore", DK_E, EX + 1, 30);
		if (At()) PoseAt(mo, DK_A, 48);
		Walk(mo, "afterDKToTheStore", DK_A, AX + 1, 30);
		// the middle leaf carried into The Chasm through the Flip: taken from doorway 3 (in W), then (put down in the
		// store by script: no part of W) through the Flip from the store
		// (the leaf hung there let Doom out, 2026-12-21: its company killed first, one of them may stand in the doorway)
		if (At()) { KillEveCompany(); UseLeaf(mo, door[CH]); }
		if (At()) Check("chasmDoorTakenFromD3", h.carried == door[CH] && !F(EF + 3).door, SaidNow() .. "; " .. Where(mo));
		Walk(mo, "eveCarriedIntoTheChasmThroughTheFlip", EX + 1, DK_E, 30);
		if (At()) Check("chasmDoorInTheChasm", h.carried == door[CH] && InChasm(mo, 2), Where(mo));
		// ... swapped into the far doorway: The Chasm opens onto itself (the far doorway onto the leaf's far side in the
		// gatehouse)
		if (At()) UseAt(mo, DK_E, 32);     // (by the frame: the leaning door 3 and right leaf are near)
		if (At())
		{
			AjarDoor o = F(DK_A).door;
			Check("chasmDoorInDKOntoItself", door[CH].frame == F(DK_E) && h.carried == flip && LinkedTo(DK_E, EX + CH) && LinkedTo(EX + CH, DK_E), SaidNow() .. "; " .. Line_(DK_E) .. "; " .. Line_(EX + CH));
			Check("chasmDoorInDKAfter", o && o.IsOld() && o.oldOf == door[CH], DoorS(o) .. "; " .. Line_(DK_A) .. "; " .. Line_(AX + CH));
		}
		Walk(mo, "eveDKOntoTheGatehouse", DK_E, EX + CH, 22);
		if (At()) Check("eveStillInTheChasm", InChasm(mo, 2), Where(mo));
		// ... and swapped back (on the platform: put down within The Chasm): the Flip there again, hung again so onto PINK
		// (the south-east hall), the leaf in hand
		if (At()) UseAt(mo, DK_E, 32);
		if (At()) Check("swappedBackOntoTheHall", flip.frame == F(DK_E) && h.carried == door[CH] && AjarHinge.FlipSide(flip) == 2 && LinkedTo(DK_E, EX + 2) && Walled(EX + 1, "AJFS3"), SaidNow() .. "; " .. Line_(DK_E));
		Walk(mo, "eveOutThroughTheFlipIntoTheHall", DK_E, EX + 2, 30);
		if (At()) Check("eveOutOfTheChasm", TimeOf(mo) == AjarHinge.EVE && !InChasm(mo, 2) && h.carried == door[CH], Where(mo));
		if (At()) UseAt(mo, EF + 3, 32);
		if (At()) Check("chasmDoorBackInD3", door[CH].frame == F(EF + 3) && !h.carried && LinkedTo(EF + 3, EX + CH), SaidNow());
		// every pad, both times: to corridor 50
		for (int i = 0; i < padL.Size(); i++)
		{
			Line l = padL[i];
			if (At())
			{
				Vector2 m = (l.v1.p + l.v2.p) / 2, n = (l.delta.y, -l.delta.x).Unit();
				Pose(mo, m.x + n.x * 24, m.y + n.y * 24, VectorAngle(-n.x, -n.y));
				Keys(WALKKEY);
			}
			if (Seg(30) && tt == 29)
			{
				Keys();
				Vector2 m = (l.v1.p + l.v2.p) / 2 - K(0, 0, padT[i]);
				Check(String.Format("padTo50%s_%d", padT[i] == 1 ? "After" : "Eve", l.backsector.Index()), InCorridor50(mo, padT[i]),
					String.Format("pad sector %d (line %d at (%.0f,%.0f) of MAP24, floor %.0f): ", l.backsector.Index(), l.Index(), m.x, m.y, FZ(l.backsector)) .. Where(mo));
			}
		}
		// a fall into each lava pit, from the ledge at its corner farthest from its pad, at both times
		for (int t = 2; t >= 1; t--)
		{
			string w = t == 1 ? "After" : "Eve";
			PitFall(mo, "pit63FallToPad" .. w, t, -2936, -136, "-2900,-172;-2662,-232;-2632,-430", 300);
			PitFall(mo, "pit25FallToPad" .. w, t, -2300, -60, "-2270,-30;-1950,40;-1924,140", 300);
			PitFall(mo, "pit54FallToPad" .. w, t, -1916, -800, "-1880,-800;-1640,-935;-1608,-990", 300);
		}
		// the nukage: as id made it at both times
		if (At()) { PoseK(mo, 2, -2400, -200, 0); mo.player.cheats &= ~CF_GODMODE; mo.A_SetHealth(100); }
		if (Seg(100) && tt == 99) { Check("eveNukageHurts", mo.health < 100 && mo.health > 0 && mo.pos.z < -500, String.Format("health %d; ", mo.health) .. Where(mo)); }
		if (At()) { PoseK(mo, 1, -2400, -200, 0); mo.A_SetHealth(100); }
		if (Seg(100) && tt == 99) { Check("afterNukageHurts", mo.health < 100 && mo.health > 0 && mo.pos.z < -500, String.Format("health %d; ", mo.health) .. Where(mo)); mo.A_SetHealth(100); mo.player.cheats |= CF_GODMODE; }
		// AFTER id's line 1093 (the ledge's corner by pit 54) raises the pit to the ledges: its ring and pad with it; the
		// eve's pit 54 and its line 1093 as they were (The Chasm on our clock: AFTER does not reach back, map27.zs)
		if (At()) { zEve54 = FZ(Tagged27(40031)); PoseK(mo, 1, -1916, -1180, 270); Path("-1916,-1240", 1, true); }
		if (Seg(100) && tt == 99)
		{
			zPit = FZ(Tagged27(30031)); zRing = FZ(Tagged27(30602)); zPad = FZ(Tagged27(30612));
			Check("after1093RaisesPit54WithItsPad", zPit > -500 && abs(zRing - zPit) < 0.5 && zPad >= zPit - 0.5, String.Format("pit %.0f ring %.0f pad %.0f", zPit, zRing, zPad));
			Check("after1093LeavesTheEvesPit54", abs(FZ(Tagged27(40031)) - zEve54) < 0.5 && zEve54 < zPit - 8 && !Raiser54Live(1) && Raiser54Live(2), String.Format("the eve's pit %.0f (was %.0f); AFTER's %.0f; line 1093 live AFTER %d, on the eve %d", FZ(Tagged27(40031)), zEve54, zPit, Raiser54Live(1), Raiser54Live(2)));
		}
		if (Seg(1200) && tt == 1199)
		{
			zPit = FZ(Tagged27(30031)); zRing = FZ(Tagged27(30602)); zPad = FZ(Tagged27(30612));
			Sector pd = Tagged27(30612);
			int tele = 0;
			for (int i = 0; i < pd.lines.Size(); i++) if (pd.lines[i].special == 70) tele++;
			// (the eve's pad: still at work, its pit not raised: AFTER does not reach back)
			Sector pe = Tagged27(40612);
			int teleE = 0;
			for (int i = 0; i < pe.lines.Size(); i++) if (pe.lines[i].special == 70) teleE++;
			Check("pit54RaisedPadDone", abs(zPit) < 0.5 && abs(zRing) < 0.5 && abs(zPad) < 0.5 && tele == 0 && teleE > 0 && FZ(pe) < -100 && lv.padOff[2] && !lv.padOff[5] && lv.padsOff == 1,
				String.Format("pit %.0f ring %.0f pad %.0f; pad lines still teleporting %d (the eve's %d, its pad at %.0f); pads done %d; flats %s %s %s", zPit, zRing, zPad, tele, teleE, FZ(pe), lv.padsOff,
				TexMan.GetName(Tagged27(30031).GetTexture(Sector.floor)), TexMan.GetName(Tagged27(30602).GetTexture(Sector.floor)), TexMan.GetName(pd.GetTexture(Sector.floor))));
			// done, AFTER's pad wears the pit's flat laid as the pit's (its own panning gone); the eve's pad, its pit not
			// raised (The Chasm on our clock), is as it was: id's teleporter flat, not the pit's
			bool same = true;
			string ss = "";
			for (int t = 0; t < 2; t++)
			{
				Sector pit = Tagged27(t ? 40031 : 30031), pad = Tagged27(t ? 40612 : 30612);
				bool asPit = pad.GetTexture(Sector.floor) == pit.GetTexture(Sector.floor) && abs(pad.GetXOffset(Sector.floor) - pit.GetXOffset(Sector.floor)) <= 0.01
					&& abs(pad.GetYOffset(Sector.floor, false) - pit.GetYOffset(Sector.floor, false)) <= 0.01;
				if (t == 0 ? !asPit : pad.GetTexture(Sector.floor) == pit.GetTexture(Sector.floor)) same = false;
				ss = ss .. String.Format("%s: pit %s %.0f,%.0f, pad %s %.0f,%.0f; ", t ? "the eve" : "AFTER", TexMan.GetName(pit.GetTexture(Sector.floor)), pit.GetXOffset(Sector.floor), pit.GetYOffset(Sector.floor, false),
					TexMan.GetName(pad.GetTexture(Sector.floor)), pad.GetXOffset(Sector.floor), pad.GetYOffset(Sector.floor, false));
			}
			Check("pit54PadDoneLiesAsThePit", same, ss);
		}
		if (At()) { PoseK(mo, 1, -1476, -992, 180); Path("-1620,-992", 1, true); }
		if (Seg(60) && tt == 59) { StopPath(); Check("afterOverTheRaisedPadOnFoot", !InCorridor50(mo, 1) && (mo.pos.xy - K(-1620, -992, 1)).Length() < 40 && abs(mo.pos.z) < 1, Where(mo)); }
		// the pier 5 AFTER (id's things 166 to 169: three boxes of rockets and the green armour, which itemcheck calls
		// out of reach): from the ledge's finger (16 wide, its tip 64 short of the pier) across the gap at a walk, and
		// each item picked up
		if (At())
		{
			pier.Clear();
			let ti = ThinkerIterator.Create("Inventory");
			Inventory b;
			string what = "";
			while (b = Inventory(ti.Next()))
			{
				if (b.owner || !InChasm(b, 1)) continue;
				Vector2 p = b.pos.xy - K(0, 0, 1);
				if (p.x > -3400 && p.x < -3060 && p.y > 630 && p.y < 1160) { pier.Push(b); what = what .. String.Format(" %s at (%.0f,%.0f)", b.GetClassName(), p.x, p.y); }
			}
			Info(String.Format("the pier AFTER: %d items:", pier.Size()) .. what);
			h.carried = null;
			mo.TakeInventory("RocketAmmo", 999);
			mo.TakeInventory("BasicArmor", 999);
			PoseK(mo, 1, -3232, 470, 90);
		}
		GoK("afterLedgeFingerToThePier", "-3232,576;-3232,700;-3232,800;-3360,800;-3232,800;-3104,800;-3232,800;-3232,672", 1, 500, -3232, 672);
		if (At())
		{
			int left = 0;
			for (int i = 0; i < pier.Size(); i++) if (pier[i] && !pier[i].owner) left++;
			Check("afterPierItemsPickedUp", pier.Size() == 4 && left == 0 && abs(mo.pos.z) < 1, String.Format("%d of %d left; rockets %d, armour %d; ", left, pier.Size(), mo.CountInv("RocketAmmo"), mo.CountInv("BasicArmor")) .. Where(mo));
		}
	}
	Array<Inventory> pier;
	// id's line 1093 (its id the pit's tag, 31: 30031 AFTER, 40031 on the eve) still raises pit 54 at time t
	bool Raiser54Live(int t)
	{
		let it = level.CreateLineIdIterator(t == 1 ? 30031 : 40031);
		int i;
		while ((i = it.Next()) >= 0) if (level.lines[i].special == 228) return true;
		return false;
	}

	// === MODE=7: the secret way out ===============================================================================
	void PullLever(Actor mo)
	{
		Line lev = Lever();
		Vector2 m = (0, 0); if (lev) m = (lev.v1.p + lev.v2.p) / 2;
		Info("the lever: " .. (lev ? String.Format("line %d at (%.0f,%.0f)", lev.Index(), m.x, m.y) : "none"));
		if (!lev) return;
		Vector2 n = (lev.delta.y, -lev.delta.x).Unit();
		if (level.PointInSector(m + n * 32) != lev.frontsector) n = -n;
		Pose(mo, m.x + n.x * 32, m.y + n.y * 32, VectorAngle(-n.x, -n.y));
		PressUse(mo);
	}
	// AFTER from the store's east end to the ledge: switch 999 by USE (doors 28 and 30), west over 1011
	void StoreToLedge(Actor mo, string name)
	{
		if (At()) { PoseT(mo, 1, 2000, 1600, 180); PressUse(mo); }
		if (Seg(40) && tt == 39) Path("1872,1600", 1);
		if (Seg(60) && mo.pos.x < 1000 + SHIFT) StopPath();     // (teleported: the walk ends there)
		if (At()) { StopPath(); Check(name, TimeOf(mo) == AjarHinge.AFTER && mo.CurSector == level.PointInSector(A(-1920, -1696)), Where(mo)); }
	}
	// the tenant (the secret way's, MODE 7): when the gate was made whole, when it came, was wholly in, first fired
	int wholeAt, firstShot, outOfHallAt, throughPinkAt;
	// the pocket's secret AFTER (2026-12-08): the player's found secrets watched every tic (each rise: where, when, at which
	// time, the wall burst or not); held off while the tests pose the player in the shut pocket AFTER (a place the level
	// does not let him be: the found door's frame used by script at the start)
	int secCount, secRises, secRoseT, secBefore;
	double secRoseX;
	bool secRoseBurst, secHeld;
	void WatchSecrets(Actor mo)
	{
		int n = mo.player.secretcount;
		if (n == secCount) return;
		secRises += n - secCount;
		secCount = n;
		secRoseX = mo.pos.x - SHIFT;
		secRoseT = TimeOf(mo);
		secRoseBurst = hg.holeBurst;
		Info(String.Format("a secret found at tic %d: %d now; %s; the wall %s", tic, n, Where(mo), hg.holeBurst ? "burst" : "whole"));
	}
	void HoldSecret(bool on)
	{
		Sector pk = PocketSec(1);
		if (on && pk.isSecret()) { pk.ClearSecret(); secHeld = true; }
		else if (!on && secHeld) { pk.Flags |= Sector.SECF_SECRET; secHeld = false; }
	}
	void WatchTenant()
	{
		Actor t = hg.tenant;
		if (!wholeAt || !t || t.health <= 0) return;
		if (!firstShot && t.MissileState && t.InStateSequence(t.CurState, t.MissileState)) { firstShot = level.maptime; Info(String.Format("the tenant's first shot at t=%d, %d tics after the gate was whole; the player %s", firstShot, firstShot - wholeAt, Where(mo_()))); }
	}
	// the tenant held still where the walks of the hall do not pass (the hall's south-west, its box x 972..1228, y
	// -828..-572): the player of the tests does not fight; it lives, in the hall, so AFTER the wall stays burst
	void HoldTenant()
	{
		Actor t = hg.tenant;
		if (!t) return;
		Vector2 p = E(1100, -700);
		t.SetOrigin((p.x, p.y, FloorAt(p)), false);
		t.angle = 45;
		t.vel = (0, 0, 0);
		t.Deactivate(null);
		t.bDormant = true;
		t.speed = 0;
		hg.tenantSpeed = 0;
		held.Push(t);
	}
	void Secret(Actor mo)
	{
		WatchTenant();
		WatchSecrets(mo);
		if (At())
		{
			Check("foundHangsAfterAtStart", found && found.frame == F(FD_A) && LinkedTo(FD_A, FX_A) && !found.IsOld() && !F(FD_E).door && Walled(FD_E) && Gate() && Opening(Gate()) < 1,
				DoorS(found) .. "; " .. Line_(FD_A) .. "; " .. Line_(FD_E));
			Check("foundInThePocket", found && found.frame == F(FD_A) && found.CurSector == level.PointInSector(A(2160, -464)), DoorS(found));
			Check("pocketShutAtBothTimesAtStart", !hg.holeBurst && !hg.eveHoleOpen && HoleOpen() < 0.01 && !hg.tenant, String.Format("hole %.0f", HoleOpen()));
			Check("leavesWhereTheyBegin", LeavesAtStart() && door[4].frame == F(EF + 1) && flip.frame == F(BR_E), LeavesS() .. "; " .. FlipS());
			blue = SrDoor();
			let rk = AjarOwnRack.Get();
			Check("blueOnItsRack", blue && rk && rk.door == blue && !blue.frame && InChasm(blue, 1) && F(SB) && !F(SB).door, DoorS(blue));
		}
		// AFTER on foot by door 166 out of Doom's part; 1, 2: the ten-year door, hung in its frame
		if (At()) { PoseT(mo, 1, -40, -1120, 180); PressUse(mo); }
		Seg(60);
		Go("afterIntoTheStillHouse", "-180,-1120;-300,-1120", 1, 100, -300, -1120);
		if (At()) { Pose(mo, ten.pos.x, ten.pos.y + 40, 270); ten.Used(mo); }
		if (At()) Check("s1TenTaken", h.carried == ten, SaidNow());
		if (At()) { PoseAt(mo, TEN_A, 40); PressUse(mo); }
		if (At()) Check("s2TenHungAfter", ten.frame == F(TEN_A) && LinkedTo(TEN_A, TEN_E), SaidNow());
		Walk(mo, "tenToTheEve", TEN_A, TEN_E, 30);
		// the eve, W: by the fire door to S; 3: the left leaf out of S
		if (At()) PoseT(mo, 2, -300, -1120, 0);
		Go("eveToTheFireDoor", "-160,-1120", 2, 60, -160, -1120);
		if (At()) { PoseT(mo, 2, -160, -1120, 0); PressUse(mo); }
		Seg(60);
		Go("eveByTheFireDoorToS", "-40,-1120;300,-1160;500,-1170;650,-1300;650,-1600;672,-1840", 2, 240, 672, -1840);
		if (At()) UseLeaf(mo, door[8]);
		if (At()) Check("s3TakeTheLeftLeafFromS", h.carried == door[8] && !F(Map27.S_E).door && !lv.doomOut, SaidNow());
		Go("eveBackToTheFireDoor", "650,-1600;650,-1300;500,-1170;300,-1160;-40,-1120", 2, 240, -40, -1120);
		if (At()) { PoseT(mo, 2, -40, -1120, 180); PressUse(mo); }
		Seg(60);
		Go("eveOutByTheFireDoor", "-160,-1120;-300,-1120", 2, 100, -300, -1120);
		// doorway 1 (VIOLET) into the night room, the brass frame's twin (the Flip, PINK) into the hall, the row
		Walk(mo, "eveD1IntoTheNightRoom", EF + 1, EX + 4, 30);
		Walk(mo, "eveBrassIntoTheHall", BR_E, EX + 2, 30);
		Go("eveHallToTheRow1", HallToRow(1), 2, 420, 1900, RowY(1));
		// 4: the left leaf in the row's left frame: Doom is out
		if (At()) UseAt(mo, ROW_E, 32);
		if (Seg(3) && tt == 2) Check("s4LeftLeafInTheRow", door[8].frame == F(ROW_E) && !h.carried && LinkedTo(ROW_E, EX + 8) && lv.doomOut && !hg.Whole(AjarHinge.EVE) && !hg.tenant, SaidNow());
		if (At()) PoseT(mo, 2, 1500, 128, 0);
		if (Seg(340)) WatchBreak(mo);
		if (At()) { Check("eveCompanyOutOfTheLeaf", CompanyWalked(), CompanyS()); Info(String.Format("killed by script on the eve: %d", KillEveCompany())); }
		if (At()) PoseT(mo, 2, 1900, RowY(1), 180);
		Go("eveRowToTheCorridor1", RowToCorridor(1), 2, 420, 560, -290);
		Walk(mo, "eveHallToTheNightRoom", EX + 2, BR_E, 30);
		// 5, 6: the Flip out of the brass frame and in again: onto the store
		if (At()) UseLeaf(mo, flip);
		if (At()) Check("s5TakeTheFlip", h.carried == flip && !F(BR_E).door, SaidNow());
		if (At()) { PoseAt(mo, BR_E, 40); PressUse(mo); }
		if (At()) Check("s6FlipOntoTheStore", flip.frame == F(BR_E) && !h.carried && AjarHinge.FlipSide(flip) == 1 && LinkedTo(BR_E, EX + 1), SaidNow() .. "; " .. FlipS());
		Walk(mo, "eveBrassIntoTheStore", BR_E, EX + 1, 30);
		Go("eveStoreToTheLeaf", StoreToLeaf(), 2, 260, 1140, 1600);
		// 7: the middle leaf
		if (At()) { Pose(mo, door[9].pos.x - 40, door[9].pos.y, 0); door[9].Used(mo); }
		if (At()) Check("s7TakeTheMiddleLeaf", h.carried == door[9] && Said("gate's middle"), SaidNow());
		Go("eveLeafToTheStoreSide", LeafToStore(), 2, 260, 544, 1530);
		Walk(mo, "eveStoreToTheNightRoom", EX + 1, BR_E, 30);
		// 8, 9: the leaf in the brass frame, taking the Flip; the Flip there again, taking the leaf: onto the hall
		if (At()) UseLeaf(mo, flip);
		if (At()) Check("s8LeafInBrassTakingTheFlip", door[9].frame == F(BR_E) && h.carried == flip && LinkedTo(BR_E, EX + 9), SaidNow() .. "; " .. Line_(BR_E));
		if (At()) UseLeaf(mo, door[9]);
		if (At()) Check("s9FlipOntoTheHallTakingTheLeaf", flip.frame == F(BR_E) && h.carried == door[9] && AjarHinge.FlipSide(flip) == 2 && LinkedTo(BR_E, EX + 2), SaidNow() .. "; " .. FlipS());
		Walk(mo, "eveBrassIntoTheHallWithM", BR_E, EX + 2, 30);
		Go("eveHallToTheRow2", HallToRow(2), 2, 420, 1900, RowY(2));
		// 10: the middle leaf in the row's middle frame
		if (At()) UseAt(mo, ROW_E + 1, 32);
		if (At()) Check("s10MiddleLeafInTheRow", door[9].frame == F(ROW_E + 1) && !h.carried && LinkedTo(ROW_E + 1, EX + 9) && !hg.Whole(AjarHinge.EVE) && !hg.tenant, SaidNow());
		// by it into the gatehouse, the ledges to platform 31; 11: the right leaf; no rack there on the eve
		Walk(mo, "eveRowIntoTheGatehouse", ROW_E + 1, EX + 9, 30);
		GoK("eveGatehouseToThePlatform", GateToCorridor(9) .. ";" .. Ledge(), 2, 1100, -2944, 448);
		if (At()) TakeOnPlatform(mo, door[10]);
		if (At()) Check("s11TakeTheRightLeafOnThePlatform", h.carried == door[10] && Said("gate's right") && !door[3].frame, SaidNow() .. "; door 3 " .. DoorS(door[3]));
		GoK("evePlatformToTheGatehouse", LedgeBack() .. ";" .. CorridorToGate(9), 2, 1100, -860, -1088);
		Walk(mo, "eveGatehouseIntoTheHall", EX + 9, ROW_E + 1, 30);
		// 12: the right leaf in the row's right frame: the gate is whole; the tenant comes, and the line says so
		if (At()) { h.said = ""; UseAt(mo, ROW_E + 2, 32); }
		if (At())
		{
			wholeAt = level.maptime;
			Check("s12GateWhole", door[10].frame == F(ROW_E + 2) && !h.carried && hg.Whole(AjarHinge.EVE) && LinkedTo(ROW_E + 2, EX + 10) && hg.postsOn == 0, SaidNow() .. String.Format("; posts %d", hg.postsOn));
		}
		if (Seg(2) && tt == 1)
		{
			Check("tenantComesWhenWhole", hg.tenantsMade == 1 && hg.tenant && hg.tenant.health > 0 && AjarHinge.InGatehouse(hg.tenant.pos.xy, AjarHinge.EVE), TenantStr());
			Check("tenantLineSaid", hg.comingSays == 1 && Said("Something big is coming through."), SaidNow());
		}
		// at a run out of the hall: the row to the corridor, the PINK side into the night room (the tenant left to come)
		if (At()) { running = true; Path(RowToCorridor(3), 2); }
		if (Seg(150))
		{
			if (!outOfHallAt && mo.pos.x < XOf(E(831, 0))) outOfHallAt = level.maptime;
			if (tt == 149) { running = false; StopPath(); Info(String.Format("the run: out of the hall into its corridor %d tics after the gate was whole (the tenant %s); %s", outOfHallAt - wholeAt, TenantStr(), Where(mo))); }
		}
		if (At()) { PoseAt(mo, EX + 2, 48); running = true; Keys(RUNKEY); }
		if (Seg(30))
		{
			if (!throughPinkAt && InNightRoom(mo, 2)) throughPinkAt = level.maptime;
			if (tt == 29) { Keys(); running = false; Check("ranOutByThePinkSide", throughPinkAt > 0 && hg.tenant && hg.tenant.health > 0, String.Format("in the night room %d tics after the gate was whole; ", throughPinkAt - wholeAt) .. Where(mo) .. "; " .. TenantStr()); }
		}
		Walk(mo, "eveNightRoomToWAfterTheTenant", EX + 4, EF + 1, 30);
		// it comes wholly into the hall, brings the wall down and stays; then (the player of the tests does not fight) held
		if (Seg(700))
		{
			if (tt == 699)
			{
				Info(String.Format("the tenant: through at %d tics, wholly in at %d tics after the gate was whole; first shot %s", hg.tenantFirstIn - wholeAt, hg.tenantClear - wholeAt, firstShot ? String.Format("%d tics after", firstShot - wholeAt) : "none (the player out of its sight)"));
				Check("tenantWhollyInTheHall", hg.gatePhase == AjarHinge.G_FREE && InHallE(hg.tenant), TenantStr());
				Check("wallDownAtBothTimes", hg.holeBurst && hg.eveHoleOpen && HoleOpen() >= 111, String.Format("hole %.0f", HoleOpen()));
				HoldTenant();
			}
		}
		if (At()) PoseAt(mo, TEN_E, 48);
		Walk(mo, "tenToAfter", TEN_E, TEN_A, 30);
		// AFTER: doorway 1 (the night room's door's old self), the Flip's old self in the brass frame onto the hall, the wall
		if (At()) UseAt(mo, AF + 1, 32);
		if (Seg(40) && tt == 39) Check("afterD1OpensOntoTheNightRoom", Opening(DoorSec(AF + 1)) >= 56 && LinkedTo(AF + 1, AX + 4), String.Format("open %.0f; ", Opening(DoorSec(AF + 1))) .. Line_(AF + 1));
		Walk(mo, "afterD1IntoTheNightRoom", AF + 1, AX + 4, 30);
		Walk(mo, "afterBrassIntoTheHall", BR_A, AX + 2, 30);
		if (At())
		{
			KillAfterCompany();
			Aside(A(560, -290), A(850, -290), 48); Aside(A(850, -290), A(1900, -464), 48); Aside(A(1900, -464), A(2160, -464), 48);
			secBefore = mo.player.secretcount;
			Check("pocketSecretNotFoundBefore", PocketSec(1).isSecret() && hg.holeBurst, String.Format("the pocket's sector %d secret %d; the player's secrets %d (rises %d), the level's found %d of %d", PocketSec(1).Index(), PocketSec(1).isSecret(), secBefore, secRises, level.found_secrets, level.total_secrets));
			secRises = 0;
		}
		Go("afterHallThroughTheBurstWall", HallToPocket(), 1, 600, 2160, -464);
		if (At()) Check("pocketSecretFoundThroughTheWall", mo.player.secretcount == secBefore + 1 && secRises == 1 && secRoseX > 2016 && secRoseT == AjarHinge.AFTER && secRoseBurst && !PocketSec(1).isSecret(),
			String.Format("the player's secrets %d (before the walk %d), rises %d, the last at x %.0f (the hole x 1984..2016), %s, the wall %s", mo.player.secretcount, secBefore, secRises, secRoseX, TimeName(secRoseT), secRoseBurst ? "burst" : "whole"));
		// 13: the found door
		if (At()) { h.said = ""; UseLeaf(mo, found); }
		if (Seg(2) && tt == 1) Check("s13FoundTakenAfter", h.carried == found && !F(FD_A).door && !F(FD_E).door && Walled(FD_A) && hg.foundTakenSays == 1 && found.Label() != "", SaidNow() .. "; its name: " .. found.Label());
		// a hinge doorway and the row refuse it (posed there, and back)
		if (At()) { h.said = ""; UseAt(mo, EF + 3, 32); }
		if (At()) Check("foundRefusedByDoorway3", h.carried == found && !F(EF + 3).door && hg.foundRefuseSays == 1 && Said("A found door goes where it was found."), SaidNow());
		if (At()) { h.said = ""; UseAt(mo, ROW_E, 32); }
		if (At()) Check("foundRefusedByTheRow", h.carried == found && door[8].frame == F(ROW_E) && hg.foundRefuseSays == 2 && Said("A found door goes where it was found."), SaidNow());
		// the ten-year door in the found door's empty frame: refused, at both times (it hangs in its own frame alone)
		for (int t = 1; t <= 2; t++)
		{
			if (At()) { Carry(ten); h.said = ""; UseAt(mo, t == 1 ? FD_A : FD_E, 32); }
			if (At()) Check("tenRefusedByTheFoundFrame" .. (t == 1 ? "After" : "Eve"), h.carried == ten && !F(FD_A).door && !F(FD_E).door && h.said != "", SaidNow());
		}
		if (At()) { h.carried = ten; ten.carried = true; h.UseFrame(F(TEN_A), mo); h.carried = found; found.carried = true; Check("tenBackInItsFrame", ten.frame == F(TEN_A) && LinkedTo(TEN_A, TEN_E) && Incoherent() == "", FoundState() .. ";" .. Incoherent()); PoseT(mo, 1, 2160, -464, 180); }
		// back through the burst wall, the hall, the Flip's old self, the night room, doorway 1 from inside (by USE)
		Go("afterPocketToTheCorridor", PocketToCorridor(), 1, 600, 560, -290);
		Walk(mo, "afterHallToTheNightRoom", AX + 2, BR_A, 30);
		if (At()) UseAt(mo, AX + 4, 32);
		Seg(40);
		Walk(mo, "afterNightRoomToW", AX + 4, AF + 1, 30);
		if (At()) { Check("afterOutInWWithTheFound", TimeOf(mo) == AjarHinge.AFTER && h.carried == found, Where(mo)); PoseAt(mo, TEN_A, 48); }
		Walk(mo, "foundPassesTenYear", TEN_A, TEN_E, 30);
		if (At()) Check("foundInHandOnEve", h.carried == found && TimeOf(mo) == AjarHinge.EVE && hg.narrowSays == 0, Where(mo));
		Walk(mo, "eveD1IntoTheNightRoomWithTheFound", EF + 1, EX + 4, 30);
		Walk(mo, "eveBrassIntoTheHallWithTheFound", BR_E, EX + 2, 30);
		Go("eveHallThroughTheBurstWall", HallToPocket(), 2, 600, 2160, -464);
		if (At()) Check("eveInThePocketTheTenantInTheHall", mo.pos.x - 2 * SHIFT > 2016 && hg.tenant && hg.tenant.health > 0 && InHallE(hg.tenant), Where(mo) .. "; " .. TenantStr());
		// 14: hung in its frame's twin on the eve: FOUND's second line; its old self AFTER
		if (At()) { h.said = ""; UseAt(mo, FD_E, 32); }
		if (Seg(2) && tt == 1) Check("s14FoundHungOnEve", found.frame == F(FD_E) && !h.carried && hg.foundHungSays == 1 && Said("Ten years on it still hangs there"), SaidNow());
		if (At()) { AjarDoor o = F(FD_A).door; Check("foundOldSelfAfter", o && o.IsOld() && o.oldOf == found && LinkedTo(FD_A, FX_A) && Incoherent() == "", DoorS(o) .. "; " .. Line_(FD_A) .. Incoherent()); }
		if (At()) PoseT(mo, 2, 2160, -464, 0);
		Walk(mo, "eveFoundRoomThrough", FD_E, FX_E, 30);
		if (At()) PullLever(mo);
		if (Seg(120) && tt == 119) Check("leverOpensGateAfter", Gate() && Opening(Gate()) >= 90, String.Format("gate open %.0f", Opening(Gate())));
		// back: the found door, the pocket, the hall, the night room, doorway 1, the ten-year door
		Walk(mo, "eveFoundRoomBack", FX_E, FD_E, 30);
		if (At()) PoseT(mo, 2, 2160, -464, 180);
		Go("evePocketToTheCorridor", PocketToCorridor(), 2, 600, 560, -290);
		Walk(mo, "eveHallToTheNightRoomAgain", EX + 2, BR_E, 30);
		Walk(mo, "eveNightRoomToWAgain", EX + 4, EF + 1, 30);
		if (At()) PoseAt(mo, TEN_E, 48);
		Walk(mo, "tenToAfterAgain", TEN_E, TEN_A, 30);
		// AFTER: into the hall as before; by the row's old leaf (the middle one's) into the gatehouse, the ledges to BLUE's rack
		if (At()) UseAt(mo, AF + 1, 32);
		Seg(40);
		Walk(mo, "afterD1IntoTheNightRoomAgain", AF + 1, AX + 4, 30);
		Walk(mo, "afterBrassIntoTheHallAgain", BR_A, AX + 2, 30);
		Go("afterHallToTheRow", HallToRow(2), 1, 420, 1900, RowY(2));
		if (At()) KillAfterCompany();
		Walk(mo, "afterRowIntoTheGatehouse", ROW_A + 1, AX + 9, 30);
		GoK("afterGatehouseToThePlatform", GateToCorridor(9) .. ";" .. Ledge(), 1, 1100, -2944, 448);
		// 15: BLUE off its rack, by a real USE
		if (At()) { h.said = ""; PoseFront(mo, blue, 48); PressUse(mo); }
		if (Seg(2) && tt == 1) Check("s15TakeBlueOffItsRack", h.carried == blue && !blue.frame && AjarOwnRack.Get().door == null && Said("BLUE"), SaidNow() .. "; " .. DoorS(blue));
		if (At()) PoseK(mo, 1, -2944, 448, 180);
		GoK("afterPlatformToTheGatehouseWithBlue", LedgeBack() .. ";" .. CorridorToGate(9), 1, 1100, -860, -1088);
		Walk(mo, "afterGatehouseIntoTheHallWithBlue", AX + 9, ROW_A + 1, 30);
		if (At()) { PoseT(mo, 1, 1900, RowY(2), 180); KillNear(mo, A(1900, -300), 420); }        // (the hall's own dwellers out of the walker's way)
		Go("afterRowIntoThePocketWithBlue", "1840,-200;1860,-464;2160,-464", 1, 420, 2160, -464);
		// the found door's old self, the found room, the gate, the secret night room, BLUE in hand all the way
		if (At()) PoseT(mo, 1, 2160, -464, 0);
		Walk(mo, "afterFoundRoomByOldSelf", FD_A, FX_A, 30);
		if (At()) { Check("afterGateOpen", Gate() && Opening(Gate()) >= 90, String.Format("gate open %.0f", Opening(Gate()))); Sector g = Gate(); Vector2 gc = (0, 0); if (g) gc = g.centerspot; Pose(mo, gc.x, gc.y - 64, 90); Keys(WALKKEY); }
		if (Seg(50) && tt == 49)
		{
			Keys();
			Info(String.Format("in the secret night room: music %s; %s", c.playing, Where(mo)));
			Check("afterIntoTheSecretRoomWithBlue", InSR(mo.pos.xy) && TimeOf(mo) == AjarHinge.AFTER && h.carried == blue && hg.narrowSays == 0, Where(mo) .. String.Format("; narrow said %d", hg.narrowSays));
			AjarFrame brf = F(SB);
			Check("secretRoomAsBuilt", brf && !brf.door && brf.args[1] == 222 && brf.args[4] == 1 && abs(L(SB).delta.Length() - 64) < 0.1
				&& !h.secretOutBuilt && !h.wayOutBuilt && h.HomeMouths(true) != "" && h.HomeMouths(true).IndexOf("244") < 0,
				String.Format("SB %s, home %d, only %d; the mouths %s", brf ? "found" : "none", brf ? brf.args[1] : -1, brf ? brf.args[4] : -1, h.HomeMouths(true)));
			Check("secretRoomCountsNothing", SrSecrets() == 0 && level.total_secrets == 18, String.Format("secret sectors in the room and its passage %d; the level's %d", SrSecrets(), level.total_secrets));
			Check("leverDeadAfter", LeverAfterDead(), LeverLines());
			Check("gateOpenWhileInTheRoom", Gate() && Opening(Gate()) >= 90, String.Format("gate open %.0f; ", Opening(Gate())));
		}
		// 16: BLUE in the brass frame: the secret way out is built
		if (At()) { h.said = ""; PoseT(mo, 1, 2448, -160, 90); PressUse(mo); }
		if (Seg(40) && tt == 39)
			Check("s16BlueHungInTheBrassFrame", blue.frame == F(SB) && !h.carried && h.secretOutBuilt && !h.wayOutBuilt && Said("That is a secret way out!") && h.HomeMouths(true).IndexOf("244") >= 0,
				SaidNow() .. "; " .. DoorS(blue) .. "; the mouths " .. h.HomeMouths(true));
		// walked into: Exit_Secret (MAPINFO's secretnext: MAP34)
		if (At()) { PoseT(mo, 1, 2448, -200, 90); Keys(WALKKEY); }
		if (Seg(200) && tt == 199) Check("theSecretRoomEndsTheLevel", false, Where(mo));
	}

	// === MODE=26: the secret night room's views (2026-12-16; tools/smoke_MAP27_26.cfg takes the screenshots) =======
	void SrViews27(Actor mo)
	{
		if (tic == 2) { blue = SrDoor(); Line lev = Lever(); if (lev) lev.Activate(mo, 0, SPAC_Use); }
		V(mo, 2, A(2545, -580), 90, "AFTER: his standpoint in image5 (the found room), the gate open");
		V(mo, 3, A(2560, -560), 90, "AFTER: the found room, the gate open (MODE 9's view 54)");
		V(mo, 4, A(2560, -470), 90, "AFTER: at the gate, north: the passage, the room");
		V(mo, 5, A(2560, -400), 90, "AFTER: in the passage behind the gate");
		V(mo, 6, A(2560, -340), 120, "AFTER: a step into the secret night room: the brass frame, north-west");
		V(mo, 7, A(2560, -330), 60, "AFTER: a step in: BLUE leaning against the east wall");
		if (blue) V(mo, 8, blue.pos.xy - (120, 0), 0, "AFTER: BLUE leaning, close");
		V(mo, 9, A(2448, -170), 270, "AFTER: BLUE's far side in the south wall, from the brass frame");
		if (Before(10) && blue) { HangIn(blue, SB, mo); h.carried = null; Info(String.Format("BLUE hung in SB: %s; secretOutBuilt %d; said: %s", DoorS(blue), h.secretOutBuilt, h.said)); }
		V(mo, 10, A(2448, -330), 90, "AFTER: BLUE hung in the brass frame, open: the room opens onto itself");
		V(mo, 11, A(2545, -580), 90, "AFTER: his standpoint, BLUE hung");
		V(mo, 12, A(2560, -340), 120, "AFTER: a step in, BLUE hung");
		V(mo, 13, A(2448, -170), 270, "AFTER: BLUE's far side open, from the brass frame");
		if (tic == 20 + 70 * 14) Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);
	}
	// === MODE=29: Doom's part follows its door, the rough version's views (tools/smoke_MAP27_29.cfg; 2026-12-21) =========
	void HouseViews(Actor mo, int n, string w)
	{
		V(mo, n, A(-200, -1120), 180, w .. "the octagon, just beyond door 166");
		V(mo, n + 1, A(-400, -1180), 11, w .. "door 166 from the octagon");
		V(mo, n + 2, A(-1240, 2240), 250, w .. "the room of the ten-year door");
		V(mo, n + 3, Off(AF + 1, 220), InAngle(AF + 1) + 180, w .. "doorway 1 from the yard");
		V(mo, n + 4, A(-260, 1500), 20, w .. "the tall room");
		V(mo, n + 5, A(1240, 40), 12, w .. "the south-east hall, toward the row");
		V(mo, n + 6, A(-1390, -864), 180, w .. "id's blue door 148");
	}
	void LoopViews27(Actor mo)
	{
		V(mo, 0, A(320, -1168), 0, "the start AFTER");
		V(mo, 1, E(-330, -1120), 0, "the eve: the fire door 166 shut, from the octagon");
		V(mo, 2, A(660, -1640), 270, "AFTER: the frame S, the left leaf's old self");
		V(mo, 3, E(660, -1640), 270, "the eve: the frame S, the left leaf");
		V(mo, 4, E(-430, 330), 152, "the eve: the round hall from Vadim's picture 2's spot, the finds in its pods", 0);
		V(mo, 5, E(-608, 420), 270, "the eve: pod 110, the finds' table", 0);
		V(mo, 6, E(-608, 20), 90, "the eve: the round hall as entered, the switch's slab and the photographs on pod 110's outer wall", 0);
		HouseViews(mo, 7, "BEFORE THE BREAK: ");
		if (Before(8)) StillChecks("houseStill", true);
		if (Before(14)) { PoseT(mo, 2, 1500, 128, 0); HangIn(door[10], ROW_E + 2, mo); h.carried = null; }
		if (Before(15))
		{
			Check("doomIsOut", lv.doomOut && lv.brokenOpen == 1 && FireBurst(1), Door166());
			StillChecks("houseDooms", false);
		}
		V(mo, 14, E(1500, 128), 0, "the eve: a leaf hung in the row (by script), the company out of it");
		HouseViews(mo, 15, "AFTER THE BREAK: ");
		V(mo, 22, E(-400, -1180), 11, "the eve: door 166 burst");
		V(mo, 23, A(200, -1120), 180, "AFTER: door 166 burst, from the hall 58");
		V(mo, 24, A(1640, -260), 38, "AFTER: the old leaf in the row, from the dark hall's south");
		V(mo, 25, A(1800, 60), -28, "AFTER: the old leaf in the row close");
		V(mo, 26, E(800, -1184), 0, "the eve: the hall 58 from its middle, after the break");
		V(mo, 27, E(0, -1225), 128, "the eve: the burst fire door from the hall 58 (Vadim's picture of 2026-12-22)");
		V(mo, 28, E(1480, -1280), 0, "the eve: room 70, the four columns, from Vadim's picture 4's spot");
		V(mo, 29, E(-608, 480), 90, "the eve: pod 113 close");
		V(mo, 30, E(-300, 640), 0, "the eve: pod 98 close");
		V(mo, 31, E(-900, 640), 180, "the eve: pod 115 close");
		V(mo, 32, E(600, -1180), 278, "the eve: the frame S down the hall's south arm, from the way in");
		if (tic == 20 + 70 * 32 + 60) Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);
	}
	// === MODE=30: the break with the fire door standing open as the leaf hangs, the leaf in doorway 3 (2026-12-22) ======
	void BreakOpen27(Actor mo)
	{
		// the company of the leaf: for each frame of the eve but S a hidden place beside each leaf's far side for an imp and a
		// demon (he 40 before the frame), and room before the frame for the demon as it comes out
		if (At())
		{
			static const int fr[] = { 147, 148, 149, 151, 153, 230, 145 };
			string s = "", none = "";
			for (int q = 0; q < 7; q++)
			{
				Line l = L(fr[q]);
				if (!l) { none = none .. fr[q] .. " (no line) "; continue; }
				PoseAt(mo, fr[q], 40);
				for (int k = 1; k <= 3; k++)
					for (int i = 0; i < 2; i++)
					{
						Line fa = hg.FarLine(k, AjarHinge.EVE);
						Vector2 p = Mouth(AjarHinge.FAR0 + 7 + k + 40) + Inward(AjarHinge.FAR0 + 7 + k + 40) * 200;
						let a = Actor.Spawn(AjarHinge.EveKind(i), (p.x, p.y, FloorAt(p)));
						bool hid = a && hg.HideAt(a, l, fa, mo);
						if (hid && k == 1 && i == 1) s = s .. String.Format("%d: (%.0f,%.0f) ", fr[q], a.pos.x - 2 * SHIFT, a.pos.y);
						if (!hid) none = none .. String.Format("%d leaf %d no place; ", fr[q], k);
						if (a && k == 1 && i == 1)
						{
							Vector2 o = Off(fr[q], a.radius + 48);
							a.SetOrigin((o.x, o.y, FloorAt(o)), false);
							bool was = mo.bSolid; mo.bSolid = false;
							if (!a.TestMobjLocation()) none = none .. String.Format("%d no room before it; ", fr[q]);
							mo.bSolid = was;
						}
						if (a) { a.ClearCounters(); a.Destroy(); }
					}
			}
			Check("companyHasAPlaceForEveryFrame", none == "", none .. "| a demon beside leaf 1: " .. s);
		}
		if (At()) { Check("noKnightBeforeTheBreak", !lv.breaker && lv.breakState == 0 && FireShut(2), Door166()); PoseT(mo, 2, -160, -1120, 0); PressUse(mo); }
		if (Seg(40) && tt == 39) Check("fireDoorOpen", OpenAt(E(-96, -1120)) >= 56, Door166());
		if (At()) { PoseAt(mo, EF + 3, 40); HangIn(door[8], EF + 3, mo); h.carried = null; }
		if (Seg(3) && tt == 2) Check("roarAtOnceBlowsWait", lv.breakState == Map27.B_WAIT && lv.roarAt - lv.doomOutAt <= 1 && !lv.blows && !F(Map27.S_E).door && EveDoorHolds() && !SeesBreaker(mo), BreakS());
		if (At()) PoseAt(mo, EF + 3, 300, true, 60);
		if (Seg(420)) { WatchBreak(mo); if (tt == 419) { Check("breakAfterTheDoorShuts", BreakInOrder() && lv.blowAt[0] - lv.doomOutAt > 60, BreakS()); Check("companyThroughDoorway3", CompanyWalked(), CompanyS()); } }
		if (At()) { Check("burstAtBothTimesLeafInD3", FireBurst(1) && FireBurst(2), Door166()); KillEveCompany(); }
		if (Seg(60) && tt == 59) { Check("breakerKilled", lv.breaker && lv.breaker.health <= 0, ""); Check("tenYearCorpsesD3", TenYearCorpses(), corpsesSaid); }
		if (tic == cur + 2) Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);
	}
	// the breaker in his straight sight through the open fire door (from the octagon's far side before it)
	bool SeesBreaker(Actor mo)
	{
		if (!lv.breaker) return false;
		Vector3 was = mo.pos;
		bool sees = false;
		static const double sx[] = { -140, -200, -300, -300, -400 };
		static const double sy[] = { -1120, -1150, -1120, -1000, -1200 };
		for (int i = 0; i < 5; i++) { mo.SetOrigin((E(sx[i], sy[i]), 0), false); if (mo.CheckSight(lv.breaker, SF_IGNOREVISIBILITY)) sees = true; }
		mo.SetOrigin(was, false);
		return sees;
	}
	// === MODE=31: a save and a load between the leaf's hanging and the burst (tools/smoke_MAP27_31.cfg) ================
	void BreakSave27(Actor mo)
	{
		if (Seg(60)) { }
		if (At()) { PoseT(mo, 2, 1500, 128, 0); HangIn(door[10], ROW_E + 2, mo); h.carried = null; }
		if (Seg(300))
		{
			WatchBreak(mo);
			if (tt % 10 == 0 && tt < 120) Info(String.Format("%d after the leaf; ", tt) .. BreakS());
			if (tt == 299) { Check("breakInOrderSaved", BreakInOrder() && FireBurst(1) && FireBurst(2), BreakS()); Check("companySaved", CompanyWalked(), CompanyS()); }
		}
		if (tic == cur + 2) Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);
	}
	// === MODE=38: id's secrets and the still house (tools/smoke_MAP27_38.cfg) =========================================
	// a point in each of the thirteen (id's 5, 12, 26, 34, 49, 111, 112, 114, 116, 120, 121, 122, 180), MAP10's numbers
	static const double secAt[] = { 1472, 2244, 956, 1792, 2080, 1472, 1412, 1344, 892, 1248, -608, 312, -268, 640, -608, 584, -948, 640,
		-1824, 1172, -1824, 1204, -1824, 1248, -1856, -1696 };
	const SEC_N = 13; const SEC_CLOSET = 4; const SEC_ARCH = 8;
	bool inArch, secFlagA, secFlagB;
	string secStood;
	Sector SecretNo(int k) { return level.PointInSector(A(secAt[2 * k], secAt[2 * k + 1])); }
	int SecFound(Actor mo) { return level.found_secrets == mo.player.secretcount ? level.found_secrets : -1; }
	int, int, int SecState()     // of the thirteen: held back, secret, marked as once secret (the automap's)
	{
		int held, sec, was;
		for (int k = 0; k < SEC_N; k++) { Sector s = SecretNo(k); if (lv.HeldSecret(s)) held++; if (s.isSecret()) sec++; if (s.wasSecret()) was++; }
		return held, sec, was;
	}
	string SecStr(Actor mo)
	{
		int held, sec, was;
		[held, sec, was] = SecState();
		int all = 0;
		for (int i = 0; i < level.sectors.Size(); i++) if (level.sectors[i].isSecret()) all++;
		return String.Format("found %d (the player's %d) of %d; of the thirteen held back %d, secret %d, once secret %d; secret in the level %d; the house still %d; ", level.found_secrets, mo.player.secretcount, level.total_secrets, held, sec, was, all, Map27.StillHouse()) .. Where(mo);
	}
	bool SecIs(Actor mo, bool still, int found, int left)      // left: how many of the thirteen are yet to be found
	{
		int held, sec, was;
		[held, sec, was] = SecState();
		return Map27.StillHouse() == still && SecFound(mo) == found && level.total_secrets == 18 && held == (still ? SEC_N : 0) && sec == (still ? 0 : left) && was == (still ? 0 : SEC_N);
	}
	void SecPose(Actor mo, int k) { PoseT(mo, 1, secAt[2 * k], secAt[2 * k + 1], 180); }
	// each of the thirteen stood in for 4 tics, from step tic t0; true at the end
	bool SecRound(Actor mo, int t0)
	{
		int t = stT - t0;
		if (t < 0 || t > 4 * SEC_N) return false;
		if (t == 0) secStood = "";
		if (t % 4 == 0 && t < 4 * SEC_N) SecPose(mo, t / 4);
		if (t % 4 == 3) secStood = secStood .. String.Format("%d%s ", mo.CurSector.Index(), mo.CurSector == SecretNo(t / 4) && mo.pos.z <= mo.floorz ? "" : " NOT IN IT");
		return t == 4 * SEC_N;
	}
	void SecWalkIn(Actor mo) { inArch = false; PoseT(mo, 1, -860, 640, 180); Path("-948,640;-1030,640", 1); }
	void SecBreak(Actor mo) { PoseT(mo, 2, 1500, 128, 0); HangIn(door[10], ROW_E + 2, mo); h.carried = null; }
	void StillSecrets27(Actor mo)
	{
		if (tic == 1) { st = 1; stT = -1; }
		sn = 0;
		Sector arch = SecretNo(SEC_ARCH), pod = level.PointInSector(A(-1030, 640));
		if (mo.CurSector == arch) inArch = true;
		if (S())
		{
			if (stT == 0) Check("stillHoldsTheThirteenBack", SecIs(mo, true, 0, 0) && secretsAfter == 5 && secretsHeld == 13, SecStr(mo));
			if (stT == 1) SecWalkIn(mo);
			if (stT == 60) { StopPath(); Check("stillPodWalkedIntoNoSecret", inArch && mo.CurSector == pod && SecIs(mo, true, 0, 0), SecStr(mo)); Next(); }
		}
		if (S() && SecRound(mo, 0))
		{
			Check("stillNoneOfThemCounts", secStood.IndexOf("NOT") < 0 && SecIs(mo, true, 0, 0), "stood in " .. secStood .. "; " .. SecStr(mo));
			CVar.FindCVar("ajar_flipsave").SetInt(1);
			Next();
		}
		if (S())
		{
			int ph = CVar.FindCVar("ajar_flipphase").GetInt();
			if (ph == 1 && !secFlagA) { secFlagA = true; stT = 0; SecBreak(mo); }
			if (ph == 1 && stT == 5) SecPose(mo, SEC_ARCH);
			if (ph == 1 && stT == 10) { Check("sinceTheSaveDoomOutAndOneFound", SecIs(mo, false, 1, 12), SecStr(mo)); CVar.FindCVar("ajar_flipload").SetInt(1); }
			if (ph == 2)
			{
				Check("stillAfterALoad", !secFlagA && SecIs(mo, true, 0, 0), SecStr(mo));
				Next();
			}
		}
		if (S())
		{
			if (stT == 0) SecWalkIn(mo);
			if (stT == 60) { StopPath(); Check("stillAfterALoadNoSecret", inArch && mo.CurSector == pod && SecIs(mo, true, 0, 0), SecStr(mo)); }
			if (stT == 61) SecBreak(mo);
			if (stT == 64)
			{
				Check("doomOutTheThirteenAreSecretsAgain", SecIs(mo, false, 0, 13), SecStr(mo));
				Map27.CeilTo(arch, 128);      // (id's lift door of the pod, opened)
				SecWalkIn(mo);
			}
			if (stT == 124) { StopPath(); Check("doomOutThePodCounts", inArch && mo.CurSector == pod && SecIs(mo, false, 1, 12), SecStr(mo)); inArch = false; }
			if (stT == 126) SecWalkIn(mo);
			if (stT == 186) { StopPath(); Check("doomOutThePodCountsOnce", inArch && mo.CurSector == pod && SecIs(mo, false, 1, 12), SecStr(mo)); CVar.FindCVar("ajar_flipsave").SetInt(1); Next(); }
		}
		if (S())
		{
			int ph = CVar.FindCVar("ajar_flipphase").GetInt();
			if (ph == 3 && !secFlagB) { secFlagB = true; stT = 0; SecPose(mo, SEC_CLOSET); }
			if (ph == 3 && stT == 5) { Check("sinceTheSaveAnotherFound", SecIs(mo, false, 2, 11), SecStr(mo)); CVar.FindCVar("ajar_flipload").SetInt(1); }
			if (ph == 4)
			{
				Check("foundStaysFoundAfterALoad", !secFlagB && SecIs(mo, false, 1, 12) && !arch.isSecret() && SecretNo(SEC_CLOSET).isSecret(), SecStr(mo));
				Next();
			}
		}
		if (S())
		{
			if (stT == 0) SecPose(mo, SEC_ARCH);
			if (stT == 5) Check("foundCountsNoMoreAfterALoad", mo.CurSector == arch && SecIs(mo, false, 1, 12), SecStr(mo));
			if (SecRound(mo, 6))
			{
				Check("eachOfThemCountsOnce", secStood.IndexOf("NOT") < 0 && SecIs(mo, false, 13, 0), "stood in " .. secStood .. "; " .. SecStr(mo));
				Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);
				CVar.FindCVar("ajar_done").SetInt(1);
				Next();
			}
		}
		stT++;
	}

	// === MODE=35: BLUE's rack (rack27.zs): The Chasm's ledges AFTER on foot, back with a door 64 wide in hand; what the rack and
	// BLUE's frame refuse; the found door's doorway and a wide door =====================================================
	// the blue lamp by the passage's mouth in the gatehouse AFTER (map_vacant.gatehouse): its glass in clear sight from
	// every point of his walk between the far sides of the gate's old leaves; it takes nothing of the mouth (y -832..-704)
	void LampByTheMouth(Actor mo)
	{
		let li = ThinkerIterator.Create("AjarOwnLamp");
		AjarOwnLamp a, m;
		int inGate = 0, eve = 0;
		while (a = AjarOwnLamp(li.Next()))
		{
			if (TimeOf(a) == AjarHinge.EVE) eve++;
			if (AjarHinge.InGatehouse(a.pos.xy, AjarHinge.AFTER)) { inGate++; m = a; }
		}
		Check("oneLampInTheGatehouseAfterOnly", inGate == 1 && eve == 0, String.Format("in the gatehouse AFTER %d, on the eve %d", inGate, eve));
		if (!m) return;
		int seen = 0, all = 0;
		string off = "";
		Vector3 g = m.GlassAt();
		for (int x = -880; x <= -840; x += 20)
			for (int y = -960; y >= -1216; y -= 32)
			{
				Vector2 p = K(x, y, 1);
				all++;
				mo.SetOrigin((p, FloorAt(p)), false);
				Vector3 d = g - (p, mo.pos.z + 41);
				FLineTraceData ld;
				bool hit = mo.LineTrace(VectorAngle(d.x, d.y), d.Length() - 8, -VectorAngle(d.xy.Length(), d.z), TRF_THRUACTORS, 41, 0, 0, ld);
				if (!hit) seen++; else off = off .. String.Format("(%d,%d) ", x, y);
			}
		Check("lampSeenFromTheWalkBetweenTheOldLeaves", seen == all, String.Format("from %d of %d points; hidden from %s", seen, all, off == "" ? "none" : off));
		Vector2 q = g.xy - K(0, 0, 1);
		Check("lampClearOfTheMouth", !m.bSolid && q.y - 7 >= -704, String.Format("its glass at (%.0f,%.0f), the mouth ends at y -704", q.x, q.y));
	}
	void Rack27(Actor mo)
	{
		let rk = AjarOwnRack.Get();
		if (Seg(5)) { }
		if (At()) LampByTheMouth(mo);
		if (At()) { blue = SrDoor(); PoseK(mo, 1, -860, GateFrontY(8), 90); }
		GoK("afterLedgesOut", GateToCorridor(8) .. ";" .. Ledge(), 1, 1100, -2944, 448);
		if (At()) { h.said = ""; PoseFront(mo, blue, 48); PressUse(mo); }
		if (At()) Check("blueTakenByUse", h.carried == blue && !rk.door && hg.DoorWide(blue) == 64, SaidNow() .. "; " .. DoorS(blue));
		if (At()) PoseK(mo, 1, -2944, 448, 180);
		GoK("afterLedgesBackWithBlue", LedgeBack() .. ";" .. CorridorToGate(8), 1, 1100, -860, GateFrontY(8));
		if (At()) Check("blueStillInHand", h.carried == blue && AjarHinge.InGatehouse(mo.pos.xy, AjarHinge.AFTER), DoorS(blue) .. "; " .. Where(mo));
		// BLUE at other frames: refused, nothing swapped: the brass frame of the plain way, the row, the far doorway, a frame of
		// its own width (the ten-year door's)
		static const int fr[] = { 230, 147, 145, 121 };
		for (int k = 0; k < 4; k++)
		{
			if (At()) { h.said = ""; UseAt(mo, fr[k], 32); }
			if (At()) Check("blueRefusedAt" .. fr[k], h.carried == blue && !blue.frame && h.said == AjarOwnRack.OWN_SAYS, SaidNow());
		}
		// put back on its rack, by a real USE at the empty rack
		if (At()) { h.said = ""; PoseFront(mo, rk, 48); PressUse(mo); }
		if (At()) Check("bluePutBack", !h.carried && rk.door == blue && rk.puts == 1 && !blue.bInvisible, SaidNow() .. "; " .. DoorS(blue));
		// another door in hand, BLUE on the rack and off it: refused
		if (At()) { Carry(flip); h.said = ""; PoseFront(mo, blue, 48); PressUse(mo); }
		if (At()) Check("rackRefusesAnotherDoor", h.carried == flip && rk.door == blue && rk.refusals == 1 && h.said == String.Format(AjarOwnRack.RACK_SAYS, flip.Label()), SaidNow());
		if (At()) { Carry(blue); Carry(found); h.said = ""; }
		if (Seg(2) && tt == 1) { PoseFront(mo, rk, 48); PressUse(mo); }
		if (At()) Check("emptyRackRefusesAnotherDoor", h.carried == found && !rk.door && rk.refusals == 2 && h.said == String.Format(AjarOwnRack.RACK_SAYS, found.Label()), SaidNow());
		// the brass frame takes no other door
		if (At()) { h.said = ""; UseAt(mo, SB, 32); }
		if (At()) Check("ownFrameRefusesAnotherDoor", h.carried == found && !F(SB).door && h.said != "", SaidNow());
		// the found door hung on the eve: its doorway stops a wide door from either side, a narrow one passes
		if (At()) { h.UseFrame(F(FD_E), mo); h.carried = null; Carry(flip); }
		Stopped(mo, "foundDoorwayStopsAWideDoor", FD_E);
		if (At()) Check("foundDoorwaySaysSo", h.carried == flip && hg.narrowSays == 1 && Said("too wide for this frame"), SaidNow());
		Stopped(mo, "foundFarSideStopsAWideDoor", FX_E);
		if (At()) Check("foundFarSideSaysSo", h.carried == flip && hg.narrowSays == 2 && Said("too wide for this frame"), SaidNow());
		Stopped(mo, "foundOldSelfStopsAWideDoor", FD_A);
		if (At()) Check("foundOldSelfSaysSo", h.carried == flip && hg.narrowSays == 3, SaidNow());
		if (At()) { flip.carried = false; h.carried = blue; }
		Walk(mo, "blueByTheFoundDoorway", FD_A, FX_A, 30);
		if (At()) Check("nothingSaidOfANarrowOne", h.carried == blue && hg.narrowSays == 3, SaidNow());
		if (tic == cur + 2) Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);
		if (tic == cur + 4) CVar.FindCVar("ajar_done").SetInt(1);
	}
	// === MODE=36: views of part 2 =======================================================================================
	bool lampSeen;
	void PartTwoViews27(Actor mo)
	{
		if (Before(0))
		{
			// where the lamp on the rack is first seen from, the plain way's points AFTER in the gatehouse and out of it
			let li = ThinkerIterator.Create("AjarOwnLamp");
			AjarOwnLamp a;
			while (a = AjarOwnLamp(li.Next())) if (a.args[0] == 0)
			{
				static const double px[] = { -520, -520, -520, -700, -700, -860, -860, -860, -860, -940, -1000, -1060, -1110, -1170, -1300, -1476 };
				static const double py[] = { -768, -960, -1216, -768, -960, -700, -768, -960, -1216, -768, -768, -772, -772, -772, -772, -772 };
				for (int i = 0; i < 16; i++)
				{
					Vector2 p = K(px[i], py[i], 1);
					double z = FloorAt(p) + 41;
					Vector3 d = level.Vec3Diff((p, z), (a.pos.xy, a.pos.z + 13));
					FLineTraceData ld;
					mo.SetOrigin((p, FloorAt(p)), false);
					bool hit = mo.LineTrace(VectorAngle(d.x, d.y), d.Length() - 4, -VectorAngle(d.xy.Length(), d.z), TRF_THRUACTORS, 41, 0, 0, ld);
					Info(String.Format("the rack's light from (%.0f,%.0f): %s at %.0f of %.0f", px[i], py[i], hit ? "hidden" : "SEEN", ld.Distance, d.Length()));
				}
			}
		}
		V(mo, 0, K(-2920, 400, 1), 100, "AFTER: BLUE on its rack, from the platform's south");
		V(mo, 1, K(-2872, 412, 1), 124, "AFTER: BLUE on its rack and the lamp on its head", -22);
		V(mo, 2, K(-2990, 452, 1), 20, "AFTER: the rack from the way in");
		V(mo, 3, K(-860, -960, 1), 98, "AFTER: the lamp by the passage's mouth, from before S's old leaf");
		V(mo, 4, K(-860, -1200, 1), 95, "AFTER: the lamp by the passage's mouth, from the walk's far end");
		V(mo, 5, K(-1000, -768, 1), VectorAngle(-2934 + 1000, 504 + 768), "AFTER: from the passage toward the rack");
		V(mo, 6, K(-1110, -772, 1), VectorAngle(-2934 + 1110, 504 + 772), "AFTER: corridor 50, toward the rack");
		V(mo, 7, K(-1200, -772, 1), VectorAngle(-2934 + 1200, 504 + 772), "AFTER: the ledges' first step, toward the rack");
		V(mo, 8, A(2448, -330), 90, "AFTER: the secret night room, its brass frame empty");
		V(mo, 9, A(2420, -270), 78, "AFTER: the frame and its lamp, close", -30);
		V(mo, 10, A(2160, -420), VectorAngle(-176, -44), "AFTER: the pocket's side of the wall");
		V(mo, 11, A(1840, -464), 0, "AFTER: the bricked-up mouth");
		V(mo, 12, E(1840, -464), 0, "the eve: the bricked-up mouth, its mortar fresh");
		for (int k = 0; k < 2; k++)            // the still house's things, and the same places once Doom is out
		{
			int n = 13 + 9 * k;
			string w = k ? "AFTER, Doom out: " : "AFTER, still: ";
			if (k && Before(n - 1)) { Pose(mo, XOf(E(1500, 400)), 400, 0); HangIn(door[8], EF + 3, mo); h.carried = null; }
			if (k && tic > 20 + 70 * n) KillNear(mo, mo.pos.xy, 700);
			V(mo, n, A(-280, -1040), 150, w .. "the octagon, its palms");
			V(mo, n + 1, A(-740, -430), 118, w .. "the octagon's benches");
			V(mo, n + 2, A(-608, 400), 270, w .. "the round hall, the finds' table in its pod");
			V(mo, n + 3, A(-608, 480), 90, w .. "the round hall, the pod with the skull pillar and the firestick");
			V(mo, n + 4, A(-270, 640), 0, w .. "the round hall, the pod with the lamp and the firestick");
			V(mo, n + 5, A(-640, 1840), -40, w .. "corridor 123, the notice board");
			V(mo, n + 6, A(-1180, 2130), 150, w .. "room 134, the porter's desk");
			V(mo, n + 7, A(-300, -1190), 14, w .. "the fire door's card");
		}
		V(mo, 30, E(-280, -1040), 150, "the eve: the octagon, its palms");
		V(mo, 31, E(-1180, 2130), 150, "the eve: room 134, the porter's desk");
		V(mo, 32, K(-2788, -516, 1), VectorAngle(-2934 + 2788, 504 + 516), "AFTER: the south ledge, the rack's light first in sight");
		V(mo, 33, K(-2936, -300, 1), 90, "AFTER: the ledge's west turn, the rack's light");
		if (tic == 20 + 70 * 34) CVar.FindCVar("ajar_done").SetInt(1);
	}
	// === MODE=37: the mastermind brings the wall down (the picture held at the moments that count) =====================
	int volleyStep;
	void VolleyViews27(Actor mo)
	{
		if (tic == 30) { Pose(mo, XOf(E(1000, 500)), 500, 0); mo.bInvulnerable = true; Arrange(1, 2, 0); }
		if (tic == 440) KillEveCompany();
		if (tic == 460) { Pose(mo, XOf(E(1300, -240)), -240, 0); Arrange(1, 2, 3); }
		if (heldAt)
		{
			if (tic == heldAt + 25) { heldAt = 0; level.SetFrozen(false); }
			return;
		}
		int m = 0;
		if (volleyStep == 0 && hg.gatePhase == AjarHinge.G_WALL) m = 1;
		else if (volleyStep == 1 && hg.wallFireAt && level.maptime >= hg.wallFireAt + AjarHinge.WALL_AIM + 6) m = 2;
		else if (volleyStep == 2 && hg.wallFireAt && level.maptime >= hg.wallFireAt + AjarHinge.WALL_AIM + 24) m = 3;
		else if (volleyStep == 3 && hg.burstAt && level.maptime >= hg.burstAt + 4) m = 4;
		else if (volleyStep == 4 && level.maptime >= hg.burstAt + 40) m = 5;
		else if (volleyStep == 5) { CVar.FindCVar("ajar_done").SetInt(1); return; }
		if (!m) return;
		volleyStep = m;
		heldAt = tic;
		level.SetFrozen(true);
		Info(String.Format("volley view %d at t=%d: ", m, level.maptime) .. TenantStr());
	}
	// === MODE=32, 33: the break's and the company's views (the cfgs take a shot every 3 tics) =========================
	int heldAt;
	void BreakViews27(Actor mo, bool close)
	{
		V(mo, 0, E(-330, -1180), 14, "the eve: the fire door shut, its card, from the octagon");
		V(mo, 1, E(60, -1160), 200, "the eve: the fire door shut, its card, from the hall 58");
		if (Before(2)) { PoseAt(mo, EF + 3, 72, false); HangIn(door[8], EF + 3, mo); h.carried = null; }
		if (tic == 20 + 70 * 2) { PoseAt(mo, EF + 3, 72, false); Vector2 d = E(-104, -1120) - mo.pos.xy; mo.angle = VectorAngle(d.x, d.y); Info("view: the fire door from doorway 3's place " .. Where(mo) .. String.Format(" at %d; the leaf hangs since %d", level.maptime, lv.doomOutAt)); }
		if (close && tic == 20 + 70 * 2 + 1) PoseT(mo, 2, -440, -1150, 5);
		// (the picture held at the first blow and at the burst: a slow renderer draws none of their few tics)
		if (level.maptime == lv.blowAt[0] + 5 && lv.blows == 1 || lv.burstAt && level.maptime == lv.burstAt + 5) { heldAt = tic; level.SetFrozen(true); }
		if (heldAt && tic == heldAt + 25) { heldAt = 0; level.SetFrozen(false); }
		V(mo, 8, E(-330, -1130), 28, "the eve: the wreck, close, the tears", 14);
		V(mo, 9, E(-246, -1150), 90, "the eve: the wreck, above the big half", 38);
		V(mo, 10, A(-420, -1160), 11, "AFTER: the wreck, its light, from the octagon");
		V(mo, 11, A(-330, -1130), 28, "AFTER: the wreck, close", 14);
		V(mo, 12, A(-330, -1180), 14, "AFTER: the card and the burst door");
		if (tic == 20 + 70 * 13) Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);
	}
	void CompanyViews27(Actor mo)
	{
		if (tic == 60) { PoseT(mo, 2, 1740, 90, 8); HangIn(door[10], ROW_E + 1, mo); h.carried = null; Info(String.Format("the leaf hangs at %d", level.maptime)); }
		if (tic == 400)
		{
			int n = 0;
			let it = level.CreateActorIterator(Map27.EVE_COMPANY);
			Actor a;
			while (a = it.Next()) { a.bDormant = false; a.DamageMobj(null, null, 100000, 'None'); n++; }
			Info(String.Format("the six killed on the eve: %d", n));
		}
		if (tic == 420)
		{
			// fresh ones beside them AFTER
			static const string kind[] = { "DoomImp", "Demon", "Cacodemon", "HellKnight" };
			KillNear(mo, A(760, -1400), 800);
			static const double kx[] = { 660, 640, 765, 560 };
			static const double ky[] = { -1330, -1180, -1625, -1260 };
			for (int i = 0; i < 4; i++) { let a = Actor.Spawn(kind[i], (A(kx[i], ky[i]), 0)); if (a) { a.SetZ(a.floorz); a.ClearCounters(); a.DamageMobj(null, null, 100000, 'None'); } }
		}
		V(mo, 8, A(620, -1200), 290, "AFTER: hall 58's south arm (on the way there)", 8);
		V(mo, 9, A(620, -1200), 290, "AFTER: hall 58's south arm, killed on the eve, some fresh beside them", 8);
		V(mo, 10, A(860, -1560), 235, "AFTER: toward the frame S's light", 8);
		if (tic == 20 + 70 * 11) Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);
	}
	// === MODE=27: the ten-year door's second look ====================================================================
	void TenViews27(Actor mo)
	{
		name aged = 'AJEY';
		AjarDoor tw = ten.Twin();
		V(mo, 0, ten.pos.xy + (0, 80), 270, "AFTER: the ten-year door leaning, close");
		if (tic == 20 + 70 * 0 + 2) Check("tenViewLeaningAged", ten.Aged() && !ten.frame && ten.sprite == Actor.GetSpriteIndex(aged), DoorS(ten));
		if (Before(1)) { h.carried = null; Carry(ten); Info("in hand: " .. DoorS(h.carried)); }
		V(mo, 1, Off(TEN_A, 160), InAngle(TEN_A) + 180, "AFTER: the ten-year door in hand by its empty frame (the status bar)");
		if (tic == 20 + 70 * 1 + 2) Check("tenViewInHandAged", h.carried == ten && ten.TenYearHand() == "AJEYA0", ten.TenYearHand());
		if (Before(2)) { h.UseFrame(F(TEN_A), mo); Info("hung: " .. DoorS(ten) .. "; twin " .. (tw ? DoorS(tw) : "none")); }
		V(mo, 2, Off(TEN_A, 128), InAngle(TEN_A) + 180, "AFTER: the ten-year door hung in its frame, open onto the eve");
		if (tic == 20 + 70 * 2 + 2) Check("tenViewHungAged", ten.frame == F(TEN_A) && tw && tw.frame == F(TEN_E) && ten.sprite == Actor.GetSpriteIndex(aged)
			&& tw.sprite == Actor.GetSpriteIndex(aged) && ten.BackTex() == "AJDE11" && !ten.bInvisible && !tw.bInvisible, DoorS(ten) .. "; twin " .. (tw ? DoorS(tw) : "none"));
		V(mo, 3, Off(TEN_A, 96, -72), InAngle(TEN_A) + 180 - 30, "AFTER: the hung leaf from one side");
		V(mo, 4, Off(TEN_A, 96, 72), InAngle(TEN_A) + 180 + 30, "AFTER: the hung leaf from the other side");
		V(mo, 5, Off(TEN_E, 128), InAngle(TEN_E) + 180, "the eve: the door's other leaf in the frame's twin, open onto AFTER");
		V(mo, 6, Off(TEN_E, 96, -72), InAngle(TEN_E) + 180 - 30, "the eve: the leaf from one side");
		V(mo, 7, Off(TEN_E, 96, 72), InAngle(TEN_E) + 180 + 30, "the eve: the leaf from the other side");
		if (tic == 20 + 70 * 7 + 20) Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);
	}

	// the secret night room (tools/map_vacant.py secret_room): its brass frame, its door, its box
	const SB = 193;
	AjarDoor blue;
	int narrowBefore;
	bool InSR(Vector2 p) { p -= (SHIFT, 0); return p.x > 2320 && p.x < 2640 && p.y > -368 && p.y < -112; }
	bool InSRPassage(Vector2 p) { p -= (SHIFT, 0); return p.x > 2528 && p.x < 2592 && p.y > -448 && p.y < -368; }
	AjarDoor SrDoor()
	{
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next())) if (d.args[1] == 2 && !d.IsOld()) return d;
		return null;
	}
	int SrSecrets()
	{
		int n = 0;
		for (int i = 0; i < level.sectors.Size(); i++)
		{
			Sector s = level.sectors[i];
			if ((InSR(s.centerspot) || InSRPassage(s.centerspot)) && s.isSecret()) n++;
		}
		return n;
	}
	// the lever's two pictures: live (special 130) on the eve, dead AFTER
	bool LeverAfterDead()
	{
		Line lev = Lever();
		if (!lev || when.TimeOf(lev.v1.p) != AjarHinge.EVE) return false;
		Vector2 m = (lev.v1.p + lev.v2.p) / 2 - (SHIFT, 0);
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (((l.v1.p + l.v2.p) / 2 - m).Length() < 1) return l.special == 0;
		}
		return false;
	}
	string LeverLines()
	{
		Line lev = Lever();
		if (!lev) return "no lever";
		Vector2 m = (lev.v1.p + lev.v2.p) / 2;
		string s = String.Format("the lever: line %d at (%.0f,%.0f) %s, special %d", lev.Index(), m.x, m.y, TimeName(when.TimeOf(lev.v1.p)), lev.special);
		m -= (SHIFT, 0);
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (((l.v1.p + l.v2.p) / 2 - m).Length() < 1) s = s .. String.Format("; AFTER line %d special %d", l.Index(), l.special);
		}
		return s;
	}
	AjarDoor tenKeep;
	bool swap4, swap3a, swap3b;
	// the found door and the ten-year door: where each is
	int Places(AjarDoor d)
	{
		int n = h.carried == d ? 1 : 0;
		let it = ThinkerIterator.Create("AjarFrame");
		AjarFrame f;
		while (f = AjarFrame(it.Next())) if (f.door == d) n++;
		return n;
	}
	int OldSelves(AjarDoor d)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor e;
		while (e = AjarDoor(it.Next())) if (e.IsOld() && e.oldOf == d) n++;
		return n;
	}
	// what is incoherent about them, or "": a door in no place or two, a frame not holding its door, the found door's
	// old self AFTER other than exactly while the found door hangs on the eve
	string Incoherent()
	{
		string bad = "";
		if (Places(found) != 1) bad = bad .. String.Format(" the found door in %d places;", Places(found));
		if (Places(ten) != 1) bad = bad .. String.Format(" the ten-year door in %d places;", Places(ten));
		if (found.frame && found.frame.door != found) bad = bad .. " the found door's frame does not hold it;";
		if (ten.frame && ten.frame.door != ten) bad = bad .. " the ten-year door's frame does not hold it;";
		if (h.carried == found && found.frame) bad = bad .. " the found door in hand and hung;";
		if (h.carried == ten && ten.frame) bad = bad .. " the ten-year door in hand and hung;";
		AjarDoor o = F(FD_A).door;
		bool oldThere = o && o.IsOld() && o.oldOf == found;
		bool onEve = found.frame == F(FD_E);
		if (oldThere != onEve) bad = bad .. String.Format(" the found door's old self AFTER %s while the found door %s on the eve;", oldThere ? "there" : "missing", onEve ? "hangs" : "does not hang");
		if (OldSelves(found) != (onEve ? 1 : 0)) bad = bad .. String.Format(" %d old selves of the found door;", OldSelves(found));
		if (OldSelves(ten)) bad = bad .. String.Format(" %d old selves of the ten-year door;", OldSelves(ten));
		return bad;
	}
	string FoundState()
	{
		return "in hand " .. (h.carried ? h.carried.Label() : "nothing") .. "; " .. DoorS(found) .. "; ten-year " .. DoorS(ten) .. "; found frame AFTER holds " .. DoorS(F(FD_A).door)
			.. ", on the eve " .. DoorS(F(FD_E).door) .. "; " .. Line_(FD_A) .. "; " .. Line_(FD_E);
	}

	// === MODE=8: the plain way out after the secret's moves ========================================================
	void PlainAfterSecret(Actor mo)
	{
		if (At()) { Carry(found); h.UseFrame(F(FD_E), mo); h.carried = null; Line lev = Lever(); if (lev) lev.Activate(mo, 0, SPAC_Use); }
		if (Seg(120) && tt == 119)
			Check("foundAndLeverDone", found.frame == F(FD_E) && F(FD_A).door && F(FD_A).door.oldOf == found && Gate() && Opening(Gate()) >= 90, DoorS(found) .. String.Format("; gate open %.0f", Opening(Gate())));
		// the model's layout at the end of MODE 1 (by script): door 3 in doorway 1, The Chasm's in doorway 3, the Flip in
		// the far doorway onto the hall (hung twice), the night room's in the bare doorway
		if (At())
		{
			HangIn(door[CH], EF + 3, mo); h.carried = null;
			HangIn(door[4], BR_E, mo); h.carried = null;           // (out of doorway 1)
			HangIn(flip, DK_E, mo); h.carried = null;
			HangIn(flip, DK_E, mo); h.carried = null;              // (hung again: onto PINK)
			HangIn(door[3], EF + 1, mo); h.carried = null;
		}
		if (At())
		{
			AjarDoor o = F(BR_A).door;
			Check("plainLayoutBuilt", !h.carried && door[3].frame == F(EF + 1) && door[CH].frame == F(EF + 3) && flip.frame == F(DK_E) && AjarHinge.FlipSide(flip) == 2 && door[4].frame == F(BR_E), Mouths() .. "; " .. FlipS());
			Check("wayOutBuiltAfterSecret", o && o.IsOld() && o.oldOf == door[4] && h.wayOutBuilt && AllExit(AjarHinge.AFTER) && found.frame == F(FD_E) && Opening(Gate()) >= 90, DoorS(o) .. "; " .. Mouths());
		}
		// AFTER from the start: out with the cards (given: MODE 1 takes them where id put them), into the brass frame's mouth
		if (At()) PoseT(mo, 1, -1312, 2080, 0);
		OutWithTheCards(mo, "8", 1);
		if (At()) Path("-2096,-488;-1900,-488", 1);
		if (Seg(200) && tt == 199) Check("intoTheBrassFrameEndsTheLevel", false, Where(mo) .. "; " .. Mouths());
	}

	// === MODE=9: views ============================================================================================
	void V(Actor mo, int n, Vector2 p, double ang, string what, double pitch = 0)
	{
		if (tic == 20 + 70 * n - 1) Console.MidPrint(smallfont, "");      // (no door's words left on a shot)
		if (tic == 20 + 70 * n) { Pose(mo, p.x, p.y, ang, pitch); Info(String.Format("view %d: %s; %s", n, what, Where(mo))); }
	}
	bool Before(int n) { return tic == 20 + 70 * n - 5; }
	// id's held monsters out of a shot: each within r of the line of sight from p to q moved aside, square to it, to a
	// place where it fits (else left)
	void KillNear(Actor mo, Vector2 p, double r)
	{
		ThinkerIterator it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
			if (a.bIsMonster && a.health > 0 && (a.pos.xy - p).Length() < r) { Info("killed by script: " .. a.GetClassName() .. " " .. Where(a)); a.bDormant = false; a.DamageMobj(mo, mo, a.health + 100, 'None'); }     // (held: dormant, which takes no damage)
	}
	void Aside(Vector2 p, Vector2 q, double r)
	{
		Vector2 d = q - p;
		double len = d.Length();
		Vector2 u = d / len, n = (-u.y, u.x);
		for (int i = 0; i < held.Size(); i++)
		{
			Actor a = held[i];
			if (!a || a.health <= 0) continue;
			Vector2 w = a.pos.xy - p;
			double along = w dot u, off = w dot n;
			if (along < 0 || along > len || abs(off) > r + a.radius) continue;
			Vector3 was = a.pos;
			bool moved = false;
			for (int k = 0; k < 6 && !moved; k++)
			{
				double side = (k % 2 ? -1 : 1) * (r + a.radius + 16 + 48 * (k / 2));
				Vector2 to = p + u * along + n * side;
				a.SetOrigin((to.x, to.y, a.floorz), false);
				a.SetZ(a.CurSector.floorplane.ZAtPoint(to));
				if (a.TestMobjLocation() && a.CurSector.floorplane.ZAtPoint(to) - was.z < 25) moved = true;
				else a.SetOrigin(was, false);
			}
			if (!moved) a.bInvisible = true;          // (no room aside: out of the shots)
			Info(String.Format("aside for the shot: %s from (%.0f,%.0f) %s", a.GetClassName(), was.x, was.y, moved ? String.Format("to (%.0f,%.0f)", a.pos.x, a.pos.y) : "not moved: hidden"));
		}
	}
	void Views27(Actor mo)
	{
		V(mo, 0, A(-1312, 2080), 0, "AFTER: the start (id's), facing east");
		V(mo, 1, A(-1300, 2180), 270, "AFTER: the start room's south wall: the ten-year frame, the ten-year door leaning beside it");
		V(mo, 2, E(-1300, 2180), 270, "the eve: the same wall, the ten-year frame's twin");
		V(mo, 3, Off(EF + 1, 200), InAngle(EF + 1) + 180, "the eve: doorway 1, the night room's door (VIOLET) hung in it, from the yard");
		V(mo, 4, E(544, 72), 270, "the eve: doorway 2's place, walled (the yard's south wall), from the yard");
		V(mo, 5, Off(EF + 3, 160), InAngle(EF + 3) + 180, "the eve: doorway 3 empty (a wall), from the octagon");
		if (Before(6)) Aside(Off(AF + 1, 200), Off(AF + 1, 0), 64);
		V(mo, 6, Off(AF + 1, 200), InAngle(AF + 1) + 180, "AFTER: doorway 1, the night room's door's old self (id's door wearing BIGDOOR6), from the yard (id's monsters in the way moved aside)");
		if (Before(7)) Aside(A(544, 72), A(544, -128), 64);
		V(mo, 7, A(544, 72), 270, "AFTER: doorway 2's place, walled (the yard's south wall), from the yard");
		V(mo, 8, Off(AF + 3, 160), InAngle(AF + 3) + 180, "AFTER: doorway 3 sealed, from the octagon");
		V(mo, 9, E(-1560, -864), 0, "the eve: the Flip (GREEN and PINK) leaning in XA, from door 148's arch");
		V(mo, 10, Off(EX + 1, 64), InAngle(EX + 1), "the eve: the store from doorway 1's far side (where door 2 leaned before the Flip)");
		V(mo, 11, E(300, -640), 176, "the eve: the gate's left leaf leaning in the study, through door 69's arch");
		V(mo, 12, K(-3200, 448, 2), 0, "the eve: door 3 (YELLOW) and the gate's right leaf leaning on The Chasm's platform 31");
		V(mo, 13, E(-1632, -776), 90, "the eve: from 151 north through door 152's arch: the passage");
		V(mo, 14, E(-1632, -648), 180, "the eve: the passage west toward the night room");
		V(mo, 15, E(-2096, -600), 90, "the eve: into the night room through its south wall");
		V(mo, 16, E(-2240, -488), 0, "the eve: the night room, bare and lit: the bare doorway in its east end");
		V(mo, 17, E(-2000, -488), 180, "the eve: the night room's west end: the night room's door's far side in VIOLET's surround");
		V(mo, 18, A(-2240, -488), 0, "AFTER: the night room, the brass frame (empty) in its east end");
		V(mo, 19, A(-1632, -620), 270, "AFTER: the passage, south to door 152's inner face (EXITDOOR), from the passage's north end");
		V(mo, 20, E(544, 1000), 270, "the eve: the yard, south toward doorway 2's place (walled)");
		V(mo, 21, A(544, 1000), 270, "AFTER: the yard, south");
		V(mo, 22, E(-608, 400), 90, "the eve: the round hall, north");
		V(mo, 23, A(-608, 400), 90, "AFTER: the round hall, north");
		V(mo, 24, E(1120, 1568), 0, "the eve: the store, east");
		V(mo, 25, A(1120, 1568), 0, "AFTER: the store, east");
		V(mo, 26, E(1216, -272), 0, "the eve: the south-east hall, east");
		V(mo, 27, A(1216, -272), 0, "AFTER: the south-east hall, east");
		V(mo, 28, E(-1492, -1528), 0, "the eve: the cave (179), east");
		V(mo, 29, A(-1492, -1528), 0, "AFTER: the cave (179), east");
		V(mo, 30, Off(EX + 3, 200), InAngle(EX + 3) + 180, "the eve: XA (161, 145), doorway 3's far face (YELLOW's surround), whole");
		V(mo, 31, E(-1664, -960), 90, "the eve: XB (141), north to 151 and door 152's arch");
		if (Before(31)) { HangIn(door[CH], EF + 3, mo); h.carried = null; }      // (for view 34: hung long before it)
		if (Before(32)) { HangIn(flip, EF + 1, mo); h.carried = null; }     // (the night room's door out of doorway 1)
		V(mo, 32, Off(EF + 1, 200), InAngle(EF + 1) + 180, "the eve: the Flip hung in doorway 1 (its first hang: onto GREEN), from the yard");
		if (Before(33)) Aside(Off(AF + 1, 200), Off(AF + 1, 0), 64);
		V(mo, 33, Off(AF + 1, 200), InAngle(AF + 1) + 180, "AFTER: doorway 1, the Flip's old self as id's door (AJFQ3) (id's monsters in the way moved aside)");
		V(mo, 34, Off(EF + 3, 160), InAngle(EF + 3) + 180, String.Format("the eve: the gate's left leaf hung in doorway 3, from the octagon (hung 210 tics before: open %.0f)", Opening(DoorSec(EF + 3))));
		if (Before(35)) { HangIn(door[3], EF + 3, mo); h.carried = null; }
		V(mo, 35, Off(EF + 3, 160), InAngle(EF + 3) + 180, "the eve: door 3 (YELLOW) hung in doorway 3, its own");
		V(mo, 36, Off(AF + 3, 160), InAngle(AF + 3) + 180, "AFTER: doorway 3, id's own door (BIGDOOR1), the yellow card's lock");
		if (Before(37)) { HangIn(door[4], BR_E, mo); h.carried = null; }
		V(mo, 37, E(-2200, -488), 0, "the eve: the night room's door (VIOLET) hung in the bare doorway: the room opens onto itself");
		V(mo, 38, A(-2200, -488), 0, "AFTER: its old self in the brass frame: the way out");
		V(mo, 39, Off(EX + 1, 160), InAngle(EX + 1) + 180, "the eve: doorway 1's far side from the store: the Flip onto GREEN, the way to the yard");
		V(mo, 40, Off(EX + 2, 160), InAngle(EX + 2) + 180, "the eve: the Flip's PINK side in the south-east hall, a wall (the Flip onto GREEN)");
		if (Before(41)) Carry(flip);
		V(mo, 41, E(-1312, 2080), 0, "the eve: the Flip in the hand (PINK next), at the start");
		if (tic == 20 + 70 * 41 + 10) { h.carried = null; flip.Show(); }
		// the found door in the pocket behind the burst wall (since stages (b) and (c)); the cave's bay plain cave; the found
		// room at both times, the lever, the gate open, the secret way
		if (Before(42))
		{
			// id's monsters in the cave (the cyberdemon on this skill) to its north-west corner, out of the view of the bay;
			// the ledge's secret (id's) found already, so that its words are not on the shots
			Vector2 park = A(-1640, -1330);
			for (int i = 0; i < held.Size(); i++)
			{
				Actor a = held[i];
				if (!a || a.health <= 0 || TimeOf(a) != AjarHinge.AFTER) continue;
				Sector s = a.CurSector;
				if (s != level.PointInSector(A(-1300, -1600)) && s != level.PointInSector(A(-1600, -1400))) continue;
				Vector3 was = a.pos;
				a.SetOrigin((park.x, park.y, 56), false);
				Info(String.Format("out of the shots: %s from (%.0f,%.0f) to (%.0f,%.0f)", a.GetClassName(), was.x, was.y, a.pos.x, a.pos.y));
				park.x += 96;
			}
			Sector ls = level.PointInSector(A(-1920, -1696));
			if (ls.isSecret()) ls.ClearSecret();
			Aside(A(-1920, -1696), A(-1120, -1696), 48);
			Aside(A(1500, -464), A(1984, -464), 48);
		}
		V(mo, 42, A(-1920, -1696), 0, "AFTER: from the ledge where 1011 sets the player down: the cave's bay, plain cave again");
		V(mo, 43, A(1500, -464), 0, "AFTER: the south-east hall's east wall where the burst wall is: whole (no tenant on the eve)");
		V(mo, 44, Off(FD_A, 120), InAngle(FD_A) + 180, "AFTER: the found door hung in the pocket behind the wall (shut, dark), close");
		V(mo, 45, E(-1920, -1696), 0, "the eve: from the ledge: the bay, plain cave");
		V(mo, 46, E(1500, -464), 0, "the eve: the pocket, an alcove of the hall, its found frame's twin at the back");
		V(mo, 47, Off(FD_E, 120), InAngle(FD_E) + 180, "the eve: the found frame's twin, empty, close");
		if (Before(48)) { HangIn(found, FD_E, mo); h.carried = null; }
		V(mo, 48, Off(FD_E, 120), InAngle(FD_E) + 180, "the eve: the found door hung in the twin, close");
		V(mo, 49, E(1640, -300), 345, "the eve: the found door hung in the twin, from the hall");
		V(mo, 50, Off(FD_A, 120), InAngle(FD_A) + 180, "AFTER: the found door's old self in the pocket, close");
		V(mo, 51, E(2528, -620), 90, "the eve: the found room from its south wall: the lever in the north wall's west half");
		V(mo, 52, E(2480, -500), 90, "the eve: the lever, close");
		V(mo, 53, A(2528, -620), 90, "AFTER: the found room: the gate (shut) in the north wall's east half");
		if (tic == 20 + 70 * 53 + 10) { Line lev = Lever(); if (lev) lev.Activate(mo, 0, SPAC_Use); }
		V(mo, 54, A(2560, -560), 90, "AFTER: the gate open (the lever pulled on the eve)");
		V(mo, 55, A(2560, -420), 90, "AFTER: the secret night room, north from the gate");
		// the eve's look pass (stage 3): its places on the eve and AFTER side by side (id's monsters out of the line)
		VP(mo, 56, (544, -100), 90, "the yard, north", 0);
		VP(mo, 58, (-560, -40), 64, "the round hall from the neck's mouth, past the pods: its middle (the roof-light on the eve, a band under the hall's ceiling from here)", -8);
		VP(mo, 60, (0, 780), 175, "the round hall from its east side: its middle (the roof-light on the eve)", -24);
		VP(mo, 62, (-608, 440), 90, "a pod (113) from outside, through its arch", 0);
		VP(mo, 64, (-608, 664), 270, "a pod (113) from inside, out through its arch", 0);
		VP(mo, 66, (-1300, -330), 150, "the round cave (109, 118)", 0);
		VP(mo, 68, (-1720, 260), 78, "the cave way (117), north up its west branch", 0);
		VP(mo, 70, (-1250, 1700), 135, "the nukage cave by the start (127, 139) from 119", 15);
		VP(mo, 72, (-1040, -1400), 185, "the cyberdemon's cave from the stairs' top (the annex's north end: the stairs see none of it)", 0);
		VP(mo, 74, (-1780, -1696), 10, "the cyberdemon's cave from the ledge's mouth", 10);
		// the eve's own things (tools/eve27.py, AJAR_THINGS27; the board: tools/board27_shots.sh): a view or more a row
		V(mo, 76, E(-1250, 2090), 138, "the eve, G1: the porter's lodge, its desk and key board");
		V(mo, 77, E(-600, 1500), 66, "the eve, G1: the corridor south (123), its notice board and bench");
		V(mo, 78, E(220, 1490), 128, "the eve, G2: the canteen from the mouth's leg");
		V(mo, 79, E(0, 1560), 90, "the eve: block 25, a plain pier");
		V(mo, 80, E(-1320, 1520), 330, "the eve, G3: the cistern's walk, the pump set");
		V(mo, 81, E(-1240, 1590), 130, "the eve, M2: the pool's piers, their depth marks");
		V(mo, 82, E(-608, 420), 270, "the eve, G4: pod 110 through its arch, the coat rail and counter");
		V(mo, 83, E(-608, 770), 90, "the eve, G4: the round hall's roof-light", -30);
		V(mo, 84, E(420, 900), 45, "the eve, G5: the gallery's east wall, north");
		V(mo, 85, E(480, 600), 0, "the eve, M3: the gallery's scale, close");
		V(mo, 86, E(900, 1980), 60, "the eve, G6: the store's north bays, numbered");
		V(mo, 87, E(1088, 1960), 90, "the eve, M4: bay 18, sealed");
		V(mo, 88, E(1460, 1560), 180, "the eve, G6: an aisle of the store, the trolley and the ladder");
		V(mo, 89, E(1980, 1340), 15, "the eve, G7: the reading room");
		V(mo, 90, E(1400, -560), 270, "the eve, G8: the trials hall, its instruments along the south wall");
		V(mo, 91, E(1408, -400), 90, "the eve, M5: booths A and B from the hall's south");
		V(mo, 92, E(1216, 250), 90, "the eve, M5: booth A, close", -12);
		V(mo, 93, E(1600, 250), 90, "the eve, M5: booth B, close", -12);
		V(mo, 94, E(300, -1350), 235, "the eve, G9: the lobby (60), its display case");
		V(mo, 95, E(800, -1600), 180, "the eve, G9: the cross hall's west arm, its benches");
		V(mo, 96, E(1660, -1280), 0, "the eve, M6: room 70's columns and their plate");
		V(mo, 97, E(150, -650), 150, "the eve, G10: the control room's west wall");
		V(mo, 98, E(60, -300), 70, "the eve, G10: the desk on the steps by the console");
		V(mo, 99, E(-600, -560), 115, "the eve, G11: the waiting hall, its north wall");
		V(mo, 100, E(-560, -900), 143, "the eve, M7: a palm under a lit square", -10);
		V(mo, 101, E(-1500, -100), 335, "the eve, G12: the boiler house (109)");
		V(mo, 102, E(-1600, 700), 80, "the eve, G12: the way 117, the workbench and pipes");
		V(mo, 103, E(-1330, -1000), 210, "the eve, G13: the offices (144)");
		// the store's ideas (tools/eve27.py STORE, AJAR_STORE27; the board: tools/board27_shots.sh, board27_page.py store)
		V(mo, 104, E(1280, 1952), 90, "the eve, G6: straight into bay 5 (stencilled 5; a wall bay) from 160 away");
		V(mo, 105, E(1800, 2040), 168, "the eve, G6: the north row of bays from its east end, at a slant");
		V(mo, 106, E(1780, 1130), 140, "the eve, G6: a free-standing block's bays 31 and 32 from the south-east");
		V(mo, 107, E(1210, 2050), 200, "the eve, G6: the hall's north aisle, its things (the trestles or the card cabinet, the timber rack or the drawers)");
		V(mo, 108, E(1180, 2070), 40, "the eve, G6: bay 5's bench from the hall at a slant, close: its top, front and an end", 12);
		V(mo, 109, E(1280, 2116), 90, "the eve, G6: inside bay 5's mouth before its bench, down along it to the board", 30);
		V(mo, 110, E(1572, 1523), 120, "the eve, G6: bay 25 (a free-standing block's, its mouth to the south) from 30 degrees off its axis, 200 out", 8);
		cur = 20 + 70 * 110 + 30;
	}
	// a view of id's place p (MAP10's numbers): n on the eve, n + 1 AFTER, id's held monsters out of the line of sight
	// === MODE=39, 40: the big run in the cave ====================================================================
	Actor runCyber;
	int cyberFrom, cyberOver, cyberBy;
	int RunThings(int t, int part)      // the eve's part (or its like AFTER in the still house) in the cave; -1: the blocks
	{
		let ti = ThinkerIterator.Create("Actor");
		Actor a;
		int n = 0;
		while (a = Actor(ti.Next()))
		{
			double x = a.pos.x - t * SHIFT;
			if (x < -1290 || x > -1184 || a.pos.y > -1232 || a.pos.y < -1856) continue;
			Actor o = a is "AjarStillThing" ? AjarStillThing(a).of : a;
			if (part < 0) { if (o is "AjarEve27Solid" && a.bSolid) n++; }
			else if (o is "AjarEve27Part" && o.args[0] == part) n++;
		}
		return n;
	}
	string RunShut(int t, double r, bool shut)      // across the front's line, but at the gate, each 4: where it is not as `shut`
	{
		string s = "";
		// (torn: not at the two ends, where a walker 48 wide has no room on id's map either: a box, the corner's slant)
		for (int y = shut ? -1856 + int(r) + 1 : -1808; y < (shut ? -1240 - int(r) : -1296); y += 4)
		{
			if (shut && y > -1456 && y < -1336) continue;
			string by = Walk48(String.Format("-1220,%d; %d,%d", y, shut ? -1316 : -1300, y), t, r);
			if ((by != "") != shut) s = s .. String.Format("%d %s; ", y, by);
		}
		return s;
	}
	void RunWays(int t, string what)
	{
		string a = Walk48("-1040,-1396; -1220,-1396; -1400,-1396; -1700,-1696; -1732,-1696", t);
		string b = Walk48("-1900,-1696; -1700,-1696; -1400,-1396; -1220,-1396; -1040,-1396", t);
		string c = Walk48("-1040,-1396; -1220,-1396; -1220,-1696; -1152,-1696; -1220,-1696; -1220,-1396", t);
		Check(what .. "MouthToTheLedgesFoot", a == "", a);
		Check(what .. "LedgeToTheMouth", b == "", b);
		Check(what .. "KeepersWayToTheBay", c == "", c);
	}
	void RunFront27(Actor mo)
	{
		if (tic == 10 || tic == 14)
		{
			int t = tic == 10 ? 2 : 1;
			string what = t == 2 ? "runEve" : "runStill";
			int card = RunThings(t, 119), leaf = RunThings(t, 113), blocks = RunThings(t, -1);
			Check(what .. "Stands", card == 1 && leaf == 1 && RunThings(t, 110) == 13 && blocks > 20 && (t == 2 || !lv.doomOut), String.Format("card %d, leaf %d, panels %d, blocks %d", card, leaf, RunThings(t, 110), blocks));
			RunWays(t, what);
			string s = RunShut(t, 16, true);
			Check(what .. "FrontShut32Wide", s == "", "through at y " .. s);
		}
		if (tic == 20) SecBreak(mo);
		if (tic == 30)
		{
			int torn = 0, old = RunThings(1, -1);
			for (int i = 110; i < 120; i++) old += RunThings(1, i);
			let ti = ThinkerIterator.Create("AjarEve27Part");
			Actor a;
			while (a = Actor(ti.Next())) if (a.args[0] >= Map27.TORN_S && TimeOf(a) == AjarHinge.AFTER && !a.bSolid && !a.bShootable && a.bNoInteraction) torn++;
			Check("runTorn", lv.doomOut && torn == 10 && old == 0, String.Format("torn %d of 10, of the whole front %d", torn, old));
			RunWays(1, "runTorn");
			string s = RunShut(1, 24, false);
			Check("runTornFreeEverywhere48Wide", s == "", "stopped at y " .. s);
			FLineTraceData d;
			mo.SetOrigin((A(-1261, -1830), FloorAt(A(-1261, -1830))), false);
			mo.LineTrace(90, 2000, 0, 0, 20, 0, 0, d);
			Check("runTornShotFree", d.HitType == TRACE_HitWall && d.HitLocation.y > -1240, String.Format("hit type %d at y %.0f", d.HitType, d.HitLocation.y));
			let ci = ThinkerIterator.Create("Cyberdemon");
			while (a = Actor(ci.Next())) if (a.health > 0 && TimeOf(a) == AjarHinge.AFTER) runCyber = a;
			if (!runCyber) runCyber = Actor.Spawn("Cyberdemon", (A(-1376, -1696), FloorAt(A(-1376, -1696))));
			Info(String.Format("the cyberdemon at (%.0f,%.0f)", runCyber.pos.x - SHIFT, runCyber.pos.y));
			mo.SetOrigin((A(-1212, -1560), FloorAt(A(-1212, -1560))), false);
			mo.vel = (0, 0, 0);
			mo.player.cheats &= ~CF_NOTARGET;
			held.Delete(held.Find(runCyber));
			runCyber.Activate(null);
			runCyber.target = mo;
			runCyber.SetState(runCyber.SeeState);
			cyberFrom = tic;
		}
		if (cyberFrom && tic > cyberFrom)
		{
			mo.SetOrigin((A(-1212, -1560), mo.pos.z), true);      // (its rockets push him: he stays)
			mo.vel = (0, 0, 0);
			if (!cyberOver && runCyber.pos.x - SHIFT - runCyber.radius < -1256 && runCyber.pos.x - SHIFT + runCyber.radius > -1256) cyberOver = tic - cyberFrom;
			if (!cyberBy && runCyber.Distance2D(mo) < 100) cyberBy = tic - cyberFrom;
			if ((cyberOver && cyberBy) || tic == cyberFrom + 2100)
			{
				Check("cyberdemonComesToHim", cyberOver && cyberBy, String.Format("over the front's line %d tics on, by him %d; now (%.0f,%.0f)", cyberOver, cyberBy, runCyber.pos.x - SHIFT, runCyber.pos.y));
				Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);
				CVar.FindCVar("ajar_done").SetInt(1);
				cyberFrom = 0;
			}
		}
	}
	void RunViews27(Actor mo)
	{
		// (0 and 1 are only so that the eve's lines are drawn: the first two shots still show the start's hour)
		V(mo, 0, Es(-1150, -1396), 180, "none");
		V(mo, 1, Es(-1150, -1396), 180, "none");
		V(mo, 2, Es(-640, -1600), 180, "the way in from door 174", -12);
		V(mo, 3, Es(-1030, -1396), 180, "the run from the annex, through the mouth");
		V(mo, 4, Es(-1150, -1396), 180, "the run from the mouth");
		V(mo, 5, Es(-1220, -1500), 225, "the front from the keepers' way");
		V(mo, 6, Es(-1500, -1800), 60, "the front from inside the run");
		V(mo, 7, A(-1220, -1500), 225, "still house: the front from the keepers' way");
		V(mo, 8, Es(-1180, -1385), 212, "the gate and the card from the mouth");
		V(mo, 9, Es(-1200, -1482), 180, "the card close", -6);
		V(mo, 10, Es(-1400, -1500), 40, "the leaf, folded back in the run");
		V(mo, 11, Es(-1215, -1800), 95, "along the keepers' way, north");
		V(mo, 12, Es(-1560, -1560), 10, "the front from the run's middle");
		V(mo, 13, Es(-1900, -1696), 5, "from the ledge", 8);
		V(mo, 14, A(-1180, -1385), 212, "still house: the gate and the card");
		V(mo, 15, A(-1200, -1482), 180, "still house: the card close", -6);
		V(mo, 16, A(-1400, -1500), 40, "still house: the leaf");
		if (tic == 20 + 70 * 17 - 20) SecBreak(mo);
		V(mo, 17, A(-1150, -1396), 190, "Doom out: from the mouth", 8);
		V(mo, 18, A(-1220, -1500), 225, "Doom out: from the keepers' way", 8);
		V(mo, 19, A(-1215, -1800), 100, "Doom out: along the front's line", 8);
		V(mo, 20, A(-1560, -1560), 10, "Doom out: from the run's middle", 6);
		V(mo, 21, A(-1480, -1500), 35, "Doom out: the leaf on the floor", 14);
		V(mo, 22, A(-1900, -1696), 5, "Doom out: from the ledge", 8);
		V(mo, 23, A(-1200, -1760), 215, "Doom out: the planks at the south wall", 4);
		V(mo, 24, A(-1190, -1450), 250, "Doom out: the card on the floor", 30);
	}

	void VP(Actor mo, int n, Vector2 p, double ang, string what, double pitch)
	{
		Vector2 d = (cos(ang), sin(ang));
		if (Before(n + 1)) Aside(A(p.x, p.y), A(p.x, p.y) + d * 1200, 48);
		V(mo, n, E(p.x, p.y), ang, "the eve: " .. what, pitch);
		V(mo, n + 1, A(p.x, p.y), ang, "AFTER: " .. what, pitch);
	}

	// === MODE=15: the Flip saved and loaded (tools/smoke_MAP27_15.cfg saves when ajar_flipsave is 1, loads when
	// ajar_flipload is 1; the flip lab's MODE 12 in MAP27) ===========================================================
	void FlipSave27(Actor mo)
	{
		if (At()) { HangIn(flip, BR_E, mo); h.carried = null; }       // GREEN
		if (At()) { HangIn(flip, DK_E, mo); h.carried = null; }       // PINK, next GREEN
		if (At())
		{
			CVar.FindCVar("ajar_flipstate").SetString(FlipState());
			Info("before the save: " .. FlipState() .. " | " .. Line_(DK_E) .. " | AFTER " .. Line_(DK_A));
			Check("flipHungBeforeTheSave", AjarHinge.FlipSide(flip) == 2 && hg.Next() == 1 && LinkedTo(DK_E, EX + 2) && LinkedTo(DK_A, AX + 2) && Walled(EX + 1, "AJFS3") && Walled(AX + 1, "AJFO3"), FlipS());
			CVar.FindCVar("ajar_flipsave").SetInt(1);
		}
		if (Seg(5000))
		{
			int ph = CVar.FindCVar("ajar_flipphase").GetInt();
			if (ph == 1 && !flipChanged)
			{
				flipChanged = true;
				HangIn(flip, BR_E, mo); h.carried = null;                // turned after the save: GREEN, next PINK
				Info("saved; turned since: " .. FlipState());
				CVar.FindCVar("ajar_flipload").SetInt(1);
			}
			if (ph == 2 && !flipCompared)
			{
				flipCompared = true;
				string want = CVar.FindCVar("ajar_flipstate").GetString();
				Info("loaded: " .. FlipState() .. " (saved: " .. want .. ") | " .. Line_(DK_E) .. " | AFTER " .. Line_(DK_A));
				Check("flipLoadSameState", FlipState() == want && AjarHinge.FlipSide(flip) == 2 && hg.Next() == 1 && flip.frame == F(DK_E) && LinkedTo(DK_E, EX + 2) && LinkedTo(DK_A, AX + 2)
					&& Walled(EX + 1, "AJFS3") && Walled(AX + 1, "AJFO3") && !F(BR_E).door, FlipState());
				HangIn(flip, BR_E, mo); h.carried = null;
				Check("flipLoadTurnsOn", AjarHinge.FlipSide(flip) == 1 && hg.Next() == 2 && LinkedTo(BR_E, EX + 1) && Said("opens onto GREEN"), FlipState() .. "; " .. SaidNow());
				Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);
				CVar.FindCVar("ajar_done").SetInt(1);
			}
		}
	}

	// === MODE=16: the Flip's views (tools/smoke_MAP27_16.cfg takes the screenshots) ================================
	void FlipViews27(Actor mo)
	{
		V(mo, 0, Off(EF + 1, 200), InAngle(EF + 1) + 180, "the eve as the level begins: VIOLET (the night room's door) hung in doorway 1, from the yard");
		if (Before(1)) Aside(Off(AF + 1, 200), Off(AF + 1, 0), 64);
		V(mo, 1, Off(AF + 1, 200), InAngle(AF + 1) + 180, "AFTER as the level begins: doorway 1, VIOLET's old self (BIGDOOR6), from the yard");
		V(mo, 2, Eb(-1464, -880), 0, "the eve: the Flip leaning in XA, from the front, close");
		V(mo, 3, Eb(-1430, -800), 317, "the eve: the Flip leaning in XA, at a slant");
		V(mo, 4, Eb(-1560, -864), 0, "the eve: the Flip leaning in XA, from door 148's arch");
		V(mo, 5, Eb(544, 72), 270, "the eve: doorway 2's place walled: the yard's south wall, from the yard");
		V(mo, 6, Eb(700, -20), 206, "the eve: doorway 2's place walled, at a slant along the wall");
		if (Before(7)) Aside(A(544, 72), A(544, -128), 64);
		V(mo, 7, A(544, 72), 270, "AFTER: doorway 2's place walled: the yard's south wall, from the yard");
		if (Before(8)) Aside(A(700, -20), A(480, -128), 64);
		V(mo, 8, A(700, -20), 206, "AFTER: doorway 2's place walled, at a slant along the wall");
		V(mo, 9, Off(EX + 2, 160), InAngle(EX + 2) + 180, "the eve: the Flip's PINK side in the south-east hall (the Flip leaning: a wall, AJFS4)");
		V(mo, 10, Off(AX + 2, 160), InAngle(AX + 2) + 180, "AFTER: the Flip's PINK side in the south-east hall (a wall, AJFO4)");
		V(mo, 11, Off(EX + 1, 160), InAngle(EX + 1) + 180, "the eve: the Flip's GREEN side in the store (a wall, AJFS3)");
		V(mo, 12, Off(AX + 1, 160), InAngle(AX + 1) + 180, "AFTER: the Flip's GREEN side in the store (a wall, AJFO3 under AJFQ3)");
		if (Before(13)) Carry(flip);
		V(mo, 13, Eb(-1464, -880), 0, "the eve: the Flip in the hand (GREEN next)");
		if (Before(14)) { h.UseFrame(F(BR_E), mo); h.carried = null; }
		V(mo, 14, Eb(-2200, -488), 0, "the eve: the Flip hung in the bare doorway (its first hang): onto GREEN, the store");
		V(mo, 15, Off(BR_E, 96), InAngle(BR_E) + 180, "the eve: the Flip hung onto GREEN, close (PINK's tab)");
		V(mo, 16, Off(EX + 1, 160), InAngle(EX + 1) + 180, "the eve: the GREEN side from the store: the way into the night room");
		if (Before(17)) Aside(A(-2200, -488), A(-1968, -488), 48);
		V(mo, 17, A(-2200, -488), 0, "AFTER: the Flip's old self in the brass frame, standing open onto the store");
		V(mo, 18, Off(BR_A, 96), InAngle(BR_A) + 180, "AFTER: the Flip's old self onto GREEN, close (ten years on)");
		V(mo, 19, Off(AX + 1, 160), InAngle(AX + 1) + 180, "AFTER: the GREEN side from the store: the way into the night room");
		V(mo, 20, Off(AX + 2, 160), InAngle(AX + 2) + 180, "AFTER: the PINK side in the hall, a wall while the Flip opens onto GREEN");
		if (Before(21)) { HangIn(flip, DK_E, mo); h.carried = null; }
		V(mo, 21, K(-3150, 448, 2), 0, "the eve: the Flip hung again, in the far doorway on platform 31: onto PINK, the hall");
		V(mo, 22, Off(DK_E, 44), InAngle(DK_E) + 180 + 30, "the eve: the Flip hung onto PINK, close, between YELLOW and the doorway (GREEN's tab)");
		V(mo, 23, Off(EX + 2, 160), InAngle(EX + 2) + 180, "the eve: the PINK side from the hall: the way to The Chasm");
		V(mo, 24, Off(EX + 1, 160), InAngle(EX + 1) + 180, "the eve: the GREEN side in the store, a wall again (AJFS3)");
		V(mo, 25, K(-3150, 448, 1), 0, "AFTER: the Flip's old self in the far doorway, onto PINK");
		V(mo, 26, Off(AX + 2, 160), InAngle(AX + 2) + 180, "AFTER: the PINK side from the hall: the way to The Chasm");
		V(mo, 27, Off(AX + 1, 160), InAngle(AX + 1) + 180, "AFTER: the GREEN side in the store, a wall (AJFO3 under AJFQ3)");
		if (Before(28)) { HangIn(flip, EF + 1, mo); h.carried = null; }     // (hung a third time: onto GREEN; VIOLET out)
		V(mo, 28, Off(EF + 1, 200), InAngle(EF + 1) + 180, "the eve: the Flip hung in doorway 1 (its third hang: onto GREEN), from the yard");
		if (Before(29)) Aside(Off(AF + 1, 200), Off(AF + 1, 0), 64);
		// (doorway 1's door sector AFTER was held open while the Flip's old self opened onto the store from the brass
		// frame, views 14 to 19; nothing shuts a held sector again: it stands open until a USE runs id's door again)
		V(mo, 29, Off(AF + 1, 200), InAngle(AF + 1) + 180, "AFTER: doorway 1, the Flip's old self in its own doorway onto GREEN: standing open (held open earlier)");
		V(mo, 30, Off(AX + 1, 160), InAngle(AX + 1) + 180, "AFTER: doorway 1 from the store, the Flip's old self in its own doorway");
		cur = 20 + 70 * 30 + 30;
	}

	// === MODE=11: The Chasm at war at both hours, on our clock (map27.zs; run at skill 2, +skill 1, and 4, +skill 3) ==
	// The Chasm's tenants are not held (Setup); the player goes about in buddha mode (hurt, never killed) where a check
	// is after the tenants' fire, else god mode and NOTARGET as in every mode.
	Actor Tenant(int k, int i) { return k ? lv.monE[i] : lv.monA[i]; }
	Actor Alive(int k, class<Actor> cls = null)
	{
		for (int i = 0; i < lv.monA.Size(); i++) { Actor a = Tenant(k, i); if (a && a.health > 0 && (!cls || a is cls)) return a; }
		return null;
	}
	int Pair(Actor a) { int i = lv.monA.Find(a); if (i < lv.monA.Size()) return i; i = lv.monE.Find(a); return i < lv.monE.Size() ? i : -1; }
	Actor TwinOf(Actor a) { int i = Pair(a); if (i < 0) return null; return lv.monA[i] == a ? lv.monE[i] : lv.monA[i]; }
	bool OutOfIt(Actor a) { return a && a.health > 0 && Map27.CopyOf(a) < 0 && !lv.InChasm(a.pos.xy); }
	int Fire(int k) { int n = 0; for (int i = 0; i < lv.monA.Size(); i++) { Actor a = Tenant(k, i); if (a) n += FiredBy(a) + DamageFrom(players[consoleplayer].mo, a); } return n; }     // (a gone one: not null, which is the floor's)
	string Tenants27(int k)
	{
		string s = "";
		for (int i = 0; i < lv.monA.Size(); i++)
		{
			Actor a = Tenant(k, i);
			if (!a) { s = s .. "gone; "; continue; }
			Vector2 p = a.pos.xy - K(0, 0, k ? 2 : 1);
			s = s .. String.Format("%s (%.0f,%.0f,%.0f) hp %d%s%s; ", a.GetClassName(), p.x, p.y, a.pos.z, a.health, a.bDormant ? " asleep" : "", a.target ? " after " .. a.target.GetClassName() : "");
		}
		return s;
	}
	// the live copy's tenants (at most three) set before line `door` (in The Chasm), after the player
	void Rouse(int k, int door, Actor mo)
	{
		int n = 0;
		for (int i = 0; i < lv.monA.Size() && n < 3; i++)
		{
			Actor a = Tenant(k, i);
			if (!a || a.health <= 0) continue;
			Vector2 p = Off(door, 80 + 40 * n, (n - 1) * 36);
			a.SetOrigin((p, FloorAt(p) + 8), false);
			a.vel = (0, 0, 0);
			a.angle = InAngle(door) + 180;
			a.target = mo;
			if (a.SeeState) a.SetState(a.SeeState);
			n++;
		}
	}
	// no tenant takes a calm player for its target (the walks that follow)
	void Calm(Actor mo)
	{
		mo.player.cheats |= CF_NOTARGET;
		for (int k = 0; k < 2; k++) for (int i = 0; i < lv.monA.Size(); i++) { Actor a = Tenant(k, i); if (a && a.health > 0) { a.target = null; a.vel = (0, 0, 0); if (!a.bDormant) a.SetState(a.SpawnState); } }
	}
	// the player stands 20 s just inside the house's side (`house`) of the open door onto The Chasm (`chasm`, its line
	// there) at time k's copy; its tenants set before the door after him: none in the house, ever; no AjarSense leads
	// one through; a hitscan of his through the door hits one, a missile of one's through the door hurts him; one pushed
	// at the line by script (TryMove in steps of 8 from 24 in front) does not cross it
	// The two shots leave nothing to chance: AFTER the tenants come through the door, and a lost soul between him and it
	// took both (his hitscan "hit" one, the ball hurt him 0). So those near either side of the door are set aside, that
	// time's tenants stand still until the ball has ended (SHOT_TICS; it flies 11), and no blow moves him; then they go on
	// after him. Only what hurt him in those tics is counted: the ball
	const SHOT_TICS = 30;
	void StandStill(int k, Actor mo, bool on)
	{
		mo.bDontThrust = on;
		for (int i = 0; i < lv.monA.Size(); i++)
		{
			Actor o = Tenant(k, i);
			if (!o || o.health <= 0) continue;
			o.vel = (0, 0, 0);
			o.bSkullFly = false;
			o.SetState(on || !o.SeeState ? o.SpawnState : o.SeeState);
			if (on) o.tics = -1;
		}
	}
	int kEsc, kVia, kHit, kCross, kBall;
	double kNear;
	Actor kShooter;
	string kPush;
	void KeptIn(Actor mo, string name, int k, int house, int chasm)
	{
		if (At())
		{
			PoseAt(mo, house, 40);
			mo.player.cheats &= ~(CF_NOTARGET | CF_GODMODE);
			mo.player.cheats |= CF_BUDDHA;
			mo.A_SetHealth(300);
			Rouse(k, chasm, mo);
			kEsc = 0; kVia = 0; kHit = 0; kCross = 0; kBall = 0; kNear = 1e9; kShooter = null; kPush = "";
			Info(name .. ": the door " .. Line_(house) .. " | " .. Line_(chasm) .. "; the player " .. Where(mo) .. "; tenants " .. Tenants27(k));
		}
		if (Seg(700))
		{
			for (int j = 0; j < 2; j++)
				for (int i = 0; i < lv.monA.Size(); i++)
				{
					Actor a = Tenant(j, i);
					if (!a || a.health <= 0) continue;
					if (OutOfIt(a)) kEsc++;
					if (j == k) kNear = min(kNear, -Past(chasm, a.pos.xy));
					let se = AjarSense(a.FindInventory("AjarSense"));
					if (se && se.via) kVia++;
				}
			if (tt == 300)
			{
				// one of them set 96 in front of the door (they are after him, not at the door, by now)
				kShooter = Alive(k);
				if (kShooter)
				{
					Vector2 p = Off(chasm, 96);
					kShooter.SetOrigin((p, FloorAt(p) + 8), false);
					kShooter.vel = (0, 0, 0);
					// (the rest of its time's tenants set aside for the shot, from both sides of the door: with the door
					// onto the gatehouse they crowd before it, and one in the line takes the missile meant for him)
					int side = 0;
					for (int i = 0; i < lv.monA.Size(); i++)
					{
						Actor o = Tenant(k, i);
						if (!o || o == kShooter || o.health <= 0 || ((o.pos.xy - Off(chasm, 96)).Length() > 400 && (o.pos.xy - Off(house, 40)).Length() > 400)) continue;
						Vector2 q = Off(chasm, 300 + 40 * (side / 2), (side % 2 ? 1 : -1) * 150);
						o.SetOrigin((q, FloorAt(q) + 8), false);
						o.vel = (0, 0, 0);
						side++;
					}
					int was = 0, now = 0;      // (a hit on any of them: another may stand in the way)
					for (int i = 0; i < lv.monA.Size(); i++) was += DamageTo(Tenant(k, i));
					PoseAt(mo, house, 40);     // (AFTER the company comes through and pushes him aside)
					// (and id's own of the house, awake since Doom is out, do not stand in the line of the shot)
					let hi = ThinkerIterator.Create("Actor");
					Actor q;
					while (q = Actor(hi.Next())) if (q.bIsMonster && q.health > 0 && !lv.IsTenant(q) && (q.pos.xy - mo.pos.xy).Length() < 700) { q.bDormant = false; q.DamageMobj(null, null, 100000, 'None'); }
					HitscanBy(mo, kShooter, house, chasm);
					for (int i = 0; i < lv.monA.Size(); i++) now += DamageTo(Tenant(k, i));
					kHit = now > was;
					StandStill(k, mo, true);
					kBall = -DamageFrom(mo, kShooter);
					MissileBy(kShooter, mo, chasm, house, "CacodemonBall");
				}
			}
			if (tt == 300 + SHOT_TICS && kShooter)
			{
				kBall += DamageFrom(mo, kShooter);
				StandStill(k, mo, false);
			}
			if (tt == 500 && k)
			{
				Actor a = Alive(k);
				if (a)
				{
					Vector3 was = a.pos;
					Vector2 p = Off(chasm, 24);
					a.SetOrigin((p, FloorAt(p) + 8), false);
					Vector2 step = -Inward(chasm) * 8;
					int moved = 0;
					for (int s = 0; s < 8; s++) if (a.TryMove(a.pos.xy + step, 1)) moved++;
					kCross = OutOfIt(a) || Past(chasm, a.pos.xy) > 0;
					kPush = String.Format("%s pushed from 24 in front: %d of 8 steps of 8 taken, now %.1f in front of the line, %s", a.GetClassName(), moved, -Past(chasm, a.pos.xy), Where(a));
					if (!kCross) a.SetOrigin(was, false);
				}
			}
			if (tt == 699)
			{
				Info(name .. ": tenants now " .. Tenants27(k));
				// (AFTER since 2026-12-21: The Chasm's dwellers there are the gate's company once Doom is out, hinge.zs
				// AfterCompany: they do come through, MODE 20 has them; only the shots are checked)
				if (k)
				{
					Check(name .. "KeptIn", kEsc == 0 && !kCross, String.Format("tenant-tics outside The Chasm %d; the nearest came %.0f in front of its line; ", kEsc, kNear) .. kPush);
					Check(name .. "NotLedThrough", kVia == 0, String.Format("tenant-tics with a door to make for %d", kVia));
				}
				Check(name .. "ShotsCross", kHit && kBall > 0, String.Format("his hitscan through the door hit %d; the tenant's missile through it hurt him %d", kHit, kBall));
				mo.player.cheats &= ~CF_BUDDHA;
				mo.player.cheats |= CF_GODMODE;
				Calm(mo);
			}
		}
	}
	Actor victim;
	int victimPair, cacoPair, killsWas, pKillsWas, foundWas, pFoundWas, oldWas, freshWas, twinWas;
	bool vCorpse, countsAfter;
	Inventory taken;
	string takenName;
	int takenPair, takenPair2;
	Vector3 eveItemAt;
	bool heard;     // his gun heard (SoundAlert every 20 tics): what wakes id's tenants in id's Chasm too
	Array<double> stX, stY;               // AFTER's tenants where they stood at the start, by pair
	Array<int> stHp;                      // ... their health
	Array<double> secZA, secZE;           // the sectors id's lines raise: their floors at the start, AFTER and the eve
	double zE54;
	int afterPair, eHp;
	Vector3 eAt;
	// a pair whose two tenants live (of class cls, if given), -1 none
	int LivePair(class<Actor> cls = null)
	{
		for (int i = 0; i < lv.monA.Size(); i++)
		{
			Actor a = lv.monA[i], e = lv.monE[i];
			if (a && e && a.health > 0 && e.health > 0 && (!cls || e is cls)) return i;
		}
		return -1;
	}
	// does a monster of a's kind leave a corpse (then.zs OldCorpse's own test: its Death ends on a frame that lasts)?
	static bool LeavesCorpse(Actor a)
	{
		if (!a) return false;
		State s = a.FindState("Death");
		for (int k = 0; s && s.Tics != -1 && k < 64; k++) s = s.NextState;
		return s != null;
	}
	// then.zs's old corpses: of the monster `who`; and all lying in The Chasm AFTER
	int OldCorpsesOf(Actor who)
	{
		if (!who) return 0;
		int n = 0;
		let ti = ThinkerIterator.Create("AjarThenCorpse");
		AjarThenCorpse c;
		while (c = AjarThenCorpse(ti.Next())) if (c.who == who) n++;
		return n;
	}
	int OldCorpsesAfter()
	{
		int n = 0;
		let ti = ThinkerIterator.Create("AjarThenCorpse");
		AjarThenCorpse c;
		while (c = AjarThenCorpse(ti.Next())) if (InChasm(c, 1)) n++;
		return n;
	}
	// fresh corpses (monsters dead in their own time) in The Chasm AFTER
	int FreshAfter()
	{
		int n = 0;
		let ti = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(ti.Next())) if (a.bIsMonster && a.health <= 0 && InChasm(a, 1)) n++;
		return n;
	}
	// the old corpse AFTER of the eve's tenant `who` (pair `pair`): with `corpse`, one of then.zs's (its kind, its last
	// death frame) at the twin of `at` (where the eve's came to rest), at its height or on AFTER's floor there if that
	// is higher; without, none
	bool OldOk(Actor who, int pair, bool corpse, Vector3 at)
	{
		AjarThenCorpse c = pair >= 0 ? lv.oldA[pair] : null;
		if (!corpse) return !c && OldCorpsesOf(who) == 0;
		if (!c || !who || c.who != who || OldCorpsesOf(who) != 1) return false;
		Vector2 p = at.xy - (SHIFT, 0);
		return (c.pos.xy - p).Length() < 1 && abs(c.pos.z - max(at.z, FloorAt(p))) < 1 && TimeOf(c) == AjarHinge.AFTER && InChasm(c, 1) && c.sprite == who.sprite && c.frame == who.frame && !c.bSolid;
	}
	string OldS(int pair)
	{
		AjarThenCorpse c = pair >= 0 ? lv.oldA[pair] : null;
		if (!c) return "no old corpse AFTER";
		Vector2 p = c.pos.xy - K(0, 0, 1);
		return String.Format("the old corpse AFTER at (%.0f,%.0f,%.0f) of MAP24 (AFTER's floor there %.0f), frame %d, of %s", p.x, p.y, c.pos.z, FloorAt(c.pos.xy), c.frame, c.who ? c.who.GetClassName() : 'none');
	}
	// the eve's corpse followed until it lies still (8 tics unmoved): restTic the tic it came to rest, restPos where.
	// True once: 35 tics after it came to rest, or at the segment's last tic (n) if it never did (a lost soul: gone)
	Vector3 restLast, restPos;
	int restStill, restTic, restMoved;
	bool restChecked;
	void RestStart() { restStill = 0; restTic = 0; restMoved = 0; restChecked = false; restLast = (1e9, 0, 0); }
	bool Rested(Actor e, int n)
	{
		if (e && !restTic)
		{
			if ((e.pos - restLast).Length() < 0.01 && e.vel.Length() < 0.01) restStill++;
			else { restStill = 0; restMoved++; }
			restLast = e.pos;
			if (restStill == 8) { restTic = tic - 8; restPos = e.pos; }
		}
		if (restChecked) return false;
		if ((restTic && tic == restTic + 35) || tt == n - 1) { restChecked = true; return true; }
		return false;
	}
	string RestS(Actor e)
	{
		if (!e) return "the eve's tenant gone (no corpse)";
		Vector3 p = restPos - (K(0, 0, 2), 0);
		return restTic ? String.Format("the eve's corpse came to rest at (%.0f,%.0f,%.0f) of MAP24 after %d tics of moving", p.x, p.y, p.z, restMoved) : "the eve's corpse never lay still: " .. Where(e);
	}
	// AFTER's tenants as they stood at the start: not asleep, after no one, where they stood, unhurt (one gone because its
	// twin died on the eve is as it should be)
	bool AfterUntouched(out string off)
	{
		off = "";
		for (int i = 0; i < lv.monA.Size(); i++)
		{
			Actor a = lv.monA[i];
			if (!a) { if (!Map27.Dead(lv.monE[i])) off = off .. String.Format("pair %d gone AFTER, its twin alive on the eve; ", i); continue; }
			double d = (a.pos.xy - (stX[i], stY[i])).Length();
			if (a.bDormant || a.target || d > 1 || a.health != stHp[i])
				off = off .. String.Format("pair %d: dormant %d, target %d, %.1f from where it stood, health %d (was %d); ", i, a.bDormant, a.target != null, d, a.health, stHp[i]);
		}
		return off == "";
	}
	// no tenant of copy k (0 AFTER, 1 the eve) asleep
	bool NoneAsleep(int k)
	{
		for (int i = 0; i < lv.monA.Size(); i++) { Actor a = Tenant(k, i); if (a && a.health > 0 && a.bDormant) return false; }
		return true;
	}
	// a pair of items both lying (counting AFTER: one that counts; else ammo), not a key, -1 none
	int ItemPair(bool counting)
	{
		for (int i = 0; i < lv.itemA.Size(); i++)
		{
			Actor a = lv.itemA[i], e = lv.itemE[i];
			if (!a || !e || Map27.Gone(a) || Map27.Gone(e) || a is "Key") continue;
			if (counting ? a.bCountItem : a is "Ammo") return i;
		}
		return -1;
	}
	// he steps onto item x (as walking does: posed on it here, a step of 2 the next tic): low health, no armour and none of
	// its ammo first, so that it is picked up whatever it is
	void PoseOnItem(Actor mo, Actor x)
	{
		mo.A_SetHealth(50);
		mo.TakeInventory("BasicArmor", 999);
		if (x is "Ammo") mo.TakeInventory(Ammo(x).GetParentAmmo(), 999);
		Pose(mo, x.pos.x, x.pos.y, 0);
	}
	string ItemS(Actor x, int t) { if (!x) return "gone"; Vector2 p = x.pos.xy - K(0, 0, t); return String.Format("%s at (%.0f,%.0f) of MAP24%s", x.GetClassName(), p.x, p.y, Inventory(x) && Inventory(x).owner ? " (owned)" : ""); }
	// a save and a load in the middle (tools/smoke_MAP27_11.cfg saves on ajar_flipsave, loads on ajar_flipload; as MODE 10)
	int p2, sKills, sOld, sFound, sPairs;
	Vector3 sOldAt;
	bool afterSave, loadDone;
	transient bool warUnloaded;          // set before the save; false again from a load on (not in the save)
	void KillQuiet(Actor a, Actor mo) { if (a && a.health > 0) { a.bDormant = false; a.DamageMobj(null, mo, a.health + 100, 'None'); } }     // (no inflictor: no thrust)
	void War27(Actor mo)
	{
		if (heard && tic % 20 == 0) mo.SoundAlert(mo);
		int sk = G_SkillPropertyInt(SKILLP_ACSReturn);
		int wantLS = sk >= 3 ? 7 : 3, wantCaco = sk >= 3 ? 3 : 1;
		if (At())
		{
			Info(String.Format("skill %d (Doom's %d)", sk, sk + 1));
			Check("warTenantsForTheSkill", lsChasm[0] == wantLS && cacoChasm[0] == wantCaco && otherChasm[0] == 0 && lsChasm[1] == wantLS && cacoChasm[1] == wantCaco && otherChasm[1] == 0,
				String.Format("lost souls %d / %d, cacodemons %d / %d, others %d / %d (AFTER / the eve); wanted %d lost souls, %d cacodemons", lsChasm[0], lsChasm[1], cacoChasm[0], cacoChasm[1], otherChasm[0], otherChasm[1], wantLS, wantCaco));
			Check("warEveCopyPaired", lv.monA.Size() == monChasm[0] && lv.monE.Size() == monChasm[1] && lv.itemA.Size() == CHASM_ITEMS && itemChasm[1] == CHASM_ITEMS,
				String.Format("paired: %d tenants, %d items", lv.monA.Size(), lv.itemA.Size()));
			int after = 0;
			for (int i = 0; i < monCount.Size(); i++) after += monCount[i];
			Check("warCountedOnce", level.total_monsters == after + 6 && level.total_secrets == secretsAfter + secretsHeld && secretsEve == 0,
				String.Format("level: monsters %d (AFTER's %d, The Chasm's with them, and the gate's company of 6), secrets %d (AFTER's %d and %d held back, the eve's %d), items %d", level.total_monsters, after, level.total_secrets, secretsAfter, secretsHeld, secretsEve, level.total_items));
			// each copy's tenants on their own, as id's ambush monsters: none asleep, none after anyone, each where id put it
			bool ok = lv.oldA.Size() == lv.monA.Size();
			string off = "";
			for (int k = 0; k < 2; k++)
				for (int i = 0; i < lv.monA.Size(); i++)
				{
					Actor a = Tenant(k, i);
					if (!a || a.health <= 0 || a.bDormant || a.target || (a.pos.xy - a.SpawnPoint.xy).Length() > 1 || lv.oldA[i]) { ok = false; off = off .. String.Format("%s pair %d; ", k ? "the eve's" : "AFTER's", i); }
				}
			for (int i = 0; i < lv.monA.Size(); i++) { stX.Push(lv.monA[i].pos.x); stY.Push(lv.monA[i].pos.y); stHp.Push(lv.monA[i].health); }
			for (int i = 0; i < lv.secA.Size(); i++) { secZA.Push(FZ(lv.secA[i])); secZE.Push(FZ(lv.secE[i])); }
			Check("warEachCopyOnItsOwnAtStart", ok, off .. Tenants27(0) .. " | " .. Tenants27(1));
			Info(String.Format("The Chasm's items paired: %d; that count AFTER: %d", lv.itemA.Size(), CountingItems()));
			for (int i = 0; i < lv.monE.Size(); i++) if (lv.monE[i]) lv.monE[i].GiveInventoryType("Map27Guard");     // (AFTER's: once found untouched, below)
		}
		// the left leaf hung in doorway 3 on the eve (taken in the study): the octagon onto the gatehouse, The Chasm's;
		// nothing put to sleep or woken at the step, AFTER's as they were
		if (At()) { PoseFront(mo, door[CH]); door[CH].Used(mo); }
		if (At()) UseAt(mo, EF + 3, 32);
		if (At())
		{
			Check("warChasmDoorInD3", door[CH].frame == F(EF + 3) && LinkedTo(EF + 3, EX + CH) && LinkedTo(EX + CH, EF + 3), SaidNow());
			// (the leaf hung lets Doom out: AFTER's dwellers go into the gatehouse, the gate's company, and stand there)
			string off = "";
			bool ok = true;
			for (int i = 0; i < lv.monA.Size(); i++)
			{
				Actor a = lv.monA[i];
				stX[i] = a.pos.x; stY[i] = a.pos.y;
				if (!AjarHinge.InGatehouse(a.pos.xy, AjarHinge.AFTER) || a.target) { ok = false; off = off .. String.Format("pair %d not waiting in the gatehouse; ", i); }
			}
			Check("warAfterWaitsInTheGatehouse", ok && NoneAsleep(0) && NoneAsleep(1), off .. Tenants27(1) .. " | " .. Tenants27(0));
		}
		// the eve's wake and fire at a player who steps in on the eve and goes out along the ledges past them, his gun
		// heard (buddha mode: hurt, never killed); AFTER's meanwhile as id left them: the player is not at their hour
		if (At()) { mo.player.cheats &= ~(CF_NOTARGET | CF_GODMODE); mo.player.cheats |= CF_BUDDHA; mo.A_SetHealth(300); heard = true; mo.bDontThrust = true; }     // (no thrust: a lost soul's blow does not knock the walker off a ledge)
		Walk(mo, "warEveIntoTheChasm", EF + 3, EX + CH, 22);
		GoK("warEveAlongTheLedges", GateToCorridor(CH) .. ";" .. Ledge(), 2, 1100, -2944, 448, 120);     // (onto the far platform: its tenants may stand in the way)
		if (Seg(300) && tt == 299)
		{
			int awake = 0;
			for (int i = 0; i < lv.monA.Size(); i++) { Actor e = lv.monE[i]; if (e && e.target == mo && !e.InStateSequence(e.CurState, e.SpawnState)) awake++; }
			string off;
			bool ok = AfterUntouched(off);
			Check("warEveTenantsWake", awake > 0, String.Format("%d after him; ", awake) .. Tenants27(1));
			Check("warEveTenantsFire", Fire(1) > 0, String.Format("their missiles and blows at him: %d; his health %d", Fire(1), mo.health));
			Check("warAfterUntouchedMeanwhile", ok && Fire(0) == 0, String.Format("their fire %d; ", Fire(0)) .. off .. "AFTER's: " .. Tenants27(0));
			for (int i = 0; i < lv.monA.Size(); i++) if (lv.monA[i]) lv.monA[i].GiveInventoryType("Map27Guard");
			heard = false;
			mo.bDontThrust = false;
		}
		// the nukage and the lava (pit 54) hurt on the eve
		if (At()) { Info(String.Format("the pits on the eve: 63 at %.0f, 25 at %.0f, 54 at %.0f", FZ(Tagged27(40014)), FZ(Tagged27(40030)), FZ(Tagged27(40031)))); PoseK(mo, 2, -2400, -200, 0); mo.player.cheats &= ~(CF_GODMODE | CF_BUDDHA); mo.player.cheats |= CF_NOTARGET; Calm(mo); mo.A_SetHealth(100); }
		if (Seg(100) && tt == 99) { Check("warEveNukageHurts", mo.health < 100 && mo.pos.z < -500, String.Format("health %d; ", mo.health) .. Where(mo)); mo.A_SetHealth(100); mo.player.cheats |= CF_GODMODE; }
		PitFall(mo, "warEveLavaHurts", 2, -1916, -800, "-1880,-800;-1640,-935;-1608,-990", 300);     // (pit 54)
		if (At()) Info("id's raising lines (AFTER / the eve): " .. RaisersS());
		// no tenant leaves by The Chasm's door, nor by a door hung in the far doorway; shots cross both; at each hour
		KeptIn(mo, "warEveChasmDoor", 1, EF + 3, EX + CH);
		if (At()) { PoseK(mo, 2, -2944, 448, 0); HangIn(flip, DK_E, mo); }
		if (At()) Check("warFlipInDK", flip.frame == F(DK_E) && !h.carried && LinkedTo(DK_E, EX + 1) && LinkedTo(EX + 1, DK_E), Line_(DK_E));
		KeptIn(mo, "warEveFarDoorway", 1, EX + 1, DK_E);
		// AFTER: doorway 3 (The Chasm's door's old self, id's door, the yellow card's lock), held open while measured
		if (At()) { mo.GiveInventory("YellowCard", 1); UseAt(mo, AF + 3, 32); }
		if (Seg(40) && tt == 39) { HoldOpen(); mo.TakeInventory("YellowCard", 99); }
		if (At()) Check("warAfterD3Open", Opening(DoorSec(AF + 3)) >= 56 && LinkedTo(AF + 3, AX + CH) && LinkedTo(AX + CH, AF + 3), String.Format("open %.0f; ", Opening(DoorSec(AF + 3))) .. Line_(AF + 3));
		KeptIn(mo, "warAfterChasmDoor", 0, AF + 3, AX + CH);
		if (At()) Check("warAfterDKOntoTheStore", LinkedTo(DK_A, AX + 1) && LinkedTo(AX + 1, DK_A), Line_(DK_A) .. " | " .. Line_(AX + 1));
		if (At()) KillNear(mo, L(AX + 1).v1.p, 900);     // (id's own in and by the store, awake since Doom is out)
		KeptIn(mo, "warAfterFarDoorway", 0, AX + 1, DK_A);
		// a cacodemon killed on the eve (by the player) over the pit by the ledges' corner, its twin AFTER alive: that twin
		// gone at once, counted once, for him; its old corpse AFTER where the eve's comes to rest, no fresh corpse AFTER
		if (At())
		{
			Calm(mo);
			mo.player.cheats |= CF_GODMODE;
			cacoPair = victimPair = LivePair("Cacodemon");
			if (victimPair < 0) victimPair = LivePair();
			victim = victimPair >= 0 ? lv.monE[victimPair] : null;
			vCorpse = LeavesCorpse(victim);
			killsWas = level.killed_monsters; pKillsWas = mo.player.killcount; oldWas = OldCorpsesAfter(); freshWas = FreshAfter(); twinWas = lv.twinKills;
			PoseK(mo, 2, -1300, -768, 180);
			if (victim)
			{
				Vector2 p = K(-1600, -896, 2);
				victim.SetOrigin((p, 32), false);
				victim.vel = (0, 0, 0);
				Info(String.Format("the eve's %s (pair %d) set at (-1600,-896,32) of MAP24 over the floor at %.0f and killed; AFTER's %s", victim.GetClassName(), victimPair, FloorAt(p), Where(lv.monA[victimPair])));
				KillQuiet(victim, mo);
			}
			RestStart();
		}
		if (Seg(2) && tt == 1)
		{
			Actor a = victimPair >= 0 ? lv.monA[victimPair] : null;
			Check("warKilledOnTheEveTwinGoneAtOnce", victim && victim.health <= 0 && victimPair >= 0 && !a && lv.twinKills == twinWas + 1,
				String.Format("the eve's %s hp %d, AFTER's %s", Where(victim), victim ? victim.health : 0, a ? Where(a) .. String.Format(" hp %d", a.health) : "gone"));
			Check("warKillCountedOnceForHim", level.killed_monsters == killsWas + 1 && mo.player.killcount == pKillsWas + 1,
				String.Format("killed %d (was %d), his %d (was %d)", level.killed_monsters, killsWas, mo.player.killcount, pKillsWas));
		}
		if (Seg(250) && Rested(victim, 250))
			Check("warOldCorpseAfterWhereTheEvesCameToRest", vCorpse && restTic > 0 && OldOk(victim, victimPair, true, restPos) && OldCorpsesAfter() == oldWas + 1 && FreshAfter() == freshWas,
				RestS(victim) .. "; " .. OldS(victimPair) .. String.Format("; old corpses AFTER %d (were %d), fresh corpses AFTER %d (were %d)", OldCorpsesAfter(), oldWas, FreshAfter(), freshWas));
		// a lost soul killed on the eve (its twin AFTER alive): nothing of it AFTER, its kill counted
		if (At())
		{
			victimPair = LivePair("LostSoul");
			victim = victimPair >= 0 ? lv.monE[victimPair] : null;
			killsWas = level.killed_monsters; oldWas = OldCorpsesAfter();
			KillQuiet(victim, mo);
		}
		if (Seg(70) && tt == 69)
			Check("warLostSoulKilledOnTheEveNothingAfter", victimPair >= 0 && !lv.monA[victimPair] && !lv.oldA[victimPair] && Map27.Dead(lv.monE[victimPair]) && OldCorpsesAfter() == oldWas && level.killed_monsters == killsWas + 1,
				String.Format("pair %d: AFTER's %s, the eve's %s; old corpses AFTER %d (were %d); killed %d (was %d)", victimPair, victimPair >= 0 ? Where(lv.monA[victimPair]) : "-", victimPair >= 0 ? Where(lv.monE[victimPair]) : "-", OldCorpsesAfter(), oldWas, level.killed_monsters, killsWas));
		// an item taken on the eve (one that counts AFTER, if there is one): gone AFTER, counted once for him
		if (At())
		{
			takenPair = ItemPair(true);
			if (takenPair < 0) takenPair = ItemPair(false);
			taken = takenPair >= 0 ? Inventory(lv.itemE[takenPair]) : null;
			countsAfter = takenPair >= 0 && lv.itemA[takenPair].bCountItem;
			foundWas = level.found_items; pFoundWas = mo.player.itemcount;
			takenName = ItemS(taken, 2);
			if (taken) PoseOnItem(mo, taken);
		}
		if (At()) mo.TryMove(mo.pos.xy + (2, 0), 0);
		if (Seg(10) && tt == 9)
		{
			bool gone = takenPair >= 0 && !lv.itemE[takenPair] && !lv.itemA[takenPair] && (!taken || taken.owner == mo);
			int want = countsAfter ? 1 : 0;
			Check("warItemTakenOnTheEveGoneAfter", gone && lv.twinTakes >= 1, takenName .. String.Format("; the eve's %s, AFTER's %s", takenPair >= 0 ? ItemS(lv.itemE[takenPair], 2) : "-", takenPair >= 0 ? ItemS(lv.itemA[takenPair], 1) : "-"));
			Check("warItemTakenOnTheEveCountedOnce", level.found_items == foundWas + want && mo.player.itemcount == pFoundWas + want,
				String.Format("AFTER's counts %d; found %d (was %d), his %d (was %d), of %d", countsAfter, level.found_items, foundWas, mo.player.itemcount, pFoundWas, level.total_items));
			mo.A_SetHealth(100);
		}
		// an item taken AFTER: still on the eve, where it lay; taken there too, it is not counted again
		if (At())
		{
			takenPair2 = ItemPair(true);
			if (takenPair2 < 0) takenPair2 = ItemPair(false);
			Actor a = takenPair2 >= 0 ? lv.itemA[takenPair2] : null;
			countsAfter = a && a.bCountItem;
			if (takenPair2 >= 0) eveItemAt = lv.itemE[takenPair2].pos;
			foundWas = level.found_items;
			takenName = ItemS(a, 1);
			if (a) PoseOnItem(mo, a);
		}
		if (At()) mo.TryMove(mo.pos.xy + (2, 0), 0);
		if (Seg(10) && tt == 9)
		{
			Actor a = takenPair2 >= 0 ? lv.itemA[takenPair2] : null, e = takenPair2 >= 0 ? lv.itemE[takenPair2] : null;
			Check("warItemTakenAfterStillOnTheEve", takenPair2 >= 0 && Map27.Gone(a) && e && !Map27.Gone(e) && (e.pos - eveItemAt).Length() < 0.01 && level.found_items == foundWas + (countsAfter ? 1 : 0),
				takenName .. String.Format(" taken AFTER: AFTER's %s, the eve's %s; found %d (was %d)", ItemS(a, 1), ItemS(e, 2), level.found_items, foundWas));
			if (e) PoseOnItem(mo, e);
			foundWas = level.found_items;
		}
		if (At()) mo.TryMove(mo.pos.xy + (2, 0), 0);
		if (Seg(10) && tt == 9)
		{
			Actor e = takenPair2 >= 0 ? lv.itemE[takenPair2] : null;
			Check("warItemTakenAgainOnTheEveCountedOnce", takenPair2 >= 0 && Map27.Gone(e) && level.found_items == foundWas, String.Format("the eve's %s; found %d (was %d before it)", ItemS(e, 2), level.found_items, foundWas));
			mo.A_SetHealth(100);
		}
		// a save and a load: what the eve did AFTER is kept (the old corpse, the twin gone, the item gone); a kill on the
		// eve made after the save is undone by the load; after it, a kill on the eve is carried AFTER as before
		if (At())
		{
			Calm(mo);
			PoseK(mo, 2, -1300, -768, 180);
			sOldAt = (0, 0, 0);
			if (cacoPair >= 0 && lv.oldA[cacoPair]) sOldAt = lv.oldA[cacoPair].pos;
			sKills = level.killed_monsters; sOld = OldCorpsesAfter(); sFound = level.found_items; sPairs = lv.monA.Size();
			p2 = LivePair("Cacodemon");
			if (p2 < 0) p2 = LivePair();
			Info(String.Format("saving: the eve's kill (pair %d) %s; to be killed after the save: pair %d, ", cacoPair, OldS(cacoPair), p2) .. (p2 >= 0 ? Where(lv.monE[p2]) : "none"));
			CVar.FindCVar("ajar_flipsave").SetInt(1);
			warUnloaded = true;
		}
		if (Seg(3000))
		{
			int ph = CVar.FindCVar("ajar_flipphase").GetInt();
			if (ph == 1 && !afterSave && warUnloaded)
			{
				afterSave = true;
				if (p2 >= 0) KillQuiet(lv.monE[p2], mo);
				Info("saved; since the save the eve's pair " .. p2 .. " killed: AFTER's twin " .. (p2 >= 0 && lv.monA[p2] ? "still there" : "gone") .. String.Format("; killed %d", level.killed_monsters));
				CVar.FindCVar("ajar_flipload").SetInt(1);
			}
			if (!warUnloaded && !loadDone && ph == 2)
			{
				loadDone = true;
				AjarThenCorpse c = cacoPair >= 0 ? lv.oldA[cacoPair] : null;
				Check("warLoadKeepsWhatTheEveDid", c && (c.pos - sOldAt).Length() < 0.01 && !lv.monA[cacoPair] && OldCorpsesAfter() == sOld && level.found_items == sFound
					&& takenPair >= 0 && !lv.itemA[takenPair] && !lv.itemE[takenPair] && lv.monA.Size() == sPairs && lv.oldA.Size() == sPairs,
					OldS(cacoPair) .. String.Format(" (saved at (%.0f,%.0f,%.0f)); AFTER's twin %s; old corpses AFTER %d (saved %d); found %d (saved %d); pairs %d (saved %d)",
					sOldAt.x - KX - SHIFT, sOldAt.y - KY, sOldAt.z, cacoPair >= 0 && lv.monA[cacoPair] ? "back" : "gone", OldCorpsesAfter(), sOld, level.found_items, sFound, lv.monA.Size(), sPairs));
				Check("warLoadUndoesTheKillSinceTheSave", p2 >= 0 && lv.monA[p2] && lv.monA[p2].health > 0 && lv.monE[p2] && lv.monE[p2].health > 0 && !lv.oldA[p2] && level.killed_monsters == sKills,
					String.Format("pair %d: AFTER's %s, the eve's %s; killed %d (saved %d)", p2, p2 >= 0 ? Where(lv.monA[p2]) : "-", p2 >= 0 ? Where(lv.monE[p2]) : "-", level.killed_monsters, sKills));
				tic = cur - 1;      // (on at once to what follows)
			}
		}
		// after the load (the pairs as saved): the tenant killed after the save (a cacodemon if one was left) is killed
		// AFTER: its twin on the eve alive, unhurt, where it was, nothing counted for it there; then killed on the eve too:
		// AFTER's fresh corpse gives way to the old one, the count as it was
		if (At())
		{
			Calm(mo);
			afterPair = p2;
			Actor e = afterPair >= 0 ? lv.monE[afterPair] : null;
			if (e) { eAt = e.pos; eHp = e.health; }
			killsWas = level.killed_monsters; twinWas = lv.twinKills;
			if (afterPair >= 0) { Info("killed AFTER: " .. Where(lv.monA[afterPair]) .. "; its twin on the eve " .. Where(e)); KillQuiet(lv.monA[afterPair], mo); }
		}
		if (Seg(40) && tt == 39)
		{
			Actor a = afterPair >= 0 ? lv.monA[afterPair] : null, e = afterPair >= 0 ? lv.monE[afterPair] : null;
			Check("warKilledAfterAliveOnTheEve", afterPair >= 0 && Map27.Dead(a) && e && e.health > 0 && e.health == eHp && (e.pos - eAt).Length() < 1 && !e.bDormant && !lv.oldA[afterPair] && lv.twinKills == twinWas && level.killed_monsters == killsWas + 1,
				String.Format("pair %d: AFTER's %s, the eve's %s hp %d (was %d, %.1f from where it was); killed %d (was %d)", afterPair, a ? Where(a) .. String.Format(" hp %d", a.health) : "gone (no corpse)", Where(e), e ? e.health : 0, eHp, e ? (e.pos - eAt).Length() : -1, level.killed_monsters, killsWas));
		}
		if (At())
		{
			victimPair = afterPair;
			victim = afterPair >= 0 ? lv.monE[afterPair] : null;
			vCorpse = LeavesCorpse(victim);
			freshWas = FreshAfter(); killsWas = level.killed_monsters; oldWas = OldCorpsesAfter();
			Info(String.Format("then killed on the eve; AFTER's fresh corpses %d", freshWas));
			KillQuiet(victim, mo);
			RestStart();
		}
		if (Seg(250) && Rested(victim, 250))
			Check("warThenKilledOnTheEveOldCorpseInstead", victimPair >= 0 && !lv.monA[victimPair] && level.killed_monsters == killsWas && OldOk(victim, victimPair, vCorpse, restPos) && OldCorpsesAfter() == oldWas + (vCorpse ? 1 : 0) && FreshAfter() == freshWas - (vCorpse ? 1 : 0),
				RestS(victim) .. "; " .. OldS(victimPair) .. String.Format("; killed %d (was %d); old corpses AFTER %d (were %d); fresh corpses AFTER %d (were %d)", level.killed_monsters, killsWas, OldCorpsesAfter(), oldWas, FreshAfter(), freshWas));
		// AFTER, just inside The Chasm (put down there): what was done on the eve is so
		if (At()) { Calm(mo); PoseAt(mo, AX + CH, 40, false); }
		if (Seg(5) && tt == 4)
		{
			AjarThenCorpse c = cacoPair >= 0 ? lv.oldA[cacoPair] : null;
			Actor e = cacoPair >= 0 ? lv.monE[cacoPair] : null;
			Check("warAfterTheEvesKillAnOldCorpse", cacoPair >= 0 && !lv.monA[cacoPair] && c && e && (c.pos.xy - (e.pos.xy - (SHIFT, 0))).Length() < 1 && TimeOf(c) == AjarHinge.AFTER && TimeOf(mo) == AjarHinge.AFTER, OldS(cacoPair) .. "; the eve's " .. Where(e));
			Check("warAfterTheEvesItemGone", takenPair >= 0 && !lv.itemA[takenPair], "");
			Check("warAfterNoneAsleep", NoneAsleep(0) && NoneAsleep(1), Tenants27(0) .. " | " .. Tenants27(1));
		}
		// a pit raised AFTER (one of id's lines for pit 63 or 25 set off AFTER by script, as he would by walking or USE):
		// not raised on the eve, its line there still live
		if (At())
		{
			backPair = FindBackPair();
			Line l = backPair >= 0 ? lv.lineA[backPair] : null;
			if (l)
			{
				backSec = Tagged27(l.args[0]);
				backSecE = Tagged27(l.args[0] + Map27.EVE_TAGS);
				backZA = FZ(backSec); backZE = FZ(backSecE);
				Vector2 m = (l.v1.p + l.v2.p) / 2;
				Pose(mo, m.x, m.y, 0);
				bool ok = l.Activate(mo, 0, (l.activation & SPAC_Use) ? SPAC_Use : SPAC_Cross);
				Info(String.Format("AFTER's line %d (special %d, tag %d) set off: %d", l.Index(), lv.lineE[backPair].special, l.args[0], ok));
			}
		}
		if (Seg(100) && tt == 99)
		{
			Line a = backPair >= 0 ? lv.lineA[backPair] : null, e = backPair >= 0 ? lv.lineE[backPair] : null;
			double za = backSec ? FZ(backSec) : 0, ze = backSecE ? FZ(backSecE) : 0;
			Check("warPitRaisedAfterNotOnTheEve", backSec && backSecE && za > backZA + 8 && abs(ze - backZE) < 0.5, String.Format("sector %d AFTER %.0f (was %.0f), its twin on the eve %.0f (was %.0f)", backSec ? backSec.Index() : -1, za, backZA, ze, backZE));
			Check("warLineSpentAfterLiveOnTheEve", a && e && !a.special && e.special, String.Format("line %d AFTER special %d, line %d on the eve %d", a ? a.Index() : -1, a ? a.special : -1, e ? e.Index() : -1, e ? e.special : -1));
		}
		// a pit raised on the eve (id's line 1093 walked there): raised AFTER with it, the line spent at both times
		if (At()) { zE54 = FZ(Tagged27(40031)); Calm(mo); mo.player.cheats |= CF_GODMODE; PoseK(mo, 2, -1916, -1180, 270); Path("-1916,-1240", 2, true); }
		if (Seg(100) && tt == 99)
		{
			double ze = FZ(Tagged27(40031)), za = FZ(Tagged27(30031));
			Check("warPitRaisedOnTheEveRaisedAfter", ze > zE54 + 8 && abs(za - ze) < 0.5 && !Raiser54Live(1) && !Raiser54Live(2), String.Format("pit 54 on the eve %.0f (was %.0f), AFTER %.0f; line 1093 live AFTER %d, on the eve %d", ze, zE54, za, Raiser54Live(1), Raiser54Live(2)));
		}
		if (Seg(1150) && tt == 1149)
		{
			Check("warPit54UpAtBothTimes", abs(FZ(Tagged27(40031))) < 0.5 && abs(FZ(Tagged27(30031))) < 0.5 && lv.padOff[2] && lv.padOff[5], String.Format("pit 54 on the eve %.0f, AFTER %.0f; its pad done AFTER %d, on the eve %d; pads done in all %d (pits 63, 25 AFTER at %.0f, %.0f, on the eve %.0f, %.0f)", FZ(Tagged27(40031)), FZ(Tagged27(30031)), lv.padOff[2], lv.padOff[5], lv.padsOff, FZ(Tagged27(30014)), FZ(Tagged27(30030)), FZ(Tagged27(40014)), FZ(Tagged27(40030))));
			// every pair: AFTER's sector at the higher of its own and the eve's; a line spent on the eve spent AFTER, the
			// one spent AFTER live on the eve
			string s = "";
			bool ok = true;
			for (int i = 0; i < lv.secA.Size(); i++)
			{
				double za = FZ(lv.secA[i]), ze = FZ(lv.secE[i]);
				if (za < ze - 0.5 || (lv.secA[i] != backSec && abs(za - ze) > 0.5) || (lv.secA[i] == backSec && za <= ze)) ok = false;
				s = s .. String.Format("sector %d: AFTER %.0f (was %.0f), the eve %.0f (was %.0f); ", lv.secA[i].Index(), za, secZA[i], ze, secZE[i]);
			}
			for (int i = 0; i < lv.lineA.Size(); i++) if ((!lv.lineE[i].special && lv.lineA[i].special) || (i == backPair && !lv.lineE[i].special)) ok = false;
			Check("warForwardOnlyEveryPair", ok, s .. RaisersS());
		}
		// the rest killed on the eve (by script): nothing of them alive AFTER, their twins alive there counted once, an
		// old corpse AFTER for each that leaves a corpse
		if (At())
		{
			killsWas = level.killed_monsters; oldWas = OldCorpsesAfter();
			int restWant = 0, corpsesWant = 0;
			for (int i = 0; i < lv.monA.Size(); i++)
			{
				Actor e = lv.monE[i], a = lv.monA[i];
				if (!e || e.health <= 0) continue;
				if (a && a.health > 0) restWant++;
				if (LeavesCorpse(e)) corpsesWant++;
				KillQuiet(e, mo);
			}
			restKills = restWant; restCorpses = corpsesWant;
		}
		if (Seg(120) && tt == 119)
		{
			int left = 0, after = 0;
			for (int i = 0; i < lv.monA.Size(); i++) { if (!Map27.Dead(lv.monE[i])) left++; if (lv.monA[i]) after++; }
			Check("warRestKilledOnTheEveNoneAfter", left == 0 && after == 0 && level.killed_monsters == killsWas + restKills && OldCorpsesAfter() == oldWas + restCorpses,
				String.Format("alive on the eve %d, AFTER's left %d; killed %d (was %d, %d more wanted); old corpses AFTER %d (were %d, %d more wanted); ", left, after, level.killed_monsters, killsWas, restKills, OldCorpsesAfter(), oldWas, restCorpses) .. Tenants27(0) .. " | " .. Tenants27(1));
			Info(String.Format("carried forward: eve deaths %d, items %d, raises %d, lines spent %d, secrets %d; level kills %d of %d", lv.twinKills, lv.twinTakes, lv.twinRaises, lv.twinSpent, lv.twinSecrets, level.killed_monsters, level.total_monsters));
		}
		// the exit's door fetched from the far platform on the eve and carried back out into the octagon
		if (At()) { PoseK(mo, 2, -1110, -772, 180); mo.player.cheats |= CF_GODMODE | CF_NOTARGET; KillEveCompany(); }     // (the leaf's company: one may stand in the opening)
		GoK("warEveLedgesOut", Ledge(), 2, 900, -2944, 448);
		if (At()) TakeOnPlatform(mo, door[3]);
		if (At()) Check("warTakeTheExitsDoor", h.carried == door[3], SaidNow());
		GoK("warEveLedgesBack", LedgeBack() .. ";" .. CorridorToGate(CH), 2, 1100, -860, GateFrontY(CH));
		Walk(mo, "warEveOutWithTheExitsDoor", EX + CH, EF + 3, 30);
		if (At()) Check("warExitsDoorInTheOctagon", h.carried == door[3] && TimeOf(mo) == AjarHinge.EVE && !InChasm(mo, 2), Where(mo));
		if (tic == cur + 4) CVar.FindCVar("ajar_done").SetInt(1);     // (the cfg quits on it, once map27Done is said: at cur + 2, WorldTick)
	}
	int restKills, restCorpses;
	// a pair of id's raising lines, live at both times and not repeatable, that raise pit 63 or 25 (not 54: line 1093 is
	// walked on the eve), -1 none
	int backPair;
	Sector backSec, backSecE;
	double backZA, backZE;
	int FindBackPair()
	{
		for (int pass = 0; pass < 2; pass++)
			for (int i = 0; i < lv.lineA.Size(); i++)
			{
				Line a = lv.lineA[i], e = lv.lineE[i];
				int tag = a.args[0];
				if (!a.special || !e.special || (a.flags & Line.ML_REPEAT_SPECIAL) || tag == 30031) continue;
				if (pass == 0 && tag != 30014 && tag != 30030) continue;
				return i;
			}
		return -1;
	}
	string RaisersS()
	{
		string s = "";
		for (int i = 0; i < lv.lineA.Size(); i++)
		{
			Line a = lv.lineA[i], e = lv.lineE[i];
			Vector2 m = (a.v1.p + a.v2.p) / 2 - K(0, 0, 1);
			s = s .. String.Format("%d / %d at (%.0f,%.0f) tag %d act %d%s: %d, %d; ", a.Index(), e.Index(), m.x, m.y, a.args[0], a.activation, (a.flags & Line.ML_REPEAT_SPECIAL) ? " repeat" : "", a.special, e.special);
		}
		return s;
	}
	int CountingItems() { int n = 0; for (int i = 0; i < lv.itemA.Size(); i++) if (lv.itemA[i] && lv.itemA[i].bCountItem) n++; return n; }

	// === MODE=12: The Chasm at war, views (tools/smoke_MAP27_12.cfg takes the screenshots) ============================
	Actor vCaco;
	void WarViews27(Actor mo)
	{
		if (tic == 8) { HangIn(door[CH], EF + 3, mo); h.carried = null; PoseV(mo, Off(EF + 3, 160), InAngle(EF + 3) + 180); }
		if (tic == 14)
		{
			// the eve's tenants (live: the player is on the eve), three of them in view beyond the door
			vCaco = Alive(1, "Cacodemon");
			static const double ax[] = { -1300, -1450, -1450 };      // (over the pit at the ledges' height; the cacodemon is killed in corridor 50, its floor)
			static const double ay[] = { -712, -640, -880 };
			Array<Actor> put;
			if (vCaco) put.Push(vCaco);
			for (int i = 0; i < lv.monA.Size() && put.Size() < 3; i++) { Actor a = lv.monE[i]; if (a && a.health > 0 && a != vCaco) put.Push(a); }
			for (int n = 0; n < put.Size(); n++)
			{
				Vector2 p = K(ax[n], ay[n], 2);
				put[n].SetOrigin((p, max(FloorAt(p), 0) + 8), false);
				put[n].angle = 0;
			}
			Info("views: the eve's tenants " .. Tenants27(1));
		}
		V(mo, 0, Off(EF + 3, 160), InAngle(EF + 3) + 180, "the eve: from the octagon through the left leaf hung in doorway 3: the gatehouse, The Chasm's");
		V(mo, 1, K(-960, -768, 2), 180, "the eve: just inside The Chasm, from the gatehouse's passage: corridor 50, its tenants in sight");
		if (tic == 20 + 70 + 6 && vCaco) { Vector2 p = K(-1150, -736, 2); vCaco.SetOrigin((p, FloorAt(p) + 8), false); vCaco.DamageMobj(null, mo, vCaco.health + 100, 'None'); Info("the eve's cacodemon killed: " .. Where(vCaco)); }     // (no thrust: it falls where it was)
		V(mo, 2, K(-960, -768, 2), 180, "the eve: the same, its cacodemon killed");
		V(mo, 3, K(-960, -768, 1), 180, "AFTER: the same spot: the cacodemon killed on the eve lies AFTER as an old corpse (ten years dead)");
		if (tic == 20 + 70 * 3 + 2)
		{
			int i = vCaco ? Pair(vCaco) : -1;
			Actor a = i >= 0 ? lv.monA[i] : null;
			AjarThenCorpse c = i >= 0 ? lv.oldA[i] : null;
			Info("views: AFTER's cacodemon " .. (a ? Where(a) .. String.Format(" hp %d", a.health) : "gone") .. "; its old corpse " .. (c ? Where(c) : "none") .. "; the eve's " .. (vCaco ? Where(vCaco) : "none"));
		}
	}

	// === MODE=13: the eve's furniture as bodies ===================================================================
	Vector2 Eb(double x, double y) { return E(x, y); }
	void Bodies27(Actor mo)
	{
		// Vadim's play notes (2026-12-06, "Map27 decoration issues"): his screenshots' places, as near as found
		V(mo, 0, Eb(-560, 1860), 300, "the eve, G1: the corridor south's notice board and bench (his note_image3)");
		V(mo, 1, Eb(615, 450), 92, "the eve, G5: the gallery north, a bench on its east wall (his note_image1)");
		V(mo, 2, Eb(-620, 1990), 8, "the eve, G1: SAFETY FIRST (his note_image5)");
		V(mo, 3, Eb(-1282, -945), 180, "the eve, G13: the OUTPUT chart, the desk (his note_image7)");
		V(mo, 4, Eb(-680, 1360), 15, "the eve, G1: NO ADMITTANCE / PASSES MUST BE SHOWN (his note_image4)");
		V(mo, 5, Eb(-1364, -1098), 182, "the eve, G13: the office desk (his note_image2)");
		V(mo, 6, Eb(1170, 1965), 182, "the eve, G6: the trestles in the store's north aisle (his note_image6)");
		// a store bench's top from its bay's mouth (MODE 9's view 109): which way a flat sprite lies
		V(mo, 7, Eb(1280, 2116), 90, "the eve, G6: inside bay 5's mouth before its bench, down along it", 30);
		// each kind of body from a slant (about 40 degrees off its front) and from the front (tools: the scratch
		// views.py chose cameras clear of walls and blocks)
		V(mo, 8, Eb(-1299, 2134), 130, "the eve, G1: the desk from a slant", 12);
		V(mo, 9, Eb(-1376, 2106), 90, "the eve, G1: the desk from the front", 12);
		V(mo, 10, Eb(-1366, -1029), 220, "the eve, G13: the desk from a slant", 12);
		V(mo, 11, Eb(-1338, -1106), 180, "the eve, G13: the desk from the front", 12);
		V(mo, 12, Eb(123, -202), 50, "the eve, G10: the deskbare from a slant", 12);
		V(mo, 13, Eb(200, -230), 90, "the eve, G10: the deskbare from the front", 12);
		V(mo, 14, Eb(486, 281), 220, "the eve, G5: the bench from a slant", 12);
		V(mo, 15, Eb(514, 204), 180, "the eve, G5: the bench from the front", 12);
		V(mo, 16, Eb(-1134, 255), 265, "the eve, G4: the bench from a slant", 12);
		V(mo, 17, Eb(-1060, 220), 225, "the eve, G4: the bench from the front", 12);
		V(mo, 18, Eb(-87, 1528), 130, "the eve, G2: the tableset from a slant", 12);
		V(mo, 19, Eb(-164, 1556), 90, "the eve, G2: the tableset from the front", 12);
		V(mo, 20, Eb(152, 2067), 40, "the eve, G2: the counter from a slant", 12);
		V(mo, 21, Eb(144, 2144), 0, "the eve, G2: the counter from the front", 12);
		V(mo, 22, Eb(-589, 312), 310, "the eve, G4: the countershort from a slant", 12);
		V(mo, 23, Eb(-512, 340), 270, "the eve, G4: the countershort from the front", 12);
		V(mo, 24, Eb(-1271, 1350), 355, "the eve, G3: the pump from a slant");
		V(mo, 25, Eb(-1228, 1443), 315, "the eve, G3: the pump from the front");
		V(mo, 26, Eb(937, 2025), 310, "the eve, G6: the trestles from a slant", 12);
		V(mo, 27, Eb(1014, 2053), 270, "the eve, G6: the trestles from the front", 12);
		V(mo, 28, Eb(672, 2047), 310, "the eve, G6: the timberrack from a slant");
		V(mo, 29, Eb(768, 2082), 270, "the eve, G6: the timberrack from the front");
		V(mo, 30, Eb(1267, 1577), 310, "the eve, G6: the partstrolley from a slant", 12);
		V(mo, 31, Eb(1344, 1605), 270, "the eve, G6: the partstrolley from the front", 12);
		V(mo, 32, Eb(2133, 1380), 50, "the eve, G7: the readtable from a slant", 12);
		V(mo, 33, Eb(2146, 1472), 0, "the eve, G7: the readtable from the front", 12);
		V(mo, 34, Eb(2123, 1559), 50, "the eve, G7: the cardcab from a slant", 12);
		V(mo, 35, Eb(2200, 1531), 90, "the eve, G7: the cardcab from the front", 12);
		V(mo, 36, Eb(2163, 1304), 140, "the eve, G7: the boxfiles from a slant");
		V(mo, 37, Eb(2048, 1300), 90, "the eve, G7: the boxfiles from the front");
		V(mo, 38, Eb(83, -1496), 310, "the eve, G9: the case from a slant", 12);
		V(mo, 39, Eb(160, -1468), 270, "the eve, G9: the case from the front", 12);
		V(mo, 40, Eb(66, -372), 220, "the eve, G10: the switchboard from a slant");
		V(mo, 41, Eb(101, -468), 180, "the eve, G10: the switchboard from the front");
		V(mo, 42, Eb(129, -480), 40, "the eve, G10: the cabinet from a slant");
		V(mo, 43, Eb(94, -384), 0, "the eve, G10: the cabinet from the front");
		V(mo, 44, Eb(-1728, -178), 231, "the eve, G12: the coal from a slant", 12);
		V(mo, 45, Eb(-1686, -248), 191, "the eve, G12: the coal from the front", 12);
		V(mo, 46, Eb(-1251, -69), 105, "the eve, G12: the lathe from a slant", 12);
		V(mo, 47, Eb(-1333, -61), 65, "the eve, G12: the lathe from the front", 12);
		V(mo, 48, Eb(-1426, 109), 126, "the eve, G12: the drums from a slant", 12);
		V(mo, 49, Eb(-1505, 86), 86, "the eve, G12: the drums from the front", 12);
		V(mo, 50, Eb(-1627, 811), 40, "the eve, G12: the workbench from a slant", 12);
		V(mo, 51, Eb(-1655, 888), 0, "the eve, G12: the workbench from the front", 12);
		V(mo, 52, Eb(-1466, -880), 62, "the eve, G13: the filing from a slant");
		V(mo, 53, Eb(-1420, -930), 90, "the eve, G13: the filing from the front");
		// Vadim's play notes of 2026-12-08 (firepoint.png, pipes_way117.png, cistern_gauges.png): the fire point, the
		// boiler house's feed along the cistern's walk and the way 117, the gauge board, the canteen's pans (eve27.py
		// firepoint, pipe_run, g3, pans): each square on, from about 40 degrees on each side, and from where he stood
		V(mo, 54, Eb(-640, 1986), 180, "the eve, G1: the fire point, square on");
		V(mo, 55, Eb(-676, 2063), 220, "the eve, G1: the fire point from 40 degrees north");
		V(mo, 56, Eb(-676, 1909), 140, "the eve, G1: the fire point from 40 degrees south");
		V(mo, 57, Eb(-600, 1900), 162, "the eve, G1: the fire point as first seen down the corridor (his firepoint.png)");
		V(mo, 58, Eb(160, 2130), 90, "the eve, G2: the pans and jars, square on", -15);
		V(mo, 59, Eb(109, 2179), 50, "the eve, G2: the pans from 40 degrees west", -12);
		V(mo, 60, Eb(224, 2163), 130, "the eve, G2: the pans from 40 degrees east", -12);
		V(mo, 61, Eb(-300, 1900), 36, "the eve, G2: the pans as first seen from the alcove's mouth", -5);
		V(mo, 62, Eb(-1161, 1455), 315, "the eve, G3: the gauge board, the run and the pump, square on (his cistern_gauges.png)");
		V(mo, 63, Eb(-1140, 1411), 355, "the eve, G3: the gauge board from 40 degrees south-west");
		V(mo, 64, Eb(-1040, 1511), 275, "the eve, G3: the gauge board from 40 degrees north-east");
		V(mo, 65, Eb(-1233, 1318), 355, "the eve, G3: the pump's riser and its branch into the feed from a slant", -8);
		V(mo, 66, Eb(-1080, 1470), 15, "the eve, G3: the run's north-east end at the pool, where it turns into the wall", -14);
		V(mo, 67, Eb(-1250, 1290), 236, "the eve, G3: the run round the walls 557 and 558 to the doorway into the way 117", -5);
		V(mo, 68, Eb(-1450, 1300), 255, "the eve, G3: through the doorway into the way 117: both runs turning into the wall at its jambs", -5);
		V(mo, 69, Eb(-1580, 1060), 250, "the eve, G12: the way 117 looking south (his pipes_way117.png)");
		V(mo, 70, Eb(-1575, 856), 180, "the eve, G12: the run on the way's west wall 564, square on", -10);
		V(mo, 71, Eb(-1611, 920), 220, "the eve, G12: the run on 564 from 40 degrees north", -8);
		V(mo, 72, Eb(-1611, 792), 140, "the eve, G12: the run on 564 from 40 degrees south", -8);
		V(mo, 73, Eb(-1600, 820), 225, "the eve, G12: the run round the outside corner at (-1688, 728) from the north-east", -8);
		V(mo, 74, Eb(-1700, 560), 80, "the eve, G12: the outside corner at (-1688, 728) from the south", -8);
		V(mo, 75, Eb(-1730, 420), 262, "the eve, G12: the run's end at the doorway into the cellar 118", -5);
		V(mo, 76, Eb(-1560, 1040), 92, "the eve, G12: the run's end at the doorway to the cistern's walk", -5);
		V(mo, 77, Eb(-850, 1610), 228, "the eve, G3: the run's north-east end from the pool, beyond it", -14);
		cur = 20 + 70 * 77 + 30;
	}

	// === MODES 18 to 23: the gate in MAP27 (hinge.zs's gate; the gate lab's G1 to G7 and its save, gatetest.zs, in
	// MAP27's places). Steps as gatetest.zs's: each S() one step, Next() ends it. MAP10's numbers: the row's frames
	// ROW_E .. ROW_E + 2 (147..149; AFTER 127..129) in the south-east hall's east wall, x 2000, y 192..320, 64..192,
	// -64..64 (their front west); the leaves' far sides LF_E .. LF_E + 2 (348..350) in the gatehouse's west wall, x 1128,
	// y 3968..4096, 3840..3968, 3712..3840 (their front east): the row + (-856, 3776)
	const GY = 3776;
	int comingMade;
	string comingLine;
	void Gate27(Actor mo, int mode)
	{
		if (tic == 1)
		{
			st = 1; stT = -1;
			if (mode >= 19 && mode <= 22) mo.player.cheats &= ~CF_NOTARGET;
		}
		sn = 0;
		if (mode == 18) G27Gate(mo);
		else if (mode == 19) G27Tenant(mo);
		else if (mode == 20) G27Refuse(mo);
		else if (mode == 21) G27Wall(mo);
		else if (mode == 22) G27Save(mo);
		else if (mode == 23) G27Views(mo);
		else if (mode == 41) G27RowLeaf(mo);
		stT++;
		gMax = max(gMax, TenantsAlive());
		// the line said as each tenant came
		if (hg.tenantsMade != comingMade) { comingMade = hg.tenantsMade; comingLine = h.said; }
		if (mode <= 21 && st > sn && !gateDone)
		{
			gateDone = true;
			Info(String.Format("gate: tenants made %d, most alive at once %d, refusals %d, wall changes %d, hole held open %d tics, the line said %d times", hg.tenantsMade, gMax, hg.gateRefusals, hg.holeChanges, hg.holeStuck, hg.comingSays));
			Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);
			CVar.FindCVar("ajar_done").SetInt(1);
		}
	}
	// the Flip hung twice in the bare doorway (by script): onto PINK, the hall (the way out of the hall into the night room)
	void FlipOntoTheHall(Actor mo)
	{
		HangIn(flip, BR_E, mo); h.carried = null;
		HangIn(flip, BR_E, mo); h.carried = null;
	}
	// a run across the row (from the hall: east; from the gatehouse: west), posed at p facing ang, walking 40 tics
	void Run27(Actor mo, string name, Vector2 p, double ang, bool toGate, double wantY = 1e9, bool check = true)
	{
		if (!S()) return;
		if (!WalkFor(mo, p, ang, 40)) return;
		bool there = toGate ? AjarHinge.InGatehouse(mo.pos.xy, AjarHinge.EVE) : InHallE(mo);
		bool home = toGate ? InHallE(mo) : AjarHinge.InGatehouse(mo.pos.xy, AjarHinge.EVE);
		bool trapped = Trapped(mo);
		bool yok = wantY > 1e8 || abs(mo.pos.y - wantY) < 1.5;
		if (there) runsCrossed++; else runsStopped++;
		if (trapped) runsTrapped++;
		if (there && !yok) runsWrong++;
		string info = String.Format("%s; %s%s", Where(mo), there ? "crossed" : home ? "stopped, still where it began" : "elsewhere", trapped ? ", TRAPPED" : "");
		if (check) Check(name, there && yok && !trapped, info);
		else Info(name .. ": " .. info);
		Next();
	}

	// the row on the eve with leaves a, b, c in its frames (0: none): each drawn, its new picture by its kind, open at the
	// frame's first jamb by the full 115 degrees, as wide and as high as the opening (leaf.zs PoseLeaf), no light; and its old
	// self AFTER in the same frame at the same place less the time's shift, the same angle and scale. "": all so
	string RowLeaves(int a, int b, int c)
	{
		static const name eve[] = { 'AJGA', 'AJGB', 'AJGC' };
		string bad = "";
		for (int i = 0; i < 3; i++)
		{
			int k = i == 0 ? a : i == 1 ? b : c;
			AjarDoor d = F(ROW_E + i).door, o = F(ROW_A + i).door;
			if (!k) { if (d) bad = bad .. String.Format("a door in frame %d; ", i + 1); continue; }
			if (!d || d != Leaf(k)) { bad = bad .. String.Format("leaf %d not in frame %d; ", k, i + 1); continue; }
			let r = AjarLeafRoom.Of(d.frame);
			Vector2 u = r.Way(false, AjarLeafRoom.OPEN), p = r.Hinge(false) + u * 64;
			if (d.bInvisible || d.sprite != Actor.GetSpriteIndex(eve[k - 1]) || d.glowR) bad = bad .. String.Format("leaf %d not drawn as itself; ", k);
			if ((d.pos.xy - p).Length() > 0.01 || abs(Actor.DeltaAngle(d.angle, VectorAngle(u.x, u.y) + 90)) > 0.01 || abs(d.Scale.X - 2) > 0.01 || abs(d.Scale.Y - 128.0 / 96) > 0.01)
				bad = bad .. String.Format("leaf %d not at its pose (wanted (%.1f,%.1f)); ", k, p.x, p.y);
			if (!o || !o.IsOld() || o.oldOf != d || o.bInvisible || (o.pos - d.pos + (SHIFT, 0, 0)).Length() > 0.01 || abs(Actor.DeltaAngle(o.angle, d.angle)) > 0.01 || (o.Scale - d.Scale).Length() > 0.001)
				bad = bad .. String.Format("leaf %d's old self AFTER elsewhere: ", k) .. DoorS(o) .. "; ";
		}
		return bad;
	}

	// === MODE=41: the gate's leaf drawn in the row on the eve ===================================================
	int useOwn[3], useWrong, hangWrong;
	void G27RowLeaf(Actor mo)
	{
		static const int perm[] = { 1, 2, 3,  1, 3, 2,  2, 1, 3,  2, 3, 1,  3, 1, 2,  3, 2, 1,  1, 0, 0,  0, 1, 0,  0, 0, 1,  0, 2, 0,  3, 0, 0,  1, 0, 3 };
		static const string kind[] = { "left", "middle", "right" };
		for (int p = 0; p < 12; p++)
			if (S())
			{
				int a = perm[3 * p], b = perm[3 * p + 1], cc = perm[3 * p + 2];
				KillEveCompany();
				Arrange(a, b, cc, true);
				Check(String.Format("rowDrawn%d%d%d", a, b, cc), RowLeaves(a, b, cc) == "", RowLeaves(a, b, cc));
				Next();
			}
		// a door not a leaf, put in the row by script past the row's own refusal: not drawn, its box at the frame's middle
		if (S())
		{
			KillEveCompany();
			Arrange(0, 0, 0, true);
			AjarDoor x = door[3];
			Carry(x);
			h.carried = null;
			h.Hang(x, F(ROW_E + 1));
			Check("xNotDrawnInTheRow", x.frame == F(ROW_E + 1) && x.bInvisible && (x.pos.xy - Off(ROW_E + 1, 20)).Length() < 0.01, DoorS(x));
			Carry(x);
			h.carried = null;
			Next();
		}
		// the gate whole, each leaf by USE from straight before its own opening: 48 and 24 out from the mouth (x 1984), at the
		// opening's middle and its north and south quarter; from 96 out (the opening out of reach) and looking at the leaf itself
		// from the same spots: told, not checked
		for (int look = 0; look < 2; look++)
			for (int i = 0; i < 3; i++)
			{
				for (int s = 0; s < 9; s++)
					if (S())
					{
						KillEveCompany();
						Arrange(1, 2, 3, true);
						int off = s < 3 ? 48 : s < 6 ? 24 : 96, dy = (s % 3) == 0 ? 0 : (s % 3) == 1 ? 32 : -32;
						Vector2 at = E(1984 - off, 256 - 128 * i + dy);
						AjarDoor own = Leaf(i + 1);
						Pose(mo, at.x, at.y, look ? VectorAngle(own.pos.x - at.x, own.pos.y - at.y) : 0);
						h.said = "";
						PressUse(mo);
						string took = !h.carried ? "nothing" : h.carried == own ? "its own" : "ANOTHER: the " .. (h.carried == Leaf(1) ? "left" : h.carried == Leaf(2) ? "middle" : h.carried == Leaf(3) ? "right" : "?");
						if (!look && s < 6 && h.carried == own) useOwn[i]++;
						if (!look && s < 6 && h.carried != own) useWrong++;
						Info(String.Format("row use, %s: %s's opening, %d out, %s: takes %s; ", look ? "looking at the leaf" : "straight", kind[i], off, dy == 0 ? "middle" : dy > 0 ? "north quarter" : "south quarter", took) .. SaidNow());
						Next();
					}
				if (!look && S()) { Check(String.Format("%sLeafTakenFromBeforeItsOpening", kind[i]), useOwn[i] > 0, String.Format("%d of 6 spots", useOwn[i])); Next(); }
			}
		// the other way: a leaf in the hand, its frame empty, the leaf of the frame south of it hung and standing before the
		// opening's south part: USE straight at the empty frame hangs it there and takes nothing
		for (int i = 0; i < 2; i++)
			for (int s = 0; s < 9; s++)
				if (S())
				{
					KillEveCompany();
					Arrange(0, i ? 0 : 2, 3, true);
					int off = s < 3 ? 48 : s < 6 ? 24 : 96, dy = (s % 3) == 0 ? 0 : (s % 3) == 1 ? 32 : -32;
					Vector2 at = E(1984 - off, 256 - 128 * i + dy);
					AjarDoor own = Leaf(i + 1);
					h.carried = own;
					own.carried = true;
					Pose(mo, at.x, at.y, 0);
					h.said = "";
					PressUse(mo);
					bool hung = own.frame == F(ROW_E + i) && !h.carried;
					if (s < 6 && !hung) hangWrong++;
					Info(String.Format("row hang: the %s leaf into its frame, %d out, %s: %s; ", kind[i], off, dy == 0 ? "middle" : dy > 0 ? "north quarter" : "south quarter", hung ? "hung there" : own.frame ? "SWAPPED into the neighbour's frame" : "nothing") .. SaidNow());
					Next();
				}
		if (S()) { Check("hungFromBeforeItsOpeningWithTheNextLeafStanding", hangWrong == 0, String.Format("%d of 12 spots not", hangWrong)); Next(); }
		// one leaf hung (the middle), saved, taken since, loaded
		if (S())
		{
			if (stT == 0) { KillEveCompany(); Arrange(0, 2, 0, true); Pose(mo, XOf(E(1500, 128)), 128, 0); }
			if (stT == 5) { CVar.FindCVar("ajar_flipsave").SetInt(1); Next(); }
		}
		if (S())
		{
			int ph = CVar.FindCVar("ajar_flipphase").GetInt();
			if (ph == 1 && !gFlag) { gFlag = true; Carry(Leaf(2)); Info("saved; the leaf taken since: " .. DoorS(Leaf(2))); CVar.FindCVar("ajar_flipload").SetInt(1); }
			if (ph == 2)
			{
				Check("drawnAfterALoad", RowLeaves(0, 2, 0) == "" && !h.carried, RowLeaves(0, 2, 0) .. DoorS(Leaf(2)));
				UseAt(mo, ROW_E + 1, 40);
				Check("takenAfterALoad", h.carried == Leaf(2) && Walled(ROW_E + 1), SaidNow());
				Next();
			}
		}
		if (S())
		{
			Info(String.Format("row use, straight: %d of 18 spots take another leaf or none", useWrong));
			Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);
			CVar.FindCVar("ajar_done").SetInt(1);
			Next();
		}
	}

	// === MODE=42: its views ======================================================================================
	void ClearRow27()
	{
		// (Doom's part's company, on the eve and AFTER, and id's in the hall AFTER: out of the shots)
		let ti = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(ti.Next())) if (a.bIsMonster && !lv.IsTenant(a) && (AjarHinge.InHall(a.pos.xy, TimeOf(a)) || AjarHinge.InGatehouse(a.pos.xy, TimeOf(a)))) a.bInvisible = true;
	}
	void RowViews27(Actor mo)
	{
		if (tic == 2) hg.gateSpent = true;
		if (tic > 2) ClearRow27();
		if (Before(0)) Arrange(0, 2, 0, true);
		V(mo, 0, E(1500, 128), 0, "the eve: the middle leaf hung in the row, square on");
		if (Before(1)) Arrange(1, 2, 3, true);
		V(mo, 1, E(1500, 128), 0, "the eve: the gate whole, square on");
		V(mo, 2, E(1880, -200), 80, "the eve: the gate whole, from the south along the wall");
		V(mo, 3, E(1621, 233), 335, "the eve: the gate whole, along the right leaf's own line: the leaves edge-on");
		V(mo, 4, E(1400, 3904), 180, "the eve: the gate whole, from inside the gatehouse, the hall through it");
		if (Before(5)) Arrange(3, 1, 2, true);
		V(mo, 5, E(1500, 128), 0, "the eve: out of order (right, left, middle), its posts, square on");
		V(mo, 6, E(1800, 130), 12, "the eve: out of order, close: the post at the seam of frames 1 and 2 at the foot of its leaf's hinge");
		if (Before(7)) Arrange(1, 2, 3, true);
		V(mo, 7, A(1500, 128), 0, "AFTER: the gate's old leaves, square on");
		if (tic == 20 + 70 * 7 + 60) { Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails); CVar.FindCVar("ajar_done").SetInt(1); }
	}

	// === MODE=43: the three boxes of shells for a pistol start, views ================================================
	void ShellViews27(Actor mo)
	{
		V(mo, 0, A(320, -1168), 0, "AFTER: as he begins: the shotgun and the box of shells by it", 5);
		V(mo, 1, K(-860, -960, 2), 100, "the eve: in the gatehouse from the left leaf: the two boxes before the passage's mouth", 5);
		V(mo, 2, K(-860, -1216, 2), 93, "the eve: the same from the right leaf", 5);
		V(mo, 3, K(-1000, -768, 2), 0, "the eve: from the passage, coming back from the ledges", 5);
		V(mo, 4, K(-860, -960, 1), 100, "AFTER, not taken on the eve: the same two", 5);
		if (tic == 20 + 70 * 4 + 60) { Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails); CVar.FindCVar("ajar_done").SetInt(1); }
	}

	// === MODE=18: the gate (G1, G2, G7 in MAP27) =====================================================================
	void G27Gate(Actor mo)
	{
		if (S())
		{
			Check("gateLeavesAtStart", LeavesAtStart() && Walled(LF_E) && Walled(LF_E + 1) && Walled(LF_E + 2) && !hg.Whole(AjarHinge.EVE) && hg.postsOn == 0, LeavesS() .. "; " .. Line_(LF_E));
			Info("the row: " .. Line_(ROW_E) .. "; " .. Line_(ROW_E + 1) .. "; " .. Line_(ROW_E + 2) .. "; the far sides: " .. Line_(LF_E) .. "; " .. Line_(LF_E + 1) .. "; " .. Line_(LF_E + 2));
			Info(String.Format("the row's front (%.2f,%.2f), the far sides' front (%.2f,%.2f); the row's middle (%.0f,%.0f), the far side's (%.0f,%.0f)", XOf(Inward(ROW_E + 1)), YOf(Inward(ROW_E + 1)), XOf(Inward(LF_E + 1)), YOf(Inward(LF_E + 1)),
				XOf(Mouth(ROW_E + 1)) - 2 * SHIFT, YOf(Mouth(ROW_E + 1)), XOf(Mouth(LF_E + 1)) - 2 * SHIFT, YOf(Mouth(LF_E + 1))));
			Next();
		}
		// each leaf alone in doorway 3 (the octagon): onto its own third of the gatehouse, through and back
		for (int k = 1; k <= 3; k++)
		{
			if (S())
			{
				Arrange(0, 0, 0, true);
				Carry(Leaf(k));
				UseAt(mo, EF + 3, 32);
				Check(String.Format("leaf%dInDoorway3", k), Leaf(k).frame == F(EF + 3) && LinkedTo(EF + 3, LF_E + k - 1) && LinkedTo(LF_E + k - 1, EF + 3) && !hg.Whole(AjarHinge.EVE), SaidNow() .. "; " .. Line_(EF + 3));
				Next();
			}
			if (S() && WalkFor(mo, Off(EF + 3, 48), InAngle(EF + 3) + 180, 32)) { Check(String.Format("leaf%dThrough", k), CameOut(mo, LF_E + k - 1), OutAt(mo, LF_E + k - 1)); Next(); }
			if (S() && WalkFor(mo, Off(LF_E + k - 1, 48), InAngle(LF_E + k - 1) + 180, 32)) { Check(String.Format("leaf%dBack", k), CameOut(mo, EF + 3), OutAt(mo, EF + 3)); Next(); }
		}
		// AFTER: the last (the right leaf in doorway 3) as id's door with the yellow lock, onto its third AFTER
		if (S()) { mo.GiveInventory("YellowCard", 1); UseAt(mo, AF + 3, 32); Next(); }
		if (S() && stT >= 40) { Check("leafOldSelfInDoorway3After", hg.afterState[3] == AjarHinge.S_MOVED && hg.afterOwner[3] == 10 && Opening(DoorSec(AF + 3)) >= 56 && LinkedTo(AF + 3, LF_A + 2), Line_(AF + 3) .. "; " .. Line_(LF_A + 2)); Next(); }
		if (S() && WalkFor(mo, Off(AF + 3, 48), InAngle(AF + 3) + 180, 32)) { Check("leafOldSelfThroughAfter", CameOut(mo, LF_A + 2) && AjarHinge.InGatehouse(mo.pos.xy, AjarHinge.AFTER), OutAt(mo, LF_A + 2)); mo.TakeInventory("YellowCard", 99); Next(); }
		// the gate whole (by script, no tenant: gateSpent): one opening 384 wide
		if (S()) { Arrange(1, 2, 3, true); Next(); }
		if (S())
		{
			Check("wholeLinks", hg.Whole(AjarHinge.EVE) && LinkedTo(ROW_E, LF_E) && LinkedTo(ROW_E + 1, LF_E + 1) && LinkedTo(ROW_E + 2, LF_E + 2) && LinkedTo(LF_E + 1, ROW_E + 1), Line_(ROW_E + 1));
			Check("wholeNoPosts", hg.postsOn == 0, String.Format("%d", hg.postsOn));
			Check("wholeAfterOldSelves", hg.Whole(AjarHinge.AFTER) && LinkedTo(ROW_A + 1, LF_A + 1), Line_(ROW_A + 1));
			Check("leavesDrawnInRow", RowLeaves(1, 2, 3) == "", RowLeaves(1, 2, 3) .. DoorS(Leaf(2)));
			Next();
		}
		// straight across at every y of the 384 (the player's box 32), and back
		for (int y = -44; y <= 300; y += 43) Run27(mo, String.Format("wholeEastAt%d", y), E(1984 - 56, y), 0, true, y + GY);
		for (int y = -44; y <= 300; y += 43) Run27(mo, String.Format("wholeWestAt%d", y), E(1144 + 56, y + GY), 180, false, y);
		Run27(mo, "slantSeam1North", E(1984 - 70, 192 - 40), 30, true);
		Run27(mo, "slantSeam1South", E(1984 - 70, 192 + 40), 330, true);
		Run27(mo, "slantSeam2North", E(1984 - 70, 64 - 40), 30, true);
		Run27(mo, "slantSeam2South", E(1984 - 70, 64 + 40), 330, true);
		Run27(mo, "slantShallowWide", E(1984 - 30, -60), 70, true);
		Run27(mo, "slantBackSeam1", E(1144 + 70, 3968 + 40), 210, false);
		Run27(mo, "slantBackSeam2", E(1144 + 70, 3840 - 40), 150, false);
		if (S()) { Info(String.Format("in order: %d crossed, %d stopped, %d trapped, %d off their place", runsCrossed, runsStopped, runsTrapped, runsWrong)); runsCrossed = runsStopped = runsTrapped = runsWrong = 0; Next(); }
		// the gatehouse's music (MAP24's, The Chasm's) at the step in from the hall on the eve
		if (S() && WalkFor(mo, E(1984 - 56, 128), 0, 40)) { Check("gatehouseMusic", c.playing == (Map27.MusicOn() ? "D_THEDA3" : "AJM_EMY3") && AjarHinge.InGatehouse(mo.pos.xy, AjarHinge.EVE) && lv.InChasm(mo.pos.xy), c.playing .. "; " .. Where(mo)); Next(); }
		// all six orders: the posts; the five out of order: walks at every seam, both ways (none trapped)
		static const int perm[] = { 1, 2, 3,  1, 3, 2,  2, 1, 3,  2, 3, 1,  3, 1, 2,  3, 2, 1 };
		for (int p = 0; p < 6; p++)
		{
			int a = perm[3 * p], b = perm[3 * p + 1], cc = perm[3 * p + 2];
			string ord = String.Format("%d%d%d", a, b, cc);
			if (S()) { ClearTenants(); Arrange(a, b, cc, true); Next(); }
			if (S())
			{
				int want = Expected(a, b, cc);
				Check("posts" .. ord, hg.postsOn == want && LinkedTo(ROW_E, LF_E + a - 1) && LinkedTo(ROW_E + 1, LF_E + b - 1) && LinkedTo(ROW_E + 2, LF_E + cc - 1), String.Format("posts %d, wanted %d; ", hg.postsOn, want) .. Line_(ROW_E));
				Next();
			}
			if (p == 0) continue;
			for (int s = 1; s <= 2; s++)
			{
				double sy = 320 - 128 * s;              // the hall's seam s
				double gy = 4096 - 128 * s;             // the gatehouse's seam between leaves s and s + 1
				int o = a * 100 + b * 10 + cc;
				Run27(mo, String.Format("order%dSeam%dEastN", o, s), E(1984 - 56, sy + 2), 0, true, 1e9, false);
				Run27(mo, String.Format("order%dSeam%dEastS", o, s), E(1984 - 56, sy - 2), 0, true, 1e9, false);
				Run27(mo, String.Format("order%dSeam%dSlantN", o, s), E(1984 - 70, sy - 40), 30, true, 1e9, false);
				Run27(mo, String.Format("order%dSeam%dSlantS", o, s), E(1984 - 70, sy + 40), 330, true, 1e9, false);
				Run27(mo, String.Format("order%dGateSeam%dWest", o, s), E(1144 + 56, gy - 2), 180, false, 1e9, false);
				Run27(mo, String.Format("order%dGateSeam%dSlant", o, s), E(1144 + 70, gy - 40), 150, false, 1e9, false);
			}
		}
		if (S())
		{
			Info(String.Format("out of order: %d runs crossed, %d stopped, %d trapped", runsCrossed, runsStopped, runsTrapped));
			Check("outOfOrderNobodyTrapped", runsTrapped == 0, String.Format("%d trapped of %d", runsTrapped, runsCrossed + runsStopped));
			Next();
		}
		// a door not a leaf in the row (door 3, X): the hall opens onto XA, at both times; the gate not whole, no tenant
		if (S()) { ClearTenants(); Arrange(0, 0, 0, true); hg.gateSpent = false; HangIn(door[3], ROW_E + 1, mo); h.carried = null; Next(); }
		if (S())
		{
			AjarDoor o = F(ROW_A + 1).door;
			Check("xInTheRowOntoXA", door[3].frame == F(ROW_E + 1) && LinkedTo(ROW_E + 1, EX + 3) && LinkedTo(EX + 3, ROW_E + 1) && !hg.Whole(AjarHinge.EVE) && !hg.tenant && hg.postsOn == 0, Line_(ROW_E + 1) .. "; " .. Line_(EX + 3));
			Check("xOldSelfInTheRowAfter", o && o.IsOld() && o.oldOf == door[3] && LinkedTo(ROW_A + 1, AX + 3), DoorS(o) .. "; " .. Line_(ROW_A + 1));
			Next();
		}
		if (S() && WalkFor(mo, Off(ROW_E + 1, 48), InAngle(ROW_E + 1) + 180, 32)) { Check("xRowIntoXA", CameOut(mo, EX + 3), OutAt(mo, EX + 3)); Next(); }
		if (S() && stT >= 100) { Check("xNoTenant", hg.tenantsMade == 0 && TenantsAlive() == 0, String.Format("made %d", hg.tenantsMade)); Next(); }
		// two leaves and X: not whole (no tenant), the posts as for X
		if (S()) { Arrange(1, 0, 3, true); hg.gateSpent = false; Carry(door[3]); h.UseFrame(F(ROW_E + 1), mo); h.carried = null; Next(); }
		if (S() && stT >= 100) { Check("twoLeavesAndXNoTenant", !hg.Whole(AjarHinge.EVE) && hg.tenantsMade == 0, String.Format("made %d, posts %d; ", hg.tenantsMade, hg.postsOn) .. Line_(ROW_E + 1)); Carry(door[3]); h.carried = null; door[3].Show(); Next(); }
		// AFTER: the old gate whole, walked through into the gatehouse AFTER and back; an old leaf rusted
		if (S()) { ClearTenants(); Arrange(1, 2, 3, true); Next(); }
		if (S() && WalkFor(mo, A(1984 - 56, 128), 0, 40)) { Check("afterThroughOldGate", AjarHinge.InGatehouse(mo.pos.xy, AjarHinge.AFTER) && abs(mo.pos.y - (128 + GY)) < 1.5, Where(mo)); Next(); }
		if (S() && WalkFor(mo, A(1144 + 56, 128 + GY), 180, 40)) { Check("afterBackFromGatehouse", AjarHinge.InHall(mo.pos.xy, AjarHinge.AFTER), Where(mo)); Next(); }
		if (S()) { UseAt(mo, ROW_A, 32); Check("afterOldLeafStays", F(ROW_A).door && F(ROW_A).door.IsOld() && Said("Rusted"), SaidNow()); Next(); }
		if (S()) { Arrange(2, 1, 3, true); Next(); }
		if (S()) { Check("afterPostsFollow", hg.postsOn == Expected(2, 1, 3), String.Format("posts %d, wanted %d", hg.postsOn, Expected(2, 1, 3))); Check("afterNoTenant", TenantsAlive() == 0, String.Format("%d", TenantsAlive())); Next(); }
		// The Chasm's tenants do not leave by the far sides: a cacodemon and a lost soul put in the gatehouse on the eve,
		// awake, after the player in the hall beyond the whole gate (no tenant), 15 s
		if (S())
		{
			if (stT == 0)
			{
				ClearTenants(); Arrange(1, 2, 3, true);
				Pose(mo, XOf(E(1600, 128)), YOf(E(1600, 128)), 0);
				spider = Put("Cacodemon", E(1400, 3904), 180, false);
				rk = Put("LostSoul", E(1300, 3800), 180, false);
				spider.target = mo; spider.SetState(spider.SeeState);
				rk.target = mo; rk.SetState(rk.SeeState);
				gFlag = true;
			}
			if ((spider && spider.health > 0 && !AjarHinge.InGatehouse(spider.pos.xy, AjarHinge.EVE)) || (rk && rk.health > 0 && !AjarHinge.InGatehouse(rk.pos.xy, AjarHinge.EVE))) gFlag = false;
			if (stT >= 525)
			{
				Check("chasmTenantsKeptInTheGatehouse", gFlag, Where(spider) .. "; " .. Where(rk));
				if (spider) spider.Destroy();
				if (rk) rk.Destroy();
				Next();
			}
		}
	}

	// === MODE=19: the tenant (G3 in MAP27; the time it gives) =======================================================
	// a trial: the gate broken, the player at p, the gate made whole (by script); until the tenant is wholly in
	// one tenant ever, since the gate as a loop; a trial gives itself another by script: the gate broken, the next whole counted
	// as the first
	void Afresh() { ClearTenants(); Arrange(0, 0, 0); hg.gateSpent = false; }
	void Trial27(Actor mo, string name, Vector2 p, double ang)
	{
		if (S()) { Afresh(); Pose(mo, p.x, p.y, ang); Next(); }
		if (S()) { Arrange(1, 2, 3); g0 = level.maptime; gMade = hg.tenantsMade; gTicA = 0; gCount = hg.comingSays; Next(); }
		if (S())
		{
			Actor t = hg.tenant;
			if (t && hg.gatePhase == AjarHinge.G_ENTERING) gTicA++;
			if (hg.tenantClear > g0 || stT >= 1400)
			{
				bool came = hg.tenantsMade == gMade + 1 && t && hg.tenantClear > g0;
				Info(String.Format("%s: appeared %s after the gate was whole, through %s after, wholly in %s after it appeared; astride %d tics; the line said %d", name,
					Secs(hg.tenantAt - g0), Secs(hg.tenantFirstIn - hg.tenantAt), Secs(hg.tenantClear - hg.tenantAt), gTicA, hg.comingSays - gCount));
				Check(name, came && gTicA < 175 && InHallE(t) && hg.comingSays == gCount + 1, TenantStr());
				Next();
			}
		}
	}
	double PathLength(Vector2 from, string pts)
	{
		Array<string> p;
		pts.Split(p, ";");
		double len = 0;
		Vector2 at = from;
		for (int i = 0; i < p.Size(); i++) { Array<string> xy; p[i].Split(xy, ","); if (xy.Size() < 2) continue; Vector2 q = E(xy[0].ToDouble(), xy[1].ToDouble()); len += (q - at).Length(); at = q; }
		return len;
	}
	void G27Tenant(Actor mo)
	{
		if (S()) { FlipOntoTheHall(mo); Check("flipOntoTheHall", flip.frame == F(BR_E) && AjarHinge.FlipSide(flip) == 2 && LinkedTo(BR_E, EX + 2), FlipS()); Next(); }
		Trial27(mo, "tenantComesPlayerWest", E(1000, -300), 0);
		Trial27(mo, "tenantComesPlayerSouth", E(1500, -700), 45);
		Trial27(mo, "tenantComesPlayerNorth", E(1900, 640), 270);
		Trial27(mo, "tenantComesPlayerInW", E(-1312, 2080), 0);
		Trial27(mo, "tenantComesPlayerAfter", A(1400, -300), 0);
		if (S()) { Check("playerAfterNotSeen", !hg.tenant.CheckSight(mo) && TimeOf(mo) == AjarHinge.AFTER, Where(mo)); Next(); }
		// it does not go back: the player stands before the gate in the hall (the gate whole) for 20 s
		if (S())
		{
			if (stT == 0) { Pose(mo, XOf(E(1984 - 40, 128)), 128, 180); gFlag = true; gNear = 1e9; }
			Actor t = hg.tenant;
			if (!InHallE(t)) gFlag = false;
			if (t) gNear = min(gNear, XOf(E(2000, 0)) - t.pos.x - t.radius);
			if (stT >= 700) { Check("tenantDoesNotGoBack", gFlag && t.health > 0, String.Format("its box came within %.1f of the row; %s", gNear, TenantStr())); Next(); }
		}
		// the player leaves by the PINK side (the Flip onto the hall) into the night room: it cannot follow, 20 s
		if (S())
		{
			if (stT == 0) { PoseAt(mo, EX + 2, 48); Keys(WALKKEY); gFlag = true; }
			if (stT == 40) Keys();
			if (!InHallE(hg.tenant)) gFlag = false;
			if (stT >= 700) { Check("playerLeavesTenantStays", gFlag && InNightRoom(mo, 2) && hg.tenant.health > 0, Where(mo) .. "; " .. TenantStr()); Next(); }
		}
		// the player goes back through the gate into the gatehouse: it stays in the hall
		if (S())
		{
			if (stT == 0) { Pose(mo, XOf(E(1984 - 56, 128)), 128, 0); Keys(WALKKEY); gFlag = true; }
			if (stT == 40) Keys();
			if (stT > 40 && !InHallE(hg.tenant)) gFlag = false;
			if (stT >= 700) { Check("playerInGatehouseTenantStays", gFlag && AjarHinge.InGatehouse(mo.pos.xy, AjarHinge.EVE), Where(mo) .. "; " .. TenantStr()); Next(); }
		}
		if (S()) { Check("neverTwoAlive", gMax <= 1 && hg.tenantsMade == 5, String.Format("most alive %d, made %d", gMax, hg.tenantsMade)); Next(); }
		// the time it gives: the right leaf hung last by a real USE at the row (the left and middle in), the player
		// (unhurt: god mode) then (a) stands 380 west of the row in sight of the gate: from whole to its first shot;
		// (b) runs at once to the PINK side and through it; (c) runs at once into the pocket behind the burst wall
		for (int k = 0; k < 3; k++)
		{
			if (S())
			{
				if (stT == 0) { Kill(hg.tenant); KillEveCompany(); Afresh(); Arrange(1, 2, 0); Carry(Leaf(3)); PoseAt(mo, ROW_E + 2, 32); }
				if (stT == 35) { h.said = ""; PressUse(mo); wholeAt = level.maptime; firstShot = 0; outOfHallAt = 0; throughPinkAt = 0; gTicB = 0; }
				if (stT == 36)
				{
					Check(String.Format("timeWholeByUse%d", k), hg.Whole(AjarHinge.EVE) && Leaf(3).frame == F(ROW_E + 2) && Said("Something big is coming through."), SaidNow());
					if (k == 0) { Pose(mo, XOf(E(1984 - 380, 128)), 128, 0); }
					else if (k == 1) { running = true; Path(RowToCorridor(3), 2); }
					else { running = true; Path("1900,-464;2160,-464", 2); }
				}
				if (stT > 36)
				{
					WatchTenant();
					if (!outOfHallAt && k == 1 && mo.pos.x < XOf(E(831, 0))) outOfHallAt = level.maptime;
					if (k == 1 && outOfHallAt && PathDone() && !gTicB) { gTicB = level.maptime; PoseAt(mo, EX + 2, 48); Keys(RUNKEY); }
					if (k == 1 && !throughPinkAt && InNightRoom(mo, 2)) { throughPinkAt = level.maptime; Keys(); running = false; }
					if (k == 2 && !outOfHallAt && mo.pos.x > XOf(E(2016 + 16, 0))) { outOfHallAt = level.maptime; running = false; StopPath(); }
				}
				if (stT >= 700)
				{
					running = false; StopPath(); Keys();
					string ph = String.Format("appeared %d, through %d, wholly in %d tics after whole", hg.tenantAt - wholeAt, hg.tenantFirstIn ? hg.tenantFirstIn - wholeAt : -1, hg.tenantClear ? hg.tenantClear - wholeAt : -1);
					if (k == 0)
					{
						Info(String.Format("time (a): the player standing in the hall in sight: the tenant %s; its first shot %d tics (%s) after the gate was whole", ph, firstShot ? firstShot - wholeAt : -1, Secs(firstShot - wholeAt)));
						Check("timeFirstShotMeasured", firstShot > 0 && hg.tenantClear > 0 && firstShot >= hg.tenantClear, String.Format("first shot %d, wholly in %d", firstShot - wholeAt, hg.tenantClear - wholeAt));
						timeShot = firstShot - wholeAt;
					}
					else if (k == 1)
					{
						double len = PathLength(E(1984 - 16, 0), RowToCorridor(3)) + 48 + 64;
						Info(String.Format("time (b): the run from the row's front to the hall's corridor (%.0f units) out of the hall at %d tics, through the PINK side into the night room at %d tics (%s) after the gate was whole; the tenant %s; it fired %s",
							len, outOfHallAt - wholeAt, throughPinkAt - wholeAt, Secs(throughPinkAt - wholeAt), ph, firstShot ? String.Format("first at %d tics", firstShot - wholeAt) : "never (he was out of its sight first)"));
						Check("timeRunOutByThePink", throughPinkAt > 0 && (!firstShot || firstShot > outOfHallAt), String.Format("out %d, through %d, first shot %d", outOfHallAt - wholeAt, throughPinkAt - wholeAt, firstShot ? firstShot - wholeAt : -1));
						timeRun = throughPinkAt - wholeAt; runLen = len;
					}
					else
					{
						Info(String.Format("time (c): the run from the row's front into the pocket (%.0f units) in %d tics (%s) after the gate was whole; the tenant %s; it fired %s", PathLength(E(1984 - 16, 0), "1900,-464;2160,-464"),
							outOfHallAt - wholeAt, Secs(outOfHallAt - wholeAt), ph, firstShot ? String.Format("first at %d tics", firstShot - wholeAt) : "never"));
						Check("timeRunIntoThePocket", outOfHallAt > 0, Where(mo));
					}
					Next();
				}
			}
		}
		// a cacodemon in the gatehouse and the tenant in the hall, the gate whole, each after the player in the hall
		// between them (in the line of the gate), 20 s: told what they do; nothing crosses
		if (S())
		{
			if (stT == 0)
			{
				Pose(mo, XOf(E(1600, 128)), 128, 0);
				hg.tenant.SetOrigin((XOf(E(1400, -300)), -300, 0), false);
				hg.tenant.target = mo;
				rk = Put("Cacodemon", E(1400, 3904), 180, false);
				rk.target = mo; rk.SetState(rk.SeeState);
				gFlag = true;
				gCount = hurt.Size();
			}
			if (rk && rk.health > 0 && !AjarHinge.InGatehouse(rk.pos.xy, AjarHinge.EVE)) gFlag = false;
			if (hg.tenant && hg.tenant.health > 0 && !InHallE(hg.tenant)) gFlag = false;
			if (stT >= 700)
			{
				int ct = 0, tc = 0;
				for (int i = gCount; i < hurt.Size(); i++) { if (hurt[i] == hg.tenant && hurtBy[i] == rk) ct += hurtAmount[i]; if (hurt[i] == rk && hurtBy[i] == hg.tenant) tc += hurtAmount[i]; }
				Info(String.Format("the cacodemon and the tenant through the gate, 20 s: the cacodemon hurt the tenant %d, the tenant hurt the cacodemon %d; the cacodemon's target %s, the tenant's %s; %s; %s", ct, tc,
					rk && rk.target ? rk.target.GetClassName() : 'none', hg.tenant && hg.tenant.target ? hg.tenant.target.GetClassName() : 'none', Where(rk), TenantStr()));
				Check("cacodemonAndTenantNothingCrosses", gFlag, Where(rk) .. "; " .. TenantStr());
				if (rk) rk.Destroy();
				Next();
			}
		}
	}
	int TenantsAlive() { int n = 0; let ti = ThinkerIterator.Create("AjarGateTenant"); Actor a; while (a = Actor(ti.Next())) if (a.health > 0) n++; return n; }
	int timeShot, timeRun;
	double runLen;

	// === MODE=20: the refusal; killed and again (G4, G5 in MAP27) ====================================================
	bool LetIn27(Actor mo, Vector2 p)
	{
		if (stT == 0) { Afresh(); Pose(mo, p.x, p.y, 0); }
		if (stT == 2) { Arrange(1, 2, 3); g0 = level.maptime; }
		return stT > 2 && (hg.tenantClear > g0 || stT > 1400);
	}
	void G27Refuse(Actor mo)
	{
		if (S() && LetIn27(mo, E(1000, -300)))
		{
			Check("refTenantIn", hg.gatePhase == AjarHinge.G_FREE, TenantStr());
			Check("firstComingSaysComing", comingLine == AjarHinge.COMING && hg.tenantDeaths == 0 && hg.againSays == 0 && hg.comingSays == 1, "said as it came: " .. comingLine .. String.Format("; deaths %d, comings %d, again %d", hg.tenantDeaths, hg.comingSays, hg.againSays));
			// nothing is said as it turns free (SETTLED is out since 2026-12-22)
			Check("nothingSaidAsItTurnsFree", h.said == AjarHinge.COMING, SaidNow());
			Next();
		}
		if (S())
		{
			// held beside the row, its box 12 from the frames' lines: the player takes the left leaf by USE
			Actor t = hg.tenant;
			t.SetOrigin((E(2000 - 128 - 12, 256), t.pos.z), false);
			t.speed = 0;
			UseAt(mo, ROW_E, 32, 0);
			Check("takeRefusedBesideRow", Leaf(1).frame == F(ROW_E) && Said("Something is in the opening.\nThe door will not come off now."), SaidNow() .. "; " .. TenantStr());
			Next();
		}
		if (S())
		{
			Actor t = hg.tenant;
			t.SetOrigin((E(1300, -500), t.pos.z), false);
			t.speed = hg.tenantSpeed;
			UseAt(mo, ROW_E, 32, 0);
			Check("takenTenantAway", h.carried == Leaf(1) && !hg.Whole(AjarHinge.EVE) && Walled(ROW_E), SaidNow() .. "; " .. DoorS(Leaf(1)));
			Next();
		}
		if (S())
		{
			// in the hall for good: 30 s, the player at the corridor's mouth, then before the row
			if (stT == 0) { Pose(mo, XOf(E(900, -290)), -290, 0); gFlag = true; }
			if (stT == 400) Pose(mo, XOf(E(1984 - 40, 128)), 128, 180);
			if (!InHallE(hg.tenant)) gFlag = false;
			if (stT >= 1050) { Check("tenantInHallForGood", gFlag && hg.tenant.health > 0, TenantStr()); Next(); }
		}
		// the gate broken and whole again while it lives: no second
		if (S()) { gMade = hg.tenantsMade; Breaks(); Next(); }
		if (S() && stT >= 5) { Arrange(1, 2, 3); Next(); }
		if (S() && stT >= 350) { Check("noSecondWhileOneLives", hg.tenantsMade == gMade && TenantsAlive() == 1, String.Format("made %d, alive %d", hg.tenantsMade, TenantsAlive())); Next(); }
		// the player's rockets: from the hall's south-west, a rocket every 18 tics at it
		if (S())
		{
			Actor t = hg.tenant;
			if (stT == 0) { Pose(mo, XOf(E(950, -760)), -760, 45); mo.GiveInventory("RocketLauncher", 1); mo.GiveInventory("RocketAmmo", 50); gCount = 0; h.said = ""; }
			if (t.health > 0 && stT % 18 == 0)
			{
				double ang = VectorAngle(t.pos.x - mo.pos.x, t.pos.y - mo.pos.y);
				mo.angle = ang;
				mo.pitch = -VectorAngle((t.pos.xy - mo.pos.xy).Length(), t.pos.z + 50 - (mo.pos.z + 41));
				mo.SpawnPlayerMissile("Rocket", ang);
				gCount++;
			}
			if (t.health <= 0 || stT > 2800) { Check("killedByRockets", t.health <= 0, String.Format("%d rockets, %s", gCount, TenantStr())); Next(); }
		}
		// dead: nothing said (VACANT_SAYS is out), no other comes, the gate whole or broken and made whole again; the wall stays
		// down at both times
		if (S() && stT >= 350) { Check("noOtherWhileWhole", hg.tenantsMade == gMade && TenantsAlive() == 0 && hg.Whole(AjarHinge.EVE) && h.said == "", String.Format("made %d, alive %d; ", hg.tenantsMade, TenantsAlive()) .. SaidNow()); Next(); }
		if (S()) { Breaks(); Next(); }
		if (S() && stT >= 5) { Arrange(1, 2, 3); Next(); }
		if (S() && stT >= 350) { Check("oneTenantEver", hg.tenantsMade == gMade && TenantsAlive() == 0 && hg.againSays == 0 && hg.holeBurst && hg.eveHoleOpen, String.Format("made %d, alive %d", hg.tenantsMade, TenantsAlive())); Next(); }
		// astride the opening: another (by script), held where its middle is 60 into the hall
		if (S())
		{
			if (stT == 0) { Afresh(); Pose(mo, XOf(E(1000, -300)), -300, 0); }
			if (stT == 2) { Arrange(1, 2, 3); g0 = level.maptime; }
			Actor t = hg.tenant;
			if (stT > 2 && t && t.health > 0 && hg.gatePhase == AjarHinge.G_ENTERING && Past(ROW_E + 1, t.pos.xy) < -60)
			{
				hg.tenantSpeed = 0;
				t.speed = 0;
				gPos = t.pos.xy;
				Info("astride: " .. TenantStr() .. String.Format("; its box from x %.1f to %.1f, the row's line at %.0f", t.pos.x - t.radius, t.pos.x + t.radius, XOf(E(2000, 0))));
				Next();
			}
			else if (stT > 1400) { Check("astride", false, TenantStr()); Next(); }
		}
		if (S())
		{
			Pose(mo, XOf(E(1700, -200)), -200, 0);
			h.said = "";
			h.UseFrame(F(ROW_E + 1), mo);
			Check("takeRefusedAstride", Leaf(2).frame == F(ROW_E + 1) && Said("Something is in the opening"), SaidNow() .. "; " .. TenantStr());
			Next();
		}
		if (S()) { Check("atMostOneAlive", gMax <= 1, String.Format("%d", gMax)); Kill(hg.tenant); Next(); }
	}

	// === MODE=21: AFTER: the burst wall (G6 in MAP27) ================================================================
	void WallWalks27(Actor mo, string state, bool open)
	{
		// from the hall AFTER east into the hole, and from the pocket west
		if (S() && WalkFor(mo, A(1900, -464), 0, 40))
		{
			bool through = mo.pos.x > XOf(A(2016 + 16, 0));
			Check("wall" .. state .. "FromHall", open ? through : mo.pos.x < XOf(A(1984 - 15, 0)), Where(mo) .. String.Format("; the hole %.0f open", HoleOpen()));
			Next();
		}
		if (S() && WalkFor(mo, open ? (mo.pos.x, mo.pos.y) : A(2120, -464), 180, 40))
		{
			bool back = mo.pos.x < XOf(A(1984, 0));
			Check("wall" .. state .. "FromPocket", open ? back : mo.pos.x > XOf(A(2016 + 15, 0)), Where(mo));
			Next();
		}
	}
	// the tenant's bones in the pocket AFTER while the wall is burst (hinge.zs HoleTick), or null
	Actor GateBones() { for (int k = 0; k < hg.holeDress.Size(); k++) if (hg.holeDress[k] is "AjarGateBones") return hg.holeDress[k]; return null; }
	void G27Wall(Actor mo)
	{
		if (S())
		{
			Check("wholeNeverLetIn", !hg.holeBurst && HoleOpen() < 0.01 && hg.holeDress.Size() == 0, String.Format("hole %.0f", HoleOpen()));
			Check("mouthBrickedAtFirst", Bricked() && Run827().Left(2) == "ok", Face(MouthLine()) .. "; " .. Run827());
			Next();
		}
		// USE at the wall beside the mouth: nothing said; at the mouth: said, its words exactly; USE pressed again every tic
		// for 20 tics: not said again; AFTER, then on the eve its own words
		for (int t = 1; t <= 2; t++)
		{
			if (S()) { Vector2 p = (1984 - 32 + t * SHIFT, -600); Pose(mo, p.x, p.y, 0); h.said = ""; gCount = hg.mouthSays + hg.mouthEveSays; gCountB = hg.mouthUses; PressUse(mo); Check("useBesideTheMouthSaysNothing" .. t, hg.mouthSays + hg.mouthEveSays == gCount && hg.mouthUses == gCountB && h.said == "", SaidNow()); Next(); }
			if (S()) { Vector2 p = (1984 - 32 + t * SHIFT, -464); Pose(mo, p.x, p.y, 0); PressUse(mo); Check("useAtTheBrickedMouth" .. t, hg.mouthSays + hg.mouthEveSays == gCount + 1 && h.said == (t == 1 ? AjarHinge.MOUTH_SAYS : AjarHinge.MOUTH_EVE_SAYS), SaidNow()); Next(); }
			if (S())
			{
				PressUse(mo);
				if (stT >= 20) { Check("useHeldSaysItOnce" .. t, hg.mouthSays + hg.mouthEveSays == gCount + 1 && hg.mouthUses >= gCountB + 21, String.Format("said %d, USEs at the mouth %d", hg.mouthSays + hg.mouthEveSays - gCount, hg.mouthUses - gCountB)); Next(); }
			}
		}
		if (S()) { Check("eveMouthBricked", EveBricked() && !PocketSec(2).isSecret(), Face(EveMouth())); Next(); }
		WallWalks27(mo, "WholeAtFirst", false);
		// the tenant let in, the player before the row on the eve: in the hall the wall is hers (burstKept) and still stands; wholly
		// in she turns to the patch, fires into it about a second, it falls at both times at once, and only then she turns on him
		if (S())
		{
			if (stT == 0) { ClearTenants(); Arrange(0, 0, 0); Pose(mo, XOf(E(1300, 300)), 300, 0); }
			if (stT == 2) { Arrange(1, 2, 3); g0 = level.maptime; gTicA = gTicB = 0; volleyBad = ""; faced = 0; firstChip = 0; }
			if (stT > 2) WatchVolley(mo);
			if (stT > 2 && (hg.tenantClear > g0 || stT > 1400)) { VolleyChecks("volley", mo); Next(); }
		}
		if (S() && stT >= 3)
		{
			Check("burstAtBothTimes", hg.holeBurst && HoleOpen() >= 111 && EveMouthOpen(), String.Format("AFTER's hole %.0f; the eve's ", HoleOpen()) .. Face(EveMouth()));
			Check("mouthHoleWhileBurst", HoleFaced() && Run827().Left(2) == "ok", Face(MouthLine()) .. "; " .. Run827());
			Check("burstDressed", hg.holeDress.Size() == hg.HoleDressWant(), String.Format("%d", hg.holeDress.Size()));
			Check("burstBonesOld", GateBones() && GateBones().Translation == Translation.GetID('AjarDried'), GateBones() ? String.Format("the bones' translation %d, AjarDried's %d", GateBones().Translation, Translation.GetID('AjarDried')) : "no bones");
			Check("tenantNotAfter", BonesAfter() == 0, String.Format("%d", BonesAfter()));
			Check("sheTurnsOnHim", hg.tenant.target == mo, hg.tenant.target ? "her target " .. hg.tenant.target.GetClassName() : "no target");
			Next();
		}
		// USE at either mouth while burst: nothing said (more than MOUTH_QUIET since the last)
		for (int t = 1; t <= 2; t++) if (S()) { Pose(mo, 1984 - 32 + t * SHIFT, -464, 0); h.said = ""; gCount = hg.mouthSays + hg.mouthEveSays; PressUse(mo); Check("useAtTheHoleSaysNothing" .. t, hg.mouthSays + hg.mouthEveSays == gCount && !Said("Bricked"), SaidNow()); Next(); }
		WallWalks27(mo, "Burst", true);
		// killed: the wall stays down, at both times
		if (S())
		{
			if (stT == 0) { Pose(mo, XOf(A(1700, -464)), -464, 0); Kill(hg.tenant); }
			if (stT == 40) { Check("wallStaysDownAfterTheKill", hg.holeBurst && HoleOpen() >= 111 && hg.eveHoleOpen && HoleFaced() && EveMouthOpen(), String.Format("hole %.0f", HoleOpen())); Next(); }
		}
		WallWalks27(mo, "AfterTheKill", true);
	}
	// the volley watched each tic: her facing, her states, the chips, the wall's fall, her target until then
	string volleyBad;
	int faced, firstChip;
	void WatchVolley(Actor mo)
	{
		Actor t = hg.tenant;
		if (!t) return;
		if (!gTicA && InHallE(t)) { gTicA = level.maptime; if (!hg.burstKept) volleyBad = volleyBad .. "the flag not set as she comes in; "; }
		if (!gTicB && hg.holeBurst) gTicB = level.maptime;
		if (!firstChip && hg.wallChips) firstChip = level.maptime;
		if (hg.gatePhase != AjarHinge.G_FREE && t.target == mo) volleyBad = volleyBad .. "she turned on him before the fall; ";
		if (hg.gatePhase == AjarHinge.G_WALL && hg.holeBurst) volleyBad = volleyBad .. "the wall down before the volley's end; ";
		if (hg.wallFireAt && level.maptime > hg.wallFireAt + 2 && hg.gatePhase == AjarHinge.G_WALL)
		{
			Vector2 m = Mouth(AjarHinge.EVE_MOUTH_ID);
			if (abs(Actor.DeltaAngle(t.angle, VectorAngle(m.x - t.pos.x, m.y - t.pos.y))) > 12) volleyBad = volleyBad .. "not facing the patch; ";
			else faced++;
		}
	}
	void VolleyChecks(string name, Actor mo)
	{
		string info = String.Format("in the hall at t=%d, wholly in at %d, fires from %d (%d facing the patch, %d tics of firing, %d chips, the first at %d), the wall falls at %d, free at %d; %s", gTicA, hg.wallSince, hg.wallFireAt, faced, hg.wallShots, hg.wallChips, firstChip, hg.burstAt, hg.tenantClear, volleyBad);
		Info(info);
		Check(name .. "InOrder", gTicA && gTicA <= hg.wallSince && hg.wallSince <= hg.wallFireAt && hg.wallFireAt < firstChip && firstChip < hg.burstAt && hg.burstAt == hg.tenantClear && volleyBad == "", info);
		Check(name .. "InTime", hg.wallFireAt - hg.wallSince <= AjarHinge.WALL_STEER && hg.burstAt - firstChip >= 30 && hg.burstAt - firstChip <= 45 && hg.wallChips >= 20, info);
	}

	// === MODE=22: a save and a load in the volley, and with the wall down (tools/smoke_MAP27_22.cfg) =================
	void G27Save(Actor mo)
	{
		if (S())
		{
			if (stT == 0) { Afresh(); Pose(mo, XOf(E(1300, 300)), 300, 0); }
			if (stT == 2) { Arrange(1, 2, 3); g0 = level.maptime; }
			if (stT > 2) WatchVolley(mo);
			if (stT > 2 && (hg.wallFireAt || stT > 1400))
			{
				Info(String.Format("before the first save, she fires at the patch since %d: burst %d, hole %.0f; ", hg.wallFireAt, hg.holeBurst, HoleOpen()) .. TenantStr());
				CVar.FindCVar("ajar_flipsave").SetInt(1);
				Next();
			}
		}
		if (S())
		{
			int ph = CVar.FindCVar("ajar_flipphase").GetInt();
			WatchVolley(mo);
			if (ph == 1 && !gFlag && hg.tenantClear > g0) { gFlag = true; Info(String.Format("saved in the volley; the wall down at t=%d; the tenant killed since", hg.burstAt)); Kill(hg.tenant); CVar.FindCVar("ajar_flipload").SetInt(1); }
			if (ph == 2 && (hg.tenantClear > g0 || stT > 600))
			{
				Check("loadedInTheVolleySheLives", TenantsAlive() == 1 && hg.tenantDeaths == 0, TenantStr());
				VolleyChecks("volleyAfterALoad", mo);
				Next();
			}
		}
		if (S())
		{
			if (stT == 3) Check("wallDownAfterALoad", hg.holeBurst && HoleOpen() >= 111 && EveMouthOpen() && HoleFaced() && hg.holeDress.Size() == hg.HoleDressWant() && PocketSec(1).isSecret(), String.Format("hole %.0f, dress %d; ", HoleOpen(), hg.holeDress.Size()) .. Face(MouthLine()));
			if (stT == 4) Kill(hg.tenant);
			if (stT == 10) { CVar.FindCVar("ajar_flipsave").SetInt(1); Next(); }
		}
		if (S())
		{
			int ph = CVar.FindCVar("ajar_flipphase").GetInt();
			if (ph == 3 && !gFlagB) { gFlagB = true; CVar.FindCVar("ajar_flipload").SetInt(1); }
			if (ph == 4)
			{
				Check("loadKeepsTheWallDown", hg.holeBurst && HoleOpen() >= 111 && EveMouthOpen() && HoleFaced() && TenantsAlive() == 0 && hg.tenantDeaths == 1 && PocketSec(1).isSecret(), String.Format("hole %.0f, alive %d, deaths %d; ", HoleOpen(), TenantsAlive(), hg.tenantDeaths) .. Face(MouthLine()));
				Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);
				CVar.FindCVar("ajar_done").SetInt(1);
				Next();
			}
		}
	}

	// === MODE=23: the gate's views (tools/smoke_MAP27_23.cfg: a shot at 50 + 70 n) ==================================
	void G27Views(Actor mo)
	{
		if (tic == 2) hg.gateSpent = true;
		V(mo, 0, E(300, -640), 176, "the eve: the gate's left leaf in the study, first sight from the arch (id's door 69)");
		V(mo, 1, E(980, 1600), 0, "the eve: the gate's middle leaf leaning at the store's aisle cross");
		V(mo, 2, K(-3200, 448, 2), 0, "the eve: the gate's right leaf and door 3 leaning on The Chasm's platform 31");
		V(mo, 3, E(1500, 128), 0, "the eve: the row in the south-east hall's east wall, empty: three empty frames jamb to jamb");
		if (Before(4)) Arrange(1, 2, 3, true);
		V(mo, 4, E(1400, 128), 0, "the eve: the gate whole from the hall: one opening 384 wide onto the gatehouse");
		V(mo, 5, E(1450, -250), 35, "the eve: the gate whole at a slant from the hall's south");
		if (Before(6)) Arrange(3, 1, 2, true);
		V(mo, 6, E(1400, 128), 0, "the eve: out of order (right, left, middle): the picture shuffled, a post at each seam not in order");
		V(mo, 7, E(1900, 140), 30, "the eve: out of order, close: the post at the seam of frames 1 and 2");
		if (Before(8)) Arrange(1, 2, 3, true);
		V(mo, 8, E(1620, 3904), 180, "the eve: the gatehouse from its far end (the dais): the gate whole, the hall through it");
		if (Before(9)) Arrange(0, 0, 0, true);
		V(mo, 9, E(1560, 3904), 180, "the eve: the gatehouse, the gate shut (no leaf hung): the three far sides");
		if (Before(10)) Arrange(2, 1, 3, true);
		V(mo, 10, E(1300, 3904), 180, "the eve: the gatehouse, out of order (middle, left, right): the posts at its seams");
		V(mo, 11, E(1100, 4224), 0, "the eve: the gatehouse from its passage off corridor 50");
		if (Before(12)) { Arrange(1, 2, 3, true); HeldTenant(E(2000 - 60, 128), 180); }
		V(mo, 12, E(860, -290), 21, "the eve: the tenant coming through the gate (held astride), from the hall's way out (the corridor's mouth)");
		if (Before(13)) { viewT.SetOrigin((E(1500, 0), 0), false); viewT.angle = 200; }
		V(mo, 13, E(900, -330), 20, "the eve: the tenant in the hall, from the corridor's mouth");
		if (Before(14)) Aside(A(1500, -464), A(1984, -464), 48);
		V(mo, 14, A(1600, -464), 0, "AFTER: the burst wall from the hall (a tenant lives in the hall on the eve): the found door behind, in the pocket");
		V(mo, 15, A(2250, -380), 200, "AFTER: the burst wall from the pocket: rubble, the tenant's bones");
		V(mo, 16, A(1840, -340), 330, "AFTER: the burst wall at a slant, close");
		if (Before(17)) { viewT.Destroy(); hg.tenant = null; }
		V(mo, 17, A(1600, -464), 0, "AFTER: the wall whole from the hall (no tenant on the eve)");
		V(mo, 18, E(1600, -464), 0, "the eve: the pocket, an alcove of the hall, the found frame's twin at its back");
		V(mo, 19, E(2060, -380), 340, "the eve: inside the pocket: the twin frame, close");
		V(mo, 20, E(2528, -620), 90, "the eve: the found room (the lever in its north wall)");
		V(mo, 21, A(-1450, -1560), 338, "AFTER: the cave's bay, plain cave again (where the found door hung)");
		V(mo, 22, E(-1450, -1560), 338, "the eve: the cave's bay, plain cave");
		if (Before(23)) Arrange(1, 2, 3, true);
		V(mo, 23, A(1400, 128), 0, "AFTER: the row with the three old leaves (hung in order on the eve): the gatehouse AFTER through it");
		// the burst wall's sign from afar (a tenant lives in the hall on the eve again)
		if (Before(24)) { HeldTenant(E(1500, -100), 200); Aside(A(880, -464), A(1984, -464), 48); }
		V(mo, 24, A(880, -464), 0, "AFTER: the burst wall from the hall's far side (a tenant lives in the hall on the eve)");
		if (Before(25)) { Vector2 p = Off(AX + 2, 48); Aside(p, A(1984, -464), 48); }
		V(mo, 25, Off(AX + 2, 48), VectorAngle(XOf(A(1984, -464)) - XOf(Off(AX + 2, 48)), YOf(A(1984, -464)) - YOf(Off(AX + 2, 48))), "AFTER: the burst wall from the PINK side's place");
		// the eve's other empty frames, for the row's family
		V(mo, 26, Off(EF + 3, 160), InAngle(EF + 3) + 180, "the eve: doorway 3 empty, from the octagon (the row's family)");
		V(mo, 27, E(-2240, -488), 0, "the eve: the night room's bare doorway (the brass frame's twin), empty");
		if (Before(28)) { viewT.Destroy(); hg.tenant = null; Arrange(0, 0, 0, true); }
		V(mo, 28, E(1700, 420), 315, "the eve: the row empty, close at a slant from its north");
		// the bricked-up mouth AFTER, the wall whole (no tenant since view 28; PLAN.md, "MAP27: the secret way's clues and
		// its count"): from the PINK side's place (as view 25), from mid-hall, close and square on, close at a slant; then
		// burst again from mid-hall, for comparison
		Vector2 pink = Off(AX + 2, 48);
		double toHole = VectorAngle(XOf(A(1984, -464)) - XOf(pink), YOf(A(1984, -464)) - YOf(pink));
		if (Before(29)) { Aside(pink, A(1984, -464), 48); Aside(A(1300, -464), A(1984, -464), 48); Aside(A(1840, -340), A(1984, -464), 48); }
		V(mo, 29, pink, toHole, "AFTER: the wall whole, the mouth bricked up, from the PINK side's place (as view 25)");
		V(mo, 30, A(1300, -464), 0, "AFTER: the wall whole, the mouth bricked up, from mid-hall");
		V(mo, 31, A(1860, -464), 0, "AFTER: the wall whole, the mouth bricked up, close and square on");
		V(mo, 32, A(1840, -340), 330, "AFTER: the wall whole, the mouth bricked up, close at a slant (as view 16)");
		if (Before(33)) HeldTenant(E(1500, -100), 200);
		V(mo, 33, A(1300, -464), 0, "AFTER: the wall burst, from mid-hall (a tenant lives in the hall on the eve), for comparison with view 30");
		if (Before(34)) { viewT.Destroy(); hg.tenant = null; }
		if (tic == 20 + 70 * 34) { Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails); CVar.FindCVar("ajar_done").SetInt(1); }
	}

	// === MODE=28: the gate's look board (task map27-gate-look; tools/smoke_MAP27_28.cfg: a shot at 50 + 70 n) =========
	// The leaves' look: tools/gfx_gate27.py (brown tech; the board's four looks: commit aac4cd34). Run with -nomonsters and
	// EXTRA="+r_drawplayersprites 0". The level hangs no leaf drawn in the row (a leaf hung there is an opening onto
	// its third of the gatehouse), so views 3 to 6 are STAGED for the board: the row's three lines left empty and their
	// faces set to the leaves seen shut (AJGS1..3, the faces the gatehouse shows), as the gate would stand shut in the
	// row; view 6 with the middle face left empty (the row's own empty frame).
	void RowFaces(string a, string b, string c)
	{
		for (int i = 0; i < 3; i++)
		{
			string t = i == 0 ? a : i == 1 ? b : c;
			Line l = L(ROW_E + i);
			if (l && t != "") l.sidedef[0].SetTexture(Side.mid, TexMan.CheckForTexture(t, TexMan.Type_Any));
		}
	}
	Vector3 backPos;
	double backAng;
	Actor gcCaco, gcTwin;
	int gcJ, gcKills;
	Vector2 gcLeafAt;
	double gcLeafAng;
	bool gcTwinAt;
	double DistToRow(Actor mo) { Line l = L(ROW_A + 1); return l ? (mo.pos.xy - (l.v1.p + l.v2.p) / 2).Length() : 1e9; }
	void GateLookViews27(Actor mo)
	{
		if (tic == 2) hg.gateSpent = true;
		if (tic == 3) for (int k = 8; k <= 10; k++) Info(String.Format("leaf %d at (%.0f, %.0f) angle %.0f", k, door[k].pos.x, door[k].pos.y, door[k].angle));
		V(mo, 0, E(300, -640), 176, "the eve: the gate's left leaf leaning in the study, from the arch (as MODE 23's view 0)");
		V(mo, 1, E(120, -780), 141, "the eve: the left leaf leaning in the study, close at a slant");
		V(mo, 2, E(980, 1600), 0, "the eve: the gate's middle leaf leaning at the store's aisle cross");
		if (Before(3)) RowFaces("AJGS1", "AJGS2", "AJGS3");
		V(mo, 3, E(1200, 128), 0, "the eve, STAGED: the gate shut in the row, from the hall's middle");
		V(mo, 4, E(1780, 128), 0, "the eve, STAGED: the gate shut in the row, close");
		V(mo, 5, E(1640, -260), 46, "the eve, STAGED: the gate shut in the row, at a slant from the hall's south");
		if (Before(6)) RowFaces("AJGS1", "AJROWF", "AJGS3");
		V(mo, 6, E(1500, 128), 0, "the eve, STAGED: the middle leaf missing from the row (two hung)");
		V(mo, 7, E(1560, 3904), 180, "the eve: the gatehouse, no leaf hung: the three far sides, the gate shut (as MODE 23's view 9)");
		if (Before(8)) { RowFaces("AJROWF", "AJROWF", "AJROWF"); Carry(door[9]); }
		V(mo, 8, E(1300, 128), 0, "the eve: the middle leaf carried (its picture in the hand)");
		if (tic == 20 + 70 * 9) { Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails); CVar.FindCVar("ajar_done").SetInt(1); }
	}

	// === MODE=24: The Chasm's pads' views (tools/smoke_MAP27_24.cfg: a shot at 50 + 70 n) ==============================
	// view n held from tic 20 + 70 n for 69 tics, `dz` over the floor at p (MAP24's numbers, time t), not falling
	void VAbove(Actor mo, int n, int t, double x, double y, double dz, double ang, double pitch, string what)
	{
		if (tic == 20 + 70 * n - 1) Console.MidPrint(smallfont, "");
		if (tic < 20 + 70 * n || tic > 20 + 70 * n + 68) return;
		Vector2 p = K(x, y, t);
		mo.bNoGravity = true;
		mo.SetOrigin((p, level.PointInSector(p).floorplane.ZAtPoint(p) + dz), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		if (tic == 20 + 70 * n) Info(String.Format("view %d: %s: %s; ", n, t == 1 ? "AFTER" : "the eve", what) .. Where(mo));
	}
	void PadViews27(Actor mo)
	{
		for (int t = 1; t <= 2; t++)
		{
			VAbove(mo, t - 1, t, -1760, -160, 160, 90, 89, "id's pad 60 in the nukage from above (the model)");
			VAbove(mo, 1 + t, t, -2632, -444, 160, 90, 89, "pit 63's pad from above");
			VAbove(mo, 3 + t, t, -1924, 160, 160, 90, 89, "pit 25's pad from above");
			VAbove(mo, 5 + t, t, -1608, -992, 160, 90, 89, "pit 54's pad from above");
			VAbove(mo, 7 + t, t, -1520, -1110, 40, 127, 24, "pit 54's pad from 40 over the pit's floor, its column beyond (as Vadim saw it)");
		}
		// pit 54 raised by id's line 1093 AFTER (the eve's with it: map27.zs), by script; done well before view 29
		if (tic == 20 + 70 * 10)
		{
			mo.bNoGravity = false;
			let it = level.CreateLineIdIterator(30031);
			int i;
			while ((i = it.Next()) >= 0) if (level.lines[i].special == 228) { level.lines[i].Activate(mo, 0, SPAC_Cross); Info(String.Format("line %d (id's 1093 AFTER) set off", i)); break; }
		}
		if (tic == 20 + 70 * 29 - 2) Info(String.Format("pit 54 AFTER at %.0f, on the eve at %.0f; its pad at %.0f, %.0f; pads done %d", FZ(Tagged27(30031)), FZ(Tagged27(40031)), FZ(Tagged27(30612)), FZ(Tagged27(40612)), lv.padsOff));
		for (int t = 1; t <= 2; t++)
			VAbove(mo, 28 + t, t, -1608, -992, 160, 90, 89, "pit 54 raised, its pad done, from above");
		VAbove(mo, 31, 1, -1520, -1110, 40, 127, 24, "pit 54 raised, its pad done, as view 8");
		if (tic == 20 + 70 * 32)
		{
			mo.bNoGravity = false;
			Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);
			CVar.FindCVar("ajar_done").SetInt(1);
		}
	}

	// === MODE=14: the study (tools/eve27.py study27, src/zscript/study27.zs) =========================================
	AjarStudy27Log stPage;
	AjarStudy27Switch stSwitch;
	AjarStudy27Barrel stBarrel;
	double stHeights;
	int stMovers, stHealth;
	Vector3 stDoorAt;
	string Flat(string s) { s.Replace("\n", " "); return s; }
	double Heights() { double v = 0; for (int i = 0; i < level.sectors.Size(); i++) v += FZ(level.sectors[i]) + CZ(level.sectors[i]); return v; }
	int Movers() { int n = 0; let it = ThinkerIterator.Create("SectorEffect"); while (it.Next()) n++; return n; }
	// a door put back leaning where the map put it, out of the hands
	void LeanBack(AjarDoor d, double ang)
	{
		if (d.frame) d = h.Unhang(d.frame);
		if (h.carried == d) h.carried = null;
		d.carried = false;
		d.SetOrigin(d.SpawnPoint, false);
		d.angle = ang;
		d.Show();
	}
	void UsePage(Actor mo, string name, string want)
	{
		if (At())
		{
			h.said = "";
			if (stPage) PoseFront(mo, stPage, 36);     // (south of the desk, on its step 57, facing it)
			PressUse(mo);
			Check(name, Flat(h.said) == want, String.Format("said \"%s\"; reads %d; ", Flat(h.said), stPage ? stPage.reads : -1) .. Where(mo));
		}
	}
	// the keepers' three things of MAP23's specimen room, 1 to 3, and every number of the row (tools/eve27.py STUDY; the
	// pictures' numbers: gfx_study27.PART_OF, gfx_spec23.PART_OF)
	Actor PartAt(int k, double x, double y, double r)       // the study's part k within r of (x, y) on the eve
	{
		let ti = ThinkerIterator.Create("AjarStudy27Part");
		Actor a;
		while (a = Actor(ti.Next())) if (a.args[0] == k && !(a is "AjarStudy27Log") && (a.pos.xy - E(x, y)).Length() < r) return a;
		return null;
	}
	int PartsOf(int k)
	{
		int n = 0;
		let ti = ThinkerIterator.Create("AjarStudy27Part");
		Actor a;
		while (a = Actor(ti.Next())) if (a.args[0] == k && TimeOf(a) == AjarHinge.EVE) n++;
		return n;
	}
	// a walker 48 wide along the path (MAP10's numbers, on the eve; "; " between, so that eve27.walks() does not take it
	// for the player's walk, 32 clear of a body), in steps of 4, never off the floor: "" or where it stopped
	string Walk48(string path, int t = 2, double r = 24)
	{
		Array<string> q, c;
		path.Split(q, "; ");
		Actor w;
		string bad = "";
		for (int i = 0; i < q.Size() && bad == ""; i++)
		{
			c.Clear();
			q[i].Split(c, ",");
			Vector2 to = (c[0].ToInt() + t * SHIFT, c[1].ToInt());
			if (!w)
			{
				w = Actor.Spawn("Map27Walker48", (to, FloorAt(to)), NO_REPLACE);
				if (!w) return "no walker";
				if (r != 24) w.A_SetSize(r);
				w.bNoTeleport = true;      // (id's monster teleporters in the cave)
				if (!w.TestMobjLocation()) bad = String.Format("no room at the start (%s)", q[i]);
				continue;
			}
			Vector2 from = w.pos.xy;
			int n = max(1, int(ceil((to - from).Length() / 4)));
			for (int k = 1; k <= n; k++)
			{
				if (!w.TryMove(from + (to - from) * k / n, true)) { bad = String.Format("stopped at (%.0f,%.0f) on the way to %s by %s", w.pos.x - t * SHIFT, w.pos.y, q[i], w.BlockingMobj ? w.BlockingMobj.GetClassName() .. "" : "a wall"); break; }
				w.SetZ(w.floorz);
			}
		}
		if (w) w.Destroy();
		return bad;
	}
	void Keepers27(Actor mo)
	{
		if (!At()) return;
		static const int thing[] = { 52, 53, 54 };              // the collar, the horn, the slab's front
		static const int tag[] = { 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, -1, 20 };     // the picture of the tag 1 ... 10, 12
		static const int px[] = { -688, -608, -528, -84, -1128, -84, -512, -704, -84, -608, 0, -1128 };
		static const int py[] = { 658, 658, 658, 592, 604, 648, 230, 230, 704, 174, 0, 682 };
		int stand = 0, cards = 0, tags = 0, kinds = 0;
		string s = "";
		for (int k = 0; k < 3; k++)
		{
			Actor a = PartAt(thing[k], px[k], py[k], 4), b = PartAt(61 + k, px[k], py[k], 24);
			double up = a ? a.pos.z - FloorAt(a.pos.xy) : -1;
			if (a && abs(up - (k == 2 ? 15 : 12)) < 0.5) stand++;
			if (b && b.pos.y < py[k] - 20) cards++;
			s = s .. String.Format("%d: %s %.0f up, card %s; ", k + 1, a ? "there" : "none", up, b ? "there" : "none");
		}
		Check("stKeepersThreeOnPlinths", stand == 3 && cards == 3, s);
		// each number's tag once on the eve, before its thing; no tag of another number; the table's top with 13, 14, 11
		s = "";
		for (int n = 1; n <= 12; n++)
		{
			if (n == 11) continue;
			if (PartsOf(tag[n - 1]) == 1 && PartAt(tag[n - 1], px[n - 1], py[n - 1], 24)) tags++;
			else s = s .. String.Format("%d: %d of it; ", n, PartsOf(tag[n - 1]));
		}
		static const int kind[] = { 0, 1, 2, 3, 4, 5 };         // study27.zs Kind's order: the lamp ... the blue firestick
		static const int no[] = { 4, 5, 6, 7, 8, 9 };
		let ti = ThinkerIterator.Create("AjarStudy27");
		AjarStudy27 d;
		while (d = AjarStudy27(ti.Next()))
			for (int k = 0; k < 6; k++) if (d.args[0] == kind[k] && (d.pos.xy - E(px[no[k] - 1], py[no[k] - 1])).Length() < 2) kinds++;
		bool pallets = stSwitch && (stSwitch.pos.xy - E(px[9], py[9])).Length() < 16 && PartAt(31, px[11], py[11], 16);
		bool skull = PartAt(37, -650, 227, 4) != null;          // the third card's place on the table, 11's
		Check("stNumbers", tags == 11 && kinds == 6 && pallets && skull && PartsOf(21) == 1 && PartsOf(6) == 0,
			String.Format("tags %d of 11 before their things %sDoom's six at 4 to 9: %d; 10 and 12 on their pallets %d; the table's top 13, 14, 11: %d (MAP23's: %d), the skull at 11 %d", tags, s, kinds, pallets, PartsOf(21), PartsOf(6), skull));
		// every place reached by a walker 48 wide out of the round hall
		static const string way[] = {
			"-608,440; -688,540; -688,608", "-608,440; -608,608", "-608,440; -528,540; -528,608",
			"-608,440; -360,440; -340,640; -140,640; -134,592", "-608,440; -860,440; -880,640; -1000,640; -1080,604", "-608,440; -360,440; -340,640; -134,648",
			"-608,440; -512,350; -512,278", "-608,440; -704,350; -704,278",
			"-608,440; -360,440; -340,640; -140,640; -134,700", "-608,440; -400,400; -400,130; -608,130", "-608,440; -608,270",
			"-608,440; -860,440; -880,640; -1000,640; -1084,682", "-608,440; -566,350; -566,270", "-608,440; -650,350; -650,270" };
		int got = 0;
		s = "";
		for (int k = 0; k < way.Size(); k++)
		{
			string w = Walk48(way[k]);
			if (w == "") got++;
			else s = s .. String.Format("%d %s; ", k + 1, w);
		}
		// (and the walker is stopped by a plinth and between two of them: 40 apart in the keepers' pod)
		string w1 = Walk48("-608,440; -608,656"), w2 = Walk48("-648,440; -648,656");
		Check("stEveryPlaceReached48Wide", got == way.Size() && w1 != "" && w2 != "", String.Format("%d of %d places; %sinto a plinth: %s; between two: %s", got, way.Size(), s, w1, w2));
	}
	bool Standing(Actor a) { return a && a.health > 0 && a.InStateSequence(a.CurState, a.SpawnState); }
	void Study27(Actor mo)
	{
		if (At())
		{
			let ti = ThinkerIterator.Create("AjarStudy27");
			AjarStudy27 a;
			int things = 0, ids = 0, solid = 0, raised = 0;
			string s = "";
			while (a = AjarStudy27(ti.Next()))
			{
				things++;
				Actor t = a.thing;
				if (!t) { s = s .. String.Format("%d: none; ", a.args[0]); continue; }
				if (t.GetClass() == AjarStudy27.Kind(a.args[0])) ids++;
				if (t.bSolid) solid++;
				if (abs(t.pos.z - FloorAt(t.pos.xy) - 12) < 0.5) raised++;
				s = s .. String.Format("%d %s at (%.0f,%.0f) %.0f up%s; ", a.args[0], t.GetClassName(), t.pos.x - 2 * SHIFT, t.pos.y, t.pos.z - FloorAt(t.pos.xy), t.bSolid ? ", solid" : "");
				if (t is "AjarStudy27Barrel") stBarrel = AjarStudy27Barrel(t);
			}
			let si = ThinkerIterator.Create("AjarStudy27Switch");
			stSwitch = AjarStudy27Switch(si.Next());
			let pi = ThinkerIterator.Create("AjarStudy27Log");
			stPage = AjarStudy27Log(pi.Next());
			int parts = 0, finds = 0, marble = 0;
			string fs = "";
			let qi = ThinkerIterator.Create("AjarStudy27Part");
			Actor q;
			while (q = Actor(qi.Next()))
			{
				if (q is "AjarStudy27Switch" || q is "AjarStudy27Log") continue;
				parts++;
				double up = q.pos.z - FloorAt(q.pos.xy);
				// the finds on the table (AJYB J, K, L: gfx_study27 SLAB poison, screen, lostsoul), 30 up in the round hall's north pod
				if (q.args[0] >= 35 && q.args[0] <= 37)
				{
					fs = fs .. String.Format("%d at (%.0f,%.0f) %.0f up, floor %.0f, scale %.2f; ", q.args[0], q.pos.x - 2 * SHIFT, q.pos.y, up, FloorAt(q.pos.xy), q.scale.x);
					if (abs(up - 30) < 0.5 && abs(q.pos.y - 227) < 2 && q.pos.x - 2 * SHIFT < -560) finds++;
				}
				if (q.args[0] == 31 && abs(up - 10) < 0.5) marble++;       // the marble block's face (AJYB F), on its pallet
			}
			Info(String.Format("the study: user_study27 %d; %d of Doom's things: %s%d parts; the switch %s; the page %s", AjarStudy27.Bits(), things, s, parts, stSwitch ? "yes" : "no", stPage ? "yes" : "no"));
			Check("stStudyBuilt", AjarStudy27.Bits() == 1 && things == 6 && parts == 98 && stSwitch != null && stBarrel != null && stPage != null
				&& door[CH].frame == F(Map27.S_E), String.Format("things %d, parts %d; ", things, parts) .. DoorS(door[CH]));
			Check("stDoomsOwnOnPlinths", ids == 6 && solid == 6 && raised == 6, String.Format("id's classes %d, solid %d, 12 up on their plinths %d", ids, solid, raised));
			Check("stTableAndMarble", finds == 3 && marble == 1, String.Format("finds on the table %d: %s; the marble's face on its pallet %d", finds, fs, marble));
			// the cave where The Chasm's door leaned until the study (and the gate's left leaf after it, until the merge of
			// the two): bare (no door within 128 of its old place)
			int near = 0;
			for (int n = 1; n < door.Size(); n++) if (door[n] && (door[n].pos.xy - E(-672, -1600)).Length() < 128) near++;
			Check("stCaveBare", near == 0, String.Format("doors near the cave's old lean %d", near));
		}
		Keepers27(mo);
		// the switch: USE from before its face throws it (SW2COMP), USE again throws it back (SW1COMP); nothing moves
		if (At()) { stHeights = Heights(); stMovers = Movers(); stDoorAt = door[CH].pos; h.said = ""; if (stSwitch) PoseFront(mo, stSwitch, 44); PressUse(mo); }
		if (Seg(35) && tt == 34) Check("stSwitchThrown", stSwitch != null && stSwitch.frame == 1 && stSwitch.uses == 1, String.Format("frame %d, uses %d; ", stSwitch ? stSwitch.frame : -1, stSwitch ? stSwitch.uses : -1) .. Where(mo));
		if (At()) Check("stSwitchMovesNothing", abs(Heights() - stHeights) < 0.01 && Movers() == stMovers && (door[CH].pos - stDoorAt).Length() < 0.01 && h.said == "",
			String.Format("the level's floors and ceilings %.1f, then %.1f; movers %d, then %d; said \"%s\"", stHeights, Heights(), stMovers, Movers(), h.said));
		if (At()) PressUse(mo);
		if (Seg(35) && tt == 34) Check("stSwitchBack", stSwitch != null && stSwitch.frame == 0 && stSwitch.uses == 2 && abs(Heights() - stHeights) < 0.01 && Movers() == stMovers,
			String.Format("frame %d, uses %d", stSwitch ? stSwitch.frame : -1, stSwitch ? stSwitch.uses : -1));
		// the barrel (in the round hall's west pod, facing east): three bullets and a rocket from 128 before it (god mode: the rocket's blast); it takes them and stands
		if (At()) { mo.player.cheats |= CF_GODMODE; stHealth = stBarrel ? stBarrel.health : -1; if (stBarrel) Pose(mo, stBarrel.pos.x + 128, stBarrel.pos.y, 180); }
		if (Seg(3)) { double pit = mo.AimLineAttack(mo.angle, 1024); mo.LineAttack(mo.angle, 1024, pit, 10, 'Hitscan', "BulletPuff"); }
		if (At()) Check("stBarrelTakesBullets", stBarrel != null && stBarrel.hits == 3 && stBarrel.health == stHealth && Standing(stBarrel),
			stBarrel ? String.Format("hits %d, health %d (was %d), %s; ", stBarrel.hits, stBarrel.health, stHealth, Standing(stBarrel) ? "standing" : "not standing") .. Where(stBarrel) : "no barrel");
		if (At()) mo.SpawnPlayerMissile("Rocket");
		if (Seg(70) && tt == 69) Check("stBarrelTakesARocket", stBarrel != null && stBarrel.hits >= 4 && stBarrel.health == stHealth && Standing(stBarrel),
			stBarrel ? String.Format("hits %d, health %d, %s", stBarrel.hits, stBarrel.health, Standing(stBarrel) ? "standing" : "not standing") : "gone");
		if (At()) mo.player.cheats &= ~CF_GODMODE;
		// the log page on the desk, read by USE: its six entries, the seventh USE the first again
		UsePage(mo, "stLogEntry1", "Door 5. Test 1. Two clocks set together. One carried through and kept there an hour. Brought back, they agree.");
		UsePage(mo, "stLogEntry2", "Test 2. The ten-year door moves the clock ten years. This door does not move it at all.");
		UsePage(mo, "stLogEntry3", "Test 3. Four hundred yards of line paid out through it. The line is not in the house, nor under it.");
		UsePage(mo, "stLogEntry4", "So: not another year. Another place. The same day there as here.");
		UsePage(mo, "stLogEntry5", "What comes through keeps to the rooms round its door. The fire door has held. No door found on the site leaves this wing.");
		UsePage(mo, "stLogEntry6", "The three doors are one gate. The row in the trials hall was built for it. All three hung: not tried. Not to be tried.");
		UsePage(mo, "stLogSeventhUseTheFirstAgain", "Door 5. Test 1. Two clocks set together. One carried through and kept there an hour. Brought back, they agree.");
		// (the gate's left leaf leaned here until the plain way's rebuild; it hangs in S now: MODE 1 and 7)
	}

	// === MODE=17: the study's views (tools/smoke_MAP27_17.cfg takes the screenshots) ===================================
	// The finds in the round hall's four pods (tools/eve27.py STUDY, MAP10's numbers; since 2026-12-22, the study before),
	// and the study: its desk with the log page. Es() is E() (named apart so that eve27.walks() does not take a camera
	// for a test's walk)
	Vector2 Es(double x, double y) { return E(x, y); }
	// a camera r from thing (x, y), s degrees off its front `face`, looking at it
	void VThing(Actor mo, int n, double x, double y, double face, double s, double r, string what, double pitch = 10)
	{
		double a = face + s;
		V(mo, n, Es(x + r * cos(a), y + r * sin(a)), a + 180, what, pitch);
	}
	void StudyViews27(Actor mo)
	{
		let si = ThinkerIterator.Create("AjarStudy27Switch");
		AjarStudy27Switch sw = AjarStudy27Switch(si.Next());
		let pi = ThinkerIterator.Create("AjarStudy27Log");
		AjarStudy27Log page = AjarStudy27Log(pi.Next());
		V(mo, 0, Es(300, -640), 176, "the study: the first sight, from its way in (id's door 69, an arch)", 2);
		V(mo, 1, Es(-608, -60), 90, "the round hall from the way in: the switch's slab against the north pod, the photographs beside it", 2);
		V(mo, 2, Es(-608, 470), 90, "the round hall: the south pod's three, the keepers'", 2);
		VThing(mo, 3, -84, 592, 180, -30, 90, "thing 4: the tall techno lamp, close from a slant");
		VThing(mo, 4, -1128, 604, 0, 30, 90, "thing 5: the barrel, close from a slant");
		VThing(mo, 5, -84, 648, 180, 30, 90, "thing 6: the short red pillar with the skull, close from a slant");
		VThing(mo, 6, -512, 230, 90, 30, 90, "thing 7: the tall green firestick, close from a slant");
		VThing(mo, 7, -704, 230, 90, -30, 90, "thing 8: the tall green pillar, close from a slant");
		VThing(mo, 8, -84, 704, 180, 30, 90, "thing 9: the short blue firestick, close from a slant");
		VThing(mo, 9, -608, 174, 270, -30, 110, "thing 10: the switch on its pallet, from a slant", 4);
		if (tic == 20 + 70 * 10 - 3 && sw) sw.Used(mo);
		VThing(mo, 10, -608, 174, 270, -30, 110, "thing 10: the switch thrown by USE (SW2COMP)", 4);
		VThing(mo, 11, -1128, 604, 0, 0, 70, "a tag close (thing 5's, the barrel's)", 22);
		V(mo, 12, Es(-860, 645), 180, "the round hall: the west pod's two");
		V(mo, 13, Es(212, -150), 90, "the study: the log page on the desk", 30);
		if (tic == 20 + 70 * 14 + 2 && page) page.Used(mo);
		V(mo, 14, Es(212, -150), 90, "the study: the log page read by USE", 30);
		if (tic == 20 + 70 * 15 + 2 && page) page.Used(mo);
		V(mo, 15, Es(212, -150), 90, "the study: the log page read by USE again", 30);
		V(mo, 16, Es(470, -640), 180, "the study from the cross-shaped hall, looking in through the arch");
		V(mo, 17, Es(-672, -1440), 270, "the cave, where The Chasm's door (then the left leaf) leaned until the study: bare");
		V(mo, 18, Es(-608, 340), 270, "the finds' table in the north pod, from before it", 8);
		V(mo, 19, Es(-566, 276), 270, "find 13: the POISON sign sawn out of The Chasm's wall, on its easel", 12);
		V(mo, 20, Es(-608, 276), 270, "find 14: the computer screen sawn out of its panel, on its easel", 12);
		V(mo, 21, Es(-650, 276), 270, "find 11: the lost soul's skull under its glass bell", 12);
		VThing(mo, 22, -1128, 682, 0, -30, 110, "thing 12: the marble block on its pallet, from a slant", 4);
		V(mo, 23, Es(-350, 645), 0, "the round hall: the east pod's three");
		// the keepers' three (2026-12-23), each from where he stands before it, and from a slant
		VThing(mo, 24, -688, 658, 270, 0, 64, "thing 1: ROSIE's collar, from before it", 22);
		VThing(mo, 25, -608, 658, 270, 0, 64, "thing 2: DUKE's horn, from before it", 22);
		VThing(mo, 26, -528, 658, 270, 0, 64, "thing 3: TINY's prints, from before them", 22);
		VThing(mo, 27, -688, 658, 270, 30, 80, "thing 1 from a slant", 18);
		VThing(mo, 28, -608, 658, 270, 30, 80, "thing 2 from a slant", 18);
		VThing(mo, 29, -528, 658, 270, -30, 80, "thing 3 from a slant", 18);
		V(mo, 30, Es(-608, 400), 270, "the north pod from the hall, the keepers' pod behind him", 4);
		V(mo, 31, Es(-460, 470), 120, "the south pod from the side", 6);
		// AFTER, while the house is still: the eve's things stand there under ten years' dust (map27.zs KeepThings)
		V(mo, 32, A(-608, 470), 90, "AFTER, the still house: the south pod's three", 2);
		V(mo, 33, A(-608, 340), 270, "AFTER, the still house: the finds' table and its two pillars", 8);
		V(mo, 34, A(-350, 645), 0, "AFTER, the still house: the east pod's three");
		VThing(mo, 35, -528 - SHIFT, 658, 270, 0, 64, "AFTER: thing 3, TINY's prints under the dust", 22);
		cur = 20 + 70 * 35 + 30;
	}
	// === MODE=25: doorway 1 AFTER, the night room's door's old self as Doom's door, from both sides (tools/smoke_MAP27_25.cfg
	// takes a screenshot every 6 tics through A and B, then saves and loads for D). A: from the yard, 160 before the frame
	// face, a real USE: the door's rise, its wait, its fall; B: the same from the night room, 160 before the far face;
	// C: walked through both ways, and astride each face while the door comes down; D: a save and a load in the middle
	// of a rise. Each tic one "frame" line (the master's opening, both portals, the far face, the slave's opening)
	const D25_A = 100;               // A's first tic (before it the two views shown once each, while the renderer settles)
	const D25_B = 400;               // B's
	const D25_C = 720;               // C's
	Sector ms25, sb25;
	double lastMZ25, maxGap25[2], minOpen25;
	int lastMD25, gapN25[2];
	Array<int> mStart25, mDir25, mSeq25, sSeq25, mTime25;     // the master's starts (tic, 1 up / -1 down), the sound sequences
	                                                          // on then at either end (sampled), level.maptime then
	int sSeqOn25, mSeqOn25;                           // (sampled each tic: a sequence on at the slave, at the master)
	Array<int> sSeqTic25;                             // the tics a sequence came on at the slave
	Vector3 astrideAt25;
	int hurt25, falls25, risesAfter25, saveAsked25, loadAsked25, savedSeen25, loaded25, loadChecks25, loadBad25;
	string loadSay25;
	transient int live25;                             // (not saved: 0 again at the first tic after a load)
	double loadOpen25;
	bool checked25[6];

	// the tic each frame shows, drawn into it (MODE 25's shots come from a renderer that falls behind the game now and
	// then: tools/frames25.py reads this to name each shot by the tic it shows): at the top left, a white square, then
	// 12 squares, white for a 1, black for a 0, the lowest bit first; 6 by 6, 8 apart
	override void RenderOverlay(RenderEvent e)
	{
		if (CVar.GetCVar("ajar_autotest").GetInt() != 25 || !(level.mapname ~== "MAP27")) return;
		Screen.Clear(2, 2, 8, 8, Color(255, 255, 255));
		for (int b = 0; b < 12; b++) Screen.Clear(10 + 8 * b, 2, 16 + 8 * b, 8, (tic >> b) & 1 ? Color(255, 255, 255) : Color(0, 0, 0));
	}
	string Portal25(Line l) { Line d = l ? l.getPortalDestination() : null; return d ? String.Format("%d", d.GetID(0)) : "off"; }
	void Trace25(Actor mo, string part)
	{
		Line f = L(AF + 1), x = L(AX + 4);
		double so = sb25 ? Opening(sb25) : -1;
		Console.Printf("AJARTEST info frame %s tic=%d open=%.1f portal131=%s slave=%.1f far324: mid=%s top=%s yscale=%.3f solid=%d portal=%s special=%d | 131 top=%s yscale=%.3f | player %s",
			part, tic, Opening(ms25), Portal25(f), so, Tex(x, Side.mid), Tex(x, Side.top), x.sidedef[0].GetTextureYScale(Side.top), (x.flags & Line.ML_BLOCKING) != 0, Portal25(x), x.special,
			Tex(f, Side.top), f.sidedef[0].GetTextureYScale(Side.top), Where(mo));
	}
	// each tic: the master's starts (and the sound sequences on at both ends then), the gap between master and slave
	void Watch25(int k)
	{
		double mz = CZ(ms25);
		int d = mz > lastMZ25 + 0.01 ? 1 : mz < lastMZ25 - 0.01 ? -1 : 0;
		int sOn = sb25 && sb25.CheckSoundSequence(2) ? 1 : 0, mOn = ms25.CheckSoundSequence(2) ? 1 : 0;
		if (sOn && !sSeqOn25) sSeqTic25.Push(tic);
		sSeqOn25 = sOn; mSeqOn25 = mOn;
		if (tic > 2 && d != 0 && d != lastMD25)
		{
			mStart25.Push(tic); mDir25.Push(d); mSeq25.Push(mOn); sSeq25.Push(sOn); mTime25.Push(level.maptime);
			Info(String.Format("the master starts %s at tic %d (opening %.1f); a sound sequence on at the master %d, at the slave %d", d > 0 ? "up" : "down", tic, Opening(ms25), mOn, sOn));
		}
		lastMD25 = d; lastMZ25 = mz;
		if (k >= 0 && sb25 && hg.afterState[1] == AjarHinge.S_MOVED)
		{
			double g = abs(Opening(ms25) - Opening(sb25));
			if (g > maxGap25[k]) maxGap25[k] = g;
			if (g > 2.01) gapN25[k]++;
		}
	}
	// the door's sound at both ends for each start of the master from tic `from` to `to`: Doom's own sequence on at the
	// master (sampled), and the handler's at the slave (AjarHinge.slaveSndTic: the same way, its sector, within 2 tics)
	bool Sounds25(int from, int to, out string s)
	{
		bool ok = true;
		int n = 0;
		s = "";
		for (int i = 0; i < mStart25.Size(); i++)
		{
			if (mStart25[i] < from || mStart25[i] >= to) continue;
			n++;
			int at = -99;
			for (int j = 0; j < hg.slaveSndTic.Size(); j++)
				if (abs(hg.slaveSndTic[j] - mTime25[i]) <= 2 && hg.slaveSndDir[j] == mDir25[i] && sb25 && hg.slaveSndSec[j] == sb25.Index()) at = hg.slaveSndTic[j] - mTime25[i];
			s = s .. String.Format("%s at %d: the master's on %d, the slave's %s; ", mDir25[i] > 0 ? "up" : "down", mStart25[i], mSeq25[i], at != -99 ? String.Format("started %+d tics from it", at) : "none");
			if (at == -99 || !mSeq25[i]) ok = false;
		}
		s = s .. String.Format("the slave's sounds in all: %d", hg.slaveSndTic.Size());
		return ok && n >= 2;
	}
	// at the rise (and the fall) the first tic the master's opening passes 8, 24, 40: the checks of each side
	void AtOpenings25(string who, bool yard)
	{
		static const int at[] = { 8, 24, 40 };
		double o = Opening(ms25);
		for (int i = 0; i < 3; i++)
		{
			int k = (lastMD25 > 0 ? 0 : 3) + i;
			if (lastMD25 == 0 || checked25[k]) continue;
			if (lastMD25 > 0 ? o < at[i] : o > at[i]) continue;
			checked25[k] = true;
			string nm = String.Format("%s%s%d", who, lastMD25 > 0 ? "Rise" : "Fall", at[i]);
			Line x = L(AX + 4);
			// (the face: the mode is all in the still house, before Doom is out, where the night room's door AFTER has VIOLET's
			// face, AJHIB5, as on the eve: hinge.zs FaceAfter; id's BIGDOOR6, AJHB5, only after the break. Until 2026-12-21 AJHB5)
			if (yard) Check(nm .. "PortalOn", LinkedTo(AF + 1, AX + 4), String.Format("open %.1f; ", o) .. Line_(AF + 1));
			else Check(nm .. "SlaveDoor", x.sidedef[0].GetTexture(Side.mid).IsNull() && abs(Opening(sb25) - o) <= 2 && Tex(x, Side.top) ~== "AJHIB5" && LinkedTo(AX + 4, AF + 1) && !(x.flags & Line.ML_BLOCKING),
				String.Format("open %.1f, slave %.1f; ", o, Opening(sb25)) .. Line_(AX + 4));
		}
	}
	bool Shut25(out string s)
	{
		s = String.Format("open %.1f, slave %.1f; ", Opening(ms25), Opening(sb25)) .. Line_(AF + 1) .. "; " .. Line_(AX + 4);
		return Opening(ms25) < 1 && Opening(sb25) < 1 && !L(AF + 1).getPortalDestination() && !L(AX + 4).getPortalDestination();
	}
	void Door25(Actor mo)
	{
		if (tic == 2)
		{
			ms25 = DoorSec(AF + 1); sb25 = L(AX + 4).backsector; lastMZ25 = CZ(ms25);
			Info(String.Format("MODE 25: doorway 1 AFTER %s (door %d); its door sector %d (floor %.0f, ceiling %.0f, its front %d: %.0f..%.0f); the far face's back sector %d (floor %.0f, ceiling %.0f), front %d (%.0f..%.0f); 131 dontpegtop %d, 324 dontpegtop %d",
				AjarHinge.stateNames[hg.afterState[1]], hg.afterOwner[1], ms25.Index(), FZ(ms25), CZ(ms25), L(AF + 1).frontsector.Index(), FZ(L(AF + 1).frontsector), CZ(L(AF + 1).frontsector),
				sb25 ? sb25.Index() : -1, sb25 ? FZ(sb25) : 0, sb25 ? CZ(sb25) : 0, L(AX + 4).frontsector.Index(), FZ(L(AX + 4).frontsector), CZ(L(AX + 4).frontsector),
				(L(AF + 1).flags & Line.ML_DONTPEGTOP) != 0, (L(AX + 4).flags & Line.ML_DONTPEGTOP) != 0));
			Info("start: " .. Line_(AF + 1) .. " | " .. Line_(AX + 4));
		}
		if (tic < 2) return;
		int k = tic < D25_A ? -1 : tic < D25_B ? 0 : tic < D25_C ? 1 : -1;
		Watch25(k);
		Trace25(mo, tic < D25_A ? "-" : tic < D25_B ? "A" : tic < D25_C ? "B" : tic < D25_C + 1400 ? "C" : "D");
		// the two views first, each for a while (the first frames of a new view come late: its textures)
		if (tic == 20)
		{
			Aside(Off(AF + 1, 200), Off(AF + 1, 0), 64);
			Aside(Off(AX + 4, 200), Off(AX + 4, 0), 64);
			PoseAt(mo, AF + 1, 160);
		}
		if (tic == 50) PoseAt(mo, AX + 4, 160);
		// A: from the yard
		if (tic == D25_A) { PoseAt(mo, AF + 1, 160); for (int i = 0; i < 6; i++) checked25[i] = false; }
		if (tic == D25_A + 10) { UseAt(mo, AF + 1, 32); PoseAt(mo, AF + 1, 160); Info("A: USE at the frame face (from 32), back to 160"); }
		if (tic > D25_A + 10 && tic < D25_B) AtOpenings25("yard", true);
		if (tic == D25_B - 1)
		{
			string s;
			Check("yardShutAgain", Shut25(s), s);
			Check("yardSlaveFollows", maxGap25[0] <= 2.01 && gapN25[0] == 0, String.Format("the most apart %.1f, tics more than 2 apart %d", maxGap25[0], gapN25[0]));
			Check("yardSoundsBothEnds", Sounds25(D25_A, D25_B, s), s);
		}
		// B: from the night room
		if (tic == D25_B) { PoseAt(mo, AX + 4, 160); for (int i = 0; i < 6; i++) checked25[i] = false; }
		if (tic == D25_B + 10) { UseAt(mo, AX + 4, 32); PoseAt(mo, AX + 4, 160); Info("B: USE at the far face (from 32), back to 160"); }
		if (tic > D25_B + 10 && tic < D25_C) AtOpenings25("night", false);
		if (tic == D25_C - 1)
		{
			string s;
			Check("nightShutAgain", Shut25(s), s);
			Check("nightSlaveFollows", maxGap25[1] <= 2.01 && gapN25[1] == 0, String.Format("the most apart %.1f, tics more than 2 apart %d", maxGap25[1], gapN25[1]));
			Check("nightSoundsBothEnds", Sounds25(D25_B, D25_C, s), s);
		}
		if (tic < D25_C) return;
		cur = D25_C;
		// C1: through the open door both ways, then shut: no way through either face
		if (At()) UseAt(mo, AF + 1, 32);
		if (Seg(60) && tt == 59) Check("walkDoorOpen", Opening(ms25) >= 100 && LinkedTo(AF + 1, AX + 4) && LinkedTo(AX + 4, AF + 1), String.Format("open %.1f; ", Opening(ms25)) .. Line_(AF + 1) .. "; " .. Line_(AX + 4));
		Walk(mo, "walkYardToNightRoom", AF + 1, AX + 4, 30);
		Walk(mo, "walkNightRoomToYard", AX + 4, AF + 1, 30);
		if (Seg(190) && tt == 189) { string s; Check("walkShutAgain", Shut25(s), s); }
		Stopped(mo, "shutStopsFromYard", AF + 1, 30);
		Stopped(mo, "shutStopsFromNightRoom", AX + 4, 30);
		// C2, C3: astride the frame face, then the far face, while the door comes down
		for (int sd = 0; sd < 2; sd++)
		{
			int face = sd ? AX + 4 : AF + 1, other = sd ? AF + 1 : AX + 4;
			string nm = sd ? "astrideFar" : "astrideFrame";
			if (At()) UseAt(mo, face, 32);
			if (Seg(60) && tt == 59)
			{
				PoseAt(mo, face, 6);
				astrideAt25 = mo.pos;
				mo.player.cheats &= ~CF_GODMODE;
				mo.A_SetHealth(100);
				hurt25 = DamageTo(mo); falls25 = 0; risesAfter25 = 0; minOpen25 = 1e9;
				Info(nm .. ": posed " .. Where(mo) .. String.Format(", open %.1f", Opening(ms25)));
			}
			if (Seg(300))
			{
				if (lastMD25 < 0 && mStart25.Size() && mStart25[mStart25.Size() - 1] == tic) falls25++;
				if (lastMD25 > 0 && mStart25.Size() && mStart25[mStart25.Size() - 1] == tic && falls25) risesAfter25++;
				if (falls25) minOpen25 = min(minOpen25, Opening(ms25));
				if (tt == 299)
				{
					string w = Where(mo) .. String.Format("; open %.1f, slave %.1f; fell %d, up again %d, lowest %.1f", Opening(ms25), Opening(sb25), falls25, risesAfter25, minOpen25);
					Check(nm .. "DoorGoesUpAgain", falls25 >= 1 && risesAfter25 >= 1 && minOpen25 >= 50 && Opening(ms25) >= 100, w);
					Check(nm .. "StaysWhereHeStood", (mo.pos - astrideAt25).Length() < 1, w);
					Check(nm .. "Unhurt", mo.health == 100 && DamageTo(mo) == hurt25, String.Format("health %d, damage %d", mo.health, DamageTo(mo) - hurt25));
					Keys(WALKKEY);
				}
			}
			if (Seg(30) && tt == 29) { Keys(); mo.player.cheats |= CF_GODMODE; Check(nm .. "WalksOn", CameOut(mo, other), OutAt(mo, other)); }
			if (Seg(280) && tt == 279) { string s; Check(nm .. "ShutAfter", Shut25(s), s); PoseAt(mo, AX + 4, 160); }
		}
		// D: a save and a load in the middle of a rise, from the night room
		if (At()) { UseAt(mo, AX + 4, 32); PoseAt(mo, AX + 4, 160); Info("D: USE at the far face"); }
		if (Seg(5000))
		{
			int ph = CVar.FindCVar("ajar_flipphase").GetInt();
			if (saveAsked25 && !live25 && tt > 0 && !loaded25) { loaded25 = tic; Info(String.Format("D: loaded: at tic %d again, open %.1f, slave %.1f", tic, Opening(ms25), Opening(sb25))); }
			live25 = 1;
			if (!saveAsked25 && Opening(ms25) >= 16) { saveAsked25 = tic; Info(String.Format("D: the save asked at tic %d, open %.1f, slave %.1f", tic, Opening(ms25), Opening(sb25))); CVar.FindCVar("ajar_flipsave").SetInt(1); }
			if (ph >= 1 && !loaded25 && !loadAsked25)
			{
				if (!savedSeen25) savedSeen25 = tic;
				if (tic - savedSeen25 >= 20) { loadAsked25 = tic; Info(String.Format("D: saved; the load asked at tic %d, open %.1f, slave %.1f", tic, Opening(ms25), Opening(sb25))); CVar.FindCVar("ajar_flipload").SetInt(1); }
			}
			if (loaded25)
			{
				loadChecks25++;
				Line x = L(AX + 4);
				double o = Opening(ms25), so = Opening(sb25);
				bool ok = abs(o - so) <= 2.01 && (o <= 0 || (LinkedTo(AF + 1, AX + 4) && LinkedTo(AX + 4, AF + 1) && x.sidedef[0].GetTexture(Side.mid).IsNull()));
				if (!ok) loadBad25++;
				if (loadChecks25 == 1) { loadOpen25 = o; loadSay25 = String.Format("after the load (tic %d): open %.1f, slave %.1f; ", tic, o, so) .. Line_(AF + 1) .. "; " .. Line_(AX + 4); }
				if (loadChecks25 == 60)
				{
					Check("loadMidRise", loadOpen25 >= 8 && loadOpen25 <= 100 && Opening(ms25) > loadOpen25 + 50, loadSay25 .. String.Format("; 60 tics on: open %.1f", Opening(ms25)));
					Check("loadInStep", loadBad25 == 0, String.Format("%d of 60 tics out of step; ", loadBad25) .. loadSay25);
					Console.Printf("AJARTEST map27Done=1 checks=%d failed=%d", checks, fails);
					CVar.FindCVar("ajar_done").SetInt(1);
				}
			}
		}
	}
}
