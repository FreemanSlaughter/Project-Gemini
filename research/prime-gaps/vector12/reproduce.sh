#!/bin/bash
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
set -euo pipefail
cd "$(dirname "$0")"
base=${1:-../speed11}
mkdir -p build
flags=(-O3 -march=native -std=c++17)
python3 -B transform.py "$base/sparse.cpp" >build/sparse.cpp
g++ "${flags[@]}" "$base/sparse.cpp" -o build/ref
g++ "${flags[@]}" build/sparse.cpp -o build/fast
g++ "${flags[@]}" -Ibuild verify.cpp -lgmpxx -lgmp -o build/verify
g++ "${flags[@]}" -Ibuild timing.cpp -o build/timing
build/verify | cmp - verified.txt
build/timing >build/timing.tsv
python3 -B pairs.py build >build/pairs.tsv
for spec in 'timing 4' 'pairs 8'
do
    read -r name n <<<"$spec"
    cut -f1-"$n" "$name.tsv" >"build/$name.expected.tsv"
    cut -f1-"$n" "build/$name.tsv" | cmp - "build/$name.expected.tsv"
done
python3 -B summary.py | cmp - summary.txt
python3 -B summary.py build > build/summary.txt
cat build/summary.txt
