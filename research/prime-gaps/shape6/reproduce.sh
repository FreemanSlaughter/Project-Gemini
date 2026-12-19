#!/usr/bin/env bash
# Run from any directory after checkout. All generated files stay in build/replay.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
root=$(realpath "${1:-$here/..}")
mkdir -p "$here/build/replay"/{build,cover}
cd "$here/build/replay"
python3 -B "$here/prepare.py" "$root"
g++ -std=c++17 -O3 -march=native build/optimize.cpp -o build/optimize
build/optimize > build/raw.txt
cut -d' ' -f5- build/raw.txt > build/all.txt
g++ -std=c++17 -O3 -march=native -Ibuild "$here/evaluate.cpp" -o build/eval
build/eval 13600 13000 34 42.540185 build/all.txt > build/scores.txt
python3 -B "$here/selectrows.py" "$root" --choose > rows.txt
python3 -B "$here/selectrows.py" "$root" > audit.txt
build/eval 13600 13600 34 42.540185 cover/custom.13600.359 > merit42.txt
python3 -B "$here/sweep.py" "$root" > widths.tsv
for output in cover/custom.13600.359 rows.txt audit.txt merit42.txt widths.tsv
do
    cmp "$output" "$here/$output"
done
echo 'Cover, design model and separation audit reproduced.'
