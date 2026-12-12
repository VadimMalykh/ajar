#!/bin/bash
# The closing sequence's pictures (src/zscript/finale.zs, AjarFinale.PICS; task map30-finale): one place a level, in the
# game's order, taken headless from the game itself. Every map is loaded in one run of the engine (a cfg that sets the
# camera, finale.zs AjarEndShot through ajar_endshot, loads the map, waits and takes a screenshot), no test running,
# no HUD (togglehud), he invisible and no target. The shots are 1024x640 (the window made that size), 16:10 as they are.
#   tools/end_shots.sh OUT              shoot the list below into OUT (raw PNGs, JPEGs and a contact sheet sheet.jpg)
#   INSTALL=1 tools/end_shots.sh OUT    ... and put the JPEGs into src/graphics/AJENDnn.jpg (quality 88)
#   LIST=file tools/end_shots.sh OUT    another list (candidates), lines as below
#   PK3=/abs/ajar.pk3 CLASSIC=/abs/ajar-classic.pk3: the packages (default the checkout's build/; MAP26 needs the classic one)
# Run it on a package that holds the camera (finale.zs) and the maps as they are: shoot again when a map changes.
# The list: name, map, the camera "x,y,angle,pitch[,z]" (x, y the world's; angle Doom's, 90 north; pitch down positive;
# z the eye's height over the world's 0, else 41 over the floor there), what it shows.
set -e -o pipefail
cd "$(dirname "$0")/.."
OUT="${1:?an output folder}"
mkdir -p "$OUT"
OUT="$(cd "$OUT" && pwd)"
PK3="${PK3:-$PWD/build/ajar.pk3}"
CLASSIC="${CLASSIC:-$PWD/build/ajar-classic.pk3}"
IWAD="${IWAD:-$HOME/.config/gzdoom/doom2.wad}"
WAIT="${WAIT:-90}"
read -r -d '' DEFAULT_LIST <<'EOF' || true
AJEND01 MAP01    1100,320,180,5      Borrowed Rooms: from the ledge back across the pit to the hall and the gallery
AJEND02 MAP02    256,96,90,-12       No Vacancy: the hotel's lobby, the reception, the balcony
AJEND03 MAP03    -420,448,0,12       Stage Door: the theatre from the gods, the house and the stage
AJEND04 MAP05    256,400,90,-10      Lost Property: the concourse under its glass roof
AJEND05 MAP06    320,420,90,-8       After Hours: the great hall
AJEND06 MAP08    0,40,90,-15         Closing Time: the atrium, the lantern
AJEND07 MAP31    5880,150,45,-6      This Is Where We Came In: the cinema's great hall from its floor
AJEND08 MAP11    512,180,90,0        By Appointment: the Institute's lobby, the desk, the corridor beyond
AJEND09 MAP13    -420,1024,0,0       Sight Unseen: the range, from the button
AJEND10 MAP15    120,560,315,0       On Reflection: the hall, the mirror aslant
AJEND11 MAP17    60,60,40,0          Made to Order: the factory hall, the hopper, the belt, the board
AJEND12 MAP18    3700,2144,0,-12     Time and Motion: the clock tower's west face
AJEND13 MAP20    520,470,330,18      High Water: the plunge hall from the gallery's corner, dry
AJEND14 MAP22    -64,11696,90,-6     Day Return: the square by day, the new bus
AJEND15 MAP23    320,-8160,10,0      Sleeping Dogs: the yard by day, the glass (THEN)
AJEND16 MAP24    100,16584,60,0      Left Hanging: yard A, wide (BEFORE)
AJEND17 MAP28    2176,6410,90,0      Return to Depot: the depot's yard, two buses, from YELLOW's far side
AJEND18 MAP29    2224,-1000,90,-4    Second Fix: the street at night, north to the square
AJEND19 MAP30    1700,-8082,38,0     As You Were: the square AFTER from its south-west corner, the bus
AJEND20 TITLEMAP 44,-1372,97,-2,52   the title's cell (the title map's own camera: look 1, "The Cell")
EOF
if [ -n "$LIST" ]; then LINES="$(cat "$LIST")"; else LINES="$DEFAULT_LIST"; fi
# One run of the engine a map (a map command in a cfg holds no waits after it): the map's places in ajar_endshot, the
# camera at each for AjarEndShot.HOLD (70) tics from tic 35, a screenshot in the middle of each; no monsters.
NAMES=()
MAPS=()
declare -A CAMS SHOTS
while read -r name map cam rest; do
  [ -z "$name" ] && continue
  case "$name" in \#*) continue;; esac
  NAMES+=("$name")
  [ -z "${CAMS[$map]}" ] && MAPS+=("$map")
  CAMS[$map]="${CAMS[$map]}/$cam"     # (each after a "/": a value that begins with "-" would be taken for an option)
  SHOTS[$map]="${SHOTS[$map]} $name"
