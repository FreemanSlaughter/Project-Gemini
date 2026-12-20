#!/bin/bash
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
g++ -std=c++17 -O3 order.cpp -o build/order
python3 -B design.py --exe build/order --out build | cmp - audit.txt
cmp patterns.txt build/patterns.txt
cmp rows.tsv build/rows.tsv
python3 -B design.py --other ../accelerated10 ../fresh401 ../opt409 ../beyond10 ../swap409 ../broad10 | cmp - disjoint.txt
python3 -B build.py -o build/fast
python3 -B build.py --gmp -o build/ref
python3 -B pilot.py build/fast --folder build --save build/logs > build/pilot.tsv
diff -rq logs build/logs
cut -f1-10,12-16 pilot.tsv > build/fixed.tsv
cut -f1-10,12-16 build/pilot.tsv | cmp - build/fixed.tsv
python3 -B - <<'PY'
import csv, math
with open('pilot.tsv') as old,open('build/pilot.tsv') as new:
    for x,y in zip(csv.DictReader(old,delimiter='\t'),csv.DictReader(new,delimiter='\t'),strict=True):
        assert math.isclose(float(x['expected']),float(y['expected']),rel_tol=1.e-9)
PY
python3 -B reverse.py build/fast >build/reverse.tsv
cut -f1-2 reverse.tsv >build/arm-order.tsv
cut -f1-2 build/reverse.tsv | cmp - build/arm-order.tsv
python3 -B verify.py --fast build/fast --ref build/ref >build/checks.txt
# The verifier compares model estimates against an independent scalar integral.
cut -d' ' -f1-10 checks.txt >build/expected.txt
cut -d' ' -f1-10 build/checks.txt | cmp - build/expected.txt
python3 -B summary.py | cmp - summary.txt
g++ -std=c++17 -O3 ../verify/gapcheck.cpp -o build/check -lgmpxx -lgmp
python3 -B verify.py --gapcheck build/check | cmp - verified.txt
