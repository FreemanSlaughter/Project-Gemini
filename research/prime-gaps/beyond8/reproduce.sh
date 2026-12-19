#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
root=$(realpath "${1:-$here/..}")
next=$(realpath "${2:-$root/next8}")
mkdir -p "$here/build/replay"
cd "$here/build/replay"
bash "$here/generate.sh" "$root"
python3 -B "$here/choose.py" "$root" "$next" --choose > sweep.tsv
python3 -B "$here/choose.py" "$root" "$next" > audit.txt
for item in audit.txt rows.tsv sweep.tsv changes.tsv cover/custom.14400.379
do
    cmp "$item" "$here/$item"
done
echo 'Verified 379# cover, design scores and separation checks.'
