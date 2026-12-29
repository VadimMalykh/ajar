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
        16 9  rNML..KKLLMMMNNO.s
        17 9  rNM..KMrljkkmmn.rs
        18 6  _nl...MLLrliikmon
        19 5  _snmqONMLLMmjkplnqn
        20 5  _onmqPONMMNpmomqpsp
        21 5  qmlnsPONNNNPsqrsuxxPOOP
        22 4  _pkjnsPXWVTSRSR........XX
        23 2  __rkijlosPXWUTSTV......WXXX
        24 0  ____qipipjrPX..XWWX.......WXO
        25 0  ____rkrkrksPX..........WWX.XXO
        26 1  ___smpmpnrPO.N.M...L.M.....O
        27 2  ___trqqr.PON..............N
        28 3  ___.v.uv_PN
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
    "B1": (37, 56, 19, 53, """
        10 34 ___
        11 32 _____
        12 30 ______
        13 28 ______
        14 21 HGG.IJK_____
        15 19 I..Ovttsr____
        16 16 KJJKLMOtpkjms___
        17 14 LML.MNNNOsmjjmrsmkkm
        18 13 NNNNNNNNNOtplmoqkijkn
        19 9  NMLKKLLLKKLMMNXTRSplpqqrq
        20 8  ONM..JJKKKLLMNNXVTUrnkjlp
        21 7  {.OMLKJJKKKLMMNOXWVusqrrsu
        22 7  suONMLKKLLLMMNNO..___uvvu
        23 6  hknrtONMMNNNNNNO.....___
        24 4  hijklmigkgjsVVWVV
        25 1  __qmlmnpkgpgpgksTUUV
        26 2  __vuusrlispspjmuVWW
        27 2  _____ONsmlmmnrvNM
        28 3  ____OMvsqpqrtOMM
        29 4  ___NMMxxxxOOO........M
        30 5  _OML..NO
        """),
    "B2B8": (35, 55, 18, 52, """
        9 27 ___
        10 26 EFH_
        11 24 DDDEF
        12 20 IGFEEEF
        13 19 IHGFEFF
        14 14 KK..IHHGGGG
        15 12 JJIIIIIJKLMNN
        16 8  omrNLKKKKrljkkm..n.s
        17 8  olrMLKKLrliikmo
        18 7  _nlqNMLLMNmjkplnq
        19 6  __nlqONMLLMpmomqps
        20 4  ___snmqONMLMMNsqrsux
        21 4  ___onmqPONMMMNNOO...........X
        22 4  __qmlnsPONNMNNNOOOO........X
        23 4  __pkjnsPPXWVTSRS.......XX
        24 2  ___rkijlosPXVTSTVU.......XXX
        25 1  ____qipipjrPXWVUVWWVV.....XX
        26 0  _____rkrkrksP...MMM
        27 1  ____sm.mpnrO
        28 2  ____trqqrt_
        29 3  ___..vuuv_
        30 4  _
        """),
    "B3B7": (36, 55, 18, 52, """
        9 5  __.__
        10 4  ___.__
        11 4  ___
        12 4  ___
        13 3  ____
        14 2  _____.........O
        15 1  ______
        16 1  ___rlkmp
        17 1  __qkiijl..N
        18 1  __ojhi.m
        19 0  ___plqqno
        20 0  ___tnlm.r..............O
        21 0  ____uuvu.............O
        22 0  _______.............XX.XX
        23 0  _______.....X....X..X.X
        24 1  ____rn.......X.XXX.XX
        25 1  ____qmmn........X
        26 1  ____qnrrp
        27 1  ____sppqr
        28 2  ____vuut
        29 2  ___
        30 23 O
        31 23 O
        32 24 O
        """),
    "B4B6": (41, 54, 21, 52, """
        9 1  __
        10 0  ____
        11 1  ____
        12 2  ____
        13 3  _____
        14 4  _______
        15 4  rml.____
        16 3  qkijln____
        17 3  pjihklm............O
        18 3  qkpqmk............O
        19 3  soklnq...........OO
        20 4  uttsuv....O.....O
        21 10 _____...WV
        22 10 ________LM
        23 11 _______MLM
        24 11 _______...NLK
        25 11 _______
        26 11 ______
        27 14 ___
        """),
    "B5": (35, 54, 18, 51, """
        10 0  __
        11 0  ____
        12 1  _____
        13 3  ____s
        14 4  rnm
        15 3  qkjl......{
        16 3  pjik......{
        17 3  r
        18 3  t
        """),
    "C1": (38, 56, 17, 51, """
        11 36 __
        12 33 _____
        13 31 _______
        14 23 H..IJK_______
        15 18 JKLMOvttsr______
        16 8  O.....JKJJKLMNOtpkjms___
        17 8  N...LLMLLMNNNOOsmjjmrsmkkm
        18 8  ONNNNNNNNNNNNOOtplmoqkijkn
        19 7  ONMLKKLLLKKLMMNOXTRSpl.qqrq
        20 7  qsMLKJJKKKLLMNNOXVTUrnkjlp
        21 6  hjmrtKJJKKKLMMNOOXWVusqrrsu
        22 3  mkijlmigkgjsLLMMNN....___uvvu
        23 0  ___srkmnpkgpgpgksNNN......____
        24 0  ____vuusrlispspjmuVV
        25 0  ______OOXsmlmmnrvUUV
        26 1  _____ONXvsqpqrt.VWW
        27 1  _____ONNMxxxx...ML..MN
        28 2  ____OMLKLMMN...M
        29 3  __...LMMNNN
        """),
    "C2C8": (37, 55, 17, 51, """
        12 19 J...EEFF
        13 21 HGGFFF
        14 20 GHHHHH
        15 11 ONML..HHHIJK
        16 9  pmrNLLKKKLLMN...v......s
        17 8  _olqMLKKKLLMMN..Ov
        18 6  __omnrNMLLrljkkmmnors
        19 5  __smlnrONMrliikmo
        20 4  ___nlmqPONMNmjkplnq
        21 4  __qmlnsPONMNpmomqps..........x
        22 3  __qkjkosPONNNOsqrsux..........X
        23 2  __rkijlosPXWVUTSTSSRS...TVX...x
        24 0  ____qipipjr_PXWVUTUVUV...X
        25 0  ____rkrkrks.PXWWVWVWVW..XX...XX
        26 0  ____smpmpnr..........XXXXX
        27 1  ____trqqrt_......X
        28 1  ______vuuv_.....X
        29 2  __.._____.......XXX
        """),
    "C3C7": (38, 54, 18, 51, """
        11 2  __
        12 1  ____
        13 1  ____
        14 1  ____
        15 1  ____
        16 1  ____........OO
        17 0  ___rlkmp.....O
        18 0  __qki..l.....O
        19 0  __ojhikmk............O
        20 0  __plqqno
        21 0  __tnlmpr.........O
        22 0  ___uuvu..........X.XXX
        23 1  ___rnn........X.XXX
        24 1  ___qmm.......XX....X
        25 1  ___qnrrp.....XXX.XXX
        26 1  ___sppqr.....XX....XX
        27 1  ____vuut.....XX
        28 1  ______.......NN
        29 2  ____
        """),
    "C4C6": (41, 55, 22, 51, """
        11 1  __
        12 0  _____
        13 1  _____
        14 3  _____................O
        15 4  __________..........O
        16 5  rm.p______.........O
        17 4  qkijln
        18 4  pjih.lm..........O
        19 4  qkpqmk...........O
        20 4  soklnq.....W.....N
        21 5  uttuvv....___XWV
        22 13 _______V
        23 13 _______W
        24 13 _______N...NM
        25 13 ___.___N
        26 13 ___.___L
        27 17 ___L
        """),
    "C5": (34, 54, 17, 50, """
        12 1  __
        13 0  ____......................{
        14 1  ___......................{
        15 2  rnm.....................{
        16 1  qkj
        17 1  pji
        18 1  qkq.......................{
        19 1  to.....{.................{
        20 2  u.......................{{
        21 27 O
        22 27 O_
        23 9  N.................O...._
        24 9  N.....................__
        25 30 __
        26 29 ___
        27 28 ___
        """),
    "D1": (40, 55, 16, 52, """
        14 38 __
        15 8  {...................r......_____
        16 8  {..............O....qs._________
        17 8  {.........LNNNOOs....rsmkkm___
        18 17 NNNNNOOtplmoqkijkn
        19 14 LLL.KLMMNOXTRSplpqqrq
        20 9  N.LKJJKK.LLMNNOXVTUrnkjlp
        21 8  qsMLKJ.KKKLMMNOOXWVusqrrsu
        22 8  jmrtLKKLLLMMNNOO_____uvvu
        23 6  hjlmigkgjsNNNNNOPX__..____
        24 1  _qmlkmnpkgpgpgksVWVV
        25 2  __vuusrlispspjmuUUVV
        26 2  ____ONMsmlmmnrvWVWW
        27 2  ____ONMvsqpqrt
        28 3  ___OL.KxxxxNM
        29 4  _OM...LMNNNN
        30 11 MNN
        """),
    "D2D8": (35, 55, 17, 52, """
        14 27 FGHH
        15 24 FGGHIJKL
        16 11 N..KJ......HIJKLMs
        17 10 rNMLKKJKKKLLMMNOv
        18 9  qONMLKKLLLMMNNNOss
        19 7  olqONMLLMrljkkmmnons
        20 5  _snmqPONMLrliikmonmlk
        21 4  __onmqPONMLMmjkplnq.on
        22 4  _qmlnsPONMMNpmomqps
        23 4  _pkjnsPONNNNOsqr.ux
        24 1  ___rkijlosPXWVTSTUVWVW..X.X
        25 0  ____qipipjrPXWVUVWVWVW
        26 0  ____rkrkrksOONMMMN
        27 1  ___smpmpnrOMMLMNO...........N
        28 2  ___trqqrtNLKKMO...X
        29 3  __..v..vN
        """),
    "D3D7": (34, 54, 17, 52, """
        14 5  __
        15 4  ___
        16 4  ___
        17 1  ______
        18 0  _______
        19 0  ____rlkmp
        20 0  ___qkiijln..........{
        21 0  ___ojhikmj
        22 0  ___plqqno
        23 0  ___tnlmpr
        24 1  ___uuvu_
        25 1  ____rnn_.....X..X
        26 2  ___qmmnq......XX
        27 3  __qnrrp......X
        28 3  __sppqr
        29 4  __vuut
        30 5  __
        32 15 N
        """),
    "D4D6": (40, 54, 23, 52, """
        13 0  __
        14 0  ____..............O
        15 0  ______
        16 1  ___________
        17 3  ___________
        18 5  _rmlp___
        19 5  qkijln
        20 5  pjihkl
        21 5  qkpqmk
        22 5  soklnq...........O
        23 6  uttuuv._______..M
        24 14 ______
        25 14 ______
        26 15 _____
        27 15 ______
        28 18 ___
        """),
    "D5": (35, 54, 19, 51, """
        12 32 O
        13 0  __
        14 0  _____
        15 1  __rnm
        16 2  qkjl
        17 2  pjik
        18 2  qkq
        19 2  tpo......{
        20 3  uu......{................O
        21 29 OO
        22 29 OO
        26 30 O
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
    "G1": (39, 55, 20, 52, """
        14 16 KIHGFE..............KLM
        15 12 qlmrN...HGFE....GIKMqnlkmr_
        16 8  ____plmsIIHHHHHHHIIJJKLsqmllmn_
        17 7  ___pmkmrOLKJJIIIIIIJJKLM{
        18 6  ___pljlnrONMLrljkkmmnoonm
        19 1  _______qmkjmorONLrliikmoKLLMN
        20 0  ________plklns_ONMLmjkplnq
        21 0  _______rmlmos__POMLpmomqps...........x
        22 1  ____rkijlos___PONMLsqrsuxNNOO
        23 1  ____qipipjr__.PPONMMNNNNNOOOPOX
        24 2  ___rkrkrks__.XXWVU.VWVVVWWX
        25 2  ___smpmpnr__.XWVTSTUUTTUVWXX.X
        26 6  trqqrt__.XXWWVVWVVWVWX..XXX
        27 8  vuuv
        28 26 X
        29 22 XXX
        """),
    "G2G8": (36, 56, 16, 52, """
        15 7  __.....__NM
        16 5  _____..____NL
        17 3  ___._________NM
        18 2  __..____rlkmp_
        19 2  _______qkiijlNMLMN
        20 2  _______o.hikm
        21 1  ________plqqno................X
        22 0  _________tnlmpr............X..XX
        23 1  ____rmln_uuvu....WVVWVWX
        24 1  ___qkllnpqqrstu..VUUVXW
        25 2  __pmpqopssttvx...TUVXX
        26 2  __sonqqr__......WVVWXX
        27 3  __vuuv.__
        """),
    "G3G7": (43, 55, 21, 52, """
        15 0  __
        16 0  ____..___
        17 1  __________
        18 3  rlkmp_____................P
        19 2  qkiijl_____
        20 2  ojhikm..................PP
        21 2  plqqno................PPP
        22 2  tnlmp...........X....XXXXX
        23 3  uuvu_____rnnn........X
        24 11 _qmmnn......X.X
        25 12 qnrrpq.sX..X.XX..X
        26 12 sppqr__....X
        27 13 vuut_
        """),
    "G4G6": (43, 52, 20, 50, """
        16 0  ____........._
        17 0  ______rmlp..__.........P
        18 3  __qkijln...........PP
        19 5  pjihkm...........P
        20 5  qkpq.k........PPP
        21 5  soklnq......ONMLL
        22 6  utts.......PN
        23 16 ___
        24 17 __....X
        25 17 __.X.XXXX
        26 18 __
        28 19 _
        """),
    "G5": (34, 54, 17, 50, """
        17 0  x
        18 0  x............................._
        19 22 {{.......__
        20 23 {{......___
        21 23 {{......___
        22 23 {{.....___
        23 20 {...{.....___
        24 22 {......____
        25 29 ___
        26 25 vtsv___
        27 24 _uttv__
        28 25 _vv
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
