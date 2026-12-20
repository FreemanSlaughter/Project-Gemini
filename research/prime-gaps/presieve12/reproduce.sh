#!/bin/bash
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
set -euo pipefail
cd "$(dirname "$0")"
root=$(realpath "${1:-..}")
mkdir -p build
python3 -B build.py --root "$root" -o build/sparse.cpp --validation build/validate.cpp
flags=(-O3 -std=c++17 -march=native)
g++ "${flags[@]}" "$root/speed11/sparse.cpp" -o build/reference
g++ "${flags[@]}" build/sparse.cpp -o build/lazy
g++ "${flags[@]}" build/validate.cpp -lgmpxx -lgmp -o build/validate
g++ "${flags[@]}" -Ibuild check.cpp -o build/check
build/check | cmp - check.txt
build/validate | cmp - "$root/speed11/validation.txt"
python3 -B summary.py | cmp - summary.tsv
python3 -B measure.py build/reference build/lazy >build/pairs.tsv
cut -f1-13 pairs.tsv >build/reference.tsv
cut -f1-13 build/pairs.tsv |cmp - build/reference.tsv
python3 -B summary.py build/pairs.tsv >build/summary.tsv
cat build/summary.tsv
