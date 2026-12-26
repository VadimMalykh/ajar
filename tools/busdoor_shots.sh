#!/bin/bash
# The bus's doorways (AJAR_BUSDOOR, tools/look_busdoor.py): one look's pictures, from a built package (it builds nothing).
#   PK3=<ajar.pk3> tools/busdoor_shots.sh <outdir> [MAP28 MAP22 MAP30 MAP10 MAP29]
#     <outdir>/view_NN.jpg   819 by 512: MODE 61's views (src/zscript/busdoortest.zs), numbered on from map to map in the
#                            order given; <outdir>/index.txt a line a view
# The package may be anywhere (the task's scratch folder).
set -e -o pipefail
[ -n "$1" ] || { sed -n 2,7p "$0"; exit 2; }
mkdir -p "$1"; B="$(readlink -f "$1")"; shift
cd "$(dirname "$0")/.."
pk3="$(readlink -f "${PK3:?the package: PK3=...}")"
maps="${*:-MAP28 MAP22 MAP30}"
rm -rf "$B"/raw "$B"/view_*.jpg "$B/index.txt"
for m in $maps; do
  mkdir -p "$B/raw/$m"
  DOCKER_ARGS="-v $(dirname "$pk3"):/pa:ro --memory 3g --memory-swap 3g" PK3="../pa/$(basename "$pk3")" CLASSIC=none.pk3 TIMEOUT="${TIMEOUT:-900}" \
    MAP=$m MODE=61 CFG=smoke_BUSDOOR.cfg EXTRA="-nomonsters $EXTRA" ./tools/smoke.sh "$B/raw/$m" > "$B/raw/$m/run.txt" 2>&1
done
docker run --rm -u "$(id -u):$(id -g)" --memory 3g --memory-swap 3g -e PYTHONDONTWRITEBYTECODE=1 -v "$PWD":/w:ro -v "$B":/b -w /w ajar-pil \
  python3 tools/busdoor_shots.py /b $maps
[ -n "$KEEP" ] || rm -rf "$B/raw"
