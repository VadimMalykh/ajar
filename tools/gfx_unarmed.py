"""The marine with only his fists: the sprite AJUF, Doom's PLAY with the rifle taken out (MAP34's earlier selves and the
rig's figures; PLAN.md, "The earlier selves' rifle").

No picture of Doom's is here or in the package: each frame is put together when the game loads, from the player's own
IWAD, by an entry of textures.txt (as gfx_hinge's gate and gfx_study27's prints), under Doom's own frame letters and
sides (AJUFA2A8 of PLAYA2A8, the same size and offset), of three layers:
  PLAY<frame>     Doom's
  AJUF<frame>C    the cut: `Style CopyNewAlpha` with `Alpha 0` takes away what lies under its opaque pixels (the
                  transparent ones do nothing), whatever its colour
  AJUF<frame>P    the paint: armour, sleeve, skin and closed fists, in the Doom palette's own colours (the armour in
                  112 to 127, which the selves' translations turn)

FRAMES: what is cut and painted, a line for each run of pixels: the row, the first column, and a letter for each pixel
from there: `_` cut away, `.` Doom's left as it is, any other the palette's colour of that letter (CODES)."""
from gfx import Img

# letter: palette index. A to P: the armour's green, 112 to 127; a to x: skin from light to dark, 56 to 79;
# 0 to 9 and : ; < = > ?: grey, 96 to 111; Q to X: the olive of straps and cloth, 152 to 159; { a brown near black, 1
CODES = {**{chr(65 + i): 112 + i for i in range(16)}, **{chr(97 + i): 56 + i for i in range(24)},
         **{chr(48 + i): 96 + i for i in range(16)}, **{chr(81 + i): 152 + i for i in range(8)}, "{": 1}
# the palette's colours of those indices (PLAYPAL's first palette)
RGB = {1: 0x1f170b}
for first, row in {
        56: "ffb383 f7ab7b efa373 e79b6b df9363 d78b5b cf8353 cb7f4f bf7b4b b37347 ab6f43 a36b3f",
        68: "9b633b 8f5f37 875733 7f532f 774f2b 6b4727 5f4323 533f1f 4b371b 3f2f17 332b13 2b230f",
        96: "838383 7f7f7f 777777 6f6f6f 6b6b6b 636363 5b5b5b 575757 4f4f4f 474747 434343 3b3b3b 373737 2f2f2f 272727 232323",
        112: "77ff6f 6fef67 67df5f 5fcf57 5bbf4f 53af47 4b9f3f 439337 3f832f 37732b 2f6323 27531b 1f4317 17330f 13230b 0b1707",
        152: "7b7f63 6f7357 676b4f 5b6347 53573b 474f33 3f472b 373f27"}.items():
    for k, c in enumerate(row.split()):
        RGB[first + k] = int(c, 16)

