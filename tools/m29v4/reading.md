# MAP29 v4: the ground as built (a reading, 2026-12-13)

Worktree `/data/src/doom/doomer/.wt/ajar/map29-v4` at 397b5f8 (main). Nothing built or run; every fact is read from the
files named. Abbreviations: **SF** = `tools/map_secondfix.py`, **SFT** = `tools/map_secondfix_town.py`, **AYW** =
`tools/map_asyouwere.py`, **M29** = `src/zscript/map29.zs`, **M29T** = `src/zscript/map29town.zs`, **T29** =
`src/zscript/map29test.zs`, **T29T** = `src/zscript/map29towntest.zs`, **SOLVE** = `tools/solve.py`, **AM** =
`tools/ajarmap.py`. Boxes are (x1, y1, x2, y2), MAP29's coordinates (x east, y north). SD = (2496, -2880) is MAP01's
(0, 0) in MAP29 (SF:772); `sdp(x, y)` = MAP01 point + SD.

**Coordinates shared.** MAP30's NOW copy is drawn at MAP29's own coordinates (AYW:5, 13: "in NOW's coordinates" = MAP29's);
THEN is the same + (0, 8192), BEFORE + (0, 16384), AFTER + (0, -8192) (AYW:7, 166-168). So every MAP30 point below,
given in NOW's coordinates, *is* the MAP29 point. MAP29's square is MAP22 + (2176, 704) (SF:8, 311); MAP30's square is
the same ("as MAP30's (whose square is this one, + (0, 0))", SF:1896).

How the engine decides a carried door passes: **only squeeze lines (line id 500) stop a player carrying a door**
(ajar.zs:1582-1598, `Squeeze`: ML_BLOCK_PLAYERS set on every id-500 line while `carried`). Everything else is physical
(the player's own size; a door adds none). "64 wide and 96 high at the least, steps of 24 at most" is the generators'
convention (SFT:46-47), not a rule of the engine. A drop is one-way because a rise over 24 cannot be climbed.
**The game has no way to put a door down** except hanging it or a door stand (T29T, mode 41 comment, line 41: "put back on
the rack by script (the game has no way to put a door down)"). "Leave RED leaning in the cell" therefore needs a stand.

---------------------------------------------------------------------------------------------------------------------
## 1. MAP29's places as built

N = exists at night, D = by day. "Both" unless said. Floors are the sector floors.

| place (name in code) | box | floor | when | source |
|---|---|---|---|---|
| THE SQUARE (scenery until the gate falls) | x 1664..2400, y 64..656 (with SQUARE_BOX 1536, 48, 2816, 1152) | 0 | entered only after the turn (+70 tics) | SF:12-26, 411-543, 1886 |
| pockets past the bus | (1536, 656, 1776, 896), (2576, 656, 2816, 896) | 0 | after the turn | SF:365, 480 |
| lane behind the bus (walked) | (1536, 896, 2816, 1152) | 0 | after the turn | SF:366, 483-487 |
| shelter | (2400, 496, 2688, 656), roof 128 | 0 | after the turn | SF:462-476 |
| bus 10 (a block, body 144) | (1776, 704, 2576, 848) | 144 body | always | SF:507-516, 546 |
| door 4 of bus 10 (the turn's doorway) | mouth x 2208..2272 at y 704; opening y 704..712, shutter 712..720, stub 720..800 | 0 | open from the turn | SF:337-353, 521-527 |
| NOW's square (far off) | NOW_BOX (1536, 8248, 2816, 9344); MAP22 + (2176, 8896) | 0 | from the turn, through door 4 | SF:599, 638-744 |
| NOW's kiosk (secret 3) | KIOSK_IN in MAP22 coords (-464,-848,-240,-656) = (1712, 8048, 1936, 8240) | 0 | after the turn | SF:630-690 |
| gateway passage and gate | passage x 2224..2352, y 48..64; piers (2208..2224) and (2352..2400), y 48..64, 144 high; bars on y 48 x 2224..2352 (line id 2994) | 0 | bars until turn + 70 tics | SF:316-319, 847-871, 1587 |
| the fence | y 64, x 2048..2208 (panels, blocking) | - | - | SF:870 |
| forecourt | (2048, -256, 2400, 48) | 0 | both | SF:751, 811-818 |
| THE BENCH (gate's) | (2232, -176, 2344, -144), faces north; Map29Bench tid 2995 at (2288, -150) | seat 16 | both | SF:758-762, 1567-1570 |
| first-aid post (niche only) | (2016, -144, 2048, -80), sill 40 | - | - | SF:1474, 1589-1592 |
| High Street north half | (2048, -2944, 2400, -256): carriageway x 2128..2320 (floor 0), pavements x 2048..2128 and 2320..2400 (floor 8) | 0 / 8 | both | SF:32-33, 749-752, 819-824 |
| High Street south half | (2048, -3840, 2400, -2944), same split | 0 / 8 | both | SFT:10-14, 72, 316-326 |
| canopy over west pavement | (2048, -3472, 2128, -3216), 3D floor 136..168 | - | - | SFT:74-75, 329 |
| viaduct (unreachable deck) | (2048, -4096, 2400, -3840), deck 352; arch vault (2128, -3968, 2320, -3840) behind blocking gates | 352 / 0 | - | SFT:15-19, 76-80, 344-365 |
| safe deposit's pavement | (2400, -2944, 2480, -2048) | 8 | both | SF:828 |
| its porch | PORCH (2400, -2832, 2480, -2464), ceiling 128 | 8 | both | SF:775 |
| porch's bench | seat (2448, -2592, 2472, -2496), back (2472, -2600, 2480, -2488); Map29Bench tid 2998 at (2454, -2544) | 24..52 | both | SF:780-783 |
| store's dock doorway | (1984, -688, 2048, -560), ceil 192 | 0 | both | SF:908, 941-942 |
| dock (MAP08's, under sky) | (1088, -784, 1984, -464) | 0 | both | SF:65, 921-926; T29:221 |
| shop doorway | (1072, -624, 1088, -528), ceil 128 | 0 | both | SF:909, 945-946 |
| fitting shop (MAP08's) | (560, -1168, 1072, -400); rack plinth (1048, -1080, 1072, -768); fitters' bench (1040, -752, 1072, -640) | 0 | both | SF:66-70, 937-950; T29:222 |
| building site | SITE (1792, -2304, 2032, -1792); wall courses x 1880..1896; pier y -2160..-1936; trestle (1952, -2192, 1976, -2096) | 0 | both | SF:959-1051 |
| hoarding | (2032, -2304, 2048, -1792), a body 144 high | - | - | SF:1040-1041 |
| arcade | ARCADE (1560, -1600, 2048, -1472), glass ceiling at 200 | 8 | both | SFT:35-39, 168-169, 530-546 |
| back lane L1 | (1432, -2976, 1560, -800) | 0 | both | SFT:40-44, 170 |
| back lane L2 | (976, -3104, 1560, -2976) | 0 | both | SFT:171 |
| back lane L3 | (976, -3600, 1104, -3104) | 0 | both | SFT:172 |
| dock's gate | DOCK_GATE (1432, -800, 1560, -784), ceil 160 | 0 | both | SFT:173, 503-506 |
| PALACE (PH) | (1104, -3584, 2048, -3104) | | both | SFT:85 |
| foyer | FOYER (1808, -3568, 2032, -3120), ceil 208; entry (2032, -3408, 2048, -3280) floor 8, ceil 136; step (2000, -3408, 2032, -3280) floor 28 | 48 | both | SFT:122-128, 465, 485 |
| passages | (1648, -3552, 1808, -3456), (1648, -3232, 1808, -3136) | 48 | both | SFT:121, 448-451 |
| auditorium | AUD (1136, -3568, 1648, -3120), ceil 288; tiers 0 (x 1136..1280), 16 (..1376), 32 (..1472), 48 (..1648); seat banks y -3504..-3376, -3312..-3184 at rows x 1344, 1440, 1536 | 0..48 | both | SFT:86-91, 371-382 |
| screen | recess (1120, -3472, 1136, -3216), lip floor 32; film on line x 1136, 160..288 | 32 | both | SFT:92, 383-386 |
| stair to the box | (1808, -3440, 1888, -3280): landing y -3440..-3376 at 144, steps 120, 96, 72 | 72..144 | both | SFT:124, 454-460 |
| projection box | BOX (1664, -3440, 1792, -3248), ceil 272; door (1792, -3440, 1808, -3376) | 144 | both | SFT:93-94, 120, 421-446 |
| back exit | EXIT (1104, -3552, 1136, -3488), leaves x 1116..1120, ceil 112 | 0 | both | SFT:129-130, 405-418 |
| MARKET (hall) | MARKET (2400, -3760, 3232, -3088); HALL (2416, -3744, 3216, -3104), glass 264 | 8 | both | SFT:132-134, 551-570 |
| market gateways | x 2400..2416, y -3616..-3488 and -3360..-3232, ceil 200, standing open | 8 | both | SFT:135, 571-574 |
| market's first-aid niche | x 2528..2592, y -3104..-3072, sill 48 | - | - | SFT:165, 591-601 |
| market clock | Map29TownClock at (3215, -3424), height 168, tid 2971 | - | - | SFT:166, 603-604 |
| cold store (secret 4) | box (2960, -3744, 3216, -3584); inside COLD (2976, -3728, 3200, -3600), ceil 136; door (3088, -3600, 3152, -3584) | 8 | both, in only by Stray | SFT:147-161, 576-589, 626-650 |
| night room | way_home (2480, -256, 2800, 0); VIOLET's far side 205 in west end (recess to x 2416); brass frame 190 in east end (to x 2864) | 0 | both | SF:36-39, 1067-1078 |
| night room's hall | NR_HALL (2400, -368, 2752, -272), ceil 128; door NR_DOOR (2624, -272, 2752, -256) | 0 | both | SF:1068-1076 |
| exchange porch | (2400, -912, 2432, -784), ceil 128 | 8 | both | SF:1083, 1110 |
| exchange front door | leaf sector (2436, -880, 2440, -816) tag 2983; reveals 2432..2436, 2440..2444 | 8 | shut; opens from inside | SF:1084, 1112-1123 |
| CALL OFFICE (secret 1) | CALL_BOX (2444, -1088, 2588, -672), ceil 200; secret (2524, -880, 2588, -816); stray place 270 in east wall x 2588, y -880..-816, stub 18 to x 2606 | 8 | both, in only by Stray | SF:1097-1153 |
| archway | covered (2400, -1280, 2528, -1184), ceil 160; alley (2528, -1280, 2848, -1184) under sky | 0 | both | SF:1159-1181 |
| wash-house porch (MAP04's) | (2848, -1280, 2880, -1184) | 0 | both | map_hinges4.py:176 + DX4 |
| yard (MAP04, DX4/DY4 = 2880, -1344) | (2880, -1344, 4416, -192) | 0 | both | SF:78-81, 1158, 1163-1184; T29:226 |
| MAP04's balcony (scenery, in the excerpt) | MAP04 (-256, 256, 0, 896) = (2624, -1088, 2880, -448) | 160 | - | map_hinges4.py:206; SF:1094-1096, 1166 |
| stairwell to the roofs | door from yard (3408, -1360, 3504, -1344) ceil 128; foot (3408, -1456, 3504, -1360); 16 steps of 20 west to x 2896; top (2800, -1456, 2896, -1360) at 320; exit (2800, -1472, 2896, -1456) | 0..320 | both | SF:1190-1208 |
| the roof | ROOF_BOX (2400, -1744, 3584, -1472); parapet (2400..2416) at 344, blocking line x 2416; chimneys (2640, -1640, 2704, -1576), (3328, -1600, 3392, -1536); skylight (3264, -1744, 3456, -1680); plank walk WALK, 2 high | 320 | both | SF:1189-1243 |
| light well (secret 2) | WELL (3408, -1616, 3568, -1472), kerb 16 at 336 round three sides | 0 | both | SF:1257-1305 |
| SAFE DEPOSIT hall | MAP01 (0,0,768,640) = (2496, -2880, 3264, -2240), ceil 336 | 0 | both | SF:84, 1361 |
| hall's niches | (2624, -2912, 2688, -2880), (3072, -2912, 3136, -2880), floor 32 | - | - | SF:1363-1366 |
| great doors | hall's west wall y -2816..-2688: a texture (GREAT_IN/OUT), shut for good | - | - | SF:1323, 1367, 1372 |
| wicket (squeeze) | (2480, -2672, 2496, -2624) | 8 | - | SF:1324, 1368 |
| well | (3264, -2880, 3520, -2240) | -192 | both | SF:94, 1387-1393 |
| well's stair | x 3456..3520, y -2720..-2464 (8 steps of 24), landing y -2464..-2368 at 0 | -192..0 | both | SF:1328, 1390-1392 |
| lobby | (3520, -2880, 3776, -2240), ceil 336; gangway on end (3520, -2624, 3536, -2496) at 256 | 0 | both | SF:96-99, 1398-1409 |
| strongroom door | reveal (3776, -2624, 3792, -2496); steel door at x 3792, tag 2992 | 0 | open from 11.45 | SF:1329, 1411-1413 |
| vault | VAULT MAP01 (1312, 160, 1632, 480) = (3808, -2720, 4128, -2400), ceil 160; VIOLET at (4114, -2560) | 0 | from 11.45 | SF:100, 1330-1331, 1414-1416 |
| gallery | (2496, -2240, 3264, -2048) | 160 | both | SF:101-102, 1418-1420 |
| lantern | (2944, -2032, 3184, -1856), glazed | 256 | both | SF:103-106, 1335, 1423 |
| lantern's lip | (2976, -2048, 3152, -2032) | 256 | - | SF:1336, 1425 |
| lantern stair to roof | (2992, -1856, 3136, -1760) 4 steps 272..320, then (2992, -1760, 3136, -1744) at 320 | 256..320 | both | SF:1428-1432 |
| narrow stair (gallery to lantern) | squeeze (3208, -2048, 3256, -2048..-2032); stair (3200, -2032, 3264, -1856) 160..256 | 160..256 | - | SF:1338, 1434-1441 |
| service stair | squeeze (3200, -2896, 3248, -2880) in hall's south wall; (3184, -2992, 3248, -2896) at 0; 8 steps x 3248..3456 to -192; foot (3456, -2992, 3520, -2880) | 0..-192 | - | SF:1337, 1443-1451 |

Not entered by anybody: the viaduct's deck and arch vault, MAP04's balcony/roof/loft (scenery), the square before the
turn. The level's player start: on the gate's bench (SF:762, 845; M29:594).

---------------------------------------------------------------------------------------------------------------------
## 2. Every connection

Key: carry = can a door be carried through (engine: only id-500 squeezes refuse; otherwise physical). "Model" = the
link as `PUZZLE.walk` has it (SF:1727-1738); "street" there is one region: forecourt, street both halves, dock, shop,
yard, roofs, lantern, arcade, lanes, Palace, market (SF:1715-1722, SFT:46-49).

| from | to | what | width | 2-way | carry | N / D | read from |
|---|---|---|---|---|---|---|---|
| forecourt | street | open ground | 352 | yes | yes | both | SF:811-824 |
| forecourt | square | gateway passage + iron bars (line 2994, blocking mid) | 128 | yes after fall | yes after fall | shut until turn + 70 tics (GATE_FALLS), then open for good: M29 GateFalls clears textures and Line_SetBlocking | SF:871, 1587; M29:601, 739-778; T29 Walks "gateShut", mode 13 |
| square | pockets, lane behind bus, shelter | open ground | 240 / 256 | yes | yes | after turn | SF:478-487 |
| square (door 4) | NOW's square | fixed doorway, portal 253 (THEN) <-> 153 (NOW); shutter = bus head 3D floor, control sector tag 2989 | 64 | yes | **yes** (no squeeze; T29 mode 19 "empty-handed and with a door") | opens at the turn (M29 OpenDoorway: head's floor to 96) | SF:321-353, 521-527, 566-579, 712-717; M29:686-704, 733; T29:61-64 |
| NOW's square | NOW's kiosk | gap (-448..-384 MAP22) under a half-fallen shutter picture (no block) | 64 | yes | yes | after turn | SF:681-690 |
| street | night room | NR_HALL then NR_DOOR into its south wall | 96 / 128 | yes | yes | both | SF:1068-1078; T29 "streetToNightRoom" |
| street | dock | dock doorway | 128 | yes | yes | both | SF:941-944; T29 streetToDock/dockToStreet |
| dock | fitting shop | shop doorway | 96 | yes | yes | both | SF:945-948; T29 dockToShop/shopToDock |
| dock | back lane L1 | dock's gate, leaves folded back (bodies 144) | 128 (112 between leaves) | yes | yes | both | SFT:173-174, 493, 503-506; T29T 40, 41 |
| street | arcade | arch (masked mid, not blocking) in west front x 2048, y -1600..-1472 | 128 | yes | yes | both | SFT:537-544; T29T 40, 41 |
| arcade | L1 | the same arch at x 1560 | 128 | yes | yes | both | SFT:545-546; T29T 40, 41 |
| L1 | L2 | open ground | 128 | yes | yes | both | SFT:497-498 |
| L2 | L3 | open ground | 128 | yes | yes | both | SFT:497-498 |
| street | building site | squeeze (line 500) in hoarding at x 2048, y -2240..-2192 | 48 | yes | **no** | both | SF:970, 1043-1051; model ("street","site","","squeeze") both ways; T29 mode 23 |
| street | Palace foyer | entry, open doorway (floor 8, ceil 136), step 28, foyer 48 | 128 | yes | yes | both | SFT:126-128, 484-486; T29T 40, 41 |
| foyer | auditorium | two passages (floor 48 = back tier) | 96 | yes | yes | both | SFT:121, 448-451 |
| foyer | projection box | stair (steps 24) to landing 144, box door | 64 | yes | yes | both | SFT:120, 443-460; T29T 41 "up to the box and down" |
| box | auditorium | three ports, one-sided blind portals (32 wide, 174..198) | 32 | - | no (not walked) | both | SFT:106-112, 429-442; T29T 46 |
| auditorium | L3 | back exit: Door_Raise tag 2964, USE either side, shuts after 105 tics | 64 (ceil 112) | yes | yes | both | SFT:404-418; T29T 40, 41 |
| street | market | two gateways standing open | 128 each | yes | yes | both | SFT:571-574; T29T 40, 41 |
| market | cold store | steel door, tag 2965: USE from inside only, Door_Open (stays open) | 64 | one-way out (then both, once opened) | yes (after open) | both | SFT:581-589; model ("cold store","street") |
| site frame 160 | call office / cold store | Stray door from BLANK IV / V hung in the site frame: open 5 s onto a stray place (pool of 2: 270, 271) | 64 | one go | n/a (blank is spent) | both | SF:1014-1028, 1149-1150; SFT:645-646; model `sites`, `pool`, `optional` |
| call office | exchange porch | front door: Door_Raise tag 2983, USE from inside only (line at x 2440, playeruse, repeat), shuts after 105 tics | 64 | one-way out | yes | both | SF:1101-1123; T29 mode 28; model ("call office","street") |
| street | archway / yard | archway covered then alley, wash-house porch | 96 | yes | yes | both | SF:1159-1181; T29 streetToYard/yardToStreet |
| yard | stairwell / roof | door (3408..3504), 16 steps of 20, top at 320 | 96 | yes | yes | both | SF:1196-1208; T29 yardToRoof/roofToYard |
| roof | lantern | lantern stair, 4 steps of 16 down to 256 | 144 | yes | yes | both | SF:1428-1432; T29 roofToLantern/lanternToRoof |
| roof | light well | over the kerb (16), drop 336 | 160 | one-way | yes (but no frame there) | both | SF:1246-1255 |
| light well | stair's foot | bolted door, tag 2984 (USE from the well opens for good) | 64 | one-way, then both | yes | both | SF:1292-1300; T29 mode 24 |
| lantern | gallery | lip, drop 96 | 176 | one-way | yes | both | SF:1425; T29 lanternDownWithDoor / lanternNotFromGallery; model ("street","gallery") |
| gallery | lantern (street) | squeeze x 3208..3256, narrow stair | 48 | yes, but up only matters | **no** | both | SF:1434-1441; T29 lanternSqueezeShutToDoor, lanternStairUpEmpty; model squeeze |
| gallery | hall | GALLERY_GAP drop 160, x 2816..2944 at y -2240 | 128 | one-way | yes | both | SF:1326, 1420; T29 galleryGapDownWithDoor/NotFromHall; model ("gallery","hall") |
| hall | well (lobby) | HALL_GAP drop 192, x 3264, y -2624..-2496 | 128 | one-way | yes | both | SF:1325, 1395; T29 hallGapDownWithDoor/NotFromWell; model ("hall","lobby") |
| well | lobby | well's stair, landing gap x 3520 y -2464..-2368 | 64 / 96 | yes | yes | both | SF:1327-1328, 1390-1401; T29 wellToLobby/lobbyToWell with door (one region "lobby") |
| hall | street | wicket squeeze | 48 | yes | **no** | both | SF:1324, 1368; T29 wicket*; model both ways squeeze |
| well / lobby | hall | service stair, squeeze in hall's south wall | 48 | yes | **no** | both | SF:1337, 1443-1451; T29 service*; model ("lobby","hall","","squeeze") |
| lobby | vault | strongroom door (steel, tag 2992), Door_Open at 11.45 | 128 | yes | yes | **shut at night, open from the morning, for good** (M29 EndWait) | SF:1411-1413; M29:725; model ("lobby","vault","t") both ways, key t at "bench" |
| great doors (hall west wall) | porch | none: a texture on a solid wall, "shut for good" | - | - | - | never | SF:87, 1367, 1372 |
| viaduct arch | vault behind | iron gates, blocking mid, nothing to use | - | - | - | never | SFT:361-362; T29T 40 |
| street | bench | open ground (either bench) | - | yes | yes | both | model ("street","bench") |

**What is open at night and by day is the same for every way of the town.** The market's gateways, the arcade's two
arches, the Palace's entry and back exit, the dock's gate, the archway and the yard are open at night and by day; no
script touches them (M29T has no Door_*/blocking change on any way; SFT:28-30 "two gateways standing open"; T29T 40
walks them all at night). The only changes of a way at the wait/turn: the strongroom door (opens), door 4's shutter
(opens), the gate's bars (fall). Nothing shuts.

---------------------------------------------------------------------------------------------------------------------
## 3. MAP29's present PUZZLE (SF:1723-1757) and what depends on it

```
PUZZLE = dict(
  start="street", goal="exit", complete=True, home_frame=ajarmap.HOME (190),
  names={...NAMES, BLANK1:"BLANK I", BLANK2:"BLANK II", BLANK3:"BLANK III", BLANK4:"BLANK IV", BLANK5:"BLANK V"},
  walk=[("street","night"),("night","street"),
        ("street","gallery"),                      # lantern's lip, drop 96
        ("gallery","street","","squeeze"),         # lantern's narrow stair
        ("gallery","hall"),                        # gallery's gap, drop 160
        ("hall","lobby"),                          # hall's gap, drop 192 (well + stair)
        ("hall","street","","squeeze"),("street","hall","","squeeze"),   # wicket
        ("lobby","hall","","squeeze"),             # service stair
        ("street","bench"),("bench","street"),
        ("lobby","vault","t"),("vault","lobby","t"),
        ("street","site","","squeeze"),("site","street","","squeeze"),   # hoarding
        ("call office","street"), ("cold store","street")],
  keys={"t": "bench"},
  frames={150:"street", 151:"hall", 152:"gallery", 104:"gallery", 102:"hall", 105:"lobby", 190:"night"},
  patterns={150: None, 151: RED, 152: BLUE},
  only={104: ("plain", VIOLET), 102: (BLUE, VIOLET), 105: (RED, VIOLET)},
  stands={301:"lobby", 302:"lobby", 303:"lobby"},
  doors={VIOLET: dict(home="night", lean="vault"),
         BLANK I/II/III (14,15,17): dict(blank=True, lean="street"),
         BLANK IV (19), BLANK V (21): dict(blank=True, lean="site")},
  sites={160: "site"}, pool=["call office","cold store"], pool_only=True,
  optional=("call office","cold store"))
```
Proof printed by the build: "solvable in 11 door actions, 627298 states, 0 stuck" (PLAN.md 59288-59290; not re-run).

Where they are (MAP29 coords):
- pattern 150 PATTERN_SHOP (984, -400)-(1048, -400), out north, floor 0 (SF:911, 1658)
- pattern 151 PATTERN_HALL (2752, -2880)-(2816, -2880), out south (SF:1318, 1660)
- pattern 152 PATTERN_GALLERY (2848, -2048)-(2912, -2048), out north, floor 160 (SF:1322, 1659)
- bay 104 BAY_GALLERY (2496, -2176)-(2496, -2112), out west, floor 160, stub 32 into the pier PIERS (2440..2480, y -2184..-2104) (SF:801-802, 1321, 1665)
- bay 102 BAY_HALL (2848, -2880)-(2912, -2880), out south (SF:1319, 1666)
- bay 105 BAY_LEDGE (3616, -2880)-(3680, -2880), out south (SF:1320, 1667)
- stands 301-303 rails on the lobby's north wall y -2240 at x 3536..3600, 3616..3680, 3696..3760, notches 24 north (SF:1332-1334, 1670-1672)
- BLANK I-III at (1040, -1024/-928/-832) angle 180 on the shop rack (SF:910, 1654-1655); BLANK IV (1984, -2144) angle 0, BLANK V (1964, -2086) angle 90 (SF:979-980, 1027-1028)
- VIOLET leaning (4114, -2560) angle 180 (SF:1331, 1563)
- site frame 160 mouth (1896, -2080)-(1896, -2016), facing east (SF:969-972, 1014)
- stray places 270 (call office, x 2588, y -880..-816, target HOME) and 271 (cold store, x 3200, y -3696..-3632) (SF:1149; SFT:152, 646)
- HOME brass frame 190 / mouth 590 in the night room's east end; VIOLET's far side 205 in its west end (AM:442; SF:1073)

The four secrets (special 1024): CALL_SECRET (2524, -880, 2588, -816) (SF:1100, 1142); the light well floor (SF:1282-1284);
NOW's kiosk (SF:685); COLD_SECRET (3136, -3696, 3200, -3632) (SFT:153, 637).

What the scripts depend on:
- M29 `LinesHung` reads bays 104, 102, 105 and says WORK_WORDS (M29:546-571). SHEET_WORDS names the three lines,
  patterns, "Spares IV and V: at the site" (M29:335). Map29Sheet 20575 + Map29Voice tid 2997 args 1 (SF:1634, 1679-1683).
  Map29Notice 20576 at the three drops (SF:1644-1677) and the trail boards (args 4/5, SF:1699-1708).
- M29 `Map29` handler: OUTDOOR_TAG 2990, LAMP_TID 2991, VAULT_DOOR_TAG 2992, GATE_LINE 2994, DOOR4_SHUT_TAG 2989,
  NOW_DOOR 153, THEN_DOOR 253, NOW_Y 6000, BUS_FACE_Y 704 (blinds found by their AJNSHT uppers at y 704..710), bench
  tids 2995 / 2998, Map29Voice args 0 (the lock), Map29Leaf (one), Map29Stop (one) (M29:297-330, 383-428).
- Ambushers: TURN = 69 (the turn's waves + the town's companies, args[4] place), cause 10 + VIOLET for VIOLET's company
  (CAST, BACK, TAKEN, OUT, LATER, at MAP01 places) (SF:1471, 1483-1616; SFT:606-619).
- M29T: tags 2960 (canopy), 2962 (market light), 2963 (arcade light), 2969 (aid shutter), line 2976 (fire glass);
  camera at (2240, 8296, z 64) facing north; Map29Figure for the first wave (args[0] 69, args[2] 0, args[4] 0)
  (M29T:149-265).
- Tests on the puzzle: T29 modes 1 (played), 2 (recovery), 3 (rules), 4, 5 (pictures of patterns/bays), 15 (run "the
  three lines hung by script"), 14 (company spots, MAP01 coords), 11 (walks), 23, 44, 45 (site/stray). T29:3-90.

---------------------------------------------------------------------------------------------------------------------
## 4. Day and night (the wait on the bench)

Start: USE at a bench (gate's front or back line, or the porch bench's front: special 130 Thing_Activate, SF:1564-1574)
asks; a second USE within 350 tics starts the wait (M29:530-537). The wait is WAIT = 350 tics (M29:316), from either
bench. During it (M29 PassTheNight, 632-653): the player frozen (CF_TOTALLYFROZEN), turned to the bench's angle;
every OUTDOOR_TAG sector's light from its night value to DAY = 224; the sky AJ7SKY -> AJ22SKY at t = 175 under a blend
(level.ChangeSky); the three Map29Clock + the stop's post from 23.50 to 11.45 (49 faces); every LAMP_TID lamp and the
light well's bulkhead put out from t = 270 over 50 tics (each lamp replaced by Map29LampOut); bus 10's blinds up door
by door from t = 100 (their upper AJNSHT -> AJ29BO; door 4 left); music stopped.
Map29Town (M29T:296-321) in step: the market's hall and the arcade 120 -> 208 / 200; the canopy's light 232 -> 192
and its flats out at 0.8; the signal out at 0.8; at 0.8 the market first-aid shutter up (Door_Open tag 2969) and the
fire point's glass broken (line 2976 unblocked).
At the end, one tic (M29 EndWait, 707-736): clocks 11.45, light DAY, sky, lamps, blinds; he stands up; PEACE music;
**Door_Open VAULT_DOOR_TAG speed 8 (the time lock)**; Map29Leaf made visible in door 4 with the set sound; **door 4's
shutter raised** (OpenDoorway); TURN_WORDS. +70 tics the gate's bars fall (GateFalls) and FIGHT music; +50 tics the
company is due (CompanyDue) and LeadOut sends NOW's monsters through door 4 every 35 tics.
NOW's square has its own sky (NOW_SKY_TAG 2988, sky transfer) and no OUTDOOR_TAG: it stays night (SF:593-597, 730-737).

The solver knows only this: key "t" lies in region "bench"; the vault links need "t" (SF:1734-1739). It knows nothing
of the gate, door 4, NOW's square, the light, the companies. SOLVE has **no** way to express "open at night, shut by day":
keys are only gained, never lost (SOLVE:404 "Keys are never lost"), a walk link needs keys present (SOLVE:500-510), there
is no "needs key absent". `causes` (SOLVE:134-147, 444-459) are fixtures the player sets freely to any state in their
`at` regions (reversible), and a fifth element `when` may name a cause state, "hung", "apart", "free" (SOLVE:444-459);
causes are not refused with blanks (SOLVE:928-931) but give no one-way change. A night/day model therefore needs a new
solver element (or a trick such as night and day as two region sets joined by a one-way bench link, which breaks for any
frame, since a frame id belongs to one region).

---------------------------------------------------------------------------------------------------------------------
## 5. The turn and VIOLET's run

- Seen from the gate's bench: he faces north (angle 90) through the gateway (bars at y 48, x 2224..2352) across the
  square to bus 10's south face (y 704); door 4 at x 2208..2272 is in line (SF:758-762, 316-317, 525). At the turn:
  the clocked door's leaf appears (Map29Leaf, AJDT wall sprite, at (2192, 676) angle 330, "open 120 degrees",
  SF:1583-1586; M29:274-278, 728-732), the shutter rises and NOW's square at night shows through door 4, TURN_WORDS
  "The line runs to the same stop, forty years on. / Something is coming the other way." Nobody is seen hanging it.
  From the porch's bench (2,700 south) none of this is seen; only the crash is heard (M29:313, 772-775).
- The Palace's screen shows NOW's square by a camera at (2240, 8296) with the first wave's figures (Map29Figure)
  standing before door 4 from the level's start (M29T:8-13, 157-161, 248-265).
- Time lock 11.45 = the end of the wait (same tic as the turn). Before: USE at the strongroom door says LOCK_WORDS.
- The company of the turn: three waves from NOW through door 4 (0 s, 18, 43 after; SF:1483-1500), plus each town
  place's company when he is there (Palace audience, market mancubi/imps/knights, lane pinch, viaduct cacodemons;
  SFT:210-232, 606-619; M29T:219-230).
- VIOLET's run as built (T29 mode 15, T29:43-47): the bench, the wait; down the street, wicket (empty hands), hall's
  gap, well's stair, lobby, vault, VIOLET taken (cause 10+VIOLET: CAST, then TAKEN 12, OUT 14, LATER 4); **out with
  VIOLET only through the three hung lines (105 lobby -> hall, 102 hall -> gallery, 104 gallery -> street)**; up the
  street to the night room, VIOLET into frame 190, through it: the level ends. The safe deposit as built has no other
  way out for a carried door: all ways in are drops, all ways out squeezes (SF:110-113; model above).
- Door 4 / NOW's square: a door can be carried through door 4 (T29 mode 19); NOW's square has no frame and no way on;
  only the kiosk (secret) and the turn's company.

---------------------------------------------------------------------------------------------------------------------
## 6. MAP30's THEN on the same ground

Frames (AYW:312-320; ids NOW, THEN = +20, BEFORE = +40, AFTER = +60, AYW:142):
- **a (105/125/145/165)**: mouth (1920, 80)-(1984, 80), out (0, -1), floor 0, in a stone pier (1904..2000, y 64..80)
  16 into the square's south side west of the gate (AYW:266-267, 318). In MAP29 that is the fence/notice west of the
  gateway (SF:860-870; MAP29 has the notice x 2000..2048 MAP22 -192..-128); no frame, no pier there.
- **b (106/126/...)**: wall line (1184, -3568)-(1248, -3568), the frame 4 behind it at y -3572, out (0, -1), floor 0:
  the auditorium's **south wall** on its lowest tier, facing north onto the 64-wide side aisle (AYW:312-319). It is
  not in the screen's wall: the screen is on the west wall x 1136, y -3472..-3216 (SFT:92); b is 48..112 east of that
  wall and 96 south of the screen's south end. YELLOW starts there THEN (DOOR_B_AT (1216, -3536)).
- **c (107/127/...)**: wall line (3216, -3456)-(3216, -3392), frame at x 3220, out (1, 0), floor 8: the market hall's
  east wall under the clock (clock at (3215, -3424), height 168), the 112-wide aisle before it. PINK hangs there
  BEFORE (DOOR_C_AT (3184, -3424)); THEN it is PINK's old self, ten years (AYW:126-127).
In MAP29 both b and c (recess 4 + 16 + stub 48) fall in void: south of the PH at y < -3572 nothing (L3 ends at x
1104), east of the market x > 3232 nothing. **Both fit MAP29 without moving anything.**

The three rooms (AYW:95-105, 337-346, 855-902). Night rooms: far side in one end, a brass frame `only` that door in the
other; ceiling floor + 160; ways at floor + 96:

| room | box | floor | far side (out) | home frame (only) | MAP29 on that ground |
|---|---|---|---|---|---|
| X1 (BLUE) | (2480, -256, 2800, 0) | 48 | 202 at (2480, -160..-96), west | 108 at (2800, -160..-96), BLUE | **MAP29's night room exactly** (floor 0; VIOLET's far side 205, frame 190 at the same ends) |
| X2 (YELLOW) | (2528, -1008, 2848, -752) | 96 | 204 at (2528, -912..-848), west: recess + stub to x 2464 | 109 at (2848, -912..-848), YELLOW: recess + stub to x 2912 | call office x 2528..2588 (MAP29 CALL_BOX to 2588, y -1088..-672); MAP04's balcony x 2624..2848 (to 2880, floor 160); far side's stub inside the call office; home frame's stub into balcony and yard (x 2880+) |
| X3 (PINK) | (2592, -1776, 2848, -1456) | 144 | 206 at (2688..2752, -1776), south: to y -1840 | 110 at (2688..2752, -1456), PINK, north: to y -1392 | the roof (floor 320) x 2592..2848, y -1744..-1472 incl. chimney (2640, -1640, 2704, -1576) and plank walk (2824, -1640, 2872, -1472), (2824, -1688, 3064, -1640); y -1776..-1744 void; 110's recess void |

Ways (BEFORE, THEN, NOW only):
| way | box | floor | in MAP29 |
|---|---|---|---|
| X1_OUT, X1 -> hall, drop 48 | (2496, -272, 2560, -256) | 48 | MAP29's NR_DOOR is (2624, -272, 2752, -256): different place |
| HALL (MAP30) | (2400, -368, 2560, -272) ceil 128 | 0 | MAP29's NR_HALL (2400, -368, 2752, -272): MAP30's is shorter |
| X2_OUT, X2 -> exchange front, drop 88 | (2400, -1008, 2528, -944) | 96 | crosses the call office x 2444..2528 and MAP29's exchange window at y -1024..-960 (MAP30 drops that window: EXCH_WINDOWS -1088, -768 vs MAP29 -1088, -1024, -768: AYW:331, SF:1127-1128) |
| X3_OUT, X3 -> street, drop 136 | (2400, -1648, 2592, -1584) | 144 | under MAP29's roof (320) and through its parapet front at x 2400 |
| CHAIN X2 -> X1, drop 48 | (2656, -752, 2720, -256) | 96 | crosses the balcony (y -752..-448) and MAP29's night room's hall (y -368..-272) |
| CHAIN X3 -> X2, drop 48 | (2784, -1456, 2848, -1008) | 144 | crosses the stair's top (2800..2896, -1456..-1360, floor 320), the archway's alley (y -1280..-1184), the balcony (y -1088..-1008) |
| BEFORE: OPEN_GROUND, 8 steps to X3 | (2400, -1712, 2592, -1520) | 8..144 | the roof |

Also different in MAP30 at every time: the archway is 48 deep with its iron gate shut and dark behind
(ARCH (2400, -1280, 2448, -1184), ARCH_BEYOND to 2496; AYW:326-327, 838-842); the dock's gate shut (GATE_SHUT, AYW:88,
926); no yard, stair, roof, light well, lantern; the safe deposit shut but AFTER; the call office not there.

MAP30's graph (AYW:1840-1871): regions R0 (square), R1 (forecourt + street y -1120..-256), R2 (y -1776..-1136, the
arcade, dock gate, L1 north of -1776), R3 (y -2944..-1792 and everything south: site, safe deposit pavement, south
half, Palace, market, lanes) and X1, X2, X3, each at N/T/B/A. At N, T, B: R0<->R1<->R2<->R3 both ways; X3->X2, X2->X1
(drops); X1->R1, X2->R1, X3->R2 (out only). Frames: a in R0, **b and c both in R3**, 108/109/110 in X1/X2/X3 (only
BLUE/YELLOW/PINK). Doors: YELLOW home X2 (home_then X2@T), starts in b THEN (126); PINK home X3, starts in c BEFORE
(147); BLUE home X1, starts in a NOW (105). `old=True`, `after_open=True`; AFTER links R0-R1, R1-R2, R2-R3 exist only
while frame a/b/c AFTER is `free` (no door, no old self). The step: in R3@T unhinge YELLOW from 126 (1 action), walk
(same region) to the market, through PINK's old self in 127 to X3@T (free), drop to X2@T, hang YELLOW in 129 (1 action):
then b holds no YELLOW NOW (106) or AFTER (166), and Doom's wall R1-R2 AFTER can go. (The graph allows this; the printed
6-action solution, PLAN.md 60494, was not re-run or read.)

Fit in MAP29 without moving anything: frames a (no: nothing there, but nothing in the way either), b yes, c yes; X1 =
the night room (needs: floor, BLUE vs VIOLET, its doorway); X2 no (call office, balcony, yard); X3 no (roof, its
walk and chimney); CHAIN X2 no (night room's hall, balcony); CHAIN X3 no (stair top, archway, balcony); X2_OUT no
(call office); X3_OUT no (roof/parapet). What would have to move: the call office (secret 1, stray place 270) or X2;
MAP04's balcony excerpt west of x 2880 (scenery: trimmed() keeps x >= -256 MAP04, SF:1166); the roof's west part, its
chimney and the plank walk's first leg (or X3 under the roof as a 3D floor: roof 320, X3 ceiling 304); the stair's top
and the archway's alley crossing CHAIN X3 (it would need a bridge/3D floor or a route change); the night room's hall
crossing CHAIN X2.

---------------------------------------------------------------------------------------------------------------------
## 7. The figure (loop.zs)

- `LoopFigure` (loop.zs:52-56): radius 16, height 56, not solid, NOTARGET, sprite PLAY (the player's), frames A-D
  cycled while it walks (`fig.frame = moving ? (scene / 5) % 4 : 0`, loop.zs:635), the player's translation
  (loop.zs:651).
- Its route is not data: it is a `switch (step)` in `SceneTick` (loop.zs:587-643): step 0 Appear at W(128, -1420)
  after 35 tics; 2 WalkTo W(60, -1294); 3 TakeRed; 4-5 WalkTo W(128, -1290) then W(128, -1270); 6 HangRed; 7 pause 40;
  8 Forward 368 through the frame and turn south after 234; 9 open the capsule. W() adds the watched cell's offset
  (loop.zs:242). WalkTo moves SPEED = 4 a tic by TryMove (loop.zs:120, 658-665).
- Carrying: `LoopPack` (loop.zs:60-64), a WALLSPRITE AJD1 (RED's door sprite) at scale 0.68, set 14 to the figure's
  left, along its way (loop.zs:636-641). The clocked door's own sprite is AJDT (ajar.zs:193; Map29Leaf uses it), so a
  pack of the clocked door is a sprite change (enemies.zs:292 has the index list AJD1..AJD9, AJDT, AJDY).
- Hanging: `HangRed` calls `h.Hang(red, h.FindFrame(WATCH_FRAME))` on the real RED door and a real frame (loop.zs:693-705)
  and `h.PlaySet(fig)`. MAP29's door 4 is no frame: it is a fixed doorway with a shutter and a scenery leaf
  (Map29Leaf). A figure "hanging the clocked door in door 4" would be: the figure with an AJDT pack walks to door 4, then
  the script does what EndWait does (leaf visible, OpenDoorway, the set sound). Nearest existing thing that hangs doors
  in frames by itself: the thief/porter (AjarThief : AjarWorker, enemies.zs:208; porter `into=frame`, SOLVE:31-36),
  a monster, not a puppet.
- MAP30's end uses it once (loop.zs:29-33): in the capsule, the Doom guy takes RED, hangs it in the watched frame 112
  pointed at MAP01's hall (201), walks out and is gone when no eye place sees it.

---------------------------------------------------------------------------------------------------------------------
## 8. cell() (map_hinges1.py:85-89)

`CELL = rect(0, -1500, 256, -1244)` (map_hinges1.py:48): 256 x 256, floor 0, ceiling 128, light 170, wall AJBRICK
(floor/ceiling the udmf defaults AJFLOOR / AJCEIL, udmf.py:39-40). One frame: `ajarmap.recess((96, -1244), (160, -1244),
(0, 1), 0, frame=101, target 201)`: in the north wall, x 96..160, empty, facing north, opening (with RED) onto RED's far
side 201 in MAP01's hall's west wall (map_hinges1.py:89; hall recess at (0, 288)-(0, 352), line 157 of the file). RED
leans at RED_LEANS (48, -1258) angle 270; two candles (20, -1480), (236, -1480); the start (128, -1420). In MAP01 the
cell has **no walking way in or out**: only its frame.

Free ground round MAP29's hall (2496, -2880, 3264, -2240):
- west: the porch and the street. None.
- north: the gallery (floor 160) over the whole width.
- east: the well (floor -192).
- south: between the hall's south wall (y -2880) and the market's north side (y -3088; the market's first-aid niche
  reaches y -3072 at x 2528..2592): **x 2496..3184, y -3088..-2912, 688 x 176** (y -2944..-2880 is now taken by the
  niches to -2912, pattern 151's stub to -2936 and bay 102's to about -2944, which v4 drops; the niches stay unless
  moved). x 3184..3520, y -2992..-2880 is the service stair. A 256 x 256 cell does not fit south of the hall; 176 deep
  is the most (160 at the niche).
- south-east, south of the service stair / well / lobby: **x 3248..4400, y < -2992** is void (the market ends at x
  3232): e.g. (3248, -3264, 3504, -3008) or (3536, -3216, 3792, -2960) is a 256 x 256 room clear of everything (bay
  105's stub (3616..3680, to -2944) goes in v4).
- north-east, north of the lobby and vault: **x 3264..4400, y -2240..-1744** void (the roof begins at y -1744 west of
  x 3584).
- north-west, behind the houses north of the gallery: **x 2416..2944, y -2048..-1744** void (beside the gallery, not
  the hall; MAP30's X3 begins at y -1776).
- MAP01's own place for its far side (hall west wall y -2592..-2528) has, behind its 16-thick wall, the porch's bench
  (back x 2472..2480, y -2600..-2488) and the porch.

---------------------------------------------------------------------------------------------------------------------
## 9. Rusted / old doors in a one-time map

- `ajarmap.door(m, colour, x, y, frame=id, old=40)` (AM:231-241): a colour door hung from the start and rusted, forty
  years (thing args[3] OLD_DOOR = 4). At load (ajar.zs:1537-1543) it becomes an OLD door, `oldYears = 40`, its far side's
  surround aged; nobody takes it down or swaps it. Only 40: `assert old in (0, 40)` (AM:240) and the load sets 40.
  Ten-year looks exist only for old selves made by then.zs at THEN of a door hung BEFORE (then.zs:115-121, 1679-1701).
- The model: `stays={frame: colour}` (SOLVE:65-68, 657-660) plus the door `dict(home=<far side's region>, frame=id)`:
  it hangs from the start, joins its frame's region and its home both ways, and is never unhinged or swapped. Example,
  MAP03 (map_hinges3.py:255, 395-413): `ajarmap.door(m, YELLOW, -700, 448, frame=105, old=40)`,
  `stays={105: YELLOW}`, `YELLOW: dict(home="gods", frame=105)`.
- `stays` works with blanks, patterns and stands: solve() refuses blanks with `old`/times (SOLVE:928-931) and stands
  with `old`/times (SOLVE:933-934), not with `stays`; a pattern may not be a `stays` frame (SOLVE:942-943); a blank is
  never cut at a `stays` frame (`_cuttable`, SOLVE:406-414). `old=True` itself is a times rule and is refused with
  blanks and stands.
- The far side is the colour's far side line, far_id(colour) = 200 + colour (AM:79-80): PINK 206, YELLOW 204, as
  MAP30's rooms have them. A recess with `far_colour` makes it (map_hinges1.py:157 is an example).

---------------------------------------------------------------------------------------------------------------------
## 10. Ids in use

MAP29 (SF:119-127, 173, 320-334, 380, 469-470, 600, 634, 1101, 1268, 1333, 1467-1471, 1634, 1644; SFT:58-62; AM:11, 442-444, 1000, 1678-1680, 1768-1771):
- Line ids: 102, 104, 105 (bays), 150, 151, 152 (patterns), **153 and 253 (the turn's doorway: stay)**, 160 (site
  frame), 190 / 590 (HOME frame / mouth), 205 (VIOLET's far side), 270, 271 (stray places), 500 (squeezes), 2972-2974
  (ports), 2975 (glare), 2976 (fire glass), 2994 (gate). Free for frames and far sides: 101, 103, 106-149, 154-159,
  161-189, 191-204, 206-249, 254-269, 272-289 (stray range 270..289).
- Sector tags: 2940.. (bus 10's heads, BUS_HEAD_TAG upward, asserted below 2950), 2950.. (NOW's heads), 2960-2969 (town),
  2982 (trestle), 2983 (call door), 2984 (well gate), 2988 (NOW sky), 2989 (door 4 shutter's control), 2990 (outdoor),
  2992 (vault door). Free: 2970-2981 as tags (2970/2971 are thing ids), 2985-2987, 2991, 2993-2999 as tags, 3000+.
- Thing ids: 301-303 (stands), 2970 (signal), 2971 (market clock), 2991 (lamps), 2995 (gate bench), 2996 (lock voice),
  2997 (sheet voice), 2998 (porch bench); frames/patterns carry their line id as tid.
- DoomEdNums: 20001/20002 (frame/door), 20222 (AjarTownStand), 20560-20562 (fitter), 20570-20583 (MAP29 own). Free near:
  20563-20569, 20584-20599 (src/mapinfo.txt; 20600 UturnLever, 20640, 20660, 20700 taken).
MAP30 (AYW:142-152, 308, 356, 908-912, 1221): frames 105-110 (+20, +40, +60), far sides 202, 204, 206 (+20 ...), bus
doorways 151-153 / 251-253, 500, board lamps 705-707, 725-727, 745-747, 765-767; end 101-104, 111-114, 201, 261, 263,
2682-2689, 2692, 2694, 2696, 2698; sector tags 3041-3043, 3051 (3050 free), 3080.. (bus heads); town 2960-2979 NOW,
3060-3079 THEN, 3160-3179 BEFORE, 3260-3279 AFTER; thing ids 21-26, 950; DoomEdNum 20700. MAP29 and MAP30 are separate
maps: ids need not differ between them.

---------------------------------------------------------------------------------------------------------------------
## 11. What the built ground contradicts or makes hard in the outline

1. **No night ways and day ways exist.** Every way of the town is open at night and by day (section 2). The only
   changes: strongroom door, door 4, gate (all open, nothing shuts). And SOLVE cannot model a way that shuts with the
   day (keys only gained; causes reversible): decision 6 needs both a build and a solver change.
2. **Decision 2 vs 6 (the outline against itself):** PINK hangs in the market and he comes through it at night, but
   the market is to be shut at night. With PINK's far side in X3 and X3 reachable only by PINK (MAP30), the market must
   be open at night, or entered at night some other way.
3. **The Palace shut by day vs MAP30 THEN:** MAP30 THEN is the town by day (light 224) and its first step takes YELLOW
   off frame b inside the Palace; MAP30's Palace front is open at THEN. Shut by day in MAP29 means MAP30 THEN changes
   (or b is reached by the back exit from L3, which MAP30 has opening by USE).
4. **MAP30's X2 and MAP29's call office want the same ground** (x 2528..2588, y -1008..-752), and X2_OUT crosses the
   call office; X2 also lies over MAP04's balcony, its home frame's stub in the yard. The outline keeps secret 1.
5. **X3 lies under MAP29's roof** (floor 320 over X3's 144..304) where the night's roof walk, a chimney and the plank
   walk are; CHAIN X3 crosses the stair's top and the archway; X3_OUT cuts the parapet front. The roofs are to be "a
   necessary step" (decision 7) and the way into the lantern is over them.
6. **CHAIN X2 crosses the night room's hall**; MAP30's X1 is BLUE's room at floor 48 with an exit at x 2496..2560,
   MAP29's is VIOLET's way home at floor 0, its door at x 2624..2752.
7. **RED's pattern at MAP01's far-side place** (hall's west wall, y -2592..-2528) has the porch's bench and the porch
   behind a 16-thick wall; a pattern's stub needs 32 or more (SF:795-800); the pier that gave room went on 2026-12-10.
8. **VIOLET's run without the ladder:** nothing lets a carried door out of the safe deposit but hung doors (the great
   doors are a texture "shut for good"). If RED ends leaning in the cell, some other door must hang as VIOLET's way out,
   in no frame MAP30 shows, or a way out must open by day (none is built).
9. **"Leaning in the cell" needs a stand:** the game cannot put a door down elsewhere (T29T:41). MAP01's cell has no
   way in but its frame; MAP29's has to be walkable, and a 256 x 256 cell does not fit beside the hall (176 deep south).
10. **The marine at the turn:** door 4 is a fixed doorway, not a frame: "hanging" is a scripted show. The turn is seen
    only from the forecourt; the porch's bench also starts the wait, from 2,700 away. LoopFigure's route is a
    hand-written switch, its pack RED's sprite (AJDT exists for the clocked door).
11. **"Ten years rusted":** a door rusted from the start is forty years in code (AM:240, ajar.zs:1541); ten needs a small
    change (the ten-year look exists in then.zs).
12. **"YELLOW at the Palace's screen":** frame b is on the auditorium's south wall beside the screen's end, not in the
    screen's wall.
13. **MAP30 shuts what MAP29 opens:** MAP30's archway is a gated 48-deep recess and the dock's gate is shut at every
    time, no yard or roofs. If the day's run in MAP29 uses the archway/yard/roofs or the dock's gate, MAP30's THEN
    (the same day) contradicts it.
14. Smaller: MAP29's door 4 lets a door through (T29 mode 19), MAP30's same door (doorway 2) is behind a squeeze
    (AYW:54-58, 721-724). MAP30's exchange front lacks MAP29's window at y -1024 (to make X2_OUT).

PLAN.md against code: PLAN's stage 1 gives the cold store's outside as 3024..3216 and inside 160 by 128; the code has
COLD_BOX x 2960..3216, COLD 224 x 128 (widened in stage 2, SFT:147). PLAN 61114-61228 says "the gate stays shut all
night, as built": true (bars now at y 48, moved from y 64 on 2026-12-13, SF:317). The PLAN sections read as keys agreed
with the code otherwise in what was checked.
