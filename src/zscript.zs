version "4.10"
#include "zscript/ajar.zs"
#include "zscript/leaf.zs"
#include "zscript/reach.zs"
#include "zscript/reachtest.zs"
#include "zscript/enemies.zs"
#include "zscript/time.zs"
#include "zscript/timedoor.zs"
#include "zscript/shift.zs"
#include "zscript/map32.zs"
#include "zscript/fightdemo.zs"
#include "zscript/plate.zs"
#include "zscript/goes.zs"
#include "zscript/shut.zs"
#include "zscript/anew.zs"
#include "zscript/paradox.zs"
#include "zscript/table.zs"
#include "zscript/keys.zs"
#include "zscript/engtest.zs"
#include "zscript/oneside.zs"
#include "zscript/doomlab.zs"
#include "zscript/oddfaces.zs"
#include "zscript/pass.zs"
#include "zscript/passtest.zs"
#include "zscript/water.zs"
#include "zscript/watertest.zs"
#include "zscript/lefthand.zs"
#include "zscript/soundlab.zs"
#include "zscript/map03.zs"
#include "zscript/map11.zs"
#include "zscript/map11wing.zs"             // MAP11's waiting hall and museum's way, the classic package's (MODE 12)
#include "zscript/map12.zs"
#include "zscript/map13.zs"
#include "zscript/map13test.zs"            // MAP13's views and the Trio's ring (MODE 2, 3)
#include "zscript/map14.zs"
#include "zscript/map14store.zs"
#include "zscript/lift.zs"
#include "zscript/belt.zs"
#include "zscript/clock.zs"
#include "zscript/optics.zs"
#include "zscript/mirror.zs"
#include "zscript/map15.zs"
#include "zscript/map16.zs"
#include "zscript/map17.zs"
#include "zscript/map17wing.zs"             // MAP17's gallery and canteen, the classic package's (MODE 12)
#include "zscript/map17returns.zs"          // MAP17's returns room: its smoke tests (MODE 13..19)
#include "zscript/map18.zs"
#include "zscript/map19.zs"
#include "zscript/map20.zs"
#include "zscript/music20.zs"
#include "zscript/works.zs"
#include "zscript/third.zs"
#include "zscript/thirdtest.zs"
#include "zscript/last.zs"
#include "zscript/lasttest.zs"
#include "zscript/common.zs"
#include "zscript/gantry.zs"              // MAP33: the turbine hall's second wave, the shed emptied
#include "zscript/yardtest.zs"
#include "zscript/map33.zs"
#include "zscript/then.zs"
#include "zscript/timelabel.zs"          // the time label on the status bar, MAP22 to MAP30 (a trial, 2026-12-20)
#include "zscript/timelabeltest.zs"      // ... its test (ajar_timelabeltest; tools/smoke_TIMELABEL_1.cfg)
#include "zscript/thentest.zs"
#include "zscript/thenmap.zs"
#include "zscript/doorcaco.zs"
#include "zscript/classic.zs"
#include "zscript/map21.zs"
#include "zscript/apparatus.zs"
#include "zscript/clockdoorviews.zs"
#include "zscript/doorprobe.zs"
#include "zscript/glesview.zs"
#include "zscript/map22.zs"
#include "zscript/left.zs"
#include "zscript/town.zs"
#include "zscript/title.zs"
#include "zscript/kennel.zs"
#include "zscript/kenneltest.zs"
#include "zscript/beforetest.zs"
#include "zscript/map23.zs"
#include "zscript/dogs.zs"
#include "zscript/hanging.zs"
#include "zscript/map24.zs"
#include "zscript/piece.zs"
#include "zscript/eight.zs"
#include "zscript/hinge.zs"
#include "zscript/hingetest.zs"
#include "zscript/gatetest.zs"
#include "zscript/leak.zs"
#include "zscript/decor25.zs"
#include "zscript/decor33.zs"
#include "zscript/leaktest.zs"
#include "zscript/after.zs"
#include "zscript/aftertest.zs"
#include "zscript/map25.zs"
#include "zscript/map26.zs"
#include "zscript/crusherdemo.zs"          // MAP26's crusher's fight played by itself (DEMO=4 ./run.sh)
#include "zscript/map27.zs"
#include "zscript/map27test.zs"
#include "zscript/theatre25.zs"
#include "zscript/ledger25.zs"
#include "zscript/half25.zs"
#include "zscript/after25look.zs"
#include "zscript/pdox.zs"
#include "zscript/pdoxtest.zs"
#include "zscript/map34.zs"
#include "zscript/found.zs"
#include "zscript/foundtest.zs"
#include "zscript/eve27.zs"
#include "zscript/eve27body.zs"
#include "zscript/study27.zs"
#include "zscript/rack27.zs"
#include "zscript/partstest.zs"           // the parts lab's tests (map PARTS: five parts of MAP27's eve off a corridor)
#include "zscript/jigsaw.zs"
#include "zscript/jigsawtest.zs"
#include "zscript/blank.zs"
#include "zscript/blanktest.zs"
#include "zscript/fitter.zs"
#include "zscript/site.zs"
#include "zscript/rawframe.zs"
#include "zscript/fittertest.zs"
#include "zscript/map07.zs"               // MAP07: the glow of the Stray door in the lane stops at the garden wall
#include "zscript/map07test.zs"           // MAP07's east path out of the ravine (MODE 3)
#include "zscript/map08.zs"
#include "zscript/map08test.zs"
#include "zscript/map09.zs"
#include "zscript/map09test.zs"
#include "zscript/map10test.zs"         // MAP10's fire stair, held up: no new way (MODE=4)
#include "zscript/map12test.zs"           // MAP12's test bay (MODE 3)
#include "zscript/night.zs"
#include "zscript/nighttest.zs"
#include "zscript/quarter.zs"
#include "zscript/checkframe.zs"
#include "zscript/quartertest.zs"
#include "zscript/map28.zs"
#include "zscript/map28test.zs"
#include "zscript/map28hill.zs"
#include "zscript/map28hilltest.zs"
#include "zscript/map28dresstest.zs"
#include "zscript/map28depot.zs"          // STAGE 3
#include "zscript/map28depottest.zs"
#include "zscript/map28dress.zs"           // the dressing (the office's desk lamp)
#include "zscript/map28dressbtest.zs"       // the dressing's views (MODE 28)
#include "zscript/map28looktest.zs"         // the look board's views (MODE 18)
#include "zscript/busdoor.zs"              // the bodies round the bus's doorways (AJAR_BUSDOOR)
#include "zscript/busdoortest.zs"          // the bus's doorways on every map with the bus (MODE 61)
#include "zscript/map29.zs"              // MAP29 stage 1: the morning
#include "zscript/map29test.zs"
#include "zscript/map29town.zs"         // MAP29, the third version, stage 1: the new places' night and day
#include "zscript/map29towntest.zs"
#include "zscript/spec.zs"
#include "zscript/spectest.zs"
#include "zscript/slow.zs"
#include "zscript/slowtest.zs"
#include "zscript/crew.zs"                // the manned room lab (map CREW): posts, figures of later selves, a limit
#include "zscript/crewtest.zs"
#include "zscript/hatch.zs"
#include "zscript/hatchtest.zs"
#include "zscript/rig.zs"                 // the rig lab (map RIG): the crew board and its plate
#include "zscript/rigtest.zs"
#include "zscript/end.zs"                 // the end room lab (map END): the door of three latches (spec.zs's blast plate made general)
#include "zscript/map34look.zs"             // MAP34's looks (tools/look34.py): what stands and hangs in them
#include "zscript/map34looktest.zs"         // ... the look board's views (MODE 2)
#include "zscript/endtest.zs"
#include "zscript/uturn.zs"               // the return wall lab (map UTURN): rule N (a shot through a door is nobody's), the levers, its words
#include "zscript/uturntest.zs"
#include "zscript/trio.zs"                // the Trio lab (map TRIO): three leaves, each onto another, one way
#include "zscript/triotest.zs"
#include "zscript/booth.zs"               // the control booth trial (map BOOTH): the levers, the shutters, the glass that stops a blast
#include "zscript/boothtest.zs"
#include "zscript/map01.zs"               // MAP01's first second in the dark, and the end's the same (AjarDark; task map30-end)
#include "zscript/loop.zs"                // the loop lab (map LOOP): MAP30's end, the cell twice, the capsule, the mouth onto brick
#include "zscript/finale.zs"              // MAP30's closing sequence after THE END, and its pictures' camera (task map30-finale)
#include "zscript/looptest.zs"
#include "zscript/roundtest.zs"          // the four-times lab (map ROUND): its tests (the rules are then.zs AfterOpen, leak.zs RegionTime)
#include "zscript/flood.zs"               // the flood's lab (map FLOOD): a flood of Doom's monsters from MAP01's vault through GREEN and RED (it includes floodtest.zs)
#include "zscript/flip.zs"                // the 64 Flip's lab (map FLIP): the Flip's rule on an ordinary 64 door
#include "zscript/fliptest.zs"
#include "zscript/foughtwalk.zs"          // the fought walk: a map's scripted walk with its monsters in and a hand that fights them (a test: MAP30 MODE 47, MAP17 MODE 20)
#include "zscript/fought25.zs"            // MAP25's fought walk (a test: MODE 68)
#include "zscript/map30.zs"               // MAP30 "As You Were": its own things (the signal out by day)
#include "zscript/map30test.zs"           // MAP30 "As You Were": the town and the round, its tests
#include "zscript/otherone.zs"            // the other one in the town: the marine at the store's arcade's gate, MAP08 and MAP30 (task other-one)
#include "zscript/onside.zs"              // the room on its side (MAP22, MAP26): the move through a lying frame into the turned copy and back
#include "zscript/onsidelobby.zs"             // MAP22's lobby on its side: its things in T, twins and pairs
#include "zscript/onsidelobbytest.zs"         // and its tests
#include "zscript/entry26test.zs"             // MAP26's start, Entryway's hall with the lying frame: its tests
#include "zscript/side22test.zs"              // MAP22's room 106 THEN, the room on its side in it: its tests
