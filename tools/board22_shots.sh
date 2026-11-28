#!/bin/bash
# MAP22's look board (tools/look22.py, tools/gfx_look22.py: the looks of THEN's town): photographs the tour
# (MAP=MAP22 MODE=7, src/zscript/map22.zs Tour, tools/smoke_MAP22_7.cfg: a camera of its own, the player at the
# start, not drawn, no monsters) of a built package into build/board22/look<n>/view_NN.jpg (819 wide, the top 40
# rows cropped off), a contact sheet build/board22/sheet_look<n>.jpg (each view's number on it) and the look's
# textures, flats, pictures and sprites in build/board22/tex_<n>/ with their sheet build/board22/tex_<n>/sheet.jpg.
#   AJAR_QUICK=1 AJAR_TOWN=1 AJAR_OUT=build/look1.pk3 ./build.sh
#   flock build/.disklock tools/board22_shots.sh 1 build/look1.pk3     (0 and build/town0.pk3, AJAR_TOWN=0: today's level)
# FROM=dir: the screenshots of a tour already run (Screenshot_*.png in dir).
#
# The views, by number (NOW's coordinates; THEN is y + 12288; facing in degrees, east 0, north 90; pitch below 0
# looks up). A place shot at both times is THEN first and NOW next:
#   00 THEN, 01 NOW  (-64, -592) 90 pitch -6    the square from the start
#   02 THEN          (-64, -300) 90             the bus nearer
#   03 THEN          (-360, -160) 20            along the bus from its west end
#   04 THEN          (-300, -300) 180 pitch -4  the museum's side and door
#   05 THEN, 06 NOW  (-352, -420) 270 pitch -4  the kiosk's front, the south fence
#   07 THEN          (0, -150) 270 pitch -6     the benches, a poster on the fence behind them
#   08 THEN, 09 NOW  (600, 400) 180             the lane
#   10 THEN          (470, -150) 45             the square's east end
#   11 THEN, 12 NOW  (0, 2930) 90 pitch -4      the other stop, wide
#   13 THEN          (-480, 3420) 80            the 20's back, the north fence
#   14 THEN          (-620, 3240) 0             the 20's front from the west
#   15 THEN          (100, -100) 0              the shelter from outside, west
#   16 THEN, 17 NOW  (320, -40) 270 pitch 4     the shelter inside
#   18 THEN          (-352, -560) 270           the kiosk close
#   19 THEN          (0, 620) 90 pitch -4       the depot from YELLOW's far side
#   20 THEN          (40, 900) 15 pitch -6      the fitters' corner
#   21 THEN          (-100, 600) 150            the depot's west half
#   22 NOW           (300, 700) 135 pitch -4    the depot NOW
#   23 THEN          (-520, 72) 0               the 10's front close
#   24 THEN          (200, -90) 60              the 10's side close
#   25 THEN          (200, 3058) 90             the 20's side close
#   26 THEN          (0, 640) 150 pitch -4      the parked bus
#   27 THEN          (-300, -500) 60 pitch -12  the sky from the square
#   28 THEN          (3520, 290) 20 pitch -4    the sky from the station's near platform
#   29 THEN          (-160, -490) 270 pitch -6  notice (the square's south fence)
#   30 THEN          (-416, 260) 90 pitch -6    bill (the lane's north fence, west)
#   31 THEN          (288, 260) 90 pitch -6     hotel (the lane's north fence, east)
#   32 THEN          (500, 96) 0 pitch -6       museum (the square's east fence)
#   33 THEN          (-288, 3030) 270 pitch -6  planet (the other stop's south fence)
#   34 THEN          (-352, -500) 270 pitch -4  paper (the kiosk's front)
#   35 THEN          (400, 640) 0 pitch -10     nosmoke (the depot's east wall)
#   36 THEN          (-400, 672) 180 pitch -10  bays (the depot's west wall)
#   37 THEN          (0, -120) 270 pitch 10     a tub and the bins by a bench
#   38 THEN          (120, -120) 315            the stand by the shelter
#   39 THEN          (480, 760) 90 pitch 10     a kit by the fitters' bench
set -e -o pipefail
cd "$(dirname "$0")/.."
ROOT="$PWD"
n="$1"; pk3="$2"
B="$PWD/build/board22"
mkdir -p "$B"
# (build/board22 may be a link to a folder off this disk: it is used and mounted by its target, as /b)
BR="$(readlink -f "$B")"
raw="$BR/raw_$n"
rm -rf "$raw" "$BR/look$n"; mkdir -p "$raw" "$BR/look$n"
U="$(id -u):$(id -g)"
if [ -n "$FROM" ]; then cp "$FROM"/Screenshot_*.png "$raw"/
else PK3="$pk3" MAP=MAP22 MODE=7 EXTRA=-nomonsters TIMEOUT=${TIMEOUT:-600} ./tools/smoke.sh "$raw" \
  | grep -E "tour over|rror|nvalid" || true
fi
# two shots a view: the later kept
i=0
for f in $(ls "$raw"/Screenshot_*.png | sort); do
  [ $((i % 2)) = 1 ] && mv "$f" "$raw/$(printf 'view_%02d.png' $((i / 2)))"
  i=$((i + 1))
done
docker run --rm -u "$U" -e PYTHONDONTWRITEBYTECODE=1 -v "$ROOT":/w:ro -v "$BR":/b -w /w ajar-pil \
  python3 tools/board23_sheets.py views "/b/raw_$n" "/b/look$n" "/b/sheet_look$n.jpg"
if [ "$n" != 0 ]; then
  rm -rf "$BR/tex_$n"; mkdir -p "$BR/tex_$n"
  (cd "$BR/tex_$n" && unzip -q -j "$ROOT/$pk3" "textures/AJJ$n*" "flats/AJJ$n*" "patches/AJJ$n*" "sprites/AJJ*" \
    2>/dev/null || true)
  docker run --rm -u "$U" -e PYTHONDONTWRITEBYTECODE=1 -v "$ROOT":/w:ro -v "$BR":/b -w /w ajar-pil \
    python3 tools/board23_sheets.py swatches "/b/tex_$n" "/b/tex_$n/sheet.jpg"
fi
echo "look $n: $(ls "$BR/look$n" | wc -l) views"
