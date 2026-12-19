#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
root=$(realpath "${1:-$here/..}")
bash "$root/larger7/reproduce.sh" "$root"
mkdir -p "$here/build/replay/cover"
cd "$here/build/replay"
python3 -B "$here/choose.py" "$root" "$root/larger7/build/replay/build" >rows.tsv
cmp rows.tsv "$here/rows.tsv"
cmp cover/custom.13800.367 "$here/cover/custom.13800.367"