done <<< "$LINES"
rm -f "$OUT"/Screenshot_*.png
docker image inspect ajar-tools >/dev/null 2>&1 || docker build -q -t ajar-tools tools >/dev/null
for map in "${MAPS[@]}"; do
  n=$(echo ${SHOTS[$map]} | wc -w)
  CFG="$OUT/end_shots_$map.cfg"
  { printf "wait 20; screenblocks 12; crosshair 0; togglehud; wait 50; screenshot; "; for k in $(seq 2 $n); do printf "wait 70; screenshot; "; done; echo "wait 5; quit"; } > "$CFG"
  rm -rf "$OUT/raw_$map"; mkdir -p "$OUT/raw_$map"
  docker run --rm --memory 3g --memory-swap 3g --user "$(id -u):$(id -g)" -e PYTHONDONTWRITEBYTECODE=1 \
    -v "$PK3":/pk/ajar.pk3:ro -v "$CLASSIC":/pk/classic.pk3:ro -v /opt/gzdoom:/opt/gzdoom:ro -v "$IWAD":/iwad/doom2.wad:ro \
    -v "$OUT":/out -e HOME=/tmp/home -e LD_LIBRARY_PATH=/opt/gzdoom -e LIBGL_ALWAYS_SOFTWARE=1 \
    -e MAP="$map" -e CAMS="${CAMS[$map]}" -e N="$n" ajar-tools \
    bash -c 'mkdir -p $HOME; cd /out; timeout $((90 + N * 4)) xvfb-run -a -s "-screen 0 1024x640x24" \
      /opt/gzdoom/gzdoom -iwad /iwad/doom2.wad -file /pk/ajar.pk3 /pk/classic.pk3 -nosound -nomonsters -shotdir /out/raw_$MAP \
      +vid_preferbackend 1 +vid_fullscreen 0 +win_w 1024 +win_h 640 +set ajar_autotest 0 +set ajar_endshot "$CAMS" +map $MAP +exec /out/end_shots_$MAP.cfg \
      > /out/log_$MAP.txt 2>&1' || true
  grep -E "AJARSHOT|rror|Unknown" "$OUT/log_$map.txt" || true
  i=0
  these=(${SHOTS[$map]})
  for f in $(ls -tr "$OUT/raw_$map"/Screenshot_*.png 2>/dev/null); do
    [ $i -lt $n ] && mv "$f" "$OUT/${these[$i]}.png"
    i=$((i + 1))
  done
  echo "$map: $i shots of $n"
done
docker run --rm --memory 3g --memory-swap 3g --user "$(id -u):$(id -g)" -v "$OUT":/w -w /w --entrypoint sh dpokidov/imagemagick -c \
  "for n in ${NAMES[*]}; do [ -f \$n.png ] && magick \$n.png -resize 1024x640^ -gravity center -extent 1024x640 -strip -quality 88 \$n.jpg; done;
   montage -label '%t' ${NAMES[*]/%/.jpg} -tile 4x -geometry 400x250+4+4 -background '#222' -fill '#ddd' sheet.jpg"
if [ -n "$INSTALL" ]; then
  mkdir -p src/graphics
  for n in "${NAMES[@]}"; do cp "$OUT/$n.jpg" "src/graphics/$n.jpg"; done
  echo "installed ${#NAMES[@]} into src/graphics"
fi
