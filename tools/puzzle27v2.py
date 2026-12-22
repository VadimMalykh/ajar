"""MAP27 "Vacant Possession", the second version (PLAN.md, "MAP27, the second version: the outline", and "MAP27, the
second version: the survey and the model (2026-12-06)"): the level as the outline has it, as a model, in the manner of
tools/puzzle27.py (which stays: the level as built uses it). Nothing here is built.

    python3 tools/puzzle27v2.py                 the lines for every hall H, both readings of The Chasm's far doorway
    python3 tools/puzzle27v2.py H=HL way        one hall (HL, ST, W, CV), with the shortest ways written out
    python3 tools/puzzle27v2.py H=HL extras     one hall: the cards, The Chasm AFTER, the journeys, the Flip's cost
    python3 tools/puzzle27v2.py report          everything the PLAN.md section quotes (slow: an hour or more; each
                                                hall's run takes some 5 minutes and 300 MB)
Switches as KEY=0/1 (NO_KILL, REVIVE, FAR_EVE_ONLY, NO_CHASM_AFTER) or FLIP_MODE=flip|choose|both.

Two times: the EVE (0) and AFTER (1). Places, the same at both times (tools/puzzle27.py's, and three new):
  W   the west (id's start, round hall, octagon, yard, cross-shaped hall)
  ST  the store (yellow card AFTER)          HL  the south-east hall (blue card AFTER)
  XA  the exit's outer room                  XB  the exit's inner room           NR  the night room
  CV  the cyberdemon's cave                  FR  the found room
  CC  The Chasm's corridor (where the ledges begin)   CP  The Chasm's far platform   GH  The Chasm's gatehouse
  PK  the found door's place: behind the wall of H that the tenant bursts (on the eve a part of H)
The hall H with the row of three frames (K1, K2, K3) is a parameter: HL, ST, W or CV.

Six wide doors: F the Flip (its far side ST or HL, by its side), X the exit's (XA), NIGHT the night room's (NR), and
The Chasm's three leaves L, M, R (each GH). Eight frames: D1, D2, D3 in W (D3 asks the yellow card AFTER), BRASS in
NR, FAR on CP, K1 K2 K3 in H. The gate is whole when K1, K2, K3 hold L, M, R.

READINGS (where the outline does not say, the plainest reading; each numbered, the PLAN.md section lists them):
 1. Everything tools/puzzle27.py has stays as it is there: id's doors and locks AFTER (door 174 from inside, the blue
    card's doors 174 and 148, 148 one way from XB until opened from XA), id's teleporter ST -> CV AFTER, the ten-year
    door (TF in W, and the found door's frame G), the found door's states and four swaps, the lever on the eve, the cards
    taken on arrival AFTER, "a carried door is never put down", the swap, the wide doors moved on the eve only, the
    back passages shut, an empty frame no way at either time, anything may be carried on a walk.
 2. Every frame takes every wide door: a door hung in K1..K3 is a door of H like any other (X in K2: H <-> XA). The
    lock stays with D3 alone; it holds both ways (as puzzle27.py).
 3. A leaf hung alone in any frame is a way to GH, its own far side ("its own third"); in the row out of order each
    leaf in the row is still a way H <-> GH (the outline's posts at the seams keep the lab's trap out of play; the
    model has no trap).
 4. The Flip: hung (by a hang or a swap) it opens onto the side that is next, and the other becomes next; taken down,
    nothing changes; its first hang opens onto FLIP_FIRST (default ST: the store's, as the store's door leaned where the
    Flip leans). AFTER it opens onto the side it was last hung with (its old self, as every hung door).
 5. The Chasm is one place: its tenant and what leans or hangs in it are the same from both times. The player in it
    has the time he came in from (as today's two copies behave): he moves a wide door there only if he came from the
    eve, and its far sides and far doorway lead back to his own time. FAR_EVE_ONLY (the second reading): a door hung in
    FAR joins CP to its place on the eve, whatever time the player came in from; its far side AFTER is shut.
 6. The tenant starts in GH. On the eve (the player's time EVE, The Chasm included), whenever the gate is whole and
    the tenant is in GH, it is in H at once. AFTER it never comes through (the outline: "only ... on the eve"). Once in
    H it stays in H until it is killed (whole or not, the gate does not take it back). It never blocks the player (no
    fights in the model).
 7. A kill is a move of its own that costs no door move: in GH (from either time; The Chasm is one place) when it is
    there, or in H on the eve when it is there. A dead tenant stays dead (REVIVE, a switch: a dead tenant is back in
    GH whenever the player crosses the ten-year door).
 8. AFTER, the wall of H is burst exactly when the tenant is in H (on the eve; it cannot change while the player is
    AFTER, so "at the moment he goes AFTER" and "now" are the same). Burst: H <-> PK AFTER; whole: PK is shut AFTER.
    On the eve PK is a part of H (H <-> PK always).
 9. The found door hangs AFTER from the start in G, in PK (puzzle27.py's "found"); the frame G and its twin are in PK.
10. As the level begins (the outline): AFTER at W, empty hands, the ten-year door leaning by TF; on the eve NIGHT hangs
    in D2, X leans on CP, the Flip in XA, the leaves L in CV, M in ST, R in HL. The cards: yellow in ST, blue in HL.
11. The ledges (CC <-> CP) are counted at both times (The Chasm is at war at both hours).
12. The leaves are told apart only by the gate's order, and the model counts the gate whole when K1, K2, K3 hold the
    three leaves in any order: the three frames stand side by side in H and are alike in every other rule, so whoever
    hangs a leaf in the row can hang it in its own frame at no cost more (exact for reachability, for what is lost and,
    without REVIVE, for the counts; with REVIVE a second whole gate might cost a reordering in H). So the model keeps
    the leaves as one kind, K1 ~ K2 ~ K3, and D1 ~ D2 (both in W, no lock: alike in every rule).
13. The walks cost nothing and are folded into the states (COLLAPSE): on the eve the player's place is his whole part
    (the eve's walks are all two-way); AFTER his part is the places he can walk to and back from, and he holds every
    card and door 148 he can fetch and come back with (having them takes nothing away: every rule only opens more).
    Exact for door moves, journeys, what is lost and who is shut in; the ways are written out with their walks found
    again step by step. The number of states is the folded one.
14. (The revised outline, VARIANT=A, B, C, D, DB; TENANT=T or T2.) The tenant T is never in the gatehouse (GH is plain
    ground; "tenant=GH" in a state means "waiting", out of reach). Whenever the gate is whole on the eve and no tenant
    is alive in H, one comes into H at once; it stays there (it cannot go back through the gate); it is killed only in
    H on the eve. Killed, the wall is whole AFTER, and another comes only when the gate has been broken (a leaf taken
    from the row) and made whole again; T2: also at once when the player comes to the eve through the ten-year door
    with the gate still whole. Variant A: one leaf leans on The Chasm's platform (CP), not in the south-east hall. B: as
    A, id's doorway 2 walled (no frame D2), VIOLET hung in D1. C: as B, the Flip's first hang onto the hall.
15. (VARIANT=D, DB: The Chasm between the hours.) Every leaf hung in a frame of the house has in GH an eve mouth (to
    that frame's place on the eve) and an AFTER mouth (to the same place AFTER); a player in The Chasm leaves by either,
    whatever time he came in from, but with a door of any kind in his hand only by the mouth of the time he came from.
    His time in The Chasm is still the time he came in from: he moves a door there only if he came from the eve (he
    can always step out of the eve mouth and in again). A leaf in the far doorway joins the platform to GH. The far
    doorway: FAR_EVE_ONLY (a door there leads from the platform to its place on the eve, and back only from the eve),
    with nothing carried from AFTER through it. The lock of D3 AFTER: the yellow card into The Chasm from the house,
    nothing out of it.
16. (VARIANT=SB: the level as built in the second version's stage (b), PLAN.md "MAP27, the second version, stage (b):
    the gate"; tools/puzzle27.py runs it for the build.) B's doorways, doors and starting places (the leaves in CV, ST
    and CP), the row K1 K2 K3 in HL, the gatehouse GH; no tenant (TENANT "none": nothing ever comes through the whole
    gate, no wall is burst, PK is never reached AFTER); the found door and its frame G where stage (a) has them, in
    the cave CV (FD_PLACE), FR off CV.
17. (VARIANT=BS) B with the left leaf leaning in the study, in W (the level as built since 2026-12-07).
18. (SECRET_ROOM, 2026-12-16: PLAN.md "MAP27: the secret night room, the model".) In place of the short passage behind
    the found room's gate a secret night room SR, its way in the gate (FR <-> SR AFTER while the lever is pulled), its
    brass frame SB taking any door; the secret way out is a door in SB and the player in SR AFTER (the lever pulled and
    the found door hung, as before, are what it takes to come there). "after": SR is there AFTER only; what can be in
    the hand AFTER is what the level has: no wide door (they move on the eve only: hinge.zs Narrow keeps them from the
    ten-year frame, and AFTER every one is an old self, rusted, or not there), the ten-year door (it hangs in SB only
    with TY_IN_SB: the game refuses it a frame with no other time, then.zs ClockedRefuses), the found door (it goes where it
    was found: hinge.zs Refuses). OWN_AT / OWN_FRAME: a door of SR's own AFTER (the smallest changes asked about).
    "both": SR at both times, on the eve open from FR (the lever's room) and its SB's twin taking any wide door, which is
    then a doorway on the eve like any other; its old self AFTER is the door in SB (as MAP27's plain night room: NIGHT
    hung on the eve in the brass frame's twin). `python3 tools/puzzle27.py sr` runs the level's check under each.
19. (OWN_X, 2026-12-18: the study "BLUE elsewhere", Vadim's "could we put blue door in some other place at least?") The
    own door BLUE away from SB, on the level as built (VARIANT BSR), its rules in own_moves() and the switches OWN_T,
    OWN_STAND (a door stand: any door leant, taken, swapped: night.zs, fitter.zs; OWN_STAND_ONLY: BLUE's alone),
    OWN_NARROW (64: through the gate and the ten-year door; OWN_64 "game": it hangs in TF and G at both times by hinge.zs's
    width rule, OWN_EVE_HANG the reading of a hang on the eve, where its far side has no copy), GATE_LETS_OWN, G_NARROW,
    FD_FOUND_WAY (the found door as found joins PK and FR AFTER). Stands: a door on one is at (OWN_AT, OWN_T): STANDP,
    TY_STAND, FD_STAND. The walks AFTER folded with what the hand is stopped by (after_extra: HB, GB). Not modelled: a
    door wider than 64 carried through the ten-year door hung in G (the scripts let it: G is not in hinge.zs Narrow; it
    needs the found door out of the hand, so a stand); tools/puzzle27.py's study counts the states where it could.
    `python3 tools/puzzle27.py study NAME ...` runs them.
24. (OUTBLUE, 2026-12-22: PLAN.md "MAP27: Doom's part follows its door, the full version, part 2".) OUTANY with reading 19's
    B2os-CP: BLUE 64 on a rack of its own on The Chasm's far platform, SB 64; the rack takes only BLUE, BLUE hangs only in
    SB; G stops a wide door in hand. OWN_T_STRICT: the rack stands AFTER alone (as built), not at both times (reading 5).
    ORDERED: the gate is whole only with each leaf in its own frame of the row (hinge.zs rule T), the leaves told apart:
    the check that reading 12's "any order" says the same (OUTBLUEO; tools/puzzle27_order.py).
23. (OUTANY, OUT1U, 2026-12-21.) As OUT1, S's old self AFTER a way W - GH from the start (the player starts inside
    Doom's area); OUTANY: Doom out for good the first time a leaf hangs on the eve in any frame but S (OUT_ANY).
22. (OUT1, OUT1P, OUT3, 2026-12-21.) SPREAD1's house, but Doom comes out for good (DOOM_OUT, flag DOUT) the first time
    one leaf (OUT1) or three (OUT3) hang in the row on the eve: the cards lie AFTER iff it is out; L's old self in S AFTER
    is a way W - GH only then (the study sealed before); OUT_HOLE (OUT1P): from then the burst hole joins HL and W at
    both times.
21. (SPREAD1, SPREAD3, 2026-12-21: "Doom's part follows the gate", Vadim's choice.) LOOPT without FOUND_GATE and
    LEAF_NO_OLD (a leaf hung on the eve has its old self AFTER in the same frame, a way from that frame's place to GH, as
    BSR), the blue card in HL as BSR. STUDY_FRAME: a frame S in W (the study's), wide, at both times, taking the gate's
    leaves only; L starts hung in it. SPREAD (1 or 3): id's cards lie AFTER (blue in HL, yellow in ST: both outside the
    study's wing, which the model cannot tell from the rest of W) only while at least SPREAD leaves hang in the row on
    the eve; a card taken is kept.
"""
import sys
import heapq
from array import array
from collections import deque

