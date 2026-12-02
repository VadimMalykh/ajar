#!/bin/bash
# MAP26's look board (tools/look26.py): photographs the tour (MAP=MAP26 MODE=10, src/zscript/map26.zs Tour26,
# tools/smoke_MAP26_10.cfg: 15 views of Ajar's own rooms, two shots a view, a camera of its own, -nomonsters) of a
# built pair of packages into <board>/<n>/view_NN.jpg (819 wide, the test's text lines cropped off) and a contact
# sheet <board>/sheets/sheet_look<n>.jpg. <board> is an absolute folder (the scratchpad: off the failing /data disk);
# the raw PNGs go to <board>/raw_<n> and are deleted once converted.
#   AJAR_QUICK=1 AJAR_LOOK26=1 AJAR_OUT=build/look1.pk3 AJAR_CLASSIC_OUT=build/classic1.pk3 ./build.sh
#   flock build/.disklock tools/board26_shots.sh 1 build/look1.pk3 build/classic1.pk3 "$S/board26"
# FROM=dir: the screenshots of a tour already run (Screenshot_*.png in dir).
set -e -o pipefail
cd "$(dirname "$0")/.."
ROOT="$PWD"
n="$1"; pk3="$2"; classic="$3"; B="${4:?usage: tools/board26_shots.sh <n> <pk3> <classic pk3> <abs board folder>}"
mkdir -p "$B/sheets"
raw="$B/raw_$n"
rm -rf "$raw" "$B/$n"; mkdir -p "$raw" "$B/$n"
U="$(id -u):$(id -g)"
if [ -n "$FROM" ]; then cp "$FROM"/Screenshot_*.png "$raw"/
else PK3="$pk3" CLASSIC="$classic" MAP=MAP26 MODE=10 EXTRA="-nomonsters" TIMEOUT=${TIMEOUT:-400} \
  ./tools/smoke.sh "$raw" | grep -E "view|rror|nvalid" || true
fi
# two shots a view: the later kept
i=0
for f in $(ls "$raw"/Screenshot_*.png | sort); do
  [ $((i % 2)) = 1 ] && mv "$f" "$raw/$(printf 'view_%02d.png' $((i / 2)))"
  i=$((i + 1))
done
docker run --rm -u "$U" -e PYTHONDONTWRITEBYTECODE=1 -v "$ROOT":/w:ro -v "$B":/b -w /w ajar-pil \
  python3 tools/board23_sheets.py views "/b/raw_$n" "/b/$n" "/b/sheets/sheet_look$n.jpg"
mkdir -p "$B.logs"; cp "$raw/log.txt" "$B.logs/log_look$n.txt" 2>/dev/null || true          # (the tour's log: beside the board, not in it)
rm -rf "$raw"
echo "look $n: $(ls "$B/$n" | wc -l) views"
