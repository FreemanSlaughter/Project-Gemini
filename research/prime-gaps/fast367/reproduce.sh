#!/bin/bash
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
set -euo pipefail
cd "$(dirname "$0")"
root=$(realpath "${1:-..}")
mkdir -p build
python3 -B "$root/compact9/compile.py" -o build/compact
python3 -B compile.py --root "$root" -o build/paired
python3 -B paired.py --root "$root" > build/paired.tsv
cut -f1-15 paired.tsv > build/reference.tsv
cut -f1-15 build/paired.tsv | cmp - build/reference.tsv
python3 -B compile.py --root "$root" --trace --reference -o build/trace-compact
python3 -B compile.py --root "$root" --trace -o build/trace-paired
python3 -B compile.py --root "$root" --trace --reference --gmp -o build/trace-gmp
python3 -B check.py --root "$root" > build/checks.tsv
cmp build/checks.tsv checks.tsv
python3 -B summary.py --root "$root" | cmp - summary.txt
python3 -B summary.py --root "$root" --input build > build/summary.txt