EVE, AFT = 0, 1
TNAME = {EVE: "EVE", AFT: "AFTER"}
PLACES = ["W", "ST", "HL", "XA", "XB", "NR", "CV", "CC", "CP", "GH", "FR", "PK", "SR"]
P = {p: i for i, p in enumerate(PLACES)}
W, ST, HL, XA, XB, NR, CV, CC, CP, GH, FR, PK, SR = range(13)
CHASM = {CC, CP, GH}
DOORS = ["F", "X", "NIGHT", "leaf", "leaf", "leaf"]   # the leaves told apart by the gate alone (reading 12)
F, X, NIGHT, L, M, R = range(6)
LEAVES = (L, M, R)
TYH, FDH, NONE, OWNH = 6, 7, 8, 9                # hand: a wide door 0..5, the ten-year door, the found door, nothing,
                                                 # the secret night room's own door (reading 18)
FRAMES = ["D1", "D2", "D3", "FAR", "BRASS", "K1", "K2", "K3"]
SAY = ["D1|2", "D1|2", "D3", "FAR", "BRASS", "the row", "the row", "the row"]   # (D1 ~ D2, K1 ~ K2 ~ K3: reading 12)
D1, D2, D3, FARF, BRASS, K1, K2, K3 = range(2, 10)   # a door's position: 0 leans, 1 in the hand, 2.. a frame
SF = 23                                  # reading 21: a wide door's position: hung in S, the study's frame (W)
LEANP, HANDP = 0, 1
ROW = (K1, K2, K3)
FAR_OF = {X: XA, NIGHT: NR, L: GH, M: GH, R: GH}
YB, BB, D148, LEVER = 1, 2, 4, 8
OWN_HAND, OWN_SB, OWN_TAKEN0 = 16, 32, 64     # reading 18 (flags): the own door in the hand, hung in SB, not where it began
OWN_SHIFT, OWN_FMASK = 7, 15 << 7    # reading 18, OWN_ANY (flags): the house's frame (D1 .. K3) the own door hangs in AFTER


def own_frame(flags):
    return (flags >> OWN_SHIFT) & 15
SBF = 30                                 # reading 18: a wide door's position: hung in SB's twin on the eve (SECRET_ROOM "both")
STANDP = 31                              # reading 19: a wide door's position: on the stand (OWN_STAND on the eve)
P64_SHIFT, P64_MASK = 11, 7 << 11        # reading 19 (flags): the 64 own door hung in TF or G: 1 TF AFTER, 2 TF on the eve
P_TF_A, P_TF_E, P_G_A, P_G_E = 1, 2, 3, 4  # (its old self in TF AFTER), 3 G AFTER, 4 G on the eve (its old self in G AFTER)
DOUT = 1 << 17                           # reading 22 (flags): Doom is out (set for good, DOOM_OUT)
HB, GB, FDW = 1 << 14, 1 << 15, 1 << 16  # reading 19, the AFTER walks' extra only (never in a state): the hand is stopped at
                                         # the gate, at G; the found door as found is a way PK <-> FR AFTER
TY_LEAN, TY_HAND, TY_TF, TY_G, TY_SB, TY_STAND = range(6)
FD_FOUND, FD_HAND, FD_HUNG, FD_STAND = range(4)


def p64(flags):
    return (flags >> P64_SHIFT) & 7


def own_wide_hand(hand):
    """reading 19: a door wider than 64 in the hand (a wide door, the 128 own door)"""
    return hand < 6 or (hand == OWNH and not OWN_NARROW)


def gate_blocks(hand):
    return GATE_NARROW and (hand < 6 or (hand == OWNH and not OWN_NARROW and not GATE_LETS_OWN))


def after_extra(s):
    """the flags the AFTER walks hang on besides the cards"""
    e = s[8] & (LEVER | OWN_FMASK | DOUT)
    if OWN_X:
        e |= (s[8] & P64_MASK) | (HB if gate_blocks(s[2]) else 0) | (GB if G_NARROW and own_wide_hand(s[2]) else 0) \
            | (FDW if FD_FOUND_WAY and s[5] == FD_FOUND else 0)
    return e


def own_at_start(flags):
    """reading 19: the own door where it began (leaning there, or on its stand)"""
    return not flags & (OWN_HAND | OWN_SB | OWN_TAKEN0 | OWN_FMASK | P64_MASK)


def own_here(pl, t):
    """reading 19: the player at the own door's start (its stand): there at its time; in The Chasm at both (reading 5)"""
    return pl == OWN_AT and (t == OWN_T or (pl in CHASM and not OWN_T_STRICT))


def stand_holds(s):
    """reading 19: what is on the stand: "own", "ty", "fd", a wide door 0..5, or None"""
    if own_at_start(s[8]):
        return "own"
    if s[4] == TY_STAND:
        return "ty"
    if s[5] == FD_STAND:
        return "fd"
    return next((d for d in range(6) if s[3][d] == STANDP), None)
FL_NEVER = 0                                     # the Flip's side: 0 never hung, else ST or HL (place index)
TN_GH, TN_H, TN_DEAD = range(3)

# switches (set by configure())
H = HL                    # the hall with the row
FAR_EVE_ONLY = False      # reading 5's second reading
REVIVE = False            # reading 7's switch
TENANT = "gh"             # "gh": the outline's first tenant (reading 6, 7); "T": the revised outline's (reading 14);
                          # "T2": T, and a new one also at once when the player comes to the eve with the gate whole
NO_FRAMES = ()            # frames that are not there (variant B: D2, id's doorway 2 walled)
NO_LEDGES_EVE = False     # the ledges never crossed on the eve (is it needed?)
VARIANT = ""
CHASM_D = False           # variant D: The Chasm between the hours (reading 15)
JFIRST = False            # the ways written out are the ones with the fewest journeys through the ten-year door first
JW = 1000                 # (then the fewest door moves): a journey weighs JW door moves in the search
D3_BOTH = False           # D: the lock of D3 asks the yellow card out of The Chasm's AFTER mouth too
FD_BACK = False           # a mending: the found door may be hung back in G AFTER (where it was found)
NO_LEDGES = False         # the ledges never crossed, at either time (can the fight be skipped?)
FL0 = None                # the Flip's side at the start when it starts hung (HUNG0)
ALLOWED = YB | BB         # cards that may be picked up
NO_CHASM_AFTER = False    # the player never enters The Chasm from AFTER (is it needed?)
NO_KILL = False           # no kill moves
SECRET_ROOM = None        # reading 18: the secret night room SR behind the found room's gate: None (the passage, the
                          # level as built), "after" (SR AFTER only), "both" (SR at both times, open from FR on the eve)
TY_IN_SB = False          # reading 18: the ten-year door hangs in SB AFTER (the game refuses: SB has no other time)
OWN_AT = None             # reading 18: a door of SR's own, AFTER only, leaning at this place (FR or SR); it hangs in SB
                          # and nowhere else, and is 128 wide (it does not go through the ten-year frame)
OWN_FRAME = False         # reading 18: ... or hung at the start in a frame of its own in SR, and hung back there at will
GATE_NARROW = False       # reading 18 as built (2026-12-16): the gate (64 wide) lets no wide door through, either way
                          # (hinge.zs Narrow, GATE_LINE), so the own door stays in SR; the narrow doors pass
OWN_ANY = False           # reading 18, as the game has it without GATE_NARROW: the own door (128 wide, a colour door of Ajar's) hangs AFTER in
                          # any of the house's 128 frames that is empty AFTER (no old self in it: an old self is rusted,
                          # hinge.zs), a way from that frame's place to SR (its far side) AFTER, D3's lock as for any door;
                          # while it hangs there, nothing hangs in that frame's twin on the eve (then.zs OldRefuses: "A
                          # door hangs in this frame at a later time."); taken down again from the frame's side
OWN_X = False             # reading 19 (2026-12-18, the study "BLUE elsewhere"): the own door's rules below in place of
                          # reading 18's own-door code (which stays as it is for VARIANT=BSR, the level's check)
OWN_T = AFT               # reading 19: the time the own door starts at (on the eve: B3); in The Chasm both (reading 5)
OWN_T_STRICT = False      # reading 24: in The Chasm too its start (the rack) is there at OWN_T alone
ORDERED = False           # reading 24: the gate whole only in order, the leaves told apart (no reading 12)
OWN_STAND = False         # reading 19: it starts on a door stand at OWN_AT (night.zs NightStand, fitter.zs AjarFitterStand):
                          # any door the player holds there is leant on it, taken again, swapped for the one on it
OWN_NARROW = False        # reading 19: the own door is 64 wide (an ordinary Ajar door; SB 64 too): through the gate and
                          # the ten-year door in hand (hinge.zs Narrow stops only doors wider than 64)
OWN_64 = "game"           # reading 19, OWN_NARROW: "game": it hangs in every 64 frame by hinge.zs's width rule: SB AFTER,
                          # the ten-year frame TF and the found door's frame G at both times (then.zs OldRefuses,
                          # ClockedRefuses and the swaps as for any colour door); "sb": in SB alone (a new rule, as the
                          # found door's in hinge.zs Refuses)
OWN_EVE_HANG = True       # reading 19, "game": hung on the eve (its far side has no copy then: then.zs FarAt gives its NOW
                          # id 202, which MAP27 does not have) it opens onto nothing on the eve, and its old self AFTER
                          # (then.zs OldHang: FarCopy at THEN, 222) stands open onto SR; False: refused on the eve (a new rule)
OWN_STAND_ONLY = False    # reading 19: the stand takes the own door and no other (a new rule: the game's stands take any)
GATE_LETS_OWN = False     # reading 19 (A): the gate's Narrow (hinge.zs GATE_LINE) lets the own door through (a new rule)
G_NARROW = False          # reading 19: the found door's frame G (64; lines 124/144) stops a door wider than 64 in hand,
                          # as the ten-year frame does (a new rule: hinge.zs Narrow lists TEN_A, TEN_E and GATE_LINE only)
FD_FOUND_WAY = False      # reading 19: the found door as found (hung AFTER in G from the first tic, new and open onto its
                          # far side 221) joins PK and FR AFTER, as the scripts have it (reading 9 left it out)
FD_PLACE = PK             # where the found door's frame G (and its twin) and the ten-year door hung there are (SB: CV)
ROW_LEAVES_ONLY = False   # a diagnostic (not the level): the row's frames take the leaves and no other door
OPEN174 = False           # a diagnostic (not the level): door 174 opens from the west AFTER without the blue card
NO_SWAP4 = False          # a diagnostic (not the level): on the eve the ten-year door is not swapped into G for the found door
FLIP_MODE = "flip"        # "flip" (the rule), "choose" (the player picks the side at each hang), "both" (onto both)
FLIP_FIRST = ST
FOUND_GATE = False        # reading 20 (2026-12-21, the gate as a loop): AFTER the gate hangs whole in the row from the
                          # first tic (found hanging): H <-> GH AFTER always; a leaf hung in the row on the eve is a way
                          # H <-> GH on the eve only (it makes no old self AFTER)
ROW_BOUND = False         # reading 20: a leaf hangs only in the row's frames, the row's frames take only leaves
BURST_KEEP = False        # reading 20: PK is walled at both times until the tenant comes; from then burst for good at
                          # both times, whatever happens to the tenant or the leaves (no second tenant)
LEAF_NO_OLD = False       # reading 20 (the coordinator's word, 2026-12-21): a leaf hung outside the row on the eve has no
                          # old self AFTER: that frame is empty AFTER (no way through)
