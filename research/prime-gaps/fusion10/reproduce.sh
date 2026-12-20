#!/bin/bash
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
set -euo pipefail
cd "$(dirname "$0")"
root=$(realpath "${1:-..}")
mkdir -p build
python3 -B "$root/beyond10/compile.py" -o build/compact
python3 -B compile.py --root "$root" -o build/fused
python3 -B paired.py --root "$root" --pass-id 1 >build/pass1.tsv
python3 -B paired.py --root "$root" --pass-id 2 --archive build/output.jsonl >build/pass2.tsv
cat build/pass1.tsv >build/paired.tsv
tail -n+2 build/pass2.tsv >>build/paired.tsv
cmp output.jsonl build/output.jsonl
cut -f1-18 paired.tsv >build/expected.tsv
cut -f1-18 build/paired.tsv |cmp - build/expected.tsv
python3 -B summary.py --root "$root" |cmp - summary.tsv
python3 -B summary.py --root "$root" --input build >build/summary.tsv
python3 -B compile.py --root "$root" --trace --reference -o build/trace-compact
python3 -B compile.py --root "$root" --trace -o build/trace-fused
python3 -B trace.py --root "$root" |cmp - trace.tsv
