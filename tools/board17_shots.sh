#!/bin/bash
# MAP17's and MAP18's look board (tools/look17.py): photographs a map's tour (MAP17 MODE=6, src/zscript/map17.zs
# MtoLook, tools/smoke_MAP17_6.cfg: 25 views; MAP18 MODE=11, map18.zs TamLook, tools/smoke_MAP18_11.cfg: 39 views;
# two shots a view, the later kept; -nomonsters) of a built package into <board>/<map>/<n>/view_NN.jpg (819 wide,
# the test's text lines cropped off) and a contact sheet <board>/sheets/sheet_<map>_look<n>.jpg. <board> is an
# absolute folder (the scratchpad: off the failing /data disk); the raw PNGs go to <board>/raw_<map>_<n> and are
# deleted once converted, the tour's log beside the board (<board>.logs).
#   AJAR_QUICK=1 AJAR_LOOK17=1 AJAR_LOOK18=1 AJAR_OUT=build/look1.pk3 ./build.sh
#   flock build/.disklock tools/board17_shots.sh 17 1 build/look1.pk3 "$S/board17"
# CLASSIC=pk3: the classic package to load (default: build/ajar-classic.pk3 if there, as tools/smoke.sh).
set -e -o pipefail
cd "$(dirname "$0")/.."
ROOT="$PWD"
map="$1"; n="$2"; pk3="$3"; B="${4:?usage: tools/board17_shots.sh <map 17|18> <n> <pk3> <abs board folder>}"
case "$map" in
  17) mode=6; timeout=${TIMEOUT:-300} ;;
  18) mode=11; timeout=${TIMEOUT:-400} ;;
  *) echo "map: 17 or 18" >&2; exit 2 ;;
esac
mkdir -p "$B/sheets"
raw="$B/raw_${map}_$n"
rm -rf "$raw" "$B/$map/$n"; mkdir -p "$raw" "$B/$map/$n"
U="$(id -u):$(id -g)"
PK3="$pk3" MAP=MAP$map MODE=$mode EXTRA="-nomonsters" TIMEOUT=$timeout \
  ./tools/smoke.sh "$raw" | grep -E "view|Done|rror|nvalid|FAIL" || true
i=0
for f in $(ls "$raw"/Screenshot_*.png | sort); do
  [ $((i % 2)) = 1 ] && mv "$f" "$raw/$(printf 'view_%02d.png' $((i / 2)))"
  i=$((i + 1))
done
docker run --rm -u "$U" -e PYTHONDONTWRITEBYTECODE=1 -v "$ROOT":/w:ro -v "$B":/b -w /w ajar-pil \
  python3 tools/board23_sheets.py views "/b/raw_${map}_$n" "/b/$map/$n" "/b/sheets/sheet_${map}_look$n.jpg"
mkdir -p "$B.logs"; cp "$raw/log.txt" "$B.logs/log_${map}_look$n.txt" 2>/dev/null || true
rm -rf "$raw"
echo "MAP$map look $n: $(ls "$B/$map/$n" | wc -l) views"