LEAF_STAND = False        # reading 20 (for the coordinator's decision): each leaf's leaning place (W, ST, CP) a stand that
                          # takes a leaf back on the eve (a leaf leant there is picked up again as at the start)
TY_TF_ONLY = False        # reading 20 (the coordinator's word, 2026-12-21): the ten-year door hangs only in TF, at both
                          # times; G refuses it (NO_TENYEAR), so no swap of it for the found door there
STUDY_FRAME = False       # reading 21: the frame S in W (the study's), wide, at both times, the leaves only
SPREAD = 0                # reading 21: the cards lie AFTER only while at least SPREAD leaves hang in the row (0: always)
EXIT_NEEDS_DOOM = False   # reading 21, rule X: the way out (NR AFTER, NIGHT in BRASS) and the secret (SR AFTER, a door in
                          # SB) count only while the cards' condition holds (Doom holds the house as he leaves)
ROW_KEEPS = False         # reading 21, rule K: a leaf hung in the row on the eve is never taken down again (nor swapped)
DOOM_OUT = 0              # reading 22 (OUT1, OUT3): Doom is out for good (flag DOUT) from the first time this many leaves
                          # hang in the row on the eve; the cards lie AFTER iff it is out; S AFTER a way only then
OUT_ANY = False           # reading 23 (OUTANY): Doom is out from the first time a leaf hangs on the eve in any frame but S
OUT_SEAL = True           # reading 22: S's old self AFTER a way W - GH only once Doom is out (False, reading 23: always)
OUT_HOLE = False          # reading 22 (OUT1P): from then the burst hole joins HL and W at both times
BLUE_AT = HL              # reading 20: where the blue card lies AFTER (PK)
SYMMETRY = True           # reading 12: D1 ~ D2, K1 ~ K2 ~ K3, and the leaves told apart by nothing (the gate: three
                          # leaves in the row)
COLLAPSE = True           # the eve's walks folded into the player's part (exact for door moves: the eve's walks are
                          # all two-way and cost no move); the ways are written out with the walks found again
LEAN = {F: XA, X: CP, L: CV, M: ST, R: HL}      # reading 10
HUNG0 = {NIGHT: D2}


def frame_place(f):
    return {D1: W, D2: W, D3: W, FARF: CP, BRASS: NR, SBF: SR, SF: W}.get(f, H)


def say(f):
    if f == SBF:
        return "SB's twin"
    if f == SF:
        return "S"
    return "D1" if f in (D1, D2) and D2 in NO_FRAMES else SAY[f - 2]


def configure(**kw):
    g = globals()
    for k, v in kw.items():
        assert k in g, k
        g[k] = v


def gate_whole(pos):
    if ORDERED:
        return (pos[L], pos[M], pos[R]) == (K1, K2, K3)
    return {pos[L], pos[M], pos[R]} == {K1, K2, K3}


def hung(f):
    return 2 <= f <= 9 or (f == SF and STUDY_FRAME)


def row_count(pos):
    return sum(1 for d in LEAVES if pos[d] in ROW)


def cards_lie(pos, flags=0):
    """reading 21: id's things lie AFTER (outside the study's wing) while Doom holds the house; reading 22: once Doom is
    out"""
    if DOOM_OUT:
        return bool(flags & DOUT)
    return row_count(pos) >= SPREAD


def burst(tn):
    return tn == TN_H or (BURST_KEEP and tn == TN_DEAD)


# ---------------------------------------------------------------- one step
def walks(s):
    """(label, ledge?, new state) for each walk of one step out of the player's part (COLLAPSE: the walks inside it
    cost nothing and are folded into the state)."""
    if not COLLAPSE:
        return [(lab, led, canon(n)) for lab, led, n in walks1(s)]
    out = []
    for q in part(s):
        for lab, led, n in walks1((q, s[1], s[2], s[3], s[4], s[5], s[6], s[7], s[8])):
            c = canon(n)
            if c != s:
                out.append((lab, led, c))
    return out


def part(s):
    """the places of the player's part: on the eve every place he walks to (the eve's walks are all two-way); AFTER the
    places he can walk to and back from with the cards he holds (reading 13)"""
    if s[1] == EVE:
        return eve_part(s)
    return after_node(s[3], s[6], s[7], s[5], s[0], s[8] & 7, after_extra(s))[2]


AFTER_NODE = {}


def after_reach(pos, fl, tn, fd, p, f, memo, extra=0):
    key = (p, f)
    r = memo.get(key)
    if r is None:
        r = {key}; st = [key]
        while st:
            q, g = st.pop()
            for lab, led, n in walks1((q, AFT, NONE, pos, TY_LEAN, fd, fl, tn, g | extra)):
                if n[1] != AFT:
                    continue
                k = (n[0], n[8] & 7)
                if k not in r:
                    r.add(k); st.append(k)
        memo[key] = r
    return r


def after_node(pos, fl, tn, fd, p, f, extra=0):
    """(the part's first place, the cards and d148 the player can fetch and come back with, the part's places);
    `extra`: the flags the AFTER walks hang on besides the cards (the lever, the own door's frame)"""
    key = (pos, fl, tn, fd == FD_HUNG, extra)
    memo = AFTER_NODE.get(key)
    if memo is None:
        memo = AFTER_NODE[key] = {}
    res = memo.get(("n", p, f))
    if res is None:
        r = after_reach(pos, fl, tn, fd, p, f, memo, extra)
        fs = f
        for q, g in r:
            if q == p:
                fs |= g
        r2 = after_reach(pos, fl, tn, fd, p, fs, memo, extra)
        members = tuple(sorted(q for q, g in r2 if g == fs and (p, fs) in after_reach(pos, fl, tn, fd, q, fs, memo, extra)))
        res = memo[("n", p, f)] = (members[0], fs, members)
    return res


def walks1(s):
    pl, t, hand, pos, ty, fd, fl, tn, flags = s
    out = []

    def go(b, lab="", nt=None, setf=0):
        out.append((lab, lab == "ledges", (b, t if nt is None else nt, hand, pos, ty, fd, fl, tn, flags | setf)))

    if pl in CHASM and t == AFT and NO_CHASM_AFTER:
        pass
    # plain walks
    if OUT_HOLE and flags & DOUT:
        if pl == H:
            go(W, "the burst hole")
        elif pl == W:
            go(H, "the burst hole")
    if t == EVE:
        pairs = ((W, CV), (XA, XB), (XB, NR), (CC, CP), (GH, CC)) + ((H, PK),) * (not BURST_KEEP or burst(tn))
        for a, b in pairs:
            if (NO_LEDGES_EVE or NO_LEDGES) and (a, b) == (CC, CP):
                continue
            if pl == a:
                go(b, "ledges" if (a, b) in ((CC, CP),) else "")
            elif pl == b:
                go(a, "ledges" if (a, b) in ((CC, CP),) else "")
    else:
        for a, b in ((XB, NR), (GH, CC)) + (() if NO_LEDGES else ((CC, CP),)):
            if pl == a:
                go(b, "ledges" if a == CC and b == CP else "")
            elif pl == b:
                go(a, "ledges" if a == CC and b == CP else "")
        if pl == ST:
            go(CV, "id's teleporter")
        if pl == CV:
            go(W, "door 174 from inside")
        if pl == W and (flags & BB or OPEN174):
            go(CV, "blue door 174")
        if pl == XA and flags & (BB | D148):
            go(XB, "blue door 148", setf=D148)
        if pl == XB and flags & D148:
            go(XA, "blue door 148")
        if FOUND_GATE:
            if pl == H:
                go(GH, "through the found gate")
            elif pl == GH:
                go(H, "through the found gate")
        if burst(tn):
            if pl == H:
                go(PK, "the burst wall")
            elif pl == PK:
                go(H, "the burst wall")
        if OWN_X:
            gate_shut = flags & HB or gate_blocks(hand)
        else:
            gate_shut = GATE_NARROW and hand not in (NONE, TYH, FDH)
        if SECRET_ROOM and flags & LEVER and not gate_shut:
            if pl == FR:
                go(SR, "the found room's gate")
            elif pl == SR:
                go(FR, "the found room's gate")
        of = own_frame(flags)
        if of and not (of == D3 and not flags & YB):
            a = frame_place(of)
            if pl == a:
                go(SR, f"through the own door in {say(of)}")
            elif pl == SR:
                go(a, f"through the own door in {say(of)}")
        if OWN_X and p64(flags):
            # reading 19: the 64 own door in TF or G AFTER, or its old self there (hung on the eve): onto SR AFTER
            a = W if p64(flags) in (P_TF_A, P_TF_E) else FD_PLACE
            w = "through the own door" + ("'s old self" if p64(flags) in (P_TF_E, P_G_E) else "") + \
                (" in TF" if a == W else " in G")
            if pl == a:
                go(SR, w)
            elif pl == SR:
                go(a, w)
        if SECRET_ROOM == "both":
            # a wide door hung in SB's twin on the eve: its old self in SB AFTER stands open onto its far side
            for a, b in eve_sr_links(pos, fl)[1:]:
                if pl == a:
                    go(b, "through the old self in SB")
                elif pl == b:
                    go(a, "through the old self in SB")
    # through the hung wide doors
    for d in range(6):
        f = pos[d]
        if not hung(f):
            continue
        if FOUND_GATE and t == AFT and f in ROW:
            continue                    # (reading 20: the row AFTER is the found gate's, whatever hangs on the eve)
        if LEAF_NO_OLD and t == AFT and d in LEAVES:
            continue
        if DOOM_OUT and OUT_SEAL and t == AFT and f == SF and not flags & DOUT:
            continue                    # (reading 22: the study AFTER sealed until Doom is out)                    # (reading 20: a leaf's frame outside the row stands empty AFTER)
        a = frame_place(f)
        if CHASM_D and d in LEAVES:
            # reading 15: a leaf hung in a frame has an eve mouth and an AFTER mouth in GH
            if f == FARF:
                if pl == CP:
                    go(GH, "through a leaf in FAR")
                elif pl == GH:
                    go(CP, "through a leaf in FAR")
                continue
            if pl == a and not (t == AFT and f == D3 and not flags & YB):
                go(GH, f"through a leaf in {say(f)}")
            elif pl == GH:
                locked = D3_BOTH and f == D3 and not flags & YB
                if not (locked and t == AFT):
                    go(a, f"out of {TNAME[t]}'s mouth of the leaf in {say(f)}")
                if hand == NONE and not (locked and 1 - t == AFT):
                    go(a, f"out of {TNAME[1 - t]}'s mouth of the leaf in {say(f)}", nt=1 - t)
            continue
        if d == F:
            if fl == FL_NEVER:
                continue
            sides = (ST, HL) if FLIP_MODE == "both" else (fl,)
        else:
            sides = (FAR_OF[d],)
        if t == AFT and f == D3 and not flags & YB:
            continue
        for b in sides:
            if a == b:
                continue
            if f == FARF and FAR_EVE_ONLY:
                # CP <-> its place on the eve, whatever time the player came into The Chasm from
                if pl == a and not (CHASM_D and t == AFT and hand != NONE):
                    go(b, f"through {DOORS[d]} in FAR, to the eve", nt=EVE)
                elif pl == b and t == EVE:
                    go(a, f"through {DOORS[d]} in FAR")
                continue
            if pl == a:
                go(b, f"through {DOORS[d]} in {say(f)}")
            elif pl == b:
                go(a, f"through {DOORS[d]} in {say(f)}")
    # reading 18, "both": on the eve SR is open from FR, and a door in SB's twin is a doorway to its far side
    if SECRET_ROOM == "both" and t == EVE:
        for a, b in eve_sr_links(pos, fl):
            lab = "into the secret night room" if (a, b) == (FR, SR) else "through a door in SB's twin"
            if pl == a:
                go(b, lab)
            elif pl == b:
                go(a, lab)
    # the ten-year door
    tfp = {TY_TF: W, TY_G: FD_PLACE}.get(ty)
    if OWN_X:
        # reading 19: TF stops a door wider than 64 (hinge.zs Narrow); G only with G_NARROW (the wide doors through G
        # are not modelled: tools/puzzle27.py's study counts the states where the scripts would let one through)
        ty_ok = hand in (NONE, FDH) or (hand == OWNH and OWN_NARROW)
    else:
        ty_ok = hand in (NONE, FDH)
    if tfp is not None and tfp == pl and ty_ok:
        out.append((f"through the ten-year door (in {'TF' if ty == TY_TF else 'G'}) to {TNAME[1 - t]}", False,
                    (pl, 1 - t, hand, pos, ty, fd, fl, TN_GH if (tn == TN_DEAD and (REVIVE or (TENANT == "T2" and t == AFT))) else tn,
                    flags)))
    # the found door, hung on the eve: PK <-> FR at both times
    fd_way = fd == FD_HUNG or (OWN_X and FD_FOUND_WAY and fd == FD_FOUND and t == AFT)
    if fd_way and not (OWN_X and G_NARROW and (flags & GB or own_wide_hand(hand))):
        if pl == FD_PLACE:
            go(FR, "through the found door")
        elif pl == FR:
            go(FD_PLACE, "through the found door")
    res = []
    for lab, led, n in out:
        if NO_CHASM_AFTER and n[0] in CHASM and n[1] == AFT:
            continue
        res.append((lab, led, arrive(n)))
    return res


