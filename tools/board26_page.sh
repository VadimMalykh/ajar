#!/bin/bash
# MAP26's look board page (design/map26-board.html): puts the page into the board folder that tools/board26_shots.sh
# filled (<board>/0/ 1/ 2/ 3/ view_NN.jpg, sheets/), as index.html. Prints how many files.
#   tools/board26_page.sh "$S/board26"
set -e -o pipefail
cd "$(dirname "$0")/.."
B="${1:?usage: tools/board26_page.sh <abs board folder>}"
cp design/map26-board.html "$B/index.html"
for n in 0 1 2 3; do
  if [ -d "$B/$n" ]; then echo "look $n: $(ls "$B/$n" | wc -l) views"; else echo "look $n: not shot yet"; fi
done
echo "$B: $(find "$B" -type f | wc -l) files"
