#!/usr/bin/env bash
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
set -euo pipefail
cd "$(dirname "$0")"
root=$(realpath "${1:-..}")
mkdir -p build
g++ -std=c++17 -O3 rank.cpp -o build/rank
python3 -B design.py --root "$root" --rank build/rank --output build >build/audit.txt
for f in audit.txt cover/custom.15200.409 rows.tsv
do
    cmp "$f" "build/$f"
done
python3 -B "$root/rank8/compile.py" --wheel 409 -o build/search
python3 -B "$root/rank8/compile.py" --wheel 409 --gmp -o build/ref
python3 -B pilot.py --input build build/search >build/scans.tsv
# Compare all machine-independent integer outputs. Ignore CPU timings.
cut -f1-8,10-14 scans.tsv >build/expected.tsv
cut -f1-8,10-14 build/scans.tsv | cmp - build/expected.tsv
python3 -B - <<'PY'
import csv,math
with open('scans.tsv') as src,open('build/scans.tsv') as rerun:
    for a,b in zip(csv.DictReader(src,delimiter='\t'),csv.DictReader(rerun,delimiter='\t'),strict=True):
        assert math.isclose(float(a['mass']),float(b['mass']),rel_tol=1.e-9)
PY
g++ -O3 -std=c++17 "$root/verify/gapcheck.cpp" -o build/check -lgmpxx -lgmp
python3 -B results.py --root "$root" --gapcheck build/check --ref build/ref | cmp - results.txt