def arrive(s):
    pl, t, hand, pos, ty, fd, fl, tn, flags = s
    if t == AFT:
        c = {ST: YB, BLUE_AT: BB}.get(pl, 0)
        if c & ALLOWED and (not (SPREAD or DOOM_OUT) or cards_lie(pos, flags)):
            flags |= c
    if DOOM_OUT and t == EVE and (row_count(pos) >= DOOM_OUT
                                  or (OUT_ANY and any(hung(pos[d]) and pos[d] != SF for d in LEAVES))):
        flags |= DOUT                                        # (reading 22: Doom out for good)
    if TENANT == "none":
        return (pl, t, hand, pos, ty, fd, fl, tn, flags)     # (reading 16: no tenant)
    if TENANT != "gh" and tn == TN_DEAD and not gate_whole(pos) and not BURST_KEEP:
        tn = TN_GH            # the gate broken: the next whole gate brings another (reading 14)
    if t == EVE and tn == TN_GH and gate_whole(pos):
        tn = TN_H
    return (pl, t, hand, pos, ty, fd, fl, tn, flags)


def flip_next(fl):
    return FLIP_FIRST if fl == FL_NEVER else (HL if fl == ST else ST)


def moves(s):
    """(kind, words, new state): kind 1 a move of a door or the lever, 2 a kill. With COLLAPSE, the moves from every
    place of the player's part (the words say where)."""
    if not COLLAPSE:
        return [(k, w, canon(n)) for k, w, n in moves1(s)]
    out = []
    for q in part(s):
        for k, w, n in moves1((q,) + s[1:]):
            out.append((k, f"[{PLACES[q]}] " + w, canon(n)))
    return out


EVE_PART = {}


def eve_sr_links(pos, fl):
    """reading 18, "both": the eve's walks of SR: FR <-> SR, and SR <-> the far side of a door hung in SB's twin"""
    out = [(FR, SR)]
    for d in range(6):
        if pos[d] != SBF:
            continue
        sides = ((ST, HL) if FLIP_MODE == "both" else (fl,)) if d == F else (FAR_OF[d],)
        out += [(SR, b) for b in sides if b not in (SR, FL_NEVER)]
    return out


def eve_links(pos, fl, fd, bur=True, hole=False):
    """the walks of the eve (all two-way) as pairs, under this layout"""
    pairs = [(W, CV), (XA, XB), (XB, NR), (GH, CC)] + ([(H, PK)] if bur or not BURST_KEEP else []) + \
        ([(W, H)] if hole else []) + \
        ([] if NO_LEDGES_EVE or NO_LEDGES else [(CC, CP)])
    if SECRET_ROOM == "both":
        pairs += eve_sr_links(pos, fl)
    if fd == FD_HUNG:
        pairs.append((FD_PLACE, FR))
    for d in range(6):
        f = pos[d]
        if not hung(f):
            continue
        a = frame_place(f)
        if d == F:
            if fl == FL_NEVER:
                continue
            sides = (ST, HL) if FLIP_MODE == "both" else (fl,)
        else:
            sides = (FAR_OF[d],)
        for b in sides:
            if a != b:
                pairs.append((a, b))
    return pairs


def eve_part(s):
    """the places the player reaches on the eve by walking alone (his part), in index order"""
    pos, fl, fd = s[3], s[6], s[5]
    gshut = OWN_X and G_NARROW and own_wide_hand(s[2])     # (reading 19: G stops a wide door in hand)
    bur = burst(s[7])
    hole = bool(OUT_HOLE and s[8] & DOUT)
    key = (pos, fl, fd == FD_HUNG and not gshut, bur, hole)
    t = EVE_PART.get(key)
    if t is None:
        parent = list(range(len(PLACES)))

        def find(a):
            while parent[a] != a:
                parent[a] = parent[parent[a]]; a = parent[a]
            return a
        for a, b in eve_links(pos, fl, FD_HAND if gshut else fd, bur, hole):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[max(ra, rb)] = min(ra, rb)
        t = tuple(find(p) for p in range(len(PLACES)))
        EVE_PART[key] = t
    root = t[s[0]]
    return tuple(p for p in range(len(PLACES)) if t[p] == root)


def canon(s):
    """the leaves in order of where they are (reading 12; the one in the hand is then L); on the eve the player's place
    is the first place of his part"""
    pos = s[3]
    if SYMMETRY:
        # D1 and D2 are alike in every rule (both in W, no lock), and so are K1, K2, K3 (reading 12): their contents in
        # order
        q = list(pos)
        of = own_frame(s[8])
        for grp in ((D1, D2),) if ORDERED else ((D1, D2), (K1, K2, K3)):
            held = sorted((d for d in range(6) if pos[d] in grp))
            if [pos[d] for d in held] != list(grp[:len(held)]) or len(held) < len(grp):
                free = sorted(grp)
                for k, d in enumerate(held):
                    q[d] = free[k]
                if of in grp:           # (reading 18, OWN_ANY: the own door hung there AFTER is one more of the contents)
                    of = free[len(held)]
        pos = tuple(q)
        if of != own_frame(s[8]):
            s = s[:8] + ((s[8] & ~OWN_FMASK) | (of << OWN_SHIFT),)
    lp = sorted(pos[3:6])
    if ORDERED:
        s = s[:3] + (pos,) + s[4:]
    elif lp != list(pos[3:6]) or s[2] in LEAVES or pos != s[3]:
        hand = LEAVES[lp.index(HANDP)] if s[2] in LEAVES else s[2]
        s = (s[0], s[1], hand, pos[:3] + tuple(lp)) + s[4:]
    if COLLAPSE:
        if s[1] == EVE:
            p = eve_part(s)[0]
            if p != s[0]:
                return (p,) + s[1:]
        else:
            p, fs, _ = after_node(s[3], s[6], s[7], s[5], s[0], s[8] & 7, after_extra(s))
            if p != s[0] or fs != s[8] & 7:
                return (p,) + s[1:8] + ((s[8] & ~7) | fs,)
    return s


def canon_sym(s):
    """canon() without COLLAPSE: the concrete state (for writing a way out)"""
    global COLLAPSE
    c = COLLAPSE
    COLLAPSE = False
    try:
        return canon(s)
    finally:
        COLLAPSE = c


def moves1(s):
    pl, t, hand, pos, ty, fd, fl, tn, flags = s
    out = []
    if t == EVE:
        for f in tuple(range(2, 10)) + ((SBF,) if SECRET_ROOM == "both" else ()) + ((SF,) if STUDY_FRAME else ()):
            if frame_place(f) != pl or f in NO_FRAMES or f == own_frame(flags):
                continue
            d = next((x for x in range(6) if pos[x] == f), None)
            if ROW_KEEPS and f in ROW and d is not None:
                continue                # (reading 21, rule K: Doom holds the row's leaves from the other side)
            if hand == NONE and d is not None:
                q = list(pos); q[d] = HANDP
                out.append((1, f"take {DOORS[d]} from {say(f)}", (pl, t, d, tuple(q), ty, fd, fl, tn, flags)))
            elif hand < 6:
                if ROW_LEAVES_ONLY and f in ROW and hand not in LEAVES:
                    continue
                if f == SF and hand not in LEAVES:
                    continue            # (reading 21: S takes the gate's leaves alone)
                if ROW_BOUND and (f in ROW) != (hand in LEAVES):
                    continue            # (reading 20: leaves and row belong together)
                q = list(pos); q[hand] = f
                nh = NONE
                if d is not None:
                    q[d] = HANDP; nh = d
                q = tuple(q)
                words = f"hang {DOORS[hand]} in {say(f)}" + (f", taking {DOORS[d]}" if d is not None else "")
                if hand == F:
                    sides = (ST, HL) if FLIP_MODE == "choose" else (flip_next(fl),)
                    for sd in sides:
                        out.append((1, words + f" (the Flip onto {PLACES[sd]})", (pl, t, nh, q, ty, fd, sd, tn, flags)))
                else:
                    out.append((1, words, (pl, t, nh, q, ty, fd, fl, tn, flags)))
        if LEAF_STAND and hand in LEAVES and pl in [LEAN[x] for x in LEAVES] \
                and not any(pos[x] == LEAF_LEAN + pl for x in LEAVES):
            q = list(pos); q[hand] = LEAF_LEAN + pl
            out.append((1, f"lean the leaf on its stand in {PLACES[pl]}", (pl, t, NONE, tuple(q), ty, fd, fl, tn, flags)))
        if hand == NONE:
            for d, p in LEAN.items():
                if d in LEAVES:
                    if d != L:
                        continue
                    d = next((x for x in LEAVES if pos[x] == LEAF_LEAN + pl), None)
                    if d is None:
                        continue
                    q = list(pos); q[d] = HANDP
                    out.append((1, f"pick up a leaf in {PLACES[pl]}", (pl, t, d, tuple(q), ty, fd, fl, tn, flags)))
                    continue
                if pos[d] == LEANP and p == pl:
                    q = list(pos); q[d] = HANDP
                    out.append((1, f"pick up {DOORS[d]} in {PLACES[pl]}", (pl, t, d, tuple(q), ty, fd, fl, tn, flags)))
    # the ten-year door
    tfp = {TY_TF: W, TY_G: FD_PLACE}.get(ty)
    if hand == NONE and ((ty == TY_LEAN and (pl, t) == (W, AFT)) or tfp == pl):
        out.append((1, "take the ten-year door", (pl, t, TYH, pos, TY_HAND, fd, fl, tn, flags)))
    own_tf = OWN_X and p64(flags) in (P_TF_A, P_TF_E)      # (reading 19: the 64 own door, or its old self, in TF)
    own_g = OWN_X and p64(flags) in (P_G_A, P_G_E)         # ... in G
    if hand == TYH:
        if pl == W and not own_tf:
            out.append((1, "hang the ten-year door in TF", (pl, t, NONE, pos, TY_TF, fd, fl, tn, flags)))
        if pl == FD_PLACE and fd not in (FD_FOUND, FD_HUNG) and not own_g and not TY_TF_ONLY:
            out.append((1, "hang the ten-year door in G", (pl, t, NONE, pos, TY_G, fd, fl, tn, flags)))
    # the found door
    if hand == NONE and pl == FD_PLACE and ((fd == FD_FOUND and t == AFT) or (fd == FD_HUNG and t == EVE)):
        out.append((1, "take the found door", (pl, t, FDH, pos, ty, FD_HAND, fl, tn, flags)))
    if FD_BACK and hand == FDH and pl == FD_PLACE and t == AFT and ty != TY_G and not own_g:
        out.append((1, "hang the found door back in G", (pl, t, NONE, pos, ty, FD_FOUND, fl, tn, flags)))
    if hand == FDH and pl == FD_PLACE and t == EVE and ty != TY_G and not own_g:
        out.append((1, "hang the found door in G", (pl, t, NONE, pos, ty, FD_HUNG, fl, tn, flags)))
    if pl == FD_PLACE and not TY_TF_ONLY:
        if hand == TYH and fd == FD_FOUND and t == AFT:
            out.append((1, "swap the ten-year door for the found door", (pl, t, FDH, pos, TY_G, FD_HAND, fl, tn, flags)))
        if hand == FDH and ty == TY_G and t == AFT:
            out.append((1, "swap the found door back for the ten-year door", (pl, t, TYH, pos, TY_HAND, FD_FOUND, fl, tn, flags)))
        if hand == FDH and ty == TY_G and t == EVE:
            out.append((1, "swap the found door for the ten-year door", (pl, t, TYH, pos, TY_HAND, FD_HUNG, fl, tn, flags)))
        if hand == TYH and fd == FD_HUNG and t == EVE and not NO_SWAP4:
            out.append((1, "swap the ten-year door for the found door", (pl, t, FDH, pos, TY_G, FD_HAND, fl, tn, flags)))
    # reading 18: AFTER in SR, a door into SB (the own door, the ten-year door with TY_IN_SB); the own door taken, hung back
    if OWN_X:
        out += own_moves(s)
    if SECRET_ROOM and t == AFT and not OWN_X:
        own_home = SR if OWN_FRAME else OWN_AT
        if own_home is not None and pl == own_home and hand == NONE and not flags & (OWN_HAND | OWN_SB | OWN_TAKEN0):
            out.append((1, "take the own door" + (" from its frame" if OWN_FRAME else ""),
                        (pl, t, OWNH, pos, ty, fd, fl, tn, flags | OWN_HAND | OWN_TAKEN0)))
        if OWN_FRAME and pl == SR and hand == OWNH:
            out.append((1, "hang the own door back in its frame", (pl, t, NONE, pos, ty, fd, fl, tn, flags & ~(OWN_HAND | OWN_TAKEN0))))
        if pl == SR and hand == OWNH:
            out.append((1, "hang the own door in SB", (pl, t, NONE, pos, ty, fd, fl, tn, (flags & ~OWN_HAND) | OWN_SB)))
        if OWN_ANY and pl == SR and hand == NONE and flags & OWN_SB:
            out.append((1, "take the own door from SB", (pl, t, OWNH, pos, ty, fd, fl, tn, (flags & ~OWN_SB) | OWN_HAND)))
        if OWN_ANY and hand == OWNH:
            for f in range(2, 10):
                if frame_place(f) == pl and f not in NO_FRAMES and f not in pos:
                    out.append((1, f"hang the own door in {say(f)}", (pl, t, NONE, pos, ty, fd, fl, tn,
                                                                     (flags & ~OWN_HAND) | (f << OWN_SHIFT))))
        of = own_frame(flags)
        if OWN_ANY and of and hand == NONE and pl == frame_place(of):
            out.append((1, f"take the own door from {say(of)}", (pl, t, OWNH, pos, ty, fd, fl, tn,
                                                                (flags & ~OWN_FMASK) | OWN_HAND)))
        if TY_IN_SB and pl == SR and hand == TYH:
            out.append((1, "hang the ten-year door in SB", (pl, t, NONE, pos, TY_SB, fd, fl, tn, flags)))
    # the lever
    if t == EVE and pl == FR and not flags & LEVER:
        out.append((1, "pull the lever", (pl, t, hand, pos, ty, fd, fl, tn, flags | LEVER)))
    # the tenant
    if not NO_KILL:
        if tn == TN_GH and pl == GH and TENANT == "gh":
            out.append((2, "kill the tenant in the gatehouse", (pl, t, hand, pos, ty, fd, fl, TN_DEAD, flags)))
        if tn == TN_H and pl in (H, PK) and t == EVE:
            out.append((2, f"kill the tenant in {PLACES[H]}", (pl, t, hand, pos, ty, fd, fl, TN_DEAD, flags)))
    return [(k, w, arrive(n)) for k, w, n in out]


