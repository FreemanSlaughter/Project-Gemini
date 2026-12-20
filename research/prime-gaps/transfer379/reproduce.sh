#!/usr/bin/env bash
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
set -euo pipefail
cd "$(dirname "$0")"
root=$(realpath "${1:-..}")
mkdir -p build
python3 -B build.py --root "$root" -o build/trial
python3 -B build.py --root "$root" --gmp -o build/reference
opts=(--root "$root" --exe build/trial --work build)
python3 -B common.py "${opts[@]}"
python3 -B tune.py "${opts[@]}"
python3 -B common.py "${opts[@]}" --test
python3 -B check.py "${opts[@]}" >build/audit.txt
python3 -B check.py "${opts[@]}" --test >>build/audit.txt
python3 -B compare.py "${opts[@]}" --test >build/agreement.tsv
for file in audit.txt agreement.tsv retained.tsv limits.tsv tuning.tsv
do
    cmp "$file" "build/$file"
done
python3 -B test.py "${opts[@]}" --test >build/measurements.tsv
cut -f1-14,16- measurements.tsv >build/original
cut -f1-14,16- build/measurements.tsv | cmp - build/original
python3 -B summary.py build >build/summary.tsv
python3 -B summary.py | cmp - summary.tsv
echo 'All checked quantities matched. New timing data are in build/summary.tsv.'
