"""MAP25's AFTER look board: its views (src/zscript/after25look.zs BVIEWS, in the same order: keep the two in step),
each with its name, its group (tools/look25_after.py GROUPS: the board's rows) and whether it shows the open sky
(the page's first block). The arrival's views are shot THEN too (BVIEWS' state + 8: the player comes into AFTER from
THEN, through the clocked door in the machine's south frame). tools/board25a_shots.sh and tools/board25a_page.sh read it."""

VIEWS = [
    ("the machine hall from inside", "arrival", True),
    ("the post", "arrival", False),
    ("the vestibule's steps: D9, H", "arrival", False),
    ("H", "spine", False),
    ("G", "spine", False),
    ("F under the sky", "spine", True),
    ("E under the sky", "spine", True),
    ("D under the sky", "spine", True),
    ("C under the sky", "spine", True),
    ("B", "spine", False),
    ("the hall from D1: BLUE leaning, the breach", "hall", False),
    ("the breach", "hall", True),
    ("W3's heap", "wings", False),
    ("the north stair's heap", "wings", False),
    ("E3's heap", "wings", False),
    ("E4's heap", "wings", False),
    ("the night room (the brass frame covered)", "arrival", False),
    ("the source's spot", "arrival", False),
    ("out of the machine's south frame: the hall (the arrival)", "arrival", True),
    ("the machine's south face from 300 away", "arrival", True),
    ("the hall's frame 161, close (BLUE leaning before it)", "hall", False),
    ("the hall's frame 162, close", "hall", False),
    ("RED's far side 261 in H", "spine", False),
    ("D1 from the hall: its leaf, its notice, A's letter beyond", "hall", False),
    ("FW1's mouth in A: its notice and its direction plate", "spine", False),
    ("E2, the room", "wings", False),
    ("W4, the room", "wings", False),
    ("W1, the room", "wings", False),
    ("A, its length", "spine", False),
    ("the passage: the yellow door, DN beyond", "arrival", False),
    ("A's window onto the yard", "outside", False),
    ("the court", "outside", True),
    ("D5 shut THEN: a Doom door AFTER", "spine", False),
    ("the brass frame AFTER, close (DN shut THEN)", "arrival", False),
    ("the hall's frame 161 with an old self (RED hung NOW in 101: forty years), as view 20", "hall", False),
]

if __name__ == "__main__":
    print(len(VIEWS))
