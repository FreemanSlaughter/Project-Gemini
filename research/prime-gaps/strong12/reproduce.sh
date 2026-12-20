#!/usr/bin/env bash
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
flags=(-std=c++17 -O3 -march=native)
python3 -B patch.py >build/sparse.cpp
cp ../speed11/validate.cpp build/validate.cpp
g++ "${flags[@]}" ../speed11/sparse.cpp -o build/original
: >build/checks.txt
for kernel in subtract parallel;do
    extra=()
    if [ "$kernel" = parallel ]; then extra=(-DPARALLEL_INVERSE); fi
    for file in check.cpp build/validate.cpp;do
        g++ "${flags[@]}" "${extra[@]}" -Ibuild "$file" -o build/check -lgmpxx -lgmp
        build/check >>build/checks.txt
    done
    g++ "${flags[@]}" "${extra[@]}" build/sparse.cpp -o build/"$kernel"
done
cmp build/checks.txt checks.txt
python3 -B summary.py | cmp - summary.tsv
python3 -B bench.py build/original build/subtract build/parallel >build/trial.tsv
cut -f1-9 trial.tsv >build/expected.tsv
cut -f1-9 build/trial.tsv | cmp - build/expected.tsv
python3 -B summary.py build/trial.tsv >build/summary.tsv
cat build/summary.tsv
