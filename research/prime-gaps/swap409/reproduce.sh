#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
root=$(realpath "${1:-..}")
mkdir -p build
python3 -B design.py --root "$root" --generate --output build | cmp - audit.txt
cmp build/patterns.txt patterns.txt
cmp build/rows.tsv rows.tsv
python3 -B build.py --root "$root" -o build/compact
python3 -B build.py --root "$root" --gmp -o build/ordinary
python3 -B "$root/compact9/compile.py" --root "$root" --wheel 401 -o build/original
g++ -O3 -std=c++17 "$root/verify/gapcheck.cpp" -lgmpxx -lgmp -o build/check
python3 -B scan.py build/compact --input build --hits build/hits.tsv >build/scans.tsv
python3 -B scan.py build/compact --input build --hits build/repeat-hits.tsv --repeat >build/repeat-scans.tsv
cmp build/repeat-hits.tsv repeat-hits.tsv
cmp build/hits.tsv hits.tsv
cut -f1-11,13-17 repeat-scans.tsv >build/repeat-reference.tsv
cut -f1-11,13-17 build/repeat-scans.tsv | cmp - build/repeat-reference.tsv
cut -f1-11,13-17 scans.tsv >build/reference.tsv
cut -f1-11,13-17 build/scans.tsv | cmp - build/reference.tsv
python3 -B - <<'PY'
from common import HERE,rows
import math
for file in ('scans.tsv','repeat-scans.tsv'):
    for x,y in zip(rows(HERE,file),rows(HERE/'build',file),strict=True):
        assert math.isclose(float(x['mass']),float(y['mass']),rel_tol=1.e-9)
PY
python3 -B control.py build/compact build/original | cmp - control.txt
python3 -B verify.py --root "$root" --gapcheck build/check --exe build/compact --ref build/ordinary | cmp - verified.tsv
python3 -B summary.py | cmp - summary.txt
python3 -B verify.py --root "$root" --gapcheck build/check --exe build/compact --ref build/ordinary --repeat | cmp - repeat-verified.tsv
python3 -B summary.py --repeat | cmp - repeat-summary.txt
python3 -B policy.py | cmp - policy.txt
