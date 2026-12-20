#!/usr/bin/env bash
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
set -euo pipefail
cd "$(dirname "$0")"
bash controls.sh build
names=(base vec-dual-lazy vec-dual-tail193 vec-dual-mix103 vec-dual-tail113 vec-dual-strong-lazy)
for m in "${names[@]}"; do python3 -B hybrid.py "$m" -o build/"$m"; done
python3 -B benchmark.py build 8 500000000 "${names[@]}" > build/pilot.tsv
cut -f1-9 pilot.tsv > build/expected.tsv
cut -f1-9 build/pilot.tsv |cmp - build/expected.tsv
python3 -B summary.py pilot.tsv | cmp - pilot-summary.tsv
python3 -B summary.py build/pilot.tsv
for mode in base fast; do
    mkdir -p build/"$mode"-run
    build/"$mode" 147000004000000000000 147000004100000000000 1854 build/"$mode"-run/0000.bin >build/"$mode"-run/0000.txt
done
cmp build/base-run/0000.bin build/fast-run/0000.bin
python3 -B holdout.py build/base-run build/fast-run >build/long.tsv
cut -f1-8 long.tsv >build/reference.tsv
cut -f1-8 build/long.tsv |cmp - build/reference.tsv
echo 'Matched both 100-billion-integer chains.'