def held_name(x):
    return {OWNH: "the own door", TYH: "the ten-year door", FDH: "the found door"}.get(x, DOORS[x] if x < 6 else "?")


def _on_stand(s, x):
    """reading 19: the door x in the hand (a hand code) leant on the stand"""
    pl, t, hand, pos, ty, fd, fl, tn, flags = s
    if x == OWNH:
        flags &= ~(OWN_HAND | OWN_TAKEN0)
    elif x == TYH:
        ty = TY_STAND
    elif x == FDH:
        fd = FD_STAND
    else:
        q = list(pos); q[x] = STANDP; pos = tuple(q)
    return (pl, t, NONE, pos, ty, fd, fl, tn, flags)


def _off_stand(s, c):
    """reading 19: what is on the stand (stand_holds' word) into the empty hand"""
    pl, t, hand, pos, ty, fd, fl, tn, flags = s
    if c == "own":
        flags |= OWN_HAND | OWN_TAKEN0; h = OWNH
    elif c == "ty":
        ty = TY_HAND; h = TYH
    elif c == "fd":
        fd = FD_HAND; h = FDH
    else:
        q = list(pos); q[c] = HANDP; pos = tuple(q); h = c
    return (pl, t, h, pos, ty, fd, fl, tn, flags)


def own_moves(s):
    """reading 19: the own door's moves (and the stand's), as the scripts have them under the switches"""
    pl, t, hand, pos, ty, fd, fl, tn, flags = s
    out = []
    # where it starts: leaning (taken once, never put down) or on its stand
    if own_here(pl, t):
        if not OWN_STAND:
            if hand == NONE and own_at_start(flags):
                out.append((1, f"take the own door in {PLACES[pl]}", (pl, t, OWNH, pos, ty, fd, fl, tn,
                                                                      flags | OWN_HAND | OWN_TAKEN0)))
        else:
            c = stand_holds(s)
            # a wide door is moved on the eve only (in The Chasm by a player come from the eve: reading 5)
            wide_ok = t == EVE
            cn = {"own": OWNH, "ty": TYH, "fd": FDH}.get(c, c)
            if OWN_STAND_ONLY and (hand not in (NONE, OWNH) or c not in (None, "own")):
                pass                                    # (OWN_STAND_ONLY: a stand for the own door alone)
            elif hand == NONE and c is not None and (cn >= 6 or wide_ok):
                out.append((1, f"take {held_name(cn)} off the stand", _off_stand(s, c)))
            elif hand != NONE and c is None and (hand >= 6 or wide_ok):
                out.append((1, f"lean {held_name(hand)} on the stand", _on_stand(s, hand)))
            elif hand != NONE and c is not None and ((hand >= 6 and cn >= 6) or wide_ok):
                out.append((1, f"swap {held_name(hand)} for {held_name(cn)} on the stand",
                            _off_stand(_on_stand(s, hand), c)))
    # SB, AFTER in SR: it takes the own door alone (only=True); taken down again at will (ajar.zs UseFrame)
    if pl == SR and t == AFT:
        if hand == OWNH:
            out.append((1, "hang the own door in SB", (pl, t, NONE, pos, ty, fd, fl, tn, (flags & ~OWN_HAND) | OWN_SB)))
        if hand == NONE and flags & OWN_SB:
            out.append((1, "take the own door from SB", (pl, t, OWNH, pos, ty, fd, fl, tn, (flags & ~OWN_SB) | OWN_HAND)))
    # the 128 own door in the house's empty 128 frames AFTER (reading 18's OWN_ANY)
    if OWN_ANY and not OWN_NARROW and t == AFT:
        if hand == OWNH:
            for f in range(2, 10):
                if frame_place(f) == pl and f not in NO_FRAMES and f not in pos:
                    out.append((1, f"hang the own door in {say(f)}", (pl, t, NONE, pos, ty, fd, fl, tn,
                                                                     (flags & ~OWN_HAND) | (f << OWN_SHIFT))))
        of = own_frame(flags)
        if of and hand == NONE and pl == frame_place(of):
            out.append((1, f"take the own door from {say(of)}", (pl, t, OWNH, pos, ty, fd, fl, tn,
                                                                (flags & ~OWN_FMASK) | OWN_HAND)))
    # the 64 own door in TF and G at both times (OWN_64 "game")
    if OWN_NARROW and OWN_64 == "game" and pl in (W, FD_PLACE):
        tf = pl == W
        nm = "TF" if tf else "G"
        code = (P_TF_A if t == AFT else P_TF_E) if tf else (P_G_A if t == AFT else P_G_E)
        pp = p64(flags)
        # what hangs in this frame at this time: live (taken, swapped) or an old self (rusted: nothing is done there)
        if tf:
            occ = "ty" if ty == TY_TF else "own" if pp == code else "old" if (t == AFT and pp == P_TF_E) else None
        elif t == AFT:
            occ = ("fd" if fd == FD_FOUND else "old" if fd == FD_HUNG else "ty" if ty == TY_G else
                   "own" if pp == P_G_A else "old" if pp == P_G_E else None)
        else:
            occ = "fd" if fd == FD_HUNG else "ty" if ty == TY_G else "own" if pp == P_G_E else None
        eve_ok = t == AFT or OWN_EVE_HANG
        f_out = (flags & ~(OWN_HAND | P64_MASK)) | (code << P64_SHIFT)
        if hand == OWNH and eve_ok:
            if occ is None and not (t == EVE and not tf and fd == FD_FOUND):     # (then.zs OldRefuses: G AFTER holds it)
                out.append((1, f"hang the own door in {nm}", (pl, t, NONE, pos, ty, fd, fl, tn, f_out)))
            elif occ == "ty":
                out.append((1, f"hang the own door in {nm}, taking the ten-year door",
                            (pl, t, TYH, pos, TY_HAND, fd, fl, tn, f_out)))
            elif occ == "fd":
                out.append((1, f"hang the own door in {nm}, taking the found door",
                            (pl, t, FDH, pos, ty, FD_HAND, fl, tn, f_out)))
        if occ == "own":
            f_in = (flags & ~P64_MASK) | OWN_HAND | OWN_TAKEN0
            if hand == NONE:
                out.append((1, f"take the own door from {nm}", (pl, t, OWNH, pos, ty, fd, fl, tn, f_in)))
            elif hand == TYH:
                out.append((1, f"hang the ten-year door in {nm}, taking the own door",
                            (pl, t, OWNH, pos, TY_TF if tf else TY_G, fd, fl, tn, f_in)))
            elif hand == FDH and not tf and (t == EVE or FD_BACK):
                out.append((1, f"hang the found door in G, taking the own door",
                            (pl, t, OWNH, pos, ty, FD_HUNG if t == EVE else FD_FOUND, fl, tn, f_in)))
    return out


LEAF_LEAN = 10                   # a leaf leaning at place p: position 10 + p


def start_state():
    pos = tuple(HUNG0.get(d, LEAF_LEAN + LEAN[d] if d in LEAVES else LEANP) for d in range(6))
    fl = (FL0 or FLIP_FIRST) if F in HUNG0 else FL_NEVER
    return (W, AFT, NONE, pos, TY_LEAN, FD_FOUND, fl, TN_GH, 0)


