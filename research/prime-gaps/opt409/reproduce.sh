#!/usr/bin/env bash
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
set -euo pipefail
cd "$(dirname "$0")"
root=$(realpath ..)
mkdir -p build
g++ -std=c++17 -march=native -O3 ../lift9/rank.cpp -o build/rank
python3 -B design.py --rank build/rank --output build | cmp - audit.txt
cmp build/rows.tsv rows.tsv
cmp build/cover/custom.15200.409 cover/custom.15200.409
python3 -B separation.py | cmp - separation.txt
python3 -B ../compact9/compile.py --wheel 409 -o build/new
python3 -B ../rank8/compile.py --wheel 409 --gmp -o build/ref
python3 -B phase.py -o build/phase
python3 -B phase.py --exhaustive -o build/check
build/check | cmp - check.txt
python3 -B trial.py prices >build/prices.tsv
cut -f1-9 prices.tsv > build/expected.tsv
cut -f1-9 build/prices.tsv | cmp - build/expected.tsv
python3 -B trial.py tune | cmp - fit.tsv
python3 -B trial.py scan --folder build >build/paired.tsv
cut -f1-15,17- paired.tsv >build/expected.tsv
cut -f1-15,17- build/paired.tsv | cmp - build/expected.tsv
python3 -B summary.py | cmp - summary.tsv
g++ -std=c++17 -O3 ../verify/gapcheck.cpp -o build/gapcheck -lgmpxx -lgmp
python3 -B verify.py --compact build/new --phase build/phase --ref build/ref --gapcheck build/gapcheck | cmp - verified.txt
