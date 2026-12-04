#!/bin/bash
# MAP25's AFTER look board page: assembles the folder to publish (index.html and its pictures) and refreshes
# design/map25-after-board.html (the same page, kept with the code; its pictures are the folder's).
#   tools/board25a_page.sh <outdir>
# From build/board25a (tools/board25a_shots.sh; it may be a link off the /data disk): 0/ and 0/now/ (AFTER today, the
# NOW twins), b1/ b2/ b3/ (the base, each sky), 1/ 2/ 3/ (the looks). What is not shot is left out. Prints the count
# of files (the page wants fewer than 250).
set -e -o pipefail
cd "$(dirname "$0")/.."
out="${1:?usage: tools/board25a_page.sh <outdir>}"
mkdir -p "$out"
B="$(readlink -f build/board25a)"
O="$(readlink -f "$out")"
docker run --rm -u "$(id -u):$(id -g)" -e PYTHONDONTWRITEBYTECODE=1 -v "$PWD":/w -v "$B":/b:ro -v "$O":/o -w /w ajar-pil \
  python3 tools/board25a_page.py /b /o /w/design/map25-after-board.html
