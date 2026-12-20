#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
root=$(realpath "${1:-..}")
mkdir -p build
builds=(python3 -B compile.py --root "$root")
"${builds[@]}" -o build/five
"${builds[@]}" --gmp -o build/ref
python3 -B "$root/rank8/compile.py" --root "$root" --wheel 367 -o build/base
g++ -std=c++17 -O3 -march=native strikes.cpp -o build/strikes -lgmpxx -lgmp
build/strikes | cmp - strikes.txt
python3 -B replay.py --root "$root" | cmp - replay.txt
cmp build/retained.tsv retained.tsv
python3 -B profile5.py --root "$root" --timings grid.tsv
cmp build/grid.tsv grid.tsv
python3 -B summary.py | cmp - summary.tsv
python3 -B paired.py --root "$root"
cut -f1-13,16- paired.tsv >build/expected.tsv
cut -f1-13,16- build/paired.tsv | cmp - build/expected.tsv
python3 -B summary.py build/paired.tsv > build/summary.tsv
python3 -B bypass.py --root "$root" | cmp - bypass.txt
python3 -B border.py --root "$root" -o build/border
python3 -B edge.py --root "$root" --exe build/border > build/edge.txt
cut -d' ' -f1-9 edge.txt >build/extra.txt
cut -d' ' -f1-9 build/edge.txt | cmp - build/extra.txt
python3 -B analyze.py | cmp - border.txt
python3 -B analyze.py build/edge.txt > build/border.txt
