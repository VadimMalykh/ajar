#!/bin/bash
# MAP25's arrivals gate, its look board (PLAN.md "MAP25: the arrivals gate (2026-11-30)"): the five views of MAP=MAP25
# MODE=12 (src/zscript/theatre25.zs GateViews, tools/smoke_MAP25_12.cfg: two shots a view, the later kept; -nomonsters)
# of a built package, as <out>/<name>/view_<k>.jpg (819 wide) and a contact sheet <out>/sheet_<name>.jpg. <out>
# absolute; it may be off the /data disk (the scratchpad). A package other than build/ajar.pk3 needs the
# ajar-classic.pk3 of its own build (CLASSIC=, as smoke.sh): that one carries MAP25 too.
#   AJAR_QUICK=1 AJAR_OUT=build/gate.pk3 ./build.sh
#   CLASSIC=build/ajar-classic.pk3 flock build/.disklock tools/arrivals_shots.sh gate build/gate.pk3 "$S/arrivals"
set -e -o pipefail
cd "$(dirname "$0")/.."
n="$1"; pk3="$2"; out="$3"
raw="$out/raw_$n"
rm -rf "$raw" "$out/$n"; mkdir -p "$raw" "$out/$n"
PK3="$pk3" MAP=MAP25 MODE=12 EXTRA="-nomonsters" TIMEOUT=${TIMEOUT:-300} ./tools/smoke.sh "$raw" | grep -E "view=|over|rror|nvalid" || true
i=0
for f in $(ls "$raw"/Screenshot_*.png | sort); do
  [ $((i % 2)) = 1 ] && mv "$f" "$raw/$(printf 'view_%d.png' $((i / 2 + 1)))"
  i=$((i + 1))
done
docker run --rm -u "$(id -u):$(id -g)" -e PYTHONDONTWRITEBYTECODE=1 -v "$PWD":/w:ro -v "$out":/b -w /w ajar-pil \
  python3 tools/board23_sheets.py views "/b/raw_$n" "/b/$n" "/b/sheet_$n.jpg"
rm -rf "$raw"
echo "$n: $(ls "$out/$n" | wc -l) views"
