#!/bin/bash
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
set -euo pipefail
cd "$(dirname "$0")"
root=$(realpath "${1:-..}")
mkdir -p build
g++ -std=c++17 -O3 -march=native -I"$root" cascade.cpp -lgmpxx -lgmp -o build/cascade
run() {
    local p=$1
    build/cascade "$@" >"build/$p.tsv" 2>"build/$p.txt"
    # Omit the floating point score and CPU times when comparing compilers.
    cut -f1-6 "$p.tsv" >"build/$p.original"
    cut -f1-6 "build/$p.tsv" | cmp - "build/$p.original"
    grep '^best ' "$p.txt" >"build/$p.best"
    grep '^best ' "build/$p.txt" | cmp - "build/$p.best"
}
run 577 210 53 43040431 384
run 977 2310 157 43040431 168
cp audit.py build/
python3 -B build/audit.py "$root/records/merits.txt" | cmp - audit.txt