SPRITE = "AJUF"
# Doom's frame and sides: (width, height, offset x, offset y, the lines)
FRAMES = {
    "A1": (41, 56, 18, 51, """
        11 35 ______
        12 33 ________
        13 28 _____________
        14 28 _____________
        15 23 vttsr_________
        16 20 MNtpkjms______
        17 18 NNOOOsmjjmrsmkkm
        18 15 NNNNNNOOtplmoqkijkn
        19 13 MLKKLLMMNOXTRSplpqqrq
        20 11 LLKJJKKLLMNOXVTUrnkjlp
        21 8  qsNMLKJKKLLMNOPOXWVusqrrsu
        22 8  jmrtONMLLMMNNNOO.___uvvu
        23 7  jlmigkgjsOONNNOPX
        24 5  kmnpkgpgpgksWVUVWXX
        25 4  vuusrlispspjmuVTSTVXX
        26 3  ____OOsmlmmnrvXWVWXXX
        27 4  ___ONvsqpqrtONMMMNNN
        28 5  __OMNPxxxPMM
        29 6  OM..NOON..........N
        """),
    "A2A8": (35, 54, 17, 50, """
        10 29 EH_
        11 22 DD...FGHIK_
        12 24 FFFGGHHI
        13 22 FGHHHIIH
        14 15 JIH..HIIJJKKLL
        15 10 K..KJJIIJKLMMNNvs
        16 9  rNML..KKLLMMNNOv.s
        17 9  rNML.KLrmkmlmlnors
        18 6  _nl..NMLLNqkpkpkm
        19 5  _snmqONMLLMOqisisin
        20 5  _onmqPONMMNOrmpmpnp
        21 5  qmlnsPONNNNOPusrsuxPOOP
        22 4  _pkjnsPXWVTSRSR.......XXX
        23 2  __rkijlosPXWUTSTV......WXXX
        24 0  ____qipipjrPX..XWWX.......WXO
        25 0  ____rkrkrksPX..........WWX.XXO
        26 1  ___smpmpnrPO.NNM...L.M.....O
        27 2  ___trqqrtPON..............N
        28 3  ____vuuv_PN
        """),
    "A3A7": (42, 53, 21, 50, """
        11 5  __
        12 4  ___
        13 4  ___
        14 4  ___
        15 1  ______........LMN
        16 1  ______........LNOs
        17 0  ___rlkmp.......Or
        18 0  __qkiijl
        19 0  __ojhikm
        20 0  __plqqno
        21 0  __tnlmpr.............v
        22 0  ___uuvu_
        23 0  _____rnn
        24 1  ____qmmn
        25 1  ____qnrrp
        26 1  ____sppqr
        27 2  ____vuut
        28 3  ______
        29 4  ___
        """),
    "A4A6": (45, 51, 21, 49, """
        10 0  __
        11 0  ___
        12 0  ____
        13 1  _____
        14 2  ______
        15 3  __rmlp_
        16 3  _qkijln
        17 4  pjihk
        18 4  qkpqmk
        19 4  soklnq
        20 5  uttsuv.........XW.XN
        21 8  _______...XWU
        22 9  _______.MLM
        23 10 ______.MKM.NM
        24 11 _____N
        25 11 _____N
        26 12 ____
        27 13 ___
        """),
    "A5": (36, 50, 21, 47, """
        11 0  __
        12 0  ____
        13 0  ______
        14 2  ______
        15 4  __rnm......x
        16 4  _qkjl.....xx
        17 5  pjik.....xx{
        18 5  qkqm
        19 5  tpoq......x
        20 6  uuv
        """),
    "E1": (26, 56, 12, 51, """
        19 2  rprL
        20 1  oljkpO
        21 0  rkhihlq
        22 0  ojgqgqhsnklmk.......XOXX
        23 0  mgrgrgrtjhohj.......WXXX
        24 0  ngqgqgqtmhphp.......xxXX
        25 0  qljijkmtnjqjrs
        26 0  uqnmnqtvspnpsx..x.....x
        27 1  xvuuvxPPxxx....PP
        28 1  ____...........PP
        29 16 P
        """),
    "E2E8": (43, 55, 21, 51, """
        16 36 P
        17 37 P
        18 11 ____________..............P
        19 10 ______________............PP
        20 6  ____________________.........PP
        21 0  ________________________..........PPO
        22 0  ______________________........NMLMNO
        23 6  _________qmlmo........NMLMNOOP
        24 7  _______nihhjl.......WVWNONMOP
        25 13 pigikmo.......O
        26 13 qkpqosu_uqqsvx
        27 13 snlmpsv_wtstx...N.NO
        28 13 _vuuvw___........M
        29 17 ___
        """),
    "E3E7": (51, 53, 26, 50, """
        17 15 ________........PO
        18 14 __...............PO
        19 8  _...._________........PON
        20 0  __________________qmm
        21 0  ________________qlijm......P
        22 8  _______ojhikm.......OPX
        23 8  _______mjmkmpt.....ONOX
        24 15 qlpqpsvww_.srXX
        25 15 snmoqtw_...tsXX
        26 16 vuuvw__.....X
        27 19 ____
        28 20 ___
        """),
    "E4E6": (38, 52, 18, 48, """
        17 3  _rmp......P
        18 2  _qkjm.....PP
        19 0  ___mikn......P
        20 0  ___qnlq
        21 0  ____vuu
        """),
    "E5": (26, 51, 12, 46, """
        13 14 NO{
        14 15 O{
        15 15 O{
        16 15 O{
        17 15 OP{
        18 17 P
        21 15 VWXPO
        22 17 XXOP
        23 18 NO__tr
        24 19 O___v
        25 20 ___
        """),
}


def layers(key):
    """The cut and the paint of a frame, as two pictures of its size."""
    w, h, _, _, lines = FRAMES[key]
    cut, paint = Img(w, h, (0, 0, 0, 0)), Img(w, h, (0, 0, 0, 0))
    seen = set()
    for line in lines.strip().splitlines():
        y, x0, run = line.split()
        for x, ch in enumerate(run, int(x0)):
            if ch == ".":
                continue
            at = (x, int(y))
            assert at not in seen and x < w and int(y) < h, (key, line, x)
            seen.add(at)
            if ch == "_":
                cut.set(*at, (0, 0, 0))
            else:
                c = RGB[CODES[ch]]
                paint.set(*at, (c >> 16, c >> 8 & 255, c & 255))
    return cut, paint


def make(out):
    """The layers as patches and the sprite's entries (after gfx.py has written textures.txt)."""
    tex = ["\n// The marine with only his fists: Doom's PLAY, the rifle taken out (tools/gfx_unarmed.py)\n"]
    for key, (w, h, ox, oy, _) in FRAMES.items():
        for part, im in zip("CP", layers(key)):
            out[f"patches/{SPRITE}{key[:2]}{part}.png"] = im.png()
        tex.append(f"Sprite {SPRITE}{key}, {w}, {h}\n{{\n\tOffset {ox}, {oy}\n\tPatch PLAY{key}, 0, 0\n"
                   f"\tPatch {SPRITE}{key[:2]}C, 0, 0\n\t{{\n\t\tStyle CopyNewAlpha\n\t\tAlpha 0\n\t}}\n"
                   f"\tPatch {SPRITE}{key[:2]}P, 0, 0\n}}\n")
    out["textures.txt"] = out.get("textures.txt", b"") + "".join(tex).encode()