VARIANTS = {
    # the revised outline (2026-12-06, after the survey): the tenant T, one leaf on The Chasm's platform
    "A": dict(TENANT="T", CHASM_D=False, LEAN={F: XA, X: CP, L: CV, M: ST, R: CP}, HUNG0={NIGHT: D2}, NO_FRAMES=(), FLIP_FIRST=ST),
    # as A, doorway 2 walled; VIOLET in D1
    "B": dict(TENANT="T", CHASM_D=False, LEAN={F: XA, X: CP, L: CV, M: ST, R: CP}, HUNG0={NIGHT: D1}, NO_FRAMES=(D2,), FLIP_FIRST=ST),
    # as B, the Flip's first hang onto the hall
    "C": dict(TENANT="T", CHASM_D=False, LEAN={F: XA, X: CP, L: CV, M: ST, R: CP}, HUNG0={NIGHT: D1}, NO_FRAMES=(D2,), FLIP_FIRST=HL),
    # The Chasm between the hours, on A's and on B's doorways (FAR to the eve only, reading 15)
    "D": dict(TENANT="T", LEAN={F: XA, X: CP, L: CV, M: ST, R: CP}, HUNG0={NIGHT: D2}, NO_FRAMES=(), FLIP_FIRST=ST,
              CHASM_D=True, FAR_EVE_ONLY=True),
    "DB": dict(TENANT="T", LEAN={F: XA, X: CP, L: CV, M: ST, R: CP}, HUNG0={NIGHT: D1}, NO_FRAMES=(D2,), FLIP_FIRST=ST,
               CHASM_D=True, FAR_EVE_ONLY=True),
    # B's nearest starts: VIOLET leaning in the exit's rooms and the Flip hung in D1 (onto the store / the hall)
    "B1": dict(TENANT="T", LEAN={F: XA, X: CP, L: CV, M: ST, R: CP, NIGHT: XA}, HUNG0={F: D1}, FL0=ST,
               NO_FRAMES=(D2,), FLIP_FIRST=ST),
    "B1h": dict(TENANT="T", LEAN={F: XA, X: CP, L: CV, M: ST, R: CP, NIGHT: XA}, HUNG0={F: D1}, FL0=HL,
                NO_FRAMES=(D2,), FLIP_FIRST=ST),
    # VIOLET in D1, the Flip leaning in W by the ten-year frame
    # the level as built in stage (b) (reading 16): B without the tenant, the found door in the cave as stage (a)
    "SB": dict(TENANT="none", NO_KILL=True, FD_PLACE=CV, CHASM_D=False, LEAN={F: XA, X: CP, L: CV, M: ST, R: CP},
               HUNG0={NIGHT: D1}, NO_FRAMES=(D2,), FLIP_FIRST=ST),
    "B2": dict(TENANT="T", LEAN={F: W, X: CP, L: CV, M: ST, R: CP}, HUNG0={NIGHT: D1}, NO_FRAMES=(D2,), FLIP_FIRST=ST),
    # the level as built with the study (reading 17, 2026-12-07): B, the left leaf leaning in the study (the console room
    # behind id's door 69, in W) in place of the cave
    "BS": dict(TENANT="T", CHASM_D=False, LEAN={F: XA, X: CP, L: W, M: ST, R: CP}, HUNG0={NIGHT: D1}, NO_FRAMES=(D2,),
               FLIP_FIRST=ST),
}
# reading 18 with its own door as the game's rules had it (2026-12-16; not built): BS with the secret night room behind
# the gate AFTER, its own door (BLUE, 128) leaning in it, carried out and hung in any empty 128 frame of the house AFTER.
# With kills it loses 12401 states (the own door in a frame of the row AFTER, the tenant killed: with every door of the
# eve hung and none ever put down, no frame is left free at both times); without kills ok
VARIANTS["BSRA"] = dict(VARIANTS["BS"], SECRET_ROOM="after", OWN_AT=SR, OWN_ANY=True)
# reading 18 as built (2026-12-16, PLAN.md "MAP27: the secret night room, as built"): the same, but the gate lets no wide
# door through (hinge.zs Narrow at GATE_LINE): the own door stays in SR, taken there and hung in SB
VARIANTS["BSR"] = dict(VARIANTS["BS"], SECRET_ROOM="after", OWN_AT=SR, GATE_NARROW=True)
# reading 20 (2026-12-21, PLAN.md "MAP27: the gate as a loop of his own hand", Vadim's pick A): BSR with the gate found
# hanging whole AFTER from the first tic (FOUND_GATE), leaves and row together (ROW_BOUND), the Flip hung in BRASS on the
# eve from the start onto the hall (its next hang onto the store), PK walled at both times until the tenant comes and
# burst for good from then (BURST_KEEP), the blue card AFTER in PK
VARIANTS["LOOP"] = dict(VARIANTS["BSR"], LEAN={X: CP, L: W, M: ST, R: CP}, HUNG0={NIGHT: D1, F: BRASS}, FL0=HL,
                        FOUND_GATE=True, ROW_BOUND=True, BURST_KEEP=True, BLUE_AT=PK)
# 2026-12-21: LOOP loses 80 states (with kills and without): a leaf picked up on the eve while the hall is out of reach (the
# Flip taken from BRASS and hung in D3 onto the store, no leaf in the row, YELLOW not in FAR) fills the hands for good, as
# it hangs only in the row. LOOPR, half of rule 2 (the row takes only leaves, a leaf hangs in any 128 frame, its far side
# the gatehouse as today), loses nothing
VARIANTS["LOOPR"] = dict(VARIANTS["LOOP"], ROW_BOUND=False, ROW_LEAVES_ONLY=True)
# the level of the rough version (the coordinator's decision, 2026-12-21): LOOPR, and a leaf hung outside the row on the eve
# leaves no old self AFTER (its frame stands empty AFTER)
VARIANTS["LOOPE"] = dict(VARIANTS["LOOPR"], LEAF_NO_OLD=True)
# ... it loses 78 states (39 without kills); for the decision: LOOP (leaves only in the row) and the leaves' stands
VARIANTS["LOOPS"] = dict(VARIANTS["LOOP"], LEAF_STAND=True)
# the rough version as built (the coordinator's decision, 2026-12-21): LOOPE, the ten-year door in TF only
VARIANTS["LOOPT"] = dict(VARIANTS["LOOPE"], TY_TF_ONLY=True)
# reading 21 (2026-12-21, "Doom's part follows the gate", Vadim's choice): LOOPT without the found gate and without
# LEAF_NO_OLD (the ordinary rule: a leaf on the eve, its old self AFTER), the blue card in HL, L hung in the study's frame
# S at the start; the cards AFTER only while at least one leaf (SPREAD1) or all three (SPREAD3) hang in the row
VARIANTS["SPREAD1"] = dict(VARIANTS["LOOPT"], FOUND_GATE=False, LEAF_NO_OLD=False, BLUE_AT=HL, STUDY_FRAME=True,
                           HUNG0={NIGHT: D1, F: BRASS, L: SF}, SPREAD=1)
VARIANTS["SPREAD3"] = dict(VARIANTS["SPREAD1"], SPREAD=3)
# ... closing "take the card, then unmake Doom's hold" (Vadim, 2026-12-21): X the exits only while the condition holds,
# K a leaf in the row stays there
# reading 22 (2026-12-21, Vadim's form): Doom out for good from the first leaf in the row (OUT1) or the first whole
# gate (OUT3): the cards AFTER iff out, the study AFTER sealed until then; OUT1P: the burst hole HL - W at both times
VARIANTS["OUT1"] = dict(VARIANTS["SPREAD1"], SPREAD=0, DOOM_OUT=1)
VARIANTS["OUT1P"] = dict(VARIANTS["OUT1"], OUT_HOLE=True)
VARIANTS["OUT3"] = dict(VARIANTS["OUT1"], DOOM_OUT=3)
# reading 23 (2026-12-21, Vadim: he starts AFTER inside Doom's area, the study's frame S there): Doom out for good the first
# time a leaf hangs on the eve in any frame but S; S's old self AFTER a way W - GH from the start (not sealed); no hole.
# OUT1U: the same with the flag set by the row alone
VARIANTS["OUTANY"] = dict(VARIANTS["OUT1"], OUT_ANY=True, OUT_SEAL=False)
VARIANTS["OUT1U"] = dict(VARIANTS["OUT1"], OUT_SEAL=False)
# reading 24 (2026-12-22): the level with BLUE on its rack on The Chasm's far platform AFTER; OUTBLUEO the same, the gate in order
VARIANTS["OUTBLUE"] = dict(VARIANTS["OUTANY"], OWN_X=True, OWN_AT=CP, OWN_T=AFT, OWN_T_STRICT=True, OWN_NARROW=True, OWN_64="sb",
                           OWN_STAND=True, OWN_STAND_ONLY=True, G_NARROW=True, FD_FOUND_WAY=True, FD_BACK=True)
VARIANTS["OUTBLUEO"] = dict(VARIANTS["OUTBLUE"], ORDERED=True)
VARIANTS["OUTBLUE2"] = dict(VARIANTS["OUTBLUE"], OWN_T_STRICT=False)     # (reading 5: the rack at both times)
for _n in ("SPREAD1", "SPREAD3"):
    VARIANTS[_n + "X"] = dict(VARIANTS[_n], EXIT_NEEDS_DOOM=True)
    VARIANTS[_n + "K"] = dict(VARIANTS[_n], ROW_KEEPS=True)


def start():
    return canon(arrive(start_state()))


def where(s):
    return part(s) if COLLAPSE else (s[0],)


def out_built(s):
    if EXIT_NEEDS_DOOM and not cards_lie(s[3]):
        return False
    return s[1] == AFT and s[3][NIGHT] == BRASS and NR in where(s)


def secret(s):
    if EXIT_NEEDS_DOOM and not cards_lie(s[3]):
        return False
    if SECRET_ROOM:
        return s[1] == AFT and SR in where(s) and (SBF in s[3] or s[4] == TY_SB or bool(s[8] & OWN_SB))
    return s[1] == AFT and s[8] & LEVER and s[5] == FD_HUNG and FR in where(s)


# ---------------------------------------------------------------- the whole graph (compact: CSR arrays)
def build(s0, limit=None):
    """states (list), idx (dict), and the edges: off/dst/kind (kind 0 a walk, 1 a move, 2 a kill, 3 a ledge walk)."""
    idx = {s0: 0}; states = [s0]
    off = array("I", [0]); dst = array("I"); kind = array("B")
    i = 0
    while i < len(states):
        x = states[i]
        for lab, led, n in walks(x):
            j = idx.get(n)
            if j is None:
                j = idx[n] = len(states); states.append(n)
            dst.append(j); kind.append(3 if led else 4 if lab.startswith("through the ten-year") else 0)
        for k, w, n in moves(x):
            j = idx.get(n)
            if j is None:
                j = idx[n] = len(states); states.append(n)
            dst.append(j); kind.append(k)
        off.append(len(dst)); i += 1
        if limit and len(states) > limit:
            raise SystemExit(f"more than {limit} states")
    return states, idx, off, dst, kind


def preds(n, off, dst):
    cnt = array("I", [0]) * (n + 1)
    for j in dst:
        cnt[j + 1] += 1
    for k in range(n):
        cnt[k + 1] += cnt[k]
    poff = array("I", cnt)
    src = array("I", [0]) * len(dst)
    fill = array("I", cnt)
    for i in range(n):
        for e in range(off[i], off[i + 1]):
            j = dst[e]
            src[fill[j]] = i; fill[j] += 1
    return poff, src


def back_reach(goals, poff, src, n):
    ok = bytearray(n)
    st = list(goals)
    for g in goals:
        ok[g] = 1
    while st:
        x = st.pop()
        for e in range(poff[x], poff[x + 1]):
            y = src[e]
            if not ok[y]:
                ok[y] = 1; st.append(y)
    return ok


def dijkstra(off, dst, kind, n, src=0):
    """cost = (door moves, kills, walks); parents kept."""
    INF = (1 << 30, 0, 0)
    dist = [INF] * n; par = array("i", [-1]) * n
    dist[src] = (0, 0, 0); h = [(0, 0, 0, src)]
    while h:
        m, k, w, x = heapq.heappop(h)
        if (m, k, w) != dist[x]:
            continue
        for e in range(off[x], off[x + 1]):
            j = dst[e]; kd = kind[e]
            c = (m + (kd == 1) + (JW if JFIRST and kd == 4 else 0), k + (kd == 2), w + (kd in (0, 3, 4)))
            if c < dist[j]:
                dist[j] = c; par[j] = x; heapq.heappush(h, (c[0], c[1], c[2], j))
    return dist, par


def chain_of(par, j):
    c = []
    while j != -1:
        c.append(j); j = par[j]
    return c[::-1]


def start_raw():
    return canon_sym(arrive(start_state()))


