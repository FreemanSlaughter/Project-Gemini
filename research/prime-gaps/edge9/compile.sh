#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
root=$(realpath "${1:-..}")
work=${2:-build}
mkdir -p "$work"
for p in 379 401; do
    python3 -B "$root/rank8/compile.py" --root "$root" --wheel "$p" -o "$work/base$p"
    python3 -B build.py --root "$root" --wheel "$p" -o "$work/edge$p"
    python3 -B build.py --root "$root" --wheel "$p" --gmp -o "$work/ref$p"
done
