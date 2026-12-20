#!/bin/bash
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
set -euo pipefail
here=$(dirname "$(realpath "$0")")
root=$(realpath "${1:-$here/..}")
mkdir -p build cover
python3 -B "$here/prepare.py" "$root"
g++ -std=c++17 -O3 -march=native build/optimize.cpp -o build/optimize
g++ -std=c++17 -O3 -march=native -Ibuild build/evaluate.cpp -o build/eval
build/optimize > build/raw.txt
cut -d' ' -f5- build/raw.txt >build/all.txt
build/eval 15000 15000 56 42.540185 build/all.txt >build/scores.txt
python3 -B "$here/choose.py" "$root" > audit.txt
python3 -B "$here/transfer.py" "$root"
