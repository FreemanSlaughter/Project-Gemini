#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
root=$(realpath "${1:-..}")
mkdir -p build
python3 -B "$root/rank8/compile.py" --root "$root" -o build/original
python3 -B build.py "$root" build/weighted 4 4 4
python3 -B build.py "$root" build/reference 4 4 4 --gmp
python3 -B study.py --root "$root" --fit | cmp - training.tsv
python3 -B study.py --root "$root" --controls | cmp - controls.tsv
python3 -B review.py --root "$root" blocks | cmp - checks.tsv
python3 -B review.py --root "$root" retention | cmp - retention.tsv
python3 -B historical.py --root "$root" | cmp - historical.tsv
python3 -B review.py --root "$root" proof | cmp - proof.tsv
python3 -B summarize.py | cmp - summary.tsv
python3 -B study.py --root "$root" >build/pilot.tsv
# Exclude time from exact replay.
cut -f1-18,20- pilot.tsv >build/original.tsv
cut -f1-18,20- build/pilot.tsv | cmp - build/original.tsv
