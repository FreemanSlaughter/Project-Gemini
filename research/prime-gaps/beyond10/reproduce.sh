#!/usr/bin/env bash
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
set -euo pipefail
cd "$(dirname "$0")"
root=$(realpath "${1:-..}")
mkdir -p build
g++ -O3 -std=c++17 -march=native validate.cpp -o build/validate -lgmpxx -lgmp
build/validate | cmp - validation.txt
python3 -B compile.py --root "$root" -o build/search
python3 -B compile.py --root "$root" --gmp -o build/reference
python3 -B design.py --root "$root" --generate --output build > build/audit.txt
for path in rows.tsv audit.txt cover/custom.*; do cmp "$path" "build/$path"; done
python3 -B pilot.py build/search --input build --save build/logs > build/pilot.tsv
diff -rq logs build/logs
# Timings vary and scores can differ in their last few digits.
cut -f1-12,14-18 pilot.tsv > build/stable.tsv
cut -f1-12,14-18 build/pilot.tsv | cmp - build/stable.tsv
python3 -B - <<'PY'
import csv,math
with open('pilot.tsv') as f,open('build/pilot.tsv') as g:
    for a,b in zip(csv.DictReader(f,delimiter='\t'),csv.DictReader(g,delimiter='\t'),strict=True):
        assert math.isclose(float(a['mass']),float(b['mass']),rel_tol=1e-9)
PY
python3 -B summarize.py | cmp - summary.tsv
python3 -B summarize.py build/pilot.tsv > build/summary.tsv
python3 -B probes.py build/search > build/probes.tsv
cut -f1-8 probes.tsv > build/expected.tsv
cut -f1-8 build/probes.tsv | cmp - build/expected.tsv
g++ -O3 -std=c++17 "$root/verify/gapcheck.cpp" -o build/gapcheck -lgmpxx -lgmp
python3 -B verify.py --root "$root" --ref build/reference --exe build/search --gapcheck build/gapcheck 2>build/verification.txt | cmp - winners.tsv
cmp verification.txt build/verification.txt