def replay(states, par, j):
    """the way to state j step by step, the walks found again: [(kind, words, ledge?, concrete from, concrete to)],
    kind 0 a walk, 1 a move, 2 a kill"""
    chain = [states[i] for i in chain_of(par, j)]
    c = start_raw()
    assert canon(c) == chain[0]
    steps = []
    for m0, m in zip(chain, chain[1:]):
        # a change of time is found by The Chasm's mouths before the ten-year door where both do it (variant D)
        for avoid_ty in (True, False):
            seen = {c: None}; dq = deque([c]); found = None
            while dq and found is None:
                x = dq.popleft()
                for k, w, n in moves1(x):
                    n = canon_sym(n)
                    if canon(n) == m:
                        found = (x, (k, w, False, x, n)); break
                if found:
                    break
                for lab, led, n in walks1(x):
                    n = canon_sym(n)
                    cn = canon(n)
                    if cn == m and not (avoid_ty and lab.startswith("through the ten-year")):
                        found = (x, (0, lab, led, x, n)); break
                    if cn == m0 and n not in seen:
                        seen[n] = (x, (0, lab, led, x, n)); dq.append(n)
            if found:
                break
        assert found, "replay: no step"
        x, last = found
        seg = [last]
        while seen[x] is not None:
            px, st = seen[x]
            seg.append(st); x = px
        steps += seg[::-1]
        c = last[4]
    # on to the goal's own place inside the last part
    target = NR if out_built(chain[-1]) else (SR if SECRET_ROOM else FR) if secret(chain[-1]) else None
    if target is not None and c[0] != target:
        seen = {c: None}; dq = deque([c]); x = None
        while dq:
            x = dq.popleft()
            if x[0] == target:
                break
            for lab, led, n in walks1(x):
                n = canon_sym(n)
                if canon(n) == chain[-1] and n not in seen:
                    seen[n] = (x, (0, lab, led, x, n)); dq.append(n)
        seg = []
        while seen[x] is not None:
            px, st = seen[x]
            seg.append(st); x = px
        steps += seg[::-1]
    return steps


def path_lines(states, par, j):
    out = []; walk = None
    for k, w, led, sa, sb in replay(states, par, j):
        pl, t = sa[0], sa[1]
        if k == 0 and not w.startswith("through the ten-year"):
            if walk and walk[0] == t and walk[1][-1] == PLACES[pl]:
                walk[1].append(PLACES[sb[0]])
            else:
                if walk:
                    out.append(fmt_walk(walk))
                walk = [t, [PLACES[pl], PLACES[sb[0]]], 0, []]
            walk[2] += led
            if w:
                walk[3].append(w)
            if sb[1] != t:
                walk[0] = sb[1]
            continue
        if walk:
            out.append(fmt_walk(walk)); walk = None
        if k == 0:
            out.append(f"{TNAME[t]:5} {PLACES[pl]:3} {w}")
        else:
            hand = sb[2]
            hs = {TYH: "the ten-year door", FDH: "the found door", OWNH: "the own door", NONE: ""}.get(hand, DOORS[hand] if hand < 6 else "")
            out.append(f"{TNAME[t]:5} {PLACES[pl]:3} {'KILL' if k == 2 else 'MOVE'}: {w}" + (f"   [hand: {hs}]" if hs else "")
                       + ("   [the gate is whole: the tenant comes into " + PLACES[H] + "]" if sa[7] != TN_H and sb[7] == TN_H else ""))
    if walk:
        out.append(fmt_walk(walk))
    return out


def fmt_walk(walk):
    t, pls, led, ws = walk
    return (f"{TNAME[t]:5} {pls[0]:3} walk {' -> '.join(pls)}" + (f"  [via {'; '.join(ws)}]" if ws else "")
            + (f"  ** ledges x{led}" if led else ""))


def show_state(s):
    pl, t, hand, pos, ty, fd, fl, tn, flags = s
    where = " ".join(f"{DOORS[d]}@{'SB' if pos[d] == SBF else 'S' if pos[d] == SF else 'stand' if pos[d] == STANDP else ('lean' + ('@' + PLACES[pos[d] - LEAF_LEAN] if pos[d] >= LEAF_LEAN else '')) if pos[d] in (0,) or pos[d] >= LEAF_LEAN else 'hand' if pos[d] == 1 else FRAMES[pos[d] - 2]}" for d in range(6))
    hs = {TYH: "TY", FDH: "FD", OWNH: "OWN", NONE: "-"}.get(hand, DOORS[hand] if hand < 6 else "?")
    fls = ",".join(n for b, n in ((DOUT, "doomOut"), (YB, "Y"), (BB, "B"), (D148, "d148"), (LEVER, "lever"), (OWN_HAND, "ownInHand"),
                                  (OWN_SB, "ownInSB"), (OWN_TAKEN0, "ownTaken")) if flags & b)
    if own_frame(flags):
        fls += f",ownIn{FRAMES[own_frame(flags) - 2]}"
    if p64(flags):
        fls += ",ownIn" + ["", "TF(AFTER)", "TF(eve; its old self AFTER)", "G(AFTER)", "G(eve; its old self AFTER)"][p64(flags)]
    if OWN_X and OWN_STAND and own_at_start(flags):
        fls += ",ownOnTheStand"
    elif OWN_X and own_at_start(flags):
        fls += ",ownWhereItBegan"
    return (f"{TNAME[t]} {PLACES[pl]} hand={hs} [{where}] ty={['lean', 'hand', 'TF', 'G', 'SB', 'stand'][ty]} "
            f"fd={['found', 'hand', 'hung', 'stand'][fd]} flip={['never', '', ''][fl] if fl == 0 else PLACES[fl]} "
            f"tenant={(['GH', 'H', 'dead'] if TENANT == 'gh' else ['none', '', ''] if TENANT == 'none' else ['waiting', 'H', 'killed'])[tn]} flags={{{fls}}}")


def layout(s):
    pos = s[3]
    return tuple(next((DOORS[d] for d in range(6) if pos[d] == f), "-") for f in tuple(range(2, 10)) + ((SF,) if STUDY_FRAME else ()))


def lay_s(lay, fl=None):
    return " ".join(f"{(FRAMES + ['S'])[k]}:{d}" + (f"({PLACES[fl]})" if d == "F" and fl else "") for k, d in enumerate(lay))


# ---------------------------------------------------------------- what a way does
def way_facts(states, par, j):
    """door moves, kills, journeys through the ten-year door, ledge crossings (eve, AFTER), the Flip's hangs and the
    sides it opened onto, whether the player stood in The Chasm AFTER, the cards held at the end."""
    f = dict(moves=0, kills=0, journeys=0, chasm_journeys=0, ledges_eve=0, ledges_after=0, flip_hangs=0, flip_sides=[], chasm_after=False,
             gate_whole=False, tenant_in_h=False)
    last = start_raw()
    for k, w, led, sa, sb in replay(states, par, j):
        last = sb
        if k == 1:
            f["moves"] += 1
            if w.startswith("hang F"):
                f["flip_hangs"] += 1; f["flip_sides"].append(PLACES[sb[6]])
        elif k == 2:
            f["kills"] += 1
        if w.startswith("through the ten-year"):
            f["journeys"] += 1
        elif k == 0 and sa[1] != sb[1]:
            f["chasm_journeys"] += 1
        if led:
            f["ledges_after" if sa[1] == AFT else "ledges_eve"] += 1
        if sb[0] in CHASM and sb[1] == AFT:
            f["chasm_after"] = True
        if gate_whole(sb[3]):
            f["gate_whole"] = True
        if sb[7] == TN_H:
            f["tenant_in_h"] = True
    f["cards"] = "".join(n for b, n in ((YB, "Y"), (BB, "B")) if last[8] & b) or "none"
    return f


def facts_s(f):
    return (f"doorMoves={f['moves']} kills={f['kills']} journeys={f['journeys']}"
            f"{' journeysThroughTheChasm=' + str(f['chasm_journeys']) if CHASM_D else ''} ledgesEve={f['ledges_eve']} "
            f"ledgesAfter={f['ledges_after']} flipHangs={f['flip_hangs']} flipSides={'/'.join(f['flip_sides']) or '-'} "
            f"chasmAfter={'yes' if f['chasm_after'] else 'no'} gateWhole={'yes' if f['gate_whole'] else 'no'} "
            f"tenantInH={'yes' if f['tenant_in_h'] else 'no'} cardsAtTheEnd={f['cards']}")


def fewest(goal_fn, s0=None, cost="moves"):
    """the least door moves to a goal (Dijkstra without the whole graph: for the switches' runs)"""
    s0 = s0 or start()
    dist = {s0: (0, 0, 0)}; h = [(0, 0, 0, 0, s0)]; c = 1
    while h:
        m, k, w, _, x = heapq.heappop(h)
        if dist.get(x) != (m, k, w):
            continue
        if goal_fn(x):
            return (m, k, w), len(dist)
        for lab, led, n in walks(x):
            nc = (m, k, w + 1)
            if nc < dist.get(n, (1 << 30, 0, 0)):
                dist[n] = nc; c += 1; heapq.heappush(h, (nc[0], nc[1], nc[2], c, n))
        for kd, wd, n in moves(x):
            nc = (m + (kd == 1), k + (kd == 2), w)
            if nc < dist.get(n, (1 << 30, 0, 0)):
                dist[n] = nc; c += 1; heapq.heappush(h, (nc[0], nc[1], nc[2], c, n))
    return None, len(dist)


def min_journeys(goal_fn):
    """the least journeys through the ten-year door to a goal (then door moves)"""
    s0 = start()
    dist = {s0: (0, 0)}; h = [(0, 0, 0, s0)]; c = 1
    while h:
        j, m, _, x = heapq.heappop(h)
        if dist.get(x) != (j, m):
            continue
        if goal_fn(x):
            return (j, m)
        for lab, led, n in walks(x):
            nc = (j + lab.startswith("through the ten-year"), m)
            if nc < dist.get(n, (1 << 30, 0)):
                dist[n] = nc; c += 1; heapq.heappush(h, (nc[0], nc[1], c, n))
        for kd, wd, n in moves(x):
            nc = (j, m + (kd == 1))
            if nc < dist.get(n, (1 << 30, 0)):
                dist[n] = nc; c += 1; heapq.heappush(h, (nc[0], nc[1], c, n))
    return None


