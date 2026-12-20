#!/usr/bin/env bash
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
set -euo pipefail
cd "$(dirname "$0")"
root=$(realpath "${1:-..}")
mkdir -p build
python3 -B patch.py "$root/speed11/sparse.cpp" >build/pair.cpp
flags=(-O3 -march=native -std=c++17)
g++ "${flags[@]}" "$root/speed11/sparse.cpp" -o build/base
g++ "${flags[@]}" build/pair.cpp -o build/pair
g++ "${flags[@]}" -Ibuild check.cpp -o build/check -lgmpxx -lgmp
build/check |cmp - check.txt
python3 -B retry.py build/base build/pair "$root" |cmp - retry.tsv
python3 -B "$root/speed11/integration.py" build/pair |cmp - "$root/speed11/integration.tsv"
python3 -B benchmark.py build/base build/pair >build/benchmark.tsv
cut -f1-11 benchmark.tsv >build/control.tsv
cut -f1-11 build/benchmark.tsv |cmp - build/control.tsv
python3 -B summary.py |cmp - summary.txt
python3 -B summary.py build/benchmark.tsv
