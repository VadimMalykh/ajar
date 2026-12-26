#!/bin/bash
# MAP07's hill beside MAP28's, for the look board: ten spots of the one hill in both maps on the night of the 13th
# (MODE 90 of both: map07test.zs, map28hilltest.zs), five of them in MAP28 by day too. Nothing is built: the two tour
# scripts are zipped into a copy of the package.
#   tools/board28_pairs.sh <ajar.pk3> <ajar-classic.pk3> <out dir> [map...]     (maps: MAP07 MAP28)
#     <out>/pairs/<court|knoll>_<n>_<map07|map28|map28day>.jpg   819 by 512
#     <out>/pairs/sheet_court.jpg, sheet_knoll.jpg               1568 wide
#     <out>/log_MAP07.txt, log_MAP28.txt                         the runs' logs
set -e -o pipefail
[ -f "$1" ] && [ -f "$2" ] && [ -n "$3" ] || { echo "usage: $0 <ajar.pk3> <ajar-classic.pk3> <out dir> [map...]"; exit 2; }
pk3="$(readlink -f "$1")"; cl="$(readlink -f "$2")"
mkdir -p "$3/pairs" "$3/pk"; B="$(readlink -f "$3")"
shift 3
MAPS="${*:-MAP07 MAP28}"
cd "$(dirname "$0")/.."
cp "$pk3" "$B/pk/pairs.pk3"; cp "$cl" "$B/pk/pairs-classic.pk3"
chmod u+w "$B"/pk/*
(cd src && zip -q "$B/pk/pairs.pk3" zscript/map07test.zs zscript/map28hilltest.zs)
FONTS=/usr/share/fonts/truetype/dejavu
[ -d "$FONTS" ] && F="-v $FONTS:/fonts:ro"
for m in $MAPS; do
  rm -rf "$B/raw_$m"; mkdir -p "$B/raw_$m"
  DOCKER_ARGS="--memory 3g --memory-swap 3g -u $(id -u):$(id -g) -v $B/pk:/pk:ro" PK3=../pk/pairs.pk3 \
    CLASSIC=../pk/pairs-classic.pk3 EXTRA=-nomonsters TIMEOUT="${TIMEOUT:-600}" MAP="$m" MODE=90 ./tools/smoke.sh "$B/raw_$m"
  cp "$B/raw_$m/log.txt" "$B/log_$m.txt"
done
docker run --rm --memory 3g --memory-swap 3g -u "$(id -u):$(id -g)" -e PYTHONDONTWRITEBYTECODE=1 -v "$PWD":/w:ro \
  -v "$B":/b $F -w /w ajar-pil python3 tools/board28_pairs.py /b
rm -rf "$B/pk"
