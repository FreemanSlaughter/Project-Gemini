#!/usr/bin/env bash
# Regenerate the two design pools, sensitivity tests and 401# cover.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
root=$(realpath "${1:-$here/..}")
other=$(realpath "${2:-$root/next8}")
mkdir -p "$here/build/replay"/{build,cover}
cd "$here/build/replay"
python3 -B "$here/prepare.py" "$root"
g++ -std=c++17 -O3 -march=native build/optimize.cpp -o build/optimize
g++ -std=c++17 -O3 -march=native -Ibuild "$here/alternative.cpp" -o build/alternative
g++ -std=c++17 -O3 -march=native -Ibuild build/evaluate.cpp -o build/eval
build/optimize > build/raw.txt
build/alternative > build/alt.txt
cut -d' ' -f5- build/raw.txt > build/all.txt
cut -d' ' -f5- build/alt.txt > build/acov.txt
build/eval 15200 15200 56 42.540185 build/all.txt > build/scores.txt
build/eval 15200 15200 56 42.540185 build/acov.txt > build/ascore.txt
head -128 build/all.txt > build/top.txt
for w in {13600..17200..400}
do
    build/eval "$w" 15200 56 42.540185 build/top.txt > "build/tmp.$w"
done
python3 -B "$here/compare.py" > comparison.tsv
python3 -B "$here/rows.py" "$root" --next "$other" --choose > rows.tsv
python3 -B "$here/rows.py" "$root" --next "$other" > audit.txt
for file in comparison.tsv rows.tsv audit.txt cover/custom.15200.401
do
    cmp "$file" "$here/$file"
done
echo 'Verified 401# search patterns and scoring tables.'
