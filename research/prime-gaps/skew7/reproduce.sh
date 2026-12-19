#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
root=$(realpath "${1:-$here/..}")
work=$(mktemp -d)
echo "Generated work files in $work"
cd "$work"
mkdir build cover
python3 -B "$root/shape6/prepare.py" "$root"
python3 -B "$here/adapt.py" "$root"
g++ -std=c++17 -O3 -march=native -Ibuild "$here/beam.cpp" -o build/beam
g++ -std=c++17 -O3 -march=native -Ibuild build/eval.cpp -o build/eval
build/beam --check >check.txt
build/beam >build/raw.txt
cut -d' ' -f3- build/raw.txt >build/input.txt
build/eval 13400 13400 56 42.540185 build/input.txt >build/scores
python3 -B "$here/selectrows.py" "$root" --choose >rows.txt
python3 -B "$here/selectrows.py" "$root" >audit.txt
python3 -B "$here/controls.py" "$root" >controls.tsv
for target in check.txt cover/custom.13400.359 rows.txt audit.txt controls.tsv; do
    cmp "$target" "$here/$target"
done
echo 'Marginal checks, rows, counts, alignment controls and separation audit reproduced.'
