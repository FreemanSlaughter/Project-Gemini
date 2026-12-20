#!/usr/bin/env bash
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
set -euo pipefail
cd "$(dirname "$0")"
root=${GAP_ROOT:-$(realpath ..)}
mkdir -p build
flags=(-O3 -march=native -std=c++17)
python3 -B "$root/fast12/hybrid.py" vec-dual-strong-lazy >build/hybrid.cpp
python3 -B build.py --root "$root" >build/trial.cpp
g++ "${flags[@]}" build/hybrid.cpp -o build/base
g++ "${flags[@]}" build/trial.cpp -o build/trial
g++ "${flags[@]}" -Ibuild compare.cpp -o build/compare
g++ "${flags[@]}" "$root/speed11/sparse.cpp" -o build/original
g++ -O3 -std=c++17 "$root/speed11/native.cpp" -o build/native -lgmpxx -lgmp -lcrypto
python3 -B "$root/speed11/integration.py" build/trial build/native | cmp - "$root/speed11/integration.tsv"
python3 -B "$root/batch12/retry.py" build/original build/trial "$root" | cmp - "$root/fast12/retry.tsv"
python3 -B controls.py build build/native | cmp - controls.tsv
python3 -B summary.py | cmp - summary.txt
build/compare >build/timing.tsv
python3 -B benchmark.py build trial >build/pilot.tsv
python3 -B benchmark.py build trial --long >build/long.tsv
cmp <(cut -f1-4 timing.tsv) <(cut -f1-4 build/timing.tsv)
for test in pilot long; do
    cmp <(cut -f1-6 "$test.tsv") <(cut -f1-6 "build/$test.tsv")
done
python3 -B summary.py build
