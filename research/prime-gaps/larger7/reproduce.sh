#!/usr/bin/env bash
# Rebuild the 367# cover and verify the design study, away from the saved tables.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
root=$(realpath "${1:-$here/..}")
mkdir -p "$here/build/replay"/{build,cover}
cd "$here/build/replay"
python3 -B "$here/prepare.py" "$root"
g++ -std=c++17 -O3 -march=native build/optimize.cpp -o build/optimize
build/optimize > build/raw.txt
cut -d' ' -f5- build/raw.txt > build/all.txt
g++ -std=c++17 -O3 -march=native -Ibuild build/evaluate.cpp -o build/eval
build/eval 13800 13800 56 42.540185 build/all.txt > build/scores.txt
python3 -B "$here/rows.py" "$root" --choose > rows.txt
python3 -B "$here/rows.py" "$root" > audit.txt
for output in rows.txt audit.txt cover/custom.13800.367
do
    cmp "$output" "$here/$output"
done
echo 'Verified 367# cover, design and separation checks.'
