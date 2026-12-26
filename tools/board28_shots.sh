#!/bin/bash
# MAP28's look board: one look's pictures, from a built package (it builds nothing).
#   PK3=<ajar.pk3> [CLASSIC=<ajar-classic.pk3>] tools/board28_shots.sh <look> <outdir>
#     <outdir>/view_NN.jpg      819 by 512, NN the view's number in MODE 18 (src/zscript/map28looktest.zs), from 1
#     <outdir>/sheet_<group>.jpg  1568 wide, two a row, the view's name under each; THEN and NOW of a spot side by side
#     <outdir>/index.txt        a line a view
#   <look> is the word on the sheets (0, 1, 2, 3 or a mix's name): the package says what is in it, not this.
# The package may be anywhere (the task's scratch folder). A change to the tour alone needs no new package's build: put the
# new zscript/map28looktest.zs into a copy of the package (zip). VIEWS="" makes the sheets again from what is there.
set -e -o pipefail
[ -n "$1" ] && [ -n "$2" ] || { sed -n 2,11p "$0"; exit 2; }
look="$1"
mkdir -p "$2"; B="$(readlink -f "$2")"
cd "$(dirname "$0")/.."
ROOT="$PWD"
FONTS=/usr/share/fonts/truetype/dejavu
[ -d "$FONTS" ] && F="-v $FONTS:/fonts:ro"
if [ -n "${VIEWS-1}" ]; then
  pk3="$(readlink -f "${PK3:?the package: PK3=...}")"
  cl="$(readlink -f "${CLASSIC:-${pk3%.pk3}-classic.pk3}")"
  rm -rf "$B/raw" "$B"/view_*.jpg; mkdir -p "$B/raw"
  D="-v $(dirname "$pk3"):/pa:ro"; C="none.pk3"
  [ -f "$cl" ] && D="$D -v $(dirname "$cl"):/pc:ro" && C="../pc/$(basename "$cl")"
  DOCKER_ARGS="$D" PK3="../pa/$(basename "$pk3")" CLASSIC="$C" TIMEOUT="${TIMEOUT:-1200}" MAP=MAP28 MODE=18 \
    EXTRA="-nomonsters $EXTRA" ./tools/smoke.sh "$B/raw" > "$B/run.txt" 2>&1
fi
docker run --rm -u "$(id -u):$(id -g)" -e PYTHONDONTWRITEBYTECODE=1 -v "$ROOT":/w:ro -v "$B":/b $F -w /w ajar-pil \
  python3 tools/board28_shots.py "$look" /b
rm -rf "$B/raw"