# ---------------------------------------------------------------- the run for one hall
def run(full=False, label=None):
    P_ = []
    pr = P_.append
    s0 = start()
    states, idx, off, dst, kind = build(s0)
    n = len(states)
    dist, par = dijkstra(off, dst, kind, n)
    ends = [i for i in range(n) if out_built(states[i])]
    secs = [i for i in range(n) if secret(states[i])]
    tag = label or (f"{VARIANT + ' ' if VARIANT else ''}H={PLACES[H]} "
                    f"{'FAR to the eve only' if FAR_EVE_ONLY else 'FAR by the time come from'}"
                    f"{' tenant ' + TENANT if TENANT != 'gh' else ''}{'' if NO_KILL else ' with kills'}"
                    f"{' cards ' + ('Y' if ALLOWED & YB else '') + ('B' if ALLOWED & BB else '') if ALLOWED != YB | BB else ''}")
    pr(f"== {tag} ==")
    pr(f"1. states={n}")
    be = min(ends, key=lambda i: dist[i]) if ends else None
    bs = min(secs, key=lambda i: dist[i]) if secs else None
    if ends:
        pr(f"2. wayOut=yes fewestDoorMoves={dist[be][0] % JW}  ({facts_s(way_facts(states, par, be))})")
        if full:
            pr("   one shortest way out:")
            for l in path_lines(states, par, be):
                pr("     " + l)
    else:
        pr("2. wayOut=NO")
    if secs:
        pr(f"3. secretWayOut=yes fewestMoves={dist[bs][0] % JW} (door moves {dist[bs][0] % JW - 1} + the lever)  "
           f"({facts_s(way_facts(states, par, bs))})")
        if full:
            pr("   one shortest secret way out:")
            for l in path_lines(states, par, bs):
                pr("     " + l)
    else:
        pr("3. secretWayOut=NO")
    if ends and secs:
        pr(f"   the secret way is {'LONGER' if dist[bs][0] % JW - 1 > dist[be][0] % JW else 'NOT longer'} than the plain one: "
           f"{dist[bs][0] % JW - 1}+lever against {dist[be][0] % JW} ({dist[bs][0] % JW - 1 - dist[be][0] % JW:+d} door moves)")
    poff, src = preds(n, off, dst)
    ok1 = back_reach(ends, poff, src, n)
    ok2 = back_reach(secs, poff, src, n)
    lost1 = [i for i in range(n) if not ok1[i]]
    lost2 = [i for i in range(n) if not ok2[i] and not out_built(states[i])]
    pr(f"4. lostFromTheWayOut={len(lost1)} lostFromTheSecret={len(lost2)} (a state in the way out is not counted for "
       f"the secret, as puzzle27.py)")
    for name, lost in (("way out", lost1), ("secret", lost2)):
        for i in sorted(lost, key=lambda i: dist[i])[:2 if full else 1]:
            pr(f"     lost from the {name}: {show_state(states[i])}  (door moves {dist[i][0] % JW}, kills {dist[i][1]})")
            if full:
                for l in path_lines(states, par, i):
                    pr("         " + l)
    # the lost ones: by cause
    if lost2:
        dead = sum(1 for i in lost2 if states[i][7] == TN_DEAD)
        pr(f"     of the {len(lost2)} lost from the secret: {dead} with the tenant dead, {len(lost2) - dead} with it alive")
    # shut in: from the state only one place at one time is reachable (by any means)
    sh = shut_in(states, off, dst, n)
    pr(f"5. shutIn={len(sh)} (states from which only one place at one time can ever be reached)")
    for i in sorted(sh, key=lambda i: dist[i])[:2]:
        pr(f"     {show_state(states[i])}")
    okev = back_reach([i for i in range(n) if states[i][1] == EVE], poff, src, n)
    nb = [i for i in range(n) if not okev[i] and not out_built(states[i]) and not secret(states[i])]
    pr(f"   noWayBackToTheEve={len(nb)} (states AFTER, neither way out made, from which the eve can never be reached "
       f"again)")
    for i in sorted(nb, key=lambda i: dist[i])[:2]:
        pr(f"     {show_state(states[i])}  (door moves {dist[i][0] % JW})")
    # with the tenant: the player in H on the eve with the tenant there and no way out of H without a kill
    wt = with_tenant(states, off, dst, kind, n)
    pr(f"   shutInWithTheTenant={len(wt)} (the player in {PLACES[H]} on the eve, the tenant there, and no place but "
       f"{PLACES[H]}/PK on the eve reachable without killing it)")
    for i in sorted(wt, key=lambda i: dist[i])[:2]:
        pr(f"     {show_state(states[i])}")
    lays = {}
    for i in ends:
        lays.setdefault(layout(states[i]), set()).add(states[i][6])
    pr(f"6. layoutsAtTheWayOut={len(lays)}")
    for k, name in ((3, "FAR"), (2, "D3")):
        cnt = {}
        for lay in lays:
            cnt[lay[k]] = cnt.get(lay[k], 0) + 1
        pr(f"     {name} holds: " + ", ".join(f"{d} {c}" for d, c in sorted(cnt.items())))
    whole = sum(1 for lay in lays if lay[5:] == ("leaf",) * 3)
    pr(f"     the gate whole in {whole}; the Flip unhung in {sum(1 for lay in lays if 'F' not in lay)}")
    if full:
        for lay in sorted(lays)[:40]:
            pr(f"     {lay_s(lay)}  flip side(s) {sorted(PLACES[x] for x in lays[lay] if x)}")
        if len(lays) > 40:
            pr(f"     ... and {len(lays) - 40} more")
    kills_need = [i for i in secs if dist[i][1] > 0]
    pr(f"7. the tenant: a kill on the shortest plain way {dist[be][1] if ends else '-'}, on the shortest secret way "
       f"{dist[bs][1] if secs else '-'}; states reached with the tenant dead "
       f"{sum(1 for s in states if s[7] == TN_DEAD)}; with it in {PLACES[H]} {sum(1 for s in states if s[7] == TN_H)}")
    ok = bool(ends and secs and not lost1 and not lost2 and not sh and not wt)
    pr(f"puzzle27v2: ok={'1' if ok else '0'} (a way out, a secret way, nothing lost, nobody shut in)")
    return P_, dict(states=states, n=n, dist=dist, par=par, ends=ends, secs=secs, lost1=lost1, lost2=lost2, be=be, bs=bs,
                    ok=ok)


def shut_in(states, off, dst, n):
    """states from which only one (place, time) is ever reachable: by the reach of each strongly connected group"""
    comp, order = scc(off, dst, n)
    ncomp = max(comp) + 1 if n else 0
    pt = [set() for _ in range(ncomp)]
    for i in range(n):
        for q in part(states[i]) if COLLAPSE else (states[i][0],):
            pt[comp[i]].add((q, states[i][1]))
    # in reverse topological order (Tarjan gives sinks first): union the successors' sets, capped at 2
    for c in order:
        if len(pt[c]) > 1:
            continue
    capped = [None] * ncomp
    members = [[] for _ in range(ncomp)]
    for i in range(n):
        members[comp[i]].append(i)
    for c in order:                              # sinks first
        s = set(pt[c])
        if len(s) < 2:
            for i in members[c]:
                for e in range(off[i], off[i + 1]):
                    d = comp[dst[e]]
                    if d != c:
                        s |= capped[d]
                        if len(s) > 1:
                            break
                if len(s) > 1:
                    break
        capped[c] = s if len(s) < 2 else {(-1, 0), (-2, 0)}
    return [i for i in range(n) if len(capped[comp[i]]) < 2]


def scc(off, dst, n):
    """Tarjan, iterative; comp ids in the order found (sinks first); `order` the comp ids in that order."""
    index = array("i", [-1]) * n; low = array("i", [0]) * n; onst = bytearray(n); comp = array("i", [-1]) * n
    st = []; c = 0; nc = 0; order = []
    for root in range(n):
        if index[root] != -1:
            continue
        work = [(root, off[root])]
        index[root] = low[root] = c; c += 1; st.append(root); onst[root] = 1
        while work:
            v, e = work[-1]
            if e < off[v + 1]:
                work[-1] = (v, e + 1)
                w = dst[e]
                if index[w] == -1:
                    index[w] = low[w] = c; c += 1; st.append(w); onst[w] = 1
                    work.append((w, off[w]))
                elif onst[w]:
                    if index[w] < low[v]:
                        low[v] = index[w]
            else:
                work.pop()
                if work:
                    u = work[-1][0]
                    if low[v] < low[u]:
                        low[u] = low[v]
                if low[v] == index[v]:
                    while True:
                        w = st.pop(); onst[w] = 0; comp[w] = nc
                        if w == v:
                            break
                    order.append(nc); nc += 1
    return comp, order


def with_tenant(states, off, dst, kind, n):
    """the player in H (or PK) on the eve with the tenant in H, from which no other place on the eve and no AFTER is
    reachable without a kill (searched per state, kills left out)"""
    out = []
    for i in range(n):
        s = states[i]
        inside = {H, PK, FR}
        if not (s[7] == TN_H and s[1] == EVE and set(part(s)) <= inside):
            continue
        seen = {i}; st = [i]; free = False
        while st and not free:
            x = st.pop()
            for e in range(off[x], off[x + 1]):
                if kind[e] == 2:
                    continue
                y = dst[e]
                sy = states[y]
                if sy[1] != EVE or not set(part(sy)) <= inside:
                    free = True; break
                if y not in seen:
                    seen.add(y); st.append(y)
        if not free:
            out.append(i)
    return out


# ---------------------------------------------------------------- the switches (each a search of its own)
def extras():
    """lines 8 to 12: what is needed, what the Flip costs, the journeys (each a search to the first goal)"""
    P_ = []
    pr = P_.append
    g = globals()

    def with_(fn, **kw):
        saved = {k: g[k] for k in kw}
        configure(**kw)
        EVE_PART.clear(); AFTER_NODE.clear()
        try:
            return fn()
        finally:
            configure(**saved)
            EVE_PART.clear(); AFTER_NODE.clear()

    def moves_to(goal, **kw):
        c, n = with_(lambda: fewest(goal), **kw)
        return f"{c[0]}" if c else "none"

    pr(f"8. the plain way out with cards allowed: both {moves_to(out_built)}, blue only "
       f"{moves_to(out_built, ALLOWED=BB)}, yellow only {moves_to(out_built, ALLOWED=YB)}, none "
       f"{moves_to(out_built, ALLOWED=0)} (fewest door moves; none = no way)")
    pr(f"   the secret way with cards allowed: both {moves_to(secret)}, blue only {moves_to(secret, ALLOWED=BB)}, "
       f"yellow only {moves_to(secret, ALLOWED=YB)}, none {moves_to(secret, ALLOWED=0)}")
    pr(f"9. never in The Chasm from AFTER: the plain way {moves_to(out_built, NO_CHASM_AFTER=True)}, the secret way "
       f"{moves_to(secret, NO_CHASM_AFTER=True)} (fewest door moves; none = The Chasm AFTER is needed)")
    pr(f"9b. never across the ledges on the eve: the plain way {moves_to(out_built, NO_LEDGES_EVE=True)}, the secret way "
       f"{moves_to(secret, NO_LEDGES_EVE=True)} (none = the ledges on the eve are needed)")
    if CHASM_D:
        pr(f"9c. never across the ledges at either time: the plain way {moves_to(out_built, NO_LEDGES=True)}, the secret "
           f"way {moves_to(secret, NO_LEDGES=True)} (none = the ledges are needed)")
    j1 = with_(lambda: min_journeys(out_built)); j2 = with_(lambda: min_journeys(secret))
    pr(f"10. fewest journeys through the ten-year door: the plain way {j1[0] if j1 else '-'} (then {j1[1] if j1 else '-'} "
       f"door moves), the secret way {j2[0] if j2 else '-'} (then {j2[1] if j2 else '-'})")
    for mode, what in (("both", "a Flip that opens onto both sides at once (as if the store's and the hall's doors were "
                                "two)"), ("choose", "a Flip whose side the player picks at each hanging")):
        a = with_(lambda: min_journeys(out_built), FLIP_MODE=mode)
        b = with_(lambda: min_journeys(secret), FLIP_MODE=mode)
        c1 = moves_to(out_built, FLIP_MODE=mode); c2 = moves_to(secret, FLIP_MODE=mode)
        pr(f"11. with {what}: the plain way {c1} door moves, {a[0] if a else '-'} journeys; the secret way {c2} door "
           f"moves (with the lever), {b[0] if b else '-'} journeys")
    return P_


# ---------------------------------------------------------------- the lines (a quick check of one hall)
def lines(full=False):
    P_, r = run(full)
    return P_


def every_hall(full=False, report=False):
    """the lines for every hall and both readings of FAR; with report also the kills, REVIVE and the switches"""
    out = []
    for h in (HL, ST, W, CV):
        for far2 in (False, True):
            configure(H=h, FAR_EVE_ONLY=far2, NO_KILL=True, REVIVE=False)
            EVE_PART.clear(); AFTER_NODE.clear()
            out += lines(full=full and not far2)
        if report:
            configure(FAR_EVE_ONLY=False)
            out += extras()
    if report:
        for rv in (False, True):
            configure(H=HL, FAR_EVE_ONLY=False, NO_KILL=False, REVIVE=rv)
            EVE_PART.clear(); AFTER_NODE.clear()
            out += run(False, label=f"H=HL with kills{', REVIVE' if rv else ''}")[0]
    return out


if __name__ == "__main__":
    args = sys.argv[1:]
    kw = {}
    for a in args:
        if "=" in a:
            k, v = a.split("=")
            if k == "VARIANT":
                kw.update(VARIANTS[v]); kw["VARIANT"] = v
                continue
            if k == "ALLOWED":
                kw[k] = (YB if "Y" in v else 0) | (BB if "B" in v else 0)
                continue
            if k == "OWN_AT":
                kw[k] = PLACES.index(v)
                continue
            kw[k] = {"HL": HL, "ST": ST, "W": W, "CV": CV}[v] if k == "H" else (v == "1" if v in ("0", "1") else v)
    configure(**kw)
    if "extras" in args:
        print("\n".join(extras()))
    elif "H" in kw or "VARIANT" in kw:
        print("\n".join(lines(full="way" in args)))
    else:
        print("\n".join(every_hall(full="way" in args, report="report" in args)))
