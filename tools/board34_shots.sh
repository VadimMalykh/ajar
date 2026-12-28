#!/bin/bash
# MAP34's look board: one look's pictures, from a package that is there (it builds nothing: tools/board34_make.py does).
#   PK3=<x.pk3> [CLASSIC=<x-classic.pk3>] tools/board34_shots.sh <look> <outdir> [<first> <last>]
#     <outdir>/view_NN.jpg   819 by 512, NN the view's number in MODE 2 (src/zscript/map34looktest.zs), from 1
#     <outdir>/index.txt     a line a view
#     <outdir>/../sheet_<look>.jpg (sheet_<look>a, b: two files)  four a row, 2400 wide at most, each with its number
#   <look> is the word on the sheets: the package says what is in it, not this. <first> <last>: only those views are kept
#   (the tour is walked whole: about a minute). The raw shots are deleted.
set -e -o pipefail
[ -n "$1" ] && [ -n "$2" ] || { sed -n 2,9p "$0"; exit 2; }
look="$1"; first="${3:-1}"; last="${4:-999}"
mkdir -p "$2"; B="$(readlink -f "$2")"
cd "$(dirname "$0")/.."
ROOT="$PWD"
FONTS=/usr/share/fonts/truetype/dejavu
[ -d "$FONTS" ] && F="-v $FONTS:/fonts:ro"
pk3="$(readlink -f "${PK3:?the package: PK3=...}")"
cl="$(readlink -f "${CLASSIC:-${pk3%.pk3}-classic.pk3}")"
rm -rf "$B/raw"; mkdir -p "$B/raw"
D="--memory 3g --memory-swap 3g -v $(dirname "$pk3"):/pa:ro"; C="none.pk3"
[ -f "$cl" ] && D="$D -v $(dirname "$cl"):/pc:ro" && C="../pc/$(basename "$cl")"
DOCKER_ARGS="$D" PK3="../pa/$(basename "$pk3")" CLASSIC="$C" TIMEOUT="${TIMEOUT:-1200}" MAP=MAP34 MODE=2 \
  ./tools/smoke.sh "$B/raw" > "$B/run.txt" 2>&1 || true
cp "$B/raw/log.txt" "$B/log.txt"
docker run --rm -u "$(id -u):$(id -g)" -e PYTHONDONTWRITEBYTECODE=1 --memory 1g --memory-swap 1g -v "$ROOT":/w:ro \
  -v "$(dirname "$B")":/b $F -w /w ajar-pil python3 tools/board34_shots.py "$look" "/b/$(basename "$B")" "$first" "$last"
rm -rf "$B/raw"
