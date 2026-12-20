#!/usr/bin/env bash
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
set -euo pipefail
cd "$(dirname "$0")"
root=$(realpath "${1:-..}")
mkdir -p build
python3 -B "$root/covers8/prepare.py" "$root"
g++ -std=c++17 -O3 -march=native -Ibuild build/evaluate.cpp -o build/eval
g++ -std=c++17 -O3 "$root/lift9/rank.cpp" -o build/rank
python3 -B design.py --root "$root" --rank build/rank --eval build/eval --out build >build/audit.txt
cmp build/audit.txt audit.txt
cmp build/rows.tsv rows.tsv
cmp build/cover/custom.15200.401 cover/custom.15200.401
python3 -B parallel.py "$root" | cmp - parallel.txt
python3 -B build.py --root "$root" -o build/border
python3 -B build.py --root "$root" --gmp -o build/ref
python3 -B direct.py | cmp - direct.txt
python3 -B summary.py | cmp - summary.tsv
python3 -B prove.py --root "$root" --blocks | cmp - proofs.tsv
python3 -B paired.py >build/paired.tsv
cut -f1-15,17- paired.tsv >build/original.tsv
cut -f1-15,17- build/paired.tsv | cmp - build/original.tsv
python3 -B summary.py build/paired.tsv >build/summary.tsv
