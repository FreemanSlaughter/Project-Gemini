#!/bin/bash
# Regenerate the 397# designs, matched thresholds and summary.
set -euo pipefail
here=$(dirname "$(realpath "$0")")
root=$(realpath "${1:-$here/..}")
mkdir -p "$here/build/replay"
cd "$here/build/replay"
bash "$here/generate.sh" "$root"
python3 -B "$root/rank8/compile.py" --root "$root" --wheel 397 -o search
bash "$here/train.sh" ./search
python3 -B "$here/validate.py" "$root" >probes.txt
cut -d" " -f1,2 probes.txt >probes.counts
cut -d" " -f1,2 "$here/probes.txt" | cmp - probes.counts
for file in audit.txt rows.tsv moments.tsv limits.tsv tuning.tsv cover/custom.15000.397; do
    cmp "$file" "$here/$file"
done
if [[ "${2:-}" == --paired ]]; then
    python3 -B "$here/paired.py" ./search >paired.tsv
    cut -f1-13,15- paired.tsv >nominal.tsv
    cut -f1-13,15- "$here/paired.tsv" |cmp - nominal.tsv
    python3 -B "$here/summarize.py" >summary.tsv
else
    cp "$here/paired.tsv" .
    python3 -B "$here/summarize.py" | cmp - "$here/summary.tsv"
fi
